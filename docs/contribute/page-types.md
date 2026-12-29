---
title: "Page types and style"
description: "What each kind of page contains, and how to write it."
type: policy
confidence: confirmed
builds: "Not tied to a build"
verified: 2026-12-29
sources:
  - "The rules of this site"
---
# Page types and style

## The top of every file

```yaml
---
title: Fonts
description: One plain sentence that also works as a search result.
type: format
confidence: confirmed
builds: "2026-12-10"
verified: "2026-12-28"
picture: icons/flag.svg
sources:
  - "Own reading of all 22 files"
---
```

The info box, the contents box, the source list and the link box at the end are made from these lines by `python tools/pages.py --write`. If you edit in the browser, leave those parts alone. We update it when we merge.

| Field | Values |
|---|---|
| `type` | `format`, `concept`, `build`, `tool`, `question`, `index`, `policy` |
| `confidence` | `confirmed`, `partly`, `unknown`. See [Confidence and builds](../start/confidence.md) |
| `builds` | Dates of the builds you checked, as year-month-day |
| `verified` | The day somebody last checked the page |
| `sources` | Public links, or "own check" with numbers |
| `picture` | Optional. A file from `docs/assets/icons` or `docs/assets/pictures` for the info box |

## Which type?

| Type | For | Template |
|---|---|---|
| Format | One file type: layout, how to check a reader, what is unknown | `format.md` |
| Concept | Something that crosses several file types | `concept.md` |
| Build | What one update changed | `build.md` |
| Tool | What a tool does and does not do | `tool.md` |
| Question | Something nobody has solved | `open-question.md` |

## Style

- Say the most useful thing in the first two sentences.
- Use plain, short sentences. Many readers are not native speakers.
- Explain a term where it first appears, or link the [glossary](../start/glossary.md).
- Offsets in hex with `0x`. Say what they are counted from.
- Tables for layouts, numbered lists for steps, normal text for the rest.
- Describe the layout in your own words. Do not paste code or data from the game.
- Pictures: draw a diagram, or render the thing the page explains. PNG or JPEG without metadata, below 500 KB. Add one only when it helps the reader.

<!-- page-foot:start -->
<div class="navbox" markdown>

**[Contribute](../contribute/index.md)**{ .navbox-title }

| | |
|---|---|
|  | **Page types** · [Closed topics](../contribute/closed-topics.md) · [Licences and credit](../contribute/licences.md) |

</div>
<!-- page-foot:end -->
