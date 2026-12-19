"""Song 02 (2026-12-19): 'Sunroof Over the A7' - upbeat heartland / garage pop-rock storytelling song in D major, 132 BPM,
101 bars (97 x 4/4 + 4 x 2/4 stop-bars = 99 4/4-equivalents) = 3:00.0.
Key: D major (D E F# G A B C#; chords D, A, Bm7, G, Em7, Asus4, F#m7 - big open low-D ringing voicings).
Tuning: Drop D acoustic + Drop D electric rhythm (E4 B3 G3 D3 A2 D2), standard lead, Drop D 4-string bass (G2 D2 A1 D1), organ, voice, drums.
Docs: Real Rhythm Guitar (Lizzio) 111/79/47 three-level strumming + dead-note chucks; Sixteenth-Note Permutations (acoustic jangle cells,
electric off-beat 'a'/'&' stabs); Understanding Meter (simple quadruple 4/4 punctuated by 2/4 stop-bars); Slow Triplets (quarter-note-triplet
vocal/organ lift into the final chorus).
Story: two old friends buy a battered 1998 station wagon with a stuck-open sunroof and drive north up the coastal A-7 at dusk,
outrunning a summer squall, tossing cassettes onto the dash and laughing through the rain."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, chord as cput, S

TEMPO = 132
SCALE = [2, 4, 6, 7, 9, 11, 1]          # D E F# G A B C#
DROPD = [64, 59, 55, 50, 45, 38]        # E4 B3 G3 D3 A2 D2 (high -> low)
STD   = [64, 59, 55, 50, 45, 40]
BASSD = [43, 38, 33, 26]                # G2 D2 A1 D1
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '02_Sunroof_Over_the_A7_pop-rock_D-major_drop-D.gp5')

reset(); SEC = {}
def sec(name, n, meter='4/4'):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter=meter)

sec('Intro: four hundred euros', 4)                     # 1-4
sec('Verse 1: the 98 wagon', 12)                        # 5-16
sec('Stop 1 (2/4)', 1, '2/4')                           # 17
sec('Pre-chorus 1: lightning in the mirror', 4)         # 18-21
sec('Chorus 1: sunroof over the A7', 12)                # 22-33
sec('Verse 2: cassettes on the dash', 12)               # 34-45
sec('Stop 2 (2/4)', 1, '2/4')                           # 46
sec('Pre-chorus 2: static on the radio', 4)             # 47-50
sec('Chorus 2: outrun the summer storm', 12)            # 51-62
sec('Stop 3 (2/4)', 1, '2/4')                           # 63
sec('Bridge: bass break & trade past Calpe', 12)        # 64-75
sec('Lift: quarter-note triplets', 4)                   # 76-79
sec('Stop 4 (2/4)', 1, '2/4')                           # 80
sec('Final chorus: all the way', 12)                    # 81-92
sec('Outro: tail lights north', 9)                      # 93-101
NB = len(gpcore.BARS); assert NB == 101
INTRO, V1, ST1, P1, C1, V2, ST2, P2, C2, ST3, BRG, LIFT, ST4, CF, OUTRO = SEC.values()
STOPS = (ST1, ST2, ST3, ST4)

ac = TrackBuilder(DROPD, 'Acoustic Guitar (Drop D)')
el = TrackBuilder(DROPD, 'Electric Rhythm Guitar (Drop D)')
ld = TrackBuilder(STD, 'Lead Guitar (Standard)')
og = TrackBuilder(STD, 'Organ')
ba = TrackBuilder(BASSD, 'Pick Bass (Drop D)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 2)
lh = Hand(ld, 2, 14, 5)
oh = Hand(og, 0, 15, 5)
V  = Voice(vo, Hand(vo, 0, 14, 4))

AC_SH = {   # open ringing Drop D voicings (no internal semitones)
    'D':     ac.shape([2, 3, 2, 0, 'x', 0]),      # D2 D3 A3 D4 F#4
    'A':     ac.shape([0, 2, 2, 2, 0, 'x']),      # A2 E3 A3 C#4 E4
    'Bm7':   ac.shape([2, 0, 2, 0, 2, 'x']),      # B2 D3 A3 B3 F#4
    'G':     ac.shape([3, 0, 0, 0, 'x', 5]),      # G2 D3 G3 B3 G4
    'Em7':   ac.shape([0, 3, 0, 2, 2, 'x']),      # B2 E3 G3 D4 E4
    'Asus4': ac.shape([0, 3, 2, 2, 0, 'x']),      # A2 E3 A3 D4 E4
    'F#m7':  ac.shape([0, 2, 2, 4, 4, 'x']),      # C#3 F#3 A3 C#4 E4
}
EL_SH = {
    'D':     el.shape(['x', 'x', 2, 0, 0, 0]),    # D2 A2 D3 A3
    'A':     el.shape(['x', 'x', 2, 2, 0, 'x']),  # A2 E3 A3
    'Bm7':   el.shape(['x', 'x', 4, 4, 2, 'x']),  # B2 F#3 B3
    'G':     el.shape(['x', 'x', 'x', 5, 5, 5]),  # G2 D3 G3
    'Em7':   el.shape(['x', 'x', 4, 2, 2, 'x']),  # B2 E3 B3
    'Asus4': el.shape(['x', 'x', 2, 0, 0, 'x']),  # A2 D3 A3
    'F#m7':  el.shape(['x', 'x', 2, 4, 4, 'x']),  # C#3 F#3 A3
}
OG_SH = {
    'D':     og.shape([2, 3, 2, 0, 'x', 'x']),    # D3 A3 D4 F#4
    'A':     og.shape([0, 2, 2, 2, 'x', 'x']),    # E3 A3 C#4 E4
    'Bm7':   og.shape([2, 0, 2, 4, 'x', 'x']),    # F#3 A3 B3 F#4
    'G':     og.shape([3, 3, 0, 0, 'x', 'x']),    # D3 G3 D4 G4
    'Em7':   og.shape([0, 3, 0, 2, 'x', 'x']),    # E3 G3 D4 E4
    'Asus4': og.shape([0, 3, 2, 2, 'x', 'x']),    # E3 A3 D4 E4
    'F#m7':  og.shape([0, 2, 2, 4, 'x', 'x']),    # F#3 A3 C#4 E4
}
OG_POOL = {'G': ['G4', 'B4', 'D5'], 'A': ['A4', 'C#5', 'E5'], 'Bm7': ['B4', 'D5', 'F#5'], 'Asus4': ['A4', 'D5', 'E5']}

H = {}
def seth(start, prog):
    for i, ch in enumerate(prog):
        H[start + i] = ch if isinstance(ch, list) else [(0, ch)]
seth(INTRO, ['D', 'A', 'Bm7', 'G'])
VP = ['D', 'A', 'Bm7', 'G', 'D', 'A', 'Em7', 'Asus4', 'G', 'D', 'Em7', 'Asus4']
PP = ['Em7', 'F#m7', 'G', 'Asus4']
CP = [[(0, 'D'), (14, 'A')], [(0, 'A'), (14, 'Bm7')], [(0, 'Bm7'), (14, 'G')], 'G',
      [(0, 'D'), (14, 'A')], [(0, 'A'), (14, 'Bm7')], [(0, 'Bm7'), (14, 'G')], 'G',
      'Em7', 'F#m7', 'G', 'Asus4']
for b in (V1, V2): seth(b, VP)
for b in (P1, P2): seth(b, PP)
for b in (C1, C2, CF): seth(b, CP)
for b in STOPS: seth(b, ['A'])
seth(BRG, ['Bm7', 'Bm7', 'G', 'G', 'Bm7', 'G', 'Em7', 'A', 'Bm7', 'F#m7', 'G', 'Asus4'])
seth(LIFT, ['G', 'A', 'Bm7', 'Asus4'])
seth(OUTRO, [[(0, 'D'), (14, 'A')], 'A', [(0, 'Bm7'), (14, 'G')], 'G', 'D', 'A', 'G', 'Asus4', 'D'])

def chord_for(bar, slot):
    ch = H[bar][0][1]
    for s_, c in H[bar]:
        if s_ <= slot: ch = c
    return ch
def blen(bar): return 8 if gpcore.BARS[bar - 1]['meter'] == '2/4' else 16

# ---------------- Acoustic: RRG three loudness levels 111 / 79 / 47 + dead chucks, 16th permutations ----------------
PAT_A = [(0, 2, 111, False), (2, 1, 47, False), (3, 1, 79, False), (4, 2, 111, False), (6, 2, 79, False),
         (8, 1, 47, True), (9, 1, 79, False), (10, 2, 111, False), (12, 2, 79, False), (14, 2, 111, False)]
PAT_B = [(0, 1, 111, False), (1, 1, 47, False), (2, 2, 79, False), (4, 2, 111, False), (6, 1, 47, False),
         (7, 1, 79, False), (10, 2, 111, False), (12, 2, 79, False), (14, 2, 111, False)]
PAT_C = [(0, 2, 111, False), (3, 1, 79, False), (4, 1, 47, True), (6, 2, 111, False), (8, 2, 79, False),
         (11, 1, 47, False), (12, 2, 111, False), (14, 2, 111, False)]
PAT_V = [(0, 2, 111, False), (2, 1, 47, False), (3, 1, 79, False), (4, 2, 111, False), (6, 1, 47, True),
         (10, 2, 111, False), (12, 2, 79, False), (14, 1, 47, False), (15, 1, 79, False)]   # rest 7-9 for bass
PAT_W = [(0, 3, 111, False), (3, 1, 79, False), (4, 1, 47, True), (5, 1, 79, False), (6, 2, 111, False),
         (10, 1, 79, False), (11, 1, 47, False), (12, 2, 111, False), (14, 1, 47, True), (15, 1, 79, False)]
PAT_T = [(8, 2, 111, False), (10, 1, 47, True), (11, 1, 79, False), (12, 2, 111, False), (14, 2, 79, False)]
PAT_ST = [(0, 2, 111, False), (2, 1, 47, True)]

def strum_bar(bar, pat):
    seen = set()
    for sl, ln, v, dead in pat:
        ch = chord_for(bar, sl)
        notes = [(s_, f, 'dead') for s_, f, _ in AC_SH[ch]] if dead else AC_SH[ch]
        txt = ch if (not dead and ch not in seen) else None
        if txt: seen.add(ch)
        cput(ac, bar, sl, ln, notes, vel=v, text=txt, accent=(v >= 111), ring=(not dead and ln >= 2))

for b in range(1, NB + 1):
    if b in STOPS: strum_bar(b, PAT_ST)
    elif b == NB: cput(ac, b, 0, 16, AC_SH['D'], vel=111, text='D', ring=True)
    elif BRG <= b < BRG + 4: continue                       # bass break: guitars out
    elif b in (BRG + 4, BRG + 6): strum_bar(b, PAT_T)       # bass leads first half
    elif V1 <= b < ST1 or V2 <= b < ST2: strum_bar(b, PAT_V if b % 4 != 3 else PAT_W)
    else: strum_bar(b, [PAT_A, PAT_B, PAT_A, PAT_C][(b - 1) % 4])

# ---------------- Electric rhythm (Drop D) ----------------
def el_drive(bar):
    ch0 = H[bar][0][1]
    cput(el, bar, 0, 4, EL_SH[ch0], vel=111, text=ch0, accent=True)
    cput(el, bar, 4, 2, EL_SH[ch0], vel=79, palm=True)
    cput(el, bar, 6, 4, EL_SH[ch0], vel=111)
    cput(el, bar, 10, 2, EL_SH[ch0], vel=79, palm=True)
    ch14 = chord_for(bar, 14)
    cput(el, bar, 14, 2, EL_SH[ch14], vel=111, text=(ch14 if ch14 != ch0 else None), accent=True)
def el_stabs(bar, cells):    # 16th-permutation off-beat stabs
    ch = H[bar][0][1]
    for k, sl in enumerate(cells):
        cput(el, bar, sl, 1, EL_SH[ch], vel=103 if k % 2 == 0 else 87, text=(ch if k == 0 else None), accent=(k == 0))
def el_ring(bar, vel=95):
    ch = H[bar][0][1]
    cput(el, bar, 0, 8, EL_SH[ch], vel=vel + 8, text=ch, ring=True)
    cput(el, bar, 8, 8, EL_SH[ch], vel=vel, ring=True)
el_ring(INTRO + 2); el_ring(INTRO + 3)
for i in range(12):
    el_stabs(V2 + i, [2, 6, 10, 14] if i % 2 == 0 else [3, 6, 11, 14])   # '& & & &' then 'a & a &' permutation
for P in (P1, P2):
    for b in range(P, P + 4):
        ch0 = H[b][0][1]
        for sl in range(0, 16, 2):
            cput(el, b, sl, 2, EL_SH[ch0], vel=(111 if sl in (0, 6, 12) else 79), palm=(sl not in (0, 6, 12)), text=(ch0 if sl == 0 else None))
for C in (C1, C2, CF):
    for b in range(C, C + 12): el_drive(b)
for b in STOPS:
    cput(el, b, 0, 2, EL_SH['A'], vel=127, text='A', accent=True)
for b in (BRG + 5, BRG + 7): el_drive(b)
for b in range(BRG + 8, BRG + 12): el_ring(b)
for b in range(LIFT, LIFT + 4): el_ring(b, 103)
for b in range(OUTRO, OUTRO + 4): el_drive(b)
for b in range(OUTRO + 4, OUTRO + 8): el_ring(b, 87)
cput(el, NB, 0, 16, EL_SH['D'], vel=111, text='D', ring=True)

# ---------------- Organ ----------------
def pad(bar, vel=79):
    L = blen(bar); pts = [s_ for s_, _ in H[bar]] + [L]
    for (s_, ch), e in zip(H[bar], pts[1:]):
        cput(og, bar, s_, e - s_, OG_SH[ch], vel=vel, ring=True)
for b in list(range(V2, ST2)) + list(range(BRG + 8, BRG + 12)) + list(range(OUTRO, NB + 1)): pad(b, 71)
for P in (P1, P2):
    for b in range(P, P + 4): pad(b, 79)
for C in (C1, C2, CF):
    for b in range(C, C + 12): pad(b, 87)
for i in range(4):     # Slow Triplets lift: quarter-note-triplet organ arpeggio
    b = LIFT + i; p = OG_POOL[H[b][0][1]]
    play(og, oh, b, ' '.join(f'{p[k]}:q3' for k in (0, 1, 2, 1, 2, 0)), 95 + 4 * i, ring=True)

# ---------------- Lead guitar ----------------
INTROL = ['F#4:2 A4:2 D5:4 A4:2 F#4:4 E4:2', 'C#5:4 A4:2 E4:4 A4:6', 'D5:2 B4:2 F#4:4 B4:2 D5:4 E5:2', 'D5:4 B4:4 G4:8']
for i in range(4):
    play(ld, lh, INTRO + i, INTROL[i], 103, ring=True)
    play(ld, lh, OUTRO + i, INTROL[i], 95, ring=True)
for C in (C1, C2, CF):
    play(ld, lh, C + 3,  'r:10 D5:2 B4:2 G4:2', 95)
    play(ld, lh, C + 7,  'r:10 B4:2 D5:2 B4:2', 95)
    play(ld, lh, C + 11, 'r:12 A4:2 E5:2', 95)
play(ld, lh, BRG + 5, 'r:10 D5:2 B4:2 G4:2', 103)
play(ld, lh, BRG + 7, 'r:10 C#5:2 E5:2 C#5:2', 103)
play(ld, lh, NB, 'F#4:4 A4:4 D5:8', 95, ring=True)

# ---------------- Voice & lyrics ----------------
VM = {'D': 'F#4:2 A4:2 F#4:2 D4:2 A4:4 r:4', 'A': 'E4:2 A4:2 C#5:2 A4:2 E4:4 r:4', 'Bm7': 'F#4:2 B4:2 D5:2 B4:2 F#4:4 r:4',
      'G3': 'G4:4 B4:2 D5:4 r:6', 'Em7': 'G4:2 B4:2 E4:2 G4:2 B4:4 r:4', 'Asus4': 'A4:4 E4:2 D4:4 r:6',
      'G5': 'B4:2 G4:2 D4:2 G4:2 B4:4 r:4', 'D2': 'A4:2 F#4:2 D4:2 F#4:2 A4:4 r:4'}
VORD = ['D', 'A', 'Bm7', 'G3', 'D', 'A', 'Em7', 'Asus4', 'G5', 'D2', 'Em7', 'Asus4']
VV1 = ['Four hun-dred eu-ros', 'nine-ty eight wag-on', 'roof stuck o-pen wide', 'we said yes',
       'Tape deck chews a song', 'back seat full of bags', 'sun-set on the bay', 'turn the key',
       'up the A-sev-en', 'wind-ows rolled down low', 'clouds stack in the west', 'grey and tall']
VV2 = ['Cas-settes on the dash', 'sev-en-ties and punk', 'rain drops on the glass', 'through the roof',
       'I-vo grabs a map', 'holds it o-ver-head', 'pa-per turns to pulp', 'we can\'t stop',
       'Wi-pers beat in time', 'with the ra-di-o', 'laugh-ing soaked to bone', 'drive it home']
for i in range(12):
    vsing(V, V1 + i, VM[VORD[i]], VV1[i])
    vsing(V, V2 + i, VM[VORD[i]], VV2[i])
PM = ['G4:4 B4:2 A4:4 G4:2 r:4', 'A4:4 C#5:2 A4:4 F#4:2 r:4', 'B4:4 D5:2 B4:4 G4:2 r:4', 'A4:4 E4:4 D4:4 r:4']
for P, w in ((P1, ['Light-ning in the', 'mir-ror flash-ing', 'step on it and', 'don\'t look back']),
             (P2, ['Sta-tic on the', 'ra-di-o now', 'I-vo turns it', 'way up loud'])):
    for i in range(4): vsing(V, P + i, PM[i], w[i])
def sing_chorus(bar, tag):
    vsing(V, bar,      'A4:2 A4:2 F#4:2 A4:2 D5:2 A4:2 r:4', 'Sun-roof o-pen to the')
    vsing(V, bar + 1,  'C#5:2 A4:2 E4:2 A4:2 C#5:2 E5:2 r:4', 'rain on the A-sev-en')
    vsing(V, bar + 2,  'D5:2 B4:2 F#4:2 B4:2 D5:2 B4:2 r:4', 'north-bound with the ra-dio')
    vsing(V, bar + 3,  'D5:4 B4:2 G4:4 r:6', 'loud and wide')
    vsing(V, bar + 4,  'A4:2 A4:2 F#4:2 A4:2 D5:2 A4:2 r:4', 'cas-settes slid-ing on the')
    vsing(V, bar + 5,  'C#5:2 A4:2 E4:2 A4:2 C#5:2 E5:2 r:4', 'dash-board in the dark-ness')
    vsing(V, bar + 6,  'D5:2 B4:2 F#4:2 B4:2 D5:2 B4:2 r:4', 'laugh-ing, six-teen a-gain')
    vsing(V, bar + 7,  'D5:4 B4:2 G4:4 r:6', 'drive all night')
    vsing(V, bar + 8,  'G4:2 B4:2 E5:2 D5:2 B4:4 r:4', 'Out-run the sum-mer')
    vsing(V, bar + 9,  'C#5:2 A4:2 F#4:2 A4:2 C#5:4 r:4', 'storm on the high-way')
    vsing(V, bar + 10, 'B4:4 D5:2 B4:4 r:6', tag)
    vsing(V, bar + 11, 'A4:4 E4:4 D4:4 r:4', 'sun-roof sky')
sing_chorus(C1, 'wet and wild'); sing_chorus(C2, 'rain or shine'); sing_chorus(CF, 'all the way')
BRV = [('F#4:2 B4:2 D5:2 B4:2 F#4:4 r:4', 'Be-ni-dorm be-hind'), ('G4:2 B4:2 D5:2 B4:2 G4:4 r:4', 'Cal-pe rock in fog'),
       ('E4:2 G4:2 B4:2 G4:2 E4:4 r:4', 'thun-der rolls a-way'), ('E4:4 A4:2 C#5:4 r:6', 'sky turns gold'),
       ('D5:2 B4:2 F#4:2 B4:2 D5:4 r:4', 'one more tape to flip'), ('C#5:2 A4:2 F#4:2 E4:2 F#4:4 r:4', 'one more town to pass'),
       ('D5:2 B4:2 G4:2 B4:2 D5:4 r:4', 'drip-ping through the roof'), ('E5:4 D5:2 A4:4 r:6', 'we don\'t care')]
for i, (m, w) in enumerate(BRV): vsing(V, BRG + 4 + i, m, w)
vsing(V, LIFT,     'B4:q3 D5:q3 B4:q3 G4:q3 B4:q3 D5:q3', 'hold on to the steer-ing')
vsing(V, LIFT + 1, 'C#5:q3 E5:q3 C#5:q3 A4:q3 C#5:q3 E5:q3', 'wheel and sing it to the')
vsing(V, LIFT + 2, 'D5:q3 F#5:q3 D5:q3 B4:q3 D5:q3 F#5:q3', 'storm, we\'re fly-ing home-ward')
vsing(V, LIFT + 3, 'E5:q3 D5:q3 A4:q3 E5:8', 'through the sun-roof')
vsing(V, OUTRO + 4, 'A4:4 F#4:4 D4:8', 'sun-roof sky')
vsing(V, OUTRO + 6, 'B4:4 G4:4 D4:8', 'A-sev-en')

# ---------------- Bass: root/5th drive, melodic fills in guitar rests, bridge bass break & trade ----------------
ROOT  = {'D': 'D1', 'A': 'A1', 'Bm7': 'B1', 'G': 'G1', 'Em7': 'E1', 'Asus4': 'A1', 'F#m7': 'F#1'}
FIFTH = {'D': 'A1', 'A': 'E1', 'Bm7': 'F#1', 'G': 'D2', 'Em7': 'B1', 'Asus4': 'E1', 'F#m7': 'C#2'}
THIRD = {'D': 'F#1', 'A': 'C#2', 'Bm7': 'D2', 'G': 'B1', 'Em7': 'G1', 'Asus4': 'D2', 'F#m7': 'A1'}
BREAK = {BRG:     'B1:3 F#1:1 B1:2 D2:2 r:2 A1:2 B1:2 F#1:2',
         BRG + 1: 'B1:2 D2:2 F#1:2 A1:2 B1:3 C#2:1 D2:2 A1:2',
         BRG + 2: 'G1:3 D2:1 G1:2 B1:2 r:2 A1:2 G1:2 D2:2',
         BRG + 3: 'G1:2 B1:2 D2:2 B1:2 G1:3 A1:1 B1:2 C#2:2',
         BRG + 4: 'B1:2 D2:2 F#1:2 A1:2 B1:4 F#1:4',
         BRG + 6: 'E1:2 G1:2 B1:2 D2:2 E1:4 B1:4'}
for b in range(1, NB + 1):
    ch0 = H[b][0][1]; r0, f0, t0 = ROOT[ch0], FIFTH[ch0], THIRD[ch0]
    if b in BREAK: play(ba, bh, b, BREAK[b], 119)
    elif b in STOPS: play(ba, bh, b, f'{r0}:2 r:2 {t0}:2 {f0}:1 {t0}:1', 111)   # fill into the stop-bar rest
    elif b == NB: play(ba, bh, b, 'D1:16', 103)
    elif b <= INTRO + 1: play(ba, bh, b, f'{r0}:8 r:4 {f0}:4', 95)
    elif V1 <= b < ST1 or V2 <= b < ST2:
        play(ba, bh, b, f'{r0}:4 r:2 {f0}:2 {t0}:2 {f0}:2 {r0}:2 {f0}:2', 103)
    elif len(H[b]) > 1:
        r14 = ROOT[H[b][1][1]]
        play(ba, bh, b, f'{r0}:3 r:1 {f0}:2 {r0}:2 r:2 {t0}:2 {f0}:2 {r14}:2', 111)
    elif LIFT <= b < ST4: play(ba, bh, b, f'{r0}:2 {r0}:2 {f0}:2 {r0}:2 {r0}:2 {t0}:2 {f0}:2 {r0}:2', 111)
    else: play(ba, bh, b, f'{r0}:3 r:1 {f0}:2 {r0}:2 {t0}:2 {f0}:2 {r0}:2 {f0}:2', 111)

# ---------------- Drums ----------------
DR = Drums(Q); dh = make_dh(DR)
CRASHB = (1, V1, P1, C1, V2, P2, C2, BRG, LIFT, CF, OUTRO)
FILLB = (4, V1 + 7, P1 + 3, C1 + 7, C1 + 11, V2 + 7, P2 + 3, C2 + 7, BRG + 7, BRG + 11, CF + 7, CF + 11, OUTRO + 3, OUTRO + 7)
for b in range(1, NB + 1):
    b0 = BS(b)
    if b in STOPS:
        dh(b0, [K_, CRASH], 127)
        for k, sl in enumerate((4, 5, 6, 7)): dh(b0 + sl * S, [SN] if k < 3 else [SN, K_], 87 + 8 * k)
        continue
    if b == NB: dh(b0, [K_, CRASH], 119); continue
    if b <= INTRO + 1:
        for sl in range(0, 16, 2): dh(b0 + sl * S, [HAT] + ([K_] if sl in (0, 8) else []), 79 if sl % 4 else 95)
        continue
    if BRG <= b < BRG + 4:                       # bass break: floor-tom & rim groove
        for sl in (0, 6, 10): dh(b0 + sl * S, [K_, T3], 103)
        for sl in (4, 12): dh(b0 + sl * S, [SS], 95)
        for sl in (2, 8, 14): dh(b0 + sl * S, [T2] if (b - BRG) % 2 else [HAT], 79)
        if b == BRG: dh(b0, [CRASH], 111)
        continue
    in_ch = C1 <= b < V2 or C2 <= b < ST3 or CF <= b < OUTRO
    in_pre = P1 <= b < C1 or P2 <= b < C2
    in_lift = LIFT <= b < ST4
    cym = RIDE if in_ch else (OHAT if (in_pre or in_lift) else HAT)
    m = (b - 1) % 4
    if in_pre: kicks = [0, 4, 6, 8, 12, 14] if m < 3 else [0, 4, 8, 10, 12]
    elif in_ch: kicks = [0, 6, 10, 14] if len(H[b]) > 1 else [0, 6, 8, 14]
    elif in_lift: kicks = [0, 4, 8, 12]
    else: kicks = [0, 6, 10] if m % 2 == 0 else [0, 3, 6, 10, 14]
    for sl in kicks: dh(b0 + sl * S, K_, 111 if sl in (0, 14) else 95)
    dh(b0 + 4 * S, SN, 111); dh(b0 + 12 * S, SN, 111)
    if m in (1, 3) and not in_pre: dh(b0 + 7 * S, SN, 63)
    for sl in range(0, 16, 2):
        if sl == 0 and (b in CRASHB or (in_ch and m == 0)): dh(b0, CRASH, 119)
        else: dh(b0 + sl * S, cym, 95 if sl % 4 == 0 else 71)
    if in_lift and b == LIFT + 3:
        for sl in (8, 9, 10, 11, 13, 14, 15): dh(b0 + sl * S, SN, 79 + 4 * (sl - 8))
    if b in FILLB:
        if b % 3 == 0: dh(b0 + 12 * S, [SN], 111); dh(b0 + 13 * S, [T1], 95); dh(b0 + 14 * S, [T2], 103); dh(b0 + 15 * S, [T3], 111)
        elif b % 3 == 1: dh(b0 + 12 * S, [SN, T1], 111); dh(b0 + 14 * S, [T2, K_], 111); dh(b0 + 15 * S, [SN], 103)
        else: dh(b0 + 11 * S, [T1], 95); dh(b0 + 12 * S, [SN], 111); dh(b0 + 14 * S, [T2], 103); dh(b0 + 15 * S, [T3, K_], 111)
DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Sunroof Over the A7', TEMPO,
      [(ac, 25, 0, False, 0), (el, 29, 1, False, 0), (ld, 27, 2, False, 0), (og, 18, 3, False, 0),
       (ba, 34, 4, False, 0), (vo, 53, 5, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(6, V.text()),
      extra_cfg=dict(bass_track=5, rhythm_tracks=[1, 2, 3, 4], drum_track=7, vocal=True))
print(SEC, 'syllables', V.count)
