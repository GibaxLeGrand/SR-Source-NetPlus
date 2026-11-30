"""sda_te.py : la carte des petites données US -> TE, lue dans le code : chaque instruction US d(r13) ou d(r2)
dont l'instruction TE (par la carte du code) est la même avec rA = r13/r2 donne l'adresse TE de la variable."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from te_map import at, te_word
src = open(r'D:\_SonicRidersSource\work\phase3\sdk_signatures.py', encoding='utf-8').read().split("\nif __name__")[0]
g = {}; a = sys.argv; sys.argv = a[:1]; exec(src, g); sys.argv = a
us_dol = g['Dol'](r'D:\_SonicRidersSource\work\combined\sys\main.dol')
R13_US, R2_US, R13_TE, R2_TE = 0x802238C0, 0x80224340, 0x8042DA60, 0x803ABC70
MEMOPS = set(range(32, 56)) | {14}  # lwz..stfdu, addi
found = {}
conflicts = 0
for b, s in us_dol.text():
    for x in range(b, b + s, 4):
        w = us_dol.word(x)
        if w is None or (w >> 26) not in MEMOPS:
            continue
        ra = (w >> 16) & 31
        if ra not in (13, 2):
            continue
        d = w & 0xFFFF; d = d - 0x10000 if d & 0x8000 else d
        us_addr = ((R13_US if ra == 13 else R2_US) + d) & 0xFFFFFFFF
        t = at(x)
        if t is None:
            continue
        tw = te_word(t)
        if tw is None or (tw >> 16) & 0xFFE0 != (w >> 16) & 0xFFE0 and (tw >> 26) != (w >> 26):
            continue
        if (tw >> 26) != (w >> 26) or ((tw >> 16) & 31) != ra:
            continue
        td = tw & 0xFFFF; td = td - 0x10000 if td & 0x8000 else td
        te_addr = ((R13_TE if ra == 13 else R2_TE) + td) & 0xFFFFFFFF
        if us_addr in found and found[us_addr] != te_addr:
            conflicts += 1
            continue
        found[us_addr] = te_addr
json.dump({'%08X' % k: '%08X' % v for k, v in sorted(found.items())}, open('sda_te.json', 'w'), indent=0)
print(len(found), 'variables, conflits', conflicts)
