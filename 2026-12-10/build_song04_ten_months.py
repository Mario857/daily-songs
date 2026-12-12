"""Song 04 (2026-12-10): 'Ten Months on the Wing' - cinematic folk story in 10/8.
Verses / polymeter section grouped 3+3+2+2 (eighths), choruses regrouped 2+2+3+3, a 4/4 release when the swift lands.
C Mixolydian (C D E F G A Bb), eighth = 210 (quarter = 105). Orkney tuning C G D G C D for both guitars
(all six open strings are notes of C Mixolydian); 4-string standard bass; piano / strings / flute on a high staff.
Story (the swift tells it): hatched in a crack of a northern tower's slate roof, it does wing press-ups in the dark,
falls out one August evening and flies south alone (parents already gone), over sea, mountains and the Sahara to the
African rain, sleeping on the wing; ten months it never touches the ground; in May it flies north to the same crack.
Polymeter: a 4-eighth electric ostinato (D4 . C4 G3) runs against the 10/8 bar -> back in phase every 2 bars (20 eighths).
Engine: gpcore sixteenth slots; 10/8 = 20 slots, groups [6,6,4,4] or [4,4,6,6]."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write

gpcore.METERS['10/8'] = (20, 10, 8, [6, 6, 4, 4])     # 3+3+2+2
gpcore.METERS['10/8b'] = (20, 10, 8, [4, 4, 6, 6])    # 2+2+3+3 (choruses)
TEMPO = 105
SCALE = [0, 2, 4, 5, 7, 9, 10]
ORK = [62, 60, 55, 50, 43, 36]          # Orkney, high to low: D4 C4 G3 D3 G2 C2
STD = [64, 59, 55, 50, 45, 40]
HI = [76, 71, 67, 62, 57, 52]
BASS = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '04_Ten_Months_on_the_Wing_cinematic-folk_C-mixolydian_10-8_orkney.gp5')
reset()
SEC = {}
def sec(name, meters): SEC[name] = bars(name, meters)[0]
A, B = '10/8', '10/8b'
sec('Intro (the first wingbeat, 10/8 = 3+3+2+2)', [A] * 4)            # 1
sec('Verse 1 (the crack in the slate)', [A] * 8)                       # 5
sec('Chorus 1 (regrouped 2+2+3+3)', [B] * 6)                            # 13
sec('Verse 2 (no one shows the way)', [A] * 8)                         # 19
sec('Chorus 2 (2+2+3+3)', [B] * 6)                                      # 27
sec('Polymeter (asleep on the wing: 4-eighth ostinato vs 10/8)', [A] * 10)   # 33
sec('Verse 3 (May, the pull north)', [A] * 6)                           # 43
sec('Final chorus (2+2+3+3)', [B] * 8)                                  # 49
sec('Release (4/4: feet on the slate)', ['4/4'] * 8)                    # 57
NB = len(gpcore.BARS); assert NB == 64
# bar numbers of the sections
SB = [i + 1 for i, x in enumerate(gpcore.BARS) if x['marker']]
INTRO, V1, C1, V2, C2, POLY, V3, CF, REL = SB
def bs(bar): return gpcore.BARS[bar - 1]['start']
def blen(bar): return gpcore.BARS[bar - 1]['len']
def meter(bar): return gpcore.BARS[bar - 1]['meter']

# ---------------- harmony ----------------
H = {}
def setH(b0, lst):
    for i, c in enumerate(lst): H[b0 + i] = c if isinstance(c, list) else [(0, c)]
setH(INTRO, ['C', 'C', 'Bb', 'C'])
VERSE_H = ['C', 'Bb', 'C', 'F', 'C', 'Bb', 'Gm7', 'Bb']
setH(V1, VERSE_H); setH(V2, VERSE_H)
CHOR_H = ['C', 'F', 'Bb', 'C', 'Gm7', 'Bb']
setH(C1, CHOR_H); setH(C2, CHOR_H)
setH(POLY, ['C', 'C', 'C', 'C', 'F', 'F', 'Gm7', 'Gm7', 'Bb', 'Bb'])
setH(V3, ['C', 'Bb', 'C', 'F', 'Gm7', 'Bb'])
setH(CF, CHOR_H + ['F', 'C'])
setH(REL, ['C', 'Bb', 'C', 'F', 'C', 'Bb', 'C', 'C'])
assert len(H) == NB
def chord(bar, slot=0):
    cur = H[bar][0][1]
    for s_, c in H[bar]:
        if s_ <= slot: cur = c
    return cur

fp = TrackBuilder(ORK, 'Fingerpicked Guitar (Orkney)')
el = TrackBuilder(ORK, 'Electric (Orkney, ringing)')
pn = TrackBuilder(HI, 'Piano')
st = TrackBuilder(HI, 'Strings')
fl = TrackBuilder(HI, 'Flute')
ba = TrackBuilder(BASS, 'Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums / frame drum / toms')
flh = Hand(fl, 0, 15, 5); bh = Hand(ba, 0, 9, 3)
V = Voice(vo, Hand(vo, 0, 14, 5))

# Orkney shapes, high string first (s1 D4 ... s6 C2). The fingerpicked C is 'C neutral' (no 3rd): C3 D3 G3 C4 D4.
FP = {'C': [0, 0, 0, 0, 5, 'x'], 'Bb': [0, 0, 3, 0, 3, 'x'], 'F': [0, 0, 2, 3, 5, 'x'], 'Gm7': [0, 5, 3, 0, 0, 'x'],
      'Cdrone': [0, 0, 0, 0, 5, 0], 'Copen': [0, 0, 0, 0, 0, 0]}
EL = {'C': [5, 0, 0, 'x', 5, 'x'], 'Bb': [3, 'x', 3, 0, 3, 'x'], 'F': [7, 5, 5, 'x', 'x', 'x'], 'Gm7': [5, 'x', 3, 0, 0, 'x']}
ROOT = {'C': 'C2', 'Bb': 'Bb1', 'F': 'F1', 'Gm7': 'G1'}
FIFTH = {'C': 'G1', 'Bb': 'F2', 'F': 'C2', 'Gm7': 'D2'}
PIANO = {'C': ['C4', 'E4', 'G4'], 'F': ['C4', 'F4', 'A4'], 'Bb': ['D4', 'F4', 'Bb4'], 'Gm7': ['D4', 'F4', 'Bb4']}
PAD = {'C': ['C4', 'G4'], 'Bb': ['Bb3', 'F4'], 'F': ['C4', 'F4'], 'Gm7': ['Bb3', 'F4']}
CPC = {'C': {0, 2, 7}, 'Bb': {10, 2, 5, 0}, 'F': {5, 9, 0, 2}, 'Gm7': {7, 10, 2, 5}}   # pitch classes sounding in each chord

def chordnotes(tb, names, maxf=15):
    """place several pitches on distinct strings (highest pitch on the highest free string)"""
    out, used = [], set()
    for x in sorted(names, key=N, reverse=True):
        for s_, t in enumerate(tb.tuning):
            f = N(x) - t
            if s_ + 1 not in used and 0 <= f <= maxf:
                out.append((s_ + 1, f, 'normal')); used.add(s_ + 1); break
        else: raise ValueError(x)
    return out

# ---------------- fingerpicked guitar: harp-style Orkney picking, thumb on every group start ----------------
ROLE_A = 'PabQcbPaQc'     # 3+3+2+2 : thumb (P/Q) on eighths 0,3,6,8
ROLE_B = 'PbQcPabQca'     # 2+2+3+3 : thumb on eighths 0,2,4,7
ROLE_Q = 'PbQc'           # 4/4 release: plain quarter notes
def roles(shape):
    nts = sorted(fp.shape(FP[shape]), key=lambda n: -n[0])      # low string first
    return {'P': nts[0], 'Q': nts[1], 'a': nts[-3], 'b': nts[-2], 'c': nts[-1]}
def pick(bar, vel=79, shape=None, thumb_only=False):
    m = meter(bar)
    if m == '4/4':
        for i, r in enumerate(ROLE_Q):
            sh = shape or chord(bar, i * 4); n = roles(sh)[r]
            e = fp.put(bs(bar) + i * 4, 4, [n], vel + (16 if i == 0 else 0), ring=True)
            if i == 0: e['text'] = sh
        return
    pat, gs = (ROLE_A, (0, 3, 6, 8)) if m == A else (ROLE_B, (0, 2, 4, 7))
    for i, r in enumerate(pat):
        if thumb_only and i not in gs: continue
        sh = shape or chord(bar, i * 2)
        n = roles(sh)[r]
        ln = 2
        if thumb_only:
            nxt = [g for g in gs if g > i]; ln = ((nxt[0] if nxt else 10) - i) * 2
        e = fp.put(bs(bar) + i * 2, ln, [n], vel + (32 if i in gs else 0), ring=True)
        if i == 0: e['text'] = sh

# ---------------- bass ----------------
def approach(bar, cur_pcs, avoid=()):
    """a scale step into the next bar's root: whole step preferred (both from the key), never a half step from the
    notes sounding now"""
    nxt = N(ROOT[chord(bar + 1)]) if bar < NB else N('C2')
    for d in (2, -2, 1, -1):
        x = nxt + d
        if x % 12 in SCALE and 28 <= x <= 41 and not any((x - p) % 12 in (1, 11) for p in set(cur_pcs) | set(avoid)):
            return x
    return N(FIFTH[chord(bar)])
def bass(bar, toks, vel=95, avoid=()):
    for p, ln, r in toks:
        c = chord(bar, p)
        if r == 'R': x = N(ROOT[c])
        elif r == '5': x = N(FIFTH[c])
        elif r == 'AP': x = approach(bar, CPC[c] | ({4} if c == 'C' else set()), avoid)
        else: x = N(r)
        ba.put(bs(bar) + p, ln, [bh(x)], vel + (16 if p == 0 else 0))

# ---------------- drums ----------------
K_, SS, SN, LT, FT, HT, TAMB, SHK, CR, RIDE = 36, 37, 38, 45, 41, 48, 54, 70, 49, 51
DR = Drums(4)
def dpat(bar, rows):
    for gm, pat in rows.items():
        for i, c in enumerate(pat):
            if c in '.-': continue
            DR.hit(bs(bar) + i, gm, {'X': 127, 'x': 95, 'g': 63}.get(c, 95))

def cl(tb, hand, bar, toks, vel=95, **kw):
    for p, ln, m in toks: tb.put(bs(bar) + p, ln, [hand(m)], vel, **kw)
def sing(bar, toks, text):
    """toks in EIGHTHS: (eighth_offset, eighths, pitch), offsets may run into the next bar"""
    V.sing([(bs(bar) + 2 * p, 2 * ln, m) for p, ln, m in toks], text)

# =============== the motif ('the first wingbeat'): G4 . . C5 D5 E5 | D5 . C5 . on 3+3+2+2 ===============
MOTIF = [(0, 6, 'G4'), (6, 2, 'C5'), (8, 2, 'D5'), (10, 2, 'E5'), (12, 4, 'D5'), (16, 4, 'C5')]
MOTIF_BB = [(0, 6, 'F4'), (6, 2, 'Bb4'), (8, 2, 'C5'), (10, 2, 'D5'), (12, 4, 'C5'), (16, 4, 'Bb4')]
GLIDE = [(0, 6, 'D5'), (6, 6, 'C5'), (12, 8, 'G4')]
HOME = [(0, 6, 'E5'), (6, 6, 'D5'), (12, 8, 'C5')]

# ================= Intro 1-4: fingerpicked over the low C drone, flute states the motif =================
for k in range(4):
    bar = INTRO + k
    pick(bar, 63 if k < 2 else 79, shape='Cdrone' if chord(bar) == 'C' else None)
    cl(fl, flh, bar, [MOTIF, GLIDE, MOTIF_BB, HOME][k], 95)
    dpat(bar, {LT: 'x...........g.......'} if k >= 2 else {SHK: 'g.....g.....g...g...'})

# ================= verses =================
R8 = [(0, 1), (1, 1), (2, 1), (3, 2), (5, 1), (6, 2), (8, 2), (10, 6)]
R7 = [(0, 2), (2, 1), (3, 2), (5, 1), (6, 2), (8, 2), (10, 6)]
VL = {1: (R8, ['G4', 'G4', 'A4', 'C5', 'Bb4', 'C5', 'D5', 'D5']),
      2: (R8, ['G4', 'G4', 'A4', 'C5', 'D5', 'E5', 'D5', 'C5']),
      3: (R8, ['E5', 'D5', 'C5', 'D5', 'C5', 'Bb4', 'A4', 'Bb4']),
      4: (R7, ['D5', 'C5', 'Bb4', 'G4', 'Bb4', 'C5', 'D5']),
      48: (R8, ['D5', 'D5', 'C5', 'Bb4', 'G4', 'Bb4', 'C5', 'D5'])}
def vline(bar, key, text):
    r, ps = VL[key]; sing(bar, [(o, l, p) for (o, l), p in zip(r, ps)], text)

V_ANS = {'Bb': [(12, 4, 'F5'), (16, 4, 'D5')], 'F': [(12, 4, 'A5'), (16, 4, 'F5')], 'C': [(12, 4, 'G5'), (16, 4, 'D5')]}
EL_ANS = {'Bb': ['F4', 'Bb3'], 'F': ['F4', 'A3'], 'C': ['G4', 'C4']}
def verse(b0, n, lines, lvl):
    for i, (key, txt) in enumerate(lines): vline(b0 + 2 * i, key, txt)
    for k in range(n):
        bar = b0 + k; c = chord(bar)
        pick(bar, 79 if lvl > 1 else 63)
        # bass: long root, the 5th on the 3rd group, a short push into the next bar (in the space after the held vowel)
        if lvl == 1 and k < 4: bass(bar, [(0, 10, 'R'), (18, 2, 'AP')], 79)
        elif lvl == 1: bass(bar, [(0, 6, 'R'), (12, 4, '5'), (18, 2, 'AP')], 79)
        else: bass(bar, [(0, 6, 'R'), (10, 2, 'R'), (12, 4, '5'), (18, 2, 'AP')] if k % 2 == 0 else
                   [(0, 6, 'R'), (12, 2, '5'), (14, 2, 'R'), (16, 2, '5'), (18, 2, 'AP')], 95)
        # drums
        if lvl == 1:
            row = {LT: 'X.....x.....g...x...'} if k % 2 == 0 else {LT: 'X.....x.....g...', SS: '................x.x.'}
            if k >= 4: row[SHK] = 'g.g.g.g.g.g.g.g.g.g.'
            if k == n - 1: row = {LT: 'X.....x.....', FT: '............x.x.X.X.'}
        else:
            row = {K_: 'X.....x.............', LT: '......x.....X...x...', SS: '............x.......',
                   SHK: 'x.g.g.x.g.g.x.g.x.g.', TAMB: '................x...'}
            if lvl == 3: row[RIDE] = 'x.....x.....x...x...'; del row[SHK]
            if k % 4 == 3: row[FT] = '............x.x.X.X.'; row.pop(TAMB, None)
        dpat(bar, row)
        # strings: one long note per bar (verse 1 only from bar 5 of the verse)
        if lvl > 1 or k >= 4:
            top = {'C': 'G4', 'Bb': 'F4', 'F': 'A4', 'Gm7': 'F4'}[c] if lvl == 1 else PAD[c]
            if lvl == 1: cl(st, Hand(st, 0, 15, 5), bar, [(0, 20, top)], 63)
            else: st.put(bs(bar), 20, chordnotes(st, top), 63)
        # answers in the rest after each held vowel (2nd bar of each line)
        if k % 2 == 1 and lvl == 2:
            for p, ln, m in V_ANS[c]: pn.put(bs(bar) + p, ln, chordnotes(pn, [m]), 79)
        if k % 2 == 1 and lvl == 3:
            el.put(bs(bar) + 12, 8, chordnotes(el, EL_ANS[c]), 95, ring=True)

verse(V1, 8, [(1, 'In a crack of the tow-er slate'), (2, 'I was hatched in the dark and dust'),
              (3, 'pressed my wings on the stone at night'), (4, 'till the stone let go of me')], 1)
verse(V2, 8, [(1, 'No one wait-ed to show the way'), (2, 'fa-ther gone and my mo-ther gone'),
              (3, 'o-ver salt and the moun-tain snow'), (4, 'and the sand that burns be-low')], 2)
verse(V3, 6, [(1, 'Some-thing pulled at my heart in May'), (2, 'north on a thou-sand miles of wind'),
              (48, 'to the crack in the tow-er slate')], 3)

# ================= choruses (2+2+3+3: groups start on eighths 0, 2, 4, 7) =================
CL = {'L1': [(0, 2, 'G4'), (2, 2, 'C5'), (4, 1, 'D5'), (5, 1, 'E5'), (6, 6, 'D5')],          # the motif, regrouped
      'L2': [(0, 1, 'D5'), (1, 1, 'C5'), (2, 2, 'D5'), (4, 3, 'F5'), (10, 6, 'E5')],
      'L3': [(0, 2, 'D5'), (2, 2, 'Bb4'), (4, 1, 'G4'), (5, 2, 'Bb4'), (7, 3, 'C5'), (10, 6, 'D5')],
      'L3b': [(0, 1, 'D5'), (1, 1, 'D5'), (2, 2, 'Bb4'), (4, 3, 'C5'), (7, 1, 'D5'), (8, 2, 'C5'), (10, 6, 'Bb4')],
      'L4': [(0, 1, 'C5'), (1, 1, 'C5'), (2, 2, 'A4'), (4, 1, 'G4'), (5, 2, 'A4'), (7, 3, 'D5'), (10, 8, 'C5')]}
FL_ANS = {'F': [(12, 2, 'A5'), (14, 2, 'G5'), (16, 4, 'F5')], 'C': [(12, 2, 'G5'), (14, 2, 'E5'), (16, 4, 'D5')],
          'Bb': [(12, 2, 'F5'), (14, 2, 'D5'), (16, 4, 'C5')]}
# electric riff cells (slots): A = hit hit ring . . . (bass fills the last group); B = hit . ring hit (bass pushes in the gap)
EL_A = [(0, 4, 'X'), (4, 4, 'X'), (8, 6, 'x')]
EL_B = [(0, 4, 'X'), (8, 6, 'X'), (14, 6, 'x')]
EL_C = [(0, 2, 'X'), (2, 2, 'g'), (8, 6, 'X'), (14, 3, 'x')]
BA_A = [(0, 4, 'R'), (4, 4, '5'), (8, 6, 'R'), (14, 2, '5'), (16, 2, 'R'), (18, 2, 'AP')]
BA_B = [(0, 4, 'R'), (6, 2, '5'), (8, 6, 'R'), (14, 4, '5'), (18, 2, 'AP')]
BA_C = [(0, 4, 'R'), (4, 2, '5'), (6, 2, 'R'), (8, 6, 'R'), (14, 2, '5'), (17, 1, 'R'), (18, 2, 'AP')]
def chorus(b0, lines, n, big):
    for i, (key, txt) in enumerate(lines): sing(b0 + 2 * i, CL[key], txt)
    for k in range(n):
        bar = b0 + k; c = chord(bar)
        pick(bar, 79)
        cell = EL_A if k % 2 == 0 else (EL_B if not (big and k % 4 == 3) else EL_C)
        bcell = BA_A if k % 2 == 0 else (BA_B if not (big and k % 4 == 3) else BA_C)
        for j, (p, ln, kind) in enumerate(cell):
            e = el.put(bs(bar) + p, ln, el.shape(EL[c]), {'X': 111, 'x': 95, 'g': 63}[kind], ring=kind != 'g', accent=kind == 'X')
            if j == 0: e['text'] = c
        bass(bar, bcell, 95)
        for p, ln in ((0, 4), (4, 4), (8, 6), (14, 6)):
            pn.put(bs(bar) + p, ln, chordnotes(pn, PIANO[c]), 95 if p in (0, 8) else 63)
        if big or k >= 2: st.put(bs(bar), 20, chordnotes(st, PAD[c] if not big else [PAD[c][0], PAD[c][1], {'C': 'C5', 'Bb': 'D5', 'F': 'C5', 'Gm7': 'D5'}[c]]), 79)
        if k % 2 == 1 and c in FL_ANS: cl(fl, flh, bar, FL_ANS[c], 79)
        row = {K_: 'X.......X...........', FT: 'X...x...X.....x.....', TAMB: '....x.........x.....',
               SHK: 'x.g.x.g.x.g.g.x.g.g.'} if k % 2 == 0 else \
              {K_: 'X.....x.X.....x.....', FT: 'X.......X.....x.....', TAMB: '....x.........x.....', SHK: 'x.g.x.g.x.g.g.x.g.g.'}
        if big: row[RIDE] = 'x...x...x.....x.....'; row.pop(SHK)
        if k == 0 or (big and k % 4 == 0): row[CR] = 'x...................'
        if k == n - 1: row[HT] = '..............x.x.x.'; row[FT] = 'X...x...X.......X.X.'
        dpat(bar, row)

chorus(C1, [('L1', 'Ten months on the wing'), ('L2', 'nev-er touch the ground'), ('L3', 'sleep where the stars go round')], 6, False)
chorus(C2, [('L1', 'Ten months on the wing'), ('L2', 'nev-er touch the ground'), ('L3b', 'Af-ri-can rain all a-round')], 6, False)
chorus(CF, [('L1', 'Ten months on the wing'), ('L2', 'nev-er touch the ground'), ('L3', 'sleep where the stars go round'),
            ('L4', 'then I fold my wings, I\'m found'.replace("'", ''))], 8, True)

# ================= Polymeter 33-42: 4-eighth ostinato against the 10/8 bar =================
CELL_LO = [(0, 4, 'D4', 1, 0), (4, 2, 'C4', 2, 0), (6, 2, 'G3', 3, 0)]       # (offset, len, name, string, fret)
CELL_HI = [(0, 4, 'G4', 1, 5), (4, 2, 'D4', 2, 2), (6, 2, 'C4', 3, 5)]
p0 = bs(POLY); p1 = bs(POLY + 10)
cyc = 0
for s0 in range(p0, p1, 8):                     # 25 cycles of 8 slots over 10 bars of 20 slots
    bar = POLY + (s0 - p0) // 20
    k = bar - POLY
    if k == 6:                                   # bar 39: the electric drops out, the bass leads alone
        cyc += 1; continue
    cell = CELL_LO if k < 6 else CELL_HI
    for j, (o, ln, nm, s_, f) in enumerate(cell):
        e = el.put(s0 + o, ln, [(s_, f, 'normal')], (111 if j == 0 else 63) + (0 if k >= 2 or j else -16), ring=True, accent=j == 0)
    cyc += 1
BRIFF = {'F': [(0, 6, 'F1'), (6, 2, 'C2'), (8, 2, 'F1'), (10, 2, 'D2'), (12, 4, 'C2'), (16, 2, 'F1'), (18, 2, 'AP')],
         'Gm7': [(0, 6, 'G1'), (6, 2, 'D2'), (8, 2, 'G1'), (10, 2, 'F1'), (12, 4, 'D2'), (16, 2, 'G1'), (18, 2, 'AP')],
         'Bb': [(0, 6, 'Bb1'), (6, 2, 'F1'), (8, 2, 'Bb1'), (10, 2, 'D2'), (12, 4, 'F2'), (16, 2, 'Bb1'), (18, 2, 'AP')]}
for k in range(10):
    bar = POLY + k; c = chord(bar)
    pick(bar, 63, thumb_only=True)
    if k >= 4:
        if k == 7: bass(bar, [(0, 6, 'R'), (18, 2, 'AP')], 79)       # bar 40: the guitar ostinato answers, the bass holds
        else: bass(bar, BRIFF[c], 111 if k == 6 else 95)
    if k >= 2: st.put(bs(bar), 20, chordnotes(st, PAD[c]), 63 if k < 8 else 79)
    row = {SHK: 'X.g.g.x.g.g.x.g.x.g.', SS: '............x.......'} if k % 2 == 0 else {SHK: 'X.g.g.x.g.g.x.g.x.g.', SS: '............x.....x.'}
    if k >= 4: row.update({LT: 'X.....x.....x...x...', K_: 'X.....x.............'})
    if k == 6: row.pop(SHK); row[TAMB] = 'x.....x.....x...x...'
    if k == 8: row[FT] = 'x.....x.....x.x.x.x.'
    if k == 9: row = {FT: 'x.x.x.x.x.x.X.X.X.X.', LT: 'x...x...x...x...x...', K_: 'X.....x.....X...X...', CR: '..................x.'}
    dpat(bar, row)
cl(fl, flh, POLY + 2, MOTIF, 79); cl(fl, flh, POLY + 3, [(0, 6, 'D5'), (6, 6, 'C5'), (12, 8, 'D5')], 79)
cl(fl, flh, POLY + 8, MOTIF_BB, 95); cl(fl, flh, POLY + 9, [(0, 6, 'D5'), (6, 6, 'F5'), (12, 8, 'D5')], 95)

# ================= Release 57-64 (4/4): the 4-eighth cell now fits the bar - the swift lands =================
cl(fl, flh, REL, [(0, 6, 'G4'), (6, 2, 'C5'), (8, 2, 'D5'), (10, 2, 'E5'), (12, 4, 'D5')], 79)
cl(fl, flh, REL + 1, [(0, 8, 'D5'), (8, 8, 'Bb4')], 63)
sing(REL + 2, [(0, 2, 'G4'), (2, 2, 'C5'), (4, 1, 'D5'), (5, 1, 'E5'), (6, 10, 'D5')], 'Ten months on the wing')
sing(REL + 4, [(0, 2, 'C5'), (2, 1, 'D5'), (3, 3, 'E5'), (6, 2, 'D5'), (8, 8, 'C5')], 'now the slate is warm')
cl(fl, flh, REL + 6, [(0, 6, 'G4'), (6, 2, 'C5'), (8, 2, 'D5'), (10, 2, 'E5'), (12, 4, 'D5')], 63)
cl(fl, flh, REL + 7, [(0, 16, 'C5')], 63)
for k in range(8):
    bar = REL + k; c = chord(bar)
    if k < 7: pick(bar, 63 if k < 6 else 47)
    else: fp.put(bs(bar), 16, fp.shape(FP['Copen']), 79, ring=True, text='C (all open)')
    if k < 7:
        bass(bar, [(0, 8, 'R'), (8, 6, '5'), (14, 2, 'AP')] if k < 6 else [(0, 16, 'R')], 79)
    if 2 <= k < 7:                      # the ostinato cell twice per 4/4 bar: now in phase with the bar
        for j in (0, 8):
            for jj, (oo, ln, nm, s_, f) in enumerate(CELL_LO):
                el.put(bs(bar) + j + oo, ln, [(s_, f, 'normal')], 79 if jj == 0 else 47, ring=True)
    st.put(bs(bar), 16, chordnotes(st, PAD[c]), 63 if k < 7 else 47)
    if k in (0, 2, 4, 6): pn.put(bs(bar), 16, chordnotes(pn, PIANO[c]), 63)
    if k < 6: dpat(bar, {LT: 'X.......x.......', SHK: 'x...g...x...g...'} if k % 2 == 0 else {LT: 'X.......x.......', SHK: 'x...g...x...g.g.'})
    elif k == 6: dpat(bar, {LT: 'x...............'})
    else: dpat(bar, {FT: 'x...............'})

DR.flush(dr, gpcore.cursor, mix=False)
write(OUT, 'Ten Months on the Wing', TEMPO,
      [(fp, 25, 0, False, 0), (el, 27, 1, False, 0), (pn, 0, 2, False, 0), (st, 48, 3, False, 0), (fl, 73, 4, False, 0),
       (ba, 33, 5, False, 0), (vo, 53, 6, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(7, V.text()), mix=False,
      extra_cfg=dict(bass_track=6, rhythm_tracks=[1, 2], drum_track=8, vocal=True))
print(dict(zip(['INTRO', 'V1', 'C1', 'V2', 'C2', 'POLY', 'V3', 'CF', 'REL'], SB)), 'syllables', V.count)
