# Guia operacional do modo formal (opcional)

## 1. Prepare o ambiente

Execute os comandos a partir do diretório da ferramenta com o ambiente virtual ativado. Separe uma cópia estável do projeto e um diretório privado fora dele. O exemplo usa uma única variável de pasta para facilitar a leitura. Na operação real, aprovador e operador trabalham em contas separadas e trocam apenas os documentos necessários por canal autorizado. Mantenha a chave privada exclusivamente com o aprovador.

```bash
umask 077
P="$HOME/auditorias/rodada-01"
mkdir -p "$P"
APP="/srv/copia-autorizada"
cp relatorio/exemplo-escopo.json "$P/escopo.json"
```

Edite a cópia conforme o [modelo de escopo](../relatorio/modelo-escopo.md). Use a raiz real, datas ISO 8601 com fuso e prazo de retenção entre 1 e 90 dias. Documente o vínculo entre identificadores e pessoas em cofre separado. A versão local confere assinaturas e IDs distintos. A organização precisa confirmar a autoridade e a identidade das pessoas.

## 2. Gere a chave e assine o escopo

O aprovador executa o primeiro comando apenas ao criar uma chave nova. Guarde a frase de proteção de pelo menos 16 caracteres em cofre separado. O programa exibe a chave pública hexadecimal. O operador deve confirmar essa chave com o aprovador por canal independente, fora do projeto.

```bash
python -I scripts/auditoria.py chave "$HOME/chaves-revisao"
K="$HOME/chaves-revisao/assinatura.priv"
python -I scripts/auditoria.py assinar "$K" "$P/escopo.json" "$P/escopo.assinado"
```

A assinatura Ed25519 cobre o JSON canônico. Leia o documento antes de assinar. A identidade do aprovador não é consultada em diretório corporativo. Uma chave comprometida deve ser retirada da lista de confiança da equipe.

## 3. Gere um rascunho

O operador informa a chave pública confirmada. O destino precisa ser novo. Use o identificador autorizado no documento.

```bash
PUB="SUBSTITUA_PELA_CHAVE_PUBLICA_CONFIRMADA"
python -I scripts/auditoria.py rascunho "$APP" "$P/escopo.assinado" operador-01 "$PUB" "$P/revisao.json"
```

Confira a triagem em ambiente privado. Os candidatos devem ser revisados mesmo quando houver omissões. Rascunho não é aprovação. A impressão digital SHA-256 vincula nomes relativos e conteúdo dos textos efetivamente lidos. Ela não cobre arquivos ignorados, permissões ou serviços externos.

## 4. Revise as evidências

Preencha o objeto controls com os IDs da [matriz](../controles.csv). Não altere digest ou scope. Cada controle resume uma decisão. Mantenha achados individuais e justificativas no registro privado referenciado por ref. Se houver várias falhas no mesmo controle, registre a de maior impacto no resumo e acompanhe todas no ticket.

| Estado | Preenchimento |
|---|---|
| PENDING | Deixe os outros campos vazios. Ausência de evidência bloqueia aprovação. |
| PASS | Informe ref e owner. Os demais campos ficam vazios. |
| NA | Informe owner e ref da justificativa. C04, C13 e C30 são obrigatórios. |
| FAIL | Informe todos os campos, com severidade, confiança e prazo ISO. |

Exemplo de um item dentro de controls.

```json
"C07": {
  "state": "FAIL", "ref": "EVID-017", "severity": "HIGH",
  "confidence": "HIGH", "owner": "dados-01", "due": "2030-02-01"
}
```

Severidade aceita LOW, MEDIUM, HIGH e CRITICAL. Confiança aceita LOW, MEDIUM e HIGH. Use códigos de até 48 caracteres iniciados por letra ASCII ou número e contendo apenas letras ASCII, números, hífen, ponto e sublinhado. Não use dados pessoais ou segredos como códigos.

Para C17 em PASS inclua ao menos uma entrada na lista inventory. Registre todos os fluxos aplicáveis. Exemplo de registro fictício.

```json
{
  "category":"cadastro", "source":"formulario", "purpose":"atendimento",
  "storage":"db-01", "access":"equipe-01", "retention":"30d",
  "recipient":"interno", "deletion":"rotina-01", "owner":"dados-01"
}
```

A identificação de manifestos e sinais de tecnologia é automática. A validação dos fluxos e bases de tratamento exige revisão humana.

## 5. Assine e gere o parecer

O aprovador confere as evidências e o vínculo com o rascunho e assina. O operador recebe o documento assinado, confere a chave pública e executa a revisão enquanto a autorização estiver válida.

```bash
python -I scripts/auditoria.py assinar "$K" "$P/revisao.json" "$P/revisao.assinada"
python -I scripts/auditoria.py revisar "$APP" "$P/escopo.assinado" operador-01 "$PUB" "$P/rodada.enc" "$P/revisao.assinada"
```

O programa exige uma frase para a nova saída. O arquivo usa AES-256-GCM com chave derivada por scrypt, sal e nonce aleatórios. A expiração é autenticada e comparada ao relógio local. Não há recuperação de senha. A proteção em repouso não impede acesso por quem já possua a frase e o arquivo.

## 6. Consulte resultados e histórico

```bash
python -I scripts/auditoria.py abrir "$P/rodada.enc" "$P/leitura"
```

A pasta privada nova contém seis arquivos em texto claro ou PDF. O JSON inclui inventário, sinais, candidatos, arquivos omitidos por motivo e controles. O PDF prioriza decisões executivas. O SARIF aponta linhas apenas para candidatos com posição conhecida. O CSV pode ser importado no Power BI.

Em uma rodada posterior acrescente `--previous /caminho/rodada-anterior.enc` ao comando revisar. Forneça a frase anterior e depois a nova. Use apenas pacote confiável da mesma série de revisões. A comparação usa projeto e ID do controle. Um FAIL seguido por PASS registra correção. O tempo médio considera a primeira observação aberta até a confirmação de correção nesta rodada. A comparação não prova resolução individual de todos os tickets.

## 7. Descarte

Após o vencimento, o comando abaixo autentica o pacote e remove apenas o arquivo indicado. Não é um agendador. A equipe deve remover à parte rascunhos, material descriptografado e cópias de segurança de acordo com a política. Remoção lógica não garante apagamento físico.

```bash
python -I scripts/auditoria.py descartar "$P/rodada.enc"
```

## 8. Avalie uma IA com exemplos fictícios

Envie apenas [os seis cenários](../benchmark/casos.json) ao modelo aprovado, perguntando se existe uma falha em cada descrição. Guarde o gabarito separado. Registre objetos como no [exemplo](../benchmark/exemplo.json), com custo em moeda comum e tempo em segundos. O campo opcional verified_refs lista IDs cujas evidências foram confirmadas por uma pessoa.

```bash
python -I scripts/benchmark.py benchmark/exemplo.json
```

O resultado informa precisão, sensibilidade, cobertura, consistência entre rodadas, positivos e negativos incorretos, custo, tempo e proporção de respostas com referências conferidas. Ausência de resposta positiva esperada conta como omissão e falso negativo. O exemplo é sintético e não avalia nenhum modelo comercial. Compare modelos com os mesmos casos e condições.

## 9. Análises locais complementares

Use o escopo assinado, o operador e as variáveis da etapa 3. O orquestrador aceita o scanner próprio e instalações confiáveis de Semgrep e Trivy encontradas em ~/workspace/tools/bin ou em diretórios absolutos do PATH. Confira a procedência dos binários, das regras e do cache. Mantenha todos fora da árvore em análise. Use uma conta isolada com armazenamento temporário privado, espaço limitado e saída de rede bloqueada pelo ambiente. As opções de operação local não constituem uma barreira de rede.

```bash
python -I scripts/pentest-autorizado.py --alvo "$APP" --escopo "$P/escopo.assinado" \
  --operador operador-01 --chave-publica "$PUB" --confirmo-autorizacao \
  --ferramentas scan-segredos,semgrep,trivy \
  --regras "$P/regras-revisadas.yml" --cache-trivy "$HOME/.cache/trivy" \
  --saida "$P/resumo-local"
```

A simulação apenas valida a autorização e lista os componentes selecionados. Adicione `--executar` para processar a cópia local. Para usar apenas o scanner próprio, selecione `--ferramentas scan-segredos`. O Semgrep precisa de um arquivo de regras local aprovado. O Trivy precisa de cache previamente preparado e atualizado pela equipe. Não há instalação automática ou atualização de bases pelo script.

A pasta de saída deve ser nova. O resumo JSON contém contagens e estados sem logs brutos. A cópia temporária dos textos aceitos e as saídas intermediárias são privadas e removidas ao final normal. Em caso de interrupção abrupta, verifique resíduos no diretório temporário. Os filtros de cada ferramenta podem limitar a cobertura. NO_MATCH não implica revisão completa. Falta de ferramenta ou insumo gera INCOMPLETE e erro de execução retorna ERROR. A triagem complementar é separada do parecer formal. Registre o resumo como evidência no ticket pertinente antes de assinar.
