#!/usr/bin/env python3
"""The January Sea — original cinematic song for 2027-01-01."""
import json
from pathlib import Path
from fractions import Fraction as F
import guitarpro as gp

OUT = Path(__file__).resolve().parent
TITLE = "The January Sea"
FILE = OUT / "01_The_January_Sea_cinematic_Bb-lydian_open-F.gp5"
TEMPO = 100

PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "Bb": 10}
def P(name):
    return 12 * (int(name[-1]) + 1) + PC[name[:-1]]

METERS = {
    "5/4": (20, 5, 4, [4, 4, 4, 4, 4]),
    "4/4": (16, 4, 4, [4, 4, 4, 4]),
    "7/8": (14, 7, 8, [4, 4, 6]),
    "9/8": (18, 9, 8, [6, 6, 6]),
}
VERSE_H = "Bb C Bb C Gm C Dm C".split()
PRE_H = "Gm Am C C".split()
CHORUS_H = "Bb F Bb C Gm C Dm Bb".split()

SECTIONS = [
    ("Intro", "5/4", "Bb C Bb C".split()),
    ("Verse 1", "5/4", VERSE_H),
    ("Pre-Chorus 1", "7/8", PRE_H),
    ("Chorus 1", "4/4", CHORUS_H),
    ("Verse 2", "5/4", VERSE_H),
    ("Pre-Chorus 2", "7/8", PRE_H),
    ("Chorus 2", "4/4", CHORUS_H),
    ("Interlude", "5/4", "Bb C Dm C".split()),
    ("Bridge", "9/8", "Bb Bb Gm Bb".split()),
    ("Rebuild", "4/4", "C C C C C".split()),
    ("Final Chorus", "4/4", CHORUS_H),
    ("Outro", "5/4", "Bb C Bb Bb".split()),
]

BARS, SEC = [], {}
cursor = 0
for name, meter, harmony in SECTIONS:
    SEC[name] = list(range(len(BARS), len(BARS) + len(harmony)))
    L, num, den, groups = METERS[meter]
    for i, ch in enumerate(harmony):
        BARS.append(dict(start=cursor, len=L, meter=meter, num=num, den=den,
                         groups=groups, chord=ch, section=name,
                         marker=name if i == 0 else None))
        cursor += L

def B(sec, i=0):
    return SEC[sec][i]

# Chord roots and fifths in a narrow bass register.
BASS = {
    "Bb": ("Bb1", "F2"), "C": ("C2", "G2"), "Dm": ("D2", "A2"),
    "F": ("F2", "C2"), "Gm": ("G2", "D2"), "Am": ("A2", "E2"),
}
TRIADS = {
    "Bb": ["Bb", "D", "F"], "C": ["C", "E", "G"], "Dm": ["D", "F", "A"],
    "F": ["F", "A", "C"], "Gm": ["G", "Bb", "D"], "Am": ["A", "C", "E"],
}
# Each palette is internally free of semitone clashes.
PALETTE = {
    "Bb": "Bb C D F G".split(), "C": "C D E G A".split(),
    "Dm": "C D F G A".split(), "F": "C D F G A".split(),
    "Gm": "G Bb C D F".split(), "Am": "A C D E G".split(),
}

OPEN_F = [P(x) for x in ["F4", "C4", "A3", "F3", "C3", "F2"]]
UPPER = [x + 12 for x in OPEN_F]
BASS_T = [OPEN_F[2] - 12, OPEN_F[3] - 12, OPEN_F[4] - 12, OPEN_F[5] - 12]
DRUM_T = [64, 59, 55, 50, 45, 40]

# name, tuning, program, volume, pan
SPEC = [
    ("Acoustic Guitar", OPEN_F, 25, 100, 48),
    ("Clean Guitar", OPEN_F, 27, 94, 80),
    ("Piano", UPPER, 0, 88, 38),
    ("Strings", UPPER, 48, 82, 90),
    ("Bass", BASS_T, 33, 100, 64),
    ("Voice", UPPER, 53, 110, 64),
    ("Drums", DRUM_T, 0, 96, 64),
]
AC, CL, PN, ST, BA, VO, DR = [s[0] for s in SPEC]
TUN = {s[0]: s[1] for s in SPEC}
EV = {s[0]: [] for s in SPEC}

# Low-to-high voicings written for open F. The top notes form their own line.
LOW = {
    "Bb": [(4, 0), (3, 1), (2, 2), (1, 0)],   # F3 Bb3 D4 F4
    "C":  [(4, 2), (3, 3), (2, 4), (1, 2)],   # G3 C4 E4 G4
    "Dm": [(4, 0), (3, 0), (2, 2), (1, 0)],   # F3 A3 D4 F4
    "F":  [(4, 0), (3, 0), (2, 0), (1, 0)],   # F3 A3 C4 F4
    "Gm": [(4, 2), (3, 1), (2, 2), (1, 2)],   # G3 Bb3 D4 G4
    "Am": [(4, 4), (3, 3), (2, 4), (1, 4)],   # A3 C4 E4 A4
}
HIGH = {
    "Bb": [(4, 5), (3, 5), (2, 5), (1, 5)],   # Bb3 D4 F4 Bb4
    "F":  [(4, 4), (3, 3), (2, 5), (1, 4)],   # A3 C4 F4 A4
    "C":  [(4, 7), (3, 7), (2, 7), (1, 7)],   # C4 E4 G4 C5
    "Gm": [(4, 5), (3, 5), (2, 7), (1, 5)],   # Bb3 D4 G4 Bb4
    "Dm": [(4, 9), (3, 8), (2, 9), (1, 9)],   # D4 F4 A4 D5
    "Am": [(4, 4), (3, 3), (2, 4), (1, 4)],
}

last_fret = {}

def map_notes(track, pitches):
    """Find distinct strings and a compact hand position for the given pitches."""
    tuning = TUN[track]
    pitches = sorted(pitches, reverse=True)
    best = None
    prev = last_fret.get(track, 3)

    def search(k, min_string, chosen):
        nonlocal best
        if k == len(pitches):
            fretted = [f for _, f in chosen if f > 0]
            span = max(fretted) - min(fretted) if fretted else 0
            center = sum(fretted) / len(fretted) if fretted else prev
            cost = span * 8 + abs(center - prev) * 1.5 + max([0] + fretted) * 1.2
            if span > 5:
                cost += 100
            if best is None or cost < best[0]:
                best = (cost, list(chosen))
            return
        p = pitches[k]
        for si in range(min_string, len(tuning)):
            f = p - tuning[si]
            if 0 <= f <= 15:
                chosen.append((si + 1, f))
                search(k + 1, si + 1, chosen)
                chosen.pop()

    search(0, 0, [])
    if best is None:
        raise ValueError((track, pitches))
    fretted = [f for _, f in best[1] if f]
    if fretted:
        last_fret[track] = sum(fretted) / len(fretted)
    return [(s, f, "normal") for s, f in best[1]]

# Fixed bass fingering keeps the hand between frets 0 and 5.
BASS_FINGERING = {
    29: (4, 0), 30: (4, 1), 31: (4, 2), 32: (4, 3), 33: (4, 4), 34: (4, 5),
    35: (4, 6), 36: (3, 0), 37: (3, 1), 38: (3, 2), 39: (3, 3), 40: (3, 4),
    41: (2, 0), 42: (2, 1), 43: (2, 2), 44: (2, 3), 45: (1, 0),
}

def put(track, b, start, length, notes, vel=79, **flags):
    assert length > 0
    bar = BARS[b]
    if isinstance(notes, str):
        notes = [notes]
    if flags.pop("tab", False):
        mapped = [(s, f, "normal") for s, f in notes]
    elif track == DR:
        mapped = list(notes)
    else:
        pitches = [P(n) if isinstance(n, str) else n for n in notes]
        if track == BA:
            mapped = [(*BASS_FINGERING[p], "normal") for p in pitches]
        else:
            mapped = map_notes(track, pitches)
    vel = min([15, 31, 47, 63, 79, 95, 111, 127], key=lambda q: abs(q - vel))
    e = dict(start=F(bar["start"]) + F(start), length=F(length),
             notes=mapped, vel=vel, **flags)
    end_limit = cursor
    assert e["start"] + e["length"] <= end_limit, (track, b + 1, e)
    if not flags.get("cross", False):
        assert F(start) + F(length) <= bar["len"], (track, b + 1, start, length)
    EV[track].append(e)
    return e

def strum(b, pattern, register="low", shift=0, chord=None, stacc=False, label=True):
    bar = BARS[b]
    assert len(pattern) == bar["len"], (b + 1, pattern, len(pattern), bar["len"])
    ch = chord or bar["chord"]
    voicing = (HIGH if register == "high" else LOW)[ch]
    first = True
    for i, c in enumerate(pattern):
        if c in "-.":
            continue
        j = i + 1
        while j < len(pattern) and pattern[j] == "-":
            j += 1
        if c == "X":
            ns, vel = voicing, 111
        elif c == "x":
            ns, vel = voicing[1:], 79
        elif c == "g":
            ns, vel = voicing[2:], 47
        elif c == "p":
            ns, vel = voicing[:2], 63
        else:
            raise ValueError(c)
        vel = max(15, min(127, vel + shift))
        kw = dict(stroke="up" if i % 2 else "down",
                  accent=(c == "X"), palm=(c == "p"), stacc=stacc)
        if first and label:
            kw["text"] = ch
        first = False
        put(AC, b, i, j - i, ns, vel, tab=True, **kw)

def melody(track, b, notes, vel=79, **flags):
    """notes: (start, length, pitch)."""
    for start, length, pitch in notes:
        if pitch is not None:
            put(track, b, start, length, pitch, vel, **flags)

LYRICS = []
def sing(b, notes, words, vel=95):
    syl = [s for w in words.replace("-", "-").split() for s in w.split("-") if s]
    assert len(syl) == len(notes), (b + 1, words, len(syl), len(notes))
    melody(VO, b, notes, vel)
    LYRICS.append((b, words))

def seq(rhythm, pitches):
    pitches = pitches.split()
    assert len(rhythm) == len(pitches), (rhythm, pitches)
    return [(s, d, p) for (s, d), p in zip(rhythm, pitches)]

# ---------------------------------------------------------------- themes
THEME_A = [(2, 3, "Bb4"), (5, 1, "C5"), (6, 4, "D5"), (10, 6, "F5"), (16, 4, "D5")]
THEME_B = [(2, 3, "G5"), (5, 1, "E5"), (6, 4, "D5"), (10, 6, "C5"), (16, 4, "D5")]
THEME_C = [(2, 3, "E5"), (5, 1, "D5"), (6, 4, "C5"), (10, 4, "E5"), (14, 2, "G5"), (16, 4, "E5")]
THEME_DM = [(2, 3, "A4"), (5, 1, "C5"), (6, 4, "D5"), (10, 6, "F5"), (16, 4, "D5")]
THEME_HOME = [(2, 3, "D5"), (5, 1, "C5"), (6, 4, "D5"), (10, 2, "C5"), (12, 6, "Bb4")]

# ---------------------------------------------------------------- acoustic
V5_A = "X--p" "x-g-" "p-.." "x---" "...."
V5_B = "X---" "p-p-" "...." "X--g" "x-.."
V5_C = "X--p" "x-g-" "...." "X-x-" "g-.."
C4_A = "X--g" "x---" "X-x-" "g-.."
C4_B = "X---" "..xg" "X--g" "x-.."
C4_TRES = "X--x--g--x--X-g-"
PRE_A = "X-.." "x-.." "g-x-.."
PRE_B = "X-p-" "x-.." "X--g.."

# Pick-pick-strum for the opening and closing.
def pick_pick_strum(b, vel=63, end=False):
    ch = BARS[b]["chord"]
    v = LOW[ch]
    put(AC, b, 0, 3, [v[0]], vel, tab=True, text=ch, stroke="down")
    put(AC, b, 3, 1, [v[1]], vel, tab=True, stroke="up")
    put(AC, b, 4, 4, v[1:], vel + 16, tab=True, stroke="down")
    put(AC, b, 8, 2, [v[2]], vel - 16, tab=True, stroke="down")
    put(AC, b, 10, 2, [v[3]], vel - 16, tab=True, stroke="up")
    if end:
        put(AC, b, 12, 8, v, vel, tab=True, stroke="down")
    else:
        put(AC, b, 12, 6, v[1:], vel, tab=True, stroke="down")

# ---------------------------------------------------------------- accompaniment helpers
PIANO_CH = {
    "Bb": ["D4", "F4", "Bb4", "C5"],
    "C":  ["E4", "G4", "C5", "D5"],
    "Dm": ["D4", "F4", "A4", "C5"],
    "F":  ["C4", "F4", "A4", "D5"],
    "Gm": ["D4", "G4", "Bb4", "C5"],
    "Am": ["E4", "A4", "C5", "D5"],
}
STRING_CH = {
    "Bb": ["F4", "Bb4"],
    "C":  ["E4", "G4"],
    "Dm": ["F4", "A4"],
    "F":  ["F4", "C5"],
    "Gm": ["G4", "Bb4"],
    "Am": ["E4", "C5"],
}

def piano_phrase(b, variant=0, vel=63):
    ch = BARS[b]["chord"]
    n = PIANO_CH[ch]
    m = BARS[b]["meter"]
    if m == "5/4":
        if variant == 0:
            events = [(0, 3, [n[0]]), (3, 3, [n[2]]), (6, 2, [n[1]]), (8, 4, [n[2], n[3]]),
                      (14, 2, [n[1]]), (16, 4, [n[0], n[2]])]
        elif variant == 1:
            events = [(0, 2, [n[1]]), (2, 4, [n[0], n[2]]), (8, 3, [n[3]]), (11, 1, [n[2]]),
                      (12, 6, [n[1], n[2]])]
        else:
            # eighth-note triplets on beat 4, quarter-note triplets over beats 1-2
            events = [(0, F(8, 3), [n[0]]), (F(8, 3), F(8, 3), [n[1]]), (F(16, 3), F(8, 3), [n[2]]),
                      (8, 4, [n[1], n[3]]), (12, F(4, 3), [n[2]]), (F(40, 3), F(4, 3), [n[1]]),
                      (F(44, 3), F(4, 3), [n[0]]), (16, 4, [n[2]])]
    elif m == "4/4":
        if variant == 0:
            events = [(0, 4, [n[0], n[1]]), (6, 2, [n[2]]), (8, 3, [n[1], n[3]]),
                      (11, 1, [n[2]]), (12, 3, [n[0], n[2]])]
        elif variant == 1:
            events = [(0, 3, [n[2]]), (3, 1, [n[1]]), (4, 4, [n[0]]), (8, 2, [n[3]]),
                      (10, 2, [n[2]]), (12, 4, [n[0], n[1]])]
        elif variant == 2:
            # half-note triplets: three notes against four quarter-note beats
            events = [(0, F(16, 3), [n[0], n[1]]), (F(16, 3), F(16, 3), [n[1], n[2]]),
                      (F(32, 3), F(16, 3), [n[0], n[2]])]
        else:
            events = [(0, F(8, 3), [n[0]]), (F(8, 3), F(8, 3), [n[1]]), (F(16, 3), F(8, 3), [n[2]]),
                      (8, F(8, 3), [n[3]]), (F(32, 3), F(8, 3), [n[2]]), (F(40, 3), F(8, 3), [n[1]])]
    elif m == "7/8":
        events = [(0, 2, [n[0], n[1]]), (4, 2, [n[1], n[2]]), (8, 2, [n[2]]), (10, 2, [n[1], n[3]])]
    elif m == "9/8":
        events = [(0, 6, [n[0]]), (6, 4, [n[1], n[2]]), (10, 2, [n[3]]), (12, 6, [n[1]])]
    for k, (s, d, ps) in enumerate(events):
        put(PN, b, s, d, ps, vel + (16 if k == 0 else 0), stacc=(m == "7/8"))

def strings(b, vel=63, upper_change=False):
    bar = BARS[b]
    n = STRING_CH[bar["chord"]]
    L = bar["len"]
    if bar["meter"] == "5/4":
        put(ST, b, 0, 12, n, vel)
        second = [n[0], "D5"] if bar["chord"] in ("Bb", "C", "Dm", "F", "Gm") else [n[0], n[1]]
        put(ST, b, 12, 8, second if upper_change else [n[1]], vel)
    elif bar["meter"] == "4/4":
        put(ST, b, 0, 8, n, vel)
        put(ST, b, 8, 6, [n[1]], max(47, vel - 16))
    elif bar["meter"] == "7/8":
        put(ST, b, 0, 8, [n[0]], vel)
        put(ST, b, 8, 6, n, vel)
    elif bar["meter"] == "9/8":
        # F4 pedal across the bridge, with a slower inner change
        put(ST, b, 0, 12, ["F4", n[1]], vel)
        put(ST, b, 12, 6, ["F4"], max(47, vel - 16))

def approach(b, current_end=None):
    bar = BARS[b]
    if b + 1 >= len(BARS):
        return None
    nxt = BARS[b + 1]["chord"]
    target = P(BASS[nxt][0])
    root = P(BASS[bar["chord"]][0])
    fifth = P(BASS[bar["chord"]][1])
    candidates = [target - 1, target + 1, target - 2, target + 2]
    allowed = {PC[x] for x in PALETTE[bar["chord"]]}
    for c in candidates:
        if c == target:
            continue
        if 29 <= c <= 45 and c % 12 in allowed and c not in (root,):
            # keep a fifth as a fifth only if it also approaches; that's still valid
            return c
    return None

def bassline(b, style="verse", vel=87):
    bar = BARS[b]
    ch = bar["chord"]
    r, f = [P(x) for x in BASS[ch]]
    ap = approach(b)
    L = bar["len"]
    m = bar["meter"]
    if m == "5/4":
        if style == "long":
            ev = [(0, 12, r), (12, 6, f)]
        elif style == "alt":
            ev = [(0, 6, r), (6, 2, r), (8, 4, f), (12, 4, r), (16, 2, f), (18, 2, ap or f)]
        else:
            # shares the theme's long-short opening
            ev = [(0, 3, r), (3, 1, r), (4, 4, f), (10, 2, f), (12, 4, r), (16, 2, f), (18, 2, ap or f)]
    elif m == "4/4":
        if style == "tres":
            ev = [(0, 3, r), (3, 3, r), (6, 3, f), (9, 3, f), (12, 2, r), (14, 2, ap or f)]
        elif style == "long":
            ev = [(0, 8, r), (8, 6, f)]
        else:
            ev = [(0, 3, r), (3, 1, r), (4, 4, f), (8, 2, r), (10, 2, r), (12, 2, f), (14, 2, ap or f)]
    elif m == "7/8":
        ev = [(0, 3, r), (4, 3, f), (8, 4, r), (12, 2, ap or r)]
    elif m == "9/8":
        ev = [(0, 10, r), (12, 6, f if style == "alt" else r)]
    for s, d, p in ev:
        put(BA, b, s, d, [p], vel + (8 if s == 0 else 0))

# ---------------------------------------------------------------- drums
def drums(b, level=1, variant=0, fill=False, crash=False):
    bar = BARS[b]
    m, L = bar["meter"], bar["len"]
    hits = {}

    def h(s, string, drum, vel):
        if 0 <= s < L:
            hits.setdefault(s, {})
            # one note per drum string
            hits[s][string] = (drum, vel)

    if m == "5/4":
        groups = [0, 12]
    elif m == "4/4":
        groups = [0, 8]
    elif m == "7/8":
        groups = [0, 4, 8]
    else:
        groups = [0, 6, 12]

    if level == 0:
        h(0, 3, 36, 63)
        if m == "9/8":
            h(6, 5, 76, 47)
            if variant % 2:
                h(12, 5, 76, 63)
                h(16, 5, 76, 47)
        else:
            h(L - 4, 2, 37, 47)
        return_events = True

    elif m == "9/8":
        for s in range(0, L, 2):
            if variant % 2 == 0 or s % 6 != 4:
                h(s, 1, 42, 63 if s in groups else 47)
        h(0, 3, 36, 79)
        h(6, 3, 36, 63)
        h(12, 2, 37, 79)
        if variant % 3 == 2:
            h(10, 3, 36, 63)

    elif m == "7/8":
        for s in range(0, L, 2):
            h(s, 1, 42, 79 if s in groups else 47)
        h(0, 3, 36, 95)
        h(4, 2, 38 if level > 1 else 37, 79)
        h(8, 3, 36, 95)
        h(12, 2, 38, 79)
        if variant % 2:
            h(6, 3, 36, 63)
            h(10, 1, 46, 63)
        if variant % 3 == 2:
            h(2, 2, 38, 47)
            h(11, 1, 42, 47)

    else:
        cym = 51 if level >= 3 else 42
        for s in range(0, L, 2):
            if level == 1 and s % 4 == 2 and variant % 3 == 1:
                continue
            h(s, 1, cym, (79 if s in groups else 47) if level < 3 else (79 if s % 4 == 0 else 63))
        h(0, 3, 36, 95 if level > 1 else 79)
        h(3, 3, 36, 63) if variant % 2 == 0 else h(6, 3, 36, 79)
        sn = 37 if level == 1 else 38
        if m == "5/4":
            h(4, 2, sn, 79 if level == 1 else 95)
            h(12, 3, 36, 95)
            h(16, 2, sn, 79 if level == 1 else 95)
            if variant % 3 == 1:
                h(8, 3, 36, 79)
            if variant % 3 == 2:
                h(10, 2, 38, 47)
                h(18, 5, 54, 63)
            if variant % 4 == 3:
                h(14, 3, 36, 63)
        else:
            if level == 1:
                h(8, 2, 37, 79)
                h(12, 3, 36, 79)
            else:
                h(4, 2, 38, 95)
                h(8, 3, 36, 95)
                h(12, 2, 38, 95)
            if variant % 3 == 1:
                h(10, 3, 36, 79)
                h(14, 1, 46, 79)
            elif variant % 3 == 2:
                h(7, 2, 38, 47)
                h(15, 1, 42, 47)
                h(11, 3, 36, 63)
            if variant % 4 == 3:
                h(6, 5, 54, 63)
                h(14, 5, 54, 63)

    if fill:
        count = 4 if level <= 1 else 6
        begin = L - count
        for s in range(begin, L):
            hits.pop(s, None)
        toms = [48, 48, 45, 45, 41, 41] if count == 6 else [38, 48, 45, 41]
        for k in range(count):
            if level <= 1 and k % 2 == 1:
                continue
            h(begin + k, 4 if toms[k] != 38 else 2, toms[k], [63, 63, 79, 79, 95, 111][k + (6 - count)])
        h(begin, 3, 36, 79)

    if crash:
        h(0, 1, 49, 111 if level >= 2 else 79)

    write_drums(b, hits)

def write_drums(b, hits):
    starts = sorted(hits)
    for k, s in enumerate(starts):
        nxt = starts[k + 1] if k + 1 < len(starts) else BARS[b]["len"]
        items = hits[s]
        # Drum chords share one velocity in practice; keep the individual velocities anyway.
        notes = [(st, d, "normal") for st, (d, v) in sorted(items.items())]
        e = put(DR, b, s, min(2, nxt - s), notes, max(v for _, v in items.values()))
        e["velocities"] = {st: v for st, (_, v) in items.items()}

# ---------------------------------------------------------------- vocals
VR = [(0, 3), (3, 1), (4, 2), (6, 2), (8, 2), (10, 4)]
VR2 = [(2, 2), (4, 3), (7, 1), (8, 2), (10, 4)]
VR_LONG = [(1, 1), (2, 2), (4, 2), (6, 2), (8, 2), (10, 4)]

verse1 = [
    ("F4 D4 F4 G4 F4 D4", "Frost a-long the win-dow"),
    ("G4 A4 G4 E4 D4 E4", "Still I count the sea-gulls"),
    ("F4 D4 F4 G4 Bb4 F4", "Down be-low, the swim-mers"),
    ("C5 A4 G4 A4 G4 E4", "Gath-er where the waves break"),
    ("D4 G4 Bb4 C5 Bb4 G4", "One old man in red wool"),
    ("G4 E4 G4 A4 C5 G4", "Holds a yel-low tow-el"),
    ("A4 G4 F4 G4 A4 D5", "I put on my blue coat"),
    ("D4 E4 G4 A4 C5 D5", "Leave the key be-hind me"),
]
verse2 = [
    ("D4 F4 G4 F4 D4 F4", "First the cold takes my breath"),
    ("G4 A4 G4 E4 G4 E4", "Then I hear my-self laugh"),
    ("F4 D4 F4 G4 Bb4 F4", "He says he is Mi-lan"),
    ("C5 A4 G4 E4 G4 E4", "Six-ty years of win-ters"),
    ("G4 Bb4 D5 C5 Bb4 G4", "We walk back through the square"),
    ("E4 G4 A4 C5 A4 G4", "Hot tea waits on a bench"),
    ("D5 C5 A4 G4 F4 D4", "No one asks why I came"),
    ("D4 E4 G4 E4 D4 C5", "Some-one saves me a seat"),
]
for i, (ps, ws) in enumerate(verse1):
    sing(B("Verse 1", i), seq(VR, ps), ws, 79)

for i, (ps, ws) in enumerate(verse2):
    rh = VR if i % 4 in (0, 2) else VR_LONG
    sing(B("Verse 2", i), seq(rh, ps), ws, 95)

PR = [(0, 2), (2, 2), (4, 2), (6, 2), (8, 4)]
pre1 = [
    ("D5 C5 Bb4 C5 D5", "My feet touch the stones"),
    ("C5 A4 C5 D5 E5", "My hands start to shake"),
    ("E5 D5 C5 D5 E5", "Do I turn back home"),
    ("G5 E5 D5 E5 C5", "Then I hear them laugh"),
]
pre2 = [
    ("D5 C5 Bb4 D5 G4", "Next year, I'll re-turn"),
    ("A4 C5 D5 C5 E5", "Bring a spare red scarf"),
    ("E5 D5 C5 D5 G5", "Stand up-on these stones"),
    ("G5 E5 D5 E5 D5", "Wait for some-one new"),
]
for i in range(4):
    sing(B("Pre-Chorus 1", i), seq(PR, pre1[i][0]), pre1[i][1], 79 if i < 2 else 95)
    sing(B("Pre-Chorus 2", i), seq(PR, pre2[i][0]), pre2[i][1], 95)

# Chorus call uses the theme's dotted opening and rising contour.
CA = [(0, 3), (3, 1), (4, 2), (6, 2), (8, 2), (10, 1), (11, 3)]
CB = [(0, 3), (3, 1), (4, 2), (6, 2), (8, 2), (10, 4)]
chorus = [
    (CA, "Bb4 C5 D5 F5 G5 F5 D5", "Step in-to the win-ter sea"),
    (CB, "G5 F5 D5 F5 D5 C5", "Let the wa-ter find me"),
    (CA, "Bb4 C5 D5 F5 G5 F5 D5", "Step in-to the win-ter sea"),
    (CB, "C5 D5 E5 G5 E5 C5", "Hear the laugh-ter car-ry"),
    (CA, "G4 Bb4 C5 D5 F5 D5 C5", "I was stand-ing on the shore"),
    (CB, "D5 E5 G5 E5 D5 E5", "Now I run to meet them"),
    (CA, "D5 C5 D5 F5 G5 F5 D5", "Here the waves be-gin a-gain"),
    (CB, "F5 D5 C5 Bb4 C5 Bb4", "Take my hand, I'm read-y"),
]
chorus2 = list(chorus)
chorus2[1] = (CB, "G5 F5 D5 F5 G5 F5", "Let the wa-ter find me")
chorus2[5] = (CB, "E5 G5 E5 D5 E5 G5", "Now I run to meet them")
chorus2[7] = (CB, "F5 D5 C5 D5 C5 Bb4", "Take my hand, I'm read-y")

final = list(chorus2)
final[0] = chorus[0]
final[4] = (CA, "G4 Bb4 C5 D5 F5 D5 C5", "Now I share the win-ter shore")
final[5] = (CB, "E5 G5 E5 D5 C5 E5", "Now I wave to oth-ers")
final[7] = (CB, "F5 D5 C5 Bb4 C5 Bb4", "I am here, I'm read-y")

for section, data, vel in [("Chorus 1", chorus, 95), ("Chorus 2", chorus2, 95), ("Final Chorus", final, 111)]:
    for i, (rh, ps, ws) in enumerate(data):
        sing(B(section, i), seq(rh, ps), ws, vel)

bridge = [
    ([(0, 4), (4, 2), (6, 4), (10, 2), (12, 2), (14, 3)], "D5 C5 Bb4 C5 D5 F5", "The waves nev-er asked me"),
    ([(0, 4), (4, 2), (6, 4), (10, 2), (12, 5)], "F5 D5 C5 D5 Bb4", "To be some-one else"),
    ([(0, 4), (4, 2), (6, 4), (10, 2), (12, 2), (14, 3)], "D5 C5 Bb4 G4 Bb4 C5", "They just kept on roll-ing"),
    ([(0, 4), (4, 2), (6, 4), (10, 2), (12, 5)], "C5 D5 F5 D5 Bb4", "And I let them in"),
]
for i, (rh, ps, ws) in enumerate(bridge):
    sing(B("Bridge", i), seq(rh, ps), ws, 79 if i < 3 else 95)

sing(B("Outro", 2), seq([(2, 2), (4, 2), (6, 2), (8, 4), (12, 6)], "D5 C5 D5 C5 Bb4"),
     "Meet me by the sea", 79)

# ---------------------------------------------------------------- arrangement
ANSWERS = {
    "Bb": [(15, 1, "C5"), (16, 2, "D5"), (18, 2, "Bb4")],
    "C":  [(15, 1, "D5"), (16, 2, "E5"), (18, 2, "C5")],
    "Dm": [(15, 1, "C5"), (16, 2, "D5"), (18, 2, "F5")],
    "Gm": [(15, 1, "C5"), (16, 2, "D5"), (18, 2, "Bb4")],
    "F":  [(15, 1, "C5"), (16, 2, "D5"), (18, 2, "F5")],
}

for si, (name, meter, harmony) in enumerate(SECTIONS):
    for i, b in enumerate(SEC[name]):
        bar = BARS[b]
        ch = bar["chord"]
        last = i == len(harmony) - 1
        half_end = (i == 3 and len(harmony) == 8)

        if name == "Intro":
            if i == 0:
                pick_pick_strum(b, 63)
            else:
                strum(b, V5_A if i % 2 else V5_B, shift=-16)
            melody(CL, b, [THEME_A, THEME_B, THEME_A, THEME_C][i], 79)
            if i >= 2:
                piano_phrase(b, 0 if i == 2 else 2, 47)
            if i == 3:
                bassline(b, "long", 79)
                drums(b, 1, 0, fill=True)

        elif name in ("Verse 1", "Verse 2"):
            second = name == "Verse 2"
            if not second:
                pat = [V5_A, V5_B, V5_A, V5_C][i % 4]
                strum(b, pat, shift=-16 if i < 4 else 0)
            else:
                # palm-muted verse 2, opening up in its second half
                if i < 4:
                    pats = [
                        "p--p" "x---" "p-.." "p-p-" "....",
                        "p---" "p-x-" "...." "p--p" "x-..",
                    ]
                    strum(b, pats[i % 2])
                else:
                    strum(b, V5_A if i % 2 == 0 else V5_C)
            bassline(b, ("alt" if i % 2 else "verse"), 79 if not second else 87)
            if second or i >= 4:
                piano_phrase(b, (2 if i % 2 == 1 else 1) if second else (i % 2), 47 if not second else 63)
            if second and i >= 4:
                strings(b, 47, upper_change=(i % 2 == 0))
            if second and i % 2 == 0:
                melody(CL, b, ANSWERS[ch], 63)
            elif not second and i % 2 == 1:
                melody(CL, b, ANSWERS[ch], 63)
            drums(b, 1 if not second else (2 if i >= 4 else 1),
                  i % 4, fill=last or half_end, crash=(i == 0 and second))

        elif name in ("Pre-Chorus 1", "Pre-Chorus 2"):
            second = name == "Pre-Chorus 2"
            if not last:
                strum(b, PRE_A if i % 2 == 0 else PRE_B, shift=-16 if i == 0 else 0, stacc=True)
            else:
                # crescendo: increase both the number of strings and the force
                v = LOW[ch]
                put(AC, b, 0, 2, [v[0]], 47, tab=True, text=ch, palm=True, stroke="down")
                put(AC, b, 2, 2, v[:2], 63, tab=True, palm=True, stroke="down")
                put(AC, b, 4, 2, v[:2], 63, tab=True, stroke="down")
                put(AC, b, 6, 2, v[1:3], 79, tab=True, stroke="down")
                put(AC, b, 8, 2, v[1:], 79, tab=True, stroke="down")
                put(AC, b, 10, 2, v, 95, tab=True, stroke="down")
                put(AC, b, 12, 2, v, 111, tab=True, accent=True, stroke="down")
            bassline(b, vel=79 + (8 if i >= 2 else 0))
            piano_phrase(b, 0, 47 + 16 * (i // 2))
            if i >= 2 or second:
                strings(b, 63 + 16 * (i == 3))
            if second and i < 2:
                # late, sustained reply after the vocal phrase
                put(CL, b, 12, 2, {"Gm": "D5", "Am": "E5"}[ch], 63)
            drums(b, 1 if i < 2 else 2, i + (1 if second else 0), fill=last)

        elif name in ("Chorus 1", "Chorus 2", "Final Chorus"):
            if name == "Chorus 1":
                pat = C4_A if i % 2 == 0 else C4_B
            elif name == "Chorus 2":
                pat = C4_TRES if i < 4 or i % 2 == 0 else C4_B
            else:
                pat = C4_TRES if i in (4, 5) else (C4_A if i % 2 == 0 else C4_B)
            strum(b, pat, register="high", shift=-16 if (name == "Chorus 1" and i < 4) else 0)
            style = "tres" if pat == C4_TRES else "chorus"
            bassline(b, style, 95)

            if name == "Chorus 1":
                if i >= 4 or i in (1, 3):
                    piano_phrase(b, i % 2, 63)
                if i >= 2:
                    strings(b, 63)
            elif name == "Chorus 2":
                piano_phrase(b, 2 if i in (1, 5) else (3 if i in (3, 7) else i % 2), 63)
                if i < 4 or i >= 6:
                    strings(b, 79)
            else:
                piano_phrase(b, 2 if i in (1, 3) else (i % 2), 79)
                strings(b, 79)

            # Clean guitar replies after the singer, in the short gap before the next bar.
            if (name == "Chorus 1" and i in (3, 7)) or (name == "Chorus 2" and i in (1, 3, 5, 7)) or \
               (name == "Final Chorus" and i in (1, 3, 5, 7)):
                tail = {"C": ("D5", "E5"), "Bb": ("C5", "D5"), "F": ("C5", "D5")}[ch]
                if i in (1, 5):
                    # The last eighth anticipates the next chord, so answer with a held dyad.
                    put(CL, b, 6, 4, ["G4", "C5"] if ch == "C" else ["A4", "C5"], 63)
                else:
                    put(CL, b, 14, 1, tail[0], 79)
                    put(CL, b, 15, 1, tail[1], 63)
            elif name in ("Chorus 2", "Final Chorus") and i == 0:
                # late entry: held harmony under the end of the sung phrase
                put(CL, b, 10, 4, ["Bb4", "D5"], 63)
            elif name == "Final Chorus" and i in (2, 6):
                # displaced answer: hold a chord tone within the phrase
                put(CL, b, 4, 4, ["Bb4", "D5"] if ch == "Bb" else ["A4", "D5"], 63)

            drums(b, 2 if name == "Chorus 1" or (name == "Chorus 2" and i < 4) else 3,
                  (i + (0 if name == "Chorus 1" else 1)) % 4,
                  fill=last or half_end, crash=(i in (0, 4)))

        elif name == "Interlude":
            melody(CL, b, [THEME_A, THEME_B, THEME_DM, THEME_C][i], 95)
            if i < 2:
                strum(b, V5_B if i == 0 else V5_A)
            else:
                strum(b, "X--x--g--x--" "X-----" "..")
            bassline(b, "alt" if i % 2 else "verse", 95)
            # piano uses triplets over the first four beats, then rests
            if i % 2 == 1:
                piano_phrase(b, 2, 63)
            else:
                n = PIANO_CH[ch]
                put(PN, b, 0, F(16, 3), [n[0], n[1]], 63)
                put(PN, b, F(16, 3), F(16, 3), [n[1], n[2]], 63)
                put(PN, b, F(32, 3), F(16, 3), [n[0], n[2]], 79)
                put(PN, b, 16, 4, [n[1]], 63)
            if i >= 1:
                strings(b, 63 if i < 3 else 79, upper_change=True)
            drums(b, 3 if i < 2 else 2, i, fill=last or i == 1, crash=i == 0)

        elif name == "Bridge":
            strings(b, 47 if i < 2 else 63)
            bassline(b, "alt" if i in (1, 3) else "long", 79)
            if i >= 1:
                piano_phrase(b, 0, 47)
            if i == 3:
                strum(b, "X-----" "x---g-" "p-p-..", shift=-16)
            if i >= 2:
                drums(b, 1, i, fill=last)

        elif name == "Rebuild":
            # Bass and its accompanying accents are handled as a 5-beat cycle below.
            drums(b, 1 if i == 0 else (2 if i < 3 else 3), i % 4, fill=last, crash=i == 0)
            if i >= 1:
                if i < 3:
                    strum(b, "p--p" "..p-" "x---" "p-..", shift=-16 if i == 1 else 0)
                elif i == 3:
                    strum(b, C4_TRES)
                else:
                    v = LOW[ch]
                    for k, s in enumerate(range(0, 16, 2)):
                        ns = v[:1] if k < 2 else v[:2] if k < 4 else v[1:] if k < 6 else v
                        put(AC, b, s, 2, ns, [47, 47, 63, 63, 79, 95, 111, 111][k],
                            tab=True, stroke="down", **({"text": ch} if k == 0 else {}))
            if i >= 2:
                piano_phrase(b, 3 if i in (2, 3) else 1, 47 if i == 2 else 63)
            if i >= 3:
                strings(b, 79 if i == 3 else 95)
            if i == 4:
                melody(CL, b, [(0, 3, "C5"), (3, 1, "D5"), (4, 4, "E5"), (8, 4, "G5"), (12, 4, "E5")], 95)

        elif name == "Outro":
            if i == 0:
                strum(b, V5_A, shift=-16)
                melody(CL, b, THEME_A, 79)
                bassline(b, "long", 79)
                strings(b, 63)
                drums(b, 1, 0, crash=True)
            elif i == 1:
                pick_pick_strum(b, 63)
                melody(CL, b, THEME_B, 79)
                bassline(b, "long", 63)
                strings(b, 47)
                drums(b, 0, 0)
                piano_phrase(b, 1, 47)
            elif i == 2:
                pick_pick_strum(b, 47)
                piano_phrase(b, 0, 47)
                put(ST, b, 0, 12, ["F4", "Bb4"], 47)
                bassline(b, "long", 63)
            else:
                pick_pick_strum(b, 47, end=True)
                melody(CL, b, THEME_HOME, 63)
                put(BA, b, 0, 12, ["Bb1"], 63)
                put(ST, b, 0, 18, ["F4", "D5"], 47)
                put(PN, b, 0, 6, ["D4", "F4"], 47)
                put(PN, b, 12, 6, ["F4", "Bb4"], 47)

# Add a delayed clean-guitar pickup before the first chorus (anacrusis).
# The pre-chorus vocal ends at slot 12, leaving the last two sixteenths free.
for pre in ("Pre-Chorus 1", "Pre-Chorus 2"):
    bb = SEC[pre][-1]
    put(CL, bb, 12, 1, "C5", 63)
    put(CL, bb, 13, 1, "D5", 79)

# Rebuild: 5-beat bass cycle against 4/4 drums; four cycles fill five bars.
rb = SEC["Rebuild"]
rb_start = BARS[rb[0]]["start"]
for cyc in range(4):
    for off, length, pitch in [(0, 6, "C2"), (6, 2, "C2"), (8, 4, "G2"), (12, 4, "C2"), (16, 4, "G2")]:
        absolute = rb_start + cyc * 20 + off
        remaining = F(length)
        pos = F(absolute)
        cont = False
        while remaining > 0:
            bi = next(k for k in rb if BARS[k]["start"] <= pos < BARS[k]["start"] + BARS[k]["len"])
            local = pos - BARS[bi]["start"]
            take = min(remaining, BARS[bi]["len"] - local)
            put(BA, bi, local, take, [pitch], (95 if off == 0 else 63 + 8 * min(cyc, 2)),
                accent=(off == 0 and not cont), continuation=cont)
            # continuation across a split is converted to a tie by the renderer
            pos += take
            remaining -= take
            cont = True

# ---------------------------------------------------------------- anticipated chord changes
# Lizzio lesson 12: change on the last eighth of the bar and tie over the next downbeat.
ANTICIPATED = [
    B("Chorus 1", 1), B("Chorus 1", 5),
    B("Chorus 2", 1), B("Chorus 2", 5),
    B("Final Chorus", 1), B("Final Chorus", 5),
]

def cut_range(track, a, z):
    kept = []
    for e in EV[track]:
        s, end = e["start"], e["start"] + e["length"]
        if end <= a or s >= z:
            kept.append(e)
        elif s < a:
            e["length"] = a - s
            kept.append(e)
        elif end > z:
            e["start"] = z
            e["length"] = end - z
            kept.append(e)
    EV[track] = kept

for b in ANTICIPATED:
    bar, nxt = BARS[b], BARS[b + 1]
    a = F(nxt["start"] - 2)
    z = F(nxt["start"] + 4)
    ch = nxt["chord"]
    cut_range(AC, a, z)
    put(AC, b, bar["len"] - 2, 6, HIGH[ch], 111, tab=True, cross=True,
        text=ch, accent=True, stroke="down")
    cut_range(BA, a, F(nxt["start"]))
    # Bass anticipates the same root, then the next bar continues with its own line.
    cut_range(BA, F(nxt["start"]), F(nxt["start"] + 4))
    put(BA, b, bar["len"] - 2, 6, [BASS[ch][0]], 95, cross=True)
    for t in (CL, PN, ST, VO):
        # Sustains stop before the harmony changes.
        for e in list(EV[t]):
            s, end = e["start"], e["start"] + e["length"]
            if s < a < end:
                if e["start"].denominator != 1 or e["length"].denominator != 1:
                    # Drop the whole final triplet note rather than leave a truncated triplet.
                    EV[t].remove(e)
                else:
                    e["length"] = a - s
            elif a <= s < nxt["start"]:
                EV[t].remove(e)

# ---------------------------------------------------------------- rendering
PLAIN = {
    16: (1, False), 12: (2, True), 8: (2, False), 6: (4, True),
    4: (4, False), 3: (8, True), 2: (8, False), 1: (16, False),
}

def split(bar, s, n, triplet=False):
    s, n = F(s), F(n)
    out = []
    while n > 0:
        if triplet or s.denominator != 1 or n.denominator != 1:
            opts = [(F(16, 3), 2), (F(8, 3), 4), (F(4, 3), 8), (F(2, 3), 16)]
            chosen = None
            for d, val in opts:
                if d <= n:
                    # keep triplet groups aligned where possible
                    chosen = (d, val, False, True)
                    break
            if chosen is None and n >= 1 and s.denominator == 1:
                chosen = (F(1), 16, False, False)
            if chosen is None:
                raise ValueError(("triplet split", bar, s, n))
        else:
            acc = 0
            for g in bar["groups"]:
                if s < acc + g:
                    break
                acc += g
            pos = s - acc
            room = acc + g - s
            halves = {"4/4": (0, 8), "5/4": (0, 12), "7/8": (), "9/8": ()}[bar["meter"]]
            if bar["meter"] == "4/4" and s == 0 and n >= 16:
                c = 16
            elif pos == 0:
                if n >= 8 and s in halves:
                    c = 8
                elif g == 6 and n >= 6:
                    c = 6
                elif n >= 4 and room >= 4:
                    c = 4
                elif n == 3 and room >= 3:
                    c = 3
                elif n >= 2 and room >= 2:
                    c = 2
                else:
                    c = 1
            elif pos % 2 == 0 and n >= 2 and room >= 2:
                c = 2
            else:
                c = 1
            val, dot = PLAIN[c]
            chosen = (F(c), val, dot, False)
        out.append(chosen)
        s += chosen[0]
        n -= chosen[0]
    return out

def is_triplet_event(e):
    return e["start"].denominator != 1 or e["length"].denominator != 1

song = gp.Song()
song.title = TITLE
song.artist = "Mario Lucki"
song.tempo = TEMPO
song.key = gp.KeySignature.BMajorFlat
song.measureHeaders = []
song.tracks = []
song.notice = [
    "Bb Lydian. Constant eighth-note pulse across 5/4, 7/8, 4/4 and 9/8.",
    "Guitars in open F, low to high: F2 C3 F3 A3 C4 F4.",
]

tick = 960
KEY = gp.KeySignature.BMajorFlat  # two flats
song.key = KEY

for i, bar in enumerate(BARS):
    h = gp.MeasureHeader(number=i + 1, start=tick)
    h.timeSignature = gp.TimeSignature(numerator=bar["num"], denominator=gp.Duration(value=bar["den"]))
    if bar["meter"] == "5/4":
        h.timeSignature.beams = [4, 4, 2, 0]
    elif bar["meter"] == "7/8":
        h.timeSignature.beams = [2, 2, 3, 0]
    elif bar["meter"] == "9/8":
        h.timeSignature.beams = [3, 3, 3, 0]
    else:
        h.timeSignature.beams = [2, 2, 2, 2]
    h.keySignature = KEY
    if bar["marker"]:
        h.marker = gp.Marker(title=bar["marker"])
    song.measureHeaders.append(h)
    tick += bar["len"] * 240

starts = [bar["start"] for bar in BARS]

def locate(pos):
    import bisect
    return bisect.bisect_right(starts, pos) - 1

for ti, (name, tuning, program, volume, pan) in enumerate(SPEC):
    percussion = name == DR
    chn = 9 if percussion else ti
    t = gp.Track(song, number=ti + 1, name=name, isPercussionTrack=percussion,
                 channel=gp.MidiChannel(channel=chn, effectChannel=15 if percussion else ti + 10,
                                        instrument=program, volume=volume, balance=pan, reverb=45))
    t.strings = [gp.GuitarString(i + 1, p) for i, p in enumerate(tuning)]
    t.measures = []
    if name == BA:
        t.clefTranspose = 12
    if name in (AC, CL, BA):
        t.indicateTuning = True

    per = [[] for _ in BARS]
    events = sorted(EV[name], key=lambda e: e["start"])
    for k, e in enumerate(events):
        if k + 1 < len(events):
            assert e["start"] + e["length"] <= events[k + 1]["start"], (
                "overlap", name, locate(e["start"]) + 1, e, events[k + 1])
        pos, remaining = e["start"], e["length"]
        tied = bool(e.get("continuation", False))
        while remaining > 0:
            bi = locate(pos)
            local = pos - BARS[bi]["start"]
            take = min(remaining, BARS[bi]["len"] - local)
            per[bi].append((local, take, e, tied))
            pos += take
            remaining -= take
            tied = True

    for bi, bar in enumerate(BARS):
        meas = gp.Measure(t, song.measureHeaders[bi])
        voice = meas.voices[0]

        def emit(local, length, e=None, tied=False):
            trip = bool(e is not None and is_triplet_event(e))
            pieces = split(bar, local, length, triplet=trip)
            for pi, (d, val, dot, tr) in enumerate(pieces):
                dur = gp.Duration(value=val, isDotted=dot,
                                  tuplet=gp.Tuplet(3, 2) if tr else gp.Tuplet(1, 1))
                beat = gp.Beat(voice, duration=dur)
                if e is None:
                    beat.status = gp.BeatStatus.rest
                else:
                    beat.status = gp.BeatStatus.normal
                    is_tie = tied or pi > 0
                    if percussion and is_tie:
                        beat.status = gp.BeatStatus.rest
                    else:
                        for st, fr, typ in e["notes"]:
                            vel = e.get("velocities", {}).get(st, e["vel"])
                            nt = gp.Note(beat, value=fr, velocity=vel, string=st,
                                         type=gp.NoteType.tie if is_tie else gp.NoteType.normal)
                            nt.effect.palmMute = bool(e.get("palm"))
                            nt.effect.staccato = bool(e.get("stacc")) and not is_tie
                            nt.effect.accentuatedNote = bool(e.get("accent")) and not is_tie
                            beat.notes.append(nt)
                        if not is_tie:
                            if e.get("text"):
                                beat.text = e["text"]
                            if e.get("stroke"):
                                beat.effect.pickStroke = (gp.BeatStrokeDirection.up if e["stroke"] == "up"
                                                          else gp.BeatStrokeDirection.down)
                voice.beats.append(beat)

        cur = F(0)
        for local, length, e, tied in per[bi]:
            assert local >= cur
            if local > cur:
                emit(cur, local - cur)
            emit(local, length, e, tied)
            cur = local + length
        if cur < bar["len"]:
            emit(cur, bar["len"] - cur)
        t.measures.append(meas)
    song.tracks.append(t)

voice_number = [s[0] for s in SPEC].index(VO) + 1
lyric = gp.Lyrics(trackChoice=voice_number)
lyric.lines[0].startingMeasure = 1
lyric.lines[0].lyrics = " ".join(w for _, w in sorted(LYRICS))
song.lyrics = lyric

gp.write(song, str(FILE), version=(5, 1, 0))

def chord_map():
    result = []
    for i, bar in enumerate(BARS):
        if i in ANTICIPATED:
            result.append(dict(chord=bar["chord"], change=bar["len"] - 2, next=BARS[i + 1]["chord"]))
        else:
            result.append(dict(chord=bar["chord"]))
    return result

plan = dict(
    title=TITLE, file=FILE.name, tempo=TEMPO,
    scale=[PC[x] for x in "Bb C D E F G A".split()],
    triads={c: {"root": PC[TRIADS[c][0]], "fifth": PC[TRIADS[c][2]]} for c in TRIADS},
    bars=[dict(meter=b["meter"], marker=b["marker"], section=b["section"], **cm)
          for b, cm in zip(BARS, chord_map())],
    tunings={s[0]: s[1] for s in SPEC},
    anticipated=[b + 1 for b in ANTICIPATED],
    rebuild=[b + 1 for b in rb],
    acoustic_tops={
        str(locate(e["start"]) + 1): None for e in EV[AC]
    },
)
# Record the highest pitch of every acoustic attack, in order.
plan["acoustic_tops"] = [
    [locate(e["start"]) + 1, float(e["start"] - starts[locate(e["start"])]),
     max(OPEN_F[s - 1] + f for s, f, _ in e["notes"])]
    for e in sorted(EV[AC], key=lambda e: e["start"])
]
(OUT / "january_sea_plan.json").write_text(json.dumps(plan, indent=1))
seconds = cursor / 4 * 60 / TEMPO
print(f"Wrote {FILE}")
print(f"{len(BARS)} bars, {seconds:.1f} seconds")
for name, ids in SEC.items():
    print(f"{ids[0]+1}-{ids[-1]+1} {name} {BARS[ids[0]]['meter']}")
