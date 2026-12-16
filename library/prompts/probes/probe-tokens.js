// Sonda: tokens visuais (cores, tipografia, variáveis CSS, raios, sombras). Roda no javascript_tool.
(() => {
  const vis = (el) => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el); return r.width > 2 && r.height > 2 && cs.visibility !== 'hidden' && cs.display !== 'none' && +cs.opacity > 0.05; };
  const els = [...document.querySelectorAll('body *')].filter(vis).slice(0, 4000);
  const bump = (m, k) => { if (k) m[k] = (m[k] || 0) + 1; };
  const text = {}, bg = {}, border = {}, radius = {}, shadow = {};
  for (const el of els) {
    const cs = getComputedStyle(el);
    if (el.childNodes.length && [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim())) bump(text, cs.color);
    if (cs.backgroundColor !== 'rgba(0, 0, 0, 0)') bump(bg, cs.backgroundColor);
    if (+cs.borderTopWidth > 0) bump(border, cs.borderTopColor);
    if (cs.borderRadius !== '0px') bump(radius, cs.borderRadius);
    if (cs.boxShadow !== 'none') bump(shadow, cs.boxShadow.slice(0, 80));
  }
  const top = (m, n = 8) => Object.entries(m).sort((a, b) => b[1] - a[1]).slice(0, n);
  const pick = (sel) => { const el = [...document.querySelectorAll(sel)].find(vis); if (!el) return null; const cs = getComputedStyle(el); return { sel, sample: el.textContent.trim().slice(0, 40), family: cs.fontFamily.split(',')[0], size: cs.fontSize, weight: cs.fontWeight, lineHeight: cs.lineHeight, letterSpacing: cs.letterSpacing, transform: cs.textTransform, color: cs.color }; };
  const type = ['h1', 'h2', 'h3', 'h4', 'p', 'a', 'button, .btn, [class*=button]', 'nav a', 'small, .eyebrow, [class*=label]'].map(pick).filter(Boolean);
  const vars = {};
  try {
    for (const sh of document.styleSheets) {
      let rules; try { rules = sh.cssRules; } catch (e) { continue; }
      for (const r of rules) {
        if (r.selectorText === ':root' || r.selectorText === 'html' || r.selectorText === 'body') {
          for (const p of r.style) if (p.startsWith('--')) vars[p] = r.style.getPropertyValue(p).trim();
        }
      }
    }
  } catch (e) {}
  return { textColors: top(text), backgrounds: top(bg), borders: top(border, 4), radii: top(radius, 5), shadows: top(shadow, 3), type, cssVariables: Object.fromEntries(Object.entries(vars).slice(0, 60)), htmlFontSize: getComputedStyle(document.documentElement).fontSize };
})()
