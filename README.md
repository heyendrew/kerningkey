# KerningKey

**English** · [Português](README.pt-BR.md)

**One identity, every piece.** A design system plugin for [Claude Code](https://claude.com/claude-code). You ask for a landing page, a carousel or a flyer; it finds the project's identity, writes the art direction, builds the piece, measures it and reviews it before handing it over.

Language models are good at producing a layout and bad at noticing that the caption is unreadable or that one word fell alone on the last line. KerningKey gives Claude Code the rules, and a tool that checks them on the rendered result.

![A slide that fails for small type, low contrast and an orphan word, next to the corrected slide that passes](docs/demo.png)

*Both slides were rendered and measured with the tools in this repository.*

## Made with one command

```
/kern 5-slide Instagram carousel for a fictional bakery, on why sourdough takes 24 hours
```

![Five-slide carousel for a fictional bakery, showing the 24 hours of a sourdough loaf with a progress bar across the slides](docs/carousel.png)

*Unedited output of a real run (the prompt was in Portuguese). Identity, copy and layout were made by the plugin; the approver rejected it twice before passing it. It took about 23 minutes and about 1M tokens in subagents, so keep your plan's limits in mind for multi-slide pieces.*

## What it does

- **Creative director.** One command, `/kern`, for websites, landing pages, carousels, stories, print material, reference studies and design critique.
- **Per-project identity.** Principles are fixed. Color, type and voice belong to each client, and one project is never dressed in another's identity.
- **Carousels with a real approval step.** One agent creates, another approves or rejects with measurements, a third one fixes. Up to 3 rounds.
- **A measuring tool.** Contrast against the worst background pixel under each line, margins, minimum font size, overlapping text, clipping and **orphan words**.
- **A reference library that grows.** Give it a link and it studies the site, scores it and keeps the principles for your next project.

## Install

Inside Claude Code:

```
/plugin marketplace add heyendrew/kerningkey
```

```
/plugin install kerningkey@kerningkey
```

Restart the session and call `/kern` (or `/kerningkey:kern`).

KerningKey was built and has been used in Brazilian Portuguese: skills, agents and tool output are in Portuguese. Translating it is welcome, see [Contributing](#contributing).

## Examples

```
/kern landing page for a physiotherapy clinic
```

```
/kern 7-slide carousel about sleep routines
```

```
/kern A5 flyer with bleed, ready for the print shop
```

```
/kern critique this page: https://example.com
```

```
/kern logo symbol for a coffee shop, as SVG
```

## Try the checker on its own

No Claude needed. Render an HTML file to PNG, one file per slide:

```bash
python3 library/tools/render_slides.py library/tools/exemplos/slides-base.html out --width 1080 --height 1350
```

Measure contrast, margins and orphan words. Exits with code 1 if anything fails:

```bash
python3 library/tools/medir_slides.py library/tools/exemplos/slides-base.html --width 1080 --height 1350
```

## Make it yours

KerningKey ships without anyone's taste or tools baked in. Copy [`PREFERENCIAS.md`](library/design-systems/_modelo/PREFERENCIAS.md) to `~/.kerningkey/preferencias.md` and say which image generator you use, which icons, what you love and what you ban.

Everything that is yours lives in `~/.kerningkey/` (preferences, client identities, studied references). Updating the plugin does not touch that folder.

## What's inside

| Folder | Contents |
|---|---|
| `skills/` | The `kern` director, `social`, `material` (print), `referencia` (reference studies) and 15 supporting skills (vector, Elementor, frontend, color, tokens, UX writing, shaders, UI polish and more) |
| `agents/` | Piece creator, approver and reviser, researcher, animation analyst and UI auditor |
| `library/` | Principles, workflows, approval criteria, techniques, tools and knowledge on GSAP, motion and UI |

## Requirements

- Claude Code
- Python 3, plus [Pillow](https://pypi.org/project/pillow/) for the checker
- Google Chrome, to render and measure (tested on macOS; on other systems, set `CHROME_PATH`)
- Optional, for vector work: vtracer, svgo and resvg ([setup](skills/vetor/SKILL.md))

## Contributing

Issues and pull requests are welcome, in English or Portuguese. Start with [CONTRIBUTING.md](CONTRIBUTING.md) or the [good first issues](https://github.com/heyendrew/kerningkey/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).

## License and credits

KerningKey's own work is [MIT](LICENSE). It also bundles skills and knowledge by other people, each under its author's license: see [THIRD_PARTY.md](THIRD_PARTY.md).
