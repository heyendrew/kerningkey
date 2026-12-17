# Técnica: faixas e palavras gigantes com CSS `animation-timeline: view()`

**Status**: **implementada e testada** em `tests/proto-human/` (progresso do `view()` varia de 0,48 a 1,00 ao rolar; reduced-motion ok). Ideia do estudo do Human Academy (ficha `black-humanacademy-inscricoes`).
**Classe**: Elementor + CSS (HTML widget ou CSS personalizado do contêiner). **Sem JS.**

## Quando usar
Texto grande de fundo ou listas de palavras que devem se mover conforme a seção atravessa a tela. Ótimo para PSI: só `transform`, sem JS.

## Receita
```css
@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .hey-faixa { animation: hey-ida linear both; animation-timeline: view(); animation-range: cover; }
    .hey-faixa--volta { animation-name: hey-volta; }
  }
}
@keyframes hey-ida   { from { transform: translateX(-4%);  } to { transform: translateX(-24%); } }
@keyframes hey-volta { from { transform: translateX(-38%); } to { transform: translateX(-18%); } }
```
Para uma palavra gigante (≈297 px) centralizada que deriva: `from { translateX(calc(-50% + var(--deriva))) } to { translateX(calc(-50% - var(--deriva))) }`; no celular zerar a deriva e reduzir o tamanho para `calc((100vw - margens) / 3.3)`.

## Armadilha medida (26/11/2026)
`overflow:hidden` no contêiner da faixa (ou em qualquer ancestral até a viewport) faz esse elemento virar o "scroller" do `view()`: como ele não rola, **o progresso fica travado em 50%** e nada se mexe. Use **`overflow:clip`**. Diagnóstico: `el.getAnimations()[0].effect.getComputedTiming().progress` não muda ao rolar.

## Checklist
- [ ] Fallback estático legível quando o navegador não suporta (Firefox sem flag).
- [ ] Listas repetidas até passar a largura da viewport + margem dos deslocamentos (24%).
- [ ] Versão própria para ≤ 639 px (menos palavras, tamanho em `vw`).
- [ ] Respeitar `prefers-reduced-motion`.
