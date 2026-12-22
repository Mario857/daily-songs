"""Song 04 (2026-12-22): 'The Glassblower of Murano' - luminous cinematic progressive / chamber-folk storytelling piece alternating aksak 7/8
(2+2+3 in Verses/Bridge, regrouped 3+2+2 in Choruses/Trade) and simple quadruple 4/4 (Intro, Interlude, Climax, Outro) at a constant
eighth-note pulse. Tempo: quarter = 112 BPM (eighth = 224). 48 x 7/8 (168 quarters) + 42 x 4/4 (168 quarters) = 90 bars = 336 quarters = 3:00.0.
Key/Mode: D Lydian (D E F# G# A B C#; G# = Lydian #4). Palette: D6/9 (Dmaj7 colour voiced without C# so it never rubs the D root), E (II major,
the Lydian signature), F#m7, A, Bm7, C#m7 - G#dim avoided.
Tuning: Acoustic Guitar OPEN D (D4 A3 F#3 D3 A2 D2, MIDI [62, 57, 54, 50, 45, 38]); low D2 string muted so the fretless bass stays >= a 4th below.
Anti-rub design: D Lydian's only semitone pairs are G#-A and C#-D, so each chord has a 'safe set' never holding both members of a pair; every
pitched note is asserted against it at build time.
Docs:
- Understanding Meter: aksak 7/8 (2+2+3 vs 3+2+2) against simple quadruple 4/4 at one constant eighth pulse.
- Polymeter: Piano loops a 3-eighth ostinato across 7/8 (3v7, Bridge) and 4/4 (3v8, Climax).
- Slow Triplets: Strings & Voice quarter-note triplets in the 4/4 Climax.
- Real Rhythm Guitar (Lizzio): fingerpicked Open-D arpeggios vs three-loudness-level (111/79/47) strums.
Story: master glassmaker Chiara works before dawn at the 1,100-degree furnace on Murano spinning a cobalt-blue chandelier for a sunken
Venetian chapel; as the lagoon fog lifts she taps the cooled bell-glass and hears the exact shimmering note she chased all winter."""
import sys, os, bisect
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, chord as cput, S

gpcore.METERS['7/8a'] = (14, 7, 8, [4, 4, 6])   # aksak 2+2+3
gpcore.METERS['7/8b'] = (14, 7, 8, [6, 4, 4])   # regrouped 3+2+2

TEMPO = 112
SCALE = [2, 4, 6, 8, 9, 11, 1]                    # D E F# G# A B C#
OPEND = [62, 57, 54, 50, 45, 38]
STD   = [64, 59, 55, 50, 45, 40]
BASSN = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '04_The_Glassblower_of_Murano_cinematic-prog_D-lydian_7-8_4-4_open-D.gp5')

reset(); SEC = {}
def sec(name, n, meter):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter=meter)

sec('Intro: embers before dawn (4/4)', 8, '4/4')                              # 1-8
sec('Verse 1: Chiara at the furnace (7/8 2+2+3)', 12, '7/8a')                 # 9-20
sec('Chorus 1: glass of the furnace (7/8 3+2+2)', 8, '7/8b')                  # 21-28
sec('Interlude: lagoon fog (4/4)', 4, '4/4')                                  # 29-32
sec('Verse 2: a winter of flat bells (7/8 2+2+3)', 12, '7/8a')                # 33-44
sec('Chorus 2: glass of the furnace (7/8 3+2+2)', 8, '7/8b')                  # 45-52
sec('Bridge: 3-eighth piano ostinato (7/8 2+2+3, 3v7)', 4, '7/8a')            # 53-56
sec('Trade: fretless bass vs Open-D acoustic (7/8 3+2+2)', 4, '7/8b')         # 57-60
sec('Climax: the bell-glass sings (4/4, q3 swells, 3v8)', 20, '4/4')          # 61-80
sec('Outro: fog lifts over Murano (4/4)', 10, '4/4')                          # 81-90
NB = len(gpcore.BARS); assert NB == 90
INTRO, V1, C1, INTL, V2, C2, BRG, TRADE, CLMX, OUTRO = SEC.values()
assert sum(1 for b in gpcore.BARS if b['meter'].startswith('7/8')) == 48

ac = TrackBuilder(OPEND, 'Acoustic Guitar (Open D)')
pn = TrackBuilder(STD, 'Piano')
st = TrackBuilder(STD, 'Strings Ensemble')
ba = TrackBuilder(BASSN, 'Fretless Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 3); ph = Hand(pn, 0, 15, 7); sh = Hand(st, 0, 15, 5)
V  = Voice(vo, Hand(vo, 0, 14, 5))

PCN = {'C#': 1, 'D': 2, 'E': 4, 'F#': 6, 'G#': 8, 'A': 9, 'B': 11}
SAFE = {'D6':   {'D', 'E', 'F#', 'A', 'B'},
        'E':    {'E', 'F#', 'G#', 'B', 'C#'},
        'F#m7': {'F#', 'A', 'C#', 'E', 'B'},
        'A':    {'A', 'C#', 'E', 'F#', 'B'},
        'Bm7':  {'B', 'D', 'F#', 'A', 'E'},
        'C#m7': {'C#', 'E', 'G#', 'B', 'F#'}}
SAFE_PC = {k: {PCN[x] for x in v} for k, v in SAFE.items()}
for v in SAFE_PC.values():
    assert not any((a - b) % 12 in (1, 11) for a in v for b in v)

AC_SH = {'D6':   ac.shape([0, 2, 0, 0, 0, 'x']),   # D4 B3 F#3 D3 A2
         'E':    ac.shape([2, 2, 2, 2, 2, 'x']),   # E4 B3 G#3 E3 B2
         'F#m7': ac.shape([2, 0, 0, 4, 4, 'x']),   # E4 A3 F#3 F#3 C#4->C#3
         'A':    ac.shape([2, 0, 0, 2, 4, 'x']),   # E4 A3 F#3 E3 C#3 (A6)
         'Bm7':  ac.shape([0, 0, 0, 0, 2, 'x']),   # D4 A3 F#3 D3 B2
         'C#m7': ac.shape([2, 2, 2, 2, 4, 'x'])}   # E4 B3 G#3 E3 C#3
def lowest(ch): return min(OPEND[s_ - 1] + f for s_, f, _ in AC_SH[ch])
for k, sh_ in AC_SH.items():
    assert all((OPEND[s_ - 1] + f) % 12 in SAFE_PC[k] for s_, f, _ in sh_), k

PN_VOI = {'D6': ['A3', 'D4', 'F#4'], 'E': ['G#3', 'B3', 'E4'], 'F#m7': ['A3', 'C#4', 'E4'],
          'A': ['A3', 'C#4', 'E4'], 'Bm7': ['B3', 'D4', 'F#4'], 'C#m7': ['G#3', 'B3', 'E4']}
ST_VOI = {'D6': ['F#3', 'A3', 'D4'], 'E': ['E3', 'G#3', 'B3'], 'F#m7': ['F#3', 'A3', 'C#4'],
          'A': ['E3', 'A3', 'C#4'], 'Bm7': ['F#3', 'B3', 'D4'], 'C#m7': ['E3', 'G#3', 'C#4']}
CHIME = {'D6': ['F#4', 'D5', 'A4'], 'E': ['G#4', 'E5', 'B4'], 'F#m7': ['E5', 'C#5', 'A4'],
         'A': ['E5', 'C#5', 'A4'], 'Bm7': ['F#4', 'D5', 'B4'], 'C#m7': ['G#4', 'E5', 'C#5']}

H = {}; CH = {}
def set_prog(start, chords):
    for i, c in enumerate(chords):
        H[start + i] = [(0, c)]; CH[start + i] = c
VPROG = ['D6', 'E', 'F#m7', 'E', 'D6', 'Bm7', 'A', 'E', 'D6', 'C#m7', 'Bm7', 'E']
CPROG = ['Bm7', 'A', 'E', 'D6', 'Bm7', 'A', 'E', 'D6']
set_prog(INTRO, ['D6', 'E', 'D6', 'E', 'Bm7', 'C#m7', 'D6', 'E'])
set_prog(V1, VPROG); set_prog(C1, CPROG); set_prog(INTL, ['D6', 'E', 'D6', 'E'])
set_prog(V2, VPROG); set_prog(C2, CPROG); set_prog(BRG, ['Bm7', 'C#m7', 'D6', 'E'])
set_prog(TRADE, ['D6', 'D6', 'E', 'E'])
set_prog(CLMX, ['D6', 'E', 'F#m7', 'A', 'Bm7', 'E', 'C#m7', 'D6', 'D6', 'E', 'Bm7', 'A', 'D6', 'E', 'C#m7', 'F#m7', 'Bm7', 'A', 'E', 'D6'])
set_prog(OUTRO, ['D6', 'E', 'D6', 'E', 'Bm7', 'A', 'C#m7', 'E', 'D6', 'D6'])
assert len(H) == NB
LEN = lambda b: gpcore.BARS[b - 1]['len']
MET = lambda b: gpcore.BARS[b - 1]['meter']

def check_safe(bar, names):
    for m in names: assert N(m) % 12 in SAFE_PC[CH[bar]], (bar, CH[bar], m)
def distinct(tb, names):
    used = set(); out = []
    for m in sorted(names, key=N, reverse=True):
        mm = N(m)
        cands = [(k + 1, mm - t) for k, t in enumerate(tb.tuning) if 0 <= mm - t <= 15 and (k + 1) not in used]
        s_, f = min(cands, key=lambda x: abs(x[1] - 5)); used.add(s_); out.append((s_, f, 'normal'))
    return out
def sp(bar, s):
    check_safe(bar, [t.split(':')[0] for t in s.split() if not t.startswith('r:')]); return s

# ---------------- Acoustic Guitar (Open D): fingerpicked arpeggios vs 111/79/47 strums ----------------
def arp_cells(ch):
    n = sorted(AC_SH[ch], key=lambda x: -x[0])
    return [n[0], n[1], n[2], n[4], n[3], n[2], n[1], n[3], n[4]]
ACC = {'7/8a': {0, 4, 8}, '7/8b': {0, 6, 10}, '4/4': {0, 4, 8, 12}}
def arp_bar(b, vel0=95):
    ch = CH[b]; cells = arp_cells(ch)
    gap = 10 if MET(b).startswith('7/8') else 14     # rest where the bass pushes its approach note
    for i in range(LEN(b) // 2):
        if 2 * i == gap: continue
        s_, f, _ = cells[i % len(cells)]
        v = vel0 if i == 0 else (79 if 2 * i in ACC[MET(b)] else 55)
        cput(ac, b, i * 2, 2, [(s_, f, 'normal')], vel=v, text=(ch if i == 0 else None), ring=True)
STRUM_B1 = [(0, 4, 111), (4, 2, 47), (6, 2, 111), (8, 2, 79), (12, 2, 111)]   # 3+2+2
STRUM_B2 = [(0, 6, 111), (6, 4, 79), (12, 2, 47)]
STRUM_44 = [(0, 4, 111), (4, 2, 47), (6, 2, 79), (8, 4, 111), (12, 2, 47)]
STRUM_44b = [(0, 2, 111), (2, 2, 47), (4, 2, 79), (6, 2, 47), (8, 4, 111), (12, 2, 79)]
def strum_bar(b, pat, boost=0):
    ch = CH[b]
    for sl, ln, v in pat:
        cput(ac, b, sl, ln, AC_SH[ch], vel=min(127, v + boost), text=(ch if sl == 0 else None), accent=(v >= 111), ring=True)
for b in range(1, NB + 1):
    if b == NB: cput(ac, b, 0, 16, AC_SH['D6'], vel=95, text='D6/9', ring=True)
    elif TRADE <= b < CLMX:
        if (b - TRADE) % 2 == 0: cput(ac, b, 0, 6, AC_SH[CH[b]], vel=79, text=CH[b], ring=True)
        else: strum_bar(b, STRUM_B2, boost=8)
    elif CLMX <= b < OUTRO: strum_bar(b, STRUM_44 if (b - CLMX) % 2 == 0 else STRUM_44b, boost=8 if b >= CLMX + 10 else 0)
    elif C1 <= b < INTL or C2 <= b < BRG: strum_bar(b, STRUM_B1 if b % 2 else STRUM_B2)
    else: arp_bar(b, vel0=87 if b < V1 else 95)

# ---------------- Piano: warm pulses; 3-eighth ostinato across 7/8 (3v7) and 4/4 (3v8) ----------------
for b in range(1, NB + 1):
    ch = CH[b]; notes = distinct(pn, PN_VOI[ch]); check_safe(b, PN_VOI[ch])
    if BRG <= b < TRADE or CLMX <= b < OUTRO: continue
    if b == NB: cput(pn, b, 0, 16, notes, vel=71, ring=True)
    elif V1 <= b < C1 or V2 <= b < C2:
        cput(pn, b, 0, 8, notes, vel=63, ring=True); cput(pn, b, 8, 6, notes, vel=55, ring=True)
    elif C1 <= b < INTL or C2 <= b < BRG or TRADE <= b < CLMX:
        cput(pn, b, 0, 6, notes, vel=79, ring=True); cput(pn, b, 6, 8, notes, vel=71, ring=True)
    elif b % 2 == 1: cput(pn, b, 0, 16, notes, vel=63, ring=True)
def ostinato(b_start, b_end_excl, va=95, vs=71):
    bar_starts = [bar['start'] for bar in gpcore.BARS]
    sl = gpcore.BARS[b_start - 1]['start']
    end = gpcore.BARS[b_end_excl - 1]['start'] if b_end_excl <= NB else gpcore.cursor
    idx = 0; accents = []
    while sl < end:
        bi = bisect.bisect_right(bar_starts, sl) - 1; b = bi + 1
        p = CHIME[CH[b]][idx % 3]; check_safe(b, [p]); acc = idx % 3 == 0
        pn.put(sl * S, 2 * S, [ph(p)], va if acc else vs - 8 * (idx % 3), grid='straight')
        if acc: accents.append((b, (sl - bar_starts[bi]) // 2 + 1))
        sl += 2; idx += 1
    return accents
OST_BRG = ostinato(BRG, TRADE, 95, 71)
OST_CLX = ostinato(CLMX, OUTRO, 103, 79)

# ---------------- Strings Ensemble ----------------
for b in range(1, NB + 1):
    ch = CH[b]; check_safe(b, ST_VOI[ch]); notes = distinct(st, ST_VOI[ch]); L = LEN(b)
    if C1 <= b < INTL or C2 <= b < BRG:
        cput(st, b, 0, 6, notes, vel=79, ring=True); cput(st, b, 6, 8, notes, vel=71, ring=True)
    elif BRG <= b < TRADE: cput(st, b, 0, L, notes, vel=71 + 4 * (b - BRG), ring=True)
    elif CLMX <= b < OUTRO:
        b0 = BS(b)
        for kk, v in enumerate((87, 99, 111)): st.put(b0 + kk * 280, 280, notes, v, grid='trip', ring=True)
        cput(st, b, 8, 8, notes, vel=95, ring=True)
    elif OUTRO <= b: cput(st, b, 0, L, notes, vel=max(55, 79 - 2 * (b - OUTRO)), ring=True)
    elif V2 + 6 <= b < C2: cput(st, b, 0, L, notes, vel=63, ring=True)

# ---------------- Voice ----------------
R5V, R3V = (4, 2, 2, 2, 4), (4, 4, 2)
R5C, R3C = (6, 2, 2, 2, 2), (6, 4, 2)
def line(bar, pitches, rhythm, text, rest=0):
    s = ' '.join(f'{p}:{d}' for p, d in zip(pitches.split(), rhythm)) + (f' r:{rest}' if rest else '')
    vsing(V, bar, sp(bar, s), text)
VMEL = ['F#4 E4 D4 E4 F#4', 'G#4 B4 G#4 F#4 E4', 'A4 C#5 A4 F#4 E4', 'G#4 F#4 E4',
        'A4 B4 A4 F#4 E4', 'D4 F#4 A4 B4 A4', 'C#5 B4 A4 E4 F#4', 'B4 G#4 E4',
        'D5 B4 A4 F#4 A4', 'G#4 E4 C#4 E4 G#4', 'F#4 D4 B3 D4 F#4', 'E4 F#4 G#4']
VV1 = ['Be-fore the dawn bell', 'Chia-ra wakes the fire', 'el-ev-en hun-dred', 'de-grees glow',
       'Mu-ra-no sleeps still', 'fog wraps the la-goon', 'she spins the mol-ten', 'sand to blue',
       'Co-balt like deep night', 'drawn on the long pipe', 'a bell for a church', 'un-der sea']
VV2 = ['All win-ter long she', 'chased a sound un-heard', 'each bell came out flat', 'dull and dead',
       'Shards on the stone floor', 'burns up-on her wrists', 'still she climbs the stair', 'to the flame',
       'Now the last one cools', 'slow-ly through the night', 'chan-de-lier of light', 'hung in blue']
for Vb, words in ((V1, VV1), (V2, VV2)):
    for i in range(12):
        n = len(VMEL[i].split())
        line(Vb + i, VMEL[i], R5V if n == 5 else R3V, words[i], rest=0 if n == 5 else 4)
CMEL = ['B4 A4 F#4 A4 B4', 'C#5 B4 A4 B4 C#5', 'B4 G#4 E4 G#4 B4', 'A4 F#4 D4',
        'D5 B4 A4 B4 D5', 'E5 C#5 B4 A4 C#5', 'B4 G#4 F#4 G#4 B4', 'A4 F#4 A4']
CW = ['Glass of the fur-nace', 'blue as the deep sea', 'sing me the one note', 'I still hear',
      'Breath turns to crys-tal', 'fire turns to sing-ing', 'ring for the drowned bells', 'ring it clear']
for Cb in (C1, C2):
    for i in range(8):
        n = len(CMEL[i].split())
        line(Cb + i, CMEL[i], R5C if n == 5 else R3C, CW[i], rest=0 if n == 5 else 2)
XMEL = ['A4 B4 D5 E5', 'E5 B4 G#4', 'A4 C#5 E5 C#5', 'B4 A4 E4', 'D5 B4 A4 F#4', 'G#4 B4 C#5', 'E5 C#5 B4 G#4', 'A4 F#4 E4',
        'F#4 A4 B4 D5', 'E5 C#5 B4', 'D5 B4 A4 B4', 'C#5 B4 A4', 'D5 E5 D5 B4', 'G#4 E4 F#4', 'G#4 B4 C#5 E5', 'E5 C#5 A4',
        'B4 D5 E5 D5', 'C#5 B4 A4', 'B4 G#4 E4 F#4', 'E4 F#4 A4']
XW = ['fog lifts a-way', 'la-goon glows', 'gold on the bell', 'cool-ing slow', 'she lifts the rod', 'taps the glass',
      'one sil-ver note', 'rings so true', 'the note she chased', 'all win-ter', 'hums through the room', 'clear and bright',
      'tears on her cheek', 'blue light sings', 'chap-el be-low', 'waits for bells', 'sunk in the tide', 'hear them ring',
      'glass in her hands', 'sings at last']
for i in range(20):
    p = XMEL[i].split()
    s = ' '.join(f'{x}:q3' for x in p[:3]) + (f' {p[3]}:4 r:4' if len(p) == 4 else ' r:8')
    vsing(V, CLMX + i, sp(CLMX + i, s), XW[i])
vsing(V, OUTRO + 8, sp(OUTRO + 8, 'A4:4 F#4:4 E4:8'), 'glass at dawn')
vsing(V, OUTRO + 9, sp(OUTRO + 9, 'D4:4 A3:12'), 'it rings')

# ---------------- Fretless Bass ----------------
ROOT = {'D6': 'D2', 'E': 'E1', 'F#m7': 'F#1', 'A': 'A1', 'Bm7': 'B1', 'C#m7': 'C#2'}
FIFTH = {'D6': 'A1', 'E': 'B1', 'F#m7': 'C#2', 'A': 'E1', 'Bm7': 'F#1', 'C#m7': 'G#1'}
def nm(m): return ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'][m % 12] + str(m // 12 - 1)
def approach(b):
    nxt = CH[b + 1] if b < NB else 'D6'
    tgt = N(ROOT[nxt]); lim = lowest(CH[b]) - 5
    for d in (-1, 1, -2, 2):
        m = tgt + d
        if m % 12 in SAFE_PC[CH[b]] and 28 <= m <= min(lim, 43): return nm(m)
    return None
APPR = 0
def bass_bar(b, vel=95):
    global APPR
    ch = CH[b]; r, f = ROOT[ch], FIFTH[ch]; ap = approach(b); met = MET(b)
    assert N(r) <= lowest(ch) - 5
    if N(f) > lowest(ch) - 5: f = r
    last = ap if ap else f
    if ap: APPR += 1
    if b == NB: s = f'{r}:16'
    elif met == '7/8a': s = f'{r}:4 {f}:4 {r}:2 {last}:4'
    elif met == '7/8b': s = f'{r}:6 {f}:4 {last}:4'
    else: s = f'{r}:4 {f}:4 {r}:4 {f}:2 {last}:2' if b % 2 else f'{r}:8 {f}:4 {r}:2 {last}:2'
    check_safe(b, [t.split(':')[0] for t in s.split()]); play(ba, bh, b, s, vel)
for b in range(1, NB + 1):
    if TRADE <= b < CLMX and (b - TRADE) % 2 == 0:
        ch = CH[b]
        lead = {'D6': 'D2:2 E2:2 D2:2 B1:2 A1:2 B1:4', 'E': 'E1:2 F#1:2 G#1:2 C#2:2 B1:2 F#1:4'}[ch]
        ap = approach(b)
        if ap: lead = ' '.join(lead.split()[:-1]) + f' {ap}:4'; APPR += 1
        check_safe(b, [t.split(':')[0] for t in lead.split()]); play(ba, bh, b, lead, 111)
    elif b < V1:
        if b >= 5: bass_bar(b, 87)
    else: bass_bar(b, 103 if (C1 <= b < INTL or C2 <= b < BRG or CLMX <= b < OUTRO) else 95)

# ---------------- Drums ----------------
DR = Drums(Q); dh = make_dh(DR)
def drum_bar(b):
    b0 = BS(b); met = MET(b); k = (b * 7) % 5
    if b == NB: dh(b0, [K_, CRASH], 103); return
    if b < 5:
        if b % 2 == 0: dh(b0 + 8 * S, RIDE, 55)
        if b == 4: dh(b0 + 12 * S, SS, 47)
        return
    groups = gpcore.BARS[b - 1]['groups']; starts = [sum(groups[:i]) for i in range(len(groups))]
    loud = C1 <= b < INTL or C2 <= b < BRG or CLMX <= b < OUTRO or TRADE <= b < CLMX
    cym = RIDE if loud else HAT
    for i, s0 in enumerate(starts):
        dh(b0 + s0 * S, cym, (95 if i == 0 else 79) if loud else (79 if i == 0 else 63))
        if groups[i] == 6: dh(b0 + (s0 + (2 if (k + i) % 2 == 0 else 4)) * S, cym, 55)
        elif met == '4/4' and (k + i) % 3 == 0: dh(b0 + (s0 + 2) * S, cym, 55)
    dh(b0, K_, 111 if loud else 87)
    if met == '7/8a':
        dh(b0 + 8 * S, SN if loud else SS, 103)
        if k in (1, 3): dh(b0 + 4 * S, K_, 87)
        if k == 4: dh(b0 + 12 * S, K_, 79)
    elif met == '7/8b':
        dh(b0 + 6 * S, SN, 111); dh(b0 + 10 * S, SN, 95)
        if k % 2: dh(b0 + 4 * S, K_, 87)
        if k == 3: dh(b0 + 13 * S, SN, 55)
    else:
        dh(b0 + 4 * S, SN if loud else SS, 103); dh(b0 + 12 * S, SN if loud else SS, 103)
        if k in (0, 2): dh(b0 + 10 * S, K_, 87)
        if k == 4: dh(b0 + 6 * S, K_, 79)
        if loud and k in (1, 3):
            for kk in range(3): dh(b0 + 8 * S + kk * 280, OHAT, 63)
    k2 = (b * 3) % 7
    if k2 < 5 and b >= V1: dh(b0 + (2 * k2 + 1) * S, SN, 47)
    if b in (V1, C1, INTL, V2, C2, BRG, TRADE, CLMX, OUTRO, CLMX + 10): dh(b0, CRASH, 119)
    if b + 1 in (C1, INTL, V2, C2, BRG, TRADE, CLMX, OUTRO, CLMX + 10):
        L = LEN(b)
        for i, g in enumerate((T1, T2, T3)): dh(b0 + (L - 3 + i) * S, g, 95 + 8 * i)
for b in range(1, NB + 1): drum_bar(b)
DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'The Glassblower of Murano', TEMPO,
      [(ac, 25, 0, False, 0), (pn, 0, 1, False, 0), (st, 48, 2, False, 0),
       (ba, 35, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1], drum_track=6, vocal=True))
print('BUILT OK:', SEC, 'syllables=', V.count, 'bass approaches=', APPR, '3v7 accents (bar, eighth):', OST_BRG[:10], '3v8:', OST_CLX[:9])
