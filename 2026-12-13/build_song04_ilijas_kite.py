"""Song 04 (2026-12-13): "Ilija's Kite" - cinematic storytelling piece that moves between SIMPLE DOUBLE 2/4 (on the ground)
and COMPOUND DOUBLE 6/8 (in the air), with the eighth note constant - so the two pulses per bar stretch from 2 eighths to 3.
F Lydian (F G A B C D E; B is the Lydian #4, I - II = Fadd9 - G/F over an F pedal). Quarter = 90 (eighth = 180).
Metres: 2/4 (intro, verses, pre-choruses, outro), 6/8 (choruses, polymeter bridge), alternating 2/4 | 6/8 bar by bar in 'letting go'.
116 bars = 3:06.7.
Standard tuning acoustic: every open string (E A D G B E) belongs to F Lydian. Piano, strings, clarinet (the kite theme),
4-string bass, voice, drums (snare march in 2/4, ride and toms in 6/8).
Story: Grandpa Ilija built kites from newspaper and bamboo every Sunday; after he dies, Marta finds the one he never finished,
completes it with ribbons from his old blue collar, climbs above the town on a bura day and flies it; the wind pulls the string
through her fingers and she lets it go, toward him; she walks home on the ground again.
Theme (clarinet): C5 A4 G4 A4 F4 | G4 A4 B4 D5 - in 2/4 as eighths/quarters (walking), recast in 6/8 in the choruses (flying).
Engine: gpcore sixteenth slots (2/4 bar = 8 slots, 6/8 bar = 12 slots grouped 6+6, eighth = 2 slots)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from voicing import chord_notes
from day09kit import N, Hand, Drums, Voice, write

TEMPO = 90
SCALE = [5, 7, 9, 11, 0, 2, 4]                   # F G A B C D E
STD = [64, 59, 55, 50, 45, 40]
BASS = [43, 38, 33, 28]
HIGH = [76, 69, 62, 55, 48, 41]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '04_Ilijas_Kite_cinematic_F-lydian_2-4_6-8_standard.gp5')
reset()
SEC = {}
def sec(name, meters):
    st = bars(name, meters)[0]
    SEC[name] = len(gpcore.BARS) - len(meters) + 1
sec('Intro: the workshop (2/4)', ['2/4'] * 8)                     # 1
sec('Verse 1: paper wings (2/4)', ['2/4'] * 16)                   # 9
sec('Pre-chorus 1: the bura (2/4)', ['2/4'] * 8)                  # 25
sec('Chorus 1: up (6/8)', ['6/8'] * 12)                           # 33
sec('Verse 2: above the town (2/4)', ['2/4'] * 16)                # 45
sec('Pre-chorus 2 (2/4)', ['2/4'] * 8)                            # 61
sec('Chorus 2 (6/8)', ['6/8'] * 12)                               # 69
sec('Bridge: the string (6/8, 4-eighth bass figure = polymeter)', ['6/8'] * 8)   # 81
sec('Letting go (2/4 | 6/8 alternating)', ['2/4', '6/8'] * 4)     # 89
sec('Final chorus (6/8)', ['6/8'] * 12)                           # 97
sec('Outro: walking home (2/4)', ['2/4'] * 8)                     # 109
NB = len(gpcore.BARS); assert NB == 116, NB
INTRO, V1, P1, C1, V2, P2, C2, BR, LG, CF, OUTRO = SEC.values()
def bs(bar): return gpcore.BARS[bar - 1]['start']
def bl(bar): return gpcore.BARS[bar - 1]['len']

ac = TrackBuilder(STD, 'Acoustic Guitar')
pn = TrackBuilder(HIGH, 'Piano')
stg = TrackBuilder(HIGH, 'Strings')
cl = TrackBuilder(HIGH, 'Clarinet')
ba = TrackBuilder(BASS, 'Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
V = Voice(vo, Hand(vo, 0, 16, 5))
ph = Hand(pn, 0, 20, 5); clh = Hand(cl, 0, 20, 5); bh = Hand(ba, 0, 10, 3)

SHP = {'Fadd9': [3, 1, 2, 3, 'x', 1], 'G/F': [3, 0, 0, 0, 'x', 1], 'Am': [0, 1, 2, 2, 0, 'x'], 'G': [3, 0, 0, 0, 2, 3],
       'Em7': [0, 3, 0, 0, 2, 0], 'Dm7': [1, 1, 2, 0, 'x', 'x'], 'C': [0, 1, 0, 2, 3, 'x'], 'Am7': [0, 1, 0, 2, 0, 'x'],
       'Fmaj7#11': [0, 0, 2, 3, 'x', 1]}
AS = {k: ac.shape(v) for k, v in SHP.items()}
HSYM = {'Fadd9': 'Fadd9', 'G/F': 'G7',      # G/F = G triad over the F pedal (spelled G7 so the F counts as a chord tone)
        'Am': 'Am', 'G': 'G', 'Em7': 'Em7', 'Dm7': 'Dm7', 'C': 'C', 'Am7': 'Am7', 'Fmaj7#11': 'Fmaj7'}
ROOT = {'Fadd9': 'F1', 'G/F': 'F1', 'Am': 'A1', 'G': 'G1', 'Em7': 'E1', 'Dm7': 'D2', 'C': 'C2', 'Am7': 'A1', 'Fmaj7#11': 'F1'}
FIFTH = {'Fadd9': 'C2', 'G/F': 'F1', 'Am': 'E2', 'G': 'D2', 'Em7': 'B1', 'Dm7': 'A1', 'C': 'G1', 'Am7': 'E2', 'Fmaj7#11': 'C2'}
H = {}; CH = {}
def setc(b0, lst):
    for k, c in enumerate(lst): CH[b0 + k] = c; H[b0 + k] = [(0, HSYM[c])]

# ---------------- acoustic fingerpicking ----------------
def pick(bar, vel=79, pat=None):
    sh = sorted(AS[CH[bar]], key=lambda x: -x[0])          # low string first
    T, A = sh[0], sh[1]; top = {s_: (s_, f, t) for s_, f, t in AS[CH[bar]]}
    if pat is None:
        pat = [(0, 'T1'), (2, '3'), (4, 'A'), (5, '2'), (7, '1')] if bl(bar) == 8 else [(0, 'T1'), (2, '3'), (4, '2'), (6, 'A1'), (8, '3'), (10, '2')]
    for p, k in pat:
        nts = []
        if 'T' in k: nts.append(T)
        if 'A' in k: nts.append(A)
        for d in '123':
            if d in k and int(d) in top and top[int(d)] not in nts: nts.append(top[int(d)])
        if not nts: continue
        e = ac.put(bs(bar) + p, 2, nts, vel + (16 if 'T' in k or 'A' in k else 0), ring=True)
        if p == 0: e['text'] = CH[bar]
def strum(bar, vel=95):
    """6/8 strum: long-short on each dotted quarter (quarter down + eighth up on the top strings)"""
    sh = sorted(AS[CH[bar]], key=lambda x: x[0])
    for g in (0, 6):
        e = ac.put(bs(bar) + g, 4, sh, vel if g == 0 else vel - 16, ring=True)
        if g == 0: e['text'] = CH[bar]
        ac.put(bs(bar) + g + 4, 2, sh[:3], 63, ring=True)
def line(tb, hand, bar, toks, vel=95, **kw):
    for p, ln, m in toks: tb.put(bs(bar) + p, ln, [hand(m)], vel, **kw)
def pad(tb, bar, names, ln=None, vel=63):
    tb.put(bs(bar), ln or bl(bar), chord_notes(tb, names), vel)
def sing(bar, toks, text): V.sing([(bs(bar) + p, ln, m) for p, ln, m in toks], text)

# bass: 2/4 = one root per bar (5th on the second bar of a chord), last-eighth approach into a change; 6/8 = root + 5th on the dotted quarters
APPR = []
def bass(bar, mode=None):
    ch = CH[bar]; second = CH.get(bar - 1) == ch and bl(bar - 1) == bl(bar)
    if bl(bar) == 8:
        ba.put(bs(bar), 8, [bh(FIFTH[ch] if second else ROOT[ch])], 79 if second else 95); APPR.append(bar)
    else:
        ba.put(bs(bar), 6, [bh(ROOT[ch])], 95); ba.put(bs(bar) + 6, 6, [bh(FIFTH[ch])], 79); APPR.append(bar)

# ---------------- the theme ----------------
TH_WALK = [(0, 4, 'C5'), (4, 2, 'A4'), (6, 2, 'G4'), (8, 4, 'A4'), (12, 4, 'F4'), (16, 2, 'G4'), (18, 2, 'A4'), (20, 2, 'B4'), (22, 2, 'D5'), (24, 8, 'D5')]
TH_FLY = [[(0, 4, 'C5'), (4, 2, 'A4'), (6, 2, 'G4'), (8, 4, 'A4')], [(0, 2, 'G4'), (2, 2, 'A4'), (4, 2, 'B4'), (6, 6, 'D5')],
          [(0, 4, 'C5'), (4, 2, 'A4'), (6, 6, 'F4')], [(0, 2, 'G4'), (2, 2, 'B4'), (4, 2, 'D5'), (6, 6, 'G5')]]
def theme_walk(b0, tb=cl, hand=clh, vel=95):
    for p, ln, m in TH_WALK:
        bar = b0 + p // 8; tb.put(bs(bar) + p % 8, ln, [hand(m)], vel)

# ================= Intro 1-8 (2/4) =================
setc(INTRO, ['Fadd9', 'Fadd9', 'G/F', 'G/F'] * 2)
for k in range(8): pick(INTRO + k, vel=63 if k < 4 else 79)
theme_walk(INTRO, pn, ph, 79); theme_walk(INTRO + 4, cl, clh, 95)
for k in range(4, 8): bass(INTRO + k)

# ================= Verses (2/4) =================
VCH = ['Fadd9', 'Fadd9', 'G/F', 'G/F', 'Am', 'Am', 'Em7', 'Em7', 'Fadd9', 'Fadd9', 'G/F', 'G/F', 'Dm7', 'Dm7', 'C', 'C']
VL = [[(0, 2, 'C4'), (2, 2, 'D4'), (4, 4, 'F4'), (8, 2, 'A4'), (10, 2, 'G4'), (12, 4, 'A4'), (16, 12, 'B4')],
      [(0, 2, 'E4'), (2, 2, 'A4'), (4, 4, 'C5'), (8, 2, 'A4'), (10, 2, 'C5'), (12, 4, 'E5'), (16, 4, 'B4'), (20, 8, 'G4')],
      [(0, 2, 'C4'), (2, 2, 'F4'), (4, 4, 'A4'), (8, 2, 'G4'), (10, 2, 'F4'), (12, 2, 'G4'), (14, 2, 'A4'), (16, 12, 'B4')],
      [(0, 2, 'A4'), (2, 2, 'A4'), (4, 4, 'D5'), (8, 2, 'C5'), (10, 2, 'A4'), (12, 4, 'F4'), (16, 4, 'G4'), (20, 8, 'E4')]]
def verse(b0, lines, second=False):
    setc(b0, VCH)
    for k in range(16):
        pick(b0 + k, vel=79)
        if second or k >= 8: bass(b0 + k)
    for k in range(4): sing(b0 + 4 * k, VL[k], lines[k])
    if second:          # strings hold the root+5th under each line; piano answers in the last bar of each line
        for k in range(0, 16, 2):
            nm = {'Fadd9': ['F4', 'C5'], 'G/F': ['G4', 'D5'], 'Am': ['A4', 'E5'], 'Em7': ['G4', 'B4'], 'Dm7': ['D4', 'A4'], 'C': ['G4', 'C5']}[VCH[k]]
            pad(stg, b0 + k, nm, ln=16, vel=63)
    for k in range(4):
        ans = [[(4, 2, 'B4'), (6, 2, 'D5')], [(4, 2, 'D5'), (6, 2, 'B4')], [(4, 2, 'A4'), (6, 2, 'D5')], [(4, 2, 'G4'), (6, 2, 'C5')]][k]
        line(pn, ph, b0 + 4 * k + 3, ans, vel=63 if not second else 79)
verse(V1, ['Pa-per wings and bam-boo bones', 'glue and string on Sun-day morn-ings', 'I-li-ja hum-ming at the bench', 'one last kite he nev-er fin-ished'])
verse(V2, ['Bu-ra rol-ling off the hills', 'Mar-ta climbs a-bove the roof-tops', 'rib-bons from his old blue col-lar', 'lift it up and let the wind in'], second=True)

# ================= Pre-choruses (2/4): the wind arrives - strings in gallops and reverse gallops (sixteenth permutations) =================
PCH = ['Dm7', 'Dm7', 'Em7', 'Em7', 'Fadd9', 'Fadd9', 'G', 'G']
WIND = {'Dm7': ('A4', 'D5'), 'Em7': ('B4', 'E5'), 'Fadd9': ('C5', 'F5'), 'G': ('B4', 'D5')}
def pre(b0, la, lb):
    setc(b0, PCH)
    for k in range(8):
        pick(b0 + k, vel=79 + 4 * k); bass(b0 + k)
        lo, hi = WIND[PCH[k]]
        cells = [(0, 2, lo), (2, 1, lo), (3, 1, hi), (4, 1, lo), (5, 1, hi), (6, 2, lo)] if k % 2 == 0 else [(0, 1, lo), (1, 1, hi), (2, 2, lo), (4, 2, lo), (6, 1, lo), (7, 1, hi)]
        line(stg, Hand(stg, 0, 20, 5), b0 + k, cells, vel=63 + 8 * (k // 2))      # gallop '1 . & a' / reverse gallop '1 e & .'
    sing(b0, [(0, 4, 'A4'), (4, 4, 'A4'), (8, 4, 'D5'), (12, 4, 'C5'), (16, 4, 'B4'), (20, 8, 'G4')], la)
    sing(b0 + 4, [(0, 4, 'A4'), (4, 2, 'C5'), (6, 6, 'C5'), (12, 2, 'A4'), (14, 2, 'C5'), (16, 4, 'D5'), (20, 10, 'D5')], lb)
pre(P1, 'Hear the shut-ters shak-ing', 'feel the hill be-gin to lean')
pre(P2, 'Ev-ery-thing is lift-ing', 'hold your breath and start to run')

# ================= Choruses (6/8) =================
CCH = ['Fadd9', 'G', 'Am7', 'C', 'Fadd9', 'G', 'Em7', 'Am', 'Fadd9', 'G/F', 'Fadd9', 'G/F']
PADN = {'Fadd9': ['F4', 'A4', 'C5'], 'G': ['G4', 'B4', 'D5'], 'Am7': ['A4', 'C5', 'E5'], 'C': ['G4', 'C5', 'E5'], 'Em7': ['G4', 'B4', 'D5'],
        'Am': ['A4', 'C5', 'E5'], 'G/F': ['G4', 'B4', 'D5']}
def chorus(b0, l3='fly where the old man is', l4='tell him I fin-ished it well', big=False):
    setc(b0, CCH)
    for k in range(12):
        strum(b0 + k, 111 if big else 95) if (k < 8 or big) else pick(b0 + k, 95)
        bass(b0 + k)
        pad(stg, b0 + k, PADN[CCH[k]], vel=79 if big else 63)
    sing(b0, [(0, 6, 'A4'), (6, 6, 'C5'), (12, 4, 'D5'), (16, 2, 'B4'), (18, 6, 'G4')], 'Up, up, pa-per bird')
    sing(b0 + 2, [(0, 4, 'E5'), (4, 2, 'C5'), (6, 2, 'A4'), (8, 4, 'C5'), (12, 4, 'E4'), (16, 2, 'G4'), (18, 6, 'C5')], 'o-ver the roofs and the bell')
    sing(b0 + 4, [(0, 6, 'C5'), (6, 4, 'D5'), (10, 2, 'C5'), (12, 6, 'D5'), (18, 2, 'B4'), (20, 4, 'G4')], l3)
    sing(b0 + 6, [(0, 4, 'B4'), (4, 2, 'G4'), (6, 2, 'G4'), (8, 4, 'B4'), (12, 4, 'C5'), (16, 2, 'A4'), (18, 18, 'A4')], l4)
    for k in range(4): line(cl, clh, b0 + 8 + k, TH_FLY[k], vel=111 if big else 95)      # the theme takes flight in 6/8
    line(pn, ph, b0 + 1, [(6, 2, 'D5'), (8, 2, 'B4'), (10, 2, 'G4')], vel=63)            # piano answers in the vocal gaps
    line(pn, ph, b0 + 5, [(6, 2, 'D5'), (8, 2, 'G4'), (10, 2, 'B4')], vel=63)
chorus(C1); chorus(C2)

# ================= Bridge 81-88 (6/8): bass + piano loop a 4-eighth figure across 6-eighth bars (polymeter, realigns every 2 bars) =================
BCH = ['Dm7', 'Dm7', 'Em7', 'Em7', 'Fadd9', 'Fadd9', 'G', 'G']
setc(BR, BCH)
FIG_B = {'Dm7': ['D2', 'A1', 'C2', 'A1'], 'Em7': ['E1', 'B1', 'G1', 'B1'], 'Fadd9': ['F1', 'C2', 'G1', 'C2'], 'G': ['G1', 'D2', 'F1', 'D2']}
FIG_P = {'Dm7': ['F4', 'A4', 'D5', 'C5'], 'Em7': ['G4', 'B4', 'E5', 'D5'], 'Fadd9': ['A4', 'C5', 'G5', 'F5'], 'G': ['B4', 'D5', 'G5', 'F5']}
BRIDGE_FIG_STARTS = []
for g in range(4):
    ch = BCH[2 * g]; base = bs(BR + 2 * g)
    for rep in range(3):                                       # 3 figures of 8 slots = 2 bars of 12
        p0 = base + 8 * rep; BRIDGE_FIG_STARTS.append(p0)
        for i, (bn, pn_) in enumerate(zip(FIG_B[ch], FIG_P[ch])):
            ba.put(p0 + 2 * i, 2, [bh(bn)], 95 if i == 0 else 79)
            pn.put(p0 + 2 * i, 2, [ph(pn_)], 79 if i == 0 else 63)
    for k in range(2):
        pick(BR + 2 * g + k, vel=63)
        pad(stg, BR + 2 * g + k, PADN.get(ch, ['G4', 'B4', 'D5']) if ch != 'Dm7' else ['F4', 'A4', 'D5'], vel=63 + 8 * g)
H[BR + 6] = H[BR + 7] = [(0, 'G7')]          # the bass figure's F1 makes the G a G7 (F is in the key)
line(cl, clh, BR + 6, [(0, 6, 'D5'), (6, 6, 'B4')], vel=79); line(cl, clh, BR + 7, [(0, 12, 'D5')], vel=95)

# ================= Letting go 89-96: 2/4 and 6/8 alternate bar by bar =================
setc(LG, ['Am', 'G', 'Fadd9', 'G', 'Am', 'G', 'Fadd9', 'G/F'])
for k in range(8):
    b = LG + k
    if bl(b) == 8: pick(b, vel=79)
    else: strum(b, 95)
    bass(b)
    pad(stg, b, PADN[CH[b]], vel=79)
LL = lambda a, b_, c, d: [(0, 4, a), (4, 4, b_), (8, 6, c), (14, 6, d)]
sing(LG, LL('E5', 'C5', 'D5', 'B4'), 'String is pull-ing')
sing(LG + 2, LL('C5', 'A4', 'D5', 'B4'), 'fin-gers burn-ing')
sing(LG + 4, LL('E5', 'C5', 'D5', 'B4'), 'Grand-pa, take it')
sing(LG + 6, [(0, 4, 'C5'), (4, 4, 'A4'), (8, 12, 'G4')], 'I let go')

# ================= Final chorus 97-108 =================
chorus(CF, 'go where the old man is', 'tell him I\'m learn-ing it well', big=True)

# ================= Outro 109-116 (2/4): walking home =================
setc(OUTRO, ['Fadd9', 'Fadd9', 'G/F', 'G/F', 'Fadd9', 'Fadd9', 'Fmaj7#11', 'Fmaj7#11'])
for k in range(6): pick(OUTRO + k, vel=79 - 4 * k); bass(OUTRO + k)
theme_walk(OUTRO, cl, clh, 79)
ac.put(bs(OUTRO + 6), 16, AS['Fmaj7#11'], 63, ring=True)['text'] = 'Fmaj7#11'
ba.put(bs(OUTRO + 6), 16, [bh('F1')], 63)
line(pn, ph, OUTRO + 4, [(0, 4, 'C5'), (4, 2, 'A4'), (6, 2, 'G4')], vel=63); line(pn, ph, OUTRO + 5, [(0, 8, 'A4')], vel=63)

# ---------------- bass approach on the last eighth into a chord change ----------------
def sounding(tbs, t):
    out = []
    for tb in tbs:
        for e in tb.ev:
            if e['start'] <= t < e['start'] + e['length']:
                out += [tb.tuning[s_ - 1] + f for s_, f, typ in e['notes'] if typ != 'dead']
    return out
for bar in APPR:
    if bar + 1 > NB or CH.get(bar + 1) == CH[bar] or bar in range(BR, BR + 8): continue
    t = bs(bar) + bl(bar) - 2
    nxt = N(ROOT[CH[bar + 1]])
    for d in (-1, 1, -2, 2):
        cand = nxt + d
        if cand % 12 not in SCALE or cand < 28 or cand > 50: continue
        if any((cand - x) % 12 in (1, 11) for x in sounding((ac, pn, stg, cl, vo), t) + sounding((ac, pn, stg, cl, vo), t + 1)): continue
        for e in ba.ev:
            if e['start'] < t < e['start'] + e['length']: e['length'] = t - e['start']
        ba.put(t, 2, [bh(cand)], 79); break

# ---------------- drums ----------------
K_, SN, SS, HAT, RIDE, CRASH, T1, T2, T3, SHK = 36, 38, 37, 42, 51, 49, 48, 45, 41, 70
DR = Drums(4)
def dh(p, g, v): DR.hit(p, g, v)
def march(bar, vel=79, full=False):
    """2/4 snare march: kick on 1, snare on 2 with a drag (two 16ths before), shaker eighths"""
    b0 = bs(bar)
    dh(b0, K_, vel + 16); dh(b0 + 4, SN, vel + 16); dh(b0 + 3, SN, 47)
    if full: dh(b0 + 6, SN, 63); dh(b0 + 7, SN, 47)
    for i in range(4): dh(b0 + 2 * i, SHK if not full else HAT, 63)
def flow(bar, vel=95, crash=False, toms=False):
    """6/8: kick on 1, snare on 4 (the second dotted-quarter pulse), ride on every eighth"""
    b0 = bs(bar)
    dh(b0, K_, vel); dh(b0 + 6, SN, vel)
    for i in range(6): dh(b0 + 2 * i, RIDE, 79 if i in (0, 3) else 63)
    if toms: dh(b0 + 8, T2, 79); dh(b0 + 10, T3, 79)
    if crash: dh(b0, CRASH, 111)
for k in range(4, 8): dh(bs(INTRO + k), SHK, 47); dh(bs(INTRO + k) + 4, SHK, 63)
for base in (V1, V2):
    for k in range(16):
        if base == V1 and k < 8:
            for i in range(4): dh(bs(base + k) + 2 * i, SHK, 63 if i % 2 else 47)
            if k % 4 == 0: dh(bs(base + k), T3, 47)
            continue
        march(base + k, full=(k % 4 == 3))
        if base == V2 and k % 4 == 1: dh(bs(base + k) + 6, K_, 63)
for base in (P1, P2):
    for k in range(8):
        march(base + k, vel=79 + 4 * k, full=(k >= 4))
        if k < 4 and k % 2 == 1:
            for i in range(4): dh(bs(base + k) + 4 + i, SHK, 47 + 8 * i)     # shaker 16ths: the wind picking up
        if k == 7:
            for i in range(4): dh(bs(base + k) + 4 + i, [SN, SN, T1, T2][i], 95 + 8 * i)
for base in (C1, C2, CF):
    for k in range(12):
        flow(base + k, 111 if base == CF else 95, crash=(k in (0, 8)), toms=(k == 11 or k == 7))
        if k % 2 == 1: dh(bs(base + k) + 10, K_, 79)          # pickup kick into the next pulse every other bar
        if k % 4 == 2: dh(bs(base + k) + 4, SS, 63)
for p0 in BRIDGE_FIG_STARTS: dh(p0, T3, 79)                         # floor tom on every 4-eighth figure (the polymeter)
for k in range(8):
    b0 = bs(BR + k)
    for g in (0, 6): dh(b0 + g, RIDE, 79)                            # ride on the dotted quarters (the 6/8 pulse)
    if k >= 4: dh(b0 + 6, SS, 79)
    if k == 0: dh(b0, CRASH, 95)
for k in range(8):
    b = LG + k; b0 = bs(b)
    if bl(b) == 8: dh(b0, [K_, T3], 95); dh(b0 + 4, T2, 79)          # two simple pulses
    else: dh(b0, [K_, T3], 111); dh(b0 + 6, T2, 95); dh(b0 + 10, SN, 63)   # two compound pulses
    if k == 7:
        for i in range(3): dh(b0 + 6 + 2 * i, SN, 79 + 16 * i)
for k in range(4): march(OUTRO + k, vel=63)
for k in range(4, 6): dh(bs(OUTRO + k), SHK, 47)
dh(bs(OUTRO + 6), CRASH, 63)

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor, mix=False)
write(OUT, "Ilija's Kite", TEMPO,
      [(ac, 25, 0, False, 0), (pn, 0, 1, False, 0), (stg, 48, 2, False, 0), (cl, 71, 3, False, 0), (ba, 33, 4, False, 0),
       (vo, 53, 5, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(6, V.text()), mix=False,
      extra_cfg=dict(bass_track=5, rhythm_tracks=[1], drum_track=7, vocal=True, beat_slots=4))
print(SEC, 'syllables', V.count)
