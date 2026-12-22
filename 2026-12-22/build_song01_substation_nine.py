"""Song 01 (2026-12-22): 'Substation Nine' - progressive groove metal / Tool-influenced riff battle in 4/4, 110 BPM, 82 bars = 2:58.9.
C Dorian (C D Eb F G A Bb; A natural = Dorian 6th). Diatonic power chords only: C5, D5, Eb5, F5, G5, Bb5 (no A5: E natural is outside).
Tuning: Drop C guitars (D4 A3 F3 C3 G2 C2, MIDI [62,57,53,48,43,36]); 4-string Drop C bass (F2 C2 G1 C1, MIDI [41,36,31,24]).
Tracks: Distortion Rhythm Guitar (30), Lead Guitar (29), Picked Bass (34), Drums (ch 9), Voice (53, lyrics).
Docs: Real Rhythm Guitar (Lizzio) - palm-mute chug cells with rests before accents, accents, dynamic contrast, pushed phrase endings;
Sixteenth-Note Permutations - varied 2+3 / 3+2 16th-QUINTUPLET (5:4) hit/chug/rest cells answered by open quarter power chords;
Polymeter - 3-against-4 accent cycle (every 3rd sixteenth) in the pre-choruses; Slow Triplets - half-time breakdown in quarter- & half-note triplets.
Tool 'Schism'-style trade (bars 53-60): bass leads odd bars alone, guitar answers even bars; bass drops pushes/fills into guitar rests.
Story: Electrician Ivo works the storm shift alone in an aging hydro substation on the Drava as freezing rain coats the ceramic insulators;
he tracks the five-pulse arc hum on the main transformer and trips the bypass breakers by hand before the grid blacks out the valley."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import (Riff, derive_harmony, auto_bass, make_dh, make_kit,
                      K_, SN, SS, HAT, OHAT, RIDE, CRASH, CHINA, T1, T2, T3, Q, S, QU, QT, HT)
from day15kit import spec, sing as vsing, play

TEMPO = 110
SCALE = [0, 2, 3, 5, 7, 9, 10]            # C D Eb F G A Bb (C Dorian)
DROPC = [62, 57, 53, 48, 43, 36]          # D4 A3 F3 C3 G2 C2 (Drop C, high -> low)
BASSB = [41, 36, 31, 24]                  # F2 C2 G1 C1 (Drop C bass, high -> low)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '01_Substation_Nine_groove-metal_C-dorian_drop-C.gp5')

reset(); SEC = {}
def sec(name, n):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter='4/4')

sec('Intro: storm shift on the Drava', 4)                # 1-4
sec('Riff 1: five-pulse arc hum', 8)                     # 5-12
sec('Verse 1: Ivo walks the line', 8)                    # 13-20
sec('Pre-chorus 1: three-against-four sleet', 4)         # 21-24
sec('Chorus 1: Substation Nine', 8)                      # 25-32
sec('Verse 2: frost on the busbars', 8)                  # 33-40
sec('Pre-chorus 2: the arc burns blue', 4)               # 41-44
sec('Chorus 2: Substation Nine', 8)                      # 45-52
sec('Trade: bass vs guitar (Schism-style 4/4)', 8)       # 53-60
sec('Breakdown: half-time triplet breakers', 8)          # 61-68
sec('Final chorus: the valley stays lit', 8)             # 69-76
sec('Outro: Nine sleeps', 6)                             # 77-82
NB = len(gpcore.BARS); assert NB == 82
INTRO, RIFF1, V1, P1, C1, V2, P2, C2, TR, BRK, CF, OUTRO = SEC.values()

rg = TrackBuilder(DROPC, 'Distortion Rhythm Guitar (Drop C)')
lg = TrackBuilder(DROPC, 'Lead Guitar (Drop C)')
ba = TrackBuilder(BASSB, 'Picked Bass (Drop C)')
dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(DROPC, 'Voice')

bh = Hand(ba, 0, 12, 2)
lh = Hand(lg, 7, 15, 10)
V  = Voice(vo, Hand(vo, 0, 15, 5))

# Drop C one-finger / low-fret diatonic power chords (frets 0-5); lower case = 2-note palm-muted chug
SH = {
    'C': rg.shape(['x', 'x', 'x', 0, 0, 0]), 'c': rg.shape(['x', 'x', 'x', 'x', 0, 0]),   # C5:  C2 G2 C3
    'D': rg.shape(['x', 'x', 'x', 2, 2, 2]), 'd': rg.shape(['x', 'x', 'x', 'x', 2, 2]),   # D5:  D2 A2 D3
    'E': rg.shape(['x', 'x', 'x', 3, 3, 3]), 'e': rg.shape(['x', 'x', 'x', 'x', 3, 3]),   # Eb5: Eb2 Bb2 Eb3
    'F': rg.shape(['x', 'x', 'x', 5, 5, 5]), 'f': rg.shape(['x', 'x', 'x', 'x', 5, 5]),   # F5:  F2 C3 F3
    'G': rg.shape(['x', 'x', 2, 2, 0, 'x']), 'g': rg.shape(['x', 'x', 'x', 2, 0, 'x']),   # G5:  G2 D3 G3
    'B': rg.shape(['x', 'x', 5, 5, 3, 'x']), 'b': rg.shape(['x', 'x', 'x', 5, 3, 'x']),   # Bb5: Bb2 F3 Bb3
}
LABEL = {'C': 'C5', 'D': 'D5', 'E': 'Eb5', 'F': 'F5', 'G': 'G5', 'B': 'Bb5'}
CHORD = {'C': 'Cm', 'c': 'Cm', 'D': 'Dm', 'd': 'Dm', 'E': 'Eb', 'e': 'Eb',
         'F': 'F', 'f': 'F', 'G': 'Gm', 'g': 'Gm', 'B': 'Bb', 'b': 'Bb'}
# Bass roots/fifths >= a 4th below the guitar's lowest note
ROOT  = {'Cm': 'C1', 'Dm': 'D1', 'Eb': 'Eb1', 'F': 'F1', 'Gm': 'G1', 'Bb': 'Bb1'}
FIFTH = {'Cm': 'G1', 'Dm': 'A1', 'Eb': 'Bb1', 'F': 'C2', 'Gm': 'D2', 'Bb': 'F2'}
APPROACH = {   # half / whole steps into each root
    'C1': ['D1'], 'D1': ['C1', 'Eb1'], 'Eb1': ['D1', 'F1'], 'F1': ['Eb1', 'G1'],
    'G1': ['F1', 'A1'], 'Bb1': ['A1', 'C2'],
}

rf = Riff(rg, SH, LABEL, NB, dead='c')
rf.R = {
    'I1': 'C--- ---- ---- ----',
    'I2': 'E--- ---- ---- ----',
    # THE hook: palm-muted 16th-quintuplets (5:4) in alternating 2+3 / 3+2 hit/chug/rest cells, answered by open quarter power chords
    'H1': '5C.Cc. 5cc.B. C--- E---',
    'H2': '5C.Cc. 5cc.B. B--- C---',
    'H3': '5.Cc.C 5B..Cc F--- G---',
    'H4': '5C..Cc 5c.Cc. E--- B---',
    'H5': '5C.Cc. 5cc.B. D--- B---',
    'H6': '5.Cc.C 5c.Ec. B--- C---',
    # Verse 1: sparse palm-muted quarters, rest on beat 3 (bass fills it)
    'V1_C': 'C... c... .... c...', 'V1_E': 'E... e... .... e...', 'V1_B': 'B... b... .... b...',
    'V1_F': 'F... f... .... f...', 'V1_G': 'G... g... .... g...',
    # Verse 2: 16th-permutation pushes (rest before accent)
    'V2_C': 'C..c ..c. .... C..c', 'V2_E': 'E..e ..e. .... E..e', 'V2_B': 'B..b ..b. .... B..b',
    'V2_F': 'F..f ..f. .... F..f', 'V2_G': 'G..g ..g. .... G..g',
    # Pre-chorus: 3-against-4 polymeter accent cycle (every 3rd sixteenth across 4 bars)
    'PC1': 'G..g ..G. .g.. G..g',
    'PC2': '..F. .f.. F..f ..F.',
    'PC3': '.E.. e..E ..e. .E..',
    'PC4': 'B..b ..B. B--- B---',
    # Chorus: open ringing power chords + quintuplet turnaround
    'CH_C': 'C--- C--- C..c C---', 'CH_E': 'E--- E--- E..e E---', 'CH_B': 'B--- B--- B..b B---',
    'CH_F': 'F--- F--- F..f F---', 'CH_G': 'G--- G--- G..g G---',
    'CH_Q': '5C.Cc. 5cc.C. B--- B---',
    # Trade answers (even bars) - each leaves a gap for the bass
    'TR1': '5C.Cc. 5cc.B. C--- ....',
    'TR2': '5.Cc.C 5E..Cc B--- ....',
    'TR3': '5C..Cc 5c.Fc. G--- ....',
    'TR4': '5C.Cc. 5cc.B. E--- B---',
    # Breakdown: half-time quarter-note triplets (T) & half-note triplets (H)
    'BK1': 'TCCc C--- ....', 'BK2': 'HEEe',
    'BK3': 'TFFf F--- ....', 'BK4': 'HBBb',
    'BK5': 'TCCc C--- ....', 'BK6': 'HGGg',
    'BK7': 'TDDd D--- ....', 'BK8': 'B--- ---- .... ....',
    'OUT1': '5C.Cc. 5cc.B. C--- ....',
    'OUT2': '5.Cc.C 5B..Cc E--- ....',
    'OUT3': 'C--- ---- ---- ....',
}

rf.play(INTRO,     'I1', vel=(103, 79), ring=True)
rf.play(INTRO + 1, 'I2', vel=(103, 79), ring=True)
rf.play(INTRO + 2, 'H1', vel=(119, 95))
rf.play(INTRO + 3, 'H4', vel=(127, 95))
for i, pat in enumerate(['H1', 'H2', 'H3', 'H4', 'H1', 'H5', 'H6', 'H4']):
    rf.play(RIFF1 + i, pat, vel=(127, 95))
VPROG = ['C', 'E', 'C', 'B', 'C', 'F', 'G', 'B']
for i, c in enumerate(VPROG):
    rf.play(V1 + i, 'V1_' + c, vel=(111, 79))
    rf.play(V2 + i, 'V2_' + c, vel=(111, 79))
for P in (P1, P2):
    for i, pat in enumerate(['PC1', 'PC2', 'PC3', 'PC4']):
        rf.play(P + i, pat, vel=(127, 95))
CHP = ['CH_C', 'CH_E', 'CH_B', 'CH_Q', 'CH_C', 'CH_F', 'CH_G', 'CH_Q']
for C in (C1, C2, CF):
    for i, pat in enumerate(CHP):
        rf.play(C + i, pat, vel=(127, 95), ring=(pat != 'CH_Q'))
# Trade: guitar answers on even bars only (odd bars = bass solo)
for i, pat in enumerate(['TR1', 'TR2', 'TR3', 'TR4']):
    rf.play(TR + 2 * i + 1, pat, vel=(127, 95))
for i in range(8):
    rf.play(BRK + i, 'BK%d' % (i + 1), vel=(127, 95), ring=(i == 7))
for i, pat in enumerate(['H1', 'H2', 'OUT1', 'OUT2', 'OUT1', 'OUT3']):
    rf.play(OUTRO + i, pat, vel=(127 - i * 5, 95 - i * 3), ring=(i == 5))
rf.run()

H = {}
TRADE_CH = ['Cm', 'F', 'Gm', 'Bb']
for i in range(4):
    H[TR + 2 * i] = [(0, TRADE_CH[i])]
derive_harmony(H, rf, CHORD, ROOT, FIFTH, 'Cm', NB)

# ---------------- Lead Guitar ----------------
def lp(bar, s, vel=103, **kw):
    play(lg, lh, bar, s, vel, **kw)

lp(INTRO,     'C5:4 G4:4 Eb5:4 D5:4', 87, ring=True)
lp(INTRO + 1, 'Bb4:4 G4:4 Eb5:4 C5:4', 87, ring=True)
# Riff 1 second half: answering 'arc-hum' motif in the quarter-chord space
lp(RIFF1 + 4, 'r:8 G4:2 F4:2 C4:4', 103)
lp(RIFF1 + 5, 'r:8 F4:2 D4:2 C5:4', 103)
lp(RIFF1 + 6, 'r:8 F4:2 C5:2 D5:4', 103)
lp(RIFF1 + 7, 'r:8 Eb5:2 C5:2 Bb4:4', 103)

def lead_chorus(bar):
    lp(bar,     'G4:8 F4:8', 87, ring=True)
    lp(bar + 1, 'G4:8 Bb4:8', 87, ring=True)
    lp(bar + 2, 'C5:8 F4:8', 87, ring=True)
    lp(bar + 3, 'G4:2 F4:2 G4:2 C5:2 r:8', 103)
    lp(bar + 4, 'G4:8 F4:8', 87, ring=True)
    lp(bar + 5, 'F4:8 C5:8', 87, ring=True)
    lp(bar + 6, 'Bb4:8 G4:8', 87, ring=True)
    lp(bar + 7, 'F4:2 G4:2 C5:2 D5:2 r:8', 103)
for C in (C1, C2, CF): lead_chorus(C)

# Breakdown solo: quarter-note & half-note triplets
lp(BRK,     'G4:q3 Bb4:q3 C5:q3 D5:4 C5:4', 111)
lp(BRK + 1, 'Eb5:h3 C5:h3 Bb4:h3', 111)
lp(BRK + 2, 'F4:q3 A4:q3 C5:q3 D5:4 C5:4', 111)
lp(BRK + 3, 'D5:h3 C5:h3 F4:h3', 111)
lp(BRK + 4, 'D5:q3 C5:q3 Bb4:q3 G4:8', 111)
lp(BRK + 5, 'Bb4:h3 C5:h3 D5:h3', 111)
lp(BRK + 6, 'C5:q3 A4:q3 F4:q3 D4:4 C4:4', 111)
lp(BRK + 7, 'F4:8 D5:8', 103, ring=True)

lp(OUTRO,     'r:8 G4:2 F4:2 C4:4', 103)
lp(OUTRO + 1, 'r:8 F4:2 D4:2 C5:4', 95)

# ---------------- Voice & original lyrics ----------------
VM = [
    'G4:2 Bb4:2 C5:2 Bb4:2 G4:4 r:4',   # C5
    'Bb4:2 G4:2 F4:2 Eb4:2 F4:4 r:4',   # Eb5
    'G4:2 Bb4:2 D5:2 C5:2 Bb4:4 r:4',   # C5
    'C5:4 Bb4:2 F4:4 r:6',              # Bb5
    'G4:2 D5:2 C5:2 Bb4:2 G4:4 r:4',    # C5
    'C5:2 A4:2 G4:2 F4:2 Eb4:4 r:4',    # F5
    'F4:2 Bb4:2 C5:2 D5:2 Bb4:4 r:4',   # G5
    'C5:4 Bb4:2 F4:4 r:6',              # Bb5
]
VV1 = ['Sleet glas-ses the wires', 'I-vo walks the line', 'In-su-la-tors crack', 'one man shift',
       'Sub-sta-tion Nine hums', 'five pulse in the arc', 'trans-form-er sings low', 'count to five']
VV2 = ['Frost on the bus-bars', 'gau-ges shiv-er red', 'val-ley lights hang on', 'by a thread',
       'Hum, hum, hum, hum, crack', 'I-vo grabs the switch', 'by-pass break-ers wait', 'on his word']
for i in range(8):
    vsing(V, V1 + i, VM[i], VV1[i])
    vsing(V, V2 + i, VM[i], VV2[i])

PM = ['Bb4:4 D5:4 r:4 C5:4', 'C5:4 r:4 D5:4 C5:4', 'Bb4:4 Eb5:4 r:4 C5:4', 'C5:4 r:4 Bb4:4 F4:4']
for P, words in ((P1, ['Hear it pulse', 'five then rest', 'three on four', 'break the beat']),
                 (P2, ['Ice holds on', 'arc burns blue', 'hand on steel', 'trip it now'])):
    for i in range(4):
        vsing(V, P + i, PM[i], words[i])

def sing_chorus(bar, l4, l8):
    vsing(V, bar,     'G4:2 Bb4:2 C5:2 D5:2 G4:4 r:4', 'Sub-sta-tion Nine, hold')
    vsing(V, bar + 1, 'Eb5:4 C5:4 Bb4:4 r:4',          'five-pulse hum')
    vsing(V, bar + 2, 'F4:2 Bb4:2 C5:2 D5:2 C5:4 r:4', 'freez-ing rain on glass')
    vsing(V, bar + 3, 'r:8 C5:4 Bb4:4',                l4)
    vsing(V, bar + 4, 'D5:4 C5:2 Bb4:2 G4:4 Bb4:4',    'I-vo trips the line')
    vsing(V, bar + 5, 'C5:2 Bb4:2 G4:2 F4:2 G4:4 r:4', 'dark-ness at the door')
    vsing(V, bar + 6, 'D5:2 C5:2 Bb4:2 C5:2 Bb4:4 r:4', 'keep the val-ley warm')
    vsing(V, bar + 7, 'r:8 C5:4 Bb4:4',                l8)
sing_chorus(C1, 'hold on', 'trip now')
sing_chorus(C2, 'ice sings', 'lights stay')
sing_chorus(CF, 'grid holds', 'dawn comes')
vsing(V, OUTRO + 5, 'C5:8 G4:4 r:4', 'Nine sleeps')

# ---------------- Bass ----------------
MANUAL = {}
MANUAL[INTRO]     = [(0, 8 * S, 'C1'), (12 * S, 2 * S, 'G1'), (14 * S, 2 * S, 'F1')]
MANUAL[INTRO + 1] = [(0, 8 * S, 'Eb1'), (12 * S, 2 * S, 'Bb1'), (14 * S, 2 * S, 'Eb1')]
# Trade: bass LEADS odd bars alone (on-beat root/5th, off-beat steps)
MANUAL[TR]     = [(0, 4 * S, 'C1'), (4 * S, 2 * S, 'G1'), (6 * S, 2 * S, 'F1'), (8 * S, 2 * S, 'G1'),
                  (10 * S, 2 * S, 'Bb1'), (12 * S, 2 * S, 'C2'), (14 * S, 2 * S, 'D1')]
MANUAL[TR + 2] = [(0, 4 * S, 'F1'), (4 * S, 2 * S, 'C2'), (6 * S, 2 * S, 'Bb1'), (8 * S, 2 * S, 'C2'),
                  (10 * S, 2 * S, 'D2'), (12 * S, 4 * S, 'C2')]
MANUAL[TR + 4] = [(0, 4 * S, 'G1'), (4 * S, 2 * S, 'D2'), (6 * S, 2 * S, 'C2'), (8 * S, 2 * S, 'D2'),
                  (10 * S, 2 * S, 'F1'), (12 * S, 2 * S, 'G1'), (14 * S, 2 * S, 'D1')]
MANUAL[TR + 6] = [(0, 4 * S, 'Bb1'), (4 * S, 2 * S, 'F1'), (6 * S, 2 * S, 'G1'), (8 * S, 2 * S, 'F1'),
                  (10 * S, 2 * S, 'Eb1'), (12 * S, 2 * S, 'F1'), (14 * S, 2 * S, 'D1')]

EXTRA = {}
for Vb in (V1, V2):
    EXTRA[Vb]     = [(8 * S, 2 * S, 'G1'), (10 * S, 2 * S, 'D1')]
    EXTRA[Vb + 2] = [(8 * S, 2 * S, 'G1'), (10 * S, 2 * S, 'D1')]
    EXTRA[Vb + 4] = [(8 * S, 2 * S, 'G1'), (10 * S, 2 * S, 'D1')]
    EXTRA[Vb + 6] = [(8 * S, 2 * S, 'D2'), (10 * S, 2 * S, 'F1')]
# fills inside the guitar's beat-4 gaps in the trade answers
EXTRA[TR + 1] = [(12 * S, 2 * S, 'C2'), (14 * S, 2 * S, 'Eb1')]
EXTRA[TR + 3] = [(12 * S, 2 * S, 'F1'), (14 * S, 2 * S, 'A1')]
EXTRA[TR + 5] = [(12 * S, 2 * S, 'D2'), (14 * S, 2 * S, 'C2')]

pushes = auto_bass(ba, bh, rf, H, CHORD, ROOT, FIFTH, APPROACH, SCALE, NB, MANUAL, EXTRA,
                   rubtracks=[rg, lg, vo], guitars=[rg], vel_hit=111)

# ---------------- Drums ----------------
DR = Drums(Q); dh = make_dh(DR)
kit = make_kit(dh, rf)
F1 = [SN, SN, T1, T2, T3]
F2 = [SN, T1, T2, T3, K_]
F3 = [T1, T1, T2, T3, SN]
F4 = [T1, T2, SN, T3, K_]

for b in (INTRO, INTRO + 1):
    b0 = BS(b)
    for k in range(4):
        dh(b0 + k * Q, [RIDE, T3] if k % 2 == 0 else [RIDE], 79)
    dh(b0 + 14 * S, [SN, T2], 95)
kit(INTRO + 2, cym=HAT, crash=True)
kit(INTRO + 3, cym=HAT, fill=F1)
for i in range(8):
    kit(RIFF1 + i, cym=OHAT if i % 2 else HAT, crash=(i in (0, 4)),
        fill=(F1 if i == 3 else (F2 if i == 7 else None)))
for i in range(8):
    kit(V1 + i, cym=HAT, crash=(i == 0), fill=(F1 if i == 3 else (F4 if i == 7 else None)))
PC_SLOTS = ([0, 3, 6, 9, 12, 15], [2, 5, 8, 11, 14], [1, 4, 7, 10, 13], [0, 3, 6, 8, 12])
for P, use_china in ((P1, False), (P2, True)):
    for i in range(4):
        b0 = BS(P + i)
        kit(P + i, cym=RIDE, crash=(i == 0), fill=(F3 if i == 3 else None))
        for sl in PC_SLOTS[i]:
            dh(b0 + sl * S, [CHINA, K_] if use_china else [RIDE, K_], 111)
for i in range(8):
    kit(C1 + i, cym=OHAT if i < 4 else RIDE, crash=(i in (0, 4)), fill=(F1 if i == 3 else (F2 if i == 7 else None)))
for i in range(8):
    kit(V2 + i, cym=HAT if i < 4 else RIDE, crash=(i == 0), fill=(F3 if i == 3 else (F2 if i == 7 else None)))
for i in range(8):
    kit(C2 + i, cym=OHAT if i < 4 else RIDE, crash=(i in (0, 4)), fill=(F1 if i == 3 else (F4 if i == 7 else None)))
# Trade: odd (bass) bars = sparse ride/rim + kick, even (guitar) bars = full kit
for i in range(8):
    b0 = BS(TR + i)
    if i % 2 == 0:
        for k in range(8):
            dh(b0 + k * 2 * S, [RIDE] + ([K_] if k in (0, 3 + (i // 2) % 2, 6) else []) + ([SS] if k in (2, 6) else []), 87 if k % 2 else 103)
    else:
        kit(TR + i, cym=CHINA if i == 7 else OHAT, crash=(i == 1), fill=(F3 if i == 3 else (F4 if i == 7 else None)))
for i in range(8):
    kit(BRK + i, feel='half', cym=CHINA if i < 7 else CRASH, crash=(i in (0, 4, 7)), fill=(F3 if i == 3 else (F1 if i == 6 else None)))
for i in range(8):
    kit(CF + i, cym=OHAT if i % 2 else RIDE, crash=(i in (0, 4)), fill=(F4 if i == 3 else (F2 if i == 7 else None)))
for i in range(4):
    kit(OUTRO + i, cym=RIDE if i >= 2 else OHAT, crash=(i == 0), fill=(F1 if i == 1 else (F2 if i == 3 else None)))
b0 = BS(OUTRO + 4)
dh(b0, [RIDE, K_], 87); dh(b0 + 2 * Q, [RIDE, SS], 79); dh(b0 + 3 * Q, [T3], 71)
dh(BS(OUTRO + 5), [K_, CRASH], 95)

DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Substation Nine', TEMPO,
      [(rg, 30, 0, False, 0), (lg, 29, 1, False, 0), (ba, 34, 2, False, 0),
       (dr, 0, 9, True, 0), (vo, 53, 3, False, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=3, rhythm_tracks=[1, 2], drum_track=4, vocal=True))
print('BUILT OK:', SEC, 'syllables=', V.count, 'bass_pushes=', pushes)
