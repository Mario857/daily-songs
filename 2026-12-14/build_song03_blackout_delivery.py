"""Song 03 (2026-12-14): 'Blackout Delivery' - UK-drill-flavoured storytelling rap (dark minor loop, sliding 808, triplet hat rolls), 4/4, 140 BPM
with a half-time feel (clap on beat 3), 104 bars = 2:58.3. F# Phrygian (F# G A B C# D E; the G is the Phrygian b2, loop = F#m | G | F#m | Em).
Guitar in OPEN F# MINOR tuning (low to high F#2 C#3 F#3 A3 C#4 F#4: every open string is in key; low two strings = F#5 open, G5 = fret 1, A5 = fret 3, D5 = fret 8, E5 = frets 3 and 5 on strings 5-4).
Story: the whole city loses power at 9:15 on a Friday night. Rico, a pizza-delivery kid on a scooter, has one last order for the night-shift nurses on the third floor of St. Mary's;
the scooter dies half-way, Mr. Kowalski from the corner shop lends him a bicycle and a lantern, he pedals the last nine blocks by starlight and climbs the dark stairs; the nurses sing, the pizza is still warm, the lights come back and he does not notice.
Rap flow: tresillo 3+3+2 sixteenth groupings (the 'threes against fours' idea), a last-bar burst of 8th triplets in each verse (slow-triplets sheet); hook sung; 808 glides into the next root.
Engine: mixed-grid units (beat 420, straight 16th 105, 8th triplet 140, 16th-quintuplet 84)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from voicing import chord_notes
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import *

TEMPO = 140
SCALE = [6, 7, 9, 11, 1, 2, 4]                       # F# G A B C# D E
GTR = [66, 61, 57, 54, 49, 42]                       # open F# minor (high -> low)
BASS5 = [43, 38, 33, 28, 23]                         # 5-string standard bass staff for the 808 (B0..G2)
HIGH = [76, 69, 62, 55, 48, 41]
STD = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '03_Blackout_Delivery_drill-rap_F-sharp-phrygian_open-F-sharp-minor.gp5')
reset(); SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro (piano loop, then 808)', 8)                 # 1
sec('Hook 1', 8)                                       # 9
sec('Verse 1 (blackout)', 12)                          # 17
sec('Hook 2', 8)                                       # 29
sec('Verse 2 (the scooter dies)', 12)                  # 37
sec('Trade: 808 and guitar (808 leads)', 8)            # 49
sec('Bridge: the stairs (half-time, 3-against-4)', 8)  # 57
sec('Verse 3 (third floor)', 12)                       # 65
sec('Hook 3', 8)                                       # 77
sec('Drop (guitar riff, no voice)', 8)                 # 85
sec('Final hook', 8)                                   # 93
sec('Outro', 4)                                        # 101
NB = len(gpcore.BARS); assert NB == 104, NB
INTRO, HK1, V1, HK2, V2, TRADE, BRG, V3, HK3, DROP, HKF, OUTRO = SEC.values()

pn = TrackBuilder(HIGH, 'Piano (loop)')
gt = TrackBuilder(GTR, 'Guitar (open F# minor)')
b8 = TrackBuilder(BASS5, '808 Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
ph = Hand(pn, 0, 20, 5); b8h = Hand(b8, 0, 9, 1)
V = Voice(vo, Hand(vo, 0, 14, 4))

SH = {'F': gt.shape(['x'] * 4 + [0, 0]), 'G': gt.shape(['x'] * 4 + [1, 1]), 'A': gt.shape(['x'] * 4 + [3, 3]), 'E': gt.shape(['x'] * 3 + [5, 3, 'x']),
      'D': gt.shape(['x'] * 4 + [8, 8]),
      'f': gt.shape(['x'] * 5 + [0]), 'g': gt.shape(['x'] * 5 + [1]), 'a': gt.shape(['x'] * 5 + [3]), 'e': gt.shape(['x'] * 4 + [3, 'x']),
      'd': gt.shape(['x'] * 5 + [8])}
LABEL = {'F': 'F#5', 'G': 'G5', 'A': 'A5', 'E': 'E5', 'D': 'D5'}
CHORD = {k: LABEL[k.upper()] for k in SH}
ROOT = {'F#5': 'F#1', 'G5': 'G1', 'A5': 'A1', 'E5': 'E1', 'D5': 'D2'}
FIFTH = {'F#5': 'C#2', 'G5': 'D2', 'A5': 'E2', 'E5': 'B1', 'D5': 'A1'}
APPROACH = {'F#1': ['G1', 'E1'], 'G1': ['F#1', 'A1'], 'A1': ['G1', 'B1'], 'E1': ['F#1', 'D2'], 'D2': ['C#2', 'E2']}

rf = Riff(gt, SH, LABEL, NB)
rf.R = {
 'HA': '5F..Ff .... 5f..f. ....', 'HB': '5G..Gg .... G--- ----', 'HA2': '5F.Ff. .... 5f.f.. ....', 'HC': '5E..Ee .... E--- ----',
 'HB2': '5G.Gg. .... G--- ----', 'HC2': '5E..Ee .... 5e..eE ....',
 'VA': 'f... .... f... .f..', 'VA2': 'f... ..f. .... f...', 'VB': 'g... .... g... .g..', 'VE': 'e... .... e... .e..', 'VE2': 'e... ..e. .... e...',
 'BA': 'D--- ---- ---- ----', 'BB': 'E--- ---- ---- ----', 'BC': 'G--- ---- ---- ----', 'BD': 'F--- ---- 5f..fF ....',
 'TR1': '.... .... 5F..Ff G---', 'TR2': '.... .... 5G..Gg F---', 'TR3': '5F..Ff .... .... ....', 'TR4': '5G..Gg .... .... ....',
 'TR5': '.... .... F--- ----', 'TR6': '.... .... G--- ----', 'TR7': '.... .... E--- ----', 'TR8': '5F..Ff 5G.Gg. 5F..Ff E---',
 'X1': 'F.ff 5F..Ff F.ff 5F....', 'X2': 'G.gg 5G..Gg G.gg 5G....', 'X3': 'F.ff 5F.Ff. F.ff 5F....', 'X4': 'E.ee 5E..Ee E.ee 5E..Ee',
 'END': 'F--- ---- ---- ----',
}
H, MANUAL, EXTRA = {}, {}, {}
LOOPC = ['F#5', 'G5', 'F#5', 'E5']
def setloop(b0, n, chords=LOOPC):
    for k in range(n): H[b0 + k] = [(0, chords[k % len(chords)])]
def tone_chord(t): return chord_at(H, t)

# ---------------- 808 ----------------
def b808(bar, toks): MANUAL[bar] = toks
B_A = {  # per chord: long root, small bounce, glide into the next chord
 'F#5': [(0, 10 * S, 'F#1'), (10 * S, 2 * S, 'F#1'), (14 * S, 2 * S, 'G1', True)],
 'G5': [(0, 8 * S, 'G1'), (8 * S, 4 * S, 'G1'), (12 * S, 2 * S, 'D2'), (14 * S, 2 * S, 'F#1', True)],
 'E5': [(0, 12 * S, 'E1'), (14 * S, 2 * S, 'F#1', True)]}
B_B = {
 'F#5': [(0, 6 * S, 'F#1'), (6 * S, 2 * S, 'C#2'), (8 * S, 6 * S, 'F#1'), (14 * S, 2 * S, 'G1', True)],
 'G5': [(0, 10 * S, 'G1'), (10 * S, 2 * S, 'D2'), (12 * S, 2 * S, 'G1'), (14 * S, 2 * S, 'E1', True)],
 'E5': [(0, 8 * S, 'E1'), (8 * S, 2 * S, 'B1'), (10 * S, 4 * S, 'E1'), (14 * S, 2 * S, 'F#1', True)]}
def b808_loop(b0, n, alt=False):
    for k in range(n):
        ch = H[b0 + k][0][1]
        b808(b0 + k, (B_B if (alt and k % 2) or (k // 4) % 2 else B_A)[ch])
PN = {'F#5': [[(0, 'C#5'), (3, 'A4'), (6, 'F#4'), (8, 'A4'), (10, 'C#5'), (12, 'B4'), (14, 'A4')],
              [(0, 'C#5'), (3, 'A4'), (6, 'F#4'), (8, 'E4'), (10, 'F#4'), (12, 'A4'), (14, 'C#5')]],
      'G5': [[(0, 'D5'), (3, 'B4'), (6, 'G4'), (8, 'B4'), (10, 'D5'), (12, 'B4'), (14, 'G4')],
             [(0, 'D5'), (3, 'B4'), (6, 'G4'), (8, 'D4'), (10, 'G4'), (12, 'B4'), (14, 'D5')]],
      'E5': [[(0, 'B4'), (3, 'G4'), (6, 'E4'), (8, 'G4'), (10, 'B4'), (12, 'G4'), (14, 'E4')],
             [(0, 'B4'), (3, 'G4'), (6, 'E4'), (8, 'D4'), (10, 'E4'), (12, 'G4'), (14, 'B4')]]}
def piano(bar, var=0, vel=79):
    ch = H[bar][0][1]
    for p, m in PN[ch][var % 2]: pn.put(BS(bar) + p * S, S if p not in (0, 8) else 2 * S, [ph(m)], vel if p in (0, 8) else vel - 16, grid='straight')

# ---------------- intro ----------------
setloop(INTRO, 8)
for k in range(8): piano(INTRO + k, k // 4, vel=63 if k < 4 else 79)
b808_loop(INTRO + 4, 4)
for k in (4, 5, 6, 7): MANUAL.setdefault(INTRO + k, B_A[H[INTRO + k][0][1]])
for k in range(4): MANUAL[INTRO + k] = []                 # piano alone for four bars
for k, nm in enumerate(['VA', 'VB', 'VA2', 'VE']): rf.play(INTRO + 4 + k, nm, vel=(111, 79))

# ---------------- hooks ----------------
def hook(b0, final=False, plan=None):
    setloop(b0, 8)
    plan = plan or ['HA', 'HB', 'HA2', 'HC', 'HA', 'HB2', 'HA2', 'HC2']
    for k, nm in enumerate(plan): rf.play(b0 + k, nm)
    for k in range(8): piano(b0 + k, k // 4, vel=79)
def U(x): return int(round(x * S))
def sing(bar, toks, text, units=False):
    V.sing([(BS(bar) + (p if units else U(p)), (ln if units else U(ln)), m) + (('trip',) if units and (p % S or ln % S) else ()) for p, ln, m in toks], text)
def rh(r, notes): return [(s, l, m) for (s, l), m in zip(r, notes)]
HR1 = [(0, 3), (3, 3), (6, 2), (8, 4), (12, 4), (16, 12)]
HR2 = [(0, 4), (4, 4), (8, 4), (12, 4), (16, 12)]
HR3 = [(0, 3), (3, 3), (6, 2), (8, 4), (12, 4), (16, 6), (22, 10)]
HR4 = [(0, 2), (2, 2), (4, 4), (8, 4), (12, 4), (16, 4), (20, 12)]
def hook_voice(b0, l4='some-bo-dy\'s wait-ing for me'):
    sing(b0, rh(HR1, ['C#4', 'C#4', 'A3', 'C#4', 'A3', 'B3']), 'Lights out, I keep rid-ing')
    sing(b0 + 2, rh(HR2, ['A3', 'A3', 'B3', 'C#4', 'B3']), 'for-ty min-utes late')
    sing(b0 + 4, rh(HR3, ['C#4', 'C#4', 'A3', 'A3', 'B3', 'B3', 'G3']), 'box is hot, the road is dark')
    sing(b0 + 6, rh(HR4, ['A3', 'A3', 'C#4', 'C#4', 'B3', 'A3', 'E3']), l4)

# ---------------- rap ----------------
FLOW = {7: [0, 3, 6, 8, 11, 12, 14], 8: [0, 3, 4, 6, 8, 11, 12, 14], 9: [0, 2, 3, 6, 8, 10, 11, 13, 14], 10: [0, 2, 3, 5, 6, 8, 10, 11, 13, 14],
        11: [0, 1, 3, 4, 6, 8, 9, 11, 12, 14, 15], 12: [0, 1, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15]}
TONES = {'F#5': ('C#4', 'A3', 'F#3'), 'G5': ('D4', 'B3', 'G3'), 'E5': ('B3', 'G3', 'E3'), 'D5': ('A3', 'F#3', 'D3')}
def rap(bar, text, trip=False, vel=95):
    syl = [x for x in text.replace('-', ' ').split(' ') if x]; n = len(syl)
    on = list(range(n)) if trip else FLOW[n]
    unit = ET if trip else S
    spec = []
    for j, o in enumerate(on):
        p = BS(bar) + o * unit
        nxt = on[j + 1] * unit + BS(bar) if j + 1 < n else p + (3 if not trip else 2) * unit
        ln = min(nxt - p, 4 * unit if not trip else 3 * unit)
        st, wk, end = TONES[tone_chord(p)]
        m = end if j == n - 1 else (st if (o in (0, 3, 6, 8, 11, 14) and not trip) or (trip and o % 3 == 0) else wk)
        spec.append((p, ln, m) + (('trip',) if trip else ()))
    V.sing(spec, text, vel=vel)
def verse(b0, lines, sparse=0):
    setloop(b0, 12)
    for k in range(12):
        piano(b0 + k, (k // 4) % 2, vel=63)
        rf.play(b0 + k, ['VA', 'VB', 'VA2', 'VE'][k % 4] if (k // 4) % 2 == 0 else ['VA2', 'VB', 'VA', 'VE2'][k % 4], vel=(111, 79))
    b808_loop(b0, 12, alt=False)
    for k, t in enumerate(lines): rap(b0 + k, t, trip=(k == 11))
V1L = ['Ci-ty went dark at nine-fif-teen', 'ev-ery sig-nal dead on Glass Street', 'one last or-der in my back-pack', 'for-ty min-utes late and run-ning hot',
       'Saint Ma-ry\'s night shift on the third floor', 'gen-er-a-tor on, but no one\'s cook-ing', 'nurs-es with-out din-ner since the six o\'clock',
       'head-lights are the on-ly lights I have', 'scoo-ter hum-ming like a lit-tle am-bu-lance', 'traf-fic lights are blind, I read the road by ear',
       'left on Ox-ford, right on Hol-land, through the dark', 'bridge is out, I car-ry it']
V2L = ['Half way there the scoo-ter coughs and stops', 'bat-te-ry gone, red light blink-ing low', 'stand-ing in the mid-dle of the cross-walk',
       'pie box warm a-gainst my chest like hope', 'Mis-ter Ko-wal-ski from the cor-ner shop', 'comes out with a lan-tern and a bi-cy-cle',
       'says take it kid, the brakes are bad', 'but the chain is good and the road is long', 'I thank him with a slice and a prom-ise',
       'ped-al-ing hard un-der star-light sky', 'nine blocks, six blocks, three blocks, there', 'stairs in the dark, one two three four']
V3L = ['Third floor, torch-es in the hall-way', 'I knock with my el-bow, both hands full', 'a nurse with a head-lamp o-pens the door',
       'look at the clock, it\'s ten fif-ty-five', 'I say I\'m so sor-ry, I\'m late, I\'m late', 'she says you\'re the on-ly thing that\'s on-time',
       'twen-ty forks and one big sing-ing room', 'they o-pen the box by can-dle-light', 'cold? no way, it\'s still a lit-tle warm',
       'tip is a tune from the tired night shift', 'ride home slow with the whole sky star-ry', 'lights come back and I don\'t no-tice']
hook(HK1); hook_voice(HK1)
verse(V1, V1L)
hook(HK2); hook_voice(HK2)
verse(V2, V2L)

# ================= Trade 49-56 (808 leads, Schism-style, still 4/4) =================
setloop(TRADE, 8, ['F#5', 'F#5', 'G5', 'G5', 'F#5', 'G5', 'F#5', 'F#5'])
H[TRADE] = H[TRADE + 1] = [(0, 'F#5'), (4, 'G5'), (5, 'F#5')]; H[TRADE + 2] = H[TRADE + 3] = [(0, 'G5'), (4, 'A5'), (5, 'G5')]; H[TRADE + 4] = [(0, 'F#5'), (12, 'E5')]; H[TRADE + 5] = [(0, 'G5'), (12, 'F#5')]; H[TRADE + 6] = [(0, 'F#5'), (8, 'E5'), (12, 'F#5')]
L808A = [(0, S, 'F#1'), (2 * S, S, 'F#1'), (3 * S, S, 'A1'), (Q, QU, 'G1'), (Q + QU, QU, 'F#1'), (Q + 2 * QU, QU, 'E1'), (Q + 3 * QU, 2 * QU, 'F#1')]
L808B = [(0, S, 'G1'), (2 * S, S, 'G1'), (3 * S, S, 'B1'), (Q, QU, 'A1'), (Q + QU, QU, 'G1'), (Q + 2 * QU, QU, 'F#1'), (Q + 3 * QU, 2 * QU, 'G1')]
for k in range(4):
    MANUAL[TRADE + k] = L808A if k < 2 else L808B
    rf.play(TRADE + k, ['TR1', 'TR2', 'TR1', 'TR2'][k])
for k in range(4, 7):    # guitar leads beats 1-2, 808 answers (glides) in beats 3-4
    rf.play(TRADE + k, ['TR3', 'TR4', 'TR3'][k - 4])
MANUAL[TRADE + 4] = [(2 * Q, ET, 'C#2'), (2 * Q + ET, ET, 'A1'), (2 * Q + 2 * ET, ET, 'F#1'), (3 * Q, Q, 'E1', True)]
MANUAL[TRADE + 5] = [(2 * Q, ET, 'D2'), (2 * Q + ET, ET, 'B1'), (2 * Q + 2 * ET, ET, 'G1'), (3 * Q, Q, 'F#1', True)]
MANUAL[TRADE + 6] = [(2 * Q, ET, 'B1'), (2 * Q + ET, ET, 'G1'), (2 * Q + 2 * ET, ET, 'E1'), (3 * Q, Q, 'F#1', True)]
rf.play(TRADE + 7, 'TR8'); H[TRADE + 7] = [(0, 'F#5'), (4, 'G5'), (8, 'F#5'), (12, 'E5')]
for k in range(8): piano(TRADE + k, 1, vel=47)

# ================= Bridge 57-64 (half-time): dotted-8th piano cycle against 4/4 (3 against 4), sung =================
setloop(BRG, 8, ['D5', 'E5', 'G5', 'F#5'])
for k, nm in enumerate(['BA', 'BB', 'BC', 'BD', 'BA', 'BB', 'BC', 'BD']): rf.play(BRG + k, nm, ring=True)
CYC = ['D5', 'B4', 'A4']
for i in range(8 * 16 // 3 + 1):
    t = BS(BRG) + i * 3 * S
    if t + 3 * S > BS(BRG + 8): break
    pn.put(t, 3 * S, [ph(CYC[i % 3])], 79 if i % 3 == 0 else 55, grid='straight')
for k in range(8):
    ch = H[BRG + k][0][1]
    MANUAL[BRG + k] = [(0, 16 * S, ROOT[ch])]
BR6 = [(0, 4), (4, 4), (8, 4), (12, 4), (16, 6), (22, 10)]
sing(BRG, rh(BR6, ['B3', 'B3', 'A3', 'F#3', 'A3', 'B3']), 'each win-dow\'s a can-dle')
sing(BRG + 2, rh(BR6[:5] + [(22, 10)], ['G3', 'B3', 'D4', 'B3', 'G3', 'D4']), 'ev-ery stair is a drum')
sing(BRG + 4, rh(BR6, ['B3', 'B3', 'A3', 'F#3', 'A3', 'B3']), 'ev-ery breath is a bell')
sing(BRG + 6, rh(BR6, ['G3', 'B3', 'D4', 'B3', 'G3', 'F#3']), 'keep the whole sto-ry warm')
verse(V3, V3L)

hook(HK3, plan=['HA', 'HB', 'HA2', 'HC', 'HA2', 'HB2', 'HA', 'HC2']); hook_voice(HK3)
# ================= Drop 85-92: the riff alone (no voice), piano out =================
setloop(DROP, 8)
for k, nm in enumerate(['X1', 'X2', 'X3', 'X4', 'X1', 'X2', 'X3', 'X4']): rf.play(DROP + k, nm)
hook(HKF); hook_voice(HKF, l4='now they\'re all sing-ing for me')
# ================= Outro 101-104 =================
setloop(OUTRO, 4, ['F#5', 'G5', 'F#5', 'F#5'])
for k, nm in enumerate(['VA', 'VB', 'VA2', 'END']): rf.play(OUTRO + k, nm, vel=(111, 79))
rf.RING.add(OUTRO + 3)
for k in range(3): piano(OUTRO + k, k, vel=63 - 8 * k)
pn.put(BS(OUTRO + 3), 16 * S, [ph('C#5')], 47, grid='straight')
for k in range(3): MANUAL[OUTRO + k] = B_A[H[OUTRO + k][0][1]]
MANUAL[OUTRO + 3] = [(0, 16 * S, 'F#1')]
sing(OUTRO, [(0, 4, 'C#4'), (4, 4, 'C#4'), (8, 4, 'A3'), (12, 4, 'C#4'), (16, 4, 'A3'), (20, 12, 'G3')], 'Lights out, I keep rid-ing')

# ---------------- place guitar, derive harmony, 808 ----------------
rf.run()
derive_harmony(H, rf, CHORD, ROOT, FIFTH, 'F#5', NB)
pushes = auto_bass(b8, b8h, rf, H, CHORD, ROOT, FIFTH, APPROACH, SCALE, NB, MANUAL, EXTRA, (vo, pn), (gt,),
                   skip_push=lambda bar: bar in MANUAL)

# ---------------- drums (half-time: clap + snare on 3) ----------------
ST3 = 70
DR = Drums(Q)
dh = make_dh(DR)
def beat_bar(bar, kicks=(0, 10), hats='8', crash=False, snare=True, roll=False):
    b0 = BS(bar)
    for s_ in kicks: dh(b0 + s_ * S, K_, 111 if s_ == 0 else 95)
    if snare: dh(b0 + 8 * S, [SN, CLAP], 111)
    if hats == '8':
        for i in range(8): dh(b0 + i * 2 * S, HAT, 79 if i % 2 == 0 else 63)
    elif hats == 'roll':       # beat 4: a burst of 16th triplets (nested triplets, slow-triplets sheet)
        for i in range(6): dh(b0 + i * 2 * S, HAT, 79 if i % 2 == 0 else 63)
        for i in range(6): dh(b0 + 3 * Q + i * ST3, HAT, 63 + 8 * (i % 3))
    elif hats == 'trip8':      # beats 3-4 in 8th triplets
        for i in range(4): dh(b0 + i * 2 * S, HAT, 79 if i % 2 == 0 else 63)
        for i in range(6): dh(b0 + 2 * Q + i * ET, HAT, 79 if i % 3 == 0 else 63)
    if roll:
        for i in range(6): dh(b0 + 3 * Q + i * ST3, SN, 63 + 16 * (i // 2))
    if crash: dh(b0, CRASH, 111)
for k in range(4): beat_bar(INTRO + k, kicks=(), snare=False, hats=None)
for i in range(4):
    for beat in range(4): dh(BS(INTRO + i) + beat * Q + (0 if i < 2 else 2 * S), HAT, 47)
for k in range(4, 8): beat_bar(INTRO + k, kicks=(0,), hats='8' if k < 7 else 'roll', snare=(k >= 6))
for b0 in (HK1, HK2, HK3, HKF):
    for k in range(8):
        beat_bar(b0 + k, kicks=(0, 3, 6, 11) if k % 2 else (0, 3, 6), hats='roll' if k % 2 else '8', crash=(k in (0, 4)), roll=(k == 7))
for b0 in (V1, V2, V3):
    for k in range(12):
        beat_bar(b0 + k, kicks=(0, 10) if k % 2 == 0 else (0, 3, 6, 14), hats='trip8' if k % 4 == 3 else '8', roll=(k == 11), crash=(k == 0 and b0 != V1))
for k in range(8):
    b0 = BS(TRADE + k)
    for it in MANUAL.get(TRADE + k, []):
        if it[0] % S == 0: dh(b0 + it[0], K_, 95)
    for it in rf.EVB.get(TRADE + k, []):
        if it[0] % S == 0 and it[2].isupper(): dh(it[0], K_, 111)
    beat_bar(TRADE + k, kicks=(), hats='trip8' if k in (3, 6) else '8', crash=(k in (0, 4)))
for k in range(8):
    b0 = BS(BRG + k)
    dh(b0, K_, 95 if k % 2 == 0 else 79); dh(b0 + 8 * S, [SS, CLAP], 79)
    if k % 2 == 1 and k != 7: dh(b0 + 11 * S, K_, 63)
    for i in range(4): dh(b0 + i * Q, HAT, 63)
    if k == 7:
        for i in range(6): dh(b0 + 2 * Q + i * ET, SN, 63 + 8 * i)
for k in range(8):
    beat_bar(DROP + k, kicks=(0, 3, 6, 10), hats='roll' if k % 2 else '8', crash=(k in (0, 4)), roll=(k == 7))
for k in range(3): beat_bar(OUTRO + k, kicks=(0, 10) if k < 2 else (0,), hats='8' if k < 2 else None, snare=(k < 2))
dh(BS(OUTRO + 3), [K_, CRASH], 95)

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Blackout Delivery', TEMPO,
      [(pn, 4, 0, False, 0), (gt, 29, 1, False, 0), (b8, 38, 2, False, 0), (vo, 53, 3, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(4, V.text()),
      extra_cfg=dict(bass_track=3, rhythm_tracks=[2], drum_track=5, vocal=True))
print(SEC, 'syllables', V.count, '808 pushes', pushes)
