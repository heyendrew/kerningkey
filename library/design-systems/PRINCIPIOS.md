# Princípios de design (valem para TODOS os projetos)

Este arquivo é a parte **permanente** do KerningKey: o que vale em qualquer projeto, de qualquer cliente ou dele mesmo. **Não contém identidade** (cor, fonte, logo, tom de voz). A identidade vem de cada projeto, definida em cada conversa: ver `IDENTIDADES.md`.

Regra de ouro: **princípios são fixos; identidade é variável.** O KerningKey aplica estes princípios sobre a identidade do projeto que está sendo feito. Nunca o contrário (nunca vestir um projeto com a identidade de outro).

Origem: lições de aprovação e reprovação em projetos reais, taste-skill, unslop e o fluxo de revisão crítica.

## 1. Processo (a ordem importa)
1. **Identidade primeiro.** Antes de qualquer pixel, saber de qual projeto se trata e qual é a identidade dele (`IDENTIDADES.md`). Sem identidade definida, definir uma como parte da direção de arte; nunca presumir a de outro projeto.
2. **Direção escrita em 5 linhas** (Produto, Caráter com palavras concretas, Mundo, Momentos, Assinatura). Proibido descrever caráter como "clean, moderno, elegante, minimalista, premium".
3. **Assets próprios.** Inventariar o que existe (fotos, 3D, logos) e gerar o que falta (ver `../implementation-guides/imagens.md`). Nada de peça sem imagem própria quando a referência tem.
4. **Com referência, comparar lado a lado** a referência e a entrega, listar defeitos e corrigir antes de apresentar. Fidelidade ao modelo vale mais que "bonito"; adaptar só depois de chegar perto.
5. **Revisão crítica** com defeitos listados, em 1440 e 390, todas as telas ou slides.
6. **Copy dada = copy usada.** Se o usuário colou o texto, a peça usa exatamente esse texto. Nomes, descritores e promessas são do dono da marca: propor, não impor.
7. **Publicar e verificar** quando o trabalho for de publicar: conferir no ar; não devolver o deploy ao usuário. Exceção: árvore git suja ou produção sensível, confirmar antes.
8. **Sem economia de tokens** em trabalho de design, salvo pedido explícito (ver a skill `kern`).

## 2. Layout e ritmo (camada universal do unslop)
- Grade de 4 px: espaçamentos, alturas e gaps são múltiplos de 4. Valores soltos (13, 37) são defeito.
- Coisas iguais, tamanhos iguais (linhas de lista, cartões da mesma fileira).
- Espaço mostra agrupamento: menor dentro do grupo, maior entre grupos; rótulo de seção mais perto dos seus itens do que da seção de cima.
- Alinhamento: ícones numa coluna, rótulos começando na mesma linha, números alinhados e tabulares, nada empurrado por `translate` ou margem solta.
- Padding por densidade (painéis 16, cartões 20 a 24, borda de página 24 a 32).
- Raio aninhado: interno = externo menos o padding entre eles.
- Hierarquia de tamanhos: um bloco principal, variar larguras; cartões iguais lado a lado com o mesmo tipo de conteúdo leem como template.
- Hero: texto centralizado verticalmente contra o visual, uma ação principal e no máximo uma secundária; preferir split assimétrico a tudo centralizado quando o brief não pede o contrário.
- Alvos de toque de pelo menos 44 px; contraste mínimo AA (4,5:1 texto normal, 3:1 grande).

## 2b. Quebra de linha: nunca palavra órfã
- **Nenhuma linha com uma palavra sozinha** (palavra órfã ou viúva): nem a última, nem a primeira, nem no meio. Vale para parágrafo, subtítulo, legenda, item de lista, botão e título de até 2 linhas, em peça, site (conferir em 1440 e 390) e impresso.
- **Exceção:** título composto de propósito em **3 linhas ou mais** pode ter linha de uma palavra.
- Como resolver, nesta ordem: ajustar a largura do bloco ou o ponto de quebra; prender as duas palavras com espaço inseparável (`&nbsp;`); na web, `text-wrap: pretty` (parágrafo) ou `balance` (título de 2 linhas). **Não** reescrever copy fornecida nem encolher a fonte abaixo do mínimo.
- Conferir: `tools/medir_slides.py` (peças em HTML) e `prompts/probes/probe-orfas.js` (sites); em Canva, PowerPoint e impresso, no olho, página a página.

## 2c. Título em losango (opção, não obrigação)
Título **centralizado** com várias quebras: começa estreito, alarga no meio e termina estreito (uma frase curta ou uma palavra). Exemplo de ritmo: linha curta, linha longa, linha curta; com 5 linhas, a do meio é a mais larga.
- Considerar quando o título for centralizado e comportar 3 linhas ou mais. A identidade e as preferências do cliente mandam.
- Fazer com quebras manuais (`<br>`) escolhidas pelo sentido da frase (não separar artigo ou preposição da palavra seguinte); não usar `text-wrap: balance` aqui, ele desfaz o desenho. Conferir a silhueta no render.

## 3. Acabamento
- **Um conjunto de ícones**, um tamanho, um traço; sem emoji como ícone; sem enfeite tipográfico gratuito (travessão decorativo, pontos soltos).
- **Um sistema de raio** por página (regra documentada, aplicada em tudo).
- **Um acento** por página; cor de acento nunca muda de seção para seção.
- Botões e setas circulares: SVG centralizado e `border-radius` em todos os estados (temas costumam quadrar `:hover`).
- Texto de botão numa linha só; contraste de botão verificado.
- Mockups: moldura real do dispositivo ou navegador, na proporção exata da tela; nunca print cortado.
- Imagem gerada nunca leva texto; texto é composto em HTML ou no editor.
- Sem texto em gradiente, sem brilho ou sombra colorida decorativos, sem manchas radiais de cor atrás de conteúdo, sem borda neon.
- Números com `tabular-nums` e um formato só por tela.

## 4. Movimento
- No máximo **um** momento de movimento de destaque por página, nunca decorativo.
- Carrosséis e faixas: movimento contínuo e lento, em loop, pausa no hover ou arrasto.
- Sempre respeitar `prefers-reduced-motion`; hover e foco visíveis; sem `transition: all`, sem animar largura, altura, top ou left.
- Efeito classificado e dentro do orçamento (`../performance/animation-budget.md`).

## 5. Copy e conteúdo
- Sem exclamação, sem saudação como título, sem palavras de hype, sem afirmação não verificável (só com confirmação do dono).
- Comparar sempre com algo ("+12% vs mês passado").
- Dados de exemplo plausíveis, nunca `[X]`.
- Mensagem parte do desejo do público; o mecanismo vem depois.
- Setores regulados (saúde, jurídico, financeiro): seguir a norma do setor antes da estética (ex.: publicidade médica).

## 6. Sempre perguntar antes de assumir
- **Serifa, paleta e tom** só se a identidade do projeto disser ou o dono pedir. Cada projeto tem as suas preferências (um pode odiar serifa, outro exigir).
- Em dúvida entre identidades (projeto novo, cliente novo, projeto pessoal), perguntar qual vale; não presumir.

## 7. O que NÃO é princípio (fica na identidade de cada projeto)
Paleta, tipografia, logo, forma dos cartões, estilo de eyebrow, pílula ou retângulo, caixa alta ou não, tom de voz, estilo de foto, referências estéticas. Tudo isso é decidido em cada projeto (`IDENTIDADES.md`).

## 8. Lições de campo
- **Estado inativo por cor, nunca por opacidade** (opacidade derruba o contraste de todo o bloco e quebra sem JS).
- **Contraste sobre imagem se mede no fundo sem o texto**: esconder o texto (`color:transparent`), capturar e medir os pixels sob cada linha. Meta: texto normal 4,5:1 e texto grande 3:1 no pior pixel, não na mediana.
- **Hero limitado pela viewport**: a arte tem `aspect-ratio` próprio e é recortada dentro da cena; marcas ou selos sobre a arte usam % da arte, nunca da cena.
- **Hierarquia entre títulos**: h1 sempre acima de qualquer h2 e h3 em todas as larguras.
- **Celular**: sem menu, uma barra fixa de CTA que aparece depois do hero e some no fechamento (IntersectionObserver, nunca `scroll`).
- **Alvos de toque** de 44 px também em rodapé e menu; fundos de imagem com recorte leve por breakpoint.
- **Independência**: toda entrega passa por auditoria de agente separado antes de ser dada como pronta.

