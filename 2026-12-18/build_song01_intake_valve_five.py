"""Song 01 (2026-12-18): 'Intake Valve Five' - progressive groove metal / Tool-influenced riff battle in 4/4, 112 BPM, 84 bars = 3:00.0.
D Dorian (D E F G A B C; B natural is the Dorian 6th; safe power chords: D5, C5, F5, G5, A5, E5 - no B5 since F# is outside key).
Tuning: Drop C guitars (D4 A3 F3 C3 G2 C2, high -> low; every open string is in D Dorian); 4-string Drop C bass (F2 C2 G1 C1) an octave below.
Tracks: Rhythm Guitar (Distortion 30), Lead/Harmony Guitar (Overdrive 29), Clean Atmospheric Guitar (Clean 27), Picked Bass (34), Voice (53), Drums (ch 9).
Story: Diver-welder Miro repairs a cracked hydroelectric dam intake valve 40 metres under a frozen reservoir in winter, counting the five-pulse pressure thumps of the turbine gate overhead while his dive-bell cable hums."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import (Riff, derive_harmony, auto_bass, make_dh, make_kit,
                      K_, SN, SS, HAT, OHAT, RIDE, CRASH, CHINA, T1, T2, T3, Q, S, QU, QT, HT)
from day15kit import spec, sing as vsing, play

TEMPO = 112
SCALE = [2, 4, 5, 7, 9, 11, 0]            # D E F G A B C (D Dorian)
DROPC = [62, 57, 53, 48, 43, 36]          # D4 A3 F3 C3 G2 C2 (high -> low)
BASSC = [41, 36, 31, 24]                  # F2 C2 G1 C1 (high -> low)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '01_Intake_Valve_Five_groove-metal_D-dorian_drop-C.gp5')

reset(); SEC = {}
def sec(name, n):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter='4/4')

sec('Intro: forty metres down', 4)                   # 1-4
sec('Riff: five-pulse intake hook', 8)               # 5-12
sec('Verse 1: the frozen dam', 8)                    # 13-20
sec('Pre-chorus 1: pressure rising (3 against 4)', 4)# 21-24
sec('Chorus 1: intake valve five', 8)                # 25-32
sec('Verse 2: weld the hairline seam', 8)            # 33-40
sec('Pre-chorus 2: turbine overhead', 4)             # 41-44
sec('Chorus 2: count the five-pulse thump', 8)       # 45-52
sec('Trade: bass leads, guitar answers', 8)          # 53-60
sec('Breakdown: half-time dive bell', 8)             # 61-68
sec('Final chorus: surface through the ice', 8)      # 69-76
sec('Outro: cable humming', 8)                       # 77-84
NB = len(gpcore.BARS); assert NB == 84
INTRO, RIFF, V1, P1, C1, V2, P2, C2, TRADE, BRK, CF, OUTRO = SEC.values()

rg = TrackBuilder(DROPC, 'Rhythm Guitar (Drop C)')
lg = TrackBuilder(DROPC, 'Lead Guitar (Drop C)')
cg = TrackBuilder(DROPC, 'Clean Atmospheric Guitar (Drop C)')
ba = TrackBuilder(BASSC, 'Picked Bass (Drop C)')
vo = TrackBuilder(DROPC, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

bh = Hand(ba, 0, 12, 2)
lh = Hand(lg, 2, 15, 7)
ch_h = Hand(cg, 0, 12, 5)
V = Voice(vo, Hand(vo, 0, 14, 5))

# Power-chord shapes in Drop C (strings 1..6 = D4, A3, F3, C3, G2, C2):
# Drop C one-finger power chords on strings 6-5-4!
# D5: fret 2 on 6,5,4 -> D2, A2, D3
# C5: fret 0 on 6,5,4 -> C2, G2, C3
# F5: fret 5 on 6,5,4 -> F2, C3, F3
# G5: fret 7 on 6,5,4 -> G2, D3, G3
# E5: fret 4 on 6,5,4 -> E2, B2, E3 (B natural = Dorian 6th!)
# A5: fret 2 on 5,4,3 -> A2, D3? No, str5=G2+2=A2, str4=C3+2=D3 (that's A-D). Better A5: str5 fret 2 (A2), str4 fret 4 (E3), str3 fret 4 (A3)!
SH = {
    'D': rg.shape(['x', 'x', 'x', 2, 2, 2]),   # D2 A2 D3
    'd': rg.shape(['x', 'x', 'x', 'x', 2, 2]), # D2 A2 (chug)
    'C': rg.shape(['x', 'x', 'x', 0, 0, 0]),   # C2 G2 C3
    'c': rg.shape(['x', 'x', 'x', 'x', 0, 0]), # C2 G2 (chug)
    'E': rg.shape(['x', 'x', 'x', 4, 4, 4]),   # E2 B2 E3
    'e': rg.shape(['x', 'x', 'x', 'x', 4, 4]), # E2 B2 (chug)
    'F': rg.shape(['x', 'x', 'x', 5, 5, 5]),   # F2 C3 F3
    'f': rg.shape(['x', 'x', 'x', 'x', 5, 5]), # F2 C3 (chug)
    'G': rg.shape(['x', 'x', 'x', 7, 7, 7]),   # G2 D3 G3
    'g': rg.shape(['x', 'x', 'x', 'x', 7, 7]), # G2 D3 (chug)
    'A': rg.shape(['x', 'x', 4, 4, 2, 'x']),   # A2 E3 A3
    'a': rg.shape(['x', 'x', 'x', 4, 2, 'x']), # A2 E3 (chug)
}
LABEL = {'D': 'D5', 'C': 'C5', 'E': 'E5', 'F': 'F5', 'G': 'G5', 'A': 'A5'}
CHORD = {'D': 'Dm', 'd': 'Dm', 'C': 'C', 'c': 'C', 'E': 'Em', 'e': 'Em',
         'F': 'F', 'f': 'F', 'G': 'G', 'g': 'G', 'A': 'Am', 'a': 'Am'}
ROOT  = {'Dm': 'D1', 'C': 'C1', 'Em': 'E1', 'F': 'F1', 'G': 'G1', 'Am': 'A1'}
FIFTH = {'Dm': 'A1', 'C': 'G1', 'Em': 'B1', 'F': 'C2', 'G': 'D2', 'Am': 'E2'}
APPROACH = {
    'D1': ['C1', 'E1', 'A1'],
    'C1': ['D1', 'G1'],
    'E1': ['D1', 'F1', 'B1'],
    'F1': ['E1', 'G1', 'C2'],
    'G1': ['F1', 'A1', 'D2'],
    'A1': ['G1', 'B1', 'E2'],
}

rf = Riff(rg, SH, LABEL, NB, dead='d')
# Hook riff: palm-muted 16th-quintuplets with rests in alternating 2+3 / 3+2 cells, answered by wide open quarter-note power chords
rf.R = {
    # Hook permutations (2+3 and 3+2 cells) + open quarter-note space
    'H1': '5D.Dd. 5dd.D. C--- D---',
    'H2': '5D.Dd. 5C..Dd d... G---',
    'H3': '5.Dd.D 5dd.C. D... F---',
    'H4': '5D..Dd 5d.Dd. E--- D---',   # E5 brings the Dorian B natural!
    'H5': '5D.Dd. 5dd.E. G--- D---',
    'H6': '5.Dd.D 5G..Dd F... C---',

    # Verse 1: stripped-back plain palm-muted quarter notes + rests for space
    'V1_D': 'D... d... .... d...',
    'V1_C': 'C... c... .... c...',
    'V1_G': 'G... g... .... g...',
    'V1_E': 'E... e... .... d...',
    'V1_F': 'F... f... .... c...',

    # Verse 2: dotted-8th syncopated pushes + rests
    'V2_D': 'D..d ..d. .... D..d',
    'V2_C': 'C..c ..c. .... C..c',
    'V2_G': 'G..g ..g. .... G..g',
    'V2_E': 'E..e ..e. .... D..d',
    'V2_F': 'F..f ..f. .... C..c',

    # Pre-chorus: 3-against-4 accent cycle (3-sixteenth / 3-eighth syncopations across 4/4)
    'PC1': 'F..f ..F. .f.. G..g',
    'PC2': '..G. .g.. E..e ..D.',
    'PC3': 'F..f ..F. .f.. G..g',
    'PC4': '..G. .g.. A--- A---',

    # Chorus: wide open ringing chords + quintuplet turnaround on bar 4/8
    'CH_D': 'D--- D--- D..d D---',
    'CH_C': 'C--- C--- C..c C---',
    'CH_G': 'G--- G--- G..g G---',
    'CH_F': 'F--- F--- E--- E---',
    'CH_Q': '5D.Dd. 5dd.C. G--- D---',

    # Trade: guitar answers on even bars (54, 56, 58, 60)
    'TR1': '5D.Dd. 5dd.E. G--- ....',
    'TR2': '5.Dd.D 5C..Dd F--- ....',
    'TR3': '5D..Dd 5d.Eg. A--- ....',
    'TR4': '5D.Dd. 5dd.C. E--- D---',

    # Breakdown: half-time quarter-note triplets (T) & half-note triplets (H)
    'BK1': 'TDDd D--- ....',
    'BK2': 'HCDD',
    'BK3': 'TGDd C--- ....',
    'BK4': 'HEDC',
    'BK5': 'TDDd E--- ....',
    'BK6': 'HFED',
    'BK7': 'TGDd F--- ....',
    'BK8': 'D--- ---- .... ....',

    # Outro
    'OUT1': '5D.Dd. 5dd.C. D--- ....',
    'OUT2': 'D--- ---- .... ....',
}

# Assign rhythm guitar bars
# Intro 1-2: bass solo; 3-4: rhythm enters
rf.play(INTRO + 2, 'H1', vel=(119, 95))
rf.play(INTRO + 3, 'H4', vel=(127, 95))

# Riff 5-12
for i, pat in enumerate(['H1', 'H2', 'H3', 'H4', 'H1', 'H5', 'H6', 'H4']):
    rf.play(RIFF + i, pat, vel=(127, 95))

# Verse 1 (13-20)
for i, pat in enumerate(['V1_D', 'V1_C', 'V1_G', 'V1_D', 'V1_D', 'V1_F', 'V1_E', 'V1_D']):
    rf.play(V1 + i, pat, vel=(111, 87))

# Pre-chorus 1 (21-24)
for i, pat in enumerate(['PC1', 'PC2', 'PC3', 'PC4']):
    rf.play(P1 + i, pat, vel=(127, 95))

# Chorus 1 (25-32)
for i, pat in enumerate(['CH_D', 'CH_G', 'CH_F', 'CH_Q', 'CH_D', 'CH_C', 'CH_G', 'CH_Q']):
    rf.play(C1 + i, pat, vel=(127, 95), ring=(pat != 'CH_Q'))

# Verse 2 (33-40)
for i, pat in enumerate(['V2_D', 'V2_C', 'V2_G', 'V2_D', 'V2_D', 'V2_F', 'V2_E', 'V2_D']):
    rf.play(V2 + i, pat, vel=(111, 87))

# Pre-chorus 2 (41-44)
for i, pat in enumerate(['PC1', 'PC2', 'PC3', 'PC4']):
    rf.play(P2 + i, pat, vel=(127, 95))

# Chorus 2 (45-52)
for i, pat in enumerate(['CH_D', 'CH_G', 'CH_F', 'CH_Q', 'CH_D', 'CH_C', 'CH_G', 'CH_Q']):
    rf.play(C2 + i, pat, vel=(127, 95), ring=(pat != 'CH_Q'))

# Trade (53-60): odd bars bass solo, even bars guitar answers
for i, pat in enumerate(['TR1', 'TR2', 'TR3', 'TR4']):
    rf.play(TRADE + 1 + 2 * i, pat, vel=(127, 95))

# Breakdown (61-68)
for i, pat in enumerate(['BK1', 'BK2', 'BK3', 'BK4', 'BK5', 'BK6', 'BK7', 'BK8']):
    rf.play(BRK + i, pat, vel=(127, 95), ring=(i == 7))

# Final chorus (69-76)
for i, pat in enumerate(['CH_D', 'CH_G', 'CH_F', 'CH_Q', 'CH_D', 'CH_C', 'CH_G', 'CH_Q']):
    rf.play(CF + i, pat, vel=(127, 95), ring=(pat != 'CH_Q'))

# Outro (77-84)
rf.play(OUTRO,     'H1', vel=(127, 95))
rf.play(OUTRO + 1, 'H4', vel=(119, 95))
rf.play(OUTRO + 2, 'OUT1', vel=(111, 87))
rf.play(OUTRO + 3, 'OUT1', vel=(103, 79))
rf.play(OUTRO + 4, 'OUT2', vel=(95, 79), ring=True)
# bars 82-84: clean guitar + bass fade out on D5

rf.run()

H = {}
H[INTRO]     = [(0, 'Dm')]
H[INTRO + 1] = [(0, 'Dm'), (12, 'C')]
H[TRADE]     = [(0, 'Dm'), (8, 'G')]
H[TRADE + 2] = [(0, 'Dm'), (8, 'F')]
H[TRADE + 4] = [(0, 'Dm'), (8, 'Em')]
H[TRADE + 6] = [(0, 'G'),  (8, 'Dm')]
H[OUTRO + 5] = [(0, 'Dm')]
H[OUTRO + 6] = [(0, 'Dm')]
H[OUTRO + 7] = [(0, 'Dm')]
derive_harmony(H, rf, CHORD, ROOT, FIFTH, 'Dm', NB)

# ---------------- Clean Atmospheric Guitar (Intro 3-4, Verses sparse swells, Breakdown, Outro) ----------------
# Pure fifths / octaves / safe chord tones to ensure 0 semitone rubs
play(cg, ch_h, INTRO + 2, 'D4:8 A3:8', 79, ring=True)
play(cg, ch_h, INTRO + 3, 'B3:8 A3:8', 79, ring=True)

for b_start in (V1, V2):
    play(cg, ch_h, b_start,     'r:8 A3:4 D4:4', 71, ring=True)
    play(cg, ch_h, b_start + 1, 'r:8 G3:4 C4:4', 71, ring=True)
    play(cg, ch_h, b_start + 2, 'r:8 B3:4 D4:4', 71, ring=True)
    play(cg, ch_h, b_start + 3, 'r:8 A3:8', 71, ring=True)
    play(cg, ch_h, b_start + 4, 'r:8 A3:4 D4:4', 71, ring=True)
    play(cg, ch_h, b_start + 5, 'r:8 C4:4 F4:4', 71, ring=True)
    play(cg, ch_h, b_start + 6, 'r:8 B3:4 E4:4', 71, ring=True)
    play(cg, ch_h, b_start + 7, 'r:8 A3:8', 71, ring=True)

# Breakdown eerie high fifths/octaves in rests
play(cg, ch_h, BRK,     'r:12 A4:4', 79, ring=True)
play(cg, ch_h, BRK + 2, 'r:12 G4:4', 79, ring=True)
play(cg, ch_h, BRK + 4, 'r:12 B4:4', 79, ring=True)
play(cg, ch_h, BRK + 6, 'r:12 A4:4', 79, ring=True)
play(cg, ch_h, BRK + 7, 'D4:8 A4:8', 79, ring=True)

# Outro atmospheric Dorian arpeggio (bars 81-84)
play(cg, ch_h, OUTRO + 4, 'r:8 D4:4 A4:4', 79, ring=True)
play(cg, ch_h, OUTRO + 5, 'D4:4 A3:4 F4:4 A3:4', 79, ring=True)
play(cg, ch_h, OUTRO + 6, 'D4:4 A3:4 B3:4 A3:4', 71, ring=True)
play(cg, ch_h, OUTRO + 7, 'D4:16', 79, ring=True)

# ---------------- Lead / Harmony Guitar ----------------
# Riff section: high Dorian counter-line on bars 9-12 (second half of Riff)
play(lg, lh, RIFF + 4, 'r:8 C5:4 D5:4', 103)
play(lg, lh, RIFF + 5, 'r:8 B4:4 A4:4', 103)
play(lg, lh, RIFF + 6, 'r:8 F4:4 G4:4', 103)
play(lg, lh, RIFF + 7, 'r:8 B4:4 A4:4', 103)

# Chorus harmony lines (safe chord tones: D5=D/A, G5=G/D/B, F5=F/C/A, E5=E/B, C5=C/G)
def lead_chorus(bar):
    play(lg, lh, bar,     'A4:4 D5:4 r:4 A4:4', 103)
    play(lg, lh, bar + 1, 'B4:4 D5:4 r:4 B4:4', 103)
    play(lg, lh, bar + 2, 'C5:4 A4:4 B4:8', 103)
    play(lg, lh, bar + 3, 'r:8 B4:4 A4:4', 103)
    play(lg, lh, bar + 4, 'D5:4 A4:4 r:4 D5:4', 103)
    play(lg, lh, bar + 5, 'C5:4 G4:4 r:4 C5:4', 103)
    play(lg, lh, bar + 6, 'D5:4 B4:4 r:4 G4:4', 103)
    play(lg, lh, bar + 7, 'r:8 B4:4 A4:4', 103)

lead_chorus(C1)
lead_chorus(C2)
lead_chorus(CF)

# Trade guitar answers (doubling/harmonising the guitar answer bars 54, 56, 58, 60)
play(lg, lh, TRADE + 1, 'r:8 B4:4 D5:4', 111)
play(lg, lh, TRADE + 3, 'r:8 C5:4 A4:4', 111)
play(lg, lh, TRADE + 5, 'r:8 E5:4 A4:4', 111)
play(lg, lh, TRADE + 7, 'r:8 B4:4 A4:4', 111)

# ---------------- Vocal Melody & Original Lyrics (Miro under the frozen dam) ----------------
# Verse 1 (13-20): safe tones over Dm, C, G, Dm, Dm, F, Em, Dm
vsing(V, V1,     'D4:2 F4:2 A4:2 F4:2 D4:4 r:4', 'For-ty me-tres down')
vsing(V, V1 + 1, 'G4:2 E4:2 C4:2 E4:2 G4:4 r:4', 'un-der win-ter ice')
vsing(V, V1 + 2, 'B4:2 G4:2 D4:2 G4:2 B4:4 r:4', 'steel gate groans a-bove')
vsing(V, V1 + 3, 'A4:4 F4:2 D4:4 r:6', 'cold and black')
vsing(V, V1 + 4, 'D4:2 A4:2 F4:2 D4:2 A4:4 r:4', 'Dive-bell ca-ble hums')
vsing(V, V1 + 5, 'F4:2 A4:2 C5:2 A4:2 F4:4 r:4', 'in my hel-met glass')
vsing(V, V1 + 6, 'B4:2 G4:2 E4:2 G4:2 D4:4 r:4', 'five dull pres-sure thumps')
vsing(V, V1 + 7, 'A4:4 F4:2 D4:4 r:6', 'count them slow')

# Pre-chorus 1 (21-24): chords F..G, G..E..D, F..G, G..A
vsing(V, P1,     'A4:4 C5:4 r:4 D5:4', 'Hold the torch')
vsing(V, P1 + 1, 'B4:4 r:4 B4:4 A4:4', 'in the dark')
vsing(V, P1 + 2, 'A4:4 C5:4 r:4 D5:4', 'feel the gate')
vsing(V, P1 + 3, 'B4:4 r:4 A4:4 E4:4', 'pulse in five')

def sing_chorus(bar, line4):
    vsing(V, bar,     'D5:4 A4:2 D5:2 F4:4 A4:4', 'In-take valve five holds')
    vsing(V, bar + 1, 'B4:2 G4:2 B4:2 D5:2 B4:4 r:4', 'hear the tur-bine beat')
    vsing(V, bar + 2, 'C5:4 A4:2 F4:2 B4:4 G4:4', 'welds burn white be-low')
    vsing(V, bar + 3, 'r:8 B4:4 A4:4', 'hold tight')
    vsing(V, bar + 4, 'D5:4 A4:2 F4:2 D4:4 A4:4', 'Count the five-pulse thump')
    vsing(V, bar + 5, 'C5:4 G4:2 E4:2 C4:4 G4:4', 'through the fro-zen stone')
    vsing(V, bar + 6, 'D5:2 B4:2 G4:2 B4:2 D5:4 r:4', 'Mi-ro seals the seam')
    vsing(V, bar + 7, 'r:8 B4:4 A4:4', line4)

sing_chorus(C1, 'stay calm')

# Verse 2 (33-40)
vsing(V, V2,     'D4:2 F4:2 A4:2 F4:2 D4:4 r:4', 'Hair-line crack runs deep')
vsing(V, V2 + 1, 'G4:2 E4:2 C4:2 E4:2 G4:4 r:4', 'by the i-ron ring')
vsing(V, V2 + 2, 'B4:2 G4:2 D4:2 G4:2 B4:4 r:4', 'sparks hiss in the silt')
vsing(V, V2 + 3, 'A4:4 F4:2 D4:4 r:6', 'blue and bright')
vsing(V, V2 + 4, 'D4:2 A4:2 F4:2 D4:2 A4:4 r:4', 'Air hose clicks my neck')
vsing(V, V2 + 5, 'F4:2 A4:2 C5:2 A4:2 F4:4 r:4', 'gauge drops ten more bars')
vsing(V, V2 + 6, 'B4:2 G4:2 E4:2 G4:2 D4:4 r:4', 'one more bead of steel')
vsing(V, V2 + 7, 'A4:4 F4:2 D4:4 r:6', 'locks the gate')

# Pre-chorus 2 (41-44)
vsing(V, P2,     'A4:4 C5:4 r:4 D5:4', 'Cut the arc')
vsing(V, P2 + 1, 'B4:4 r:4 B4:4 A4:4', 'check the line')
vsing(V, P2 + 2, 'A4:4 C5:4 r:4 D5:4', 'let the flood')
vsing(V, P2 + 3, 'B4:4 r:4 A4:4 E4:4', 'ride in five')

sing_chorus(C2, 'hold fast')

# Breakdown chant (61-68) — quarter-note and half-note triplets
vsing(V, BRK,     'r:8 D4:q3 A4:q3 F4:q3', 'One two three')
vsing(V, BRK + 1, 'G4:h3 A4:h3 D4:h3', 'four and five')
vsing(V, BRK + 2, 'r:8 G4:q3 D4:q3 C4:q3', 'seal the gate')
vsing(V, BRK + 3, 'B4:h3 A4:h3 G4:h3', 'keep it dry')
vsing(V, BRK + 4, 'r:8 D4:q3 A4:q3 B4:q3', 'winch me up')
vsing(V, BRK + 5, 'A4:h3 G4:h3 D4:h3', 'through the ice')

sing_chorus(CF, 'home now')

# ---------------- Bass: Intro solo, Tool-style 4/4 Trade, and auto_bass pushes into guitar rests ----------------
MANUAL = {b: [] for b in (INTRO, INTRO + 1, TRADE, TRADE + 2, TRADE + 4, TRADE + 6, OUTRO + 5, OUTRO + 6, OUTRO + 7)}

# Intro solo (bars 1-2): picked bass states the 16th-quintuplet Dorian hook alone
play(ba, bh, INTRO,     'D1:5 r:5 D1:5 D1:5 r:5 D1:5 D1:5 r:5 D1:5 r:5 C1:4 D1:4', 111)
play(ba, bh, INTRO + 1, 'D1:5 r:5 D1:5 D1:5 r:5 C1:5 r:5 r:5 D1:5 D1:5 A1:2 B1:2 G1:4', 111)

# Tool-style 4/4 Trade (odd bars 53, 55, 57, 59): bass leads with syncopated D Dorian riff
play(ba, bh, TRADE,     'D1:3 A1:1 D2:2 A1:2 G1:3 B1:1 A1:2 D1:2', 119)
play(ba, bh, TRADE + 2, 'D1:3 A1:1 C2:2 A1:2 F1:3 C2:1 A1:2 G1:2', 119)
play(ba, bh, TRADE + 4, 'D1:3 A1:1 D2:2 C2:2 E1:3 B1:1 A1:2 G1:2', 119)
play(ba, bh, TRADE + 6, 'G1:3 D2:1 B1:2 G1:2 D1:3 A1:1 F1:2 D1:2', 119)

# Outro fade bass (82-84)
play(ba, bh, OUTRO + 5, 'D1:8 A1:4 D1:4', 95)
play(ba, bh, OUTRO + 6, 'D1:8 G1:4 A1:4', 87)
play(ba, bh, OUTRO + 7, 'D1:16', 79)

# Extra bass fills dropped into guitar rests in verses
EXTRA = {
    V1:     [(8 * S, 2 * S, 'A1'), (10 * S, 2 * S, 'C2')],
    V1 + 1: [(8 * S, 2 * S, 'G1'), (10 * S, 2 * S, 'A1')],
    V1 + 2: [(8 * S, 2 * S, 'D2'), (10 * S, 2 * S, 'B1')],
    V1 + 4: [(8 * S, 2 * S, 'A1'), (10 * S, 2 * S, 'F1')],
    V1 + 5: [(8 * S, 2 * S, 'C2'), (10 * S, 2 * S, 'A1')],
    V1 + 6: [(8 * S, 2 * S, 'B1'), (10 * S, 2 * S, 'G1')],
    V2:     [(8 * S, 2 * S, 'A1'), (10 * S, 2 * S, 'C2')],
    V2 + 2: [(8 * S, 2 * S, 'D2'), (10 * S, 2 * S, 'B1')],
    V2 + 5: [(8 * S, 2 * S, 'C2'), (10 * S, 2 * S, 'A1')],
}

pushes = auto_bass(ba, bh, rf, H, CHORD, ROOT, FIFTH, APPROACH, SCALE, NB, MANUAL, EXTRA,
                   rubtracks=[rg, lg, cg, vo], guitars=[rg, cg], vel_hit=111)

# ---------------- Drums ----------------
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

for i in range(8):
    kit(RIFF + i, cym=OHAT if i % 2 else HAT, crash=(i in (0, 4)), fill=(F1 if i == 3 else (F2 if i == 7 else None)))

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

# Trade (53-60): tribal toms under bass solo (odd), full kit under guitar answer (even)
for i in range(8):
    b = TRADE + i; b0 = BS(b)
    if i % 2 == 0:
        for sl in (0, 6, 8, 14): dh(b0 + sl * S, [K_, T3], 103)
        for sl in (4, 12): dh(b0 + sl * S, [SN, HAT], 111)
        for sl in (2, 10): dh(b0 + sl * S, [T2], 87)
    else:
        kit(b, cym=OHAT, crash=(i == 1), fill=(F2 if i == 7 else None))

# Breakdown (61-68): half-time feel
for i in range(8):
    kit(BRK + i, feel='half', cym=CHINA if i < 7 else CRASH, crash=(i in (0, 4, 7)),
        fill=(F3 if i == 3 else (F1 if i == 6 else None)))

for i in range(8):
    kit(CF + i, cym=OHAT if i % 2 else RIDE, crash=(i in (0, 4)), fill=(F1 if i == 3 else (F2 if i == 7 else None)))

# Outro (77-84)
for i in range(4):
    kit(OUTRO + i, cym=RIDE, crash=(i == 0), fill=(F2 if i == 3 else None))
dh(BS(OUTRO + 4), [K_, CRASH], 111)
for i in (5, 6):
    b0 = BS(OUTRO + i)
    dh(b0, [RIDE, K_], 79)
    dh(b0 + 2 * Q, [RIDE, SS], 71)
dh(BS(OUTRO + 7), [K_, CRASH], 95)

DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Intake Valve Five', TEMPO,
      [(rg, 30, 0, False, 0), (lg, 29, 1, False, 0), (cg, 27, 2, False, 0),
       (ba, 34, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2, 3], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count, 'bass_pushes', pushes)
