---
title: "Traces of older plans"
description: "Things in the released files that point to ideas the game dropped or replaced."
type: concept
confidence: partly
builds: "2024-02-08 to 2026-12-10"
verified: 2026-12-29
picture: pictures/old-eagle.jpg
sources:
  - "Own comparison of the plane model in builds 2024-02-08, 2026-02-10 and 2026-12-10, and with an August 2023 build"
  - "Game text of the launch build and of build 2026-12-10"
  - "Sightings: [FandomWire, February 2026](https://fandomwire.com/helldivers-2-players-spotted-mysterious-jets-flying-over-cyberstan/)"
---
# Traces of older plans

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Traces of older plans**{ .infobox-title }

![](../assets/pictures/old-eagle.jpg){ .infobox-photo }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08 to 2026-12-10 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

Released files sometimes keep pieces of older plans. This page lists what is in builds that players received. What we conclude from it is marked as a guess.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## The old Eagle-1

In February 2026 players noticed jets over Cyberstan that did not look like Eagle-1. They are an **earlier Eagle-1**.

<figure class="photo" markdown="span">![A low-poly plane next to the released Eagle-1, from above and from the side](../assets/pictures/old-eagle.jpg)<figcaption>Left: the background plane, still in the current build. Right: Eagle-1 as released.</figcaption></figure>

| Model | Triangles | Width × length |
|---|---|---|
| Background plane, `fx_eagle_meshparticle` | 773 | 21.1 × 18.0 m |
| Eagle-1, August 2023 | 37,292 | 21.2 × 18.1 m |
| Eagle-1 as released | 34,724 | 17.7 × 13.2 m |

The surface of the background plane is typically 7 cm from the old Eagle-1 and 51 cm from the released one. Its mesh data has not changed by a byte since launch. It is used for distant battles, where nobody was meant to look closely.

Guess: nobody rebuilt this small background model when the main one was redesigned.

## Human rebels

The Automatons once had human helpers. The text files still show it.

| Text | Launch | 2026-12-10 |
|---|---|---|
| A mission briefing about seizing satellite towers from "Automaton Sympathizers" | Yes | No |
| Ship TV and news lines about rebels | Yes | Yes |
| A pilot line about "dissidents" | Yes | Yes |

An editor marker named `marker_task_rebel_soldier_guarding` is also still there. A model for a rebel soldier is not in any build we looked at.

Guess: rebels were an enemy idea that was dropped before launch, and the background story stayed.

## Found something similar?

Say which build it is in and how you matched it. Please keep to released builds. See [What we do not publish](../contribute/closed-topics.md).

<!-- page-foot:start -->
## Sources

1. Own comparison of the plane model in builds 2024-02-08, 2026-02-10 and 2026-12-10, and with an August 2023 build
2. Game text of the launch build and of build 2026-12-10
3. Sightings: [FandomWire, February 2026](https://fandomwire.com/helldivers-2-players-spotted-mysterious-jets-flying-over-cyberstan/)

<div class="navbox" markdown>

**[Game versions](../history/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Format changes](../history/format-changes.md) · [Patch by patch](../history/patches.md) · [Ragdolling over time](../history/ragdolls.md) · [File types by count](../history/file-types.md) · [The Backgammon playtest](../history/backgammon.md) · **Traces of older plans** · [Helldivers 1](../history/helldivers-1.md) |

</div>
<!-- page-foot:end -->
