---
title: "How clips are played"
description: "Blending between keys, additive clips and root motion, as formulas."
type: concept
confidence: partly
builds: "2026-12-10"
verified: 2026-12-29
picture: icons/jump-pack.svg
sources:
  - "Rules first read from an older build of the engine, then used to export 3,859 clips of 7 current units: at the keys they differ from the game's data by 0.5 mm at most"
  - "Additive rule: checked on every clip and state of build 2026-12-10, one state disagrees with its clip"
  - "Not compared with a recording of the running game"
---
# How clips are played

<!-- page-info:start -->
<div class="infobox partly" markdown>

**How clips are played**{ .infobox-title }

![](../assets/icons/jump-pack.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

An [animation](../formats/animation.md) file holds keys. This page is about what happens between and around them. Rotations are ordinary quaternions x, y, z, w, and in `a * b` the right one acts first.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Between keys

Four keys k0 to k3 are used, with time t between k1 and k2, and `u = (t - t1) / (t2 - t1)`:

```
m1 = (k2 - k0) / (t2 - t0) * (t2 - t1)
m2 = (k3 - k1) / (t3 - t1) * (t2 - t1)
value = (2u^3 - 3u^2 + 1) k1 + (u^3 - 2u^2 + u) m1 + (3u^2 - 2u^3) k2 + (u^3 - u^2) m2
```

This is a smooth curve with slopes corrected for uneven key times. It has the same shape as `CUBICSPLINE` in glTF, where the tangent at a key is `(next - previous) / (t_next - t_previous)`.

- **Start:** the first pose counts as a key at time 0.
- **End:** the last key is repeated, and its value is held after it.
- **One key after the first pose** gives a straight line. No keys: the first pose stays.
- **Loops:** no special curve. Slopes never look across the seam.
- **Rotation:** flip a key's sign if its dot product with the previous key is below 0, use the same formula on all four numbers, then normalise.

Straight lines between keys look fine where keys are dense and visibly wrong where they are far apart.

## Additive clips

The [state](../formats/state-machine.md) says whether a clip is additive. With weight w, for each bone in its parent's space:

```
position = base + w * delta
rotation = base * delta_w
scale    = base + w * delta
```

`delta_w` is the delta with its angle multiplied by w. All normal layers are combined first, then additive ones are added in layer order.

No state machine at hand? If more than half of a clip's bones start at scale 0, it is additive.

## Root bone

Bone 0 is special. Its full movement and rotation are taken out of the pose, and the change since the last update is passed on as root motion:

```
rotation = previous^-1 * current
position = previous^-1 rotated (current - previous)
```

Its scale becomes 1. In every state of the current build the clip itself never moves the root node. Game code may ask for the wanted pose and move the unit.

So an exporter has two honest choices: hold the root still, or write the root track as root motion.

<!-- page-foot:start -->
## Sources

1. Rules first read from an older build of the engine, then used to export 3,859 clips of 7 current units: at the keys they differ from the game's data by 0.5 mm at most
2. Additive rule: checked on every clip and state of build 2026-12-10, one state disagrees with its clip
3. Not compared with a recording of the running game

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · [Layers and biome tags](../concepts/level-layers.md) · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · [The Super Destroyer](../concepts/super-destroyer.md) · [Loading a level in Blender](../concepts/level-in-blender.md) · [Editing a level safely](../concepts/editing-levels.md) · **How clips are played** · [Mission maps](../concepts/mission-maps.md) · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · [Helmets and other worn parts](../concepts/worn-parts.md) · [Lua in the engine](../concepts/lua.md) · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · [Enemy attack numbers](../concepts/enemy-numbers.md) · [How names are found](../concepts/finding-names.md) · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
