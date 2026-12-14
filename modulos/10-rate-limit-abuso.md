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

## Checklist anti-robô (sem barrar humano)

Captcha para todo mundo é o erro clássico: falso positivo barra humano
legítimo e o cadastro morre. Anti-robô bom é em camadas, do leve ao pesado,
e o desafio visual é a última, não a primeira.

- [ ] **Limite de tentativas** por IP **e** por conta em login, cadastro,
  OTP e recuperação de senha, com espera progressiva. Robô vive de volume.
- [ ] **Captcha só sob suspeita**: desafio aparece quando o comportamento
  parece robô (rajada, erro repetido, rede de datacenter), não para quem
  chegou normal. Baixo atrito: Cloudflare Turnstile.
- [ ] **Campo-armadilha (honeypot)** invisível no formulário: humano não vê
  e não preenche; robô preenche tudo que encontra. Preencheu, descarta em
  silêncio, sem avisar o motivo.
- [ ] **Tempo mínimo de preenchimento**: envio em fração de segundo não foi
  digitado por gente; segurar ou descartar.
- [ ] **Validação sempre no servidor**: trava só no navegador é enfeite,
  robô ignora a tela e fala direto com a API. Limite, honeypot e tempo
  conferem no backend.
- [ ] **Atestado do app** onde couber: no Firebase, App Check prova que a
  chamada veio do seu app/site antes de aceitar a requisição.

### Como testar
- Enviar o formulário rápido demais e com o honeypot preenchido: os dois
  têm de ser recusados ou descartados.
- Disparar rajada de tentativas de login/cadastro: o limite tem de segurar
  com espera progressiva, sem derrubar o serviço.
- Fazer o fluxo normal, como humano, em rede comum: tem de passar sem
  captcha. Se humano legítimo é barrado, a camada está pesada demais.

## Controle C10 · Consumo

Estabeleça cotas por usuário e organização, teto financeiro e política de indisponibilidade do limitador distribuído.

### Evidência para revisão

Testes unitários de orçamento e alertas com custo simulado.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
