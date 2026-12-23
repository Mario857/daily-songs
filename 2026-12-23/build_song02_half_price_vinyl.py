"""Song 02 (2026-12-23): 'Half-Price Vinyl on Sunday' - driving Britpop / garage-rock storytelling anthem (Oasis / Arctic Monkeys /
The Strokes / pub-rock energy), 124 BPM, 95 bars = 91 x 4/4 + 4 x 2/4 punch-stop bars = 3:00.0.
Key: E Mixolydian (E F# G# A B C# D; D natural = Mixolydian b7). Chords: E, D, A, Bm7, F#m7, C#m7, Esus4 (no G#dim).
Tuning: Standard guitars (E4 B3 G3 D3 A2 E2), NO capo; Drawbar Organ (16); 4-string Standard bass (G2 D2 A1 E1).
Tracks: Rhythm Guitar (Overdrive, 29), Lead Guitar (Overdrive, 29), Hammond Organ (16), Picked Bass (34), Voice (53, lyrics), Drums (ch 9).
Docs: Real Rhythm Guitar (Lizzio) -> three loudness levels 111/79/47, accents vs ghost strums, dead-note chucks on the backbeat, stop-time;
Sixteenth-Note Permutations -> three rotated one-bar 16th strum cells in the verses (different hit/rest slots per beat), 8th drive in choruses;
Understanding Meter -> simple quadruple 4/4 groove broken by simple-double 2/4 punch-stop bars before every chorus;
Slow Triplets -> quarter-note-triplet vocal / lead / organ swell in the bridge.
Story: Every rainy Sunday at a Ghent flea market, teenage guitarist Bram digs through wet milk crates for a rumoured 1974 Belgian fuzz-rock
single; he finds a scratched 45 under a stack of accordion records, bargains the seller down to four euros and runs home to drop the needle."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, chord as cput, S

TEMPO = 124
SCALE = [4, 6, 8, 9, 11, 1, 2]          # E F# G# A B C# D (E Mixolydian)
STD   = [64, 59, 55, 50, 45, 40]
BASS  = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '02_Half_Price_Vinyl_on_Sunday_garage-britpop_E-mixolydian_standard.gp5')

reset(); SEC = {}
def sec(name, n, meter='4/4'):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter=meter)
sec('Intro: Sunday rain in Ghent', 4)                     # 1-4
sec('Verse 1: milk crates', 12)                           # 5-16
sec('Pre-chorus 1: cold rain, cold hands', 4)             # 17-20
sec('Stop (2/4): punch', 2, '2/4')                        # 21-22
sec('Chorus 1: Half-Price Vinyl', 12)                     # 23-34
sec('Verse 2: under the polka stacks', 12)                # 35-46
sec('Pre-chorus 2: price tag says ten', 4)                # 47-50
sec('Stop (2/4): bargain', 2, '2/4')                      # 51-52
sec('Chorus 2: Half-Price Vinyl', 12)                     # 53-64
sec('Bridge: quarter-note-triplet swell', 8)              # 65-72
sec('Lead break: four euros', 8)                          # 73-80
sec('Final chorus: drop the needle', 12)                  # 81-92
sec('Outro: the fuzz plays', 3)                           # 93-95
NB = len(gpcore.BARS); assert NB == 95
INTRO, V1, P1, ST1, C1, V2, P2, ST2, C2, BRG, LB, CF, OUTRO = SEC.values()

rg = TrackBuilder(STD, 'Rhythm Guitar (Crunch, Standard)')
ld = TrackBuilder(STD, 'Lead Guitar (Overdrive, Standard)')
og = TrackBuilder(STD, 'Hammond Organ')
ba = TrackBuilder(BASS, 'Picked Bass (Standard)')
dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(STD, 'Voice')
bh = Hand(ba, 0, 7, 3)
lh = Hand(ld, 5, 15, 10)
V  = Voice(vo, Hand(vo, 0, 14, 5))

RG_SH = {
    'E':     rg.shape([0, 0, 1, 2, 2, 0]),        # E2 B2 E3 G#3 B3 E4
    'D':     rg.shape([2, 3, 2, 0, 'x', 'x']),    # D3 A3 D4 F#4
    'A':     rg.shape([0, 2, 2, 2, 0, 'x']),      # A2 E3 A3 C#4 E4
    'Bm7':   rg.shape([2, 3, 2, 4, 2, 'x']),      # B2 F#3 A3 D4 F#4
    'F#m7':  rg.shape([2, 2, 2, 2, 4, 2]),        # F#2 C#3 E3 A3 C#4 F#4
    'C#m7':  rg.shape(['x', 5, 4, 6, 4, 'x']),    # C#3 G#3 B3 E4
    'Esus4': rg.shape([0, 0, 2, 2, 2, 0]),        # E2 B2 E3 A3 B3 E4
}
DEAD = [(s, 0, 'dead') for s in (1, 2, 3, 4)]
def oshape(names):
    out, s = [], 0
    for nm in names:
        m = N(nm)
        while not (0 <= m - STD[s] <= 12): s += 1
        out.append((s + 1, m - STD[s], 'normal')); s += 1
    return out
OG_SH = {'E': oshape(['G#4', 'E4', 'B3']), 'D': oshape(['F#4', 'D4', 'A3']), 'A': oshape(['E4', 'C#4', 'A3']),
         'Bm7': oshape(['F#4', 'D4', 'B3']), 'F#m7': oshape(['E4', 'C#4', 'A3']), 'C#m7': oshape(['E4', 'B3', 'G#3']),
         'Esus4': oshape(['E4', 'B3', 'A3'])}

CH = {}
def setp(start, prog):
    for i, c in enumerate(prog): CH[start + i] = c
PI = ['E', 'D', 'A', 'E']
PV = ['E', 'D', 'A', 'E', 'E', 'D', 'A', 'E', 'F#m7', 'A', 'Bm7', 'D']
PP = ['C#m7', 'A', 'Bm7', 'D']
PS = ['D', 'Esus4']
PC = ['E', 'D', 'A', 'E', 'E', 'D', 'A', 'A', 'C#m7', 'Bm7', 'D', 'E']
PB = ['F#m7', 'A', 'Bm7', 'D', 'F#m7', 'A', 'D', 'Esus4']
PL = ['E', 'D', 'A', 'E', 'E', 'D', 'A', 'Esus4']
PO = ['A', 'D', 'E']
for st, pr in ((INTRO, PI), (V1, PV), (P1, PP), (ST1, PS), (C1, PC), (V2, PV), (P2, PP), (ST2, PS), (C2, PC),
               (BRG, PB), (LB, PL), (CF, PC), (OUTRO, PO)):
    setp(st, pr)
H = {b: [(0, CH[b])] for b in CH}

# ---------------- Rhythm guitar: Lizzio 111/79/47 levels, rotated 16th cells, dead chucks ----------------
F_, T_ = False, True
VA = [(0, 2, 111, F_), (2, 1, 47, F_), (3, 1, 79, F_), (4, 2, 79, T_), (6, 1, 79, F_), (7, 1, 47, F_),
      (8, 2, 111, F_), (10, 1, 47, F_), (11, 1, 79, F_), (12, 2, 79, T_), (14, 1, 79, F_), (15, 1, 47, F_)]
VB = [(0, 1, 111, F_), (1, 1, 47, F_), (2, 2, 79, F_), (4, 2, 79, T_), (6, 2, 111, F_), (9, 1, 47, F_),
      (10, 2, 79, F_), (12, 2, 79, T_), (14, 2, 111, F_)]
VC = [(0, 3, 111, F_), (3, 1, 47, F_), (4, 2, 79, T_), (6, 1, 79, F_), (7, 2, 111, F_), (10, 1, 47, F_),
      (11, 1, 79, F_), (12, 2, 79, T_), (14, 1, 79, F_), (15, 1, 111, F_)]
CA = [(0, 2, 111, F_), (2, 2, 79, F_), (4, 2, 111, F_), (6, 1, 79, F_), (7, 1, 47, F_), (8, 2, 111, F_),
      (10, 2, 79, F_), (12, 2, 111, F_), (14, 2, 79, F_)]
CB = [(0, 2, 111, F_), (2, 2, 79, F_), (4, 2, 111, F_), (6, 2, 79, F_), (8, 2, 111, F_), (10, 1, 47, F_),
      (11, 1, 79, F_), (12, 2, 111, F_), (14, 2, 111, F_)]
PRE = [(0, 2, 111, F_), (2, 2, 47, F_), (4, 2, 111, F_), (6, 2, 47, F_), (8, 2, 111, F_), (10, 2, 47, F_),
       (12, 2, 111, F_), (14, 2, 79, F_)]
STOPA = [(0, 2, 111, F_), (3, 1, 111, F_)]
STOPB = [(0, 2, 111, F_)]
def strum(bar, pat, label=True):
    c = CH[bar]
    for k, (sl, ln, vel, dead) in enumerate(pat):
        cput(rg, bar, sl, ln, DEAD if dead else RG_SH[c], vel, text=(c if label and k == 0 else None), ring=(not dead and ln >= 2))
for i in range(4): strum(INTRO + i, CA if i % 2 == 0 else CB)
VROT = [VA, VB, VC]
for Vb in (V1, V2):
    for i in range(12): strum(Vb + i, VROT[(i + (Vb == V2)) % 3])
for P in (P1, P2):
    for i in range(4): strum(P + i, PRE)
for St in (ST1, ST2):
    strum(St, STOPA); strum(St + 1, STOPB)
for C in (C1, C2, CF):
    for i in range(12): strum(C + i, CB if i % 4 == 3 else CA)
for i in range(8):
    b = BRG + i
    cput(rg, b, 0, 8, RG_SH[CH[b]], 79, text=CH[b], ring=True)
    cput(rg, b, 8, 6, RG_SH[CH[b]], 79 if i < 4 else 95, ring=True)
for i in range(8): strum(LB + i, VROT[i % 3] if i < 4 else (CB if i == 7 else CA))
strum(OUTRO, CA); strum(OUTRO + 1, CB)
cput(rg, OUTRO + 2, 0, 12, RG_SH['E'], 111, text='E', ring=True)

# ---------------- Hammond organ: off-beat stabs, chorus pads, bridge quarter-note-triplet swell ----------------
def ostab(bar, sl, ln, vel=87):
    cput(og, bar, sl, ln, OG_SH[CH[bar]], vel)
for Vb in (V1, V2):
    for i in range(12):
        b = Vb + i
        for sl in ((2, 10) if i % 2 == 0 else (2, 7, 10)): ostab(b, sl, 1, 87 if Vb == V1 else 95)
for P in (P1, P2):
    for i in range(4): cput(og, P + i, 0, 16, OG_SH[CH[P + i]], 75 + i * 6, ring=True)
for St in (ST1, ST2):
    ostab(St, 0, 2, 111); ostab(St, 3, 1, 111); ostab(St + 1, 0, 2, 111)
for C in (C1, C2, CF):
    for i in range(12):
        b = C + i
        cput(og, b, 0, 8, OG_SH[CH[b]], 83, ring=True); cput(og, b, 8, 6, OG_SH[CH[b]], 79, ring=True)
for i in range(8):
    b = BRG + i; b0 = BS(b)
    for k in range(3): og.put(b0 + k * 280, 280, OG_SH[CH[b]], 71 + k * 8, grid='trip', ring=True)
    og.put(b0 + 8 * S, 8 * S, OG_SH[CH[b]], 87, grid='straight', ring=True)
for i in range(8):
    b = LB + i
    for sl in (2, 6, 10, 14): ostab(b, sl, 1, 95)
for i in range(3): cput(og, OUTRO + i, 0, 16 if i < 2 else 12, OG_SH[CH[OUTRO + i]], 83 - 4 * i, ring=True)

# ---------------- Lead guitar ----------------
def lp(bar, s, vel=103, **kw):
    play(ld, lh, bar, s, vel, **kw)
def hook(bar, vel=103):
    lp(bar,     'B4:2 E5:2 B4:2 G#4:2 F#4:2 E4:2 F#4:4', vel)
    lp(bar + 1, 'A4:2 D5:2 A4:2 F#4:2 E4:2 D4:2 E4:4', vel)
    lp(bar + 2, 'C#5:2 E5:2 C#5:2 A4:2 B4:2 A4:2 E4:4', vel)
    lp(bar + 3, 'G#4:4 B4:4 E5:8', vel)
hook(INTRO)
for Vb in (V1, V2):
    lp(Vb + 3,  'r:10 B4:2 C#5:2 B4:2', 99)
    lp(Vb + 7,  'r:10 E5:2 B4:2 G#4:2', 99)
    lp(Vb + 11, 'r:10 A4:2 B4:2 D5:2', 103)
for C in (C1, C2, CF):
    lp(C + 3,  'r:12 B4:2 E5:2', 103)
    lp(C + 7,  'r:12 C#5:2 E5:2', 103)
BRL = ['A4 C#5 E5', 'E4 A4 C#5', 'B4 D5 F#5', 'A4 D5 F#5', 'A4 C#5 E5', 'E4 A4 C#5', 'A4 D5 F#5', 'E5 B4 A4']
for i in range(8):
    lp(BRG + i, 'r:8 ' + ' '.join(n + ':q3' for n in BRL[i].split()), 95 + (i % 4) * 4)
hook(LB, 111)
lp(LB + 4, 'E5:2 F#5:2 E5:2 B4:2 G#4:4 B4:4', 111)
lp(LB + 5, 'F#5:2 E5:2 D5:2 A4:2 F#4:4 A4:4', 111)
lp(LB + 6, 'E5:3 C#5:3 A4:2 B4:3 C#5:3 E5:2', 115)
lp(LB + 7, 'E5:4 B4:4 A4:4 r:4', 115)
lp(OUTRO,     'C#5:2 E5:2 C#5:2 A4:2 B4:2 A4:2 E4:4', 103)
lp(OUTRO + 1, 'A4:2 D5:2 A4:2 F#4:2 E4:2 D4:2 E4:4', 99)
lp(OUTRO + 2, 'G#4:4 B4:4 E5:4 r:4', 95, ring=True)

# ---------------- Voice & original lyrics ----------------
VM = ['B4:2 B4:2 G#4:2 E4:2 F#4:4 r:4', 'F#4:2 A4:2 F#4:2 E4:2 D4:4 r:4', 'E4:2 C#4:2 E4:2 F#4:2 E4:4 r:4',
      'G#4:4 F#4:2 E4:4 r:6', 'B4:2 B4:2 G#4:2 B4:2 C#5:4 r:4', 'A4:2 B4:2 A4:2 F#4:2 E4:4 r:4',
      'E4:2 F#4:2 A4:2 B4:2 C#5:4 r:4', 'B4:4 G#4:2 E4:4 r:6', 'C#5:2 C#5:2 A4:2 F#4:2 E4:4 r:4',
      'E4:2 F#4:2 A4:2 C#5:2 B4:4 r:4', 'D5:2 B4:2 A4:2 F#4:2 E4:4 r:4', 'F#4:4 E4:2 D4:4 r:6']
VV1 = ['Sun-day rain in Ghent', 'Bram is up at eight', 'milk crates soaked and gray', 'stalls of junk',
       'Old men sell their past', 'ac-cor-di-ons, lamps', 'he flicks through the wet', 'card-board sleeves',
       'ru-mours swear it hides', 'Bel-gian fuzz on wax', 'sev-en-ty four press', 'one he needs']
VV2 = ['Third crate from the left', 'un-der pol-ka stacks', 'some-thing small and black', 'for-ty-five',
       'Scratched but still it shines', 'la-bel says the name', 'heart is ham-mer-ing', 'here it is',
       'Ten eu-ros, he grins', 'Bram says four is fair', 'coins on the wet stall', 'deal is done']
for i in range(12):
    vsing(V, V1 + i, VM[i], VV1[i]); vsing(V, V2 + i, VM[i], VV2[i])
PM = ['E4:4 G#4:4 B4:4 C#5:4', 'C#5:4 B4:4 A4:4 E4:4', 'D5:4 B4:4 F#4:4 A4:4', 'A4:4 D5:4 r:8']
for P, words in ((P1, ['Cold rain, cold hands', 'still he digs on', 'one more crate, Bram', 'dig deep']),
                 (P2, ['Hold it up high', 'grooves catch the rain', 'price tag says ten', 'too much'])):
    for i in range(4): vsing(V, P + i, PM[i], words[i])
vsing(V, ST1 + 1, 'r:4 B4:2 E5:2', 'half price')
vsing(V, ST2 + 1, 'r:4 B4:2 E5:2', 'four, sold')
def sing_chorus(bar, t4, t12):
    vsing(V, bar,      'E5:3 E5:3 B4:4 G#4:6',             'Half price vin-yl')
    vsing(V, bar + 1,  'F#4:2 A4:2 F#4:4 r:8',             'on Sun-day')
    vsing(V, bar + 2,  'E4:2 E4:2 F#4:2 A4:2 C#5:4 r:4',   'rain on the milk crates')
    vsing(V, bar + 3,  'B4:4 G#4:4 E4:4 r:4',              t4)
    vsing(V, bar + 4,  'E5:3 E5:3 B4:4 G#4:6',             'Half price vin-yl')
    vsing(V, bar + 5,  'F#4:2 A4:2 D5:4 r:8',              'four eu-ros')
    vsing(V, bar + 6,  'C#5:2 B4:2 A4:2 E4:2 C#5:4 r:4',   'fuzz from sev-en-ty')
    vsing(V, bar + 7,  'B4:4 A4:4 E4:4 r:4',               'four on wax')
    vsing(V, bar + 8,  'E4:2 G#4:2 B4:2 C#5:2 B4:4 r:4',   'run home through the rain')
    vsing(V, bar + 9,  'D5:2 B4:2 A4:2 F#4:2 E4:4 r:4',    'drop the nee-dle down')
    vsing(V, bar + 10, 'F#4:2 A4:2 B4:2 A4:2 F#4:4 r:4',   'let the old fuzz roar')
    vsing(V, bar + 11, 'G#4:4 B4:4 E5:4 r:4',              t12)
sing_chorus(C1, 'dig-ging deep', 'Sun-day sound')
sing_chorus(C2, 'one more crate', 'turn it up')
sing_chorus(CF, 'nee-dle down', 'Sun-day sound')
BM = ['C#5:q3 B4:q3 A4:q3 F#4:8', 'E4:q3 F#4:q3 A4:q3 C#5:8', 'D5:q3 B4:q3 A4:q3 F#4:8', 'F#4:q3 A4:q3 B4:q3 A4:8',
      'A4:q3 C#5:q3 E5:q3 C#5:8', 'C#5:q3 B4:q3 A4:q3 E4:8', 'D5:q3 B4:q3 A4:q3 F#4:8', 'E4:q3 A4:q3 B4:q3 r:8']
BW = ['Ev-ery Sun-day', 'wet card-board crates', 'old pol-ka stacks', 'dust, rain and dreams',
      'then a black disc', 'scratched like a road', 'lost fuzz re-turns', 'Bram runs home']
for i in range(8): vsing(V, BRG + i, BM[i], BW[i])

# ---------------- Bass: driving pick, root/5th on the beat, off-beat approaches ----------------
ROOT  = {'E': 'E1', 'D': 'D2', 'A': 'A1', 'Bm7': 'B1', 'F#m7': 'F#1', 'C#m7': 'C#2', 'Esus4': 'E1'}
FIFTH = {'E': 'B1', 'D': 'A1', 'A': 'E2', 'Bm7': 'F#2', 'F#m7': 'C#2', 'C#m7': 'G#1', 'Esus4': 'B1'}
ALL = [rg, ld, og, vo]
def sounding(t0, t1):
    out = []
    for tb in ALL:
        for e in tb.ev:
            if e['start'] < t1 and e['start'] + e['length'] > t0:
                out += [tb.tuning[s - 1] + f for s, f, typ in e['notes'] if typ != 'dead']
    return out
def approach(t0, ln, nxt, cur):
    nr = N(nxt); snd = sounding(t0, t0 + ln)
    for m in (nr - 2, nr - 1, nr + 1, nr + 2):
        if m % 12 not in SCALE or m < 28: continue
        if any((m - x) % 12 in (1, 11) for x in snd): continue
        if snd and min(snd) - m < 5: continue
        return m
    return N(FIFTH[cur]) if abs(N(FIFTH[cur]) - nr) <= 7 else N(ROOT[cur])
def next_root(bar):
    return ROOT[CH[bar + 1]] if bar < NB else ROOT['E']
def gen(bar, cells, vel=103):
    c = CH[bar]; b0 = BS(bar)
    for sl, ln, k in cells:
        m = approach(b0 + sl * S, ln * S, next_root(bar), c) if k == 'a' else N(ROOT[c] if k == 'r' else FIFTH[c])
        ba.put(b0 + sl * S, ln * S, [bh(m)], vel, grid='straight')
DRV  = [(0, 2, 'r'), (2, 2, 'r'), (4, 2, 'r'), (6, 2, 'f'), (8, 2, 'r'), (10, 2, 'r'), (12, 2, 'f'), (14, 2, 'a')]
DRV2 = [(0, 3, 'r'), (3, 1, 'r'), (4, 2, 'f'), (6, 2, 'r'), (8, 2, 'r'), (10, 1, 'f'), (11, 1, 'r'), (12, 2, 'r'), (14, 2, 'a')]
VRS  = [(0, 4, 'r'), (6, 2, 'f'), (8, 3, 'r'), (11, 1, 'r'), (12, 2, 'f'), (14, 2, 'a')]
PREB = [(0, 2, 'r')] + [(k, 2, 'r') for k in range(2, 14, 2)] + [(14, 2, 'a')]
BRGB = [(0, 6, 'r'), (6, 2, 'f'), (8, 6, 'r'), (14, 2, 'a')]
for i in range(4): gen(INTRO + i, DRV if i % 2 == 0 else DRV2)
for Vb in (V1, V2):
    for i in range(12): gen(Vb + i, DRV2 if i % 4 == 3 else VRS)
for P in (P1, P2):
    for i in range(4): gen(P + i, PREB, 103 + 4 * i)
for St in (ST1, ST2):
    gen(St, [(0, 2, 'r'), (3, 1, 'r')], 119); gen(St + 1, [(0, 2, 'r')], 119)
for C in (C1, C2, CF):
    for i in range(12): gen(C + i, DRV2 if i % 4 == 3 else DRV, 111)
for i in range(8): gen(BRG + i, [(0, 8, 'r'), (8, 8, 'f')] if i == 7 else BRGB, 95)
for i in range(8): gen(LB + i, DRV2 if i % 2 else DRV, 111)
gen(OUTRO, DRV, 103); gen(OUTRO + 1, DRV2, 99)
ba.put(BS(OUTRO + 2), 12 * S, [bh(N('E1'))], 103, grid='straight')

# ---------------- Drums ----------------
DR = Drums(Q); dh = make_dh(DR)
def groove(b, cym=HAT, crash=False, fill=None, var=0, vel_s=119):
    b0 = BS(b)
    if crash: dh(b0, [CRASH], 111)
    for i in range(8): dh(b0 + i * 2 * S, [cym], 95 if i % 2 == 0 else 79)
    kicks = [(0, 8, 10), (0, 3, 8, 10), (0, 6, 8, 14), (0, 8, 11, 14)][var % 4]
    for sl in kicks: dh(b0 + sl * S, [K_], 111)
    dh(b0 + 4 * S, [SN], vel_s); dh(b0 + 12 * S, [SN], vel_s)
    if var % 4 == 1: dh(b0 + 7 * S, [SN], 63)
    if fill:
        for k, pc in enumerate(fill): dh(b0 + (12 + k) * S, [pc], 111)
F1 = [SN, T1, T2, T3]; F2 = [SN, SN, T1, T3]; F3 = [T1, T2, SN, K_]; F4 = [T1, T1, T2, T3]
for i in range(4): groove(INTRO + i, cym=HAT, crash=(i == 0), var=i, fill=(F1 if i == 3 else None))
for Vb, cy in ((V1, HAT), (V2, RIDE)):
    for i in range(12):
        groove(Vb + i, cym=cy if i < 8 else OHAT, crash=(i in (0, 8)), var=i % 3 + (Vb == V2),
               fill=(F2 if i == 3 else (F3 if i == 7 else (F4 if i == 11 else None))), vel_s=111)
for P in (P1, P2):
    for i in range(4):
        b0 = BS(P + i)
        if i == 0: dh(b0, [CRASH], 111)
        for k in range(8): dh(b0 + k * 2 * S, [K_, OHAT if P == P2 else HAT], 95 + i * 4)
        for sl in (4, 12): dh(b0 + sl * S, [SN], 119)
        if i == 3:
            for k in range(4): dh(b0 + (12 + k) * S, [SN], 95 + k * 8)
for St in (ST1, ST2):
    b0 = BS(St); dh(b0, [K_, CRASH], 127); dh(b0 + 3 * S, [K_, SN], 119)
    b0 = BS(St + 1); dh(b0, [K_, CRASH], 127)
    dh(b0 + 6 * S, [SN] if St == ST1 else [T1], 103); dh(b0 + 7 * S, [SN] if St == ST1 else [T3], 111)
for C in (C1, C2, CF):
    for i in range(12):
        groove(C + i, cym=OHAT if i < 8 else RIDE, crash=(i in (0, 4, 8)), var=(i + (C == C2)) % 4,
               fill=(F1 if i == 3 else (F4 if i == 7 else (F2 if i == 11 else None))))
for i in range(8):
    b0 = BS(BRG + i)
    if i in (0, 4): dh(b0, [CRASH], 103)
    for k in range(3): dh(b0 + k * 280, [T3 if k < 2 else SN, RIDE], 79 + k * 8 + (i // 4) * 8)
    dh(b0, [K_], 103); dh(b0 + 8 * S, [K_, RIDE], 95); dh(b0 + 12 * S, [SN, RIDE], 103 + (i % 2) * 8)
    if i == 3: dh(b0 + 14 * S, [T2], 95)
    if i == 7: dh(b0 + 14 * S, [SN, T1], 111); dh(b0 + 15 * S, [T2, T3], 119)
for i in range(8): groove(LB + i, cym=RIDE if i < 4 else OHAT, crash=(i in (0, 4)), var=i, fill=(F3 if i == 3 else (F1 if i == 7 else None)))
groove(OUTRO, cym=OHAT, crash=True, var=2); groove(OUTRO + 1, cym=OHAT, var=1, fill=F4)
dh(BS(OUTRO + 2), [K_, CRASH], 119); dh(BS(OUTRO + 2) + 8 * S, [RIDE], 79)
DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Half-Price Vinyl on Sunday', TEMPO,
      [(rg, 29, 0, False, 0), (ld, 29, 1, False, 0), (og, 16, 2, False, 0),
       (ba, 34, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 3], drum_track=6, vocal=True))
print('BUILT OK:', SEC, 'syllables=', V.count)
