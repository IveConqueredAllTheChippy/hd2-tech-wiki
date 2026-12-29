---
title: "How sure are we?"
description: "What the status box on each page means."
type: policy
confidence: confirmed
builds: "all"
verified: 2026-12-29
sources:
  - "Site policy"
---
# How sure are we?

Every page starts with a box that says how sure it is, which builds were checked, when, and where the information came from.

| Status | Meaning |
|---|---|
| **Confirmed** | Read from real files and checked in a way that could have failed, on the builds listed |
| **Partly confirmed** | The main layout holds, but some fields are guesses or only a few files were checked |
| **Not solved** | An open question, with what has been tried |

## What counts as a check

Parsing without an error is weak evidence. These are stronger:

- **Every byte is accounted for.** The reader ends exactly where the file ends.
- **An independent number agrees.** Corner points of a convex hull lie on its own planes, or a texture atlas works out to a power of two.
- **Two routes give the same answer.** A formula written from scratch gives the same pixels as the game's own shader.
- **It could have failed.** "632 of 632 files" means something when a wrong layout would break most of them.

Looking right in a preview is a hint. It is not proof, and pages say so when it is all there is.

## Old pages

An update can break any page. If a page lists only older builds, treat its offsets as a starting point. Checking an old page against a newer build and updating the box is one of the most useful things you can contribute.

<!-- page-foot:start -->
<div class="navbox" markdown>

**[Start here](../start/index.md)**{ .navbox-title }

| | |
|---|---|
|  | **How sure are we?** · [Glossary](../start/glossary.md) · [Tools](../start/tools.md) · [Hash calculator](../start/hash-calculator.md) · [Status of every page](../start/status.md) |

</div>
<!-- page-foot:end -->
