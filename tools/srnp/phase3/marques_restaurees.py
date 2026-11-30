"""Les marques d'un test de rollback (marques.tsv : début, fin, fois) qui tombent dans les plages
restaurées (fichier de plages SRNP_ROLLBACK_RANGES), les autres n'étant que comparées.
   marques_restaurees.py <marques.tsv> <plages.txt>"""
import sys

marques, plages_txt = sys.argv[1], sys.argv[2]
plages = []
for morceau in open(plages_txt, encoding="ascii").read().strip().split(","):
    a, b = morceau.split("-")
    plages.append((int(a, 16), int(b, 16)))

def restauree(a):
    return any(d <= a < f for d, f in plages)

dedans, dehors = [], 0
for ligne in open(marques, encoding="ascii"):
    parts = ligne.split()
    if len(parts) < 3:
        continue
    d, f, n = int(parts[0], 16), int(parts[1], 16), int(parts[2])
    mots = [a for a in range(d, f, 4) if restauree(a)]
    if mots:
        dedans.append((mots[0], mots[-1] + 4, n, len(mots)))
    if len(mots) < (f - d) // 4:
        dehors += 1
for d, f, n, k in dedans:
    print(f"{d:08X}-{f:08X}\t{k} mot(s)\tjusqu'à {n} fois")
print(f"{len(dedans)} intervalle(s) restauré(s) différent(s) ; {dehors} intervalle(s) seulement comparé(s)")
