"""Song 01 (2026-12-23): 'Iron Timberline' - atmospheric stoner / progressive groove metal (Mastodon / Gojira / Tool-meets-Kyuss) in 4/4,
104 BPM, 79 bars = 3:02.3.
Key: A Aeolian (A B C D E F G). Diatonic power chords only: A5, C5, D5, E5, F5, G5 (no B5: F# is outside).
Tuning: D Standard guitars (D4 A3 F3 C3 G2 D2, MIDI [62,57,53,48,43,38]) - every open string is diatonic to A Aeolian;
4-string D Standard bass (F2 C2 G1 D1, MIDI [41,36,31,26]).
Tracks: Rhythm Guitar 1 (Distortion, 30), Guitar 2 lead / clean-arp contrast (Overdrive, 29), Picked Bass (34), Voice (53, lyrics), Drums (ch 9).
Docs: Sixteenth-Note Permutations -> 16th-QUINTUPLET (5:4) hit/chug/rest cells in alternating 2+3 / 3+2 groupings with rests, answered by
plain quarter / half power chords (space); Real Rhythm Guitar (Lizzio) -> accent vs palm-mute dynamics (127/95, 111/79), rests before accents;
Polymeter -> 3-against-4 (every 3rd sixteenth) accents in guitar + china/ride/kick across the pre-choruses; Slow Triplets -> quarter-note-triplet
clean arpeggio bridge and quarter/half-note triplet half-time sludge breakdown; Understanding Meter -> simple quadruple 4/4 kept throughout.
Story: A Velebit forestry crew hauls a storm-felled 300-year-old beech down an icy switchback logging track on a diesel skidder before a
December blizzard closes the pass; the winch cable sings under tension until they clear the ridge into the quiet valley lights."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import (Riff, derive_harmony, auto_bass, make_dh, make_kit,
                      K_, SN, SS, HAT, OHAT, RIDE, CRASH, CHINA, T1, T2, T3, Q, S, QU, QT, HT)
from day15kit import spec, sing as vsing, play

TEMPO = 104
SCALE = [9, 11, 0, 2, 4, 5, 7]            # A B C D E F G (A Aeolian)
DSTD  = [62, 57, 53, 48, 43, 38]          # D4 A3 F3 C3 G2 D2
BASSB = [41, 36, 31, 26]                  # F2 C2 G1 D1
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '01_Iron_Timberline_stoner-groove-metal_A-aeolian_D-standard.gp5')

reset(); SEC = {}
def sec(name, n):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter='4/4')

sec('Intro: storm-felled beech', 4)                      # 1-4
sec('Main riff: diesel skidder (5:4 quintuplets)', 8)    # 5-12
sec('Verse 1: three hundred winters', 8)                 # 13-20
sec('Pre-chorus 1: three-against-four cable', 4)         # 21-24
sec('Chorus 1: Iron Timberline', 8)                      # 25-32
sec('Verse 2: the cable pulls', 8)                       # 33-40
sec('Pre-chorus 2: steel bites the ridge', 4)            # 41-44
sec('Chorus 2: Iron Timberline', 8)                      # 45-52
sec('Bridge: clean snowfall (quarter-note triplets)', 8) # 53-60
sec('Breakdown: half-time sludge on the hairpin', 4)     # 61-64
sec('Climax: twin-guitar harmony over the ridge', 4)     # 65-68
sec('Final chorus: valley lights', 8)                    # 69-76
sec('Outro: engine off', 3)                              # 77-79
NB = len(gpcore.BARS); assert NB == 79
INTRO, RIFF1, V1, P1, C1, V2, P2, C2, BRG, BRK, TWIN, CF, OUTRO = SEC.values()

rg = TrackBuilder(DSTD, 'Rhythm Guitar 1 (Distortion, D Standard)')
lg = TrackBuilder(DSTD, 'Guitar 2 (Lead / Clean Arps, D Standard)')
ba = TrackBuilder(BASSB, 'Picked Bass (D Standard)')
dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(DSTD, 'Voice')

bh  = Hand(ba, 0, 12, 2)
lh  = Hand(lg, 5, 15, 9)
lh2 = Hand(lg, 0, 12, 4)       # clean arpeggios, low position
rh  = Hand(rg, 5, 15, 9)       # rhythm guitar playing the twin harmony line
V   = Voice(vo, Hand(vo, 4, 16, 9))

# D Standard low-position power chords; lower case = 2-note palm-muted chug
SH = {
    'D': rg.shape(['x', 'x', 'x', 2, 2, 0]), 'd': rg.shape(['x', 'x', 'x', 'x', 2, 0]),   # D5: D2 A2 D3
    'E': rg.shape(['x', 'x', 'x', 4, 4, 2]), 'e': rg.shape(['x', 'x', 'x', 'x', 4, 2]),   # E5: E2 B2 E3
    'F': rg.shape(['x', 'x', 'x', 5, 5, 3]), 'f': rg.shape(['x', 'x', 'x', 'x', 5, 3]),   # F5: F2 C3 F3
    'G': rg.shape(['x', 'x', 2, 2, 0, 'x']), 'g': rg.shape(['x', 'x', 'x', 2, 0, 'x']),   # G5: G2 D3 G3
    'A': rg.shape(['x', 'x', 4, 4, 2, 'x']), 'a': rg.shape(['x', 'x', 'x', 4, 2, 'x']),   # A5: A2 E3 A3
    'C': rg.shape(['x', 3, 2, 0, 'x', 'x']), 'c': rg.shape(['x', 'x', 2, 0, 'x', 'x']),   # C5: C3 G3 C4
}
LABEL = {'A': 'A5', 'C': 'C5', 'D': 'D5', 'E': 'E5', 'F': 'F5', 'G': 'G5'}
CHORD = {'A': 'Am', 'a': 'Am', 'C': 'C', 'c': 'C', 'D': 'Dm', 'd': 'Dm',
         'E': 'Em', 'e': 'Em', 'F': 'F', 'f': 'F', 'G': 'G', 'g': 'G'}
ROOT  = {'Am': 'A1', 'C': 'C2', 'Dm': 'D1', 'Em': 'E1', 'F': 'F1', 'G': 'G1'}
FIFTH = {'Am': 'E2', 'C': 'G1', 'Dm': 'A1', 'Em': 'B1', 'F': 'C2', 'G': 'D2'}
APPROACH = {'A1': ['G1', 'B1'], 'C2': ['B1', 'D2'], 'D1': ['E1'], 'E1': ['D1', 'F1'],
            'F1': ['E1', 'G1'], 'G1': ['F1', 'A1']}

rf = Riff(rg, SH, LABEL, NB, dead='a')
rf.R = {
    'I1': 'A--- ---- ---- ----',
    'I2': 'F--- ---- ---- ----',
    # THE hook: palm-muted 16th quintuplets, 2+3 / 3+2 hit-chug-rest cells, then plain quarter/half power chords for space
    'H1': '5A.Aa. 5aa.G. A--- ----',
    'H2': '5A.Aa. 5aa.G. F--- G---',
    'H3': '5.Aa.A 5a.Aa. C--- ----',
    'H4': '5A..Aa 5aa.F. E--- G---',
    'H5': '5A.Aa. 5.aa.A G--- ----',
    'V1_A': 'A... a... .... a...', 'V1_F': 'F... f... .... f...', 'V1_G': 'G... g... .... g...',
    'V1_D': 'D... d... .... d...', 'V1_E': 'E... e... .... e...',
    'V2_A': 'A..a ..a. .... A..a', 'V2_F': 'F..f ..f. .... F..f', 'V2_G': 'G..g ..g. .... G..g',
    'V2_D': 'D..d ..d. .... D..d', 'V2_E': 'E..e ..e. .... E..e',
    # 3-against-4: accent every 3rd sixteenth across the 4 bars
    'PC1': 'D..d ..D. .d.. D..d',
    'PC2': '..F. .f.. F..f ..F.',
    'PC3': '.G.. g..G ..g. .G..',
    'PC4': 'E..e ..E. E--- E---',
    'CH_A': 'A--- A--- A..a A---', 'CH_F': 'F--- F--- F..f F---', 'CH_C': 'C--- C--- C..c C---',
    'CH_G': 'G--- G--- G..g G---',
    'CH_Q': '5A.Aa. 5aa.G. E--- E---',
    'BR_A': 'A--- ---- ---- ----', 'BR_F': 'F--- ---- ---- ----', 'BR_D': 'D--- ---- ---- ----', 'BR_E': 'E--- ---- ---- ----',
    # half-time sludge: quarter-note triplets (T) and half-note triplets (H)
    'BK1': 'TAAa A--- ....', 'BK2': 'HFFf', 'BK3': 'TDDd D--- ....', 'BK4': 'HEEe',
    'OUT1': '5A.Aa. 5aa.G. A--- ....',
    'OUT3': 'A--- ---- ---- ....',
}
rf.play(INTRO,     'I1', vel=(103, 79), ring=True)
rf.play(INTRO + 1, 'I2', vel=(103, 79), ring=True)
rf.play(INTRO + 2, 'H1', vel=(119, 95))
rf.play(INTRO + 3, 'H4', vel=(127, 95))
HOOK = ['H1', 'H2', 'H1', 'H3', 'H1', 'H2', 'H4', 'H5']
for i, pat in enumerate(HOOK):
    rf.play(RIFF1 + i, pat, vel=(127, 95))
VPROG = ['A', 'F', 'A', 'G', 'A', 'F', 'D', 'E']
for i, c in enumerate(VPROG):
    rf.play(V1 + i, 'V1_' + c, vel=(111, 79))
    rf.play(V2 + i, 'V2_' + c, vel=(111, 79))
for P in (P1, P2):
    for i, pat in enumerate(['PC1', 'PC2', 'PC3', 'PC4']):
        rf.play(P + i, pat, vel=(127, 95))
CHP = ['CH_A', 'CH_F', 'CH_C', 'CH_Q', 'CH_A', 'CH_F', 'CH_G', 'CH_Q']
for C in (C1, C2, CF):
    for i, pat in enumerate(CHP):
        rf.play(C + i, pat, vel=(127, 95), ring=(pat != 'CH_Q'))
for i, pat in enumerate(['BR_A', 'BR_F', 'BR_D', 'BR_E']):
    rf.play(BRG + 4 + i, pat, vel=(95, 79), ring=True)
for i in range(4):
    rf.play(BRK + i, 'BK%d' % (i + 1), vel=(127, 95))
for i, pat in enumerate(['H1', 'OUT1', 'OUT3']):
    rf.play(OUTRO + i, pat, vel=(127 - i * 6, 95 - i * 4), ring=(i == 2))
rf.run()

H = {}
BRG_CH = ['Am', 'F', 'C', 'G', 'Am', 'F', 'Dm', 'Em']
for i, c in enumerate(BRG_CH): H[BRG + i] = [(0, c)]
TWIN_CH = ['Am', 'F', 'G', 'Em']
for i, c in enumerate(TWIN_CH): H[TWIN + i] = [(0, c)]
derive_harmony(H, rf, CHORD, ROOT, FIFTH, 'Am', NB)

# ---------------- Guitar 2 ----------------
def lp(bar, s, vel=103, hand=None, **kw):
    play(lg, hand or lh, bar, s, vel, **kw)
lp(INTRO,     'A4:4 E4:4 C5:4 B4:4', 87, ring=True)
lp(INTRO + 1, 'A4:4 F4:4 C5:4 A4:4', 87, ring=True)
# answers in the quarter-note space of the hook
lp(RIFF1 + 4, 'r:8 E5:2 D5:2 C5:4', 103)
lp(RIFF1 + 5, 'r:8 A4:4 B4:4', 103)
lp(RIFF1 + 6, 'r:8 G4:4 D5:4', 103)
lp(RIFF1 + 7, 'r:8 B4:2 A4:2 G4:4', 103)
def lead_chorus(bar):
    for k, s in enumerate(['A4:8 E5:8', 'F4:8 C5:8', 'C5:8 G4:8', 'r:8 B4:8',
                           'E5:8 A4:8', 'C5:8 A4:8', 'D5:8 G4:8', 'r:8 B4:8']):
        lp(bar + k, s, 87, ring=not s.startswith('r'))
for C in (C1, C2, CF): lead_chorus(C)
# Bridge: clean arpeggios in quarter-note triplets (Slow Triplets: 3 in the space of 2)
ARP = {'Am': 'A3 C4 E4 A4 E4 C4', 'F': 'F3 A3 C4 F4 C4 A3', 'C': 'C4 E4 G4 C5 G4 E4', 'G': 'G3 B3 D4 G4 D4 B3',
       'Dm': 'D4 F4 A4 D5 A4 F4', 'Em': 'E4 G4 B4 G4 E4 B3'}
for i, c in enumerate(BRG_CH):
    lp(BRG + i, ' '.join(n + ':q3' for n in ARP[c].split()), 79 + (i % 4) * 4, hand=lh2)
# Breakdown solo in quarter / half-note triplets
lp(BRK,     'A4:q3 C5:q3 D5:q3 E5:4 C5:4', 111)
lp(BRK + 1, 'F5:h3 C5:h3 A4:h3', 111)
lp(BRK + 2, 'A4:q3 D5:q3 F5:q3 D5:4 A4:4', 111)
lp(BRK + 3, 'E5:h3 B4:h3 G4:h3', 111)
# Twin-guitar harmony climax: Guitar 2 on top, Rhythm Guitar 1 a diatonic third (or sixth) below
TW_HI = ['E5:4 D5:2 C5:2 B4:4 C5:4', 'C5:4 A4:4 D5:4 C5:4', 'B4:2 D5:2 E5:4 D5:4 B4:4', 'E5:4 D5:4 B4:8']
TW_LO = ['C5:4 B4:2 A4:2 G4:4 A4:4', 'A4:4 F4:4 F4:4 A4:4', 'G4:2 B4:2 C5:4 B4:4 G4:4', 'B4:4 B4:4 G4:8']
for i in range(4):
    lp(TWIN + i, TW_HI[i], 115)
    play(rg, rh, TWIN + i, TW_LO[i], 111)
lp(OUTRO,     'r:8 E5:2 D5:2 C5:4', 103)

# ---------------- Voice & original lyrics ----------------
VM = ['E4:2 G4:2 A4:2 G4:2 E4:4 r:4', 'C4:2 D4:2 F4:2 A4:2 G4:4 r:4', 'E4:2 G4:2 C5:2 B4:2 A4:4 r:4', 'B4:4 A4:2 G4:4 r:6',
      'E4:2 A4:2 C5:2 B4:2 A4:4 r:4', 'A4:2 G4:2 F4:2 D4:2 C4:4 r:4', 'D4:2 F4:2 A4:2 G4:2 F4:4 r:4', 'G4:4 E4:2 B3:4 r:6']
VV1 = ['Storm felled beech lies still', 'three hun-dred win-ters', 'Ve-le-bit wind howls', 'chain it down',
       'Die-sel skid-der wakes', 'cold i-ron grum-bling', 'switch-backs glazed with ice', 'pass will close']
VV2 = ['Ca-ble pulls the load', 'steel strands are sing-ing', 'trunk slides on the rut', 'hold the brake',
       'Snow comes off the peaks', 'gray De-cem-ber wall', 'one more hair-pin left', 'hold it tight']
for i in range(8):
    vsing(V, V1 + i, VM[i], VV1[i])
    vsing(V, V2 + i, VM[i], VV2[i])
PM = ['A4:4 D5:4 r:4 C5:4', 'C5:4 r:4 A4:4 C5:4', 'B4:4 D5:4 r:4 G4:4', 'B4:4 r:4 G4:4 E4:4']
for P, words in ((P1, ['Hear it sing', 'sing-ing high', 'three on four', 'drag it on']),
                 (P2, ['Steel on stone', 'snow-line falls', 'winch holds fast', 'drag it home'])):
    for i in range(4): vsing(V, P + i, PM[i], words[i])
def sing_chorus(bar, t4, t8):
    vsing(V, bar,     'E4:2 G4:2 A4:2 C5:2 E5:4 r:4', 'I-ron tim-ber-line')
    vsing(V, bar + 1, 'D5:4 C5:4 A4:4 r:4',           'ca-ble sings')
    vsing(V, bar + 2, 'G4:2 C5:2 D5:2 E5:2 D5:4 r:4', 'haul it down the ridge')
    vsing(V, bar + 3, 'r:8 E5:4 B4:4',                t4)
    vsing(V, bar + 4, 'C5:4 B4:2 A4:2 E4:4 A4:4',     'be-fore the snow comes')
    vsing(V, bar + 5, 'C5:2 A4:2 G4:2 F4:2 A4:4 r:4', 'three hun-dred years old')
    vsing(V, bar + 6, 'D5:2 B4:2 G4:2 B4:2 D5:4 r:4', 'beech heart on the chain')
    vsing(V, bar + 7, 'r:8 E5:4 B4:4',                t8)
sing_chorus(C1, 'hold fast', 'clear ridge')
sing_chorus(C2, 'winch hums', 'steel sings')
sing_chorus(CF, 'pass clear', 'lights glow')
vsing(V, OUTRO + 2, 'A4:4 C5:4 E4:4 r:4', 'val-ley lights')

# ---------------- Bass ----------------
MANUAL = {}
MANUAL[INTRO]     = [(0, 8 * S, 'A1'), (12 * S, 2 * S, 'E2'), (14 * S, 2 * S, 'G1')]
MANUAL[INTRO + 1] = [(0, 8 * S, 'F1'), (12 * S, 2 * S, 'C2'), (14 * S, 2 * S, 'G1')]
for i, c in enumerate(BRG_CH):
    MANUAL[BRG + i] = [(0, 8 * S, ROOT[c]), (8 * S, 4 * S, FIFTH[c]), (12 * S, 4 * S, ROOT[c])]
TW_B = [[(0, 4 * S, 'A1'), (4 * S, 2 * S, 'A1'), (6 * S, 2 * S, 'E2'), (8 * S, 4 * S, 'A1'), (12 * S, 2 * S, 'E2'), (14 * S, 2 * S, 'G1')],
        [(0, 4 * S, 'F1'), (4 * S, 2 * S, 'F1'), (6 * S, 2 * S, 'C2'), (8 * S, 4 * S, 'F1'), (12 * S, 2 * S, 'C2'), (14 * S, 2 * S, 'F1')],
        [(0, 4 * S, 'G1'), (4 * S, 2 * S, 'G1'), (6 * S, 2 * S, 'D2'), (8 * S, 4 * S, 'G1'), (12 * S, 2 * S, 'D2'), (14 * S, 2 * S, 'F1')],
        [(0, 4 * S, 'E1'), (4 * S, 2 * S, 'E1'), (6 * S, 2 * S, 'B1'), (8 * S, 8 * S, 'E1')]]
for i in range(4): MANUAL[TWIN + i] = TW_B[i]
EXTRA = {}
VFILL = {'A': [(8 * S, 2 * S, 'E2'), (10 * S, 2 * S, 'G1')], 'F': [(8 * S, 2 * S, 'C2'), (10 * S, 2 * S, 'E1')],
         'G': [(8 * S, 2 * S, 'D2'), (10 * S, 2 * S, 'F1')], 'D': [(8 * S, 2 * S, 'A1'), (10 * S, 2 * S, 'C2')],
         'E': [(8 * S, 2 * S, 'B1'), (10 * S, 2 * S, 'D1')]}
for Vb in (V1, V2):
    for i, c in enumerate(VPROG): EXTRA[Vb + i] = VFILL[c]
pushes = auto_bass(ba, bh, rf, H, CHORD, ROOT, FIFTH, APPROACH, SCALE, NB, MANUAL, EXTRA,
                   rubtracks=[rg, lg, vo], guitars=[rg], vel_hit=111)

# ---------------- Drums ----------------
DR = Drums(Q); dh = make_dh(DR)
kit = make_kit(dh, rf)
F1 = [SN, SN, T1, T2, T3]; F2 = [SN, T1, T2, T3, K_]; F3 = [T1, T1, T2, T3, SN]; F4 = [T1, T2, SN, T3, K_]
for b in (INTRO, INTRO + 1):
    b0 = BS(b)
    for k in range(4): dh(b0 + k * Q, [RIDE, T3] if k % 2 == 0 else [RIDE], 79)
    dh(b0 + 14 * S, [SN, T2] if b == INTRO else [SN, T1], 95)
kit(INTRO + 2, cym=HAT, crash=True)
kit(INTRO + 3, cym=HAT, fill=F1)
for i in range(8):
    kit(RIFF1 + i, cym=OHAT if i % 2 else HAT, crash=(i in (0, 4)), fill=(F1 if i == 3 else (F2 if i == 7 else None)))
for i in range(8):
    kit(V1 + i, cym=HAT, crash=(i == 0), fill=(F1 if i == 3 else (F4 if i == 7 else None)))
PC_SLOTS = ([0, 3, 6, 9, 12, 15], [2, 5, 8, 11, 14], [1, 4, 7, 10, 13], [0, 3, 6, 8, 12])
for P, use_china in ((P1, False), (P2, True)):
    for i in range(4):
        b0 = BS(P + i)
        kit(P + i, cym=RIDE, crash=(i == 0), fill=(F3 if i == 3 else None))
        for sl in PC_SLOTS[i]:
            dh(b0 + sl * S, [CHINA, K_] if use_china else [T3, K_], 111)
for i in range(8):
    kit(C1 + i, cym=OHAT if i < 4 else RIDE, crash=(i in (0, 4)), fill=(F1 if i == 3 else (F2 if i == 7 else None)))
for i in range(8):
    kit(V2 + i, cym=HAT if i < 4 else RIDE, crash=(i == 0), fill=(F3 if i == 3 else (F2 if i == 7 else None)))
for i in range(8):
    kit(C2 + i, cym=OHAT if i < 4 else RIDE, crash=(i in (0, 4)), fill=(F1 if i == 3 else (F4 if i == 7 else None)))
# Bridge: hushed ride + rim, toms on the quarter-note triplets in the second half
for i in range(8):
    b0 = BS(BRG + i)
    for k in range(4): dh(b0 + k * Q, [RIDE], 71 + (8 if k == 0 else 0))
    dh(b0, [K_], 87)
    if i % 2: dh(b0 + 10 * S, [K_], 79)
    dh(b0 + 8 * S, [SS], 79 + (i % 3) * 4)
    if i >= 4:
        for k in range(3): dh(b0 + 8 * S + k * QT, [T3 if k < 2 else T2], 79 + k * 8)
    if i == 7:
        dh(b0 + 12 * S, [SN], 95); dh(b0 + 14 * S, [T1], 103); dh(b0 + 15 * S, [T2], 111)
for i in range(4):
    kit(BRK + i, feel='half', cym=CHINA, crash=(i in (0, 2)), fill=(F3 if i == 3 else None))
for i in range(4):
    kit(TWIN + i, cym=RIDE if i % 2 == 0 else OHAT, crash=(i == 0), fill=(F4 if i == 3 else None))
for i in range(8):
    kit(CF + i, cym=OHAT if i % 2 else RIDE, crash=(i in (0, 4)), fill=(F4 if i == 3 else (F2 if i == 7 else None)))
kit(OUTRO, cym=OHAT, crash=True)
b0 = BS(OUTRO + 1)
dh(b0, [RIDE, K_], 95); dh(b0 + 4 * S, [RIDE, SN], 87); dh(b0 + 8 * S, [RIDE, K_], 87); dh(b0 + 12 * S, [T3], 79)
dh(BS(OUTRO + 2), [K_, CRASH], 95)
DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Iron Timberline', TEMPO,
      [(rg, 30, 0, False, 0), (lg, 29, 1, False, 0), (ba, 34, 2, False, 0),
       (vo, 53, 3, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(4, V.text()),
      extra_cfg=dict(bass_track=3, rhythm_tracks=[1, 2], drum_track=5, vocal=True))
print('BUILT OK:', SEC, 'syllables=', V.count, 'bass_pushes=', pushes)
