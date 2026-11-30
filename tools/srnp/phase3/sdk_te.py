"""sdk_te.py <sortie.txt> : les fonctions du SDK dans le DOL de TE (signatures de Dolphin), et les mots des
petites données de TE (r13 = 0x8042DA60, r2 = 0x803ABC70, à 32 Ko près) qu'elles touchent."""
import sys
src = open(r'D:\_SonicRidersSource\work\phase3\sdk_signatures.py', encoding='utf-8').read().split("\nif __name__")[0]
g = {}; out = sys.argv[1]; sys.argv = sys.argv[:1]; exec(src, g)
dol = g['Dol'](r'D:\_SonicRidersSource\work\te\lad\sr-source\games\GXSRTE\sys\main.dol')
db = g['load_dsy'](r'D:\_SonicRidersSource\SR-Source-NetPlus\build\chassis\Sys\totaldb.dsy')
r13, r2 = 0x8042DA60, 0x803ABC70
found = []
for s, e in g['functions'](dol):
    if e - s < 32:
        continue
    h = g['checksum']([dol.word(a) for a in range(s, e, 4)])
    for size, name in db.get(h, []):
        if size == e - s:
            found.append((s, e, name)); break
print(len(found), 'fonctions du SDK reconnues ; de %08X à %08X' % (min(s for s, _, _ in found), max(e for _, e, _ in found)))
small = lambda v: (r13 - 0x8000 <= v < r13 + 0x8000) or (r2 - 0x8000 <= v < r2 + 0x8000)
refs = set()
for s, e, name in found:
    for v in g['data_refs'](dol, s, e, r13, r2):
        if small(v):
            refs.add(v)
open(out, 'w').write('\n'.join('%08X' % v for v in sorted(refs)))
print(len(refs), 'mots des petites données touchés par le SDK')
