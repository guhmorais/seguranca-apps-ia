# 01 — Controle de acesso e IDOR

A falha nº 1 de app feito com IA (OWASP A01 — Broken Access Control).
Pergunta-guia: **o servidor confere, em toda requisição, quem é o usuário e se
aquele objeto é dele?** Esconder botão/rota no front-end não é controle.

## O que procurar
- Rota `/admin` (e `/dashboard`, `/painel`) acessível deslogado ou como usuário comum.
- IDOR: trocar ID na URL/API (`/pedidos/123` → `124`) lê/edita/apaga dado alheio.
  Testar leitura, edição, exclusão e endpoints "secundários" (exportar, anexos).
- Cadastro aceitando `role=admin` / `is_admin=true` vindo do cliente (mass assignment).
- Endpoint que confia em `user_id` enviado no corpo em vez do token/sessão.
- Listagens que vazam tudo e filtram no front-end ("baixa todos, mostra os meus").
- Multi-tenant sem isolamento: empresa A enxerga dado da empresa B trocando um parâmetro.

## Correção
- Autorização no servidor, em toda rota e endpoint, negando por padrão.
- Toda consulta filtra pelo dono: `WHERE id = ? AND user_id = usuario_logado`.
- Papel definido só pelo servidor; ignore campos de papel vindos do cliente.
- IDs não sequenciais (UUID) ajudam contra enumeração, mas **não substituem** a checagem.

## Controle C01 · Acesso

Cruze organização, papel, objeto e operação. Inclua suporte delegado, anexos e exportações.

### Evidência para revisão

Matriz de acesso e testes de negação para duas organizações fictícias.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
