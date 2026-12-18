#!/usr/bin/env python3
"""HTML de slides -> um PNG por slide, via Chrome headless (biblioteca Design Intelligence).

Uso:  python3 -I tools/render_slides.py <arquivo.html> <pasta_saida> --width 1080 --height 1350
        [--cls s] [--prefix slide] [--scale 1] [--budget 8000] [--count N]

O HTML tem N elementos com a classe `s` (padrão), cada um do tamanho exato da peça. Cada slide é renderizado
sozinho (os outros ficam ocultos), então não há limite de altura de captura nem recorte. Imagens relativas funcionam
(o diretório do HTML vira <base>). Saída: <pasta>/<prefix>-01.png, -02.png...
Formatos: feed 4:5 = 1080x1350 · story/reel 9:16 = 1080x1920 · quadrado 1080x1080. --scale 2 gera o dobro de pixels.
Atenção: fontes do Google precisam de rede; --budget é o tempo (ms) que o Chrome espera carregar fontes e imagens."""
import argparse, os, re, shutil, site, subprocess, sys, tempfile
from pathlib import Path
from html.parser import HTMLParser

CHROMES = [os.environ.get("CHROME_PATH"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
           "/usr/bin/google-chrome", "/usr/bin/chromium"]
for pasta in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
    if os.environ.get(pasta):
        CHROMES.append(os.path.join(os.environ[pasta], "Google", "Chrome", "Application", "chrome.exe"))


class Contador(HTMLParser):
    def __init__(self, cls):
        super().__init__(); self.cls = cls; self.n = 0
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k == "class" and v and self.cls in v.split():
                self.n += 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html"); ap.add_argument("saida")
    ap.add_argument("--width", type=int, required=True); ap.add_argument("--height", type=int, required=True)
    ap.add_argument("--cls", default="s"); ap.add_argument("--prefix", default="slide")
    ap.add_argument("--scale", type=float, default=1.0); ap.add_argument("--budget", type=int, default=8000)
    ap.add_argument("--count", type=int, default=0)
    a = ap.parse_args()
    chrome = next((c for c in CHROMES if c and os.path.exists(c)), None)
    if not chrome:
        sys.exit("Chrome não encontrado (defina CHROME_PATH).")
    src = os.path.abspath(a.html); base = Path(src).parent.as_uri().rstrip("/") + "/"
    texto = open(src, encoding="utf-8").read()
    n = a.count
    if not n:
        c = Contador(a.cls); c.feed(texto); n = c.n
    if n == 0:
        sys.exit(f"nenhum elemento com a classe '{a.cls}' em {a.html}")
    os.makedirs(a.saida, exist_ok=True)
    perfil = tempfile.mkdtemp(prefix="render-slides-")
    feitos = []
    try:
        for i in range(1, n + 1):
            inj = (f'<base href="{base}"><style>html,body{{margin:0;background:#fff}}.{a.cls}:not(.__on){{display:none!important}}</style>'
                   f'<script>addEventListener("DOMContentLoaded",function(){{var e=document.querySelectorAll(".{a.cls}")[{i - 1}];if(e)e.classList.add("__on")}})</script>')
            doc = re.sub(r"(<head[^>]*>)", r"\1" + inj, texto, count=1, flags=re.I) if re.search(r"<head", texto, re.I) else inj + texto
            tmp = os.path.join(perfil, f"s{i}.html"); open(tmp, "w", encoding="utf-8").write(doc)
            png = os.path.join(a.saida, f"{a.prefix}-{i:02d}.png")
            if os.path.exists(png):
                os.remove(png)  # um PNG antigo não pode passar por render novo
            r = subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                            f"--user-data-dir={perfil}/u", f"--force-device-scale-factor={a.scale}",
                            f"--window-size={a.width},{a.height}", f"--virtual-time-budget={a.budget}",
                            f"--screenshot={png}", Path(tmp).as_uri()], capture_output=True, timeout=120)
            if r.returncode != 0 or not os.path.exists(png):
                sys.exit(f"falhou ao renderizar o slide {i} (Chrome saiu com código {r.returncode})")
            feitos.append(png)
    finally:
        shutil.rmtree(perfil, ignore_errors=True)
    try:
        try:
            from PIL import Image
        except ImportError:
            sys.path.append(site.getusersitepackages())  # -I esconde o site do usuário
            from PIL import Image
        for p in feitos:
            im = Image.open(p); w, h = im.size
            ew, eh = round(a.width * a.scale), round(a.height * a.scale)
            if (w, h) != (ew, eh):
                print(f"AVISO {os.path.basename(p)}: {w}x{h}, esperado {ew}x{eh}")
                if w >= ew and h >= eh:
                    im.crop((0, 0, ew, eh)).save(p)
    except ImportError:
        print("(Pillow indisponivel neste modo: dimensoes nao conferidas; instale com: pip install pillow)")
    print(f"{len(feitos)} PNG(s) em {a.saida}")


if __name__ == "__main__":
    main()
