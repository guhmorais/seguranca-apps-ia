# 23 — OAuth e OIDC

Login social mal implementado é conta tomada sem senha. OAuth autoriza
acesso, OIDC identifica a pessoa — misturar os dois e aceitar token sem
validar é onde o app gerado com IA costuma tropeçar.

## O que procurar
- Fluxo implícito ou código sem PKCE em app público (SPA/mobile); segredo de
  cliente embutido no front-end/aplicativo, onde qualquer um extrai.
- `redirect_uri` com curinga ou validação por prefixo: código de
  autorização entregue para domínio do atacante.
- Sem `state` (CSRF no login) ou sem `nonce` no OIDC (replay de token).
- Token aceito sem conferir assinatura, emissor (`iss`), audiência (`aud`) e
  expiração — decodificar o JWT não é validar.
- ID token usado como token de acesso (ou o contrário); token emitido para
  outro aplicativo aceito aqui.
- Conta vinculada só pelo e-mail retornado, sem confirmar que o provedor
  verificou esse e-mail: atacante cria conta com e-mail da vítima e entra.
- Escopo pedido além do necessário e refresh token sem rotação/revogação.

## Correção
- Authorization code com PKCE, `state` e `nonce`; URIs de redirecionamento
  exatas, cadastradas uma a uma.
- Validação completa com biblioteca do provedor: assinatura via JWKS, `iss`,
  `aud`, expiração e uso correto de cada token. No Supabase/Firebase Auth,
  usar o fluxo deles em vez de reinventar.
- Vincular conta por identificador estável do provedor (`sub`), não por
  e-mail; e-mail só com verificação confirmada. Escopo mínimo e revogação
  testada no logout/troca de senha (módulo 02).

## Armadilhas comuns
- Conferir o token no front-end e confiar no resultado no servidor.
- Aceitar qualquer emissor "parecido" com o esperado.
- Logout que apaga o cookie local mas mantém refresh token válido.

## Controle C23 · OAuth e OIDC

Documente fluxo de autorização, PKCE, state, nonce, URIs exatas e validação de emissor, audiência e expiração. Separe tokens de identidade e de acesso.

### Evidência para revisão

Configuração sanitizada e testes unitários de validação de sessão.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
