#!/usr/bin/env python3
"""KerningKey: indexador e consulta (somente biblioteca padrão).

Uso:
  python3 -I query.py reindex                      # relê fichas e componentes, gera index.json e atualiza INDEX.md
  python3 -I query.py stats
  python3 -I query.py list [--type reference|component]
  python3 -I query.py show <id>                    # imprime o caminho do arquivo
  python3 -I query.py top <critério> [-n 5] [--tag t] [--sector s]
        critérios: art_direction composition typography animation ux_ui responsive elementor
  python3 -I query.py search <termos...> [--tag t] [--type ...] [--category hero] [--sector s] [--elementor nativa|css|js|lib|custom]

Fichas: ~/.kerningkey/references/**/*.md. Componentes: ~/.kerningkey/components/**/*.md. Arquivos que começam com "_" são modelos e são ignorados.
O frontmatter é um YAML mínimo: `chave: valor`, listas `[a, b]` e dicionários `{a: 1, b: 2}` em uma linha.
"""
import json
import os
import re
import sys

ROOT = os.path.expanduser("~/.kerningkey")  # fichas e componentes de quem usa
os.makedirs(ROOT, exist_ok=True)
CRITERIA = ["art_direction", "composition", "typography", "animation", "ux_ui", "responsive", "elementor"]
SCAN = [("references", "reference"), ("components", "component")]
BEGIN, END = "<!-- BEGIN AUTO -->", "<!-- END AUTO -->"
# Conceitos -> termos equivalentes (a busca é literal; isto amplia o alcance)
SYNONYMS = {
    "sofisticado": ["premium", "luxo", "editorial", "elegante", "refinado", "minimalista", "tipografia-grande", "escuro"],
    "sofisticada": ["premium", "luxo", "editorial", "elegante", "refinado", "minimalista", "tipografia-grande", "escuro"],
    "luxo": ["premium", "editorial", "elegante", "escuro"],
    "premium": ["luxo", "editorial", "elegante", "minimalista"],
    "minimalista": ["minimal", "limpo", "neutros-quentes", "tipografia-grande"],
    "animado": ["animacao", "scroll", "scroll-storytelling", "gsap", "pinado", "blur"],
    "animacao": ["scroll", "scroll-storytelling", "gsap", "pinado", "blur", "hover"],
    "escuro": ["dark", "secao-escura", "secoes-escuras", "noite"],
    "medico": ["saude", "clinica", "institucional"],
    "preco": ["planos", "pricing"],
    "botao": ["cta", "hover", "halo"],
}


def scalar(v):
    v = v.strip()
    if v in ("null", "~", ""):
        return None
    if v in ("true", "false"):
        return v == "true"
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    if re.fullmatch(r"-?\d+\.\d+", v):
        return float(v)
    return v


def split_top(s):
    out, cur, depth, q = [], "", 0, None
    for ch in s:
        if q:
            cur += ch
            if ch == q:
                q = None
        elif ch in "\"'":
            q = ch
            cur += ch
        elif ch in "[{":
            depth += 1
            cur += ch
        elif ch in "]}":
            depth -= 1
            cur += ch
        elif ch == "," and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur)
    return out


def value(v):
    v = v.strip()
    if v.startswith("[") and v.endswith("]"):
        return [scalar(x) for x in split_top(v[1:-1])]
    if v.startswith("{") and v.endswith("}"):
        d = {}
        for part in split_top(v[1:-1]):
            if ":" in part:
                k, x = part.split(":", 1)
                d[k.strip()] = scalar(x)
        return d
    return scalar(v)


def parse(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    meta = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        k, v = line.split(":", 1)
        meta[k.strip()] = value(v)
    return meta


def load():
    items = []
    for folder, kind in SCAN:
        for dp, _, files in os.walk(os.path.join(ROOT, folder)):
            for fn in sorted(files):
                if not fn.endswith(".md") or fn.startswith("_"):
                    continue
                p = os.path.join(dp, fn)
                meta = parse(p)
                if not meta or "id" not in meta:
                    continue
                meta.setdefault("type", kind)
                meta["path"] = os.path.relpath(p, ROOT)
                items.append(meta)
    items.sort(key=lambda x: (x["type"], x["id"]))
    return items


def avg(scores):
    vals = [v for v in (scores or {}).values() if isinstance(v, (int, float))]
    return round(sum(vals) / len(vals), 1) if vals else None


def reindex():
    items = load()
    with open(os.path.join(ROOT, "index.json"), "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=1)
    refs = [i for i in items if i["type"] == "reference"]
    comps = [i for i in items if i["type"] == "component"]
    lines = ["_Gerado por `python3 -I query.py reindex`. Não editar entre os marcadores._", ""]
    lines.append("### Referências (%d)" % len(refs))
    lines.append("")
    if refs:
        lines.append("| Referência | Setor | Tags | Arte | Comp | Tipo | Anim | UX | Resp | Elem | Conf. | Ficha |")
        lines.append("|---|---|---|--:|--:|--:|--:|--:|--:|--:|---|---|")
        for r in refs:
            s = r.get("scores") or {}
            cell = lambda k: "–" if s.get(k) is None else str(s.get(k))
            lines.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | [%s](%s) |" % (
                r.get("name", r["id"]), r.get("sector", ""), ", ".join(r.get("tags") or []),
                cell("art_direction"), cell("composition"), cell("typography"), cell("animation"),
                cell("ux_ui"), cell("responsive"), cell("elementor"), r.get("confidence", ""), r["id"], r["path"]))
    else:
        lines.append("_Nenhuma referência ainda._")
    lines += ["", "### Componentes (%d)" % len(comps), ""]
    if comps:
        lines.append("| Componente | Categoria | Origem | Elementor | Tags | Arquivo |")
        lines.append("|---|---|---|---|---|---|")
        for c in comps:
            lines.append("| %s | %s | %s | %s | %s | [%s](%s) |" % (
                c.get("name", c["id"]), c.get("category", ""), c.get("source", ""), c.get("elementor_class", ""),
                ", ".join(c.get("tags") or []), c["id"], c["path"]))
    else:
        lines.append("_Nenhum componente ainda._")
    block = BEGIN + "\n" + "\n".join(lines) + "\n" + END
    p = os.path.join(ROOT, "INDEX.md")
    text = open(p, encoding="utf-8").read() if os.path.exists(p) else "# Minha biblioteca KerningKey\n"
    if BEGIN in text and END in text:
        text = re.sub(re.escape(BEGIN) + ".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    else:
        text = text.rstrip() + "\n\n" + block + "\n"
    open(p, "w", encoding="utf-8").write(text)
    print("ok: %d referências, %d componentes" % (len(refs), len(comps)))


def opt(args, name, default=None):
    if name in args:
        i = args.index(name)
        v = args[i + 1] if i + 1 < len(args) else default
        del args[i:i + 2]
        return v
    return default


def matches(it, tag=None, kind=None, cat=None, sector=None, elem=None):
    if tag and tag not in (it.get("tags") or []):
        return False
    if kind and it.get("type") != kind:
        return False
    if cat and it.get("category") != cat:
        return False
    if sector and it.get("sector") != sector:
        return False
    if elem and it.get("elementor_class") != elem:
        return False
    return True


def main(argv):
    if not argv:
        print(__doc__)
        return
    cmd, args = argv[0], list(argv[1:])
    if cmd == "reindex":
        return reindex()
    idx = os.path.join(ROOT, "index.json")
    if not os.path.exists(idx):
        reindex()
    items = json.load(open(idx, encoding="utf-8"))
    tag, kind, cat = opt(args, "--tag"), opt(args, "--type"), opt(args, "--category")
    sector, elem, n = opt(args, "--sector"), opt(args, "--elementor"), int(opt(args, "-n", "5"))
    pool = [i for i in items if matches(i, tag, kind, cat, sector, elem)]
    if cmd == "stats":
        print("referências:", sum(1 for i in items if i["type"] == "reference"),
              "| componentes:", sum(1 for i in items if i["type"] == "component"))
        tags = {}
        for i in items:
            for t in i.get("tags") or []:
                tags[t] = tags.get(t, 0) + 1
        print("tags:", ", ".join("%s(%d)" % kv for kv in sorted(tags.items(), key=lambda kv: -kv[1])))
    elif cmd == "list":
        for i in pool:
            print("%-10s %-32s %s" % (i["type"], i["id"], i["path"]))
    elif cmd == "show":
        for i in items:
            if i["id"] == (args[0] if args else ""):
                print(os.path.join(ROOT, i["path"]))
                return
        print("não encontrado")
    elif cmd == "top":
        crit = args[0] if args else ""
        if crit not in CRITERIA:
            print("critério inválido. Use:", ", ".join(CRITERIA))
            return
        rows = [(i["scores"][crit], i) for i in pool if (i.get("scores") or {}).get(crit) is not None]
        rows.sort(key=lambda r: -r[0])
        for score, i in rows[:n]:
            print("%4s  %-30s conf=%-6s %s" % (score, i["id"], i.get("confidence", "?"), i["path"]))
        if not rows:
            print("(nenhuma referência com nota em %s)" % crit)
    elif cmd == "search":
        terms = []
        for t in args:
            t = t.lower()
            terms.append(t)
            terms.extend(SYNONYMS.get(t, []))
        scored = []
        for i in pool:
            hay = " ".join(str(i.get(k, "")) for k in ("id", "name", "sector", "category", "mood", "summary")).lower()
            hay += " " + " ".join(i.get("tags") or []).lower()
            hit = sum(1 for t in terms if t in hay)
            if hit or not terms:
                scored.append((hit, i))
        scored.sort(key=lambda r: -r[0])
        for hit, i in scored[:max(n, 10)]:
            nota = ("avg=%s" % avg(i.get("scores"))) if i["type"] == "reference" else ("compat=%s" % i.get("compat", "-"))
            print("%d  %-10s %-44s %-9s %s" % (hit, i["type"], i["id"], nota, i["path"]))
        if not scored:
            print("(nada encontrado)")
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
