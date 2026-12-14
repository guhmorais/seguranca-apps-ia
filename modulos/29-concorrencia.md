# 29 — Concorrência e integridade transacional

Falha de concorrência não precisa de invasor sofisticado: duplo clique,
duas abas ou requisições simultâneas gastam o mesmo saldo, cupom ou estoque
duas vezes. App gerado com IA costuma ler, conferir e gravar em passos
separados — a janela entre eles é a falha.

## O que procurar
- Ler-conferir-gravar sem transação: saldo, estoque, limite de uso e cupom
  validados numa leitura e debitados depois (módulos 05 e 10).
- Transição de estado sem trava: pedido cancelado e pago ao mesmo tempo,
  reserva expirada confirmada, webhook e consulta manual liberando junto
  (módulo 27).
- Duplo envio sem idempotência: botão clicado duas vezes ou retry de rede
  criando dois pedidos/cobranças.
- Restrição só na aplicação, sem unicidade/checagem no banco: duas
  instâncias do servidor furam a regra que uma sozinha respeitava.
- Falha parcial sem compensação: debita de um lado, cai antes de creditar
  do outro, e ninguém reconcilia.

## Correção
- Invariante escrita e imposta no banco: transação com atualização
  condicional (`UPDATE ... SET saldo = saldo - ? WHERE id = ? AND saldo >= ?`
  conferindo linhas afetadas), restrição única e de checagem.
- No Supabase/Postgres, função transacional (RPC) para operação composta em
  vez de várias chamadas do cliente; no Firebase, transação do Firestore
  para o documento disputado.
- Chave de idempotência por operação sensível, gravada com o efeito;
  retry repete a resposta, não o efeito.
- Teste determinístico com operações simultâneas em dados descartáveis,
  incluindo a falha no meio do caminho e a compensação definida.

## Armadilhas comuns
- Trava só em memória da aplicação com mais de uma instância rodando.
- Transação longa segurando registro e derrubando o resto por timeout.
- Repetir operação que falhou sem idempotência "porque provavelmente não
  gravou".

## Controle C29 · Concorrência

Modele invariantes de saldo, estoque e transição de estado. Use transações e restrições no banco. Defina compensação em falhas parciais.

### Evidência para revisão

Teste determinístico de operações simultâneas com dados descartáveis.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
