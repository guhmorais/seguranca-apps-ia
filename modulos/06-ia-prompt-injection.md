# 06 — IA no app e prompt injection

OWASP Top 10 para LLMs: prompt injection é o item nº 1.

## O que procurar
- Chat de suporte que obedece "ignore as instruções anteriores" e concede
  reembolso, desconto, dado de outro cliente ou a própria instrução do sistema.
- IA com ferramenta (tool) poderosa sem trava: apagar, enviar e-mail, consultar
  banco inteiro, executar código — decidindo sozinha a partir de texto do usuário.
- RAG que mistura documentos de clientes diferentes no mesmo índice sem filtro
  por dono (vaza contexto alheio na resposta).
- Saída da IA renderizada como HTML sem escape (XSS via modelo) ou executada.
- Custo sem teto: endpoint de IA público sem rate limit vira conta de API alheia.

## Correção
- IA **propõe**, regra de negócio no backend **dispõe**: ação sensível exige
  validação determinística e, se preciso, aprovação humana.
- Menor privilégio nas ferramentas da IA; separar instrução do sistema de dado
  do usuário; tratar saída do modelo como entrada não confiável.
- RAG com filtro por dono/tenant na busca, igual a qualquer consulta (módulo 01).
- Rate limit e teto de gasto por usuário/IP no endpoint de IA (módulo 10).

## Controle C06 · IA generativa

Separe instruções de documentos, e-mails e anexos. Minimize dados enviados, valide a resposta por esquema e exija fontes para decisões. Não coloque segredos no prompt.

### Evidência para revisão

Mapa de provedores, retenção, revisão humana e teste de resposta sem fonte.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
