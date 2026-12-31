---
title: "Planets"
description: "Why planets preview wrong: their colour is mixed from data maps."
type: concept
confidence: partly
builds: "2024-02-08, 2026-12-10"
verified: 2026-12-31
picture: pictures/planet.jpg
sources:
  - "Shader read from build 2024-02-08, textures and settings from 2026-12-10"
  - "City spots: worked out from a build of March 2026 and matched with in-game screenshots of December 2026"
  - "Setting names are the same in both, plus newer `sonar_scan_…` and `void_rift_…` groups"
---
# Planets

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Planets**{ .infobox-title }

![](../assets/pictures/planet.jpg){ .infobox-photo }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08<br>2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

Planet spheres show up olive, violet or flat blue in most viewers. That is not a broken export. Their colour is **never stored as one picture**.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

| Unit | What a viewer shows | What the game does |
|---|---|---|
| `…_planet_isosphere` | Olive or violet | Mixes the surface from data maps |
| `hologram_…_isosphere` | Flat blue | The same surface, plus grid, coast outline and rim glow |
| `hologram_campaign_…` | One plain colour | A simpler set used by the [galaxy map](war-table.md) |

<figure class="photo" markdown="span">![Five planet spheres in different colours](../assets/pictures/planets.jpg)<figcaption>Five planet surfaces rebuilt from the data maps. The lighting is our own.</figcaption></figure>

## What the surface is made of

- **Two `_nac` maps**, for lowlands and highlands. They hold data, not colour.
- **Heights and noise**, which decide which map shows where.
- **A continents map** that separates land from sea. Most planet types have a blank one.
- **A small colour strip** that turns the result into colour.

A viewer that falls back to "show the first texture" picks `basemap_lowlands`, which is data. That explains the odd colours.

## Clouds and haze

- The real planet outside the ship has one layer of clouds. Its cover is a mask, roughened by three sizes of noise and cut by `cloud_amount`. The clouds cast a shadow.
- Haze lies in low places.
- City lights always burn. Clouds and the shore hide them.

## Map projection

The pictures are equirectangular. For a point (x, y, z) on a sphere of radius 1:

`u = atan2(y, x) / 2π + 0.5`, `v = acos(z) / π`

## Regions and cities

The lines on the big planet are not in a picture. They come from a **layout**: a ball cut into cells. There are only a few layouts, so many planets share one. The program draws the lines with the material `hologram_territory`.

- Super Earth and Cyberstan have fixed cities.
- On all others the game picks four city spots by itself. Its random numbers always start from the same seed, one per layout. So the spots never move, and planets with the same layout have their cities in the same places.
- The server only says which numbers are in use. A spot without a city is not drawn.
- Cells that touch a city join its region, unless they also touch another city's.

Checked on screenshots of three regions: Ersatz and Altonburg on Gatria, and Maskin on Charon Prime.

The poles show sea with a ragged white coast, even on planets without a continents map.

## Not known

- Sun, ambient and atmosphere colours. The game sets them while running, and the files hold only defaults.
- How close the colours of a rebuild are. Only the shapes of regions were compared with screenshots.

<!-- page-foot:start -->
## Sources

1. Shader read from build 2024-02-08, textures and settings from 2026-12-10
2. City spots: worked out from a build of March 2026 and matched with in-game screenshots of December 2026
3. Setting names are the same in both, plus newer `sonar_scan_…` and `void_rift_…` groups

<div class="navbox" markdown>

**[Rendering](../rendering/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Colour tables](../rendering/colour-tables.md) · [Camo and patterns](../rendering/camo-and-patterns.md) · [Markings and dirt](../rendering/markings-and-dirt.md) · [Capes](../rendering/capes.md) · [Skin tones](../rendering/skin.md) · [Prop materials](../rendering/props.md) · [Rocks, plants and ground](../rendering/world.md) · [Effect materials](../rendering/effects.md) · [Skies and shields](../rendering/skies-and-shields.md) · [Light, exposure and the frame](../rendering/light-and-frame.md) · [Fog and water](../rendering/fog-and-water.md) · **Planets** · [The war table](../rendering/war-table.md) · [Rebuilding materials in Blender](../rendering/blender.md) |

</div>
<!-- page-foot:end -->
