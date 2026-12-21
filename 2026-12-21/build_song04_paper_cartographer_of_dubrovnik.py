"""Song 04 (2026-12-21): 'The Paper Cartographer of Dubrovnik' - cinematic progressive storytelling ballad alternating uneven aksak 9/8
(2+2+2+3 in Verses/Bridge, regrouped 3+2+2+2 in Choruses/Trade) and simple triple 3/4 (Intro, Interlude, Climax, Outro) at a constant
eighth-note pulse. Tempo: quarter = 114 BPM (constant eighth = 228 BPM). 52 x 9/8 (468 eighths) + 36 x 3/4 (216 eighths) = 88 bars
(684 eighths = 342 quarters) = 3:00.0.
Key/Mode: A Aeolian (A B C D E F G; chords Am7, Fmaj7, C, G, Dm7, Em7 - 100% diatonic).
Tuning: Steel Acoustic Guitar in OPEN C (E4 C4 G3 C3 G2 C2, MIDI [64, 60, 55, 48, 43, 36]; every open string is in A Aeolian; low C2 string
muted so the Fretless Bass always stays >= a 4th below).
Tracks: Acoustic Guitar Open C (25), Piano (0), Strings Ensemble (48), Fretless Bass (35), Voice (53, lyrics), Drums (ch 9).
Anti-rub design: A Aeolian's only semitone pairs are B-C and E-F, so every pitched part draws only from a per-chord 'safe set'
(chord tones + non-rubbing tensions, never both members of B-C or E-F; Fmaj7 is voiced without its E everywhere). Asserted at build time.
Docs:
- Understanding Meter: uneven/aksak 9/8 grouped 2+2+2+3 vs 3+2+2+2, against simple triple 3/4, at one constant eighth pulse.
- Polymeter: Piano loops a 4-eighth ostinato that drifts across 9/8 bars (4v9) in the Bridge and across 3/4 bars (4v6) in the Climax.
- Slow Triplets: Strings Ensemble & Voice swell in quarter-note triplets (q3) in the 3/4 Climax bars.
- Real Rhythm Guitar (Lizzio): fingerpicked Open-C arpeggios in Verses vs three-loudness-level (111/79/47) ringing strums in Choruses/Climax.
Story: Blind mapmaker Jakov embosses raised-ink sea charts of the Adriatic reefs by touch using copper wire and linen paper; during a
winter jugo storm, a young captain navigates the dark channel home by tracing Jakov's latest chart with her fingertips."""
import sys, os, bisect
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, chord as cput, S

gpcore.METERS['9/8a'] = (18, 9, 8, [4, 4, 4, 6])   # aksak 2+2+2+3 (Verses, Bridge)
gpcore.METERS['9/8b'] = (18, 9, 8, [6, 4, 4, 4])   # regrouped 3+2+2+2 (Choruses, Trade)

TEMPO = 114
SCALE = [9, 11, 0, 2, 4, 5, 7]                     # A B C D E F G (A Aeolian)
OPENC = [64, 60, 55, 48, 43, 36]                   # E4 C4 G3 C3 G2 C2 (high -> low)
STD   = [64, 59, 55, 50, 45, 40]
BASSN = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '04_The_Paper_Cartographer_of_Dubrovnik_cinematic-prog_A-aeolian_9-8_3-4_open-C.gp5')

reset(); SEC = {}
def sec(name, n, meter):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter=meter)

sec('Intro: linen and copper wire (3/4)', 8, '3/4')                          # 1-8
sec('Verse 1: Jakov reads the reefs (9/8 2+2+2+3)', 12, '9/8a')              # 9-20
sec('Chorus 1: maps you read by hand (9/8 3+2+2+2)', 8, '9/8b')              # 21-28
sec('Interlude: tower window (3/4)', 4, '3/4')                               # 29-32
sec('Verse 2: the jugo blows (9/8 2+2+2+3)', 12, '9/8a')                     # 33-44
sec('Chorus 2: maps you read by hand (9/8 3+2+2+2)', 8, '9/8b')              # 45-52
sec('Bridge: four-eighth piano drift (9/8 2+2+2+3, 4v9)', 8, '9/8a')         # 53-60
sec('Trade: fretless bass vs Open-C acoustic (9/8 3+2+2+2)', 4, '9/8b')      # 61-64
sec('Climax: fingertips on the chart (3/4, q3 swells, 4v6)', 16, '3/4')      # 65-80
sec('Outro: safe at the city walls (3/4)', 8, '3/4')                         # 81-88
NB = len(gpcore.BARS); assert NB == 88
INTRO, V1, C1, INTL, V2, C2, BRG, TRADE, CLMX, OUTRO = SEC.values()
assert sum(1 for b in gpcore.BARS if b['meter'].startswith('9/8')) == 52 and sum(1 for b in gpcore.BARS if b['meter'] == '3/4') == 36

ac = TrackBuilder(OPENC, 'Acoustic Guitar (Open C)')
pn = TrackBuilder(STD, 'Piano')
st = TrackBuilder(STD, 'Strings Ensemble')
ba = TrackBuilder(BASSN, 'Fretless Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

bh = Hand(ba, 0, 12, 3)
ph = Hand(pn, 0, 15, 7)
sh = Hand(st, 0, 15, 5)
V  = Voice(vo, Hand(vo, 0, 14, 5))

PCN = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
SAFE = {   # per-chord safe pitch classes: no B-C or E-F pair inside any set
    'Am7':   {'A', 'C', 'D', 'E', 'G'},
    'Fmaj7': {'F', 'G', 'A', 'C', 'D'},
    'C':     {'C', 'D', 'E', 'G', 'A'},
    'G':     {'G', 'A', 'B', 'D', 'E'},
    'Dm7':   {'D', 'F', 'G', 'A', 'C'},
    'Em7':   {'E', 'G', 'A', 'B', 'D'},
}
SAFE_PC = {k: {PCN[x] for x in v} for k, v in SAFE.items()}
for v in SAFE_PC.values():
    assert not any((a - b) % 12 in (1, 11) for a in v for b in v)

# Open-C shapes (strings 1..6 = E4 C4 G3 C3 G2 C2); low C2 always muted ('x')
AC_SH = {
    'Am7':   ac.shape([0, 0, 2, 0, 2, 'x']),    # A2 C3 A3 C4 E4
    'Fmaj7': ac.shape([1, 0, 2, 0, 2, 'x']),    # A2 C3 A3 C4 F4 (F/A, E left out = no E-F rub)
    'C':     ac.shape([0, 0, 0, 0, 0, 'x']),    # G2 C3 G3 C4 E4
    'G':     ac.shape([3, 2, 4, 2, 0, 'x']),    # G2 D3 B3 D4 G4
    'Dm7':   ac.shape([1, 0, 2, 2, 'x', 'x']),  # D3 A3 C4 F4
    'Em7':   ac.shape([0, 2, 0, 4, 0, 'x']),    # G2 E3 G3 D4 E4
}
def lowest(ch): return min(OPENC[s_ - 1] + f for s_, f, _ in AC_SH[ch])

PN_VOI = {'Am7': ['A3', 'C4', 'E4'], 'Fmaj7': ['A3', 'C4', 'F4'], 'C': ['G3', 'C4', 'E4'],
          'G': ['G3', 'B3', 'D4'], 'Dm7': ['A3', 'D4', 'F4'], 'Em7': ['G3', 'B3', 'E4']}
ST_VOI = {'Am7': ['E3', 'A3', 'C4'], 'Fmaj7': ['F3', 'A3', 'C4'], 'C': ['E3', 'G3', 'C4'],
          'G': ['D3', 'G3', 'B3'], 'Dm7': ['F3', 'A3', 'D4'], 'Em7': ['E3', 'G3', 'B3']}
CHIME = {'Am7': ['E5', 'C5', 'A4', 'G4'], 'Fmaj7': ['C5', 'A4', 'F4', 'A4'], 'C': ['E5', 'C5', 'G4', 'C5'],
         'G': ['D5', 'B4', 'G4', 'B4'], 'Dm7': ['D5', 'A4', 'F4', 'A4'], 'Em7': ['E5', 'B4', 'G4', 'B4']}

H = {}; CH = {}
def set_prog(start, chords):
    for i, c in enumerate(chords):
        H[start + i] = [(0, c)]; CH[start + i] = c

set_prog(INTRO, ['Am7', 'Fmaj7', 'C', 'G', 'Am7', 'Fmaj7', 'Dm7', 'Em7'])
VPROG = ['Am7', 'Fmaj7', 'C', 'G', 'Am7', 'Dm7', 'Fmaj7', 'Em7', 'Fmaj7', 'C', 'Dm7', 'Em7']
CPROG = ['Fmaj7', 'G', 'Am7', 'C', 'Fmaj7', 'G', 'Em7', 'Am7']
set_prog(V1, VPROG); set_prog(C1, CPROG)
set_prog(INTL, ['Am7', 'Fmaj7', 'C', 'G'])
set_prog(V2, VPROG); set_prog(C2, CPROG)
set_prog(BRG, ['Dm7', 'Am7', 'Fmaj7', 'C', 'Dm7', 'Em7', 'Fmaj7', 'G'])
set_prog(TRADE, ['Am7', 'Am7', 'Fmaj7', 'G'])
set_prog(CLMX, ['Fmaj7', 'G', 'Am7', 'C', 'Fmaj7', 'G', 'Em7', 'Am7', 'Dm7', 'Am7', 'Fmaj7', 'C', 'Dm7', 'Em7', 'Fmaj7', 'G'])
set_prog(OUTRO, ['Am7', 'Fmaj7', 'C', 'G', 'Am7', 'Fmaj7', 'Em7', 'Am7'])
assert len(H) == NB

LEN = lambda b: gpcore.BARS[b - 1]['len']
MET = lambda b: gpcore.BARS[b - 1]['meter']

def check_safe(bar, names):
    for m in names:
        assert N(m) % 12 in SAFE_PC[CH[bar]], (bar, CH[bar], m)

def distinct(tb, names):
    used = set(); out = []
    for m in sorted(names, key=N, reverse=True):
        mm = N(m)
        cands = [(k + 1, mm - t) for k, t in enumerate(tb.tuning) if 0 <= mm - t <= 15 and (k + 1) not in used]
        s_, f = min(cands, key=lambda x: abs(x[1] - 5))
        used.add(s_); out.append((s_, f, 'normal'))
    return out

def sp(bar, s):
    check_safe(bar, [t.split(':')[0] for t in s.split() if not t.startswith('r:')])
    return s

# ---------------- Acoustic Guitar (Open C): fingerpicked arpeggios vs 111/79/47 strums ----------------
def arp_cells(ch):
    n = sorted(AC_SH[ch], key=lambda x: -x[0])   # low string first
    if len(n) >= 5:
        return [n[0], n[1], n[2], n[4], n[3], n[2], n[1], n[3], n[4]]
    return [n[0], n[1], n[2], n[3], n[2], n[1], n[0], n[2], n[3]]

def arp_bar(b, vel0=95):
    ch = CH[b]; cells = arp_cells(ch); n = LEN(b) // 2
    acc = {0} | ({4, 8, 12} if MET(b) == '9/8a' else ({6, 10, 14} if MET(b) == '9/8b' else {4, 8}))
    for i in range(n):
        s_, f, _ = cells[i % len(cells)]
        v = vel0 if i == 0 else (79 if 2 * i in acc else 55)
        cput(ac, b, i * 2, 2, [(s_, f, 'normal')], vel=v, text=(ch if i == 0 else None), ring=True)

STRUM_3222 = [(0, 4, 111), (4, 2, 47), (6, 2, 111), (8, 2, 47), (10, 2, 111), (12, 2, 79), (14, 2, 111), (16, 2, 47)]
STRUM_3222b = [(0, 6, 111), (6, 2, 111), (8, 2, 79), (10, 4, 111), (14, 2, 79), (16, 2, 47)]
STRUM_34 = [(0, 4, 111), (4, 2, 47), (6, 2, 79), (8, 2, 111), (10, 2, 47)]
STRUM_34b = [(0, 2, 111), (2, 2, 47), (4, 2, 79), (6, 2, 47), (8, 4, 111)]

def strum_bar(b, pat, boost=0):
    ch = CH[b]
    for sl, ln, v in pat:
        cput(ac, b, sl, ln, AC_SH[ch], vel=min(127, v + boost), text=(ch if sl == 0 else None), accent=(v >= 111), ring=True)

for b in range(1, NB + 1):
    if b == NB:
        cput(ac, b, 0, 12, AC_SH['Am7'], vel=95, text='Am7', ring=True)
    elif TRADE <= b < CLMX:
        if (b - TRADE) % 2 == 0:
            cput(ac, b, 0, 6, AC_SH[CH[b]], vel=79, text=CH[b], ring=True)     # bass leads, guitar holds one chord
        else:
            strum_bar(b, STRUM_3222b, boost=8)                                    # guitar answers
    elif CLMX <= b < OUTRO:
        strum_bar(b, STRUM_34 if (b - CLMX) % 2 == 0 else STRUM_34b, boost=8 if b >= CLMX + 8 else 0)
    elif C1 <= b < INTL or C2 <= b < BRG:
        strum_bar(b, STRUM_3222 if (b % 2) else STRUM_3222b)
    else:
        arp_bar(b, vel0=87 if b < V1 else 95)

# ---------------- Piano: warm pulses; 4-eighth ostinato drifting across 9/8 (4v9, Bridge) and 3/4 (4v6, Climax) ----------------
for b in range(1, NB + 1):
    ch = CH[b]; notes = distinct(pn, PN_VOI[ch]); check_safe(b, PN_VOI[ch])
    if BRG <= b < TRADE or CLMX <= b < OUTRO:
        continue
    if b == NB:
        cput(pn, b, 0, 12, notes, vel=71, ring=True)
    elif V1 <= b < C1 or V2 <= b < C2:
        cput(pn, b, 0, 8, notes, vel=63, ring=True)
        cput(pn, b, 12, 6, notes, vel=55, ring=True)
    elif C1 <= b < INTL or C2 <= b < BRG or TRADE <= b < CLMX:
        cput(pn, b, 0, 6, notes, vel=79, ring=True)
        cput(pn, b, 10, 8, notes, vel=71, ring=True)
    elif b % 2 == 1:
        cput(pn, b, 0, 12, notes, vel=63, ring=True)

def ostinato(b_start, b_end_excl, va=95, vs=71):
    """continuous eighth-note line whose 4-note pitch/accent cell (one accent every 4 eighths) loops against the bar,
    so the accent lands one eighth later in each 9/8 bar (4v9) and alternates beats in 3/4 (4v6)."""
    bar_starts = [bar['start'] for bar in gpcore.BARS]
    sl = gpcore.BARS[b_start - 1]['start']
    end = gpcore.BARS[b_end_excl - 1]['start'] if b_end_excl <= NB else gpcore.cursor
    idx = 0; accents = []
    while sl < end:
        bi = bisect.bisect_right(bar_starts, sl) - 1; b = bi + 1
        p = CHIME[CH[b]][idx % 4]; check_safe(b, [p])
        acc = idx % 4 == 0
        pn.put(sl * S, 2 * S, [ph(p)], va if acc else vs - 16 * (idx % 2), grid='straight')
        if acc: accents.append((b, (sl - bar_starts[bi]) // 2 + 1))
        sl += 2; idx += 1     # one eighth per step, 4-eighth cell
    return accents
OST_BRG = ostinato(BRG, TRADE, 95, 71)          # 4 against 9
OST_CLX = ostinato(CLMX, OUTRO, 103, 79)        # 4 against 6

# ---------------- Strings Ensemble: pads; quarter-note triplet swells in 3/4 Climax ----------------
for b in range(1, NB + 1):
    ch = CH[b]; check_safe(b, ST_VOI[ch]); notes = distinct(st, ST_VOI[ch])
    if C1 <= b < INTL or C2 <= b < BRG:
        cput(st, b, 0, 10, notes, vel=79, ring=True); cput(st, b, 10, 8, notes, vel=71, ring=True)
    elif BRG <= b < TRADE:
        cput(st, b, 0, 18, notes, vel=71 + 2 * (b - BRG), ring=True)
    elif CLMX <= b < OUTRO:
        b0 = BS(b)
        for kk, v in enumerate((87, 99, 111)):
            st.put(b0 + kk * 280, 280, notes, v, grid='trip', ring=True)     # 3 x q3 = beats 1-2
        cput(st, b, 8, 4, notes, vel=95, ring=True)
    elif OUTRO <= b:
        cput(st, b, 0, 12, notes, vel=max(55, 79 - 3 * (b - OUTRO)), ring=True)
    elif V2 + 6 <= b < C2:
        cput(st, b, 0, 18, notes, vel=63, ring=True)

# ---------------- Voice: verses (2+2+2+3), choruses (3+2+2+2), q3 climax ----------------
R5V, R3V = (4, 2, 2, 4, 6), (4, 4, 4)          # 9/8a: 5 notes / 3 notes + rest 6
R5C, R3C = (6, 4, 2, 2, 4), (6, 4, 4)          # 9/8b: 5 notes / 3 notes + rest 4
def line(bar, pitches, rhythm, text, rest=0):
    s = ' '.join(f'{p}:{d}' for p, d in zip(pitches.split(), rhythm)) + (f' r:{rest}' if rest else '')
    vsing(V, bar, sp(bar, s), text)

VMEL = ['E4 D4 C4 D4 E4', 'F4 A4 G4 F4 D4', 'E4 G4 E4 D4 C4', 'D4 B3 D4',
        'A4 G4 E4 D4 E4', 'F4 A4 G4 F4 D4', 'C4 D4 F4 G4 A4', 'G4 E4 D4',
        'A4 G4 F4 G4 A4', 'G4 E4 C4 D4 E4', 'F4 D4 C4 D4 F4', 'E4 D4 E4']
VV1 = ['Ja-kov lights no lamp', 'yet he knows the sea', 'cop-per wire, lin-en', 'reefs by touch',
       'Ev-ery rock and shoal', 'pressed in raised black ink', 'fin-gers read the stone', 'blind but sure',
       'Lo-krum, Cav-tat, Mljet', 'nar-row chan-nels bend', 'mapped in lines of wire', 'shore to shore']
VV2 = ['Then the ju-go blows', 'black clouds swal-low light', 'lan-terns die at sea', 'stars all gone',
       'Ma-ra, young cap-tain', 'feels the hull drift wide', 'in her coat she keeps', 'Ja-kov\'s chart',
       'Fin-gers on the wire', 'reefs rise un-der skin', 'port, then star-board, slow', 'through the dark']
for Vb, words in ((V1, VV1), (V2, VV2)):
    for i in range(12):
        n = len(VMEL[i].split())
        line(Vb + i, VMEL[i], R5V if n == 5 else R3V, words[i], rest=0 if n == 5 else 6)

CMEL = ['C5 A4 G4 A4 C5', 'B4 A4 G4 A4 B4', 'C5 A4 E4 G4 A4', 'G4 E4 C4',
        'C5 A4 G4 A4 C5', 'D5 B4 A4 G4 B4', 'B4 G4 E4 G4 A4', 'A4 E4 A4']
CW = ['Maps you read by hand', 'lines you can-not see', 'cop-per guides the way', 'safe to shore',
      'Dub-rov-nik walls wait', 'blind man\'s cop-per sea', 'touch will bring her home', 'through the storm']
for Cb in (C1, C2):
    for i in range(8):
        n = len(CMEL[i].split())
        line(Cb + i, CMEL[i], R5C if n == 5 else R3C, CW[i], rest=0 if n == 5 else 4)

XMEL = ['A4 C5 D5 C5', 'B4 A4 G4', 'A4 C5 E5 D5', 'C5 G4 E4', 'F4 A4 C5 D5', 'D5 B4 G4', 'E4 G4 B4 A4', 'A4 E4 A4',
        'D5 C5 A4 F4', 'E4 G4 A4', 'A4 C5 D5 C5', 'E5 D5 C5', 'F4 A4 C5 D5', 'B4 G4 E4', 'A4 G4 F4 G4', 'B4 A4 G4']
XW = ['touch the cop-per', 'feel the reef', 'wind tears the sail', 'hold the line', 'raised ink speaks true', 'blind eyes see',
      'walls of the town', 'lamps a-glow', 'storm falls to rest', 'har-bour calm', 'she finds the quay', 'safe at last',
      'up the stone stairs', 'to his door', 'lays the chart down', 'thank you, friend']
for i in range(16):
    p = XMEL[i].split()
    s = ' '.join(f'{x}:q3' for x in p[:3]) + (f' {p[3]}:4' if len(p) == 4 else ' r:4')
    vsing(V, CLMX + i, sp(CLMX + i, s), XW[i])
vsing(V, OUTRO + 6, sp(OUTRO + 6, 'G4:4 E4:4 D4:4'), 'maps of touch')
vsing(V, OUTRO + 7, sp(OUTRO + 7, 'C4:4 A3:8'), 'home now')

# ---------------- Fretless Bass: roots/5ths on group starts, stepwise approaches; leads the Trade ----------------
ROOT = {'Am7': 'A1', 'Fmaj7': 'F1', 'C': 'C2', 'G': 'G1', 'Dm7': 'D2', 'Em7': 'E1'}
FIFTH = {'Am7': 'E2', 'Fmaj7': 'C2', 'C': 'G1', 'G': 'D2', 'Dm7': 'A1', 'Em7': 'B1'}
def nm(m): return ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'][m % 12] + str(m // 12 - 1)

def approach(b):
    """diatonic note 1-2 semitones from the next bar's root, inside this bar's safe set and >= a 4th under the guitar"""
    nxt = CH[b + 1] if b < NB else 'Am7'
    tgt = N(ROOT[nxt]); lim = lowest(CH[b]) - 5
    for d in (-1, 1, -2, 2):
        m = tgt + d
        if m % 12 in SAFE_PC[CH[b]] and m % 12 in SCALE and 28 <= m <= min(lim, 43):
            return nm(m)
    return None

APPR = 0
def bass_bar(b, vel=95):
    global APPR
    ch = CH[b]; r, f = ROOT[ch], FIFTH[ch]; ap = approach(b); met = MET(b)
    if N(f) > lowest(ch) - 5: f = r
    last = ap if ap else f
    if ap: APPR += 1
    if b == NB: s = f'{r}:12'
    elif met == '9/8a': s = f'{r}:4 {f}:4 {r}:4 {r}:2 {last}:4'
    elif met == '9/8b': s = f'{r}:6 {f}:4 {r}:4 {last}:4'
    else: s = f'{r}:4 {f}:4 {f}:2 {last}:2' if b % 2 else f'{r}:8 {r}:2 {last}:2'
    check_safe(b, [t.split(':')[0] for t in s.split()])
    play(ba, bh, b, s, vel)

for b in range(1, NB + 1):
    if TRADE <= b < CLMX and (b - TRADE) % 2 == 0:
        ch = CH[b]; r = ROOT[ch]
        lead = {'Am7': 'A1:4 C2:2 D2:2 E2:4 D2:2 C2:2 G1:2', 'Fmaj7': 'F1:4 G1:2 A1:2 C2:4 A1:2 G1:2 F1:2'}[ch]
        ap = approach(b)
        if ap: lead = ' '.join(lead.split()[:-1]) + f' {ap}:2'; APPR += 1
        check_safe(b, [t.split(':')[0] for t in lead.split()])
        play(ba, bh, b, lead, 111)
    elif b < V1:
        if b >= 5: bass_bar(b, 87)
    else:
        bass_bar(b, 103 if (C1 <= b < INTL or C2 <= b < BRG or CLMX <= b < OUTRO) else 95)

# ---------------- Drums: metre-aware brushes-to-full kit with many distinct bars ----------------
DR = Drums(Q); dh = make_dh(DR)
def drum_bar(b):
    b0 = BS(b); met = MET(b); k = (b * 7) % 5
    if b == NB:
        dh(b0, [K_, CRASH], 103); return
    if b < 5:
        if b % 2 == 0: dh(b0 + 8 * S, RIDE, 55)
        return
    groups = gpcore.BARS[b - 1]['groups']; starts = [sum(groups[:i]) for i in range(len(groups))]
    loud = C1 <= b < INTL or C2 <= b < BRG or CLMX <= b < OUTRO or TRADE <= b < CLMX
    cym = RIDE if loud else HAT
    for i, s0 in enumerate(starts):
        dh(b0 + s0 * S, cym, (95 if i == 0 else 79) if loud else (79 if i == 0 else 63))
        if groups[i] == 6 and (k + i) % 2 == 0: dh(b0 + (s0 + 2) * S, cym, 55)
        if groups[i] == 6 and (k + i) % 2 == 1: dh(b0 + (s0 + 4) * S, cym, 55)
    dh(b0, K_, 111 if loud else 87)
    if met == '9/8a':
        dh(b0 + 12 * S, SN if loud else SS, 103)
        if k in (1, 3): dh(b0 + 8 * S, K_, 87)
        if k == 2: dh(b0 + 6 * S, SS, 55)
        if k == 4: dh(b0 + 16 * S, K_, 79)
    elif met == '9/8b':
        dh(b0 + 6 * S, SN, 111); dh(b0 + 14 * S, SN, 103)
        if k % 2: dh(b0 + 10 * S, K_, 95)
        else: dh(b0 + 4 * S, K_, 87)
        if k == 3: dh(b0 + 17 * S, SN, 55)
    else:
        dh(b0 + 8 * S, SN if loud else SS, 103)
        if k in (0, 2): dh(b0 + 4 * S, K_, 87)
        if k == 4: dh(b0 + 6 * S, K_, 79)
        if loud and k in (1, 3):
            for kk in range(3): dh(b0 + kk * 280, OHAT, 63)
    k2 = (b * 3) % 7
    if k2 < 5 and b >= V1 and met != '3/4':
        dh(b0 + (2 * k2 + 1) * S, SN, 47)              # wandering ghost-snare (Lizzio-style dynamics)
    if b in (V1, C1, INTL, V2, C2, BRG, TRADE, CLMX, OUTRO, CLMX + 8):
        dh(b0, CRASH, 119)
    if b + 1 in (C1, INTL, V2, C2, BRG, TRADE, CLMX, OUTRO, CLMX + 8):
        L = LEN(b)
        for i, g in enumerate((T1, T2, T3)): dh(b0 + (L - 3 + i) * S, g, 95 + 8 * i)
for b in range(1, NB + 1): drum_bar(b)
DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'The Paper Cartographer of Dubrovnik', TEMPO,
      [(ac, 25, 0, False, 0), (pn, 0, 1, False, 0), (st, 48, 2, False, 0),
       (ba, 35, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2, 3], drum_track=6, vocal=True))
print('BUILT OK:', SEC, 'syllables=', V.count, 'bass approaches=', APPR, '4v9 accents (bar, eighth):', OST_BRG[:9], '4v6:', OST_CLX[:6])
