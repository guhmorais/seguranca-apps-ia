# 30 — Governança da auditoria

Governança é o que impede a auditoria de virar teatro: controle marcado
sem evidência, exceção eterna e relatório que ninguém consegue refazer.
Vale para quem audita o próprio app e para quem entrega parecer a terceiro.

## O que procurar
- Controle dado como atendido sem evidência referenciada, ou evidência que
  não corresponde ao escopo/versão avaliados.
- Exceção/risco aceito sem responsável, justificativa e prazo de
  reavaliação — o "temporário" que nunca volta à mesa.
- Escopo vago: não diz o que ficou fora (mobile, agente, provedor), e o
  leitor presume que foi tudo.
- "Não aplicável" usado para esconder ausência de teste; erro, falta de
  evidência e inaplicável misturados na mesma gaveta.
- Quem escreveu o código aprovando a própria correção sem revisão
  independente, inclusive quando quem escreveu foi a IA.
- Falso positivo descartado sem registro e falso negativo nunca amostrado:
  o scanner vira verdade absoluta nos dois sentidos.

## Correção
- Cada controle com estado, evidência referenciada, responsável e data;
  sem comprovação, pendente — não "provavelmente ok".
- Exceção registrada com dono, motivo, compensação e vencimento; vencida,
  volta a ser pendência.
- Parecer com escopo, versão/commit avaliado, cobertura por controle e
  pendências com prazo; limitação declarada vale mais que nota inflada.
- Revisão independente de amostra: reexecutar teste, conferir evidência e
  questionar descarte de achado.

## Armadilhas comuns
- Medir progresso por porcentagem de itens marcados, não por risco fechado.
- Reclassificar pendência para "melhoria futura" só para limpar o relatório.
- Auditoria pontual sem gatilho de reavaliação quando a arquitetura muda
  (módulo 14).

## Controle C30 · Governança

Registre revisão, responsável, escopo, exceções, evidência e prazo de reavaliação. Diferencie erro, ausência de evidência e controle inaplicável. Revise falsos positivos de modo independente.

### Evidência para revisão

Parecer assinado, cobertura por controle e pendências com prazo.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
