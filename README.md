# Segurança para Apps com IA — skill de auditoria

Repositório único que assimila o que importa das melhores skills e referências
públicas de segurança de aplicações e transforma tudo numa skill instalável do
Muse, em português, pensada para quem constrói app com IA (vibe coding:
Lovable, v0, Bolt, Cursor, Claude, Replit etc.) e para auditoria de código em geral.

> **Aviso honesto:** nenhuma skill cobre "tudo". Segurança não é um estado que se
> alcança e pronto: é defesa em camadas + manutenção contínua. Esta skill cobre
> as falhas mais comuns e mais graves de apps web feitos com IA e o método para
> auditá-las. Ela não substitui pentest profissional quando o sistema guarda
> dinheiro ou dado sensível de cliente. Veja "Limitações" no fim.

## O que veio de cada fonte

| Fonte | O que foi assimilado |
|---|---|
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) (MIT) | Método: modos de operação (orientação, auditoria completa, revisão de diff, modelo de ameaças), princípio "fronteira + resultado", separar prioridade de certeza, verificação independente de cada achado, menor correção eficaz |
| [engrshoaibh/owasp-security-audit-skill](https://github.com/engrshoaibh/owasp-security-audit-skill) (Apache-2.0) | Mapeamento OWASP (Top 10, ASVS, API Top 10, LLM Top 10), modos rápido/completo/seguro-desde-o-início, intake de repositório desconhecido, rubrica de severidade |
| [luigimorel/software-audit-skill](https://github.com/luigimorel/software-audit-skill) (MIT) | Regra central "nunca confie no cliente", categorias práticas pré-produção (dinheiro/preço, BaaS, rate limit), formato de relatório com veredito e "corrija primeiro" |
| [OWASP CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries) (CC BY-SA 4.0) | Base de conhecimento por tema (autenticação, sessão, XSS, upload, senhas...), resumida com atribuição — conteúdo completo no site oficial |
| [qazbnm456/awesome-web-security](https://github.com/qazbnm456/awesome-web-security) (sem licença declarada) | Apenas referência/link para aprofundamento; nada copiado |
| Checklist de testes em apps feitos com IA (14 itens) | Módulo `checklist/` — os 14 testes clássicos em app feito com IA, expandidos com as camadas extras |

Detalhes e licenças em [CREDITS.md](CREDITS.md).

## Arquitetura

```
seguranca-apps-ia/
├── README.md                  ← este arquivo
├── SKILL.md                   ← skill principal: orquestra a auditoria
├── skill.yaml                 ← metadados da skill (Muse)
├── LICENSE                    ← CC BY-NC-SA 4.0 (conteúdo próprio)
├── CREDITS.md                 ← fontes, licenças e atribuições
├── modulos/                   ← conhecimento por tema (reescrito, pt-BR)
│   ├── 01-controle-de-acesso.md
│   ├── 02-autenticacao-sessao.md
│   ├── 03-injecao-xss.md
│   ├── 04-segredos.md
│   ├── 05-pagamento-cupom.md
│   ├── 06-ia-prompt-injection.md
│   ├── 07-baas-supabase-firebase.md
│   ├── 08-dependencias-supply-chain.md
│   ├── 09-headers-configuracao.md
│   ├── 10-rate-limit-abuso.md
│   ├── 11-upload-arquivos.md
│   ├── 12-logs-backup-operacao.md
│   ├── 13-pentest-autorizado.md
│   └── 14–30-*.md             ← ameaças, API, cripto, LGPD, agentes/MCP,
│                                 RAG, CI, nuvem, containers, OAuth,
│                                 incidentes, continuidade, mobile,
│                                 webhooks, SaaS, concorrência, governança
├── controles.csv              ← matriz de 30 controles auditáveis (C01–C30)
├── docs/
│   ├── plano-pentest.md       ← evolução p/ pentest: 7 blocos, fases
│   ├── plano-fase-2-pentest-ofensivo-autorizado.md
│   │                           ← fase 2 detalhada (planejada)
│   └── guia-modo-formal.md    ← modo formal opcional (escopo assinado)
├── checklist/
│   └── checklist-auditoria.md ← os 14 itens + camadas extras, marcável
├── prompts/
│   └── prompt-auditoria.md    ← prompt pronto p/ colar em qualquer IA
├── relatorio/
│   ├── modelo-relatorio.md    ← modelo de relatório de achados
│   └── modelo-escopo.md       ← escopo de pentest autorizado (preencher antes)
├── benchmark/                 ← EXPERIMENTO de medição (não é avaliação)
├── pentest/                   ← sistema de pentest autorizado com IA
│                                 plugável: executor do método, com
│                                 travas, laboratório e gabarito
│                                 (ver pentest/README.md)
└── scripts/
    ├── scan-segredos.py       ← scanner próprio, somente leitura endurecida
    ├── local_scan.py          ← leitura local segura (sem symlink/especial)
    ├── pentest-autorizado.py  ← orquestra scanners (Semgrep, Trivy, Nmap,
    │                             testssl.sh, ZAP baseline, Nuclei) com trava
    │                             de autorização + escopo; simula por padrão
    └── auditoria.py, policy.py, reports.py
                               ← modo formal OPCIONAL: escopo/revisão
                                 assinados (Ed25519), relatórios cifrados
                                 e indicadores (cobertura, MTTR, reabertos)
```

A ideia: a `SKILL.md` é o **orquestrador** (método, modos, regras de evidência);
os **módulos** são o conhecimento que ela consulta conforme a stack do app;
o **checklist** é a versão executável/manual; o **prompt** funciona fora daqui,
em qualquer IA; o **script** faz a varredura mecânica de segredos.

## Como instalar

A skill é uma pasta de arquivos Markdown com metadados em `skill.yaml` —
não há build nem dependência para instalar o conteúdo.

- **Num agente que aceita skills em pasta:** clone este repositório e copie
  a pasta inteira para o diretório de skills do seu agente, mantendo
  `SKILL.md`, `skill.yaml`, `modulos/`, `checklist/`, `prompts/`,
  `relatorio/`, `scripts/`, `docs/` e `controles.csv` juntos. Depois
  reindexe ou reinicie o agente e peça, por exemplo, "audita a segurança
  deste projeto" para confirmar que a skill foi reconhecida.
- **Sem instalar:** cole o conteúdo de
  [`prompts/prompt-auditoria.md`](prompts/prompt-auditoria.md) no início
  da conversa com qualquer IA e aponte para o projeto que quer auditar.
  O [checklist](checklist/checklist-auditoria.md) também funciona sozinho,
  como roteiro manual de revisão.

## Como usar

Peça em linguagem natural, por exemplo:

- "Audita a segurança deste projeto" → modo auditoria completa (somente leitura)
- "Revisão rápida de segurança antes de publicar" → modo rápido (checklist + scanner)
- "Revisa a segurança deste diff/PR" → modo revisão de mudança
- "Esse app que baixei é seguro pra rodar?" → modo intake de repositório desconhecido
- "Como protejo o RLS do Supabase?" → modo orientação (consulta o módulo 07)
- "Quero o parecer formal assinado" → modo formal opcional: escopo e revisão
  assinados com Ed25519, relatório cifrado e indicadores. Guia em
  [docs/guia-modo-formal.md](docs/guia-modo-formal.md). Requer
  `pip install -r requirements.txt` num venv. O fluxo simples continua o padrão.
- "Roda um pentest no meu app" → modo pentest autorizado: exige autorização
  escrita e escopo registrado. Duas vias: a varredura com scanners open
  source já instalados (nunca baixa binário automaticamente) e o sistema
  em [`pentest/`](pentest/README.md), que lê a superfície e o código,
  levanta hipóteses, tenta provar cada uma contra ambiente de teste e só
  reporta o que demonstrou, conectando qualquer modelo de IA por
  configuração. Plano completo em [docs/plano-pentest.md](docs/plano-pentest.md)

Regras que a skill segue sempre:

1. **Somente leitura por padrão.** Nada de explorar, brute-force ou tocar produção.
2. **Evidência antes de afirmação.** Achado só entra no relatório com arquivo/trecho
   e caminho de exploração plausível; o resto vira "candidato a verificar".
3. **Nunca reproduzir segredo inteiro** no relatório (só tipo e localização).
4. **Prioridade ≠ certeza.** Severidade e confiança são eixos separados.
5. **Menor correção eficaz**, na causa raiz (servidor), não no sintoma (front-end).

## Ferramentas do pentest autorizado (fase 1)

O orquestrador `scripts/pentest-autorizado.py` chama scanners open source
**já instalados** — nunca baixa binário automaticamente. Instale somente de
fontes oficiais, de preferência num diretório de ferramentas do seu
usuário que esteja no `PATH` (o orquestrador também procura em
`~/workspace/tools/bin/`):

| Ferramenta | Fonte oficial | Versão testada |
|---|---|---|
| Semgrep | PyPI (`pip install semgrep` num venv) | 1.189.0 |
| Trivy | releases `aquasecurity/trivy` no GitHub (conferir checksum) | 0.77.0 |
| Nuclei | releases `projectdiscovery/nuclei` no GitHub (conferir checksum; templates oficiais com `nuclei -update-templates`) | 3.11.1 |
| Nmap | pacote do sistema (`sudo apt install nmap`) ou pacotes oficiais extraídos em espaço do usuário | 7.94 |
| testssl.sh | clone de `drwetter/testssl.sh` (precisa de `hexdump`) | 3.3dev |
| OWASP ZAP | releases `zaproxy/zaproxy` no GitHub (precisa de Java 17+; testado com Temurin JRE 21) | 2.17.1 |

Notas de uso: na primeira execução o Trivy baixa o banco de vulnerabilidades,
o Semgrep baixa as regras `p/default` e o Nuclei usa os templates oficiais —
tudo das fontes dos próprios projetos. Ferramenta ausente é pulada com
instrução de instalação. As três travas continuam obrigatórias: autorização
declarada, alvo exato no arquivo de escopo e simulação por padrão.

## Limitações (o que ficou de fora)

- **Pentest com travas de autorização.** A varredura orquestrada é a fase 1;
  o sistema em `pentest/` executa o método com escopo estruturado,
  allowlist, laboratório com gabarito e IA plugável, provando achado antes
  de reportar. Autenticado com matriz de papéis, playbooks de lógica de
  negócio e reteste são as fases seguintes do
  [plano](docs/plano-pentest.md).
- **Não cobre** segurança de rede/infra profunda (firewall, segmentação), binários/
  memória (C/C++), mobile nativo a fundo, nem conformidade legal (LGPD é tema próprio).
- **Não garante ausência de brechas.** Cobre as classes de falha mais comuns e graves;
  falha nova aparece toda semana — rode de novo a cada mudança relevante e mantenha
  dependências atualizadas.
- Conteúdo das fontes foi **assimilado e reescrito**; para profundidade máxima, siga
  os links em [CREDITS.md](CREDITS.md) (OWASP ASVS e Cheat Sheets são a referência).

## Licença

O conteúdo próprio deste repositório é licenciado sob
[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
(CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/):
uso, cópia e adaptação livres **sem fins comerciais** (incluindo venda por
terceiros), com crédito ao autor e compartilhamento das adaptações sob a
mesma licença. Texto legal completo em [LICENSE](LICENSE). As fontes
assimiladas mantêm suas próprias licenças — ver [CREDITS.md](CREDITS.md).

> Troca de licença em 14/12/2026: até essa data o repositório era oferecido
> sob MIT; cópias obtidas antes mantêm os direitos da MIT. A partir de
> 14/12/2026, vale a CC BY-NC-SA 4.0.
