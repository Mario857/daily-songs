"""Song 08 (2026-12-04): 'Five-Six Switch' - technical groove metal alternating real 5:4 quintuplets and 6:4 sextuplets.
C# Phrygian (C# D E F# G# A B), 6-string drop A tuning, 4/4 throughout. Unit = 16 ticks (beat = 60 units)."""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore_s08 as gpcore
from gpcore_s08 import *
from gpcore_mix_s08 import mrender, BEAT, BARU
from theory_s08 import midi

TEMPO = 128
SCALE = [1, 2, 4, 6, 8, 9, 11]          # C# Phrygian: C# D E F# G# A B
def M(n, o): return midi(n, o)

GTR = [59, 54, 50, 45, 40, 33]          # drop A: high -> low B3 F#3 D3 A2 E2 A1
BASS = [38, 33, 28, 21]                 # D2 A1 E1 A0  (4-string, drop A)

reset()
SEC = {}
def sec(name, n):
    SEC[name] = section(name, n, '4/4') // 16 + 1
sec('Intro (motif in 5s)', 8)
sec('Groove A (beat by beat 5-6-5-6)', 8)
sec('Groove B (bar by bar 5 / 6)', 8)
sec('Ramp up 4-5-6', 8)
sec('Against: guitar 5s vs kick 6s', 8)
sec('Breakdown (half-time)', 8)
sec('Motif restated: 5s then 6s', 8)
sec('Solo (lead over groove)', 16)
sec('Ramp down 6-5-4 + final groove', 16)
sec('Outro (motif)', 8)
NBARS = len(gpcore.BARS)
BAR_START = {i + 1: b['start'] * 15 for i, b in enumerate(gpcore.BARS)}
def bs(bar): return BAR_START[bar]
INTRO, GROOVEA, GROOVEB, RAMPUP, AGAINST, BREAK, RESTATE, SOLO, RAMPDOWN, OUTRO = [SEC[k] for k in SEC]
print(NBARS, SEC)

# harmony per bar (root names)
H = {}
for b in range(1, NBARS + 1, 4):
    for i, c in enumerate(['C#', 'C#', 'D', 'B']):
        if b + i <= NBARS: H[b + i] = c
for b in range(INTRO, GROOVEA): H[b] = 'C#'
for b in range(BREAK, RESTATE):
    H[b] = ['C#', 'C#', 'C#', 'C#', 'D', 'D', 'B', 'B'][b - BREAK]
for b in range(RESTATE, SOLO):
    H[b] = ['C#', 'C#', 'C#', 'C#', 'D', 'D', 'B', 'B'][b - RESTATE]
for b in range(OUTRO, NBARS + 1): H[b] = 'C#'
H[NBARS - 1] = 'D'; H[NBARS] = 'C#'
assert len(H) == NBARS

# ================= instrument builders =================
rg = TrackBuilder(GTR, 'Rhythm Guitar (drop A)')
lg = TrackBuilder(GTR, 'Lead Guitar (drop A)')
ba = TrackBuilder(BASS, 'Bass (drop A)')
dr = TrackBuilder([0] * 6, 'Drums')

ACC, MED, GHO = 127, 95, 63
KICK, SNARE, HAT, OHAT, RIDE, CRASH, CHINA = 36, 38, 42, 46, 51, 49, 52

# power chord shapes (high string first): root on lowest string (A1) + fifth on string 5 (E2, fret+7 because 6->5 is a fifth in drop A)
# drop A low to high: A1 E2 A2 D3 F#3 B3 -> string6->5 is a fifth (same fret), string5->4 is a fourth (+2 frets)
POWF = {'C#': 4, 'D': 5, 'B': 2, 'A': 0, 'E': 7, 'F#': 9, 'G#': 11, 'G': 10}
def pow_notes(root, up=False):
    f = POWF[root]
    if up:   # root on string 5 (E2) + fifth on string 4 (A2)
        f5 = f + 5          # string 5 is a fifth above string 6: same pitch is +5 frets? no: E2 open -> same pitch one octave ... see check
        return [(5, f5, 'normal'), (4, f5 + 2, 'normal')]
    return [(6, f, 'normal'), (5, f, 'normal')]

BASSROOT = {'C#': 4, 'D': 5, 'B': 2, 'A': 0, 'E': 7, 'F#': 9, 'G#': 11}   # fret on bass string 4 (A0)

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
    total = gpcore.cursor * 15
    for i, pos in enumerate(ps):
        nxt = ps[i + 1] if i + 1 < len(ps) else total
        ln = max(1, min(nxt - pos, 240))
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
# quintuplet (5 slots): A23 = 'Xp.Xp' (2+3), B32 = 'Xpp.X' (3+2)
# sextuplet  (6 slots): C33 = 'Xp.Xp.' (3+3 with rests), D222 = 'XpX.Xp' (2+2+2 with a rest in the middle group)
A23, B32 = 'Xp.Xp', 'Xpp.X'
C33, D222 = 'Xp.Xp.', 'XpX.Xp'   # D222 = 2+2+2 with rest (bounced)
SLOT = {5: 12, 6: 10, 4: 15}      # units per slot for 5-, 6-, 4-subdivision of a beat
GRIDNAME = {5: 'quint', 6: 'sext', 4: 'straight'}
VELC = {'X': ACC, 'p': MED, 'x': MED, 'g': GHO}

def cell(tb, bar, beat, div, s, root, up=False, vel_scale=1.0, accent_flag=False):
    """Place a cell string (one char per tuplet slot) in `beat` (0..3) of `bar` with subdivision `div` (5, 6 or 4)."""
    base = bs(bar) + beat * BEAT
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
# Motif = one bar of alternating cells: beat1 A(2+3)  beat2 B(3+2)  beat3 A(2+3)  beat4 B(3+2)   [quintuplet form]
# The same cell sequence is "restated" with sextuplet cells: beat1 C(3+3) beat2 D(2+2+2) beat3 C beat4 D
MOTIF_5 = [(5, A23), (5, B32), (5, A23), (5, B32)]
MOTIF_6 = [(6, C33), (6, D222), (6, C33), (6, D222)]
ALT_56 = [(5, A23), (6, C33), (5, B32), (6, D222)]       # beat-by-beat 5-6-5-6
ALT_65 = [(6, C33), (5, A23), (6, D222), (5, B32)]       # beat-by-beat 6-5-6-5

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

# ---------- 1. INTRO 1-8 : motif in 5s (guitar enters softly, then full) ----------
for bar in range(INTRO, GROOVEA):
    i = bar - INTRO
    roots = ['C#'] * 4
    if i < 2:
        # bars 1-2: guitar alone, softer (like song 06 intro bars 3-4 feel)
        groove_bar(bar, MOTIF_5, roots, bass=False, kick=False)
    elif i < 4:
        groove_bar(bar, MOTIF_5, roots, kick=False)
        pulse_quarters(bar, RIDE)
    else:
        groove_bar(bar, MOTIF_5, roots)
        pulse_quarters(bar, RIDE)
        backbeat(bar)

# ---------- 2. GROOVE A 9-16 : beat by beat 5-6-5-6, locked (guitar = bass = kick) ----------
for bar in range(GROOVEA, GROOVEB):
    groove_bar(bar, ALT_56)
    pulse_quarters(bar, HAT)
    backbeat(bar)
drum(bs(GROOVEA), [CRASH], ACC, pulse=True)

# ---------- 3. GROOVE B 17-24 : bar by bar - bars of all 5s alternate with bars of all 6s ----------
for bar in range(GROOVEB, RAMPUP):
    i = bar - GROOVEB
    if i % 2 == 0:
        groove_bar(bar, MOTIF_5)
    else:
        groove_bar(bar, MOTIF_6)
    pulse_quarters(bar, HAT)
    backbeat(bar)
drum(bs(GROOVEB), [CRASH], ACC, pulse=True)

# ---------- 4. RAMP UP 25-32 : accelerating 4 -> 5 -> 6 across beats, then back ----------
# straight-16th cell with the same bounce: 'Xp.X' (4 slots)
S4 = 'Xp.X'
RAMP_A = [(4, S4), (5, A23), (6, C33), (6, D222)]        # 4-5-6-6 accelerating
RAMP_B = [(6, C33), (5, B32), (4, S4), (4, 'X.x.')]      # 6-5-4-4 decelerating, last beat opens
for bar in range(RAMPUP, AGAINST):
    i = bar - RAMPUP
    groove_bar(bar, RAMP_A if i % 2 == 0 else RAMP_B)
    pulse_quarters(bar, HAT)
    backbeat(bar)
drum(bs(RAMPUP), [CRASH], ACC, pulse=True)

# ---------- 5. AGAINST 33-40 : guitar + bass on 5s, kick on 6s (2 bars), then swapped ----------
for bar in range(AGAINST, BREAK):
    i = bar - AGAINST
    swap = (i % 4) >= 2              # first 2 bars of each 4: guitar 5 / kick 6; next 2: guitar 6 / kick 5
    if not swap:
        groove_bar(bar, MOTIF_5, kick=False)
        for beat, (div, s) in enumerate(MOTIF_6):
            kick_cell(bar, beat, div, s)
    else:
        groove_bar(bar, MOTIF_6, kick=False)
        for beat, (div, s) in enumerate(MOTIF_5):
            kick_cell(bar, beat, div, s)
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
    power_hit(rg, s + 0, 120, root, ACC)
    ans = [(5, B32), (6, C33)] if i % 2 == 0 else [(6, D222), (5, A23)]
    for k, (div, cs) in enumerate(ans):
        cell(rg, bar, 2 + k, div, cs, root, up=True)
    st_f = BASSROOT[root]
    ba.put(s + 0, 120, [(4, st_f, 'normal')], ACC)
    for k, (div, cs) in enumerate(ans):
        bass_cell(bar, 2 + k, div, cs, root)
    # drums half-time: kick on 1, snare on 3, ride quarters
    drum(s + 0, [KICK], ACC)
    drum(s + 0, [CRASH if i == 0 else RIDE], ACC, pulse=True)
    drum(s + 120, [SNARE], ACC, pulse=True)
    for b in range(4):
        if b != 0:
            drum(s + b * BEAT, [RIDE], MED, pulse=True)
    for k, (div, cs) in enumerate(ans):
        kick_cell(bar, 2 + k, div, cs)

# ---------- 7. MOTIF RESTATED 49-56 : motif in quintuplets (49-52) then the same motif in sextuplets (53-56) ----------
for bar in range(RESTATE, SOLO):
    i = bar - RESTATE
    groove_bar(bar, MOTIF_5 if i < 4 else MOTIF_6)
    pulse_quarters(bar, RIDE)
    backbeat(bar)
drum(bs(RESTATE), [CRASH], ACC, pulse=True)
drum(bs(RESTATE + 4), [CRASH], ACC, pulse=True)

# ---------- 8. SOLO 57-72 (16 bars): lead plays melodic tuplet phrases over the 5/6 groove ----------
def lead_note(pos, ln, nm, octave, vel=ACC, grid='auto'):
    # keep the lead on the top string in one hand position (frets 7-19)
    fr = M(nm, octave) - lg.tuning[0]
    assert 0 <= fr <= 22, (nm, octave, fr)
    lg.put(pos, ln, [(1, fr, 'normal')], vel, grid=grid)

# lead phrases written by hand as (slot index within beat, note, octave, length in slots); grid per beat
SOLO_5A = {  # quintuplet beat -> notes
    0: [(0, 'C#', 5, 2), (2, 'E', 5, 1), (3, 'F#', 5, 2)],
    1: [(0, 'C#', 5, 1), (1, 'B', 4, 2), (3, 'G#', 4, 2)],
    2: [(0, 'B', 4, 2), (2, 'C#', 5, 3)],
    3: [(0, 'E', 5, 2), (2, 'F#', 5, 1), (3, 'E', 5, 2)],
}
SOLO_6A = {
    0: [(0, 'C#', 5, 3), (3, 'E', 5, 1), (4, 'F#', 5, 2)],
    1: [(0, 'E', 5, 2), (2, 'F#', 5, 2), (4, 'E', 5, 2)],
    2: [(0, 'C#', 5, 3), (3, 'B', 4, 3)],
    3: [(0, 'B', 4, 2), (2, 'G#', 4, 2), (4, 'F#', 4, 2)],
}
SOLO_5B = {
    0: [(0, 'G#', 4, 2), (2, 'B', 4, 1), (3, 'C#', 5, 2)],
    1: [(0, 'C#', 5, 3), (3, 'B', 4, 2)],
    2: [(0, 'B', 4, 1), (1, 'C#', 5, 1), (2, 'E', 5, 2), (4, 'F#', 5, 1)],
    3: [(0, 'E', 5, 2), (2, 'C#', 5, 3)],
}
SOLO_6B = {
    0: [(0, 'E', 5, 2), (2, 'F#', 5, 2), (4, 'E', 5, 2)],
    1: [(0, 'F#', 5, 3), (3, 'E', 5, 3)],
    2: [(0, 'F#', 5, 2), (2, 'E', 5, 2), (4, 'C#', 5, 2)],
    3: [(0, 'C#', 5, 6)],
}
# chord-aware substitution so the melody never rubs a half step against the chord of the bar
SUB = {
    'C#': {},
    'D':  {'C#': 'D'},
    'B':  {'C#': 'B'},
}
# per-chord melodic substitution (name, octave) keeping the melody inside the chord's safe tones
SUBO = {
    'C#': {},
    'D':  {'C#': ('D', 0), 'G#': ('A', 0)},
    'B':  {'C#': ('B', -1)},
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

for bar in range(SOLO, RAMPDOWN):
    i = bar - SOLO
    # backing groove: locked 5/6 alternation, thinned (guitar chugs softer) so the lead is on top
    groove_bar(bar, ALT_56 if (i // 4) % 2 == 0 else ALT_65)
    pulse_quarters(bar, RIDE)
    backbeat(bar)
    blk = i // 2
    phrase, div = [(SOLO_5A, 5), (SOLO_6A, 6), (SOLO_5B, 5), (SOLO_6B, 6)][blk % 4]
    solo_bar(bar, phrase, div)
drum(bs(SOLO), [CRASH], ACC, pulse=True)

# ---------- 9. RAMP DOWN 6-5-4 + FINAL GROOVE 73-88 (16 bars) ----------
RAMP_D1 = [(6, C33), (5, B32), (4, S4), (5, A23)]       # 6-5-4 ... 5
RAMP_D2 = [(6, D222), (5, A23), (4, 'Xpx.'), (4, S4)]   # 6-5-4-4
FINAL = RAMPDOWN + 8          # 73-80 ramp down; 81-88 final groove -> OUTRO at 89
for bar in range(RAMPDOWN, FINAL):
    i = bar - RAMPDOWN
    groove_bar(bar, RAMP_D1 if i % 2 == 0 else RAMP_D2)
    pulse_quarters(bar, HAT)
    backbeat(bar)
drum(bs(RAMPDOWN), [CRASH], ACC, pulse=True)

for bar in range(FINAL, OUTRO):
    i = bar - FINAL
    # final groove: locked 5-6-5-6, last 2 bars: guitar 5s vs kick 6s (against) to finish the idea
    if i < 6:
        groove_bar(bar, ALT_56 if i % 2 == 0 else ALT_65)
    else:
        groove_bar(bar, MOTIF_5, kick=False)
        for beat, (div, s) in enumerate(MOTIF_6):
            kick_cell(bar, beat, div, s)
    pulse_quarters(bar, HAT)
    backbeat(bar)
drum(bs(FINAL), [CRASH], ACC, pulse=True)

# ---------- 10. OUTRO 89-96 : motif returns (5s), thins, final hit ----------
for bar in range(OUTRO, NBARS + 1):
    i = bar - OUTRO
    if i < 6:
        groove_bar(bar, MOTIF_5 if i % 2 == 0 else MOTIF_6)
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
song = new_song('Five-Six Switch', TEMPO, 'Grok Bot')
tg = add_track('Rhythm Guitar (drop A)', GTR, 30, 0); mrender(tg, rg.ev)
tl = add_track('Lead Guitar (drop A)', GTR, 30, 1); mrender(tl, lg.ev)
tb_ = add_track('Bass (drop A)', BASS, 34, 2); mrender(tb_, ba.ev)
td = add_track('Drums', [0] * 6, 0, 9, percussion=True)
flush_drums()
ex = dr.ev
mrender(td, ex)
mrender(td, merge_pulse(), voice=1, append=False)
from guitarpro import write
OUT = '/workspace/songs/2026-12-04/08_Five_Six_Switch_tech-groove-metal_C-sharp-phrygian_dropA.gp5'
write(song, OUT)
print('wrote', OUT, 'seconds', dur_seconds(TEMPO))

PCm = {'C#': 1, 'D': 2, 'B': 11}
FIFTH_PC = {'C#': 8, 'D': 9, 'B': 6}
cfg = dict(scale=SCALE, bass_track=3, chord_tracks=[1], drum_track=4, chord_top_track=1,
           bar_chords=[[[0, PCm[H[b]], FIFTH_PC[H[b]], sorted({PCm[H[b]], FIFTH_PC[H[b]]})]] for b in range(1, NBARS + 1)],
           doubling_pairs=[])
json.dump(cfg, open(OUT.replace('.gp5', '_verify.json'), 'w'))
