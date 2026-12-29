---
title: "Texture atlases"
description: "Many small pictures in one texture."
type: format
confidence: confirmed
builds: "2026-12-10"
verified: 2026-12-28
picture: icons/list.svg
sources:
  - "Own reading of all 3 files in build 2026-12-10"
---
# Texture atlases

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Texture atlases**{ .infobox-title }

![](../assets/icons/list.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-28 |

</div>
<!-- page-info:end -->

A `texture_atlas` says where each small picture sits inside a big texture.

It starts with a u32 count, then 40 bytes per picture:

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u64 | Picture (full hash) |
| `0x08` | u64 | Atlas texture (full hash) |
| `0x10`, `0x14` | u32 | Width and height in pixels |
| `0x18`, `0x1C` | f32 | Left and top, as a fraction of the atlas |
| `0x20`, `0x24` | f32 | Width and height, as a fraction of the atlas |

**How to check a reader:** divide the pixel width by its fraction. The result is the atlas size, and it should be a power of two for every picture.

<!-- page-foot:start -->
## Sources

1. Own reading of all 3 files in build 2026-12-10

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
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · **Texture atlases** · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
