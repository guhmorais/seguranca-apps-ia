# Nota de revisão — merge parcial da 2.0 (branch para revisão)

Base: `main` + partes selecionadas da branch `atualizacao/v2.0`.
Nada disto entra na `main` sem revisão e aprovação.

## O que entrou (melhoria útil)

- Scanner local endurecido (`local_scan.py` + `scan-segredos.py`): leitura
  sem seguir symlink, recusa hardlink/FIFO/especial, limites e orçamento,
  nunca retorna o conteúdo do segredo.
  **Correção:** binário/imagem/PDF omitido é omissão esperada e não bloqueia
  mais o parecer; omissão suspeita (link, especial, ilegível) continua
  bloqueando.
- Matriz `controles.csv` (C01–C30) + seção de controle nos módulos 01–12.
- Módulos novos 14–30, aprofundados no padrão dos módulos 01–12.
- Relatórios cifrados e indicadores (`reports.py`: cobertura, MTTR,
  reabertos, CSV/SARIF/painel), com scrypt reforçado (n=131072) e PDF
  paginado.
- Escopo/revisão assinados Ed25519 (`policy.py`, `auditoria.py`) como
  **modo formal opcional**; o fluxo simples continua padrão.
- Endurecimento do orquestrador: cópia privada só dos textos aceitos,
  ambiente mínimo, sem shell, stdin fechado, teto de saída — **mantendo**
  Nmap, testssl.sh, ZAP e Nuclei e o Semgrep com regras `p/default`.
- CI + Dependabot + `.gitignore` + `SECURITY.md`, com as actions em tags
  oficiais (as pinadas por SHA quebravam a largada do CI).
- Benchmark rotulado como experimento.
- Linhas anti-injection no prompt; guia do modo formal como documento
  adicional (`docs/guia-modo-formal.md`).
- Dependências atualizadas e pinadas: `cryptography==51.0.1`,
  `reportlab==5.1.3`.
- Testes adaptados ao resultado final + testes das correções.

## O que foi recusado (não entra)

- Remoção do pentest de rede: módulo 13 completo, modo "pentest autorizado"
  na SKILL.md, `docs/plano-pentest.md` e os scanners de rede **ficam**.
- Substituição de README/SKILL/checklist/modelos pelas versões esvaziadas:
  ficam os da main, com os acréscimos documentados.
- Instalação em pasta separada com nome duplicado: a skill continua
  `seguranca-apps-ia`, um nome só.
