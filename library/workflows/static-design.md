# Workflow: design estático (peças, criativos, posts, materiais)

1. **Briefing**: objetivo da peça, canal e formato (px e proporção: feed 4:5 = 1080×1350, story/reel 9:16 = 1080×1920, quadrado 1080×1080, capa/banner conforme plataforma), público, mensagem única, copy (exata, se fornecida), marca (logo, fontes, cores).
2. **Direção**: conceito visual em uma frase, hierarquia (o que se lê em 1 s / 3 s / 10 s), grid da peça, 2 fontes no máximo, paleta com proporção (ex.: 60/30/10).
3. **Composição**: um ponto focal; zona de segurança das plataformas (topo/rodapé de story, cantos do feed); contraste testado; respiro mínimo nas bordas (≥ 5% do lado).
4. **Produção**: HTML/CSS renderizado em PNG (controle total de tipografia), ou as skills `canvas-design` / `brandkit`; imagem por IA conforme `implementation-guides/imagens.md`.
5. **Consistência em série**: grid, tipografia e posição de elementos fixos iguais entre peças; variação só no conteúdo.
6. **Revisão** (`critical-review.md`), exportar em PNG/JPG na resolução nativa (2× quando for peça de impressão digital).
7. **Atenção técnica**: sombras (`box-shadow`) viram quadro cinza em PDF do Chrome: assar em PNG; fontes sem licença de redistribuição não vão embutidas em arquivos entregues.

8. **Ferramentas e skills (26/11/2026)**: `tools/render_slides.py` (HTML → PNG por slide, exato) e `tools/render_pdf.py` (HTML → PDF em mm com sangria). Skills `kerningkey:social` e `kerningkey:material`.
