"""Song 01 (2026-12-19): 'Copper Bell at Low Tide' - dark progressive groove metal / Tool-influenced riff battle in 4/4, 108 BPM, 81 bars = 3:00.0.
Eb Phrygian (Eb E Gb Ab Bb B Db; E natural = Phrygian b2). Power chords Eb5 E5 Gb5 Ab5 B5 Db5 only (no Bb5: F is outside the key).
Tuning: Eb Standard guitars (Eb4 Bb3 Gb3 Db3 Ab2 Eb2, high -> low); 4-string Eb standard bass (Gb2 Db2 Ab1 Eb1).
Rhythm docs: Sixteenth-Note Permutations (16th-QUINTUPLET 2+3 / 3+2 accent cells), Real Rhythm Guitar (accent / palm-mute loudness levels,
open quarter-note space), Slow Triplets (half-note & quarter-note triplets in the half-time breakdown), Understanding Meter (4/4 kept, half-time feel),
Polymeter idea folded into 4/4 as the Schism-style bass-vs-guitar trade.
Story: a salvage crew off the Istrian coast raises a sunken bronze bell from a reef at low tide; it swings once and hums across the fog-bound harbour."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import (Riff, derive_harmony, auto_bass, make_dh, make_kit,
                      K_, SN, SS, HAT, OHAT, RIDE, CRASH, CHINA, T1, T2, T3, Q, S, QU, QT, HT)
from day15kit import spec, sing as vsing, play

TEMPO = 108
SCALE = [3, 4, 6, 8, 10, 11, 1]           # Eb E Gb Ab Bb B Db (Eb Phrygian)
EBSTD = [63, 58, 54, 49, 44, 39]          # Eb4 Bb3 Gb3 Db3 Ab2 Eb2 (high -> low)
BASSE = [42, 37, 32, 27]                  # Gb2 Db2 Ab1 Eb1 (high -> low)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '01_Copper_Bell_at_Low_Tide_groove-metal_Eb-phrygian_Eb-standard.gp5')

reset(); SEC = {}
def sec(name, n):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter='4/4')

sec('Intro: fog on the reef', 4)                         # 1-4
sec('Riff: low-tide quintuplet hook', 8)                 # 5-12
sec('Verse 1: the crown in the coral', 8)                # 13-20
sec('Pre-chorus 1: start the winch', 4)                  # 21-24
sec('Chorus 1: copper bell at low tide', 8)              # 25-32
sec('Verse 2: four long centuries', 8)                   # 33-40
sec('Pre-chorus 2: through the swell', 4)                # 41-44
sec('Chorus 2: swing once through the fog', 8)           # 45-52
sec('Trade: bass leads, guitar answers', 8)              # 53-60
sec('Breakdown: half-time triplet bell solo', 8)         # 61-68
sec('Final chorus: hum across the bay', 8)               # 69-76
sec('Outro: the tide swings it once', 5)                 # 77-81
NB = len(gpcore.BARS); assert NB == 81
INTRO, RIFF, V1, P1, C1, V2, P2, C2, TRADE, BRK, CF, OUTRO = SEC.values()

rg = TrackBuilder(EBSTD, 'Rhythm Guitar L (Eb std)')
rg2 = TrackBuilder(EBSTD, 'Rhythm Guitar R (Eb std, panned)')
lg = TrackBuilder(EBSTD, 'Lead Guitar (Eb std)')
ba = TrackBuilder(BASSE, 'Pick Bass (Eb std)')
vo = TrackBuilder(EBSTD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

bh = Hand(ba, 0, 12, 2)
lh = Hand(lg, 2, 15, 7)
V = Voice(vo, Hand(vo, 0, 14, 5))

def shapes(tb):
    return {
        'E': tb.shape(['x', 'x', 'x', 2, 2, 0]),   # Eb5: Eb2 Bb2 Eb3
        'e': tb.shape(['x', 'x', 'x', 'x', 2, 0]),
        'F': tb.shape(['x', 'x', 'x', 3, 3, 1]),   # E5 (Phrygian b2): E2 B2 E3
        'f': tb.shape(['x', 'x', 'x', 'x', 3, 1]),
        'G': tb.shape(['x', 'x', 'x', 5, 5, 3]),   # Gb5: Gb2 Db3 Gb3
        'g': tb.shape(['x', 'x', 'x', 'x', 5, 3]),
        'A': tb.shape(['x', 'x', 'x', 7, 7, 5]),   # Ab5: Ab2 Eb3 Ab3
        'a': tb.shape(['x', 'x', 'x', 'x', 7, 5]),
        'B': tb.shape(['x', 'x', 5, 5, 3, 'x']),   # B5: B2 Gb3 B3
        'b': tb.shape(['x', 'x', 'x', 5, 3, 'x']),
        'C': tb.shape(['x', 'x', 7, 7, 5, 'x']),   # Db5: Db3 Ab3 Db4
        'c': tb.shape(['x', 'x', 'x', 7, 5, 'x']),
    }
SH = shapes(rg); SH2 = shapes(rg2)
LABEL = {'E': 'Eb5', 'F': 'E5', 'G': 'Gb5', 'A': 'Ab5', 'B': 'B5', 'C': 'Db5'}
CHORD = {'E': 'Ebm', 'e': 'Ebm', 'F': 'E', 'f': 'E', 'G': 'Gb', 'g': 'Gb',
         'A': 'Abm', 'a': 'Abm', 'B': 'B', 'b': 'B', 'C': 'Dbm', 'c': 'Dbm'}
ROOT  = {'Ebm': 'Eb1', 'E': 'E1', 'Gb': 'Gb1', 'Abm': 'Ab1', 'B': 'B1', 'Dbm': 'Db2'}
FIFTH = {'Ebm': 'Bb1', 'E': 'B1', 'Gb': 'Db2', 'Abm': 'Eb2', 'B': 'Gb2', 'Dbm': 'Ab1'}
APPROACH = {
    'Eb1': ['E1', 'Db2', 'Bb1'],
    'E1':  ['Eb1', 'Gb1', 'B1'],
    'Gb1': ['E1', 'Ab1', 'Db2'],
    'Ab1': ['Gb1', 'Bb1', 'Eb2'],
    'B1':  ['Bb1', 'Db2', 'Gb1'],
    'Db2': ['B1', 'Eb2', 'Ab1'],
}

rf = Riff(rg, SH, LABEL, NB, dead='e')
rf.R = {
    # THE hook: palm-muted 16th-quintuplets, rests in 2+3 / 3+2 cells, answered by wide open quarter chords
    'I1': 'E--- ---- ---- ----',
    'I2': 'F--- ---- ---- ----',
    'H1': '5E.Ee. 5ee.F. E--- G---',
    'H2': '5E.Ee. 5ee.F. F--- E---',
    'H3': '5.Ee.E 5F..Ee A--- G---',    # permuted second pass
    'H4': '5E..Ee 5e.Ee. B--- F---',
    'H5': '5E.Ee. 5ee.F. C--- E---',
    'H6': '5.Ee.E 5e.Fe. G--- F---',
    # Verse 1: sparse palm-muted quarters, rests for the voice
    'V1_E': 'E... e... .... e...', 'V1_F': 'F... f... .... f...',
    'V1_A': 'A... a... .... a...', 'V1_B': 'B... b... .... b...',
    # Verse 2: dotted-8th pushes (16th permutation 1..4 / ..3. )
    'V2_E': 'E..e ..e. .... E..e', 'V2_F': 'F..f ..f. .... F..f',
    'V2_A': 'A..a ..a. .... A..a', 'V2_B': 'B..b ..b. .... B..b',
    # Pre-chorus: half-bar chord moves with 3-16th syncopation
    'PC1': 'A..a ..A. B..b ..B.',
    'PC2': 'C..c ..C. F..f ..F.',
    'PC4': 'C..c ..C. F--- F---',
    # Chorus: wide open ringing chords, quintuplet turnaround every 4th bar
    'CH_E': 'E--- E--- E..e E---', 'CH_G': 'G--- G--- G..g G---',
    'CH_C': 'C--- C--- C..c C---', 'CH_B': 'B--- B--- B..b B---',
    'CH_A': 'A--- A--- A..a A---',
    'CH_Q': '5E.Ee. 5ee.E. F--- F---',
    # Trade answers (even bars)
    'TR1': '5E.Ee. 5ee.F. E--- ....',
    'TR2': '5.Ee.E 5A..Ee B--- ....',
    'TR3': '5E..Ee 5e.Ce. F--- ....',
    'TR4': '5E.Ee. 5ee.F. F--- E---',
    # Breakdown: half-time quarter-note triplets (T) & half-note triplets (H) - Slow Triplets doc
    'BK1': 'TEEe E--- ....', 'BK2': 'HFFf',
    'BK3': 'TAAa A--- ....', 'BK4': 'HFFf',
    'BK5': 'TEEe E--- ....', 'BK6': 'HCCc',
    'BK7': 'TBBb B--- ....', 'BK8': 'F--- ---- .... ....',
    'OUT1': '5E.Ee. 5ee.F. E--- ....',
    'OUT2': 'E--- ---- ---- ....',
}

rf.play(INTRO, 'I1', vel=(103, 79), ring=True)
rf.play(INTRO + 1, 'I2', vel=(103, 79), ring=True)
rf.play(INTRO + 2, 'H1', vel=(119, 95))
rf.play(INTRO + 3, 'H4', vel=(127, 95))
for i, pat in enumerate(['H1', 'H2', 'H3', 'H4', 'H1', 'H5', 'H6', 'H4']):
    rf.play(RIFF + i, pat, vel=(127, 95))
VPROG = ['E', 'F', 'E', 'A', 'E', 'F', 'B', 'F']
for i, c in enumerate(VPROG):
    rf.play(V1 + i, 'V1_' + c, vel=(111, 79))
    rf.play(V2 + i, 'V2_' + c, vel=(111, 79))
for P in (P1, P2):
    for i, pat in enumerate(['PC1', 'PC2', 'PC1', 'PC4']):
        rf.play(P + i, pat, vel=(127, 95))
CHP = ['CH_E', 'CH_G', 'CH_C', 'CH_Q', 'CH_E', 'CH_B', 'CH_A', 'CH_Q']
for C in (C1, C2, CF):
    for i, pat in enumerate(CHP):
        rf.play(C + i, pat, vel=(127, 95), ring=(pat != 'CH_Q'))
for i, pat in enumerate(['TR1', 'TR2', 'TR3', 'TR4']):
    rf.play(TRADE + 1 + 2 * i, pat, vel=(127, 95))
for i in range(8):
    rf.play(BRK + i, 'BK%d' % (i + 1), vel=(127, 95), ring=(i == 7))
rf.play(OUTRO, 'H1', vel=(127, 95))
rf.play(OUTRO + 1, 'H3', vel=(119, 95))
rf.play(OUTRO + 2, 'OUT1', vel=(111, 87))
rf.play(OUTRO + 3, 'OUT1', vel=(103, 79))
rf.play(OUTRO + 4, 'OUT2', vel=(95, 79), ring=True)
rf.run()

# Rhythm Guitar R: double-tracked copy of the same riff (hard-panned partner)
rf2 = Riff(rg2, SH2, LABEL, NB, dead='e')
rf2.R = dict(rf.R); rf2.PL = dict(rf.PL); rf2.VEL = {b: (v[0] - 8, v[1] - 8) for b, v in rf.VEL.items()}; rf2.RING = set(rf.RING)
rf2.run()

H = {}
H[TRADE]     = [(0, 'Ebm'), (8, 'E')]
H[TRADE + 2] = [(0, 'Abm'), (8, 'B')]
H[TRADE + 4] = [(0, 'Dbm'), (8, 'E')]
H[TRADE + 6] = [(0, 'Gb'),  (8, 'E')]
derive_harmony(H, rf, CHORD, ROOT, FIFTH, 'Ebm', NB)

import re
def lp(bar, s, vel=95, **kw):   # lead written in bell register, sounded an octave lower (fits Eb std frets 2-15)
    play(lg, lh, bar, re.sub(r'([A-G]b?)(\d):', lambda m: m.group(1) + str(int(m.group(2)) - 1) + ':', s), vel, **kw)
# ---------------- Lead Guitar: eerie bell motifs (Gb/Ab/Db = never a semitone from any Eb-Phrygian chord tone) ----------------
lp(INTRO,     'Gb5:2 Db5:2 Ab5:4 Gb5:8', 87, ring=True)
lp(INTRO + 1, 'Ab5:2 Gb5:2 Db5:4 Ab4:8', 87, ring=True)
for b in (RIFF + 4, OUTRO):
    lp(b,     'r:8 Gb5:2 Db5:2 Ab5:4', 103)
    lp(b + 1, 'r:8 Ab5:2 Gb5:2 Db5:4', 103)
lp(RIFF + 6, 'r:8 Gb5:2 Ab5:2 Db6:4', 103)
lp(RIFF + 7, 'r:8 Db6:2 Ab5:2 Gb5:4', 103)
def lead_chorus(bar):     # long bell tones under the voice, fills in vocal rests
    lp(bar,     'Gb5:8 Db5:8', 87, ring=True)
    lp(bar + 1, 'Db5:8 Gb5:8', 87, ring=True)
    lp(bar + 2, 'Ab5:8 Db5:8', 87, ring=True)
    lp(bar + 3, 'Gb5:2 Ab5:2 Gb5:2 Db5:2 r:8', 103)
    lp(bar + 4, 'Gb5:8 Db5:8', 87, ring=True)
    lp(bar + 5, 'Gb5:8 Ab5:8', 87, ring=True)
    lp(bar + 6, 'Ab5:8 Gb5:8', 87, ring=True)
    lp(bar + 7, 'Db5:2 Gb5:2 Ab5:2 Db6:2 r:8', 103)
for C in (C1, C2, CF): lead_chorus(C)
# Trade: lead doubles the guitar answers
lp(TRADE + 1, 'r:8 Gb5:4 Db5:4', 111)
lp(TRADE + 3, 'r:8 Ab5:4 Gb5:4', 111)
lp(TRADE + 5, 'r:8 Ab5:4 Db6:4', 111)
lp(TRADE + 7, 'r:8 Ab5:4 Gb5:4', 111)
# Breakdown: melodic half-time solo in half-note / quarter-note triplets (dark Phrygian line)
lp(BRK,     'Bb4:q3 Db5:q3 Eb5:q3 Gb5:4 Eb5:4', 111)
lp(BRK + 1, 'Ab5:h3 Gb5:h3 E5:h3', 111)
lp(BRK + 2, 'Eb5:q3 Gb5:q3 Ab5:q3 B5:4 Ab5:4', 111)
lp(BRK + 3, 'B5:h3 Ab5:h3 Gb5:h3', 111)
lp(BRK + 4, 'Gb5:q3 Eb5:q3 Db5:q3 Bb4:8', 111)
lp(BRK + 5, 'Db5:h3 E5:h3 Ab5:h3', 111)
lp(BRK + 6, 'Gb5:q3 Eb5:q3 B4:q3 Db5:4 Eb5:4', 111)
lp(BRK + 7, 'E5:8 B4:8', 103, ring=True)

# ---------------- Vocal & original lyrics ----------------
VV1 = ['Fog lies on the reef', 'off the Is-trian shore', 'tide pulls back the sea', 'bare and grey',
       'Di-vers find the crown', 'bronze in cor-al bone', 'lash the chains a-round', 'start the winch']
VV2 = ['Steel groans on the drum', 'ca-ble screams and creaks', 'sea floor lets it go', 'mouth of green',
       'Bar-na-cles and silt', 'rain down from the rim', 'four long cen-tu-ries', 'breaks the air']
VM = ['Eb4:2 Gb4:2 Bb4:2 Gb4:2 Eb4:4 r:4', 'E4:2 Gb4:2 Ab4:2 B4:2 Ab4:4 r:4',
      'Bb4:2 Gb4:2 Eb4:2 Gb4:2 Bb4:4 r:4', 'Ab4:4 B4:2 Ab4:4 r:6',
      'Eb4:2 Bb4:2 Gb4:2 Eb4:2 Bb4:4 r:4', 'Gb4:2 Ab4:2 B4:2 Ab4:2 E4:4 r:4',
      'B4:2 Ab4:2 Gb4:2 Ab4:2 Eb4:4 r:4', 'Ab4:4 Gb4:2 E4:4 r:6']
for i in range(8):
    vsing(V, V1 + i, VM[i], VV1[i])
    vsing(V, V2 + i, VM[i], VV2[i])
PM = ['Ab4:4 Eb5:4 r:4 B4:4', 'Ab4:4 r:4 B4:4 Ab4:4', 'Ab4:4 Eb5:4 r:4 B4:4', 'Ab4:4 r:4 Gb4:4 E4:4']
for P, words in ((P1, ['Hold the line', 'pull it high', 'feel it rise', 'tide swings wide']),
                 (P2, ['Turn the drum', 'one more pull', 'there it breaks', 'through the swell'])):
    for i in range(4): vsing(V, P + i, PM[i], words[i])

def sing_chorus(bar, l4, l8):
    vsing(V, bar,     'Bb4:2 Bb4:2 Gb4:2 Bb4:2 Eb5:4 r:4', 'Cop-per bell at low')
    vsing(V, bar + 1, 'Db5:4 Bb4:4 Gb4:4 r:4', 'tide rise up')
    vsing(V, bar + 2, 'E4:2 Gb4:2 Ab4:2 B4:2 Ab4:4 r:4', 'chains are hum-ming tight')
    vsing(V, bar + 3, 'r:8 Ab4:4 B4:4', l4)
    vsing(V, bar + 4, 'Eb5:4 Db5:2 Bb4:2 Gb4:4 Bb4:4', 'swing once through the fog')
    vsing(V, bar + 5, 'B4:2 Ab4:2 Gb4:2 Eb4:2 Gb4:4 r:4', 'hum a-cross the bay')
    vsing(V, bar + 6, 'Eb5:2 B4:2 Ab4:2 B4:2 Eb5:4 r:4', 'low tide, cop-per bell')
    vsing(V, bar + 7, 'r:8 Ab4:4 Gb4:4', l8)
sing_chorus(C1, 'hold on', 'ring once')
sing_chorus(C2, 'don\'t break', 'ring out')
sing_chorus(CF, 'home now', 'sing low')
vsing(V, OUTRO + 4, 'Gb4:8 Eb4:4 r:4', 'ring once')

# ---------------- Bass: Schism-style trade (bass leads odd bars), pushes into guitar rests ----------------
MANUAL = {b: [] for b in (TRADE, TRADE + 2, TRADE + 4, TRADE + 6)}
MANUAL[INTRO] = [(0, 8 * S, 'Eb1'), (12 * S, 2 * S, 'Bb1'), (14 * S, 2 * S, 'Ab1')]
MANUAL[INTRO + 1] = [(0, 8 * S, 'E1'), (12 * S, 2 * S, 'B1'), (14 * S, 2 * S, 'Ab1')]
play(ba, bh, TRADE,     'Eb1:3 Bb1:1 Eb2:2 Db2:2 E1:3 B1:1 E1:2 Gb1:2', 119)
play(ba, bh, TRADE + 2, 'Ab1:3 Eb2:1 Ab1:2 Gb1:2 B1:3 Gb2:1 B1:2 Db2:2', 119)
play(ba, bh, TRADE + 4, 'Db2:3 Ab1:1 Db2:2 B1:2 E1:3 B1:1 Ab1:2 Gb1:2', 119)
play(ba, bh, TRADE + 6, 'Gb1:3 Db2:1 Bb1:2 Ab1:2 E1:3 B1:1 E1:2 Eb1:2', 119)
EXTRA = {}
for Vb in (V1, V2):
    EXTRA[Vb]     = [(8 * S, 2 * S, 'Bb1'), (10 * S, 2 * S, 'Db2')]
    EXTRA[Vb + 2] = [(8 * S, 2 * S, 'Gb1'), (10 * S, 2 * S, 'Bb1')]
    EXTRA[Vb + 4] = [(8 * S, 2 * S, 'Bb1'), (10 * S, 2 * S, 'Gb1')]
pushes = auto_bass(ba, bh, rf, H, CHORD, ROOT, FIFTH, APPROACH, SCALE, NB, MANUAL, EXTRA,
                   rubtracks=[rg, rg2, lg, vo], guitars=[rg, rg2], vel_hit=111)

# ---------------- Drums ----------------
DR = Drums(Q); dh = make_dh(DR)
kit = make_kit(dh, rf)
F1 = [SN, SN, T1, T2, T3]
F2 = [SN, T1, T2, T3, K_]
F3 = [T1, T1, T2, T3, SN]
for b in (INTRO, INTRO + 1):
    b0 = BS(b)
    for k in range(4):
        dh(b0 + k * Q, [RIDE, T3] if k % 2 == 0 else [RIDE], 79)
    dh(b0 + 14 * S, [SN, T2], 95)
kit(INTRO + 2, cym=HAT, crash=True)
kit(INTRO + 3, cym=HAT, fill=F1)
for i in range(8):
    kit(RIFF + i, cym=OHAT if i % 2 else HAT, crash=(i in (0, 4)), fill=(F1 if i == 3 else (F2 if i == 7 else None)))
for i in range(8):
    kit(V1 + i, cym=HAT, crash=(i == 0), fill=(F1 if i == 3 else (F2 if i == 7 else None)))
for i in range(4):
    kit(P1 + i, cym=RIDE, crash=(i == 0), fill=(F3 if i == 3 else None))
for i in range(8):
    kit(C1 + i, cym=OHAT if i < 4 else RIDE, crash=(i in (0, 4)), fill=(F1 if i == 3 else (F2 if i == 7 else None)))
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
    kit(BRK + i, feel='half', cym=CHINA if i < 7 else CRASH, crash=(i in (0, 4, 7)),
        fill=(F3 if i == 3 else (F1 if i == 6 else None)))
for i in range(8):
    kit(CF + i, cym=OHAT if i % 2 else RIDE, crash=(i in (0, 4)), fill=(F1 if i == 3 else (F2 if i == 7 else None)))
for i in range(3):
    kit(OUTRO + i, cym=RIDE, crash=(i == 0), fill=(F2 if i == 2 else None))
b0 = BS(OUTRO + 3)
dh(b0, [RIDE, K_], 79); dh(b0 + 2 * Q, [RIDE, SS], 71)
dh(BS(OUTRO + 4), [K_, CRASH], 95)
DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Copper Bell at Low Tide', TEMPO,
      [(rg, 30, 0, False, 0), (rg2, 30, 1, False, 0), (lg, 29, 2, False, 0),
       (ba, 34, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2, 3], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count, 'bass_pushes', pushes)
