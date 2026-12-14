# 16 — Criptografia

Regra de bolso: **não invente criptografia, use biblioteca mantida** — e
confira se o app gerado com IA não inventou uma. Base64 não é criptografia,
hash não é criptografia e "embaralhar" não protege nada.

## O que procurar
- Senha com MD5/SHA1 ou sem salt; token/código gerado com `Math.random()`
  (previsível) em vez de gerador criptográfico.
- Cifra caseira ou modo inseguro: AES-ECB, IV fixo/repetido, chave derivada
  da senha sem função de derivação adequada.
- Chave guardada junto do dado: no mesmo banco, no repositório, no front-end
  ou no `.env` que foi para o backup público (módulo 04).
- TLS desligado na prática: `verify=False` no Python, certificado ignorado
  no Node, HTTP puro em chamada interna "porque é rede interna".
- Dado sensível em texto puro onde não precisa: documento, token de
  integração e chave de API de cliente gravados legíveis no banco.
- JWT assinado com segredo fraco/curto ou algoritmo trocável pelo cliente
  (módulo 02).

## Correção
- Armazenamento de senha com Argon2id (ou bcrypt) com salt, via biblioteca. Aleatoriedade:
  `crypto.randomBytes`/`secrets` da plataforma.
- Dado em repouso: cifra autenticada da biblioteca padrão (AES-GCM ou
  equivalente), IV/nonce único por registro; chave fora do banco, em cofre
  ou KMS do provedor, com rotação planejada.
- Em trânsito: HTTPS em tudo, verificação de certificado ligada. No
  Supabase/Firebase, confiar na criptografia do provedor e caprichar em
  quem acessa (módulo 07) em vez de cifrar campo a campo sem necessidade.

## Armadilhas comuns
- Criptografar o banco inteiro e deixar a chave no mesmo servidor: quem
  entra, lê tudo.
- Perder a chave e descobrir que o backup virou lixo — recuperação testada
  faz parte do controle, não é detalhe.
- Cifrar campo que precisa ser buscado/ordenado e depois "descriptografar
  tudo na aplicação" para filtrar no front-end.

## Controle C16 · Criptografia

Identifique dados em trânsito e em repouso. Separe chaves dos dados, use bibliotecas mantidas e planeje renovação e recuperação.

### Evidência para revisão

Inventário sem material secreto e registro do ensaio de recuperação.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
