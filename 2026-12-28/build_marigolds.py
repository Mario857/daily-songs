#!/usr/bin/env python3
"""Build 'Marigolds on Market Morning' - upbeat pop rock storytelling, Eb Ionian, Eb standard.
Written from scratch for 2026-12-28."""
import bisect, os, sys
import guitarpro as gp
from guitarpro import (Song, Track, Measure, MeasureHeader, GuitarString, MidiChannel, Marker,
                       Beat, Duration, Note, NoteType, BeatStatus, Tuplet, TimeSignature)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "01_Marigolds_on_Market_Morning_pop-rock_Eb-ionian_Eb-standard.gp5")
TEMPO = 126

# ---------------------------------------------------------------- bars / metres
METERS = {'4/4': (16, 4, 4, [4, 4, 4, 4]), '2/4': (8, 2, 4, [4, 4]), '6/4': (24, 6, 4, [4] * 6)}
BARS, cursor = [], 0
SECTIONS = []
def bars(name, meters):
    global cursor
    SECTIONS.append((name, len(BARS) + 1))
    starts = []
    for i, m in enumerate(meters):
        L, num, den, groups = METERS[m]
        BARS.append(dict(start=cursor, len=L, ts=(num, den), groups=groups, meter=m,
                         marker=name if i == 0 else None))
        starts.append(cursor); cursor += L
    return starts

bars("Intro", ['4/4'] * 8)
bars("Verse 1", ['4/4'] * 16)
bars("Pre-Chorus 1", ['4/4'] * 6 + ['2/4'])
bars("Chorus 1", ['4/4'] * 8)
bars("Verse 2", ['4/4'] * 16)
bars("Pre-Chorus 2", ['4/4'] * 6 + ['2/4'])
bars("Chorus 2", ['4/4'] * 8)
bars("Bridge", ['6/4'] * 4)
bars("Guitar Solo", ['4/4'] * 8)
bars("Final Chorus", ['4/4'] * 8)
bars("Outro", ['4/4'] * 4)
NB = len(BARS)
STARTS = [b['start'] for b in BARS]
def bs(bar):  # start slot of 1-based bar
    return STARTS[bar - 1]
def blen(bar):
    return BARS[bar - 1]['len']

# ---------------------------------------------------------------- harmony
# chord -> (acoustic voicing [(string, fret)], electric power/partial voicing, bass root midi, chord tones pc)
CHORDS = {
    'Eb':  ([(6, 0), (5, 2), (4, 2), (3, 1), (2, 0), (1, 0)], [(6, 0), (5, 2), (4, 2)], 27, {3, 7, 10}),
    'Ab':  ([(5, 0), (4, 2), (3, 2), (2, 2), (1, 0)],         [(5, 0), (4, 2), (3, 2)], 32, {8, 0, 3}),
    'Bb':  ([(5, 2), (4, 4), (3, 4), (2, 4), (1, 2)],         [(5, 2), (4, 4), (3, 4)], 34, {10, 2, 5}),
    'Cm':  ([(5, 4), (4, 6), (3, 6), (2, 5), (1, 4)],         [(5, 4), (4, 6), (3, 6)], 36, {0, 3, 7}),
    'Fm':  ([(6, 2), (5, 4), (4, 4), (3, 2), (2, 2), (1, 2)], [(6, 2), (5, 4), (4, 4)], 29, {5, 8, 0}),
    'Gm':  ([(6, 4), (5, 6), (4, 6), (3, 4), (2, 4), (1, 4)], [(6, 4), (5, 6), (4, 6)], 31, {7, 10, 2}),
    'Bbsus4': ([(5, 2), (4, 4), (3, 4), (2, 5), (1, 2)],      [(5, 2), (4, 4), (3, 4)], 34, {10, 3, 5}),
}
# harmony timeline: list of (bar, slot_in_bar, chord) changes
HARM = []
def harm(bar, chord, slot=0):
    HARM.append((bs(bar) + slot, chord))

INTRO = ['Eb', 'Eb', 'Ab', 'Ab', 'Cm', 'Ab', 'Bb', 'Bb']
VERSE = ['Eb', 'Ab', 'Eb', 'Bb', 'Cm', 'Ab', 'Fm', 'Bb', 'Eb', 'Ab', 'Gm', 'Cm', 'Ab', 'Bb', 'Eb', 'Bb']
VERSE2 = VERSE[:14] + ['Ab', 'Bb']
PRE = ['Ab', 'Bb', 'Cm', 'Ab', 'Fm', 'Bb', 'Bb']
CHOR = ['Eb', 'Bb', 'Cm', 'Ab', 'Eb', 'Bb', 'Ab', 'Bb']
CHOR_F = ['Eb', 'Bb', 'Cm', 'Ab', 'Eb', 'Bb', 'Ab', 'Bb']
BRIDGE = ['Cm', 'Ab', 'Fm', 'Bb']
SOLO = ['Eb', 'Bb', 'Cm', 'Ab', 'Eb', 'Bb', 'Ab', 'Bb']
OUTRO = ['Ab', 'Bb', 'Eb', 'Eb']
PLAN = {}
def plan(first, chords):
    for i, c in enumerate(chords):
        PLAN[first + i] = c
plan(1, INTRO); plan(9, VERSE); plan(25, PRE); plan(32, CHOR); plan(40, VERSE2)
plan(56, PRE); plan(63, CHOR); plan(71, BRIDGE); plan(75, SOLO); plan(83, CHOR_F); plan(91, OUTRO)
assert sorted(PLAN) == list(range(1, NB + 1)), sorted(set(range(1, NB + 1)) - set(PLAN))

# syncopated chord changes (Lizzio L12): the next chord arrives on the 'and of 4' of the bar before
SYNCOP = {31, 39, 62, 70, 82, 90}   # bars whose LAST eighth carries the next bar's chord
for b in range(1, NB + 1):
    if (b - 1) in SYNCOP:
        harm(b - 1, PLAN[b], blen(b - 1) - 2)
    harm(b, PLAN[b])
HARM.sort()
def chord_at(slot):
    i = bisect.bisect_right([h[0] for h in HARM], slot) - 1
    return HARM[i][1]

# ---------------------------------------------------------------- events
ACC, MED, GHO, SOFT = 111, 79, 47, 63
TR = {k: [] for k in ['ac', 'el', 'ld', 'bs', 'dr', 'vo']}
def bar_of(slot):
    return bisect.bisect_right(STARTS, slot)

def strum(track, bar, pattern, voicing='ac', vel_shift=0, text_chords=True, ring=True, accent_first=False):
    """pattern chars per 16th slot: X accent, x medium, g ghost, p palm-muted, d dead/percussive,
    '-' hold, '.' rest. Chord comes from the harmony timeline at each attack."""
    L = blen(bar); assert len(pattern) == L, (bar, pattern)
    base = bs(bar)
    last_ch = None
    i = 0
    while i < L:
        ch = pattern[i]
        if ch in '-.':
            i += 1; continue
        j = i + 1
        while j < L and pattern[j] == '-':
            j += 1
        chord = chord_at(base + i)
        voic = CHORDS[chord][0 if voicing == 'ac' else 1]
        vel = {'X': ACC, 'x': MED, 'g': GHO, 'p': SOFT, 'd': GHO}[ch] + vel_shift
        typ = 'dead' if ch == 'd' else 'normal'
        e = dict(start=base + i, length=j - i, vel=max(15, min(127, vel)),
                 notes=[(s, f, typ) for s, f in voic], ring=ring and ch in 'Xxg',
                 palm=ch == 'p', stacc=ch in 'pd', accent=ch == 'X')
        # alternate strumming (L9): down on beats and '&', up on 'e' and 'a'
        e['stroke'] = 'up' if i % 2 == 1 else 'down'
        if text_chords and chord != last_ch:
            e['text'] = chord; last_ch = chord
        if typ == 'dead':
            e['no_tie'] = True
        TR[track].append(e)
        i = j

NOTE_PC = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def midi(name):
    pc = NOTE_PC[name[0]]; k = 1
    if name[1] in 'b#':
        pc += -1 if name[1] == 'b' else 1; k = 2
    return 12 * (int(name[k:]) + 1) + pc

GUITAR = [63, 58, 54, 49, 44, 39]        # strings 1..6, Eb standard
BASS = [42, 37, 32, 27]                 # strings 1..4
LAST_POS = {}
def place(pitch, tuning, maxfret=19, prefer_high=False, min_string=None, max_string=None):
    cands = []
    for idx, t in enumerate(tuning):
        f = pitch - t
        if 0 <= f <= maxfret:
            cands.append((idx + 1, f))
    assert cands, pitch
    prev = LAST_POS.get(id(tuning))
    low = [c for c in cands if c[1] <= 12] or cands
    best = min(low, key=lambda c: c[1])
    if prev is not None and best[0] == prev[0] and abs(best[1] - prev[1]) > 4 and best[1] and prev[1]:
        alt = [c for c in cands if c[0] != prev[0] and c[1] <= 14]
        if alt:
            best = min(alt, key=lambda c: (abs(c[1] - prev[1]), c[1]))
    LAST_POS[id(tuning)] = best
    return best

def line(track, bar, tokens, tuning=GUITAR, vel=MED, ring=False, palm=False, voice_strings=None):
    """tokens: 'Bb4:2' note with length in slots, 'r:4' rest. Places each note on the lowest fret."""
    pos = bs(bar)
    for tk in tokens.split():
        nm, ln = tk.split(':'); ln = int(ln)
        if nm != 'r':
            p = midi(nm)
            s, f = place(p, tuning)
            TR[track].append(dict(start=pos, length=ln, vel=vel, notes=[(s, f, 'normal')], ring=ring, palm=palm))
        pos += ln
    assert pos == bs(bar) + blen(bar), (track, bar, pos - bs(bar))

# ---------------------------------------------------------------- LYRICS / VOICE
VOWELS = "aeiouy"
def sylls(text):
    return len([s for s in text.replace('-', ' ').split() if s])
LYRIC_LINES = []   # (bar, text)
SUNG = 0
def sing(bar, tokens, text, vel=95):
    """tokens 'Eb4:2' ; asserts syllable count == note count."""
    global SUNG
    n_notes = len([t for t in tokens.split() if not t.startswith('r:')])
    n_syl = sylls(text)
    assert n_notes == n_syl, (bar, text, n_notes, n_syl)
    SUNG += n_notes
    LYRIC_LINES.append(text)
    line('vo', bar, tokens, vel=vel)

# ================================================================ ACOUSTIC
# Intro: arpeggio + strum blend (L16), pick-pick-strum feel
for b in range(1, 5):
    pass
def arp(bar, seq, vel=MED):
    """seq: list of (slot, string_index_in_voicing or 'S', length, vel)"""
    base = bs(bar); L = blen(bar)
    chord_changes = sorted(set([0] + [h[0] - base for h in HARM if base < h[0] < base + L] + [L]))
    for k, (s0, s1) in enumerate(zip(chord_changes, chord_changes[1:])):
        chord = chord_at(base + s0)
        voic = CHORDS[chord][0]
        first = True
        for (slot, which, ln, v) in seq:
            if not (s0 <= slot < s1): continue
            if which == 'S':
                notes = [(s, f, 'normal') for s, f in voic[1:]]
            else:
                s, f = voic[min(which, len(voic) - 1)]; notes = [(s, f, 'normal')]
            e = dict(start=base + slot, length=min(ln, s1 - slot), vel=v, notes=notes, ring=True)
            if first:
                e['text'] = chord; first = False
            TR['ac'].append(e)

# Intro bars 1-4: picked arpeggio (eighths) with a strum on beat 3 (L16 arpeggio/strum blend)
for b in range(1, 5):
    arp(b, [(0, 0, 2, ACC), (2, 2, 2, GHO), (4, 3, 2, MED), (6, 4, 2, GHO),
            (8, 'S', 4, ACC), (12, 3, 2, MED), (14, 5 if b % 2 else 4, 2, GHO)])
# Intro bars 5-8: eighth-note strums, crescendo (L15) into the verse
for k, b in enumerate(range(5, 9)):
    strum('ac', b, 'X-x-x-x-X-x-x-x-' if b < 8 else 'X-x-x-x-X-x-X-x-', vel_shift=[-16, -16, 0, 0][k])

# Verse acoustic: sixteenth-permutation cells - scotch snap (16th + dotted 8th) and '1 e . a'
V_A = 'Xx.-x-.gXx.-x-.g'     # scotch snap cells
V_B = 'Xx.-x-g-X-.-x-.g'     # call/response: busy early, then late accents
for b in list(range(9, 25)) + list(range(40, 56)):
    i = (b - 9) if b < 40 else (b - 40)
    pat = V_A if i % 2 == 0 else V_B
    if b >= 40:
        pat = 'Xx.-xg-gXx.-xgxg' if i % 2 == 0 else 'Xx.-x-g-Xg.-xg-g'
    if i in (7, 15):
        pat = 'Xx.-x-.gX-x-X-X-'   # turnaround push
    strum('ac', b, pat, vel_shift=-16 if b < 40 else 0)

# Pre-chorus: driving eighths with accents on upbeats (L4 upbeat accents = bounce), crescendo
for first in (25, 56):
    for k in range(6):
        b = first + k
        pat = 'x-X-x-X-x-X-x-X-' if k < 4 else 'X-x-X-x-X-x-X-x-'
        strum('ac', b, pat, vel_shift=-16 if k < 2 else 0)
    strum('ac', first + 6, 'X-x-X-X-')   # 2/4 lift bar

# Chorus: big open eighth strums, accented downbeats (L3), gallop cell at phrase ends
for first, last in ((32, 39), (63, 70), (83, 90)):
    for b in range(first, last + 1):
        i = b - first
        if i % 4 == 3:
            pat = 'X-x-X-x-X---X-XX'     # gallop 1 . & a at the end of the phrase
        elif i % 4 == 1:
            pat = 'X-x-x-X-X-x-x-X-'
        else:
            pat = 'X-x-X-x-X-x-X-x-'
        if first == 83:
            pat = pat.replace('x', 'X') if i % 4 != 3 else pat
        strum('ac', b, pat)

# Bridge 6/4: boom-chick feel (L16) - bass note then upper strum, grouped 3+3 (Understanding Meter)
for k, b in enumerate(range(71, 75)):
    base = bs(b); chord = PLAN[b]; voic = CHORDS[chord][0]
    for grp in (0, 12):
        s, f = voic[0]
        TR['ac'].append(dict(start=base + grp, length=4, vel=ACC, notes=[(s, f, 'normal')], ring=True,
                             text=chord if grp == 0 else None))
        for off in (4, 8):
            TR['ac'].append(dict(start=base + grp + off, length=4, vel=GHO,
                                 notes=[(s2, f2, 'normal') for s2, f2 in voic[-3:]], ring=True))

# Solo: acoustic keeps eighth strums, lighter
for b in range(75, 83):
    strum('ac', b, 'X-x-x-x-X-x-x-x-' if b % 2 else 'X-x-x-X-X-x-x-X-', vel_shift=-16)

# Outro
strum('ac', 91, 'X-x-x-x-X-x-x-x-')
strum('ac', 92, 'X-x-x-x-X-x-X-x-')
arp(93, [(0, 0, 2, ACC), (2, 2, 2, GHO), (4, 3, 2, MED), (6, 4, 2, GHO), (8, 'S', 4, ACC), (12, 4, 2, MED), (14, 5, 2, GHO)])
strum('ac', 94, 'X---------------')

# ================================================================ ELECTRIC (crunch) : hook + power chords
HOOK = {  # the main theme: rhythm 8th 8th quarter | dotted-8th 16th quarter | 8th 8th half
    'a': "Bb4:2 C5:2 Eb5:4 Eb5:3 C5:1 Bb4:4",
    'b': "G4:2 Bb4:2 C5:4 Bb4:3 G4:1 G4:4",
    'c': "C5:2 Bb4:2 Ab4:4 Ab4:3 Ab4:1 Bb4:4",
    'd': "Bb4:2 C5:2 D5:4 C5:3 Bb4:1 Ab4:4",
    'e': "G4:2 Ab4:2 Bb4:4 Ab4:3 G4:1 F4:4",
    'f': "F4:2 G4:2 Ab4:4 G4:3 F4:1 Eb4:4",
    'end': "G4:2 Ab4:2 Bb4:4 Eb5:8",
    'a_Ab': "Ab4:2 Bb4:2 C5:4 Eb5:3 C5:1 Bb4:4",
    'd_Bb': "Bb4:2 C5:2 D5:4 C5:3 Bb4:1 F4:4",
    'end_Bb': "F4:2 Ab4:2 Bb4:4 F5:8",
    'end_Eb': "G4:2 Bb4:2 Bb4:4 Eb5:8",
    'c_Ab': "C5:2 Bb4:2 Ab4:4 Ab4:3 Bb4:1 C5:4",
}
def hook(bar, key, vel=ACC, track='el'):
    line(track, bar, HOOK[key], vel=vel, ring=True)
# Intro states the theme: a b | a c
hook(1, 'a'); hook(2, 'b'); hook(3, 'a_Ab'); hook(4, 'c')
for b in range(5, 9):
    strum('el', b, 'p-p-p-p-p-p-p-p-' if b < 8 else 'p-p-p-p-X---X-XX', voicing='el', vel_shift=-16)

# Verses: palm-muted power-chord eighths (L6), accents on the beat
for b in list(range(9, 25)) + list(range(40, 56)):
    v2 = b >= 40
    if not v2:
        pat = 'p-p-p-p-p-p-p-p-' if b % 2 else 'p-p-p-ppp-p-p-p-'
    else:
        pat = 'p-X-p-p-p-X-p-p-' if b % 2 else 'p-p-X-ppp-p-X-p-'
    if b in (24, 55):
        pat = 'p-p-p-p-X---X-XX'
    strum('el', b, pat, voicing='el', vel_shift=-16)

# Pre-chorus: quarter-note power chords, then eighths, building
for first in (25, 56):
    for k in range(6):
        strum('el', first + k, 'X-------X-------' if k < 3 else 'X-X-X-X-X-X-X-X-', voicing='el',
              vel_shift=-16 if k < 3 else 0)
    strum('el', first + 6, 'X-X-X-XX', voicing='el')

# Choruses: crunch power chords, syncopated pushes
for first in (32, 63, 83):
    for b in range(first, first + 8):
        i = b - first
        pat = 'X---X-X-X---X-X-' if i % 2 == 0 else 'X---X-X-X-X-X---'
        if i == 7:
            pat = 'X---X-X-X---X-XX'
        strum('el', b, pat, voicing='el')

# Bridge: electric silent (space), except held swell in last bar
line('el', 74, "r:16 Bb3:8", vel=SOFT, ring=True)

# Solo: lead plays; electric plays sustained power chords on beats 1 and 3
for b in range(75, 83):
    strum('el', b, 'X-------X-------', voicing='el', vel_shift=-16)

# Final? already handled
# Outro: theme returns
hook(91, 'a_Ab', vel=MED); hook(92, 'd_Bb', vel=MED); hook(93, 'end_Eb', vel=MED)
strum('el', 94, 'X---------------', voicing='el')

# ================================================================ LEAD (clean) answers
# Verse 1: lead silent (leave room). Verse 2: answers in the gaps after sung lines.
ANS = {
    0: "r:12 Bb4:1 C5:1 Eb5:2",
    1: "Eb5:2 C5:2 Bb4:4 r:8",
    2: "r:12 Ab4:2 C5:2",
    3: "Bb4:6 G4:2 Eb4:8",
}
for k, b in enumerate(range(41, 55, 2)):
    ans = ANS[k % 4]
    if b + 1 == 50:
        ans = "r:12 Bb4:1 C5:1 D5:2"     # D is a chord tone of Gm (Eb would rub)
    line('ld', b + 1, ans, vel=MED, ring=True)
line('ld', 56, "Bb4:6 Bb4:2 Ab4:4 C5:4", vel=MED, ring=True)
# Pre-chorus lead: rising answer
for first in (25, 56):
    line('ld', first + 3, "r:8 Ab4:2 Bb4:2 C5:4", vel=MED)
    line('ld', first + 4, "C5:4 D5:4 C5:8", vel=MED)
# Chorus lead: doubles hook an octave? keep out of voice range clashes -> plays hook in gaps? 
# Lead plays the hook theme in the chorus's 4th and 8th bars as a counter-answer after the vocal line.
for first in (32, 63, 83):
    hook(first + 3, 'c_Ab', vel=MED, track='ld')
    hook(first + 7, 'end_Bb', vel=MED, track='ld')
# Bridge lead: 4-beat (16-slot) phrase repeating across 6/4 bars = 3:2 polymeter (Polymeter sheet)
POLY = [(0, "C5", 4), (4, "Bb4", 4), (8, "F5", 4), (12, "Bb4", 4)]   # one 4-beat phrase
start = bs(71); end = bs(75)
p = start; idx = 0
while p < end:
    _, nm, ln = POLY[idx % 4]
    TR['ld'].append(dict(start=p, length=ln, vel=MED, notes=[place(midi(nm), GUITAR) + ('normal',)], ring=True))
    p += ln; idx += 1
# Solo: written 8-bar solo built from the hook motif
SOLO_L = [
    "Bb4:2 C5:2 Eb5:4 Eb5:3 C5:1 Bb4:4",
    "F5:2 D5:2 C5:2 D5:2 F5:4 D5:4",
    "G5:3 Eb5:1 Eb5:2 C5:2 Eb5:4 C5:4",
    "C5:2 Bb4:2 Ab4:4 Bb4:4 C5:4",
    "Eb5:2 F5:2 G5:4 F5:3 Eb5:1 Eb5:4",
    "D5:2 F5:2 F5:4 D5:4 Bb4:4",
    "C5:2 Bb4:2 Ab4:2 Bb4:2 Ab4:4 C5:4",
    "Bb4:2 C5:2 D5:2 F5:2 Bb4:8",
]
for k, b in enumerate(range(75, 83)):
    line('ld', b, SOLO_L[k], vel=ACC, ring=True)
# Outro lead: harmony a third below? avoid; play answering phrase
line('ld', 93, "r:8 G4:2 Bb4:2 Bb4:4", vel=MED, ring=True)

# ================================================================ BASS
def bass_bar(bar, toks, vel=MED):
    line('bs', bar, toks, tuning=BASS, vel=vel)

# roots (low octave) and fifths
ROOT = {'Eb': 'Eb1', 'Ab': 'Ab1', 'Bb': 'Bb1', 'Cm': 'C2', 'Fm': 'F1', 'Gm': 'G1', 'Bbsus4': 'Bb1'}
FIFTH = {'Eb': 'Bb1', 'Ab': 'Eb2', 'Bb': 'F1', 'Cm': 'G2', 'Fm': 'C2', 'Gm': 'D2', 'Bbsus4': 'F1'}
def rb(bar):
    c = PLAN[bar]; return ROOT[c], FIFTH[c]

for b in range(1, 5):   # intro: half notes under the hook
    r, f = rb(b); bass_bar(b, f"{r}:8 {r}:8", vel=SOFT)
for b in range(5, 9):
    r, f = rb(b); bass_bar(b, f"{r}:4 {r}:4 {f}:4 {r}:4")
for b in list(range(9, 25)) + list(range(40, 56)):   # verses: long-short feel, root & fifth
    r, f = rb(b)
    if b % 2:
        bass_bar(b, f"{r}:6 {r}:2 {r}:4 {f}:4")
    else:
        bass_bar(b, f"{r}:4 {r}:2 {r}:2 {f}:4 {r}:2 {f}:2")
for first in (25, 56):
    for k in range(6):
        r, f = rb(first + k); bass_bar(first + k, f"{r}:4 {r}:4 {f}:4 {r}:4")
    bass_bar(first + 6, "Bb1:4 Bb1:2 Bb1:2")
for first in (32, 63, 83):   # chorus: driving pumping eighths root root fifth fifth
    for b in range(first, first + 8):
        r, f = rb(b)
        bass_bar(b, f"{r}:2 {r}:2 {r}:2 {r}:2 {f}:2 {f}:2 {r}:2 {f}:2", vel=ACC)
# Bridge 6/4: bass plays a 4-beat phrase (half + two quarters) -> 3 phrases per 2 bars, polymeter with the bar
BPHRASE = [("C2", 8), ("G2", 4), ("C2", 4)]
BPHRASE_BY = {'Cm': ("C2", "G2"), 'Ab': ("Ab1", "Eb2"), 'Fm': ("F1", "C2"), 'Bb': ("Bb1", "F2")}
p = bs(71); idx = 0
while p < bs(75):
    b = bar_of(p)
    r, f = BPHRASE_BY[PLAN[b]]
    seq = [r, f, r]          # half + quarter + quarter = 4 beats
    nm = seq[idx % 3]; ln = 8 if idx % 3 == 0 else 4
    TR['bs'].append(dict(start=p, length=ln, vel=MED, notes=[place(midi(nm), BASS) + ('normal',)]))
    p += ln; idx += 1
for b in range(75, 83):
    r, f = rb(b); bass_bar(b, f"{r}:2 {r}:2 {r}:2 {r}:2 {f}:2 {f}:2 {f}:2 {r}:2", vel=ACC)
for b in (91, 92):
    r, f = rb(b); bass_bar(b, f"{r}:4 {r}:4 {f}:4 {r}:4")
bass_bar(93, "Eb1:8 Eb1:8")
bass_bar(94, "Eb1:16")

# ================================================================ DRUMS
K, S, HH, OH, CR, RD, T1, T2, T3, SS = 36, 38, 42, 46, 49, 51, 48, 45, 41, 37
DSTR = {CR: 1, RD: 2, OH: 3, HH: 3, T1: 4, T2: 5, S: 5, SS: 5, T3: 6, K: 6}
def drums(bar, rows, vel=ACC):
    """rows: list of (char, gm). chars per slot: x hit, X accent, o open, g ghost, '.' none"""
    base = bs(bar); L = blen(bar)
    hits = {}
    for row, gm in rows:
        assert len(row) == L, (bar, row)
        for i, ch in enumerate(row):
            if ch != '.':
                hits.setdefault(i, []).append((gm, ch))
    for i, hs in hits.items():
        notes = []
        used = set()
        for gm, ch in hs:
            st = DSTR[gm]
            while st in used: st += 1
            used.add(st)
            notes.append((st, gm, 'normal'))
        v = ACC if any(ch == 'X' for _, ch in hs) else (GHO if all(ch == 'g' for _, ch in hs) else MED)
        TR['dr'].append(dict(start=base + i, length=1, vel=v, notes=notes, no_tie=True))

# Intro: hats enter, kick on hook rhythm later
for b in range(1, 5):
    drums(b, [('x.x.x.x.x.x.x.x.', HH), ('X.......x.......', K)])
drums(5, [('x.x.x.x.x.x.x.x.', HH), ('X.......X...X...', K), ('....X.......X...', S)])
drums(6, [('x.x.x.x.x.x.x.x.', HH), ('X.......X...X...', K), ('....X.......X...', S)])
drums(7, [('x.x.x.x.x.x.x.x.', HH), ('X.....X.X.......', K), ('....X.......X.g.', S)])
drums(8, [('x.x.x.x.x.x.x.xx', HH), ('X.......X.......', K), ('....X.......XXXX', S)])  # fill
# Verse 1: side stick, sparse
VP = [
    [('x.x.x.x.x.x.x.x.', HH), ('X.......X.X.....', K), ('....x.......x...', SS)],
    [('x.x.x.x.x.x.x.x.', HH), ('X.....X.X.......', K), ('....x.......x..g', SS)],
    [('x.x.x.x.x.x.x.x.', HH), ('X.......X...X...', K), ('....x.......x...', SS)],
    [('x.x.x.x.x.x.x.xx', HH), ('X.....X...X.....', K), ('....x.......x.g.', SS)],
]
for b in range(9, 25):
    drums(b, VP[(b - 9) % 4] if b != 24 else [('x.x.x.x.x.x.xxxx', HH), ('X.......X.......', K), ('....x.......x.xx', S)])
# Pre-chorus: snare on 2 & 4, building toms at end
for first in (25, 56):
    for k in range(6):
        b = first + k
        if k < 4:
            drums(b, [('x.x.x.x.x.x.x.x.', HH), ('X.....X.X.....X.', K), ('....X.......X...', S)])
        else:
            drums(b, [('x.x.x.x.x.x.x.x.', RD), ('X...X...X...X...', K), ('....X.......X.X.', S)])
    drums(first + 6, [('X...x.xx', S), ('X.......', K), ('X.......', CR)])
# Chorus: open hats on offbeats, crash on 1
for first in (32, 63, 83):
    drums(first, [('X...............', CR), ('..x...x...x...x.', OH), ('X.......X..X....', K), ('....X.......X...', S)])
    for b in range(first + 1, first + 8):
        i = b - first
        if i == 7:
            drums(b, [('x.x.x.x.x.x.x.x.', HH), ('X.......X..X....', K), ('....X.......XXXX', S)])
        elif i % 2 == 1:
            drums(b, [('..X...X...X...X.', OH), ('X.....X.X.......', K), ('....X.......X..g', S)])
        else:
            drums(b, [('x.X.x.X.x.X.x.X.', HH), ('X.......X..X..X.', K), ('....X.......X...', S)])
# Verse 2: hats eighths + ghost snares, fuller
V2 = [
    [('x.x.x.x.x.x.x.x.', HH), ('X.......X.X.....', K), ('....X.......X...', S), ('..g.....g.....g.', S)],
    [('x.x.x.x.x.x.x.x.', HH), ('X.....X.X....X..', K), ('....X.......X...', S)],
    [('x.X.x.X.x.X.x.X.', HH), ('X.......X...X...', K), ('....X.......X..g', S)],
    [('x.x.x.x.x.x.x.xx', HH), ('X.....X...X.....', K), ('....X.......X.gg', S)],
]
for b in range(40, 56):
    drums(b, V2[(b - 40) % 4] if b != 55 else [('x.x.x.x.xxxxxxxx', HH), ('X.......X.......', K), ('....X...X.X.XXXX', S)])
# Bridge 6/4: ride, kick on the start of each 3-quarter group; cross stick
for k, b in enumerate(range(71, 75)):
    if k < 3:
        drums(b, [('x.x.x.x.x.x.x.x.x.x.x.x.', RD), ('X...........X...........', K), ('........x...........x...', SS)])
    else:
        drums(b, [('x.x.x.x.x.x.x.x.xxxxxxxx', RD), ('X...........X.......X...', K), ('........x.......x.xxxxxx', S)])
# Solo
for b in range(75, 83):
    i = b - 75
    if i == 0:
        drums(b, [('X...............', CR), ('..x...x...x...x.', OH), ('X.......X..X....', K), ('....X.......X...', S)])
    elif i == 7:
        drums(b, [('x.x.x.x.x.x.x.x.', HH), ('X.......X.......', K), ('....X...x.x.xxxx', S)])
    elif i % 2:
        drums(b, [('x.X.x.X.x.X.x.X.', RD), ('X.....X.X..X....', K), ('....X.......X...', S)])
    else:
        drums(b, [('x.x.x.x.x.x.x.x.', RD), ('X.......X..X..X.', K), ('....X.......X..g', S)])
# Outro
drums(91, [('x.x.x.x.x.x.x.x.', HH), ('X.......X..X....', K), ('....X.......X...', S)])
drums(92, [('x.x.x.x.x.x.x.x.', HH), ('X.....X.X.......', K), ('....X.......X.X.', S)])
drums(93, [('x.x.x.x.x.x.x.x.', RD), ('X.......X.......', K), ('....x.......x...', SS)])
drums(94, [('X...............', CR), ('X...............', K)])

# ================================================================ VOICE
# Verse lines: 7 syllables, sung across two bars? one line per 2 bars, with rests.
def V(bar, t1, l1, t2=None, l2=None):
    sing(bar, t1, l1)
    if t2: sing(bar + 1, t2, l2)

# Verse 1
V(9,  "Eb4:2 F4:2 G4:2 G4:2 G4:2 F4:2 Eb4:4", "Shut-ters o-pen on the lane",
     "r:16", "")
V(11, "Eb4:2 G4:2 Bb4:2 Bb4:2 Bb4:2 G4:2 G4:4", "Ma-ra sets the buck-ets out",
     "r:16", "")
V(13, "G4:2 G4:2 Bb4:2 C5:2 C5:2 Bb4:2 G4:4", "Or-ange heads and gold-en stems",
     "r:16", "")
V(15, "F4:2 F4:2 Ab4:2 Ab4:2 Bb4:2 Ab4:2 F4:4", "Moth-er's stall, but emp-ty now",
     "r:16", "")
V(17, "Eb4:2 F4:2 G4:2 G4:2 G4:2 F4:2 Eb4:4", "Fe-ver took her in the spring",
     "r:16", "")
V(19, "C5:2 Bb4:2 Bb4:2 Bb4:2 Bb4:2 G4:2 Bb4:4", "Still the reg-u-lars come by",
     "r:16", "")
V(21, "Ab4:2 Bb4:2 C5:2 C5:2 C5:2 Bb4:2 Ab4:4", "Ask-ing for the rib-bon knot",
     "r:16", "")
V(23, "G4:2 G4:2 F4:2 F4:2 G4:2 G4:2 Bb4:4", "Ma-ra ties it, just the same",
     "r:16", "")
# Pre-chorus 1
sing(25, "Ab4:2 Ab4:2 Bb4:4 C5:8", "Hold the morn-ing")
sing(26, "D5:2 D5:2 C5:4 Bb4:8", "light, don't let it")
sing(27, "C5:2 C5:2 Bb4:2 Bb4:2 G4:4 r:4", "slip a-way from me")
sing(28, "Ab4:2 Ab4:2 C5:4 Eb5:8", "One more bunch of")
sing(29, "D5:2 D5:2 C5:2 C5:2 Bb4:4 r:4", "sun for ev-'ry-one")
sing(30, "C5:2 D5:2 D5:2 D5:2 D5:2 C5:2 Bb4:4", "who comes down the lane to-day")
sing(31, "Bb4:4 C5:4", "and stays")
# Chorus
def chorus(first, last_variant=False):
    sing(first,     "Bb4:2 C5:2 Eb5:2 Eb5:2 C5:3 Bb4:1 G4:2 Bb4:2", "Ma-ri-golds on mar-ket morn-ing")
    sing(first + 1, "C5:2 Bb4:2 Ab4:2 G4:2 Ab4:2 Ab4:2 Bb4:4", "Or-ange light a-long the lane")
    sing(first + 2, "C5:2 Eb5:2 Eb5:2 Eb5:2 C5:3 Bb4:1 C5:2 C5:2", "If you hear the stall bell ring-ing")
    sing(first + 3, "C5:2 Bb4:2 Ab4:2 Bb4:2 Ab4:2 Ab4:2 Eb4:4", "Ma-ra's sell-ing sun a-gain")
    sing(first + 4, "Bb4:2 C5:2 Eb5:2 Eb5:2 C5:3 Bb4:1 G4:2 Bb4:2", "Ma-ri-golds on mar-ket morn-ing")
    sing(first + 5, "D5:2 D5:2 C5:2 Bb4:2 C5:2 C5:2 D5:4", "Ev-'ry buck-et full of gold")
    sing(first + 6, "Eb5:2 Eb5:2 C5:2 C5:2 Bb4:3 C5:1 C5:2 Eb5:2", "Come and take a lit-tle sun-shine")
    if last_variant:
        sing(first + 7, "D5:2 C5:2 Bb4:2 Ab4:2 Bb4:8", "home be-fore the rain")
    else:
        sing(first + 7, "D5:2 C5:2 Bb4:2 Ab4:2 Bb4:8", "home be-fore the rain")
chorus(32)
# Verse 2
V(40, "Eb4:2 F4:2 G4:2 G4:2 G4:2 F4:2 Eb4:4", "Noon-time crowd be-gins to thin", "r:16", "")
V(42, "Eb4:2 G4:2 Bb4:2 Bb4:2 Bb4:2 G4:2 G4:4", "Boy brings back a wilt-ed bunch", "r:16", "")
V(44, "G4:2 G4:2 Bb4:2 C5:2 C5:2 Bb4:2 G4:4", "Says his grand-ma loved this stall", "r:16", "")
V(46, "F4:2 F4:2 Ab4:2 Ab4:2 Bb4:2 Ab4:2 F4:4", "Ma-ra gives him one that's fresh", "r:16", "")
V(48, "Eb4:2 F4:2 G4:2 G4:2 G4:2 F4:2 Eb4:4", "Then the old men share a joke", "r:16", "")
V(50, "C5:2 Bb4:2 Bb4:2 Bb4:2 Bb4:2 G4:2 Bb4:4", "Some-one hums her moth-er's song", "r:16", "")
V(52, "Ab4:2 Bb4:2 C5:2 C5:2 C5:2 Bb4:2 Ab4:4", "Ma-ra sings the sec-ond line", "r:16", "")
V(54, "Ab4:2 Ab4:2 F4:2 F4:2 Ab4:2 Ab4:2 Bb4:4", "And the mar-ket sings a-long", "r:16", "")
# Pre 2
sing(56, "Ab4:2 Ab4:2 Bb4:4 C5:8", "Hold the morn-ing")
sing(57, "D5:2 D5:2 C5:4 Bb4:8", "light, don't let it")
sing(58, "C5:2 C5:2 Bb4:2 Bb4:2 G4:4 r:4", "slip a-way from me")
sing(59, "Ab4:2 Ab4:2 C5:4 Eb5:8", "One more bunch of")
sing(60, "D5:2 D5:2 C5:2 C5:2 Bb4:4 r:4", "sun for ev-'ry-one")
sing(61, "C5:2 D5:2 D5:2 D5:2 D5:2 F5:2 F5:4", "who comes down the lane to-day")
sing(62, "D5:4 Bb4:4", "and stays")
chorus(63)
# Bridge 6/4
sing(71, "G4:2 G4:2 Bb4:2 C5:2 C5:2 Bb4:2 G4:4 Eb5:4 r:4", "Be-hind the buck-ets, moth-er's note")
sing(72, "Eb5:2 Eb5:2 C5:2 C5:2 C5:2 Bb4:2 Ab4:4 C5:4 r:4", "says keep the col-ours shin-ing bright")
sing(73, "C5:2 C5:2 Ab4:2 C5:2 C5:2 D5:4 C5:6 r:4", "Ma-ra reads it twice, then laughs")
sing(74, "Bb4:2 Bb4:2 C5:2 D5:2 D5:2 F5:2 D5:4 Bb4:8", "and ties a rib-bon nice and tight")
chorus(83, last_variant=True)
# Outro
sing(91, "Ab4:2 Bb4:2 C5:2 Eb5:2 C5:3 Bb4:1 Ab4:2 Bb4:2", "Ma-ri-golds on mar-ket morn-ing")
sing(92, "D5:2 C5:2 Bb4:2 Ab4:2 F4:2 F4:2 Bb4:4", "Ma-ra's sell-ing sun a-gain")
sing(93, "Bb4:4 Bb4:4 Eb5:8", "Sun a-gain")

# ================================================================ RENDER
def chunks(bar, s, n):
    out, G = [], bar['groups']
    while n > 0:
        acc = 0
        for gi, g in enumerate(G):
            if s < acc + g: break
            acc += g
        pos = s - acc
        if pos == 0:
            if bar['len'] == 16 and s == 0 and n >= 16: c = 16
            elif g == 4 and s % 8 == 0 and n >= 8 and gi + 1 < len(G) and G[gi + 1] == 4: c = 8
            elif n >= g: c = g
            elif n >= 4: c = 4
            elif n == 3: c = 3
            else: c = min(n, 2)
        elif pos % 2 == 0:
            c = 4 if (n >= 4 and g - pos >= 4) else (2 if n >= 2 else 1)
        else:
            c = 1
        out.append(c); s += c; n -= c
    return out

DUR = {16: (1, False), 8: (2, False), 6: (4, True), 4: (4, False), 3: (8, True), 2: (8, False), 1: (16, False)}
def add(voice, bar, o, n, e=None, cont=False):
    for k, c in enumerate(chunks(bar, o, n)):
        val, dot = DUR[c]
        beat = Beat(voice, duration=Duration(value=val, isDotted=dot))
        if e is None or (e.get('no_tie') and k > 0):
            beat.status = BeatStatus.rest
        else:
            beat.status = BeatStatus.normal
            tied = k > 0 or cont
            for st, fr, typ in e['notes']:
                nt = Note(beat, value=fr, velocity=e['vel'], string=st,
                          type=NoteType.tie if tied else (NoteType.dead if typ == 'dead' else NoteType.normal))
                nt.effect.letRing = bool(e.get('ring')); nt.effect.palmMute = bool(e.get('palm'))
                nt.effect.staccato = bool(e.get('stacc')) and not tied
                nt.effect.accentuatedNote = bool(e.get('accent')) and not tied
                beat.notes.append(nt)
            if k == 0 and not cont:
                if e.get('text'): beat.text = e['text']
                if e.get('stroke') == 'up': beat.effect.stroke.direction = gp.BeatStrokeDirection.up
                elif e.get('stroke') == 'down': beat.effect.stroke.direction = gp.BeatStrokeDirection.down
        voice.beats.append(beat)

def render(track, events):
    events = sorted(events, key=lambda e: e['start'])
    per = [[] for _ in BARS]
    for i, e in enumerate(events):
        if i + 1 < len(events):
            e['length'] = min(e['length'], events[i + 1]['start'] - e['start'])
        assert e['length'] > 0, (track.name, e)
        s, n, cont = e['start'], e['length'], False
        while n > 0 and s < cursor:
            b = bisect.bisect_right(STARTS, s) - 1
            o = s - STARTS[b]; m = min(n, BARS[b]['len'] - o)
            per[b].append((o, m, e, cont)); s += m; n -= m; cont = True
            if e.get('no_tie'): break
    for b, bar in enumerate(BARS):
        meas = Measure(track, song.measureHeaders[b]); v = meas.voices[0]; cur = 0
        for o, n, e, cont in per[b]:
            if o > cur: add(v, bar, cur, o - cur)
            add(v, bar, o, n, e, cont); cur = o + n
        if cur < bar['len']: add(v, bar, cur, bar['len'] - cur)
        track.measures.append(meas)

song = Song()
song.title = "Marigolds on Market Morning"
song.artist = "Mario Lucki"
song.tempo = TEMPO
song.key = gp.KeySignature.EMajorFlat
song.measureHeaders = []
tick = 960
for i, b in enumerate(BARS):
    h = MeasureHeader(number=i + 1, start=tick)
    h.timeSignature = TimeSignature(numerator=b['ts'][0], denominator=Duration(value=b['ts'][1]))
    if b['marker']:
        h.marker = Marker(title=b['marker'])
    song.measureHeaders.append(h)
    tick += b['len'] * 240

def mk(num, name, strings, channel, instrument, perc=False):
    t = Track(song, number=num, name=name, isPercussionTrack=perc)
    t.strings = [GuitarString(i + 1, p) for i, p in enumerate(strings)]
    t.channel = MidiChannel(channel=channel, effectChannel=channel, instrument=instrument)
    t.measures = []
    return t

tracks = [
    ('ac', mk(1, "Acoustic Guitar (steel)", GUITAR, 0, 25)),
    ('el', mk(2, "Electric Guitar (crunch)", GUITAR, 1, 29)),
    ('ld', mk(3, "Lead Guitar (clean)", GUITAR, 2, 27)),
    ('bs', mk(4, "Bass", BASS, 3, 33)),
    ('dr', mk(5, "Drums", [0, 0, 0, 0, 0, 0], 9, 0, perc=True)),
    ('vo', mk(6, "Voice", GUITAR, 4, 53)),
]
for key, t in tracks:
    render(t, TR[key])
song.tracks = [t for _, t in tracks]

lyr = gp.Lyrics(trackChoice=6)
lyr.lines[0].startingMeasure = 1
lyr.lines[0].lyrics = ' '.join(LYRIC_LINES)
song.lyrics = lyr

gp.write(song, OUT)
print("wrote", OUT, "bars", NB, "sung syllables", SUNG)
