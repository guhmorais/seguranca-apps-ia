# Segurança para Apps com IA · 2.0

Revisão defensiva em português para aplicações web, agentes e serviços de dados. O pacote combina um roteiro para IA, uma triagem local por padrões e um fluxo humano de avaliação assinada. Nenhuma chamada a modelos ou serviços externos é feita pelo núcleo.

## Primeiros passos

Use uma cópia confiável da ferramenta, separada do projeto em revisão. Trabalhe em Linux com Python 3.11 ou superior, usuário sem privilégios e uma cópia estável dos arquivos autorizados. A instalação de dependências requer acesso ao índice de pacotes ou a um espelho confiável.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --only-binary=:all: -r requirements.txt
python -I -m unittest discover -s tests -v
python -I scripts/benchmark.py benchmark/exemplo.json
```

Para triagem manual em cópia própria, use `python -I scripts/scan-segredos.py /pasta/autorizada`. Esse utilitário avulso usa só a biblioteca padrão, não exige assinatura nem emite aprovação. A saída contém nomes relativos de arquivos e linhas, por isso mantenha o terminal e os registros privados.

Para parecer formal siga o **[passo a passo da versão 2.0](docs/guia-v2.md)**. O fluxo exige escopo e revisão assinados e produz um pacote privado com PDF executivo, Markdown técnico, painel HTML, CSV, JSON e SARIF.

## Escolha o fluxo

| Objetivo | Entrada |
|---|---|
| Entender a metodologia | [SKILL.md](SKILL.md) |
| Usar com outra IA em ambiente aprovado | [Prompt portátil](prompts/prompt-auditoria.md) |
| Revisão rápida | [Checklist](checklist/checklist-auditoria.md) |
| Revisar controles e evidências | [Matriz de 30 controles](controles.csv) |
| Planejar uma revisão | [Modelo de escopo](relatorio/modelo-escopo.md) |
| Documentar decisões | [Modelo técnico](relatorio/modelo-relatorio.md) |
| Migrar da versão anterior | [Mudanças e limites](docs/plano-pentest.md) |
| Comunicar um problema | [Política de segurança](SECURITY.md) |

### Instalação opcional no Muse

Para ambientes que usam a pasta abaixo, instale em diretório novo. Confira a descoberta da skill no seu cliente. O fluxo Python é independente do Muse.

```bash
dest="$HOME/workspace/custom-skills/seguranca-apps-ia-v2"
mkdir -p "$(dirname "$dest")" && mkdir -m 700 "$dest" &&
cp -R SKILL.md skill.yaml controles.csv README.md LICENSE CREDITS.md SECURITY.md requirements.txt modulos checklist prompts relatorio scripts docs benchmark tests "$dest/"
```

## Como interpretar os resultados

| Saída | Código | Significado |
|---|---:|---|
| NO_MATCH | 0 | Triagem sem correspondências nos arquivos lidos |
| APPROVED | 0 | Parecer assinado dentro do escopo revisado |
| FINDINGS | 1 | Candidato local ou falha de controle |
| INCOMPLETE | 2 | Arquivos omitidos, árvore vazia ou controle obrigatório pendente |
| ERROR | 3 | Entrada ou processamento inválido |
| BLOCKED | 4 | Política ou autorização recusada |

O rascunho reflete somente a leitura local. A CLI também usa código 2 para erro de sintaxe dos argumentos. Se houver omissão e alerta ao mesmo tempo, a cobertura incompleta tem precedência e o alerta permanece no JSON.

### Limites

- Exclui diretórios .git, .venv, venv, vendor, node_modules e __pycache__. A contagem de exclusões é separada. O histórico Git, serviços publicados e dependências instaladas não são certificados.
- A triagem lê texto UTF-8 até 1.000.000 bytes por arquivo. Links, arquivos especiais, binários e erros ficam como omissões. Orçamento de 25 mil entradas de arquivos, aproximadamente 250 MB de leitura, 60 níveis e mil alertas. Use cópia imutável em ambiente isolado. Não há sandbox de sistema operacional embutida.
- A matriz associa temas a capítulos do ASVS 5.0.0. Não equivale à verificação de todos os requisitos do padrão. A indicação de stack por palavras e manifestos é apenas uma pista.
- O parecer depende da veracidade das referências assinadas. Não libera deploy, não mede conformidade legal e não garante ausência de problemas. O [orquestrador local](docs/guia-v2.md#9-análises-locais-complementares) aceita Semgrep, Trivy e scan-segredos com escopo assinado.

## O que veio de cada fonte

| Fonte | O que foi assimilado |
|---|---|
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) (MIT) | Método: modos de operação (orientação, auditoria completa, revisão de diff, modelo de ameaças), princípio "fronteira + resultado", separar prioridade de certeza, verificação independente de cada achado, menor correção eficaz |
| [engrshoaibh/owasp-security-audit-skill](https://github.com/engrshoaibh/owasp-security-audit-skill) (Apache-2.0) | Mapeamento OWASP (Top 10, ASVS, API Top 10, LLM Top 10), modos rápido/completo/seguro-desde-o-início, intake de repositório desconhecido, rubrica de severidade |
| [luigimorel/software-audit-skill](https://github.com/luigimorel/software-audit-skill) (MIT) | Regra central "nunca confie no cliente", categorias práticas pré-produção (dinheiro/preço, BaaS, rate limit), formato de relatório com veredito e "corrija primeiro" |
| [OWASP CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries) (CC BY-SA 4.0) | Base de conhecimento por tema (autenticação, sessão, XSS, upload, senhas...), resumida com atribuição — conteúdo completo no site oficial |
| [qazbnm456/awesome-web-security](https://github.com/qazbnm456/awesome-web-security) (sem licença declarada) | Apenas referência/link para aprofundamento; nada copiado |
| Checklist local do Gustavo (14 itens) | Módulo `checklist/` — os 14 testes clássicos em app feito com IA, expandidos com as camadas extras |

Detalhes e licenças em [CREDITS.md](CREDITS.md).
