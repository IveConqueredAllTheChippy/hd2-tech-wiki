---
title: Hash calculator
description: Turn a name into the hashes Helldivers 2 uses.
type: tool
confidence: confirmed
builds: all
verified: 2026-12-29
picture: icons/target.svg
sources:
  - "Hash function: [Filediver, stingray/hash.go](https://github.com/xypwn/filediver/blob/master/stingray/hash.go)"
---
# Hash calculator

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Hash calculator**{ .infobox-title }

![](../assets/icons/target.svg){ .infobox-icon }

| | |
|---|---|
| Type | Tool |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | all |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

Type one name per line. Everything is computed in your browser; nothing is sent anywhere.

<div class="hash-calc" markdown="0">
<label for="hash-input">Names</label>
<textarea id="hash-input" spellcheck="false" autocomplete="off">unit
content/fac_helldivers/capes/medium_cape</textarea>
<div class="out">
<table>
<thead><tr><th>Name</th><th>Full hash</th><th>As bytes in a file</th><th>Short hash</th><th>Wwise id</th></tr></thead>
<tbody id="hash-output"></tbody>
</table>
</div>
<noscript>This page needs JavaScript. The function is described on the Names and hashes page.</noscript>
</div>

| Column | Used for |
|---|---|
| Full hash | File names and file types |
| As bytes in a file | The same number in the order a hex editor shows it (little endian) |
| Short hash | Bones, material slots, layers, tags and most other names inside a file |
| Wwise id | Sound events and other Wwise names. Letters are made lower case first |

Case matters for the first three. Game paths are lower case, use forward slashes and leave out the file extension.
See [Names and hashes](../formats/hashes.md) for how each one works.

<!-- page-foot:start -->
## Sources

1. Hash function: [Filediver, stingray/hash.go](https://github.com/xypwn/filediver/blob/master/stingray/hash.go)

<div class="navbox" markdown>

**[Start here](../start/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [How sure are we?](../start/confidence.md) · [Glossary](../start/glossary.md) · [Tools](../start/tools.md) · **Hash calculator** · [Status of every page](../start/status.md) |

</div>
<!-- page-foot:end -->
