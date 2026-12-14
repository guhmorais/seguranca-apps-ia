# 24 — Incidentes

Incidente não é "se", é "quando" — e a primeira hora decide o tamanho do
estrago. App pequeno também precisa de roteiro: quem decide, quem contém e
quem avisa, antes de acontecer.

## O que procurar
- Ninguém sabe quem chamar: sem contato de provedor, banco, meio de
  pagamento e responsável pela comunicação fora do próprio app.
- Reação que apaga a prova: reiniciar, limpar log e restaurar por cima antes
  de preservar o mínimo para entender o que houve (módulo 12).
- Segredo vazado sem rotação completa: troca a senha, mas sessão, token de
  API, chave de serviço e refresh continuam válidos (módulos 02 e 04).
- Sem critério de severidade: tudo é emergência ou nada é; contenção
  (desligar integração, revogar chave, bloquear rota) ninguém autoriza.
- Comunicação apressada prometendo "nenhum dado vazou" sem evidência, ou
  silêncio quando há dever de avisar titular/autoridade (módulo 17).
- Pós-incidente sem registro: corrige o sintoma e a causa volta no mês
  seguinte.

## Correção
- Roteiro curto e acessível fora do sistema: triagem, contenção,
  preservação mínima de evidência, erradicação, restauração e comunicação,
  com responsável por etapa.
- Lista de revogação pronta por tipo de vazamento: sessões, tokens, chaves
  de API, segredos de CI/nuvem e acesso de terceiros.
- Exercício simulado periódico (mesa-redonda com cenário fictício),
  cronometrando decisão e contenção; ações corretivas com dono e prazo.
- Registro do incidente com tempos e decisões; lição aprendida vira item de
  backlog, não conversa esquecida.

## Armadilhas comuns
- Restaurar o serviço antes de fechar a porta de entrada: volta invadido.
- Avisar usuário pedindo para "trocar a senha" sem invalidar as sessões.
- Tratar alerta de custo/IA como só financeiro: pode ser chave vazada.

## Controle C24 · Incidentes

Defina triagem, contato, contenção, preservação mínima de evidências e critérios para restaurar o serviço. Atribua responsáveis pela comunicação.

### Evidência para revisão

Ata de exercício simulado com tempos e ações corretivas.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
