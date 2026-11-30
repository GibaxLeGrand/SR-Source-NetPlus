"""Regroupe la liste « Par symbole » d'analyse_echantillons.py (--top grand) en familles.

usage: python -I familles_profil.py <profil_complet.txt>
Les appelants des symboles hors carte (memcpy de VCRUNTIME, code JIT) sont répartis d'après la section
« Appelants probables » quand elle les donne.
"""
import collections
import re
import sys

FAMILLES = [
    # (famille, motif sur le symbole) : le premier qui correspond l'emporte
    ("instantanés : Compare (test seul)", r"srnp::.*Compare\("),
    ("instantanés : RacersHash (test seul)", r"srnp::RacersHash"),
    ("instantanés : Save / Restore", r"srnp@@.*(Save|Restore)|srnp::.*\b(Save|Restore)\("),
    ("rollback, son, relais (srnp autre)", r"srnp|moderngekko::ModManager"),
    ("code du jeu (module)", r"^gGXEE8P_recomp\.dll"),
    ("cache d'instructions (dcbst/dcbf)", r"LineHoldsNoCode|HookCacheControl|InvalidateICache|OnICacheInvalidate|JitCache_Translate"),
    ("répartiteur StaticRecomp", r"StaticRecompCore::|ResolveNativeAddress|TranslateRelAddress|GetPPCState|System::GetInstance|SetPPCStateFrom"),
    ("tampon GPU (gather pipe, MMIO)", r"GPFifo|GatherPipe|MMU::|Memcheck|HookExternal|MMIO|GetPointerForRange"),
    ("son (DSP HLE, AI)", r"DSP::|AudioCommon|Mixer|SystemTimers|AudioInterface"),
    ("GPU émulé : décodage FIFO, registres", r"OpcodeDecoder|Fifo::|BPWritten|XFRegWritten|LoadXFReg|CPState|LoadCPReg|CommandProcessor|PixelEngine|BPMemory|XFMemory"),
    ("GPU émulé : sommets", r"VertexLoader|IndexGenerator|AddStrip|AddList|AddFan|AddQuad|VertexManagerBase|DataReader"),
    ("GPU émulé : textures, copies EFB", r"Texture|TMEM|GetHash64|EFB|TexDecoder|XXH"),
    ("GPU émulé : shaders, état", r"Shader|Pipeline|ShaderUid|SetConstants|Geometry|Statistics"),
    ("Vulkan (runner + pilote)", r"Vulkan::|nvoglv64|vk_|VKGfx|StreamBuffer"),
    ("CoreTiming, VI, autres périphériques", r"CoreTiming|VideoInterface|SerialInterface|ProcessorInterface|ExpansionInterface|DVD"),
    ("Windows (ntdll, kernel…)", r"^(ntdll|KERNEL|KERNELBASE|win32u|combase|WinTypes|ucrtbase|msvcrt|MSVCP140)"),
]

lignes = open(sys.argv[1], encoding="utf-8", errors="replace").read().splitlines()
debut = next(i for i, l in enumerate(lignes) if l.startswith("-- Par symbole"))
fin = next(i for i, l in enumerate(lignes) if l.startswith("-- Appelants"))
rx = re.compile(r"^\s*([0-9.]+) %\s+(\d+)\s+(.*)$")
syms = []
for l in lignes[debut + 1:fin]:
    m = rx.match(l)
    if m:
        syms.append((int(m.group(2)), m.group(3)))
# appelants des symboles hors carte
appelants = collections.defaultdict(list)
cur = None
for l in lignes[fin + 1:]:
    if l.startswith("  ") and not l.startswith("    ") and l.rstrip().endswith(":"):
        cur = l.strip().rsplit(" (", 1)[0]
        continue
    m = re.match(r"^\s+(\d+)\s+(.*)$", l)
    if m and cur:
        appelants[cur].append((int(m.group(1)), m.group(2)))

total = sum(n for n, _ in syms)
fam = collections.Counter()
detail = collections.defaultdict(collections.Counter)


def classer(sym):
    for nom, motif in FAMILLES:
        if re.search(motif, sym):
            return nom
    return None


for n, sym in syms:
    if sym in appelants:
        reste = n
        tot_app = sum(k for k, _ in appelants[sym])
        for k, app in appelants[sym]:
            part = round(n * k / max(tot_app, 1))
            f = classer(app) or "autre (runner)"
            fam[f] += part
            detail[f][sym + " <- " + app[:70]] += part
            reste -= part
        if reste:
            fam["non attribué (hors carte)"] += reste
            detail["non attribué (hors carte)"][sym] += reste
        continue
    f = classer(sym) or ("autre (runner)" if sym.startswith("moderngekko-run") else "autre")
    fam[f] += n
    detail[f][sym[:110]] += n

print(f"{total} relevés")
for f, n in fam.most_common():
    print(f"{100 * n / total:6.2f} %  {n:6d}  {f}")
    for s, k in detail[f].most_common(4):
        print(f"            {100 * k / total:5.2f} %  {s}")
