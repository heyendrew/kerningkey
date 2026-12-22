# KerningKey

[English](README.md) · **Português**

**Uma identidade, todas as peças.** Um design system para o [Claude Code](https://claude.com/claude-code): você pede em português, ele descobre a identidade do projeto, escreve a direção de arte, produz, mede e revisa antes de entregar.


![Carrossel de exemplo renderizado e medido pelo KerningKey](docs/exemplo.png)

## O medidor em ação

O mesmo slide antes e depois, renderizado e medido com as ferramentas deste repositório:

![Slide reprovado por fonte pequena, contraste baixo e palavra órfã, ao lado da versão corrigida e aprovada](docs/demo.png)

## Feito com um comando

```
/kern carrossel de 5 slides pro Instagram de uma padaria fictícia, sobre por que o pão de fermentação natural leva 24 horas
```

![Carrossel de cinco slides de uma padaria fictícia, mostrando as 24 horas de um pão com uma barra de progresso ao longo dos slides](docs/carousel.png)

*Resultado sem edição de uma execução real. Identidade, texto e diagramação são do plugin; o aprovador reprovou duas vezes antes de passar. Levou uns 23 minutos e cerca de 1 milhão de tokens nos subagentes, então leve em conta o limite do seu plano em peças de várias páginas.*

## O que ele faz

- **Diretor de criação.** Um comando só, `/kern`, para site, landing page, carrossel, story, material impresso, referência e revisão.
- **Identidade por projeto.** Os princípios são fixos; cor, fonte e voz são de cada cliente. Ele nunca veste um projeto com a identidade de outro.
- **Carrossel com aprovação de verdade.** Um agente cria, outro aprova ou reprova com medidas, um terceiro corrige. Até 3 rodadas.
- **Medidor.** Contraste no pior pixel do fundo, margens, fonte mínima, sobreposição, corte e **palavra órfã**.
- **Regras de tipografia.** Nenhuma palavra sozinha na linha e, quando couber, título centralizado em losango.
- **Biblioteca que cresce.** Mande o link de um site e ele estuda, pontua e guarda os princípios para os próximos trabalhos.

## Instalar

Dentro do Claude Code:

```
/plugin marketplace add heyendrew/kerningkey
```

```
/plugin install kerningkey@kerningkey
```

Reinicie a sessão e chame `/kern` (ou `/kerningkey:kern`).

## Exemplos

```
/kern landing page para uma clínica de fisioterapia
```

```
/kern carrossel de 7 slides sobre rotina de sono
```

```
/kern flyer A5 com sangria para mandar pra gráfica
```

```
/kern símbolo de logo para uma cafeteria, em SVG
```

```
/kern analise essa referência https://exemplo.com
```

```
/kern critique esta página: https://exemplo.com
```

```
/kern essa tela está com cara de feita por IA
```

## Deixar com o seu jeito

O KerningKey não traz gosto nem ferramenta de ninguém embutidos. Copie o modelo [`PREFERENCIAS.md`](library/design-systems/_modelo/PREFERENCIAS.md) para `~/.kerningkey/preferencias.md` e diga ali qual gerador de imagem você usa, seus ícones, o que você ama e o que você proíbe. Ou peça: `/kern vamos preencher minhas preferências`.

Tudo o que é seu fica em `~/.kerningkey/` (preferências, identidades dos clientes, referências estudadas). Atualizar o plugin não mexe nessa pasta.

## O que vem dentro

| Pasta | Conteúdo |
|---|---|
| `skills/` | O diretor `kern`, `social`, `material`, `referencia` e 15 skills de apoio (vetor, Elementor, frontend, cor, tokens, UX writing, shaders, acabamento de UI…) |
| `agents/` | Criador, aprovador e revisor de peças, pesquisador, analista de animação e auditor de UI |
| `library/` | Princípios, workflows, critérios de aprovação, técnicas, ferramentas e conhecimento de GSAP, motion e UI |

## Requisitos

- Claude Code
- Python 3 (ferramentas e índice da biblioteca) e [Pillow](https://pypi.org/project/pillow/) para o medidor
- Google Chrome, para renderizar e medir as peças (testado no macOS; em outro sistema, aponte `CHROME_PATH`)
- Opcional, para vetor: vtracer, svgo e resvg ([instalação](skills/vetor/SKILL.md))

## Usar as ferramentas sozinhas

HTML para PNG, um arquivo por slide:

```bash
python3 library/tools/render_slides.py library/tools/exemplos/slides-base.html out --width 1080 --height 1350
```

Medir contraste, margens e palavra órfã:

```bash
python3 library/tools/medir_slides.py library/tools/exemplos/slides-base.html --width 1080 --height 1350
```

## Contribuir

Issues e pull requests são bem-vindos, em português ou inglês. Comece pelo [CONTRIBUTING.md](CONTRIBUTING.md) ou pelas tarefas marcadas como [good first issue](https://github.com/heyendrew/kerningkey/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).

## Licença e créditos

O trabalho próprio é [MIT](LICENSE). O KerningKey também reúne skills e conhecimento de gente muito boa, cada um com a sua licença: veja [THIRD_PARTY.md](THIRD_PARTY.md).
