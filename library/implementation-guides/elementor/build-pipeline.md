# Pipeline de construção no Elementor (padrão do estúdio)

Padrão para páginas novas em WordPress + Elementor **quando há SSH + WP-CLI**. Sem SSH, edita-se pelo wp-admin no navegador.

## Antes de tudo
As regras de montagem estão na skill `kerningkey:elementor` e valem aqui: caixa de imagem / caixa de ícone no lugar de 3 widgets, sem contêiner sobrando, **CSS personalizado no próprio widget ou contêiner** (página vazia).

## Ideia
Em vez de arrastar widgets, um script Python **gera o JSON `_elementor_data`**. A página inteira fica versionável, reprodutível e parametrizável (cores, textos, imagens).

## Helpers (copiar do v5 para um módulo reutilizável quando fizer a próxima página)
```python
def rid():            # id de 7 hex aleatório (seed fixo para build reprodutível)
def sz(v, u="px"):    # {"unit":u,"size":v,"sizes":[]}
def cont(children, cls="", direction="column", boxed=False, css="", **kw)   # container (elType "container"); css -> settings.custom_css
def w(widgetType, cls="", css="", **settings)                                # widget genérico; css -> settings.custom_css (com `selector`)
def icon_box(title, text, icon=None, tag="h3", css="")               # icon-box; icon=None -> selected_icon {"value":"","library":""}
def image_box(img, title, text, tag="h3", css="")                    # image-box
def T(prefix="", fam="DM Sans", wt="400")                            # typography custom
def head(text, tag="h2", cls="", align="left")                       # widget heading
def txt(html, cls="")  def btn(text, url, cls="", icon="arrow")      # text-editor, button
def ilist(items, ...)  def image(name, ...)                          # icon-list, image
def sec(children, cls, **kw)                                         # container "hey-sec" boxed
```
Container: `content_width: boxed|full`, `flex_direction`, `boxed_width`, `css_classes`. Widgets usados: `icon-box` e `image-box` (`title_text`, `description_text`, `title_size`; padrão para título + subtítulo), `heading` (`title`, `header_size`; só título sozinho), `text-editor` (`editor`; só texto longo), `button` (`text`, `link`, `selected_icon`, `icon_align`), `icon-list`, `image`, `html` (componentes custom, JS, JSON-LD).

## Estrutura da saída
```python
json.dump({"data": landing, "page_settings": {"background_background": "classic",
           "background_color": "#FBF8F2"}}, open("out/landing.json","w"), ensure_ascii=False)
```
- **CSS personalizado no elemento**: `settings.custom_css` do widget ou do contêiner, com `selector` (inclui o `@media` e o `prefers-reduced-motion` dele). Regra comum aos filhos de uma seção vai no contêiner da seção. `page_settings.custom_css` fica vazio; cor, fonte e botão do site vão na Kit.
- **Componentes especiais** como widget `html` (HTML + SVG inline + `<script>` leve). Tracking e schema (`application/ld+json`) também.
- Seletor de especificidade: o tema do site pode sobrescrever (ex.: `button:hover` quadrado); use `body.elementor-page` como prefixo e `!important` só onde o tema insistir (ex.: `border-radius:999px!important` nos estados do botão).

## Aplicar no servidor
1. `scp out/*.json host:~/`
2. Script PHP via `wp eval-file ~/apply.php` que grava `_elementor_data` (JSON) e `_elementor_page_settings` no post, e marca `_elementor_edit_mode = builder`.
3. `wp elementor flush-css` (e limpar caches do site/LiteSpeed/Cloudflare, se houver).
4. **Cuidado**: scripts de aplicação antigos podem reaplicar `noindex` (Yoast). Use o script específico para a página (ex.: `~/apply522.php`).
5. **Não fabricar cookie de admin** para testar: use o preview por WP-CLI (`~/hey_render.php`) + Chrome headless.

## Preview sem login
Renderizar o HTML pelo WP-CLI e fotografar com Chrome headless (`--disable-web-security --virtual-time-budget`). Para animações de entrada, rolar a página devagar antes de capturar.

## Modelo/template importável (alternativa)
O Elementor importa `.json` de template (`{"version":"0.4","title":..., "type":"container|page|section","content":[...]}`) em Templates > Importar. Útil para componentes da biblioteca (`components/*/…-elementor.json`): o usuário ou o `wordpress-elementor` importa e insere onde quiser.

## Checklist por seção
- [ ] Container externo `full` + interno `boxed` (largura de container do projeto).
- [ ] Padding da escala (não números soltos); mobile revisado.
- [ ] Título + subtítulo (com ou sem ícone/imagem) em um widget só; nenhum contêiner com um filho só, Espaçador ou contêiner vazio.
- [ ] CSS personalizado no próprio widget ou contêiner; CSS da página vazio.
- [ ] Imagens com `alt`, dimensões e WebP; hero com `fetchpriority` quando for a imagem LCP.
- [ ] Efeito classificado (`effect-classification.md`) e dentro do orçamento (`../performance/animation-budget.md`).
- [ ] Testado em 1440 / 1024 / 768 / 390.

## Fatos do ambiente (conferir antes de agir; datados)
- Fontes próprias (Coconat) estão em `wp-content/uploads/hey-fonts/`: conferir licença antes de usar em projeto de terceiros.

## Gotchas medidos (Teste 6, 25/11/2026, Elementor 4.4.1 + PRO Elements 3.29 + Hello Elementor)
- **Fonte do kit vence o `body`**: o kit global define a fonte dos widgets. Declare `font-family` em `.elementor-heading-title`, `.elementor-button`, `.elementor-widget-text-editor` com prefixo `body.elementor-page`.
- **Containers internos nascem com 10 px de padding** (`--padding-*`). Zere em `.e-con-inner .e-con` e devolva o padding só onde quiser (com seletor mais específico).
- **Botão**: use `display:inline-flex; align-items:center; justify-content:center` ou o texto cola no topo quando a altura é fixa. O tema pode quadrar o `:hover` (manter `border-radius:999px!important`).
- **Especificidade de título**: `body.elementor-page h2.elementor-heading-title` (regra global) vence `.minha-secao h2…`. Em seção escura, prefixe com `body.elementor-page` também, senão o título sai escuro sobre escuro.
- **Import de template**: `wp elementor library import arquivo.json --user=<admin>` funciona com o JSON de `components/*/*-elementor.json` (testado com o título blur, ID 765). Pela interface (Templates > Importar) ainda não testado.
- **Página de teste privada**: `post_status=private`, `_wp_page_template=elementor_canvas`, noindex no Yoast; renderizar via WP-CLI (`render56.php`, usa `$_SERVER['REQUEST_URI']` + `wp_set_current_user(1)`) e abrir o HTML por `http.server` local (Playwright bloqueia `file:`). Erros de CORS de fonte nesse modo são artefato.
- **Scroll-linked em captura de página inteira**: o título blur aparece borrado (esperado). Rolar devagar antes de fotografar.

## Gotchas medidos (protótipo anel + faixas, 26/11/2026)
- **Kit vence widget HTML também**: `h2`, `p` e `a` dentro de um widget HTML pegam a fonte (Poppins) e a cor de link do kit. Declare `font-family` e cor com `body .minha-classe h2, …` (e `a.botao:hover`).
- **`position:sticky` funciona** dentro de container Elementor + widget HTML (palco em `top:0` confirmado), desde que nenhum ancestral tenha `overflow` ≠ visible. Use `overflow-x:clip` na seção quando o conteúdo sangrar nas laterais.
- **CSS `animation-timeline:view()` + `overflow:hidden` = progresso travado** (ver `techniques/scroll-effects/css-view-timeline-faixas.md`); use `overflow:clip`.
- **Aplicar/renderizar página de teste**: `apply_proto.php`/`render_proto.php` em `tests/proto-human/` (mesmo padrão do Teste 6; pasta `~/protohuman` no servidor). Chrome sem login no WordPress vê 404 numa página privada: validar pelo render WP-CLI.
