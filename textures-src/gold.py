#!/usr/bin/env python3
"""Every gold weapon, redrawn from the current iron shape. The diamond sprite says which pixels are material
(it differs from iron there); those take the gold colour, everything else stays as in iron. Run after new_weapons.py."""
import collections, glob, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'new_weapons.py')).read()
exec(src[:src.index('def metal(')])
OLD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backup-2026-12-05/mod')
# the gold colour each iron colour most often had, learned from the old gold sprites whose shape matched
seen = collections.defaultdict(collections.Counter)
for f in glob.glob(OLD + '/iron_*.png'):
    a, g, d = load(f), load(f.replace('/iron_', '/gold_')), load(f.replace('/iron_', '/diamond_'))
    if set(a) != set(g) or any(n in f for n in ('pike', 'stiletto', 'greataxe')): continue
    for p, c in a.items():
        r, gg, b = g[p][:3]
        if d[p] != c and r - b > 40 or d[p] != c and min(r, gg) > 200: seen[c][g[p]] += 1
table = {c: n.most_common(1)[0][0] for c, n in seen.items()}
def lum(c): return .299 * c[0] + .587 * c[1] + .114 * c[2]
iron = sorted(glob.glob(TEX + '/iron_*.png'))
for f in iron:
    a, d = load(f), load(f.replace('/iron_', '/diamond_'))
    out = {p: c if d[p] == c else table.get(c) or table[min(table, key=lambda k: abs(lum(k) - lum(c)))] for p, c in a.items()}
    pngio.write(f.replace('/iron_', '/gold_'), [[out.get((x, y), (0, 0, 0, 0)) for x in range(48)] for y in range(48)])
print(len(iron), 'gold sprites from', len(table), 'colours')
