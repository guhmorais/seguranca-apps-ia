# 08 — Dependências e supply chain

OWASP A03 (Software Supply Chain Failures) na edição 2025.

## O que procurar
- Dependência desatualizada com CVE conhecida (`npm audit`, `pip-audit`).
- Pacote abandonado, typosquatting (nome quase igual ao famoso), script de
  `postinstall` suspeito em pacote novo.
- Lockfile ausente ou ignorado; CI que instala "latest" sem pin.
- GitHub Actions com action de terceiro sem pin por SHA e permissão ampla.
- Repositório de terceiro prestes a rodar: scripts de instalação, chamadas de
  rede, pedido de credencial (modo intake da skill).

## Correção
- Atualizar dependências com rotina (Dependabot/Renovate), lockfile versionado.
- Revisar pacote novo antes de adicionar: dono, idade, downloads, scripts.
- CI com menor privilégio; segredos de CI fora de PR de fork.

## Controle C08 · Dependências

Registre origem, versão, integridade, licença e manutenção. Gere inventário de componentes e revise atualizações com prazo e responsável.

### Evidência para revisão

SBOM e lockfile ligados ao commit avaliado.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
