"""Song 02 (2026-12-14): 'Last Bus Out of Tarn Hollow' - punk-edged hard rock / pop-punk storytelling, 136 BPM.
E Mixolydian (E F# G# A B C# D; I - bVII - IV = E - D - A, B5 as the V push). DROP D tuning (D A D G B E): E5 = x22 on the low three strings
(one finger bar), D5 = open, A5 = 777, B5 = 999; the open G is out of key and never played open.
Metre: 4/4 with a 2/4 STOP BAR after each chorus (bars 25, 46, 99): the band hits and the room goes quiet (stop-time, RRG L15).
Plain sixteenth-slot engine (gpcore): no tuplets in this one - the groove is straight palm-muted eighths with gaps the bass fills.
Story: Dani, 17, takes the 11:40 last bus out of Tarn Hollow to start a band in the city; her kid brother runs down Mill Street with the
guitar she forgot; the driver gives him one minute; she waves from the window; she promises to be back by Christmas."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write
from theory import chord_pcs, chord_root_fifth

TEMPO = 136
SCALE = [4, 6, 8, 9, 11, 1, 2]                       # E F# G# A B C# D
GTR = [64, 59, 55, 50, 45, 38]                       # drop D
BASSN = [43, 38, 33, 26]                             # drop D bass (G D A D)
STD = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '02_Last_Bus_Out_of_Tarn_Hollow_punk-hard-rock_E-mixolydian_4-4_2-4_drop-D.gp5')
reset(); SEC = {}
def sec(name, n, meter='4/4'):
    SEC[name] = len(gpcore.BARS) + 1
    bars(name, [meter] * n)
def stop():
    bars('', ['2/4']); gpcore.BARS[-1]['marker'] = None
sec('Intro: the engine riff', 4)
sec('Verse 1: eleven-forty', 8)
sec('Pre-chorus 1', 4)
sec('Chorus 1', 8); stop()
sec('Verse 2: Mill Street', 8)
sec('Pre-chorus 2', 4)
sec('Chorus 2', 8); stop()
sec('Trade: the engine idles (bass leads)', 8)
sec('Solo: the highway', 8)
sec('Breakdown: one minute (half-time)', 8)
sec('Verse 3: window glass (stripped)', 8)
sec('Pre-chorus 3', 4)
sec('Final chorus x2', 16); stop()
sec('Outro', 4)
NB = len(gpcore.BARS)
ST = [b['start'] for b in gpcore.BARS]
def bs(bar): return gpcore.BARS[bar - 1]['start']
def bl(bar): return gpcore.BARS[bar - 1]['len']
INTRO, V1, P1, C1, V2, P2, C2, TRADE, SOLO, BRK, V3, P3, CF, OUTRO = SEC.values()
STOPS = [C1 + 8, C2 + 8, CF + 16]
assert all(bl(b) == 8 for b in STOPS)

rg = TrackBuilder(GTR, 'Rhythm Guitar (drop D)')
lg = TrackBuilder(STD, 'Lead Guitar')
ba = TrackBuilder(BASSN, 'Bass (drop D)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 2); lh = Hand(lg, 3, 20, 8)
V = Voice(vo, Hand(vo, 0, 14, 4))

FULL = {'E': ['x', 'x', 'x', 2, 2, 2], 'D': ['x', 'x', 'x', 0, 0, 0], 'A': ['x', 'x', 'x', 7, 7, 7], 'B': ['x', 'x', 'x', 9, 9, 9]}
ROOTSH = {'E': ['x'] * 5 + [2], 'D': ['x'] * 5 + [0], 'A': ['x'] * 5 + [7], 'B': ['x'] * 5 + [9]}
RT = {'E': 'E1', 'D': 'D1', 'A': 'A1', 'B': 'B1'}
FF = {'E': 'B1', 'D': 'A1', 'A': 'E2', 'B': 'F#2'}
SYM = {'E': 'E5', 'D': 'D5', 'A': 'A5', 'B': 'B5'}
H = {}; CH = {}
def setc(b0, lst):
    for k, c in enumerate(lst): CH[b0 + k] = c; H[b0 + k] = [(0, SYM[c])]
setc(INTRO, 'EEDA'); setc(V1, 'EEDAEEDB'); setc(P1, 'ABAB'); setc(C1, 'EDAAEDAB'); CH[C1 + 8] = 'E'; H[C1 + 8] = [(0, 'E5')]
setc(V2, 'EEDAEEDB'); setc(P2, 'ABAB'); setc(C2, 'EDAAEDAB'); CH[C2 + 8] = 'E'; H[C2 + 8] = [(0, 'E5')]
setc(TRADE, 'EEEEDDAB'); setc(SOLO, 'EDAEEDAB'); setc(BRK, 'EEDDAABB'); setc(V3, 'EEDAEEDB'); setc(P3, 'ABAB')
setc(CF, 'EDAAEDAB' * 2); CH[CF + 16] = 'E'; H[CF + 16] = [(0, 'E5')]
setc(OUTRO, 'EDAE')
assert all(b in CH for b in range(1, NB + 1))

# ---------------- rhythm guitar ----------------
def gpat(bar, pat, vel=(127, 95, 79), ring=False):
    """X accent full chord, x medium full chord, p palm-muted root chug, g ghost dead scratch, '-' hold, '.' rest. Pattern length = bar length."""
    ch = CH[bar]; assert len(pat) == bl(bar), (bar, pat)
    full = rg.shape(FULL[ch]); root = rg.shape(ROOTSH[ch]); b0 = bs(bar)
    for i, c in enumerate(pat):
        if c in '-.': continue
        j = i + 1
        while j < len(pat) and pat[j] == '-': j += 1
        n = j - i
        if c == 'X': e = rg.put(b0 + i, n, full, vel[0], accent=True, ring=ring)
        elif c == 'x': e = rg.put(b0 + i, n, full, vel[1], ring=ring)
        elif c == 'p': e = rg.put(b0 + i, n, root, vel[1], palm=True)
        elif c == 'g': e = rg.put(b0 + i, n, [(s_, f, 'dead') for s_, f, _ in full], 63)
        if c in 'Xx' and i == 0: e['text'] = SYM[ch]
GP = {'va': 'X-p-p-p-p-p-p-..', 'vb': 'X-p-p-p-X-p-p-p-', 'vc': 'X-p-.-p-p-p-p-..', 'vd': 'X-p-p-p-p-p-.-g-',
      'pa': 'p-p-p-p-p-p-p-p-', 'pb': 'p-p-p-p-X-X-X-X-',
      'ca': 'X---x-x-X---x-x-', 'cb': 'X-x-X-x-X-x-X-x-', 'cc': 'X---x-x-X-x-X---',
      'ba': 'X-------p-p-p-..', 'bb': 'X---------------', 'ring': 'X---------------',
      'st': 'X-......', 'in': 'X-p-p-p-p-p-p-p-'}
def gsec(b0, plan, vels=(127, 95, 79)):
    for k, nm in enumerate(plan): gpat(b0 + k, GP[nm], vel=vels)

# ---------------- intro: bars 1-2 riff alone (guitar + bass), 3-4 lead hook ----------------
gsec(INTRO, ['in', 'in', 'va', 'vb'])
# ---------------- verses ----------------
gsec(V1, ['va', 'vb', 'va', 'vc', 'va', 'vb', 'va', 'vd'], vels=(111, 79, 63))
gsec(V2, ['va', 'vb', 'va', 'vc', 'va', 'vb', 'vc', 'vd'])
gsec(V3, ['va', 'va', 'vc', 'va', 'va', 'va', 'vc', 'va'], vels=(95, 63, 47))
for b0, v in ((P1, (127, 79, 63)), (P2, (127, 95, 79)), (P3, (127, 95, 79))):
    for k, nm in enumerate(['pa', 'pa', 'pa', 'pb']): gpat(b0 + k, GP[nm], vel=(v[0], 63 + 16 * k, v[2]))
for b0, second in ((C1, False), (C2, False)):
    gsec(b0, ['ca', 'cb', 'ca', 'cb', 'ca', 'cb', 'cc', 'cb'])
gsec(CF, ['cb', 'cb', 'ca', 'cb', 'cb', 'cb', 'cc', 'cb', 'ca', 'cb', 'ca', 'cb', 'cb', 'cb', 'cc', 'cb'])
for s_ in STOPS: gpat(s_, GP['st'], ring=False)
# trade 53-60: guitar plays only where the bass leaves it (beats 3-4 early, beats 1-2 later), unison on the last bar
GT = {0: '........X-p-p-p-', 1: '........X-p-p-p-', 2: '............X-p-', 3: '............X-X-',
      4: 'X-p-p-p-........', 5: 'X-p-p-p-........', 6: 'X-p-p-p-........', 7: 'X-p-p-p-X---X---'}
for k in range(8): gpat(TRADE + k, GT[k])
gsec(SOLO, ['ca', 'cb', 'ca', 'cb', 'ca', 'cb', 'cc', 'cb'], vels=(111, 79, 63))
gsec(BRK, ['ba', 'bb', 'ba', 'bb', 'ba', 'bb', 'ba', 'bb'])
gsec(OUTRO, ['cb', 'cb', 'cc', 'ring'])
# ---------------- lead guitar ----------------
def lead(bar, toks, vel=111, **kw):
    for p, ln, m in toks: lg.put(bs(bar) + p, ln, [lh(m)], vel, **kw)
lead(INTRO + 2, [(0, 4, 'A4'), (4, 2, 'F#4'), (6, 2, 'D4'), (8, 4, 'E4'), (12, 4, 'A3')], vel=95)
lead(INTRO + 3, [(0, 4, 'E4'), (4, 2, 'G#4'), (6, 2, 'B4'), (8, 4, 'A4'), (12, 4, 'E4')], vel=95)
SOLO_L = [[(0, 4, 'B4'), (4, 2, 'G#4'), (6, 2, 'E4'), (8, 4, 'G#4'), (12, 2, 'A4'), (14, 2, 'B4')],
          [(0, 4, 'A4'), (4, 2, 'F#4'), (6, 2, 'D4'), (8, 4, 'F#4'), (12, 4, 'A4')],
          [(0, 2, 'E5'), (2, 2, 'D5'), (4, 4, 'B4'), (8, 2, 'A4'), (10, 2, 'B4'), (12, 4, 'E5')],
          [(0, 6, 'B4'), (6, 2, 'A4'), (8, 4, 'G#4'), (12, 4, 'E4')],
          [(0, 2, 'E5'), (2, 2, 'E5'), (4, 2, 'B4'), (6, 2, 'G#4'), (8, 2, 'B4'), (10, 2, 'E5'), (12, 4, 'G#5')],
          [(0, 4, 'A4'), (4, 2, 'D5'), (6, 2, 'F#5'), (8, 4, 'E5'), (12, 4, 'D5')],
          [(0, 2, 'E5'), (2, 2, 'E5'), (4, 2, 'D5'), (6, 2, 'B4'), (8, 4, 'A4'), (12, 4, 'E4')],
          [(0, 4, 'B4'), (4, 4, 'D5'), (8, 4, 'F#5'), (12, 4, 'B5')]]
for k in range(8): lead(SOLO + k, SOLO_L[k], vel=127 if k in (4, 7) else 111)
CHL = [('B4', 16), ('A4', 16), ('E5', 32), ('B4', 16), ('A4', 16), ('E5', 16), ('F#5', 16)]
def chorus_lead(b0):
    bar = b0
    for m, ln in CHL:
        lg.put(bs(bar), ln if ln <= 16 else 16, [lh(m)], 79, ring=True)
        if ln == 32: lg.put(bs(bar + 1), 16, [lh(m)], 79, ring=True)
        bar += max(1, ln // 16)
for b0 in (C2, CF): chorus_lead(b0)
chorus_lead(CF + 8)
for b in (V2 + 3, V2 + 7, V3 + 3):
    lead(b, [(10, 2, 'B4'), (12, 2, 'E5'), (14, 2, 'B4')], vel=79)
lead(OUTRO, [(0, 4, 'E5'), (4, 4, 'B4'), (8, 4, 'G#4'), (12, 4, 'E4')], vel=95)
lead(OUTRO + 1, [(0, 4, 'A4'), (4, 4, 'F#4'), (8, 8, 'D4')], vel=95)
lead(OUTRO + 3, [(0, 16, 'E5')], vel=111, ring=True)

# ---------------- voice ----------------
def rh(r, notes): return [(s, l, m) for (s, l), m in zip(r, notes)]
def sing(bar, toks, text): V.sing([(bs(bar) + p, ln, m) for p, ln, m in toks], text)
R1 = [(0, 2), (2, 2), (4, 2), (6, 2), (8, 2), (10, 2), (12, 4), (16, 8)]
R2 = [(2, 2), (4, 2), (6, 2), (8, 4), (12, 2), (14, 2), (16, 10)]
R3 = [(0, 2), (2, 2), (4, 2), (6, 2), (8, 2), (10, 2), (12, 2), (14, 2), (16, 10)]
R4 = [(2, 4), (6, 2), (8, 2), (10, 2), (12, 4), (16, 10)]
VM = [rh(R1, ['E3', 'E3', 'G#3', 'B3', 'A3', 'G#3', 'E3', 'E3']), rh(R2, ['A3', 'A3', 'B3', 'D4', 'B3', 'A3', 'E3']),
      rh(R3, ['E3', 'E3', 'G#3', 'G#3', 'B3', 'B3', 'A3', 'G#3', 'E3']), rh(R4, ['A3', 'A3', 'B3', 'D4', 'B3', 'F#3'])]
def verse(b0, lines):
    for k in range(4): sing(b0 + 2 * k, VM[k], lines[k])
verse(V1, ['E-lev-en for-ty, last bus out', 'duf-fel bag and one-way fare', 'ev-ery light in Tarn Hol-low is off', 'ex-cept the one at home'])
verse(V2, ['Foot-steps run-ning down Mill Street hill', 'lit-tle bro-ther, out of breath', 'gui-tar case as big as his whole chest', 'Dan-i, you for-got this'])
verse(V3, ['Out the win-dow the gas-light fades', 'gui-tar warm a-cross my knees', 'bro-ther\'s wav-ing till he\'s just a dot', 'I\'ll be back by Christ-mas'])
PR6 = [(0, 2), (2, 2), (4, 2), (6, 2), (8, 4), (12, 12)]
PR7 = [(0, 2), (2, 2), (4, 2), (6, 2), (8, 2), (10, 2), (12, 12)]
def pre(b0, l1, l2, n1=7, n2=6):
    sing(b0, rh(PR6 if n1 == 6 else PR7, ['E4', 'E4', 'F#4', 'A4', 'B4', 'A4', 'B4'][:n1]), l1)
    sing(b0 + 2, rh(PR6 if n2 == 6 else PR7, ['E4', 'F#4', 'A4', 'B4', 'A4', 'B4', 'E4'][:n2]), l2)
pre(P1, 'don\'t look back, don\'t look back', 'keep your eyes on the road', 6, 6)
pre(P2, 'driv-er holds the door a-while', 'one min-ute, that\'s the rule', 7, 6)
pre(P3, 'new-town signs are com-ing up', 'turn it up, turn it up', 7, 6)
CR1 = [(0, 4), (4, 4), (8, 2), (10, 2), (12, 4), (16, 6), (22, 10)]
CR2 = [(0, 2), (2, 2), (4, 2), (6, 2), (8, 2), (10, 2), (12, 4), (16, 12)]
CR4 = [(0, 4), (4, 2), (6, 2), (8, 4), (12, 2), (14, 2), (16, 12)]
CM = [rh(CR1, ['E4', 'G#4', 'B4', 'G#4', 'E4', 'A4', 'F#4']), rh(CR2, ['E4', 'E4', 'F#4', 'A4', 'B4', 'A4', 'F#4', 'E4']),
      rh(CR2, ['G#4', 'G#4', 'B4', 'B4', 'A4', 'G#4', 'E4', 'A4']), rh(CR4, ['E4', 'F#4', 'A4', 'B4', 'A4', 'F#4', 'E4'])]
def chorus(b0, lines):
    for k in range(4): sing(b0 + 2 * k, CM[k], lines[k])
chorus(C1, ['Last bus out of Tarn Hol-low', 'tail-lights bleed on the coun-ty road', 'ev-ery mile I\'m a bit more brave', 'Wait for me, I\'m com-ing home'])
chorus(C2, ['Last bus out of Tarn Hol-low', 'tail-lights bleed on the coun-ty road', 'ev-ery mile I\'m a bit more brave', 'Wait for me, I\'m com-ing home'])
chorus(CF, ['Last bus out of Tarn Hol-low', 'tail-lights bleed on the coun-ty road', 'ev-ery mile I\'m a bit more me', 'I\'ll be back, I\'m com-ing home'])
chorus(CF + 8, ['Last bus out of Tarn Hol-low', 'tail-lights bleed on the coun-ty road', 'ev-ery mile I\'m a bit more me', 'I\'ll be back, I\'m com-ing home'])
# breakdown chant (half-time)
CHT = [(0, 4, 'E3'), (4, 4, 'F#3'), (8, 8, 'B3')]
sing(BRK + 2, CHT, 'last bus out'); sing(BRK + 4, CHT, 'last bus out')
sing(BRK + 6, [(0, 4, 'A3'), (4, 4, 'B3'), (8, 8, 'A3'), (16, 12, 'E3')], 'of Tarn Hol-low')
sing(OUTRO + 1, [(0, 4, 'E3'), (4, 4, 'F#3'), (8, 24, 'E3')], 'Tarn Hol-low')

# ---------------- bass ----------------
def nextroot(bar): return RT[CH[bar + 1]] if bar + 1 <= NB else RT[CH[bar]]
def approach(tgt, t):
    guit = []
    for e in rg.ev:
        if e['start'] <= t < e['start'] + e['length']: guit += [rg.tuning[s_ - 1] + f for s_, f, ty in e['notes'] if ty != 'dead']
    for d in (-1, 1, -2, 2):
        m = N(tgt) + d
        if m % 12 in SCALE and not any((m - x) % 12 in (1, 11) for x in guit) and m >= 26: return m
    return N(tgt)
def bpat(bar, pat, vel=95):
    """r root, f fifth, o octave, a approach to next chord root, '-' hold, '.' rest"""
    ch = CH[bar]; assert len(pat) == bl(bar), (bar, pat); b0 = bs(bar)
    for i, c in enumerate(pat):
        if c in '-.': continue
        j = i + 1
        while j < len(pat) and pat[j] == '-': j += 1
        n = j - i; t = b0 + i
        if c == 'r': m = RT[ch]
        elif c == 'f': m = FF[ch]
        elif c == 'o': m = N(RT[ch]) + 12
        elif c == 'a': m = approach(nextroot(bar), t)
        ba.put(t, n, [bh(m)], 111 if i == 0 else vel)
BP = {'va': 'r-r-r-r-r-r-r-a-', 'vb': 'r-r-r-r-r-r-r-r-', 'vc': 'r-r-r-.-r-r-r-a-', 'vd': 'r-r-r-r-r-r-.-a-',
      'pa': 'r-r-r-r-r-r-r-r-', 'pb': 'r-r-r-r-r-f-r-f-', 'ca': 'r---r-r-r---r-r-', 'cb': 'r-r-r-r-r-r-r-r-', 'cc': 'r---r-r-r-r-r-f-',
      'ba': 'r-------r-r-r-..', 'bb': 'r---------------', 'st': 'r-......', 'in': 'r-r-r-r-r-r-r-r-', 'ring': 'r---------------'}
def bsec(b0, plan, vel=95):
    for k, nm in enumerate(plan): bpat(b0 + k, BP[nm], vel)
bsec(INTRO, ['in', 'in', 'va', 'vb'])
bsec(V1, ['va', 'vb', 'va', 'vc', 'va', 'vb', 'va', 'vd'], 79)
bsec(V2, ['va', 'vb', 'va', 'vc', 'va', 'vb', 'vc', 'vd'])
bsec(V3, ['va', 'va', 'vc', 'va', 'va', 'va', 'vc', 'va'], 79)
for b0 in (P1, P2, P3):
    for k, nm in enumerate(['pa', 'pa', 'pa', 'pb']): bpat(b0 + k, BP[nm])
for b0 in (C1, C2): bsec(b0, ['ca', 'cb', 'ca', 'cb', 'ca', 'cb', 'cc', 'cb'])
bsec(CF, ['cb', 'cb', 'ca', 'cb', 'cb', 'cb', 'cc', 'cb', 'ca', 'cb', 'ca', 'cb', 'cb', 'cb', 'cc', 'cb'])
for s_ in STOPS: bpat(s_, BP['st'])
# trade: the BASS leads a displaced riff (Schism-style), guitar answers in the gaps; E-D-A-B roots
TB = {0: '.r.rr.f.........', 1: '.r.rr.fr........', 2: '.r.rr.frr.f.....', 3: '.r.rr.frr.fa....',
      4: '........r-rfr-f-', 5: '........r-r-rfr-', 6: '........rrf-r-a-', 7: 'r-r-r-r-r---r---'}
for k in range(8): bpat(TRADE + k, TB[k].ljust(16, '.')[:16])
bsec(SOLO, ['ca', 'cb', 'ca', 'cb', 'ca', 'cb', 'cc', 'cb'])
bsec(BRK, ['ba', 'bb', 'ba', 'bb', 'ba', 'bb', 'ba', 'bb'])
bsec(OUTRO, ['cb', 'cb', 'cc', 'ring'])

# ---------------- drums ----------------
K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3 = 36, 38, 37, 42, 46, 51, 49, 48, 45, 41
DR = Drums(4)
def dh(p, g, v=95): DR.hit(p, g, v)
def beat(bar, kind, crash=False, fill=False):
    b0 = bs(bar)
    if kind == 'verse':
        for p in (0, 8, 10) if bar % 2 else (0, 8, 11): dh(b0 + p, K_, 111 if p == 0 else 95)
        dh(b0 + 4, SN, 111); dh(b0 + 12, SN, 111)
        for i in range(8): dh(b0 + 2 * i, HAT, 95 if i % 2 == 0 else 79)
    elif kind == 'verse3':
        dh(b0, K_, 95); dh(b0 + 8, K_, 79); dh(b0 + 4, SS, 79); dh(b0 + 12, SS, 79)
        for i in range(4): dh(b0 + 4 * i, HAT, 63)
    elif kind == 'pre':
        for i in range(8): dh(b0 + 2 * i, SN, 63 + 8 * i)
        dh(b0, K_, 95); dh(b0 + 8, K_, 95)
    elif kind == 'chorus':
        for p in (0, 6, 8, 10): dh(b0 + p, K_, 111 if p in (0, 8) else 95)
        dh(b0 + 4, SN, 127); dh(b0 + 12, SN, 127)
        for i in range(8): dh(b0 + 2 * i, OHAT if i % 4 == 3 else RIDE, 111 if i % 2 == 0 else 95)
    elif kind == 'half':
        dh(b0, K_, 111); dh(b0 + 8, SN, 127); dh(b0 + 11, K_, 79)
        for i in range(4): dh(b0 + 4 * i, RIDE, 95)
    if crash: dh(b0, CRASH, 127)
    if fill:
        for i in range(4): dh(b0 + 12 + i, [SN, T1, T2, T3][i], 95 + 8 * i)
for k in range(2):
    b0 = bs(INTRO + k)
    for i in range(8): dh(b0 + 2 * i, HAT, 79)
    dh(b0, K_, 111); dh(b0 + 8, K_, 95); dh(b0 + 4, SS, 95); dh(b0 + 12, SS, 95)
beat(INTRO + 2, 'verse', crash=True); beat(INTRO + 3, 'verse', fill=True)
for k in range(8): beat(V1 + k, 'verse', crash=(k == 0), fill=(k == 7))
for k in range(8): beat(V2 + k, 'verse', crash=(k == 0), fill=(k == 7))
for k in range(8): beat(V3 + k, 'verse3', crash=(k == 0))
for b0 in (P1, P2, P3):
    for k in range(4): beat(b0 + k, 'pre', fill=(k == 3 and False))
    dh(bs(b0 + 3) + 12, SN, 127)
for b0, n in ((C1, 8), (C2, 8), (CF, 16)):
    for k in range(n): beat(b0 + k, 'chorus', crash=(k % 4 == 0), fill=(k == n - 1))
for s_ in STOPS: dh(bs(s_), [K_, CRASH, SN], 127)
for k in range(8):
    b0 = bs(TRADE + k)
    for i, c in enumerate(TB[k].ljust(16, '.')[:16]):
        if c != '.' and c != '-': dh(b0 + i, K_, 95)
    for i in range(4): dh(b0 + 4 * i, HAT, 79)
    dh(b0 + 4, SS, 95); dh(b0 + 12, SN, 111)
    if k == 0: dh(b0, CRASH, 111)
for k in range(8): beat(SOLO + k, 'chorus', crash=(k % 4 == 0), fill=(k == 7))
for k in range(8): beat(BRK + k, 'half', crash=(k in (0, 4)), fill=(k == 7))
for k in range(3): beat(OUTRO + k, 'chorus', crash=(k == 0))
dh(bs(OUTRO + 3), [K_, CRASH], 127)

DR.flush(dr, gpcore.cursor, mix=False)
write(OUT, 'Last Bus Out of Tarn Hollow', TEMPO,
      [(rg, 30, 0, False, 0), (lg, 29, 1, False, 0), (ba, 34, 2, False, 0), (vo, 53, 3, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(4, V.text()), mix=False,
      extra_cfg=dict(bass_track=3, rhythm_tracks=[1], drum_track=5, vocal=True, beat_slots=4))
print(SEC, 'syllables', V.count)
