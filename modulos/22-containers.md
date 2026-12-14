# 22 — Containers

Container não é máquina virtual: processo que escapa ou roda como root com
privilégio vira o hospedeiro. Dockerfile gerado por IA costuma priorizar
"funcionou" — root, `latest` e segredo dentro da imagem.

## O que procurar
- Imagem base por tag móvel (`latest`) ou de origem desconhecida, sem
  digest fixo nem varredura de vulnerabilidade conhecida.
- Processo rodando como root, container `--privileged` ou com socket do
  Docker montado dentro (equivale a entregar o hospedeiro).
- Segredo embutido: `.env` copiado no build, `ARG`/`ENV` com chave gravada
  nas camadas da imagem publicada.
- Sem limite de CPU/memória: um processo (ou abuso de IA) derruba os vizinhos.
- Sistema de arquivos gravável onde não precisa; porta de administração/
  depuração exposta junto com a do app.
- Ferramenta de build e compilador na imagem final, aumentando o que um
  invasor encontra pronto para usar.

## Correção
- Build em estágios: compila numa imagem, roda numa mínima, com usuário sem
  privilégio e base fixada por digest, atualizada com revisão.
- Segredo só em tempo de execução, pelo cofre/orquestrador — nunca na
  imagem. `.dockerignore` barrando `.env`, `.git` e backup.
- Limites de recurso, filesystem somente leitura quando possível, capacidades
  removidas (`cap_drop`) e rede só com as portas necessárias.
- Varredura da imagem no CI (módulo 20) e procedência registrada: de onde
  veio, quem publicou, qual commit gerou.

## Armadilhas comuns
- Varrer a imagem e nunca atualizar a base: relatório bonito, falha aberta.
- "Rodando sem root" mas com socket do Docker montado.
- Esconder segredo apagando o arquivo numa camada posterior: ele continua
  nas camadas anteriores da imagem.

## Controle C22 · Containers

Defina imagem base por digest, usuário sem privilégios, recursos limitados e sistema de arquivos somente leitura quando possível.

### Evidência para revisão

Manifesto de execução e procedência da imagem.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
