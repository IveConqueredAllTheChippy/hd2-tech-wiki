---
title: "Bones"
description: "Which nodes animations drive, in which order, and how many at each distance."
type: format
confidence: partly
builds: "2024-02-08 to 2026-12-10"
verified: 2026-12-31
picture: icons/vehicle-parts.svg
sources:
  - "Layout: [Filediver, stingray/bones/bones.go](https://github.com/xypwn/filediver/blob/master/stingray/bones/bones.go)"
  - "Slot clash and bone counts: own measurement across archived builds"
  - "Detail levels: read from the August 2023 build and checked on its 450 files"
---
# Bones

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Bones**{ .infobox-title }

![](../assets/icons/vehicle-parts.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08 to 2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

A `bones` file lists the nodes that animation clips can move. A clip says "track 12", and entry 12 in this list says which node that is.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u32 | Number of bones, n |
| `0x04` | u32 | Number of detail levels, m |
| `0x08` | f32 × m | Limit for each detail level, by how large the unit is on screen |
| then | u32 × n | Bone names (short hashes) |
| then | u32 × m | How many bones move at each detail level |
| then | | The same names as text, each ending with a zero byte |

The text makes these files a good source of [names](hashes.md). Bones are ordered so that a distant model only needs the first ones. The Bile Titan goes from 71 moving bones down to 68, 67, 61, 48 and 39 in an older build.

## Detail levels

- The limits are sizes on the screen as an angle: width of the unit divided by its distance. Nearly all files use 0.25, 0.15, 0.07, 0.04, 0.02 and 0.01.
- A unit out of view gets the last level.
- Bones past the count are **not moved at all**. They keep their last pose. They do not go back to the rest pose.
- Bone 0 is the root and is left out when the pose is written. So are bones without a node of the same name.

!!! warning "Adding your own bones"
    Bones added at the end of the list are the first to freeze, at a distance or off screen. Give all levels the same count, or set the limits to 0.

## Things to know

- **Not every node is a bone.** A [unit](unit.md) can have nodes this file never mentions. They keep their rest pose relative to their parent.
- **A bone may not exist in the unit.** Some lists still name parts removed from the model long ago.
- **Do not mix the two numberings.** If you store matrices by bone number, give nodes outside the list numbers after the last bone. Using the node's own number there makes two nodes write to the same place, and a mesh follows the wrong bone.

## The player skeleton changed

On 2026-12-08 the player's list went from 90 to 91 bones. A new `attach_utility_slot` was added and the order was reshuffled. Clips made for the 90-bone order play wrongly on newer builds. The same patch brought the combat belt with slots for utility items, which is probably what the bone is for. See [Patch by patch](../history/patches.md).

<!-- page-foot:start -->
## Sources

1. Layout: [Filediver, stingray/bones/bones.go](https://github.com/xypwn/filediver/blob/master/stingray/bones/bones.go)
2. Slot clash and bone counts: own measurement across archived builds
3. Detail levels: read from the August 2023 build and checked on its 450 files

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · **Bones** |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
