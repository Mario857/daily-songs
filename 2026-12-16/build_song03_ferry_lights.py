"""Song 03 (2026-12-16): 'Ferrylights at Half Past Two' - Afrobeat / highlife-flavoured storytelling rap groove, 4/4, 98 BPM, 74 bars = 3:01.2.
D Mixolydian? no: G Mixolydian (G A B C D E F; F natural is the Mixolydian b7). Clean guitar in DOUBLE DROP D? -> standard tuning, palm-free
clipped 16th 'chicken scratch' figures built from the sixteenth-note permutation sheet's off-beat cells (.e&a, e+a, syncopated 16ths), interlocking
with a highlife-style lead guitar line; organ stabs. Drums: Afrobeat kit (steady 16th hats/shaker feel, cross-stick on 2 and 4, kick on the 1 and syncopations).
Story: Kojo drives the last night ferry across the harbour every night at half past two, carrying night bakers, nurses and fishermen.
One foggy August night a girl with a trumpet case boards and has lost her ticket and her way to the audition in the morning;
he tells her the story of the harbour light by light, the fog lifts as they dock, and she plays one note on the deck before she runs.
Rhythm ideas: sixteenth-note permutation off-beat cells permuted bar to bar; Polymeter sheet 3:4 in small doses (bell pattern every 3 sixteenths in the bridge);
Slow Triplets: 8th-note triplets in the sung hook turnaround and the trumpet-like lead; Understanding Meter: 4/4 = simple quadruple.
Mario: bass does not just double the guitar - it plays its own syncopated Afrobeat line and drops fills into guitar rests."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, CLAP, COWB, Q
from day15kit import spec, sing as vsing, play, drow, S, chord as cput
from voicing import chord_notes
from theory import chord_pcs

TEMPO = 98
SCALE = [7, 9, 11, 0, 2, 4, 5]                         # G A B C D E F
GTR = [64, 59, 55, 50, 45, 40]                         # standard
BASSN = [43, 38, 33, 28]
KEYS = [76, 69, 62, 55, 48, 41]
STD = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '03_Ferrylights_at_Half_Past_Two_afrobeat-rap_G-mixolydian_standard.gp5')
reset(); SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro: the engine turns over', 4)                 # 1
sec('Hook 1', 8)                                       # 5
sec('Verse 1: half past two (rap)', 12)                # 13
sec('Hook 2', 8)                                       # 25
sec('Verse 2: the girl with the trumpet case (rap)', 12)   # 33
sec('Bridge: fog, the bell (3 against 4)', 8)          # 45
sec('Hook 3', 8)                                       # 53
sec('Guitar break: the harbour lights', 6)             # 61
sec('Final hook', 8)                                   # 67
NB = len(gpcore.BARS); assert NB == 74
INTRO, HK1, V1, HK2, V2, BRG, HK3, BRK, HF = SEC.values()

gt = TrackBuilder(GTR, 'Guitar (clean, chicken scratch)')
lg = TrackBuilder(GTR, 'Lead Guitar (highlife line)')
og = TrackBuilder(KEYS, 'Organ')
ba = TrackBuilder(BASSN, 'Bass (fingered)')
vo = TrackBuilder(STD, 'Voice (rap + sung hook)')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 3); lh = Hand(lg, 0, 17, 7)
V = Voice(vo, Hand(vo, 0, 16, 5))

GVOI = {'G': ['G3', 'B3', 'D4', 'G4'], 'F': ['F3', 'A3', 'C4', 'F4'], 'C': ['G3', 'C4', 'E4', 'G4'], 'Am': ['A3', 'C4', 'E4', 'A4'],
        'Em': ['G3', 'B3', 'E4', 'G4'], 'Dm': ['A3', 'D4', 'F4', 'A4']}
OVOI = {'G': ['B3', 'D4', 'G4'], 'F': ['A3', 'C4', 'F4'], 'C': ['G3', 'C4', 'E4'], 'Am': ['C4', 'E4', 'A4'], 'Em': ['B3', 'E4', 'G4'], 'Dm': ['D4', 'F4', 'A4']}
ROOT = {'G': 'G1', 'F': 'F1', 'C': 'C2', 'Am': 'A1', 'Em': 'E1', 'Dm': 'D2'}
FIFTH = {'G': 'D2', 'F': 'C2', 'C': 'G1', 'Am': 'E1', 'Em': 'B1', 'Dm': 'A1'}
H, CH = {}, {}
def setc(b0, lst):
    for k, c in enumerate(lst): CH[b0 + k] = c; H[b0 + k] = [(0, c)]
LOOP = ['G', 'F', 'C', 'G']
HOOKC = ['G', 'F', 'C', 'G', 'Am', 'F', 'C', 'G']
setc(INTRO, LOOP); setc(HK1, HOOKC); setc(V1, (LOOP + ['Am', 'F', 'C', 'G']) + LOOP); setc(HK2, HOOKC)
setc(V2, (LOOP + ['Am', 'F', 'C', 'G']) + LOOP); setc(BRG, ['Em', 'Em', 'C', 'C', 'Am', 'Am', 'F', 'F'])
setc(HK3, HOOKC); setc(BRK, ['G', 'F', 'C', 'G', 'Am', 'F']); setc(HF, HOOKC)
def nxt(bar): return CH.get(bar + 1, CH[bar])

# ---------------- rhythm guitar: clipped off-beat 16ths (permutations), muted/staccato ----------------
GP = {
 'A': [(2, 1, 'x'), (3, 1, 'g'), (6, 1, 'x'), (7, 1, 'g'), (10, 1, 'x'), (11, 1, 'g'), (14, 1, 'x'), (15, 1, 'g')],       # e + a off-beats
 'B': [(1, 1, 'x'), (4, 1, 'g'), (6, 1, 'x'), (9, 1, 'x'), (12, 1, 'g'), (14, 1, 'x')],
 'C': [(2, 1, 'x'), (3, 1, 'x'), (6, 1, 'g'), (7, 1, 'x'), (10, 1, 'x'), (11, 1, 'g'), (13, 1, 'x'), (15, 1, 'x')],
 'D': [(1, 1, 'g'), (3, 1, 'x'), (5, 1, 'g'), (7, 1, 'x'), (9, 1, 'g'), (11, 1, 'x'), (13, 1, 'g'), (15, 1, 'x')],      # syncopated 16ths
 'E': [(2, 1, 'x'), (6, 1, 'x'), (10, 1, 'x'), (14, 1, 'x')],                                                          # off-beat 8ths (highlife chop)
}
GV = {'x': 95, 'g': 63}
def gcomp(bar, pat, vel=0):
    c = CH[bar]; notes = chord_notes(gt, GVOI[c][1:])
    for i, (p, ln, k) in enumerate(GP[pat]):
        cput(gt, bar, p, ln, notes, max(31, GV[k] + vel), stacc=True, text=c if i == 0 else None)

# ---------------- organ: off-beat stabs + held chord ----------------
def organ(bar, vel=63, mode='stab'):
    c = CH[bar]; notes = chord_notes(og, OVOI[c])
    if mode == 'stab':
        cput(og, bar, 0, 4, notes, vel, text=c)
        for p in (6, 10, 14): cput(og, bar, p, 1, notes, vel - 16, stacc=True)
    elif mode == 'hold':
        cput(og, bar, 0, 16, notes, vel, text=c)
    elif mode == 'poly':
        for i, p in enumerate((0, 3, 6, 9, 12)): cput(og, bar, p, 2, notes, vel if i == 0 else vel - 16, text=c if i == 0 else None, stacc=i > 0)

# ---------------- bass: Afrobeat syncopated line, its own rhythm ----------------
def approach(bar):
    tgt = N(ROOT[nxt(bar)]); here = set(chord_pcs(nxt(bar))) | set(chord_pcs(CH[bar]))
    for d in (-1, 1, -2, 2):
        m = tgt + d
        if m % 12 in SCALE and all((m - x) % 12 not in (1, 11) for x in here) and 28 <= m <= 45: return m
    return N(FIFTH[nxt(bar)])
BCELL = {'A': [(0, 3, 'R'), (3, 3, 'R'), (6, 2, '5'), (8, 3, 'R'), (11, 3, '5'), (14, 2, 'AP')],
         'B': [(0, 6, 'R'), (6, 2, '5'), (8, 4, 'R'), (12, 2, '5'), (14, 2, 'AP')],
         'C': [(0, 3, 'R'), (4, 2, '5'), (6, 4, 'R'), (10, 2, 'R'), (12, 2, '5'), (14, 2, 'AP')],
         'H': [(0, 16, 'R')]}
def bass(bar, cell, vel=95):
    c = CH[bar]
    for p, ln, w in BCELL[cell]:
        if w == 'AP':
            m = approach(bar) if bar + 1 <= NB and nxt(bar) != c else N(FIFTH[c])
        else: m = N(ROOT[c] if w == 'R' else FIFTH[c])
        ba.put(BS(bar) + p * S, ln * S, [bh(m)], vel if p == 0 else vel - 16, grid='straight')

# ---------------- drums: Afrobeat kit ----------------
DR = Drums(Q); dh = make_dh(DR)
def groove(bar, var=0, crash=False, fill=False, hats='16', cross=True, kickmode=0):
    b0 = BS(bar)
    kicks = [[0, 6, 10], [0, 3, 6, 10, 11], [0, 6, 8, 14], [0, 7, 10, 13]][kickmode % 4]
    for k in kicks: dh(b0 + k * S, K_, 111 if k == 0 else 95)
    if cross:
        dh(b0 + 4 * S, SS, 95); dh(b0 + 12 * S, SS, 95)
    if hats == '16':
        for i in range(16):
            if fill and i >= 12: continue
            dh(b0 + i * S, HAT, 79 if i % 4 == 0 else (47 if i % 2 else 63))
    elif hats == 'ride':
        for i in range(0, 16, 2):
            if fill and i >= 12: continue
            dh(b0 + i * S, RIDE, 79)
    if var % 2: dh(b0 + 15 * S, OHAT, 63)
    if var % 3 == 2: dh(b0 + 2 * S, COWB, 63); dh(b0 + 9 * S, COWB, 63)
    if fill:
        for i, g in enumerate([SN, SN, T1, T2]): dh(b0 + (12 + i) * S, g, 79 + 8 * i)
    if crash: dh(b0, CRASH, 111)

# ---------------- lead: highlife line (theme) ----------------
THEME = ['D5:2 E5:2 G5:2 E5:2 D5:2 B4:2 D5:4', 'C5:2 D5:2 E5:2 D5:2 C5:4 A4:4', 'B4:2 C5:2 D5:2 E5:2 D5:2 B4:2 A4:2 G4:2', 'A4:2 B4:2 A4:2 G4:2 G4:8']
def theme(bar, vel=95):
    for k in range(4): play(lg, lh, bar + k, THEME[k], vel)

# ---------------- voice ----------------
FL = {6: [0, 3, 6, 8, 10, 12], 7: [0, 3, 6, 8, 11, 12, 14], 8: [0, 2, 3, 6, 8, 10, 11, 14], 9: [0, 2, 3, 6, 8, 10, 11, 13, 14],
      10: [0, 2, 3, 5, 6, 8, 10, 11, 13, 14], 11: [0, 1, 3, 4, 6, 8, 9, 11, 12, 14, 15], 12: [0, 1, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15],
      13: [0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 14]}
TONES = {'G': ('D4', 'B3', 'G3'), 'F': ('C4', 'A3', 'F3'), 'C': ('E4', 'C4', 'G3'), 'Am': ('E4', 'C4', 'A3'), 'Em': ('G4', 'E4', 'B3'), 'Dm': ('F4', 'D4', 'A3')}
def rap(bar, text, mode='16'):
    syl = [x for x in text.replace('-', ' ').split(' ') if x]; n = len(syl)
    if mode == '16': on, unit = FL[n], S
    else: on, unit = list(range(n)), 140
    out = []
    for j, o in enumerate(on):
        p = BS(bar) + o * unit
        nx = BS(bar) + on[j + 1] * unit if j + 1 < n else p + 3 * unit
        ln = min(nx - p, 4 * unit if mode == '16' else 2 * unit)
        if j == n - 1: ln = min(ln, BS(bar) + 16 * S - p)
        strong = (o in (0, 3, 6, 8, 11, 14)) if mode == '16' else (o % 3 == 0)
        st, wk, end = TONES[CH[bar]]
        m = end if j == n - 1 else (st if strong else wk)
        out.append((p, ln, m) + (('trip',) if mode != '16' else ('straight',)))
    V.sing(out, text, vel=95)

HM = ['D4:2 D4:2 G4:2 B4:2 A4:2 G4:2 A4:4 G4:8 r:4', 'A4:2 A4:2 C5:2 A4:2 G4:2 A4:2 G4:4 A4:8 r:4',
      'G4:2 G4:2 E4:2 G4:2 A4:2 G4:2 E4:4 D4:8 r:4', 'B4:2 A4:2 G4:2 E4:2 D4:2 E4:2 D4:4 G4:8 r:4']
def hook(b0, lines, lead=False):
    for k in range(8):
        gcomp(b0 + k, ['A', 'C', 'B', 'D'][k % 4]); organ(b0 + k, vel=63)
        bass(b0 + k, 'A' if k % 2 == 0 else 'B')
        groove(b0 + k, k, hats='16', crash=(k == 0), fill=(k == 7), kickmode=k)
    for k in range(4): vsing(V, b0 + 2 * k, HM[k], lines[k])
    if lead: theme(b0 + 4, vel=79)

HL = ['Fer-ry lights at half past two, oh', 'har-bour sleep-ing, just me and you', 'fog is rol-ling in, hold on tight']
# ================= Intro 1-4 =================
for k in range(4):
    organ(INTRO + k, vel=63, mode='hold' if k < 2 else 'stab')
    if k >= 2: gcomp(INTRO + k, 'E', vel=-16); bass(INTRO + k, 'B', vel=79)
    groove(INTRO + k, k, hats='16' if k >= 2 else 'ride', cross=(k >= 1), fill=(k == 3))
theme(INTRO, 79)

# ================= Hook 1 =================
hook(HK1, HL + ['oh I will steer you through the night'])

# ================= Verse 1 =================
V1L = ['Half past two and the har-bour is a mir-ror', 'Ko-jo turns the key and the fer-ry starts to purr',
       'night-shift bak-ers with the flour still on their hands', 'a nurse in blue with her shoes in a bag',
       'fish-er-men who smell of salt and rain', 'eve-ry-bod-y knows the cap-tain by his name',
       'he knows the wa-ter like the lines on his palm', 'he knows which light is the light of home',
       'twen-ty years of cross-ing in the dark', 'twen-ty years of learn-ing ev-ery mark',
       'and to-night the fog is com-ing in', 'slow and white and cold']
for k in range(12):
    b = V1 + k
    gcomp(b, ['B', 'A', 'D', 'C'][k % 4], vel=-16 if k < 4 else 0)
    if k >= 2: organ(b, vel=47, mode='stab')
    bass(b, 'C' if k % 2 else 'A', vel=95 if k >= 2 else 79)
    groove(b, k, hats='16', kickmode=k, fill=(k == 11))
    rap(b, V1L[k], mode='e3' if k == 11 else '16')
hook(HK2, HL + ['oh I will steer you through the night'])

# ================= Verse 2 =================
V2L = ['Then a girl steps on with a trum-pet case', 'tick-et gone and the wor-ry on her face',
       'au-di-tion in the morn-ing on the oth-er side', 'she has nev-er crossed the har-bour in her life',
       'Ko-jo says sit down, the fog will clear', 'let me tell you what the har-bour lights mean here',
       'green for go-ing, red for com-ing home', 'and the white one on the hill is nev-er a-lone',
       'she takes the trum-pet out and plays a line', 'soft and slow a-cross the fog and time',
       'and the fish-er-men stop talk-ing just to hear', 'hear one clear note']
for k in range(12):
    b = V2 + k
    gcomp(b, ['C', 'D', 'A', 'B'][k % 4])
    organ(b, vel=63, mode='stab')
    bass(b, 'B' if k % 2 else 'C')
    groove(b, k + 1, hats='16', kickmode=k + 1, fill=(k == 11))
    rap(b, V2L[k], mode='e3' if k == 11 else '16')
    if k in (8, 9): play(lg, lh, b, 'r:8 ' + ['E5:e3 D5:e3 B4:e3 G4:e3', 'A4:e3 B4:e3 D5:e3 E5:e3'][k - 8], vel=79)

# ================= Bridge 45-52: fog, bell 3 against 4 =================
for k in range(8):
    b = BRG + k
    organ(b, vel=63, mode='poly')
    gcomp(b, 'E', vel=-16) if k % 2 else None
    bass(b, 'H' if k % 2 == 0 else 'B', vel=79)
    groove(b, k, hats='ride', cross=True, kickmode=2, crash=(k == 0), fill=(k == 7))
BM = [('E4:2 G4:2 B4:2 E5:4 D5:2 B4:4 r:4', 'fog rolls on the wa-ter'), ('D5:2 B4:2 G4:2 E4:4 G4:2 A4:4 r:4', 'and no one sees the shore'),
      ('E4:2 G4:2 A4:2 C5:4 B4:2 G4:4 r:4', 'oh lis-ten for the bell'), ('C5:2 B4:2 A4:2 G4:4 F4:2 A4:4 r:4', 'the white light shows once more')]
for k, (s, t) in enumerate(BM): vsing(V, BRG + 2 * k, s, t)
play(lg, lh, BRG + 1, 'r:8 B4:3 D5:3 E5:2 G5:8', vel=79); play(lg, lh, BRG + 5, 'r:8 A4:3 C5:3 E5:2 A4:8', vel=79)

# ================= Hook 3 =================
hook(HK3, HL + ['oh I will steer you through the night'], lead=True)

# ================= Guitar break 61-66 =================
for k in range(6):
    b = BRK + k
    gcomp(b, ['A', 'B', 'C', 'D'][k % 4]); organ(b, vel=47)
    bass(b, 'A' if k % 2 == 0 else 'C')
    groove(b, k, hats='16', kickmode=k + 2, crash=(k == 0), fill=(k == 5))
theme(BRK, 95)
play(lg, lh, BRK + 4, 'E5:2 D5:2 C5:2 A4:2 C5:2 D5:2 E5:4', vel=95); play(lg, lh, BRK + 5, 'D5:2 C5:2 A4:2 G4:2 A4:8', vel=95)

# ================= Final hook 67-74 =================
hook(HF, HL + ['morn-ing finds us safe at the shore'], lead=True)
missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Ferrylights at Half Past Two', TEMPO,
      [(gt, 27, 0, False, 0), (lg, 27, 1, False, 0), (og, 16, 2, False, 0), (ba, 33, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
