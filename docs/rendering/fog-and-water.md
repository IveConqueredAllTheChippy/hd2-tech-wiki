---
title: "Fog and water"
description: "Three layers of fog, and water that has no mesh."
type: concept
confidence: partly
builds: "2023-08"
verified: 2026-12-31
picture: icons/smoke.svg
sources:
  - "Read from the renderer setup, shaders and code of the August 2023 build, in our own words"
  - "Not checked on a current build, and not compared with a screenshot"
---
# Fog and water

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Fog and water**{ .infobox-title }

![](../assets/icons/smoke.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2023-08 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

You can look for a water mesh in a level for a long time. **There is none near the player.** Fog and water are both calculated for the whole screen.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

!!! note "August 2023 only"
    Everything here was read in one old build. The recipe may have changed since.

## Fog has three layers

1. **A grid** up to 200 m from the camera: 192 × 108 × 96 cells. It holds near fog, dust and the light in them.
2. **Far fog**, blended in from 180 to 200 m.
3. **Air**: the blue and the haze of a planet with a radius of about 6,360 km, read from a prepared table.

The cells of the grid get longer with distance: `d = (30^w - 1) / 0.145`, where w runs from 0 at the camera to 1.

### Thickness

Fog thins out with height. For a ray of length L, going up by u per metre, starting at height z:

```text
tau  = D × exp(-(z + offset) / H) × (1 - exp(-u × L / H)) / u
T    = exp(-tau)
```

D is density, H the height scale. The local thickness is D / H per metre, not D.

### On the picture

```text
T'     = T + T × (1 - T) × (1 - exp(-2 × brightness))
result = scene × T' + light of the fog
```

So bright things shine through fog better than dark ones.

- **Near-ground fog** hugs the ground height, drifts with noise, and fades out between 100 and 200 m.
- **The glow round the sun** is two lobes, one forward and one back. The shader divides by 7.14159 where the textbook has 4π, about 12.57. That is 4 + π, so most likely a typing slip. Use the game's number if you want the game's picture.
- Weather sets the distance, noise, tint and wetness. The planet sets density, colour and sun.

## Water

### Where it is

- The water level is a **height map** over the whole 2048 × 2048 m field: `height = (value - 0.5) × 1000 m`. Far from the middle one flat height is used.
- After solid things are drawn, every pixel that lies under water has its depth moved up to the surface. The lighting pass then gives it the look of water.
- On the horizon there is a flat plane.
- The map builder fills in the height, softens the borders between areas and lifts the ground to match.

### Ripples

One tile of **12 × 12 m** is drawn new for every frame from a single picture with four channels. The picture is read twice, turned 45 degrees to either side of the wind, and moves with time. No foam and no flow map were found.

### Look

With h = depth below the surface and P = the way through the water:

```text
murk   = 1 - exp(-(m1 + 0.5 × h × m2) × (P + 2h) / 2)
colour = mix(shallow tint, deep tint, murk)
```

`m1` and `m2` are the two numbers of `water_murkyness`.

| Part | Value |
|---|---|
| The ground shows through by | 1 - murk |
| Soft edge | 4 mm of depth |
| Roughness | 0.025 |
| Bending of the view | Up to 32 pixels, gone at 20 m |
| Wet shore | Ground up to 5 cm above the water is darker and smoother |
| Light patterns on the ground | One picture read three times, slightly apart for red, green and blue |

### Settings

The names are in a `shading_environment_mapping` file: `water_deep_tint`, `water_shallow_tint`, `water_murkyness`, `water_opacity`, `water_z_height`, `vista_water_height`, `ripple_displacement`, `ripple_res`, `ripple_speed`, `caustics_intensity` and a few more.

## In Blender

A flat plane at water height, two copies of a ripple normal map on a 12 m tile that move apart, roughness 0.025, and the murk formula for the colour. For the fog, a volume that thins out with height.

## Not known

- The colours of the water on each planet.
- The same for a current build.

<!-- page-foot:start -->
## Sources

1. Read from the renderer setup, shaders and code of the August 2023 build, in our own words
2. Not checked on a current build, and not compared with a screenshot

<div class="navbox" markdown>

**[Rendering](../rendering/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Colour tables](../rendering/colour-tables.md) · [Camo and patterns](../rendering/camo-and-patterns.md) · [Markings and dirt](../rendering/markings-and-dirt.md) · [Capes](../rendering/capes.md) · [Skin tones](../rendering/skin.md) · [Prop materials](../rendering/props.md) · [Rocks, plants and ground](../rendering/world.md) · [Effect materials](../rendering/effects.md) · [Skies and shields](../rendering/skies-and-shields.md) · [Light, exposure and the frame](../rendering/light-and-frame.md) · **Fog and water** · [Planets](../rendering/planets.md) · [The war table](../rendering/war-table.md) · [Rebuilding materials in Blender](../rendering/blender.md) |

</div>
<!-- page-foot:end -->
