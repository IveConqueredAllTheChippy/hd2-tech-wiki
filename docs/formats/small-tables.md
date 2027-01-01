---
title: "Small helper tables"
description: "Lookup lists for sound names, languages, packages, sound lengths and wind."
type: format
confidence: partly
builds: "2026-12-10"
verified: 2026-12-31
picture: icons/list.svg
sources:
  - "Own reading: each file described here is read to its last byte on build 2026-12-10"
  - "Sound kinds in `wwise_metadata` agree with a second list for all 12,046 events of an older build"
  - "Package list and vector field: read from the August 2023 build. The package list then reads to its last byte on 2026-12-10 too"
---
# Small helper tables

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Small helper tables**{ .infobox-title }

![](../assets/icons/list.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

Several one-off files hold lists that are handy for tools. A **table** here is a u32 number of slots, then the slots. A key of 0 means the slot is empty.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## hash_lookup

Five files share this type, and each has its own layout.

| File | What it holds | Layout |
|---|---|---|
| `eb9b3fc822cf7149` | 4,342 animation events | Table {short hash, number}; u32 count; the short hashes in order |
| `b9ee36888ef19818` | 21,553 sound event names | Table {short hash, Wwise id}; table {Wwise id, short hash}, the exact reverse |
| `c831fb5c73837a7c` | Language packages | u32 languages, u32 slots; per language its short hash (`us`, `fr`, `it`, `es`, `de`, `ms`, `bp`, `jp`, `cn`), then slots {package, translated package} |
| `7056bc19c69f0f07` | Which package holds what | See below |
| `af0a120fab30adaa` | 8,339 system error texts | u32 text size, text; u32 table size; {code, text offset} |

The sound file is the [bridge between the two name schemes](hashes.md#a-bridge-between-the-two-schemes).

!!! warning "Two tables, one behind the other"
    The sound file starts with a u32, 65,536, and then has that many slots of 8 bytes. The second table begins with a u32 of its own. A reader that runs on past the first table is 4 bytes out of step and overwrites good pairs with nonsense. Read the first table and stop.

**Which package holds what,** in the order of the file. Every table here is {full hash, full hash} with free slots:

1. u32 version (3). Six lists of shared packages (u32 count, u64 each): scatter, scenario, region, location group, entity, distant war effects.
2. A table from scenario to package.
3. The regions that exist (u32 count, u64 each), then a table for them with layers.
4. A table for building blocks, with layers. The engine calls them stamps.
5. A table for location groups, with layers.
6. A table for entities, with layers.
7. The end mark `0xDEADBEE7`.

Version 2, in August 2023, had one more part after step 2: the scatter packages of each planet. Its entity table had no layers.

**Layers** hold replacements: u32 count, then {axis, value, slots, table}. One axis is the planet kind (arctic, desert, forest). Another is the enemy side (2, 3, 4). A third, "corporation", is known to the program but used by no file.

## wwise_metadata

One file for effects and one per language. u32 `0x78a3f4a5`, u32 size, then 28 bytes per event:

| Type | Meaning |
|---|---|
| u32 | Wwise id |
| f32 | How far it can be heard, in metres. A huge number means it has no place in the world |
| f32 × 2 | Longest and shortest length in seconds |
| u32 | 0 once, 1 loops, 2 mixed |
| u32 | 1 = not placed in 3D |
| u32 | Flag, 1 on nearly all voice lines. Unknown |

This is the quickest way to list sound lengths without opening a bank.

## wwise_properties

u32 count, the Wwise ids, then 64 bytes per event: two f32 in seconds (2 to 60, probably a repeat limit), a u32 name, four u8, and 12 linked ids. Nearly all rows are empty.

## vector_field

One file, `global_direction`. Two u32 (the second is probably the number of registers), a program size, a parameter count, the program, then parameters {short hash, offset}. The program is a list of steps for a small vector machine with 36 kinds of step. This one has two: add a fixed vector, and end. The vector is the parameter `velocity`, a constant push like wind. [Particle effects](particles.md) can carry programs for the same machine.

## Others

- **otf and ttf:** u32 size, 12 zero bytes, then a normal font file. Cut 16 bytes off and it opens anywhere.
- **mouse_cursor:** u32 width, height, two u32, u32 size, then 32 × 32 pixels of 4 bytes.

<!-- page-foot:start -->
## Sources

1. Own reading: each file described here is read to its last byte on build 2026-12-10
2. Sound kinds in `wwise_metadata` agree with a second list for all 12,046 events of an older build
3. Package list and vector field: read from the August 2023 build. The package list then reads to its last byte on 2026-12-10 too

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · **Small helper tables** |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
