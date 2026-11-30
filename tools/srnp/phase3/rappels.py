"""Phase 3 : les fonctions du jeu que le SDK appelle hors de la frame (rappels d'interruptions, alarmes,
threads, fins de DMA ou de lecture) : tout appel du code du jeu (le REL, le code du jeu du DOL) vers le code
du SDK (0x80009100-0x8004F100) qui passe en argument (r3-r8) l'adresse d'une fonction ; puis tout le code
que ces fonctions atteignent (appels bl), et les données qu'il touche.

python -I rappels.py <DOL combiné> <sortie.tsv>"""
import sys

sys.argv, argv = sys.argv[:1], sys.argv
exec(open(__file__.replace('rappels.py', 'sdk_signatures.py'), encoding='utf-8').read().split("\nif __name__")[0])

SDK = (0x80009100, 0x8004F100)


def bl_target(w, a):
    if w is None or w >> 26 != 18 or not (w & 1):
        return None
    li = w & 0x03FFFFFC
    if li & 0x02000000:
        li -= 0x04000000
    return (li if w & 2 else a + li) & 0xFFFFFFFF


def main():
    full = Dol(argv[1])
    texts = full.text()
    is_code = lambda v: any(b <= v < b + s for b, s in texts)
    funcs = functions(full)
    func_of = {}
    starts = sorted(s for s, _ in funcs)
    ends = dict(funcs)
    import bisect

    def owner(a):
        i = bisect.bisect_right(starts, a) - 1
        return starts[i] if i >= 0 else None

    callbacks = {}  # rappel -> [(site, cible SDK, registre)]
    for s, e in funcs:
        if SDK[0] <= s < SDK[1]:
            continue
        regs = {}
        for a in range(s, e, 4):
            w = full.word(a)
            if w is None:
                continue
            op, rd, ra, imm = w >> 26, (w >> 21) & 31, (w >> 16) & 31, w & 0xFFFF
            simm = imm - 0x10000 if imm & 0x8000 else imm
            if op == 15 and ra == 0:
                regs[rd] = imm << 16
                continue
            if op in (14, 24) and ra in regs and ra != 0:
                regs[rd] = (regs[ra] + (simm if op == 14 else imm)) & 0xFFFFFFFF
                continue
            t = bl_target(w, a)
            if t is not None:
                if SDK[0] <= t < SDK[1]:
                    for r in range(3, 9):
                        v = regs.get(r)
                        if v is not None and is_code(v) and not (SDK[0] <= v < SDK[1]):
                            callbacks.setdefault(v, []).append((a, t, r))
                regs = {k: v for k, v in regs.items() if k >= 14}
                continue
            if rd in regs and op not in range(36, 56):
                regs.pop(rd, None)
    # Les rappels ne sont la cible d'aucun bl : leur fin, le dernier blr avant la fonction suivante.
    all_starts = sorted(set(starts) | set(callbacks))
    for v in callbacks:
        if v in ends:
            continue
        i = bisect.bisect_right(all_starts, v)
        limit = all_starts[i] if i < len(all_starts) else v + 0x4000
        a = limit - 4
        while a > v and full.word(a) != 0x4E800020:
            a -= 4
        if a > v:
            ends[v] = a + 4
    # (faux rappels : un comparateur de qsort, des constantes qui tombent dans le code)
    for v in list(callbacks):
        if all(t == 0x8003C718 for _, t, _ in callbacks[v]) or v in (0x800E0000, 0x80550000):
            callbacks.pop(v)
    # Le code atteint par les rappels (hors SDK).
    reached = set()
    todo = list(callbacks)
    while todo:
        f = todo.pop()
        if f in reached or f not in ends:
            continue
        reached.add(f)
        for a in range(f, ends[f], 4):
            t = bl_target(full.word(a), a)
            if t is not None and t in ends and not (SDK[0] <= t < SDK[1]) and t not in reached:
                todo.append(t)
    r13, r2 = 0x802238C0, 0x80224340
    data = set()
    for f in reached:
        data |= data_refs(full, f, ends[f], r13, r2)
    with open(argv[2], 'w', encoding='utf-8') as out:
        for v, sites in sorted(callbacks.items()):
            out.write(f'R\t{v:08X}\t' + ' '.join(f'{a:08X}>{t:08X}:r{r}' for a, t, r in sites[:6]) + '\n')
        for f in sorted(reached):
            out.write(f'C\t{f:08X}\t{ends[f]:08X}\n')
        for v in sorted(data):
            out.write(f'D\t{v:08X}\n')
    print(len(callbacks), 'rappels ;', len(reached), 'fonctions atteintes ;', len(data), 'adresses de données')


main()
