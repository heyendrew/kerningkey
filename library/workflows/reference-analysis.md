# Workflow: análise de referência por link

> `LIB` é a pasta `library` do plugin e `DADOS` é `~/.kerningkey` (onde as fichas e capturas são gravadas).

Objetivo: transformar um link em **ficha padronizada + componentes + técnicas**, consultáveis depois sem reanalisar. Executado pela skill `design-reference-analyzer` (ou pelo `/design`). Para observação pesada de animação, delegue ao subagente `animation-analyst`.

## Princípios
- Observar a página **em funcionamento**, não só o estado inicial.
- Cada afirmação técnica leva um rótulo: **Confirmado** (lido do runtime/código), **Evidência observada** (comportamento visto que sugere algo), **Hipótese técnica** (inferência), **Não identificado**.
- Nunca copiar código, textos ou imagens para reuso: extrair princípios e medidas.
- Se o acesso for bloqueado (login, bot-wall, geo): registrar a limitação, `status: partial|blocked`, `confidence: low`, e pedir ao usuário prints/HTML.

## Ferramentas (nesta ordem de preferência)
1. **Chrome do usuário** (`mcp__claude-in-chrome__*`): navegação real, JS na página, scroll, hover. Carregue as ferramentas com UM `ToolSearch` (`tabs_context_mcp`, `navigate`, `computer`, `javascript_tool`, `read_page`, `get_page_text`, `resize_window`, `read_network_requests`). Sempre abrir **aba nova**.
2. **Capturas salvas em arquivo**: o Chrome devolve a imagem só na conversa. Para salvar PNG na biblioteca use o Playwright MCP (`browser_take_screenshot` com `filename`) ou Chrome headless via Bash (`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --screenshot=ARQ --window-size=1440,900 URL`).
3. `curl` para HTML cru e lista de scripts (rápido, mas é só a camada estática).

## Cópia interna (padrão do estúdio desde 26/11/2026)
Toda referência analisada ganha uma **cópia fechada, só local**, para estudo (`DADOS/references/snapshots/<slug>/`). Nunca publicar nem servir publicamente; nunca reaproveitar texto, imagem ou código em entregas (a ficha guarda só medidas e princípios).
- Como: abrir a página com o Playwright, rolar até o fim e salvar o DOM renderizado com `browser_evaluate` + `filename` (o arquivo cai no disco sem passar pela conversa); depois `python3 -I tools/mirror_page.py <url> <slug> --nome "Título" --dom <arquivo>`. Sem `--dom` usa o HTML do servidor (perde seções montadas só por JS).
- Conferir a cópia: altura total e alturas das seções iguais às do original, imagens quebradas = 0, estados de entrada ocultos revelados.
- Registrar na ficha uma seção "Cópia interna" e as limitações (sem JS, sem vídeo em movimento).
- Chrome headless (`--dump-dom`) pode quebrar apps que falham ao hidratar; preferir o Playwright MCP.

## Passos

1. **Preparar**: slug (`kebab-case`), pasta `DADOS/references/assets/<slug>/`. Checar se o id já existe (`python3 -I query.py show <slug>`): se existe, é atualização, não duplicata.
2. **Estático (curl)**: `<title>`, meta, scripts, CSS, fontes, `generator`. Já dá pistas da stack.
3. **Runtime (Chrome)**, em 1440×900:
   - Rodar `prompts/probes/probe-stack.js` → bibliotecas e fontes carregadas.
   - Rodar `probe-tokens.js` → cores, tipografia, variáveis CSS.
   - Rodar `probe-layout.js` → seções, alturas, containers, ritmo.
4. **Percorrer a página**: rolar do topo ao fim em passos de ~70% da viewport, esperando 600–800 ms. Em cada parada: capturar; anotar o que entrou/mudou. Rodar `probe-animation.js` no topo, no meio e no fim (a contagem de animações e ScrollTriggers muda).
5. **Interações**: hover em botões, cards, itens de menu; abrir menu; testar CTAs (sem enviar formulários); movimento do mouse se houver cursor customizado.
6. **Responsivo**: `resize_window` para 1024, 768 e 390. Reexecutar `probe-layout.js` e capturar topo, meio, menu aberto. Restaurar o tamanho ao final.
7. **Capturas finais** salvas em `DADOS/references/assets/<slug>/` com nome `<slug>-<viewport>-<posição>.png`.
8. **Experiência e acessibilidade**: foco por teclado (Tab 5 vezes), contraste dos textos principais (ver `knowledge/ui-craft/visual-critique/critique-color`), `prefers-reduced-motion` presente no CSS?, alvos de toque no mobile.
9. **Escrever a ficha** a partir de `LIB/workflows/modelo-de-ficha.md`, em `DADOS/references/websites/<slug>.md` (ou `DADOS/references/landing-pages/<slug>.md` se for LP; crie a pasta se não existir). Preencher TODAS as seções; o que não foi possível medir vira "Não identificado" ou "Limitações".
10. **Pontuar** conforme `workflows/scoring-rubric.md` (justificativa obrigatória, `null` onde não observado).
11. **Extrair componentes** relevantes (hero, header, etc.) em `DADOS/components/<categoria>/<id>.md` a partir de `LIB/components/_template.md`, com medidas reais.
12. **Extrair técnicas reproduzíveis** em `DADOS/techniques/<tema>/<nome>.md` (só se houver algo realmente reutilizável, com passo a passo e classe Elementor).
13. **Atualizar o índice**: `python3 -I LIB/query.py reindex`.
14. **Responder ao usuário**: resumo de 5–8 linhas (o que a referência faz de melhor, notas, o que dá para aproveitar no Elementor), caminhos dos arquivos criados, limitações.

## Qualidade mínima de uma ficha completa
- Pelo menos 6 capturas (desktop topo/meio/fim, mobile topo/meio, uma interação).
- Paleta com hex e papel de cada cor, escala tipográfica com tamanhos reais, 3+ medidas de espaçamento.
- Lista de animações com gatilho, duração e easing quando observável.
- Tabela de engenharia com rótulos de certeza.
- Notas com justificativa.
