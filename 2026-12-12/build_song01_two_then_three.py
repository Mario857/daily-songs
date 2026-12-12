"""Song 01 (2026-12-12): 'Two Then Three' - groove metal on palm-muted power-chord 16th-QUINTUPLET (5:4) cells, kept in 4/4.
G# Phrygian (G# A B C# D# E F#; the A is the Phrygian b2, G#5 - A5 is the home move).
7-string drop G# guitars (G#1 D#2 G#2 C#3 F#3 A#3 D#4, high->low [63,58,54,49,44,39,32]); the open A# string is out of key and never played open.
5-string drop G# bass (G#0 D#1 G#1 C#2 F#2, high->low [42,37,32,27,20]).
100 BPM, 4/4 throughout, 76 bars = 3:02.4.
Story: an earthquake at 4:09 folds a nine-floor block into one; a girl under the rubble knocks on a pipe - two, then three -
the code her father taught her so rescuers know it is a person, not falling stones; the crew answers three, then two, digs
through the night, and pulls her out at dawn.
Riff strings: four groups per bar. A plain group = four 16ths; a group starting with '5' = one beat of five quintuplet
16ths (five chars follow); '3' = one beat of 8th-note triplets. Upper case = accented ringing power chord, lower case =
palm-muted chug on that chord's root, 'x' = dead scratch, '-' = hold, '.' = rest.
The quintuplet cells are 2+3 ('G.Gg.') and 3+2 ('Gg.G.') and their permutations (hit / chug / rest slots moved)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from theory import chord_pcs

TEMPO = 100
SCALE = [8, 9, 11, 1, 3, 4, 6]                   # G# A B C# D# E F#
GTR = [63, 58, 54, 49, 44, 39, 32]               # 7-string drop G#
BASS = [42, 37, 32, 27, 20]                      # 5-string drop G#
STD = [64, 59, 55, 50, 45, 40]
Q, S, ET, QU = 420, 105, 140, 84
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '01_Two_Then_Three_groove-metal_G-sharp-phrygian_7str-dropG-sharp.gp5')
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro: 4:09 (the knocks)', 4)                  # 1
sec('Rubble riff', 8)                               # 5
sec('Verse 1 (the fall)', 8)                        # 13
sec('Pre-chorus 1 (everybody quiet)', 4)            # 21
sec('Chorus 1 (her side)', 8)                       # 25
sec('Rubble riff 2', 4)                             # 33
sec('Verse 2 (the code)', 8)                        # 37
sec('Chorus 2 (their side)', 8)                     # 45
sec('Trade: tapping through the concrete (bass leads)', 8)   # 53
sec('Breakdown (half-time): three, then two', 4)    # 61
sec('Final chorus (dawn)', 8)                       # 65
sec('Outro', 4)                                     # 73
NB = len(gpcore.BARS); assert NB == 76
INTRO, RIFF, V1, P1, C1, RIFF2, V2, C2, TRADE, BRK, CF, OUTRO = SEC.values()

rg = TrackBuilder(GTR, 'Rhythm Guitar (7-str drop G#)')
lg = TrackBuilder(GTR, 'Lead Guitar (7-str drop G#)')
ba = TrackBuilder(BASS, 'Bass (5-str drop G#)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 3); lh = Hand(lg, 0, 20, 12)
V = Voice(vo, Hand(vo, 0, 14, 4))

# power chords: root on string 7 (G#, A, B, C#) or string 6 (E, F#); chugs = palm-muted root alone
SH = {'G': rg.shape(['x', 'x', 'x', 'x', 0, 0, 0]), 'A': rg.shape(['x', 'x', 'x', 'x', 1, 1, 1]),
      'B': rg.shape(['x', 'x', 'x', 'x', 3, 3, 3]), 'C': rg.shape(['x', 'x', 'x', 'x', 5, 5, 5]),
      'E': rg.shape(['x', 'x', 'x', 3, 3, 1, 'x']), 'F': rg.shape(['x', 'x', 'x', 5, 5, 3, 'x']),
      'D': rg.shape(['x', 'x', 'x', 2, 1, 0, 'x']),     # D#2 A2 D#3: D#dim colour (tritone), the aftershock
      'g': rg.shape(['x'] * 6 + [0]), 'a': rg.shape(['x'] * 6 + [1]), 'b': rg.shape(['x'] * 6 + [3]),
      'c': rg.shape(['x'] * 6 + [5]), 'e': rg.shape(['x'] * 5 + [1, 'x']), 'f': rg.shape(['x'] * 5 + [3, 'x']),
      'd': rg.shape(['x'] * 5 + [0, 'x'])}
LABEL = {'G': 'G#5', 'A': 'A5', 'B': 'B5', 'C': 'C#5', 'E': 'E5', 'F': 'F#5', 'D': 'D#dim'}
CHORD = {k: LABEL[k.upper()] for k in SH}
ROOT = {'G#5': 20, 'A5': 21, 'B5': 23, 'C#5': 25, 'E5': 28, 'F#5': 30, 'D#dim': 27}
FIFTH = {'G#5': 27, 'A5': 28, 'B5': 30, 'C#5': 20, 'E5': 23, 'F#5': 25, 'D#dim': 21}
APPROACH = {20: [21], 21: [20, 23], 23: [21, 25], 25: [23, 27], 28: [27, 30], 30: [28], 27: [28, 25]}

R = {
 # rubble riff, A B A C: 2+3 cell, 3+2 cell, then space (a ringing A5 = the Phrygian b2)
 'M1': '5G.Gg. 5Gg.G. A--- ----', 'M2': '5G.Gg. 5Gg.G. 5g.gE- ----',
 'M3': '5G.Gg. 5Gg.G. A--- 5a.Aa.', 'M4': '5Gg.G. 5G.gG. F--- E-.x',
 # pass 2: same hook, hit/chug/rest slots and accent groupings rotated
 'M5': '5Gg.G. 5G.Gg. A--- ----', 'M6': '5g.Gg. 5Gg.g. 5G.Gg. E---',
 'M7': '5G..G. 5Gg.Gg A--- 5aA.a.', 'M8': '5Gg.G. 5g.Gg. B--- A-..',
 'END': 'G--- ---- ---- ----',
 # verse: plain palm-muted quarters for space, one quintuplet cell closing each bar
 'V1': 'g... g... g... 5G.Gg.', 'V2': 'E--- ---- e... 5e.Ee.', 'V3': 'g... g... g... 5Gg.G.', 'V4': 'F--- ---- D--- 5d.Dd.',
 'V1b': 'g... .g.. g... 5g.Gg.', 'V2b': 'E--- ---- .e.. 5Ee.e.', 'V3b': 'g... g... .g.. 5G..G.', 'V4b': 'F--- ---- D--- 5DD.D.',
 # pre-chorus: eighth chugs, chord changes early on the '&' of 4 and the 1 skipped (RRG L12), crescendo (RRG L15)
 'P1': 'b.b. b.b. b.b. b.C-', 'P2': '--c. c.c. c.c. c.E-', 'P3': '--e. e.e. e.e. e.F-', 'P4': '---- 5f.ff. 5ff.f. 5FFFFF',
 # chorus: ringing chords under the hook, quintuplet pushes in beats 3-4, permutations change per chord
 'C1': 'G--- ---- 5g.gg. 5Gg.G.', 'C2': 'E--- ---- 5e.Ee. 5ee.E.', 'C3': 'F--- ---- 5f..f. 5Ff.Ff', 'C4': 'G--- ---- A--- 5a.Aa.',
 'C5': 'G--- ---- 5gg.g. 5G.Gg.', 'C7': 'B--- ---- C--- ----', 'C8': 'A--- ---- G--- 5G.GG.',
 'C1b': 'G--- ---- 5g..g. 5Gg.Gg', 'C2b': 'E--- ---- 5ee.e. 5E.Ee.', 'C8b': 'A--- ---- G--- 5Gg.GG',
 # intro
 'I3': 'G--- ---- ---- ----', 'I4': 'A--- ---- 5Gg.G. 5G.GG.',
 # trade: the guitar answers in beats 3-4 while the bass owns beats 1-2; then the guitar leads; then unison
 'T57': '.... .... 5B.Bb. 5Cc.C.', 'T58': '.... .... 5E.Ee. 5Ff.F.', 'T59': '.... .... 5B.Bb. 5Cc.C.', 'T60': '.... .... 5A.Aa. 5D.DD.',
 'T61': '5G.Gg. 5Gg.G. .... ....', 'T62': '5A.Aa. 5Aa.A. .... ....', 'T63': '5G.Gg. 5Gg.G. 5E.Ee. 5Ff.F.', 'T64': '5G.Gg. 5Gg.G. A--- ----',
 # breakdown (half-time): long hits and slow quintuplet chugs
 'BD1': 'G--- ---- 5gg.g. 5g.g..', 'BD2': 'A--- ---- 5aa.a. 5A....', 'BD3': 'G--- ---- 5g.gg. 5gg.g.', 'BD4': 'D--- ---- 5DDDDD 5DD.D.',
}
PL, VEL, RING = {}, {}, set()
def play(bar, name, vel=(127, 95), ring=False):
    PL[bar] = name; VEL[bar] = vel
    if ring: RING.add(bar)

QB = set()          # beat start units that are quintuplet beats
TRIPB = set()
def parse(plan):
    ev = []
    for bar in range(1, NB + 1):
        name = plan.get(bar)
        if not name: continue
        groups = R[name].split(' '); assert len(groups) == 4, name
        for b, g in enumerate(groups):
            base = BS(bar) + b * Q
            if g[0] == '5':
                assert len(g) == 6, (name, g); QB.add(base); cells = [(base + k * QU, QU, c) for k, c in enumerate(g[1:])]
            elif g[0] == '3':
                assert len(g) == 4; TRIPB.add(base); cells = [(base + k * ET, ET, c) for k, c in enumerate(g[1:])]
            else:
                assert len(g) == 4, (name, g); cells = [(base + k * S, S, c) for k, c in enumerate(g)]
            for p, ln, c in cells:
                if c == '.': continue
                if c == '-':
                    if ev and ev[-1][0] + ev[-1][1] == p: ev[-1][1] += ln
                    continue
                ev.append([p, ln, c, bar])
    return ev

def place(tb, ev):
    for p, ln, c, bar in ev:
        av, cv = VEL[bar]
        if c == 'x':
            tb.put(p, ln, [(s_, f, 'dead') for s_, f, _ in SH['g']], 63); continue
        acc = c.isupper()
        e = tb.put(p, ln, SH[c], av if acc else cv, palm=not acc, accent=acc and av >= 127, ring=acc and bar in RING)
        if acc: e['text'] = LABEL[c]

def U(x): return int(round(x * S))
def sing(bar, toks, text): V.sing([(BS(bar) + U(p), U(ln), m) for p, ln, m in toks], text)
def lead(bar, toks, vel=111, **kw):
    """toks in UNITS (quint 16th = 84, straight 16th = 105)"""
    for p, ln, m in toks: lg.put(BS(bar) + p, ln, [lh(m)], vel, **kw)

# ---------------- the theme: two knocks, then three (a 2-cell and a 3-cell of quintuplet 16ths), then the answer ----------
THEME_A = [(0, QU, 'G#4'), (QU, QU, 'G#4'), (Q, QU, 'B4'), (Q + QU, QU, 'C#5'), (Q + 2 * QU, 3 * QU, 'B4'), (2 * Q, 630, 'D#5'), (1470, 210, 'C#5')]
THEME_R = THEME_A[:5] + [(2 * Q, 630, 'E5'), (1470, 210, 'C#5')]     # over the riff's ringing A5: E and C# instead of D#
THEME_B = [(0, QU, 'B4'), (QU, QU, 'B4'), (Q, QU, 'C#5'), (Q + QU, QU, 'B4'), (Q + 2 * QU, 3 * QU, 'G#4'), (2 * Q, 2 * Q, 'G#4')]
H = {}
MANUAL_BASS = {}

# ================= Intro 1-4: the knocks alone (lead + rim), the band falls in at bar 3 =================
lead(INTRO, THEME_A, vel=95); lead(INTRO + 1, THEME_B, vel=95)
lead(INTRO + 2, THEME_A, vel=111); lead(INTRO + 3, [(0, 2 * Q, 'C#5'), (2 * Q, 2 * Q, 'B4')], vel=95)
play(INTRO + 2, 'I3', ring=True); play(INTRO + 3, 'I4', ring=True)
H[INTRO] = [(0, 'G#5')]; H[INTRO + 1] = [(0, 'G#5')]

# ================= Rubble riff 5-12 =================
for k, nm in enumerate(['M1', 'M2', 'M3', 'M4', 'M1', 'M2', 'M3', 'M4']): play(RIFF + k, nm)
lead(RIFF + 4, THEME_R, vel=95); lead(RIFF + 6, THEME_R, vel=95)

# ================= Verses =================
for k, nm in enumerate(['V1', 'V2', 'V3', 'V4', 'V1b', 'V2b', 'V3b', 'V4b']): play(V1 + k, nm)
for k, nm in enumerate(['V1b', 'V2', 'V3', 'V4b', 'V1', 'V2b', 'V3b', 'V4']): play(V2 + k, nm)
VA = [(2, 2, 'G#3'), (4, 1, 'G#3'), (5, 3, 'B3'), (8, 2, 'C#4'), (10, 2, 'B3'), (12, 2, 'G#3'), (14, 8, 'B3')]
VB = [(2, 2, 'B3'), (4, 1, 'B3'), (5, 3, 'C#4'), (8, 2, 'D#4'), (10, 2, 'C#4'), (12, 2, 'B3'), (14, 8, 'F#3')]
sing(V1, VA, 'Four-oh-nine, the ground went wrong')
sing(V1 + 2, VB, 'nine floors fold-ed in-to one')
sing(V1 + 4, VA, 'si-rens chok-ing on the dust')
sing(V1 + 6, VB, 'half a ci-ty un-der stone')
sing(V2, VA, 'Dad had said if walls come down')
sing(V2 + 2, VB, 'tap the pipe and save your voice')
sing(V2 + 4, VA, 'two for me and three for home')
sing(V2 + 6, VB, 'stones don\'t count, but peo-ple do')
lead(V2 + 3, [(2 * Q, QU, 'D#5'), (2 * Q + QU, QU, 'D#5'), (3 * Q, QU, 'F#5'), (3 * Q + QU, QU, 'D#5'), (3 * Q + 2 * QU, 3 * QU, 'C#5')], vel=79)
lead(V2 + 7, [(2 * Q, QU, 'D#5'), (2 * Q + QU, QU, 'D#5'), (3 * Q, QU, 'F#5'), (3 * Q + QU, QU, 'D#5'), (3 * Q + 2 * QU, 3 * QU, 'C#5')], vel=79)

# ================= Pre-chorus (only before chorus 1; verse 2 goes straight into chorus 2) =================
PA = [(0, 2, 'B3'), (2, 2, 'B3'), (4, 2, 'C#4'), (6, 4, 'D#4'), (10, 2, 'C#4'), (12, 2, 'B3'), (14, 10, 'C#4')]
PB = [(0, 2, 'E4'), (2, 2, 'E4'), (4, 2, 'B3'), (6, 4, 'B3'), (10, 2, 'G#3'), (12, 2, 'B3'), (14, 10, 'C#4')]
for k, nm in enumerate(['P1', 'P2', 'P3', 'P4']): play(P1 + k, nm, vel=(127, [63, 79, 95, 111][k]))
sing(P1, PA, 'Ev-ery-bo-dy qui-et now'); sing(P1 + 2, PB, 'kill the en-gines, hold your breath')

# ================= Choruses =================
H1 = [(0, 3, 'D#4'), (3, 1, 'C#4'), (4, 4, 'D#4'), (8, 2, 'B3'), (10, 2, 'C#4'), (12, 12, 'B3')]
H2 = [(0, 2, 'C#4'), (2, 2, 'C#4'), (4, 4, 'F#4'), (8, 2, 'E4'), (10, 2, 'C#4'), (12, 2, 'B3'), (14, 10, 'G#3')]
H4 = [(0, 2, 'B3'), (2, 2, 'B3'), (4, 4, 'D#4'), (8, 2, 'C#4'), (10, 2, 'E4'), (12, 4, 'C#4'), (24, 8, 'G#3')]
def chorus(b0, plan, l1, l2, l3, l4, leadx=False):
    for k, nm in enumerate(plan): play(b0 + k, nm, ring=True)
    sing(b0, H1, l1); sing(b0 + 2, H2, l2); sing(b0 + 4, H1, l3); sing(b0 + 6, H4, l4)
    # the lead answers the hook with the knocks in the beat-3/4 gaps of bars 2 and 6
    for b in (b0 + 1, b0 + 5):
        lead(b, [(2 * Q, QU, 'B4'), (2 * Q + QU, QU, 'B4'), (3 * Q, QU, 'E5'), (3 * Q + QU, QU, 'C#5'), (3 * Q + 2 * QU, 3 * QU, 'B4')], vel=95)
    if leadx:
        lead(b0 + 3, [(2 * Q, QU, 'C#5'), (2 * Q + QU, QU, 'C#5'), (3 * Q, QU, 'E5'), (3 * Q + QU, QU, 'C#5'), (3 * Q + 2 * QU, 3 * QU, 'A4')], vel=95)
        lead(b0 + 7, [(0, 2 * Q, 'C#5'), (2 * Q, QU, 'D#5'), (2 * Q + QU, QU, 'D#5'), (3 * Q, QU, 'F#5'), (3 * Q + QU, QU, 'D#5'), (3 * Q + 2 * QU, 3 * QU, 'G#5')], vel=95)
chorus(C1, ['C1', 'C2', 'C3', 'C4', 'C5', 'C2', 'C7', 'C8'],
       'Two, then three, I\'m still here', 'dig me out be-fore the dawn', 'Two, then three, I\'m still here', 'I\'m the heart-beat in the stone')
for k, nm in enumerate(['M5', 'M6', 'M7', 'M8']): play(RIFF2 + k, nm)
lead(RIFF2, THEME_R, vel=95); lead(RIFF2 + 2, THEME_R, vel=95)
chorus(C2, ['C1b', 'C2b', 'C3', 'C4', 'C5', 'C2b', 'C7', 'C8b'],
       'Three, then two, we hear you', 'hold on to the sound of us', 'Three, then two, we hear you', 'we will reach you through the stone')

# ================= Trade 53-60 (Schism-style): bass leads with the knocks, guitar answers in its gaps =================
BT1 = [(0, QU, 'G#0'), (2 * QU, QU, 'G#0'), (3 * QU, QU, 'A0'), (Q, QU, 'G#0'), (Q + QU, QU, 'G#0'), (Q + 3 * QU, 2 * QU, 'B0'),
       (2 * Q, Q, 'C#1'), (3 * Q, 210, 'B0'), (3 * Q + 210, 210, 'A0')]
BT2 = [(0, QU, 'G#0'), (2 * QU, QU, 'G#0'), (3 * QU, QU, 'A0'), (Q, QU, 'G#0'), (Q + QU, QU, 'G#0'), (Q + 3 * QU, 2 * QU, 'E1'),
       (2 * Q, 630, 'D#1'), (3 * Q + 210, 210, 'A0')]
BT3 = [(Q + p, ln, m) for p, ln, m in BT1[:6]] + [(3 * Q, Q, 'C#1')]          # displaced one beat late (RRG L19)
BT4 = [(0, QU, 'B0'), (QU, QU, 'B0'), (2 * QU, QU, 'C#1'), (Q, QU, 'D#1'), (Q + QU, QU, 'C#1'), (Q + 2 * QU, 3 * QU, 'B0'),
       (2 * Q, QU, 'A0'), (2 * Q + QU, QU, 'A0'), (3 * Q, QU, 'A0'), (3 * Q + QU, QU, 'B0'), (3 * Q + 2 * QU, QU, 'A0'), (3 * Q + 3 * QU, 2 * QU, 'A0')]
MANUAL_BASS[TRADE] = BT1; MANUAL_BASS[TRADE + 1] = BT2; MANUAL_BASS[TRADE + 2] = BT3; MANUAL_BASS[TRADE + 3] = BT4
H[TRADE] = [(0, 'G#m'), (8, 'C#5'), (12, 'B5')]
H[TRADE + 1] = [(0, 'G#m'), (6.4, 'E5'), (8, 'D#dim')]
H[TRADE + 2] = [(0, 'G#m'), (12, 'C#5')]
H[TRADE + 3] = [(0, 'B'), (8, 'A5')]
H[TRADE + 4] = [(0, 'G#m'), (8, 'B5'), (12, 'C#5')]
H[TRADE + 5] = [(0, 'G#m'), (6.4, 'E5'), (12, 'F#5')]
# 57-58: bass keeps beats 1-2, guitar answers in beats 3-4
for k in range(2):
    MANUAL_BASS[TRADE + 4 + k] = [x for x in [BT1, BT2, BT1, BT2][k] if x[0] < 2 * Q]
    play(TRADE + 4 + k, ['T57', 'T58', 'T59', 'T60'][k])
# 59-60: guitar leads beats 1-2, bass answers in beats 3-4
play(TRADE + 6, 'T61'); play(TRADE + 7, 'T62')
MANUAL_BASS[TRADE + 6] = [(2 * Q, QU, 'G#0'), (2 * Q + 2 * QU, QU, 'G#0'), (2 * Q + 3 * QU, QU, 'A0'), (3 * Q, QU, 'B0'), (3 * Q + QU, QU, 'C#1'), (3 * Q + 3 * QU, 2 * QU, 'B0')]
MANUAL_BASS[TRADE + 7] = [(2 * Q, QU, 'A0'), (2 * Q + 2 * QU, QU, 'A0'), (2 * Q + 3 * QU, QU, 'B0'), (3 * Q, QU, 'C#1'), (3 * Q + QU, QU, 'B0'), (3 * Q + 3 * QU, 2 * QU, 'A0')]
H[TRADE + 6] = [(0, 'G#5'), (8, 'G#m')]
H[TRADE + 7] = [(0, 'A5'), (8, 'A')]

# ================= Breakdown 61-64 (half-time): chant =================
for k in range(4): play(BRK + k, f'BD{k + 1}')
sing(BRK, [(0, 4, 'G#3'), (4, 4, 'G#3'), (8, 6, 'B3')], 'Three, then two')
sing(BRK + 1, [(0, 4, 'A3'), (4, 4, 'C#4'), (8, 6, 'E4')], 'we hear you')
sing(BRK + 2, [(0, 4, 'G#3'), (4, 4, 'G#3'), (8, 6, 'B3')], 'three, then two')
sing(BRK + 3, [(0, 8, 'D#4'), (8, 6, 'F#3')], 'hold on')

# ================= Final chorus 65-72 (lead doubles the knocks; band in full) =================
chorus(CF, ['C1', 'C2', 'C3', 'C4', 'C1b', 'C2b', 'C7', 'C8'],
       'Two, then three, she\'s still here', 'hands are reach-ing through the dawn', 'Three, then two, we\'ve got you', 'light is pour-ing through the stone', leadx=True)

# ================= Outro 73-76 =================
for k, nm in enumerate(['M1', 'M2', 'M5', 'END']): play(OUTRO + k, nm)
RING.add(OUTRO + 3)
lead(OUTRO, THEME_R); lead(OUTRO + 1, THEME_B); lead(OUTRO + 3, [(0, 4 * Q, 'G#4')], vel=95)

# ---------------- place the guitar, derive the harmony ----------------
EL = parse(PL)
place(rg, EL)
EVB = {}
for p, ln, c, bar in EL: EVB.setdefault(bar, []).append((p, ln, c))
cur = 'G#5'
for bar in range(1, NB + 1):
    if bar in H: cur = H[bar][-1][1]; continue
    row = [(0, cur)]
    for p, ln, c in EVB.get(bar, []):
        if c == 'x': continue
        ch = CHORD[c]
        if c.isupper() or (ROOT[ch] % 12) not in chord_pcs(cur):
            if ch != cur: row.append(((p - BS(bar)) / S, ch)); cur = ch
    out = []
    for s_, ch in row:
        if out and abs(out[-1][0] - s_) < 1e-9: out[-1] = (s_, ch)
        elif not out or out[-1][1] != ch: out.append((s_, ch))
    H[bar] = out; cur = H[bar][-1][1]

def chord_at(t):
    bar = t // (16 * S) + 1; o = (t - BS(bar)) / S; ch = H[bar][0][1]
    for s_, c in H[bar]:
        if s_ <= o + 1e-6: ch = c
    return ch

# ---------------- bass: roots under accents / on-beat chugs, short pushes in the guitar's rests ----------------
def sounding(tbs, t):
    out = []
    for tb in tbs:
        for e in tb.ev:
            if e['start'] <= t < e['start'] + e['length']:
                out += [tb.tuning[s_ - 1] + f for s_, f, typ in e['notes'] if typ != 'dead']
    return out
def rubs(m, t, tbs=(vo, lg, rg)): return any((m - x) % 12 in (1, 11) for x in sounding(tbs, t))
gs = sorted([(p, p + ln) for p, ln, c, bar in EL if c != 'x'])
def guitar_on(t): return any(a <= t < b for a, b in gs)
for bar in range(1, NB + 1):
    b0 = BS(bar)
    if bar in MANUAL_BASS:
        for p, ln, m in MANUAL_BASS[bar]: ba.put(b0 + p, ln, [bh(m)], 111)
        continue
    if bar in (INTRO, INTRO + 1): continue
    evs = EVB.get(bar, [])
    for p, ln, c in evs:
        if c == 'x': continue
        if c.isupper() or (p - b0) % Q == 0:
            ba.put(p, ln, [bh(ROOT[CHORD[c]])], 111 if c.isupper() else 95)
    for i, (p, ln, c) in enumerate(evs):
        if c == 'x' or not (c.isupper() or p == b0) or (p - b0) % Q: continue      # push only into hits that land on a beat
        beat = ((p - 1) // Q) * Q
        step = QU if beat in QB else S
        q = p - step
        if q < b0 - 1 or guitar_on(q) or any(e['start'] == q for e in ba.ev): continue
        tgt = ROOT[CHORD[c]]; chq = chord_at(q)
        if (q - b0) % Q == 0: cands = [ROOT[chq], FIFTH[chq]]
        else: cands = APPROACH[tgt] + [FIFTH[chq], tgt]
        low = [x for t_ in (q, q + step - 1) for x in sounding((rg,), t_)]
        m = next((x for x in cands if not rubs(x, q) and (not low or min(low) - x >= 5)), None)
        if m is None: continue
        ba.put(q, step, [bh(m)], 95)

# ---------------- grids: everything inside a quintuplet beat is written as quintuplets ----------------
def tag(tb):
    for e in tb.ev:
        beat = (e['start'] // Q) * Q; pos = e['start'] - beat; end = e['start'] + e['length']
        if pos % S == 0 and end % S == 0: continue
        if pos % QU == 0 and (end % QU == 0 or end % Q == 0 or (end - beat) % QU == 0):
            e['grid'] = 'quint'
for tb in (rg, lg, ba): tag(tb)
for tb in (rg, lg, ba, vo):
    for e in tb.ev:
        if e.get('grid') == 'quint': QB.add((e['start'] // Q) * Q)

# ---------------- drums ----------------
K_, SN, SS, HAT, OHAT, RIDE, CRASH, CHINA, T1, T2, T3 = 36, 38, 37, 42, 46, 51, 49, 52, 48, 45, 41
DR = Drums(Q)
def dh(p, g, v, quint=False): DR.hit(p, g, v, grid='quint' if quint else None)
def kit(bar, feel='full', cym=HAT, crash=False, eighths=True, fill=None, kick_all=True):
    b0 = BS(bar)
    att = [(p - b0, c) for p, ln, c in EVB.get(bar, []) if c != 'x']
    for p, c in att:
        if kick_all or c.isupper() or p % Q == 0: dh(b0 + p, K_, 111, (b0 + p) % S != 0 or ((b0 + p) // Q * Q) in QB)
    sn = [Q, 3 * Q] if feel != 'half' else [2 * Q]
    for p in sn: dh(b0 + p, SN, 111)
    for beat in range(4):
        bb = b0 + beat * Q
        dh(bb, cym, 95 if beat % 2 == 0 else 79)
        if eighths and bb not in QB: dh(bb + 2 * S, cym, 63)
        if fill and beat == 3:
            if bb in QB:
                for i, g in enumerate(fill): dh(bb + i * QU, g, 95 + 16 * (i >= 3), True)
            else:
                for i, g in enumerate(fill[1:]): dh(bb + i * S, g, 95 + 16 * (i >= 2))
    if crash: dh(b0, CRASH, 127)

for k in range(4):            # intro: rim knocks answer the lead (two, then three), floor tom pulse from bar 3
    b0 = BS(INTRO + k)
    if k < 2:
        for p in (0, QU, Q, Q + QU, Q + 2 * QU): dh(b0 + p, SS, 79, True)
        for p in (2 * Q, 3 * Q): dh(b0 + p, T3, 63)
    else:
        kit(INTRO + k, cym=RIDE, crash=(k == 2), fill=[SN, SN, T1, T2, T3] if k == 3 else None)
for k in range(8): kit(RIFF + k, crash=(k % 4 == 0), cym=CHINA if k % 4 == 3 else HAT, fill=[SN, T1, T1, T2, T3] if k == 7 else None)
for k in range(4): kit(RIFF2 + k, crash=(k == 0), cym=CHINA if k == 3 else HAT, fill=[SN, SN, T1, T2, T3] if k == 3 else None)
for base in (V1, V2):
    for k in range(8):
        kit(base + k, crash=(k == 0), kick_all=False, cym=HAT if base == V1 else RIDE, eighths=(base == V2 or k >= 4))
for k in range(4):
    if k < 3: kit(P1 + k, crash=(k == 0), cym=RIDE)
    else:
        b0 = BS(P1 + k); dh(b0, [K_, CRASH], 127)
        for i in range(15): dh(b0 + Q + i * QU, [SN] + ([K_] if i % 5 in (0, 2) else []), 63 + 16 * (i // 5), True)
for base in (C1, C2, CF):
    for k in range(8):
        kit(base + k, cym=CHINA if k % 2 == 0 else RIDE, crash=(k in (0, 4)), fill=[T1, T1, T2, T2, T3] if k == 7 else None)
for k in range(4):            # trade, bass alone: kick with the bass's knocks, toms, side-stick
    b0 = BS(TRADE + k)
    for p, ln, m in MANUAL_BASS[TRADE + k]:
        if p % QU == 0 and p < 2 * Q + (Q if k == 2 else 0): dh(b0 + p, K_, 95, True)
    for beat in range(4): dh(b0 + beat * Q, T3 if beat % 2 == 0 else HAT, 79)
    dh(b0 + 2 * Q, SS, 95)
    if k == 0: dh(b0, CRASH, 111)
for k in range(4, 8):
    kit(TRADE + k, cym=RIDE, crash=(k == 4), kick_all=True)
    for p, ln, m in MANUAL_BASS[TRADE + k]: dh(BS(TRADE + k) + p, K_, 95, True)
for k in range(4): kit(BRK + k, 'half', cym=CHINA, crash=(k in (0, 2)), eighths=False, fill=[SN, SN, T1, T2, T3] if k == 3 else None)
for k in range(3): kit(OUTRO + k, crash=(k == 0), cym=CHINA)
dh(BS(OUTRO + 3), [K_, CRASH, CHINA], 127)

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Two Then Three', TEMPO,
      [(rg, 30, 0, False, 0), (lg, 29, 1, False, 0), (ba, 34, 2, False, 0), (vo, 53, 3, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(4, V.text()),
      extra_cfg=dict(bass_track=3, rhythm_tracks=[1], drum_track=5, vocal=True))
print(SEC, 'syllables', V.count)
