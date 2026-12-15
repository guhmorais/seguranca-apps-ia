# Créditos, fontes e licenças

Este repositório é uma **assimilação reescrita em pt-BR**: método, estrutura e
conhecimento foram estudados nas fontes abaixo e reescritos com palavras
próprias. Nenhum código de terceiros foi copiado; os scripts locais são originais. Onde uma fonte é citada como
referência de aprofundamento, o conteúdo completo permanece no original.

## Licença deste repositório

O conteúdo próprio é licenciado sob **CC BY-NC-SA 4.0** (uso livre sem fins
comerciais, com crédito e compartilhamento sob a mesma licença), desde
14/12/2026 — antes era MIT, e cópias obtidas antes mantêm aqueles direitos.
As fontes abaixo mantêm suas próprias licenças.

## Fontes estudadas

### 1. Cloudflare — security-audit-skill
- https://github.com/cloudflare/security-audit-skill
- Licença: **MIT** (Copyright © 2025-2026 Cloudflare, Inc.)
- Assimilado: modos de operação (orientação / auditoria completa / revisão de
  diff / modelo de ameaças), princípios de evidência (fronteira + resultado,
  prioridade ≠ certeza, verificação independente), ideia de baseline entre
  auditorias. Os scripts e o benchmark originais **não** foram copiados.

### 2. engrshoaibh — owasp-security-audit-skill
- https://github.com/engrshoaibh/owasp-security-audit-skill
- Licença: **Apache License 2.0**
- Assimilado: mapeamento para OWASP Top 10 / ASVS / API Top 10 / LLM Top 10,
  modos rápido e seguro-desde-o-início, intake de repositório desconhecido,
  rubrica de severidade, fechamento de segredo vazado (rotação).

### 3. Luigi Morel — software-audit-skill
- https://github.com/luigimorel/software-audit-skill
- Licença: **MIT** (Copyright © 2026 Luigi Morel)
- Assimilado: regra central "nunca confie no cliente", categorias práticas de
  pré-produção (dinheiro/preço, regras de BaaS, rate limiting), formato de
  relatório (veredito → corrija primeiro → achados → o que já está bom).

### 4. OWASP — Cheat Sheet Series
- https://github.com/OWASP/CheatSheetSeries · https://cheatsheetseries.owasp.org
- Licença: **Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0)**
- Uso aqui: conhecimento resumido e reescrito com atribuição, por tema
  (autenticação, sessão, XSS, upload, armazenamento de senhas, headers).
  Para o texto completo e normativo, consulte o site oficial. Se algum trecho
  futuro reproduzir material da série, ele herda CC BY-SA 4.0.

### 5. qazbnm456 — awesome-web-security
- https://github.com/qazbnm456/awesome-web-security
- Licença: **nenhuma declarada** no repositório consultado (todos os direitos
  reservados por padrão).
- Uso aqui: **somente referência/link** para aprofundamento. Nada copiado.

### 6. Checklist de testes (14 itens)
- Origem: reel de Yago Rocha (@o.yagorocha), "O que um hacker testa no teu app
  feito com IA", expandido neste repositório com verificação e correção por item.
- Uso aqui: incorporado como `checklist/checklist-auditoria.md`, expandido com
  as camadas extras (dependências, headers, rate limit, upload, logs/backup).

## Referências de aprofundamento (não copiadas)

- OWASP Top 10: https://owasp.org/Top10/
- OWASP ASVS: https://owasp.org/www-project-application-security-verification-standard/
- OWASP API Security Top 10: https://owasp.org/API-Security/
- OWASP Top 10 para LLMs: https://genai.owasp.org/llm-top-10/
- OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org

A matriz de controles (`controles.csv`) usa referências temáticas ao [ASVS 5.0.0](https://asvs.owasp.org/). Os critérios internos são próprios. Dependências externas seguem suas licenças.
