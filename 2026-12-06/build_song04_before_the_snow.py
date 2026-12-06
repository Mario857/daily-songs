"""Song 04 (2026-12-06): 'Before the Snow' - cinematic folk-rock story piece in 12/8 (compound quadruple), D Mixolydian, DADGAD tuning, 90 BPM (quarter).
46 bars x 12/8 = 3:04.  A drover leads ninety sheep over a mountain pass to beat the first snow.
Storm section: 3-against-2 hemiola (three straight quarter notes across each pair of dotted-quarter pulses; Slow Triplets / Polymeter sheets)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
import songlib as L
from songlib import N, bs, blen, setH, line, drum, K, SN, SS, HH, HO, PH, CR, RD, T1, T2, T3, CB

TEMPO = 90
SCALE = [2, 4, 6, 7, 9, 11, 0]            # D E F# G A B C
DADGAD = [62, 57, 55, 50, 45, 38]         # D4 A3 G3 D3 A2 D2
BASS = [43, 38, 33, 28]
STD = [64, 59, 55, 50, 45, 40]
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '04_Before_the_Snow_cinematic-folk-rock_D-mixolydian_12-8_DADGAD.gp5')
reset()
FORM = [('Intro', 4, 'Intro (the pass motif)'), ('Verse 1', 8, 'Verse 1'), ('Chorus 1', 8, 'Chorus 1'), ('Verse 2', 8, 'Verse 2'),
        ('Storm', 8, 'Storm (3:2 hemiola)'), ('Chorus 2', 8, 'Final chorus'), ('Outro', 2, 'Outro')]
START = {}; b = 1
for key, n, title in FORM:
    bars(title, ['12/8'] * n); START[key] = b; b += n
NB = L.nbars(); assert NB == 46, NB
VERSE_H = ['D', 'C', 'G', 'D'] * 2
CHOR_H = ['G', 'D', 'C', 'D', 'G', 'Bm', 'C', 'D']
setH(START['Intro'], ['D', 'C', 'G', 'D']); setH(START['Verse 1'], VERSE_H); setH(START['Chorus 1'], CHOR_H)
setH(START['Verse 2'], VERSE_H); setH(START['Storm'], ['Em', 'C', 'G', 'D'] * 2); setH(START['Chorus 2'], CHOR_H)
setH(START['Outro'], ['D', 'D'])
assert len(L.H) == NB

ac = TrackBuilder(DADGAD, 'Acoustic Guitar (DADGAD)'); el = TrackBuilder(DADGAD, 'Electric Guitar (DADGAD)')
st = TrackBuilder(STD, 'Strings'); ba = TrackBuilder(BASS, 'Bass'); dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(STD, 'Voice'); ly = LyricPlacer(vo); ld = TrackBuilder(DADGAD, 'Lead Guitar (DADGAD)')

TONES = {'D': ['D3', 'A3', 'D4', 'F#4', 'A4'], 'C': ['C3', 'G3', 'C4', 'E4', 'G4'], 'G': ['G3', 'D4', 'G4', 'B4', 'B4'],
         'Em': ['E3', 'B3', 'E4', 'G4', 'B4'], 'Bm': ['B3', 'D4', 'F#4', 'B4', 'F#4']}
SHAPE_A = [0, 1, 2, 3, 2, 1, 0, 1, 2, 4, 3, 2]
SHAPE_B = [0, 2, 1, 3, 1, 2, 0, 2, 1, 4, 3, 1]
SHAPE_C = [0, 1, 3, 1, 2, 1, 0, 1, 4, 1, 3, 2]
def arp(tb, bar, shape, vel=MED, accent_vel=ACC):
    c = L.chord_at(bar, 0); T = TONES[c]
    seq = []
    for i, idx in enumerate(shape):
        fl = {'ring': True}
        if i == 0: fl['text'] = c
        seq.append((2 * i, 2, T[idx], fl | {'vel': accent_vel if i in (0, 3, 6, 9) else vel}))
    line(tb, bar, seq, vel, lo=0, hi=14)
PADS = {'D': ['D3', 'A3', 'D4', 'F#4'], 'C': ['C4', 'E4', 'G4'], 'G': ['B3', 'D4', 'G4'], 'Em': ['B3', 'E4', 'G4'], 'Bm': ['D4', 'F#4', 'B4']}
def pad(bar, vel=GHO + 16, offs=((0, 24),)):
    c = L.chord_at(bar, 0)
    line(st, bar, [(o, n, PADS[c]) for o, n in offs], vel, ring=True, lo=0, hi=14)
PWR = {'D': ['D3', 'A3', 'D4'], 'C': ['C3', 'G3', 'C4'], 'G': ['G3', 'D4', 'G4'], 'Em': ['E3', 'B3', 'E4'], 'Bm': ['B3', 'F#4', 'B4']}
def power(bar, offs, vel=ACC, **kw):
    c = L.chord_at(bar, 0)
    line(el, bar, [(o, n, PWR[c]) for o, n in offs], vel, lo=0, hi=14, **kw)
# motif: the pass (6+6+4+4+4 = a bar of 12/8): F# A D | C A   (C = the mixolydian b7)
MOT = [(0, 6, 'F#4'), (6, 6, 'A4'), (12, 4, 'D5'), (16, 4, 'C5'), (20, 4, 'A4')]
def motif(bar, tb=None, vel=MED, up=0):
    line(tb or ld, bar, [(o, n, N(p) + up) for o, n, p in MOT], vel, ring=True, lo=0, hi=14)

I, V1, C1, V2, SM, C2, OU = [START[k] for k in ('Intro', 'Verse 1', 'Chorus 1', 'Verse 2', 'Storm', 'Chorus 2', 'Outro')]
# ---- intro
for k in range(4):
    arp(ac, I + k, SHAPE_A, MED if k else GHO + 16)
motif(I)
line(ld, I + 1, [(0, 6, 'E4'), (6, 6, 'G4'), (12, 12, 'E4')], MED, ring=True, lo=0, hi=14)      # over C: its 3rd and 5th
line(ld, I + 2, [(0, 6, 'D4'), (6, 6, 'G4'), (12, 4, 'B4'), (16, 4, 'A4'), (20, 4, 'G4')], MED, ring=True, lo=0, hi=14)   # motif reshaped over G
line(ld, I + 3, [(0, 6, 'D5'), (6, 6, 'A4'), (12, 12, 'F#4')], MED, ring=True, lo=0, hi=14)
for k in (2, 3): pad(I + k, GHO)
# ---- verses
for v in (V1, V2):
    for k in range(8):
        arp(ac, v + k, SHAPE_B if k % 4 == 3 else SHAPE_A, MED - 0 if v == V2 else MED)
        pad(v + k, GHO if v == V1 else GHO + 16)
    if v == V2:
        for k in (1, 3, 5, 7): line(ld, v + k, [(18, 3, 'A4'), (21, 3, 'E4')], GHO + 32, ring=True, lo=0, hi=14)
# ---- choruses
for c_ in (C1, C2):
    for k in range(8):
        arp(ac, c_ + k, SHAPE_C if k % 2 else SHAPE_A, MED)
        pad(c_ + k, MED, ((0, 12), (12, 12)))
        power(c_ + k, [(0, 9), (12, 9)] if k % 4 != 3 else [(0, 9), (12, 6), (18, 6)], MED, ring=True)
# ---- storm: hemiola. strings + electric play 3 quarters over each pair of pulses; acoustic/bass keep the dotted-quarter pulse (first 4 bars)
for k in range(8):
    bar = SM + k
    arp(ac, bar, SHAPE_C, MED)
    pad(bar, MED + 0, tuple((o, 4) for o in (0, 4, 8, 12, 16, 20)))
    power(bar, [(o, 4) for o in (0, 4, 8, 12, 16, 20)] if k >= 4 else [(0, 4), (4, 4), (8, 4)], ACC if k >= 4 else MED, palm=(k < 4))
STORM_L = {'Em': [(0, 6, 'G4'), (6, 6, 'B4'), (12, 6, 'E4'), (18, 6, 'G4')], 'C': [(0, 6, 'G4'), (6, 6, 'E4'), (12, 6, 'G4'), (18, 6, 'C5')],
           'G': [(0, 6, 'D4'), (6, 6, 'G4'), (12, 6, 'B4'), (18, 6, 'D5')], 'D': [(0, 6, 'A4'), (6, 6, 'F#4'), (12, 6, 'A4'), (18, 6, 'D5')]}
for k in range(8):       # lead keeps the dotted-quarter pulse against the hemiola quarters
    bar = SM + k
    line(ld, bar, STORM_L[L.chord_at(bar, 0)], ACC if k >= 4 else MED, ring=True, lo=0, hi=14)
# ---- outro
arp(ac, OU, SHAPE_A, GHO + 16)
line(ac, OU + 1, [(0, 24, TONES['D'][0:1] + TONES['D'][1:3])], MED, ring=True, lo=0, hi=14)
pad(OU, MED, ((0, 24),)); pad(OU + 1, MED, ((0, 24),))
motif(OU, ld, MED)
line(ld, OU + 1, [(0, 24, 'D5')], MED, ring=True, lo=0, hi=14)

# ---- voice
def e8(pitches, positions, last_len):
    out = []
    for i, (p, e) in enumerate(zip(pitches, positions)):
        ln = (positions[i + 1] - e) if i + 1 < len(positions) else last_len
        out.append((N(p), ln * 2, e * 2))
    return out
VA = e8(['F#4', 'A4', 'A4', 'B4', 'A4', 'F#4', 'G4', 'E4', 'C4'], [0, 1, 3, 4, 6, 7, 12, 15, 18], 6)
VB = e8(['B4', 'B4', 'D5', 'B4', 'A4', 'F#4', 'D4'], [0, 1, 3, 4, 12, 14, 16], 8)
VA2 = e8(['F#4', 'A4', 'A4', 'B4', 'D5', 'A4', 'G4', 'E4', 'C4'], [0, 1, 3, 4, 6, 7, 12, 15, 18], 6)
VC = e8(['D5', 'B4', 'G4', 'B4', 'A4', 'F#4', 'D4'], [0, 1, 3, 4, 12, 14, 16], 8)
CA = e8(['B4', 'D5', 'D5', 'B4', 'A4', 'D5', 'D5', 'A4'], [0, 1, 3, 4, 12, 13, 15, 16], 8)
CB = e8(['G4', 'G4', 'E4', 'G4', 'A4', 'F#4', 'A4', 'D5', 'A4'], [0, 1, 3, 4, 12, 13, 15, 16, 18], 6)
CA3 = e8(['B4', 'D5', 'D5', 'B4', 'B4', 'D5', 'D5', 'B4'], [0, 1, 3, 4, 12, 13, 15, 16], 8)
CC = e8(['E4', 'G4', 'G4', 'E4', 'F#4', 'A4', 'A4', 'D4'], [0, 1, 3, 4, 12, 13, 15, 16], 8)
CC2 = e8(['E4', 'G4', 'G4', 'E4', 'F#4', 'A4', 'D5', 'A4'], [0, 1, 3, 4, 12, 13, 15, 16], 8)
V1T = ['Gray-ing sky o-ver the high stone pass', 'nine-ty sheep and my old dog', 'The wind comes down with the smell of snow', "and the gate's three days a-head"]
V2T = ['Thun-der rolls on the oth-er side now', 'lambs are cry-ing, I sing low', 'Ice on my beard and a sil-ver rope', 'leads us through the nar-row gap']
CT = ['Be-fore the snow, be-fore the snow', 'walk them all home by the lan-tern glow', 'Be-fore the snow, be-fore the snow', 'just one more mile and one more hill']
CT2 = CT[:3] + ["lights in the val-ley, doors swung wide"]
def sec(b0, specs, texts):
    for k, (s_, t) in enumerate(zip(specs, texts)): ly.sing(bs(b0 + 2 * k), s_, t)
sec(V1, [VA, VB, VA2, VC], V1T); sec(C1, [CA, CB, CA3, CC], CT)
sec(V2, [VA, VB, VA2, VC], V2T); sec(C2, [CA, CB, CA3, CC2], CT2)
ly.sing(bs(OU), e8(['A4', 'D5', 'D5', 'A4'], [0, 1, 3, 4], 18), 'Be-fore the snow')

# ---- bass: its own long-short line (never a copy of the arpeggio); hemiola quarters lead in the second half of the storm
def broot(bar): return L.nearest(L.chord_root_fifth(L.chord_at(bar, 0))[0], 28, 47, 36)
def push_to(bar):
    r = broot(bar); nc = L.chord_at(bar + 1, 0) if bar < NB else L.chord_at(bar, 0)
    if nc == L.chord_at(bar, 0): return r + 7
    nr = L.nearest(L.chord_root_fifth(nc)[0], 28, 47, r)
    c = [x for x in (nr - 2, nr - 1, nr + 2) if x % 12 in SCALE and 28 <= x <= 47]
    return c[0] if c else r + 7
def B(bar, o, n, m, v=MED): ba.put(bs(bar) + o, n, [L.place_near(ba, m, L.POS, 12)], v)
for k in range(NB):
    bar = k + 1; r = broot(bar); f = r + 7; sec_ = [kk for kk, n_, _ in FORM if START[kk] <= bar][-1]
    j = bar - START[sec_]
    if sec_ == 'Intro':
        if j >= 2: B(bar, 0, 12, r, ACC)
    elif sec_ in ('Verse 1', 'Verse 2'):
        B(bar, 0, 9, r, ACC); B(bar, 9, 3, f, MED); B(bar, 12, 9, r, ACC); B(bar, 21, 3, push_to(bar), MED)
    elif sec_ in ('Chorus 1', 'Chorus 2'):
        B(bar, 0, 6, r, ACC); B(bar, 6, 3, r, MED); B(bar, 9, 3, f, MED); B(bar, 12, 6, r, ACC); B(bar, 18, 3, r, MED); B(bar, 21, 3, push_to(bar), MED)
    elif sec_ == 'Storm':
        if j < 4:
            for o in (0, 6, 12, 18): B(bar, o, 6, r, ACC if o in (0, 12) else MED)
        else:      # bass leads the 3:2 quarters and walks the chord tones
            T = [r, f, r + 12 if r + 12 <= 47 else r, r, f, push_to(bar)]
            for i2, o in enumerate((0, 4, 8, 12, 16, 20)): B(bar, o, 4, T[i2], ACC if i2 in (0, 3) else MED)
    elif sec_ == 'Outro':
        B(bar, 0, 24, 38 if bar == NB else r, ACC)

# ---- drums (12/8: pulses at 0 6 12 18; hemiola quarters at 0 4 8 12 16 20)
def d12(bar, rows): drum(dr, bar, rows)
for k in range(NB):
    bar = k + 1; sec_ = [kk for kk, n_, _ in FORM if START[kk] <= bar][-1]; j = bar - START[sec_]; n = [n_ for kk, n_, _ in FORM if kk == sec_][0]; last = j == n - 1
    if sec_ == 'Intro':
        rows = {T3: 'g.....g.....' + '............'} if j >= 2 else {RD: 'g.....' + '......' + '............'}
        rows = {T3: 'g.....' + '......' + 'g.....' + '......'} if j >= 2 else {RD: 'g.....' + '......' + 'g.....' + '......'}
    elif sec_ in ('Verse 1', 'Verse 2'):
        rows = {SS: '......x.....' + '......x.....', K: 'x.....' + '......' + 'x.....' + '......'}
        if v_ := (sec_ == 'Verse 2'): rows[T3] = '.........g..' + '.........g..'
        if last: rows[T2] = '............' + '..x.x.x.x.x.'
    elif sec_ in ('Chorus 1', 'Chorus 2'):
        rows = {K: 'X.....' + '......' + 'X.....' + '...x..', SN: '......' + 'X.....' + '......' + 'X.....', RD: 'x.....x.....x.....x.....'}
        if j % 4 == 0: rows[CR] = 'X' + '.' * 23
        if j % 4 == 3: rows[SN] = '......X.....' + '......XxXxXx'; rows.pop(RD, None); rows[T2] = '............' + '............'
        if last and sec_ == 'Chorus 1': rows[T2] = '...x........' + '............'
    elif sec_ == 'Storm':
        if j < 4:
            rows = {K: 'x.....x.....x.....x.....', T3: 'X...X...X...X...X...X...'}      # toms on the 3:2 quarters over the dotted-quarter kick
        else:
            rows = {K: 'X.....' + '......' + 'X.....' + '......', T2: 'x...x...x...x...x...x...', SN: '....X...X...' + '....X...X...'}
            if j == 7: rows = {SN: 'x.x.x.x.x.x.x.x.XXXXXXXX', K: 'X.....X.....X.....X.....'}
        if j == 0: rows[CR] = 'X' + '.' * 23
    elif sec_ == 'Outro':
        rows = {CR: 'X' + '.' * 23, K: 'X' + '.' * 23} if j == 0 else {CR: 'X' + '.' * 23, T3: 'X' + '.' * 23}
    d12(bar, rows)

L.finish(OUT, 'Before the Snow', TEMPO,
         [('Acoustic Guitar (DADGAD)', DADGAD, 25, 0, ac, False), ('Electric Guitar (DADGAD)', DADGAD, 29, 1, el, False),
          ('Strings', STD, 48, 2, st, False), ('Bass', BASS, 33, 3, ba, False), ('Drums', [0] * 6, 0, 9, dr, True),
          ('Voice', STD, 53, 4, vo, False), ('Lead Guitar (DADGAD)', DADGAD, 27, 5, ld, False)],
         lyrics=(6, ly.lyrics_string()),
         cfg=dict(scale=SCALE, bass_track=4, rhythm_tracks=[1], drum_track=5, vocal=True, strong_vel=111, beat_slots=6))
