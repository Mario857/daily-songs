"""Song 2 (2026-12-04): 'Last Letter on the Highway' - classic-rock storytelling, A Mixolydian, standard tuning, 112 BPM, 4/4."""
import sys, json
sys.path.insert(0, '/workspace/songs/2026-12-04')
import gpcore
from gpcore import *
from theory import midi, chord_pcs, chord_root_fifth

TEMPO = 112
# A Mixolydian: A B C# D E F# G
SCALE = [9, 11, 1, 2, 4, 6, 7]
def M(n, o): return midi(n, o)

GTR = [64, 59, 55, 50, 45, 40]      # standard, high to low
BASS = [43, 38, 33, 28]            # standard 4-string bass

# ---------------- form ----------------
reset()
S = {}
def sec(name, n):
    S[name] = section(name, n) + 1
sec('Intro (motif)', 4)
sec('Verse 1', 16)
sec('Chorus 1', 8)
sec('Verse 2', 16)
sec('Chorus 2', 8)
sec('Guitar solo (motif)', 8)
sec('Bridge (breakdown)', 8)
sec('Chorus 3', 16)
sec('Outro (motif)', 6)
BAR_START = {i + 1: b['start'] for i, b in enumerate(gpcore.BARS)}
def bs(bar): return BAR_START[bar]
NBARS = len(gpcore.BARS)

# ---------------- harmony (one or two chords per bar) ----------------
# bar -> list of (slot_in_bar, chord_symbol)
H = {}
def setH(b0, lst):
    for i, c in enumerate(lst):
        H[b0 + i] = c if isinstance(c, list) else [(0, c)]
setH(1, ['A', 'G', 'D', 'A'])
VERSE = ['A', 'A', 'G', 'G', 'D', 'D', 'A', 'A', 'A', 'A', 'G', 'G', 'D', 'E', 'A', 'A']
setH(5, VERSE)
CHOR = ['D', 'D', 'E', 'E', 'F#m', 'F#m', 'G', 'E']
setH(21, CHOR)
setH(29, VERSE)
setH(45, CHOR)
setH(53, ['A', 'G', 'D', 'A', 'A', 'G', 'D', 'E'])
setH(61, ['F#m', 'F#m', 'D', 'D', 'E', 'E', 'E', 'E'])
setH(69, CHOR + CHOR)
setH(85, ['A', 'G', 'D', 'A', 'G', 'A'])
assert len(H) == NBARS, (len(H), NBARS)

# voicings high-string-first (frets), chosen so the top voice moves stepwise
VOIC = {
    'A':   ['x', 'x', '6', '7', '7', '5'],      # A E A C# E  (top E)
    'G':   ['x', 'x', '4', '5', '5', '3'],      # G D G B D   (top D)
    'D':   ['x', 'x', '7', '7', '5', 'x'],      # A D F# A    (top A)
    'E':   ['x', 'x', '9', '9', '7', 'x'],      # B E G# B    (top B)
    'F#m': [2, 2, 2, 4, 4, 2],                 # F# C# A F# C# F#  (top F#)
    'Asus2': ['x', 'x', '2', '2', '0', 'x'],
    'Dsus2': ['x', 'x', '0', '2', '3', 'x'],    # A D E A
}

# ---------------- tracks ----------------
ac = TrackBuilder(GTR, 'Acoustic Guitar')
el = TrackBuilder(GTR, 'Electric Guitar (rhythm)')
ld = TrackBuilder(GTR, 'Lead Guitar')
ba = TrackBuilder(BASS, 'Bass')
dr = TrackBuilder([0] * 6, 'Drums')
og = TrackBuilder(GTR, 'Hammond Organ')
vo = TrackBuilder(GTR, 'Voice (sung)')
sy = TrackBuilder(GTR, 'Synth doubling voice')

def chord_at(bar, slot):
    cur = H[bar][0][1]
    for s_, c in H[bar]:
        if s_ <= slot: cur = c
    return cur

def strum(tb, bar, pat, vel_map=None, ring=True, only=None, label=True, **kw):
    """pat: one char per slot; chord taken from harmony at that slot. X accent, x medium, g ghost, p palm-mute."""
    s = bs(bar)
    vel_map = vel_map or {}
    done_labels = set()
    for i, ch in enumerate(pat):
        if ch in '-.':
            continue
        j = i + 1
        while j < len(pat) and pat[j] == '-':
            j += 1
        c = chord_at(bar, i)
        if only is not None:
            frets = only(c)
        else:
            frets = VOIC[c]
        vel = vel_map.get(ch, {'X': ACC, 'x': MED, 'g': GHO, 'p': MED}.get(ch, MED))
        text = None
        if label and (i == 0 or any(s_ == i for s_, _ in H[bar])) and c not in done_labels:
            text = c; done_labels.add(c)
        tb.put(s + i, j - i, tb.shape(frets), vel, palm=(ch == 'p'), ring=ring, **({'text': text} if text else {}))

# ---------------- MOTIF: "letter" figure (3+3+2 dotted feel) ----------------
# rhythm in eighths: dotted quarter, dotted quarter, quarter = 3+3+2 eighths. Pitches A - B - C# (rising, question)
def motif(track, bar, octave=4, vel=MED, ring=True, shift=0):
    s = bs(bar) + shift
    for off, ln, nm in ((0, 6, 'A'), (6, 6, 'B'), (12, 4, 'C#')):
        st, fr = track.pitch(M(nm, octave), 0, 17)
        track.put(s + off, ln, [(st, fr, 'normal')], vel, ring=ring)
def motif_answer(track, bar, octave=4, vel=MED, ring=True):
    # B: E - D - C#  falling answer;  C closing: C# - B - A
    s = bs(bar)
    for off, ln, nm in ((0, 6, 'E'), (6, 6, 'D'), (12, 4, 'C#')):
        st, fr = track.pitch(M(nm, octave), 0, 17)
        track.put(s + off, ln, [(st, fr, 'normal')], vel, ring=ring)

# Intro 1-4: lead plays motif A, answer B, A, closing C over acoustic/organ pads
motif(ld, 1); motif_answer(ld, 2); motif(ld, 3)
s = bs(4)
for off, ln, nm in ((0, 6, 'C#'), (6, 6, 'B'), (12, 4, 'A')):
    st, fr = ld.pitch(M(nm, 4), 0, 17)
    ld.put(s + off, ln, [(st, fr, 'normal')], MED, ring=True)
for b in range(1, 5):
    strum(ac, b, 'X-------x-------', ring=True)
    og.put(bs(b), 16, og.shape(VOIC[chord_at(b, 0)]), GHO, ring=True)

# ---------------- Verse: acoustic strum, electric answers ----------------
# acoustic strum pattern (eighth grid: X = accent down, x = medium, g ghost up): 'X- g- x- g-' x2 with pushes
VA_ODD = 'X-x-g-X-x-g-X-g-'          # down on beats, up (lighter) on the '&'
VA_EVEN = 'X-x-g-X-x-g-X-g-'
def verse_arr(start, second=False):
    for k in range(16):
        bar = start + k
        m = k % 4
        if not second:
            strum(ac, bar, VA_ODD if m % 2 == 0 else VA_EVEN)
        else:
            strum(ac, bar, 'X-g-x-g-X-g-x-g-' if m % 2 == 0 else 'X-g-x-g-x-X-g-x-')
        # electric guitar: palm-muted off-beat answers (call and response with acoustic)
        c = chord_at(bar, 0)
        if k >= 8 or second:
            s = bs(bar)
            fr = VOIC[c]
            if m in (1, 3):
                for off in (6, 14):
                    el.put(s + off, 1, el.shape(fr), GHO, palm=True, stacc=True)
            if m == 3:
                for off in (10,):
                    el.put(s + off, 1, el.shape(fr), GHO, palm=True, stacc=True)
verse_arr(5)
verse_arr(29, True)
# verse 2: lead answers vocal in gaps (last beat of lines: bars 8, 12, 16 ... ) -- short motif fragments
def lead_lick(bar, seq, octave_default=4, vel=MED):
    s = bs(bar)
    for off, ln, nm, oc in seq:
        st, fr = ld.pitch(M(nm, oc), 0, 19)
        ld.put(s + off, ln, [(st, fr, 'normal')], vel)
lead_lick(34, [(12, 2, 'E', 4), (14, 2, 'D', 4)])
lead_lick(36, [(12, 3, 'C#', 5), (15, 1, 'B', 4)])
lead_lick(42, [(12, 2, 'A', 4), (14, 2, 'B', 4)])
lead_lick(44, [(8, 2, 'C#', 5), (10, 2, 'B', 4), (12, 4, 'A', 4)])

# ---------------- Chorus: full band, ringing chords, Hammond ----------------
def chorus_arr(start, nbars=8, big=False):
    for k in range(nbars):
        bar = start + k
        if k % 2 == 0:
            strum(el, bar, 'X---x---X---x-x-')
            strum(ac, bar, 'X-g-x-g-X-g-x-g-')
        else:
            strum(el, bar, 'X---x---x-X---x-')
            strum(ac, bar, 'X-g-x-g-X-g-x-g-')
        c = chord_at(bar, 0)
        og.put(bs(bar), 16, og.shape(VOIC[c]), MED if not big else ACC, ring=True)
chorus_arr(21)
chorus_arr(45, 8, True)
chorus_arr(69, 16, True)

# lead hooks answering vocal in chorus (offbeats between vocal phrases: even bars)
def chorus_lead(start):
    for k, b in enumerate(range(start + 1, start + 8, 2)):
        s = bs(b)
        if k % 2 == 0:
            seq = [(10, 2, 'E', 5), (12, 2, 'D', 5), (14, 2, 'C#', 5)]
        else:
            seq = [(10, 2, 'C#', 5), (12, 2, 'B', 4), (14, 2, 'A', 4)]
        for off, ln, nm, oc in seq:
            st, fr = ld.pitch(M(nm, oc), 0, 19)
            ld.put(s + off, ln, [(st, fr, 'normal')], MED)
chorus_lead(21); chorus_lead(45); chorus_lead(69)

# ---------------- Solo 53-60: motif developed by lead over riff chords ----------------
for k in range(8):
    bar = 53 + k
    strum(el, bar, 'X---x---X---x-x-' if k % 2 == 0 else 'X---x---x-X---x-')
motif(ld, 53, 4)
motif_answer(ld, 54, 4)
lead_lick(55, [(0, 3, 'A', 5), (3, 3, 'B', 5), (6, 2, 'C#', 5), (8, 4, 'D', 5), (12, 2, 'C#', 5), (14, 2, 'B', 4)])
lead_lick(56, [(0, 6, 'A', 4), (6, 2, 'B', 4), (8, 2, 'C#', 5), (10, 2, 'E', 5), (12, 4, 'D', 5)])
lead_lick(57, [(0, 3, 'E', 5), (3, 3, 'F#', 5), (6, 2, 'E', 5), (8, 4, 'C#', 5), (12, 2, 'B', 4), (14, 2, 'A', 4)])
lead_lick(58, [(0, 3, 'B', 4), (3, 3, 'C#', 5), (6, 2, 'D', 5), (8, 4, 'E', 5), (12, 4, 'D', 5)])
lead_lick(59, [(0, 3, 'C#', 5), (3, 3, 'B', 4), (6, 2, 'A', 4), (8, 2, 'B', 4), (10, 2, 'C#', 5), (12, 4, 'D', 5)])
lead_lick(60, [(0, 2, 'E', 5), (2, 2, 'D', 5), (4, 2, 'C#', 5), (6, 2, 'B', 4), (8, 8, 'B', 4)])

# ---------------- Bridge 61-68: stripped to acoustic + voice, half-time ----------------
for k in range(8):
    bar = 61 + k
    if k < 4:
        strum(ac, bar, 'X-------x---x---')
    else:
        strum(ac, bar, 'X---x---x---x-x-')
# lead: long motif in octaves feel - single line
lead_lick(65, [(0, 6, 'B', 4), (6, 6, 'C#', 5), (12, 4, 'D', 5)])
lead_lick(66, [(0, 6, 'C#', 5), (6, 6, 'B', 4), (12, 4, 'G#', 4)][:0] + [(0, 6, 'C#', 5), (6, 6, 'B', 4), (12, 4, 'B', 4)])
lead_lick(67, [(0, 6, 'A', 4), (6, 6, 'B', 4), (12, 4, 'C#', 5)])
lead_lick(68, [(0, 8, 'B', 4), (8, 4, 'A', 4), (12, 4, 'G', 4)])

# ---------------- Outro 85-90: motif returns on lead, band thins ----------------
for k in range(6):
    bar = 85 + k
    if k < 4:
        strum(el, bar, 'X---x---X---x-x-' if k % 2 == 0 else 'X---x---x-X---x-')
        strum(ac, bar, 'X-g-x-g-X-g-x-g-')
    else:
        strum(ac, bar, 'X-------x-------')
    c = chord_at(bar, 0)
    if k < 4:
        og.put(bs(bar), 16, og.shape(VOIC[c]), MED, ring=True)
motif(ld, 85, 4); motif_answer(ld, 86, 4); motif(ld, 87, 4)
s = bs(88)
for off, ln, nm in ((0, 6, 'C#'), (6, 6, 'B'), (12, 4, 'A')):
    st, fr = ld.pitch(M(nm, 4), 0, 17)
    ld.put(s + off, ln, [(st, fr, 'normal')], MED, ring=True)
motif(ld, 89, 4)
s = bs(90)
st, fr = ld.pitch(M('A', 4), 0, 17)
ld.put(s, 16, [(st, fr, 'normal')], MED, ring=True)
# ================= BASS =================
def bass_note(slot, ln, pc, vel=MED, octave_hint=None, **kw):
    """place bass pitch class pc in the low register E1..E2 (midi 28..40)"""
    midi_ = 24 + pc
    while midi_ < 28: midi_ += 12
    while midi_ > 40: midi_ -= 12
    st, fr = ba.pitch(midi_, 0, 17)
    ba.put(slot, ln, [(st, fr, 'normal')], vel, **kw)

def bass_bar(bar, style):
    s = bs(bar)
    segs = H[bar]
    def chord_for(slot):
        c = segs[0][1]
        for s_, cc in segs:
            if s_ <= slot: c = cc
        return c
    if style == 'eighth':          # pumping eighths, each note twice: root, root, 5th, 5th
        for i in range(8):
            slot = i * 2
            c = chord_for(slot)
            r, f = chord_root_fifth(c)
            pc = f if i in (4, 5) else r

            bass_note(s + slot, 2, pc, MED if i % 2 == 0 else GHO + 16)
    elif style == 'root5':         # root on beats, 5th on the '&'
        for i in range(8):
            slot = i * 2
            c = chord_for(slot)
            r, f = chord_root_fifth(c)
            pc = f if i in (3, 7) else r
            ln = 2
            bass_note(s + slot, ln, pc, MED)
    elif style == 'half':          # half-note roots (bridge, spacious)
        for s_, c in segs:
            r, f = chord_root_fifth(c)
            bass_note(s + s_, 8, r, MED)
        if len(segs) == 1:
            r, f = chord_root_fifth(segs[0][1])
            bass_note(s + 8, 8, f, GHO + 16)
    elif style == 'quarters':
        for i in range(4):
            slot = i * 4
            c = chord_for(slot)
            r, f = chord_root_fifth(c)
            bass_note(s + slot, 4, r if i != 3 else f, MED)
    elif style == 'motif':         # bass plays the motif rhythm: 3+3+2
        c = chord_for(0)
        r, f = chord_root_fifth(c)
        bass_note(s + 0, 6, r, MED)
        bass_note(s + 6, 6, r, MED)
        bass_note(s + 12, 4, f, MED)

for b in range(1, 5): bass_bar(b, 'motif')
for b in range(5, 21): bass_bar(b, 'eighth' if b < 13 else 'root5')
for b in range(21, 29): bass_bar(b, 'eighth')
for b in range(29, 45): bass_bar(b, 'eighth')
for b in range(45, 53): bass_bar(b, 'eighth')
for b in range(53, 61): bass_bar(b, 'root5')
for b in range(61, 65): pass                      # bridge first half: bass out
for b in range(65, 69): bass_bar(b, 'half')
for b in range(69, 85): bass_bar(b, 'eighth')
for b in range(85, 89): bass_bar(b, 'motif')
bass_bar(89, 'half')
bass_note(bs(90), 16, 9, ACC)

# ================= DRUMS =================
K, SN, HH, OH, CR, RD, T1, T2, FT = 36, 38, 42, 46, 49, 51, 48, 45, 41
def drum(bar, rows):
    drums_pattern(dr, bs(bar), rows)

drum(1, [(FT, 'X-----------x---'), (RD, 'x-----x---x-----')])
drum(2, [(FT, 'X-----------x---'), (RD, 'x-----x---x-----')])
drum(3, [(FT, 'X-----------x---'), (RD, 'x-----x---x-----'), (SN, '--------g-------')])
drum(4, [(K, 'X-----X---X-----'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')])

def d_verse(start, second=False):
    for k in range(16):
        if not second:
            rows = [(K, 'X-------X-X-----' if k % 2 == 0 else 'X-------X-----X-'), (SN, '----g-------g---'), (HH, 'x-x-x-x-x-x-x-x-')]
            # cross-stick on 2 & 4 in verse 1 (quiet)
            rows = [(K, 'X-------X-X-----' if k % 2 == 0 else 'X-------X-----X-'), (37, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')]
        else:
            rows = [(K, 'X-------X-X-----' if k % 2 == 0 else 'X-----X-X-------'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')]
        if k == 15:
            rows = [(K, 'X-------X-------'), (SN, '----X---x-x-X-X-'), (T1, '--------X-X-----'), (FT, '------------X-X-')]
        drum(start + k, rows)
d_verse(5); d_verse(29, True)

def d_chorus(start, nbars=8, ride=False):
    for k in range(nbars):
        cym = RD if ride else HH
        rows = [(K, 'X-------X-X-----' if k % 2 == 0 else 'X-----X-X---X---'), (SN, '----X-------X---'), (cym, 'x-x-x-x-x-x-x-x-')]
        if k % 8 == 0: rows.append((CR, 'X---------------'))
        if k == nbars - 1:
            rows = [(K, 'X-------X-------'), (SN, '----X---x-x-X-X-'), (T1, '--------X-X-----'), (FT, '------------X-X-'), (CR, '--------------X-')]
        drum(start + k, rows)
d_chorus(21); d_chorus(45, 8, True); d_chorus(69, 16, False)

for k in range(8):
    rows = [(K, 'X-------X-X-----' if k % 2 == 0 else 'X-----X-X---X---'), (SN, '----X-------X---'), (RD, 'x-x-x-x-x-x-x-x-')]
    if k == 0: rows.append((CR, 'X---------------'))
    if k == 7:
        rows = [(K, 'X-------X-------'), (SN, '----X---x-x-X-X-'), (T1, '--------X-X-----'), (FT, '------------X-X-')]
    drum(53 + k, rows)

for k in range(8):
    if k < 4:
        rows = [(RD, 'x-----x---x-----')]          # bridge: ride bell-like pulse only
    else:
        rows = [(K, 'X---------X-----'), (SN, '--------X-------'), (HH, 'x---x---x---x---')]   # half-time
    if k == 7:
        rows = [(SN, '--------x-x-X-X-'), (T1, '----------X-X---'), (FT, '------------X-X-'), (CR, '--------------X-')]
    drum(61 + k, rows)

for k in range(6):
    if k < 4:
        rows = [(K, 'X-----X---X-----'), (SN, '----X-------X---'), (RD, 'x-----x---x-----')]
    else:
        rows = [(K, 'X---------------'), (CR, 'X---------------')]
    drum(85 + k, rows)

# ================= VOCALS =================
ly = LyricPlacer(vo)
def V(nm, oc): return M(nm, oc)
def vline(bar, notes_spec, text):
    """notes_spec: list of (pitch, length, offset_from_bar_start)"""
    s = bs(bar)
    ly.sing(s, [(p, ln, off) for (p, ln, off) in notes_spec], text)

# Verse lines are 2 bars long; rhythm of the vocal follows the 3+3+2 motif feel
# Phrase A (call): starts on the '&' of 1 ; B (answer): starts on beat 1 with longer notes
VR_A = [2, 4, 6, 8, 10, 12, 14, 16, 20, 24]      # offsets (slots) of 10 syllables across 2 bars
VR_B = [0, 2, 4, 6, 8, 12, 16, 18, 20, 24]
def phrase(bar, offsets, pitches, text, lens=None):
    s = bs(bar)
    notes = []
    for i, off in enumerate(offsets):
        nxt = offsets[i + 1] if i + 1 < len(offsets) else off + 4
        ln = (lens[i] if lens else max(1, min(nxt - off, 4)))
        notes.append((pitches[i], ln, off))
    ly.sing(s, notes, text)

PA = [V('E',4), V('E',4), V('F#',4), V('E',4), V('C#',4), V('E',4), V('D',4), V('C#',4), V('B',3), V('C#',4)]
PB = [V('C#',4), V('D',4), V('E',4), V('D',4), V('C#',4), V('B',3), V('A',3), V('B',3), V('C#',4), V('B',3)]
PA2 = [V('E',4), V('F#',4), V('E',4), V('C#',4), V('E',4), V('F#',4), V('E',4), V('D',4), V('C#',4), V('B',3)]
PC_ = [V('A',4), V('G',4), V('F#',4), V('E',4), V('D',4), V('C#',4), V('B',3), V('C#',4), V('D',4), V('C#',4)]

phrase(5, VR_A, PA, 'Thir-ty years of dust on a card-board box')
phrase(7, VR_B, PB, 'In the at-tic where the win-ter wind knocks')
phrase(9, VR_A, PA2, "Found a let-ter in my fa-ther's own hand")
phrase(11, VR_B, PC_, "A map to a town I don't un-der-stand")
phrase(13, VR_A, PA, 'So I packed the truck and I chased the dawn')
phrase(15, VR_B, PB, 'The ra-di-o low and the mile signs gone')
phrase(17, VR_A, PA2, 'Ev-ery town I pass has a church, a store')
phrase(19, VR_B, PC_, 'And a road that keeps on ask-ing for more')

# Chorus hook: motif rhythm 3+3+2 in the voice: "Mile marker nine, I'm coming home"
# Chorus hook: motif rhythm (dotted-quarter, dotted-quarter, quarter = 3+3+2 eighths) in bar 1 of each 2-bar line
CH_R = [0, 6, 12, 16, 20, 22, 24, 28]             # 8 syllables across 2 bars; 3+3+2 motif in bar 1
def chorus_line(bar, pitches, text):
    phrase(bar, CH_R, pitches, text, lens=[6, 6, 4, 4, 2, 2, 4, 4])
HA = [V('A',4), V('B',4), V('C#',5), V('C#',5), V('B',4), V('A',4), V('B',4), V('A',4)]
HB = [V('E',5), V('D',5), V('C#',5), V('B',4), V('C#',5), V('D',5), V('B',4), V('A',4)]
HC = [V('A',4), V('B',4), V('C#',5), V('D',5), V('C#',5), V('B',4), V('A',4), V('A',4)]
def chorus_vox(start, last=HC):
    chorus_line(start + 0, HA, 'Mile mar-ker nine, I\'m com-ing home')
    chorus_line(start + 2, HB, 'Down the long road I used to roam')
    chorus_line(start + 4, HA, 'Mile mar-ker nine, I\'m com-ing home')
    chorus_line(start + 6, last, 'The let-ter that I left a-lone')
chorus_vox(21)
chorus_vox(45)

# Verse 2
phrase(29, VR_A, PA, 'At the din-er by the old coun-ty line')
phrase(31, VR_B, PB, 'There sits a wai-tress with my moth-er\'s eyes')
phrase(33, VR_A, PA2, 'She said son, you look like some-one I knew')
phrase(35, VR_B, PC_, 'He drove west with a heart-ache or two now')
phrase(37, VR_A, PA, 'I showed her the let-ter, she read it slow')
phrase(39, VR_B, PB, 'Said he wrote it the night he had to go')
phrase(41, VR_A, PA2, 'The map was a pro-mise he could-n\'t keep')
phrase(43, VR_B, PC_, 'But the road still calls and it runs so deep')

chorus_vox(69)
# chorus 3 second half (77-84): same hook, fuller
chorus_vox(77, HC)

# Bridge 61-68: stripped, new words, motif in voice
BR_R = [0, 6, 12, 16, 20, 22, 26, 28]   # motif 3+3+2 then answer
phrase(61, BR_R, [V('F#',4), V('A',4), V('C#',5), V('B',4), V('A',4), V('B',4), V('A',4), V('F#',4)], 'Did he find what he was seek-ing', lens=[6, 6, 4, 4, 2, 2, 2, 4])
phrase(63, BR_R, [V('D',5), V('C#',5), V('A',4), V('B',4), V('C#',5), V('B',4), V('A',4), V('F#',4)], 'Or just a high-way and closed door', lens=[6, 6, 4, 4, 2, 2, 2, 4])
phrase(65, BR_R, [V('E',4), V('F#',4), V('G',4), V('A',4), V('B',4), V('A',4), V('G',4), V('E',4)], 'I don\'t know, but I will drive on', lens=[6, 6, 4, 4, 2, 2, 2, 4])
phrase(67, BR_R, [V('D',5), V('C#',5), V('B',4), V('A',4), V('B',4), V('A',4), V('G',4), V('E',4)], 'Till the last of the night is gone', lens=[6, 6, 4, 4, 2, 2, 2, 4])

# Outro
phrase(89, [0, 6, 12, 14], [V('A',4), V('B',4), V('C#',5), V('B',4)], 'Mile mar-ker nine', lens=[6, 6, 2, 2])
ly.sing(bs(90), [(V('A',4), 16)], 'Home')

for e in vo.ev:
    sy.ev.append(dict(e, vel=GHO, notes=list(e['notes'])))

# ================= write file =================
song = new_song('Last Letter on the Highway', TEMPO, artist='Music Producer (for Mario)')
t_ac = add_track('Acoustic Guitar', GTR, 25, 0)
t_el = add_track('Electric Guitar (rhythm)', GTR, 29, 1)
t_ld = add_track('Lead Guitar', GTR, 30, 2)
t_ba = add_track('Bass', BASS, 33, 3)
t_dr = add_track('Drums', [0] * 6, 0, 9, percussion=True)
t_og = add_track('Hammond Organ', GTR, 16, 4)
t_vo = add_track('Voice', GTR, 53, 5)
t_sy = add_track('Synth (doubles voice)', GTR, 81, 6)
for t, tb in ((t_ac, ac), (t_el, el), (t_ld, ld), (t_ba, ba), (t_dr, dr), (t_og, og), (t_vo, vo), (t_sy, sy)):
    render(t, tb.ev)
attach_lyrics(7, ly.lyrics_string())
OUT = '/workspace/songs/2026-12-04/02_Last_Letter_on_the_Highway_classic-rock_A-mixolydian.gp5'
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
cfg = dict(scale=SCALE, bass_track=4, chord_tracks=[1, 2], drum_track=5, bar_chords=bar_chords, doubling_pairs=[[7, 8]])
json.dump(cfg, open(OUT.replace('.gp5', '_verify.json'), 'w'))

