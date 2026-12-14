# 25 — Continuidade

Backup que nunca restaurou é esperança, não plano. Continuidade responde:
quanto dado pode perder (RPO), em quanto tempo volta (RTO) e quem executa —
inclusive se o provedor principal cair ou a conta for perdida.

## O que procurar
- Backup na mesma conta/servidor do sistema: ransomware, exclusão ou conta
  bloqueada levam os dois juntos.
- Restauração nunca testada, ou testada sem cronometrar e sem conferir
  integridade (registro faltando, arquivo quebrado, migração pendente).
- Dependência única esquecida: domínio/DNS, e-mail que recebe recuperação,
  meio de pagamento, provedor de IA, chave de criptografia (módulo 16).
- Segredo necessário para restaurar guardado só dentro do sistema que caiu.
- Fila/webhook sem plano de retomada: evento acumulado reprocessa duplicado
  ou se perde na volta (módulos 27 e 29).
- Exportação dos dados impossível fora do provedor (BaaS sem saída testada).

## Correção
- RPO/RTO definidos por serviço, em linguagem de negócio ("perder no
  máximo X horas de pedido, voltar em Y horas").
- Cópia fora da conta principal, com retenção e proteção contra exclusão;
  restauração periódica em ambiente isolado, cronometrada e conferida.
- Roteiro de recuperação com acessos e segredos guardados fora do sistema,
  testado por quem executaria de verdade.
- Plano B mínimo para dependência crítica: exportação regular dos dados e
  caminho alternativo para o essencial continuar.

## Armadilhas comuns
- "Backup concluído" no painel sem nunca ter restaurado um registro sequer.
- Snapshot no mesmo provedor contado como cópia de segurança completa.
- Restaurar banco antigo por cima de produção sem isolar e conferir antes.

## Controle C25 · Continuidade

Defina perda máxima de dados e tempo de recuperação por serviço. Restaure cópias em ambiente isolado e confirme integridade antes da liberação.

### Evidência para revisão

Resultado datado de restauração com RPO e RTO observados.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
