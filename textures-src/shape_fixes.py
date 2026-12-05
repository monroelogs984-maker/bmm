# Shape changes of 2026-12-05, applied to every material. Needs uv() from new_weapons.py.
def longer(img, cut=30, n=4):
    out={p:c for p,c in img.items() if uv(*p)[0]<cut+n}
    for (x,y),c in img.items():
        if uv(x,y)[0]>=cut: out[(x+n,y-n)]=c
    assert all(0<=x<48 and 0<=y<48 for x,y in out)
    return out
def shorter(img, cut=22, n=1):
    out={p:c for p,c in img.items() if uv(*p)[0]<cut-n}
    for (x,y),c in img.items():
        if uv(x,y)[0]>=cut: out[(x-n,y+n)]=c
    return out
