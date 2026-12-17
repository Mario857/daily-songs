"""Song 01 (2026-12-17): 'Iron Foundry' - groove metal, groove first, 4/4 throughout, 104 BPM, 78 bars = 3:00.0.
C# Phrygian (C# D E F# G# A B; D is the Phrygian b2, C#5 - D5 is the home move; no G#5 because D# is outside key).
Guitars in C# STANDARD (C#2 F#2 B2 E3 G#3 C#4, low to high): every open string is in C# Phrygian.
4-string Bass in C# STANDARD (C#1 F#1 B1 E2), an octave under the guitar.
Story: Marko's last night shift at the Karlovac iron foundry after forty winters on the ladle floor, pouring the final mould before the furnace cools forever.
Doc ideas & Mario preferences:
- Main hooky riff: palm-muted power-chord 16th-quintuplets with rests in alternating 2+3 / 3+2 accent cells ('5C.Cc.' / '5cc.C.' / '5D..Cc'), followed by open space and plain quarter-note chords; pass-to-pass permutations vary hit/chug/rest slots and accent groupings.
- Verses: plain palm-muted quarter notes (V1) and RRG syncopated dotted-8th pushes (V2) for contrast and space.
- Pre-chorus: Polymeter sheet's 3-against-4 accent cycle across 4/4 bars.
- Breakdown: Slow Triplets (quarter-note triplets T and half-note triplets H) in half-time feel.
- Bass: states the hook alone in the intro, drops short fills/pushes into guitar rests leading into accented beats, plus a Tool-like 4/4 Trade where bass leads and guitar answers."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import Riff, derive_harmony, auto_bass, make_dh, make_kit, K_, SN, SS, HAT, OHAT, RIDE, CRASH, CHINA, T1, T2, T3, Q, QU
from day15kit import spec, sing as vsing, play, S

TEMPO = 104
SCALE = [1, 2, 4, 6, 8, 9, 11]                         # C# D E F# G# A B
GTR = [61, 56, 52, 47, 42, 37]                         # C# standard, high -> low
BASSN = [40, 35, 30, 25]                               # 4-string C# standard bass (C#1 F#1 B1 E2)
STD = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '01_Iron_Foundry_groove-metal_C-sharp-phrygian_C-sharp-standard.gp5')

reset(); SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro: the ladle floor', 4)                       # 1
sec('Riff: the foundry hook (quintuplet cells)', 6)    # 5
sec('Verse 1: forty winters on the floor', 8)          # 11
sec('Pre-chorus 1 (3 against 4)', 4)                   # 19
sec('Chorus 1: pour the iron red', 8)                  # 23
sec('Verse 2: the last shift', 8)                      # 31
sec('Pre-chorus 2', 4)                                 # 39
sec('Chorus 2', 8)                                     # 43
sec('Trade: bass leads, guitar answers', 8)            # 51
sec('Breakdown: the final pour (half-time)', 8)        # 59
sec('Final chorus', 8)                                 # 67
sec('Outro: cold iron', 4)                             # 75
NB = len(gpcore.BARS); assert NB == 78
INTRO, RIFF, V1, P1, C1, V2, P2, C2, TRADE, BRK, CF, OUTRO = SEC.values()

rg = TrackBuilder(GTR, 'Rhythm Guitar (distortion)')
lg = TrackBuilder(GTR, 'Lead Guitar (overdrive)')
ba = TrackBuilder(BASSN, 'Bass (picked)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 3); lh = Hand(lg, 2, 18, 7)
V = Voice(vo, Hand(vo, 0, 14, 4))

def pc_low(r): return rg.shape(['x', 'x', 'x', r + 2, r + 2, r])
def pc_mid(r): return rg.shape(['x', 'x', r + 2, r + 2, r, 'x'])
SH = {
    'C': pc_low(0), 'D': pc_low(1), 'E': pc_low(3),
    'F': pc_mid(0), 'A': pc_mid(3), 'B': pc_mid(5),
    'c': rg.shape(['x'] * 5 + [0]), 'd': rg.shape(['x'] * 5 + [1]),
    'e': rg.shape(['x'] * 5 + [3]), 'f': rg.shape(['x'] * 4 + [0, 'x']),
    'a': rg.shape(['x'] * 4 + [3, 'x']), 'b': rg.shape(['x'] * 4 + [5, 'x']),
}
LABEL = {'C': 'C#5', 'D': 'D5', 'E': 'E5', 'F': 'F#5', 'A': 'A5', 'B': 'B5'}
CHORD = {k: LABEL[k.upper()] for k in SH}
ROOT = {'C#5': 'C#1', 'D5': 'D1', 'E5': 'E1', 'F#5': 'F#1', 'A5': 'A1', 'B5': 'B1'}
FIFTH = {'C#5': 'G#1', 'D5': 'A1', 'E5': 'B1', 'F#5': 'C#2', 'A5': 'E2', 'B5': 'F#1'}
APPROACH = {
    'C#1': ['D1', 'E1'], 'D1': ['C#1', 'E1'], 'E1': ['D1', 'F#1'],
    'F#1': ['E1', 'G#1'], 'A1': ['G#1', 'B1'], 'B1': ['A1', 'C#2'],
}

rf = Riff(rg, SH, LABEL, NB, dead='c')
rf.R = {
    # Hooky 16th-quintuplet riff: alternating 2+3 / 3+2 cells with rests + spacious quarter/dotted-quarter answers
    'qA': '5C.Cc. 5cc.C. D--- C---',
    'qB': '5C.Cc. 5D..Cc c... B---',
    'qC': '5.Cc.C 5cc.D. C... E---',
    'qD': '5C..Cc 5c.Cc. D--d C---',
    'qE': '5C.Cc. 5cc.C. E--- D---',
    'qF': '5c.C.c 5D..Cc C--- ....',

    # Verse 1: plain palm-muted quarter notes & generous rests
    'vC': 'C--- c... c--- ....',
    'vD': 'D--- d... C--- ....',
    'vE': 'E--- e... D--- ....',
    'vB': 'B--- b... C--- ....',

    # Verse 2: syncopated dotted-8th pushes (RRG L11/L18)
    'v2C': 'C--c ..c- C--- ....',
    'v2D': 'D--d ..c- C--- ....',
    'v2F': 'F--f ..e- E--- ....',
    'v2B': 'B--b ..d- C--- ....',

    # Pre-chorus: Polymeter 3-against-4 (3-eighth accents across 4/4: slots 0, 6, 12 | 2, 8, 14)
    'p1': 'F--- --E- ---- D---',
    'p2': '--C- ---- B--- --D-',
    'p3': 'F--- --E- ---- A---',
    'p4': '--B- ---- D--- ....',

    # Chorus: big open ringing power chords
    'cC': 'C--- c-C- D--- d-D-',
    'cE': 'E--- e-E- F--- f-F-',
    'cA': 'A--- a-A- B--- b-B-',
    'cD': 'D--- d-D- C--- c-C-',
    'cEnd': 'D--- B--- C--- ....',

    # Trade answers (guitar answers bass on even bars)
    'tr1': '5C.Cc. D--- 5cc.C. ....',
    'tr2': '5D..Cc E--- 5.Cc.C ....',
    'tr3': '5C.Cc. F--- 5D..Cc ....',
    'tr4': 'TDCC E--- D---',

    # Breakdown: half-time Slow Triplets (quarter-note triplets T + half-note triplets H) + quintuplet stabs
    'b1': '5C.Cc. c... TDCC',
    'b2': 'HCBD',
    'b3': '5D..Cc d... TEDC',
    'b4': 'HDCC',
    'b5': '5C.Cc. 5cc.D. TCBC',
    'b6': 'HFED',
    'b7': '5D..Cc 5c.Cc. TDCC',
    'b8': 'C--- .... .... ....',

    # Outro
    'o1': '5C.Cc. 5cc.C. D--- C---',
    'o2': 'C--- .... .... ....',
}

# Intro bars 3-4 (bars 1-2 are bass solo!)
rf.play(INTRO + 2, 'qA', (111, 87))
rf.play(INTRO + 3, 'qB', (111, 87))

for i, nm in enumerate(['qA', 'qB', 'qC', 'qD', 'qE', 'qF']):
    rf.play(RIFF + i, nm, (127, 95))

for i, nm in enumerate(['vC', 'vD', 'vC', 'vB', 'vC', 'vE', 'vD', 'vC']):
    rf.play(V1 + i, nm, (111, 87))

for i, nm in enumerate(['p1', 'p2', 'p3', 'p4']):
    rf.play(P1 + i, nm, (119, 95), ring=True)

for i, nm in enumerate(['cC', 'cE', 'cA', 'cD', 'cC', 'cE', 'cA', 'cEnd']):
    rf.play(C1 + i, nm, (127, 95), ring=True)

for i, nm in enumerate(['v2C', 'v2D', 'v2C', 'v2B', 'v2C', 'v2F', 'v2D', 'v2C']):
    rf.play(V2 + i, nm, (111, 87))

for i, nm in enumerate(['p1', 'p2', 'p3', 'p4']):
    rf.play(P2 + i, nm, (119, 95), ring=True)

for i, nm in enumerate(['cC', 'cE', 'cA', 'cD', 'cC', 'cE', 'cA', 'cEnd']):
    rf.play(C2 + i, nm, (127, 95), ring=True)

for i, nm in enumerate(['tr1', 'tr2', 'tr3', 'tr4']):
    rf.play(TRADE + 2 * i + 1, nm, (127, 95))

for i, nm in enumerate(['b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7', 'b8']):
    rf.play(BRK + i, nm, (127, 95), ring=(nm.startswith('H') or nm == 'b8'))

for i, nm in enumerate(['cC', 'cE', 'cA', 'cD', 'cC', 'cE', 'cA', 'cD']):
    rf.play(CF + i, nm, (127, 95), ring=True)

for i, nm in enumerate(['qA', 'qB', 'o1', 'o2']):
    rf.play(OUTRO + i, nm, (119, 95), ring=(i == 3))

rf.run()

H = {
    INTRO: [(0, 'C#5'), (8, 'D5'), (12, 'C#5')],
    INTRO + 1: [(0, 'C#5'), (4, 'D5'), (12, 'B5')],
    TRADE: [(0, 'C#5'), (8, 'D5')],
    TRADE + 2: [(0, 'C#5'), (8, 'E5')],
    TRADE + 4: [(0, 'C#5'), (8, 'F#5')],
    TRADE + 6: [(0, 'D5'), (8, 'B5')],
}
derive_harmony(H, rf, CHORD, ROOT, FIFTH, 'C#5', NB)

# ---------------- Lead Guitar (overdrive) ----------------
play(lg, lh, RIFF + 2, 'r:8 C#4:4 E4:4', 95)
play(lg, lh, RIFF + 3, 'r:8 D4:4 C#4:4', 95)
play(lg, lh, RIFF + 4, 'r:8 E4:4 D4:4', 95)
play(lg, lh, RIFF + 5, 'C#4:4 r:12', 95)

play(lg, lh, P2,     'F#4:6 E4:6 D4:4', 103)
play(lg, lh, P2 + 1, 'r:2 C#4:6 B3:6 D4:2', 103)
play(lg, lh, P2 + 2, 'F#4:6 E4:6 A4:4', 103)
play(lg, lh, P2 + 3, 'r:2 B4:6 A4:4 r:4', 103)

def chorus_lead(start, high=False):
    o4 = '4' if not high else '5'
    o3 = '3' if not high else '4'
    play(lg, lh, start,     f'C#{o4}:6 G#{o3}:2 D{o4}:6 A{o3}:2', 103)
    play(lg, lh, start + 1, f'E{o4}:6 B{o3}:2 F#{o4}:6 C#{o4}:2', 103)
    play(lg, lh, start + 2, f'A4:6 E4:2 B4:6 F#4:2', 103)
    play(lg, lh, start + 3, f'D{o4}:6 A{o3}:2 C#{o4}:6 G#{o3}:2', 103)
    play(lg, lh, start + 4, f'C#{o4}:4 G#{o3}:4 D{o4}:4 A{o3}:4', 103)
    play(lg, lh, start + 5, f'E{o4}:4 B{o3}:4 F#{o4}:8', 103)
    play(lg, lh, start + 6, f'A4:4 E4:4 B4:8', 103)
    play(lg, lh, start + 7, f'D{o4}:4 B{o3}:4 C#{o4}:4 r:4', 103)

chorus_lead(C1, high=False)
chorus_lead(C2, high=False)
chorus_lead(CF, high=True)

play(lg, lh, OUTRO + 2, 'r:8 D4:4 C#4:4', 95)
play(lg, lh, OUTRO + 3, 'C#4:4 r:12', 95)

# ---------------- Voice & Original Lyrics ----------------
vsing(V, V1,     'C#4:2 C#4:2 E4:4 G#3:4 r:4', 'For-ty win-ters')
vsing(V, V1 + 1, 'D4:2 D4:2 A3:4 G#3:4 r:4', 'on the la-dle')
vsing(V, V1 + 2, 'C#4:2 E4:2 G#4:4 E4:4 r:4', 'crane bells ring-ing')
vsing(V, V1 + 3, 'B3:4 F#3:4 G#3:4 r:4', 'through the dark')
vsing(V, V1 + 4, 'C#4:4 E4:4 G#4:4 r:4', 'last night shift')
vsing(V, V1 + 5, 'E4:2 E4:2 B3:4 A3:4 r:4', 'be-fore the cold')
vsing(V, V1 + 6, 'D4:2 D4:2 A3:4 G#3:4 r:4', 'wa-ter hits the')
vsing(V, V1 + 7, 'C#4:4 G#3:4 r:8', 'i-ron')

vsing(V, P1,     'F#4:4 F#4:2 E4:4 E4:2 D4:4', 'Pull the heav-y chain')
vsing(V, P1 + 1, 'r:2 C#4:4 C#4:2 B3:4 B3:2 D4:2', 'tip the cru-ci-ble')
vsing(V, P1 + 2, 'F#4:4 F#4:2 E4:4 E4:2 A4:4', 'glow-ing i-ron streams')
vsing(V, P1 + 3, 'r:2 B4:4 F#4:2 A4:4 r:4', 'burn-ing bright')

def sing_chorus(start, line8='we pour one more'):
    vsing(V, start,     'C#4:4 E4:4 D4:4 A3:4', 'Pour the i-ron')
    vsing(V, start + 1, 'E4:4 B3:4 F#4:4 C#4:4', 'red and burn-ing')
    vsing(V, start + 2, 'A4:4 E4:4 B4:4 F#4:4', 'let the fur-nace')
    vsing(V, start + 3, 'D4:4 A3:4 C#4:8', 'roar to-night')
    vsing(V, start + 4, 'C#4:4 G#3:4 D4:4 A3:4', 'for-ty win-ters')
    vsing(V, start + 5, 'E4:4 B3:4 F#4:8', 'on this floor')
    vsing(V, start + 6, 'A4:4 E4:4 B4:8', 'hold the moulds')
    vsing(V, start + 7, 'D4:2 D4:2 B3:4 C#4:4 r:4', line8)

sing_chorus(C1, 'we pour one more')

# Verse 2 (31-38)
vsing(V, V2,     'C#4:2 E4:2 G#4:4 E4:4 r:4', 'Mar-ko wipes his')
vsing(V, V2 + 1, 'D4:4 A3:4 C#4:4 r:4', 'black-ened sleeve')
vsing(V, V2 + 2, 'C#4:2 C#4:2 E4:4 G#3:4 r:4', 'once the hearth goes')
vsing(V, V2 + 3, 'B3:4 D4:4 C#4:4 r:4', 'cold at dawn')
vsing(V, V2 + 4, 'C#4:2 E4:2 G#4:4 E4:4 r:4', 'no-one lights the')
vsing(V, V2 + 5, 'F#4:4 E4:4 B3:4 r:4', 'brick a-gain')
vsing(V, V2 + 6, 'D4:2 A3:2 D4:4 C#4:4 r:4', 'so he signs his')
vsing(V, V2 + 7, 'C#4:4 G#3:4 r:8', 'name here')

vsing(V, P2,     'F#4:4 F#4:2 E4:4 E4:2 D4:4', 'Sparks like fall-ing snow')
vsing(V, P2 + 1, 'r:2 C#4:4 C#4:2 B3:4 B3:2 D4:2', 'ev-ery raf-ter beam')
vsing(V, P2 + 2, 'F#4:4 F#4:2 E4:4 E4:2 A4:4', 'one last glow-ing heat')
vsing(V, P2 + 3, 'r:2 B4:4 F#4:2 A4:4 r:4', 'til the dark')

sing_chorus(C2, 'save the last light')

# Breakdown chant (59-66)
vsing(V, BRK,     'r:8 D4:q3 C#4:q3 C#4:q3', 'Tip the steel')
vsing(V, BRK + 1, 'C#4:h3 B3:h3 D4:h3', 'hold the floor')
vsing(V, BRK + 2, 'r:8 E4:q3 D4:q3 C#4:q3', 'let it pour')
vsing(V, BRK + 3, 'D4:h3 C#4:h3 C#4:h3', 'one last time')
vsing(V, BRK + 5, 'F#4:h3 E4:h3 D4:h3', 'i-ron cools')

sing_chorus(CF, 'let it cool now')

# ---------------- Bass: Intro solo, Tool-style 4/4 Trade, and auto_bass fills into guitar rests ----------------
MANUAL = {b: [] for b in (INTRO, INTRO + 1, TRADE, TRADE + 2, TRADE + 4, TRADE + 6)}

# Intro solo (bars 1-2): bass states the quintuplet foundry hook alone
play(ba, bh, INTRO,     'C#1:5 r:5 C#1:5 C#1:5 r:5 C#1:5 C#1:5 r:5 C#1:5 r:5 D1:4 C#1:4', 111)
play(ba, bh, INTRO + 1, 'C#1:5 r:5 C#1:5 C#1:5 r:5 D1:5 r:5 r:5 C#1:5 C#1:5 G#1:2 A1:2 B1:4', 111)

# Tool-style 4/4 Trade (odd bars 51, 53, 55, 57): bass leads with syncopated C# Phrygian riff
play(ba, bh, TRADE,     'C#1:3 G#1:1 C#2:2 G#1:2 D1:3 A1:1 G#1:2 C#1:2', 119)
play(ba, bh, TRADE + 2, 'C#1:3 G#1:1 B1:2 G#1:2 E1:3 B1:1 A1:2 G#1:2', 119)
play(ba, bh, TRADE + 4, 'C#1:3 G#1:1 C#2:2 B1:2 F#1:3 C#2:1 B1:2 A1:2', 119)
play(ba, bh, TRADE + 6, 'D1:3 A1:1 D2:2 A1:2 B1:3 F#1:1 A1:2 G#1:2', 119)

EXTRA = {
    V1:     [(12 * S, 2 * S, 'G#1'), (14 * S, 2 * S, 'C#1')],
    V1 + 1: [(12 * S, 2 * S, 'A1'),  (14 * S, 2 * S, 'D1')],
    V1 + 3: [(12 * S, 2 * S, 'F#1'), (14 * S, 2 * S, 'B1')],
    V1 + 5: [(12 * S, 2 * S, 'B1'),  (14 * S, 2 * S, 'E1')],
    V2:     [(12 * S, 2 * S, 'G#1'), (14 * S, 2 * S, 'D1')],
    V2 + 2: [(12 * S, 2 * S, 'G#1'), (14 * S, 2 * S, 'B1')],
    V2 + 5: [(12 * S, 2 * S, 'C#2'), (14 * S, 2 * S, 'E1')],
}

pushes = auto_bass(ba, bh, rf, H, CHORD, ROOT, FIFTH, APPROACH, SCALE, NB, MANUAL, EXTRA,
                   rubtracks=[rg, lg, vo], guitars=[rg], vel_hit=111)

# ---------------- Drums: varied kit, locking with quintuplets, 3:4 polymeter, half-time triplets ----------------
DR = Drums(Q); dh = make_dh(DR)
kit = make_kit(dh, rf)
F1 = [SN, SN, T1, T2, T3]
F2 = [SN, T1, T2, T3, K_]
F3 = [T1, T1, T2, T3, SN]

# Intro bars 1-2: ride bell + floor tom heartbeat under bass solo
for b in (INTRO, INTRO + 1):
    b0 = BS(b)
    for k in range(4):
        dh(b0 + k * Q, [RIDE, T3] if k % 2 == 0 else [RIDE], 79)
    dh(b0 + 14 * S, [SN, T2], 95)

kit(INTRO + 2, cym=HAT, crash=True)
kit(INTRO + 3, cym=HAT, fill=F1)

for i in range(6):
    kit(RIFF + i, cym=OHAT if i % 2 else HAT, crash=(i == 0), fill=(F2 if i == 5 else None))

for i in range(8):
    kit(V1 + i, cym=HAT, crash=(i == 0), fill=(F1 if i == 3 else (F2 if i == 7 else None)))

for i in range(4):
    b0 = BS(P1 + i)
    kit(P1 + i, cym=RIDE, crash=(i == 0), fill=(F3 if i == 3 else None))
    for sl in ([0, 6, 12] if i % 2 == 0 else [2, 8, 14]):
        dh(b0 + sl * S, [CHINA if i == 3 else RIDE, K_], 111)

for i in range(8):
    kit(C1 + i, cym=RIDE if i < 4 else OHAT, crash=(i in (0, 4)), fill=(F1 if i == 3 else (F2 if i == 7 else None)))

for i in range(8):
    kit(V2 + i, cym=HAT, crash=(i == 0), fill=(F3 if i == 3 else (F2 if i == 7 else None)))

for i in range(4):
    b0 = BS(P2 + i)
    kit(P2 + i, cym=RIDE, crash=(i == 0), fill=(F3 if i == 3 else None))
    for sl in ([0, 6, 12] if i % 2 == 0 else [2, 8, 14]):
        dh(b0 + sl * S, [CHINA, K_], 111)

for i in range(8):
    kit(C2 + i, cym=OHAT if i < 4 else RIDE, crash=(i in (0, 4)), fill=(F1 if i == 3 else (F2 if i == 7 else None)))

for i in range(8):
    b = TRADE + i; b0 = BS(b)
    if i % 2 == 0:
        for sl in (0, 6, 8, 14): dh(b0 + sl * S, [K_, T3], 103)
        for sl in (4, 12): dh(b0 + sl * S, [SN, HAT], 111)
        for sl in (2, 10): dh(b0 + sl * S, [T2], 87)
    else:
        kit(b, cym=OHAT, crash=(i == 1), fill=(F2 if i == 7 else None))

for i in range(8):
    kit(BRK + i, feel='half', cym=CHINA if i < 7 else CRASH, crash=(i in (0, 4, 7)), fill=(F3 if i == 3 else (F1 if i == 6 else None)))

for i in range(8):
    kit(CF + i, cym=OHAT if i % 2 else RIDE, crash=(i in (0, 4)), fill=(F1 if i == 3 else (F2 if i == 7 else None)))

for i in range(3):
    kit(OUTRO + i, cym=RIDE, crash=(i == 0), fill=(F2 if i == 2 else None))
dh(BS(OUTRO + 3), [K_, CRASH, CHINA], 127)

DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Iron Foundry', TEMPO,
      [(rg, 30, 0, False, 0), (lg, 29, 1, False, 0), (ba, 34, 2, False, 0), (vo, 53, 3, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(4, V.text()),
      extra_cfg=dict(bass_track=3, rhythm_tracks=[1, 2], drum_track=5, vocal=True))
print(SEC, 'syllables', V.count, 'bass_pushes', pushes)
