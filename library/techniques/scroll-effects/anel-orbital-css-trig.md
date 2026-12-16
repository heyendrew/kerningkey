# Técnica: pilha de capas que vira anel orbital com CSS trigonométrico (scroll-scrub leve)

**Status**: **implementada e testada** em `tests/proto-human/` (1440, 390, reduced-motion, render no Elementor via WP-CLI). Ideia vem do estudo do Human Academy (ficha `black-humanacademy-inscricoes`); a arquitetura é nossa.
**Classe**: personalizada (HTML widget: CSS + ~40 linhas de JS). **Mobile**: manter com 16 capas.
**Não testado**: celular de entrada, 768/1024, Safari/Firefox, editor do Elementor.

## Ideia
Em vez de uma animação por capa, o palco tem **duas variáveis animadas** e cada capa calcula a própria posição em CSS:
- `--k` (número 0→1, `@property`): progresso de abertura. Uma única animação WAAPI, **pausada**; o scroll só escreve `currentTime`.
- `--a` (ângulo, `@property`): rotação do anel. Uma única animação CSS infinita (48 s) que roda só com a seção visível.
- Cada capa: `x = pilha + (cos(ângulo)·rx − pilha)·ki`, `y = pilha + (sin(ângulo)·ry − pilha)·ki`, com `ki = clamp(0, k·1,3 − i/n·0,3, 1)` (stagger de abertura).

## Esqueleto
```css
@property --k{syntax:'<number>';inherits:true;initial-value:1}
@property --a{syntax:'<angle>';inherits:true;initial-value:0deg}
.uni{height:245svh;overflow-x:clip}           /* clip, nunca hidden */
.palco{position:sticky;top:0;height:100svh;--k:1;--rx:360px;--ry:360px}
.capa{
  --ki:clamp(0,calc(var(--k)*1.3 - var(--i)/var(--n)*.3),1);
  --ang:calc(var(--a) + var(--i)/var(--n)*360deg - 90deg);
  --rank:calc(var(--i) - (var(--n) - 1)/2);
  --tx:calc(var(--rank)*14px + (cos(var(--ang))*var(--rx) - var(--rank)*14px)*var(--ki));
  --ty:calc(var(--rank)*-12px + (sin(var(--ang))*var(--ry) + var(--rank)*12px)*var(--ki));
  position:absolute;left:50%;top:50%;
  transform:translate(-50%,-50%) translate3d(var(--tx),var(--ty),0) perspective(900px)
    rotateZ(calc(-4deg*(1 - var(--ki)) + var(--s)*12deg*var(--ki)))
    scale(calc(1.3 - .4*var(--ki)));
}
@keyframes orbita{to{--a:360deg}}
.uni[data-visivel] .palco{animation:orbita 48s linear infinite}
```
```js
const anim = palco.animate([{'--k':0},{'--k':1}], {duration:1000, easing:'cubic-bezier(.45,0,.55,1)', fill:'both'});
anim.pause();
addEventListener('scroll', () => requestAnimationFrame(() => {
  const tot = uni.offsetHeight - palco.offsetHeight;
  const p = Math.min(1, Math.max(0, -uni.getBoundingClientRect().top / tot));
  anim.currentTime = Math.min(1, p / 0.86) * 1000;       // abre em 86% do scroll
}), {passive:true});
```
Raio: medir os retângulos de texto da mensagem central (`Range.getClientRects`), `R = maior distância ao centro + meia diagonal da capa + folga` e gravar `--rx/--ry`; refazer em `resize`, `ResizeObserver` e `document.fonts.ready`.

## Medidas que funcionaram (1440×900)
Seção 245 svh (230 svh no mobile); capa `clamp(7.5rem,10.5vw,9.75rem)` em 16:10 (mobile `clamp(5rem,24vw,6.5rem)`); 24 capas (16 no mobile); raio medido 359 px (desktop) e 221 px (390); mensagem central `clamp(19rem,26vw,24rem)`.

## Checklist
- [ ] `overflow-x:clip` (não `hidden`) no contêiner; nenhum ancestral com `overflow:hidden` entre o palco e a viewport.
- [ ] `@supports not (transform:translate(calc(cos(1deg)*1px)))` → grade estática legível.
- [ ] `prefers-reduced-motion`: sem animações, `--k:1`, seção sem altura extra, **medir o raio mesmo assim**.
- [ ] No Elementor: fonte do kit vence (h2/p/a) → `font-family` e cor explícitas com `body .classe`.
- [ ] Guarda do editor (`body.elementor-editor-active`) → estático.
- [ ] Medir FPS em celular de entrada antes de usar em produção.
