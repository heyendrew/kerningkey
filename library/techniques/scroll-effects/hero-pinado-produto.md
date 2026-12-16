# Técnica: hero pinado que revela a tela do produto

**Status**: receita baseada em observação de sites reais e na API oficial (`knowledge/gsap/gsap-scrolltrigger` e `gsap-timeline`). **Ainda não implementada nem testada.**
**Classe**: Elementor + biblioteca (GSAP + ScrollTrigger). **Mobile**: desligar.

## Quando usar
Landing de produto/serviço digital em que a tela/entrega é o argumento de venda. Evitar em sites institucionais sensíveis a PSI.

## Esqueleto (GSAP 3.13)
```js
gsap.registerPlugin(ScrollTrigger);
const mm = gsap.matchMedia();
mm.add('(min-width: 1024px) and (prefers-reduced-motion: no-preference)', () => {
  const tl = gsap.timeline({
    defaults: { ease: 'power2.inOut' },
    scrollTrigger: { trigger: '.hey-hero', start: 'top top', end: '+=120%', pin: true, scrub: 0.6 }
  });
  tl.to('.hey-hero-title', { autoAlpha: 0, filter: 'blur(8px)', duration: 0.3, ease: 'none' }, 0)
    .fromTo('.hey-hero-tela', { yPercent: 40, scale: 0.92 }, { yPercent: 0, scale: 1, duration: 0.55 }, 0.1)
    .from('.hey-hero-card', { autoAlpha: 0, y: 24, scale: 0.9, duration: 0.2, ease: 'back.out(1.5)', stagger: 0.12 }, 0.45);
});
```
Valores de partida vêm do que foi lido na referência (0,55 s `power2.inOut` para a tela; 0,3 s para o título; `back.out(1.5)` 0,2 s nos pops). São **pontos de partida**, não cópia do código deles.

## Checklist
- [ ] Hero legível e completo **sem JS** (estado inicial = estado final estático).
- [ ] Pin só em desktop; mobile em coluna sem pin (como a referência faz).
- [ ] `ScrollTrigger.refresh()` após fontes/imagens carregarem.
- [ ] Container pai sem `overflow:hidden` (quebra o pin); pinar um wrapper externo.
- [ ] Imagem da tela em WebP com dimensões; título não depende de animação para aparecer no LCP.
- [ ] Testar 1440, 1024, 390 e `prefers-reduced-motion`.
