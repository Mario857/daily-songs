"""Song 04 (2026-12-17): 'The Clockmaker\'s Albatross' - cinematic prog storytelling ballad in 5/8 and 6/8, quarter = 110 BPM (eighth = 220 constant), 120 bars (60 x 5/8 + 60 x 6/8) = 3:00.0.
G Lydian (G A B C# D E F#; C# is the Lydian #4, G - A is the I - II Lydian lift).
Acoustic Guitar in OPEN G (D2 G2 D3 G3 B3 D4, low to high: every open string is in G Lydian), Piano, Strings Ensemble, Fretless Bass, Voice, Drums.
Story: In a cliffside watchtower, an old clockmaker builds a brass-and-canvas albatross powered by a cathedral clock mainspring; at dawn he winds it tight and launches it off the headland, where it catches the thermal wind and sails out over the sea with the real gulls.
Doc ideas & Mario preferences:
- Understanding Meter: alternates 5/8 (grouped 3+2 in verses/outro, regrouped 2+3 in the bass-guitar trade) with 6/8 (compound duple, two beats of three eighths) in the choruses and flight, keeping the eighth note constant.
- Polymeter: Piano loops a 4-eighth arpeggio ostinato across the 5/8 bars (4 against 5 polymeter, realigning every 4 bars).
- Slow Triplets: 8th-note triplet (e3) swells in the Flight climax.
- RRG L15/L16: fingerpicked open-G arpeggios in verses vs ringing strummed chords in choruses; strings crescendo into the Flight.
- Bass: lyrical fretless bassline that trades motifs with the acoustic guitar in the 2+3 5/8 interlude (bass leads, acoustic answers)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, chord as cput, drow, S
from voicing import chord_notes

gpcore.METERS['5/8r'] = (10, 5, 8, [4, 6])             # 5/8 regrouped 2+3 for the Trade section

TEMPO = 110
SCALE = [7, 9, 11, 1, 2, 4, 6]                         # G A B C# D E F#
OPENG = [62, 59, 55, 50, 43, 38]                       # D4 B3 G3 D3 G2 D2 (high -> low)
STD = [64, 59, 55, 50, 45, 40]
BASSN = [43, 38, 33, 28]                               # 4-string fretless bass
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '04_The_Clockmakers_Albatross_cinematic-prog_G-lydian_5-8_6-8_open-G.gp5')

reset(); SEC = {}
def sec(name, n, meter='5/8'):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter=meter)

sec('Intro: the cliffside watchtower (5/8)', 8, '5/8') # 1-8
sec('Verse 1: brass and canvas (5/8)', 16, '5/8')      # 9-24
sec('Chorus 1: wind the spring (6/8)', 16, '6/8')      # 25-40
sec('Verse 2: dawn on the headland (5/8)', 16, '5/8')  # 41-56
sec('Chorus 2 (6/8)', 16, '6/8')                       # 57-72
sec('Trade: bass leads, acoustic answers (5/8 2+3)', 8, '5/8r')  # 73-80
sec('Flight: thermal wind (6/8)', 12, '6/8')           # 81-92
sec('Final chorus: over silver foam (6/8)', 16, '6/8') # 93-108
sec('Outro: out with the gulls (5/8)', 12, '5/8')      # 109-120
NB = len(gpcore.BARS); assert NB == 120
INTRO, V1, C1, V2, C2, TRADE, FLT, CF, OUTRO = SEC.values()

ac = TrackBuilder(OPENG, 'Acoustic Guitar (Open G)')
pn = TrackBuilder(STD, 'Piano')
st = TrackBuilder(STD, 'Strings Ensemble')
ba = TrackBuilder(BASSN, 'Fretless Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

bh = Hand(ba, 0, 12, 3)
ph = Hand(pn, 0, 15, 5)
V = Voice(vo, Hand(vo, 0, 14, 4))

# Open-G pure triad shapes (high -> low strings, all frets 0-4, zero semitone clashes)
AC_SH = {
    'G':  ac.shape([0, 0, 0, 0, 0, 'x']),              # G2 D3 G3 B3 D4
    'A':  ac.shape([2, 2, 2, 2, 2, 'x']),              # A2 E3 A3 C#4 E4
    'Em': ac.shape([2, 0, 0, 2, 'x', 2]),              # E2 E3 G3 B3 E4
    'Bm': ac.shape([4, 3, 4, 4, 4, 'x']),              # B2 F#3 B3 D4 F#4
    'D':  ac.shape([4, 3, 2, 0, 'x', 'x']),              # D2 D3 A3 D4 F#4
}
# Fingerpicking 5-eighth patterns (low->high indices into AC_SH[ch]) for 5/8 (3+2)
AC_ARP = {
    'G':  [(5, 0), (4, 0), (3, 0), (2, 0), (1, 0)],    # G2 D3 G3 B3 D4
    'A':  [(5, 2), (4, 2), (3, 2), (2, 2), (1, 2)],    # A2 E3 A3 C#4 E4
    'Em': [(6, 2), (4, 2), (3, 0), (2, 0), (1, 2)],    # E2 E3 G3 B3 E4
    'Bm': [(5, 4), (4, 4), (3, 4), (2, 3), (1, 4)],    # B2 F#3 B3 D4 F#4
    'D':  [(4, 0), (3, 2), (2, 3), (1, 4), (2, 3)],    # D2 D3 A3 D4 F#4
}

ST_VOI = {
    'G':  ['G3', 'B3', 'D4'],
    'A':  ['A3', 'C#4', 'E4'],
    'Em': ['G3', 'B3', 'E4'],
    'Bm': ['B3', 'D4', 'F#4'],
    'D':  ['A3', 'D4', 'F#4'],
}

# Piano 4-eighth polymeter ostinato pitches per chord (strictly chord tones, cycling 0,1,2,3 across 5-eighth bars!)
PN_OST = {
    'G':  ['D5', 'B4', 'G4', 'D4'],
    'A':  ['E5', 'C#5', 'A4', 'E4'],
    'Em': ['E5', 'B4', 'G4', 'E4'],
    'Bm': ['F#5', 'D5', 'B4', 'F#4'],
    'D':  ['F#5', 'D5', 'A4', 'D4'],
}

H = {}
def set_h(bar, ch): H[bar] = [(0, ch)]

def pick_58(bar, ch, vel=91, label=True, order=(0, 1, 2, 3, 4)):
    set_h(bar, ch)
    b0 = BS(bar)
    arp = AC_ARP[ch]
    for i, idx in enumerate(order):
        s, f = arp[idx]
        v = vel if i in (0, 3) else vel - 14           # accent 3+2 group starts (eighths 0 and 3)
        e = ac.put(b0 + i * 2 * S, 2 * S, [(s, f, 'normal')], v, grid='straight')
        if label and i == 0: e['text'] = ch

def strum_68(bar, ch, vel=103, label=True):
    set_h(bar, ch)
    b0 = BS(bar)
    # Compound duple 6/8: accent beats 1 (slot 0) and 4 (slot 6), light upstrokes on slots 4 and 10
    for sl, ln, v in [(0, 4, vel), (4, 2, vel - 18), (6, 4, vel - 4), (10, 2, vel - 18)]:
        e = ac.put(b0 + sl * S, ln * S, AC_SH[ch], v, grid='straight')
        if label and sl == 0: e['text'] = ch

def st_pad(bar, ch, vel=67):
    L = gpcore.BARS[bar - 1]['len']
    cput(st, bar, 0, L - 1, chord_notes(st, ST_VOI[ch], lo=0, hi=14), vel)

def pn_poly_58(start, chords, vel=79):
    """4-eighth polymeter ostinato across n bars of 5/8 (realigns every 4 bars = 20 eighths)."""
    n_eighths = len(chords) * 5
    for e_idx in range(n_eighths):
        bi = e_idx // 5
        sub = e_idx % 5
        ch = chords[bi]
        p = PN_OST[ch][e_idx % 4]
        v = vel if (e_idx % 4 == 0) else vel - 14
        cput(pn, start + bi, sub * 2, 2, [ph(p)], v)

def pn_68(bar, ch, vel=79):
    pts = PN_OST[ch]
    seq = [pts[3], pts[2], pts[1], pts[0], pts[1], pts[2]]
    for i, p in enumerate(seq):
        cput(pn, bar, i * 2, 2, [ph(p)], vel if i in (0, 3) else vel - 14)

ROOT = {'G': 'G1', 'A': 'A1', 'Em': 'E1', 'Bm': 'B1', 'D': 'D2'}
FIFTH = {'G': 'D2', 'A': 'E2', 'Em': 'B1', 'Bm': 'F#1', 'D': 'A1'}
STEP = {
    ('G', 'A'): 'G1', ('A', 'G'): 'A1', ('A', 'Em'): 'F#1', ('Em', 'Bm'): 'A1',
    ('Bm', 'A'): 'B1', ('A', 'Bm'): 'A1', ('G', 'Em'): 'F#1', ('Em', 'G'): 'F#1',
    ('Bm', 'G'): 'A1', ('Em', 'A'): 'G1', ('D', 'G'): 'F#1', ('G', 'D'): 'C#2',
    ('Bm', 'D'): 'C#2', ('D', 'A'): 'B1', ('A', 'D'): 'C#2', ('Em', 'D'): 'E1',
    ('D', 'Em'): 'F#1', ('D', 'Bm'): 'C#2', ('G', 'Bm'): 'A1',
}

def bass_58(bar, ch, nxt, vel=95):
    r, f = ROOT[ch], FIFTH[ch]
    ap = STEP.get((ch, nxt), f)
    play(ba, bh, bar, f'{r}:4 {f}:2 {r}:2 {ap}:2', vel)

def bass_68(bar, ch, nxt, vel=99):
    r, f = ROOT[ch], FIFTH[ch]
    ap = STEP.get((ch, nxt), f)
    play(ba, bh, bar, f'{r}:4 {f}:2 {r}:4 {ap}:2', vel)

# ================= Intro (1-8, 5/8): G - A - G - A - Em - Bm - A - G =================
I_CH = ['G', 'A', 'G', 'A', 'Em', 'Bm', 'A', 'G']
for i, ch in enumerate(I_CH):
    b = INTRO + i; nxt = I_CH[(i + 1) % 8]
    pick_58(b, ch, vel=87)
    if i >= 4: bass_58(b, ch, nxt, vel=87)
    if i >= 4: st_pad(b, ch, vel=59)
pn_poly_58(INTRO, I_CH, vel=75)

# ================= Verse 1 (9-24, 5/8): G - A - Em - Bm x4 =================
V_CH = ['G', 'A', 'Em', 'Bm'] * 4
for i, ch in enumerate(V_CH):
    b = V1 + i; nxt = V_CH[i + 1] if i + 1 < 16 else 'G'
    pick_58(b, ch, vel=91, order=(0, 1, 2, 4, 3) if i % 2 else (0, 1, 2, 3, 4))
    bass_58(b, ch, nxt, vel=95)
    if i >= 8: st_pad(b, ch, vel=63)
pn_poly_58(V1, V_CH, vel=75)

V1_LYR = [
    (0,  'G4:2 B4:2 D5:2 B4:4', 'High in the stone'),
    (1,  'C#5:2 A4:2 E4:2 A4:4', 'watch-tow-er room'),
    (2,  'E4:2 G4:2 B4:2 G4:4', 'gears on the bench'),
    (3,  'F#4:2 D4:2 B3:2 D4:4', 'white sea-gull plume'),
    (4,  'G4:2 B4:2 D5:2 B4:4', 'one bro-ken clock'),
    (5,  'C#5:2 A4:2 E4:2 A4:4', 'lent him its spring'),
    (6,  'E4:2 G4:2 B4:2 G4:4', 'brass for the ribs'),
    (7,  'F#4:2 D4:2 B3:2 D4:4', 'sail for the wing'),
    (8,  'B4:2 D5:2 G4:2 B4:4', 'old fin-gers turn'),
    (9,  'C#5:2 E5:2 A4:2 C#5:4', 'key in the side'),
    (10, 'B4:2 G4:2 E4:2 G4:4', 'count-ing the beats'),
    (11, 'F#4:2 D4:2 B3:2 D4:4', 'wait-ing for tide'),
    (12, 'G4:2 B4:2 D5:2 B4:4', 'if it can lift'),
    (13, 'C#5:2 A4:2 E4:2 A4:4', 'o-ver the wall'),
    (14, 'E4:2 G4:2 B4:2 G4:4', 'winds of the bay'),
    (15, 'F#4:4 D4:4 r:2', 'hold it'),
]
for off, s, t in V1_LYR: vsing(V, V1 + off, s, t)

# ================= Chorus helper (16 bars, 6/8) =================
C_CH = ['G', 'A', 'Bm', 'Em', 'G', 'A', 'D', 'D', 'G', 'A', 'Bm', 'Em', 'G', 'A', 'G', 'G']
def build_chorus(start, final=False):
    for i, ch in enumerate(C_CH):
        b = start + i; nxt = C_CH[i + 1] if i + 1 < 16 else 'G'
        strum_68(b, ch, vel=107 if final else 103)
        pn_68(b, ch, vel=83 if final else 75)
        st_pad(b, ch, vel=83 if final else 71)
        bass_68(b, ch, nxt, vel=103)
    LYR = [
        (0,  'G4:4 B4:2 D5:4 B4:2', 'Wind the spring and'),
        (1,  'C#5:4 A4:2 E4:6', 'let it climb'),
        (2,  'F#4:4 D4:2 B3:4 D4:2', 'brass and can-vas'),
        (3,  'E4:4 G4:2 B4:6', 'out of time'),
        (4,  'G4:4 B4:2 D5:4 B4:2', 'o-ver cliffs and'),
        (5,  'C#5:4 A4:2 E4:6', 'sil-ver foam'),
        (6,  'F#4:4 D4:2 A4:4 F#4:2', 'sail the wind and'),
        (7,  'D4:6 r:6', 'home'),
        (8,  'G4:4 B4:2 D5:4 B4:2', 'Wind the spring and'),
        (9,  'C#5:4 A4:2 E4:6', 'let it fly'),
        (10, 'F#4:4 D4:2 B3:4 D4:2', 'clock-work bird a-'),
        (11, 'E4:4 G4:2 B4:6', 'cross the sky'),
        (12, 'G4:4 B4:2 D5:4 B4:2', 'where the o-cean'),
        (13, 'C#5:4 A4:2 E4:6', 'calls its name'),
        (14, 'D5:4 B4:2 G4:6', 'free at last' if final else 'sail a-way'),
        (15, 'G4:6 r:6', 'now'),
    ]
    # Make bar 7 'make it home' (3 syl) cleanly:
    LYR[7] = (7, 'F#4:2 D4:2 A4:4 r:4', 'make it home')
    for off, s, t in LYR: vsing(V, start + off, s, t)

build_chorus(C1, final=False)

# ================= Verse 2 (41-56, 5/8) =================
for i, ch in enumerate(V_CH):
    b = V2 + i; nxt = V_CH[i + 1] if i + 1 < 16 else 'G'
    pick_58(b, ch, vel=95, order=(0, 2, 1, 4, 3) if i % 2 else (0, 1, 2, 3, 4))
    bass_58(b, ch, nxt, vel=95)
    st_pad(b, ch, vel=67)
pn_poly_58(V2, V_CH, vel=79)

V2_LYR = [
    (0,  'G4:2 B4:2 D5:2 B4:4', 'Dawn breaks cold on'),
    (1,  'C#5:2 A4:2 E4:2 A4:4', 'gran-ite and grass'),
    (2,  'E4:2 G4:2 B4:2 G4:4', 'he steps out with'),
    (3,  'F#4:2 D4:2 B3:2 D4:4', 'wings made of brass'),
    (4,  'G4:2 B4:2 D5:2 B4:4', 'winds the rat-chet'),
    (5,  'C#5:2 A4:2 E4:2 A4:4', 'tight to the stop'),
    (6,  'E4:2 G4:2 B4:2 G4:4', 'holds it high a-'),
    (7,  'F#4:2 D4:2 B3:2 D4:4', 'bove the steep drop'),
    (8,  'B4:2 D5:2 G4:2 B4:4', 'lets his hands go'),
    (9,  'C#5:2 E5:2 A4:2 C#5:4', 'out to the air'),
    (10, 'B4:2 G4:2 E4:2 G4:4', 'one small dip then'),
    (11, 'F#4:2 D4:2 B3:2 D4:4', 'up like a prayer'),
    (12, 'G4:2 B4:2 D5:2 B4:4', 'gulls wheel round to'),
    (13, 'C#5:2 A4:2 E4:2 A4:4', 'fol-low its gleam'),
    (14, 'E4:2 G4:2 B4:2 G4:4', 'long past when the'),
    (15, 'F#4:4 D4:4 r:2', 'spring runs'),
]
# Make bar 15 complete ('spring ends'):
V2_LYR[15] = (15, 'F#4:4 D4:4 r:2', 'spring ends')
for off, s, t in V2_LYR: vsing(V, V2 + off, s, t)

# ================= Chorus 2 (57-72, 6/8) =================
build_chorus(C2, final=False)

# ================= Trade (73-80, 5/8 regrouped 2+3): Bass leads odd bars, Acoustic answers even bars =================
TR_CH = ['G', 'A', 'Em', 'Bm', 'G', 'A', 'D', 'A']
for i, ch in enumerate(TR_CH): set_h(TRADE + i, ch)
# Odd bars (73, 75, 77, 79): Fretless bass leads melodic 2+3 call (acoustic rests!)
play(ba, bh, TRADE,     'G1:2 D2:2 B1:2 G2:2 D2:2', 111)
play(ba, bh, TRADE + 2, 'E1:2 B1:2 G1:2 E2:2 B1:2', 111)
play(ba, bh, TRADE + 4, 'G1:2 B1:2 D2:2 G2:2 D2:2', 111)
play(ba, bh, TRADE + 6, 'D2:2 A1:2 F#1:2 D2:2 A1:2', 111)
# Even bars (74, 76, 78, 80): Acoustic answers with 2+3 accented strums/arpeggios, bass holds root
for k, ch in [(1, 'A'), (3, 'Bm'), (5, 'A'), (7, 'A')]:
    b = TRADE + k; b0 = BS(b)
    # 2+3 grouping: accent slot 0 and slot 4
    cput(ac, b, 0, 4, AC_SH[ch], 107, text=ch)
    cput(ac, b, 4, 4, AC_SH[ch], 103)
    cput(ac, b, 8, 2, AC_SH[ch], 87)
    r = ROOT[ch]
    play(ba, bh, b, f'{r}:4 r:6', 95)

# ================= Flight (81-92, 6/8, 12 bars): Crescendo + 8th-note triplet (e3) swells =================
FLT_CH = ['Em', 'A', 'G', 'Bm', 'Em', 'A', 'D', 'A', 'Em', 'A', 'G', 'A']
for i, ch in enumerate(FLT_CH):
    b = FLT + i; nxt = FLT_CH[i + 1] if i + 1 < 12 else 'G'
    strum_68(b, ch, vel=95 + min(24, i * 2))
    st_pad(b, ch, vel=67 + min(32, i * 3))             # RRG L15 crescendo swell!
    bass_68(b, ch, nxt, vel=99 + min(12, i))
    # Piano 8th-note triplet swells on beats 1 and 4 (Slow Triplets!)
    pts = PN_OST[ch]
    play(pn, ph, b, f'{pts[3]}:e3 {pts[2]}:e3 {pts[1]}:e3 {pts[0]}:e3 {pts[1]}:e3 {pts[2]}:e3 {pts[3]}:e3 {pts[2]}:e3 {pts[1]}:e3', 79 + min(16, i))

FLT_LYR = [
    (0,  'E4:e3 G4:e3 B4:e3 E5:4 r:4', 'High on the warm wind'),
    (1,  'C#5:e3 A4:e3 E4:e3 A4:4 r:4', 'out past the light-house'),
    (2,  'G4:e3 B4:e3 D5:e3 B4:4 r:4', 'wings catch the up-draft'),
    (3,  'F#4:4 D4:2 B3:6', 'nev-er fall'),
    (4,  'E4:e3 G4:e3 B4:e3 E5:4 r:4', 'real gulls be-side it'),
    (5,  'C#5:e3 A4:e3 E4:e3 A4:4 r:4', 'glid-ing in cir-cles'),
    (6,  'D4:e3 F#4:e3 A4:e3 D5:4 r:4', 'spring stops its tick-ing'),
    (7,  'C#5:4 A4:2 E4:6', 'still it flies'),
    (8,  'E4:4 G4:2 B4:6', 'o-ver the'),
    (9,  'C#5:4 A4:2 E4:6', 'o-pen sea'),
    (10, 'G4:4 B4:2 D5:6', 'bright and free'),
    (11, 'C#5:6 E5:6', 'now soar'),
]
# Check exact syllable counts on FLT_LYR (3+1 = 4 notes on bars 0,1,2,4,5,6; 3 notes on 3,7,8,9,10; 2 notes on 11):
FLT_LYR[0] = (0, 'E4:e3 G4:e3 B4:e3 E5:4 r:4', 'High on warm wind')          # 4 syl
FLT_LYR[1] = (1, 'C#5:e3 A4:e3 E4:e3 A4:4 r:4', 'past the white wall')       # 4 syl
FLT_LYR[2] = (2, 'G4:e3 B4:e3 D5:e3 B4:4 r:4', 'wings catch the breeze')     # 4 syl
FLT_LYR[4] = (4, 'E4:e3 G4:e3 B4:e3 E5:4 r:4', 'gulls all a-round')          # 4 syl
FLT_LYR[5] = (5, 'C#5:e3 A4:e3 E4:e3 A4:4 r:4', 'cir-cling the bay')         # 4 syl
FLT_LYR[6] = (6, 'D4:e3 F#4:e3 A4:e3 D5:4 r:4', 'spring stops its beat')     # 4 syl
for off, s, t in FLT_LYR: vsing(V, FLT + off, s, t)

# ================= Final Chorus (93-108, 6/8) =================
build_chorus(CF, final=True)

# ================= Outro (109-120, 5/8, 12 bars): strips back to Open G + 4-against-5 piano =================
OUT_CH = ['G', 'A', 'Em', 'Bm', 'G', 'A', 'G', 'A', 'G', 'A', 'G', 'G']
for i, ch in enumerate(OUT_CH):
    b = OUTRO + i; nxt = OUT_CH[i + 1] if i + 1 < 12 else 'G'
    if i < 11:
        pick_58(b, ch, vel=max(63, 91 - 2 * i))
        if i < 8: bass_58(b, ch, nxt, vel=max(67, 87 - 2 * i))
        if i < 6: st_pad(b, ch, vel=63)
    else:
        set_h(b, 'G')
        cput(ac, b, 0, 10, AC_SH['G'], 79, text='G', ring=True)
        cput(st, b, 0, 10, chord_notes(st, ST_VOI['G'], lo=0, hi=14), 59, ring=True)
        play(ba, bh, b, 'G1:10', 75)
pn_poly_58(OUTRO, OUT_CH[:10], vel=71)

vsing(V, OUTRO + 4, 'G4:2 B4:2 D5:6', 'Sail the wind')
vsing(V, OUTRO + 5, 'C#5:2 A4:2 E4:6', 'out to sea')
vsing(V, OUTRO + 6, 'G4:4 B4:6', 'free now')
vsing(V, OUTRO + 8, 'G4:10', 'home')

# ================= Drums: 5/8 (3+2 & 2+3) and 6/8 (compound duple) =================
DR = Drums(Q); dh = make_dh(DR)

def d58(bar, style='v1', crash=False, fill=False):
    # 10 sixteenth slots per bar: 3+2 accents at slots 0 and 6; 2+3 accents at slots 0 and 4
    if style == 'intro':
        drow(DR, bar, {K_: 'X.....x...', RIDE: 'x.o.o.x.o.'})
    elif style == 'v1':
        drow(DR, bar, {K_: 'X.....X...' if bar % 2 == 0 else 'X...x.X...', SS: '....o...o.', HAT: 'x.o.o.x.o.'})
    elif style == 'v2':
        drow(DR, bar, {K_: 'X...x.X...' if bar % 2 == 0 else 'X.....X.x.', SN: '....o...o.', HAT: 'x.o.o.x.o.'})
    elif style == 'tr_b':
        drow(DR, bar, {K_: 'X...x.....', SS: '..o.....o.', RIDE: 'x.o.x.o.o.'})
    elif style == 'tr_a':
        drow(DR, bar, {K_: 'X...X.....', SN: '..X.....X.', OHAT: 'x...x.....'})
    if crash: dh(BS(bar), CRASH, 111)
    if fill:
        b0 = BS(bar)
        for idx, g in enumerate([SN, T1, T2, T3]): dh(b0 + (6 + idx) * S, g, 95 + 8 * idx)

def d68(bar, style='chorus', crash=False, fill=False):
    # 12 sixteenth slots per bar: compound duple (beats at 0 and 6)
    if style == 'chorus':
        drow(DR, bar, {K_: 'X.....x...' + ('x.' if bar % 2 else '..'),
                       SN: '......X.....', RIDE: 'x.o.o.x.o.o.'})
    elif style == 'flight':
        drow(DR, bar, {K_: 'X...x.X...x.', SN: '......X.....', T3: '..o.....o...', RIDE: 'x.o.o.x.o.o.'})
    if crash: dh(BS(bar), CRASH, 119)
    if fill:
        b0 = BS(bar)
        for idx, g in enumerate([SN, T1, T2, T3]): dh(b0 + (8 + idx) * S, g, 99 + 6 * idx)

for i in range(4, 8): d58(INTRO + i, 'intro', crash=(i == 4), fill=(i == 7))
for i in range(16): d58(V1 + i, 'v1', crash=(i in (0, 8)), fill=(i in (7, 15)))
for i in range(16): d68(C1 + i, 'chorus', crash=(i in (0, 8)), fill=(i in (7, 15)))
for i in range(16): d58(V2 + i, 'v2', crash=(i in (0, 8)), fill=(i in (7, 15)))
for i in range(16): d68(C2 + i, 'chorus', crash=(i in (0, 8)), fill=(i in (7, 15)))
for i in range(8): d58(TRADE + i, 'tr_b' if i % 2 == 0 else 'tr_a', crash=(i == 0), fill=(i == 7))
for i in range(12): d68(FLT + i, 'flight', crash=(i in (0, 4, 8)), fill=(i in (3, 7, 11)))
for i in range(16): d68(CF + i, 'chorus', crash=(i in (0, 8)), fill=(i in (7, 15)))
for i in range(8): d58(OUTRO + i, 'intro', crash=(i == 0))
dh(BS(OUTRO + 11), [K_, CRASH], 87)

DR.flush(dr, gpcore.cursor * 105)

write(OUT, "The Clockmaker's Albatross", TEMPO,
      [(ac, 25, 0, False, 0), (pn, 0, 1, False, 0), (st, 48, 2, False, 0),
       (ba, 35, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2, 3], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
