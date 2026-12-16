# Rubrica de pontuação (0–10)

Sete critérios independentes. **Toda nota leva uma justificativa de 1–2 frases com evidência** (o que foi visto/medido). Sem justificativa, a nota não entra na ficha.

## Regras

1. **Qualidade ≠ viabilidade.** Os seis primeiros critérios medem o que o site é. `elementor` mede o quão fiel dá para reproduzir no Elementor Pro (ver `implementation-guides/elementor/effect-classification.md`).
2. **Só pontuo o que observei.** Animação sem ter visto a página em movimento: `null` (n/a), nunca chute. Responsividade sem abrir em pelo menos 390 px e 1440 px: máximo 6 e `confidence: low`.
3. **Notas 9–10 são raras.** Um 10 significa "referência de mercado que ensino para os outros". Se tudo é 8+, a escala está inflada: recalibre contra as âncoras.
4. **Confiança** por ficha: `high` (visto em movimento, 2+ viewports, DOM inspecionado), `medium` (viu parte), `low` (só estático ou bloqueado).
5. **Média não é calculada para ranquear**: ranquear sempre por critério (ex.: "melhores Heroes" = nota de composição + componente hero). Média só como resumo.

## Âncoras

| Nota | Significado geral |
|---|---|
| 2 | Falhas visíveis. Parece template quebrado. |
| 4 | Funcional mas genérico. Sem decisões autorais. |
| 6 | Correto e limpo. Poucas decisões memoráveis. |
| 8 | Forte e consistente. Decisões claras, bons microdetalhes. |
| 10 | Referência. Cada detalhe parece decidido. |

## Critérios

**art_direction**: coerência de linguagem visual, paleta, contraste, imagem, textura, personalidade. 8 = identidade reconhecível em 3 segundos e aplicada em tudo. 4 = paleta e fotos de banco sem conceito.

**composition**: grid, alinhamento, espaçamento, proporção, uso de vazio, ritmo entre seções. 8 = alinhamentos medidos batem, ritmo vertical consistente, vazio usado como ferramenta. 4 = alinhamentos aproximados, espaços variam sem lógica.

**typography**: escala, hierarquia, contraste de peso/tamanho, entrelinha, medida de linha, pares de fonte. 8 = escala clara com no máximo 2 famílias e hierarquia legível sem cor. 4 = tamanhos aleatórios, tudo bold.

**animation**: propósito, timing, easing, coerência, fluidez, respeito a `prefers-reduced-motion`. 8 = movimento guia a leitura, durações coerentes, sem jank, reduz com preferência do usuário. 4 = fade-in em tudo. `null` se não observada.

**ux_ui**: clareza da mensagem, navegação, fluxo de leitura, CTAs, estados de interação, acessibilidade básica (contraste, foco, alvos de toque). 8 = o próximo passo é sempre óbvio. 4 = CTA competindo com 3 outros.

**responsive**: comportamento real em 390 / 768 / 1440 px: reflow, tipografia fluida, menu, imagens, toque. 8 = decisões específicas por breakpoint, não só empilhar. 4 = desktop encolhido.

**elementor**: fidelidade alcançável no Elementor Pro (containers Flexbox/Grid, CSS custom, HTML widget, JS). 10 = tudo nativo. 8 = nativo + CSS. 6 = precisa JS leve. 4 = biblioteca externa pesada ou lógica por scroll complexa. 2 = só desenvolvimento personalizado fora do Elementor.

## Formato na ficha (frontmatter)

```yaml
scores: {art_direction: 8, composition: 7, typography: 7, animation: null, ux_ui: 8, responsive: 6, elementor: 7}
confidence: medium
```

E, no corpo, a tabela `| Critério | Nota | Justificativa |`.
