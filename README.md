# BROMAX's Many Melees (BMM)

Adds 40 melee weapon categories with a per-weapon attack-variant system (default / heavy-rare /
light-rare, each with distinct weight, speed, and damage) across the vanilla material tiers
and, on 1.21.1, materials from many other mods (formerly the separate BMM Extras addon).

## Branches

| Branch | Minecraft | Loader | License |
|---|---|---|---|
| `1.21.1-neoforge` (default) | 1.21.1 | NeoForge | CC BY 4.0 |
| `1.20.1-forge` | 1.20.1 | Forge | CC BY 4.0 |
| `1.19.2-forge` | 1.19.2 | Forge | CC BY 4.0 |

Building the 1.21.1 branch needs a local `libs/ars_nouveau-1.21.1-5.13.4.jar` (not included)
and a BHB 3.0.0 jar at the path in `build.gradle`.

Related repo: [BROMAX's Durascale](https://github.com/monroelogs984-maker/bromax-durascale).

Note: the `1.19.2-forge` branch's `mods.toml` originally declared `license="All Rights Reserved"`,
inconsistent with the 1.20.1/1.21.1 branches which both declare Creative Commons 4.0 — corrected
here to CC BY 4.0 to match.
