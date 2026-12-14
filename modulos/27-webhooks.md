# 27 — Webhooks

Webhook é endpoint público que muda estado — pagamento aprovado, plano
liberado. Sem assinatura conferida, qualquer um forja o evento; sem
idempotência, o evento legítimo repetido cobra/libera duas vezes.

## O que procurar
- Endpoint aceitando evento sem verificar assinatura do provedor, ou
  comparando segredo de forma caseira e vazável por tempo de resposta.
- Replay: evento antigo capturado e reenviado depois, sem janela temporal
  nem registro de evento já processado.
- Duplicação: provedor reenvia (é o comportamento normal em falha) e o
  efeito repete — crédito, e-mail, liberação de premium (módulo 05).
- Ordem presumida: "cancelado" chegando antes de "aprovado" e o estado
  final ficando errado.
- Confiar no valor/status do corpo sem reconferir no provedor quando o
  efeito é dinheiro ou acesso.
- Webhook de saída para URL cadastrada pelo usuário sem trava: o servidor
  chamando endereço interno (SSRF) ou virando amplificador de requisição.
- Responder sucesso antes de gravar o evento: cai o processo, perde o fato.

## Correção
- Verificar assinatura com a biblioteca do provedor sobre o corpo bruto
  (antes de interpretar o JSON), com segredo próprio por ambiente/cliente.
- Idempotência no banco: identificador do evento único, efeito aplicado uma
  vez só, mesmo com reenvio simultâneo (módulo 29).
- Gravar o evento recebido e processar por fila com nova tentativa;
  transição de estado tolerante a evento fora de ordem.
- Saída: validar destino, bloquear endereço privado/interno e limitar taxa
  e tempo de resposta.

## Armadilhas comuns
- Deduplicar só em memória: reiniciou o servidor, duplicou o efeito.
- Conferir assinatura depois que o framework já alterou o corpo da
  requisição — a assinatura nunca bate e alguém "desliga para funcionar".
- Tratar retry do provedor como ataque e bloquear a origem legítima.

## Controle C27 · Webhooks

Valide assinatura com biblioteca do provedor e registre idempotência, ordenação, janela temporal e tratamento de falha de entrega.

### Evidência para revisão

Teste local de reprocessamento sem duplicação de efeito.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
