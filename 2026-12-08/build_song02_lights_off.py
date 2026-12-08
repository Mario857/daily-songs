"""Song 02 (2026-12-08): 'Leave the Lights Off' - pop rock storytelling song with a quarter-note-triplet hook.
F major (F G A Bb C D E), 116 BPM, 4/4, 88 bars = 3:02.1.
Acoustic in OPEN D (D A D F# A D) with capo 3 (open D shapes sound in F); electric, bass in standard.
Story: a Tuesday blackout darkens a whole apartment block; neighbours who never spoke come out with candles,
someone brings a guitar to the roof, they sing, and when the street lights flicker back nobody wants to go inside.
Engine mix06 (beat = 420 units; straight 16th = 105; triplet 8th = 140, quarter triplet = 280, half triplet = 560)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from mix06 import BEAT
from day08kit import N, Hand, Drums, Voice, write

TEMPO = 116
SCALE = [5, 7, 9, 10, 0, 2, 4]
OPEN_D = [62, 57, 54, 50, 45, 38]      # high to low; capo 3 -> sounds F C F A C F
CAPO = 3
STD = [64, 59, 55, 50, 45, 40]
BASS = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '02_Leave_the_Lights_Off_pop-rock_F-major_openD-capo3.gp5')
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro', 4)                               # 1
sec('Verse 1 (the block goes dark)', 8)       # 5
sec('Pre-chorus 1', 4)                        # 13
sec('Chorus 1 (quarter-triplet hook)', 8)     # 17
sec('Verse 2 (the roof)', 8)                  # 25
sec('Pre-chorus 2', 4)                        # 33
sec('Chorus 2', 8)                            # 37
sec('Bridge (half-note triplets: the clock stops)', 8)   # 45
sec('Instrumental (hook on guitar)', 8)       # 53
sec('Pre-chorus 3 (stop-time, lights flicker)', 4)       # 61
sec('Final chorus x2', 16)                    # 65
sec('Outro', 8)                               # 81
NB = len(gpcore.BARS); assert NB == 88
INTRO, V1, P1, C1, V2, P2, C2, BR, INS, P3, CF, OUTRO = SEC.values()
def bs(bar): return gpcore.BARS[bar - 1]['start'] * 105
def p16(bar, slot): return bs(bar) + slot * 105
def qt(bar, beat, k): return bs(bar) + beat * BEAT + k * 280      # quarter-note triplet k (0..2) from beat
def ht(bar, k): return bs(bar) + k * 560                           # half-note triplet k (0..2) of the bar

# ---------------- harmony (slot offsets in sixteenths); chorus changes arrive an eighth early (RRG L12) ----------------
H = {}
def plain(b0, lst):
    for i, c in enumerate(lst): H[b0 + i] = [(0, c)]
def pushed(b0, lst, last_push=None):
    for i, c in enumerate(lst):
        nxt = lst[i + 1] if i + 1 < len(lst) else last_push
        H[b0 + i] = [(0, c)] + ([(14, nxt)] if nxt and nxt != c and i % 2 == 0 else [])   # pushes only into the stab bars
VERSE_H = ['F', 'Am', 'Bb', 'F', 'Dm', 'C', 'Bb', 'C']
PRE_H = ['Gm', 'Am', 'Bb', 'C']
CHOR_H = ['F', 'C', 'Dm', 'Bb', 'F', 'C', 'Bb', 'C']
plain(INTRO, ['F', 'C', 'Dm', 'Bb']); plain(V1, VERSE_H); plain(P1, PRE_H); pushed(C1, CHOR_H)
plain(V2, VERSE_H); plain(P2, PRE_H); pushed(C2, CHOR_H)
plain(BR, ['Dm', 'Bb', 'F', 'C', 'Dm', 'Bb', 'Gm', 'C'])
pushed(INS, CHOR_H); plain(P3, PRE_H)
pushed(CF, CHOR_H + ['F', 'C', 'Dm', 'Bb', 'F', 'C', 'Bb', 'F'])
plain(OUTRO, ['F', 'C', 'Dm', 'Bb', 'F', 'C', 'Bb', 'F'])
assert len(H) == NB
def chord_at(bar, slot):
    cur = H[bar][0][1]
    for s_, c in H[bar]:
        if s_ <= slot: cur = c
    return cur
ROOT = {'F': 5, 'C': 0, 'Dm': 2, 'Bb': 10, 'Gm': 7, 'Am': 9}
FIFTH = {k: (v + 7) % 12 for k, v in ROOT.items()}

ac = TrackBuilder(OPEN_D, 'Acoustic Guitar (open D, capo 3)')
eg = TrackBuilder(STD, 'Electric Guitar')
ep = TrackBuilder(STD, 'Electric Piano')
ba = TrackBuilder(BASS, 'Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 3); eh = Hand(eg, 0, 15, 5); ph = Hand(ep, 0, 20, 5)
V = Voice(vo, Hand(vo, 0, 14, 5))

# acoustic shapes (high string first, frets relative to the capo); open D shapes -> sounding chord
AC = {'F': [0, 0, 0, 0, 0, 0],            # D shape (all open)
      'C': [2, 4, 3, 2, 0, 'x'],          # A shape
      'Dm': [0, 2, 0, 0, 2, 0],           # Bm/D shape
      'Bb': [5, 5, 5, 5, 5, 5],           # G barre
      'Gm': [2, 2, 1, 2, 2, 'x'],         # Em shape
      'Am': [4, 4, 3, 4, 4, 4]}           # F#m shape
VEL = {'X': ACC, 'x': MED, 'g': GHO}
def strum(bar, pat, vel_scale=1.0, label=True):
    """one char per sixteenth: X accent, x medium, g ghost (top 3 strings), '-' hold, '.' rest; chord from H"""
    s0 = p16(bar, 0)
    for i, c in enumerate(pat):
        if c in '-.': continue
        j = i + 1
        while j < len(pat) and pat[j] == '-': j += 1
        ln = j - i
        if j == len(pat) and bar < NB and H[bar + 1][0][0] == 0 and i >= 12:
            # a strum on the last beat that anticipates the next chord rings over the barline (tie)
            k = 0
            nxt = PAT_NEXT.get(bar + 1, '')
            while k < len(nxt) and nxt[k] == '-': k += 1
            ln += k
        chd = chord_at(bar, i)
        notes = ac.shape(AC[chd])
        if c == 'g': notes = sorted(notes)[:3]
        kw = dict(grid='straight', ring=True, accent=(c == 'X'))
        if label and (i == 0 or any(s_ == i for s_, _ in H[bar])): kw['text'] = chd
        ac.put(s0 + i * 105, ln * 105, notes, int(VEL[c] * vel_scale), **kw)
PAT_NEXT = {}
VERSE_S = 'X---x-g---g-x-g-'          # D . D U . U D U (RRG L9 alternate strumming, ghosted upstrokes)
CHOR_S1 = 'X-g-x-gxX-g-x-X-'          # 16th strum, accent on the '&' of 4 = the early chord change
CHOR_S2 = '--g-x-gxX-g-x-g-'          # the next bar does not re-strike beat 1 (the push rings over); no push out of a stab bar
PRE_S = 'x-x-x-x-x-x-x-x-'            # straight eighths for the crescendo (RRG L15)

PW = {'F': [(6, 1), (5, 3), (4, 3)], 'G': [(6, 3), (5, 5), (4, 5)], 'A': [(6, 5), (5, 7), (4, 7)],
      'Bb': [(5, 1), (4, 3), (3, 3)], 'C': [(5, 3), (4, 5), (3, 5)], 'D': [(5, 5), (4, 7), (3, 7)]}
PWC = {'F': 'F', 'C': 'C', 'Dm': 'D', 'Bb': 'Bb', 'Gm': 'G', 'Am': 'A'}
def pw(c, top=3): return [(s, f, 'normal') for s, f in PW[PWC[c]][:top]]
def bmidi(c, lo=28, hi=40): return [m for m in range(lo, hi + 1) if m % 12 == ROOT[c]][0]

K_, SNR, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3 = 36, 38, 37, 42, 46, 51, 49, 48, 45, 41
DR = Drums(BEAT)
def dpat(bar, rows, grid='straight'):
    for gm, pat in rows.items():
        for i, c in enumerate(pat):
            if c in '.-': continue
            DR.hit(p16(bar, i), gm, VEL.get(c, MED), grid)

# ---------------- theme: the hook (quarter-note triplets, Slow Triplets sheet) ----------------
def hook_spec(bar, tail_notes=('G4', 'G4', 'E4', 'G4', 'A4', 'G4')):
    sp = [(qt(bar, 0, 0), 280, 'C5', 'trip'), (qt(bar, 0, 1), 280, 'A4', 'trip'), (qt(bar, 0, 2), 280, 'F4', 'trip'),
          (p16(bar, 8), 840 - 210, 'A4', 'straight')]
    for k, n in enumerate(tail_notes):
        e = [0, 1, 2, 3, 4, 6][k]
        sp.append((p16(bar + 1, e * 2), (6 if k == 5 else 1) * 210, n, 'straight'))
    return sp
def e8(bar, pitches, positions, last_len, start8=0):
    out = []
    for i, (p, e) in enumerate(zip(pitches, positions)):
        ln = (positions[i + 1] - e) if i + 1 < len(positions) else last_len
        out.append((bs(bar) + (e + start8) * 210, ln * 210, p, 'straight'))
    return out
P8 = [0, 1, 2, 3, 4, 5, 6, 8]; P9 = [0, 1, 2, 3, 4, 5, 6, 7, 8]
HOOK = 'Leave the lights off, just a lit-tle long-er'
def verse_vocal(b0, T):
    V.sing(e8(b0, ['F4', 'F4', 'G4', 'A4', 'A4', 'G4', 'F4', 'E4'], P8, 6), T[0])
    V.sing(e8(b0 + 2, ['D4', 'D4', 'F4', 'G4', 'F4', 'D4', 'C4', 'C4'], P8, 6), T[1])
    V.sing(e8(b0 + 4, ['A4', 'A4', 'A4', 'C5', 'A4', 'G4', 'F4', 'D4', 'E4'], P9, 6), T[2])
    V.sing(e8(b0 + 6, ['F4', 'F4', 'G4', 'F4', 'D4', 'F4', 'G4', 'G4'], P8, 6), T[3])
def pre_vocal(b0, T):
    V.sing(e8(b0, ['D4', 'G4', 'Bb4', 'G4', 'D4', 'A4', 'C5'], [0, 2, 4, 5, 6, 8, 10], 6), T[0])
    V.sing(e8(b0 + 2, ['D4', 'F4', 'F4', 'G4', 'F4', 'Bb4', 'C5', 'C5', 'E5'], [0, 1, 2, 4, 5, 6, 8, 9, 10], 6), T[1])
def chorus_vocal(b0, line2, line4, l4notes=('D4', 'F4', 'G4', 'Bb4', 'G4', 'E4')):
    V.sing(hook_spec(b0), HOOK)
    V.sing(e8(b0 + 2, ['A4', 'A4', 'A4', 'C5', 'A4', 'G4', 'F4'], [0, 1, 2, 4, 5, 6, 8], 8), line2)
    V.sing(hook_spec(b0 + 4), HOOK)
    V.sing(e8(b0 + 6, list(l4notes), [0, 1, 2, 4, 5, 8], 8), line4)

# ================= ARRANGEMENT =================
# chorus strum plan (needed before strumming for the tied pushes)
for b0 in (C1, C2, INS, CF, CF + 8):
    for k in range(8): PAT_NEXT[b0 + k] = CHOR_S1 if k % 2 == 0 else CHOR_S2

# intro 1-4: acoustic chorus strum, EP states the hook; drums enter bar 3 with a side-stick
for k in range(4):
    bar = INTRO + k
    strum(bar, 'X-g-x-gxX-g-x-g-' if k < 3 else 'X-g-x-gxX-x-X-X-')
    if k < 3: dpat(bar, {SS: '....x.......x...', HAT: 'x.x.x.x.x.x.x.x.' if k else '................', K_: 'x.........x.....' if k else '................'})
    else: dpat(bar, {SNR: '........x.x.X.XX', K_: 'x.....x.........', CRASH: '................'})
for n, (sp) in enumerate([[('C5', 0), ('A4', 1), ('F4', 2)], [('A4', 0), ('F4', 1), ('D4', 2)]]):
    for b in (INTRO + 2 * n,):
        for nm, k in sp: ep.put(qt(b, 0, k), 280, [ph(nm)], MED, grid='trip')
        ep.put(p16(b, 8), 8 * 105, [ph('A4')], MED, grid='straight')
        ep.put(p16(b + 1, 0), 16 * 105, [ph('E4' if n == 0 else 'D4')], GHO + 16, grid='straight')
for k in range(4):
    bar = INTRO + k
    if k >= 2: ba.put(p16(bar, 0), 6 * 105, [bh(bmidi(H[bar][0][1]))], MED, grid='straight'); ba.put(p16(bar, 6), 2 * 105, [bh(bmidi(H[bar][0][1]) + 7)], GHO + 16, grid='straight')

def verse_band(b0, second):
    for k in range(8):
        bar = b0 + k; c = H[bar][0][1]; r = bmidi(c)
        strum(bar, VERSE_S, 0.9)
        # bass: long-short (1 . . & 3 . . &), the '&' notes push into the next beat
        nxt = H[bar + 1][0][1]
        ba.put(p16(bar, 0), 6 * 105, [bh(r)], ACC, grid='straight')
        ba.put(p16(bar, 6), 2 * 105, [bh(r + 7 if r + 7 <= 40 else r - 5)], MED, grid='straight')
        ba.put(p16(bar, 8), 6 * 105, [bh(r)], ACC, grid='straight')
        tgt = bmidi(nxt)
        appr = [m for m in (tgt - 1, tgt + 1, tgt - 2, tgt + 2) if m % 12 in SCALE and 28 <= m <= 43]
        ba.put(p16(bar, 14), 2 * 105, [bh(appr[0] if (nxt != c and appr) else r)], MED, grid='straight')
        rows = {HAT: 'x.x.x.x.x.x.x.x.', SNR: '....X.......X...', K_: 'X.....x.X.......'}
        if k == 7: rows[SNR] = '....X.......X.xx'
        if k == 0: rows[CRASH] = 'X...............'
        dpat(bar, rows)
        if second or k >= 4:   # electric: palm-muted eighths, ghosted, from the second half of verse 1
            for i in range(8):
                eg.put(p16(bar, 2 * i), 210, pw(c, 2), MED if i % 4 == 0 else GHO, palm=True, grid='straight')
        if second and k % 2 == 1:   # EP answers the vocal line with the hook's falling triad
            for j, nm in enumerate(['C5', 'A4', 'F4'] if c in ('F', 'Dm') else ['C5', 'A4', 'E4'] if c == 'Am' else ['D5', 'Bb4', 'F4'] if c == 'Bb' else ['E5', 'C5', 'G4']):
                ep.put(qt(bar, 2, j), 280, [ph(nm)], GHO + 16, grid='trip')
verse_band(V1, False); verse_band(V2, True)
verse_vocal(V1, ['Tues-day night, the whole block went black', 'fridge stopped hum-ming, so did the street',
                 'Mis-sus Lee came out with a can-dle', 'kids on the stairs in their bare feet'])
verse_vocal(V2, ['Some-one brought a gui-tar up-stairs', 'three old chords and a bor-rowed song',
                 'fa-ces I\'d passed for a year, no names', 'sing-ing a-long be-fore too long'])

def pre_band(b0, stop=False):
    for k in range(4):
        bar = b0 + k; c = H[bar][0][1]; r = bmidi(c)
        if stop:   # stop-time: one hit per bar, the lights flicker
            ac.put(p16(bar, 0), 8 * 105, ac.shape(AC[c]), ACC, ring=True, accent=True, grid='straight', text=c)
            eg.put(p16(bar, 0), 4 * 105, pw(c), ACC, grid='straight', stacc=True)
            ba.put(p16(bar, 0), 4 * 105, [bh(r)], ACC, grid='straight')
            DR.hit(p16(bar, 0), [K_, CRASH], ACC)
            if k == 3:
                strum(bar, '........x-x-X-X-', label=False)
                for i, g in enumerate([SNR, SNR, SNR, T1, T1, T1, T2, T2, T2, T3, T3, SNR]):   # 8th-note triplets, beats 1-4 crescendo
                    DR.hit(bs(bar) + i * 140, g, [GHO, GHO, MED][i % 3] if i < 9 else ACC, 'trip')
            continue
        strum(bar, PRE_S, 0.75 + 0.08 * k)
        for i in range(8):
            ba.put(p16(bar, 2 * i), 210, [bh(r if i % 4 != 3 else r + 7)], MED if i % 2 else ACC, grid='straight')
            eg.put(p16(bar, 2 * i), 210, pw(c), int((GHO + 16 * k) if i % 2 else (MED + 8 * k)), palm=(k < 2), grid='straight')
        rows = {HAT: 'x.x.x.x.x.x.x.x.', SNR: '....X.......X...', K_: 'X.......X.......'}
        if k == 2: rows[SNR] = '....X...x...X.x.'
        dpat(bar, rows)
        if k == 3:   # anacrusis: 8th-note triplet snare crescendo over beats 3-4 (Slow Triplets sheet + RRG L15)
            for i in range(6):
                DR.hit(bs(bar) + 2 * BEAT + i * 140, SNR if i < 4 else T1, [GHO, MED, MED, ACC, ACC, ACC][i], 'trip')
            del_k = [p for p in DR.D if bs(bar) + 2 * BEAT <= p < bs(bar) + 4 * BEAT and (p - bs(bar)) % 140 != 0]
            for p in del_k: DR.D.pop(p)
pre_band(P1); pre_band(P2); pre_band(P3, stop=True)
pre_vocal(P1, ['No screens, no noise, just voi-ces', 'and I don\'t want the lights to come back'])
pre_vocal(P2, ['Can-dles burn-ing on the steps', 'and I don\'t want the lights to come back'])
pre_vocal(P3, ['Street-lights flick-er, blink-ing on', 'but no one wants to go back in-side'])

STAB = {'C': ['C', 'C', 'C'], 'Bb': ['Bb', 'Bb', 'Bb'], 'F': ['F', 'F', 'F'], 'Dm': ['Dm', 'Dm', 'Dm']}
def chorus_band(b0, final_end=False, lead=False):
    for k in range(8):
        bar = b0 + k; c = H[bar][0][1]; r = bmidi(c)
        strum(bar, CHOR_S1 if k % 2 == 0 else CHOR_S2)
        nxt = H[bar][-1][1]
        stab = (k % 2 == 1) and not (final_end and k == 7)
        # electric: ringing power chord on 1 (or held from the push), quarter-triplet stabs on beats 3-4 every 2nd bar (3:2)
        if k == 0 and not lead: eg.put(p16(bar, 0), 8 * 105, pw(c), ACC, ring=True, accent=True, grid='straight')
        if not lead:
            if stab:
                for j in range(3): eg.put(qt(bar, 2, j), 280, pw(c), ACC if j == 0 else MED, accent=(j == 0), grid='trip')
            else:
                eg.put(p16(bar, 8), 6 * 105, pw(c), MED, ring=True, grid='straight')
                if not (final_end and k == 7): eg.put(p16(bar, 14), (18 if k < 7 else 2) * 105, pw(nxt), ACC, ring=True, accent=True, grid='straight')
        # bass: pumping eighths, locks to the stabs, takes the early change on the '&' of 4
        if stab:
            for i in range(4): ba.put(p16(bar, 2 * i), 210, [bh(r)], ACC if i == 0 else MED, grid='straight')
            for j in range(3): ba.put(qt(bar, 2, j), 280, [bh(r if j != 1 else r + 7 if r + 7 <= 40 else r - 5)], ACC if j == 0 else MED, grid='trip')
            for j in range(3): DR.hit(qt(bar, 2, j), [K_, CRASH if j == 0 else RIDE], ACC if j == 0 else MED, 'trip')
            dpat(bar, {RIDE: 'x.x.x.x.........', SNR: '....X...........', K_: 'X.....x.........'})
        else:
            for i in range(7): ba.put(p16(bar, 2 * i), 210, [bh(r)], ACC if i in (0, 4) else MED, grid='straight')
            if final_end and k == 7: ba.put(p16(bar, 14), 210, [bh(r)], MED, grid='straight')
            else: ba.put(p16(bar, 14), 210, [bh(bmidi(nxt))], ACC, grid='straight')
            rows = {RIDE: 'x.x.x.x.x.x.x.x.', SNR: '....X.......X...', K_: 'X.....x.X.....x.'}
            if k == 0: rows[CRASH] = 'X...............'
            if k == 6: rows[SNR] = '....X.......X.x.'
            dpat(bar, rows)
        # EP: sustained upper chord tones (pad role) on the first bar of each phrase
        if k % 4 == 0:
            tops = {'F': ['A4', 'C5'], 'C': ['G4', 'C5'], 'Dm': ['A4', 'D5'], 'Bb': ['Bb4', 'D5']}[c]
            for t in tops[:1]: ep.put(p16(bar, 0), 14 * 105, [ph(t)], GHO + 16, grid='straight')
chorus_band(C1); chorus_band(C2); chorus_band(CF); chorus_band(CF + 8, final_end=True)
chorus_vocal(C1, 'ev-ery win-dow\'s full of stars', 'we can see who we are')
chorus_vocal(C2, 'ev-ery win-dow\'s full of stars', 'we can see who we are')
chorus_vocal(CF, 'ev-ery win-dow\'s full of stars', 'we can see who we are')
chorus_vocal(CF + 8, 'Mis-sus Lee is sing-ing too', 'we can see who we are', ('D4', 'F4', 'G4', 'Bb4', 'G4', 'F4'))

# instrumental 53-60: electric plays the hook melody (the theme on guitar), acoustic/bass/drums as chorus
chorus_band(INS, lead=True)
def lead_hook(bar, tail):
    for nm, k in (('C5', 0), ('A4', 1), ('F4', 2)): eg.put(qt(bar, 0, k), 280, [eh(nm)], ACC, grid='trip')
    eg.put(p16(bar, 8), 6 * 105, [eh('A4')], MED, grid='straight', ring=True)
    for off, ln, nm in tail: eg.put(p16(bar + 1, off), ln * 105, [eh(nm)], MED, grid='straight')
lead_hook(INS, [(0, 2, 'G4'), (2, 2, 'G4'), (4, 2, 'E4'), (6, 2, 'G4'), (8, 2, 'A4'), (12, 4, 'G4')])
for nm, k in (('D5', 0), ('C5', 1), ('A4', 2)): eg.put(qt(INS + 2, 0, k), 280, [eh(nm)], ACC, grid='trip')
eg.put(p16(INS + 2, 8), 8 * 105, [eh('F4')], MED, grid='straight', ring=True)
eg.put(p16(INS + 3, 0), 4 * 105, [eh('F4')], MED, grid='straight'); eg.put(p16(INS + 3, 4), 4 * 105, [eh('D4')], MED, grid='straight')
for nm, k in (('Bb4', 0), ('C5', 1), ('D5', 2)): eg.put(qt(INS + 3, 2, k), 280, [eh(nm)], ACC, grid='trip')
lead_hook(INS + 4, [(0, 2, 'G4'), (2, 2, 'A4'), (4, 2, 'C5'), (6, 2, 'D5'), (8, 2, 'E5'), (12, 4, 'C5')])
for off, ln, nm in [(0, 4, 'D5'), (4, 2, 'C5'), (6, 2, 'Bb4'), (8, 6, 'F4'), (14, 2, 'G4')]: eg.put(p16(INS + 6, off), ln * 105, [eh(nm)], MED, grid='straight')
for off, ln, nm in [(0, 6, 'E4'), (6, 2, 'D4'), (8, 6, 'G4'), (14, 2, 'C5')]: eg.put(p16(INS + 7, off), ln * 105, [eh(nm)], MED, grid='straight')

# bridge 45-52: the clock stops - half-note triplets (3:4) on EP, electric swells and bass; drums only ride + kick on the triplets
BR_CH = {'Dm': ['D4', 'F4', 'A4'], 'Bb': ['D4', 'F4', 'Bb4'], 'F': ['C4', 'F4', 'A4'], 'C': ['C4', 'E4', 'G4'], 'Gm': ['D4', 'G4', 'Bb4']}
for k in range(8):
    bar = BR + k; c = H[bar][0][1]; r = bmidi(c)
    if k % 2 == 0:
        for j in range(3):
            ep.put(ht(bar, j), 560, [(n) for n in [ph(BR_CH[c][j])]], MED if j == 0 else GHO + 16, grid='trip')
            ba.put(ht(bar, j), 560, [bh(r if j != 1 else (r + 7 if r + 7 <= 40 else r - 5))], MED, grid='trip')
            DR.hit(ht(bar, j), [K_, RIDE] if j == 0 else [RIDE], MED, 'trip')
        ac.put(p16(bar, 0), 16 * 105, ac.shape(AC[c]), MED, ring=True, grid='straight', text=c)
    else:
        ep.put(p16(bar, 0), 16 * 105, [ph(BR_CH[c][1])], GHO + 16, grid='straight')
        ba.put(p16(bar, 0), 12 * 105, [bh(r)], MED, grid='straight')
        nxt = H[bar + 1][0][1]; tgt = bmidi(nxt)
        appr = [m for m in (tgt + 2, tgt - 2) if m % 12 in SCALE and 28 <= m <= 43]
        ba.put(p16(bar, 12), 4 * 105, [bh(appr[0] if appr else r)], GHO + 16, grid='straight')
        strum(bar, 'x-------g---g---', 0.8)
        dpat(bar, {RIDE: 'x.......x.......', SS: '........x.......'})
        if k == 7: dpat(bar, {SNR: '............x.xX'})
        eg.put(p16(bar, 0), 16 * 105, pw(c, 2), GHO, ring=True, grid='straight')
V.sing([(ht(BR, 0), 560, 'A4', 'trip'), (ht(BR, 1), 560, 'F4', 'trip'), (ht(BR, 2), 560, 'A4', 'trip'), (bs(BR + 1), 1440, 'Bb4', 'straight')], 'Hold this mo-ment')
V.sing([(ht(BR + 2, 0), 560, 'C5', 'trip'), (ht(BR + 2, 1), 560, 'A4', 'trip'), (ht(BR + 2, 2), 560, 'F4', 'trip'), (bs(BR + 3), 1440, 'G4', 'straight')], 'no one leave yet')
V.sing([(ht(BR + 4, 0), 560, 'D5', 'trip'), (ht(BR + 4, 1), 560, 'A4', 'trip'), (ht(BR + 4, 2), 560, 'F4', 'trip'), (bs(BR + 5), 1440, 'F4', 'straight')], 'keep the can-dles')
V.sing([(ht(BR + 6, 0), 560, 'G4', 'trip'), (ht(BR + 6, 1), 560, 'Bb4', 'trip'), (ht(BR + 6, 2), 560, 'D5', 'trip'), (bs(BR + 7), 1440, 'C5', 'straight')], 'burn-ing for us')

# outro 81-88: acoustic + EP hook, band thins out, final F
for k in range(8):
    bar = OUTRO + k; c = H[bar][0][1]; r = bmidi(c)
    if k < 7:
        strum(bar, VERSE_S if k < 4 else 'X-------x-------', 0.85)
        ba.put(p16(bar, 0), 8 * 105, [bh(r)], MED, grid='straight'); ba.put(p16(bar, 8), 8 * 105, [bh(r if k % 2 else r + 7 if r + 7 <= 40 else r - 5)], GHO + 16, grid='straight')
        dpat(bar, {SS: '....x.......x...', RIDE: 'x...x...x...x...', K_: 'x.......x.......'} if k < 4 else {RIDE: 'x.......x.......'})
        if k % 2 == 0:
            tri = {'F': ('C5', 'A4', 'F4'), 'Dm': ('D5', 'A4', 'F4'), 'Bb': ('D5', 'Bb4', 'F4'), 'C': ('E5', 'C5', 'G4')}[c]
            for j, nm in enumerate(tri): ep.put(qt(bar, 0, j), 280, [ph(nm)], MED, grid='trip')
            ep.put(p16(bar, 8), 8 * 105, [ph({'F': 'A4', 'Dm': 'A4', 'Bb': 'D5', 'C': 'G4'}[c])], GHO + 16, grid='straight')
    else:
        ac.put(p16(bar, 0), 16 * 105, ac.shape(AC['F']), ACC, ring=True, grid='straight', text='F')
        eg.put(p16(bar, 0), 16 * 105, pw('F'), MED, ring=True, grid='straight')
        ba.put(p16(bar, 0), 16 * 105, [bh(29)], ACC, grid='straight')
        ep.put(p16(bar, 0), 16 * 105, [ph('A4')], MED, grid='straight')
        DR.hit(p16(bar, 0), [K_, CRASH], ACC)
V.sing([(qt(OUTRO + 4, 0, 0), 280, 'C5', 'trip'), (qt(OUTRO + 4, 0, 1), 280, 'A4', 'trip'), (qt(OUTRO + 4, 0, 2), 280, 'F4', 'trip'), (p16(OUTRO + 4, 8), 8 * 105 + 16 * 105, 'A4', 'straight')], 'Leave the lights off')
V.sing([(qt(OUTRO + 6, 0, 0), 280, 'D5', 'trip'), (qt(OUTRO + 6, 0, 1), 280, 'Bb4', 'trip'), (qt(OUTRO + 6, 0, 2), 280, 'G4', 'trip'), (p16(OUTRO + 6, 8), 8 * 105 + 16 * 105, 'F4', 'straight')], 'just a lit-tle')

DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Leave the Lights Off', TEMPO,
      [(ac, 25, 0, False, CAPO), (eg, 29, 1, False, 0), (ep, 4, 2, False, 0), (ba, 33, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
