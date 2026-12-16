# Orçamento de performance para animação e interação

Meta de referência: **PageSpeed mobile > 92**. Animação é o primeiro lugar onde se perde esses pontos.

## Regras de bolso
1. **Anime só `transform` e `opacity`** (e `filter` com moderação). Nunca `width/height/top/left/margin` (força layout). Detalhes: `knowledge/motion/animation-performance` e `knowledge/gsap/gsap-performance`.
2. **Nada acima da dobra depende de JS para aparecer** (LCP). O hero usa CSS puro ou fica estático.
3. **Reserve espaço** para imagens/fontes/embeds (dimensões, `aspect-ratio`) para não gerar CLS.
4. **Uma biblioteca de animação por página**, carregada só onde usada, `defer`, hospedada localmente quando possível. Ordem de grandeza (confirmar no arquivo servido): GSAP core ~ dezenas de KB gz, ScrollTrigger ~ 10–15 KB gz, Lenis poucos KB.
5. **Limite de elementos animados simultâneos**: poucas dezenas; em listas longas animar em lote com `once:true`.
6. **Mobile ganha versão reduzida**: desligar parallax, pin e efeitos de mouse (`matchMedia`).
7. **`will-change`** só durante a animação, nunca permanente em muitos elementos.
8. **`prefers-reduced-motion`** sempre respeitado.
9. **INP**: handlers de `mousemove`/`scroll` com `requestAnimationFrame`/`passive:true`; nada de layout thrashing (ler e escrever em lotes).
10. **Vídeo/Lottie/WebGL**: carregar sob demanda (IntersectionObserver), com poster/fallback estático.

## Como medir (não presumir)
- PSI/Lighthouse mobile em **3 execuções**, usar a mediana (o resultado é bimodal em alguns sites).
- Chrome DevTools Performance: procurar *long tasks* durante o scroll.
- `probe-animation.js` conta transições, keyframes, `will-change` e ScrollTriggers.
- Antes/depois: registrar na ficha/projeto o delta de peso (KB) e de pontuação.

## Orçamento por tipo de projeto (ponto de partida)
| Tipo | JS de animação extra | Observação |
|---|---|---|
| Site institucional / médico (SEO e velocidade importam) | ≤ 15 KB, preferencialmente 0 (CSS + IntersectionObserver) | Priorizar PSI |
| Landing de campanha | ≤ 50 KB (GSAP + ScrollTrigger) | LCP intocável |
| Site de portfólio/experimental | livre, com fallback e versão mobile | Pode usar Lenis/WebGL |
