# HD2 Technical Reference

Plain-language notes on how Helldivers 2 stores its models, materials, levels, sounds and menus. For people who write tools or want to understand the files.

**Read it here: https://iveconqueredallthechippy.github.io/hd2-tech-wiki/**

Want to make a mod instead? The community [HD2 Modding Wiki](https://boxofbiscuits97.github.io/HD2-Modding-Wiki/) has the step-by-step guides.

## What makes it different

- Every page says how sure it is, which game build it was checked on, and how.
- Every page lists what is **not** known.
- Wrong claims get corrected in the open, with the history kept.

## Add something

Press the pencil on any page, or [open an issue](https://github.com/IveConqueredAllTheChippy/hd2-tech-wiki/issues/new/choose). [CONTRIBUTING.md](CONTRIBUTING.md) has the short version of the rules.

## Build it yourself

You need Python 3.10 or newer.

```
python -m pip install -r requirements.txt
python -m mkdocs serve
```

Then open http://127.0.0.1:8000/hd2-tech-wiki/. Before you send a change, run `check.cmd` on Windows, or the three commands inside it elsewhere.

| Folder | Holds |
|---|---|
| `docs/` | The pages |
| `templates/` | A starting point for each kind of page |
| `tools/pages.py` | Makes the info, contents, source and link boxes, and the status page |
| `tools/link_preview.py` | Adds the picture and text that a shared link shows |
| `tools/wikicheck/` | Looks for things that must not be published |

## Licence

Text and diagrams: [CC BY-SA 4.0](LICENSE). Code: [GPL-3.0-or-later](LICENSE-CODE). Fonts: [SIL OFL 1.1](docs/assets/fonts/LICENSE-FONTS.txt).

The icons and pictures that show Helldivers 2 (`docs/assets/icons`, `docs/assets/pictures`) belong to the game's owners. They are here only to illustrate and are not under these licences.

A fan project. Not affiliated with or endorsed by Arrowhead Game Studios or Sony Interactive Entertainment.

Pages were written with help from Claude, an AI model by Anthropic, from checks made on real files. If one is wrong, please say so.
