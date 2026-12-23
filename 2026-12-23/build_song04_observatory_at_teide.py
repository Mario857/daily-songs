"""Song 04 (2026-12-23): 'The Observatory at Teide' - luminous cinematic progressive / chamber-folk storytelling piece.
Metre at one constant eighth pulse (quarter = 110, eighth = 220): aksak 5/8 grouped 2+3 (Verses, Bridge) and regrouped 3+2 (Choruses, Trade),
compound duple 6/8 3+3 (Intro, Interlude, Outro), simple quadruple 4/4 (Climax, quarter-note triplets).
60 x 5/8 (300 eighths) + 28 x 6/8 (168) + 24 x 4/4 (192) = 112 bars = 660 eighths = 3:00.0.
Key: G Lydian (G A B C# D E F#; C# = Lydian #4 heard in the II chord A). Palette: G6add9 (instead of Gmaj7: no F#/G rub), A (I-II lift),
Em7, Bm7, D, F#m7 - C#dim avoided. Each chord has a semitone-free safe set (pairs to avoid: C#-D, F#-G).
Tuning: Steel Acoustic Guitar OPEN G (D4 B3 G3 D3 G2 D2 = [62, 59, 55, 50, 43, 38]); low G2/D2 strings left unplayed so the fretless bass
(top note A2) always sits a 4th or more below.
Tracks: Acoustic Guitar (Open G, 25), Piano (0), Strings Ensemble (48), Fretless Bass (35), Voice (53), Drums.
Docs:
- Understanding Meter: compound duple 6/8 (1 + a 2 + a) vs simple quadruple 4/4, and aksak 5/8 regrouped 2+3 / 3+2 at one eighth pulse.
- Polymeter: Piano 3-eighth ostinato against 5/8 (3v5, realigns every 3 bars = 15 eighths) in the Bridge and against 4/4 (3v8) in the
  Climax; 2-eighth hemiola (quarter notes) against 6/8 in Intro/Interlude/Outro.
- Slow Triplets: Voice lines and String stabs in quarter-note triplets in the 4/4 Climax.
- Real Rhythm Guitar (Lizzio, Lessons 3 & 16): fingerpicked Open-G arpeggios vs strums at three loudness levels (111/79/47), soft strums only on the low strings.
Story: on Mount Teide above the sea of clouds, astrophysicist Elena aligns the brass-and-glass dome before midnight as a green-tailed comet
arcs past the Pleiades; when the valley towns dim their streetlights for the blackout hour, the Milky Way spills across the caldera like silver water."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Drums, Voice, write, BS
from day15kit import drow
from day23kit import Harm, Win, flow, audit, S
from theory import parse_chord

gpcore.METERS['5/8a'] = (10, 5, 8, [4, 6])   # aksak 2+3
gpcore.METERS['5/8b'] = (10, 5, 8, [6, 4])   # regrouped 3+2
TEMPO = 110
SCALE = [7, 9, 11, 1, 2, 4, 6]
OPENG = [62, 59, 55, 50, 43, 38]; STD = [64, 59, 55, 50, 45, 40]; BASSN = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '04_The_Observatory_at_Teide_cinematic-prog_G-lydian_5-8_6-8_4-4_open-G.gp5')

reset(); SEC = {}
def sec(name, n, meter):
    SEC[name] = len(gpcore.BARS) + 1; section(name, n, meter=meter)
sec('Intro: above the sea of clouds (6/8 3+3)', 8, '6/8')                 # 1-8
sec('Verse 1: Elena turns the dome (5/8 2+3)', 16, '5/8a')                # 9-24
sec('Chorus 1: silver water (5/8 3+2)', 8, '5/8b')                        # 25-32
sec('Interlude: comet over the Pleiades (6/8, 2-eighth hemiola)', 8, '6/8')  # 33-40
sec('Verse 2: the blackout hour (5/8 2+3)', 16, '5/8a')                   # 41-56
sec('Chorus 2: silver water (5/8 3+2)', 8, '5/8b')                        # 57-64
sec('Bridge: seven sisters (5/8 2+3, 3v5 piano)', 6, '5/8a')              # 65-70
sec('Trade: fretless bass vs Open-G guitar (5/8 3+2)', 6, '5/8b')         # 71-76
sec('Climax: the Milky Way spills (4/4, quarter-note triplets, 3v8)', 24, '4/4')  # 77-100
sec('Outro: dome closes at dawn (6/8)', 12, '6/8')                        # 101-112
NB = len(gpcore.BARS); assert NB == 112
assert sum(b['len'] for b in gpcore.BARS) == 1320          # 660 eighths
INTRO, V1, C1, INTL, V2, C2, BRG, TRADE, CLMX, OUTRO = SEC.values()

harm = Harm({'G6add9': ['G', 'A', 'B', 'D', 'E'], 'A': ['A', 'B', 'C#', 'E', 'F#'], 'Em7': ['E', 'G', 'A', 'B', 'D'],
             'Bm7': ['B', 'D', 'E', 'F#', 'A'], 'D': ['D', 'E', 'F#', 'A', 'B'], 'F#m7': ['F#', 'A', 'B', 'C#', 'E']})
INTP = ['G6add9', 'A', 'G6add9', 'A', 'Em7', 'F#m7', 'G6add9', 'A']
VP = ['G6add9', 'A', 'Bm7', 'A', 'G6add9', 'A', 'D', 'Em7', 'G6add9', 'A', 'Bm7', 'F#m7', 'Em7', 'G6add9', 'A', 'A']
CP = ['Bm7', 'A', 'G6add9', 'A', 'Bm7', 'D', 'Em7', 'A']
harm.set(INTRO, INTP); harm.set(V1, VP); harm.set(C1, CP); harm.set(INTL, INTP); harm.set(V2, VP); harm.set(C2, CP)
harm.set(BRG, ['Em7', 'F#m7', 'G6add9', 'Em7', 'F#m7', 'A']); harm.set(TRADE, ['Bm7', 'A', 'G6add9', 'A', 'Bm7', 'A'])
CL = ['G6add9', 'A', 'Bm7', 'F#m7', 'G6add9', 'A', 'D', 'A']
harm.set(CLMX, CL + CL + ['Em7', 'F#m7', 'G6add9', 'A', 'Em7', 'F#m7', 'A', 'A'])
harm.set(OUTRO, ['G6add9', 'A'] * 5 + ['G6add9', 'G6add9'])
LABEL = {'G6add9': 'G6/9', 'A': 'A (II)', 'Em7': 'Em7', 'Bm7': 'Bm7', 'D': 'D', 'F#m7': 'F#m7'}

ac = TrackBuilder(OPENG, 'Acoustic Guitar (Open G)'); pn = TrackBuilder(STD, 'Piano'); st = TrackBuilder(STD, 'Strings Ensemble')
ba = TrackBuilder(BASSN, 'Fretless Bass'); vo = TrackBuilder(STD, 'Voice'); dr = TrackBuilder([0] * 6, 'Drums')
pw = Win(pn, 7, 11, opens=False); sw = Win(st, 2, 6, opens=False); bw = Win(ba, 0, 4); V = Voice(vo, Win(vo, 3, 7, opens=False))

# Open-G shapes on strings 1-4 only (frets 0-4), high string first
AC = {'G6add9': [2, 0, 0, 0], 'A': [2, 2, 2, 2], 'Em7': [0, 0, 0, 2], 'Bm7': [0, 0, 2, 4], 'D': [4, 3, 2, 0], 'F#m7': [2, 2, 2, 4]}
def ac_notes(ch): return [(i + 1, f, 'normal') for i, f in enumerate(AC[ch])]
SV = {'G6add9': ['D3', 'G3', 'B3'], 'A': ['E3', 'A3', 'C#4'], 'Em7': ['G3', 'B3', 'E4'], 'Bm7': ['F#3', 'B3', 'D4'],
      'D': ['F#3', 'A3', 'D4'], 'F#m7': ['F#3', 'A3', 'C#4']}
BROOT = {7: 31, 9: 33, 4: 28, 11: 35, 2: 38, 6: 30}
def L(b): return gpcore.BARS[b - 1]['len']
def M(b): return gpcore.BARS[b - 1]['meter']

# ---------------- guitar ----------------
ARP = {'5/8a': [4, 2, 3, 1, 2], '5/8b': [4, 3, 1, 2, 1], '6/8': [4, 3, 2, 1, 2, 3], '4/4': [4, 2, 3, 1, 4, 2, 3, 1]}
def arp(b, soft=False):
    ch = harm.H[b]; ns = ac_notes(ch); order = ARP[M(b)]; groups = gpcore.BARS[b - 1]['groups']
    gstarts = {sum(groups[:k]) for k in range(len(groups))}
    for k, s_ in enumerate(order):
        sl = 2 * k
        e = ac.put(BS(b) + sl * S, 2 * S, [ns[s_ - 1]], (79 if soft else 111) if sl in gstarts else 47, ring=True)
        if k == 0: e['text'] = LABEL[ch]
STRUM = {'5/8b': ['X.g.x.X.g.', 'X.g.x.X.x.'], '5/8a': ['X.g.X.g.x.', 'X.x.X.g.g.'], '4/4': ['X..gx.g.X.gx.gx.', 'X.g.x.gXx.g.X.x.'], '6/8': ['X.g.x.X.g.x.']}
def strum(b, var=0):
    ch = harm.H[b]; full = ac_notes(ch); pat = STRUM[M(b)][var % len(STRUM[M(b)])]; first = True
    for i, c in enumerate(pat):
        if c == '.': continue
        nt, v = {'X': (full, 111), 'x': (full, 79), 'g': (full[2:], 47)}[c]
        e = ac.put(BS(b) + i * S, 2 * S, nt, v, stroke='down' if c != 'x' else 'up')
        if first: e['text'] = LABEL[ch]; first = False

# ---------------- bass ----------------
def bnote(tok, ch, pos):
    r = BROOT[parse_chord(ch)[0]]
    return {'R': r, '5': r + 7, 'O': r + 12 if r + 12 <= 45 else r + 7}.get(tok) or (r - 5 if r - 5 >= 28 else r + 7)   # P = 5th below (stays root/5th on every eighth)
BPAT = {'5/8a': [[(0, 4, 'R', 111), (4, 6, '5', 79)], [(0, 4, 'R', 111), (4, 4, '5', 79), (8, 2, 'P', 47)]],
        '5/8b': [[(0, 6, 'R', 111), (6, 4, '5', 79)], [(0, 4, 'R', 111), (4, 2, 'P', 47), (6, 4, 'O', 79)]],
        '6/8': [[(0, 6, 'R', 111), (6, 6, '5', 79)], [(0, 4, 'R', 111), (4, 2, 'P', 47), (6, 6, '5', 79)]],
        '4/4': [[(0, 6, 'R', 111), (6, 2, 'P', 79), (8, 6, '5', 111), (14, 2, 'R', 79)], [(0, 6, 'R', 111), (6, 2, 'O', 79), (8, 4, '5', 111), (12, 4, 'P', 79)]]}
def bass_bar(b, var=0, pat=None):
    ch = harm.H[b]; pat = pat or BPAT[M(b)][var % 2]
    for sl, ln, tok, vel in pat:
        pos = BS(b) + sl * S; ba.put(pos, ln * S, [bw(bnote(tok, ch, pos))], vel)
LEADC = ['F#2', 'A2', 'E2', 'D2', 'B1']
def bass_lead(b, rot):          # lyrical lead from roots and 5ths across the neck's octaves (A1-A2 window)
    r = BROOT[parse_chord(harm.H[b])[0]]
    cand = sorted(m for m in range(28, 46) if (m - r) % 12 in (0, 7))
    shape = [[1, 3, 2, 0, 1], [2, 3, 1, 2, 0], [0, 2, 3, 1, 2]][rot % 3]
    for k in range(5):
        pos = BS(b) + 2 * k * S
        ba.put(pos, 2 * S, [bw(cand[shape[k] % len(cand)])], 111 if k in (0, 3) else 79)

# ---------------- piano, strings ----------------
OST = ['D5', 'A4', 'B4']
def ostinato(b0, nbars, cyc=OST):       # 3-eighth cell running across the barlines (polymeter)
    t = BS(b0); end = BS(b0 + nbars); k = 0
    while t < end:
        pn.put(t, 2 * S, [pw(harm.snap(cyc[k % 3], t, 60, 74))], (111, 79, 47)[k % 3]); t += 2 * S; k += 1
def hemiola(b, cyc=('B4', 'D5', 'A4')):  # 2-eighth (quarter-note) cells against 6/8
    for k in range(3):
        pos = BS(b) + 4 * k * S; pn.put(pos, 4 * S, [pw(harm.snap(cyc[k], pos, 60, 74))], 79 if k else 111)
def pn_chord(b):
    groups = gpcore.BARS[b - 1]['groups']; t = 0
    for g in groups:
        pos = BS(b) + t * S; ch = harm.H[b]
        pn.put(pos, g * S, pw.chord([harm.snap(x, pos, 60, 74) for x in ('G4', 'D5')]), 79 if t == 0 else 47); t += g
def pad(b, vel=79):
    st.put(BS(b), L(b) * S, sw.chord(SV[harm.H[b]]), vel)
def q3_stabs(b):
    for k in range(3):
        pos = BS(b) + 840 + k * 280; st.put(pos, 280, sw.chord(SV[harm.H[b]]), 111 if k == 0 else 79, grid='trip')

# ---------------- arrangement ----------------
for i in range(8):
    b = INTRO + i; arp(b, soft=i < 4); bass_bar(b, i)
    if i >= 4: pad(b, 79); hemiola(b)
    elif i >= 2: pad(b, 47)
for v in (V1, V2):
    for i in range(16):
        b = v + i; arp(b, soft=(v == V1)); bass_bar(b, i); pad(b, 47 if v == V1 else 79)
        if v == V2 and i % 2 == 1: pn_chord(b)
for c in (C1, C2):
    for i in range(8):
        b = c + i; strum(b, i); bass_bar(b, i); pad(b, 79); pn_chord(b)
for i in range(8):
    b = INTL + i; arp(b); bass_bar(b, i + 1); pad(b, 79); hemiola(b, ('D5', 'A4', 'B4') if i % 2 else ('B4', 'D5', 'A4'))
for i in range(6):
    b = BRG + i; arp(b, soft=True); bass_bar(b, i); pad(b, 47)
ostinato(BRG, 3); ostinato(BRG + 3, 3)
for i in range(6):
    b = TRADE + i; pad(b, 47)
    if i % 2 == 0: bass_lead(b, i // 2)
    else: strum(b, i // 2); bass_bar(b, pat=[(0, 10, 'R', 79)])
for i in range(24):
    b = CLMX + i; strum(b, i); bass_bar(b, i)
    if i < 12: pad(b, 79)
    elif i % 2 == 0: q3_stabs(b)
    else: pad(b, 111)
ostinato(CLMX, 24)
for i in range(12):
    b = OUTRO + i; arp(b, soft=i >= 6); bass_bar(b, i, pat=[(0, 12, 'R', 79)] if i == 11 else None); pad(b, 79 if i < 6 else 47)
    if i < 4: hemiola(b)

# ---------------- voice ----------------
LO, HI = 55, 71
V1_TXT = ['A-bove the sea of clouds,', 'the tel-e-scopes a-wake,', 'El-e-na turns the dome,', 'brass and glass, no mis-take,',
          'Te-ide sleeps be-low her,', 'black la-va cool and still,', 'a green tail sparks the Plei-a-des', 'a-bove the cra-ter hill.']
V2_TXT = ['Mid-night on the cal-de-ra,', 'the val-ley towns go dark,', 'one by one the street-lights fade', 'for the black-out hours mark,',
          'she logs the com-ets arc,', 'breath-ing slow and clear,', 'the Milk-y Way pours down the sky,', 'sil-ver wa-ter drawn so near.']
CH_TXT = ['Sil-ver wa-ter on the stone,', 'stars a-cross the cal-de-ra,', 'com-et green, she is not a-lone,', 'Te-ide holds the sky to-night.']
BR_TXT = ['sev-en sis-ters turn,', 'the com-ets em-er-ald hair', 'sweeps the dark like a brush.']
CL_TXT = ['Dim the lights in ev-ery town be-low,', 'let the Milk-y Way spill o-ver stone,', 'sil-ver wa-ter in the cra-ter bowl,',
          'com-et green a-cross the Plei-a-des,', 'El-e-na laughs and the dome turns slow,', 'Te-ide holds the sky to-night.']
C_V = ['B4', 'A4', 'G4', 'E4', 'D4', 'E4', 'G4', 'A4']
C_C = ['A4', 'B4', 'A4', 'F#4', 'E4', 'F#4', 'A4', 'B4']
C_Q = ['B4', 'A4', 'B4', 'D4', 'E4', 'F#4', 'A4', 'B4', 'A4']
for v, txt in ((V1, V1_TXT), (V2, V2_TXT)):
    for k, t in enumerate(txt):
        b = v + 2 * k; flow(V, harm, BS(b), t, [210], C_V, LO, HI, 420, BS(b + 2))
for c in (C1, C2):
    for k, t in enumerate(CH_TXT):
        b = c + 2 * k; flow(V, harm, BS(b), t, [315, 105, 210, 210, 210], C_C, LO, HI, 420, BS(b + 2))
for k, t in enumerate(BR_TXT):
    b = BRG + 2 * k; flow(V, harm, BS(b) + 2 * S, t, [210], C_V[::-1], LO, HI, 420, BS(b + 2))
for k, t in enumerate(CL_TXT):
    b = CLMX + 2 * k; flow(V, harm, BS(b), t, [280], C_Q, LO, HI, 560, BS(b + 2))
for b, t in ((OUTRO + 4, CH_TXT[0]), (OUTRO + 8, CH_TXT[3])):
    flow(V, harm, BS(b), t, [210], C_C, LO, HI, 630, BS(b + 2))

audit(harm, [ac, pn, st, ba, vo], ba)

# ---------------- drums ----------------
DR = Drums(420)
def drums(b, i, s0):
    m = M(b)
    if m == '6/8':
        loud = s0 == INTL or (s0 == INTRO and i >= 4) or (s0 == OUTRO and i < 6)
        drow(DR, b, {42: 'o.h.h.o.h.h.' if i % 2 == 0 else 'o.h.hgo.h.h.', 36: 'x.....' + ('......' if i % 2 == 0 else '....o.'),
                     37: '......o.....' if loud else '......g.....'})
        if s0 == INTRO and i < 4: drow(DR, b, {42: 'g.g.g.g.g.g.'})
    elif m == '5/8a':
        drow(DR, b, {42: 'o.h.o.h.h.' if i % 2 == 0 else 'o.hgo.h.hg', 36: 'x.......o.' if i % 4 < 2 else 'x...o.....',
                     37 if s0 != V2 else 38: '....x.....'})
    elif m == '5/8b':
        drow(DR, b, {51 if s0 == C2 else 42: 'o.h.h.o.h.' if i % 2 == 0 else 'o.hgh.o.hg', 36: 'x.....o...' if i % 2 == 0 else 'x...o.o...',
                     38: '......x...'})
    else:
        drow(DR, b, {51: 'o.h.o.h.o.h.o.h.' if i < 12 else 'x.o.x.o.x.o.x.o.', 36: ['x.....x.x.......', 'x......ox.....o.', 'x.....x...x.....'][i % 3],
                     38: '....x.......x...' if i % 4 != 3 else '....x.......x.gg'})
NEXT = {INTRO: V1, V1: C1, C1: INTL, INTL: V2, V2: C2, C2: BRG, BRG: TRADE, TRADE: CLMX, CLMX: OUTRO}
FILL = {INTRO: {45: '......o.o.x.', 41: '..........x.'}, V1: {48: '......o.o.', 41: '........x.'}, C1: {48: '....x.x...', 45: '........xx'},
        INTL: {48: '......x...', 45: '........x.', 41: '..........x.'}, V2: {38: '....g.g.gx', 41: '........x.'},
        C2: {48: 'x.x.......', 45: '....x.x...', 41: '........xx'}, BRG: {45: '......x.x.'}, TRADE: {48: '..x.', 41: '....xx....'}, CLMX: {38: '....x.......x...', 48: 'o.o.............', 45: '....o.o.........'}}
def sec_of(b): return max(s for s in SEC.values() if s <= b)
for b in range(1, NB + 1):
    s0 = sec_of(b); i = b - s0; drums(b, i, s0)
    if b == s0 and b != 1: drow(DR, b, {49: 'x.'})
    if s0 in NEXT and b == NEXT[s0] - 1: drow(DR, b, FILL[s0])
    if s0 == CLMX and i % 8 == 7:            # quarter-note-triplet tom fill (Slow Triplets)
        for k, g in enumerate((48, 45, 41)): DR.hit(BS(b) + 840 + k * 280, g, 111, grid='trip')
DR.flush(dr, gpcore.cursor * 105)

H = {b: [(0, c)] for b, c in harm.H.items()}
write(OUT, 'The Observatory at Teide', TEMPO,
      [(ac, 25, 0, False, 0), (pn, 0, 1, False, 0), (st, 48, 2, False, 0), (ba, 35, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()), extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2, 3], drum_track=6, vocal=True, beat_slots=2))
print(SEC, 'syllables', V.count)
