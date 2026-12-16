"""Song 02 (2026-12-16): 'Slow Dance at the Laundromat' - neo-soul / R&B groove storytelling, 4/4, 84 BPM, 64 bars = 3:02.9.
Bb major (Bb C D Eb F G A). Clean guitar + Rhodes play rootless 9th / m9 / 13 voicings (neo-soul research: extended chords, altered
dominant V7#9 before I); guitar strums are short staccato 16th syncopations with dead-note ghosts. The chorus chords change on the
'and of 4' (RRG L12). Guitar comp hits come from the sixteenth-note permutation sheet's syncopated-16th and syncopated-8th cells,
permuted bar to bar. Bridge: vocal in QUARTER-NOTE triplets (Slow Triplets sheet: 3 in the space of 2), and a 5-sixteenth Rhodes
ostinato drifting over the 4/4 (Polymeter sheet: a looping figure against bars of another length = polymeter).
Story: every Tuesday night a shy night-shift baker, Tomas, washes his flour-white overalls at the all-night laundromat on Ulica lipa,
where Amira studies for her nursing exams. One stormy Tuesday the power fails; by phone light he hums, she sings, and when the lights
come back the dryers are still spinning and they are dancing between the machines. Months later he leaves a note in her textbook."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, CLAP, Q
from day15kit import spec, sing as vsing, play, drow, S, chord as cput
from voicing import chord_notes
from theory import chord_pcs

TEMPO = 84
SCALE = [10, 0, 2, 3, 5, 7, 9]                         # Bb C D Eb F G A
GTR = [64, 59, 55, 50, 45, 40]                         # standard
BASSN = [43, 38, 33, 28]                               # standard bass
KEYS = [76, 69, 62, 55, 48, 41]
STD = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '02_Slow_Dance_at_the_Laundromat_neo-soul_B-flat-major_standard.gp5')
reset(); SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro: dryers spinning', 4)                      # 1
sec('Verse 1: Tuesday, twenty-three ten', 8)          # 5
sec('Pre-chorus 1', 4)                                # 13
sec('Chorus 1', 8)                                    # 17
sec('Verse 2: the storm', 8)                          # 25
sec('Pre-chorus 2', 4)                                # 33
sec('Chorus 2', 8)                                    # 37
sec('Bridge: by phone light (quarter-note triplets, 5-sixteenth ostinato)', 8)   # 45
sec('Final chorus', 8)                                # 53
sec('Outro: the note in the margin', 4)               # 61
NB = len(gpcore.BARS); assert NB == 64
INTRO, V1, P1, C1, V2, P2, C2, BRG, CF, OUTRO = SEC.values()

gt = TrackBuilder(GTR, 'Guitar (clean)')
rh = TrackBuilder(KEYS, 'Rhodes')
ba = TrackBuilder(BASSN, 'Bass (fingered)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 3)
V = Voice(vo, Hand(vo, 0, 16, 5))

VOI = {'Bbmaj9': ['D4', 'F4', 'A4', 'C5'], 'Gm9': ['Bb3', 'D4', 'F4', 'A4'], 'Cm9': ['Eb4', 'G4', 'Bb4', 'D5'], 'Ebmaj9': ['G4', 'Bb4', 'D5', 'F5'],
       'F13': ['Eb4', 'A4', 'D5'], 'F9': ['Eb4', 'A4', 'Eb4'], 'Dm7': ['F4', 'A4', 'C5'], 'Am7b5': ['G4', 'C5', 'Eb5'],
       'Cm7': ['Eb4', 'G4', 'Bb4', 'D5'], 'Bb6': ['D4', 'F4', 'G4', 'C5']}
GVOI = {'Bbmaj9': ['D4', 'F4', 'A4', 'C5'], 'Gm9': ['Bb3', 'D4', 'F4', 'A4'], 'Cm9': ['Eb4', 'G4', 'Bb4', 'D5'], 'Ebmaj9': ['G4', 'Bb4', 'D5'],
        'F13': ['Eb4', 'A4', 'D5'], 'F9': ['Eb4', 'A4', 'Eb4'], 'Dm7': ['F4', 'A4', 'C5'], 'Am7b5': ['G4', 'C5', 'Eb5'],
        'Cm7': ['Eb4', 'G4', 'Bb4'], 'Bb6': ['D4', 'G4', 'C5']}
ROOT = {'Bbmaj9': 'Bb1', 'Gm9': 'G1', 'Cm9': 'C2', 'Ebmaj9': 'Eb2', 'F13': 'F1', 'F9': 'F1', 'Dm7': 'D2', 'Am7b5': 'A1', 'Cm7': 'C2', 'Bb6': 'Bb1'}
FIFTH = {'Bbmaj9': 'F1', 'Gm9': 'D2', 'Cm9': 'G1', 'Ebmaj9': 'Bb1', 'F13': 'C2', 'F9': 'C2', 'Dm7': 'A1', 'Am7b5': 'Eb2', 'Cm7': 'G1', 'Bb6': 'F1'}
H, CH = {}, {}
def setc(b0, lst):
    for k, c in enumerate(lst): CH[b0 + k] = c; H[b0 + k] = [(0, c)]
LOOP = ['Bbmaj9', 'Gm9', 'Cm9', 'F13']
CHOR = ['Ebmaj9', 'Dm7', 'Cm9', 'F13']
setc(INTRO, LOOP); setc(V1, LOOP * 2); setc(P1, ['Gm9', 'Cm9', 'Ebmaj9', 'F9'])
setc(C1, ['Ebmaj9', 'Dm7', 'Cm9', 'F13'] * 2); setc(V2, LOOP * 2); setc(P2, ['Gm9', 'Cm9', 'Ebmaj9', 'F9']); setc(C2, CHOR * 2)
setc(BRG, ['Ebmaj9', 'Ebmaj9', 'Dm7', 'Dm7', 'Cm7', 'Cm7', 'F13', 'F9']); setc(CF, CHOR * 2); setc(OUTRO, ['Bbmaj9', 'Gm9', 'Ebmaj9', 'Bb6'])
def nxt(bar): return CH.get(bar + 1, CH[bar])

# ---------------- guitar: 16th permutation comp (syncopated 16ths / 8ths), short and staccato, dead ghosts ----------------
GP = {  # list of (slot, length, kind) ; kind X accent, x medium, g ghost, d dead
 'A': [(0, 3, 'X'), (3, 1, 'g'), (6, 2, 'x'), (8, 3, 'x'), (11, 1, 'g'), (14, 2, 'x')],
 'B': [(0, 2, 'X'), (4, 2, 'x'), (6, 2, 'g'), (10, 2, 'x'), (12, 2, 'x'), (14, 2, 'g')],
 'C': [(0, 3, 'X'), (3, 3, 'x'), (6, 2, 'g'), (10, 2, 'x'), (12, 4, 'x')],
 'D': [(2, 2, 'x'), (4, 3, 'X'), (7, 1, 'g'), (10, 2, 'x'), (12, 2, 'x'), (15, 1, 'd')],
 'S': [(0, 6, 'X'), (8, 6, 'x')],
}
GV = {'X': 111, 'x': 79, 'g': 47, 'd': 47}
def gcomp(bar, pat, push=False, vel=0):
    c = CH[bar]
    notes = chord_notes(gt, GVOI[c])
    for p, ln, k in GP[pat]:
        if push and p >= 14: continue
        if k == 'd':
            cput(gt, bar, p, ln, [(s_, f, 'dead') for s_, f, _ in notes], GV[k]); continue
        e = cput(gt, bar, p, ln, notes, max(31, GV[k] + vel), stacc=True, text=c if p == GP[pat][0][0] else None)
    if push and bar + 1 <= NB and nxt(bar) != c:          # RRG L12: the next chord arrives on the 'and of 4'
        nn = chord_notes(gt, GVOI[nxt(bar)])
        cput(gt, bar, 14, 2, nn, 95, stacc=True, text=nxt(bar))

# ---------------- Rhodes: sustained pads, pushed changes in the chorus ----------------
def rhodes(bar, vel=63, push=False, stab=False):
    c = CH[bar]
    notes = chord_notes(rh, VOI[c])
    pushed_in = push and bar - 1 in PUSHED
    if not pushed_in:
        cput(rh, bar, 0, 10 if not stab else 6, notes, vel, text=c)
    if stab:
        cput(rh, bar, 10, 2, notes, vel - 16, stacc=True)
    if push and bar + 1 <= NB and nxt(bar) != c:
        cput(rh, bar, 14, 12, chord_notes(rh, VOI[nxt(bar)]), vel, text=nxt(bar)); PUSHED.add(bar + 1)
    elif not stab and not pushed_in:
        cput(rh, bar, 12, 4, notes, vel - 16)
    elif pushed_in and not stab:
        cput(rh, bar, 12, 4, notes, vel - 16)
PUSHED = set()

# ---------------- bass: syncopated neo-soul line, approach notes into the next root ----------------
PUSHBARS = set(range(17, 25)) | set(range(37, 45)) | set(range(53, 61)) | {16, 36}
def target(bar):
    if bar in PUSHBARS and nxt(bar) != CH[bar]: return nxt(bar)
    return CH[bar + 2] if bar + 2 <= NB else CH[bar]
def approach(bar):
    t = target(bar)
    tgt = N(ROOT[t]); here = set(chord_pcs(t)) | set(chord_pcs(CH[bar])) | set(chord_pcs(nxt(bar)))
    for d in (-1, 1, -2, 2):
        m = tgt + d
        if m % 12 in SCALE and all((m - x) % 12 not in (1, 11) for x in here) and 28 <= m <= 45: return m
    return N(FIFTH[target(bar)])
BCELL = {'A': [(0, 6, 'R'), (6, 2, 'R'), (10, 2, '5'), (14, 2, 'AP')],
         'B': [(0, 3, 'R'), (3, 3, 'R'), (6, 4, '5'), (11, 1, 'R'), (14, 2, 'AP')],
         'C': [(0, 6, 'R'), (8, 2, '5'), (10, 4, 'R')],
         'D': [(0, 4, 'R'), (6, 2, '5'), (8, 4, 'R'), (14, 2, 'AP')],
         'H': [(0, 16, 'R')]}
def bass(bar, cell, vel=95):
    c = CH[bar]
    for p, ln, w in BCELL[cell]:
        if w == 'AP':
            if bar + 1 > NB or nxt(bar) == c and cell != 'A': m = N(FIFTH[c])
            else: m = approach(bar)
        else: m = N(ROOT[c] if w == 'R' else FIFTH[c])
        ba.put(BS(bar) + p * S, ln * S, [bh(m)], vel if p == 0 else vel - 16, grid='straight')

# ---------------- drums: lazy neo-soul pocket ----------------
DR = Drums(Q); dh = make_dh(DR)
def groove(bar, var=0, hats='16', crash=False, fill=False, kick_extra=True, snare_soft=False):
    b0 = BS(bar)
    kicks = [[0, 7, 10], [0, 6, 10, 11], [0, 3, 8, 10], [0, 7, 8, 14]][var % 4]
    for k in kicks: dh(b0 + k * S, K_, 111 if k == 0 else 95)
    dh(b0 + 4 * S, SN, 95 if snare_soft else 111); dh(b0 + 12 * S, SN, 95 if snare_soft else 111)
    dh(b0 + (11 if var % 2 else 15) * S, SN, 47)                           # ghost note
    if hats == '16':
        for i in range(16):
            if fill and i >= 12: continue
            dh(b0 + i * S, HAT, 79 if i % 4 == 0 else (47 if i % 2 else 63))
    elif hats == '8':
        for i in range(0, 16, 2):
            if fill and i >= 12: continue
            dh(b0 + i * S, HAT, 79 if i % 4 == 0 else 63)
    elif hats == 'ride':
        for i in range(0, 16, 2):
            if fill and i >= 12: continue
            dh(b0 + i * S, RIDE, 79)
    if fill:
        for i, g in enumerate([SN, SN, T1, T2]): dh(b0 + (12 + i) * S, g, 79 + 8 * i)
    if crash: dh(b0, CRASH, 111)

# ---------------- theme (Rhodes, intro / outro): "the dryer spin" ----------------
THEME = ['F5:3 D5:1 C5:2 G4:2 D5:4 C5:4', 'C5:6 A4:2 G4:4 F4:4']
rh_h = Hand(rh, 0, 20, 8)
def theme(bar, vel=79):
    play(rh, rh_h, bar, THEME[0], vel); play(rh, rh_h, bar + 1, THEME[1], vel)

# ---------------- voice ----------------
VM = ['r:2 F4:2 F4:2 D5:2 F4:2 D4:2 D4:2 F4:8 r:4', 'r:2 Eb4:2 Eb4:2 G4:2 F4:2 Eb4:2 Eb4:2 G4:8 r:4',
      'r:2 G4:2 G4:2 C5:2 G4:2 F4:2 F4:2 G4:8 r:4', 'r:2 F4:2 Eb4:2 C4:2 Eb4:2 C4:2 C4:2 F4:8 r:4']
CM = ['G4:4 G4:2 D5:2 G5:4 D5:2 A4:2 A4:8 r:4', 'G4:4 G4:2 Bb4:2 C5:4 Bb4:2 G4:2 F4:8 r:4',
      'G4:4 G4:2 C5:2 G5:4 C5:2 G4:2 C5:8 r:4', 'C5:4 G4:2 G4:2 F4:4 Eb4:2 C4:2 F4:8 r:4']
PM = ['D4:2 D4:2 G4:2 D5:2 A4:2 G4:2 D4:4 r:4', 'G4:2 G4:2 C5:2 G4:2 Eb4:2 G4:2 C5:8 r:4']

# ================= Intro 1-4 =================
for k in range(4):
    if k < 2: rhodes(INTRO + k, vel=63)
    if k >= 2: gcomp(INTRO + k, 'B', vel=-16); bass(INTRO + k, 'C', vel=79)
theme(INTRO + 2, 63)
groove(INTRO, 0, hats='8', snare_soft=True); groove(INTRO + 1, 1, hats='8', snare_soft=True)
groove(INTRO + 2, 2, hats='16'); groove(INTRO + 3, 3, hats='16', fill=True)

# ================= Verses =================
def verse(b0, lines, second=False):
    pats = ['A', 'B', 'C', 'D', 'A', 'C', 'B', 'D']
    for k in range(8):
        gcomp(b0 + k, pats[k]); rhodes(b0 + k, vel=47 if not second else 63, stab=True)
        bass(b0 + k, ['A', 'B', 'D', 'A'][k % 4])
        groove(b0 + k, k, hats='16' if second else '8', fill=(k == 7))
    for k in range(4): vsing(V, b0 + 2 * k, VM[k], lines[k])
verse(V1, ['Tues-day night, the dry-ers spin', 'flour on his sleeves, a tick-et',
           'A-mi-ra reads her thick book', 'stran-gers shar-ing the warm air'])
verse(V2, ['rain on the glass, lights go low', 'eve-ry ma-chine stops at once',
           'phone light shi-ning on the page', 'he starts hum-ming, she sings back'], second=True)

# ================= Pre-choruses =================
def pre(b0, lines):
    for k in range(4):
        gcomp(b0 + k, 'C' if k < 2 else 'A', push=False); rhodes(b0 + k, vel=79, stab=(k < 2))
        bass(b0 + k, 'B' if k % 2 == 0 else 'D')
        groove(b0 + k, k + 1, hats='16', fill=(k == 3), crash=False)
    vsing(V, b0, PM[0], lines[0]); vsing(V, b0 + 1, PM[1], lines[1])
    vsing(V, b0 + 2, 'Eb4:2 G4:2 Bb4:2 G5:2 G5:2 Bb4:2 G4:4', lines[2]); vsing(V, b0 + 3, 'C5:2 A4:2 G4:2 F4:2 Eb4:4 C4:2 A3:2 r:4', lines[3])
pre(P1, ['and the coin slot clicks a-loud', 'and the long night goes so slow', 'no-bod-y says a word now', 'but the old dry-ers know it'])
pre(P2, ['and the dark came down so slow', 'and the rain kept time a-lone', 'no-bod-y says a word now', 'but the old dry-ers know it'])

# ================= Choruses (chords pushed to the 'and of 4') =================
def chorus(b0, lines, lead=False):
    for k in range(8):
        gcomp(b0 + k, ['A', 'D', 'C', 'B'][k % 4], push=True); rhodes(b0 + k, vel=79, push=True)
        bass(b0 + k, 'A' if k % 2 == 0 else 'B')
        groove(b0 + k, k + 2, hats='ride' if lead else '16', crash=(k in (0, 4)), fill=(k == 7))
    for k in range(4): vsing(V, b0 + 2 * k, CM[k], lines[k])
CL = ['Slow dance at the laun-dro-mat', 'round and round the dry-ers go', 'no-bo-dy there to see us']
chorus(C1, CL + ['dance un-til the mor-ning light'])
chorus(C2, CL + ['dance un-til the mor-ning light'])

# ================= Bridge 45-52: phone light =================
OST = [(0, 'G4'), (5, 'C5'), (10, 'D5'), (15, 'C5'), (20, 'G4'), (25, 'F4'), (30, 'C5')]   # 5-sixteenth ostinato across the 4/4
for k in range(8):
    b = BRG + k
    for p, m in OST:
        t = p + 35 * k
        if t >= 32 * 1 and k % 1 == 0 and t < 32: pass
    # ostinato positions are computed on an absolute 5-slot grid over the two-bar phrase
for k in range(0, 8, 2):
    b = BRG + k
    start = BS(b)
    j = 0
    while True:
        t = j * 5 * S
        if t >= 32 * S: break
        m = OST[j % len(OST)][1]
        bb = b + (0 if t < 16 * S else 1)
        cput(rh, bb, (t - (0 if t < 16 * S else 16 * S)) / S, 3, chord_notes(rh, [m]), 63 if j % 2 else 79)
        j += 1
    for q in (0, 1):
        gcomp(b + q, 'S', vel=-16); bass(b + q, 'H' if q == 0 else 'C', vel=79)
        groove(b + q, q + k, hats='ride', snare_soft=True, crash=(k == 0 and q == 0))
BM = [('G4:q3 Bb4:q3 D5:q3 G5:q3 D5:q3 Bb4:q3', 'by the light of a phone'), ('A4:q3 C5:q3 D5:q3 F5:q3 D5:q3 C5:q3', 'we were sing-ing a-lone'),
      ('G4:q3 Bb4:q3 C5:q3 G4:q3 C5:q3 Bb4:q3', 'and then the lights came on'), ('A4:q3 C5:q3 F5:q3 C5:q3 A4:q3 F4:q3', 'and the slow dance went on')]
for k, (s, t) in enumerate(BM): vsing(V, BRG + 2 * k, s, t)

# ================= Final chorus 53-60 =================
chorus(CF, CL + ['love was spin-ning, we were one'], lead=True)

# ================= Outro 61-64 =================
for k in range(4):
    if k < 3: gcomp(OUTRO + k, 'B', vel=-16); bass(OUTRO + k, 'C' if k < 2 else 'H', vel=79)
    groove(OUTRO + k, k, hats='8', snare_soft=True) if k < 3 else None
theme(OUTRO, 79)
play(rh, rh_h, OUTRO + 2, 'D5:4 C5:4 G4:8', 63)
dh(BS(OUTRO + 3), [K_, CRASH], 95)
cput(rh, OUTRO + 3, 0, 16, chord_notes(rh, VOI['Bb6']), 63, text='Bb6', ring=True)
cput(gt, OUTRO + 3, 0, 16, chord_notes(gt, GVOI['Bb6']), 63, ring=True, text='Bb6')
ba.put(BS(OUTRO + 3), 16 * S, [bh('Bb1')], 79)

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Slow Dance at the Laundromat', TEMPO,
      [(gt, 27, 0, False, 0), (rh, 4, 1, False, 0), (ba, 33, 2, False, 0), (vo, 53, 3, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(4, V.text()),
      extra_cfg=dict(bass_track=3, rhythm_tracks=[1, 2], drum_track=5, vocal=True))
print(SEC, 'syllables', V.count)
