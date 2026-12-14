# Checklist executável de auditoria — apps feitos com IA

Os 14 testes clássicos (origem: reel de Yago Rocha, @o.yagorocha) expandidos
com verificação/correção e as camadas extras assimiladas das fontes em
`../CREDITS.md`. Marque item a item; "não se aplica" exige justificativa
(ex.: sem upload, sem pagamento). Módulo de referência entre parênteses.

## Os 14 itens

### 1. Rota /admin acessível (módulo 01)
- [ ] `/admin` deslogado e como usuário comum: bloqueia (403/redirect).
- [ ] Proteção no servidor, não só link escondido no menu.

### 2. Trocar o ID na URL — IDOR (módulo 01)
- [ ] ID trocado na URL/API não lê, edita nem apaga dado de outra pessoa.
- [ ] Testado também em exportar, anexos e endpoints secundários.

### 3. Chave de API exposta no navegador (módulo 04)
- [ ] Nenhuma chave secreta no front-end/bundle (DevTools → Sources/Network).
- [ ] Chave pública só onde o backend tem regra de acesso.

### 4. Mudar o preço (módulo 05)
- [ ] Preço alterado no cliente não muda o valor cobrado; servidor busca no banco.

### 5. Manipular o carrinho (módulo 05)
- [ ] Quantidade negativa/zero/absurda não gera desconto nem crédito.
- [ ] Total recalculado no servidor.

### 6. Fingir Pix pago (módulo 05)
- [ ] Requisição manual não marca pedido como pago.
- [ ] Webhook com assinatura verificada; idempotência ok.

### 7. Cupom usado várias vezes (módulo 05)
- [ ] Mesmo cupom não acumula; total nunca negativo; uso único registrado.

### 8. Premium liberado no navegador (módulo 05)
- [ ] `localStorage`/cookie alterado não libera recurso pago; plano vem do banco.

### 9. Admin no cadastro (módulo 01)
- [ ] `role=admin`/`is_admin=true` no cadastro é ignorado pelo servidor.

### 10. Código de login adivinhável (módulos 02, 10)
- [ ] OTP expira em 5–10 min, uso único, limite de tentativas, rate limit.

### 11. IA ignorando instruções (módulo 06)
- [ ] Prompt injection não gera reembolso, desconto nem vazamento.
- [ ] Ação sensível passa por regra no backend/aprovação humana.

### 12. Script no nome de usuário — XSS (módulo 03)
- [ ] `<script>alert('oi')</script>` cadastrado não executa em nenhuma tela.

### 13. Senhas no GitHub (módulo 04)
- [ ] Sem `.env`, senha, chave ou token no repo nem no histórico.
- [ ] Scanner de segredos rodado (`../scripts/scan-segredos.py`).

### 14. Banco aberto — RLS/Rules (módulo 07)
- [ ] Supabase: RLS ativo em toda tabela, política por dono, testado com anon key.
- [ ] Firebase: Rules por dono, negar por padrão, testado com outro usuário.

## Camadas extras

### Autenticação e sessão (módulo 02)
- [ ] Senha com Argon2id/bcrypt; JWT/sessão com expiração e invalidação no logout.
- [ ] Cookie `HttpOnly` + `Secure` + `SameSite`; 2FA no admin e nas contas de deploy.

### Injeção além do XSS (módulo 03)
- [ ] SQL parametrizado; sem concatenação; exportação CSV sem fórmula executável.

### Dependências (módulo 08)
- [ ] `npm audit`/equivalente sem vulnerabilidade alta conhecida; lockfile versionado.
- [ ] Pacote novo revisado (dono, scripts de instalação).

### Headers e configuração (módulo 09)
- [ ] HTTPS + HSTS; CSP; CORS allowlist; erro genérico em produção.

### Rate limit e abuso (módulo 10)
- [ ] Login/OTP/cadastro/API de IA com limite por conta e IP; teto de custo de IA.
- [ ] Anti-robô em camadas: honeypot, tempo mínimo de formulário, captcha só sob suspeita (não para todo mundo), validação no servidor; humano legítimo passa sem desafio.

### Upload (módulo 11)
- [ ] Tipo conferido pelo conteúdo, tamanho limitado, nome gerado, bucket privado.

### Operação (módulo 12)
- [ ] Log de acesso admin e login falho, sem segredo no log.
- [ ] Backup automático com restauração testada.
- [ ] Alerta de anomalia (login admin novo, pico de custo/erro).

## Veredito
- [ ] Nenhum item crítico/alto aberto → pode publicar, com hardening agendado.
- [ ] Item crítico aberto → corrigir antes de publicar/continuar no ar.

## Pentest autorizado (opcional, módulo 13)
- [ ] Autorização escrita do dono e escopo registrado (`../relatorio/modelo-escopo.md`).
- [ ] Varredura rodada (`../scripts/pentest-autorizado.py`, simulação antes de executar).
- [ ] Cada achado de ferramenta verificado humanamente antes de reportar.
