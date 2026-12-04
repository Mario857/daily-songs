"""Song 09 (2026-12-04): 'Six-Seven Switch' - technical groove metal alternating real 6:4 sextuplets and 7:4 septuplets.
F Phrygian (F Gb Ab Bb C Db Eb), 6-string drop Bb tuning, 4/4 throughout, 105 BPM.
Unit = 16/7 ticks (engine gpcore_mix_s09): beat = 420 units = 960 ticks; bar = 1680 units."""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore_s09 as gpcore
from gpcore_s09 import *
from gpcore_mix_s09 import mrender, BEAT, BARU
from theory_s09 import midi

TEMPO = 105
SCALE = [5, 6, 8, 10, 0, 1, 3]          # F Phrygian: F Gb Ab Bb C Db Eb
def M(n, o): return midi(n, o)

GTR = [60, 55, 51, 46, 41, 34]          # drop Bb: high -> low C4 G3 Eb3 Bb2 F2 Bb1
BASS = [39, 34, 29, 22]                 # Eb2 Bb1 F1 Bb0 (4-string, drop Bb)

reset()
SEC = {}
def sec(name, n):
    SEC[name] = section(name, n, '4/4') // 16 + 1
sec('Intro (motif in 6s)', 8)
sec('Groove A (beat by beat 6-7-6-7)', 8)
sec('Groove B (bar by bar 6 / 7)', 8)
sec('Ramp up 4-5-6-7', 8)
sec('Against: guitar 7s vs kick 6s', 8)
sec('Breakdown (half-time)', 8)
sec('Motif restated: 6s then 7s', 8)
sec('Solo (lead over groove)', 12)
sec('Ramp down 7-6-5-4 + final groove', 8)
sec('Outro (motif)', 8)
NBARS = len(gpcore.BARS)
BAR_START = {i + 1: b['start'] * 105 for i, b in enumerate(gpcore.BARS)}   # gpcore sixteenth slot = 240 ticks = 105 units
def bs(bar): return BAR_START[bar]
INTRO, GROOVEA, GROOVEB, RAMPUP, AGAINST, BREAK, RESTATE, SOLO, RAMPDOWN, OUTRO = [SEC[k] for k in SEC]
print(NBARS, SEC)

# harmony per bar (root names)
H = {}
for b in range(1, NBARS + 1, 4):
    for i, c in enumerate(['F', 'F', 'Gb', 'Eb']):
        if b + i <= NBARS: H[b + i] = c
for b in range(INTRO, GROOVEA): H[b] = 'F'
for b in range(BREAK, RESTATE):
    H[b] = ['F', 'F', 'F', 'F', 'Gb', 'Gb', 'Eb', 'Eb'][b - BREAK]
for b in range(RESTATE, SOLO):
    H[b] = ['F', 'F', 'F', 'F', 'Gb', 'Gb', 'Eb', 'Eb'][b - RESTATE]
for b in range(OUTRO, NBARS + 1): H[b] = 'F'
H[NBARS - 1] = 'Gb'; H[NBARS] = 'F'
assert len(H) == NBARS

# ================= instrument builders =================
rg = TrackBuilder(GTR, 'Rhythm Guitar (drop Bb)')
lg = TrackBuilder(GTR, 'Lead Guitar (drop Bb)')
ba = TrackBuilder(BASS, 'Bass (drop Bb)')
dr = TrackBuilder([0] * 6, 'Drums')

ACC, MED, GHO = 127, 95, 63
KICK, SNARE, HAT, OHAT, RIDE, CRASH, CHINA = 36, 38, 42, 46, 51, 49, 52

# power chord shapes (high string first): root on lowest string (Bb1) + fifth on string 5 (F2, same fret because 6->5 is a fifth in drop Bb)
# drop Bb low to high: Bb1 F2 Bb2 Eb3 G3 C4 -> string6->5 is a fifth (same fret), string5->4 is a fourth (+2 frets)
POWF = {'F': 7, 'Gb': 8, 'Eb': 5, 'Db': 3, 'Bb': 0, 'Ab': 10, 'C': 2}   # fret on lowest string Bb1 (drop Bb: 6->5 is a fifth)
def pow_notes(root, up=False):
    f = POWF[root]
    if up:   # root on string 5 (E2) + fifth on string 4 (A2)
        f5 = f + 5          # string 5 is a fifth above string 6: same pitch is +5 frets? no: E2 open -> same pitch one octave ... see check
        return [(5, f5, 'normal'), (4, f5 + 2, 'normal')]
    return [(6, f, 'normal'), (5, f, 'normal')]

BASSROOT = {'F': 7, 'Gb': 8, 'Eb': 5, 'Db': 3, 'Bb': 0, 'Ab': 10, 'C': 2}   # fret on bass string 4 (Bb0)

# drums merged per position
DR = {}
PULSE = set()
PULSE_EV = []
def drum(pos, gms, vel=MED, pulse=False):
    if pulse:
        # quarter pulse / backbeat / crashes live in drum voice 2 so they stay plain quarter notes
        PULSE_EV.append(dict(start=pos, length=BEAT, vel=vel, notes=[(k + 1, gm, 'normal') for k, gm in enumerate(sorted(gms))], no_tie=True))
        return
    d = DR.setdefault(pos, {})
    for gm in gms:
        d[gm] = max(d.get(gm, 0), vel)
def flush_drums():
    ps = sorted(DR)
    total = gpcore.cursor * 105
    for i, pos in enumerate(ps):
        nxt = ps[i + 1] if i + 1 < len(ps) else total
        ln = max(1, min(nxt - pos, 1680))
        gms = sorted(DR[pos])
        dr.put(pos, ln, [(k + 1, gm, 'normal') for k, gm in enumerate(gms)], max(DR[pos].values()), no_tie=True)
    DR.clear()

def merge_pulse():
    """merge pulse hits at the same position (e.g. snare + ride) into one event"""
    merged = {}
    for e in PULSE_EV:
        m = merged.setdefault(e['start'], dict(e, notes=[]))
        for n in e['notes']:
            if n[1] not in [x[1] for x in m['notes']]:
                m['notes'].append(n)
        m['vel'] = max(m['vel'], e['vel'])
    out = []
    for pos in sorted(merged):
        e = merged[pos]
        e['notes'] = [(k + 1, n[1], 'normal') for k, n in enumerate(sorted(e['notes'], key=lambda n: n[1]))]
        out.append(e)
    return out

# ================= CELLS (song 06 chug-and-rest style) =================
# one char per tuplet slot inside a beat: X accent, p palm-muted chug, . rest
# quintuplet (5 slots, used only in the ramps): A23 = 'Xp.Xp' (2+3), B32 = 'Xpp.X' (3+2)
# sextuplet  (6 slots): C33 = 'Xp.Xp.' (3+3 with rests), D222 = 'XpX.Xp' (2+2+2 with a rest in the middle group)
# septuplet  (7 slots): E223 = 'Xp.Xp.X' (2+2+3), F34 = 'Xpp.Xp.' (3+4), G43 = 'Xp.Xppp' (4+3)
A23, B32 = 'Xp.Xp', 'Xpp.X'
C33, D222 = 'Xp.Xp.', 'XpX.Xp'   # D222 = 2+2+2 with rest (bounced)
E223, F34, G43 = 'Xp.Xp.X', 'Xpp.Xp.', 'Xp.Xppp'
F232, F322, C42, C24 = 'Xp.X.Xp', 'Xpp.XpX', 'Xppp.X', 'Xp.Xpp'
QTR = 'Q'                        # plain quarter-note beat (one held / let-ring power chord on the beat)
SLOT = {7: 60, 6: 70, 5: 84, 4: 105, 1: 420}      # units per slot for 7-, 6-, 5-, 4-subdivision of a beat
GRIDNAME = {7: 'sept', 6: 'sext', 5: 'quint', 4: 'straight', 1: 'straight'}
VELC = {'X': ACC, 'p': MED, 'x': MED, 'g': GHO}

def cell(tb, bar, beat, div, s, root, up=False, vel_scale=1.0, accent_flag=False):
    """Place a cell string (one char per tuplet slot) in `beat` (0..3) of `bar` with subdivision `div` (7, 6, 5 or 4)."""
    base = bs(bar) + beat * BEAT
    if div == 1:      # plain quarter-note beat: let-ring power chord for the whole beat
        tb.put(base, BEAT, pow_notes(root, up), ACC, ring=True, accent=True, grid='straight')
        return [base]
    step = SLOT[div]
    placed = []
    for i, ch in enumerate(s):
        if ch == '.':
            continue
        tb.put(base + i * step, step, pow_notes(root, up), int(VELC[ch] * vel_scale), palm=(ch in 'pg'),
               grid=GRIDNAME[div], accent=(ch == 'X'))
        placed.append(base + i * step)
    return placed

def bass_cell(bar, beat, div, s, root, vel_scale=1.0):
    base = bs(bar) + beat * BEAT
    if div == 1:
        ba.put(base, BEAT, [(4, BASSROOT[root], 'normal')], ACC, grid='straight')
        return [base]
    step = SLOT[div]
    placed = []
    for i, ch in enumerate(s):
        if ch == '.':
            continue
        ba.put(base + i * step, step, [(4, BASSROOT[root], 'normal')], int(VELC[ch] * vel_scale), palm=True,
               grid=GRIDNAME[div])
        placed.append(base + i * step)
    return placed

def kick_cell(bar, beat, div, s):
    base = bs(bar) + beat * BEAT
    if div == 1:
        drum(base, [KICK], ACC)
        return [base]
    step = SLOT[div]
    placed = []
    for i, ch in enumerate(s):
        if ch == '.':
            continue
        drum(base + i * step, [KICK], VELC[ch])
        placed.append(base + i * step)
    return placed

def pulse_quarters(bar, drumno=RIDE, vel=MED):
    for b in range(4):
        drum(bs(bar) + b * BEAT, [drumno], vel, pulse=True)
def backbeat(bar, beats=(1, 3), vel=ACC):
    for b in beats:
        drum(bs(bar) + b * BEAT, [SNARE], vel, pulse=True)

# ================= MOTIF =================
# Motif = one bar of alternating cells: beat1 C(3+3)  beat2 D(2+2+2)  beat3 C(3+3)  beat4 D(2+2+2)   [sextuplet form]
# The same cell sequence is "restated" with septuplet cells: beat1 E(2+2+3) beat2 F(3+4) beat3 E beat4 G(4+3)
MOTIF_6 = [(6, C33), (6, D222), (6, C33), (6, D222)]
MOTIF_7 = [(7, E223), (7, F34), (7, E223), (7, G43)]
ALT_67 = [(6, C33), (7, E223), (6, D222), (7, F34)]       # beat-by-beat 6-7-6-7
ALT_76 = [(7, G43), (6, C33), (7, E223), (6, D222)]       # beat-by-beat 7-6-7-6

def groove_bar(bar, beats, roots=None, gtr=True, bass=True, kick=True, vel_scale=1.0, up=False):
    """beats: list of 4 (div, cellstring). roots: per-beat root names (default bar root)."""
    roots = roots or [H[bar]] * 4
    for beat, (div, s) in enumerate(beats):
        r = roots[beat]
        if gtr:
            cell(rg, bar, beat, div, s, r, up=up, vel_scale=vel_scale)
        if bass:
            bass_cell(bar, beat, div, s, r, vel_scale)
        if kick:
            kick_cell(bar, beat, div, s)

def all_same(div, s):
    return [(div, s)] * 4

# ---------- 1. INTRO 1-8 : motif in 6s (guitar enters alone, then band) ----------
for bar in range(INTRO, GROOVEA):
    i = bar - INTRO
    roots = ['F'] * 4
    if i < 2:
        # bars 1-2: guitar alone, softer (like song 06 intro bars 3-4 feel)
        groove_bar(bar, MOTIF_6, roots, bass=False, kick=False)
    elif i < 4:
        groove_bar(bar, MOTIF_6, roots, kick=False)
        pulse_quarters(bar, RIDE)
    else:
        groove_bar(bar, MOTIF_6, roots)
        pulse_quarters(bar, RIDE)
        backbeat(bar)

# ---------- 2. GROOVE A 9-16 : beat by beat 6-7-6-7, locked, but the cells are permuted from bar to bar ----------
# each entry: 4 beats (div, cell). div 1 = plain quarter-note beat.
GA = [
    [(6, C33),   (7, E223),  (6, D222),  (7, F34)],     # bar 9  : 6(3+3) 7(2+2+3) 6(2+2+2) 7(3+4)
    [(6, D222),  (7, F232),  (6, C42),   (7, G43)],     # bar 10 : 6(2+2+2) 7(2+3+2) 6(4+2) 7(4+3)
    [(6, C42),   (7, F322),  (6, C24),   (7, E223)],    # bar 11 : 6(4+2) 7(3+2+2) 6(2+4) 7(2+2+3)
    [(6, C33),   (7, G43),   (1, QTR),   (7, F232)],    # bar 12 : 6 7 quarter 7   (quarter-note stab)
    [(6, C24),   (7, F34),   (6, C33),   (7, F322)],    # bar 13 : 6(2+4) 7(3+4) 6(3+3) 7(3+2+2)
    [(6, D222),  (7, E223),  (6, C42),   (7, F232)],    # bar 14
    [(1, QTR),   (7, F322),  (6, D222),  (7, G43)],     # bar 15 : quarter 7 6 7
    [(6, C33),   (7, F34),   (6, C24),   (1, QTR)],     # bar 16 : 6 7 6 quarter (turnaround into groove B)
]
for bar in range(GROOVEA, GROOVEB):
    i = bar - GROOVEA
    groove_bar(bar, GA[i])
    pulse_quarters(bar, HAT)
    backbeat(bar)
drum(bs(GROOVEA), [CRASH], ACC, pulse=True)

# ---------- 3. GROOVE B 17-24 : bar by bar - bars of all 6s alternate with bars of all 7s, cells permuted each time ----------
GB = {
    0: [(6, C33),  (6, D222), (6, C42),  (6, C24)],      # bar 17 : all 6s, four different cells
    1: [(7, E223), (7, F232), (7, F322), (7, G43)],      # bar 18 : all 7s, four different groupings
    2: [(6, C24),  (6, C42),  (6, D222), (6, C33)],      # bar 19 : all 6s, reversed order
    3: [(7, F34),  (7, G43),  (7, E223), (7, F232)],     # bar 20 : all 7s, rotated
    4: [(6, C33),  (6, C42),  (1, QTR),  (6, D222)],     # bar 21 : 6 6 quarter 6
    5: [(7, E223), (7, F322), (1, QTR),  (7, F34)],      # bar 22 : 7 7 quarter 7
    6: [(6, D222), (6, C24),  (6, C33),  (6, C42)],      # bar 23 : all 6s
    7: [(7, G43),  (7, F232), (7, F34),  (1, QTR)],      # bar 24 : 7 7 7 quarter
}
for bar in range(GROOVEB, RAMPUP):
    i = bar - GROOVEB
    groove_bar(bar, GB[i])
    pulse_quarters(bar, HAT)
    backbeat(bar)
drum(bs(GROOVEB), [CRASH], ACC, pulse=True)

# ---------- 4. RAMP UP 25-32 : accelerating 4 -> 5 -> 6 -> 7 across beats, then back 7 -> 6 -> 5 -> 4 ----------
# straight-16th cell with the same bounce: 'Xp.X' (4 slots)
S4 = 'Xp.X'
RAMP_A = [(4, S4), (5, A23), (6, C33), (7, E223)]        # 4-5-6-7 accelerating
RAMP_B = [(7, F34), (6, C33), (5, B32), (4, S4)]         # 7-6-5-4 decelerating
RAMP_A2 = [(4, 'Xpx.'), (5, B32), (6, D222), (7, F232)]  # 4-5-6-7 with different cells
RAMP_B2 = [(7, G43), (6, C42), (5, A23), (1, QTR)]       # 7-6-5-quarter: the ramp lands on a quarter-note stab
RAMPS = [RAMP_A, RAMP_B, RAMP_A2, RAMP_B2, RAMP_A, RAMP_B, RAMP_A2, RAMP_B2]
for bar in range(RAMPUP, AGAINST):
    i = bar - RAMPUP
    groove_bar(bar, RAMPS[i])
    pulse_quarters(bar, HAT)
    backbeat(bar)
drum(bs(RAMPUP), [CRASH], ACC, pulse=True)

# ---------- 5. AGAINST 33-40 : guitar + bass on 7s, kick on 6s (2 bars), then swapped; cells permuted ----------
AG_G7 = [[(7, E223), (7, F34), (7, E223), (7, G43)], [(7, F232), (7, F322), (7, G43), (7, E223)]]
AG_K6 = [[(6, C33), (6, D222), (6, C42), (6, C24)], [(6, C24), (6, C33), (6, D222), (6, C42)]]
for bar in range(AGAINST, BREAK):
    i = bar - AGAINST
    swap = (i % 4) >= 2              # first 2 bars of each 4: guitar 7 / kick 6; next 2: guitar 6 / kick 7
    v = (i // 4) % 2                 # second half uses the other permutation set
    if not swap:
        groove_bar(bar, AG_G7[v], kick=False)
        for beat, (div, s_) in enumerate(AG_K6[v]):
            kick_cell(bar, beat, div, s_)
    else:
        groove_bar(bar, AG_K6[v], kick=False)
        for beat, (div, s_) in enumerate(AG_G7[v]):
            kick_cell(bar, beat, div, s_)
    pulse_quarters(bar, RIDE)
    backbeat(bar)
drum(bs(AGAINST), [CRASH], ACC, pulse=True)

# ---------- 6. BREAKDOWN 41-48 : half-time, heavy quarter hits; 5-vs-6 tuplet answers on beats 3-4 ----------
def power_hit(tb, pos, ln, root, vel=ACC, up=True):
    tb.put(pos, ln, pow_notes(root, up=up), vel, grid='straight')

for bar in range(BREAK, RESTATE):
    i = bar - BREAK
    s = bs(bar)
    root = H[bar]
    # beats 1-2: heavy sustained power chord (half note); beat 3: tuplet answer cell; beat 4: tuplet answer cell
    power_hit(rg, s + 0, 840, root, ACC)
    ans = [[(6, C33), (7, E223)], [(7, F232), (6, D222)], [(6, C42), (7, F34)], [(7, G43), (6, C24)]][i % 4]
    for k, (div, cs) in enumerate(ans):
        cell(rg, bar, 2 + k, div, cs, root, up=True)
    st_f = BASSROOT[root]
    ba.put(s + 0, 840, [(4, st_f, 'normal')], ACC)
    for k, (div, cs) in enumerate(ans):
        bass_cell(bar, 2 + k, div, cs, root)
    # drums half-time: kick on 1, snare on 3, ride quarters
    drum(s + 0, [KICK], ACC)
    drum(s + 0, [CRASH if i == 0 else RIDE], ACC, pulse=True)
    drum(s + 840, [SNARE], ACC, pulse=True)
    for b in range(4):
        if b != 0:
            drum(s + b * BEAT, [RIDE], MED, pulse=True)
    for k, (div, cs) in enumerate(ans):
        kick_cell(bar, 2 + k, div, cs)

# ---------- 7. MOTIF RESTATED 49-56 : motif in sextuplets (49-52) then the same motif in septuplets (53-56), each bar developed ----------
RS6 = [
    [(6, C33),  (6, D222), (6, C33),  (6, D222)],     # 49 : motif in 6s (statement)
    [(6, D222), (6, C33),  (6, C42),  (6, C24)],      # 50 : answer order, 4+2 / 2+4
    [(6, C33),  (6, C42),  (6, D222), (1, QTR)],      # 51 : 6 6 6 quarter
    [(6, C24),  (6, D222), (6, C33),  (6, C42)],      # 52
]
RS7 = [
    [(7, E223), (7, F34),  (7, E223), (7, G43)],      # 53 : motif restated in 7s
    [(7, F232), (7, F322), (7, G43),  (7, E223)],     # 54 : rotations
    [(7, E223), (7, G43),  (1, QTR),  (7, F34)],      # 55 : 7 7 quarter 7
    [(7, F322), (7, E223), (7, F232), (7, G43)],      # 56
]
for bar in range(RESTATE, SOLO):
    i = bar - RESTATE
    groove_bar(bar, RS6[i] if i < 4 else RS7[i - 4])
    pulse_quarters(bar, RIDE)
    backbeat(bar)
drum(bs(RESTATE), [CRASH], ACC, pulse=True)
drum(bs(RESTATE + 4), [CRASH], ACC, pulse=True)

# ---------- 8. SOLO 57-68 (12 bars): lead plays melodic tuplet phrases over the 6/7 groove ----------
def lead_note(pos, ln, nm, octave, vel=ACC, grid='auto'):
    # keep the lead on the G string (string 2) in one hand position, frets 5-15
    fr = M(nm, octave) - lg.tuning[1]
    assert 0 <= fr <= 22, (nm, octave, fr)
    lg.put(pos, ln, [(2, fr, 'normal')], vel, grid=grid)

# lead phrases written by hand as (slot index within beat, note, octave, length in slots); grid per beat
SOLO_6A = {
    0: [(0, 'F', 4, 3), (3, 'Ab', 4, 1), (4, 'Bb', 4, 2)],
    1: [(0, 'Ab', 4, 2), (2, 'Bb', 4, 2), (4, 'Ab', 4, 2)],
    2: [(0, 'F', 4, 3), (3, 'Eb', 4, 3)],
    3: [(0, 'Eb', 4, 2), (2, 'C', 4, 2), (4, 'Bb', 4, 2)],
}
SOLO_7A = {
    0: [(0, 'F', 4, 2), (2, 'Ab', 4, 2), (4, 'Bb', 4, 3)],
    1: [(0, 'C', 4, 3), (3, 'Bb', 4, 2), (5, 'Ab', 4, 2)],
    2: [(0, 'Bb', 4, 2), (2, 'Ab', 4, 2), (4, 'F', 4, 3)],
    3: [(0, 'Eb', 4, 3), (3, 'F', 4, 4)],
}
SOLO_6B = {
    0: [(0, 'C', 4, 2), (2, 'Eb', 4, 1), (3, 'F', 4, 3)],
    1: [(0, 'F', 4, 3), (3, 'Eb', 4, 3)],
    2: [(0, 'Eb', 4, 1), (1, 'F', 4, 1), (2, 'Ab', 4, 2), (4, 'Bb', 4, 2)],
    3: [(0, 'Ab', 4, 2), (2, 'F', 4, 4)],
}
SOLO_7B = {
    0: [(0, 'Ab', 4, 2), (2, 'Bb', 4, 2), (4, 'C', 4, 3)],
    1: [(0, 'Bb', 4, 3), (3, 'Ab', 4, 4)],
    2: [(0, 'Ab', 4, 2), (2, 'F', 4, 2), (4, 'Eb', 4, 3)],
    3: [(0, 'F', 4, 7)],
}
# chord-aware substitution so the melody never rubs a half step against the chord of the bar
SUBO = {
    'F':  {},
    'Gb': {'F': ('Gb', 0), 'C': ('Db', 0)},
    'Eb': {'F': ('Eb', 0)},
}
def solo_bar(bar, phrase, div):
    s = bs(bar)
    root = H[bar]
    step = SLOT[div]
    for beat in range(4):
        for k, nm, o, ln in phrase[beat]:
            if nm in SUBO[root]:
                nm2, d = SUBO[root][nm]
                nm, o = nm2, o + d
            lead_note(s + beat * BEAT + k * step, ln * step, nm, o, ACC if k == 0 else MED, GRIDNAME[div])

SOLO_BACK = [
    [(6, C33),  (7, E223),  (6, D222), (7, F34)],
    [(6, C42),  (7, F232),  (6, C24),  (7, F322)],
    [(7, G43),  (6, C33),   (7, E223), (6, D222)],
    [(6, D222), (1, QTR),   (7, F34),  (6, C42)],
]
for bar in range(SOLO, RAMPDOWN):
    i = bar - SOLO
    groove_bar(bar, SOLO_BACK[i % 4])
    pulse_quarters(bar, RIDE)
    backbeat(bar)
    blk = i // 2
    phrase, div = [(SOLO_6A, 6), (SOLO_7A, 7), (SOLO_6B, 6), (SOLO_7B, 7)][blk % 4]
    solo_bar(bar, phrase, div)
drum(bs(SOLO), [CRASH], ACC, pulse=True)

# ---------- 9. RAMP DOWN 7-6-5-4 + FINAL GROOVE 69-76 (8 bars) ----------
RAMP_D1 = [(7, F34),  (6, C33),  (5, B32), (4, S4)]       # 7-6-5-4
RAMP_D2 = [(7, E223), (6, D222), (5, A23), (1, QTR)]      # 7-6-5-quarter
RAMP_D3 = [(7, G43),  (6, C42),  (5, B32), (4, 'Xpx.')]   # 7-6-5-4 other cells
RAMP_D4 = [(7, F322), (6, C24),  (5, A23), (1, QTR)]
FINAL = RAMPDOWN + 4          # 69-72 ramp down; 73-76 final groove -> OUTRO at 77
RD = [RAMP_D1, RAMP_D2, RAMP_D3, RAMP_D4]
for bar in range(RAMPDOWN, FINAL):
    i = bar - RAMPDOWN
    groove_bar(bar, RD[i])
    pulse_quarters(bar, HAT)
    backbeat(bar)
drum(bs(RAMPDOWN), [CRASH], ACC, pulse=True)

FG = [
    [(6, C33),  (7, E223), (6, D222), (7, F34)],
    [(7, F232), (6, C42),  (7, G43),  (6, C24)],
]
for bar in range(FINAL, OUTRO):
    i = bar - FINAL
    # final groove: locked 6-7-6-7 / 7-6-7-6 permutations, last 2 bars: guitar 7s vs kick 6s (against)
    if i < 2:
        groove_bar(bar, FG[i])
    else:
        groove_bar(bar, MOTIF_7, kick=False)
        for beat, (div, s_) in enumerate(MOTIF_6):
            kick_cell(bar, beat, div, s_)
    pulse_quarters(bar, HAT)
    backbeat(bar)
drum(bs(FINAL), [CRASH], ACC, pulse=True)

# ---------- 10. OUTRO 77-84 : motif returns, alternating 6s / 7s, thins, final hits ----------
for bar in range(OUTRO, NBARS + 1):
    i = bar - OUTRO
    if i < 6:
        groove_bar(bar, MOTIF_6 if i % 2 == 0 else MOTIF_7)
        if i < 4:
            pulse_quarters(bar, RIDE)
            backbeat(bar)
# last two bars: ringing hits
last2 = [bs(NBARS - 1), bs(NBARS)]
rg.ev = [e for e in rg.ev if not (last2[0] <= e['start'] < last2[1] + BARU)]
ba.ev = [e for e in ba.ev if not (last2[0] <= e['start'] < last2[1] + BARU)]
for b in (NBARS - 1, NBARS):
    rg.put(bs(b), BARU, pow_notes(H[b]), ACC, grid='straight')
    ba.put(bs(b), BARU, [(4, BASSROOT[H[b]], 'normal')], ACC)
drum(bs(NBARS - 1), [KICK], ACC)
drum(bs(NBARS - 1), [CRASH], ACC, pulse=True)
drum(bs(NBARS), [KICK], ACC)
drum(bs(NBARS), [CRASH], ACC, pulse=True)
drum(bs(OUTRO), [CRASH], ACC, pulse=True)

# ================= RENDER =================
song = new_song('Six-Seven Switch', TEMPO, 'Grok Bot')
tg = add_track('Rhythm Guitar (drop Bb)', GTR, 30, 0); mrender(tg, rg.ev)
tl = add_track('Lead Guitar (drop Bb)', GTR, 30, 1); mrender(tl, lg.ev)
tb_ = add_track('Bass (drop Bb)', BASS, 34, 2); mrender(tb_, ba.ev)
td = add_track('Drums', [0] * 6, 0, 9, percussion=True)
flush_drums()
ex = dr.ev
mrender(td, ex)
mrender(td, merge_pulse(), voice=1, append=False)
from guitarpro import write
OUT = '/workspace/songs/2026-12-04/09_Six_Seven_Switch_tech-groove-metal_F-phrygian_dropBb.gp5'
write(song, OUT)
print('wrote', OUT, 'seconds', dur_seconds(TEMPO))

PCm = {'F': 5, 'Gb': 6, 'Eb': 3}
FIFTH_PC = {'F': 0, 'Gb': 1, 'Eb': 10}
cfg = dict(scale=SCALE, bass_track=3, chord_tracks=[1], drum_track=4, chord_top_track=1,
           bar_chords=[[[0, PCm[H[b]], FIFTH_PC[H[b]], sorted({PCm[H[b]], FIFTH_PC[H[b]]})]] for b in range(1, NBARS + 1)],
           doubling_pairs=[])
json.dump(cfg, open(OUT.replace('.gp5', '_verify.json'), 'w'))
