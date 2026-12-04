"""Song 10 (2026-12-04): 'Under the Ice' - djent / progressive metal story song mixing triplets (3:2), quintuplets (5:4),
sextuplets (6:4), septuplets (7:4, sparingly) and plain quarter-note beats.
B minor (B C# D E F# G A), 7-string drop A (A E A D G B E), 4/4 throughout, 112 BPM.
Unit = 16/7 ticks (engine gpcore_mix_s10): beat = 420 units = 960 ticks; bar = 1680 units."""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore_s10 as gpcore
from gpcore_s10 import *
from gpcore_mix_s10 import mrender, BEAT, BARU
from theory_s10 import midi

TEMPO = 112
SCALE = [11, 1, 2, 4, 6, 7, 9]          # B minor: B C# D E F# G A
def M(n, o): return midi(n, o)

GTR = [64, 59, 55, 50, 45, 40, 33]      # 7-string drop A, high -> low: E4 B3 G3 D3 A2 E2 A1
BASS = [43, 38, 33, 28, 21]             # 5-string bass drop A, high -> low: G2 D2 A1 E1 A0

reset()
SEC = {}
def sec(name, n):
    SEC[name] = section(name, n, '4/4') // 16 + 1
sec('Intro (clean/ambient, motif stated)', 8)          # 1-8
sec('Main groove (hook riff)', 8)                       # 9-16
sec('Verse 1', 8)                                       # 17-24
sec('Chorus 1 (big melodic)', 8)                        # 25-32
sec('Verse 2', 8)                                       # 33-40
sec('Chorus 2', 8)                                      # 41-48
sec('Bridge (contrasting, triplet feel)', 8)            # 49-56
sec('Breakdown (half-time)', 8)                         # 57-64
sec('Solo (lead over groove)', 8)                       # 65-72
sec('Final chorus (reprise, 7s climax)', 8)             # 73-80
sec('Outro (intro theme reprise)', 4)                   # 81-84
NBARS = len(gpcore.BARS)
BAR_START = {i + 1: b['start'] * 105 for i, b in enumerate(gpcore.BARS)}
def bs(bar): return BAR_START[bar]
(INTRO, MAIN, V1, CH1, V2, CH2, BRIDGE, BREAK, SOLO, FINAL, OUTRO) = [SEC[k] for k in SEC]
print(NBARS, SEC)

# ================= harmony (chord root per bar) =================
# B minor: i = Bm, bVI = G, bIII = D, bVII = A, iv = Em
PROG = {
    'intro':  ['Bm', 'Bm', 'Bm', 'A'],   # bar 3 kept on Bm: clean G3 over the bass motif F#3 was a close half-step rub
    'main':   ['Bm', 'Bm', 'G', 'A'],
    'verse':  ['Bm', 'Bm', 'G', 'A'],
    'chorus': ['G', 'D', 'A', 'Bm'],
    'bridge': ['Em', 'Em', 'G', 'A'],
    'break':  ['Bm', 'Bm', 'G', 'G'],
}
def fill(a, b, prog):
    for bar in range(a, b):
        H[bar] = prog[(bar - a) % len(prog)]
H = {}
fill(INTRO, MAIN, PROG['intro'])
fill(MAIN, V1, PROG['main'])
fill(V1, CH1, PROG['verse'])
fill(CH1, V2, PROG['chorus'])
fill(V2, CH2, PROG['verse'])
fill(CH2, BRIDGE, PROG['chorus'])
fill(BRIDGE, BREAK, PROG['bridge'])
fill(BREAK, SOLO, PROG['break'])
fill(SOLO, FINAL, PROG['main'])
fill(FINAL, OUTRO, PROG['chorus'])
fill(OUTRO, NBARS + 1, ['Bm', 'Bm', 'Bm', 'Bm'])
assert len(H) == NBARS, len(H)

# ================= instrument builders =================
rg = TrackBuilder(GTR, 'Rhythm Guitar (7-string drop A)')
cg = TrackBuilder(GTR, 'Clean Guitar (7-string drop A)')
lg = TrackBuilder(GTR, 'Lead Guitar (7-string drop A)')
ba = TrackBuilder(BASS, 'Bass (5-string drop A)')
vo = TrackBuilder(GTR, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

ACC, MED, GHO = 127, 95, 63
KICK, SNARE, HAT, OHAT, RIDE, CRASH, CHINA = 36, 38, 42, 46, 51, 49, 52
TOM_HI, TOM_MID, TOM_LO = 48, 45, 41

# chords: root pitch class and tones (pcs) for each chord symbol
CH = {
    'Bm': dict(root=11, tones=[11, 2, 6], fifth=6),
    'G':  dict(root=7,  tones=[7, 11, 2], fifth=2),
    'D':  dict(root=2,  tones=[2, 6, 9],  fifth=9),
    'A':  dict(root=9,  tones=[9, 1, 4],  fifth=4),
    'Em': dict(root=4,  tones=[4, 7, 11], fifth=11),
}

# 7-string drop A low->high: A1 E2 A2 D3 G3 B3 E4  (string numbers 7..1)
# low string A1 = midi 33; string 6 = E2 = 40 (a fifth above low string)
LOW = 33
def low_fret(pc, octave_shift=0):
    """fret on the lowest string (A1) for pitch class pc, lowest octave >= A1"""
    f = (pc - 9) % 12
    return f + 12 * octave_shift

def pow_low(ch, shift=0):
    """djent power chord on the bottom two strings: root on string 7, fifth on string 6 (same fret: 7->6 is a fifth)"""
    f = low_fret(CH[ch]['root'], shift)
    return [(7, f, 'normal'), (6, f, 'normal')]

def root_low(ch, shift=0):
    return [(7, low_fret(CH[ch]['root'], shift), 'normal')]

# bass 5-string drop A, high->low: G2 D2 A1 E1 A0 -> strings 1..5 ; lowest string 5 = A0 = midi 21
BASS_LOW = 21
def bass_low_fret(pc):
    return (pc - 9) % 12

# drums
DR = {}
PULSE_EV = []
def drum(pos, gms, vel=MED, pulse=False):
    if pulse:
        PULSE_EV.append(dict(start=pos, length=BEAT, vel=vel, notes=[(k + 1, gm, 'normal') for k, gm in enumerate(sorted(gms))], no_tie=True))
        return
    d = DR.setdefault(pos, {})
    for gm in gms:
        d[gm] = max(d.get(gm, 0), vel)
def flush_drums():
    ps = sorted(DR)
    total = gpcore.cursor * 105
    def grid_at(pos):
        for e in rg.ev + ba.ev:
            if e['start'] <= pos < e['start'] + e['length'] and e.get('grid') in ('trip', 'quint', 'sext', 'sept'):
                return e['grid']
        for e in rg.ev + ba.ev:
            if e['start'] == pos:
                return e.get('grid', 'straight')
        return 'straight'
    for i, pos in enumerate(ps):
        nxt = ps[i + 1] if i + 1 < len(ps) else total
        ln = max(1, min(nxt - pos, 1680))
        gms = sorted(DR[pos])
        dr.put(pos, ln, [(k + 1, gm, 'normal') for k, gm in enumerate(gms)], max(DR[pos].values()), no_tie=True, grid=grid_at(pos))
    DR.clear()
def merge_pulse():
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

# ================= CELLS =================
# one char per tuplet slot inside a beat: X accent, p palm-muted chug, . rest
# div: 3 = eighth-note triplets (3 slots), 5 = 16th quintuplets, 6 = 16th sextuplets, 7 = 16th septuplets,
#      4 = straight 16ths, 1 = plain quarter-note beat, 2 = two straight eighths, 8 = quarter-note stab + rest (short)
SLOT = {3: 140, 5: 84, 6: 70, 7: 60, 4: 105, 1: 420, 2: 210}
GRIDNAME = {3: 'trip', 5: 'quint', 6: 'sext', 7: 'sept', 4: 'straight', 1: 'straight', 2: 'straight'}
VELC = {'X': ACC, 'p': MED, 'x': MED, 'g': GHO}

def cell(tb, bar, beat, div, s, notes, ring=False, vel_scale=1.0):
    """Place a cell string in `beat` of `bar`. div 1 = quarter-note beat (let ring), div 8 = quarter stab, rest for the rest of the beat."""
    base = bs(bar) + beat * BEAT
    if div == 1:
        tb.put(base, BEAT, notes, ACC, ring=True, accent=True, grid='straight')
        return [base]
    if div == 8:       # quarter-note stab: one accented hit on the beat, a straight eighth long, then space
        tb.put(base, 210, notes, ACC, accent=True, grid='straight')
        return [base]
    step = SLOT[div]
    placed = []
    for i, ch in enumerate(s):
        if ch == '.':
            continue
        tb.put(base + i * step, step, notes, int(VELC[ch] * vel_scale), palm=(ch in 'pg'),
               grid=GRIDNAME[div], accent=(ch == 'X'), ring=ring)
        placed.append(base + i * step)
    return placed

# ================= HOOK RIFFS (one per section; each beat = (div, cell)) =================
# recurring THEME motif (rhythm): triplet | quintuplet | quarter | sextuplet   -- the "signal under the ice"
THEME   = [(3, 'X.X'), (5, 'Xp.Xp'), (1, 'Q'),   (6, 'Xp.Xp.')]     # triplet call, quint answer, quarter stab, sextuplet turnaround
THEME_V = [(3, 'X.X'), (5, 'Xp.Xp'), (1, 'Q'),   (6, 'XpX.Xp')]     # small variation: sext 2+2+2

VERSE   = [(3, 'XpX'), (1, 'Q'),     (5, 'X.Xp.'), (6, 'Xp.Xp.')]   # verse: triplet | quarter | quint | sext
VERSE_V = [(3, 'XpX'), (1, 'Q'),     (5, 'Xp.Xp'), (6, 'XpX.Xp')]

CHORUS  = [(1, 'Q'),   (3, 'X.X'),   (1, 'Q'),   (5, 'Xp.Xp')]      # chorus: open ringing quarters answered by triplet + quintuplet
CHORUS_V= [(1, 'Q'),   (3, 'XpX'),   (1, 'Q'),   (6, 'Xp.Xp.')]

BRIDGE_G= [(3, 'X.X'), (3, 'XpX'),   (1, 'Q'),   (3, 'X.X')]        # bridge guitar answer (triplet feel)
BREAK_R = [(1, 'Q'),   (1, 'Q'),     (6, 'Xp.Xp.'), (7, 'Xp.Xp.X')] # breakdown: two held quarters, sext answer, septuplet climax

def gtr_bar(bar, beats, ch=None, tb=None, up_shift=0, ring=False):
    tb = tb or rg
    ch = ch or H[bar]
    for beat, (div, s) in enumerate(beats):
        cell(tb, bar, beat, div, s, pow_low(ch, up_shift), ring=ring)

def kick_bar(bar, beats):
    for beat, (div, s) in enumerate(beats):
        base = bs(bar) + beat * BEAT
        if div in (1, 8):
            drum(base, [KICK], ACC); continue
        step = SLOT[div]
        for i, ch in enumerate(s):
            if ch != '.':
                drum(base + i * step, [KICK], VELC[ch])

def pulse_quarters(bar, drumno=RIDE, vel=MED):
    for b in range(4):
        drum(bs(bar) + b * BEAT, [drumno], vel, pulse=True)
def backbeat(bar, beats=(1, 3), vel=ACC):
    for b in beats:
        drum(bs(bar) + b * BEAT, [SNARE], vel, pulse=True)

# ================= BASS =================
# bass pitch helper: choose string for a midi pitch on the 5-string drop A bass (high->low G2 D2 A1 E1 A0)
def bass_note(pos, ln, m, vel=MED, grid='straight', ghost=False, palm=False):
    cands = []
    for i, t in enumerate(BASS):
        f = m - t
        if 0 <= f <= 17:
            cands.append((i + 1, f))
    # prefer frets 0-12, lower positions on higher strings are ok
    cands.sort(key=lambda c: (c[1] > 12, c[1]))
    s, f = cands[0]
    typ = 'dead' if ghost else 'normal'
    ba.put(pos, ln, [(s, f, typ)], vel, grid=grid, palm=palm)
    return (s, f)

PC = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'Bb': 10, 'B': 11}
def bm(name, octave):
    return 12 * (octave + 1) + PC[name]

# bass root midi for each chord, low register (A0..G#1) on the lowest string
def bass_root_midi(ch, oct_up=0):
    pc = CH[ch]['root']
    m = BASS_LOW + (pc - 9) % 12 + 12 * oct_up
    return m

def bass_fifth_midi(ch, oct_up=0):
    pc = CH[ch]['fifth']
    m = BASS_LOW + (pc - 9) % 12 + 12 * oct_up
    if m <= bass_root_midi(ch, oct_up):
        m += 12
    return m

# ================= BASS RIFF / FILL HELPERS =================
# A bass event: (beat, div, slot, kind, length_in_slots)
#   kind: 'R' root (low), 'R8' root octave up, '5' fifth, '5+' fifth octave, 'g' ghost root, 'c+' chromatic approach (half step below next root),
#         note names like ('n','D',2) = melodic pitch
def bass_ev(bar, beat, div, slot, kind, ln_slots=1, vel=MED, ch=None, ghost=False):
    ch = ch or H[bar]
    base = bs(bar) + beat * BEAT
    if div in (1,):
        step = BEAT
    else:
        step = SLOT[div]
    pos = base + slot * step
    ln = ln_slots * step
    grid = GRIDNAME.get(div, 'straight')
    if kind == 'R':
        m = bass_root_midi(ch)
    elif kind == 'R8':
        m = bass_root_midi(ch) + 12
    elif kind == '5':
        m = bass_fifth_midi(ch)
    elif kind == 'g':
        m = bass_root_midi(ch); ghost = True
    else:
        raise ValueError(kind)
    bass_note(pos, ln, m, GHO if ghost else vel, grid=grid, ghost=ghost, palm=True)

def bass_lock_bar(bar, beats, skip=()):
    """bass doubles the guitar cell attacks with the root (used where lock is wanted)"""
    for beat, (div, s) in enumerate(beats):
        if beat in skip:
            continue
        base = bs(bar) + beat * BEAT
        if div == 1:
            bass_ev(bar, beat, 1, 0, 'R', 1, ACC); continue
        step = SLOT[div]
        for i, c in enumerate(s):
            if c != '.':
                bass_ev(bar, beat, div, i, 'R', 1, VELC[c])

# ================= MELODIC NOTE PLACEMENT (clean gtr / lead / bass melodies / voice) =================
def place_mel(tb, pos, ln, m, vel=MED, grid='straight', string=None, ring=False, lo=0, hi=19):
    if string is None:
        s, f = tb.pitch(m, lo, hi)
    else:
        s = string; f = m - tb.tuning[string - 1]
    assert 0 <= f <= 24, (m, s, f)
    tb.put(pos, ln, [(s, f, 'normal')], vel, grid=grid, ring=ring)
    return f

# ================= MELODIC MOTIF: "the signal under the ice"  B - D - F# - E =================
#   rhythm: triplet (B) - quintuplet (D) - quarter (F#) - sextuplet (E), one note per beat, on the beat
MOTIF = [('B', 2), ('D', 3), ('F#', 3), ('E', 3)]     # (note, octave)  bass register
MOTIF_HI = [('B', 3), ('D', 4), ('F#', 4), ('E', 4)]  # clean guitar register

def motif_bar(tb, bar, notes=MOTIF, vel=MED, ring=True, beats=(0, 1, 2, 3), octave_shift=0, string=None):
    for k, beat in enumerate(beats):
        nm, o = notes[k]
        m = bm(nm, o + octave_shift)
        base = bs(bar) + beat * BEAT
        place_mel(tb, base, BEAT, m, vel, 'straight', string=string, ring=ring)

# ---------- 1. INTRO 1-8 : clean/ambient, BASS-LED (Schism-style): bass states the motif, clean guitar answers ----------
for bar in range(INTRO, MAIN):
    i = bar - INTRO
    ch = H[bar]
    # pad-like clean guitar: open ringing chord tones on beat 1 (whole bar) in bars 1-4 ; motif answer in 5-8
    if i < 4:
        # sustained clean chord (root + fifth + octave) whole bar
        r = CH[ch]['root']
        # voicing: low root on string 7, fifth on string 6, octave on string 5
        f = low_fret(r)
        cg.put(bs(bar), BARU, [(7, f, 'normal'), (6, f, 'normal'), (5, f, 'normal')], MED, ring=True, grid='straight')   # root, 5th, octave
    else:
        # clean guitar answers the bass with the motif one octave up, in the same beat-per-note rhythm but displaced to the off-beats? place on beats
        motif_bar(cg, bar, MOTIF_HI, MED, ring=True)
    # bass: states the motif (B D F# E) one note per beat, bars 1-8 ; bars 3,4 and 7,8 add a pickup fill
    motif_bar(ba, bar, MOTIF, MED, ring=False)
    if i in (3, 7):
        # bass pickup at the end of the bar: octave B on the last eighth of beat 4, leading into the next downbeat
        bass_note(bs(bar) + 3 * BEAT + 210, 210, bm('B', 2), MED, grid='straight')   # same octave as the motif, re-articulated pickup
# drums: soft pulse enters bar 5
for bar in range(INTRO + 4, MAIN):
    pulse_quarters(bar, RIDE, GHO)

# ================= BASS: lock + gap fills =================
# The bass doubles the guitar on the strong attacks but adds short pushes in the guitar's rests.
# FILL = list of (beat, div, slot, kind, length_slots) placed ONLY where the guitar cell has a rest.
def guitar_slots_hit(beats):
    """set of (beat, div, slot) the guitar hits"""
    hit = set()
    for beat, (div, s) in enumerate(beats):
        if div == 1:
            hit.add((beat, 'all'))
        elif div == 8:
            hit.add((beat, 0))
        else:
            for i, c in enumerate(s):
                if c != '.':
                    hit.add((beat, i))
    return hit

FILLS_LOG = []   # (bar, beat, div, slot, kind)
FILLS_SKIPPED = []
def guitar_attacks(bar, beat, div):
    """positions (units) of guitar rhythm attacks inside this beat of bar"""
    b0 = bs(bar) + beat * BEAT; b1 = b0 + BEAT
    return [e for e in rg.ev if b0 <= e['start'] < b1]
def _rest_slots(bar, beat, div):
    b0 = bs(bar) + beat * BEAT; step = SLOT[div]
    att = [e['start'] for e in guitar_attacks(bar, beat, div)]
    return [i for i in range(div if div != 1 else 1) if not any(a <= b0 + i * step < a2 for a, a2 in [(x['start'], x['start'] + x['length']) for x in guitar_attacks(bar, beat, div)])]

def bass_fill(bar, beat, div, slot, kind, ln_slots=1, vel=MED, ch=None):
    rs = _rest_slots(bar, beat, div)
    if slot not in rs:
        if rs:
            slot = min(rs, key=lambda i: abs(i - slot))
        else:
            FILLS_SKIPPED.append((bar, beat, div, slot, kind)); return
    if any((b, bt, d, sl) == (bar, beat, div, slot) for b, bt, d, sl, _ in FILLS_LOG):
        FILLS_SKIPPED.append((bar, beat, div, slot, kind)); return
    bass_ev(bar, beat, div, slot, kind, ln_slots, vel, ch)
    FILLS_LOG.append((bar, beat, div, slot, kind))

# main groove bass: lock on the accented hits, pushes in the rests
# THEME = beat1 triplet 'X.X' (rest slot 1) | beat2 quint 'Xp.Xp' (rest slot 2) | beat3 quarter | beat4 sext 'Xp.Xp.' (rest slots 2,5)
def bass_main_bar(bar, beats, fill_variant=0):
    bass_lock_bar(bar, beats)
    # pushes:
    bass_fill(bar, 0, 3, 1, 'R8', 1, MED)            # octave pop in the triplet rest
    bass_fill(bar, 1, 5, 2, '5', 1, MED)             # fifth in the quintuplet rest
    if fill_variant == 0:
        bass_fill(bar, 3, 6, 5, 'R8', 1, MED)        # pickup before next downbeat
    else:
        bass_fill(bar, 3, 6, 2, '5', 1, MED)
        bass_fill(bar, 3, 6, 5, 'R8', 1, ACC)

# ---------- 2. MAIN GROOVE 9-16 : heavy hook riff (THEME), repeated 4 bars, small variation on the 4th ----------
for bar in range(MAIN, V1):
    i = bar - MAIN
    beats = THEME if i % 4 != 3 else THEME_V
    gtr_bar(bar, beats)
    bass_main_bar(bar, beats, fill_variant=(1 if i % 4 == 3 else 0))
    kick_bar(bar, beats)
    pulse_quarters(bar, HAT)
    backbeat(bar)
drum(bs(MAIN), [CRASH], ACC, pulse=True)

# ---------- 3. VERSE 1 17-24 : verse riff (VERSE), vocal enters ----------
def bass_verse_bar(bar, beats, variant=0):
    bass_lock_bar(bar, beats)
    # VERSE = beat1 triplet 'XpX' (no rest) | beat2 quarter | beat3 quint 'X.Xp.' (rests slots 1, 4) | beat4 sext 'Xp.Xp.' (rests 2,5)
    bass_fill(bar, 2, 5, 1, 'R8', 1, MED)
    if variant:
        bass_fill(bar, 2, 5, 4, '5', 1, MED)
    bass_fill(bar, 3, 6, 5, 'R8', 1, MED)

for bar in range(V1, CH1):
    i = bar - V1
    beats = VERSE if i % 4 != 3 else VERSE_V
    gtr_bar(bar, beats)
    bass_verse_bar(bar, beats, variant=(i % 4 == 3))
    kick_bar(bar, beats)
    pulse_quarters(bar, HAT)
    backbeat(bar)
drum(bs(V1), [CRASH], ACC, pulse=True)

# ---------- 4. CHORUS 1 25-32 : big melodic chorus, open ringing chords ----------
def bass_chorus_bar(bar, beats, variant=0):
    bass_lock_bar(bar, beats)
    # CHORUS = beat1 quarter | beat2 triplet 'X.X' (rest slot 1) | beat3 quarter | beat4 quint 'Xp.Xp' (rest slot 2)
    bass_fill(bar, 1, 3, 1, '5', 1, MED)
    d4 = beats[3][0]
    if variant:
        bass_fill(bar, 3, d4, 2, 'R8', 1, ACC)
        bass_fill(bar, 3, d4, len(beats[3][1]) - 1, '5', 1, MED)
    else:
        bass_fill(bar, 3, d4, 2, 'R8', 1, MED)

for sec_start, sec_end in ((CH1, V2), (CH2, BRIDGE)):
    for bar in range(sec_start, sec_end):
        i = bar - sec_start
        beats = CHORUS if i % 4 != 3 else CHORUS_V
        gtr_bar(bar, beats, ring=True)
        bass_chorus_bar(bar, beats, variant=(i % 4 == 3))
        kick_bar(bar, beats)
        pulse_quarters(bar, RIDE)
        backbeat(bar)
    drum(bs(sec_start), [CRASH], ACC, pulse=True)

# ---------- 5. VERSE 2 33-40 ----------
for bar in range(V2, CH2):
    i = bar - V2
    beats = VERSE if i % 4 != 3 else VERSE_V
    gtr_bar(bar, beats)
    bass_verse_bar(bar, beats, variant=(i % 4 == 3))
    kick_bar(bar, beats)
    pulse_quarters(bar, HAT)
    backbeat(bar)
drum(bs(V2), [CRASH], ACC, pulse=True)

# ================= BRIDGE 49-56 : TOOL-STYLE BASS vs GUITAR BATTLE (all in 4/4) =================
# 49-50 bass CALL alone (melodic quintuplet riff, upper register)   51-52 guitar ANSWER (triplet/quarter riff) in the space
# 53-54 INTERLOCK: bass and guitar trade beat by beat, each in the other's rests   55-56 UNISON lock on big hits
# bass melodic pitches: upper register, frets ~5-12 on the D and G strings
def bass_mel(bar, beat, div, slot, name, octave, ln_slots=1, vel=MED):
    base = bs(bar) + beat * BEAT
    step = BEAT if div == 1 else SLOT[div]
    m = bm(name, octave)
    # prefer upper strings (1 = G2, 2 = D2) for the melodic register
    cands = []
    for i in (0, 1, 2):
        f = m - BASS[i]
        if 0 <= f <= 19:
            cands.append((i + 1, f))
    cands.sort(key=lambda c: (not (4 <= c[1] <= 14), c[0]))
    s, f = cands[0]
    ba.put(base + slot * step, ln_slots * step, [(s, f, 'normal')], vel, grid=GRIDNAME.get(div, 'straight'))

# bass call: one bar, quintuplet 16ths, melodic: beats 1-2 phrase, beats 3-4 answer
BASS_CALL_A = [  # (beat, slot, note, octave, len)
    (0, 0, 'B', 2, 1), (0, 2, 'D', 3, 1), (0, 3, 'E', 3, 2),
    (1, 0, 'F#', 3, 2), (1, 3, 'E', 3, 1), (1, 4, 'D', 3, 1),
    (2, 0, 'B', 2, 1), (2, 2, 'D', 3, 1), (2, 4, 'E', 3, 1),
    (3, 0, 'F#', 3, 3), (3, 3, 'A', 2, 2),
]
BASS_CALL_B = [
    (0, 0, 'B', 2, 1), (0, 2, 'D', 3, 1), (0, 3, 'E', 3, 2),
    (1, 0, 'F#', 3, 2), (1, 3, 'A', 3, 1), (1, 4, 'F#', 3, 1),
    (2, 0, 'E', 3, 2), (2, 3, 'D', 3, 2),
    (3, 0, 'B', 2, 5),
]
def bass_call(bar, phrase):
    for beat, slot, nm, o, ln in phrase:
        bass_mel(bar, beat, 5, slot, nm, o, ln, ACC if slot == 0 else MED)

# guitar answer: triplet/quarter riff (palm-muted chugs) on the low strings
GTR_ANSWER = [(3, 'XpX'), (1, 'Q'), (3, 'X.X'), (3, 'XpX')]
GTR_ANSWER_B = [(3, 'X.X'), (3, 'XpX'), (1, 'Q'), (6, 'Xp.Xp.')]

for bar in range(BRIDGE, BREAK):
    i = bar - BRIDGE
    ch = H[bar]
    if i < 2:
        # bass call alone
        bass_call(bar, BASS_CALL_A if i == 0 else BASS_CALL_B)
        # drums: tom groove supporting the bass
        for b in range(4):
            drum(bs(bar) + b * BEAT, [TOM_MID if b % 2 == 0 else TOM_LO], MED)
        pulse_quarters(bar, RIDE, GHO)
    elif i < 4:
        # guitar answer
        beats = GTR_ANSWER if i == 2 else GTR_ANSWER_B
        gtr_bar(bar, beats)
        kick_bar(bar, beats)
        pulse_quarters(bar, RIDE, MED)
        backbeat(bar)
    elif i < 6:
        # interlock: beat by beat trade. even beats = bass phrase (quintuplet), odd beats = guitar (triplet)
        for beat in range(4):
            if (beat % 2 == 0) == (i == 4):
                # bass beat: quintuplet melodic fragment
                frag = [(0, 'B', 2), (2, 'D', 3), (3, 'E', 3)] if beat in (0, 2) else [(0, 'F#', 3), (2, 'E', 3), (4, 'D', 3)]
                for slot, nm, o in frag:
                    bass_mel(bar, beat, 5, slot, nm, o, 1, ACC if slot == 0 else MED)
            else:
                cell(rg, bar, beat, 3, 'XpX', pow_low(ch))
                for s_ in (0, 1, 2):
                    drum(bs(bar) + beat * BEAT + s_ * 140, [KICK], MED)
        pulse_quarters(bar, RIDE, MED)
        backbeat(bar)
    else:
        # unison: bass and guitar lock together on the THEME rhythm, big hits
        beats = THEME if i == 6 else THEME_V
        gtr_bar(bar, beats)
        bass_lock_bar(bar, beats)
        kick_bar(bar, beats)
        pulse_quarters(bar, HAT)
        backbeat(bar)
    if i in (0, 2, 4, 6):
        drum(bs(bar), [CRASH], ACC, pulse=True)

# ---------- 8. BREAKDOWN 57-64 : half-time, held quarters + sext answer + septuplet climax ----------
def bass_break_bar(bar, beats, variant=0):
    bass_lock_bar(bar, beats)
    # BREAK_R = beat1 quarter | beat2 quarter | beat3 sext 'Xp.Xp.' (rests 2,5) | beat4 sept 'Xp.Xp.X' (rests 2,5)
    bass_fill(bar, 2, 6, 5, 'R8', 1, MED)
    if variant:
        bass_fill(bar, 2, 6, 2, '5', 1, MED)
    bass_fill(bar, 3, 7, 2, 'R8', 1, MED)

for bar in range(BREAK, SOLO):
    i = bar - BREAK
    beats = BREAK_R
    gtr_bar(bar, beats, ring=True)
    bass_break_bar(bar, beats, variant=(i % 2 == 1))
    # half-time drums: kick on guitar hits, snare on beat 3
    kick_bar(bar, beats)
    drum(bs(bar) + 2 * BEAT, [SNARE], ACC, pulse=True)
    for b in range(4):
        drum(bs(bar) + b * BEAT, [RIDE], MED, pulse=True)
drum(bs(BREAK), [CRASH], ACC, pulse=True)

# ---------- 9. SOLO 65-72 : lead over the main-groove hook ----------
for bar in range(SOLO, FINAL):
    i = bar - SOLO
    beats = THEME if i % 4 != 3 else THEME_V
    gtr_bar(bar, beats)
    bass_main_bar(bar, beats, fill_variant=(1 if i % 4 == 3 else 0))
    kick_bar(bar, beats)
    pulse_quarters(bar, RIDE)
    backbeat(bar)
drum(bs(SOLO), [CRASH], ACC, pulse=True)

# ---------- 10. FINAL CHORUS 73-80 : reprise of chorus, 7s climax in the last bars ----------
FINAL_7 = [(1, 'Q'), (3, 'X.X'), (1, 'Q'), (7, 'Xp.Xp.X')]     # chorus riff with the last beat as a septuplet climax
for bar in range(FINAL, OUTRO):
    i = bar - FINAL
    beats = CHORUS if i % 4 != 3 else (FINAL_7 if i >= 4 else CHORUS_V)
    gtr_bar(bar, beats, ring=True)
    bass_chorus_bar(bar, beats, variant=(i % 4 == 3 and i < 4))
    if i % 4 == 3 and i >= 4:
        bass_fill(bar, 3, 7, 2, 'R8', 1, MED)
        bass_fill(bar, 3, 7, 5, '5', 1, MED)
    kick_bar(bar, beats)
    pulse_quarters(bar, RIDE)
    backbeat(bar)
drum(bs(FINAL), [CRASH], ACC, pulse=True)

# ---------- 11. OUTRO 81-84 : intro theme reprise, clean, bass-led, final hit ----------
for bar in range(OUTRO, NBARS + 1):
    i = bar - OUTRO
    ch = H[bar]
    if i < 3:
        motif_bar(ba, bar, MOTIF, MED, ring=False)
        motif_bar(cg, bar, MOTIF_HI, MED, ring=True)
        if i == 2:
            pulse_quarters(bar, RIDE, GHO)
    else:
        # final hit
        f = low_fret(CH[ch]['root'])
        rg.put(bs(bar), BARU, [(7, f, 'normal'), (6, f, 'normal'), (5, f, 'normal')], ACC, ring=True, grid='straight')
        bass_note(bs(bar), BARU, bass_root_midi(ch), ACC)
        drum(bs(bar), [KICK], ACC)
        drum(bs(bar), [CRASH], ACC, pulse=True)
drum(bs(OUTRO), [CRASH], ACC, pulse=True)

# ================= LEAD: chorus melody (motif B D F# E developed) + solo =================
# lead on strings 1-3, frets 5-15 ; B minor pentatonic-safe notes B D E F# A
def lead_mel(bar, beat, div, slot, name, octave, ln_slots=1, vel=ACC):
    base = bs(bar) + beat * BEAT
    step = BEAT if div == 1 else SLOT[div]
    m = bm(name, octave)
    cands = []
    for i in (0, 1, 2):
        f = m - GTR[i]
        if 0 <= f <= 22:
            cands.append((i + 1, f))
    cands.sort(key=lambda c: (not (5 <= c[1] <= 17), c[0]))
    s, f = cands[0]
    lg.put(base + slot * step, ln_slots * step, [(s, f, 'normal')], vel, grid=GRIDNAME.get(div, 'straight'))

# chorus lead: sings the motif in long notes over the ringing chords: 2-bar phrase
CHORUS_LEAD = [  # (bar offset, beat, note, octave, length in beats)
    (0, 0, 'B', 4, 2), (0, 2, 'D', 5, 1), (0, 3, 'F#', 4, 1),
    (1, 0, 'E', 4, 2), (1, 2, 'D', 4, 2),
]
CHORUS_LEAD_B = [
    (0, 0, 'F#', 4, 2), (0, 2, 'A', 4, 1), (0, 3, 'B', 4, 1),
    (1, 0, 'A', 4, 2), (1, 2, 'F#', 4, 2),
]
def chorus_lead(start_bar, phrase):
    for bo, beat, nm, o, lb in phrase:
        base = bs(start_bar + bo) + beat * BEAT
        m = bm(nm, o)
        cands = []
        for i in (0, 1, 2):
            f = m - GTR[i]
            if 0 <= f <= 22:
                cands.append((i + 1, f))
        cands.sort(key=lambda c: (not (5 <= c[1] <= 17), c[0]))
        s, f = cands[0]
        lg.put(base, lb * BEAT, [(s, f, 'normal')], ACC, grid='straight')

for st in (CH1, CH2, FINAL):
    chorus_lead(st, CHORUS_LEAD)
    chorus_lead(st + 2, CHORUS_LEAD_B)
    chorus_lead(st + 4, CHORUS_LEAD)
    chorus_lead(st + 6, CHORUS_LEAD_B)

# ================= SOLO 65-72: lead phrases on tuplet grids (triplet / quintuplet / sextuplet), motif developed =================
# (beat, div, slot, note, octave, len_slots)
SOLO_P1 = [  # bars 65-66: triplet phrases
    (0, 3, 0, 'B', 4, 1), (0, 3, 1, 'D', 5, 1), (0, 3, 2, 'E', 5, 1),
    (1, 5, 0, 'F#', 5, 2), (1, 5, 3, 'E', 5, 2),
    (2, 1, 0, 'D', 5, 1),
    (3, 6, 0, 'E', 5, 1), (3, 6, 2, 'F#', 5, 2), (3, 6, 4, 'A', 4, 2),
]
SOLO_P2 = [  # bars 67-68
    (0, 3, 0, 'B', 4, 2), (0, 3, 2, 'D', 5, 1),
    (1, 5, 0, 'E', 5, 1), (1, 5, 2, 'F#', 5, 1), (1, 5, 3, 'A', 4, 2),
    (2, 1, 0, 'B', 4, 1),
    (3, 6, 0, 'D', 5, 2), (3, 6, 3, 'B', 4, 3),
]
SOLO_P3 = [  # bars 69-70
    (0, 3, 0, 'F#', 4, 1), (0, 3, 1, 'A', 4, 1), (0, 3, 2, 'B', 4, 1),
    (1, 5, 0, 'D', 5, 3), (1, 5, 3, 'E', 5, 2),
    (2, 1, 0, 'F#', 5, 1),
    (3, 6, 0, 'E', 5, 2), (3, 6, 2, 'D', 5, 2), (3, 6, 4, 'B', 4, 2),
]
SOLO_P4 = [  # bars 71-72: climb, then land on B
    (0, 3, 0, 'B', 4, 1), (0, 3, 1, 'D', 5, 1), (0, 3, 2, 'E', 5, 1),
    (1, 5, 0, 'F#', 5, 2), (1, 5, 2, 'A', 5, 3),
    (2, 1, 0, 'F#', 5, 1),
    (3, 6, 0, 'E', 5, 2), (3, 6, 3, 'D', 5, 3),
]
def solo_phrase(bar, phrase):
    for beat, div, slot, nm, o, ln in phrase:
        lead_mel(bar, beat, div, slot, nm, o, ln, ACC if slot == 0 else MED)

solo_phrase(SOLO + 0, SOLO_P1)
solo_phrase(SOLO + 1, SOLO_P2)
solo_phrase(SOLO + 2, SOLO_P3)
solo_phrase(SOLO + 3, SOLO_P4)
solo_phrase(SOLO + 4, SOLO_P1)
solo_phrase(SOLO + 5, SOLO_P2)
solo_phrase(SOLO + 6, SOLO_P3)
solo_phrase(SOLO + 7, SOLO_P4)

# ================= VOCALS + LYRICS =================
# Story: a night-shift radio operator at a polar station picks up a pulse pattern from under the ice - the rhythm her lost
# brother used to tap on the kitchen table. She answers it. In the end the signal fades, and she keeps the melody.
ly = LyricPlacer(vo)
def sing_line(bar, beat_off_beats, notes, text, vel=ACC):
    """notes: list of (name, octave, length_in_beats) placed sequentially from bar/beat"""
    pos = bs(bar) + int(beat_off_beats * BEAT)
    syl = [s for s in text.replace('-', ' ').split(' ') if s]
    assert len(syl) == len(notes), (text, len(syl), len(notes))
    seq = []
    for nm, o, lb in notes:
        seq.append((bm(nm, o), int(lb * BEAT)))
    ly.sing(pos, seq, text, vel)

Q = 1      # quarter
E = 0.5    # eighth
H2 = 2

# Verse 1 (17-24): one phrase per 2 bars (8 beats)
sing_line(17, 0, [('B',3,Q),('D',4,Q),('E',4,Q),('D',4,Q), ('B',3,2*Q)],
          'Night-shift lis-tens low')
sing_line(19, 0, [('B',3,Q),('D',4,Q),('E',4,Q),('F#',4,Q), ('E',4,Q),('D',4,Q),('B',3,2*Q)],
          'Pulse be-neath the ice calls me')
sing_line(21, 0, [('B',3,Q),('D',4,Q),('E',4,Q),('F#',4,Q), ('E',4,Q),('D',4,Q),('B',3,2*Q)],
          'Three puls-es, then a five, six')
sing_line(23, 0, [('A',3,Q),('B',3,Q),('D',4,Q),('E',4,Q), ('D',4,Q),('B',3,Q),('A',3,2*Q)],
          'The rhythm he once tapped for me')

# Chorus (25-32)
sing_line(25, 0, [('F#',4,Q),('E',4,Q),('D',4,Q),('E',4,Q), ('F#',4,Q),('B',3,3*Q)],
          'Call from un-der the ice')
sing_line(27, 0, [('B',3,Q),('D',4,Q),('E',4,Q),('F#',4,Q), ('E',4,Q),('D',4,2*Q)],
          'I kept the light a-live')
sing_line(29, 0, [('F#',4,Q),('E',4,Q),('D',4,Q),('E',4,Q), ('F#',4,Q),('B',3,3*Q)],
          'Call from un-der the ice')
sing_line(31, 0, [('B',3,Q),('D',4,Q),('E',4,Q),('F#',4,Q), ('E',4,Q),('D',4,Q),('B',3,2*Q)],
          'Sig-nal is the song I hear')

# Verse 2 (33-40)
sing_line(33, 0, [('B',3,Q),('D',4,Q),('E',4,Q),('F#',4,Q), ('E',4,Q),('D',4,Q),('B',3,2*Q)],
          'Ice be-gins to crack and groan')
sing_line(35, 0, [('A',3,Q),('B',3,Q),('D',4,Q),('E',4,Q), ('D',4,Q),('B',3,Q),('A',3,2*Q)],
          'Send the mel-o-dy down deep')
sing_line(37, 0, [('B',3,Q),('D',4,Q),('E',4,Q),('F#',4,Q), ('A',4,Q),('F#',4,Q),('E',4,Q),('D',4,Q)],
          'If you are down be-low, tap back')
sing_line(39, 0, [('B',3,Q),('D',4,Q),('E',4,Q),('D',4,Q), ('B',3,2*Q)],
          'One pulse for yes, stay')

# Chorus 2 (41-48)
sing_line(41, 0, [('F#',4,Q),('E',4,Q),('D',4,Q),('E',4,Q), ('F#',4,Q),('B',3,3*Q)],
          'Call from un-der the ice')
sing_line(43, 0, [('B',3,Q),('D',4,Q),('E',4,Q),('F#',4,Q), ('E',4,Q),('D',4,2*Q)],
          'I kept the light a-live')
sing_line(45, 0, [('F#',4,Q),('E',4,Q),('D',4,Q),('E',4,Q), ('F#',4,Q),('B',3,3*Q)],
          'Call from un-der the ice')
sing_line(47, 0, [('B',3,Q),('D',4,Q),('E',4,Q),('F#',4,Q), ('E',4,Q),('D',4,Q),('B',3,2*Q)],
          'Sig-nal is the song I hear')

# Bridge (49-56): short vocal answers between the battle
sing_line(51, 0, [('B',3,Q),('D',4,Q),('E',4,2*Q)], 'I hear you')
sing_line(53, 0, [('F#',4,Q),('E',4,Q),('D',4,Q),('B',3,Q)], 'Tap back to me')

# Breakdown (57-64): chant
sing_line(57, 0, [('B',3,2*Q),('D',4,2*Q)], 'Un-der')
sing_line(59, 0, [('E',4,2*Q),('D',4,2*Q)], 'the ice')
sing_line(61, 0, [('B',3,2*Q),('D',4,2*Q)], 'Un-der')
sing_line(63, 0, [('F#',4,2*Q),('B',3,2*Q)], 'the ice')

# Final chorus (73-80)
sing_line(73, 0, [('F#',4,Q),('E',4,Q),('D',4,Q),('E',4,Q), ('F#',4,Q),('B',3,3*Q)],
          'Call from un-der the ice')
sing_line(75, 0, [('B',3,Q),('D',4,Q),('E',4,Q),('F#',4,Q), ('E',4,Q),('D',4,2*Q)],
          'I kept the light a-live')
sing_line(77, 0, [('F#',4,Q),('A',4,Q),('B',4,Q),('A',4,Q), ('F#',4,Q),('E',4,Q),('D',4,2*Q)],
          'Sig-nal fades, I keep the tune')
sing_line(79, 0, [('B',3,Q),('D',4,Q),('E',4,Q),('F#',4,Q), ('E',4,Q),('D',4,Q),('B',3,2*Q)],
          'Send it back a-cross the ice')


# ================= RENDER =================
song = new_song('Under the Ice', TEMPO, 'Grok Bot')
t_rg = add_track('Rhythm Guitar (7-string drop A)', GTR, 30, 0); mrender(t_rg, rg.ev)
t_cg = add_track('Clean Guitar (7-string drop A)', GTR, 27, 1); mrender(t_cg, cg.ev)
t_lg = add_track('Lead Guitar (7-string drop A)', GTR, 30, 2); mrender(t_lg, lg.ev)
t_ba = add_track('Bass (5-string drop A)', BASS, 34, 3); mrender(t_ba, ba.ev)
t_vo = add_track('Voice', GTR, 53, 4); mrender(t_vo, vo.ev)
t_dr = add_track('Drums', [0] * 6, 0, 9, percussion=True)
flush_drums()
mrender(t_dr, dr.ev)
mrender(t_dr, merge_pulse(), voice=1, append=False)
attach_lyrics(5, ly.lyrics_string())
from guitarpro import write
OUT = '/workspace/songs/2026-12-04/10_Under_the_Ice_djent_B-minor.gp5'
write(song, OUT)
print('wrote', OUT, 'seconds', dur_seconds(TEMPO))
