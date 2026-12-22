#!/usr/bin/env python3
"""BMM 2.2.0 recipe material pass (Glenn, 2026-12-21). Idempotent; run from anywhere.
- Crafting-table recipes: a material that has a storage block uses the block in EVERY material slot
  (the old shapes mixed blocks with 1-2 ingot/gem accents). Materials with no block keep their ingot/gem.
- Smithing upgrades: the addition is the single ingot/gem the source mod's own sword upgrade uses
  (netherite ingot, Mythic Upgrades *_ingot, forgotten ingot), not a block."""
import json, os, re
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src/main/resources/data/bromax_melees/recipe')

def is_block(x):
    return bool(re.search(r'(_block$|storage_blocks/|:wardstone$)', x))

SMITH = {'minecraft:netherite_block': 'minecraft:netherite_ingot', 'undergarden:forgotten_block': 'undergarden:forgotten_ingot'}
for m in ['ametrine', 'aquamarine', 'citrine', 'jade', 'peridot', 'ruby', 'sapphire', 'topaz']:
    SMITH[f'mythicupgrades:{m}_block'] = f'mythicupgrades:{m}_ingot'
SKIP_ITEMS = {'minecraft:stick', 'minecraft:chain', 'minecraft:magma_cream', 'minecraft:leather', 'minecraft:string'}
KEEP = {'living', 'myrmex_desert', 'myrmex_jungle'}  # gold block + logs (Living wood) / chitin + resin are two real materials

def ident(v):
    return v.get('item') or ('#' + v['tag']) if isinstance(v, dict) and ('item' in v or 'tag' in v) else None

changed = {'shaped': 0, 'smith': 0}
for f in sorted(os.listdir(D)):
    p = os.path.join(D, f); j = json.load(open(p)); t = j.get('type'); dirty = False
    mat = f[:-5].rsplit('_', 1)[0] if '_' in f else 'iron'
    if t == 'minecraft:smithing_transform':
        a = j['addition'].get('item')
        if a in SMITH: j['addition'] = {'item': SMITH[a]}; dirty = True; changed['smith'] += 1
    elif t == 'minecraft:crafting_shaped' and not any(f.startswith(k + '_') for k in KEEP):
        ids = {k: ident(v) for k, v in j['key'].items()}
        mats = {k: v for k, v in ids.items() if v and v not in SKIP_ITEMS and not v.startswith('bromax_melees:') and v != '#minecraft:logs'}
        blocks = [v for v in mats.values() if is_block(v)]
        if len(set(blocks)) == 1 and len(set(mats.values())) > 1:
            blk = blocks[0]
            for k, v in mats.items():
                if v != blk: j['key'][k] = {'tag': blk[1:]} if blk.startswith('#') else {'item': blk}; dirty = True
            if dirty: changed['shaped'] += 1
    if dirty:
        with open(p, 'w') as fh: json.dump(j, fh, indent=2); fh.write('\n')
print(changed)
