# 20 — CI e GitHub Actions

O CI roda código com acesso a segredo e poder de publicar: é produção com
outro nome. Workflow copiado de tutorial (ou gerado por IA) costuma vir com
permissão total e confiança em qualquer contribuidor.

## O que procurar
- `pull_request_target` executando código do PR de fork com segredos e token
  de escrita — a combinação clássica de roubo de credencial.
- Injeção de script: título/corpo do PR ou nome de branch interpolado direto
  em comando `run:` sem passar por variável de ambiente.
- Action de terceiro referenciada por tag móvel (`@main`, `@v1`) em vez de
  SHA fixo; action desconhecida com acesso ao repositório inteiro.
- `GITHUB_TOKEN` com permissão de escrita em tudo, sem `permissions:` mínimo
  por workflow/job.
- Segredo de deploy disponível em job que roda código não revisado; artefato
  ou cache carregando `.env`/credencial entre execuções.
- Runner self-hosted em repositório público executando PR de qualquer um.
- Branch principal sem proteção: push direto, sem revisão, publicando sozinho.

## Correção
- `permissions: contents: read` por padrão e escrita só no job que precisa;
  actions fixadas por SHA com atualização revisada (Dependabot).
- PR de fork roda sem segredo; publicação/deploy em ambiente separado, com
  aprovação e identidade temporária (OIDC) em vez de chave longa guardada.
- Entrada externa sempre via `env:`, nunca interpolada em shell. Proteção de
  branch com revisão obrigatória para o que vai a produção.

## Armadilhas comuns
- Mascarar segredo no log não impede exfiltração por quem controla o script.
- Fixar a action principal e deixar as transitivas soltas.
- "É só CI de teste" com token que também escreve no repositório.

## Controle C20 · CI e GitHub Actions

Use permissões mínimas, ações fixadas por SHA e ambiente separado para entrega. Não entregue segredos a contribuições não confiáveis.

### Evidência para revisão

Workflow revisado, política de revisão e identidade temporária de publicação.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
