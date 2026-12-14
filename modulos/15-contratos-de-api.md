# 15 — Contratos de API

A API é a porta real do app: o front-end é só um cliente dela. Contrato
frouxo — aceita qualquer campo, devolve o objeto inteiro — vira vazamento e
mass assignment mesmo com a tela "certinha".

## O que procurar
- Campo desconhecido aceito sem erro: enviar `role=admin`, `preco=0.01` ou
  `user_id` de outro no corpo e ver se o servidor grava (módulos 01 e 05).
- Resposta devolvendo campo interno: hash de senha, token, custo, dado de
  outro tenant, `internal_notes` — conferir o JSON cru, não a tela.
- Listagem sem paginação nem teto: `?limit=100000` baixa a base inteira.
- Erro vazando detalhe: stack trace, SQL, caminho de arquivo, versão interna.
- Tipo confuso aceito: string onde vai número, array onde vai objeto,
  número negativo/fracionário em quantidade e valor.
- GraphQL sem limite de profundidade/complexidade, ou introspecção aberta
  em produção expondo o esquema inteiro.
- Versão antiga da API ainda viva sem as correções da atual.

## Correção
- Esquema estrito na entrada (Zod no Node, Pydantic no Python): campo fora
  do contrato é rejeitado, não ignorado em silêncio.
- Saída por lista de permissão: montar a resposta campo a campo (DTO), nunca
  serializar o registro do banco direto.
- Paginação com teto no servidor; erro genérico para o cliente e detalhe só
  no log (módulo 12). Contrato versionado, com data de retirada da versão
  antiga e teste automatizado rejeitando campo desconhecido.

## Armadilhas comuns
- Validar só no front-end: quem chama a API direto pula a validação.
- Esquema só na documentação (OpenAPI) sem validação de verdade no servidor.
- "Aceitar qualquer campo para dar flexibilidade" — é assim que `is_admin`
  entra.

## Controle C15 · Contratos de API

Inventarie contratos, versões, campos obrigatórios, paginação e política de retirada. Valide esquemas de entrada e saída e permissões por campo.

### Evidência para revisão

Contrato versionado e teste local que rejeita campos desconhecidos.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
