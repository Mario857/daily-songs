"""Song 02 (2026-12-06): 'Route Five' - pop rock storytelling song in 5/4 (3+2), E major, standard tuning, 132 BPM.
80 bars x 5/4 = 3:01.8.  A girl misses the last train and rides the night bus Route 5 around the city.
Bridge: the bass loops a 4-beat phrase over the 5-beat bars (4:5 polymeter, realigns after 4 bars)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
import songlib as L
from songlib import N, bs, blen, setH, strum, line, drum, K, SN, SS, HH, HO, PH, CR, RD, T1, T2, T3

TEMPO = 132
SCALE = [4, 6, 8, 9, 11, 1, 3]            # E F# G# A B C# D#
STD = [64, 59, 55, 50, 45, 40]
BASS = [43, 38, 33, 28]
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '02_Route_Five_pop-rock_E-major_5-4_standard.gp5')
reset()
FORM = [('Intro', 4, 'Intro (lead motif)'), ('Verse 1', 8, 'Verse 1'), ('Pre 1', 4, 'Pre-chorus 1'), ('Chorus 1', 8, 'Chorus 1'),
        ('Interlude', 4, 'Interlude (motif)'), ('Verse 2', 8, 'Verse 2'), ('Pre 2', 4, 'Pre-chorus 2'), ('Chorus 2', 8, 'Chorus 2'),
        ('Bridge', 8, 'Bridge (4:5 polymeter)'), ('Solo', 8, 'Guitar solo'), ('Chorus 3', 12, 'Final chorus + tag'), ('Outro', 4, 'Outro')]
START = {}; b = 1
for key, n, title in FORM:
    bars(title, ['5/4'] * n); START[key] = b; b += n
NB = L.nbars(); assert NB == 80, NB
VERSE_H = ['E', 'A', 'C#m', 'B'] * 2
PRE_H = ['F#m', 'G#m', 'A', 'B']
CHOR_H = ['E', 'B', 'C#m', 'A', 'E', 'B', 'A', 'B']
setH(START['Intro'], ['E', 'A', 'C#m', 'B'])
setH(START['Verse 1'], VERSE_H); setH(START['Pre 1'], PRE_H); setH(START['Chorus 1'], CHOR_H)
setH(START['Interlude'], ['E', 'A', 'B', 'E'])
setH(START['Verse 2'], VERSE_H); setH(START['Pre 2'], PRE_H); setH(START['Chorus 2'], CHOR_H)
setH(START['Bridge'], ['E6'] * 4 + PRE_H)
setH(START['Solo'], CHOR_H)
setH(START['Chorus 3'], CHOR_H + ['A', 'B', 'E', 'E'])
setH(START['Outro'], ['E', 'A', 'E', 'E'])
assert len(L.H) == NB

AC_V = {'E': [0, 0, 1, 2, 2, 0], 'E6': [0, 2, 1, 2, 2, 0], 'A': [0, 2, 2, 2, 0, 'x'], 'B': [2, 4, 4, 4, 2, 'x'],
        'C#m': [4, 5, 6, 6, 4, 'x'], 'F#m': [2, 2, 2, 4, 4, 2], 'G#m': [4, 4, 4, 6, 6, 4]}
EL_V = {'E': ['x', 'x', 'x', 2, 2, 0], 'E6': ['x', 'x', 'x', 2, 2, 0], 'A': ['x', 'x', 'x', 2, 0, 'x'], 'B': ['x', 'x', 'x', 4, 2, 'x'],
        'C#m': ['x', 'x', 'x', 6, 4, 'x'], 'F#m': ['x', 'x', 'x', 4, 4, 2], 'G#m': ['x', 'x', 'x', 6, 6, 4]}

ac = TrackBuilder(STD, 'Acoustic Guitar'); rg = TrackBuilder(STD, 'Electric Guitar (rhythm)')
ld = TrackBuilder(STD, 'Lead Guitar'); ba = TrackBuilder(BASS, 'Bass'); dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(STD, 'Voice'); ly = LyricPlacer(vo)
def lline(bar, seq, vel=MED, **kw): return line(ld, bar, seq, vel, lo=0, hi=19, **kw)
def cells(*c):
    s = ''.join(c); assert len(s) == 20, s; return s

# ---------- THE MOTIF (tresillo 3+3+2 then 4, then a held tail): B C# E C# B ----------
MOT = [(0, 3, 'B4'), (3, 3, 'C#5'), (6, 2, 'E5'), (8, 4, 'C#5'), (12, 8, 'B4')]
def motif(bar, vel=ACC, up=0, ring=True):
    lline(bar, [(o, n, N(p) + up) for o, n, p in MOT], vel, ring=ring)

# ---------- guitars ----------
AV_A = cells('X-x-', 'x-x-', 'xx-x', 'X-x-', 'x-xx')      # 3+2: accents on beats 1 and 4
AV_B = cells('X-x-', 'x-x-', 'x-xx', 'X-x-', 'x-x-')
AV_V = cells('X-x-', 'x-x-', 'xx-x', 'X-xx', 'X---')      # 4th bar: push
AC_CH = cells('X-xx', 'x-xx', 'X-xx', 'X-xx', 'x-xx')
AC_CHV = cells('X-xx', 'x-xx', 'X-xx', 'X-xx', 'X---')
EV_A = cells('Xp.p', 'p.p.', 'p.p.', 'Xp.p', 'p.p.')       # palm-muted chug-and-rest cells, 3+2 accents
EV_B = cells('Xp.p', 'p.pp', 'p.p.', 'Xp.p', 'pp..')
EV_V = cells('Xp.p', 'p.p.', 'p.pp', 'X.XX', 'X...')
EC_A = cells('X---', 'x.x.', 'X-x.', 'X---', 'X-x-')       # chorus: open chords
EC_V = cells('X---', 'x.x.', 'X-x.', 'X-xx', 'X---')
PRE_E = cells('pppp', 'pppp', 'pppp', 'XXpp', 'XX..')
def acoustic(bar, pat, vel=0): 
    ev = strum(ac, bar, pat, AC_V)
    for e in ev: e['vel'] = max(31, e['vel'] - vel)
def electric(bar, pat, vel=0):
    ev = strum(rg, bar, pat, EL_V)
    for e in ev: e['vel'] = max(31, e['vel'] - vel)

for k in range(4): acoustic(START['Intro'] + k, AV_A, 32)
motif(1, MED); motif(3, MED)
lline(2, [(0, 3, 'B4'), (3, 3, 'C#5'), (6, 2, 'E5'), (8, 12, 'C#5')], MED, ring=True)   # over A: 3rd, 5th, 3rd
lline(4, [(0, 3, 'D#5'), (3, 3, 'F#5'), (6, 2, 'D#5'), (8, 12, 'B4')], MED, ring=True)   # over B: chord tones
for key in ('Verse 1', 'Verse 2'):
    for k in range(8):
        bar = START[key] + k
        acoustic(bar, AV_V if k % 4 == 3 else AV_A, 16)
        electric(bar, EV_V if k % 4 == 3 else (EV_B if (key == 'Verse 2' and k % 2 == 1) else EV_A))
    if key == 'Verse 2':               # lead answers at the end of every second bar (call and response)
        for k in (1, 3, 5, 7):
            lline(START[key] + k, [(16, 2, 'B4'), (18, 2, 'C#5')], MED)
for key in ('Pre 1', 'Pre 2'):
    for k in range(4):
        bar = START[key] + k
        acoustic(bar, AC_CH if k < 3 else AC_CHV, 0)
        electric(bar, PRE_E)
for key in ('Chorus 1', 'Chorus 2', 'Chorus 3'):
    n = 12 if key == 'Chorus 3' else 8
    for k in range(n):
        bar = START[key] + k
        acoustic(bar, AC_CHV if k % 4 == 3 else AC_CH, 0)
        electric(bar, EC_V if k % 4 == 3 else EC_A)
CH_LEAD = {'E': 'B4', 'B': 'F#5', 'C#m': 'E5', 'A': 'E5', 'E6': 'B4'}
for key in ('Chorus 1', 'Chorus 2', 'Chorus 3'):
    for k in range(8):
        bar = START[key] + k
        if k % 2 == 1 or key == 'Chorus 3':
            lline(bar, [(0, 10, CH_LEAD[L.chord_at(bar, 0)])], GHO + 32, ring=True)
for k in range(4): motif(START['Interlude'] + k, MED) if k in (0, 2) else None
lline(START['Interlude'] + 1, [(0, 3, 'B4'), (3, 3, 'C#5'), (6, 2, 'E5'), (8, 12, 'C#5')], MED, ring=True)
lline(START['Interlude'] + 3, [(0, 3, 'G#4'), (3, 3, 'B4'), (6, 2, 'E5'), (8, 12, 'B4')], MED, ring=True)
for k in range(4): acoustic(START['Interlude'] + k, AV_A, 0); electric(START['Interlude'] + k, EV_A, 0)
# bridge: pedal E6; acoustic arpeggio, sparse electric, lead long notes
ARP = [(0, 2, 'E3'), (2, 2, 'B3'), (4, 2, 'G#3'), (6, 2, 'C#4'), (8, 2, 'E4'), (10, 2, 'C#4'), (12, 2, 'G#3'), (14, 2, 'B3'), (16, 4, 'E4')]
for k in range(4):
    line(ac, START['Bridge'] + k, ARP, MED, lo=0, hi=12, ring=True)
    strum(rg, START['Bridge'] + k, 'X---------------....', EL_V, ring=True)
for k in range(4, 8):
    bar = START['Bridge'] + k
    acoustic(bar, AC_CH if k < 7 else AC_CHV, 0); electric(bar, PRE_E)
lline(START['Bridge'] + 2, [(0, 8, 'G#5'), (8, 12, 'B5')], MED, ring=True)
lline(START['Bridge'] + 3, [(0, 8, 'E5'), (8, 12, 'G#4')], MED, ring=True)
SOLO_L = [[(0, 3, 'B4'), (3, 3, 'C#5'), (6, 2, 'E5'), (8, 4, 'F#5'), (12, 8, 'E5')],
          [(0, 3, 'D#5'), (3, 3, 'F#5'), (6, 2, 'B5'), (8, 4, 'A5'), (12, 8, 'F#5')],
          [(0, 3, 'E5'), (3, 3, 'G#5'), (6, 2, 'B5'), (8, 4, 'G#5'), (12, 8, 'E5')],
          [(0, 3, 'C#5'), (3, 3, 'E5'), (6, 2, 'A5'), (8, 4, 'F#5'), (12, 8, 'E5')],
          [(0, 3, 'B4'), (3, 3, 'C#5'), (6, 2, 'E5'), (8, 4, 'G#5'), (12, 4, 'F#5'), (16, 4, 'E5')],
          [(0, 2, 'F#5'), (2, 2, 'D#5'), (4, 2, 'F#5'), (6, 2, 'B5'), (8, 4, 'A5'), (12, 4, 'F#5'), (16, 4, 'D#5')],
          [(0, 2, 'E5'), (2, 2, 'F#5'), (4, 2, 'A5'), (6, 2, 'B5'), (8, 4, 'A5'), (12, 4, 'F#5'), (16, 4, 'E5')],
          [(0, 4, 'D#5'), (4, 4, 'F#5'), (8, 4, 'B5'), (12, 8, 'B5')]]
for k in range(8):
    bar = START['Solo'] + k
    lline(bar, SOLO_L[k], ACC, ring=True)
    acoustic(bar, AC_CHV if k % 4 == 3 else AC_CH, 16); electric(bar, EC_V if k % 4 == 3 else EC_A, 0)
for k in range(4):
    bar = START['Outro'] + k
    if k < 3: acoustic(bar, AV_A, 32 if k else 0)
    if k < 2: electric(bar, EV_A, 32)
strum(ac, START['Outro'] + 3, 'X-------------------', AC_V, ring=True)
strum(rg, START['Outro'] + 3, 'X-------------------', EL_V, ring=True)
lline(START['Outro'], [(o, n, N(p)) for o, n, p in MOT], MED, ring=True)
lline(START['Outro'] + 2, [(0, 3, 'B4'), (3, 3, 'C#5'), (6, 2, 'E5'), (8, 12, 'E5')], MED, ring=True)

# ---------- voice ----------
def e8(pitches, positions, last_len):
    out = []
    for i, (p, e) in enumerate(zip(pitches, positions)):
        ln = (positions[i + 1] - e) if i + 1 < len(positions) else last_len
        out.append((N(p), ln * 2, e * 2))
    return out
VA = e8(['G#4', 'B4', 'B4', 'C#5', 'B4', 'G#4', 'C#5', 'B4', 'A4'], [0, 1, 2, 4, 5, 6, 10, 11, 13], 7)
VA2 = e8(['G#4', 'B4', 'B4', 'C#5', 'E5', 'B4', 'C#5', 'B4', 'A4'], [0, 1, 2, 4, 5, 6, 10, 11, 13], 7)
VB = e8(['E4', 'G#4', 'G#4', 'B4', 'G#4', 'F#4', 'F#4', 'D#4'], [0, 1, 2, 4, 5, 10, 11, 13], 7)
VC = e8(['G#4', 'B4', 'C#5', 'B4', 'G#4', 'D#5', 'B4', 'F#4'], [0, 1, 2, 4, 5, 10, 11, 13], 7)
PA = e8(['A4', 'C#5', 'C#5', 'A4', 'B4', 'D#5', 'B4'], [0, 1, 2, 4, 10, 11, 13], 7)
PB = e8(['C#5', 'E5', 'C#5', 'D#5', 'B4', 'F#4'], [0, 1, 4, 10, 12, 14], 6)
CA = e8(['B4', 'E5', 'B4', 'E5', 'G#4', 'B4', 'B4', 'D#5', 'B4'], [0, 1, 3, 4, 6, 7, 10, 11, 13], 7)
CB = e8(['G#4', 'B4', 'C#5', 'B4', 'G#4', 'A4', 'C#5', 'A4'], [0, 1, 2, 4, 5, 10, 11, 13], 7)
CC = e8(['C#5', 'E5', 'C#5', 'A4', 'F#4', 'B4', 'D#5', 'B4'], [0, 1, 3, 4, 10, 11, 12, 14], 6)
TG1 = e8(['C#5', 'E5', 'C#5', 'E5', 'D#5', 'B4', 'F#4'], [0, 1, 3, 4, 10, 11, 13], 7)
TG2 = e8(['G#4', 'B4', 'E4'], [0, 2, 4], 16)
BA_ = e8(['G#4', 'B4', 'B4', 'G#4', 'E4', 'G#4', 'B4', 'G#4', 'E4'], [0, 1, 2, 4, 5, 6, 8, 10, 12], 8)
BB_ = e8(['B4', 'G#4', 'E5', 'B4', 'G#4', 'B4', 'G#4', 'E4'], [0, 1, 4, 5, 6, 10, 12, 14], 6)
BC_ = e8(['C#5', 'C#5', 'A4', 'C#5', 'A4', 'B4', 'D#5', 'B4'], [0, 1, 2, 4, 5, 10, 11, 13], 7)
BD_ = e8(['C#5', 'E5', 'C#5', 'D#5', 'B4', 'F#4'], [0, 1, 4, 10, 12, 14], 6)
V1 = ['Last train left while I was look-ing down', 'rain on the sign, the clock says one', 'Then through the wet comes a yel-low light', 'Route Five, the driv-er smiles, come in']
V2 = ['Cel-lo girl is hum-ming some-thing low', 'the nurse kicks off her shoes, and sighs', 'An old man tells me, fif-ty-one years', 'right on this line he met his wife']
P1 = ['Heat-er hum-ming, win-dows blur', 'ev-ery stop a sto-ry']
P2 = ['Cel-lo girl and the night nurse', 'ev-ery seat a sto-ry']
CT = ['Route Five, Route Five, take the long way round', 'ev-ery light is a place to be', 'Route Five, Route Five, take the long way round', 'home can wait till the sun comes up']
BR = ['Stop af-ter stop, the doors fold o-pen', 'peo-ple climb on, the sto-ries grow', 'I for-got where I was go-ing', 'and I don\'t mind at all']
def sing_sec(b0, specs, texts, step=2):
    for k, (s_, t) in enumerate(zip(specs, texts)):
        ly.sing(bs(b0 + step * k), s_, t)
sing_sec(START['Verse 1'], [VA, VB, VA2, VC], V1)
sing_sec(START['Pre 1'], [PA, PB], P1)
sing_sec(START['Chorus 1'], [CA, CB, CA, CC], CT)
sing_sec(START['Verse 2'], [VA, VB, VA2, VC], V2)
sing_sec(START['Pre 2'], [PA, PB], P2)
sing_sec(START['Chorus 2'], [CA, CB, CA, CC], CT)
sing_sec(START['Bridge'], [BA_, BB_, BC_, BD_], BR)
sing_sec(START['Chorus 3'], [CA, CB, CA, CC], CT)
ly.sing(bs(START['Chorus 3'] + 8), TG1, 'Route Five, Route Five, take me on')
ly.sing(bs(START['Chorus 3'] + 10), TG2, 'one more lap')
ly.sing(bs(START['Outro']), e8(['B4', 'E5'], [0, 1], 9), 'Route Five')

# ---------- bass: follows the electric's accents, pushes into its rests; bridge = 4-beat loop over 5-beat bars ----------
stats = {}
for key, n, _ in FORM:
    b0 = START[key]
    if key == 'Bridge':
        # 16-slot phrase looped continuously from the start of the bridge across the 20-slot bars
        LOOP = [(0, 3, 'E2'), (3, 3, 'E1'), (6, 2, 'G#1'), (8, 4, 'B1'), (12, 4, 'C#2')]
        total = 4 * 20
        for rep in range(total // 16):
            for o, ln, p in LOOP:
                ba.put(bs(b0) + rep * 16 + o, ln, [L.place_near(ba, N(p), L.POS)], ACC if o in (0, 8) else MED)
        stats[key] = L.bass_follow(ba, [rg], range(b0 + 4, b0 + 8), SCALE, 28, 47, strong=ACC, home=33)
    elif key == 'Intro':
        for k in range(n):
            bar = b0 + k; r = L.chord_root_fifth(L.chord_at(bar, 0))[0]
            m = L.nearest(r, 28, 47, 33)
            ba.put(bs(bar), 8, [L.place_near(ba, m, L.POS)], ACC); ba.put(bs(bar) + 12, 8, [L.place_near(ba, m, L.POS)], MED)
    else:
        stats[key] = L.bass_follow(ba, [rg], range(b0, b0 + n), SCALE, 28, 47, strong=ACC, home=33, min_gap=1 if key not in ('Chorus 1', 'Chorus 2', 'Chorus 3', 'Solo') else 2, push_only=True)
        if key in ('Chorus 1', 'Chorus 2', 'Chorus 3', 'Solo'):      # chorus: push on the last eighth of the bar into the next chord
            for k in range(n):
                bar = b0 + k
                if bar == NB: continue
                c0, c1 = L.chord_at(bar, 0), L.H[bar + 1][0][1] if bar + 1 in L.H else L.chord_at(bar, 0)
                r0 = L.chord_root_fifth(c0); r1 = L.chord_root_fifth(c1)
                tgt = L.nearest(r1[0], 28, 47, 33)
                if c0 == c1: m = L.nearest(r0[1], 28, 47, 35)
                else:
                    cand = [x for x in (tgt - 2, tgt - 1, tgt + 2) if x % 12 in SCALE and 28 <= x <= 47]
                    m = cand[0] if cand else L.nearest(r0[1], 28, 47, 35)
                if not any(e['start'] == bs(bar) + 18 for e in ba.ev):
                    ba.put(bs(bar) + 18, 2, [L.place_near(ba, m, L.POS)], MED)
print('bass', stats)

# ---------- drums (5/4: kick on 1 and 4, snare on 3 and 5, strong groups 3+2) ----------
def kick_from(tb, bar, thr=ACC):
    a = bs(bar); s = ['.'] * blen(bar)
    for e in tb.ev:
        if a <= e['start'] < a + blen(bar) and e['vel'] >= thr: s[e['start'] - a] = 'X'
    return ''.join(s)
SNARE = '........X.......X...'
for key, n, _ in FORM:
    for k in range(n):
        bar = START[key] + k; first = k == 0; last = k == n - 1
        if key == 'Intro':
            rows = {HH: 'x.g.x.g.x.g.x.g.x.g.', K: 'X...........X.......'} if k > 0 else {RD: 'x...x...x...x...x...', K: 'X...........X.......'}
            if k == 3: rows[T3] = '................x.x.'
        elif key in ('Verse 1', 'Verse 2'):
            kk = 'X...........X.......' if k % 2 == 0 else 'X.........X.X.......'
            rows = {HH: 'x.x.x.x.x.x.x.x.x.x.', SS if key == 'Verse 1' else SN: SNARE.replace('X', 'x'), K: kk}
            if k % 4 == 3: rows[HO] = '..................x.'; rows[T2] = '..............x.x.x.'
        elif key in ('Pre 1', 'Pre 2'):
            rows = {T3: 'x.x.x.x.x.x.x.x.x.x.', SN: SNARE.replace('X', 'x'), K: 'X...........X.......'}
            if k == 3: rows = {SN: '........x.x.xxxxXXXX', K: 'X...X...X...X...X...'}
        elif key in ('Chorus 1', 'Chorus 2', 'Chorus 3', 'Interlude', 'Solo'):
            kk = kick_from(rg, bar)
            rows = {HO: '..x...x...x...x...x.', HH: 'x...x...x...x...x...', SN: SNARE, K: kk}
            if key == 'Solo': rows = {RD: 'x.x.x.x.x.x.x.x.x.x.', SN: SNARE, K: kk}
            if last and key != 'Interlude': rows[SN] = '........X.......xxXX'; rows[T2] = '..............x.....'
            if first and key != 'Interlude': rows[CR] = 'X' + '.' * 19
        elif key == 'Bridge':
            # kick follows the bass's 4-beat loop (every 16 slots), hats/snare keep the 5-beat bar
            rows = {RD: 'x...x...x...x...x...', SN: ('........x.......x...' if k < 4 else SNARE)}
            ks = ['.'] * 20
            if k < 4:
                for rep in range(8):
                    g = rep * 16 - k * 20
                    for off in (0, 8):
                        if 0 <= g + off < 20: ks[g + off] = 'X'
            else:
                ks[0] = 'X'; ks[12] = 'X'
            rows[K] = ''.join(ks)
            if k == 7: rows = {SN: '........x.x.xxxxXXXX', K: 'X...X...X...X...X...', RD: 'x...x...........'}
        elif key == 'Chorus 3': pass
        elif key == 'Outro':
            rows = {HH: 'x.g.x.g.x.g.x.g.x.g.', K: 'X...........X.......'}
            if k == 3: rows = {CR: 'X' + '.' * 19, K: 'X' + '.' * 19}
        if key == 'Chorus 3' and k >= 8:
            rows = {HO: '..x...x...x...x...x.', HH: 'x...x...x...x...x...', SN: SNARE, K: kick_from(rg, bar)}
            if k == 8: rows[CR] = 'X' + '.' * 19
        if first and key in ('Verse 1', 'Verse 2', 'Outro') and k == 0 and key != 'Outro': rows[CR] = 'X' + '.' * 19
        drum(dr, bar, rows)

# ---------- write ----------
L.finish(OUT, 'Route Five', TEMPO,
         [('Electric Guitar (rhythm)', STD, 29, 0, rg, False), ('Acoustic Guitar', STD, 25, 1, ac, False),
          ('Lead Guitar', STD, 27, 2, ld, False), ('Bass', BASS, 34, 3, ba, False),
          ('Drums', [0] * 6, 0, 9, dr, True), ('Voice', STD, 53, 4, vo, False)],
         lyrics=(6, ly.lyrics_string()),
         cfg=dict(scale=SCALE, bass_track=4, rhythm_tracks=[1], drum_track=5, vocal=True, strong_vel=111))
