"""Song 02 (2026-12-22): 'Blue Ferry to Korcula' - upbeat coastal jangle pop-rock / folk-rock storytelling song in D major (Capo 2),
132 BPM, 98 bars = 94 x 4/4 + 4 x 3/4 breath bars = 2:56.4.
Key: D major (D E F# G A B C#; diatonic chords D, A, Bm7, G, Em7, Asus4, F#m7).
Tuning: Steel Acoustic (prog 25) & Electric Rhythm (prog 29) in Standard with CAPO 2 (offset=2; open C/G/Am7/F/Dm7/Gsus4/Em7 shapes sound
D/A/Bm7/G/Em7/Asus4/F#m7), Standard Lead Guitar (prog 27), Organ (prog 18), 4-string Standard Bass (prog 34), Drums (ch 9), Voice (prog 53, lyrics).
Docs: Real Rhythm Guitar by Lizzio (111/79/47 three-loudness-level strumming, dead-note chucks, top-string chord melody, 2-beat stop before the
final chorus), Sixteenth-Note Permutations (rotated jangle cells & double-tresillo 3+3+3+3+4 chorus hook), Understanding Meter (4/4 groove vs
4 simple-triple 3/4 breath bars), Polymeter (3-against-4 pre-chorus accent cycle), Slow Triplets (half-time bridge, quarter-note triplet swells).
Melodic material is pitched in D major; every line was checked for zero semitone / maj7 rubs against the chord in force.
Story: Old school friends Luka and Maja miss the morning catamaran out of Split and take the slow blue car ferry to Korcula instead; on the windy
top deck with thermos coffee and a battered paperback they realise the long crossing is the best part of the holiday."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, chord as cput, S

TEMPO = 132
SCALE = [2, 4, 6, 7, 9, 11, 1]          # D E F# G A B C# (D major)
STD   = [64, 59, 55, 50, 45, 40]         # E4 B3 G3 D3 A2 E2 (high -> low)
BASS  = [43, 38, 33, 28]                 # G2 D2 A1 E1 (high -> low)
CAPO  = 2
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '02_Blue_Ferry_to_Korcula_pop-rock_D-major_capo2.gp5')

reset(); SEC = {}
def sec(name, n, meter='4/4'):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter=meter)

sec('Intro: Split harbour, 7:10', 4)                        # 1-4
sec('Verse 1: the catamaran is gone', 12)                   # 5-16
sec('Pre-chorus 1: three-against-four engine', 4)           # 17-20
sec('Chorus 1: blue ferry to Korcula', 12)                  # 21-32
sec('Breath 1 (3/4): Brac slides past', 2, '3/4')           # 33-34
sec('Verse 2: page nineteen', 12)                           # 35-46
sec('Pre-chorus 2: coffee going cold', 4)                   # 47-50
sec('Chorus 2: blue ferry to Korcula', 12)                  # 51-62
sec('Breath 2 (3/4): gulls over the wake', 2, '3/4')        # 63-64
sec('Bridge: half-time triplet swell', 8)                   # 65-72
sec('Trade: bass leads, guitar answers', 8)                 # 73-80
sec('Final chorus: the crossing is the best part', 12)      # 81-92
sec('Outro: Korcula on the horizon', 6)                     # 93-98
NB = len(gpcore.BARS); assert NB == 98
INTRO, V1, P1, C1, BR1, V2, P2, C2, BR2, BRG, TRADE, CF, OUTRO = SEC.values()

ac = TrackBuilder(STD, 'Steel Acoustic Guitar (Capo 2)')
el = TrackBuilder(STD, 'Electric Rhythm Guitar (Capo 2)')
ld = TrackBuilder(STD, 'Lead Guitar (Standard)')
og = TrackBuilder(STD, 'Organ')
ba = TrackBuilder(BASS, 'Picked Bass (Standard)')
dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(STD, 'Voice')

bh = Hand(ba, 0, 10, 3)
lh = Hand(ld, 2, 14, 7)
V  = Voice(vo, Hand(vo, 0, 14, 5))

# Capo-2 acoustic open shapes (frets relative to the capo; sounding = STD + 2 + fret). Top string = chord melody.
AC_SH = {
    'D':     ac.shape([0, 1, 0, 2, 3, 'x']),      # C shape:    D3 F#3 A3 D4 F#4  (top F#4)
    'D_E':   ac.shape([3, 3, 0, 2, 3, 'x']),      # Cadd9:      D3 F#3 A3 E4 A4   (top A4)
    'A':     ac.shape([3, 0, 0, 0, 'x', 'x']),    # G shape:    E3 A3 C#4 A4      (top A4)
    'Asus4': ac.shape([3, 1, 0, 0, 'x', 'x']),    # Gsus4:      E3 A3 D4 A4       (top A4)
    'Bm7':   ac.shape([0, 1, 0, 2, 'x', 'x']),    # Am7 shape:  F#3 A3 D4 F#4     (top F#4)
    'Bm7_A': ac.shape([3, 1, 0, 2, 'x', 'x']),    # Am7/G top:  F#3 A3 D4 A4      (top A4)
    'G':     ac.shape([3, 1, 2, 3, 'x', 'x']),    # F shape:    G3 B3 D4 A4? -> G3 B3 D4 A4 is G(add9) avoided; see below
    'Em7':   ac.shape([1, 1, 2, 0, 'x', 'x']),    # Dm7 shape:  E3 B3 D4 G4       (top G4)
    'F#m7':  ac.shape([0, 3, 0, 2, 'x', 'x']),    # Em7 shape:  F#3 A3 E4 F#4     (top F#4)
}
AC_SH['G'] = ac.shape([1, 1, 2, 3, 'x', 'x'])     # F shape:    G3 B3 D4 G4       (top G4)
AC_DEAD = [(s, f, 'dead') for s, f, _ in AC_SH['D']]

# Capo-2 electric: tight 3-string mid voicings (all >= A3 sounding)
EL_SH = {
    'D': el.shape([0, 1, 0, 'x', 'x', 'x']),     # A3 D4 F#4
    'D_E': el.shape([0, 1, 0, 'x', 'x', 'x']),
    'A': el.shape([3, 3, 0, 'x', 'x', 'x']),     # A3 E4 A4
    'Asus4': el.shape([3, 3, 0, 'x', 'x', 'x']),
    'Bm7': el.shape([3, 1, 2, 'x', 'x', 'x']),   # B3 D4 A4
    'Bm7_A': el.shape([3, 1, 2, 'x', 'x', 'x']),
    'G': el.shape([1, 1, 2, 'x', 'x', 'x']),     # B3 D4 G4
    'Em7': el.shape([1, 3, 2, 'x', 'x', 'x']),   # B3 E4 G4
    'F#m7': el.shape([3, 3, 4, 'x', 'x', 'x']),  # C#4 E4 A4
}

def oshape(names):
    """organ voicing from pitch names (high -> low), one note per string from string 1 down"""
    out, s = [], 0
    for nm in names:
        m = N(nm)
        while not (0 <= m - STD[s] <= 12): s += 1
        out.append((s + 1, m - STD[s], 'normal')); s += 1
    return out
OG_SH = {
    'D': oshape(['F#4', 'D4', 'A3']), 'D_E': oshape(['A4', 'D4', 'A3']),
    'A': oshape(['E4', 'C#4', 'A3']), 'Asus4': oshape(['E4', 'D4', 'A3']),
    'Bm7': oshape(['F#4', 'D4', 'B3']), 'Bm7_A': oshape(['A4', 'D4', 'B3']),
    'G': oshape(['G4', 'D4', 'B3']), 'Em7': oshape(['G4', 'D4', 'B3', 'E3']),
    'F#m7': oshape(['E4', 'C#4', 'A3', 'F#3']),
}
BASE = {'D': 'D', 'D_E': 'D', 'A': 'A', 'Asus4': 'Asus4', 'Bm7': 'Bm7', 'Bm7_A': 'Bm7',
        'G': 'G', 'Em7': 'Em7', 'F#m7': 'F#m7'}

# ---------------- Harmony map ----------------
H = {}; CH_SHAPE = {}
PROG_INT = ['D', 'D_E', 'G', 'A']
PROG_V   = ['D', 'A', 'Bm7', 'G', 'D', 'A', 'Em7', 'A', 'Bm7', 'G', 'D', 'A']
PROG_P   = ['Em7', 'F#m7', 'G', 'Asus4']
PROG_C   = ['D', 'A', 'Bm7', 'G', 'D', 'A', 'G', 'A', 'Bm7', 'G', 'D', 'A']
PROG_BR1 = ['G', 'A']
PROG_BR2 = ['Em7', 'Asus4']
PROG_BRG = ['Bm7', 'G', 'D', 'A', 'Em7', 'G', 'D', 'Asus4']
PROG_TR  = ['D', 'D', 'G', 'G', 'Bm7', 'Bm7', 'Em7', 'A']
PROG_OUT = ['D', 'D_E', 'G', 'A', 'Asus4', 'D']
def set_prog(start, prog):
    for i, c in enumerate(prog):
        H[start + i] = [(0, BASE[c])]; CH_SHAPE[start + i] = c
for st, pr in ((INTRO, PROG_INT), (V1, PROG_V), (P1, PROG_P), (C1, PROG_C), (BR1, PROG_BR1), (V2, PROG_V),
               (P2, PROG_P), (C2, PROG_C), (BR2, PROG_BR2), (BRG, PROG_BRG), (TRADE, PROG_TR), (CF, PROG_C), (OUTRO, PROG_OUT)):
    set_prog(st, pr)

# ---------------- Acoustic: 3-loudness-level (111/79/47) jangle + dead chucks + top-string chord melody ----------------
JANGLE_A = [(0, 2, 111, False, None), (2, 1, 47, False, None), (3, 1, 79, False, None),
            (4, 1, 79, True, None),   (6, 2, 111, False, 'alt'), (8, 1, 47, False, None),
            (10, 2, 79, False, None), (12, 1, 79, True, None), (14, 2, 111, False, None)]
JANGLE_B = [(0, 2, 111, False, None), (3, 1, 79, False, None), (4, 1, 79, True, None),       # rotated cell
            (6, 2, 111, False, None), (9, 1, 47, False, 'alt'), (10, 2, 79, False, None),
            (12, 1, 79, True, None),  (14, 1, 47, False, None), (15, 1, 79, False, None)]
TRESILLO = [(0, 2, 111, False, None), (2, 1, 47, False, None),                              # 3+3+3+3+4
            (3, 2, 111, False, 'alt'), (5, 1, 47, False, None),
            (6, 2, 111, False, None), (8, 1, 79, True, None),
            (9, 2, 111, False, 'alt'), (11, 1, 47, False, None),
            (12, 2, 111, False, None), (14, 2, 79, False, None)]
POLY_AC = [
    [(0, 2, 111, False, None), (3, 2, 79, False, None), (6, 2, 111, False, None),
     (9, 2, 79, False, None), (12, 2, 111, False, None), (15, 1, 79, False, None)],
    [(2, 2, 111, False, None), (5, 2, 79, False, None), (8, 2, 111, False, None),
     (11, 2, 79, False, None), (14, 2, 111, False, None)],
    [(1, 2, 111, False, None), (4, 2, 79, False, None), (7, 2, 111, False, None),
     (10, 2, 79, False, None), (13, 2, 111, False, None)],
    [(0, 2, 111, False, None), (3, 2, 79, False, None), (6, 2, 111, False, None)],  # 2-beat stop
]
WALTZ = [(0, 4, 111, False, None), (4, 1, 79, True, None), (6, 2, 79, False, 'alt'),        # 3/4 breath bar
         (8, 1, 47, False, None), (10, 2, 79, False, None)]
STOP2 = [(0, 2, 111, False, None), (3, 2, 111, False, 'alt'), (6, 2, 111, False, None)]  # 2-beat stop before final chorus
ALT_TOP = {'D': 'D_E', 'Bm7': 'Bm7_A'}

def strum_ac(bar, pat, label=True):
    c = CH_SHAPE[bar]
    for idx, (sl, ln, vel, dead, alt) in enumerate(pat):
        sh = ALT_TOP.get(c, c) if (alt == 'alt' and c in ALT_TOP) else c
        notes = AC_DEAD if dead else AC_SH[sh]
        cput(ac, bar, sl, ln, notes, vel, text=(BASE[c] if label and idx == 0 else None), ring=(not dead and ln >= 2))

for b in range(INTRO, INTRO + 4): strum_ac(b, JANGLE_A if b % 2 else JANGLE_B)
for Vb in (V1, V2):
    for i in range(12): strum_ac(Vb + i, JANGLE_A if i % 2 == 0 else JANGLE_B)
for P in (P1, P2):
    for i in range(4): strum_ac(P + i, POLY_AC[i])
for C in (C1, C2, CF):
    for i in range(12): strum_ac(C + i, TRESILLO)
for B in (BR1, BR2):
    for i in range(2): strum_ac(B + i, WALTZ)
for i in range(8):
    b = BRG + i; c = CH_SHAPE[b]
    cput(ac, b, 0, 6, AC_SH[c], 79, text=BASE[c], ring=True)
    if i < 7: cput(ac, b, 8, 6, AC_SH[ALT_TOP.get(c, c)], 79, ring=True)
for i in range(3): strum_ac(TRADE + 1 + 2 * i, TRESILLO)
strum_ac(TRADE + 7, STOP2)
for i in range(4): strum_ac(OUTRO + i, JANGLE_A if i % 2 == 0 else JANGLE_B)
cput(ac, OUTRO + 4, 0, 8, AC_SH['Asus4'], 95, text='Asus4', ring=True)
cput(ac, OUTRO + 4, 8, 4, AC_SH['Asus4'], 79, ring=True)
cput(ac, OUTRO + 5, 0, 12, AC_SH['D'], 95, text='D', ring=True)

# ---------------- Electric rhythm (capo 2): punch in V2/pre/choruses ----------------
def el_hit(bar, sl, ln, vel=103, ring=False):
    cput(el, bar, sl, ln, EL_SH[CH_SHAPE[bar]], vel, ring=ring)
for i in range(12):
    b = V2 + i; el_hit(b, 2, 1, 95); el_hit(b, 7, 1, 87); el_hit(b, 10, 1, 95); el_hit(b, 14, 1, 87)
for P in (P1, P2):
    for i in range(4):
        for sl, ln, vel, _, _ in POLY_AC[i]: el_hit(P + i, sl, ln, min(119, vel + 8))
for C in (C1, C2, CF):
    for i in range(12):
        for sl in (0, 3, 6, 9, 12): el_hit(C + i, sl, 2, 111)
for i in range(8):
    b = BRG + i; c = CH_SHAPE[b]; b0 = BS(b)
    if i % 2 == 0:
        for k in range(3): el.put(b0 + k * 280, 280, EL_SH[c], 87 + k * 8, grid='trip', ring=True)
        el_hit(b, 8, 6, 95, ring=True)
    else:
        el_hit(b, 0, 6, 95, ring=True)
        if i < 7:
            for k in range(3): el.put(b0 + 8 * S + k * 280, 280, EL_SH[c], 87 + k * 8, grid='trip', ring=True)
for i in range(3):
    for sl in (0, 3, 6, 9, 12): el_hit(TRADE + 1 + 2 * i, sl, 2, 111)
for sl in (0, 3, 6): el_hit(TRADE + 7, sl, 2, 119)
for i in range(4):
    b = OUTRO + i; el_hit(b, 0, 2, 103); el_hit(b, 6, 2, 95); el_hit(b, 12, 2, 103)

# ---------------- Organ: warm pads, breath-bar swells, bridge quarter-note-triplet swells ----------------
for i in range(4):
    b = V1 + 8 + i; cput(og, b, 0, 12, OG_SH[CH_SHAPE[b]], 71, ring=True)
for C in (C1, C2, CF):
    for i in range(12):
        b = C + i; c = CH_SHAPE[b]
        cput(og, b, 0, 8, OG_SH[c], 79, ring=True); cput(og, b, 8, 6, OG_SH[c], 75, ring=True)
for B in (BR1, BR2):
    for i in range(2):
        b = B + i; cput(og, b, 0, 12, OG_SH[CH_SHAPE[b]], 71 + 8 * i, ring=True)
for i in range(8):
    b = BRG + i; c = CH_SHAPE[b]; b0 = BS(b)
    for k in range(3): og.put(b0 + k * 280, 280, OG_SH[c], 75 + k * 8, grid='trip', ring=True)
    if i < 7: og.put(b0 + 8 * S, 6 * S, OG_SH[c], 83, grid='straight', ring=True)
for i in range(6):
    b = OUTRO + i; cput(og, b, 0, 12, OG_SH[CH_SHAPE[b]], 75 - i * 2, ring=True)

# ---------------- Lead guitar: sparkling call & response, bridge triplet solo, trade answers ----------------
def lp(bar, s, vel=103, **kw):
    play(ld, lh, bar, s, vel, **kw)
def harbour_motif(bar, vel=103):
    lp(bar,     'D4:2 E4:2 F#4:2 A4:2 F#4:4 r:4', vel)
    lp(bar + 1, 'A4:2 F#4:2 E4:2 D4:2 F#4:4 r:4', vel)
    lp(bar + 2, 'G4:2 A4:2 B4:2 D5:2 B4:4 r:4', vel)
    lp(bar + 3, 'C#5:2 B4:2 A4:2 E4:2 A4:4 r:4', vel)
harbour_motif(INTRO, 103)
harbour_motif(OUTRO, 99)
for C in (C1, C2, CF):
    lp(C + 3,  'r:8 G4:2 A4:2 B4:4', 103)
    lp(C + 7,  'r:8 A4:2 B4:2 C#5:4', 103)
    lp(C + 11, 'r:8 C#5:2 B4:2 A4:4', 103)
lp(BR1,     'B4:4 A4:4 G4:4', 95, ring=True)             # D-native
lp(BR1 + 1, 'A4:4 E4:4 C#5:4', 99, ring=True)           # D-native
lp(BR2,     'G4:4 B4:4 D5:4', 95, ring=True)             # D-native
lp(BR2 + 1, 'E5:4 D5:4 A4:4', 99, ring=True)             # D-native
lp(BRG,     'B4:q3 A4:q3 F#4:q3 D4:8', 103, ring=True)
lp(BRG + 1, 'G4:q3 A4:q3 B4:q3 D5:8', 103, ring=True)
lp(BRG + 2, 'D5:q3 B4:q3 A4:q3 F#4:8', 103, ring=True)
lp(BRG + 3, 'E4:q3 A4:q3 B4:q3 C#5:8', 103, ring=True)
lp(BRG + 4, 'B4:q3 A4:q3 G4:q3 E4:8', 103, ring=True)
lp(BRG + 5, 'G4:q3 A4:q3 B4:q3 D5:8', 103, ring=True)
lp(BRG + 6, 'D5:q3 B4:q3 A4:q3 F#4:8', 103, ring=True)
lp(BRG + 7, 'A4:q3 B4:q3 A4:q3 r:8', 103)
lp(TRADE + 1, 'r:6 D4:2 F#4:2 A4:2 F#4:4', 111)
lp(TRADE + 3, 'r:6 G4:2 A4:2 B4:2 G4:4', 111)
lp(TRADE + 5, 'r:6 B4:2 A4:2 F#4:2 D4:4', 111)
lp(TRADE + 7, 'E4:2 A4:2 B4:2 C#5:2 r:8', 115)           # D-native (then 2-beat stop)

# ---------------- Voice & original lyrics ----------------
VM = [
    'F#4:2 A4:2 F#4:2 E4:2 D4:4 r:4', 'E4:2 A4:2 B4:2 A4:2 E4:4 r:4', 'F#4:2 A4:2 B4:2 A4:2 F#4:4 r:4',
    'G4:4 B4:2 A4:4 r:6', 'F#4:2 A4:2 F#4:2 E4:2 D4:4 r:4', 'E4:2 A4:2 C#5:2 B4:2 A4:4 r:4',
    'G4:2 A4:2 B4:2 A4:2 G4:4 r:4', 'A4:4 B4:2 C#5:4 r:6', 'B4:2 A4:2 F#4:2 E4:2 D4:4 r:4',
    'G4:2 A4:2 B4:2 A4:2 G4:4 r:4', 'F#4:2 E4:2 D4:2 E4:2 F#4:4 r:4', 'E4:4 A4:4 r:8',
]
VV1 = ['Split at sev-en ten', 'cat-a-ma-ran gone', 'Lu-ka drops his bag', 'Ma-ja laughs',
       'Blue old fer-ry waits', 'smo-king at the quay', 'cars in rust-y rows', 'climb a-board',
       'Top deck, wind and salt', 'ther-mos cof-fee black', 'pa-per-back with sand', 'old friends']
VV2 = ['Brac goes slid-ing past', 'Hvar is hum-ming blue', 'Lu-ka reads a-loud', 'page nine-teen',
       'Ma-ja steals the cup', 'gulls a-bove the wake', 'school-yard sto-ries back', 'like the tide',
       'Four hours on the waves', 'no-where we must be', 'slow-est boat a-live', 'so free']
for i in range(12):
    vsing(V, V1 + i, VM[i], VV1[i])
    vsing(V, V2 + i, VM[i], VV2[i])
PM = ['G4:3 E4:3 G4:3 A4:3 B4:4', 'A4:3 F#4:3 A4:3 B4:3 C#5:4', 'B4:3 G4:3 B4:3 A4:3 G4:4', 'A4:3 B4:3 A4:2 r:8']
for P, words in ((P1, ['Hours be-fore the port', 'en-gine keeps the time', 'let the is-lands wait', 'slow it down']),
                 (P2, ['Wind un-does her hair', 'cof-fee go-ing cold', 'who would want to land', 'not just yet'])):
    for i in range(4): vsing(V, P + i, PM[i], words[i])
def sing_chorus(bar, tag1, tag2):
    vsing(V, bar,      'F#4:3 A4:3 F#4:3 E4:3 D4:2 E4:2',  'Blue boat to Kor-cu-la')
    vsing(V, bar + 1,  'E4:3 A4:3 B4:3 A4:3 E4:2 A4:2',  'slow-er than a sum-mer')
    vsing(V, bar + 2,  'F#4:3 A4:3 B4:3 A4:3 F#4:2 E4:2',  'turns the sea in-to time')
    vsing(V, bar + 3,  'G4:4 B4:4 r:8',                 tag1)
    vsing(V, bar + 4,  'F#4:3 A4:3 F#4:3 E4:3 D4:2 E4:2',  'We missed the ear-ly boat')
    vsing(V, bar + 5,  'E4:3 A4:3 C#5:3 B4:3 A4:2 E4:2',  'caught the old one in-stead')
    vsing(V, bar + 6,  'B4:3 A4:3 G4:3 A4:3 B4:2 A4:2', 'Lu-ka grins and Ma-ja')
    vsing(V, bar + 7,  'A4:4 E4:4 r:8',                  tag2)
    vsing(V, bar + 8,  'B4:3 A4:3 F#4:3 E4:3 D4:2 F#4:2',  'reads the waves like a page')
    vsing(V, bar + 9,  'G4:3 A4:3 B4:3 A4:3 G4:2 A4:2', 'the cross-ing is the best')
    vsing(V, bar + 10, 'F#4:3 E4:3 D4:3 E4:3 F#4:2 A4:2',  'blue boat to Kor-cu-la')
    vsing(V, bar + 11, 'E4:4 A4:4 r:8',                  'go slow')
sing_chorus(C1, 'wind high', 'hold on')
sing_chorus(C2, 'gulls cry', 'stay close')
sing_chorus(CF, 'sun low', 'sail on')
vsing(V, OUTRO + 4, 'A4:4 B4:4 A4:4 r:4', 'Kor-cu-la')   # D-native
vsing(V, OUTRO + 5, 'F#4:8 D4:4 r:4',     'go slow')     # D-native

# ---------------- Bass: bouncy two-beat, fills in guitar rests, 4/4 trade ----------------
ROOT  = {'D': 'D2', 'A': 'A2', 'Asus4': 'A2', 'Bm7': 'B2', 'G': 'G2', 'Em7': 'E2', 'F#m7': 'F#2'}
FIFTH = {'D': 'A2', 'A': 'E2', 'Asus4': 'E2', 'Bm7': 'F#2', 'G': 'D2', 'Em7': 'B2', 'F#m7': 'C#2'}
WALK  = {'D': 'E2', 'A': 'B2', 'Asus4': 'B2', 'Bm7': 'A2', 'G': 'A2', 'Em7': 'D2', 'F#m7': 'E2'}
def bplay(bar, s, vel=103):
    play(ba, bh, bar, s, vel)

CAPOS = [(ac, CAPO), (el, CAPO), (ld, 0), (og, 0), (vo, 0)]
def sounding_midis(t0, t1):
    out = []
    for tb, cp in CAPOS:
        for e in tb.ev:
            if e['start'] < t1 and e['start'] + e['length'] > t0:
                out += [tb.tuning[s - 1] + f + cp for s, f, typ in e['notes'] if typ != 'dead']
    return out

def approach(t0, ln, nxt, cur):
    """a scale tone a half/whole step from the next root that does not rub anything sounding and stays a 4th+ under the guitars;
    falls back to a chord tone of the chord in force"""
    nr = N(nxt); snd = sounding_midis(t0, t0 + ln)
    for m in (nr - 2, nr - 1, nr + 1, nr + 2):
        if m % 12 not in SCALE or m < 28: continue
        if any((m - x) % 12 in (1, 11) for x in snd): continue
        if snd and min(snd) - m < 5: continue
        return m
    return N(FIFTH[cur]) if abs(N(FIFTH[cur]) - nr) <= 7 else N(ROOT[cur])

def next_root(bar):
    return ROOT[BASE[CH_SHAPE[bar + 1]]] if bar < NB else ROOT['D']

def gen(bar, cells, vel=103):
    """cells: (slot, len, kind) with kind r=root f=fifth a=approach into next bar's root"""
    c = BASE[CH_SHAPE[bar]]; b0 = BS(bar)
    for sl, ln, k in cells:
        if k == 'a': m = approach(b0 + sl * S, ln * S, next_root(bar), c)
        else: m = N(ROOT[c] if k == 'r' else FIFTH[c])
        ba.put(b0 + sl * S, ln * S, [bh(m)], vel, grid='straight')

PAT_A  = [(0, 4, 'r'), (6, 2, 'f'), (8, 4, 'r'), (12, 2, 'f'), (14, 2, 'a')]                 # two-beat bounce, pocket gap on beat 2
PAT_B  = [(0, 3, 'r'), (3, 3, 'f'), (6, 2, 'r'), (10, 2, 'f'), (12, 2, 'r'), (14, 2, 'a')]    # push into beat-3 gap
PAT_C  = [(0, 4, 'r'), (4, 2, 'f'), (6, 2, 'r'), (10, 2, 'f'), (12, 2, 'r'), (14, 2, 'a')]
CH_A   = [(0, 3, 'r'), (3, 3, 'r'), (6, 3, 'f'), (9, 3, 'r'), (12, 2, 'r'), (14, 2, 'a')]     # double-tresillo lock
CH_B   = [(0, 3, 'r'), (3, 3, 'f'), (6, 3, 'r'), (9, 3, 'f'), (12, 2, 'r'), (14, 2, 'a')]
POLY   = [[(0, 3, 'r'), (3, 3, 'f'), (6, 3, 'r'), (9, 3, 'f'), (12, 3, 'r'), (15, 1, 'a')],
          [(2, 3, 'r'), (5, 3, 'f'), (8, 3, 'r'), (11, 3, 'f'), (14, 2, 'a')],
          [(1, 3, 'r'), (4, 3, 'f'), (7, 3, 'r'), (10, 3, 'f'), (13, 3, 'a')],
          [(0, 3, 'r'), (3, 3, 'f'), (6, 2, 'r')]]                                         # 2-beat stop
WALTZ_B = [(0, 6, 'r'), (6, 2, 'f'), (8, 2, 'r'), (10, 2, 'a')]                             # 3/4 breath bars
BRG_B  = [(0, 6, 'r'), (6, 2, 'f'), (8, 6, 'r'), (14, 2, 'a')]

for i in range(4): gen(INTRO + i, PAT_A if i % 2 == 0 else PAT_C)
for Vb in (V1, V2):
    for i in range(12): gen(Vb + i, PAT_C if i % 4 == 3 else (PAT_A if i % 2 == 0 else PAT_B))
for P in (P1, P2):
    for i in range(4): gen(P + i, POLY[i], 111)
for C in (C1, C2, CF):
    for i in range(12): gen(C + i, CH_B if i % 4 == 3 else CH_A, 111)
for B in (BR1, BR2):
    for i in range(2): gen(B + i, WALTZ_B, 103 - 4 * i)
for i in range(8): gen(BRG + i, [(0, 8, 'r'), (8, 4, 'f')] if i == 7 else BRG_B, 95)
# Trade: bass LEADS the odd bars alone (on-beats root/5th, off-beat steps resolve by a half/whole step)
bplay(TRADE,     'D2:3 B2:1 A2:2 B1:2 A1:3 C#2:1 D2:2 E2:2', 119)
bplay(TRADE + 2, 'G2:3 E3:1 D3:2 E2:2 D2:3 F#2:1 G2:2 A2:2', 119)
bplay(TRADE + 4, 'B2:3 G2:1 F#2:2 E2:2 F#2:3 G2:1 F#2:2 A2:2', 119)
bplay(TRADE + 6, 'E2:3 A2:1 B2:2 F#2:2 E2:3 F#2:1 E2:2 B2:2', 119)
for i in (1, 3, 5): gen(TRADE + i, CH_A, 103)
bplay(TRADE + 7, 'A2:3 A2:3 E2:2 r:8', 111)    # 2-beat stop before the final chorus
for i in range(4): gen(OUTRO + i, PAT_A if i % 2 == 0 else PAT_C, 103 - 2 * i)
bplay(OUTRO + 4, 'A2:8 E2:4 r:4', 87)
bplay(OUTRO + 5, 'D2:12 r:4', 87)

# ---------------- Drums ----------------
DR = Drums(Q); dh = make_dh(DR)
def bar_surf(b, cym=HAT, crash=False, fill=None, var=0):
    b0 = BS(b)
    if crash: dh(b0, [CRASH], 111)
    for i in range(8): dh(b0 + i * 2 * S, [cym], 95 if i % 2 == 0 else 79)
    kicks = (0, 6, 8, 14) if var == 0 else ((0, 3, 8, 10) if var == 1 else (0, 6, 10, 14))
    for sl in kicks: dh(b0 + sl * S, [K_], 111)
    dh(b0 + 4 * S, [SN], 119); dh(b0 + 12 * S, [SN], 119)
    if var == 1: dh(b0 + 7 * S, [SN], 63)
    if fill:
        for k, pc in enumerate(fill): dh(b0 + (12 + k) * S, [pc], 111)
def bar_tresillo(b, cym=OHAT, crash=False, fill=None):
    b0 = BS(b)
    if crash: dh(b0, [CRASH], 119)
    for i in range(8): dh(b0 + i * 2 * S, [cym], 95 if i % 2 == 0 else 79)
    for sl in (0, 3, 6, 9, 12): dh(b0 + sl * S, [K_], 111)
    dh(b0 + 4 * S, [SN], 119); dh(b0 + 12 * S, [SN], 119)
    if fill:
        for k, pc in enumerate(fill): dh(b0 + (12 + k) * S, [pc], 111)
def bar_waltz(b, var):
    b0 = BS(b)
    dh(b0, [K_, CRASH if var == 0 else RIDE], 103)
    for k in (2, 4, 6, 8, 10): dh(b0 + k * S, [RIDE], 79 if k % 4 else 87)
    dh(b0 + 4 * S, [SS], 87); dh(b0 + 8 * S, [SS] if var < 2 else [SN], 95)
    if var == 3: dh(b0 + 10 * S, [T1], 95); dh(b0 + 11 * S, [T3], 103)
    elif var == 1: dh(b0 + 10 * S, [T2], 87)
F1 = [SN, T1, T2, T3]; F2 = [SN, SN, T1, T3]; F3 = [T1, T2, SN, K_]; F4 = [T1, T1, T2, T3]
for i in range(4): bar_surf(INTRO + i, cym=HAT, crash=(i == 0), var=i % 2, fill=(F1 if i == 3 else None))
for Vb, base_cym in ((V1, HAT), (V2, RIDE)):
    for i in range(12):
        bar_surf(Vb + i, cym=base_cym if i < 8 else OHAT, crash=(i in (0, 8)), var=i % 3,
                 fill=(F2 if i == 3 else (F3 if i == 7 else (F1 if i == 11 else None))))
PC_KICKS = ([0, 3, 6, 9, 12, 15], [2, 5, 8, 11, 14], [1, 4, 7, 10, 13], [0, 3, 6])
for P in (P1, P2):
    for i in range(4):
        b0 = BS(P + i)
        if i == 0: dh(b0, [CRASH], 111)
        for sl in PC_KICKS[i]: dh(b0 + sl * S, [K_, RIDE], 111)
        dh(b0 + 4 * S, [SN], 119)
        if i < 3: dh(b0 + 12 * S, [SN], 119)
        else:
            dh(b0 + 6 * S, [CRASH, SN], 119)
            dh(b0 + 14 * S, [SN, T1], 103); dh(b0 + 15 * S, [T2, T3], 111)
for C in (C1, C2, CF):
    for i in range(12):
        bar_tresillo(C + i, cym=OHAT if i < 6 else RIDE, crash=(i in (0, 4, 8)),
                     fill=(F1 if i == 3 else (F4 if i == 7 else (F2 if i == 11 else None))))
bar_waltz(BR1, 0); bar_waltz(BR1 + 1, 1); bar_waltz(BR2, 2); bar_waltz(BR2 + 1, 3)
for i in range(8):
    b0 = BS(BRG + i)
    if i in (0, 4): dh(b0, [CRASH], 103)
    for k in range(4): dh(b0 + k * Q, [RIDE], 87)
    dh(b0, [K_], 103); dh(b0 + 6 * S, [K_], 95); dh(b0 + 8 * S, [SN], 111)
    if i == 3:
        for k, pc in enumerate(F3): dh(b0 + (12 + k) * S, [pc], 95)
    elif i == 7:
        dh(b0 + 12 * S, [SN], 103); dh(b0 + 14 * S, [T1, T2], 103); dh(b0 + 15 * S, [T3], 111)
for i in range(7):
    b = TRADE + i; b0 = BS(b)
    if i % 2 == 0:
        for sl in (0, 6, 8, 14): dh(b0 + sl * S, [K_, HAT], 103)
        for sl in (4, 12): dh(b0 + sl * S, [SS if i < 4 else SN], 111)
        for sl in (2, 10): dh(b0 + sl * S, [T2 if i % 4 == 0 else T1], 87)
    else:
        bar_tresillo(b, cym=OHAT, crash=(i == 1))
b0 = BS(TRADE + 7)   # 2-beat stop: hits on 1, 1a, 2&, then silence on beats 3-4
for sl in (0, 3, 6): dh(b0 + sl * S, [K_, CRASH] if sl != 3 else [K_, SN], 119)
for i in range(4):
    bar_surf(OUTRO + i, cym=RIDE if i < 2 else HAT, crash=(i in (0, 2)), var=i % 3, fill=(F4 if i == 3 else None))
b0 = BS(OUTRO + 4)
dh(b0, [K_, RIDE], 95); dh(b0 + 4 * S, [SS, RIDE], 87); dh(b0 + 8 * S, [K_, RIDE], 87)
dh(BS(OUTRO + 5), [K_, CRASH], 103)
DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Blue Ferry to Korcula', TEMPO,
      [(ac, 25, 0, False, CAPO), (el, 29, 1, False, CAPO), (ld, 27, 2, False, 0),
       (og, 18, 3, False, 0), (ba, 34, 4, False, 0), (dr, 0, 9, True, 0), (vo, 53, 5, False, 0)],
      H, SCALE, lyrics=(7, V.text()),
      extra_cfg=dict(bass_track=5, rhythm_tracks=[1, 2, 3, 4], drum_track=6, vocal=True))
print('BUILT OK:', SEC, 'syllables=', V.count)
