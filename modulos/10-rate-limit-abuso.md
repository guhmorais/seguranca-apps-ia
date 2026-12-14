# 10 — Rate limit e abuso

## O que procurar
- Login, OTP, recuperação de senha e cadastro sem limite de tentativas.
- API pública sem teto: scraping, enumeração de IDs, custo de IA estourando.
- Endpoint caro (gerar PDF, enviar e-mail/SMS, chamar LLM) sem trava por usuário.
- Sem captcha/desafio onde há abuso automatizado evidente (cadastro em massa).

## Correção
- Rate limit por conta **e** por IP nos pontos sensíveis; backoff progressivo.
- Teto de gasto/uso por usuário em recurso de IA e envio de mensagens.
- Alertas de anomalia (pico de erro de login, de custo, de cadastro).

## Controle C10 · Consumo

Estabeleça cotas por usuário e organização, teto financeiro e política de indisponibilidade do limitador distribuído.

### Evidência para revisão

Testes unitários de orçamento e alertas com custo simulado.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
