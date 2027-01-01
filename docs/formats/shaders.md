---
title: "Shader containers"
description: "Programs, conditions, passes and render states around compiled Direct3D shaders."
type: format
confidence: confirmed
builds: "2026-12-10"
verified: 2026-12-31
picture: icons/orbital-laser.svg
sources:
  - "Own reading of all 542 base shaders and 912 shader libraries of build 2026-12-10, every file to its last byte"
---
# Shader containers

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Shader containers**{ .infobox-title }

![](../assets/icons/orbital-laser.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

Compiled shaders sit in the graphics part of base [materials](material.md) and `shader_library` files, in the same structure. Around the DXBC code are tables that name its textures and settings, choose a version, and set blending and culling.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Structure

| Block | Holds |
|---|---|
| Descriptions | For each version: its bindings, parameters and passes |
| Conditions | Small expressions that choose a description |
| Programs | The compiled stages, samplers and render states |

A `shader_library` has the number 4 as its main part. Its graphics part starts with a 0x88-byte header: the lists of descriptions (`0x00`), conditions (`0x10`) and programs (`0x28`).

Inside, a "list" is a u64 that is 0 in the file plus a u32 count. The data follows later, aligned to 8, in the order of the counts.

!!! warning "Follow the counts"
    Do not search for zeros or -1 to find where a list ends. It works on some files by luck and fails on others with "not a DXBC file".

## Description, 0x58 bytes

| Offset | Meaning |
|---|---|
| `0x00` | Id |
| `0x08` | Bindings, 12 bytes each: name (short hash), kind, offset. Kinds: 0 to 3 constant buffer, 4 texture, 7 compute output |
| `0x18` | Size of the parameter block |
| `0x20` | Constant buffers, 24 bytes each |
| `0x48` | Passes, 0x410 bytes each. A pass starts with the name of its layer, such as `gbuffer`, `emissive` or `transparent` |

## Program, 0x220 bytes

| Offset | Meaning |
|---|---|
| `0x00` | Render states |
| `0x10` | Samplers |
| `0x20` | Six stages of 0x50 bytes: vertex, domain, hull, geometry, pixel, compute |

A stage has the code size at `0x08`, a shader id at `0x0C`, and counts at `0x18` (constant buffers), `0x28` (textures), `0x38` (compute outputs) and `0x48` (samplers). Its data is the code, a u32 id, then those four lists.

!!! warning "Repeated shaders are stored once"
    If a stage's id and size already appeared earlier in the file, no code follows, only the id and the lists. 443 of the 542 base shaders do this. A reader that expects code there loses its place.

## Render states

Each is an id, a kind (0 = fixed value, 1 = taken from a setting) and a value. Values are Direct3D 11's own numbers.

| Id | State |
|---|---|
| 0, 1, 2 | Fill, cull, front winding |
| 3 to 5 | Depth bias |
| 10, 11, 12 | Depth test, depth write, depth comparison |
| 13 to 24 | Stencil |
| 28 | Alpha to coverage |
| 30 + n | Blending on, render target n (0 to 7) |
| 38 + n, 46 + n, 54 + n | Source factor, destination factor, operation |
| 62 + n | Separate alpha blending |
| 70 + n, 78 + n, 86 + n | The same three for alpha |
| 94 + n | Write mask |

Depth comparison is usually "greater or equal", so the depth buffer is reversed.

Judge a material by its main drawing pass. One material has many passes, and helper passes such as the selection outline have blending of their own.

## Samplers

A sampler also has settings in the same form. Number **13** means that the texture with the same name is read through its second view, which is probably the one for colour (sRGB). So 13 marks a colour picture. This was read in the August 2023 build.

## Names are gone from the code

None of the 16,592 shaders in these materials keep texture or setting names inside the compiled code. The tables beside the code still list every one as a short hash with its position, so known names can be matched back.

<!-- page-foot:start -->
## Sources

1. Own reading of all 542 base shaders and 912 shader libraries of build 2026-12-10, every file to its last byte

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · **Shader containers** · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
