"""Song 01 (2026-12-21): 'Salt Mine Elevator' - progressive groove metal in 4/4, 102 BPM, 76 bars = 2:58.8.
G Phrygian (G Ab Bb C D Eb F; Ab = Phrygian b2). All power chords 100% diatonic: G5, Ab5, Bb5, C5, Eb5, F5 (no D5: A natural is outside G Phrygian).
Tuning: C Standard guitars (C4 G3 Eb3 Bb2 F2 C2, MIDI [60,55,51,46,41,36]); 4-string C Standard bass (Eb2 Bb1 F1 C1, MIDI [39,34,29,24]).
Tracks: Rhythm Guitar (dist 30), Lead Guitar (overdrive 29), Clean Atmospheric Guitar (clean 27), Picked Bass (34), Voice (53, lyrics), Drums (ch 9).
Docs: Slow Triplets (5:4 quintuplets + quarter-note & half-note triplets in the half-time breakdown), Sixteenth-Note Permutations (varied 2+3 / 3+2
hit/chug/rest cells), Polymeter (3-against-4 accent cycle in pre-choruses), Real Rhythm Guitar by Lizzio (accents, palm mutes, rests, plain quarter hits,
half-time & crescendo fills), Understanding Meter (simple quadruple 4/4).
Story: Night-shift hoist operator Tomaz lowers the final timber cage 400 metres into a flooded salt gallery during a power brownout, counting the
five-tooth gear clicks of the emergency brake drum as brine rises around the lower shaft."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import (Riff, derive_harmony, auto_bass, make_dh, make_kit,
                      K_, SN, SS, HAT, OHAT, RIDE, CRASH, CHINA, T1, T2, T3, Q, S, QU, QT, HT)
from day15kit import spec, sing as vsing, play

TEMPO = 102
SCALE = [7, 8, 10, 0, 2, 3, 5]            # G Ab Bb C D Eb F (G Phrygian)
BSTD  = [60, 55, 51, 46, 41, 36]          # C4 G3 Eb3 Bb2 F2 C2 (C Standard, high -> low)
BASSB = [39, 34, 29, 24]                  # Eb2 Bb1 F1 C1 (C Standard bass, high -> low)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '01_Salt_Mine_Elevator_groove-metal_G-phrygian_C-standard.gp5')

reset(); SEC = {}
def sec(name, n):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter='4/4')

sec('Intro: brownout in the hoist house', 4)            # 1-4
sec('Riff 1: five-tooth brake drum', 8)                  # 5-12
sec('Verse 1: Tomaz at the winch', 8)                    # 13-20
sec('Pre-chorus 1: three-against-four cables', 4)        # 21-24
sec('Chorus 1: salt mine elevator', 8)                   # 25-32
sec('Verse 2: brine in the lower shaft', 8)              # 33-40
sec('Pre-chorus 2: the gauge goes dark', 4)              # 41-44
sec('Chorus 2: four hundred metres down', 8)             # 45-52
sec('Breakdown: half-time triplet descent', 8)           # 53-60
sec('Final chorus: salt mine elevator', 8)               # 61-68
sec('Outro: the cage touches salt', 8)                   # 69-76
NB = len(gpcore.BARS); assert NB == 76
INTRO, RIFF1, V1, P1, C1, V2, P2, C2, BRK, CF, OUTRO = SEC.values()

rg = TrackBuilder(BSTD, 'Rhythm Guitar (C std)')
lg = TrackBuilder(BSTD, 'Lead Guitar (C std)')
cg = TrackBuilder(BSTD, 'Clean Atmospheric Guitar (C std)')
ba = TrackBuilder(BASSB, 'Picked Bass (C std)')
vo = TrackBuilder(BSTD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

bh = Hand(ba, 0, 12, 2)
lh = Hand(lg, 7, 15, 10)
ch = Hand(cg, 0, 12, 4)
V  = Voice(vo, Hand(vo, 0, 15, 5))

# Ergonomic B-standard diatonic power chords (all frets 0-5)
SH = {
    'F': rg.shape(['x', 'x', 4, 4, 2, 'x']),   # F#5: F#2 C#3 F#3
    'f': rg.shape(['x', 'x', 'x', 4, 2, 'x']),
    'D': rg.shape(['x', 'x', 'x', 5, 5, 3]),   # D5:  D2 A2 D3
    'd': rg.shape(['x', 'x', 'x', 'x', 5, 3]),
    'E': rg.shape(['x', 'x', 2, 2, 0, 'x']),   # E5:  E2 B2 E3
    'e': rg.shape(['x', 'x', 'x', 2, 0, 'x']),
    'B': rg.shape(['x', 'x', 'x', 2, 2, 0]),   # B5:  B1 F#2 B2
    'b': rg.shape(['x', 'x', 'x', 'x', 2, 0]),
    'A': rg.shape(['x', 3, 2, 0, 'x', 'x']),   # A5:  A2 E3 A3
    'a': rg.shape(['x', 'x', 2, 0, 'x', 'x']),
    'C': rg.shape(['x', 'x', 5, 5, 3, 'x']),   # Ab5: Ab2 Eb3 Ab3
    'c': rg.shape(['x', 'x', 'x', 5, 3, 'x']),
}
LABEL = {'F': 'G5', 'D': 'Eb5', 'E': 'F5', 'B': 'C5', 'A': 'Bb5', 'C': 'Ab5'}
CHORD = {'F': 'Gm', 'f': 'Gm', 'D': 'Eb', 'd': 'Eb', 'E': 'F', 'e': 'F',
         'B': 'Cm', 'b': 'Cm', 'A': 'Bb', 'a': 'Bb', 'C': 'Ab', 'c': 'Ab'}
# Bass roots & fifths kept >= 7 semitones below guitar lowest note
ROOT  = {'Gm': 'G1', 'Eb': 'Eb1', 'F': 'F1', 'Cm': 'C1', 'Bb': 'Bb1', 'Ab': 'Ab1'}
FIFTH = {'Gm': 'D1', 'Eb': 'Eb1', 'F': 'C1', 'Cm': 'C1', 'Bb': 'F1', 'Ab': 'Eb1'}
APPROACH = {
    'G1':  ['F1', 'Ab1', 'D1'],
    'Eb1': ['D1', 'F1', 'C1'],
    'F1':  ['Eb1', 'G1', 'C1'],
    'C1':  ['D1', 'Eb1', 'F1'],
    'Bb1': ['Ab1', 'C2', 'F1'],
    'Ab1': ['G1', 'Bb1', 'Eb1'],
}

rf = Riff(rg, SH, LABEL, NB, dead='f')
rf.R = {
    # Intro swells
    'I1': 'F--- ---- ---- ----',
    'I2': 'D--- ---- ---- ----',
    # THE hook: palm-muted 16th-quintuplets (5:4) with varied alternating 2+3 / 3+2 permutation cells + open quarters
    'H1': '5F.Ff. 5ff.E. F--- D---',
    'H2': '5F.Ff. 5ff.E. E--- F---',
    'H3': '5.Ff.F 5E..Ff B--- A---',
    'H4': '5F..Ff 5f.Ff. D--- E---',
    'H5': '5F.Ff. 5ff.E. C--- E---',
    'H6': '5.Ff.F 5f.Df. E--- F---',
    # Verse 1: sparse palm-muted quarters with breathing room for voice & bass fills
    'V1_F': 'F... f... .... f...', 'V1_D': 'D... d... .... d...',
    'V1_E': 'E... e... .... e...', 'V1_B': 'B... b... .... b...',
    'V1_A': 'A... a... .... a...', 'V1_C': 'C... c... .... c...',
    # Verse 2: dotted-8th / 16th-permutation pushes
    'V2_F': 'F..f ..f. .... F..f', 'V2_D': 'D..d ..d. .... D..d',
    'V2_E': 'E..e ..e. .... E..e', 'V2_B': 'B..b ..b. .... B..b',
    'V2_A': 'A..a ..a. .... A..a', 'V2_C': 'C..c ..c. .... C..c',
    # Pre-chorus: genuine 3-against-4 polymeter accent cycle across 4 bars (every 3 sixteenth-slots!)
    'PC1': 'A..a ..A. .a.. A..a',   # slots 0,3,6,9,12,15
    'PC2': '..B. .b.. B..b ..B.',   # slots 2,5,8,11,14
    'PC3': '.D.. d..D ..d. .D..',   # slots 1,4,7,10,13
    'PC4': 'E..e ..E. E--- E---',   # resolves on beats 3-4
    # Chorus: wide open ringing power chords, quintuplet turnaround every 4th bar
    'CH_F': 'F--- F--- F..f F---', 'CH_D': 'D--- D--- D..d D---',
    'CH_E': 'E--- E--- E..e E---', 'CH_B': 'B--- B--- B..b B---',
    'CH_A': 'A--- A--- A..a A---',
    'CH_Q': '5F.Ff. 5ff.F. E--- E---',
    # Trade answers (even bars)
    'TR1': '5F.Ff. 5ff.E. F--- ....',
    'TR2': '5.Ff.F 5D..Ff E--- ....',
    'TR3': '5F..Ff 5f.Bf. A--- ....',
    'TR4': '5F.Ff. 5ff.E. D--- E---',
    # Breakdown: half-time quarter-note triplets (T) & half-note triplets (H)
    'BK1': 'TFFf F--- ....', 'BK2': 'HDDd',
    'BK3': 'TBBb B--- ....', 'BK4': 'HEEe',
    'BK5': 'TFFf F--- ....', 'BK6': 'HAAa',
    'BK7': 'TCCc C--- ....', 'BK8': 'E--- ---- .... ....',
    # Outro
    'OUT1': '5F.Ff. 5ff.E. F--- ....',
    'OUT2': '5.Ff.F 5E..Ff D--- ....',
    'OUT3': 'F--- ---- ---- ....',
}

# Intro
rf.play(INTRO,     'I1', vel=(103, 79), ring=True)
rf.play(INTRO + 1, 'I2', vel=(103, 79), ring=True)
rf.play(INTRO + 2, 'H1', vel=(119, 95))
rf.play(INTRO + 3, 'H4', vel=(127, 95))
# Riff 1 (8 bars: A B A C phrasing)
for i, pat in enumerate(['H1', 'H2', 'H3', 'H4', 'H1', 'H5', 'H6', 'H4']):
    rf.play(RIFF1 + i, pat, vel=(127, 95))
# Verses 1 & 2
VPROG = ['F', 'D', 'F', 'E', 'F', 'B', 'A', 'E']
for i, c in enumerate(VPROG):
    rf.play(V1 + i, 'V1_' + c, vel=(111, 79))
    rf.play(V2 + i, 'V2_' + c, vel=(111, 79))
# Pre-choruses 1 & 2 (3-against-4 polymeter)
for P in (P1, P2):
    for i, pat in enumerate(['PC1', 'PC2', 'PC3', 'PC4']):
        rf.play(P + i, pat, vel=(127, 95))
# Choruses 1, 2, Final
CHP = ['CH_F', 'CH_D', 'CH_E', 'CH_Q', 'CH_F', 'CH_B', 'CH_A', 'CH_Q']
for C in (C1, C2, CF):
    for i, pat in enumerate(CHP):
        rf.play(C + i, pat, vel=(127, 95), ring=(pat != 'CH_Q'))
# Breakdown (8 bars half-time triplets)
for i in range(8):
    rf.play(BRK + i, 'BK%d' % (i + 1), vel=(127, 95), ring=(i == 7))
# Outro (8 bars winding down)
for i, pat in enumerate(['H1', 'H2', 'H3', 'H4', 'OUT1', 'OUT2', 'OUT1', 'OUT3']):
    v = (127 - i * 4, 95 - i * 2)
    rf.play(OUTRO + i, pat, vel=v, ring=(i == 7))
rf.run()

H = {}
derive_harmony(H, rf, CHORD, ROOT, FIFTH, 'Gm', NB)

# ---------------- Clean Atmospheric Guitar: cold alpine arpeggios & ringing fifths (F#, B, E safe everywhere) ----------------
def cp(bar, s, vel=79, **kw):
    play(cg, ch, bar, s, vel, **kw)

# Intro bars 1-2: lone iron bell arpeggio
cp(INTRO,     'G3:4 D4:4 G4:4 F4:4', 79, ring=True)
cp(INTRO + 1, 'Eb3:4 Bb3:4 F4:4 G4:4', 79, ring=True)
# Verse 1 & 2: sparse cold echoes in bars 1, 3, 5, 7 (leaving room for voice)
for Vb in (V1, V2):
    cp(Vb,     'r:8 G4:4 D4:4', 71, ring=True)
    cp(Vb + 2, 'r:8 F4:4 G4:4', 71, ring=True)
    cp(Vb + 4, 'r:8 C4:4 G4:4', 71, ring=True)
    cp(Vb + 6, 'r:8 F4:4 C4:4', 71, ring=True)
# Choruses: shimmering sustained dyad/arpeggio bed on beats 1 & 3 (avoiding D on F#5 and C#/G# on D5)
for C in (C1, C2, CF):
    cp(C,     'G3:8 D4:8', 75, ring=True)
    cp(C + 1, 'Eb3:8 Bb3:8', 75, ring=True)
    cp(C + 2, 'F3:8 C4:8', 75, ring=True)
    cp(C + 4, 'G3:8 F4:8', 75, ring=True)
    cp(C + 5, 'C4:8 G4:8', 75, ring=True)
    cp(C + 6, 'Bb3:8 F4:8', 75, ring=True)
# Outro fade
cp(OUTRO + 4, 'G3:4 D4:4 G4:8', 71, ring=True)
cp(OUTRO + 5, 'r:8 Eb3:4 Bb3:4', 71, ring=True)
cp(OUTRO + 6, 'G3:4 D4:4 F4:8', 67, ring=True)
cp(OUTRO + 7, 'G3:12 r:4', 63, ring=True)

# ---------------- Lead Guitar: anvil-bell motif & half-time triplet solo ----------------
def lp(bar, s, vel=103, **kw):
    play(lg, lh, bar, s, vel, **kw)

# Riff 1 second half & Riff 2: main returning anvil motif (F#-E-B-F#)
for b in (RIFF1 + 4,):
    lp(b,     'r:8 G4:2 F4:2 C4:4', 103)
    lp(b + 1, 'r:8 F4:2 Eb4:2 C5:4', 103)
lp(RIFF1 + 6, 'r:8 G4:2 C5:2 D5:4', 103)
lp(RIFF1 + 7, 'r:8 Eb5:2 C5:2 G4:4', 103)

# Chorus lead: sustained upper tones + quick fills in vocal rests (bar+3, bar+7)
def lead_chorus(bar):
    lp(bar,     'G4:8 F4:8', 87, ring=True)
    lp(bar + 1, 'G4:8 Bb4:8', 87, ring=True)
    lp(bar + 2, 'C5:8 F4:8', 87, ring=True)
    lp(bar + 3, 'G4:2 F4:2 G4:2 C5:2 r:8', 103)
    lp(bar + 4, 'G4:8 F4:8', 87, ring=True)
    lp(bar + 5, 'G4:8 C5:8', 87, ring=True)
    lp(bar + 6, 'Bb4:8 F4:8', 87, ring=True)
    lp(bar + 7, 'F4:2 G4:2 C5:2 D5:2 r:8', 103)
for C in (C1, C2, CF): lead_chorus(C)

# Breakdown: melodic half-time solo in quarter-note & half-note triplets (carefully avoiding rub tones!)
# BK1: F#5 (avoid D) | BK2: D5 (avoid C#, G#) | BK3: B5 (all safe) | BK4: E5 (all safe)
# BK5: F#5 (avoid D) | BK6: A5 (avoid G#) | BK7: C#5 (avoid D, A) | BK8: E5 (all safe)
lp(BRK,     'G4:q3 Bb4:q3 C5:q3 D5:4 C5:4', 111)
lp(BRK + 1, 'Eb5:h3 C5:h3 Bb4:h3', 111)
lp(BRK + 2, 'G4:q3 C5:q3 D5:q3 Eb5:4 C5:4', 111)
lp(BRK + 3, 'D5:h3 C5:h3 Ab4:h3', 111)
lp(BRK + 4, 'D5:q3 C5:q3 Bb4:q3 G4:8', 111)
lp(BRK + 5, 'Bb4:h3 C5:h3 D5:h3', 111)
lp(BRK + 6, 'C5:q3 Bb4:q3 Ab4:q3 Eb4:4 C4:4', 111)
lp(BRK + 7, 'F4:8 C5:8', 103, ring=True)

# Outro motif return
lp(OUTRO,     'r:8 G4:2 F4:2 C4:4', 103)
lp(OUTRO + 1, 'r:8 F4:2 G4:2 C5:4', 103)
lp(OUTRO + 2, 'r:8 G4:2 C5:2 D5:4', 95)
lp(OUTRO + 3, 'r:8 Eb5:2 C5:2 G4:4', 95)

# ---------------- Vocal & original lyrics (1 note per syllable, exact match, zero rubs) ----------------
# Verse chords: F#5, D5, F#5, E5, F#5, B5, A5, E5
# Note safety: on F#5 avoid D; on D5 avoid C#,G#; on A5 avoid G#.
VM = [
    'G4:2 Bb4:2 C5:2 Bb4:2 G4:4 r:4',   # bar 0 (F#5) - 5 syl
    'Bb4:2 G4:2 F4:2 Eb4:2 F4:4 r:4',    # bar 1 (D5)  - 5 syl
    'G4:2 Bb4:2 D5:2 C5:2 Bb4:4 r:4',   # bar 2 (F#5) - 5 syl
    'C5:4 Ab4:2 F4:4 r:6',              # bar 3 (E5)  - 3 syl
    'G4:2 D5:2 C5:2 Bb4:2 G4:4 r:4',  # bar 4 (F#5) - 5 syl
    'C5:2 Bb4:2 G4:2 F4:2 Eb4:4 r:4',    # bar 5 (B5)  - 5 syl
    'F4:2 Bb4:2 C5:2 D5:2 Bb4:4 r:4',    # bar 6 (A5)  - 5 syl
    'C5:4 Ab4:2 F4:4 r:6',              # bar 7 (E5)  - 3 syl
]
VV1 = [
    'Brown-out on the hoist',
    'lamps flick-er and die',
    'To-maz grips the brake',
    'last cage down',
    'Five teeth on the drum',
    'count each i-ron click',
    'brine creeps up the shaft',
    'salt and dark',
]
VV2 = [
    'Tim-ber groans be-low',
    'ca-bles sway and hum',
    'ra-dio spits and fades',
    'hold it still',
    'Wa-ter finds the lamps',
    'white walls weep with salt',
    'one more tooth to go',
    'then the floor',
]
for i in range(8):
    vsing(V, V1 + i, VM[i], VV1[i])
    vsing(V, V2 + i, VM[i], VV2[i])

# Pre-chorus chords: A5, B5, D5, E5 (avoid G# on A5/D5, avoid C# on D5)
PM = [
    'Bb4:4 D5:4 r:4 C5:4',              # A5 - 3 syl
    'C5:4 r:4 Eb5:4 C5:4',               # B5 - 3 syl
    'Bb4:4 Eb5:4 r:4 C5:4',               # D5 - 3 syl
    'C5:4 r:4 Ab4:4 F4:4',              # E5 - 3 syl
]
for P, words in (
    (P1, ['Hand on steel', 'count the teeth', 'five clicks slow', 'let it ride']),
    (P2, ['Brine climbs high', 'gears bite down', 'hold the cage', 'breathe the dark']),
):
    for i in range(4):
        vsing(V, P + i, PM[i], words[i])

# Chorus chords: F#5, D5, E5, F#5/E5(Q), F#5, B5, A5, F#5/E5(Q)
def sing_chorus(bar, l4, l8):
    vsing(V, bar,     'G4:2 Bb4:2 C5:2 D5:2 G4:4 r:4', 'Down the salt mine shaft')
    vsing(V, bar + 1, 'Eb5:4 C5:4 Bb4:4 r:4',              'five teeth bite')
    vsing(V, bar + 2, 'F4:2 Ab4:2 C5:2 D5:2 C5:4 r:4',  'four hun-dred me-tres')
    vsing(V, bar + 3, 'r:8 C5:4 Ab4:4',                  l4)
    vsing(V, bar + 4, 'D5:4 C5:2 Bb4:2 G4:4 Bb4:4',      'lamp-less in the brine')
    vsing(V, bar + 5, 'C5:2 Bb4:2 G4:2 F4:2 G4:4 r:4',  'To-maz holds the line')
    vsing(V, bar + 6, 'D5:2 C5:2 Bb4:2 C5:2 Bb4:4 r:4',  'el-e-va-tor down')
    vsing(V, bar + 7, 'r:8 C5:4 Ab4:4',                  l8)

sing_chorus(C1, 'click, click', 'hold fast')
sing_chorus(C2, 'brine rise', 'steel true')
sing_chorus(CF, 'cage lands', 'home safe')
vsing(V, OUTRO + 7, 'Bb4:8 G4:4 r:4', 'last click')

# ---------------- Bass: Tool-style trade (leads odd bars) + pushes/fills into guitar rests ----------------
MANUAL = {}
MANUAL[INTRO]     = [(0, 8 * S, 'G1'), (12 * S, 2 * S, 'F1'), (14 * S, 2 * S, 'D1')]
MANUAL[INTRO + 1] = [(0, 8 * S, 'Eb1'),  (12 * S, 2 * S, 'F1'), (14 * S, 2 * S, 'G1')]

EXTRA = {}
for Vb in (V1, V2):
    EXTRA[Vb]     = [(8 * S, 2 * S, 'F1'), (10 * S, 2 * S, 'D1')]
    EXTRA[Vb + 2] = [(8 * S, 2 * S, 'D1'), (10 * S, 2 * S, 'F1')]
    EXTRA[Vb + 4] = [(8 * S, 2 * S, 'F1'), (10 * S, 2 * S, 'G1')]
    EXTRA[Vb + 6] = [(8 * S, 2 * S, 'F1'), (10 * S, 2 * S, 'C1')]

pushes = auto_bass(ba, bh, rf, H, CHORD, ROOT, FIFTH, APPROACH, SCALE, NB, MANUAL, EXTRA,
                   rubtracks=[rg, lg, cg, vo], guitars=[rg, cg], vel_hit=111)

# ---------------- Drums: varied grooves, 3-against-4 pre-chorus, half-time breakdown ----------------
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
    kit(V1 + i, cym=HAT, crash=(i == 0),
        fill=(F1 if i == 3 else (F4 if i == 7 else None)))
# Pre-choruses: 3-against-4 china/kick polymeter cycle over 4/4 snare
PC_SLOTS = ([0, 3, 6, 9, 12, 15], [2, 5, 8, 11, 14], [1, 4, 7, 10, 13], [0, 3, 6, 8, 12])
for P, use_china in ((P1, False), (P2, True)):
    for i in range(4):
        b0 = BS(P + i)
        kit(P + i, cym=RIDE, crash=(i == 0), fill=(F3 if i == 3 else None))
        for sl in PC_SLOTS[i]:
            dh(b0 + sl * S, [CHINA, K_] if use_china else [RIDE, K_], 111)

for i in range(8):
    kit(C1 + i, cym=OHAT if i < 4 else RIDE, crash=(i in (0, 4)),
        fill=(F1 if i == 3 else (F2 if i == 7 else None)))
for i in range(8):
    kit(V2 + i, cym=HAT if i < 4 else RIDE, crash=(i == 0),
        fill=(F3 if i == 3 else (F2 if i == 7 else None)))
for i in range(8):
    kit(C2 + i, cym=OHAT if i < 4 else RIDE, crash=(i in (0, 4)),
        fill=(F1 if i == 3 else (F4 if i == 7 else None)))

# Breakdown: half-time heavy china & snare on beat 3
for i in range(8):
    kit(BRK + i, feel='half', cym=CHINA if i < 7 else CRASH, crash=(i in (0, 4, 7)),
        fill=(F3 if i == 3 else (F1 if i == 6 else None)))

# Final chorus
for i in range(8):
    kit(CF + i, cym=OHAT if i % 2 else RIDE, crash=(i in (0, 4)),
        fill=(F4 if i == 3 else (F2 if i == 7 else None)))

# Outro
for i in range(6):
    kit(OUTRO + i, cym=RIDE if i >= 2 else OHAT, crash=(i == 0),
        fill=(F1 if i == 3 else (F2 if i == 5 else None)))
b0 = BS(OUTRO + 6)
dh(b0, [RIDE, K_], 87); dh(b0 + 2 * Q, [RIDE, SS], 79); dh(b0 + 3 * Q, [T3], 71)
dh(BS(OUTRO + 7), [K_, CRASH], 95)

DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Salt Mine Elevator', TEMPO,
      [(rg, 30, 0, False, 0), (lg, 29, 1, False, 0), (cg, 27, 2, False, 0),
       (ba, 34, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2, 3], drum_track=6, vocal=True))
print('BUILT OK:', SEC, 'syllables=', V.count, 'bass_pushes=', pushes)
