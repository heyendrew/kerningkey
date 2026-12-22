---
name: vetor
description: Porta única para criar vetor. Carregue SEMPRE antes de criar ou refazer ícone, logo, símbolo, marca, ilustração vetorial, letreiro, fonte ou qualquer SVG, inclusive "cria um ícone", "faz um logo", "desenha em vetor", "vetoriza essa imagem", "faz uma fonte", "esse SVG está ruim". Evita o desenho à mão em coordenadas (sai simplório), escolhe o caminho certo (gerador com saída vetorial, biblioteca de ícones, traçado, FontForge/fontTools, Illustrator) e confere o resultado medido antes de entregar.
---

# Vetor

**Regra de origem:** não escreva um desenho figurativo à mão em SVG. Coordenada digitada "no escuro" sai pesada e sem gesto. À mão só o que é geometria de verdade (grade, seta, moldura, padrão, gráfico) ou ajuste pequeno num vetor que já existe.

## Instalação (uma vez, opcional)
Peça permissão antes de instalar. Tudo fica em `~/.kerningkey/vetor/`, que uma atualização do plugin não apaga.

```bash
python3 -m venv ~/.kerningkey/vetor/venv
~/.kerningkey/vetor/venv/bin/pip install "vtracer>=1.0" fonttools pillow
npm install --prefix ~/.kerningkey/vetor svgo
brew install resvg          # fora do macOS: cargo install resvg
brew install fontforge      # só para o trecho de fonte, mais abaixo
```

No Windows o Python fica em `venv\Scripts\python.exe`. Testado no macOS.

```bash
PY=~/.kerningkey/vetor/venv/bin/python
V="${CLAUDE_PLUGIN_ROOT}/skills/vetor/scripts/vetor.py"
$PY "$V" tracar  imagem.png saida.svg [--cor]        # imagem -> vetor (vtracer)
$PY "$V" limpar  original.svg limpo.svg              # svgo + tira fundo branco; o original fica
$PY "$V" conferir limpo.svg folha.png                # medidas + 280/64/32/16 px + invertido
$PY "$V" comparar folha.png "A=a.svg" "B=b.svg"      # lado a lado
```

Se o caminho de `V` aparecer sem resolver, o script está em `scripts/vetor.py`, na pasta desta skill.

## Escolha o caminho

| Pedido | Caminho |
|---|---|
| Ícone de interface (menu, busca, telefone…) | Biblioteca, **um conjunto só** por peça: o que o projeto já usa; senão um conjunto aberto (Lucide, Phosphor, Tabler; o [Iconify](https://iconify.design) reúne vários). Não gere o que já existe bem desenhado |
| Ícone autoral, símbolo, ideia de logo, ilustração | Gerador de imagem com **saída vetorial** (abaixo) |
| Só existe imagem (PNG/JPG, print, desenho escaneado) | `tracar`, depois `limpar` |
| Fonte ou letreiro | fontTools para as letras; FontForge para transformar SVGs em glifos. A skill [type-design](https://github.com/PetriLahdelma/type-design-skill) (terceiros, MIT) ajuda no desenho das letras |
| Refinar curvas, unir formas, entregar .ai | Illustrator, se houver: à mão ou por um conector como o [illustrator-mcp-server](https://github.com/ie3jp/illustrator-mcp-server) (terceiros, MIT; leia o código antes de instalar) |

## Gerar em vetor
O gerador é o das preferências da pessoa (`LIB/implementation-guides/imagens.md`, com `LIB = ${CLAUDE_PLUGIN_ROOT}/library`). Antes de gastar créditos, diga o custo e pergunte.
- Prefira saída **SVG nativa** (ex.: Magnific no modo SVG, Recraft, QuiverAI). **Confira a licença do plano**: em 19/12/2026 os planos grátis do Recraft e do QuiverAI não permitiam uso comercial.
- Sem saída vetorial: gere a imagem em preto sobre branco e use `tracar`. Fica bem mais pesado (em um teste, 143 segmentos contra 15 do SVG nativo).
- Prompt de símbolo: `Flat vector logo mark of <assunto>, <vista>, solid black shapes on pure white, few bold geometric curves, clear negative space, readable at very small size, centered, no text, no gradients, no shading`. Ilustração: troque "logo mark" por "spot illustration" e diga as cores em hex.
- Para escolher direção, gere 3 a 4 ideias diferentes, não 4 cópias do mesmo prompt.
- Guarde o arquivo como veio. O `limpar` apaga metadados, inclusive o selo de origem C2PA ("feito por IA"), quando houver.

Sem gerador nenhum, diga isso e entregue o prompt pronto. Não compense desenhando à mão.

## Fonte: de SVG para glifo
```python
# fontforge -lang=py -script glifo.py
import fontforge
f = fontforge.font(); f.familyname = "Nome"; f.fontname = "Nome"; f.encoding = "UnicodeFull"
g = f.createChar(ord("A")); g.importOutlines("letra.svg"); g.correctDirection(); g.width = 600
f.generate("nome.otf")
```
Serve para fonte de ícones, monograma e letreiro. Família tipográfica completa é trabalho de type designer: diga isso antes de prometer.

## Conferência antes de entregar (obrigatória)
Rode `conferir` e **abra a folha**. Sem as ferramentas, renderize o SVG em 280 e 16 px do jeito que der e olhe.
- [ ] Lê em 16 px? Detalhe fino (bico, cauda, fio) some: faça uma **versão reduzida** para favicon e ícone pequeno, com massa cheia e menos partes.
- [ ] Funciona em uma cor e invertido.
- [ ] `viewBox` presente; sem `<text>` nem `<image>`; sem fundo branco sobrando.
- [ ] Poucos segmentos (símbolo bom costuma ter dezenas, não centenas).
- [ ] Ícones do mesmo conjunto: mesma grade, traço e peso óptico.
- [ ] Ao cliente: mostre 2 a 3 direções e diga a origem de cada uma.

## Licença
- Logo de cliente nunca sai de biblioteca de ícones: não é exclusivo e os termos podem proibir.
- A licença muda por conjunto de ícones: confira a do conjunto usado.
- Símbolo gerado por IA: confira os termos do gerador e faça busca de semelhança antes de registrar como marca.
