# Critérios de aprovação de carrosséis e peças de várias páginas

Usado pelo `peca-aprovador`. O veredito é um só: **APROVADO** ou **REPROVADO**. Um item que falhe, em qualquer página, reprova. Critérios extras de quem usa ficam em `~/.kerningkey/preferencias.md`; os do cliente, na identidade dele. Os dois valem junto com os daqui.

## A. Critérios principais
| # | Critério | Passa quando | Como conferir |
|---|---|---|---|
| A1 | Contraste | texto normal ≥ 4,5:1 e texto grande ≥ 3:1, no pior ponto do fundo | `tools/medir_slides.py` |
| A2 | Espaçamento | margens respeitadas, mesma margem na série, espaçamentos em múltiplos de 4, espaço menor dentro do grupo e maior entre grupos | medidor para as margens; vãos, ver nota abaixo |
| A3 | Identidade do cliente | só cores, fontes e logo da identidade; voz e vetos respeitados; nada reprovado antes na seção "Gosto" | `IDENTIDADE.md` + cores e fontes listadas pelo medidor |
| A4 | Sem palavra órfã | nenhuma linha com uma palavra só; exceto título composto em 3 linhas ou mais (PRINCIPIOS 2b) | medidor + olhar cada página |

**Vãos (A2):** o medidor só avisa sobre `margin`, `padding` e `gap` do CSS; ele **não mede** a distância entre elementos com `position: absolute`. Meça esses vãos você, de borda a borda (no navegador com `getBoundingClientRect` ou nos pixels do PNG), **todos, em todas as páginas, na primeira rodada**, e reporte todos de uma vez.

**Palavra órfã (A4):** vale para texto que quebrou em mais de uma linha. Rótulo ou botão que é uma palavra só ("deslize") não conta.

"Texto grande" é o que chega a 24 px (ou 19 px em negrito) na tela do celular: em peça de 1080 de largura, a partir de 66 px, ou 52 px em negrito.

## B. Critérios complementares
| # | Critério | Passa quando |
|---|---|---|
| B1 | Leitura | nenhum texto abaixo de 28 px; capa entendida a 320 px de largura |
| B2 | Integridade | nada cortado, vazando ou sobreposto; tamanho final exato |
| B3 | Texto | copy fornecida igual, letra por letra; português correto; nomes, @ e telefones conferidos; nenhuma promessa ou número sem fonte; horários, somas e durações batem entre si |
| B4 | Série | elementos fixos na mesma posição; páginas parecem da mesma peça sem repetir o mesmo desenho |
| B5 | Imagem | sem texto gerado, sem defeito de geração, ligada a um fato da marca |
| B6 | Setor regulado | norma do setor conferida (ex.: publicidade médica) ou marcada como não verificada |

## C. Saída (acrescentar em `05-revisao.md`)
```
## Rodada N: APROVADO | REPROVADO
Medidor: <comando e resultado>
A1 passa/falha · A2 ... A4 · B1 ... B6
Falhas (uma linha cada): [critério] página X · o que está errado · medida observada · o que precisa ficar verdadeiro
Observações que não reprovam:
Não verificado:
```
O aprovador aponta o resultado esperado, não redesenha a peça.
