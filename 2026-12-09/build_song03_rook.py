"""Song 03 (2026-12-09): 'Rook to the Light' - UK drill / grime-flavoured rap groove, half-time feel at 142 BPM:
3-3-2 hats with 8th- and 16th-triplet rolls, snare on 3 (and the last sixteenth of every 2nd bar), sliding 808-role bass
with gaps, clean dark guitar arpeggio motif, strings on half-note triplets, rapped verses in hand-made 16th / 8th-triplet
syllable cells against the straight 16ths, sung hook.
F# harmonic minor (F# G# A B C# D E#; V = C# major with E#), 142 BPM, 4/4, 104 bars = 2:55.8.
Tuning: DROP C# (C# G# C# F# A# D#) clean guitar (open A# and D# strings never played: not in the key);
4-string drop C# bass (C# G# C# F#) as the 808 role; strings on a high staff.
Story: old Rufus hustles chess at the concrete tables in the park; he sits a restless twelve-year-old down and teaches
him to see three moves ahead; the kid turns away from the fast money; years later the old man is gone and the kid,
grown, sits at the same table teaching another runaway - "rook to the light".
Engine mix06 (beat = 420 units; 16th 105, 8th 210; 8th triplet 140, 16th triplet 70, quarter triplet 280, half triplet 560)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, Q, E, S, T, H3, ET, BS, line

TEMPO = 142
SCALE = [6, 8, 9, 11, 1, 2, 5]
GTR = [63, 58, 54, 49, 44, 37]          # drop C#: D#4 A#3 F#3 C#3 G#2 C#2 (high to low)
BASS = [42, 37, 32, 25]                 # drop C# bass: F#2 C#2 G#1 C#1
HI = [76, 71, 67, 62, 57, 52]
STD = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '03_Rook_to_the_Light_drill-rap_F-sharp-harmonic-minor_dropCsharp.gp5')
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro (the concrete tables)', 8)            # 1
sec('Verse 1 (rap: Rufus)', 16)                  # 9
sec('Hook 1 (sung)', 8)                          # 25
sec('Verse 2 (rap: three moves)', 16)            # 33
sec('Hook 2', 8)                                 # 49
sec('Bridge (slow triplets: the empty table)', 8)  # 57
sec('Verse 3 (rap: twenty years on)', 16)        # 65
sec('Hook 3 x2', 16)                             # 81
sec('Outro (rook to the light)', 8)              # 97
NB = len(gpcore.BARS); assert NB == 104
INTRO, V1, HK1, V2, HK2, BR, V3, HK3, OUTRO = SEC.values()

H = {}
def setH(b0, lst):
    for i, c in enumerate(lst): H[b0 + i] = [(0, c)]
LOOP = ['F#m', 'F#m', 'D', 'C#']
HOOK = ['F#m', 'D', 'Bm', 'C#']
setH(INTRO, LOOP * 2)
for b0 in (V1, V2, V3): setH(b0, LOOP * 4)
for b0 in (HK1, HK2, HK3, HK3 + 8): setH(b0, HOOK * 2)
setH(BR, ['D', 'D', 'Bm', 'Bm', 'D', 'D', 'C#', 'C#'])
setH(OUTRO, ['F#m', 'D', 'Bm', 'C#', 'F#m', 'D', 'C#', 'F#m'])
assert len(H) == NB
def ch(bar): return H[bar][0][1]
TONES = {'F#m': ['F#', 'A', 'C#'], 'D': ['D', 'F#', 'A'], 'C#': ['C#', 'F', 'G#'], 'Bm': ['B', 'D', 'F#']}   # F = E#
ROOT1 = {'F#m': 'F#1', 'D': 'D1', 'C#': 'C#1', 'Bm': 'B1'}
FIFTH1 = {'F#m': 'C#2', 'D': 'A1', 'C#': 'G#1', 'Bm': 'F#1'}

cg = TrackBuilder(GTR, 'Clean Guitar (drop C#)')
st = TrackBuilder(HI, 'Strings')
ba = TrackBuilder(BASS, '808 Bass (drop C#)')
vo = TrackBuilder(STD, 'Voice (rap + hook)')
dr = TrackBuilder([0] * 6, 'Drums')
gh = Hand(cg, 0, 9, 3); sh = Hand(st, 0, 15, 5); bh = Hand(ba, 0, 12, 5)
VH = Hand(vo, 0, 14, 4)
V = Voice(vo, VH)

# ---------------- motif ("three moves"): an 8th-note-triplet fall C#4-A3-F#3, then B3 on the 'e' of 2... wait, slot 6 ('&' of 2), A3 held ----------------
# the triplet against the straight 16th grid is the idea of the whole song (Slow Triplets sheet: 8th-note triplets)
MOTIF = {'F#m': [(0, ET, 'C#4'), (ET, ET, 'A3'), (2 * ET, ET, 'F#3'), (6 * S, 2 * S, 'B3'), (8 * S, Q + E, 'A3')],
         'D':   [(0, ET, 'D4'), (ET, ET, 'A3'), (2 * ET, ET, 'F#3'), (6 * S, 2 * S, 'B3'), (8 * S, Q + E, 'D4')],
         'C#':  [(0, ET, 'C#4'), (ET, ET, 'G#3'), (2 * ET, ET, 'F3'), (6 * S, 2 * S, 'B3'), (8 * S, Q + E, 'G#3')],
         'Bm':  [(0, ET, 'D4'), (ET, ET, 'B3'), (2 * ET, ET, 'F#3'), (6 * S, 2 * S, 'A3'), (8 * S, Q + E, 'B3')]}
ANSWER = {'F#m': [(2 * Q, ET, 'F#3'), (2 * Q + ET, ET, 'A3'), (2 * Q + 2 * ET, ET, 'C#4'), (3 * Q, Q, 'A3')],
          'D':   [(2 * Q, ET, 'F#3'), (2 * Q + ET, ET, 'A3'), (2 * Q + 2 * ET, ET, 'D4'), (3 * Q, Q, 'A3')],
          'C#':  [(2 * Q, ET, 'F3'), (2 * Q + ET, ET, 'G#3'), (2 * Q + 2 * ET, ET, 'C#4'), (3 * Q, Q, 'G#3')],
          'Bm':  [(2 * Q, ET, 'F#3'), (2 * Q + ET, ET, 'B3'), (2 * Q + 2 * ET, ET, 'D4'), (3 * Q, Q, 'B3')]}
def gtr(bar, what='motif', vel=95):
    c = ch(bar)
    toks = MOTIF[c] if what == 'motif' else ANSWER[c]
    line(cg, gh, bar, toks, vel=vel, ring=True)

# ---------------- 808 role (drop C# bass): hand-written bar rhythms with gaps; '/' = slide into the next note ----------------
B808 = {
 'a': [(0, 5 * S, 'R'), (7 * S, 3 * S, 'O/'), (10 * S, 4 * S, 'R'), (14 * S, 2 * S, '5')],
 'b': [(0, 4 * S, 'R'), (5 * S, 2 * S, 'R'), (7 * S, 3 * S, '5'), (10 * S, 4 * S, 'O/'), (14 * S, 2 * S, 'R')],
 'c': [(0, 8 * S, 'R/'), (10 * S, 6 * S, '5')],
 'd': [(0, 3 * S, 'R'), (3 * S, 3 * S, 'R'), (6 * S, 2 * S, 'O/'), (8 * S, 6 * S, '5')],
 'h': [(0, 6 * S, 'R'), (6 * S, 4 * S, '5/'), (10 * S, 6 * S, 'R')],            # hook: long notes, 3+3+2-ish
 'trip': [(0, T, 'R'), (T, T, '5'), (2 * T, T, 'O/'), (2 * Q, 2 * Q, 'R')],      # bridge: quarter-note triplets
 'hold': [(0, 4 * Q, 'R')],
}
def b808(bar, kind, vel=111):
    c = ch(bar)
    for p, ln, r in B808[kind]:
        slide = r.endswith('/'); r = r.rstrip('/')
        m = {'R': N(ROOT1[c]), '5': N(FIFTH1[c]), 'O': N(ROOT1[c]) + 12}[r]
        e = ba.put(BS(bar) + p, ln, [bh(m)], vel if r == 'R' else vel - 16)
        if slide: e['slide'] = True

# ---------------- drums: drill half-time; hats in 3-3-2 with triplet rolls ----------------
K_, SN, SS, HAT, OHAT, CLAP, CRASH, T1_, T2_, T3_, RIDE = 36, 38, 37, 42, 46, 39, 49, 48, 45, 41, 51
DR = Drums(Q)
HAT332 = [0, 3, 6, 8, 11, 14]
def drill(bar, k, roll=None, kick='x....x....x.....', snare2=True, crash=False, hats=True):
    b0 = BS(bar)
    rb = {'trip16': {3}, 'trip8': {2, 3}, 'trip8b': {1}}.get(roll, set())
    for i, c in enumerate(kick):       # a kick that falls inside a rolled (triplet) beat moves to that beat's start
        if c == 'x': DR.hit(b0 + (i * S if (i * S) // Q not in rb or (i * S) % Q == 0 else ((i * S) // Q) * Q), K_, 111)
    DR.hit(b0 + 8 * S, [SN, CLAP], 111)
    if snare2 and k % 2 == 1:      # the late drill snare: last 16th of the bar, or the last triplet when the hats roll
        DR.hit(b0 + (15 * S if roll not in ('trip16', 'trip8') else 11 * ET), SN, 111)
    if k % 2 == 0 and 3 not in rb: DR.hit(b0 + 12 * S + S, SS, 63)
    if crash: DR.hit(b0, CRASH, 111)
    rolled = set()
    if roll == 'trip16':          # 16th-note-triplet roll on beat 4 (six hats: a triplet nested in the beat)
        for i in range(6): DR.hit(b0 + 3 * Q + i * 70, HAT, 63 + 16 * (i % 3 == 0)); rolled.add(3)
    elif roll == 'trip8':         # 8th-note triplets across beats 3-4
        for i in range(6): DR.hit(b0 + 2 * Q + i * ET, HAT, 79 + 16 * (i % 3 == 0)); rolled |= {2, 3}
    elif roll == 'trip8b':        # 8th-note triplets on beat 2 only
        for i in range(3): DR.hit(b0 + Q + i * ET, HAT, 79 + 16 * (i == 0)); rolled.add(1)
    if hats:
        for s_ in HAT332:
            if (s_ * S) // Q not in rolled: DR.hit(b0 + s_ * S, HAT, 95 if s_ in (0, 8) else 79)
    if roll in ('trip16', 'trip8'):   # keep kick/snare hits off the rolled beats' triplet spots? (they are on the beat or 'a' of 4: fine)
        pass

def roll_for(k):
    return {3: 'trip16', 7: 'trip8', 11: 'trip16', 15: 'trip8', 5: 'trip8b', 13: 'trip8b'}.get(k)

# ---------------- rap: hand-made syllable cells (16th and 8th-triplet positions), one bar per line ----------------
def s16(*sl): return [x * S for x in sl]
def t8(*ix): return [x * ET for x in ix]
CELLS = {
 ('s', 6): s16(0, 2, 4, 6, 8, 12), ('s', 7): s16(0, 2, 3, 6, 8, 10, 12), ('s', 8): s16(0, 2, 3, 6, 8, 10, 11, 14),
 ('s', 9): s16(0, 1, 2, 4, 6, 8, 9, 10, 12), ('s', 10): s16(0, 1, 2, 4, 6, 7, 8, 10, 12, 14),
 ('s', 11): s16(0, 1, 2, 3, 4, 6, 8, 9, 10, 12, 14),
 ('t', 7): t8(0, 1, 2, 3, 4, 5) + s16(12), ('t', 8): t8(0, 1, 2, 3, 4, 5) + s16(8, 12), ('t', 9): t8(0, 1, 2, 3, 4, 5, 6, 7, 8),
 ('t', 10): t8(0, 1, 2, 3, 4, 5) + s16(8, 10, 11, 12), ('t', 11): t8(0, 1, 2, 3, 4, 5, 6, 7, 8) + s16(12, 14),
 ('l', 8): s16(2, 4) + t8(6, 7, 8, 9, 10, 11), ('l', 9): s16(2, 4, 6) + t8(6, 7, 8, 9, 10, 11),
 ('l', 10): s16(1, 2, 4, 6) + t8(6, 7, 8, 9, 10, 11), ('l', 7): s16(4, 6) + t8(6, 7, 8, 9, 10),
}
STYLE = ['s', 'l', 's', 't']        # A B A C per four lines: early straight call, late triplet answer, call, full triplet close
def syl(text): return [x for x in text.replace('-', ' ').split(' ') if x]
def rap_bar(bar, text, i, lift=False):
    n = len(syl(text)); want = STYLE[i % 4]
    for style in (want, 't', 's', 'l'):
        if (style, n) in CELLS: pos = CELLS[(style, n)]; break
    else: raise ValueError(text)
    c = ch(bar); tones = TONES[c]
    low = {'F#m': 'F#3', 'D': 'F#3', 'C#': 'F3', 'Bm': 'F#3'}[c]
    mid = {'F#m': 'A3', 'D': 'A3', 'C#': 'G#3', 'Bm': 'B3'}[c]
    high = {'F#m': 'C#4', 'D': 'D4', 'C#': 'C#4', 'Bm': 'D4'}[c]
    spec = []
    for j, p in enumerate(pos):
        nxt = pos[j + 1] if j + 1 < len(pos) else min(4 * Q, p + Q)
        ln = nxt - p
        strong = (p % Q == 0) or (p % E == 0 and p % ET == 0) or (p % (3 * ET) == 0)
        if j == len(pos) - 1: m = high if lift else low       # line ends fall (or lift on every 4th line)
        elif strong: m = mid if (j // 2) % 2 == 0 else high
        else: m = mid if j % 3 == 2 else low
        spec.append((BS(bar) + p, ln, m))
    V.sing(spec, text)

def rap_verse(b0, lines):
    assert len(lines) == 16
    for i, txt in enumerate(lines): rap_bar(b0 + i, txt, i, lift=(i % 4 == 3))

# ================= Intro 1-8: guitar motif alone, then 808 + drums =================
for k in range(8):
    bar = INTRO + k
    gtr(bar, 'motif' if k % 2 == 0 else 'answer', 95 if k % 2 == 0 else 79)
    if k >= 4:
        b808(bar, ['c', 'a', 'c', 'd'][k - 4])
        drill(bar, k, roll='trip16' if k == 7 else None, crash=(k == 4))
    elif k >= 2:
        for i in range(6): DR.hit(BS(bar) + HAT332[i] * S, HAT, 63)

# ================= Verses: rap; the guitar plays the motif only on every 4th bar, answers in bar 2 =================
def verse_band(b0, strings=False, sparse=False):
    for k in range(16):
        bar = b0 + k
        if k % 4 == 0: gtr(bar, 'motif', 79)
        elif k % 4 == 1 and not sparse: gtr(bar, 'answer', 63)
        b808(bar, ['a', 'b', 'c', 'd'][k % 4] if not (sparse and k < 4) else ['c', 'c', 'c', 'd'][k % 4])
        drill(bar, k, roll=roll_for(k), crash=(k == 0), kick='x....x....x.....' if k % 4 != 3 else 'x.........x...x.')
        if strings:
            tl = {'F#m': ['C#5', 'A4', 'F#4'], 'D': ['D5', 'A4', 'F#4'], 'C#': ['C#5', 'G#4', 'F4'], 'Bm': ['D5', 'B4', 'F#4']}[ch(bar)]
            if k % 2 == 0: tl = tl[::-1]
            line(st, sh, bar, [(i * H3, H3, tl[i]) for i in range(3)], vel=63)   # half-note triplets: 3 against 4
rap_verse(V1, [
 'Con-crete ta-bles by the bus stop', 'old man Ru-fus with the cracked clock', 'five-pound games and a flask of tea',
 'I was twelve and I thought I was free', 'jack-et ripped, I was run-ning from home', 'he said sit, I don\'t play a-lone',
 'I moved fast, ev-ery piece on the run', 'he took my queen like he took it for fun', 'slow down, son, it\'s not a-bout speed',
 'it\'s a-bout what the oth-er man needs', 'he wants your knight, let him reach for the bait', 'then you close the door, make him wait',
 'lost ev-ery day for a year on that slab', 'lost my lunch mon-ey, lost my bus fare', 'but the board start-ed talk-ing back',
 'I could see three moves a-head on the black'])
verse_band(V1, sparse=True)
rap_verse(V2, [
 'Sum-mer came, I was there ev-ery night', 'Ru-fus with the board un-der yel-low light', 'he said peo-ple play life like a pawn',
 'push one square and then they\'re gone', 'see three moves, see the squares they can\'t', 'see the trap in the eyes of the man',
 'ol-der boys on the bench want me in', 'a fast ride, a fast pack, a fast win', 'I looked three moves past the cash in the hand',
 'saw a cell, saw my mum, saw the van', 'so I sat back down at the con-crete', 'Ru-fus nod-ded, slid the clock to me',
 'said you\'re slow now, that\'s how you know', 'speed is for the ones with no-where to go', 'pi-geons on the roof and the sun go-ing low',
 'first time I beat him, he laughed, there you go'])
verse_band(V2, strings=True)
rap_verse(V3, [
 'Twen-ty years on and the ta-ble\'s still here', 'new paint on the bench, same pi-geons up there', 'kid with a hood, got his eyes on the road',
 'run-ning from some-thing that no-bo-dy knows', 'I said sit, I don\'t play a-lone', 'set up the board like the old man showed',
 'he moves fast, ev-ery piece on the run', 'I take his queen, but not for fun', 'slow down, son, look three moves on',
 'where\'s the trap, where\'s the door, where\'s the dawn', 'he sits still, he looks up from the black', 'sees the white rook, push-es it back',
 'rook to the light, and the board goes qui-et', 'Ru-fus, I hope that you\'re watch-ing it', 'three moves a-head, that\'s the on-ly gift',
 'he lost, but he saw it, and that\'s it'])
verse_band(V3, strings=True)

# ================= Hooks (sung): the motif is the first line =================
HK_L = [
 (0, [(0, ET, 'C#4'), (ET, ET, 'A3'), (2 * ET, ET, 'F#3'), (6 * S, 2 * S, 'B3'), (8 * S, 6 * Q, 'A3')]),
 (2, [(0, E, 'A3'), (E, E, 'A3'), (Q, Q, 'D4'), (2 * Q, E, 'A3'), (2 * Q + E, Q + E, 'F#3'), (4 * Q, E, 'F3'), (4 * Q + E, 2 * Q + E, 'G#3')]),
 (4, [(0, ET, 'C#4'), (ET, ET, 'B3'), (2 * ET, ET, 'A3'), (Q + E, Q + E, 'C#4'), (4 * Q, ET, 'D4'), (4 * Q + ET, ET, 'A3'), (4 * Q + 2 * ET, ET, 'F#3'), (5 * Q + E, Q + E, 'A3')]),
 (6, [(0, E, 'D4'), (E, E, 'B3'), (Q, E, 'F#3'), (Q + E, E, 'D4'), (2 * Q, E, 'B3'), (4 * Q, 2 * Q + E, 'G#3')]),
]
def hook(b0, texts, last=False):
    for (off, toks), txt in zip(HK_L, texts):
        V.sing([(BS(b0 + off) + p, ln, m) for p, ln, m in toks], txt)
    for k in range(8):
        bar = b0 + k
        if k % 2 == 1: gtr(bar, 'answer', 95)             # the guitar answers in the vocal's held notes
        b808(bar, 'h' if k % 4 != 3 else 'd')
        drill(bar, k, roll={3: 'trip16', 7: 'trip8'}.get(k), crash=(k == 0), kick='x.........x.....' if k % 2 == 0 else 'x....x....x.....')
        tl = {'F#m': ['F#4', 'A4', 'C#5'], 'D': ['F#4', 'A4', 'D5'], 'Bm': ['F#4', 'B4', 'D5'], 'C#': ['F4', 'G#4', 'C#5']}[ch(bar)]
        if k % 2 == 1: tl = tl[::-1]
        line(st, sh, bar, [(i * H3, H3, tl[i]) for i in range(3)], vel=79)      # half-note triplets under the hook
HOOK_TXT = ['Look three moves a-head', 'see the whole board, not the square', 'rook to the light, rook to the light', 'old man\'s still sit-ting there']
hook(HK1, HOOK_TXT); hook(HK2, HOOK_TXT); hook(HK3, HOOK_TXT)
hook(HK3 + 8, ['Look three moves a-head', 'see the whole board, not the square', 'rook to the light, rook to the light', 'I\'m the one sit-ting there'])

# ================= Bridge 57-64: slow triplets - the empty table (quarter-note-triplet vocal, half-note-triplet kick) =================
BR_L = [
 (0, 'Win-ter came, the ta-ble was bare', ['A3', 'F#3', 'A3', 'D4', 'A3', 'F#3', 'A3', 'F#3']),
 (2, 'just his clock and a rook on the chair', ['B3', 'B3', 'D4', 'B3', 'F#3', 'B3', 'D4', 'B3', 'F#3']),
 (4, 'white rook stand-ing where the sun-light hit', ['A3', 'D4', 'A3', 'F#3', 'A3', 'D4', 'F#4', 'D4', 'A3']),
 (6, 'rook to the light, I\'m the one who sits', ['C#4', 'G#3', 'F3', 'G#3', 'C#4', 'G#3', 'F3', 'G#3', 'C#4']),
]
for off, txt, pitches in BR_L:
    n = len(pitches); assert n == len(syl(txt))
    pos = [i * T for i in range(6)] + [4 * Q + i * T for i in range(n - 6)]
    spec = [(BS(BR + off) + p, T if j < n - 1 else max(T, 7 * Q - p), pitches[j]) for j, p in enumerate(pos)]   # last note held to beat 4 of bar 2
    V.sing(spec, txt.replace("'", ''))
for k in range(8):
    bar = BR + k
    b808(bar, 'trip' if k % 2 == 0 else 'hold', 95)
    b0 = BS(bar)
    for i in range(3 if k % 2 == 0 else 2): DR.hit(b0 + i * H3, K_, 95)   # kick on half-note triplets (3 against 4)
    DR.hit(b0 + 2 * Q, SS if k < 4 else [SN, CLAP], 79 if k < 4 else 95)
    for s_ in ((0, 2, 4, 8, 12, 14) if k % 2 == 0 else (0, 4, 8, 12, 14)): DR.hit(b0 + s_ * S, HAT if k < 4 else RIDE, 63)   # straight hats on the beats the triplet kick leaves free
    c = ch(bar)
    tl = {'D': ['A4', 'D5', 'F#5'], 'Bm': ['F#4', 'B4', 'D5'], 'C#': ['F4', 'G#4', 'C#5']}[c]
    line(st, sh, bar, [(i * H3, H3, tl[i if k % 2 == 0 else 2 - i]) for i in range(3)], vel=79)
    if k % 2 == 1: gtr(bar, 'answer', 79)
DR.hit(BS(BR + 7) + 3 * Q, [T1_], 95); DR.hit(BS(BR + 7) + 3 * Q + ET, [T2_], 95); DR.hit(BS(BR + 7) + 3 * Q + 2 * ET, [T3_], 111)

# ================= Outro 97-104 =================
for k in range(8):
    bar = OUTRO + k
    gtr(bar, 'motif' if k % 2 == 0 else 'answer', 95 if k < 6 else 63)
    if k < 7:
        b808(bar, ['h', 'a', 'h', 'd', 'h', 'c', 'c'][k])
        drill(bar, k, roll='trip16' if k == 3 else None, crash=(k == 0), hats=(k < 6))
    else:
        b808(bar, 'hold', 95); DR.hit(BS(bar), [K_, CRASH], 111)
V.sing([(BS(OUTRO + 4) + p, ln, m) for p, ln, m in [(0, ET, 'C#4'), (ET, ET, 'B3'), (2 * ET, ET, 'A3'), (Q + E, 2 * Q + E, 'C#4')]], 'rook to the light')
V.sing([(BS(OUTRO + 6) + p, ln, m) for p, ln, m in [(0, ET, 'C#4'), (ET, ET, 'G#3'), (2 * ET, ET, 'F3'), (6 * S, 2 * S, 'G#3'), (8 * S, 8 * S + 4 * Q, 'C#4')]], 'look three moves a-head')
for k in range(8):
    c = ch(OUTRO + k); st.put(BS(OUTRO + k), 4 * Q, [sh({'F#m': 'C#5', 'D': 'D5', 'Bm': 'D5', 'C#': 'C#5'}[c])], 63)

DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Rook to the Light', TEMPO,
      [(cg, 27, 0, False, 0), (st, 48, 1, False, 0), (ba, 38, 2, False, 0), (vo, 53, 3, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(4, V.text()),
      extra_cfg=dict(bass_track=3, rhythm_tracks=[1], drum_track=5, vocal=True))
print(SEC, 'syllables', V.count)
