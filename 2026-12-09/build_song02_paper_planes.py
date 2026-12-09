"""Song 02 (2026-12-09): 'Ninth Floor Airmail' - upbeat pop rock: sixteenth-note strum permutations with three loudness
levels, tresillo (3+3+2) pushes and early chord changes in the chorus, stop-time pre-chorus, glockenspiel paper-plane motif.
Eb major (Eb F G Ab Bb C D), 150 BPM, 4/4, 112 bars = 2:59.2.
Acoustic in standard tuning with CAPO 1 playing D-shapes (D G A Bm Em sound Eb Ab Bb Cm Fm; track.offset = 1);
electric, lead and 4-string bass in standard tuning at sounding pitch; glockenspiel on a high staff.
Story: a kid on the 9th floor of a hospital sends paper planes with notes to a kid in the flats across the street; planes
come back; the nurses and old Kovac in bed four fold them too; on discharge day the whole street's windows are full of planes.
Engine: plain sixteenth-slot engine (gpcore.render), no tuplets."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write

TEMPO = 150
SCALE = [3, 5, 7, 8, 10, 0, 2]
STD = [64, 59, 55, 50, 45, 40]
GLK = [76, 71, 67, 62, 57, 52]
BASS = [43, 38, 33, 28]
CAPO = 1
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '02_Ninth_Floor_Airmail_pop-rock_Eb-major_std-capo1.gp5')
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro (glockenspiel motif)', 8)             # 1
sec('Verse 1 (ninth floor)', 8)                  # 9
sec('Pre-chorus 1 (stop-time)', 4)               # 17
sec('Chorus 1 (tresillo pushes)', 8)             # 21
sec('Turnaround 1', 4)                           # 29
sec('Verse 2 (a plane comes back)', 8)           # 33
sec('Pre-chorus 2 (stop-time)', 4)               # 41
sec('Chorus 2', 8)                               # 45
sec('Turnaround 2', 4)                           # 53
sec('Instrumental (motif on lead guitar)', 8)    # 57
sec('Verse 3 (the whole ward folds)', 8)         # 65
sec('Bridge (discharge day, half-time)', 8)      # 73
sec('Pre-chorus 3 (stop-time)', 4)               # 81
sec('Final chorus x2 (the street of planes)', 16)  # 85
sec('Outro', 12)                                 # 101
NB = len(gpcore.BARS); assert NB == 112
INTRO, V1, P1, C1, T1, V2, P2, C2, T2, INS, V3, BR, P3, CF, OUTRO = SEC.values()
def bs(bar): return gpcore.BARS[bar - 1]['start']

# ---------------- harmony; the chorus changes arrive early on the 'and of 4' (slot 14) of every odd bar ----------------
H = {}
def plain(b0, lst):
    for i, c in enumerate(lst): H[b0 + i] = [(0, c)]
def pushed(b0, lst):
    for i, c in enumerate(lst):
        H[b0 + i] = [(0, c)] + ([(14, lst[i + 1])] if i % 2 == 0 and i + 1 < len(lst) else [])
VERSE_H = ['Eb', 'Bb', 'Cm', 'Ab', 'Eb', 'Bb', 'Cm', 'Ab']
PRE_H = ['Fm', 'Ab', 'Bb', 'Bb']
CHOR_H = ['Eb', 'Ab', 'Cm', 'Bb', 'Eb', 'Ab', 'Bb', 'Eb']
TURN_H = ['Eb', 'Ab', 'Cm', 'Bb']
pushed(INTRO, CHOR_H); plain(V1, VERSE_H); plain(P1, PRE_H); pushed(C1, CHOR_H); pushed(T1, TURN_H)
plain(V2, VERSE_H); plain(P2, PRE_H); pushed(C2, CHOR_H); pushed(T2, TURN_H); pushed(INS, CHOR_H)
plain(V3, VERSE_H); plain(BR, ['Cm', 'Ab', 'Eb', 'Bb', 'Cm', 'Ab', 'Fm', 'Bb']); plain(P3, PRE_H)
pushed(CF, CHOR_H); pushed(CF + 8, CHOR_H)
pushed(OUTRO, CHOR_H); plain(OUTRO + 8, ['Eb', 'Ab', 'Bb', 'Eb'])
assert len(H) == NB
def chord_at(bar, slot):
    cur = H[bar][0][1]
    for s_, c in H[bar]:
        if s_ <= slot: cur = c
    return cur
ROOT = {'Eb': 3, 'Ab': 8, 'Bb': 10, 'Cm': 0, 'Fm': 5}
FIFTH = {k: (v + 7) % 12 for k, v in ROOT.items()}
TONES = {'Eb': {3, 7, 10}, 'Ab': {8, 0, 3}, 'Bb': {10, 2, 5}, 'Cm': {0, 3, 7}, 'Fm': {5, 8, 0}}

ac = TrackBuilder(STD, 'Acoustic Guitar (capo 1)')
eg = TrackBuilder(STD, 'Electric Guitar')
lg = TrackBuilder(STD, 'Lead Guitar')
gl = TrackBuilder(GLK, 'Glockenspiel')
ba = TrackBuilder(BASS, 'Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 10, 3); lh = Hand(lg, 0, 17, 8); gh = Hand(gl, 0, 14, 3)
V = Voice(vo, Hand(vo, 0, 14, 5))

# acoustic D-family shapes relative to the capo (high string first); top notes G4 Ab4 F4 G4 F4 = a small line
AC = {'Eb': [2, 3, 2, 0, 'x', 'x'], 'Ab': [3, 0, 0, 0, 2, 3], 'Bb': [0, 2, 2, 2, 0, 'x'],
      'Cm': [2, 3, 4, 4, 2, 'x'], 'Fm': [0, 0, 0, 2, 2, 0]}
PW = {'Eb': [(5, 6), (4, 8), (3, 8)], 'Ab': [(6, 4), (5, 6), (4, 6)], 'Bb': [(6, 6), (5, 8), (4, 8)],
      'Cm': [(5, 3), (4, 5), (3, 5)], 'Fm': [(6, 1), (5, 3), (4, 3)]}
VEL = {'X': 127, 'x': 95, 'g': 63, 'p': 95}

def strum_section(b0, pats, scale=1.0):
    """pats: one 16-char string per bar. X accent (all strings), x medium (top four), g ghost (top three),
    '-' the previous strum keeps ringing (also across the barline), '.' rest."""
    s = ''.join(pats)
    for i, c in enumerate(s):
        if c in '-.': continue
        j = i + 1
        while j < len(s) and s[j] == '-': j += 1
        bar = b0 + i // 16; slot = i % 16
        chd = chord_at(bar, slot)
        notes = ac.shape(AC[chd])
        if c == 'x': notes = sorted(notes)[:4]
        if c == 'g': notes = sorted(notes)[:3]
        kw = dict(ring=True, accent=(c == 'X'))
        if slot == 0 or any(s_ == slot for s_, _ in H[bar]): kw['text'] = chd
        ac.put(bs(b0) + i, j - i, notes, int(VEL[c] * scale), **kw)

def power_section(b0, pats, scale=1.0):
    s = ''.join(pats)
    for i, c in enumerate(s):
        if c in '-.': continue
        j = i + 1
        while j < len(s) and s[j] == '-': j += 1
        bar = b0 + i // 16; chd = chord_at(bar, i % 16)
        notes = [(st, f, 'normal') for st, f in PW[chd]]
        if c == 'p': notes = notes[:2]
        eg.put(bs(b0) + i, j - i, notes, int(VEL[c] * scale), palm=(c == 'p'), accent=(c == 'X'))

SCALE_PCS = set(SCALE)
def bass_bar(bar, tmpl, vel=111):
    """rhythm written by hand per bar; R root, 5 fifth, O octave, N next chord's root (an early change),
    A approach (scale step into the next chord's root that is not a half step from the chord sounding now)"""
    nb = bar + 1 if bar < NB else bar
    for i, c in enumerate(tmpl):
        if c in '-.': continue
        j = i + 1
        while j < len(tmpl) and tmpl[j] == '-': j += 1
        chd = chord_at(bar, i)
        lo = 29   # keep roots between F1 and E2 (one small range)
        def reg(pc): return [m for m in range(lo, lo + 12) if m % 12 == pc][0]
        if c == 'R': m = reg(ROOT[chd])
        elif c == '5': m = reg(FIFTH[chd]); m = m if m <= reg(ROOT[chd]) + 7 else m - 12
        elif c == 'O': m = reg(ROOT[chd]) + 12
        elif c == 'N': m = reg(ROOT[chord_at(nb, 0)])
        elif c == 'A':
            tgt = reg(ROOT[chord_at(nb, 0)]); cur = TONES[chd]; best = None
            for d in (-1, 1, -2, 2):
                m2 = tgt + d
                if m2 % 12 in SCALE_PCS and not any((m2 - t) % 12 in (1, 11) for t in cur) and m2 >= 28:
                    best = m2; break
            m = best if best is not None else reg(ROOT[chd])
        ba.put(bs(bar) + i, j - i, [bh(m)], vel if c in 'RN' else vel - 16)

K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1_, T2_, T3_, TAMB = 36, 38, 37, 42, 46, 51, 49, 48, 45, 41, 54
DR = Drums(4)
def dpat(bar, rows):
    for gm, pat in rows.items():
        for i, c in enumerate(pat):
            if c in '.-': continue
            DR.hit(bs(bar) + i, gm, VEL.get(c, 95))
FILL = {SN: '............xxXX', T1_: '........x.x.....'}

def sing(bar, toks, text):
    V.sing([(bs(bar) + p, ln, m) for p, ln, m in toks], text)
def gline(tb, hand, bar, toks, vel=95):
    for p, ln, m in toks: tb.put(bs(bar) + p, ln, [hand(m)], vel)

# ---------------- the motif ("paper plane"): rises G-Bb-C-Eb in a 3+3+2 rhythm, then glides down C-Bb ----------------
MOTIF = [(0, 3, 'G4'), (3, 3, 'Bb4'), (6, 2, 'C5'), (8, 2, 'Eb5'), (10, 2, 'C5'), (12, 4, 'Bb4')]
L2R = [(0, 3, 'G4'), (3, 3, 'G4'), (6, 2, 'Bb4'), (8, 2, 'C5'), (10, 2, 'Bb4'), (12, 6, 'F4')]     # answer: falls
L4R = [(0, 3, 'D5'), (3, 3, 'C5'), (6, 2, 'Bb4'), (8, 4, 'Bb4'), (12, 2, 'C5'), (14, 10, 'Eb5')]   # closes on the pushed Eb
GANS = {1: [(4, 2, 'Eb5'), (6, 2, 'F5'), (8, 8, 'C5')], 3: [(4, 2, 'D5'), (6, 2, 'C5'), (8, 8, 'Bb4')],
        5: [(4, 2, 'C5'), (6, 2, 'Eb5'), (8, 8, 'Ab5')], 7: [(4, 3, 'G5'), (7, 3, 'F5'), (10, 6, 'Eb5')]}

# ---------------- strum patterns (sixteenth-note permutations, three loudness levels) ----------------
# verse cells per beat: '1 . . a' / gallop '1 . & a' / reverse gallop '1 e & .' / '. e & a'
VS = ['X--gx-gxX--gxgx-', 'x-g-x--gX-gx-gXg', 'X--gx-gxX-g-x-gx', 'x-g-x--gX-gxX-g-']
VS_SOFT = ['X-------x--gx-g-', 'x-------X--gx-g-']
CS_ODD, CS_EVEN = 'X-gX-gX-x-gxg-X-', '--gX-gX-x-gxg-x-'   # accents on 3+3+2; the X on slot 14 is the early change
STOP = 'X...............'
STOP4 = 'X.......x-x-xxXx'

def chorus_strum(b0, n=8, scale=1.0):
    strum_section(b0, [CS_ODD if k % 2 == 0 else CS_EVEN for k in range(n)], scale)
def chorus_band(b0, n=8, eg_on=True):
    for k in range(n):
        bar = b0 + k
        if k % 2 == 0:
            bass_bar(bar, 'R--R--R-5---R-N-')
            dpat(bar, {K_: 'x..x..x.x.....x.', SN: '....X.......X...', OHAT: 'x.x.x.x.x.x.x.x.', **({CRASH: 'X...............'} if k % 4 == 0 else {})})
        else:
            bass_bar(bar, '---R--R-5---R-A-' if k < n - 1 else '---R--R-5---R---')
            dpat(bar, {K_: '...x..x.x.......', SN: '....X.......X...', OHAT: 'x.x.x.x.x.x.x.x.'} if k < n - 1 else
                 {K_: '...x..x.x.......', SN: '....X.......xxXX', OHAT: 'x.x.x.x.x.......'})
    if eg_on: power_section(b0, ['X..X..X.x-----X-' if k % 2 == 0 else '---X..X.x-------' for k in range(n)])

# ================= Intro 1-8 =================
strum_section(INTRO, ['X-gX-gX-x-gxg-X-', '--gX-gX-x-gxg-x-'] * 4, 0.85)
for k in (0, 2, 4): gline(gl, gh, INTRO + k, MOTIF)
gline(gl, gh, INTRO + 6, L4R[:-1] + [(14, 10, 'Eb5')])
for k in (1, 3, 5): gline(gl, gh, INTRO + k, GANS[k])
for k in range(8):
    bar = INTRO + k
    if k < 4:
        bass_bar(bar, 'R-------........' if k % 2 == 0 else '--------R---....')
        dpat(bar, {HAT: 'x.x.x.x.x.x.x.x.', K_: 'x...............'})
    else:
        bass_bar(bar, 'R--R--R-5---R-N-' if k % 2 == 0 else '---R--R-5---R---')
        dpat(bar, {K_: 'x..x..x.x.......', SN: '....x.......x...', HAT: 'x.x.x.x.x.x.x.x.', **({CRASH: 'X...............'} if k == 4 else {})})
        if k == 7: dpat(bar, FILL)
power_section(INTRO + 4, ['x..x..x.........', '................', 'x..x..x.........', '................'])

# ================= Verses =================
VM = {1: [(0, 2, 'Bb4'), (2, 4, 'G4'), (8, 2, 'G4'), (10, 2, 'F4'), (12, 2, 'Eb4'), (14, 2, 'G4'), (16, 6, 'F4')],
      2: [(0, 2, 'G4'), (2, 2, 'G4'), (4, 2, 'Eb4'), (6, 4, 'G4'), (10, 2, 'F4'), (12, 2, 'Eb4'), (16, 6, 'C4')],
      3: [(0, 2, 'Bb4'), (2, 4, 'Bb4'), (6, 2, 'G4'), (8, 4, 'Bb4'), (12, 2, 'C5'), (14, 2, 'Bb4'), (16, 6, 'D5')],
      4: [(0, 3, 'C5'), (3, 3, 'Bb4'), (6, 2, 'G4'), (8, 2, 'G4'), (10, 2, 'F4'), (12, 2, 'Eb4'), (16, 8, 'Eb4')]}
def verse(b0, lines, eg_style, drums_style):
    strum_section(b0, VS + VS if drums_style != 'soft' else VS_SOFT * 4, 1.0 if drums_style != 'soft' else 0.8)
    for k in range(8):
        bar = b0 + k
        bass_bar(bar, 'R-----5-R-----A-' if drums_style != 'soft' or k % 2 else 'R-------5-------')
        if drums_style == 'light':
            dpat(bar, {K_: 'x.....x.x.......' if k < 4 else 'x.....x.x.x.....', SS: '....x.......x...', HAT: 'x.x.x.x.x.x.x.x.' if k % 4 != 3 else 'x.x.x.x.x.x.x...', OHAT: '..............x.' if k % 4 == 3 else '................'})
        elif drums_style == 'full':
            dpat(bar, {K_: 'x.....x.x.....x.' if k % 2 == 0 else 'x.....x.x.......', SN: '....x.......x...' if k % 4 != 3 else '....x.......x..g', HAT: 'xgxgxgxgxgxgxgxg'})
        else:
            dpat(bar, {K_: 'x.......x.......' if k % 2 == 0 else 'x.....x.x.......', SS: '........x.......' if k < 4 else '....x.......x...',
                       RIDE: 'x...x...x...x...' if k < 4 else 'x.x.x.x.x.x.x.x.'})
        if k == 7: dpat(bar, FILL)
    if eg_style == 'half':
        power_section(b0 + 4, ['p.p.p...p.p.p...'] * 4)
    elif eg_style == 'full':
        power_section(b0, ['X-----..p.p.p...'] * 4 + ['p.p.p...p.p.pXp.'] * 4)
    else:
        power_section(b0, ['x---------------'] * 8, 0.8)
    for i, (txt) in enumerate(lines):
        sing(b0 + 2 * i, VM[i + 1], txt)
verse(V1, ['Ninth floor, bed by the win-dow', 'tubes and a tray and a view', 'I fold my note in a plane', 'throw it to some-one like you'], 'half', 'light')
verse(V2, ['Next day it comes fly-ing back', 'drawn on the wing is a sun', 'get well in green felt-tip pen', 'your friend in flat nine-ty-one'], 'full', 'full')
verse(V3, ['Nur-ses fold them on their break', 'Ko-vac in bed four folds too', 'ev-ery night a squad-ron flies', 'an-swers come back by sun-rise'], 'soft', 'soft')

# ================= Pre-choruses: stop-time (one hit on beat 1, the voice fills the gaps) =================
PM = [[(4, 2, 'C5'), (6, 2, 'C5'), (8, 2, 'Ab4'), (10, 6, 'F4')],
      [(4, 2, 'C5'), (6, 2, 'C5'), (8, 2, 'Eb5'), (10, 6, 'C5')],
      [(4, 2, 'D5'), (6, 2, 'C5'), (8, 4, 'D5'), (12, 2, 'Bb4'), (14, 2, 'C5'), (16, 2, 'D5'), (18, 6, 'F5')]]
def pre(b0, l1, l2, l3):
    strum_section(b0, [STOP, STOP, STOP, STOP4])
    power_section(b0, [STOP, STOP, STOP, 'X.......p.p.pppp'])
    for k in range(4):
        bar = b0 + k
        bass_bar(bar, 'R...............' if k < 3 else 'R.......R-R-R-A-')
        dpat(bar, {K_: 'X...............', CRASH: 'X...............'} if k < 3 else
             {K_: 'X.......x...x...', CRASH: 'X...............', SN: '........x.x.xxXX'})
    sing(b0, PM[0], l1); sing(b0 + 1, PM[1], l2); sing(b0 + 2, PM[2], l3)
pre(P1, 'Plane af-ter plane', 'day af-ter day', 'back and forth a-cross the air')
pre(P2, 'Wing af-ter wing', 'word af-ter word', 'back and forth a-cross the air')
pre(P3, 'Hun-dreds of them', 'white in the sun', 'back and forth a-cross the air')

# ================= Choruses =================
def chorus_vocal(b0, l1, l2, l3, l4):
    sing(b0, MOTIF, l1); sing(b0 + 2, L2R, l2); sing(b0 + 4, MOTIF, l3); sing(b0 + 6, L4R, l4)
    for k in (1, 3, 5): gline(gl, gh, b0 + k, GANS[k], 79)
for b0, l2 in ((C1, 'wings made of words I write'), (C2, 'draw-ings of kites in flight')):
    chorus_strum(b0); chorus_band(b0)
    chorus_vocal(b0, 'Send it a-cross the street', l2, 'send it a-cross the street', 'land on your sill to-night')

# ================= Turnarounds: the motif on glockenspiel, tresillo stabs =================
for b0 in (T1, T2):
    strum_section(b0, [CS_ODD, CS_EVEN, CS_ODD, '--gX-gX-x-gxX---'], 0.9)
    power_section(b0, ['X..X..X.........', '................', 'X..X..X.........', '........x.x.X-X-'])
    gline(gl, gh, b0, MOTIF); gline(gl, gh, b0 + 1, GANS[1]); gline(gl, gh, b0 + 2, [(0, 3, 'G5'), (3, 3, 'Eb5'), (6, 2, 'C5'), (8, 8, 'G4')])
    for k in range(4):
        bar = b0 + k
        bass_bar(bar, ['R--R--R-5---R-N-', '---R--R-5---R-A-', 'R--R--R-5---R-N-', '---R--R-R-R-R-A-'][k])
        dpat(bar, {K_: 'x..x..x.........', SN: '....x.......x...', HAT: 'x.x.x.x.x.x.x.x.'} if k < 3 else {K_: 'x..x..x.........', **FILL})

# ================= Instrumental 57-64: the motif developed on lead guitar over the chorus groove =================
chorus_strum(INS, scale=0.85); chorus_band(INS, eg_on=False)
power_section(INS, ['x..x..x.........' if k % 2 == 0 else '................' for k in range(8)], 0.8)
SOLO = {0: MOTIF, 1: [(3, 3, 'C5'), (6, 2, 'Eb5'), (8, 4, 'F5'), (12, 4, 'Eb5')],
        2: [(0, 3, 'G5'), (3, 3, 'G5'), (6, 2, 'Eb5'), (8, 2, 'C5'), (10, 2, 'Bb4'), (12, 6, 'G4')],
        3: [(4, 2, 'F4'), (6, 2, 'Bb4'), (8, 2, 'D5'), (10, 2, 'F5'), (12, 4, 'D5')],
        4: [(0, 3, 'Eb5'), (3, 3, 'G5'), (6, 2, 'F5'), (8, 2, 'Eb5'), (10, 2, 'C5'), (12, 4, 'Bb4')],
        5: [(3, 3, 'C5'), (6, 2, 'Eb5'), (8, 8, 'Ab5')],
        6: [(0, 3, 'F5'), (3, 3, 'D5'), (6, 2, 'Bb4'), (8, 4, 'C5'), (12, 2, 'D5'), (14, 10, 'Eb5')], 7: []}
for k in range(8): gline(lg, lh, INS + k, SOLO[k], 111)

# ================= Bridge 73-80: discharge day (half-time, the band thins out) =================
strum_section(BR, ['X-------x-------', 'X-------x--gx-g-'] * 4, 0.8)
for k in range(8):
    bar = BR + k
    bass_bar(bar, 'R-------5-----A-' if k % 2 else 'R-----------5---')
    dpat(bar, {K_: 'x.........x.....', SS if k < 4 else SN: '........x.......', HAT if k < 4 else RIDE: 'x...x...x...x...'})
    if k == 7: dpat(bar, FILL)
power_section(BR + 4, ['X---------------'] * 4, 0.8)
BM = [[(0, 4, 'G4'), (4, 4, 'G4'), (8, 4, 'Eb4'), (12, 4, 'Eb4'), (16, 4, 'C5'), (20, 4, 'Bb4'), (24, 8, 'Ab4')],
      [(0, 4, 'G4'), (4, 4, 'G4'), (8, 4, 'Bb4'), (12, 4, 'Bb4'), (16, 4, 'D5'), (20, 4, 'C5'), (24, 8, 'Bb4')],
      [(0, 4, 'G4'), (4, 4, 'Eb4'), (8, 4, 'G4'), (12, 4, 'C5'), (16, 4, 'C5'), (20, 4, 'Eb5'), (24, 8, 'C5')],
      [(0, 4, 'F4'), (4, 4, 'Ab4'), (8, 4, 'C5'), (12, 4, 'C5'), (16, 4, 'D5'), (20, 4, 'C5'), (24, 8, 'Bb4')]]
for i, txt in enumerate(['Doc-tor says I\'m go-ing home', 'but no plane came back to-day', 'then I step out-side the door', 'and the whole street\'s made of wings']):
    sing(BR + 2 * i, BM[i], txt.replace("'", ''))
gline(gl, gh, BR + 6, [(0, 4, 'C6'), (4, 4, 'Ab5'), (8, 8, 'F5')], 63)

# ================= Final chorus x2 85-100 =================
for half in (0, 8):
    chorus_strum(CF + half); chorus_band(CF + half)
chorus_vocal(CF, 'Send it a-cross the street', 'wings made of words I write', 'send it a-cross the street', 'land on your sill to-night')
chorus_vocal(CF + 8, 'Pa-per planes, pa-per planes', 'fill-ing the street out-side', 'send it a-cross the street', 'I\'m go-ing home to-night'.replace("'", ''))
for k, toks in {1: [(4, 4, 'Eb5'), (8, 8, 'C5')], 3: [(4, 4, 'D5'), (8, 8, 'F5')], 9: [(4, 4, 'Eb5'), (8, 8, 'Ab5')], 11: [(4, 4, 'F5'), (8, 8, 'D5')]}.items():
    gline(lg, lh, CF + k, toks, 95)

# ================= Outro 101-112 =================
strum_section(OUTRO, [CS_ODD if k % 2 == 0 else CS_EVEN for k in range(8)] + ['X-gX-gX-x-gxg-x-', 'X-gX-gX-x-gxg-x-', 'X-gX-gX-x-gxX---', 'X---------------'], 0.9)
for k in range(12):
    bar = OUTRO + k
    if k < 8:
        bass_bar(bar, 'R--R--R-5---R-N-' if k % 2 == 0 else ('---R--R-5---R-A-' if k < 7 else '---R--R-5---R-A-'))
        dpat(bar, {K_: 'x..x..x.x.......' if k % 2 == 0 else '...x..x.x.....x.', SN: '....x.......x...',
                   HAT if k < 4 else RIDE: 'x.x.x.x.x.x.x.x.', **({CRASH: 'X...............'} if k in (0, 4) else {})})
        if k == 7: dpat(bar, {T1_: '........x.x.....', SN: '............xxXX'})
    elif k < 11:
        bass_bar(bar, 'R--R--R-5-------' if k < 10 else 'R--R--R-5---R-A-')
        dpat(bar, {K_: 'x..x..x.........', SS: '....x.......x...', RIDE: 'x...x...x...x...'})
    else:
        bass_bar(bar, 'R---------------'); dpat(bar, {K_: 'X...............', CRASH: 'X...............'})
power_section(OUTRO, ['x..x..x.........' if k % 2 == 0 else '................' for k in range(8)] + ['................'] * 3 + ['X---------------'])
sing(OUTRO, MOTIF, 'send it a-cross the street'); sing(OUTRO + 6, L4R, 'all the way home to-night')
gline(gl, gh, OUTRO + 2, [(0, 3, 'G5'), (3, 3, 'Eb5'), (6, 2, 'C5'), (8, 8, 'G4')])
gline(gl, gh, OUTRO + 4, MOTIF); gline(gl, gh, OUTRO + 8, MOTIF)
gline(gl, gh, OUTRO + 10, [(0, 3, 'G4'), (3, 3, 'Bb4'), (6, 2, 'C5'), (8, 8, 'F5')]); gline(gl, gh, OUTRO + 11, [(0, 16, 'G5')], 79)

DR.flush(dr, gpcore.cursor, mix=False)
write(OUT, 'Ninth Floor Airmail', TEMPO,
      [(ac, 25, 0, False, CAPO), (eg, 29, 1, False, 0), (lg, 29, 2, False, 0), (gl, 9, 3, False, 0), (ba, 33, 4, False, 0), (vo, 53, 5, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(6, V.text()), mix=False,
      extra_cfg=dict(bass_track=5, rhythm_tracks=[1, 2], drum_track=7, vocal=True))
print(SEC, 'syllables', V.count)
