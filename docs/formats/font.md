---
title: "Fonts"
description: "The engine's picture fonts: character table and kerning."
type: format
confidence: confirmed
builds: "2026-12-10"
verified: 2026-12-29
picture: icons/warbond.svg
sources:
  - "Own reading of all 22 font files in build 2026-12-10, every byte accounted for"
---
# Fonts

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Fonts**{ .infobox-title }

![](../assets/icons/warbond.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

A `font` is a table of characters that points into a picture. The game also ships ordinary `ttf` and `otf` files, which any font program opens.

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u64 | Name |
| `0x08` | f32 | Size |
| `0x0C` | f32 | Line height |
| `0x10` | f32 | From the top of a line to its base line. 0 in most fonts |
| `0x14`, `0x18` | f32 | 1 / picture width, 1 / picture height |
| `0x44` | u32 | Number of characters, n |
| `0x48` | u32 | Offset of the character table |
| `0x4C` | u32 | Number of kerning pairs, k |
| `0x50` | u32 | Offset of the kerning table |

**Character table:** n Unicode numbers (u32), then n records of seven f32: x, y, width and height in the picture, x offset, y offset, and advance.

**Kerning table:** k left characters (u32), then k right characters (u32), then k distances (f32).

The floats from `0x1C` to `0x40` are not named. Some are spacing.

## Finding the picture

The font does not say which picture it uses. Try these, and check that the size matches the one in the font. This finds the picture of all 22 fonts.

1. The texture with the same name.
2. The texture in the material with the same name.
3. The texture `<name>_msdf`, with the language ending if there is one.

`_msdf` pictures are distance fields. The middle value of red, green and blue is the letter, and alpha is the plain distance. That keeps text sharp at any size.

<!-- page-foot:start -->
## Sources

1. Own reading of all 22 font files in build 2026-12-10, every byte accounted for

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
| Interface | **Fonts** · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
