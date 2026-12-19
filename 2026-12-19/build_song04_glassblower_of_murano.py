"""Song 04 (2026-12-19): 'The Glassblower of Murano' - cinematic chamber-prog storytelling piece alternating simple triple 3/4
and additive 5/4 (3+2 in choruses/bridge, regrouped 2+3 in trade/climax), constant quarter = 114 BPM.
42 x 3/4 (126 q) + 43 x 5/4 (215 q) = 341 quarters = 2:59.5.
Key: C Aeolian (C D Eb F G Ab Bb). Chords Cm, Abmaj7, Fm7, Bb, Eb, Gm7.
Tuning: Acoustic Guitar in Open C minor (C2 G2 C3 G3 C4 Eb4); every open string is in C Aeolian. Low C2 string left muted so the
fretless bass always sits at least a 4th under the guitar.
Docs: Understanding Meter (3/4 -> additive 5/4 3+2 -> 2+3), Polymeter (3-eighth piano glass chime over 10-eighth 5/4 bars),
Slow Triplets (quarter-triplet string & vocal swells in Climax), Lizzio Real Rhythm Guitar (fingerpicking vs 111/79/47 strums).
Story: Lorenzo lights his Murano furnace one last time, blows a cobalt chandelier and teaches apprentice Chiara to breathe with
the fire; the glass cools from blinding orange to midnight blue."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, chord as cput, drow, S

gpcore.METERS['5/4a'] = (20, 5, 4, [12, 8])   # additive 3+2
gpcore.METERS['5/4b'] = (20, 5, 4, [8, 12])   # regrouped 2+3

TEMPO = 114
SCALE = [0, 2, 3, 5, 7, 8, 10]
OPENCM = [63, 60, 55, 48, 43, 36]      # Eb4 C4 G3 C3 G2 C2 (high -> low)
STD    = [64, 59, 55, 50, 45, 40]
BASSN  = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '04_The_Glassblower_of_Murano_cinematic-prog_C-aeolian_3-4_5-4_open-Cm.gp5')

reset(); SEC = {}
def sec(name, n, meter):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter=meter)

sec('Intro: fog on the lagoon (3/4)', 4, '3/4')                 # 1-4
sec('Verse 1: one last fire (3/4)', 12, '3/4')                  # 5-16
sec('Chorus 1: breathe with the fire (5/4 3+2)', 8, '5/4a')     # 17-24
sec('Verse 2: gather on the pipe (3/4)', 12, '3/4')             # 25-36
sec('Chorus 2: breathe with the fire (5/4 3+2)', 8, '5/4a')     # 37-44
sec('Bridge: glass chimes (5/4 3+2, 3-eighth polymeter)', 9, '5/4a')  # 45-53
sec('Trade: bass and guitar (5/4 2+3)', 8, '5/4b')              # 54-61
sec('Interlude: the blowpipe changes hands (3/4)', 6, '3/4')    # 62-67
sec('Climax: orange to midnight blue (5/4 2+3, q-triplets)', 10, '5/4b')  # 68-77
sec('Outro: cobalt chandelier (3/4)', 8, '3/4')                 # 78-85
NB = len(gpcore.BARS); assert NB == 85
INTRO, V1, C1, V2, C2, BRG, TRADE, INTL, CLMX, OUTRO = SEC.values()

ac = TrackBuilder(OPENCM, 'Acoustic Guitar (Open Cm)')
pn = TrackBuilder(STD, 'Piano')
st = TrackBuilder(STD, 'Strings Ensemble')
ba = TrackBuilder(BASSN, 'Fretless Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 3); ph = Hand(pn, 0, 15, 5)
V  = Voice(vo, Hand(vo, 0, 14, 5))

AC_SH = {   # strings 1..6 (Eb4 C4 G3 C3 G2 C2); low C2 muted
    'Cm':     ac.shape([0, 0, 0, 0, 0, 'x']),       # G2 C3 G3 C4 Eb4
    'Abmaj7': ac.shape([0, 0, 0, 0, 1, 'x']),       # Ab2 C3 G3 C4 Eb4 (maj7 a 9th above root)
    'Fm7':    ac.shape([0, 0, 1, 5, 'x', 'x']),     # F3 Ab3 C4 Eb4
    'Bb':     ac.shape([2, 2, 3, 2, 3, 'x']),       # Bb2 D3 Bb3 D4 F4
    'Eb':     ac.shape([0, 'x', 0, 3, 3, 'x']),     # Bb2 Eb3 G3 Eb4
    'Gm7':    ac.shape([2, 2, 3, 2, 0, 'x']),       # G2 D3 Bb3 D4 F4
}
def arp_cells(ch):
    n = sorted(AC_SH[ch], key=lambda x: -x[0])      # low string first
    return [n[0], n[-3], n[-2], n[-1], n[-2], n[-3]]

ST_VOI = {'Cm': ['G3', 'C4', 'Eb4'], 'Abmaj7': ['C4', 'Eb4', 'C5'], 'Fm7': ['Ab3', 'C4', 'F4'],
          'Bb': ['Bb3', 'D4', 'F4'], 'Eb': ['Bb3', 'Eb4', 'G4'], 'Gm7': ['Bb3', 'D4', 'G4']}
CHIME = {'Cm': ['C5', 'G4', 'Eb5'], 'Abmaj7': ['Eb5', 'C5', 'Bb4'], 'Fm7': ['F5', 'C5', 'Ab4'],
         'Bb': ['F5', 'D5', 'Bb4'], 'Eb': ['G5', 'Eb5', 'Bb4'], 'Gm7': ['G5', 'D5', 'Bb4']}
# melody-safe pitch classes per chord (no half step against any chord tone actually sounding)
SAFE = {'Cm': [0, 3, 7, 10, 5], 'Abmaj7': [0, 3, 5, 10], 'Fm7': [5, 8, 0, 3, 10],
        'Bb': [10, 2, 5, 0, 7], 'Eb': [3, 7, 10, 0, 5], 'Gm7': [7, 10, 2, 5, 0]}

H = {}
def set_prog(start, chords):
    for i, ch in enumerate(chords): H[start + i] = [(0, ch)]
set_prog(INTRO, ['Cm', 'Abmaj7', 'Fm7', 'Gm7'])
v12 = ['Cm', 'Abmaj7', 'Fm7', 'Cm', 'Eb', 'Bb', 'Abmaj7', 'Gm7', 'Cm', 'Abmaj7', 'Fm7', 'Gm7']
c8 = ['Abmaj7', 'Eb', 'Bb', 'Cm', 'Abmaj7', 'Eb', 'Fm7', 'Gm7']
set_prog(V1, v12); set_prog(C1, c8); set_prog(V2, v12); set_prog(C2, c8)
set_prog(BRG, ['Fm7', 'Cm', 'Abmaj7', 'Bb', 'Fm7', 'Cm', 'Eb', 'Bb', 'Gm7'])
set_prog(TRADE, ['Cm', 'Cm', 'Abmaj7', 'Abmaj7', 'Fm7', 'Fm7', 'Gm7', 'Gm7'])
set_prog(INTL, ['Cm', 'Abmaj7', 'Fm7', 'Bb', 'Eb', 'Gm7'])
set_prog(CLMX, ['Abmaj7', 'Eb', 'Bb', 'Cm', 'Abmaj7', 'Eb', 'Fm7', 'Gm7', 'Abmaj7', 'Bb'])
set_prog(OUTRO, ['Cm', 'Abmaj7', 'Fm7', 'Gm7', 'Cm', 'Abmaj7', 'Gm7', 'Cm'])
LEN = lambda b: gpcore.BARS[b - 1]['len']
MET = lambda b: gpcore.BARS[b - 1]['meter']

# ---------------- Acoustic (Open Cm): fingerpicked 3/4, 111/79/47 strums in 5/4 ----------------
def arp_bar(b, n_eighths=None, vel0=95):
    ch = H[b][0][1]; cells = arp_cells(ch); n = n_eighths or LEN(b) // 2
    for i in range(n):
        s_, f, _ = cells[i % 6]
        v = vel0 if i == 0 else (79 if i % 3 == 0 else 63)
        cput(ac, b, i * 2, 2, [(s_, f, 'normal')], vel=v, text=(ch if i == 0 else None), ring=True)
STRUM_32 = [(0, 4, 111), (4, 2, 47), (6, 2, 79), (8, 4, 79), (12, 4, 111), (16, 2, 47), (18, 2, 79)]
STRUM_23 = [(0, 4, 111), (4, 2, 47), (6, 2, 79), (8, 4, 111), (12, 2, 47), (14, 2, 79), (16, 4, 79)]
def strum(b, pat, boost=0):
    ch = H[b][0][1]
    for sl, ln, v in pat:
        cput(ac, b, sl, ln, AC_SH[ch], vel=min(127, v + boost), text=(ch if sl == 0 else None), accent=(v >= 111), ring=True)
for b in range(1, NB + 1):
    ch = H[b][0][1]
    if b == NB: cput(ac, b, 0, 12, AC_SH['Cm'], vel=95, text='Cm', ring=True)
    elif TRADE <= b < INTL:
        if (b - TRADE) % 2 == 0: cput(ac, b, 0, 4, AC_SH[ch], vel=79, text=ch, ring=True)   # bass leads
        else: arp_bar(b, vel0=103)                                                          # guitar answers
    elif MET(b) == '5/4a': strum(b, STRUM_32 if BRG > b or (b - BRG) % 2 == 0 else STRUM_23[:1] + STRUM_32[1:])
    elif MET(b) == '5/4b': strum(b, STRUM_23, 8)
    else: arp_bar(b)

# ---------------- Piano: sparse 3/4 bells, 3-eighth glass-chime polymeter across 5/4 (3 vs 10 eighths) ----------------
for b in range(1, NB + 1):
    ch = H[b][0][1]; c = CHIME[ch]
    if MET(b) == '3/4':
        if V1 <= b < C1 or V2 <= b < C2 or b >= OUTRO or b < V1 or INTL <= b < CLMX:
            if b % 2 == 0: play(pn, ph, b, f'r:4 {c[0]}:4 {c[2]}:4', 71, ring=True)
            else: play(pn, ph, b, f'{c[1]}:12', 63, ring=True)
    elif C1 <= b < V2 or C2 <= b < BRG:
        play(pn, ph, b, f'{c[2]}:6 {c[0]}:6 {c[1]}:8', 87, ring=True)
k = 0
for b in list(range(BRG, TRADE)) + list(range(CLMX, OUTRO)):
    ch = H[b][0][1]; c = CHIME[ch]
    for e in range(10):
        pn.put(BS(b) + e * 2 * S, 2 * S, [ph(c[k % 3])], 103 if k % 3 == 0 else 71, ring=True)   # accent every 3 eighths drifts
        k += 1

# ---------------- Strings: pads in choruses/bridge, q-triplet swells in climax ----------------
sh = Hand(st, 0, 15, 5)
def distinct(tb, names):
    used = set(); out = []
    for m in sorted(names, key=N, reverse=True):
        mm = N(m)
        cands = [(k_ + 1, mm - t) for k_, t in enumerate(tb.tuning) if 0 <= mm - t <= 15 and (k_ + 1) not in used]
        s_, f = min(cands, key=lambda x: abs(x[1] - 5)); used.add(s_); out.append((s_, f, 'normal'))
    return out
for b in range(1, NB + 1):
    ch = H[b][0][1]; notes = distinct(st, ST_VOI[ch])
    if CLMX <= b < OUTRO:
        top = ST_VOI[ch][2]
        play(st, sh, b, f'{ST_VOI[ch][0]}:q3 {ST_VOI[ch][1]}:q3 {top}:q3 {ST_VOI[ch][1]}:q3 {top}:q3 {ST_VOI[ch][0]}:q3 {top}:4', 103)
    elif C1 <= b < V2 or C2 <= b < TRADE or b >= INTL + 2 and b < CLMX or b >= NB - 1:
        cput(st, b, 0, LEN(b), notes, vel=87 if b < BRG else 79, ring=True)
    elif V2 + 8 <= b < C2:
        cput(st, b, 0, LEN(b), notes, vel=63, ring=True)

# ---------------- Voice: generated contour snapped to chord-safe tones ----------------
CONT = [[0, 2, 4, 2, 0, -2, 0, 2], [4, 2, 0, 2, 4, 5, 4, 2], [0, 3, 5, 3, 1, 0, -2, 0], [5, 4, 2, 0, -1, 0, 2, 4]]
PN = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']
def nm(m): return f'{PN[m % 12]}{m // 12 - 1}'
li = 0
def line(b, durs, text, base=67):
    global li
    ch = H[b][0][1]; safe = SAFE[ch]; cont = CONT[li % 4]; li += 1
    toks, prev = [], None
    for i, d in enumerate(durs):
        if d.startswith('r'): toks.append(d); continue
        tgt = base + cont[i % 8]
        cands = [m for m in range(60, 76) if m % 12 in safe]
        m = min(cands, key=lambda x: (abs(x - tgt), x))
        toks.append(f'{nm(m)}:{d}')
    vsing(V, b, ' '.join(toks), text)
R5 = ['2', '2', '2', '2', '4']; R4 = ['2', '2', '4', '4']; R6 = ['2'] * 6; R3 = ['4', '4', '4']
verse1 = [(R5, 'Fog on the la-goon'), (R5, 'Mu-ra-no a-sleep'), (R4, 'Lo-ren-zo wakes'), (R4, 'be-fore the bells'),
          (R6, 'kind-ling up the fur-nace'), (R3, 'one last time'), (R4, 'bel-lows breathe slow'), (R3, 'or-ange light'),
          (R5, 'co-balt in the pot'), (R5, 'Chia-ra at the door'), (R3, 'hands still cold'), (R4, 'wait-ing to learn')]
verse2 = [(R5, 'Gath-er on the pipe'), (R5, 'turn it nev-er stop'), (R5, 'breathe it soft and long'), (R5, 'let the bub-ble grow'),
          (R5, 'do not fight the fire'), (R4, 'move with its heat'), (R5, 'glass re-mem-bers fear'), (R4, 'and cracks in two'),
          (R5, 'Old hands guide young hands'), (R5, 'sweat-ing in the glow'), (R3, 'arms that shake'), (R3, 'find their way')]
for i, (r_, t) in enumerate(verse1): line(V1 + i, r_, t, 65)
for i, (r_, t) in enumerate(verse2): line(V2 + i, r_, t, 67)
C6 = ['4', '2', '2', '4', '4', '4']; C5 = ['4', '2', '2', '4', '8']; C7 = ['4', '2', '2', '4', '2', '2', '4']; C3 = ['8', '4', '8']
chorus = [(C6, 'Breathe with the fire Chia-ra'), (C5, 'do not fight the flame'), (C7, 'let the or-ange turn to blue'),
          (C3, 'slow-ly cool'), (C6, 'co-balt in the dark-ness'), (C5, 'light a-bove the sea'),
          (C7, 'one breath more then it is yours'), (C3, 'hold it true')]
for st0 in (C1, C2):
    for i, (r_, t) in enumerate(chorus): line(st0 + i, r_, t, 70)
line(INTL, R4, 'fur-nace hums low', 67); line(INTL + 2, R4, 'pipe in her hand', 67)
Q7 = ['q3'] * 6 + ['4']; Q2 = ['8', '12']; Q3 = ['8', '4', '8']
climax = [(Q7, 'Breathe with the fire Chia-ra now'), (Q7, 'mid-night blue is fall-ing slow'), (Q7, 'or-ange fades to sap-phire light'),
          (Q2, 'cool-ing'), (Q7, 'fif-ty years of fire in me'), (Q7, 'now I give the pipe to you'),
          (Q7, 'Lo-ren-zo steps a-way now'), (Q2, 'Chia-ra'), (Q7, 'co-balt chan-de-lier a-glow'), (Q3, 'hang-ing high')]
for i, (r_, t) in enumerate(climax): line(CLMX + i, r_, t, 71)
line(OUTRO, R4, 'fog lifts a-way', 67); line(OUTRO + 2, R4, 'blue in the light', 65)
line(OUTRO + 4, R4, 'breathe with the fire', 65); line(OUTRO + 6, ['12'], 'breathe', 63)

# ---------------- Fretless Bass: lyrical, chord tones on every beat, leads odd Trade bars ----------------
BN = {'Cm': ['C2', 'G1', 'C2'], 'Abmaj7': ['C2', 'Eb2', 'C2'], 'Fm7': ['F1', 'C2', 'Ab1'],
      'Bb': ['Bb1', 'F1', 'D2'], 'Eb': ['Eb2', 'Bb1', 'G1'], 'Gm7': ['G1', 'D2', 'Bb1']}
for b in range(1, NB + 1):
    ch = H[b][0][1]; r0, f0, c0 = BN[ch]
    if b == NB: play(ba, bh, b, 'C2:12', 95)
    elif b < V1: play(ba, bh, b, f'{r0}:12', 79) if b > 1 else None
    elif TRADE <= b < INTL:
        if (b - TRADE) % 2 == 0: play(ba, bh, b, f'{r0}:4 {f0}:2 {c0}:2 {r0}:4 {c0}:2 {f0}:2 {r0}:4', 111)
        else: play(ba, bh, b, f'{r0}:8 {f0}:12', 87)
    elif MET(b) == '5/4a': play(ba, bh, b, f'{r0}:8 {f0}:4 {c0}:4 {r0}:4', 103)
    elif MET(b) == '5/4b': play(ba, bh, b, f'{r0}:4 {f0}:4 {r0}:4 {c0}:4 {f0}:4', 111)
    else:
        play(ba, bh, b, f'{r0}:8 {f0}:4' if b % 2 else f'{r0}:4 {c0}:4 {f0}:4', 95)

# ---------------- Drums ----------------
DR = Drums(Q); dh = make_dh(DR)
for b in range(1, NB + 1):
    b0 = BS(b); m = (b - 1) % 4; met = MET(b)
    if b == NB: dh(b0, [K_, CRASH], 95); continue
    if b < V1:
        if b >= 3: dh(b0, RIDE, 63); dh(b0 + 8 * S, SS, 63)
        continue
    if met == '3/4':
        for sl in range(0, 12, 2): dh(b0 + sl * S, RIDE if b >= OUTRO else HAT, 79 if sl == 0 else 55)
        dh(b0, K_, 95)
        if m % 2 == 1: dh(b0 + 6 * S, K_, 79)
        dh(b0 + 8 * S, SS if (V1 <= b < C1 or b >= OUTRO) else SN, 87)
        if m == 3: dh(b0 + 10 * S, T2, 79)
    elif TRADE <= b < INTL and (b - TRADE) % 2 == 0:
        dh(b0, [K_, RIDE], 87); dh(b0 + 8 * S, [K_, RIDE], 79); dh(b0 + 4 * S, SS, 71); dh(b0 + 16 * S, SS, 79)
    elif met == '5/4a':
        for sl in range(0, 20, 2): dh(b0 + sl * S, RIDE if b >= BRG else HAT, 95 if sl in (0, 12) else 63)
        dh(b0, [K_, CRASH] if (m == 0 and b in (C1, C2, BRG)) else K_, 111)
        dh(b0 + 8 * S, SN, 103); dh(b0 + 12 * S, K_, 103); dh(b0 + 16 * S, SN, 111)
        if m == 3: dh(b0 + 18 * S, T1, 95); dh(b0 + 19 * S, T2, 103)
        elif m == 1: dh(b0 + 6 * S, K_, 79)
    else:
        for sl in range(0, 20, 2): dh(b0 + sl * S, RIDE, 95 if sl in (0, 8) else 63)
        dh(b0, [K_, CRASH] if m % 2 == 0 and b >= CLMX else K_, 119)
        dh(b0 + 4 * S, SN, 111); dh(b0 + 8 * S, K_, 111); dh(b0 + 14 * S, SN, 111)
        if m == 3:
            for kk in range(3): dh(b0 + 16 * S + kk * 140, [T1, T2, T3][kk], 111)
DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'The Glassblower of Murano', TEMPO,
      [(ac, 25, 0, False, 0), (pn, 0, 1, False, 0), (st, 48, 2, False, 0),
       (ba, 35, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2, 3], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
