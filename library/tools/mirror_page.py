#!/usr/bin/env python3
"""Cópia INTERNA de estudo de uma página de referência (biblioteca Design Intelligence).

Uso:  python3 -I tools/mirror_page.py <url> <slug> [--nome "Título"] [--dom arquivo]
      --dom: HTML JÁ RENDERIZADO no navegador (Playwright evaluate com filename); sem ele usa o HTML do servidor (SSR),
      que perde seções montadas só por JavaScript.
Saída: references/snapshots/<slug>/
         index.html        HTML renderizado no servidor, SEM scripts, com recursos locais, noindex
         assets/           CSS, fontes, imagens, vídeos baixados (ou 'faltando.txt' com o que não veio)
         _js-original/     JS original da página, só para leitura (NÃO é referenciado pelo index.html)
         README.md         origem, data, limites e regra de uso

REGRAS: material de terceiros, só para estudo interno. Nunca publicar, nunca servir publicamente, nunca
reutilizar texto/imagem/código em entregas. A pasta fica fora de qualquer deploy (catalog/deploy.sh publica só
catalog/). Links viram '#', formulários e rastreadores não rodam (sem scripts)."""
import hashlib, os, re, sys, urllib.parse, urllib.request, datetime, json

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"}
LIB = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
MAXFILE = 40 * 1024 * 1024


def get(url, binary=True):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        data = r.read(MAXFILE + 1)
        if len(data) > MAXFILE:
            raise RuntimeError("arquivo > 40 MB, ignorado")
        return data if binary else data.decode("utf-8", "replace"), r.headers.get("content-type", "")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    nome = ""; domfile = ""
    if "--nome" in sys.argv:
        nome = sys.argv[sys.argv.index("--nome") + 1]
        args = [a for a in args if a != nome]
    if "--dom" in sys.argv:
        domfile = sys.argv[sys.argv.index("--dom") + 1]
        args = [a for a in args if a != domfile]
    if len(args) < 2:
        print(__doc__); sys.exit(1)
    url, slug = args[0], args[1]
    out = os.path.join(LIB, "references", "snapshots", slug)
    assets = os.path.join(out, "assets"); jsdir = os.path.join(out, "_js-original")
    os.makedirs(assets, exist_ok=True); os.makedirs(jsdir, exist_ok=True)
    html, _ = get(url, binary=False)
    ssr_html = html
    if domfile:
        raw = open(domfile).read()
        html = json.loads(raw) if raw.lstrip().startswith('"') else raw
    base = url
    saved = {}      # url absoluta -> caminho relativo local
    missing = []

    def local(u, kind_dir=assets, rel_prefix="assets/"):
        """Baixa u (absoluta) e devolve o caminho local relativo ao index.html."""
        if u in saved:
            return saved[u]
        try:
            data, ctype = get(u)
        except Exception as e:
            missing.append(f"{u}  ({e})"); saved[u] = None; return None
        path = urllib.parse.urlparse(u).path
        ext = os.path.splitext(path)[1].lower()
        if not ext or len(ext) > 6:
            ext = {"image/webp": ".webp", "image/avif": ".avif", "image/png": ".png", "image/jpeg": ".jpg", "image/svg+xml": ".svg",
                   "font/woff2": ".woff2", "text/css": ".css", "video/mp4": ".mp4"}.get(ctype.split(";")[0], ".bin")
        stem = re.sub(r"[^A-Za-z0-9_-]+", "-", os.path.splitext(os.path.basename(path))[0])[:40] or "arq"
        name = f"{stem}-{hashlib.md5(u.encode()).hexdigest()[:6]}{ext}"
        with open(os.path.join(kind_dir, name), "wb") as f:
            f.write(data)
        saved[u] = rel_prefix + name
        return saved[u]

    def absu(u, b=base):
        return urllib.parse.urljoin(b, u.replace("&amp;", "&"))

    def next_image_original(u):
        """/_next/image?url=ORIG&w=..&q=.. -> URL original (maior qualidade)"""
        p = urllib.parse.urlparse(u)
        if p.path.endswith("/_next/image") or p.path == "/_next/image":
            q = urllib.parse.parse_qs(p.query)
            if "url" in q:
                return absu(q["url"][0], u)
        return u

    # ---- 1) CSS: baixar, reescrever url() para assets locais ----
    def css_fix(css_text, css_url):
        def rep(m):
            raw = m.group(2).strip()
            if raw.startswith("data:") or raw.startswith("#"):
                return m.group(0)
            lp = local(absu(raw, css_url))
            return f"url({m.group(1)}../{lp[len('assets/'):]}{m.group(1)})" if lp else m.group(0)
        return re.sub(r"url\((['\"]?)([^)'\"]+)\1\)", rep, css_text)

    css_done = {}

    def handle_css(m):
        tag = m.group(0)
        href = re.search(r'href="([^"]+)"', tag)
        if not href:
            return tag
        cu = absu(href.group(1))
        if cu not in css_done:
            try:
                txt, _ = get(cu, binary=False)
                txt = css_fix(txt, cu)
                name = f"css-{hashlib.md5(cu.encode()).hexdigest()[:6]}.css"
                os.makedirs(os.path.join(assets, "css"), exist_ok=True)
                open(os.path.join(assets, "css", name), "w").write(txt)
                css_done[cu] = "assets/css/" + name
            except Exception as e:
                missing.append(f"{cu}  ({e})"); css_done[cu] = None
        lp = css_done[cu]
        return f'<link rel="stylesheet" href="{lp}">' if lp else ""

    # CSS externo precisa de caminho 'assets/css/' -> url() relativos a ele devem ser '../x': ajustado em css_fix
    html = re.sub(r'<link\b[^>]*rel="stylesheet"[^>]*>', handle_css, html)

    # <style> inline: reescrever url()
    html = re.sub(r"(<style[^>]*>)([\s\S]*?)(</style>)", lambda m: m.group(1) + css_fix(m.group(2), base).replace("url(../", "url(assets/").replace("url('../", "url('assets/").replace('url("../', 'url("assets/') + m.group(3), html)

    # ---- 2) JS original: guardar só para leitura e remover do HTML ----
    for m in re.finditer(r'<script\b[^>]*\bsrc="([^"]+)"[^>]*>', ssr_html):
        su = absu(m.group(1))
        try:
            data, _ = get(su)
            n = re.sub(r"[^A-Za-z0-9._-]+", "-", os.path.basename(urllib.parse.urlparse(su).path))[:60] or "chunk.js"
            open(os.path.join(jsdir, n), "wb").write(data)
        except Exception as e:
            missing.append(f"[js] {su} ({e})")
    html = re.sub(r"<script\b[\s\S]*?</script>", "", html)
    html = re.sub(r'<link\b[^>]*rel="(?:preload|modulepreload|prefetch|dns-prefetch|preconnect)"[^>]*>', "", html)
    html = re.sub(r"<noscript>[\s\S]*?</noscript>", "", html)

    # ---- 3) imagens, srcset, vídeos, poster, ícones ----
    def fix_attr(tag, attr):
        m = re.search(rf'\b{attr}="([^"]*)"', tag)
        if not m or m.group(1).startswith(("data:", "#")):
            return tag
        u = next_image_original(absu(m.group(1)))
        lp = local(u)
        return tag.replace(m.group(0), f'{attr}="{lp}"') if lp else tag

    def fix_srcset(tag):
        m = re.search(r'\bsrcset="([^"]*)"', tag, re.I)
        if not m:
            return tag
        best = None
        for part in m.group(1).split(","):
            u = part.strip().split(" ")[0]
            if u:
                best = u  # último = maior largura
        if not best:
            return tag
        lp = local(next_image_original(absu(best)))
        return tag.replace(m.group(0), f'srcset="{lp}"') if lp else tag

    def media_tag(m):
        t = m.group(0)
        t = fix_srcset(t)
        for a in ("src", "poster"):
            t = fix_attr(t, a)
        t = re.sub(r'\bloading="lazy"', "", t)
        t = re.sub(r'\b(?:fetchpriority|decoding)="[^"]*"', "", t)
        return t

    html = re.sub(r"<(?:img|source|video|audio)\b[^>]*>", media_tag, html)
    html = re.sub(r'<link\b[^>]*rel="(?:icon|shortcut icon|apple-touch-icon)"[^>]*>', lambda m: fix_attr(m.group(0), "href"), html)

    # estilos inline com url()
    def inline_style(m):
        def rep(mm):
            raw = mm.group(2).strip()
            if raw.startswith("data:"):
                return mm.group(0)
            lp = local(next_image_original(absu(raw)))
            return f"url({mm.group(1)}{lp}{mm.group(1)})" if lp else mm.group(0)
        return 'style="' + re.sub(r"url\((['\"]?)([^)'\"]+)\1\)", rep, m.group(1)) + '"'
    html = re.sub(r'style="([^"]*url\([^"]*)"', inline_style, html)

    # ---- 4) links neutralizados, noindex, cabeçalho ----
    html = re.sub(r'<a\b([^>]*?)\bhref="([^"#][^"]*)"', lambda m: f'<a{m.group(1)}href="#" data-origem="{m.group(2)}"', html)
    html = re.sub(r"<form\b", '<form onsubmit="return false" ', html)
    # estados iniciais de animação de entrada (sem JS ficariam invisíveis): mostrar o estado final
    html = html.replace("</head>", '<style id="copia-estudo">[style*="opacity:0"],[style*="opacity: 0"]{opacity:1!important;transform:none!important}</style></head>', 1)
    html = re.sub(r"<head>", '<head><meta name="robots" content="noindex,nofollow,noarchive"><!-- CÓPIA INTERNA DE ESTUDO. Não publicar. Origem: ' + url + " -->", html, count=1)
    open(os.path.join(out, "index.html"), "w").write(html)

    if missing:
        open(os.path.join(assets, "faltando.txt"), "w").write("\n".join(missing))
    now = datetime.date.today().isoformat()
    n_files = sum(len(fs) for _, _, fs in os.walk(assets))
    open(os.path.join(out, "README.md"), "w").write(f"""# Cópia interna: {nome or slug}

- **Origem:** {url}
- **Copiada em:** {now}
- **O que é:** {'HTML já renderizado no navegador (após rolar a página toda)' if domfile else 'HTML renderizado no servidor (seções montadas só por JavaScript podem faltar)'}, sem scripts, com CSS/fontes/imagens locais. Links desativados (`href="#"`, destino original em `data-origem`). Vídeos e efeitos de JavaScript **não funcionam** (estado estático inicial).
- **JS original:** em `_js-original/`, só para leitura; o `index.html` não o carrega.
- **Arquivos baixados:** {n_files} em `assets/`; não baixados: {len(missing)} (ver `assets/faltando.txt` quando existir).

## Regra de uso
Cópia **fechada, só para estudo interno**. Nunca publicar nem servir publicamente; nunca copiar texto, imagem ou código para entregas. Ao reproduzir um efeito, usar só medidas e princípios (ficha em `references/websites/`). Abrir localmente: `python3 -m http.server --directory <esta pasta>` e `http://127.0.0.1:8000/`.
""")
    print(json.dumps({"out": out, "assets": n_files, "faltando": len(missing), "html_bytes": len(html)}))


if __name__ == "__main__":
    main()
