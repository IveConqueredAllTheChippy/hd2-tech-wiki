---
title: "Rendering"
description: "How the game's most common materials turn textures and settings into a surface."
type: index
confidence: confirmed
builds: "2026-12-10"
verified: 2026-12-29
sources:
  - "Every linked page lists its own"
---
# Rendering

Helldivers 2 uses the usual metal and roughness model: base colour, metallic, roughness, normal and glow. What is unusual is where those values come from. Armour and weapons get nearly all of them from tiny **colour tables**, not from painted textures.

<!-- tiles:start -->
<div class="tiles small" markdown>

[![](../assets/pictures/helmet.jpg) Colour tables](../rendering/colour-tables.md){ .tile }
[![](../assets/icons/shield-pack.svg) Camo and patterns](../rendering/camo-and-patterns.md){ .tile }
[![](../assets/icons/gas-strike.svg) Markings and dirt](../rendering/markings-and-dirt.md){ .tile }
[![](../assets/pictures/cape.jpg) Capes](../rendering/capes.md){ .tile }
[![](../assets/icons/robotics.svg) Skin tones](../rendering/skin.md){ .tile }
[![](../assets/pictures/eagle-bay.jpg) Prop materials](../rendering/props.md){ .tile }
[![](../assets/pictures/background.jpg) Rocks, plants and ground](../rendering/world.md){ .tile }
[![](../assets/icons/smoke.svg) Effect materials](../rendering/effects.md){ .tile }
[![](../assets/pictures/shield.jpg) Skies and shields](../rendering/skies-and-shields.md){ .tile }
[![](../assets/pictures/planet.jpg) Planets](../rendering/planets.md){ .tile }
[![](../assets/pictures/planets.jpg) The war table](../rendering/war-table.md){ .tile }
[![](../assets/icons/engineering.svg) Rebuilding materials in Blender](../rendering/blender.md){ .tile }

</div>
<!-- tiles:end -->

| Family | Used by | Page |
|---|---|---|
| Colour tables | Armour, weapons, vehicles, many props | [Colour tables](colour-tables.md) |
| Camo and patterns | The same | [Camo and patterns](camo-and-patterns.md) |
| Printed markings, dirt | The same | [Markings and dirt](markings-and-dirt.md) |
| Capes | Capes | [Capes](capes.md) |
| Skin | Bare arms and faces | [Skin tones](skin.md) |
| Plain, layered, glass, lights | Props and buildings | [Prop materials](props.md) |
| Rocks, plants, ground | Planets | [Rocks, plants and ground](world.md) |
| Smoke, fire, glows | Particle effects | [Effect materials](effects.md) |
| Shields, sky | Effects | [Skies and shields](skies-and-shields.md) |
| Planets | The big hologram | [Planets](planets.md) |
| War table | The galaxy map on the ship | [The galactic war table](war-table.md) |

[Rebuilding materials in Blender](blender.md) collects the practical settings.

## How these pages were checked

For the pages that say so, the formula was written from scratch and run next to the game's own shader on random inputs, offline. The differences were tiny: 0.00004 or less. That proves the formula for that shader. It does not prove that a sister shader behaves the same, and the pages keep the two apart.

Lighting, tone mapping, bloom, fog and wetness are left out. They belong to the renderer, not to the material.
