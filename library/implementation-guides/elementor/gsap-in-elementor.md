# GSAP, ScrollTrigger e Lenis dentro do Elementor

Referência de API: `knowledge/gsap/` (skills oficiais da GreenSock: core, timeline, scrolltrigger, plugins, utils, performance). Este guia cobre só a **integração com Elementor/WordPress**. GSAP e todos os plugins são gratuitos segundo o README oficial da GreenSock (conferir os termos atuais em gsap.com antes de usar em projeto de cliente). O `knowledge/gsap/LICENSE` é a licença MIT das **skills**, não da biblioteca.

## 1. Como carregar (da melhor para a pior)

1. **Snippet PHP (Code Snippets) com `wp_enqueue_script` condicional**: carrega só nas páginas que usam, com `defer`, e permite hospedar os arquivos no próprio site.
   ```php
   add_action('wp_enqueue_scripts', function () {
     if (!is_page([522])) return;                     // IDs das páginas com animação
     $base = content_url('/uploads/hey-js/');          // arquivos hospedados localmente
     wp_enqueue_script('gsap',   $base.'gsap.min.js',          [], '3', ['strategy'=>'defer','in_footer'=>true]);
     wp_enqueue_script('gsap-st',$base.'ScrollTrigger.min.js', ['gsap'], '3', ['strategy'=>'defer','in_footer'=>true]);
     wp_enqueue_script('hey-motion',$base.'hey-motion.js',     ['gsap','gsap-st'], '1', ['strategy'=>'defer','in_footer'=>true]);
   });
   ```
   (`strategy => defer` exige WordPress ≥ 6.3.)
2. **Elementor > Custom Code** (Pro): colar `<script src=...>` no *Body – End* com condição por página. Mais simples, menos controle.
3. **Widget HTML** na própria página: serve para teste, não para produção (duplica ao copiar a seção).

CDN (jsDelivr/cdnjs) funciona, mas adiciona conexão de terceiro; para sites com meta de PSI alto, hospedar localmente. **Fixe uma versão testada**, não use `@latest`.

## 2. Padrão seguro de script (`hey-motion.js`)
```js
(function () {
  if (!window.gsap) return;
  document.documentElement.classList.add('js');                       // CSS só esconde estado inicial se houver JS
  if (document.body.classList.contains('elementor-editor-active')) return;   // não rodar dentro do editor
  if (window.elementorFrontend && elementorFrontend.isEditMode && elementorFrontend.isEditMode()) return;

  gsap.registerPlugin(ScrollTrigger);
  const mm = gsap.matchMedia();

  mm.add('(prefers-reduced-motion: no-preference)', () => {
    // Reveal em lote: elementos com a classe hey-reveal (CSS Classes no Elementor)
    ScrollTrigger.batch('.hey-reveal', {
      start: 'top 88%', once: true,
      onEnter: (els) => gsap.to(els, { autoAlpha: 1, y: 0, duration: 0.7, ease: 'power3.out', stagger: 0.08, overwrite: true }),
    });
  });

  mm.add('(prefers-reduced-motion: reduce)', () => {
    gsap.set('.hey-reveal', { autoAlpha: 1, y: 0 });                  // mostra tudo, sem movimento
  });

  // Recalcular posições quando fontes e imagens mudam o layout
  (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(() => ScrollTrigger.refresh());
  window.addEventListener('load', () => ScrollTrigger.refresh());
})();
```
CSS correspondente (CSS personalizado do widget ou contêiner animado, com `selector`):
```css
html.js .hey-reveal { opacity: 0; transform: translateY(24px); }      /* só com JS ativo */
@media (prefers-reduced-motion: reduce) { html.js .hey-reveal { opacity: 1; transform: none; } }
```
Regras:
- **Nunca** esconder o hero acima da dobra à espera do JS (prejudica LCP). Hero entra com CSS puro (`animation` curta) ou aparece direto.
- Classes aplicadas em Elementor: Advanced > CSS Classes (ex.: `hey-reveal`).
- Se algo falhar, o conteúdo deve continuar visível (progressive enhancement). Testar com JS desligado.

## 3. Lenis (scroll suave) + ScrollTrigger
Só use se a proposta pedir sensação de "inércia". Custos e riscos: peso extra, conflito com âncoras (`#id`), popups do Elementor (travam scroll), scroll interno de modais e menus, e percepção de "pesado" no mobile.
Integração oficial recomendada:
```js
const lenis = new Lenis({ lerp: 0.1, smoothWheel: true });           // touch continua nativo por padrão
lenis.on('scroll', ScrollTrigger.update);
gsap.ticker.add((t) => lenis.raf(t * 1000));
gsap.ticker.lagSmoothing(0);
```
- Desligar com `prefers-reduced-motion`, no editor, e dentro de elementos com `data-lenis-prevent` (modais, menus rolantes).
- Âncoras: `lenis.scrollTo('#id', {offset: -80})` em vez de `scroll-behavior:smooth` (que conflita).
- Se o objetivo é só "suavizar", considere nada: o scroll nativo é mais acessível e leve.

## 4. Padrões comuns e classe
| Padrão | Implementação |
|---|---|
| Reveal em lote | `ScrollTrigger.batch` (acima). Elementor + biblioteca. |
| Reveal simples sem GSAP | IntersectionObserver + classe `is-in` + `transition` CSS. **Elementor + JS, ~1 KB**: preferir quando só há fade/slide. |
| Texto por linhas | `SplitText` (grátis) com `type:'lines'` e `autoSplit:true`; criar a animação dentro de `onSplit()` e retorná-la (re-split ao carregar fontes/redimensionar). Ver `knowledge/gsap/gsap-plugins`. |
| Seção pinned | `ScrollTrigger.create({trigger, pin:true, start:'top top', end:'+=100%'})` só em `(min-width: 1024px)`. |
| Parallax leve | `gsap.to(el,{yPercent:-12, ease:'none', scrollTrigger:{scrub:true}})`; imagens maiores que o recipiente (`overflow:hidden`). |

## 5. Armadilhas específicas do Elementor
- Containers com `overflow:hidden` + `ScrollTrigger pin` quebram o pin: pinar um wrapper externo.
- Editor do Elementor recarrega widgets por AJAX: scripts de página não devem rodar no editor (guard acima).
- Sticky nativo do Elementor + GSAP no mesmo elemento: escolher um só.
- Cache/minificação (LiteSpeed, WP Rocket, Cloudflare Rocket Loader) pode reordenar ou adiar scripts: excluir `hey-motion.js` e `gsap` da combinação/atraso se der erro.
- `transform` aplicado por Elementor Motion Effects e por GSAP no mesmo elemento brigam: separar em wrapper e filho.
