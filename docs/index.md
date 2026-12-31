---
title: "HD2 Technical Reference"
description: "How Helldivers 2 stores its models, materials, levels and sound, for people who build tools."
type: index
confidence: confirmed
builds: "see each page"
verified: 2026-12-29
sources:
  - "Every page lists its own"
---
<div class="hero" markdown>

# HD2 Technical Reference

How Helldivers 2 stores its models, materials, levels, physics, sound and menus. Field tables, formulas and known traps, for people who build tools and deep mods.

</div>

<div class="tiles" markdown>

[![](assets/icons/supply-pack.svg) File formats](formats/index.md){ .tile }
[![](assets/pictures/helmet.jpg) Rendering](rendering/index.md){ .tile }
[![](assets/pictures/hangar.jpg) How things fit together](concepts/index.md){ .tile }
[![](assets/icons/warp-pack.svg) Game versions](history/index.md){ .tile }
[![](assets/icons/target.svg) Open questions](open-questions/index.md){ .tile }
[![](assets/icons/flag.svg) Contribute](contribute/index.md){ .tile }

</div>

<div class="strip" markdown>

[Hash calculator](start/hash-calculator.md)
[Glossary](start/glossary.md)
[Tools](start/tools.md)
[Page status](start/status.md)
[How sure are we?](start/confidence.md)

</div>

## Popular subjects { .mid }

<div class="tiles small eight" markdown>

[![](assets/icons/exosuit.svg) Units](formats/unit.md){ .tile }
[![](assets/pictures/walker.jpg) Materials](formats/material.md){ .tile }
[![](assets/pictures/cape.jpg) Capes](rendering/capes.md){ .tile }
[![](assets/pictures/planet.jpg) Planets](rendering/planets.md){ .tile }
[![](assets/pictures/city.jpg) Cities and colonies](concepts/cities-and-colonies.md){ .tile }
[![](assets/pictures/eagle-bay.jpg) Super Destroyer](concepts/super-destroyer.md){ .tile }
[![](assets/icons/tesla-tower.svg) Wwise audio](formats/wwise.md){ .tile }
[![](assets/icons/jump-pack.svg) Animations](formats/animation.md){ .tile }

</div>

<div class="boxes" markdown>

<div markdown>

## Three facts that save the most time

1. **Names are hashed.** The game stores 64-bit and 32-bit numbers where you expect names. Most "unknown" things are only unnamed. See [Names and hashes](formats/hashes.md).
2. **One asset can be split in three.** A file has a main part, a streaming part and a graphics card part, stored in separate places. See [Archives](formats/archives.md).
3. **Every page says how sure it is.** Look at the box beside the title before you build on a number. See [How sure are we?](start/confidence.md).

</div>

<div markdown>

## Which wiki do you need?

- **Playing the game?** The [Helldivers Wiki](https://helldivers.wiki.gg/) has weapons, stratagems, enemies and planets.
- **Making your first mod?** The [HD2 Modding Wiki](https://boxofbiscuits97.github.io/HD2-Modding-Wiki/) shows how to install and make mods.
- **Building a tool or a deep mod?** You are in the right place. New here? Read [Start here](start/index.md).

</div>

</div>

This is a fan project. It is not affiliated with or endorsed by Arrowhead Game Studios or Sony Interactive Entertainment. Helldivers 2, its icons and the things shown in the pictures belong to their owners. See [Licences and credit](contribute/licences.md).
