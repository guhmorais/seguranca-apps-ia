"""Testes do orquestrador (fluxo simples padrão) e das correções do merge.

O modo formal assinado é opcional e testado em test_v2.py. Aqui: travas do
pentest autorizado, scanners de rede presentes, simulação sem execução e a
correção de que binário/imagem omitido não bloqueia o parecer.
"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE / "scripts"))
from local_scan import scan, status  # noqa: E402

ORQ = BASE / "scripts" / "pentest-autorizado.py"


class Orquestrador(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.root = self.base / "app"
        self.root.mkdir()
        (self.root / "app.py").write_text("print('oi')\n")
        self.escopo = self.base / "escopo.md"
        self.escopo.write_text(f"Alvo: {self.root}\nAlvo: https://exemplo.com\n")

    def run_orq(self, *args):
        return subprocess.run([sys.executable, str(ORQ), *args],
                              capture_output=True, text=True, timeout=30)

    def test_recusa_sem_autorizacao(self):
        r = self.run_orq("--alvo", str(self.root), "--escopo", str(self.escopo))
        self.assertEqual(r.returncode, 2)
        self.assertIn("RECUSADO", r.stderr)

    def test_recusa_fora_do_escopo(self):
        r = self.run_orq("--alvo", str(self.base), "--escopo", str(self.escopo),
                         "--confirmo-autorizacao")
        self.assertEqual(r.returncode, 2)

    def test_simulacao_codigo(self):
        r = self.run_orq("--alvo", str(self.root), "--escopo", str(self.escopo),
                         "--confirmo-autorizacao")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("simulação", r.stdout)
        for nome in ("semgrep", "trivy", "scan-segredos"):
            self.assertIn(nome, r.stdout)

    def test_simulacao_web_mantem_scanners_de_rede(self):
        r = self.run_orq("--alvo", "https://exemplo.com",
                         "--escopo", str(self.escopo), "--confirmo-autorizacao")
        self.assertEqual(r.returncode, 0, r.stderr)
        for nome in ("nmap", "testssl", "zap-baseline", "nuclei"):
            self.assertIn(nome, r.stdout)

    def test_execucao_scan_segredos_snapshot(self):
        (self.root / "config.py").write_text("senha=" + "ficticio" * 3 + "\n")
        saida = self.base / "rel"
        r = self.run_orq("--alvo", str(self.root), "--escopo", str(self.escopo),
                         "--confirmo-autorizacao", "--executar",
                         "--ferramentas", "scan-segredos", "--saida", str(saida))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((saida / "resumo.md").exists())
        self.assertIn("snapshot", r.stdout)


class Omissoes(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        (self.root / "app.py").write_text("print('oi')\n")

    def test_binario_nao_bloqueia(self):
        (self.root / "foto.png").write_bytes(b"\x89PNG\0\1\2")
        (self.root / "doc.pdf").write_bytes(b"%PDF\0\xff\xfe")
        r = scan(self.root)
        self.assertEqual(r["skipped_expected"], 2)
        self.assertEqual(status(r), ("NO_MATCH", 0))

    def test_symlink_continua_bloqueando(self):
        fora = self.root.parent / "fora.txt"
        fora.write_text("x")
        (self.root / "link.txt").symlink_to(fora)
        r = scan(self.root)
        self.assertEqual(status(r)[0], "INCOMPLETE")


if __name__ == "__main__":
    unittest.main()
