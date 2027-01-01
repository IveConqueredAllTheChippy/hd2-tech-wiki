---
title: "How things fit together"
description: "Pages that explain how several file types work as one."
type: index
confidence: confirmed
builds: "2026-12-10"
verified: 2026-12-31
sources:
  - "Every linked page lists its own"
---
# How things fit together

Format pages describe one file type at a time. These pages follow a thing across several.

<!-- tiles:start -->
<div class="tiles small" markdown>

[![](../assets/icons/supply-pack.svg) Patch files](../concepts/patch-files.md){ .tile }
[![](../assets/icons/list.svg) Layers and biome tags](../concepts/level-layers.md){ .tile }
[![](../assets/icons/patrol-vehicle.svg) Intact, wrecked and helper meshes](../concepts/mesh-roles.md){ .tile }
[![](../assets/pictures/hangar.jpg) The Super Destroyer](../concepts/super-destroyer.md){ .tile }
[![](../assets/pictures/ship-from-above.jpg) Loading a level in Blender](../concepts/level-in-blender.md){ .tile }
[![](../assets/icons/engineering.svg) Editing a level safely](../concepts/editing-levels.md){ .tile }
[![](../assets/icons/jump-pack.svg) How clips are played](../concepts/playback.md){ .tile }
[![](../assets/icons/battlement.svg) Mission maps](../concepts/mission-maps.md){ .tile }
[![](../assets/pictures/city.jpg) Cities, factories and colony towns](../concepts/cities-and-colonies.md){ .tile }
[![](../assets/pictures/helmet.jpg) Helmets and other worn parts](../concepts/worn-parts.md){ .tile }
[![](../assets/icons/list.svg) Lua in the engine](../concepts/lua.md){ .tile }
[![](../assets/icons/jump-pack.svg) Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md){ .tile }
[![](../assets/icons/airstrike.svg) Explosions, cover and armour](../concepts/explosions-and-armour.md){ .tile }
[![](../assets/icons/target.svg) Weapon and stratagem numbers](../concepts/weapon-numbers.md){ .tile }
[![](../assets/icons/crates.svg) Enemy attack numbers](../concepts/enemy-numbers.md){ .tile }
[![](../assets/icons/eye.svg) How names are found](../concepts/finding-names.md){ .tile }
[![](../assets/icons/minefield.svg) Traps for tool writers](../concepts/traps.md){ .tile }

</div>
<!-- tiles:end -->

<figure class="diagram" markdown="span">![A level points to units and prefabs, a unit to meshes, materials and bones, a material to a shader and textures](../assets/how-files-connect.svg)</figure>

- [Patch files](patch-files.md): how a mod's archive replaces game files.
- [Layers and biome tags](level-layers.md): why one level can hold four versions of the ground.
- [Whole, wrecked and hidden meshes](mesh-roles.md): choosing what to draw.
- [How the Super Destroyer is built](super-destroyer.md): the ship as a stack of levels.
- [Rebuilding a level in Blender](level-in-blender.md): the steps, and where they go wrong.
- [How clips are played](playback.md): blending, additive clips and root motion.
- [Editing a level safely](editing-levels.md): which numbers must not shift.
- [How a mission map is built](mission-maps.md): zones, noise, paint and building blocks.
- [Cities, factories and colony towns](cities-and-colonies.md): streets by hand, buildings by chance.
- [Helmets and other worn parts](worn-parts.md): how they hang on the diver, and how they can move.
- [Lua in the engine](lua.md): the scripts that do almost nothing.
- [Gravity, knockback and ragdolls](gravity-and-ragdolls.md): who can be thrown, and why most enemies cannot.
- [Explosions, cover and armour](explosions-and-armour.md): what a hit does besides damage.
- [Weapon and stratagem numbers](weapon-numbers.md): damage, armour penetration and push of what divers use.
- [Enemy attack numbers](enemy-numbers.md): the same for what hits divers.
- [How names are found](finding-names.md): the methods, and how to tell luck from a find.
- [Common traps](traps.md): mistakes that cost somebody a day, so they do not cost you one.
