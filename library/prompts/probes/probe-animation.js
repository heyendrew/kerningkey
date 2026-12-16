// Sonda: animações em andamento e declaradas. Rodar em vários pontos do scroll (topo, meio, fim).
// Retorna só o que o runtime confirma; interpretar com os rótulos Confirmado / Evidência / Hipótese.
(() => {
  const w = window; const t = (f, d) => { try { return f(); } catch (e) { return d; } };
  const brief = (el) => el ? `${el.tagName.toLowerCase()}${el.id ? '#' + el.id : ''}${el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : ''}` : null;
  const webAnims = t(() => document.getAnimations().map((a) => ({ target: brief(a.effect && a.effect.target), type: a.constructor.name, name: a.animationName || a.transitionProperty, state: a.playState, duration: a.effect && a.effect.getTiming().duration, easing: a.effect && a.effect.getTiming().easing })).slice(0, 25), []);
  const gsapTweens = t(() => w.gsap.globalTimeline.getChildren(true, true, true).slice(0, 25).map((tw) => ({
    targets: (tw.targets ? tw.targets() : []).slice(0, 2).map(brief), duration: +(tw.duration() || 0).toFixed(2), ease: tw.vars && (typeof tw.vars.ease === 'string' ? tw.vars.ease : 'fn'),
    props: Object.keys(tw.vars || {}).filter((k) => !['ease', 'duration', 'delay', 'scrollTrigger', 'stagger', 'onComplete', 'onUpdate'].includes(k)).slice(0, 6),
    stagger: tw.vars && tw.vars.stagger !== undefined ? tw.vars.stagger : undefined,
  })), null);
  const triggers = t(() => w.ScrollTrigger.getAll().slice(0, 30).map((s) => ({ trigger: brief(s.trigger), start: s.vars.start, end: s.vars.end, scrub: s.vars.scrub, pin: !!s.vars.pin, toggleActions: s.vars.toggleActions, progress: +s.progress.toFixed(2) })), null);
  // transições/animações declaradas em elementos visíveis
  const declared = {}; let willChange = 0, transform3d = 0;
  for (const el of document.querySelectorAll('body *')) {
    const cs = getComputedStyle(el);
    if (cs.transitionDuration !== '0s' && cs.transitionProperty !== 'none') { const k = `${cs.transitionProperty.slice(0, 40)} | ${cs.transitionDuration.split(',')[0]} | ${cs.transitionTimingFunction.split(',')[0].slice(0, 30)}`; declared[k] = (declared[k] || 0) + 1; }
    if (cs.animationName !== 'none') { const k = `@${cs.animationName} | ${cs.animationDuration} | ${cs.animationIterationCount}`; declared[k] = (declared[k] || 0) + 1; }
    if (cs.willChange !== 'auto') willChange++;
    if (/matrix3d|translate3d/.test(cs.transform)) transform3d++;
  }
  const keyframes = t(() => { const n = []; for (const sh of document.styleSheets) { let r; try { r = sh.cssRules; } catch (e) { continue; } for (const x of r) if (x.type === CSSRule.KEYFRAMES_RULE) n.push(x.name); } return n.slice(0, 30); }, []);
  const scrollDriven = t(() => { let n = 0; for (const sh of document.styleSheets) { let r; try { r = sh.cssRules; } catch (e) { continue; } for (const x of r) if (x.cssText && /animation-timeline|view-timeline|scroll-timeline/.test(x.cssText)) n++; } return n; }, 0);
  const customCursor = !!document.querySelector('[class*=cursor i],[id*=cursor i]');
  const smoothScroll = t(() => getComputedStyle(document.documentElement).scrollBehavior, undefined);
  const lenisRoot = !!document.documentElement.classList.contains('lenis');
  return { scrollY: Math.round(scrollY), webAnimationsRunning: webAnims, gsapTweens, scrollTriggers: triggers, declaredTransitions: Object.entries(declared).sort((a, b) => b[1] - a[1]).slice(0, 15), keyframes, scrollDrivenCssRules: scrollDriven, willChangeCount: willChange, transform3dCount: transform3d, customCursorElement: customCursor, cssScrollBehavior: smoothScroll, lenisClassOnHtml: lenisRoot };
})()
