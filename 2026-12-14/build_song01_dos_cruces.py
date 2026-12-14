"""Song 01 (2026-12-14): 'Dos Cruces' - spaghetti-western / surf-twang storytelling rock, 4/4 throughout, 112 BPM, 84 bars = 3:00.0.
E Phrygian dominant (E F G# A B C D: F = b2, G# = major 3rd, the augmented 2nd F-G# is the western sound). Standard tuning.
Story: Marshal Ines Calvo rides into the border town Dos Cruces at noon, where the three Varga brothers who killed her father wait on the
saloon steps. She does not draw: she lays his badge in the dust and asks them to say it to her face. The youngest, fourteen at the time,
drops his gun; the brothers ride away; Ines pins the badge on her father's cross and rides home while the noon bell rings.
Riff language: see day14kit.py. Hook = gallop cell ('E.ee', "1 . & a" from the sixteenth-note permutations sheet) + a 16th-quintuplet 3+2 cell
('5E..Ee') + quarter-note-triplet fall in the pre-choruses; half-note triplets (the clock) in the breakdown."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import *

TEMPO = 112
SCALE = [4, 5, 8, 9, 11, 0, 2]                       # E F G# A B C D
STD = [64, 59, 55, 50, 45, 40]
BASSN = [43, 38, 33, 28]
HIGH = [76, 69, 62, 55, 48, 41]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '01_Dos_Cruces_western-surf-rock_E-phrygian-dominant_standard.gp5')
reset(); SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro: dust (bass and toms, then twang)', 4)       # 1
sec('Riff: hoofbeats', 8)                               # 5
sec('Verse 1: the road', 8)                             # 13
sec('Pre-chorus 1 (the bell)', 4)                       # 21
sec('Chorus 1', 8)                                      # 25
sec('Verse 2: the saloon steps', 8)                     # 33
sec('Pre-chorus 2', 4)                                  # 41
sec('Chorus 2', 8)                                      # 45
sec('Trade: the standoff (bass leads)', 8)              # 53
sec('Breakdown: noon (half-time, half-note triplets)', 8)  # 61
sec('Bridge: the badge', 4)                             # 69
sec('Final chorus', 8)                                  # 73
sec('Outro', 4)                                         # 81
NB = len(gpcore.BARS); assert NB == 84
INTRO, RIFF, V1, P1, C1, V2, P2, C2, TRADE, BRK, BRG, CF, OUTRO = SEC.values()

rg = TrackBuilder(STD, 'Rhythm Guitar (overdrive)')
lg = TrackBuilder(STD, 'Twang Guitar (clean)')
tp = TrackBuilder(HIGH, 'Trumpet')
ba = TrackBuilder(BASSN, 'Bass (picked)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 2); lh = Hand(lg, 3, 20, 8); th = Hand(tp, 0, 20, 5)
V = Voice(vo, Hand(vo, 0, 14, 4))

SH = {'E': rg.shape(['x', 'x', 'x', 2, 2, 0]), 'F': rg.shape(['x', 'x', 'x', 3, 3, 1]), 'A': rg.shape(['x', 'x', 2, 2, 0, 'x']),
      'D': rg.shape(['x', 3, 2, 0, 'x', 'x']),
      'e': rg.shape(['x'] * 5 + [0]), 'f': rg.shape(['x'] * 5 + [1]), 'a': rg.shape(['x'] * 4 + [0, 'x']), 'd': rg.shape(['x'] * 3 + [0, 'x', 'x'])}
LABEL = {'E': 'E5', 'F': 'F5', 'A': 'A5', 'D': 'D5'}
CHORD = {k: LABEL[k.upper()] for k in SH}
ROOT = {'E5': 'E1', 'F5': 'F1', 'A5': 'A1', 'D5': 'D2'}
FIFTH = {'E5': 'B1', 'F5': 'C2', 'A5': 'E2', 'D5': 'A1'}
APPROACH = {'E1': ['F1', 'D2'], 'F1': ['E1', 'G#1'], 'A1': ['G#1', 'B1'], 'D2': ['C2', 'E2']}

rf = Riff(rg, SH, LABEL, NB)
rf.R = {
 # hook A B A C (gallop + quintuplet 3+2 cell); second pass permutes one cell per bar (2+3 grouping, moved chug)
 'M1': 'E.ee e... 5E..Ee e...', 'M2': 'E.ee e... 5E..Ee F---', 'M3': 'F.ff f... 5F..Ff f...', 'M4': 'A.aa a... D--- E---',
 'M1b': 'E.ee e... 5E.Ee. e...', 'M2b': 'E.ee .e.. 5E..Ee F---', 'M3b': 'F.ff .f.. 5F.Ff. f...', 'M4b': 'A.aa a... D--- 5e..eE',
 'END': 'E--- ---- ---- ----',
 # verse: ring, then one gallop; lots of space for the voice
 'VA': 'E--- ---- e.ee e...', 'VB': 'F--- ---- f.ff f...', 'VC': 'A--- ---- D--- E---', 'VD': 'E--- ---- 5e..eE ....',
 'VAb': 'E--- ---- .e.e e...', 'VBb': 'F--- ---- .f.f f...', 'VCb': 'A--- ---- D--- 5e..eE',
 # pre-chorus: quarter-note-triplet chugs climbing, stop on beat 4 for the pickup
 'PA': 'Teee Teee', 'PB': 'Tfff Tfff', 'PC': 'Taaa Tddd', 'PD': 'TEEE E--- ....',
 # chorus
 'CA': 'E--- ---- E.ee E...', 'CB': 'F--- ---- F.ff F...', 'CC': 'E--- ---- E.ee 5e..eF', 'CD': 'A--- ---- D--- E---',
 'CAb': 'E--- ---- E.ee 5E.Ee.', 'CBb': 'F--- ---- F.ff 5F.Ff.',
 # trade (guitar parts)
 'TR1': '.... .... TAFE', 'TR2': '.... .... TADE', 'TR3': 'E.ee e... .... ....', 'TR4': 'F.ff f... .... ....',
 'TR5': '.... .... E--- ----', 'TR6': '.... .... A--- ----', 'TR7': '.... .... D--- ----', 'TR8': 'E.ee e... 5E..Ee F---',
 # breakdown: half-note triplets (3:4)
 'BD1': 'HEEF', 'BD2': 'HAAD', 'BD3': 'HEEF', 'BD4': 'HFFE', 'BD8': 'E--- ---- 5e..ee 5eE.E.',
 # bridge
 'BR1': 'D--- ---- ---- ----', 'BR2': 'A--- ---- ---- ----', 'BR3': 'F--- ---- ---- ----', 'BR4': 'E--- ---- 5e..eE ....',
}
H, MANUAL, EXTRA = {}, {}, {}

def U(x): return int(round(x * S))
def sing(bar, toks, text, units=False):
    V.sing([(BS(bar) + (p if units else U(p)), (ln if units else U(ln)), m) + (('trip',) if units and (p % S or ln % S) else ()) for p, ln, m in toks], text)
def lead(bar, toks, vel=111, tb=None, hand=None, **kw):
    tb = tb or lg; hand = hand or lh
    for it in toks:
        p, ln, m = it[:3]
        gr = 'quint' if (p % S and p % QU == 0) else ('trip' if p % S or ln % S else 'straight')
        tb.put(BS(bar) + p, ln, [hand(m)], vel, grid=gr, **kw)

THEME = [(0, Q, 'E4'), (Q, Q, 'F4'), (2 * Q, Q, 'G#4'), (3 * Q, Q, 'B4'), (4 * Q, 2 * Q, 'C5'), (6 * Q, Q, 'B4'), (7 * Q, Q, 'G#4'),
         (8 * Q, Q, 'A4'), (9 * Q, Q, 'G#4'), (10 * Q, Q, 'F4'), (11 * Q, Q, 'E4'), (12 * Q, 4 * Q, 'E4')]
def theme(b0, tb, hand, vel=95, upto=16 * Q * 4):
    for p, ln, m in THEME:
        bar = b0 + p // (4 * Q)
        tb.put(BS(b0) + p, ln, [hand(m)], vel, grid='straight')

BHOOK = [(0, S, 'E1'), (2 * S, S, 'E1'), (3 * S, S, 'F1'), (Q, Q, 'E1'), (2 * Q, QU, 'E1'), (2 * Q + 3 * QU, QU, 'F1'), (2 * Q + 4 * QU, QU, 'E1'), (3 * Q, Q, 'A1')]
BHOOK2 = BHOOK[:7] + [(3 * Q, S, 'E1'), (3 * Q + 2 * S, S, 'F1'), (3 * Q + 3 * S, S, 'A1')]

# ================= Intro =================
MANUAL[INTRO] = BHOOK; MANUAL[INTRO + 1] = BHOOK2
H[INTRO] = [(0, 'E5'), (12, 'A5')]; H[INTRO + 1] = [(0, 'E5')]
rf.play(INTRO + 2, 'M1'); rf.play(INTRO + 3, 'M4')
for p, ln, m in THEME[:4]: lg.put(BS(INTRO + 2) + p, ln, [lh(m)], 79, grid='straight')
for p, ln, m in THEME[4:7]: lg.put(BS(INTRO + 3) + p - 4 * Q, ln, [lh(m)], 79, grid='straight')

# ================= Riff 5-12 =================
for k, nm in enumerate(['M1', 'M2', 'M3', 'M4', 'M1b', 'M2b', 'M3b', 'M4b']): rf.play(RIFF + k, nm)
theme(RIFF, tp, th, vel=95)
theme(RIFF + 4, tp, th, vel=111)

# ================= Verses =================
for k, nm in enumerate(['VA', 'VB', 'VA', 'VC', 'VA', 'VB', 'VA', 'VD']): rf.play(V1 + k, nm)
for k, nm in enumerate(['VAb', 'VBb', 'VA', 'VCb', 'VAb', 'VB', 'VAb', 'VD']): rf.play(V2 + k, nm)
RA = [(2, 2), (4, 2), (6, 2), (8, 4), (12, 2), (14, 2), (16, 4), (20, 2), (22, 8)]
RB = [(2, 2), (4, 2), (6, 2), (8, 4), (12, 2), (14, 2), (16, 12)]
RC = [(2, 2), (4, 2), (6, 2), (8, 4), (12, 2), (14, 2), (16, 4), (20, 8)]
RD = [(0, 4), (4, 2), (6, 2), (8, 4), (12, 4), (16, 4), (20, 8)]
def rh(r, notes): return [(s, l, m) for (s, l), m in zip(r, notes)]
VP = [rh(RA, ['E3', 'E3', 'G#3', 'A3', 'B3', 'G#3', 'A3', 'C4', 'A3']), rh(RB, ['E3', 'G#3', 'A3', 'B3', 'A3', 'G#3', 'E3']),
      rh(RC, ['E3', 'E3', 'G#3', 'A3', 'B3', 'A3', 'C4', 'F3']), rh(RD, ['G#3', 'G#3', 'A3', 'B3', 'A3', 'G#3', 'E3'])]
def verse(b0, lines):
    for k in range(4): sing(b0 + 2 * k, VP[k], lines[k])
verse(V1, ['A noon-day dust on the bor-der trail', 'I-nes rides a bor-rowed mare', 'Her fa-ther\'s grave is in the sand', 'Two white cros-ses cold and bare'])
verse(V2, ['Three Var-ga boys on the sa-loon steps', 'hats pulled down and hands held low', 'She laid his bad-ge in the dust', 'Say it, say it to my face'])
# twang answers in the ringing bars of verse 2
for b in (V2 + 1, V2 + 5): lead(b, [(2 * Q + 2 * S, S, 'A4'), (2 * Q + 3 * S, S, 'C5'), (3 * Q, Q, 'F4')], vel=79)

# ================= Pre-choruses =================
def pre(b0, l1, l2):
    for k, nm in enumerate(['PA', 'PB', 'PC', 'PD']): rf.play(b0 + k, nm, vel=(127, [63, 79, 95, 111][k]))
    sing(b0, [(0, QT, 'E4'), (QT, QT, 'E4'), (2 * QT, QT, 'G#4'), (2 * Q, Q, 'A4'), (3 * Q, 2 * Q, 'A4')], l1, units=True)
    sing(b0 + 2, [(0, QT, 'A3'), (QT, QT, 'A3'), (2 * QT, QT, 'C4'), (2 * Q, Q, 'D4'), (3 * Q, 2 * Q, 'E4')], l2, units=True)
pre(P1, 'Bell is ring-ing noon', 'ev-ery-one is still')
pre(P2, 'Hand on her gun-belt', 'one more breath and then')

# ================= Choruses =================
CR1 = [(0, 2), (2, 2), (4, 2), (6, 4), (10, 2), (12, 4), (16, 12)]
CR2 = [(0, 4), (4, 2), (6, 2), (8, 4), (12, 2), (14, 2), (16, 12)]
CR3 = [(0, 2), (2, 2), (4, 2), (6, 2), (8, 2), (10, 2), (12, 4), (16, 12)]
CP = [rh(CR1, ['E4', 'E4', 'G#4', 'B4', 'A4', 'G#4', 'F4']), rh(CR2, ['E4', 'G#4', 'A4', 'B4', 'A4', 'G#4', 'E4']),
      rh(CR3, ['E4', 'E4', 'G#4', 'A4', 'B4', 'A4', 'G#4', 'F4']), rh(CR2, ['E4', 'G#4', 'A4', 'B4', 'A4', 'G#4', 'E4'])]
def chorus(b0, plan, lines, leadx=False):
    for k, nm in enumerate(plan): rf.play(b0 + k, nm, ring=True)
    for k in range(4): sing(b0 + 2 * k, CP[k], lines[k])
    if leadx:
        lead(b0 + 3, [(2 * Q, Q, 'A4'), (3 * Q, Q, 'B4')], vel=95); lead(b0 + 7, [(2 * Q, 2 * Q, 'E5')], vel=95)
chorus(C1, ['CA', 'CB', 'CC', 'CD', 'CA', 'CB', 'CC', 'CD'], ['Ring the noon bell, Dos Cru-ces', 'two white cros-ses in the sun', 'one by one the six guns slide out', 'Dos Cru-ces will re-mem-ber'])
chorus(C2, ['CAb', 'CBb', 'CC', 'CD', 'CA', 'CB', 'CC', 'CD'], ['Ring the noon bell, Dos Cru-ces', 'two white cros-ses in the sun', 'the boots turn round and walk a-way', 'Dos Cru-ces will re-mem-ber'])

# ================= Trade 53-60 (Schism-style): bass leads, guitar answers / trades =================
BQ = [(2 * Q, QT, 'D2'), (2 * Q + QT, QT, 'C2'), (2 * Q + 2 * QT, QT, 'B1')]
BQ2 = [(2 * Q, QT, 'E2'), (2 * Q + QT, QT, 'C2'), (2 * Q + 2 * QT, QT, 'A1')]
for k in range(2): MANUAL[TRADE + k] = BHOOK[:5]; rf.play(TRADE + k, ['TR1', 'TR2'][k])
rf.play(TRADE + 2, 'TR3'); MANUAL[TRADE + 2] = BQ
rf.play(TRADE + 3, 'TR4'); MANUAL[TRADE + 3] = BQ2
BL1 = [(S, S, 'E1'), (2 * S, S, 'E1'), (Q, QU, 'A1'), (Q + QU, QU, 'G#1'), (Q + 2 * QU, QU, 'E1'), (Q + 3 * QU, 2 * QU, 'F1'), (2 * Q, 2 * Q, 'E1')]
BL2 = [(S, S, 'E1'), (2 * S, S, 'E1'), (Q, QU, 'A1'), (Q + QU, QU, 'B1'), (Q + 2 * QU, QU, 'C2'), (Q + 3 * QU, 2 * QU, 'B1'), (2 * Q, 2 * Q, 'A1')]
BL3 = [(S, S, 'E1'), (2 * S, S, 'E1'), (Q, QU, 'D2'), (Q + QU, QU, 'C2'), (Q + 2 * QU, QU, 'A1'), (Q + 3 * QU, 2 * QU, 'B1'), (2 * Q, 2 * Q, 'D2')]
MANUAL[TRADE + 4] = BL1; rf.play(TRADE + 4, 'TR5')
MANUAL[TRADE + 5] = BL2; rf.play(TRADE + 5, 'TR6')
MANUAL[TRADE + 6] = BL3; rf.play(TRADE + 6, 'TR7')
lead(TRADE + 5, [(2 * Q, Q, 'E4'), (3 * Q, Q, 'B4')], vel=79)
rf.play(TRADE + 7, 'TR8')
H[TRADE] = H[TRADE + 1] = [(0, 'E5')]
H[TRADE + 2] = [(0, 'E5'), (8, 'D5')]; H[TRADE + 3] = [(0, 'F5'), (8, 'A5')]
H[TRADE + 4] = [(0, 'E5'), (4, 'A5'), (8, 'E5')]; H[TRADE + 5] = [(0, 'E5'), (4, 'A5')]; H[TRADE + 6] = [(0, 'E5'), (4, 'D5')]

# ================= Breakdown 61-68 (half-time): half-note triplets, clock chant =================
for k, nm in enumerate(['BD1', 'BD2', 'BD3', 'BD4', 'BD1', 'BD2', 'BD3', 'BD8']): rf.play(BRK + k, nm)
CHT = [(0, 4, 'E3'), (4, 4, 'G#3'), (8, 8, 'A3')]
sing(BRK + 2, CHT, 'tick of noon'); sing(BRK + 3, [(0, 4, 'A3'), (4, 4, 'C4'), (8, 8, 'A3')], 'bell is near')
sing(BRK + 4, CHT, 'hold it still'); sing(BRK + 5, [(0, 4, 'E3'), (4, 4, 'A3'), (8, 8, 'B3')], 'breathe out slow')
sing(BRK + 6, CHT, 'one more beat'); sing(BRK + 7, [(0, 4, 'A3'), (4, 4, 'C4'), (8, 8, 'E3')], 'let it fall')
lead(BRK + 7, [(2 * Q, Q, 'B4'), (3 * Q, Q, 'G#4')], vel=79)

# ================= Bridge 69-72 =================
for k, nm in enumerate(['BR1', 'BR2', 'BR3', 'BR4']): rf.play(BRG + k, nm, ring=True)
sing(BRG, rh(RC, ['D4', 'D4', 'E4', 'F4', 'E4', 'D4', 'A3', 'E3']), 'The young-est shook, let his gun fall')
sing(BRG + 2, rh(RB, ['A3', 'A3', 'C4', 'F4', 'C4', 'A3', 'E3']), 'I was four-teen, I was scared')
theme_tail = [(0, 2 * Q, 'B4'), (2 * Q, Q, 'G#4'), (3 * Q, Q, 'E4')]
lead(BRG + 3, theme_tail, vel=79)

# ================= Final chorus 73-80 =================
chorus(CF, ['CA', 'CBb', 'CC', 'CD', 'CAb', 'CB', 'CC', 'CD'], ['Ring the noon bell, Dos Cru-ces', 'two white cros-ses in the sun', 'she pinned the bad-ge on his name', 'I-nes rides home with the bell'], leadx=True)
theme(CF, tp, th, vel=95) if False else None

# ================= Outro 81-84 =================
for k, nm in enumerate(['M1b', 'M3b', 'M1', 'END']): rf.play(OUTRO + k, nm)
rf.RING.add(OUTRO + 3)
theme(OUTRO, tp, th, vel=111)
sing(OUTRO, [(0, 4, 'E3'), (4, 4, 'G#3'), (8, 8, 'E3')], 'Dos Cru-ces')

# ---------------- place the guitar, derive the harmony, bass, drums ----------------
rf.run()
derive_harmony(H, rf, CHORD, ROOT, FIFTH, 'E5', NB)
pushes = auto_bass(ba, bh, rf, H, CHORD, ROOT, FIFTH, APPROACH, SCALE, NB, MANUAL, EXTRA, (vo, lg, tp), (rg,))

dh = make_dh(Drums(Q)) if False else None
DR = Drums(Q)
dh = make_dh(DR); kit = make_kit(dh, rf)
for k in range(2):           # intro: bass alone with toms (hoofbeats on the gallop) and side-stick
    b0 = BS(INTRO + k)
    for p in (0, 2 * S, 3 * S, Q + 0, 2 * Q, 2 * Q + 2 * S, 2 * Q + 3 * S, 3 * Q): dh(b0 + p, T3, 63 + 16 * (p in (0, 2 * Q)))
    dh(b0 + Q, SS, 79); dh(b0 + 3 * Q, SS, 79)
    if k == 1:
        for i in range(4): dh(b0 + 3 * Q + i * S, [SN, SN, T1, T2][i], 95 + 8 * i)
kit(INTRO + 2, crash=True, cym=RIDE); kit(INTRO + 3, cym=RIDE)
for k in range(8): kit(RIFF + k, crash=(k % 4 == 0), cym=HAT, fill=[SN, T1, T1, T2, T3] if k == 7 else None)
for base in (V1, V2):
    for k in range(8):
        b0 = BS(base + k)
        kit(base + k, crash=(k == 0), cym=RIDE if base == V2 else HAT, eighths=(k % 2 == 1 or base == V2), kick='acc')
        dh(b0 + 2 * Q, T3, 63)
for base in (P1, P2):
    for k in range(4):
        b0 = BS(base + k)
        for beat in range(4): dh(b0 + beat * Q, SN if k > 1 else HAT, 63 + 16 * k)
for base in (C1, C2, CF):
    for k in range(8): kit(base + k, cym=CHINA if k % 2 == 0 else RIDE, crash=(k in (0, 4)), fill=[T1, T1, T2, T2, T3] if k == 7 else None)
for k in range(4):
    b0 = BS(TRADE + k)
    for p, ln, m in MANUAL[TRADE + k]: dh(b0 + p, K_, 95)
    for p, ln, c, gr in rf.EVB.get(TRADE + k, []): dh(p, K_, 111)
    for beat in range(4): dh(b0 + beat * Q, HAT, 79)
    dh(b0 + Q, SS, 95); dh(b0 + 3 * Q, SN, 111)
    if k == 0: dh(b0, CRASH, 111)
for k in range(4, 7):
    b0 = BS(TRADE + k)
    for p, ln, m in MANUAL[TRADE + k]: dh(b0 + p, K_, 95)
    dh(b0 + 2 * Q, SN, 111)
    for beat in range(4): dh(b0 + beat * Q, RIDE, 95 if beat % 2 == 0 else 79)
    if k == 4: dh(b0, CRASH, 111)
kit(TRADE + 7, crash=True, cym=CHINA, fill=[SN, SN, T1, T2, T3])
for k in range(8):
    kit(BRK + k, 'half', cym=CHINA, crash=(k in (0, 4)), eighths=False, fill=[SN, SN, T1, T2, T3] if k == 7 else None)
for k in range(4):           # bridge: bell-like ride, kick on 1, toms
    b0 = BS(BRG + k)
    dh(b0, K_, 95); dh(b0 + 2 * Q, SS, 79)
    for beat in range(4): dh(b0 + beat * Q, RIDE, 63 + 8 * k)
    if k == 3:
        for i in range(3): dh(b0 + 3 * Q + i * 140, SN, 79 + 16 * i)
for k in range(3): kit(OUTRO + k, crash=(k == 0), cym=CHINA)
dh(BS(OUTRO + 3), [K_, CRASH, CHINA], 127)

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Dos Cruces', TEMPO,
      [(rg, 29, 0, False, 0), (lg, 27, 1, False, 0), (tp, 56, 2, False, 0), (ba, 34, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count, 'bass pushes', pushes)
