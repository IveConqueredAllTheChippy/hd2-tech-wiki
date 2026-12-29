---
title: "Start here"
description: "What you need to know before reading a format page."
type: index
confidence: confirmed
builds: "all"
verified: 2026-12-29
sources:
  - "Every linked page lists its own"
---
# Start here

Helldivers 2 runs on a heavily changed version of the Stingray engine, which began as Bitsquid and was later sold by Autodesk. Public Stingray documentation explains the ideas well. It rarely matches the byte layouts, because Arrowhead has changed them over the years.

## Read these first

1. [How sure are we?](confidence.md) explains the box at the top of every page.
2. [Glossary](glossary.md) has the words used here, one line each.
3. [Names and hashes](../formats/hashes.md) and [Archives](../formats/archives.md) are behind everything else.
4. [Traps for tool writers](../concepts/traps.md) lists mistakes that have cost people days.

## Conventions

- All numbers in files are little endian unless a page says otherwise.
- Offsets are hexadecimal and count from the start of the file or structure named above the table.
- `u8`, `u16`, `u32` and `u64` are unsigned whole numbers. `f16` and `f32` are floating point numbers.
- "Full hash" is 64 bits. "Short hash" is the upper 32 bits of the same function. Some tools call it a thin hash.
- World axes in level files: z is up, and units are metres.
- A build is named by its date on Steam's main branch, such as 2026-12-10.

<!-- page-foot:start -->
<div class="navbox" markdown>

**Start here**{ .navbox-title }

| | |
|---|---|
|  | [How sure are we?](../start/confidence.md) · [Glossary](../start/glossary.md) · [Tools](../start/tools.md) · [Hash calculator](../start/hash-calculator.md) · [Status of every page](../start/status.md) |

</div>
<!-- page-foot:end -->
