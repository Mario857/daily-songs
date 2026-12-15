"""Song 04 (2026-12-15): 'Last Panorama' - cinematic storytelling ballad in 5/4 (grouped 3+2; the bridge regroups 2+3), quarter = 100,
60 bars = 3:00.0. E Lydian (E F# G# A# B C# D#; A# is the Lydian #4, I - II = Eadd9 - F#/E over an E pedal, written F#7).
Acoustic guitar in an OPEN Esus2 tuning (E2 B2 E3 F#3 B3 E4, low to high): every open string is in E Lydian.
Story: the engineer who built a small Mars rover sits in the control room on its last day: dust has covered its panels and the sun
is too low; she asks it to turn to the sun and send one last panorama. Line by line the picture arrives: rust hills, a blue sunset,
and in the corner the shadow of the rover's own mast, like a hand waving back.
Rhythm ideas: Polymeter sheet (its own 5-against-4 example turned round): the piano loops a 4-BEAT ostinato across the 5/4 bars, so it drifts
a beat per bar and realigns every 4 bars (20 beats = 5 loops of 4 = 4 bars of 5). Understanding Meter: 5/4 felt as a triple group plus a double
group (3+2), the bridge flips it to 2+3; the sheet only covers double/triple/quadruple metres, so the combination is my extension.
Slow Triplets: QUARTER-NOTE triplets (3 in the space of 2) fill the two-beat group in the vocal and the bridge. RRG L16 fingerpicked arpeggios,
L15 crescendo / anacrusis into the choruses, L19 vocal lines entering after the downbeat."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, drow, S, chord as cput
from voicing import chord_notes
from theory import chord_pcs

TEMPO = 100
SCALE = [4, 6, 8, 10, 11, 1, 3]                       # E F# G# A# B C# D#
GTR = [64, 59, 54, 52, 47, 40]                        # E4 B3 F#3 E3 B2 E2 (high -> low)
BASSN = [43, 38, 33, 28]
KEYS = [76, 69, 62, 55, 48, 41]
STD = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '04_Last_Panorama_cinematic_E-lydian_5-4_open-Esus2.gp5')
reset(); SEC = {}
def sec(name, n):
    SEC[name] = len(gpcore.BARS) + 1; bars(name, ['5/4'] * n)
sec('Intro: control room (piano 4 against 5)', 4)   # 1
sec('Verse 1: six hundred days', 8)                 # 5
sec('Chorus 1: turn your face to the sun', 8)       # 13
sec('Interlude: the dish listens', 4)               # 21
sec('Verse 2: a clean white room', 8)               # 25
sec('Chorus 2', 8)                                  # 33
sec('Bridge: the picture arrives (2+3)', 8)         # 41
sec('Final chorus', 8)                              # 49
sec('Outro: sleep', 4)                              # 57
NB = len(gpcore.BARS); assert NB == 60
INTRO, V1, C1, INTER, V2, C2, BRG, CF, OUTRO = SEC.values()

ac = TrackBuilder(GTR, 'Acoustic Guitar (open Esus2)')
pn = TrackBuilder(KEYS, 'Piano')
st = TrackBuilder(KEYS, 'Strings')
ba = TrackBuilder(BASSN, 'Bass (fingered)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums (toms and kit)')
bh = Hand(ba, 0, 12, 4); ph = Hand(pn, 0, 15, 5)
V = Voice(vo, Hand(vo, 0, 16, 5))

GSH = {'Eadd9': [0, 0, 0, 4, 0, 0], 'F#7': [2, 2, 4, 2, 'x', 0], 'C#m7': [0, 0, 2, 0, 2, 'x'], 'G#m7': ['x', 4, 0, 'x', 0, 4],
       'F#': [2, 2, 4, 2, 'x', 2], 'B': [2, 4, 0, 'x', 0, 'x']}
ROOT = {'Eadd9': 'E1', 'F#7': 'E1', 'C#m7': 'C#2', 'G#m7': 'G#1', 'F#': 'F#1', 'B': 'B1'}
FIFTH = {'Eadd9': 'B1', 'F#7': 'C#2', 'C#m7': 'G#1', 'G#m7': 'D#2', 'F#': 'C#2', 'B': 'F#1'}
H, CH = {}, {}
def setc(b0, lst):
    for k, c in enumerate(lst): CH[b0 + k] = c; H[b0 + k] = [(0, c)]
VCH = ['Eadd9', 'F#7', 'C#m7', 'G#m7', 'Eadd9', 'F#7', 'C#m7', 'B']
CCH = ['C#m7', 'G#m7', 'Eadd9', 'F#', 'C#m7', 'G#m7', 'B', 'Eadd9']
setc(INTRO, ['Eadd9', 'F#7'] * 2); setc(V1, VCH); setc(C1, CCH); setc(INTER, ['Eadd9', 'F#7'] * 2); setc(V2, VCH); setc(C2, CCH)
setc(BRG, ['G#m7', 'G#m7', 'Eadd9', 'Eadd9', 'C#m7', 'C#m7', 'B', 'F#7']); setc(CF, CCH); setc(OUTRO, ['Eadd9', 'F#7', 'Eadd9', 'Eadd9'])

# ---------------- acoustic: 3+2 fingerpicking (bass note on each group start) ----------------
def pick(bar, vel=79, group='32', last=False):
    sh = sorted(ac.shape(GSH[CH[bar]]), key=lambda x: -x[0])         # low -> high
    lo, rest = sh[0], sh[1:]
    n = len(rest)
    if group == '32': seq = [('b', 0), (0, 2), (n - 1, 4), (1, 6), (n - 1, 8), (n - 2, 10), ('b2', 12), (1, 14), (n - 1, 16), (n - 2, 18)]
    else:             seq = [('b', 0), (n - 1, 2), (1, 4), (n - 2, 6), ('b2', 8), (0, 10), (n - 1, 12), (1, 14), (n - 1, 16), (n - 2, 18)]
    for ix, p in seq:
        if ix == 'b': note, v = lo, vel + 16
        elif ix == 'b2': note, v = (sh[1] if len(sh) > 4 else lo), vel + 8
        else: note, v = rest[max(0, min(ix, n - 1))], vel
        e = cput(ac, bar, p, 2 if not last else 20 - p, [note], v, ring=True)
        if p == 0: e['text'] = CH[bar] if CH[bar] != 'F#7' else 'F#/E'
        if last: break
def strum(bar, vel=95):
    sh = sorted(ac.shape(GSH[CH[bar]]), key=lambda x: x[0])
    for p, ln, v in ((0, 8, vel + 16), (8, 4, vel - 16), (12, 6, vel + 8), (18, 2, vel - 32)):
        e = cput(ac, bar, p, ln, sh if v >= vel else sh[:3], v, ring=True)
        if p == 0: e['text'] = CH[bar] if CH[bar] != 'F#7' else 'F#/E'

# ---------------- piano: a 4-beat ostinato across 5-beat bars (polymeter, realigns every 4 bars) ----------------
OST = [('C#5', 2), ('F#4', 2), ('G#4', 2), ('C#5', 2), ('F#5', 4), ('G#4', 4)]          # 16 slots = 4 beats
def ostinato(b0, nbars, vel=63):
    t, end = BS(b0), BS(b0 + nbars) if b0 + nbars <= NB else gpcore.cursor * S
    k = 0
    while t < end:
        for m, ln in OST:
            if t >= end: break
            pn.put(t, min(ln * S, end - t), [ph(m)], vel + (16 if (m, ln) == OST[0] else 0), grid='straight'); t += ln * S
        k += 1
    return k
def pchord(bar, vel=63):
    c = CH[bar]
    VO = {'Eadd9': ['B3', 'E4', 'F#4', 'G#4'], 'F#7': ['A#3', 'C#4', 'E4', 'F#4'], 'C#m7': ['B3', 'E4', 'G#4'], 'G#m7': ['B3', 'D#4', 'F#4'],
          'F#': ['A#3', 'C#4', 'F#4'], 'B': ['B3', 'D#4', 'F#4']}[c]
    cput(pn, bar, 0, 12, chord_notes(pn, VO), vel); cput(pn, bar, 12, 8, chord_notes(pn, VO[1:]), vel - 16)

# ---------------- strings: two-voice counter-line ----------------
SL = {'C#m7': ['G#3', 'E4'], 'G#m7': ['F#3', 'D#4'], 'Eadd9': ['G#3', 'E4'], 'F#': ['A#3', 'C#4'], 'B': ['F#3', 'D#4'], 'F#7': ['A#3', 'E4']}
def strings(bar, vel=79, half=False):
    n = SL[CH[bar]]
    if half: cput(st, bar, 0, 12, chord_notes(st, n), vel); cput(st, bar, 12, 8, chord_notes(st, n[1:]), vel - 16)
    else: cput(st, bar, 0, 20, chord_notes(st, n), vel)

# ---------------- bass ----------------
def bass(bar, kind='pedal', vel=95):
    c = CH[bar]; R, F5 = N(ROOT[c]), N(FIFTH[c]); toks = []
    nc = CH.get(bar + 1, c)
    if kind == 'pedal': toks = [(0, 12, R), (12, 8, R)]
    elif kind == 'long': toks = [(0, 20, R)]
    elif kind == 'move':                  # roots on the group starts, a step into the next chord in the last 8th (guitar is between notes there)
        tgt = N(ROOT[nc]); ap = None
        if nc != c:
            for d in (-2, 2, -1, 1):
                m = tgt + d
                if m % 12 in SCALE and all((m - x) % 12 not in (1, 11) for x in chord_pcs(c)) and 28 <= m <= 40: ap = m; break
        toks = [(0, 10, R), (10, 2, F5), (12, 6, R if ap else F5), (18, 2, ap if ap else R)]
    elif kind == '23':
        toks = [(0, 8, R), (8, 8, F5), (16, 4, R)]
    for p, ln, m in toks: ba.put(BS(bar) + p * S, ln * S, [bh(m)], vel if p in (0, 12) else vel - 16, grid='straight')

# ================= Intro =================
for k in range(4): pick(INTRO + k, vel=63)
ostinato(INTRO, 4, vel=47)
bass(INTRO + 2, 'long', 79); bass(INTRO + 3, 'long', 79)

# ================= Verses =================
VM = ['r:4 B3:2 B3:2 E4:4 F#4:4 G#4:4 A#4:4 G#4:4 F#4:8 r:4', 'r:4 G#3:2 G#3:2 C#4:4 E4:4 G#4:4 F#4:4 D#4:4 B3:8 r:4',
      'r:4 B3:2 B3:2 E4:4 G#4:q3 B4:q3 G#4:q3 A#4:4 G#4:4 F#4:8 r:4', 'r:4 G#3:2 G#3:2 C#4:4 E4:4 F#4:4 D#4:4 F#4:4 B3:8 r:4']
def verse(b0, lines, poly=False):
    for k in range(8):
        pick(b0 + k, vel=79)
        bass(b0 + k, 'pedal' if CH[b0 + k] in ('Eadd9', 'F#7') else 'move', vel=79)
        if not poly and k >= 4: pchord(b0 + k, vel=47)
    if poly: ostinato(b0, 8, vel=47)
    for k in range(4): vsing(V, b0 + 2 * k, VM[k], lines[k])
verse(V1, ['Six hun-dred days a-cross the red', 'your wheels have drawn a line for me', 'the dust is set-tling ov-er your eyes', 'the sun is slow-er ev-ery sol'])

# ================= Choruses =================
CM = ['r:4 G#4:4 G#4:4 B4:q3 C#5:q3 B4:q3 G#4:16 r:4', 'r:4 B4:4 B4:4 G#4:q3 F#4:q3 E4:q3 F#4:4 C#5:12 r:4',
      'r:4 G#4:4 G#4:2 B4:2 B4:4 C#5:4 B4:16 r:4', 'r:4 F#4:2 F#4:2 G#4:4 B4:8 r:4 F#4:2 F#4:2 E4:4 G#4:8']
def chorus(b0, lines, big=False):
    for k in range(8):
        b = b0 + k
        strum(b, vel=95 if not big else 111)
        bass(b, 'move', vel=95 if not big else 111)
        strings(b, vel=79 if not big else 95, half=big)
        if big: pchord(b, vel=79)
    for k in range(4): vsing(V, b0 + 2 * k, CM[k], lines[k])
CL = ['Turn your face to the sun', 'send me ev-ery-thing you\'ve seen', 'one last pan-o-ram-a', 'then you can sleep, then you can dream']
chorus(C1, CL)

# ================= Interlude (the polymeter alone) =================
for k in range(4): pick(INTER + k, vel=63); strings(INTER + k, vel=63); bass(INTER + k, 'long', 79)
ostinato(INTER, 4, vel=79)

# ================= Verse 2, chorus 2 =================
verse(V2, ['I built you in a clean white room', 'I knew your ev-ery screw by name', 'to-night the dish out in Can-ber-ra', 'is lis-ten-ing for one more frame'], poly=True)
chorus(C2, CL)

# ================= Bridge (2+3, quarter-note triplets in the 2-group) =================
BM = [('D#4:q3 D#4:q3 F#4:q3 G#4:4 B4:4 G#4:4 F#4:16 r:4', 'line by line the pic-ture comes'),
      ('E4:q3 E4:q3 G#4:q3 B4:4 G#4:4 F#4:4 G#4:4 E4:12 r:4', 'hills of rust and a blue sun-set'),
      ('E4:q3 E4:q3 G#4:q3 C#5:4 B4:4 G#4:4 G#4:4 B4:4 G#4:8 r:4', 'and there in the cor-ner, the shad-ow'),
      ('F#4:q3 F#4:q3 B4:q3 D#5:4 C#5:4 B4:4 A#4:4 G#4:4 F#4:8 r:4', 'of the mast, like a hand wav-ing back')]
for k in range(8):
    b = BRG + k
    pick(b, vel=79 + 2 * k, group='23'); bass(b, '23', vel=95); strings(b, vel=63 + 4 * k)
for k, (s_, t) in enumerate(BM): vsing(V, BRG + 2 * k, s_, t)

# ================= Final chorus + outro =================
chorus(CF, CL[:3] + ['and I will sing you back to sleep'], big=True)
for k in range(4):
    pick(OUTRO + k, vel=63 - 8 * (k // 2), last=(k == 3))
    bass(OUTRO + k, 'long', 63)
ostinato(OUTRO, 3, vel=47)
cput(pn, OUTRO + 3, 0, 20, chord_notes(pn, ['B3', 'E4', 'F#4', 'A#4']), 47, text='Eadd9#11')
cput(st, OUTRO + 3, 0, 20, chord_notes(st, ['G#3', 'E4']), 47)
vsing(V, OUTRO + 1, 'r:12 G#4:4 B4:4', 'go to'); vsing(V, OUTRO + 2, 'G#4:20', 'sleep')

# ---------------- drums ----------------
DR = Drums(Q); dh = make_dh(DR)
def kit(bar, kind, crash=False, fill=False):
    b0 = BS(bar); v = bar % 3
    rows = {'toms': [{T3: 'o...........o.......', T1: '........g...........'}, {T3: 'o...........o.......', T1: '........g.......g...'}, {T3: 'o.....g.....o.......', T1: '....................'}][v],
            'toms2': [{T3: 'o.....g.....o...g...', T1: '........g.......g...', SS: '....g.......g.......'}, {T3: 'o.....g.....o.......', T1: '........g.....g.g...', SS: '....g.......g.......'}, {T3: 'o...g.......o...g...', T1: '........g...........', SS: '....g.......g...g...'}][v],
            'chorus': {K_: ['x...........o.......', 'x.....o.....o.......', 'x...........o...o...'][v], SN: '........x.......x...', RIDE: 'o.h.o.h.o.h.o.h.o.h.'},
            'big': {K_: ['x.....o.....o.o.....', 'x...o.......o.......', 'x.....o.....o...o...'][v], SN: '........x.......x...', RIDE: 'o.h.o.h.o.h.o.h.o.h.', OHAT: '..................h.'},
            'b23': [{K_: 'x.......x...........', SN: '....o...........o...', T3: '........o...o.......', HAT: 'h.h.h.h.h.h.h.h.h.h.'}, {K_: 'x.......x.....o.....', SN: '....o...........o...', T3: '........o...o.......', HAT: 'h.h.h.h.h.h.h.h.h.hh'}, {K_: 'x.....o.x...........', SN: '....o.......g...o...', T3: '........o...o...g...', HAT: 'h.h.h.h.h.h.h.h.h.h.'}][v]}[kind]
    if fill:
        rows = {g: p[:16] for g, p in rows.items()}
        rows[SN] = rows.get(SN, '')[:16] + 'gho.'; rows[T1] = '................' + '...x'
    drow(DR, bar, rows)
    if crash: dh(b0, CRASH, 111)
for k in range(4): kit(INTRO + k, 'toms') if k >= 2 else None
for b0 in (V1, V2):
    for k in range(8): kit(b0 + k, 'toms' if (b0 == V1 and k < 4) else 'toms2', fill=(k == 7))
for b0, kind in ((C1, 'chorus'), (C2, 'chorus'), (CF, 'big')):
    for k in range(8): kit(b0 + k, kind, crash=(k in (0, 4)), fill=(k == 7 and b0 != CF))
for k in range(4): kit(INTER + k, 'toms')
for k in range(8): kit(BRG + k, 'b23' if k >= 2 else 'toms2', crash=(k == 4), fill=(k == 7))
for k in range(3): kit(OUTRO + k, 'toms')
dh(BS(OUTRO + 3), [T3, CRASH], 63)

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Last Panorama', TEMPO,
      [(ac, 25, 0, False, 0), (pn, 0, 1, False, 0), (st, 48, 2, False, 0), (ba, 33, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
