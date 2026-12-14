# 11 — Upload de arquivos

Base: OWASP File Upload Cheat Sheet (resumo com atribuição).

## O que procurar
- Upload sem validar tipo real (só extensão), tamanho e nome.
- Arquivo executável/HTML servido do mesmo domínio (XSS armazenado, webshell).
- Nome de arquivo do usuário usado direto no caminho (path traversal `../`).
- Arquivo privado em URL pública previsível; PDF/imagem com metadado sensível.

## Correção
- Allowlist de tipos conferida pelo conteúdo, limite de tamanho, nome gerado
  pelo servidor, armazenamento fora da raiz web ou bucket privado com URL assinada.
- Servir com `Content-Disposition: attachment` e tipo correto quando for download.

## Controle C11 · Arquivos

Isole processamento, limite tamanho descompactado, mantenha quarentena privada e defina descarte de arquivos rejeitados.

### Evidência para revisão

Fluxo de quarentena e expiração de links assinados.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
