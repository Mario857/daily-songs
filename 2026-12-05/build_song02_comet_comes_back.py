"""Song 02 (2026-12-05): 'The Comet Comes Back' - cinematic storytelling ballad in compound triple metre.
G Lydian (G A B C# D E F#), 9/8 (three dotted-quarter beats, 1 + a 2 + a 3 + a), quarter = 99
(dotted-quarter pulse 66), standard tuning with ringing open strings.  66 bars = 3:00.0.
Piano ostinato in groups of four eighths against the three-beat bar = 4-against-3 polymeter."""
import sys
sys.path.insert(0, '/workspace/songs/2026-12-05')
import gpcore
from gpcore import *
import songlib as L
from songlib import N, bs, setH, strum, line, drum, K, SN, SS, HH, HO, CR, RD, T1, T2, T3

TEMPO = 99
SCALE = [7, 9, 11, 1, 2, 4, 6]
GTR = [64, 59, 55, 50, 45, 40]
BASS = [43, 38, 33, 28]
OUT = '/workspace/songs/2026-12-05/02_The_Comet_Comes_Back_cinematic-ballad_G-lydian_9-8.gp5'

reset()
ORDER = [('Intro', 6, 'Intro (orbit ostinato + theme)'), ('Verse 1', 12, 'Verse 1'), ('Chorus 1', 8, 'Chorus 1'),
         ('Interlude', 4, 'Interlude (theme)'), ('Verse 2', 12, 'Verse 2'), ('Chorus 2', 8, 'Chorus 2'),
         ('Bridge', 6, 'Bridge (clouds - ostinato alone, crescendo)'), ('Chorus 3', 8, 'Chorus 3 (climax)'),
         ('Outro', 2, 'Outro')]
START, LEN = {}, {}
for key, n, title in ORDER:
    START[key] = section(title, n, '9/8') + 0
    LEN[key] = n
b = 1
for key, n, _ in ORDER:
    START[key] = b; b += n
NB = L.nbars(); assert NB == 66

VERSE_H = ['Gmaj7', 'A7', 'Bm7', 'Em', 'Gmaj7', 'A7', 'Em', 'F#m', 'Gmaj7', 'A7', 'Em', 'Asus4']
CHORUS_H = ['G', 'A', 'F#m', 'Bm7', 'Em', 'A', 'G', [(0, 'Asus4'), (12, 'A')]]
setH(START['Intro'], ['Gmaj7', 'A7', 'Gmaj7', 'A7', 'Gmaj7', 'Asus4'])
setH(START['Verse 1'], VERSE_H); setH(START['Chorus 1'], CHORUS_H)
setH(START['Interlude'], ['Gmaj7', 'A7', 'Gmaj7', 'Asus4'])
setH(START['Verse 2'], VERSE_H); setH(START['Chorus 2'], CHORUS_H)
setH(START['Bridge'], ['Bm7', 'A7', 'Gmaj7', 'A7', 'Em', 'Asus4'])
setH(START['Chorus 3'], CHORUS_H[:7] + ['G'])
setH(START['Outro'], ['Gmaj7', 'Gmaj7'])
assert len(L.H) == NB

# clean voicings (high -> low) with open strings that belong to G Lydian
VOIC = {'Gmaj7': [0, 0, 4, 4, 'x', 3], 'G': ['x', 0, 0, 'x', 2, 3], 'A7': [0, 2, 2, 2, 0, 3], 'A': [0, 2, 2, 2, 0, 'x'],
        'Bm7': [2, 0, 2, 0, 2, 'x'], 'Em': [0, 0, 'x', 2, 2, 0], 'F#m': [0, 2, 2, 4, 4, 2], 'Asus4': [0, 3, 2, 2, 0, 'x']}
# power chords for the climax guitar
DV = {'G': ['x', 'x', 'x', 5, 5, 3], 'Gmaj7': ['x', 'x', 'x', 5, 5, 3], 'A': ['x', 'x', 'x', 7, 7, 5],
      'A7': ['x', 'x', 'x', 7, 7, 5], 'Asus4': ['x', 'x', 'x', 7, 7, 5], 'Bm7': ['x', 'x', 'x', 4, 2, 'x'],
      'Em': ['x', 'x', 'x', 2, 2, 0], 'F#m': ['x', 'x', 'x', 4, 4, 2]}

cg = TrackBuilder(GTR, 'Clean Guitar')
dg = TrackBuilder(GTR, 'Distorted Guitar')
pn = TrackBuilder(GTR, 'Piano')
stg = TrackBuilder(GTR, 'Strings')
ba = TrackBuilder(BASS, 'Bass')
dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(GTR, 'Voice')
ly = LyricPlacer(vo)

# ---------------- clean arpeggio (RRG L16): bass string on beats 1 and 3, upper strings between ---------------
def pick(rank, sh):
    s = sorted(sh)               # high string first
    return {'1': s[0], '2': s[min(1, len(s) - 1)], '3': s[min(2, len(s) - 1)], 'L': s[-1], 'L2': s[-2]}[rank]
ARP9 = [(0, 'L', ACC), (2, '3', 79), (4, '2', MED), (6, 'L2', MED), (8, '1', MED), (10, '2', 79),
        (12, 'L', ACC), (14, '3', 79), (16, '1', MED)]
ARP9b = [(0, 'L', ACC), (2, '2', 79), (4, '1', MED), (6, '3', MED), (8, '2', 79), (10, '1', MED),
         (12, 'L', ACC), (14, 'L2', 79), (16, '3', MED)]
def arp(bar, pat=ARP9, scale_vel=0):
    s0 = bs(bar)
    for k, (o, r, v) in enumerate(pat):
        c = L.chord_at(bar, o)
        nxt = pat[k + 1][0] if k + 1 < len(pat) else 18
        ex = {'text': c} if (o == 0 or any(x == o for x, _ in L.H[bar])) else {}
        cg.put(s0 + o, nxt - o, [pick(r, cg.shape(VOIC[c]))], max(15, v - scale_vel), ring=True, **ex)

# ---------------- piano 'orbit' ostinato: 4 eighths against 3 dotted-quarter beats ----------------
ORBIT = ['B4', 'E5', 'A4', 'E4']      # only B, E, A: no half step against any chord of the song
def orbit(b0, nbars, vel=MED):
    a, e = bs(b0), bs(b0 + nbars - 1) + 18
    t = a; k = 0
    while t < e:
        v = ACC if k % 4 == 0 else (vel if vel < ACC else MED)
        if k % 4 != 0: v = vel - 16
        pn.put(t, 2, [L.place(pn, N(ORBIT[k % 4]), 0, 12)], v, ring=True)
        t += 2; k += 1

# ---------------- THEME (strings / voice share it): long-short compound cells ----------------
T_1 = [(0, 4, 'D5'), (4, 2, 'E5'), (6, 4, 'F#5'), (10, 2, 'E5'), (12, 6, 'C#5')]      # Gmaj7: the #4 (C#) on beat 3
T_2 = [(0, 4, 'E5'), (4, 2, 'C#5'), (6, 12, 'A4')]                                     # A/G
T_3 = [(0, 4, 'D5'), (4, 2, 'E5'), (6, 4, 'F#5'), (10, 2, 'A5'), (12, 6, 'F#5')]      # Gmaj7
T_4 = [(0, 4, 'E5'), (4, 2, 'D5'), (6, 12, 'A4')]                                      # Asus4
def theme(tb, b0, parts, vel=MED, lo=0, hi=17):
    for k, p in enumerate(parts):
        line(tb, b0 + k, p, vel, lo=lo, hi=hi)

# Intro
orbit(1, 6)
for k in range(2, 6): arp(START['Intro'] + k, ARP9)
theme(stg, 3, [T_1, T_2, T_3, T_4], MED)

# Verses
for k in range(12):
    arp(START['Verse 1'] + k, ARP9 if k % 4 != 3 else ARP9b, 16)
    arp(START['Verse 2'] + k, ARP9 if k % 4 != 3 else ARP9b)
orbit(START['Verse 2'], 12, 79)
# strings counter-line (one note per beat, stepwise) at the end of verse 1 and through verse 2
CL = {'Gmaj7': ['B4', 'B4', 'A4'], 'A7': ['A4', 'G4', 'A4'], 'Bm7': ['B4', 'A4', 'F#4'], 'Em': ['G4', 'E4', 'E4'],
      'F#m': ['F#4', 'E4', 'C#4'], 'Asus4': ['D4', 'D4', 'E4']}
def counter(bar, vel=GHO + 16):
    c = L.chord_at(bar, 0)
    line(stg, bar, [(0, 6, CL[c][0]), (6, 6, CL[c][1]), (12, 6, CL[c][2])], vel, lo=0, hi=12)
for k in range(8, 12): counter(START['Verse 1'] + k)
for k in range(12): counter(START['Verse 2'] + k)

# Chorus hook rhythm (same in every chorus; rests let the bass answer): q e q . . e e . .
HOOK9 = 'X---x-X---..X-x-..'
HOOK9b = 'X---x-X---x-X-X-x-'
def chorus(b0, dist=False, climax=False):
    for k in range(8):
        bar = b0 + k
        pat = HOOK9b if k % 4 == 3 else HOOK9
        if k == 7 and not climax: pat = 'X---x-X---x-X-----'
        if climax and k == 7: pat = 'X-----------------'
        strum(cg if not dist else dg, bar, pat, VOIC if not dist else DV, ring=not dist)
        if dist: arp(bar, ARP9b, 16)
        # strings descant: top line of the chords
    DESC = ['B4', 'C#5', 'C#5', 'D5', 'B4', 'C#5', 'B4', 'A4']
    for k, n_ in enumerate(DESC):
        line(stg, b0 + k, [(0, 18, n_)], MED if climax else GHO + 16, lo=0, hi=12)
chorus(START['Chorus 1'])
chorus(START['Chorus 2'], dist=True)
chorus(START['Chorus 3'], dist=True, climax=True)
orbit(START['Chorus 3'], 8, MED)

# Interlude: theme on strings + distorted guitar an octave below (lead), clean arps
for k in range(4): arp(START['Interlude'] + k, ARP9b)
theme(stg, START['Interlude'], [T_1, T_2, T_3, T_4], ACC)
theme(dg, START['Interlude'], [[(o, l, p[:-1] + str(int(p[-1]) - 1)) for o, l, p in t] for t in (T_1, T_2, T_3, T_4)],
      MED, lo=2, hi=14)

# Bridge: ostinato alone, then crescendo (RRG L15) with palm mutes opening up
orbit(START['Bridge'], 6, 79)
strum(dg, START['Bridge'] + 4, 'p-p-p-p-p-p-p-p-p-', DV)
strum(dg, START['Bridge'] + 5, 'p-p-p-x-x-x-X-X-X-', DV)

# Outro: theme fragment and final ringing chord
arp(START['Outro'], ARP9)
line(stg, START['Outro'], T_1, MED)
line(cg, START['Outro'] + 1, [(0, 18, [(1, 0), (2, 0), (3, 4), (4, 4), (6, 3)], {'text': 'Gmaj7', 'ring': True})], MED)
line(stg, START['Outro'] + 1, [(0, 18, 'B4')], GHO + 16)
line(pn, START['Outro'] + 1, [(0, 2, 'B4'), (2, 2, 'E5'), (4, 2, 'A4'), (6, 12, 'E4')], 79, ring=True)

# ---------------- voice ----------------
VA = [(2, 2, 'D4'), (4, 2, 'D4'), (6, 4, 'G4'), (10, 2, 'F#4'), (12, 4, 'E4'), (16, 2, 'D4'), (18, 6, 'E4'), (24, 8, 'C#4')]
VB = [(2, 2, 'F#4'), (4, 2, 'F#4'), (6, 4, 'B4'), (10, 2, 'A4'), (12, 6, 'F#4'), (18, 4, 'E4'), (22, 8, 'B3')]
VC = [(2, 2, 'G4'), (4, 2, 'G4'), (6, 4, 'B4'), (10, 2, 'A4'), (12, 4, 'G4'), (16, 2, 'F#4'), (18, 12, 'C#4')]
VD = [(2, 2, 'B4'), (4, 2, 'A4'), (6, 4, 'G4'), (10, 2, 'F#4'), (12, 6, 'E4'), (18, 4, 'D4'), (22, 8, 'E4')]
CA = [(0, 4, 'D5'), (4, 2, 'E5'), (6, 4, 'F#5'), (10, 2, 'E5'), (12, 6, 'C#5'), (18, 12, 'A4')]
CB = [(0, 4, 'C#5'), (4, 2, 'C#5'), (6, 4, 'A4'), (10, 2, 'B4'), (12, 4, 'C#5'), (16, 2, 'B4'), (18, 12, 'F#4')]
CA2 = [(0, 4, 'D5'), (4, 2, 'E5'), (6, 4, 'F#5'), (10, 2, 'E5'), (12, 6, 'B4'), (18, 12, 'A4')]
CC = [(0, 4, 'B4'), (4, 2, 'A4'), (6, 4, 'G4'), (10, 2, 'A4'), (12, 4, 'B4'), (16, 2, 'C#5'), (18, 12, 'E5')]
CC3 = [(0, 4, 'B4'), (4, 2, 'A4'), (6, 4, 'G4'), (10, 2, 'A4'), (12, 4, 'B4'), (16, 2, 'A4'), (18, 18, 'G4')]
BA = [(2, 2, 'F#4'), (4, 2, 'F#4'), (6, 2, 'F#4'), (8, 2, 'E4'), (10, 2, 'D4'), (12, 6, 'E4'), (18, 12, 'C#4')]
BA2 = [(2, 2, 'D4'), (4, 2, 'D4'), (6, 2, 'D4'), (8, 2, 'E4'), (10, 2, 'F#4'), (12, 6, 'E4'), (18, 12, 'C#4')]
BC = [(2, 2, 'E4'), (4, 2, 'F#4'), (6, 2, 'G4'), (8, 2, 'A4'), (10, 2, 'B4'), (12, 6, 'C#5'), (18, 12, 'D5')]

def sing_section(b0, tmpls, texts):
    for k, (t, x) in enumerate(zip(tmpls, texts)):
        ly.sing(bs(b0 + 2 * k), [(N(p), ln, off) for off, ln, p in t], x)

V1 = ['Grand-fa-ther woke me up at three', 'wrapped me in his old grey coat', 'up the old i-ron stairs we climbed',
      'to the dome a-bove the town', 'There it hung, a sil-ver fea-ther', 'draw-ing slow-ly on the dark']
V2 = ['Sev-en-ty-six years it trav-els', 'past the last cold star and back', "I'll be long gone when it re-turns",
      'you must watch it then for me', 'Now my hands are thin as pa-per', 'and the clouds roll in to-night']
CH = ['Come back a-round to me', 'long tail of light on the sea', 'Come back a-round to me', 'I kept the sky like you said']
CH3 = ['Come back a-round to me', 'long tail of light on the sea', 'Come back a-round to me', "I kept the sky, now it's yours"]
BR = ['Grey on grey, no star at all', 'lit-tle hand slips in-to mine', 'and the wind pulls clouds a-way']
VT = [VA, VB, VA, VC, VA, VD]
sing_section(START['Verse 1'], VT, V1); sing_section(START['Chorus 1'], [CA, CB, CA2, CC], CH)
sing_section(START['Verse 2'], VT, V2); sing_section(START['Chorus 2'], [CA, CB, CA2, CC], CH)
sing_section(START['Bridge'], [BA, BA2, BC], BR)
sing_section(START['Chorus 3'], [CA, CB, CA2, CC3], CH3)

# ---------------- bass ----------------
RM = {'A7': 7}          # Lydian II over a G pedal (A/G) in intro and verses
stats = {}
stats['intro'] = L.bass_follow(ba, [cg], range(3, 7), SCALE, 28, 43, strong=ACC, home=33, root_map=RM, alt5=(12,))
for key in ('Verse 1', 'Verse 2'):
    stats[key] = L.bass_follow(ba, [cg], range(START[key], START[key] + 12), SCALE, 28, 43, strong=111, home=33,
                               root_map=RM, alt5=(12,))
stats['Chorus 1'] = L.bass_follow(ba, [cg], range(START['Chorus 1'], START['Chorus 1'] + 8), SCALE, 28, 43, strong=MED, home=33, fill_every=6, beat=6)
for key in ('Chorus 2', 'Chorus 3'):
    stats[key] = L.bass_follow(ba, [dg], range(START[key], START[key] + 8), SCALE, 28, 43, strong=MED, home=33, fill_every=6, beat=6)
stats['Interlude'] = L.bass_follow(ba, [cg], range(START['Interlude'], START['Interlude'] + 4), SCALE, 28, 43, strong=ACC, home=33, root_map=RM, alt5=(12,))
# bridge: long pedal notes under the ostinato (polymeter needs a steady floor), then the crescendo doubles
for k, n_ in enumerate(['B1', 'A1', 'G1', 'A1']):
    line(ba, START['Bridge'] + k, [(0, 18, n_)], GHO + 16)
stats['Bridge'] = L.bass_follow(ba, [dg], range(START['Bridge'] + 4, START['Bridge'] + 6), SCALE, 28, 43, strong=MED, home=33)
line(ba, START['Outro'], [(0, 12, 'G1'), (12, 6, 'D2')], MED)
line(ba, START['Outro'] + 1, [(0, 18, 'G1')], MED)
print('bass', stats)

# ---------------- drums ----------------
def kick_from(tb, bar):
    a = bs(bar); s = ['.'] * 18
    for e in tb.ev:
        if a <= e['start'] < a + 18 and e['vel'] >= ACC: s[e['start'] - a] = 'X'
    return ''.join(s)
for key, n, _ in ORDER:
    for k in range(n):
        bar = START[key] + k
        rows = None
        if key == 'Intro':
            if k >= 2: rows = {RD: 'g.....g.....g.....', K: 'x.................'}
        elif key == 'Verse 1':
            rows = {RD: 'x.....x.....x.....', K: 'X...........x.....', SS: '......x...........'}
            if k % 4 == 3: rows[T3] = '............x.x.x.'
        elif key == 'Verse 2':
            rows = {HH: 'x.g.g.x.g.g.x.g.g.', K: 'X...........X.....', SN: '............x.....'}
            if k % 2 == 1: rows[K] = 'X.......x...X.....'
            if k % 4 == 3: rows[T2] = '..............x.x.'; rows[HH] = 'x.g.g.x.g.g.x.....'
        elif key in ('Chorus 1', 'Chorus 2', 'Chorus 3', 'Interlude'):
            src = cg if key in ('Chorus 1', 'Interlude') else dg
            kk = kick_from(src, bar) if key != 'Interlude' else 'X.....X.....X.....'
            rows = {RD if key == 'Chorus 1' else HO: 'x.....x.....x.....', HH: '..g.g...g.g...g.g.', SN: '............X.....', K: kk}
            if k == 0 or (key == 'Chorus 3' and k % 2 == 0): rows[CR] = 'X.................'
            if k == n - 1 and key != 'Chorus 3': rows[SN] = '............XxXxXX'; rows.pop(HH)
        elif key == 'Bridge':
            if k == 3: rows = {T3: '............g.g.g.'}
            if k == 4: rows = {T3: 'x.x.x.x.x.x.x.x.x.', K: 'X.....X.....X.....'}
            if k == 5: rows = {SN: 'x.x.x.x.x.xxXXXXXX', K: 'X.....X.....X.....'}
        elif key == 'Outro':
            rows = {CR: 'X.................', K: 'X.................'} if k == 1 else {RD: 'x.....x.....x.....', K: 'X.................'}
        if rows: drum(dr, bar, rows)

L.finish(OUT, 'The Comet Comes Back', TEMPO,
         [('Clean Guitar', GTR, 27, 0, cg, False), ('Distorted Guitar', GTR, 30, 1, dg, False),
          ('Piano', GTR, 0, 2, pn, False), ('Strings', GTR, 48, 3, stg, False), ('Bass', BASS, 33, 4, ba, False),
          ('Drums', [0] * 6, 0, 9, dr, True), ('Voice', GTR, 53, 5, vo, False)],
         lyrics=(7, ly.lyrics_string()),
         cfg=dict(scale=SCALE, bass_track=5, rhythm_tracks=[1, 2], drum_track=6, vocal=True, strong_vel=111, beat_slots=6))
