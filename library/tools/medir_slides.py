#!/usr/bin/env python3
"""Mede contraste e espaçamento de um HTML de slides (mesmo formato do render_slides.py).

Uso:  python3 -I tools/medir_slides.py <arquivo.html> --width 1080 --height 1350 [--cls s] [--margin 80] [--json saida.json]

Para cada slide: (1) o Chrome headless devolve as linhas de texto com cor, tamanho e fonte; (2) captura o slide com o
texto invisível; (3) o contraste é calculado contra o PIOR pixel do fundo sob cada linha.
FALHA (reprova): palavra órfã (linha de uma palavra; exceto título com 3 linhas ou mais), contraste, fonte < 28 px (em 1080 de largura), margem, texto fora do slide, textos sobrepostos,
fonte que não carregou, cor de texto não medível (gradiente ou transparente).
AVISO: parágrafos com média acima de 75 caracteres por linha, margem esquerda diferente entre slides, espaçamento fora de múltiplos de 4, elementos marcados data-decorativo.
Sai com código 0 se não houver falha, 1 se houver, 2 se não conseguiu medir.
Precisa de Pillow. Não mede o que é texto dentro de imagem."""
import argparse, base64, json, os, re, shutil, site, subprocess, sys, tempfile

try:
    from PIL import Image
except ImportError:
    sys.path.append(site.getusersitepackages())  # -I esconde o site do usuário
    try:
        from PIL import Image
    except ImportError:
        print("Pillow não encontrado: não é possível medir.")
        sys.exit(2)

CHROMES = [os.environ.get("CHROME_PATH"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
           "/usr/bin/google-chrome", "/usr/bin/chromium"]
FOLGA = 200  # a janela é mais alta que o slide para a captura nunca cortar

COLETA = r"""
<script>
addEventListener("load", async function(){
  await document.fonts.ready;
  var s = document.querySelectorAll(".__CLS__")[__I__]; var R = s.getBoundingClientRect();
  var linhas = [], decor = 0, fontes = {}, fundos = {}, foraDe4 = [];
  var w = document.createTreeWalker(s, NodeFilter.SHOW_TEXT), n, id = 0;
  while ((n = w.nextNode())) {
    var t = n.textContent.replace(/\s+/g, " ").trim(); if (!t) continue;
    var el = n.parentElement; if (el.closest("script,style")) continue;
    if (el.closest("[data-decorativo]")) { decor++; continue; }
    var c = getComputedStyle(el); if (c.visibility === "hidden" || c.display === "none") continue;
    var op = 1; for (var p = el; p; p = p.parentElement) op *= parseFloat(getComputedStyle(p).opacity);
    var fam = c.fontFamily.split(",")[0].replace(/["']/g, "").trim();
    fontes[fam] = fontes[fam] === false ? false : [...document.fonts].some(f => f.family.replace(/["']/g,"") === fam)
      ? document.fonts.check(c.fontWeight + " 40px '" + fam + "'") && [...document.fonts].some(f => f.family.replace(/["']/g,"") === fam && f.status === "loaded")
      : instalada(fam);
    var cor = el.namespaceURI.indexOf("svg") > -1 ? c.fill : (c.webkitTextFillColor || c.color);
    var g = document.createRange(); g.selectNodeContents(n); id++;
    for (var r of g.getClientRects()) {
      if (r.width < 2 || r.height < 2) continue;
      linhas.push({id:id, texto:t.slice(0,60), x:r.left-R.left, y:r.top-R.top, w:r.width, h:r.height,
                   cor:cor, px:parseFloat(c.fontSize), peso:parseInt(c.fontWeight), opacidade:op, fonte:fam});
    }
  }
  for (var e of [s, ...s.querySelectorAll("*")]) {
    var k = getComputedStyle(e);
    if (k.backgroundColor !== "rgba(0, 0, 0, 0)") fundos[k.backgroundColor] = 1;
    for (var prop of ["marginTop","marginBottom","paddingTop","paddingBottom","paddingLeft","paddingRight","rowGap","columnGap"]) {
      var v = parseFloat(k[prop]);
      if (v > 2 && Math.abs(v/4 - Math.round(v/4)) > 0.06)
        foraDe4.push((e.className && e.className.baseVal === undefined ? "." + e.className.split(" ")[0] : e.tagName.toLowerCase()) + " " + prop + "=" + Math.round(v*10)/10);
    }
  }
  var largos = [];
  var out = {largura:R.width, altura:R.height, ox:R.left, oy:R.top, linhas:linhas, decorativos:decor, fontes:fontes,
             fundos:Object.keys(fundos), foraDe4:[...new Set(foraDe4)], orfas:acharOrfas(s, __TITULO__, largos), largos:largos};
  var pre = document.createElement("pre"); pre.id = "__med"; pre.hidden = true;
  pre.textContent = btoa(unescape(encodeURIComponent(JSON.stringify(out)))); document.body.appendChild(pre);
});
function instalada(f){ if (/^(-apple-system|system-ui|sans-serif|serif|monospace|BlinkMacSystemFont)$/i.test(f)) return true;
  var c = document.createElement("canvas").getContext("2d"), txt = "mmmmmmmmmmlliWQ@0123";
  return ["monospace","serif"].some(function(b){ c.font = "72px " + b; var a = c.measureText(txt).width;
    c.font = "72px '" + f + "', " + b; return c.measureText(txt).width !== a; }); }
</script>"""

ORFAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "prompts", "probes", "probe-orfas.js")

SEM_TEXTO = ("<style>*,*::before,*::after{-webkit-text-fill-color:transparent!important;text-shadow:none!important;"
             "-webkit-text-stroke-color:transparent!important;text-decoration-color:transparent!important}"
             "svg text,svg tspan{fill:transparent!important;stroke:transparent!important}</style>")


def lum(c):
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])


def razao(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def cor_css(s):
    m = re.match(r"rgba?\(([^)]+)\)", s or "")
    if not m:
        return None
    v = [float(x) for x in re.split(r"[ ,/]+", m.group(1).strip()) if x]
    return (v[0], v[1], v[2], v[3] if len(v) > 3 else 1.0)


def montar(texto, base, cls, i, extra):
    inj = (f'<base href="{base}"><style>html,body{{margin:0;padding:0;background:#fff}}.{cls}:not(.__on){{display:none!important}}'
           f'*{{animation:none!important;transition:none!important}}</style>'
           f'<script>addEventListener("DOMContentLoaded",function(){{var e=document.querySelectorAll(".{cls}")[{i}];if(e)e.classList.add("__on")}})</script>')
    doc = re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + inj, texto, count=1, flags=re.I) if re.search(r"<head[\s>]", texto, re.I) else inj + texto
    return re.sub(r"</head>", lambda m: extra + m.group(0), doc, count=1, flags=re.I) if re.search(r"</head>", doc, re.I) else doc + extra


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html")
    ap.add_argument("--width", type=int, required=True)
    ap.add_argument("--height", type=int, required=True)
    ap.add_argument("--cls", default="s")
    ap.add_argument("--margin", type=int, default=0, help="margem lateral mínima (padrão: 80 em 1080 de largura)")
    ap.add_argument("--budget", type=int, default=8000)
    ap.add_argument("--json")
    a = ap.parse_args()
    chrome = next((c for c in CHROMES if c and os.path.exists(c)), None)
    if not chrome:
        print("Chrome não encontrado (defina CHROME_PATH).")
        sys.exit(2)
    src = os.path.abspath(a.html)
    base = "file://" + os.path.dirname(src) + "/"
    texto = open(src, encoding="utf-8").read()
    n = len([1 for m in re.finditer(r'''<[a-zA-Z][^>]*?\sclass=(?:"([^"]*)"|'([^']*)')''', texto) if a.cls in (m.group(1) or m.group(2) or "").split()])
    if not n:
        print(f"nenhum elemento com a classe '{a.cls}'")
        sys.exit(2)
    k = a.width / 1080
    lado = a.margin or round(80 * k)
    story = a.height / a.width > 1.7
    topo, base_m = (round(250 * k), round(340 * k)) if story else (round(64 * k), round(64 * k))
    minimo = 28 * k
    sonda = open(ORFAS, encoding="utf-8").read()
    tmp = tempfile.mkdtemp(prefix="medir-slides-")
    slides = []
    try:
        comum = [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                 f"--user-data-dir={tmp}/u", "--force-device-scale-factor=1",
                 f"--window-size={a.width},{a.height + FOLGA}", f"--virtual-time-budget={a.budget}"]
        for i in range(n):
            p1, p2, png = f"{tmp}/c{i}.html", f"{tmp}/f{i}.html", f"{tmp}/f{i}.png"
            coleta = "<script>" + sonda + "</script>" + COLETA.replace("__CLS__", a.cls).replace("__I__", str(i)).replace("__TITULO__", str(round(56 * k)))
            open(p1, "w", encoding="utf-8").write(montar(texto, base, a.cls, i, coleta))
            open(p2, "w", encoding="utf-8").write(montar(texto, base, a.cls, i, SEM_TEXTO))
            dom = subprocess.run(comum + ["--dump-dom", "file://" + p1], capture_output=True, text=True, timeout=120).stdout
            m = re.search(r'<pre id="__med"[^>]*>([A-Za-z0-9+/=]+)</pre>', dom)
            subprocess.run(comum + [f"--screenshot={png}", "file://" + p2], capture_output=True, timeout=120)
            if not m or not os.path.exists(png):
                print(f"não consegui medir o slide {i + 1}")
                sys.exit(2)
            d = json.loads(base64.b64decode(m.group(1)).decode("utf-8"))
            img = Image.open(png).convert("RGB")
            falhas, avisos, medidas = [], [], []
            if abs(d["largura"] - a.width) > 1 or abs(d["altura"] - a.height) > 1:
                falhas.append(f"tamanho do slide {d['largura']:.0f}x{d['altura']:.0f}, esperado {a.width}x{a.height}")
            for l in d["linhas"]:
                nome = f"“{l['texto']}”"
                x0, y0, x1, y1 = l["x"], l["y"], l["x"] + l["w"], l["y"] + l["h"]
                if x0 < -1 or y0 < -1 or x1 > a.width + 1 or y1 > a.height + 1:
                    falhas.append(f"texto fora do slide: {nome}")
                else:
                    if x0 < lado - 1 or a.width - x1 < lado - 1:
                        falhas.append(f"margem lateral {min(x0, a.width - x1):.0f}px (mínimo {lado}): {nome}")
                    meia = max(0, (l["h"] - l["px"]) / 2)  # a margem vertical conta a letra, não a entrelinha
                    if y0 + meia < topo - 1 or a.height - (y1 - meia) < base_m - 1:
                        falhas.append(f"margem de topo/base (mínimo {topo}/{base_m}px): {nome}")
                if l["px"] < minimo - 0.1:
                    falhas.append(f"fonte de {l['px']:.0f}px (mínimo {minimo:.0f}): {nome}")
                cor = cor_css(l["cor"])
                alfa = (cor[3] if cor else 0) * l["opacidade"]
                if alfa < 0.05:
                    falhas.append(f"cor do texto não medível (gradiente ou transparente): {nome}")
                    continue
                corte = l["h"] * 0.12
                ox, oy = d["ox"], d["oy"]
                caixa = (max(0, int(ox + x0)), max(0, int(oy + y0 + corte)),
                         min(img.width, int(ox + x1 + 0.99)), min(img.height, int(oy + y1 - corte + 0.99)))
                if caixa[2] <= caixa[0] or caixa[3] <= caixa[1]:
                    continue
                dados = img.crop(caixa).tobytes()
                fundo = {dados[j:j + 3] for j in range(0, len(dados), 3)}
                pior = min(razao([cor[c] * alfa + px[c] * (1 - alfa) for c in range(3)], px) for px in fundo)
                grande = l["px"] >= 66 * k or (l["peso"] >= 700 and l["px"] >= 52 * k)
                meta = 3.0 if grande else 4.5
                medidas.append({"texto": l["texto"], "px": l["px"], "contraste": round(pior, 2), "meta": meta})
                if pior < meta - 0.005:
                    falhas.append(f"contraste {pior:.2f}:1 (meta {meta}:1): {nome}")
            ls = d["linhas"]
            for x in range(len(ls)):
                for y in range(x + 1, len(ls)):
                    p, q = ls[x], ls[y]
                    if p["id"] == q["id"]:
                        continue
                    w = min(p["x"] + p["w"], q["x"] + q["w"]) - max(p["x"], q["x"])
                    h = min(p["y"] + p["h"], q["y"] + q["h"]) - max(p["y"], q["y"])
                    if w > 0 and h > 0 and w * h > 0.2 * min(p["w"] * p["h"], q["w"] * q["h"]):
                        falhas.append(f"textos sobrepostos: “{p['texto']}” e “{q['texto']}”")
            for o in d["orfas"]:
                falhas.append(f"palavra sozinha na linha {o['linha']} de {o['linhas']}: “{o['palavra']}” em “{o['texto']}”")
            for paragrafo in d["largos"]:
                avisos.append(f"parágrafo largo: {paragrafo['media']:.1f} caracteres por linha em média (máximo recomendado 75): “{paragrafo['texto']}”")
            for fam, ok in d["fontes"].items():
                if not ok:
                    falhas.append(f"fonte não carregou: {fam}")
            if d["foraDe4"]:
                avisos.append("espaçamento fora de múltiplos de 4: " + "; ".join(d["foraDe4"][:12]))
            if d["decorativos"]:
                avisos.append(f"{d['decorativos']} texto(s) marcado(s) como decorativo, não medidos: conferir no olho")
            esquerda = round(min((l["x"] for l in ls), default=0))
            cores = sorted({l["cor"] for l in ls})
            slides.append({"slide": i + 1, "falhas": list(dict.fromkeys(falhas)), "avisos": avisos, "margem_esquerda": esquerda,
                           "fontes": sorted(d["fontes"]), "cores_de_texto": cores, "cores_de_fundo": d["fundos"], "medidas": medidas})
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    total = sum(len(s["falhas"]) for s in slides)
    for s in slides:
        piores = min((m["contraste"] for m in s["medidas"]), default=None)
        print(f"slide {s['slide']:02d}: {'OK' if not s['falhas'] else str(len(s['falhas'])) + ' falha(s)'}"
              f" | menor contraste {piores} | margem esquerda {s['margem_esquerda']}px")
        for f in s["falhas"]:
            print("   FALHA", f)
        for f in s["avisos"]:
            print("   aviso", f)
    margens = {s["margem_esquerda"] for s in slides}
    if len(margens) > 1:
        print(f"aviso: margem esquerda varia entre slides: {sorted(margens)}")
    print("fontes:", ", ".join(sorted({f for s in slides for f in s["fontes"]})))
    print("cores de texto:", ", ".join(sorted({c for s in slides for c in s["cores_de_texto"]})))
    print("cores de fundo:", ", ".join(sorted({c for s in slides for c in s["cores_de_fundo"]})))
    print(f"RESULTADO: {'sem falhas medidas' if not total else str(total) + ' falha(s)'} em {len(slides)} slide(s)")
    if a.json:
        json.dump(slides, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
