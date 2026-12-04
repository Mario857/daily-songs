"""Song 06 (2026-12-04): 'Five Bells Below' - mid-tempo groove metal built on 5:4 quintuplets.
D natural minor, B standard tuning, 112 BPM, 4/4 throughout.
Grid unit = 48 ticks: 16th quintuplet = 4 units, straight 16th = 5, quarter = 20, bar = 80, quarter-quintuplet (5:4 per bar) = 16."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore_s06 as g6
from gpcore_s06 import *
from gpcore_quint_s06 import qrender, U, BEAT, BAR
from guitarpro import TupletBracket

TEMPO = 112
# D natural minor: D E F G A Bb C
SCALE = [2, 4, 5, 7, 9, 10, 0]
NN = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']
def M(n, o): return NN.index(n) + 12 * (o + 1)

GTR = [59, 54, 50, 45, 40, 35]          # B standard, high -> low: B3 F#3 D3 A2 E2 B1
BASS = [38, 33, 28, 23]                 # B standard bass: D2 A1 E1 B0

reset()
SEC = {}
ORDER = []
def sec(name, n):
    SEC[name] = section(name, n, '4/4') + 1
    ORDER.append((name, SEC[name], n))
sec('Intro (bell motif, five bells)', 4)
sec('Riff A (theme: 2+3 / 3+2 quintuplets)', 8)
sec('Verse 1', 8)
sec('Chorus 1', 8)
sec('Riff A (quintuplets cross the barline)', 4)
sec('Verse 2', 8)
sec('Chorus 2', 8)
sec('Breakdown (half-time, quarter-quintuplets)', 8)
sec('Solo (quintuplet lead over the theme groove)', 12)
sec('Chorus 3 (final)', 8)
sec('Outro (motif on the bell, quintuplet chain over the barline)', 6)
sec('Outro (final hit)', 2)
def bs(bar): return g6.BARS[bar - 1]['start'] * 5      # units at bar start
NBARS = len(g6.BARS)
print('bars', NBARS, 'duration', round(NBARS * 4 * 60 / TEMPO, 1), 's')

# ---------------- harmony per bar ----------------
# chords as power chords / triads; root+fifth pitch classes for bass checks
def pc(n): return NN.index(n)
CH = {
    'D5':  (pc('D'), pc('A'), [pc('D'), pc('A')]),
    'F5':  (pc('F'), pc('C'), [pc('F'), pc('C')]),
    'G5':  (pc('G'), pc('D'), [pc('G'), pc('D')]),
    'A5':  (pc('A'), pc('E'), [pc('A'), pc('E')]),
    'Bb5': (pc('Bb'), pc('F'), [pc('Bb'), pc('F')]),
    'C5':  (pc('C'), pc('G'), [pc('C'), pc('G')]),
    'Gm':  (pc('G'), pc('D'), [pc('G'), pc('Bb'), pc('D')]),
    'Dm':  (pc('D'), pc('A'), [pc('D'), pc('F'), pc('A')]),
    'Bb':  (pc('Bb'), pc('F'), [pc('Bb'), pc('D'), pc('F')]),
    'C':   (pc('C'), pc('G'), [pc('C'), pc('E'), pc('G')]),
}
H = {}
def setH(b0, lst):
    for i, c in enumerate(lst):
        H[b0 + i] = c
# section starts: Intro 1, RiffA 5, V1 13, Ch1 21, RiffA2 29, V2 33, Ch2 41, BD 49, Solo 57, Ch3 69, Outro 77, Final 83
setH(1,  ['D5'] * 4)
setH(5,  ['D5', 'D5', 'Bb5', 'D5'] * 2)
setH(13, ['D5', 'D5', 'Bb5', 'C5'] * 2)
setH(21, ['Bb5', 'C5', 'D5', 'D5', 'Bb5', 'C5', 'D5', 'D5'])
setH(29, ['D5', 'D5', 'Bb5', 'D5'])
setH(33, ['D5', 'D5', 'Bb5', 'C5'] * 2)
setH(41, ['Bb5', 'C5', 'D5', 'D5', 'Bb5', 'C5', 'D5', 'D5'])
setH(49, ['D5', 'D5', 'Gm', 'Gm', 'Bb', 'C', 'D5', 'D5'])
setH(57, ['D5', 'D5', 'Bb5', 'C5'] * 3)
setH(69, ['Bb5', 'C5', 'D5', 'D5'] * 2)
setH(77, ['D5', 'D5', 'Bb5', 'D5', 'D5', 'D5'])
setH(83, ['D5', 'D5'])
assert len(H) == NBARS, (len(H), NBARS)

# guitar fret shapes (high -> low), B standard
def lowpow(ch):
    """root on low B string, 5th on E string (power chord)."""
    r = (CH[ch][0] - pc('B')) % 12
    return ['x', 'x', 'x', 'x', r + 2, r]
def lowoct(ch):
    """octave shape: root low, octave on D string."""
    r = (CH[ch][0] - pc('B')) % 12
    o = (CH[ch][0] - pc('A')) % 12
    return ['x', 'x', 'x', o, 'x', r]
def s5pow(ch):
    """power chord rooted on the E string (5th string)."""
    r = (CH[ch][0] - pc('E')) % 12
    return ['x', 'x', 'x', r + 2, r, 'x']
def triad(ch):
    """triad on strings 4-3-2 (A2 D3 F#3): for Gm = G Bb D, Bb = Bb D F, C = C E G."""
    if ch == 'Gm': return ['x', 8, 8, 10, 'x', 'x']
    if ch == 'Bb': return ['x', 13, 12, 13, 'x', 'x']
    if ch == 'C':  return ['x', 13, 14, 15, 'x', 'x']
    if ch == 'Dm': return ['x', 3, 3, 5, 'x', 'x']
    raise ValueError(ch)

# ======================= tracks =======================
rg = TrackBuilder(GTR, 'Rhythm Guitar')
lg = TrackBuilder(GTR, 'Lead Guitar')
ba = TrackBuilder(BASS, 'Bass')
dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(GTR, 'Vocal Melody')
bl = TrackBuilder(GTR, 'Bell (synth)')
K, SN, HHc, HHo, CR, RD, T1, T2, FT = 36, 38, 42, 46, 49, 51, 48, 45, 41

def put(tb, start, length, notes, vel=MED, **kw):
    return tb.put(start, length, notes, vel, **kw)

def at(bar, off=0):
    return bs(bar) + off

# ---------------- rhythm guitar quintuplet cell notation ----------------
# a cell is a 5-char string, one char per 16th-quintuplet (4 units):
#   X accented power chord (open, loud)   x medium   p palm-muted chug   g ghost palm-muted
#   D dead-note accent                   m dead ghost                    . rest
#   o octave shape (accent)              t triad (accent)
VEL = {'X': ACC, 'x': MED, 'p': MED, 'g': GHO, 'D': ACC, 'm': GHO, 'o': ACC, 't': MED}

def cell(tb, bar, q, s, chord, ln=4, shape=None, last_len=None, **kw):
    """Place a 5-slot quintuplet cell starting at quintuplet slot q (counted from bar start, may exceed 19 and
    cross the barline). s: 5 chars. ln: units per quintuplet slot (4)."""
    base = bs(bar)
    for i, ch in enumerate(s):
        if ch == '.':
            continue
        c = chord
        if shape is not None:
            frets = shape
        elif ch == 'o':
            frets = lowoct(c)
        elif ch == 't':
            frets = triad(c)
        else:
            frets = lowpow(c)
        notes = tb.shape(frets, 'dead' if ch in 'Dm' else 'normal')
        L = ln if last_len is None or i < 4 else last_len
        kw2 = dict(kw)
        kw2['grid'] = kw2.get('grid', 'quint' if ln == 4 else 'qbar')
        tb.put(base + (q + i) * ln, L, notes, VEL[ch], palm=(ch in 'pg'), **kw2)

def cells_bar(tb, bar, spec, chord_by_cell=None, default=None):
    """spec: list of 4 cell strings (beats 1-4) or fewer; each cell = 5 quintuplets of one beat."""
    for ci, s in enumerate(spec):
        ch = default if chord_by_cell is None else chord_by_cell[ci]
        cell(tb, bar, ci * 5, s, ch)

# ---------------- drum helpers (units) ----------------
def dhit(bar_or_abs, off, drums, vel=MED, absolute=False):
    st = (bar_or_abs if absolute else bs(bar_or_abs)) + off
    notes = [(k + 1, gm, 'normal') for k, gm in enumerate(drums)]
    dr.put(st, 4, notes, vel, no_tie=True)

def hat_quarters(bar, vel=MED, drum=HHc):
    for b in range(4):
        dhit(bar, b * 20, [drum], vel)

def hat_eighths(bar, vel=MED, drum=HHc):
    for b in range(8):
        dhit(bar, b * 10, [drum], vel if b % 2 == 0 else GHO + 16)

def snare_backbeat(bar, vel=ACC):
    dhit(bar, 20, [SN], vel); dhit(bar, 60, [SN], vel)

def snare_halftime(bar, vel=ACC):
    dhit(bar, 40, [SN], vel)

def kick_lock(bar, offs, vel=ACC):
    for o in offs:
        dhit(bar, o, [K], vel)

# ======================= RHYTHM GUITAR =======================
# THEME (quintuplet cells inside 4/4):
#   A = 'Xp.Xp'  -> attacks on quintuplet slots 0,1,3,4 : accent on slot 0, answer on slot 3  (2+3 grouping)
#   B = 'Xpp.X'  -> attacks on slots 0,1,2,4          : accent on slot 0, answer on slot 4  (3+2 grouping)
A23 = 'Xp.Xp'
B32 = 'Xpp.X'

def theme_bar(bar, second, kind='riff'):
    """kind 'riff': D D Bb D over beats; second = next bar's first chord (used for the barline-crossing bars)."""
    c1, c2 = 'D5', ('Bb5' if kind == 'riff' else 'Bb5')
    # beats: 1 D, 2 D, 3 second-chord, 4 D
    cells_bar(rg, bar, [A23, B32, A23, B32], [c1, c1, c2, c1])

def plain_chug_bar(bar, chord, pat=('p', 'p', 'p', 'p')):
    """straight eighth-note palm-muted chugs (for contrast)."""
    for i in range(8):
        rg.put(at(bar, i * 10), 10, rg.shape(lowpow(chord)), MED if i % 2 else ACC, palm=True, grid='straight')

# ---- Intro 1-4: bell motif stated by the lead/bell; rhythm guitar enters bar 3 with the theme cells softly
for b in (3, 4):
    cells_bar(rg, b, ['p.p.p', 'p.p.p', 'p.p.p', 'p.p.p'], ['D5'] * 4)

# ---- Riff A 5-12: theme, guitar + kick locked
for b in range(5, 13):
    theme_bar(b, None, 'riff')

# ---- Verse 1 13-20: thinner - one quintuplet cell per half bar, gaps for the vocal
def verse_rg(b, pair):
    c = pair
    # beat 1: quintuplet cell A23 ; beat 2: held power chord ; beat 3: cell B32 ; beat 4: rest then pushed accent
    cell(rg, b, 0, A23, 'D5')
    rg.put(at(b, 20), 20, rg.shape(lowpow('D5')), MED)
    cell(rg, b, 10, B32, c)
    # beat 4: quintuplet pickup 'g.X' -> ghost on slot 2, accent on slot 4 of the beat
    cell(rg, b, 15, '..g.X', c)
for i, b in enumerate(range(13, 21)):
    verse_rg(b, 'D5' if i % 4 < 2 else ('Bb5' if i % 4 == 2 else 'C5'))

# ---- Chorus 21-28: open ringing power chords on the beat, with quintuplet bursts at phrase ends
CHOR = ['Bb5', 'C5', 'D5', 'D5']
for i, b in enumerate(range(21, 29)):
    c = CHOR[i % 4]
    if i % 4 != 3:
        for beat in range(4):
            rg.put(at(b, beat * 20), 20, rg.shape(lowpow(c)), ACC if beat == 0 else MED, ring=True)
    else:
        for beat in range(2):
            rg.put(at(b, beat * 20), 20, rg.shape(lowpow(c)), ACC if beat == 0 else MED, ring=True)
        cell(rg, b, 10, A23, c)
        cell(rg, b, 15, B32, c)

# ---- Riff A return 29-32: theme, but beats 3-4 of each second bar become a 5-group that CROSSES the barline
def xgroup(bar, k0, step, pat, chord_this, chord_next, tb=None):
    """Place a 5-slot quintuplet group starting at unit k0 (from bar start), slot spacing `step` units.
    pat: 5 chars (X x p g D m o t .). After the barline (80) the next bar's chord is used.
    Returns list of (abs_unit, char)."""
    tb = tb or rg
    base = bs(bar)
    out = []
    for i, ch in enumerate(pat):
        if ch == '.':
            continue
        u = k0 + i * step
        c = chord_this if u < 80 else chord_next
        frets = lowoct(c) if ch == 'o' else (triad(c) if ch == 't' else lowpow(c))
        notes = tb.shape(frets, 'dead' if ch in 'Dm' else 'normal')
        tb.put(base + u, step, notes, VEL[ch], palm=(ch in 'pg'), grid='qbar' if step == 8 else 'quint',
               cross_tail=(u >= 80))
        out.append((base + u, ch))
    return out

# ---- Riff A return 29-32: theme; in bars 30 and 32 beats 3-4 become a 5-group of eighth-quintuplets (8 units)
# starting at unit 48 and ending on the next downbeat (48,56,64,72 | 80) -> resolves on the one.
for b in range(29, 33):
    if b in (30, 32):
        cell(rg, b, 0, A23, 'D5')
        cell(rg, b, 5, B32, 'D5')
        xgroup(b, 64, 4, 'Xp.XX', H[b], H[b])
    else:
        if b in (31,):
            # beat 1 downbeat = the resolution of the crossing group from bar 30 (accent), then the theme continues
            cell(rg, b, 0, 'Xp.Xp', H[b])
            cell(rg, b, 5, B32, H[b])
            cell(rg, b, 10, A23, 'Bb5')
            cell(rg, b, 15, B32, 'D5')
        else:
            theme_bar(b, None, 'riff')

# ---- Verse 2 33-40: same skeleton as verse 1 but the held beat becomes octave shapes, and beat 4 gets a ghost quintuplet pickup
def verse2_rg(b, c):
    cell(rg, b, 0, A23, 'D5')
    rg.put(at(b, 20), 20, rg.shape(lowoct('D5')), MED)
    cell(rg, b, 10, B32, c)
    cell(rg, b, 15, '..g.X', c)
for i, b in enumerate(range(33, 41)):
    verse2_rg(b, 'D5' if i % 4 < 2 else ('Bb5' if i % 4 == 2 else 'C5'))
# bar 33 downbeat is the 5th note of the crossing group from bar 32 -> drop the duplicate attack at the start of bar 33
# (applied at the end of this file, after the outro is written)

# ---- Chorus 2 41-48: like chorus 1, but all phrase-end bars (44, 48) get the quintuplet bursts, and 48 crosses the barline
for i, b in enumerate(range(41, 49)):
    c = CHOR[i % 4]
    if i % 4 != 3:
        for beat in range(4):
            rg.put(at(b, beat * 20), 20, rg.shape(lowpow(c)), ACC if beat == 0 else MED, ring=True)
    elif b == 44:
        for beat in range(2):
            rg.put(at(b, beat * 20), 20, rg.shape(lowpow(c)), ACC if beat == 0 else MED, ring=True)
        cell(rg, b, 10, A23, c)
        cell(rg, b, 15, B32, c)
    else:
        for beat in range(2):
            rg.put(at(b, beat * 20), 20, rg.shape(lowpow(c)), ACC if beat == 0 else MED, ring=True)
        xgroup(b, 64, 4, 'XpX.X', c, c)

# ---- Breakdown 49-56 (half-time): quarter-quintuplets (5:4 per bar, 16 units each): five heavy hits per bar
# grouping inside the five: 2+3 -> accents on hits 1 and 3 ; 3+2 -> accents on hits 1 and 4
QB23 = 'X.X..'      # accents on 1st and 3rd of five
QB32 = 'X..X.'      # accents on 1st and 4th of five
for i, b in enumerate(range(49, 57)):
    c = H[b]
    pat = QB23 if i % 2 == 0 else QB32
    if b in (55, 56):
        pat = 'X.XX.' if b == 55 else 'Xpp.X'
    for k, ch in enumerate(pat):
        if ch == '.':
            continue
        frets = triad(c) if c in ('Gm', 'Bb', 'C') and k == 0 else lowpow(c)
        rg.put(at(b, k * 16), 16, rg.shape(frets), VEL[ch], palm=(ch == 'p'), grid='qbar', ring=(ch == 'X'))

# ---- Solo 57-68: rhythm guitar = theme groove under the lead, lighter in 57-60, full in 61-68
for b in range(57, 69):
    c = H[b]
    if b < 61:
        cell(rg, b, 0, 'Xp.X.', 'D5')
        cell(rg, b, 5, 'Xpp..', 'D5')
        cell(rg, b, 10, 'Xp.X.', c)
        cell(rg, b, 15, 'Xpp..', c)
    else:
        cells_bar(rg, b, [A23, B32, A23, B32], ['D5', 'D5', c, c])

# ---- Chorus 3 (final) 69-76: full chorus with quintuplet bursts and a barline-crossing group in 76
for i, b in enumerate(range(69, 77)):
    c = CHOR[i % 4]
    if i % 4 != 3:
        for beat in range(4):
            rg.put(at(b, beat * 20), 20, rg.shape(lowpow(c)), ACC if beat == 0 else MED, ring=True)
    elif b == 72:
        for beat in range(2):
            rg.put(at(b, beat * 20), 20, rg.shape(lowpow(c)), ACC if beat == 0 else MED, ring=True)
        cell(rg, b, 10, A23, c)
        cell(rg, b, 15, B32, c)
    else:
        for beat in range(2):
            rg.put(at(b, beat * 20), 20, rg.shape(lowpow(c)), ACC if beat == 0 else MED, ring=True)
        xgroup(b, 64, 4, 'XpX.X', c, c)

# ---- Outro 77-82: theme returns; bars 81-82 = quintuplet chain of eighth-quintuplets (8 units) over the barline
for b in range(77, 81):
    theme_bar(b, None, 'riff')
# Quintuplet chain across barlines (bars 81-82): 5-groups of sixteenth-quintuplets (4 units; one group = 20 units = one beat).
# Group starts, in units from the start of bar 81: 16, 36, 56, 76 | 96, 116, 136, 156. Each group starts 4 units (one
# quintuplet slot) before a quarter-note beat, so the accents drift; the 8th group's last slot (156 + 16 = 172) falls past the
# downbeat of bar 83 (160), so the chain is cut by the final hit on that downbeat -> the final hit is the resolution.
# Quintuplet chain across barlines (bars 81-82): 5-note groups of sixteenth-quintuplets (4 units; one group = 20 units = one beat).
# Group starts, in units from the start of bar 81: 16, 36, 56, 76, 96, 116, 136, 144. Every group starts 4 units (one quintuplet
# slot) after a beat, so the accents drift against the pulse. The last group starts at 144 (= bar 82, unit 64) and its 5th note
# lands exactly on the downbeat of bar 83 = the final hit (which is that resolving note).
# Group starts (units from start of bar 81): 4, 24, 44, 64 | 84, 104, 124, 144. Each group starts one quintuplet slot
# after a beat, so the accents drift; the 8th group starts at 144 (bar 82 unit 64) and its 5th slot = 160 = downbeat of bar 83.
CHAIN = [(81, 4), (81, 24), (81, 44), (81, 64), (82, 4), (82, 24), (82, 44)]
xgroup(82, 64, 4, 'XpX..', H[82], H[82])   # last group: 5th slot = downbeat of bar 83 = the final hit
for gi, (b, k0) in enumerate(CHAIN):
    pat = ['Xp.Xp', 'Xpp.X', 'Xp.Xp', 'Xpp.X', 'XpX.X', 'Xpp.X', 'Xp.XX'][gi]
    xgroup(b, k0, 4, pat, H[b], H[b])

# ---- Final hit 83-84: the chain's last group ends on slots 16..19 of bar 82 and its 5th slot = downbeat of bar 83,
# which is the final hit itself.
rg.put(at(83, 0), 80, rg.shape(lowpow('D5')), ACC, ring=True)
rg.put(at(84, 0), 60, rg.shape(lowoct('D5')), MED, ring=True)

# Bars whose downbeat is the 5th (resolving) note of a quintuplet group that crossed the barline from the previous bar:
# 33 (from 32), 49 (from 48), 77 (from 76). Drop the duplicate rhythm-guitar attack on those downbeats.
for _b in (31, 33, 49, 77):
    at_db = [e for e in rg.ev if e['start'] == bs(_b)]
    # keep the event that began in the previous bar (the crossing group's resolving note); drop the others
    cross = [e for e in at_db if e.get('grid') == 'quint' and e['length'] == 4 and e.get('cross_tail')]
    for e in at_db:
        if e not in cross:
            rg.ev.remove(e)

# ======================= DRUMS =======================
def g_attacks(bar, tracks=(rg,)):
    """attack offsets (units within bar) of the rhythm guitar in this bar (for locking the kick)."""
    b0 = bs(bar); out = set()
    for tb in tracks:
        for e in tb.ev:
            if b0 <= e['start'] < b0 + 80:
                out.add(e['start'] - b0)
    return sorted(out)

def drums_bar(bar, mode='groove', hat='q', crash=False, fill=None, kick_from_guitar=True, extra_kicks=()):
    """mode: 'groove' snare 2&4 ; 'half' snare on 3 ; 'none' no snare.
    hat: 'q' quarter hats, '8' eighth hats, 'ride', 'ride8', 'none'."""
    if hat == 'q': hat_quarters(bar)
    elif hat == '8': hat_eighths(bar)
    elif hat == 'ride': hat_quarters(bar, MED, RD)
    elif hat == 'ride8': hat_eighths(bar, MED, RD)
    if crash:
        dhit(bar, 0, [CR], ACC)
    if mode == 'groove': snare_backbeat(bar)
    elif mode == 'half': snare_halftime(bar)
    if kick_from_guitar:
        ka = g_attacks(bar)
        # don't put a kick on the snare backbeat slots? kicks and snare can coincide; keep them.
        kick_lock(bar, ka, ACC)
    for o in extra_kicks:
        dhit(bar, o, [K], ACC)
    if fill:
        fill(bar)

def tom_fill_quint(bar, drums_seq=(T1, T1, T2, T2, FT), start=60, step=4, vel=ACC):
    for i, d in enumerate(drums_seq):
        dhit(bar, start + i * step, [d], vel if i % 2 == 0 else MED)

# Intro 1-4: bell motif; drums: ride quarters, no snare in 1-2, snare 2&4 from 3, kick on downbeats
for b in (1, 2):
    drums_bar(b, mode='none', hat='ride', kick_from_guitar=False, extra_kicks=(0,))
for b in (3, 4):
    drums_bar(b, mode='groove', hat='ride', crash=(b == 3))
dhit(4, 60, [SN], MED); dhit(4, 64, [SN], MED); dhit(4, 72, [T1], MED); dhit(4, 76, [T2], ACC)   # quintuplet pickup into riff

# Riff A 5-12: kick locked to guitar quintuplets, hats steady quarters, snare 2&4
for b in range(5, 13):
    drums_bar(b, 'groove', 'q', crash=(b == 5))
tom_fill_quint(12)

# Verse 1 13-20
for b in range(13, 21):
    drums_bar(b, 'groove', 'q')
tom_fill_quint(20, start=60, step=4, drums_seq=(T1, T2, FT, SN, K))

# Chorus 1 21-28
for b in range(21, 29):
    drums_bar(b, 'groove', 'q', crash=(b == 21))
tom_fill_quint(28)

# Riff A return 29-32 (crossing groups): kick locked
for b in range(29, 33):
    drums_bar(b, 'groove', 'q', crash=(b == 29))

# Verse 2 33-40
for b in range(33, 41):
    drums_bar(b, 'groove', 'q')
tom_fill_quint(40, start=60, step=4, drums_seq=(T1, T2, FT, SN, K))

# Chorus 2 41-48
for b in range(41, 49):
    drums_bar(b, 'groove', 'q', crash=(b == 41))

# Breakdown 49-56 half-time: snare on 3, ride quarters, kick locked to quarter-quintuplets
for b in range(49, 57):
    drums_bar(b, 'half', 'ride', crash=(b == 49))
tom_fill_quint(56, start=64, step=4)

# Solo 57-68
for b in range(57, 69):
    drums_bar(b, 'groove', 'ride', crash=(b == 57))
# straight-vs-quintuplet drum feature 65-68: snare plays STRAIGHT 16th accents? keep backbeat; add quintuplet kick bursts already locked
tom_fill_quint(68)

# Chorus 3 69-76
for b in range(69, 77):
    drums_bar(b, 'groove', 'q', crash=(b == 69))

# Outro 77-82
for b in range(77, 83):
    drums_bar(b, 'groove', 'q', crash=(b == 77))

# Final 83-84
dhit(83, 0, [K, CR], ACC)
dhit(84, 0, [K, CR], ACC)

def merge_drums(tb):
    """merge drum events that share a start into one beat (different strings), keep highest velocity."""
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

# ======================= BASS (locks to rhythm guitar rhythm; root/fifth of the chord) =======================
def bass_fret(midi):
    """Bass (high->low D2 A1 E1 B0). Roots in the D2 register: D2 = A-string fret 5, C2 = A-string fret 3,
    Bb1 = A-string fret 1; G2 = D-string (string 1) fret 5 so G stays next to D (no 10-fret slide)."""
    table = {26: (4, 3), 31: (3, 3), 34: (3, 6), 24: (4, 1)}   # D1 B-str 3, G1 E-str 3, Bb1 E-str 6, C1 B-str 1
    if midi in table:
        return table[midi]
    raise ValueError(f'bass: unexpected midi {midi}')

def bass_root_midi(chord, octave_midi=36):   # D1 region: an octave below the guitar's low D
    r = CH[chord][0]
    m = 26 + ((r - 2) % 12)      # roots from D1 (26) upward: D1=26, G1=31, Bb1=34
    if r == 0:
        m = 24                   # C1 on the low B string (guitar's C is C2, so the bass stays a 4th+ below)
    return m

for e in rg.ev:
    # find bar and chord
    b = bisect.bisect_right([x['start'] * 5 for x in g6.BARS], e['start'])
    chord = H[b]
    # which chord inside the bar? use harmony per bar (bars may change chord on beat 3 in riff: handled by guitar chord?)
    # detect guitar chord from its notes
    pcs = sorted({(GTR[n[0] - 1] + n[1]) % 12 for n in e['notes'] if n[2] != 'dead'})
    gchord = None
    for name, (r, f, tones) in CH.items():
        if pcs and set(pcs) <= set(tones) and r in pcs:
            gchord = name; break
    c = gchord or chord
    dead = all(n[2] == 'dead' for n in e['notes'])
    m = bass_root_midi(c)
    st, fr = bass_fret(m)
    ba.put(e['start'], e['length'], [(st, fr, 'dead' if dead else 'normal')], e['vel'],
           palm=e.get('palm', False), grid=e.get('grid', 'auto'))

# ======================= BELL (synth, tubular-bell sound) : states the five-note quintuplet motif =======================
def bell(bar, q, midi, ln=4, vel=ACC, step=4):
    st, fr = bl.pitch(midi, 0, 22)
    bl.put(bs(bar) + q * step, ln, [(st, fr, 'normal')], vel, ring=True, grid='quint' if step == 4 else 'qbar')

# five-note bell motif, one note per 16th-quintuplet: D5 F5 E5 | D5 (rest) A4   -- grouped 3+2
MOTIF = [(0, M('D', 5)), (1, M('F', 5)), (2, M('E', 5)), (3, M('D', 5)), (4, M('A', 4))]
def bell_motif(bar, octave_shift=0, vel=ACC, q0=0):
    for q, m in MOTIF:
        bell(bar, q0 + q, m + octave_shift, vel=vel)

# Intro 1-4: the bell alone (bars 1-2), joined by guitar in 3-4
for b in (1, 2, 3, 4):
    bell_motif(b, 0, ACC if b > 1 else MED)
    if b in (2, 4):
        for q, m in [(10, M('A', 4)), (11, M('D', 5)), (12, M('E', 5)), (13, M('F', 5)), (14, M('D', 5))]:
            bell(b, q, m, vel=MED)

# Outro 77-80: bell motif returns over the theme
for b in range(77, 81):
    bell_motif(b)

# ======================= LEAD GUITAR =======================
def lead(bar, q, midi, ln=4, vel=MED, step=4):
    # hand-friendly mapping (B standard): string 2 (F#3) for D4-C5, string 1 (B3) for D5-A5
    table = {M('D', 4): (2, 8), M('E', 4): (2, 10), M('F', 4): (2, 11), M('G', 4): (2, 13),
             M('A', 4): (2, 15), M('Bb', 4): (2, 16), M('C', 5): (2, 18),
             M('D', 5): (1, 15), M('E', 5): (1, 17), M('F', 5): (1, 18), M('G', 5): (1, 20), M('A', 5): (1, 22)}
    st, fr = table[midi]
    lg.put(bs(bar) + q * step, ln, [(st, fr, 'normal')], vel, grid='quint' if step == 4 else 'qbar')

# D natural minor scale ascending from D4: D E F G A Bb C D
SC = [M('D', 4), M('E', 4), M('F', 4), M('G', 4), M('A', 4), M('Bb', 4), M('C', 5), M('D', 5),
      M('E', 5), M('F', 5), M('G', 5), M('A', 5)]

# ---- Solo 57-68 (12 bars), phrased A B A C ...
# 57-58: lead states the bell motif in quintuplets (D5 F5 E5 D5 A4)
for b in (57, 58):
    for q, m in MOTIF:
        lead(b, q, m, vel=ACC if q in (0, 3) else MED)
# 59-60: answer - descending quintuplet run, 5 notes per beat, accents 2+3
run_desc = [7, 6, 5, 4, 3]          # D5 C5 Bb4 A4 G4
for b in (59, 60):
    for beat in range(4):
        seq = run_desc if beat % 2 == 0 else [5, 4, 3, 2, 1]
        for i, idx in enumerate(seq):
            lead(b, beat * 5 + i, SC[idx], vel=ACC if i in (0, 2) else MED)
# 61-62: A again, motif up an octave-ish (D5..) with a held ending
for b in (61, 62):
    for q, m in MOTIF:
        lead(b, q, m, vel=ACC if q in (0, 3) else MED)
    lead(b, 10, M('F', 5), ln=8, vel=ACC)
    lead(b, 13, M('E', 5), ln=4)
    lead(b, 14, M('D', 5), ln=12, vel=ACC)
# 63-64: rising quintuplet sequences (5-note groups climbing the scale), accents 3+2
for b in (63, 64):
    for beat in range(4):
        start_idx = [0, 1, 2, 3][beat] + (2 if b == 64 else 0)
        for i in range(5):
            lead(b, beat * 5 + i, SC[min(start_idx + i, len(SC) - 1)], vel=ACC if i in (0, 3) else MED)
# 65-66: wide leaps inside the quintuplet, call (65) and response (66)
call = [M('D', 5), M('A', 5), M('G', 5), M('F', 5), M('E', 5)]
resp = [M('C', 5), M('Bb', 4), M('A', 4), M('G', 4), M('F', 4)]
for beat in range(4):
    for i in range(5):
        lead(65, beat * 5 + i, call[i] if beat % 2 == 0 else resp[i], vel=ACC if i in (0, 2) else MED)
for beat in range(2):
    for i in range(5):
        lead(66, beat * 5 + i, resp[i] if beat == 0 else call[i], vel=ACC if i in (0, 3) else MED)
lead(66, 10, M('E', 5), ln=8, vel=ACC)
lead(66, 12, M('D', 5), ln=20, vel=ACC)
# 67-68: climax - motif + quintuplet run resolving to D on the downbeat of the final chorus (bar 69)
for q, m in MOTIF:
    lead(67, q, m, vel=ACC if q in (0, 3) else MED)
for beat in (2, 3):
    for i, idx in enumerate([3, 4, 5, 6, 7]):
        lead(67, beat * 5 + i, SC[idx], vel=ACC if i in (0, 2) else MED)
for beat in range(3):
    for i, idx in enumerate([7, 6, 5, 4, 3] if beat % 2 == 0 else [6, 5, 4, 3, 2]):
        lead(68, beat * 5 + i, SC[idx], vel=ACC if i in (0, 3) else MED)
# beat 4 of 68: 5-group that resolves on the downbeat of 69 -> slots 15..19 (last slot = downbeat of 69)
for i, idx in enumerate([2, 3, 4, 5]):
    lead(68, 15 + i, SC[idx], vel=ACC if i in (0, 2) else MED)
lead(69, 0, M('D', 5), ln=20, vel=ACC)

# ---- Chorus lead doubles / counter-lines: a slow sustained line over chorus 2 (45-48) using long notes on chord tones
for b, m in [(46, M('G', 4)), (47, M('A', 4)), (48, M('A', 4))]:
    lead(b, 0, m, ln=80, vel=MED)
for b, m in [(74, M('G', 4)), (75, M('A', 4)), (76, M('D', 5))]:
    lead(b, 0, m, ln=80, vel=MED)

# ======================= VOCAL MELODY + LYRICS =======================
ly = LyricPlacer(vo)
def V(bar, notes, text, vel=ACC):
    """notes: list of (midi, len_units, offset_units_in_bar)."""
    ly.sing(bs(bar), [(m, ln, off) for (m, ln, off) in notes], text, vel=vel)

Q = 4   # one 16th quintuplet
# ---- Verse 1 (13-20)
V(13, [(M('D', 4), 20, 0), (M('D', 4), 20, 20), (M('F', 4), 10, 40), (M('E', 4), 10, 50), (M('D', 4), 20, 60)],
  'Be-neath the har-bor')
V(14, [(M('C', 4), 20, 0), (M('D', 4), 20, 20), (M('E', 4), 40, 40)], 'old lights sleep')
V(15, [(M('F', 4), 20, 0), (M('F', 4), 20, 20), (M('F', 4), 10, 40), (M('D', 4), 10, 50), (M('C', 4), 20, 60)],
  'Div-ers chase the gold')
V(16, [(M('A', 3), 20, 0), (M('C', 4), 20, 20), (M('D', 4), 40, 40)], 'through the deeps')
# quintuplet sung rhythm: five syllables in one beat, the bell motif rhythm (3+2)
V(17, [(M('D', 4), Q, 0), (M('F', 4), Q, 4), (M('E', 4), Q, 8), (M('D', 4), Q, 12), (M('A', 3), Q, 16),
       (M('D', 4), 40, 40)], 'Five bells ring be-low me')
V(18, [(M('C', 4), 20, 0), (M('A', 3), 20, 20), (M('A', 3), 40, 40)], 'count the years')
V(19, [(M('D', 4), Q, 0), (M('E', 4), Q, 4), (M('F', 4), Q, 8), (M('G', 4), Q, 12), (M('A', 4), Q, 16),
       (M('G', 4), 20, 40), (M('F', 4), 20, 60)], 'Ev-ery toll a sto-ry told')
V(20, [(M('E', 4), 20, 0), (M('D', 4), 60, 20)], 'in tears')

# ---- Chorus: hook "Five bells below"
def chorus_voc(b0):
    V(b0 + 0, [(M('F', 4), 20, 0), (M('F', 4), 10, 20), (M('G', 4), 10, 30), (M('A', 4), 40, 40)], 'Five bells be-low')
    V(b0 + 1, [(M('G', 4), 20, 0), (M('G', 4), 10, 20), (M('A', 4), 10, 30), (M('Bb', 4), 40, 40)], 'five bells be-low')
    V(b0 + 2, [(M('A', 4), 20, 0), (M('A', 4), 10, 20), (M('G', 4), 10, 30), (M('F', 4), 20, 40), (M('E', 4), 20, 60)],
      'ring for the ones lost')
    V(b0 + 3, [(M('D', 4), 20, 0), (M('E', 4), Q, 40), (M('F', 4), Q, 44), (M('E', 4), Q, 48),
               (M('D', 4), Q, 52)], 'home five bells be-low')
    V(b0 + 4, [(M('F', 4), 20, 0), (M('F', 4), 10, 20), (M('G', 4), 10, 30), (M('A', 4), 40, 40)], 'Five bells be-low')
    V(b0 + 5, [(M('G', 4), 20, 0), (M('A', 4), 10, 20), (M('Bb', 4), 10, 30), (M('C', 5), 40, 40)], 'tide won\'t let go')
    V(b0 + 6, [(M('A', 4), 20, 0), (M('G', 4), 20, 20), (M('F', 4), 20, 40), (M('E', 4), 20, 60)], 'hear them call me')
    V(b0 + 7, [(M('D', 4), 40, 0), (M('E', 4), Q, 40), (M('F', 4), Q, 44), (M('E', 4), Q, 48),
               (M('D', 4), Q, 52)], 'down five bells be-low')
chorus_voc(21)

# ---- Verse 2 (33-40)
V(33, [(M('D', 4), 20, 0), (M('D', 4), 20, 20), (M('F', 4), 10, 40), (M('E', 4), 10, 50), (M('D', 4), 20, 60)],
  'Fa-ther rang the bell')
V(34, [(M('C', 4), 20, 0), (M('D', 4), 20, 20), (M('E', 4), 40, 40)], 'through stormy nights')
V(35, [(M('F', 4), 20, 0), (M('F', 4), 20, 20), (M('F', 4), 10, 40), (M('D', 4), 10, 50), (M('C', 4), 20, 60)],
  'Now the sea took him')
V(36, [(M('A', 3), 20, 0), (M('C', 4), 20, 20), (M('D', 4), 40, 40)], 'and the lights')
V(37, [(M('D', 4), Q, 0), (M('F', 4), Q, 4), (M('E', 4), Q, 8), (M('D', 4), Q, 12), (M('A', 3), Q, 16),
       (M('D', 4), 40, 40)], 'Five bells keep his prom-ise')
V(38, [(M('C', 4), 20, 0), (M('Bb', 3), 20, 20), (M('A', 3), 40, 40)], 'in the deep')
V(39, [(M('D', 4), Q, 0), (M('E', 4), Q, 4), (M('F', 4), Q, 8), (M('G', 4), Q, 12), (M('A', 4), Q, 16),
       (M('G', 4), 20, 40), (M('F', 4), 20, 60)], 'I will pull the rust-ed rope')
V(40, [(M('E', 4), 20, 0), (M('D', 4), 60, 20)], 'from sleep')

chorus_voc(41)

# ---- Breakdown 49-56: chant on the quarter-quintuplet grid (5 hits per bar = five bells)
for b in range(49, 53):
    V(b, [(M('D', 4), 16, 0), (M('D', 4), 16, 32)], 'Five bells')
V(53, [(M('Bb', 3), 16, 0), (M('C', 4), 16, 32), (M('D', 4), 16, 64)], 'down be-low')
V(54, [(M('C', 4), 16, 0), (M('Bb', 3), 16, 32), (M('A', 3), 16, 64)], 'cold tides go')
V(55, [(M('D', 4), 16, 0), (M('F', 4), 16, 32), (M('E', 4), 16, 48), (M('D', 4), 16, 64)], 'Hold on, let go')
V(56, [(M('D', 4), 16, 0), (M('E', 4), 16, 16), (M('F', 4), 16, 32), (M('E', 4), 16, 48), (M('D', 4), 16, 64)],
  'Five bells call me home')

# ---- Chorus 3 (69-76)
chorus_voc(69)

# ---- Outro 77-84
V(77, [(M('D', 4), Q, 0), (M('F', 4), Q, 4), (M('E', 4), Q, 8), (M('D', 4), Q, 12), (M('A', 3), Q, 16)], 'Five bells ring be-low')
V(79, [(M('D', 4), Q, 0), (M('F', 4), Q, 4), (M('E', 4), Q, 8), (M('D', 4), Q, 12), (M('A', 3), Q, 16)], 'Five bells ring be-low')
V(81, [(M('D', 4), 80, 0)], 'Five')
V(83, [(M('D', 4), 80, 0)], 'bells')

# ======================= assemble =======================
OUT = '/workspace/songs/2026-12-04/06_Five_Bells_Below_groove-metal_D-minor.gp5'
song = new_song('Five Bells Below', TEMPO, artist='Music Producer (daily songs)')
t_rg = add_track('Rhythm Guitar', GTR, 30, 0)
t_lg = add_track('Lead Guitar', GTR, 30, 1)
t_ba = add_track('Bass', BASS, 34, 2)
t_dr = add_track('Drums', [0] * 6, 0, 9, percussion=True)
t_vo = add_track('Vocal Melody', GTR, 53, 4)
t_bl = add_track('Bell (synth)', GTR, 14, 5)
for tr, tb in [(t_rg, rg), (t_lg, lg), (t_ba, ba), (t_dr, dr), (t_vo, vo), (t_bl, bl)]:
    qrender(tr, tb.ev)
attach_lyrics(5, ly.lyrics_string())
gp.write(song, OUT)
print('wrote', OUT)
