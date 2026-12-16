// Sonda: estrutura e ritmo das seções (rodar em cada viewport: 1440, 1024, 768, 390).
(() => {
  const vw = innerWidth, vh = innerHeight;
  const root = document.querySelector('main') || document.body;
  let kids = [...root.children].filter((e) => !/^(SCRIPT|STYLE|LINK|NOSCRIPT)$/.test(e.tagName));
  // desce um nível quando há um único wrapper
  while (kids.length === 1 && kids[0].children.length > 1) kids = [...kids[0].children].filter((e) => !/^(SCRIPT|STYLE|LINK|NOSCRIPT)$/.test(e.tagName));
  const sy = scrollY;
  const sections = kids.map((el, i) => {
    const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    // container interno: primeiro descendente cuja largura é menor que a seção e que contém conteúdo
    const inner = [...el.querySelectorAll(':scope > *, :scope > * > *')].find((c) => { const b = c.getBoundingClientRect(); return b.width > 200 && b.width < r.width - 8 && c.children.length; });
    const ib = inner && inner.getBoundingClientRect();
    const h = el.querySelector('h1,h2,h3');
    return {
      i, tag: el.tagName.toLowerCase(), id: el.id || undefined, cls: String(el.className).slice(0, 60),
      top: Math.round(r.top + sy), height: Math.round(r.height), bg: cs.backgroundColor, bgImage: cs.backgroundImage !== 'none' ? 'sim' : undefined,
      padding: `${cs.paddingTop} ${cs.paddingRight} ${cs.paddingBottom} ${cs.paddingLeft}`,
      display: cs.display, position: cs.position,
      innerWidth: ib ? Math.round(ib.width) : undefined, innerLeft: ib ? Math.round(ib.left) : undefined,
      heading: h ? h.textContent.trim().slice(0, 60) : undefined,
    };
  });
  const gaps = [];
  for (let i = 1; i < sections.length; i++) gaps.push(sections[i].top - (sections[i - 1].top + sections[i - 1].height));
  const grids = [...document.querySelectorAll('*')].map((e) => ({ e, cs: getComputedStyle(e) })).filter(({ cs }) => cs.display === 'grid' && cs.gridTemplateColumns !== 'none').slice(0, 12)
    .map(({ e, cs }) => ({ cls: String(e.className).slice(0, 40), columns: cs.gridTemplateColumns.split(' ').length, template: cs.gridTemplateColumns.slice(0, 60), gap: cs.gap }));
  const fixed = [...document.querySelectorAll('*')].filter((e) => ['fixed', 'sticky'].includes(getComputedStyle(e).position)).slice(0, 10)
    .map((e) => ({ tag: e.tagName.toLowerCase(), cls: String(e.className).slice(0, 40), position: getComputedStyle(e).position, top: getComputedStyle(e).top }));
  return { viewport: { vw, vh }, docHeight: document.documentElement.scrollHeight, hasHorizontalScroll: document.documentElement.scrollWidth > vw + 1, sections, gapsBetweenSections: gaps, grids, fixedOrSticky: fixed };
})()
