# 17 — Privacidade e LGPD

Privacidade aqui é engenharia, não só texto jurídico: **coletar menos,
guardar por menos tempo e conseguir apagar de verdade.** A base legal e os
prazos formais quem valida é o responsável pelo tratamento; a auditoria
confere se o sistema consegue cumprir o que a política promete.

## O que procurar
- Coleta além da finalidade: CPF, localização ou contato pedidos "porque um
  dia pode precisar", analytics/pixel enviando dado pessoal a terceiro.
- Prompt de IA com dado pessoal desnecessário (nome, documento, conversa
  inteira) indo para provedor sem registro de retenção (módulo 06).
- Log e backup guardando dado pessoal para sempre, sem prazo de retenção.
- Exclusão que apaga só a tabela principal: sobram cópia em backup, índice
  de busca, embedding do RAG (módulo 19) e exportação antiga.
- Exportação/portabilidade inexistente ou que vaza dado de outra pessoa
  junto (módulo 01).
- Consentimento pré-marcado, caixa única para finalidades diferentes ou
  revogação impossível na prática.

## Correção
- Inventário por categoria: origem, finalidade, destino (inclui
  subprocessadores e provedor de IA), quem acessa, retenção e exclusão.
- Minimização na origem: não coletar, mascarar/pseudonimizar em log e
  relatório, separar dado de teste de dado real.
- Exclusão propagada e testada: banco, storage, índice, embedding e cache,
  com regra clara para o que fica em backup até expirar.
- Canal do titular funcionando: acesso, correção, exportação e exclusão com
  prazo e responsável definidos.

## Armadilhas comuns
- Política de privacidade copiada prometendo o que o sistema não faz.
- "Anonimizado" que continua identificável cruzando dois campos.
- Apagar a conta e manter o dado "para análise" sem base nem prazo.

## Controle C17 · Privacidade

Mapeie origem, finalidade, destino, acesso, retenção e exclusão por categoria. Valide a base legal com o responsável e inclua cópias de segurança.

### Evidência para revisão

Inventário pseudonimizado com responsável, prazo e referência da decisão.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
