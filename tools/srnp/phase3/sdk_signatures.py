"""Phase 3 : les fonctions du SDK de Nintendo dans le DOL de Sonic Riders, reconnues par les signatures de
Dolphin (Sys/totaldb.dsy : empreinte des opcodes de chaque fonction connue), puis les données qu'elles
touchent (lis/addi, lis/lwz..., accès relatifs à r13 et r2) : pour séparer, dans les données et la BSS du
DOL, l'état du SDK (OS, GX, VI, AI, DSP, DVD, PAD, CARD...) de celui du jeu.

python -I sdk_signatures.py <main.dol> <totaldb.dsy> <sortie.tsv>
Lecture seule des fichiers du jeu ; la sortie (adresses et noms du SDK) reste hors dépôt (work/phase3)."""
import struct
import sys
from collections import defaultdict


def sections(d):
    offs = struct.unpack('>18I', d[0:72])
    adrs = struct.unpack('>18I', d[72:144])
    sz = struct.unpack('>18I', d[144:216])
    return [(i < 7, o, a, s) for i, (o, a, s) in enumerate(zip(offs, adrs, sz)) if s]


class Dol:
    def __init__(self, path):
        self.d = open(path, 'rb').read()
        self.secs = sections(self.d)
        self.bss = struct.unpack('>II', self.d[0xD8:0xE0])

    def word(self, a):
        for _, o, b, s in self.secs:
            if b <= a < b + s:
                return struct.unpack('>I', self.d[o + a - b:o + a - b + 4])[0]
        return None

    def text(self):
        return [(b, s) for t, o, b, s in self.secs if t]


def checksum(words):
    """HashSignatureDB::ComputeCodeChecksum (Dolphin, SignatureDB.cpp)."""
    total = 0
    for opcode in words:
        op = opcode & 0xFC000000
        op2 = op3 = 0
        aux = op >> 26
        if aux == 4:
            op2 = opcode & 0x3F
            if op2 in (0, 8, 16, 21, 22):
                op3 = opcode & 0x7C0
        elif aux in (7, 8, 10, 11, 12, 13, 14, 15):
            op2 = opcode & 0x03FF0000
        elif aux in (19, 31, 63):
            op2 = opcode & 0x7FF
        elif aux == 59:
            op2 = opcode & 0x3F
            if op2 < 16:
                op3 = opcode & 0x7C0
        elif 32 <= aux < 56:
            op2 = opcode & 0x03FF0000
        total = (((total << 17) & 0xFFFE0000) | ((total >> 15) & 0x1FFFF)) & 0xFFFFFFFF
        total ^= (op | op2 | op3)
    return total


def load_dsy(path):
    d = open(path, 'rb').read()
    n = struct.unpack('<I', d[:4])[0]
    db = {}
    for i in range(n):
        c, s = struct.unpack('<II', d[4 + i * 136:12 + i * 136])
        name = d[12 + i * 136:4 + (i + 1) * 136].split(b'\0')[0].decode('latin-1')
        db.setdefault(c, []).append((s, name))
    return db


def functions(dol):
    """Débuts de fonctions : cibles des bl et premier mot de chaque section de code ; fin : le dernier blr
    avant le début suivant (approché)."""
    starts = set()
    for base, size in dol.text():
        starts.add(base)
        for a in range(base, base + size, 4):
            w = dol.word(a)
            if w is not None and w >> 26 == 18 and (w & 1):
                li = w & 0x03FFFFFC
                if li & 0x02000000:
                    li -= 0x04000000
                t = (li if w & 2 else a + li) & 0xFFFFFFFF
                if any(b <= t < b + s for b, s in dol.text()):
                    starts.add(t)
    starts = sorted(starts)
    out = []
    for i, s in enumerate(starts):
        limit = starts[i + 1] if i + 1 < len(starts) else s + 0x4000
        sec_end = next((b + z for b, z in dol.text() if b <= s < b + z), s)
        limit = min(limit, sec_end)
        end = None
        a = limit - 4
        while a >= s:
            if dol.word(a) == 0x4E800020:
                end = a + 4
                break
            a -= 4
        if end:
            out.append((s, end))
    return out


def data_refs(dol, start, end, r13, r2):
    """Adresses de données touchées par une fonction : lis rX,hi suivi d'un addi/ori/charge/rangement sur rX,
    et les accès d(r13) / d(r2)."""
    refs = set()
    hi = {}
    for a in range(start, end, 4):
        w = dol.word(a)
        if w is None:
            continue
        op = w >> 26
        rd, ra, imm = (w >> 21) & 31, (w >> 16) & 31, w & 0xFFFF
        simm = imm - 0x10000 if imm & 0x8000 else imm
        if op == 15 and ra == 0:
            hi[rd] = imm << 16
            continue
        if op in (14, 24) and ra in hi:
            v = (hi[ra] + (simm if op == 14 else imm)) & 0xFFFFFFFF
            refs.add(v)
            if rd != ra:
                hi.pop(rd, None)
            continue
        if 32 <= op <= 55:
            if ra == 13:
                refs.add((r13 + simm) & 0xFFFFFFFF)
            elif ra == 2:
                refs.add((r2 + simm) & 0xFFFFFFFF)
            elif ra in hi:
                refs.add((hi[ra] + simm) & 0xFFFFFFFF)
        if op not in (14, 24, 15) and rd in hi and op not in range(36, 56):
            hi.pop(rd, None)
    return refs


def main():
    """argv : <main.dol d'origine> <totaldb.dsy> <sortie.tsv> [<DOL combiné (DOL + REL)>]"""
    dol = Dol(sys.argv[1])
    db = load_dsy(sys.argv[2])
    r13, r2 = 0x802238C0, 0x80224340  # __init_registers de Sonic Riders US (0x80003324)
    found = []
    for s, e in functions(dol):
        words = [dol.word(a) for a in range(s, e, 4)]
        h = checksum(words)
        # (les fonctions de moins de 8 instructions ont des empreintes trop communes : écartées)
        if e - s < 32:
            continue
        for size, name in db.get(h, []):
            if size == e - s:
                found.append((s, e, name))
                break
    print(len(found), 'fonctions du SDK reconnues (8 instructions ou plus)')
    sdk_starts = {s for s, _, _ in found}
    lo, hi_ = 0x800E2F20, 0x8021CFA4
    owners = defaultdict(set)
    sdk_refs, game_refs = set(), set()
    for s, e, name in found:
        for v in data_refs(dol, s, e, r13, r2):
            if lo <= v < hi_:
                owners[v].add(name)
                sdk_refs.add(v)
    # Les autres fonctions (le jeu : le reste du DOL et, par le DOL combiné, le code du REL).
    full = Dol(sys.argv[4]) if len(sys.argv) > 4 else dol
    for s, e in functions(full):
        if s in sdk_starts:
            continue
        for v in data_refs(full, s, e, r13, r2):
            if lo <= v < hi_:
                game_refs.add(v)
    starts = sorted(sdk_refs | game_refs | {lo, hi_})
    spans = []
    for i in range(len(starts) - 1):
        a, b = starts[i], starts[i + 1]
        kind = 'mixte' if (a in sdk_refs and a in game_refs) else 'sdk' if a in sdk_refs else 'jeu' if a in game_refs else 'jeu'
        if spans and spans[-1][2] == kind and spans[-1][1] == a:
            spans[-1][1] = b
        else:
            spans.append([a, b, kind])
    with open(sys.argv[3], 'w', encoding='utf-8') as f:
        f.write('# fonctions du SDK\n')
        for s, e, name in found:
            f.write(f'F\t{s:08X}\t{e:08X}\t{name}\n')
        f.write('# données du DOL touchées par ces fonctions\n')
        for v in sorted(owners):
            f.write(f'D\t{v:08X}\t{",".join(sorted(owners[v]))[:200]}\n')
        f.write('# zones des données et de la BSS du DOL : sdk / jeu / mixte\n')
        for a, b, kind in spans:
            f.write(f'Z\t{a:08X}\t{b:08X}\t{kind}\n')
    total = defaultdict(int)
    for a, b, kind in spans:
        total[kind] += b - a
    print(len(owners), 'adresses de données touchées par le SDK ;', len(game_refs), 'par le jeu')
    print('octets :', dict(total), '; zones :', len(spans))


if __name__ == '__main__':
    main()
