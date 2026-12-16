# Workflow: criação de site / landing page (Web Design)

Para landing de conversão, ler também `landing-page-creation.md`. Implementação em WordPress + Elementor Pro por padrão (ver `implementation-guides/elementor/`).

## Fases (não pule o 1 e o 2)

1. **Briefing**: objetivo de negócio (uma ação que mede sucesso), público, oferta, tom, prova disponível (depoimentos, números, fotos), restrições (prazo, marca existente, copy fornecida, hospedagem). Se o usuário mandou **copy própria, usá-la exatamente** (lição do estúdio). Perguntar só o que falta e muda a decisão, em lote.
2. **Direção de arte** (3–5 frases + tokens iniciais): conceito, paleta com papéis, 2 fontes no máximo, escala tipográfica, grid/espaçamento base, raio, linguagem de movimento. Entregar como proposta aprovável antes de construir. Basear em referências da biblioteca (`query.py`), com o mapa do `frankenstein.md` quando combinar.
3. **Arquitetura da página**: lista de seções com função (o que cada uma resolve para o visitante), ordem, ritmo de densidade/fundo, CTA primário e secundário. Wireframe textual.
4. **Sistema**: tokens em variáveis CSS (`:root`), escala de espaçamento (ex.: 4/8/16/24/40/64/96/128), breakpoints (Elementor: mobile 767, tablet 1024, e os extras se precisar), regras de tipografia fluida (`clamp()`).
5. **Classificação dos efeitos** (cada animação/interação) conforme `effect-classification.md` e orçamento de performance.
6. **Construção**: seguir `build-pipeline.md`. Seção por seção, validando alinhamento e responsivo a cada seção, não só no fim.
7. **Conteúdo e SEO/GEO**: títulos hierárquicos (um H1), meta, schema, alt, textos âncora; performance (imagens WebP com dimensões, fontes com `font-display:swap`, scripts adiados).
8. **Revisão crítica** (`critical-review.md`) e correção.
9. **Entrega e registro**: publicar quando o usuário já autorizou publicar; salvar scripts/IDs/decisões no projeto (e uma memória de projeto); registrar técnicas novas na biblioteca.

## Tamanhos de referência (ajustar à direção)
Container 1140–1280 px · padding de seção 96–128 px desktop, 56–72 mobile · H1 `clamp(2.4rem, 4.2vw, 4rem)` · corpo 16–18 px com 1.6–1.7 de entrelinha · medida de linha 60–75 caracteres.
