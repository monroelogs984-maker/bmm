#!/usr/bin/env python3
"""One-off (2026-12-05, ALREADY RUN, do not rerun): folds BMM Extras 1.2.0 into BMM. Items move to the bromax_melees namespace,
every material gains the pike, stiletto and greataxe, and halberds and zweihanders take the new shapes."""
import collections, copy, glob, json, os, re, shutil
here = os.path.dirname(os.path.abspath(__file__))
src = open(f'{here}/new_weapons.py').read()
exec(src[:src.index('def metal(')])
fix = open(f'{here}/shape_fixes.py').read()
exec(fix)
M = os.path.join(here, '..'); R = f'{M}/src/main/resources'; J = f'{M}/src/main/java/com/bromax/bromaxmelees'
X = os.path.expanduser('~/mc-modding/mod-dev/_archive/bmm-extras-repo')
XR = f'{X}/src/main/resources'; XJ = f'{X}/src/main/java/com/bromax/bromaxextras'
NEW = {'pike': ('Pike', 'spear'), 'stiletto': ('Stiletto', 'dagger'), 'greataxe': ('Greataxe', 'battleaxe')}
def ns(s): return s.replace('bmm_extras', 'bromax_melees')
def read(p): return json.loads(ns(open(p).read()))
def write(p, d):
    os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(d, open(p, 'w'), indent=2, ensure_ascii=False)

# ---- code
for f in glob.glob(XJ + '/**/*.java', recursive=True):
    rel = os.path.relpath(f, XJ)
    if rel in ('BromaxExtras.java',): continue
    s = open(f).read().replace('com.bromax.bromaxextras', 'com.bromax.bromaxmelees.extras').replace('BromaxExtras.MOD_ID', 'BromaxMelees.MOD_ID')
    s = s.replace('import com.bromax.bromaxmelees.extras.BromaxExtras;', 'import com.bromax.bromaxmelees.BromaxMelees;').replace('BromaxExtras.LOGGER', 'BromaxMelees.LOGGER')
    s = ns(s).replace('TABS.register("bromax_melees"', 'TABS.register("modded_materials"').replace('itemGroup.bromax_melees', 'itemGroup.bromax_melees.materials')
    os.makedirs(os.path.dirname(f'{J}/extras/{rel}'), exist_ok=True); open(f'{J}/extras/{rel}', 'w').write(s)
main = open(XJ + '/BromaxExtras.java').read()
calls = re.findall(r'^        (\w+Compat\.register\(\w*\);)', main, re.M)
open(f'{J}/extras/Extras.java', 'w').write('''package com.bromax.bromaxmelees.extras;

import com.bromax.bromaxmelees.BromaxMelees;
import com.bromax.bromaxmelees.extras.client.ExtrasTooltips;
import com.bromax.bromaxmelees.extras.compat.*;
import com.bromax.bromaxmelees.extras.event.BonusEvents;
import com.bromax.bromaxmelees.extras.item.ExtrasCreativeTab;
import com.bromax.bromaxmelees.extras.item.ExtrasItems;
import net.minecraft.resources.ResourceLocation;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.EventPriority;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.loading.FMLEnvironment;
import net.neoforged.neoforge.common.NeoForge;

/** Weapons in other mods' materials (formerly the separate BMM Extras mod). */
public final class Extras {

    /** Namespace of the old addon: its item ids are aliased so existing worlds keep their weapons. */
    private static final String OLD_ID = "bmm_extras";

    public static void init(IEventBus modBus) {
        // Each compat registers its materials only when the source mod is present
        ''' + '\n        '.join(calls) + '''

        for (var entry : java.util.List.copyOf(ExtrasItems.ITEMS.getEntries())) {
            String path = entry.getId().getPath();
            ExtrasItems.ITEMS.addAlias(ResourceLocation.fromNamespaceAndPath(OLD_ID, path), entry.getId());
        }

        ExtrasItems.ITEMS.register(modBus);
        ExtrasCreativeTab.TABS.register(modBus);

        NeoForge.EVENT_BUS.addListener(BonusEvents::onIncomingDamage);
        NeoForge.EVENT_BUS.addListener(BonusEvents::onDamagePost);
        NeoForge.EVENT_BUS.addListener(BonusEvents::onEnchantmentLevel);
        NeoForge.EVENT_BUS.addListener(BonusEvents::onAttributeModifiers);
        if (FMLEnvironment.dist == Dist.CLIENT) {
            NeoForge.EVENT_BUS.addListener(EventPriority.LOW, ExtrasTooltips::onItemTooltip);
        }
    }

    private Extras() {}
}
''')
p = f'{J}/BromaxMelees.java'; s = open(p).read()
s = s.replace('        modBus.addListener(this::setup);', '        com.bromax.bromaxmelees.extras.Extras.init(modBus);\n        modBus.addListener(this::setup);')
s = s.replace('    public BromaxMelees(IEventBus modBus) {', '    public static final org.slf4j.Logger LOGGER = com.mojang.logging.LogUtils.getLogger();\n\n    public BromaxMelees(IEventBus modBus) {')
open(p, 'w').write(s)

# ---- textures: models and existing sprites, then the three new weapons in every material
XT = f'{XR}/assets/bmm_extras/textures/item'; T = TEX
OLD = f'{here}/backup-2026-12-05/mod'
tiers = sorted(os.path.basename(f)[:-len('_shortsword.png')] for f in glob.glob(XT + '/*_shortsword.png'))
for f in glob.glob(XT + '/*'): shutil.copy(f, T)
for f in glob.glob(f'{XR}/assets/bmm_extras/models/item/*.json'): write(f'{R}/assets/bromax_melees/models/item/{os.path.basename(f)}', read(f))
cats = [os.path.basename(f)[5:-4] for f in glob.glob(OLD + '/iron_*.png') if os.path.basename(f)[5:-4] not in NEW]
def save(img, p): pngio.write(p, [[img.get((x, y), (0, 0, 0, 0)) for x in range(48)] for y in range(48)])
def lum(c): return .299 * c[0] + .587 * c[1] + .114 * c[2]
new_iron = {n: load(f'{T}/iron_{n}.png') for n in NEW}
for t in tiers:
    seen = collections.defaultdict(collections.Counter)
    for c in cats:
        a, b = load(f'{OLD}/iron_{c}.png'), load(f'{XT}/{t}_{c}.png')
        for q, col in a.items(): seen[col][b[q]] += 1
    table = {c: n.most_common(1)[0][0] for c, n in seen.items()}
    for n, img in new_iron.items():
        save({q: table.get(c) or table[min(table, key=lambda k: abs(lum(k) - lum(c)))] for q, c in img.items()}, f'{T}/{t}_{n}.png')
        write(f'{R}/assets/bromax_melees/models/item/{t}_{n}.json', {"parent": "bromax_melees:item/bmm_handheld", "textures": {"layer0": f"bromax_melees:item/{t}_{n}"}})
    for n, f in (('zweihander', longer), ('halberd', shorter)):
        save(f(load(f'{XT}/{t}_{n}.png')), f'{T}/{t}_{n}.png')

# ---- language
lang = json.load(open(f'{R}/assets/bromax_melees/lang/en_us.json'))
extra = read(f'{XR}/assets/bmm_extras/lang/en_us.json')
extra.pop('itemGroup.bromax_melees', None)
lang.update(extra); lang['itemGroup.bromax_melees.materials'] = 'Many Melees: Materials'
for t in tiers:
    prefix = extra[f'item.bromax_melees.{t}_shortsword'][:-len(' Shortsword')]
    for n, (display, _) in NEW.items(): lang[f'item.bromax_melees.{t}_{n}'] = f'{prefix} {display}'
write(f'{R}/assets/bromax_melees/lang/en_us.json', lang)

# ---- recipes: every one is skipped unless its weapon exists
def guarded(d, result):
    cond = [c for c in d.get('neoforge:conditions', [])]
    cond.append({"type": "neoforge:item_exists", "item": f"bromax_melees:{result}"})
    return {'neoforge:conditions': cond, **{k: v for k, v in d.items() if k != 'neoforge:conditions'}}
XREC = f'{XR}/data/bmm_extras/recipe'; REC = f'{R}/data/bromax_melees/recipe'
for f in glob.glob(XREC + '/*.json'):
    name = os.path.basename(f)[:-5]; write(f'{REC}/{name}.json', guarded(read(f), name))
for t in tiers:
    for n, (_, like) in NEW.items():
        d = read(f'{XREC}/{t}_{like}.json')
        if d['type'] == 'minecraft:crafting_shaped':
            base = json.load(open(f'{REC}/{n}.json'))
            def ingredients(w):
                r = read(f'{XREC}/{t}_{w}.json')
                return {k: v for k, v in r['key'].items() if v.get('item') != 'minecraft:stick'}, r
            block = next(iter(ingredients('spear')[0].values()))
            others = [v for v in ingredients('battleaxe')[0].values() if v != block]
            unit = others[0] if others else block
            key = {'B': block, 'I': unit, 'S': {'item': 'minecraft:stick'}}
            d['pattern'] = base['pattern']; d['key'] = {k: v for k, v in key.items() if k in ''.join(base['pattern'])}
            d['result']['id'] = f'bromax_melees:{t}_{n}'
        else:
            d = json.loads(re.sub(rf'_{like}\b', f'_{n}', json.dumps(d)))
        write(f'{REC}/{t}_{n}.json', guarded(d, f'{t}_{n}'))

# ---- tags: entries stay optional because most materials need their mod
ids = [f'bromax_melees:{t}_{n}' for t in tiers for n in NEW]
def merge(rel_from, rel_to):
    a = json.load(open(f'{R}/{rel_to}')); b = read(f'{XR}/{rel_from}')
    have = [json.dumps(v) for v in a['values']]
    add = b['values']
    if any(isinstance(v, dict) and not v['id'].startswith('#') for v in add):
        add = add + [{'id': i, 'required': False} for i in ids]
    a['values'] += [v for v in add if json.dumps(v) not in have and not (isinstance(v, dict) and v['id'] == '#bromax_melees:weapons')]
    write(f'{R}/{rel_to}', a)
merge('data/bmm_extras/tags/item/weapons.json', 'data/bromax_melees/tags/item/weapons.json')
for t in ('sword', 'weapon', 'sharp_weapon'):
    merge(f'data/minecraft/tags/item/enchantable/{t}.json', f'data/minecraft/tags/item/enchantable/{t}.json')

# ---- metadata and build
os.makedirs(f'{M}/libs', exist_ok=True); shutil.copy(f'{X}/libs/ars_nouveau-1.21.1-5.13.4.jar', f'{M}/libs/')
toml = open(f'{R}/META-INF/neoforge.mods.toml').read().replace('1.3.0-1.21.1', '2.0.0-1.21.1')
toml = re.sub(r'description="[^"]*"', 'description="Weapon content mod for BROMAX\'s Haphazard Battle: 40 melee weapon types in iron, gold, diamond and netherite, plus materials from supported mods."', toml)
xt = open(f'{XR}/META-INF/neoforge.mods.toml').read()
for mod in re.findall(r'modId="(\w+)"\n    type="optional"', xt):
    toml += f'\n[[dependencies.bromax_melees]]\n    modId="{mod}"\n    type="optional"\n    ordering="AFTER"\n    side="BOTH"\n'
toml += '''
[[dependencies.bromax_melees]]
    modId="bromax_battle"
    type="optional"
    versionRange="[3.0,)"
    ordering="AFTER"
    side="BOTH"

[[dependencies.bromax_melees]]
    modId="bmm_extras"
    type="incompatible"
    reason="BMM Extras is now part of BROMAX's Many Melees. Remove the BMM Extras jar."
    side="BOTH"
'''
open(f'{R}/META-INF/neoforge.mods.toml', 'w').write(toml)
b = open(f'{M}/build.gradle').read().replace("version = '1.3.0-1.21.1'", "version = '2.0.0-1.21.1'")
b = b.replace("    compileOnly files(", "    compileOnly files('libs/ars_nouveau-1.21.1-5.13.4.jar') // soft dependency, local copy\n    compileOnly files(", 1)
open(f'{M}/build.gradle', 'w').write(b)
print(len(tiers), 'materials merged,', len(ids), 'new weapons')
