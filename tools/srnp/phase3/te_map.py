"""te_map.py : charge la carte US -> TE (srnp_game_te.inc) et le DOL de TE ; at(us) comme At() du runtime."""
import re, struct
INC = r'D:\_SonicRidersSource\SR-Source-NetPlus\external\ModernGekko\src\runtime\srnp_game_te.inc'
ENTRIES = []
for line in open(INC, encoding='utf-8'):
    m = re.match(r'\{0x([0-9A-Fa-f]+)u, 0x([0-9A-Fa-f]+)u, 0x([0-9A-Fa-f]+)u\},\s*//\s*(\S*)', line.strip())
    if m:
        ENTRIES.append((int(m.group(1), 16), int(m.group(2), 16), int(m.group(3), 16), m.group(4)))
def at(us):
    for s, e, t, k in ENTRIES:
        if s <= us < e:
            return t + (us - s)
    return None
TE_DOL = r'D:\_SonicRidersSource\work\te\lad\sr-source\games\GXSRTE\sys\main.dol'
_d = open(TE_DOL, 'rb').read()
_off = struct.unpack('>18I', _d[0:72]); _addr = struct.unpack('>18I', _d[72:144]); _size = struct.unpack('>18I', _d[144:216])
def te_word(a):
    for i in range(18):
        if _size[i] and _addr[i] <= a < _addr[i] + _size[i]:
            o = _off[i] + a - _addr[i]
            return struct.unpack('>I', _d[o:o + 4])[0]
    return None
