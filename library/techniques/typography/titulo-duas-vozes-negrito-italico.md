# Técnica: título em duas vozes (negrito pesado + itálico leve em cor de acento)

**Status**: baseada na referência `sacre-conta-nao-residente`; **ainda não implementada nem testada** neste estúdio.
**Classe**: nativa + CSS (Elementor: Heading com `<em>` ou `<span>`).

## Ideia
Dentro do mesmo título, separar a frase em duas vozes: a primeira (categoria) em peso **800** e cor principal; a segunda (o que é específico) em **itálico peso 300** com a cor de acento (gradiente sutil). Dá hierarquia sem mudar de tamanho.

## Medidas lidas
H1 72/75,6 px, peso 800, tracking −1,8 px (−0,025 em). Voz 2: mesmo tamanho, itálico, peso 300, gradiente `#c5b8a2 → #ebe3d9 → #c5b8a2` recortado no texto. H2: 60/66 px, peso 700, tracking −1,5 px. Em H2, a voz 2 pode ser a **última palavra** ("Radar de Fluxo *Estrangeiro*") ou a **linha final**.

## Receita
```css
.t2v{font-weight:800;letter-spacing:-.025em;line-height:1.05}
.t2v em{font-style:italic;font-weight:300;padding-right:.1em;
  background:linear-gradient(90deg,#c5b8a2,#ebe3d9 50%,#c5b8a2);-webkit-background-clip:text;background-clip:text;color:transparent}
```
## Checklist
- [ ] Família com itálico real (não itálico simulado).
- [ ] `padding-right` na voz 2 para não cortar a cauda do itálico recortado.
- [ ] Fallback `color` sólido quando `background-clip:text` falha.
- [ ] Contraste da voz 2 sobre o fundo ≥ 3:1 (texto grande); medir.
- [ ] Usar em 1 voz por título, no máximo 1 título por tela (não virar tique).
- [ ] No kit do Elementor, forçar `font-family`/`font-style` com `body.elementor-page h1 em`.
