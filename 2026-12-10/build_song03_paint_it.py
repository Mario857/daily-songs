"""Song 03 (2026-12-10): 'Paint It Before It Falls' - Latin-tinged rap groove on a DEMBOW (kick on every beat, snare on the
3+3+2 tresillo spots 4, 7, 12, 15 of 16), nylon guitar riff + flamenco-flavoured rasgueado stabs, marimba permutation figure,
808-role 5-string bass answering in the nylon's gaps, rapped verses in straight / tresillo / late / triplet flow cells,
sung hook, slow-triplet bridge, 808-vs-nylon trade.
E Dorian (E F# G A B C# D), 96 BPM, 4/4, 76 bars = 3:10.0.
Tuning: nylon standard (E A D G B E - every open string is in E Dorian); 5-string bass B E A D G as the 808.
Story: the old bakery wall on Marigold Street is to be knocked down on Friday; Luz paints the whole block on it in seven nights,
the neighbours bring paint and coffee, the demolition foreman paints his own father's corn cart, the kids leave handprints,
and when the wall falls everybody carries one painted brick home - the mural ends up on a hundred windowsills.
Engine: mix06 via day09kit (beat = 420 units; 16th 105, 8th 210, 8th triplet 140, 16th triplet 70, quarter triplet 280, half triplet 560)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, Q, E, S, T, H3, ET, BS, line

TEMPO = 96
SCALE = [4, 6, 7, 9, 11, 1, 2]                 # E F# G A B C# D
GTR = [64, 59, 55, 50, 45, 40]                 # nylon, standard
BASS = [43, 38, 33, 28, 23]                    # 5-string bass G2 D2 A1 E1 B0
HI = [76, 71, 67, 62, 57, 52]                  # marimba staff
STD = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '03_Paint_It_Before_It_Falls_dembow-rap_E-dorian_std-nylon_5str-bass.gp5')
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro (the notice on the wall)', 8)              # 1
sec('Verse 1 (rap: seven nights)', 16)                # 9
sec('Hook 1 (sung)', 8)                               # 25
sec('Verse 2 (rap: the foreman)', 12)                 # 33
sec('Hook 2', 8)                                      # 45
sec('Bridge (slow triplets: Friday morning)', 8)      # 53
sec('Trade (808 leads, nylon answers)', 4)            # 61
sec('Hook 3 (a brick on every windowsill)', 8)        # 65
sec('Outro (motif)', 4)                               # 73
NB = len(gpcore.BARS); assert NB == 76
INTRO, V1, HK1, V2, HK2, BR, TR, HK3, OUTRO = SEC.values()

# ---------------- harmony: bar -> [(slot, chord)] ----------------
H = {}
LOOP = ['Em', 'A', 'Em', 'D']
def setH(b0, lst):
    for i, c in enumerate(lst): H[b0 + i] = [(0, c)] if isinstance(c, str) else c
HOOKH = [[(0, 'G'), (14, 'A')], 'A', [(0, 'Em'), (14, 'D')], 'D'] * 2      # pushes on the & of 4 (RRG L12)
setH(INTRO, LOOP * 2); setH(V1, LOOP * 4); setH(V2, LOOP * 3)
for b0 in (HK1, HK2, HK3): setH(b0, HOOKH)
setH(BR, ['Bm', 'Bm', 'A', 'A', 'G', 'G', 'A', 'A'])
setH(TR, LOOP)
setH(OUTRO, ['Em', 'A', 'Em', 'Em'])
assert len(H) == NB
def ch(bar, slot=0):
    c = H[bar][0][1]
    for s_, cc in H[bar]:
        if s_ <= slot: c = cc
    return c

PCS = {'Em': [4, 7, 11], 'A': [9, 1, 4], 'D': [2, 6, 9], 'G': [7, 11, 2], 'Bm': [11, 2, 6]}
ROOT = {'Em': 'E1', 'A': 'A1', 'D': 'D1', 'G': 'G1', 'Bm': 'B0'}
FIFTH = {'Em': 'B0', 'A': 'E1', 'D': 'A1', 'G': 'D1', 'Bm': 'F#1'}

ny = TrackBuilder(GTR, 'Nylon Guitar')
mb = TrackBuilder(HI, 'Marimba')
ba = TrackBuilder(BASS, '808 Bass (5-str)')
vo = TrackBuilder(STD, 'Voice (rap + hook)')
dr = TrackBuilder([0] * 6, 'Drums')
nh = Hand(ny, 0, 9, 5); mh = Hand(mb, 0, 15, 5); bh = Hand(ba, 0, 7, 3); VH = Hand(vo, 0, 14, 4)
V = Voice(vo, VH)

# ---------------- nylon ----------------
SH = {'Em': [0, 0, 0, 2, 2, 0], 'A': [0, 2, 2, 2, 0, 'x'], 'D': [2, 3, 2, 0, 'x', 'x'],
      'G': [3, 0, 0, 0, 2, 3], 'Bm': [2, 3, 4, 4, 2, 'x']}
TOP4 = {k: v[:4] + ['x', 'x'] for k, v in SH.items()}
def chord(c, top=False): return ny.shape(TOP4[c] if top else SH[c])
def dead(c): return [(s_, f, 'dead') for s_, f, _ in ny.shape(TOP4[c])]

def stab(bar, slot, ln, c=None, vel=127, label=False):
    c = c or ch(bar, slot)
    e = ny.put(BS(bar) + slot * S, ln * S, chord(c, vel < 111), vel, accent=vel >= 127)
    if label: e['text'] = c
def golpe(bar, slot, c=None, vel=79):            # percussive tap / muted strum (RRG L13 percussive rest)
    ny.put(BS(bar) + slot * S, S, dead(c or ch(bar, slot)), vel)
def rasg(bar, slot, ln, c=None, vel=127, label=False):
    """flamenco-flavoured rasgueado: three 16th-triplet finger flicks (top strings, rising loudness) in the 8th before the accent"""
    c = c or ch(bar, slot)
    p0 = BS(bar) + slot * S - E
    for i, v in enumerate((63, 79, 95)):
        ny.put(p0 + i * 70, 70, chord(c, True), v)
    e = ny.put(BS(bar) + slot * S, ln * S, chord(c), vel, accent=True)
    if label: e['text'] = c

# the motif ("brushstroke"): E4 G4 B4 A4 . G4 in 3+3+2+4 . 2 sixteenths - the tresillo with a held answer
MOTIF = {'Em':  [(0, 3, 'E4'), (3, 3, 'G4'), (6, 2, 'B4'), (8, 4, 'A4'), (14, 2, 'G4')],
         'Em6': [(0, 3, 'E4'), (3, 3, 'G4'), (6, 2, 'B4'), (8, 4, 'C#5'), (14, 2, 'A4')],     # Dorian 6th (C#) on beat 3
         'A':   [(0, 3, 'E4'), (3, 3, 'A4'), (6, 2, 'C#5'), (8, 4, 'B4'), (14, 2, 'A4')]}
def motif(bar, kind='Em', vel=95, thumb=True):
    for i, (sl, ln, m) in enumerate(MOTIF[kind]):
        notes = [nh(m)]
        if thumb and sl in (0, 8):
            low = {'Em': 40, 'Em6': 40, 'A': 45}[kind]
            notes.append((6 if low == 40 else 5, 0, 'normal'))
        ny.put(BS(bar) + sl * S, ln * S, notes, vel + (16 if sl == 0 else 0))

# stab bars: the hit / golpe / rest slots and accent grouping move from bar to bar (never the same cell twice in a row)
def stabs(bar, var):
    c = ch(bar)
    if var == 1:        # 3+3+2 | rest | x late: X . . m . . R X . . . x . . . .
        stab(bar, 0, 3, label=True); golpe(bar, 3); rasg(bar, 6, 2); stab(bar, 11, 3, vel=95)
    elif var == 2:      # leaves beat 1 to the 808: . . . X . . R X . . x . x . . .   (plain quarters 3 and 4 for contrast)
        stab(bar, 3, 3, label=True); rasg(bar, 6, 2); stab(bar, 8, 4, vel=95); stab(bar, 12, 2, vel=95)
    elif var == 3:      # 2+3+3: X . m . . X . . X . . . . . R X
        stab(bar, 0, 2, label=True); golpe(bar, 2); stab(bar, 5, 3, vel=95); stab(bar, 8, 3); rasg(bar, 14, 2)
    elif var == 4:      # plain quarters with an accent on beat 3: x . . . x . . . X . . . m . . .
        stab(bar, 0, 4, vel=95, label=True); stab(bar, 4, 4, vel=95); stab(bar, 8, 4); golpe(bar, 12)
    elif var == 5:      # dembow answer: . . . x . . R X . . . x . . R X
        stab(bar, 3, 3, vel=95, label=True); rasg(bar, 6, 3); stab(bar, 11, 1, vel=95); rasg(bar, 14, 2)

# ---------------- marimba: one-beat sixteenth-permutation cells (Sixteenth Note Permutations sheet) ----------------
CELL = {'4': [0, 1, 2, 3], 'gal': [0, 2, 3], 'rgal': [0, 1, 2], 'e8': [0, 2], 'dot': [0, 3], 'snap': [0, 1],
        'ea': [1, 3], 'e&a': [1, 2, 3], '&a': [2, 3], '1ea': [0, 1, 3], 'a': [3], '1': [0], '-': []}
MBAR = [['dot', 'e&a', '-', 'gal'], ['1', '&a', 'snap', '-'], ['-', 'ea', 'dot', '&a'], ['rgal', '-', 'a', '1ea'],
        ['dot', '-', 'gal', 'a'], ['1', 'ea', '-', 'rgal'], ['&a', 'dot', '1', '-'], ['snap', '-', 'e&a', 'e8']]
MTONES = {'Em': ['B4', 'E5', 'G5'], 'A': ['A4', 'C#5', 'E5'], 'D': ['A4', 'D5', 'F#5'], 'G': ['B4', 'D5', 'G5'], 'Bm': ['B4', 'D5', 'F#5']}
def marimba(bar, k, vel=79, quiet_end=False):
    c = ch(bar); tones = MTONES[c]; n = 0
    slots = []
    for bi, cell in enumerate(MBAR[k % len(MBAR)]):
        for x in CELL[cell]: slots.append(bi * 4 + x)
    if quiet_end or len(H[bar]) > 1: slots = [s_ for s_ in slots if s_ < 12]   # rest under the rasgueado push
    for j, s_ in enumerate(slots):
        nxt = slots[j + 1] if j + 1 < len(slots) else 16
        grp_start = s_ in (0, 3, 6, 8, 11, 14)          # accent the starts of the 3+3+2 groups
        m = tones[(j + k) % 3] if not grp_start else tones[2 if s_ in (0, 8) else 1]
        mb.put(BS(bar) + s_ * S, min(nxt - s_, 2, (12 - s_) if len(H[bar]) > 1 or quiet_end else 2) * S, [mh(m)], vel + (16 if grp_start else 0))

# ---------------- 808 (5-string bass): root on 1 with the kick, fills in the nylon's gaps ----------------
def approach(bar_from, slot, target):
    """whole step (from the key) into the next root; avoid a half step against the chord sounding now"""
    cur = PCS[ch(bar_from, slot)]
    for cand in (target + 2, target - 2):
        if cand % 12 in SCALE and all(min((cand - p) % 12, (p - cand) % 12) != 1 for p in cur) and 23 <= cand <= 38:
            return cand
    return None
def next_root(bar):
    if bar + 1 > NB: return N(ROOT['Em'])
    return N(ROOT[ch(bar + 1)])
B808 = {   # (slot, len, role)  R root, 5 fifth, O root octave up, A approach into next bar's root
 'm':  [(0, 3, 'R'), (12, 1, '5'), (13, 2, 'O'), (15, 1, 'A')],            # under the motif bar: nylon rests 12-13
 's1': [(0, 2, 'R'), (8, 2, '5'), (10, 1, 'R'), (14, 1, 'O'), (15, 1, 'A')],
 's2': [(0, 3, 'R'), (14, 1, 'O'), (15, 1, 'A')],                         # nylon leaves beat 1 to the 808
 's3': [(0, 2, 'R'), (11, 1, 'O'), (12, 1, '5')],                         # push into the rasgueado on the & of 4
 's4': [(0, 4, 'R'), (13, 2, 'O'), (15, 1, 'A')],
 's5': [(0, 3, 'R'), (9, 2, '5'), (11, 1, 'O')],
 'm2': [(0, 3, 'R'), (10, 2, '5'), (12, 2, 'O'), (14, 2, 'R')],
 'hk': [(0, 3, 'R'), (8, 2, '5'), (12, 2, 'R')],                           # hook push bar: root under the G, A at 14 (push)
 'hk2': [(0, 0, '-'), (8, 2, 'R'), (11, 2, 'O'), (14, 1, '5'), (15, 1, 'A')],   # held push note carries beat 1
 'hold': [(0, 16, 'R')], 'half': [(0, 8, 'R'), (8, 8, '5')],
}
def b808(bar, kind, vel=111):
    c = ch(bar)
    for sl, ln, r in B808[kind]:
        if r == '-': continue
        if r == 'A':
            m = approach(bar, sl, next_root(bar))
            if m is None: m = N(FIFTH[c])
        else:
            m = {'R': N(ROOT[c]), '5': N(FIFTH[c]), 'O': N(ROOT[c]) + 12}[r]
            if r == 'O' and m > 38: m -= 12
        ba.put(BS(bar) + sl * S, ln * S, [bh(m)], vel if r in 'RO' else vel - 16)
def push808(bar, vel=111):                      # hook: the next chord's root arrives on slot 14 and is held over the barline
    c = ch(bar, 14)
    e = ba.put(BS(bar) + 14 * S, 2 * S + 4 * S, [bh(N(ROOT[c]))], vel)

# ---------------- drums: dembow ----------------
K_, SN, SS, CLAP, HAT, OHAT, CRASH, RIDE, SHK, TH, TL, CGH, CGL, GUI = 36, 38, 37, 39, 42, 46, 49, 51, 70, 65, 66, 63, 64, 73
DR = Drums(Q)
def dembow(bar, var=(), kick=(0, 4, 8, 12), crash=False, hats='8'):
    b0 = BS(bar); v = set(var)
    for s_ in kick: DR.hit(b0 + s_ * S, K_, 111)
    if 'half' in v:              # verse-1 opening: rim on the 'a's, snare only on the & of 2 and 4
        DR.hit(b0 + 3 * S, SS, 79); DR.hit(b0 + 11 * S, SS, 79); DR.hit(b0 + 6 * S, SN, 95); DR.hit(b0 + 14 * S, SN, 95)
    elif 'fill' in v:            # Drummate step 3: sixteenth snares on beats 3-4, crescendo (RRG L15)
        DR.hit(b0 + 3 * S, SN, 95); DR.hit(b0 + 6 * S, SN, 111)
        for i in range(8): DR.hit(b0 + (8 + i) * S, SN, 63 + 8 * i)
    elif 'tim' in v:             # timbale fill on beat 4
        DR.hit(b0 + 3 * S, SN, 111); DR.hit(b0 + 6 * S, SN, 111); DR.hit(b0 + 11 * S, SN, 111)
        for i, d in enumerate((TH, TH, TL, TL)): DR.hit(b0 + (12 + i) * S, d, 95 + 8 * (i % 2))
    else:
        for s_ in (3, 6, 11, 14): DR.hit(b0 + s_ * S, SN, 111)
    if 'ghost' in v: DR.hit(b0 + 15 * S, SN, 63); DR.hit(b0 + 9 * S, SN, 63)
    if 'clap' in v: DR.hit(b0 + 6 * S, CLAP, 111); DR.hit(b0 + 14 * S, CLAP, 111)
    if 'conga' in v:
        for s_, d in ((2, CGH), (5, CGL), (10, CGH), (13, CGL)): DR.hit(b0 + s_ * S, d, 79)
    if crash: DR.hit(b0, CRASH, 111)
    if hats == '8':
        for s_ in range(0, 16, 2):
            if 'tim' in v and s_ >= 12: continue
            DR.hit(b0 + s_ * S, OHAT if ('open' in v and s_ == 14) else HAT, 79 if s_ % 4 == 0 else 63)
    elif hats == '16':
        for s_ in range(16):
            if ('tim' in v or 'fill' in v) and s_ >= 12: continue
            DR.hit(b0 + s_ * S, HAT, 79 if s_ % 4 == 0 else (63 if s_ % 2 == 0 else 47))
    elif hats == 'shk':
        for s_ in range(16): DR.hit(b0 + s_ * S, SHK, 63 if s_ % 2 else 79)
    elif hats == 'gui':
        for s_ in (0, 2, 3, 4, 6, 8, 10, 11, 12, 14): DR.hit(b0 + s_ * S, GUI, 63)
    elif hats == 'ride':
        for s_ in (0, 4, 8, 10, 12): DR.hit(b0 + s_ * S, RIDE, 79)
VERSE_DR = [(), ('ghost',), ('open',), ('conga',), (), ('ghost', 'open'), ('conga', 'ghost'), ('fill',)]

# ---------------- rap flow cells (positions in units inside the bar) ----------------
def s16(*sl): return [x * S for x in sl]
def t8(*ix): return [x * ET for x in ix]
CELLS = {
 # straight 16ths ('s')
 ('s', 7): s16(0, 2, 3, 6, 8, 10, 12), ('s', 8): s16(0, 2, 3, 4, 6, 8, 10, 12), ('s', 9): s16(0, 1, 2, 4, 6, 8, 9, 10, 12),
 ('s', 10): s16(0, 1, 2, 4, 5, 6, 8, 10, 11, 12), ('s', 11): s16(0, 1, 2, 3, 4, 6, 8, 9, 10, 12, 14),
 # dembow pocket ('d'): syllables lean on the tresillo spots 0, 3, 6 / 8, 11, 14
 ('d', 8): s16(0, 2, 3, 6, 8, 11, 12, 14), ('d', 9): s16(0, 2, 3, 5, 6, 8, 11, 12, 14),
 ('d', 10): s16(0, 1, 3, 4, 6, 8, 9, 11, 12, 14), ('d', 11): s16(0, 1, 3, 4, 6, 7, 8, 9, 11, 12, 14),
 # triplet ('t'): 8th-note triplets against the straight dembow
 ('t', 8): t8(0, 1, 2, 3, 4, 5) + s16(8, 12), ('t', 9): t8(0, 1, 2, 3, 4, 5, 6, 7, 8),
 ('t', 10): t8(0, 1, 2, 3, 4, 5, 6, 7, 8) + s16(12), ('t', 11): t8(0, 1, 2, 3, 4, 5, 6, 7, 8) + s16(12, 14),
 # late ('l'): enters after the downbeat, then catches up in triplets
 ('l', 8): s16(2, 4) + t8(6, 7, 8, 9, 10, 11), ('l', 9): s16(2, 4, 6) + t8(6, 7, 8, 9, 10, 11),
 ('l', 10): s16(1, 2, 4, 6) + t8(6, 7, 8, 9, 10, 11), ('l', 11): s16(2, 3, 4, 6, 7) + t8(6, 7, 8, 9, 10, 11),
}
def syl(text): return [x for x in text.replace('-', ' ').split(' ') if x]
FLOW_USED = []
def rap_bar(bar, text, style, lift=False):
    n = len(syl(text))
    for st_ in (style, 'd', 's', 't', 'l'):
        if (st_, n) in CELLS: pos = CELLS[(st_, n)]; break
    else: raise ValueError(f'{n} syllables: {text}')
    FLOW_USED.append((bar, st_, n))
    c = ch(bar)
    low, mid, high = {'Em': ('E3', 'G3', 'B3'), 'A': ('E3', 'A3', 'C#4'), 'D': ('D3', 'F#3', 'A3')}[c]
    spec = []
    for j, p in enumerate(pos):
        nxt = pos[j + 1] if j + 1 < len(pos) else min(4 * Q, p + Q)
        strong = (p % Q == 0) or (p % (3 * S) == 0 and p < 8 * S)
        if j == len(pos) - 1: m = high if lift else low
        elif strong: m = mid if (j // 2) % 2 == 0 else high
        else: m = mid if j % 3 == 2 else low
        spec.append((BS(bar) + p, nxt - p, m))
    V.sing(spec, text)
def rap_verse(b0, lines, styles):
    for i, txt in enumerate(lines): rap_bar(b0 + i, txt, styles[i % len(styles)], lift=(i % 4 == 3))

# ================= Intro 1-8 =================
for k in range(8):
    bar = INTRO + k
    if k % 2 == 0: motif(bar, 'Em' if k % 4 == 0 else 'Em6', 79 if k < 4 else 95)
    else: stabs(bar, [1, 4, 2, 3][k // 2])
    if k >= 4:
        b808(bar, 'm2' if k % 2 == 0 else {1: 's1', 4: 's4', 2: 's2', 3: 's3'}[[1, 4, 2, 3][k // 2]])
        dembow(bar, [('half',), (), ('open',), ('fill',)][k - 4], crash=(k == 4))
    elif k >= 2:
        for s_ in (3, 6, 11, 14): DR.hit(BS(bar) + s_ * S, SS, 63)       # rim clicks the tresillo before the band enters
    if k >= 6: marimba(bar, k, 63)

# ================= Verses: motif on Em bars, stab answers on A / D bars, 808 fills the gaps =================
def verse_band(b0, n, sparse_first=False, marimba_from=0, hats='8', stab_cycle=(1, 2, 5, 3, 1, 4, 2, 5)):
    for k in range(n):
        bar = b0 + k
        c = ch(bar)
        if c == 'Em': motif(bar, 'Em' if k % 4 == 0 else 'Em6', 63 if (sparse_first and k < 4) else 79, thumb=not (sparse_first and k < 4))
        else: stabs(bar, stab_cycle[(k // 2) % len(stab_cycle)])
        if c == 'Em': b808(bar, 'm' if k % 8 < 4 else 'm2')
        else: b808(bar, {1: 's1', 2: 's2', 3: 's3', 4: 's4', 5: 's5'}[stab_cycle[(k // 2) % len(stab_cycle)]])
        var = ('half',) if (sparse_first and k < 4) else VERSE_DR[k % 8]
        if k == n - 1: var = ('fill',)
        dembow(bar, var, crash=(k == 0), hats=hats if not (sparse_first and k < 4) else '8')
        if k >= marimba_from: marimba(bar, k)

rap_verse(V1, [
 'No-tice on the wall says Fri-day', 'old ba-ke-ry bricks gon-na hit the ground', 'Luz got a lad-der and a bor-rowed light',
 'se-ven nights to paint it, so she paints all night', 'first the bar-ber with the gold tooth grin', 'then the dom-i-no kings and the bets they win',
 'Rey-es in the win-dow, ra-di-o low', 'kids on the hy-drant when the sum-mer\'s slow', 'neigh-bours bring her cof-fee, bring her old cans',
 'ev-ery col-our left in the ga-rage', 'blue from a boat, yel-low from a cab', 'red from the door of the shop that closed',
 'she don\'t sign it, says it is-n\'t hers', 'says a wall be-longs to the ones it heard', 'ev-ery ar-gu-ment, ev-ery first kiss',
 'so she paints them all be-fore the wreck-ing ball'], ['d', 's', 'l', 't'])
verse_band(V1, 16, sparse_first=True, marimba_from=8)
rap_verse(V2, [
 'Thurs-day night and the crew rolls in', 'fore-man with a clip-board and a tired grin', 'says la-dy, you know this comes down at nine',
 'she says I know, so I\'m run-ning out of time', 'he looks at the wall and he sees his own street', 'his old man\'s cart with the corn and the heat',
 'he puts down the clip-board, picks up a brush', 'paints his fa-ther\'s hands, no hur-ry, no rush', 'the whole block\'s out now, hold-ing the lamps',
 'kids dip their palms, leave a print like a stamp', 'sun-rise hits, ev-ery col-our\'s still wet', 'and the ball swings slow like it\'s tak-ing a breath'],
 ['s', 'd', 't', 'l'])
verse_band(V2, 12, marimba_from=0, hats='gui', stab_cycle=(5, 3, 2, 1, 4, 5))

# ================= Hooks (sung): line 1 is the motif =================
HK_NOTES = {
 'paint': [(0, 3, 'E4'), (3, 3, 'G4'), (6, 2, 'B4'), (8, 4, 'A4'), (14, 2, 'G4'), (16, 12, 'A4')],
 'face':  [(0, 3, 'B4'), (3, 3, 'A4'), (6, 2, 'G4'), (8, 2, 'E4'), (10, 2, 'G4'), (12, 2, 'A4'), (14, 14, 'F#4')],
 'brick': [(0, 3, 'E4'), (3, 3, 'E4'), (6, 2, 'G4'), (8, 2, 'A4'), (10, 2, 'B4'), (12, 2, 'A4'), (14, 14, 'E4')],
 'sill':  [(0, 3, 'E4'), (3, 3, 'G4'), (6, 2, 'B4'), (8, 2, 'A4'), (10, 2, 'G4'), (12, 2, 'A4'), (14, 2, 'B4'), (16, 12, 'A4')],
}
def hook(b0, texts, kinds, n_pass):
    for i, (txt, kd) in enumerate(zip(texts, kinds)):
        V.sing([(BS(b0 + 2 * i) + sl * S, ln * S, m) for sl, ln, m in HK_NOTES[kd]], txt)
    for k in range(8):
        bar = b0 + k
        if k % 2 == 0:      # push bar: tresillo on the first chord, golpe, rasgueado into the pushed chord on the & of 4
            c = ch(bar)
            stab(bar, 0, 3, label=True); stab(bar, 3, 3, vel=95); stab(bar, 6, 2, vel=95); golpe(bar, 8)
            if n_pass >= 2: golpe(bar, 10, vel=63)
            rasg(bar, 14, 2 + 6, label=True)        # held over the barline: the next bar does not restrike beat 1
            b808(bar, 'hk'); push808(bar)
        else:
            stab(bar, 6, 2, vel=95); stab(bar, 8, 3); stab(bar, 11, 3, vel=95)
            b808(bar, 'hk2')
        dembow(bar, [('clap',), ('clap', 'ghost'), ('clap', 'conga'), ('clap', 'open'), ('clap',), ('clap', 'conga', 'ghost'),
                     ('clap', 'open'), ('tim',)][k] if n_pass < 3 or k != 7 else ('fill',),
               crash=(k == 0), hats='16' if n_pass >= 2 else '8')
        if n_pass == 3 or k % 4 >= 0:
            marimba(bar, k + 3 * n_pass, 79 if n_pass > 1 else 63)
HOOK_TXT = ['Paint it be-fore it falls', 'ev-ery face we used to know', 'Paint it be-fore it falls', 'brick by brick, the col-ours stay']
hook(HK1, HOOK_TXT, ['paint', 'face', 'paint', 'brick'], 1)
hook(HK2, HOOK_TXT, ['paint', 'face', 'paint', 'brick'], 2)
hook(HK3, HOOK_TXT[:3] + ['a brick on ev-ery win-dow-sill'], ['paint', 'face', 'paint', 'sill'], 3)

# ================= Bridge 53-60: slow triplets over the dembow =================
BR_L = [
 (0, 'Fri-day mor-ning, ev-ery-bo-dy came', ['F#4', 'F#4', 'D4', 'B3', 'D4', 'F#4', 'E4', 'D4', 'B3']),
 (2, 'stand-ing on the cor-ner in the rain', ['E4', 'E4', 'C#4', 'A3', 'C#4', 'E4', 'F#4', 'E4', 'C#4']),
 (4, 'first swing, the bar-ber\'s smile comes down', ['D4', 'D4', 'B3', 'G3', 'B3', 'D4', 'E4', 'D4']),
 (6, 'then the sky, then the kids, then the dust', ['E4', 'C#4', 'A3', 'E4', 'C#4', 'A3', 'B3', 'C#4', 'E4']),
]
for off, txt, pitches in BR_L:
    n = len(pitches); assert n == len(syl(txt))
    pos = [i * T for i in range(6)] + [4 * Q + i * T for i in range(n - 6)]        # quarter-note triplets (3 in the space of 2)
    spec = [(BS(BR + off) + p, T if j < n - 1 else 7 * Q - p, pitches[j]) for j, p in enumerate(pos)]
    V.sing(spec, txt)
for k in range(8):
    bar = BR + k; b0 = BS(bar); c = ch(bar)
    # nylon: half-note triplets (3 in the space of 4) - every 4th 8th-triplet, Slow Triplets sheet
    for i in range(3):
        e = ny.put(b0 + i * H3, H3, chord(c, i > 0), 95 if i == 0 else 79)
        if i == 0 and k % 2 == 0: e['text'] = c
    if k < 4:
        ba.put(b0, 4 * Q, [bh(N(ROOT[c]))], 95)                                    # drone-like held root
        for i in range(3): DR.hit(b0 + i * H3, K_, 95)                            # kick on the half-note triplets
        for s_ in (3, 6, 14): DR.hit(b0 + s_ * S, SS, 79)                         # the dembow keeps ticking on the rim (the 'a' of 3 gives way to the triplet kick)
        for s_ in range(0, 16, 2): DR.hit(b0 + s_ * S, SHK, 63)
    else:
        b808(bar, 'half' if k < 7 else 's2', 103)
        if k == 7: dembow(bar, ('fill',))
        else: dembow(bar, ('ghost',) if k % 2 else (), hats='shk' if k < 6 else 'ride')
        tl = {'Bm': ['F#5', 'D5', 'B4'], 'A': ['E5', 'C#5', 'A4'], 'G': ['D5', 'B4', 'G4']}[c]
        if k % 2: tl = tl[::-1]
        for i in range(3): mb.put(b0 + i * H3, H3, [mh(tl[i])], 79)                # marimba on the half-note triplets too

# ================= Trade 61-64: 808 leads the motif, the nylon answers in its rests (then swap) =================
BASS_MOTIF = [(0, 3, 'E1'), (3, 3, 'G1'), (6, 2, 'A1'), (8, 4, 'B1'), (14, 2, 'G1')]
for k in range(4):
    bar = TR + k; c = ch(bar); b0 = BS(bar)
    if k % 2 == 0:
        for sl, ln, m in BASS_MOTIF: ba.put(b0 + sl * S, ln * S, [bh(N(m))], 111)   # bass leads (low motif)
        golpe(bar, 12, 'Em'); stab(bar, 13, 1, 'Em', vel=95)                         # nylon answers in the bass's rest
        dembow(bar, (), kick=(0, 8), hats='ride')
    else:
        motif(bar, 'A' if c == 'A' else 'Em', 111, thumb=False) if c == 'A' else stabs(bar, 1)
        if c == 'A': b808(bar, 'm')                                                   # 808 answers in the motif's gap (12-13)
        else: b808(bar, 's1')
        dembow(bar, ('fill',) if k == 3 else ('conga',), kick=(0, 4, 8, 12), hats='ride')

# ================= Outro 73-76: motif returns, voice sings it once =================
for k in range(4):
    bar = OUTRO + k; c = ch(bar)
    if k == 0: motif(bar, 'Em', 95)
    elif k == 1: motif(bar, 'A', 79)
    elif k == 2: motif(bar, 'Em', 63)
    else:
        e = ny.put(BS(bar), 16 * S, chord('Em'), 95); e['text'] = 'Em'
    if k < 3:
        b808(bar, ['m', 'm2', 'm'][k], 95); dembow(bar, [('half',), ('ghost',), ('half',)][k], hats='shk')
        marimba(bar, k + 1, 63)
    else:
        ba.put(BS(bar), 16 * S, [bh(N('E1'))], 95); DR.hit(BS(bar), [K_, CRASH], 111)
V.sing([(BS(OUTRO + 2) + sl * S, ln * S, m) for sl, ln, m in
        [(0, 3, 'E4'), (3, 3, 'G4'), (6, 2, 'B4'), (8, 4, 'A4'), (14, 2, 'G4'), (16, 12, 'E4')]], 'paint it be-fore it falls')

DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Paint It Before It Falls', TEMPO,
      [(ny, 24, 0, False, 0), (mb, 12, 1, False, 0), (ba, 38, 2, False, 0), (vo, 53, 3, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(4, V.text()),
      extra_cfg=dict(bass_track=3, rhythm_tracks=[1], drum_track=5, vocal=True, doubling_pairs=[]))
from collections import Counter
print(SEC, 'syllables', V.count, 'flows', Counter(f[1] for f in FLOW_USED))
