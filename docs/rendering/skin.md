---
title: "Skin tones"
description: "Bare skin uses a picture of table positions and one table layer per tone."
type: concept
confidence: partly
builds: "2026-12-10"
verified: 2026-12-31
picture: icons/robotics.svg
sources:
  - "Offline renders of five armours in every tone. Not compared with the game"
  - "Head shaders: tried in the live game on 2026-12-31 with a head as a helmet"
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
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

Armours that show bare skin use the base material `content/art_shared/base_shaders/skin_human_simple`.

<figure class="photo" markdown="span">![The same armour with five skin tones](../assets/pictures/skin-tones.jpg)<figcaption>PH-9 Predator in each of its five tones.</figcaption></figure>

- `grayscale_skin` holds a position in its red channel.
- `color_roughness_lut` is 256 × 16 pixels and turns that position into colour and roughness. It has **one layer per skin tone**, five on most armours and four on one.
- The setting `tone_variation` picks the layer. It is 0 in the files, and the game sets it for each player.

A tool that reads only the first layer shows every diver in the first tone.

## Heads

The ship's crew use two other shaders: `skin_human` for skin and `eye_human_simple` for eyes. `skin_human` draws two highlights on alternate pixels, which look like one soft shine.

- **Alpha is roughness there, not see-through.** A viewer that takes it for opacity shows speckled black heads and white eyes.
- Neither shader works in menus. See [Shaders for menus](../concepts/worn-parts.md#shaders-for-menus) before you put a head on a diver.

## Judgement calls

- The table is most likely in display colours, like the armour tables. Read as linear, even the darkest tone turns out pale grey.
- The game's shader has a step that darkens the result. Its exact effect has not been compared with a screenshot.

<!-- page-foot:start -->
## Sources

1. Offline renders of five armours in every tone. Not compared with the game
2. Head shaders: tried in the live game on 2026-12-31 with a head as a helmet

<div class="navbox" markdown>

**[Rendering](../rendering/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Colour tables](../rendering/colour-tables.md) · [Camo and patterns](../rendering/camo-and-patterns.md) · [Markings and dirt](../rendering/markings-and-dirt.md) · [Capes](../rendering/capes.md) · **Skin tones** · [Prop materials](../rendering/props.md) · [Rocks, plants and ground](../rendering/world.md) · [Effect materials](../rendering/effects.md) · [Skies and shields](../rendering/skies-and-shields.md) · [Light, exposure and the frame](../rendering/light-and-frame.md) · [Fog and water](../rendering/fog-and-water.md) · [Planets](../rendering/planets.md) · [The war table](../rendering/war-table.md) · [Rebuilding materials in Blender](../rendering/blender.md) |

</div>
<!-- page-foot:end -->
