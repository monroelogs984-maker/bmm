#!/usr/bin/env python3
"""BMM 2.2.0 tiers (2026-12-21): the last S202 sword tiers without BMM weapons.
Same output as gen_tiers_210.py (compat classes, recipes from Stibnite's 40 shapes, item models, lang, tags), plus
three recipe kinds those tiers need:
  ('smithing', base_tier, template, addition)    smithing table: BMM base weapon + template + addition
  ('shapeless', base_tier, addition)             BMM base weapon + addition, shapeless (Ice and Fire's dragon blood)
  ('altar', src_recipe, D)                       Astral Sorcery altar, Stibnite shapes, material D, source effects/level
  ('altar_upgrade', base_tier, src_recipe)       clone the source altar upgrade, the sword slot -> BMM base weapon
Stats: baseDps = source sword damage x its speed; uses = 3x the source tier. Run from the repo root."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_tiers_210 as G

# class, modid, entries: name, display, incorrect, source uses, mining speed, enchantability, source DPS, recipe
T = [
 ('BetterNetherDiamondCompat', 'betternether', [
  ('cincinnasite_diamond', 'Cincinnasite-Diamond', 'diamond', 2061, 7.5, 18, 8 * 1.9,
   ('smithing', 'cincinnasite', 'betternether:cincinnasite_diamond_upgrade_smithing_template', 'minecraft:diamond')),
 ]),
 ('AstralSorceryCompat', 'astralsorcery', [
  ('crystal', 'Crystal', 'diamond', 741, 4.0, 26, 6 * 1.6,
   ('altar', 'astralsorcery:data/astralsorcery/recipe/altar/crystal_sword.json', '#astralsorcery:crystal')),
  ('iridescent_crystal', 'Iridescent Crystal', 'diamond', 741, 4.0, 26, 6 * 1.6,
   ('altar_upgrade', 'crystal', 'astralsorcery:data/astralsorcery/recipe/altar/iridescent_crystal_sword.json')),
 ]),
 ('IceAndFireElementalCompat', 'iceandfire', [
  ('flamed_dragonbone', 'Flamed Dragonbone', 'diamond', 2000, 10.0, 22, 10 * 1.6, ('shapeless', 'dragonbone', 'iceandfire:fire_dragon_blood')),
  ('iced_dragonbone', 'Iced Dragonbone', 'diamond', 2000, 10.0, 22, 10 * 1.6, ('shapeless', 'dragonbone', 'iceandfire:ice_dragon_blood')),
  ('lightning_dragonbone', 'Lightning Dragonbone', 'diamond', 2000, 10.0, 22, 10 * 1.6, ('shapeless', 'dragonbone', 'iceandfire:lightning_dragon_blood')),
 ]),
 ('PestilenceCompat', 'bromaxpestilence', [
  ('hallowed', 'Hallowed', 'iron', 900, 7.0, 16, 12 * 1.6, ('shaped', 'bromaxpestilence:hallowed_steel', 'bromaxpestilence:hallowed_steel')),
  ('blightborn', 'Blightborn', 'iron', 700, 6.0, 12, 12 * 1.6, ('shaped', 'bromaxpestilence:blightmass', 'bromaxpestilence:blightmass')),
 ]),
]

REPAIR = {'cincinnasite_diamond': 'minecraft:diamond', 'crystal': '#astralsorcery:crystal', 'iridescent_crystal': '#astralsorcery:crystal',
          'flamed_dragonbone': 'iceandfire:dragonbone', 'iced_dragonbone': 'iceandfire:dragonbone',
          'lightning_dragonbone': 'iceandfire:dragonbone'}


def altar_key(v):
    """Altar grids wrap every ingredient as {"type": "item", "ingredient": ...}."""
    return {'type': 'item', 'ingredient': v}


def recipes(name, modid, spec):
    kind = spec[0]
    if kind == 'shaped':
        return G.recipes(name, modid, spec)
    out = {}
    for w, f in zip(G.WEAPONS, G.STIB):
        res = f'bromax_melees:{name}_{w}'
        c = G.cond(modid, res)
        if kind == 'smithing':
            r = {'neoforge:conditions': c, 'type': 'minecraft:smithing_transform', 'template': G.ing(spec[2]),
                 'base': {'item': f'bromax_melees:{spec[1]}_{w}'}, 'addition': G.ing(spec[3]), 'result': {'id': res, 'count': 1}}
        elif kind == 'shapeless':
            r = {'neoforge:conditions': c, 'type': 'minecraft:crafting_shapeless', 'category': 'equipment',
                 'ingredients': [{'item': f'bromax_melees:{spec[1]}_{w}'}, G.ing(spec[2])], 'result': {'id': res, 'count': 1}}
        elif kind == 'altar':
            src = G.jar_json(spec[1])
            s = json.load(open(f))
            key = {}
            for k, v in s['key'].items():
                it = v.get('item', '')
                key[k] = altar_key(G.ing(spec[2]) if it in ('gaiadimension:stibnite', 'gaiadimension:stibnite_block') else v)
            r = {'neoforge:conditions': c}
            r.update(src)
            r['grid'] = {'key': key, 'pattern': s['pattern'], 'relay_pattern': src['grid']['relay_pattern']}
            r['output_modifiers'] = []          # merge_crystal_properties needs a real crystal tool
            r['outputs'] = [{'count': 1, 'id': res}]
        elif kind == 'altar_upgrade':
            src = G.jar_json(spec[2])
            r = {'neoforge:conditions': c}
            r.update(json.loads(json.dumps(src)))
            for k, v in r['grid']['key'].items():
                if v.get('ingredient', {}).get('item') == 'astralsorcery:crystal_sword':
                    r['grid']['key'][k] = altar_key({'item': f'bromax_melees:{spec[1]}_{w}'})
            r['output_modifiers'] = []
            r['outputs'] = [{'count': 1, 'id': res}]
        else:
            raise ValueError(kind)
        out[f'{name}_{w}.json'] = r
    return out


def main():
    lang_p = os.path.join(G.RES, 'assets/bromax_melees/lang/en_us.json')
    lang = json.load(open(lang_p))
    wname = {w: lang[f'item.bromax_melees.stibnite_{w}'][len('Stibnite '):] for w in G.WEAPONS}
    tags = {p: json.load(open(os.path.join(G.RES, p))) for p in (
        'data/bromax_melees/tags/item/weapons.json', 'data/minecraft/tags/item/enchantable/sharp_weapon.json',
        'data/minecraft/tags/item/enchantable/sword.json', 'data/minecraft/tags/item/enchantable/weapon.json')}
    new_ids = []
    for cls, modid, entries in T:
        # the 2.1.0 class writer takes the repair item from a 'shaped'/'arcane' recipe; give it ours instead
        rows = [(n, d, inc, u, sp, en, dps / 1.6, ('shaped', REPAIR.get(n, rec[1] if rec[0] == 'shaped' else None), None))
                for n, d, inc, u, sp, en, dps, rec in entries]
        src = G.java(cls, modid, rows).replace('Generated by tools/gen_tiers_210.py (BMM 2.1.0)', 'Generated by tools/gen_tiers_220.py (BMM 2.2.0)')
        open(os.path.join(G.JAVA, cls + '.java'), 'w').write(src)
        for n, disp, *_, rec in entries:
            for fn, r in recipes(n, modid, rec).items():
                json.dump(r, open(os.path.join(G.RES, 'data/bromax_melees/recipe', fn), 'w'), indent=2)
            for w in G.WEAPONS:
                iid = f'{n}_{w}'
                new_ids.append('bromax_melees:' + iid)
                json.dump({'parent': 'bromax_melees:item/bmm_handheld', 'textures': {'layer0': f'bromax_melees:item/{iid}'}},
                          open(os.path.join(G.RES, 'assets/bromax_melees/models/item', iid + '.json'), 'w'), indent=2)
                lang[f'item.bromax_melees.{iid}'] = f'{disp} {wname[w]}'
    json.dump(lang, open(lang_p, 'w'), indent=2, ensure_ascii=False)
    for p, t in tags.items():
        have = {v['id'] if isinstance(v, dict) else v for v in t['values']}
        t['values'] += [{'id': i, 'required': False} for i in new_ids if i not in have]
        json.dump(t, open(os.path.join(G.RES, p), 'w'), indent=2)
    print(len(new_ids), 'items')


if __name__ == '__main__':
    main()
