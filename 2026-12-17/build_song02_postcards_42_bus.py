"""Song 02 (2026-12-17): 'Postcards from the 42 Bus' - upbeat power-pop rock storytelling, 4/4 throughout, 136 BPM, 102 bars = 3:00.0.
A major (A B C# D E F# G#).
Acoustic Guitar in standard with CAPO 2 (open G, D, Em, C, Am7 shapes sound A, E, F#m, D, Bm7; top string carries a singable melody).
Electric Crunch Guitar, Finger Bass, Hammond Organ, Voice, Drums.
Story: Every Tuesday morning Sofia rides the 42 bus across town to visit her uncle, writing one postcard from what she sees out the window and slipping it under his door so he can still walk the city through her eyes.
Doc ideas:
- Sixteenth-Note Permutations sheet: jangly acoustic strums built from 16th-note permutation cells across beats ('D..u', 'D.u.', '.uDu', 'D.uu') with RRG L4-L8 down-up pendulum motion and L10 dead-note chucks.
- RRG L12/L18/L19: anticipation pushes on the '&' of 4 into the next bar's chord change; top notes of acoustic voicings carry a tune.
- Slow Triplets: quarter-note triplet singalong lift in the bridge.
- Bass: melodic power-pop line that drops short pushes/fills into guitar and vocal rests, plus a bass-led bridge turnaround."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, chord as cput, drow, S
from voicing import chord_notes

TEMPO = 136
SCALE = [9, 11, 1, 2, 4, 6, 8]                         # A B C# D E F# G#
STD = [64, 59, 55, 50, 45, 40]
BASSN = [43, 38, 33, 28]                               # 4-string standard bass (E1 A1 D2 G2)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '02_Postcards_from_the_42_Bus_power-pop-rock_A-major_capo2.gp5')

reset(); SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro: waiting at the curb', 8)                   # 1
sec('Verse 1: Tuesday morning on the 42', 16)          # 9
sec('Pre-chorus 1: the window frame', 8)               # 25
sec('Chorus 1: postcards from the 42', 16)             # 33
sec('Verse 2: bakery cat and neon sign', 16)           # 49
sec('Pre-chorus 2', 8)                                 # 65
sec('Bridge: every stop along the line', 10)           # 73
sec('Final chorus', 16)                                # 83
sec('Outro: slipped under his door', 4)                # 99
NB = len(gpcore.BARS); assert NB == 102
INTRO, V1, P1, C1, V2, P2, BRG, CF, OUTRO = SEC.values()

ac = TrackBuilder(STD, 'Acoustic Guitar (capo 2)')
el = TrackBuilder(STD, 'Electric Guitar (overdrive)')
ba = TrackBuilder(BASSN, 'Bass (finger)')
og = TrackBuilder(STD, 'Hammond Organ')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

bh = Hand(ba, 0, 12, 3)
eh = Hand(el, 2, 14, 5)
oh = Hand(og, 0, 15, 5)
V = Voice(vo, Hand(vo, 0, 14, 4))

# Acoustic Capo-2 shapes (high -> low string frets, sounding +2 semitones):
# A  (G shape):   A4 C#4 A3 E3 C#3 A2  -> top A4
# E  (D shape):   G#4 E4 B3 E3         -> top G#4
# Esus4 (Dsus4):  A4 E4 B3 E3          -> top A4
# F#m (Em shape): F#4 C#4 A3 F#3 C#3 F#2 -> top F#4
# D  (C shape):   F#4 D4 A3 F#3 D3     -> top F#4
# Dadd9 (Cadd9):  A4 E4 A3 F#3 D3      -> top A4
# Bm7 (Am7 shape):F#4 D4 A3 F#3 B2     -> top F#4
AC_SH = {
    'A':     ac.shape([3, 0, 0, 0, 2, 3]),
    'E':     ac.shape([2, 3, 2, 0, 'x', 'x']),
    'Esus4': ac.shape([3, 3, 2, 0, 'x', 'x']),
    'F#m':   ac.shape([0, 0, 0, 2, 2, 0]),
    'D':     ac.shape([0, 1, 0, 2, 3, 'x']),
    'Dadd9': ac.shape([3, 3, 0, 2, 3, 'x']),
    'Bm7':   ac.shape([0, 1, 0, 2, 0, 'x']),
}
AC_DEAD = [(s, f, 'dead') for s, f, _ in AC_SH['A']]

# Electric clean/crunch power/triad shapes (standard, no capo) - zero semitone rubs with acoustic
EL_SH = {
    'A':   el.shape(['x', 'x', 2, 2, 0, 'x']),         # A2 E3 A3
    'E':   el.shape(['x', 'x', 2, 2, 2, 0]),           # E2 B2 E3 B3? wait: string 3 fret 2 is A3! Fix: ['x','x','x',2,2,0] = E2 B2 E3!
    'F#m': el.shape(['x', 'x', 4, 4, 4, 2]),           # F#2 C#3 F#3 B3? wait: string 3 fret 4 is B3! Fix below!
    'D':   el.shape(['x', 'x', 2, 0, 'x', 'x']),       # D3 A3
    'Bm7': el.shape(['x', 'x', 4, 4, 2, 'x']),         # B2 F#3 B3
}
# Exact clean 3-note power chords (root, 5th, octave) on Electric so zero chord-tone rubs:
EL_SH = {
    'A':     el.shape(['x', 'x', 2, 2, 0, 'x']),       # A2 E3 A3
    'E':     el.shape(['x', 'x', 'x', 2, 2, 0]),       # E2 B2 E3
    'Esus4': el.shape(['x', 'x', 'x', 2, 2, 0]),       # E2 B2 E3
    'F#m':   el.shape(['x', 'x', 'x', 4, 4, 2]),       # F#2 C#3 F#3
    'D':     el.shape(['x', 'x', 7, 7, 5, 'x']),       # D3 A3 D4
    'Dadd9': el.shape(['x', 'x', 7, 7, 5, 'x']),       # D3 A3 D4
    'Bm7':   el.shape(['x', 'x', 4, 4, 2, 'x']),       # B2 F#3 B3
}

# Organ safe triad pads (no major-7th/semitone clashes with vocal or acoustic)
OG_VOI = {
    'A':     ['A3', 'C#4', 'E4'],
    'E':     ['B3', 'E4', 'G#4'],
    'Esus4': ['B3', 'E4', 'A4'],
    'F#m':   ['A3', 'C#4', 'F#4'],
    'D':     ['A3', 'D4', 'F#4'],
    'Dadd9': ['A3', 'D4', 'F#4'],
    'Bm7':   ['B3', 'D4', 'F#4'],
}

H = {}
def set_h(bar, ch): H[bar] = [(0, ch)]

# Acoustic 16th-note permutation strum patterns (16 slots per bar):
# 'X'=accent strum, 's'=soft strum, 'x'=dead chuck, '.'=rest, '-'=hold
PATS = {
    # Perm A: 16th-note permutations (1-note + 2-note + syncopated & of 2, 3, 4)
    'jangleA': 'X--s .x-s .s-s x-s.',
    'jangleB': 'X-s. x--s .s-x s-s.',
    'verseA':  'X--- x--s .s-- x---',
    'verseB':  'X--s x--- .s-s x---',
    'pre':     'X--s X--s X-s- x-s-',
    'chorusA': 'X--s x-s- X--s x-s-',
    'chorusB': 'X-s- x-s- X--s s-s-',
    'push':    'X--s x-s- X--- ..X-',
}

def strum_ac(bar, ch, pat_name, vel=103, label=True, nxt_ch=None):
    pat = PATS[pat_name].replace(' ', ''); assert len(pat) == 16, (pat_name, len(pat))
    set_h(bar, ch)
    b0 = BS(bar)
    ev = []
    for i, c in enumerate(pat):
        if c == '.': continue
        if c == '-':
            if ev and ev[-1][0] + ev[-1][1] == i: ev[-1][1] += 1
            continue
        ev.append([i, 1, c])
    for idx, (pos, ln, c) in enumerate(ev):
        use_ch = nxt_ch if (nxt_ch and pos >= 14) else ch
        if nxt_ch and pos >= 14:
            H[bar] = [(0, ch), (pos, nxt_ch)]
        if c == 'x':
            ac.put(b0 + pos * S, ln * S, AC_DEAD, 63, grid='straight')
        else:
            v = vel if c == 'X' else vel - 16
            e = ac.put(b0 + pos * S, ln * S, AC_SH[use_ch], v, grid='straight', ring=False)
            if label and idx == 0: e['text'] = use_ch

def el_chug(bar, ch, mode='chorus', vel=103):
    b0 = BS(bar); sh = EL_SH[ch]
    if mode == 'verse':
        for sl, ln, pm in [(0, 4, False), (8, 2, True), (10, 2, True)]:
            el.put(b0 + sl * S, ln * S, sh, vel - (16 if pm else 0), palm=pm, grid='straight')
    elif mode == 'pre':
        for sl in (0, 3, 6, 8, 12, 14):
            el.put(b0 + sl * S, 2 * S, sh, vel if sl in (0, 6, 12) else vel - 12, palm=(sl not in (0, 6, 12)), grid='straight')
    elif mode == 'chorus':
        for sl, ln in [(0, 4), (4, 2), (6, 2), (8, 4), (12, 2), (14, 2)]:
            el.put(b0 + sl * S, ln * S, sh, vel if sl in (0, 8) else vel - 12, ring=False, grid='straight')
    elif mode == 'stab':
        el.put(b0 + 0, 8 * S, sh, vel, ring=True, grid='straight')

def og_pad(bar, ch, vel=71, mode='whole'):
    notes = chord_notes(og, OG_VOI[ch], lo=0, hi=14)
    if mode == 'whole':
        cput(og, bar, 0, 14, notes, vel, ring=False)
    elif mode == 'half':
        cput(og, bar, 0, 6, notes, vel, ring=False)
        cput(og, bar, 8, 6, notes, vel - 8, ring=False)
    elif mode == 'sync':
        cput(og, bar, 0, 6, notes, vel, ring=False)
        cput(og, bar, 6, 4, notes, vel - 6, ring=False)
        cput(og, bar, 12, 2, notes, vel - 8, ring=False)

ROOT = {'A': 'A1', 'E': 'E1', 'Esus4': 'E1', 'F#m': 'F#1', 'D': 'D2', 'Dadd9': 'D2', 'Bm7': 'B1'}
FIFTH = {'A': 'E2', 'E': 'B1', 'Esus4': 'B1', 'F#m': 'C#2', 'D': 'A1', 'Dadd9': 'A1', 'Bm7': 'F#1'}
WALK = {
    ('A', 'E'): 'G#1', ('E', 'F#m'): 'F#1', ('F#m', 'D'): 'E1', ('D', 'A'): 'C#2',
    ('D', 'E'): 'D#2', # never use D# (outside A major) -> use E1 or C#2!
}
STEP = {
    ('A', 'E'): 'F#1', ('E', 'F#m'): 'E1', ('F#m', 'D'): 'C#2', ('D', 'A'): 'B1',
    ('Bm7', 'D'): 'C#2', ('D', 'E'): 'F#1', ('E', 'A'): 'G#1', ('A', 'Bm7'): 'A1',
    ('F#m', 'Bm7'): 'A1', ('E', 'Esus4'): 'B1', ('Esus4', 'A'): 'G#1', ('D', 'Bm7'): 'C#2',
    ('A', 'F#m'): 'G#1', ('F#m', 'E'): 'F#1', ('E', 'D'): 'C#2', ('Dadd9', 'A'): 'B1',
    ('Dadd9', 'E'): 'F#1', ('Bm7', 'E'): 'F#1', ('A', 'D'): 'C#2',
}

def bass_bar(bar, ch, nxt, mode='groove', vel=99):
    r, f = ROOT[ch], FIFTH[ch]
    ap = STEP.get((ch, nxt), f)
    if mode == 'intro':
        play(ba, bh, bar, f'{r}:6 {f}:2 {r}:4 {ap}:4', vel - 8)
    elif mode == 'verse':
        # Bouncy power-pop bass with short fill in guitar/vocal rests (beat 4)
        play(ba, bh, bar, f'{r}:4 r:2 {r}:2 {f}:4 {f}:2 {ap}:2', vel)
    elif mode == 'pre':
        play(ba, bh, bar, f'{r}:3 {r}:3 {f}:2 {r}:4 {f}:2 {ap}:2', vel + 4)
    elif mode == 'chorus':
        play(ba, bh, bar, f'{r}:4 {r}:2 {f}:2 {r}:2 {f}:2 {r}:2 {ap}:2', vel + 8)
    elif mode == 'half':
        play(ba, bh, bar, f'{r}:8 {f}:6 {ap}:2', vel)

# ================= Intro (1-8): A - E - F#m - D x2 =================
INTRO_CH = ['A', 'E', 'F#m', 'D', 'A', 'E', 'F#m', 'Dadd9']
for i, ch in enumerate(INTRO_CH):
    b = INTRO + i; nxt = INTRO_CH[(i + 1) % 8]
    strum_ac(b, ch, 'jangleA' if i % 2 == 0 else 'jangleB', vel=99)
    if i >= 2: og_pad(b, ch, vel=67, mode='whole')
    if i >= 4: bass_bar(b, ch, nxt, mode='intro')
    if i >= 6: el_chug(b, ch, mode='verse', vel=95)

# ================= Verse 1 (9-24): A - E - F#m - D x4 =================
V1_CH = ['A', 'E', 'F#m', 'D'] * 4
for i, ch in enumerate(V1_CH):
    b = V1 + i; nxt = V1_CH[i + 1] if i + 1 < 16 else 'Bm7'
    strum_ac(b, ch, 'verseA' if i % 2 == 0 else 'verseB', vel=95)
    bass_bar(b, ch, nxt, mode='verse')
    if i >= 8: el_chug(b, ch, mode='verse', vel=95)
    if i % 4 == 0: og_pad(b, ch, vel=63, mode='whole')

# Verse 1 lyrics (4-bar A B A C phrases with generous rests)
V1_LYR = [
    (0,  'C#4:2 E4:2 A4:4 E4:4 r:4', 'Tues-day morn-ing'),
    (1,  'G#4:2 E4:2 B4:4 G#4:4 r:4', 'for-ty two bus'),
    (2,  'F#4:2 E4:2 C#4:4 A3:4 r:4', 'cof-fee steam-ing'),
    (3,  'D4:2 F#4:2 A4:6 r:6', 'in my hand'),
    (4,  'C#4:2 E4:2 A4:4 E4:4 r:4', 'pen and card-board'),
    (5,  'G#4:2 E4:2 B4:4 G#4:4 r:4', 'on my knee now'),
    (6,  'F#4:2 E4:2 C#4:4 A3:4 r:4', 'writ-ing down the'),
    (7,  'D4:4 F#4:4 A4:4 r:4', 'old street band'),
    (8,  'A4:2 E4:2 C#4:4 E4:4 r:4', 'un-cle waits on'),
    (9,  'B4:2 G#4:2 E4:4 G#4:4 r:4', 'sev-enth sto-ry'),
    (10, 'A4:2 F#4:2 C#4:4 F#4:4 r:4', 'legs too stiff to'),
    (11, 'A4:4 F#4:4 D4:4 r:4', 'walk the square'),
    (12, 'C#4:2 E4:2 A4:4 E4:4 r:4', 'so I bring him'),
    (13, 'G#4:2 E4:2 B4:4 G#4:4 r:4', 'ev-ery cor-ner'),
    (14, 'F#4:2 C#4:2 A3:4 C#4:4 r:4', 'in blue ink from'),
    (15, 'D4:4 F#4:4 A4:4 r:4', 'here to there'),
]
for off, s, t in V1_LYR: vsing(V, V1 + off, s, t)

# ================= Pre-chorus 1 (25-32): Bm7 - D - E - Esus4 x2 =================
P_CH = ['Bm7', 'D', 'E', 'Esus4', 'Bm7', 'D', 'E', 'E']
for i, ch in enumerate(P_CH):
    b = P1 + i; nxt = P_CH[i + 1] if i + 1 < 8 else 'A'
    strum_ac(b, ch, 'push' if i in (3, 7) else 'pre', vel=103)
    el_chug(b, ch, mode='pre', vel=103)
    bass_bar(b, ch, nxt, mode='pre')
    og_pad(b, ch, vel=75, mode='half')

P1_LYR = [
    (0, 'F#4:4 D4:4 B3:4 D4:4', 'Red lights flash-ing'),
    (1, 'F#4:4 A4:4 F#4:4 r:4', 'in the rain'),
    (2, 'G#4:4 E4:4 B4:4 G#4:4', 'ev-ery stop has'),
    (3, 'A4:4 E4:4 E4:4 r:4', 'its own name'),
    (4, 'F#4:4 D4:4 B3:4 D4:4', 'slip the card right'),
    (5, 'F#4:4 A4:4 F#4:4 r:4', 'un-der wood'),
    (6, 'G#4:4 B4:4 G#4:4 E4:4', 'tell him how the'),
    (7, 'B4:4 G#4:4 E4:4 r:4', 'morn-ing stood'),
]
for off, s, t in P1_LYR: vsing(V, P1 + off, s, t)

# ================= Chorus helper (16 bars) =================
C_CH = ['A', 'E', 'F#m', 'D', 'Bm7', 'D', 'E', 'A', 'A', 'E', 'F#m', 'D', 'Bm7', 'E', 'A', 'A']
def build_chorus(start, line15='bring the ci-ty back', final=False):
    for i, ch in enumerate(C_CH):
        b = start + i; nxt = C_CH[i + 1] if i + 1 < 16 else 'A'
        strum_ac(b, ch, 'chorusA' if i % 2 == 0 else 'chorusB', vel=111)
        el_chug(b, ch, mode='chorus', vel=111)
        bass_bar(b, ch, nxt, mode='chorus')
        og_pad(b, ch, vel=79 if final else 71, mode='sync')
    LYR = [
        (0,  'A4:4 E4:4 C#4:4 E4:4', 'Post-cards from the'),
        (1,  'G#4:4 B4:4 G#4:4 r:4', 'for-ty two'),
        (2,  'F#4:4 C#4:4 A3:4 C#4:4', 'ev-ery street I'),
        (3,  'D4:4 F#4:4 A4:4 r:4', 'ride for you'),
        (4,  'F#4:4 D4:4 B3:4 D4:4', 'rain-drops on the'),
        (5,  'F#4:4 A4:4 F#4:4 r:4', 'win-dow pane'),
        (6,  'G#4:4 E4:4 B4:4 G#4:4', 'bring the ci-ty'),
        (7,  'A4:4 E4:4 A4:4 r:4', 'back a-gain'),
        (8,  'A4:4 E4:4 C#4:4 E4:4', 'Post-cards from the'),
        (9,  'G#4:4 B4:4 G#4:4 r:4', 'for-ty two'),
        (10, 'F#4:4 C#4:4 A3:4 C#4:4', 'ev-ery face in'),
        (11, 'D4:4 F#4:4 A4:4 r:4', 'morn-ing blue'),
        (12, 'F#4:4 D4:4 B3:4 D4:4', 'read the streets that'),
        (13, 'G#4:4 B4:4 G#4:4 E4:4', 'you used to know'),
        (14, 'A4:4 E4:4 C#4:4 E4:4', 'where the yel-low'),
        (15, 'A4:8 r:8', 'go' if not final else 'home'),
    ]
    # Make line 14-15 super natural:
    LYR[14] = (14, 'A4:4 E4:4 C#4:4 E4:4', 'all the pla-ces')
    LYR[15] = (15, 'A4:4 E4:4 r:8', 'we go' if not final else 'called home')
    for off, s, t in LYR: vsing(V, start + off, s, t)

build_chorus(C1, final=False)

# ================= Verse 2 (49-64) =================
for i, ch in enumerate(V1_CH):
    b = V2 + i; nxt = V1_CH[i + 1] if i + 1 < 16 else 'Bm7'
    strum_ac(b, ch, 'jangleB' if i % 2 == 0 else 'verseB', vel=99)
    bass_bar(b, ch, nxt, mode='verse')
    if i >= 4: el_chug(b, ch, mode='verse', vel=95)
    if i % 2 == 0: og_pad(b, ch, vel=63, mode='half')

V2_LYR = [
    (0,  'C#4:2 E4:2 A4:4 E4:4 r:4', 'Ba-ker-y cat'),
    (1,  'G#4:2 E4:2 B4:4 G#4:4 r:4', 'sleeps in the flour'),
    (2,  'F#4:2 E4:2 C#4:4 A3:4 r:4', 'bro-ken ne-on'),
    (3,  'D4:2 F#4:2 A4:6 r:6', 'on Third Lane'),
    (4,  'C#4:2 E4:2 A4:4 E4:4 r:4', 'two kids race their'),
    (5,  'G#4:2 E4:2 B4:4 G#4:4 r:4', 'pa-per sail-boats'),
    (6,  'F#4:2 E4:2 C#4:4 A3:4 r:4', 'down the gut-ter'),
    (7,  'D4:4 F#4:4 A4:4 r:4', 'in the rain'),
    (8,  'A4:2 E4:2 C#4:4 E4:4 r:4', 'he laughs hard when'),
    (9,  'B4:2 G#4:2 E4:4 G#4:4 r:4', 'he un-folds them'),
    (10, 'A4:2 F#4:2 C#4:4 F#4:4 r:4', 'pins each card up'),
    (11, 'A4:4 F#4:4 D4:4 r:4', 'by his bed'),
    (12, 'C#4:2 E4:2 A4:4 E4:4 r:4', 'says the whole town'),
    (13, 'G#4:2 E4:2 B4:4 G#4:4 r:4', 'still walks with him'),
    (14, 'F#4:2 C#4:2 A3:4 C#4:4 r:4', 'ev-ery word that'),
    (15, 'D4:4 F#4:4 A4:4 r:4', 'I have said'),
]
# Fix syllable counts on V2_LYR lines 0, 1, 3, 4:
V2_LYR[0] = (0, 'C#4:2 E4:2 A4:4 E4:4 r:4', 'Ba-ker-y cat')      # 4 syl -> 4 notes (ok)
V2_LYR[1] = (1, 'G#4:2 E4:2 B4:4 G#4:4 r:4', 'sleeps on the sill') # 4 syl -> 4 notes
V2_LYR[3] = (3, 'D4:4 F#4:4 A4:4 r:4', 'on Third Lane')            # 3 syl -> 3 notes
for off, s, t in V2_LYR: vsing(V, V2 + off, s, t)

# ================= Pre-chorus 2 (65-72) =================
for i, ch in enumerate(P_CH):
    b = P2 + i; nxt = P_CH[i + 1] if i + 1 < 8 else 'F#m'
    strum_ac(b, ch, 'push' if i in (3, 7) else 'pre', vel=107)
    el_chug(b, ch, mode='pre', vel=107)
    bass_bar(b, ch, nxt, mode='pre')
    og_pad(b, ch, vel=75, mode='half')

P2_LYR = [
    (0, 'F#4:4 D4:4 B3:4 D4:4', 'Bell rings once at'),
    (1, 'F#4:4 A4:4 F#4:4 r:4', 'Riv-er Gate'),
    (2, 'G#4:4 E4:4 B4:4 G#4:4', 'fold the cor-ner'),
    (3, 'A4:4 E4:4 E4:4 r:4', 'write the date'),
    (4, 'F#4:4 D4:4 B3:4 D4:4', 'climb the stairs and'),
    (5, 'F#4:4 A4:4 F#4:4 r:4', 'knock three times'),
    (6, 'G#4:4 B4:4 G#4:4 E4:4', 'hear the ket-tle'),
    (7, 'B4:4 G#4:4 E4:4 r:4', 'as it chimes'),
]
for off, s, t in P2_LYR: vsing(V, P2 + off, s, t)

# ================= Bridge (73-82, 10 bars): Slow Triplets + Bass-led turnaround =================
# Bars 73-78: F#m - D - A - E - F#m - D (quarter-note triplets in vocal + electric)
# Bars 79-82: Bass leads melodic turnaround over E - E - Bm7 - E while acoustic rests/stabs
BRG_CH = ['F#m', 'D', 'A', 'E', 'F#m', 'D', 'E', 'E', 'Bm7', 'E']
for i, ch in enumerate(BRG_CH):
    b = BRG + i; nxt = BRG_CH[i + 1] if i + 1 < 10 else 'A'
    set_h(b, ch)
    if i < 6:
        strum_ac(b, ch, 'verseA', vel=95)
        el_chug(b, ch, mode='stab', vel=103)
        og_pad(b, ch, vel=75, mode='whole')
        bass_bar(b, ch, nxt, mode='half')
    else:
        # Bass-led 4-bar bridge turnaround (guitar sparse stabs on beat 1 only)
        if i in (6, 8):
            cput(ac, b, 0, 4, AC_SH[ch], 95, text=ch, ring=True)
            og_pad(b, ch, vel=67, mode='whole')
        else:
            el_chug(b, ch, mode='stab', vel=95)

# Bass-led melodic turnaround (bars 79-82)
play(ba, bh, BRG + 6, 'E1:4 B1:2 E2:2 G#2:4 E2:4', 111)
play(ba, bh, BRG + 7, 'E1:4 G#1:2 B1:2 E2:4 B1:4', 111)
play(ba, bh, BRG + 8, 'B1:4 F#1:2 B1:2 D2:4 F#2:4', 111)
play(ba, bh, BRG + 9, 'E1:4 G#1:2 B1:2 E2:4 G#1:4', 111)

# Bridge vocal (quarter-note triplets!)
vsing(V, BRG,     'F#4:q3 A4:q3 C#4:q3 F#4:8', 'Ev-ery stop here')
vsing(V, BRG + 1, 'D4:q3 F#4:q3 A4:q3 F#4:8', 'keeps us a-live')
vsing(V, BRG + 2, 'A4:q3 E4:q3 C#4:q3 E4:8', 'ten more win-ters')
vsing(V, BRG + 3, 'G#4:q3 B4:q3 G#4:q3 E4:8', 'for-ty two bus')
vsing(V, BRG + 4, 'F#4:q3 A4:q3 C#4:q3 F#4:8', 'ev-ery card shines')
vsing(V, BRG + 5, 'D4:q3 F#4:q3 A4:q3 r:8', 'just for you')

# ================= Final Chorus (83-98) =================
build_chorus(CF, final=True)

# ================= Outro (99-102): A - E - D - A =================
OUT_CH = ['A', 'E', 'Dadd9', 'A']
for i, ch in enumerate(OUT_CH):
    b = OUTRO + i
    if i < 3:
        strum_ac(b, ch, 'jangleA' if i % 2 == 0 else 'jangleB', vel=95 - 8 * i)
        bass_bar(b, ch, OUT_CH[i + 1], mode='intro', vel=91 - 8 * i)
        og_pad(b, ch, vel=63, mode='whole')
    else:
        set_h(b, ch)
        cput(ac, b, 0, 16, AC_SH['A'], 95, text='A', ring=True)
        cput(og, b, 0, 16, chord_notes(og, OG_VOI['A'], lo=0, hi=14), 63, ring=True)
        play(ba, bh, b, 'A1:16', 87)

# ================= Drums: driving pop-rock with 16th-permutation kicks & fills =================
DR = Drums(Q); dh = make_dh(DR)
def dbar(bar, style='verse', crash=False, fill=0):
    if style == 'intro':
        drow(DR, bar, {K_: 'X..x....X.......', SN: '....o.......o...', HAT: 'x.o.x.o.x.o.x.o.'})
    elif style == 'verse':
        drow(DR, bar, {K_: 'X.....x.X..x....', SN: '....X.......X..g', HAT: 'x.o.x.o.x.o.x.o.'})
    elif style == 'verse2':
        drow(DR, bar, {K_: 'X..x....X....x..', SN: '....X..g....X...', HAT: 'x.o.x.o.x.o.x.o.'})
    elif style == 'pre':
        drow(DR, bar, {K_: 'X..x..X.X...X...', SN: '....X.......X...', OHAT: 'x...x...x...x...'})
    elif style == 'chorus':
        drow(DR, bar, {K_: 'X..x....X..x..x.' if bar % 2 == 0 else 'X.....x.X..x....', SN: '....X.......X...', RIDE: 'x.o.x.o.x.o.x.o.' if bar % 4 < 2 else 'x.o.x.o.x.o.x.x.'})
    elif style == 'bridge':
        drow(DR, bar, {K_: 'X.......X.......', SN: '........X.......', RIDE: 'x...o...x...o...'})
    elif style == 'trade':
        drow(DR, bar, {K_: 'X.....x.X.......', SS: '....o.......o...', HAT: 'x.o.x.o.x.o.x.o.'})
    if crash: dh(BS(bar), CRASH, 119)
    if fill == 1:
        b0 = BS(bar)
        for idx, g in enumerate([SN, T1, T2, T3]): dh(b0 + (12 + idx) * S, g, 103 + 6 * idx)
    elif fill == 2:
        b0 = BS(bar)
        for idx, g in enumerate([SN, SN, T1, T2]): dh(b0 + (12 + idx) * S, g, 95 + 8 * idx)
    elif fill == 3:
        b0 = BS(bar)
        for idx, g in enumerate([T1, T2, T3, SN]): dh(b0 + (12 + idx) * S, g, 103 + 6 * idx)

for i in range(4, 8): dbar(INTRO + i, 'intro', crash=(i == 4), fill=(1 if i == 7 else 0))
for i in range(16): dbar(V1 + i, 'verse' if i % 2 == 0 else 'verse2', crash=(i in (0, 8)), fill=(2 if i in (7, 15) else 0))
for i in range(8): dbar(P1 + i, 'pre', crash=(i in (0, 4)), fill=(1 if i == 7 else 0))
for i in range(16): dbar(C1 + i, 'chorus', crash=(i in (0, 8)), fill=(3 if i == 7 else (1 if i == 15 else 0)))
for i in range(16): dbar(V2 + i, 'verse2' if i % 2 == 0 else 'verse', crash=(i in (0, 8)), fill=(2 if i in (7, 15) else 0))
for i in range(8): dbar(P2 + i, 'pre', crash=(i in (0, 4)), fill=(3 if i == 7 else 0))
for i in range(10): dbar(BRG + i, 'bridge' if i < 6 else 'trade', crash=(i in (0, 6)), fill=(1 if i == 9 else 0))
for i in range(16): dbar(CF + i, 'chorus', crash=(i in (0, 8)), fill=(2 if i == 7 else (3 if i == 15 else 0)))
for i in range(3): dbar(OUTRO + i, 'intro', crash=(i == 0))
dh(BS(OUTRO + 3), [K_, CRASH], 111)

DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Postcards from the 42 Bus', TEMPO,
      [(ac, 25, 0, False, 2), (el, 29, 1, False, 0), (ba, 33, 2, False, 0),
       (og, 16, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=3, rhythm_tracks=[1, 2, 4], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
