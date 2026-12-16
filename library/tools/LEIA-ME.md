# Ferramentas da biblioteca

| Arquivo | Para quê | Estado |
|---|---|---|
| `mirror_page.py` | cópia interna fechada de uma referência (`~/.kerningkey/references/snapshots/<slug>/`) | testada |
| `render_slides.py` | HTML com `<section class="s">` → um PNG por slide, tamanho exato | testada: 3 slides 1080×1350 idênticos entre execuções |
| `render_pdf.py` | HTML → PDF em mm com sangria; confere a MediaBox | testada: A5 + 3 mm = 154×216 mm, 1 página |
| `exemplos/slides-base.html`, `exemplos/flyer-a5-base.html` | pontos de partida | renderizados e conferidos |

Requisitos: Chrome em `/Applications/Google Chrome.app` (ou `CHROME_PATH`), Python 3 e Pillow (obrigatório para o `medir_slides.py`; no render, serve para conferir dimensões). Para instalar: `pip install pillow`. Limites: PDF em RGB (sem CMYK/ICC) e sem marcas de corte; fontes do Google precisam de rede.

## medir_slides.py
`python3 -I tools/medir_slides.py <html> --width 1080 --height 1350`: contraste no pior pixel do fundo, margens, fonte mínima, sobreposição, corte e fonte ausente. Usado pelo aprovador de carrosséis. Testado com um arquivo de erros propositais e com `exemplos/slides-base.html`.
