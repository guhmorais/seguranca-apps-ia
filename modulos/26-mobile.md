# 26 — Mobile

Aplicativo instalado é cliente não confiável com o código na mão do usuário:
tudo que vai embutido pode ser extraído, e toda regra que só existe no app
pode ser pulada chamando a API direto (módulos 01 e 15).

## O que procurar
- Chave de API/segredo embutido no APK/IPA ou no bundle do React
  Native/Flutter; ofuscação tratada como proteção.
- Token de sessão em armazenamento comum (AsyncStorage/localStorage do
  WebView) em vez do cofre do sistema; dado sensível em cache, log e
  backup do aparelho sem limpeza no logout.
- Deep link que abre tela/ação sensível sem validar origem e parâmetros
  (link malicioso executando ação na conta logada).
- WebView com JavaScript e ponte nativa ampla carregando conteúdo externo.
- Permissão pedida além da função (contatos, localização, microfone) e
  coletando em segundo plano sem necessidade (módulo 17).
- Biometria só escondendo a tela, sem proteger de verdade a chave/token;
  sessão que nunca expira no aparelho perdido.

## Correção
- Segredo de verdade fica no servidor; no app, só chave pública/identificador
  e token de usuário com escopo e expiração (OAuth com PKCE, módulo 23).
- Token e dado sensível no Keychain (iOS)/Keystore (Android); limpar cache,
  arquivo temporário e sessão no logout, com evidência testada.
- Deep link validado como entrada externa qualquer; WebView restrita às
  origens necessárias, sem ponte genérica.
- Permissão mínima por função, pedida no momento do uso. Autorização sempre
  conferida no servidor, nunca presumida porque "veio do app oficial".

## Armadilhas comuns
- Detectar root/jailbreak e tratar como controle de segurança principal.
- Esconder botão de admin no app e deixar o endpoint aberto.
- Atualização forçada inexistente: versão antiga vulnerável viva para sempre.

## Controle C26 · Mobile

Revise armazenamento privado, cache, backups, permissões, links profundos e proteção de sessão no aparelho. Use MASVS como referência específica.

### Evidência para revisão

Matriz de permissões e evidência de limpeza no logout.

Registre a referência da evidência, a revisão e o responsável. Sem comprovação, mantenha o controle pendente.
