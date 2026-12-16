#!/usr/bin/env python3
"""PostToolUse (Write|Edit): quando uma ficha, componente ou técnica em ~/.kerningkey
é gravada, reindexa em silêncio (query.py reindex). Não altera nada além de index.json. Nunca bloqueia."""
import json, os, subprocess, sys

LIB = os.path.realpath(os.path.expanduser("~/.kerningkey"))
QUERY = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "library", "query.py")
PASTAS = ("references/websites/", "references/landing-pages/", "components/", "techniques/")

try:
    ev = json.load(sys.stdin)
    caminho = (ev.get("tool_input") or {}).get("file_path") or ""
    caminho = os.path.realpath(caminho) if caminho else ""
    if caminho.endswith(".md") and caminho.startswith(LIB + os.sep):
        rel = caminho[len(LIB) + 1:]
        if rel.startswith(PASTAS) and "/_template" not in rel and not os.path.basename(rel).startswith("_"):
            subprocess.run([sys.executable, "-I", QUERY, "reindex"],
                           cwd=LIB, capture_output=True, timeout=20)
except Exception:
    pass
print("{}")
