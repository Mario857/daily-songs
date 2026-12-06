"""Song 03 (2026-12-06): 'Second-Hand Strings' - rap-rock groove with a rapped storytelling vocal and a sung hook.
F natural minor (F G Ab Bb C Db Eb), C standard tuning (C F Bb Eb G C) guitar, 4-string C standard bass, 80 BPM half-time feel, 4/4.
60 bars x 4/4 = 3:00.0.  A kid buys a pawned guitar with a name pencilled inside and tracks down its owner.
Rhythm ideas: double-tresillo 3+3+3+3+4 riff (3:4 polymeter, Polymeter sheet), 3+3+2+3+3+2 hook, rap flows from sixteenth permutations,
bass-led trade section (Tool/Schism-style) kept in 4/4."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
import songlib as L
from songlib import N, bs, blen, setH, strum, line, drum, K, SN, SS, HH, HO, PH, CR, RD, T1, T2, T3

TEMPO = 80
SCALE = [5, 7, 8, 10, 0, 1, 3]
GTR = [60, 55, 51, 46, 41, 36]            # C standard
BASS = [39, 34, 29, 24]                   # 4-string C standard
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '03_Second_Hand_Strings_rap-rock_F-minor_C-standard.gp5')
reset()
FORM = [('Intro', 4, 'Intro (riff)'), ('Hook 1', 8, 'Hook 1'), ('Verse 1', 12, 'Verse 1'), ('Hook 2', 8, 'Hook 2'),
        ('Verse 2', 12, 'Verse 2'), ('Break', 8, 'Break: bass leads, guitar answers'), ('Hook 3', 8, 'Final hook')]
START = {}; b = 1
for key, n, title in FORM:
    bars(title, ['4/4'] * n); START[key] = b; b += n
NB = L.nbars(); assert NB == 60, NB
HOOK_H = ['Fm', 'Db', 'Ab', 'Eb', 'Fm', 'Db', 'Ab', 'Eb']
VERSE_H = ['Fm', 'Fm', 'Db', 'Eb'] * 3
BREAK_H = ['Fm', 'Db', 'Eb', 'Fm'] * 2
setH(START['Intro'], ['Fm', 'Fm', 'Db', 'Eb'])
setH(START['Hook 1'], HOOK_H); setH(START['Verse 1'], VERSE_H); setH(START['Hook 2'], HOOK_H)
setH(START['Verse 2'], VERSE_H); setH(START['Break'], BREAK_H); setH(START['Hook 3'], HOOK_H)
assert len(L.H) == NB
ROOT = {'Fm': 'F2', 'Db': 'Db2', 'Ab': 'Ab2', 'Eb': 'Eb2', 'Cm': 'C2'}
PW = {'Fm': ['F2', 'C3', 'F3'], 'Db': ['Db2', 'Ab2', 'Db3'], 'Ab': ['Ab2', 'Eb3', 'Ab3'], 'Eb': ['Eb2', 'Bb2', 'Eb3']}
KEYS = {'Fm': ['F3', 'Ab3', 'C4', 'Eb4'], 'Db': ['Db3', 'F3', 'Ab3', 'Eb4'], 'Ab': ['Ab3', 'C4', 'Eb4', 'Bb4'], 'Eb': ['Eb3', 'G3', 'Bb3', 'F4']}   # m7 / add9 colours only (no maj7 rubs)

gt = TrackBuilder(GTR, 'Guitar (C standard)'); cg = TrackBuilder(GTR, 'Clean Guitar (C standard)')
ba = TrackBuilder(BASS, 'Bass (C standard)'); ky = TrackBuilder([64, 59, 55, 50, 45, 40], 'Keys')
dr = TrackBuilder([0] * 6, 'Drums'); vo = TrackBuilder([64, 59, 55, 50, 45, 40], 'Voice (rap + hook)'); ly = LyricPlacer(vo)

# ---------- guitar riffs: accent groupings as slot lists (X = open hit, p = palm-muted staccato chug) ----------
def riff(bar, pat, vel=1.0, ring=False):
    """pat: 16-char string; chord from harmony (power chord from PW)."""
    c = L.chord_at(bar, 0); notes = PW[c]
    for i, ch in enumerate(pat):
        if ch in '.-': continue
        j = i + 1
        while j < 16 and pat[j] == '-': j += 1
        seq = [(i, j - i, notes, {'vel': ACC if ch == 'X' else MED, 'palm': ch == 'p', 'accent': ch == 'X', 'ring': ring and ch == 'X',
                                   **({'text': c} if i == 0 else {})})]
        line(gt, bar, seq, lo=0, hi=12)
RA = 'X..p..p..p..X---'        # double tresillo 3+3+3+3+4 (hits 0,3,6,9,12)
RB = 'X..p..p..p..X.p.'
RV = 'X..p..p...p..X--'        # verse: 3+3+4+3+3
RVV = 'X..p..p...p.pX.p'       # verse 4th-bar variation
RH = 'X--X--X-X--X--X-'        # hook: 3+3+2+3+3+2 (0,3,6,8,11,14)
RHV = 'X--X--X-X--X-XX-'
def gtr_bar(bar, pat, **kw): riff(bar, pat, **kw)

# ---------- clean guitar ----------
CST = {'Fm': ['Ab3', 'C4'], 'Db': ['F3', 'Ab3'], 'Ab': ['C4', 'Eb4'], 'Eb': ['G3', 'Bb3']}
def poly(bar):
    """3 against 4 in a small dose: dotted-eighth stabs (3 sixteenths apart) across two bars: 0 3 6 9 12 15 | 2 5 8 11 14"""
    for k, offs in enumerate(([0, 3, 6, 9, 12, 15], [2, 5, 8, 11, 14])):
        c = L.chord_at(bar + k, 0)
        line(cg, bar + k, [(o, 1, CST[c], {'stacc': True}) for o in offs], MED, lo=0, hi=12)
def stabs(bar, offs=(6, 11), vel=MED):
    c = L.chord_at(bar, 0)
    line(cg, bar, [(o, 1, CST[c], {'stacc': True}) for o in offs], vel, lo=0, hi=12)
def pad(bar, vel=GHO + 16):
    line(ky, bar, [(0, 16, KEYS[L.chord_at(bar, 0)])], vel, ring=True, lo=0, hi=12)

# ================= arrangement =================
I, H1, V1, H2, V2, BK, H3 = [START[k] for k in ('Intro', 'Hook 1', 'Verse 1', 'Hook 2', 'Verse 2', 'Break', 'Hook 3')]
for k in range(4):
    gtr_bar(I + k, RA if k % 4 != 3 else RB)
poly(I + 2)
for h in (H1, H2, H3):
    for k in range(8):
        if h == H3 and k == 7: line(gt, h + k, [(0, 16, PW['Eb'], {'accent': True, 'ring': True, 'text': 'Eb'})], ACC, lo=0, hi=12)
        else: gtr_bar(h + k, RH if k % 4 != 3 else RHV, ring=True)
        pad(h + k)
        if k not in (6, 7): stabs(h + k, (6, 11) if k % 2 == 0 else (11,))
    if h != H3: poly(h + 6)
for v in (V1, V2):
    for k in range(12):
        gtr_bar(v + k, RV if k % 4 != 3 else RVV)
        if v == V2 or k >= 4: pad(v + k, GHO + 8)
        if v == V2 and k % 4 in (1, 2): stabs(v + k, (11,), GHO + 16)
# break: bass leads (bars 1-4), guitar answers the same riffs an octave up (bars 5-6), interlock (7), unison (8)
BR = {'Fm': [(0, 3, 'F2'), (3, 3, 'Ab2'), (6, 3, 'C3'), (9, 3, 'Bb2'), (12, 4, 'Ab2')],
      'FmB': [(0, 3, 'F2'), (3, 3, 'Ab2'), (6, 3, 'Bb2'), (9, 3, 'C3'), (12, 2, 'Eb3'), (14, 2, 'C3')],
      'Db': [(0, 3, 'Db2'), (3, 3, 'F2'), (6, 3, 'Ab2'), (9, 3, 'F2'), (12, 4, 'Db2')],
      'Eb': [(0, 3, 'Eb2'), (3, 3, 'G2'), (6, 3, 'Bb2'), (9, 3, 'G2'), (12, 2, 'Eb2'), (14, 2, 'Bb1')]}
def brkey(bar, k): return 'FmB' if (L.chord_at(bar, 0) == 'Fm' and k % 4 == 3) else L.chord_at(bar, 0)
for k in range(8):
    bar = BK + k; seq = BR[brkey(bar, k)]; c = L.chord_at(bar, 0)
    if k < 4:               # bass alone leads; guitar only a muted hit on beat 1 and 3
        for o, n, p in seq:
            ba.put(bs(bar) + o, n, [L.place_near(ba, N(p), L.POS, 12)], ACC if o in (0, 6, 12) else MED)
        line(gt, bar, [(0, 2, PW[c], {'palm': True, 'text': c}), (8, 2, PW[c], {'palm': True})], MED, lo=0, hi=12)
        if k >= 2: stabs(bar, (6, 11), GHO + 16)
    elif k < 6:             # guitar answers (single notes, an octave above), bass thins to roots + pushes
        line(gt, bar, [(o, n, N(p) + 12, {'accent': o in (0, 6, 12)}) for o, n, p in seq], ACC, lo=0, hi=14)
        r = N(ROOT[c])
        ba.put(bs(bar), 6, [L.place_near(ba, r, L.POS, 12)], ACC); ba.put(bs(bar) + 8, 3, [L.place_near(ba, r, L.POS, 12)], ACC)
        ba.put(bs(bar) + 15, 1, [L.place_near(ba, r + 7, L.POS, 12)], MED)
    elif k == 6:            # interlock: bass beats 1-2, guitar beats 3-4
        for o, n, p in seq:
            if o < 8: ba.put(bs(bar) + o, n, [L.place_near(ba, N(p), L.POS, 12)], ACC)
            else: line(gt, bar, [(o, n, N(p) + 12)], ACC, lo=0, hi=14)
    else:                   # unison
        for o, n, p in seq:
            ba.put(bs(bar) + o, n, [L.place_near(ba, N(p), L.POS, 12)], ACC)
            line(gt, bar, [(o, n, N(p) + 12)], ACC, lo=0, hi=14)
    if k >= 4: pad(bar, GHO + 16)

# ================= voice =================
FLOW = {4: [0, 4, 8, 12], 5: [0, 4, 8, 10, 12], 6: [2, 4, 6, 9, 10, 12], 7: [2, 3, 4, 6, 8, 10, 12],
        8: [0, 2, 3, 6, 8, 10, 11, 12], 9: [0, 2, 3, 4, 6, 8, 9, 10, 12], 10: [0, 1, 2, 4, 6, 7, 8, 10, 11, 12],
        11: [0, 1, 2, 3, 4, 6, 7, 8, 10, 11, 12], 12: [0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12]}
RAPP = {'Fm': ('C4', 'Ab3', 'F3'), 'Db': ('F4', 'Db4', 'Ab3'), 'Ab': ('Eb4', 'C4', 'Ab3'), 'Eb': ('G4', 'Eb4', 'Bb3')}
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
V1T = ['Pawn-shop win-dow on a rain-y Tues-day', 'gui-tar hang-ing by a bro-ken strap',
       'Price-tag read two hun-dred, I had sev-en-ty', 'man says kid, it has a sto-ry',
       "Neck is worn where some-one's fin-gers lived", 'in-side the hole a la-bel, faint',
       'Four dig-its, se-ri-al, ink gone brown', 'and in pen-cil, I-nes, nine-ty-eight',
       'I paid in ones, the fold-ed kind', 'the man just smiled and said look af-ter her',
       'Bus ride home I held her on my lap', 'wound the strings, and she an-swered back']
V2T = ['Goo-gled the num-ber, no-thing, dead end', 'went to the shop where they fix the strings',
       're-pair-man checks the rec-ord book', 'nine-ty-eight, an I-nes Var-ga, Pine Street',
       'Knock on the door, a wom-an, grey hair', 'I held it up and her eyes went wide',
       'she said my broth-er sold it, rent was due', 'I used to play it on the stairs',
       'She touched the neck like touch-ing a hand', 'played one chord and then she stopped',
       "said that's the way he tuned it, flat", 'so I tuned her flat and she be-gan']
for k, t in enumerate(V1T): rap(V1 + k, t, late=k % 2 == 1, final_hi=(k == 11))
for k, t in enumerate(V2T): rap(V2 + k, t, late=k % 2 == 0, final_hi=(k == 11))
# sung hook: 4 lines x 2 bars (positions in slots over the 3+3+2+3+3+2 riff)
HA = [(0, 3, 'C4'), (3, 3, 'Eb4'), (6, 2, 'F4'), (8, 3, 'Ab4'), (11, 3, 'F4'), (14, 2, 'C4'), (16, 10, 'Db4')]
HB = [(0, 3, 'Eb4'), (3, 3, 'Eb4'), (6, 2, 'F4'), (8, 3, 'Eb4'), (11, 2, 'C4'), (13, 1, 'Bb3'), (14, 2, 'C4'), (16, 3, 'Bb3'), (19, 11, 'G3')]
HC = [(0, 3, 'C4'), (3, 3, 'Eb4'), (6, 2, 'F4'), (8, 3, 'Ab4'), (11, 3, 'F4'), (14, 2, 'C4'), (16, 10, 'F4')]
HD = [(0, 3, 'Ab3'), (3, 3, 'C4'), (6, 2, 'Eb4'), (8, 3, 'C4'), (11, 2, 'Ab3'), (13, 3, 'C4'), (16, 3, 'Bb3'), (19, 10, 'C4')]
HOOK_T = ['Sec-ond-hand strings, first-hand heart', "ev-ery scratch is a place where it's been",
          'Sec-ond-hand strings, first-hand heart', 'pass it on and play it fur-ther']
HOOK_T3 = HOOK_T[:3] + ['she said keep her, play her fur-ther']
def hook(b0, texts):
    for k, (spec, t) in enumerate(zip([HA, HB, HC, HD], texts)):
        ly.sing(bs(b0 + 2 * k), [(N(p), n, o) for o, n, p in spec], t)
hook(H1, HOOK_T); hook(H2, HOOK_T); hook(H3, HOOK_T3)
BKA = [(0, 3, 'C4'), (3, 3, 'Ab3'), (6, 3, 'C4'), (9, 3, 'F4'), (12, 4, 'Eb4'), (16, 3, 'F4'), (19, 3, 'Db4'), (22, 2, 'F4'), (24, 8, 'Ab3')]
BKB = [(0, 3, 'Bb3'), (3, 3, 'Eb4'), (6, 3, 'G4'), (9, 3, 'Eb4'), (12, 4, 'Bb3'), (16, 3, 'C4'), (19, 3, 'Ab3'), (22, 10, 'F3')]
ly.sing(bs(BK + 4), [(N(p), n, o) for o, n, p in BKA], 'She played the song he nev-er fin-ished')
ly.sing(bs(BK + 6), [(N(p), n, o) for o, n, p in BKB], 'I wrote the sec-ond verse that night')

# ================= bass =================
stats = {}
for key, n, _ in FORM:
    b0 = START[key]
    if key == 'Break':
        continue
    if key.startswith('Hook'):          # own bass line: long root, 5th, root, octave pop and a scale-step push into the next chord
        for k in range(n):
            bar = b0 + k; c = L.chord_at(bar, 0); r = L.chord_root_fifth(c)
            root = L.nearest(r[0], 24, 46, 31); fifth = root + 7
            nc = L.chord_at(bar + 1, 0) if bar < NB else c
            nr = L.nearest(L.chord_root_fifth(nc)[0], 24, 46, root)
            if nc != c: push = [x for x in (nr - 2, nr - 1, nr + 2) if x % 12 in SCALE and 24 <= x <= 46][0]
            else: push = fifth
            if bar == NB:
                ba.put(bs(bar), 16, [L.place_near(ba, root, L.POS, 12)], ACC); continue
            pat = [(0, 5, root, ACC), (6, 2, fifth, MED), (8, 3, root, ACC), (12, 2, root + 12, MED), (14, 2, push, MED)] if k % 4 != 3 else \
                  [(0, 3, root, ACC), (3, 3, root, MED), (6, 2, fifth, MED), (8, 4, root, ACC), (12, 2, root + 12, MED), (14, 2, push, MED)]
            for o, ln, m, v in pat: ba.put(bs(bar) + o, ln, [L.place_near(ba, m, L.POS, 12)], v)
        continue
    stats[key] = L.bass_follow(ba, [gt], range(b0, b0 + n), SCALE, 24, 46, strong=ACC, home=33, min_gap=1, push_only=True)
print('bass', stats)

# ================= drums (half-time: snare on beat 3; kick follows the riff) =================
def kick_from(tb, bar, thr=ACC):
    a = bs(bar); s = ['.'] * 16
    for e in tb.ev:
        if a <= e['start'] < a + 16 and e['vel'] >= thr: s[e['start'] - a] = 'X'
    return ''.join(s)
for key, n, _ in FORM:
    for k in range(n):
        bar = START[key] + k; first = k == 0; last = k == n - 1
        if key == 'Intro':
            rows = {HH: 'x.x.x.x.x.x.x.x.', K: kick_from(gt, bar)}
            if k >= 2: rows[SN] = '........X.......'
        elif key.startswith('Hook'):
            rows = {HH: 'x.x.x.x.x.x.x.x.', HO: '..............x.', SN: '........X.......', K: kick_from(gt, bar)}
            if k % 4 == 3: rows[HH] = 'x.x.x.x.xxxxxxxx'; rows.pop(HO)
            if first: rows[CR] = 'X' + '.' * 15
            if last: rows[SN] = '........X...xxXX'; rows[T2] = '..........x.....'
        elif key.startswith('Verse'):
            kk = 'X.........X.....' if k % 2 == 0 else 'X..X......X.....'
            rows = {HH: 'x.x.x.x.x.x.x.x.' if k % 4 != 3 else 'x.x.x.x.x.xxxxxx', SN: '........X.......', K: kk}
            if k % 2 == 1: rows[SS] = '..........g.....' 
            if first and key == 'Verse 1': rows[CR] = 'X' + '.' * 15
        elif key == 'Break':
            if k < 4:
                kk = ['.'] * 16
                for e in ba.ev:
                    if bs(bar) <= e['start'] < bs(bar) + 16 and e['vel'] >= ACC: kk[e['start'] - bs(bar)] = 'X'
                rows = {HH: 'x...x...x...x...', K: ''.join(kk)}
            else:
                rows = {HH: 'x.x.x.x.x.x.x.x.', SN: '........X.......', K: kick_from(gt, bar)}
            if k == 7: rows = {SN: 'x.x.x.x.xxxxXXXX', K: 'X.X.X.X.X.......'}
            if first: rows[CR] = 'X' + '.' * 15
        if bar == NB: rows = {CR: 'X' + '.' * 15, K: 'X' + '.' * 15}
        drum(dr, bar, rows)

# ---------- write ----------
L.finish(OUT, 'Second-Hand Strings', TEMPO,
         [('Guitar (C standard)', GTR, 30, 0, gt, False), ('Clean Guitar (C standard)', GTR, 27, 1, cg, False),
          ('Bass (C standard)', BASS, 33, 2, ba, False), ('Keys', [64, 59, 55, 50, 45, 40], 4, 3, ky, False),
          ('Drums', [0] * 6, 0, 9, dr, True), ('Voice (rap + hook)', [64, 59, 55, 50, 45, 40], 53, 4, vo, False)],
         lyrics=(6, ly.lyrics_string()),
         cfg=dict(scale=SCALE, bass_track=3, rhythm_tracks=[1], drum_track=5, vocal=True, strong_vel=111))
