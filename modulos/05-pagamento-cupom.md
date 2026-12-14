# 05 — Pagamento, preço, cupom e premium

Regra central aplicada a dinheiro: **o servidor decide valor, desconto e status.**
O cliente só diz *o que* quer comprar, nunca *por quanto* nem *se pagou*.

## O que procurar
- Preço vindo do front-end aceito no fechamento (mudar pra R$ 0,01 no DevTools).
- Carrinho com quantidade negativa/zero gerando crédito; total não recalculado.
- Pix/cartão marcado como pago por requisição manual do cliente.
- Webhook de pagamento sem verificação de assinatura (forjável por qualquer um).
- Cupom reutilizável, acumulável ou capaz de deixar total negativo.
- Premium liberado por `localStorage`/cookie/estado do cliente.
- Reembolso/estorno sem regra no backend (inclusive via IA de suporte — módulo 06).

## Correção
- Preço buscado no banco no servidor; total sempre recalculado lá; piso em zero.
- Status de pagamento só muda por webhook com assinatura verificada ou consulta
  direta ao provedor; idempotência para webhook repetido não duplicar liberação.
- Cupom: validação no servidor, uso único por usuário registrado, sem acumular.
- Plano do usuário vem do banco, conferido no servidor a cada recurso pago.

## Controle C05 · Pagamentos

Vincule confirmação a pedido, moeda, valor e recebedor. Trate repetição e eventos fora de ordem de forma transacional.

### Evidência para revisão

Conciliação simulada incluindo estorno e confirmação duplicada.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
