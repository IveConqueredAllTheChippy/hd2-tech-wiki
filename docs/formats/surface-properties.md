---
title: "Surface properties"
description: "Friction and bounce for each kind of surface."
type: format
confidence: confirmed
builds: "2026-12-10"
verified: 2026-12-30
picture: icons/minefield.svg
sources:
  - "Own reading of havok_physics_properties in build 2026-12-10 and in an August 2023 build"
---
# Surface properties

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Surface properties**{ .infobox-title }

![](../assets/icons/minefield.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

One file, `havok_physics_properties`, holds friction and bounce for the whole game. Collision shapes name one of its 69 surfaces.

Sliding friction of a few surfaces:

| Surface | August 2023 | 2026-12-10 |
|---|---|---|
| `vehicle_tank` | 0.10 | 0.04 |
| `vehicle_car` | 0.25 | 0.05 |
| `ice` | 0.01 | 0.25 |
| `mud` | 1.30 | 0.60 |
| `sand` | 1.09 | 0.67 |
| `snow` | 1.20 | 0.67 |
| `metal` | 0.60 | 0.70 |
| `concrete` | 0.60 | 0.85 |
| `stratagem_ball` | 1.50 | 1.50 (bounce 0.5) |

Vehicle surfaces are very slippery on purpose. A vehicle's grip comes from its wheels, not from its body scraping the ground.

These numbers have been retuned over the years while the layout stayed the same, so always note the build next to a value. Many surface names now end in `_gameplay`.

The same file holds **motion presets** with gravity, top speed and damping: 10 in August 2023, 14 in build 2026-12-10. Most have ordinary gravity. One has 1.5 times as much, and two have none (one in August 2023). See [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md#gravity-is-not-one-number).

<!-- page-foot:start -->
## Sources

1. Own reading of havok_physics_properties in build 2026-12-10 and in an August 2023 build

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · **Surface properties** |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
