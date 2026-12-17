---
name: elementor
description: Porta única para qualquer trabalho em WordPress + Elementor. Carregue SEMPRE antes de criar, converter, editar ou revisar página, seção, card, template ou popup no Elementor, inclusive "sobe esse HTML pro Elementor", "faça a landing no WordPress", "ajusta essa página do Elementor", "otimiza o DOM", "tem widget demais". Traz as regras fixas (menos elementos, caixa de ícone e caixa de imagem no lugar de 3 widgets, CSS personalizado no próprio widget ou contêiner) e aponta para o guia certo de cada caso.
---

# Elementor

Regras de montagem no Elementor e o mapa dos guias do KerningKey para cada caso. `LIB = ${CLAUDE_PLUGIN_ROOT}/library`.

São o padrão do KerningKey. Se a pessoa ou o projeto pedir outro jeito de montar, vale o pedido; se outro guia disser diferente, valem estas.

## Regra 1: o menor número de elementos que resolve

Antes de colocar um widget, veja o **bloco inteiro**. O que seriam 2 ou 3 widgets quase sempre é um:

| O bloco tem | Use | Nunca |
|---|---|---|
| Imagem + título + subtítulo | **Caixa de imagem** (`image-box`) | Imagem + Título + Editor de texto |
| Ícone + título + subtítulo | **Caixa de ícone** (`icon-box`) | Ícone + Título + Editor de texto |
| Título + subtítulo | **Caixa de ícone sem o ícone** | Título + Editor de texto |
| Vários itens curtos com ícone, check ou número | **Lista de ícones** (`icon-list`), um widget com repetidor | Uma caixa de ícone ou um par de widgets por item |
| Imagem ou ícone + título + texto + botão, tudo num card | **Chamada para ação** (`call-to-action`, Pro) se o desenho couber nela; senão caixa de imagem/ícone + Botão | 4 widgets soltos |
| Número que conta + legenda | **Contador** (`counter`) | Título + Título |
| Perguntas e respostas | **Acordeão** | Pares de Título + Editor de texto |

A tag do título continua sendo escolhida pela hierarquia da página (`title_size`: `h1`, `h2`, `h3`…). Trocar de widget não pode mudar o H1 nem pular nível de heading.

**Quando separar é o certo:** texto longo, com vários parágrafos, listas ou links no meio (Editor de texto); título sozinho, sem subtítulo (Título); elementos que o desenho põe em colunas diferentes ou anima separadamente. Separar precisa de um motivo desse tipo.

## Regra 2: contêiner só quando faz algum trabalho

É aqui que está a maior parte do DOM sobrando.

- Contêiner existe para **dispor mais de um filho** (linha, grade, gap), para **delimitar uma seção** ou para carregar algo que o widget não carrega. Contêiner com um filho só: apague e leve o estilo para o filho.
- Card feito com caixa de imagem ou caixa de ícone **não precisa de contêiner próprio**: fundo, borda, raio, sombra e padding vão na aba Avançado / CSS personalizado do widget.
- Espaço entre coisas é `gap` do contêiner pai ou padding/margem. **Nunca** widget Espaçador, nem contêiner vazio.
- Linha divisória é `border` de quem já existe, não widget Divisor.
- Fundo, overlay e imagem decorativa são **background do contêiner**, não widget de imagem posicionado.
- Grade de cards: **um** contêiner em Grade com os cards direto dentro. Sem contêiner por linha nem por coluna.
- Não duplique o bloco para desktop e mobile com "ocultar em": ajuste o mesmo bloco por breakpoint. Elemento oculto continua no DOM.
- Aninhamento: seção → grade ou linha → widget. Passou de 3 níveis de contêiner, justifique ou achate.

Medido em um WordPress com Elementor 4.4.2 e PRO Elements, 6 cards de imagem + título + subtítulo:

| | Widgets | Contêineres | Nós no DOM |
|---|---|---|---|
| Contêiner + 3 widgets por card | 18 | 7 | 68 |
| 1 caixa de imagem por card, direto na grade | 6 | 1 | 50 |

Nuance: trocar 3 widgets por 1 sozinho tira pouco (cerca de 1 nó por bloco, e título + subtítulo numa caixa de ícone fica até com 1 nó a mais). O ganho grande vem de **o contêiner que segurava os 3 deixar de existir**. Faça as duas coisas: junte os widgets **e** apague o contêiner.

## Regra 3: CSS personalizado mora no próprio elemento

Todo CSS personalizado vai em **Avançado → CSS personalizado do widget ou do contêiner a que ele pertence**, com a palavra `selector`. **O CSS personalizado da página fica vazio.**

```css
selector { border-radius: 20px; transition: transform .3s ease; }
selector:hover { transform: translateY(-4px); }
selector .elementor-icon-box-title { text-wrap: balance; }
@media (max-width: 767px) { selector { padding: 24px; } }
@media (prefers-reduced-motion: reduce) { selector { transition: none; } }
```

- No JSON (`_elementor_data`) é a chave `custom_css` dentro de `settings` **daquele elemento**: `{"elType":"widget", "widgetType":"icon-box", "settings":{"custom_css":"selector{...}"}}`. O campo existe em todos os widgets e no contêiner (Elementor Pro ou PRO Elements).
- O `@media`, o hover, o `@keyframes` e o `prefers-reduced-motion` de um elemento vão junto com ele, no mesmo campo.
- Regra que vale para todos os filhos de uma seção (ex.: os 6 cards) vai uma vez, no CSS do **contêiner da seção**: `selector .elementor-widget-image-box { … }`. Não repita em cada card.
- Antes de escrever CSS, veja se a aba Estilo ou a Kit já resolve. Cor, fonte e estilo de botão do site são da **Kit** (Configurações do site).
- Especificidade contra a Kit: `body.elementor-page selector .elementor-heading-title { … }`.
- Sem classes globais inventadas nem snippet de CSS solto para estilizar um elemento específico. Quem abrir o widget no editor tem que achar o CSS dele ali.

## Para onde ir, conforme o pedido

| Pedido | Leia ou chame |
|---|---|
| Construir página nova (com SSH + WP-CLI) | `LIB/implementation-guides/elementor/build-pipeline.md` |
| Converter HTML pronto em Elementor | regras 1 a 3 acima: cada bloco vai para o widget nativo, cor e fonte para a Kit, widget HTML só para o que não tem equivalente |
| Editar página que já existe | backup do `_elementor_data` antes, e as regras acima para o que for criado ou mexido |
| Saber se um efeito ou animação cabe | `LIB/implementation-guides/elementor/effect-classification.md` |
| GSAP, ScrollTrigger, Lenis | `LIB/implementation-guides/elementor/gsap-in-elementor.md` |
| Página lenta, PageSpeed | regras 1 e 2 acima + `cloudflare:web-perf` se estiver disponível |

O visual (direção, identidade, revisão crítica) continua com o diretor `kerningkey:kern`; esta skill cuida de **como montar**.

## Antes de entregar

1. Algum par ou trio de widgets que era uma caixa de ícone, caixa de imagem ou lista de ícones?
2. Algum contêiner com um filho só, vazio, ou só para dar espaço?
3. Algum Espaçador ou Divisor?
4. O CSS personalizado da página está vazio e cada CSS está no elemento dele?
5. Um H1 só, headings sem pular nível?
6. Conferido em 1440, 1024, 768 e 390.

Em página que já está no ar, estas regras valem para o que você criar ou já for mexer. Reestruturar o resto da página só se o pedido for esse, com backup antes.
