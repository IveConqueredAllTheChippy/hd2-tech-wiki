---
title: "Menus (XAML)"
description: "Current menus are readable markup files."
type: format
confidence: partly
builds: "2026-12-10"
verified: 2026-12-28
picture: icons/bridge.svg
sources:
  - "Own reading of the 132 xaml files of build 2026-12-10"
  - "Markup family: [NoesisGUI](https://www.noesisengine.com/)"
---
# Menus (XAML)

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Menus (XAML)**{ .infobox-title }

![](../assets/icons/bridge.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-28 |

</div>
<!-- page-info:end -->

Newer menus ship as readable XAML, the markup Windows desktop apps use. The game draws it with NoesisGUI. Build 2026-12-10 has 132 such files, and 31 of them are whole screens.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## What you can read from them

- Sizes, colours, fonts, spacing and placeholder text.
- The name of every value a screen asks for, written as a path such as `StratagemView.PreviewStratagem.StratagemData.Title`.
- Icons, mostly as vector drawings.

A reference of the form `/testament;component/<path>` means the file `content/ui/<path>`.

## What is not in them

- Which rows a player sees, their progress, and prices. Game code fills those in.
- Live 3D views of weapons and characters.
- Older parts of the interface, which still use a different system.

Some screens in the files are unfinished. A screen being present does not mean players see it.

## Useful for tools

- Vector icons convert cleanly to SVG. The canvas size has to be worked out from the drawing.
- The names are a rich source for [name recovery](hashes.md#good-places-to-find-names).

<!-- page-foot:start -->
## Sources

1. Own reading of the 132 xaml files of build 2026-12-10
2. Markup family: [NoesisGUI](https://www.noesisengine.com/)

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
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · **Menus (XAML)** |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
