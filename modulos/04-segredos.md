# 04 — Segredos e chaves

## O que procurar
- Chave secreta no front-end/bundle (DevTools → Sources/Network): chave de IA,
  service role do Supabase, secret key de pagamento, token de admin.
- `.env` versionado no GitHub — inclusive no **histórico** de commits.
- Senha/chave hardcoded no código, em log, em mensagem de erro, em screenshot.
- Chave "pública" tratada como proteção: anon key do Supabase e publishable key
  só são seguras se o backend tiver regras (módulo 07).

## Correção
- Segredo só em variável de ambiente do servidor / cofre do provedor.
- `.gitignore` com `.env*` desde o primeiro commit.
- **Vazou = rotacionar.** Apagar do código não desvaza: quem clonou, tem.
  Ordem: gerar nova → trocar no provedor → revogar a antiga → limpar histórico.
- Varredura: `scripts/scan-segredos.py` desta skill + scanner do provedor git.

## Controle C04 · Segredos

Registre proprietário, finalidade, cofre, expiração e responsável pela rotação. Revogue credenciais expostas e investigue o uso. Inclua o histórico em uma revisão separada.

### Evidência para revisão

Referência ao cofre sem valores, última rotação e evidência separada sobre histórico.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
