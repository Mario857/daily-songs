"""Song 04 (2026-12-16): 'Paper Boats for the Stars' - cinematic storytelling prog in 7/8, quarter = 105 (eighth = 210), 90 bars = 3:00.0.
A Lydian (A B C# D# E F# G#; D# is the Lydian #4). Acoustic guitar in OPEN A (A2 E3 A3 C#4 E4 A4; every open string in A Lydian),
4-string bass in standard; piano and strings on keyboard staves; sung voice; drums.
Story: Lina, a lighthouse keeper's granddaughter, folds paper boats each night her grandfather is on duty and sets them on the tide so the
stars can read them. When the lamp fails in a November gale she rows out to the rock with a lantern, and the boats she has launched over the
years seem to light the way.
Rhythm ideas: 7/8 grouped 2+2+3 (intro, verses), regrouped 3+2+2 (choruses) - Understanding Meter's odd-metre extension, the sheet covers
double/triple/quadruple simple and compound metres only. Polymeter sheet: piano loops a 5-eighth ostinato across the 7-eighth bars (5 against 7),
drifting and realigning every 5 bars. Slow Triplets: 8th-note triplets in the storm bridge. Sixteenth permutations: gallop / reverse-gallop
sixteenths inside the 3-eighth group. RRG L16 fingerpicking, L11 dotted notes, L15 crescendo, L19 lines entering off the downbeat.
Mario: bass does not double the guitar - it plays the roots on group starts and answers the guitar in the trade section (bass leads)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
gpcore.METERS['7/8r'] = (14, 7, 8, [6, 4, 4])            # 3+2+2 regrouping
import gpcore as G
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, drow, S, chord as cput
from voicing import chord_notes
from theory import chord_pcs

TEMPO = 105
SCALE = [9, 11, 1, 3, 4, 6, 8]                          # A B C# D# E F# G#
AC = [69, 64, 61, 57, 52, 45]                           # open A: A4 E4 C#4 A3 E3 A2
BASSN = [43, 38, 33, 28]
KEYS = [76, 69, 62, 55, 48, 41]
STD = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '04_Paper_Boats_for_the_Stars_cinematic-prog_A-lydian_7-8_open-A.gp5')
reset(); SEC = {}
def sec(name, n, meter='7/8'): SEC[name] = section(name, n, meter) // 14 + 1
sec('Intro: paper and tide', 6)
sec('Verse 1: the keeper\'s lamp', 12)
sec('Chorus 1: paper boats (3+2+2)', 12, '7/8r')
sec('Verse 2: the November gale', 12)
sec('Chorus 2 (3+2+2)', 12, '7/8r')
sec('Storm: the lamp goes out (8th triplets)', 10)
sec('Trade: bass leads, guitar answers', 8)
sec('Final chorus (3+2+2)', 12, '7/8r')
sec('Outro: one last boat', 6)
NB = len(gpcore.BARS); assert NB == 90, NB
INTRO, V1, C1, V2, C2, ST, TR, FC, OU = SEC.values()
BL = 14                                                 # slots per 7/8 bar

ac = TrackBuilder(AC, 'Acoustic Guitar (open A, fingerpicked)')
ba = TrackBuilder(BASSN, 'Bass (fingered)')
pn = TrackBuilder(KEYS, 'Piano')
st = TrackBuilder(KEYS, 'Strings')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
ah = Hand(ac, 0, 14, 3); bh = Hand(ba, 0, 12, 3)
V = Voice(vo, Hand(vo, 0, 16, 5))

H, CH = {}, {}
def setc(b0, lst):
    for k, c in enumerate(lst): CH[b0 + k] = c; H[b0 + k] = [(0, c)]
VA = ['Aadd9', 'B', 'Aadd9', 'B', 'F#m', 'E', 'B', 'Aadd9', 'Aadd9', 'B', 'F#m', 'E']
CA = ['Aadd9', 'B', 'F#m', 'E', 'Aadd9', 'B', 'D#m', 'E', 'F#m', 'B', 'E', 'Aadd9']
setc(INTRO, ['Aadd9', 'Aadd9', 'B', 'B', 'Aadd9', 'E'])
setc(V1, VA); setc(C1, CA); setc(V2, VA); setc(C2, CA)
setc(ST, ['F#m', 'F#m', 'D#m', 'D#m', 'B', 'B', 'E', 'E', 'F#m', 'E'])
setc(TR, ['Aadd9', 'B', 'F#m', 'E', 'Aadd9', 'B', 'E', 'Aadd9'])
setc(FC, CA); setc(OU, ['Aadd9', 'B', 'E', 'Aadd9', 'Aadd9', 'Aadd9'])

# explicit shapes (string, fret) high string first, because the greedy voicer can fail on open tunings
SHAPE = {'Aadd9': [(1, 0), (2, 0), (3, 0), (4, 2), (5, 0), (6, 0)],        # A4 E4 C#4 B3 E3 A2
         'B': [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2)],                  # B4 F#4 D#4 B3 F#3
         'F#m': [(2, 2), (3, 0), (4, 0), (5, 2), (6, 0)],                # F#4 C#4 A3 F#3 A2
         'E': [(1, 4), (2, 0), (3, 0), (4, 2), (5, 4), (6, 7)],         # C#5 E4 C#4 B3 G#3 E2
         'D#m': [(3, 2), (4, 0), (5, 2), (6, 6)]}                        # D#4 A3 F#3 D#3
def shp(c): return [(a, b, 'normal') for a, b in SHAPE[c]]
PVOI = {'Aadd9': ['A3', 'B3', 'C#4', 'E4'], 'B': ['B3', 'D#4', 'F#4'], 'F#m': ['A3', 'C#4', 'F#4'], 'E': ['G#3', 'B3', 'E4'], 'D#m': ['A3', 'D#4', 'F#4']}
SVOI = {'Aadd9': ['C#4', 'E4', 'A4'], 'B': ['D#4', 'F#4', 'B4'], 'F#m': ['C#4', 'F#4', 'A4'], 'E': ['B3', 'E4', 'G#4'], 'D#m': ['F#4', 'A4', 'D#4']}
ROOT = {'Aadd9': 'A1', 'B': 'B1', 'F#m': 'F#1', 'E': 'E1', 'D#m': 'D#2'}
FIFTH = {'Aadd9': 'E2', 'B': 'F#2', 'F#m': 'C#2', 'E': 'B1', 'D#m': 'A1'}
def grp(bar): return 'r' if gpcore.BARS[bar - 1]['meter'] == '7/8r' else 'n'
GS = {'n': (0, 4, 8), 'r': (0, 6, 10)}                   # group starts in 16th slots: 2+2+3 / 3+2+2

def arp(tb, hand, bar, names, vel=79, mode=None):
    mode = mode or grp(bar)
    """fingerpicked: bass note on group starts, upper notes in between"""
    notes = shp(names) if isinstance(names, str) else chord_notes(tb, names)
    low = notes[-1]; up = notes[:-1]
    g = GS[mode]
    seq = []
    if mode == 'n':   # 2+2+3: slots 0,2,4,6, 8,10,12 ; 3 eighths = last group
        order = [(0, low), (2, up[-1]), (4, low), (6, up[-2] if len(up) > 1 else up[-1]), (8, low), (10, up[-1]), (12, up[0])]
    else:             # 3+2+2
        order = [(0, low), (2, up[-1]), (4, up[0]), (6, low), (8, up[-2] if len(up) > 1 else up[-1]), (10, low), (12, up[-1])]
    for i, (p, n) in enumerate(order):
        tb.put(BS(bar) + p * S, 2 * S, [n], vel + (16 if p in g else 0) - (0 if i else 0), grid='straight')

def strum(bar, vel=95, mode='r'):
    """chorus: ringing chord on each group start"""
    notes = shp(CH[bar])
    lens = (6, 4, 4) if mode == 'r' else (4, 4, 6)
    for p, l in zip(GS[mode], lens):
        ac.put(BS(bar) + p * S, l * S, notes, vel if p == 0 else vel - 8, grid='straight')

def piano_ost(bar, vel=63):
    """5-eighth ostinato drifting across the 7-eighth bars (polymeter 5 against 7): positions in eighths from song start"""
    pass

# ---------------- bass ----------------
def bass_grp(bar, vel=95, fifth_last=True, mode=None):
    mode = mode or grp(bar); c = CH[bar]
    g = GS[mode]
    lens = (4, 4, 6) if mode == 'n' else (6, 4, 4)
    for i, (p, l) in enumerate(zip(g, lens)):
        m = N(FIFTH[c]) if (i == 2 and fifth_last) else N(ROOT[c])
        ba.put(BS(bar) + p * S, l * S, [bh(m)], vel if i == 0 else vel - 16, grid='straight')

def bass_long(bar, vel=79):
    ba.put(BS(bar), BL * S, [bh(N(ROOT[CH[bar]]))], vel, grid='straight')

# ---------------- drums ----------------
DR = Drums(Q); dh = make_dh(DR)
def drums(bar, var=0, crash=False, fill=False, mode=None, toms=False, soft=False):
    mode = mode or grp(bar); b0 = BS(bar); g = GS[mode]
    for i in range(7):
        dh(b0 + 2 * i * S, HAT if not toms else RIDE, (79 if 2 * i in g else 47) - (16 if soft else 0))
    for p in g: dh(b0 + p * S, K_ if not toms else T3, 95 if p == 0 else 79)
    dh(b0 + g[1] * S, SS if soft else SN, 95 if not soft else 63)
    if var % 2: dh(b0 + (g[2] + 2) * S, K_, 79)
    if var % 3 == 2: dh(b0 + 12 * S, SN, 63)
    if fill:
        for i, gg in enumerate([SN, T1, T2, T3]): dh(b0 + (8 + i) * S if i < 3 else b0 + 12 * S, gg, 79 + 6 * i)
    if crash: dh(b0, CRASH, 111)

def strings(bar, vel=63, swell=0):
    cput(st, bar, 0, BL, chord_notes(st, SVOI[CH[bar]]), vel + swell, text=None)

# ---------------- piano polymeter ostinato (5 eighths) ----------------
OSTN = ['E4', 'A4', 'C#5', 'B4', 'G#4']
def piano_poly(b0, nbars, vel=63):
    """notes every 5 eighths; chord tone chosen from the current chord's voicing to stay consonant"""
    start = BS(b0); end = BS(b0 + nbars - 1) + BL * S
    t = start; k = 0
    while t < end:
        bar = b0 + (t - start) // (BL * S)
        pcs = chord_pcs(CH[bar])
        cand = N(OSTN[k % 5])
        if cand % 12 not in pcs:
            for d in (0, 2, -2, 1, -1, 3, -3, 4, -4, 5):
                if (cand + d) % 12 in pcs: cand = cand + d; break
        ln = min(5 * 2 * S, end - t)
        # shorten the note if the NEXT bar's strings/guitar hold a semitone neighbour (held notes crossing the bar line)
        nb_ = b0 + (t + ln - start) // (BL * S) + (1 if (t + ln - start) % (BL * S) == 0 else 0)
        if ln > 2 * S and t + ln < end and nb_ != bar and nb_ in CH:
            nbp = set(chord_pcs(CH[nb_]))
            if any((cand - x) % 12 in (1, 11) for x in nbp): ln = BS(nb_) - t
        pn.put(t, ln, chord_notes(pn, [pn_name(cand)]), vel if k % 5 == 0 else vel - 8, grid='straight')
        t += 10 * S; k += 1
PCN = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
def pn_name(m): return PCN[m % 12] + str(m // 12 - 1)

# ---------------- voice ----------------
def vs(bar, s, text, vel=95): vsing(V, bar, s, text, vel=vel)

# ================= Intro 1-6 =================
for k in range(6):
    b = INTRO + k
    arp(ac, ah, b, CH[b], vel=63)
    bass_long(b, 63)
    drums(b, k, soft=True, fill=(k == 5))
piano_poly(INTRO, 6, 55)

# ================= Verse 1 7-18 =================
V1L = [(0, 'A4:4 B4:2 C#5:4 B4:2 A4:2', 'The lamp is burn-ing'),
       (1, 'B4:6 A4:4 B4:4', 'folds a boat'),
       (2, 'B4:4 D#5:2 C#5:4 B4:2 F#4:2', 'From the old log book'),
       (3, 'F#4:6 F#4:4 B4:4', 'sets it free'),
       (4, 'C#5:4 A4:2 F#4:4 A4:2 C#5:2', 'She writes a wish there'),
       (5, 'B4:6 G#4:4 E4:4', 'for the stars'),
       (6, 'D#5:4 C#5:2 B4:4 F#4:2 B4:2', 'He keeps the light on'),
       (7, 'C#5:6 B4:4 A4:4', 'through the rain'),
       (8, 'A4:4 B4:2 C#5:4 B4:2 A4:2', 'Eve-ry boat goes out'),
       (9, 'B4:6 A4:4 B4:4', 'on the tide'),
       (10,'C#5:4 A4:2 F#4:4 A4:2 C#5:2', 'Sea takes ev-ery word'),
       (11,'B4:6 G#4:4 E4:4', 'wrote in-side')]
for k in range(12):
    b = V1 + k
    arp(ac, ah, b, CH[b], vel=79)
    bass_grp(b, 79)
    if k >= 4: strings(b, 47)
    drums(b, k, fill=(k == 11))
    vs(b, V1L[k][1], V1L[k][2])
piano_poly(V1, 12, 55)

# ================= Chorus =================
CHL = ['Pa-per boats for the stars', 'float-ing out on the tide', 'oh car-ry ev-ery wish', 'to the oth-er side',
       'Pa-per boats for the stars', 'let the lan-tern shine', 'and if the dark comes down', 'I will find the light']
CHM = ['C#5:3 B4:3 A4:2 B4:2 C#5:2 A4:2', 'B4:3 A4:3 F#4:2 A4:2 B4:2 A4:2', 'A4:3 C#5:3 E5:2 D#5:2 C#5:2 A4:2', 'D#5:3 C#5:3 B4:2 C#5:2 B4:4',
       'C#5:3 B4:3 A4:2 B4:2 C#5:2 A4:2', 'F#5:3 E5:3 D#5:2 C#5:2 B4:4', 'C#5:3 B4:3 F#4:2 B4:2 C#5:2 B4:2', 'G#4:3 B4:3 C#5:2 B4:2 G#4:4']
def chorus(b0, last=False):
    lines = list(CHL)
    if last: lines[7] = 'we will find the light'
    for k in range(12):
        b = b0 + k
        strum(b, 95)
        bass_grp(b, 95)
        strings(b, 63, 8)
        drums(b, k, crash=(k == 0), fill=(k == 11))
    # 8 lyric lines over 12 bars: lines on bars 1-8, instrumental answer 9-12
    for k in range(8): vs(b0 + k, CHM[k], lines[k])
    for k in range(4):
        cput(pn, b0 + 8 + k, 0, BL, chord_notes(pn, PVOI[CH[b0 + 8 + k]]), 79)
chorus(C1)

# ================= Verse 2 =================
V2L = [(0, 'A4:4 B4:2 C#5:4 B4:2 A4:2', 'Gale came howl-ing in'),
       (1, 'B4:6 A4:4 B4:4', 'shut-ters shook'),
       (2, 'B4:4 D#5:2 C#5:4 B4:2 F#4:2', 'Climbed the nar-row stair'),
       (3, 'F#4:6 F#4:4 B4:4', 'wick and oil'),
       (4, 'C#5:4 A4:2 F#4:4 A4:2 C#5:2', 'Broke the lan-tern glass'),
       (5, 'B4:6 G#4:4 E4:4', 'flame went out'),
       (6, 'D#5:4 C#5:2 B4:4 F#4:2 B4:2', 'Out a fish-ing boat'),
       (7, 'C#5:6 B4:4 A4:4', 'lost its way'),
       (8, 'A4:4 B4:2 C#5:4 B4:2 A4:2', 'Took the lan-tern down'),
       (9, 'B4:6 A4:4 B4:4', 'from the wall'),
       (10,'C#5:4 A4:2 F#4:4 A4:2 C#5:2', 'pushed the row-boat out'),
       (11,'B4:6 G#4:4 E4:4', 'through the squall')]
for k in range(12):
    b = V2 + k
    arp(ac, ah, b, CH[b], vel=79 if k < 8 else 95)
    bass_grp(b, 95 if k >= 8 else 79)
    strings(b, 47, 8 if k >= 8 else 0)
    drums(b, k + 1, fill=(k == 11))
    vs(b, V2L[k][1], V2L[k][2])
piano_poly(V2, 12, 55)
chorus(C2)

# ================= Storm 55-64: 8th triplets =================
STL = [(0, 'C#5:e3 C#5:e3 A4:e3 F#4:e3 A4:e3 C#5:e3 A4:4 r:2', 'waves high as the light-house door'),
       (2, 'A4:e3 C#5:e3 D#5:e3 C#5:e3 A4:e3 F#4:e3 A4:4 r:2', 'the oars bend-ing in her hands'),
       (4, 'B4:e3 D#5:e3 F#5:e3 D#5:e3 B4:e3 F#4:e3 B4:4 r:2', 'held the lan-tern up a-bove'),
       (6, 'B4:e3 G#4:e3 E4:e3 G#4:e3 B4:e3 E5:e3 B4:4 r:2', 'the dark-ness opened like a door'),
       (8, 'C#5:e3 A4:e3 F#4:e3 A4:e3 C#5:e3 E5:e3 C#5:4 B4:2', 'and all a-round her, pa-per boats')]
for k in range(10):
    b = ST + k; c = CH[b]
    # guitar: palm-muted triplets? arpeggio in 8th triplets
    notes = shp(c)
    for i in range(7):
        n = notes[-1] if i % 3 == 0 else notes[-(1 + (i % (len(notes) - 1)) + 1) % len(notes)] if len(notes) > 1 else notes[0]
        ac.put(BS(b) + i * 140, 140, [notes[-(1 + i % len(notes))]], 79 if i % 3 == 0 else 63, grid='trip')
    bass_grp(b, 95)
    strings(b, 63, 16 if k >= 6 else 8)
    drums(b, k, toms=True, crash=(k == 0), fill=(k == 9))
for off, s, t in STL: vs(ST + off, s, t)
for k in (1, 3, 5, 7, 9): cput(pn, ST + k, 0, BL, chord_notes(pn, PVOI[CH[ST + k]]), 79)

# ================= Trade 65-72: bass leads, guitar answers =================
BL1 = ['A1:2 B1:2 C#2:2 E2:4 C#2:2 B1:2', 'B1:2 D#2:2 F#2:4 D#2:2 C#2:2 B1:2']
BL2 = ['F#1:2 A1:2 C#2:2 E2:4 C#2:2 A1:2', 'E1:2 G#1:2 B1:4 A1:2 G#1:2 E1:2']
GL1 = 'r:6 A3:2 B3:2 C#4:2 E4:2'; GL2 = 'r:6 F#3:2 A3:2 B3:2 C#4:2'
for k in range(8):
    b = TR + k
    strings(b, 47); drums(b, k, crash=(k == 0), fill=(k == 7))
    if k < 2:      # bass alone
        play(ba, bh, b, BL1[k], 95)
    elif k < 4:    # guitar answers alone
        arp(ac, ah, b, CH[b], vel=79)
    elif k < 6:    # split: bass beats/groups 1-2, guitar group 3
        c = CH[b]
        play(ba, bh, b, ['F#1:2 A1:2 C#2:2 F#1:2 r:6', 'E1:2 G#1:2 B1:2 E1:2 r:6'][k - 4], 95)
        notes = shp(c)
        ac.put(BS(b) + 8 * S, 6 * S, notes, 95, grid='straight')
    else:
        arp(ac, ah, b, CH[b], vel=95); bass_grp(b, 95)
        cput(pn, b, 0, BL, chord_notes(pn, PVOI[CH[b]]), 63)
chorus(FC, last=True)

# ================= Outro 85-90 =================
for k in range(6):
    b = OU + k
    arp(ac, ah, b, CH[b], vel=63 if k < 4 else 47)
    bass_long(b, 63)
    strings(b, 47)
    if k < 4: drums(b, k, soft=True)
piano_poly(OU, 6, 47)
vs(OU, 'C#5:4 B4:2 A4:4 B4:2 C#5:2', 'Last boat for the stars')
vs(OU + 2, 'B4:6 G#4:4 E4:4', 'float-ing home')
vs(OU + 4, 'A4:14', 'home')

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Paper Boats for the Stars', TEMPO,
      [(ac, 25, 0, False, 0), (ba, 33, 1, False, 0), (pn, 0, 2, False, 0), (st, 48, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=2, rhythm_tracks=[1], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
