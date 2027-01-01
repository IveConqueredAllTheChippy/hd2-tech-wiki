---
title: "Rebuilding materials in Blender"
description: "Settings and rules that decide whether a rebuilt material looks right."
type: concept
confidence: partly
builds: "2026-12-10"
verified: 2027-01-01
picture: icons/engineering.svg
sources:
  - "The Super Destroyer rebuilt in Blender: 1,823 models, positions within 0.0000033 of Filediver's export"
  - "Recipes on the pages linked below"
---
# Rebuilding materials in Blender

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Rebuilding materials in Blender**{ .infobox-title }

![](../assets/icons/engineering.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2027-01-01 |

</div>
<!-- page-info:end -->

Leave the game's lighting out and give the Principled BSDF the right inputs. Lighting, bloom, tone mapping, fog and wetness belong to the game's renderer.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## One node group per base shader

A material usually takes its shader from a parent (its [base material](../formats/material.md)) and only fills in textures and numbers. So build one node group per base shader, with the textures and settings as inputs. Every material on that shader can then reuse it.

## Rules that decide if it looks right

1. **Divide vertex colours by 255** if they come out as 0 to 255. Shaders expect 0 to 1. The wrong scale turns tinted floors white.
2. **Load tables and data as Non-Color.** That covers colour tables, masks, normals, roughness and decal sheets.
3. **Mix colour tables first, convert to linear last.** See [Colour tables](../rendering/colour-tables.md).
4. **Read tables with Closest,** never Linear. Smoothing blends neighbouring paint slots.
5. **Do not flip green in normals.** Rebuild blue as √(1 - x² - y²).
6. **Put material swaps on the object,** not on the mesh. In a [level](../formats/level.md) many copies share one mesh.
7. **Collect materials from the swaps too.** About 40 of the ship's materials appear only there.
8. **Hide helper meshes:** shadow, collision and marker materials. See [Prop materials](props.md#hide-these-first).

## Drawing modes

| The shader does | In Blender |
|---|---|
| Hides back faces | Backface Culling on |
| Shows both sides | Backface Culling off |
| Opaque | Render method Dithered |
| Normal see-through blending | Alpha into the Principled BSDF, render method Blended |
| Adds light | Emission and Transparent joined with an Add Shader, render method Blended |
| Cuts pixels away | Alpha through a Greater Than node |

One material holds many passes. Judge it by its main pass: outline and wireframe passes have settings of their own.

## Known limits

- Light and glow strength have to be set by eye.
- Clear coat and rainbow sheen can be rebuilt: see [Colour tables](colour-tables.md#clear-coat).
- Screens and holograms get their pictures from the running game.
- Skin and hair match Principled inputs only roughly.

<!-- page-foot:start -->
## Sources

1. The Super Destroyer rebuilt in Blender: 1,823 models, positions within 0.0000033 of Filediver's export
2. Recipes on the pages linked below

<div class="navbox" markdown>

**[Rendering](../rendering/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Colour tables](../rendering/colour-tables.md) · [Camo and patterns](../rendering/camo-and-patterns.md) · [Markings and dirt](../rendering/markings-and-dirt.md) · [Capes](../rendering/capes.md) · [Skin tones](../rendering/skin.md) · [Prop materials](../rendering/props.md) · [Rocks, plants and ground](../rendering/world.md) · [Effect materials](../rendering/effects.md) · [Skies and shields](../rendering/skies-and-shields.md) · [Light, exposure and the frame](../rendering/light-and-frame.md) · [Fog and water](../rendering/fog-and-water.md) · [Planets](../rendering/planets.md) · [The war table](../rendering/war-table.md) · **Rebuilding materials in Blender** |

</div>
<!-- page-foot:end -->
