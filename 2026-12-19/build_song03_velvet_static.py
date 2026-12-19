"""Song 03 (2026-12-19): 'Velvet Static on Channel Nine' - West-Coast G-funk / jazz-hop storytelling rap in A Dorian, 88 BPM, 66 bars (4/4) = 3:00.0.
Key: A Dorian (A B C D E F# G; F# is the Dorian 6th, heard in D9 = the Dorian IV9). Palette: Am7, D9, Gmaj7, Cmaj7, Em7, Bm7.
Tracks: Clean Electric Guitar (27, high-register chops frets 4-10), Rhodes (4), Synth Lead (80-ish whine, prog 81), Funk Bass (36), Voice (53), Drums.
Docs: Sixteenth-Note Permutations (permuted off-beat 16th chop cells + 16th rap cadence V1), Slow Triplets (8th-triplet flow V2,
quarter-triplet synth/vocal in Bridge/Outro), Polymeter (5-sixteenth Rhodes bell drifting over 4/4 bridge), Lizzio Real Rhythm
Guitar (dead-note scratches, tight stabs, 3 loudness levels 111/79/47).
Story: pirate-radio DJ Marco spins soul vinyl from a rooftop laundry shack on Channel 9; inspectors triangulate him in a thunderstorm,
the neighbourhood parks round the block with headlights on until he finishes the last side."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, CLAP, COWB, Q
from day15kit import spec, sing as vsing, play, chord as cput, drow, S

TEMPO = 88
SCALE = [9, 11, 0, 2, 4, 6, 7]          # A B C D E F# G (A Dorian)
STD   = [64, 59, 55, 50, 45, 40]
BASSN = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '03_Velvet_Static_on_Channel_Nine_g-funk-rap_A-dorian_standard.gp5')

reset(); SEC = {}
def sec(name, n):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter='4/4')

sec('Intro: rooftop laundry shack', 4)                     # 1-4
sec('Hook 1: velvet static (Channel Nine)', 8)              # 5-12
sec('Verse 1: wire on the pipe (16th cadence)', 12)         # 13-24
sec('Hook 2: velvet static', 8)                             # 25-32
sec('Verse 2: storm and inspectors (8th triplets)', 12)     # 33-44
sec('Bridge: bass trade + 5/16 Rhodes bells (q-triplets)', 8)  # 45-52
sec('Hook 3: headlights round the block', 8)                # 53-60
sec('Outro: last side spins (q-triplets)', 6)               # 61-66
NB = len(gpcore.BARS); assert NB == 66
INTRO, HK1, V1, HK2, V2, BRK, HK3, OUTRO = SEC.values()

fg = TrackBuilder(STD, 'Clean Electric Guitar')
rh = TrackBuilder(STD, 'Rhodes')
sl_ = TrackBuilder(STD, 'Synth Lead')
ba = TrackBuilder(BASSN, 'Funk Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

bh = Hand(ba, 0, 12, 3)
rh_h = Hand(rh, 0, 15, 5)
sl_h = Hand(sl_, 5, 15, 8)
V  = Voice(vo, Hand(vo, 0, 14, 5))

# High-register guitar shapes (strings 1-4), no half-step pairs between adjacent voices
FG_SH = {
    'Am7':   fg.shape([8, 8, 9, 7, 'x', 'x']),    # A3 E4 G4 C5
    'D9':    fg.shape([5, 5, 5, 4, 'x', 'x']),    # F#3 C4 E4 A4  (Dorian IV9, F# = Dorian 6th)
    'Gmaj7': fg.shape([7, 7, 7, 5, 'x', 'x']),    # G3 D4 F#4 B4  (maj7 a 9th apart, never adjacent)
    'Cmaj7': fg.shape([7, 8, 9, 10, 'x', 'x']),   # C4 E4 G4 B4
    'Em7':   fg.shape([10, 8, 9, 9, 'x', 'x']),   # B3 E4 G4 D5
    'Bm7':   fg.shape([7, 7, 7, 7, 'x', 'x']),    # A3 D4 F#4 B4
}
# Rhodes voicings: maj7 chords omit root/7th so no part ever sits a half step from the guitar's root+maj7
RH_V = {
    'Am7':   ['G3', 'C4', 'E4'],
    'D9':    ['F#3', 'C4', 'E4'],
    'Gmaj7': ['B3', 'D4'],
    'Cmaj7': ['E3', 'G3', 'E4'],
    'Em7':   ['G3', 'B3', 'D4'],
    'Bm7':   ['A3', 'D4', 'F#4'],
}
# Rhodes bell pool for the 5-sixteenth polymeter (high register, safe tones)
BELL = {'Am7': ['E5', 'C5', 'G4', 'A4'], 'D9': ['E5', 'A4', 'F#4', 'D5'], 'Cmaj7': ['E5', 'G4', 'D5', 'G5'],
        'Bm7': ['F#5', 'D5', 'A4', 'B4'], 'Em7': ['E5', 'B4', 'G4', 'D5'], 'Gmaj7': ['D5', 'B4', 'A4', 'D5']}

H = {}
def set_prog(start, chords):
    for i, ch in enumerate(chords):
        H[start + i] = [(0, ch)]

set_prog(INTRO, ['Am7', 'D9', 'Am7', 'D9'])
hk_8 = ['Am7', 'D9', 'Gmaj7', 'Em7', 'Am7', 'D9', 'Cmaj7', 'Bm7']
v_12 = ['Am7', 'D9', 'Am7', 'D9', 'Cmaj7', 'Bm7', 'Am7', 'D9', 'Gmaj7', 'Em7', 'Bm7', 'D9']
set_prog(HK1, hk_8); set_prog(V1, v_12); set_prog(HK2, hk_8); set_prog(V2, v_12)
set_prog(BRK, ['Am7', 'D9', 'Am7', 'D9', 'Cmaj7', 'Bm7', 'Em7', 'D9'])
set_prog(HK3, hk_8)
set_prog(OUTRO, ['Am7', 'D9', 'Gmaj7', 'Em7', 'Am7', 'Am7'])

# ---------------- Guitar: permuted off-beat 16th chops + dead-note scratches (3 loudness levels) ----------------
# (slot, len, vel, dead, staccato)
PAT_A = [(1, 1, 79, False, True), (2, 1, 111, False, True), (3, 1, 47, True, False),
         (6, 1, 111, False, True), (7, 1, 47, True, False),
         (10, 1, 111, False, True), (11, 1, 47, True, False),
         (13, 1, 79, False, True), (14, 1, 111, False, True)]                       # rests 4-5, 8-9, 15
PAT_B = [(0, 1, 47, True, False), (2, 1, 111, False, True), (3, 1, 79, False, True),
         (5, 1, 47, True, False), (6, 1, 111, False, True),
         (10, 1, 111, False, True), (12, 1, 47, True, False), (14, 1, 111, False, True), (15, 1, 79, False, True)]
PAT_C = [(2, 1, 111, False, True), (3, 1, 47, True, False), (6, 1, 79, False, True), (7, 1, 47, True, False),
         (10, 1, 111, False, True), (11, 1, 79, False, True), (14, 1, 111, False, True)]
PAT_SPARSE = [(2, 1, 111, False, True), (3, 1, 47, True, False), (10, 1, 111, False, True)]

def funk_bar(bar, pat):
    ch = H[bar][0][1]; labeled = False
    for sl, ln, v, dead, stacc in pat:
        notes = [(s_, f, 'dead') for s_, f, _ in FG_SH[ch]] if dead else FG_SH[ch]
        txt = ch if (not dead and not labeled) else None
        if txt: labeled = True
        cput(fg, bar, sl, ln, notes, vel=v, text=txt, stacc=stacc, accent=(v >= 111))

hooks = lambda b: (HK1 <= b < V1) or (HK2 <= b < V2) or (HK3 <= b < OUTRO)
for b in range(1, NB + 1):
    i = b - 1
    if b == NB:
        cput(fg, b, 0, 16, FG_SH['Am7'], vel=111, text='Am7', ring=True)
    elif BRK <= b < HK3:
        if (b - BRK) % 2 == 1: funk_bar(b, PAT_SPARSE)       # bass leads even bridge bars, guitar answers odd ones
        else: cput(fg, b, 0, 1, FG_SH[H[b][0][1]], vel=111, text=H[b][0][1], stacc=True)
    elif hooks(b):
        funk_bar(b, [PAT_A, PAT_B, PAT_A, PAT_C][i % 4])
    elif V1 <= b < HK2:
        funk_bar(b, [PAT_C, PAT_A, PAT_B][i % 3])             # permutation rotates every bar
    elif V2 <= b < BRK:
        funk_bar(b, [PAT_B, PAT_SPARSE][i % 2])
    else:
        funk_bar(b, [PAT_SPARSE, PAT_C][i % 2])

# ---------------- Rhodes: warm comp; Bridge = 5-sixteenth polymetric bell ostinato ----------------
def distinct(tb, names):
    used = set(); out = []
    for m in sorted(names, key=N, reverse=True):
        mm = N(m)
        cands = [(k + 1, mm - t) for k, t in enumerate(tb.tuning) if 0 <= mm - t <= 15 and (k + 1) not in used]
        s_, f = min(cands, key=lambda x: abs(x[1] - 5))
        used.add(s_); out.append((s_, f, 'normal'))
    return out
for b in range(1, NB + 1):
    ch = H[b][0][1]
    notes = distinct(rh, RH_V[ch])
    if b == NB:
        cput(rh, b, 0, 16, notes, vel=87, ring=True)
    elif BRK <= b < HK3:
        pass
    elif hooks(b):
        cput(rh, b, 0, 6, notes, vel=87, ring=True); cput(rh, b, 8, 4, notes, vel=71, ring=True)
    elif V2 <= b < BRK:
        cput(rh, b, 0, 4, notes, vel=79, ring=True); cput(rh, b, 12, 4, notes, vel=63, ring=True)
    else:
        cput(rh, b, 0, 8, notes, vel=79, ring=True)
k = 0
for p in range(0, 8 * 16, 5):                # 5-sixteenth cell drifting across 4/4: lands on a new 16th each bar
    b = BRK + p // 16; ch = H[b][0][1]
    if p % 16 > 14: continue
    rh.put(BS(b) + (p % 16) * S, 2 * S, [rh_h(BELL[ch][k % 4])], 95 if k % 4 == 0 else 71)
    k += 1

# ---------------- Synth Lead: high G-funk whine (safe chord tones only) ----------------
SLINE = {'Am7': 'A4:3 C5:3 E5:3 G4:3 A4:4', 'D9': 'F#4:3 A4:3 C5:3 E5:3 D5:4',
         'Gmaj7': 'B4:3 D5:3 A4:3 B4:3 D5:4', 'Em7': 'E5:3 D5:3 B4:3 G4:3 E4:4',
         'Cmaj7': 'E5:3 G4:3 D5:3 E5:3 G5:4', 'Bm7': 'D5:3 B4:3 F#4:3 A4:3 B4:4'}
SLINE2 = {'Am7': 'E5:4 r:2 C5:2 A4:6 r:2', 'D9': 'r:2 A4:2 C5:4 E5:6 r:2', 'Gmaj7': 'D5:6 B4:2 A4:6 r:2',
          'Em7': 'G4:4 B4:4 D5:6 r:2', 'Cmaj7': 'G5:6 E5:2 D5:6 r:2', 'Bm7': 'F#5:4 D5:4 B4:6 r:2'}
play(sl_, sl_h, INTRO + 2, SLINE2['Am7'], 95)
play(sl_, sl_h, INTRO + 3, SLINE2['D9'], 95)
for start, vel in ((HK1, 103), (HK2, 111), (HK3, 111)):
    for j in range(8):
        b = start + j; ch = H[b][0][1]
        play(sl_, sl_h, b, (SLINE if j % 2 == 0 else SLINE2)[ch], vel)
# Bridge: quarter-note-triplet synth answers on the guitar-answer bars
play(sl_, sl_h, BRK + 1, 'F#4:q3 A4:q3 C5:q3 A4:q3 E5:q3 D5:q3', 95)
play(sl_, sl_h, BRK + 3, 'A4:q3 C5:q3 E5:q3 D5:q3 A4:q3 F#4:q3', 95)
play(sl_, sl_h, BRK + 5, 'B4:q3 D5:q3 F#5:q3 D5:q3 B4:q3 A4:q3', 95)
play(sl_, sl_h, BRK + 7, 'E5:q3 D5:q3 A4:q3 F#4:q3 A4:q3 D5:q3', 95)
play(sl_, sl_h, OUTRO + 4, 'E5:q3 C5:q3 A4:q3 r:8', 87)
play(sl_, sl_h, OUTRO + 5, 'A4:16', 87)

# ---------------- Voice: rap verses + melodic hook (original lyrics) ----------------
def sing_hook(bar):
    vsing(V, bar,     'A3:3 C4:3 E4:3 G4:3 E4:4', 'Vel-vet stat-ic glow')
    vsing(V, bar + 1, 'F#4:3 A4:3 E4:3 D4:3 F#4:4', 'Chan-nel Nine to-night')
    vsing(V, bar + 2, 'B3:3 D4:3 B3:3 A3:3 B3:4', 'park the cars and wait')
    vsing(V, bar + 3, 'E4:3 G4:3 E4:3 r:7', 'head-lights on')
    vsing(V, bar + 4, 'A3:3 E4:3 G4:3 E4:3 C4:4', 'Mar-co spin the soul')
    vsing(V, bar + 5, 'D4:3 F#4:3 A4:3 F#4:3 E4:4', 'light the rain-y block')
    vsing(V, bar + 6, 'E4:3 G4:3 E4:3 D4:3 G4:4', 'one more side to play')
    vsing(V, bar + 7, 'D4:3 B3:3 F#4:3 r:7', 'on the air')

sing_hook(HK1)
# Verse 1: crisp 16th-note cadence (Sixteenth-Note Permutations: 1 e & a cells)
L = 'A3:2 C4:1 E4:1 G4:2 E4:2 C4:2 C4:2 r:4'
vsing(V, V1,      L, 'Up on the roof by the wash')
vsing(V, V1 + 1,  'D4:2 F#4:1 A4:1 F#4:2 E4:2 D4:2 D4:2 r:4', 'white sheets flap-ping like a cape')
vsing(V, V1 + 2,  'A3:2 C4:1 E4:1 A4:2 G4:2 E4:2 E4:2 r:4', 'Mar-cos got a crate of soul')
vsing(V, V1 + 3,  'A4:2 F#4:2 D4:4 r:8', 'spin-ning slow')
vsing(V, V1 + 4,  'E4:2 G4:1 E4:1 D4:2 E4:2 G4:2 G4:2 r:4', 'Wire an-ten-na on the pipe')
vsing(V, V1 + 5,  'D4:2 B3:1 A3:1 B3:2 D4:2 F#4:2 F#4:2 r:4', 'sol-der smoke and cold cof-fee')
vsing(V, V1 + 6,  L, 'nee-dle drops on sev-en inch')
vsing(V, V1 + 7,  'F#4:2 A4:2 E4:4 r:8', 'crack-le hiss')
vsing(V, V1 + 8,  'B3:2 D4:1 B3:1 A3:2 B3:2 D4:2 D4:2 r:4', 'Ra-di-os on win-dow sills')
vsing(V, V1 + 9,  'E4:2 G4:1 B3:1 D4:2 B3:2 E4:2 E4:2 r:4', 'night-shift cooks and lone-ly cabs')
vsing(V, V1 + 10, 'B3:2 D4:1 F#4:1 A4:2 F#4:2 D4:2 D4:2 r:4', 'Chan-nel Nine the hid-den door')
vsing(V, V1 + 11, 'D4:2 E4:2 F#4:4 r:8', 'turn it up')
sing_hook(HK2)
# Verse 2: 8th-note triplet flow (Slow Triplets)
vsing(V, V2,      'A3:e3 C4:e3 E4:e3 G4:e3 E4:e3 C4:e3 r:8', 'Storm clouds roll in from sea')
vsing(V, V2 + 1,  'D4:e3 F#4:e3 A4:e3 F#4:e3 E4:e3 D4:e3 r:8', 'in-spec-tors in grey vans')
vsing(V, V2 + 2,  'A3:e3 C4:e3 E4:e3 A4:e3 G4:e3 E4:e3 r:8', 'sweep-ing for the sig-nal')
vsing(V, V2 + 3,  'A4:e3 F#4:e3 D4:e3 r:12', 'clos-ing in')
vsing(V, V2 + 4,  'E4:e3 G4:e3 E4:e3 D4:e3 E4:e3 G4:e3 r:8', 'Mar-co hears the sir-ens')
vsing(V, V2 + 5,  'D4:e3 B3:e3 A3:e3 B3:e3 D4:e3 F#4:e3 r:8', 'flips the rec-ord o-ver')
vsing(V, V2 + 6,  'A3:e3 C4:e3 E4:e3 G4:e3 E4:e3 C4:e3 r:8', 'nee-dle rid-ing deep groove')
vsing(V, V2 + 7,  'F#4:e3 A4:e3 E4:e3 r:12', 'wont back down')
vsing(V, V2 + 8,  'B3:e3 D4:e3 B3:e3 A3:e3 B3:e3 D4:e3 r:8', 'ev-ery car ra-di-o')
vsing(V, V2 + 9,  'E4:e3 G4:e3 B3:e3 D4:e3 B3:e3 E4:e3 r:8', 'tun-ing in to Nine now')
vsing(V, V2 + 10, 'B3:e3 D4:e3 F#4:e3 A4:e3 F#4:e3 D4:e3 r:8', 'en-gines purr round the block')
vsing(V, V2 + 11, 'D4:e3 E4:e3 F#4:e3 r:12', 'lights stay on')
# Bridge: quarter-note triplets
vsing(V, BRK,     'E4:q3 G4:q3 A4:q3 G4:q3 E4:q3 C4:q3', 'head-lights shine through the rain')
vsing(V, BRK + 2, 'C4:q3 E4:q3 G4:q3 E4:q3 C4:q3 A3:q3', 'wip-ers keep-ing his time')
vsing(V, BRK + 4, 'E4:q3 G4:q3 E4:q3 D4:q3 E4:q3 G4:q3', 'van-ish in the al-ley')
vsing(V, BRK + 6, 'B3:q3 D4:q3 E4:q3 G4:q3 E4:q3 B3:q3', 'in-spec-tors walk a-way')
sing_hook(HK3)
vsing(V, OUTRO,     'A3:q3 C4:q3 E4:q3 r:8', 'last side spins')
vsing(V, OUTRO + 1, 'F#4:q3 E4:q3 D4:q3 r:8', 'nee-dle lifts')
vsing(V, OUTRO + 2, 'B3:q3 D4:q3 A3:q3 r:8', 'Chan-nel Nine')
vsing(V, OUTRO + 3, 'E4:q3 G4:q3 E4:q3 r:8', 'sign-ing off')

# ---------------- Funk Bass: beat-1 anchors, pushes + fills in guitar rests, bridge trade ----------------
# maj7 chords: bass takes the 5th (G/D, C/G) so it never sits a compound half step under the guitar's maj7
ROOT = {'Am7': 'A1', 'D9': 'D2', 'Gmaj7': 'D2', 'Cmaj7': 'G1', 'Em7': 'E1', 'Bm7': 'B1'}
FIF  = {'Am7': 'E2', 'D9': 'A1', 'Gmaj7': 'B1', 'Cmaj7': 'E2', 'Em7': 'B1', 'Bm7': 'F#1'}
COL  = {'Am7': 'G1', 'D9': 'C2', 'Gmaj7': 'B1', 'Cmaj7': 'G1', 'Em7': 'D2', 'Bm7': 'A1'}
def push(ch, nxt):
    tgt = N(ROOT[nxt]); return min([COL[ch], FIF[ch], ROOT[ch]], key=lambda x: abs(N(x) - tgt))
for b in range(1, NB + 1):
    ch = H[b][0][1]; nxt = H[b + 1][0][1] if b < NB else 'Am7'
    r0, f0, c0 = ROOT[ch], FIF[ch], COL[ch]; ap = push(ch, nxt)
    if b == NB:
        play(ba, bh, b, 'A1:16', 111)
    elif BRK <= b < HK3:
        if (b - BRK) % 2 == 0:   # bass leads: busy slap fill while guitar rests
            play(ba, bh, b, f'{r0}:2 {r0}:1 {f0}:1 {c0}:2 {r0}:2 {f0}:2 {c0}:1 {r0}:1 {f0}:2 {ap}:2', 111)
        else:
            play(ba, bh, b, f'{r0}:4 r:4 {f0}:4 r:2 {ap}:2', 103)
    elif hooks(b):
        play(ba, bh, b, f'{r0}:3 {r0}:1 r:2 {f0}:2 {c0}:2 {r0}:2 r:2 {ap}:2', 111)
    elif V1 <= b < HK2 or V2 <= b < BRK:
        if b % 2 == 1: play(ba, bh, b, f'{r0}:3 r:1 {f0}:2 r:2 {c0}:2 {f0}:2 {r0}:2 {ap}:2', 111)
        else:          play(ba, bh, b, f'{r0}:4 {f0}:1 {r0}:1 r:2 {c0}:1 {r0}:1 {f0}:2 {r0}:2 {ap}:2', 111)
    else:
        play(ba, bh, b, f'{r0}:6 r:2 {f0}:2 {c0}:2 {r0}:2 {ap}:2', 103)

# ---------------- Drums: laid-back G-funk pocket, varied kicks, triplet fills ----------------
DR = Drums(Q); dh = make_dh(DR)
KICKS = [[0, 7, 10], [0, 3, 10, 14], [0, 6, 10], [0, 3, 7, 10], [0, 10, 11], [0, 7, 9, 14]]
for b in range(1, NB + 1):
    b0 = BS(b); m = (b - 1) % 4; i = b - 1
    if b == NB:
        dh(b0, [K_, CRASH], 119); continue
    if BRK <= b < HK3:
        dh(b0, K_, 103)
        if (b - BRK) % 2 == 0: dh(b0 + 10 * S, K_, 95)
        dh(b0 + 12 * S, SS, 95)
        for sl in (0, 4, 8, 12): dh(b0 + sl * S, RIDE, 79)
        if (b - BRK) % 2 == 1:
            for kk in range(3): dh(b0 + 2 * Q + kk * 280, COWB, 71)   # quarter-triplet cowbell
        continue
    for sl in KICKS[(i * 5 + (2 if hooks(b) else 0)) % 6]:
        dh(b0 + sl * S, K_, 111)
    back = CLAP if hooks(b) else SN
    dh(b0 + 4 * S, back, 111); dh(b0 + 12 * S, back, 111)
    if m % 2 == 1: dh(b0 + 9 * S, SN, 55)
    if V2 <= b < BRK:
        for sl in range(0, 12, 2): dh(b0 + sl * S, HAT, 87 if sl % 4 == 0 else 63)
        if m == 3:
            for kk in range(3): dh(b0 + 3 * Q + kk * 140, [SN, T1, T2][kk], 103)
        else: dh(b0 + 12 * S, HAT, 87); dh(b0 + 14 * S, OHAT, 87)
    else:
        for sl in range(0, 16, 1 if hooks(b) and m == 2 else 2):
            dh(b0 + sl * S, OHAT if (sl == 14 and m == 3) else HAT, 87 if sl % 4 == 0 else 55)
    if b in (1, HK1, V1, HK2, V2, HK3, OUTRO): dh(b0, CRASH, 111)
    if b in (4, HK1 + 7, V1 + 11, HK2 + 7, HK3 + 7):
        dh(b0 + 13 * S, T1, 95); dh(b0 + 14 * S, T2, 103); dh(b0 + 15 * S, [T3, K_], 111)

DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Velvet Static on Channel Nine', TEMPO,
      [(fg, 27, 0, False, 0), (rh, 4, 1, False, 0), (sl_, 81, 2, False, 0),
       (ba, 36, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2, 3], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
