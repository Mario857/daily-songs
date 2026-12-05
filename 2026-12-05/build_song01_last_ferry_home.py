"""Song 01 (2026-12-05): 'Last Ferry Home' - pop rock storytelling song.
Ab major, 138 BPM, 4/4, Eb standard tuning (guitar plays open A/D/E-family shapes a half step down,
which sound as Ab/Db/Eb).  104 bars = 3:00.9."""
import sys
sys.path.insert(0, '/workspace/songs/2026-12-05')
import gpcore
from gpcore import *
import songlib as L
from songlib import N, bs, setH, strum, line, drum, K, SN, SS, HH, HO, CR, RD, T1, T2, T3, PH

TEMPO = 138
SCALE = [8, 10, 0, 1, 3, 5, 7]                 # Ab Bb C Db Eb F G
GTR = [63, 58, 54, 49, 44, 39]                 # Eb standard (high -> low)
BASS = [42, 37, 32, 27]
VOX = [64, 59, 55, 50, 45, 40]
OUT = '/workspace/songs/2026-12-05/01_Last_Ferry_Home_pop-rock_Ab-major_Eb-standard.gp5'

reset()
SEC = {}
for name, n in (('Intro (ferry-horn hook)', 8), ('Verse 1', 16), ('Pre-chorus 1', 8), ('Chorus 1', 8),
                ('Interlude (hook)', 4), ('Verse 2', 16), ('Pre-chorus 2', 8), ('Chorus 2', 8),
                ('Bridge (half-time)', 8), ('Chorus 3 (double)', 16), ('Outro (hook)', 4)):
    SEC[name.split(' (')[0]] = section(name, n) + 0
START = {}
b = 1
for name, n in (('Intro', 8), ('Verse 1', 16), ('Pre 1', 8), ('Chorus 1', 8), ('Interlude', 4), ('Verse 2', 16),
                ('Pre 2', 8), ('Chorus 2', 8), ('Bridge', 8), ('Chorus 3', 16), ('Outro', 4)):
    START[name] = b; b += n
NB = L.nbars(); assert NB == 104

# ---------------- harmony (syncopated chord changes on the 'and of 4' in the chorus: RRG L12) -------------
CHORUS_H = ['Ab', [(0, 'Eb'), (14, 'Fm')], 'Fm', [(0, 'Db'), (14, 'Ab')], 'Ab', [(0, 'Eb'), (14, 'Db')], 'Db',
            [(0, 'Ebsus4'), (8, 'Eb')]]
VERSE_H = ['Fm', 'Db', 'Ab', 'Eb', 'Fm', 'Db', 'Bbm', [(0, 'Ebsus4'), (8, 'Eb')]]
PRE_H = ['Bbm', 'Db', 'Fm', 'Eb', 'Bbm', 'Db', 'Eb', 'Eb']
BRIDGE_H = ['Fm', 'Cm', 'Db', 'Eb', 'Fm', 'Cm', 'Db', [(0, 'Ebsus4'), (8, 'Eb')]]
setH(START['Intro'], CHORUS_H)
setH(START['Verse 1'], VERSE_H * 2); setH(START['Pre 1'], PRE_H); setH(START['Chorus 1'], CHORUS_H)
setH(START['Interlude'], ['Ab', 'Eb', 'Fm', 'Db'])
setH(START['Verse 2'], VERSE_H * 2); setH(START['Pre 2'], PRE_H); setH(START['Chorus 2'], CHORUS_H)
setH(START['Bridge'], BRIDGE_H); setH(START['Chorus 3'], CHORUS_H * 2)
setH(START['Outro'], ['Ab', 'Eb', 'Db', 'Ab'])
assert len(L.H) == NB

# shape frets (high -> low), Eb standard so 'A shape' sounds Ab etc.
VOIC = {'Ab': [0, 2, 2, 2, 0, 'x'], 'Db': [2, 3, 2, 0, 'x', 'x'], 'Eb': [0, 0, 1, 2, 2, 0],
        'Ebsus4': [0, 0, 2, 2, 2, 0], 'Fm': [2, 2, 2, 4, 4, 2], 'Bbm': [2, 3, 4, 4, 2, 'x'],
        'Cm': [4, 5, 6, 6, 4, 'x']}

rg = TrackBuilder(GTR, 'Rhythm Guitar')
ac = TrackBuilder(GTR, 'Acoustic Guitar')
ld = TrackBuilder(GTR, 'Lead Guitar')
ba = TrackBuilder(BASS, 'Bass')
dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(VOX, 'Voice')
ly = LyricPlacer(vo)

# ---------------- THEME: the 'ferry horn' hook (dotted-eighth + 16th and Scotch-snap cells) ----------------
M_A = [(0, 3, 'Eb5'), (3, 1, 'F5'), (4, 4, 'Eb5'), (8, 1, 'C5'), (9, 3, 'Db5'), (12, 4, 'C5')]      # over Ab
M_B = [(0, 3, 'Bb4'), (3, 1, 'C5'), (4, 4, 'Bb4'), (8, 6, 'G4')]                                    # over Eb
M_C = [(0, 3, 'Ab4'), (3, 1, 'Bb4'), (4, 4, 'C5'), (8, 1, 'Eb5'), (9, 3, 'Db5'), (12, 4, 'C5')]     # over Fm
M_D = [(0, 3, 'Bb4'), (3, 1, 'Ab4'), (4, 12, 'F4')]                                                 # over Db
M_D2 = [(0, 3, 'F5'), (3, 1, 'Eb5'), (4, 4, 'Db5'), (8, 1, 'Bb4'), (9, 3, 'Ab4'), (12, 4, 'F4')]    # over Db
M_E = [(0, 8, 'Ab4'), (8, 8, 'G4')]                                                                  # Ebsus4 -> Eb
def hook(bar, parts, vel=MED):
    for k, p in enumerate(parts):
        line(ld, bar + k, p, vel, lo=4, hi=15)

# ---------------- rhythm patterns ----------------
# chorus: rests are part of the rhythm (RRG L13), accents (L3), anticipation on the 'and of 4' (L12)
CH2 = 'X-.x--X-..x-X-.x' + 'X-.x--X-..x-..X-'
CH2b = '--.x--X-..x-X-.x' + 'X-.x--X-..x-..X-'
CHORUS_RG = CH2 + CH2b + CH2b + '--.x--X-..x-X-.x' + 'X---x-X-X-.-X---'
VERSE_E = 'P-.pp-..P-.pp-..'          # palm-muted chug hook with rests (RRG L6, L13)
VERSE_E4 = 'P-.pp-..P-.p.-X-'          # 4th-bar variation
def acoustic_pps(bar, vel=MED):
    """'pick - pick - strum' (RRG L16): two lowest strings picked, then the rest strummed."""
    c = L.chord_at(bar, 0); sh = ac.shape(VOIC[c]); sh = sorted(sh)
    low, nxt, top = sh[-1], sh[-2], sh[:-2]
    s = bs(bar)
    for o in (0, 8):
        cc = L.chord_at(bar, o); sh2 = sorted(ac.shape(VOIC[cc]))
        ac.put(s + o, 2, [sh2[-1]], ACC, ring=True, **({'text': cc} if o == 0 or cc != c else {}))
        ac.put(s + o + 2, 2, [sh2[-2]], MED, ring=True)
        ac.put(s + o + 4, 2 if o == 0 else 2, sh2[:-2], MED, ring=True)
        ac.put(s + o + 6, 2, sh2[:3], GHO, ring=True)

# Intro: 1-4 held chords + hook; 5-8 full band
for k in range(4):
    strum(rg, START['Intro'] + k, 'X---------x-----', VOIC, ring=True)
strum(rg, START['Intro'] + 4, CH2 + CH2b, VOIC)
hook(1, [M_A, M_B, M_C, M_D]); hook(5, [M_A, M_B, M_D2, M_E], ACC)
for k in range(4, 8):
    strum(ac, START['Intro'] + k, 'X-x-x-xgX-x-x-xg', VOIC)

def verse(b0, second=False):
    for k in range(16):
        acoustic_pps(b0 + k)
        if second or k >= 8:
            strum(rg, b0 + k, VERSE_E4 if k % 4 == 3 else VERSE_E, VOIC)
verse(START['Verse 1']); verse(START['Verse 2'], True)

def pre(b0):
    for k in range(8):
        bar = b0 + k
        if k < 6:
            strum(rg, bar, 'x-x-x-x-x-x-x-x-' if k % 2 == 0 else 'x-x-x-x-x-x-..X-', VOIC)
            strum(ac, bar, 'X-x-x-xgX-x-x-xg', VOIC)
        elif k == 6:
            strum(rg, bar, 'p-p-p-p-p-p-p-p-', VOIC)       # crescendo (RRG L15): palm mute opens up
            strum(ac, bar, 'x-x-x-x-X-x-X-x-', VOIC)
        else:
            strum(rg, bar, 'p-p-x-x-X-X-X...', VOIC)       # stop before the anacrusis into the chorus
            strum(ac, bar, 'X-X-X-X-X-X-X...', VOIC)
pre(START['Pre 1']); pre(START['Pre 2'])

def chorus(b0, n=8):
    for r in range(n // 8):
        strum(rg, b0 + 8 * r, CHORUS_RG, VOIC)
        for k in range(8):
            strum(ac, b0 + 8 * r + k, 'X-x-x-xgX-x-x-xg', VOIC)
chorus(START['Chorus 1']); chorus(START['Chorus 2']); chorus(START['Chorus 3'], 16)

# interlude + outro hook
strum(rg, START['Interlude'], CH2 + CH2b, VOIC)
hook(START['Interlude'], [M_A, M_B, M_C, M_D], ACC)
strum(rg, START['Outro'], CH2 + 'X---------------' + 'X---------------', VOIC)
for k in range(3):
    strum(ac, START['Outro'] + k, 'X-x-x-xgX-x-x-xg', VOIC)
strum(ac, START['Outro'] + 3, 'X---------------', VOIC, ring=True)
hook(START['Outro'], [M_A, M_B, M_D2, [(0, 16, 'Eb5')]], ACC)

# Bridge: strip back - acoustic only + clean held chords, half-time
for k in range(8):
    bar = START['Bridge'] + k
    acoustic_pps(bar)
    if k >= 4:
        strum(rg, bar, 'x-------x-------', VOIC, ring=True)

# lead answers in the chorus gaps (call & response with the voice; L19 late entries)
ANS = {'Eb': [(20 - 16, 2, 'G4'), (6, 2, 'Bb4'), (8, 2, 'C5'), (10, 4, 'Bb4')],
       'Db': [(4, 2, 'F4'), (6, 2, 'Ab4'), (8, 2, 'Bb4'), (10, 4, 'Ab4')]}
for c0 in (START['Chorus 1'], START['Chorus 2'], START['Chorus 3'], START['Chorus 3'] + 8):
    line(ld, c0 + 1, ANS['Eb'], GHO + 16, lo=4, hi=15)
    line(ld, c0 + 3, ANS['Db'], GHO + 16, lo=4, hi=15)
    line(ld, c0 + 5, ANS['Eb'], GHO + 16, lo=4, hi=15)
# verse 2 fills at line ends (vocal holds/rests)
for k in (1, 5, 9, 13):
    line(ld, START['Verse 2'] + k, [(8, 2, 'Db5'), (10, 2, 'Bb4'), (12, 4, 'Ab4')], GHO + 16, lo=4, hi=15)
for k in (3, 11):
    line(ld, START['Verse 2'] + k, [(8, 2, 'Eb5'), (10, 2, 'Db5'), (12, 4, 'Bb4')], GHO + 16, lo=4, hi=15)

# ---------------- voice ----------------
VA = [(2, 2, 'Ab3'), (4, 2, 'C4'), (6, 2, 'C4'), (8, 3, 'Eb4'), (11, 1, 'Db4'), (12, 2, 'C4'), (14, 6, 'Ab3')]
VB = [(2, 2, 'C4'), (4, 2, 'Eb4'), (6, 2, 'Eb4'), (8, 3, 'F4'), (11, 1, 'Eb4'), (12, 8, 'C4')]
VA2 = [(2, 2, 'Ab3'), (4, 2, 'C4'), (6, 2, 'C4'), (8, 3, 'Eb4'), (11, 1, 'F4'), (12, 4, 'Eb4'), (16, 4, 'Db4')]
VC = [(0, 2, 'F4'), (2, 2, 'F4'), (4, 2, 'Eb4'), (6, 2, 'Db4'), (8, 2, 'Db4'), (10, 2, 'C4'), (12, 4, 'Db4'), (16, 8, 'Bb3')]
PA = [(0, 2, 'Db4'), (2, 2, 'Db4'), (4, 2, 'F4'), (6, 4, 'F4'), (10, 2, 'Eb4'), (12, 8, 'Db4')]
PB = [(0, 2, 'C4'), (2, 2, 'C4'), (4, 2, 'F4'), (6, 4, 'F4'), (10, 4, 'Eb4'), (16, 6, 'G4')]
PA2 = [(0, 2, 'F4'), (2, 2, 'F4'), (4, 2, 'Ab4'), (6, 4, 'Ab4'), (10, 2, 'G4'), (12, 8, 'F4')]
PC = [(0, 2, 'Eb4'), (2, 2, 'Eb4'), (4, 2, 'F4'), (6, 6, 'G4'), (12, 4, 'F4'), (16, 8, 'Eb4')]
CA = [(0, 3, 'Eb4'), (3, 1, 'F4'), (4, 4, 'Eb4'), (8, 1, 'C4'), (9, 3, 'Bb3'), (12, 6, 'C4')]
CB = [(0, 3, 'C4'), (3, 1, 'Eb4'), (4, 2, 'F4'), (6, 2, 'Eb4'), (8, 2, 'C4'), (10, 2, 'Bb3'), (12, 8, 'Ab3')]
CA2 = [(0, 3, 'Eb4'), (3, 1, 'F4'), (4, 4, 'Eb4'), (8, 1, 'C4'), (9, 3, 'Bb3'), (12, 6, 'Eb4')]
CC = [(0, 3, 'F4'), (3, 1, 'Eb4'), (4, 2, 'Db4'), (6, 2, 'Bb3'), (8, 3, 'Db4'), (11, 1, 'Eb4'), (12, 12, 'Eb4')]
BA = [(2, 2, 'C4'), (4, 2, 'C4'), (6, 2, 'C4'), (8, 2, 'Ab3'), (10, 2, 'Bb3'), (12, 2, 'C4'), (14, 2, 'Bb3'), (16, 8, 'Eb4')]
BB = [(2, 2, 'Db4'), (4, 2, 'Db4'), (6, 2, 'F4'), (8, 2, 'Eb4'), (10, 2, 'Db4'), (12, 4, 'F4'), (16, 8, 'Eb4')]

def vline(bar, tmpl, text):
    ly.sing(bs(bar), [(N(p), ln, off) for off, ln, p in tmpl], text)

def sing_section(b0, tmpls, texts):
    for k, (t, x) in enumerate(zip(tmpls, texts)):
        vline(b0 + 2 * k, t, x)

V1 = ['Twelve long months of cold con-crete', 'a crane a-bove the Rhine', "Moth-er's let-ters in my coat",
      'still count-ing days to Christ-mas time', 'Three trains and a mid-night bus', 'rain on the coast-al road',
      'Split is shi-ning in the dark', 'and the old sta-tion clock says nine']
V2 = ['An-te at the wheel-house door', 'we sat in school as boys', 'Sees me wa-ving from the stones',
      'pulls the throt-tle back, drops the ramp', 'Salt and die-sel, seag-ulls cry', 'the cit-y falls a-way',
      'Is-land ri-sing in the black', 'one win-dow burn-ing on the hill']
P1 = ['Phone is dead, no sig-nal', 'bag on my shoul-der, run', 'Down the ri-va, cal-ling', 'rope is off the bol-lard']
P2 = ['Twelve months I have missed her', 'smell of bread and pine-wood', 'Ma-ma, I am co-ming', 'An-te, take me o-ver']
C1 = ['Hold the last fer-ry home', 'where the har-bour lights are low', 'Hold the last fer-ry home', 'light the wa-ter, bring me home']
C3b = ['Hold the last fer-ry home', 'An-te, ring the bell for me', 'Hold the last fer-ry home', 'Ma-ma, I am co-ming home']
BR = ['Ev-ery Ju-ly I said next year', 'ev-ery call a lit-tle less', 'I sent mon-ey, I sent pho-tos', 'but I nev-er sent my-self']
VT = [VA, VB, VA2, VC] * 2
sing_section(START['Verse 1'], VT, V1); sing_section(START['Pre 1'], [PA, PB, PA2, PC], P1)
sing_section(START['Chorus 1'], [CA, CB, CA2, CC], C1)
sing_section(START['Verse 2'], VT, V2); sing_section(START['Pre 2'], [PA, PB, PA2, PC], P2)
sing_section(START['Chorus 2'], [CA, CB, CA2, CC], C1)
sing_section(START['Bridge'], [BA, BB, BA, BB], BR)
sing_section(START['Chorus 3'], [CA, CB, CA2, CC], C1)
sing_section(START['Chorus 3'] + 8, [CA, CB, CA2, CC], C3b)

# ---------------- bass: doubles the rhythm guitar's strong attacks, fills its rests ----------------
stats = {}
ORDER = ['Intro', 'Verse 1', 'Pre 1', 'Chorus 1', 'Interlude', 'Verse 2', 'Pre 2', 'Chorus 2', 'Bridge', 'Chorus 3', 'Outro']
LEN = {'Intro': 8, 'Verse 1': 16, 'Pre 1': 8, 'Chorus 1': 8, 'Interlude': 4, 'Verse 2': 16, 'Pre 2': 8,
       'Chorus 2': 8, 'Bridge': 8, 'Chorus 3': 16, 'Outro': 4}
for name in ORDER:
    b0 = START[name]
    if name == 'Verse 1':
        st1 = L.bass_follow(ba, [ac], range(b0, b0 + 8), SCALE, 27, 44, strong=ACC, home=31)
        st2 = L.bass_follow(ba, [rg], range(b0 + 8, b0 + 16), SCALE, 27, 44, strong=ACC, home=31)
        stats[name] = (st1, st2)
    elif name == 'Bridge':
        stats[name] = L.bass_follow(ba, [ac], range(b0, b0 + 8), SCALE, 27, 44, strong=ACC, home=31)
    elif name == 'Pre 1' or name == 'Pre 2':
        stats[name] = L.bass_follow(ba, [rg], range(b0, b0 + 8), SCALE, 27, 44, strong=MED, home=31, fill_every=2)
    else:
        stats[name] = L.bass_follow(ba, [rg], range(b0, b0 + LEN[name]), SCALE, 27, 44, strong=ACC, home=31)
print('bass', stats)

# ---------------- drums ----------------
def kick_from(tb, bar, thr=ACC):
    a = bs(bar)
    s = ['.'] * 16
    for e in tb.ev:
        if a <= e['start'] < a + 16 and e['vel'] >= thr: s[e['start'] - a] = 'X'
    return ''.join(s)
for bar in range(1, NB + 1):
    sec = max((n for n in ORDER if START[n] <= bar), key=lambda n: START[n])
    k = bar - START[sec]; last = k == LEN[sec] - 1; first = k == 0
    if sec == 'Intro' and k < 4:
        drum(dr, bar, {HH: 'x.g.x.g.x.g.x.g.', K: 'X.......X.......' if k < 3 else 'X.......X...X.X.'})
        continue
    if sec in ('Verse 1', 'Verse 2'):
        rows = {HH: 'x.g.x.g.x.g.x.g.', SS if sec == 'Verse 1' else SN: '....x.......x...',
                K: kick_from(rg, bar) if (sec == 'Verse 2' or k >= 8) else 'X.......X.......'}
        if k % 2 == 1: rows[K] = rows[K][:10] + 'X' + rows[K][11:] if rows[K][10] == '.' else rows[K]
        if k % 4 == 3: rows[HO] = '..............x.'; rows[HH] = 'x.g.x.g.x.g.x...'
        if k % 8 == 7 and sec == 'Verse 1' and k < 15: rows[T2] = '..........x.x...'
    elif sec in ('Pre 1', 'Pre 2'):
        rows = {T3: 'x.x.x.x.x.x.x.x.', SN: '....x.......x...', K: 'X.......X.......'}
        if k == 6: rows = {T3: 'x.x.x.x.x.x.x.x.', SN: '....x...x...x.x.', K: 'X.......X.......'}
        if k == 7: rows = {SN: 'x.x.xxxxXXXX....', K: 'X...X...X.......'}
    elif sec in ('Chorus 1', 'Chorus 2', 'Chorus 3', 'Intro', 'Interlude', 'Outro'):
        kk = kick_from(rg, bar)
        rows = {HO if sec != 'Intro' else HH: '..x...x...x...x.', HH: 'x...x...x...x...', SN: '....X.......X...', K: kk}
        if k % 2 == 1 and kk[14] == 'X': rows[CR] = '..............X.'
        if sec == 'Outro' and k == 3: rows = {CR: 'X...............', K: 'X...............'}
    elif sec == 'Bridge':
        rows = {RD: 'x...x...x...x...', K: 'X.......' + ('..X.....' if k % 2 else '........'), SS: '........x.......'}
        if k >= 4: rows[SN] = '........X.......'; rows.pop(SS)
        if k == 7: rows = {SN: '........x.xxXXXX', K: 'X.......X.......', RD: 'x...x...........'}
    if first and sec not in ('Verse 1', 'Bridge'): rows[CR] = 'X' + rows.get(CR, '.' * 16)[1:]
    if last and sec in ('Verse 1', 'Verse 2', 'Chorus 1', 'Chorus 2', 'Interlude'):
        rows = dict(rows); rows[SN] = '....X.......' + 'xxXX'; rows[T2] = '........x.x.....'
        rows.pop(HO, None); rows.pop(SS, None)
    drum(dr, bar, rows)

L.finish(OUT, 'Last Ferry Home', TEMPO,
         [('Rhythm Guitar', GTR, 29, 0, rg, False), ('Acoustic Guitar', GTR, 25, 1, ac, False),
          ('Lead Guitar', GTR, 27, 2, ld, False), ('Bass', BASS, 34, 3, ba, False),
          ('Drums', [0] * 6, 0, 9, dr, True), ('Voice', VOX, 53, 4, vo, False)],
         lyrics=(6, ly.lyrics_string()),
         cfg=dict(scale=SCALE, bass_track=4, rhythm_tracks=[1], drum_track=5, vocal=True, strong_vel=111))
