#!/usr/bin/env python3
"""Pike, stiletto and greataxe: iron drafts from the part templates, then the other tiers by colour lookup.
Coordinates along the weapon: u runs from the butt (bottom-left) to the tip (top-right), 0..47;
v runs across it, negative towards the upper left. Rerun after editing."""
import collections, glob, math, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.expanduser('~/.claude/skills/pixelart/scripts'))
import pngio
SRC = os.path.expanduser('~/mc-modding/BMM-Weapon_Textures')
PARTS = SRC + '/BMM-Weapon_Part_Templates'
TEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../src/main/resources/assets/bromax_melees/textures/item')

def load(p):
    try: w, h, rows = pngio.read(p)
    except ValueError:                    # low bit depths: let ImageMagick widen them first
        tmp = tempfile.mktemp(suffix='.png')
        subprocess.check_call(['magick', p, '-depth', '8', 'PNG32:' + tmp]); w, h, rows = pngio.read(tmp); os.remove(tmp)
    return {(x, y): tuple(rows[y][x]) for y in range(h) for x in range(w) if rows[y][x][3] > 0}
def uv(x, y): return (x - y + 47) / 2, x + y - 47
def rgb(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)

# one steel ramp, dark outline to white edge, in the greys the other iron weapons use
LINE, DARK, SHADE, MID, LIGHT, BRIGHT, WHITE = map(rgb, ('#2b2b2b', '#6f6f6f', '#a8a8a8', '#c6c6c6', '#dcdcdc', '#eeeeee', '#ffffff'))
GRIP = list(map(rgb, ('#281e0b', '#493615', '#684e1e', '#896727')))

def metal(img, inside, colour):
    """Paints the shape: a one-pixel dark outline, then colour(u, v) within it."""
    shape = {(x, y) for x in range(48) for y in range(48) if inside(*uv(x, y))}
    for x, y in shape:
        edge = any((x + dx, y + dy) not in shape for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        img[(x, y)] = LINE if edge else colour(*uv(x, y))

def pike():
    img = load(PARTS + '/iron_pole.png')
    top = max(uv(*p)[0] for p in img)
    # lengthen the shaft by repeating a plain stretch of it further up
    for (x, y), c in list(img.items()):
        if top - 14 <= uv(x, y)[0] <= top - 2:
            img[(x + 7, y - 7)] = c
    img = {p: c for p, c in img.items() if uv(*p)[0] <= 38}
    metal(img, lambda u, v: 35.5 <= u <= 39 and abs(v) <= 2.2, lambda u, v: SHADE if v > 0 else MID)          # socket
    metal(img, lambda u, v: 38.5 <= u <= 47 and abs(v) <= max(1.0, 3.8 * (47 - u) / 7) and (u > 40 or abs(v) <= 2.2),
          lambda u, v: WHITE if v < 0 else (BRIGHT if v == 0 else SHADE))                                  # spike
    return img

def stiletto():
    img = {p: c for p, c in load(PARTS + '/iron_knife_handle.png').items() if uv(*p)[0] <= 11.5}
    def guard(u, v):                                                                       # one piece: bar with swept-up ends
        bend = max(0, abs(v) - 4) * .3
        return abs(v) <= 9.5 and 11 + bend <= u <= 14.2 + bend
    metal(img, guard, lambda u, v: LIGHT if v < 0 else MID if v < 4 else SHADE)
    metal(img, lambda u, v: 13.5 <= u <= 28 and abs(v) <= (2.2 if u < 23 else max(1.0, 2.2 * (28 - u) / 5)),
          lambda u, v: WHITE if v < 0 else (LIGHT if v == 0 else SHADE))                                    # needle
    return img

def greataxe():
    old = load(SRC + '/iron_battleaxe.png')
    img = {(x, y): c for (x, y), c in old.items() if uv(x, y)[0] <= 27 and (abs(uv(x, y)[1]) <= 2 or uv(x, y)[0] <= 18)}          # its haft
    haft = {int(uv(*p)[0] * 2): [] for p in img}
    for (x, y), c in list(img.items()):
        if 18 <= uv(x, y)[0] <= 25 and abs(uv(x, y)[1]) <= 2:
            for k in (7, 13):
                if uv(x + k, y - k)[0] <= 42: img[(x + k, y - k)] = c
    metal(img, lambda u, v: 38 <= u <= 43.5 and abs(v) <= max(1.5, 3 * (43.5 - u) / 4), lambda u, v: MID)                                # cap
    LOW, HIGH = 21.0, 42.5
    def t(u): return (u - LOW) / (HIGH - LOW)
    def outer(u): return -(8 + 11 * math.sin(math.pi * min(1, max(0, t(u) * .92 + .04))) ** .75)            # cutting edge
    def inner(u):                                                                                           # back of the blade
        return -(5.0 + 9 * math.sin(math.pi * min(1, max(0, (t(u) - .06) / .9))) ** .9)
    def blade(u, v): return LOW <= u <= HIGH and outer(u) <= v <= min(max(inner(u), outer(u) + 5), -3)
    def neck(u, v): return -17 <= v <= 1 and 33 - (v + 8) * .08 - 3.2 <= u <= 37 + (v + 8) * .05
    def head(u, v):
        gnarl = 33 > u > 30.5 and v < outer(u) + 2                                                          # a bite out of the edge
        return (blade(u, v) or neck(u, v)) and not gnarl and u + v / 2 <= 45.5
    def shade(u, v):
        d = v - outer(u)
        if d <= 2.5: return WHITE
        if d <= 4: return BRIGHT
        if v > -5: return DARK
        return LIGHT if u > 33 else MID if d <= 6 else SHADE
    metal(img, head, shade)
    short = {p: c for p, c in img.items() if uv(*p)[0] < 15}
    for (x, y), c in img.items():
        if uv(x, y)[0] >= 17: short[(x - 2, y + 2)] = c
    return {(47 - y, 47 - x): c for (x, y), c in short.items()}         # mirrored across the haft

# tier colours: whatever each iron colour most often became on the existing weapons
tables = {}
for tier in ('diamond', 'netherite'):          # gold.py makes the gold ones
    seen = collections.defaultdict(collections.Counter)
    for f in glob.glob(f'{TEX}/iron_*.png'):
        other = f.replace('/iron_', f'/{tier}_')
        if not os.path.exists(other) or any(n in f for n in ('pike', 'stiletto', 'greataxe')): continue
        a, b = load(f), load(other)
        for p, c in a.items():
            if p in b: seen[c][b[p]] += 1
    tables[tier] = {c: n.most_common(1)[0][0] for c, n in seen.items()}
def lum(c): return .299 * c[0] + .587 * c[1] + .114 * c[2]
def remap(c, table):
    if c in table: return table[c]
    grey = [k for k in table if max(k[:3]) - min(k[:3]) < 12]
    return table[min(grey, key=lambda k: abs(lum(k) - lum(c)))] if max(c[:3]) - min(c[:3]) < 12 else c

def save(img, path):
    pngio.write(path, [[img.get((x, y), (0, 0, 0, 0)) for x in range(48)] for y in range(48)])
for name, make in (('pike', pike), ('stiletto', stiletto), ('greataxe', greataxe)):
    img = make()
    save(img, f'{TEX}/iron_{name}.png'); save(img, f'{SRC}/iron_{name}.png')
    for tier, table in tables.items():
        save({p: remap(c, table) for p, c in img.items()}, f'{TEX}/{tier}_{name}.png')
