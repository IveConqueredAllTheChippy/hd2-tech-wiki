---
title: "Levels"
description: "Placed units, prefabs, effects and trees, with their layers and overrides."
type: format
confidence: partly
builds: "2026-12-10"
verified: 2026-12-31
picture: icons/battlement.svg
sources:
  - "Layout: [Filediver, stingray/level/level.go](https://github.com/xypwn/filediver/blob/master/stingray/level/level.go)"
  - "Layer table: own check on 1,152 levels of build 2026-12-10"
  - "The other header fields: first worked out on an older build, then checked on the same 1,152 levels. 1,927 levels were written back byte for byte"
  - "Positions compared with Filediver's level export: 1,969 placements, largest difference 0.0000033"
  - "`0x1C`, `0xC4` and `0xC8`: read from the August 2023 build, then checked on the files of 2026-12-10"
---
# Levels

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Levels**{ .infobox-title }

![](../assets/icons/battlement.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

A `level` file lists placed objects: units, prefabs, particle effects and trees. It also says which **layer** each belongs to. The game puts several levels together to make one mission, and the player's ship is a set of levels too.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Header

| Offset | Meaning |
|---|---|
| `0x04`, `0x08` | Number of units, number of extra-data entries |
| `0x0C` | Number of background units. They are the last ones in the unit list |
| `0x10` | Offset of the extra data |
| `0x14` | Light overrides |
| `0x18` | Camera overrides |
| `0x1C`, `0x20` | An empty [unit](unit.md) header: offset, size (always 192). The same in every level. Copy it as it is |
| `0x24`, `0x28` | The level's flow graph and its start values |
| `0x2C`, `0x30` | Trigger boxes: count, offset. 0x50 bytes each, with placement and size |
| `0x34` to `0x40` | Which unit or entity goes into which step of the flow graph |
| `0x44` | Named values for scripts |
| `0x48`, `0x4C` | Particle effects: count, offset |
| `0x50`, `0x54` | Splines: count, offset |
| `0x58`, `0x5C` | Volumes. None in any file looked at |
| `0x6C`, `0x70` | Prefabs: count, offset |
| `0x74` to `0x80` | Prefabs stored inside the level: count, names, placements, contents |
| `0x84` to `0x9C` | Ranges per layer, see below |
| `0xA0`, `0xA4` | Levels inside this level: count, offset. 56 bytes each. Only two levels have one: the ship, which holds both hangars, is the best known |
| `0xAC`, `0xB0` | The level's own entity |
| `0xB4` | Material overrides |
| `0xB8` | Layer table |
| `0xBC` | Trees |
| `0xC0` | Placed [camera shakes](camera-shake.md): which one, position, inner and outer radius |
| `0xC4` | Objects that start broken: count, unit numbers, then a stage for each. 0 = whole, 1 to 3 = more and more destroyed |
| `0xC8` | **Objective links** from one unit to others, such as a terminal to its door. One u32 per unit: 0, or the offset of a count and unit numbers |
| `0xCC`, `0xD0` | Path-finding: the role of a unit's collision (none, volume, cutter), and its layer |
| `0xF0` | Name of the level (full hash) |

Everything here is a u32 except the name.

The unit list starts right after the header, at `0x100`.

## Placed objects

**Unit record, 0x60 bytes:**

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u64 | Id |
| `0x08`, `0x10` | u64 | Name, unit (full hashes) |
| `0x18` | u64 | Material override |
| `0x20` | f32 × 3 | Position |
| `0x2C` | f32 × 4 | Rotation (quaternion) |
| `0x3C` | f32 × 3 | Scale |
| `0x50` | u32 | **Ground mode** |
| `0x54` | f32 × 3 | Up direction |

**Prefab record, 0x48 bytes:** id, [prefab](prefab.md), position at `0x10`, rotation at `0x1C`, scale at `0x2C`, up direction at `0x38`, ground mode at `0x44`.

!!! warning "Mind the ground mode"
    If its first bit is set, the height is counted from the terrain, not from zero. The second bit also tilts the object to the slope. 2,735 of 184,228 units use this. A tool that ignores it puts them at the wrong height.

    On a mission block that brings its own ground, the stored height probably already follows that ground. Adding the ground a second time puts things in the air.

**Extra data** is one offset per unit, 0 for none. It points to a list of named values: whole numbers, floats or text. Upgrade levels, spawn point names and similar tags are stored here.

**Material overrides** are lists of unit number, count, then pairs of slot name (short hash) and material (full hash).

!!! warning "Overrides belong to the placed copy"
    Put an override on the object, not on the shared mesh. Otherwise one repainted copy repaints them all.

**Light overrides** are a count, then the unit's number, the light's name and its values, 112 bytes each.

**Camera overrides** are a count, then the unit's number, the camera's name, far and near distance, projection, and vertical angle in radians.

**Splines** are a name, a number of points and the points. They are Bezier curves, so there are always 3n + 1 points. 151 of the 1,152 levels have some.

What each placed object is *for*, such as a sample or a guard, is in a separate file: [Placed object roles](placed-object-roles.md).

## Layer table

| Data | Meaning |
|---|---|
| u32 | Number of layers, n |
| u32 × n | Layer names (short hashes) |
| u32 × n | Units in each layer |
| u32 × n | Number of the layer's first unit |
| u32 × n | Flags. Set on `Background` only |
| 32 × u32, n times | Tags for each layer (short hashes), filled up with zeros |

The range tables are lists of layer name, first object, and one past the last object. `0x84` = units, `0x88` = effects, `0x8C` = trigger boxes, `0x90` = volumes, `0x94` = prefabs, `0x98` = stored prefabs, `0x9C` = levels.

Checks: `Default` is the first layer in 1,152 of 1,152 levels, and the counts equal the unit ranges in 4,130 of 4,130 cases.

What the layers are for is explained in [Layers and biome tags](../concepts/level-layers.md).

## Trees

A count, then for each kind of tree: its file (full hash), its layer ranges, and one 48-byte record per tree: position, one scale for all axes, rotation, then ground mode and up direction, as for units.

## Not known

- Why every level carries an empty unit header. Probably a placeholder.
- How stored heights and a block's own ground work together. In 194 objects of current blocks the height counts from the block's zero. One old block looks the other way.

<!-- page-foot:start -->
## Sources

1. Layout: [Filediver, stingray/level/level.go](https://github.com/xypwn/filediver/blob/master/stingray/level/level.go)
2. Layer table: own check on 1,152 levels of build 2026-12-10
3. The other header fields: first worked out on an older build, then checked on the same 1,152 levels. 1,927 levels were written back byte for byte
4. Positions compared with Filediver's level export: 1,969 placements, largest difference 0.0000033
5. `0x1C`, `0xC4` and `0xC8`: read from the August 2023 build, then checked on the files of 2026-12-10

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
| Worlds | **Levels** · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
