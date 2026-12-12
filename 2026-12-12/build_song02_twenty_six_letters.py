"""Song 02 (2026-12-12): 'Twenty-Six Letters' - pop rock storytelling ballad in 12/8 (compound quadruple).
B major (B C# D# E F# G# A#). Quarter = 108 (dotted-quarter pulse 72); 12/8 throughout, 54 bars = 3:00.0.
Acoustic in standard with capo 4 (open G, C, D, Em, Am, Bm7 shapes sound B, E, F#, G#m, C#m, D#m7; track.offset = 4);
electric (overdrive) in standard; 4-string standard bass; piano; vocal.
Story: Ivo signed his name with an X for seventy years on the fishing boats while Maria read him the news; after she dies
he finds a box of her letters tied with fishing line that he cannot read, and at eighty he goes to the night school with
the kids, letter by letter, until he can read her last one: 'I knew that you would learn to read me on your own'.
Rhythm (docs): verses = 12/8 arpeggios (RRG L16; Understanding Meter: compound quadruple, pulses split in 3);
pre-chorus = strums on every other eighth = 'quarter-note triplets' against the dotted-quarter pulse (Slow Triplets, 3:2);
chorus = long-short strum (quarter + eighth per pulse: '1 . a'), backbeat on 2 and 4; bridge = hits on every 4th eighth =
'half-note triplets' (Slow Triplets, 3:4 polyrhythm) while the hats keep the 12 eighths.
Engine: gpcore sixteenth slots (12/8 bar = 24 slots, eighth = 2 slots, pulse = 6 slots)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write

TEMPO = 108
SCALE = [11, 1, 3, 4, 6, 8, 10]                 # B C# D# E F# G# A#
STD = [64, 59, 55, 50, 45, 40]
BASS = [43, 38, 33, 28]
CAPO = 4
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '02_Twenty-Six_Letters_pop-rock_B-major_12-8_capo4.gp5')
M = '12/8'
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n, M) // 24 + 1
sec('Intro (the box of letters)', 2)            # 1
sec('Verse 1 (an X for a name)', 8)             # 3
sec('Pre-chorus 1 (A is for the anchor)', 4)    # 11
sec('Chorus 1', 8)                              # 15
sec('Verse 2 (night school)', 8)                # 23
sec('Pre-chorus 2 (M is for Maria)', 4)         # 31
sec('Chorus 2', 8)                              # 35
sec('Bridge (her last letter, 3 against 4)', 4) # 43
sec('Final chorus', 6)                          # 47
sec('Outro', 2)                                 # 53
NB = len(gpcore.BARS); assert NB == 54
INTRO, V1, P1, C1, V2, P2, C2, BR, CF, OUT_ = SEC.values()
def bs(bar): return gpcore.BARS[bar - 1]['start']

ac = TrackBuilder(STD, 'Acoustic Guitar (capo 4)')
el = TrackBuilder(STD, 'Electric Guitar')
pn = TrackBuilder([76, 69, 62, 55, 48, 41], 'Piano')
ba = TrackBuilder(BASS, 'Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
V = Voice(vo, Hand(vo, 0, 14, 4))
ph = Hand(pn, 0, 20, 5); bh = Hand(ba, 0, 9, 2)

# acoustic shapes, frets relative to the capo (high -> low); comment = sounding chord
AS = {'B': ac.shape([3, 3, 0, 0, 2, 3]),          # G shape  -> B
      'E': ac.shape([0, 1, 0, 2, 3, 'x']),        # C shape  -> E
      'Eadd9': ac.shape([3, 3, 0, 2, 3, 'x']),    # Cadd9    -> Eadd9
      'F#': ac.shape([2, 3, 2, 0, 'x', 'x']),     # D shape  -> F#
      'F#sus4': ac.shape([3, 3, 2, 0, 'x', 'x']), # Dsus4    -> F#sus4
      'G#m': ac.shape([0, 0, 0, 2, 2, 0]),        # Em shape -> G#m
      'C#m': ac.shape([0, 1, 2, 2, 0, 'x']),      # Am shape -> C#m
      'D#m7': ac.shape([2, 0, 2, 0, 2, 'x'])}     # Bm7      -> D#m7
ES = {'B': el.shape([7, 7, 8, 9, 'x', 'x']),      # B: F#4 D#4 B3 F#3? (top four strings, 7th-position triad)
      'E': el.shape([7, 9, 9, 9, 'x', 'x']),      # E: B4 G#4 E4 B3
      'Eadd9': el.shape([7, 7, 9, 9, 'x', 'x']),
      'F#': el.shape([9, 11, 11, 11, 'x', 'x']),  # F#: C#5 A#4 F#4 C#4
      'F#sus4': el.shape([9, 12, 11, 11, 'x', 'x']),
      'G#m': el.shape([11, 12, 13, 'x', 'x', 'x']),   # D#5 B4 G#4
      'C#m': el.shape([9, 9, 9, 'x', 'x', 'x']),      # C#5 G#4 E4
      'D#m7': el.shape([11, 11, 11, 'x', 'x', 'x'])}  # D#5 A#4 F#4
ROOT = {'B': 'B1', 'E': 'E1', 'Eadd9': 'E1', 'F#': 'F#1', 'F#sus4': 'F#1', 'G#m': 'G#1', 'C#m': 'C#2', 'D#m7': 'D#2'}
FIFTH = {'B': 'F#1', 'E': 'B1', 'Eadd9': 'B1', 'F#': 'C#2', 'F#sus4': 'C#2', 'G#m': 'D#2', 'C#m': 'G#1', 'D#m7': 'A#1'}
HSYM = {'B': 'B', 'E': 'E', 'Eadd9': 'Eadd9', 'F#': 'F#', 'F#sus4': 'F#sus4', 'G#m': 'G#m', 'C#m': 'C#m', 'D#m7': 'D#m7'}
H = {}
def setH(b0, lst):
    """lst: one entry per bar: chord name or list of (slot, chord)"""
    for k, x in enumerate(lst):
        H[b0 + k] = [(0, x)] if isinstance(x, str) else x

# ---------------- acoustic patterns ----------------
def arp(bar, ch, vel=79, half=None):
    """12/8 arpeggio: thumb on the root string at pulses 1 and 3 (alternate bass at 3), fingers on strings 3-2-1-2-3"""
    sh = sorted(AS[ch], key=lambda x: -x[0]); root = sh[0]; alt = sh[1]
    top = {s_: (s_, f, t) for s_, f, t in AS[ch]}
    order = [root, top.get(3), top.get(2), top.get(1), top.get(2), top.get(3), alt, top.get(3), top.get(2), top.get(1), top.get(2), top.get(3)]
    for i, n in enumerate(order):
        if n is None: continue
        ac.put(bs(bar) + 2 * i, 2, [n], vel + (16 if i in (0, 6) else 0), ring=True)
def strum_ls(bar, chords, vel=111):
    """chorus long-short strum: per pulse a quarter (down) + eighth (up, top strings, quieter)"""
    for pl in range(4):
        ch = chords[pl] if isinstance(chords, list) else chords
        p = bs(bar) + 6 * pl
        e = ac.put(p, 4, AS[ch], vel if pl % 2 == 0 else vel - 16, stroke='down')
        if pl == 0 or (isinstance(chords, list) and chords[pl] != chords[pl - 1]): e['text'] = HSYM[ch]
        ac.put(p + 4, 2, [n for n in AS[ch] if n[0] <= 3], 63, stroke='up')
def strum_hemi(bar, chords, vel=(111, 79)):
    """every other eighth = six strums against four pulses (quarter-note triplets of the doc, 3:2)"""
    for k in range(6):
        ch = chords[k // 3] if isinstance(chords, list) else chords
        e = ac.put(bs(bar) + 4 * k, 4, AS[ch], vel[0] if k % 3 == 0 else vel[1], accent=k % 3 == 0)
        if k == 0: e['text'] = HSYM[ch]

# ---------------- theme (piano / lead): the rhythm of 'Twen-ty six let-ters' ----------------
THEME = [(0, 4, 'B4'), (4, 2, 'G#4'), (6, 6, 'B4'), (12, 4, 'C#5'), (16, 8, 'B4')]
def pline(bar, toks, vel=95, hand=ph, tb=pn, **kw):
    for p, ln, m in toks: tb.put(bs(bar) + p, ln, [hand(m)], vel, **kw)
def sing(bar, toks, text): V.sing([(bs(bar) + p, ln, m) for p, ln, m in toks], text)

# ================= Intro =================
setH(INTRO, ['B', 'Eadd9'])
arp(INTRO, 'B'); arp(INTRO + 1, 'Eadd9')
pline(INTRO, THEME); pline(INTRO + 1, [(0, 4, 'G#4'), (4, 2, 'F#4'), (6, 18, 'E4')])

# ================= Verses =================
VCH = ['B', 'E', 'G#m', [(0, 'F#sus4'), (12, 'F#')], 'B', 'E', [(0, 'G#m'), (12, 'E')], 'F#']
VA = [(6, 2, 'F#4'), (8, 2, 'F#4'), (10, 2, 'D#4'), (12, 4, 'F#4'), (16, 2, 'G#4'), (18, 6, 'F#4'), (24, 12, 'E4')]
VB = [(6, 4, 'D#4'), (10, 2, 'D#4'), (12, 2, 'F#4'), (14, 2, 'G#4'), (16, 2, 'A#4'), (18, 6, 'B4'), (24, 12, 'F#4')]
VC = [(6, 2, 'F#4'), (8, 2, 'F#4'), (10, 2, 'D#4'), (12, 4, 'F#4'), (16, 2, 'G#4'), (18, 6, 'B4'), (24, 12, 'G#4')]
VD = [(6, 4, 'D#4'), (10, 2, 'E4'), (12, 2, 'F#4'), (14, 2, 'G#4'), (16, 2, 'F#4'), (18, 6, 'E4'), (24, 12, 'C#4')]
def verse(b0, lines, band):
    setH(b0, VCH)
    for k in range(8):
        ch = VCH[k] if isinstance(VCH[k], str) else VCH[k][0][1]
        if isinstance(VCH[k], list):
            arp(b0 + k, VCH[k][0][1], vel=79 if not band else 79)
            # second half: re-voice on the new chord (fingers only)
            ac.ev = [e for e in ac.ev if not (bs(b0 + k) + 12 <= e['start'] < bs(b0 + k) + 24)]
            sh = sorted(AS[VCH[k][1][1]], key=lambda x: -x[0])
            top = {s_: (s_, f, t) for s_, f, t in AS[VCH[k][1][1]]}
            for i, n in enumerate([sh[0], top.get(3), top.get(2), top.get(1), top.get(2), top.get(3)]):
                if n: ac.put(bs(b0 + k) + 12 + 2 * i, 2, [n], 95 if i == 0 else 79, ring=True)
        else:
            arp(b0 + k, ch)
    for k, (tok, txt) in enumerate(zip([VA, VB, VC, VD], lines)): sing(b0 + 2 * k, tok, txt)
    # piano answers the voice with the theme's head in the gaps (second half of each phrase's 2nd bar)
    for k in (1, 3, 5):
        top = {1: [(12, 4, 'B4'), (16, 2, 'G#4'), (18, 6, 'B4')], 3: [(12, 4, 'C#5'), (16, 2, 'A#4'), (18, 6, 'F#4')],
               5: [(12, 4, 'B4'), (16, 2, 'G#4'), (18, 6, 'E4')]}[k]
        pline(b0 + k, top, vel=79)
    # bass: long-short (root on pulse 1 held, 5th on pulse 4 as the 'short'), from bar 5 of verse 1 / all of verse 2
    for k in range(8 if band else 4):
        bar = b0 + k + (0 if band else 4)
        row = H[bar]
        r = row[0][1]
        if len(row) == 1:
            ba.put(bs(bar), 18, [bh(ROOT[r])], 95)
            ba.put(bs(bar) + 18, 4, [bh(FIFTH[r])], 79)
            ba.put(bs(bar) + 22, 2, [bh(ROOT[r])], 79)
        else:
            ba.put(bs(bar), 12, [bh(ROOT[r])], 95); ba.put(bs(bar) + 12, 12, [bh(ROOT[row[1][1]])], 95)
verse(V1, ['I-vo signed his name with X', 'sev-en-ty years on the boats', 'Ma-ri-a read him the news', 'ev-ery morn-ing, ev-ery storm'], False)
verse(V2, ['When she died he found a box', 'let-ters tied with fish-ing line', 'eigh-ty years and still he went', 'to the night school with the kids'], True)

# ================= Pre-choruses: hemiola strums (quarter-note triplets against the pulse) =================
PCH = ['C#m', 'D#m7', 'E', 'F#']
PA = [(0, 4, 'G#4'), (4, 4, 'G#4'), (8, 4, 'E4'), (12, 4, 'G#4'), (16, 4, 'C#5'), (20, 4, 'B4')]
PB = [(0, 4, 'B4'), (4, 4, 'B4'), (8, 4, 'G#4'), (12, 4, 'B4'), (16, 20, 'C#5')]
def pre(b0, l1, l2, lvl):
    setH(b0, PCH)
    for k, ch in enumerate(PCH):
        strum_hemi(b0 + k, ch, vel=(95 + 16 * (k >= 2), 79))
        # bass on the hemiola too: root on strums 1 and 4, 5th on strum 3 and 6
        for j, nm in enumerate([ROOT[ch], None, FIFTH[ch], ROOT[ch], None, FIFTH[ch]]):
            if nm: ba.put(bs(b0 + k) + 4 * j, 4, [bh(nm)], 95 if j % 3 == 0 else 79)
    sing(b0, PA, l1); sing(b0 + 2, PB, l2)
    pline(b0 + 1, [(0, 8, 'D#5'), (8, 8, 'C#5'), (16, 8, 'A#4')], vel=63)
    pline(b0 + 3, [(0, 8, 'A#4'), (8, 8, 'C#5'), (16, 8, 'F#5')], vel=79)
    if lvl:
        for k, ch in enumerate(PCH):
            for j in range(6):
                if j % 3 == 0: el.put(bs(b0 + k) + 4 * j, 12, ES[ch], 79, ring=True)
pre(P1, 'A is for the an-chor', 'B is for the boat', False)
pre(P2, 'M is for Ma-ri-a', 'Y is for the years', True)

# ================= Choruses =================
CCH = ['E', 'F#', 'G#m', 'B', 'E', 'F#', 'C#m', [(0, 'F#sus4'), (12, 'F#')]]
P8 = [(0, 4, 'B4'), (4, 2, 'G#4'), (6, 6, 'B4'), (12, 4, 'C#5'), (16, 2, 'B4'), (18, 4, 'G#4'), (22, 2, 'F#4'), (24, 16, 'A#4')]
P7 = [(0, 4, 'D#5'), (4, 2, 'C#5'), (6, 6, 'B4'), (12, 4, 'D#5'), (16, 2, 'C#5'), (18, 6, 'B4'), (24, 16, 'B4')]
P8b = P8[:7] + [(24, 16, 'C#5')]
P7b = [(0, 4, 'C#5'), (4, 2, 'B4'), (6, 6, 'G#4'), (12, 4, 'E4'), (16, 2, 'F#4'), (18, 6, 'G#4'), (24, 12, 'F#4')]
APPR = []
def chorus(b0, lines, chords=CCH, n=8, last=False):
    setH(b0, chords[:n])
    for k in range(n):
        c = chords[k]
        if isinstance(c, str): strum_ls(b0 + k, c)
        else: strum_ls(b0 + k, [c[0][1], c[0][1], c[1][1], c[1][1]])
        cn = c if isinstance(c, str) else c[0][1]
        # electric: ringing chord on pulse 1, push on the 'a' of pulse 3 into pulse 4 (dotted half + quarter-eighth)
        el.put(bs(b0 + k), 16 if isinstance(c, str) else 12, ES[cn], 111, ring=True)
        c2 = cn if isinstance(c, str) else c[1][1]
        el.put(bs(b0 + k) + 16, 2, [x for x in ES[c2] if x[0] <= 3], 79, stacc=True)
        el.put(bs(b0 + k) + 18, 6, ES[c2], 111, ring=True)
        # bass long-short locked to the kick: root (pulse 1, held), root (pulse 3), push on the last eighth into the next bar
        row = H[b0 + k]
        r1 = row[0][1]; r2 = row[-1][1]
        ba.put(bs(b0 + k), 10, [bh(ROOT[r1])], 111)
        ba.put(bs(b0 + k) + 12, 6, [bh(ROOT[r2])], 111)
        ba.put(bs(b0 + k) + 18, 4, [bh(FIFTH[r2])], 95)
        APPR.append((b0 + k, r2))
    lns = [P8, P7, P8b, P7b] if not last else [P8, P7, P7b]
    for j, (tok, txt) in enumerate(zip(lns, lines)):
        sing(b0 + 2 * j, tok, txt)
chorus(C1, ['Twen-ty six let-ters, eigh-ty years', 'ev-ery one leads back to you', 'Twen-ty six let-ters, A to Z', 'spell-ing what you al-ways knew'])
chorus(C2, ['Twen-ty six let-ters, one by one', 'chalk dust on his sail-or hands', 'Twen-ty six let-ters, A to Z', 'lead-ing back to where you stand'])

# ================= Bridge: 3 against 4 (hits on every 4th eighth = half-note triplets) =================
BCH = ['G#m', 'E', 'B', 'F#']
setH(BR, BCH)
for k, ch in enumerate(BCH):
    for j in range(3):
        p = bs(BR + k) + 8 * j
        e = ac.put(p, 8, AS[ch], 95 if j == 0 else 79, ring=True)
        if j == 0: e['text'] = HSYM[ch]
        ba.put(p, 8, [bh(ROOT[ch] if j != 1 else FIFTH[ch])], 95)
    pline(BR + k, [(0, 24, {'G#m': 'D#4', 'E': 'B3', 'B': 'D#4', 'F#': 'C#4'}[ch])], vel=63)
sing(BR, [(0, 8, 'D#5'), (8, 8, 'B4'), (16, 8, 'G#4'), (24, 8, 'B4'), (32, 8, 'G#4'), (40, 8, 'E4')], 'I knew that you would learn')
sing(BR + 2, [(0, 8, 'F#4'), (8, 8, 'B4'), (16, 8, 'D#5'), (24, 8, 'C#5'), (32, 8, 'A#4'), (40, 8, 'C#5')], 'to read me on your own')

# ================= Final chorus (6 bars) + outro =================
FCH = ['E', 'F#', 'G#m', 'B', [(0, 'E'), (12, 'F#')], 'B']
chorus(CF, ['Twen-ty six let-ters, eigh-ty years', 'ev-ery one leads back to you', 'now I read them all to you'], FCH, 6, last=True)
# end the last sung line on the tonic: re-pitch the final note of P7b to B4 (placed in bar 52 over B)
vo.ev[-1]['notes'] = [V.hand('B4')]
pline(CF + 4, [(12, 4, 'C#5'), (16, 2, 'A#4'), (18, 6, 'F#4')], vel=79)
pline(CF + 5, THEME, vel=95)
setH(OUT_, ['Eadd9', 'B'])
arp(OUT_, 'Eadd9', vel=63)
ac.put(bs(OUT_ + 1), 24, AS['B'], 79, ring=True, text='B')
pline(OUT_, [(0, 4, 'G#4'), (4, 2, 'F#4'), (6, 18, 'E4')], vel=79)
pline(OUT_ + 1, [(0, 24, 'D#4')], vel=63)
ba.put(bs(OUT_), 24, [bh('E1')], 79); ba.put(bs(OUT_ + 1), 24, [bh('B1')], 79)

# ---------------- drums (12/8: eighth hats, kick 1 & 3, snare/side-stick 2 & 4) ----------------
K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3 = 36, 38, 37, 42, 46, 51, 49, 48, 45, 41
DR = Drums(2)
def dh(p, g, v): DR.hit(p, g, v)
def groove(bar, cym=HAT, snare=SN, kick=(0, 12), crash=False, ghost=True, fill=False):
    b0 = bs(bar)
    for i in range(12):
        dh(b0 + 2 * i, cym, 95 if i % 3 == 0 else (63 if ghost else 47))
    for k in kick: dh(b0 + k, K_, 111)
    for p in (6, 18): dh(b0 + p, snare, 111 if snare == SN else 79)
    if crash: dh(b0, CRASH, 127)
    if fill:
        for i, g in enumerate([SN, SN, T1, T1, T2, T3]): dh(b0 + 12 + 2 * i, g, 95 + 16 * (i >= 3))
for k in range(4, 8): groove(V1 + k, cym=HAT, snare=SS, kick=(0,) if k % 2 == 0 else (0, 16), ghost=False)
for k in range(4):
    b0 = bs(P1 + k)
    for j in range(6): dh(b0 + 4 * j, T3 if j % 3 else K_, 63 + 16 * k if j % 3 else 95)
    if k == 3:
        for i in range(6): dh(b0 + 12 + 2 * i, SN, 79 + 8 * i)
for base, n in ((C1, 8), (C2, 8), (CF, 6)):
    for k in range(n): groove(base + k, cym=RIDE if base != C1 else HAT, kick=(0, 10, 12) if k % 2 else (0, 12), crash=(k % 4 == 0), fill=(k == n - 1 and base != CF))
for k in range(8): groove(V2 + k, cym=HAT, snare=SS, kick=(0, 12) if k % 2 == 0 else (0, 10, 12), crash=(k == 0), fill=(k == 7))
for k in range(4):
    b0 = bs(P2 + k)
    for j in range(6): dh(b0 + 4 * j, T2 if j % 3 else K_, 79 + 16 * (k >= 2) if j % 3 else 111)
    for i in range(12): dh(b0 + 2 * i, HAT, 63)
    if k == 3:
        for i in range(6): dh(b0 + 12 + 2 * i, SN, 79 + 8 * i)
for k in range(4):            # bridge: toms on the 3 half-note-triplet hits, hats keep the 12 eighths quietly
    b0 = bs(BR + k)
    for j in range(3): dh(b0 + 8 * j, [T3, K_] if j == 0 else T3, 95)
    for i in range(12): dh(b0 + 2 * i, HAT, 47 if i % 3 else 63)
    if k == 3:
        for i in range(4): dh(b0 + 16 + 2 * i, SN, 95 + 8 * i)
dh(bs(CF + 5) + 12, OHAT, 79)
dh(bs(OUT_ + 1), [K_, CRASH], 111)

# ---------------- bass approach notes on the last eighth of chorus bars (into the next bar's root) ----------------
from theory import chord_pcs
for bar, r2 in APPR:
    if bar + 1 > NB: continue
    nxt = N(ROOT[H[bar + 1][0][1]]); cur = N(FIFTH[r2])
    if nxt % 12 == N(ROOT[r2]) % 12: continue
    pcs = chord_pcs(HSYM[r2])
    voice_now = [N(0)] if False else [e['notes'] for e in vo.ev if e['start'] <= bs(bar) + 22 < e['start'] + e['length']]
    vp = [STD[s_ - 1] + f for nts in voice_now for s_, f, t in nts]
    for d in (-1, 1, -2, 2):
        cand = nxt + d
        if cand % 12 not in SCALE or cand < 28: continue
        if any((cand - x) % 12 in (1, 11) for x in pcs) or any((cand - x) % 12 in (1, 11) for x in vp): continue
        ba.ev = [e for e in ba.ev if not (e['start'] == bs(bar) + 18)]
        ba.put(bs(bar) + 18, 4, [bh(FIFTH[r2])], 95)
        ba.put(bs(bar) + 22, 2, [bh(cand)], 95)
        break

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor, mix=False)
write(OUT, 'Twenty-Six Letters', TEMPO,
      [(ac, 25, 0, False, CAPO), (el, 29, 1, False, 0), (pn, 0, 2, False, 0), (ba, 33, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()), mix=False,
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2], drum_track=6, vocal=True, beat_slots=6))
print(SEC, 'syllables', V.count)
