"""Song 02 (2026-12-10): 'Everybody Knew the Words' - bright pop rock storytelling song.
A major (A B C# D E F# G#), 126 BPM, 4/4 throughout, 96 bars = 3:02.9.
Half-time verses and bridge (backbeat on 3) vs full-time choruses (backbeat on 2 and 4) - Understanding Meter:
the same 4/4 bar felt as two pulses or four. 16th acoustic strum whose permutation set changes per section
(sixteenth-note permutations sheet), a 3+3+2 pre-chorus with chord changes pushed to the 'and of 4' (RRG L11/L12).
Acoustic in OPEN E (E B E G# B E, low to high); electric, lead and 4-string bass in standard; piano on a high staff.
Story: for eleven years a busker has played the same song at the bottom stair of Kestrel Lane station and nobody
stopped; on the last night before the station closes for renovation the last train pulls in late, the driver holds
the doors, a grey coat starts to hum and the whole hall sings - everybody knew the words.
Engine: plain sixteenth-slot engine (gpcore.render). Run with PYTHONDONTWRITEBYTECODE=1."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write

TEMPO = 126
SCALE = [9, 11, 1, 2, 4, 6, 8]                # A B C# D E F# G#
OPEN_E = [64, 59, 56, 52, 47, 40]              # high to low: E4 B3 G#3 E3 B2 E2
STD = [64, 59, 55, 50, 45, 40]
PIANO = [76, 71, 67, 62, 57, 52]               # piano written on a high six-line staff
BASS = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '02_Everybody_Knew_the_Words_pop-rock_A-major_openE.gp5')
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro (the busker\'s tune)', 8)                     # 1
sec('Verse 1 (half-time: Kestrel Lane)', 8)              # 9
sec('Pre-chorus 1 (3+3+2 push)', 4)                      # 17
sec('Chorus 1 (full time)', 8)                           # 21
sec('Turnstile riff', 4)                                 # 29
sec('Verse 2 (half-time: plywood and tape)', 8)          # 33
sec('Pre-chorus 2 (3+3+2 push)', 4)                      # 41
sec('Chorus 2 (full time)', 8)                           # 45
sec('Trade (bass leads the riff, guitar answers)', 8)    # 53
sec('Bridge (half-time: the last train)', 8)             # 61
sec('Pre-chorus 3 (hold the doors)', 4)                  # 69
sec('Final chorus x2 (the whole hall sings)', 16)        # 73
sec('Outro (the tune alone)', 8)                         # 89
NB = len(gpcore.BARS); assert NB == 96
INTRO, V1, P1, C1, TR, V2, P2, C2, TD, BR, P3, CF, OUTRO = SEC.values()
def bs(bar): return gpcore.BARS[bar - 1]['start']

# ---------------- harmony ----------------
H = {}
def plain(b0, lst):
    for i, c in enumerate(lst): H[b0 + i] = [(0, c)]
CHOR_H = ['D', 'A', 'E', 'F#m', 'D', 'A', 'E', 'A']            # IV I V vi IV I V I
VERSE_H = ['A', 'C#m', 'D', 'A', 'F#m', 'C#m', 'D', 'E']       # I iii IV I vi iii IV V
PRE_H = ['Bm', 'D', 'F#m', 'E']                                 # ii IV vi V, changes pushed to slot 14 (and of 4)
def pre_h(b0):
    for i, c in enumerate(PRE_H):
        nxt = PRE_H[i + 1] if i < 3 else 'D'                    # the last push lands on the chorus's D
        H[b0 + i] = [(0, c), (14, nxt)]
    H[b0][0] = (0, 'Bm')
RIFF_H = lambda b0: [H.__setitem__(b0 + k, [(0, 'A')] if k % 2 == 0 else [(0, 'D'), (8, 'E')]) for k in range(4)]
plain(INTRO, CHOR_H); plain(V1, VERSE_H); pre_h(P1); plain(C1, CHOR_H); RIFF_H(TR)
plain(V2, VERSE_H); pre_h(P2); plain(C2, CHOR_H); RIFF_H(TD); RIFF_H(TD + 4)
plain(BR, ['F#m', 'D', 'A', 'E', 'F#m', 'D', 'Bm', 'E']); pre_h(P3)
plain(CF, CHOR_H); plain(CF + 8, CHOR_H); plain(OUTRO, CHOR_H)
assert len(H) == NB
# bars after a pushed change start on the pushed chord (bar k's slot-14 chord = bar k+1's chord)
for b0 in (P1, P2, P3):
    for i in range(1, 4): assert H[b0 + i][0][1] == H[b0 + i - 1][1][1]
def chord_at(bar, slot):
    if slot >= 16: bar, slot = bar + slot // 16, slot % 16
    bar = min(bar, NB)
    cur = H[bar][0][1]
    for s_, c in H[bar]:
        if s_ <= slot: cur = c
    return cur
ROOT = {'A': 9, 'D': 2, 'E': 4, 'F#m': 6, 'Bm': 11, 'C#m': 1}
FIFTH = {k: (v + 7) % 12 for k, v in ROOT.items()}
TONES = {'A': {9, 1, 4}, 'D': {2, 6, 9}, 'E': {4, 8, 11}, 'F#m': {6, 9, 1}, 'Bm': {11, 2, 6}, 'C#m': {1, 4, 8}}

ac = TrackBuilder(OPEN_E, 'Acoustic Guitar (open E)')
eg = TrackBuilder(STD, 'Electric Guitar')
lg = TrackBuilder(STD, 'Lead Guitar')
pn = TrackBuilder(PIANO, 'Piano')
ba = TrackBuilder(BASS, 'Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 9, 4); lh = Hand(lg, 0, 17, 9); eh = Hand(eg, 0, 9, 2); ph = Hand(pn, 0, 15, 5)
V = Voice(vo, Hand(vo, 0, 16, 5))

# ---------------- acoustic shapes in open E (frets high string first) ----------------
# open strings E, B (and G# in E / C#m) all belong to A major; G# is kept off the A, D and F#m chords (no G#/A rub).
AC = {'A': [0, 2, 1, 0, 0, 'x'],      # E4 C#4 A3 E3 B2  = A(add9)
      'E': [0, 0, 0, 0, 0, 0],        # all open
      'D': [0, 0, 1, 2, 3, 'x'],      # E4 B3 A3 F#3 D3  = D6/9
      'F#m': [0, 2, 1, 2, 'x', 2],    # E4 C#4 A3 F#3 F#2 = F#m7
      'Bm': [2, 3, 3, 2, 0, 'x'],     # F#4 D4 B3 F#3 B2
      'C#m': [0, 2, 0, 0, 2, 'x']}    # E4 C#4 G#3 E3 C#3
ACNAME = {'A': 'Aadd9', 'E': 'E', 'D': 'D6/9', 'F#m': 'F#m7', 'Bm': 'Bm', 'C#m': 'C#m'}
PW = {'A': [(6, 5), (5, 7), (4, 7)], 'D': [(5, 5), (4, 7), (3, 7)], 'E': [(6, 0), (5, 2), (4, 2)],
      'F#m': [(6, 2), (5, 4), (4, 4)], 'Bm': [(5, 2), (4, 4), (3, 4)], 'C#m': [(5, 4), (4, 6), (3, 6)]}
VEL = {'X': 127, 'x': 95, 'g': 63, 'p': 95}

def strum(b0, pats, scale=1.0):
    """one 16-char string per bar: X accent (all strings), x medium (top four), g ghost (top three),
    '-' the strum keeps ringing, '.' rest (hand keeps moving but misses the strings)."""
    s = ''.join(pats)
    for i, c in enumerate(s):
        if c in '-.': continue
        j = i + 1
        while j < len(s) and s[j] == '-': j += 1
        bar = b0 + i // 16; slot = i % 16
        chd = chord_at(bar, slot)
        # a ringing strum stops where the chord changes
        k = i + 1
        while k < j and chord_at(b0 + k // 16, k % 16) == chd: k += 1
        notes = ac.shape(AC[chd])
        if c == 'x': notes = sorted(notes)[:4]
        if c == 'g': notes = sorted(notes)[:3]
        kw = dict(ring=False, accent=(c == 'X'))
        if slot == 0 or any(s_ == slot for s_, _ in H[bar]): kw['text'] = ACNAME[chd]
        ac.put(bs(b0) + i, k - i, notes, int(VEL[c] * scale), **kw)

def power(b0, pats, scale=1.0):
    s = ''.join(pats)
    for i, c in enumerate(s):
        if c in '-.': continue
        j = i + 1
        while j < len(s) and s[j] == '-': j += 1
        bar = b0 + i // 16; chd = chord_at(bar, i % 16)
        k = i + 1
        while k < j and chord_at(b0 + k // 16, k % 16) == chd: k += 1
        notes = [(st, f, 'normal') for st, f in PW[chd]]
        if c == 'p': notes = notes[:2]
        eg.put(bs(b0) + i, k - i, notes, int(VEL[c] * scale), palm=(c == 'p'), accent=(c == 'X'))

SCALE_PCS = set(SCALE)
def breg(pc, lo=28): return [m for m in range(lo, lo + 12) if m % 12 == pc][0]
def bass_bar(bar, tmpl, vel=111):
    """R root, 5 fifth (below the root when it would sit high), 3 third, A approach note into the next chord's root
    (half or whole step from the key that is not a half step from the chord sounding now); '-' hold, '.' rest."""
    for i, c in enumerate(tmpl):
        if c in '-.': continue
        j = i + 1
        while j < len(tmpl) and tmpl[j] == '-': j += 1
        chd = chord_at(bar, i)
        r = breg(ROOT[chd])
        if c == 'R': m = r
        elif c == '5': m = breg(FIFTH[chd]); m = m if m <= r + 7 else m - 12
        elif c == '3': m = breg((ROOT[chd] + (3 if 'm' in chd else 4)) % 12)
        elif c == 'A':
            tgt_ch = chord_at(bar, j if j < 16 else 16)
            if tgt_ch == chd: tgt_ch = chord_at(bar + 1, 0)
            tgt = breg(ROOT[tgt_ch]); best = None
            for d in (-1, 1, -2, 2):
                m2 = tgt + d
                if m2 % 12 in SCALE_PCS and not any((m2 - t) % 12 in (1, 11) for t in TONES[chd]) and 28 <= m2 <= 40:
                    best = m2; break
            m = best if best is not None else r
        ba.put(bs(bar) + i, j - i, [bh(m)], vel if c in 'R' else vel - 16)
def bline(bar, toks, vel=111):
    for p, ln, m in toks: ba.put(bs(bar) + p, ln, [bh(m)], vel)

K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1_, T2_, T3_, TAMB, PED = 36, 38, 37, 42, 46, 51, 49, 48, 45, 41, 54, 44
DR = Drums(4)
DV = {'X': 127, 'x': 95, 'g': 47}
def dpat(bar, rows):
    for gm, pat in rows.items():
        for i, c in enumerate(pat):
            if c in '.-': continue
            DR.hit(bs(bar) + i, gm, DV.get(c, 95))
FILL = {SN: '............xxXX', T1_: '........x.x.....'}
TOMFILL = {T1_: '........xx......', T2_: '..........xx....', T3_: '............xx..', SN: '..............XX'}

def sing(bar, toks, text): V.sing([(bs(bar) + p, ln, m) for p, ln, m in toks], text)
def gline(tb, hand, bar, toks, vel=95):
    for p, ln, m in toks: tb.put(bs(bar) + p, ln, [hand(m)], vel)

def pchord(pitches):
    """put each piano chord note on its own string (highest pitch on the highest free string)"""
    ps = sorted((N(p) for p in pitches), reverse=True); out = []; used = set()
    for m in ps:
        c = [(i + 1, m - t) for i, t in enumerate(PIANO) if 0 <= m - t <= 15 and i + 1 not in used]
        st, f = min(c, key=lambda x: x[1]); used.add(st); out.append((st, f, 'normal'))
    return out
PV = {'A': ['C#4', 'E4', 'A4'], 'D': ['D4', 'F#4', 'A4'], 'E': ['E4', 'G#4', 'B4'], 'F#m': ['C#4', 'F#4', 'A4'],
      'Bm': ['D4', 'F#4', 'B4'], 'C#m': ['C#4', 'E4', 'G#4']}
def piano(b0, pats, vel=95):
    s = ''.join(pats)
    for i, c in enumerate(s):
        if c in '-.': continue
        j = i + 1
        while j < len(s) and s[j] == '-': j += 1
        bar = b0 + i // 16; chd = chord_at(bar, i % 16)
        k = i + 1
        while k < j and chord_at(b0 + k // 16, k % 16) == chd: k += 1
        pn.put(bs(b0) + i, k - i, pchord(PV[chd]), {'X': 111, 'x': vel, 'g': 63}[c], accent=(c == 'X'))

# ================= THE THEME ("the busker's tune") =================
# rises A-B-D-E in eighths from beat 1, peaks on F#5 (dotted 8th + 16th) and settles on a held E5 across the barline
MOTIF = [(0, 2, 'A4'), (2, 2, 'B4'), (4, 2, 'D5'), (6, 2, 'E5'), (8, 3, 'F#5'), (11, 1, 'F#5'), (12, 8, 'E5')]   # over D -> A
ANSW = [(0, 2, 'E5'), (2, 2, 'E5'), (4, 2, 'B4'), (6, 2, 'G#4'), (8, 3, 'B4'), (11, 1, 'C#5'), (12, 8, 'C#5')]  # over E -> F#m: falls
CLOSE = [(0, 2, 'B4'), (2, 2, 'C#5'), (4, 2, 'E5'), (6, 2, 'C#5'), (8, 4, 'B4'), (12, 4, 'G#4'), (16, 10, 'A4')]  # over E -> A
LEAD_ANS = {1: [(6, 2, 'C#5'), (8, 2, 'E5'), (10, 2, 'F#5'), (12, 4, 'E5')],
            3: [(6, 2, 'A4'), (8, 2, 'C#5'), (10, 2, 'B4'), (12, 4, 'A4')],
            5: [(6, 2, 'E5'), (8, 2, 'F#5'), (10, 2, 'A5'), (12, 4, 'E5')],
            7: [(10, 2, 'C#5'), (12, 2, 'B4'), (14, 2, 'A4')]}

# ---------------- strum permutation sets (one per section; X accent / x medium / g ghost) ----------------
# intro (busker alone): gallop '1 . & a' and '. e & a' cells
INTRO_S = ['X-xgx-xgX-xg-gxg', 'Xgx-x-xgXgx--gxg']
# verse (half-time, accents on 1 and 3): '1 . . a', scotch snap '1 e . .', '. e & a', with rests where the bass pushes
VERSE_S = ['X--gx-g-X--gx-..', 'Xg---gxgX---x-gx', 'X--gx-..X--gx-gx', 'Xg-g-gx-X--g-g..']
# pre-chorus: 3+3+2 in eighths (slots 0, 6, 12) with the change pushed to slot 14
PRE_S = ['X-g--gX-g--gx-X-', '--g--gX-g--gx-X-', '--g--gX-g--gx-X-', '--g--gX-....xxX-']
# chorus (full time, accents on 2 and 4 with the backbeat): gallop + reverse gallop + '1 e & a'
CH_S = ['x-xgX-xgx-gxX-xg', 'xgx-X-xgx-xgX-..', 'x-xgX-xgx-gxX-xg', 'xgxgX-xgxgx-X-..']

# ================= Intro 1-8: the busker alone, then the band in half-time =================
strum(INTRO, INTRO_S * 4, 0.85)
gline(lg, lh, INTRO, MOTIF, 111); gline(lg, lh, INTRO + 2, ANSW, 95); gline(lg, lh, INTRO + 4, MOTIF, 111); gline(lg, lh, INTRO + 6, CLOSE, 95)
for k in range(4, 8):
    bar = INTRO + k
    bass_bar(bar, ['R-----------..A-', 'R-------5-------', 'R-------R---..A-', 'R-------5-------'][k - 4])
    dpat(bar, {K_: 'x.........x.....', SS: '........x.......', HAT: 'x.x.x.x.x.x.x.x.', **({CRASH: 'x...............'} if k == 4 else {})})
    if k == 7: dpat(bar, {K_: 'x.........x.....', SN: '........x...xxXX', HAT: 'x.x.x.x.........'})

# ================= Verses (half-time) =================
VM = [[(0, 2, 'E4'), (2, 2, 'A4'), (4, 6, 'B4'), (10, 2, 'A4'), (12, 2, 'C#5'), (14, 2, 'B4'), (16, 8, 'G#4')],             # A, C#m
      [(0, 2, 'F#4'), (2, 2, 'A4'), (4, 2, 'A4'), (6, 6, 'B4'), (12, 2, 'A4'), (14, 2, 'B4'), (16, 4, 'C#5'), (20, 8, 'A4')],  # D, A
      [(0, 2, 'C#5'), (2, 2, 'C#5'), (4, 2, 'E5'), (6, 6, 'C#5'), (12, 2, 'B4'), (14, 2, 'A4'), (16, 8, 'G#4')],            # F#m, C#m
      [(0, 2, 'F#4'), (2, 2, 'A4'), (4, 2, 'B4'), (6, 6, 'D5'), (12, 2, 'B4'), (14, 2, 'A4'), (16, 2, 'B4'), (18, 8, 'G#4')]]  # D, E
# piano answers in the vocal's rests (second bar of each line), built from the motif's rising A-B-D-E cell
PANS = [[(8, 2, 'C#5'), (10, 2, 'E5'), (12, 2, 'F#5'), (14, 2, 'E5')],    # C#m
        [(12, 2, 'C#5'), (14, 2, 'E5')],                                 # A
        [(8, 2, 'B4'), (10, 2, 'C#5'), (12, 2, 'E5'), (14, 2, 'G#5')],     # C#m
        [(10, 2, 'B4'), (12, 2, 'E5'), (14, 2, 'B4')]]                    # E
def verse(b0, lines, second):
    strum(b0, VERSE_S * 2, 0.9 if not second else 1.0)
    for k in range(8):
        bar = b0 + k
        if not second:
            bass_bar(bar, ['R-------5-----A-', 'R-----------5---', 'R-----5.R-------', 'R-------5---R-A-'][k % 4])
            dpat(bar, {K_: ['x.....x.........', 'x.........x.....', 'x.....x...x.....', 'x.........x.x...'][k % 4],
                       SN: '........x.......', HAT: 'x.x.x.x.x.x.x.x.' if k % 4 != 3 else 'x.x.x.x.x.x.x.o.'.replace('o', 'x')})
        else:
            bass_bar(bar, ['R-----5-5-----A-', 'R-------R-----5-', 'R-----5.R---5---', 'R-------5-5-R-A-'][k % 4])
            dpat(bar, {K_: ['x.....x.........', 'x.........x.x...', 'x.....x...x.....', 'x..x......x.....'][k % 4],
                       SN: '........x.......' if k % 2 == 0 else '........x......g', RIDE: 'x.x.x.x.x.x.x.x.',
                       **({OHAT: '..............x.'} if k % 4 == 3 else {})})
        if k == 7: dpat(bar, FILL if not second else TOMFILL)
    for i, txt in enumerate(lines): sing(b0 + 2 * i, VM[i], txt)
    if second:
        power(b0, ['x-------..p.p...', 'x-------..p.p...', 'x-------..p.p...', 'x-------..p.p...'] * 2, 0.85)
        piano(b0, ['x---------------', 'x-------........', 'x---------------', 'x-------........'] * 2, 79)
        for i in range(4):
            gline(pn, ph, b0 + 2 * i + 1, PANS[i], 95)
    else:
        for i in (2, 3):
            gline(pn, ph, b0 + 2 * i + 1, PANS[i], 79)
verse(V1, ['Kes-trel Lane, the bot-tom stair', 'e-lev-en years, the same three chords', 'coats and col-lars hur-ry by', 'no-bod-y stops, no-bod-y stays'], False)
verse(V2, ['ply-wood on the tic-ket hall', 'and yel-low tape on ev-ery gate', 'mid-night is the last train out', 'so I play it all the way through'], True)

# ================= Pre-choruses: 3+3+2 (dotted quarter, dotted quarter, quarter), changes pushed to the and of 4 =================
PM = [[(0, 6, 'B4'), (6, 6, 'D5'), (12, 6, 'E5')],
      [(4, 2, 'D5'), (6, 6, 'E5'), (12, 6, 'F#5')],
      [(4, 2, 'C#5'), (6, 2, 'C#5'), (8, 3, 'E5'), (11, 1, 'C#5'), (12, 2, 'B4'), (14, 2, 'B4')],
      [(0, 4, 'G#4'), (4, 2, 'B4'), (6, 6, 'E5')]]
def pre(b0, lines, n):
    strum(b0, PRE_S)
    power(b0, ['X-----X-----x-X-', '------X-----x-X-', '------X-----x-X-', '------X-....xxX-'])
    piano(b0, ['......x.....x...', '......x.....x...', '......x.....x...', '......x.........'], 95)
    for k in range(4):
        bar = b0 + k
        last = k == 3
        bass_bar(bar, ['R-----R-----R-R-', '------R-----R-R-', '------R-----5-R-',
                       ['------R-.-5-..R-', '------R-5-R-5-R-', '------R-.-R-..R-'][n]][k])
        if not last:
            dpat(bar, {K_: 'x.....x.....x.x.', SN: '............x...', HAT if n != 1 else RIDE: 'x.x.x.x.x.x.x.x.', **({CRASH: 'x...............'} if k == 0 else {})})
        else:
            dpat(bar, {K_: 'x.....x.......x.', SN: '........xxxxXXXX' if n != 1 else '....x...xx.xXXXX', CRASH: '..............x.'})
    for i, txt in enumerate(lines): sing(b0 + i, PM[i], txt)
pre(P1, ['one more song', 'one more train', 'one more time be-fore they', 'close the doors'], 0)
pre(P2, ['ev-ery nod', 'ev-ery coin', 'ev-ery face that hur-ried', 'past my case'], 1)
pre(P3, ['hold the doors', 'hold the train', 'let it wait a lit-tle', 'lon-ger now'], 2)

# ================= Choruses (full time) =================
def chorus(b0, l2, l4, big=False, last=False):
    strum(b0, CH_S * 2)
    power(b0, ['X---x-x-X---x-x-', 'X---x-x-x-x-X-..', 'X---x-x-X---x-x-', 'X---x-x-x-x-X-..',
               'X---x-x-X---x-x-', 'X---x-x-x-x-X-..', 'X---x-x-X---x-x-', ('X---x-x-x-x-X-..' if not last else 'X---------------')])
    piano(b0, ['..x...x...x...x.'] * 7 + ['..x...x...x.....' if not last else 'X---------------'], 95)
    for k in range(8):
        bar = b0 + k
        if last and k == 7:
            bass_bar(bar, 'R---------------'); dpat(bar, {K_: 'x...............', CRASH: 'X...............'}); continue
        bass_bar(bar, ['R-R-R-R-5-5-R-A-', 'R-R-5-5-R-R-..A-', 'R-R-R-R-5-5-R-A-', 'R-R-5-5-R-..5-A-'][k % 4] if k != 7
                 else 'R-R-5-5-R-R-..A-')
        kick = ['x.....x.x.......', 'x.....x.x.....x.', 'x.....x.x...x...', 'x.x...x.x.......'][k % 4]
        dpat(bar, {K_: kick, SN: '....X.......X...', (OHAT if not big else RIDE): 'x.x.x.x.x.x.x.x.',
                   TAMB: '....x.......x...' if not big else 'x.x.x.x.x.x.x.x.', **({CRASH: 'X...............'} if k % 4 == 0 else {})})
        if k == 7: dpat(bar, {SN: '....X.......xxXX', T1_: '........x.x.....'})
    sing(b0, MOTIF, 'Ev-ery-bod-y knew the words'); sing(b0 + 2, ANSW, l2)
    sing(b0 + 4, MOTIF, 'ev-ery-bod-y knew the words'); sing(b0 + 6, CLOSE, l4)
    for k, toks in LEAD_ANS.items():
        if last and k == 7: continue
        gline(lg, lh, b0 + k, toks if not big else [(p, l, N(m) + 12 if N(m) + 12 <= N('A5') else m) for p, l, m in toks], 95)
chorus(C1, 'all the ones who walked on by', 'they\'d been hum-ming all a-long')
chorus(C2, 'ev-ery head that nev-er turned', 'now they sing it back to me')
chorus(CF, 'grey coat, nurse and tic-ket man', 'ech-o down the hun-dred stairs')
chorus(CF + 8, 'ev-ery stran-ger on the stair', 'they\'d been hum-ming all a-long', big=True, last=True)

# ================= The turnstile riff (electric) and the trade (bass leads) =================
RIFF1 = [(0, 2, 'A2'), (3, 1, 'A2'), (4, 2, 'C#3'), (6, 2, 'E3'), (10, 2, 'F#3'), (12, 2, 'E3')]       # over A
RIFF2 = [(0, 2, 'D3'), (3, 1, 'D3'), (4, 2, 'F#3'), (6, 2, 'A3'), (10, 2, 'G#3'), (12, 2, 'B3')]       # over D | E
RIFF1B = [(0, 3, 'A2'), (3, 1, 'A2'), (6, 2, 'C#3'), (8, 2, 'E3'), (12, 2, 'F#3')]                       # hits moved
RIFF2B = [(0, 3, 'D3'), (3, 1, 'D3'), (6, 2, 'F#3'), (8, 2, 'E3'), (12, 2, 'G#3')]
BRIFF1 = [(0, 2, 'A1'), (3, 1, 'A1'), (4, 2, 'C#2'), (6, 2, 'E2'), (10, 2, 'F#2'), (12, 2, 'E2'), (14, 2, 'C#2')]
BRIFF2 = [(0, 2, 'D2'), (3, 1, 'D2'), (4, 2, 'F#2'), (6, 2, 'A1'), (8, 2, 'E1'), (10, 2, 'G#1'), (12, 2, 'B1'), (14, 2, 'G#1')]
def riff_drums(bar, k, busy):
    dpat(bar, {K_: 'x..xx.....x.x...' if k % 2 == 0 else 'x..x....x.x.x...', SN: '....x.......x...',
               HAT if not busy else OHAT: 'x.x.x.x.x.x.x.x.', **({CRASH: 'x...............'} if k == 0 else {})})
# turnaround 29-32: riff on electric, bass holds the root and fills the riff's rests (slots 8-9 and 14-15)
for k in range(4):
    bar = TR + k
    gline(eg, eh, bar, (RIFF1 if k < 2 else RIFF1B) if k % 2 == 0 else (RIFF2 if k < 2 else RIFF2B), 111)
    bline(bar, [(0, 6, 'A1'), (8, 2, 'E1'), (14, 2, 'C#2')] if k % 2 == 0 else [(0, 6, 'D2'), (8, 4, 'E1'), (14, 2, 'G#1')])
    riff_drums(bar, k, False)
    if k == 3: dpat(bar, {SN: '....x.......xxXX'})
strum(TR, ['X-------x--gx---', 'X-------X-------'] * 2, 0.8)
# trade 53-60: 53-56 bass plays the riff alone (it leads); 57-58 guitar takes it and the bass answers in the rests;
# 59-60 beat trade: guitar on beats 1 and 3, bass on beats 2 and 4
for k in range(4):
    bar = TD + k
    bline(bar, BRIFF1 if k % 2 == 0 else BRIFF2, 111)
    dpat(bar, {K_: 'x..xx.....x.x...' if k % 2 == 0 else 'x..x....x.x.x...', HAT: 'x.x.x.x.x.x.x.x.', **({SN: '............x...'} if k >= 2 else {}),
               **({CRASH: 'x...............'} if k == 0 else {})})
strum(TD, ['x---------------', 'x-------x-------'] * 2, 0.75)
for k in range(2):
    bar = TD + 4 + k
    gline(eg, eh, bar, RIFF1 if k == 0 else RIFF2, 111)
    bline(bar, [(0, 2, 'A1'), (8, 2, 'C#2'), (14, 2, 'C#2')] if k == 0 else [(0, 2, 'D2'), (8, 2, 'E1'), (14, 2, 'G#1')])
    riff_drums(bar, k, True)
gline(eg, eh, TD + 6, [(0, 4, 'A2'), (8, 4, 'E3')], 111)          # beat trade: guitar 1 and 3
bline(TD + 6, [(4, 2, 'C#2'), (6, 2, 'E2'), (12, 2, 'E2'), (14, 2, 'C#2')])   # bass 2 and 4
gline(eg, eh, TD + 7, [(0, 4, 'D3'), (8, 4, 'E3')], 111)
bline(TD + 7, [(4, 2, 'F#2'), (6, 2, 'A1'), (12, 2, 'B1'), (14, 2, 'G#1')])
dpat(TD + 6, {K_: 'x.......x.......', SN: '....x.......x...', OHAT: 'x.x.x.x.x.x.x.x.'})
dpat(TD + 7, {K_: 'x.......x.......', SN: '....x.......xxXX', OHAT: 'x.x.x.x.x.......'})
strum(TD + 4, ['X---x-gxX-------', 'X---x-gxX---x-gx', 'X-------X-------', 'X-------X---x-..'], 0.8)
gline(lg, lh, TD + 4, [(0, 8, 'E5'), (8, 8, 'C#5')], 79); gline(lg, lh, TD + 5, [(0, 8, 'F#5'), (8, 8, 'G#5')], 79)

# ================= Bridge 61-68 (half-time): the last train =================
strum(BR, ['X---x---x---x---'] * 4 + ['X---x-g-X---x-gx'] * 3 + ['X---x-gxXgxgXgxg'], 0.85)   # plain quarters, then build
BM = [[(4, 2, 'C#5'), (6, 2, 'C#5'), (8, 4, 'E5'), (12, 2, 'C#5'), (14, 2, 'B4'), (16, 8, 'A4')],
      [(4, 2, 'C#5'), (6, 2, 'C#5'), (8, 4, 'B4'), (12, 2, 'A4'), (14, 2, 'B4'), (16, 8, 'G#4')],
      [(4, 2, 'C#5'), (6, 2, 'E5'), (8, 4, 'F#5'), (12, 2, 'E5'), (14, 2, 'C#5'), (16, 8, 'D5')],
      [(4, 2, 'B4'), (6, 2, 'D5'), (8, 4, 'F#5'), (12, 2, 'E5'), (14, 2, 'D5'), (16, 8, 'E5')]]
for i, txt in enumerate(['the last train pulls in late', 'the driv-er holds the doors', 'a grey coat starts to hum', 'then the whole hall joins in']):
    sing(BR + 2 * i, BM[i], txt)
for k in range(8):
    bar = BR + k
    if k < 4:
        bass_bar(bar, 'R---------------' if k % 2 == 0 else 'R-------5-------', 95)
        if k >= 2: dpat(bar, {SS: '........x.......'})
    else:
        bass_bar(bar, ['R-------5-----A-', 'R-----5-R-------', 'R-------5-----A-', 'R-----R-R-R-R-R-'][k - 4])
        dpat(bar, {K_: 'x.........x.....' if k < 7 else 'x...x...x...x...', SN: '........x.......' if k < 7 else '........xxxxXXXX',
                   HAT: 'x.x.x.x.x.x.x.x.'})
piano(BR, ['x-------........', 'x-------........', 'x-------........', 'x-------........'], 63)
piano(BR + 4, ['x-------x-------', 'x-------x-------', 'x-------x-------', 'x---x---x---x---'], 79)
power(BR + 4, ['x---------------', 'x---------------', 'x---------------', 'x---x---x---x---'], 0.8)

# ================= Outro 89-96: the tune alone again =================
strum(OUTRO, INTRO_S * 3 + ['X-xgx-xgX---x---', 'X---------------'], 0.85)
gline(lg, lh, OUTRO, MOTIF, 111); gline(lg, lh, OUTRO + 2, ANSW, 95); gline(lg, lh, OUTRO + 4, MOTIF, 95)
gline(lg, lh, OUTRO + 6, CLOSE, 79)              # the closing line lands on A4 in the last bar
for k in range(8):
    bar = OUTRO + k
    if k < 4:
        bass_bar(bar, ['R-------5-----A-', 'R-----------5---', 'R-------5-----A-', 'R-------R-------'][k], 95)
        dpat(bar, {K_: 'x.........x.....', SS: '........x.......', HAT: 'x.x.x.x.x.x.x.x.' if k < 3 else 'x...x...x...x...'})
    elif k >= 6:
        bass_bar(bar, 'R-------5-------' if k == 6 else 'R---------------', 95)
        dpat(bar, {K_: 'x.......x.......', SS: '....x.......x...'} if k == 6 else {K_: 'x...............', CRASH: 'x...............'})
    elif k < 6:
        bass_bar(bar, 'R---------------' if k == 4 else 'R-------5-----A-', 79)
        dpat(bar, {SS: '........x.......'})
piano(OUTRO + 6, ['x---------------'], 63)

DR.flush(dr, gpcore.cursor, mix=False)
write(OUT, 'Everybody Knew the Words', TEMPO,
      [(ac, 25, 0, False, 0), (eg, 29, 1, False, 0), (lg, 27, 2, False, 0), (pn, 0, 3, False, 0), (ba, 33, 4, False, 0),
       (vo, 53, 5, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(6, V.text()), mix=False,
      extra_cfg=dict(bass_track=5, rhythm_tracks=[1, 2], drum_track=7, vocal=True))
print(SEC, 'syllables', V.count)
