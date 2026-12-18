"""Song 03 (2026-12-18): 'Night Train to Split' - funk-rap / storytelling boom-bap groove in C Dorian, 96 BPM, 72 bars (4/4) = 3:00.0.
Key: C Dorian (C D Eb F G A Bb; A natural is the Dorian 6th; 100% diatonic funky palette: Cm7, F9, Bb6, G7sus4, Gm7, Eb, Dm7).
Tuning: Standard guitar (high-register funk voicings frets 5-10, well above bass) and 4-string standard bass.
Tracks: Clean Funk Guitar (27), Clavinet (7), Synth Brass Lead Hook (62), Slap Bass (36), Voice (53), Drums (ch 9).
Story: Street magician Kiko boards the overnight sleeper train from Zagreb to Split with a velvet bag of brass coins and a missing ticket; he wins over the stern conductor and a compartment of sleepless passengers with sleight-of-hand stories until sunrise hits the Adriatic coast."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, CLAP, COWB, Q
from day15kit import spec, sing as vsing, play, chord as cput, drow, S

TEMPO = 96
SCALE = [0, 2, 3, 5, 7, 9, 10]          # C D Eb F G A Bb (C Dorian)
STD   = [64, 59, 55, 50, 45, 40]
BASSN = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '03_Night_Train_to_Split_funk-rap_C-dorian_standard.gp5')

reset(); SEC = {}
def sec(name, n):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter='4/4')

sec('Intro: Zagreb platform nine', 4)                    # 1-4
sec('Hook 1: night train to Split (double tresillo)', 8) # 5-12
sec('Verse 1: velvet bag of brass coins', 12)            # 13-24
sec('Hook 2: sleight of hand in car B', 8)               # 25-32
sec('Verse 2: stern conductor (slow triplets)', 12)      # 33-44
sec('Breakdown: three coins vanish', 8)                  # 45-52
sec('Hook 3: sunrise hits the Adriatic', 12)             # 53-64
sec('Outro: Split harbour at dawn', 8)                   # 65-72
NB = len(gpcore.BARS); assert NB == 72
INTRO, HK1, V1, HK2, V2, BRK, HK3, OUTRO = SEC.values()

fg = TrackBuilder(STD, 'Clean Funk Guitar')
cl = TrackBuilder(STD, 'Clavinet')
br = TrackBuilder(STD, 'Synth Brass Hook')
ba = TrackBuilder(BASSN, 'Slap Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

bh = Hand(ba, 0, 12, 3)
ch_h = Hand(cl, 0, 14, 5)
br_h = Hand(br, 5, 15, 8)
V  = Voice(vo, Hand(vo, 0, 14, 5))

# High-register funk guitar shapes (strings 1-4, frets 5-10, all >= G3=55, zero internal semitones)
FG_SH = {
    'Cm7':    fg.shape([8, 8, 8, 8, 'x', 'x']),    # Bb3 Eb4 G4 C5
    'F9':     fg.shape([8, 8, 8, 7, 'x', 'x']),    # A3 Eb4 G4 C5 (Dorian IV9!)
    'Bb6':    fg.shape([6, 6, 7, 5, 'x', 'x']),    # G3 D4 F4 Bb4
    'G7sus4': fg.shape([8, 6, 7, 5, 'x', 'x']),    # G3 D4 F4 C5
    'Gm7':    fg.shape([6, 8, 7, 5, 'x', 'x']),    # G3 D4 G4 Bb4 -> avoid unison G3/G4 ok (octave!)
    'Eb':     fg.shape([6, 8, 8, 8, 'x', 'x']),    # Bb3 Eb4 G4 Bb4
    'Dm7':    fg.shape([10, 10, 10, 10, 'x', 'x']),# C4 F4 A4 D5
}

# Clavinet comp voicings (safe chord tones, frets 3-8)
CL_SH = {
    'Cm7':    cl.shape(['x', 4, 5, 5, 3, 'x']),    # C3 G3 C4 Eb4
    'F9':     cl.shape(['x', 4, 5, 3, 'x', 5]),    # A2 F3 C4 Eb4
    'Bb6':    cl.shape(['x', 6, 7, 5, 5, 'x']),    # D3 G3 D4 F4
    'G7sus4': cl.shape(['x', 6, 5, 5, 5, 'x']),    # D3 G3 C4 F4
    'Gm7':    cl.shape(['x', 6, 7, 5, 'x', 3]),    # G2 G3 D4 F4
    'Eb':     cl.shape(['x', 4, 3, 5, 6, 'x']),    # Eb3 G3 Bb3 Eb4
    'Dm7':    cl.shape(['x', 6, 5, 7, 5, 'x']),    # D3 A3 C4 F4
}

# Harmony table
H = {}
def set_prog(start, chords):
    for i, ch in enumerate(chords):
        H[start + i] = [(0, ch)]

set_prog(INTRO, ['Cm7', 'F9', 'Cm7', 'G7sus4'])
hk_8  = ['Cm7', 'F9', 'Bb6', 'G7sus4', 'Cm7', 'F9', 'Eb', 'G7sus4']
set_prog(HK1, hk_8)
v_12  = ['Cm7', 'F9', 'Cm7', 'F9', 'Bb6', 'G7sus4', 'Cm7', 'F9', 'Eb', 'Dm7', 'Gm7', 'G7sus4']
set_prog(V1, v_12)
set_prog(HK2, hk_8)
set_prog(V2, v_12)
set_prog(BRK, ['Cm7', 'F9', 'Cm7', 'F9', 'Bb6', 'Dm7', 'Gm7', 'G7sus4'])
set_prog(HK3, hk_8 + ['Cm7', 'F9', 'Bb6', 'G7sus4'])
set_prog(OUTRO, ['Cm7', 'F9', 'Bb6', 'G7sus4', 'Cm7', 'F9', 'Cm7', 'Cm7'])

# ---------------- Clean Funk Guitar: 16th-note permutations + dead-note scratches + double tresillo ----------------
# Three loudness levels: 111 (accent chank), 79 (medium), 47 (ghost scratch)
# Double tresillo (3+3+3+3+4): accents at slots 0, 3, 6, 9, 12!
PAT_TRESILLO = [
    (0, 1, 111, False, True),  (1, 1, 47, True, False),  (2, 1, 47, True, False),
    (3, 1, 111, False, True),  (4, 1, 47, True, False),  (5, 1, 47, True, False),
    (6, 1, 111, False, True),  (7, 1, 47, True, False),  (8, 1, 47, True, False),
    (9, 1, 111, False, True),  (10, 1, 47, True, False), (11, 1, 47, True, False),
    (12, 2, 111, False, True), (14, 1, 79, False, True), (15, 1, 47, True, False),
]

# Off-beat permutation cells (. e & a, 1 . & a, . e . a) with rests for bass fills!
PAT_F1 = [
    (1, 1, 79, False, True),   (2, 1, 111, False, True), (3, 1, 47, True, False),   # . e & a
    (5, 1, 47, True, False),   (6, 1, 111, False, True), (7, 1, 79, False, True),   # . e & a
    (10, 1, 111, False, True), (11, 1, 47, True, False),                            # rests at 8-9 for bass!
    (13, 1, 79, False, True),  (15, 1, 111, False, True),                           # . e . a
]
PAT_F2 = [
    (0, 1, 111, False, True),  (2, 1, 79, False, True),  (3, 1, 47, True, False),   # 1 . & a
    (5, 1, 79, False, True),   (7, 1, 111, False, True),                            # . e . a
    (10, 1, 111, False, True), (11, 1, 79, False, True),                            # rests at 8-9 for bass!
    (12, 1, 47, True, False),  (14, 1, 111, False, True),
]
PAT_SPARSE = [
    (2, 1, 111, False, True),  (3, 1, 47, True, False),
    (10, 1, 111, False, True), (11, 1, 47, True, False),
]

def funk_bar(bar, pat):
    ch = H[bar][0][1]
    labeled = False
    for sl, ln, v, dead, stacc in pat:
        notes = [(s_, f, 'dead') for s_, f, _ in FG_SH[ch]] if dead else FG_SH[ch]
        txt = ch if (not dead and not labeled) else None
        if txt: labeled = True
        cput(fg, bar, sl, ln, notes, vel=v, text=txt, stacc=stacc, accent=(v >= 111))

for b in range(1, NB + 1):
    if b == NB:
        cput(fg, b, 0, 16, FG_SH['Cm7'], vel=111, text='Cm7', ring=True)
    elif (HK1 <= b < V1) or (HK2 <= b < V2) or (HK3 <= b < OUTRO):
        funk_bar(b, PAT_TRESILLO)
    elif BRK <= b < HK3:
        funk_bar(b, PAT_SPARSE)
    elif INTRO <= b < HK1:
        funk_bar(b, PAT_F2 if b % 2 == 1 else PAT_F1)
    elif V1 <= b < HK2:
        funk_bar(b, PAT_F1 if b % 2 == 1 else PAT_F2)
    elif V2 <= b < BRK:
        funk_bar(b, PAT_F2 if b % 2 == 1 else PAT_SPARSE)
    else:
        funk_bar(b, PAT_TRESILLO if b < OUTRO + 4 else PAT_F1)

# ---------------- Clavinet: funky off-beat stabs & counter-rhythm ----------------
for b in range(1, NB + 1):
    ch = H[b][0][1]
    if b == NB:
        cput(cl, b, 0, 16, CL_SH[ch], vel=95, ring=True)
    elif (HK1 <= b < V1) or (HK2 <= b < V2) or (HK3 <= b < OUTRO):
        # Double tresillo stabs locking with guitar
        for sl in (0, 6, 9, 12):
            cput(cl, b, sl, 1, CL_SH[ch], vel=(103 if sl in (0, 12) else 87), stacc=True)
    elif BRK <= b < HK3:
        for sl in (0, 6, 12):
            cput(cl, b, sl, 2, CL_SH[ch], vel=95, stacc=True)
    elif INTRO <= b < HK1:
        for sl in (0, 10):
            cput(cl, b, sl, 2, CL_SH[ch], vel=87, stacc=True)
    else:
        # Verse: sparse rhythmic stabs on beats 1 and 'and of 3'
        cput(cl, b, 0, 2, CL_SH[ch], vel=87, stacc=True)
        if b % 2 == 0:
            cput(cl, b, 10, 2, CL_SH[ch], vel=79, stacc=True)

# ---------------- Synth Brass Lead Hook (Intro, Hooks, Breakdown answers, Outro) ----------------
# Safe chord tones: Cm7(C,Eb,G,Bb), F9(F,A,C,Eb,G), Bb6(Bb,D,F,G), G7sus4(G,C,D,F), Eb(Eb,G,Bb), Dm7(D,F,A,C), Gm7(G,Bb,D,F)
play(br, br_h, INTRO + 2, 'C5:3 Eb5:3 G5:3 Bb4:3 C5:4', 103)
play(br, br_h, INTRO + 3, 'G4:3 C5:3 D5:3 F5:3 D5:4', 103)

def brass_hook(bar):
    play(br, br_h, bar,     'C5:3 Eb5:3 G5:3 Bb4:3 C5:4', 111)
    play(br, br_h, bar + 1, 'A4:3 C5:3 Eb5:3 C5:3 A4:4', 111)
    play(br, br_h, bar + 2, 'Bb4:3 D5:3 F5:3 D5:3 G4:4', 111)
    play(br, br_h, bar + 3, 'G4:3 C5:3 D5:3 C5:3 G4:4', 111)
    play(br, br_h, bar + 4, 'C5:3 G5:3 Eb5:3 C5:3 Bb4:4', 111)
    play(br, br_h, bar + 5, 'A4:3 C5:3 G5:3 Eb5:3 C5:4', 111)
    play(br, br_h, bar + 6, 'Eb5:3 G5:3 Bb4:3 G5:3 Eb5:4', 111)
    play(br, br_h, bar + 7, 'D5:3 C5:3 G4:3 C5:3 D5:4', 111)

brass_hook(HK1)
brass_hook(HK2)
brass_hook(HK3)
play(br, br_h, HK3 + 8,  'C5:3 Eb5:3 G5:3 Bb4:3 C5:4', 111)
play(br, br_h, HK3 + 9,  'A4:3 C5:3 Eb5:3 G5:3 C5:4', 111)
play(br, br_h, HK3 + 10, 'Bb4:3 D5:3 F5:3 G5:3 F5:4', 111)
play(br, br_h, HK3 + 11, 'G4:3 C5:3 D5:3 F5:3 G5:4', 111)

# Breakdown brass call-and-response punches
play(br, br_h, BRK + 1, 'r:8 A4:2 C5:2 Eb5:4', 103)
play(br, br_h, BRK + 3, 'r:8 A4:2 C5:2 G5:4', 103)
play(br, br_h, BRK + 5, 'r:8 D5:2 F5:2 A4:4', 103)
play(br, br_h, BRK + 7, 'r:8 G4:2 C5:2 D5:4', 103)

# Outro brass ride-out
play(br, br_h, OUTRO,     'C5:3 Eb5:3 G5:3 Bb4:3 C5:4', 103)
play(br, br_h, OUTRO + 1, 'A4:3 C5:3 Eb5:3 C5:3 A4:4', 103)
play(br, br_h, OUTRO + 2, 'Bb4:3 D5:3 F5:3 D5:3 G4:4', 103)
play(br, br_h, OUTRO + 3, 'G4:3 C5:3 D5:3 C5:3 G4:4', 103)
play(br, br_h, OUTRO + 7, 'C5:16', 103)

# ---------------- Vocal Rap Melody & Original Lyrics (Magician Kiko on the Zagreb-Split night train) ----------------
# Hook (double tresillo punchy chant)
def sing_hook(bar, extra4=False):
    vsing(V, bar,     'C4:3 Eb4:3 G4:3 Bb4:3 G4:4', 'Night train roll-ing south')
    vsing(V, bar + 1, 'A4:3 G4:3 F4:3 Eb4:3 C4:4', 'brass coins in his sleeve')
    vsing(V, bar + 2, 'Bb4:3 F4:3 D4:3 F4:3 G4:4', 'Ki-ko deals a smile')
    vsing(V, bar + 3, 'G4:3 C4:3 D4:3 C4:3 r:4', 'watch and be-lieve')
    vsing(V, bar + 4, 'C4:3 G4:3 Eb4:3 C4:3 Bb4:4', 'Za-greb fades be-hind')
    vsing(V, bar + 5, 'A4:3 C5:3 G4:3 F4:3 Eb4:4', 'slee-pers wake to see')
    vsing(V, bar + 6, 'Eb4:3 G4:3 Bb4:3 G4:3 Eb4:4', 'gold shine on the glass')
    vsing(V, bar + 7, 'D4:3 C4:3 G4:3 r:7', 'bound for Split')
    if extra4:
        vsing(V, bar + 8,  'C4:3 Eb4:3 G4:3 Bb4:3 C5:4', 'Sun-rise hits the sea')
        vsing(V, bar + 9,  'A4:3 G4:3 F4:3 Eb4:3 C4:4', 'tick-et paid in awe')
        vsing(V, bar + 10, 'Bb4:3 F4:3 D4:3 F4:3 G4:4', 'ma-gic on the rails')
        vsing(V, bar + 11, 'G4:3 C4:3 D4:3 r:7', 'one more trick')

sing_hook(HK1)

# Verse 1 (13-24): crisp 16th-note boom-bap funk rap flow
vsing(V, V1,      'C4:2 Eb4:1 G4:1 Bb4:2 G4:2 Eb4:4 r:4', 'Vel-vet bag of brass coins')
vsing(V, V1 + 1,  'F4:2 A4:1 G4:1 F4:2 Eb4:2 C4:4 r:4', 'in his worn coat pock-et')
vsing(V, V1 + 2,  'C4:2 Eb4:1 G4:1 C5:2 Bb4:2 G4:4 r:4', 'plat-form nine is freez-ing')
vsing(V, V1 + 3,  'A4:2 G4:2 F4:4 r:8', 'missed the booth')
vsing(V, V1 + 4,  'Bb4:2 F4:1 D4:1 F4:2 G4:2 F4:4 r:4', 'Jumps in car B qui-et')
vsing(V, V1 + 5,  'G4:2 C4:1 D4:1 F4:2 D4:2 C4:4 r:4', 'while the whis-tle ech-oes')
vsing(V, V1 + 6,  'C4:2 Eb4:1 G4:1 Bb4:2 G4:2 Eb4:4 r:4', 'four wide-a-wake strang-ers')
vsing(V, V1 + 7,  'F4:2 A4:2 G4:4 r:8', 'watch his hands')
vsing(V, V1 + 8,  'Eb4:2 G4:1 Bb4:1 G4:2 Eb4:2 G4:4 r:4', 'Ki-ko spins a half crown')
vsing(V, V1 + 9,  'D4:2 F4:1 A4:1 F4:2 D4:2 C4:4 r:4', 'right be-hind a childs ear')
vsing(V, V1 + 10, 'G4:2 Bb4:1 D4:1 F4:2 D4:2 Bb4:4 r:4', 'laugh-ter fills the cab-in')
vsing(V, V1 + 11, 'G4:2 C4:2 D4:4 r:8', 'past the hills')

sing_hook(HK2)

# Verse 2 (33-44): Slow Triplets (8th-note triplets 'e3') rap flow for rhythmic contrast!
vsing(V, V2,      'C4:e3 Eb4:e3 G4:e3 Bb4:e3 G4:e3 Eb4:e3 r:8', 'Con-duc-tor knocks the door')
vsing(V, V2 + 1,  'F4:e3 A4:e3 G4:e3 F4:e3 Eb4:e3 C4:e3 r:8', 'asks for his pa-per stub')
vsing(V, V2 + 2,  'C4:e3 Eb4:e3 G4:e3 C5:e3 Bb4:e3 G4:e3 r:8', 'Ki-ko shows emp-ty palms')
vsing(V, V2 + 3,  'A4:e3 G4:e3 F4:e3 r:12', 'smiles real slow')
vsing(V, V2 + 4,  'Bb4:e3 F4:e3 D4:e3 F4:e3 G4:e3 F4:e3 r:8', 'Pulls silk from his wool cap')
vsing(V, V2 + 5,  'G4:e3 C4:e3 D4:e3 F4:e3 D4:e3 C4:e3 r:8', 'turns a match to a rose')
vsing(V, V2 + 6,  'C4:e3 Eb4:e3 G4:e3 Bb4:e3 G4:e3 Eb4:e3 r:8', 'old man laughs through his beard')
vsing(V, V2 + 7,  'F4:e3 A4:e3 G4:e3 r:12', 'waves him on')
vsing(V, V2 + 8,  'Eb4:e3 G4:e3 Bb4:e3 G4:e3 Eb4:e3 G4:e3 r:8', 'All night through Li-ka snow')
vsing(V, V2 + 9,  'D4:e3 F4:e3 A4:e3 F4:e3 D4:e3 C4:e3 r:8', 'cards and jokes pass the time')
vsing(V, V2 + 10, 'G4:e3 Bb4:e3 D4:e3 F4:e3 D4:e3 Bb4:e3 r:8', 'no one sleeps til the coast')
vsing(V, V2 + 11, 'G4:e3 C4:e3 D4:e3 r:12', 'turns to gold')

# Breakdown (45-52): triplet storytelling over sparse bass + Clav
vsing(V, BRK,     'C4:e3 Eb4:e3 G4:e3 Bb4:e3 G4:e3 Eb4:e3 r:8', 'Three brass coins on the sill')
vsing(V, BRK + 2, 'C4:e3 G4:e3 Eb4:e3 C4:e3 Bb4:e3 G4:e3 r:8', 'blink once and sil-ver flies')
vsing(V, BRK + 4, 'Bb4:e3 F4:e3 D4:e3 F4:e3 G4:e3 F4:e3 r:8', 'lands right in steam-ing tea')
vsing(V, BRK + 6, 'G4:e3 Bb4:e3 D4:e3 F4:e3 D4:e3 Bb4:e3 r:8', 'har-bour bells wake the dawn')

sing_hook(HK3, extra4=True)

# ---------------- Slap Bass: anchors beat 1, drops pushes & approach notes into guitar rests ----------------
# Lowest guitar note is G3 (55); bass stays E1..D2 (28..38) -> always >= 17 semitones below guitar!
ROOT  = {'Cm7': 'C2', 'F9': 'F1', 'Bb6': 'Bb1', 'G7sus4': 'G1', 'Gm7': 'G1', 'Eb': 'Eb2', 'Dm7': 'D2'}
FIFTH = {'Cm7': 'G1', 'F9': 'C2', 'Bb6': 'F1',  'G7sus4': 'D2', 'Gm7': 'D2', 'Eb': 'Bb1', 'Dm7': 'A1'}
FLAT7 = {'Cm7': 'Bb1','F9': 'Eb2','Bb6': 'G1',  'G7sus4': 'F1', 'Gm7': 'F1', 'Eb': 'G1',  'Dm7': 'C2'}
# Safe diatonic approach note leading into next bar's root (avoiding semitone rubs with current bar's chord!)
def safe_push(ch, nxt_ch):
    # Pick a chord tone of ch that leads smoothly to nxt_ch root
    cands = [FLAT7[ch], FIFTH[ch], ROOT[ch]]
    tgt = N(ROOT[nxt_ch])
    return min(cands, key=lambda x: abs(N(x) - tgt))

for b in range(1, NB + 1):
    ch = H[b][0][1]
    nxt = H[b + 1][0][1] if b + 1 <= NB else 'Cm7'
    r0, f0, s0 = ROOT[ch], FIFTH[ch], FLAT7[ch]
    ap = safe_push(ch, nxt)
    if b == NB:
        play(ba, bh, b, 'C2:16', 111)
    elif (HK1 <= b < V1) or (HK2 <= b < V2) or (HK3 <= b < OUTRO):
        # Double tresillo funk bass: anchors beat 1, syncopated octave/fifth/flat7 pops
        play(ba, bh, b, f'{r0}:3 {r0}:3 {f0}:3 {s0}:3 {r0}:2 {ap}:2', 111)
    elif BRK <= b < HK3:
        # Breakdown: deep pocket bass with fills into guitar's wide rests (slots 4-9, 12-15)
        play(ba, bh, b, f'{r0}:4 {f0}:2 {s0}:2 {r0}:2 r:2 {f0}:2 {ap}:2', 111)
    elif V1 <= b < HK2 or V2 <= b < BRK:
        # Verse: anchors beat 1, drops funky pushes into guitar's slot 8-9 rest!
        if b % 2 == 1:
            play(ba, bh, b, f'{r0}:3 r:1 {f0}:2 r:2 {s0}:2 {f0}:2 {r0}:2 {ap}:2', 111)
        else:
            play(ba, bh, b, f'{r0}:4 r:2 {f0}:2 {r0}:1 {s0}:1 {f0}:2 {r0}:2 {ap}:2', 111)
    else:
        play(ba, bh, b, f'{r0}:3 r:1 {f0}:2 {s0}:2 {r0}:2 r:2 {f0}:2 {ap}:2', 111)

# ---------------- Drums: boom-bap funk-rap pocket + double tresillo + triplet fills ----------------
DR = Drums(Q); dh = make_dh(DR)
for b in range(1, NB + 1):
    b0 = BS(b)
    if b == NB:
        dh(b0, [K_, CRASH], 119)
        continue
    in_hook = (HK1 <= b < V1) or (HK2 <= b < V2) or (HK3 <= b < OUTRO)
    in_v2   = (V2 <= b < BRK)
    in_brk  = (BRK <= b < HK3)
    m = (b - 1) % 4

    if in_hook:
        # Double tresillo kick + crisp backbeat + handclap
        for sl in (0, 3, 6, 10, 14):
            dh(b0 + sl * S, K_, 119 if sl in (0, 6) else 103)
        dh(b0 + 4 * S, [SN, CLAP], 119)
        dh(b0 + 12 * S, [SN, CLAP], 119)
        if m in (1, 3): dh(b0 + 9 * S, SN, 63)
        for sl in range(0, 16, 2):
            dh(b0 + sl * S, OHAT if sl in (6, 14) else HAT, 95 if sl % 4 == 0 else 71)
        if m == 0: dh(b0, CRASH, 111)
        if m == 2: dh(b0 + 6 * S, COWB, 95)
    elif in_brk:
        # Half-stripped breakdown pocket with per-bar variation
        for sl in ([0, 7, 10] if m % 2 == 0 else [0, 6, 10, 14]):
            dh(b0 + sl * S, K_, 111)
        dh(b0 + 4 * S, SS if m < 2 else SN, 95)
        dh(b0 + 12 * S, SN, 111)
        if m == 3: dh(b0 + 9 * S, SN, 63)
        for sl in (0, 2, 4, 6, 8, 10, 12, 14):
            dh(b0 + sl * S, RIDE if b >= BRK + 4 else (OHAT if (sl == 14 and m % 2) else HAT), 79 if sl % 4 == 0 else 63)
    elif in_v2:
        # Boom-bap with occasional triplet hi-hat accent on beat 4
        for sl in ([0, 7, 10] if m % 2 == 0 else [0, 3, 7, 10, 14]):
            dh(b0 + sl * S, K_, 111)
        dh(b0 + 4 * S, SN, 111)
        dh(b0 + 12 * S, SN, 111)
        dh(b0 + 9 * S, SN, 63)
        for sl in range(0, 12, 2):
            dh(b0 + sl * S, HAT, 87 if sl % 4 == 0 else 63)
        if m == 3:
            # 8th-note triplet fill on beat 4!
            for k in range(3):
                dh(b0 + 3 * Q + k * 140, [SN if k == 0 else (T1 if k == 1 else T2)], 103)
        else:
            dh(b0 + 12 * S, HAT, 87); dh(b0 + 14 * S, OHAT, 87)
    else:
        # Verse 1 / Intro / Outro boom-bap funk pocket
        kicks = [0, 7, 10] if m == 0 else ([0, 3, 10, 14] if m == 1 else ([0, 6, 10] if m == 2 else [0, 3, 7, 10]))
        for sl in kicks:
            dh(b0 + sl * S, K_, 111)
        dh(b0 + 4 * S, SN, 111)
        dh(b0 + 12 * S, SN, 111)
        if m % 2 == 1: dh(b0 + 9 * S, SN, 63)
        for sl in range(0, 16, 2):
            dh(b0 + sl * S, OHAT if (sl == 14 and m == 3) else HAT, 87 if sl % 4 == 0 else 63)
        if b in (1, V1, OUTRO): dh(b0, CRASH, 111)

    # Extra turnaround fills at section ends
    if b in (4, HK1 + 7, V1 + 11, HK2 + 7, BRK + 7, HK3 + 11):
        dh(b0 + 13 * S, T1, 95); dh(b0 + 14 * S, T2, 103); dh(b0 + 15 * S, [T3, K_], 111)

DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Night Train to Split', TEMPO,
      [(fg, 27, 0, False, 0), (cl, 7, 1, False, 0), (br, 62, 2, False, 0),
       (ba, 36, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2, 3], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
