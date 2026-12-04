"""Song 1 (2026-12-04): 'Iron Lantern' - thrash/modern metal in E Phrygian, drop C, 170 BPM, 4/4."""
import sys, json
sys.path.insert(0, '/workspace/songs/2026-12-04')
import gpcore
from gpcore import *

TEMPO = 170
# E Phrygian: E F G A B C D
SCALE = [4, 5, 7, 9, 11, 0, 2]
P = lambda name, oct_: ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B'].index(name) + 12 * (oct_ + 1)

# ---------------- form ----------------
reset()
S = {}
def sec(name, n):
    S[name] = section(name, n) + 1
    return S[name]
def sec7(name, n):
    S[name] = bars(name, ['7/8'] * n)[0] + 1
sec('Intro', 6)
sec('Riff A (theme)', 8)
sec('Verse 1', 16)
sec('Chorus 1', 8)
sec('Riff A (return)', 4)
sec('Verse 2', 16)
sec('Chorus 2', 8)
sec('Solo (theme in lead)', 16)
sec7('Breakdown 7/8', 12)
sec('Chorus 3', 20)
sec('Outro: Riff A', 10)
sec('Outro: final hit', 2)
BAR_START = {i + 1: b["start"] for i, b in enumerate(gpcore.BARS)}
def bs(bar): return BAR_START[bar]
import gpcore
NBARS = len(gpcore.BARS)

# ---------------- harmony per bar ----------------
# chords: E5 (E B), F5 (F C), G5, C5, D5, B5
CH = {
    'E5': (4, 11, [4, 11]), 'F5': (5, 0, [5, 0]), 'G5': (7, 2, [7, 2]),
    'C5': (0, 7, [0, 7]), 'D5': (2, 9, [2, 9]), 'B5': (11, 6, [11, 6]),
    'E': (4, 11, [4, 7, 11]), 'Am': (9, 4, [9, 0, 4]), 'F': (5, 0, [5, 9, 0]),
    'C': (0, 7, [0, 4, 7]), 'G': (7, 2, [7, 11, 2]), 'D': (2, 9, [2, 6, 9]), 'B': (11, 6, [11, 3, 6]),
    'Bb5': (10, 5, [10, 5]),
}
bar_chord_names = {}
def setc(b0, names):
    for i, n in enumerate(names):
        bar_chord_names[b0 + i] = n
V16 = ['E5', 'F5'] * 3 + ['G5', 'F5']
setc(1, ['E5'] * 6)
setc(7, ['E5', 'E5', 'F5', 'E5'] * 2)
setc(15, V16 * 2)
setc(31, ['C5', 'D5', 'E5', 'E5', 'C5', 'D5', 'F5', 'E5'])
setc(39, ['E5', 'E5', 'F5', 'E5'])
setc(43, V16 * 2)
setc(59, ['C5', 'D5', 'E5', 'E5', 'C5', 'D5', 'F5', 'E5'])
setc(67, (['E5', 'E5', 'F5', 'E5'] * 2) + ['C5', 'D5', 'E5', 'E5', 'C5', 'D5', 'F5', 'E5'])
setc(83, ['E5', 'F5'] * 6)
setc(95, ['C5', 'D5', 'E5', 'E5'] * 5)
setc(115, ['E5', 'E5', 'F5', 'E5'] * 2 + ['E5', 'F5'])
setc(125, ['E5', 'E5'])
assert len(bar_chord_names) == NBARS, (len(bar_chord_names), NBARS)

# ---------------- tunings ----------------
GTR = [62, 57, 53, 48, 43, 36]      # drop C
BASS = [45, 38, 31, 24]            # drop C bass, 4-string (A2 D2 G1 C1)
def gtr_low(pc, octave_midi_base=36):
    """root on low string 6 (C2=36) for pc; returns fret"""
    return (pc - 0) % 12
def gtr_5(pc):
    return (pc - 7) % 12   # string 5 = G2 (43)
def gtr_4(pc):
    return (pc - 0) % 12   # string 4 = C3 (48)

# ---------------- guitar rhythm ----------------
rg = TrackBuilder(GTR, 'Rhythm Guitar')
lg = TrackBuilder(GTR, 'Lead Guitar')
ba = TrackBuilder(BASS, 'Bass')
dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(GTR, 'Voice (sung)')
sy = TrackBuilder(GTR, 'Synth doubling voice')

def _fr(open_midi, pc):
    return (pc - open_midi) % 12
def power(ch):
    """root + 5th + octave, each computed on its own string (drop C: s6=C2, s5=G2, s4=C3), so no out-of-key 5ths."""
    r, f5, _ = CH[ch]
    return ['x', 'x', 'x', _fr(48, r), _fr(43, f5), _fr(36, r)]
def power3(ch):
    return power(ch)
def single_low(pc):
    return ['x', 'x', 'x', 'x', 'x', _fr(36, pc)]

def gp_(bar, pat, ch, **kw):
    rg.pattern(bs(bar), pat, power(ch), **kw)

# cell strings (16 slots per 4/4 bar), 'p' = palm-muted, 'X' = accented ringing, 'x' medium ringing, 'D' dead
THRASH_8 = 'pppppppppppppppp'
GALLOP = 'p-pp'          # forward gallop 1 . & a
RGALLOP = 'pp-p'         # reverse gallop 1 e & .
SNAP = 'p--p'            # 1 . . a
DOT8_16 = 'pp.-'         # sixteenth + dotted eighth (syncopated 16ths)

# ================= THEME (Riff A) =================
# Motif: E Phrygian. Rhythm = gallop (1 . & a) | reverse gallop with the b2 F | gallop | G F E
def lead_theme(bar, octave=1, track=None):
    track = track or lg
    s = bs(bar)
    fig = [
        (0, 2, 'E'), (2, 1, 'E'), (3, 1, 'E'),
        (4, 1, 'E'), (5, 1, 'E'), (6, 2, 'F'),
        (8, 2, 'E'), (10, 1, 'E'), (11, 1, 'E'),
        (12, 2, 'G'), (14, 1, 'F'), (15, 1, 'E'),
    ]
    for off, ln, nm in fig:
        st, fr = track.pitch(P(nm, 3 + octave), 0, 19, prefer=None)
        track.put(s + off, ln, [(st, fr, 'normal')], MED)
def lead_theme2(bar, octave=1, track=None):
    """answer phrase B: F E D | C B | E gallop | F E"""
    track = track or lg
    s = bs(bar)
    fig = [(0, 2, 'F'), (2, 2, 'E'), (4, 2, 'D'), (6, 2, 'C'), (8, 2, 'B'),
           (10, 2, 'E'), (12, 1, 'E'), (13, 1, 'E'), (14, 1, 'F'), (15, 1, 'E')]
    for off, ln, nm in fig:
        st, fr = track.pitch(P(nm, 3 + octave), 0, 19, prefer=None)
        track.put(s + off, ln, [(st, fr, 'normal')], MED)

def riffA_bar1(bar):
    s = bs(bar)
    e = power('E5'); f = power('F5'); g = power('G5')
    for off, ln in ((0, 2), (2, 1), (3, 1)):
        rg.put(s + off, ln, rg.shape(e), MED, palm=True)
    rg.put(s + 4, 1, rg.shape(e), MED, palm=True)
    rg.put(s + 5, 1, rg.shape(e), MED, palm=True)
    rg.put(s + 6, 2, rg.shape(f), ACC)
    for off, ln in ((8, 2), (10, 1), (11, 1)):
        rg.put(s + off, ln, rg.shape(e), MED, palm=True)
    rg.put(s + 12, 2, rg.shape(g), ACC)
    rg.put(s + 14, 1, rg.shape(f), MED, palm=True)
    rg.put(s + 15, 1, rg.shape(e), MED, palm=True)

def riffA_bar2(bar):
    s = bs(bar)
    for off, ln, ch in [(0, 2, 'F5'), (2, 2, 'E5'), (4, 2, 'D5'), (6, 2, 'C5')]:
        rg.put(s + off, ln, rg.shape(power(ch)), MED, palm=(off == 2))
    rg.put(s + 8, 2, [(5, _fr(43, 11), 'normal')], MED)   # single B on the 5th string (fret 4): a B5 power chord would carry F#, outside E Phrygian
    e = power('E5')
    for off, ln in ((10, 2), (12, 1), (13, 1)):
        rg.put(s + off, ln, rg.shape(e), MED, palm=True)
    rg.put(s + 14, 1, rg.shape(power('F5')), ACC)
    rg.put(s + 15, 1, rg.shape(e), MED, palm=True)

def riffA(start, nbars):
    for k in range(0, nbars, 2):
        riffA_bar1(start + k); riffA_bar2(start + k + 1)

# intro: drums 1-2 (toms), lead states theme 3-6 (2x), bass enters 3
lead_theme(3); lead_theme2(4); lead_theme(5); lead_theme2(6)

riffA(7, 8)
riffA(39, 4)
riffA(115, 8)
riffA_bar1(123)
riffA_bar2(124)
# outro final hits
rg.put(bs(125), 16, rg.shape(power('E5')), ACC, ring=True)
rg.put(bs(126), 8, rg.shape(power('F5')), ACC, ring=True)
rg.put(bs(126) + 8, 8, rg.shape(power('E5')), 127, ring=True)

# ---------- Verse (15-30, 43-58): chugging pedal E with F/G pushes (syncopated chord changes) ----------
def verse_guitars(start, second=False):
    for k in range(16):
        bar = start + k
        s = bs(bar)
        e = power('E5')
        tgt = power(bar_chord_names[bar + 1]) if k % 4 in (0, 2) else power(bar_chord_names[bar])
        m = k % 4
        if m in (0, 2) and not (second and m == 2):
            # A bar: straight palm-muted 16th chug on E; last 2 sixteenths push to next chord (syncopated chord change, L12)
            for i in range(14):
                rg.put(s + i, 1, rg.shape(e), GHO if i % 4 else MED, palm=True)
            rg.put(s + 14, 2, rg.shape(tgt), ACC, palm=True)
        elif m == 1:
            # B bar: target chord in gallops, answer
            for i in range(4):
                for off, ln in ((0, 2), (2, 1), (3, 1)):
                    rg.put(s + i * 4 + off, ln, rg.shape(power(bar_chord_names[bar])), MED, palm=True)
        elif m == 2 and second:
            # verse 2 C': dotted-8th + 16th cell (1 . . a) accents
            for i in range(4):
                rg.put(s + i * 4, 3, rg.shape(e), MED, palm=True)
                rg.put(s + i * 4 + 3, 1, rg.shape(e if i < 3 else tgt), ACC if i == 3 else GHO, palm=True)
        else:
            # C bar: sixteenth + dotted eighth (syncopated 16ths) on E, then ringing stab
            for i in range(3):
                rg.put(s + i * 4, 1, rg.shape(e), MED, palm=True)
                rg.put(s + i * 4 + 1, 3, rg.shape(e), GHO, palm=True)
            rg.put(s + 12, 2, rg.shape(tgt), ACC)
            rg.put(s + 14, 1, rg.shape(e), MED, palm=True)
            rg.put(s + 15, 1, rg.shape(e), MED, palm=True)
verse_guitars(15)
verse_guitars(43, True)

# lead answers in verse 2: short Phrygian fills in gaps (bars 50, 54, 58)
def lead_fill(bar, seq, track=None):
    track = track or lg
    s = bs(bar)
    for off, ln, nm, oc in seq:
        st, fr = track.pitch(P(nm, oc), 0, 19)
        track.put(s + off, ln, [(st, fr, 'normal')], MED)
lead_fill(50, [(8, 2, 'B', 4), (10, 2, 'C', 5), (12, 4, 'B', 4)])
lead_fill(54, [(8, 1, 'E', 5), (9, 1, 'F', 5), (10, 2, 'E', 5), (12, 4, 'D', 5)])
lead_fill(58, [(8, 2, 'G', 4), (10, 1, 'F', 4), (11, 1, 'E', 4), (12, 4, 'F', 4)])

# ---------- Chorus (31-38, 59-66, 95-110): ringing power chords C5 D5 E5 ----------
def chorus_guitars(start, nbars=8, halftime_from=None):
    for k in range(nbars):
        bar = start + k
        s = bs(bar)
        c = power(bar_chord_names[bar])
        halftime = halftime_from is not None and k >= halftime_from
        if not halftime:
            if k % 2 == 0:
                for off, ln, v in ((0, 4, ACC), (4, 2, ACC), (6, 2, MED), (8, 4, ACC), (12, 1, MED), (13, 1, MED), (14, 2, ACC)):
                    rg.put(s + off, ln, rg.shape(c), v, ring=True, accent=(v == ACC))
            else:
                for off, ln, v in ((2, 2, ACC), (4, 4, ACC), (8, 2, ACC), (10, 1, MED), (11, 1, MED), (12, 4, ACC)):
                    rg.put(s + off, ln, rg.shape(c), v, ring=True, accent=(v == ACC))
        else:
            if k % 2 == 0:
                rg.put(s + 0, 12, rg.shape(c), ACC, ring=True)
                rg.put(s + 12, 1, rg.shape(c), MED, ring=True)
                rg.put(s + 13, 3, rg.shape(c), ACC, ring=True)
            else:
                rg.put(s + 0, 8, rg.shape(c), ACC, ring=True)
                rg.put(s + 8, 6, rg.shape(c), MED, ring=True)
                rg.put(s + 14, 2, rg.shape(c), ACC, ring=True)
chorus_guitars(31); chorus_guitars(59); chorus_guitars(95, 20, halftime_from=8)

# ---------- Solo (67-82): rhythm = riff A (67-74) then chorus chords (75-82); lead plays the theme, then develops it ----------
riffA(67, 8)
chorus_guitars(75, 8)
CUT = (bs(67), bs(71))
kept = []; rg_removed = []
for e in rg.ev:
    if CUT[0] <= e['start'] < CUT[1]:
        rg_removed.append(e)   # rhythm guitar drops out; bass keeps the riff
        continue
    kept.append(e)
rg.ev = kept
for b in (67, 71):
    lead_theme(b, 1); lead_theme2(b + 1, 1)
# development: sequence of the motif rising: starts on G, on A
def lead_dev(bar, seq):
    s = bs(bar)
    for off, ln, nm, oc in seq:
        st, fr = lg.pitch(P(nm, oc), 0, 19, prefer='low')
        lg.put(s + off, ln, [(st, fr, 'normal')], ACC if off % 4 == 0 else MED)
lead_dev(69, [(0, 2, 'G', 4), (2, 1, 'G', 4), (3, 1, 'G', 4), (4, 1, 'G', 4), (5, 1, 'G', 4), (6, 2, 'A', 4),
              (8, 2, 'G', 4), (10, 1, 'G', 4), (11, 1, 'G', 4), (12, 2, 'B', 4), (14, 1, 'A', 4), (15, 1, 'G', 4)])
lead_dev(70, [(0, 2, 'A', 4), (2, 2, 'G', 4), (4, 2, 'F', 4), (6, 2, 'E', 4), (8, 2, 'D', 4),
              (10, 2, 'E', 4), (12, 1, 'E', 4), (13, 1, 'E', 4), (14, 2, 'F', 4)])
lead_dev(73, [(0, 2, 'B', 4), (2, 1, 'B', 4), (3, 1, 'B', 4), (4, 1, 'C', 5), (5, 1, 'B', 4), (6, 2, 'A', 4),
              (8, 2, 'G', 4), (10, 1, 'A', 4), (11, 1, 'G', 4), (12, 2, 'F', 4), (14, 1, 'E', 4), (15, 1, 'D', 4)])
lead_dev(74, [(0, 4, 'E', 4), (4, 4, 'F', 4), (8, 8, 'E', 4)])
# solo over chorus chords: singing longer notes + motif rhythm bursts, A B A C
lead_dev(75, [(0, 2, 'E', 5), (2, 1, 'E', 5), (3, 1, 'E', 5), (4, 1, 'D', 5), (5, 1, 'E', 5), (6, 2, 'G', 5),
              (8, 4, 'E', 5), (12, 2, 'D', 5), (14, 2, 'C', 5)])
lead_dev(76, [(0, 2, 'D', 5), (2, 1, 'D', 5), (3, 1, 'D', 5), (4, 2, 'E', 5), (6, 2, 'D', 5),
              (8, 2, 'C', 5), (10, 2, 'A', 4), (12, 4, 'A', 4)])
lead_dev(77, [(0, 2, 'B', 4), (2, 1, 'B', 4), (3, 1, 'B', 4), (4, 1, 'C', 5), (5, 1, 'B', 4), (6, 2, 'A', 4),
              (8, 2, 'G', 4), (10, 1, 'A', 4), (11, 1, 'B', 4), (12, 4, 'B', 4)])
lead_dev(78, [(0, 2, 'E', 5), (2, 2, 'D', 5), (4, 2, 'C', 5), (6, 2, 'B', 4), (8, 8, 'B', 4)])
lead_dev(79, [(0, 2, 'G', 5), (2, 1, 'G', 5), (3, 1, 'G', 5), (4, 1, 'A', 5), (5, 1, 'G', 5), (6, 2, 'E', 5),
              (8, 4, 'G', 5), (12, 2, 'E', 5), (14, 2, 'D', 5)])
lead_dev(80, [(0, 2, 'D', 5), (2, 1, 'E', 5), (3, 1, 'D', 5), (4, 2, 'C', 5), (6, 2, 'D', 5),
              (8, 2, 'E', 5), (10, 2, 'D', 5), (12, 4, 'A', 4)])
lead_dev(81, [(0, 2, 'C', 5), (2, 2, 'D', 5), (4, 2, 'E', 5), (6, 2, 'F', 5), (8, 2, 'E', 5), (10, 2, 'D', 5),
              (12, 2, 'C', 5), (14, 2, 'B', 4)])
lead_dev(82, [(0, 1, 'A', 4), (1, 1, 'B', 4), (2, 2, 'C', 5), (4, 2, 'B', 4), (6, 2, 'A', 4), (8, 8, 'G', 4)])

# ---------- Breakdown 83-94 in 7/8 (2+2+3): A B A C on E5/F5 (Phrygian bII) ----------
def breakdown(start):
    for k in range(12):
        bar = start + k
        s = bs(bar)
        c = power(bar_chord_names[bar])
        grp = k % 4
        L = gpcore.BARS[bar - 1]['len']
        if grp == 0:    # A: accent at each group start (2+2+3): slots 0, 4, 8
            acc = [0, 4, 8]
        elif grp == 1:  # B: accents move off the group starts
            acc = [0, 6, 10]
        elif grp == 2:  # A
            acc = [0, 4, 8]
        else:           # C: combines; gallop inside the 3-group (slots 8, 10, 11)
            acc = [0, 4, 8, 10, 11]
        dead = [6] if grp == 3 else []
        for o in range(0, L, 2):     # continuous palm-muted eighth chug, accents on top
            if o in dead:
                rg.put(s + o, 1, [(st, fr, 'dead') for st, fr, _ in rg.shape(c)], MED)
            elif o in acc:
                rg.put(s + o, 2, rg.shape(c), ACC, accent=True)
            else:
                rg.put(s + o, 2, rg.shape(c), GHO, palm=True)
breakdown(83)
# ================= BASS =================
def build_bass_from_rg():
    for e in sorted(rg.ev, key=lambda e: e['start']):
        lows = [GTR[st - 1] + fr for st, fr, typ in e['notes']]
        pc = min(lows) % 12
        midi = 24 + pc
        if midi < 28: midi += 12        # keep >= E1
        if midi > 40: midi -= 12        # keep <= E2
        dead = any(typ == 'dead' for _, _, typ in e['notes'])
        st, fr = ba.pitch(midi, 0, 19)
        ba.put(e['start'], e['length'], [(st, fr, 'dead' if dead else 'normal')], e['vel'], palm=e.get('palm', False))
build_bass_from_rg()
for e in rg_removed:
    lows = [GTR[st - 1] + fr for st, fr, typ in e['notes']]
    pc = min(lows) % 12
    midi = 24 + pc
    if midi < 28: midi += 12
    if midi > 40: midi -= 12
    st, fr = ba.pitch(midi, 0, 19)
    ba.put(e['start'], e['length'], [(st, fr, 'normal')], e['vel'], palm=e.get('palm', False))
# intro 3-6: bass doubles the lead theme an octave+ below (same rhythm = shared rhythm of the theme)

lead_theme(3, -1, ba); lead_theme2(4, -1, ba)

for b in (5, 6):   # bass drops to plain pedal quarters so the lead theme stands alone
    for off in (0, 4, 8, 12):
        midi = 28
        st, fr = ba.pitch(midi, 0, 19)
        ba.put(bs(b) + off, 4, [(st, fr, 'normal')], MED, palm=True)

# ================= DRUMS =================
K, SN, HH, OH, CR, RD, T1, T2, FT = 36, 38, 42, 46, 49, 51, 48, 45, 41
def drum(bar, rows):
    drums_pattern(dr, bs(bar), rows)

drum(1, [(FT, 'X-------x-------'), (T2, '----x-------x---')])
drum(2, [(FT, 'X-------x-------'), (T2, '----x-------x---'), (SN, '------------x-x-')])
drum(3, [(K, 'X-XXX-XXX-XXX-XX'), (HH, 'x-x-x-x-x-x-x-x-'), (CR, 'X---------------')])
drum(4, [(K, 'X-XXX-XXX-XXX-XX'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')])
drum(5, [(K, 'X-XXX-XXX-XXX-XX'), (SN, '----X-------X---'), (RD, 'x-x-x-x-x-x-x-x-')])
drum(6, [(K, 'X-XXX-XX--------'), (SN, '----X---x-x-X-X-'), (T1, '--------X-X-----'), (FT, '------------X-X-')])

def d_riff(bar, k, fill=False, nbars=8):
    # kick locks to gallop rhythm of riff: 0 2 3 | 4 5 6 | 8 10 11 | 12 14 15
    if k % 2 == 0:
        rows = [(K, 'X-XXX-XXX-XXX-XX'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')]
    else:
        rows = [(K, 'X-X-X-X-X-XXX-X-'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')]
    if k == 0:
        rows.append((CR, 'X---------------'))
    if fill:
        rows = [(K, 'X-XXX-XX--------'), (SN, '----X---x-x-X-X-'), (T1, '--------X-X-----'), (FT, '------------X-X-')]
    drum(bar, rows)
for start, n in ((7, 8), (39, 4), (115, 10)):
    for k in range(n):
        d_riff(start + k, k, fill=(k == n - 1))

def d_verse(start, second=False):
    for k in range(16):
        if not second:
            if k < 8:
                rows = [(K, 'X-X-X-X-X-X-X-XX'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')]
            else:
                rows = [(K, 'X-XXX-XXX-X-X-XX'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')]
        else:
            if k < 8:
                rows = [(K, 'XXXXXXXXXXXXXXXX'), (SN, '----X-------X---'), (RD, 'x-x-x-x-x-x-x-x-')]
            else:
                rows = [(K, 'XXX-XXX-XXX-XXXX'), (SN, '----X-------X---'), (RD, 'x-x-x-x-x-x-x-x-')]
        if k == 0: rows.append((CR, 'X---------------'))
        if k == 15:
            rows = [(K, 'X-X-X-X---------'), (SN, '----X---x-x-X-X-'), (T1, '--------X-X-----'), (T2, '------------X---'), (FT, '--------------X-')]
        drum(start + k, rows)
d_verse(15); d_verse(43, True)

def d_chorus(start, nbars=8, variant=0):
    for k in range(nbars):
        v = variant(k) if callable(variant) else variant
        if v == 0:
            rows = [(K, 'X-------X-X-----'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')]
        elif v == 1:
            rows = [(K, 'X-----X-X-X---X-'), (SN, '----X-------X---'), (RD, 'x---x---x---x---')]
        else:  # half-time
            rows = [(K, 'X---------X-----'), (SN, '--------X-------'), (RD, 'x---x---x---x---')]
        if k % 4 == 0: rows.append((CR, 'X---------------'))
        if k == nbars - 1:
            rows = [(K, 'X-------X-------'), (SN, '----X---x-x-X-X-'), (T1, '--------X-X-----'), (FT, '------------X-X-'), (CR, '--------------X-')]
        drum(start + k, rows)
d_chorus(31, 8, 0); d_chorus(59, 8, 1)
d_chorus(95, 20, lambda k: 0 if k < 8 else 2)

# solo drums
for k in range(16):
    bar = 67 + k
    if k < 8:
        rows = [(K, 'X-XXX-XXX-XXX-XX' if k % 2 == 0 else 'X-X-X-X-X-XXX-X-'), (SN, '----X-------X---'), (RD, 'x-x-x-x-x-x-x-x-')]
    else:
        rows = [(K, 'X-------X-X-----' if k % 2 == 0 else 'X-----X-X---X---'), (SN, '----X-------X---'), (CR if k % 4 == 0 else RD, 'x---x---x---x---')]
    if k in (0, 8): rows.append((CR, 'X---------------'))
    if k == 15:
        rows = [(K, 'X-------X-------'), (SN, '----X---X-X-X-X-'), (T1, '--------X-X-----'), (FT, '------------X-X-')]
    drum(bar, rows)

def d_break(start):
    for k in range(12):
        g = k % 4
        if g == 0:
            rows = [(K, 'X---X---X-----'), (SN, '--------X-----'), (HH, 'x-x-x-x-x-x-x-')]
        elif g == 1:
            rows = [(K, 'X-----X---X---'), (SN, '--------X-----'), (HH, 'x-x-x-x-x-x-x-')]
        elif g == 2:
            rows = [(K, 'X---X---X-----'), (SN, '--------X---X-'), (RD, 'x---x---x---x-')]
        else:
            rows = [(K, 'X---X---X-XX--'), (SN, '--------X-----'), (T1, '----X---------'), (FT, '------------X-')]
        if k == 0: rows.append((CR, 'X-------------'))
        if k == 11:
            rows = [(SN, 'X-X-X-X-X-X-X-'), (T1, '--X---X-------'), (FT, '--------X-X-X-'), (CR, '-------------X')]
        drum(start + k, rows)
d_break(83)
drum(125, [(K, 'X---------------'), (CR, 'X---------------')])
drum(126, [(K, 'X-------X-------'), (CR, 'X-------X-------'), (FT, '------------X---')])

# ================= VOCALS =================
ly = LyricPlacer(vo)
def V(nm, oc): return P(nm, oc)

VR = [(2, 2), (4, 2), (6, 1), (7, 1), (8, 4), (12, 2), (16, 2), (18, 2), (20, 4), (24, 6)]  # 10 syllables / 2 bars
def vline(bar, pitches, text, rhythm=VR):
    s = bs(bar)
    notes = [(p, ln, off - rhythm[0][0]) for (off, ln), p in zip(rhythm, pitches)]
    ly.sing(s + rhythm[0][0], notes, text)

VA1 = [V('E',4), V('F',4), V('E',4), V('E',4), V('G',4), V('F',4), V('E',4), V('D',4), V('E',4), V('E',4)]
VB1 = [V('E',4), V('F',4), V('G',4), V('F',4), V('E',4), V('D',4), V('C',4), V('D',4), V('E',4), V('F',4)]
VA2 = [V('E',4), V('F',4), V('E',4), V('E',4), V('G',4), V('F',4), V('E',4), V('D',4), V('E',4), V('G',4)]
VC1 = [V('A',4), V('G',4), V('F',4), V('E',4), V('D',4), V('C',4), V('D',4), V('E',4), V('F',4), V('E',4)]

vline(15, VA1, 'Deep un-der the hill the fur-na-ces breathe')
vline(17, VB1, 'And the el-ders count the long hours in chains')
vline(19, VA2, 'Ev-ery spark we steal we hide in our sleeves')
vline(21, VC1, 'Till the dark be-low is hum-ming our names')
vline(23, VA1, 'I was born with i-ron dust in my lungs')
vline(25, VB1, "And a moth-er's song that no-bod-y hears")
vline(27, VA2, 'She said keep one lan-tern lit for the young')
vline(29, VC1, 'So I car-ried it through thir-ty long years')

CR_R = [(0, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 2), (8, 2), (10, 2), (12, 2), (14, 2)]  # 10 syll, motif rhythm
def cline(bar, pitches, text, rhythm):
    s = bs(bar)
    notes = [(p, ln, off - rhythm[0][0]) for (off, ln), p in zip(rhythm, pitches)]
    ly.sing(s + rhythm[0][0], notes, text)
CHOR_A = [V('E',4), V('G',4), V('A',4), V('B',4), V('C',5), V('B',4), V('A',4), V('G',4), V('F',4), V('E',4)]
CHOR_B = [V('C',5), V('D',5), V('E',5), V('D',5), V('B',4), V('A',4), V('B',4), V('C',5), V('B',4), V('A',4)]
CHOR_C = [V('C',5), V('B',4), V('A',4), V('G',4), V('B',4), V('C',5), V('B',4), V('A',4), V('G',4), V('E',4)]
CHOR_D = [V('G',4), V('A',4), V('B',4), V('C',5), V('B',4), V('A',4), V('G',4), V('F',4), V('E',4), V('E',4)]
def chorus_vox(start, last='C'):
    cline(start + 0, CHOR_A, 'Hold up the i-ron lan-tern, hold it high', CR_R)
    cline(start + 2, CHOR_B, 'Let the ones who crawl be-low see the sky', CR_R)
    cline(start + 4, CHOR_A, 'Hold up the i-ron lan-tern, hold it high', CR_R)
    cline(start + 6, CHOR_C if last == 'C' else CHOR_D, 'We were forged in fi-re, we will not die', CR_R)
chorus_vox(31)
chorus_vox(59)

vline(43, VA1, 'Now the young ones whis-per down in the mine')
vline(45, VB1, 'Of a light that climbs the shaft to the door')
vline(47, VA2, 'Ev-ery hand that reach-es out grabs a sign')
vline(49, VC1, 'And the el-ders can-not count an-y more')
vline(51, VA1, 'Hear the ham-mers turn-ing in-to a drum')
vline(53, VB1, 'Hear the chains go qui-et one by one now')
vline(55, VA2, 'Ev-ery spark we hid is ris-ing to come')
vline(57, VC1, 'And the dark is break-ing un-der the sun')

BD_R = [(0, 4), (4, 4), (8, 6), (14, 4), (18, 4), (22, 6)]  # 6 syll per 2 bars (7/8), accents on group starts 0,4,8
def bdline(bar, pitches, text):
    s = bs(bar)
    notes = [(p, ln, off - BD_R[0][0]) for (off, ln), p in zip(BD_R, pitches)]
    ly.sing(s + BD_R[0][0], notes, text)
bdline(83, [V('E',4), V('F',4), V('E',4), V('B',3), V('C',4), V('B',3)], 'Break the lock, break the chain')
bdline(85, [V('E',4), V('F',4), V('D',4), V('C',4), V('D',4), V('E',4)], 'Call the fire by its name')
bdline(87, [V('E',4), V('F',4), V('E',4), V('B',3), V('C',4), V('B',3)], 'Break the lock, break the chain')
bdline(89, [V('G',4), V('F',4), V('E',4), V('C',4), V('D',4), V('E',4)], 'None crawl back down a-gain')

# Chorus 3 (95-110): 95-102 normal chorus, 103-110 half-time with longer notes
chorus_vox(95)
HT_R = [(0, 4), (4, 2), (6, 2), (8, 4), (12, 4), (16, 6), (22, 2), (24, 4), (28, 4)]  # 9 syll / 2 bars, half-time
cline(103, [V('E',4), V('G',4), V('A',4), V('B',4), V('C',5), V('B',4), V('A',4), V('G',4), V('E',4)],
      'Hold up the i-ron lan-tern, hold high', HT_R)
cline(105, [V('C',5), V('D',5), V('E',5), V('D',5), V('B',4), V('A',4), V('B',4), V('G',4), V('E',4)],
      'Now the dark be-low can fi-nally see', HT_R)
ly.sing(bs(107), [(V('A',4), 4), (V('B',4), 4), (V('C',5), 4), (V('B',4), 4), (V('A',4), 4), (V('G',4), 4), (V('F',4), 8)],
        'We are the light we car-ried')
ly.sing(bs(109), [(V('G',4), 4), (V('A',4), 4), (V('B',4), 8), (V('A',4), 4), (V('G',4), 4), (V('F',4), 4), (V('E',4), 4)],
        'Through the thir-ty years of night')

# Chorus 3 tag 111-114 (sung over half-time chorus)
cline(111, [V('E',4), V('G',4), V('A',4), V('B',4), V('C',5), V('B',4), V('A',4), V('G',4), V('E',4)],
      'Hold up the i-ron lan-tern, hold high', HT_R)
ly.sing(bs(113), [(V('A',4), 4), (V('B',4), 4), (V('C',5), 4), (V('B',4), 4), (V('G',4), 4), (V('A',4), 4), (V('B',4), 4), (V('E',4), 4)],
        'Ev-ery spark we hid is burn-ing')
# Outro 115-126
lead_theme(115, 1); lead_theme2(116, 1); lead_theme(117, 1); lead_theme2(118, 1)
lead_theme(121, 1); lead_theme2(122, 1); lead_theme(123, 1); lead_theme2(124, 1)
ly.sing(bs(119), [(V('B',4), 4), (V('C',5), 4), (V('B',4), 4), (V('A',4), 4), (V('G',4), 4), (V('F',4), 4), (V('E',4), 8)],
        'Hold up the i-ron lan-tern')
ly.sing(bs(125), [(V('E',4), 16)], 'High')

for e in vo.ev:
    sy.ev.append(dict(e, vel=GHO, notes=list(e['notes'])))

# ================= write file =================
song = new_song('Iron Lantern', TEMPO, artist='Music Producer (for Mario)')
t_rg = add_track('Rhythm Guitar (drop C)', GTR, 30, 0)
t_lg = add_track('Lead Guitar (drop C)', GTR, 29, 1)
t_ba = add_track('Bass (drop C)', BASS, 34, 2)
t_dr = add_track('Drums', [0] * 6, 0, 9, percussion=True)
t_vo = add_track('Voice', GTR, 53, 3)
t_sy = add_track('Synth (doubles voice)', GTR, 81, 4)
for t, tb in ((t_rg, rg), (t_lg, lg), (t_ba, ba), (t_dr, dr), (t_vo, vo), (t_sy, sy)):
    render(t, tb.ev)
attach_lyrics(5, ly.lyrics_string())
OUT = '/workspace/songs/2026-12-04/01_Iron_Lantern_metal_E-phrygian_dropC.gp5'
gp.write(gpcore.song, OUT)
secs = gpcore.dur_seconds(TEMPO)
print('wrote', OUT, 'bars', NBARS, 'slots', gpcore.cursor, 'dur %d:%04.1f' % (secs // 60, secs % 60))

bar_chords = []
for b in range(1, NBARS + 1):
    r, f, tones = CH[bar_chord_names[b]]
    bar_chords.append([[0, r, f, tones]])
cfg = dict(scale=SCALE, bass_track=3, chord_tracks=[1], drum_track=4, bar_chords=bar_chords)
json.dump(cfg, open(OUT.replace('.gp5', '_verify.json'), 'w'))
