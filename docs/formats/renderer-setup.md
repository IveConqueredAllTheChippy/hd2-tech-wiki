---
title: "Renderer setup"
description: "The frame recipe, light settings and shader groups the engine reads at start."
type: format
confidence: partly
builds: "2026-12-10"
verified: 2026-12-31
picture: icons/modules.svg
sources:
  - "Own reading of the three `render_config` files, 33 shader groups and light settings of an older build, every byte accounted for"
  - "Ground numbers: materials and painted levels of build 2026-12-10"
  - "The shading environment layout matches [Filediver](https://github.com/xypwn/filediver/blob/master)'s reader, which opens the current files"
---
# Renderer setup

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Renderer setup**{ .infobox-title }

![](../assets/icons/modules.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

These files describe how a frame is put together, not how one object looks.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## render_config

A readable config file. The one called `rendering/renderer` is the whole frame recipe:

| Part | In the build that was read |
|---|---|
| Render settings with defaults | 152 |
| Render targets with formats and sizes | 243 |
| Layer lists, which set the drawing order | 43 |
| Viewports | 42 |

What the frame does step by step is on [Light, exposure and the frame](../rendering/light-and-frame.md) and [Fog and water](../rendering/fog-and-water.md).

It also holds the quality presets and every full-screen pass with its shader, inputs and outputs. A [material](material.md#the-graphics-part) lists the renderer setups it works with. If the running one is not in that list, the material is skipped.

## shading_environment

Named values for light, fog and exposure, which a level blends between. The array at `0x30` links a value to a material setting: material, setting name, number of the value. It was empty in the files looked at.

`shading_environment_mapping` files say which value drives which shader input.

## shader_library_group

u32 version (123), zeros, a u32 count at `0x10`, then the full hash of each library from `0x18`. The file name of a [shader library](shaders.md) is the hash of its shader name in lower case.

## How the ground picks its layers

Terrain stores one 32-bit value per point:

| Bits | Meaning |
|---|---|
| 0 to 15 | Two weights, one byte each, for the second and third layer |
| 16 to 20, 21 to 25, 26 to 30 | Three layer numbers |
| 31 | No layer here |

A point lies every half metre, and heights use the same grid.

**What the numbers mean.** A ground material carries its number in the setting `material_index`:

| Number | Ground |
|---|---|
| 1 to 7 | Dirt, oil, large pebbles, small pebbles, road, rock, scorched |
| 8 to 10 | Terminids |
| 11 to 13 | Automatons or city |
| 14 to 16 | City |
| 17 to 30 | Different per planet, enemy and mission |
| 31 | Not painted: the planet's own ground |

## Not known

- Whether the counts are the same today. They come from the older build.

<!-- page-foot:start -->
## Sources

1. Own reading of the three `render_config` files, 33 shader groups and light settings of an older build, every byte accounted for
2. Ground numbers: materials and painted levels of build 2026-12-10
3. The shading environment layout matches [Filediver](https://github.com/xypwn/filediver/blob/master)'s reader, which opens the current files

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · **Renderer setup** |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
