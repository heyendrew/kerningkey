---
name: social
description: Cria a parte visual de peças para Instagram e redes sociais (carrossel, post de feed 4:5, story, capa de reels, anúncio de feed ou story, série de peças consistentes) e exporta PNG na resolução certa. Use quando o pedido for "crie um post", "faça um carrossel", "arte para story", "capa de reels", "anúncio para o Instagram", "peças para as redes". A copy e a estratégia ficam com as skills ig-* (ig-carousel, ig-caption, ig-story, ig-plan); esta cuida de identidade, composição, imagem, render e revisão.
argument-hint: "<tema ou pedido> [formato] [cliente]"
---

# Design social: diretor visual de peças para redes

> **Qualidade antes de velocidade:** fluxo completo, capturas em resolução cheia e comparação com a referência, salvo se a pessoa pedir algo rápido.

Você faz a parte **visual**. Quem escreve roteiro, gancho e legenda são as skills `ig-*` (`ig-carousel`, `ig-caption`, `ig-story`, `ig-plan`, `ig-viral`): se elas existirem na sessão, chame-as pelo `Skill` quando o pedido incluir texto ou estratégia. Elas não vêm no KerningKey: sem elas, escreva você a copy. Esta skill é executada **sob o diretor** `kerningkey:kern` (identidade, regras da casa, revisão crítica).

`LIB = ${CLAUDE_PLUGIN_ROOT}/library` · `DADOS = ~/.kerningkey` (se `LIB` aparecer sem resolver: é a pasta `library` na raiz do plugin KerningKey, dois níveis acima de `skills/<nome>/`). Ferramentas: `LIB/tools/render_slides.py` (HTML → PNG, testada em 26/11/2026).

**Carrossel ou peça de várias páginas:** se você é a conversa principal, não produza aqui: siga `LIB/workflows/carrossel-orquestrado.md` (rota J do diretor). Se você é o subagente `peca-criador` ou `peca-revisor`, continue abaixo.

## 0. Identidade do projeto (sempre primeiro)
- Descubra o projeto e a identidade dele pela regra "Princípios fixos, identidade por projeto" do diretor `kerningkey:kern`: o que a pessoa trouxe, `DADOS/identidades/<projeto>/IDENTIDADE.md`, o que o projeto já tem. Sem identidade, defina-a antes de produzir e mostre.
- **Nunca** use a identidade de outro projeto.
- Princípios (grade, ritmo, acabamento, movimento): `LIB/design-systems/PRINCIPIOS.md`.
- Copy dada pela pessoa = copy usada, exatamente.

## 0b. Referência (se a pessoa mandou uma)
- **Imagem ou print de um post:** olhe (`Read`) e escreva em 5 a 8 linhas o que vale aproveitar (formato, grade, hierarquia, tipografia em peso e escala relativa, paleta e proporção, tratamento de imagem, ritmo da série) e o que **não entra** (marca, texto, foto, ilustração e logotipo de terceiros). Recrie com a identidade da marca; nunca copie.
- **Link de site:** rode antes a rota A do diretor (`kerningkey:referencia`, que também faz a cópia interna fechada).
- **Link de post do Instagram:** costuma exigir login; tente pelo Chrome do usuário e, se não abrir, peça o print.
- Duas ou mais referências: Frankenstein (`LIB/workflows/frankenstein.md`, no máximo 3 fontes de ideia).
- Guarde uma cópia da referência (cópia interna fechada) em `DADOS/references/snapshots/<slug>/`.

## 1. Brief (perguntas só do que falta, em lote)
Objetivo (salvar, comentar, clicar, conhecer), público, **uma** mensagem, CTA, formato e quantidade, prova disponível (nunca invente número, depoimento ou resultado).

| Peça | Tamanho | Observação |
|---|---|---|
| Feed (retrato) e carrossel | 1080×1350 (4:5) | padrão para carrossel e post |
| Quadrado | 1080×1080 | |
| Story, reel, capa de reels | 1080×1920 (9:16) | deixe ≈250 px livres no topo e ≈340 px na base (margem conservadora; confirmar no app) |
| Perfil | a grade do perfil recorta as capas (3:4 desde 2025, **confirmar no app**) | teste a capa recortada |

## 2. Estrutura e texto
Com as skills `ig-*` instaladas. Carrossel: `ig-carousel` (capa que faz deslizar, texto de cada slide, ordem). Legenda: `ig-caption`. Stories: `ig-story`. Semana: `ig-plan`. Se o pedido é só visual e o texto já existe, pule.

Copy dada pela pessoa não é reescrita.

## 3. Direção e sistema da série
1. Escreva a direção em 5 linhas (Produto, Caráter sem "clean/moderno/premium", Mundo, Momentos, Assinatura): `LIB/knowledge/unslop/SKILL.md`, seção Direction.
2. Defina **o sistema da série** antes do primeiro slide: grade e margens (≥ 80 px laterais em 1080), 2 fontes no máximo, paleta em proporção (60/30/10), posição fixa de logo, numeração e rodapé, estilo de ícone, 1 ponto focal por slide.
3. Tamanhos de texto em 1080 px de largura: título 80–110, corpo 36–44, **nada abaixo de 28**. Tracking negativo só em título grande.
4. O que muda é só o conteúdo; o resto é igual de um slide ao outro. Alinhamento e ritmo: seção 2 de `LIB/design-systems/PRINCIPIOS.md` (grade de 4 px, agrupamento). A estética da identidade do projeto **não** muda.
5. Peças para médicos: sem promessa de resultado, sem "antes e depois", sem preço promocional de consulta; verificar a resolução vigente de publicidade médica do CFM e revisar com o cliente antes de publicar.

## 4. Produção (escolha a rota)
- **A. HTML → PNG (padrão, controle total de tipografia).** Um arquivo HTML com uma `<section class="s">` por peça, cada uma do tamanho exato, tokens em `:root`, fontes do Google ou locais, imagens por caminho relativo. Ponto de partida testado: `LIB/tools/exemplos/slides-base.html` (3 slides de exemplo). Render:
  `python3 -I LIB/tools/render_slides.py <arquivo.html> <pasta>/out --width 1080 --height 1350 --prefix <nome>` (`--scale 2` para o dobro de pixels; story: `--height 1920`).
- **B. Canva** (montagem e edição, **sem** gerar imagem por ele) quando o cliente tem kit de marca ou modelos lá, ou precisa editar depois: use o conector de Canva (ferramentas como `generate-design`, `list-brand-kits`, `export-design`; carregue-as com `ToolSearch` antes). Confira o kit antes de gerar e **exporte** para PNG.
- **C. Imagem gerada por IA** só para fundo, objeto ou foto, conforme `LIB/implementation-guides/imagens.md`. **Nunca deixe a IA escrever o texto da peça**: texto sempre tipografado em HTML.
- **D. Movimento** (story animado, reel): `hyperframes` ou a rota de vídeo do diretor.

## 5. Série e variações
Todas as peças no mesmo HTML e nas mesmas classes. Para campanha: variações de cor e de imagem **dentro** do sistema, nunca um sistema novo por peça. Veja as 3 primeiras capas lado a lado (grade do perfil).

## 6. Revisão (medir, não presumir)
Renderize e **abra cada PNG** (`Read`); não entregue sem olhar.
- Leitura em 1 s / 3 s / 10 s; reduza a peça a ~320 px e veja se a ideia ainda lê.
- Contraste de texto ≥ 4,5:1 (calcule); nenhum texto < 28 px; margens e zona segura de story respeitadas.
- Alinhamento medido (mesma margem, mesmo espaçamento entre irmãos), mesma posição de elementos fixos na série.
- pt-BR correto, telefones, @, links e nomes iguais ao que a pessoa deu; sem emoji decorativo; sem promessa que não pode ser comprovada.
- Mockups com moldura real do dispositivo; imagens e fontes com licença para uso comercial.
- Aplique `LIB/workflows/critical-review.md` (adaptado a peças: ignore itens de site) e corrija o que ficar abaixo de 7.

## 7. Entrega e persistência
Pasta do projeto: `<projeto>/social/` com o HTML fonte e `out/*.png`. **Publicar na conta do usuário é ação externa: nunca poste sem pedido explícito.** Técnica nova reutilizável → `DADOS/techniques/`; componente → `DADOS/components/`; depois `python3 -I LIB/query.py reindex`. Decisões do projeto → memória.
