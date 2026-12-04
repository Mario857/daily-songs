"""Song 3 (2026-12-04): 'The Lighthouse Keeper's Daughter' - pop rock in compound 6/8, D major, standard tuning, 60 dotted-quarter BPM."""
import sys, json
sys.path.insert(0, '/workspace/songs/2026-12-04')
import gpcore
from gpcore import *
from theory import midi, chord_pcs, chord_root_fifth

TEMPO = 120          # quarter-note BPM -> dotted-quarter pulse = 80
# D major: D E F# G A B C#
SCALE = [2, 4, 6, 7, 9, 11, 1]
def M(n, o): return midi(n, o)

GTR = [64, 59, 55, 50, 45, 40]
BASS = [43, 38, 33, 28]

# ---------------- form (all 6/8) ----------------
reset()
S = {}
def sec(name, n):
    S[name] = section(name, n, '6/8') + 1
sec('Intro (motif)', 8)
sec('Verse 1', 16)
sec('Pre-chorus 1', 4)
sec('Chorus 1', 8)
sec('Verse 2', 16)
sec('Pre-chorus 2', 4)
sec('Chorus 2', 8)
sec('Bridge (strip back)', 8)
sec('Instrumental (motif returns)', 8)
sec('Solo (motif developed)', 8)
sec('Chorus 3', 16)
sec('Chorus 4 (final)', 8)
sec('Outro (motif)', 8)
BAR_START = {i + 1: b['start'] for i, b in enumerate(gpcore.BARS)}
def bs(bar): return BAR_START[bar]
NBARS = len(gpcore.BARS)

H = {}
def setH(b0, lst):
    for i, c in enumerate(lst):
        H[b0 + i] = c if isinstance(c, list) else [(0, c)]
setH(1, ['D', 'Bm', 'G', 'A', 'D', 'Bm', 'G', 'A'])
VERSE = ['D', 'D', 'Bm', 'Bm', 'G', 'G', 'A', 'A', 'D', 'D', 'Bm', 'Bm', 'G', 'A', 'D', 'D']
PRE = ['Bm', 'G', 'A', 'A']
setH(9, VERSE)
setH(25, PRE)
CHOR = ['G', 'A', 'D', 'Bm', 'G', 'A', 'D', 'D']
setH(29, CHOR)
setH(37, VERSE)
setH(53, PRE)
setH(57, CHOR)
setH(65, ['Bm', 'Bm', 'G', 'G', 'Em', 'Em', 'A', 'A'])
setH(73, ['D', 'Bm', 'G', 'A', 'D', 'Bm', 'G', 'A'])
setH(81, ['D', 'Bm', 'G', 'A', 'D', 'Bm', 'G', 'A'])
setH(89, CHOR + CHOR)
setH(105, CHOR)
setH(113, ['D', 'Bm', 'G', 'A', 'D', 'Bm', 'G', 'D'])
assert len(H) == NBARS, (len(H), NBARS)

# voicings high-string-first; open shapes
VOIC = {
    'D':  [2, 3, 2, 0, 'x', 'x'],        # F# D A D
    'Bm': [2, 3, 4, 4, 2, 'x'],          # F# D B F# B
    'G':  [3, 3, 0, 0, 2, 3],            # G D G D A G? -> check
    'A':  [0, 2, 2, 2, 0, 'x'],          # E C# A E A
    'Em': [0, 0, 0, 2, 2, 0],
}

ac = TrackBuilder(GTR, 'Acoustic Guitar')
el = TrackBuilder(GTR, 'Electric Guitar (clean)')
ld = TrackBuilder(GTR, 'Lead Guitar')
ba = TrackBuilder(BASS, 'Bass')
dr = TrackBuilder([0] * 6, 'Drums')
pn = TrackBuilder(GTR, 'Piano')
vo = TrackBuilder(GTR, 'Voice (sung)')
sy = TrackBuilder(GTR, 'Synth doubling voice')

def chord_at(bar, slot):
    cur = H[bar][0][1]
    for s_, c in H[bar]:
        if s_ <= slot: cur = c
    return cur

def strum(tb, bar, pat, ring=True, only=None, label=True, vel_map=None):
    s = bs(bar)
    vel_map = vel_map or {}
    done = set()
    L = len(pat)
    for i, ch in enumerate(pat):
        if ch in '-.':
            continue
        j = i + 1
        while j < L and pat[j] == '-':
            j += 1
        c = chord_at(bar, i)
        frets = only(c) if only else VOIC[c]
        vel = vel_map.get(ch, {'X': ACC, 'x': MED, 'g': GHO, 'p': MED}.get(ch, MED))
        text = None
        if label and (i == 0 or any(s_ == i for s_, _ in H[bar])) and c not in done:
            text = c; done.add(c)
        tb.put(s + i, j - i, tb.shape(frets), vel, palm=(ch == 'p'), ring=ring, **({'text': text} if text else {}))

BASS_STR = {'D': 4, 'Bm': 5, 'G': 6, 'A': 5, 'Em': 6}   # lowest sounding string per voicing
def fix_order(c, order):
    return [(slot, BASS_STR[c] if strn == 5 else strn) for slot, strn in order]

def arp(tb, bar, order, vel=MED, ring=True, label=False):
    """order: list of (slot, string_number) picking single chord tones, or (slot, 'chord')."""
    s = bs(bar)
    c = chord_at(bar, 0)
    frets = VOIC[c]
    order = fix_order(c, order)
    slots = [o[0] for o in order]
    for k, (slot, strn) in enumerate(order):
        nxt = slots[k + 1] if k + 1 < len(slots) else 12
        if strn == 'chord':
            tb.put(s + slot, nxt - slot, tb.shape(frets), vel, ring=ring, **({'text': c} if (label and k == 0) else {}))
        else:
            f = frets[strn - 1]
            if f == 'x':
                continue
            tb.put(s + slot, nxt - slot, [(strn, int(f), 'normal')], vel, ring=ring)

# ---------------- MOTIF ("lighthouse beam"): 6/8, long-short; D - F# - A - G - F# - E ----------------
def motif(track, bar, octave=4, vel=MED):
    s = bs(bar)
    for off, ln, nm, oc in ((0, 4, 'D', octave), (4, 2, 'F#', octave), (6, 4, 'A', octave), (10, 2, 'B', octave)):
        st, fr = track.pitch(M(nm, oc), 0, 17)
        track.put(s + off, ln, [(st, fr, 'normal')], vel, ring=True)
def motif_b(track, bar, octave=4, vel=MED):
    """answer B: A - G - F# long-short, then E held"""
    s = bs(bar)
    for off, ln, nm in ((0, 4, 'A'), (4, 2, 'G'), (6, 6, 'F#')):
        st, fr = track.pitch(M(nm, octave), 0, 17)
        track.put(s + off, ln, [(st, fr, 'normal')], vel, ring=True)
def motif_c(track, bar, octave=4, vel=MED):
    """closing C: F# - E - D"""
    s = bs(bar)
    for off, ln, nm in ((0, 4, 'F#'), (4, 2, 'E'), (6, 6, 'D')):
        st, fr = track.pitch(M(nm, octave), 0, 17)
        track.put(s + off, ln, [(st, fr, 'normal')], vel, ring=True)

# Intro 1-6: piano/acoustic arpeggio + lead motif A B A C
ARP_6_8 = [(0, 5), (2, 4), (4, 3), (6, 2), (8, 3), (10, 4)]
for b in range(1, 9):
    arp(ac, b, ARP_6_8, GHO + 16, label=True)
    if b >= 5:
        c = chord_at(b, 0)
        pn.put(bs(b), 12, pn.shape(VOIC[c]), GHO, ring=True)
motif(ld, 1); motif_b(ld, 2); motif(ld, 3); motif_c(ld, 4)
motif(ld, 5); motif_b(ld, 6); motif(ld, 7); motif_c(ld, 8)

# ---------------- Verse: acoustic arpeggio 6/8; electric clean answers later ----------------
def verse_arr(start, second=False):
    for k in range(16):
        bar = start + k
        m = k % 4
        if not second:
            arp(ac, bar, ARP_6_8, MED, label=True)
        else:
            arp(ac, bar, [(0, 5), (2, 4), (4, 3), (6, 'chord'), (8, 3), (10, 2)], MED, label=True)
        if (second and k >= 0) or k >= 8:
            # clean electric: off-beat upstroke chanks on the '&' of the compound beats? -> slots 4 and 10 ('a' of each beat? )
            s = bs(bar)
            c = chord_at(bar, 0)
            if m in (1, 3):
                for off in (4, 10):
                    el.put(s + off, 1, el.shape(VOIC[c]), GHO, stacc=True)
verse_arr(9)
verse_arr(37, True)

# lead answers in verse 2 gaps
def lead_lick(bar, seq, vel=MED):
    s = bs(bar)
    for off, ln, nm, oc in seq:
        st, fr = ld.pitch(M(nm, oc), 0, 19)
        ld.put(s + off, ln, [(st, fr, 'normal')], vel, ring=True)
lead_lick(44, [(6, 3, 'A', 4), (9, 3, 'B', 4)])
lead_lick(46, [(6, 3, 'D', 5), (9, 3, 'C#', 5)])
lead_lick(50, [(6, 2, 'B', 4), (8, 2, 'A', 4), (10, 2, 'F#', 4)])
lead_lick(52, [(6, 6, 'E', 4)])

# ---------------- Chorus: full strum, brighter ----------------
def chorus_arr(start, nbars=8, big=False):
    for k in range(nbars):
        bar = start + k
        if k % 2 == 0:
            strum(el, bar, 'X-----x-X---')
            strum(ac, bar, 'X-x-x-X-x-x-')
        else:
            strum(el, bar, 'X-----X---x-')
            strum(ac, bar, 'X-x-x-X-x-x-')
        c = chord_at(bar, 0)
        pn.put(bs(bar), 12, pn.shape(VOIC[c]), MED if not big else ACC, ring=True)
chorus_arr(29); chorus_arr(57, 8, True); chorus_arr(89, 16, True); chorus_arr(105, 8, True)

# lead hooks in chorus (answer between vocal lines, even bars end)
for start in (29, 57, 89, 97, 105):
    for k, b in enumerate(range(start + 1, start + 8, 2)):
        if k % 2 == 0:
            lead_lick(b, [(8, 2, 'A', 4), (10, 2, 'B', 4)])
        else:
            lead_lick(b, [(8, 2, 'F#', 4), (10, 2, 'E', 4)])

# ---------------- Pre-chorus: build (piano broken, palm-muted electric eighths, acoustic pushes) ----------------
def pre_arr(start):
    for k in range(4):
        bar = start + k
        c = chord_at(bar, 0)
        s = bs(bar)
        arp(pn, bar, [(0, 5), (2, 3), (4, 2), (6, 4), (8, 3), (10, 2)], GHO + 16 if k < 2 else MED)
        # electric: palm-muted compound eighths, crescendo across 4 bars
        vel = [GHO, GHO + 16, MED, ACC][k]
        for off in range(0, 12, 2):
            if k == 3 and off in (4, 10):
                continue
            el.put(s + off, 2, el.shape(VOIC[c]), vel, palm=True, **({'text': c} if off == 0 else {}))
        if k >= 2:
            for off in (0, 6):
                ac.put(s + off, 3, ac.shape(VOIC[c]), MED)
            ac.put(s + 4, 2, ac.shape(VOIC[c]), GHO, stacc=True)
            ac.put(s + 10, 2, ac.shape(VOIC[c]), GHO, stacc=True)
pre_arr(25); pre_arr(53)

# ---------------- Bridge 65-72: strip to piano + voice, then build ----------------
for k in range(8):
    bar = 65 + k
    c = chord_at(bar, 0)
    pn.put(bs(bar), 12, pn.shape(VOIC[c]), GHO + 16, ring=True)
    if k >= 4:
        arp(ac, bar, ARP_6_8, GHO + 16)
lead_lick(69, [(0, 4, 'B', 4), (4, 2, 'D', 5), (6, 6, 'C#', 5)])
lead_lick(70, [(0, 4, 'B', 4), (4, 2, 'A', 4), (6, 6, 'G', 4)])
lead_lick(71, [(0, 4, 'A', 4), (4, 2, 'B', 4), (6, 6, 'C#', 5)])
lead_lick(72, [(0, 6, 'B', 4), (6, 3, 'A', 4), (9, 3, 'G', 4)])

# ---------------- Instrumental 73-80: motif returns in the lead, acoustic arpeggio ----------------
for k in range(8):
    bar = 73 + k
    arp(ac, bar, ARP_6_8, MED, label=True)
    c = chord_at(bar, 0)
    if k >= 4:
        strum(el, bar, 'X-----x-X---' if k % 2 == 0 else 'X-----X---x-')
motif(ld, 73); motif_b(ld, 74); motif(ld, 75); motif_c(ld, 76)
motif(ld, 77); motif_b(ld, 78); motif(ld, 79); motif_c(ld, 80)

# ---------------- Solo 81-88: motif developed ----------------
for k in range(8):
    bar = 81 + k
    strum(el, bar, 'X-----x-X---' if k % 2 == 0 else 'X-----X---x-')
lead_lick(81, [(0, 4, 'A', 4), (4, 2, 'B', 4), (6, 4, 'D', 5), (10, 2, 'E', 5)])
lead_lick(82, [(0, 4, 'D', 5), (4, 2, 'C#', 5), (6, 6, 'B', 4)])
lead_lick(83, [(0, 2, 'A', 5), (2, 2, 'B', 5), (4, 2, 'A', 5), (6, 4, 'F#', 5), (10, 2, 'E', 5)])
lead_lick(84, [(0, 4, 'D', 5), (4, 2, 'E', 5), (6, 3, 'F#', 5), (9, 3, 'A', 5)])
lead_lick(85, [(0, 4, 'B', 5), (4, 2, 'A', 5), (6, 4, 'F#', 5), (10, 2, 'E', 5)])
lead_lick(86, [(0, 4, 'D', 5), (4, 2, 'C#', 5), (6, 6, 'B', 4)])
lead_lick(87, [(0, 2, 'A', 4), (2, 2, 'B', 4), (4, 2, 'C#', 5), (6, 2, 'D', 5), (8, 2, 'E', 5), (10, 2, 'F#', 5)])
lead_lick(88, [(0, 6, 'E', 5), (6, 6, 'D', 5)])

# ---------------- Outro 113-120 ----------------
for k in range(8):
    bar = 113 + k
    arp(ac, bar, ARP_6_8, MED if k < 6 else GHO + 16, label=True)
    c = chord_at(bar, 0)
    if k < 6:
        pn.put(bs(bar), 12, pn.shape(VOIC[c]), GHO + 16, ring=True)
motif(ld, 113); motif_b(ld, 114); motif(ld, 115); motif_c(ld, 116)
motif(ld, 117); motif_b(ld, 118)
s = bs(120)
st, fr = ld.pitch(M('D', 4), 0, 17)
ld.put(s, 12, [(st, fr, 'normal')], MED, ring=True)
# ================= BASS =================
def bass_note(slot, ln, pc, vel=MED):
    midi_ = 24 + pc
    while midi_ < 28: midi_ += 12
    while midi_ > 40: midi_ -= 12
    st, fr = ba.pitch(midi_, 0, 17)
    ba.put(slot, ln, [(st, fr, 'normal')], vel)

def bass_bar(bar, style):
    s = bs(bar)
    c = chord_at(bar, 0)
    r, f = chord_root_fifth(c)
    if style == 'dotted':          # long-short: root on beat 1, 5th on beat 2 (compound beats at slots 0 and 6)
        bass_note(s + 0, 6, r, MED)
        bass_note(s + 6, 6, f, MED)
    elif style == 'root':
        bass_note(s + 0, 12, r, MED)
    elif style == 'eighths':       # compound eighth pulse: root root root | 5th 5th 5th
        for i in range(3):
            bass_note(s + i * 2, 2, r, MED if i == 0 else GHO + 16)
        for i in range(3):
            bass_note(s + 6 + i * 2, 2, f, MED if i == 0 else GHO + 16)
    elif style == 'motif':         # bass plays motif rhythm long-short
        bass_note(s + 0, 4, r, MED)
        bass_note(s + 4, 2, r, MED)
        bass_note(s + 6, 4, f, MED)
        bass_note(s + 10, 2, r, MED)

for b in range(1, 9): bass_bar(b, 'motif')
for b in range(9, 25): bass_bar(b, 'dotted')
for b in range(25, 29): bass_bar(b, 'eighths')        # pre-chorus push
for b in range(29, 37): bass_bar(b, 'eighths')
for b in range(37, 53): bass_bar(b, 'dotted')
for b in range(53, 57): bass_bar(b, 'eighths')
for b in range(57, 65): bass_bar(b, 'eighths')
for b in range(65, 69): pass                      # bridge first half: bass out
for b in range(69, 73): bass_bar(b, 'dotted')
for b in range(73, 81): bass_bar(b, 'motif')      # instrumental: bass shares motif rhythm
for b in range(81, 113): bass_bar(b, 'eighths')
for b in range(113, 117): bass_bar(b, 'motif')
for b in range(117, 120): bass_bar(b, 'dotted')
bass_note(bs(120), 12, 2, ACC)

# ================= DRUMS =================
K, SN, HH, OH, CR, RD, T1, T2, FT = 36, 38, 42, 46, 49, 51, 48, 45, 41
def drum(bar, rows):
    drums_pattern(dr, bs(bar), rows)

# 6/8 = 12 slots, two compound beats (slots 0 and 6)
for k in range(8):
    rows = [(RD, 'x---x-x---x-' if k % 2 == 0 else 'x-x-x-x-x-x-')]
    if k >= 4:
        rows.append((K, 'X-----X-----'))
    if k == 7:
        rows = [(K, 'X-----------'), (SN, '--------x-X-'), (FT, '------X---X-')]
    drum(1 + k, rows)

def d_verse(start, second=False):
    for k in range(16):
        if not second:
            if k < 8:
                rows = [(K, 'X-----X-----'), (37, '------X-----'), (HH, 'x-x-x-x-x-x-')]
            else:
                rows = [(K, 'X-----X---X-' if k % 2 == 0 else 'X---X-X-----'), (37, '------X-----'), (HH, 'x-x-x-x-x-x-')]
        else:
            if k < 8:
                rows = [(K, 'X---X-X-----' if k % 2 == 0 else 'X-----X---X-'), (SN, '------X-----'), (HH, 'x-x-x-x-x-x-')]
            else:
                rows = [(K, 'X---X-X---X-' if k % 2 == 0 else 'X-----X-X-X-'), (SN, '------X-----'), (RD, 'x-x-x-x-x-x-')]
        if k in (7,) and second:
            rows = [(K, 'X-----X-----'), (SN, '------x-x-x-'), (T1, '--------X---'), (FT, '----------X-')]
        if k == 15:
            rows = [(K, 'X-----X-----'), (SN, '------x-x-X-'), (T1, '--------X---'), (FT, '----------X-')]
        drum(start + k, rows)
d_verse(9); d_verse(37, True)

def d_pre(start):
    for k in range(4):
        if k < 2:
            rows = [(K, 'X-----X-----'), (FT, 'x-x-x-x-x-x-')]
        else:
            rows = [(K, 'X---X-X---X-'), (SN, 'x-x-x-x-x-x-' if k == 2 else 'x-X-x-X-x-X-'), (FT, '------X-----')]
        drum(start + k, rows)
d_pre(25); d_pre(53)

def d_chorus(start, nbars=8, ride=False):
    for k in range(nbars):
        cym = RD if ride else CR
        rows = [(K, 'X-----X---X-' if k % 2 == 0 else 'X---X-X-----'), (SN, '------X-----'), (cym, 'x-x-x-x-x-x-')]
        if k >= 8:
            rows = [(K, 'X---X-X---X-' if k % 2 == 0 else 'X-X---X-X---'), (SN, '------X-----'), (cym, 'x-x-x-x-x-x-'), (CR, 'X-----------')] if k == 8 else \
                   [(K, 'X---X-X---X-' if k % 2 == 0 else 'X-X---X-X---'), (SN, '------X---X-'), (cym, 'x-x-x-x-x-x-')]
        if k % 8 == 0 and k < 8: rows.append((CR, 'X-----------'))
        if k == nbars - 1:
            rows = [(K, 'X-----X-----'), (SN, '------x-x-X-'), (T1, '--------X-X-'), (FT, '----------X-')]
        drum(start + k, rows)
d_chorus(29); d_chorus(57, 8, True); d_chorus(89, 16, False); d_chorus(105, 8, True)

for k in range(8):
    if k < 4:
        rows = [(HH, 'x-----x-----')]      # bridge: hats only on the compound beats
    else:
        rows = [(K, 'X-----X-----'), (37, '------X-----'), (HH, 'x-x-x-x-x-x-')]
    if k == 7:
        rows = [(SN, '------x-x-X-'), (T1, '--------X-X-'), (FT, '----------X-'), (CR, '----------X-')]
    drum(65 + k, rows)

for k in range(8):
    rows = [(K, 'X-----X-----'), (37, '------X-----'), (RD, 'x---x-x---x-' if k % 2 == 0 else 'x-x-x-x-x-x-')]
    if k == 7:
        rows = [(K, 'X-----X-----'), (SN, '------x-x-X-'), (T1, '--------X---'), (FT, '----------X-')]
    drum(73 + k, rows)

for k in range(8):
    rows = [(K, 'X-----X---X-' if k % 2 == 0 else 'X---X-X-----'), (SN, '------X-----'), (RD, 'x-x-x-x-x-x-')]
    if k == 0: rows.append((CR, 'X-----------'))
    if k == 7:
        rows = [(K, 'X-----X-----'), (SN, '------x-x-X-'), (T1, '--------X-X-'), (FT, '----------X-')]
    drum(81 + k, rows)

for k in range(8):
    if k < 6:
        rows = [(K, 'X-----X-----'), (RD, 'x---x-x---x-' if k % 2 == 1 else 'x-----x---x-')]
    else:
        rows = [(K, 'X-----------'), (CR, 'X-----------')]
    drum(113 + k, rows)

# ================= VOCALS =================
ly = LyricPlacer(vo)
def V(nm, oc): return M(nm, oc)
def phrase(bar, offsets, pitches, text, lens=None, end=12):
    s = bs(bar)
    notes = []
    for i, off in enumerate(offsets):
        nxt = offsets[i + 1] if i + 1 < len(offsets) else end
        ln = lens[i] if lens else max(1, min(nxt - off, 4))
        notes.append((pitches[i], ln, off))
    ly.sing(s, notes, text)

# Verse lines are 2 bars of 6/8 = 24 slots. Rhythm: starts on beat 2 of bar 1 (slot 6), long-short.
VR_A = [6, 8, 10, 12, 16, 18, 20]      # 7 syllables
VR_B = [0, 2, 4, 6, 10, 12, 16, 18]    # 8 syllables
PA = [V('A',4), V('B',4), V('A',4), V('F#',4), V('E',4), V('F#',4), V('D',4)]
PB = [V('F#',4), V('E',4), V('D',4), V('E',4), V('F#',4), V('A',4), V('B',4), V('A',4)]
PC = [V('D',5), V('C#',5), V('B',4), V('A',4), V('B',4), V('A',4), V('F#',4)]
PD = [V('A',4), V('B',4), V('D',5), V('C#',5), V('B',4), V('A',4), V('G',4), V('F#',4)]

phrase(9, VR_A, PA, 'Every night she climbs the high stair', end=24)
phrase(11, VR_B, PB, 'To the lamp her dad once tended there', end=24)
phrase(13, VR_A, PC, 'She counts the ships that pass below', end=24)
phrase(15, VR_B, PD, 'And the ones that never come back home', end=24)
phrase(17, VR_A, PA, 'He told her keep the fire alight', end=24)
phrase(19, VR_B, PB, 'Even when the fog rolls in at night', end=24)
phrase(21, VR_A, PC, 'So she polishes the old glass alone', end=24)
phrase(23, VR_B, PD, 'And sings to the sea so soft-ly', end=24)

# Chorus hook: motif rhythm long-short in 6/8 (slots 0,4 | 6,10) per bar
CH_R = [0, 4, 6, 10, 12, 16, 18, 22]    # 8 syllables across 2 bars
HA = [V('D',5), V('F#',5), V('A',4), V('B',4), V('A',4), V('F#',5), V('E',5), V('D',5)]
HB = [V('B',4), V('D',5), V('E',5), V('D',5), V('C#',5), V('B',4), V('A',4), V('B',4)]
HC = [V('A',4), V('G',4), V('F#',5), V('E',5), V('F#',5), V('E',5), V('D',5), V('D',5)]
def chorus_line(bar, pitches, text):
    phrase(bar, CH_R, pitches, text, lens=[4, 2, 4, 2, 4, 2, 4, 2], end=24)
def chorus_vox(start):
    chorus_line(start + 0, HA, 'Shine, oh, light-house, shine for me now')
    chorus_line(start + 2, HB, 'Guide me home a-cross the dark sea')
    chorus_line(start + 4, HA, 'Shine, oh, light-house, shine for me now')
    chorus_line(start + 6, HC, 'Till the dawn breaks and sets me free')
chorus_vox(29)
chorus_vox(57)

# Verse 2
phrase(37, VR_A, PA, 'Last December came a storm so wild', end=24)
phrase(39, VR_B, PB, 'And the light went dark, then it faded', end=24)
phrase(41, VR_A, PC, 'She climbed the i-ron ladder high', end=24)
phrase(43, VR_B, PD, 'With a match cupped tight against the sky', end=24)
phrase(45, VR_A, PA, 'The beam came back, swept the bay', end=24)
phrase(47, VR_B, PB, 'And a fishing boat soon found its way', end=24)
phrase(49, VR_A, PC, 'Now the town tells her sto-ry', end=24)
phrase(51, VR_B, PD, 'Of the brave girl who lit the light,', end=24)

chorus_vox(89)

# Bridge 65-72
BR_R = [0, 4, 6, 10, 12, 16, 18]
phrase(65, BR_R, [V('B',4), V('D',5), V('F#',5), V('E',5), V('D',5), V('C#',5), V('B',4)], 'Did she know how brave she was', end=24)
phrase(67, BR_R, [V('G',4), V('A',4), V('B',4), V('D',5), V('B',4), V('A',4), V('G',4)], 'Or just did what love always does', end=24)
phrase(69, BR_R, [V('E',4), V('G',4), V('B',4), V('A',4), V('G',4), V('F#',4), V('E',4)], 'Now I stand right where she stood', end=24)
phrase(71, BR_R, [V('A',4), V('B',4), V('C#',5), V('B',4), V('A',4), V('G',4), V('E',4)], 'And I keep the light for good', end=24)

chorus_vox(105)

# Outro
phrase(117, [0, 4, 6, 10], [V('D',5), V('F#',5), V('A',4), V('B',4)], 'Shine, oh, light-house', end=12)
ly.sing(bs(119), [(V('D',5), 12)], 'Shine')

for e in vo.ev:
    sy.ev.append(dict(e, vel=GHO, notes=list(e['notes'])))

# ================= write file =================
song = new_song("The Lighthouse Keeper's Daughter", TEMPO, artist='Music Producer (for Mario)')
t_ac = add_track('Acoustic Guitar', GTR, 25, 0)
t_el = add_track('Electric Guitar (clean)', GTR, 27, 1)
t_ld = add_track('Lead Guitar', GTR, 27, 2)
t_ba = add_track('Bass', BASS, 33, 3)
t_dr = add_track('Drums', [0] * 6, 0, 9, percussion=True)
t_pn = add_track('Piano', GTR, 0, 4)
t_vo = add_track('Voice', GTR, 53, 5)
t_sy = add_track('Synth (doubles voice)', GTR, 81, 6)
for t, tb in ((t_ac, ac), (t_el, el), (t_ld, ld), (t_ba, ba), (t_dr, dr), (t_pn, pn), (t_vo, vo), (t_sy, sy)):
    render(t, tb.ev)
attach_lyrics(7, ly.lyrics_string())
OUT = '/workspace/songs/2026-12-04/03_Lighthouse_Keepers_Daughter_pop-rock_D-major_6-8.gp5'
gp.write(gpcore.song, OUT)
secs = gpcore.dur_seconds(TEMPO)
print('wrote', OUT, 'bars', NBARS, 'slots', gpcore.cursor, 'dur %d:%04.1f' % (secs // 60, secs % 60))

bar_chords = []
for b in range(1, NBARS + 1):
    row = []
    for s_, c in H[b]:
        r, f = chord_root_fifth(c)
        row.append([s_, r, f, chord_pcs(c)])
    bar_chords.append(row)
cfg = dict(scale=SCALE, bass_track=4, chord_tracks=[1, 6], drum_track=5, bar_chords=bar_chords, doubling_pairs=[[7, 8]])
json.dump(cfg, open(OUT.replace('.gp5', '_verify.json'), 'w'))
