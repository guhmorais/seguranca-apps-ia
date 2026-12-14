# 09 — Headers, CORS e configuração

OWASP A02 (Security Misconfiguration).

## O que procurar
- Sem HTTPS ou com conteúdo misto; sem HSTS.
- Política de origens incompatível com a sensibilidade da resposta.
- Sem CSP (ou CSP com `unsafe-inline` em tudo), sem `X-Content-Type-Options`,
  página embutível em iframe alheio (clickjacking: falta `frame-ancestors`).
- Erro detalhado em produção (stack trace, query, caminho de arquivo).
- Painel/admin de ferramenta (banco, fila, storage) exposto na internet.
- Ambiente de teste/dev com dado real e proteção fraca.

## Correção
- HTTPS sempre + HSTS; headers de segurança no servidor/framework.
- CORS allowlist explícita das origens do próprio app.
- Erro genérico para o usuário, detalhe só no log (módulo 12).

## Controle C09 · Navegador

Diferencie páginas públicas de respostas privadas. O navegador bloqueia leitura com credenciais e origem curinga. Verifique origens explícitas, proteção CSRF e autorização do servidor separadamente.

### Evidência para revisão

Configuração por ambiente com justificativa para origens, CSP e cookies.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
