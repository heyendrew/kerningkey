# Contributing to KerningKey

Thanks for being here. Issues and pull requests are welcome, in English or Portuguese. *Pode escrever em português.*

## Good places to start

- Pick a [good first issue](https://github.com/heyendrew/kerningkey/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).
- Run the checker on a design of yours and open an issue if it misses something or flags something that is fine.
- Add a typography or layout technique to `library/techniques/`.
- Translate a skill, a workflow or the checker's messages.

## Set it up

```bash
git clone https://github.com/heyendrew/kerningkey
```

You need Python 3, Pillow and Google Chrome. To check that everything runs:

```bash
python3 kerningkey/library/tools/medir_slides.py kerningkey/library/tools/exemplos/slides-base.html --width 1080 --height 1350
```

To try your changes inside Claude Code, start it with the plugin loaded from your folder:

```bash
claude --plugin-dir ./kerningkey
```

## Pull requests

- One subject per pull request. Small is better.
- Say what you changed, why, and how you checked it. For anything visual, attach a before and after.
- A change to the checker should come with a small HTML file that shows the case it handles.
- Do not add client work, logos, photos or text you do not have the right to share. Third-party material needs an open license and a line in `THIRD_PARTY.md`.
- Taste that is personal (a favorite font, a banned color, a specific image generator) belongs in `~/.kerningkey/preferencias.md`, not in the plugin.
