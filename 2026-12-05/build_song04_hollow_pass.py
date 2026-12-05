"""Song 04 (2026-12-05): 'Hollow Pass' - melodic heavy metal story song in 3/4 with galloping riffs and twin leads.
C# Aeolian (C# D# E F# G# A B), 176 BPM, 3/4 (simple triple metre), drop C# tuning (C# G# C# F# A# D#),
4-string drop C# bass.  176 bars of 3/4 = 3:00.0.  Pre-chorus and bridge use a 2-against-3 hemiola."""
import sys
sys.path.insert(0, '/workspace/songs/2026-12-05')
import gpcore
from gpcore import *
import songlib as L
from songlib import N, bs, blen, setH, strum, line, drum, K, SN, SS, HH, HO, CR, RD, T1, T2, T3

TEMPO = 176
SCALE = [1, 3, 4, 6, 8, 9, 11]
GTR = [63, 58, 54, 49, 44, 37]          # drop C#: D#4 A#3 F#3 C#3 G#2 C#2 (open A# string never played)
BASS = [42, 37, 32, 25]                 # F#2 C#2 G#1 C#1
VOX = [64, 59, 55, 50, 45, 40]
OUT = '/workspace/songs/2026-12-05/04_Hollow_Pass_melodic-metal_C-sharp-minor_3-4_dropCsharp.gp5'

reset()
FORM = [('Intro', 16, 'Intro (twin-lead theme)'), ('Verse 1', 24, 'Verse 1 (gallop riff)'), ('Pre 1', 8, 'Pre-chorus 1 (hemiola)'),
        ('Chorus 1', 16, 'Chorus 1'), ('Interlude', 8, 'Interlude (theme)'), ('Verse 2', 24, 'Verse 2'),
        ('Pre 2', 8, 'Pre-chorus 2 (hemiola)'), ('Chorus 2', 16, 'Chorus 2'), ('Bridge', 16, 'Bridge (avalanche, hemiola)'),
        ('Solo', 16, 'Guitar solo'), ('Chorus 3', 16, 'Chorus 3 (final)'), ('Outro', 8, 'Outro (theme)')]
START, LEN = {}, {}
b = 1
for key, n, title in FORM:
    section(title, n, '3/4'); START[key] = b; LEN[key] = n; b += n
NB = L.nbars(); assert NB == 176

THEME_H = ['C#m', 'C#m', 'A', 'B'] * 4
VERSE_H = ['C#m', 'C#m', 'C#m', 'B'] * 2 + ['A', 'A', 'B', 'B'] + ['C#m', 'C#m', 'C#m', 'B'] + ['F#m', 'F#m', 'G#m', 'G#m'] + ['A', 'A', 'B', 'B']
PRE_H = ['A', 'A', 'B', 'B', 'F#m', 'F#m', 'G#m', 'G#m']
CHORUS_H = ['C#m', 'C#m', 'A', 'A', 'E', 'E', 'B', 'B', 'C#m', 'C#m', 'A', 'A', 'B', 'B', 'B', 'B']
BRIDGE_H = ['C#m', 'C#m', 'A', 'A', 'B', 'B', 'C#m', 'C#m', 'F#m', 'F#m', 'G#m', 'G#m', 'A', 'A', 'B', 'B']
setH(START['Intro'], THEME_H); setH(START['Verse 1'], VERSE_H); setH(START['Pre 1'], PRE_H)
setH(START['Chorus 1'], CHORUS_H); setH(START['Interlude'], THEME_H[:8]); setH(START['Verse 2'], VERSE_H)
setH(START['Pre 2'], PRE_H); setH(START['Chorus 2'], CHORUS_H); setH(START['Bridge'], BRIDGE_H)
setH(START['Solo'], THEME_H); setH(START['Chorus 3'], CHORUS_H[:12] + ['B', 'B', 'C#m', 'C#m'])
setH(START['Outro'], ['C#m', 'C#m', 'A', 'B', 'C#m', 'C#m', 'C#m', 'C#m'])
assert len(L.H) == NB

ROOTF = {'C#m': 0, 'E': 3, 'F#m': 5, 'G#m': 7, 'A': 8, 'B': 10}
PV = {c: ['x', 'x', 'x', f, f, f] for c, f in ROOTF.items()}           # one-finger drop-tuned power chords

rg = TrackBuilder(GTR, 'Rhythm Guitar')
l1 = TrackBuilder(GTR, 'Lead Guitar 1')
l2 = TrackBuilder(GTR, 'Lead Guitar 2 (harmony)')
ba = TrackBuilder(BASS, 'Bass')
dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(VOX, 'Voice')
ly = LyricPlacer(vo)

# ---------------- THEME: dotted quarter + eighth + quarter (RRG L11) - one 'long-short-long' cell per bar ------------
TH = [[('G#4', 'A4', 'B4')], [('C#5', 'B4', 'G#4')], [('C#5', 'B4', 'A4')], [('F#4', 'E4', 'D#4')],
      [('G#4', 'A4', 'B4')], [('C#5', 'B4', 'G#4')], [('A4', 'B4', 'C#5')], [('B4',)]]
UP3 = {}      # diatonic third above, inside C# minor
sc = ['C#', 'D#', 'E', 'F#', 'G#', 'A', 'B']
def third_up(nm):
    p, o = nm[:-1], int(nm[-1]); i = sc.index(p); j = i + 2
    q = sc[j % 7]; oo = o + (1 if N(q + str(o)) < N(nm) else 0)
    return q + str(oo)
def cell(notes):
    if len(notes) == 1: return [(0, 12, notes[0])]
    return [(0, 6, notes[0]), (6, 2, notes[1]), (8, 4, notes[2])]
def twin(b0, idx, vel=ACC, harmony=True):
    for k, i in enumerate(idx):
        seq = cell(TH[i][0])
        line(l1, b0 + k, seq, vel, lo=0, hi=15)
        if harmony:
            line(l2, b0 + k, [(o, ln, third_up(p)) for o, ln, p in seq], MED, lo=0, hi=17)

# ---------------- rhythm guitar ----------------
TAIL = {'C#m': (['E2'], ['G#2', 'F#2', 'E2']), 'B': (['D#3'], ['F#3', 'D#3', 'B2']),
        'A': (['E3'], ['C#3', 'B2', 'A2']), 'E': (['G#2'], ['B2', 'A2', 'G#2']),
        'F#m': (['A2'], ['C#3', 'B2', 'A2']), 'G#m': (['B2'], ['D#3', 'C#3', 'B2'])}
def gallop(bar, k):
    """beats 1-2: gallop cells '1 . & a' (sixteenth permutations) palm-muted; beat 3: an accented riff tail
    written from the scale in the power chord's own hand position.  Bar A of each pair ends with a rest
    so the bass can answer."""
    c = L.chord_at(bar, 0); f = ROOTF[c]
    strum(rg, bar, 'X-ppp-pp', PV)
    tail = TAIL[c][k % 2]
    seq = [(8, 2, tail[0], {'vel': ACC, 'accent': True})] if len(tail) == 1 else \
          [(8, 2, tail[0], {'vel': ACC, 'accent': True}), (10, 1, tail[1]), (11, 1, tail[2])]
    line(rg, bar, seq, MED, lo=max(0, f - 3), hi=f + 5)
def chorus_rg(bar, k):
    strum(rg, bar, 'X-------..x-' if k % 2 == 0 else 'X---x-x-X-..', {c: ['x', 'x', f + 2 if f + 2 <= 12 else 'x', f, f, f] for c, f in ROOTF.items()}, ring=True)
HEMI = 'X---..p-'           # 2-beat unit: accents every 2 beats against the 3-beat bar (2:3 polymeter)

for k in range(16):
    bar = START['Intro'] + k
    if k < 8: strum(rg, bar, 'X-----------' if k % 4 != 3 else 'X-------X-X-', PV, ring=True)
    else: gallop(bar, k)
twin(START['Intro'], range(8), MED, harmony=False)
twin(START['Intro'] + 8, range(8), ACC)

def verse(b0):
    for k in range(24): gallop(b0 + k, k)
    for line_i in (0, 1, 3):           # twin fill in the 4th bar of a vocal line (voice rests there)
        bar = b0 + 4 * line_i + 3
        seq = [(0, 6, 'F#4'), (6, 2, 'E4'), (8, 4, 'D#4')]
        line(l1, bar, seq, MED, lo=0, hi=15)
        line(l2, bar, [(o, ln, third_up(p)) for o, ln, p in seq], GHO + 16, lo=0, hi=17)
verse(START['Verse 1']); verse(START['Verse 2'])

def hemi(b0, n, vel_open=False):
    a = bs(b0); total = n * 12
    pat = (HEMI * (total // 8 + 1))[:total]
    strum(rg, b0, pat, PV)
hemi(START['Pre 1'], 8); hemi(START['Pre 2'], 8)
for key in ('Chorus 1', 'Chorus 2', 'Chorus 3'):
    for k in range(16): chorus_rg(START[key] + k, k)
    # twin leads answer the voice in the bars where it holds (bars 3-4, 11-12 of each chorus)
    for kk in (2, 10):
        seq = [(0, 6, 'E5'), (6, 2, 'C#5'), (8, 4, 'A4')]
        line(l1, START[key] + kk + 1, seq, GHO + 16, lo=0, hi=15)
for k in range(8): gallop(START['Interlude'] + k, k)
twin(START['Interlude'], range(8), ACC)
hemi(START['Bridge'], 16)
for k in range(16): gallop(START['Solo'] + k, k)
SOLO = [('G#4', 'B4', 'C#5'), ('E5', 'D#5', 'C#5'), ('E5', 'C#5', 'A4'), 'RUNUP',
        ('C#5', 'E5', 'G#5'), ('F#5', 'E5', 'C#5'), ('E5', 'C#5', 'A4'), ('D#5',),
        ('G#5', 'F#5', 'E5'), ('C#5', 'E5', 'G#5'), ('A5', 'G#5', 'E5'), 'RUNDOWN']
RUNUP = ['F#4', 'G#4', 'A4', 'B4', 'C#5', 'D#5', 'E5', 'F#5', 'E5', 'D#5', 'C#5', 'B4']
RUNDOWN = ['F#5', 'E5', 'D#5', 'C#5', 'B4', 'A4', 'G#4', 'F#4', 'E4', 'D#4', 'E4', 'F#4']
for k, s in enumerate(SOLO):          # lead restricted to one rhythmic cell, broken only by the runs (RRG L19)
    bar = START['Solo'] + k
    if s == 'RUNUP' or s == 'RUNDOWN':
        line(l1, bar, [(i, 1, p) for i, p in enumerate(RUNUP if s == 'RUNUP' else RUNDOWN)], MED, lo=0, hi=18)
    else:
        line(l1, bar, cell(list(s)), ACC, lo=0, hi=18)
twin(START['Solo'] + 12, range(4, 8), ACC)
for k in range(4): gallop(START['Outro'] + k, k)
twin(START['Outro'], range(4), ACC)
for k in range(4, 7): strum(rg, START['Outro'] + k, 'X-----------', PV, ring=True)
strum(rg, START['Outro'] + 7, 'X-..........', PV)
line(l1, START['Outro'] + 4, [(0, 36, 'G#4')], MED)
line(l2, START['Outro'] + 4, [(0, 36, 'C#5')], GHO + 16)

# ---------------- voice ----------------
VA = [(4, 4, 'C#4'), (8, 4, 'C#4'), (12, 4, 'E4'), (16, 2, 'D#4'), (18, 2, 'C#4'), (20, 4, 'B3'), (24, 12, 'C#4')]
VB = [(4, 4, 'E4'), (8, 4, 'E4'), (12, 4, 'G#4'), (16, 2, 'F#4'), (18, 2, 'E4'), (20, 4, 'D#4'), (24, 12, 'E4')]
VC = [(4, 4, 'C#4'), (8, 4, 'C#4'), (12, 4, 'E4'), (16, 4, 'E4'), (20, 4, 'F#4'), (24, 12, 'D#4')]
VD = [(4, 4, 'C#4'), (8, 4, 'C#4'), (12, 4, 'A3'), (16, 4, 'C#4'), (20, 4, 'E4'), (24, 12, 'D#4')]
VE = [(4, 4, 'E4'), (8, 4, 'E4'), (12, 4, 'C#4'), (16, 4, 'E4'), (20, 4, 'G#4'), (24, 12, 'F#4')]
PA = [(0, 8, 'C#4'), (8, 8, 'E4'), (16, 8, 'A4'), (24, 8, 'F#4'), (32, 16, 'D#4')]
PB = [(0, 8, 'C#4'), (8, 8, 'F#4'), (16, 8, 'A4'), (24, 8, 'G#4'), (32, 16, 'B4')]
CA = [(0, 6, 'G#4'), (6, 2, 'A4'), (8, 4, 'B4'), (12, 6, 'B4'), (18, 18, 'C#5')]
CB = [(0, 6, 'G#4'), (6, 2, 'F#4'), (8, 4, 'E4'), (12, 6, 'G#4'), (18, 2, 'G#4'), (20, 16, 'F#4')]
CC = [(0, 4, 'F#4'), (4, 2, 'F#4'), (6, 2, 'G#4'), (8, 4, 'A4'), (12, 4, 'B4'), (16, 2, 'A4'), (18, 18, 'F#4')]
CC3 = [(0, 4, 'F#4'), (4, 2, 'F#4'), (6, 2, 'G#4'), (8, 4, 'A4'), (12, 4, 'B4'), (16, 2, 'A4'), (18, 30, 'G#4')]
BRA = [(0, 8, 'C#4'), (8, 8, 'E4'), (16, 8, 'G#4'), (24, 8, 'A4'), (32, 16, 'E4')]
BRB = [(0, 8, 'D#4'), (8, 8, 'F#4'), (16, 8, 'B4'), (24, 8, 'G#4'), (32, 16, 'C#4')]
BRC = [(0, 8, 'C#4'), (8, 8, 'F#4'), (16, 8, 'A4'), (24, 8, 'G#4'), (32, 16, 'D#4')]
BRD = [(0, 8, 'C#4'), (8, 8, 'E4'), (16, 8, 'A4'), (24, 8, 'B4'), (32, 16, 'F#4')]

def sing_section(b0, tmpls, texts, step=4):
    for k, (t, x) in enumerate(zip(tmpls, texts)):
        ly.sing(bs(b0 + step * k), [(N(p), ln, off) for off, ln, p in t], x)
V1 = ['Snow came down for sev-en days', 'roof-beams groan-ing, ra-vens gone', 'Mi-ra heard the moun-tain',
      'crack-ing like a fro-zen bone', 'Wake the old and child-ren', "light the tor-ches, let's go"]
V2 = ['Up the gul-ly, wolves be-hind', 'eyes like em-bers in the trees', 'old men cry to turn back',
      "Mi-ra says there's no re-treat", "sings the old shep-herd's song", 'high in-to the white-out']
VT = [VA, VB, VC, VA, VD, VE]
CHT = ['Through the Hol-low Pass', 'fol-low the light I hold', 'Through the Hol-low Pass', "or we're bur-ied in the snow"]
sing_section(START['Verse 1'], VT, V1)
sing_section(START['Pre 1'], [PA, PB], ['Hear the moun-tain call', 'wait-ing for the fall'])
sing_section(START['Chorus 1'], [CA, CB, CA, CC], CHT)
sing_section(START['Verse 2'], VT, V2)
sing_section(START['Pre 2'], [PA, PB], ['Stone and ice will fall', 'run be-fore it falls'])
sing_section(START['Chorus 2'], [CA, CB, CA, CC], CHT)
sing_section(START['Bridge'], [BRA, BRB, BRC, BRD], ['Then the thun-der comes', 'white wall from the peak',
                                                     'last one through the gate', 'Mi-ra does not speak'])
sing_section(START['Chorus 3'], [CA, CB, CA, CC3], CHT[:3] + ['and the moun-tain lets us go'])

# ---------------- bass: doubles the guitar's accents (same note, an octave down), fills its rests ----------------
L.mark_low(rg)
stats = {}
for key, n, _ in FORM:
    stats[key] = L.bass_follow(ba, [rg], range(START[key], START[key] + n), SCALE, 25, 40, strong=ACC, home=28,
                               src='gtr', fill_every=2 if key in ('Pre 1', 'Pre 2', 'Bridge') else 4)
print('bass', stats)

# ---------------- drums ----------------
def kick_from(bar, thr=ACC, chug=False):
    a = bs(bar); s = ['.'] * 12
    for e in rg.ev:
        if a <= e['start'] < a + 12 and (e['vel'] >= thr or (chug and e.get('palm'))): s[e['start'] - a] = 'X'
    return ''.join(s)
for key, n, _ in FORM:
    for k in range(n):
        bar = START[key] + k; last = k == n - 1
        if key == 'Intro' and k < 8:
            rows = {T3: 'x...x...x...', K: 'X...........'} if k < 4 else {RD: 'x...x...x...', K: 'X.......X...', SN: '........x...'}
            if k == 7: rows = {SN: 'x.x.xxxxXXXX', K: 'X...X...X...'}
        elif key in ('Intro', 'Verse 1', 'Verse 2', 'Interlude', 'Solo', 'Outro'):
            rows = {HH if key.startswith('Verse') else RD: 'x...x...x...', SN: '........X...', K: kick_from(bar, chug=True)}
            if k % 2 == 1: rows[HH if key.startswith('Verse') else RD] = 'x...x...x.x.'
            if k % 4 == 3: rows[HO] = '........x...'
            if key.startswith('Verse') and k % 8 == 7: rows[CR] = '........X...'
            if key == 'Outro' and k >= 4:
                rows = {CR: 'X...........', K: 'X...........'} if k in (4, 7) else {RD: 'x...x...x...', K: 'X...........'}
        elif key.startswith('Pre') or key == 'Bridge':
            rows = {RD: 'x...x...x...', SN: '........X...', K: kick_from(bar)}         # kick = 2-beat hemiola, snare keeps 3/4
            if key == 'Bridge' and k < 4: rows = {T3: 'x...x...x...', K: kick_from(bar)}
        else:
            rows = {CR if k % 4 == 0 else HO: 'x...x...x...', SN: '....X...X...' if k % 2 else '........X...',
                    K: kick_from(bar)}
        if last and key in ('Verse 1', 'Verse 2', 'Pre 1', 'Pre 2', 'Chorus 1', 'Chorus 2', 'Bridge', 'Solo', 'Interlude'):
            rows = {SN: 'x.x.x.xxXXXX', K: 'X.......X...', T2: '..x.x.......'}
        if k == 0 and key not in ('Intro',): rows[CR] = 'X' + rows.get(CR, '.' * 12)[1:]
        drum(dr, bar, rows)

L.finish(OUT, 'Hollow Pass', TEMPO,
         [('Rhythm Guitar', GTR, 30, 0, rg, False), ('Lead Guitar 1', GTR, 29, 1, l1, False),
          ('Lead Guitar 2 (harmony)', GTR, 29, 2, l2, False), ('Bass', BASS, 34, 3, ba, False),
          ('Drums', [0] * 6, 0, 9, dr, True), ('Voice', VOX, 53, 4, vo, False)],
         lyrics=(6, ly.lyrics_string()),
         cfg=dict(scale=SCALE, bass_track=4, rhythm_tracks=[1], drum_track=5, vocal=True, strong_vel=111))
