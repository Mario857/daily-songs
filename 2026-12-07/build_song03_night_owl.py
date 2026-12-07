"""Song 03 (2026-12-07): 'Night Owl, 88.1' - trap-metal rap groove with rapped storytelling verses and a sung hook.
Bb natural minor (Bb C Db Eb F Gb Ab), 7-string guitar in standard B (B E A D G B E), 5-string B standard bass (808 role), 100 BPM, half-time snare on beat 3, 4/4.
76 bars x 16 slots = 3:02.4. A pirate-radio DJ on the 15th floor keeps broadcasting through a police raid.
Rhythm ideas: rap flows are sixteenth-note permutations per beat (sixteenth sheet); break = 5-sixteenth cycle (5:4 polymeter, Polymeter sheet)
in the bass and then the guitar over steady 4/4 drums, realigning every 5 bars; Tool-style bass-led trade; half-time 4/4 (Understanding Meter: quadruple)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
import songlib as L
from songlib import N, bs, blen, setH, line, drum, K, SN, SS, HH, HO, PH, CR, RD, T1, T2, T3

TEMPO = 100
SCALE = [10, 0, 1, 3, 5, 6, 8]
GTR = [64, 59, 55, 50, 45, 40, 35]            # 7-string standard B (high to low)
BASS = [43, 38, 33, 28, 23]                   # 5-string B standard
KEYT = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '03_Night_Owl_88-1_trap-metal-rap_Bb-minor_7string.gp5')
reset()
FORM = [('Intro', 4, 'Intro (riff + bell)'), ('Verse 1', 12, 'Verse 1'), ('Hook 1', 8, 'Hook 1'), ('Verse 2', 12, 'Verse 2'),
        ('Hook 2', 8, 'Hook 2'), ('Break', 10, 'Break: 5-cycle trade (5:4)'), ('Verse 3', 12, 'Verse 3'), ('Hook 3', 8, 'Final hook'), ('Outro', 2, 'Outro')]
START = {}; b = 1
for key, n, title in FORM:
    bars(title, ['4/4'] * n); START[key] = b; b += n
NB = L.nbars(); assert NB == 76, NB
VERSE_H = ['Bbm', 'Bbm', 'Gb', 'Ab'] * 3
HOOK_H = ['Bbm', 'Gb', 'Db', 'Ab'] * 2
setH(START['Intro'], ['Bbm'] * 4)
setH(START['Verse 1'], VERSE_H); setH(START['Hook 1'], HOOK_H); setH(START['Verse 2'], VERSE_H)
setH(START['Hook 2'], HOOK_H); setH(START['Break'], ['Bbm'] * 10); setH(START['Verse 3'], VERSE_H)
setH(START['Hook 3'], HOOK_H); setH(START['Outro'], ['Bbm'] * 2)
assert len(L.H) == NB
ROOT = {'Bbm': 'Bb2', 'Gb': 'Gb2', 'Db': 'Db2', 'Ab': 'Ab2'}
PW = {'Bbm': ['Bb2', 'F3', 'Bb3'], 'Gb': ['Gb2', 'Db3', 'Gb3'], 'Db': ['Db2', 'Ab2', 'Db3'], 'Ab': ['Ab2', 'Eb3', 'Ab3']}
gt = TrackBuilder(GTR, 'Guitar (7-string B)'); ky = TrackBuilder(KEYT, 'Keys (bell + pad)')
ba = TrackBuilder(BASS, 'Bass (5-string, 808 role)'); dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(KEYT, 'Voice (rap + hook)'); ly = LyricPlacer(vo)

def riff(bar, pat, vel_off=0, ring=False):
    """X power chord accent, p palm-muted single root, '-' hold"""
    c = L.chord_at(bar, 0); r = N(ROOT[c])
    for i, ch in enumerate(pat):
        if ch in '.-': continue
        j = i + 1
        while j < 16 and pat[j] == '-': j += 1
        extra = {'text': c} if i == 0 else {}
        if ch == 'X':
            line(gt, bar, [(i, j - i, [N(q) for q in PW[c]], {'vel': ACC - vel_off, 'accent': True, 'ring': ring, **extra})], lo=0, hi=12)
        else:
            line(gt, bar, [(i, j - i, r, {'vel': MED, 'palm': True, **extra})], lo=0, hi=12)
RV1 = 'X..p..p...p.....'            # 3+3+4 then rest (verse hook)
RV2 = 'X..p..p...p.p.X.'            # every 4th bar: push into the next bar
RVB = 'X..p..p...p..p.p'            # verse 3: extra chugs
RH = 'X-------X---X-X-'             # hook: open ringing chords on 1, 3, 4 and 4-and
RHV = 'X-------X---X-XX'
RI = 'X..p..p.X..p..p.'             # intro riff 3+3+2+3+3+2 (0,3,6,8,11,14)

# ---------- bell motif / pad (keys) ----------
BELL = [(0, 3, 'F5'), (3, 3, 'Db5'), (6, 2, 'Bb4'), (8, 3, 'Ab4'), (11, 3, 'F4'), (14, 2, 'Db5')]
BELL_C = {'Bbm': BELL}
def bell(bar, vel=MED):
    line(ky, bar, [(o, n, p, {'stacc': False}) for o, n, p in BELL], vel, lo=0, hi=19, ring=True)
PAD = {'Bbm': ['Bb3', 'Db4', 'F4'], 'Gb': ['Gb3', 'Bb3', 'Db4'], 'Db': ['Db4', 'F4', 'Ab4'], 'Ab': ['Ab3', 'C4', 'Eb4']}
def pad(bar, vel=GHO + 24):
    line(ky, bar, [(0, 16, [N(q) for q in PAD[L.chord_at(bar, 0)]])], vel, lo=0, hi=14, ring=True)

# ---------- arrangement: guitar, keys ----------
I, V1, H1, V2, H2, BK, V3, H3, OU = [START[k] for k in ('Intro', 'Verse 1', 'Hook 1', 'Verse 2', 'Hook 2', 'Break', 'Verse 3', 'Hook 3', 'Outro')]
for k in range(4):
    riff(I + k, RI if k >= 1 else RI, vel_off=16 if k == 0 else 0)
    if k < 2: bell(I + k)
for v in (V1, V2, V3):
    for k in range(12):
        riff(v + k, RV2 if k % 4 == 3 else (RVB if (v == V3 and k % 2 == 1) else RV1))
        if v != V1: pad(v + k, GHO + 8)
        if v == V2 and k % 4 == 3: bell(v + k, GHO + 24) if False else None
for h in (H1, H2, H3):
    for k in range(8):
        riff(h + k, RHV if k % 4 == 3 else RH, ring=True); pad(h + k)
    line(ky, h + 7, [(0, 2, 'F5')], GHO, lo=0, hi=19) if False else None
# break: bass leads with a 5-sixteenth cycle (bars 1-5), guitar takes the 5-cycle (bars 6-10)
CYC_B = [(0, 3, 'Bb1'), (3, 2, 'Db2')]
CYC_G = [(0, 3, 'Bb2'), (3, 2, 'Db3')]
def cycle(tb, b0, cyc, nbars_, vel=ACC, guitar=False):
    total = 16 * nbars_
    for rep in range(total // 5 + 1):
        for o, ln, p in cyc:
            st = bs(b0) + rep * 5 + o
            if st >= bs(b0) + total: continue
            ln = min(ln, bs(b0) + total - st)
            n = L.place(tb, N(p), 0, 12)
            tb.put(st, ln, [n], vel if o == 0 else MED, palm=guitar and o != 0, accent=(o == 0))
cycle(ba, BK, CYC_B, 5)
for k in range(5):                      # guitar bars 1-5: muted pulses only
    bar = BK + k
    line(gt, bar, [(0, 2, N('Bb2'), {'palm': True}), (8, 2, N('Bb2'), {'palm': True})], MED, lo=0, hi=12)
    if k == 3: line(ky, bar, [(0, 16, [N(q) for q in PAD['Bbm']])], GHO + 8, lo=0, hi=14, ring=True)
cycle(gt, BK + 5, CYC_G, 5, vel=ACC, guitar=True)
for k in range(5, 10):                  # bass bars 6-10: steady 4/4 roots (3+3+2 pulse) while the guitar runs the 5-cycle
    bar = BK + k
    for o, ln in ((0, 3), (3, 3), (6, 2), (8, 3), (11, 3), (14, 2)):
        ba.put(bs(bar) + o, ln, [L.place_near(ba, N('Bb1'), L.POS)], ACC if o in (0, 8) else MED)
    if k != 9: pad(bar, GHO + 8)
for k in range(10):
    if k in (4, 9):
        line(ky, BK + k, [(0, 2, 'Db5'), (2, 2, 'F5'), (4, 2, 'Ab5' if False else 'F5'), (6, 10, 'Db5')], MED, lo=0, hi=19, ring=True)
# outro
riff(OU, RI, vel_off=16); riff(OU + 1, 'X---------------', ring=True)
bell(OU, GHO + 24)
line(ky, OU + 1, [(0, 16, 'Bb4')], MED, lo=0, hi=19, ring=True)

# ---------- voice ----------
FLOW = {7: [2, 3, 4, 6, 8, 10, 12], 8: [0, 2, 3, 6, 8, 10, 11, 12], 9: [0, 2, 3, 4, 6, 8, 9, 10, 12], 10: [0, 1, 2, 4, 6, 7, 8, 10, 11, 12]}
RAPP = {'Bbm': ('F4', 'Db4', 'Bb3'), 'Gb': ('Db4', 'Bb3', 'Gb3'), 'Db': ('F4', 'Db4', 'Ab3'), 'Ab': ('Eb4', 'C4', 'Ab3')}
def syl(t): return [s for s in t.replace('-', ' ').split(' ') if s]
def rap(bar, text, late=False, final_hi=False):
    n = len(syl(text)); pos = list(FLOW[n])
    if late and pos[0] == 0 and pos[-1] + 1 <= 13: pos = [p + 1 for p in pos]
    c = L.chord_at(bar, 0); acc, nor, fin = RAPP[c]; notes = []
    for i, p in enumerate(pos):
        nxt = pos[i + 1] if i + 1 < len(pos) else min(14, p + 3, 16)
        m = (acc if final_hi else fin) if i == len(pos) - 1 else (acc if p % 4 == 0 else nor)
        notes.append((N(m), nxt - p, p))
    ly.sing(bs(bar), notes, text)
V1T = ['Fif-teenth floor of a tired tow-er block', 'a car bat-ter-y and a bro-ken clock', 'an-ten-na tied to the wa-ter tank',
       "ra-dio sta-tion that the cit-y can't find", 'Eight-y-eight point one on the dial', "I talk to the ones who can't sleep",
       'night nurse, cab-bie, bak-er, the kid', 'next door writ-ing in a note-book pad', 'I spin one rec-ord, then I say hel-lo',
       "name's Night Owl, I'm the on-ly voice you know", 'Mon-day to Sun-day, no li-cense, no bill', 'just a mic and the hum of the hill']
V2T = ['Hun-dred and ten call-ers on a Fri-day', 'ev-ery-one want-ing to talk their way', 'lone-ly man read me his wife\'s old po-em',
       'I turned the mu-sic down and let him go', 'Then the stair-well door and a heav-y boot', 'blue light sweep-ing on the wall',
       'in-spec-tor says kid, kill the sig-nal', 'I said sir, one more song, then I fold', 'He looked at the mic, looked at the sky',
       "said what's the song, I said you pick", 'he picked the one his dad used to hum', 'and I played it to the whole damn town']
V3T = ["Next week the sta-tion's in the pa-per", 'face-less he-ro of the fif-teenth floor', 'No fine, no cuffs, just a po-lite warn-ing',
       'and a let-ter from the town hall door', 'They gave me an hour on Sat-ur-day night', 'li-cense on pa-per, sig-nal in the light',
       'But I still climb the stairs af-ter mid-night', "'cause some-one's al-ways a-wake some-where", 'the kid next door has a rec-ord now',
       'his first line came on my show', 'tune in, this is Night Owl sign-ing on', 'this one goes out to the whole town']
for k, t in enumerate(V1T): rap(V1 + k, t, late=k % 2 == 1, final_hi=(k == 11))
for k, t in enumerate(V2T): rap(V2 + k, t, late=k % 2 == 0, final_hi=(k == 11))
for k, t in enumerate(V3T): rap(V3 + k, t, late=k % 2 == 1, final_hi=(k == 11))
HA = [(0, 3, 'F4'), (3, 3, 'F4'), (6, 2, 'Ab4'), (8, 3, 'F4'), (11, 3, 'Db4'), (14, 2, 'Eb4'), (16, 4, 'Db4'), (20, 10, 'Bb3')]
HB = [(0, 3, 'F4'), (3, 3, 'Ab4'), (6, 2, 'Ab4'), (8, 3, 'F4'), (11, 3, 'Db4'), (14, 2, 'F4'), (16, 3, 'Eb4'), (19, 3, 'C4'), (22, 10, 'Eb4')]
HD = [(0, 3, 'Ab4'), (3, 3, 'F4'), (6, 2, 'Db4'), (8, 3, 'F4'), (11, 3, 'Ab4'), (14, 2, 'Ab4'), (16, 4, 'Eb4'), (20, 10, 'Ab3')]
HT = ['Eight-y-eight point one, keep it on', "some-one's lis-ten-ing, you're not a-lone", 'Eight-y-eight point one, keep it on', 'turn the dial and the dark turns gold']
HT3 = HT[:3] + ["turn the dial and we're all back home"]
def hook(b0, texts):
    for k, (spec, t) in enumerate(zip([HA, HB, HA, HD], texts)):
        ly.sing(bs(b0 + 2 * k), [(N(p), n, o) for o, n, p in spec], t)
hook(H1, HT); hook(H2, HT); hook(H3, HT3)
ly.sing(bs(OU), [(N('F4'), 3, 0), (N('Db4'), 3, 3), (N('Bb3'), 10, 6)], 'Night Owl, out')

# ---------- bass (808 role): own long notes in hooks, push-only follow elsewhere ----------
stats = {}
for key, n, _ in FORM:
    b0 = START[key]
    if key == 'Break': continue
    if key.startswith('Hook'):
        for k in range(n):
            bar = b0 + k; c = L.chord_at(bar, 0); r = L.chord_root_fifth(c)
            root = L.nearest(r[0], 25, 47, 34); fifth = root + 7
            nc = L.chord_at(bar + 1, 0) if bar < NB else c
            nr = L.nearest(L.chord_root_fifth(nc)[0], 25, 47, root)
            push = [x for x in (nr - 2, nr - 1, nr + 2) if x % 12 in SCALE and 25 <= x <= 47][0] if nc != c else fifth
            pat = [(0, 8, root, ACC), (8, 4, root, ACC), (12, 2, fifth, MED), (14, 2, push, MED)] if k % 4 != 3 else \
                  [(0, 8, root, ACC), (8, 4, root, ACC), (12, 2, root + 12, MED), (14, 2, push, MED)]
            for o, ln, m, v in pat: ba.put(bs(bar) + o, ln, [L.place_near(ba, m, L.POS)], v)
        continue
    if key == 'Outro':
        ba.put(bs(b0), 16, [L.place_near(ba, N('Bb1'), L.POS)], ACC); ba.put(bs(b0 + 1), 16, [L.place_near(ba, N('Bb1'), L.POS)], ACC); continue
    stats[key] = L.bass_follow(ba, [gt], range(b0, b0 + n), SCALE, 25, 47, strong=ACC, home=34, min_gap=1, push_only=True)
print('bass', stats)

# ---------- drums: half-time (snare on beat 3), kick follows guitar/808 accents ----------
def kick_from(bar, thr=ACC):
    a = bs(bar); s = ['.'] * 16
    for tb in (gt, ba):
        for e in tb.ev:
            if a <= e['start'] < a + 16 and e['vel'] >= thr: s[e['start'] - a] = 'X'
    return ''.join(s)
HAT_A = 'x.xxx.xxx.xxx.x.'
HAT_B = 'x.x.x.x.x.x.xxxx'
for key, n, _ in FORM:
    for k in range(n):
        bar = START[key] + k; first = k == 0; lastb = k == n - 1
        if key == 'Intro':
            rows = {HH: 'x.x.x.x.x.x.x.x.', K: kick_from(bar)}
            if k >= 2: rows[SN] = '........X.......'
        elif key.startswith('Verse'):
            rows = {HH: HAT_A if k % 4 != 3 else HAT_B, SN: '........X.......', K: kick_from(bar)}
            if k % 4 == 3: rows[SS] = '..............g.'
            if first and key == 'Verse 1': rows[CR] = 'X' + '.' * 15
            if lastb and key == 'Verse 3': rows[T1] = '............xxxx'
        elif key.startswith('Hook'):
            rows = {RD: 'x.x.x.x.x.x.x.x.', SN: '........X.......', K: kick_from(bar)}
            if k % 4 == 0: rows[CR] = 'X' + '.' * 15
            if k % 4 == 3: rows[HO] = '..............x.'
            if lastb and key != 'Hook 3': rows[SN] = '........X...xxXX'; rows[T2] = '..........x.....'
        elif key == 'Break':
            if k < 5:
                kk = ['.'] * 16
                for e in ba.ev:
                    if bs(bar) <= e['start'] < bs(bar) + 16 and e['vel'] >= ACC: kk[e['start'] - bs(bar)] = 'X'
                rows = {HH: 'x...x...x...x...', K: ''.join(kk)}
            else:
                rows = {HH: 'x.x.x.x.x.x.x.x.', SN: '........X.......', K: kick_from(bar)}
            if first: rows[CR] = 'X' + '.' * 15
            if lastb: rows = {SN: 'x.x.x.x.xxxxXXXX', K: 'X.X.X.X.X.......'}
        else:
            rows = {K: 'X' + '.' * 15, CR: 'X' + '.' * 15} if k == 1 else {HH: 'x.x.x.x.x.x.x.x.', K: kick_from(bar)}
        drum(dr, bar, rows)

L.finish(OUT, 'Night Owl, 88.1', TEMPO,
         [('Guitar (7-string B)', GTR, 30, 0, gt, False), ('Keys (bell + pad)', KEYT, 88, 1, ky, False),
          ('Bass (5-string, 808 role)', BASS, 38, 2, ba, False), ('Drums', [0] * 6, 0, 9, dr, True),
          ('Voice (rap + hook)', KEYT, 53, 3, vo, False)],
         lyrics=(5, ly.lyrics_string()),
         cfg=dict(scale=SCALE, bass_track=3, rhythm_tracks=[1], drum_track=4, vocal=True, strong_vel=111))
