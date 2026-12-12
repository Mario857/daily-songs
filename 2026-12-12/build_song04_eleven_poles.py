"""Song 04 (2026-12-12): 'Eleven Poles' - cinematic storytelling piece in additive 11/8.
F# Mixolydian (F# G# A# B C# D# E; I - bVII is F#add9 - E6, the E is the Mixolydian note).
Quarter = 110 (eighth = 220); 11/8 throughout, 60 bars = 3:00.0.
Metre: 3+3+3+2 (verses, choruses, intro, refuge, outro) - three compound groups and one simple group in the same bar;
the tide section (bars 33-40) regroups the same 11 eighths as 2+2+2+2+3 (four simple groups and one compound).
Both guitars-free voices share the eighth; only the grouping moves (Understanding Meter: simple vs compound groupings,
'rhythms can ride the line between both feels').
Acoustic in a C# modal tuning (C#2 G#2 C#3 F#3 G#3 C#4, every open string in the key; the open strum is C#sus4);
piano, strings, horn on a high staff; 5-string bass (B E A D G) so the D#m7 root sits below the guitar.
Story: for forty years Nora has walked the tidal causeway with the island's mail, counting the eleven marker poles;
on her last day fog comes in, the tide turns behind her, she counts the poles blind ('one, two, three, and one more
step'), climbs into the refuge box on its stilts and waits all night while the sea goes by underneath; at dawn the tide
goes out and she walks on and delivers the mail.
Engine: gpcore sixteenth slots (11/8 = 22 slots; groups [6,6,6,4] or [4,4,4,4,6])."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write

gpcore.METERS['11/8'] = (22, 11, 8, [6, 6, 6, 4])        # 3+3+3+2
gpcore.METERS['11/8b'] = (22, 11, 8, [4, 4, 4, 4, 6])    # 2+2+2+2+3 (the tide)
A, B = '11/8', '11/8b'
TEMPO = 110
SCALE = [6, 8, 10, 11, 1, 3, 4]                 # F# G# A# B C# D# E
TUN = [61, 56, 54, 49, 44, 37]                  # C#4 G#3 F#3 C#3 G#2 C#2 (high -> low)
BASS5 = [43, 38, 33, 28, 23]
HI = [76, 69, 62, 55, 48, 41]
STD = [64, 59, 55, 50, 45, 40]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '04_Eleven_Poles_cinematic_F-sharp-mixolydian_11-8_C-sharp-modal.gp5')
reset()
SEC = {}
def sec(name, meters): SEC[name] = bars(name, meters)[0]
sec('Intro (low tide, 11/8 = 3+3+3+2)', [A] * 4)          # 1
sec('Verse 1 (forty years)', [A] * 8)                     # 5
sec('Chorus 1 (count the poles)', [A] * 6)                # 13
sec('Verse 2 (the fog)', [A] * 8)                         # 19
sec('Chorus 2', [A] * 6)                                  # 27
sec('The tide (11/8 = 2+2+2+2+3)', [B] * 8)               # 33
sec('The refuge (all night)', [A] * 6)                    # 41
sec('Final chorus (dawn)', [A] * 8)                       # 47
sec('Outro (the mail goes through)', [A] * 6)             # 55
NB = len(gpcore.BARS); assert NB == 60
def bn(slot): return [i for i, b in enumerate(gpcore.BARS) if b['start'] == slot][0] + 1
INTRO, V1, C1, V2, C2, TIDE, REF, CF, OUTR = [bn(v) for v in SEC.values()]
def bs(bar): return gpcore.BARS[bar - 1]['start']

ac = TrackBuilder(TUN, 'Acoustic Guitar (C# modal)')
pn = TrackBuilder(HI, 'Piano')
st = TrackBuilder(HI, 'Strings')
hn = TrackBuilder(HI, 'Horn')
ba = TrackBuilder(BASS5, 'Bass (5-str)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
V = Voice(vo, Hand(vo, 0, 14, 4))
ph = Hand(pn, 0, 20, 5); hh = Hand(hn, 0, 20, 5); bh = Hand(ba, 0, 9, 3)

SH = {'F#add9': ac.shape([0, 0, 4, 5, 5, 5]),      # C#4 G#3 A#3 F#3 C#3 F#2
      'E6': ac.shape([0, 3, 2, 3, 3, 3]),          # C#4 B3 G#3 E3 B2 E2
      'Badd9': ac.shape([0, 3, 0, 2, 3, 'x']),     # C#4 B3 F#3 D#3 B2
      'D#m7': ac.shape([0, 2, 0, 2, 2, 2]),        # C#4 A#3 F#3 D#3 A#2 D#2
      'C#m': ac.shape([0, 0, 'x', 3, 0, 0]),       # C#4 G#3 E3 G#2 C#2
      'G#m': ac.shape([2, 0, 5, 2, 0, 'x']),       # D#4 G#3 B3 D#3 G#2
      'C#sus4': ac.shape([0, 0, 0, 0, 0, 0])}      # the open 'sea' chord
ROOT = {'F#add9': 'F#1', 'E6': 'E1', 'Badd9': 'B0', 'D#m7': 'D#1', 'C#m': 'C#1', 'G#m': 'G#1', 'C#sus4': 'C#1'}
FIFTH = {'F#add9': 'C#2', 'E6': 'B1', 'Badd9': 'F#1', 'D#m7': 'A#1', 'C#m': 'G#1', 'G#m': 'D#2', 'C#sus4': 'G#1'}
SV = {'F#add9': ['F#4', 'A#4', 'C#5'], 'E6': ['E4', 'G#4', 'C#5'], 'Badd9': ['D#4', 'F#4', 'C#5'], 'D#m7': ['D#4', 'F#4', 'A#4'],
      'C#m': ['E4', 'G#4', 'C#5'], 'G#m': ['D#4', 'G#4', 'B4'], 'C#sus4': ['F#4', 'G#4', 'C#5']}
H = {}
PROG = {}
def setP(b0, lst):
    for k, c in enumerate(lst): PROG[b0 + k] = c; H[b0 + k] = [(0, c)]
setP(INTRO, ['F#add9', 'E6', 'F#add9', 'C#sus4'])
VPROG = ['F#add9', 'E6', 'Badd9', 'F#add9', 'D#m7', 'Badd9', 'E6', 'C#sus4']
setP(V1, VPROG); setP(V2, VPROG)
CPROG = ['Badd9', 'E6', 'F#add9', 'D#m7', 'E6', 'F#add9']
setP(C1, CPROG); setP(C2, CPROG)
setP(TIDE, ['G#m', 'E6', 'Badd9', 'C#m', 'G#m', 'E6', 'Badd9', 'C#sus4'])
setP(REF, ['C#sus4', 'Badd9', 'C#sus4', 'E6', 'D#m7', 'C#sus4'])
setP(CF, CPROG + ['E6', 'F#add9'])
setP(OUTR, ['F#add9', 'E6', 'F#add9', 'E6', 'Badd9', 'F#add9'])

def starts(bar):     # group start slots in the bar
    out, s = [], 0
    for g in gpcore.BARS[bar - 1]['groups']: out.append(s); s += g
    return out

# ---------------- acoustic: thumb on every group start, fingers fill (RRG L16), accents on group starts (RRG L3) ----------------
def pick(bar, vel=79, thumb_only=False):
    c = PROG[bar]; sh = sorted(SH[c], key=lambda x: -x[0])
    low, alt = sh[0], sh[1]
    top = [n for n in SH[c] if n[0] <= 3]
    top = sorted(top, key=lambda x: -x[0])          # string 3, 2, 1
    G = gpcore.BARS[bar - 1]['groups']; s = 0
    for gi, g in enumerate(G):
        ac.put(bs(bar) + s, 2, [low if gi % 2 == 0 else alt], vel + 16, ring=True, accent=gi == 0)
        if not thumb_only:
            for j in range(1, g // 2):
                n = top[(gi + j - 1) % len(top)] if top else alt
                ac.put(bs(bar) + s + 2 * j, 2, [n], vel - 16, ring=True)
        s += g
def strum(bar, vel=111):
    """tide section: a full strum on every group start, the 3-group gets a second, quieter strum"""
    c = PROG[bar]; s = 0
    for gi, g in enumerate(gpcore.BARS[bar - 1]['groups']):
        e = ac.put(bs(bar) + s, g if g == 4 else 2, SH[c], vel if gi in (0, 4) else vel - 16, accent=gi == 0)
        if gi == 0: e['text'] = c
        if g == 6: ac.put(bs(bar) + s + 2, 4, [n for n in SH[c] if n[0] <= 3], 79)
        s += g

# ---------------- bass ----------------
def bass(bar, style='long', vel=95):
    c = PROG[bar]; g = starts(bar); nxt = PROG.get(bar + 1, c)
    r, f = N(ROOT[c]), N(FIFTH[c]); tgt = N(ROOT[nxt])
    def appr():
        from theory import chord_pcs
        for d in (-1, 1, -2, 2):
            m = tgt + d
            if m % 12 in SCALE and m >= 23 and not any((m - x) % 12 in (1, 11) for x in chord_pcs(c if c != 'C#sus4' else 'C#sus4')): return m
        return f
    if style == 'long':          # root held through the first two groups, 5th on group 3, push on the 2-group
        ba.put(bs(bar), 12, [bh(r)], vel); ba.put(bs(bar) + 12, 6, [bh(f)], vel - 16)
        if nxt != c: ba.put(bs(bar) + 20, 2, [bh(appr())], vel - 16)
        else: ba.put(bs(bar) + 18, 4, [bh(r)], vel - 16)
    elif style == 'groups':      # chorus: root on each group start, 5th on group 3, approach on the last eighth
        ba.put(bs(bar), 6, [bh(r)], vel); ba.put(bs(bar) + 6, 6, [bh(r)], vel - 16)
        ba.put(bs(bar) + 12, 6, [bh(f)], vel - 16); ba.put(bs(bar) + 18, 2, [bh(r)], vel - 16)
        ba.put(bs(bar) + 20, 2, [bh(appr() if nxt != c else f)], vel - 16)
    elif style == 'tide':        # 2+2+2+2+3: root, root, 5th, root | 5th held
        for k, (p, m) in enumerate(zip(g, [r, r, f, r, f])):
            ba.put(bs(bar) + p, 4 if k < 4 else 6, [bh(m)], vel if k in (0, 4) else vel - 16)
    elif style == 'drone':
        ba.put(bs(bar), 22, [bh(r)], 79)

def strings(bar, vel=63, length=22):
    c = PROG[bar]
    notes = []; used = set()
    for m in sorted((N(x) for x in SV[c]), reverse=True):
        for i, t in enumerate(st.tuning):
            if i + 1 not in used and 0 <= m - t <= 20 and all(i + 1 > u for u in used):
                notes.append((i + 1, m - t, 'normal')); used.add(i + 1); break
    st.put(bs(bar), length, notes, vel)
def line(tb, hand, bar, toks, vel=79, **kw):
    for p, ln, m in toks: tb.put(bs(bar) + p, ln, [hand(m)], vel, **kw)
def sing(bar, toks, text): V.sing([(bs(bar) + p, ln, m) for p, ln, m in toks], text)

# theme: one step up per group, the short last group is the step onto the next pole
THEME = [(0, 6, 'F#4'), (6, 6, 'G#4'), (12, 6, 'A#4'), (18, 4, 'C#5')]
THEME_E = [(0, 6, 'G#4'), (6, 6, 'B4'), (12, 6, 'C#5'), (18, 4, 'E5')]        # over E6
THEME_END = [(0, 22, 'F#4')]

# ================= Intro =================
for k in range(4): pick(INTRO + k, vel=63 + 16 * (k >= 2))
line(pn, ph, INTRO, THEME, 79); line(pn, ph, INTRO + 1, THEME_E, 79)
line(pn, ph, INTRO + 2, THEME, 95); line(pn, ph, INTRO + 3, [(0, 6, 'G#4'), (6, 6, 'F#4'), (12, 10, 'C#4')], 79)
bass(INTRO + 3, 'drone')

# ================= Verses =================
T7 = [(0, 6), (6, 4), (10, 2), (12, 6), (18, 4), (22, 6), (28, 10)]
T8 = [(0, 4), (4, 2), (6, 4), (10, 2), (12, 6), (18, 4), (22, 6), (28, 10)]
def mk(tpl, pitches): return [(p, ln, m) for (p, ln), m in zip(tpl, pitches)]
VL = [mk(T7, ['F#4', 'G#4', 'A#4', 'C#5', 'A#4', 'B4', 'G#4']),
      mk(T7, ['F#4', 'D#4', 'F#4', 'B4', 'C#5', 'A#4', 'F#4']),
      mk(T7, ['C#4', 'D#4', 'F#4', 'A#4', 'F#4', 'D#4', 'F#4']),
      mk(T8, ['G#4', 'G#4', 'B4', 'G#4', 'E4', 'G#4', 'F#4', 'G#4'])]
def verse(b0, lines, n):
    for k in range(8):
        pick(b0 + k, vel=79 if n == 1 else 95)
        if n == 2 or k >= 4: bass(b0 + k, 'long')
        if n == 2: strings(b0 + k, vel=47)
    for j in range(4): sing(b0 + 2 * j, VL[j], lines[j])
    # piano answers in the gaps at the end of each phrase's 2nd bar (slots 16-22 are free in the voice)
    for j in range(4):
        c = PROG[b0 + 2 * j + 1]
        top = {'E6': [(16, 2, 'B4'), (18, 4, 'C#5')], 'F#add9': [(16, 2, 'A#4'), (18, 4, 'C#5')],
               'Badd9': [(16, 2, 'D#5'), (18, 4, 'C#5')], 'C#sus4': [(16, 2, 'G#4'), (18, 4, 'F#4')]}[c]
        line(pn, ph, b0 + 2 * j + 1, top, 63 if n == 1 else 79)
verse(V1, ['For-ty years she crossed the sand', 'mail bag sing-ing on her back', 'when the tide pulls out the sea', 'lays a road down to the is-land'], 1)
verse(V2, ['On her last day, fog came in', 'white as wool and thick as bread', 'half-way out she heard it turn', 'the wa-ter hiss-ing at her heels'], 2)

# ================= Choruses =================
CH7 = [(0, 4), (4, 2), (6, 6), (12, 4), (16, 2), (18, 4), (22, 16)]
CHL1 = mk(CH7, ['D#5', 'C#5', 'B4', 'F#4', 'G#4', 'C#5', 'B4'])
CHL2 = mk(CH7, ['C#5', 'C#5', 'A#4', 'F#4', 'G#4', 'A#4', 'F#4'])
CHL3 = mk([(0, 6), (6, 6), (12, 6), (18, 2), (20, 2), (22, 6), (28, 10)], ['G#4', 'B4', 'E5', 'C#5', 'B4', 'C#5', 'A#4'])
CHL4 = mk([(0, 4), (4, 2), (6, 4), (10, 2), (12, 6), (18, 4), (22, 6), (28, 16)], ['B4', 'B4', 'C#5', 'B4', 'G#4', 'B4', 'A#4', 'F#4'])
def chorus(b0, n, big=False):
    for k in range(n):
        pick(b0 + k, vel=95)
        bass(b0 + k, 'groups', vel=111 if big else 95)
        strings(b0 + k, vel=79 if big else 63)
    for k in range(0, n, 2):     # piano doubles the group starts an octave above the strings' middle note
        pass
    if big:
        line(hn, hh, b0 + 2, THEME, 79); line(hn, hh, b0 + 4, THEME_E, 79); line(hn, hh, b0 + 6, THEME_E, 95)
        line(hn, hh, b0 + 7, THEME, 95)
chorus(C1, 6); chorus(C2, 6); chorus(CF, 8, big=True)
for b0, words in ((C1, ['Count the poles, e-le-ven poles', 'keep the sea up-on your left', 'one, two, three, and one more step']),
                  (C2, ['Count the poles, e-le-ven poles', 'keep the sea up-on your left', 'one, two, three, and one more step']),
                  (CF, ['Count the poles, e-le-ven poles', 'light is cut-ting through the gray', 'one, two, three, and one more step', 'she\'s on the is-land with the mail'])):
    for j, w in enumerate(words): sing(b0 + 2 * j, [CHL1, CHL2, CHL3, CHL4][j], w)

# ================= The tide (2+2+2+2+3): instrumental storm =================
HORN = [[(0, 8, 'B3'), (8, 8, 'D#4'), (16, 6, 'G#4')], [(0, 16, 'G#4'), (16, 6, 'B4')],
        [(0, 8, 'F#4'), (8, 8, 'D#4'), (16, 6, 'C#4')], [(0, 16, 'E4'), (16, 6, 'G#4')],
        [(0, 8, 'D#4'), (8, 8, 'G#4'), (16, 6, 'B4')], [(0, 16, 'C#5'), (16, 6, 'B4')],
        [(0, 8, 'F#4'), (8, 8, 'B4'), (16, 6, 'C#5')], [(0, 22, 'C#5')]]
for k in range(8):
    strum(TIDE + k, vel=111 if k >= 4 else 95)
    bass(TIDE + k, 'tide', vel=111)
    strings(TIDE + k, vel=95 if k >= 4 else 79)
    line(hn, hh, TIDE + k, HORN[k], 95 if k >= 4 else 79)
    # piano: low octave stabs on the five group starts
    for gi, p in enumerate(starts(TIDE + k)):
        m = N(ROOT[PROG[TIDE + k]]) + 24
        pn.put(bs(TIDE + k) + p, 2, [ph(m + 12)] if gi == 4 else [ph(m)], 95 if gi in (0, 4) else 63)

# ================= The refuge: drone, voice, strings =================
RL = [mk(T8, ['G#4', 'G#4', 'F#4', 'G#4', 'C#5', 'G#4', 'F#4', 'D#4']),
      mk(T7, ['C#4', 'F#4', 'G#4', 'G#4', 'F#4', 'E4', 'B3']),
      mk(T7, ['A#3', 'C#4', 'D#4', 'F#4', 'D#4', 'C#4', 'G#3'])]
for k in range(6):
    pick(REF + k, vel=63, thumb_only=(k % 2 == 0))
    bass(REF + k, 'drone')
    strings(REF + k, vel=47 + 16 * (k >= 4))
for j, w in enumerate(['Up the lad-der, in-to the box', 'all night long the sea goes by', 'un-der-neath her, black and slow']):
    sing(REF + 2 * j, RL[j], w)
line(pn, ph, REF + 5, [(16, 2, 'G#4'), (18, 4, 'C#5')], 63)

# ================= Outro =================
for k in range(6):
    pick(OUTR + k, vel=79 - 16 * (k >= 4))
    bass(OUTR + k, 'long' if k < 5 else 'drone', vel=79)
line(pn, ph, OUTR, THEME, 79); line(pn, ph, OUTR + 1, THEME_E, 79); line(pn, ph, OUTR + 2, THEME, 79)
line(pn, ph, OUTR + 3, THEME_E, 63); line(pn, ph, OUTR + 5, THEME_END, 63)
strings(OUTR + 5, vel=47)

# ---------------- drums: frame-drum toms on group starts, cymbal swells, a full kit only in the tide ----------------
K_, SN, SS, HAT, RIDE, CRASH, T1, T2, T3, SHK = 36, 38, 37, 42, 51, 49, 48, 45, 41, 70
DR = Drums(2)
def dh(p, g, v): DR.hit(p, g, v)
def toms(bar, vel=79, snare_last=False, ride=False):
    b0 = bs(bar)
    for gi, p in enumerate(starts(bar)):
        dh(b0 + p, [T3] if gi == 0 else ([SN] if (snare_last and gi == 3) else [T2]), vel + (16 if gi == 0 else 0))
    if ride:
        for i in range(11): dh(b0 + 2 * i, RIDE, 63 if i not in (0, 3, 6, 9) else 79)
for k in range(8):
    if k >= 4: toms(V1 + k, 63)
    if k >= 6:
        for i in range(11): dh(bs(V1 + k) + 2 * i, SHK, 47 if i % 3 else 63)
    toms(V2 + k, 79)
    if k % 4 == 0: dh(bs(V2 + k), K_, 95)
    if k % 2 == 1: dh(bs(V2 + k) + 20, SS, 63)
    if k >= 4:
        for i in range(11): dh(bs(V2 + k) + 2 * i, SHK, 47 if i not in (0, 3, 6, 9) else 63)
for b0, n in ((C1, 6), (C2, 6), (CF, 8)):
    for k in range(n):
        toms(b0 + k, 95, snare_last=True, ride=True); dh(bs(b0 + k), K_, 111)
        if k == 0: dh(bs(b0 + k), CRASH, 111)
        if k == n - 1: dh(bs(b0 + k) + 20, [T1, SN], 111)
        if k % 2 == 1: dh(bs(b0 + k) + 10, K_, 95)
for k in range(8):
    b0 = bs(TIDE + k)
    for gi, p in enumerate(starts(TIDE + k)):
        dh(b0 + p, [K_] if gi in (0, 2, 4) else [SN], 111 if gi in (0, 4) else 95)
        dh(b0 + p, T3 if gi == 4 else HAT, 79)
    for i in range(11): dh(b0 + 2 * i, HAT, 63)
    if k in (0, 4): dh(b0, CRASH, 127)
    if k == 7:
        for i in range(3): dh(b0 + 16 + 2 * i, [T1, T2, T3][i], 111)
for k in range(6):
    if k % 2 == 0: dh(bs(REF + k), T3, 47)
dh(bs(REF + 5) + 16, [T3], 63); dh(bs(REF + 5) + 18, [T2], 79); dh(bs(REF + 5) + 20, [T1], 95)
for k in range(5): toms(OUTR + k, 63 if k < 4 else 47)
dh(bs(OUTR + 5), [K_, CRASH], 79)

missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor, mix=False)
write(OUT, 'Eleven Poles', TEMPO,
      [(ac, 25, 0, False, 0), (pn, 0, 1, False, 0), (st, 48, 2, False, 0), (hn, 60, 3, False, 0), (ba, 33, 4, False, 0),
       (vo, 53, 5, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(6, V.text()), mix=False,
      extra_cfg=dict(bass_track=5, rhythm_tracks=[1], drum_track=7, vocal=True, beat_slots=6))
print({k: bn(v) for k, v in SEC.items()}, 'syllables', V.count)
