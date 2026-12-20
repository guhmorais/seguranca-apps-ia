"""Testes do pacote 1 e das fases D a G.

Autor: Gustavo Carvalho Morais.

Tudo contra o laboratório local e rede simulada: sem alvo real, sem
chave de IA, sem rede externa.
"""
import json
import os
import sys
import tempfile
import unittest
import urllib.parse
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))

from pentest import escopo as modulo_escopo
from pentest.caixa_email import CaixaLocal
from pentest.cli import executar, main, orcamento, texto_orcamento
from pentest.estado import EstadoExecucao
from pentest.exploracao import controle_benigno, explorar, retestar_achados
from pentest.laboratorio import Manipulador, subir
from pentest.matriz import autenticar
from pentest.playbooks import executar_playbooks, validar, carregar
from pentest.proxy import ProxyEgresso, executar_ferramenta, \
    importar_hipoteses_scanner
from pentest.relatorio import para_json, para_markdown, para_pdf
from pentest.travas import Travas
from pentest.triagem import Triagem, identidade
from test_pentest import escopo_dados


class BaseLab(unittest.TestCase):
    def setUp(self):
        self.servidor, self.url = subir()
        self.escopo, erros = modulo_escopo.validar(escopo_dados(self.url))
        assert not erros, erros

    def tearDown(self):
        self.servidor.shutdown()
        self.servidor.server_close()


class TestPacote1(BaseLab):
    def test_cabecalho_identificacao_em_toda_requisicao(self):
        travas = Travas(self.escopo)
        travas.requisitar(self.url + "/")
        travas.requisitar(self.url + "/ola")
        recebidos = Manipulador.cabecalhos_recebidos
        self.assertEqual(len(recebidos), 2)
        self.assertTrue(all(r == travas.identificador for r in recebidos))
        self.assertNotIn("ana", travas.identificador)

    def test_orcamento_antes_e_recusa_nao_envia(self):
        orc = orcamento(self.escopo)
        self.assertEqual(orc["teto_requisicoes"], 3000)
        self.assertIn("Orçamento", texto_orcamento(orc))
        with tempfile.TemporaryDirectory() as pasta:
            caminho = os.path.join(pasta, "escopo.json")
            with open(caminho, "w", encoding="utf-8") as fh:
                json.dump(escopo_dados(self.url), fh)
            with mock.patch("sys.stdin") as stdin, \
                    mock.patch("builtins.input", return_value="n"):
                stdin.isatty.return_value = True
                codigo = main(["executar", "--escopo", caminho,
                               "--sem-ia", "--saida", pasta])
            self.assertEqual(codigo, 3)
            self.assertEqual(Manipulador.cabecalhos_recebidos, [])

    def test_parcial_e_retomada_iguala_execucao_inteira(self):
        with tempfile.TemporaryDirectory() as pasta:
            estado = os.path.join(pasta, "estado.json")
            parcial = executar(self.escopo, estado_caminho=estado,
                               max_hipoteses=10)
            self.assertEqual(parcial["estado_execucao"], "parcial")
            self.assertGreater(
                parcial["cobertura"]["hipoteses_pendentes"], 0)
            retomado = executar(self.escopo, retomar_de=estado)
            self.assertEqual(retomado["estado_execucao"], "completa")
            ids_retomado = {a["id"] for a in retomado["achados_provados"]}
            # Laboratório novo para a execução inteira de comparação,
            # sem estado de cupom/resgate da execução retomada.
            servidor2, url2 = subir()
            try:
                escopo2, _ = modulo_escopo.validar(escopo_dados(url2))
                inteiro = executar(escopo2)
            finally:
                servidor2.shutdown(); servidor2.server_close()
            ids_inteiro = {a["id"] for a in inteiro["achados_provados"]}
            self.assertEqual(ids_retomado, ids_inteiro)
            estado_final = EstadoExecucao.carregar(estado)
            self.assertEqual(estado_final.dados["estado"], "completa")
            texto = json.dumps(estado_final.dados)
            self.assertNotIn("senha-ana", texto)

    def test_triagem_persiste_e_descartado_nao_renasce(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = os.path.join(pasta, "triagem.json")
            relatorio = executar(self.escopo, triagem_caminho=caminho)
            self.assertEqual(relatorio["triagem_resumo"]["aberto"], 22)
            triagem = Triagem.carregar(caminho)
            alvo = triagem.abertos()[0]
            triagem.marcar(alvo["id"], "descartado", "risco aceito no teste")
            servidor2, url2 = subir()
            try:
                escopo2, _ = modulo_escopo.validar(escopo_dados(url2))
                relatorio2 = executar(escopo2, triagem_caminho=caminho)
            finally:
                servidor2.shutdown(); servidor2.server_close()
            self.assertEqual(relatorio2["triagem_resumo"]["descartado"], 1)
            marcado = [a for a in relatorio2["achados_provados"]
                       if a["id"] == alvo["id"]][0]
            self.assertEqual(marcado["estado_triagem"], "descartado")

    def test_reteste_fecha_no_corrigido_e_mantem_no_vulneravel(self):
        travas = Travas(self.escopo)
        achados, _ = explorar(
            travas, self.url,
            [{"classe": "injecao-sql", "rota": "/buscar",
              "origem": "teste"}], self.escopo.contas_sinteticas)
        self.assertEqual(len(achados), 1)
        # Mesmo laboratório vulnerável: continua aberto.
        resultados = retestar_achados(
            Travas(self.escopo), self.url, achados,
            self.escopo.contas_sinteticas)
        self.assertFalse(resultados[0]["resolvido"])
        # Laboratório corrigido: fecha, com controle benigno ok.
        servidor2, url2 = subir(corrigido=True)
        try:
            escopo2, _ = modulo_escopo.validar(escopo_dados(url2))
            resultados = retestar_achados(
                Travas(escopo2), url2, achados, escopo2.contas_sinteticas)
        finally:
            servidor2.shutdown(); servidor2.server_close()
        self.assertTrue(resultados[0]["resolvido"], resultados)

    def test_reteste_nao_fecha_se_correcao_quebra_funcao(self):
        servidor2, url2 = subir(quebrado=True)
        try:
            escopo2, _ = modulo_escopo.validar(escopo_dados(url2))
            achado = {"id": "ACH-teste", "classe": "injecao-sql",
                      "rota": "/buscar", "vetor": None}
            resultados = retestar_achados(
                Travas(escopo2), url2, [achado],
                escopo2.contas_sinteticas)
        finally:
            servidor2.shutdown(); servidor2.server_close()
        self.assertFalse(resultados[0]["resolvido"])
        self.assertIn("quebrou o comportamento legítimo",
                      resultados[0]["motivo"])


class TestFaseD(BaseLab):
    def test_sessao_por_conta_e_senha_fora_do_registro(self):
        travas = Travas(self.escopo)
        sessoes, avisos = autenticar(travas, self.url, self.escopo)
        self.assertEqual(len(sessoes), 3)
        self.assertEqual(avisos, [])
        self.assertNotIn("senha-ana", json.dumps(travas.registro))

    def test_sem_esperado_declarado_nao_acusa(self):
        dados = escopo_dados(self.url)
        dados["matriz"] = [{"rota": "/admin/usuarios",
                            "acao": "função de admin",
                            "marcador": "area-administrativa"}]
        dados["playbooks"] = []
        dados["upload_autenticado"] = []
        escopo, _ = modulo_escopo.validar(dados)
        relatorio = executar(escopo)
        self.assertFalse(any(a["classe"] == "autorizacao-autenticada"
                             for a in relatorio["achados_provados"]))
        self.assertTrue(any("sem esperado declarado" in n["motivo"]
                            for n in relatorio["nao_confirmados"]))

    def test_escrita_sem_autorizacao_nao_executa(self):
        dados = escopo_dados(self.url, escrita_autorizada=False)
        dados["playbooks"] = []
        dados["upload_autenticado"] = []
        escopo, _ = modulo_escopo.validar(dados)
        relatorio = executar(escopo)
        self.assertFalse(any(a.get("vetor") == "escrita-cruzada"
                             for a in relatorio["achados_provados"]))
        self.assertTrue(any("escrita_autorizada" in n["motivo"]
                            for n in relatorio["nao_confirmados"]))

    def test_caixa_email_local_e_link_do_escopo(self):
        with CaixaLocal() as caixa:
            Manipulador.caixa_smtp = ("127.0.0.1", caixa.porta)
            travas = Travas(self.escopo)
            dados = urllib.parse.urlencode(
                {"email": "ana@teste.local"}).encode()
            status, _, _ = travas.requisitar(
                self.url + "/cadastro", metodo="POST", dados=dados,
                cabecalhos={"Content-Type":
                            "application/x-www-form-urlencoded"})
            self.assertEqual(status, 200)
            self.assertEqual(len(caixa.mensagens), 1)
            status, corpo, recusados = caixa.abrir_link_do_escopo(travas)
            self.assertEqual(status, 200)
            self.assertIn("verificado", corpo)
            self.assertEqual(recusados, [])


class TestFaseE(BaseLab):
    def test_playbooks_nao_acusam_rotas_seguras(self):
        travas = Travas(self.escopo)
        sessoes, _ = autenticar(travas, self.url, self.escopo)
        mapa = {}
        for nome in ("preco-cliente", "cupom-reutilizado",
                     "confirmacao-pagamento", "liberacao-premium",
                     "salto-etapa", "repeticao-operacao"):
            playbook = carregar(nome)
            mapa[playbook["rota"]] = playbook["rota"] + "-seguro"
            for passo in playbook["passos"] + \
                    playbook["controle_benigno"]["passos"]:
                if passo["rota"].endswith("/verificar"):
                    continue
                mapa[passo["rota"]] = passo["rota"] + "-seguro"
        achados, nao, conselhos = executar_playbooks(
            travas, self.url, self.escopo, sessoes, mapa_rotas=mapa)
        self.assertEqual(achados, [], nao)
        self.assertEqual(len(conselhos), 6)

    def test_playbook_fora_do_escopo_recusado_na_validacao(self):
        playbook = carregar("preco-cliente")
        playbook["passos"][0]["rota"] = "/fora"
        dados = escopo_dados(self.url, rotas_permitidas=["/loja"])
        escopo, _ = modulo_escopo.validar(dados)
        erros = validar(playbook, Travas(escopo), self.url)
        self.assertTrue(any("fora do escopo" in e for e in erros))


class TestFaseF(BaseLab):
    def test_tres_formatos_mesma_fonte_e_sem_segredo(self):
        relatorio = executar(self.escopo)
        dados = json.loads(para_json(relatorio))
        markdown = para_markdown(relatorio)
        pdf = para_pdf(relatorio)
        self.assertEqual(dados["resumo"]["provados"], 22)
        self.assertIn("Resumo executivo", markdown)
        self.assertIn("Orçamento aprovado", markdown)
        self.assertIn("Encadeamento provado", markdown)
        self.assertTrue(pdf.startswith(b"%PDF-1.4"))
        self.assertIn(b"%%EOF", pdf)
        for texto in (para_json(relatorio), markdown):
            self.assertNotIn("senha-ana", texto)
            self.assertNotIn("dado-privado-do-bruno", texto)
        self.assertTrue(relatorio["cadeias_provadas"])
        self.assertTrue(relatorio["grafo"]["nos"])


class TestFaseG(BaseLab):
    def test_proxy_bloqueia_fora_do_escopo_e_respeita_teto(self):
        dados = escopo_dados(self.url, limites={"max_requisicoes": 2})
        escopo, _ = modulo_escopo.validar(dados)
        ferramenta = (
            "import os, urllib.request\n"
            "proxy = urllib.request.ProxyHandler("
            "{'http': os.environ['http_proxy']})\n"
            "abridor = urllib.request.build_opener(proxy)\n"
            "for url in [%r, 'http://exemplo.com/', %r, %r]:\n"
            "    try:\n"
            "        print(url, abridor.open(url, timeout=5).status)\n"
            "    except Exception as exc:\n"
            "        print(url, 'recusado', getattr(exc, 'code', type(exc).__name__))\n"
        ) % (self.url + "/", self.url + "/ola", self.url + "/buscar")
        saida, registro = executar_ferramenta(
            [sys.executable, "-c", ferramenta], escopo,
            identificador="exec-teste")
        resultados = [r["resultado"] for r in registro]
        self.assertIn("HTTP 200", resultados)
        self.assertTrue(any("host fora do escopo" in r for r in resultados))
        self.assertTrue(any("teto" in r for r in resultados))
        self.assertIn("recusado", saida)

    def test_saida_de_scanner_vira_hipotese_nao_achado(self):
        saida = "\n".join([
            json.dumps({"template-id": "sqli-test",
                        "matched-at": self.url + "/buscar"}),
            json.dumps({"template-id": "xss-test",
                        "matched-at": self.url + "/rota-nao-inventariada"}),
            "linha sem url",
        ])
        hipoteses = importar_hipoteses_scanner(saida, ["/buscar"])
        self.assertEqual(len(hipoteses), 1)
        self.assertEqual(hipoteses[0]["classe"], "injecao-sql")
        self.assertEqual(hipoteses[0]["origem"], "scanner-externo")


if __name__ == "__main__":
    unittest.main()
