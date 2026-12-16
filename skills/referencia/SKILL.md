---
name: referencia
description: Analisa em profundidade um site, landing page ou experiência visual a partir de um link (direção de arte, composição, animações observadas em execução, stack, responsividade, UX), pontua nos 7 critérios, cria a ficha padronizada, extrai componentes e técnicas e atualiza o índice da biblioteca do KerningKey. Use quando o usuário enviar link(s) e pedir "analise essa referência", "adicione à biblioteca", "estude esse site".
argument-hint: "<url> [<url2> ...]"
---

# Analisador de referências

> **Qualidade antes de velocidade:** fluxo completo, capturas em resolução cheia e comparação com a referência, salvo se a pessoa pedir algo rápido.

Executa o workflow completo da biblioteca para cada link recebido em `$ARGUMENTS` (ou na conversa).

**Biblioteca:** `LIB = ${CLAUDE_PLUGIN_ROOT}/library` · `DADOS = ~/.kerningkey` (se `LIB` aparecer sem resolver: é a pasta `library` na raiz do plugin KerningKey, dois níveis acima de `skills/<nome>/`)

## Faça, nesta ordem
1. Leia `LIB/workflows/reference-analysis.md` **inteiro** e siga os 14 passos. Leia também `LIB/workflows/scoring-rubric.md` antes de pontuar.
2. Use um navegador que a sessão tenha (Claude in Chrome ou Playwright), em **aba nova**. Rode as sondas de `LIB/prompts/probes/*.js` com `javascript_tool` (cole o conteúdo do arquivo). Rolagem em passos, hover, e 4 viewports (1440, 1024, 768, 390). Restaure o tamanho da janela ao final.
3. Capturas **salvas em arquivo** em `DADOS/references/assets/<slug>/` (Playwright MCP `browser_take_screenshot` com `filename`, ou Chrome headless via Bash).
4. Escreva a ficha com `LIB/workflows/modelo-de-ficha.md` → `DADOS/references/websites/<slug>.md` (ou `landing-pages/`). Preencha todas as seções; o que não deu para medir vira "Não identificado".
5. Extraia componentes (modelo em `LIB/components/_template.md`, gravados em `DADOS/components/`) e técnicas reproduzíveis (`DADOS/techniques/`) **apenas** quando houver algo reutilizável.
6. `python3 -I LIB/query.py reindex`.
7. Responda: resumo de 5–8 linhas, notas por critério, o que aproveitar no Elementor, caminhos criados, limitações.

## Regras
- Cada afirmação técnica leva rótulo: **Confirmado / Evidência observada / Hipótese técnica / Não identificado**.
- Nunca copiar código, textos, imagens ou marca: extrair princípios e medidas. Não enviar formulários nem criar contas no site analisado.
- Bloqueio (login, bot-wall, geo): `status: partial|blocked`, `confidence: low`, registre a limitação e peça prints/HTML ao usuário.
- Já existe ficha com o mesmo `id`? Atualize (não duplique) e anote a data da reanálise.
- Vários links: um por vez, na ordem; ao fim, uma tabela comparativa curta.
- Animação pesada ou site muito longo: delegue a investigação de movimento ao agente `animation-analyst` e consolide o relatório dele na ficha.
