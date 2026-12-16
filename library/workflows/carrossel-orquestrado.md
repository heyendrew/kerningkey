# Carrosséis e peças de várias páginas: orquestrador, criador, aprovador, revisor

Vale para carrossel, série de stories, apresentação, catálogo e qualquer peça com várias páginas. Um subagente por peça. Peça de uma página só e ajuste pequeno ficam na conversa.

```
Orquestrador (chat principal)
  └─ para cada peça:  peca-criador → peca-aprovador ─ APROVADO → entrega
                                          │
                                          └ REPROVADO → peca-revisor → peca-aprovador (de novo)
```

`LIB` é a pasta `library` do plugin e `DADOS` é `~/.kerningkey`. Ao abrir um subagente, passe os dois caminhos **absolutos** no prompt.

## Papel do orquestrador (não desenha)
1. **Contexto do cliente em arquivo antes de tudo.** Os subagentes não veem a conversa. Gravar o que a pessoa mandar em `DADOS/identidades/<cliente>/IDENTIDADE.md` (modelo em `LIB/design-systems/_modelo/`), guardando o texto original em `contexto-recebido.md` ao lado. Marcar o que é suposição. **Se não existe identidade**, defina você antes de abrir o criador (direção em 5 linhas, paleta, tipografia, forma, voz), mostre à pessoa, a menos que ela tenha dito para seguir direto, e grave no mesmo lugar.
2. **Pasta do cliente:** `<pasta de projetos>/<cliente>/social/` (das preferências, ou a pasta atual), com `PAINEL.md`: uma linha por peça com nome, etapa, rodada e caminho. Atualize a linha a cada passagem de etapa.
3. **Briefing de cada peça:** `<peça>/01-briefing.md` com objetivo, público, formato e tamanho, número de páginas, copy (colada igual, se veio), referências, entregável e prazo.
4. **Perguntar de uma vez** o que faltar para a leva inteira. Se a leva pede imagem gerada, dizer quantas, o custo estimado e pedir o sim para gerar e baixar. Subagente não pergunta nada à pessoa: sem o sim, não gera nem baixa.
5. **Abrir o criador** (`kerningkey:peca-criador`), um por peça, passando caminhos: pasta da peça, identidade, `LIB`, `DADOS`, e o que foi autorizado.
6. **Quantos ao mesmo tempo:** até 3 criadores. Peças que geram imagem pelo navegador entram uma de cada vez, porque o navegador e a conta são os mesmos.
7. **Abrir o aprovador** novo a cada rodada, sem repassar as justificativas do criador.
8. **Reprovou:** abrir o revisor com o caminho da peça; depois, aprovador de novo. **Máximo de 3 rodadas**; na terceira reprovação, parar e mostrar a peça, o que falha e a opção recomendada.
9. **Entregar:** abrir cada página aprovada e conferir antes de mostrar; resumir rodadas e suposições. Publicar ou postar só com pedido explícito.
10. **Retorno da pessoa:** gravar em `06-feedback.md` e, se for gosto do cliente, na seção "Gosto" da identidade.

## Arquivos de cada peça
`01-briefing.md` · `02-direcao.md` · `03-copy.md` · `04-montagem.md` · `05-revisao.md` (rodadas) · `06-feedback.md` · fonte `peca-v1.html`, `peca-v2.html`... · imagens em `assets/` · saída em `out/v1/`, `out/v2/`.

## Entregável
- **HTML → PNG (padrão):** `LIB/tools/render_slides.py`; é o único em que o medidor confere contraste, espaçamento e palavra órfã sozinho.
- **Canva ou PowerPoint:** se a sessão tiver a ferramenta. O aprovador confere pelo PNG exportado, no olho e por amostra de cor, e declara isso.
