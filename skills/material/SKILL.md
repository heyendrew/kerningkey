---
name: material
description: Cria material gráfico impresso e peças institucionais (panfleto/flyer, cartaz, cartão de visita, folder, convite, banner, papelaria, rótulo, apresentação em PDF) no tamanho exato em milímetros, com sangria e especificação para a gráfica. Use quando o pedido for "crie um panfleto", "cartão de visita", "cartaz", "folder", "convite", "banner", "material para imprimir", "PDF para a gráfica". Posts e stories para redes sociais ficam com design-social.
argument-hint: "<peça> [tamanho] [cliente]"
---

# Design material: peças gráficas e impressas

> **Qualidade antes de velocidade:** fluxo completo, capturas em resolução cheia e comparação com a referência, salvo se a pessoa pedir algo rápido.

Peças que vão ao papel ou a um PDF de apresentação. Para redes sociais use `kerningkey:social`. Esta skill roda **sob o diretor** `kerningkey:kern`.

`LIB = ${CLAUDE_PLUGIN_ROOT}/library` · `DADOS = ~/.kerningkey` (se `LIB` aparecer sem resolver: é a pasta `library` na raiz do plugin KerningKey, dois níveis acima de `skills/<nome>/`). Ferramenta: `LIB/tools/render_pdf.py` (HTML → PDF no tamanho exato, testada em 26/11/2026).

## 0. Marca
Identidade **do projeto em questão** (regra "Princípios fixos, identidade por projeto" do diretor `kern`): o que a pessoa trouxe, `DADOS/identidades/<projeto>/IDENTIDADE.md`, o que o projeto já tem. Nunca a de outro projeto.

## 1. Brief técnico (antes de desenhar)
Peça e **tamanho final**, quantidade, papel e acabamento, prazo, uso (impresso ou só tela), gráfica e perfil de cor (se houver), o que a pessoa lê e faz depois (ligar, escanear, ir ao local).

| Peça | Tamanho final (mm) |
|---|---|
| Cartão de visita | 90×50 |
| Flyer A6 / A5 | 105×148 / 148×210 |
| Folha A4 / cartaz A3 | 210×297 / 297×420 |
| Convite | 100×140 (ou o que a gráfica pedir) |
| Banner, lona, adesivo | sob medida, **confirme com a gráfica** |

## 2. Regras de impressão (medidas de partida)
- **Sangria 3 mm** (confirme com a gráfica) e **margem de segurança 5 mm** da linha de corte. Fundo pinta até a borda da página com sangria; texto e logo ficam dentro da margem. Nada importante na dobra.
- Texto: corpo ≥ 8 pt, título ≥ 24 pt, contato legível. Contraste ≥ 4,5:1.
- Imagens a **300 dpi no tamanho final** (banner e lona: a distância define, 100–150 dpi costuma bastar; confirme).
- **QR code**: pelo menos 20×20 mm, escuro sobre claro, com borda livre; **escaneie o PDF** antes de entregar.
- Hierarquia por distância de leitura (mão, braço, 1 metro). Um ponto focal, uma ação.

## 3. Produção (escolha a rota)
- **A. HTML → PDF (padrão).** Um `.page` com o tamanho da página (final + 2×sangria) em `mm`, fundo até a borda. Ponto de partida testado: `LIB/tools/exemplos/flyer-a5-base.html` (A5 + 3 mm de sangria). Render:
  `python3 -I LIB/tools/render_pdf.py <arquivo.html> <saida.pdf> --size 148x210 --bleed 3`
  A ferramenta injeta `@page` e confere a MediaBox do PDF. Várias páginas: uma `.page` por página com `page-break-after: always`.
- **B. Canvas Design (artefato nativo)** para explorar variações e mostrar artboards; exporte e refine em HTML.
- **C. Canva** quando o cliente tem modelos ou edita depois (conector de Canva; carregue as ferramentas com `ToolSearch`).
- **D. Apresentação**: artefato Slides nativo (baixa como .pptx ou PDF) ou as skills `pptx` e `pdf`. Documento: `docx`.
- Imagem por IA só para fundo ou objeto, conforme `LIB/implementation-guides/imagens.md`. Texto sempre tipografado.

## 4. Limites que você deve dizer ao usuário
- O PDF sai em **RGB**, sem conversão **CMYK** nem perfil ICC, e **sem marcas de corte**. A conversão e a prova de cor dependem do perfil da gráfica (**ainda não definido**: pendência registrada em `papelprint-photocraft-analise`). Peça prova impressa em tiragem maior.
- `box-shadow` e filtros viram quadro cinza em PDF do Chrome: **asse em PNG** antes de usar.
- Fontes ficam embutidas no PDF: só use fontes com licença que permita (a Coconat da marca é só para logo; não distribua arquivo de fonte).

## 5. Revisão (medir, não presumir)
- MediaBox lida pela ferramenta = tamanho final + 2×sangria.
- Fundo sangra até a borda; nada essencial a menos de 5 mm do corte.
- Resolução das imagens, fontes e licenças, contraste, QR escaneado.
- Nome, telefone, e-mail, endereço e preços conferidos letra a letra contra o que a pessoa passou; pt-BR correto.
- Abra o PDF (renderize a página em PNG com `sips -s format png arquivo.pdf --out prova.png` e olhe) antes de entregar.
- `LIB/workflows/critical-review.md` adaptado a peças; corrija o que ficar abaixo de 7.

## 6. Entrega
`<projeto>/material/`: **PDF para a gráfica (com sangria)**, **prova sem sangria** (PNG ou PDF), HTML fonte e uma nota de especificação (tamanho, sangria, papel, acabamento, fontes usadas, o que falta, como o cliente deve pedir a impressão). **Enviar à gráfica, pagar ou pedir impressão são ações do usuário**, nunca suas. Técnica nova → `DADOS/techniques/`; depois `python3 -I LIB/query.py reindex`.

