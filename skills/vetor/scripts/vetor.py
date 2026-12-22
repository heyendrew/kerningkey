#!/usr/bin/env python3
"""Kit de vetor: traçar, limpar, conferir e comparar SVGs.

Rodar com o Python que tem vtracer, fontTools e Pillow (instalação no SKILL.md).
Precisa também do svgo (comando limpar) e do resvg (conferir e comparar).
  vetor.py tracar  imagem.png saida.svg [--cor]
  vetor.py limpar  entrada.svg saida.svg [--manter-fundo]
  vetor.py conferir arquivo.svg [folha.png]
  vetor.py comparar folha.png "rótulo=a.svg" "rótulo=b.svg" ...
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

from PIL import Image, ImageDraw, ImageFont

KIT = os.path.expanduser("~/.kerningkey/vetor")
NS = "http://www.w3.org/2000/svg"


def _programa(nome):
    """Procura em ~/.kerningkey/vetor e depois no PATH."""
    local = os.path.join(KIT, "node_modules", ".bin")
    achado = shutil.which(nome, path=local) or shutil.which(nome)
    if not achado:
        sys.exit(f"{nome} não encontrado: veja a instalação no SKILL.md da skill vetor")
    return achado


def tracar(entrada, saida, cor=False):
    import vtracer

    config = vtracer.Config.poster() if cor else vtracer.Config.bw()
    config.filter_speckle = 8
    config.convert_file(entrada, saida)
    # o vtracer não grava viewBox, e sem ele o SVG não escala
    svg = open(saida, encoding="utf-8").read()
    if "viewBox" not in svg:
        w, h = Image.open(entrada).size
        svg = svg.replace("<svg ", f'<svg viewBox="0 0 {w} {h}" ', 1)
        open(saida, "w", encoding="utf-8").write(svg)
    print("traçado:", saida)


def _fundo_branco(el, caixa):
    """Retângulo ou caminho branco cobrindo a tela inteira."""
    fill = (el.get("fill") or "").lower()
    if fill not in ("#fff", "#ffffff", "white"):
        return False
    largura, altura = caixa
    if el.tag.endswith("rect"):
        w, h = el.get("width", ""), el.get("height", "")
        return w in ("100%", str(largura)) and h in ("100%", str(altura))
    d = re.sub(r"\s+", "", el.get("d", "")).lower()
    return d in (f"m00h{largura}v{altura}h0z", f"m0,0h{largura}v{altura}h0z")


def limpar(entrada, saida, manter_fundo=False):
    """svgo + remoção do fundo branco. O original não é alterado."""
    if os.path.abspath(entrada) == os.path.abspath(saida):
        sys.exit("saída igual à entrada: o original precisa ficar guardado")
    subprocess.run([_programa("svgo"), "--multipass", "-p", "2", entrada, "-o", saida], check=True)
    if manter_fundo:
        return
    ET.register_namespace("", NS)
    arvore = ET.parse(saida)
    raiz = arvore.getroot()
    vb = [float(v) for v in (raiz.get("viewBox") or "0 0 0 0").split()]
    caixa = (int(vb[2]), int(vb[3]))
    for filho in list(raiz):
        if _fundo_branco(filho, caixa):
            raiz.remove(filho)
            print("fundo branco removido")
    arvore.write(saida)


def _render(svg, lado, fundo):
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
        caminho = tmp.name
    subprocess.run([_programa("resvg"), "-w", str(lado), "-h", str(lado), svg, caminho], check=True)
    peca = Image.open(caminho).convert("RGBA")
    tela = Image.new("RGBA", (lado, lado), fundo)
    tela.alpha_composite(peca, ((lado - peca.width) // 2, (lado - peca.height) // 2))
    os.remove(caminho)
    return tela


def _segmentos(d):
    """Conta retas e curvas de verdade (comandos repetidos vêm implícitos no SVG)."""
    from fontTools.pens.recordingPen import RecordingPen
    from fontTools.svgLib.path import parse_path

    pen = RecordingPen()
    parse_path(d, pen)
    return sum(1 for op, _ in pen.value if op in ("lineTo", "curveTo", "qCurveTo"))


def medidas(svg):
    texto = open(svg, encoding="utf-8").read()
    ds = re.findall(r'\sd="([^"]+)"', texto)
    return {
        "bytes": len(texto.encode()),
        "formas": len(re.findall(r"<(path|circle|rect|ellipse|polygon|line)\b", texto)),
        "segmentos": sum(_segmentos(d) for d in ds),
        "cores": sorted(set(c.lower() for c in re.findall(r"#[0-9a-fA-F]{3,6}\b", texto))),
        "texto_vivo": "<text" in texto,
        "raster": "<image" in texto,
        "viewBox": "viewBox" in texto,
    }


def _avisos(m):
    saida = []
    if not m["viewBox"]:
        saida.append("sem viewBox: não escala direito")
    if m["texto_vivo"]:
        saida.append("há <text>: converter em curvas")
    if m["raster"]:
        saida.append("há imagem embutida: não é vetor de verdade")
    if m["segmentos"] > 600:
        saida.append("muitos segmentos de caminho: simplificar antes de entregar como logo ou ícone")
    return saida


def _fonte(tamanho):
    """Uma fonte do sistema com acentos; sem nenhuma, a padrão do Pillow."""
    for caminho in (
        "/System/Library/Fonts/Helvetica.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ):
        if os.path.exists(caminho):
            return ImageFont.truetype(caminho, tamanho)
    return ImageFont.load_default(size=tamanho)


def comparar(folha, itens):
    """Uma linha por SVG: grande, 64, 32, 16 px e versão invertida."""
    fonte = _fonte(18)
    linha, largura = 340, 900
    tela = Image.new("RGB", (largura, linha * len(itens)), "#e9e9e9")
    draw = ImageDraw.Draw(tela)
    for i, (rotulo, svg) in enumerate(itens):
        y = i * linha
        m = medidas(svg)
        draw.text((24, y + 12), f"{rotulo}  ·  {m['formas']} formas, {m['bytes']} bytes", fill="#111", font=fonte)
        tela.paste(_render(svg, 280, "white").convert("RGB"), (24, y + 44))
        x = 336
        for lado in (64, 32, 16):
            tela.paste(_render(svg, lado, "white").convert("RGB"), (x, y + 44))
            draw.text((x, y + 44 + lado + 6), f"{lado}px", fill="#555", font=fonte)
            x += lado + 36
        # o 16 px ampliado mostra o que o olho perde
        mini = _render(svg, 16, "white").convert("RGB").resize((128, 128), Image.NEAREST)
        tela.paste(mini, (336, y + 180))
        draw.text((336, y + 312), "16px ampliado", fill="#555", font=fonte)
        escuro = _render(svg, 280, "white").convert("L").point(lambda p: 255 - p)
        tela.paste(escuro.convert("RGB"), (600, y + 44))
    tela.save(folha)
    print("folha:", folha)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cmd, args = sys.argv[1], sys.argv[2:]
    flags = {a for a in args if a.startswith("--")}
    args = [a for a in args if not a.startswith("--")]
    if cmd == "tracar":
        tracar(args[0], args[1], "--cor" in flags)
    elif cmd == "limpar":
        limpar(args[0], args[1], "--manter-fundo" in flags)
    elif cmd == "conferir":
        m = medidas(args[0])
        print(m)
        for aviso in _avisos(m):
            print("AVISO:", aviso)
        if len(args) > 1:
            comparar(args[1], [(os.path.basename(args[0]), args[0])])
    elif cmd == "comparar":
        comparar(args[0], [tuple(a.split("=", 1)) for a in args[1:]])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
