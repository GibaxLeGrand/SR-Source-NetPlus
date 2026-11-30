"""Phase 3 : les plages du DOL à restaurer (l'état du jeu) et celles à laisser (l'état du SDK), pour
SRNP_ROLLBACK_RANGES. Une donnée du DOL (données, BSS, petites données) est au SDK si du code du SDK la
touche (le code du DOL entre 0x80009100 et 0x8004F100 : OS, DVD, VI, PAD, AX/DSP/AR, CARD, GX, bibliothèque C,
EXI, SI, TRK ; reconnu par les signatures de Dolphin, sdk_signatures.py) ; sinon au jeu (le REL, et le code du
jeu du DOL). Un objet va de son adresse référencée à la suivante (au plus 8 octets dans les petites
données). La pile du thread principal (0x8021CFA4-0x8022CFC0) n'est jamais restaurée.

python -I plages_jeu.py <DOL combiné> <sortie>"""
import sys

sys.argv, argv = sys.argv[:1], sys.argv
exec(open(__file__.replace('plages_jeu.py', 'sdk_signatures.py'), encoding='utf-8').read().split("\nif __name__")[0])

SDK_CODE = (0x80009100, 0x8004F100)
DATA = (0x800E2F20, 0x8021B8C0)   # données et BSS du DOL
SMALL = (0x8021B8C0, 0x8021CFA4)  # petites données (r13, r2)


def main():
    full = Dol(argv[1])
    r13, r2 = 0x802238C0, 0x80224340
    sdk, game = set(), set()
    for s, e in functions(full):
        refs = data_refs(full, s, e, r13, r2)
        (sdk if SDK_CODE[0] <= s < SDK_CODE[1] else game).update(refs)
    starts = sorted(v for v in (sdk | game) if DATA[0] <= v < SMALL[1])
    keep = []  # (début, fin) du jeu
    for i, v in enumerate(starts):
        end = starts[i + 1] if i + 1 < len(starts) else SMALL[1]
        if v >= SMALL[0]:
            end = min(end, v + 8)
        if v < SMALL[0] and end > SMALL[0]:
            end = SMALL[0]
        if v in sdk:
            continue
        keep.append((v, end))
    # (le début des données, avant la première référence : au jeu)
    if starts and starts[0] > DATA[0]:
        keep.insert(0, (DATA[0], starts[0]))
    merged = []
    for a, b in keep:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    merged += [[0x8022CFC0, 0x803FBD00], [0x805BCE98, 0x81800000]]
    text = ','.join(f'{a:08X}-{b:08X}' for a, b in merged)
    open(argv[2], 'w').write(text)
    dol_game = sum(b - a for a, b in merged if b <= SMALL[1])
    print(f'{len(merged)} plages ; du DOL : {dol_game} octets au jeu sur {SMALL[1] - DATA[0]}')


main()
