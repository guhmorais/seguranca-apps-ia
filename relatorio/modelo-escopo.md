# Escopo de pentest autorizado — modelo

Autor: Gustavo Carvalho Morais. Preencher e guardar antes de qualquer teste
ativo. O script `scripts/pentest-autorizado.py` confere se o alvo consta
neste arquivo (linha `Alvo:`) antes de executar.

## Autorização

- Quem autoriza (nome e relação com o sistema):
- Contato durante o teste:
- Data da autorização:

## Alvos permitidos (um por linha, exatos)

Alvo: https://exemplo.com
Alvo: /caminho/do/repositorio

## Fora do escopo

- (domínios, ambientes ou sistemas que NÃO podem ser testados)

## Janela de teste

- Início / fim:
- Produção permitida? (sim/não — padrão: não, só homologação)

## Limites

- [ ] Sem negação de serviço nem teste de carga
- [ ] Sem força bruta além de ___ tentativas
- [ ] Sem acessar dado real de cliente além do mínimo de prova
- [ ] Sem engenharia social
- [ ] Sem persistência (conta escondida, porta dos fundos)

## Contas e dados de teste

- Usuários de teste criados:
- Dados descartáveis a limpar no fim:

## Parada de emergência

- Quem chamar / como parar:

## Relatório

- Quem recebe:
- Onde fica guardado / quando é apagado:
