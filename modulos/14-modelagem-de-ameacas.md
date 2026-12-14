# 14 — Modelagem de ameaças

Antes de testar tela por tela: **o que vale proteger, quem ataca e por onde
entra?** App gerado com IA costuma nascer sem essa conversa — a arquitetura
vem pronta e ninguém perguntou o que acontece se o usuário for malicioso.

## O que procurar
- Nenhum inventário de ativos: dado pessoal, dinheiro, credencial, chave de
  API, reputação e custo de IA valem quanto, e para quem?
- Fluxo sem fronteira de confiança marcada: navegador, API, banco, fila,
  provedor de IA, webhook e painel admin tratados como um bloco só.
- Ator esquecido: usuário comum curioso, concorrente, funcionário demitido,
  conta de suporte, documento/email malicioso que a IA vai ler (módulo 06).
- Funcionalidade nova (upload, agente, integração) lançada sem revisar o
  desenho: cada entrada nova é uma porta nova.
- Risco aceito sem dono nem prazo: "depois a gente vê" virando decisão eterna.

## Correção
- Desenhe o fluxo de dados (quem manda o quê para quem) e marque onde a
  confiança muda; é ali que autenticação, autorização e validação moram.
- Para cada ativo, liste abuso plausível em linguagem simples ("trocar o ID
  e ler pedido alheio") e ligue ao módulo que testa aquilo (01–13, 15–30).
- Revisão curta a cada mudança grande de arquitetura, não um documento
  gigante uma vez por ano. Decisão de risco residual tem responsável e data
  de reavaliação.

## Armadilhas comuns
- Diagrama bonito que não muda nenhuma decisão de arquitetura.
- Modelar só o atacante externo e esquecer abuso de quem já tem login.
- Tratar a IA como componente confiável: prompt, documento e ferramenta são
  entrada não confiável como qualquer outra.

## Controle C14 · Modelagem de ameaças

Desenhe os fluxos e fronteiras de confiança. Para cada ativo atribua impacto, controle preventivo e responsável pelo risco residual.

### Evidência para revisão

Diagrama de fluxo ligado a uma decisão de arquitetura revisada.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
