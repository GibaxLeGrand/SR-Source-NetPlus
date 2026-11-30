"""fenetres_te.py : l'adresse TE des petites données US que la carte n'a pas, par fenêtres de code : une suite
de 10 instructions US autour de chaque accès d(r13)/d(r2), décalages et cibles masqués, retrouvée une seule fois
dans le code de TE ; l'instruction TE à la même place donne la variable (r13/r2 de TE + son décalage)."""
import sys, os, json, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from te_map import te_word
src = open(r'D:\_SonicRidersSource\work\phase3\sdk_signatures.py', encoding='utf-8').read().split("\nif __name__")[0]
g = {}; a = sys.argv; sys.argv = a[:1]; exec(src, g); sys.argv = a
us = g['Dol'](r'D:\_SonicRidersSource\work\combined\sys\main.dol')
R13_US, R2_US, R13_TE, R2_TE = 0x802238C0, 0x80224340, 0x8042DA60, 0x803ABC70
def mask(w):
    op = w >> 26
    if op in (16, 18):            # bc, b : la cible
        return w & (0xFFFF0000 if op == 16 else 0xFC000003)
    if op in (14, 15, 24, 25) or 32 <= op <= 55:  # addi, addis, ori, oris, chargements/rangements : le décalage
        return w & 0xFFFF0000
    return w
# le code de TE
d = open(r'D:\_SonicRidersSource\work\te\lad\sr-source\games\GXSRTE\sys\main.dol', 'rb').read()
offs = struct.unpack('>18I', d[0:72]); adrs = struct.unpack('>18I', d[72:144]); sz = struct.unpack('>18I', d[144:216])
te_text = []
for i in range(7):
    if sz[i]:
        te_text.append((adrs[i], [struct.unpack('>I', d[offs[i] + k:offs[i] + k + 4])[0] for k in range(0, sz[i], 4)]))
N, BEFORE = 10, 4
index = {}
for base, ws in te_text:
    m = [mask(w) for w in ws]
    for k in range(len(ws) - N):
        index.setdefault(tuple(m[k:k + N]), []).append(base + 4 * k)
need = set(int(x, 16) for x in sys.argv[1:]) if len(sys.argv) > 1 else None
res, votes = {}, {}
for b, s in us.text():
    if b >= 0x803FBD00:
        continue  # (le REL US : sa carte est là)
    for x in range(b, b + s, 4):
        w = us.word(x)
        if w is None or not ((w >> 26) in set(range(32, 56)) | {14}) or ((w >> 16) & 31) not in (13, 2):
            continue
        ra = (w >> 16) & 31
        dd = w & 0xFFFF; dd = dd - 0x10000 if dd & 0x8000 else dd
        var = ((R13_US if ra == 13 else R2_US) + dd) & 0xFFFFFFFF
        if need is not None and var not in need:
            continue
        win = [us.word(x - 4 * BEFORE + 4 * k) for k in range(N)]
        if None in win:
            continue
        hits = index.get(tuple(mask(v) for v in win), [])
        if len(hits) != 1:
            continue
        tw = te_word(hits[0] + 4 * BEFORE)
        if tw is None or (tw >> 26) != (w >> 26) or ((tw >> 16) & 31) != ra:
            continue
        td = tw & 0xFFFF; td = td - 0x10000 if td & 0x8000 else td
        tv = ((R13_TE if ra == 13 else R2_TE) + td) & 0xFFFFFFFF
        votes.setdefault(var, {}).setdefault(tv, 0)
        votes[var][tv] += 1
for var, v in votes.items():
    best = max(v, key=v.get)
    res['%08X' % var] = ['%08X' % best, v[best], len(v)]
json.dump(res, open('fenetres_te.json', 'w'), indent=0)
print(len(res), 'variables US retrouvées dans TE')
