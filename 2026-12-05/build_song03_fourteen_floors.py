"""Song 03 (2026-12-05): 'Fourteen Floors' - funk-rap groove with a rapped storytelling vocal and a sung hook.
Eb Dorian (Eb F Gb Ab Bb C Db; i7 - IV7 vamp), 96 BPM, 4/4 with two 2/4 turnaround bars,
D standard tuning (D G C F A D) guitar and bass.  72 x 4/4 + 2 x 2/4 = 3:02.5."""
import sys
sys.path.insert(0, '/workspace/songs/2026-12-05')
import gpcore
from gpcore import *
import songlib as L
from songlib import N, bs, blen, setH, strum, line, drum, K, SN, SS, HH, HO, PH, CR, RD, T1, T2, T3

TEMPO = 96
SCALE = [3, 5, 6, 8, 10, 0, 1]
GTR = [62, 57, 53, 48, 43, 38]          # D standard
BASS = [41, 36, 31, 26]
STD = [64, 59, 55, 50, 45, 40]          # keys / voice / synth tab layout
OUT = '/workspace/songs/2026-12-05/03_Fourteen_Floors_funk-rap_Eb-dorian_D-standard.gp5'

reset()
FORM = [('Intro', ['4/4'] * 4, 'Intro (hook riff)'), ('Hook 1', ['4/4'] * 8 + ['2/4'], 'Hook 1'),
        ('Verse 1', ['4/4'] * 16, 'Verse 1'), ('Hook 2', ['4/4'] * 8 + ['2/4'], 'Hook 2'),
        ('Verse 2', ['4/4'] * 16, 'Verse 2'), ('Breakdown', ['4/4'] * 8, 'Breakdown (half-time chant)'),
        ('Hook 3', ['4/4'] * 8, 'Hook 3'), ('Outro', ['4/4'] * 4, 'Outro')]
START, LEN = {}, {}
b = 1
for key, ms, title in FORM:
    bars(title, ms); START[key] = b; LEN[key] = len(ms); b += len(ms)
NB = L.nbars(); assert NB == 74

# harmony: Dorian i7 - IV7, chord changes pushed to the 'and of 4' in the hook (RRG L12)
HOOK_H = [[(0, 'Ebm7'), (14, 'Ab7')], [(0, 'Ab7'), (14, 'Ebm7')]] * 3 + ['Gb', [(0, 'Ab7'), (14, 'Ebm7')]]
VERSE_H = ['Ebm7', 'Ebm7', 'Ab7', 'Ab7'] * 3 + ['Ebm7', 'Ebm7', 'Bbm7', 'Ab7']
setH(START['Intro'], ['Ebm7', 'Ab7', 'Ebm7', [(0, 'Ab7'), (14, 'Ebm7')]])
setH(START['Hook 1'], HOOK_H + ['Ab7'])
setH(START['Verse 1'], VERSE_H)
setH(START['Hook 2'], HOOK_H + ['Ab7'])
setH(START['Verse 2'], VERSE_H)
setH(START['Breakdown'], ['Ebm7', 'Ebm7', 'Ab7', 'Ab7', 'Bbm7', 'Bbm7', 'Ab7', [(0, 'Ab7'), (14, 'Ebm7')]])
setH(START['Hook 3'], HOOK_H[:7] + ['Ab7'])
setH(START['Outro'], ['Ebm7', 'Ab7', 'Ebm7', 'Ebm7'])
assert len(L.H) == NB

# guitar shapes (high -> low frets, D standard): small top-string funk voicings
VOIC = {'Ebm7': [4, 4, 5, 3, 'x', 'x'], 'Ab7': [4, 3, 3, 'x', 'x', 'x'], 'Gb': [4, 4, 5, 6, 'x', 'x'],
        'Bbm7': [3, 4, 5, 'x', 'x', 'x']}
RH = {'Ebm7': ['Gb3', 'Bb3', 'Db4', 'Eb4'], 'Ab7': ['Gb3', 'C4', 'Eb4'], 'Gb': ['Gb3', 'Bb3', 'Db4'],
      'Bbm7': ['F3', 'Ab3', 'Db4']}

gt = TrackBuilder(GTR, 'Funk Guitar')
rh = TrackBuilder(STD, 'Rhodes')
ba = TrackBuilder(BASS, 'Bass')
dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(STD, 'Voice (rap + hook)')
sy = TrackBuilder(STD, 'Synth (doubles hook)')
ly = LyricPlacer(vo)

# ---------------- THE HOOK RIFF: syncopated sixteenths with percussive dead strums (k) ----------------
#   beat 1 '1 . k a', beat 2 '. k & .', beat 3 '1 . . a', beat 4 '. k & .' with the push on the 'and of 4'
HOOK_A = 'X-kx.kx-X-.x.kX-'
HOOK_B = '--kx.kx-X-.xk.X-'
HOOK_B4 = '--kx.kx-X-xxk.X-'          # small variation every 4th bar
def hook_gtr(b0, n, vel_scale=0):
    for k in range(n):
        pat = HOOK_A if k % 2 == 0 else (HOOK_B4 if k % 4 == 3 else HOOK_B)
        if k == 0: pat = 'X' + pat[1:]
        ev = strum(gt, b0 + k, pat, VOIC)
        for e in ev: e['vel'] = max(15, e['vel'] - vel_scale)

def rhodes_pad(bar, vel=GHO + 16):
    for s_, c in L.H[bar]:
        nxt = [x for x, _ in L.H[bar] if x > s_]
        end = nxt[0] if nxt else blen(bar)
        line(rh, bar, [(s_, end - s_, RH[c])], vel, ring=True)

def rhodes_stabs(bar):
    c = L.chord_at(bar, 0)
    line(rh, bar, [(6, 2, RH[c]), (11, 1, RH[c])], MED, stacc=True)

# verse riff: one line per chord written from the scale (no shape shifting), rests for the bass to answer
VR = {'Ebm7': [(0, 2, 'Eb3', {'vel': ACC}), (3, 1, 'Gb3'), (6, 2, 'Bb3'), (11, 1, 'Db4'), (12, 2, 'Bb3', {'vel': ACC}), (14, 1, 'Ab3'), (15, 1, 'Gb3')],
      'Ab7': [(0, 2, 'Ab3', {'vel': ACC}), (3, 1, 'C4'), (6, 2, 'Eb4'), (11, 1, 'Gb4'), (12, 2, 'Eb4', {'vel': ACC}), (14, 1, 'C4'), (15, 1, 'Bb3')],
      'Bbm7': [(0, 2, 'Bb3', {'vel': ACC}), (3, 1, 'Db4'), (6, 2, 'F4'), (11, 1, 'Db4'), (12, 2, 'F4', {'vel': ACC}), (14, 1, 'Db4'), (15, 1, 'Bb3')]}
VR_END = {'Ebm7': [(0, 2, 'Eb3', {'vel': ACC}), (3, 1, 'Gb3'), (6, 2, 'Bb3'), (12, 1, 'Db4', {'vel': ACC}), (13, 1, 'Eb4'), (14, 2, 'Gb4')],
          'Ab7': [(0, 2, 'Ab3', {'vel': ACC}), (3, 1, 'C4'), (6, 2, 'Eb4'), (12, 1, 'Gb4', {'vel': ACC}), (13, 1, 'Eb4'), (14, 2, 'C4')]}
def verse_gtr(b0):
    for k in range(16):
        bar = b0 + k; c = L.chord_at(bar, 0)
        seq = VR_END[c] if (k % 4 == 3 and c in VR_END) else VR[c]
        line(gt, bar, seq, MED, lo=0, hi=8, **({'text': c} if k % 2 == 0 or c == 'Bbm7' else {}))
        if k % 4 == 1:
            gt.put(bs(bar) + 9, 1, [(1, 0, 'dead'), (2, 0, 'dead'), (3, 0, 'dead')], GHO, stacc=True)

# ---------------- arrangement ----------------
hook_gtr(START['Intro'], 4, 32)
for k in range(4): rhodes_pad(START['Intro'] + k, GHO)
for key in ('Hook 1', 'Hook 2', 'Hook 3'):
    hook_gtr(START[key], 8)
    for k in range(8): rhodes_pad(START[key] + k)
for key in ('Hook 1', 'Hook 2'):
    tb_ = START[key] + 8                     # 2/4 stop bar (double metre): one stab, then silence
    line(gt, tb_, [(0, 2, [(1, 4), (2, 3), (3, 3)], {'vel': ACC, 'text': 'Ab7'})], ACC)
    line(rh, tb_, [(0, 2, RH['Ab7'])], MED)
for key in ('Verse 1', 'Verse 2'):
    verse_gtr(START[key])
    for k in range(16):
        if key == 'Verse 2' or k >= 8: rhodes_stabs(START[key] + k)
# breakdown: percussive gallop scratches (sixteenth 'gallop' 1 . & a with dead strums) + half-time stab on 3
for k in range(8):
    bar = START['Breakdown'] + k
    if k < 4: strum(gt, bar, 'k.kk....X-..k.kk', VOIC)
    else: strum(gt, bar, 'k.kk....X-..k.kk' if k < 7 else 'k.kk....X-..X-X-', VOIC)
    if k >= 4: rhodes_pad(bar, GHO)
hook_gtr(START['Outro'], 3, 16)
strum(gt, START['Outro'] + 3, 'X---------------', VOIC, ring=True)
for k in range(4): rhodes_pad(START['Outro'] + k, GHO)

# ---------------- voice: sung hook + rap flows ----------------
HK1 = [(0, 2, 'Db4'), (2, 2, 'Eb4'), (4, 4, 'Gb4'), (9, 1, 'Eb4'), (10, 2, 'Db4'), (12, 1, 'Bb3'), (13, 1, 'Db4'), (14, 6, 'Eb4')]
HK2 = [(0, 2, 'Gb4'), (2, 1, 'Eb4'), (3, 3, 'Db4'), (6, 2, 'Bb3'), (8, 1, 'Db4'), (9, 3, 'Eb4'), (12, 1, 'Db4'), (13, 1, 'Bb3'), (14, 6, 'C4')]
HK4 = [(0, 2, 'Gb4'), (2, 1, 'Eb4'), (3, 3, 'Db4'), (6, 2, 'Bb3'), (8, 1, 'Db4'), (9, 3, 'Eb4'), (12, 1, 'Db4'), (13, 1, 'Bb3'), (14, 6, 'Eb4')]
HOOK_TXT = ["Four-teen floors, I count 'em like bars", 'ev-ery step is a kick and a snare',
            "Four-teen floors, I count 'em like bars", "Gran-ny's on top and I'm al-most there"]
def sing_hook(b0):
    for k, (t, x) in enumerate(zip([HK1, HK2, HK1, HK4], HOOK_TXT)):
        notes = [(N(p), ln, off) for off, ln, p in t]
        ly.sing(bs(b0 + 2 * k), notes, x)
        line(sy, b0 + 2 * k, [(off, ln, N(p) + 12) for off, ln, p in t], GHO + 16, lo=0, hi=17)

# rap flow templates (sixteenth positions in a 4/4 bar): built from the sixteenth-note permutations
# ('1 e & a', '1 . & a' gallop, '1 e & .' reverse gallop, '. e & a' off-beat entries); the rhyme lands on beat 4 or its 'e'
FLOW = {4: [0, 4, 8, 12], 5: [0, 4, 8, 10, 12], 6: [2, 4, 6, 9, 10, 12], 7: [2, 3, 4, 6, 8, 10, 12],
        8: [0, 2, 3, 6, 8, 10, 11, 12], 9: [0, 2, 3, 4, 6, 8, 9, 10, 12], 10: [0, 1, 2, 4, 6, 7, 8, 10, 11, 12],
        11: [0, 1, 2, 3, 4, 6, 7, 8, 10, 11, 12], 12: [0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12]}
RAPP = {'Ebm7': ('Db4', 'Bb3', 'Gb3'), 'Ab7': ('C4', 'Ab3', 'Eb3'), 'Bbm7': ('Db4', 'Bb3', 'F3'), 'Gb': ('Db4', 'Bb3', 'Gb3')}
def syl(text): return [s for s in text.replace('-', ' ').split(' ') if s]
def rap(bar, text, late=False, final_hi=False):
    n = len(syl(text)); pos = list(FLOW[n])
    if late and pos[-1] + 1 <= 13 and pos[0] == 0: pos = [p + 1 for p in pos]      # 'fashionably late' entry (RRG L19)
    c = L.chord_at(bar, 0); acc, nor, fin = RAPP[c]
    notes = []
    for i, p in enumerate(pos):
        nxt = pos[i + 1] if i + 1 < len(pos) else min(14, p + 3, 16)
        if i == len(pos) - 1: m = acc if final_hi else fin
        elif p % 4 == 0: m = acc
        else: m = nor
        notes.append((N(m), nxt - p, p))
    ly.sing(bs(bar), notes, text)

V1 = ['E-le-va-tor broke in the spring of last year', "land-lord said a week, now it's Christ-mas, still here",
      'Gran-ny on four-teen with a bad left knee', 'so the gro-ce-ries ride on the back of me',
      'Milk in the left hand, rice in the right', 'con-crete stair-well with a flick-er-ing light',
      'First flight, kick drum, sec-ond flight, snare', 'ev-ery land-ing is a bar-line in the air',
      'Count to six-teen and I turn on the rail', 'write a rhyme on the wall where the paint is pale',
      'Ech-o comes back like a crowd in a hall', 'con-crete is the best stu-di-o of all',
      'Floor nine, neigh-bour shouts keep it down', 'floor ten, a kid starts to beat-box the sound',
      "Floor e-lev-en, there's a choir on the stairs", "I ain't e-ven tired, the beat's still there"]
V2 = ['Gran-ny o-pens up with the ra-di-o on', "sev-en-ty-nine and she's sing-ing a-long",
      'Says your grand-dad used to drum on this door', 'he would climb these same stairs back in sev-en-ty-four',
      "Puts a tin on the ta-ble, it's his old snare", "rust on the rim but the skin's still there",
      'Says take it down to the yard to-night', 'block par-ty, Christ-mas, the strings of light',
      "So I'm back down the stairs with a drum on my back", 'ev-ery floor that I pass adds a voice to the track',
      'Beat-box kid from ten, girl from nine with keys', 'choir from e-lev-en com-ing down by de-grees',
      'Ground floor, door o-pens, cold air bites', 'whole block sing-ing un-der Christ-mas lights',
      'Gran-ny at the win-dow, four-teen floors high', "I hit grand-dad's snare and she lights up the sky"]
BRK = ['One floor, two floor, keep it in time', 'three floor, four floor, ev-ery-bo-dy climb',
       "five, six, sev-en, eight, don't stop", "nine, ten, e-lev-en, we're near-ly at the top",
       'Twelve, thir-teen, breath-ing hard', "four-teen floors and we're still go-ing strong",
       'Gran-ny count it in', 'one, two, three, four']

sing_hook(START['Hook 1'])
for k, t in enumerate(V1): rap(START['Verse 1'] + k, t, late=k % 2 == 1)
sing_hook(START['Hook 2'])
for k, t in enumerate(V2): rap(START['Verse 2'] + k, t, late=k % 2 == 1)
for k, t in enumerate(BRK): rap(START['Breakdown'] + k, t, final_hi=k == 7)
sing_hook(START['Hook 3'])

# ---------------- bass: doubles the guitar's accents, fills the guitar's rests ----------------
stats = {}
for key, n in LEN.items():
    stats[key] = L.bass_follow(ba, [gt], range(START[key], START[key] + n), SCALE, 26, 41,
                               strong={'Intro': MED, 'Outro': 111}.get(key, ACC), home=30)
print('bass', stats)

# ---------------- drums ----------------
def kick_from(bar):
    a = bs(bar); s = ['.'] * blen(bar)
    for e in gt.ev:
        if a <= e['start'] < a + blen(bar) and e['vel'] >= ACC: s[e['start'] - a] = 'X'
    return ''.join(s)
for key, ms, _ in FORM:
    for k in range(len(ms)):
        bar = START[key] + k
        if ms[k] == '2/4':
            drum(dr, bar, {K: 'X.......', SN: '....xxXX', CR: 'X.......'}); continue
        kk = kick_from(bar)
        if key == 'Intro':
            rows = {HH: 'x.g.x.g.x.g.x.g.'}
            if k >= 2: rows[K] = kk
            if k == 3: rows[SN] = '............x.xx'
        elif key.startswith('Hook'):
            rows = {HH: 'xgxgxgxgxgxgxgxg', SN: '....X..g....X..g', K: kk}
            if k == 0: rows[CR] = 'X...............'
            if k % 4 == 3: rows[HO] = '..............x.'; rows[HH] = 'xgxgxgxgxgxgxg..'
            if k == 7 and key == 'Hook 3': rows[SN] = '....X.......XxXX'
        elif key.startswith('Verse'):
            rows = {HH: 'x.x.x.x.x.x.x.x.' if key == 'Verse 1' else 'x.xgx.xgx.xgx.xg', SN: '....X.......X...',
                    K: 'X.....' + ('.x' if k % 2 else '..') + '..X.....' if key == 'Verse 1' else kk}
            if k % 4 == 3: rows[SN] = '....X.......X..g'; rows[HO] = '..............x.'
            if k == 15: rows[SN] = '....X.......XxXX'; rows.pop(HO, None)
        elif key == 'Breakdown':
            rows = {HH: 'x...x...x...x...', SN: '........X.......', K: 'X.........X.....'}
            if k >= 4: rows[HH] = 'x.x.x.x.x.x.x.x.'
            if k == 7: rows = {SN: '........x.x.xxXX', K: 'X.......X.......'}
        elif key == 'Outro':
            rows = {HH: 'x.g.x.g.x.g.x.g.', SN: '....x.......x...', K: kk}
            if k == 3: rows = {CR: 'X...............', K: 'X...............'}
        drum(dr, bar, rows)

L.finish(OUT, 'Fourteen Floors', TEMPO,
         [('Funk Guitar', GTR, 27, 0, gt, False), ('Rhodes', STD, 4, 1, rh, False), ('Bass', BASS, 33, 2, ba, False),
          ('Drums', [0] * 6, 0, 9, dr, True), ('Voice (rap + hook)', STD, 53, 3, vo, False),
          ('Synth (doubles hook)', STD, 81, 4, sy, False)],
         lyrics=(5, ly.lyrics_string()),
         cfg=dict(scale=SCALE, bass_track=3, rhythm_tracks=[1], drum_track=4, vocal=True, strong_vel=111,
                  doubling_pairs=[[5, 6]]))
