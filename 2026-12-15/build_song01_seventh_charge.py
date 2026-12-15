"""Song 01 (2026-12-15): 'The Seventh Charge' - progressive groove metal, 4/4 throughout, 114 BPM, 84 bars = 2:56.8.
D Phrygian (D Eb F G A Bb C; Eb is the Phrygian b2, D5 - Eb5 the home move). Guitars in D STANDARD (D G C F A D): every open string is in the key.
Story: before dawn, avalanche-control patroller Mira has fired six charges above the village of Vrata; the seventh hangs, lodged in the cornice.
She climbs down alone on a rope, re-arms it and runs; the slope lets go into the empty gully, and the village wakes up not knowing.
Main idea (Polymeter sheet): a 7-SIXTEENTH cell (hit, rest, rest, chug, rest, chug, rest) looped four times against the 4/4 bar, then a 4-slot tag,
so the riff realigns with the barline every two bars (7+7+7+7+4 = 32); kick follows the 7-grouping, snare stays on 2 and 4 = the slope creeping against the village clock.
The inner chugs of the cell are permuted pass to pass (3+2+2 / 2+2+3 / 2+3+2, Sixteenth-note permutations sheet) while the accents keep their places (the hook).
Pre-chorus = the sheet's 3:4 exercise in a small dose (dotted-eighth accents with muted strums). Breakdown = half-time, palm-muted 16th-quintuplet 3+2 / 2+3 cells (Mario's preference).
Trade (Tool-like, 4/4): the bass states the cell alone, the guitar answers, then they split each bar."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import Riff, derive_harmony, auto_bass, make_dh, make_kit, K_, SN, SS, HAT, OHAT, RIDE, CRASH, CHINA, T1, T2, T3, Q, QU
from day15kit import spec, sing as vsing, play, drow, S

TEMPO = 114
SCALE = [2, 3, 5, 7, 9, 10, 0]                        # D Eb F G A Bb C
GTR = [62, 57, 53, 48, 43, 38]                        # D standard, high -> low
BASSN = [41, 36, 31, 26]                              # D standard bass (D1 G1 C2 F2)
STD = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '01_The_Seventh_Charge_prog-groove-metal_D-phrygian_D-standard.gp5')
reset(); SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro: the bass alone (the creep cell)', 4)        # 1
sec('Riff: the slope (7 against 4)', 8)                 # 5
sec('Verse 1: four o\'clock', 8)                        # 13
sec('Pre-chorus 1 (3 against 4)', 4)                    # 21
sec('Chorus 1', 8)                                      # 25
sec('Verse 2: the village', 8)                          # 33
sec('Pre-chorus 2', 4)                                  # 41
sec('Chorus 2', 8)                                      # 45
sec('Trade: bass leads, guitar answers', 8)             # 53
sec('Breakdown: the descent (half-time, quintuplets)', 8)  # 61
sec('Final chorus', 8)                                  # 69
sec('Outro: the slope lets go', 8)                      # 77
NB = len(gpcore.BARS); assert NB == 84
INTRO, RIFF, V1, P1, C1, V2, P2, C2, TRADE, BRK, CF, OUTRO = SEC.values()

rg = TrackBuilder(GTR, 'Rhythm Guitar (distortion)')
lg = TrackBuilder(GTR, 'Lead Guitar (clean-crunch)')
ba = TrackBuilder(BASSN, 'Bass (picked)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 3); lh = Hand(lg, 3, 20, 10)
V = Voice(vo, Hand(vo, 0, 14, 4))

SH = {'D': rg.shape(['x', 'x', 'x', 2, 2, 0]), 'E': rg.shape(['x', 'x', 'x', 3, 3, 1]), 'F': rg.shape(['x', 'x', 'x', 5, 5, 3]),
      'G': rg.shape(['x', 'x', 2, 2, 0, 'x']), 'B': rg.shape(['x', 'x', 5, 5, 3, 'x']), 'C': rg.shape(['x', 'x', 7, 7, 5, 'x']),
      'd': rg.shape(['x'] * 5 + [0]), 'e': rg.shape(['x'] * 5 + [1]), 'f': rg.shape(['x'] * 5 + [3]),
      'g': rg.shape(['x'] * 4 + [0, 'x']), 'b': rg.shape(['x'] * 4 + [3, 'x']), 'c': rg.shape(['x'] * 4 + [5, 'x'])}
LABEL = {'D': 'D5', 'E': 'Eb5', 'F': 'F5', 'G': 'G5', 'B': 'Bb5', 'C': 'C5'}
CHORD = {k: LABEL[k.upper()] for k in SH}
ROOT = {'D5': 'D1', 'Eb5': 'Eb1', 'F5': 'F1', 'G5': 'G1', 'Bb5': 'Bb1', 'C5': 'C2'}
FIFTH = {'D5': 'A1', 'Eb5': 'Bb1', 'F5': 'C2', 'G5': 'D2', 'Bb5': 'F1', 'C5': 'G1'}
APPROACH = {'D1': ['Eb1'], 'Eb1': ['D1', 'F1'], 'F1': ['Eb1', 'G1'], 'G1': ['F1', 'A1'], 'Bb1': ['A1', 'C2'], 'C2': ['Bb1', 'D2']}

def two(s):
    """32-char two-bar figure (or 16-char one-bar) -> list of bar strings in 4-char groups"""
    assert len(s) % 16 == 0, (len(s), s)
    return [' '.join(s[i + k:i + k + 4] for k in range(0, 16, 4)) for i in range(0, len(s), 16)]
CELL = {'a': 'D..d.d.', 'b': 'D.d.d..', 'c': 'D.d..d.', 'ae': 'E..d.d.', 'be': 'E.d..d.'}
A1 = two(CELL['a'] + CELL['a'] + CELL['ae'] + CELL['a'] + 'F-G-')
A2 = two(CELL['b'] + CELL['a'] + CELL['be'] + CELL['b'] + 'B-C-')
A3 = two(CELL['a'] + 'D..dd..' + CELL['ae'] + CELL['c'] + 'F-G-')
A4 = two(CELL['a'] + CELL['a'] + CELL['ae'] + 'C-.B-.E----')
VR = [two(CELL['a'] + CELL['a'] + '..' + 'E-------........'), two(CELL['a'] + CELL['a'] + '..' + 'F---G---........'),
      two(CELL['b'] + CELL['a'] + '..' + 'E-------........'), two(CELL['a'] + CELL['c'] + '..' + 'C---B---........')]
rf = Riff(rg, SH, LABEL, NB, dead='d')
rf.R = {}
def put2(bar, figure, vel=(127, 95), ring=False):
    for k, s in enumerate(figure):
        nm = f'_{bar + k}'; rf.R[nm] = s; rf.play(bar + k, nm, vel=vel, ring=ring)
def put1(bar, s, vel=(127, 95), ring=False):
    nm = f'_{bar}'; rf.R[nm] = s; rf.play(bar, nm, vel=vel, ring=ring)

H, MANUAL, EXTRA = {}, {}, {}
BROOT = {2: 'D5', 3: 'Eb5', 5: 'F5', 7: 'G5', 10: 'Bb5', 0: 'C5', 9: 'D5'}
def bass_manual(bar, toks, set_h=True):
    """toks over one or more bars -> MANUAL (bar-relative) and, for bass-led bars, the harmony taken from the bass notes"""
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

# the creep cell on the bass (two bars): same accent places as the guitar cell, its own notes
BCREEP = 'D1:3 F1:2 D1:2 D1:3 G1:2 F1:2 Eb1:3 F1:2 Eb1:2 D1:3 C2:2 Bb1:2 A1:2 C2:2'
BCREEP2 = 'D1:3 F1:2 G1:2 A1:3 G1:2 F1:2 Eb1:3 D1:2 Eb1:2 F1:3 G1:2 A1:2 Bb1:2 C2:2'

# ================= Intro 1-4 =================
bass_manual(INTRO, BCREEP)
put2(INTRO + 2, A1)
play(lg, lh, INTRO + 2, 'A4:3 Bb4:3 A4:2 F4:4 G4:4 F4:3 Eb4:3 D4:2 D4:8', vel=79)
THEME = 'A4:3 Bb4:3 A4:2 F4:4 G4:4 F4:3 Eb4:3 D4:2 D4:8'
# ================= Riff 5-12 =================
put2(RIFF, A1); put2(RIFF + 2, A2); put2(RIFF + 4, A3); put2(RIFF + 6, A4)
play(lg, lh, RIFF + 4, THEME.replace('4:', '5:').replace('D5:8', 'D5:8'), vel=95)
play(lg, lh, RIFF + 6, 'A5:3 Bb5:3 A5:2 F5:4 G5:4 F5:3 G5:3 A5:2 r:8', vel=95)

# ================= Verses =================
def verse(b0, lines):
    for k in range(4): put2(b0 + 2 * k, VR[k], vel=(127, 79))
    VM = ['r:4 D3:2 F3:2 A3:2 A3:2 G3:2 F3:2 G3:4 Eb3:4 r:8', 'r:4 D3:2 D3:2 F3:2 A3:2 A3:2 G3:2 A3:8 r:8',
          'r:4 A3:2 A3:2 C4:2 A3:2 G3:2 F3:2 G3:8 r:8', 'r:4 F3:2 F3:2 A3:2 G3:2 F3:2 D3:2 G3:8 r:8']
    for k in range(4): vsing(V, b0 + 2 * k, VM[k], lines[k])
verse(V1, ['Four o\'-clock on the cor-nice line', 'head-lamp cut-ting through the white', 'six went off and shook the ridge', 'one is hang-ing in the night'])
verse(V2, ['down in the bowl the vil-lage sleeps', 'for-ty roofs and one church bell', 'if it slides on its own time', 'no one wakes to hear it fall'])
# lead answers in the vocal rests of verse 2 (bar 2 of each line, beats 3-4)
for k, s in enumerate(['G4:2 Bb4:2 Eb5:4', 'A4:2 C5:2 D5:4', 'G4:2 Bb4:2 Eb5:4', 'G4:2 Bb4:2 D5:4']):
    play(lg, lh, V2 + 2 * k + 1, 'r:8 ' + s, vel=79)

# ================= Pre-choruses (3 against 4: dotted-eighth accents, muted strums between) =================
def pre(b0, l1, l2):
    put1(b0, 'Bxxb xxbx xbxx B...', vel=(127, 79)); put1(b0 + 1, 'Cxxc xxcx xcxx C...', vel=(127, 95))
    put1(b0 + 2, 'D..D ..D. .D.. D...', vel=(127, 111)); put1(b0 + 3, 'E--- ---- E.E. E.EE', vel=(127, 111))
    vsing(V, b0, 'F3:3 F3:3 D3:3 F3:3 Bb3:4 C4:3 G3:3 r:10', l1)
    vsing(V, b0 + 2, 'A3:3 A3:3 F3:3 A3:3 D4:4 Eb4:3 Bb3:3 r:10', l2)
pre(P1, 'sev-en charg-es, six are done', 'one is lodged be-neath the snow')
pre(P2, 'one more rope, one an-chor pin', 'she goes down a-lone a-gain')

# ================= Choruses (one chord per bar, the hook rides the theme's long-short rhythm) =================
CPLAN = ['D--- ---- ---- d.d.', 'F--- ---- ---- f.f.', 'C--- ---- ---- c.c.', 'B--- ---- ---- b.b.',
         'G--- ---- ---- g.g.', 'F--- ---- ---- f.f.', 'E--- ---- ---- e.e.', 'D..d .d.D ..d. d...']
CM = ['r:2 A3:2 A3:4 D4:2 C4:2 A3:4 C4:8 A3:4 r:4', 'r:2 G3:2 G3:4 C4:2 Bb3:2 G3:4 Bb3:8 F3:4 r:4',
      'r:2 G3:2 Bb3:4 D4:2 C4:2 Bb3:4 A3:8 F3:4 r:4', 'r:2 G3:2 G3:2 Bb3:2 Bb3:2 G3:2 Eb3:4 D3:12 r:4']
def chorus(b0, lines, lead=False):
    for k, s in enumerate(CPLAN): put1(b0 + k, s, ring=True)
    for k in range(4): vsing(V, b0 + 2 * k, CM[k], lines[k])
    if lead:
        for k, s in enumerate(['A4:16', 'C5:16', 'G4:16', 'F4:16', 'D5:16', 'C5:16', 'Bb4:16', 'A4:16']):
            play(lg, lh, b0 + k, s, vel=79)
CL = ['Bring it down be-fore the dawn', 'one more charge and then it\'s gone', 'let the moun-tain have its say']
chorus(C1, CL + ['not the vil-lage, not to-day'])
chorus(C2, CL + ['not the vil-lage, not to-day'], lead=True)

# ================= Trade 53-60 (Tool-like, 4/4): bass leads =================
bass_manual(TRADE, BCREEP)                                   # 53-54 bass alone
put2(TRADE + 2, A2, vel=(127, 95)); MANUAL[TRADE + 2] = []; MANUAL[TRADE + 3] = []   # 55-56 guitar answers alone
bass_manual(TRADE + 4, 'D1:3 F1:3 G1:2 r:8 Eb1:3 G1:3 Bb1:2 r:8')                   # 57-58 split bars: bass first half
put1(TRADE + 4, '.... .... D..d .d..'); put1(TRADE + 5, '.... .... E..d .d..')         # guitar second half
H[TRADE + 4] = [(0, 'D5')]; H[TRADE + 5] = [(0, 'Eb5')]
put2(TRADE + 6, A4)                                         # 59-60 together
play(lg, lh, TRADE + 6, 'r:16 A4:3 Bb4:3 A4:2 F4:8', vel=79)

# ================= Breakdown 61-68 (half-time, quintuplet cells permuted) =================
BK = ['D--- ---- 5d..d. 5d.d..', 'E--- ---- 5e.e.. ....', 'D--- ---- 5d..d. 5d..dE', 'F--- ---- G--- 5g.g..',
      'D--- 5d..d. 5d.d.. ....', 'E--- 5e.e.. 5e..e. ....', 'D--- 5dd.d. 5d.dd. 5d..d.', 'E--- ---- 5e.e.e 5eeeee']
for k, s in enumerate(BK): put1(BRK + k, s, vel=(127, 95 if k < 6 else 111))
for k, (s, t) in enumerate([('D3:4 F3:4 D3:8', 'feel the ice'), ('Eb3:4 G3:4 Eb3:8', 'find the pin'),
                            ('D3:4 A3:4 F3:8', 'pull it now'), ('G3:4 Bb3:4 G3:8', 'now she runs')]):
    vsing(V, BRK + 4 + k, s, t)
play(lg, lh, BRK, 'D5:16 Eb5:16 D5:16 C5:8 Bb4:8', vel=63, ring=True)

# ================= Final chorus 69-76 =================
chorus(CF, CL + ['and the vil-lage wakes to day'], lead=True)

# ================= Outro 77-84 =================
put2(OUTRO, A2); put2(OUTRO + 2, A1); put2(OUTRO + 4, A3)
put2(OUTRO + 6, two(CELL['a'] + CELL['a'] + '..' + 'D---------------'))
rf.RING.add(OUTRO + 7)
play(lg, lh, OUTRO + 2, THEME, vel=95); play(lg, lh, OUTRO + 4, THEME.replace('4:', '5:'), vel=95)
play(lg, lh, OUTRO + 6, 'r:16 A4:4 Bb4:4 A4:8', vel=79)

# ---------------- place the guitar, derive the harmony, bass, drums ----------------
rf.run()
derive_harmony(H, rf, CHORD, ROOT, FIFTH, 'D5', NB)
pushes = auto_bass(ba, bh, rf, H, CHORD, ROOT, FIFTH, APPROACH, SCALE, NB, MANUAL, EXTRA, (vo, lg), (rg,))

DR = Drums(Q); dh = make_dh(DR); kit = make_kit(dh, rf)
def creep_kit(bar, crash=False, cym=HAT):           # kick follows the bass cell (manual bars)
    b0 = BS(bar)
    for it in MANUAL.get(bar, []):
        if it[0] % S == 0: dh(b0 + it[0], K_, 95)
    for beat in range(4): dh(b0 + beat * Q, cym, 95 if beat % 2 == 0 else 79)
    if crash: dh(b0, CRASH, 111)
creep_kit(INTRO); creep_kit(INTRO + 1); dh(BS(INTRO + 1) + Q, SS, 79); dh(BS(INTRO + 1) + 3 * Q, SN, 95)
kit(INTRO + 2, crash=True); kit(INTRO + 3, fill=[SN, SN, T1, T2, T3])
for k in range(8): kit(RIFF + k, crash=(k % 4 == 0), cym=HAT if k < 4 else CHINA, fill=[SN, T1, T1, T2, T3] if k == 7 else None)
for base in (V1, V2):
    for k in range(8): kit(base + k, crash=(k == 0), cym=RIDE if base == V2 else HAT, eighths=(k % 2 == 1))
for base in (P1, P2):
    for k in range(4):
        b0 = BS(base + k)
        for i in range(5): dh(b0 + 3 * i * S, K_, 95 + 8 * k)
        for beat in range(4): dh(b0 + beat * Q, HAT if k < 2 else RIDE, 79)
        dh(b0 + Q, SN, 95); dh(b0 + 3 * Q, SN, 95)
        if k == 3:
            for i in range(8): dh(b0 + 2 * Q + i * S, SN if i < 4 else T1 if i < 6 else T3, 79 + 6 * i)
for base in (C1, C2, CF):
    for k in range(8): kit(base + k, cym=RIDE if k % 2 == 0 else CHINA, crash=(k in (0, 4)), fill=[T1, T1, T2, T2, T3] if k == 7 else None, eighths=True)
for k in range(2): creep_kit(TRADE + k, crash=(k == 0), cym=RIDE)
dh(BS(TRADE + 1) + 3 * Q, SN, 95)
for k in range(2, 4): kit(TRADE + k, cym=HAT)
for k in range(4, 6):
    creep_kit(TRADE + k, cym=HAT); dh(BS(TRADE + k) + Q, SS, 95); dh(BS(TRADE + k) + 3 * Q, SN, 111)
    for p, ln, c, gr in rf.EVB.get(TRADE + k, []):
        if c.isupper(): dh(p, K_, 111)
kit(TRADE + 6, crash=True, cym=CHINA); kit(TRADE + 7, cym=CHINA, fill=[SN, SN, T1, T2, T3])
for k in range(8): kit(BRK + k, 'half', cym=CHINA if k >= 4 else RIDE, crash=(k in (0, 4)), eighths=False, fill=[SN, SN, T1, T2, T3] if k == 7 else None)
for k in range(6): kit(OUTRO + k, crash=(k % 2 == 0), cym=CHINA if k < 4 else RIDE)
kit(OUTRO + 6, cym=RIDE, fill=[SN, SN, T1, T2, T3]); dh(BS(OUTRO + 7), [K_, CRASH, CHINA], 127)

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'The Seventh Charge', TEMPO,
      [(rg, 30, 0, False, 0), (lg, 29, 1, False, 0), (ba, 34, 2, False, 0), (vo, 53, 3, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(4, V.text()),
      extra_cfg=dict(bass_track=3, rhythm_tracks=[1], drum_track=5, vocal=True))
print(SEC, 'syllables', V.count, 'bass pushes', pushes)
