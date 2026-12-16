# Técnica: revelação por palavra com blur, guiada pelo scroll

**Quando usar**: título grande (>= 64 px) em seção escura, no máximo ~12 palavras, como "momento" da página (não em todo título).
**Quando evitar**: sites com meta de PSI muito alta e títulos longos; textos de leitura (corpo); páginas onde o título precisa estar lido já no LCP (nunca em título acima da dobra no carregamento).
**Classe Elementor**: Elementor + JS (~1 KB). **Testada** em navegador (demo), 2026-11-24.
**Origem do princípio**: observado em landing pages de produto.

## Princípio
Cada palavra tem um progresso próprio `--p` (0→1). O CSS traduz `--p` em `opacity` e `blur`. O JS só calcula o progresso a partir da posição do bloco e distribui entre as palavras de forma sequencial. Sem biblioteca, sem timeline.

## Receita
1. Estrutura: um wrapper `.hey-blur-title` com um heading dentro; quebras de linha com `<br>`.
2. CSS (copiar do demo):
   ```css
   .hey-blur-title.is-ready .hey-w{display:inline-block;opacity:calc(.12 + .88*var(--p,0));filter:blur(calc((1 - var(--p,0))*12px));will-change:filter,opacity}
   @media (prefers-reduced-motion:reduce){.hey-blur-title.is-ready .hey-w{opacity:1;filter:none;will-change:auto}}
   ```
3. JS: ver `components/animated-element/assets/titulo-blur-demo.html` (bloco "JS DO COMPONENTE"). Pontos críticos que o teste revelou:
   - montar o `aria-label` percorrendo `childNodes` e trocando `<br>` por espaço;
   - `aria-hidden` em cada palavra;
   - respeitar `prefers-reduced-motion` ajustando `--p = 1` direto;
   - atualizar dentro de `requestAnimationFrame` com listener `passive`.
4. Ajustes: janela de scroll (`start = 0.85·vh`, `end = 0.3·vh`), intensidade do blur (8–14 px), opacidade mínima (.08–.2).

## Armadilhas
- `textContent` sozinho cola palavras separadas por `<br>`.
- Muitas palavras borradas simultâneas pesam; mantenha o bloco curto.
- Em Elementor, não executar dentro do editor.
- Contraste: a palavra "apagada" (opacity .12) não deve carregar informação que o usuário precise antes de revelar; como a revelação acompanha o scroll normal, o conteúdo completo aparece ao ler.
