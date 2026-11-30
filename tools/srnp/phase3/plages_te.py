"""plages_te.py <plages US (G racers)> <sortie TE> : les plages de la configuration G pour Tournament Edition.
Restauré dans TE : la mémoire basse des sièges, les données et la BSS du DOL de TE, le tas ; sauf ce que G
laisse au système sur l'US, traduit par la carte US -> TE (srnp_game_te.inc) : la BSS système (US
0x801ADE00-0x8021B8C0 -> TE 0x804B6B40-0x805249C0, même décalage par morceaux), les petites données que G ne
restaure pas (mot par mot), les tampons du son de la BSS du REL ; la pile du thread principal de TE et la
BSS système qui la suit (0x805E3108-0x805E7C40 : XFB, horloges, son, vu le 30/11). Dans la zone r13 de TE
(0x8042DA60-0x8042EB40), seuls les mots du jeu connus (les petites données que G restaure sur l'US,
traduites par la carte, par sda_te.json et fenetres_te.json, faits par sda_te.py et fenetres_te.py)."""
import sys, json
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from te_map import at
us_txt, out = sys.argv[1], sys.argv[2]
us = [tuple(int(x, 16) for x in p.split('-')) for p in open(us_txt).read().strip().split(',')]
def restored_us(a):
    return any(s <= a < e for s, e in us)
excl = []  # plages TE non restaurées
excl.append((0x804B6B40, 0x805249C0, 'BSS système (US 0x801ADE00-0x8021B8C0)'))
excl.append((0x805DF0B4, 0x805E3108, 'pile du thread principal'))
excl.append((0x805E3108, 0x805E7C40, 'BSS système après la pile'))
R13Z = (0x8042DA60, 0x8042EB40)
excl.append((R13Z[0], R13Z[1], 'zone r13 (les mots du jeu remis plus bas)'))
here = os.path.dirname(os.path.abspath(__file__))
def table(name):
    p = os.path.join(here, name)
    if not os.path.exists(p):
        return {}
    v = json.load(open(p))
    return {int(k, 16): int((x[0] if isinstance(x, list) else x), 16) for k, x in v.items()}
sda, fen = table('sda_te.json'), table('fenetres_te.json')
white = set()
for a in range(0x8021B8C0, 0x8021C340, 4):
    if restored_us(a):
        t = at(a) or sda.get(a) or fen.get(a)
        if t and R13Z[0] <= t < R13Z[1]:
            white.add(t & ~3)
# les tampons du son de la BSS du REL (US, non restaurés par G)
rel = [(0x805FB080, 0x806B5774)]
a = 0x805FB080
while a < 0x806B5774:
    if not restored_us(a):
        b = a
        while b < 0x806B5774 and not restored_us(b):
            b += 4
        t, t2 = at(a), at(b - 4)
        excl.append((t, t2 + 4, 'BSS du REL US %08X-%08X' % (a, b)))
        a = b
    else:
        a += 4
# les petites données US que G ne restaure pas, mot par mot
unmapped = []
words = []
for a in range(0x8021B8C0, 0x8021CFA4, 4):
    if restored_us(a):
        continue
    t = at(a)
    if t is None:
        unmapped.append(a)
    else:
        words.append(t)
words.sort()
i = 0
while i < len(words):
    j = i
    while j + 1 < len(words) and words[j + 1] == words[j] + 4:
        j += 1
    excl.append((words[i], words[j] + 4, 'petites données système'))
    i = j + 1
# l'univers TE : la mémoire basse des sièges, données + BSS + tas
universe = [(0x80002BF0, 0x80002D80), (0x80351DE0, 0x81800000)]
cuts = sorted((s, e) for s, e, _ in excl)
ranges = []
for s, e in universe:
    cur = s
    for cs, ce in cuts:
        if ce <= cur or cs >= e:
            continue
        if cs > cur:
            ranges.append((cur, cs))
        cur = max(cur, ce)
    if cur < e:
        ranges.append((cur, e))
w = sorted(white)
i = 0
while i < len(w):
    j = i
    while j + 1 < len(w) and w[j + 1] == w[j] + 4:
        j += 1
    ranges.append((w[i], w[j] + 4))
    i = j + 1
ranges.sort()
open(out, 'w').write(','.join('%08X-%08X' % r for r in ranges))
print(len(ranges), 'plages restaurées ;', sum(e - s for s, e in ranges), 'octets')
for s, e, k in sorted(excl):
    if e - s >= 0x100 or 'pile' in k or 'BSS' in k:
        print('  non restauré %08X-%08X %s' % (s, e, k))
print('  + %d plages de petites données système ; %d mots US sans adresse TE : %s' % (
    sum(1 for x in excl if 'petites' in x[2]), len(unmapped), ' '.join('%08X' % a for a in unmapped[:24])))
print('  graine de rand() TE 0x8042DBF0 restaurée :', any(s <= 0x8042DBF0 < e for s, e in ranges))
