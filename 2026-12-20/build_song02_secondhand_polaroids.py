"""Song 02 (2026-12-20): 'Secondhand Polaroids' - upbeat surf-inflected indie pop-rock storytelling song in F major (Capo 5),
134 BPM, 100 bars (4/4 throughout) = 2:59.1.
Key: F major (F G A Bb C D E; diatonic chords F, C, Dm7, Bb, Gm7, Csus4, Am7).
Tuning: Steel Acoustic (prog 25) & Electric Rhythm (prog 29) in Standard with CAPO 5 (offset=5; C/G/Am7/F/Dm7/Gsus4/Em7 shapes sound F/C/Dm7/Bb/Gm7/Csus4/Am7),
Standard Lead Guitar (prog 27, surf clean), Organ (prog 18), 4-string Standard Bass (prog 34), Voice (prog 53, lyrics), Drums (ch 9).
Docs: Real Rhythm Guitar by Lizzio (111/79/47 three-loudness-level strumming, dead-note chucks, top-string chord melody, rests & stops),
Sixteenth-Note Permutations (jangle cells & bright double-tresillo 3+3+3+3+4 chorus hook), Polymeter (3-against-4 pre-chorus accent figure),
Slow Triplets (quarter-note triplet swells in half-time bridge), Understanding Meter (simple quadruple 4/4).
Story: Cleaning out a flea-market camera box in Valencia, Marta finds an undeveloped pack of instant film from 1994 showing a stranger's
coastal summer road trip, and spends a sunny Sunday retracing the landmarks to leave copies at the old harbour post office."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, chord as cput, S

TEMPO = 134
SCALE = [5, 7, 9, 10, 0, 2, 4]           # F G A Bb C D E (F major)
STD   = [64, 59, 55, 50, 45, 40]         # E4 B3 G3 D3 A2 E2 (high -> low)
BASS  = [43, 38, 33, 28]                 # G2 D2 A1 E1 (high -> low)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '02_Secondhand_Polaroids_pop-rock_F-major_capo5.gp5')

reset(); SEC = {}
def sec(name, n):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter='4/4')

sec('Intro: flea-market camera box', 4)                   # 1-4
sec('Verse 1: Valencia Sunday market', 12)                # 5-16
sec('Pre-chorus 1: three-against-four shutter', 4)        # 17-20
sec('Chorus 1: secondhand Polaroids', 12)                 # 21-32
sec('Verse 2: retracing the 94 coast', 12)                # 33-44
sec('Pre-chorus 2: sunlight on the print', 4)             # 45-48
sec('Chorus 2: ninety-four summer road', 12)              # 49-60
sec('Bridge: half-time triplet swells', 8)                # 61-68
sec('Trade: bass leads, guitar answers', 8)               # 69-76
sec('Final chorus: leave them by the harbour', 12)        # 77-88
sec('Outro: harbour post office', 12)                     # 89-100
NB = len(gpcore.BARS); assert NB == 100
INTRO, V1, P1, C1, V2, P2, C2, BRG, TRADE, CF, OUTRO = SEC.values()

ac = TrackBuilder(STD, 'Steel Acoustic Guitar (Capo 5)')
el = TrackBuilder(STD, 'Electric Rhythm Guitar (Capo 5)')
ld = TrackBuilder(STD, 'Lead Guitar (Standard)')
og = TrackBuilder(STD, 'Organ')
ba = TrackBuilder(BASS, 'Picked Bass (Standard)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

bh = Hand(ba, 0, 10, 3)
lh = Hand(ld, 2, 13, 6)
oh = Hand(og, 0, 14, 5)
V  = Voice(vo, Hand(vo, 0, 14, 5))

# Capo-5 Acoustic shapes (frets relative to capo 5; sounding pitch = STD + fret + 5)
# Top string carries singable chord melody: A4 (F/Dm7/Am7), C5 (F_C/C/Csus4), Bb4 (Bb/Gm7)
AC_SH = {
    'F':     ac.shape([0, 1, 0, 2, 3, 'x']),      # F3 A3 C4 F4 A4 (top A4)
    'F_C':   ac.shape([3, 1, 0, 2, 3, 'x']),      # F3 A3 C4 F4 C5 (top C5)
    'C':     ac.shape([3, 0, 0, 0, 2, 3]),        # C3 E3 G3 C4 E4 C5 (top C5)
    'Csus4': ac.shape([3, 1, 0, 0, 3, 3]),        # C3 F3 G3 C4 F4 C5 (top C5)
    'Dm7':   ac.shape([0, 1, 0, 2, 0, 'x']),      # D3 A3 C4 F4 A4 (top A4)
    'Dm7_C': ac.shape([3, 1, 0, 2, 0, 'x']),      # D3 A3 C4 F4 C5 (top C5)
    'Bb':    ac.shape([1, 1, 2, 3, 3, 'x']),      # F3 Bb3 D4 F4 Bb4 (top Bb4)
    'Gm7':   ac.shape([1, 1, 2, 0, 'x', 'x']),    # G3 D4 F4 Bb4 (top Bb4)
    'Am7':   ac.shape([0, 3, 0, 2, 2, 0]),        # A2 E3 A3 C4 G4 A4 (top A4)
}
AC_DEAD = [(s, f, 'dead') for s, f, _ in AC_SH['F']]

# Capo-5 Electric Rhythm shapes (tight mid-register voicings >= A2 so bass is always >= 12 semitones below)
EL_SH = {
    'F':     el.shape(['x', 'x', 0, 2, 3, 'x']),  # F3 A3 C4
    'F_C':   el.shape(['x', 'x', 0, 2, 3, 'x']),
    'C':     el.shape(['x', 'x', 0, 0, 2, 3]),    # C3 E3 G3 C4
    'Csus4': el.shape(['x', 'x', 0, 0, 3, 3]),    # C3 F3 G3 C4
    'Dm7':   el.shape(['x', 'x', 0, 2, 0, 'x']),  # D3 A3 C4
    'Dm7_C': el.shape(['x', 'x', 0, 2, 0, 'x']),
    'Bb':    el.shape(['x', 'x', 2, 3, 3, 'x']),  # F3 Bb3 D4
    'Gm7':   el.shape(['x', 'x', 2, 0, 'x', 'x']),# G3 D4
    'Am7':   el.shape(['x', 'x', 0, 2, 2, 0]),    # A2 E3 A3 C4
}

# Organ upper-register voicings (Standard, no capo; sounding >= F4 so zero mud with guitars)
OG_SH = {
    'F':     og.shape([5, 6, 5, 'x', 'x', 'x']),  # C4 F4 A4
    'F_C':   og.shape([8, 6, 5, 'x', 'x', 'x']),  # C4 F4 C5
    'C':     og.shape([3, 5, 5, 'x', 'x', 'x']),  # C4 E4 G4
    'Csus4': og.shape([3, 6, 5, 'x', 'x', 'x']),  # C4 F4 G4
    'Dm7':   og.shape([5, 6, 7, 'x', 'x', 'x']),  # D4 F4 A4
    'Dm7_C': og.shape([8, 6, 7, 'x', 'x', 'x']),  # D4 F4 C5
    'Bb':    og.shape([6, 6, 7, 'x', 'x', 'x']),  # D4 F4 Bb4
    'Gm7':   og.shape([6, 6, 7, 5, 'x', 'x']),    # G3 D4 F4 Bb4
    'Am7':   og.shape([3, 5, 5, 7, 'x', 'x']),    # A3 C4 E4 G4
}

BASE = {'F': 'F', 'F_C': 'F', 'C': 'C', 'Csus4': 'Csus4', 'Dm7': 'Dm7', 'Dm7_C': 'Dm7',
        'Bb': 'Bb', 'Gm7': 'Gm7', 'Am7': 'Am7'}

# ---------------- Harmony Map (100 bars) ----------------
H = {}
PROG_INT = ['F', 'F_C', 'Bb', 'C']
PROG_V   = ['F', 'C', 'Dm7', 'Bb', 'F', 'C', 'Gm7', 'C', 'Dm7', 'Bb', 'F', 'C']
PROG_P   = ['Gm7', 'Am7', 'Bb', 'Csus4']
PROG_C   = ['F', 'C', 'Dm7', 'Bb', 'F', 'C', 'Bb', 'C', 'Dm7', 'Bb', 'F', 'C']
PROG_BRG = ['Dm7', 'Bb', 'F', 'C', 'Gm7', 'Bb', 'F', 'Csus4']
PROG_TR  = ['F', 'F', 'Bb', 'Bb', 'Dm7', 'Dm7', 'Gm7', 'C']
PROG_OUT = ['F', 'F_C', 'Bb', 'C', 'F', 'F_C', 'Bb', 'C', 'Dm7', 'Bb', 'Csus4', 'F']

def set_prog(start, prog):
    for i, c in enumerate(prog):
        H[start + i] = [(0, BASE[c])]
        CH_SHAPE[start + i] = c

CH_SHAPE = {}
set_prog(INTRO, PROG_INT)
set_prog(V1, PROG_V)
set_prog(P1, PROG_P)
set_prog(C1, PROG_C)
set_prog(V2, PROG_V)
set_prog(P2, PROG_P)
set_prog(C2, PROG_C)
set_prog(BRG, PROG_BRG)
set_prog(TRADE, PROG_TR)
set_prog(CF, PROG_C)
set_prog(OUTRO, PROG_OUT)

# ---------------- Acoustic Guitar: 3-loudness-level (111/79/47) jangle + dead chucks + top-string chord melody ----------------
# Strumming patterns: (slot, len_slots, vel, is_dead, alt_shape)
JANGLE_A = [(0, 2, 111, False, None), (2, 1, 47, False, None), (3, 1, 79, False, None),
            (4, 1, 79, True, None),   (6, 2, 111, False, 'alt'), (8, 1, 47, False, None),
            (10, 2, 79, False, None), (12, 1, 79, True, None), (14, 2, 111, False, None)]
JANGLE_B = [(0, 2, 111, False, None), (3, 1, 79, False, None), (4, 1, 79, True, None),
            (6, 2, 111, False, None), (9, 1, 47, False, 'alt'), (10, 2, 79, False, None),
            (12, 1, 79, True, None),  (14, 1, 47, False, None), (15, 1, 79, False, None)]
# Double-tresillo chorus hook: 3+3+3+3+4 = slots 0, 3, 6, 9, 12 (with ghost 47 & chuck)
TRESILLO = [(0, 2, 111, False, None), (2, 1, 47, False, None),
            (3, 2, 111, False, 'alt'), (5, 1, 47, False, None),
            (6, 2, 111, False, None), (8, 1, 79, True, None),
            (9, 2, 111, False, 'alt'), (11, 1, 47, False, None),
            (12, 2, 111, False, None), (14, 2, 79, False, None)]
# 3-against-4 polymeter accent figure across 4-bar pre-chorus
POLY_AC = [
    [(0, 2, 111, False, None), (3, 2, 79, False, None), (6, 2, 111, False, None),
     (9, 2, 79, False, None), (12, 2, 111, False, None), (15, 1, 79, False, None)],
    [(2, 2, 111, False, None), (5, 2, 79, False, None), (8, 2, 111, False, None),
     (11, 2, 79, False, None), (14, 2, 111, False, None)],
    [(1, 2, 111, False, None), (4, 2, 79, False, None), (7, 2, 111, False, None),
     (10, 2, 79, False, None), (13, 2, 111, False, None)],
    [(0, 2, 111, False, None), (3, 2, 79, False, None), (6, 2, 111, False, None)],  # crisp 2-beat stop on beats 3-4!
]
ALT_TOP = {'F': 'F_C', 'Dm7': 'Dm7_C'}

def strum_ac(bar, pat, label=True):
    c = CH_SHAPE[bar]
    for idx, (sl, ln, vel, dead, alt) in enumerate(pat):
        sh_name = ALT_TOP.get(c, c) if (alt == 'alt' and c in ALT_TOP) else c
        notes = AC_DEAD if dead else AC_SH[sh_name]
        txt = BASE[c] if (label and idx == 0) else None
        cput(ac, bar, sl, ln, notes, vel, text=txt, ring=(not dead and ln >= 2))

for b in range(INTRO, INTRO + 4):
    strum_ac(b, JANGLE_A if b % 2 else JANGLE_B)
for Vb in (V1, V2):
    for i in range(12):
        strum_ac(Vb + i, JANGLE_A if i % 2 == 0 else JANGLE_B)
for P in (P1, P2):
    for i in range(4):
        strum_ac(P + i, POLY_AC[i])
for C in (C1, C2, CF):
    for i in range(12):
        strum_ac(C + i, TRESILLO)
# Bridge: gentle open half-time acoustic strums on beats 1 and 3 (making room for quarter-note triplet swells!)
for i in range(8):
    b = BRG + i; c = CH_SHAPE[b]
    cput(ac, b, 0, 6, AC_SH[c], 79, text=BASE[c], ring=True)
    if i < 7:
        cput(ac, b, 8, 6, AC_SH[ALT_TOP.get(c, c)], 79, ring=True)
# Trade: acoustic rests on odd bass-lead bars, answers with double-tresillo bursts on even bars!
for i in range(4):
    strum_ac(TRADE + 1 + 2 * i, TRESILLO)
# Outro: jangle winding down to ringing final F chord
for i in range(10):
    strum_ac(OUTRO + i, JANGLE_A if i % 2 == 0 else JANGLE_B)
cput(ac, OUTRO + 10, 0, 8, AC_SH['Csus4'], 95, text='Csus4', ring=True)
cput(ac, OUTRO + 10, 8, 4, AC_SH['Csus4'], 79, ring=True)
cput(ac, OUTRO + 11, 0, 12, AC_SH['F'], 95, text='F', ring=True)

# ---------------- Electric Rhythm Guitar (Capo 5): off-beat stabs, double-tresillo crunch, triplet bridge swells ----------------
def el_hit(bar, sl, ln, vel=103, ring=False):
    c = CH_SHAPE[bar]
    cput(el, bar, sl, ln, EL_SH[c], vel, ring=ring)

# Verse 2: crisp surf-garage off-beat '&' and 'a' stabs
for i in range(12):
    b = V2 + i
    el_hit(b, 2, 1, 95); el_hit(b, 7, 1, 87); el_hit(b, 10, 1, 95); el_hit(b, 14, 1, 87)
# Pre-choruses: doubles the 3-against-4 polymeter accents
for P in (P1, P2):
    for i in range(4):
        for sl, ln, vel, _, _ in POLY_AC[i]:
            el_hit(P + i, sl, ln, min(119, vel + 8))
# Choruses: locks into double-tresillo 3+3+3+3+4
for C in (C1, C2, CF):
    for i in range(12):
        for sl in (0, 3, 6, 9, 12):
            el_hit(C + i, sl, 2, 111)
# Bridge: quarter-note triplet swells (Slow Triplets doc!) on beats 1-2 of even bars, sustained chord beats 3-4
for i in range(8):
    b = BRG + i; c = CH_SHAPE[b]
    b0 = BS(b)
    if i % 2 == 0:
        for k in range(3):
            el.put(b0 + k * 280, 280, EL_SH[c], 87 + k * 8, grid='trip', ring=True)
        el_hit(b, 8, 6, 95, ring=True)
    else:
        el_hit(b, 0, 6, 95, ring=True)
        if i < 7:
            for k in range(3):
                el.put(b0 + 8 * S + k * 280, 280, EL_SH[c], 87 + k * 8, grid='trip', ring=True)
# Trade: electric answers even bars alongside acoustic
for i in range(4):
    b = TRADE + 1 + 2 * i
    for sl in (0, 3, 6, 9, 12):
        el_hit(b, sl, 2, 111)
# Outro: joins on bars 1-8, drops out for acoustic ending
for i in range(8):
    b = OUTRO + i
    el_hit(b, 0, 2, 103); el_hit(b, 6, 2, 95); el_hit(b, 12, 2, 103)

# ---------------- Organ: warm sustained pads & bridge quarter-note triplet swells ----------------
for i in range(4):
    b = V1 + 8 + i; c = CH_SHAPE[b]
    cput(og, b, 0, 12, OG_SH[c], 71, ring=True)
for C in (C1, C2, CF):
    for i in range(12):
        b = C + i; c = CH_SHAPE[b]
        cput(og, b, 0, 8, OG_SH[c], 79, ring=True)
        cput(og, b, 8, 6, OG_SH[c], 75, ring=True)
for i in range(8):
    b = BRG + i; c = CH_SHAPE[b]; b0 = BS(b)
    for k in range(3):
        og.put(b0 + k * 280, 280, OG_SH[c], 75 + k * 8, grid='trip', ring=True)
    if i < 7:
        og.put(b0 + 8 * S, 6 * S, OG_SH[c], 83, grid='straight', ring=True)
for i in range(8):
    b = OUTRO + i; c = CH_SHAPE[b]
    cput(og, b, 0, 12, OG_SH[c], 75 - i * 2, ring=True)

# ---------------- Lead Guitar: surf-twang returning motif, chorus fills, bridge triplet melody, trade answers ----------------
def lp(bar, s, vel=103, **kw):
    play(ld, lh, bar, s, vel, **kw)

# Main returning surf-twang motif (Intro + Outro): F-G-A-C / C-A-G-F / Bb-C-D-F / C-G-E-G
def surf_motif(bar, vel=103):
    lp(bar,     'F4:2 G4:2 A4:2 C5:2 A4:4 r:4', vel)
    lp(bar + 1, 'C5:2 A4:2 G4:2 F4:2 A4:4 r:4', vel)
    lp(bar + 2, 'Bb4:2 C5:2 D5:2 F5:2 D5:4 r:4', vel)
    lp(bar + 3, 'E5:2 D5:2 C5:2 G4:2 C5:4 r:4', vel)

surf_motif(INTRO, 103)
surf_motif(OUTRO, 103)
surf_motif(OUTRO + 4, 95)

# Chorus lead: short surf-twang echoes in vocal rests (bars +3, +7, +11)
for C in (C1, C2, CF):
    lp(C + 3,  'r:8 Bb4:2 C5:2 D5:4', 103)
    lp(C + 7,  'r:8 C5:2 D5:2 E5:4', 103)
    lp(C + 11, 'r:8 E5:2 D5:2 C5:4', 103)

# Bridge: singing surf-reverb quarter-note triplet lead (rub-safe per chord!)
# BRG chords: Dm7, Bb, F, C, Gm7, Bb, F, Csus4
lp(BRG,     'D5:q3 C5:q3 A4:q3 F4:8', 103, ring=True)
lp(BRG + 1, 'Bb4:q3 C5:q3 D5:q3 F5:8', 103, ring=True)
lp(BRG + 2, 'F5:q3 D5:q3 C5:q3 A4:8', 103, ring=True)
lp(BRG + 3, 'G4:q3 C5:q3 D5:q3 E5:8', 103, ring=True)
lp(BRG + 4, 'D5:q3 C5:q3 Bb4:q3 G4:8', 103, ring=True)
lp(BRG + 5, 'Bb4:q3 C5:q3 D5:q3 F5:8', 103, ring=True)
lp(BRG + 6, 'F5:q3 D5:q3 C5:q3 A4:8', 103, ring=True)
lp(BRG + 7, 'C5:q3 D5:q3 C5:q3 r:8', 103)

# Trade: surf lead punctuates even guitar-answer bars
lp(TRADE + 1, 'r:6 F4:2 A4:2 C5:2 A4:4', 111)
lp(TRADE + 3, 'r:6 Bb4:2 C5:2 D5:2 Bb4:4', 111)
lp(TRADE + 5, 'r:6 D5:2 C5:2 A4:2 F4:4', 111)
lp(TRADE + 7, 'r:6 G4:2 C5:2 D5:2 E5:4', 111)

# ---------------- Vocal & original lyrics (1 note per syllable, rub-safe per chord!) ----------------
# Verse chords: F, C, Dm7, Bb, F, C, Gm7, C, Dm7, Bb, F, C
VM = [
    'A4:2 C5:2 A4:2 G4:2 F4:4 r:4',     # F (5)
    'G4:2 C5:2 D5:2 C5:2 G4:4 r:4',     # C (5)
    'A4:2 C5:2 D5:2 C5:2 A4:4 r:4',     # Dm7 (5)
    'Bb4:4 D5:2 C5:4 r:6',              # Bb (3)
    'A4:2 C5:2 A4:2 G4:2 F4:4 r:4',     # F (5)
    'G4:2 C5:2 E5:2 D5:2 C5:4 r:4',     # C (5)
    'Bb4:2 C5:2 D5:2 C5:2 Bb4:4 r:4',   # Gm7 (5)
    'C5:4 D5:2 E5:4 r:6',               # C (3)
    'D5:2 C5:2 A4:2 G4:2 F4:4 r:4',     # Dm7 (5)
    'Bb4:2 C5:2 D5:2 C5:2 Bb4:4 r:4',   # Bb (5)
    'A4:2 G4:2 F4:2 G4:2 A4:4 r:4',     # F (5)
    'G4:4 C5:4 r:8',                    # C (2)
]
VV1 = [
    'Mar-ta digs through crates',
    'in the Sun-day square',
    'tin box full of glass',
    'dust and strap',
    'Un-der-neath a lens',
    'sits a yel-low pack',
    'nine-teen nine-ty four',
    'sealed up tight',
    'In-stant film still bright',
    'wait-ing in the shade',
    'stran-ger by the sea',
    'in blue',
]
VV2 = [
    'First shot shows the pier',
    'by the white light-house',
    'pine trees on the cliff',
    'red-roof bar',
    'Mar-ta rides the tram',
    'down the sun-ny coast',
    'match-ing ev-ery frame',
    'stone by stone',
    'Til the har-bour clock',
    'chimes at half past four',
    'leaves them at the post',
    'for them',
]
for i in range(12):
    vsing(V, V1 + i, VM[i], VV1[i])
    vsing(V, V2 + i, VM[i], VV2[i])

# Pre-chorus chords: Gm7, Am7, Bb, Csus4 (bar+3 stops on beat 3!)
PM = [
    'Bb4:3 G4:3 Bb4:3 C5:3 D5:4',       # Gm7 (5)
    'C5:3 A4:3 C5:3 D5:3 E5:4',         # Am7 (5)
    'D5:3 Bb4:3 D5:3 C5:3 Bb4:4',       # Bb  (5)
    'C5:3 D5:3 C5:2 r:8',               # Csus4 (3) + 2-beat stop!
]
for P, words in (
    (P1, ['Shake the pa-per dry', 'watch the col-ours wake', 'sum-mer nine-ty four', 'comes back now']),
    (P2, ['Write a lit-tle note', 'pin it to the glass', 'if you pass this bay', 'take them home']),
):
    for i in range(4):
        vsing(V, P + i, PM[i], words[i])

# Chorus chords: F, C, Dm7, Bb, F, C, Bb, C, Dm7, Bb, F, C
# Double-tresillo vocal hook phrasing!
def sing_chorus(bar, tag1, tag2):
    vsing(V, bar,      'A4:3 C5:3 A4:3 G4:3 F4:2 G4:2',   'Sec-ond-hand Po-la-roids')
    vsing(V, bar + 1,  'G4:3 C5:3 D5:3 C5:3 G4:2 C5:2',   'shin-ing in the bright sun')
    vsing(V, bar + 2,  'A4:3 C5:3 D5:3 C5:3 A4:2 G4:2',   'coast-al road from back then')
    vsing(V, bar + 3,  'Bb4:4 D5:4 r:8',                  tag1)
    vsing(V, bar + 4,  'A4:3 C5:3 A4:3 G4:3 F4:2 G4:2',   'Fol-low ev-ery land-mark')
    vsing(V, bar + 5,  'G4:3 C5:3 E5:3 D5:3 C5:2 G4:2',   'down Va-len-cia har-bour')
    vsing(V, bar + 6,  'D5:3 C5:3 Bb4:3 C5:3 D5:2 C5:2',  'nine-ty four still smil-ing')
    vsing(V, bar + 7,  'C5:4 G4:4 r:8',                   tag2)
    vsing(V, bar + 8,  'D5:3 C5:3 A4:3 G4:3 F4:2 A4:2',   'Leave them by the mail-box')
    vsing(V, bar + 9,  'Bb4:3 C5:3 D5:3 C5:3 Bb4:2 C5:2', 'in a pa-per mail-er')
    vsing(V, bar + 10, 'A4:3 G4:3 F4:3 G4:3 A4:2 C5:2',   'sec-ond-hand Po-la-roids')
    vsing(V, bar + 11, 'G4:4 C5:4 r:8',                   'go home')

sing_chorus(C1, 'blue sky',   'salt air')
sing_chorus(C2, 'wide sea',   'warm wind')
sing_chorus(CF, 'still bright', 'right here')
vsing(V, OUTRO + 10, 'C5:4 D5:4 C5:4 r:4', 'sec-ond-hand')
vsing(V, OUTRO + 11, 'A4:8 F4:4 r:4',      'sun-light')

# ---------------- Picked Bass: melodic surf-pop pushes in guitar gaps + lively 4/4 Trade leads ----------------
ROOT  = {'F': 'F1', 'C': 'C2', 'Csus4': 'C2', 'Dm7': 'D2', 'Bb': 'Bb1', 'Gm7': 'G1', 'Am7': 'A1'}
FIFTH = {'F': 'C2', 'C': 'G1', 'Csus4': 'G1', 'Dm7': 'A1', 'Bb': 'F1',  'Gm7': 'D2', 'Am7': 'E1'}
WALK  = {'F': 'G1', 'C': 'D2', 'Csus4': 'D2', 'Dm7': 'C2', 'Bb': 'C2',  'Gm7': 'F1', 'Am7': 'G1'}

def bplay(bar, s, vel=103):
    play(ba, bh, bar, s, vel)

# Intro: bouncy melodic pushes
bplay(INTRO,     'F1:4 C2:2 F1:2 r:2 G1:2 A1:2 C2:2', 103)
bplay(INTRO + 1, 'F1:4 C2:2 A1:2 r:2 G1:2 F1:2 A1:2', 103)
bplay(INTRO + 2, 'Bb1:4 F1:2 Bb1:2 r:2 C2:2 D2:2 Bb1:2', 103)
bplay(INTRO + 3, 'C2:4 G1:2 C2:2 r:2 G1:2 A1:2 G1:2', 103)

# Verses 1 & 2: groove-pocket bass with short melodic fills in guitar rests (slots 4-5, 12-15)
for Vb in (V1, V2):
    for i in range(12):
        b = Vb + i; c = BASE[CH_SHAPE[b]]
        r, f, w = ROOT[c], FIFTH[c], WALK[c]
        if i % 4 == 3:
            bplay(b, f'{r}:4 {f}:2 {r}:2 r:2 {w}:2 {f}:2 {r}:2', 103)
        elif i % 2 == 0:
            bplay(b, f'{r}:4 r:2 {f}:2 {r}:4 {w}:2 {f}:2', 103)
        else:
            bplay(b, f'{r}:3 {f}:3 {r}:2 r:2 {f}:2 {w}:2 {r}:2', 103)

# Pre-choruses: drives 3-against-4 polymeter with guitars + crisp stop on bar+3
for P in (P1, P2):
    bplay(P,     'G1:3 D2:3 G1:3 F1:3 G1:3 F1:1', 111)
    bplay(P + 1, 'r:2 A1:3 E1:3 A1:3 G1:3 A1:2', 111)
    bplay(P + 2, 'r:1 Bb1:3 F1:3 Bb1:3 C2:3 Bb1:3', 111)
    bplay(P + 3, 'C2:3 G1:3 C2:2 r:8', 111)

# Choruses: locks into double-tresillo roots with bouncy fifth/approach pickups
for C in (C1, C2, CF):
    for i in range(12):
        b = C + i; c = BASE[CH_SHAPE[b]]
        r, f, w = ROOT[c], FIFTH[c], WALK[c]
        if i % 4 == 3:
            bplay(b, f'{r}:3 {f}:3 {r}:3 {w}:3 {r}:2 {f}:2', 111)
        else:
            bplay(b, f'{r}:3 {r}:3 {f}:3 {r}:3 {w}:2 {f}:2', 111)

# Bridge: deep warm half-time anchor with gentle approach pickups
for i in range(8):
    b = BRG + i; c = BASE[CH_SHAPE[b]]
    r, f, w = ROOT[c], FIFTH[c], WALK[c]
    if i == 7:
        bplay(b, f'{r}:8 {f}:4 r:4', 95)
    else:
        bplay(b, f'{r}:6 {f}:2 {r}:6 {w}:2', 95)

# Trade: Bass LEADS odd bars with lively surf-pop riffs; supports even guitar-answer bars!
bplay(TRADE,     'F1:3 G1:1 A1:2 C2:2 A1:2 G1:2 F1:2 C2:2', 119)
bplay(TRADE + 1, 'F1:3 F1:3 C2:3 F1:3 G1:2 A1:2', 103)
bplay(TRADE + 2, 'Bb1:3 C2:1 D2:2 F2:2 D2:2 C2:2 Bb1:2 F1:2', 119)
bplay(TRADE + 3, 'Bb1:3 Bb1:3 F1:3 Bb1:3 C2:2 Bb1:2', 103)
bplay(TRADE + 4, 'D2:3 C2:1 A1:2 F1:2 G1:2 A1:2 C2:2 D2:2', 119)
bplay(TRADE + 5, 'D2:3 D2:3 A1:3 D2:3 C2:2 A1:2', 103)
bplay(TRADE + 6, 'G1:3 A1:1 Bb1:2 D2:2 C2:2 Bb1:2 G1:2 F1:2', 119)
bplay(TRADE + 7, 'C2:3 C2:3 G1:3 C2:3 D2:2 C2:2', 103)

# Outro
for i in range(10):
    b = OUTRO + i; c = BASE[CH_SHAPE[b]]
    r, f, w = ROOT[c], FIFTH[c], WALK[c]
    bplay(b, f'{r}:4 {f}:2 {r}:2 r:2 {w}:2 {f}:2 {r}:2', 103 - i * 2)
bplay(OUTRO + 10, 'C2:8 G1:4 r:4', 87)
bplay(OUTRO + 11, 'F1:12 r:4', 87)

# ---------------- Drums: crisp indie surf-pop, double-tresillo chorus, 3-against-4 pre-chorus, half-time bridge ----------------
DR = Drums(Q); dh = make_dh(DR)

def bar_surf(b, cym=HAT, crash=False, fill=None, var=0):
    b0 = BS(b)
    if crash: dh(b0, [CRASH], 111)
    for i in range(8):
        dh(b0 + i * 2 * S, [cym], 95 if i % 2 == 0 else 79)
    # Kick: upbeat pop-rock bounce (varied by var)
    kicks = (0, 6, 8, 14) if var == 0 else ((0, 3, 8, 10) if var == 1 else (0, 6, 10, 14))
    for sl in kicks: dh(b0 + sl * S, [K_], 111)
    # Snare backbeat + optional ghost
    dh(b0 + 4 * S, [SN], 119)
    dh(b0 + 12 * S, [SN], 119)
    if var == 1: dh(b0 + 7 * S, [SN], 63)
    if fill:
        for k, pc in enumerate(fill):
            dh(b0 + (12 + k) * S, [pc], 111)

def bar_tresillo(b, cym=OHAT, crash=False, fill=None):
    b0 = BS(b)
    if crash: dh(b0, [CRASH], 119)
    for i in range(8):
        dh(b0 + i * 2 * S, [cym], 95 if i % 2 == 0 else 79)
    for sl in (0, 3, 6, 9, 12):
        dh(b0 + sl * S, [K_], 111)
    dh(b0 + 4 * S, [SN], 119)
    dh(b0 + 12 * S, [SN], 119)
    if fill:
        for k, pc in enumerate(fill):
            dh(b0 + (12 + k) * S, [pc], 111)

F1 = [SN, T1, T2, T3]
F2 = [SN, SN, T1, T3]
F3 = [T1, T2, SN, K_]
F4 = [T1, T1, T2, T3]

# Intro
for i in range(4):
    bar_surf(INTRO + i, cym=HAT, crash=(i == 0), var=i % 2, fill=(F1 if i == 3 else None))
# Verses 1 & 2
for Vb, base_cym in ((V1, HAT), (V2, RIDE)):
    for i in range(12):
        bar_surf(Vb + i, cym=base_cym if i < 8 else OHAT, crash=(i in (0, 8)),
                 var=i % 3, fill=(F2 if i == 3 else (F3 if i == 7 else (F1 if i == 11 else None))))
# Pre-choruses: 3-against-4 polymeter kick/ride + crisp stop on bar+3
PC_KICKS = ([0, 3, 6, 9, 12, 15], [2, 5, 8, 11, 14], [1, 4, 7, 10, 13], [0, 3, 6])
for P in (P1, P2):
    for i in range(4):
        b0 = BS(P + i)
        if i == 0: dh(b0, [CRASH], 111)
        for sl in PC_KICKS[i]:
            dh(b0 + sl * S, [K_, RIDE], 111)
        if i < 3:
            dh(b0 + 4 * S, [SN], 119)
            dh(b0 + 12 * S, [SN], 119)
        else:
            dh(b0 + 4 * S, [SN], 119)
            dh(b0 + 6 * S, [CRASH, SN], 119)   # big stop hit on beat 2.5, rest on beats 3-4!
            dh(b0 + 14 * S, [SN, T1], 103); dh(b0 + 15 * S, [T2, T3], 111)  # pickup into chorus!

# Choruses 1, 2, Final
for C in (C1, C2, CF):
    for i in range(12):
        bar_tresillo(C + i, cym=OHAT if i < 6 else RIDE, crash=(i in (0, 4, 8)),
                     fill=(F1 if i == 3 else (F4 if i == 7 else (F2 if i == 11 else None))))

# Bridge: half-time feel (snare on beat 3, ride quarters, soft tom fills)
for i in range(8):
    b0 = BS(BRG + i)
    if i in (0, 4): dh(b0, [CRASH], 103)
    for k in range(4): dh(b0 + k * Q, [RIDE], 87)
    dh(b0, [K_], 103); dh(b0 + 6 * S, [K_], 95)
    dh(b0 + 8 * S, [SN], 111)
    if i == 3:
        for k, pc in enumerate(F3): dh(b0 + (12 + k) * S, [pc], 95)
    elif i == 7:
        dh(b0 + 12 * S, [SN], 103); dh(b0 + 14 * S, [T1, T2], 103); dh(b0 + 15 * S, [T3], 111)

# Trade: bouncy tom/hat groove on odd bass-lead bars, full tresillo on even guitar-answer bars
for i in range(8):
    b = TRADE + i; b0 = BS(b)
    if i % 2 == 0:
        for sl in (0, 6, 8, 14): dh(b0 + sl * S, [K_, HAT], 103)
        for sl in (4, 12): dh(b0 + sl * S, [SS if i < 4 else SN], 111)
        for sl in (2, 10): dh(b0 + sl * S, [T2 if i % 4 == 0 else T1], 87)
    else:
        bar_tresillo(b, cym=OHAT, crash=(i == 1), fill=(F1 if i == 7 else None))

# Outro
for i in range(10):
    bar_surf(OUTRO + i, cym=RIDE if i < 8 else HAT, crash=(i in (0, 4)),
             var=i % 3, fill=(F4 if i == 3 else (F2 if i == 7 else None)))
b0 = BS(OUTRO + 10)
dh(b0, [K_, RIDE], 95); dh(b0 + 4 * S, [SS, RIDE], 87); dh(b0 + 8 * S, [K_, RIDE], 87)
dh(BS(OUTRO + 11), [K_, CRASH], 103)

DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Secondhand Polaroids', TEMPO,
      [(ac, 25, 0, False, 5), (el, 29, 1, False, 5), (ld, 27, 2, False, 0),
       (og, 18, 3, False, 0), (ba, 34, 4, False, 0), (vo, 53, 5, False, 0),
       (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(6, V.text()),
      extra_cfg=dict(bass_track=5, rhythm_tracks=[1, 2, 3, 4], drum_track=7, vocal=True))
print('BUILT OK:', SEC, 'syllables=', V.count)
