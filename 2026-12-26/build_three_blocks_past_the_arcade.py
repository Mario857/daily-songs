#!/usr/bin/env python3
"""
Three Blocks Past the Arcade
Original Jazz-Funk / Boom-Bap Storytelling Rap Groove in F Dorian (98 BPM, 4/4, 74 bars, 3:01.2)
Built from scratch with pyguitarpro, including full read-back verification.
"""
import os
import bisect
import guitarpro as gp
from guitarpro.models import (
    Song, MeasureHeader, TimeSignature, Duration, Marker, Track, GuitarString,
    MidiChannel, Measure, Beat, BeatStatus, Note, NoteType, Tuplet, Lyrics, LyricLine
)

# ---------------------------------------------------------------------------
# 1. Song Constants & Theory (F Dorian: F G Ab Bb C D Eb)
# ---------------------------------------------------------------------------
TITLE = "Three Blocks Past the Arcade"
ARTIST = "Mario Lucki / Grok Bot"
TEMPO = 98
OUT_DIR = "/workspace/songs/2026-12-26"
GP5_PATH = os.path.join(OUT_DIR, "01_Three_Blocks_Past_the_Arcade_funk-rap_F-dorian_standard.gp5")

F_DORIAN_PCS = {5, 7, 8, 10, 0, 2, 3}  # F, G, Ab, Bb, C, D, Eb
PC_NAMES = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]

# Standard guitar tuning (high to low: E4 B3 G3 D3 A2 E2) and 4-string bass (G2 D2 A1 E1)
GTR_TUNING = [64, 59, 55, 50, 45, 40]
BASS_TUNING = [43, 38, 33, 28]

# Chord definitions: root PC, fifth PC, safe melody PCs (zero G/Ab or D/Eb rubs)
CHORDS = {
    "Fm7":  {"root": 5,  "fifth": 0,  "safe": {5, 8, 10, 0, 3}},   # F Ab Bb C Eb
    "Bb9":  {"root": 10, "fifth": 5,  "safe": {5, 8, 10, 0, 2}},   # F Ab Bb C D (Dorian 6th!)
    "Ab6":  {"root": 8,  "fifth": 3,  "safe": {5, 8, 10, 0, 3}},   # F Ab Bb C Eb
    "Eb6":  {"root": 3,  "fifth": 10, "safe": {5, 7, 10, 0, 3}},   # F G Bb C Eb
    "Cm7":  {"root": 0,  "fifth": 7,  "safe": {5, 7, 10, 0, 3}},   # F G Bb C Eb
    "Gm7":  {"root": 7,  "fifth": 2,  "safe": {5, 7, 10, 0, 2}},   # F G Bb C D
}

# Clean Funk Guitar voicings (strings 1-4 only, frets 5-10, lowest note >= F3=53 so bass stays >= 4th below)
# Format: list of (string_1_to_6, fret)
# Verify every pitch:
# s1=64(E4), s2=59(B3), s3=55(G3), s4=50(D3)
GTR_VOICINGS = {
    # Fm7: s4f6=Ab3(56), s3f8=Eb4(63), s2f6=F4(65), s1f8=C5(72) -> {Ab, Eb, F, C}
    "Fm7":  [(4, 6), (3, 8), (2, 6), (1, 8)],
    # Bb9: s4f6=Ab3(56), s3f7=D4(62), s2f6=F4(65), s1f8=C5(72) -> {Ab, D, F, C} (rootless Bb9!)
    "Bb9":  [(4, 6), (3, 7), (2, 6), (1, 8)],
    # Ab6: s4f6=Ab3(56), s3f5=C4(60), s2f6=F4(65), s1f8=C5(72) -> {Ab, C, F, C}
    "Ab6":  [(4, 6), (3, 5), (2, 6), (1, 8)],
    # Eb6: s4f5=G3(55), s3f5=C4(60), s2f8=G4(67), s1f6=Bb4(70) -> {G, C, G, Bb} -- wait stretch 5..8 = 3 frets!
    # Better Eb6 with Eb included: s4f8=Bb3(58), s3f8=Eb4(63), s2f8=G4(67), s1f8=C5(72) -> {Bb, Eb, G, C} barre at 8!
    "Eb6":  [(4, 8), (3, 8), (2, 8), (1, 8)],
    # Cm7: s4f8=Bb3(58), s3f8=Eb4(63), s2f8=G4(67), s1f8=C5(72) -> {Bb, Eb, G, C} (same top notes, distinct from Eb6 via bass; or s4f5=G3, s3f5=C4, s2f4=Eb4, s1f6=Bb4 -> stretch 2!)
    "Cm7":  [(4, 5), (3, 5), (2, 4), (1, 6)],
    # Gm7: s4f5=G3(55), s3f7=D4(62), s2f6=F4(65), s1f6=Bb4(70) -> {G, D, F, Bb} (stretch 2!)
    "Gm7":  [(4, 5), (3, 7), (2, 6), (1, 6)],
}

# Rhodes voicings (warm mid-register on strings 1-4, lowest note >= F3=53)
RHODES_VOICINGS = {
    "Fm7":  [(4, 3), (3, 5), (2, 4), (1, 4)],  # F3(53), C4(60), Eb4(63), Ab4(68)
    "Bb9":  [(4, 6), (3, 7), (2, 6), (1, 6)],  # Ab3(56), D4(62), F4(65), Bb4(70)
    "Ab6":  [(4, 6), (3, 5), (2, 6), (1, 4)],  # Ab3(56), C4(60), F4(65), Ab4(68)
    "Eb6":  [(4, 5), (3, 5), (2, 4), (1, 6)],  # G3(55), C4(60), Eb4(63), Bb4(70)
    "Cm7":  [(4, 5), (3, 5), (2, 4), (1, 6)],  # G3(55), C4(60), Eb4(63), Bb4(70)
    "Gm7":  [(4, 5), (3, 7), (2, 6), (1, 6)],  # G3(55), D4(62), F4(65), Bb4(70)
}

# Bass roots & fifths in a tight singing register (E1=28..G2=43; keep roots F1=29..Eb2=39, max note <= Bb2=46)
# Bass strings: s4=28(E1), s3=33(A1), s2=38(D2), s1=43(G2)
# Check bass max <= F3(53) - 5 = 48 (C3)! So keeping bass <= 46 (Bb2) guarantees >= 7 semitones gap!
BASS_ROOT = {
    "Fm7": (4, 1),  # F1 (29)
    "Bb9": (3, 1),  # Bb1 (34)
    "Ab6": (4, 4),  # Ab1 (32)
    "Eb6": (2, 1),  # Eb2 (39)
    "Cm7": (3, 3),  # C2 (36)
    "Gm7": (4, 3),  # G1 (31)
}
BASS_FIFTH = {
    "Fm7": (3, 3),  # C2 (36)
    "Bb9": (2, 3),  # F2 (41)
    "Ab6": (2, 1),  # Eb2 (39)
    "Eb6": (3, 1),  # Bb1 (34)
    "Cm7": (2, 5),  # G2 (43)
    "Gm7": (2, 0),  # D2 (38)
}
BASS_OCT = {
    "Fm7": (2, 3),  # F2 (41)
    "Bb9": (1, 3),  # Bb2 (46)
    "Ab6": (1, 1),  # Ab2 (44)
    "Eb6": (2, 1),  # Eb2 (39) -- same as s3f6
    "Cm7": (1, 5),  # C3 (48) -- keep <= 46 for >= 5 semitones below F3(53); use (2,3)/(3,3) instead!
    "Gm7": (1, 0),  # G2 (43)
}

# Helper to map MIDI pitch to (string, fret) on standard guitar (preferring a target fret window)
def pitch_to_gtr(midi, min_fret=4, max_fret=15, pref_strings=(1, 2, 3, 4)):
    best = None
    for s in pref_strings:
        f = midi - GTR_TUNING[s - 1]
        if min_fret <= f <= max_fret:
            score = abs(f - (min_fret + max_fret) / 2) + s * 0.2
            if best is None or score < best[0]:
                best = (score, s, f)
    if best is None:
        for s in (1, 2, 3, 4, 5, 6):
            f = midi - GTR_TUNING[s - 1]
            if 0 <= f <= 17:
                return (s, f)
        raise ValueError(f"Pitch {midi} out of guitar range")
    return (best[1], best[2])

def pitch_to_bass(midi, min_fret=0, max_fret=8):
    best = None
    for s in (4, 3, 2, 1):
        f = midi - BASS_TUNING[s - 1]
        if min_fret <= f <= max_fret:
            score = f
            if best is None or score < best[0]:
                best = (score, s, f)
    if best is None:
        raise ValueError(f"Pitch {midi} out of bass range")
    return (best[1], best[2])

# ---------------------------------------------------------------------------
# 2. Song Form (74 bars, 4/4, 98 BPM -> 3:01.2)
# ---------------------------------------------------------------------------
BARS = []
cursor = 0

def add_section(name, chord_list, bar_type="grid"):
    global cursor
    start_bar = len(BARS)
    for i, ch in enumerate(chord_list):
        BARS.append({
            "idx": len(BARS),
            "start": cursor,
            "len": 16,
            "chord": ch,
            "marker": name if i == 0 else None,
            "section": name,
            "bar_type": bar_type,  # "grid", "q_triplet", "h_triplet"
        })
        cursor += 16
    return start_bar

SEC = {}
SEC["Intro"]      = add_section("Intro",      ["Fm7", "Bb9", "Fm7", "Bb9"])
SEC["Verse 1"]    = add_section("Verse 1",    ["Fm7", "Bb9", "Ab6", "Eb6", "Fm7", "Bb9", "Cm7", "Eb6"])
SEC["Pre-Chorus 1"] = add_section("Pre-Chorus 1 (3v4)", ["Ab6", "Eb6", "Gm7", "Cm7"])
SEC["Chorus 1"]   = add_section("Chorus 1",   ["Fm7", "Bb9", "Ab6", "Eb6", "Fm7", "Bb9", "Cm7", "Eb6"])
SEC["Verse 2"]    = add_section("Verse 2",    ["Fm7", "Bb9", "Ab6", "Eb6", "Fm7", "Bb9", "Cm7", "Eb6", "Fm7", "Bb9", "Ab6", "Gm7"])
SEC["Pre-Chorus 2"] = add_section("Pre-Chorus 2 (3v4)", ["Ab6", "Eb6", "Gm7", "Cm7"])
SEC["Chorus 2"]   = add_section("Chorus 2",   ["Fm7", "Bb9", "Ab6", "Eb6", "Fm7", "Bb9", "Cm7", "Eb6"])
SEC["Trade"]      = add_section("Bass vs Guitar Trade", ["Fm7", "Bb9", "Fm7", "Bb9", "Ab6", "Eb6", "Gm7", "Cm7"])
SEC["Bridge"]     = add_section("Bridge (Slow Triplets)", ["Ab6", "Eb6", "Fm7", "Bb9", "Ab6", "Cm7"])
# Mark bars 57-60 (0-indexed 56-59) as quarter-note triplets (3:2) and bars 61-62 (60-61) as half-note triplets (3:4)
for bi in range(SEC["Bridge"], SEC["Bridge"] + 4):
    BARS[bi]["bar_type"] = "q_triplet"
for bi in range(SEC["Bridge"] + 4, SEC["Bridge"] + 6):
    BARS[bi]["bar_type"] = "h_triplet"

SEC["Climax"]     = add_section("Climax Chorus", ["Fm7", "Bb9", "Ab6", "Eb6", "Fm7", "Bb9", "Cm7", "Eb6"])
SEC["Outro"]      = add_section("Outro",      ["Fm7", "Bb9", "Fm7", "Fm7"])

assert len(BARS) == 74, f"Expected 74 bars, got {len(BARS)}"

# ---------------------------------------------------------------------------
# 3. Event Storage & Triplet Bar Storage
# ---------------------------------------------------------------------------
# Standard 16th-grid events: dict(start, length, vel, notes=[(s, f, typ)], ...)
# Triplet bars (Bridge): dict[bar_idx] -> list of (dur_val, vel, notes, flags)
GTR_EV, RHODES_EV, LEAD_EV, BASS_EV, VOICE_EV, DRUM_EV = [], [], [], [], [], []
GTR_TRIP, RHODES_TRIP, LEAD_TRIP, BASS_TRIP, VOICE_TRIP, DRUM_TRIP = {}, {}, {}, {}, {}, {}

def dead_voicing(voicing):
    return [(s, f, "dead") for s, f in voicing]

def norm_voicing(voicing):
    return [(s, f, "normal") for s, f in voicing]

def top_voicing(voicing, n=3):
    # Highest n strings (smallest string numbers)
    vs = sorted(voicing, key=lambda x: x[0])[:n]
    return [(s, f, "normal") for s, f in vs]

# ---------------------------------------------------------------------------
# 4. Rhythm Guitar (Clean Electric Funk Chops + Three Loudness Levels + 3v4 + Double-Tresillo)
# ---------------------------------------------------------------------------
# Symbols:
#   X = accented full chord (vel 111, stacc=False or short)
#   A = accented staccato chop (vel 111, stacc=True)
#   m = medium top-3 strings (vel 79)
#   g = ghost/soft top-2 strings (vel 47)
#   c = dead-note percussive chuck (vel 63, no_tie=True)
#   - = sustain previous
#   . = rest
def add_gtr_pattern(bar_idx, pat, chord_label=True):
    bar = BARS[bar_idx]
    ch = bar["chord"]
    v_full = GTR_VOICINGS[ch]
    st0 = bar["start"]
    assert len(pat) == 16, f"Bad gtr pat len {len(pat)}"
    first_hit = True
    i = 0
    while i < 16:
        c = pat[i]
        if c in (".", "-"):
            i += 1
            continue
        # compute length
        j = i + 1
        while j < 16 and pat[j] == "-":
            j += 1
        length = j - i
        ev = {"start": st0 + i, "length": length}
        if c == "X":
            ev.update(vel=111, notes=norm_voicing(v_full), accent=True, stroke="down")
        elif c == "A":
            ev.update(vel=111, notes=norm_voicing(v_full), accent=True, stacc=True, stroke="down")
        elif c == "m":
            ev.update(vel=79, notes=top_voicing(v_full, 3), stacc=(length == 1), stroke="up")
        elif c == "g":
            ev.update(vel=47, notes=top_voicing(v_full, 2), stacc=True, stroke="up")
        elif c == "c":
            ev.update(vel=63, notes=dead_voicing(v_full), no_tie=True, stroke="down")
        else:
            raise ValueError(f"Unknown gtr symbol {c}")
        if first_hit and chord_label:
            ev["text"] = ch
            first_hit = False
        GTR_EV.append(ev)
        i = j

# Intro: bars 0-1 guitar rests (bass + drums pocket), bars 2-3 sparse funk chops
add_gtr_pattern(2, "A...c.m.....A...")
add_gtr_pattern(3, "..c.m...A...c...")

# Verse 1 (bars 4-11): rotated 16th-note permutation cells with wide rests (Lizzio + 16th Permutations)
v1_pats = [
    "A..g....c.m.....",  # 1 . . a + . . & . (wide rest on beat 2 & 4 for bass fills!)
    "..c.m.....A..g..",  # off-beat push
    "A.m.....c..g....",  # Scotch-snap / reverse push
    "..m.c...A...c.g.",  # turnaround into phrase 2
    "A..g..c...m.....",
    "..c.A...c.m..g..",
    "A.c.m.....c.g...",
    "A..g....A...c...",
]
for idx, pat in enumerate(v1_pats):
    add_gtr_pattern(SEC["Verse 1"] + idx, pat)

# Pre-Chorus 1 (bars 12-15): 3-against-4 polymeter (hits every 3 sixteenths across bars 12-14, stop-time bar 15)
# Across 48 slots (bars 12, 13, 14): hits at 0, 3, 6, 9, 12, 15 | 18(b1+2), 21(b1+5), 24(b1+8), 27(b1+11), 30(b1+14) | 33(b2+1), 36(b2+4), 39(b2+7), 42(b2+10), 45(b2+13)
def add_3v4_guitar(start_bar):
    # Bar 0 of pre: slots 0, 3, 6, 9, 12, 15
    add_gtr_pattern(start_bar + 0, "A-cA-cm-cA-cm-cA")
    # Bar 1 of pre: slots 2, 5, 8, 11, 14
    add_gtr_pattern(start_bar + 1, "-cA-cm-cA-cm-cA-")
    # Bar 2 of pre: slots 1, 4, 7, 10, 13
    add_gtr_pattern(start_bar + 2, "cA-cm-cA-cm-cA-c")
    # Bar 3 of pre: stop-time punch on beats 1, 2&, 3, then total rest on beat 4!
    add_gtr_pattern(start_bar + 3, "X-....m.X-......")

add_3v4_guitar(SEC["Pre-Chorus 1"])

# Chorus 1 (bars 16-23): fuller 3-loudness-level funk-rock groove (111/79/47) with dead chucks
ch1_pats = [
    "X-c.m.g.X-c.m.c.",
    "X-c.m..g..c.X-c.",
    "X-c.m.g.X-c.m.g.",
    "X-c.m.c.X-..A...",
    "X-c.m.g.X-c.m.c.",
    "X-c.m..g..c.X-c.",
    "X-c.m.g.X-c.m.g.",
    "X-..c.m.X---....",
]
for idx, pat in enumerate(ch1_pats):
    add_gtr_pattern(SEC["Chorus 1"] + idx, pat)

# Verse 2 (bars 24-35): tighter off-beat .e.a funk chops, building every 4 bars
v2_pats = [
    ".m.g....c.A.....",  # bars 24-27: ultra-sparse off-beat chops
    "..c.m.....c.g...",
    ".A.c....m..g....",
    "..m.c...A...c...",
    "A.c.m...c..g..m.",  # bars 28-31: medium density
    "..c.A.g...c.m...",
    "A..g..c.m.c.g...",
    "A.c.m...A...c.g.",
    "X-c.m...c.A.g...",  # bars 32-35: building into Pre-Chorus 2
    "..c.A.g.c.m.c...",
    "X-c.m.g...c.A...",
    "A.c.m.g.X-..c...",
]
for idx, pat in enumerate(v2_pats):
    add_gtr_pattern(SEC["Verse 2"] + idx, pat)

# Pre-Chorus 2 (bars 36-39): 3-against-4 polymeter again
add_3v4_guitar(SEC["Pre-Chorus 2"])

# Chorus 2 (bars 40-47): varied from Chorus 1 with more syncopated 16th pushes
ch2_pats = [
    "X-c.m.g.A.c.m.g.",
    "X-c..mg.X-c.m.c.",
    "X-c.m.g.A.c.m.g.",
    "X-c.m.c.X-c.A.g.",
    "X-c.m.g.A.c.m.g.",
    "X-c..mg.X-c.m.c.",
    "X-c.m.g.A.c.m.g.",
    "X-..A...X-......",
]
for idx, pat in enumerate(ch2_pats):
    add_gtr_pattern(SEC["Chorus 2"] + idx, pat)

# Bass vs Guitar Trade (bars 48-55):
# Odd bars (bar numbers 49, 51, 53, 55 -> 0-idx 48, 50, 52, 54): Guitar RESTS completely so Bass leads!
# Even bars (bar numbers 50, 52, 54, 56 -> 0-idx 49, 51, 53, 55): Guitar answers with punchy chops!
trade_ans = [
    "X-c.A.c.X-c.m.g.",
    "A.c.X-c.m.g.X-..",
    "X-c.A.g.c.m.X-c.",
    "X-c.A.c.X-..A...",
]
for k in range(4):
    add_gtr_pattern(SEC["Trade"] + k * 2 + 1, trade_ans[k])

# Bridge (bars 56-61): Slow Triplets — guitar lays out on bars 56-57 (stripped back!), enters on 58-59 with quarter-note triplets (3:2), then half-note triplets (3:4) on 60-61!
for bi in (SEC["Bridge"] + 2, SEC["Bridge"] + 3):
    ch = BARS[bi]["chord"]
    vf = norm_voicing(GTR_VOICINGS[ch])
    vt = top_voicing(GTR_VOICINGS[ch], 3)
    GTR_TRIP[bi] = [
        (4, 111, vf, {"accent": True, "text": ch}),
        (4, 0,   [], {}),  # rest
        (4, 79,  vt, {}),
        (4, 111, vf, {"accent": True}),
        (4, 0,   [], {}),
        (4, 79,  vt, {}),
    ]
for bi in (SEC["Bridge"] + 4, SEC["Bridge"] + 5):
    ch = BARS[bi]["chord"]
    vf = norm_voicing(GTR_VOICINGS[ch])
    GTR_TRIP[bi] = [
        (2, 111, vf, {"accent": True, "ring": True, "text": ch}),
        (2, 95,  vf, {"ring": True}),
        (2, 111, vf, {"accent": True, "stacc": (bi == SEC["Bridge"] + 5)}),
    ]

# Climax Chorus (bars 62-69): Double-tresillo (3+3+3+3+4 = hits on slots 0, 3, 6, 9, 12) + dead chucks!
climax_pats = [
    "X-cX-cm-cX-cX-c.",
    "X-cX-cm-cX-cX-g.",
    "X-cX-cm-cX-cX-c.",
    "X-cX-cm-cX-cA...",
    "X-cX-cm-cX-cX-c.",
    "X-cX-cm-cX-cX-g.",
    "X-cX-cm-cX-cX-c.",
    "X-cX-cX-cX-cX---",
]
for idx, pat in enumerate(climax_pats):
    add_gtr_pattern(SEC["Climax"] + idx, pat)

# Outro (bars 70-73): cool down to sparse chops and final ringing Fm7
add_gtr_pattern(SEC["Outro"] + 0, "X-..c.m.....A...")
add_gtr_pattern(SEC["Outro"] + 1, "..c.m...A...c...")
add_gtr_pattern(SEC["Outro"] + 2, "X-..c.m.........")
add_gtr_pattern(SEC["Outro"] + 3, "X---------------")

# ---------------------------------------------------------------------------
# 5. Rhodes Electric Piano (Warm Pads, Syncopated Comping, 3v4 Polymeter, Slow Triplets)
# ---------------------------------------------------------------------------
def add_rhodes_bar(bar_idx, slots_lens_vels):
    bar = BARS[bar_idx]
    ch = bar["chord"]
    vo = norm_voicing(RHODES_VOICINGS[ch])
    st0 = bar["start"]
    for o, ln, vel in slots_lens_vels:
        RHODES_EV.append({
            "start": st0 + o, "length": ln, "vel": vel, "notes": vo, "ring": (ln >= 4)
        })

# Intro: warm half-bar Rhodes swells
for b in range(SEC["Intro"], SEC["Intro"] + 4):
    add_rhodes_bar(b, [(0, 6, 79), (10, 6, 63)])

# Verse 1: bars 0-3 Rhodes lays out (space!); enters bars 4-7 with soft off-beat comping
for b in range(SEC["Verse 1"] + 4, SEC["Verse 1"] + 8):
    add_rhodes_bar(b, [(0, 4, 63), (10, 4, 47)])

# Pre-Chorus 1 & 2: 3-against-4 dotted-eighth polymeter stabs!
def add_3v4_rhodes(start_bar):
    add_rhodes_bar(start_bar + 0, [(0, 2, 95), (3, 2, 79), (6, 2, 95), (9, 2, 79), (12, 2, 95), (15, 1, 79)])
    add_rhodes_bar(start_bar + 1, [(2, 2, 95), (5, 2, 79), (8, 2, 95), (11, 2, 79), (14, 2, 95)])
    add_rhodes_bar(start_bar + 2, [(1, 2, 95), (4, 2, 79), (7, 2, 95), (10, 2, 79), (13, 2, 95)])
    add_rhodes_bar(start_bar + 3, [(0, 4, 111), (6, 2, 79), (8, 4, 111)])  # stop-time beat 4 rest

add_3v4_rhodes(SEC["Pre-Chorus 1"])
add_3v4_rhodes(SEC["Pre-Chorus 2"])

# Chorus 1 & 2: warm syncopated Rhodes comping
for sec_key in ("Chorus 1", "Chorus 2"):
    for i in range(8):
        b = SEC[sec_key] + i
        if i % 2 == 0:
            add_rhodes_bar(b, [(0, 6, 95), (6, 4, 63), (12, 4, 79)])
        else:
            add_rhodes_bar(b, [(0, 4, 95), (6, 6, 79), (14, 2, 63)])

# Verse 2: bars 0-3 sparse, bars 4-7 off-beat, bars 8-11 fuller
for i in range(4):
    add_rhodes_bar(SEC["Verse 2"] + i, [(0, 4, 47)])
for i in range(4, 8):
    add_rhodes_bar(SEC["Verse 2"] + i, [(0, 4, 63), (6, 2, 47), (10, 4, 63)])
for i in range(8, 12):
    add_rhodes_bar(SEC["Verse 2"] + i, [(0, 6, 79), (8, 4, 63), (14, 2, 63)])

# Trade: Rhodes lays out on odd bars (Bass solo!) and stabs on even bars
for k in range(4):
    add_rhodes_bar(SEC["Trade"] + k * 2 + 1, [(0, 3, 95), (6, 2, 79), (10, 4, 95)])

# Bridge (Slow Triplets): Rhodes carries the hypnotic triplet chords!
for bi in range(SEC["Bridge"], SEC["Bridge"] + 4):
    ch = BARS[bi]["chord"]
    vo = norm_voicing(RHODES_VOICINGS[ch])
    RHODES_TRIP[bi] = [
        (4, 95, vo, {"ring": True}),
        (4, 63, vo, {}),
        (4, 79, vo, {}),
        (4, 95, vo, {"ring": True}),
        (4, 63, vo, {}),
        (4, 79, vo, {}),
    ]
for bi in range(SEC["Bridge"] + 4, SEC["Bridge"] + 6):
    ch = BARS[bi]["chord"]
    vo = norm_voicing(RHODES_VOICINGS[ch])
    RHODES_TRIP[bi] = [
        (2, 111, vo, {"ring": True}),
        (2, 95,  vo, {"ring": True}),
        (2, 111, vo, {"stacc": (bi == SEC["Bridge"] + 5)}),
    ]

# Climax Chorus: double-tresillo Rhodes hits
for i in range(8):
    add_rhodes_bar(SEC["Climax"] + i, [(0, 3, 111), (3, 3, 79), (6, 3, 95), (9, 3, 79), (12, 4, 111)])

# Outro: warm resolving swells
add_rhodes_bar(SEC["Outro"] + 0, [(0, 8, 79), (10, 6, 63)])
add_rhodes_bar(SEC["Outro"] + 1, [(0, 8, 79), (10, 6, 63)])
add_rhodes_bar(SEC["Outro"] + 2, [(0, 12, 63)])
add_rhodes_bar(SEC["Outro"] + 3, [(0, 16, 79)])

# ---------------------------------------------------------------------------
# 6. Lead Synth (Arcade Coin Motif: F4-Ab4-Bb4-C5-Eb5-C5 / F4-Ab4-Bb4-C5-D5-C5)
# ---------------------------------------------------------------------------
# MIDI pitches: F4=65, G4=67, Ab4=68, Bb4=70, C5=72, D5=74, Eb5=75, F5=77
def add_lead_notes(bar_idx, items, vel=95):
    """items: list of (slot, length, midi_pitch)"""
    bar = BARS[bar_idx]
    safe = CHORDS[bar["chord"]]["safe"]
    st0 = bar["start"]
    for o, ln, midi in items:
        assert (midi % 12) in safe, f"Lead note {midi} ({PC_NAMES[midi%12]}) unsafe on {bar['chord']} bar {bar_idx+1}"
        s, f = pitch_to_gtr(midi, min_fret=8, max_fret=15, pref_strings=(1, 2, 3))
        LEAD_EV.append({"start": st0 + o, "length": ln, "vel": vel, "notes": [(s, f, "normal")]})

# Intro bars 2-3: state the Arcade Coin Motif clearly!
# Bar 2 (Fm7): F4(65) Ab4(68) Bb4(70) C5(72) Eb5(75) C5(72)
add_lead_notes(SEC["Intro"] + 2, [(0, 2, 65), (2, 2, 68), (4, 2, 70), (6, 2, 72), (8, 4, 75), (12, 4, 72)], vel=95)
# Bar 3 (Bb9): F4(65) Ab4(68) Bb4(70) C5(72) D5(74, Dorian 6th!) C5(72)
add_lead_notes(SEC["Intro"] + 3, [(0, 2, 65), (2, 2, 68), (4, 2, 70), (6, 2, 72), (8, 4, 74), (12, 4, 72)], vel=111)

# Verse 1: Lead Synth rests (leave room for Voice!)

# Pre-Chorus 1: subtle high answer on bar 3
add_lead_notes(SEC["Pre-Chorus 1"] + 3, [(0, 4, 72), (6, 2, 75), (8, 4, 72)], vel=95)

# Chorus 1: Arcade Coin Motif answers the vocal hook (bars 1, 3, 5, 7 -> 0-idx +1, +3, +5, +7)
# Bar +1 (Bb9): D5 peak!
add_lead_notes(SEC["Chorus 1"] + 1, [(8, 2, 70), (10, 2, 72), (12, 2, 74), (14, 2, 72)], vel=95)
# Bar +3 (Eb6): G5/Eb5 answer -> Eb5(75) C5(72) Bb4(70) G4(67)
add_lead_notes(SEC["Chorus 1"] + 3, [(8, 2, 75), (10, 2, 72), (12, 2, 70), (14, 2, 67)], vel=95)
# Bar +5 (Bb9): F4-Ab4-Bb4-C5-D5-C5
add_lead_notes(SEC["Chorus 1"] + 5, [(8, 2, 70), (10, 2, 72), (12, 2, 74), (14, 2, 77)], vel=111)
# Bar +7 (Eb6): F5-Eb5-C5-Bb4
add_lead_notes(SEC["Chorus 1"] + 7, [(8, 2, 77), (10, 2, 75), (12, 2, 72), (14, 2, 70)], vel=95)

# Verse 2: Lead Synth drops short 2-note stabs in vocal rests on bars 8-11
add_lead_notes(SEC["Verse 2"] + 8,  [(12, 2, 72), (14, 2, 75)], vel=79)
add_lead_notes(SEC["Verse 2"] + 9,  [(12, 2, 74), (14, 2, 72)], vel=79)
add_lead_notes(SEC["Verse 2"] + 10, [(12, 2, 75), (14, 2, 72)], vel=79)
add_lead_notes(SEC["Verse 2"] + 11, [(12, 2, 74), (14, 2, 70)], vel=79)

# Pre-Chorus 2: Lead Synth doubles the 3-against-4 dotted-eighth bell hits on top!
add_lead_notes(SEC["Pre-Chorus 2"] + 0, [(0, 2, 72), (3, 2, 75), (6, 2, 72), (9, 2, 75), (12, 2, 72), (15, 1, 75)], vel=95)
add_lead_notes(SEC["Pre-Chorus 2"] + 1, [(2, 2, 75), (5, 2, 72), (8, 2, 75), (11, 2, 72), (14, 2, 70)], vel=95)
add_lead_notes(SEC["Pre-Chorus 2"] + 2, [(1, 2, 74), (4, 2, 70), (7, 2, 74), (10, 2, 70), (13, 2, 72)], vel=95)
add_lead_notes(SEC["Pre-Chorus 2"] + 3, [(0, 4, 72), (6, 2, 75), (8, 4, 77)], vel=111)

# Chorus 2: expanded Arcade Coin Motif responses
add_lead_notes(SEC["Chorus 2"] + 0, [(12, 2, 72), (14, 2, 75)], vel=95)
add_lead_notes(SEC["Chorus 2"] + 1, [(8, 2, 70), (10, 2, 72), (12, 2, 74), (14, 2, 72)], vel=111)
add_lead_notes(SEC["Chorus 2"] + 2, [(12, 2, 72), (14, 2, 75)], vel=95)
add_lead_notes(SEC["Chorus 2"] + 3, [(8, 2, 75), (10, 2, 72), (12, 2, 70), (14, 2, 67)], vel=95)
add_lead_notes(SEC["Chorus 2"] + 4, [(12, 2, 72), (14, 2, 75)], vel=95)
add_lead_notes(SEC["Chorus 2"] + 5, [(8, 2, 70), (10, 2, 72), (12, 2, 74), (14, 2, 77)], vel=111)
add_lead_notes(SEC["Chorus 2"] + 6, [(12, 2, 75), (14, 2, 72)], vel=95)
add_lead_notes(SEC["Chorus 2"] + 7, [(8, 2, 77), (10, 2, 75), (12, 2, 72), (14, 2, 70)], vel=111)

# Trade: Lead Synth joins Guitar on even bars (1, 3, 5, 7) with crisp Arcade Coin Motif riffs!
add_lead_notes(SEC["Trade"] + 1, [(0, 2, 65), (2, 2, 68), (4, 2, 70), (6, 2, 72), (8, 4, 74), (12, 4, 72)], vel=111)
add_lead_notes(SEC["Trade"] + 3, [(0, 2, 74), (2, 2, 72), (4, 2, 70), (6, 2, 68), (8, 4, 70), (12, 4, 74)], vel=111)
add_lead_notes(SEC["Trade"] + 5, [(0, 2, 75), (2, 2, 72), (4, 2, 70), (6, 2, 67), (8, 4, 70), (12, 4, 75)], vel=111)
add_lead_notes(SEC["Trade"] + 7, [(0, 2, 72), (2, 2, 75), (4, 2, 77), (6, 2, 75), (8, 4, 72), (12, 4, 70)], vel=111)

# Bridge (Slow Triplets): Lead Synth plays soaring quarter-note triplets (bars 58-59) & half-note triplets (60-61)
def lead_trip_note(midi, dur, vel=95):
    s, f = pitch_to_gtr(midi, min_fret=8, max_fret=15, pref_strings=(1, 2, 3))
    return (dur, vel, [(s, f, "normal")], {})

LEAD_TRIP[SEC["Bridge"] + 2] = [  # Fm7
    lead_trip_note(65, 4, 95), lead_trip_note(68, 4, 95), lead_trip_note(70, 4, 95),
    lead_trip_note(72, 4, 111), lead_trip_note(75, 4, 111), lead_trip_note(72, 4, 95),
]
LEAD_TRIP[SEC["Bridge"] + 3] = [  # Bb9
    lead_trip_note(70, 4, 95), lead_trip_note(72, 4, 95), lead_trip_note(74, 4, 111),
    lead_trip_note(77, 4, 111), lead_trip_note(74, 4, 95), lead_trip_note(72, 4, 95),
]
LEAD_TRIP[SEC["Bridge"] + 4] = [  # Ab6 (half-note triplets 3:4)
    lead_trip_note(72, 2, 111), lead_trip_note(75, 2, 111), lead_trip_note(77, 2, 111),
]
LEAD_TRIP[SEC["Bridge"] + 5] = [  # Cm7 (half-note triplets 3:4)
    lead_trip_note(75, 2, 111), lead_trip_note(72, 2, 111), lead_trip_note(70, 2, 111),
]

# Climax Chorus: full Arcade Coin Motif soaring on top!
add_lead_notes(SEC["Climax"] + 0, [(0, 3, 77), (3, 3, 75), (6, 3, 72), (9, 3, 70), (12, 4, 72)], vel=111)
add_lead_notes(SEC["Climax"] + 1, [(0, 3, 74), (3, 3, 72), (6, 3, 70), (9, 3, 72), (12, 4, 74)], vel=111)
add_lead_notes(SEC["Climax"] + 2, [(0, 3, 75), (3, 3, 72), (6, 3, 70), (9, 3, 68), (12, 4, 72)], vel=111)
add_lead_notes(SEC["Climax"] + 3, [(0, 3, 75), (3, 3, 72), (6, 3, 70), (9, 3, 67), (12, 4, 70)], vel=111)
add_lead_notes(SEC["Climax"] + 4, [(0, 3, 77), (3, 3, 75), (6, 3, 72), (9, 3, 70), (12, 4, 72)], vel=111)
add_lead_notes(SEC["Climax"] + 5, [(0, 3, 74), (3, 3, 72), (6, 3, 74), (9, 3, 77), (12, 4, 74)], vel=111)
add_lead_notes(SEC["Climax"] + 6, [(0, 3, 75), (3, 3, 72), (6, 3, 70), (9, 3, 72), (12, 4, 75)], vel=111)
add_lead_notes(SEC["Climax"] + 7, [(0, 3, 77), (3, 3, 75), (6, 3, 72), (9, 3, 70), (12, 4, 72)], vel=111)

# Outro: final statement of the Arcade Coin Motif fading to home F4/C5
add_lead_notes(SEC["Outro"] + 0, [(0, 2, 65), (2, 2, 68), (4, 2, 70), (6, 2, 72), (8, 4, 75), (12, 4, 72)], vel=95)
add_lead_notes(SEC["Outro"] + 1, [(0, 2, 65), (2, 2, 68), (4, 2, 70), (6, 2, 72), (8, 4, 74), (12, 4, 72)], vel=95)
add_lead_notes(SEC["Outro"] + 2, [(0, 4, 75), (4, 4, 72), (8, 4, 70), (12, 4, 68)], vel=79)
add_lead_notes(SEC["Outro"] + 3, [(0, 16, 65)], vel=79)

# ---------------------------------------------------------------------------
# 7. Funk Bass (Roots/5ths on beats, ghost pops, stepwise diatonic pushes into guitar rests, odd-bar Trade leads)
# ---------------------------------------------------------------------------
def bass_midi(sf):
    return BASS_TUNING[sf[0] - 1] + sf[1]

def add_bass_ev(bar_idx, slot, length, sf, vel=95, dead=False, stacc=False, accent=False):
    st0 = BARS[bar_idx]["start"]
    BASS_EV.append({
        "start": st0 + slot, "length": length, "vel": vel,
        "notes": [(sf[0], sf[1], "dead" if dead else "normal")],
        "no_tie": dead, "stacc": stacc, "accent": accent,
    })

def stepwise_approach(from_ch, to_ch):
    """Return a rub-safe diatonic bass note 1 or 2 semitones away from to_ch's root, safe over from_ch."""
    target_midi = bass_midi(BASS_ROOT[to_ch])
    safe_pcs = CHORDS[from_ch]["safe"]
    # Try +/- 1 or 2 semitones (stepwise!) within F Dorian & safe over from_ch
    for delta in (-1, -2, 1, 2):
        cand = target_midi + delta
        if 28 <= cand <= 46 and (cand % 12) in safe_pcs:
            return pitch_to_bass(cand)
    # Fallback: fifth of from_ch
    return BASS_FIFTH[from_ch]

def add_funk_bass_bar(bar_idx, style="verse"):
    ch = BARS[bar_idx]["chord"]
    nxt = BARS[bar_idx + 1]["chord"] if bar_idx + 1 < len(BARS) else ch
    r = BASS_ROOT[ch]
    f5 = BASS_FIFTH[ch]
    app = stepwise_approach(ch, nxt)

    if style == "intro":
        # Bouncy boom-bap pocket: 1 . . a  . . & .  3 . . .  . . & .
        add_bass_ev(bar_idx, 0,  3, r,   vel=111, accent=True)
        add_bass_ev(bar_idx, 3,  1, r,   vel=63,  dead=True)
        add_bass_ev(bar_idx, 6,  2, f5,  vel=95)
        add_bass_ev(bar_idx, 8,  3, r,   vel=95)
        add_bass_ev(bar_idx, 12, 2, f5,  vel=79)
        add_bass_ev(bar_idx, 14, 2, app, vel=79)
    elif style == "verse":
        # Drops pushes into guitar's rests (beat 2 & beat 4)!
        # On beats 0, 8, 12 -> strictly root or 5th; off-beats -> ghost / stepwise push
        add_bass_ev(bar_idx, 0,  3, r,   vel=111, accent=True)
        add_bass_ev(bar_idx, 4,  2, f5,  vel=79,  stacc=True)  # beat 2 = 5th (fills guitar rest!)
        add_bass_ev(bar_idx, 6,  2, r,   vel=95)
        add_bass_ev(bar_idx, 8,  2, r,   vel=95)
        add_bass_ev(bar_idx, 10, 1, r,   vel=63,  dead=True)
        add_bass_ev(bar_idx, 12, 2, f5,  vel=95)               # beat 4 = 5th (fills guitar rest!)
        add_bass_ev(bar_idx, 14, 2, app, vel=95)               # stepwise push into next bar!
    elif style == "chorus":
        # Driving funk pocket with punchy 16th syncopation
        add_bass_ev(bar_idx, 0,  3, r,   vel=111, accent=True)
        add_bass_ev(bar_idx, 3,  1, r,   vel=63,  dead=True)
        add_bass_ev(bar_idx, 4,  2, f5,  vel=95)
        add_bass_ev(bar_idx, 6,  2, r,   vel=95)
        add_bass_ev(bar_idx, 8,  3, r,   vel=111, accent=True)
        add_bass_ev(bar_idx, 11, 1, f5,  vel=63,  dead=True)
        add_bass_ev(bar_idx, 12, 2, f5,  vel=95)
        add_bass_ev(bar_idx, 14, 2, app, vel=95)
    elif style == "climax":
        # Double-tresillo bass lock (slots 0, 3, 6, 9, 12, 14)
        # Note: on-beats are 0 (root), 12 (5th); 3, 6, 9 are off-beats (root/5th), 14 is stepwise approach
        add_bass_ev(bar_idx, 0,  3, r,   vel=111, accent=True)
        add_bass_ev(bar_idx, 3,  3, r,   vel=95)
        add_bass_ev(bar_idx, 6,  3, f5,  vel=95)
        add_bass_ev(bar_idx, 9,  3, r,   vel=95)
        add_bass_ev(bar_idx, 12, 2, f5,  vel=111, accent=True)
        add_bass_ev(bar_idx, 14, 2, app, vel=95)
    elif style == "pre_stop":
        # Stop-time bar: hits on 1, 2&, 3, then silence on beat 4
        add_bass_ev(bar_idx, 0,  4, r,   vel=111, accent=True)
        add_bass_ev(bar_idx, 6,  2, f5,  vel=95)
        add_bass_ev(bar_idx, 8,  4, r,   vel=111, accent=True)

for b in range(SEC["Intro"], SEC["Intro"] + 4):
    add_funk_bass_bar(b, "intro")
for b in range(SEC["Verse 1"], SEC["Verse 1"] + 8):
    add_funk_bass_bar(b, "verse")
for b in range(SEC["Pre-Chorus 1"], SEC["Pre-Chorus 1"] + 3):
    add_funk_bass_bar(b, "chorus")
add_funk_bass_bar(SEC["Pre-Chorus 1"] + 3, "pre_stop")
for b in range(SEC["Chorus 1"], SEC["Chorus 1"] + 8):
    add_funk_bass_bar(b, "chorus")
for b in range(SEC["Verse 2"], SEC["Verse 2"] + 12):
    add_funk_bass_bar(b, "verse")
for b in range(SEC["Pre-Chorus 2"], SEC["Pre-Chorus 2"] + 3):
    add_funk_bass_bar(b, "chorus")
add_funk_bass_bar(SEC["Pre-Chorus 2"] + 3, "pre_stop")
for b in range(SEC["Chorus 2"], SEC["Chorus 2"] + 8):
    add_funk_bass_bar(b, "chorus")

# Bass vs Guitar Trade (bars 48-55):
# Odd bars (0-idx 48, 50, 52, 54): Bass LEADS a funky syncopated F Dorian riff (roots/5ths on beats, stepwise fills off-beat)!
# Even bars (0-idx 49, 51, 53, 55): Sparse root anchors while Guitar & Synth answer!
for k in range(4):
    b_lead = SEC["Trade"] + k * 2
    b_ans  = SEC["Trade"] + k * 2 + 1
    ch = BARS[b_lead]["chord"]
    nxt = BARS[b_ans]["chord"]
    r = BASS_ROOT[ch]
    f5 = BASS_FIFTH[ch]
    rm = bass_midi(r)
    fm = bass_midi(f5)
    # Pick a chord-safe stepwise passing note near f5 or r
    step_up = pitch_to_bass(rm + 3 if (rm + 3) % 12 in CHORDS[ch]["safe"] else rm + 2)
    # Wait: keep off-beat non-chord notes strictly stepwise from adjacent note!
    # Check: if slot 14 approaches next bar's root, use stepwise_approach(ch, nxt).
    # For slot 6, step by 2 semitones to slot 8 (f5 or r)!
    # Let's build a super-funky riff using root, 5th, octave, ghost pops, and clean stepwise approaches!
    app1 = stepwise_approach(ch, nxt)
    # Stepwise into f5 (on beat 3, slot 8):
    step_to_f5 = None
    for d in (-2, -1, 2, 1):
        cand = fm + d
        if 28 <= cand <= 46 and (cand % 12) in CHORDS[ch]["safe"]:
            step_to_f5 = pitch_to_bass(cand)
            break
    if step_to_f5 is None:
        step_to_f5 = r

    add_bass_ev(b_lead, 0,  2, r,          vel=111, accent=True)
    add_bass_ev(b_lead, 2,  1, r,          vel=63,  dead=True)
    add_bass_ev(b_lead, 3,  1, f5,         vel=95)
    add_bass_ev(b_lead, 4,  2, r,          vel=95,  stacc=True)   # beat 2 = root
    add_bass_ev(b_lead, 6,  2, step_to_f5, vel=95)                # off-beat stepwise into beat 3 (f5)!
    add_bass_ev(b_lead, 8,  2, f5,         vel=111, accent=True)  # beat 3 = 5th
    add_bass_ev(b_lead, 10, 1, f5,         vel=63,  dead=True)
    add_bass_ev(b_lead, 11, 1, r,          vel=95)
    add_bass_ev(b_lead, 12, 2, r,          vel=95)                # beat 4 = root
    add_bass_ev(b_lead, 14, 2, app1,       vel=111)               # stepwise into next bar's root!

    # Even bar: sparse anchor so Guitar & Synth shine
    ch2 = BARS[b_ans]["chord"]
    nxt2 = BARS[b_ans + 1]["chord"] if b_ans + 1 < len(BARS) else ch2
    add_bass_ev(b_ans, 0,  4, BASS_ROOT[ch2],  vel=111, accent=True)
    add_bass_ev(b_ans, 8,  4, BASS_FIFTH[ch2], vel=95)
    add_bass_ev(b_ans, 14, 2, stepwise_approach(ch2, nxt2), vel=79)

# Bridge (Slow Triplets): Bass plays quarter-note triplets (3:2) then half-note triplets (3:4)
for bi in range(SEC["Bridge"], SEC["Bridge"] + 4):
    ch = BARS[bi]["chord"]
    r, f5 = BASS_ROOT[ch], BASS_FIFTH[ch]
    BASS_TRIP[bi] = [
        (4, 111, [(r[0],  r[1],  "normal")], {"accent": True}),
        (4, 79,  [(r[0],  r[1],  "normal")], {}),
        (4, 95,  [(f5[0], f5[1], "normal")], {}),
        (4, 111, [(r[0],  r[1],  "normal")], {"accent": True}),
        (4, 79,  [(f5[0], f5[1], "normal")], {}),
        (4, 95,  [(r[0],  r[1],  "normal")], {}),
    ]
for bi in range(SEC["Bridge"] + 4, SEC["Bridge"] + 6):
    ch = BARS[bi]["chord"]
    r, f5 = BASS_ROOT[ch], BASS_FIFTH[ch]
    BASS_TRIP[bi] = [
        (2, 111, [(r[0],  r[1],  "normal")], {"accent": True}),
        (2, 95,  [(f5[0], f5[1], "normal")], {}),
        (2, 111, [(r[0],  r[1],  "normal")], {"stacc": (bi == SEC["Bridge"] + 5)}),
    ]

# Climax Chorus
for b in range(SEC["Climax"], SEC["Climax"] + 8):
    add_funk_bass_bar(b, "climax")

# Outro
add_funk_bass_bar(SEC["Outro"] + 0, "intro")
add_funk_bass_bar(SEC["Outro"] + 1, "intro")
add_bass_ev(SEC["Outro"] + 2, 0, 8, BASS_ROOT["Fm7"], vel=95)
add_bass_ev(SEC["Outro"] + 2, 8, 8, BASS_FIFTH["Fm7"], vel=79)
add_bass_ev(SEC["Outro"] + 3, 0, 16, BASS_ROOT["Fm7"], vel=95)

# ---------------------------------------------------------------------------
# 8. Voice Track + Original Storytelling Lyrics (Exact Syllable == Note Count!)
# ---------------------------------------------------------------------------
LYRIC_SYLLABLES = []

def count_syllables(text):
    tokens = []
    for word in text.strip().split():
        parts = [p for p in word.split("-") if p]
        tokens.extend(parts)
    return tokens

def sing_bar(bar_idx, notes_spec, lyric_text):
    """notes_spec: list of (slot, length, midi_pitch). Exact syllable match asserted."""
    syls = count_syllables(lyric_text)
    assert len(syls) == len(notes_spec), (
        f"Bar {bar_idx+1}: {len(syls)} syllables ({syls}) != {len(notes_spec)} notes"
    )
    bar = BARS[bar_idx]
    safe = CHORDS[bar["chord"]]["safe"]
    st0 = bar["start"]
    for o, ln, midi in notes_spec:
        assert (midi % 12) in safe, f"Voice note {midi} ({PC_NAMES[midi%12]}) unsafe on {bar['chord']} bar {bar_idx+1}"
        s, f = pitch_to_gtr(midi, min_fret=3, max_fret=12, pref_strings=(2, 3, 1, 4))
        VOICE_EV.append({"start": st0 + o, "length": ln, "vel": 111, "notes": [(s, f, "normal")]})
    LYRIC_SYLLABLES.append(lyric_text.strip())

def sing_triplet_bar(bar_idx, trip_spec, lyric_text):
    """trip_spec: list of (dur_val, midi_or_None). None = rest."""
    syls = count_syllables(lyric_text)
    sung = [x for x in trip_spec if x[1] is not None]
    assert len(syls) == len(sung), f"Triplet bar {bar_idx+1}: {len(syls)} syls != {len(sung)} notes"
    bar = BARS[bar_idx]
    safe = CHORDS[bar["chord"]]["safe"]
    out = []
    for dur, midi in trip_spec:
        if midi is None:
            out.append((dur, 0, [], {}))
        else:
            assert (midi % 12) in safe, f"Voice triplet note {midi} unsafe on {bar['chord']} bar {bar_idx+1}"
            s, f = pitch_to_gtr(midi, min_fret=3, max_fret=12, pref_strings=(2, 3, 1, 4))
            out.append((dur, 111, [(s, f, "normal")], {}))
    VOICE_TRIP[bar_idx] = out
    LYRIC_SYLLABLES.append(lyric_text.strip())

# Verse 1 (8 bars, A B A C x 2): Closing time at the arcade, crate of 7-inch records
sing_bar(SEC["Verse 1"] + 0, [(0,2,65),(2,2,65),(4,2,68),(6,2,70),(8,2,72),(10,4,70)], "Shut-ters drop at mid-night")
sing_bar(SEC["Verse 1"] + 1, [(0,2,70),(2,2,70),(4,2,72),(6,2,74),(8,4,72)],           "last coin hits the tray")
sing_bar(SEC["Verse 1"] + 2, [(0,2,68),(2,2,68),(4,2,70),(6,2,72),(8,2,75),(10,4,72)], "Grabs his dus-ty milk crate")
sing_bar(SEC["Verse 1"] + 3, [(0,2,70),(2,2,72),(4,2,75),(6,2,72),(8,4,70)],           "sev-en inch-es stacked")
sing_bar(SEC["Verse 1"] + 4, [(0,2,65),(2,2,68),(4,2,70),(6,2,72),(8,2,70),(10,4,68)], "Ne-on hums a-bove him")
sing_bar(SEC["Verse 1"] + 5, [(0,2,70),(2,2,72),(4,2,74),(6,2,72),(8,4,70)],           "warm air smells like rain")
sing_bar(SEC["Verse 1"] + 6, [(0,2,72),(2,2,70),(4,2,67),(6,2,70),(8,2,72),(10,4,75)], "Head-phones round his shoul-ders")
sing_bar(SEC["Verse 1"] + 7, [(0,2,72),(2,2,70),(4,2,67),(6,2,70),(8,4,70)],           "beat runs in his brain")

# Pre-Chorus 1 (bars 13-16)
sing_bar(SEC["Pre-Chorus 1"] + 0, [(0,3,68),(3,3,70),(6,3,72),(9,5,75)],               "Three blocks back home")
sing_bar(SEC["Pre-Chorus 1"] + 1, [(2,3,75),(5,3,72),(8,3,70),(11,5,67)],              "each step keeps time")
sing_bar(SEC["Pre-Chorus 1"] + 2, [(1,3,70),(4,3,72),(7,3,74),(10,4,72)],              "ci-ty plays drums")
sing_bar(SEC["Pre-Chorus 1"] + 3, [(0,4,72),(6,2,75),(8,4,72)],                        "count it in!")

# Chorus 1 (bars 17-24): Catchy sung hook using the Arcade Coin Motif!
sing_bar(SEC["Chorus 1"] + 0, [(0,2,65),(2,2,68),(4,2,70),(6,2,72),(8,2,75),(10,4,72)], "Three blocks past the ar-cade")
sing_bar(SEC["Chorus 1"] + 1, [(0,2,70),(2,2,72),(4,4,74)],                             "ev-ry sound")
sing_bar(SEC["Chorus 1"] + 2, [(0,2,68),(2,2,70),(4,2,72),(6,2,75),(8,4,72)],           "turns in-to a groove")
sing_bar(SEC["Chorus 1"] + 3, [(0,2,72),(2,2,70),(4,4,67)],                             "late at night")
sing_bar(SEC["Chorus 1"] + 4, [(0,2,65),(2,2,68),(4,2,70),(6,2,72),(8,2,75),(10,4,72)], "Three blocks past the ar-cade")
sing_bar(SEC["Chorus 1"] + 5, [(0,2,70),(2,2,72),(4,4,74)],                             "hold the loop")
sing_bar(SEC["Chorus 1"] + 6, [(0,2,72),(2,2,75),(4,2,72),(6,2,70),(8,4,67)],           "till the morn-ing light")
sing_bar(SEC["Chorus 1"] + 7, [(0,2,70),(2,2,72),(4,4,75)],                             "spin it right")

# Verse 2 (bars 25-36): Walking past the kebab shop, skatepark rail, rooftop pigeons
sing_bar(SEC["Verse 2"] + 0,  [(0,2,65),(2,2,65),(4,2,68),(6,2,70),(8,2,72),(10,4,70)], "Cor-ner grill is glow-ing")
sing_bar(SEC["Verse 2"] + 1,  [(0,2,70),(2,2,72),(4,2,74),(6,2,72),(8,4,70)],           "si-ren down the lane")
sing_bar(SEC["Verse 2"] + 2,  [(0,2,68),(2,2,68),(4,2,70),(6,2,72),(8,2,75),(10,4,72)], "Snea-kers on the wet stone")
sing_bar(SEC["Verse 2"] + 3,  [(0,2,72),(2,2,70),(4,2,67),(6,2,70),(8,4,72)],           "rat-tle like a chain")
sing_bar(SEC["Verse 2"] + 4,  [(0,2,65),(2,2,68),(4,2,70),(6,2,72),(8,2,70),(10,4,68)], "Skate-board hits the i-ron")
sing_bar(SEC["Verse 2"] + 5,  [(0,2,70),(2,2,72),(4,2,74),(6,2,72),(8,4,70)],           "cracks just like a snare")
sing_bar(SEC["Verse 2"] + 6,  [(0,2,72),(2,2,70),(4,2,67),(6,2,70),(8,2,72),(10,4,75)], "Pi-geons on the roof-top")
sing_bar(SEC["Verse 2"] + 7,  [(0,2,72),(2,2,70),(4,2,67),(6,2,70),(8,4,70)],           "flut-ter in the air")
sing_bar(SEC["Verse 2"] + 8,  [(0,2,65),(2,2,68),(4,2,70),(6,2,72),(8,2,75),(10,2,72)], "Keys clink in his pock-et")
sing_bar(SEC["Verse 2"] + 9,  [(0,2,70),(2,2,72),(4,2,74),(6,2,72),(8,4,70)],           "two flights up the stair")
sing_bar(SEC["Verse 2"] + 10, [(0,2,68),(2,2,70),(4,2,72),(6,2,75),(8,2,72),(10,2,70)], "Drops the nee-dle gen-tly")
sing_bar(SEC["Verse 2"] + 11, [(0,2,70),(2,2,72),(4,2,74),(6,2,72),(8,4,70)],           "mag-ic wait-ing there")

# Pre-Chorus 2 (bars 37-40)
sing_bar(SEC["Pre-Chorus 2"] + 0, [(0,3,68),(3,3,70),(6,3,72),(9,5,75)],               "Three blocks back home")
sing_bar(SEC["Pre-Chorus 2"] + 1, [(2,3,75),(5,3,72),(8,3,70),(11,5,67)],              "sam-pler glows red")
sing_bar(SEC["Pre-Chorus 2"] + 2, [(1,3,70),(4,3,72),(7,3,74),(10,4,72)],              "chop up the night")
sing_bar(SEC["Pre-Chorus 2"] + 3, [(0,4,72),(6,2,75),(8,4,77)],                        "let it spin!")

# Chorus 2 (bars 41-48)
sing_bar(SEC["Chorus 2"] + 0, [(0,2,65),(2,2,68),(4,2,70),(6,2,72),(8,2,75),(10,4,72)], "Three blocks past the ar-cade")
sing_bar(SEC["Chorus 2"] + 1, [(0,2,70),(2,2,72),(4,4,74)],                             "ev-ry sound")
sing_bar(SEC["Chorus 2"] + 2, [(0,2,68),(2,2,70),(4,2,72),(6,2,75),(8,4,72)],           "turns in-to a groove")
sing_bar(SEC["Chorus 2"] + 3, [(0,2,72),(2,2,70),(4,4,67)],                             "late at night")
sing_bar(SEC["Chorus 2"] + 4, [(0,2,65),(2,2,68),(4,2,70),(6,2,72),(8,2,75),(10,4,72)], "Three blocks past the ar-cade")
sing_bar(SEC["Chorus 2"] + 5, [(0,2,70),(2,2,72),(4,4,74)],                             "hold the loop")
sing_bar(SEC["Chorus 2"] + 6, [(0,2,72),(2,2,75),(4,2,72),(6,2,70),(8,4,67)],           "till the morn-ing light")
sing_bar(SEC["Chorus 2"] + 7, [(0,2,70),(2,2,72),(4,4,75)],                             "spin it right")

# Trade (bars 49-56): Instrumental battle! Voice rests completely.

# Bridge (bars 57-62): Slow Triplets vocal!
sing_triplet_bar(SEC["Bridge"] + 0, [(4,68),(4,70),(4,72),(4,75),(4,None),(4,None)],    "Slow down the tape")
sing_triplet_bar(SEC["Bridge"] + 1, [(4,75),(4,72),(4,70),(4,67),(4,None),(4,None)],    "hear the street breathe")
sing_triplet_bar(SEC["Bridge"] + 2, [(4,65),(4,68),(4,70),(4,72),(4,None),(4,None)],    "warm dust and brass")
sing_triplet_bar(SEC["Bridge"] + 3, [(4,70),(4,72),(4,74),(4,72),(4,None),(4,None)],    "gold in the groove")
sing_triplet_bar(SEC["Bridge"] + 4, [(2,72),(2,75),(2,77)],                             "rise up now")
sing_triplet_bar(SEC["Bridge"] + 5, [(2,75),(2,72),(2,70)],                             "drop the beat!")

# Climax Chorus (bars 63-70)
sing_bar(SEC["Climax"] + 0, [(0,3,65),(3,3,68),(6,3,70),(9,3,72),(12,4,75)],            "Three blocks past ar-cade")
sing_bar(SEC["Climax"] + 1, [(0,3,70),(3,3,72),(6,3,74),(9,3,72),(12,4,70)],            "ev-ry beat is gold")
sing_bar(SEC["Climax"] + 2, [(0,3,68),(3,3,70),(6,3,72),(9,3,75),(12,4,72)],            "ci-ty in a loop")
sing_bar(SEC["Climax"] + 3, [(0,3,75),(3,3,72),(6,3,70),(9,3,67),(12,4,70)],            "nev-er get-ting old")
sing_bar(SEC["Climax"] + 4, [(0,3,65),(3,3,68),(6,3,70),(9,3,72),(12,4,75)],            "Three blocks past ar-cade")
sing_bar(SEC["Climax"] + 5, [(0,3,70),(3,3,72),(6,3,74),(9,3,77),(12,4,74)],            "sun comes up in F")
sing_bar(SEC["Climax"] + 6, [(0,3,75),(3,3,72),(6,3,70),(9,3,72),(12,4,75)],            "crate is on the floor")
sing_bar(SEC["Climax"] + 7, [(0,3,72),(3,3,70),(6,3,67),(9,3,70),(12,4,72)],            "spin the track once more")

# Outro: final line on bar 73 (0-idx 72)
sing_bar(SEC["Outro"] + 2, [(0,4,72),(4,4,70),(8,4,68),(12,4,65)],                      "home be-fore dawn")

# ---------------------------------------------------------------------------
# 9. Drums (Punchy Boom-Bap / Jazz-Funk Kit with Rich Variation)
# ---------------------------------------------------------------------------
# GM Drum numbers: K=36, S=38, x=37 (side stick), h=42 (closed hat), o=46 (open hat),
#                  r=51 (ride), c=49 (crash), T=48 (hi tom), M=45 (mid tom), F=41 (floor tom)
DRUM_MAP = {
    "K": (1, 36, 111), "k": (1, 36, 79),
    "S": (2, 38, 111), "s": (2, 38, 47), "x": (2, 37, 95),
    "h": (3, 42, 79),  "H": (3, 42, 111), "o": (3, 46, 95), "r": (3, 51, 79), "c": (4, 49, 111),
    "T": (5, 48, 95),  "M": (5, 45, 95),  "F": (6, 41, 111),
}

def add_drum_bar(bar_idx, rows):
    st0 = BARS[bar_idx]["start"]
    slot_hits = {}
    for row in rows:
        assert len(row) == 16, f"Bad drum row len {len(row)}"
        for i, ch in enumerate(row):
            if ch in (".", "-"):
                continue
            s_num, midi, vel = DRUM_MAP[ch]
            slot_hits.setdefault(i, []).append((s_num, midi, vel))
    for i in sorted(slot_hits):
        hits = slot_hits[i]
        # Ensure unique string numbers per simultaneous hit
        used_s = set()
        notes = []
        max_vel = 0
        for s_num, midi, vel in hits:
            while s_num in used_s:
                s_num += 1
            used_s.add(s_num)
            notes.append((s_num, midi, "normal"))
            max_vel = max(max_vel, vel)
        DRUM_EV.append({"start": st0 + i, "length": 1, "vel": max_vel, "notes": notes, "no_tie": True})

# Distinct groove templates (varied every 1-2 bars so no long identical runs!)
D_INTRO_A = ("h.h.h.h.h.h.h.o.", "....S.......S...", "K.....K.K.......")
D_INTRO_B = ("h.h.h.h.h.h.o.h.", "....S..s....S...", "K..k..K.K.....k.")
D_INTRO_C = ("c.h.h.h.h.h.h.o.", "....S.......S..s", "K.....K.K..k....")
D_INTRO_F = ("h.h.h.h.h.h.....", "....S.......S.S.", "K.....K.K...T.F.")

D_V1_A    = ("h.h.h.h.h.h.h.h.", "....x.......x...", "K.....K.K.......")
D_V1_B    = ("h.h.h.h.h.h.h.o.", "....x..s....x...", "K.....K.K.....k.")
D_V1_C    = ("h.h.h.h.h.h.h.h.", "....S.......S..s", "K.....K.K.......")
D_V1_D    = ("h.h.h.h.h.h.o.h.", "....S..s....S...", "K..k..K.K....k..")
D_V1_FILL = ("h.h.h.h.h.h.....", "....S.......S.S.", "K.....K.K....T.F")

D_PRE_0   = ("H..h..H..h..H..h", "....S.......S...", "K..K..K..K..K...")
D_PRE_1   = ("..H..h..H..h..H.", "....S.......S..s", "..K..K..K..K..K.")
D_PRE_2   = (".H..h..H..h..H..", "....S..s....S...", ".K..K..K..K..K..")
D_PRE_STP = ("c.....o.c.......", "........S.......", "K.....K.K.......")

D_CH_A    = ("c.h.h.h.h.h.h.o.", "....S.......S...", "K..k..K.K.......")
D_CH_B    = ("h.h.h.h.h.h.h.o.", "....S..s....S...", "K.....K.K..k..k.")
D_CH_C    = ("h.h.h.o.h.h.h.h.", "....S.......S..s", "K..k..K.K.......")
D_CH_D    = ("h.h.h.h.h.h.o...", "....S..s....S.S.", "K.....K.K....T.F")

D_V2_R1   = ("r.r.r.r.r.r.r.r.", "....x.......x...", "K.....K.K.......")
D_V2_R2   = ("r.r.r.r.r.r.r.o.", "....x..s....x...", "K..k..K.K.......")
D_V2_H1   = ("h.h.h.h.h.h.o.h.", "....S.......S..s", "K.....K.K..k....")
D_V2_H2   = ("h.h.o.h.h.h.h.h.", "....S..s....S...", "K..k..K.K.....k.")

D_TR_BASS = ("h...h...h...h...", "....x.......x...", "K.......K.......")  # minimal during Bass solo!
D_TR_B2   = ("h...h...h...h.o.", "....x.......x..s", "K.....k.K.......")
D_TR_GTR  = ("c.h.h.h.h.h.o.h.", "....S..s....S...", "K..k..K.K..k....")
D_TR_G2   = ("c.h.h.o.h.h.h...", "....S.......S.S.", "K..k..K.K...T.F.")

D_CLIM_A  = ("c..h..H..h..H.o.", "....S.......S...", "K..K..K..K..K...")
D_CLIM_B  = ("H..h..H..h..H.o.", "....S..s....S..s", "K..K..K..K..K.k.")
D_CLIM_C  = ("c..h..H..h..H...", "....S..s....S.S.", "K..K..K..K..T.F.")

D_OUT_A   = ("r.r.r.r.r.r.r.r.", "....x.......x...", "K.....K.K.......")
D_OUT_B   = ("r.r.r.r.r.r.o...", "....x.......x...", "K.......K.......")
D_OUT_C   = ("c...............", "................", "K...............")

# Assign drum bars
for i, d in enumerate([D_INTRO_A, D_INTRO_B, D_INTRO_C, D_INTRO_F]):
    add_drum_bar(SEC["Intro"] + i, d)
for i, d in enumerate([D_V1_A, D_V1_B, D_V1_A, D_V1_B, D_V1_C, D_V1_D, D_V1_C, D_V1_FILL]):
    add_drum_bar(SEC["Verse 1"] + i, d)
for sec_k in ("Pre-Chorus 1", "Pre-Chorus 2"):
    for i, d in enumerate([D_PRE_0, D_PRE_1, D_PRE_2, D_PRE_STP]):
        add_drum_bar(SEC[sec_k] + i, d)
for i, d in enumerate([D_CH_A, D_CH_B, D_CH_C, D_CH_B, D_CH_A, D_CH_C, D_CH_B, D_CH_D]):
    add_drum_bar(SEC["Chorus 1"] + i, d)
for i, d in enumerate([D_V2_R1, D_V2_R2, D_V2_R1, D_V2_R2, D_V2_H1, D_V2_H2, D_V2_H1, D_V2_H2, D_CH_B, D_CH_C, D_CH_B, D_V1_FILL]):
    add_drum_bar(SEC["Verse 2"] + i, d)
for i, d in enumerate([D_CH_A, D_CH_C, D_CH_B, D_CH_D, D_CH_A, D_CH_B, D_CH_C, D_CH_D]):
    add_drum_bar(SEC["Chorus 2"] + i, d)
for i, d in enumerate([D_TR_BASS, D_TR_GTR, D_TR_B2, D_TR_G2, D_TR_BASS, D_TR_GTR, D_TR_B2, D_TR_G2]):
    add_drum_bar(SEC["Trade"] + i, d)

# Bridge (Slow Triplets): Half-time feel with quarter-note triplets (3:2) and half-note triplets (3:4)!
for idx, bi in enumerate(range(SEC["Bridge"], SEC["Bridge"] + 4)):
    top_cym = 49 if idx % 2 == 0 else 51
    DRUM_TRIP[bi] = [
        (4, 111, [(1, 36, "normal"), (3, top_cym, "normal")], {}),  # beat 1 kick + crash/ride
        (4, 79,  [(3, 51, "normal")], {}),
        (4, 95,  [(1, 36, "normal"), (3, 51, "normal")], {}),
        (4, 111, [(2, 38, "normal"), (3, 51, "normal")], {}),       # half-time snare on beat 3!
        (4, 79,  [(3, 51, "normal")], {}),
        (4, 95,  [(1, 36, "normal"), (3, 46 if idx == 3 else 51, "normal")], {}),
    ]
for idx, bi in enumerate(range(SEC["Bridge"] + 4, SEC["Bridge"] + 6)):
    DRUM_TRIP[bi] = [
        (2, 111, [(1, 36, "normal"), (3, 49, "normal")], {}),
        (2, 111, [(2, 38, "normal"), (3, 49, "normal")], {}),
        (2, 111, [(1, 36, "normal"), (2, 38, "normal"), (3, 49, "normal")], {}),
    ]

for i, d in enumerate([D_CLIM_A, D_CLIM_B, D_CLIM_A, D_CLIM_B, D_CLIM_A, D_CLIM_B, D_CLIM_A, D_CLIM_C]):
    add_drum_bar(SEC["Climax"] + i, d)
for i, d in enumerate([D_OUT_A, D_OUT_B, D_OUT_B, D_OUT_C]):
    add_drum_bar(SEC["Outro"] + i, d)

# ---------------------------------------------------------------------------
# 10. Render to PyGuitarPro (.gp5)
# ---------------------------------------------------------------------------
DUR = {16: (1, False), 8: (2, False), 6: (4, True), 4: (4, False), 3: (8, True), 2: (8, False), 1: (16, False)}

def chunks(s, n):
    out = []
    while n > 0:
        off = s % 4
        if off == 0:
            if s == 0 and n >= 16: c = 16
            elif s % 8 == 0 and n >= 8: c = 8
            elif s % 8 == 0 and n == 6: c = 6
            elif n >= 4: c = 4
            else: c = n
        elif off == 2:
            c = min(n, 2)
        elif off == 1:
            c = min(n, 3)
        else:
            c = 1
        out.append(c)
        s += c
        n -= c
    return out

def add_grid_beat(voice, o, n, e=None, cont=False):
    for k, c in enumerate(chunks(o, n)):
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
                nt.effect.accentuatedNote = bool(e.get("accent")) and not tied
                beat.notes.append(nt)
        voice.beats.append(beat)

def render_track(song, track, events, trip_dict):
    events = sorted(events, key=lambda e: e["start"])
    starts = [b["start"] for b in BARS]
    per = [[] for _ in BARS]
    for i, e in enumerate(events):
        if i + 1 < len(events):
            e["length"] = min(e["length"], events[i + 1]["start"] - e["start"])
        assert e["length"] > 0, f"Zero/neg length event on {track.name}: {e}"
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
        if b in trip_dict:
            for dur_val, vel, notes, flags in trip_dict[b]:
                beat = Beat(v, duration=Duration(value=dur_val, tuplet=Tuplet(enters=3, times=2)))
                if not notes:
                    beat.status = BeatStatus.rest
                else:
                    beat.status = BeatStatus.normal
                    if flags.get("text"):
                        beat.text = flags["text"]
                    for st, fr, typ in notes:
                        nt = Note(
                            beat, value=fr, velocity=vel, string=st,
                            type=NoteType.dead if typ == "dead" else NoteType.normal,
                        )
                        nt.effect.letRing = bool(flags.get("ring"))
                        nt.effect.staccato = bool(flags.get("stacc"))
                        nt.effect.accentuatedNote = bool(flags.get("accent"))
                        beat.notes.append(nt)
                v.beats.append(beat)
        else:
            cur = 0
            for o, n, e, cont in per[b]:
                if o > cur:
                    add_grid_beat(v, cur, o - cur)
                add_grid_beat(v, o, n, e, cont)
                cur = o + n
            if cur < bar["len"]:
                add_grid_beat(v, cur, bar["len"] - cur)
        track.measures.append(meas)

def build_song():
    os.makedirs(OUT_DIR, exist_ok=True)
    song = Song()
    song.title = TITLE
    song.artist = ARTIST
    song.tempo = TEMPO
    song.measureHeaders = []

    tick = 960
    for i, bar in enumerate(BARS):
        h = MeasureHeader(number=i + 1, start=tick)
        h.timeSignature = TimeSignature(numerator=4, denominator=Duration(value=4))
        if bar["marker"]:
            h.marker = Marker(title=bar["marker"])
        song.measureHeaders.append(h)
        tick += bar["len"] * 240  # 16 * 240 = 3840 ticks

    song.tracks = []
    specs = [
        (1, "Funk Guitar",     False, GTR_TUNING,  0, 1, 27, GTR_EV,    GTR_TRIP),
        (2, "Rhodes Piano",    False, GTR_TUNING,  2, 3,  4, RHODES_EV, RHODES_TRIP),
        (3, "Lead Synth",      False, GTR_TUNING,  4, 5, 81, LEAD_EV,   LEAD_TRIP),
        (4, "Funk Bass",       False, BASS_TUNING, 6, 7, 33, BASS_EV,   BASS_TRIP),
        (5, "Voice",           False, GTR_TUNING,  8,10, 53, VOICE_EV,  VOICE_TRIP),
        (6, "Drums",           True,  GTR_TUNING,  9, 9,  0, DRUM_EV,   DRUM_TRIP),
    ]
    for num, name, is_perc, tuning, ch, ech, inst, evs, trp in specs:
        t = Track(song, number=num, name=name, isPercussionTrack=is_perc)
        t.strings = [GuitarString(i + 1, p) for i, p in enumerate(tuning)]
        t.channel = MidiChannel(channel=ch, effectChannel=ech, instrument=inst)
        t.measures = []
        render_track(song, t, evs, trp)
        song.tracks.append(t)

    # Lyrics on track 5 (Voice)
    lyr = Lyrics(trackChoice=5)
    lyr.lines = [LyricLine(startingMeasure=1, lyrics=" ".join(LYRIC_SYLLABLES))]
    for _ in range(4):
        lyr.lines.append(LyricLine(startingMeasure=1, lyrics=""))
    song.lyrics = lyr

    gp.write(song, GP5_PATH)
    print(f"Wrote {GP5_PATH}")

# ---------------------------------------------------------------------------
# 11. Full Read-Back Verification (Agensi Skill Checklist)
# ---------------------------------------------------------------------------
def verify_gp5(path):
    s = gp.parse(path)
    print(f"=== READ-BACK VERIFICATION: {s.title} ===")
    print(f"Tempo: {s.tempo} BPM | Bars: {len(s.measureHeaders)} | Tracks: {len(s.tracks)}")
    total_sec = len(s.measureHeaders) * 4.0 / s.tempo * 60.0
    print(f"Duration: {int(total_sec//60)}:{total_sec%60:04.1f}")

    # 1. Bar duration check & markers
    markers = []
    for mi, h in enumerate(s.measureHeaders):
        if h.marker and h.marker.title:
            markers.append((mi + 1, h.marker.title))
    print("Markers:", markers)

    # Extract pitched spans for overlap/rub/scale/fret/bass checks
    # span = (start_tick, end_tick, midi_pitch, track_name, bar_num, is_on_beat)
    track_spans = {}
    out_of_key = []
    same_str_collisions = 0

    for t in s.tracks:
        spans = []
        max_fret = 0
        min_fret = 99
        max_stretch = 0
        max_fast_jump = 0
        prev_str_fret = {}
        tuning = [st.value for st in t.strings]

        for mi, meas in enumerate(t.measures):
            h = s.measureHeaders[mi]
            expected_ticks = int(h.timeSignature.numerator * (3840 // h.timeSignature.denominator.value))
            bar_ticks = 0
            for beat in meas.voices[0].beats:
                dt = beat.duration.time
                abs_start = h.start + bar_ticks
                if beat.status == BeatStatus.normal and beat.notes:
                    strs = [n.string for n in beat.notes]
                    if len(strs) != len(set(strs)):
                        same_str_collisions += 1
                    frets = [n.value for n in beat.notes if n.type != NoteType.dead]
                    if not t.isPercussionTrack and frets:
                        max_fret = max(max_fret, max(frets))
                        min_fret = min(min_fret, min(frets))
                        nz = [f for f in frets if f > 0]
                        if len(nz) >= 2:
                            max_stretch = max(max_stretch, max(nz) - min(nz))
                    for n in beat.notes:
                        if t.isPercussionTrack or n.type == NoteType.dead:
                            continue
                        midi = tuning[n.string - 1] + n.value + t.offset
                        if (midi % 12) not in F_DORIAN_PCS:
                            out_of_key.append((t.name, mi + 1, midi, PC_NAMES[midi % 12]))
                        if n.type == NoteType.tie and spans:
                            # extend matching pitch span
                            for k in range(len(spans) - 1, -1, -1):
                                if spans[k][2] == midi and spans[k][1] == abs_start:
                                    spans[k] = (spans[k][0], abs_start + dt, midi, t.name, spans[k][4], spans[k][5])
                                    break
                        else:
                            on_beat = (bar_ticks % 960 == 0)
                            spans.append((abs_start, abs_start + dt, midi, t.name, mi + 1, on_beat))
                            # fast same-string jump check (<= 8th note apart)
                            if n.string in prev_str_fret:
                                p_tick, p_fret = prev_str_fret[n.string]
                                if abs_start - p_tick <= 480:
                                    max_fast_jump = max(max_fast_jump, abs(n.value - p_fret))
                            prev_str_fret[n.string] = (abs_start, n.value)
                bar_ticks += dt
            assert bar_ticks == expected_ticks, f"Bar {mi+1} on {t.name}: {bar_ticks} != {expected_ticks}"

        if not t.isPercussionTrack:
            track_spans[t.name] = spans
            print(f"  {t.name:14s}: frets {min_fret}-{max_fret}, max_stretch={max_stretch}, max_fast_jump={max_fast_jump}, notes={len(spans)}")

    assert same_str_collisions == 0, f"Same-string collisions: {same_str_collisions}"
    assert len(out_of_key) == 0, f"Out-of-key notes: {out_of_key[:10]}"
    print("Scale check: 0 notes outside F Dorian. Same-string collisions: 0.")

    # 2. Lyrics syllable == sung note count check
    voice_notes = len(track_spans["Voice"])
    lyr_text = s.lyrics.lines[0].lyrics
    lyr_syls = count_syllables(lyr_text)
    print(f"Lyrics check: {len(lyr_syls)} syllables vs {voice_notes} sung notes")
    assert len(lyr_syls) == voice_notes, f"Lyric mismatch: {len(lyr_syls)} != {voice_notes}"

    # 3. Semitone & maj7 rub check across ALL pitched track pairs (close & compound)
    names = list(track_spans.keys())
    rubs = []
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            s1, s2 = track_spans[names[i]], track_spans[names[j]]
            # Two-pointer sweep
            for a0, a1, p1, tn1, b1, _ in s1:
                for b0, b1t, p2, tn2, b2, _ in s2:
                    if b1t <= a0:
                        continue
                    if b0 >= a1:
                        break
                    diff = abs(p1 - p2) % 12
                    if diff in (1, 11):
                        rubs.append((b1, tn1, PC_NAMES[p1 % 12], tn2, PC_NAMES[p2 % 12]))
    print(f"Semitone/maj7 rub check: {len(rubs)} rubs")
    assert len(rubs) == 0, f"Found rubs: {rubs[:10]}"

    # 4. Bass checks: on-beat root/5th, off-beat stepwise, >= 4th (5 semitones) below chords/lead
    bass_spans = track_spans["Funk Bass"]
    onbeat_bad = []
    passing_bad = []
    passing_count = 0
    for idx, (a0, a1, midi, _, bnum, on_beat) in enumerate(bass_spans):
        ch = BARS[bnum - 1]["chord"]
        pc = midi % 12
        is_r5 = pc in (CHORDS[ch]["root"], CHORDS[ch]["fifth"])
        if on_beat and not is_r5:
            onbeat_bad.append((bnum, PC_NAMES[pc], ch))
        if not on_beat and not is_r5:
            passing_count += 1
            if idx + 1 < len(bass_spans):
                nxt_midi = bass_spans[idx + 1][2]
                if abs(nxt_midi - midi) not in (1, 2):
                    passing_bad.append((bnum, midi, nxt_midi))
    print(f"Bass check: on-beat non-R/5={len(onbeat_bad)}, off-beat passing={passing_count}, non-stepwise={len(passing_bad)}")
    assert len(onbeat_bad) == 0, f"On-beat bass violations: {onbeat_bad[:10]}"
    assert len(passing_bad) == 0, f"Non-stepwise bass passing: {passing_bad[:10]}"

    # Bass gap check against Funk Guitar, Rhodes Piano, Lead Synth
    min_gap = 999
    gap_bad = []
    for upper_name in ("Funk Guitar", "Rhodes Piano", "Lead Synth"):
        for a0, a1, pb, _, bnum, _ in bass_spans:
            for u0, u1, pu, _, _, _ in track_spans[upper_name]:
                if u1 <= a0: continue
                if u0 >= a1: break
                gap = pu - pb
                if gap < min_gap:
                    min_gap = gap
                if gap < 5:
                    gap_bad.append((bnum, upper_name, pb, pu, gap))
    print(f"Bass register gap check: min gap={min_gap} semitones, <5 violations={len(gap_bad)}")
    assert len(gap_bad) == 0, f"Bass gap violations: {gap_bad[:10]}"

    # 5. Positional verification: 3v4 polymeter attacks & Bridge triplet attacks
    for pc_label, b_start in [("Pre-Chorus 1", SEC["Pre-Chorus 1"]), ("Pre-Chorus 2", SEC["Pre-Chorus 2"])]:
        attacks = []
        t0 = s.measureHeaders[b_start].start
        for a0, a1, p, _, bn, _ in track_spans["Rhodes Piano"]:
            if b_start + 1 <= bn <= b_start + 3:
                slot = (a0 - t0) // 240
                if not attacks or attacks[-1] != slot:
                    attacks.append(slot)
        diffs = [attacks[i+1] - attacks[i] for i in range(len(attacks)-1)]
        print(f"{pc_label} 3v4 Rhodes attacks (slots): {attacks} | diffs: {set(diffs)}")
        assert set(diffs) == {3}, f"Expected constant 3-slot spacing in {pc_label}, got {diffs}"

    # Bridge triplet check
    for bi in range(SEC["Bridge"], SEC["Bridge"] + 6):
        beats = s.tracks[1].measures[bi].voices[0].beats  # Rhodes
        durs = [(b.duration.value, b.duration.tuplet.enters, b.duration.tuplet.times) for b in beats]
        print(f"  Bridge bar {bi+1} Rhodes tuplets: {len(durs)} beats -> {durs[0]}")

    # 6. Drum variety check
    drum_sigs = []
    for meas in s.tracks[5].measures:
        sig = tuple(
            (b.duration.time, tuple(sorted(n.value for n in b.notes)) if b.status == BeatStatus.normal else ())
            for b in meas.voices[0].beats
        )
        drum_sigs.append(sig)
    distinct_drums = len(set(drum_sigs))
    max_run = cur_run = 1
    for i in range(1, len(drum_sigs)):
        if drum_sigs[i] == drum_sigs[i - 1]:
            cur_run += 1
            max_run = max(max_run, cur_run)
        else:
            cur_run = 1
    print(f"Drums variety: {distinct_drums} distinct bars out of {len(drum_sigs)}, longest identical run = {max_run}")


    # 7. Print sample bars from parsed file to confirm material
    print("Sample parsed bars:")
    for ti, bnum in [(0, 5), (0, 13), (1, 57), (2, 3), (3, 49), (4, 17), (5, 17)]:
        t = s.tracks[ti]
        m = t.measures[bnum - 1]
        bs = []
        for bt in m.voices[0].beats:
            if bt.status == BeatStatus.rest:
                bs.append(f"R({bt.duration.value})")
            else:
                ns = [f"s{n.string}f{n.value}{'(x)' if n.type==NoteType.dead else ('~' if n.type==NoteType.tie else '')}" for n in bt.notes]
                bs.append(f"{'+'.join(ns)}({bt.duration.value})")
        print(f"  {t.name} bar {bnum}: {' '.join(bs[:10])}")
    print("=== ALL VERIFICATION CHECKS PASSED ===")

if __name__ == "__main__":
    build_song()
    verify_gp5(GP5_PATH)
