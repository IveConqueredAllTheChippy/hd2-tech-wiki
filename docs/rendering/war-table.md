---
title: "The galactic war table"
description: "A flat disc, coloured sectors and small planet balls, drawn as one hologram."
type: concept
confidence: partly
builds: "2026-12-10"
verified: 2026-12-30
picture: pictures/planets.jpg
sources:
  - "Disc, balls and fading: read from the shaders and materials of build 2026-12-10"
  - "Sectors, supply lines and zoom: read from a build of August 2023, and only the sector rule was checked on today's planets"
  - "Gloom, ball sizes and line colours: matched by eye with six in-game screenshots of December 2026"
---
# The galactic war table

<!-- page-info:start -->
<div class="infobox partly" markdown>

**The galactic war table**{ .infobox-title }

![](../assets/pictures/planets.jpg){ .infobox-photo }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

The table is not one picture and not one model. It is a stack that is drawn again every frame: a galaxy disc, sector shapes, planet balls, then lines, icons and names. Who owns what comes from the server. The look comes from the files.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## The hologram look

Every hologram shader fades out away from the middle and near a lower and an upper height. That is why things melt away at the rim instead of being cut. Back sides are drawn first, multiplied by `back_face_visibility`.

## The disc

`hologram_galaxy_plane` is one flat square with three pictures: `galaxy_shape` (red: dust, green: stars), `galaxy_dust` and `galaxy_stars`.

- **Dust** is read at three sizes and added with weights 0.745, 0.2 and 0.2.
- **Stars** are read four times, with strengths 0.75, 0.5, 0.3 and 0.2. Three of them slide as you look from the side, so a flat disc seems deep.
- **Middle:** brightness 1.7 / (1 + distance).
- **Shadows:** the shader gets the planets' positions and darkens the dust behind each one, away from the middle.

## Planet balls

All ordinary planets share **one** small picture, `hologram_campaign_arctic_albedo`. A desert and an ice world differ only in settings. Super Earth has its own picture. The big planet you can turn is another model with another shader, see [Planets](planets.md).

| Channel | Holds |
|---|---|
| Red, green | Water and height, second height |
| Blue | Clouds |
| Alpha | City lights |

1. Clouds: `sat((blue × cloud_opacity - 0.5) × cloud_contrast + 0.5)`, turned by `cloud_rotate` and slowly moving.
2. Land: the same with green, `water_opacity` and `water_contrast`, turned by `water_rotate`.
3. Ground colour: green read at two turns, `uv_rotate_01` and `uv_rotate_02`. Their difference mixes `hologram_color_01` toward `hologram_color`.
4. Put water (picture × `water_color`), ground and `cloud_color` on top of each other.
5. Light: `sat((n·sun + 0.05) / 0.95) × diffuse_intensity × sun_col`, plus 10% in the dark part.
6. Rim: a quarter of the two ground colours × (1 - facing)⁵.
7. City lights: the difference of alpha at the two turns × `city_emissive_color`. Only a few planets use it. Cyberstan's is red and the strongest.

A viewer without this recipe shows the data picture as if it were colour.

The shader can also draw a steady purple, a pulsing purple swirl, a pulsing orange swirl and a three-colour glitch. `destruction_amount` opens glowing cracks, and `hologram_hide_amount` dissolves the ball.

In the August 2023 build the light shone from the middle of the galaxy, so a planet's bright side faced Super Earth.

## The Gloom

The orange spores are a second flat plane, 0.015 above the disc and almost opaque. Every planet fills the area nearest to it with its own amount of gloom, and a blur softens the edges. The amounts come from the server.

With uv running from 0 to 1 over the plane and t = seconds × 0.005:

```
push   = perlin(uv * 3 * (0.5, -0.5) + t * (0.5, -0.5)) - 0.5
P      = spore(clamp(uv + push * 0.05)) * spore(uv * 9 + t * (-0.5, -0.5))
s      = sat(1.5 * clamp(P, 0.5, 1))
w      = sat(P.y)
colour = tint * 0.07 * (s1 + w) * (s2 + w) * (s3 + w) * mask
```

`s1`, `s2` and `s3` are the three colour channels of `s`. `spore` is `content/ui/shared/misc/spore_obfuscation`, `perlin` is `spore_perlin` beside it, and the tint is 0.82, 0.45, 0.

## Sectors

The disc is cut into 10 rings and 24 slices of 15 degrees, and each piece belongs to a sector. For a planet at x, y, with distance 0 to 1 from the middle:

- ring = distance × 10, rounded down, 9 at most
- slice = angle clockwise from the top / 15 degrees, rounded down

Check: with the piece list of August 2023, 266 of today's 273 planets land in the sector whose name they carry. The other 7 lie around Meridia.

A sector takes the colour of the faction found among its planets. The notes of patch 8.0.0 say these colours were made easier to read, so expect different numbers today.

| Faction | Colour in August 2023 |
|---|---|
| Terminids | 172, 141, 33 |
| Automatons | 153, 5, 15 |
| Illuminate | 106, 30, 136 |
| Super Earth | No fill |

## Seen in screenshots, December 2026

- Balls of planets that are being fought over are about 1.35 times larger.
- A supply line takes the colours of both its ends.
- Special enemy groups show one flag per planet.
- The big globe is about two thirds as wide as the outer ring and sits half sunk in the table.

## Lines and zoom, as of August 2023

- A supply line is a thin strip along the shortest way between two planets, with sliding dashes.
- Zoom ran from 1.3 to 7.5. Far-view items were gone at 7.5, and near-view items the other way around.

## Not known

- Whether the August 2023 numbers still hold.
- How the game chooses the flag when a planet could have several.
- Which effect the live table shows for which event.

<!-- page-foot:start -->
## Sources

1. Disc, balls and fading: read from the shaders and materials of build 2026-12-10
2. Sectors, supply lines and zoom: read from a build of August 2023, and only the sector rule was checked on today's planets
3. Gloom, ball sizes and line colours: matched by eye with six in-game screenshots of December 2026

<div class="navbox" markdown>

**[Rendering](../rendering/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Colour tables](../rendering/colour-tables.md) · [Camo and patterns](../rendering/camo-and-patterns.md) · [Markings and dirt](../rendering/markings-and-dirt.md) · [Capes](../rendering/capes.md) · [Skin tones](../rendering/skin.md) · [Prop materials](../rendering/props.md) · [Rocks, plants and ground](../rendering/world.md) · [Effect materials](../rendering/effects.md) · [Skies and shields](../rendering/skies-and-shields.md) · [Light, exposure and the frame](../rendering/light-and-frame.md) · [Fog and water](../rendering/fog-and-water.md) · [Planets](../rendering/planets.md) · **The war table** · [Rebuilding materials in Blender](../rendering/blender.md) |

</div>
<!-- page-foot:end -->
