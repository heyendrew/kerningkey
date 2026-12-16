// Sonda: stack e bibliotecas carregadas. Colar no javascript_tool da página (retorna objeto).
// Tudo em "confirmed" vem do runtime; "evidence" são pistas estáticas.
(() => {
  const w = window;
  const t = (f) => { try { return f(); } catch (e) { return undefined; } };
  const confirmed = {
    gsap: t(() => w.gsap && (w.gsap.version || true)),
    scrollTrigger: t(() => !!(w.ScrollTrigger || (w.gsap && w.gsap.plugins && w.gsap.plugins.scrollTrigger))),
    scrollTriggerCount: t(() => w.ScrollTrigger && w.ScrollTrigger.getAll().length),
    scrollSmoother: t(() => !!w.ScrollSmoother),
    splitText: t(() => !!w.SplitText),
    lenis: t(() => !!(w.lenis || w.Lenis)),
    locomotive: t(() => !!w.LocomotiveScroll),
    three: t(() => w.THREE && w.THREE.REVISION),
    swiper: t(() => !!w.Swiper),
    lottie: t(() => !!(w.lottie || w.bodymovin)),
    jquery: t(() => w.jQuery && w.jQuery.fn.jquery),
    elementor: t(() => !!w.elementorFrontend),
    webflow: t(() => !!w.Webflow),
    nextjs: t(() => !!w.__NEXT_DATA__),
    nuxt: t(() => !!w.__NUXT__),
    framerMotion: t(() => !!document.querySelector('[data-framer-appear-id],[data-framer-name]')),
  };
  Object.keys(confirmed).forEach((k) => confirmed[k] === undefined && delete confirmed[k]);
  const evidence = {
    generator: t(() => (document.querySelector('meta[name=generator]') || {}).content),
    scripts: [...document.scripts].map((s) => s.src).filter(Boolean),
    stylesheets: [...document.querySelectorAll('link[rel=stylesheet]')].map((l) => l.href),
    inlineScriptCount: [...document.scripts].filter((s) => !s.src).length,
    fontsLoaded: t(() => [...document.fonts].filter((f) => f.status === 'loaded').map((f) => `${f.family} ${f.weight} ${f.style}`)),
    reducedMotionRulesInCSS: t(() => {
      let n = 0;
      for (const sh of document.styleSheets) {
        let rules; try { rules = sh.cssRules; } catch (e) { continue; }
        for (const r of rules) if (r.media && /prefers-reduced-motion/.test(r.media.mediaText)) n++;
      }
      return n;
    }),
    crossOriginSheetsUnreadable: t(() => [...document.styleSheets].filter((sh) => { try { sh.cssRules; return false; } catch (e) { return true; } }).length),
    bodyClasses: document.body.className.slice(0, 300),
  };
  return { url: location.href, title: document.title, confirmed, evidence };
})()
