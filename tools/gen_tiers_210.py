#!/usr/bin/env python3
"""BMM 2.1.0 tiers (2026-12-13): the 25 S202 materials BMM did not have yet.
Writes the compat classes, recipes (cloned from Stibnite's 40 shapes), item models, lang names and tags.
Stats follow the source mod's tool tier; uses x3 (BMM rule). Run from the repo root."""
import glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, 'src/main/resources')
JAVA = os.path.join(ROOT, 'src/main/java/com/bromax/bromaxmelees/extras/compat')
DUMP = os.path.expanduser('~/mc-modding/mod-dev/s202-gear-attributes/dump/2026-12-13/items.json')
KNOWN = {i['id'] for i in json.load(open(DUMP))}

INC = {'iron': 'INCORRECT_FOR_IRON_TOOL', 'diamond': 'INCORRECT_FOR_DIAMOND_TOOL', 'netherite': 'INCORRECT_FOR_NETHERITE_TOOL'}

# name, display, modid, incorrect, source uses, mining speed, enchantability, source sword dmg, recipe
#   recipe: ('shaped', D, B)   D/B = 'ns:item' or '#tag'
#           ('upgrade', base_tier, addition)            shaped: BMM base weapon + addition x2 around it
#           ('infusion', base_tier, template_json_path)  clone the source mod's infusion, catalyst -> BMM base weapon
#           ('arcane', D, src_recipe_path)                Arcane Workbench, Stibnite shapes
T = [
 # class, entries
 ('EmbersCompat', 'embers_reborn', [
  ('lead', 'Lead', 'iron', 168, 6.0, 4, 6.0, ('shaped', 'embers_reborn:lead_ingot', 'embers_reborn:lead_block')),
  ('dawnstone', 'Dawnstone', 'iron', 644, 7.5, 18, 6.5, ('shaped', 'embers_reborn:dawnstone_ingot', 'embers_reborn:dawnstone_block')),
 ]),
 ('BotaniaCompat', 'botania', [
  ('manasteel', 'Manasteel', 'diamond', 300, 6.2, 20, 6.0, ('shaped', 'botania:manasteel_ingot', 'botania:manasteel_block')),
  ('elementium', 'Elementium', 'diamond', 720, 6.2, 20, 6.0, ('shaped', 'botania:elementium_ingot', 'botania:elementium_block')),
  ('terrasteel', 'Terrasteel', 'netherite', 2300, 9.0, 26, 8.0, ('shaped', 'botania:terrasteel_ingot', 'botania:terrasteel_block')),
 ]),
 ('IceAndFireCompat', 'iceandfire', [
  ('dragonbone', 'Dragonbone', 'diamond', 1660, 10.0, 22, 8.0, ('shaped', 'iceandfire:dragonbone', 'iceandfire:dragon_bone_block')),
  ('dragonsteel_fire', 'Fire Dragonsteel', 'netherite', 8000, 10.0, 21, 10.5, ('shaped', 'iceandfire:dragonsteel_fire_ingot', 'iceandfire:dragonsteel_fire_block')),
  ('dragonsteel_ice', 'Ice Dragonsteel', 'netherite', 8000, 10.0, 21, 10.5, ('shaped', 'iceandfire:dragonsteel_ice_ingot', 'iceandfire:dragonsteel_ice_block')),
  ('dragonsteel_lightning', 'Lightning Dragonsteel', 'netherite', 8000, 10.0, 21, 10.5, ('shaped', 'iceandfire:dragonsteel_lightning_ingot', 'iceandfire:dragonsteel_lightning_block')),
  ('myrmex_desert', 'Desert Myrmex', 'iron', 600, 6.0, 8, 5.0, ('shaped', 'iceandfire:myrmex_desert_chitin', 'iceandfire:myrmex_desert_resin_block')),
  ('myrmex_jungle', 'Jungle Myrmex', 'iron', 600, 6.0, 8, 5.0, ('shaped', 'iceandfire:myrmex_jungle_chitin', 'iceandfire:myrmex_jungle_resin_block')),
 ]),
 ('ThaumaturgeCompat', 'thaumaturge', [
  ('thaumium', 'Thaumium', 'diamond', 500, 7.0, 22, 8.0, ('shaped', '#c:ingots/thaumium', '#c:ingots/thaumium')),
  ('void', 'Void', 'netherite', 450, 8.0, 10, 9.5, ('shaped', '#c:ingots/void_metal', '#c:ingots/void_metal')),
  ('elemental', 'Elemental', 'diamond', 1500, 9.0, 18, 9.0, ('infusion', 'thaumium', 'thaumaturge:data/thaumaturge/recipe/infusion/elemental_sword.json')),
 ]),
 ('ThaumaturgicTinkererCompat', 'thaumaturgictinkerer', [
  ('ichorium', 'Ichorium', 'netherite', 2500, 10.0, 25, 8.0, ('arcane', '#c:ingots/ichorium', 'thaumaturgictinkerer:data/thaumaturgictinkerer/recipe/arcane/ichorium_sword.json')),
  ('awakened_ichorium', 'Awakened Ichorium', 'netherite', 2500, 10.0, 25, 8.0, ('infusion', 'ichorium', 'thaumaturgictinkerer:data/thaumaturgictinkerer/recipe/infusion/awakened_ichorium_sword.json')),
 ]),
 ('TheAbyssCompat', 'theabyss', [
  ('aberythe', 'Aberythe', 'netherite', 1750, 4.0, 20, 8.0, ('shaped', 'theabyss:aberythe_gem', 'theabyss:aberythe_gem')),
  ('ignisithe', 'Ignisithe', 'netherite', 1024, 4.0, 25, 8.5, ('shaped', 'theabyss:ignisithe_gem', 'theabyss:anima_nugget')),
  ('garnite', 'Garnite', 'netherite', 1800, 4.5, 20, 8.5, ('shaped', 'theabyss:garnite_ingot', 'theabyss:garnite_ingot')),
  ('fusion', 'Fusion', 'netherite', 2228, 5.0, 20, 9.0, ('shaped', 'theabyss:fusion_ingot', 'theabyss:fusion_ingot')),
  ('phantom', 'Phantom', 'netherite', 2512, 5.0, 20, 9.5, ('shaped', 'theabyss:phantom_ingot', 'theabyss:phantom_soul_item')),
  ('unorithe', 'Unorithe', 'netherite', 3000, 9.5, 20, 9.5, ('upgrade', 'phantom', 'theabyss:unorithe_ingot')),
  ('incorythe', 'Incorythe', 'netherite', 3512, 6.0, 20, 10.0, ('shaped', 'theabyss:incorythe_gem', 'theabyss:incorythe_gem')),
  ('knight', 'Knight', 'netherite', 1664, 10.0, 5, 10.0, ('shaped', 'theabyss:knight_ingot', 'theabyss:icora_stone')),
 ]),
 ('RootsWardedCompat', 'roots', [
  ('warded', 'Warded', 'netherite', 2031, 9.0, 15, 8.0, ('upgrade', 'living', 'roots:runestone')),
 ]),
]

MODS = os.path.expanduser('~/Documents/curseforge/minecraft/Instances/S202Neoforge/mods')
STIB = sorted(glob.glob(os.path.join(RES, 'data/bromax_melees/recipe/stibnite_*.json')))
WEAPONS = [os.path.basename(f)[len('stibnite_'):-5] for f in STIB]
assert len(WEAPONS) == 40, len(WEAPONS)


def ing(x):
    if x.startswith('#'): return {'tag': x[1:]}
    assert x in KNOWN, f'unknown item {x}'
    return {'item': x}


def cond(modid, item):
    return [{'type': 'neoforge:mod_loaded', 'modid': modid}, {'type': 'neoforge:item_exists', 'item': item}]


def jar_json(spec):
    import zipfile
    jarpfx, path = spec.split(':', 1)
    jar = next(j for j in sorted(os.listdir(MODS)) if j.lower().startswith(jarpfx.lower()))
    return json.loads(zipfile.ZipFile(os.path.join(MODS, jar)).read(path))


def recipes(name, modid, spec):
    out = {}
    for w, f in zip(WEAPONS, STIB):
        res = f'bromax_melees:{name}_{w}'
        kind = spec[0]
        if kind in ('shaped', 'arcane'):
            r = json.load(open(f))
            D, B = (spec[1], spec[2]) if kind == 'shaped' else (spec[1], spec[1])
            if re.search(r'(_block$|storage_blocks/)', B): D = B  # 2.2.0: block materials use blocks in every slot
            key = {}
            for k, v in r['key'].items():
                it = v.get('item', '')
                if it == 'gaiadimension:stibnite': key[k] = ing(D)
                elif it == 'gaiadimension:stibnite_block': key[k] = ing(B)
                else: key[k] = v
            if kind == 'shaped':
                r2 = {'neoforge:conditions': cond(modid, res), 'type': 'minecraft:crafting_shaped',
                      'pattern': r['pattern'], 'key': key, 'result': {'id': res, 'count': 1}}
            else:
                src = jar_json(spec[2])
                r2 = {'neoforge:conditions': cond(modid, res), 'type': src['type'], 'crystals': src['crystals'],
                      'key': key, 'pattern': r['pattern'], 'research': src['research'], 'result': {'id': res}, 'vis': src['vis']}
        elif kind == 'upgrade':
            r2 = {'neoforge:conditions': cond(modid, res), 'type': 'minecraft:crafting_shaped',
                  'pattern': ['aba'], 'key': {'a': ing(spec[2]), 'b': {'item': f'bromax_melees:{spec[1]}_{w}'}},
                  'result': {'id': res, 'count': 1}}
        elif kind == 'infusion':
            src = jar_json(spec[2])
            r2 = {'neoforge:conditions': cond(modid, res)}
            r2.update(src)
            r2['catalyst'] = {'item': f'bromax_melees:{spec[1]}_{w}'}
            res_obj = dict(src['result']); res_obj['id'] = res; res_obj.setdefault('count', 1)
            r2['result'] = res_obj
        out[f'{name}_{w}.json'] = r2
    return out


def java(cls, modid, entries):
    lines = ['package com.bromax.bromaxmelees.extras.compat;', '',
             'import com.bromax.bromaxmelees.extras.item.ExtrasItems;',
             'import com.bromax.bromaxmelees.extras.tier.ModdedTier;',
             'import net.minecraft.tags.BlockTags;', 'import net.neoforged.fml.ModList;', '',
             '/** Generated by tools/gen_tiers_210.py (BMM 2.1.0). Uses = 3x the source tier; baseDps = source sword dmg x 1.6. */',
             f'public final class {cls} {{', '']
    names = []
    for name, disp, modid_, inc, uses, spd, ench, dmg, rec in [(e[0], e[1], modid, *e[2:]) for e in entries]:
        N = name.upper()
        names.append(N)
        rep = rec[1] if rec[0] in ('shaped', 'arcane') else None
        lines.append(f'    // {disp}: source sword {dmg:g} dmg @1.6, {uses} uses')
        tail = ''
        if rep and rep.startswith('#'):
            ns, path = rep[1:].split(':')
            tail = f'\n            .repairTag("{ns}", "{path}")'
            args = ''
        elif rep:
            ns, path = rep.split(':')
            args = f',\n            "{ns}", "{path}"'
        else:
            args = ''
        lines.append(f'    static final ModdedTier {N} = new ModdedTier(\n            "{name}_", BlockTags.{INC[inc]},\n'
                     f'            {uses * 3}, {spd:.1f}f, {ench}, {dmg * 1.6:.1f}f{args}){tail};\n')
    lines += ['    public static void register() {', f'        if (!ModList.get().isLoaded("{modid}")) return;',
              f'        ExtrasItems.addTiers({", ".join(names)});', '    }', '', f'    private {cls}() {{}}', '}', '']
    return '\n'.join(lines)


def main():
    lang_p = os.path.join(RES, 'assets/bromax_melees/lang/en_us.json')
    lang = json.load(open(lang_p))
    wname = {w: lang[f'item.bromax_melees.stibnite_{w}'][len('Stibnite '):] for w in WEAPONS}
    tags = {p: json.load(open(os.path.join(RES, p))) for p in (
        'data/bromax_melees/tags/item/weapons.json', 'data/minecraft/tags/item/enchantable/sharp_weapon.json',
        'data/minecraft/tags/item/enchantable/sword.json', 'data/minecraft/tags/item/enchantable/weapon.json')}
    new_ids = []
    for cls, modid, entries in T:
        open(os.path.join(JAVA, cls + '.java'), 'w').write(java(cls, modid, entries))
        for e in entries:
            name, disp = e[0], e[1]
            for fn, r in recipes(name, modid, e[7]).items():
                json.dump(r, open(os.path.join(RES, 'data/bromax_melees/recipe', fn), 'w'), indent=2)
            for w in WEAPONS:
                iid = f'{name}_{w}'
                new_ids.append('bromax_melees:' + iid)
                json.dump({'parent': 'bromax_melees:item/bmm_handheld', 'textures': {'layer0': f'bromax_melees:item/{iid}'}},
                          open(os.path.join(RES, 'assets/bromax_melees/models/item', iid + '.json'), 'w'), indent=2)
                lang[f'item.bromax_melees.{iid}'] = f'{disp} {wname[w]}'
    json.dump(lang, open(lang_p, 'w'), indent=2, ensure_ascii=False)
    for p, t in tags.items():
        have = {v['id'] if isinstance(v, dict) else v for v in t['values']}
        t['values'] += [{'id': i, 'required': False} for i in new_ids if i not in have]
        json.dump(t, open(os.path.join(RES, p), 'w'), indent=2)
    print(len(new_ids), 'items')


if __name__ == '__main__':
    main()
