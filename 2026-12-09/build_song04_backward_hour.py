"""Song 04 (2026-12-09): 'The Backward Hour' - cinematic storytelling waltz that turns into a march:
3/4 waltz verses, choruses that alternate 3/4 and 6/8 (hemiola: the same six eighths grouped 3 x 2 and then 2 x 3),
a bridge with half-note hemiolas across 3/4 bars, a 6/8 march where the midnight bell strikes twelve, and a music-box outro.
D harmonic minor (D E F G A Bb C#), quarter = 108 (every 3/4 and 6/8 bar lasts three quarters), 108 bars = 3:00.0.
Tuning: DROP D (D A D G B E) nylon guitar (the open B string is never played: B is not in the key);
4-string drop D bass (D A D G); celesta, piano, strings on standard-layout staves.
Story: old Matej the clockmaker builds a tower clock that runs one hour backwards on New Year's Eve, so the town gets one
more hour with the people it lost; at midnight the gears catch, the bell strikes twelve and time moves on.
Engine: sixteenth-slot engine (gpcore.render) with metre groups: 3/4 = 4+4+4, 6/8 = 6+6."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write

TEMPO = 108
SCALE = [2, 4, 5, 7, 9, 10, 1]
DROPD = [64, 59, 55, 50, 45, 38]
STD = [64, 59, 55, 50, 45, 40]
HI = [76, 71, 67, 62, 57, 52]
BASS = [43, 38, 33, 26]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '04_The_Backward_Hour_cinematic-waltz-march_D-harmonic-minor_3-4-6-8_dropD.gp5')
reset()
SEC = {}
def sec(name, meters):
    SEC[name] = bars(name, meters)[0] // 12 + 1
W, C = '3/4', '6/8'
sec('Intro (music box, 3/4)', [W] * 8)                          # 1
sec('Verse 1 (the tower room, waltz)', [W] * 12)                 # 9
sec('Chorus 1 (hemiola: 3/4 | 6/8)', [W, C] * 6)                 # 21
sec('Verse 2 (New Year\'s Eve, the hands go back)', [W] * 12)    # 33
sec('Chorus 2 (3/4 | 6/8)', [W, C] * 6)                          # 45
sec('Bridge (the backward hour, half-note hemiolas)', [W] * 12)  # 57
sec('March (6/8: midnight, twelve strikes, the gears catch)', [C] * 16)   # 69
sec('Final chorus (3/4 | 6/8) + tag', [W, C] * 8)                # 85
sec('Outro (music box, time moves on)', [W] * 8)                 # 101
NB = len(gpcore.BARS); assert NB == 108
INTRO, V1, C1, V2, C2, BR, MARCH, CF, OUTRO = SEC.values()
def bs(bar): return gpcore.BARS[bar - 1]['start']
def meter(bar): return gpcore.BARS[bar - 1]['meter']

# ---------------- harmony (slot offsets inside each 12-slot bar) ----------------
H = {}
def setH(b0, lst):
    for i, c in enumerate(lst): H[b0 + i] = c if isinstance(c, list) else [(0, c)]
AD = [(0, 'A'), (6, 'Dm')]
setH(INTRO, ['Dm', AD, 'Gm', 'A', 'Dm', AD, [(0, 'Bb'), (6, 'A')], 'Dm'])
VERSE_H = ['Dm', 'Dm', 'Gm', 'Gm', 'Bb', 'A', 'Dm', 'Dm', 'Gm', 'Edim', 'A', 'A7']
setH(V1, VERSE_H); setH(V2, VERSE_H)
CHOR_H = ['Dm', AD, 'Gm', [(0, 'Bb'), (6, 'A')], 'Bb', [(0, 'Gm'), (6, 'A')], 'Dm', [(0, 'Bb'), (6, 'A')], 'Dm', AD, 'Gm', AD]
setH(C1, CHOR_H); setH(C2, CHOR_H)
setH(BR, ['Bb', 'Bb', 'Gm', 'Gm', 'Edim', 'Edim', 'A', 'A', 'Bb', 'Gm', 'A', 'A7'])
setH(MARCH, ['Dm', 'Dm', 'Gm', 'A', 'Dm', 'Bb', 'Dm', 'A', 'Dm', [(0, 'Dm'), (6, 'Gm')], 'Gm', 'A', 'Dm', [(0, 'Bb'), (6, 'Gm')], 'Dm', 'A7'])
setH(CF, CHOR_H + ['Gm', [(0, 'A'), (6, 'A')], 'Dm', 'Dm'])
setH(OUTRO, ['Dm', AD, 'Gm', 'A', 'Bb', 'A', 'Dm', 'Dm'])
assert len(H) == NB
def chord_at(bar, slot):
    cur = H[bar][0][1]
    for s_, c in H[bar]:
        if s_ <= slot: cur = c
    return cur

ny = TrackBuilder(DROPD, 'Nylon Guitar (drop D)')
pn = TrackBuilder(STD, 'Piano')
ce = TrackBuilder(HI, 'Celesta')
st = TrackBuilder(HI, 'Strings')
ba = TrackBuilder(BASS, 'Bass (drop D)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
ceh = Hand(ce, 0, 15, 5); sth = Hand(st, 0, 15, 5); bh = Hand(ba, 0, 10, 3)
V = Voice(vo, Hand(vo, 0, 14, 5))

# nylon shapes, drop D (high string first); open B string never used
NY = {'Dm': [1, 3, 2, 0, 'x', 0], 'Gm': [3, 3, 3, 0, 'x', 5], 'Bb': [1, 3, 3, 3, 1, 'x'], 'A': [0, 2, 2, 2, 0, 'x'],
      'A7': [0, 2, 0, 2, 0, 'x'], 'Edim': [3, 'x', 3, 2, 'x', 'x']}
ROOT = {'Dm': 'D1', 'Gm': 'G1', 'Bb': 'Bb1', 'A': 'A1', 'A7': 'A1', 'Edim': 'E1'}
FIFTH = {'Dm': 'A1', 'Gm': 'D2', 'Bb': 'F1', 'A': 'E1', 'A7': 'E1', 'Edim': 'Bb1'}
PIANO = {'Dm': ['D4', 'F4', 'A4'], 'Gm': ['D4', 'G4', 'Bb4'], 'Bb': ['D4', 'F4', 'Bb4'], 'A': ['C#4', 'E4', 'A4'],
         'A7': ['C#4', 'G4', 'A4'], 'Edim': ['E4', 'G4', 'Bb4']}

def arp(bar, vel=79, style=None):
    """fingerpicked arpeggios: 3/4 = p i m a m i in eighths (three pairs: triple metre);
    6/8 = p i m | p i m (two groups of three: compound duple)"""
    style = style or meter(bar)
    if style == W: order, grp = [0, 1, 2, 3, 2, 1], 2
    else: order, grp = [0, 1, 2, 1, 2, 3], 3
    for i, k in enumerate(order):
        slot = i * 2
        chd = chord_at(bar, slot)
        notes = sorted(ny.shape(NY[chd]), key=lambda n: -n[0])          # low string first
        notes_k = notes[min(k, len(notes) - 1)]
        ln = 2 if not (k == 0) else 2
        e = ny.put(bs(bar) + slot, ln, [notes_k], vel + (16 if i % grp == 0 else 0), ring=True)
        if i == 0: e['text'] = chd

def piano_bar(bar, vel=79, pattern=None):
    """3/4: chords on the three quarter beats; 6/8: chords on the two dotted-quarter beats (the hemiola made audible)"""
    m = meter(bar)
    hits = pattern or ([(0, 4), (4, 4), (8, 4)] if m == W else [(0, 6), (6, 6)])
    for p, ln in hits:
        chd = chord_at(bar, p)
        notes, used = [], set()
        for x in sorted(PIANO[chd], key=N, reverse=True):
            for s_, t in enumerate(pn.tuning):
                f = N(x) - t
                if s_ + 1 not in used and 0 <= f <= 15:
                    notes.append((s_ + 1, f, 'normal')); used.add(s_ + 1); break
        pn.put(bs(bar) + p, ln, notes, vel + (16 if p == 0 else 0))

def bass_bar(bar, kind, vel=95):
    m = meter(bar)
    if kind == 'waltz': toks = [(0, 4, 'R')]
    elif kind == 'waltz2': toks = [(0, 4, 'R'), (8, 4, '5')]
    elif kind == 'dq': toks = [(0, 6, 'R'), (6, 6, '5' if chord_at(bar, 6) == chord_at(bar, 0) else 'R')]
    elif kind == 'march': toks = [(0, 4, 'R'), (4, 2, 'R'), (6, 4, '5'), (10, 2, 'A')]
    elif kind == 'hold': toks = [(0, 12, 'R')]
    elif kind == 'quarters': toks = [(0, 4, 'R'), (4, 4, '5'), (8, 4, 'R')]
    for p, ln, r in toks:
        chd = chord_at(bar, p)
        if r == 'R': x = N(ROOT[chd])
        elif r == '5': x = N(FIFTH[chd])
        else:     # approach: a scale step into the next bar's root
            nxt = N(ROOT[chord_at(bar + 1, 0)]) if bar < NB else N('D2')
            now = {N(y) % 12 for y in PIANO[chd]}
            x = next((nxt + d for d in (2, -2, 1, -1) if (nxt + d) % 12 in SCALE and 26 <= nxt + d
                      and not any((nxt + d - t) % 12 in (1, 11) for t in now)), N(FIFTH[chd]))
        ba.put(bs(bar) + p, ln, [bh(x)], vel + (16 if p == 0 else 0))

K_, SN, SS, HAT, PHAT, RIDE, CRASH, T1_, T2_, T3_, TRI = 36, 38, 37, 42, 44, 51, 49, 48, 45, 41, 81
DR = Drums(2)
def dpat(bar, rows):
    for gm, pat in rows.items():
        for i, c in enumerate(pat):
            if c in '.-': continue
            DR.hit(bs(bar) + i, gm, {'X': 127, 'x': 95, 'g': 63}.get(c, 95))
WALTZ_D = {K_: 'x...........', SS: '....x...x...', PHAT: '....x...x...'}
SIX8_D = {K_: 'x.....x.....', T3_: 'x.....x.....', HAT: 'x.x.x.x.x.x.'}
THREE4_TOM = {K_: 'x...........', T2_: 'x...x...x...', HAT: 'x.x.x.x.x.x.'}
MARCH_D = {K_: 'x.....x.....', SN: 'x.xx.xx.xx.x', RIDE: 'x.....x.....'}

def sing(bar, toks, text):
    V.sing([(bs(bar) + p, ln, m) for p, ln, m in toks], text)
def cl(tb, hand, bar, toks, vel=79):
    for p, ln, m in toks: tb.put(bs(bar) + p, ln, [hand(m)], vel)

# ---------------- the motif ("the backward hour"): A4 G4 A4 F4 | E4 D4 ----------------
# 3/4 grouping (waltz): q 8 8 q | q h      6/8 grouping (hemiola / march): dotted-q | 8 8 8 ; dotted-q | dotted-q
MOTIF_34 = ([(0, 4, 'A4'), (4, 2, 'G4'), (6, 2, 'A4'), (8, 4, 'F4')], [(0, 4, 'E4'), (4, 8, 'D4')])
MOTIF_68 = ([(0, 6, 'A4'), (6, 2, 'G4'), (8, 2, 'A4'), (10, 2, 'F4')], [(0, 6, 'E4'), (6, 6, 'D4')])

# ================= Intro 1-8: celesta music box, nylon from bar 3 =================
cl(ce, ceh, INTRO, MOTIF_34[0], 95); cl(ce, ceh, INTRO + 1, [(0, 6, 'E5'), (6, 6, 'D5')] if False else [(0, 4, 'E4'), (4, 2, 'C#4'), (6, 6, 'D4')], 95)
cl(ce, ceh, INTRO + 2, [(0, 4, 'Bb4'), (4, 2, 'D5'), (6, 2, 'Bb4'), (8, 4, 'G4')], 95); cl(ce, ceh, INTRO + 3, [(0, 4, 'E4'), (4, 8, 'C#4')], 95)
cl(ce, ceh, INTRO + 4, MOTIF_34[0], 95); cl(ce, ceh, INTRO + 5, [(0, 4, 'E4'), (4, 2, 'C#4'), (6, 6, 'D4')], 95)
cl(ce, ceh, INTRO + 6, [(0, 4, 'F4'), (4, 2, 'D4'), (6, 6, 'E4')], 95); cl(ce, ceh, INTRO + 7, [(0, 12, 'D4')], 79)
for k in range(8):
    bar = INTRO + k
    if k >= 2: arp(bar, 63 if k < 4 else 79)
    if k >= 4: bass_bar(bar, 'waltz', 79)
    if k >= 4: dpat(bar, {TRI: 'x...........'} if k < 7 else {TRI: 'x...x...x...'})

# ================= Verses (waltz) =================
VM = [[(0, 2, 'A3'), (2, 2, 'D4'), (4, 4, 'F4'), (8, 4, 'G4'), (12, 2, 'F4'), (14, 2, 'G4'), (16, 4, 'A4'), (20, 4, 'D4')],
      [(0, 2, 'D4'), (2, 2, 'D4'), (4, 4, 'G4'), (8, 4, 'Bb4'), (12, 2, 'D5'), (14, 2, 'Bb4'), (16, 4, 'G4'), (20, 4, 'D4')],
      [(0, 4, 'F4'), (4, 4, 'D4'), (8, 4, 'Bb4'), (12, 2, 'E4'), (14, 2, 'C#4'), (16, 4, 'E4'), (20, 4, 'A4')],
      [(0, 2, 'A3'), (2, 2, 'D4'), (4, 4, 'F4'), (8, 4, 'A4'), (12, 2, 'A4'), (14, 2, 'G4'), (16, 4, 'F4'), (20, 4, 'D4')],
      [(0, 4, 'D4'), (4, 4, 'G4'), (8, 4, 'Bb4'), (12, 2, 'Bb4'), (14, 2, 'G4'), (16, 4, 'E4'), (20, 4, 'G4')],
      [(0, 4, 'E4'), (4, 4, 'C#4'), (8, 4, 'E4'), (12, 4, 'A4'), (16, 4, 'G4'), (20, 4, 'E4')]]
def verse(b0, lines, full):
    for i, txt in enumerate(lines): sing(b0 + 2 * i, VM[i], txt)
    for k in range(12):
        bar = b0 + k
        arp(bar, 79)
        bass_bar(bar, 'waltz' if not full else 'waltz2')
        if full or k >= 4:
            dpat(bar, WALTZ_D if k % 4 != 3 else {K_: 'x.......x...', SS: '....x...x.x.', PHAT: '....x...x...'})
            if k >= 6 and full: dpat(bar, {RIDE: 'x...x...x...'})
        else: dpat(bar, {SS: '....x...x...'})
        if full or k >= 6:      # strings: a slow counter-line, one note a bar, moving by step under the voice
            tl = ['F4', 'F4', 'D4', 'D4', 'D4', 'C#4', 'D4', 'F4', 'G4', 'G4', 'E4', 'E4'][k]
            cl(st, sth, bar, [(0, 12, tl)], 63)
    cl(ce, ceh, b0 + 11, [(4, 2, 'A5'), (6, 2, 'G5'), (8, 2, 'A5'), (10, 2, 'E5')], 63)    # music-box pickup into the chorus
verse(V1, ['Old Ma-tej in the tow-er room', 'oil and brass and a sin-gle moon', 'all the year he filed and wound',
           'a wheel that turns the wrong way round', 'for the town that lost too much', 'one more hour, one more touch'], False)
verse(V2, ['Snow on the square and the last night', 'lan-terns lit and the band in white', 'and the hands are turn-ing back',
           'the ones we lost walk through the snow', 'wid-ow dan-ces with her man', 'a boy, his fa-ther\'s knee'.replace("'", '')], True)

# ================= Choruses: 3/4 | 6/8 pairs (hemiola) =================
CM = [
 MOTIF_34[0] + [(12 + p, ln, m) for p, ln, m in MOTIF_68[1]],
 [(0, 4, 'Bb4'), (4, 4, 'G4'), (8, 4, 'D5'), (12, 3, 'D5'), (15, 3, 'Bb4'), (18, 2, 'C#5'), (20, 4, 'A4')],
 [(0, 4, 'F4'), (4, 4, 'Bb4'), (8, 4, 'D5'), (12, 3, 'D5'), (15, 3, 'Bb4'), (18, 2, 'C#5'), (20, 4, 'E5')],
 [(0, 4, 'A4'), (4, 4, 'F4'), (8, 4, 'D4'), (12, 3, 'F4'), (15, 3, 'D4'), (18, 2, 'E4'), (20, 4, 'C#4')],
 MOTIF_34[0] + [(12 + p, ln, m) for p, ln, m in MOTIF_68[1]],
 [(0, 4, 'G4'), (4, 4, 'Bb4'), (8, 4, 'D5'), (12, 3, 'C#5'), (15, 3, 'E5'), (18, 6, 'D5')],
]
ANS = {1: [(6, 2, 'A5'), (8, 2, 'F5'), (10, 2, 'D5')], 3: [(6, 2, 'E5'), (8, 2, 'C#5'), (10, 2, 'A4')],
       5: [(6, 2, 'G5'), (8, 2, 'E5'), (10, 2, 'C#5')], 9: [(6, 2, 'A5'), (8, 2, 'F5'), (10, 2, 'D5')]}
def chorus(b0, lines, n=12, big=False):
    for i, txt in enumerate(lines): sing(b0 + 2 * i, CM[i % 6] if i < 6 else TAG[i - 6], txt)
    for k in range(n):
        bar = b0 + k
        arp(bar, 95)
        piano_bar(bar, 79 if not big else 95)
        bass_bar(bar, 'quarters' if meter(bar) == W else 'dq')
        dpat(bar, THREE4_TOM if meter(bar) == W else SIX8_D)
        if k == 0: dpat(bar, {CRASH: 'x...........'})
        if k in ANS: cl(ce, ceh, bar, ANS[k], 79)
        # strings: one long note per pulse - three in a 3/4 bar, two in a 6/8 bar
        c0 = chord_at(bar, 0); c1 = chord_at(bar, 6)
        if meter(bar) == W:
            tl = {'Dm': ['D5', 'F5', 'A5'], 'Gm': ['D5', 'G5', 'Bb5'], 'Bb': ['D5', 'F5', 'Bb5']}.get(c0, ['A4', 'C#5', 'E5'])
            cl(st, sth, bar, [(0, 4, tl[0]), (4, 4, tl[1]), (8, 4, tl[2])], 79)
        else:
            top = {'A': 'E5', 'Dm': 'F5', 'Gm': 'G5', 'Bb': 'F5'}
            cl(st, sth, bar, [(0, 6, top[c0]), (6, 6, top[c1] if c1 != c0 else ('D5' if c0 == 'Dm' else top[c0]))], 79)
TAG = [[(0, 4, 'Bb4'), (4, 8, 'G4'), (12, 6, 'E4'), (18, 6, 'C#4')], []]
chorus(C1, ['One more hour, just one more', 'turn the hands, un-lock the door', 'one more dance be-fore we go',
            'one more hour, then let it go', 'one more hour, just one more', 'then let the old year go'])
chorus(C2, ['One more hour, just one more', 'turn the hands, un-lock the door', 'hold the hand you held be-fore',
            'one more hour, then let it go', 'one more hour, just one more', 'then let the old year go'])

# ================= Bridge (3/4): the backward hour - half notes across two waltz bars (3 against 2) =================
BRM = [[(0, 8, 'F4'), (8, 8, 'Bb4'), (16, 8, 'D5'), (24, 4, 'D5'), (28, 4, 'Bb4'), (32, 4, 'G4'), (36, 12, 'Bb4')],
       [(0, 8, 'G4'), (8, 8, 'Bb4'), (16, 8, 'E5'), (24, 4, 'C#5'), (28, 4, 'E5'), (32, 4, 'C#5'), (36, 12, 'A4')],
       [(0, 8, 'D5'), (8, 8, 'Bb4'), (16, 8, 'G4'), (24, 4, 'A4'), (28, 4, 'C#5'), (32, 4, 'E5'), (36, 12, 'G4')]]
for i, txt in enumerate(['Ev-ery tick takes back a tear', 'ev-ery tock brings some-one near', 'hold them now, the hour is thin']):
    sing(BR + 4 * i, BRM[i], txt)
for k in range(12):
    bar = BR + k
    arp(bar, 63)
    bass_bar(bar, 'hold' if k % 2 == 0 else 'waltz', 79)
    # strings and toms on the hemiola: half notes starting on slots 0 and 8 of the first bar and slot 4 of the second
    c = chord_at(bar, 0)
    hn = {'Bb': ['F4', 'Bb4'], 'Gm': ['G4', 'D5'], 'Edim': ['E4', 'G4'], 'A': ['E4', 'A4'], 'A7': ['G4', 'E4']}[c]
    if k % 2 == 0:
        cl(st, sth, bar, [(0, 8, hn[0]), (8, 8, hn[1])], 79); DR.hit(bs(bar), T3_, 95); DR.hit(bs(bar) + 8, T2_, 79)   # 2nd half note ties over the barline
    else:
        cl(st, sth, bar, [(4, 8, hn[0])], 79); DR.hit(bs(bar) + 4, T3_, 95)
    dpat(bar, {RIDE: 'x...x...x...'} if k >= 6 else {SS: '........x...'})
cl(ce, ceh, BR + 11, [(0, 2, 'A5'), (2, 2, 'G5'), (4, 2, 'E5'), (6, 2, 'C#5'), (8, 2, 'A4'), (10, 2, 'E5')], 79)

# ================= March (6/8): midnight - twelve strikes on the dotted-quarter pulse, then the gears catch =================
for k in range(16):
    bar = MARCH + k
    if k < 6:
        cl(ce, ceh, bar, [(0, 6, 'D5'), (6, 6, 'D5')], 111)          # 12 bell strikes over bars 69-74
        bass_bar(bar, 'dq', 95); arp(bar, 63)
        dpat(bar, {K_: 'x.....x.....', T3_: 'x.....x.....'} if k < 3 else {K_: 'x.....x.....', T3_: 'x.....x.....', SN: '....x.....x.'})
        if k == 5: dpat(bar, {SN: 'x.xx.xx.xxxx'})
    else:
        bass_bar(bar, 'march', 111)
        piano_bar(bar, 95, [(0, 3), (3, 3), (6, 3), (9, 3)] if k % 2 else None)
        arp(bar, 79)
        dpat(bar, MARCH_D if k % 4 != 3 else {K_: 'x.....x.....', SN: 'x.xx.xx.xxxX', T1_: '......x.x...'})
        if k in (6, 10, 14): dpat(bar, {CRASH: 'x...........'})
# the motif marches: strings (6/8 grouping) answered by piano an octave down
for k, (a, b) in enumerate([(MARCH + 6, MARCH + 7), (MARCH + 10, MARCH + 11), (MARCH + 14, MARCH + 15)]):
    cl(st, sth, a, MOTIF_68[0] if k != 1 else [(0, 6, 'Bb4'), (6, 2, 'D5'), (8, 2, 'Bb4'), (10, 2, 'G4')], 111)
    cl(st, sth, b, [(0, 6, 'E4'), (6, 6, 'C#4')] if k < 2 else [(0, 6, 'E4'), (6, 6, 'G4')], 111)
for bar in (MARCH + 8, MARCH + 9, MARCH + 12, MARCH + 13):
    cl(st, sth, bar, [(0, 6, 'F4' if chord_at(bar, 0) in ('Dm', 'Bb') else 'D4'), (6, 6, 'D4' if chord_at(bar, 6) != 'Gm' else 'G4')], 79)

# ================= Final chorus + tag (3/4 | 6/8) =================
chorus(CF, ['One more hour, just one more', 'turn the hands, un-lock the door', 'now the gears have caught the year',
            'and the bells ring out, let go', 'we had our hour, one more', 'now let the old year go', 'and time moves on'], n=16, big=True)

# ================= Outro (3/4): music box, the motif one last time =================
cl(ce, ceh, OUTRO, MOTIF_34[0], 95); cl(ce, ceh, OUTRO + 1, [(0, 4, 'E4'), (4, 2, 'C#4'), (6, 6, 'D4')], 95)
cl(ce, ceh, OUTRO + 2, [(0, 4, 'Bb4'), (4, 2, 'D5'), (6, 2, 'Bb4'), (8, 4, 'G4')], 79); cl(ce, ceh, OUTRO + 3, [(0, 4, 'E4'), (4, 8, 'C#4')], 79)
cl(ce, ceh, OUTRO + 4, [(0, 4, 'F4'), (4, 2, 'D4'), (6, 2, 'F4'), (8, 4, 'Bb4')], 63); cl(ce, ceh, OUTRO + 5, [(0, 12, 'A4')], 63)
cl(ce, ceh, OUTRO + 7, [(0, 12, 'D5')], 63)
sing(OUTRO + 6, [(0, 4, 'F4'), (4, 4, 'E4'), (8, 4, 'D4')], 'time moves on')
for k in range(8):
    bar = OUTRO + k
    arp(bar, 63) if k < 7 else ny.put(bs(bar), 12, ny.shape(NY['Dm']), 79, ring=True)
    bass_bar(bar, 'waltz' if k < 7 else 'hold', 79)
    if k < 4: dpat(bar, {TRI: 'x...........'})
dpat(OUTRO + 7, {TRI: 'x...........', K_: 'x...........'})

DR.flush(dr, gpcore.cursor, mix=False)
write(OUT, 'The Backward Hour', TEMPO,
      [(ny, 24, 0, False, 0), (pn, 0, 1, False, 0), (ce, 8, 2, False, 0), (st, 48, 3, False, 0), (ba, 32, 4, False, 0), (vo, 53, 5, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(6, V.text()), mix=False,
      extra_cfg=dict(bass_track=5, rhythm_tracks=[1, 2], drum_track=7, vocal=True))
print(SEC, 'syllables', V.count)
