# 02 — Autenticação e sessão

Base: OWASP Cheat Sheets de Authentication, Session Management e Password Storage
(resumo com atribuição; texto completo em cheatsheetseries.owasp.org).

## O que procurar
- Código de login (OTP) de 6 dígitos sem expiração curta e sem limite de tentativas:
  1 milhão de combinações cai em força bruta sem rate limit.
- Senha em texto puro ou hash fraco (MD5/SHA1). Correto: Argon2id ou bcrypt.
- JWT sem expiração, segredo fraco, algoritmo `none` aceito, ou dado sensível no payload.
- Sessão que não expira nem invalida no logout/troca de senha.
- Cookie de sessão sem `HttpOnly`, `Secure` e `SameSite`.
- Recuperação de senha com token previsível, sem expiração ou reutilizável.
- Login que revela se o e-mail existe (enumeração de usuários).
- Conta admin sem 2FA; e-mail do dono sem 2FA (engenharia social entra por aqui).

## Correção
- OTP: expira em 5–10 min, uso único, máximo ~5 tentativas, rate limit por conta e IP.
- Hash forte com salt; política de senha por comprimento, sem regras bobas.
- Sessão curta + refresh rotativo; invalidar no logout e na troca de senha.
- 2FA para admin e para as contas que controlam o deploy (GitHub, provedor, e-mail).
