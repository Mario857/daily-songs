"""Song 02 (2026-12-15): 'Crate of Sundays' - jazz-rap / boom-bap-soul storytelling rap, 4/4, 88 BPM, 66 bars = 3:00.0.
F Dorian (F G Ab Bb C D Eb; D natural is the Dorian 6th, Bb9 is the Dorian IV). Loop Fm9 - Bb9 (i - IV); hook Abmaj7 - Gm7 - Fm9 - Bb9;
bridge Ebmaj7 - Dm7b5 - Cm7 - Bb9 (bass walks down Eb D C Bb). Guitar in C STANDARD (C F Bb Eb G C): every open string is in F Dorian.
Story: every Sunday at grandma Ruza's the soup was on and a record was playing; she hummed along. After she dies the narrator inherits her crate
with a note 'Sundays are for you'; on the last record he finds a 1960s tape of her humming, chops it into a beat and plays it at Sunday lunch:
the room goes quiet, then the whole family hums along.
Rhythm ideas: verse 1 raps on straight-16th permutations (gallop 1.&a, scotch snap 1e.., syncopated 16ths), verse 2 switches to an 8th-TRIPLET flow
(Slow Triplets: three notes per beat) with triplet hats, the last line of each verse lands in QUARTER-NOTE triplets; Rhodes chord changes arrive
on the 'and of 4' (RRG L12); muted guitar chanks on 2 and 4 with staccato and dead-note scratches (RRG L13, L15); the bridge puts Rhodes stabs
every 3 sixteenths against the 4/4 (Polymeter sheet, 3:4 in a small dose)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, CLAP, Q
from day15kit import spec, sing as vsing, play, drow, S, chord as cput
from voicing import chord_notes
from theory import chord_pcs

TEMPO = 88
SCALE = [5, 7, 8, 10, 0, 2, 3]                        # F G Ab Bb C D Eb
GTR = [60, 55, 51, 46, 41, 36]                        # C standard (high -> low)
BASSN = [39, 34, 29, 24]                              # C standard bass Eb2 Bb1 F1 C1
KEYS = [76, 69, 62, 55, 48, 41]
STD = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '02_Crate_of_Sundays_jazz-rap_F-dorian_C-standard.gp5')
reset(); SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro: needle drop', 4)                 # 1
sec('Hook 1', 8)                             # 5
sec('Verse 1: Ruza\'s Sundays (16th flow)', 12)  # 13
sec('Hook 2', 8)                             # 25
sec('Verse 2: the tape (triplet flow)', 12)  # 33
sec('Bridge: Sunday lunch (3 against 4)', 8)  # 45
sec('Hook 3', 8)                             # 53
sec('Outro: her tune', 6)                    # 61
NB = len(gpcore.BARS); assert NB == 66
INTRO, HK1, V1, HK2, V2, BRG, HK3, OUTRO = SEC.values()

rh = TrackBuilder(KEYS, 'Rhodes')
gt = TrackBuilder(GTR, 'Guitar (clean, C standard)')
vb = TrackBuilder(KEYS, 'Vibraphone (the hummed tune)')
ba = TrackBuilder(BASSN, 'Bass (fingered)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 9, 3); vh = Hand(vb, 0, 15, 5)
V = Voice(vo, Hand(vo, 0, 16, 5))

VOI = {'Fm9': ['Ab3', 'C4', 'Eb4', 'G4'], 'Bb9': ['Ab3', 'C4', 'D4', 'F4'], 'Abmaj7': ['C4', 'Eb4', 'G4'], 'Gm7': ['F3', 'Bb3', 'D4'],
       'Ebmaj7': ['G3', 'Bb3', 'D4'], 'Dm7b5': ['Ab3', 'C4', 'F4'], 'Cm7': ['Bb3', 'Eb4', 'G4']}
GSH = {'Fm9': [0, 1, 2], 'Bb9': [2, 3, 2], 'Abmaj7': [0, 1, 0], 'Gm7': [2, 3, 4], 'Ebmaj7': [3, 0, 0], 'Dm7b5': [0, 1, 2], 'Cm7': [0, 0, 0]}
ROOT = {'Fm9': 'F1', 'Bb9': 'Bb1', 'Abmaj7': 'Ab1', 'Gm7': 'G1', 'Ebmaj7': 'Eb2', 'Dm7b5': 'D2', 'Cm7': 'C2'}
FIFTH = {'Fm9': 'C2', 'Bb9': 'F1', 'Abmaj7': 'Eb2', 'Gm7': 'D2', 'Ebmaj7': 'Bb1', 'Dm7b5': 'Ab1', 'Cm7': 'G1'}
H, CH = {}, {}
def setc(b0, lst):
    for k, c in enumerate(lst): CH[b0 + k] = c; H[b0 + k] = [(0, c)]
LOOP = ['Fm9', 'Bb9']; HOOK = ['Abmaj7', 'Gm7', 'Fm9', 'Bb9'] * 2
setc(INTRO, LOOP * 2); setc(HK1, HOOK); setc(V1, LOOP * 6); setc(HK2, HOOK); setc(V2, LOOP * 6)
setc(BRG, ['Ebmaj7', 'Ebmaj7', 'Dm7b5', 'Dm7b5', 'Cm7', 'Cm7', 'Bb9', 'Bb9']); setc(HK3, HOOK); setc(OUTRO, LOOP * 3)
def nxt(bar): return CH.get(bar + 1, CH[bar])

# ---------------- Rhodes: chord changes pushed to the 'and of 4' (RRG L12) ----------------
def rhodes(bar, style='push', vel=79):
    c, n = CH[bar], nxt(bar)
    early = style == 'push' and n != c and bar + 1 <= NB
    if not (style == 'push' and CH.get(bar - 1) != c and bar - 1 in RH_PUSHED):     # not already sounding from the previous push
        cput(rh, bar, 0, 6, chord_notes(rh, VOI[c]), vel, text=c)
    else:
        pass
    cput(rh, bar, 6, 2, chord_notes(rh, VOI[c][:3]), vel - 16, stacc=True)
    if early:
        cput(rh, bar, 14, 8, chord_notes(rh, VOI[n]), vel, text=n); RH_PUSHED.add(bar + 1)
    elif style == 'push':
        cput(rh, bar, 10, 4, chord_notes(rh, VOI[c][1:]), vel - 16)
RH_PUSHED = set()
def rhodes_poly(bar, vel=79):
    """bridge: stabs every 3 sixteenths (0 3 6 9 12) against the 4/4, then the bar rests (Polymeter sheet: 3:4 in small doses)"""
    c = CH[bar]
    for i, p in enumerate((0, 3, 6, 9, 12)): cput(rh, bar, p, 2, chord_notes(rh, VOI[c]), vel if i == 0 else vel - 16, text=c if i == 0 else None, stacc=i > 0)

# ---------------- guitar: muted chanks on 2 and 4 + dead scratches ----------------
def chank(bar, vel=95, scratch=(7, 15)):
    c = CH[bar]; sh = gt.shape(GSH[c] + ['x', 'x', 'x'])
    for p in (4, 12): cput(gt, bar, p, 1, sh, vel, stacc=True, text=c if p == 4 else None)
    for p in scratch: cput(gt, bar, p, 1, [(s_, f, 'dead') for s_, f, _ in sh], 63)

# ---------------- bass: long-short, pushes into the guitar's rests ----------------
def approach(bar, slot):
    """a note a half (else whole) step from the next root, in the key and not a semitone from the Rhodes chord sounding then"""
    tgt = N(ROOT[nxt(bar)]); here = set(chord_pcs(nxt(bar))) | set(chord_pcs(CH[bar]))
    for d in (1, -1, 2, -2):
        m = tgt + d
        if m % 12 in SCALE and all((m - x) % 12 not in (1, 11) for x in here) and 24 <= m <= 41: return m
    return N(FIFTH[nxt(bar)])
BCELL = {'A': [(0, 6, 'R'), (6, 2, 'R'), (10, 2, '5'), (14, 2, 'AP')],
         'B': [(0, 6, 'R'), (6, 4, '5'), (10, 2, 'R'), (14, 2, 'AP')],
         'C': [(0, 10, 'R'), (14, 2, 'AP')],
         'D': [(0, 3, 'R'), (3, 3, 'R'), (6, 4, '5'), (10, 2, 'R'), (13, 1, '5'), (14, 2, 'AP')],
         'H': [(0, 16, 'R')]}
def bass(bar, cell, vel=95):
    c = CH[bar]
    for p, ln, w in BCELL[cell]:
        if w == 'AP':
            if bar + 1 > NB: continue
            m = approach(bar, p)
        else: m = N(ROOT[c] if w == 'R' else FIFTH[c])
        ba.put(BS(bar) + p * S, ln * S, [bh(m)], vel if p == 0 else vel - 16, grid='straight')

# ---------------- vibraphone: the hummed tune (theme) ----------------
THEME = ['C5:3 Bb4:3 F4:2 G4:4 C5:4', 'Bb4:6 Ab4:2 G4:4 F4:4']
def theme(bar, vel=79):
    play(vb, vh, bar, THEME[0], vel); play(vb, vh, bar + 1, THEME[1], vel)

# ---------------- voice ----------------
FL = {6: [0, 3, 6, 8, 10, 12], 7: [0, 3, 6, 8, 11, 12, 14], 8: [0, 2, 3, 6, 8, 10, 11, 14], 9: [0, 2, 3, 6, 8, 10, 11, 13, 14],
      10: [0, 2, 3, 5, 6, 8, 10, 11, 13, 14], 11: [0, 1, 3, 4, 6, 8, 9, 11, 12, 14, 15], 12: [0, 1, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15]}
TONES = {'Fm9': ('C4', 'Ab3', 'F3'), 'Bb9': ('D4', 'Bb3', 'F3'), 'Abmaj7': ('C4', 'Ab3', 'Eb3'), 'Gm7': ('D4', 'Bb3', 'G3')}
def rap(bar, text, mode='16'):
    syl = [x for x in text.replace('-', ' ').split(' ') if x]; n = len(syl)
    if mode == '16': on, unit = FL[n], S
    elif mode == 'e3': on, unit = list(range(n)), 140
    else: on, unit = list(range(n)), 280                        # quarter-note triplets
    out = []
    for j, o in enumerate(on):
        p = BS(bar) + o * unit
        nx = BS(bar) + on[j + 1] * unit if j + 1 < n else p + 3 * unit
        ln = min(nx - p, 4 * unit if mode == '16' else 2 * unit)
        if j == n - 1: ln = min(ln, BS(bar) + 16 * S - p)
        if mode == '16': strong = o in (0, 3, 6, 8, 11, 14)
        elif mode == 'e3': strong = o % 3 == 0
        else: strong = o % 3 == 0
        c = nxt(bar) if (p - BS(bar) >= 14 * S - 1 and nxt(bar) != CH[bar]) else CH[bar]     # the Rhodes has already changed
        st, wk, end = TONES[c]
        m = end if j == n - 1 else (st if strong else wk)
        out.append((p, ln, m) + (('trip',) if mode != '16' else ('straight',)))
    V.sing(out, text, vel=95)

HM = ['r:2 C4:2 C4:2 Eb4:2 C4:2 Bb3:2 C4:4 Bb3:12 r:4', 'r:2 Ab3:2 Ab3:2 C4:2 Ab3:2 G3:2 Ab3:4 F3:12 r:4',
      'r:2 C4:2 C4:2 Eb4:2 C4:2 Bb3:2 C4:4 D4:12 r:4', 'r:2 Ab3:2 Ab3:2 F3:2 Ab3:2 C4:2 C4:4 F3:12 r:4']
def hook(b0, last, vel=79):
    for k in range(8):
        rhodes(b0 + k, vel=vel); chank(b0 + k, scratch=(7,) if k % 2 == 0 else (15,))
        bass(b0 + k, 'A' if k % 4 != 3 else 'D')
    lines = ['Sun-day morn-ing, nee-dle drops', 'crack-le in the cor-ner light', 'Ru-ža hums a-long the tape', last]
    for k in range(4): vsing(V, b0 + 2 * k, HM[k], lines[k])
    for k, s in enumerate(['r:12 Eb5:2 C5:2', 'r:12 F5:2 Eb5:2', 'r:12 Eb5:2 C5:2', 'r:12 C5:2 F4:2']):
        play(vb, vh, b0 + 2 * k + 1, s, vel=63)

# ================= Intro 1-4: vibes theme over Rhodes, then the band =================
for k in range(4): rhodes(INTRO + k, vel=63 + 16 * (k >= 2))
theme(INTRO, 63); theme(INTRO + 2, 79)
for k in (2, 3): chank(INTRO + k, vel=79); bass(INTRO + k, 'C')

# ================= Hook 1 =================
hook(HK1, 'some-thing old that still feels right')

# ================= Verse 1 (16th flow) =================
V1L = ['Ev-ery Sun-day at Ru-ža\'s it was the same', 'soup on the stove and the rec-ord on', 'she\'d blow the dust off with a tea-cup breath',
       'drop the nee-dle, close her eyes and hum a-long', 'big band bras-ses from a Za-greb ra-di-o', 'she knew ev-ery so-lo, ev-ery breath',
       'I was ten and bored, I want-ed beats', 'she said lis-ten to the bass, then e-at', 'Last No-vem-ber she was gone in her sleep',
       'and the crate came to me with a note on the lid', 'in her hand-writ-ing: Sun-days are for you', 'so I dropped the nee-dle']
for k in range(12):
    b = V1 + k
    if k >= 4: rhodes(b, vel=63)
    chank(b, vel=79 if k < 4 else 95, scratch=(7,) if k % 2 == 0 else (7, 15))
    bass(b, 'C' if k < 4 else ('A' if k % 2 == 0 else 'B'))
    rap(b, V1L[k], mode='q3' if k == 11 else '16')
# ================= Hook 2 =================
hook(HK2, 'some-thing old that still feels right')

# ================= Verse 2 (8th-triplet flow) =================
V2L = ['Side B of the last one, track num-ber three', 'af-ter the horns there\'s a hiss and a click', 'then out of no-where her voice on the wax',
       'hum-ming the tune that she hummed in the kitch-en', 'some-bo-dy taped her in nine-teen-six-ty', 'young as my sis-ter is now, she was laugh-ing',
       'I chopped it up, put a kick un-der-neath', 'let the bass lean on the one like she taught me', 'looped her la la on the and of the four',
       'stayed up till morn-ing, my head on the desk', 'Sun-day at lunch, I pressed play on the speak-er', 'and the room went qui-et']
for k in range(12):
    b = V2 + k
    rhodes(b, vel=63); chank(b, vel=95, scratch=(15,))
    bass(b, 'D' if k % 2 else 'A')
    rap(b, V2L[k], mode='q3' if k == 11 else 'e3')
    if k in (2, 3): play(vb, vh, b, THEME[k - 2], vel=63)          # her voice on the wax: the tune appears under the words
# ================= Bridge 45-52: Rhodes 3 against 4, vibes theme, sung in quarter-note triplets =================
for k in range(8):
    b = BRG + k
    rhodes_poly(b, vel=79 if k % 2 == 0 else 63)
    bass(b, 'H' if k % 2 == 0 else 'C')
BM = [('G3:q3 G3:q3 Bb3:q3 D4:q3 Bb3:q3 G3:q3', 'Ma-ma put her fork down'), ('F3:q3 F3:q3 Ab3:q3 C4:q3 Ab3:q3 F3:q3', 'Dad looked at the ceil-ing'),
      ('G3:q3 G3:q3 Bb3:q3 C4:q3 Bb3:q3 G3:q3 Bb3:4 G3:8', 'then my un-cle start-ed laugh-ing'), ('F3:q3 Ab3:q3 C4:q3 D4:q3 C4:q3 Bb3:q3', 'and we all hummed a-long')]
for k, (s, t) in enumerate(BM): vsing(V, BRG + 2 * k, s, t)
for k in (0, 1, 3): play(vb, vh, BRG + 2 * k + 1, {0: 'r:4 D5:4 Bb4:4 G4:4', 1: 'r:4 C5:4 Ab4:4 F4:4', 3: 'r:4 F4:4 Ab4:4 C5:4'}[k], vel=79)
# ================= Hook 3 =================
hook(HK3, 'play it loud, she\'s in the room', vel=95)
theme(HK3 + 2, 63) if False else None
# ================= Outro 61-66: her tune alone with the Rhodes =================
for k in range(6):
    rhodes(OUTRO + k, vel=63 if k < 4 else 47)
    if k < 4: chank(OUTRO + k, vel=63, scratch=()); bass(OUTRO + k, 'C' if k < 3 else 'H')
theme(OUTRO, 79); theme(OUTRO + 2, 63)
play(vb, vh, OUTRO + 4, 'C5:6 Ab4:2 G4:8', 63); play(vb, vh, OUTRO + 5, 'F4:16', 47)
bass(OUTRO + 5, 'H', vel=79)

# ---------------- drums ----------------
DR = Drums(Q); dh = make_dh(DR)
def groove(bar, kind='A', crash=False, fill=False, vel=1.0):
    b0 = BS(bar)
    global drow
    _d = drow
    if fill:
        def drow(DR_, bar_, rows, step=S, offset=0, _d=_d):
            return _d(DR_, bar_, {g: (p_[:12] if step == S else p_[:9]) for g, p_ in rows.items()}, step, offset)
    v = bar % 4
    if kind == 'A':        # boom-bap: kick 1, a of 2, & of 3; snare 2 and 4; 8th hats with a ghost 16th
        drow(DR, bar, {K_: ['x......o..o.....', 'x.....o...o..o..', 'x......o..o...o.', 'x.o.......o.....'][v], SN: ['....x.......x...', '....x..g....x...', '....x.......x..g', '....x....g..x...'][v], HAT: 'o.h.o.h.o.h.o.hg'})
    elif kind == 'A2':
        drow(DR, bar, {K_: 'x.....o...o..o..', SN: '....x.......x..g', HAT: 'o.h.o.h.o.h.o...', OHAT: '..............h.'})
    elif kind == 'T':      # triplet hats (shuffle) for the triplet flow
        drow(DR, bar, {K_: ['x....o..o...', 'x.....o.o..o', 'x....o.....o', 'x..o....o...'][v], SN: ['...x.....x..', '...x....gx..', '...x.....x.g', '..gx.....x..'][v], HAT: ['ogh' * 4, 'ogh' * 3 + 'o.h', 'o.h' + 'ogh' * 3, 'ogh' * 4][v]}, step=140)
        if v == 3: drow(DR, bar, {OHAT: '.......h....'}, step=140)
    elif kind == 'half':
        drow(DR, bar, {K_: ['o.........o.....', 'o.....o...o.....', 'o.........o..o..', 'o..o......o.....'][v], SS: '........o.......', RIDE: ['h...h...h...h...', 'h...h.g.h...h...', 'h...h...h.g.h...', 'h.g.h...h...h.g.'][v]})
    elif kind == 'sparse':
        drow(DR, bar, {K_: ['o.......o.......', 'o.........o.....', 'o.......o.o.....', 'o..o......o.....'][v], SS: '....g.......g...', HAT: ['', 'g...g...g...g...', '', '..g...g...g...g.'][v]})
    drow = _d
    if fill:
        drow(DR, bar, {SN: 'g..', T1: '.o.', T3: '..x'}, step=140, offset=12)
    if crash: dh(b0, CRASH, 111)
for k in (2, 3): groove(INTRO + k, 'sparse')
for b0 in (HK1, HK2, HK3):
    for k in range(8): groove(b0 + k, 'A2' if k % 2 else 'A', crash=(k in (0, 4)), fill=(k == 7))
for k in range(12): groove(V1 + k, 'sparse' if k < 4 else ('A' if k % 4 != 3 else 'A2'), fill=(k == 11))
for k in range(12): groove(V2 + k, 'T', crash=(k == 0), fill=(k == 11))
for k in range(8): groove(BRG + k, 'half', crash=(k == 0), fill=(k == 7))
for k in range(4): groove(OUTRO + k, 'sparse' if k < 2 else 'half')
dh(BS(OUTRO + 4), [K_, CRASH], 79)

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Crate of Sundays', TEMPO,
      [(rh, 4, 0, False, 0), (gt, 27, 1, False, 0), (vb, 11, 2, False, 0), (ba, 33, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[2], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
