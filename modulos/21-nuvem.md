# 21 — Nuvem

Na nuvem, o erro clássico não é invasão sofisticada: é recurso aberto "só
para testar" que ficou. Bucket público, banco exposto e chave com poder
total aparecem em inventário — se alguém olhar.

## O que procurar
- Armazenamento público com arquivo privado (bucket/Storage sem regra —
  módulo 07), snapshot ou backup compartilhado com o mundo.
- Banco, cache ou painel administrativo acessível da internet inteira
  (`0.0.0.0/0`) em vez de rede privada/lista de IPs.
- Conta de serviço/chave de API com papel de administrador para tarefa
  pequena; chave longa antiga que ninguém sabe de quem é.
- Ambiente de teste e produção na mesma conta/projeto, com o mesmo segredo:
  vazou o teste, vazou tudo.
- Sem alerta de custo: chave vazada minerando ou chamando IA paga até a
  fatura chegar (módulo 10).
- Aplicação buscando URL do usuário sem trava e alcançando o serviço de
  metadados da instância (SSRF virando credencial da nuvem).
- Alteração feita na mão no console, fora da infraestrutura como código,
  que ninguém revisou nem consegue reproduzir.

## Correção
- Menor privilégio por serviço, credencial temporária quando o provedor
  oferece, e revisão periódica de quem tem o quê (inventário de recursos).
- Rede privada por padrão; exposição pública é exceção registrada, com dono
  e prazo. Separar conta/projeto de produção e de teste.
- Mudança via infraestrutura como código revisada; alerta de custo e de
  recurso público novo; 2FA nas contas que controlam a nuvem (módulo 12).
- No Supabase/Firebase/Vercel: projetos separados por ambiente e chave de
  serviço só no servidor, nunca no cliente.

## Armadilhas comuns
- "Temporário" sem data para fechar — temporário em nuvem é permanente.
- Apagar o recurso e esquecer a chave/usuário que acessava ele.
- Confiar que nome aleatório de bucket é proteção: é endereço, não senha.

## Controle C21 · Nuvem

Separe ambientes e contas de serviço. Restrinja armazenamento, rede e exportação. Controle alterações via infraestrutura como código.

### Evidência para revisão

Inventário de recursos e revisão de permissões concedidas.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
