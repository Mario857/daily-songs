"""Song 03 (2026-12-17): 'Midnight Bodega Chess' - boom-bap / conscious rap groove, 4/4 throughout, 92 BPM, 69 bars = 3:00.0.
G natural minor / Aeolian (G A Bb C D Eb F).
Standard Clean Funk Guitar, Rhodes Electric Piano, 4-string Finger Bass, Voice (rap + sung hook), Drums.
Story: Two old rivals, Tarek the night-shift bodega owner and Devon the retired subway mechanic, play blitz chess on a milk crate under the neon awning; tonight Devon sacrifices his queen on move twelve and beats Tarek for the first time in six winters.
Doc ideas & Mario preferences:
- Sixteenth-Note Permutations: muted funk guitar chops ('1 e & a' permutations + RRG L10/L17 dead scratches) and syncopated boom-bap kick/ghost-snare grid.
- Slow Triplets: 8th-note triplet (e3) rap flow in Verse 2 + quarter-note triplet turnaround in the hook.
- Polymeter: 3-sixteenth Rhodes bell ostinato cycling across 4/4 bars in the bridge (3 against 16).
- Bass: bouncy boom-bap line dropping short fills/pushes into guitar rests + 4-bar Trade where bass leads and guitar answers."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, chord as cput, drow, S
from voicing import chord_notes

TEMPO = 92
SCALE = [7, 9, 10, 0, 2, 3, 5]                         # G A Bb C D Eb F
STD = [64, 59, 55, 50, 45, 40]
BASSN = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '03_Midnight_Bodega_Chess_boom-bap-rap_G-minor_standard.gp5')

reset(); SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro: neon awning at midnight', 4)               # 1
sec('Hook 1: milk crate throne', 8)                    # 5
sec('Verse 1: Tarek and Devon', 12)                    # 13
sec('Hook 2', 8)                                       # 25
sec('Verse 2: move twelve (triplet flow)', 12)         # 33
sec('Bridge: clock ticking (3-against-16)', 8)         # 45
sec('Trade: bass leads, guitar answers', 5)            # 53
sec('Final hook: checkmate on the curb', 8)            # 58
sec('Outro: folded board', 4)                          # 66
NB = len(gpcore.BARS); assert NB == 69
INTRO, H1, V1, H2, V2, BRG, TRADE, HF, OUTRO = SEC.values()

gt = TrackBuilder(STD, 'Clean Funk Guitar')
rh = TrackBuilder(STD, 'Rhodes Electric Piano')
ba = TrackBuilder(BASSN, 'Bass (finger)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

bh = Hand(ba, 0, 12, 3)
rh_h = Hand(rh, 0, 15, 5)
V = Voice(vo, Hand(vo, 0, 14, 4))

# Clean fretted jazz-funk guitar shapes (high -> low strings, zero open strings outside key)
GT_SH = {
    'Gm7': gt.shape([3, 3, 3, 5, 'x', 'x']),           # G3 Bb3 D4 G4
    'Eb6': gt.shape([3, 4, 3, 5, 'x', 'x']),           # G3 Bb3 Eb4 G4
    'Cm7': gt.shape([3, 4, 5, 5, 'x', 'x']),           # G3 C4 Eb4 G4
    'Dm7': gt.shape([5, 6, 5, 7, 'x', 'x']),           # A3 C4 F4 A4
    'F':   gt.shape([1, 1, 2, 3, 'x', 'x']),           # F3 A3 C4 F4
}
GT_DEAD = [(s, f, 'dead') for s, f, _ in GT_SH['Gm7']]

# Rhodes voicings (strictly chord-safe, no internal semitones)
RH_VOI = {
    'Gm7': ['G3', 'Bb3', 'D4', 'F4'],
    'Eb6': ['Eb3', 'G3', 'Bb3', 'C4'],
    'Cm7': ['G3', 'Bb3', 'C4', 'Eb4'],
    'Dm7': ['F3', 'A3', 'C4', 'D4'],
    'F':   ['F3', 'A3', 'C4'],
}

H = {}
def set_h(bar, ch): H[bar] = [(0, ch)]

# Funk guitar 16th-note permutation chop patterns (16 chars, no spaces)
CHOPS = {
    'hookA':  'X-..x.X...x.s...',
    'hookB':  '..X.x..s..x.X...',
    'v1A':    'X..x..s.x...s...',
    'v1B':    '..x.X..x..s...x.',
    'v2A':    'X...x.s...x..s..',
    'v2B':    '..X..x..s.x.....',
    'brg':    'X.......x...s...',
    'ans':    'X..s..X.x.s.....',
}

def funk_gt(bar, ch, pat_name, vel=99, label=True):
    pat = CHOPS[pat_name]; assert len(pat) == 16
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
        if c == 'x':
            gt.put(b0 + pos * S, ln * S, GT_DEAD, 63, grid='straight')
        else:
            v = vel if c == 'X' else vel - 16
            e = gt.put(b0 + pos * S, ln * S, GT_SH[ch], v, grid='straight')
            if label and idx == 0: e['text'] = ch

def rh_pad(bar, ch, vel=75, mode='hook'):
    notes = chord_notes(rh, RH_VOI[ch], lo=0, hi=14)
    if mode == 'whole':
        cput(rh, bar, 0, 14, notes, vel)
    elif mode == 'hook':
        cput(rh, bar, 0, 6, notes, vel)
        cput(rh, bar, 10, 4, notes, vel - 8)
    elif mode == 'sparse':
        cput(rh, bar, 0, 8, notes, vel - 4)

ROOT = {'Gm7': 'G1', 'Eb6': 'Eb2', 'Cm7': 'C2', 'Dm7': 'D2', 'F': 'F1'}
FIFTH = {'Gm7': 'D2', 'Eb6': 'Bb1', 'Cm7': 'G1', 'Dm7': 'A1', 'F': 'C2'}
STEP = {
    ('Gm7', 'Eb6'): 'F2', ('Eb6', 'Cm7'): 'D2', ('Cm7', 'Dm7'): 'C2', ('Dm7', 'Gm7'): 'F1',
    ('Eb6', 'F'): 'G1', ('F', 'Gm7'): 'F1', ('Dm7', 'Eb6'): 'D2', ('Gm7', 'Cm7'): 'Bb1',
    ('Cm7', 'F'): 'G1', ('F', 'Dm7'): 'C2', ('Gm7', 'Gm7'): 'F1',
}

def bass_bar(bar, ch, nxt, mode='hook', vel=103):
    r, f = ROOT[ch], FIFTH[ch]
    ap = STEP.get((ch, nxt), f)
    if mode == 'intro':
        play(ba, bh, bar, f'{r}:6 r:2 {f}:4 {ap}:2 r:2', vel - 8)
    elif mode == 'hook':
        # Boom-bap bounce: root on 1, syncopated push on & of 2, fifth + step fill in guitar's beat-4 rest
        play(ba, bh, bar, f'{r}:3 r:3 {r}:2 {f}:4 {f}:2 {ap}:2', vel)
    elif mode == 'v1':
        # Leaves space on guitar chops, drops short fills on slots 12-15
        play(ba, bh, bar, f'{r}:4 r:2 {f}:2 r:2 {r}:2 {f}:2 {ap}:2', vel)
    elif mode == 'v2':
        play(ba, bh, bar, f'{r}:6 {f}:2 r:2 {r}:2 {r}:2 {ap}:2', vel)
    elif mode == 'brg':
        play(ba, bh, bar, f'{r}:8 r:4 {f}:2 {ap}:2', vel - 4)

LOOP = ['Gm7', 'Eb6', 'Cm7', 'Dm7']

# ================= Intro (1-4) =================
for i, ch in enumerate(LOOP):
    b = INTRO + i; nxt = LOOP[(i + 1) % 4]
    set_h(b, ch)
    rh_pad(b, ch, vel=71, mode='whole' if i < 2 else 'hook')
    if i >= 2:
        funk_gt(b, ch, 'hookA' if i == 2 else 'hookB', vel=91)
        bass_bar(b, ch, nxt, mode='intro')

# ================= Hook helper (8 bars) =================
def build_hook(start, final=False):
    for i in range(8):
        ch = LOOP[i % 4]; nxt = LOOP[(i + 1) % 4]
        b = start + i
        funk_gt(b, ch, 'hookA' if i % 2 == 0 else 'hookB', vel=103)
        rh_pad(b, ch, vel=79 if final else 75, mode='hook')
        bass_bar(b, ch, nxt, mode='hook', vel=107)
    # Hook lyrics (sung/melodic with quarter-note triplet turnaround on bars 4 & 8)
    vsing(V, start,     'G4:2 Bb4:2 D5:4 Bb4:2 G4:2 r:4', 'Mid-night chess on a')
    vsing(V, start + 1, 'G4:4 Bb4:4 G4:4 r:4', 'milk crate throne')
    vsing(V, start + 2, 'G4:2 Bb4:2 C5:4 Bb4:2 G4:2 r:4', 'ne-on hums while the')
    vsing(V, start + 3, 'A4:q3 F4:q3 D4:q3 F4:4 r:4', 'whole block is home')
    vsing(V, start + 4, 'G4:2 Bb4:2 D5:4 Bb4:2 G4:2 r:4', 'clock ticks down make your')
    vsing(V, start + 5, 'G4:4 Bb4:4 C5:4 r:4', 'next move clean')
    vsing(V, start + 6, 'G4:2 C5:2 Eb5:4 Bb4:4 r:4', 'watch the old man')
    if not final:
        vsing(V, start + 7, 'A4:q3 F4:q3 D4:q3 r:8', 'trade his queen')
    else:
        vsing(V, start + 7, 'A4:q3 F4:q3 D4:q3 r:8', 'win the game')

build_hook(H1, final=False)

# ================= Verse 1 (13-24, 12 bars): 16th-grid boom-bap rap =================
for i in range(12):
    ch = LOOP[i % 4]; nxt = LOOP[(i + 1) % 4]
    b = V1 + i
    funk_gt(b, ch, 'v1A' if i % 2 == 0 else 'v1B', vel=95)
    if i % 2 == 0: rh_pad(b, ch, vel=67, mode='sparse')
    bass_bar(b, ch, nxt, mode='v1')

V1_LYR = [
    (0,  'G4:2 G4:2 Bb4:2 G4:2 D4:4 r:4', 'Ta-rek locks the cold'),
    (1,  'G4:2 Bb4:2 G4:2 Eb4:2 G4:4 r:4', 'door at twelve o clock'),
    (2,  'G4:2 G4:2 C4:2 Eb4:2 G4:4 r:4', 'sets the wood-en board'),
    (3,  'F4:2 A4:2 F4:2 D4:2 F4:4 r:4', 'right out on the block'),
    (4,  'G4:2 Bb4:2 D4:2 G4:2 Bb4:4 r:4', 'De-von rides the last'),
    (5,  'G4:2 Eb4:2 G4:2 Bb4:2 G4:4 r:4', 'train up from the yard'),
    (6,  'G4:2 C4:2 Eb4:2 G4:2 C4:4 r:4', 'six long win-ters now'),
    (7,  'A4:2 F4:2 D4:2 F4:2 A4:4 r:4', 'play-ing twice as hard'),
    (8,  'G4:2 G4:2 Bb4:2 D4:2 G4:4 r:4', 'cof-fee cups in steam'),
    (9,  'G4:2 Bb4:2 G4:2 Eb4:2 G4:4 r:4', 'neigh-bors gath-er round'),
    (10, 'G4:2 C4:2 Eb4:2 G4:2 Bb4:4 r:4', 'ev-ery pawn that drops'),
    (11, 'A4:2 F4:2 D4:2 F4:2 D4:4 r:4', 'makes a wood-en sound'),
]
for off, s, t in V1_LYR: vsing(V, V1 + off, s, t)

# ================= Hook 2 (25-32) =================
build_hook(H2, final=False)

# ================= Verse 2 (33-44, 12 bars): 8th-note triplet (e3) rap flow =================
for i in range(12):
    ch = LOOP[i % 4]; nxt = LOOP[(i + 1) % 4]
    b = V2 + i
    funk_gt(b, ch, 'v2A' if i % 2 == 0 else 'v2B', vel=95)
    if i % 4 in (0, 2): rh_pad(b, ch, vel=67, mode='sparse')
    bass_bar(b, ch, nxt, mode='v2')

V2_LYR = [
    (0,  'G4:e3 G4:e3 Bb4:e3 D4:e3 G4:e3 Bb4:e3 G4:4 r:4', 'Move twelve De-von takes a breath'),
    (1,  'G4:e3 G4:e3 Eb4:e3 G4:e3 Bb4:e3 G4:e3 Eb4:4 r:4', 'slides his queen right in the fire'),
    (2,  'G4:e3 C4:e3 Eb4:e3 G4:e3 C4:e3 Eb4:e3 G4:4 r:4', 'crowd gasps un-der yel-low bulbs'),
    (3,  'A4:e3 F4:e3 D4:e3 F4:e3 A4:e3 F4:e3 D4:4 r:4', 'clock ticks fast get-ting too close'),
    (4,  'G4:2 Bb4:2 D4:2 G4:2 Bb4:4 r:4', 'Ta-rek grabs the queen'),
    (5,  'G4:2 Eb4:2 G4:2 Bb4:2 G4:4 r:4', 'thinks the round is done'),
    (6,  'G4:e3 C4:e3 Eb4:e3 G4:e3 Bb4:e3 G4:e3 C4:4 r:4', 'dark knight leaps right o-ver pawns'),
    (7,  'A4:2 F4:2 D4:2 F4:2 A4:4 r:4', 'check-mate num-ber one'),
    (8,  'G4:e3 Bb4:e3 D4:e3 G4:e3 Bb4:e3 D4:e3 G4:4 r:4', 'Ta-rek leans back starts to laugh'),
    (9,  'G4:2 Bb4:2 G4:2 Eb4:2 G4:4 r:4', 'tips his wood-en king'),
    (10, 'G4:2 C4:2 Eb4:2 G4:2 Bb4:4 r:4', 'pours two fresh hot cups'),
    (11, 'A4:2 F4:2 D4:2 F4:2 D4:4 r:4', 'hear the whole block sing'),
]
for off, s, t in V2_LYR: vsing(V, V2 + off, s, t)

# ================= Bridge (45-52, 8 bars): Polymeter 3-sixteenth Rhodes bell ostinato =================
BRG_CH = ['Eb6', 'F', 'Gm7', 'Gm7', 'Eb6', 'F', 'Dm7', 'Dm7']
# Safe bell pitches per chord (strictly chord tones -> zero semitone rubs!)
BELLS = {
    'Eb6': ['G4', 'Bb4', 'C5'],
    'F':   ['F4', 'A4', 'C5'],
    'Gm7': ['G4', 'Bb4', 'D5'],
    'Dm7': ['F4', 'A4', 'D5'],
}
for i, ch in enumerate(BRG_CH):
    b = BRG + i; nxt = BRG_CH[i + 1] if i + 1 < 8 else 'Gm7'
    funk_gt(b, ch, 'brg', vel=87)
    bass_bar(b, ch, nxt, mode='brg')

# 3-sixteenth polymeter ostinato across the 8 bridge bars (128 sixteenths = 42 hits of 3 sixteenths + 2 rest)
t_abs = 0
j = 0
while t_abs + 3 <= 8 * 16:
    bi = t_abs // 16
    sl = t_abs % 16
    ch = BRG_CH[bi]
    p = BELLS[ch][j % 3]
    ln = min(2, 16 - sl)  # cut cleanly before barline if crossing chord change!
    cput(rh, BRG + bi, sl, ln, [rh_h(p)], 83 if j % 3 == 0 else 67)
    t_abs += 3; j += 1

vsing(V, BRG,     'G4:4 Bb4:4 C5:4 r:4', 'Six win-ters')
vsing(V, BRG + 1, 'A4:4 F4:4 C4:4 r:4', 'on this curb')
vsing(V, BRG + 2, 'G4:4 Bb4:4 D5:4 r:4', 'not one word')
vsing(V, BRG + 4, 'G4:4 Bb4:4 C5:4 r:4', 'one clean move')
vsing(V, BRG + 5, 'A4:4 F4:4 C4:4 r:4', 'stops the clock')
vsing(V, BRG + 6, 'D4:4 F4:4 A4:4 r:4', 'wins the block')

# ================= Trade (53-57, 5 bars): Bass leads (53, 55), Guitar answers (54, 56), Drum stop (57) =================
TR_CH = ['Gm7', 'Eb6', 'Cm7', 'Dm7', 'Dm7']
for i, ch in enumerate(TR_CH): set_h(TRADE + i, ch)
# Odd bars (53, 55): bass leads solo funk-pocket line
play(ba, bh, TRADE,     'G1:3 Bb1:1 D2:2 F2:2 G2:2 F2:2 D2:2 Bb1:2', 111)
play(ba, bh, TRADE + 2, 'C2:3 Eb2:1 G2:2 Bb1:2 C2:2 Bb1:2 G1:2 F1:2', 111)
# Even bars (54, 56): guitar answers with syncopated funk stabs + bass lays low root
funk_gt(TRADE + 1, 'Eb6', 'ans', vel=107)
play(ba, bh, TRADE + 1, 'Eb2:4 r:8 Bb1:2 C2:2', 95)
funk_gt(TRADE + 3, 'Dm7', 'ans', vel=107)
play(ba, bh, TRADE + 3, 'D2:4 r:8 A1:2 F1:2', 95)
# Bar 57: band hit on 1 + drum break into Final Hook
cput(gt, TRADE + 4, 0, 4, GT_SH['Dm7'], 107, text='Dm7')
cput(rh, TRADE + 4, 0, 4, chord_notes(rh, RH_VOI['Dm7'], lo=0, hi=14), 83)
play(ba, bh, TRADE + 4, 'D2:4 r:12', 107)

# ================= Final Hook (58-65) =================
build_hook(HF, final=True)

# ================= Outro (66-69) =================
for i, ch in enumerate(LOOP):
    b = OUTRO + i
    set_h(b, ch)
    if i < 3:
        rh_pad(b, ch, vel=71 - 6 * i, mode='whole')
        bass_bar(b, ch, LOOP[(i + 1) % 4], mode='intro', vel=87 - 6 * i)
        if i == 0: funk_gt(b, ch, 'brg', vel=83)
    else:
        cput(rh, b, 0, 16, chord_notes(rh, RH_VOI['Gm7'], lo=0, hi=14), 67, ring=True)
        cput(gt, b, 0, 16, GT_SH['Gm7'], 79, text='Gm7', ring=True)
        play(ba, bh, b, 'G1:16', 83)

# ================= Drums: dusty boom-bap with 16th ghost snares & fills =================
DR = Drums(Q); dh = make_dh(DR)
def bbar(bar, style='hook', crash=False, fill=0):
    if style == 'intro':
        drow(DR, bar, {K_: 'X.........x.....', SS: '....o.......o...', HAT: 'x.g.x.g.x.g.x.g.'})
    elif style == 'hook':
        drow(DR, bar, {K_: 'X..x....X.x.....' if bar % 2 == 0 else 'X.....x.X..x....',
                       SN: '....X..g....X...', HAT: 'x.o.x.g.x.o.x.g.'})
    elif style == 'v1':
        drow(DR, bar, {K_: 'X......x..X.....' if bar % 2 == 0 else 'X..x......X..x..',
                       SN: '....X.......X..g', HAT: 'x.g.x.o.x.g.x.o.'})
    elif style == 'v2':
        drow(DR, bar, {K_: 'X.....x.X.......' if bar % 2 == 0 else 'X..x....X....x..',
                       SN: '....X..g....X..g', HAT: 'x.g.x.g.x.o.x.g.'})
    elif style == 'brg':
        drow(DR, bar, {K_: 'X.........x.....', SS: '....o.......o...', RIDE: 'x...o...x...o...'})
    elif style == 'trade_b':
        drow(DR, bar, {K_: 'X.....x.X.......', SS: '....o.......o...', HAT: 'x.g.x.g.x.g.x.g.'})
    elif style == 'trade_g':
        drow(DR, bar, {K_: 'X..x..X.........', SN: '....X.......X...', OHAT: 'x...x...x...x...'})
    if crash: dh(BS(bar), CRASH, 111)
    if fill == 1:
        b0 = BS(bar)
        for idx, g in enumerate([SN, SN, T1, T2]): dh(b0 + (12 + idx) * S, g, 95 + 8 * idx)
    elif fill == 2:
        b0 = BS(bar)
        for idx, g in enumerate([T1, T2, T3, SN]): dh(b0 + (12 + idx) * S, g, 95 + 8 * idx)

for i in range(4): bbar(INTRO + i, 'intro', fill=(1 if i == 3 else 0))
for i in range(8): bbar(H1 + i, 'hook', crash=(i == 0), fill=(2 if i == 7 else 0))
for i in range(12): bbar(V1 + i, 'v1', crash=(i == 0), fill=(1 if i in (3, 7, 11) else 0))
for i in range(8): bbar(H2 + i, 'hook', crash=(i == 0), fill=(2 if i == 7 else 0))
for i in range(12): bbar(V2 + i, 'v2', crash=(i == 0), fill=(1 if i in (3, 7) else (2 if i == 11 else 0)))
for i in range(8): bbar(BRG + i, 'brg', crash=(i == 0), fill=(1 if i == 7 else 0))
bbar(TRADE,     'trade_b', crash=True)
bbar(TRADE + 1, 'trade_g')
bbar(TRADE + 2, 'trade_b')
bbar(TRADE + 3, 'trade_g')
# Bar 57 drum break
b0 = BS(TRADE + 4)
dh(b0, [K_, CRASH], 119)
for idx, g in enumerate([SN, T1, T2, T3, SN, K_]):
    dh(b0 + (8 + idx) * S, g, 99 + 4 * idx)

for i in range(8): bbar(HF + i, 'hook', crash=(i in (0, 4)), fill=(1 if i == 3 else (2 if i == 7 else 0)))
for i in range(3): bbar(OUTRO + i, 'intro', crash=(i == 0))
dh(BS(OUTRO + 3), [K_, CRASH], 95)

DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Midnight Bodega Chess', TEMPO,
      [(gt, 27, 0, False, 0), (rh, 4, 1, False, 0), (ba, 33, 2, False, 0),
       (vo, 53, 3, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(4, V.text()),
      extra_cfg=dict(bass_track=3, rhythm_tracks=[1, 2], drum_track=5, vocal=True))
print(SEC, 'syllables', V.count)
