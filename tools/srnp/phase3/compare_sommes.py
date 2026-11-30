"""Compare les sommes du relais (lignes « [srnp relay] CK <frame> <somme> » de runner.log) de deux runs.

usage: python -I compare_sommes.py <run de référence> <run> [<run> ...]
Pour chaque run : sommes communes, égales, différentes (la première différence), et les frames absentes.
"""
import os
import re
import sys

RX = re.compile(r"\[srnp relay\] CK (\d+) ([0-9a-f]+)")


def lire(run):
    ck = {}
    with open(os.path.join(run, "runner.log"), encoding="utf-8", errors="replace") as f:
        for ligne in f:
            m = RX.search(ligne)
            if m:
                ck[int(m.group(1))] = m.group(2)
    return ck


ref = lire(sys.argv[1])
print(f"référence {os.path.basename(sys.argv[1].rstrip('/'))} : {len(ref)} sommes")
for run in sys.argv[2:]:
    ck = lire(run)
    communes = sorted(set(ref) & set(ck))
    diff = [f for f in communes if ref[f] != ck[f]]
    nom = os.path.basename(run.rstrip("/"))
    print(f"{nom} : {len(ck)} sommes, {len(communes)} communes, {len(communes) - len(diff)} égales, "
          f"{len(diff)} différentes" + (f" (première à la frame {diff[0]})" if diff else "")
          + (f", jusqu'à la frame {communes[-1]}" if communes else ""))
