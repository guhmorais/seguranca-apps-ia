# 03 — Injeção e XSS

OWASP A05 (Injection) na edição 2025; clássico desde sempre.

## O que procurar
- SQL montado com concatenação de string em vez de query parametrizada.
- XSS: texto do usuário (nome, comentário, bio) exibido sem escape em alguma tela —
  inclusive painel admin, e-mail HTML e PDF gerado. Teste clássico:
  `<script>alert('oi')</script>` no nome de usuário.
- `dangerouslySetInnerHTML` / `v-html` / `innerHTML` com dado do usuário.
- Injeção de comando (shell), de template (SSTI), NoSQL (`{"$gt": ""}` no login).
- CSV injection: exportação que abre no Excel executando fórmula (`=cmd|...`).

## Correção
- Queries parametrizadas/ORM com binding; nunca concatenar entrada em SQL/comando.
- Escape de saída por padrão do framework; sanitizar (ex.: DOMPurify) quando HTML
  do usuário for requisito real.
- Validar entrada por tipo/formato no servidor (allowlist, não blocklist).
- CSP como camada extra (módulo 09), não como correção principal.

## Controle C03 · Saída segura

Distinga texto, atributo HTML, URL, script e planilha. Aplique codificação no destino e parametrização no acesso a dados.

### Evidência para revisão

Testes de renderização com texto sintético, incluindo exportações.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
