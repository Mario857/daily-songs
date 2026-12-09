"""Song 01 (2026-12-09): 'Bathyscaphe' - sludge / doom-groove metal built on SLOW TRIPLETS (quarter-note and
half-note triplets) over a straight 4/4 hat and kick; the hook is the switch between triplet and straight feel.
B Phrygian (B C D E F# G A; i - bII, C is the tell-tale note), B standard 6-string (B E A D F# B), 4-string B standard bass
(B E A D), 138 BPM with half-time choruses and bridge, 104 x 4/4 = 3:00.9.
Story: two people in a bathyscaphe descend into an ocean trench; the cable creaks, the lamps fail one by one, something
huge glides past the glass, they touch the floor in the dark and see the first living light.
Engine mix06 (beat = 420 units; straight 8th 210, 16th 105; 8th triplet 140, quarter triplet 280, half-note triplet 560)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, Q, E, S, T, H3, ET, BS, riff, line

TEMPO = 138
SCALE = [11, 0, 2, 4, 6, 7, 9]
GTR = [59, 54, 50, 45, 40, 35]          # B standard, high to low
BASS = [38, 33, 28, 23]                 # 4-string B standard (B E A D)
STD = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '01_Bathyscaphe_sludge-doom_B-phrygian_B-std.gp5')
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro (hatch closes, sonar)', 8)               # 1
sec('Descent riff', 8)                               # 9
sec('Verse 1 (the cable)', 8)                        # 17
sec('Pre-chorus 1 (count the fathoms)', 4)           # 25
sec('Chorus 1 (half-time)', 8)                       # 29
sec('Verse 2 (lamps failing)', 8)                    # 37
sec('Pre-chorus 2', 4)                               # 45
sec('Chorus 2 (half-time)', 8)                       # 49
sec('Trade: something huge glides past (bass leads)', 12)   # 57
sec('Bridge: the floor (half-time)', 8)              # 69
sec('Solo over the descent riff', 8)                 # 77
sec('Final chorus (first living light)', 8)          # 85
sec('Descent riff reprise', 4)                       # 93
sec('Outro (the light)', 8)                          # 97
NB = len(gpcore.BARS); assert NB == 104
INTRO, RIFF, V1, P1, C1, V2, P2, C2, TRADE, BRIDGE, SOLO, CF, REP, OUTRO = SEC.values()

rg = TrackBuilder(GTR, 'Rhythm Guitar (B std)')
lg = TrackBuilder(GTR, 'Lead Guitar (B std)')
cg = TrackBuilder(GTR, 'Clean Guitar (B std)')
ba = TrackBuilder(BASS, 'Bass (4-string B std)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 2); lh = Hand(lg, 0, 17, 12); chd = Hand(cg, 0, 14, 4)
V = Voice(vo, Hand(vo, 0, 14, 4))

# power chords, B standard (string 1 = B3 ... string 6 = B1); every note is in B Phrygian (no F#5: its C# is outside)
PC = {'B5': rg.shape(['x', 'x', 'x', 2, 2, 0]), 'C5': rg.shape(['x', 'x', 'x', 3, 3, 1]),
      'D5': rg.shape(['x', 'x', 'x', 5, 5, 3]), 'E5': rg.shape(['x', 'x', 2, 2, 0, 'x']),
      'G5': rg.shape(['x', 'x', 5, 5, 3, 'x']), 'A5': rg.shape(['x', 'x', 7, 7, 5, 'x']),
      'Bo': rg.shape(['x', 'x', 'x', 'x', 'x', 0]), 'Fs': rg.shape(['x', 'x', 'x', 'x', 'x', 7])}
CHORD_OF = {'Bo': 'B5', 'Fs': 'B5'}

# ---------------- the motif ("cable"), written by hand ----------------
# B C B as quarter-note triplets over beats 1-2, then A G as straight eighths and F# as a plain quarter:
# the triplet -> straight switch inside one bar is the hook of the whole song (Slow Triplets sheet).
MOTIF = [(0, T, 'B3'), (T, T, 'C4'), (2 * T, T, 'B3'), (2 * Q, E, 'A3'), (2 * Q + E, E, 'G3'), (3 * Q, Q, 'F#3')]

# ---------------- riff bars (offset, length, chord, kind); A B A C call-and-response ----------------
R = {
 # descent riff pass 1: A = triplet early, rest on beat 4 | B = straight first, triplet late | A' = rest moved to beat 3 | C = half-note triplets
 'A1': [(0, T, 'B5', 'X'), (T, T, 'C5', 'x'), (2 * T, T, 'B5', 'p'), (2 * Q, Q, 'B5', 'X')],
 'B1': [(0, Q, 'B5', 'X'), (2 * Q, T, 'D5', 'x'), (2 * Q + T, T, 'C5', 'x'), (2 * Q + 2 * T, T, 'B5', 'X')],
 'A2': [(0, T, 'B5', 'X'), (T, T, 'C5', 'X'), (2 * T, T, 'B5', 'p'), (3 * Q, Q, 'G5', 'X')],
 'C1': [(0, H3, 'G5', 'X'), (H3, H3, 'A5', 'x'), (2 * H3, H3, 'C5', 'X')],
 # pass 2: hits and rests move, accents move
 'A3': [(0, T, 'B5', 'X'), (T, T, 'C5', 'x'), (2 * T, T, 'B5', 'x'), (2 * Q, E, 'B5', 'p'), (2 * Q + E, E, 'B5', 'p'), (3 * Q, Q, 'E5', 'X')],
 'B2': [(0, E, 'B5', 'X'), (E, E, 'B5', 'p'), (2 * Q, T, 'A5', 'x'), (2 * Q + T, T, 'C5', 'x'), (2 * Q + 2 * T, T, 'B5', 'X')],
 'A4': [(0, T, 'B5', 'X'), (T, T, 'C5', 'x'), (2 * T, T, 'B5', 'p'), (2 * Q, Q, 'D5', 'X')],
 'C2': [(0, H3, 'E5', 'X'), (H3, H3, 'D5', 'x'), (2 * H3, H3, 'C5', 'X')],
 # verse: smaller, plain quarters for space (one low string), triplet flick late in the 2nd bar
 'VA': [(0, Q, 'B5', 'X'), (Q, Q, 'Bo', 'p'), (2 * Q, Q, 'Bo', 'p')],
 'VB': [(0, Q, 'Bo', 'p'), (2 * Q, T, 'C5', 'x'), (2 * Q + T, T, 'B5', 'x'), (2 * Q + 2 * T, T, 'A5', 'X')],
 'VC': [(0, Q, 'G5', 'X'), (Q, Q, 'Bo', 'p'), (3 * Q, Q, 'Bo', 'p')],
 'VD': [(0, H3, 'C5', 'x'), (H3, H3, 'B5', 'x'), (2 * H3, H3, 'A5', 'X')],
 'VA2': [(0, Q, 'B5', 'X'), (Q + E, E, 'Bo', 'p'), (2 * Q, Q, 'Bo', 'p')],
 'VC2': [(0, Q, 'G5', 'X'), (2 * Q, E, 'Bo', 'p'), (3 * Q, Q, 'Bo', 'p')],
 'VD2': [(0, H3, 'C5', 'X'), (H3, H3, 'A5', 'x'), (2 * H3, H3, 'C5', 'X')],
 # pre-chorus: straight eighths -> quarter-note triplets -> one half-note-triplet hit and stop
 'P1': [(k * E, E, 'C5', 'X' if k in (0, 3, 6) else 'p') for k in range(8)],
 'P2': [(k * E, E, 'D5', 'X' if k in (0, 3, 6) else 'p') for k in range(8)],
 'P3': [(k * T, T, 'E5' if k < 3 else 'D5', 'X' if k in (0, 3) else 'x') for k in range(6)],
 'P4': [(0, H3, 'C5', 'X')],
 # chorus (half-time): the motif rhythm in the chords, open and ringing
 'CH1': [(0, T, 'B5', 'X'), (T, T, 'C5', 'X'), (2 * T, T, 'B5', 'X'), (2 * Q, Q, 'E5', 'x'), (3 * Q, Q, 'B5', 'x')],
 'CH2': [(0, 3 * Q, 'D5', 'X')],
 'CH3': [(0, 2 * Q, 'A5', 'X'), (2 * Q, 2 * Q, 'G5', 'X')],
 'CH4': [(0, H3, 'E5', 'X'), (H3, H3, 'D5', 'x'), (2 * H3, H3, 'C5', 'X')],
 'CH7': [(0, 2 * Q, 'A5', 'X'), (2 * Q, 2 * Q, 'C5', 'X')],
 'CH8': [(0, Q, 'C5', 'X'), (Q, Q, 'C5', 'x'), (2 * Q, T, 'E5', 'x'), (2 * Q + T, T, 'D5', 'x'), (2 * Q + 2 * T, T, 'C5', 'X')],
 # trade: the guitar's version of the bass riff (8th-note triplet turn on beat 2)
 'LG1': [(0, Q, 'B5', 'X'), (Q, ET, 'B5', 'p'), (Q + ET, ET, 'A5', 'x'), (Q + 2 * ET, ET, 'Fs', 'x'), (2 * Q, Q, 'G5', 'X'), (3 * Q, E, 'Fs', 'p')],
 'LG2': [(0, T, 'D5', 'X'), (T, T, 'C5', 'x'), (2 * T, T, 'B5', 'x')],
 'TG1': [(Q, ET, 'B5', 'X'), (Q + ET, ET, 'B5', 'p'), (Q + 2 * ET, ET, 'C5', 'x'), (3 * Q, ET, 'D5', 'X'), (3 * Q + ET, ET, 'C5', 'x'), (3 * Q + 2 * ET, ET, 'B5', 'x')],
 'TG2': [(Q, T, 'G5', 'X'), (3 * Q, ET, 'E5', 'X'), (3 * Q + ET, ET, 'D5', 'x'), (3 * Q + 2 * ET, ET, 'C5', 'x')],
 'U1': [(0, Q, 'B5', 'X'), (Q, ET, 'B5', 'p'), (Q + ET, ET, 'A5', 'x'), (Q + 2 * ET, ET, 'Fs', 'x'), (2 * Q, Q, 'G5', 'X'), (3 * Q, E, 'Fs', 'x'), (3 * Q + E, E, 'C5', 'X')],
 # bridge: one ringing chord per bar
 'WE': [(0, 4 * Q, 'E5', 'X')], 'WD': [(0, 4 * Q, 'D5', 'X')], 'WC': [(0, 4 * Q, 'C5', 'X')], 'WB': [(0, 4 * Q, 'B5', 'X')],
 'END': [(0, 4 * Q, 'B5', 'X')],
}
# ---------------- bass for each riff bar: NOT a copy of the guitar; pushes and fills sit in the guitar's rests ----------------
BR = {
 'A1': [(0, T, 'B0'), (2 * Q, Q, 'B0'), (3 * Q, S, 'F#1'), (3 * Q + S, S, 'E1'), (3 * Q + 2 * S, S, 'D1'), (3 * Q + 3 * S, S, 'C1')],
 'B1': [(0, Q, 'B0'), (Q, E, 'B0'), (Q + E, E, 'E1'), (2 * Q, T, 'D1'), (2 * Q + 2 * T, T, 'B0')],
 'A2': [(0, T, 'B0'), (2 * Q, E, 'F#1'), (2 * Q + E, E, 'A1'), (3 * Q, Q, 'G1')],
 'C1': [(0, H3, 'G1'), (H3, H3, 'A1'), (2 * H3, H3, 'C1')],
 'A3': [(0, T, 'B0'), (2 * Q, E, 'B0'), (2 * Q + E, E, 'D1'), (3 * Q, Q, 'E1')],
 'B2': [(0, E, 'B0'), (Q, E, 'F#1'), (Q + E, E, 'B1'), (2 * Q, T, 'A1'), (2 * Q + 2 * T, T, 'B0')],
 'A4': [(0, T, 'B0'), (2 * Q, Q, 'D1'), (3 * Q, E, 'A1'), (3 * Q + E, E, 'F#1')],
 'C2': [(0, H3, 'E1'), (H3, H3, 'D1'), (2 * H3, H3, 'C1')],
 'VA': [(0, 2 * Q, 'B0'), (3 * Q, E, 'F#1'), (3 * Q + E, S, 'D1'), (3 * Q + E + S, S, 'C1')],
 'VB': [(0, Q, 'B0'), (Q, E, 'F#1'), (Q + E, E, 'D1'), (2 * Q, T, 'C1'), (2 * Q + T, T, 'B0'), (2 * Q + 2 * T, T, 'A1')],
 'VC': [(0, Q, 'G1'), (2 * Q, E, 'F#1'), (2 * Q + E, E, 'C1'), (3 * Q, Q, 'B0')],
 'VD': [(0, H3, 'C1'), (H3, H3, 'B0'), (2 * H3, H3, 'A1')],
 'VA2': [(0, Q + E, 'B0'), (3 * Q, E, 'F#1'), (3 * Q + E, E, 'C1')],
 'VC2': [(0, Q, 'G1'), (Q, E, 'D1'), (Q + E, E, 'E1'), (2 * Q + E, E, 'F#1'), (3 * Q, Q, 'B0')],
 'VD2': [(0, H3, 'C1'), (H3, H3, 'A1'), (2 * H3, H3, 'C1')],
 'P1': [(k * E, E, 'C1') for k in range(8)],
 'P2': [(k * E, E, 'D1') for k in range(8)],
 'P3': [(k * T, T, 'E1' if k < 3 else 'D1') for k in range(6)],
 'P4': [(0, H3, 'C1'), (3 * Q, E, 'G1'), (3 * Q + E, E, 'C1')],
 'CH1': [(0, T, 'B0'), (T, T, 'C1'), (2 * T, T, 'B0'), (2 * Q, Q, 'E1'), (3 * Q, Q, 'F#1')],
 'CH2': [(0, 2 * Q, 'D1'), (2 * Q, Q, 'A1'), (3 * Q, E, 'D1'), (3 * Q + E, E, 'G1')],
 'CH2b': [(0, 2 * Q, 'D1'), (2 * Q, Q, 'A1'), (3 * Q, E, 'D1'), (3 * Q + E, E, 'C1')],
 'CH2e': [(0, 2 * Q, 'D1'), (2 * Q, Q, 'A1'), (3 * Q, E, 'A1'), (3 * Q + E, E, 'F#1')],
 'CH3': [(0, Q, 'A1'), (Q, E, 'E1'), (Q + E, E, 'A1'), (2 * Q, Q, 'G1'), (3 * Q, E, 'G1'), (3 * Q + E, E, 'D1')],
 'CH4': [(0, H3, 'E1'), (H3, H3, 'D1'), (2 * H3, H3, 'C1')],
 'CH7': [(0, Q, 'A1'), (Q, Q, 'E1'), (2 * Q, Q, 'C1'), (3 * Q, Q, 'G1')],
 'CH8': [(0, Q, 'C1'), (Q, Q, 'G1'), (2 * Q, T, 'E1'), (2 * Q + T, T, 'D1'), (2 * Q + 2 * T, T, 'C1')],
 'LG1': [(0, Q, 'B0'), (2 * Q, Q, 'G1'), (3 * Q + E, E, 'C1')],
 'LG2': [(0, T, 'D1'), (2 * Q, E, 'B0'), (2 * Q + E, E, 'D1'), (3 * Q, E, 'F#1'), (3 * Q + E, E, 'C1')],
 'TG1': [(0, ET, 'B0'), (ET, ET, 'B1'), (2 * ET, ET, 'A1'), (2 * Q, ET, 'G1'), (2 * Q + ET, ET, 'F#1'), (2 * Q + 2 * ET, ET, 'E1')],
 'TG2': [(0, ET, 'B0'), (ET, ET, 'D1'), (2 * ET, ET, 'F#1'), (2 * Q, ET, 'G1'), (2 * Q + ET, ET, 'A1'), (2 * Q + 2 * ET, ET, 'F#1')],
 'U1': [(0, Q, 'B0'), (Q, ET, 'B1'), (Q + ET, ET, 'A1'), (Q + 2 * ET, ET, 'F#1'), (2 * Q, Q, 'G1'), (3 * Q, E, 'F#1'), (3 * Q + E, E, 'C1')],
 'WE': [(0, 3 * E, 'E1'), (3 * E, E, 'B1'), (2 * Q, 3 * E, 'E1'), (3 * Q + E, E, 'E1')],
 'WD': [(0, 3 * E, 'D1'), (3 * E, E, 'A1'), (2 * Q, 3 * E, 'D1'), (3 * Q + E, E, 'D1')],
 'WC': [(0, 3 * E, 'C1'), (3 * E, E, 'G1'), (2 * Q, 3 * E, 'C1'), (3 * Q + E, E, 'C1')],
 'WB': [(0, 3 * E, 'B0'), (3 * E, E, 'F#1'), (2 * Q, 3 * E, 'B0'), (3 * Q + E, E, 'D1')],
 'END': [(0, 4 * Q, 'B0')],
}
# the bass leads the trade alone (Schism-style): its own riff, 8th-note triplets on beat 2, quarter-triplet descent
BASS_SOLO = {
 'LB1': [(0, Q, 'B0'), (Q, ET, 'B1'), (Q + ET, ET, 'A1'), (Q + 2 * ET, ET, 'F#1'), (2 * Q, Q, 'G1'), (3 * Q, E, 'F#1'), (3 * Q + E, E, 'C1')],
 'LB2': [(0, T, 'D1'), (T, T, 'C1'), (2 * T, T, 'B0'), (3 * Q, E, 'F#1'), (3 * Q + E, E, 'C1')],
 'LB3': [(0, H3, 'G1'), (H3, H3, 'A1'), (2 * H3, H3, 'C1')],
}
BASS_SOLO_H = {'LB1': [(0, 'B5'), (8, 'G5'), (12, 'B5')], 'LB2': [(0, 'D5'), (8 / 3, 'C5'), (16 / 3, 'B5')],
               'LB3': [(0, 'G5'), (16 / 3, 'A5'), (32 / 3, 'C5')]}

H = {}
PLAN = {}            # bar -> riff name (rhythm guitar)
def play(bar, name, bass=True, guitar=True, label=True, bname=None):
    PLAN[bar] = name
    if guitar:
        riff(rg, bar, R[name], PC, ring=name.startswith(('CH', 'W', 'END', 'P4')), label=label)
    if bass:
        line(ba, bh, bar, BR[bname or name], vel=111)
    hh = []
    for p, ln, nm, k in R[name]:
        c = CHORD_OF.get(nm, nm)
        if not hh or hh[-1][1] != c: hh.append((p / 105, c))
    if hh[0][0] > 0: hh.insert(0, (0, hh[0][1]))
    H[bar] = hh

# ---------------- drums: straight 4/4 hat and kick under the triplets ----------------
K_, SN, SS, HAT, OHAT, RIDE, BELL, CRASH, CHINA, T1, T2, T3 = 36, 38, 37, 42, 46, 51, 53, 49, 52, 48, 45, 41
DR = Drums(Q)
def kit(bar, feel='straight', cym=HAT, crash=False, kick_from_guitar=True, extra=None, fill=None, eighths=True):
    """feel: 'straight' (snare 2 and 4) or 'half' (snare on 3). Hats stay straight: eighths in beats without triplet hits,
    quarters in beats where the kick follows a triplet."""
    b0 = BS(bar)
    kicks = {0}
    if kick_from_guitar:
        kicks |= {e['start'] - b0 for e in rg.ev if b0 <= e['start'] < b0 + 4 * Q and e['vel'] >= 127}
    if extra: kicks |= set(extra)
    for k in kicks: DR.hit(b0 + k, K_, 111)
    sn = [Q, 3 * Q] if feel == 'straight' else [2 * Q]
    for p in sn:
        if fill and p >= 3 * Q: continue
        DR.hit(b0 + p, SN, 111)
    for beat in range(4):
        if fill and beat == 3: continue
        trip = any((k % 105) and beat * Q <= k < (beat + 1) * Q for k in kicks)
        DR.hit(b0 + beat * Q, cym, 95 if beat % 2 == 0 else 79)
        if eighths and not trip: DR.hit(b0 + beat * Q + E, cym, 63)
    if crash: DR.hit(b0, CRASH, 127)
    if fill == 'trip':      # 8th-note-triplet tom fill on beat 4
        for i, g in enumerate([T1, T2, T3]): DR.hit(b0 + 3 * Q + i * ET, g, 111)
    elif fill == 'trip2':   # two beats of 8th-note triplets
        for i, g in enumerate([SN, SN, T1, T1, T2, T3]): DR.hit(b0 + 2 * Q + i * ET, g, 95 + 16 * (i % 3 == 0))
    elif fill == 'snare8':
        for i in range(4): DR.hit(b0 + 2 * Q + i * E, SN, 79 + 16 * i)

# ================= Intro 1-8: clean motif alone, sonar = ride bell on half-note triplets =================
line(cg, chd, INTRO, MOTIF[:-1] + [(3 * Q, Q + 2 * Q, 'F#3')], vel=95, ring=True)
line(cg, chd, INTRO + 2, MOTIF[:-1] + [(3 * Q, Q + Q, 'F#3')], vel=95, ring=True)
line(cg, chd, INTRO + 3, [(0, H3, 'G3'), (H3, H3, 'A3'), (2 * H3, H3, 'C4')], vel=95, ring=True)
for k in range(4):
    for i in range(3): DR.hit(BS(INTRO + k) + i * H3, BELL, 79 if i else 95)
    H[INTRO + k] = [(0, 'B5')]
H[INTRO + 1] = [(0, 'B5'), (8, 'D5')]; H[INTRO + 3] = [(0, 'G5'), (16 / 3, 'A5'), (32 / 3, 'C5')]
riff(rg, INTRO + 1, [(3 * Q + E, E, 'B5', 'm')], PC); riff(rg, INTRO + 3, [(3 * Q, E, 'B5', 'm')], PC)   # the cable creaks (dead scratches)
for k, nm in enumerate(['CH1', 'CH2', 'CH1', 'C1']):
    bar = INTRO + 4 + k
    play(bar, nm, bname='CH2b' if k == 1 else None)
    kit(bar, 'half', cym=RIDE, crash=(k == 0), fill='trip2' if k == 3 else None)
line(cg, chd, INTRO + 4, MOTIF[:-1] + [(3 * Q, Q + 2 * Q, 'F#3')], vel=95, ring=True)
line(cg, chd, INTRO + 6, MOTIF, vel=95, ring=True)
line(cg, chd, INTRO + 7, [(0, H3, 'B3'), (H3, H3, 'C4'), (2 * H3, H3, 'E4')], vel=95, ring=True)

# ================= Descent riff 9-16: A B A C, then the same with hits/rests/accents moved =================
for k, nm in enumerate(['A1', 'B1', 'A2', 'C1', 'A3', 'B2', 'A4', 'C2']):
    bar = RIFF + k
    play(bar, nm)
    kit(bar, crash=(k in (0, 4)), cym=CHINA if nm.startswith('C') else HAT, fill='trip' if k == 7 else None)

# ================= Verses: small and spacious, vocal in the gaps =================
VERSE1 = ['VA', 'VB', 'VC', 'VD', 'VA', 'VB', 'VC2', 'VD2']
VERSE2 = ['VA2', 'VB', 'VC', 'VD', 'VA2', 'VB', 'VC2', 'VD2']
def verse(b0, plan):
    for k, nm in enumerate(plan):
        play(b0 + k, nm)
        kit(b0 + k, crash=(k == 0), fill='trip' if k == 7 else None, eighths=(k % 4 != 3))
verse(V1, VERSE1); verse(V2, VERSE2)
L1 = [(0, E, 'B3'), (E, E, 'B3'), (2 * E, Q, 'D4'), (4 * E, E, 'B3'), (5 * E, E, 'A3'), (6 * E, E, 'F#3'), (4 * Q, 2 * Q, 'B3')]
L2a = [(0, E, 'D4'), (E, E, 'B3'), (Q, Q, 'A3'), (2 * Q, E, 'B3'), (2 * Q + E, E, 'D4'), (3 * Q, E, 'E4'), (3 * Q + E, E, 'D4'), (4 * Q, H3, 'E4')]
L2b = [(0, E, 'D4'), (E, E, 'B3'), (Q, Q, 'A3'), (2 * Q + E, E, 'D4'), (3 * Q, E, 'E4'), (3 * Q + E, E, 'D4'), (4 * Q, H3, 'E4')]
L3 = [(0, E, 'B3'), (E, E, 'D4'), (Q, Q, 'E4'), (2 * Q, E, 'D4'), (2 * Q + E, E, 'B3'), (3 * Q, E, 'A3'), (4 * Q, 2 * Q, 'B3')]
L4 = [(0, Q, 'D4'), (Q, Q, 'B3'), (2 * Q, Q, 'A3'), (3 * Q, Q, 'B3'), (4 * Q, H3 * 2, 'G3')]
def sing(bar, toks, text):
    V.sing([(BS(bar) + p, ln, m) for p, ln, m in toks], text)
sing(V1, L1, 'Bolt the hatch, the steel goes cold')
sing(V1 + 2, L2a, 'two of us in an i-ron ball')
sing(V1 + 4, L3, 'ca-ble creaks a mile a-bove')
sing(V1 + 6, L4, 'down, and down, and down')
sing(V2, L1, 'Bulb by bulb the lamps go out')
sing(V2 + 2, L2b, 'sta-tic on the ra-di-o')
sing(V2 + 4, L3, 'breath-ing loud and breath-ing slow')
sing(V2 + 6, L4, 'down, and down, and down')

# ================= Pre-choruses: straight eighths -> quarter-note triplets (vocal too) -> stop =================
PRE_A = [(0, Q, 'G3'), (Q, E, 'G3'), (Q + E, Q + E, 'C4'), (3 * Q, Q, 'G3'), (4 * Q, Q, 'A3'), (5 * Q, E, 'A3'), (5 * Q + E, 2 * Q + E, 'D4')]
PRE_B = [(0, T, 'E4'), (T, T, 'B3'), (2 * T, T, 'G3'), (3 * T, T, 'A3'), (4 * T, T, 'F#3'), (5 * T, T, 'D4'), (4 * Q, 2 * H3, 'G3')]
for b0 in (P1, P2):
    for k, nm in enumerate(['P1', 'P2', 'P3', 'P4']):
        play(b0 + k, nm)
    kit(b0, crash=True); kit(b0 + 1, fill='snare8')
    kit(b0 + 2, cym=RIDE)
    for i in range(6): DR.hit(BS(b0 + 2) + i * T, SN, 79 + 16 * (i % 3 == 0))   # snare on the quarter-note triplets
    DR.hit(BS(b0 + 3), [K_, CRASH], 127)                                          # stop-time
    for i in range(3): DR.hit(BS(b0 + 3) + 3 * Q + i * ET, SN, 95 + 16 * i)       # 8th-triplet pickup into the chorus
    sing(b0, PRE_A, 'Count the fath-oms, count the dark')
    sing(b0 + 2, PRE_B, 'hold my hand and hold your breath')

# ================= Choruses (half-time): the motif is the sung hook =================
HOOK = [(0, T, 'B3'), (T, T, 'C4'), (2 * T, T, 'B3'), (2 * Q, E, 'A3'), (2 * Q + E, E, 'G3'), (3 * Q, 3 * Q, 'F#3')]
CL2 = [(0, Q, 'A3'), (Q, E, 'A3'), (Q + E, E, 'B3'), (2 * Q, Q, 'D4'), (3 * Q, Q, 'B3'), (4 * Q, H3, 'E4'), (4 * Q + H3, H3, 'D4'), (4 * Q + 2 * H3, H3, 'C4')]
CL4 = [(0, Q, 'B3'), (Q, Q, 'A3'), (2 * Q, E, 'G3'), (2 * Q + E, Q + E, 'E4'), (4 * Q, E, 'D4'), (4 * Q + E, 3 * E, 'C4')]
CHORUS = ['CH1', 'CH2', 'CH3', 'CH4', 'CH1', 'CH2', 'CH7', 'CH8']
def chorus(b0, l2, l4, lead=False):
    for k, nm in enumerate(CHORUS):
        play(b0 + k, nm)
        kit(b0 + k, 'half', cym=RIDE, crash=(k in (0, 4)), fill='trip2' if k == 7 else None)
    sing(b0, HOOK, 'Deep-er than the light goes'); sing(b0 + 2, CL2, l2)
    sing(b0 + 4, HOOK, 'deep-er than the light goes'); sing(b0 + 6, CL4, l4)
    if lead:     # final chorus: lead doubles the hook an octave up
        for b in (b0, b0 + 4): line(lg, lh, b, [(p, ln, N(m) + 12) for p, ln, m in HOOK], vel=95)
chorus(C1, 'down where the black is cold and slow', 'hold on, the floor is close')
chorus(C2, 'down where the lamps are fail-ing slow', 'hold tight, the floor is close')

# ================= Trade 57-68 (4/4): bass leads alone, guitar takes it, beat-by-beat, unison =================
for k, nm in enumerate(['LB1', 'LB2', 'LB1', 'LB3']):
    bar = TRADE + k
    line(ba, bh, bar, BASS_SOLO[nm], vel=111); H[bar] = BASS_SOLO_H[nm]; PLAN[bar] = nm
    b0 = BS(bar)
    for p, ln, m in BASS_SOLO[nm]:
        if p % Q == 0: DR.hit(b0 + p, K_, 111)
    for beat in range(4): DR.hit(b0 + beat * Q, T3, 95 if beat % 2 == 0 else 63)   # floor-tom pulse
    DR.hit(b0 + 2 * Q, SS, 79)
    if k == 0: DR.hit(b0, CRASH, 111)
riff(rg, TRADE + 1, [(2 * Q + E, E, 'B5', 'm')], PC); riff(rg, TRADE + 3, [(3 * Q + E, E, 'B5', 'm')], PC)
for k, nm in enumerate(['LG1', 'LG2', 'LG1', 'C1']):
    bar = TRADE + 4 + k
    if nm == 'C1':
        PLAN[bar] = nm; riff(rg, bar, R['C1'], PC); H[bar] = [(0, 'G5'), (16 / 3, 'A5'), (32 / 3, 'C5')]
        line(ba, bh, bar, [(0, Q, 'G1')], vel=111)
    else:
        play(bar, nm)
    kit(bar, crash=(k == 0), cym=RIDE)
for k, nm in enumerate(['TG1', 'TG2']):
    bar = TRADE + 8 + k
    play(bar, nm); kit(bar, kick_from_guitar=False, extra=[2 * Q], cym=HAT, eighths=False)
    H[bar] = {'TG1': [(0, 'B5'), (8, 'G5'), (12, 'D5'), (12 + 4 / 3, 'C5'), (12 + 8 / 3, 'B5')],
              'TG2': [(0, 'B5'), (4, 'G5'), (12, 'E5'), (12 + 4 / 3, 'D5'), (12 + 8 / 3, 'C5')]}[nm]
for k, nm in enumerate(['U1', 'U1']):
    bar = TRADE + 10 + k
    play(bar, nm); kit(bar, crash=(k == 0), cym=CHINA, fill='trip' if k == 1 else None)

# ================= Bridge 69-76 (half-time): the floor; clean quarter-note-triplet arpeggios = the living light =================
ARP = {'WE': ['B3', 'E4', 'G4', 'E4', 'B3', 'G3'], 'WD': ['A3', 'D4', 'F#4', 'D4', 'A3', 'F#3'],
       'WC': ['G3', 'C4', 'E4', 'C4', 'G3', 'E3'], 'WB': ['F#3', 'B3', 'D4', 'B3', 'F#3', 'D3']}
for k, nm in enumerate(['WE', 'WD', 'WC', 'WB', 'WE', 'WD', 'WC', 'WB']):
    bar = BRIDGE + k
    play(bar, nm, guitar=(k >= 4))
    notes = ARP[nm] if k < 4 else ARP[nm][::-1]
    line(cg, chd, bar, [(i * T, T, notes[i]) for i in range(6)], vel=95 if i % 3 == 0 else 79, ring=True)
    b0 = BS(bar)
    DR.hit(b0, K_, 111); DR.hit(b0 + 2 * Q, SS if k < 4 else SN, 95)
    for beat in range(4): DR.hit(b0 + beat * Q, RIDE if k >= 4 else HAT, 79)
    if k == 7:
        for i, g in enumerate([T1, T2, T3]): DR.hit(b0 + 3 * Q + i * ET, g, 111)
H[BRIDGE] = [(0, 'Em')]; H[BRIDGE + 1] = [(0, 'D')]; H[BRIDGE + 2] = [(0, 'C')]; H[BRIDGE + 3] = [(0, 'Bm')]
for k in range(4, 8): H[BRIDGE + k] = H[BRIDGE + k - 4]
BRL = [((BRIDGE, [(0, H3, 'B3'), (H3, H3, 'G3'), (2 * H3, H3, 'E3'), (4 * Q, Q, 'F#3'), (5 * Q, Q, 'A3'), (6 * Q, E, 'A3'), (6 * Q + E, Q + E, 'D4')]), 'Silt like snow, we touch the floor'),
       ((BRIDGE + 2, [(0, Q, 'G3'), (Q, Q, 'G3'), (2 * Q, Q, 'C4'), (3 * Q, Q, 'C4'), (4 * Q, 2 * Q, 'B3')]), 'ev-ery lamp is dead'),
       ((BRIDGE + 4, [(0, E, 'B3'), (E, E, 'B3'), (Q, Q, 'E4'), (2 * Q, E, 'D4'), (2 * Q + E, Q + E, 'B3'), (4 * Q, Q, 'A3'), (5 * Q, Q, 'D4'), (6 * Q, 2 * Q, 'F#3')]), 'then a spark of blue is burn-ing'),
       ((BRIDGE + 6, [(0, H3, 'G3'), (H3, H3, 'E3'), (2 * H3, H3, 'C4'), (4 * Q, Q, 'B3'), (5 * Q, Q, 'D4'), (6 * Q, Q, 'F#3'), (7 * Q, Q, 'B3')]), 'light the sun has nev-er made')]
for (bar, toks), txt in BRL: sing(bar, toks, txt)

# ================= Solo 77-84 over the descent riff (lead develops the motif; chord tones on each triplet) =================
SOLO_L = {
 0: [(0, T, 'B4'), (T, T, 'C5'), (2 * T, T, 'B4'), (2 * Q, E, 'F#4'), (2 * Q + E, E, 'A4'), (3 * Q, Q, 'D5')],
 1: [(0, 2 * Q, 'D5'), (2 * Q, T, 'A4'), (2 * Q + T, T, 'G4'), (2 * Q + 2 * T, T, 'F#4')],
 2: [(0, 2 * Q, 'E5'), (2 * Q, E, 'D5'), (2 * Q + E, E, 'B4'), (3 * Q, Q, 'D5')],
 3: [(0, H3, 'B4'), (H3, H3, 'C5'), (2 * H3, H3, 'E5')],
 4: [(0, T, 'B4'), (T, T, 'C5'), (2 * T, T, 'D5'), (2 * Q, E, 'F#4'), (2 * Q + E, E, 'A4'), (3 * Q, Q, 'B4')],
 5: [(0, 2 * Q, 'D5'), (2 * Q, T, 'E5'), (2 * Q + T, T, 'E5'), (2 * Q + 2 * T, T, 'D5')],
 6: [(0, T, 'F#4'), (T, T, 'G4'), (2 * T, T, 'F#4'), (2 * Q, Q, 'A4'), (3 * Q, Q, 'A4')],
 7: [(0, H3, 'G4'), (H3, H3, 'F#4'), (2 * H3, H3, 'E4')],
}
for k, nm in enumerate(['A1', 'B1', 'A2', 'C1', 'A3', 'B2', 'A4', 'C2']):
    bar = SOLO + k
    play(bar, nm)
    kit(bar, cym=RIDE, crash=(k in (0, 4)), fill='trip2' if k == 7 else None)
    line(lg, lh, bar, SOLO_L[k], vel=111)

chorus(CF, 'here where the dark is burn-ing blue', 'first light, a liv-ing glow', lead=True)

# ================= Reprise 93-96: the motif on lead over its own chord rhythm, answered by the descent riff =================
for k, nm in enumerate(['CH1', 'B1', 'CH1', 'C1']):
    bar = REP + k
    play(bar, nm); kit(bar, crash=(k == 0), cym=CHINA if k % 2 == 0 else HAT, fill='trip' if k == 3 else None)
line(lg, lh, REP, [(p, ln, N(m) + 12) for p, ln, m in MOTIF], vel=111)
line(lg, lh, REP + 2, [(p, ln, N(m) + 12) for p, ln, m in MOTIF], vel=111)
line(lg, lh, REP + 3, [(0, H3, 'B4'), (H3, H3, 'C5'), (2 * H3, H3, 'E5')], vel=111)

# ================= Outro 97-104 (half-time): clean motif, last sung hook, final B5 =================
for k, nm in enumerate(['CH1', 'CH2', 'CH1', 'C1', 'CH1', 'CH2', 'CH4', 'END']):
    bar = OUTRO + k
    play(bar, nm, guitar=(k >= 2), bname={1: 'CH2b', 5: 'CH2e'}.get(k))
    if k < 7: kit(bar, 'half', cym=RIDE, crash=(k in (0, 4)), fill='trip2' if k == 6 else None, eighths=(k < 4))
    else: DR.hit(BS(bar), [K_, CRASH], 127)
for b in (OUTRO, OUTRO + 2): line(cg, chd, b, MOTIF[:-1] + [(3 * Q, Q + 2 * Q, 'F#3')], vel=95, ring=True)
line(cg, chd, OUTRO + 3, [(0, H3, 'B3'), (H3, H3, 'C4'), (2 * H3, H3, 'E4')], vel=95, ring=True)
sing(OUTRO + 4, HOOK, 'deep-er than the light goes')
line(cg, chd, OUTRO + 6, [(0, H3, 'E4'), (H3, H3, 'D4'), (2 * H3, H3, 'C4')], vel=79, ring=True)
line(cg, chd, OUTRO + 7, [(0, 4 * Q, 'B3')], vel=79, ring=True)
line(lg, lh, OUTRO + 7, [(0, 4 * Q, 'F#4')], vel=95)

assert len(H) == NB, sorted(set(range(1, NB + 1)) - set(H))
DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Bathyscaphe', TEMPO,
      [(rg, 30, 0, False, 0), (lg, 29, 1, False, 0), (cg, 27, 2, False, 0), (ba, 34, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
