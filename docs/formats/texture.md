---
title: "Textures"
description: "A DDS picture with a 192-byte header and optional streamed levels."
type: format
confidence: confirmed
builds: "2026-12-08"
verified: 2026-12-29
picture: icons/smoke.svg
sources:
  - "Layout: [Filediver, stingray/unit/texture](https://github.com/xypwn/filediver/blob/master/stingray/unit/texture/texture.go)"
  - "Format survey: own check of the headers of all 17,664 textures in build 2026-12-08"
---
# Textures

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Textures**{ .infobox-title }

![](../assets/icons/smoke.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-08 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

A `texture` is an ordinary DDS file behind a 192-byte header. Large mipmap levels can live in the stream part.

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | 12 bytes | Unknown |
| `0x0C` | 15 × 12 bytes | Streamed sections: offset (u32), size (u32), width (u16), height (u16) |
| `0xC0` | | The DDS file |

A section with size 0 is unused.

## Picture formats

Build 2026-12-08 uses 13 formats across 17,664 textures: the block-compressed BC1 to BC7 family plus plain and floating point ones. No format needs anything special.

## What the channels mean

The file does not say. It depends on the slot a material puts the texture in, and slot names help:

| Ending or name | Usual content |
|---|---|
| `_nar` | Normal (red, green), ambient occlusion (blue), roughness (alpha) |
| `_mra` | Metallic, roughness, ambient occlusion |
| `base_color_metal_map` | Colour, with metallic in alpha |
| `material_lut`, `pattern_lut`, `cape_lut` | [Colour tables](../rendering/colour-tables.md): settings, not a picture |
| `id_masks_array` | Which paint slot each part belongs to |

!!! tip "Colour or data?"
    Only base colour, albedo and glow pictures are colours. Load every other one as raw data (Non-Color in Blender), and never blur or resize a colour table.

A texture can have several layers. Skin tones and paint masks use this, and a tool that reads only the first layer will miss them.

<!-- page-foot:start -->
## Sources

1. Layout: [Filediver, stingray/unit/texture](https://github.com/xypwn/filediver/blob/master/stingray/unit/texture/texture.go)
2. Format survey: own check of the headers of all 17,664 textures in build 2026-12-08

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · **Textures** · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
