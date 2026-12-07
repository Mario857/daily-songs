"""Song 04 (2026-12-07): 'Radiosonde' - cinematic art-rock story piece in 6/4, C Lydian, Open C tuning (C G C G C E).
38 bars x 6/4 at quarter = 76 -> 3:00.0. A weather balloon lets go of the ground, climbs through jet stream and stratosphere, bursts, and drifts down to be found with its note.
Rhythm ideas: 6/4 = double meter of two triple groups (3+3) (Understanding Meter); jet stream = hemiola: guitar accents 2+2+2 against bass/kick 3+3
(same beat, different groupings: Polymeter sheet); burst = sixteenth-note permutation cells 'X.XX' then 'XX.X' on every beat; slow, spacious rhythm elsewhere."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
import songlib as L
from songlib import N, bs, setH, line, drum, K, SN, SS, HH, HO, PH, CR, RD, T1, T2, T3

TEMPO = 76
SCALE = [0, 2, 4, 6, 7, 9, 11]
OPENC = [64, 60, 55, 48, 43, 36]        # E4 C4 G3 C3 G2 C2 (high to low)
STD = [64, 59, 55, 50, 45, 40]
BASS = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '04_Radiosonde_cinematic-art-rock_C-lydian_6-4_openC.gp5')
reset()
FORM = [('Launch', 4, 'Launch (clean ostinato)'), ('Rising', 8, 'Rising (verse 1)'), ('Jet', 8, 'Jet stream (hemiola 2+2+2 vs 3+3)'),
        ('Strato', 6, 'Stratosphere (stillness)'), ('Burst', 4, 'Burst'), ('Descent', 8, 'Descent and found')]
START = {}; b = 1
for key, n, title in FORM:
    bars(title, ['6/4'] * n); START[key] = b; b += n
NB = L.nbars(); assert NB == 36 + 2, NB
setH(START['Launch'], ['C', 'C', 'D', 'C'])
setH(START['Rising'], ['C', 'D', 'C', 'D', 'Em', 'G', 'Am', 'D'])
setH(START['Jet'], ['G', 'D', 'Em', 'C', 'G', 'D', 'Bm', 'C'])
setH(START['Strato'], ['C', 'D', 'C', 'D', 'C', 'C'])
setH(START['Burst'], ['Em', 'D', 'G', 'C'])
setH(START['Descent'], ['C', 'D', 'C', 'D', 'Em', 'G', 'C', 'C'])
assert len(L.H) == NB

ARPN = {'C': ['C3', 'G3', 'C4', 'E4', 'G4', 'E4'], 'D': ['D3', 'A3', 'D4', 'F#4', 'A4', 'F#4'], 'G': ['G2', 'D3', 'G3', 'B3', 'D4', 'B3'],
        'Em': ['E3', 'B3', 'E4', 'G4', 'B4', 'G4'], 'Am': ['A2', 'E3', 'A3', 'C4', 'E4', 'C4'], 'Bm': ['B2', 'F#3', 'B3', 'D4', 'F#4', 'D4']}
PADN = {'C': ['G3', 'C4', 'E4', 'G4'], 'D': ['A3', 'D4', 'F#4', 'A4'], 'G': ['G3', 'B3', 'D4', 'G4'], 'Em': ['G3', 'B3', 'E4', 'G4'],
        'Am': ['A3', 'C4', 'E4', 'A4'], 'Bm': ['B3', 'D4', 'F#4', 'B4']}
PWN = {'C': ['C3', 'G3', 'C4'], 'D': ['D3', 'A3', 'D4'], 'G': ['G2', 'D3', 'G3'], 'Em': ['E3', 'B3', 'E4'], 'Am': ['A2', 'E3', 'A3'], 'Bm': ['B2', 'F#3', 'B3']}
cg = TrackBuilder(OPENC, 'Clean Guitar (open C)'); eg = TrackBuilder(OPENC, 'Electric Guitar (open C)')
st = TrackBuilder(STD, 'Strings'); ba = TrackBuilder(BASS, 'Bass'); dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(STD, 'Voice'); ly = LyricPlacer(vo)

def arp(bar, vel=MED, accent=True, ring=True):
    c = L.chord_at(bar, 0); seq = []
    for i in range(12):
        seq.append((i * 2, 2, N(ARPN[c][i % 6]), {'vel': ACC if (i % 6 == 0 and accent) else vel, 'ring': ring, **({'text': c} if i == 0 else {})}))
    line(cg, bar, seq, vel, lo=0, hi=12)
def pad(bar, vel=MED, length=24):
    line(st, bar, [(0, length, [N(q) for q in PADN[L.chord_at(bar, 0)]])], vel, lo=0, hi=15, ring=True)

I, R, J, S, B, D = [START[k] for k in ('Launch', 'Rising', 'Jet', 'Strato', 'Burst', 'Descent')]
# ---- guitars / strings
for k in range(4):
    arp(I + k, GHO + 40 if k < 2 else MED)
    if k >= 2: pad(I + k, GHO + 16)
for k in range(8):
    arp(R + k, MED); pad(R + k, GHO + 24)
    arp(D + k, MED if k < 6 else GHO + 40); pad(D + k, GHO + 24 if k < 6 else GHO + 8)
for k in range(8):
    bar = J + k; c = L.chord_at(bar, 0)
    arp(bar, GHO + 32, accent=False)
    pad(bar, MED)
    offs = (0, 12) if k % 4 == 3 else (0, 8, 16)            # hemiola 2+2+2; every 4th bar resolves to 3+3
    line(eg, bar, [(o, 8 if len(offs) == 3 else 12, [N(q) for q in PWN[c]], {'vel': ACC, 'accent': True, 'ring': True, **({'text': c} if o == 0 else {})}) for o in offs], lo=0, hi=12)
for k in range(6):
    bar = S + k
    line(cg, bar, [(0, 24, N('E4') if L.chord_at(bar, 0) == 'C' else N('F#4'), {'ring': True})], GHO + 40, lo=0, hi=12)
    if k in (1, 3, 5): line(st, bar, [(0, 24, [N(q) for q in PADN[L.chord_at(bar, 0)]] + [N('D5')])], GHO + 24, lo=0, hi=19, ring=True)
    else: pad(bar, GHO + 16)
BURST_CELL = ['X.XX', 'XX.X']
for k in range(4):
    bar = B + k; c = L.chord_at(bar, 0); cell = BURST_CELL[0 if k < 2 else 1]
    seq = []
    for beat in range(6):
        for i, ch in enumerate(cell):
            if ch == 'X': seq.append((beat * 4 + i, 1, [N(q) for q in PWN[c]], {'vel': ACC if i == 0 else MED, 'accent': i == 0, 'palm': i != 0, **({'text': c} if beat == 0 and i == 0 else {})}))
    line(eg, bar, seq, lo=0, hi=12)
    arp(bar, GHO + 48, accent=False); pad(bar, MED)
# last bars: final held chord
last = NB
for tb in (cg, st):
    tb.ev = [e for e in tb.ev if not (bs(last) <= e['start'] < bs(last) + 24)]
line(cg, last, [(0, 24, [N(q) for q in ARPN['C'][:4]], {'ring': True})], MED, lo=0, hi=12)
line(st, last, [(0, 24, [N(q) for q in PADN['C']])], GHO + 24, lo=0, hi=15, ring=True)

# ---- voice
T9 = [0, 4, 6, 8, 12, 16, 20, 24, 30]; T8 = [0, 4, 8, 12, 16, 20, 24, 32]; T7 = [0, 4, 8, 12, 16, 24, 32]
TT = {9: T9, 8: T8, 7: T7}
def sl(bar, pitches, text, last_len=12, vel=ACC):
    offs = TT[len(pitches)]
    notes = []
    for i, (p, o) in enumerate(zip(pitches, offs)):
        ln = (offs[i + 1] - o) if i + 1 < len(offs) else last_len
        notes.append((N(p), ln, o))
    ly.sing(bs(bar), notes, text, vel)
V = [(['E4', 'G4', 'G4', 'A4', 'G4', 'E4', 'C4', 'E4', 'A4'], 'Hands let go and the ground falls a-way'),
     (['G4', 'A4', 'G4', 'E4', 'G4', 'A4', 'G4', 'A4', 'F#4'], 'the town goes small as a field of coins'),
     (['G4', 'B4', 'B4', 'D5', 'B4', 'G4', 'B4', 'D5', 'B4'], 'I car-ry a box full of num-bers'),
     (['A4', 'C5', 'A4', 'E4', 'F#4', 'A4', 'F#4'], 'ask-ing the wind what it knows')]
for k, (p, t) in enumerate(V): sl(R + 2 * k, p, t, vel=MED + 16)
J_ = [(['D5', 'D5', 'B4', 'G4', 'B4', 'D5', 'B4', 'A4'], 'Up through the cold, up through the white'),
      (['E5', 'D5', 'B4', 'G4', 'B4', 'E5', 'D5', 'C5', 'E5'], 'ev-ery mile a lit-tle less af-raid'),
      (['D5', 'D5', 'B4', 'G4', 'B4', 'D5', 'B4', 'A4'], 'Up through the cold, up through the white'),
      (['D5', 'F#5', 'F#5', 'D5', 'B4', 'D5', 'D5', 'E5', 'C5'], "I am the ques-tion the sky can't hide")]
for k, (p, t) in enumerate(J_): sl(J + 2 * k, p, t)
S_ = [(['G4', 'G4', 'A4', 'G4', 'E4', 'G4', 'A4', 'A4', 'F#4'], 'Ev-ery-thing stops where the dark be-gins'),
      (['E4', 'G4', 'G4', 'A4', 'G4', 'E4', 'A4', 'F#4'], 'thir-ty miles up and not one sound'),
      (['G4', 'E4', 'G4', 'E4', 'C4', 'E4', 'C4'], 'my bal-loon is stretch-ing thin')]
for k, (p, t) in enumerate(S_): sl(S + 2 * k, p, t, vel=MED)
B_ = [(['B4', 'E5', 'E5', 'D5', 'B4', 'G4', 'A4', 'F#4'], 'Thin as a prayer, and then it breaks'),
      (['D5', 'B4', 'G4', 'B4', 'D5', 'C5', 'E5'], 'fall-ing, fall-ing, wide a-wake')]
for k, (p, t) in enumerate(B_): sl(B + 2 * k, p, t)
D_ = [(['E4', 'G4', 'G4', 'A4', 'G4', 'E4', 'F#4', 'A4'], 'Soft as a leaf, I come back down'),
      (['G4', 'A4', 'G4', 'E4', 'G4', 'A4', 'G4', 'A4', 'F#4'], 'o-ver the hills where the wind has gone'),
      (['G4', 'B4', 'B4', 'D5', 'B4', 'G4', 'B4', 'G4', 'D4'], 'some-one finds me in a field of snow'),
      (['E4', 'G4', 'E4', 'C4', 'E4', 'G4', 'C4'], 'reads my note that says hel-lo')]
for k, (p, t) in enumerate(D_): sl(D + 2 * k, p, t, vel=MED + 16, last_len=14 if k == 3 else 12)

# ---- bass: pedal / roots on the 3+3 groups (beats 1 and 4) with a scale-step push on the last eighth; not a copy of the guitar
def rootm(c): return L.nearest(L.chord_root_fifth(c)[0], 28, 47, 36)
def bpush(bar):
    c = L.chord_at(bar, 0); nc = L.chord_at(bar + 1, 0) if bar < NB else c
    r = rootm(c); nr = rootm(nc)
    if nc != c:
        cand = [x for x in (nr - 2, nr - 1, nr + 2) if x % 12 in SCALE and 28 <= x <= 47]
        if cand: return cand[0]
    return r + 7 if r + 7 <= 47 else r
for key, n, _ in FORM:
    b0 = START[key]
    for k in range(n):
        bar = b0 + k; r = rootm(L.chord_at(bar, 0)); P = lambda m: [L.place_near(ba, m, L.POS)]
        if bar == NB:
            ba.put(bs(bar), 24, P(rootm('C')), ACC); continue
        if key == 'Launch':
            if k < 2: ba.put(bs(bar), 24, P(r), GHO + 40)
            else:
                ba.put(bs(bar), 12, P(r), MED); ba.put(bs(bar) + 12, 10, P(r), MED); ba.put(bs(bar) + 22, 2, P(bpush(bar)), MED)
        elif key in ('Rising', 'Descent'):
            ba.put(bs(bar), 12, P(r), ACC if key == 'Rising' else MED)
            ba.put(bs(bar) + 12, 10, P(r), MED); ba.put(bs(bar) + 22, 2, P(bpush(bar)), MED)
        elif key == 'Jet':       # 3+3 against the guitar's 2+2+2
            ba.put(bs(bar), 8, P(r), ACC); ba.put(bs(bar) + 12, 8, P(r), ACC)
            ba.put(bs(bar) + 20, 2, P(r + 7 if r + 7 <= 47 else r), MED); ba.put(bs(bar) + 22, 2, P(bpush(bar)), MED)
        elif key == 'Strato':
            ba.put(bs(bar), 24, P(rootm('C')), GHO + 40)
        elif key == 'Burst':
            for i in range(12):
                ba.put(bs(bar) + i * 2, 2, P(r if i % 4 != 3 else r + 7 if r + 7 <= 47 else r), ACC if i % 6 == 0 else MED)

# ---- drums (24-slot bars)
def pat(idx, ch='X', n=24):
    s = ['.'] * n
    for i in idx: s[i] = ch
    return ''.join(s)
def mg(*ps):
    s = ['.'] * 24
    for p in ps:
        for i, c in enumerate(p):
            if c != '.': s[i] = c
    return ''.join(s)
for key, n, _ in FORM:
    for k in range(n):
        bar = START[key] + k; first = k == 0; lastb = k == n - 1
        if key == 'Launch':
            rows = {HH: pat([0, 12], 'g')} if k < 2 else {RD: pat(range(0, 24, 4), 'g'), K: pat([0, 12], 'x')}
        elif key in ('Rising', 'Descent'):
            soft = key == 'Descent' and k >= 6
            rows = {RD: pat(range(0, 24, 4), 'x'), K: pat([0, 12] if not soft else [0], 'x'), SS: pat([8, 20], 'g')}
            if first: rows[CR] = pat([0])
            if lastb and key == 'Rising': rows = {RD: pat(range(0, 24, 4), 'x'), K: pat([0, 12], 'x'), T3: pat([16, 18, 20, 22], 'x'), SS: pat([8], 'g')}
            if key == 'Descent' and k == 7: rows = {CR: pat([0], 'x'), K: pat([0], 'x')}
        elif key == 'Jet':
            rows = {RD: pat(range(0, 24, 2), 'x'), K: pat([0, 12]), SN: pat([8, 16], 'x')}
            if first: rows[CR] = pat([0])
            if k % 4 == 3: rows = {RD: pat(range(0, 24, 2), 'x'), K: pat([0, 12]), SN: pat([12, 20], 'x')}
            if lastb: rows = {SN: pat([0, 4, 8, 12, 16, 18, 20, 22], 'x'), T1: pat([14], 'x'), K: pat([0, 12])}
        elif key == 'Strato':
            rows = {RD: pat([0, 12], 'g')}
            if k == 5: rows = {T3: pat([0, 12, 18], 'g'), RD: pat([6], 'g')}
        else:
            rows = {K: pat(range(0, 24, 4)), SN: pat([12, 20]), RD: pat(range(0, 24, 4), 'x'), CR: pat([0])} if k < 3 else \
                   {SN: pat([0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22], 'X'), K: pat([0, 12]), CR: pat([0])}
        drum(dr, bar, rows)

L.finish(OUT, 'Radiosonde', TEMPO,
         [('Clean Guitar (open C)', OPENC, 27, 0, cg, False), ('Electric Guitar (open C)', OPENC, 29, 1, eg, False),
          ('Strings', STD, 48, 2, st, False), ('Bass', BASS, 33, 3, ba, False), ('Drums', [0] * 6, 0, 9, dr, True),
          ('Voice', STD, 53, 4, vo, False)],
         lyrics=(6, ly.lyrics_string()),
         cfg=dict(scale=SCALE, bass_track=4, rhythm_tracks=[1], drum_track=5, vocal=True, strong_vel=111))
