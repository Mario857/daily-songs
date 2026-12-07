"""Song 01 (2026-12-07): 'Last Kiln on Furnace Street' - groove metal on palm-muted power-chord 16th-QUINTUPLET (5:4) cells in 4/4.
A natural minor (A B C D E F G), drop C (C G C F A D), 4-string drop C bass, 92 BPM, 68 x 4/4 = 2:57.4.
Story: the glassworks has closed; old Tomas keeps the last kiln lit and blows one glass bell a night until the wind sings the whole street home.
Engine mix06 (unit = 16/7 ticks; beat = 420 units; straight 16th = 105, quint 16th = 84).
Listenability: each section has ONE hook riff for 3 bars + a variation on the 4th; plain quarter-note hits ('Q') for space."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from mix06 import mrender, BEAT
from theory import chord_pcs, chord_root_fifth
import songlib as L

TEMPO = 92
SCALE = [9, 11, 0, 2, 4, 5, 7]
GTR = [62, 57, 53, 48, 43, 36]          # drop C: D A F C G C (high to low)
BASS = [41, 36, 31, 24]                 # 4-string drop C: F C G C (high to low)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '01_Last_Kiln_on_Furnace_Street_groove-metal_A-minor_dropC.gp5')
N = L.N
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n, '4/4') // 16 + 1
sec('Intro (kiln flicker motif)', 4)       # 1
sec('Verse 1 (hook riff)', 8)              # 5
sec('Chorus 1', 8)                         # 13
sec('Verse 2', 8)                          # 21
sec('Chorus 2', 8)                         # 29
sec('Trade: bass leads, guitar answers', 12)  # 37
sec('Bridge (space, lead)', 8)             # 49
sec('Final chorus', 8)                     # 57
sec('Outro', 4)                            # 65
NB = len(gpcore.BARS); assert NB == 68
INTRO, V1, C1, V2, C2, TRADE, BRIDGE, CF, OUTRO = [SEC[k] for k in SEC]
BSTART = {i + 1: b['start'] * 105 for i, b in enumerate(gpcore.BARS)}
def bs(bar): return BSTART[bar]

H = {}
def setH(b0, lst):
    for i, c in enumerate(lst): H[b0 + i] = c
VERSE_H = ['Am', 'Am', 'Am', 'G', 'Am', 'Am', 'F', 'G']
CHOR_H = ['Am', 'F', 'C', 'G', 'Am', 'F', 'Dm', 'Em']
setH(INTRO, ['Am'] * 4)
setH(V1, VERSE_H); setH(C1, CHOR_H); setH(V2, VERSE_H); setH(C2, CHOR_H)
setH(TRADE, ['Am', 'Am', 'G', 'G', 'Am', 'Am', 'F', 'G', 'Am', 'Am', 'Am', 'Am'])
setH(BRIDGE, ['F', 'F', 'C', 'C', 'G', 'G', 'Am', 'Am'])
setH(CF, CHOR_H)
setH(OUTRO, ['Am'] * 4)
assert len(H) == NB
ROOT = {'Am': 9, 'G': 7, 'F': 5, 'C': 0, 'Dm': 2, 'Em': 4}

rg = TrackBuilder(GTR, 'Rhythm Guitar (drop C)')
lg = TrackBuilder(GTR, 'Lead Guitar (drop C)')
cg = TrackBuilder(GTR, 'Clean Guitar (drop C)')
ba = TrackBuilder(BASS, 'Bass (4-string drop C)')
vo = TrackBuilder(GTR, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
GRID = {5: 'quint', 4: 'straight', 2: 'straight', 1: 'straight'}
STEP = {5: 84, 4: 105, 2: 210, 1: 420}
def pos(bar, beat, div, slot): return bs(bar) + beat * BEAT + slot * STEP[div]

def pw(pc):
    """root/5th/octave power chord on strings 6-5-4 (roots C D E F G) or 5-4-3 (root A on the G string)"""
    f = pc % 12
    if f <= 7: return [(6, f, 'normal'), (5, f, 'normal'), (4, f, 'normal')]
    f = pc - 7
    return [(5, f, 'normal'), (4, f, 'normal'), (3, f, 'normal')]

GC = {}; KICKS = {}
def kick_add(bar, beat, div, slot): KICKS.setdefault(bar, set()).add((beat, div, slot))

def rcell(bar, beat, div, cell, pc=None, tb=None, vel=1.0, kick=True):
    """cell chars: X accent hit | p palm-muted chug | . rest | 'Q' quarter-note ringing hit"""
    tb = tb or rg
    pc = ROOT[H[bar]] if pc is None else pc
    if tb is rg: GC.setdefault(bar, []).append((beat, div, cell))
    base = bs(bar) + beat * BEAT
    if cell == 'Q':
        tb.put(base, BEAT, pw(pc), int(ACC * vel) if vel < 1 else ACC, ring=True, accent=True, grid='straight')
        if kick: kick_add(bar, beat, 1, 0)
        return
    for i, ch in enumerate(cell):
        if ch == '.': continue
        tb.put(base + i * STEP[div], STEP[div], pw(pc), int((ACC if ch == 'X' else MED) * vel) if vel < 1 else (ACC if ch == 'X' else MED),
               palm=(ch != 'X'), accent=(ch == 'X'), grid=GRID[div])
        if kick and ch == 'X': kick_add(bar, beat, div, i)
def rbar(bar, beats, **kw):
    for b, (div, cell) in enumerate(beats): rcell(bar, b, div, cell, **kw)

A = (5, 'Xp.Xp'); B = (5, 'Xpp.X'); C_ = (5, 'X.pXp'); D_ = (5, 'Xp.X.'); F_ = (5, 'X..Xp'); G_ = (5, 'Xp..X'); Q = (1, 'Q')
S1 = (4, 'X.p.'); S3 = (4, 'Xp.X'); R4 = (4, '....')
VERSE_R = [F_, B, Q, S1]               # hook: 3+2 split cell, then 'Xpp.X', plain quarter for space
VERSE_V = [F_, B, Q, A]                # bar 4: last beat becomes a full 2+3 cell
VERSE_R2 = [F_, B, D_, S1]             # verse 2 bar 3: beat 3 chugs instead of a quarter
CHORUS_R = [Q, A, Q, D_]
CHORUS_V = [Q, A, Q, S3]
BRIDGE_G = [Q, R4, Q, (5, 'Xpp..')]

# ---------- bass ----------
def bmidi(pc, lo=24, hi=35):
    return [m for m in range(lo, hi + 1) if m % 12 == pc][0]
_last = {'f': 2}
def place_b(m):
    c = [(i + 1, m - t) for i, t in enumerate(BASS) if 0 <= m - t <= 9]
    s, f = min(c, key=lambda x: (abs(x[1] - _last['f']) if x[1] else 1, -x[0]))
    if f: _last['f'] = f
    return (s, f, 'normal')
def bass_follow(bar):
    """doubles the guitar accents with the root; in the guitar's rests that lead into an accent it adds a short push
    (5th, root octave, or a scale-step approach into the next chord) so the bass is not a copy of the guitar"""
    ch = H[bar]; r = ROOT[ch]; root = bmidi(r); fifth = root + 7
    cells = GC.get(bar, [])
    nxt_ch = H.get(bar + 1, ch); nr = bmidi(ROOT[nxt_ch])
    for bi, (beat, div, cell) in enumerate(cells):
        base = bs(bar) + beat * BEAT
        if cell == 'Q':
            ba.put(base, BEAT, [place_b(root)], ACC, grid='straight'); continue
        n = len(cell); st = STEP[div]
        nxt_cell = cells[bi + 1][2] if bi + 1 < len(cells) else None
        for i, c in enumerate(cell):
            nxt = cell[i + 1] if i + 1 < n else (nxt_cell[0] if nxt_cell and nxt_cell != 'Q' else ('X' if nxt_cell == 'Q' else None))
            if c == 'X':
                ln = 2 if (i + 1 < n and cell[i + 1] == '.') else 1
                ba.put(base + i * st, st * ln, [place_b(root)], ACC, grid=GRID[div])
            elif c == '.' and nxt == 'X':
                last_beat = bi == len(cells) - 1 and i == n - 1
                if last_beat and nxt_ch != ch:
                    step = [m for m in (nr - 2, nr - 1, nr + 2) if m % 12 in SCALE and 24 <= m <= 40]
                    m = step[0] if step else fifth
                else:
                    m = fifth if (bar + bi + i) % 2 == 0 else root + 12
                ba.put(base + i * st, st, [place_b(m)], MED, grid=GRID[div])

# ---------- drums ----------
K, SNR, HAT, OHAT, RIDE, CRASH, T1, T2, T3 = 36, 38, 42, 46, 51, 49, 48, 45, 41
DR = {}; DR_GRID = {}; PULSE = []
def dhit(p, gms, vel=MED):
    d = DR.setdefault(p, {})
    for g in gms: d[g] = max(d.get(g, 0), vel)
def pulse(bar, beat, gms, vel=MED):
    PULSE.append(dict(start=bs(bar) + beat * BEAT, length=BEAT, vel=vel, notes=[(k + 1, g, 'normal') for k, g in enumerate(sorted(gms))], no_tie=True, grid='straight'))
def kicks_bar(bar, vel=ACC):
    for beat, div, slot in sorted(KICKS.get(bar, ())): dhit(pos(bar, beat, div, slot), [K], vel)
def flush_drums():
    ps = sorted(DR); total = gpcore.cursor * 105
    kd = {}
    for e in rg.ev + ba.ev: kd.setdefault(e['start'], e.get('grid', 'straight'))
    for i, p in enumerate(ps):
        nxt = ps[i + 1] if i + 1 < len(ps) else total
        gms = sorted(DR[p]); g = DR_GRID.get(p) or kd.get(p, 'straight')
        dr.put(p, max(1, min(nxt - p, (p // BEAT + 1) * BEAT - p)), [(k + 1, gm, 'normal') for k, gm in enumerate(gms)], max(DR[p].values()), no_tie=True, grid=g)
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
def drum_bar(bar, kind, crash=False, fill=False):
    if fill: KICKS[bar] = set(x for x in KICKS.get(bar, ()) if x[0] != 3)
    kicks_bar(bar)
    ride = kind in ('chorus', 'solo')
    for beat in range(4):
        g = [RIDE if ride else HAT]
        if beat in (1, 3) and kind != 'noSnare': g.append(SNR)
        pulse(bar, beat, g, ACC if (beat in (1, 3) and kind != 'noSnare') else MED)
    if crash: dhit(bs(bar), [CRASH], ACC)
    if fill:
        for i, g in enumerate([SNR, T1, T1, T2, T3]):
            dhit(pos(bar, 3, 5, i), [g], ACC if i in (0, 3) else MED); DR_GRID[pos(bar, 3, 5, i)] = 'quint'

# ---------- melody helpers ----------
def mel(tb, bar, beat, div, slot, name, ln=1, vel=ACC, **kw):
    s, f = tb.pitch(N(name) if isinstance(name, str) else name, 0, 19)
    tb.put(pos(bar, beat, div, slot), ln * STEP[div], [(s, f, 'normal')], vel, grid=GRID[div], **kw)
MOTIF = ['E4', 'A4', 'C5', 'B4', 'A4']          # the kiln flicker: five sparks, one per quintuplet slot
def motif(tb, bar, beat=0, up=0, vel=ACC, **kw):
    for i, n in enumerate(MOTIF): mel(tb, bar, beat, 5, i, N(n) + up, 1, vel, **kw)
parts = []
def sing(bar, spec, text, vel=ACC):
    syl = [s for s in text.replace('-', ' ').split(' ') if s]
    assert len(syl) == len(spec), (len(syl), len(spec), text)
    for beat, div, slot, name, ln in spec:
        s, f = vo.pitch(N(name), 0, 14)
        vo.put(pos(bar, beat, div, slot), ln * STEP[div], [(s, f, 'normal')], vel, grid=GRID[div])
    parts.append(text)
def e8(pitches, positions, last_len):
    out = []
    for i, (p, e) in enumerate(zip(pitches, positions)):
        ln = (positions[i + 1] - e) if i + 1 < len(positions) else last_len
        out.append((e // 2, 2, e % 2, p, ln))
    return out
def q5(names): return [(0, 5, i, n, 1) for i, n in enumerate(names)]
VA = e8(['E4', 'E4', 'G4', 'G4', 'A4', 'C5', 'A4', 'G4', 'E4'], list(range(9)), 4)
VB = e8(['D4', 'E4', 'G4', 'A4', 'G4', 'E4'], [0, 1, 2, 4, 5, 6], 4)
VA2 = e8(['E4', 'G4', 'A4', 'C5', 'C5', 'A4', 'G4', 'E4', 'E4'], list(range(9)), 4)
VC = e8(['A4', 'C5', 'A4', 'C5', 'A4', 'G4'], [0, 1, 2, 4, 5, 6], 6)
HOOK = ['C4', 'E4', 'A4', 'G4', 'E4']
CL1 = q5(HOOK) + [(2, 2, 0, 'E4', 1), (2, 2, 1, 'G4', 1), (3, 2, 0, 'A4', 4)]
CL2 = q5(['E4', 'G4', 'A4', 'C5', 'A4']) + [(2, 2, 0, 'G4', 1), (2, 2, 1, 'E4', 1), (3, 2, 0, 'G4', 1), (3, 2, 1, 'E4', 3)]
CL3 = q5(HOOK) + [(2, 2, 0, 'E4', 1), (2, 2, 1, 'G4', 1), (3, 2, 0, 'C5', 4)]
CL4 = e8(['D4', 'F4', 'A4', 'G4', 'F4', 'A4', 'G4', 'E4'], list(range(8)), 6)
VERSE1_T = ['Tom-as keeps a fire in the last kiln', 'Ev-ry-one else left town', 'Glass-works shut, the whis-tle ne-ver blew', 'he will not let it die']
VERSE2_T = ['Each night he blew a sin-gle glass bell', 'and hung it on the wire', 'Wind came down the val-ley like a hand', 'and the whole dark street rang']
CHOR_T = ['Keep the kiln a-light, in the dark', 'Blow one more bell and let it ring out', 'Keep the kiln a-light, in the dark', 'one more light, then the town comes home']
CHOR3_T = ['Keep the kiln a-light, in the dark', 'Blow one more bell and let it ring out', 'Keep the kiln a-light, in the dark', 'the whole town comes back to the glow']
def verse_vocal(b0, texts):
    for k, (spec, t) in enumerate(zip([VA, VB, VA2, VC], texts)): sing(b0 + 2 * k, spec, t)
def chorus_vocal(b0, texts):
    for k, (spec, t) in enumerate(zip([CL1, CL2, CL3, CL4], texts)): sing(b0 + 2 * k, spec, t)

# ================= ARRANGEMENT =================
for bar in (1, 2):
    motif(cg, bar, 0, 0, MED, ring=True)
    mel(cg, bar, 2, 1, 0, 'E4', 1, GHO, ring=True)
for bar in (3, 4):
    motif(cg, bar, 0, 0, MED, ring=True)
    mel(cg, bar, 2, 1, 0, 'A4', 1, GHO, ring=True)
    for i, m in enumerate([28, 33, 36, 35, 33]):
        ba.put(pos(bar, 0, 5, i), 84, [place_b(m)], MED if i else ACC, grid='quint')
    ba.put(pos(bar, 2, 1, 0), BEAT, [place_b(33)], ACC, grid='straight')
    ba.put(pos(bar, 3, 1, 0), BEAT, [place_b(40)], MED, grid='straight') if bar == 4 else None
for bar in (1, 2, 3, 4):
    pulse(bar, 0, [RIDE], GHO)
    if bar >= 3: pulse(bar, 2, [RIDE], GHO)
    if bar == 4:
        for beat in (1, 3): pulse(bar, beat, [HAT, SNR], MED)

def verse_section(b0, second):
    for k in range(8):
        bar = b0 + k
        beats = VERSE_V if k % 4 == 3 else (VERSE_R2 if (second and k % 4 == 2) else VERSE_R)
        rbar(bar, beats); bass_follow(bar)
        drum_bar(bar, 'verse', crash=(k == 0), fill=(k == 7))
        if second and k % 2 == 1: mel(lg, bar, 3, 5, 0, 'E5', 1, MED, ring=True)
verse_section(V1, False); verse_section(V2, True)
verse_vocal(V1, VERSE1_T); verse_vocal(V2, VERSE2_T)
CHORUS_LEAD = {'Am': 'E5', 'F': 'C5', 'C': 'G4', 'G': 'B4', 'Dm': 'A4', 'Em': 'B4'}
def chorus_section(b0, final=False):
    for k in range(8):
        bar = b0 + k
        rbar(bar, CHORUS_V if k % 4 == 3 else CHORUS_R); bass_follow(bar)
        drum_bar(bar, 'chorus', crash=(k % 4 == 0), fill=(k == 7 and not final))
        if k % 2 == 0 or final: mel(lg, bar, 0, 1, 0, CHORUS_LEAD[H[bar]], 2, GHO + 32, ring=True)
chorus_section(C1); chorus_section(C2); chorus_section(CF, True)
chorus_vocal(C1, CHOR_T); chorus_vocal(C2, CHOR_T); chorus_vocal(CF, CHOR3_T)
for b0 in (C1, C2, CF):
    for k in (0, 4):
        [mel(cg, b0 + k, 0, 5, i, N(n) + 12, 1, GHO + 16, ring=True) for i, n in enumerate(HOOK)]

# ---- trade 37-48: bass leads (Schism-like), guitar answers, interlock, unison. Same riff in three chord colours
BASSRIFF = {   # (beat, slot, midi, len_slots); slot 'Q' = quarter. Riff: root b3 2nd | 5th(2) 4th b3 | Q root | root b3 4th
    'Am': [(0, 0, 33, 1), (0, 2, 36, 1), (0, 3, 35, 1), (1, 0, 40, 2), (1, 3, 38, 1), (1, 4, 36, 1), (2, 'Q', 33), (3, 0, 33, 1), (3, 2, 36, 1), (3, 3, 38, 1)],
    'G':  [(0, 0, 31, 1), (0, 2, 35, 1), (0, 3, 33, 1), (1, 0, 38, 2), (1, 3, 36, 1), (1, 4, 35, 1), (2, 'Q', 31), (3, 0, 31, 1), (3, 2, 35, 1), (3, 3, 36, 1)],
    'F':  [(0, 0, 29, 1), (0, 2, 33, 1), (0, 3, 31, 1), (1, 0, 36, 2), (1, 3, 33, 1), (1, 4, 31, 1), (2, 'Q', 29), (3, 0, 29, 1), (3, 2, 33, 1), (3, 3, 36, 1)],
}
def gplace(m):
    s, f = rg.pitch(m, 0, 12, prefer='low'); return (s, f, 'normal')
def bass_riff(bar, vel=ACC, beats=(0, 1, 2, 3), as_gtr=False):
    for it in BASSRIFF[H[bar]]:
        beat = it[0]
        if beat not in beats: continue
        if it[1] == 'Q':
            m = it[2]
            if as_gtr: rg.put(pos(bar, beat, 1, 0), BEAT, [gplace(m + 24)], ACC, ring=True, accent=True, grid='straight')
            else: ba.put(pos(bar, beat, 1, 0), BEAT, [place_b(m)], vel, grid='straight')
            kick_add(bar, beat, 1, 0); continue
        _, slot, m, ln = it
        if as_gtr: rg.put(pos(bar, beat, 5, slot), ln * 84, [gplace(m + 24)], ACC if slot == 0 else MED, grid='quint', palm=(ln == 1 and slot not in (0, 3)))
        else: ba.put(pos(bar, beat, 5, slot), ln * 84, [place_b(m)], vel if slot in (0, 3) else MED, grid='quint')
        kick_add(bar, beat, 5, slot)
for k in range(12):
    bar = TRADE + k; ch = H[bar]
    if k < 4:
        bass_riff(bar)
        for b in (0, 2): rg.put(pos(bar, b, 1, 0), BEAT, pw(ROOT[ch]), MED, palm=True, grid='straight')
        drum_bar(bar, 'noSnare', crash=(k == 0))
    elif k < 8:
        bass_riff(bar, as_gtr=True)
        r = bmidi(ROOT[ch])
        ba.put(pos(bar, 0, 1, 0), BEAT, [place_b(r)], ACC, grid='straight')
        ba.put(pos(bar, 2, 1, 0), BEAT, [place_b(r)], ACC, grid='straight')
        ba.put(pos(bar, 3, 5, 3), 84, [place_b(r + 7)], MED, grid='quint')
        drum_bar(bar, 'verse', crash=(k == 4))
    elif k < 10:
        bass_riff(bar, beats=(0, 2)); bass_riff(bar, as_gtr=True, beats=(1, 3))
        drum_bar(bar, 'verse')
    else:
        bass_riff(bar); bass_riff(bar, as_gtr=True)
        drum_bar(bar, 'verse', crash=(k == 10), fill=(k == 11))

# ---- bridge 49-56: space. quarter hits + one push, lead sings a slow quintuplet line, short spoken-feel vocal
BR_L = {
 0: [(0, 5, 0, 'C5', 1), (0, 5, 1, 'A4', 1), (0, 5, 2, 'F4', 1), (0, 5, 3, 'A4', 1), (0, 5, 4, 'C5', 1)],
 2: [(0, 5, 0, 'E5', 1), (0, 5, 1, 'C5', 1), (0, 5, 2, 'G4', 1), (0, 5, 3, 'C5', 1), (0, 5, 4, 'E5', 1)],
 4: [(0, 5, 0, 'D5', 1), (0, 5, 1, 'B4', 1), (0, 5, 2, 'G4', 1), (0, 5, 3, 'B4', 1), (0, 5, 4, 'D5', 1)],
 6: [(0, 5, 0, 'E5', 1), (0, 5, 1, 'C5', 1), (0, 5, 2, 'A4', 1), (0, 5, 3, 'C5', 1), (0, 5, 4, 'E5', 1), (2, 1, 0, 'A4', 2)],
}
for k in range(8):
    bar = BRIDGE + k
    rbar(bar, BRIDGE_G if k != 7 else [Q, R4, Q, Q]); bass_follow(bar)
    drum_bar(bar, 'solo', crash=(k % 4 == 0), fill=(k == 7))
    for beat, div, slot, n, ln in BR_L.get(k, []):
        mel(lg, bar, beat, div, slot, n, ln, MED + 16, ring=True)
BRL = [e8(['A4', 'A4', 'C5', 'A4', 'G4', 'F4'], [0, 1, 2, 4, 5, 6], 4),
       e8(['E4', 'E4', 'G4', 'E4', 'G4', 'C5', 'G4'], [0, 1, 2, 4, 5, 6, 8], 6),
       e8(['D4', 'G4', 'B4', 'G4', 'A4', 'G4'], [0, 1, 2, 4, 5, 6], 4),
       e8(['E4', 'E4', 'A4', 'C5', 'B4', 'A4', 'E4'], [0, 1, 2, 4, 5, 6, 8], 6)]
BRT = ['Grey light on the roof-tops', 'and a wire that starts to hum', 'ev-ery bell is shak-ing', 'and the sound comes down like rain']
for k in range(4): sing(BRIDGE + 2 * k, BRL[k], BRT[k], GHO + 40)

# ---- outro 65-68
for bar in (65, 66):
    motif(cg, bar, 0, 0, MED, ring=True)
    ba.put(pos(bar, 0, 1, 0), BEAT, [place_b(33)], ACC, grid='straight')
    ba.put(pos(bar, 2, 1, 0), BEAT, [place_b(33)], MED, grid='straight')
    rbar(bar, [F_, B, Q, A], vel=0.8)
    drum_bar(bar, 'verse', crash=(bar == 65))
motif(cg, 67, 0, 0, MED, ring=True)
rg.put(pos(67, 0, 1, 0), BEAT, pw(9), ACC, ring=True, accent=True, grid='straight'); kick_add(67, 0, 1, 0)
ba.put(pos(67, 0, 1, 0), 2 * BEAT, [place_b(33)], ACC, grid='straight')
for b in (0, 1, 2, 3): pulse(67, b, [RIDE], GHO)
kicks_bar(67)
rg.put(pos(68, 0, 1, 0), 4 * BEAT, pw(9), ACC, ring=True, accent=True, grid='straight')
ba.put(pos(68, 0, 1, 0), 4 * BEAT, [place_b(33)], ACC, grid='straight')
dhit(pos(68, 0, 1, 0), [K, CRASH], ACC)
cg.put(pos(68, 0, 1, 0), 4 * BEAT, [cg.pitch(N('E4'), 0, 12) + ('normal',)], MED, ring=True, grid='straight')
sing(65, q5(MOTIF), 'Keep the kiln a-light', GHO + 32)
flush_drums()

# ================= write =================
song = new_song('Last Kiln on Furnace Street', TEMPO, 'Composed for Mario Lucki')
def dedupe(tb):
    seen = {}; out = []
    for e in tb.ev:
        if e['start'] in seen: print('DUP', tb.name, e['start'] // 1680 + 1, e['start']); continue
        seen[e['start']] = 1; out.append(e)
    tb.ev = out
def track(name, tun, prog, ch, tb, perc=False):
    dedupe(tb); t = add_track(name, tun, prog, ch, percussion=perc); mrender(t, tb.ev); return t
track('Rhythm Guitar (drop C)', GTR, 30, 0, rg)
track('Lead Guitar (drop C)', GTR, 29, 1, lg)
track('Clean Guitar (drop C)', GTR, 27, 2, cg)
track('Bass (4-string drop C)', BASS, 34, 3, ba)
track('Voice', GTR, 53, 4, vo)
td = add_track('Drums', [0] * 6, 0, 9, percussion=True)
mrender(td, dr.ev); mrender(td, merged_pulse(), voice=1, append=False)
attach_lyrics(5, ' '.join(parts))
gp.write(gpcore.song, OUT)
secs = gpcore.dur_seconds(TEMPO)
print('wrote', OUT, NB, 'bars', '%d:%04.1f' % (secs // 60, secs % 60), SEC)
bc = []
for b in range(1, NB + 1):
    r, f = chord_root_fifth(H[b]); bc.append([[0, r, f, chord_pcs(H[b])]])
cfg = dict(scale=SCALE, bass_track=4, rhythm_tracks=[1], drum_track=6, vocal=True, strong_vel=111, doubling_pairs=[], bar_chords=bc, intended_outside=[])
json.dump(cfg, open(OUT.replace('.gp5', '_cfg.json'), 'w'))
