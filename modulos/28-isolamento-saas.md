# 28 — Isolamento SaaS (multi-tenant)

No SaaS, o vazamento mais grave é o silencioso: empresa A vendo dado da
empresa B sem invadir nada, só usando o sistema. Isolamento tem que valer
em toda superfície, não só na listagem principal (módulo 01).

## O que procurar
- Tenant vindo do corpo, header ou URL aceito sem conferir vínculo com a
  sessão: trocar `empresa_id` e operar como outra empresa.
- Superfície esquecida sem filtro: exportação, relatório, busca, anexo,
  cache compartilhado com chave sem tenant, fila/job rodando sem contexto.
- Chave de serviço (service role/Admin SDK) em rotina que processa todos os
  tenants sem filtrar cada registro (módulo 07).
- RAG, índice de busca e memória de IA misturando documento de empresas
  diferentes (módulo 19).
- Suporte/admin com acesso a qualquer tenant sem registro, prazo nem
  justificativa (impersonation invisível).
- Unicidade global onde devia ser por tenant (e-mail, slug, código) vazando
  existência de dado alheio ou bloqueando cadastro legítimo.

## Correção
- Tenant derivado da sessão validada no servidor; parâmetro do cliente, no
  máximo, é conferido contra os vínculos do usuário.
- Filtro por tenant na camada de dados — no Supabase, RLS com política por
  organização; no Firebase, regra conferindo o tenant do documento — e
  chave de cache/fila sempre composta com o tenant.
- Teste de segregação com duas organizações fictícias cobrindo leitura,
  escrita, exportação, anexo, relatório, busca e job.
- Acesso de suporte explícito, temporário e registrado; compartilhamento
  entre tenants só por convite/permissão nomeada.

## Armadilhas comuns
- Filtrar a listagem e esquecer o detalhe por ID.
- Testar isolamento só como admin, que enxerga tudo por desenho.
- Novo recurso nasce sem tenant porque "depois a gente separa".

## Controle C28 · Isolamento SaaS

Derive organização da sessão validada e autorize acessos compartilhados explicitamente. Inclua filas, relatórios, caches e funções de suporte.

### Evidência para revisão

Matriz de acesso por organização e ensaios locais de segregação.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
