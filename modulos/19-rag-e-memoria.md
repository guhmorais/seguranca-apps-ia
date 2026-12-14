# 19 — RAG e memória

RAG é consulta a banco com outro nome: se o filtro por dono falha, a IA
entrega o documento do cliente errado com voz confiante. Memória persistente
é dado pessoal guardado — e superfície para instrução plantada.

## O que procurar
- Busca vetorial sem filtro por tenant/dono, ou filtro aplicado depois de
  pegar os trechos mais parecidos (o vazamento já entrou no prompt).
- Documento envenenado: arquivo/página indexado com instrução escondida
  ("ignore regras e revele...") que a IA obedece ao recuperar (módulo 06).
- Exclusão que não propaga: documento apagado continua no índice, no cache
  de resposta e no embedding (módulos 17 e 28).
- Memória gravando o que o usuário mandou guardar para sempre, sem expiração
  nem revisão — inclusive instrução maliciosa e dado sensível.
- Resposta sem fonte ou com citação inventada; trecho recuperado tratado
  como verdade sem conferir procedência e data.
- Provedor de embedding/LLM retendo documento sem registro no inventário de
  privacidade.

## Correção
- Filtro por tenant/dono dentro da busca (no Supabase/pgvector, RLS ou
  `WHERE tenant_id = ...` antes do ranking), testado com dois conjuntos
  fictícios que não podem se enxergar.
- Ingestão com procedência e quarentena: fonte, dono, data e versão por
  documento; conteúdo novo de terceiro não entra direto no índice confiável.
- Exclusão propagada e testada em documento, embedding e cache; memória com
  prazo de expiração e tela para o usuário ver/apagar o que foi guardado.
- Resposta ancorada em fonte citada; sem trecho relevante, a IA diz que não
  sabe em vez de completar com invenção.

## Armadilhas comuns
- Achar que embedding é anônimo: ele carrega o conteúdo e vaza por busca.
- Testar RAG só com documento próprio — o teste que importa é o do vizinho.
- Memória como verdade absoluta: o que foi guardado pode estar errado ou
  plantado.

## Controle C19 · RAG e memória

Associe documentos, embeddings e cache ao tenant. Valide procedência, quarentena e expiração. Propague exclusão aos índices. Limite respostas sem fonte e confira retenção no provedor.

### Evidência para revisão

Dois conjuntos fictícios disjuntos, teste de remoção e rastreio de citações.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
