"""Song 02 (2026-12-18): 'Tandem Down the Cobbles' - upbeat indie/alt-rock pop-rock storytelling song in E major, 124 BPM, 94 bars (90 x 4/4 + 4 x 3/4) = 3:00.0.
Key: E major (E F# G# A B C# D#; open-string ringing voicings: E, Aadd9, C#m7, Bsus4, F#m11, G#m).
Tuning: Standard guitars (E4 B3 G3 D3 A2 E2) and 4-string standard bass (G2 D2 A1 E1).
Tracks: Acoustic Guitar (25), Overdrive Rhythm Guitar (29), Clean Lead Guitar (27), Fingered Bass (33), Voice (53), Drums (ch 9).
Story: Sisters Petra and Nina fix a rusted tandem bicycle from their grandfather's shed in Zagreb and race it down the cobbled Upper Town hill at sunrise before the first tram wakes up, wobbling around corners until they coast past the bakery with warm bread in the basket."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, chord as cput, drow, S

TEMPO = 124
SCALE = [4, 6, 8, 9, 11, 1, 3]          # E F# G# A B C# D#
STD   = [64, 59, 55, 50, 45, 40]        # E4 B3 G3 D3 A2 E2
BASSN = [43, 38, 33, 28]                # G2 D2 A1 E1
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '02_Tandem_Down_the_Cobbles_indie-pop-rock_E-major_standard.gp5')

reset(); SEC = {}
def sec(name, n, meter='4/4'):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter=meter)

sec('Intro: cobbles at sunrise', 4, '4/4')            # 1-4
sec("Verse 1: grandpa's shed", 12, '4/4')             # 5-16
sec('Breath 1: wobble at the gate (3/4)', 1, '3/4')   # 17
sec('Pre-chorus 1: chain clicks tight', 4, '4/4')     # 18-21
sec('Chorus 1: tandem down the cobbles', 12, '4/4')   # 22-33
sec('Breath 2: round the stone arch (3/4)', 1, '3/4') # 34
sec('Verse 2: before the first tram', 12, '4/4')      # 35-46
sec('Breath 3: tilt into the turn (3/4)', 1, '3/4')   # 47
sec('Pre-chorus 2: bells and cobblestones', 4, '4/4') # 48-51
sec('Chorus 2: pedal side by side', 12, '4/4')        # 52-63
sec('Bridge: coasting past the bakery', 10, '4/4')    # 64-73
sec('Breath 4: warm bread in the basket (3/4)', 1, '3/4') # 74
sec('Final chorus: Upper Town at dawn', 12, '4/4')    # 75-86
sec('Outro: freewheel to the square', 8, '4/4')       # 87-94
NB = len(gpcore.BARS); assert NB == 94
INTRO, V1, BR1, P1, C1, BR2, V2, BR3, P2, C2, BRG, BR4, CF, OUTRO = SEC.values()

ac = TrackBuilder(STD, 'Acoustic Guitar')
od = TrackBuilder(STD, 'Overdrive Rhythm Guitar')
ld = TrackBuilder(STD, 'Clean Lead Guitar')
ba = TrackBuilder(BASSN, 'Fingered Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

bh = Hand(ba, 0, 12, 2)
lh = Hand(ld, 4, 14, 7)
V  = Voice(vo, Hand(vo, 0, 14, 4))

# Open-string ringing E-major voicings (high -> low strings, all frets 0-6, zero internal semitones)
AC_SH = {
    'E':     ac.shape([0, 0, 1, 2, 2, 0]),     # E2 B2 E3 G#3 B3 E4
    'Aadd9': ac.shape([0, 2, 4, 2, 0, 'x']),   # A2 E3 B3 C#4 E4
    'C#m7':  ac.shape([0, 0, 6, 6, 4, 'x']),   # C#3 G#3 C#4 B3 E4
    'Bsus4': ac.shape([0, 0, 4, 4, 2, 'x']),   # B2 F#3 B3 B3 E4 -> avoid unison B3/B3, use [0, 0, 4, 4, 2, 'x']? str3 fret 4 is B3, str2 open is B3! Let's use [0, 2? no C#], [0, 'x', 4, 4, 2, 'x'] = E4 B3 F#3 B2!
    'F#m11': ac.shape([0, 0, 2, 4, 'x', 2]),   # F#2 F#3 A3 B3 E4
    'G#m':   ac.shape([4, 4, 4, 6, 6, 4]),     # G#2 D#3 G#3 B3 D#4 G#4
}
AC_SH['Bsus4'] = ac.shape([0, 'x', 4, 4, 2, 'x'])  # B2 F#3 B3 E4 (no unison!)
AC_SH['C#m7']  = ac.shape([0, 0, 'x', 6, 4, 'x'])  # C#3 G#3 B3 E4 (clean 4-note ringing voicing, no unison!)

# Overdrive power/dyad voicings (clean, punchy, sitting >= 4th above bass)
OD_SH = {
    'E':     od.shape(['x', 'x', 1, 2, 2, 0]),     # E2 B2 E3 G#3
    'Aadd9': od.shape(['x', 'x', 4, 2, 0, 'x']),   # A2 E3 B3
    'C#m7':  od.shape(['x', 'x', 6, 6, 4, 'x']),   # C#3 G#3 C#4
    'Bsus4': od.shape(['x', 'x', 4, 4, 2, 'x']),   # B2 F#3 B3
    'F#m11': od.shape(['x', 'x', 2, 4, 'x', 2]),   # F#2 F#3 A3
    'G#m':   od.shape(['x', 'x', 4, 6, 6, 4]),     # G#2 D#3 G#3 B3
}

# Chord harmony table: bar -> [(slot, chord_name)]
# Notice chord pushes on the 'and of 4' (slot 14) in choruses and intro!
H = {}
def set_h(bar, chord_list):
    H[bar] = chord_list

# Intro (1-4): E -> push Aadd9 -> C#m7 -> push Bsus4
set_h(1, [(0, 'E'), (14, 'Aadd9')])
set_h(2, [(0, 'Aadd9')])
set_h(3, [(0, 'C#m7'), (14, 'Bsus4')])
set_h(4, [(0, 'Bsus4')])

# Verse 1 (5-16): A-B-A-C phrasing
v_prog = [
    [(0, 'E')], [(0, 'C#m7')], [(0, 'Aadd9')], [(0, 'Bsus4')],
    [(0, 'E')], [(0, 'C#m7')], [(0, 'F#m11')], [(0, 'Bsus4')],
    [(0, 'Aadd9')], [(0, 'E')], [(0, 'F#m11')], [(0, 'Bsus4')],
]
for i, ch in enumerate(v_prog): set_h(V1 + i, ch)
set_h(BR1, [(0, 'Bsus4')])

# Pre-chorus 1 (18-21)
for i, ch in enumerate(['F#m11', 'G#m', 'Aadd9', 'Bsus4']): set_h(P1 + i, [(0, ch)])

# Chorus (12 bars) — with eighth-note anticipation pushes on 'and of 4' (slot 14)!
c_prog = [
    [(0, 'E'), (14, 'Bsus4')],
    [(0, 'Bsus4'), (14, 'C#m7')],
    [(0, 'C#m7'), (14, 'Aadd9')],
    [(0, 'Aadd9')],
    [(0, 'E'), (14, 'Bsus4')],
    [(0, 'Bsus4'), (14, 'C#m7')],
    [(0, 'C#m7'), (14, 'Aadd9')],
    [(0, 'Aadd9')],
    [(0, 'F#m11')], [(0, 'Bsus4')], [(0, 'Aadd9')], [(0, 'Bsus4')],
]
for i, ch in enumerate(c_prog): set_h(C1 + i, ch)
set_h(BR2, [(0, 'E')])

# Verse 2 (35-46)
for i, ch in enumerate(v_prog): set_h(V2 + i, ch)
set_h(BR3, [(0, 'Bsus4')])

# Pre-chorus 2 (48-51)
for i, ch in enumerate(['F#m11', 'G#m', 'Aadd9', 'Bsus4']): set_h(P2 + i, [(0, ch)])

# Chorus 2 (52-63)
for i, ch in enumerate(c_prog): set_h(C2 + i, ch)

# Bridge (64-73): reflective coasting past the bakery
brg_prog = ['C#m7', 'G#m', 'Aadd9', 'E', 'F#m11', 'G#m', 'Aadd9', 'Bsus4', 'Aadd9', 'Bsus4']
for i, ch in enumerate(brg_prog): set_h(BRG + i, [(0, ch)])
set_h(BR4, [(0, 'Bsus4')])

# Final Chorus (75-86)
for i, ch in enumerate(c_prog): set_h(CF + i, ch)

# Outro (87-94)
out_prog = [
    [(0, 'E'), (14, 'Aadd9')], [(0, 'Aadd9')],
    [(0, 'C#m7'), (14, 'Bsus4')], [(0, 'Bsus4')],
    [(0, 'E')], [(0, 'Aadd9')], [(0, 'Bsus4')], [(0, 'E')],
]
for i, ch in enumerate(out_prog): set_h(OUTRO + i, ch)

# ---------------- Acoustic Guitar: RRG 3-loudness-level (111 / 79 / 47) sixteenth-note permutations ----------------
# A-B-A-C call-and-response strum patterns; chord changes pushed on 'and of 4' (slot 14) where H[bar] has a slot-14 chord!
# Pattern tuples: (slot, len, vel, dead)
# Three loudness levels: 111 (accent), 79 (medium), 47 (ghost) — >= 2 GP5 velocity steps apart!
PAT_A = [(0, 2, 111, False), (2, 1, 47, False), (3, 1, 79, False),   # gallop 1 . & a
         (4, 2, 111, False), (6, 2, 79, False),                       # beat 2
         (8, 1, 47, True),   (9, 1, 79, False), (10, 2, 111, False),  # off-beat . e & .
         (12, 2, 79, False), (14, 2, 111, False)]                     # beat 4 + push on 'and of 4'

PAT_B = [(0, 1, 111, False), (1, 1, 47, False), (2, 2, 79, False),   # reverse gallop 1 e & .
         (4, 2, 111, False), (6, 1, 47, False), (7, 1, 79, False),    # gallop
         (10, 2, 111, False),                                         # rest on beat 3, hit '& of 3'
         (12, 2, 79, False), (14, 2, 111, False)]

PAT_C = [(0, 2, 111, False), (3, 1, 79, False),
         (4, 1, 47, True),   (6, 2, 111, False),
         (8, 2, 79, False),  (11, 1, 47, False),
         (12, 2, 111, False),(14, 2, 111, False)]

PAT_V = [(0, 2, 111, False), (2, 1, 47, False), (3, 1, 79, False),   # verse: leaves space at slots 8-9 for bass!
         (4, 2, 111, False), (6, 2, 79, False),
         (10, 2, 111, False),(12, 2, 79, False)]

PAT_34 = [(0, 2, 111, False), (2, 2, 79, False), (4, 1, 47, False),
          (5, 1, 79, False),  (6, 2, 111, False), (8, 4, 111, False)]

def chord_for(bar, slot):
    ch = H[bar][0][1]
    for s_, c in H[bar]:
        if s_ <= slot: ch = c
    return ch

def strum_bar(bar, pat):
    seen = set()
    for sl, ln, v, dead in pat:
        ch = chord_for(bar, sl)
        notes = [(s_, f, 'dead') for s_, f, _ in AC_SH[ch]] if dead else AC_SH[ch]
        txt = ch if (not dead and (sl == 0 or (sl == 14 and len(H[bar]) > 1)) and ch not in seen) else None
        if txt: seen.add(ch)
        cput(ac, bar, sl, ln, notes, vel=v, text=txt, accent=(v >= 111), ring=(not dead and ln >= 2))

for b in range(1, NB + 1):
    if gpcore.BARS[b - 1]['meter'] == '3/4':
        strum_bar(b, PAT_34)
    elif b == NB:
        cput(ac, b, 0, 16, AC_SH['E'], vel=111, text='E', ring=True)
    elif (V1 <= b < BR1) or (V2 <= b < BR3):
        strum_bar(b, PAT_V if (b % 4 != 3) else PAT_B)
    elif BRG <= b < BR4:
        strum_bar(b, PAT_B if b % 2 == 0 else PAT_V)
    else:
        # A-B-A-C call-and-response across 4-bar phrases!
        m = (b - 1) % 4
        strum_bar(b, [PAT_A, PAT_B, PAT_A, PAT_C][m])

# ---------------- Overdrive Rhythm Guitar (Pre-choruses, Choruses, Bridge climax, Outro 87-90) ----------------
def od_chorus_bar(bar):
    ch0 = H[bar][0][1]
    cput(od, bar, 0, 4, OD_SH[ch0], vel=111, text=ch0, accent=True)
    cput(od, bar, 4, 2, OD_SH[ch0], vel=79, palm=True)
    cput(od, bar, 6, 4, OD_SH[ch0], vel=111)
    cput(od, bar, 10, 2, OD_SH[ch0], vel=79, palm=True)
    ch14 = chord_for(bar, 14)
    cput(od, bar, 14, 2, OD_SH[ch14], vel=111, text=(ch14 if ch14 != ch0 else None), accent=True)

for b in list(range(P1, P1 + 4)) + list(range(P2, P2 + 4)):
    ch0 = H[b][0][1]
    for sl in (0, 2, 4, 6, 8, 10, 12, 14):
        cput(od, b, sl, 2, OD_SH[ch0], vel=(111 if sl in (0, 6, 12) else 79), palm=(sl not in (0, 6, 12)),
             text=(ch0 if sl == 0 else None))

for b in list(range(C1, C1 + 12)) + list(range(C2, C2 + 12)) + list(range(CF, CF + 12)):
    od_chorus_bar(b)

for b in range(BRG + 4, BR4):
    ch0 = H[b][0][1]
    cput(od, b, 0, 8, OD_SH[ch0], vel=103, text=ch0, ring=True)
    cput(od, b, 8, 8, OD_SH[ch0], vel=95, ring=True)

for b in range(OUTRO, OUTRO + 4):
    od_chorus_bar(b)
cput(od, OUTRO + 7, 0, 16, OD_SH['E'], vel=111, text='E', ring=True)

# ---------------- Clean Lead Guitar: chord-top ringing melody on high strings ----------------
# Intro hook (bars 1-4)
play(ld, lh, 1, 'G#4:2 B4:2 E5:4 B4:2 G#4:4 A4:2', 103, ring=True)
play(ld, lh, 2, 'C#5:4 B4:2 A4:4 E4:6', 103, ring=True)
play(ld, lh, 3, 'G#4:2 B4:2 C#5:4 B4:2 G#4:4 F#4:2', 103, ring=True)
play(ld, lh, 4, 'B4:4 F#4:4 E4:8', 103, ring=True)

# Verse 2 subtle chord-top counter-melody (safe tones per chord!)
play(ld, lh, V2,     'r:8 B4:4 G#4:4', 87, ring=True)
play(ld, lh, V2 + 1, 'r:8 C#5:4 B4:4', 87, ring=True)
play(ld, lh, V2 + 2, 'r:8 C#5:4 E5:4', 87, ring=True)
play(ld, lh, V2 + 3, 'r:8 B4:4 F#4:4', 87, ring=True)
play(ld, lh, V2 + 4, 'r:8 B4:4 E5:4', 87, ring=True)
play(ld, lh, V2 + 5, 'r:8 G#4:4 B4:4', 87, ring=True)
play(ld, lh, V2 + 6, 'r:8 A4:4 B4:4', 87, ring=True)
play(ld, lh, V2 + 7, 'r:8 F#4:4 B4:4', 87, ring=True)

# Chorus chord-top chime hook (safe tones: E->E/G#/B, Bsus4->B/E/F#, C#m7->C#/E/G#/B, Aadd9->A/B/C#/E, F#m11->F#/A/B/E)
def lead_chorus(bar):
    play(ld, lh, bar,     'E5:4 B4:4 G#4:4 B4:2 F#4:2', 103, ring=True)
    play(ld, lh, bar + 1, 'B4:4 E5:4 F#4:4 B4:2 G#4:2', 103, ring=True)
    play(ld, lh, bar + 2, 'C#5:4 B4:4 G#4:4 B4:2 A4:2', 103, ring=True)
    play(ld, lh, bar + 3, 'C#5:4 B4:4 A4:4 E4:4', 103, ring=True)
    play(ld, lh, bar + 4, 'E5:4 B4:4 G#4:4 B4:2 F#4:2', 103, ring=True)
    play(ld, lh, bar + 5, 'B4:4 F#4:4 E5:4 B4:2 G#4:2', 103, ring=True)
    play(ld, lh, bar + 6, 'E5:4 C#5:4 B4:4 G#4:2 A4:2', 103, ring=True)
    play(ld, lh, bar + 7, 'C#5:4 E5:4 B4:8', 103, ring=True)
    play(ld, lh, bar + 8, 'A4:4 B4:4 E5:4 A4:4', 103, ring=True)
    play(ld, lh, bar + 9, 'B4:4 F#4:4 E5:4 B4:4', 103, ring=True)
    play(ld, lh, bar + 10,'C#5:4 B4:4 A4:4 E4:4', 103, ring=True)
    play(ld, lh, bar + 11,'B4:4 F#4:4 E4:8', 103, ring=True)

lead_chorus(C1)
lead_chorus(C2)
lead_chorus(CF)

# Bridge sparkling lead melody (bars 64-73)
play(ld, lh, BRG,     'C#5:4 B4:4 G#4:4 E4:4', 95, ring=True)
play(ld, lh, BRG + 1, 'D#5:4 B4:4 G#4:8', 95, ring=True)
play(ld, lh, BRG + 2, 'C#5:4 B4:4 A4:4 E4:4', 95, ring=True)
play(ld, lh, BRG + 3, 'G#4:4 B4:4 E5:8', 95, ring=True)
play(ld, lh, BRG + 4, 'A4:4 B4:4 C#5:4 A4:4', 103, ring=True)
play(ld, lh, BRG + 5, 'B4:4 D#5:4 G#4:8', 103, ring=True)
play(ld, lh, BRG + 6, 'C#5:4 B4:4 A4:4 C#5:4', 103, ring=True)
play(ld, lh, BRG + 7, 'B4:4 F#4:4 E5:8', 103, ring=True)
play(ld, lh, BRG + 8, 'E5:4 C#5:4 B4:4 A4:4', 103, ring=True)
play(ld, lh, BRG + 9, 'B4:4 F#4:4 B4:8', 103, ring=True)

# Outro chime hook
play(ld, lh, OUTRO,     'G#4:2 B4:2 E5:4 B4:2 G#4:4 A4:2', 103, ring=True)
play(ld, lh, OUTRO + 1, 'C#5:4 B4:2 A4:4 E4:6', 103, ring=True)
play(ld, lh, OUTRO + 2, 'G#4:2 B4:2 C#5:4 B4:2 G#4:4 F#4:2', 103, ring=True)
play(ld, lh, OUTRO + 3, 'B4:4 F#4:4 E4:8', 103, ring=True)
play(ld, lh, OUTRO + 4, 'G#4:4 B4:4 E5:8', 95, ring=True)
play(ld, lh, OUTRO + 5, 'C#5:4 B4:4 A4:8', 87, ring=True)
play(ld, lh, OUTRO + 6, 'B4:4 F#4:4 B4:8', 87, ring=True)
play(ld, lh, OUTRO + 7, 'E5:16', 95, ring=True)

# ---------------- Vocal Melody & Original Lyrics (Petra & Nina on the tandem in Zagreb) ----------------
# Safe tones per chord:
# E: E, G#, B, F#, C# (avoid A, D#)
# Aadd9: A, B, C#, E, F# (avoid G#, D#)
# C#m7: C#, E, G#, B, F# (avoid A, D#)
# Bsus4: B, E, F#, C# (avoid D#? no, Bsus4 has E so avoid D#!)
# F#m11: F#, A, B, C#, E (avoid G#, D#)
# G#m: G#, B, D#, F#, C# (avoid E, A!)

# Verse 1 (5-16): E, C#m7, Aadd9, Bsus4 | E, C#m7, F#m11, Bsus4 | Aadd9, E, F#m11, Bsus4
vsing(V, V1,      'G#4:2 B4:2 G#4:2 E4:2 B4:4 r:4', 'Rus-ted tan-dem frame')
vsing(V, V1 + 1,  'G#4:2 B4:2 C#5:2 B4:2 G#4:4 r:4', 'in our grand-pas shed')
vsing(V, V1 + 2,  'A4:2 B4:2 C#5:2 B4:2 A4:4 r:4', 'Pe-tra oils the chain')
vsing(V, V1 + 3,  'B4:4 F#4:2 E4:4 r:6', 'Ni-na grins')
vsing(V, V1 + 4,  'G#4:2 B4:2 E5:2 B4:2 G#4:4 r:4', 'Sun-rise hits the roofs')
vsing(V, V1 + 5,  'C#5:2 B4:2 G#4:2 E4:2 B4:4 r:4', 'o-ver Up-per Town')
vsing(V, V1 + 6,  'A4:2 B4:2 C#5:2 A4:2 F#4:4 r:4', 'two old seats for two')
vsing(V, V1 + 7,  'B4:4 F#4:2 E4:4 r:6', 'push off now')
vsing(V, V1 + 8,  'C#5:2 B4:2 A4:2 E4:2 A4:4 r:4', 'Wob-ble through the gate')
vsing(V, V1 + 9,  'G#4:2 B4:2 E4:2 G#4:2 B4:4 r:4', 'stones be-neath the wheels')
vsing(V, V1 + 10, 'A4:2 B4:2 C#5:2 A4:2 F#4:4 r:4', 'laugh-ing as we lean')
vsing(V, V1 + 11, 'B4:4 F#4:2 E4:4 r:6', 'hold the bars')

# Pre-chorus 1 (18-21): F#m11, G#m, Aadd9, Bsus4
vsing(V, P1,     'A4:4 C#5:2 B4:4 A4:2 r:4', 'Count to three and')
vsing(V, P1 + 1, 'B4:4 D#5:2 B4:4 G#4:2 r:4', 'beat the first tram')
vsing(V, P1 + 2, 'C#5:4 B4:2 A4:4 E4:2 r:4', 'down the steep lane')
vsing(V, P1 + 3, 'B4:4 F#4:4 E4:4 r:4', 'here we go')

def sing_chorus(bar, tag_line):
    vsing(V, bar,      'E5:2 B4:2 G#4:2 B4:2 E5:2 B4:2 r:4', 'Tan-dem down the cob-bles')
    vsing(V, bar + 1,  'F#4:2 B4:2 E5:2 B4:2 F#4:2 B4:2 r:4', 'ring the lit-tle brass bell')
    vsing(V, bar + 2,  'C#5:2 B4:2 G#4:2 B4:2 C#5:2 B4:2 r:4', 'wind through sis-ters hair now')
    vsing(V, bar + 3,  'A4:4 B4:2 C#5:4 r:6', 'fast and free')
    vsing(V, bar + 4,  'E5:2 B4:2 G#4:2 B4:2 E5:2 B4:2 r:4', 'Ped-al side by side through')
    vsing(V, bar + 5,  'F#4:2 B4:2 E5:2 B4:2 F#4:2 B4:2 r:4', 'Za-greb wak-ing up slow')
    vsing(V, bar + 6,  'C#5:2 B4:2 G#4:2 E4:2 G#4:2 B4:2 r:4', 'wob-ble round the cor-ner')
    vsing(V, bar + 7,  'A4:4 B4:2 C#5:4 r:6', 'do not brake')
    vsing(V, bar + 8,  'A4:2 B4:2 C#5:2 B4:2 A4:2 E4:2 r:4', 'Coast past the warm ba-kery')
    vsing(V, bar + 9,  'B4:2 F#4:2 E4:2 F#4:2 B4:2 F#4:2 r:4', 'gold-en morn-ing on us')
    vsing(V, bar + 10, 'C#5:4 B4:2 A4:4 r:6', tag_line)
    vsing(V, bar + 11, 'B4:4 F#4:4 E4:4 r:4', 'ride with me')

sing_chorus(C1, 'gold-en dawn')

# Verse 2 (35-46)
vsing(V, V2,      'G#4:2 B4:2 G#4:2 E4:2 B4:4 r:4', 'First blue tram is still')
vsing(V, V2 + 1,  'G#4:2 B4:2 C#5:2 B4:2 G#4:4 r:4', 'sleep-ing at the stop')
vsing(V, V2 + 2,  'A4:2 B4:2 C#5:2 B4:2 A4:4 r:4', 'Pi-geons lift in clouds')
vsing(V, V2 + 3,  'B4:4 F#4:2 E4:4 r:6', 'off the eaves')
vsing(V, V2 + 4,  'G#4:2 B4:2 E5:2 B4:2 G#4:4 r:4', 'Ni-na steers the front')
vsing(V, V2 + 5,  'C#5:2 B4:2 G#4:2 E4:2 B4:4 r:4', 'Pe-tra shouts a-head')
vsing(V, V2 + 6,  'A4:2 B4:2 C#5:2 A4:2 F#4:4 r:4', 'sharp left by the arch')
vsing(V, V2 + 7,  'B4:4 F#4:2 E4:4 r:6', 'lean in tight')
vsing(V, V2 + 8,  'C#5:2 B4:2 A4:2 E4:2 A4:4 r:4', 'Bask-et holds a scarf')
vsing(V, V2 + 9,  'G#4:2 B4:2 E4:2 G#4:2 B4:4 r:4', 'and two coins for bread')
vsing(V, V2 + 10, 'A4:2 B4:2 C#5:2 A4:2 F#4:4 r:4', 'spokes hum on the hill')
vsing(V, V2 + 11, 'B4:4 F#4:2 E4:4 r:6', 'keep the pace')

# Pre-chorus 2 (48-51)
vsing(V, P2,     'A4:4 C#5:2 B4:4 A4:2 r:4', 'One more turn to')
vsing(V, P2 + 1, 'B4:4 D#5:2 B4:4 G#4:2 r:4', 'hit the flat street')
vsing(V, P2 + 2, 'C#5:4 B4:2 A4:4 E4:2 r:4', 'smell the fresh loaves')
vsing(V, P2 + 3, 'B4:4 F#4:4 E4:4 r:4', 'free-wheel now')

sing_chorus(C2, 'warm sweet bread')

# Bridge (64-73): C#m7, G#m, Aadd9, E, F#m11, G#m, Aadd9, Bsus4, Aadd9, Bsus4
vsing(V, BRG,     'C#5:2 B4:2 G#4:2 B4:2 E4:4 r:4', 'Ba-ker waves his hand')
vsing(V, BRG + 1, 'B4:2 D#5:2 B4:2 G#4:2 B4:4 r:4', 'at the o-pen door')
vsing(V, BRG + 2, 'A4:2 B4:2 C#5:2 B4:2 E4:4 r:4', 'slides a loaf in-side')
vsing(V, BRG + 3, 'G#4:4 B4:4 E5:4 r:4', 'warm and round')
vsing(V, BRG + 4, 'A4:2 C#5:2 B4:2 C#5:2 A4:4 r:4', 'Grand-pas bike still flies')
vsing(V, BRG + 5, 'B4:2 D#5:2 B4:2 G#4:2 B4:4 r:4', 'o-ver an-cient stone')
vsing(V, BRG + 6, 'C#5:2 B4:2 A4:2 B4:2 C#5:4 r:4', 'two hearts on one frame')
vsing(V, BRG + 7, 'B4:4 F#4:4 E4:4 r:4', 'home at dawn')

sing_chorus(CF, 'Up-per Town')

# ---------------- Fingered Bass: bouncing indie-rock line with melodic pushes into guitar gaps ----------------
# Stays >= 4th below lowest guitar note (lowest guitar is E2=40; bass E1..B1=28..35, C#2=37 under C#3=49!)
ROOT  = {'E': 'E1', 'Aadd9': 'A1', 'C#m7': 'C#2', 'Bsus4': 'B1', 'F#m11': 'F#1', 'G#m': 'G#1'}
FIFTH = {'E': 'B1', 'Aadd9': 'E1', 'C#m7': 'G#1', 'Bsus4': 'F#1', 'F#m11': 'C#2', 'G#m': 'D#2'}
THIRD = {'E': 'G#1', 'Aadd9': 'C#2', 'C#m7': 'E1', 'Bsus4': 'E1', 'F#m11': 'A1', 'G#m': 'B1'}

for b in range(1, NB + 1):
    ch0 = H[b][0][1]
    r0, f0, t0 = ROOT[ch0], FIFTH[ch0], THIRD[ch0]
    if gpcore.BARS[b - 1]['meter'] == '3/4':
        # 3/4 breath bar: root, fifth, melodic push
        play(ba, bh, b, f'{r0}:4 {f0}:4 {t0}:4', 103)
    elif b == NB:
        play(ba, bh, b, 'E1:16', 103)
    elif (V1 <= b < BR1) or (V2 <= b < BR3):
        # Verse: drops syncopated pushes into acoustic guitar's slot 8-9 rest!
        nxt = H[b + 1][0][1] if b + 1 <= NB else 'E'
        rn = ROOT[nxt]
        # Safe approach/fifth into next bar
        play(ba, bh, b, f'{r0}:4 r:2 {f0}:2 {t0}:2 {f0}:2 {r0}:2 {f0}:2', 103)
    elif len(H[b]) > 1:
        # Pushed bar: anticipates next chord on 'and of 4' (slot 14) with rhythmic bounce
        ch14 = H[b][1][1]
        r14 = ROOT[ch14]
        play(ba, bh, b, f'{r0}:3 r:1 {f0}:2 {r0}:2 r:2 {t0}:2 {f0}:2 {r14}:2', 111)
    elif BRG <= b < BR4:
        play(ba, bh, b, f'{r0}:4 r:2 {f0}:2 {r0}:4 {t0}:2 {f0}:2', 103)
    else:
        play(ba, bh, b, f'{r0}:3 r:1 {f0}:2 {r0}:2 {t0}:2 {f0}:2 {r0}:2 {f0}:2', 111)

# ---------------- Drums: lively indie-rock groove with 3/4 breath bars and varied fills ----------------
DR = Drums(Q); dh = make_dh(DR)
for b in range(1, NB + 1):
    b0 = BS(b)
    if gpcore.BARS[b - 1]['meter'] == '3/4':
        # 3/4 breath bar
        dh(b0, [K_, CRASH], 111)
        dh(b0 + 2 * S, [HAT], 79)
        dh(b0 + 4 * S, [SN, HAT], 103)
        dh(b0 + 6 * S, [K_, HAT], 95)
        dh(b0 + 8 * S, [SN, T1], 111)
        dh(b0 + 10 * S, [T2, T3], 111)
        continue
    if b == NB:
        dh(b0, [K_, CRASH], 119)
        continue
    in_chorus = (C1 <= b < BR2) or (C2 <= b < BRG) or (CF <= b < OUTRO)
    in_pre = (P1 <= b < C1) or (P2 <= b < C2)
    in_brg = (BRG <= b < BR4)
    cym = RIDE if in_chorus else (OHAT if in_pre else HAT)
    # Kick pattern varies by section & bar mod 4
    m = (b - 1) % 4
    if in_pre:
        kicks = [0, 4, 6, 8, 12, 14] if m < 3 else [0, 4, 8, 10, 12]
    elif in_chorus:
        kicks = [0, 6, 10, 14] if len(H[b]) > 1 else [0, 6, 8, 14]
    elif in_brg:
        kicks = [0, 6, 10] if b < BRG + 4 else [0, 4, 6, 10, 14]
    else:
        kicks = [0, 6, 10] if m % 2 == 0 else [0, 3, 6, 10, 14]
    for sl in kicks:
        dh(b0 + sl * S, K_, 111 if sl in (0, 14) else 95)
    # Snare + ghost notes
    dh(b0 + 4 * S, SN, 111)
    dh(b0 + 12 * S, SN, 111)
    if m in (1, 3) and not in_pre:
        dh(b0 + 7 * S, SN, 63)   # ghost snare
    # Cymbals
    for sl in range(0, 16, 2):
        if sl == 0 and (b in (1, V1, P1, C1, V2, P2, C2, BRG, CF, OUTRO) or (in_chorus and m == 0)):
            dh(b0, CRASH, 119)
        else:
            dh(b0 + sl * S, cym, 95 if sl % 4 == 0 else 71)
    # Fills at phrase ends
    if b in (4, V1 + 7, V1 + 11, P1 + 3, C1 + 7, C1 + 11, V2 + 7, V2 + 11, P2 + 3, C2 + 7, C2 + 11, BRG + 9, CF + 7, CF + 11, OUTRO + 3):
        if b % 3 == 0:
            dh(b0 + 12 * S, [SN], 111); dh(b0 + 13 * S, [T1], 95); dh(b0 + 14 * S, [T2], 103); dh(b0 + 15 * S, [T3], 111)
        elif b % 3 == 1:
            dh(b0 + 12 * S, [SN, T1], 111); dh(b0 + 14 * S, [T2, K_], 111); dh(b0 + 15 * S, [SN], 103)
        else:
            dh(b0 + 11 * S, [T1], 95); dh(b0 + 12 * S, [SN], 111); dh(b0 + 14 * S, [T2], 103); dh(b0 + 15 * S, [T3, K_], 111)

DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Tandem Down the Cobbles', TEMPO,
      [(ac, 25, 0, False, 0), (od, 29, 1, False, 0), (ld, 27, 2, False, 0),
       (ba, 33, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2, 3], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
