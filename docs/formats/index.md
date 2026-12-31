---
title: "File formats"
description: "Which file types are documented and how well."
type: index
confidence: confirmed
builds: "2026-12-10"
verified: 2026-12-31
sources:
  - "Every linked page lists its own"
---
# File formats

A build holds about 84,000 files in 47 types. The file type is stored as the full hash of its name, so `unit` is a hash too.

<!-- tiles:start -->
<div class="tiles small" markdown>

[![](../assets/icons/supply-pack.svg) Archives](../formats/archives.md){ .tile }
[![](../assets/icons/supply-vehicle.svg) Bundles (.nxa)](../formats/bundles.md){ .tile }
[![](../assets/icons/target.svg) Names and hashes](../formats/hashes.md){ .tile }
[![](../assets/icons/crates.svg) Packages](../formats/packages.md){ .tile }
[![](../assets/icons/flag.svg) Text tables](../formats/strings.md){ .tile }
[![](../assets/icons/list.svg) Small helper tables](../formats/small-tables.md){ .tile }
[![](../assets/icons/exosuit.svg) Units](../formats/unit.md){ .tile }
[![](../assets/icons/modules.svg) Mesh data](../formats/mesh-data.md){ .tile }
[![](../assets/icons/modules.svg) Geometry groups](../formats/geometry-group.md){ .tile }
[![](../assets/icons/vehicle-parts.svg) Bones](../formats/bones.md){ .tile }
[![](../assets/icons/jump-pack.svg) Animations](../formats/animation.md){ .tile }
[![](../assets/icons/guard-dog.svg) State machines](../formats/state-machine.md){ .tile }
[![](../assets/icons/robotics.svg) Ragdolls](../formats/ragdoll.md){ .tile }
[![](../assets/pictures/cape.jpg) Cloth](../formats/cloth.md){ .tile }
[![](../assets/pictures/walker.jpg) Materials](../formats/material.md){ .tile }
[![](../assets/icons/orbital-laser.svg) Shader containers](../formats/shaders.md){ .tile }
[![](../assets/icons/smoke.svg) Textures](../formats/texture.md){ .tile }
[![](../assets/icons/modules.svg) Renderer setup](../formats/renderer-setup.md){ .tile }
[![](../assets/icons/smoke.svg) Particle effects](../formats/particles.md){ .tile }
[![](../assets/icons/airstrike.svg) Camera shake](../formats/camera-shake.md){ .tile }
[![](../assets/icons/shield-relay.svg) Collision shapes](../formats/physics.md){ .tile }
[![](../assets/icons/minefield.svg) Surface properties](../formats/surface-properties.md){ .tile }
[![](../assets/icons/battlement.svg) Levels](../formats/level.md){ .tile }
[![](../assets/icons/engineering.svg) Prefabs](../formats/prefab.md){ .tile }
[![](../assets/icons/target.svg) Placed object roles](../formats/placed-object-roles.md){ .tile }
[![](../assets/icons/warbond.svg) Fonts](../formats/font.md){ .tile }
[![](../assets/icons/list.svg) Texture atlases](../formats/texture-atlas.md){ .tile }
[![](../assets/icons/bridge.svg) Menus (XAML)](../formats/xaml.md){ .tile }
[![](../assets/icons/tesla-tower.svg) Wwise audio](../formats/wwise.md){ .tile }
[![](../assets/icons/target.svg) Sound events](../formats/sound-events.md){ .tile }
[![](../assets/icons/eye.svg) Bink video](../formats/bink.md){ .tile }

</div>
<!-- tiles:end -->

## Documented here

| Type | What it holds | Page |
|---|---|---|
| (container) | Many files in one | [Archives](archives.md), [Bundles](bundles.md) |
| `package` | Which files load together | [Packages](packages.md) |
| `strings` | Text in one language | [Text tables](strings.md) |
| `unit` | A model: skeleton, meshes, slots, lights | [Units](unit.md), [Mesh data](mesh-data.md) |
| `geometry_group` | Mesh data shared by several units | [Geometry groups](geometry-group.md) |
| `bones` | Which nodes are animated, in which order | [Bones](bones.md) |
| `animation` | One clip | [Animations](animation.md) |
| `state_machine` | Which clip plays when | [State machines](state-machine.md) |
| `ragdoll_profile` | The physics body of a character | [Ragdolls](ragdoll.md) |
| `particles` | Visual effects | [Particle effects](particles.md) |
| `material` | Textures, settings, and sometimes shaders | [Materials](material.md) |
| `shader_library` | Compiled shaders | [Shader containers](shaders.md) |
| `texture` | A DDS picture with a small header | [Textures](texture.md) |
| `physics` | Collision shapes and bodies | [Collision shapes](physics.md) |
| `havok_physics_properties` | Friction and bounce per surface | [Surface properties](surface-properties.md) |
| `cloth` | Simulated capes and flags | [Cloth](cloth.md) |
| `geleta` | What each placed object is for | [Placed object roles](placed-object-roles.md) |
| `render_config`, `shading_environment`, `shader_library_group` | How a frame is built | [Renderer setup](renderer-setup.md) |
| `level`, `prefab` | Placed objects | [Levels](level.md), [Prefabs](prefab.md) |
| `camera_shake` | Shake curves | [Camera shake](camera-shake.md) |
| `font`, `texture_atlas`, `xaml` | Interface | [Fonts](font.md), [Atlases](texture-atlas.md), [Menus](xaml.md) |
| `wwise_bank`, `wwise_stream` | Sound | [Wwise audio](wwise.md), [Sound events](sound-events.md) |
| `lua` | A few engine scripts | [Lua in the engine](../concepts/lua.md) |
| `bk2` | Video | [Bink video](bink.md) |
| `hash_lookup`, `wwise_metadata` and others | Lookup lists | [Small helper tables](small-tables.md) |

Types without a page are on the [open questions](../open-questions/index.md) list. Counts per type are on [File types by count](../history/file-types.md).
