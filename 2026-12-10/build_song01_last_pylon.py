"""Song 01 (2026-12-10): 'The Last Pylon' - groove metal / thrash-groove bounce.
A Phrygian dominant (A Bb C# D E F G; I - bII is the home move, the C# is the major 3rd, Bb-C# the augmented 2nd).
A standard 6-string guitars (A D G C E A, high->low [57,52,48,43,38,33]); 4-string A standard bass (A D G C = [36,31,26,21]).
120 BPM, 4/4 throughout, 92 bars = 3:04.0.
Story: a solar storm burns the sky green and red and blacks out the city; one line is left standing on the ridge and a
line worker climbs the last pylon, through wind and ice, to tie the line back in and throw the switch.
Engine: mix06 units (beat = 420; straight 16th = 105; 8th triplet = 140).
Riff strings: four 4-character groups per bar. A normal group is four 16ths; a group starting with '3' is one beat of
8th-note triplets (three chars follow). Upper case = accented, ringing power chord / dyad; lower case = palm-muted chug;
'x' = dead scratch; '-' = hold the previous note (also across the barline); '.' = rest."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from theory import chord_pcs

TEMPO = 120
SCALE = [9, 10, 1, 2, 4, 5, 7]               # A Bb C# D E F G
GTR = [57, 52, 48, 43, 38, 33]               # A standard, high to low (A3 E3 C3 G2 D2 A1)
BASS = [36, 31, 26, 21]                      # 4-string A standard (C2 G1 D1 A0)
STD = [64, 59, 55, 50, 45, 40]
Q, S, ET = 420, 105, 140
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '01_The_Last_Pylon_groove-metal_A-phrygian-dominant_A-std.gp5')
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro: the sky catches fire', 4)                 # 1
sec('Pylon riff', 4)                                  # 5
sec('Verse 1 (blackout)', 8)                          # 9
sec('Pre-chorus 1 (hands on the steel)', 4)           # 17
sec('Chorus 1', 8)                                    # 21
sec('Pylon riff 2', 4)                                # 29
sec('Verse 2 (the last line)', 8)                     # 33
sec('Pre-chorus 2 (ice on the bolts)', 4)             # 41
sec('Chorus 2', 8)                                    # 45
sec('Trade: storm talk (bass leads)', 12)             # 53
sec('Breakdown (half-time): ground the storm', 8)     # 65
sec('Solo over the pylon riff', 8)                    # 73
sec('Final chorus (the city comes back)', 8)          # 81
sec('Outro', 4)                                       # 89
NB = len(gpcore.BARS); assert NB == 92
INTRO, RIFF, V1, P1, C1, RIFF2, V2, P2, C2, TRADE, BRK, SOLO, CF, OUTRO = SEC.values()

rl = TrackBuilder(GTR, 'Rhythm Guitar L (A std)')
rr = TrackBuilder(GTR, 'Rhythm Guitar R (harmony)')
lg = TrackBuilder(GTR, 'Lead Guitar (A std)')
ba = TrackBuilder(BASS, 'Bass (4-str A std)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 2); lh = Hand(lg, 0, 20, 12)
V = Voice(vo, Hand(vo, 0, 14, 4))

# ---------------- shapes (every note is in A Phrygian dominant; no open C string, no C#5/E5/F5 power chords) ----------
L_SH = {'A': rl.shape(['x', 'x', 'x', 2, 2, 0]),        # A1 E2 A2
        'B': rl.shape(['x', 'x', 'x', 3, 3, 1]),        # Bb1 F2 Bb2
        'D': rl.shape(['x', 'x', 2, 2, 0, 'x']),        # D2 A2 D3
        'G': rl.shape(['x', 'x', 7, 7, 5, 'x']),        # G2 D3 G3
        'E': rl.shape(['x', 'x', 'x', 3, 2, 'x']),      # E2 Bb2 (tritone: the storm)
        'C': rl.shape(['x', 'x', 'x', 2, 2, 4]),        # C#2 E2 A2 (A/C#)
        'a': rl.shape(['x', 'x', 'x', 'x', 'x', 0]), 'b': rl.shape(['x', 'x', 'x', 'x', 'x', 1]),
        'd': rl.shape(['x', 'x', 'x', 'x', 0, 'x']), 'g': rl.shape(['x', 'x', 'x', 'x', 5, 'x']),
        'e': rl.shape(['x', 'x', 'x', 'x', 2, 'x'])}
# Guitar R: the same chugs, but every accent is a dyad in diatonic 3rds (Phrygian-dominant colour: A-C#, Bb-D, D-F ...)
R_SH = dict(L_SH)
R_SH.update({'A': rr.shape(['x', 'x', 1, 2, 'x', 'x']),     # A2 C#3
             'B': rr.shape(['x', 'x', 2, 3, 'x', 'x']),     # Bb2 D3
             'D': rr.shape(['x', 1, 2, 'x', 'x', 'x']),     # D3 F3
             'G': rr.shape(['x', 'x', 'x', 3, 5, 'x']),     # G2 Bb2
             'E': rr.shape(['x', 3, 4, 'x', 'x', 'x']),     # E3 G3
             'C': rr.shape(['x', 0, 1, 'x', 'x', 'x'])})    # C#3 E3
CHORD = {'A': 'A', 'C': 'A', 'a': 'A', 'B': 'Bb', 'b': 'Bb', 'D': 'Dm', 'd': 'Dm', 'G': 'Gm', 'g': 'Gm', 'E': 'Edim', 'e': 'Edim'}
ROOT = {'A': 21, 'Bb': 22, 'Dm': 26, 'Gm': 31, 'Edim': 28}          # bass roots (A0 Bb0 D1 G1 E1)
FIFTH = {'A': 28, 'Bb': 29, 'Dm': 21, 'Gm': 26, 'Edim': 22}
APPROACH = {21: [22], 22: [21], 26: [25, 28], 31: [29], 28: [26, 29]}   # Bb0->A0 is the Phrygian push

# ---------------- riff library ----------------
R = {
 # pylon riff, pass 1 (A B A C): the theme's hits (A, Bb on the 'a' of 1, C# on the 'a' of 2, D on 3, A early on the '&' of 4)
 'M1': 'A-aB --.C D-aa .aA-', 'M2': '--.a a.aa B-.a 3aaa', 'M3': 'A-a. aB-C D-.a a.A-', 'M4': 'G-.g -.G- E-.e 3eeE',
 # pass 2: hit / chug / rest slots rotated, accents moved
 'M5': 'A-aa B-.a D-.a .aA-', 'M6': '--aB -.aa a.B- 3aaa', 'M7': 'A.aB --aC D-a. aaA-', 'M8': 'G-.G -.g- E-.E 3eeE',
 'END': 'A--- ---- ---- ----',
 # verse: space, plain quarters, one displaced Bb accent, triplet gallop at the end of the pair
 'V1': 'A... a... a.aB ----', 'V2': '---- a... D... 3aaa', 'V3': 'A... .a.a a... B-.b', 'V4': '---. E... e.e. 3eeE',
 'V1b': 'A..a ..a. a.aB ----', 'V3b': 'A... a.a. .aa. B-.b', 'V4b': '---. E... e.e. 3eee',
 # pre-chorus: eighth chugs, every chord change arrives early on the '&' of 4 (RRG L12) and the bar 1 is skipped
 'P1': 'g.g. g.g. g.g. g.B-', 'P2': '--b. b.b. b.b. b.D-', 'P3': '--d. d.d. d.d. d.E-', 'P4': '--.. 3eee 3eeE 3EEE',
 # chorus: ringing chords that follow the sung hook (A - Bb - A/C# - Dm - A/C# - A)
 'C1': 'A--B ---C D--- C-A-', 'C2': '---- --.a a.aa a.G-', 'C3': '---- ---- G-.g E---', 'C4': '--.e e.E. A-.a 3aaa',
 'C6': '---- --.a a.aa a.D-', 'C7': '---- ---. B--- ----', 'C8': '--.b b.b. b.bb 3bbB',
 'C2b': '---- -.a. aa.a a.G-', 'C4b': '--.e .eE. A-a. 3aaa', 'C8b': '--.b b.bb .bb. 3bbB',
 # intro
 'I2': '---- ---- ---- E---', 'I4': '---- ---- 3eee 3eeE',
 # breakdown (half-time): long hits, slow permutations, a Bb on the 'a' of 3 that hangs over beat 4
 'BD1': 'A--- --.a a--B ----', 'BD2': '--.. a.a. A--- 3aaa', 'BD3': 'A--- --.a a.aB ---.', 'BD4': 'E--- --.e e--. 3EEE',
 'BD5': 'A--- -.a. a--B ----', 'BD6': '--.a .a.a A--- 3aaa', 'BD7': 'A--- --.a .aaB ---.', 'BD8': 'E--- --.. 3eee 3EEE',
 # trade: guitar answers in the bass's rests, then leads; unison 8th-triplet gallop to finish
 'T57': '..A. ..C. .... ....', 'T58': '..a. B-.. D-.. ....', 'T59': 'A-.. a... x... ....', 'T60': '..B- .... ..x. ....',
 'T61': 'A-.B --.C D-.. ..A-', 'T62': '--.a a.aa B-.. 3aaa', 'T63': '3aaB 3aaB 3aaD 3aaD', 'T64': '3ggG 3ggG 3eeE 3EEE',
}

PL, PR = {}, {}          # bar -> riff name for guitar L / R (None = rest)
VEL = {}                 # bar -> (accent vel, chug vel)
def play(bar, name, r=True, vel=(127, 95)):
    PL[bar] = name; PR[bar] = name if r else None; VEL[bar] = vel

def parse(plan, sh):
    """global parse of one guitar track: returns events (pos_units, len_units, char, bar) and the set of triplet beats"""
    ev, trip = [], set()
    for bar in range(1, NB + 1):
        name = plan.get(bar)
        if not name: continue
        groups = R[name].split(' '); assert len(groups) == 4 and all(len(g) == 4 for g in groups), name
        for b, g in enumerate(groups):
            base = BS(bar) + b * Q
            if g[0] == '3':
                trip.add(base); cells = [(base + k * ET, ET, c) for k, c in enumerate(g[1:])]
            else:
                cells = [(base + k * S, S, c) for k, c in enumerate(g)]
            for p, ln, c in cells:
                if c == '.': continue
                if c == '-':
                    if ev and ev[-1][0] + ev[-1][1] == p: ev[-1][1] += ln
                    continue
                ev.append([p, ln, c, bar])
    return ev, trip

def place_guitar(tb, ev, sh, ring_bars):
    for p, ln, c, bar in ev:
        av, cv = VEL[bar]
        if c == 'x':
            tb.put(p, ln, [(s_, f, 'dead') for s_, f, _ in sh['a']], 63); continue
        acc = c.isupper()
        e = tb.put(p, ln, sh[c], av if acc else cv, palm=not acc, accent=acc and av >= 127,
                   ring=acc and bar in ring_bars)
        if acc and tb is rl: e['text'] = {'A': 'A5', 'B': 'Bb5', 'D': 'D5', 'G': 'G5', 'E': 'Edim', 'C': 'A/C#'}[c]

# ---------------- the theme ("the climb"): A Bb C# D C# A, accents displaced onto the 'a' of 1 and 2 ----------------
# slots: A on 1 (dotted 8th), Bb on the 'a' of 1 tied over beat 2, C# on the 'a' of 2, D on 3, C# on 4, A early on the '&' of 4
THEME = [(0, 3, 'A3'), (3, 4, 'Bb3'), (7, 1, 'C#4'), (8, 4, 'D4'), (12, 2, 'C#4'), (14, 6, 'A3')]
def up(toks, n=12): return [(p, ln, N(m) + n) for p, ln, m in toks]
def lead(bar, toks, vel=111, **kw):
    """toks: (pos, len, pitch) with pos/len in 16th slots, or a string 'bt k' pos for 8th triplets ('12t1')"""
    for p, ln, m in toks:
        lg.put(BS(bar) + U(p), U(ln), [lh(m)], vel, **kw)
def U(x):
    if isinstance(x, str):
        if 't' in x:
            a, k = x.split('t'); return int(a or 0) * S + int(k) * ET if a else int(k) * ET
        return int(x) * S
    return int(round(x * S))
def sing(bar, toks, text):
    V.sing([(BS(bar) + U(p), U(ln), m) for p, ln, m in toks], text)

H = {}
MANUAL_BASS = {}         # bar -> list of (pos, len, pitch)

# ================= Intro 1-4: lead states the theme over ringing chords; toms = the storm =================
for k, nm in enumerate(['C1', 'I2', 'C1', 'I4']):
    play(INTRO + k, nm, r=(k >= 2), vel=(111, 79))
lead(INTRO, up(THEME, 12), vel=111)
lead(INTRO + 1, [(4, 4, 'A4'), (8, 2, 'G4'), (10, 2, 'E4'), (12, 4, 'Bb4')], vel=95)
lead(INTRO + 2, up(THEME, 12), vel=111)
lead(INTRO + 3, [(4, 4, 'A4'), ('8t0', 't1', 'C#5'), ('8t1', 't1', 'D5'), ('8t2', 't1', 'E5'),
                 ('12t0', 't1', 'E5'), ('12t1', 't1', 'D5'), ('12t2', 't1', 'Bb4')], vel=111)

# ================= Pylon riff 5-8 =================
for k, nm in enumerate(['M1', 'M2', 'M3', 'M4']): play(RIFF + k, nm)

# ================= Verses =================
for k, nm in enumerate(['V1', 'V2', 'V3', 'V4', 'V1b', 'V2', 'V3b', 'V4b']): play(V1 + k, nm, r=(k >= 4))
for k, nm in enumerate(['V1b', 'V2', 'V3', 'V4', 'V1', 'V2', 'V3b', 'V4b']): play(V2 + k, nm)
VA = [(2, 2, 'E3'), (4, 1, 'E3'), (5, 3, 'G3'), (8, 1, 'E3'), (9, 2, 'A3'), (12, 1, 'F3'), (13, 7, 'D3')]
VB = [(2, 2, 'E3'), (4, 1, 'C#3'), (5, 3, 'E3'), (8, 1, 'G3'), (9, 2, 'A3'), (11, 1, 'G3'), (12, 7, 'D3')]
VC = [(2, 1, 'E3'), (3, 1, 'E3'), (4, 3, 'G3'), (7, 1, 'E3'), (8, 2, 'A3'), (10, 1, 'G3'), (12, 8, 'D3')]
VD = [(2, 1, 'C#3'), (3, 1, 'E3'), (4, 2, 'E3'), (6, 2, 'G3'), (8, 2, 'A3'), (10, 2, 'G3'), (12, 6, 'D3')]
sing(V1, VA, 'Sun threw fire a-cross the sky')
sing(V1 + 2, VB, 'green and red the hea-vens burn')
sing(V1 + 4, VC, 'ev-ery wire went dead to-night')
sing(V1 + 6, VD, 'and a mil-lion win-dows black')
sing(V2, VC, 'com-pass spin-ning on the dash')
sing(V2 + 2, VB, 'ra-dios hiss, the si-rens cry')
sing(V2 + 4, VA, 'one line stand-ing on the ridge')
sing(V2 + 6, VD, 'py-lon for-ty, cold and high')

# ================= Pre-choruses: crescendo (chug velocity rises bar by bar, RRG L15) =================
PRE_A = [(0, 2, 'G3'), (2, 2, 'G3'), (4, 2, 'Bb3'), (6, 4, 'D4'), (10, 2, 'Bb3'), (12, 2, 'G3'), (14, 6, 'D4')]
PRE_B = [(0, 2, 'A3'), (2, 2, 'A3'), (4, 2, 'F3'), (6, 4, 'A3'), (10, 2, 'F3'), (12, 2, 'D3'), (14, 10, 'E3')]
for b0, la, lb in ((P1, 'Hands on the steel, it\'s hum-ming', 'climb through the wind, don\'t look down'),
                   (P2, 'Ice on the bolts, I\'m bleed-ing', 'one more rung, then one more rung')):
    for k, nm in enumerate(['P1', 'P2', 'P3', 'P4']):
        play(b0 + k, nm, vel=(127, [63, 79, 95, 111][k]))
    sing(b0, PRE_A, la); sing(b0 + 2, PRE_B, lb)

# ================= Choruses: the theme is the sung hook =================
CL3 = [(0, 2, 'D4'), (2, 2, 'D4'), (4, 2, 'Bb3'), (6, 4, 'D4'), (10, 2, 'Bb3'), (12, 8, 'Bb3')]
CL7 = [(0, 2, 'A3'), (2, 2, 'A3'), (4, 4, 'D4'), (8, 2, 'D4'), (10, 2, 'D4'), (12, 8, 'F4')]
RING = set()
def chorus(b0, plan, l3, l7, leadx=False):
    for k, nm in enumerate(plan):
        play(b0 + k, nm); RING.add(b0 + k)
    sing(b0, THEME, 'Bring back the light a-gain'); sing(b0 + 2, CL3, l3)
    sing(b0 + 4, THEME, 'bring back the light a-gain'); sing(b0 + 6, CL7, l7)
    if leadx:
        for b in (b0, b0 + 4): lead(b, up(THEME, 12), vel=95)
        lead(b0 + 2, up(CL3, 12), vel=95); lead(b0 + 6, up(CL7, 12)[:-1] + [(12, 8, N('D5'))], vel=95)
for k in range(4): RING.add(INTRO + k)
chorus(C1, ['C1', 'C2', 'C3', 'C4', 'C1', 'C6', 'C7', 'C8'], 'up through the burn-ing green', 'tie the line, throw the switch')
for k, nm in enumerate(['M5', 'M6', 'M7', 'M8']): play(RIFF2 + k, nm)
chorus(C2, ['C1', 'C2b', 'C3', 'C4b', 'C1', 'C6', 'C7', 'C8b'], 'sparks run down both my arms', 'hold the steel, close the switch')

# ================= Trade 53-64: bass leads (theme displaced, RRG L19), guitar answers in its rests, then swaps =================
BT = [(0, 2, 'A1'), (3, 3, 'Bb1'), (7, 1, 'C#2'), (8, 4, 'D2'), (12, 2, 'C#2'), (14, 2, 'A1')]
BL = [(0, 2, 'A0'), (3, 1, 'A0'), (6, 2, 'E1'), (10, 1, 'E1'), (11, 1, 'F1'), (12, 2, 'E1'), (14, 2, 'Bb1')]
H_BT = [(0, 'A'), (3, 'Bb'), (7, 'A'), (8, 'Dm'), (12, 'A')]
MANUAL_BASS[TRADE] = BT; H[TRADE] = H_BT
MANUAL_BASS[TRADE + 1] = BL; H[TRADE + 1] = [(0, 'A'), (14, 'Bb')]
# the theme pushed one beat late (starts on beat 2) and spilling over the barline
MANUAL_BASS[TRADE + 2] = [(4, 2, 'A1'), (7, 3, 'Bb1'), (11, 1, 'C#2'), (12, 4, 'D2')]
H[TRADE + 2] = [(0, 'A'), (7, 'Bb'), (11, 'A'), (12, 'Dm')]
MANUAL_BASS[TRADE + 3] = [(0, 2, 'C#2'), (2, 2, 'A1'), (4, 2, 'A0'), (7, 1, 'A0'), (8, 3, 'E1'), (11, 1, 'F1'),
                          ('12t0', 't1', 'G1'), ('12t1', 't1', 'Bb1'), ('12t2', 't1', 'Bb1')]
H[TRADE + 3] = [(0, 'A'), (12, 'Gm')]
# 57-60: the bass repeats its riff (varied) and the guitar answers only in its gaps
MANUAL_BASS[TRADE + 4] = BT
MANUAL_BASS[TRADE + 5] = [(0, 2, 'A0'), (6, 2, 'F1'), (10, 1, 'E1'), (11, 1, 'F1'), (12, 2, 'E1'), (14, 2, 'Bb1')]
# theme now starting on the '&' of 1
MANUAL_BASS[TRADE + 6] = [(2, 2, 'A1'), (5, 3, 'Bb1'), (9, 1, 'C#2'), (10, 4, 'D2'), (14, 2, 'C#2')]
MANUAL_BASS[TRADE + 7] = [(0, 2, 'A1'), (4, 2, 'A0'), (6, 2, 'Bb0'), (8, 2, 'A0'), (10, 1, 'E1'), (11, 1, 'F1'),
                          ('12t0', 't1', 'E1'), ('12t1', 't1', 'F1'), ('12t2', 't1', 'E1')]
for k, nm in enumerate(['T57', 'T58', 'T59', 'T60']): play(TRADE + 4 + k, nm, r=False)
H_T = {TRADE + 4: H_BT, TRADE + 5: [(0, 'A'), (4, 'Bb'), (8, 'Dm'), (12, 'Edim'), (14, 'Bb')],
       TRADE + 6: [(0, 'A'), (5, 'Bb'), (9, 'A'), (10, 'Dm'), (14, 'A')],
       TRADE + 7: [(0, 'A'), (2, 'Bb'), (4, 'A'), (6, 'Bb'), (7, 'A'), (8, 'A'), (12, 'Edim')]}
# 61-64: the guitar leads with the theme, the bass answers in the guitar's rests; then both gallop in unison
for k, nm in enumerate(['T61', 'T62', 'T63', 'T64']): play(TRADE + 8 + k, nm)
MANUAL_BASS[TRADE + 8] = [(2, 1, 'A0'), (6, 1, 'Bb0'), (10, 1, 'F1'), (11, 1, 'E1'), (12, 1, 'D1'), (13, 1, 'Bb0')]
MANUAL_BASS[TRADE + 9] = [(2, 1, 'E1'), (5, 1, 'Bb0'), (10, 1, 'F1'), (11, 1, 'Bb0'), ('12t0', 't2', 'A0'), ('12t2', 't1', 'E1')]
MANUAL_BASS[TRADE + 10] = [(f'{b * 4}t{k}', 't1', ['A0', 'A0', 'Bb0', 'A0', 'A0', 'Bb0', 'A0', 'A0', 'D1', 'A0', 'A0', 'D1'][b * 3 + k])
                           for b in range(4) for k in range(3)]
MANUAL_BASS[TRADE + 11] = [(f'{b * 4}t{k}', 't1', ['G1', 'G1', 'G1', 'G1', 'G1', 'G1', 'E1', 'E1', 'E1', 'E1', 'E1', 'E1'][b * 3 + k])
                           for b in range(4) for k in range(3)]

# ================= Breakdown 65-72 (half-time): chant =================
for k in range(8): play(BRK + k, f'BD{k + 1}')
sing(BRK, [(0, 6, 'A3'), (7, 1, 'A3'), (11, 5, 'Bb3')], 'Ground the storm')
sing(BRK + 2, [(0, 6, 'C#4'), (7, 1, 'C#4'), (11, 4, 'D4')], 'hold the line')
sing(BRK + 4, [(0, 5, 'A3'), (7, 1, 'A3'), (11, 5, 'Bb3')], 'ground the storm')
sing(BRK + 6, [(0, 6, 'E4'), (7, 1, 'E4'), (11, 4, 'D4')], 'bring it home')

# ================= Solo 73-80 over the pylon riff (theme developed; chord tones on the hits) =================
SOLO_PLAN = ['M1', 'M6', 'M3', 'M8', 'M5', 'M2', 'M7', 'M4']
SOLO_L = [
 up(THEME, 12)[:-1] + [(14, 2, N('A4'))],
 [(0, 3, 'E5'), (3, 3, 'D5'), (6, 4, 'C#5'), (10, 2, 'D5'), ('12t0', 't1', 'E5'), ('12t1', 't1', 'C#5'), ('12t2', 't1', 'A4')],
 [(0, 2, 'C#5'), (2, 3, 'E5'), (5, 2, 'F5'), (7, 1, 'E5'), (8, 4, 'F5'), (12, 2, 'E5'), (14, 2, 'C#5')],
 [(0, 4, 'D5'), (4, 2, 'Bb4'), (6, 2, 'G4'), (8, 2, 'Bb4'), (10, 2, 'E5'), ('12t0', 't1', 'E5'), ('12t1', 't1', 'C#5'), ('12t2', 't1', 'Bb4')],
 [(0, 4, 'C#5'), (4, 3, 'D5'), (7, 1, 'C#5'), (8, 2, 'A4'), (10, 2, 'D5'), (12, 2, 'F5'), (14, 2, 'E5')],
 [(0, 4, 'E5'), (4, 2, 'C#5'), (6, 2, 'A4'), (8, 3, 'Bb4'), (11, 1, 'C#5'), ('12t0', 't1', 'E5'), ('12t1', 't1', 'D5'), ('12t2', 't1', 'C#5')],
 [(0, 3, 'A4'), (3, 3, 'Bb4'), (6, 2, 'C#5'), (8, 2, 'D5'), (10, 2, 'F5'), (12, 2, 'D5'), (14, 2, 'E5')],
 [(0, 3, 'G4'), (3, 3, 'Bb4'), (6, 2, 'D5'), (8, 4, 'E5'), ('12t0', 't1', 'Bb4'), ('12t1', 't1', 'C#5'), ('12t2', 't1', 'E5')],
]
for k, nm in enumerate(SOLO_PLAN):
    play(SOLO + k, nm); lead(SOLO + k, SOLO_L[k])

chorus(CF, ['C1', 'C2', 'C3', 'C4b', 'C1', 'C6', 'C7', 'C8'], 'ri-ver lights, then the town', 'street by street, it comes on', leadx=True)

# ================= Outro 89-92 =================
for k, nm in enumerate(['M1', 'M2', 'M1', 'END']): play(OUTRO + k, nm)
RING.add(OUTRO + 3)
lead(OUTRO, up(THEME, 12))
sing(OUTRO + 2, THEME, 'bring back the light a-gain')
lead(OUTRO + 3, [(0, 16, 'C#5')], vel=95)

# ---------------- place the guitars, derive the harmony ----------------
EL, TRIP = parse(PL, L_SH)
ER, _ = parse(PR, R_SH)
place_guitar(rl, EL, L_SH, RING); place_guitar(rr, ER, R_SH, RING)
cur = 'A'
EVB = {}
for p, ln, c, bar in EL: EVB.setdefault(bar, []).append((p, ln, c))
for bar in range(1, NB + 1):
    if bar in H and bar not in PL: continue
    row = [(0, cur)]
    for p, ln, c in EVB.get(bar, []):
        if c == 'x': continue
        ch = CHORD[c]
        if c.isupper() or (ROOT[ch] % 12) not in chord_pcs(cur):
            if ch != cur: row.append(((p - BS(bar)) / S, ch)); cur = ch
    out = []
    for s_, ch in row:
        if out and out[-1][0] == s_: out[-1] = (s_, ch)
        elif not out or out[-1][1] != ch: out.append((s_, ch))
    if bar in H_T: out = H_T[bar]
    H[bar] = out
    cur = H[bar][-1][1]

def chord_at(t):
    bar = t // (16 * S) + 1; o = (t - BS(bar)) / S; ch = H[bar][0][1]
    for s_, c in H[bar]:
        if s_ <= o + 1e-6: ch = c
    return ch

# ---------------- bass: roots under the accents, pushes into the guitar's rests ----------------
def sounding(tbs, t):
    out = []
    for tb in tbs:
        for e in tb.ev:
            if e['start'] <= t < e['start'] + e['length']:
                out += [tb.tuning[s_ - 1] + f for s_, f, typ in e['notes'] if typ != 'dead']
    return out
def rubs(m, t, tbs=(vo, lg)):
    return any((m - x) % 12 in (1, 11) for x in sounding(tbs, t))
gs = sorted([(p, p + ln) for p, ln, c, bar in EL if c != 'x'])
def guitar_on(t): return any(a <= t < b for a, b in gs)
for bar in range(1, NB + 1):
    b0 = BS(bar)
    if bar in MANUAL_BASS:
        for p, ln, m in MANUAL_BASS[bar]: ba.put(b0 + U(p), U(ln), [bh(m)], 111)
        continue
    evs = EVB.get(bar, [])
    for p, ln, c in evs:
        if c == 'x': continue
        if c.isupper() or (p - b0) % Q == 0:
            ba.put(p, ln, [bh(ROOT[CHORD[c]])], 111 if c.isupper() else 95)
    # pushes: last 16th (or triplet) of a guitar rest that leads into an accent or a downbeat hit
    nxt_all = sorted([e for e in EL if b0 <= e[0] < b0 + 16 * S + 1] , key=lambda e: e[0])
    for i, (p, ln, c, _) in enumerate(nxt_all):
        if c == 'x': continue
        if not (c.isupper() or (p - b0) % Q == 0): continue
        if p == b0 and bar > 1 and guitar_on(p - 1): continue
        beat = p - ((p - 1) % Q) - 1 if False else ((p - 1) // Q) * Q
        step = ET if beat in TRIP else S
        q = p - step
        if q < 0 or guitar_on(q) or any(e['start'] == q for e in ba.ev): continue
        tgt = ROOT[CHORD[c]]; chq = chord_at(q)
        if (q - BS(q // (16 * S) + 1)) % Q == 0:
            cands = [ROOT[chq], FIFTH[chq]]
        else:
            cands = APPROACH[tgt] + [FIFTH[chq], tgt]
        m = next((x for x in cands if not rubs(x, q)), None)
        if m is None: continue
        ba.put(q, step, [bh(m)], 95)
        # long rest: add a short root/5th pickup at the start of the rest
        r0 = q
        while r0 - S >= 0 and not guitar_on(r0 - S) and (q - r0) < 3 * S: r0 -= S
        if q - r0 >= 2 * S and bar % 2 == 0:
            m2 = ROOT[chord_at(r0)] if (r0 - BS(bar)) % Q == 0 else FIFTH[chord_at(r0)]
            if not rubs(m2, r0): ba.put(r0, q - r0, [bh(m2)], 95)

# ---------------- drums ----------------
K_, SN, SS, HAT, OHAT, RIDE, CRASH, CHINA, T1, T2, T3 = 36, 38, 37, 42, 46, 51, 49, 52, 48, 45, 41
DR = Drums(Q)
def kit(bar, feel='full', cym=HAT, crash=False, eighths=True, fill=None, kick_all=True):
    b0 = BS(bar)
    att = [(p - b0, c) for p, ln, c in EVB.get(bar, []) if c != 'x']
    kicks = set(p for p, c in att if kick_all or c.isupper() or p % Q == 0)
    if bar in MANUAL_BASS and not att:
        kicks = set(U(p) for p, ln, m in MANUAL_BASS[bar] if U(p) % Q == 0)
    for k in kicks: DR.hit(b0 + k, K_, 111)
    sn = [Q, 3 * Q] if feel != 'half' else [2 * Q]
    for p in sn: DR.hit(b0 + p, SN, 111)
    for beat in range(4):
        trip = (b0 + beat * Q) in TRIP
        DR.hit(b0 + beat * Q, cym, 95 if beat % 2 == 0 else 79)
        if eighths and not trip: DR.hit(b0 + beat * Q + 2 * S, cym, 63)
        if trip and fill:
            for i, g in enumerate(fill): DR.hit(b0 + beat * Q + i * ET, g, 95 + 16 * (i == 2))
    if crash: DR.hit(b0, CRASH, 127)

for k in range(4):                     # intro: floor-tom storm, crash on the hook bars
    b0 = BS(INTRO + k)
    for beat in range(4): DR.hit(b0 + beat * Q, T3, 95 if beat % 2 == 0 else 79)
    for p, ln, c in EVB.get(INTRO + k, []):
        if c.isupper(): DR.hit(p, K_, 111)
    if k in (0, 2): DR.hit(b0, CRASH, 127)
    if k == 3:
        for i in range(6): DR.hit(b0 + 2 * Q + i * ET, SN, 79 + 16 * (i // 2))
for base in (RIFF, RIFF2):
    for k in range(4): kit(base + k, crash=(k == 0), cym=CHINA if k == 3 else HAT, fill=[SN, T1, T2] if k == 3 else None)
for base in (V1, V2):
    for k in range(8):
        kit(base + k, crash=(k == 0), kick_all=False, cym=HAT if base == V1 else RIDE,
            fill=[SN, SN, T1] if k in (3, 7) else None, eighths=not (base == V1 and k < 4 and k % 2))
for base in (P1, P2):
    for k in range(4):
        if k < 3: kit(base + k, crash=(k == 0), cym=RIDE if k < 2 else CHINA)
        else:
            b0 = BS(base + k); DR.hit(b0, [K_, CRASH], 127)
            for i in range(9): DR.hit(b0 + Q + i * ET, [SN] + ([K_] if i % 3 == 2 else []), 79 + 16 * (i // 3))
for base in (C1, C2, CF):
    for k in range(8):
        kit(base + k, cym=CHINA if k % 2 == 0 else RIDE, crash=(k in (0, 4)), fill=[T1, T2, T3] if k in (3, 7) else None)
for k in range(4):                     # trade, bass alone: kick on the bass's beats, floor tom, side-stick on 3
    b0 = BS(TRADE + k)
    for p, ln, m in MANUAL_BASS[TRADE + k]:
        if U(p) % Q == 0: DR.hit(b0 + U(p), K_, 111)
    for beat in range(4):
        DR.hit(b0 + beat * Q, T3 if beat % 2 == 0 else HAT, 79)
        if (b0 + beat * Q) not in TRIP and not (k == 3 and beat == 3): DR.hit(b0 + beat * Q + 2 * S, HAT, 63)
    DR.hit(b0 + 2 * Q, SS, 95)
    if k == 0: DR.hit(b0, CRASH, 111)
TRIP.add(BS(TRADE + 3) + 3 * Q); TRIP.add(BS(TRADE + 7) + 3 * Q)
for k in range(4, 8):
    b0 = BS(TRADE + k)
    for p, ln, m in MANUAL_BASS[TRADE + k]:
        if U(p) % Q == 0: DR.hit(b0 + U(p), K_, 111)
    for p, ln, c in EVB.get(TRADE + k, []):
        if c.isupper(): DR.hit(p, K_, 111)
    for beat in range(4):
        DR.hit(b0 + beat * Q, RIDE, 95 if beat % 2 == 0 else 79)
    DR.hit(b0 + Q, SN, 95); DR.hit(b0 + 3 * Q, SN, 111)
    if k == 4: DR.hit(b0, CRASH, 111)
    if k == 7:
        for i in range(3): DR.hit(b0 + 3 * Q + i * ET, [T1, T2, T3][i], 111)
for k in range(8, 12):
    kit(TRADE + k, crash=(k in (8, 10)), cym=CHINA if k >= 10 else HAT, fill=[SN, SN, SN] if k >= 10 else None)
for k in range(8):
    kit(BRK + k, 'half', cym=CHINA, crash=(k in (0, 4)), eighths=False, fill=[SN, T1, T3] if k % 2 == 1 else None)
for k in range(8):
    kit(SOLO + k, cym=RIDE, crash=(k in (0, 4)), fill=[SN, T1, T2] if k in (3, 7) else None)
for k in range(3):
    kit(OUTRO + k, crash=(k == 0), cym=CHINA)
DR.hit(BS(OUTRO + 3), [K_, CRASH, CHINA], 127)

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'The Last Pylon', TEMPO,
      [(rl, 30, 0, False, 0), (rr, 30, 1, False, 0), (lg, 29, 2, False, 0), (ba, 34, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
