"""Song 02 (2026-12-13): 'Last Skate at the Rollerdrome' - pop rock storytelling waltz (rock waltz in 3/4).
Db major (Db Eb F Gb Ab Bb C). 144 BPM, 3/4 throughout (simple triple: three pulses, each split in two), 144 bars = 3:00.0.
Acoustic in standard with capo 1 (C, G, Am, F, Dm, Em shapes sound Db, Ab, Bbm, Gb, Ebm, Fm; track.offset = 1);
a second acoustic in NASHVILLE tuning (E3 A3 D4 G4 B3 E4 - the four low strings an octave up) with capo 1 for the chime;
overdriven electric (standard, triads on the top strings), rink organ, 4-string bass, vocal, drums.
Story: the Starlite Rollerdrome closes after fifty years. Rosa laces up her skates on the last night; in 1974 Tomás couldn't
skate, spent the night on the wall, then the organ played a waltz and he fell at her feet. Tonight her granddaughter Ana
takes her hand for the last couples skate, and the lights go down.
Theme ('round and round'): quarter, quarter, quarter | half, quarter | dotted half - the organ plays it in the intro, the voice
sings it as the chorus hook, the organ answers it in the chorus gaps and closes the song with it.
Engine: gpcore sixteenth slots (3/4 bar = 12 slots, beat = 4)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from voicing import chord_notes
from day09kit import N, Hand, Drums, Voice, write

TEMPO = 144
SCALE = [1, 3, 5, 6, 8, 10, 0]                   # Db Eb F Gb Ab Bb C
STD = [64, 59, 55, 50, 45, 40]
NASH = [64, 59, 67, 62, 57, 52]                  # Nashville: strings 3-6 an octave up
BASS = [43, 38, 33, 28]
ORG = [84, 79, 74, 69, 64, 59]
CAPO = 1
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '02_Last_Skate_at_the_Rollerdrome_pop-rock-waltz_D-flat-major_3-4_nashville.gp5')
M = '3/4'
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n, M) // 12 + 1
sec('Intro (the rink organ)', 8)                       # 1
sec('Verse 1 (closing Sunday)', 16)                    # 9
sec('Pre-chorus 1', 8)                                 # 25
sec('Chorus 1', 16)                                    # 33
sec('Verse 2 (1974)', 16)                              # 49
sec('Pre-chorus 2', 8)                                 # 65
sec('Chorus 2', 16)                                    # 73
sec('Bridge: mirror ball (4-beat figures over 3/4)', 16)   # 89
sec('Last couples skate', 8)                           # 105
sec('Final chorus', 16)                                # 113
sec('Outro (lights down)', 16)                         # 129
NB = len(gpcore.BARS); assert NB == 144
INTRO, V1, P1, C1, V2, P2, C2, BR, LCS, CF, OUTRO = SEC.values()
def bs(bar): return gpcore.BARS[bar - 1]['start']

ac = TrackBuilder(STD, 'Acoustic Guitar (capo 1)')
na = TrackBuilder(NASH, 'Nashville Acoustic (capo 1)')
el = TrackBuilder(STD, 'Electric Guitar')
og = TrackBuilder(ORG, 'Rink Organ')
ba = TrackBuilder(BASS, 'Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
V = Voice(vo, Hand(vo, 0, 14, 4))
oh = Hand(og, 0, 20, 5); bh = Hand(ba, 0, 9, 3)

# shapes relative to the capo (high -> low); sounding chord in the key
SHP = {'Db': [0, 1, 0, 2, 3, 'x'], 'Ab': [3, 0, 0, 0, 2, 3], 'Bbm': [0, 1, 2, 2, 0, 'x'], 'Gb': [1, 1, 2, 3, 'x', 'x'],
       'Ebm': [1, 3, 2, 0, 'x', 'x'], 'Fm': [0, 0, 0, 2, 2, 0], 'Dbadd9': [0, 3, 0, 2, 3, 'x'], 'Ab/C': [3, 0, 0, 0, 2, 'x']}
AS = {k: ac.shape(v) for k, v in SHP.items()}
NS = {k: na.shape(v) for k, v in SHP.items()}
ES = {'Db': el.shape([4, 6, 6, 'x', 'x', 'x']), 'Ab': el.shape([4, 4, 5, 6, 'x', 'x']), 'Bbm': el.shape([6, 6, 6, 'x', 'x', 'x']),
      'Gb': el.shape([2, 2, 3, 4, 'x', 'x']), 'Fm': el.shape([4, 6, 5, 'x', 'x', 'x']), 'Ebm': el.shape([6, 7, 8, 'x', 'x', 'x'])}
HSYM = {'Db': 'Db', 'Ab': 'Ab', 'Bbm': 'Bbm', 'Gb': 'Gb', 'Ebm': 'Ebm', 'Fm': 'Fm', 'Dbadd9': 'Dbadd9', 'Ab/C': 'Ab'}
ROOT = {'Db': 'Db2', 'Ab': 'Ab1', 'Bbm': 'Bb1', 'Gb': 'Gb1', 'Ebm': 'Eb2', 'Fm': 'F1', 'Dbadd9': 'Db2', 'Ab/C': 'C2'}
FIFTH = {'Db': 'Ab1', 'Ab': 'Eb2', 'Bbm': 'F1', 'Gb': 'Db2', 'Ebm': 'Bb1', 'Fm': 'C2', 'Dbadd9': 'Ab1', 'Ab/C': 'Eb2'}
H = {}
CH = {}                      # bar -> chord (one per bar; early changes are recorded in H)
def setc(b0, lst):
    for k, c in enumerate(lst): CH[b0 + k] = c; H[b0 + k] = [(0, HSYM[c])]

# ---------------- part helpers ----------------
VEL = {'X': 111, 'x': 79, 'g': 47}
def strum(bar, pat, early=None, tb=ac, shapes=AS, vscale=0):
    """pat: 12 chars (one per 16th): X accent (all strings), x medium (top four), g ghost (top three), '-' hold, '.' rest.
    early: (slot, chord) = the next chord arrives early (RRG L12, syncopated chord change)."""
    ch = CH[bar]; first = True
    for i, c in enumerate(pat):
        if c in '-.': continue
        cc = early[1] if early and i >= early[0] else ch
        n = len(pat[i + 1:]) - len(pat[i + 1:].lstrip('-')) + 1
        sh = sorted(shapes[cc], key=lambda x: x[0])
        notes = sh if c == 'X' else (sh[:4] if c == 'x' else sh[:3])
        e = tb.put(bs(bar) + i, n, notes, min(127, VEL[c] + vscale), ring=True)
        if first or (early and i == early[0]): e['text'] = HSYM[cc]; first = False
    if early: H[bar] = [(0, HSYM[ch]), (early[0], HSYM[early[1]])]
def chime(bar, pat=((0, 'p'), (3, 3), (6, 2), (8, 1), (10, 2)), vel=79):
    """Nashville picking: pinch (lowest note + string 1) then single strings; dotted-8th spacing first (3 against 4 in small doses)"""
    sh = {s_: (s_, f, t) for s_, f, t in NS[CH[bar]]}; low = max(sh)
    for p, s_ in pat:
        nts = [sh[low], sh[1]] if s_ == 'p' else ([sh[s_]] if s_ in sh else [])
        if nts: na.put(bs(bar) + p, 2 if p < 10 else 2, nts, vel + (16 if s_ == 'p' else 0), ring=True)
def stabs(bar, vel=95):
    """electric: waltz 'chick-chick' on beats 2 and 3 (bass takes beat 1)"""
    for p in (4, 8): el.put(bs(bar) + p, 2, ES[HSYM[CH[bar]] if HSYM[CH[bar]] in ES else 'Db'], vel, stacc=True)
def oline(bar, toks, vel=95, **kw):
    for p, ln, m in toks: og.put(bs(bar) + p, ln, [oh(m)], vel, ring=False, **kw)
def sing(bar, toks, text): V.sing([(bs(bar) + p, ln, m) for p, ln, m in toks], text)

# bass: 'waltz' (root dotted half, then 5th + approach on the last eighth), 'drive' (root, root on the '&' of 2, 5th on 3)
APPR = []
def bass_bar(bar, mode='waltz'):
    ch = CH[bar]; nxt = CH.get(bar + 1, ch); b0 = bs(bar)
    second = bar > 1 and CH.get(bar - 1) == ch
    r, f = ROOT[ch], FIFTH[ch]
    if mode == 'waltz':
        if not second: ba.put(b0, 12, [bh(r)], 95)
        else:
            ba.put(b0, 8, [bh(f)], 79); ba.put(b0 + 8, 2, [bh(f)], 79); APPR.append(bar)
    elif mode == 'drive':
        ba.put(b0, 6, [bh(r if not second else f)], 111); ba.put(b0 + 6, 2, [bh(r if not second else f)], 79)
        ba.put(b0 + 8, 2, [bh(f if not second else r)], 95); ba.put(b0 + 10, 2, [bh(f if not second else r)], 79)
        if second: APPR.append(bar)
    elif mode == 'long':
        ba.put(b0, 12, [bh(r)], 79)

# ---------------- the theme ----------------
THEME_A = [(0, 4, 'Ab4'), (4, 4, 'Bb4'), (8, 4, 'Db5'), (12, 8, 'F5'), (20, 4, 'Eb5'), (24, 12, 'Eb5'), (36, 8, 'C5'), (44, 4, 'Bb4')]
THEME_B = [(0, 4, 'Db5'), (4, 4, 'Eb5'), (8, 4, 'F5'), (12, 8, 'Db5'), (20, 4, 'Bb4'), (24, 12, 'Bb4'), (36, 12, 'C5')]
ANSWER = [(0, 4, 'Ab4'), (4, 4, 'Bb4'), (8, 4, 'C5'), (12, 12, 'Eb5')]          # organ answer in the chorus gaps (2 bars over Ab)
ANSWER_G = [(0, 4, 'Bb4'), (4, 4, 'Db5'), (8, 4, 'Eb5'), (12, 12, 'Db5')]       # over Gb

# ================= Intro 1-8 =================
setc(INTRO, ['Db', 'Db', 'Ab', 'Ab', 'Bbm', 'Bbm', 'Gb', 'Ab'])
oline(INTRO, THEME_A); oline(INTRO + 4, THEME_B)
for k in range(4): chime(INTRO + k, vel=63)
for k in range(4, 8):
    strum(INTRO + k, 'X---x-x-x-x-'); chime(INTRO + k, vel=63); bass_bar(INTRO + k, 'waltz')

# ================= Verses =================
VCH1 = ['Db', 'Db', 'Fm', 'Fm', 'Gb', 'Gb', 'Db', 'Db', 'Db', 'Db', 'Bbm', 'Bbm', 'Gb', 'Gb', 'Ab', 'Ab']
R7 = [0, 8, 12, 20, 24, 32, 36]; L7 = [8, 4, 8, 4, 8, 4, 10]
def line7(bar, pitches, text): sing(bar, list(zip(R7, L7, pitches)), text)
def verse(b0, lines, second=False):
    setc(b0, VCH1)
    for k in range(16):
        if not second and k < 8: strum(b0 + k, 'X---x-x-x-x-')
        else: strum(b0 + k, 'X-x-xgx-x-gx')
        if second: chime(b0 + k)
        bass_bar(b0 + k, 'waltz')
    P = [['Ab3', 'Ab3', 'Db4', 'Eb4', 'F4', 'Eb4', 'C4'], ['Bb3', 'Bb3', 'Db4', 'Eb4', 'F4', 'Eb4', 'Db4'],
         ['Ab3', 'Ab3', 'Db4', 'Eb4', 'F4', 'Db4', 'Bb3'], ['Bb3', 'Db4', 'Eb4', 'Db4', 'C4', 'Bb3', 'Ab3']]
    for k in range(4): line7(b0 + 4 * k, P[k], lines[k])
    # organ fills the last bar of each line (the voice holds its long note)
    for k in range(4):
        if second: oline(b0 + 4 * k + 3, [(4, 4, ['Ab4', 'F4', 'F4', 'Eb5'][k]), (8, 4, ['Bb4', 'Ab4', 'Db5', 'C5'][k])], vel=63)
verse(V1, ['Sign says clos-ing Sun-day night', 'fif-ty years of ne-on light', 'Ro-sa la-ces up her skates', 'and she\'s twen-ty-one a-gain'])
verse(V2, ['To-más could-n\'t skate at all', 'spent the first night on the wall', 'then the or-gan played a waltz', 'and he fell right at her feet'], second=True)

# ================= Pre-choruses (early chord changes on the '&' of 3, stop-time pickup in the last bar) =================
def pre(b0, la, lb):
    setc(b0, ['Bbm', 'Bbm', 'Gb', 'Gb', 'Ebm', 'Ebm', 'Ab', 'Ab'])
    nxt = {1: 'Gb', 3: 'Ebm', 5: 'Ab'}
    for k in range(8):
        if k in nxt: strum(b0 + k, 'X-x-x-x-x-X-', early=(10, nxt[k]), vscale=8 * (k // 2))
        elif k == 7: strum(b0 + k, 'X-x-X-......', vscale=16)
        else: strum(b0 + k, 'X-x-x-x-x-x-', vscale=8 * (k // 2))
        bass_bar(b0 + k, 'drive' if k >= 4 else 'waltz')
        chime(b0 + k, vel=63)
    sing(b0, [(0, 8, 'Db4'), (8, 4, 'Db4'), (12, 10, 'F4'), (24, 8, 'Gb4'), (32, 4, 'Eb4'), (36, 10, 'Db4')], la)   # 'ball' stops before the early Gb (no F/Gb rub)
    sing(b0 + 4, [(0, 8, 'Bb3'), (8, 4, 'Bb3'), (12, 8, 'Gb4'), (20, 4, 'Eb4'), (24, 8, 'Eb4'), (32, 4, 'C4'), (36, 8, 'Eb4')], lb)   # 'they' on Eb, not Db, under the early Ab
    for k in (1, 3, 5): ba.ev = [e for e in ba.ev if not (bs(b0 + k) + 8 <= e['start'] < bs(b0 + k) + 12)]
    for k, nx in nxt.items(): ba.put(bs(b0 + k) + 10, 2, [bh(ROOT[nx])], 95)        # the bass changes early with the guitar
    ba.ev = [e for e in ba.ev if not (bs(b0 + 7) + 8 <= e['start'] < bs(b0 + 8))]
pre(P1, 'Mir-ror ball, spin it slow', 'play the song they played be-fore')
pre(P2, 'Or-gan man, one more song', 'light the floor the way it was')

# ================= Choruses =================
CCH = ['Db', 'Db', 'Ab', 'Ab', 'Bbm', 'Bbm', 'Gb', 'Gb', 'Db', 'Db', 'Ab', 'Ab', 'Gb', 'Gb', 'Ab', 'Db']
def chorus(b0, lc='un-der-neath the sil-ver light', last=False):
    setc(b0, CCH)
    for k in range(16):
        strum(b0 + k, 'X-x-X-xgX-xg'); chime(b0 + k, vel=79); stabs(b0 + k, 95 if not last else 111)
        bass_bar(b0 + k, 'drive')
    sing(b0, [(0, 4, 'Db4'), (4, 4, 'Eb4'), (8, 4, 'F4'), (12, 8, 'Ab4'), (20, 4, 'F4'), (24, 20, 'Eb4')], 'Round and round, one more time')
    sing(b0 + 4, [(0, 8, 'Db4'), (8, 4, 'Db4'), (12, 8, 'F4'), (20, 4, 'Eb4'), (24, 8, 'Db4'), (32, 4, 'Bb3'), (36, 10, 'Db4')], 'hold my hand and don\'t let go')
    sing(b0 + 8, [(4, 4, 'Ab3'), (8, 4, 'Db4'), (12, 8, 'F4'), (20, 4, 'Eb4'), (24, 8, 'Eb4'), (32, 4, 'C4'), (36, 10, 'Eb4')], lc)
    sing(b0 + 12, [(0, 8, 'Db4'), (8, 4, 'Db4'), (12, 4, 'Bb3'), (16, 4, 'Bb3'), (20, 4, 'Db4'), (24, 12, 'Eb4'), (36, 10, 'Db4')], 'last skate at the Roll-er-drome')
    oline(b0 + 2, [(4 + p, ln, m) for p, ln, m in ANSWER[:3]] + [(16, 8, 'Eb5')], vel=79)      # answers the held 'time'
    oline(b0 + 6, [(4 + p, ln, m) for p, ln, m in ANSWER_G[:3]] + [(16, 8, 'Db5')], vel=79)
    if last: oline(b0 + 14, [(0, 4, 'C5'), (4, 4, 'Eb5'), (8, 4, 'Ab5'), (12, 12, 'Ab5')], vel=95)
chorus(C1); chorus(C2); 

# ================= Bridge 89-104: polymeter - 4-beat figures over 3/4 bars (3 figures = 4 bars = 12 beats) =================
BCH = ['Bbm'] * 4 + ['Gb'] * 4 + ['Db'] * 4 + ['Ab'] * 4
setc(BR, BCH)
FIG = {'Bbm': [(0, 2, 'Db5'), (2, 2, 'Bb4'), (4, 2, 'F4'), (6, 2, 'Bb4'), (8, 4, 'F5'), (12, 4, 'Db5')],
       'Gb': [(0, 2, 'Db5'), (2, 2, 'Bb4'), (4, 2, 'Gb4'), (6, 2, 'Bb4'), (8, 4, 'Eb5'), (12, 4, 'Db5')],
       'Db': [(0, 2, 'Ab4'), (2, 2, 'F4'), (4, 2, 'Db4'), (6, 2, 'F4'), (8, 4, 'Bb4'), (12, 4, 'Ab4')],
       'Ab': [(0, 2, 'C5'), (2, 2, 'Ab4'), (4, 2, 'Eb4'), (6, 2, 'Ab4'), (8, 4, 'Bb4'), (12, 4, 'C5')]}
for g in range(4):
    ch = BCH[4 * g]; base = bs(BR + 4 * g)
    for rep in range(3):
        for p, ln, m in FIG[ch]: og.put(base + 16 * rep + p, ln, [oh(m)], 95 if p == 0 else 79)
        # Nashville: 3+3+2 eighths inside each 4-beat figure (dotted quarter, dotted quarter, quarter)
        sh = sorted(NS[ch], key=lambda x: x[0])
        for p, ln in ((0, 6), (6, 6), (12, 4)): na.put(base + 16 * rep + p, ln, sh[:4], 95 if p == 0 else 79, ring=True)
    for k in range(4):
        bass_bar(BR + 4 * g + k, 'long' if k == 0 else 'waltz')
        if g >= 2: strum(BR + 4 * g + k, 'X---x---x---', vscale=8 * (g - 2))
    if g == 3:
        for k in range(4): el.put(bs(BR + 12 + k), 12, ES['Ab'], 79 + 16 * (k // 2), ring=True)

# ================= Last couples skate 105-112: organ pad, voice, bass =================
setc(LCS, ['Bbm', 'Bbm', 'Gb', 'Gb', 'Db', 'Db', 'Ab', 'Ab'])
PAD = {'Bbm': ['Db5', 'F5'], 'Gb': ['Bb4', 'Db5'], 'Db': ['Ab4', 'Db5'], 'Ab': ['Ab4', 'C5']}
for k in range(8):
    ch = CH[LCS + k]
    if k % 2 == 0: og.put(bs(LCS + k), 24, chord_notes(og, PAD[ch]), 63)
    bass_bar(LCS + k, 'long' if k % 2 == 0 else 'waltz')
    strum(LCS + k, 'X-----------' if k < 6 else 'X---x---x-x-', vscale=-16)
line7(LCS, ['Db4', 'Db4', 'F4', 'Eb4', 'Db4', 'Bb3', 'Db4'], 'A-na takes her by the hand')
line7(LCS + 4, ['Ab3', 'Ab3', 'Db4', 'Eb4', 'F4', 'Eb4', 'Eb4'], 'lights go down for one last song')

# ================= Final chorus 113-128 =================
chorus(CF, 'round and round, we\'re twen-ty-one', last=True)

# ================= Outro 129-144 =================
setc(OUTRO, ['Db', 'Db', 'Ab', 'Ab', 'Bbm', 'Bbm', 'Gb', 'Ab', 'Db', 'Db', 'Gb', 'Gb', 'Dbadd9', 'Dbadd9', 'Dbadd9', 'Dbadd9'])
oline(OUTRO, THEME_A, vel=111); oline(OUTRO + 4, THEME_B, vel=95)
for k in range(8):
    strum(OUTRO + k, 'X-x-xgx-x-gx'); chime(OUTRO + k); bass_bar(OUTRO + k, 'waltz')
for k in range(8, 12): strum(OUTRO + k, 'X---x-x-x-x-', vscale=-16); bass_bar(OUTRO + k, 'long' if k % 2 == 0 else 'waltz')
sing(OUTRO + 8, [(0, 4, 'Db4'), (4, 4, 'Eb4'), (8, 16, 'F4')], 'round and round')
strum(OUTRO + 12, 'X-----------', vscale=-16)
oline(OUTRO + 12, [(0, 4, 'Ab4'), (4, 4, 'Bb4'), (8, 4, 'Db5'), (12, 24, 'Eb5')], vel=63)
ba.put(bs(OUTRO + 12), 48, [bh('Db2')], 79)

# ---------------- bass approach notes on the last eighth before a chord change ----------------
from theory import chord_pcs
def sounding(tbs, t):
    out = []
    for tb in tbs:
        for e in tb.ev:
            if e['start'] <= t < e['start'] + e['length']:
                cap = CAPO if tb in (ac, na) else 0
                out += [tb.tuning[s_ - 1] + f + cap for s_, f, typ in e['notes'] if typ != 'dead']
    return out
for bar in APPR:
    if bar + 1 > NB or CH.get(bar + 1) == CH[bar]: continue
    t = bs(bar) + 10
    if any(e['start'] == t for e in ba.ev): continue
    nxt = N(ROOT[CH[bar + 1]]); done = False
    for d in (-1, 1, -2, 2):
        cand = nxt + d
        if cand % 12 not in SCALE or cand < 28: continue
        if any((cand - x) % 12 in (1, 11) for x in sounding((ac, na, el, og, vo), t) + sounding((ac, na, el, og, vo), t + 1)): continue
        ba.put(t, 2, [bh(cand)], 95); done = True; break
    if not done: ba.put(t, 2, [bh(FIFTH[CH[bar]])], 79)

# ---------------- drums ----------------
K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, TAMB = 36, 38, 37, 42, 46, 51, 49, 48, 45, 41, 54
DR = Drums(4)
def dh(p, g, v): DR.hit(p, g, v)
def waltz(bar, feel='verse', crash=False, fill=False, push=False):
    b0 = bs(bar)
    if feel == 'verse':
        dh(b0, K_, 95); dh(b0 + 8, SS, 79)
        for b in range(3): dh(b0 + 4 * b, HAT, 79 if b == 0 else 63)
        if bar % 2 == 0: dh(b0 + 6, K_, 63)
    elif feel == 'chorus':
        dh(b0, K_, 111); dh(b0 + 8, SN, 111); dh(b0 + 4, SN, 47)
        if push: dh(b0 + 6, K_, 95)
        for i in range(6): dh(b0 + 2 * i, HAT if bar % 2 else OHAT if i == 0 else HAT, 95 if i % 2 == 0 else 63)
    elif feel == 'bridge':
        dh(b0, K_, 95); dh(b0 + 8, SS, 79)
        for b in range(3): dh(b0 + 4 * b, RIDE, 79)
    if crash: dh(b0, CRASH, 111)
    if fill:
        for i in range(4): dh(b0 + 8 + i, [SN, SN, T1, T2][i], 95 + 8 * i)
for k in range(4, 8): waltz(INTRO + k, 'verse', fill=(k == 7))
for base in (V1, V2):
    for k in range(16):
        if base == V1 and k < 4: dh(bs(base + k), K_, 79); dh(bs(base + k) + 8, SS, 63); continue
        waltz(base + k, 'verse', crash=(k == 0 and base == V2), fill=(k == 15))
for base in (P1, P2):
    for k in range(8):
        b0 = bs(base + k)
        if k < 7: waltz(base + k, 'chorus' if k >= 4 else 'verse', push=(k % 2 == 1))
        else:
            dh(b0, [K_, CRASH], 111); dh(b0 + 4, SN, 95)
            for i in range(4): dh(b0 + 8 + i, SN, 79 + 8 * i)
for base in (C1, C2, CF):
    for k in range(16): waltz(base + k, 'chorus', crash=(k in (0, 8)), push=(k % 2 == 1), fill=(k == 15))
for k in range(16):
    waltz(BR + k, 'bridge', crash=(k % 4 == 0))
    for rep in range(3):
        if k % 4 == 0: dh(bs(BR + k) + 16 * rep, T3, 79)        # floor tom marks each 4-beat figure start (polymeter)
    if k == 15:
        for i in range(4): dh(bs(BR + k) + 8 + i, [SN, SN, T1, T2][i], 95 + 8 * i)
for k in range(8):
    b0 = bs(LCS + k)
    dh(b0, RIDE, 63)
    if k >= 6: dh(b0, K_, 63); dh(b0 + 8, SS, 63)
for k in range(8): waltz(OUTRO + k, 'chorus' if k < 4 else 'verse', crash=(k == 0), push=(k % 2 == 1))
for k in range(8, 12): dh(bs(OUTRO + k), RIDE, 63)
dh(bs(OUTRO + 12), [K_, CRASH], 95)

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor, mix=False)
write(OUT, 'Last Skate at the Rollerdrome', TEMPO,
      [(ac, 25, 0, False, CAPO), (na, 25, 1, False, CAPO), (el, 29, 2, False, 0), (og, 16, 3, False, 0), (ba, 33, 4, False, 0),
       (vo, 53, 5, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(6, V.text()), mix=False,
      extra_cfg=dict(bass_track=5, rhythm_tracks=[1, 2, 3], drum_track=7, vocal=True, beat_slots=4))
print(SEC, 'syllables', V.count)
