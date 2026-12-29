---
title: "Skin tones"
description: "Bare skin uses a picture of table positions and one table layer per tone."
type: concept
confidence: partly
builds: "2026-12-10"
verified: 2026-12-29
picture: icons/robotics.svg
sources:
  - "Offline renders of five armours in every tone. Not compared with the game"
---
# Skin tones

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Skin tones**{ .infobox-title }

![](../assets/icons/robotics.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

Armours that show bare skin use the base material `content/art_shared/base_shaders/skin_human_simple`.

<figure class="photo" markdown="span">![The same armour with five skin tones](../assets/pictures/skin-tones.jpg)<figcaption>PH-9 Predator in each of its five tones.</figcaption></figure>

- `grayscale_skin` holds a position in its red channel.
- `color_roughness_lut` is 256 × 16 pixels and turns that position into colour and roughness. It has **one layer per skin tone**, five on most armours and four on one.
- The setting `tone_variation` picks the layer. It is 0 in the files, and the game sets it for each player.

A tool that reads only the first layer shows every diver in the first tone.

## Judgement calls

- The table is most likely in display colours, like the armour tables. Read as linear, even the darkest tone turns out pale grey.
- The game's shader has a step that darkens the result. Its exact effect has not been compared with a screenshot.

<!-- page-foot:start -->
## Sources

1. Offline renders of five armours in every tone. Not compared with the game

<div class="navbox" markdown>

**[Rendering](../rendering/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Colour tables](../rendering/colour-tables.md) · [Camo and patterns](../rendering/camo-and-patterns.md) · [Markings and dirt](../rendering/markings-and-dirt.md) · [Capes](../rendering/capes.md) · **Skin tones** · [Prop materials](../rendering/props.md) · [Rocks, plants and ground](../rendering/world.md) · [Effect materials](../rendering/effects.md) · [Skies and shields](../rendering/skies-and-shields.md) · [Planets](../rendering/planets.md) · [The war table](../rendering/war-table.md) · [Rebuilding materials in Blender](../rendering/blender.md) |

</div>
<!-- page-foot:end -->
