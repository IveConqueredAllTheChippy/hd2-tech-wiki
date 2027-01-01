---
title: "Skies and shields"
description: "Which skies exist as pictures, and what energy shields are made of."
type: concept
confidence: partly
builds: "2026-12-10"
verified: 2027-01-01
picture: pictures/shield.jpg
sources:
  - "Own search of build 2026-12-08"
  - "A working preview: [filediver_Norftech-Edition](https://github.com/IveConqueredAllTheChippy/filediver_Norftech-Edition)"
  - "Moons, gas giants, rings, suns and the space backdrop: read from the shaders and textures of build 2026-12-10, and drawn in the preview of [Filediver, Norftech Edition](https://github.com/IveConqueredAllTheChippy/filediver_Norftech-Edition) since v44"
---
# Skies and shields

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Skies and shields**{ .infobox-title }

![](../assets/pictures/shield.jpg){ .infobox-photo }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2027-01-01 |

</div>
<!-- page-info:end -->

## Skies

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

**There are no sky pictures for each planet.** Only two shading environments exist in the build, and both use the same picture, `midday/skydome`. Mission skies are calculated by the engine's atmosphere and cloud shaders.

A viewer that wants a sky can use `midday/skydome` as an all-round background. It is laid out as an equirectangular picture and holds high-range values, so it needs an exposure setting.

What differs per planet are **settings for the air**: how blue it scatters, how hazy it is, how high it reaches, and tints for day, sunset and night. Put into the textbook formula for single scattering (Nishita), such numbers give skies that look close. How the game combines them exactly was not read.

`content/env_space/space_backdrop/space_backdrop_baked_01` is a six-sided picture of the mist of space. It has no stars in it.

## Things in the sky

| Thing | How it is drawn |
|---|---|
| Moon | Two ground pictures mixed by a noise mask. Colours come from a strip, picked by noise and height. Lava where the ground is low, coloured by temperature |
| Gas giant | Clouds are carried along a wind map in 16 steps. The colour comes from a table by latitude |
| Ring | A strip of colour and thickness by distance from the planet, lit from both sides |
| Sun | A plain glow. Glare and halo are flat pictures on top |

## Energy shields

Seventeen units carry a shield shader. They include the shielded exosuits, the Illuminate gate, the directional shield and the shield backpack. A good likeness needs three things:

<figure class="photo" markdown="span">![Three energy shields: blue, honeycomb and dome](../assets/pictures/shields.jpg)<figcaption>Three shields drawn with those three things.</figcaption></figure>

- a rim that is brighter where the surface turns away from the camera,
- the material's own colour, brought to a normal range because the stored value is very dark or very bright,
- `noise_map_01` and `normal_map_01` sliding across the surface with time.

The shields of Illuminate Overseers and tripods are particle effects. Looking for them among unit materials finds nothing.

## Not known

- Ripples where a shot hits, the glow where a shield cuts the ground, and the colour change with damage.
- The formulas of the calculated sky.

<!-- page-foot:start -->
## Sources

1. Own search of build 2026-12-08
2. A working preview: [filediver_Norftech-Edition](https://github.com/IveConqueredAllTheChippy/filediver_Norftech-Edition)
3. Moons, gas giants, rings, suns and the space backdrop: read from the shaders and textures of build 2026-12-10, and drawn in the preview of [Filediver, Norftech Edition](https://github.com/IveConqueredAllTheChippy/filediver_Norftech-Edition) since v44

<div class="navbox" markdown>

**[Rendering](../rendering/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Colour tables](../rendering/colour-tables.md) · [Camo and patterns](../rendering/camo-and-patterns.md) · [Markings and dirt](../rendering/markings-and-dirt.md) · [Capes](../rendering/capes.md) · [Skin tones](../rendering/skin.md) · [Prop materials](../rendering/props.md) · [Rocks, plants and ground](../rendering/world.md) · [Effect materials](../rendering/effects.md) · **Skies and shields** · [Light, exposure and the frame](../rendering/light-and-frame.md) · [Fog and water](../rendering/fog-and-water.md) · [Planets](../rendering/planets.md) · [The war table](../rendering/war-table.md) · [Rebuilding materials in Blender](../rendering/blender.md) |

</div>
<!-- page-foot:end -->
