#!/usr/bin/env python3
"""
Build script for "The Bell-Caster of Ghent" (2026-12-25)
Original melodic progressive heavy metal / thrash-groove metal storytelling song.
Key: E Phrygian (E F G A B C D) | Tempo: 130 BPM | Metre: 7/8 (2+2+3) & 4/4 | 104 bars (3:00.9)
Written completely from scratch.
"""

import os
import bisect
from collections import defaultdict
import guitarpro as gp
from guitarpro.models import (
    Song, Track, MeasureHeader, Measure, Voice, Beat, Note,
    Duration, TimeSignature, GuitarString, MidiChannel, Marker,
    BeatStatus, NoteType, Tuplet, Lyrics, LyricLine
)

OUT_DIR = "/workspace/songs/2026-12-25"
OUT_FILE = os.path.join(
    OUT_DIR,
    "01_The_Bell_Caster_of_Ghent_prog-metal_E-phrygian_7-8_4-4_std.gp5",
)

# ---------------------------------------------------------------------------
# Scale & Harmony: E Phrygian = E(4) F(5) G(7) A(9) B(11) C(0) D(2)
# ---------------------------------------------------------------------------
SCALE_PCS = {4, 5, 7, 9, 11, 0, 2}

# Rub-free chord-safe pentatonic subsets of E Phrygian (no {4,5} or {11,0} pairs)
CHORD_INFO = {
    "E5": {"root": 4,  "fifth": 11, "safe": {4, 7, 9, 11, 2}},
    "F5": {"root": 5,  "fifth": 0,  "safe": {5, 7, 9, 0, 2}},
    "G5": {"root": 7,  "fifth": 2,  "safe": {7, 9, 11, 2, 4}},
    "Am": {"root": 9,  "fifth": 4,  "safe": {9, 0, 2, 4, 7}},
    "Dm": {"root": 2,  "fifth": 9,  "safe": {2, 5, 7, 9, 0}},
    "C5": {"root": 0,  "fifth": 7,  "safe": {0, 2, 4, 7, 9}},
}

STD_GTR = [64, 59, 55, 50, 45, 40]   # E4 B3 G3 D3 A2 E2
STD_BASS = [43, 38, 33, 28]          # G2 D2 A1 E1

# Rhythm Guitar voicings: max fret stretch <= 4, always >= 5 semitones above bass!
RHYTHM_CHORDS = {
    "E5": {
        "full":  [(6, 0), (5, 2), (4, 2), (3, 4)],  # E2 B2 E3 B3 (min 40)
        "med":   [(5, 2), (4, 2), (3, 4)],
        "ghost": [(4, 2), (3, 4)],
        "chug":  [(6, 0), (5, 2)],
        "ped":   [(6, 0)],
        "dead":  [(5, 2), (4, 2)],
    },
    "F5": {
        "full":  [(6, 1), (5, 3), (4, 3), (3, 5)],  # F2 C3 F3 C4 (min 41)
        "med":   [(5, 3), (4, 3), (3, 5)],
        "ghost": [(4, 3), (3, 5)],
        "chug":  [(6, 1), (5, 3)],
        "ped":   [(6, 1)],
        "dead":  [(5, 3), (4, 3)],
    },
    "G5": {
        "full":  [(6, 3), (5, 5), (4, 5), (3, 7)],  # G2 D3 G3 D4 (min 43)
        "med":   [(5, 5), (4, 5), (3, 7)],
        "ghost": [(4, 5), (3, 7)],
        "chug":  [(6, 3), (5, 5)],
        "ped":   [(6, 3)],
        "dead":  [(5, 5), (4, 5)],
    },
    "Am": {
        "full":  [(5, 0), (4, 2), (3, 2), (2, 1)],  # A2 E3 A3 C4 (min 45)
        "med":   [(4, 2), (3, 2), (2, 1)],
        "ghost": [(3, 2), (2, 1)],
        "chug":  [(5, 0), (4, 2)],
        "ped":   [(5, 0)],
        "dead":  [(4, 2), (3, 2)],
    },
    "Dm": {
        "full":  [(4, 0), (3, 2), (2, 3), (1, 1)],  # D3 A3 D4 F4 (min 50)
        "med":   [(3, 2), (2, 3), (1, 1)],
        "ghost": [(2, 3), (1, 1)],
        "chug":  [(4, 0), (3, 2)],
        "ped":   [(4, 0)],
        "dead":  [(3, 2), (2, 3)],
    },
    "C5": {
        "full":  [(5, 3), (4, 5), (3, 5), (2, 5)],  # C3 G3 C4 E4 (min 48)
        "med":   [(4, 5), (3, 5), (2, 5)],
        "ghost": [(3, 5), (2, 5)],
        "chug":  [(5, 3), (4, 5)],
        "ped":   [(5, 3)],
        "dead":  [(4, 5), (3, 5)],
    },
}

# Organ / Cathedral Bells (frets 5-13, max stretch <= 3)
ORGAN_CHORDS = {
    "E5": {
        "pad":  [(4, 9), (3, 9), (2, 8)],    # B3 E4 G4
        "bell": [(2, 5), (1, 7)],            # E4 B4
        "high": [(2, 12), (1, 12)],          # B4 E5
    },
    "F5": {
        "pad":  [(4, 10), (3, 10), (2, 10)], # C4 F4 A4
        "bell": [(2, 6), (1, 8)],            # F4 C5
        "high": [(2, 10), (1, 13)],          # A4 F5
    },
    "G5": {
        "pad":  [(4, 9), (3, 7), (2, 8)],    # B3 D4 G4
        "bell": [(2, 8), (1, 10)],           # G4 D5
        "high": [(2, 12), (1, 10)],          # B4 D5
    },
    "Am": {
        "pad":  [(4, 7), (3, 9), (2, 10)],   # A3 E4 A4
        "bell": [(2, 10), (1, 8)],           # A4 C5
        "high": [(2, 13), (1, 12)],          # C5 E5
    },
    "Dm": {
        "pad":  [(4, 7), (3, 7), (2, 6)],    # A3 D4 F4
        "bell": [(2, 6), (1, 10)],           # F4 D5
        "high": [(2, 10), (1, 10)],          # A4 D5
    },
    "C5": {
        "pad":  [(4, 10), (3, 9), (2, 8)],   # C4 E4 G4
        "bell": [(2, 8), (1, 8)],            # G4 C5
        "high": [(2, 13), (1, 15)],          # C5 G5
    },
}

BASS_POS = {
    "E5": {"r": (4, 0), "5": (3, 2)},  # E1=28, B1=35
    "F5": {"r": (4, 1), "5": (3, 3)},  # F1=29, C2=36
    "G5": {"r": (4, 3), "5": (2, 0)},  # G1=31, D2=38
    "Am": {"r": (3, 0), "5": (4, 0)},  # A1=33, E1=28
    "Dm": {"r": (2, 0), "5": (3, 0)},  # D2=38, A1=33
    "C5": {"r": (3, 3), "5": (4, 3)},  # C2=36, G1=31
}

def pitch_to_gtr(midi, min_fret=0, max_fret=16, pref_fret=7, pref_strings=(1, 2, 3, 4)):
    best, best_cost = None, 999
    for st in pref_strings:
        fr = midi - STD_GTR[st - 1]
        if min_fret <= fr <= max_fret:
            cost = abs(fr - pref_fret) + (0.2 if st > 3 else 0)
            if cost < best_cost:
                best_cost, best = cost, (st, fr)
    if best is None:
        for st in (1, 2, 3, 4, 5, 6):
            fr = midi - STD_GTR[st - 1]
            if 0 <= fr <= 19:
                return (st, fr)
        raise ValueError(f"Cannot map MIDI {midi} to guitar")
    return best

def pitch_to_bass(midi, min_fret=0, max_fret=7, pref_fret=2):
    best, best_cost = None, 999
    for st in (4, 3, 2, 1):
        fr = midi - STD_BASS[st - 1]
        if min_fret <= fr <= max_fret:
            cost = abs(fr - pref_fret)
            if cost < best_cost:
                best_cost, best = cost, (st, fr)
    if best is None:
        raise ValueError(f"Cannot map MIDI {midi} to bass")
    return best

# ---------------------------------------------------------------------------
# Section & Bar layout (104 bars, 1568 sixteenths @ 130 BPM = 3:00.9)
# ---------------------------------------------------------------------------
METERS = {
    "7/8": (14, 7, 8, [4, 4, 6]),
    "4/4": (16, 4, 4, [4, 4, 4, 4]),
}

BARS = []
cursor = 0

def add_section(name, meter, chords):
    global cursor
    L, num, den, groups = METERS[meter]
    indices = []
    for i, ch in enumerate(chords):
        idx = len(BARS)
        BARS.append(dict(
            index=idx,
            start=cursor,
            len=L,
            meter=meter,
            ts=(num, den),
            groups=groups,
            chord=ch,
            section=name,
            marker=name if i == 0 else None,
            tuplet_mode=None,
        ))
        indices.append(idx)
        cursor += L
    return indices

SEC_INTRO   = add_section("Intro (7/8 Foundry)",       "7/8", ["E5", "F5", "E5", "Dm", "E5", "F5", "E5", "Dm"])
SEC_V1      = add_section("Verse 1 (7/8)",             "7/8", ["E5", "E5", "F5", "Dm", "Am", "F5", "G5", "E5",
                                                               "E5", "E5", "F5", "Dm", "Am", "F5", "G5", "E5"])
SEC_PC1     = add_section("Pre-Chorus 1 (3v4)",        "4/4", ["Am", "F5", "G5", "E5", "Am", "F5", "Dm", "E5"])
SEC_CH1     = add_section("Chorus 1",                  "4/4", ["E5", "F5", "G5", "Am", "F5", "Dm", "G5", "E5"])
SEC_V2      = add_section("Verse 2 (7/8)",             "7/8", ["E5", "F5", "E5", "Dm", "Am", "G5", "F5", "E5",
                                                               "E5", "F5", "E5", "Dm", "Am", "G5", "F5", "E5"])
SEC_PC2     = add_section("Pre-Chorus 2 (3v4)",        "4/4", ["Am", "F5", "Dm", "E5"])
SEC_CH2     = add_section("Chorus 2",                  "4/4", ["E5", "F5", "G5", "Am", "F5", "Dm", "G5", "E5"])
SEC_TRADE   = add_section("Trade: Bass vs Guitar",     "4/4", ["E5", "E5", "F5", "F5", "Dm", "Dm", "G5", "E5"])
SEC_BRK     = add_section("Breakdown (Slow Triplets)", "4/4", ["E5", "F5", "Dm", "E5",
                                                               "E5", "F5", "Am", "E5",
                                                               "F5", "Dm", "G5", "E5"])
SEC_CLIMAX  = add_section("Climax Chorus",             "4/4", ["E5", "F5", "G5", "Am", "F5", "Dm", "G5", "E5"])
SEC_OUTRO   = add_section("Outro (7/8 Bell)",          "7/8", ["E5", "F5", "E5", "Dm", "E5", "F5", "E5", "E5"])

for b in SEC_BRK[4:8]:
    BARS[b]["tuplet_mode"] = "q3"
for b in SEC_BRK[8:11]:
    BARS[b]["tuplet_mode"] = "h3"

rhythm_ev, lead_ev, organ_ev, bass_ev, voice_ev, drum_ev = [], [], [], [], [], []
rhythm_tup, lead_tup, organ_tup, bass_tup, voice_tup, drum_tup = {}, {}, {}, {}, {}, {}

def ev(lst, start, length, vel, notes, **kw):
    d = dict(start=start, length=length, vel=vel, notes=notes)
    d.update(kw)
    lst.append(d)

# ---------------------------------------------------------------------------
# 1. RHYTHM GUITAR
# ---------------------------------------------------------------------------
def add_rhythm_pattern(bar_idx, pat, show_chord=True):
    bar = BARS[bar_idx]
    ch = bar["chord"]
    voicings = RHYTHM_CHORDS[ch]
    assert len(pat) == bar["len"], f"Pattern len {len(pat)} != {bar['len']} in bar {bar_idx+1}"
    labeled = not show_chord
    i = 0
    while i < len(pat):
        c = pat[i]
        if c in (".", "-"):
            i += 1
            continue
        j = i + 1
        while j < len(pat) and pat[j] == "-":
            j += 1
        length = j - i
        text = ch if not labeled else None
        labeled = True
        slot = bar["start"] + i
        if c == "X":
            ev(rhythm_ev, slot, length, 111, [(s, f, "normal") for s, f in voicings["full"]], accent=True, text=text)
        elif c == "x":
            ev(rhythm_ev, slot, length, 79, [(s, f, "normal") for s, f in voicings["med"]], text=text)
        elif c == "g":
            ev(rhythm_ev, slot, length, 47, [(s, f, "normal") for s, f in voicings["ghost"]], text=text)
        elif c == "p":
            ev(rhythm_ev, slot, length, 95, [(s, f, "normal") for s, f in voicings["chug"]], palm=True, text=text)
        elif c == "o":
            ev(rhythm_ev, slot, length, 79, [(s, f, "normal") for s, f in voicings["ped"]], palm=True, text=text)
        elif c == "d":
            ev(rhythm_ev, slot, 1, 79, [(s, f, "dead") for s, f in voicings["dead"]], no_tie=True, text=text)
        else:
            raise ValueError(f"Unknown rhythm char: {c}")
        i = j

# Intro (7/8)
for idx, pat in zip(SEC_INTRO, [
    "X-ooX-ooX-oopp",
    "X-ooX-ooX-oo..",
    "X-oopp-oX-oopp",
    "X---..ppX-oo..",
    "X-ooX-ooX-oopp",
    "X-oopp-oX-oxg.",
    "X-ooX-ooX-oopp",
    "X---x-..X---..",
]):
    add_rhythm_pattern(idx, pat)

# Verse 1 (7/8) — rotated 16th-note permutations with wide rests
for idx, pat in zip(SEC_V1, [
    "p-oo..ppX-oo..",
    "p-o.p-..p-oo..",
    "X-oo..ppX---..",
    "p-..pp-op-oo..",
    "p-oo..d.X-oo..",
    "p-..p-ooX-oo..",
    "X-o.d.ppX---..",
    "p-oo..ppX-....",
    "p-oo..ppX-ood.",
    "p-o.d.ppp-oo..",
    "X-oo..ppX-ox..",
    "p-..pp-op-ood.",
    "p-oo..d.X-oo..",
    "p-..p-ooX-ox..",
    "X-o.d.ppX-oo..",
    "X---..ppX---..",
]):
    add_rhythm_pattern(idx, pat)

# Pre-Chorus 1 (4/4): strict 3-against-4 polymeter across bars 25-30 (96 slots -> 32 attacks, gap=3)
pc1_start = BARS[SEC_PC1[0]]["start"]
pc1_poly_end = BARS[SEC_PC1[5]]["start"] + 16
for slot in range(pc1_start, pc1_poly_end, 3):
    b_idx = SEC_PC1[(slot - pc1_start) // 16]
    ch = BARS[b_idx]["chord"]
    voicings = RHYTHM_CHORDS[ch]
    is_bar_first = (slot - BARS[b_idx]["start"]) < 3
    rem = (BARS[b_idx]["start"] + 16) - slot
    ev(rhythm_ev, slot, min(2, rem), 111, [(s, f, "normal") for s, f in voicings["full"]],
       accent=True, text=(ch if is_bar_first else None))
add_rhythm_pattern(SEC_PC1[6], "p-p-p-p-x-x-X-X-")
add_rhythm_pattern(SEC_PC1[7], "X---X---........")

# Chorus 1 (4/4): three-loudness-level strums (111/79/47) + gallops + dead chucks
for idx, pat in zip(SEC_CH1, [
    "X-gxx-d.X-gxX-g.",
    "X-g.x-g.X-gxx-d.",
    "X-gxx-g.X-d.x-gx",
    "X---x-g.X-gxx-..",
    "X-gxx-d.X-gxX-g.",
    "X-g.x-d.X-gxx-g.",
    "X-gxx-g.X-gxX-d.",
    "X---X---x-g.X-..",
]):
    add_rhythm_pattern(idx, pat)

# Verse 2 (7/8): syncopated dead-note chucks & rotated cells
for idx, pat in zip(SEC_V2, [
    "p-d.p-ooX-ood.",
    "X-oo..d.X-oo..",
    "p-oop-d.X-oo..",
    "p-d.pp-oX---..",
    "p-oo..d.X-ox..",
    "X-o.d.ppX-oo..",
    "p-d.p-ooX-ox..",
    "p-oo..ppX-....",
    "p-d.p-ooX-ood.",
    "X-ood.ppX-oo..",
    "p-oop-d.X-ox..",
    "p-d.pp-oX-oo..",
    "p-oo..d.X-ox..",
    "X-o.d.ppX-ox..",
    "p-d.p-ooX-oo..",
    "X---..ppX---..",
]):
    add_rhythm_pattern(idx, pat)

# Pre-Chorus 2 (4/4): 3-bar 3v4 polymeter (bars 57-59 -> 16 attacks, gap=3) + bar 60 stop-time
pc2_start = BARS[SEC_PC2[0]]["start"]
pc2_poly_end = BARS[SEC_PC2[2]]["start"] + 16
for slot in range(pc2_start, pc2_poly_end, 3):
    b_idx = SEC_PC2[(slot - pc2_start) // 16]
    ch = BARS[b_idx]["chord"]
    voicings = RHYTHM_CHORDS[ch]
    is_bar_first = (slot - BARS[b_idx]["start"]) < 3
    rem = (BARS[b_idx]["start"] + 16) - slot
    ev(rhythm_ev, slot, min(2, rem), 111, [(s, f, "normal") for s, f in voicings["full"]],
       accent=True, text=(ch if is_bar_first else None))
add_rhythm_pattern(SEC_PC2[3], "X---X---........")

# Chorus 2 (4/4)
for idx, pat in zip(SEC_CH2, [
    "X-gxx-d.X-gxx-gx",
    "X-g.x-d.X-gxX-g.",
    "X-gxx-g.X-d.X-gx",
    "X---x-d.X-gxx-..",
    "X-gxx-d.X-gxX-gx",
    "X-g.x-g.X-d.x-gx",
    "X-gxx-d.X-gxX-g.",
    "X---X---X---....",
]):
    add_rhythm_pattern(idx, pat)

# Trade: Rhythm lays out on odd bars (69, 71, 73, 75), answers on even bars (70, 72, 74, 76)
for k, pat in enumerate([
    "X-ppX-d.X-ppX-..",
    "X-d.ppX-X-ppX-..",
    "X-ppX-d.X-d.X-..",
    "X-ppX-ppX---X---",
]):
    add_rhythm_pattern(SEC_TRADE[2 * k + 1], pat)

# Breakdown: sparse 77-80, q3 81-84, h3 85-87, stop-time 88
add_rhythm_pattern(SEC_BRK[0], "X-------........")
add_rhythm_pattern(SEC_BRK[2], "X-------........")

for b_idx in SEC_BRK[4:8]:
    ch = BARS[b_idx]["chord"]
    v = RHYTHM_CHORDS[ch]
    full_n = [(s, f, "normal") for s, f in v["full"]]
    chug_n = [(s, f, "normal") for s, f in v["chug"]]
    rhythm_tup[b_idx] = [
        dict(vel=111, notes=full_n, accent=True, text=ch),
        dict(vel=95,  notes=chug_n, palm=True),
        dict(vel=111, notes=full_n, accent=True),
        dict(vel=111, notes=full_n, accent=True),
        dict(vel=95,  notes=chug_n, palm=True),
        None,
    ]

for b_idx in SEC_BRK[8:11]:
    ch = BARS[b_idx]["chord"]
    v = RHYTHM_CHORDS[ch]
    full_n = [(s, f, "normal") for s, f in v["full"]]
    rhythm_tup[b_idx] = [
        dict(vel=111, notes=full_n, accent=True, text=ch),
        dict(vel=111, notes=full_n, accent=True),
        dict(vel=111, notes=full_n, accent=True),
    ]

add_rhythm_pattern(SEC_BRK[11], "X---X---........")

# Climax Chorus (4/4): double-tresillo (3+3+3+3+4) + gallop drive
for idx, pat in zip(SEC_CLIMAX, [
    "X-gX-gX-gX-gX-gx",
    "X-gxx-d.X-gxX-gx",
    "X-gX-gX-gX-gX-d.",
    "X---x-g.X-gxx-gx",
    "X-gX-gX-gX-gX-gx",
    "X-gxx-d.X-gxX-g.",
    "X-gX-gX-gX-gX-gx",
    "X---X---X---X---",
]):
    add_rhythm_pattern(idx, pat)

# Outro (7/8)
for idx, pat in zip(SEC_OUTRO, [
    "X-ooX-ooX-oopp",
    "X-oopp-oX-oo..",
    "X-ooX-ooX-oopp",
    "X---x-..X---..",
    "p-oo..ppX---..",
    "p-oo....X---..",
    "o-oo....X---..",
    "X-------------",
]):
    add_rhythm_pattern(idx, pat)

# ---------------------------------------------------------------------------
# 2. LEAD GUITAR (Overdrive, E Standard) — Foundry Bell Motif
# ---------------------------------------------------------------------------
def add_lead_line(bar_idx, notes_spec, pref_fret=9, vel=95):
    bar = BARS[bar_idx]
    safe = CHORD_INFO[bar["chord"]]["safe"]
    prev_fr = pref_fret
    for off, length, midi in notes_spec:
        assert (midi % 12) in safe, f"Lead MIDI {midi} unsafe for {bar['chord']} in bar {bar_idx+1}"
        st, fr = pitch_to_gtr(midi, min_fret=5, max_fret=16, pref_fret=prev_fr, pref_strings=(1, 2, 3))
        ev(lead_ev, bar["start"] + off, length, vel, [(st, fr, "normal")], accent=(off == 0))
        prev_fr = fr

# Intro bars 5-8: Foundry Bell Motif (A B A' C)
add_lead_line(SEC_INTRO[4], [(0, 4, 64), (4, 2, 67), (6, 2, 69), (8, 6, 71)], pref_fret=9, vel=111)
add_lead_line(SEC_INTRO[5], [(0, 4, 72), (4, 2, 69), (6, 2, 67), (8, 4, 65)], pref_fret=10, vel=111)
add_lead_line(SEC_INTRO[6], [(0, 4, 64), (4, 2, 67), (6, 2, 71), (8, 6, 74)], pref_fret=10, vel=111)
add_lead_line(SEC_INTRO[7], [(0, 4, 69), (4, 2, 65), (6, 2, 67), (8, 4, 65)], pref_fret=9, vel=95)

# Verse 1 rests: short bell echoes
add_lead_line(SEC_V1[3],  [(8, 2, 69), (10, 4, 65)], pref_fret=8, vel=79)
add_lead_line(SEC_V1[7],  [(8, 2, 67), (10, 4, 64)], pref_fret=8, vel=79)
add_lead_line(SEC_V1[11], [(8, 2, 72), (10, 4, 69)], pref_fret=10, vel=79)
add_lead_line(SEC_V1[15], [(8, 2, 71), (10, 4, 64)], pref_fret=9, vel=79)

# Pre-Chorus 1: quarter-note melodic pulse over 3v4 rhythm
add_lead_line(SEC_PC1[2], [(0, 4, 67), (4, 4, 69), (8, 4, 71), (12, 4, 74)], pref_fret=9, vel=95)
add_lead_line(SEC_PC1[3], [(0, 4, 71), (4, 4, 69), (8, 6, 67)], pref_fret=9, vel=95)
add_lead_line(SEC_PC1[4], [(0, 4, 69), (4, 4, 72), (8, 4, 74), (12, 4, 76)], pref_fret=10, vel=95)
add_lead_line(SEC_PC1[5], [(0, 4, 72), (4, 4, 69), (8, 6, 65)], pref_fret=10, vel=95)
add_lead_line(SEC_PC1[6], [(0, 4, 69), (4, 4, 72), (8, 4, 74), (12, 4, 72)], pref_fret=10, vel=111)

# Chorus 1: harmonized counter-melody
add_lead_line(SEC_CH1[0], [(0, 4, 71), (4, 2, 67), (6, 2, 69), (8, 6, 71)], pref_fret=10, vel=95)
add_lead_line(SEC_CH1[1], [(0, 4, 72), (4, 2, 69), (6, 2, 67), (8, 6, 65)], pref_fret=10, vel=95)
add_lead_line(SEC_CH1[2], [(0, 4, 67), (4, 2, 69), (6, 2, 71), (8, 6, 74)], pref_fret=10, vel=95)
add_lead_line(SEC_CH1[3], [(0, 4, 72), (4, 4, 69), (8, 6, 67)], pref_fret=10, vel=95)
add_lead_line(SEC_CH1[4], [(0, 4, 72), (4, 2, 74), (6, 2, 72), (8, 6, 69)], pref_fret=10, vel=95)
add_lead_line(SEC_CH1[5], [(0, 4, 69), (4, 2, 67), (6, 2, 65), (8, 6, 69)], pref_fret=9, vel=95)
add_lead_line(SEC_CH1[6], [(0, 4, 71), (4, 2, 74), (6, 2, 71), (8, 6, 67)], pref_fret=10, vel=95)
add_lead_line(SEC_CH1[7], [(0, 6, 71), (8, 6, 64)], pref_fret=9, vel=111)

# Verse 2: call-and-response licks in vocal rests
for rel, spec in {
    1:  [(8, 2, 72), (10, 4, 69)],
    3:  [(8, 2, 69), (10, 2, 67), (12, 2, 65)],
    5:  [(8, 2, 71), (10, 4, 67)],
    7:  [(8, 2, 69), (10, 4, 64)],
    9:  [(8, 2, 72), (10, 2, 69), (12, 2, 65)],
    11: [(8, 2, 74), (10, 4, 69)],
    13: [(8, 2, 74), (10, 4, 71)],
    15: [(8, 2, 67), (10, 4, 64)],
}.items():
    add_lead_line(SEC_V2[rel], spec, pref_fret=10, vel=95)

# Pre-Chorus 2
add_lead_line(SEC_PC2[0], [(0, 4, 69), (4, 4, 72), (8, 4, 74), (12, 4, 76)], pref_fret=11, vel=111)
add_lead_line(SEC_PC2[1], [(0, 4, 72), (4, 4, 74), (8, 6, 72)], pref_fret=11, vel=111)
add_lead_line(SEC_PC2[2], [(0, 4, 74), (4, 4, 72), (8, 4, 69), (12, 4, 72)], pref_fret=11, vel=111)

# Chorus 2: lifted higher register
add_lead_line(SEC_CH2[0], [(0, 4, 76), (4, 2, 74), (6, 2, 71), (8, 6, 76)], pref_fret=12, vel=111)
add_lead_line(SEC_CH2[1], [(0, 4, 77), (4, 2, 74), (6, 2, 72), (8, 6, 69)], pref_fret=12, vel=111)
add_lead_line(SEC_CH2[2], [(0, 4, 74), (4, 2, 71), (6, 2, 74), (8, 6, 76)], pref_fret=12, vel=111)
add_lead_line(SEC_CH2[3], [(0, 4, 76), (4, 4, 72), (8, 6, 69)], pref_fret=12, vel=111)
add_lead_line(SEC_CH2[4], [(0, 4, 77), (4, 2, 74), (6, 2, 72), (8, 6, 74)], pref_fret=12, vel=111)
add_lead_line(SEC_CH2[5], [(0, 4, 74), (4, 2, 72), (6, 2, 69), (8, 6, 74)], pref_fret=12, vel=111)
add_lead_line(SEC_CH2[6], [(0, 4, 74), (4, 2, 76), (6, 2, 74), (8, 6, 71)], pref_fret=12, vel=111)
add_lead_line(SEC_CH2[7], [(0, 6, 76), (8, 6, 71)], pref_fret=12, vel=111)

# Trade even bars (70, 72, 74, 76)
add_lead_line(SEC_TRADE[1], [(0, 2, 76), (2, 1, 74), (3, 1, 71), (4, 2, 67), (8, 2, 71), (10, 2, 74), (12, 4, 76)], pref_fret=12, vel=111)
add_lead_line(SEC_TRADE[3], [(0, 2, 77), (2, 1, 74), (3, 1, 72), (4, 2, 69), (8, 2, 72), (10, 2, 74), (12, 4, 77)], pref_fret=12, vel=111)
add_lead_line(SEC_TRADE[5], [(0, 2, 74), (2, 1, 72), (3, 1, 69), (4, 2, 65), (8, 2, 69), (10, 2, 72), (12, 4, 74)], pref_fret=11, vel=111)
add_lead_line(SEC_TRADE[7], [(0, 2, 71), (2, 2, 74), (4, 2, 76), (6, 2, 74), (8, 8, 76)], pref_fret=12, vel=111)

# Breakdown Slow Triplets: q3 & h3
def lead_tup_bar(bar_idx, midis, pref_fret=11, vel=111):
    safe = CHORD_INFO[BARS[bar_idx]["chord"]]["safe"]
    out, pf = [], pref_fret
    for m in midis:
        if m is None:
            out.append(None)
        else:
            assert (m % 12) in safe
            st, fr = pitch_to_gtr(m, min_fret=5, max_fret=16, pref_fret=pf, pref_strings=(1, 2, 3))
            out.append(dict(vel=vel, notes=[(st, fr, "normal")], accent=True))
            pf = fr
    lead_tup[bar_idx] = out

lead_tup_bar(SEC_BRK[5],  [72, 69, 72, 74, 72, None], pref_fret=11)
lead_tup_bar(SEC_BRK[7],  [71, 67, 69, 71, 76, None], pref_fret=11)
lead_tup_bar(SEC_BRK[8],  [77, 74, 72], pref_fret=12)
lead_tup_bar(SEC_BRK[9],  [74, 72, 69], pref_fret=12)
lead_tup_bar(SEC_BRK[10], [74, 76, 74], pref_fret=12)

# Climax Chorus
add_lead_line(SEC_CLIMAX[0], [(0, 4, 76), (4, 2, 79), (6, 2, 76), (8, 6, 74)], pref_fret=13, vel=111)
add_lead_line(SEC_CLIMAX[1], [(0, 4, 77), (4, 2, 74), (6, 2, 72), (8, 6, 74)], pref_fret=13, vel=111)
add_lead_line(SEC_CLIMAX[2], [(0, 4, 79), (4, 2, 76), (6, 2, 74), (8, 6, 71)], pref_fret=13, vel=111)
add_lead_line(SEC_CLIMAX[3], [(0, 4, 76), (4, 4, 72), (8, 6, 69)], pref_fret=12, vel=111)
add_lead_line(SEC_CLIMAX[4], [(0, 4, 77), (4, 2, 79), (6, 2, 77), (8, 6, 74)], pref_fret=13, vel=111)
add_lead_line(SEC_CLIMAX[5], [(0, 4, 74), (4, 2, 72), (6, 2, 69), (8, 6, 74)], pref_fret=12, vel=111)
add_lead_line(SEC_CLIMAX[6], [(0, 4, 74), (4, 2, 76), (6, 2, 79), (8, 6, 76)], pref_fret=13, vel=111)
add_lead_line(SEC_CLIMAX[7], [(0, 8, 76), (8, 8, 79)], pref_fret=14, vel=111)

# Outro: Foundry Bell Motif returns & fades to lone high E bell
add_lead_line(SEC_OUTRO[0], [(0, 4, 64), (4, 2, 67), (6, 2, 69), (8, 6, 71)], pref_fret=9, vel=111)
add_lead_line(SEC_OUTRO[1], [(0, 4, 72), (4, 2, 69), (6, 2, 67), (8, 4, 65)], pref_fret=10, vel=95)
add_lead_line(SEC_OUTRO[2], [(0, 4, 64), (4, 2, 67), (6, 2, 71), (8, 6, 74)], pref_fret=10, vel=95)
add_lead_line(SEC_OUTRO[3], [(0, 4, 69), (4, 2, 65), (6, 2, 67), (8, 4, 65)], pref_fret=9, vel=79)
add_lead_line(SEC_OUTRO[4], [(0, 8, 64)], pref_fret=9, vel=79)
add_lead_line(SEC_OUTRO[6], [(0, 14, 71)], pref_fret=12, vel=63)
add_lead_line(SEC_OUTRO[7], [(0, 14, 76)], pref_fret=12, vel=79)

# ---------------------------------------------------------------------------
# 3. CATHEDRAL ORGAN / BELLS (Church Organ, MIDI 19)
# ---------------------------------------------------------------------------
def add_organ_chord(bar_idx, off, length, style="pad", vel=79):
    bar = BARS[bar_idx]
    notes = [(s, f, "normal") for s, f in ORGAN_CHORDS[bar["chord"]][style]]
    ev(organ_ev, bar["start"] + off, length, vel, notes, ring=True)

for b in SEC_INTRO[:4]:
    add_organ_chord(b, 0, 6, "bell", 79)
    add_organ_chord(b, 8, 6, "pad", 63)
for b in SEC_INTRO[4:]:
    add_organ_chord(b, 0, 8, "pad", 79)
    add_organ_chord(b, 8, 6, "bell", 79)

for rel in (2, 6, 10, 14):
    add_organ_chord(SEC_V1[rel], 0, 8, "bell", 63)

for slot in range(pc1_start, pc1_poly_end, 6):
    b_idx = SEC_PC1[(slot - pc1_start) // 16]
    rem = (BARS[b_idx]["start"] + 16) - slot
    notes = [(s, f, "normal") for s, f in ORGAN_CHORDS[BARS[b_idx]["chord"]]["bell"]]
    ev(organ_ev, slot, min(3, rem), 79, notes)
add_organ_chord(SEC_PC1[6], 0, 16, "pad", 95)
add_organ_chord(SEC_PC1[7], 0, 8, "high", 111)

for b in SEC_CH1:
    add_organ_chord(b, 0, 6, "pad", 79)
    add_organ_chord(b, 8, 6, "bell", 79)

for rel in (0, 4, 8, 12):
    add_organ_chord(SEC_V2[rel], 0, 8, "pad", 63)

for slot in range(pc2_start, pc2_poly_end, 6):
    b_idx = SEC_PC2[(slot - pc2_start) // 16]
    rem = (BARS[b_idx]["start"] + 16) - slot
    notes = [(s, f, "normal") for s, f in ORGAN_CHORDS[BARS[b_idx]["chord"]]["bell"]]
    ev(organ_ev, slot, min(3, rem), 95, notes)
add_organ_chord(SEC_PC2[3], 0, 8, "high", 111)

for b in SEC_CH2:
    add_organ_chord(b, 0, 8, "pad", 95)
    add_organ_chord(b, 8, 6, "high", 95)

for k in range(4):
    add_organ_chord(SEC_TRADE[2 * k + 1], 0, 4, "bell", 79)

for b in SEC_BRK[:4]:
    add_organ_chord(b, 0, 8, "bell", 79)
    add_organ_chord(b, 8, 8, "pad", 63)
for b in SEC_BRK[4:8]:
    ch = BARS[b]["chord"]
    pad_n = [(s, f, "normal") for s, f in ORGAN_CHORDS[ch]["pad"]]
    bell_n = [(s, f, "normal") for s, f in ORGAN_CHORDS[ch]["bell"]]
    organ_tup[b] = [
        dict(vel=95, notes=pad_n),
        None,
        dict(vel=95, notes=bell_n),
        dict(vel=95, notes=pad_n),
        None,
        dict(vel=79, notes=bell_n),
    ]
for b in SEC_BRK[8:11]:
    ch = BARS[b]["chord"]
    high_n = [(s, f, "normal") for s, f in ORGAN_CHORDS[ch]["high"]]
    pad_n = [(s, f, "normal") for s, f in ORGAN_CHORDS[ch]["pad"]]
    organ_tup[b] = [
        dict(vel=111, notes=high_n, accent=True),
        dict(vel=95,  notes=pad_n),
        dict(vel=111, notes=high_n, accent=True),
    ]
add_organ_chord(SEC_BRK[11], 0, 8, "high", 111)

for b in SEC_CLIMAX:
    add_organ_chord(b, 0, 8, "high", 111)
    add_organ_chord(b, 8, 8, "pad", 95)

for b in SEC_OUTRO[:6]:
    add_organ_chord(b, 0, 8, "bell", 79)
add_organ_chord(SEC_OUTRO[6], 0, 14, "pad", 63)
add_organ_chord(SEC_OUTRO[7], 0, 14, "high", 95)

# ---------------------------------------------------------------------------
# 4. PICKED BASS (E Standard, 4-string, MIDI 34)
# ---------------------------------------------------------------------------
def add_bass_events(bar_idx, specs):
    bar = BARS[bar_idx]
    ch = bar["chord"]
    bp = BASS_POS[ch]
    for off, length, kind, vel in specs:
        slot = bar["start"] + off
        if kind == "r":
            st, fr = bp["r"]
            ev(bass_ev, slot, length, vel, [(st, fr, "normal")], accent=(off == 0))
        elif kind == "5":
            st, fr = bp["5"]
            ev(bass_ev, slot, length, vel, [(st, fr, "normal")])
        elif kind == "d":
            st, fr = bp["r"]
            ev(bass_ev, slot, 1, 63, [(st, fr, "dead")], no_tie=True)
        elif isinstance(kind, int):
            assert (kind % 12) in CHORD_INFO[ch]["safe"], f"Bass MIDI {kind} unsafe for {ch}"
            st, fr = pitch_to_bass(kind, min_fret=0, max_fret=7, pref_fret=2)
            ev(bass_ev, slot, length, vel, [(st, fr, "normal")])
        else:
            raise ValueError(kind)

def step_approach(cur_ch, next_ch):
    next_r = STD_BASS[BASS_POS[next_ch]["r"][0] - 1] + BASS_POS[next_ch]["r"][1]
    safe = CHORD_INFO[cur_ch]["safe"]
    for delta in (-1, 1, -2, 2):
        cand = next_r + delta
        if 28 <= cand <= 35 and (cand % 12) in safe:
            return cand
    return None

# Intro bars 5-8
for b in SEC_INTRO[4:]:
    ap = step_approach(BARS[b]["chord"], BARS[b + 1]["chord"])
    add_bass_events(b, [
        (0, 2, "r", 111), (2, 2, "r", 79), (4, 2, "r", 95), (6, 2, "5", 79),
        (8, 4, "r", 111), (12, 2, ap if ap else "5", 79),
    ])

# Verse 1
for i, b in enumerate(SEC_V1):
    ap = step_approach(BARS[b]["chord"], BARS[b + 1]["chord"])
    if i % 4 == 3:
        specs = [(0, 4, "r", 111), (4, 2, "5", 95), (6, 1, "d", 63), (8, 4, "r", 111)]
    elif i % 2 == 0:
        specs = [(0, 2, "r", 111), (2, 2, "r", 79), (6, 2, "5", 95), (8, 2, "r", 111), (10, 2, "r", 79)]
    else:
        specs = [(0, 2, "r", 111), (3, 1, "d", 63), (4, 2, "r", 95), (8, 2, "5", 95), (10, 2, "r", 79)]
    if ap:
        specs.append((12, 2, ap, 79))
    add_bass_events(b, specs)

# Pre-Chorus 1
for b in SEC_PC1[:6]:
    ap = step_approach(BARS[b]["chord"], BARS[b + 1]["chord"])
    add_bass_events(b, [
        (0, 2, "r", 111), (2, 2, "r", 79), (4, 2, "r", 95), (6, 2, "5", 95),
        (8, 2, "r", 111), (10, 2, "r", 79), (12, 2, "5", 95), (14, 2, ap if ap else "r", 95),
    ])
add_bass_events(SEC_PC1[6], [
    (0, 2, "r", 95), (2, 2, "r", 95), (4, 2, "r", 95), (6, 2, "5", 95),
    (8, 2, "r", 111), (10, 2, "5", 111), (12, 2, "r", 111), (14, 2, "5", 111),
])
add_bass_events(SEC_PC1[7], [(0, 4, "r", 111), (4, 4, "r", 111)])

# Chorus 1
for b in SEC_CH1:
    ap = step_approach(BARS[b]["chord"], BARS[b + 1]["chord"])
    add_bass_events(b, [
        (0, 2, "r", 111), (2, 1, "r", 79), (3, 1, "r", 79),
        (4, 2, "5", 95), (6, 1, "d", 63),
        (8, 2, "r", 111), (10, 2, "r", 95),
        (12, 2, "5", 95), (14, 2, ap if ap else "r", 95),
    ])

# Verse 2
for b in SEC_V2:
    ap = step_approach(BARS[b]["chord"], BARS[b + 1]["chord"])
    add_bass_events(b, [
        (0, 2, "r", 111), (2, 1, "d", 63), (4, 2, "r", 95), (6, 2, "5", 95),
        (8, 2, "r", 111), (10, 2, "5", 79), (12, 2, ap if ap else "r", 95),
    ])

# Pre-Chorus 2
for b in SEC_PC2[:3]:
    ap = step_approach(BARS[b]["chord"], BARS[b + 1]["chord"])
    add_bass_events(b, [
        (0, 2, "r", 111), (2, 2, "r", 95), (4, 2, "5", 95), (6, 2, "r", 95),
        (8, 2, "r", 111), (10, 2, "5", 95), (12, 2, "r", 111), (14, 2, ap if ap else "5", 95),
    ])
add_bass_events(SEC_PC2[3], [(0, 4, "r", 111), (4, 4, "r", 111)])

# Chorus 2
for b in SEC_CH2:
    ap = step_approach(BARS[b]["chord"], BARS[b + 1]["chord"])
    add_bass_events(b, [
        (0, 2, "r", 111), (2, 1, "r", 79), (3, 1, "r", 79),
        (4, 2, "5", 95), (6, 2, "r", 95),
        (8, 2, "r", 111), (10, 1, "d", 63), (11, 1, "r", 95),
        (12, 2, "5", 95), (14, 2, ap if ap else "r", 95),
    ])

# Trade: Odd bars Bass leads syncopated 16th riff; even bars simpler root/5th anchor
add_bass_events(SEC_TRADE[0], [
    (0, 2, "r", 111), (2, 1, "d", 63), (3, 1, 33, 95),
    (4, 2, "5", 111), (6, 1, "d", 63), (7, 1, 38, 95),
    (8, 2, 40, 111),  (10, 2, 38, 95),
    (12, 2, 40, 111), (14, 2, "5", 95),
])
add_bass_events(SEC_TRADE[1], [(0, 4, "r", 111), (4, 4, "5", 95), (8, 4, "r", 111), (12, 4, "5", 95)])
add_bass_events(SEC_TRADE[2], [
    (0, 2, "r", 111), (2, 1, "d", 63), (3, 1, 31, 95),
    (4, 2, "r", 111), (6, 1, "d", 63), (7, 1, 38, 95),
    (8, 2, "5", 111), (10, 2, 38, 95),
    (12, 2, "5", 111), (14, 2, "r", 95),
])
add_bass_events(SEC_TRADE[3], [(0, 4, "r", 111), (4, 4, "5", 95), (8, 4, "r", 111), (12, 4, "5", 95)])
add_bass_events(SEC_TRADE[4], [
    (0, 2, "r", 111), (2, 1, "d", 63), (3, 1, 36, 95),
    (4, 2, "r", 111), (6, 1, "d", 63), (7, 1, 31, 95),
    (8, 2, "5", 111), (10, 2, 31, 95),
    (12, 2, "5", 111), (14, 2, 36, 95),
])
add_bass_events(SEC_TRADE[5], [(0, 4, "r", 111), (4, 4, "5", 95), (8, 4, "r", 111), (12, 4, "5", 95)])
add_bass_events(SEC_TRADE[6], [
    (0, 2, "r", 111), (2, 1, "d", 63), (3, 1, 33, 95),
    (4, 2, "r", 111), (6, 1, "d", 63), (7, 1, 40, 95),
    (8, 2, "5", 111), (10, 2, 40, 95),
    (12, 2, "5", 111), (14, 2, "r", 95),
])
add_bass_events(SEC_TRADE[7], [(0, 4, "r", 111), (4, 4, "r", 111), (8, 4, "5", 111), (12, 4, "r", 111)])

# Breakdown
for b in SEC_BRK[:4]:
    add_bass_events(b, [(0, 6, "r", 111), (8, 6, "5", 95)])
for b in SEC_BRK[4:8]:
    bp = BASS_POS[BARS[b]["chord"]]
    r_n = [(bp["r"][0], bp["r"][1], "normal")]
    f_n = [(bp["5"][0], bp["5"][1], "normal")]
    bass_tup[b] = [
        dict(vel=111, notes=r_n, accent=True),
        dict(vel=95,  notes=r_n),
        dict(vel=111, notes=f_n, accent=True),
        dict(vel=111, notes=r_n, accent=True),
        dict(vel=95,  notes=f_n),
        None,
    ]
for b in SEC_BRK[8:11]:
    bp = BASS_POS[BARS[b]["chord"]]
    r_n = [(bp["r"][0], bp["r"][1], "normal")]
    f_n = [(bp["5"][0], bp["5"][1], "normal")]
    bass_tup[b] = [
        dict(vel=111, notes=r_n, accent=True),
        dict(vel=111, notes=f_n, accent=True),
        dict(vel=111, notes=r_n, accent=True),
    ]
add_bass_events(SEC_BRK[11], [(0, 4, "r", 111), (4, 4, "r", 111)])

# Climax Chorus
for b in SEC_CLIMAX:
    ap = step_approach(BARS[b]["chord"], BARS[b + 1]["chord"])
    add_bass_events(b, [
        (0, 2, "r", 111), (2, 1, "r", 79), (3, 1, "r", 79),
        (4, 2, "5", 95), (6, 2, "r", 95),
        (8, 2, "r", 111), (10, 2, "r", 95),
        (12, 2, "5", 111), (14, 2, ap if ap else "r", 95),
    ])

# Outro
for b in SEC_OUTRO[:4]:
    ap = step_approach(BARS[b]["chord"], BARS[b + 1]["chord"])
    add_bass_events(b, [
        (0, 2, "r", 111), (2, 2, "r", 79), (4, 2, "r", 95), (6, 2, "5", 79),
        (8, 4, "r", 111), (12, 2, ap if ap else "5", 79),
    ])
add_bass_events(SEC_OUTRO[4], [(0, 6, "r", 95), (8, 6, "5", 79)])
add_bass_events(SEC_OUTRO[5], [(0, 6, "r", 95), (8, 6, "r", 79)])
add_bass_events(SEC_OUTRO[6], [(0, 14, "r", 79)])
add_bass_events(SEC_OUTRO[7], [(0, 14, "r", 95)])

# ---------------------------------------------------------------------------
# 5. VOICE (Lyrics, MIDI 53)
# ---------------------------------------------------------------------------
lyric_tokens = []

def split_syllables(text):
    out = []
    for word in text.strip().split():
        parts = word.split("-")
        for k, p in enumerate(parts):
            out.append(p + ("-" if k < len(parts) - 1 else ""))
    return out

def sing_bar(bar_idx, notes_spec, lyric_text, vel=95):
    syls = split_syllables(lyric_text)
    assert len(syls) == len(notes_spec), (
        f"Bar {bar_idx+1}: {len(syls)} syls ({syls}) != {len(notes_spec)} notes"
    )
    bar = BARS[bar_idx]
    safe = CHORD_INFO[bar["chord"]]["safe"]
    prev_fr = 5
    for (off, length, midi), _ in zip(notes_spec, syls):
        assert (midi % 12) in safe, f"Voice MIDI {midi} unsafe for {bar['chord']} in bar {bar_idx+1}"
        st, fr = pitch_to_gtr(midi, min_fret=0, max_fret=9, pref_fret=prev_fr, pref_strings=(2, 3, 4))
        ev(voice_ev, bar["start"] + off, length, vel, [(st, fr, "normal")])
        prev_fr = fr
    lyric_tokens.append(lyric_text.strip())

def sing_tup_bar(bar_idx, midis, lyric_text, vel=111):
    syls = split_syllables(lyric_text)
    sung = [m for m in midis if m is not None]
    assert len(syls) == len(sung), f"Tuplet bar {bar_idx+1}: {len(syls)} syls != {len(sung)} notes"
    bar = BARS[bar_idx]
    safe = CHORD_INFO[bar["chord"]]["safe"]
    out, prev_fr = [], 5
    for m in midis:
        if m is None:
            out.append(None)
        else:
            assert (m % 12) in safe, f"Voice tup MIDI {m} unsafe for {bar['chord']} in bar {bar_idx+1}"
            st, fr = pitch_to_gtr(m, min_fret=0, max_fret=9, pref_fret=prev_fr, pref_strings=(2, 3, 4))
            out.append(dict(vel=vel, notes=[(st, fr, "normal")], accent=True))
            prev_fr = fr
    voice_tup[bar_idx] = out
    lyric_tokens.append(lyric_text.strip())

# Verse 1 (bars 9-24)
sing_bar(SEC_V1[0],  [(0, 2, 59), (2, 2, 59), (4, 2, 57), (6, 2, 55), (8, 4, 59)], "Frost on the bel-fry")
sing_bar(SEC_V1[1],  [(0, 2, 59), (2, 2, 57), (4, 2, 55), (6, 2, 52), (8, 4, 55)], "stone, win-ter in Ghent")
sing_bar(SEC_V1[2],  [(0, 2, 60), (2, 2, 60), (4, 2, 57), (6, 2, 55), (8, 4, 53)], "Pie-ter wakes the oak")
sing_bar(SEC_V1[3],  [(0, 2, 57), (2, 2, 55), (4, 4, 53)],                         "burn-ing low")
sing_bar(SEC_V1[4],  [(0, 2, 57), (2, 2, 60), (4, 2, 62), (6, 2, 60), (8, 4, 57)], "Tin and red cop-per")
sing_bar(SEC_V1[5],  [(0, 2, 60), (2, 2, 57), (4, 2, 55), (6, 2, 53), (8, 4, 57)], "melt in the clay pit")
sing_bar(SEC_V1[6],  [(0, 2, 59), (2, 2, 62), (4, 2, 59), (6, 2, 57), (8, 4, 55)], "Bright as a ri-sing")
sing_bar(SEC_V1[7],  [(0, 2, 57), (2, 2, 55), (4, 4, 52)],                         "gold-en glow")
sing_bar(SEC_V1[8],  [(0, 2, 59), (2, 2, 62), (4, 2, 59), (6, 2, 57), (8, 4, 55)], "He taps the i-ron")
sing_bar(SEC_V1[9],  [(0, 2, 55), (2, 2, 57), (4, 2, 59), (6, 2, 57), (8, 4, 59)], "plug with a long bar")
sing_bar(SEC_V1[10], [(0, 2, 60), (2, 2, 62), (4, 2, 60), (6, 2, 57), (8, 4, 53)], "Gold-en ri-vers run")
sing_bar(SEC_V1[11], [(0, 2, 57), (2, 2, 55), (4, 4, 53)],                         "so deep now")
sing_bar(SEC_V1[12], [(0, 2, 57), (2, 2, 60), (4, 2, 64), (6, 2, 62), (8, 4, 60)], "Un-der the floor-boards")
sing_bar(SEC_V1[13], [(0, 2, 60), (2, 2, 57), (4, 2, 55), (6, 2, 53), (8, 4, 57)], "steam fills the raf-ters")
sing_bar(SEC_V1[14], [(0, 2, 59), (2, 2, 62), (4, 2, 64), (6, 2, 62), (8, 4, 59)], "Hold-ing the towns-folk")
sing_bar(SEC_V1[15], [(0, 2, 57), (2, 2, 55), (4, 4, 52)],                         "fast a-sleep")

# Pre-Chorus 1 (bars 25-32)
sing_bar(SEC_PC1[0], [(0, 3, 60), (3, 3, 62), (6, 3, 64), (9, 5, 60)],             "Hear the fur-nace")
sing_bar(SEC_PC1[1], [(0, 3, 60), (3, 3, 57), (6, 6, 53)],                         "roar in clay")
sing_bar(SEC_PC1[2], [(0, 3, 59), (3, 3, 62), (6, 3, 64), (9, 5, 62)],             "Ev-ry spark climbs")
sing_bar(SEC_PC1[3], [(0, 3, 59), (3, 3, 57), (6, 6, 55)],                         "through the dark")
sing_bar(SEC_PC1[4], [(0, 3, 60), (3, 3, 62), (6, 3, 64), (9, 5, 60)],             "One false seam will")
sing_bar(SEC_PC1[5], [(0, 3, 60), (3, 3, 62), (6, 6, 60)],                         "crack the bell")
sing_bar(SEC_PC1[6], [(0, 4, 62), (4, 4, 60), (8, 4, 57), (12, 4, 62)],            "Brace the i-ron")
sing_bar(SEC_PC1[7], [(0, 4, 64), (4, 4, 64)],                                     "hold well")

# Chorus 1 (bars 33-40)
sing_bar(SEC_CH1[0], [(0, 4, 64), (4, 2, 62), (6, 2, 59), (8, 6, 64)],             "Pour the bronze now")
sing_bar(SEC_CH1[1], [(0, 4, 65), (4, 2, 62), (6, 2, 60), (8, 6, 57)],             "wake the night sky")
sing_bar(SEC_CH1[2], [(0, 4, 62), (4, 2, 59), (6, 2, 62), (8, 6, 64)],             "Let the great bell")
sing_bar(SEC_CH1[3], [(0, 4, 60), (4, 4, 57), (8, 6, 60)],                         "find its voice")
sing_bar(SEC_CH1[4], [(0, 4, 65), (4, 2, 62), (6, 2, 60), (8, 6, 62)],             "Flame and ham-mer")
sing_bar(SEC_CH1[5], [(0, 4, 62), (4, 2, 60), (6, 2, 57), (8, 6, 57)],             "shape the cold earth")
sing_bar(SEC_CH1[6], [(0, 4, 62), (4, 2, 64), (6, 2, 62), (8, 6, 59)],             "Ring a-cross the")
sing_bar(SEC_CH1[7], [(0, 6, 64), (8, 6, 59)],                                     "ice Ghent")

# Verse 2 (bars 41-56): the hairline crack!
sing_bar(SEC_V2[0],  [(0, 2, 59), (2, 2, 59), (4, 2, 57), (6, 2, 55), (8, 4, 59)], "Sud-den hiss a-long")
sing_bar(SEC_V2[1],  [(0, 2, 60), (2, 2, 57), (4, 4, 53)],                         "the clay seam")
sing_bar(SEC_V2[2],  [(0, 2, 59), (2, 2, 62), (4, 2, 59), (6, 2, 57), (8, 4, 55)], "White-hot line be-gins")
sing_bar(SEC_V2[3],  [(0, 2, 57), (2, 2, 55), (4, 4, 53)],                         "to bleed out")
sing_bar(SEC_V2[4],  [(0, 2, 57), (2, 2, 60), (4, 2, 64), (6, 2, 62), (8, 4, 60)], "Young boy grabs oak and")
sing_bar(SEC_V2[5],  [(0, 2, 59), (2, 2, 62), (4, 4, 55)],                         "hea-vy bands")
sing_bar(SEC_V2[6],  [(0, 2, 60), (2, 2, 57), (4, 2, 55), (6, 2, 53), (8, 4, 57)], "Dri-ving wed-ges with")
sing_bar(SEC_V2[7],  [(0, 2, 57), (2, 2, 55), (4, 4, 52)],                         "bare burnt hands")
sing_bar(SEC_V2[8],  [(0, 2, 59), (2, 2, 62), (4, 2, 59), (6, 2, 57), (8, 4, 59)], "Sweat turns steam up-on")
sing_bar(SEC_V2[9],  [(0, 2, 60), (2, 2, 57), (4, 4, 53)],                         "their pale face")
sing_bar(SEC_V2[10], [(0, 2, 59), (2, 2, 57), (4, 2, 55), (6, 2, 57), (8, 4, 59)], "Not one step back from")
sing_bar(SEC_V2[11], [(0, 2, 57), (2, 2, 55), (4, 4, 53)],                         "the hot glare")
sing_bar(SEC_V2[12], [(0, 2, 57), (2, 2, 60), (4, 2, 64), (6, 2, 62), (8, 4, 60)], "I-ron hoops bite and")
sing_bar(SEC_V2[13], [(0, 2, 59), (2, 2, 62), (4, 4, 55)],                         "seal the mold")
sing_bar(SEC_V2[14], [(0, 2, 60), (2, 2, 57), (4, 2, 55), (6, 2, 53), (8, 4, 57)], "Hot bronze heart sets now")
sing_bar(SEC_V2[15], [(0, 2, 57), (2, 2, 55), (4, 4, 52)],                         "true right there")

# Pre-Chorus 2 (bars 57-60)
sing_bar(SEC_PC2[0], [(0, 3, 60), (3, 3, 62), (6, 3, 64), (9, 5, 60)],             "Hold the hoops through")
sing_bar(SEC_PC2[1], [(0, 3, 60), (3, 3, 62), (6, 6, 60)],                         "roar-ing heat")
sing_bar(SEC_PC2[2], [(0, 4, 62), (4, 4, 60), (8, 4, 57), (12, 4, 62)],            "Till the bronze beats")
sing_bar(SEC_PC2[3], [(0, 4, 64), (4, 4, 64)],                                     "com-plete")

# Chorus 2 (bars 61-68)
sing_bar(SEC_CH2[0], [(0, 4, 64), (4, 2, 62), (6, 2, 59), (8, 6, 64)],             "Pour the bronze now")
sing_bar(SEC_CH2[1], [(0, 4, 65), (4, 2, 62), (6, 2, 60), (8, 6, 57)],             "wake the night sky")
sing_bar(SEC_CH2[2], [(0, 4, 62), (4, 2, 59), (6, 2, 62), (8, 6, 64)],             "Let the great bell")
sing_bar(SEC_CH2[3], [(0, 4, 60), (4, 4, 57), (8, 6, 60)],                         "find its voice")
sing_bar(SEC_CH2[4], [(0, 4, 65), (4, 2, 62), (6, 2, 60), (8, 6, 62)],             "Fire and ham-mer")
sing_bar(SEC_CH2[5], [(0, 4, 62), (4, 2, 60), (6, 2, 57), (8, 6, 57)],             "shape the cold earth")
sing_bar(SEC_CH2[6], [(0, 4, 62), (4, 2, 64), (6, 2, 62), (8, 6, 59)],             "Ring a-cross the")
sing_bar(SEC_CH2[7], [(0, 6, 64), (8, 6, 59)],                                     "ice Ghent")

# Breakdown Slow Triplets (bars 81-84 q3, bars 85-87 h3)
sing_tup_bar(SEC_BRK[4],  [59, 62, 64, 62, 59, None], "Cool in dark-ness now")        # E5 q3 (5)
sing_tup_bar(SEC_BRK[5],  [60, 62, 65, 62, 60, None], "Break the clay a-way")        # F5 q3 (5)
sing_tup_bar(SEC_BRK[6],  [60, 64, 62, 60, 57, None], "Lift the shin-ing crown")     # Am q3 (5)
sing_tup_bar(SEC_BRK[7],  [59, 62, 64, 64, 59, None], "High to greet the day")       # E5 q3 (5)
sing_tup_bar(SEC_BRK[8],  [65, 62, 60],               "Strike the rim")              # F5 h3 (3)
sing_tup_bar(SEC_BRK[9],  [62, 60, 57],               "Clear and deep")              # Dm h3 (3)
sing_tup_bar(SEC_BRK[10], [62, 64, 67],               "Wake the town")               # G5 h3 (3)

# Climax Chorus (bars 89-96)
sing_bar(SEC_CLIMAX[0], [(0, 4, 64), (4, 2, 67), (6, 2, 64), (8, 6, 62)],          "Dawn breaks o-ver")
sing_bar(SEC_CLIMAX[1], [(0, 4, 65), (4, 2, 62), (6, 2, 60), (8, 6, 57)],          "fro-zen ca-nals")
sing_bar(SEC_CLIMAX[2], [(0, 4, 67), (4, 2, 64), (6, 2, 62), (8, 6, 59)],          "Hear the great bell")
sing_bar(SEC_CLIMAX[3], [(0, 4, 64), (4, 4, 60), (8, 6, 57)],                      "ring un-broke")
sing_bar(SEC_CLIMAX[4], [(0, 4, 65), (4, 2, 62), (6, 2, 60), (8, 6, 62)],          "Pie-ter smiles in")
sing_bar(SEC_CLIMAX[5], [(0, 4, 62), (4, 2, 60), (6, 2, 57), (8, 6, 57)],          "soot and win-ter")
sing_bar(SEC_CLIMAX[6], [(0, 4, 62), (4, 2, 64), (6, 2, 67), (8, 6, 64)],          "Bronze out-lives the")
sing_bar(SEC_CLIMAX[7], [(0, 6, 64), (8, 8, 67)],                                  "cold smoke")

# ---------------------------------------------------------------------------
# 6. DRUMS (Channel 9, isPercussionTrack=True)
# GM drum map: 36=kick, 38=snare, 37=sidestick, 42=chh, 46=ohh, 49=crash, 51=ride, 53=ride bell,
#              48=hi tom, 45=mid tom, 41=floor tom
# High variety: never repeat identical consecutive bars; distinct fills & ghost snares!
# ---------------------------------------------------------------------------
DRUM_MAP = {
    "k": (6, 36, 111),
    "K": (6, 36, 127),
    "s": (5, 38, 111),
    "g": (5, 38, 47),   # ghost snare
    "r": (5, 37, 79),   # side stick
    "h": (1, 42, 79),   # closed hi-hat
    "o": (1, 46, 95),   # open hi-hat
    "c": (1, 49, 111),  # crash
    "d": (1, 51, 95),   # ride
    "b": (1, 53, 95),   # ride bell
    "t": (2, 48, 111),  # hi tom
    "m": (3, 45, 111),  # mid tom
    "f": (4, 41, 111),  # floor tom
}

def add_drum_bar(bar_idx, rows):
    bar = BARS[bar_idx]
    L = bar["len"]
    by_slot = defaultdict(list)
    for row in rows:
        assert len(row) == L, f"Drum row len {len(row)} != {L} in bar {bar_idx+1}"
        for i, ch in enumerate(row):
            if ch in DRUM_MAP:
                st, gm, vel = DRUM_MAP[ch]
                by_slot[i].append((st, gm, vel))
    for i, hits in sorted(by_slot.items()):
        # Ensure unique string numbers per simultaneous hit
        used_st = set()
        notes = []
        max_vel = 63
        for st, gm, vel in hits:
            while st in used_st:
                st += 1
            used_st.add(st)
            notes.append((st, gm, "normal"))
            max_vel = max(max_vel, vel)
        ev(drum_ev, bar["start"] + i, 1, max_vel, notes, no_tie=True)

# Intro bars 1-3: silent (guitar & organ set the foundry mood); bar 4: tom pickup into bar 5
add_drum_bar(SEC_INTRO[3], [
    "........t-m-ff",
    "............k-",
])
# Intro bars 5-8 (7/8, 14 slots: groups 4+4+6)
add_drum_bar(SEC_INTRO[4], ["c-h-h-h-h-h-o-", "----s-----s---", "k--k---kk---k-"])
add_drum_bar(SEC_INTRO[5], ["h-h-h-h-h-o-h-", "----s--g--s---", "k-k----kk--k--"])
add_drum_bar(SEC_INTRO[6], ["c-h-h-h-h-h-h-", "----s-----s--g", "k--k--k-k---k-"])
add_drum_bar(SEC_INTRO[7], ["h-h-h-h-t-m-f-", "----s---s---s-", "k--k----k--k--"]) # fill 1

# Verse 1 (7/8, 16 bars): alternating groove variants with ghost snares & fills
v1_grooves = [
    ["c-h-h-h-h-h-h-", "----s--g--s---", "k--k----k--k--"],
    ["h-h-h-o-h-h-h-", "----s-----s-g-", "k-----k-k--k--"],
    ["h-h-h-h-h-o-h-", "----s--g--s---", "k--k----k---k-"],
    ["h-h-h-h-h-t-m-", "----s-----s-s-", "k--k--k-k-----"], # fill 2
    ["c-h-h-h-h-h-o-", "----s--g--s---", "k--k---kk---k-"],
    ["h-h-o-h-h-h-h-", "--g-s-----s--g", "k-----k-k--k--"],
    ["h-h-h-h-o-h-h-", "----s--g--s---", "k--k----k-k---"],
    ["h-h-h-h-t-m-ff", "----s---s-----", "k--k----k---k-"], # fill 3
]
for i, b in enumerate(SEC_V1):
    # Slightly tweak cycle 2 so no two cycles are identical either
    g = list(v1_grooves[i % 8])
    if i >= 8:
        g[0] = g[0].replace("h", "d", 4)
        if i == 15:
            g = ["c-h-h-t-t-m-ff", "----s---s---s-", "k--k----k--k--"] # fill 4 into PC1
    add_drum_bar(b, g)

# Pre-Chorus 1 (4/4, 8 bars): driving 4/4 pulse against 3v4 guitar polymeter!
pc1_drums = [
    ["c-d-d-d-d-d-d-d-", "----s--g----s---", "k--k--k---k---k-"],
    ["d-d-d-o-d-d-d-d-", "----s-----g-s--g", "k----k--k--k----"],
    ["c-d-d-d-d-d-o-d-", "----s--g----s---", "k--k---kk---k---"],
    ["d-d-d-d-d-t-m-f-", "----s-------s-s-", "k--k--k-k-------"], # fill 5
    ["c-d-d-d-d-d-d-o-", "----s--g----s---", "k--k--k---k--k--"],
    ["d-d-o-d-d-d-d-d-", "--g-s-------s--g", "k----k--k---k---"],
    ["c-d-d-d-c-d-c-d-", "----s---s-s-s-ss", "k-k-k-k-k-k-k-k-"], # build bar 31
    ["c---c-------t-m-", "------------s-s-", "K---K---------k-"], # bar 32 stop-time + pickup!
]
for b, g in zip(SEC_PC1, pc1_drums):
    add_drum_bar(b, g)

# Chorus 1 (4/4, 8 bars): metal gallop kicks & open hats
ch1_drums = [
    ["c-o-o-o-o-o-o-o-", "----s--g----s---", "k-kk----k-kk----"],
    ["o-o-o-o-c-o-o-o-", "----s-----g-s--g", "k--k--k-k---k-k-"],
    ["c-o-o-o-o-o-o-o-", "----s--g----s---", "k-kk---kk-kk----"],
    ["o-o-o-o-o-t-m-ff", "----s-------s---", "k--k--k-k-----k-"], # fill 6
    ["c-o-o-o-o-o-o-o-", "----s--g----s---", "k-kk----k--k-k--"],
    ["o-o-o-c-o-o-o-o-", "--g-s-------s--g", "k--k-k--k-kk----"],
    ["c-o-o-o-c-o-o-o-", "----s--g----s---", "k-kk--k-k-kk--k-"],
    ["c---c---o-t-m-ff", "----s---s---s---", "K---K---k-----k-"], # fill 7
]
for b, g in zip(SEC_CH1, ch1_drums):
    add_drum_bar(b, g)

# Verse 2 (7/8, 16 bars): ride bell & syncopated ghost snares
v2_grooves = [
    ["c-b-d-b-d-b-d-", "----s--g--s---", "k--k----k-k---"],
    ["d-b-d-o-d-b-d-", "--g-s-----s--g", "k----k--k--k--"],
    ["d-b-d-b-d-o-d-", "----s--g--s---", "k--k---kk---k-"],
    ["d-b-d-b-t-m-f-", "----s-----s-s-", "k--k----k-----"], # fill 8
    ["c-b-d-b-d-b-o-", "----s--g--s---", "k-k----kk--k--"],
    ["d-b-o-b-d-b-d-", "----s---g-s--g", "k----k--k---k-"],
    ["d-b-d-b-o-b-d-", "--g-s-----s---", "k--k----k-k---"],
    ["d-b-d-t-t-m-ff", "----s---s-----", "k--k----k---k-"], # fill 9
]
for i, b in enumerate(SEC_V2):
    g = list(v2_grooves[i % 8])
    if i >= 8:
        g[0] = g[0].replace("d", "h", 3)
        if i == 15:
            g = ["c-h-h-t-m-m-ff", "----s---s---s-", "k--k----k--k--"] # fill 10
    add_drum_bar(b, g)

# Pre-Chorus 2 (4/4, 4 bars)
for b, g in zip(SEC_PC2, [
    ["c-d-d-d-d-d-d-o-", "----s--g----s---", "k--k--k---k--k--"],
    ["d-d-o-d-d-d-d-d-", "--g-s-----g-s---", "k-kk----k--k----"],
    ["c-d-d-d-c-d-c-d-", "----s---s-s-s-ss", "k-k-k-k-k-k-k-k-"],
    ["c---c-------t-m-", "------------s-s-", "K---K---------k-"],
]):
    add_drum_bar(b, g)

# Chorus 2 (4/4, 8 bars): double-kick metal drive
for b, g in zip(SEC_CH2, [
    ["c-o-o-o-o-o-o-o-", "----s--g----s---", "k-kk-k--k-kk----"],
    ["o-o-c-o-o-o-o-o-", "----s-----g-s--g", "k--k--k-k-kk-k--"],
    ["c-o-o-o-o-o-c-o-", "--g-s-------s---", "k-kk---kk-kk----"],
    ["o-o-o-o-t-t-m-ff", "----s-------s---", "k--k--k-k-----k-"], # fill 11
    ["c-o-o-o-o-o-o-o-", "----s--g----s--g", "k-kk-k--k--k-k--"],
    ["o-o-o-c-o-o-o-o-", "----s---g---s---", "k--k-k--k-kk-k--"],
    ["c-o-o-o-c-o-o-o-", "----s--g----s---", "k-kk--k-k-kk--k-"],
    ["c---c---c---t-ff", "----s-------s---", "K---K---K-----k-"], # fill 12 into Trade
]):
    add_drum_bar(b, g)

# Trade (4/4, 8 bars): pocket hi-hat groove under bass spotlight (odd), crashing accents under guitar (even)
for b, g in zip(SEC_TRADE, [
    ["h-h-h-h-h-h-h-o-", "----s--g----s--g", "k--k----k--k----"],
    ["c-o-o-o-c-o-o-o-", "----s-------s---", "k-kk--k-k-kk----"],
    ["h-h-o-h-h-h-h-h-", "--g-s-----g-s---", "k----k--k--k-k--"],
    ["c-o-o-c-o-o-t-m-", "----s-------s-s-", "k-kk----k-kk----"],
    ["h-h-h-h-o-h-h-h-", "----s--g----s--g", "k--k----k---k---"],
    ["c-o-o-o-c-o-o-o-", "----s--g----s---", "k-kk--k-k--k-k--"],
    ["h-o-h-h-h-h-o-h-", "--g-s-----g-s---", "k----k--k--k----"],
    ["c-o-c-o-t-t-m-ff", "----s---s---s---", "k-kk-kk-k-----k-"], # fill 13 into Breakdown
]):
    add_drum_bar(b, g)

# Breakdown:
# Bars 77-80: sparse ominous half-time (snare on beat 3 = slot 8!)
for b, g in zip(SEC_BRK[:4], [
    ["c---b---b---b---", "--------s-------", "K---------k-----"],
    ["b---b---b---b---", "----g---s-----g-", "k-----k---------"],
    ["c---b---b---b---", "--------s---g---", "K---------k---k-"],
    ["b---b---b-t-m-f-", "--------s-------", "k-----k-------k-"],
]):
    add_drum_bar(b, g)

# Bars 81-84 (q3): Quarter-note triplets (6 beats per bar, half-time snare on triplet beat 4 = beat 3!)
drum_tup[SEC_BRK[4]] = [
    dict(vel=111, notes=[(1, 49, "normal"), (6, 36, "normal")]),
    dict(vel=95,  notes=[(1, 51, "normal"), (6, 36, "normal")]),
    dict(vel=95,  notes=[(1, 51, "normal")]),
    dict(vel=111, notes=[(1, 51, "normal"), (5, 38, "normal")]),
    dict(vel=95,  notes=[(1, 51, "normal"), (6, 36, "normal")]),
    dict(vel=79,  notes=[(1, 51, "normal")]),
]
drum_tup[SEC_BRK[5]] = [
    dict(vel=111, notes=[(1, 51, "normal"), (6, 36, "normal")]),
    dict(vel=79,  notes=[(1, 51, "normal")]),
    dict(vel=95,  notes=[(1, 51, "normal"), (6, 36, "normal")]),
    dict(vel=111, notes=[(1, 51, "normal"), (5, 38, "normal")]),
    dict(vel=95,  notes=[(1, 51, "normal"), (6, 36, "normal")]),
    dict(vel=95,  notes=[(1, 51, "normal"), (4, 41, "normal")]),
]
drum_tup[SEC_BRK[6]] = [
    dict(vel=111, notes=[(1, 49, "normal"), (6, 36, "normal")]),
    dict(vel=95,  notes=[(1, 51, "normal"), (6, 36, "normal")]),
    dict(vel=95,  notes=[(1, 51, "normal"), (6, 36, "normal")]),
    dict(vel=111, notes=[(1, 51, "normal"), (5, 38, "normal")]),
    dict(vel=79,  notes=[(1, 51, "normal")]),
    dict(vel=95,  notes=[(1, 51, "normal"), (6, 36, "normal")]),
]
# Bar 84: quarter-note-triplet tom-fill swell!
drum_tup[SEC_BRK[7]] = [
    dict(vel=111, notes=[(1, 49, "normal"), (6, 36, "normal")]),
    dict(vel=95,  notes=[(2, 48, "normal")]),
    dict(vel=111, notes=[(2, 48, "normal"), (6, 36, "normal")]),
    dict(vel=111, notes=[(3, 45, "normal"), (5, 38, "normal")]),
    dict(vel=111, notes=[(4, 41, "normal"), (6, 36, "normal")]),
    dict(vel=111, notes=[(4, 41, "normal"), (5, 38, "normal")]),
]

# Bars 85-87 (h3): Half-note triplets (3 crushing hits per bar!)
drum_tup[SEC_BRK[8]] = [
    dict(vel=127, notes=[(1, 49, "normal"), (6, 36, "normal")]),
    dict(vel=111, notes=[(1, 49, "normal"), (5, 38, "normal"), (6, 36, "normal")]),
    dict(vel=127, notes=[(1, 49, "normal"), (6, 36, "normal")]),
]
drum_tup[SEC_BRK[9]] = [
    dict(vel=127, notes=[(1, 49, "normal"), (6, 36, "normal")]),
    dict(vel=111, notes=[(1, 53, "normal"), (5, 38, "normal"), (6, 36, "normal")]),
    dict(vel=127, notes=[(1, 49, "normal"), (4, 41, "normal"), (6, 36, "normal")]),
]
drum_tup[SEC_BRK[10]] = [
    dict(vel=127, notes=[(1, 49, "normal"), (6, 36, "normal")]),
    dict(vel=127, notes=[(1, 49, "normal"), (5, 38, "normal"), (6, 36, "normal")]),
    dict(vel=127, notes=[(1, 49, "normal"), (5, 38, "normal"), (4, 41, "normal")]),
]
# Bar 88: stop-time punch + dramatic tom pickup into Climax Chorus
add_drum_bar(SEC_BRK[11], [
    "c---c-----t-m-ff",
    "----------s-s-s-",
    "K---K---------k-",
])

# Climax Chorus (4/4, 8 bars): full-throttle double-tresillo / metal anthem
for b, g in zip(SEC_CLIMAX, [
    ["c-o-c-o-c-o-c-o-", "----s--g----s---", "k--k--k--k--k-k-"],
    ["o-o-o-c-o-o-o-o-", "----s-----g-s--g", "k-kk-k--k-kk----"],
    ["c-o-c-o-c-o-c-o-", "--g-s-------s---", "k--k--k--k--k---"],
    ["o-o-o-o-t-m-m-ff", "----s-------s-s-", "k-kk--k-k-----k-"],
    ["c-o-c-o-c-o-c-o-", "----s--g----s--g", "k--k--k--k--k-k-"],
    ["o-o-c-o-o-o-o-o-", "----s---g---s---", "k-kk-k--k-kk-k--"],
    ["c-o-c-o-c-o-c-o-", "----s--g----s---", "k--k--k--k--k-k-"],
    ["c---c---c---c---", "----s---s---s-s-", "K-k-K-k-K-k-K-k-"],
]):
    add_drum_bar(b, g)

# Outro (7/8, 8 bars): strips back to floor tom & ride bell
for b, g in zip(SEC_OUTRO, [
    ["c-h-h-h-h-h-o-", "----s--g--s---", "k--k---kk---k-"],
    ["h-h-h-o-h-h-h-", "----s-----s--g", "k-k----kk--k--"],
    ["c-h-h-h-h-h-h-", "--g-s-----s---", "k--k--k-k---k-"],
    ["h-h-h-h-t-m-f-", "----s---s-----", "k--k----k--k--"],
    ["b---b---b-----", "----r-----r---", "k-------k-----"],
    ["b-------b-----", "----------r---", "k-------------"],
    ["b-------------", "--------------", "f-------------"],
    ["c-------------", "--------------", "K-------------"],
]):
    add_drum_bar(b, g)

# ---------------------------------------------------------------------------
# Rendering Engine (group-aware for 7/8 & 4/4, plus q3/h3 tuplet bars!)
# ---------------------------------------------------------------------------
DUR = {16: (1, False), 8: (2, False), 6: (4, True), 4: (4, False), 3: (8, True), 2: (8, False), 1: (16, False)}

def chunks(bar, s, n):
    out, G = [], bar["groups"]
    while n > 0:
        acc = 0
        for gi, g in enumerate(G):
            if s < acc + g:
                break
            acc += g
        pos = s - acc
        if pos == 0:
            if bar["len"] == 16 and s == 0 and n >= 16:
                c = 16
            elif g == 4 and s % 8 == 0 and n >= 8 and gi + 1 < len(G) and G[gi + 1] == 4:
                c = 8
            elif n >= g:
                c = g
            elif n >= 4:
                c = 4
            elif n == 3:
                c = 3
            else:
                c = min(n, 2)
        elif pos % 2 == 0:
            c = 4 if (n >= 4 and g - pos >= 4) else (2 if n >= 2 else 1)
        else:
            c = 1
        out.append(c)
        s += c
        n -= c
    return out

def add_beats(voice, bar, o, n, e=None, cont=False):
    for k, c in enumerate(chunks(bar, o, n)):
        val, dot = DUR[c]
        beat = Beat(voice, duration=Duration(value=val, isDotted=dot))
        if e is None or (e.get("no_tie") and k > 0):
            beat.status = BeatStatus.rest
        else:
            beat.status = BeatStatus.normal
            tied = k > 0 or cont
            if k == 0 and not cont and e.get("text"):
                beat.text = e["text"]
            for st, fr, typ in e["notes"]:
                nt = Note(
                    beat, value=fr, velocity=e["vel"], string=st,
                    type=NoteType.tie if tied else (NoteType.dead if typ == "dead" else NoteType.normal),
                )
                nt.effect.letRing = bool(e.get("ring"))
                nt.effect.palmMute = bool(e.get("palm"))
                nt.effect.staccato = bool(e.get("stacc")) and not tied
                nt.effect.hammer = bool(e.get("hammer")) and not tied
                nt.effect.accentuatedNote = bool(e.get("accent")) and not tied
                beat.notes.append(nt)
        voice.beats.append(beat)

def add_tuplet_bar(voice, mode, specs):
    if mode == "q3":
        expected, dval = 6, 4
    elif mode == "h3":
        expected, dval = 3, 2
    else:
        raise ValueError(mode)
    if specs is None:
        specs = [None] * expected
    assert len(specs) == expected, f"Expected {expected} specs for {mode}, got {len(specs)}"
    for sp in specs:
        beat = Beat(voice, duration=Duration(value=dval, tuplet=Tuplet(enters=3, times=2)))
        if sp is None:
            beat.status = BeatStatus.rest
        else:
            beat.status = BeatStatus.normal
            if sp.get("text"):
                beat.text = sp["text"]
            for st, fr, typ in sp["notes"]:
                nt = Note(
                    beat, value=fr, velocity=sp["vel"], string=st,
                    type=NoteType.dead if typ == "dead" else NoteType.normal,
                )
                nt.effect.letRing = bool(sp.get("ring"))
                nt.effect.palmMute = bool(sp.get("palm"))
                nt.effect.accentuatedNote = bool(sp.get("accent"))
                beat.notes.append(nt)
        voice.beats.append(beat)

def render_track(song, track, events, tup_map):
    events = sorted(events, key=lambda e: e["start"])
    starts = [b["start"] for b in BARS]
    per = [[] for _ in BARS]
    for i, e in enumerate(events):
        if i + 1 < len(events):
            e["length"] = min(e["length"], events[i + 1]["start"] - e["start"])
        assert e["length"] > 0, f"Zero-length or colliding event in {track.name}: {e}"
        s, n, cont = e["start"], e["length"], False
        while n > 0 and s < cursor:
            b = bisect.bisect_right(starts, s) - 1
            o = s - starts[b]
            m = min(n, BARS[b]["len"] - o)
            per[b].append((o, m, e, cont))
            s += m
            n -= m
            cont = True
            if e.get("no_tie"):
                break
    for b, bar in enumerate(BARS):
        meas = Measure(track, song.measureHeaders[b])
        v = meas.voices[0]
        if bar["tuplet_mode"] is not None:
            assert not per[b], f"Non-tuplet event in tuplet bar {b+1} of {track.name}"
            add_tuplet_bar(v, bar["tuplet_mode"], tup_map.get(b))
        else:
            cur = 0
            for o, n, e, cont in per[b]:
                if o > cur:
                    add_beats(v, bar, cur, o - cur)
                add_beats(v, bar, o, n, e, cont)
                cur = o + n
            if cur < bar["len"]:
                add_beats(v, bar, cur, bar["len"] - cur)
        track.measures.append(meas)

# ---------------------------------------------------------------------------
# Assemble Song & Write .gp5
# ---------------------------------------------------------------------------
song = Song()
song.title = "The Bell-Caster of Ghent"
song.artist = "Original Composition for Mario"
song.tempo = 130
song.measureHeaders = []

tick = 960
for i, bar in enumerate(BARS):
    h = MeasureHeader(number=i + 1, start=tick)
    h.timeSignature = TimeSignature(
        numerator=bar["ts"][0],
        denominator=Duration(value=bar["ts"][1]),
    )
    if bar["marker"]:
        h.marker = Marker(title=bar["marker"])
    song.measureHeaders.append(h)
    tick += bar["len"] * 240

def make_track(num, name, tuning, ch, inst, is_perc=False):
    t = Track(song, number=num, name=name, isPercussionTrack=is_perc)
    t.strings = [GuitarString(i + 1, p) for i, p in enumerate(tuning)]
    t.channel = MidiChannel(channel=ch, effectChannel=ch, instrument=inst)
    t.measures = []
    return t

song.tracks = [
    make_track(1, "Rhythm Guitar (Distortion)", STD_GTR,  0, 30),
    make_track(2, "Lead Guitar (Overdrive)",    STD_GTR,  1, 29),
    make_track(3, "Cathedral Organ & Bells",    STD_GTR,  2, 19),
    make_track(4, "Picked Bass",                STD_BASS, 3, 34),
    make_track(5, "Voice (Lyrics)",             STD_GTR,  4, 53),
    make_track(6, "Drums",                      STD_GTR,  9, 0, is_perc=True),
]

render_track(song, song.tracks[0], rhythm_ev, rhythm_tup)
render_track(song, song.tracks[1], lead_ev,   lead_tup)
render_track(song, song.tracks[2], organ_ev,  organ_tup)
render_track(song, song.tracks[3], bass_ev,   bass_tup)
render_track(song, song.tracks[4], voice_ev,  voice_tup)
render_track(song, song.tracks[5], drum_ev,   drum_tup)

# Attach lyrics to Voice track (track 5)
lyr = Lyrics(trackChoice=5)
lyr.lines[0] = LyricLine(startingMeasure=1, lyrics=" ".join(lyric_tokens))
song.lyrics = lyr

os.makedirs(OUT_DIR, exist_ok=True)
gp.write(song, OUT_FILE)
print(f"Wrote: {OUT_FILE}")

# ---------------------------------------------------------------------------
# FULL READ-BACK VERIFICATION SUITE (gp.parse)
# ---------------------------------------------------------------------------
s = gp.parse(OUT_FILE)
print("\n=== READ-BACK VERIFICATION ===")
print(f"Title: {s.title} | Tempo: {s.tempo} BPM | Bars: {len(s.measureHeaders)} | Tracks: {len(s.tracks)}")

# 1. Bar durations & total length
total_ticks = 0
ts_counts = defaultdict(int)
for m_idx, mh in enumerate(s.measureHeaders):
    expected_ticks = mh.timeSignature.numerator * (3840 // mh.timeSignature.denominator.value)
    total_ticks += expected_ticks
    ts_counts[f"{mh.timeSignature.numerator}/{mh.timeSignature.denominator.value}"] += 1
    for tr in s.tracks:
        dur_sum = sum(b.duration.time for b in tr.measures[m_idx].voices[0].beats)
        assert dur_sum == expected_ticks, (
            f"Bar {m_idx+1} track {tr.name}: sum {dur_sum} != {expected_ticks}"
        )

dur_sec = (total_ticks / 960.0) * (60.0 / s.tempo)
print(f"Bar sums: PASS (all {len(s.measureHeaders)} bars x {len(s.tracks)} tracks exact)")
print(f"Metres: {dict(ts_counts)} | Duration: {int(dur_sec//60)}:{dur_sec%60:04.1f} ({dur_sec:.1f} s)")
assert 170 <= dur_sec <= 195, f"Duration {dur_sec} outside 2:50..3:15!"

# 2. Section markers
markers = [(i + 1, mh.marker.title) for i, mh in enumerate(s.measureHeaders) if mh.marker]
print("Markers:", " | ".join(f"{b} {t}" for b, t in markers))

# 3. Extract active note spans per pitched track, check scale, collisions, frets, stretches, jumps
spans = defaultdict(list)  # track_idx -> list of (start_tick, end_tick, midi, bar_num, is_on_beat)
out_of_scale = []
collisions = 0
max_stretch = 0
max_fast_jump = 0

for ti, tr in enumerate(s.tracks):
    if tr.isPercussionTrack:
        continue
    tun = {gs.number: gs.value for gs in tr.strings}
    offset = tr.offset or 0
    frets_used = []
    prev_single = None  # (string, fret, end_tick)
    bar_start_tick = 0
    for m_idx, meas in enumerate(tr.measures):
        t = bar_start_tick
        for beat in meas.voices[0].beats:
            d = beat.duration.time
            if beat.status == BeatStatus.normal and beat.notes:
                seen_strings = set()
                beat_frets = []
                for nt in beat.notes:
                    if nt.string in seen_strings:
                        collisions += 1
                    seen_strings.add(nt.string)
                    if nt.type == NoteType.dead:
                        continue
                    frets_used.append(nt.value)
                    if nt.value > 0:
                        beat_frets.append(nt.value)
                    midi = tun[nt.string] + nt.value + offset
                    if (midi % 12) not in SCALE_PCS:
                        out_of_scale.append((tr.name, m_idx + 1, midi))
                    if nt.type == NoteType.tie and spans[ti]:
                        # extend previous span with same midi
                        for idx_sp in range(len(spans[ti]) - 1, -1, -1):
                            if spans[ti][idx_sp][2] == midi and spans[ti][idx_sp][1] == t:
                                sp = spans[ti][idx_sp]
                                spans[ti][idx_sp] = (sp[0], t + d, sp[2], sp[3], sp[4])
                                break
                    else:
                        bar_rel = t - bar_start_tick; on_beat = bar_rel in ({0, 960, 1920} if BARS[m_idx]["meter"] == "7/8" else {0, 960, 1920, 2880})
                        spans[ti].append((t, t + d, midi, m_idx + 1, on_beat))
                if len(beat_frets) >= 2:
                    st_span = max(beat_frets) - min(beat_frets)
                    max_stretch = max(max_stretch, st_span)
                if len(beat.notes) == 1 and beat.notes[0].type == NoteType.normal:
                    nt0 = beat.notes[0]
                    if prev_single and prev_single[0] == nt0.string and (t - prev_single[2]) <= 240:
                        if nt0.value > 0 and prev_single[1] > 0:
                            max_fast_jump = max(max_fast_jump, abs(nt0.value - prev_single[1]))
                    prev_single = (nt0.string, nt0.value, t + d)
                else:
                    prev_single = None
            t += d
        bar_start_tick = t
    print(f"Track {ti+1} ({tr.name}): frets {min(frets_used)}..{max(frets_used)}, notes={len(spans[ti])}")

assert len(out_of_scale) == 0, f"Out of scale notes: {out_of_scale[:10]}"
assert collisions == 0, f"Same-string collisions: {collisions}"
print(f"Scale check: PASS (0 outside E Phrygian) | Collisions: 0 | Max chord stretch: {max_stretch} | Max fast same-string jump: {max_fast_jump}")

# 4. Lyrics check
voice_tr = s.tracks[4]
sung_notes = 0
for meas in voice_tr.measures:
    for beat in meas.voices[0].beats:
        if beat.status == BeatStatus.normal and beat.notes:
            if any(nt.type == NoteType.normal for nt in beat.notes):
                sung_notes += 1
parsed_syls = split_syllables(s.lyrics.lines[0].lyrics)
print(f"Lyrics: {len(parsed_syls)} syllables vs {sung_notes} sung notes")
assert len(parsed_syls) == sung_notes, f"Lyrics mismatch: {len(parsed_syls)} != {sung_notes}"

# 5. Semitone / maj7 rub check (close AND compound) across all pitched track pairs
rubs = []
pitched_ids = [0, 1, 2, 3, 4]
for i in range(len(pitched_ids)):
    for j in range(i + 1, len(pitched_ids)):
        t1, t2 = pitched_ids[i], pitched_ids[j]
        for s1, e1, m1, b1, _ in spans[t1]:
            for s2, e2, m2, b2, _ in spans[t2]:
                if s1 < e2 and s2 < e1:
                    diff = abs(m1 - m2) % 12
                    if diff in (1, 11):
                        rubs.append((s.tracks[t1].name, s.tracks[t2].name, b1, m1, m2))
print(f"Semitone/maj7 rubs (close & compound): {len(rubs)}")
if rubs:
    print("First 10 rubs:", rubs[:10])
assert len(rubs) == 0, f"Found {len(rubs)} semitone/maj7 rubs!"

# 6. Bass separation check (>= 5 semitones below every overlapping pitched note)
bass_viols = []
min_bass_gap = 999
for s_b, e_b, m_b, bar_b, _ in spans[3]:
    for other_t in (0, 1, 2, 4):
        for s_o, e_o, m_o, bar_o, _ in spans[other_t]:
            if s_b < e_o and s_o < e_b:
                gap = m_o - m_b
                min_bass_gap = min(min_bass_gap, gap)
                if gap < 5:
                    bass_viols.append((bar_b, s.tracks[other_t].name, m_b, m_o, gap))
print(f"Bass separation check: {len(bass_viols)} violations (min gap = {min_bass_gap} semitones)")
if bass_viols:
    print("First 10 bass violations:", bass_viols[:10])
assert len(bass_viols) == 0, f"Found {len(bass_viols)} bass separation violations!"

# 7. Bass on-beat root/5th & off-beat stepwise check
bass_onbeat_bad = 0
bass_passing_bad = 0
bass_passing_count = 0
bass_spans = sorted(spans[3], key=lambda x: x[0])
for idx_b, (sb, eb, mb, bar_num, on_beat) in enumerate(bass_spans):
    ch = BARS[bar_num - 1]["chord"]
    rf = {CHORD_INFO[ch]["root"], CHORD_INFO[ch]["fifth"]}
    if on_beat:
        if (mb % 12) not in rf:
            bass_onbeat_bad += 1
    else:
        if (mb % 12) not in rf:
            bass_passing_count += 1
            if idx_b + 1 < len(bass_spans):
                nxt_m = bass_spans[idx_b + 1][2]
                if not (1 <= abs(nxt_m - mb) <= 2):
                    bass_passing_bad += 1
print(f"Bass musicality: on-beat non-R/5={bass_onbeat_bad}, off-beat passing={bass_passing_count} (non-stepwise={bass_passing_bad})")
assert bass_onbeat_bad == 0 and bass_passing_bad == 0

# 8. Polymeter & Slow Triplets verification
pc1_attacks = []
t_cur = 0
for m_idx, meas in enumerate(s.tracks[0].measures):
    t = t_cur
    for beat in meas.voices[0].beats:
        if SEC_PC1[0] <= m_idx <= SEC_PC1[5] and beat.status == BeatStatus.normal:
            if any(nt.type == NoteType.normal for nt in beat.notes):
                pc1_attacks.append(round((t - BARS[SEC_PC1[0]]["start"] * 240) / 240))
        t += beat.duration.time
    t_cur = t
pc1_gaps = [pc1_attacks[i+1] - pc1_attacks[i] for i in range(len(pc1_attacks)-1)]
print(f"Pre-Chorus 1 3v4 polymeter: {len(pc1_attacks)} attacks, unique gaps={set(pc1_gaps)}")
assert set(pc1_gaps) == {3}

q3_ok = all(
    len(s.tracks[0].measures[b].voices[0].beats) == 6
    and all(bt.duration.value == 4 and bt.duration.tuplet.enters == 3 for bt in s.tracks[0].measures[b].voices[0].beats)
    for b in SEC_BRK[4:8]
)
h3_ok = all(
    len(s.tracks[0].measures[b].voices[0].beats) == 3
    and all(bt.duration.value == 2 and bt.duration.tuplet.enters == 3 for bt in s.tracks[0].measures[b].voices[0].beats)
    for b in SEC_BRK[8:11]
)
print(f"Slow Triplets: q3 bars 81-84={q3_ok}, h3 bars 85-87={h3_ok}")
assert q3_ok and h3_ok

# 9. Drum variety metrics
drum_sigs = []
ghost_snares = 0
fill_bars = 0
distinct_fills = set()
for m_idx, meas in enumerate(s.tracks[5].measures):
    sig = []
    has_tom = False
    for beat in meas.voices[0].beats:
        if beat.status == BeatStatus.normal:
            hits = tuple(sorted((nt.value, nt.velocity) for nt in beat.notes))
            for val, vel in hits:
                if val == 38 and vel <= 63:
                    ghost_snares += 1
                if val in (48, 45, 41):
                    has_tom = True
            sig.append((beat.duration.time, hits))
        else:
            sig.append((beat.duration.time, None))
    t_sig = tuple(sig)
    drum_sigs.append(t_sig)
    if has_tom:
        fill_bars += 1
        distinct_fills.add(t_sig)

longest_run = 1
cur_run = 1
for i in range(1, len(drum_sigs)):
    # ignore completely silent bars 1-3 for consecutive run
    if drum_sigs[i] == drum_sigs[i-1] and any(x[1] is not None for x in drum_sigs[i]):
        cur_run += 1
        longest_run = max(longest_run, cur_run)
    else:
        cur_run = 1
print(f"Drums: {len(set(drum_sigs))} distinct bars, longest identical run={longest_run}, {fill_bars} fill bars ({len(distinct_fills)} distinct), {ghost_snares} ghost snares")

# 10. Print sample bars of each track to verify actual musical content
print("\n=== SAMPLE BARS (READ-BACK) ===")
for ti, tr in enumerate(s.tracks):
    sample_bars = [1, 5, 9, 25, 33, 69, 81, 85, 97]
    parts = []
    for bnum in sample_bars:
        meas = tr.measures[bnum - 1]
        bts = []
        for bt in meas.voices[0].beats:
            if bt.status == BeatStatus.normal and bt.notes:
                ns = ",".join(f"s{n.string}f{n.value}" + ("x" if n.type == NoteType.dead else ("~" if n.type == NoteType.tie else "")) for n in bt.notes)
                bts.append(f"[{ns}]")
            else:
                bts.append(".")
        parts.append(f"b{bnum}:{' '.join(bts[:6])}")
    print(f"T{ti+1} {tr.name[:16]:16s} | " + " | ".join(parts[:5]))

print("\nALL CHECKS PASSED!")
