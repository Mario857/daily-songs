"""Song 02 (2026-12-07): 'The Seven-Fifteen' - pop rock storytelling song in 7/4 (4+3), G major, Open G acoustic (D G D G B D) + standard electric.
56 bars x 7/4 at 128 BPM -> 3:03.8. A commuter lets his usual train go by, follows a busker's tune and takes a day off for the sea.
Rhythm ideas: 7/4 = quadruple 4 + triple 3 joined (Understanding Meter), 3+3+2 dotted hook inside the four beats, chug-and-rest cells from the
sixteenth-permutation sheet, bridge: 3-beat bass loop over 7-beat bars (polymeter sheet, realigns after 84 slots = 3 bars)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
import songlib as L
from songlib import N, bs, setH, line, drum, K, SN, SS, HH, HO, PH, CR, RD, T1, T2, T3

TEMPO = 128
SCALE = [7, 9, 11, 0, 2, 4, 6]
OPENG = [62, 59, 55, 50, 43, 38]       # D4 B3 G3 D3 G2 D2
STD = [64, 59, 55, 50, 45, 40]
BASS = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '02_The_Seven_Fifteen_pop-rock_G-major_7-4_openG.gp5')
reset()
FORM = [('Intro', 4, 'Intro (lead hook)'), ('Verse 1', 8, 'Verse 1'), ('Pre 1', 4, 'Pre-chorus 1'), ('Chorus 1', 8, 'Chorus 1'),
        ('Verse 2', 8, 'Verse 2'), ('Pre 2', 4, 'Pre-chorus 2'), ('Chorus 2', 8, 'Chorus 2'),
        ('Bridge', 4, 'Bridge (3-beat bass loop over 7/4)'), ('Chorus 3', 8, 'Final chorus')]
START = {}; b = 1
for key, n, title in FORM:
    bars(title, ['7/4'] * n); START[key] = b; b += n
NB = L.nbars(); assert NB == 56, NB
VERSE_H = ['G', 'D', 'Em', 'C', 'G', 'D', 'C', 'D']
PRE_H = ['Am', 'Em', 'C', 'D']
CHOR_H = ['G', 'D', 'Em', 'C', 'G', 'D', 'C', 'D']
setH(START['Intro'], ['G', 'D', 'C', 'D'])
setH(START['Verse 1'], VERSE_H); setH(START['Pre 1'], PRE_H); setH(START['Chorus 1'], CHOR_H)
setH(START['Verse 2'], VERSE_H); setH(START['Pre 2'], PRE_H); setH(START['Chorus 2'], CHOR_H)
setH(START['Bridge'], ['Em', 'C', 'Em', 'C']); setH(START['Chorus 3'], CHOR_H)
assert len(L.H) == NB

AC = {'G': ['G2', 'D3', 'G3', 'B3', 'D4'], 'D': ['D3', 'A3', 'D4', 'F#4'], 'Em': ['E3', 'B3', 'E4', 'G4'],
      'C': ['C3', 'G3', 'C4', 'E4'], 'Am': ['A2', 'E3', 'A3', 'C4', 'E4']}
PWN = {'G': ['G2', 'D3', 'G3'], 'D': ['D3', 'A3', 'D4'], 'Em': ['E2', 'B2', 'E3'], 'C': ['C3', 'G3', 'C4'], 'Am': ['A2', 'E3', 'A3']}
ac = TrackBuilder(OPENG, 'Acoustic Guitar (open G)'); rg = TrackBuilder(STD, 'Electric Guitar (rhythm)')
ld = TrackBuilder(STD, 'Lead Guitar'); ba = TrackBuilder(BASS, 'Bass'); dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(STD, 'Voice'); ly = LyricPlacer(vo)

_cache = {}
def sP(tb, bar, pat, table, ring=False, vel_off=0, hi=14):
    """strum a 28-slot pattern: X accent, x medium, g ghost (top 3 notes), p palm-muted, - hold, . rest"""
    assert len(pat) == 28, (len(pat), pat)
    s0 = bs(bar)
    for i, ch in enumerate(pat):
        if ch in '-.': continue
        j = i + 1
        while j < 28 and pat[j] == '-': j += 1
        c = L.chord_at(bar, i)
        key = (id(tb), c, tuple(table[c]))
        if key not in _cache: _cache[key] = L.place_chord(tb, [N(q) for q in table[c]], 0, hi)
        notes = list(_cache[key])
        if ch == 'g': notes = notes[:3]
        v = {'X': ACC, 'x': MED, 'g': GHO, 'p': MED}[ch]
        ev = tb.put(s0 + i, j - i, notes, max(31, v - vel_off), palm=(ch == 'p'), accent=(ch == 'X'), ring=ring and ch in 'Xx')
        if i == 0: ev['text'] = c
def cells(*c):
    s = ''.join(c); assert len(s) == 28, (len(s), s); return s
AV = cells('X-x-', 'x-xx', 'X-x-', 'x-xx', 'X-x-', 'x-xx', 'X---')
AVV = cells('X-x-', 'x-xx', 'X-x-', 'x-xx', 'X-xx', 'x-xx', 'X-x-')
ACH = cells('X-xx', 'x-xx', 'X-xx', 'x-xx', 'X-xx', 'x-xx', 'X-x-')
ACHV = cells('X-xx', 'x-xx', 'X-xx', 'x-xx', 'X-xx', 'x-xx', 'X---')
APRE = cells('X-x-', 'X-x-', 'X-x-', 'X-x-', 'X-x-', 'X-x-', 'XXXX')
EV = cells('Xp.p', 'p.p.', 'Xp.p', 'p.p.', 'Xp.p', 'p.p.', 'X...')
EVV = cells('Xp.p', 'p.pp', 'Xp.p', 'p.p.', 'Xp.p', 'pp.p', 'X.XX')
ECH = cells('X---', 'x.x.', 'X---', 'x.x.', 'X-x.', 'x.x.', 'X---')
ECHV = cells('X---', 'x.x.', 'X---', 'x.x.', 'X-x.', 'x.xx', 'X---')
EPRE = cells('pppp', 'pppp', 'pppp', 'pppp', 'pppp', 'pppp', 'XXXX')
HOLD = cells('X---', '----', '----', '----', '----', '----', '----')

HK = {'G': ['B4', 'D5', 'E5', 'D5', 'B4', 'A4', 'G4'], 'D': ['A4', 'D5', 'F#5', 'D5', 'A4', 'F#4', 'D4'],
      'C': ['G4', 'C5', 'E5', 'C5', 'G4', 'A4', 'E4'], 'Em': ['G4', 'B4', 'E5', 'B4', 'G4', 'F#4', 'E4']}
HR = [(0, 3), (3, 3), (6, 2), (8, 4), (12, 4), (16, 4), (20, 8)]
def hook(bar, vel=MED, up=0, ring=True):
    c = L.chord_at(bar, 0)
    line(ld, bar, [(o, n, N(p) + up) for (o, n), p in zip(HR, HK[c])], vel, lo=0, hi=19, ring=ring)

for k in range(4):
    hook(START['Intro'] + k, MED if k < 3 else ACC)
    sP(ac, START['Intro'] + k, AV, AC, vel_off=32)
    if k >= 2: sP(rg, START['Intro'] + k, EV, PWN, vel_off=40)
for key in ('Verse 1', 'Verse 2'):
    for k in range(8):
        bar = START[key] + k
        sP(ac, bar, AVV if k % 4 == 3 else AV, AC, vel_off=16)
        sP(rg, bar, EVV if k % 4 == 3 else EV, PWN)
        if key == 'Verse 2' and k % 2 == 1:
            c = L.chord_at(bar, 0)
            line(ld, bar, [(0, 3, N(HK[c][0])), (3, 3, N(HK[c][1])), (6, 2, N(HK[c][2])), (8, 12, N(HK[c][3]))], MED, lo=0, hi=19, ring=True)
for key in ('Pre 1', 'Pre 2'):
    for k in range(4):
        bar = START[key] + k
        sP(ac, bar, APRE, AC); sP(rg, bar, EPRE, PWN, vel_off=16)
CH_LEAD = {'G': 'B4', 'D': 'A4', 'Em': 'B4', 'C': 'E5'}
for key in ('Chorus 1', 'Chorus 2', 'Chorus 3'):
    for k in range(8):
        bar = START[key] + k
        last = k % 4 == 3
        sP(ac, bar, ACHV if last else ACH, AC)
        sP(rg, bar, ECHV if last else ECH, PWN)
        if k % 2 == 1 or key == 'Chorus 3':
            line(ld, bar, [(0, 22, N(CH_LEAD[L.chord_at(bar, 0)]))], GHO + 32, lo=0, hi=19, ring=True)
def arp(bar):
    t = AC[L.chord_at(bar, 0)]
    idx = [0, 1, 2, 3, 2, 1, 2, 3, 2, 1]
    return [(i * 2, 2, t[j]) for i, j in enumerate(idx)] + [(20, 8, t[0])]
for k in range(4):
    bar = START['Bridge'] + k
    line(ac, bar, arp(bar), MED, lo=0, hi=14, ring=True)
    if k >= 2: sP(rg, bar, cells('X---', '....', 'X---', '....', 'X---', '....', 'X---'), PWN, ring=True)
line(ld, START['Bridge'] + 3, [(0, 8, N('E5')), (8, 8, N('G5')), (16, 12, N('E5'))], MED, lo=0, hi=19, ring=True)
last = START['Chorus 3'] + 7
for tb in (ac, rg, ld):
    tb.ev = [e for e in tb.ev if not (bs(last) <= e['start'] < bs(last) + 28)]
sP(ac, last, HOLD, AC, ring=True); sP(rg, last, HOLD, PWN, ring=True)
line(ld, last, [(0, 28, N('D5'))], MED, lo=0, hi=19, ring=True)

def e8(pitches, positions, last_len):
    out = []
    for i, (p, e) in enumerate(zip(pitches, positions)):
        ln = (positions[i + 1] - e) if i + 1 < len(positions) else last_len
        out.append((N(p), ln * 2, e * 2))
    return out
P9 = [0, 1, 2, 4, 5, 6, 8, 9, 10]; P10 = P9 + [11]
CH8 = [0, 1, 2, 4, 5, 6, 8, 12]; CH9 = [0, 1, 2, 4, 5, 6, 8, 10, 12]
V1m = e8(['B4', 'B4', 'D5', 'D5', 'E5', 'D5', 'B4', 'A4', 'G4'], P9, 4)
V2m = e8(['G4', 'B4', 'B4', 'E5', 'D5', 'B4', 'G4', 'A4', 'B4'], P9, 4)
V3m = e8(['B4', 'D5', 'D5', 'E5', 'D5', 'E5', 'D5', 'B4', 'G4'], P9, 4)
V4m = e8(['G4', 'C5', 'C5', 'E5', 'D5', 'C5', 'A4', 'G4', 'E4'], P9, 4)
PAm = e8(['A4', 'C5', 'C5', 'E5', 'C5', 'A4', 'G4', 'E4', 'A4'], P9, 4)
PBm = e8(['G4', 'C5', 'E5', 'E5', 'D5', 'C5', 'A4', 'C5', 'D5', 'E5'], P10, 6)
C1m = e8(['D5', 'D5', 'E5', 'D5', 'B4', 'G4', 'B4', 'A4'], CH8, 8)
C2m = e8(['E5', 'E5', 'D5', 'B4', 'G4', 'B4', 'D5', 'E5'], CH8, 8)
C3m = e8(['D5', 'D5', 'E5', 'D5', 'B4', 'G4', 'B4', 'D5'], CH8, 8)
C4m = e8(['E5', 'E5', 'D5', 'C5', 'A4', 'G4', 'E4', 'G4', 'A4'], CH9, 8)
C4f = e8(['E5', 'E5', 'D5', 'C5', 'A4', 'G4', 'A4', 'D5'], CH8, 8)
B1m = e8(['E4', 'G4', 'G4', 'B4', 'B4', 'E5', 'D5', 'B4', 'G4', 'E4'], P10, 6)
B2m = e8(['D5', 'D5', 'B4', 'G4', 'G4', 'A4', 'B4', 'D5', 'G4'], P9, 8)
V1T = ['Sev-en fif-teen, the same old grey train', 'same cof-fee cup, the same sleep-y faces', 'Nine long years of look-ing at my shoes', "to-day the board just says it's de-layed"]
V2T = ['Stray gui-tar case and a bat-tered hat', "a bus-ker plays as if no-one's there", 'I drop my fare right in-to his case', 'and for-get the build-ing where I work']
P1T = ["And down the plat-form, some-one's play-ing", 'a lit-tle tune that tugs me by the sleeve']
P2T = ['Fol-low-ing the song a-long the tracks', 'out past the rail-yards where the rails run thin']
CT = ['Let the sev-en fif-teen go by', "I've got no-where I need to be", 'Let the sev-en fif-teen go by', "I'm walk-ing to-ward the sea-side sky"]
CTF = CT[:3] + ["the sev-en fif-teen's gone, I'm free"]
BT = ["I called the of-fice, said I'm sick to-day", "the first lie I've told in nine long years"]
def sec(b0, specs, texts):
    for k, (s_, t) in enumerate(zip(specs, texts)): ly.sing(bs(b0 + 2 * k), s_, t)
sec(START['Verse 1'], [V1m, V2m, V3m, V4m], V1T)
sec(START['Pre 1'], [PAm, PBm], P1T)
sec(START['Chorus 1'], [C1m, C2m, C3m, C4m], CT)
sec(START['Verse 2'], [V1m, V2m, V3m, V4m], V2T)
sec(START['Pre 2'], [PAm, PBm], P2T)
sec(START['Chorus 2'], [C1m, C2m, C3m, C4m], CT)
sec(START['Bridge'], [B1m, B2m], BT)
sec(START['Chorus 3'], [C1m, C2m, C3m, C4f], CTF)

stats = {}
for key, n, _ in FORM:
    b0 = START[key]
    if key == 'Intro':
        for k in range(n):
            bar = b0 + k; r = L.chord_root_fifth(L.chord_at(bar, 0))[0]
            m = L.nearest(r, 28, 47, 33)
            ba.put(bs(bar), 8, [L.place_near(ba, m, L.POS)], ACC)
            if k >= 2:
                ba.put(bs(bar) + 16, 6, [L.place_near(ba, m, L.POS)], MED)
                ba.put(bs(bar) + 26, 2, [L.place_near(ba, m + 7 if m + 7 <= 47 else m, L.POS)], MED)
    elif key == 'Bridge':
        LOOP = [(0, 3, 'E2'), (3, 3, 'E2'), (6, 2, 'G2'), (8, 4, 'A2')]      # 12 slots = 3 beats against 28-slot bars
        for rep in range(112 // 12 + 1):
            for o, ln, p in LOOP:
                st = bs(b0) + rep * 12 + o
                if st + ln > bs(b0) + 112: ln = bs(b0) + 112 - st
                if ln > 0: ba.put(st, ln, [L.place_near(ba, N(p), L.POS)], ACC if o in (0, 8) else MED)
    else:
        stats[key] = L.bass_follow(ba, [rg], range(b0, b0 + n), SCALE, 28, 47, strong=ACC, home=33, min_gap=1 if key.startswith('Verse') else 2, push_only=True)
print('bass', stats)

# pre-chorus: pumping eighth-note bass (root, with the 5th on the offbeat before the last beat group); chorus: push into the next chord on the last eighth
for key in ('Pre 1', 'Pre 2'):
    for k in range(4):
        bar = START[key] + k; r = L.chord_root_fifth(L.chord_at(bar, 0))[0]; m = L.nearest(r, 28, 47, 33)
        for o in range(0, 24, 2):
            ba.put(bs(bar) + o, 2, [L.place_near(ba, m if o % 8 != 6 else min(m + 7, 47), L.POS)], ACC if o % 8 == 0 else MED)
        for o in (24, 25, 26, 27):
            ba.put(bs(bar) + o, 1, [L.place_near(ba, m, L.POS)], ACC)
for key in ('Chorus 1', 'Chorus 2', 'Chorus 3'):
    for k in range(8):
        bar = START[key] + k
        if bar == START['Chorus 3'] + 7: continue
        c = L.chord_at(bar, 0); nc = L.chord_at(bar + 1, 0) if bar < NB else c
        nr = L.nearest(L.chord_root_fifth(nc)[0], 28, 47, 33)
        cand = [x for x in (nr - 2, nr - 1, nr + 2) if x % 12 in SCALE and 28 <= x <= 47]
        m = cand[0] if (nc != c and cand) else L.nearest(L.chord_root_fifth(c)[1], 28, 47, 38)
        ba.ev = [e for e in ba.ev if not (e['start'] >= bs(bar) + 26 and e['start'] < bs(bar) + 28)]
        ba.put(bs(bar) + 26, 2, [L.place_near(ba, m, L.POS)], MED)
last = START['Chorus 3'] + 7
ba.ev = [e for e in ba.ev if not (bs(last) <= e['start'] < bs(last) + 28)]
ba.put(bs(last), 28, [L.place_near(ba, N('D2'), L.POS)], ACC)

def pat(idx, ch='X', n=28):
    s = ['.'] * n
    for i in idx: s[i] = ch
    return ''.join(s)
KV = [0, 6, 8, 16, 22]; KC = [0, 8, 10, 16, 24]
for key, n, _ in FORM:
    for k in range(n):
        bar = START[key] + k; first = k == 0; lastb = k == n - 1
        if key == 'Intro':
            rows = {HH: pat(range(0, 28, 4), 'x'), K: pat([0, 8, 16] if k >= 2 else [0])}
            if k >= 2: rows[SN] = pat([4, 12, 20])
        elif key.startswith('Verse'):
            rows = {HH: pat(range(0, 28, 2), 'x'), SN: pat([4, 12, 20]), K: pat(KV if k % 2 == 0 else KV + [14])}
            if first and key == 'Verse 1': rows[CR] = pat([0])
        elif key.startswith('Pre'):
            rows = {HH: pat(range(0, 28, 2), 'x'), SN: pat(range(0, 28, 4), 'x'), K: pat([0, 8, 16, 24])}
            if lastb: rows = {SN: pat([0, 4, 8, 12, 16, 18, 20, 22, 24, 25, 26, 27], 'X'), K: pat([0, 8, 16])}
        elif key == 'Bridge':
            rows = {RD: pat(range(0, 28, 4), 'x'), SN: pat([12, 24], 'x'), K: pat([0, 16])}
            if k == 3: rows = {SN: pat([0, 4, 8, 12, 16, 20, 22, 24, 26], 'x'), T2: pat([2, 10, 18], 'x'), K: pat([0, 16])}
        else:
            rows = {RD: pat(range(0, 28, 2), 'x'), SN: pat([4, 12, 20]), K: pat(KC)}
            if k % 4 == 0: rows[CR] = pat([0])
            if lastb and key != 'Chorus 3': rows = {SN: pat([0, 4, 8, 12, 16, 20, 22, 24, 25, 26, 27], 'X'), CR: pat([0]), K: pat([0, 8, 16])}
        if key == 'Chorus 3' and k == 7: rows = {CR: pat([0]), K: pat([0])}
        drum(dr, bar, rows)

L.finish(OUT, 'The Seven-Fifteen', TEMPO,
         [('Acoustic Guitar (open G)', OPENG, 25, 0, ac, False), ('Electric Guitar (rhythm)', STD, 29, 1, rg, False),
          ('Lead Guitar', STD, 27, 2, ld, False), ('Bass', BASS, 33, 3, ba, False), ('Drums', [0] * 6, 0, 9, dr, True),
          ('Voice', STD, 53, 4, vo, False)],
         lyrics=(6, ly.lyrics_string()),
         cfg=dict(scale=SCALE, bass_track=4, rhythm_tracks=[2], drum_track=5, vocal=True, strong_vel=111))
