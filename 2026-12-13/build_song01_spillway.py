"""Song 01 (2026-12-13): 'Spillway' - groove metal, 4/4 throughout, 108 BPM, 80 bars = 2:57.8.
F# Dorian (F# G# A B C# D# E; D# is the Dorian 6th, B5 = the Dorian IV).
7-string guitars tuned F# standard (F#1 B1 E2 A2 D3 G3 B3, high->low [59,55,50,45,40,35,30]) - an 8-string's range without the top E
(GP5 stores at most 7 strings); the open G3 and D3 strings are out of key and never played open.
5-string bass tuned F#0 B0 E1 A1 D2 (high->low [38,33,28,23,18]) so it sits an octave under the guitar's low F#.
Story: nine days of rain; Vesna, keeper of a mountain dam for thirty-one years, finds the lake at the lip of the wall and the
spillway gates rusted shut; she climbs down with a torch in her teeth and turns the iron wheel by hand; the river takes the
fields, but the wall holds and the town below wakes up alive.
Riff language (one hooky riff, few cell changes): each bar = groups separated by spaces.
  4 chars = one beat of straight 16ths; '5'+5 chars = one beat of 16th QUINTUPLETS (5:4);
  'T'+3 chars = QUARTER-NOTE TRIPLETS across two beats (Slow Triplets sheet, 3:2); 'H'+3 chars = HALF-NOTE TRIPLETS across the bar (3:4).
  Upper case = accented power chord, lower case = palm-muted chug on the chord root, 'x' = dead scratch, '-' = hold, '.' = rest.
The hook: a quintuplet 3+2 cell ('F..Ff': hit, rest, rest, hit, chug that leans into beat 2), one hit and four rests (space for the
bass), then the water falls over the wall as three quarter-note-triplet chords (A5 G#5 E5)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS

TEMPO = 108
SCALE = [6, 8, 9, 11, 1, 3, 4]                       # F# G# A B C# D# E
GTR = [59, 55, 50, 45, 40, 35, 30]                   # 7-string F# standard (GP5 allows 7 strings max)
BASS = [38, 33, 28, 23, 18]                          # 5-string F# bass
STD = [64, 59, 55, 50, 45, 40]
Q, S, QU, QT, HT = 420, 105, 84, 280, 560
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '01_Spillway_groove-metal_F-sharp-dorian_7str-F-sharp.gp5')
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro: nine days of rain (bass alone)', 4)       # 1
sec('Riff: the lake at the lip', 8)                   # 5
sec('Verse 1', 8)                                     # 13
sec('Pre-chorus 1 (the concrete groans)', 4)          # 21
sec('Chorus 1', 8)                                    # 25
sec('Verse 2 (the ladder)', 8)                        # 33
sec('Pre-chorus 2', 4)                                # 41
sec('Chorus 2', 8)                                    # 45
sec('Trade: the iron wheel (bass leads)', 8)          # 53
sec('Breakdown (half-time, half-note triplets)', 8)   # 61
sec('Final chorus (morning)', 8)                      # 69
sec('Outro', 4)                                       # 77
NB = len(gpcore.BARS); assert NB == 80
INTRO, RIFF, V1, P1, C1, V2, P2, C2, TRADE, BRK, CF, OUTRO = SEC.values()

rg = TrackBuilder(GTR, 'Rhythm Guitar (7-str F#)')
lg = TrackBuilder(GTR, 'Lead Guitar (7-str F#)')
ba = TrackBuilder(BASS, 'Bass (5-str F#)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 2); lh = Hand(lg, 8, 20, 14)
V = Voice(vo, Hand(vo, 0, 14, 4))

SH = {'F': rg.shape(['x'] * 4 + [2, 2, 0]), 'G': rg.shape(['x'] * 4 + [4, 4, 2]), 'A': rg.shape(['x'] * 4 + [5, 5, 3]),
      'B': rg.shape(['x'] * 3 + [2, 2, 0, 'x']), 'C': rg.shape(['x'] * 3 + [4, 4, 2, 'x']), 'E': rg.shape(['x'] * 2 + [2, 2, 0, 'x', 'x']),
      'f': rg.shape(['x'] * 6 + [0]), 'g': rg.shape(['x'] * 6 + [2]), 'a': rg.shape(['x'] * 6 + [3]),
      'b': rg.shape(['x'] * 5 + [0, 'x']), 'c': rg.shape(['x'] * 5 + [2, 'x']), 'e': rg.shape(['x'] * 4 + [0, 'x', 'x'])}
LABEL = {'F': 'F#5', 'G': 'G#5', 'A': 'A5', 'B': 'B5', 'C': 'C#5', 'E': 'E5'}
CHORD = {k: LABEL[k.upper()] for k in SH}
ROOT = {'F#5': 'F#0', 'G#5': 'G#0', 'A5': 'A0', 'B5': 'B0', 'C#5': 'C#1', 'E5': 'E1'}
FIFTH = {'F#5': 'C#1', 'G#5': 'D#1', 'A5': 'E1', 'B5': 'F#1', 'C#5': 'G#0', 'E5': 'B0'}
APPROACH = {'F#0': ['G#0', 'E1'], 'G#0': ['A0', 'F#0'], 'A0': ['G#0', 'B0'], 'B0': ['A0', 'C#1'], 'C#1': ['B0', 'D#1'], 'E1': ['D#1', 'F#1']}

R = {
 # hook A B A C
 'M1': '5F..Ff 5F.... TAGE', 'M2': '5F..Ff 5F.... F--- ----', 'M3': '5F..Ff 5F.... TBAE', 'M4': '5F..Ff 5Ff.F. C--- 5c..cC',
 # second pass: same hook, one cell permuted per bar (hit/chug/rest slots moved, grouping 2+3 instead of 3+2)
 'M1b': '5F.Ff. 5F.... TAGE', 'M2b': '5F..Ff 5.F... F--- ----', 'M3b': '5Ff..F 5F.... TBAE', 'M4b': '5F..Ff 5F.fF. C--- 5cC.c.',
 'END': 'F--- ---- ---- ----',
 # verse: 3-against-4 in small doses (dotted-8th hits 1, 1a, 2&) then a quarter, then one quint cell; answer bar rings
 'VA': 'f..f ..f. f... 5F..Ff', 'VB': 'E--- ---- e... e...', 'VA2': 'f..f ..f. f... 5Ff.F.', 'VC': 'B--- ---- C--- 5c..cC',
 'VAb': 'f..f ..f. .f.. 5F.Ff.', 'VBb': 'E--- ---- .e.. e...', 'VCb': 'B--- ---- C--- 5cC.c.',
 # pre-chorus: quarter-note-triplet chugs climbing, crescendo, stop on beat 4 for the pickup
 'PA': 'Tbbb Tbbb', 'PB': 'Tccc Tccc', 'PC': 'Teee Teee', 'PD': 'TFFF F--- ....',
 # chorus: ring two beats, then one push per bar - quarter-note triplets or a quint cell, alternating
 'CA': 'F--- ---- TFFF', 'CB': 'E--- ---- 5e..eE ....', 'CC': 'B--- ---- TBBB', 'CD': 'C--- ---- 5c..cC 5C....',
 'CAb': 'F--- ---- TFfF', 'CBb': 'E--- ---- 5eE.e. ....', 'CDb': 'C--- ---- C--- 5c.cC.',
 # trade: the guitar answers in beats 3-4 / leads in beats 1-2
 'TR1': '.... .... TAGE', 'TR2': '.... .... TBAE', 'TR3': '5F..Ff 5F.... .... ....', 'TR4': '5Ff..F 5F.... .... ....',
 'TR5': '.... .... E--- ----', 'TR6': '.... .... B--- ----', 'TR7': '.... .... C--- ----', 'TR8': '5F..Ff 5F.... TAGE',
 # breakdown: half-note triplets (3 hits per bar = 3:4), palm-muted quint chugs only at the end
 'BD1': 'HFFE', 'BD2': 'HFFB', 'BD3': 'HFFE', 'BD4': 'HCCC', 'BD8': 'C--- ---- 5cc.c. 5cC.C.',
}
PL, VEL, RING = {}, {}, set()
def play(bar, name, vel=(127, 95), ring=False):
    PL[bar] = name; VEL[bar] = vel
    if ring: RING.add(bar)
QB, TB = set(), set()            # beat starts (units) that are quintuplet / triplet beats in the rhythm guitar
def parse(plan):
    ev = []
    for bar in range(1, NB + 1):
        name = plan.get(bar)
        if not name: continue
        base = BS(bar); beat = 0
        for g in R[name].split(' '):
            b0 = base + beat * Q
            if g[0] == '5':
                assert len(g) == 6, (name, g); QB.add(b0); cells = [(b0 + k * QU, QU, c, 'quint') for k, c in enumerate(g[1:])]; beat += 1
            elif g[0] == 'T':
                assert len(g) == 4; TB.update([b0, b0 + Q]); cells = [(b0 + k * QT, QT, c, 'trip') for k, c in enumerate(g[1:])]; beat += 2
            elif g[0] == 'H':
                assert len(g) == 4; TB.update([b0 + i * Q for i in range(4)]); cells = [(b0 + k * HT, HT, c, 'trip') for k, c in enumerate(g[1:])]; beat += 4
            else:
                assert len(g) == 4, (name, g); cells = [(b0 + k * S, S, c, 'straight') for k, c in enumerate(g)]; beat += 1
            for p, ln, c, gr in cells:
                if c == '.': continue
                if c == '-':
                    if ev and ev[-1][0] + ev[-1][1] == p: ev[-1][1] += ln
                    continue
                ev.append([p, ln, c, bar, gr])
        assert beat == 4, (name, beat)
    return ev
def place(tb, ev):
    for p, ln, c, bar, gr in ev:
        av, cv = VEL[bar]
        if c == 'x':
            tb.put(p, ln, [(s_, f, 'dead') for s_, f, _ in SH['f']], 63, grid=gr); continue
        acc = c.isupper()
        e = tb.put(p, ln, SH[c], av if acc else cv, palm=not acc, accent=acc and av >= 127, ring=acc and bar in RING, grid=gr)
        if acc: e['text'] = LABEL[c]

def U(x): return int(round(x * S))
def sing(bar, toks, text, units=False):
    V.sing([(BS(bar) + (p if units else U(p)), (ln if units else U(ln)), m) + (('trip',) if units and (p % S or ln % S) else ()) for p, ln, m in toks], text)
def lead(bar, toks, vel=111, **kw):
    for it in toks:
        p, ln, m = it[:3]
        gr = 'quint' if (p % S and p % QU == 0) else ('trip' if p % S or ln % S else 'straight')
        lg.put(BS(bar) + p, ln, [lh(m)], vel, grid=gr, **kw)

# ---------------- the theme ("rising water"): the hook's 3+2 quint cell as a melody, then a quarter-note-triplet fall ----------------
THEME = [(0, QU, 'F#4'), (3 * QU, QU, 'A4'), (4 * QU, QU, 'B4'), (Q, 4 * QU, 'C#5'), (2 * Q, QT, 'C#5'), (2 * Q + QT, QT, 'B4'), (2 * Q + 2 * QT, QT, 'A4')]
THEME2 = [(0, QU, 'F#4'), (3 * QU, QU, 'A4'), (4 * QU, QU, 'B4'), (Q, 4 * QU, 'C#5'), (2 * Q, 2 * Q, 'F#4')]
THEME_B = [(0, QU, 'F#4'), (3 * QU, QU, 'A4'), (4 * QU, QU, 'B4'), (Q, 4 * QU, 'D#5'), (2 * Q, QT, 'C#5'), (2 * Q + QT, QT, 'B4'), (2 * Q + 2 * QT, QT, 'B4')]
H = {}
MANUAL_BASS = {}
BASS_EXTRA = {}       # bar -> extra bass notes (units in bar) added after the automatic part

# bass statement of the hook (Schism-style: the bass owns it first)
BHOOK = [(0, QU, 'F#0'), (3 * QU, QU, 'F#0'), (4 * QU, QU, 'A0'), (Q, QU, 'F#0'), (Q + 3 * QU, QU, 'G#0'), (Q + 4 * QU, QU, 'A0'),
         (2 * Q, QT, 'A0'), (2 * Q + QT, QT, 'G#0'), (2 * Q + 2 * QT, QT, 'E1')]
BHOOK2 = BHOOK[:6] + [(2 * Q, Q, 'F#0'), (3 * Q, S, 'F#0'), (3 * Q + 2 * S, S, 'A0'), (3 * Q + 3 * S, S, 'B0')]
BHOOK3 = BHOOK[:6] + [(2 * Q, QT, 'B0'), (2 * Q + QT, QT, 'A0'), (2 * Q + 2 * QT, QT, 'E1')]

# ================= Intro 1-4: bass alone with toms (1-2), guitar joins (3-4) =================
MANUAL_BASS[INTRO] = BHOOK; MANUAL_BASS[INTRO + 1] = BHOOK2
H[INTRO] = [(0, 'F#5'), (8, 'A5'), (8 + 8 / 3, 'G#5'), (8 + 16 / 3, 'E5')]; H[INTRO + 1] = [(0, 'F#5')]
play(INTRO + 2, 'M1'); play(INTRO + 3, 'M4')
lead(INTRO + 2, THEME, vel=95)

# ================= Riff 5-12 =================
for k, nm in enumerate(['M1', 'M2', 'M3', 'M4', 'M1', 'M2', 'M3', 'M4b']): play(RIFF + k, nm)
lead(RIFF + 5, THEME2, vel=95); lead(RIFF + 7, [(2 * Q, Q, 'C#5'), (3 * Q, Q, 'G#4')], vel=95)
BLICK = [(3 * Q, S, 'F#0'), (3 * Q + S, S, 'G#0'), (3 * Q + 2 * S, S, 'A0'), (3 * Q + 3 * S, S, 'B0')]   # bass climbs in the M2 gap
for b in (RIFF + 1, RIFF + 5): BASS_EXTRA[b] = BLICK

# ================= Verses =================
for k, nm in enumerate(['VA', 'VB', 'VA2', 'VB', 'VA', 'VB', 'VA2', 'VC']): play(V1 + k, nm)
for k, nm in enumerate(['VAb', 'VBb', 'VA', 'VBb', 'VAb', 'VB', 'VA2', 'VCb']): play(V2 + k, nm)
L9 = [(2, 2, 'F#3'), (4, 2, 'F#3'), (6, 2, 'A3'), (8, 4, 'B3'), (12, 2, 'A3'), (14, 2, 'F#3'), (16, 4, 'A3'), (20, 2, 'B3'), (22, 8, 'F#3')]
L7a = [(2, 2, 'E3'), (4, 2, 'E3'), (6, 2, 'G#3'), (8, 4, 'B3'), (12, 2, 'A3'), (14, 2, 'G#3'), (16, 12, 'E3')]
L8 = [(2, 2, 'F#3'), (4, 2, 'A3'), (6, 2, 'A3'), (8, 4, 'B3'), (12, 2, 'C#4'), (14, 2, 'B3'), (16, 4, 'A3'), (20, 8, 'F#3')]
L7b = [(2, 2, 'F#3'), (4, 2, 'F#3'), (6, 2, 'B3'), (8, 4, 'D#4'), (12, 2, 'C#4'), (14, 2, 'B3'), (16, 12, 'C#4')]
def verse(b0, lines):
    for k, (rh, tx) in enumerate(zip([L9, L7a, L8, L7b], lines)): sing(b0 + 2 * k, rh, tx)
verse(V1, ['Nine long days of rain on the moun-tain', 'lake\'s at the lip of the wall', 'gates rus-ted shut in the dark-ness', 'town down be-low does-n\'t know'])
verse(V2, ['Ves-na has been keep-ing the wa-ter', 'thir-ty-one years on the dam', 'torch in her teeth on the lad-der', 'i-ron wheel and two old hands'])
# lead answers in the ringing 'B' bars of verse 2 (after each sung line has ended)
for b in (V2 + 1, V2 + 5): lead(b, [(2 * Q + 2 * S, S, 'G#4'), (2 * Q + 3 * S, S, 'B4'), (3 * Q, Q, 'E5')], vel=79)

# ================= Pre-choruses =================
def pre(b0, l1, l2):
    for k, nm in enumerate(['PA', 'PB', 'PC', 'PD']): play(b0 + k, nm, vel=(127, [63, 79, 95, 111][k]))
    sing(b0, [(0, QT, 'D#4'), (QT, QT, 'D#4'), (2 * QT, QT, 'E4'), (2 * Q, Q, 'F#4'), (3 * Q, 2 * Q, 'F#4')], l1, units=True)
    sing(b0 + 2, [(0, QT, 'B3'), (QT, QT, 'B3'), (2 * QT, QT, 'C#4'), (2 * Q, Q, 'E4'), (3 * Q, 2 * Q, 'E4')], l2, units=True)
pre(P1, 'Hear the con-crete groan', 'she won\'t let it go')
pre(P2, 'Wa-ter at her knees', 'turn the wheel and breathe')

# ================= Choruses =================
HA = [(0, 2, 'C#4'), (2, 2, 'E4'), (4, 2, 'F#4'), (6, 4, 'F#4'), (10, 10, 'E4')]
HB = [(0, 2, 'D#4'), (2, 2, 'D#4'), (4, 2, 'E4'), (6, 4, 'F#4'), (10, 12, 'F#4')]
HC = [(0, 2, 'C#4'), (2, 2, 'C#4'), (4, 2, 'E4'), (6, 2, 'F#4'), (8, 2, 'A4'), (10, 2, 'G#4'), (12, 12, 'F#4')]
HD = [(0, 2, 'F#4'), (2, 2, 'E4'), (4, 4, 'D#4'), (8, 4, 'C#4'), (12, 12, 'C#4')]
def chorus(b0, plan, lines, leadx=False):
    for k, nm in enumerate(plan): play(b0 + k, nm, ring=True)
    for k, (rh, tx) in enumerate(zip([HA, HB, HC, HD], lines)): sing(b0 + 2 * k, rh, tx)
    if leadx:
        lead(b0 + 3, [(2 * Q, Q, 'G#4'), (3 * Q, Q, 'F#4')], vel=95)
        lead(b0 + 7, [(2 * Q, 2 * Q, 'G#4')], vel=95)
chorus(C1, ['CA', 'CB', 'CC', 'CD', 'CA', 'CB', 'CC', 'CD'], ['O-pen the spill-way', 'let the ri-ver run', 'one hand on the i-ron wheel', 'till the mor-ning comes'])
chorus(C2, ['CAb', 'CBb', 'CC', 'CDb', 'CAb', 'CB', 'CC', 'CD'], ['O-pen the spill-way', 'let the ri-ver run', 'one hand on the i-ron wheel', 'save the sleep-ing town'])

# ================= Trade 53-60 (Schism-style): the hook split between bass and guitar, then the bass leads =================
# 53-54: bass has beats 1-2 (the quint cell), guitar answers with the triplet fall in beats 3-4
for k in range(2):
    MANUAL_BASS[TRADE + k] = BHOOK[:6]; play(TRADE + k, ['TR1', 'TR2'][k])
# 55-56: guitar has beats 1-2, the bass answers with its own triplet fall
play(TRADE + 2, 'TR3'); MANUAL_BASS[TRADE + 2] = [(2 * Q, QT, 'C#1'), (2 * Q + QT, QT, 'B0'), (2 * Q + 2 * QT, QT, 'A0')]
play(TRADE + 3, 'TR4'); MANUAL_BASS[TRADE + 3] = [(2 * Q, QT, 'B0'), (2 * Q + QT, QT, 'A0'), (2 * Q + 2 * QT, QT, 'E1')]
# 57-59: the bass leads a new line, displaced (starts on the 'e' of 1), the guitar only rings chords under its long notes
BL1 = [(S, S, 'F#0'), (2 * S, S, 'F#0'), (Q, QU, 'A0'), (Q + QU, QU, 'G#0'), (Q + 2 * QU, QU, 'F#0'), (Q + 3 * QU, 2 * QU, 'E1'), (2 * Q, 2 * Q, 'E1')]
BL2 = [(S, S, 'F#0'), (2 * S, S, 'F#0'), (Q, QU, 'A0'), (Q + QU, QU, 'B0'), (Q + 2 * QU, QU, 'C#1'), (Q + 3 * QU, 2 * QU, 'B0'), (2 * Q, 2 * Q, 'B0')]
BL3 = [(S, S, 'F#0'), (2 * S, S, 'F#0'), (Q, QU, 'A0'), (Q + QU, QU, 'B0'), (Q + 2 * QU, QU, 'C#1'), (Q + 3 * QU, 2 * QU, 'E1'), (2 * Q, 2 * Q, 'C#1')]
MANUAL_BASS[TRADE + 4] = BL1; play(TRADE + 4, 'TR5')
MANUAL_BASS[TRADE + 5] = BL2; play(TRADE + 5, 'TR6')
MANUAL_BASS[TRADE + 6] = BL3; play(TRADE + 6, 'TR7')
lead(TRADE + 5, [(2 * Q, Q, 'F#4'), (3 * Q, Q, 'D#4')], vel=79)
# 60: unison hook
play(TRADE + 7, 'TR8')
H[TRADE] = H[TRADE + 1] = [(0, 'F#5')]
H[TRADE + 4] = [(0, 'F#5'), (4, 'A5'), (8, 'E5')]; H[TRADE + 5] = [(0, 'F#5'), (4, 'A5'), (8, 'B5')]; H[TRADE + 6] = [(0, 'F#5'), (4, 'A5'), (8, 'C#5')]
H[TRADE + 2] = [(0, 'F#5'), (8, 'C#5'), (8 + 8 / 3, 'B5'), (8 + 16 / 3, 'A5')]; H[TRADE + 3] = [(0, 'F#5'), (8, 'B5'), (8 + 8 / 3, 'A5'), (8 + 16 / 3, 'E5')]

# ================= Breakdown 61-68 (half-time): half-note triplets, chant =================
for k, nm in enumerate(['BD1', 'BD2', 'BD3', 'BD4', 'BD1', 'BD2', 'BD3', 'BD8']): play(BRK + k, nm)
CH = [(0, 4, 'F#3'), (4, 4, 'A3'), (8, 8, 'F#3')]
sing(BRK + 2, CH, 'turn the wheel'); sing(BRK + 3, [(0, 4, 'G#3'), (4, 4, 'C#4'), (8, 8, 'C#4')], 'hold the wall')
sing(BRK + 4, CH, 'let it go'); sing(BRK + 5, [(0, 4, 'F#3'), (4, 4, 'B3'), (8, 8, 'B3')], 'let it go')
sing(BRK + 6, CH, 'turn the wheel'); sing(BRK + 7, [(0, 4, 'G#3'), (4, 4, 'C#4'), (8, 8, 'C#4')], 'let it go')

# ================= Final chorus 69-76 =================
chorus(CF, ['CA', 'CBb', 'CC', 'CDb', 'CAb', 'CB', 'CC', 'CD'], ['O-pen the spill-way', 'let the ri-ver run', 'fields are drowned, the town still stands', 'here\'s the mor-ning sun'], leadx=True)

# ================= Outro 77-80 =================
for k, nm in enumerate(['M1b', 'M3b', 'M1', 'END']): play(OUTRO + k, nm)
RING.add(OUTRO + 3)
lead(OUTRO, THEME, vel=111); lead(OUTRO + 1, THEME_B, vel=111); lead(OUTRO + 2, THEME2, vel=95); lead(OUTRO + 3, [(0, 4 * Q, 'F#4')], vel=95)

# ---------------- place the guitar, derive the harmony ----------------
EL = parse(PL)
place(rg, EL)
EVB = {}
for p, ln, c, bar, gr in EL: EVB.setdefault(bar, []).append((p, ln, c, gr))
cur = 'F#5'
for bar in range(1, NB + 1):
    if bar in H: cur = H[bar][-1][1]; continue
    row = [(0, cur)]
    for p, ln, c, gr in EVB.get(bar, []):
        if c == 'x': continue
        ch = CHORD[c]
        if c.isupper() or N(ROOT[ch]) % 12 not in [x % 12 for x in (N(ROOT[cur]), N(FIFTH[cur]))]:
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

# ---------------- bass: roots under accents and on-beat chugs, pushes into the guitar's rests ----------------
def sounding(tbs, t):
    out = []
    for tb in tbs:
        for e in tb.ev:
            if e['start'] <= t < e['start'] + e['length']:
                out += [tb.tuning[s_ - 1] + f for s_, f, typ in e['notes'] if typ != 'dead']
    return out
def rubs(m, t, tbs=None): return any((m - x) % 12 in (1, 11) for x in sounding(tbs or (vo, lg, rg), t))
gs = sorted([(p, p + ln) for p, ln, c, bar, gr in EL if c != 'x'])
def guitar_on(t): return any(a <= t < b for a, b in gs)
def bput(p, ln, m, v, gr=None):
    if gr is None: gr = 'quint' if (p % S and p % QU == 0) else ('trip' if (p % S or ln % S) else 'straight')
    ba.put(p, ln, [bh(m)], v, grid=gr)
for bar in range(1, NB + 1):
    b0 = BS(bar)
    if bar in MANUAL_BASS:
        for p, ln, m in MANUAL_BASS[bar]: bput(b0 + p, ln, m, 111)
        continue
    evs = EVB.get(bar, [])
    for p, ln, c, gr in evs:
        if c == 'x': continue
        if c.isupper() or (p - b0) % Q == 0:
            bput(p, ln, ROOT[CHORD[c]], 111 if c.isupper() else 95, gr)
    for p, ln, m in BASS_EXTRA.get(bar, []):
        if not any(e['start'] == b0 + p for e in ba.ev): bput(b0 + p, ln, m, 95)
    for p, ln, c, gr in evs:
        if c == 'x' or not c.isupper() or (p - b0) % Q: continue      # push only into accented hits that land on a beat
        if p == b0 and bar - 1 in MANUAL_BASS: continue
        beat = ((p - 1) // Q) * Q
        if beat in QB: step = QU
        elif beat in TB: continue
        else: step = S
        q = p - step
        if guitar_on(q) or any(e['start'] <= q < e['start'] + e['length'] for e in ba.ev): continue
        tgt = ROOT[CHORD[c]]; chq = chord_at(q)
        cands = APPROACH[tgt] + [FIFTH[chq], tgt]
        low = [x for t_ in (q, q + step - 1) for x in sounding((rg,), t_)]
        m = next((x for x in cands if N(x) % 12 in SCALE and not rubs(N(x), q) and (not low or min(low) - N(x) >= 5)), None)
        if m is None: continue
        bput(q, step, m, 95, 'quint' if step == QU else 'straight')

# ---------------- drums ----------------
K_, SN, SS, HAT, OHAT, RIDE, CRASH, CHINA, T1, T2, T3 = 36, 38, 37, 42, 46, 51, 49, 52, 48, 45, 41
DR = Drums(Q)
def dh(p, g, v):
    rel = p % Q
    gr = 'straight' if rel % S == 0 else ('quint' if rel % QU == 0 else 'trip')
    DR.hit(p, g, v, grid=gr)
def kit(bar, feel='full', cym=HAT, crash=False, eighths=True, fill=None, kick='acc'):
    b0 = BS(bar)
    for p, ln, c, gr in EVB.get(bar, []):
        if c == 'x': continue
        if kick == 'all' or c.isupper() or (p - b0) % Q == 0: dh(p, K_, 111)
    for p in ([Q, 3 * Q] if feel != 'half' else [2 * Q]): dh(b0 + p, SN, 111)
    for beat in range(4):
        bb = b0 + beat * Q
        if fill and beat == 3: continue
        dh(bb, cym, 95 if beat % 2 == 0 else 79)
        if eighths and bb not in QB and bb not in TB: dh(bb + 2 * S, cym, 63)
    if fill:
        bb = b0 + 3 * Q
        if bb in QB:
            for i, g in enumerate(fill): dh(bb + i * QU, g, 95 + 16 * (i >= 3))
        elif bb in TB:
            pass
        else:
            for i, g in enumerate(fill[1:]): dh(bb + i * S, g, 95 + 16 * (i >= 2))
    if crash: dh(b0, CRASH, 127)

for k in range(2):           # intro: bass alone with floor tom pulse and side-stick
    b0 = BS(INTRO + k)
    for beat in range(4): dh(b0 + beat * Q, T3, 79 if beat % 2 == 0 else 63)
    dh(b0 + Q, SS, 79); dh(b0 + 3 * Q, SS, 79)
    if k == 1:
        for i in range(4): dh(b0 + 3 * Q + i * S, [SN, SN, T1, T2][i], 95 + 8 * i)
kit(INTRO + 2, crash=True, cym=RIDE); kit(INTRO + 3, cym=RIDE)
for k in range(8): kit(RIFF + k, crash=(k % 4 == 0), cym=CHINA if k % 4 == 3 else HAT, fill=[SN, T1, T1, T2, T3] if k == 7 else None)
for base in (V1, V2):
    for k in range(8): kit(base + k, crash=(k == 0), cym=HAT if base == V1 else RIDE, eighths=(k % 2 == 1 or base == V2))
for base in (P1, P2):
    for k in range(4):
        b0 = BS(base + k)
        for p, ln, c, gr in EVB.get(base + k, []): dh(p, K_, 79 + 16 * min(k, 2))
        dh(b0 + Q, SN, 95); dh(b0 + 3 * Q, SN, 95)
        for beat in range(4): dh(b0 + beat * Q, RIDE, 79)
        if k == 3:
            dh(b0, CRASH, 111)
            for i in range(3): dh(b0 + 3 * Q + i * 140, SN, 95 + 16 * i)
for base in (C1, C2, CF):
    for k in range(8): kit(base + k, cym=CHINA if k % 2 == 0 else RIDE, crash=(k in (0, 4)), fill=[T1, T1, T2, T2, T3] if k == 7 else None)
for k in range(4):            # trade 53-56: kick doubles whoever leads, toms answer
    b0 = BS(TRADE + k)
    for p, ln, m in MANUAL_BASS[TRADE + k]: dh(b0 + p, K_, 95)
    for p, ln, c, gr in EVB.get(TRADE + k, []): dh(p, K_, 111)
    for beat in range(4): dh(b0 + beat * Q, HAT, 79)
    dh(b0 + Q, SS, 95); dh(b0 + 3 * Q, SN, 111)
    if k == 0: dh(b0, CRASH, 111)
for k in range(4, 7):         # bass leads: ride + kick with the bass, snare on 3 (half-time feel under the line)
    b0 = BS(TRADE + k)
    for p, ln, m in MANUAL_BASS[TRADE + k]: dh(b0 + p, K_, 95)
    dh(b0 + 2 * Q, SN, 111)
    for beat in range(4): dh(b0 + beat * Q, RIDE, 95 if beat % 2 == 0 else 79)
    if k == 4: dh(b0, CRASH, 111)
kit(TRADE + 7, crash=True, cym=CHINA, fill=[SN, SN, T1, T2, T3])
for k in range(8):
    b0 = BS(BRK + k)
    kit(BRK + k, 'half', cym=CHINA, crash=(k in (0, 4)), eighths=False, fill=[SN, SN, T1, T2, T3] if k == 7 else None)
for k in range(3): kit(OUTRO + k, crash=(k == 0), cym=CHINA)
dh(BS(OUTRO + 3), [K_, CRASH, CHINA], 127)

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Spillway', TEMPO,
      [(rg, 30, 0, False, 0), (lg, 29, 1, False, 0), (ba, 34, 2, False, 0), (vo, 53, 3, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(4, V.text()),
      extra_cfg=dict(bass_track=3, rhythm_tracks=[1], drum_track=5, vocal=True))
print(SEC, 'syllables', V.count)
