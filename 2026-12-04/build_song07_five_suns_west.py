"""Song 07 (2026-12-04): stoner metal built on 5:4 quintuplets. G minor blues (blues b5 = Db as passing tone),
C standard tuning, 80 BPM, 4/4 throughout. Grid unit = 48 ticks: 16th quintuplet = 4 units, straight 16th = 5,
quarter = 20, bar = 80, quarter-quintuplet (5:4 per bar) = 16, eighth-quintuplet = 8."""
import os, sys, json, bisect
sys.path.insert(0, '/workspace/song07')
import gpcore_s07 as g6
from gpcore_s07 import *
from gpcore_quint_s07 import qrender, U, BEAT, BAR
from guitarpro import SlideType, BendEffect, BendType, BendPoint

TEMPO = 80
NN = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']
def M(n, o): return NN.index(n) + 12 * (o + 1)
def pc(n): return NN.index(n)

# G natural minor: G A Bb C D Eb F  (+ blues b5 Db as an intentional passing tone, reported separately)
SCALE = [pc(x) for x in ('G', 'A', 'Bb', 'C', 'D', 'Eb', 'F')]
BLUE = pc('C#')   # Db, the blues b5 of G

GTR = [60, 55, 51, 46, 41, 36]          # C standard, high -> low: C4 G3 Eb3 Bb2 F2 C2
BASS = [39, 34, 29, 24]                 # C standard bass: Eb2 Bb1 F1 C1

reset()
SEC = {}
ORDER = []
def sec(name, n):
    SEC[name] = section(name, n, '4/4') + 1
    ORDER.append((name, SEC[name], n))

# ---------------- form: 60 bars @ 80 BPM = 3:00 ----------------
sec('Intro (motif in eighth-quintuplets, chug preview)', 4)          # 1-4
sec('Riff A (theme: rest-and-chug quintuplets 2+3 / 3+2)', 8)                 # 5-12
sec('Verse 1', 8)                                                     # 13-20
sec('Chorus 1 (rolling quarter-quintuplets)', 8)                      # 21-28
sec('Verse 2', 8)                                                     # 29-36
sec('Desert jam / psychedelic solo (wah lead over drone riff)', 10)   # 37-46
sec('Doom (crushing slow, half-time, quarter-quintuplets)', 8)        # 47-54
sec('Outro (final chorus, motif returns, let-ring)', 6)               # 55-60
def bs(bar): return g6.BARS[bar - 1]['start'] * 5      # units at bar start
NBARS = len(g6.BARS)

# ---------------- harmony per bar ----------------
# (root pc, fifth pc, chord-tone pcs)
def P5(root):
    r = pc(root); return (r, (r + 7) % 12, [r, (r + 7) % 12])
def TRI(root, third):
    r = pc(root); return (r, (r + 7) % 12, [r, pc(third), (r + 7) % 12])
CH = {
    'G5': P5('G'), 'Bb5': P5('Bb'), 'C5': P5('C'), 'D5': P5('D'), 'Eb5': P5('Eb'), 'F5': P5('F'),
    'Gm': TRI('G', 'Bb'), 'Eb': TRI('Eb', 'G'), 'Cm': TRI('C', 'Eb'),
}
H = {}
def setH(b0, lst):
    for i, c in enumerate(lst):
        H[b0 + i] = c
# section starts: Intro 1, RiffA 5, V1 13, Ch1 21, V2 29, Jam 37, Doom 47, Outro 55
setH(1,  ['G5'] * 4)
setH(5,  ['G5', 'G5', 'Bb5', 'G5'] * 2)
setH(13, ['G5', 'G5', 'Eb5', 'F5'] * 2)
setH(21, ['Eb5', 'F5', 'G5', 'G5'] * 2)
setH(29, ['G5', 'G5', 'Eb5', 'F5'] * 2)
setH(37, ['G5'] * 10)
setH(47, ['G5', 'G5', 'Eb5', 'Eb5', 'F5', 'F5', 'G5', 'G5'])
setH(55, ['Eb5', 'F5', 'G5', 'G5', 'Eb5', 'G5'])
assert len(H) == NBARS, (len(H), NBARS)

# ---------------- guitar shapes (high -> low), C standard ----------------
# strings: 6=C2 5=F2 4=Bb2 3=Eb3 2=G3 1=C4
def _f(string_pitch, target_pc, lo=0):
    f = (target_pc - string_pitch) % 12
    while f < lo: f += 12
    return f
def lowpow(ch):
    """root on low C string (6), 5th on F string (5)."""
    r = _f(36, CH[ch][0])
    return ['x', 'x', 'x', 'x', r + 2, r]
def fpow(ch):
    """root on F string (5), 5th on Bb string (4)."""
    r = _f(41, CH[ch][0])
    return ['x', 'x', 'x', r + 2, r, 'x']
def lowoct(ch):
    """octave shape: root low C string, octave on Bb string (4)."""
    r = _f(36, CH[ch][0])
    o = _f(46, CH[ch][0])
    return ['x', 'x', 'x', o, 'x', r]
def snote(string, midi):
    """fret for midi on a given string (1-based, high->low)."""
    f = midi - GTR[string - 1]
    assert 0 <= f <= 24, (string, midi, f)
    return f

# ======================= tracks =======================
rg = TrackBuilder(GTR, 'Rhythm Guitar')
lg = TrackBuilder(GTR, 'Lead Guitar')
ba = TrackBuilder(BASS, 'Bass')
dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(GTR, 'Vocal Melody')
og = TrackBuilder(GTR, 'Organ (pad)')
K, SN, HHc, HHo, CR, RD, T1, T2, FT = 36, 38, 42, 46, 49, 51, 48, 45, 41

def at(bar, off=0):
    return bs(bar) + off

VEL = {'X': ACC, 'x': MED, 'p': MED, 'g': GHO, 'D': ACC, 'm': GHO, 'o': ACC}

# ---------------- riff cells on the quintuplet grids ----------------
# 16th-quintuplet grid: 5 slots per quarter beat (4 units each).  Cells are 5-char strings.
#   X accent (open, loud)  x medium  p palm-muted  g ghost palm-muted  D dead accent  . rest  o octave shape
# Shuffle cells (quintuplet "triplet-ish" swing, long-short 3+2):
SH32 = 'X..x.'     # accent on the beat, answer on slot 3 of 5  -> long (3) + short (2)
SH23 = 'X.x..'     # accent on the beat, answer on slot 2 of 5  -> short (2) + long (3)
# eighth-quintuplet grid: 5 slots per half-note (8 units each)
# quarter-quintuplet grid (5:4 per bar): 5 slots per bar (16 units each)

def shape_for(ch, chord, shape=None):
    if shape is not None:
        return shape
    if ch == 'o':
        return lowoct(chord)
    return lowpow(chord)

def qcell(tb, bar, q, s, chord, ln=4, shape=None, ring=True, maxlen=None, chug=False, **kw):
    """Place a cell string s on the quintuplet grid starting at quintuplet slot q (counted from bar start; may cross the
    barline). ln = units per slot (4 = 16th quintuplet, 8 = 8th quintuplet, 16 = quarter quintuplet).
    Each attack rings until the next attack of this cell (let-ring stoner sustains), capped by maxlen."""
    base = bs(bar)
    idx = [i for i, c in enumerate(s) if c != '.']
    for k, i in enumerate(idx):
        c = s[i]
        nxt = idx[k + 1] if k + 1 < len(idx) else len(s)
        L = (nxt - i) * ln
        if chug:
            L = ln                       # bouncy rest-and-chug: each chug is one quintuplet slot, the '.' slots stay rests
        if maxlen is not None:
            L = min(L, maxlen)
        notes = tb.shape(shape_for(c, chord, shape), 'dead' if c in 'Dm' else 'normal')
        kw2 = dict(kw)
        kw2['grid'] = kw2.get('grid', 'qbar' if ln >= 8 else 'quint')
        tb.put(base + (q + i) * ln, L, notes, VEL[c], palm=(c in 'pg') or chug, ring=(ring and c not in 'pgDm' and not chug), **kw2)

def drone(tb, bar, chord, off=0, length=80, vel=MED, shape=None, **kw):
    tb.put(at(bar, off), length, tb.shape(shape or lowpow(chord)), vel, ring=True, **kw)

# ---------------- drum helpers (units) ----------------
def dhit(bar_or_abs, off, drums, vel=MED, absolute=False):
    st = (bar_or_abs if absolute else bs(bar_or_abs)) + off
    notes = [(k + 1, gm, 'normal') for k, gm in enumerate(drums)]
    dr.put(st, 4, notes, vel, no_tie=True)

# ======================= RHYTHM GUITAR =======================
# THEME (2-bar phrase, G minor blues):
#   bar 1: G | G | Bb | G(blues lick C -> Db slide -> D)     beats on the 16th-quintuplet grid
#     beat cells: beat1 'X..x.' (3+2 shuffle), beat2 'X.x..' (2+3 shuffle), beat3 'X..x.', beat4 blue-note lick
#   bar 2: answer: G held | Eb | F slide -> | G, with quintuplet shuffle answers
# single-note blues lick positions (5th string F2 = 41): C3 = fret 7, Db3 = fret 8 (blue b5), D3 = fret 9

def s5(midi):
    return snote(5, midi)

def lick_blue(bar, off_units, ln_units, vel=MED, chord_shape=None):
    """single note C3 on the F string."""
    rg.put(at(bar, off_units), ln_units, [(5, s5(M('C', 3)), 'normal')], vel, ring=True, grid='quint')

# THEME rewritten after Mario's feedback on song 06 ("I thought this riff was really cool"): the bouncy rest-and-chug
# quintuplet cells, palm-muted 5th-string power chords with rests between the chugs, fuzzed and slower (80 BPM).
#   C23 = 'Xp.Xp'  attacks on slots 0,1,3,4 of the beat  (2+3 grouping)
#   C32 = 'Xpp.X'  attacks on slots 0,1,2,4 of the beat  (3+2 grouping)
C23 = 'Xp.Xp'
C32 = 'Xpp.X'

def theme_A(bar, var=0):
    """Theme bar 1 (call): rest-and-chug quintuplet cells 2+3 / 3+2 on G5, Bb5; beat 4 = blues lick C -> Db slide -> D."""
    qcell(rg, bar, 0, C23, 'G5', shape=lowpow('G5'), chug=True)
    qcell(rg, bar, 5, C32, 'G5', shape=lowpow('G5'), chug=True)
    qcell(rg, bar, 10, C23, 'Bb5', shape=lowpow('Bb5'), chug=True)
    # beat 4: blues lick C -> Db (blue b5, slides up) -> D, on quintuplet slots 0, 2, 3 of the beat
    b4 = 60
    rg.put(at(bar, b4 + 0), 8, [(5, s5(M('C', 3)), 'normal')], MED, ring=True, grid='quint')
    rg.put(at(bar, b4 + 8), 4, [(5, s5(M('C#', 3)), 'normal')], MED, ring=True, grid='quint', slide='shift', blue=True)
    rg.put(at(bar, b4 + 12), 8, [(5, s5(M('D', 3)), 'normal')], ACC, ring=True, grid='quint')

def theme_B(bar, var=0):
    """Theme bar 2 (answer): G5 chug cells, Eb5 cell, F5 cell."""
    qcell(rg, bar, 0, C32, 'G5', shape=lowpow('G5'), chug=True)
    qcell(rg, bar, 5, C23, 'G5', shape=lowpow('G5'), chug=True)
    qcell(rg, bar, 10, C32, 'Eb5', shape=lowpow('Eb5'), chug=True)
    qcell(rg, bar, 15, C23, 'F5', shape=lowpow('F5'), chug=True)

def theme_B2(bar):
    """Theme bar 2 variant at phrase ends: beat 4 F5 slides up into G5 (3+2 cell)."""
    qcell(rg, bar, 0, C32, 'G5', shape=lowpow('G5'), chug=True)
    qcell(rg, bar, 5, C23, 'G5', shape=lowpow('G5'), chug=True)
    qcell(rg, bar, 10, C32, 'Eb5', shape=lowpow('Eb5'), chug=True)
    rg.put(at(bar, 60), 4, rg.shape(lowpow('F5')), ACC, palm=True, grid='quint', slide='shift')
    rg.put(at(bar, 64), 4, rg.shape(lowpow('F5')), MED, palm=True, grid='quint')
    rg.put(at(bar, 68), 4, rg.shape(lowpow('F5')), MED, palm=True, grid='quint')
    rg.put(at(bar, 76), 4, rg.shape(lowpow('G5')), ACC, palm=True, grid='quint')

# ---- Intro 1-4: organ drone + lead motif; rhythm guitar swells in bar 3-4 with ringing G5 and a shuffle pickup
drone(rg, 3, 'G5', 0, 80, ACC)
# bar 4: the rhythm guitar previews the rest-and-chug quintuplet cells of the main riff (palm-muted low power chords)
qcell(rg, 4, 0, C23, 'G5', shape=lowpow('G5'), chug=True)
qcell(rg, 4, 5, C32, 'G5', shape=lowpow('G5'), chug=True)
qcell(rg, 4, 10, C23, 'G5', shape=lowpow('G5'), chug=True)
qcell(rg, 4, 15, C32, 'G5', shape=lowpow('G5'), chug=True)

# ---- Riff A 5-12
for i, b in enumerate(range(5, 13)):
    if i % 2 == 0:
        theme_A(b)
    else:
        (theme_B2 if b in (8, 12) else theme_B)(b)

# ---- Verse 1 13-20: thinner - one shuffle cell on beat 1, a ringing chord, space for the vocal
def verse_rg(b, c_late, ghost_pickup=False):
    qcell(rg, b, 0, SH32, 'G5')                      # beat 1: 3+2 shuffle on G
    rg.put(at(b, 20), 40, rg.shape(lowpow('G5')), MED, ring=True)   # beats 2-3: held ringing G5 (room for the voice)
    if ghost_pickup:
        qcell(rg, b, 15, '..g.X', c_late)
    else:
        qcell(rg, b, 15, 'X..x.', c_late)            # beat 4: shuffle into the next chord
for i, b in enumerate(range(13, 21)):
    verse_rg(b, 'G5' if i % 4 < 2 else ('Eb5' if i % 4 == 2 else 'F5'), ghost_pickup=(i % 4 == 3))

# ---- Chorus 1 21-28: rolling quarter-quintuplets (5:4 per bar, 16 units each = 5 hits per bar) that stretch across beats
#   Eb | F | G | G    accents alternate 3+2 ('X..X.') and 2+3 ('X.X..') inside each group of five
QB32 = 'XpxXp'      # accent on 1st and 4th of five (3+2)
QB23 = 'XxpXp'      # accent on 1st and 3rd of five (2+3)
CHOR = ['Eb5', 'F5', 'G5', 'G5']
def chorus_rg(b0, n=8, cross_last=False):
    for i in range(n):
        b = b0 + i
        c = CHOR[i % 4]
        pat = QB32 if i % 2 == 0 else QB23
        if i % 4 == 3 and cross_last:
            # 5-group of eighth-quintuplets (8 units) starting at unit 48 -> slots 48,56,64,72 | 80 = next downbeat
            rg.put(at(b, 0), 16, rg.shape(lowpow(c)), ACC, ring=True, grid='qbar')
            rg.put(at(b, 16), 16, rg.shape(lowpow(c)), MED, ring=True, grid='qbar')
            rg.put(at(b, 32), 16, rg.shape(lowpow(c)), MED, ring=True, grid='qbar')
            for k, chx in enumerate('XpX.X'):
                if chx == '.':
                    continue
                u = 48 + k * 8
                cc = c if u < 80 else H.get(b + 1, c)      # the 5th note lands on the next downbeat: use the next chord
                rg.put(at(b, u), 8, rg.shape(lowpow(cc)), VEL[chx], palm=(chx == 'p'), ring=(chx != 'p'),
                       cross_tail=(u >= 80))
            continue
        for k, chx in enumerate(pat):
            if chx == '.':
                continue
            rg.put(at(b, k * 16), 16, rg.shape(lowpow(c)), VEL[chx], palm=(chx == 'p'), ring=(chx != 'p'), grid='qbar')
chorus_rg(21, cross_last=True)

# ---- Verse 2 29-36: same skeleton as verse 1, octave shapes on the held chord, blue-note slide pickup on phrase ends
def verse2_rg(b, c_late, blue_pickup=False):
    qcell(rg, b, 0, SH32, 'G5')
    rg.put(at(b, 20), 40, rg.shape(lowoct('G5')), MED, ring=True)
    if blue_pickup:
        # beat 4: Db3 (blue) slides up into D3 on quintuplet slot 3 of the beat
        rg.put(at(b, 60), 12, [(5, s5(M('C#', 3)), 'normal')], MED, ring=True, grid='quint', slide='shift', blue=True)
        rg.put(at(b, 72), 8, [(5, s5(M('D', 3)), 'normal')], ACC, ring=True, grid='quint')
    else:
        qcell(rg, b, 15, 'X..x.', c_late)
for i, b in enumerate(range(29, 37)):
    verse2_rg(b, 'G5' if i % 4 < 2 else ('Eb5' if i % 4 == 2 else 'F5'), blue_pickup=(i % 4 == 3))

# ---- Desert jam 37-46: droning G riff under the wah lead: shuffle cells on beats 1 and 3, ringing G on 2, blue-note lick on 4
def jam_rg(b, i):
    qcell(rg, b, 0, SH32, 'G5')
    rg.put(at(b, 20), 20, rg.shape(lowpow('G5')), MED, ring=True)
    qcell(rg, b, 10, SH23, 'G5')
    if i % 2 == 1:
        # beat 4 blues lick: C -> Db slide -> D (same as the theme's beat-4 lick)
        rg.put(at(b, 60), 8, [(5, s5(M('C', 3)), 'normal')], MED, ring=True, grid='quint')
        rg.put(at(b, 68), 4, [(5, s5(M('C#', 3)), 'normal')], MED, ring=True, grid='quint', slide='shift', blue=True)
        rg.put(at(b, 72), 8, [(5, s5(M('D', 3)), 'normal')], ACC, ring=True, grid='quint')
    else:
        qcell(rg, b, 15, 'X..x.', 'G5')
for i, b in enumerate(range(37, 47)):
    jam_rg(b, i)

# ---- Doom 47-54: crushing slow half-time; quarter-quintuplets (5:4 per bar) on ringing power chords, long sustains
#   G G | Eb Eb | F F | G G ; accents on the 1st and 4th of five (3+2), with rests so the chords ring
DOOM_PAT = ['X...', 'X..X.', 'X..X.', 'X.X..', 'X..X.', 'X.X..', 'X..XX', 'X....']
for i, b in enumerate(range(47, 55)):
    c = H[b]
    pat = DOOM_PAT[i]
    idx = [k for k, chx in enumerate(pat) if chx != '.']
    for j, k in enumerate(idx):
        nxt = idx[j + 1] if j + 1 < len(idx) else 5
        rg.put(at(b, k * 16), (nxt - k) * 16, rg.shape(lowpow(c)), VEL[pat[k]], ring=True, grid='qbar')

# ---- Outro 55-60: final chorus (55-58) on the rolling quarter-quintuplet grid; 59-60 motif returns and let-ring G
chorus_rg(55, n=4, cross_last=False)
theme_A(59)
rg.put(at(60, 0), 80, rg.shape(lowpow('G5')), ACC, ring=True)

# Resolve duplicates on downbeats that are the resolving 5th note of a group crossing the barline from the previous bar
def drop_dup_downbeats(tb):
    starts = {}
    for e in tb.ev:
        starts.setdefault(e['start'], []).append(e)
    for st, lst in starts.items():
        if len(lst) > 1:
            cross = [e for e in lst if e.get('cross_tail')]
            keep = cross[0] if cross else lst[0]
            for e in lst:
                if e is not keep:
                    tb.ev.remove(e)
drop_dup_downbeats(rg)

# ======================= BASS (big fuzz bass doubling the rhythm guitar riff) =======================
# C standard bass: string 1 Eb2 (39), 2 Bb1 (34), 3 F1 (29), 4 C1 (24). Roots around C1-Bb1.
def bass_pos(midi):
    table = {24: (4, 0), 25: (4, 1), 26: (4, 2), 27: (4, 3), 29: (3, 0), 31: (3, 2), 34: (2, 0)}
    # C1 (24) Db1 (25) D1 (26) on low C string; Eb1 (27, fret 0? no) -> see below; Bb1 on the Bb string (open) so Bb -> C is a string change, not a 10-fret jump
    if midi in table:
        return table[midi]
    raise ValueError(midi)

def bass_root_midi(root_pc):
    """root in the C1..B1 octave (24..35)."""
    return 24 + ((root_pc - 0) % 12)

def bass_copy_guitar():
    for e in rg.ev:
        b = bisect.bisect_right([x['start'] * 5 for x in g6.BARS], e['start'])
        pcs = sorted({(GTR[n[0] - 1] + n[1]) % 12 for n in e['notes'] if n[2] != 'dead'})
        # root: the guitar's lowest note pitch class, unless it is a single blue-note / lick note -> use that note's pc
        low = min(((GTR[n[0] - 1] + n[1]), n) for n in e['notes'])
        root_pc = low[0] % 12
        dead = all(n[2] == 'dead' for n in e['notes'])
        m = bass_root_midi(root_pc)
        st, fr = bass_pos(m)
        kw = {k: e[k] for k in ('slide', 'grid', 'blue') if k in e}
        ba.put(e['start'], e['length'], [(st, fr, 'dead' if dead else 'normal')], e['vel'],
               palm=e.get('palm', False), ring=e.get('ring', False), **kw)
bass_copy_guitar()

# ======================= DRUMS =======================
def g_attacks(bar, tracks=(rg,)):
    b0 = bs(bar); out = set()
    for tb in tracks:
        for e in tb.ev:
            if b0 <= e['start'] < b0 + 80:
                out.add(e['start'] - b0)
    return sorted(out)

def hat_quarters(bar, vel=MED, drum=HHc, swing=False):
    """steady quarter pulse; swing=True: quintuplet shuffle on the hats (beat + slot 3 of 5), lazy long-short 3+2."""
    for b in range(4):
        dhit(bar, b * 20, [drum], vel)
        if swing:
            dhit(bar, b * 20 + 12, [drum], GHO + 16)

def snare_backbeat(bar, vel=ACC):
    dhit(bar, 20, [SN], vel); dhit(bar, 60, [SN], vel)

def snare_halftime(bar, vel=ACC):
    dhit(bar, 40, [SN], vel)

def drums_bar(bar, mode='groove', hat='q', crash=False, kick_from_guitar=True, extra_kicks=()):
    if hat == 'q': hat_quarters(bar)
    elif hat == 'ride': hat_quarters(bar, MED, RD)
    elif hat == 'swing': hat_quarters(bar)
    elif hat == 'ride_swing': hat_quarters(bar, MED, RD, swing=True)
    if crash:
        dhit(bar, 0, [CR], ACC)
    if mode == 'groove': snare_backbeat(bar)
    elif mode == 'half': snare_halftime(bar)
    if kick_from_guitar:
        for o in g_attacks(bar):
            dhit(bar, o, [K], ACC)
    for o in extra_kicks:
        dhit(bar, o, [K], ACC)

def tom_fill_quint(bar, drums_seq=(T1, T1, T2, T2, FT), start=60, step=4, vel=ACC):
    """five-note quintuplet tom fill (step 4 = 16th quintuplets, step 8 = 8th quintuplets)."""
    for i, d in enumerate(drums_seq):
        dhit(bar, start + i * step, [d], vel if i % 2 == 0 else MED)

# Intro 1-4: ride quarters; no snare 1-2; groove from 3
for b in (1, 2):
    drums_bar(b, mode='none', hat='ride', kick_from_guitar=False, extra_kicks=(0,))
for b in (3, 4):
    drums_bar(b, mode='groove', hat='ride', crash=(b == 3))
tom_fill_quint(4, start=64, step=4, drums_seq=(T1, T2, FT, SN))

# Riff A 5-12: kick locked, quintuplet-shuffle hats, heavy snare 2&4
for b in range(5, 13):
    drums_bar(b, 'groove', 'swing', crash=(b == 5))
tom_fill_quint(12)

# Verse 1 13-20: quarter hats (space)
for b in range(13, 21):
    drums_bar(b, 'groove', 'q')
tom_fill_quint(20, start=60, step=4, drums_seq=(T1, T2, FT, SN, K))

# Chorus 1 21-28: rolling; ride quarters, crash
for b in range(21, 29):
    drums_bar(b, 'groove', 'ride', crash=(b == 21))
tom_fill_quint(28, start=64, step=4, drums_seq=(T1, T2, FT, SN))

# Verse 2 29-36
for b in range(29, 37):
    drums_bar(b, 'groove', 'swing')
tom_fill_quint(36, start=60, step=4, drums_seq=(T1, T2, FT, SN, K))

# Desert jam 37-46: ride with quintuplet shuffle, backbeat
for b in range(37, 47):
    drums_bar(b, 'groove', 'ride', crash=(b == 37))
tom_fill_quint(46)

# Doom 47-54: half-time snare on 3, ride quarters, kick locked to the slow quarter-quintuplets
for b in range(47, 55):
    drums_bar(b, 'half', 'ride', crash=(b == 47))
tom_fill_quint(54, start=48, step=8, drums_seq=(T1, T2, FT, SN))   # slow eighth-quintuplet tom fill

# Outro 55-60
for b in range(55, 60):
    drums_bar(b, 'groove', 'ride', crash=(b == 55))
dhit(60, 0, [K, CR], ACC)

def merge_drums(tb):
    by = {}
    for e in tb.ev:
        by.setdefault(e['start'], []).append(e)
    out = []
    for st in sorted(by):
        lst = by[st]
        notes = []; seen = set(); v = 0
        for e in lst:
            for n in e['notes']:
                if n[1] in seen: continue
                seen.add(n[1]); notes.append(n)
            v = max(v, e['vel'])
        notes = [(k + 1, n[1], n[2]) for k, n in enumerate(notes)]
        assert len(notes) <= 6
        out.append(dict(start=st, length=4, vel=v, notes=notes, no_tie=True))
    tb.ev = out
merge_drums(dr)

# ======================= ORGAN PAD + MOTIF =======================
# MOTIF: five notes in eighth-quintuplets (8 units each; five = 40 units = two beats, so the phrase rolls across the beats)
#   G4  Bb4  C5 | Db5 -> D5      grouped 3+2, the 4th note is the blues b5 (Db) sliding up into D
MOTIF = [(0, M('G', 4)), (1, M('Bb', 4)), (2, M('C', 5)), (3, M('C#', 5)), (4, M('D', 5))]

def org(bar, off, midi, ln, vel=MED, **kw):
    st, fr = og.pitch(midi, 0, 20)
    og.put(at(bar, off), ln, [(st, fr, 'normal')], vel, ring=True, **kw)

def organ_motif(bar, off=0, vel=MED):
    for k, m in MOTIF:
        kw = dict(grid='qbar')
        if k == 3:
            kw.update(slide='shift', blue=True)
        org(bar, off + k * 8, m, 8, vel, **kw)

def organ_drone(bar, midis, off=0, ln=80, vel=GHO + 16):
    notes = []; used = set()
    for m in midis:
        cands = sorted(((m - t, i + 1) for i, t in enumerate(GTR) if 0 <= m - t <= 20 and (i + 1) not in used),
                       key=lambda c: -c[1])          # prefer lower strings (higher string numbers)
        if not cands:
            raise ValueError(f'organ: cannot place {m}')
        f, st = cands[0]; used.add(st)
        notes.append((st, f, 'normal'))
    og.put(at(bar, off), ln, notes, vel, ring=True)

# Intro 1-4: organ states the motif over a low G drone
# (no separate drone in the intro: one voice per track, the motif carries the intro)
for b in (1, 3):
    organ_motif(b, 0, MED)
for b in (2, 4):
    organ_motif(b, 40, MED)       # answer: motif starts on beat 3 (late entry, RRG L19)

# Desert jam 37-46: organ holds a G drone (root + 5th) under the wah lead
for b in range(37, 47):
    organ_drone(b, [M('G', 3), M('Bb', 3)], vel=GHO + 16)   # G minor drone (root + b3): avoids D4, which rubs a half step with the lead's blue Db

# Doom 47-54: organ thickens the doom chords (root + 5th), held
for b in range(47, 55):
    r = CH[H[b]][0]
    root = 48 + ((r - 0) % 12)      # around C3
    organ_drone(b, [root, root + 7], vel=MED)

# Outro 59-60: motif returns on the organ, final G drone
organ_motif(59, 0, ACC)
organ_drone(60, [M('G', 2), M('D', 3), M('G', 3)], vel=MED)

# ======================= LEAD GUITAR (wah-ish desert solo) =======================
# G minor pentatonic box around frets 5-10 on C standard (strings: 4=Bb2 3=Eb3 2=G3 1=C4)
LEAD = {
    M('G', 3): (4, 9), M('Bb', 3): (3, 7), M('C', 4): (3, 9), M('C#', 4): (3, 10), M('D', 4): (3, 11),
    M('F', 4): (2, 10), M('G', 4): (2, 12), M('Bb', 4): (1, 10), M('C', 5): (1, 12), M('C#', 5): (1, 13), M('D', 5): (1, 14),
}
def lead(bar, off, midi, ln, vel=MED, **kw):
    st, fr = LEAD[midi]
    kw.setdefault('grid', 'quint' if (off % 4 == 0 and ln % 4 == 0) else 'auto')
    lg.put(at(bar, off), ln, [(st, fr, 'normal')], vel, **kw)

# Intro 1-4: lead plays the motif in eighth-quintuplets (bars 2 and 4), an octave below the organ? same register, doubled softly
for b in (2, 4):
    for k, m in MOTIF:
        kw = dict(grid='qbar')
        if k == 3:
            kw.update(slide='shift', blue=True)
        lead(b, k * 8, m, 8, MED if k else ACC, **kw)

# Desert jam 37-46: wah-ish lead, slow wide bends and slides, lazy quintuplet phrasing (laid-back: phrases start on slot 3 of a beat)
Q5 = 4
# 37: held half-step bend D4 -> Eb4 (both in G minor), with vibrato; laid-back entry
lead(37, 12, M('D', 4), 28, ACC, bend=1, vibrato=True)          # laid-back entry on slot 3 of beat 1
lead(37, 40, M('C', 4), 20, MED)
lead(37, 60, M('Bb', 3), 8, MED)
lead(37, 68, M('C#', 5), 4, MED, blue=True)      # blue b5 (octave up), resolves down to D4
lead(37, 72, M('D', 4), 8, ACC)
# 38: answer - descending pentatonic in quintuplet shuffle
for k, m in enumerate([M('G', 4), M('F', 4), M('D', 4), M('C', 4), M('Bb', 3)]):
    lead(38, k * 8, m, 8, ACC if k in (0, 3) else MED, grid='qbar')
lead(38, 40, M('G', 3), 40, ACC, vibrato=True)
# 39-40: call and response, quintuplet 3+2 phrases on 16th-quintuplet grid
for k, m in enumerate([M('Bb', 3), M('C', 4), M('D', 4)]):
    lead(39, k * 4, m, 4, ACC if k == 0 else MED)
lead(39, 12, M('F', 4), 8, ACC)
lead(39, 20, M('G', 4), 20, ACC, vibrato=True)
lead(39, 52, M('F', 4), 8, MED)              # late entry (slot 3 of beat 3)
lead(39, 60, M('D', 4), 8, MED)
lead(39, 68, M('C#', 5), 4, MED, blue=True)
lead(39, 72, M('D', 4), 8, ACC)
for k, m in enumerate([M('D', 4), M('C', 4), M('Bb', 3), M('C', 4), M('G', 3)]):
    lead(40, k * 8, m, 8, ACC if k in (0, 3) else MED, grid='qbar')
lead(40, 40, M('Bb', 3), 40, MED, vibrato=True)
# 41-42: climbing quintuplet run (five notes per beat) with bends at the top
for beat, seq in enumerate([[M('G', 3), M('Bb', 3), M('C', 4), M('D', 4), M('F', 4)],
                            [M('Bb', 3), M('C', 4), M('D', 4), M('F', 4), M('G', 4)]]):
    for k, m in enumerate(seq):
        lead(41, beat * 20 + k * 4, m, 4, ACC if k in (0, 3) else MED)
lead(41, 40, M('Bb', 4), 40, ACC, bend=2, vibrato=True)        # whole-step bend Bb4 -> C5 (in key), held, wah howl
lead(42, 12, M('G', 4), 8, ACC)               # laid-back entry
lead(42, 20, M('F', 4), 8, MED)
lead(42, 28, M('D', 4), 12, MED)
lead(42, 40, M('C', 4), 8, MED)
lead(42, 48, M('C#', 5), 4, MED, blue=True)
lead(42, 52, M('D', 4), 8, ACC)
lead(42, 60, M('Bb', 3), 20, MED, vibrato=True)
# 43-44: motif returns in the lead, then a long bent note
for k, m in MOTIF:
    kw = dict(grid='qbar')
    if k == 3:
        kw.update(slide='shift', blue=True)
    lead(43, k * 8, m, 8, ACC if k in (0, 3) else MED, **kw)
lead(43, 40, M('D', 5), 40, ACC, vibrato=True)
lead(44, 0, M('C', 5), 16, MED, grid='qbar')
lead(44, 16, M('Bb', 4), 16, MED, grid='qbar')
lead(44, 32, M('G', 4), 16, ACC, grid='qbar')   # quarter-quintuplets descending, rolling across beats
lead(44, 48, M('F', 4), 16, MED, grid='qbar')
lead(44, 64, M('D', 4), 16, ACC, grid='qbar')
# 45-46: climax - quintuplet phrases, big bend, resolve to G on the doom downbeat (47)
for beat in range(2):
    for k, m in enumerate([M('D', 5), M('C', 5), M('Bb', 4), M('G', 4), M('F', 4)]):
        lead(45, beat * 20 + k * 4, m, 4, ACC if k in (0, 2) else MED)
lead(45, 40, M('G', 4), 40, ACC, vibrato=True)
for k, m in enumerate([M('Bb', 4), M('C', 5), M('C#', 5), M('D', 5)]):
    kw = {}
    if k == 2:
        kw.update(slide='shift', blue=True)
    lead(46, k * 8, m, 8, ACC if k in (0, 3) else MED, grid='qbar', **kw)
lead(46, 32, M('G', 4), 48, ACC, vibrato=True)

# Doom 47-54: lead adds slow high wails on chord tones (G, Bb, D), long sustains with vibrato
lead(48, 32, M('D', 5), 48, MED, vibrato=True)
lead(50, 48, M('Bb', 4), 32, MED, vibrato=True)
lead(52, 32, M('C', 5), 48, MED, vibrato=True)
lead(54, 0, M('D', 5), 32, ACC, vibrato=True, grid='qbar')
lead(54, 32, M('Bb', 4), 16, MED, grid='qbar')
lead(54, 48, M('G', 4), 32, ACC, vibrato=True, grid='qbar')

# ======================= VOCAL MELODY + LYRICS =======================
ly = LyricPlacer(vo)
def V(bar, notes, text, vel=ACC):
    """notes: list of (midi, len_units, offset_units_in_bar)."""
    ly.sing(bs(bar), [(m, ln, off) for (m, ln, off) in notes], text, vel=vel)

Q = 4    # 16th quintuplet
E5 = 8   # 8th quintuplet
Q5 = 16  # quarter quintuplet (5:4 per bar)

# ---- Verse 1 (13-20): laid-back, phrases start late (slot 3 of beat 1) where marked
V(13, [(M('G', 3), 8, 12), (M('Bb', 3), 12, 20), (M('C', 4), 8, 32), (M('Bb', 3), 20, 40), (M('G', 3), 20, 60)],
  'Dust on the wind-shield')
V(14, [(M('Bb', 3), 10, 0), (M('Bb', 3), 10, 10), (M('C', 4), 20, 20), (M('D', 4), 40, 40)], 'ra-di-o low')
V(15, [(M('G', 3), 8, 12), (M('Bb', 3), 12, 20), (M('C', 4), 8, 32), (M('Bb', 3), 20, 40), (M('G', 3), 20, 60)],
  'Head-lights cut the haze')
V(16, [(M('F', 3), 20, 0), (M('G', 3), 20, 20), (M('Bb', 3), 40, 40)], 'the road glows')
# quintuplet sung rhythm: five syllables on five 16th-quintuplets (the motif)
V(17, [(M('G', 3), Q, 0), (M('Bb', 3), Q, 4), (M('C', 4), Q, 8), (M('C', 4), Q, 12), (M('D', 4), Q, 16),
       (M('C', 4), 20, 40), (M('D', 4), 20, 60)], 'Five suns burn-ing o-ver-head')
V(18, [(M('C', 4), 20, 0), (M('Bb', 3), 20, 20), (M('G', 3), 40, 40)], 'smoke hangs low')
V(19, [(M('G', 3), E5, 0), (M('Bb', 3), E5, 8), (M('C', 4), E5, 16), (M('D', 4), E5, 24), (M('F', 4), E5, 32),
       (M('D', 4), 40, 40)], 'Roll west through the des-ert')
V(20, [(M('C', 4), 20, 0), (M('Bb', 3), 60, 20)], 'a-gain')

# ---- Chorus: hook "Five suns west" ; rolling with the quarter-quintuplet grid
def chorus_voc(b0):
    V(b0 + 0, [(M('Bb', 3), Q5, 0), (M('D', 4), Q5, 16), (M('Eb', 4), Q5, 48)], 'Five suns west')
    V(b0 + 1, [(M('C', 4), Q5, 0), (M('D', 4), Q5, 32), (M('F', 4), Q5, 48)], 'five suns west')
    V(b0 + 2, [(M('G', 4), 20, 0), (M('F', 4), 10, 20), (M('D', 4), 10, 30), (M('C', 4), 20, 40), (M('Bb', 3), 20, 60)],
      'The smoke rolls out slow')
    V(b0 + 3, [(M('G', 3), 40, 0), (M('Bb', 3), Q, 40), (M('C', 4), Q, 44), (M('C', 4), Q, 48), (M('D', 4), Q, 52)],
      'slow down, five suns west')
    V(b0 + 4, [(M('Bb', 3), Q5, 0), (M('D', 4), Q5, 16), (M('Eb', 4), Q5, 48)], 'Five suns west')
    V(b0 + 5, [(M('C', 4), Q5, 0), (M('F', 4), Q5, 32), (M('Eb', 4), Q5, 48)], 'stars a mess')
    V(b0 + 6, [(M('D', 4), 20, 0), (M('C', 4), 20, 20), (M('Bb', 3), 20, 40), (M('C', 4), 20, 60)], 'en-gine hum-ming')
    V(b0 + 7, [(M('D', 4), 40, 0), (M('C', 4), Q, 40), (M('Bb', 3), Q, 44), (M('C', 4), Q, 48), (M('G', 3), Q, 52)],
      'so low, five suns west')
chorus_voc(21)

# ---- Verse 2 (29-36)
V(29, [(M('G', 3), 8, 12), (M('Bb', 3), 12, 20), (M('C', 4), 8, 32), (M('Bb', 3), 20, 40), (M('G', 3), 20, 60)],
  'Mo-tel sign flick-ers')
V(30, [(M('Bb', 3), 20, 0), (M('C', 4), 20, 20), (M('D', 4), 40, 40)], 'in the sand')
V(31, [(M('G', 3), 8, 12), (M('Bb', 3), 12, 20), (M('C', 4), 8, 32), (M('Bb', 3), 20, 40), (M('G', 3), 20, 60)],
  'Cas-sette tape hiss-es')
V(32, [(M('F', 3), 20, 0), (M('G', 3), 20, 20), (M('Bb', 3), 40, 40)], 'songs we planned')
V(33, [(M('G', 3), Q, 0), (M('Bb', 3), Q, 4), (M('C', 4), Q, 8), (M('C', 4), Q, 12), (M('D', 4), Q, 16),
       (M('D', 4), 40, 40)], 'Five suns melt in-to one')
V(34, [(M('C', 4), 20, 0), (M('Bb', 3), 20, 20), (M('G', 3), 40, 40)], 'let it go')
V(35, [(M('G', 3), E5, 0), (M('Bb', 3), E5, 8), (M('C', 4), E5, 16), (M('D', 4), E5, 24), (M('F', 4), E5, 32),
       (M('D', 4), 40, 40)], 'We chase light past can-yons')
V(36, [(M('C', 4), 20, 0), (M('Bb', 3), 60, 20)], 'be-low')

# ---- Doom 47-54: slow chant on the quarter-quintuplet grid
for b in (47, 48):
    V(b, [(M('G', 3), Q5, 0), (M('G', 3), Q5, 48)], 'Five suns')
V(49, [(M('Bb', 3), Q5, 0), (M('Bb', 3), Q5, 48)], 'sink-ing')
V(50, [(M('Bb', 3), Q5, 0), (M('G', 3), Q5, 32)], 'down low')
V(51, [(M('C', 4), Q5, 0), (M('C', 4), Q5, 48)], 'Five suns')
V(52, [(M('C', 4), Q5, 0), (M('Bb', 3), Q5, 32)], 'burn slow')
V(53, [(M('D', 4), Q5, 0), (M('C', 4), Q5, 16), (M('Bb', 3), Q5, 32), (M('G', 3), Q5, 48)], 'Take me west now')
V(54, [(M('G', 3), 80, 0)], 'home')


def outro_voc(b0):
    V(b0 + 0, [(M('Bb', 3), Q5, 0), (M('D', 4), Q5, 16), (M('Eb', 4), Q5, 48)], 'Five suns west')
    V(b0 + 1, [(M('C', 4), Q5, 0), (M('D', 4), Q5, 32), (M('F', 4), Q5, 48)], 'five suns west')
    V(b0 + 2, [(M('G', 4), 20, 0), (M('F', 4), 10, 20), (M('D', 4), 10, 30), (M('C', 4), 20, 40), (M('Bb', 3), 20, 60)],
      'The smoke rolls out slow')
    V(b0 + 3, [(M('G', 3), 40, 0), (M('Bb', 3), Q, 40), (M('C', 4), Q, 44), (M('C', 4), Q, 48), (M('D', 4), Q, 52)],
      'slow down, five suns west')

# ---- Outro 55-60: final chorus (55-58), motif sung in 59, final "west"
outro_voc(55)
V(59, [(M('G', 3), E5, 0), (M('Bb', 3), E5, 8), (M('C', 4), E5, 16), (M('C', 4), E5, 24), (M('D', 4), E5, 32)],
  'Five suns burn-ing west')

# ======================= assemble =======================
OUT = '/workspace/songs/2026-12-04/07_Five_Suns_West_stoner-metal_G-minor.gp5'
song = new_song('Five Suns West', TEMPO, artist='Music Producer (daily songs)')
for nm, tb, tun, ins, ch in [('Rhythm Guitar', rg, GTR, 30, 0), ('Lead Guitar (wah)', lg, GTR, 29, 1), ('Bass', ba, BASS, 34, 2),
                            ('Drums', dr, [0] * 6, 0, 9), ('Vocal Melody', vo, GTR, 53, 4), ('Organ (pad)', og, GTR, 18, 5)]:
    t = add_track(nm, tun, ins, ch, percussion=(nm == 'Drums'))
    qrender(t, tb.ev)
attach_lyrics(5, ly.lyrics_string())
gp.write(song, OUT)
print('bars', NBARS, 'duration', round(NBARS * 4 * 60 / TEMPO, 1), 's')
print('wrote', OUT)
