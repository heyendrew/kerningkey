# Classificação de efeitos para Elementor Pro

Antes de prometer um efeito, classifique e escolha a solução mais leve. **Aviso de versão:** os sites do estúdio rodam Elementor 4.x com **PRO Elements** (alternativa ao Pro oficial). Recurso que aparece como "Pro" na documentação deve ser **verificado no site de destino** antes de planejar em cima dele.

## As 5 classes

| Classe | Significa | Custo típico |
|---|---|---|
| **Nativa** | Só controles do Elementor (Motion Effects, Sticky, widgets, containers). | 0 KB extra |
| **Elementor + CSS** | Nativo + CSS no CSS personalizado do próprio widget ou contêiner (`settings.custom_css`, com `selector`). | 0 KB de JS |
| **Elementor + JS** | Nativo + CSS + script leve (IntersectionObserver, toggle de classe). | < 2 KB |
| **Elementor + biblioteca** | GSAP/ScrollTrigger, Lenis, Lottie, Swiper (extra). | 10–60 KB |
| **Personalizada** | WebGL/Three.js, canvas, lógica complexa, iframe/embed próprio. | alto; evitar |

## Perguntas obrigatórias (as 9 do briefing)
1. Dá nativamente? 2. Precisa de CSS? 3. Precisa de JS? 4. Precisa de biblioteca? 5. Qual a alternativa **mais leve**? 6. Como não quebrar o responsivo? 7. Impacto em performance? 8. Como preservar acessibilidade? 9. Como organizar para manutenção?

## Tabela de decisão

| Efeito | Classe | Como | Cuidado |
|---|---|---|---|
| Entrada fade/slide de elementos | Nativa | Advanced > Motion Effects > Entrance Animation | Velocidade custom via CSS (`animation-duration`) |
| Entrada com stagger, blur→nítido, máscara | Elementor + CSS | Classe `hey-reveal` + `@keyframes`/`transition`; gatilho por IntersectionObserver (JS ~1 KB) ou CSS `animation-timeline: view()` como aprimoramento progressivo (`@supports`) | Estado inicial oculto só quando JS ativo (`html.js`), senão conteúdo some sem JS |
| Header fixo | Nativa | Sticky no container do header | Altura reservada para evitar salto |
| Header que encolhe/ganha fundo ao rolar | Elementor + CSS | Sticky com *Effects Offset*; o Elementor adiciona a classe `elementor-sticky--effects` quando passa do offset: estilizar por ela | Confirmar nome da classe no site (inspecionar) |
| Parallax de fundo | Nativa | Background > Motion Effects > Scrolling | Desligar em mobile (controle por dispositivo) |
| Efeitos de scroll (translate, rotate, blur, opacidade) | Nativa | Motion Effects > Scrolling Effects | Muitos elementos juntos pesam no mobile |
| Efeito de mouse (tilt, track) | Nativa | Motion Effects > Mouse Effects | Só desktop (`hover:hover`) |
| Hover de botão/card | Nativa ou CSS | `transition` em `transform`/`opacity`/`background-color` | Nunca animar `width/height/top/left` |
| Contador de números | Nativa | Widget Counter | Valor final no HTML (SEO/acessibilidade) |
| Carrossel / slider | Nativa | Carousel/Media Carousel (Swiper) | Autoplay só com pausa e sem texto essencial |
| Letreiro infinito (marquee) | Elementor + CSS | Faixa duplicada + `@keyframes translateX(-50%)` | `prefers-reduced-motion`: parar |
| Cards empilhando no scroll | Elementor + CSS | Containers com `position:sticky; top: calc(var(--n)*24px + 96px)` | Qualquer ancestral com `overflow:hidden/auto` quebra o sticky: checar |
| Texto revelando por linha/palavra | Elementor + biblioteca | GSAP SplitText (gratuito) ou split manual em JS | Manter o texto legível por leitor de tela (`aria-label` no pai) |
| Seção "pinned" com troca de conteúdo no scroll | Elementor + biblioteca | GSAP ScrollTrigger `pin` + timeline | Em mobile preferir versão empilhada (`gsap.matchMedia`) |
| Scroll suave (inércia) | Elementor + biblioteca | Lenis + ScrollTrigger | Ver `gsap-in-elementor.md`; avaliar se vale o custo |
| Cursor customizado | Elementor + JS | `div` fixo + `mousemove` + `transform` | Só `(hover:hover) and (pointer:fine)`; manter cursor nativo em links/inputs se perder clareza |
| Botão magnético | Elementor + JS | `mousemove` no botão com `transform` limitado | Desktop apenas |
| Lottie | Nativa/biblioteca | Widget Lottie (Pro) ou `lottie-web` | JSON pesado: otimizar; lazy |
| Transição entre páginas | Nativa (verificar) | Site Settings > Page Transitions (Pro) | Não depender se for PRO Elements: testar |
| Texto com gradiente, blend modes, `clip-path` | Elementor + CSS | `background-clip:text`, `mix-blend-mode` | Contraste e fallback |
| Vídeo de fundo | Nativa | Container/Section background video | Poster e peso; desligar no mobile se > 1 MB |
| WebGL / Three.js / shader | Personalizada | Embed em HTML widget, carregado só quando visível | Orçamento alto; só se for o coração da proposta |
| Efeitos 3D de device (mockups) | Elementor + CSS | `transform: perspective() rotate3d()` ou imagem pré-renderizada | Imagem pré-renderizada costuma ser mais leve e mais bonita |

## Alternativa mais leve: sempre tentar nesta ordem
1. Nativo → 2. CSS puro → 3. IntersectionObserver + classe → 4. GSAP (um arquivo, carregado só nas páginas que usam) → 5. outras bibliotecas.

## Responsividade
- Unidades fluidas: `clamp()`, `min()`, `vw` com teto; evitar altura fixa em `px` para texto.
- Efeito complexo ganha **versão simplificada** em mobile (não só "empilha"): `gsap.matchMedia` ou `@media`.
- Containers Elementor: `flex-wrap`, `gap` por breakpoint; testar os breakpoints extras (laptop/widescreen) se estiverem ativos.

## Acessibilidade
- `prefers-reduced-motion: reduce` desliga movimento não essencial (CSS e JS).
- Conteúdo nunca depende de animação para existir no DOM; foco visível mantido; sem autoplay com som; nada piscando.

## Manutenção
- Prefixo de classes do projeto (`hey-`), tokens na Kit, CSS personalizado no próprio widget ou contêiner, JS em um snippet nomeado e comentado, com a lista de páginas onde carrega.
