# 12 — Logs, backup e operação

Segurança também é conseguir perceber e se recuperar.

## O que procurar
- Sem log de acesso administrativo, login falho, mudança de papel/pagamento.
- Log guardando senha, token ou dado pessoal desnecessário.
- Sem backup automático — ou backup nunca testado restaurando.
- Contas que controlam o app (GitHub, provedor, e-mail, banco) sem 2FA ou
  compartilhadas com senha única.
- Sem alerta: invasão ou abuso só aparece quando o cliente reclama.

## Correção
- Log de evento de segurança (quem, o quê, quando), sem segredo no log.
- Backup automático com retenção e **teste de restauração** periódico.
- 2FA em tudo que controla deploy/dado; menor privilégio por pessoa/serviço.
- Alerta simples para anomalia (login admin novo, pico de erro/custo).

## Controle C12 · Operação

Defina acesso, retenção, integridade, horário e minimização dos logs. Inclua falhas sem dados brutos e alertas acionáveis.

### Evidência para revisão

Amostra sanitizada e registro de restauração controlada.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
