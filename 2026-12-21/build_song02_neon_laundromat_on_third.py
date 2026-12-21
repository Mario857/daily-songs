"""Song 02 (2026-12-21): 'Neon Laundromat on Third' - upbeat power-pop / alt-rock storytelling song in Bb major (Capo 3),
128 BPM, 96 bars (4/4 throughout) = 3:00.0.
Key: Bb major (Bb C D Eb F G A; diatonic chords Bb, F, Gm7, Eb, Cm7, Fsus4, Dm7).
Tuning: Steel Acoustic (prog 25) & Electric Rhythm (prog 29) in Standard with CAPO 3 (offset=3; open G/D/Em7/C/Am7/Dsus4/Bm7 shapes sound
Bb/F/Gm7/Eb/Cm7/Fsus4/Dm7), Standard Lead Guitar (prog 27), Organ (prog 18), 4-string Standard Bass (prog 34), Voice (prog 53, lyrics), Drums (ch 9).
Docs: Real Rhythm Guitar by Lizzio (111/79/47 three-loudness-level strumming, dead-note chucks, top-string chord melody, rests & stops),
Sixteenth-Note Permutations (jangle cells & double-tresillo 3+3+3+3+4 chorus hook), Polymeter (3-against-4 pre-chorus accent figure),
Slow Triplets (quarter-note triplet swells in half-time bridge), Understanding Meter (simple quadruple 4/4).
Story: Two night-shift bakers, Hana and Leo, meet every Monday at 1 a.m. at the 24-hour laundromat on Third Street; when the coin changer jams
and swallows their last euro, they turn the spin-cycle hum into an impromptu dance floor until sunrise."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, chord as cput, S

TEMPO = 128
SCALE = [10, 0, 2, 3, 5, 7, 9]          # Bb C D Eb F G A (Bb major)
STD   = [64, 59, 55, 50, 45, 40]         # E4 B3 G3 D3 A2 E2 (high -> low)
BASS  = [43, 38, 33, 28]                 # G2 D2 A1 E1 (high -> low)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '02_Neon_Laundromat_on_Third_pop-rock_Bb-major_capo3.gp5')

reset(); SEC = {}
def sec(name, n):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter='4/4')

sec('Intro: one a.m. on Third Street', 4)                   # 1-4
sec('Verse 1: flour on our sleeves', 12)                # 5-16
sec('Pre-chorus 1: three-against-four tumble', 4)        # 17-20
sec('Chorus 1: neon laundromat', 12)                 # 21-32
sec('Verse 2: the changer jams', 12)                # 33-44
sec('Pre-chorus 2: windows turning grey', 4)             # 45-48
sec('Chorus 2: spin cycle drum', 12)              # 49-60
sec('Bridge: half-time triplet spin', 8)                # 61-68
sec('Trade: bass leads, guitar answers', 8)               # 69-76
sec('Final chorus: dancing until sunrise', 12)        # 77-88
sec('Outro: sunrise on the dryers', 8)
NB = len(gpcore.BARS); assert NB == 96
INTRO, V1, P1, C1, V2, P2, C2, BRG, TRADE, CF, OUTRO = SEC.values()

ac = TrackBuilder(STD, 'Steel Acoustic Guitar (Capo 3)')
el = TrackBuilder(STD, 'Electric Rhythm Guitar (Capo 3)')
ld = TrackBuilder(STD, 'Lead Guitar (Standard)')
og = TrackBuilder(STD, 'Organ')
ba = TrackBuilder(BASS, 'Picked Bass (Standard)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

bh = Hand(ba, 0, 10, 3)
lh = Hand(ld, 2, 13, 6)
oh = Hand(og, 0, 14, 5)
V  = Voice(vo, Hand(vo, 0, 14, 5))

# Capo-3 Acoustic shapes (frets relative to capo 3; sounding pitch = STD + fret + 3)
# Top string carries singable chord melody: Bb4/C5 (Bb), A4 (F, Dm7), Bb4 (Fsus4), G4/Bb4 (Gm7), G4 (Eb, Cm7)
AC_SH = {
    'Bb':     ac.shape([3, 0, 0, 0, 2, 3]),      # G shape:   Bb2 D3 F3 Bb3 D4 Bb4 (top Bb4)
    'Bb_C':   ac.shape([5, 3, 0, 0, 2, 3]),      # Gadd9:     Bb2 D3 F3 Bb3 F4 C5 (top C5)
    'F':      ac.shape([2, 3, 2, 0, 'x', 'x']),  # D shape:   F3 C4 F4 A4 (top A4)
    'Fsus4':  ac.shape([3, 3, 2, 0, 'x', 'x']),  # Dsus4:     F3 C4 F4 Bb4 (top Bb4)
    'Gm7':    ac.shape([0, 3, 0, 2, 2, 'x']),    # Em7:       D3 G3 Bb3 F4 G4 (top G4)
    'Gm7_Bb': ac.shape([3, 3, 0, 2, 2, 'x']),    # Em7/G top: D3 G3 Bb3 F4 Bb4 (top Bb4)
    'Eb':     ac.shape([0, 1, 0, 2, 3, 'x']),    # C shape:   Eb3 G3 Bb3 Eb4 G4 (top G4)
    'Cm7':    ac.shape([0, 1, 0, 2, 0, 'x']),    # Am7 shape: C3 G3 Bb3 Eb4 G4 (top G4)
    'Dm7':    ac.shape([2, 3, 2, 4, 'x', 'x']),  # Bm7 shape: A3 C4 F4 A4 (top A4)
}
AC_DEAD = [(s, f, 'dead') for s, f, _ in AC_SH['Bb']]

# Capo-3 Electric Rhythm shapes (tight mid-register voicings, all >= F3 sounding)
EL_SH = {
    'Bb':     el.shape(['x', 0, 0, 0, 'x', 'x']),   # F3 Bb3 D4
    'Bb_C':   el.shape(['x', 0, 0, 0, 'x', 'x']),
    'F':      el.shape(['x', 3, 2, 0, 'x', 'x']),   # F3 C4 F4
    'Fsus4':  el.shape(['x', 3, 2, 0, 'x', 'x']),
    'Gm7':    el.shape(['x', 3, 0, 2, 'x', 'x']),   # G3 Bb3 F4
    'Gm7_Bb': el.shape(['x', 3, 0, 2, 'x', 'x']),
    'Eb':     el.shape(['x', 1, 0, 2, 'x', 'x']),   # G3 Bb3 Eb4
    'Cm7':    el.shape(['x', 1, 2, 2, 'x', 'x']),   # G3 C4 Eb4
    'Dm7':    el.shape(['x', 3, 2, 4, 'x', 'x']),   # A3 C4 F4
}

# Organ upper-register voicings (Standard, no capo; sounding >= C4)
OG_SH = {
    'Bb':     og.shape([10, 11, 10, 'x', 'x', 'x']),  # F4 Bb4 D5
    'Bb_C':   og.shape([13, 11, 10, 'x', 'x', 'x']),  # F4 Bb4 F5
    'F':      og.shape([8, 10, 10, 'x', 'x', 'x']),   # F4 A4 C5
    'Fsus4':  og.shape([8, 11, 10, 'x', 'x', 'x']),   # F4 Bb4 C5
    'Gm7':    og.shape([10, 11, 12, 'x', 'x', 'x']),  # G4 Bb4 D5
    'Gm7_Bb': og.shape([13, 11, 12, 'x', 'x', 'x']),  # G4 Bb4 F5
    'Eb':     og.shape([11, 11, 12, 'x', 'x', 'x']),  # G4 Bb4 Eb5
    'Cm7':    og.shape([11, 11, 12, 10, 'x', 'x']),   # C4 G4 Bb4 Eb5
    'Dm7':    og.shape([8, 10, 10, 12, 'x', 'x']),    # D4 F4 A4 C5
}

BASE = {'Bb': 'Bb', 'Bb_C': 'Bb', 'F': 'F', 'Fsus4': 'Fsus4', 'Gm7': 'Gm7', 'Gm7_Bb': 'Gm7',
        'Eb': 'Eb', 'Cm7': 'Cm7', 'Dm7': 'Dm7'}

# ---------------- Harmony Map (100 bars) ----------------
H = {}
PROG_INT = ['Bb', 'Bb_C', 'Eb', 'F']
PROG_V   = ['Bb', 'F', 'Gm7', 'Eb', 'Bb', 'F', 'Cm7', 'F', 'Gm7', 'Eb', 'Bb', 'F']
PROG_P   = ['Cm7', 'Dm7', 'Eb', 'Fsus4']
PROG_C   = ['Bb', 'F', 'Gm7', 'Eb', 'Bb', 'F', 'Eb', 'F', 'Gm7', 'Eb', 'Bb', 'F']
PROG_BRG = ['Gm7', 'Eb', 'Bb', 'F', 'Cm7', 'Eb', 'Bb', 'Fsus4']
PROG_TR  = ['Bb', 'Bb', 'Eb', 'Eb', 'Gm7', 'Gm7', 'Cm7', 'F']
PROG_OUT = ['Bb', 'Bb_C', 'Eb', 'F', 'Gm7', 'Eb', 'Fsus4', 'Bb']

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
ALT_TOP = {'Bb': 'Bb_C', 'Gm7': 'Gm7_Bb'}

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
for i in range(6):
    strum_ac(OUTRO + i, JANGLE_A if i % 2 == 0 else JANGLE_B)
cput(ac, OUTRO + 6, 0, 8, AC_SH['Fsus4'], 95, text='Fsus4', ring=True)
cput(ac, OUTRO + 6, 8, 4, AC_SH['Fsus4'], 79, ring=True)
cput(ac, OUTRO + 7, 0, 12, AC_SH['Bb'], 95, text='Bb', ring=True)

# ---------------- Electric Rhythm Guitar (Capo 3): off-beat stabs, double-tresillo crunch, triplet bridge swells ----------------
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
for i in range(6):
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
    lp(bar,     'Bb3:2 C4:2 D4:2 F4:2 D4:4 r:4', vel)
    lp(bar + 1, 'F4:2 D4:2 C4:2 Bb3:2 D4:4 r:4', vel)
    lp(bar + 2, 'Eb4:2 F4:2 G4:2 Bb4:2 G4:4 r:4', vel)
    lp(bar + 3, 'A4:2 G4:2 F4:2 C4:2 F4:4 r:4', vel)

surf_motif(INTRO, 103)
surf_motif(OUTRO, 103)

# Chorus lead: short surf-twang echoes in vocal rests (bars +3, +7, +11)
for C in (C1, C2, CF):
    lp(C + 3,  'r:8 Eb4:2 F4:2 G4:4', 103)
    lp(C + 7,  'r:8 F4:2 G4:2 A4:4', 103)
    lp(C + 11, 'r:8 A4:2 G4:2 F4:4', 103)

# Bridge: singing surf-reverb quarter-note triplet lead (rub-safe per chord!)
# BRG chords: Dm7, Bb, F, C, Gm7, Bb, F, Csus4
lp(BRG,     'G4:q3 F4:q3 D4:q3 Bb3:8', 103, ring=True)
lp(BRG + 1, 'Eb4:q3 F4:q3 G4:q3 Bb4:8', 103, ring=True)
lp(BRG + 2, 'Bb4:q3 G4:q3 F4:q3 D4:8', 103, ring=True)
lp(BRG + 3, 'C4:q3 F4:q3 G4:q3 A4:8', 103, ring=True)
lp(BRG + 4, 'G4:q3 F4:q3 Eb4:q3 C4:8', 103, ring=True)
lp(BRG + 5, 'Eb4:q3 F4:q3 G4:q3 Bb4:8', 103, ring=True)
lp(BRG + 6, 'Bb4:q3 G4:q3 F4:q3 D4:8', 103, ring=True)
lp(BRG + 7, 'F4:q3 G4:q3 F4:q3 r:8', 103)

# Trade: surf lead punctuates even guitar-answer bars
lp(TRADE + 1, 'r:6 Bb3:2 D4:2 F4:2 D4:4', 111)
lp(TRADE + 3, 'r:6 Eb4:2 F4:2 G4:2 Eb4:4', 111)
lp(TRADE + 5, 'r:6 G4:2 F4:2 D4:2 Bb3:4', 111)
lp(TRADE + 7, 'r:6 C4:2 F4:2 G4:2 A4:4', 111)

# ---------------- Vocal & original lyrics (1 note per syllable, rub-safe per chord!) ----------------
# Verse chords: F, C, Dm7, Bb, F, C, Gm7, C, Dm7, Bb, F, C
VM = [
    'D4:2 F4:2 D4:2 C4:2 Bb3:4 r:4',     # F (5)
    'C4:2 F4:2 G4:2 F4:2 C4:4 r:4',     # C (5)
    'D4:2 F4:2 G4:2 F4:2 D4:4 r:4',     # Dm7 (5)
    'Eb4:4 G4:2 F4:4 r:6',              # Bb (3)
    'D4:2 F4:2 D4:2 C4:2 Bb3:4 r:4',     # F (5)
    'C4:2 F4:2 A4:2 G4:2 F4:4 r:4',     # C (5)
    'Eb4:2 F4:2 G4:2 F4:2 Eb4:4 r:4',   # Gm7 (5)
    'F4:4 G4:2 A4:4 r:6',               # C (3)
    'G4:2 F4:2 D4:2 C4:2 Bb3:4 r:4',     # Dm7 (5)
    'Eb4:2 F4:2 G4:2 F4:2 Eb4:4 r:4',   # Bb (5)
    'D4:2 C4:2 Bb3:2 C4:2 D4:4 r:4',     # F (5)
    'C4:4 F4:4 r:8',                    # C (2)
]
VV1 = [
    'Mon-day af-ter one',
    'flour still on my sleeves',
    'Ha-na at the door',
    'Third Street glow',
    'Le-o hauls a sack',
    'smell-ing of the rye',
    'wash-ers in a row',
    'ne-on blue',
    'Ev-ery Mon-day night',
    'same two plas-tic chairs',
    'same old ra-dio song',
    'for two',
]
VV2 = [
    'Then the chan-ger jams',
    'clicks and swal-lows whole',
    'our last eu-ro coin',
    'gone for good',
    'Le-o shrugs and laughs',
    'Ha-na hits the switch',
    'spin cy-cle be-gins',
    'drum and bass',
    'Soap-suds on the floor',
    'socks a-cross the tiles',
    'we just start to sway',
    'all night',
]
for i in range(12):
    vsing(V, V1 + i, VM[i], VV1[i])
    vsing(V, V2 + i, VM[i], VV2[i])

# Pre-chorus chords: Gm7, Am7, Bb, Csus4 (bar+3 stops on beat 3!)
PM = [
    'Eb4:3 C4:3 Eb4:3 F4:3 G4:4',       # Gm7 (5)
    'F4:3 D4:3 F4:3 G4:3 A4:4',         # Am7 (5)
    'G4:3 Eb4:3 G4:3 F4:3 Eb4:4',       # Bb  (5)
    'F4:3 G4:3 F4:2 r:8',               # Csus4 (3) + 2-beat stop!
]
for P, words in (
    (P1, ['Pock-ets emp-ty now', 'no-thing left to spin', 'but the drum still turns', 'take my hand']),
    (P2, ['Win-dows turn-ing grey', 'dry-ers sing in tune', 'ov-ens wait for us', 'one more song']),
):
    for i in range(4):
        vsing(V, P + i, PM[i], words[i])

# Chorus chords: F, C, Dm7, Bb, F, C, Bb, C, Dm7, Bb, F, C
# Double-tresillo vocal hook phrasing!
def sing_chorus(bar, tag1, tag2):
    vsing(V, bar,      'D4:3 F4:3 D4:3 C4:3 Bb3:2 C4:2',   'Ne-on laun-dro-mat glow')
    vsing(V, bar + 1,  'C4:3 F4:3 G4:3 F4:3 C4:2 F4:2',   'Third Street af-ter mid-night')
    vsing(V, bar + 2,  'D4:3 F4:3 G4:3 F4:3 D4:2 C4:2',   'spin cy-cle is the drum')
    vsing(V, bar + 3,  'Eb4:4 G4:4 r:8',                  tag1)
    vsing(V, bar + 4,  'D4:3 F4:3 D4:3 C4:3 Bb3:2 C4:2',   'Lost our last eu-ro coin')
    vsing(V, bar + 5,  'C4:3 F4:3 A4:3 G4:3 F4:2 C4:2',   'found a dance floor in-stead')
    vsing(V, bar + 6,  'G4:3 F4:3 Eb4:3 F4:3 G4:2 F4:2',  'Ha-na spins and Le-o')
    vsing(V, bar + 7,  'F4:4 C4:4 r:8',                   tag2)
    vsing(V, bar + 8,  'G4:3 F4:3 D4:3 C4:3 Bb3:2 D4:2',   'turns the soap in-to stars')
    vsing(V, bar + 9,  'Eb4:3 F4:3 G4:3 F4:3 Eb4:2 F4:2', 'danc-ing un-til sun-rise')
    vsing(V, bar + 10, 'D4:3 C4:3 Bb3:3 C4:3 D4:2 F4:2',   'ne-on laun-dro-mat glow')
    vsing(V, bar + 11, 'C4:4 F4:4 r:8',                   'on Third')

sing_chorus(C1, 'spin round', 'hold on')
sing_chorus(C2, 'hum low', 'come close')
sing_chorus(CF, 'sun up', 'stay late')
vsing(V, OUTRO + 6, 'F4:4 G4:4 F4:4 r:4', 'laun-dro-mat')
vsing(V, OUTRO + 7, 'D4:8 Bb3:4 r:4',      'sun-rise')

# ---------------- Picked Bass: melodic surf-pop pushes in guitar gaps + lively 4/4 Trade leads ----------------
ROOT  = {'Bb': 'Bb1', 'F': 'F2', 'Fsus4': 'F2', 'Gm7': 'G2', 'Eb': 'Eb2', 'Cm7': 'C2', 'Dm7': 'D2'}
FIFTH = {'Bb': 'F2', 'F': 'C2', 'Fsus4': 'C2', 'Gm7': 'D2', 'Eb': 'Bb1',  'Cm7': 'G2', 'Dm7': 'A1'}
WALK  = {'Bb': 'C2', 'F': 'G2', 'Fsus4': 'G2', 'Gm7': 'F2', 'Eb': 'F2',  'Cm7': 'Bb1', 'Dm7': 'C2'}

def bplay(bar, s, vel=103):
    play(ba, bh, bar, s, vel)

# Intro: bouncy melodic pushes
bplay(INTRO,     'Bb1:4 F2:2 Bb1:2 r:2 C2:2 D2:2 F2:2', 103)
bplay(INTRO + 1, 'Bb1:4 F2:2 D2:2 r:2 C2:2 Bb1:2 D2:2', 103)
bplay(INTRO + 2, 'Eb2:4 Bb1:2 Eb2:2 r:2 F2:2 G2:2 Eb2:2', 103)
bplay(INTRO + 3, 'F2:4 C2:2 F2:2 r:2 C2:2 D2:2 C2:2', 103)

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
    bplay(P,     'C2:3 G2:3 C2:3 Bb1:3 C2:3 Bb1:1', 111)
    bplay(P + 1, 'r:2 D2:3 A1:3 D2:3 C2:3 D2:2', 111)
    bplay(P + 2, 'r:1 Eb2:3 Bb1:3 Eb2:3 F2:3 Eb2:3', 111)
    bplay(P + 3, 'F2:3 C2:3 F2:2 r:8', 111)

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
bplay(TRADE,     'Bb1:3 C2:1 D2:2 F2:2 D2:2 C2:2 Bb1:2 F2:2', 119)
bplay(TRADE + 1, 'Bb1:3 Bb1:3 F2:3 Bb1:3 C2:2 D2:2', 103)
bplay(TRADE + 2, 'Eb2:3 F2:1 G2:2 Bb2:2 G2:2 F2:2 Eb2:2 Bb1:2', 119)
bplay(TRADE + 3, 'Eb2:3 Eb2:3 Bb1:3 Eb2:3 F2:2 Eb2:2', 103)
bplay(TRADE + 4, 'G2:3 F2:1 D2:2 Bb1:2 C2:2 D2:2 F2:2 G2:2', 119)
bplay(TRADE + 5, 'G2:3 G2:3 D2:3 G2:3 F2:2 D2:2', 103)
bplay(TRADE + 6, 'C2:3 D2:1 Eb2:2 G2:2 F2:2 Eb2:2 C2:2 Bb1:2', 119)
bplay(TRADE + 7, 'F2:3 F2:3 C2:3 F2:3 G2:2 F2:2', 103)

# Outro
for i in range(6):
    b = OUTRO + i; c = BASE[CH_SHAPE[b]]
    r, f, w = ROOT[c], FIFTH[c], WALK[c]
    bplay(b, f'{r}:4 {f}:2 {r}:2 r:2 {w}:2 {f}:2 {r}:2', 103 - i * 2)
bplay(OUTRO + 6, 'F2:8 C2:4 r:4', 87)
bplay(OUTRO + 7, 'Bb1:12 r:4', 87)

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
for i in range(6):
    bar_surf(OUTRO + i, cym=RIDE if i < 4 else HAT, crash=(i in (0, 4)),
             var=i % 3, fill=(F4 if i == 3 else (F2 if i == 5 else None)))
b0 = BS(OUTRO + 6)
dh(b0, [K_, RIDE], 95); dh(b0 + 4 * S, [SS, RIDE], 87); dh(b0 + 8 * S, [K_, RIDE], 87)
dh(BS(OUTRO + 7), [K_, CRASH], 103)

DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Neon Laundromat on Third', TEMPO,
      [(ac, 25, 0, False, 3), (el, 29, 1, False, 3), (ld, 27, 2, False, 0),
       (og, 18, 3, False, 0), (ba, 34, 4, False, 0), (vo, 53, 5, False, 0),
       (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(6, V.text()),
      extra_cfg=dict(bass_track=5, rhythm_tracks=[1, 2, 3, 4], drum_track=7, vocal=True))
print('BUILT OK:', SEC, 'syllables=', V.count)
