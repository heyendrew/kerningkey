# Técnica: marcas de enquadramento (assinatura de molduras)

**Status:** implementada e testada em página e em posts.
**Classe:** CSS puro, sem JS. Uma identidade pode adotar ou ignorar; **não é padrão do plugin**.

## O que é
Quatro cantos em L, finos, na cor de acento, ao redor de uma imagem ou foto de cantos retos. Uma só peça de CSS (oito gradientes lineares num pseudo-elemento), reaproveitada em fotos, painéis, cartões de imagem e posts.

## Receita
```css
.mk{position:relative}
.mk::after{content:"";position:absolute;inset:-14px;pointer-events:none;--m:28px;--t:2px;
 background:
  linear-gradient(var(--mc,#2054F4),var(--mc,#2054F4)) left top/var(--m) var(--t) no-repeat,
  linear-gradient(var(--mc,#2054F4),var(--mc,#2054F4)) left top/var(--t) var(--m) no-repeat,
  /* idem right top, left bottom, right bottom */}
```
Variante hero: um `div` com `left/top/width/height` em porcentagem sobre uma imagem de proporção fixa, para "enquadrar" o objeto (ver `.finder`). Dentro de imagem com fundo claro em cima e escuro embaixo, **dividir as cores**: cantos de cima no acento, cantos de baixo em branco (azul sobre azul some).

## Armadilhas medidas
- A moldura precisa ter a **mesma proporção da imagem** (o container do hero usa `aspect-ratio` da imagem), senão as porcentagens saem do lugar; em telas muito largas a altura é limitada pela viewport e o recorte desloca poucos pontos (deixar folga de 4 a 5% em volta do objeto).
- `margin` lateral no `figure` + `width:100%` estoura a coluna no celular: usar `width:calc(100% - 2*margem)`.
- Em PNG para redes: cantos de 44 px e traço de 3 px em 1080 de largura.

## Quando não usar
Em identidade que já tem outra assinatura, em imagem de fundo cheio (a moldura some) e mais de uma vez por bloco.
