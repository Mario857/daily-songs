"""Song 04 (2026-12-08): 'Atlas of Small Rivers' - cinematic storytelling piece in 7/8 with a 4/4 release section.
Bb major (Bb C D Eb F G A), quarter = 84 (eighth = 168), 60 x 7/8 + 10 x 4/4 = 70 bars = 2:58.6.
Guitars in OPEN D MINOR (D A D F A D): every open string (D, A, F) belongs to Bb major, so the open strings ring as
maj7 / 9th / 6th colours over Bb, Gm, Eb, F.
Story: before a dam floods her valley, the old surveyor Mara walks the river from spring to sea and maps every bend,
field and wall; the water rises over the roofs, and her map, hung in the new town hall, is all that remembers it.
Metre: verses group the 7/8 as 2+2+3, choruses as 3+2+2 (accent the start of each group, Understanding Meter / skill);
the flood section is a POLYMETER (strings loop a 4-eighth figure against 7-eighth bars; they realign every 4 bars).
Engine: plain sixteenth-slot grid (gpcore.render) with per-bar beat groups."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day08kit import N, Hand, Drums, Voice, write

TEMPO = 84
SCALE = [10, 0, 2, 3, 5, 7, 9]
GTR = [62, 57, 53, 50, 45, 38]          # open D minor, high to low: D4 A3 F3 D3 A2 D2
STD = [64, 59, 55, 50, 45, 40]
BASS = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '04_Atlas_of_Small_Rivers_cinematic_Bb-major_7-8_openDm.gp5')
gpcore.METERS['7/8b'] = (14, 7, 8, [6, 4, 4])      # 3+2+2 grouping for the choruses
reset()
SEC = {}
def sec(name, n, m): SEC[name] = bars(name, [m] * n)[0]
sec('Intro (the spring)', 4, '7/8')                 # 1
sec('Verse 1 (Mara walks the river)', 8, '7/8')     # 5
sec('Chorus 1 (3+2+2)', 8, '7/8b')                  # 13
sec('Verse 2 (the dam)', 8, '7/8')                  # 21
sec('Chorus 2', 8, '7/8b')                          # 29
sec('Flood (polymeter: 4 against 7)', 8, '7/8')     # 37
sec('Release (4/4: under the water)', 10, '4/4')    # 45
sec('Verse 3 (the map remembers)', 4, '7/8')        # 55
sec('Final chorus', 8, '7/8b')                      # 59
sec('Outro (the sea)', 4, '7/8')                    # 67
NB = len(gpcore.BARS); assert NB == 70
BAR_OF = {v: i + 1 for i, b in enumerate(gpcore.BARS) for v in [b['start']]}
SECB = {k: BAR_OF[v] for k, v in SEC.items()}
INTRO, V1, C1, V2, C2, FL, REL, V3, CF, OUTRO = SECB.values()
def bs(bar): return gpcore.BARS[bar - 1]['start']
def blen(bar): return gpcore.BARS[bar - 1]['len']
def e8(bar, k): return bs(bar) + 2 * k            # k-th eighth from the start of bar (rolls into later bars)

H = {}
def setH(b0, lst):
    for i, c in enumerate(lst): H[b0 + i] = [(0, c)]
VERSE_H = ['Bbmaj7', 'Bbmaj7', 'F', 'F', 'Gm9', 'Gm9', 'Ebmaj7', 'F']
CHOR_H = ['Ebmaj7', 'F', 'Dm', 'Gm9', 'Ebmaj7', 'F', 'Bbmaj7', 'Bbmaj7']
setH(INTRO, ['Dm', 'Dm', 'Bbmaj7', 'Bbmaj7']); setH(V1, VERSE_H); setH(C1, CHOR_H); setH(V2, VERSE_H); setH(C2, CHOR_H)
setH(FL, ['Gm9', 'Gm9', 'Ebmaj7', 'Ebmaj7', 'Cm9', 'Cm9', 'Gm9', 'Gm9'])
setH(REL, ['Bbmaj7', 'F', 'Gm9', 'Ebmaj7', 'Bbmaj7', 'F', 'Ebmaj7', 'F', 'Bbmaj7', 'Bbmaj7'])
setH(V3, ['Bbmaj7', 'F', 'Gm9', 'F']); setH(CF, CHOR_H); setH(OUTRO, ['Bbmaj7', 'Gm9', 'Ebmaj7', 'Bbmaj7'])
assert len(H) == NB
import theory
theory.FORMULA['m9'] = [0, 3, 7, 10, 14]
ROOT = {'Bbmaj7': 10, 'F': 5, 'Gm9': 7, 'Ebmaj7': 3, 'Dm': 2, 'Cm9': 0}
def ch(bar): return H[bar][0][1]

ag = TrackBuilder(GTR, 'Acoustic Guitar (open Dm)')
eg = TrackBuilder(GTR, 'Electric Guitar (open Dm)')
HI = [76, 71, 67, 62, 57, 52]          # piano / strings staff an octave above guitar standard (keeps 'frets' readable)
pn = TrackBuilder(HI, 'Piano')
st = TrackBuilder(HI, 'Strings')
ba = TrackBuilder(BASS, 'Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 3); eh = Hand(eg, 0, 15, 7); ph = Hand(pn, 0, 22, 8); sh = Hand(st, 0, 22, 8)
V = Voice(vo, Hand(vo, 0, 14, 5))

# open D minor shapes, high string first (string 1 = D4 ... string 6 = D2)
SH = {'Dm': [0, 0, 0, 0, 0, 0],                 # D4 A3 F3 D3 A2 D2
      'Bbmaj7': [0, 0, 0, 0, 1, 'x'],           # D4 A3 F3 D3 Bb2
      'Gm9': [0, 1, 0, 0, 0, 5],                # D4 Bb3 F3 D3 A2 G2 (b3 and 9 a 9th apart)
      'F': [3, 3, 0, 3, 0, 3],                  # F4 C4 F3 F3 A2 F2
      'Ebmaj7': [0, 1, 2, 1, 1, 1],             # D4 Bb3 G3 Eb3 Bb2 Eb2
      'Cm9': [0, 1, 2, 1, 3, 'x']}              # D4 Bb3 G3 Eb3 C3
def notes_of(c):
    return {i + 1: (i + 1, f, 'normal') for i, f in enumerate(SH[c]) if f != 'x'}
VEL = {'X': ACC, 'x': MED, 'g': GHO}
# fingerpicking cells: string numbers per eighth; 'B' = lowest string of the shape. Accents on group starts.
PICK_223 = ['B', 3, 2, 3, 'B4', 1, 2]       # 2+2+3: B . | s3 . | s4 s1 s2 -> accents at eighths 0, 2, 4
PICK_322 = ['B', 3, 2, 'B4', 1, 3, 2]       # 3+2+2: accents at eighths 0, 3, 5
def pick(bar, cells, accents, vel_scale=1.0):
    nn = notes_of(ch(bar)); low = max(nn)
    for k, sc in enumerate(cells):
        if sc == 'B': n = nn[low]
        elif sc == 'B4': n = nn[4] if 4 in nn else nn[low]
        else: n = nn.get(sc, nn[min(nn)])
        v = ACC if k in accents else (MED if k % 2 == 0 else GHO + 16)
        ag.put(e8(bar, k), 2, [n], int(v * vel_scale), ring=True, accent=k in accents, text=ch(bar) if k == 0 else None)

def bmidi(c, lo=29, hi=40): return [m for m in range(lo, hi + 1) if m % 12 == ROOT[c]][0]
def bass_223(bar, vel=ACC, push=True):
    """root on each group start (quarter, quarter, dotted quarter) = the theme's rhythm; 5th on group 2;
    a scale-step push on the last eighth into the next chord"""
    c = ch(bar); r = bmidi(c); f5 = r + 7 if r + 7 <= 45 else r - 5
    nxt = ch(bar + 1) if bar < NB else c; nr = bmidi(nxt)
    ba.put(e8(bar, 0), 4, [bh(r)], vel); ba.put(e8(bar, 2), 4, [bh(f5)], MED)
    ba.put(e8(bar, 4), 4 if push and nxt != c else 6, [bh(r)], vel)
    if push and nxt != c:
        appr = [m for m in (nr - 2, nr + 2, nr - 1, nr + 1) if m % 12 in SCALE and 28 <= m <= 47]
        ba.put(e8(bar, 6), 2, [bh(appr[0])], MED)
def bass_322(bar, vel=ACC):
    c = ch(bar); r = bmidi(c); f5 = r + 7 if r + 7 <= 45 else r - 5
    ba.put(e8(bar, 0), 6, [bh(r)], vel); ba.put(e8(bar, 3), 4, [bh(r + 12 if r + 12 <= 50 else f5)], MED); ba.put(e8(bar, 5), 4, [bh(f5)], MED)

K_, SNR, SS, HAT, RIDE, BELL, CRASH, T1, T2, T3, CHN = 36, 38, 37, 42, 51, 53, 49, 48, 45, 41, 52
DR = Drums(2)
def dhits(bar, rows):
    """rows: gm -> string of eighths ('X', 'x', 'g', '.')"""
    for gm, pat in rows.items():
        for k, c in enumerate(pat):
            if c in '.-': continue
            DR.hit(e8(bar, k), gm, VEL[c])

# ---------------- the theme: 'Draw it down' (falling D C Bb) in the rhythm of the groups ----------------
def theme(tb, hand, bar, grouping, vel=MED, notes=('D5', 'C5', 'Bb4'), **kw):
    lens = [2, 2, 3] if grouping == '223' else [3, 2, 2]
    k = 0
    for n, l in zip(notes, lens):
        tb.put(e8(bar, k), 2 * l, [hand(n)], vel, **kw); k += l
def line(bar, poss, pitches, last_len, text, vel=ACC):
    sp = [(e8(bar, p), 2 * ((poss[i + 1] - p) if i + 1 < len(poss) else last_len), n) for i, (p, n) in enumerate(zip(poss, pitches))]
    V.sing(sp, text, vel)
def verse_vocal(b0, T, n=4):
    line(b0, [0, 1, 2, 4, 7, 8, 9, 11], ['D4', 'F4', 'F4', 'A4', 'G4', 'F4', 'D4', 'F4'], 3, T[0])
    line(b0 + 2, [0, 2, 4, 7, 9, 11], ['C4', 'F4', 'A4', 'G4', 'F4', 'C4'], 3, T[1])
    if n > 2:
        line(b0 + 4, [0, 1, 2, 4, 7, 9, 11], ['D4', 'D4', 'F4', 'G4', 'A4', 'G4', 'D4'], 3, T[2])
        line(b0 + 6, [0, 2, 4, 7, 9], ['G4', 'G4', 'Bb4', 'A4', 'F4'], 5, T[3])
HOOK = 'Draw it down be-fore the wa-ter comes'
def chorus_vocal(b0, l2, l4, l4n=('F4', 'G4', 'Bb4', 'D5', 'C5', 'Bb4', 'Bb4')):
    hook = lambda b: line(b, [0, 3, 5, 7, 8, 10, 11, 12, 13], ['D5', 'C5', 'Bb4', 'A4', 'A4', 'C5', 'A4', 'G4', 'F4'], 1, HOOK)
    hook(b0)
    line(b0 + 2, [0, 1, 3, 5, 7, 8, 10], ['F4', 'F4', 'A4', 'D5', 'D5', 'Bb4', 'A4'], 4, l2)
    hook(b0 + 4)
    line(b0 + 6, [0, 1, 3, 5, 7, 8, 10], list(l4n), 4, l4)

# ================= ARRANGEMENT =================
# intro 1-4: the spring. open strings ring (Dm), the theme appears on electric with long ringing notes, toms like distant water
for k in range(4):
    bar = INTRO + k
    pick(bar, PICK_223, (0, 2, 4), 0.8)
    if k >= 2: theme(eg, eh, bar, '223', MED if k == 2 else ACC, ring=True)
    dhits(bar, {T3: 'g.g.g..', CHN: '.......'} if k < 2 else {T3: 'x.x.x..', T2: '......g'})
    if k >= 2: ba.put(e8(bar, 0), 14, [bh(bmidi(ch(bar)))], MED)
    st.put(bs(bar), 14, [sh('A4' if k < 2 else 'F4')], GHO + 16)

def verse_band(b0, second):
    for k in range(8):
        bar = b0 + k; c = ch(bar)
        pick(bar, PICK_223, (0, 2, 4), 0.9)
        bass_223(bar, MED if not second else ACC)
        rows = {T3: 'x.x.x..', SS: '..x...x' if second else '.......', HAT: 'g.g.g.g' if second else '.......'}
        if k == 7: rows[T2] = '....xxx'
        if k == 3: rows[T2] = '......x'
        if k == 5: rows[T3] = 'x.x.xx.'
        dhits(bar, rows)
        tops = {'Bbmaj7': 'D5', 'F': 'C5', 'Gm9': 'D5', 'Ebmaj7': 'G4'}
        if second or k >= 4:
            st.put(bs(bar), 14, [sh(tops[c])], GHO + 16 if not second else MED)
        if k % 2 == 1:   # piano answers each sung line in the rest at its end: the theme, softly, in the group rhythm
            pn.put(e8(bar, 4), 2, [ph({'Bbmaj7': 'F5', 'F': 'C5', 'Gm9': 'D5', 'Ebmaj7': 'Bb4'}[c])], MED)
            pn.put(e8(bar, 5), 2, [ph({'Bbmaj7': 'D5', 'F': 'A4', 'Gm9': 'Bb4', 'Ebmaj7': 'G4'}[c])], GHO + 16)
            pn.put(e8(bar, 6), 2, [ph({'Bbmaj7': 'C5', 'F': 'F4', 'Gm9': 'A4', 'Ebmaj7': 'F4'}[c])], GHO + 16)
verse_band(V1, False); verse_band(V2, True)
verse_vocal(V1, ['Ma-ra walks the ri-ver at dawn', 'pen-cil, chain and com-pass', 'ev-ery bend and ev-ery stone', 'goes in-to the book'])
verse_vocal(V2, ['Men in yel-low hats on the road', 'con-crete for the val-ley', 'in a year the wa-ter climbs', 'o-ver ev-ery roof'])

def chorus_band(b0, final=False):
    for k in range(8):
        bar = b0 + k; c = ch(bar)
        pick(bar, PICK_322, (0, 3, 5))
        bass_322(bar)
        # electric: ringing chord on each group start (3+2+2), the accent pattern made audible (RRG L3 accents)
        nn = list(notes_of(c).values())
        eg.put(e8(bar, 0), 6, nn, ACC, ring=True, accent=True, text=c)
        eg.put(e8(bar, 3), 4, sorted(nn)[:3], MED, ring=True)
        eg.put(e8(bar, 5), 4, sorted(nn)[:3], MED, ring=True)
        rows = {K_: 'X..x.x.', SNR: '...X...', RIDE: 'x.xx.x.', T3: '.....x.'}
        if k % 4 == 0: rows[CRASH] = 'X......'
        if k == 7 and not final: rows[SNR] = '...XxXX'
        dhits(bar, rows)
        st.put(bs(bar), 14, [sh({'Ebmaj7': 'G4', 'F': 'A4', 'Dm': 'F4', 'Gm9': 'D5', 'Bbmaj7': 'D5'}[c])], MED)
        if k in (0, 4): theme(pn, ph, bar, '322', MED, notes=('D6', 'C6', 'Bb5'))
chorus_band(C1); chorus_band(C2); chorus_band(CF, True)
chorus_vocal(C1, 'ev-ery field and ev-ery wall', 'some-one has to know it all')
chorus_vocal(C2, 'ev-ery field and ev-ery wall', 'some-one has to know it all')
chorus_vocal(CF, 'ev-ery field and ev-ery wall', 'and the ri-ver keeps it all', ('F4', 'G4', 'Bb4', 'D5', 'C5', 'A4', 'Bb4'))

# ---- flood 37-44: POLYMETER. strings loop a 4-eighth figure (D5 Bb4 G4 Bb4) through 7-eighth bars: 28 eighths = 7 figures = 4 bars,
# so the figure lines up with the barline again only at bars 37 and 41. Bass, kick and toms keep the bar's 2+2+3; a ride bell marks the 4s.
FIG = ['D5', 'Bb4', 'G4', 'Bb4']
for i in range(8 * 7):
    p = bs(FL) + 2 * i
    st.put(p, 2, [sh(FIG[i % 4])], ACC if i % 4 == 0 else MED, accent=(i % 4 == 0))
    if i % 4 == 0: DR.hit(p, BELL, MED)
for k in range(8):
    bar = FL + k; c = ch(bar)
    bass_223(bar, ACC)
    nn = list(notes_of(c).values())
    eg.put(e8(bar, 0), 4, nn, ACC, accent=True, text=c); eg.put(e8(bar, 2), 4, sorted(nn)[-3:], MED); eg.put(e8(bar, 4), 6, nn, ACC, accent=True)
    dhits(bar, {K_: 'X.x.X..', SNR: '..X...X' if k % 2 else '..X....', T3: '....x.x', CRASH: 'X......' if k in (0, 4) else '.......'})
    pick(bar, PICK_223, (0, 2, 4), 0.7)
    if k == 7: dhits(bar, {T1: '....xx.', T2: '......X'})
V.sing([(e8(FL + 2, 0), 6, 'G4'), (e8(FL + 2, 3), 8, 'Bb4'), (e8(FL + 3, 0), 14, 'G4')], 'Wa-ter comes')
V.sing([(e8(FL + 6, 0), 6, 'D5'), (e8(FL + 6, 3), 8, 'Bb4'), (e8(FL + 7, 0), 14, 'G4')], 'o-ver us')

# ---- release 45-54 (4/4): under the water. the bar opens up to four even beats; acoustic plays 3+3+2 eighth arpeggios,
# piano chords, strings hold, bass in long notes, only a soft ride. The vocal is a hymn line.
REL_PICK = ['B', 3, 2, 'B4', 3, 1, 2, 3]       # 8 eighths grouped 3+3+2
for k in range(10):
    bar = REL + k; c = ch(bar); nn = notes_of(c); low = max(nn)
    for j, sc in enumerate(REL_PICK):
        n = nn[low] if sc == 'B' else (nn[4] if sc == 'B4' and 4 in nn else nn.get(sc, nn[min(nn)]) if sc != 'B4' else nn[low])
        ag.put(bs(bar) + 2 * j, 2, [n], ACC if j in (0, 3, 6) else GHO + 16, ring=True, text=c if j == 0 else None)
    r = bmidi(c)
    ba.put(bs(bar), 12, [bh(r)], MED)
    nxt = ch(bar + 1); nr = bmidi(nxt)
    m_ = (r + 7 if r + 7 <= 45 else r - 5) if nxt == c else [m for m in (nr - 2, nr + 2, nr + 1) if m % 12 in SCALE and 28 <= m <= 47][0]
    if nxt == c: ba.put(bs(bar) + 12, 4, [bh(m_)], GHO + 16)
    else:   # approach only on the last eighth (an approach held a full beat sounds wrong - skill)
        ba.put(bs(bar) + 12, 2, [bh(r + 7 if r + 7 <= 45 else r - 5)], GHO + 16); ba.put(bs(bar) + 14, 2, [bh(m_)], GHO + 16)
    tri = {'Bbmaj7': ['F4', 'A4', 'D5'], 'F': ['F4', 'A4', 'C5'], 'Gm9': ['F4', 'Bb4', 'D5'], 'Ebmaj7': ['G4', 'Bb4', 'D5']}[c]
    for t in tri[:2]: pass
    pn.put(bs(bar), 8, [ph(tri[0])], GHO + 16); pn.put(bs(bar) + 8, 8, [ph(tri[2])], GHO + 16)
    st.put(bs(bar), 16, [sh(tri[1])], GHO + 16)
    dhits(bar, {RIDE: 'g.g.g.g.' if k >= 2 else '........'})
    if k in (4, 7): dhits(bar, {SS: '....x...'})
    if k == 9: dhits(bar, {T3: '....x.xx', T2: '......x.'})
def rline(bar, poss, pitches, last, text):
    sp = [(bs(bar) + p, ((poss[i + 1] - p) if i + 1 < len(poss) else last), n) for i, (p, n) in enumerate(zip(poss, pitches))]
    V.sing(sp, text, MED + 16)
rline(REL + 2, [0, 2, 4, 6, 8, 12, 16, 18, 20], ['D4', 'F4', 'F4', 'G4', 'F4', 'D4', 'D4', 'F4', 'G4'], 12, 'Un-der the wa-ter the church bell sleeps')
rline(REL + 4, [0, 4, 8, 12, 16, 20, 24], ['F4', 'D4', 'C4', 'D4', 'F4', 'A4', 'G4'], 8, 'swal-lows fly a-bove the street')
rline(REL + 6, [0, 2, 4, 8, 12, 16, 20, 24], ['G4', 'G4', 'Bb4', 'G4', 'F4', 'A4', 'C5', 'A4'], 8, 'and her pen-cil lines still keep it')

# ---- verse 3 + final chorus + outro
for k in range(4):
    bar = V3 + k; c = ch(bar)
    pick(bar, PICK_223, (0, 2, 4), 0.85); bass_223(bar, MED)
    dhits(bar, {T3: 'x.x.x..', SS: '..x...x'} if k < 3 else {T3: 'x.x.x..', T2: '....xxx', SNR: '......X'})
    st.put(bs(bar), 14, [sh({'Bbmaj7': 'D5', 'F': 'C5', 'Gm9': 'D5'}[c])], GHO + 16)
verse_vocal(V3, ['Now a lake lies still a-bove it', 'but her map re-mem-bers'], n=2)
for k in range(4):
    bar = OUTRO + k; c = ch(bar)
    if k < 3:
        pick(bar, PICK_223, (0, 2, 4), 0.8 - 0.1 * k)
        ba.put(e8(bar, 0), 14, [bh(bmidi(c))], GHO + 16)
        theme(eg, eh, bar, '223', MED - 16 * k, notes=('D5', 'C5', 'Bb4') if c != 'Gm9' else ('D5', 'A4', 'Bb4'), ring=True)
        dhits(bar, {T3: 'g...g..'})
    else:
        ag.put(bs(bar), 14, list(notes_of('Bbmaj7').values()), MED, ring=True, text='Bbmaj7')
        ba.put(bs(bar), 14, [bh(34)], MED); st.put(bs(bar), 14, [sh('D5')], MED); pn.put(bs(bar), 14, [ph('Bb4')], MED)
        DR.hit(bs(bar), [T3, CRASH], GHO + 16)
line(OUTRO + 1, [0, 2, 4], ['D5', 'C5', 'Bb4'], 10, 'Draw it down')

DR.flush(dr, gpcore.cursor, mix=False)
write(OUT, 'Atlas of Small Rivers', TEMPO,
      [(ag, 25, 0, False, 0), (eg, 27, 1, False, 0), (pn, 0, 2, False, 0), (st, 48, 3, False, 0), (ba, 33, 4, False, 0), (vo, 53, 5, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(6, V.text()), mix=False,
      extra_cfg=dict(bass_track=5, rhythm_tracks=[1, 2], drum_track=7, vocal=True, beat_slots=2))
print(SECB, 'syllables', V.count)
