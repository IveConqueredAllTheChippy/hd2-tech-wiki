---
title: "Placed object roles (geleta)"
description: "One file says what every placed object is for: samples, guards, mines, spawners."
type: format
confidence: partly
builds: "2026-12-10"
verified: 2026-12-29
picture: icons/target.svg
sources:
  - "Own reading of 206,904 rows of build 2026-12-10. Every row belongs to exactly one level or prefab"
  - "Every index is a real unit in 1,152 levels, and the physics number matched the unit in 80,194 of 80,194 rows"
---
# Placed object roles (geleta)

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Placed object roles (geleta)**{ .infobox-title }

![](../assets/icons/target.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

A single `geleta` file sits next to the levels. For each [level](level.md) and [prefab](prefab.md) it lists the placed objects that matter to gameplay, and what they are for. With it a tool can show where samples, guards, mines, pickups and spawners go.

## Row, 68 bytes

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u16 | Number of the object in the level |
| `0x02` | u16 | Flags: which of the values below are used |
| `0x08` | u32 | Layer name (short hash) |

| Flag | Value at | Meaning |
|---|---|---|
| `0x1` | `0x0C` | A name (short hash), for terminals, buttons and objective markers |
| `0x2` | `0x10` | The unit's number in the physics table at the end of the file |
| `0x4` | `0x14` | **Marker kind:** task (a spot for an enemy guard), sample, pickup, mine, spawner, objective_shell, invisible and others |
| `0x10` | `0x1C` | Contact hazard, such as fences and barbed wire |
| `0x20` | `0x20` | `default` on bug clusters, rift spores and hazard plants |
| `0x100` | `0x2C` | A number on big rocks, terminals, spawners and landmarks. Unknown |
| `0x800` | `0x38` | Name of an aim node, such as `gun_base` |
| `0x1000`, `0x2000` | | Sound volumes, sound portals |

After the rows come a table from level to its rows and prefabs, a table from prefab to its rows, a table from unit to physics number, and the prefab lists.

!!! warning "Rows count objects by position"
    A row names an object by its number in the level's unit list. If a tool adds or removes a unit in the middle, every later row points at the wrong object. See [Editing a level safely](../concepts/editing-levels.md).

## Not known

- The number behind flag `0x100`, and a few words in each table entry.

<!-- page-foot:start -->
## Sources

1. Own reading of 206,904 rows of build 2026-12-10. Every row belongs to exactly one level or prefab
2. Every index is a real unit in 1,152 levels, and the physics number matched the unit in 80,194 of 80,194 rows

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · **Placed object roles** |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
