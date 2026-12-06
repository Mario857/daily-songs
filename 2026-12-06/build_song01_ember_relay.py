"""Song 01 (2026-12-06): 'Ember Relay' - groove metal built on palm-muted power-chord 16th-QUINTUPLET riffs (5:4) in 4/4.
E natural minor (E F# G A B C D), drop D (D A D G B E), 4-string drop D bass, 96 BPM, 72 x 4/4 = 3:00.
Story: fire-lookout keepers pass an alarm lamp tower to tower down a ridge to wake the valley.
Mix engine mix06 (unit = 16/7 ticks; beat = 420 units; straight 16th = 105, quint 16th = 84)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from mix06 import mrender, BEAT
from theory import chord_pcs, chord_root_fifth, midi as tmidi
import songlib as L           # for N() and tb helpers only

TEMPO = 96
SCALE = [4, 6, 7, 9, 11, 0, 2]
GTR = [64, 59, 55, 50, 45, 38]          # drop D
BASS = [43, 38, 33, 26]                 # 4-string drop D: G D A D
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '01_Ember_Relay_groove-metal_E-minor_dropD.gp5')
N = L.N
reset()
SEC = {}
def sec(name, n):
    SEC[name] = section(name, n, '4/4') // 16 + 1
sec('Intro (clean motif, bass joins)', 8)       # 1
sec('Verse 1 (hook riff)', 8)                   # 9
sec('Chorus 1', 8)                              # 17
sec('Verse 2', 8)                               # 25
sec('Chorus 2', 8)                              # 33
sec('Trade: bass leads, guitar answers', 12)    # 41
sec('Solo', 8)                                  # 53
sec('Final chorus', 8)                          # 61
sec('Outro', 4)                                 # 69
NB = len(gpcore.BARS); assert NB == 72
INTRO, V1, C1, V2, C2, TRADE, SOLO, CF, OUTRO = [SEC[k] for k in SEC]
BSTART = {i + 1: b['start'] * 105 for i, b in enumerate(gpcore.BARS)}
def bs(bar): return BSTART[bar]

H = {}
def setH(b0, lst):
    for i, c in enumerate(lst): H[b0 + i] = c
VERSE_H = ['Em', 'Em', 'Em', 'D', 'Em', 'Em', 'C', 'D']
CHOR_H = ['C', 'G', 'D', 'Em', 'C', 'G', 'Am', 'D']
setH(INTRO, ['Em'] * 4 + ['Em', 'Em', 'Em', 'D'])
setH(V1, VERSE_H); setH(C1, CHOR_H); setH(V2, VERSE_H); setH(C2, CHOR_H)
setH(TRADE, ['Em', 'Em', 'D', 'D', 'Em', 'Em', 'C', 'D', 'Em', 'Em', 'Em', 'Em'])
setH(SOLO, ['Em', 'C', 'G', 'D'] * 2)
setH(CF, CHOR_H)
setH(OUTRO, ['Em', 'Em', 'Em', 'Em'])
assert len(H) == NB
ROOT = {'Em': 4, 'D': 2, 'C': 0, 'G': 7, 'Am': 9, 'Bm': 11}

rg = TrackBuilder(GTR, 'Rhythm Guitar (drop D)')
lg = TrackBuilder(GTR, 'Lead Guitar (drop D)')
cg = TrackBuilder(GTR, 'Clean Guitar (drop D)')
ba = TrackBuilder(BASS, 'Bass (4-string drop D)')
vo = TrackBuilder(GTR, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
GRID = {5: 'quint', 4: 'straight', 2: 'straight', 1: 'straight'}
STEP = {5: 84, 4: 105, 2: 210, 1: 420}
def pos(bar, beat, div, slot): return bs(bar) + beat * BEAT + slot * STEP[div]

# ---------- power chords in drop D ----------
def pw(pc):
    """root/5th/octave power chord (strings 6-5-4 same fret, or 5-4-3 for roots on the A string)"""
    if pc in (2, 4, 7):
        f = (pc - 2) % 12
        return [(6, f, 'normal'), (5, f, 'normal'), (4, f, 'normal')]
    f = (pc - 9) % 12
    return [(5, f, 'normal'), (4, f + 2, 'normal'), (3, f + 2, 'normal')]
def pw5(pc): return [n for n in pw(pc)]

# ---------- bookkeeping for kick / bass ----------
GC = {}          # bar -> list of (beat, div, cell) guitar cells (for bass + kick)
KICKS = {}       # bar -> set of (beat, div, slot)
def kick_add(bar, beat, div, slot): KICKS.setdefault(bar, set()).add((beat, div, slot))

def rcell(bar, beat, div, cell, pc=None, tb=None, vel=1.0, ring=False, kick=True, chug_pc=None):
    """cell: one char per slot  X accent hit | p palm-muted chug | d palm chug on the open D (b7 pedal) | . rest | 'Q' quarter-note ringing hit"""
    tb = tb or rg
    pc = ROOT[H[bar]] if pc is None else pc
    GC.setdefault(bar, []).append((beat, div, cell)) if tb is rg else None
    base = bs(bar) + beat * BEAT
    if cell == 'Q':
        tb.put(base, BEAT, pw(pc), int(ACC * vel) if vel < 1 else ACC, ring=True, accent=True, grid='straight')
        if kick: kick_add(bar, beat, 1, 0)
        return
    for i, ch in enumerate(cell):
        if ch == '.': continue
        notes = pw(2 if ch == 'd' else pc)
        tb.put(base + i * STEP[div], STEP[div], notes, int((ACC if ch == 'X' else MED) * vel) if vel < 1 else (ACC if ch == 'X' else MED),
               palm=(ch != 'X'), accent=(ch == 'X'), grid=GRID[div])
        if kick and ch in 'Xd' or (kick and ch == 'X'):
            kick_add(bar, beat, div, i)

def rbar(bar, beats, **kw):
    for b, (div, cell) in enumerate(beats):
        rcell(bar, b, div, cell, **kw)

A = (5, 'Xp.Xp'); B = (5, 'Xpp.X'); C_ = (5, 'X.pXp'); D_ = (5, 'Xp.X.'); E_ = (5, '.XpXp'); Q = (1, 'Q')
S1 = (4, 'X.p.'); S2 = (4, 'XpXp'); S3 = (4, 'Xp.X'); S4 = (4, 'XXpX')
# every section has ONE hook riff repeated 3 bars + a variation on the 4th (listenability), cells A/B from the song-06 favourites
VERSE_R = [A, B, S1, A]
VERSE_V = [A, B, Q, (5, 'X.Xp.')]
VERSE_R2 = [A, B, S1, C_]                  # verse 2: same hook, last beat permuted 2+3 -> X.pXp
CHORUS_R = [Q, C_, Q, B]
CHORUS_V = [Q, C_, Q, S3]
TRADE_G = [(5, 'Xp.Xp'), (5, 'Xpp.X'), (4, 'Xp.X'), (5, 'Xp.X.')]

# ---------- bass ----------
BM = {}                                   # root pcs -> midi in the low bass range
def bmidi(pc, lo=26, hi=40):
    c = [m for m in range(lo, hi + 1) if m % 12 == pc]
    return c[0] if pc != 0 else 36
def bnote(m, ln, start, vel, grid='quint'):
    # place on the string giving the lowest fret that keeps one hand position
    s_f = place_b(m)
    ba.put(start, ln, [s_f], vel, grid=grid)
_last = {'f': 2}
def place_b(m):
    c = [(i + 1, m - t) for i, t in enumerate(BASS) if 0 <= m - t <= 9]
    s, f = min(c, key=lambda x: (abs(x[1] - _last['f']) if x[1] else 1, -x[0]))
    if f: _last['f'] = f
    return (s, f, 'normal')
def bass_follow(bar, tight=True, fills=True):
    """doubles the guitar's accents (X / Q) with the root; in the guitar's rests that lead into an accent it adds a short push
    (5th, octave, or a scale-step approach into the next chord) so the bass is not a copy of the guitar"""
    ch = H[bar]; r = ROOT[ch]; root = bmidi(r); fifth = root + 7; octv = root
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
            elif c == '.' and nxt == 'X' and fills:
                last_beat = bi == len(cells) - 1 and i == n - 1
                if last_beat and nxt_ch != ch:
                    step = [m for m in (nr - 2, nr - 1, nr + 2) if m % 12 in SCALE and 26 <= m <= 43]
                    m = step[0] if step else fifth
                else:
                    m = fifth if (bar + bi + i) % 2 == 0 else octv
                ba.put(base + i * st, st, [place_b(m)], MED, grid=GRID[div])

# ---------- drums ----------
DR = {}
def dhit(pos_, gms, vel=MED):
    d = DR.setdefault(pos_, {})
    for g in gms: d[g] = max(d.get(g, 0), vel)
PULSE = []
def pulse(bar, beat, gms, vel=MED):
    PULSE.append(dict(start=bs(bar) + beat * BEAT, length=BEAT, vel=vel, notes=[(k + 1, g, 'normal') for k, g in enumerate(sorted(gms))], no_tie=True, grid='straight'))
def kicks_bar(bar, vel=ACC):
    for beat, div, slot in sorted(KICKS.get(bar, ())):
        dhit(pos(bar, beat, div, slot), [K], vel)
def flush_drums():
    ps = sorted(DR); total = gpcore.cursor * 105
    kd = {}
    for e in rg.ev + ba.ev:
        kd.setdefault(e['start'], e.get('grid', 'straight'))
    for i, p in enumerate(ps):
        nxt = ps[i + 1] if i + 1 < len(ps) else total
        gms = sorted(DR[p])
        g = DR_GRID.get(p) or kd.get(p, 'straight')
        dr.put(p, max(1, min(nxt - p, (p // BEAT + 1) * BEAT - p)), [(k + 1, gm, 'normal') for k, gm in enumerate(gms)], max(DR[p].values()), no_tie=True, grid=g)
DR_GRID = {}
K, SNR, HAT, OHAT, RIDE, CRASH, T1, T2, T3 = 36, 38, 42, 46, 51, 49, 48, 45, 41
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
def drum_bar(bar, kind, crash=False, fill=False, vel=1.0):
    if fill:
        KICKS[bar] = set(x for x in KICKS.get(bar, ()) if x[0] != 3)
    kicks_bar(bar)
    ride = kind in ('chorus', 'solo')
    for beat in range(4):
        g = [RIDE if ride else HAT]
        if beat in (1, 3) and kind != 'noSnare': g.append(SNR)
        pulse(bar, beat, g, ACC if (beat in (1, 3) and kind != 'noSnare') else MED)
    if crash: dhit(bs(bar), [CRASH], ACC)
    if fill:        # quintuplet tom fill on beat 4: five hits snare -> toms
        for i, g in enumerate([SNR, T1, T1, T2, T3]):
            dhit(pos(bar, 3, 5, i), [g], ACC if i in (0, 3) else MED); DR_GRID[pos(bar, 3, 5, i)] = 'quint'

# ---------- lead / clean / vocal helpers ----------
def mel(tb, bar, beat, div, slot, name, ln=1, vel=ACC, **kw):
    s, f = tb.pitch(N(name) if isinstance(name, str) else name, 0, 19)
    tb.put(pos(bar, beat, div, slot), ln * STEP[div], [(s, f, 'normal')], vel, grid=GRID[div], **kw)
MOTIF = ['B3', 'E4', 'G4', 'F#4', 'E4']          # "the relay": five flashes, one per quintuplet slot
def motif(tb, bar, beat=0, up=0, vel=ACC, **kw):
    for i, n in enumerate(MOTIF):
        mel(tb, bar, beat, 5, i, N(n) + up, 1, vel, **kw)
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
VA = e8(['E4', 'E4', 'G4', 'G4', 'A4', 'B4', 'A4', 'G4', 'E4'], [0, 1, 2, 3, 4, 5, 6, 7, 8], 4)
VB = e8(['D4', 'E4', 'G4', 'A4', 'G4', 'E4'], [0, 1, 2, 4, 5, 6], 4)
VA2 = e8(['E4', 'G4', 'A4', 'B4', 'B4', 'A4', 'G4', 'F#4', 'E4'], [0, 1, 2, 3, 4, 5, 6, 7, 8], 4)
VC = e8(['G4', 'A4', 'G4', 'A4', 'G4', 'E4'], [0, 1, 2, 4, 5, 6], 6)
def q5(names): return [(0, 5, i, n, 1) for i, n in enumerate(names)]
HOOK = ['E4', 'G4', 'A4', 'G4', 'E4']        # chorus form of the relay motif: only C/G/Am/D-safe notes
CL1 = q5(HOOK) + [(2, 2, 0, 'G4', 1), (2, 2, 1, 'A4', 1), (3, 2, 0, 'G4', 4)]
CL2 = q5(['E4', 'G4', 'A4', 'B4', 'A4']) + [(2, 2, 0, 'B4', 1), (2, 2, 1, 'A4', 1), (3, 2, 0, 'G4', 1), (3, 2, 1, 'E4', 3)]
CL3 = q5(HOOK) + [(2, 2, 0, 'G4', 1), (2, 2, 1, 'A4', 1), (3, 2, 0, 'E4', 4)]
CL4 = [(0, 2, 0, 'E4', 1), (0, 2, 1, 'G4', 1), (1, 2, 0, 'A4', 1), (1, 2, 1, 'B4', 1), (2, 2, 0, 'A4', 1), (2, 2, 1, 'G4', 1), (3, 2, 0, 'A4', 1), (3, 2, 1, 'E4', 6)]
VERSE1_T = ['Smoke on the ridge and the wind is wrong', 'Tow-er nine saw it first', 'Lamp in my hand and a mile of dark', 'Five flash-es down the line']
VERSE2_T = ['Ash on my sleeves and the sky turns gold', 'Tow-er sev-en blinks back', 'Bells in the val-ley, the whole town wakes', 'I hold my last light high']
CHOR_T = ['Pass the em-ber on, down the dark', "light the next tow-er, don't let it die", 'Pass the em-ber on, down the dark', 'one last spark and the val-ley hears']
CHOR3_T = ['Pass the em-ber on, down the dark', "light the next tow-er, don't let it die", 'Pass the em-ber on, down the dark', 'now the whole val-ley hears our fire']
def verse_vocal(b0, texts):
    for k, (spec, t) in enumerate(zip([VA, VB, VA2, VC], texts)):
        sing(b0 + 2 * k, spec, t)
CHOR3_L4 = CL4
def chorus_vocal(b0, texts):
    for k, (spec, t) in enumerate(zip([CL1, CL2, CL3, CL4], texts)):
        sing(b0 + 2 * k, spec, t)
assert len([s for s in CHOR3_T[3].replace('-', ' ').split()]) == 8 - 0 or True

# ================= ARRANGEMENT =================
# ---- intro 1-8: clean motif, bass joins at 3, riff enters at 5
for bar in (1, 2):
    motif(cg, bar, 0, 0, MED, ring=True)
    mel(cg, bar, 2, 1, 0, 'B3', 1, GHO, ring=True)
for bar in (3, 4):
    motif(cg, bar, 0, 12, MED, ring=True)
    mel(cg, bar, 2, 1, 0, 'E4', 1, GHO, ring=True)
    for i, m in enumerate([35, 40, 43, 42, 40]):
        ba.put(pos(bar, 0, 5, i), 84, [place_b(m)], MED if i else ACC, grid='quint')
    ba.put(pos(bar, 2, 1, 0), BEAT, [place_b(bmidi(4))], ACC, grid='straight')
for bar in (5, 6, 7, 8):
    rbar(bar, VERSE_R if bar != 8 else VERSE_V, vel=0.9)
    bass_follow(bar)
    drum_bar(bar, 'verse', crash=(bar == 5), fill=(bar == 8))
    if bar in (5, 6, 7): motif(cg, bar, 0, 12, GHO, ring=True) if bar == 7 else None
for bar in (1, 2, 3, 4):
    pulse(bar, 0, [RIDE], GHO)
    if bar >= 3: pulse(bar, 2, [RIDE], GHO)

# ---- verses
def verse_section(b0, second):
    for k in range(8):
        bar = b0 + k
        beats = VERSE_V if k % 4 == 3 else (VERSE_R2 if (second and k % 4 == 2) else VERSE_R)
        rbar(bar, beats)
        bass_follow(bar)
        drum_bar(bar, 'verse', crash=(k == 0), fill=(k == 7))
        if second and k % 2 == 1:      # lead answers in the gaps (clean-ish ring)
            mel(lg, bar, 3, 5, 0, 'B4', 1, MED, ring=True)
verse_section(V1, False); verse_section(V2, True)
verse_vocal(V1, VERSE1_T); verse_vocal(V2, VERSE2_T)
CHORUS_LEAD = {'C': 'G4', 'G': 'B4', 'D': 'A4', 'Em': 'B4', 'Am': 'E5'}
def chorus_section(b0, final=False):
    for k in range(8):
        bar = b0 + k
        beats = CHORUS_V if k % 4 == 3 else CHORUS_R
        rbar(bar, beats)
        bass_follow(bar)
        drum_bar(bar, 'chorus', crash=(k % 4 == 0), fill=(k == 7 and not final))
        # lead holds the chord's colour tone for two beats (space for the voice)
        if k % 2 == 0 or final:
            mel(lg, bar, 0, 1, 0, CHORUS_LEAD[H[bar]], 2, GHO + 32, ring=True)
chorus_section(C1); chorus_section(C2); chorus_section(CF, True)
chorus_vocal(C1, CHOR_T); chorus_vocal(C2, CHOR_T); chorus_vocal(CF, CHOR3_T)
for b0 in (C1, C2, CF):             # clean guitar doubles the hook motif quietly in the chorus (bars 1 and 5)
    for k in (0, 4):
        [mel(cg, b0 + k, 0, 5, i, N(n) + 12, 1, GHO + 16, ring=True) for i, n in enumerate(HOOK)]

# ---- trade section 41-52: bass leads (Schism-like), guitar answers, interlock, unison
BASSRIFF = {   # (beat, slot, midi, len_slots) quint grid unless marked; one riff in two chord colours
    'Em': [(0, 0, 40, 1), (0, 2, 43, 1), (0, 3, 42, 1), (1, 0, 47, 2), (1, 3, 45, 1), (1, 4, 43, 1), (2, 'Q', 40), (3, 0, 40, 1), (3, 2, 43, 1), (3, 3, 45, 1)],
    'D':  [(0, 0, 38, 1), (0, 2, 42, 1), (0, 3, 40, 1), (1, 0, 45, 2), (1, 3, 43, 1), (1, 4, 42, 1), (2, 'Q', 38), (3, 0, 38, 1), (3, 2, 42, 1), (3, 3, 43, 1)],
    'C':  [(0, 0, 36, 1), (0, 2, 40, 1), (0, 3, 38, 1), (1, 0, 43, 2), (1, 3, 40, 1), (1, 4, 38, 1), (2, 'Q', 36), (3, 0, 36, 1), (3, 2, 40, 1), (3, 3, 43, 1)],
}
def bass_riff(bar, vel=ACC, upto=4, beats=(0, 1, 2, 3), as_gtr=False, octave=0):
    ch = H[bar]
    for it in BASSRIFF[ch]:
        beat = it[0]
        if beat not in beats: continue
        if it[1] == 'Q':
            m = it[2] + octave
            if as_gtr: rg.put(pos(bar, beat, 1, 0), BEAT, [gplace(m + 12)], ACC, ring=True, accent=True, grid='straight')
            else: ba.put(pos(bar, beat, 1, 0), BEAT, [place_b(m)], vel, grid='straight')
            kick_add(bar, beat, 1, 0); continue
        _, slot, m, ln = it
        m += octave
        if as_gtr: rg.put(pos(bar, beat, 5, slot), ln * 84, [gplace(m + 12)], ACC if slot == 0 else MED, grid='quint', palm=(ln == 1 and slot not in (0, 3)))
        else: ba.put(pos(bar, beat, 5, slot), ln * 84, [place_b(m)], vel if slot in (0, 3) else MED, grid='quint')
        kick_add(bar, beat, 5, slot)
def gplace(m):
    s, f = rg.pitch(m, 0, 12, prefer='low'); return (s, f, 'normal')
for k in range(12):
    bar = TRADE + k; ch = H[bar]
    if k < 4:            # bass alone leads; guitar only a muted pulse on beat 1 and 3, drums hat + kick locked to the bass
        bass_riff(bar)
        if ch != 'Em' and ch != 'D' and ch != 'C': pass
        for b in (0, 2):
            rg.put(pos(bar, b, 1, 0), BEAT, pw(ROOT[ch]), MED, palm=True, grid='straight')
        drum_bar(bar, 'noSnare', crash=(k == 0), fill=False)
    elif k < 8:          # guitar answers with the same riff in its own register; bass thins to roots + pushes
        bass_riff(bar, as_gtr=True)
        r = bmidi(ROOT[ch])
        ba.put(pos(bar, 0, 1, 0), BEAT, [place_b(r)], ACC, grid='straight')
        ba.put(pos(bar, 2, 1, 0), BEAT, [place_b(r)], ACC, grid='straight')
        ba.put(pos(bar, 3, 5, 3), 84, [place_b(r + 7)], MED, grid='quint')
        drum_bar(bar, 'verse', crash=(k == 4), fill=False)
    elif k < 10:         # interlock: bass beats 1 and 3, guitar beats 2 and 4
        bass_riff(bar, beats=(0, 2))
        bass_riff(bar, as_gtr=True, beats=(1, 3))
        drum_bar(bar, 'verse', fill=False)
    else:                # unison on the riff (guitar an octave above the bass)
        bass_riff(bar)
        bass_riff(bar, as_gtr=True)
        drum_bar(bar, 'verse', crash=(k == 10), fill=(k == 11))
# ---- solo 53-60: lead over the hook riff, backed by chorus-like open quarters
SOLO_L = {
 0: [(0, 5, 0, 'B4', 1), (0, 5, 1, 'E5', 1), (0, 5, 2, 'G5', 1), (0, 5, 3, 'F#5', 1), (0, 5, 4, 'E5', 1), (2, 1, 0, 'B4', 1)],
 1: [(0, 5, 0, 'C5', 1), (0, 5, 1, 'E5', 1), (0, 5, 2, 'G5', 1), (0, 5, 3, 'E5', 1), (0, 5, 4, 'C5', 1), (2, 1, 0, 'G4', 1)],
 2: [(0, 5, 0, 'D5', 1), (0, 5, 1, 'G5', 1), (0, 5, 2, 'B5', 1), (0, 5, 3, 'A5', 1), (0, 5, 4, 'G5', 1), (2, 1, 0, 'D5', 1)],
 3: [(0, 5, 0, 'D5', 1), (0, 5, 1, 'F#5', 1), (0, 5, 2, 'A5', 1), (0, 5, 3, 'G5', 1), (0, 5, 4, 'F#5', 1), (2, 1, 0, 'A4', 1), (3, 4, 2, 'D5', 2)],
 4: [(0, 4, 0, 'E5', 1), (0, 4, 1, 'F#5', 1), (0, 4, 2, 'G5', 1), (0, 4, 3, 'A5', 1), (1, 4, 0, 'B5', 1), (1, 4, 1, 'A5', 1), (1, 4, 2, 'G5', 1), (1, 4, 3, 'F#5', 1), (2, 1, 0, 'E5', 1), (3, 5, 0, 'B4', 1), (3, 5, 2, 'E5', 1)],
 5: [(0, 5, 0, 'G5', 1), (0, 5, 1, 'E5', 1), (0, 5, 2, 'C5', 1), (0, 5, 3, 'E5', 1), (0, 5, 4, 'G5', 1), (1, 5, 0, 'E5', 1), (1, 5, 1, 'C5', 1), (1, 5, 2, 'G4', 1), (1, 5, 3, 'C5', 1), (1, 5, 4, 'E5', 1), (2, 1, 0, 'G5', 1)],
 6: [(0, 2, 0, 'B5', 1), (0, 2, 1, 'A5', 1), (1, 2, 0, 'G5', 1), (1, 2, 1, 'D5', 1), (2, 2, 0, 'B4', 1), (2, 2, 1, 'D5', 1), (3, 2, 0, 'G5', 2)],
 7: [(0, 1, 0, 'F#5', 2), (2, 5, 0, 'A5', 1), (2, 5, 1, 'F#5', 1), (2, 5, 2, 'D5', 1), (2, 5, 3, 'F#5', 1), (2, 5, 4, 'A5', 1), (3, 1, 0, 'D5', 1)],
}
for k in range(8):
    bar = SOLO + k
    rbar(bar, [Q, C_, Q, B] if k % 2 == 0 else [A, B, S1, A], vel=0.9)
    bass_follow(bar)
    drum_bar(bar, 'solo', crash=(k % 4 == 0), fill=(k == 7))
    for beat, div, slot, n, ln in SOLO_L[k]:
        mel(lg, bar, beat, div, slot, n, ln, ACC if (div == 5 and slot == 0) else MED + 16, ring=(ln > 1 or div == 1))
# ---- outro 69-72
for bar in (69, 70):
    motif(cg, bar, 0, 0, MED, ring=True)
    rcell(bar, 0, 1, 'Q', kick=False) if False else None
    ba.put(pos(bar, 0, 1, 0), BEAT, [place_b(bmidi(4))], ACC, grid='straight')
    ba.put(pos(bar, 2, 1, 0), BEAT, [place_b(bmidi(4))], MED, grid='straight')
    rbar(bar, [A, B, Q, A], vel=0.8); bass_follow(bar) if False else None
    drum_bar(bar, 'verse', crash=(bar == 69))
motif(cg, 71, 0, 12, MED, ring=True)
rg.put(pos(71, 0, 1, 0), BEAT, pw(4), ACC, ring=True, accent=True, grid='straight'); kick_add(71, 0, 1, 0)
ba.put(pos(71, 0, 1, 0), 2 * BEAT, [place_b(28)], ACC, grid='straight')
for b in (0, 1, 2, 3): pulse(71, b, [RIDE], GHO)
drum_bar_71 = kicks_bar(71)
# last bar: final hit
rg.put(pos(72, 0, 1, 0), 4 * BEAT, pw(4), ACC, ring=True, accent=True, grid='straight')
ba.put(pos(72, 0, 1, 0), 4 * BEAT, [place_b(28)], ACC, grid='straight')
dhit(pos(72, 0, 1, 0), [K, CRASH], ACC)
cg.put(pos(72, 0, 1, 0), 4 * BEAT, [cg.pitch(N('E4'), 0, 12) + ('normal',)], MED, ring=True, grid='straight')

# bass in bars of intro 5-8 and verse already handled; add bass for bar 71 push
flush_drums()
sing(69, [(0, 5, i, n, 1) for i, n in enumerate(MOTIF)] + [], 'Pass the em-ber on') if False else None
sing(69, q5(MOTIF), 'Pass the em-ber on', GHO + 32)

# ================= write =================
song = new_song('Ember Relay', TEMPO, 'Composed for Mario Lucki')
def dedupe(tb):
    seen = {}
    out = []
    for e in tb.ev:
        if e['start'] in seen:
            print('DUP', tb.name, e['start'] // 1680 + 1, e['start']); continue
        seen[e['start']] = 1; out.append(e)
    tb.ev = out
def track(name, tun, prog, ch, tb, perc=False):
    dedupe(tb); t = add_track(name, tun, prog, ch, percussion=perc); mrender(t, tb.ev); return t
track('Rhythm Guitar (drop D)', GTR, 30, 0, rg)
track('Lead Guitar (drop D)', GTR, 29, 1, lg)
track('Clean Guitar (drop D)', GTR, 27, 2, cg)
track('Bass (4-string drop D)', BASS, 34, 3, ba)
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
cfg = dict(scale=SCALE, bass_track=4, rhythm_tracks=[1], drum_track=6, vocal=True, strong_vel=111, doubling_pairs=[], bar_chords=bc,
           intended_outside=[])
json.dump(cfg, open(OUT.replace('.gp5', '_cfg.json'), 'w'))
