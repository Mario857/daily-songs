"""Song 01 (2026-12-08): 'Salt Road' - groove metal on palm-muted power-chord 16th-QUINTUPLET (5:4) cells, kept in 4/4.
C# Dorian (C# D# E F# G# A# B), C# standard guitars (C# F# B E G# C#), 4-string C# standard bass, 104 BPM, 78 x 4/4 = 3:00.0.
Story: a salt caravan crosses the flats at night; old Hamid leads the rope line by five stars and counts his steps in fives;
a sandstorm hides the stars, he keeps counting, and at dawn the caravan reaches the well.
Engine mix06 (beat = 420 units; quint 16th = 84, straight 16th = 105). Listenability: ONE hook riff per section,
3 bars + a variation on the 4th, plenty of plain ringing quarters and whole rest beats where the bass pushes."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from mix06 import BEAT
from day08kit import N, Hand, Drums, Voice, write

TEMPO = 104
SCALE = [1, 3, 4, 6, 8, 10, 11]
GTR = [61, 56, 52, 47, 42, 37]          # C# standard, high to low
BASS = [40, 35, 30, 25]                 # 4-string C# standard
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '01_Salt_Road_groove-metal_C-sharp-dorian_C-sharp-std.gp5')
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro (five stars motif)', 4)            # 1
sec('Verse 1 (hook riff)', 8)                 # 5
sec('Chorus 1', 8)                            # 13
sec('Verse 2', 8)                             # 21
sec('Chorus 2', 8)                            # 29
sec('Trade: bass leads, guitar answers', 12)  # 37
sec('Bridge: sandstorm (half-time)', 8)       # 49
sec('Solo (stars return)', 6)                 # 57
sec('Final chorus (dawn)', 8)                 # 63
sec('Outro (the well)', 8)                    # 71
NB = len(gpcore.BARS); assert NB == 78
INTRO, V1, C1, V2, C2, TRADE, BRIDGE, SOLO, CF, OUTRO = SEC.values()
def bs(bar): return gpcore.BARS[bar - 1]['start'] * 105
GRID = {5: 'quint', 4: 'straight', 2: 'straight', 1: 'straight'}
STEP = {5: 84, 4: 105, 2: 210, 1: 420}
def pos(bar, beat, div=1, slot=0): return bs(bar) + beat * BEAT + slot * STEP[div]

H = {}
def setH(b0, lst):
    for i, c in enumerate(lst): H[b0 + i] = [(0, c)]
VERSE_H = ['C#m', 'C#m', 'B', 'C#m', 'C#m', 'C#m', 'F#', 'B']
CHOR_H = ['C#m', 'E', 'B', 'F#', 'C#m', 'E', 'F#', 'G#m']
setH(INTRO, ['C#m'] * 4); setH(V1, VERSE_H); setH(C1, CHOR_H); setH(V2, VERSE_H); setH(C2, CHOR_H)
setH(TRADE, ['C#m'] * 12)
setH(BRIDGE, ['E', 'E', 'B', 'B', 'F#', 'F#', 'G#m', 'G#m'])
setH(SOLO, ['C#m', 'C#m', 'B', 'C#m', 'F#', 'B'])
setH(CF, CHOR_H); setH(OUTRO, ['C#m'] * 8)
assert len(H) == NB
ROOT = {'C#m': 1, 'B': 11, 'E': 4, 'F#': 6, 'G#m': 8}
def ch(bar): return H[bar][0][1]

rg = TrackBuilder(GTR, 'Rhythm Guitar (C# std)')
lg = TrackBuilder(GTR, 'Lead Guitar (C# std)')
cg = TrackBuilder(GTR, 'Clean Guitar (C# std)')
ba = TrackBuilder(BASS, 'Bass (4-string C# std)')
vo = TrackBuilder(GTR, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 4); lh = Hand(lg, 0, 17, 9); ch_ = Hand(cg, 0, 14, 4)
V = Voice(vo, Hand(vo, 0, 14, 5))

def pw(pc):
    """power chord root-5th-octave: roots C# D# E F# on the low string, G# A A# B on the 5th string (frets 0-5)"""
    d = (pc - 1) % 12
    if d <= 5: return [(6, d, 'normal'), (5, d + 2, 'normal'), (4, d + 2, 'normal')]
    d = (pc - 6) % 12
    return [(5, d, 'normal'), (4, d + 2, 'normal'), (3, d + 2, 'normal')]
def bmidi(pc, lo=25, hi=36): return [m for m in range(lo, hi + 1) if m % 12 == pc][0]

# ---------------- rhythm cells ----------------
K_, SNR, HAT, OHAT, RIDE, CRASH, T1, T2, T3, CHINA = 36, 38, 42, 46, 51, 49, 48, 45, 41, 52
DR = Drums(BEAT); PULSE = []
GC = {}
def rcell(bar, beat, div, cell, pc=None, vel=1.0, kick=True):
    """X accent | p palm-muted chug | . rest | 'Q' ringing quarter | 'R' whole-beat rest (bass pushes there)"""
    pc = ROOT[ch(bar)] if pc is None else pc
    GC.setdefault(bar, []).append((beat, div, cell))
    if cell == 'R': return
    if cell == 'Q':
        rg.put(pos(bar, beat), BEAT, pw(pc), ACC, ring=True, accent=True, grid='straight')
        if kick: DR.hit(pos(bar, beat), K_, ACC)
        return
    for i, c in enumerate(cell):
        if c == '.': continue
        v = ACC if c == 'X' else MED
        rg.put(pos(bar, beat, div, i), STEP[div], pw(pc), int(v * vel), palm=(c != 'X'), accent=(c == 'X'), grid=GRID[div])
        if kick and c == 'X': DR.hit(pos(bar, beat, div, i), K_, ACC, GRID[div])
def rbar(bar, cells, **kw):
    for b, (div, cell) in enumerate(cells): rcell(bar, b, div, cell, **kw)

Q = (1, 'Q'); R = (1, 'R')
A23 = (5, 'X.Xp.')      # 2 + 3 with a rest at the end of each group
A32 = (5, 'Xp.X.')      # 3 + 2
F23 = (5, 'X.pXp')      # 2 + 3, full
F32 = (5, 'Xp.Xp')      # 3 + 2, full
VERSE_R = [A23, Q, A32, R]          # the hook: 2+3 cell, ringing quarter, 3+2 cell, a rest beat for the bass push
VERSE_V = [A23, Q, F23, Q]          # 4th-bar variation: the accent grouping flips to 2+3 and the bar closes on a quarter
VERSE_W = [A23, (4, 'X.p.'), A32, R]   # verse 2, 2nd bar of each phrase: a straight eighth + chug instead of the quarter
CHORUS_R = [Q, R, F32, Q]
CHORUS_V = [Q, R, F32, A23]

# ---------------- bass: doubles accents, pushes into guitar rests ----------------
def approach(target, prev):
    """scale step below the target (whole or half step inside C# Dorian), otherwise the 5th of the target"""
    for m in (target - 1, target - 2, target + 2):
        if m % 12 in SCALE and 25 <= m <= 45: return m
    return target + 7
def below(m):
    return m - 1 if (m - 1) % 12 in SCALE else m - 2
def bass_follow(bar):
    c = ch(bar); r = ROOT[c]; root = bmidi(r); fifth = root + 7
    cells = GC.get(bar, [])
    nb = bar + 1 if bar < NB else bar
    nroot = bmidi(ROOT[ch(nb)])
    for bi, (beat, div, cell) in enumerate(cells):
        nxt = cells[bi + 1][2] if bi + 1 < len(cells) else 'NEXTBAR'
        if cell == 'Q':
            ba.put(pos(bar, beat), BEAT, [bh(root)], ACC, grid='straight'); continue
        if cell == 'R':
            # the push: 5th on the 2nd quint slot, then a scale step into the next hit on the last slot
            tgt = nroot if nxt == 'NEXTBAR' else root
            ba.put(pos(bar, beat, 5, 1), 84, [bh(fifth if (bar % 2) else root + 12)], MED, grid='quint')
            ba.put(pos(bar, beat, 5, 3), 84, [bh(below(fifth) if below(fifth) != tgt else fifth)], GHO + 16, grid='quint')
            ba.put(pos(bar, beat, 5, 4), 84, [bh(approach(tgt, root))], MED, grid='quint')
            continue
        for i, cc in enumerate(cell):
            if cc == 'X':
                ln = 2 if (i + 1 < len(cell) and cell[i + 1] == '.') else 1
                ba.put(pos(bar, beat, div, i), STEP[div] * ln, [bh(root)], ACC, grid=GRID[div])
            elif cc == '.' and i + 1 < len(cell) and cell[i + 1] == 'X' and i > 0 and cell[i - 1] != 'X':
                ba.put(pos(bar, beat, div, i), STEP[div], [bh(fifth if (bar + i) % 2 else root + 12)], MED, grid=GRID[div])

# ---------------- drums ----------------
def pulse(bar, beat, gms, vel=MED):
    PULSE.append(dict(start=pos(bar, beat), length=BEAT, vel=vel, notes=[(k + 1, g, 'normal') for k, g in enumerate(sorted(gms))], no_tie=True, grid='straight'))
def drum_bar(bar, kind, crash=False, fill=False):
    ride = kind in ('chorus', 'solo')
    for beat in range(4):
        if kind == 'half':
            pulse(bar, beat, [RIDE] + ([SNR] if beat == 2 else []), ACC if beat == 2 else GHO + 16)
            continue
        g = [RIDE if ride else HAT]
        if beat in (1, 3) and kind != 'noSnare': g.append(SNR)
        pulse(bar, beat, g, ACC if (beat in (1, 3) and kind != 'noSnare') else MED)
    if crash: DR.hit(pos(bar, 0), CRASH, ACC)
    if fill:
        for i, g in enumerate([SNR, T1, T1, T2, T3]):
            DR.hit(pos(bar, 3, 5, i), g, ACC if i in (0, 3) else MED, 'quint')

def merged_pulse():
    m = {}
    for e in PULSE:
        x = m.setdefault(e['start'], dict(e, notes=[]))
        for nn in e['notes']:
            if nn[1] not in [y[1] for y in x['notes']]: x['notes'].append(nn)
        x['vel'] = max(x['vel'], e['vel'])
    out = []
    for p in sorted(m):
        e = m[p]; e['notes'] = [(k + 1, n[1], 'normal') for k, n in enumerate(sorted(e['notes'], key=lambda n: n[1]))]; out.append(e)
    return out

# ---------------- melody helpers ----------------
def mel(tb, hand, bar, beat, div, slot, name, ln=1, vel=ACC, **kw):
    tb.put(pos(bar, beat, div, slot), ln * STEP[div], [hand(name)], vel, grid=GRID[div], **kw)
MOTIF = ['C#4', 'E4', 'G#4', 'A#4', 'G#4']      # five stars: 1 b3 5 6 5, the A# is the Dorian colour note (short passing tone)
def motif(tb, hand, bar, beat=0, up=0, vel=ACC, notes=MOTIF, **kw):
    for i, n in enumerate(notes): mel(tb, hand, bar, beat, 5, i, N(n) + up, 1, vel, **kw)
def e8(bar, pitches, positions, last_len):
    out = []
    for i, (p, e) in enumerate(zip(pitches, positions)):
        ln = (positions[i + 1] - e) if i + 1 < len(positions) else last_len
        out.append((pos(bar, 0, 2, e), ln * 210, p))
    return out
def q5(bar, beat, names): return [(pos(bar, beat, 5, i), 84, n, 'quint') for i, n in enumerate(names)]
def tail(bar, items):  # (beat, div, slot, name, len)
    return [(pos(bar, b, d, s), l * STEP[d], n, GRID[d]) for b, d, s, n, l in items]

def verse_vocal(b0, T):
    V.sing(e8(b0, ['G#3', 'G#3', 'B3', 'C#4', 'C#4', 'E4', 'C#4', 'B3', 'G#3'], list(range(9)), 4), T[0])
    V.sing(e8(b0 + 2, ['F#3', 'G#3', 'B3', 'C#4', 'B3', 'G#3'], [0, 1, 2, 4, 5, 6], 4), T[1])
    V.sing(e8(b0 + 4, ['G#3', 'B3', 'C#4', 'E4', 'E4', 'C#4', 'B3', 'G#3', 'G#3'], list(range(9)), 4), T[2])
    V.sing(e8(b0 + 6, ['C#4', 'E4', 'C#4', 'E4', 'C#4', 'B3'], [0, 1, 2, 4, 5, 6], 6), T[3])
HOOK_T = 'Count the stars and walk the salt road home'
def chorus_vocal(b0, last):
    hook = lambda b: q5(b, 0, MOTIF) + tail(b, [(2, 2, 0, 'G#4', 1), (2, 2, 1, 'F#4', 1), (3, 2, 0, 'E4', 1), (3, 2, 1, 'C#4', 5)])
    V.sing(hook(b0), HOOK_T)
    V.sing(e8(b0 + 2, ['B3', 'B3', 'E4', 'G#4', 'G#4', 'F#4', 'E4', 'D#4', 'F#4'], list(range(9)), 6), 'on through the dark and the drift-ing sand')
    V.sing(hook(b0 + 4), HOOK_T)
    V.sing(e8(b0 + 6, ['C#4', 'C#4', 'D#4', 'F#4', 'F#4', 'D#4', 'C#4', 'B3'], [0, 1, 2, 3, 4, 5, 6, 8], 6), last)

# ================= ARRANGEMENT =================
# intro 1-4: clean guitar states the motif, ride pulse, bass enters on bar 3
for bar in range(INTRO, INTRO + 4):
    motif(cg, ch_, bar, 0, 0, MED, ring=True)
    mel(cg, ch_, bar, 2, 1, 0, 'E4' if bar < 3 else 'G#4', 2, GHO, ring=True)
    pulse(bar, 0, [RIDE], GHO); pulse(bar, 2, [RIDE], GHO)
    if bar >= 3:
        ba.put(pos(bar, 0), 2 * BEAT, [bh(25)], ACC, grid='straight')
        ba.put(pos(bar, 3, 5, 3), 84, [bh(32)], MED, grid='quint'); ba.put(pos(bar, 3, 5, 4), 84, [bh(35)], MED, grid='quint')
    if bar == 4:
        for beat in (1, 3): pulse(bar, beat, [HAT, SNR], MED)
        rcell(bar, 3, 5, 'X.X.X')
        DR.hit(pos(bar, 3, 5, 0), T2, MED, 'quint')

def verse(b0, second):
    for k in range(8):
        bar = b0 + k
        cells = VERSE_V if k % 4 == 3 else (VERSE_W if (second and k % 4 == 1) else VERSE_R)
        rbar(bar, cells); bass_follow(bar)
        drum_bar(bar, 'verse', crash=(k == 0), fill=(k == 7))
        if second and k % 2 == 0:   # lead answers the vocal with the first three motif notes in the rest beat
            for i, n in enumerate(['G#4', 'B4', 'C#5']): mel(lg, lh, bar, 3, 5, i + 1, n, 1, MED)
verse(V1, False); verse(V2, True)
verse_vocal(V1, ['Five white stars a-bove the salt-flat sky', 'old Ha-mid leads the line',
                 'Twelve ca-mels tied in a rope of hide', 'he counts his steps in fives'])
verse_vocal(V2, ['Wind turns black at the edge of mid-night', 'the sand is climb-ing high',
                 'Rope pulls tight and the stars go un-der', 'he keeps on count-ing still'])

LEAD = {'C#m': 'G#4', 'E': 'B4', 'B': 'F#4', 'F#': 'A#4', 'G#m': 'D#5'}
def chorus(b0, final=False):
    for k in range(8):
        bar = b0 + k
        rbar(bar, CHORUS_V if k % 4 == 3 else CHORUS_R); bass_follow(bar)
        drum_bar(bar, 'chorus', crash=(k % 4 == 0), fill=(k == 7 and not final))
        if k % 2 == 1 or final: mel(lg, lh, bar, 0, 1, 0, LEAD[ch(bar)], 2, GHO + 32, ring=True)
    for k in (0, 4): motif(cg, ch_, b0 + k, 0, 0, GHO + 16, ring=True)
chorus(C1); chorus(C2); chorus(CF, True)
chorus_vocal(C1, 'one more step and the dawn will come')
chorus_vocal(C2, 'one more step and the dawn will come')
chorus_vocal(CF, 'and we reach the well at the dawn')

# ---- trade 37-48 (Schism-like): the bass owns the riff, the guitar answers; then they swap, trade beats, and lock in unison
# riff on the C#m vamp, C# Dorian: root | b3 4 5 | 6(A#, the Dorian note) 5 | ringing octave | b7 5 b3 4
BRIFF = [(0, 5, 0, 25, 2), (0, 5, 2, 28, 1), (0, 5, 3, 30, 1), (0, 5, 4, 32, 1),
         (1, 5, 0, 34, 2), (1, 5, 3, 32, 2),
         (2, 1, 0, 37, 1),
         (3, 5, 0, 35, 1), (3, 5, 2, 32, 1), (3, 5, 3, 28, 1), (3, 5, 4, 30, 1)]
gh = Hand(rg, 0, 9, 2)
def riff(bar, who, beats=(0, 1, 2, 3), vel=ACC):
    for beat, div, slot, m, ln in BRIFF:
        if beat not in beats: continue
        p = pos(bar, beat, div, slot)
        if who == 'bass':
            ba.put(p, ln * STEP[div], [bh(m)], vel if slot in (0, 3) or div == 1 else MED, grid=GRID[div])
        else:
            n = gh(m + 12)
            rg.put(p, ln * STEP[div], [n], ACC if slot in (0, 3) or div == 1 else MED, grid=GRID[div],
                   palm=(div == 5 and slot not in (0, 3)), ring=(div == 1))
        if slot in (0, 3) or div == 1: DR.hit(p, K_, ACC if slot == 0 else MED, GRID[div])
for k in range(12):
    bar = TRADE + k
    if k < 4:                      # bass leads alone; the guitar only drops dead-note scratches into its long notes
        riff(bar, 'bass')
        for b in (1, 2):
            rg.put(pos(bar, b, 5, 2 if b == 1 else 1), 84, [(6, 0, 'dead'), (5, 0, 'dead'), (4, 0, 'dead')], GHO + 16, grid='quint')
        drum_bar(bar, 'noSnare', crash=(k == 0))
        for b in (0, 2): DR.hit(pos(bar, b), T3, GHO + 16)
    elif k < 8:                    # guitar takes the riff (an octave up), bass answers in the guitar's long notes
        riff(bar, 'gtr')
        ba.put(pos(bar, 1, 5, 2), 84, [bh(37)], MED, grid='quint')
        ba.put(pos(bar, 1, 5, 4), 84, [bh(35)], MED, grid='quint')
        ba.put(pos(bar, 2, 2, 1), 210, [bh(32)], MED, grid='straight')
        ba.put(pos(bar, 2), 210, [bh(25)], ACC, grid='straight')
        drum_bar(bar, 'verse', crash=(k == 4))
    elif k < 10:                   # beat-by-beat trade: bass beats 1 and 3, guitar beats 2 and 4
        riff(bar, 'bass', beats=(0, 2)); riff(bar, 'gtr', beats=(1, 3))
        drum_bar(bar, 'verse')
    else:                          # unison, then a fill into the storm
        riff(bar, 'bass'); riff(bar, 'gtr')
        drum_bar(bar, 'chorus', crash=(k == 10), fill=(k == 11))
    if k in (2, 3, 6, 7):
        mel(cg, ch_, bar, 0, 1, 0, 'G#4', 4, GHO, ring=True)

# ---- bridge 49-56: sandstorm, half-time. One ringing chord a bar, clean arpeggio, a push into each change
VOIC = {'E': [N('E2'), N('B2'), N('E3'), N('G#3')], 'F#': [N('F#2'), N('C#3'), N('F#3'), N('A#3')], 'B': [N('B2'), N('F#3'), N('B3'), N('D#4')], 'G#m': [N('G#2'), N('D#3'), N('G#3'), N('B3')]}
def chord_notes(c):
    out, used = [], set()
    for m in sorted(VOIC[c], reverse=True):
        for i, t in enumerate(GTR):
            f = m - t
            if i + 1 not in used and 0 <= f <= 7:
                out.append((i + 1, f, 'normal')); used.add(i + 1); break
    return out
ARP = {'E': ['G#3', 'B3', 'E4', 'B3'], 'F#': ['A#3', 'C#4', 'F#4', 'C#4'], 'B': ['B3', 'D#4', 'F#4', 'D#4'], 'G#m': ['G#3', 'B3', 'D#4', 'B3']}
for k in range(8):
    bar = BRIDGE + k; c = ch(bar)
    GC[bar] = [(0, 1, 'Q'), (1, 1, 'R'), (2, 1, 'R'), (3, 1, 'R')]
    rg.put(pos(bar, 0), 3 * BEAT, chord_notes(c), ACC if k % 2 == 0 else MED, ring=True, accent=True, grid='straight')
    rg.put(pos(bar, 3, 5, 2), 84, pw(ROOT[c]), MED, palm=True, grid='quint')
    rg.put(pos(bar, 3, 5, 3), 84, pw(ROOT[c]), MED, palm=True, grid='quint')
    DR.hit(pos(bar, 0), K_, ACC); DR.hit(pos(bar, 2, 2, 1), K_, MED)
    root = bmidi(ROOT[c])
    ba.put(pos(bar, 0), 2 * BEAT, [bh(root)], ACC, grid='straight')
    ba.put(pos(bar, 2, 2, 1), 210 * 3, [bh(root + 7)], MED, grid='straight')
    nxt = bmidi(ROOT[ch(bar + 1)]) if bar + 1 <= NB else root
    ba.put(pos(bar, 3, 5, 4), 84, [bh(approach(nxt, root))], MED, grid='quint')
    for i, n in enumerate(ARP[c]): mel(cg, ch_, bar, i, 1, 0, n, 1, GHO + 16, ring=True)
    drum_bar(bar, 'half', crash=(k == 0))
    if k in (3, 7):
        for i, g in enumerate([T1, T2, T3, T3, SNR]): DR.hit(pos(bar, 3, 5, i), g, MED, 'quint')
V.sing(e8(BRIDGE, ['E4', 'E4', 'C#4', 'E4', 'F#4', 'E4'], [0, 1, 2, 4, 5, 6], 6), 'Black sky, no stars at all')
V.sing(e8(BRIDGE + 2, ['D#4', 'F#4', 'D#4', 'B3', 'B3'], [0, 1, 2, 4, 6], 8), 'rope burn in his hand')
V.sing(e8(BRIDGE + 4, ['C#4', 'C#4', 'E4', 'E4', 'C#4', 'B3', 'A#3'], [0, 1, 2, 4, 5, 6, 8], 6), 'Count to five and breathe a-gain')
V.sing(e8(BRIDGE + 6, ['B3', 'D#4', 'B3', 'G#3', 'G#3'], [0, 1, 2, 4, 6], 8), 'count to five and stand')

# ---- solo 57-62: the stars come back; lead develops the motif over the verse riff
SOLO_L = {
    0: [(0, 5, i, n, 1) for i, n in enumerate(['C#5', 'B4', 'G#4', 'A#4', 'G#4'])] + [(1, 1, 0, 'E5', 2), (3, 2, 0, 'D#5', 1), (3, 2, 1, 'E5', 1)],
    1: [(0, 1, 0, 'C#5', 2)] + [(2, 5, i, n, 1) for i, n in enumerate(['E5', 'C#5', 'B4', 'G#4', 'E4'])] + [(3, 1, 0, 'G#4', 1)],
    2: [(0, 2, 0, 'F#4', 1), (0, 2, 1, 'B4', 1), (1, 1, 0, 'D#5', 2)] + [(3, 5, i, n, 1) for i, n in enumerate(['F#5', 'E5', 'D#5', 'C#5', 'B4'])],
    3: [(0, 1, 0, 'C#5', 3), (3, 2, 0, 'E5', 1), (3, 2, 1, 'F#5', 1)],
    4: [(0, 5, i, n, 1) for i, n in enumerate(['E5', 'C#5', 'A#4', 'B4', 'C#5'])] + [(1, 1, 0, 'E5', 2), (3, 1, 0, 'C#5', 1)],
    5: [(0, 1, 0, 'D#5', 2)] + [(2, 5, i, n, 1) for i, n in enumerate(['F#5', 'D#5', 'B4', 'C#5', 'B4'])] + [(3, 1, 0, 'D#5', 1)],
}
for k in range(6):
    bar = SOLO + k
    rbar(bar, VERSE_V if k in (3, 5) else VERSE_R); bass_follow(bar)
    drum_bar(bar, 'solo', crash=(k in (0, 4)), fill=(k == 5))
    for beat, div, slot, n, ln in SOLO_L[k]: mel(lg, lh, bar, beat, div, slot, n, ln, ACC)

# ---- outro 71-78: the well. verse riff softens, motif on clean, final ringing chord
for k in range(8):
    bar = OUTRO + k
    if k < 4:
        rbar(bar, VERSE_R if k < 3 else VERSE_V, vel=0.8); bass_follow(bar)
        drum_bar(bar, 'verse', crash=(k == 0))
        motif(cg, ch_, bar, 0, -12 if k % 2 else 0, MED, ring=True)
    elif k < 7:
        motif(cg, ch_, bar, 0, 0, MED, ring=True)
        rcell(bar, 0, 1, 'Q'); rcell(bar, 2, 1, 'Q')
        ba.put(pos(bar, 0), 2 * BEAT, [bh(25)], ACC, grid='straight'); ba.put(pos(bar, 2), 2 * BEAT, [bh(32)], MED, grid='straight')
        pulse(bar, 0, [RIDE], GHO); pulse(bar, 2, [RIDE], GHO)
        if k == 6: pulse(bar, 3, [SNR], MED)
    else:
        rg.put(pos(bar, 0), 4 * BEAT, pw(1), ACC, ring=True, accent=True, grid='straight')
        ba.put(pos(bar, 0), 4 * BEAT, [bh(25)], ACC, grid='straight')
        cg.put(pos(bar, 0), 4 * BEAT, [ch_('G#4')], MED, ring=True, grid='straight')
        DR.hit(pos(bar, 0), [K_, CRASH], ACC)
V.sing(q5(OUTRO + 4, 0, MOTIF), 'Count the stars, we are')
V.sing(tail(OUTRO + 5, [(0, 1, 0, 'E4', 2), (2, 1, 0, 'C#4', 4)]), 'home now')

DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Salt Road', TEMPO,
      [(rg, 30, 0, False, 0), (lg, 29, 1, False, 0), (cg, 27, 2, False, 0), (ba, 34, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()), pulse=(5, merged_pulse()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
