"""Song 5 (2026-12-04): 'Sextuplet Engine' - progressive/djent metal built on 6:4 sextuplets.
F# natural minor, drop B tuning, 120 BPM, 4/4. Grid unit = 80 ticks (sextuplet 16th = 2 units, straight 16th = 3 units)."""
import sys, json
sys.path.insert(0, '/workspace/songs/2026-12-04')
import gpcore
from gpcore import *
import gpcore_sext as gx
from gpcore_xgrid import render_mixed as xrender
from theory import midi

TEMPO = 120
# F# natural minor: F# G# A B C# D E
SCALE = [6, 8, 9, 11, 1, 2, 4]
def M(n, o): return midi(n, o)

GTR = [61, 56, 52, 47, 42, 35]          # drop B: high -> low C#4 G#3 E3 B2 F#2 B1 (drop-tuned 6-string)
BASS = [38, 33, 28, 23]                 # D2 A1 E1 B0

reset()
SEC = {}
def sec(name, n):
    SEC[name] = section(name, n, "4/4") // 16 + 1
sec('Intro (sextuplet motif)', 8)
sec('Riff A (theme)', 8)
sec('Build (straight chugs, sextuplet bursts)', 8)
sec('Theme statement (full band)', 8)
sec('Sextuplets vs straight 16ths (friction)', 8)
sec('Breakdown (half-time)', 8)
sec('Melodic sextuplet lead', 8)
sec('Grouping battle: 2x3 vs 3x2', 8)
sec('Final theme + sextuplet storm', 16)
sec('Outro (motif)', 8)
BAR_START = {i + 1: b['start'] * 3 for i, b in enumerate(gpcore.BARS)}   # units
def bs(bar): return BAR_START[bar]
NBARS = len(gpcore.BARS)
print('bars', NBARS)

# harmony per bar (root names) -- low-string riff roots
H = {}
S = SEC   # section start bars (1-based)
def setH(b0, lst):
    for i, c in enumerate(lst):
        H[b0 + i] = c
INTRO, RIFFA, BUILD, THEME, FRICTION, BREAK, LEAD, GROUP, FINAL, OUTRO = [S[k] for k in S]
print(S)
LOOP = ['F#', 'F#', 'D', 'E']
for b in range(1, NBARS + 1, 4):
    setH(b, LOOP)
# intro: pedal on F#
for b in range(INTRO, RIFFA): H[b] = 'F#'
# breakdown: half-time |F# F#|D|E|
setH(BREAK, ['F#', 'F#', 'F#', 'F#', 'D', 'D', 'E', 'E'])
# lead: |F# F#|D|C#|  -> loop
for i in range(2):
    setH(LEAD + 4 * i, ['F#', 'F#', 'D', 'C#'])
# outro: motif on F#, last bar E
for b in range(OUTRO, NBARS + 1): H[b] = 'F#'
H[NBARS - 1] = 'D'; H[NBARS] = 'F#'
assert len(H) == NBARS, (len(H), NBARS)

rg = TrackBuilder(GTR, 'Rhythm Guitar (drop B)')
lg = TrackBuilder(GTR, 'Lead Guitar (drop B)')
ba = TrackBuilder(BASS, 'Bass (drop B)')
dr = TrackBuilder([0] * 6, 'Drums')

# string 6 open = B1 (35). Root fret on string 6:
ROOT_FRET6 = {'F#': 7, 'D': 3, 'E': 5, 'G#': 9, 'A': 10, 'B': 12, 'C#': 2}
FIFTH = {'F#': 'C#', 'D': 'A', 'E': 'B', 'G#': 'D#', 'A': 'E', 'B': 'F#', 'C#': 'G#'}

def pc_note(tb, slot, ln, nm, octave, vel=MED, **kw):
    st, fr = tb.pitch(M(nm, octave), 0, 22)
    tb.put(slot, ln, [(st, fr, 'normal')], vel, **kw)

def low_chug(tb, slot, ln, root, vel=MED, **kw):
    """palm-muted root on the lowest string."""
    f = ROOT_FRET6[root]
    tb.put(slot, ln, [(6, f, 'normal')], vel, palm=True, **kw)

# ---------------- note / drum helpers (positions in UNITS, 80 ticks) ----------------
LOW = {'F#': 7, 'D': 3, 'E': 5, 'G#': 9, 'A': 10, 'B': 12, 'C#': 2}   # fret on string 6 (B1)

def g(tb, pos, ln, st, fr, vel=MED, **kw):
    return tb.put(pos, ln, [(st, fr, 'normal')], vel, **kw)

def low(tb, pos, ln, root, vel=MED, **kw):
    """palm-muted root on the lowest guitar/bass-ish string 6 (B1 open)."""
    return g(tb, pos, ln, 6, LOW[root], vel, palm=True, **kw)

def note_at(tb, pos, ln, nm, octave, vel=MED, prefer=None, lo=0, hi=22, **kw):
    st, fr = tb.pitch(M(nm, octave), lo, hi, prefer)
    return tb.put(pos, ln, [(st, fr, 'normal')], vel, **kw)

# drums GM numbers
KICK, SNARE, HAT, OHAT, TOM_HI, TOM_MID, TOM_LOW, CRASH, RIDE, CHINA = 36, 38, 42, 46, 48, 45, 43, 49, 51, 52
DR = {}   # pos -> {gm: vel}
DG = {}   # pos -> grid
def drum(tb, pos, ln, gms, vel=MED, grid=None):
    d = DR.setdefault(pos, {})
    for gm in gms:
        d[gm] = max(d.get(gm, 0), vel)
    grid = grid or ('sext' if pos % 2 == 0 else 'straight')
    if pos in DG and DG[pos] != grid:
        DG[pos] = 'mixed'
    else:
        DG[pos] = grid
def flush_drums():
    ps = sorted(DR)
    for i, pos in enumerate(ps):
        gms = sorted(DR[pos])
        assert len(gms) <= 6
        nxt = ps[i + 1] if i + 1 < len(ps) else gpcore.cursor * 3
        g = DG.get(pos, 'sext')
        if g == 'mixed':
            g = 'sext' if pos % 2 == 0 else 'straight'
        dr.put(pos, max(1, min(nxt - pos, 48)), [(k + 1, gm, 'normal') for k, gm in enumerate(gms)],
               max(DR[pos].values()), no_tie=True, grid=g)
    DR.clear(); DG.clear()

def SX(beat, k):
    """sextuplet-sixteenth k (0..5) of beat (0..3) -> units inside bar"""
    return beat * 12 + 2 * k
def ST(beat, k):
    """straight sixteenth k (0..3) of beat"""
    return beat * 12 + 3 * k
def E8(beat, k):
    """straight eighth k (0..1) of beat"""
    return beat * 12 + 6 * k

# ================= MOTIFS =================
# Phrase A: sextuplet cells per beat:  beat1 (0,2,3)  beat2 (0,3)  beat3 (0,2,3)  beat4 (0,2,4,5)
CELL_A = {0: [0, 2, 3], 1: [0, 3], 2: [0, 2, 3], 3: [0, 2, 4, 5]}
# Phrase B (answer): beat1 (0,3,4)  beat2 (0,2,3,5)  beat3 (0,3,4)  beat4 (0,1,3,4)
CELL_B = {0: [0, 3, 4], 1: [0, 2, 3, 5], 2: [0, 3, 4], 3: [0, 1, 3, 4]}
# Cell for bar 4 of phrase: full sextuplet run crescendo, 6 per beat x4
CELL_RUN = {b: [0, 1, 2, 3, 4, 5] for b in range(4)}

# diatonic "lift" tone above each chord root (b3 or 4th, all in F# minor); for D, use the 5th A
LIFT = {'F#': 'A', 'D': 'A', 'E': 'G#', 'C#': 'E'}

def colour_note(tb, pos, root, vel=MED):
    """Diatonic lift tone on the A string (string 5), root + 3 / 5 semitones."""
    nm = LIFT[root]
    m = M(nm, 2)
    root_m = M(root, 1) + 12 if M(root, 1) < 35 else M(root, 1)
    while m <= root_m:
        m += 12
    st, fr = tb.pitch(m, 0, 22, prefer='low')
    tb.put(pos, 2, [(st, fr, 'normal')], vel, palm=True)

def motif_bar(tb, bar, kind='A', vel_acc=ACC, vel_med=MED, run=False, colour=True):
    """Rhythm guitar sextuplet motif. Notes on lowest string root; diatonic colour notes on the
    last off-beat positions of beat 4 (phrase answer)."""
    s = bs(bar)
    root = H[bar]
    cells = CELL_RUN if run else (CELL_A if kind == 'A' else CELL_B)
    for beat in range(4):
        for k in cells[beat]:
            pos = s + SX(beat, k)
            accent = (k == 0)
            if colour and not run and beat == 3 and k in (4, 5):
                colour_note(tb, pos, root, vel_med)
            else:
                low(tb, pos, 2, root, vel_acc if accent else vel_med)

def bass_motif(tb, bar, kind='A', run=False):
    """Bass locks with the rhythm guitar sextuplet pattern (root, octave colour)."""
    s = bs(bar)
    root = H[bar]
    cells = CELL_RUN if run else (CELL_A if kind == 'A' else CELL_B)
    for beat in range(4):
        for k in cells[beat]:
            pos = s + SX(beat, k)
            st, fr = tb.pitch(M(root, 1), 0, 20, prefer='low')
            tb.put(pos, 2, [(st, fr, 'normal')], ACC if k == 0 else MED, palm=True)

def drums_motif(tb, bar, kind='A', run=False, crashes=False, hat='hat'):
    """Drums: kick follows motif cells; snare on beats 2 & 4; hats on sextuplets."""
    s = bs(bar)
    cells = CELL_RUN if run else (CELL_A if kind == 'A' else CELL_B)
    for beat in range(4):
        for k in range(6):
            pos = s + SX(beat, k)
            gms = []
            if k in cells[beat]:
                gms.append(KICK)
            gms.append(OHAT if (hat == 'open' and k == 0 and beat in (1, 3)) else HAT)
            vel = ACC if k == 0 else MED
            drum(tb, pos, 2, gms, vel)
        if beat in (1, 3):
            drum(tb, s + beat * 12, 2, [SNARE], ACC)

# ---- intro: 8 bars. 1-2: guitar motif alone soft; 3-4 + bass; 5-8 full + drums

# ================= ARRANGEMENT =================
def phrase_kind(bar, start):
    """4-bar phrase A A B C(run)"""
    i = (bar - start) % 4
    return 'A' if i in (0, 1) else ('B' if i == 2 else 'RUN')

def kick_cells(tb, bar, cells, vel=ACC):
    s = bs(bar)
    for beat in range(4):
        for k in cells[beat]:
            drum(tb, s + SX(beat, k), 2, [KICK], vel)

def hats_sext(tb, bar, vel_acc=MED, vel_off=GHO, open_positions=()):
    s = bs(bar)
    for beat in range(4):
        for k in range(6):
            gm = OHAT if (beat, k) in open_positions else HAT
            drum(tb, s + SX(beat, k), 2, [gm], vel_acc if k == 0 else vel_off)

def backbeat(tb, bar, vel=ACC, beats=(1, 3)):
    s = bs(bar)
    for beat in beats:
        drum(tb, s + beat * 12, 2, [SNARE], vel)

# ---------- 1. INTRO 1-8 : motif alone, then bass, then drums ----------
for bar in range(INTRO, RIFFA):
    k = phrase_kind(bar, INTRO)
    motif_bar(rg, bar, k if k != 'RUN' else 'A', run=(k == 'RUN'))
    if bar >= INTRO + 2:
        bass_motif(ba, bar, k if k != 'RUN' else 'A', run=(k == 'RUN'))
    if bar >= INTRO + 4:
        kick_cells(dr, bar, CELL_RUN if k == 'RUN' else (CELL_A if k == 'A' else CELL_B))
        hats_sext(dr, bar)
        backbeat(dr, bar)

# ---------- 2. RIFF A 9-16 : theme, all three instruments share the motif ----------
for bar in range(RIFFA, BUILD):
    k = phrase_kind(bar, RIFFA)
    motif_bar(rg, bar, k if k != 'RUN' else 'A', run=(k == 'RUN'))
    bass_motif(ba, bar, k if k != 'RUN' else 'A', run=(k == 'RUN'))
    kick_cells(dr, bar, CELL_RUN if k == 'RUN' else (CELL_A if k == 'A' else CELL_B))
    hats_sext(dr, bar)
    backbeat(dr, bar)
drum(dr, bs(RIFFA), 2, [CRASH], ACC)

# ---------- 3. BUILD 17-24 : straight eighth chugs, sextuplet bursts at phrase ends ----------
def straight_chug_bar(tb, bar, vel=MED, accent_beats=True, every='eighth'):
    s = bs(bar)
    root = H[bar]
    for beat in range(4):
        for k in range(2):
            pos = s + E8(beat, k)
            low(tb, pos, 6, root, ACC if (k == 0 and accent_beats) else vel)

def bass_straight_bar(tb, bar):
    s = bs(bar)
    root = H[bar]
    for beat in range(4):
        for k in range(2):
            st, fr = tb.pitch(M(root, 1), 0, 20, prefer='low')
            tb.put(s + E8(beat, k), 6, [(st, fr, 'normal')], MED, palm=True)

def sext_burst_beat(tb, bar, beat, root=None, vel=ACC):
    """all six sextuplet sixteenths in one beat (double-kick-like burst)."""
    s = bs(bar)
    root = root or H[bar]
    for k in range(6):
        low(tb, s + SX(beat, k), 2, root, vel)

def hats_straight8(tb, bar, vel_acc=MED, vel_off=GHO):
    s = bs(bar)
    for beat in range(4):
        for k in range(2):
            drum(tb, s + E8(beat, k), 6, [HAT], vel_acc if k == 0 else vel_off)

for bar in range(BUILD, THEME):
    i = bar - BUILD
    burst = (i % 4 == 3)          # last bar of each 4-bar phrase: sextuplet burst beats 3-4
    if not burst:
        straight_chug_bar(rg, bar)
        bass_straight_bar(ba, bar)
        s = bs(bar)
        for beat in range(4):
            for k in range(2):
                drum(dr, s + E8(beat, k), 6, [KICK], MED)
        hats_straight8(dr, bar)
        backbeat(dr, bar)
    else:
        straight_chug_bar_beats = (0, 1)
        s = bs(bar)
        root = H[bar]
        for beat in (0, 1):
            for k in range(2):
                low(rg, s + E8(beat, k), 6, root, MED)
                st, fr = ba.pitch(M(root, 1), 0, 20, prefer='low')
                ba.put(s + E8(beat, k), 6, [(st, fr, 'normal')], MED, palm=True)
                drum(dr, s + E8(beat, k), 6, [KICK], MED)
        for beat in (2, 3):
            sext_burst_beat(rg, bar, beat)
            for k in range(6):
                st, fr = ba.pitch(M(root, 1), 0, 20, prefer='low')
                ba.put(s + SX(beat, k), 2, [(st, fr, 'normal')], MED, palm=True)
                drum(dr, s + SX(beat, k), 2, [KICK], ACC)
        hats_straight8(dr, bar)
        backbeat(dr, bar, beats=(1,))

# ---------- 4. THEME STATEMENT 25-32 : full band, lead doubles motif an octave up ----------
def lead_motif(tb, bar, kind='A', run=False, octave=4, vel=ACC):
    s = bs(bar)
    root = H[bar]
    cells = CELL_RUN if run else (CELL_A if kind == 'A' else CELL_B)
    for beat in range(4):
        for k in cells[beat]:
            nm = root
            if not run and beat == 3 and k in (4, 5):
                nm = LIFT[root]
            note_at(tb, s + SX(beat, k), 2, nm, octave, vel, prefer='high')

for bar in range(THEME, FRICTION):
    k = phrase_kind(bar, THEME)
    kk = 'A' if k == 'RUN' else k
    motif_bar(rg, bar, kk, run=(k == 'RUN'))
    bass_motif(ba, bar, kk, run=(k == 'RUN'))
    lead_motif(lg, bar, kk, run=(k == 'RUN'))
    kick_cells(dr, bar, CELL_RUN if k == 'RUN' else (CELL_A if k == 'A' else CELL_B))
    hats_sext(dr, bar)
    backbeat(dr, bar)
drum(dr, bs(THEME), 2, [CRASH], ACC)

# ---------- 5. FRICTION 33-40 : rhythm guitar sextuplets vs lead guitar straight 16ths ----------
for bar in range(FRICTION, BREAK):
    k = phrase_kind(bar, FRICTION)
    kk = 'A' if k == 'RUN' else k
    s = bs(bar)
    root = H[bar]
    # rhythm guitar: sextuplet motif (all six sextuplets on RUN bars)
    motif_bar(rg, bar, kk, run=(k == 'RUN'))
    bass_motif(ba, bar, kk, run=(k == 'RUN'))
    # lead guitar: steady straight 16ths on the root an octave up (pedal) — 3:2 against the sextuplets
    for beat in range(4):
        for q in range(4):
            e = note_at(lg, s + ST(beat, q), 3, root, 3, ACC if q == 0 else MED, prefer=None)
            e['grid'] = 'straight'
    kick_cells(dr, bar, CELL_RUN if k == 'RUN' else (CELL_A if k == 'A' else CELL_B))
    # hats: straight EIGHTHS (2 per beat) - the lead carries the straight 16ths, so no 6-vs-4 collision inside the drum track
    for beat in range(4):
        for k in range(2):
            drum(dr, s + E8(beat, k), 6, [HAT], MED if k == 0 else GHO, grid='straight')
    backbeat(dr, bar)
drum(dr, bs(FRICTION), 2, [CRASH], ACC)

# ---------- 6. BREAKDOWN 41-48 : half-time, heavy quarter chugs; sextuplet double-kick fills ----------
LOW5 = {'F#': 0, 'D': 8, 'E': 10, 'C#': 7}   # root on string 5 (F#2 = 42)
def power5(tb, pos, ln, root, vel=ACC):
    """power chord: root on string 5 (F#2) + fifth on string 4 (B2, +2 frets because 5->4 is a fourth). Avoids low-register half-step rubs."""
    f = LOW5[root]
    tb.put(pos, ln, [(5, f, 'normal'), (4, f + 2, 'normal')], vel)

for bar in range(BREAK, LEAD):
    i = bar - BREAK
    s = bs(bar)
    root = H[bar]
    last = (i == 7)
    # guitar: half-time quarter-note power chords on beats 1 and 3 (syncopated push on 'and' of 4)
    power5(rg, s + 0, 24, root, ACC)
    power5(rg, s + 24, 18, root, ACC)
    power5(rg, s + 42, 6, root, MED)
    st, fr = ba.pitch(M(root, 1), 0, 20, prefer='low')
    ba.put(s + 0, 24, [(st, fr, 'normal')], ACC)
    ba.put(s + 24, 18, [(st, fr, 'normal')], ACC)
    ba.put(s + 42, 6, [(st, fr, 'normal')], MED)
    # drums half-time: kick beat 1, snare beat 3
    drum(dr, s + 0, 12, [KICK, CRASH if i == 0 else HAT], ACC)
    drum(dr, s + 24, 12, [SNARE], ACC)
    for beat in range(4):
        drum(dr, s + beat * 12, 12, [RIDE], MED)
    # sextuplet double-kick fill on beats 3-4 of every 2nd bar
    if i % 2 == 1:
        for beat in (2, 3):
            for k in range(6):
                drum(dr, s + SX(beat, k), 2, [KICK], ACC if k in (0, 3) else MED)

# ---------- 7. MELODIC SEXTUPLET LEAD 49-56 ----------
# F# minor scale ascending notes, octave 4-5:  F#4 G#4 A4 B4 C#5 D5 E5 F#5
MEL_UP = [('F#', 4), ('G#', 4), ('A', 4), ('B', 4), ('C#', 5), ('D', 5)]
MEL_DN = [('E', 5), ('D', 5), ('C#', 5), ('B', 4), ('A', 4), ('G#', 4)]

def lead_sext_scale(tb, bar, notes, beat, vel=ACC, string=None):
    s = bs(bar)
    for k, (nm, o) in enumerate(notes):
        if string is None:
            note_at(tb, s + SX(beat, k), 2, nm, o, vel, prefer='high')
        else:
            fr = M(nm, o) - tb.tuning[string - 1]
            assert 0 <= fr <= 22, (nm, o, fr)
            tb.put(s + SX(beat, k), 2, [(string, fr, 'normal')], vel)

LEAD_CELL = {   # melodic sextuplet lead: beat -> list of (sext index, note, octave, length-in-sextuplets)
    0: [(0, 'C#', 5, 3), (3, 'B', 4, 1), (4, 'C#', 5, 2)],
    1: [(0, 'G#', 4, 2), (2, 'A', 4, 1), (3, 'B', 4, 3)],
    2: [(0, 'C#', 5, 2), (2, 'E', 5, 2), (4, 'F#', 5, 2)],
    3: [(0, 'E', 5, 3), (3, 'C#', 5, 1), (4, 'B', 4, 2)],
}
LEAD_CELL_B = {
    0: [(0, 'A', 4, 2), (2, 'B', 4, 2), (4, 'C#', 5, 2)],
    1: [(0, 'E', 5, 3), (3, 'C#', 5, 3)],
    2: [(0, 'B', 4, 2), (2, 'A', 4, 2), (4, 'G#', 4, 2)],
    3: [(0, 'F#', 4, 6)],
}

# chord-aware substitution of the lead melody: keep every melody note a chord tone / avoid half-step rubs with the chord
SUB = {
    'F#': {},
    'D':  {'G#': 'A', 'C#': 'D'},
    'E':  {},
    'C#': {'A': 'G#', 'D': 'C#'},
}
def lead_cell(tb, bar, cell, octave_shift=0):
    s = bs(bar)
    root = H[bar]
    for beat in range(4):
        for k, nm, o, ln in cell[beat]:
            nm = SUB[root].get(nm, nm)
            note_at(tb, s + SX(beat, k), 2 * ln, nm, o + octave_shift, ACC if k == 0 else MED, prefer='high')

SCALES = {
    'F#': ([('F#', 4), ('G#', 4), ('A', 4), ('B', 4), ('C#', 5), ('E', 5)], [('F#', 5), ('E', 5), ('C#', 5), ('B', 4), ('A', 4), ('G#', 4)]),
    'D':  ([('A', 4), ('B', 4), ('D', 5), ('E', 5), ('F#', 5), ('A', 5)], [('F#', 5), ('E', 5), ('D', 5), ('B', 4), ('A', 4), ('B', 4)]),
    'E':  ([('E', 4), ('F#', 4), ('G#', 4), ('B', 4), ('C#', 5), ('E', 5)], [('F#', 5), ('E', 5), ('C#', 5), ('B', 4), ('G#', 4), ('F#', 4)]),
}

for bar in range(LEAD, GROUP):
    i = bar - LEAD
    s = bs(bar)
    root = H[bar]
    # rhythm guitar: sustained power chord (half notes) under the lead
    power5(rg, s + 0, 24, root, MED)
    power5(rg, s + 24, 24, root, MED)
    st, fr = ba.pitch(M(root, 1), 0, 20, prefer='low')
    ba.put(s + 0, 24, [(st, fr, 'normal')], MED)
    ba.put(s + 24, 24, [(st, fr, 'normal')], MED)
    lead_cell(lg, bar, LEAD_CELL if i % 4 in (0, 1) else LEAD_CELL_B)
    # drums: ride on sextuplets, half-time snare on 3, kick on 1
    drum(dr, s + 0, 12, [KICK, CRASH if i == 0 else RIDE], ACC)
    drum(dr, s + 24, 12, [SNARE], ACC)
    for beat in range(4):
        for k in range(6):
            if not (beat == 0 and k == 0):
                drum(dr, s + SX(beat, k), 2, [RIDE], MED if k % 3 == 0 else GHO)

# ---------- 8. GROUPING BATTLE 57-64 : all six sextuplets; accents 2x3 vs 3x2 ----------
# 2x3 = two groups of three sextuplets per beat (accents on sext index 0,3) -> triplet feel
# 3x2 = three groups of two sextuplets per beat (accents on sext index 0,2,4) -> straight-eighth-like but inside the sextuplet
ACC_23 = (0, 3)
ACC_32 = (0, 2, 4)
for bar in range(GROUP, FINAL):
    i = bar - GROUP
    s = bs(bar)
    root = H[bar]
    mode23 = (i % 4) < 2
    acc = ACC_23 if mode23 else ACC_32
    for beat in range(4):
        for k in range(6):
            v = ACC if k in acc else GHO
            low(rg, s + SX(beat, k), 2, root, v)
            st, fr = ba.pitch(M(root, 1), 0, 20, prefer='low')
            ba.put(s + SX(beat, k), 2, [(st, fr, 'normal')], v, palm=True)
            drum(dr, s + SX(beat, k), 2, [KICK, HAT] if k in acc else [HAT], v)
    # lead guitar: accent pattern of the OTHER grouping on high root (call and response of groupings)
    other = ACC_32 if mode23 else ACC_23
    for beat in range(4):
        for k in other:
            note_at(lg, s + SX(beat, k), 2, root, 4, ACC, prefer='high')
    backbeat(dr, bar)
drum(dr, bs(GROUP), 2, [CRASH], ACC)

# ---------- 9. FINAL THEME + SEXTUPLET STORM 65-80 (16 bars) ----------
STORM = FINAL + 8          # bars FINAL..STORM-1 theme; STORM..OUTRO-1 storm
for bar in range(FINAL, STORM):
    k = phrase_kind(bar, FINAL)
    kk = 'A' if k == 'RUN' else k
    motif_bar(rg, bar, kk, run=(k == 'RUN'))
    bass_motif(ba, bar, kk, run=(k == 'RUN'))
    lead_motif(lg, bar, kk, run=(k == 'RUN'))
    kick_cells(dr, bar, CELL_RUN if k == 'RUN' else (CELL_A if k == 'A' else CELL_B))
    hats_sext(dr, bar)
    backbeat(dr, bar)
drum(dr, bs(FINAL), 2, [CRASH], ACC)

for bar in range(STORM, OUTRO):
    i = bar - STORM
    s = bs(bar)
    root = H[bar]
    # storm: all six sextuplets on guitar & bass & double kick; snare on every beat in last 4 bars (blast-ish)
    for beat in range(4):
        for k in range(6):
            v = ACC if k in (0, 3) else MED
            low(rg, s + SX(beat, k), 2, root, v)
            st, fr = ba.pitch(M(root, 1), 0, 20, prefer='low')
            ba.put(s + SX(beat, k), 2, [(st, fr, 'normal')], v, palm=True)
            drum(dr, s + SX(beat, k), 2, [KICK, HAT] if k == 0 else [KICK], v)
    # lead: sextuplet ascending scale run (2 beats up, 2 beats down) every other bar
    if i % 2 == 0:
        up, dn = SCALES[H[bar]]
        st_ = 1 if H[bar] == 'D' else None     # D-bar run: 2nd string (G#3) so it stays in one hand position
        lead_sext_scale(lg, bar, up, 0, string=st_)
        lead_sext_scale(lg, bar, dn, 1, string=st_)
        lead_sext_scale(lg, bar, up, 2, string=st_)
        lead_sext_scale(lg, bar, dn, 3, string=st_)
    else:
        lead_cell(lg, bar, LEAD_CELL)
    for beat in range(4):
        if i >= 4 or beat in (1, 3):
            drum(dr, s + beat * 12, 2, [SNARE], ACC)
drum(dr, bs(STORM), 2, [CRASH], ACC)

# ---------- 10. OUTRO 81-88 : motif returns, thins out ----------
for bar in range(OUTRO, NBARS + 1):
    i = bar - OUTRO
    k = phrase_kind(bar, OUTRO)
    kk = 'A' if k == 'RUN' else k
    motif_bar(rg, bar, kk, run=(k == 'RUN'))
    if i < 6:
        bass_motif(ba, bar, kk, run=(k == 'RUN'))
    if i < 4:
        kick_cells(dr, bar, CELL_RUN if k == 'RUN' else (CELL_A if k == 'A' else CELL_B))
        hats_sext(dr, bar)
        backbeat(dr, bar)
    if i >= 6:
        # final two bars: sustained power chord ring-out on F#
        pass
# replace last 2 outro bars guitar: remove motif events, ring power chord
last2 = [bs(NBARS - 1), bs(NBARS)]
rg.ev = [e for e in rg.ev if not (last2[0] <= e['start'] < last2[1] + 48)]
for b in (NBARS - 1, NBARS):
    power5(rg, bs(b), 48, H[b], ACC)
    st, fr = ba.pitch(M(H[b], 1), 0, 20, prefer='low')
    ba.put(bs(b), 48, [(st, fr, 'normal')], ACC)
drum(dr, bs(NBARS - 1), 2, [CRASH, KICK], ACC)
drum(dr, bs(NBARS), 2, [CRASH, KICK], ACC)
drum(dr, bs(OUTRO), 2, [CRASH], ACC)

# ================= RENDER =================
flush_drums()
song = new_song('Sextuplet Engine', TEMPO, 'Grok Bot')
GRIDS = {}
tg = add_track('Rhythm Guitar (drop B)', GTR, 30, 0)
xrender(tg, rg.ev, 'sext')
tl = add_track('Lead Guitar (drop B)', GTR, 30, 1)
xrender(tl, lg.ev, 'sext')
tb_ = add_track('Bass (drop B)', BASS, 34, 2)
xrender(tb_, ba.ev, 'sext')
td = add_track('Drums', [0] * 6, 0, 9, percussion=True)
xrender(td, dr.ev, 'sext')
from guitarpro import write
OUT = '/workspace/songs/2026-12-04/05_Sextuplet_Engine_prog-djent-metal_F-sharp-minor_dropB.gp5'
write(song, OUT)
print('wrote', OUT, 'seconds', dur_seconds(TEMPO))

# verify config
from theory import pc_of
PCm = {'F#': 6, 'D': 2, 'E': 4, 'C#': 1}
FIFTH_PC = {'F#': 1, 'D': 9, 'E': 11, 'C#': 8}
cfg = dict(scale=SCALE, bass_track=3, chord_tracks=[1], drum_track=4, chord_top_track=1,
           bar_chords=[[[0, PCm[H[b]], FIFTH_PC[H[b]], sorted({PCm[H[b]], FIFTH_PC[H[b]]})]] for b in range(1, NBARS + 1)],
           doubling_pairs=[])
json.dump(cfg, open(OUT.replace('.gp5', '_verify.json'), 'w'))
