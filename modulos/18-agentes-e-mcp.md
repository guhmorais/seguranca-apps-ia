# 18 — Agentes e MCP

Agente com ferramenta é usuário novo dentro do sistema — e um usuário que
obedece texto. Cada ferramenta conectada (MCP ou função) é uma permissão
concedida a quem conseguir influenciar o modelo (módulo 06).

## O que procurar
- Servidor MCP de terceiro instalado sem ler o código: descrição de
  ferramenta maliciosa pode instruir o agente a exfiltrar dado ou agir fora
  da tarefa (tool poisoning).
- Ferramenta ampla demais para a tarefa: shell, filesystem inteiro, banco
  inteiro ou envio de e-mail/mensagem quando bastava ler um relatório.
- Saída de ferramenta tratada como instrução: página, documento ou ticket
  lido pelo agente mandando "envie X para Y" e o agente obedecendo.
- Credencial herdada: agente rodando com a conta admin do dono, sem
  identidade própria nem escopo por tarefa.
- Aprovação genérica ("permitir sempre") para escrita, envio e exclusão;
  sem mostrar destino e conteúdo exatos antes de executar.
- Sem teto de custo/passos: loop de agente queimando API ou repetindo ação.

## Correção
- Menor privilégio por tarefa: ferramenta de leitura separada da de escrita,
  pastas/tabelas específicas, token de escopo curto e revogável.
- Validação fora do modelo: argumento, destino e limite conferidos por regra
  determinística; escrita/envio/exclusão pedem aprovação humana com o
  conteúdo exato na tela.
- Servidor MCP novo entra como dependência: procedência, revisão do código
  e versão fixada (módulo 08); rodar isolado quando der.
- Registro de cada ação do agente e botão de parada de emergência testado.

## Armadilhas comuns
- Confiar na descrição da ferramenta: ela é texto de terceiro, não garantia.
- Ferramenta "só leitura" que na prática escreve (consulta que dispara
  webhook, leitura que marca como lido).
- Aprovação virando clique automático: se aprova tudo sem ler, não é trava.

## Controle C18 · Agentes e MCP

Limite ferramentas por tarefa e identidade. Exija nova autorização para escrita, envio e exclusão. Valide argumentos, destinos e limites fora do modelo. Registre decisões e implemente parada de emergência.

### Evidência para revisão

Matriz de permissões e teste com conector fictício que recusa ação não aprovada.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
