#!/usr/bin/env python3
"""HTML -> PDF no tamanho exato da peça (mm) com sangria, via Chrome headless (biblioteca Design Intelligence).

Uso:  python3 -I tools/render_pdf.py <arquivo.html> <saida.pdf> --size 148x210 [--bleed 3] [--budget 8000]

--size  largura x altura FINAL da peça em mm (A5 = 148x210, A4 = 210x297, cartão = 90x50, A3 = 297x420)
--bleed sangria em mm (padrão 0; gráficas pedem em geral 3). A página do PDF fica (largura+2*bleed) x (altura+2*bleed):
        o HTML deve pintar o fundo até a borda da página; o conteúdo importante fica a >= 5 mm da linha de corte.
O HTML precisa ter um único elemento raiz `.page` com o tamanho da página (ou usar body). Esta ferramenta injeta @page.
LIMITES (verdade): o PDF sai em RGB (sem conversão CMYK nem perfil ICC) e sem marcas de corte. `box-shadow` e filtros
viram quadro cinza em PDF do Chrome: assar em PNG antes. Fontes ficam embutidas no PDF: só use fontes com licença que permita."""
import argparse, os, re, shutil, subprocess, sys, tempfile

CHROMES = [os.environ.get("CHROME_PATH"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
           "/usr/bin/google-chrome", "/usr/bin/chromium"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html"); ap.add_argument("pdf")
    ap.add_argument("--size", required=True, help="LARGURAxALTURA em mm, ex.: 148x210")
    ap.add_argument("--bleed", type=float, default=0.0); ap.add_argument("--budget", type=int, default=8000)
    a = ap.parse_args()
    m = re.fullmatch(r"(\d+(?:\.\d+)?)x(\d+(?:\.\d+)?)", a.size)
    if not m:
        sys.exit("--size deve ser LARGURAxALTURA em mm, ex.: 148x210")
    w, h = float(m.group(1)) + 2 * a.bleed, float(m.group(2)) + 2 * a.bleed
    chrome = next((c for c in CHROMES if c and os.path.exists(c)), None)
    if not chrome:
        sys.exit("Chrome não encontrado (defina CHROME_PATH).")
    src = os.path.abspath(a.html); base = "file://" + os.path.dirname(src) + "/"
    texto = open(src, encoding="utf-8").read()
    inj = (f'<base href="{base}"><style>@page{{size:{w}mm {h}mm;margin:0}}html,body{{margin:0;padding:0}}'
           f'*{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}</style>')
    doc = re.sub(r"(<head[^>]*>)", r"\1" + inj, texto, count=1, flags=re.I) if re.search(r"<head", texto, re.I) else inj + texto
    perfil = tempfile.mkdtemp(prefix="render-pdf-")
    try:
        tmp = os.path.join(perfil, "p.html"); open(tmp, "w", encoding="utf-8").write(doc)
        out = os.path.abspath(a.pdf); os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={perfil}/u",
                        "--no-pdf-header-footer", f"--virtual-time-budget={a.budget}", f"--print-to-pdf={out}", "file://" + tmp],
                       capture_output=True, timeout=120)
        if not os.path.exists(out):
            sys.exit("falhou ao gerar o PDF")
    finally:
        shutil.rmtree(perfil, ignore_errors=True)
    pt = lambda mm: mm / 25.4 * 72
    caixas = re.findall(rb"/MediaBox\s*\[\s*0\s+0\s+([\d.]+)\s+([\d.]+)\s*\]", open(out, "rb").read())
    paginas = len(re.findall(rb"/Type\s*/Page[^s]", open(out, "rb").read()))
    info = f" | MediaBox lida: {float(caixas[0][0]):.1f}x{float(caixas[0][1]):.1f} pt (esperado {pt(w):.1f}x{pt(h):.1f})" if caixas else ""
    print(f"PDF: {out} | {paginas or '?'} página(s) | página {w:g}x{h:g} mm (peça {a.size} mm + sangria {a.bleed:g} mm){info}")


if __name__ == "__main__":
    main()
