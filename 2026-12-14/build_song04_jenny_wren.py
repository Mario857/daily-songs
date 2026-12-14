"""Song 04 (2026-12-14): 'The Jenny Wren' - sea-shanty storytelling folk-rock, 99 BPM (quarter), 6/8 verses + 4/4 'haul' choruses, 2:59.4.
A Dorian (A B C D E F# G; the F# is the Dorian 6th, D major as the IV; chords Am | G | D | Em). Guitar in DOUBLE DROP D (D A D G B D, low to high):
every open string belongs to A Dorian; G/D = all open. Eighth note constant between metres (Understanding Meter): 6/8 = compound double (two pulses of three eighths),
4/4 haul chorus = simple quadruple stomped as 3+3+2 EIGHTHS (dotted quarter, dotted quarter, quarter: the 'tresillo' cell), so the compound pulse survives inside the simple bar.
Story: the schooner Jenny Wren leaves harbour with sixty tons of salt; a storm; the main-sail block lets go and the sail fouls the rigging; Tam, the 14-year-old cabin boy,
climbs the mast with his father's knife and cuts it free; dawn, Salt Head light, the captain takes off his cap to him; years later Tam tells the story in the harbour bar.
Plain sixteenth-slot engine (gpcore, 6/8 bar = 12 slots grouped 6+6, 4/4 = 16)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from voicing import chord_notes
from day09kit import N, Hand, Drums, Voice, write

TEMPO = 99
SCALE = [9, 11, 0, 2, 4, 6, 7]                       # A B C D E F# G
GTR = [62, 59, 55, 50, 45, 38]                       # double drop D (high -> low)
BASSN = [43, 38, 33, 26]                             # drop-D bass
HIGH = [76, 69, 62, 55, 48, 41]
FID = [76, 69, 62, 55]
STD = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '04_The_Jenny_Wren_sea-shanty_A-dorian_6-8_4-4_double-drop-D.gp5')
reset(); SEC = {}
def sec(name, n, meter='6/8'):
    SEC[name] = len(gpcore.BARS) + 1
    bars(name, [meter] * n)
sec('Intro: leaving harbour (fiddle theme)', 8)
sec('Verse 1: sixty tons of salt', 12)
sec('Chorus 1: heave and haul (4/4 stomp)', 8, '4/4')
sec('Verse 2: the storm', 12)
sec('Chorus 2', 8, '4/4')
sec('Bridge: the mast (polymeter, 4 eighths against 6/8)', 8)
sec('Verse 3: Salt Head light', 12)
sec('Final chorus x2', 16, '4/4')
sec('Outro', 4)
NB = len(gpcore.BARS)
def bs(bar): return gpcore.BARS[bar - 1]['start']
def bl(bar): return gpcore.BARS[bar - 1]['len']
INTRO, V1, C1, V2, C2, BRG, V3, CF, OUTRO = SEC.values()

ac = TrackBuilder(GTR, 'Acoustic Guitar (double drop D)')
fd = TrackBuilder(FID, 'Fiddle')
acc = TrackBuilder(HIGH, 'Accordion')
ba = TrackBuilder(BASSN, 'Bass (acoustic, drop D)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums (stomp)')
bh = Hand(ba, 0, 12, 3); fh = Hand(fd, 0, 14, 5)
V = Voice(vo, Hand(vo, 0, 14, 4))

SHP = {'Am': [2, 1, 2, 2, 0, 'x'], 'G': [0, 0, 0, 0, 'x', 0], 'D': [4, 'x', 'x', 0, 0, 0], 'Em': [2, 0, 0, 2, 2, 'x']}
AS = {k: ac.shape(v) for k, v in SHP.items()}
SYM = {'Am': 'Am', 'G': 'G', 'D': 'D', 'Em': 'Em'}
ROOT = {'Am': 'A1', 'G': 'G1', 'D': 'D1', 'Em': 'E1'}
FIFTH = {'Am': 'E2', 'G': 'D1', 'D': 'A1', 'Em': 'B1'}
H, CH = {}, {}
def setc(b0, lst):
    for k, c in enumerate(lst): CH[b0 + k] = c; H[b0 + k] = [(0, SYM[c])]
VCH = ['Am', 'G', 'Am', 'G', 'Am', 'G', 'Am', 'D', 'Am', 'G', 'Em', 'Am']
CCH = ['Am', 'G', 'Am', 'D', 'Am', 'G', 'Em', 'Am']
setc(INTRO, ['Am', 'G', 'Am', 'D'] * 2); setc(V1, VCH); setc(C1, CCH); setc(V2, VCH); setc(C2, CCH)
setc(BRG, ['Am', 'Am', 'G', 'G', 'Em', 'Em', 'Am', 'D']); setc(V3, VCH); setc(CF, CCH * 2); setc(OUTRO, ['Am', 'G', 'Am', 'Am'])
assert all(b in CH for b in range(1, NB + 1))

def g_put(bar, p, n, notes, vel, **kw):
    e = ac.put(bs(bar) + p, n, notes, vel, **kw); return e
def pick6(bar, vel=79):
    """6/8 fingerpicking: low note on each dotted-quarter pulse, chord tones climbing between (long-short pulse feel); index pattern 0 2 4 | 1 3 2"""
    L = sorted(AS[CH[bar]], key=lambda x: -x[0]); n = len(L)
    for p, ix in zip((0, 2, 4, 6, 8, 10), (0, 2, 4, 1, 3, 2)):
        e = g_put(bar, p, 2, [L[min(ix, n - 1)]], vel + (16 if p in (0, 6) else 0), ring=True)
        if p == 0: e['text'] = SYM[CH[bar]]
def strum6(bar, vel=95, style='a'):
    sh = sorted(AS[CH[bar]], key=lambda x: x[0])
    for gi, g in enumerate((0, 6)):
        if style == 'a':
            e = g_put(bar, g, 4, sh, vel if g == 0 else vel - 16, ring=True); g_put(bar, g + 4, 2, sh[:3], 63, ring=True)
        else:
            e = g_put(bar, g, 2, sh, vel if g == 0 else vel - 16, ring=True); g_put(bar, g + 2, 2, sh[:3], 63); g_put(bar, g + 4, 2, sh[:3], 79, ring=True)
        if g == 0: e['text'] = SYM[CH[bar]]
def stomp(bar, vel=111, variant=0):
    """4/4: 3+3+2 eighths = slots 0, 6, 12"""
    sh = sorted(AS[CH[bar]], key=lambda x: x[0])
    pts = [(0, 6, vel), (6, 6, vel - 16), (12, 4, vel)]
    for i, (p, n, v) in enumerate(pts):
        e = g_put(bar, p, n if variant == 0 else (n - 2), sh, v, ring=True, accent=(i != 1))
        if variant == 1: g_put(bar, p + n - 2, 2, sh[:3], 47)
        if p == 0: e['text'] = SYM[CH[bar]]

# ---------------- guitar plan ----------------
for k in range(8): pick6(INTRO + k, vel=63 if k < 4 else 79)
for b0, st in ((V1, 'a'), (V2, 'a'), (V3, 'a')):
    for k in range(12):
        if b0 == V1 and k < 4: pick6(b0 + k, vel=79)
        elif b0 == V3 and k >= 8: pick6(b0 + k, vel=63)
        else: strum6(b0 + k, vel=95, style='a' if k % 4 != 3 else 'b')
for b0 in (C1, C2, CF):
    for k in range(8 if b0 != CF else 16): stomp(b0 + k, variant=(k % 4 == 3))
for k in range(8):
    sh = sorted(AS[CH[BRG + k]], key=lambda x: x[0])
    for i in range(6):
        g_put(BRG + k, 2 * i, 2, sh[:4], 95 if i % 3 == 0 else 63, stacc=(i % 3 != 0))
for k in range(3): pick6(OUTRO + k, vel=63)
g_put(OUTRO + 3, 0, 12, sorted(AS['Am'], key=lambda x: x[0]), 79, ring=True)

# ---------------- fiddle theme ----------------
TH = [[(0, 2, 'A4'), (2, 2, 'C5'), (4, 2, 'E5'), (6, 4, 'D5'), (10, 2, 'C5')], [(0, 4, 'A4'), (4, 2, 'G4'), (6, 6, 'A4')],
      [(0, 2, 'A4'), (2, 2, 'C5'), (4, 2, 'E5'), (6, 2, 'F#5'), (8, 2, 'E5'), (10, 2, 'D5')], [(0, 6, 'C5'), (6, 6, 'A4')]]
def theme(b0, vel=95):
    for k in range(4):
        for p, ln, m in TH[k]: fd.put(bs(b0 + k) + p, ln, [fh(m)], vel)
theme(INTRO, 79); theme(INTRO + 4, 95)
for b0 in (V2, V3):           # fiddle answers at the end of each pair of lines
    for k in (1, 3, 5, 7, 9):
        if b0 == V3 and k > 7: continue
        pass
FILL = {'Am': [(6, 2, 'E5'), (8, 2, 'D5'), (10, 2, 'C5')], 'G': [(6, 2, 'D5'), (8, 2, 'B4'), (10, 2, 'G4')], 'D': [(6, 2, 'F#5'), (8, 2, 'A5'), (10, 2, 'F#5')], 'Em': [(6, 2, 'G4'), (8, 2, 'B4'), (10, 2, 'E5')]}
for b0 in (V2, V3):
    for k in range(1, 12, 2):
        if b0 == V3 and k >= 9: continue
        for p, ln, m in FILL[CH[b0 + k]]: fd.put(bs(b0 + k) + p, ln, [fh(m)], 63)
# chorus: fiddle harmony above the stomp, long notes
CF_NOTES = {'Am': 'C5', 'G': 'D5', 'D': 'A4', 'Em': 'B4'}
for b0, n in ((C1, 8), (C2, 8), (CF, 16)):
    for k in range(n):
        if b0 == C1 and k < 4: continue
        fd.put(bs(b0 + k), 16, [fh(CF_NOTES[CH[b0 + k]])], 63 if b0 == C1 else 79, ring=True)
# bridge: 4-eighth figure against 6/8 (polymeter), notes A E D A safe against Am/G/Em/D
FIG = ['A4', 'E5', 'D5', 'A4']
t0 = bs(BRG); t1 = bs(BRG + 8); i = 0
while t0 + 2 * i < t1:
    fd.put(t0 + 2 * i, 2, [fh(FIG[i % 4])], 95 if i % 4 == 0 else 63)
    i += 1
for p, ln, m in TH[0] + [(12 + 0, 0, '')][:0]: pass
theme(OUTRO, 79)

# ---------------- accordion ----------------
APAD = {'Am': ['E4', 'A4', 'C5'], 'G': ['D4', 'G4', 'B4'], 'D': ['D4', 'F#4', 'A4'], 'Em': ['E4', 'G4', 'B4']}
for b0, n in ((C1, 8), (C2, 8), (CF, 16)):
    for k in range(n):
        if b0 == C1 and k < 4: continue
        acc.put(bs(b0 + k), 16, chord_notes(acc, APAD[CH[b0 + k]]), 63 if b0 == C1 else 79)
for k in range(8):
    nm = APAD[CH[BRG + k]]
    acc.put(bs(BRG + k), 12, chord_notes(acc, [nm[0], nm[2]]), 47)
for b0 in (V2, V3):
    for k in range(0, 12, 2):
        if b0 == V3 and k >= 8: continue
        acc.put(bs(b0 + k), 24, chord_notes(acc, ['A3', 'E4']) if CH[b0 + k] == 'Am' else chord_notes(acc, APAD[CH[b0 + k]][:2]), 47)

# ---------------- voice ----------------
def rh(r, notes): return [(s, l, m) for (s, l), m in zip(r, notes)]
def sing(bar, toks, text): V.sing([(bs(bar) + p, ln, m) for p, ln, m in toks], text)
SR8 = [(0, 2), (2, 2), (4, 2), (6, 4), (10, 2), (12, 2), (14, 2), (16, 8)]
SR9 = [(0, 2), (2, 2), (4, 2), (6, 2), (8, 2), (10, 2), (12, 2), (14, 2), (16, 8)]
SR7 = [(0, 2), (2, 2), (4, 2), (6, 4), (10, 2), (12, 2), (14, 10)]
P8a = ['A3', 'A3', 'C4', 'E4', 'D4', 'B3', 'A3', 'G3']
P8b = ['E4', 'E4', 'D4', 'C4', 'A3', 'B3', 'D4', 'G3']
P8c = ['A3', 'A3', 'C4', 'E4', 'E4', 'D4', 'B3', 'G3']
P9d = ['A3', 'C4', 'E4', 'E4', 'D4', 'C4', 'A3', 'D4', 'F#4']
P9e = ['B3', 'B3', 'G3', 'G3', 'B3', 'E4', 'C4', 'A3', 'A3']
P7 = ['A3', 'C4', 'E4', 'E4', 'D4', 'B3', 'A3']
SPEC = [(SR8, P8a), (SR8, P8b), (SR8, P8c), (SR9, P9d), (SR7, P7), (SR9, P9e)]
def verse(b0, lines):
    for k in range(6): sing(b0 + 2 * k, rh(SPEC[k][0], SPEC[k][1]), lines[k])
verse(V1, ['The Jen-ny Wren sailed out at dawn', 'with six-ty tons of salt a-board', 'Cap-tain Hol-lo-way at the wheel', 'and Tam, the cab-in boy, was four-teen',
           'sky went green by af-ter-noon', 'the glass fell low, the gulls went in-land'])
verse(V2, ['Wind came down from the north-west sky', 'the waves stood up like walls of slate', 'the block let go, the sail came down', 'tan-gled in the rig-ging high a-bove',
           'Tam took the knife and he climbed', 'he cut the ropes and the sail swung free'])
verse(V3, ['Dawn came up on the Wren\'s grey deck', 'all hands wet but ev-ery one there', 'the light-house win-ked on Salt Head', 'the Cap-tain took off his cap to Tam',
           'years go by, and Tam is old', 'he tells the boys at the har-bour bar'])
CR8 = [(0, 4), (4, 2), (6, 6), (12, 2), (14, 2), (16, 2), (18, 6), (24, 8)]
CR7 = [(0, 4), (4, 2), (6, 6), (12, 4), (16, 2), (18, 6), (24, 8)]
CR9 = [(0, 4), (4, 2), (6, 6), (12, 2), (14, 2), (16, 2), (18, 2), (20, 4), (24, 8)]
CR7b = [(0, 4), (4, 2), (6, 6), (12, 4), (16, 6), (22, 2), (24, 8)]
CP = [(CR8, ['A3', 'A3', 'C4', 'E4', 'E4', 'D4', 'B3', 'G3']), (CR7, ['A3', 'A3', 'C4', 'E4', 'F#4', 'A4', 'D4']),
      (CR9, ['A3', 'A3', 'C4', 'E4', 'E4', 'D4', 'B3', 'D4', 'G3']), (CR7b, ['B3', 'B3', 'E4', 'D4', 'C4', 'A3', 'A3'])]
def chorus(b0, lines):
    for k in range(4): sing(b0 + 2 * k, rh(CP[k][0], CP[k][1]), lines[k])
HC = ['Heave and haul, the tide is turn-ing', 'pull, my lads, for Jen-ny\'s sake', 'heave and haul till the light is burn-ing']
chorus(C1, HC + ['heave and haul and bring us home'])
chorus(C2, HC + ['heave and haul and bring us home'])
chorus(CF, HC + ['heave and haul, we\'re com-ing home'])
chorus(CF + 8, HC + ['heave and haul, we\'re com-ing home'])
# bridge: hold on
B4 = [(0, 4), (4, 2), (6, 4), (10, 14)]
sing(BRG + 2, rh(B4, ['A3', 'D4', 'A3', 'E3']), 'hold on, hold on')
sing(BRG + 4, rh(B4, ['B3', 'D4', 'B3', 'G3']), 'up the mast, Tam')
sing(BRG + 6, rh(B4, ['A3', 'C4', 'E4', 'A3']), 'cut it free, Tam')
sing(OUTRO, [(0, 4, 'A3'), (4, 2, 'C4'), (6, 6, 'E4'), (12, 12, 'D4')], 'the Jen-ny Wren')

# ---------------- bass ----------------
def bput(bar, p, n, m, vel=95): ba.put(bs(bar) + p, n, [bh(m)], vel)
def nextc(bar): return CH[bar + 1] if bar + 1 <= NB else CH[bar]
def approach(tgt, bar, t):
    guit = []
    for e in ac.ev:
        if e['start'] <= t < e['start'] + e['length']: guit += [ac.tuning[s_ - 1] + f for s_, f, ty in e['notes'] if ty != 'dead']
    for d in (-1, 1, -2, 2):
        m = N(tgt) + d
        if m % 12 in SCALE and not any((m - x) % 12 in (1, 11) for x in guit) and m >= 26: return m
    return N(tgt)
def bass6(bar, second):
    ch = CH[bar]; nc = nextc(bar); last = ROOT[nc] != ROOT[ch] and bl(bar) == 12
    bput(bar, 0, 6, ROOT[ch], 111)
    if last: bput(bar, 6, 4, FIFTH[ch], 79); bput(bar, 10, 2, approach(ROOT[nc], bar, bs(bar) + 10), 79)
    else: bput(bar, 6, 6, FIFTH[ch] if second else ROOT[ch], 79)
def bass44(bar, fill):
    ch = CH[bar]; nc = nextc(bar)
    bput(bar, 0, 6, ROOT[ch], 111); bput(bar, 6, 4, ROOT[ch], 95)
    # push into the gap before the third stomp, then a pickup into the next bar when the chord changes
    bput(bar, 10, 2, FIFTH[ch], 79)
    if fill and ROOT[nc] != ROOT[ch] and bl(bar) == 16: bput(bar, 12, 2, ROOT[ch], 95); bput(bar, 14, 2, approach(ROOT[nc], bar, bs(bar) + 14), 79)
    else: bput(bar, 12, 4, ROOT[ch], 95)
for k in range(4, 8): bass6(INTRO + k, CH.get(INTRO + k - 1) == CH[INTRO + k])
for b0 in (V1, V2, V3):
    for k in range(12):
        if b0 == V1 and k < 4: continue
        if b0 == V3 and k >= 8: bput(b0 + k, 0, 12, ROOT[CH[b0 + k]], 63); continue
        bass6(b0 + k, k % 2 == 1)
for b0, n in ((C1, 8), (C2, 8), (CF, 16)):
    for k in range(n): bass44(b0 + k, fill=(k % 2 == 1))
for k in range(8):
    ch = CH[BRG + k]
    bput(BRG + k, 0, 6, ROOT[ch], 95); bput(BRG + k, 6, 6, FIFTH[ch], 79)
for k in range(3): bput(OUTRO + k, 0, 12, ROOT[CH[OUTRO + k]], 63)
bput(OUTRO + 3, 0, 12, 'A1', 79)

# ---------------- drums (stomp) ----------------
K_, SN, SS, T3, T2, CLAP, TAMB, SHK, CRASH, RIDE, HAT = 36, 38, 37, 41, 45, 39, 54, 70, 49, 51, 42
DR = Drums(2)
def dh(p, g, v=95): DR.hit(p, g, v)
def d6(bar, kind, k=0):
    b0 = bs(bar)
    if kind == 'soft':
        dh(b0, K_, 79); dh(b0 + 6, T3, 63)
        if k % 2: dh(b0 + 10, SHK, 47)
        if k % 4 == 3: dh(b0 + 3, SHK, 47)
    elif kind == 'stomp':
        dh(b0, K_, 111); dh(b0 + 6, [K_, T3], 95)
        for i in range(6): dh(b0 + 2 * i, SHK if k % 8 < 4 else TAMB, 63 if i % 3 else 79)
        if k % 2: dh(b0 + 9, T3, 63)
        if k % 4 == 2: dh(b0 + 3, SS, 63)
        if k % 4 == 3: dh(b0 + 10, TAMB, 79); dh(b0 + 11, TAMB, 95)
        if k % 6 == 5: dh(b0 + 4, CLAP, 79)
    elif kind == 'storm':
        dh(b0, K_, 127); dh(b0 + 6, [K_, T3], 111)
        for i in range(6): dh(b0 + 2 * i, [T3, T2][i % 2], 79 + 8 * (i % 3))
        if k % 2: dh(b0 + 3, SN, 79)
        if k % 4 == 3: dh(b0 + 9, SN, 95); dh(b0 + 11, SN, 111)
def d44(bar, crash=False, fill=False, k=0):
    b0 = bs(bar)
    for p in (0, 6, 12): dh(b0 + p, K_, 111 if p == 0 else 95)
    dh(b0 + 4, CLAP, 111); dh(b0 + 12, CLAP, 111)
    for i in range(8): dh(b0 + 2 * i, TAMB if k % 4 < 2 else RIDE, 79 if i % 2 == 0 else 63)
    if k % 2: dh(b0 + 9, T3, 63)
    if k % 4 == 1: dh(b0 + 2, SS, 63)
    if k % 4 == 2: dh(b0 + 14, T2, 79)
    if crash: dh(b0, CRASH, 111)
    if fill:
        for i in range(4): dh(b0 + 12 + i, [SN, T2, T3, T3][i], 79 + 8 * i)
for k in range(4): dh(bs(INTRO + k), SHK, 47)
for k in range(4, 8): d6(INTRO + k, 'soft', k)
for b0 in (V1, V2, V3):
    for k in range(12):
        if b0 == V1 and k < 4: d6(b0 + k, 'soft', k)
        elif b0 == V3 and k >= 8: dh(bs(b0 + k), T3, 47)
        else: d6(b0 + k, 'stomp' if b0 != V2 or k < 8 else 'storm', k)
for b0, n in ((C1, 8), (C2, 8), (CF, 16)):
    for k in range(n): d44(b0 + k, crash=(k % 4 == 0), fill=(k % 8 == 7), k=k)
for k in range(8): d6(BRG + k, 'storm', k)
dh(bs(BRG), CRASH, 111)
for k in range(3): dh(bs(OUTRO + k), T3, 47)
dh(bs(OUTRO + 3), [K_, CRASH], 79)

DR.flush(dr, gpcore.cursor, mix=False)
write(OUT, 'The Jenny Wren', TEMPO,
      [(ac, 25, 0, False, 0), (fd, 40, 1, False, 0), (acc, 21, 2, False, 0), (ba, 32, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()), mix=False,
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 3], drum_track=6, vocal=True, beat_slots=6))
print(SEC, 'syllables', V.count)
