"""Song 01 (2026-12-16): 'The Salt Steps' - groove metal, groove first, 4/4 throughout, 106 BPM, 80 bars = 3:01.1.
B Dorian (B C# D E F# G# A; G# is the Dorian 6th, E5 is the Dorian IV). Guitars in DROP B (B F# B E G# C#, low to high):
every open string is in B Dorian, and a first for a daily metal song in the log.
Story: the last salt harvester on the island of Soline rakes the old salt pans by hand on the night of the big tide.
Main idea: ONE hooky riff on palm-muted power-chord 16th-QUINTUPLETS with rests, in alternating 2+3 / 3+2 accent cells
(Mario's 'Five Bells Below' feel): '5B.Bb.' (2+3) | '5bb.B.' (3+2) | one hit + four rests | D5 quarter, B5 dotted quarter = space.
Pass to pass the hit / chug / rest slots and accent groupings change ('.Bb.B'  displaced, 'B..Bb'  3+2 with rests, 'B.B.b',
'bb.Bb'), never one looped cell. Verses: plain palm-muted quarter notes. Pre-chorus: the Polymeter sheet's 3:4 in small doses.
Breakdown: half-time half-note triplets + quintuplets. Trade (Tool-like, 4/4): the bass leads with its own riff line."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import Riff, derive_harmony, auto_bass, make_dh, make_kit, K_, SN, SS, HAT, OHAT, RIDE, CRASH, CHINA, T1, T2, T3, Q, QU
from day15kit import spec, sing as vsing, play, S

TEMPO = 106
SCALE = [11, 1, 2, 4, 6, 8, 9]                         # B C# D E F# G# A
GTR = [61, 56, 52, 47, 42, 35]                         # drop B, high -> low
BASSN = [47, 42, 35, 30, 23]                           # 5-string drop B bass (B0 F#1 B1 E2 G#2), an octave under the guitar
STD = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '01_The_Salt_Steps_groove-metal_B-dorian_drop-B.gp5')
reset(); SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro: the pans at dusk', 4)                      # 1
sec('Riff: the rake (quintuplet cells)', 8)            # 5
sec('Verse 1: the last harvester', 8)                  # 13
sec('Pre-chorus 1 (3 against 4)', 4)                   # 21
sec('Chorus 1', 8)                                     # 25
sec('Verse 2: the tide comes in', 8)                   # 33
sec('Pre-chorus 2', 4)                                 # 41
sec('Chorus 2', 8)                                     # 45
sec('Trade: bass leads, guitar answers', 8)            # 53
sec('Breakdown: the big tide (half-time)', 8)          # 61
sec('Final chorus', 8)                                 # 69
sec('Outro: white gold', 4)                            # 77
NB = len(gpcore.BARS); assert NB == 80
INTRO, RIFF, V1, P1, C1, V2, P2, C2, TRADE, BRK, CF, OUTRO = SEC.values()

rg = TrackBuilder(GTR, 'Rhythm Guitar (distortion)')
lg = TrackBuilder(GTR, 'Lead Guitar (overdrive)')
ba = TrackBuilder(BASSN, 'Bass (picked)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 3); lh = Hand(lg, 2, 20, 7)
V = Voice(vo, Hand(vo, 0, 14, 4))

def pc3(r, f): return rg.shape(['x', 'x', 'x', f, f, r])
def pc2(r, f): return rg.shape(['x', 'x', f, f, r, 'x'])
SH = {'B': pc3(0, 0), 'C': pc3(2, 2), 'D': pc3(3, 3), 'E': pc3(5, 5), 'A': pc2(5, 5), 'F': pc2(2, 2),
      'b': rg.shape(['x'] * 5 + [0]), 'c': rg.shape(['x'] * 5 + [2]), 'd': rg.shape(['x'] * 5 + [3]), 'e': rg.shape(['x'] * 5 + [5]),
      'a': rg.shape(['x'] * 4 + [5, 'x']), 'f': rg.shape(['x'] * 4 + [2, 'x'])}
LABEL = {'B': 'B5', 'C': 'C#5', 'D': 'D5', 'E': 'E5', 'A': 'A5', 'F': 'F#5'}
CHORD = {k: LABEL[k.upper()] for k in SH}
ROOT = {'B5': 'B0', 'C#5': 'C#1', 'D5': 'D1', 'E5': 'E1', 'A5': 'A1', 'F#5': 'F#1'}
FIFTH = {'B5': 'F#1', 'C#5': 'G#1', 'D5': 'A1', 'E5': 'B0', 'A5': 'E1', 'F#5': 'C#1'}
APPROACH = {'B0': ['C#1', 'A1'], 'C#1': ['B0', 'D1'], 'D1': ['C#1', 'E1'], 'E1': ['D1', 'F#1'], 'F#1': ['E1', 'G#1'],
            'A1': ['G#1', 'B1']}

rf = Riff(rg, SH, LABEL, NB, dead='b')
def put1(bar, s, vel=(127, 95), ring=False):
    nm = f'_{bar}'; rf.R[nm] = s; rf.play(bar, nm, vel=vel, ring=ring)

# ---------------- the hook riff (two bars) and its pass-to-pass permutations ----------------
RA = ['5B.Bb. 5bb.B. 5B.... D---', 'B--- 5B.Bb. 5.Bb.B 5B..Bb']        # pass 1: 2+3 / 3+2, then displaced + 3+2-with-rests
RB = ['5B.Bb. 5b.Bb. 5B.... D---', 'B--- 5B.B.b 5bb.Bb 5B.Bb.']        # pass 2: chug slots moved, accents 2+2+1 / 2+3
VR = [['b--- b--- b--- b---', 'C--- C--- .... ....'],                   # verses: plain palm-muted quarters, space in bar 2
      ['b--- b--- b--- b---', 'D--- E--- .... ....'],
      ['b--- b--- b--- b---', 'C--- C--- .... ....'],
      ['b--- b--- b--- b---', 'A--- A--- f... ....']]

H, MANUAL = {}, {}
EXTRA = {}
BROOT = {11: 'B5', 1: 'C#5', 2: 'D5', 4: 'E5', 6: 'F#5', 8: 'G#5', 9: 'A5'}
def bass_manual(bar, toks, set_h=True):
    for p, ln, m, gr in spec(bar, toks):
        b = bar
        while b + 1 <= NB and BS(b + 1) <= p: b += 1
        MANUAL.setdefault(b, []).append((p - BS(b), ln, m))
        if set_h:
            H.setdefault(b, [])
            ch = BROOT[N(m) % 12]
            if not H[b] or H[b][-1][1] != ch: H[b].append(((p - BS(b)) / S, ch))
    for b in set(MANUAL):
        if b in H and H[b] and H[b][0][0] != 0: H[b].insert(0, (0, H[b][0][1]))

# the bass's own line for the riff: same accent places, its own notes (5ths, the Dorian 6th G#)
BLINE = 'B0:0.8 F#1:0.8 G#1:0.8 A1:0.8 G#1:0.8 F#1:0.8 D1:5.2 B0:6'

# ================= Intro 1-4 =================
put1(INTRO, 'B--- ---- ---- ----', ring=True); put1(INTRO + 1, 'B--- ---- D--- ----', ring=True)
put1(INTRO + 2, RA[0]); put1(INTRO + 3, RA[1])
THEME = 'F#4:4 G#4:4 A4:2 F#4:2 E4:4 D4:2 C#4:2 B3:8'
THEME8 = 'F#4:4 G#4:4 A4:2 F#4:2 E4:4 D4:2 C#4:2 B3:8'
play(lg, lh, INTRO, THEME, vel=79); play(lg, lh, INTRO + 2, 'F#4:4 G#4:4 A4:2 F#4:2 E4:4 D4:2 C#4:2 C#4:4 B3:4', vel=95)

# ================= Riff 5-12 =================
for k, (a, b) in enumerate([(RA, None), (RB, None), (RA, None), (RB, None)]):
    put1(RIFF + 2 * k, a[0]); put1(RIFF + 2 * k + 1, a[1])
play(lg, lh, RIFF + 4, THEME8, vel=95)
play(lg, lh, RIFF + 6, 'F#4:4 G#4:4 A4:2 F#4:2 E4:4 D4:2 E4:2 F#4:8', vel=95)

# ================= Verses =================
VM = ['B3:4 B3:4 D4:4 D4:4 B3:8 r:8', 'C#4:4 C#4:2 D4:2 E4:4 D4:4 D4:8 r:8',
      'D4:4 D4:4 F#4:4 E4:4 D4:4 C#4:4 B3:8', 'D4:4 D4:4 C#4:4 A3:4 B3:8 r:8']
def verse(b0, lines):
    for k in range(4):
        put1(b0 + 2 * k, VR[k][0], vel=(127, 95)); put1(b0 + 2 * k + 1, VR[k][1], vel=(127, 95))
        vsing(V, b0 + 2 * k, VM[k], lines[k])
verse(V1, ['Six-ty years of salt', 'Lu-ka rakes the salt pans', 'grand-dad taught him where to stand', 'when the big tide comes'])
verse(V2, ['Gulls are fly-ing in', 'the tide climbs up the walls', 'one more rake and one more row', 'sea will take it all'])
for k, s in enumerate(['F#4:2 G#4:2 A4:4', 'E4:2 F#4:2 G#4:4', 'F#4:2 A4:2 B4:4', 'A4:2 G#4:2 F#4:4']):
    play(lg, lh, V2 + 2 * k + 1, 'r:8 ' + s, vel=79)

# ================= Pre-choruses (3 against 4: dotted-eighth accents with muted strums between) =================
def pre(b0, l1, l2):
    put1(b0, 'Cxxc xxcx xcxx C...', vel=(127, 79)); put1(b0 + 1, 'Dxxd xxdx xdxx D...', vel=(127, 79))
    put1(b0 + 2, 'E..E ..E. .E.. E...', vel=(127, 111)); put1(b0 + 3, 'F... ..F. ..F. .FF.', vel=(127, 111))
    vsing(V, b0, 'E4:3 E4:3 D4:3 C#4:3 D4:4 E4:3 F#4:3 r:10', l1)
    vsing(V, b0 + 2, 'F#4:3 F#4:3 E4:3 D4:3 E4:4 F#4:3 G#4:3 r:10', l2)
pre(P1, 'rake it in be-fore the dark', 'white as bone and bright as salt')
pre(P2, 'hold the rake and hold the line', 'ev-ery grain is worth the fight')

# ================= Choruses (open: one ringing chord per bar + two chugs; the riff sneaks back in bar 8) =================
CPLAN = ['B--- ---- ---- b.b.', 'A--- ---- ---- a.a.', 'E--- ---- ---- e.e.', 'F--- ---- ---- f.f.',
         'A--- ---- ---- a.a.', 'D--- ---- ---- d.d.', 'F--- ---- ---- f.f.', '5B.Bb. 5bb.B. 5B.... B...']
CM = ['B3:2 D4:2 F#4:4 F#4:2 E4:2 D4:4 F#4:8 E4:4 r:4', 'B3:2 D4:2 E4:4 F#4:2 F#4:2 E4:4 D4:8 B3:4 r:4',
      'E4:2 F#4:2 A4:4 A4:2 A4:2 F#4:4 E4:8 F#4:4 r:4', 'F#4:2 E4:2 D4:2 C#4:2 D4:4 C#4:4 B3:12 r:4']
def chorus(b0, lines, lead=False):
    for k, s in enumerate(CPLAN): put1(b0 + k, s, ring=(k < 7))
    for k in range(4): vsing(V, b0 + 2 * k, CM[k], lines[k])
    if lead:
        for k, s in enumerate(['F#4:16', 'B4:16', 'G#4:16', 'A4:16', 'B4:16', 'C#5:16', 'A4:16', 'F#4:16']):
            play(lg, lh, b0 + k, s, vel=79)
CL = ['Oh, rake the salt be-fore the tide', 'the white gold ly-ing far and wide']
chorus(C1, CL + ['for ev-ery grain a sum-mer day', 'don\'t let the o-cean take it'])
chorus(C2, CL + ['for ev-ery grain a sum-mer day', 'don\'t let the o-cean take it'], lead=True)

# ================= Trade 53-60 (Tool-like, 4/4): bass leads =================
bass_manual(TRADE, BLINE)                                   # 53-54 bass alone
MANUAL[TRADE + 1] = []
for p, ln, m, gr in spec(TRADE + 1, 'B0:4 F#1:2 B0:2 F#1:4 B0:4'):
    MANUAL[TRADE + 1].append((p - BS(TRADE + 1), ln, m))
H[TRADE + 1] = [(0, 'B5')]
put1(TRADE + 2, RA[0]); put1(TRADE + 3, RA[1]); MANUAL[TRADE + 2] = []; MANUAL[TRADE + 3] = []   # 55-56 guitar answers alone
bass_manual(TRADE + 4, 'B0:0.8 D1:0.8 E1:2.4 r:8', set_h=False)                                      # 57-58 split bars: bass beats 1-2
bass_manual(TRADE + 5, 'C#1:0.8 E1:0.8 F#1:2.4 r:8', set_h=False)
H[TRADE + 4] = [(0, 'B5')]; H[TRADE + 5] = [(0, 'C#5')]
put1(TRADE + 4, '.... .... 5D..Dd 5D.D..'); put1(TRADE + 5, '.... .... 5C..Cc 5C.C..')
put1(TRADE + 6, RB[0]); put1(TRADE + 7, RB[1])                                                  # 59-60 together
play(lg, lh, TRADE + 6, 'r:16 F#4:4 G#4:4 A4:2 F#4:6', vel=79)

# ================= Breakdown 61-68 (half-time: half-note triplets + quintuplets) =================
BK = ['HB..', 'HCC.', 'HDD.', 'HFF.',
      'B--- ---- 5b..b. 5b.b..', 'C--- ---- 5c.c.. ....', 'D--- 5d..d. 5d.d.. 5e....', 'F--- F.F. 5f.f.f 5fffff']
for k, s in enumerate(BK): put1(BRK + k, s, vel=(127, 95 if k < 6 else 111), ring=(k < 4))
for k, (s, t) in enumerate([('B3:4 D4:4 F#4:8', 'hold the line'), ('C#4:4 E4:4 C#4:8', 'rake it in'),
                            ('D4:4 F#4:4 A4:8', 'tide is high'), ('F#4:4 E4:4 C#4:8', 'we won\'t yield')]):
    vsing(V, BRK + 4 + k, s, t)
play(lg, lh, BRK, 'B4:h3 D5:h3 C#5:h3', vel=63, ring=True)

# ================= Final chorus 69-76 =================
chorus(CF, CL + ['for ev-ery grain a sum-mer day', 'now the o-cean takes its share'], lead=True)

# ================= Outro 77-80 =================
put1(OUTRO, RA[0]); put1(OUTRO + 1, RA[1])
put1(OUTRO + 2, RB[0]); put1(OUTRO + 3, 'B--- ---- ---- ----', ring=True)
play(lg, lh, OUTRO, THEME8, vel=95)
play(lg, lh, OUTRO + 2, 'F#4:4 G#4:4 A4:8 r:16', vel=79)
play(lg, lh, OUTRO + 3, 'F#5:16', vel=79, ring=True)

# ---------------- guitar placed, harmony, bass, drums ----------------
rf.run()
derive_harmony(H, rf, CHORD, ROOT, FIFTH, 'B5', NB)
pushes = auto_bass(ba, bh, rf, H, CHORD, ROOT, FIFTH, APPROACH, SCALE, NB, MANUAL, EXTRA, (vo, lg), (rg,), skip_push=lambda bar: bar == 1)

DR = Drums(Q); dh = make_dh(DR); kit = make_kit(dh, rf)
def bass_kit(bar, crash=False, cym=RIDE):
    b0 = BS(bar)
    for it in MANUAL.get(bar, []): dh(b0 + it[0], K_, 95)
    for beat in range(4): dh(b0 + beat * Q, cym, 95 if beat % 2 == 0 else 79)
    if crash: dh(b0, CRASH, 111)
dh(BS(INTRO), [K_, CRASH], 111)
for beat in range(4): dh(BS(INTRO) + beat * Q, RIDE, 79)
kit(INTRO + 1, cym=RIDE, eighths=False); kit(INTRO + 2, crash=True); kit(INTRO + 3, fill=[SN, SN, T1, T2, T3])
for k in range(8): kit(RIFF + k, crash=(k % 4 == 0), cym=HAT if k < 4 else RIDE, fill=[SN, T1, T1, T2, T3] if k == 7 else None)
for base in (V1, V2):
    for k in range(8): kit(base + k, crash=(k == 0), cym=RIDE if base == V2 else HAT, eighths=(k % 2 == 1), fill=[T1, T2, T3, T3] if k == 7 else None)
for base in (P1, P2):
    for k in range(4): kit(base + k, cym=HAT if k < 2 else RIDE, eighths=True)
    b0 = BS(base + 3)
    for i in range(8): dh(b0 + 2 * Q + i * S, SN if i < 4 else T1 if i < 6 else T3, 79 + 6 * i)
for base in (C1, C2, CF):
    for k in range(8): kit(base + k, cym=RIDE if k % 2 == 0 else CRASH if k == 7 else OHAT, crash=(k in (0, 4)), eighths=True,
                           fill=[T1, T1, T2, T2, T3] if k == 7 and base != CF else None)
bass_kit(TRADE, crash=True); bass_kit(TRADE + 1); dh(BS(TRADE + 1) + Q, SS, 79); dh(BS(TRADE + 1) + 3 * Q, SN, 95)
for k in range(2, 4): kit(TRADE + k, cym=HAT)
for k in range(4, 6):
    bass_kit(TRADE + k, cym=HAT); dh(BS(TRADE + k) + Q, SS, 95); dh(BS(TRADE + k) + 3 * Q, SN, 111)
    for p, ln, c, gr in rf.EVB.get(TRADE + k, []):
        if c.isupper(): dh(p, K_, 111)
kit(TRADE + 6, crash=True, cym=CHINA); kit(TRADE + 7, cym=CHINA, fill=[SN, SN, T1, T2, T3])
for k in range(8): kit(BRK + k, 'half', cym=CHINA if k >= 4 else RIDE, crash=(k in (0, 4)), eighths=False, fill=[SN, SN, T1, T2, T3] if k == 7 else None)
kit(OUTRO, crash=True, cym=CHINA); kit(OUTRO + 1, cym=CHINA); kit(OUTRO + 2, cym=RIDE, fill=[SN, T1, T2, T3])
dh(BS(OUTRO + 3), [K_, CRASH, CHINA], 127)

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'The Salt Steps', TEMPO,
      [(rg, 30, 0, False, 0), (lg, 29, 1, False, 0), (ba, 34, 2, False, 0), (vo, 53, 3, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(4, V.text()),
      extra_cfg=dict(bass_track=3, rhythm_tracks=[1], drum_track=5, vocal=True))
print(SEC, 'syllables', V.count, 'bass pushes', pushes)
