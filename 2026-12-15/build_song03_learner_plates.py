"""Song 03 (2026-12-15): 'Learner Plates' - pop rock storytelling song, 132 BPM, 4/4 with a 3/4 'STALL' bar closing every verse phrase,
100 bars (92 x 4/4 + 8 x 3/4) = 2:58.2. C major (C D E F G A B; I - IV - vi - V family, Csus4 / Fsus2 colour). Acoustic in OPEN C (C G C G C E):
every open string is in C major; electric in standard tuning.
Story: Dad is sixty-one and never drove - Mum always took the wheel. After she is gone, his daughter teaches him in the supermarket car park
on Sunday mornings. He stalls, they laugh for the first time in a year; three months later she is moving away, and he drives her to the train.
Rhythm ideas: verse phrases are 4/4, 4/4, 4/4 then ONE 3/4 bar (quadruple -> triple meter, Understanding Meter) where the band hits beat 1 and stops,
like the engine stalling, and the drums restart it with a pickup (anacrusis, RRG L15). Acoustic 16th strumming built from one-beat cells of the
Sixteenth-note permutations sheet (1..a / .e&. = dotted-8th + syncopated 16ths; gallop in the chorus), three loudness levels (RRG L3),
chorus chord changes pushed to the 'and of 4' with the 1 left unstrummed (RRG L12); pre-chorus crescendo (RRG L15);
bridge vocal in QUARTER-NOTE triplets over straight strums (Slow Triplets, 3:2)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, drow, S, chord as cput
from theory import chord_pcs

TEMPO = 132
SCALE = [0, 2, 4, 5, 7, 9, 11]
OPENC = [64, 60, 55, 48, 43, 36]                       # open C, high -> low (E4 C4 G3 C3 G2 C2)
STD = [64, 59, 55, 50, 45, 40]
BASSN = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '03_Learner_Plates_pop-rock_C-major_4-4_3-4_open-C.gp5')
reset(); SEC = {}
def sec(name, meters):
    SEC[name] = len(gpcore.BARS) + 1; bars(name, meters)
VPH = ['4/4', '4/4', '4/4', '3/4']
sec('Intro: the car park', ['4/4'] * 8)          # 1
sec('Verse 1: sixty-one', VPH * 3)               # 9
sec('Pre-chorus 1', ['4/4'] * 4)                 # 21
sec('Chorus 1', ['4/4'] * 8)                     # 25
sec('Post-chorus riff', ['4/4'] * 4)             # 33
sec('Verse 2: the first stall', VPH * 3)         # 37
sec('Pre-chorus 2', ['4/4'] * 4)                 # 49
sec('Chorus 2', ['4/4'] * 8)                     # 53
sec('Guitar solo', ['4/4'] * 8)                  # 61
sec('Bridge: three months on (quarter-note triplets)', ['4/4'] * 7 + ['3/4'])   # 69
sec('Final chorus', ['4/4'] * 16)                # 77
sec('Tag', VPH)                                  # 93
sec('Outro', ['4/4'] * 4)                        # 97
NB = len(gpcore.BARS); assert NB == 100
INTRO, V1, P1, C1, POST, V2, P2, C2, SOLO, BRG, CF, TAG, OUTRO = SEC.values()
def bl(bar): return gpcore.BARS[bar - 1]['len']

ac = TrackBuilder(OPENC, 'Acoustic Guitar (open C)')
el = TrackBuilder(STD, 'Electric Guitar (overdrive)')
ld = TrackBuilder(STD, 'Lead Guitar (clean boost)')
ba = TrackBuilder(BASSN, 'Bass (fingered)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 10, 3); eh = Hand(el, 0, 17, 8); lh = Hand(ld, 0, 17, 10)
V = Voice(vo, Hand(vo, 0, 16, 5))

ASH = {'C': [0, 0, 0, 0, 0, 'x'], 'Csus4': [1, 0, 0, 0, 0, 'x'], 'Cadd9': [0, 0, 0, 2, 0, 'x'], 'F': [5, 5, 5, 5, 5, 5],
       'Fsus2': [3, 5, 5, 5, 5, 5], 'G': [7, 7, 7, 7, 7, 7], 'Am': [0, 0, 2, 4, 2, 'x'], 'Dm7': [1, 0, 2, 2, 'x', 'x']}
PCH = {'C': ['x', 'x', 5, 5, 3, 'x'], 'F': ['x', 'x', 'x', 3, 3, 1], 'G': ['x', 'x', 'x', 5, 5, 3], 'Am': ['x', 'x', 2, 2, 0, 'x'],
       'Dm7': ['x', 3, 2, 0, 'x', 'x'], 'Fsus2': ['x', 'x', 'x', 3, 3, 1], 'Csus4': ['x', 'x', 5, 5, 3, 'x'], 'Cadd9': ['x', 'x', 5, 5, 3, 'x']}
ROOT = {'C': 'C2', 'Csus4': 'C2', 'Cadd9': 'C2', 'F': 'F1', 'Fsus2': 'F1', 'G': 'G1', 'Am': 'A1', 'Dm7': 'D2'}
FIFTH = {'C': 'G1', 'Csus4': 'G1', 'Cadd9': 'G1', 'F': 'C2', 'Fsus2': 'C2', 'G': 'D2', 'Am': 'E2', 'Dm7': 'A1'}

H, CH = {}, {}
def setc(b0, lst):
    for k, c in enumerate(lst): CH[b0 + k] = c; H[b0 + k] = [(0, c)]
VCH = ['C', 'Fsus2', 'Am', 'G'] * 2 + ['Dm7', 'F', 'C', 'G']
CCH = ['Am', 'F', 'C', 'G', 'Am', 'F', 'G', 'C']
RIFFC = ['C', 'Csus4', 'Fsus2', 'G']
setc(INTRO, RIFFC * 2); setc(V1, VCH); setc(P1, ['Dm7', 'F', 'Dm7', 'G']); setc(C1, CCH); setc(POST, RIFFC)
setc(V2, VCH); setc(P2, ['Dm7', 'F', 'Dm7', 'G']); setc(C2, CCH); setc(SOLO, ['C', 'Fsus2', 'Am', 'G', 'C', 'Fsus2', 'Dm7', 'G'])
setc(BRG, ['F', 'G', 'Am', 'Am', 'F', 'G', 'Dm7', 'G']); setc(CF, CCH * 2); setc(TAG, ['Am', 'F', 'G', 'C']); setc(OUTRO, ['C', 'Csus4', 'Fsus2', 'C'])
PUSHED = set()

# ---------------- acoustic strumming ----------------
def strum(bar, pat, vel=(111, 79, 63), push=False):
    """pat: one char per slot: X accent (all strings), x medium (top 4), g ghost (top 3), '-' hold (skipped stroke lets it ring), '.' rest.
    push=True: from slot 14 the NEXT chord sounds (change on the 'and of 4') and the next bar's 1 is not strummed."""
    c = CH[bar]; nc = CH.get(bar + 1, c)
    assert len(pat) == bl(bar), (bar, pat)
    if bar in PUSHED: pat = '-' + pat[1:] if pat[0] != '.' else pat
    for i, ch in enumerate(pat):
        if ch in '-.': continue
        if i == 0 and bar in PUSHED: continue
        cc = nc if (push and i >= 14 and nc != c) else c
        j = i + 1
        while j < len(pat) and pat[j] == '-': j += 1
        ln = j - i
        if push and i >= 14 and nc != c and j == len(pat): ln += 2          # ring over the barline into the unstrummed 1
        sh = ac.shape(ASH[cc]); sh = sorted(sh, key=lambda x: x[0])
        notes = sh if ch == 'X' else (sh[:4] if ch == 'x' else sh[:3])
        v = vel[0] if ch == 'X' else (vel[1] if ch == 'x' else vel[2])
        e = cput(ac, bar, i, ln, notes, v, ring=False)
        if (i == 0 or (cc != c and i >= 14)) and ch != 'g': e['text'] = cc
        elif i == 1 and bar in PUSHED: pass
    if push and nc != c:
        PUSHED.add(bar + 1); H[bar] = [(0, c), (14, nc)]
VERSE16 = 'X--x-gx-X--x-gx-'          # 1 . . a | . e & . (dotted-8th + 16th / syncopated 16ths)
VERSE16b = 'X--x-gx-X-x-x-gx'
STALL = 'X-----------'                # the engine stalls: one strum, held
PRE8 = 'x-x-x-x-x-x-x-x-'
CHOR = 'X-xgX-xgX-xgX-x-'             # gallop-ish 16ths, the change arrives on the 'and of 4'
CHOR2 = 'X-x-X-xgX-x-X-x-'
RIFF16 = 'X---x-gxX---x-g-'

# ---------------- bass ----------------
def approach(bar):
    c, n = CH[bar], CH.get(bar + 1, CH[bar])
    if n == c: return N(ROOT[c])
    tgt = N(ROOT[n]); here = set(chord_pcs(c if c not in ('Csus4', 'Cadd9', 'Fsus2') else {'Csus4': 'Csus4', 'Cadd9': 'Cadd9', 'Fsus2': 'Fsus2'}[c]))
    for d in (-1, 1, -2, 2):
        m = tgt + d
        if m % 12 in SCALE and all((m - x) % 12 not in (1, 11) for x in here) and 28 <= m <= 45: return m
    return N(FIFTH[c])
def bass(bar, kind, vel=95):
    c = CH[bar]; R, F5 = N(ROOT[c]), N(FIFTH[c]); L = bl(bar); toks = []
    if kind == 'ls':            # long-short: 1 . . & 3 . . &  (+ approach on the last 8th)
        toks = [(0, 6, R), (6, 2, R), (8, 6, F5), (14, 2, approach(bar))]
    elif kind == 'ls2':
        toks = [(0, 6, R), (6, 4, R), (10, 2, F5), (12, 2, R), (14, 2, approach(bar))]
    elif kind == 'stall':         # hit 1 with the band, then two eighths walk into the restart (pickup) while the acoustic holds
        toks = [(0, 4, R)]
        n = CH.get(bar + 1)
        if n:
            tgt = N(ROOT[n]); here = set(chord_pcs(c))
            def sc(m, d):
                m += d
                while m % 12 not in SCALE: m += d
                return m
            for d in (-1, 1):
                a1 = sc(tgt, d); a2 = sc(a1, d)
                if all((x - y) % 12 not in (1, 11) for x in (a1, a2) for y in here) and 28 <= min(a1, a2) and max(a1, a2) <= 38:
                    toks += [(10, 1, a2), (11, 1, a1)]; break
            else:                 # fall back on the target's 5th below (V - I in the bass), approached by step
                f = tgt - 5 if tgt - 5 >= 28 else tgt + 7
                toks += [(10, 1, sc(f, -1)), (11, 1, f)]
    elif kind == 'pump':
        toks = [(i, 2, R) for i in range(0, 14, 2)] + [(14, 2, approach(bar))]
    elif kind == 'chorus':      # eighths, lands the next root WITH the acoustic push on the 'and of 4'
        n = CH.get(bar + 1, c)
        toks = [(0, 4, R), (4, 2, R), (6, 2, F5), (8, 4, R), (12, 2, F5), (14, 2, N(ROOT[n]) if n != c else R)]
    elif kind == 'hold':
        toks = [(0, L, R)]
    elif kind == 'riff':
        toks = [(0, 6, R), (6, 2, R), (10, 2, F5), (12, 2, R), (14, 2, approach(bar))]
    for p, ln, m in toks: ba.put(BS(bar) + p * S, ln * S, [bh(m)], vel if p == 0 else vel - 16, grid='straight')

# ---------------- electric ----------------
def power(bar, pat, vel=111):
    c = CH[bar]
    for i, ch in enumerate(pat):
        if ch in '-.': continue
        cc = CH.get(bar + 1, c) if (i >= 14 and len(H[bar]) > 1) else c
        sh = el.shape(PCH[cc])
        j = i + 1
        while j < len(pat) and pat[j] == '-': j += 1
        e = cput(el, bar, i, j - i, sh, vel if ch == 'X' else 79, palm=(ch == 'p'), ring=(ch == 'X'))
        if i == 0: e['text'] = c + '5' if c in ('C', 'F', 'G') else c
    if bar in PUSHED and pat[0] == 'X' and (bar - 1) in H and len(H[bar - 1]) > 1:
        pass
RIFF = ['G4:2 C5:2 D5:2 E5:4 D5:2 C5:2 D5:2', 'F5:4 E5:2 D5:2 C5:8', 'C5:2 F5:2 G5:2 A5:4 G5:2 F5:2 G5:2', 'D5:4 B4:2 G4:2 D5:8']
def riff(b0, vel=95, n=4):
    for k in range(n): play(el, eh, b0 + k, RIFF[k], vel)

# ================= Intro 1-8 =================
for k in range(8): strum(INTRO + k, RIFF16, vel=(95, 63, 47) if k < 4 else (111, 79, 63))
riff(INTRO, 79); riff(INTRO + 4, 95)
for k in range(4, 8): bass(INTRO + k, 'riff')

# ================= Verses =================
T9a = 'r:2 E4:2 E4:2 G4:2 G4:2 A4:2 G4:2 E4:2 D4:4 C4:4 r:8'
T7a = 'r:4 E4:2 E4:2 G4:2 A4:2 G4:4 F4:4 C4:4 r:8'
T7b = 'r:2 C4:2 C4:2 D4:2 E4:2 G4:2 A4:4 G4:8 r:4'
T9c = 'r:2 D4:2 F4:2 F4:2 A4:2 A4:2 C5:2 A4:2 A4:4 F4:4 r:8'
T7c = 'r:4 D4:2 F4:2 A4:2 A4:2 C5:4 A4:4 F4:4 r:8'
T7d = 'r:2 E4:2 E4:2 G4:2 E4:2 C4:2 D4:4 D4:8 r:4'
def verse(b0, lines, tmpl, quiet=False):
    for k in range(12):
        b = b0 + k
        if bl(b) == 12:
            strum(b, STALL, vel=(111, 79, 63)); bass(b, 'stall')
        else:
            strum(b, VERSE16 if k % 4 != 2 else VERSE16b, vel=(95, 63, 47) if quiet and k < 4 else (111, 79, 63))
            bass(b, 'ls' if k % 2 == 0 else 'ls2')
    for k in range(6): vsing(V, b0 + 2 * k, tmpl[k], lines[k])
verse(V1, ['Six-ty-one and nev-er drove a mile', 'Mum would al-ways take the wheel', 'now the keys are in his hand',
           'and he holds them like a bird', 'Sun-day in the su-per-mar-ket lot', 'L plates stuck on crook-ed-ly'],
      [T9a, T7b, T7a, T7b, T9c, T7d], quiet=True)
for b in (V1 + 3, V1 + 7, V1 + 11):           # electric: a little 'engine cough' answer in the stall bars
    play(el, eh, b, 'r:4 G4:2 G4:2 D5:4', 79)
verse(V2, ['First time out he stalls it twice', 'I don\'t laugh, I bite my lip', 'then he laughs and so do I',
           'like we have-n\'t in a year', 'mir-ror, sig-nal, look a-gain', 'just the way she said it, Dad'],
      [T7a, T7b, T7a, T7b, T7c, T7d])
for b in (V2 + 1, V2 + 5):
    play(el, eh, b, 'r:8 A4:2 C5:2 G4:4', 63)

# ================= Pre-choruses (crescendo) =================
def pre(b0, l1, l2):
    for k in range(4):
        strum(b0 + k, PRE8 if k < 3 else 'x-x-x-x-xxxxXXXX', vel=(111, [63, 79, 95, 111][k], 63)); bass(b0 + k, 'pump', vel=79 + 8 * k)
        power(b0 + k, ['X---------------', 'X---------------', 'X-------X-------', 'X---X---X-X-X-X-'][k], vel=95 + 8 * k)
    vsing(V, b0, 'r:2 A4:2 A4:2 A4:2 C5:2 A4:2 F4:4 G4:8 r:8', l1)
    vsing(V, b0 + 2, 'r:2 D4:2 F4:2 A4:2 C5:2 A4:2 F4:4 G4:8 r:8', l2)
pre(P1, 'Hands at ten and two, he says', 'eyes on what\'s a-head of me')
pre(P2, 'Clutch, then gas, and let it roll', 'Mum is laugh-ing some-where too')

# ================= Choruses =================
CM = ['r:2 A4:2 A4:2 E4:4 A4:2 A4:2 C5:2 A4:12 r:4', 'r:2 G4:2 G4:2 E4:4 G4:2 A4:2 G4:2 B4:12 r:4',
      'r:2 A4:2 A4:2 E4:4 A4:2 A4:2 C5:2 A4:12 r:4', 'r:2 G4:2 G4:2 B4:4 D5:2 B4:2 G4:2 C5:12 r:4']
def chorus(b0, lines, lead=False, n=8):
    for k in range(n):
        b = b0 + k
        strum(b, CHOR if k % 2 == 0 else CHOR2, push=(k < n - 1 or CH.get(b + 1) != CH[b]))
        bass(b, 'chorus', vel=111)
        power(b, 'X-------X---p.p.' if k % 4 != 3 else 'X-------X-X-X-X-')
    for k in range(n // 2): vsing(V, b0 + 2 * k, CM[k % 4], lines[k])
CL = ['Take it slow, take it slow, Dad', 'ev-ery cor-ner\'s some-where new', 'I\'m the one be-side you now', 'like she sat be-side you too']
chorus(C1, CL)
riff(POST, 111)
for k in range(4): strum(POST + k, RIFF16); bass(POST + k, 'riff')
chorus(C2, CL)

# ================= Solo 61-68 =================
SOL = ['E5:4 G5:2 E5:2 D5:4 C5:4', 'C5:2 D5:2 F5:4 G5:8', 'A5:4 G5:2 E5:2 C5:4 E5:4', 'D5:8 B4:4 G4:4',
       'G4:2 C5:2 E5:2 G5:2 A5:4 G5:4', 'F5:2 G5:2 A5:8 G5:4', 'A5:4 F5:2 D5:2 C5:4 A4:4', 'B4:4 D5:4 G5:8']
for k in range(8):
    strum(SOLO + k, VERSE16b if k % 2 else VERSE16, vel=(111, 79, 63)); bass(SOLO + k, 'ls' if k % 2 == 0 else 'ls2')
    play(ld, lh, SOLO + k, SOL[k], 111)

# ================= Bridge 69-76 (quarter-note triplets in the voice) =================
for k in range(8):
    b = BRG + k
    if bl(b) == 12: strum(b, STALL); bass(b, 'stall')
    else: strum(b, PRE8 if k < 4 else VERSE16, vel=(95, 63, 47) if k < 4 else (111, 79, 63)); bass(b, 'hold' if k < 4 else 'ls')
vsing(V, BRG, 'C5:q3 C5:q3 A4:q3 C5:q3 A4:q3 F4:q3 G4:4 B4:4 G4:8', 'Three months on and I\'m mov-ing a-way')
vsing(V, BRG + 2, 'E4:q3 E4:q3 A4:q3 C5:q3 A4:q3 E4:q3 A4:4 E4:12', 'the sta-tion\'s twen-ty miles a-way')
vsing(V, BRG + 4, 'C5:q3 A4:q3 F4:q3 A4:q3 C5:q3 A4:q3 G4:16', 'Dad picks up the keys and says')
vsing(V, BRG + 6, 'r:4 F4:4 A4:4 C5:4 B4:8 r:4', 'get in, I\'ll drive')
for k in (1, 3): play(el, eh, BRG + k, 'r:8 E5:4 D5:4' if k == 1 else 'r:8 C5:4 B4:4', 63)

# ================= Final chorus 77-92 (twice, lead on the second pass) =================
chorus(CF, CL + CL[:3] + ['now you drive me to the train'], n=16)
for k, s in enumerate(['E5:16', 'F5:8 A5:8', 'G5:16', 'D5:8 B4:8', 'C5:8 E5:8', 'F5:8 A5:8', 'G5:8 D5:8', 'E5:16']):
    play(ld, lh, CF + 8 + k, s, 79)

# ================= Tag 93-96 and outro 97-100 =================
for k in range(4):
    b = TAG + k
    if bl(b) == 12: strum(b, STALL); bass(b, 'stall'); power(b, 'X-----------')
    else: strum(b, CHOR2); bass(b, 'chorus', vel=111); power(b, 'X-------X-------')
vsing(V, TAG, 'r:4 A4:4 A4:4 E4:4', 'Take it slow'); vsing(V, TAG + 1, 'r:4 A4:4 A4:4 F4:4', 'take it slow')
vsing(V, TAG + 2, 'r:4 B4:4 B4:4 D5:4', 'take it slow'); vsing(V, TAG + 3, 'C5:8 r:4', 'home')
for k in range(4): strum(OUTRO + k, RIFF16 if k < 3 else 'X---------------', vel=(95, 63, 47))
riff(OUTRO, 79, n=3); play(el, eh, OUTRO + 3, 'C5:16', 63)
for k in range(3): bass(OUTRO + k, 'riff', vel=79)
bass(OUTRO + 3, 'hold', vel=79)

# ---------------- drums ----------------
DR = Drums(Q); dh = make_dh(DR)
def beat(bar, kind, crash=False, fill=False):
    b0 = BS(bar); v = bar % 3
    if bl(bar) == 12:             # stall: hit 1 together, silence, then a pickup on beat 3 restarts the engine (anacrusis)
        drow(DR, bar, {K_: 'x...........', CRASH: 'x...........', SN: '........g.ho'}); return
    rows = {'verse': {K_: ['x.....o.x.......', 'x.....o.x.o.....', 'x.......x..o....'][v], SN: '....x.......x...', HAT: 'o.h.o.h.o.h.o.h.'},
            'pre': {K_: 'x.......x.......', SN: '....x.......x...', T3: 'o.o.o.o.o.o.o.o.'},
            'chorus': {K_: ['x.....o.x.o.....', 'x.....o.x.....o.', 'x.o...o.x.o.....'][v], SN: '....x.......x...', RIDE: 'o.h.o.h.o.h.o.h.', OHAT: '..............h.'},
            'riff': {K_: 'x.....o.x.o.....', SN: '....x.......x..g', HAT: 'o.hho.h.o.hho.h.'},
            'bridge': {K_: 'o.......o.......', T3: '....o.......o...', RIDE: 'h...h...h...h...'},
            'soft': {K_: 'o.......o.......', SS: '....g.......g...', HAT: 'g...g...g...g...'}}[kind]
    if fill:
        rows = {g: p[:12] for g, p in rows.items()}; rows[SN] = rows.get(SN, '')[:12] + 'oxx.'; rows[T1] = '............' + '...x'
    drow(DR, bar, rows)
    if crash: dh(b0, CRASH, 111)
for k in range(8): beat(INTRO + k, 'soft' if k < 4 else 'riff', crash=(k == 4), fill=(k == 7))
for b0 in (V1, V2):
    for k in range(12): beat(b0 + k, 'soft' if (b0 == V1 and k < 4) else 'verse', crash=(k == 0 and b0 == V2))
for b0 in (P1, P2):
    for k in range(4): beat(b0 + k, 'pre', fill=(k == 3))
for b0, n in ((C1, 8), (C2, 8), (CF, 16)):
    for k in range(n): beat(b0 + k, 'chorus', crash=(k % 4 == 0), fill=(k == n - 1))
for k in range(4): beat(POST + k, 'riff', crash=(k == 0), fill=(k == 3))
for k in range(8): beat(SOLO + k, 'chorus' if k >= 4 else 'riff', crash=(k in (0, 4)), fill=(k == 7))
for k in range(8): beat(BRG + k, 'bridge' if k < 4 else 'verse', crash=(k == 4))
for k in range(4): beat(TAG + k, 'chorus', crash=(k == 0))
for k in range(3): beat(OUTRO + k, 'soft')
dh(BS(OUTRO + 3), [K_, CRASH], 95)

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Learner Plates', TEMPO,
      [(ac, 25, 0, False, 0), (el, 29, 1, False, 0), (ld, 27, 2, False, 0), (ba, 33, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
