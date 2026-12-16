# Técnica: scroll-scrub com Web Animations API (sem GSAP)

**Status**: receita baseada na leitura do `CursosBlack` e `MovimentoBlack` do Human Academy (ficha `black-humanacademy-inscricoes`). **Ainda não implementada nem testada** neste estúdio.
**Classe**: Elementor + JS próprio leve (≈1–3 KB). **Mobile**: manter com versão simples ou desligar.

## Ideia
Em vez de reagir a cada evento de scroll movendo elementos, criar a animação inteira com `element.animate()`, **pausar**, e deixar o scroll apenas escrever `animation.currentTime`. O navegador interpola e compõe na GPU; o seu código só calcula o progresso.

## Esqueleto (genérico, nosso)
```js
const secao = document.querySelector('.hey-universo');
const palco = secao.querySelector('.hey-palco');           // position: sticky; top:0; height:100svh
const itens = [...secao.querySelectorAll('.hey-capa')];
const reduz = matchMedia('(prefers-reduced-motion: reduce)').matches;
if (!reduz) {
  const anims = itens.map((el, i) => {
    const a = el.animate(
      [{ transform: 'translate(-50%,-50%) translate3d(0,0,0) scale(1.3)' },
       { transform: `translate(-50%,-50%) translate3d(${x(i)}px,${y(i)}px,0) scale(.86)` }],
      { duration: 1000, easing: 'cubic-bezier(.45,0,.55,1)', fill: 'both' });
    a.pause(); return a;
  });
  let quadro = 0;
  const atualizar = () => {
    quadro = 0;
    const total = secao.offsetHeight - palco.offsetHeight;
    const p = Math.min(1, Math.max(0, -secao.getBoundingClientRect().top / total));
    anims.forEach(a => a.currentTime = p * 1000);
  };
  addEventListener('scroll', () => { quadro ||= requestAnimationFrame(atualizar); }, { passive: true });
}
```
Medidas de partida lidas na referência: seção ≈245 svh, easing `cubic-bezier(.45,0,.55,1)`, fim da abertura em 86% do progresso, texto central entre 18% e 72%.

## Checklist
- [ ] Estado final estático e legível sem JS e em `prefers-reduced-motion`.
- [ ] Nenhum ancestral do palco com `overflow: hidden` (quebra o sticky).
- [ ] Recalcular posições em `ResizeObserver` e `document.fonts.ready`.
- [ ] Pausar o trabalho quando a seção não está visível (`IntersectionObserver`) e com a aba oculta (`visibilitychange`).
- [ ] `will-change: transform` só nos elementos animados; medir FPS em celular de entrada.
- [ ] Testar 1440, 1024, 390 e reduced-motion.
