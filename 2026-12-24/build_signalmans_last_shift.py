#!/usr/bin/env python3
"""The Signalman's Last Shift - original composition written from scratch for 2026-12-24.
Run:  python3 -B build_signalmans_last_shift.py
Grid: 16 sixteenth slots per 4/4 bar. Quarter-note triplets (3:2) are placed as tuplet beats on a
fractional-slot timeline (one quarter-note triplet = 8/3 slots)."""
import os
import guitarpro as gp
from guitarpro import (Song, MeasureHeader, Measure, Track, GuitarString, MidiChannel, Beat, Duration,
                       Note, NoteType, BeatStatus, Marker, Tuplet)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "01_The_Signalmans_Last_Shift_prog-alt-rock_D-dorian_drop-D.gp5")
TEMPO = 116
QT = 8.0 / 3.0          # slots per quarter-note triplet

# ------------------------------------------------------------------ form
SECTIONS = [("Intro", 4), ("Verse 1", 12), ("Pre-Chorus 1", 8), ("Chorus 1", 8), ("Verse 2", 12),
            ("Pre-Chorus 2", 4), ("Chorus 2", 8), ("Bass vs Guitar Trade", 8), ("Bridge", 8),
            ("Climax Chorus", 8), ("Outro", 7)]
SEC_OF, SEC_START = [], {}
for name, n in SECTIONS:
    SEC_START[name] = len(SEC_OF) + 1
    SEC_OF += [name] * n
NB = len(SEC_OF)
assert NB == 87
def k_of(b):
    return b - SEC_START[SEC_OF[b - 1]] + 1
def b0(b):
    return (b - 1) * 16.0

# ------------------------------------------------------------------ harmony: D Dorian (D E F G A B C)
CH = {}
def setch(a, seq):
    for i, c in enumerate(seq):
        CH[a + i] = c
setch(1,  ["Dm7", "Dm7", "F6", "C"])                                         # Intro
setch(5,  ["Dm7", "Dm7", "F6", "C", "Dm7", "Am7", "F6", "G", "Dm7", "Dm7", "F6", "C"])   # Verse 1
setch(17, ["Dm7", "F6", "C", "Am7", "Dm7", "F6", "G", "Dm7"])                 # Pre-Chorus 1
setch(25, ["Dm7", "G", "C", "Am7", "Dm7", "G", "F6", "C"])                    # Chorus 1
setch(33, ["Dm7", "F6", "C", "Am7", "Dm7", "F6", "G", "Em7", "Dm7", "F6", "C", "G"])     # Verse 2
setch(45, ["Dm7", "F6", "G", "Dm7"])                                         # Pre-Chorus 2
setch(49, ["Dm7", "G", "C", "Am7", "Dm7", "G", "F6", "C"])                    # Chorus 2
setch(57, ["Dm7", "Dm7", "F6", "F6", "C", "C", "G", "G"])                     # Trade
setch(65, ["Dm7", "F6", "C", "Am7", "Dm7", "G", "Em7", "Dm7"])                # Bridge
setch(73, ["Dm7", "G", "C", "Am7", "Dm7", "G", "F6", "C"])                    # Climax Chorus
setch(81, ["Dm7", "F6", "C", "G", "Dm7", "Dm7", "Dm7"])                       # Outro
assert len(CH) == 87 and set(CH) == set(range(1, 88))

DORIAN = {2, 4, 5, 7, 9, 11, 0}
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def midi(nm):
    return PC[nm[0]] + 12 * (int(nm[-1]) + 1)

# Notes that never form a semitone or maj7 with any tone of the chord (used for melody, ostinato, fills)
SAFE = {"Dm7": "DFGAC", "F6": "DFGAC", "G": "DEFGAB", "Em7": "DEGAB", "C": "DEGAC", "Am7": "DEGAC"}

RG_TUNE = [64, 59, 55, 50, 45, 38]     # Drop D
BS_TUNE = [43, 38, 33, 26]            # Drop D bass
KEYS_TUNE = [64, 59, 55, 50, 45, 40]
VOX_TUNE = [76, 71, 67, 62, 57, 52]

# Rhythm guitar voicings (lowest note >= A2 = 45, so bass on D2 = 38 stays a 4th + below)
RG_VOX = {"Dm7": [(4, 0), (3, 2), (2, 1), (1, 1)],     # D3 A3 C4 F4
          "F6":  [(4, 3), (3, 2), (2, 1), (1, 1)],     # F3 A3 C4 F4
          "G":   [(4, 5), (3, 4), (2, 3)],             # G3 B3 D4
          "C":   [(4, 5), (3, 5), (2, 5), (1, 3)],     # G3 C4 E4 G4
          "Am7": [(4, 7), (3, 5), (2, 5), (1, 3)],     # A3 C4 E4 G4
          "Em7": [(4, 2), (3, 2), (2, 3), (1, 3)]}     # E3 A3 D4 G4
# Keys: upper-structure voicings, every note >= C4 (60)
KEYS_VOX = {"Dm7": [(3, 5), (2, 3), (1, 1)],           # C4 D4 F4
            "F6":  [(3, 5), (2, 3), (1, 1)],           # C4 D4 F4
            "G":   [(3, 7), (2, 3), (1, 3)],           # D4 D4 G4 -> duplicate pitch, re-voice
            "C":   [(3, 7), (2, 5), (1, 3)],           # D4 E4 G4
            "Am7": [(3, 7), (2, 5), (1, 3)],           # D4 E4 G4
            "Em7": [(3, 7), (2, 3), (1, 3)]}           # D4 D4 G4 -> re-voice
KEYS_VOX["G"] = [(3, 7), (2, 5), (1, 3)]               # D4 E4 G4
KEYS_VOX["Em7"] = [(3, 7), (2, 3), (1, 7)]             # D4 D4 G4 -> see below

def pitches(tune, voicing):
    return [tune[s - 1] + f for s, f in voicing]

# lead fingering: higher register, positions around frets 7-15
LEAD_POS = {}
for st in (1, 2, 3):
    for fr in range(0, 20):
        p = RG_TUNE[st - 1] + fr
        if p % 12 in DORIAN and 62 <= p <= 81:
            LEAD_POS.setdefault(p, []).append((st, fr))
VOX_POS = {}
for st in range(1, 7):
    for fr in range(0, 17):
        p = VOX_TUNE[st - 1] + fr
        if p % 12 in DORIAN:
            VOX_POS.setdefault(p, []).append((st, fr))
def finger(pos, p, prev, target):
    c = pos[p]
    if prev is None:
        return min(c, key=lambda sf: abs(sf[1] - target))
    return min(c, key=lambda sf: (abs(sf[1] - prev[1]), sf[0] != prev[0]))

# ------------------------------------------------------------------ event lists
RG, LG, KY, BS, VO, DR = [], [], [], [], [], []
def put(lst, b, slot, length, notes, vel, **kw):
    e = dict(start=b0(b) + slot, length=float(length), notes=notes, vel=vel)
    e.update(kw); lst.append(e)

# ================================================================== RHYTHM GUITAR
# X accent full chord 111 | x medium full chord 79 | o soft 2-string strum 47 | p palm-muted chug 79 |
# d dead-note chuck 79 | D loud dead chuck 111 | g soft dead chuck 47 | '-' ring | '.' rest
def rg_pattern(b, pat, accent_vel=111):
    ch = CH[b]; full = RG_VOX[ch]; low = full[:3]; soft2 = full[-2:]
    i, named = 0, False
    while i < 16:
        c = pat[i]
        if c in "-. ":
            i += 1; continue
        j = i + 1
        while j < 16 and pat[j] == "-":
            j += 1
        ln, kw = j - i, {}
        if c == "X":
            notes = [(s, f, "normal") for s, f in full]; vel = accent_vel; kw["accent"] = True
        elif c == "x":
            notes = [(s, f, "normal") for s, f in full]; vel = 79
        elif c == "o":
            notes = [(s, f, "normal") for s, f in soft2]; vel = 47
        elif c == "p":
            notes = [(s, f, "normal") for s, f in low]; vel = 79; kw["palm"] = True
        elif c in "dDg":
            notes = [(s, f, "dead") for s, f in low]; vel = {"d": 79, "D": 111, "g": 47}[c]
            ln = 1; kw["stacc"] = True
        else:
            raise ValueError((b, pat, c))
        if not named and c in "Xxp":
            kw["text"] = ch; named = True
        put(RG, b, i, ln, notes, vel, **kw)
        i += ln

INTRO_RG = ["p--- ---- d... p---", "p--. p... d... p-p.", "X--- --o. d... x---", "p-p. ..d. X--- ..x."]
VERSE_RG = ["p--. ..o. d... X---", "p-p. ..d. .o.. x-d.", "..p. d..o X--- ..d.", "p... .od. ..p. x-D."]
VERSE2_RG = ["x--. ..o. d... X---", "p-p. ..d. .o.. X-d.", "..x. d..o X--- ..D.", "x... .od. ..p. X-D."]
PRE_RG = ["X--x --d- x--X --d-", "X-d- x-d- X-d- x-dD", "X--x d--x --X- d-xd", "X-xd -x-d X-d- x-D-"]
CHOR_RG = ["X--x --o- X--x --d-", "X-x- d-o- X-x- d-D-", "X--x d-x- X--o d-x-", "X-xd x-X- -xd- x-D-"]
CLIMAX_RG = ["X-x- x-o- X-x- d-D-", "X--x X-o- x--X d-x-", "X-xd x-X- d-x- X-D-", "X-x- d-o- X-xd x-D-"]
TRADE_GTR = ["X.dx .Xd. x.D. Xd..", "X..d X.d. xD.. X.d."]
STOP = "X-d- x-d- .... ...."        # stop-time punch: hits on beats 1-2, silence on beats 3-4

for b in range(1, 88):
    s, k = SEC_OF[b - 1], k_of(b)
    if s == "Intro":
        rg_pattern(b, INTRO_RG[k - 1], 95 if k < 3 else 111)
    elif s == "Verse 1":
        rg_pattern(b, VERSE_RG[(k - 1) % 4])
    elif s == "Verse 2":
        rg_pattern(b, (VERSE_RG if k <= 6 else VERSE2_RG)[(k - 1) % 4])
    elif s in ("Pre-Chorus 1", "Pre-Chorus 2"):
        n = 8 if s == "Pre-Chorus 1" else 4
        rg_pattern(b, STOP if k == n else PRE_RG[(k - 1) % 4])
    elif s in ("Chorus 1", "Chorus 2"):
        rg_pattern(b, CHOR_RG[(k - 1) % 4])
    elif s == "Climax Chorus":
        rg_pattern(b, CLIMAX_RG[(k - 1) % 4])
    elif s == "Bass vs Guitar Trade":
        if k % 2 == 0:
            rg_pattern(b, TRADE_GTR[(k // 2 - 1) % 2])
    elif s == "Bridge":
        if k == 8:
            rg_pattern(b, STOP)
        elif k <= 4:
            rg_pattern(b, "X------- x-------" if k % 2 else "X------- ----x---")
        else:
            rg_pattern(b, "X--- x--- X--- x---" if k % 2 else "X--- x--- X--- --D-")
    elif s == "Outro":
        rg_pattern(b, ["X--x --o- X--x --d-", "X-x- d-o- X-x- ..D-", "X--- --o. d... x---", "p--. ..o. d... x---",
                       "p--. .... d... ....", "X------- ----o-..", "X---------------"][k - 1], 95 if k >= 5 else 111)

# ================================================================== LEAD GUITAR
LEAD_PREV = [None]
def lead_line(b, notes, vel=95, **kw):
    for nm, sl, ln in notes:
        p = midi(nm); sf = finger(LEAD_POS, p, LEAD_PREV[0], 10); LEAD_PREV[0] = sf
        put(LG, b, sl, ln, [(sf[0], sf[1], "normal")], vel, **kw)

def lead_trip(b, items, vel=95):
    """items: list of (pitch-name or None, start-index in quarter-note triplets, length in triplets)"""
    for nm, idx, ln in items:
        if nm is None:
            continue
        p = midi(nm); sf = finger(LEAD_POS, p, LEAD_PREV[0], 10); LEAD_PREV[0] = sf
        put(LG, b, idx * QT, ln * QT, [(sf[0], sf[1], "normal")], vel, trip=True)

# Main theme (signal-lamp motif): rise D-F-G-A, Dorian-6th peak B, fall A-G-F; phrased A B A C
THEME_A = [("D4", 0, 2), ("F4", 2, 2), ("G4", 4, 2), ("A4", 6, 2), ("C5", 8, 3), ("A4", 11, 1), ("G4", 12, 4)]   # peak on C (colour tone over Dm/F6, rub-free)
def theme_bars(b1, b2, vel, chords_ok=("Dm7", "F6")):
    lead_line(b1, THEME_A, vel)
# Intro statement
lead_line(2, [("D4", 8, 2), ("F4", 10, 2), ("G4", 12, 4)], 79)                      # pickup of the motif
lead_line(3, [("A4", 0, 2), ("C5", 2, 3), ("A4", 5, 1), ("G4", 6, 2), ("F4", 8, 4), ("D4", 12, 2), ("F4", 14, 2)], 95)
lead_line(4, [("G4", 0, 2), ("A4", 2, 2), ("G4", 4, 4), ("E4", 8, 2), ("D4", 10, 6)], 95)

# ================================================================== KEYS
def keys_chord(b, slot, ln, vel, ch=None):
    ch = ch or CH[b]
    put(KY, b, slot, ln, [(s, f, "normal") for s, f in KEYS_VOX[ch]], vel)
KEYS_POS = {}
for st in range(1, 7):
    for fr in range(0, 20):
        KEYS_POS.setdefault(KEYS_TUNE[st - 1] + fr, []).append((st, fr))
def keys_note(b, slot, ln, nm, vel):
    p = midi(nm)
    c = [sf for sf in KEYS_POS[p] if sf[1] <= 17]
    st, fr = min(c, key=lambda sf: (sf[0] != 2 and sf[0] != 1, sf[1]))
    put(KY, b, slot, ln, [(st, fr, "normal")], vel)
def keys_trip(b, idx, ln, nm, vel):
    p = midi(nm)
    c = [sf for sf in KEYS_POS[p] if sf[1] <= 17]
    st, fr = min(c, key=lambda sf: (sf[0] != 2 and sf[0] != 1, sf[1]))
    put(KY, b, idx * QT, ln * QT, [(st, fr, "normal")], vel, trip=True)

# ================================================================== BASS
BASS_PREV = [None]
def bass_pos(p):
    c = [(st, p - BS_TUNE[st - 1]) for st in range(1, 5) if 0 <= p - BS_TUNE[st - 1] <= 15]
    prev = BASS_PREV[0]
    if prev is None:
        return min(c, key=lambda x: x[1])
    return min(c, key=lambda x: (x[0] == prev[0] and abs(x[1] - prev[1]) > 4, abs(x[1] - prev[1]), x[1]))
def bass_note(b, slot, ln, p, vel=95, dead=False, trip=False):
    if dead:
        c = [(st, p - BS_TUNE[st - 1]) for st in range(1, 5) if 0 <= p - BS_TUNE[st - 1] <= 15]
        st, fr = min(c, key=lambda x: x[1])
        put(BS, b, slot, 1, [(st, fr, "dead")], vel, stacc=True, trip=trip); return
    sf = bass_pos(p); BASS_PREV[0] = sf
    put(BS, b, slot, ln, [(sf[0], sf[1], "normal")], vel, trip=trip)

# bass roots kept low: D1 F1 G1 A1 C2 E1  (all <= C2 = 36)
ROOT = {"Dm7": midi("D1"), "F6": midi("F1"), "G": midi("G1"), "C": midi("C2"), "Am7": midi("A1"), "Em7": midi("E1")}
FIFTH = {c: ROOT[c] + 7 for c in ROOT}
def octave_of(p):
    return p + 12

# stepwise diatonic approach into the NEXT bar's root, chosen rub-free for the chord sounding now
def approach(b):
    nxt = CH[b + 1] if b < 87 else CH[b]
    cur = CH[b]
    tgt = ROOT[nxt]
    chord_pcs = {"Dm7": {2, 5, 9, 0}, "F6": {5, 9, 0, 2}, "G": {7, 11, 2}, "C": {0, 4, 7}, "Am7": {9, 0, 4, 7},
                 "Em7": {4, 7, 11, 2}}[cur]
    for cand in (tgt - 2, tgt + 2, tgt - 1, tgt + 1, tgt - 3, tgt + 3):
        if cand % 12 not in DORIAN or cand < midi("D1") or cand > midi("D2"):
            continue
        if any((cand - cp) % 12 in (1, 11) for cp in chord_pcs):
            continue
        if cand == ROOT[cur]:
            continue
        return cand
    return FIFTH[cur]

# ================================================================== VOICE
VOX_PREV = [None]
LYRIC_LINES = []
SUNG_EXPECTED = [0]
def sing(b, slot, notes, text, vel=95):
    syl = [x for x in text.replace("-", " ").split() if x]
    assert len(syl) == len(notes), (b, text, len(syl), len(notes))
    LYRIC_LINES.append(text); SUNG_EXPECTED[0] += len(notes)
    for nm, ln in notes:
        p = midi(nm); sf = finger(VOX_POS, p, VOX_PREV[0], 5); VOX_PREV[0] = sf
        put(VO, b, slot, ln, [(sf[0], sf[1], "normal")], vel)
        slot += ln
def sing_trip(b, idx, notes, text, vel=95):
    """quarter-note-triplet singing: notes = list of (pitch, length in triplets)"""
    syl = [x for x in text.replace("-", " ").split() if x]
    assert len(syl) == len(notes), (b, text, len(syl), len(notes))
    LYRIC_LINES.append(text); SUNG_EXPECTED[0] += len(notes)
    for nm, ln in notes:
        p = midi(nm); sf = finger(VOX_POS, p, VOX_PREV[0], 5); VOX_PREV[0] = sf
        put(VO, b, idx * QT, ln * QT, [(sf[0], sf[1], "normal")], vel, trip=True)
        idx += ln

# ---- Verse 1
sing(5, 0, [("D4", 2), ("F4", 2), ("A4", 4), ("G4", 2), ("F4", 2), ("D4", 4)], "Snow on the tim-ber stairs")
sing(6, 2, [("F4", 2), ("G4", 2), ("A4", 2), ("G4", 2), ("F4", 2), ("D4", 4)], "Ot-to climbs up a-lone")
sing(7, 0, [("F4", 2), ("A4", 2), ("C5", 4), ("A4", 2), ("G4", 2), ("F4", 4)], "One last De-cem-ber shift")
sing(8, 2, [("E4", 2), ("G4", 2), ("A4", 2), ("G4", 2), ("E4", 2), ("D4", 2), ("C4", 4)], "the brass key cold in his hand")
sing(9, 0, [("D4", 2), ("F4", 2), ("A4", 4), ("G4", 2), ("F4", 4), ("D4", 2)], "Le-vers of i-ron wait")
sing(10, 4, [("A4", 2), ("G4", 2), ("E4", 2), ("D4", 2), ("E4", 4)], "for the mid-night mail")
sing(11, 0, [("F4", 2), ("A4", 2), ("C5", 2), ("A4", 2), ("G4", 4), ("F4", 4)], "Down the cleared spur it comes")
sing(12, 2, [("D4", 2), ("G4", 2), ("A4", 2), ("B4", 2), ("A4", 2), ("G4", 4)], "through the pines and the snow")
sing(13, 0, [("A4", 2), ("G4", 2), ("F4", 2), ("D4", 2), ("F4", 4), ("G4", 4)], "He pulls the hea-vy frame")
sing(14, 4, [("A4", 2), ("G4", 2), ("F4", 2), ("D4", 2), ("D4", 4)], "and the points swing true")
sing(15, 0, [("C5", 2), ("A4", 2), ("G4", 2), ("F4", 2), ("D4", 4), ("F4", 4)], "Red lamps fade in the pines")
sing(16, 2, [("E4", 2), ("G4", 2), ("A4", 2), ("G4", 4), ("E4", 4)], "then the night is still")
# ---- Pre-Chorus 1
sing(17, 0, [("D4", 2), ("F4", 2), ("A4", 2), ("C5", 2), ("A4", 4), ("G4", 4)], "The sig-nal lamp is green")
sing(18, 2, [("A4", 2), ("C5", 2), ("A4", 2), ("G4", 2), ("F4", 4), ("D4", 2)], "hold the line, hold it tight")
sing(19, 0, [("E4", 2), ("G4", 2), ("A4", 4), ("G4", 2), ("E4", 4)], "wheels are hum-ming near")
sing(20, 2, [("A4", 2), ("G4", 2), ("E4", 2), ("D4", 4), ("E4", 4)], "through the al-pine night")
sing(21, 0, [("D4", 2), ("F4", 2), ("A4", 2), ("D5", 4), ("C5", 2), ("A4", 4)], "One more pull, one more time")
sing(22, 2, [("A4", 2), ("C5", 2), ("A4", 2), ("G4", 2), ("F4", 4)], "route the train a-way")
sing(23, 0, [("B4", 4), ("A4", 2), ("G4", 2)], "Hold it now")
# ---- Chorus 1
sing(25, 0, [("D4", 2), ("F4", 2), ("A4", 2), ("D5", 4), ("C5", 2), ("A4", 2), ("G4", 2)], "Let the mid-night mail go through")
sing(26, 0, [("B4", 2), ("A4", 2), ("G4", 2), ("A4", 2), ("B4", 4), ("A4", 2), ("G4", 2)], "past the spur and in-to snow")
sing(27, 0, [("G4", 2), ("A4", 2), ("C5", 2), ("D5", 4), ("C5", 2), ("A4", 2), ("G4", 2)], "I will hold the i-ron true")
sing(28, 0, [("A4", 2), ("G4", 2), ("E4", 2), ("G4", 2), ("A4", 4), ("G4", 2), ("E4", 2)], "till the red lamps leave my view")
sing(29, 0, [("D5", 2), ("C5", 2), ("A4", 2), ("G4", 2), ("A4", 4), ("F4", 2), ("D4", 2)], "Hang the brass key on the wall")
sing(30, 0, [("B4", 2), ("A4", 2), ("G4", 2), ("A4", 2), ("B4", 4), ("A4", 2), ("G4", 2)], "this is my last shift of all")
sing(31, 0, [("A4", 2), ("C5", 2), ("D5", 4), ("C5", 2), ("A4", 2), ("G4", 2), ("F4", 2)], "Snow is fall-ing, soft and slow")
sing(32, 0, [("G4", 2), ("E4", 2), ("D4", 4), ("E4", 2), ("G4", 6)], "let the night mail go")
# ---- Verse 2
sing(33, 0, [("D4", 2), ("F4", 2), ("A4", 2), ("G4", 2), ("F4", 2), ("D4", 4)], "For-ty years in the box")
sing(34, 4, [("F4", 2), ("A4", 2), ("G4", 2), ("F4", 2), ("D4", 4)], "frost a-long the glass")
sing(35, 0, [("E4", 2), ("G4", 2), ("A4", 2), ("G4", 4), ("E4", 4)], "Ev-ery win-ter train")
sing(36, 2, [("A4", 2), ("G4", 2), ("E4", 2), ("D4", 2), ("E4", 4)], "I have watched it pass")
sing(37, 0, [("D4", 2), ("F4", 2), ("G4", 2), ("A4", 2), ("C5", 4), ("A4", 4)], "To-night the spur is clear")
sing(38, 2, [("A4", 2), ("C5", 2), ("A4", 2), ("G4", 2), ("F4", 2), ("D4", 4)], "the a-va-lanche is gone")
sing(39, 0, [("G4", 2), ("A4", 2), ("B4", 2), ("A4", 2), ("G4", 4), ("D4", 4)], "I set the road for them")
sing(40, 4, [("B4", 2), ("A4", 2), ("G4", 2), ("E4", 2), ("D4", 4)], "and I stand a-lone")
sing(41, 0, [("D4", 2), ("F4", 2), ("A4", 2), ("C5", 4), ("A4", 2), ("G4", 4)], "The clock leans to-ward twelve")
sing(42, 2, [("A4", 2), ("C5", 2), ("A4", 2), ("G4", 2), ("F4", 4), ("D4", 2)], "a whis-tle down the line")
sing(43, 0, [("E4", 2), ("G4", 2), ("A4", 2), ("G4", 2), ("E4", 2), ("D4", 2), ("E4", 4)], "My hand is on the le-ver")
sing(44, 2, [("G4", 2), ("A4", 2), ("B4", 2), ("A4", 2), ("G4", 4), ("D4", 2)], "the last time, it is mine")
# ---- Pre-Chorus 2
sing(45, 0, [("D4", 2), ("F4", 2), ("A4", 4), ("G4", 2), ("F4", 4)], "Hear it com-ing now")
sing(46, 2, [("A4", 2), ("C5", 2), ("A4", 2), ("G4", 2), ("F4", 4)], "through the fall-ing snow")
sing(47, 0, [("B4", 2), ("A4", 2), ("G4", 4), ("A4", 2), ("G4", 4)], "Hold, and let it pass")
# ---- Chorus 2
sing(49, 0, [("D4", 2), ("F4", 2), ("A4", 2), ("D5", 4), ("C5", 2), ("A4", 2), ("G4", 2)], "Let the mid-night mail go through")
sing(50, 0, [("B4", 2), ("A4", 2), ("G4", 2), ("A4", 2), ("B4", 4), ("A4", 2), ("G4", 2)], "past the spur and in-to snow")
sing(51, 0, [("G4", 2), ("A4", 2), ("C5", 2), ("D5", 4), ("C5", 2), ("A4", 2), ("G4", 2)], "I will hold the i-ron true")
sing(52, 0, [("A4", 2), ("G4", 2), ("E4", 2), ("G4", 2), ("A4", 4), ("G4", 2), ("E4", 2)], "till the red lamps leave my view")
sing(53, 0, [("D5", 2), ("C5", 2), ("A4", 2), ("G4", 2), ("A4", 4), ("F4", 2), ("D4", 2)], "Hang the brass key on the wall")
sing(54, 0, [("B4", 2), ("A4", 2), ("G4", 2), ("A4", 2), ("B4", 4), ("A4", 2), ("G4", 2)], "this is my last shift of all")
sing(55, 0, [("A4", 2), ("C5", 2), ("D5", 4), ("C5", 2), ("A4", 2), ("G4", 2), ("F4", 2)], "Watch the tail-lamps dis-ap-pear")
sing(56, 0, [("G4", 2), ("E4", 2), ("D4", 2), ("E4", 2), ("G4", 4), ("E4", 4)], "in-to the pines, track clear")
# ---- Bridge (quarter-note triplets, 6 per bar)
sing_trip(65, 0, [("D4", 1), ("F4", 1), ("A4", 2), ("G4", 2)], "Now the tail-lamps")
sing_trip(66, 0, [("A4", 1), ("C5", 1), ("A4", 1), ("G4", 1), ("F4", 2)], "van-ish in-to pines")
sing_trip(67, 1, [("G4", 1), ("A4", 1), ("C5", 1), ("G4", 2)], "hang up the key")
sing_trip(68, 0, [("A4", 1), ("G4", 1), ("E4", 2), ("D4", 2)], "the box is still")
sing_trip(69, 0, [("D4", 1), ("F4", 1), ("A4", 1), ("G4", 1), ("F4", 2)], "Snow keeps fall-ing down")
sing_trip(70, 0, [("B4", 1), ("A4", 1), ("G4", 2), ("D4", 2)], "on the still line")
sing_trip(71, 0, [("B4", 2), ("A4", 1), ("G4", 1), ("E4", 2)], "Last shift, last shift")
# ---- Climax Chorus
sing(73, 0, [("D4", 2), ("F4", 2), ("A4", 2), ("D5", 4), ("C5", 2), ("A4", 2), ("G4", 2)], "Let the mid-night mail go through")
sing(74, 0, [("B4", 2), ("A4", 2), ("G4", 2), ("A4", 2), ("B4", 4), ("A4", 2), ("G4", 2)], "past the spur and in-to snow")
sing(75, 0, [("G4", 2), ("A4", 2), ("C5", 2), ("D5", 4), ("C5", 2), ("A4", 2), ("G4", 2)], "I held the i-ron true, now")
sing(76, 0, [("A4", 2), ("G4", 2), ("E4", 2), ("G4", 2), ("A4", 4), ("G4", 2), ("E4", 2)], "till the red lamps left my view")
sing(77, 0, [("D5", 2), ("C5", 2), ("A4", 2), ("G4", 2), ("A4", 4), ("F4", 2), ("D4", 2)], "Brass key hangs up-on the wall")
sing(78, 0, [("B4", 2), ("A4", 2), ("G4", 2), ("A4", 2), ("B4", 4), ("A4", 2), ("G4", 2)], "this was my last shift of all")
sing(79, 0, [("A4", 2), ("C5", 2), ("D5", 4), ("C5", 2), ("A4", 2), ("G4", 2), ("F4", 2)], "Snow is fall-ing, soft and slow")
sing(80, 0, [("G4", 2), ("E4", 2), ("D4", 4), ("E4", 2), ("G4", 2), ("E4", 4)], "good-bye, mid-night mail, go")
# ---- Outro
sing(82, 4, [("A4", 2), ("G4", 2), ("F4", 4), ("D4", 4)], "Last shift is done")

print("part A defined", NB)

# ================================================================== POLYMETER (3 sixteenths vs 4/4)
# Keys play a dotted-eighth (3-sixteenth) ostinato; continuous phase across each pre-chorus.
POLY = {"Pre-Chorus 1": (17, 23), "Pre-Chorus 2": (45, 47)}
POLY_ATTACKS = {}
POLY_CYCLE = ["D5", "A4", "G4", "A4"]
for sname, (a, z) in POLY.items():
    n = 0; attacks = []
    t = b0(a)
    end = b0(z + 1)
    while t < end - 1e-9:
        bar = int(t // 16) + 1
        nm = POLY_CYCLE[n % 4]
        assert nm[0] in SAFE[CH[bar]]
        ln = min(3.0, end - t)
        keys_note(bar, t - b0(bar), ln, nm, 79 if n % 4 else 95)
        attacks.append((bar, round(t - b0(bar), 3)))
        t += 3.0; n += 1
    POLY_ATTACKS[sname] = attacks

# ================================================================== KEYS arrangement
for b in range(1, 88):
    s, k = SEC_OF[b - 1], k_of(b)
    if s == "Intro":
        keys_chord(b, 0, 16, 63)                                   # warm pad
    elif s in ("Verse 1", "Verse 2"):
        if s == "Verse 2" and k >= 9:
            keys_chord(b, 0, 6, 63); keys_chord(b, 8, 3, 63); keys_chord(b, 14, 2, 47)
        else:
            keys_chord(b, 0, 8, 63); keys_chord(b, 10, 4, 47)      # pad + soft off-beat stab
    elif s in ("Pre-Chorus 1", "Pre-Chorus 2"):
        n = 8 if s == "Pre-Chorus 1" else 4
        if k == n:
            keys_chord(b, 0, 2, 95); keys_chord(b, 4, 2, 79)       # stop-time punch
    elif s in ("Chorus 1", "Chorus 2", "Climax Chorus"):
        stabs = [(0, 3, 79), (6, 2, 95), (8, 3, 79), (14, 2, 95)] if k % 2 else [(0, 3, 79), (4, 2, 63), (8, 3, 79), (12, 2, 79)]
        if s == "Climax Chorus":
            stabs = [(0, 2, 95), (3, 1, 63), (6, 2, 95), (8, 2, 95), (11, 1, 63), (14, 2, 95)]
        for sl, ln, v in stabs:
            keys_chord(b, sl, ln, v)
    elif s == "Bass vs Guitar Trade":
        if k % 2 == 0:
            keys_chord(b, 8, 3, 63); keys_chord(b, 14, 2, 47)
    elif s == "Outro":
        if k <= 4:
            keys_chord(b, 0, 6, 63); keys_chord(b, 8, 6, 47)
        else:
            keys_chord(b, 0, 16 if k == 7 else 12, 47)

# Bridge: keys swell in quarter-note triplets (slow triplets), safe tones only, high register
BRIDGE_KEYS = {65: ["A4", "C5", "D5", "C5", "A4", "G4"], 66: ["A4", "C5", "D5", "C5", "A4", "F4"],
               67: ["G4", "A4", "C5", "D5", "C5", "A4"], 68: ["A4", "G4", "E4", "G4", "A4", "E4"],
               69: ["A4", "C5", "D5", "F5", "D5", "C5"], 70: ["B4", "D5", "G5", "D5", "B4", "A4"],
               71: ["B4", "D5", "E5", "D5", "B4", "A4"]}
for b, seq in BRIDGE_KEYS.items():
    for i, nm in enumerate(seq):
        assert nm[0] in SAFE[CH[b]], (b, nm)
        keys_trip(b, i, 1, nm, 63 + 8 * (i % 3))
keys_chord(72, 0, 2, 95); keys_chord(72, 4, 2, 79)

# ================================================================== LEAD GUITAR arrangement
# Verses: lead answers in the gaps after sung phrases (call and response)
lead_line(6, [("A4", 12, 2), ("C5", 14, 2)], 79)
lead_line(8, [("G4", 12, 2), ("E4", 14, 2)], 79)
lead_line(10, [("E4", 12, 2), ("G4", 14, 2)], 79)
lead_line(12, [("B4", 12, 2), ("A4", 14, 2)], 79)
lead_line(14, [("A4", 12, 2), ("G4", 14, 1), ("F4", 15, 1)], 79)
lead_line(16, [("G4", 10, 2), ("E4", 12, 4)], 79)
lead_line(34, [("A4", 12, 2), ("C5", 14, 2)], 79)
lead_line(36, [("G4", 12, 2), ("E4", 14, 2)], 79)
lead_line(38, [("A4", 12, 2), ("G4", 14, 2)], 79)
lead_line(40, [("B4", 12, 2), ("D5", 14, 2)], 79)
lead_line(42, [("C5", 12, 2), ("A4", 14, 2)], 79)
lead_line(44, [("B4", 12, 1), ("A4", 13, 1), ("G4", 14, 2)], 79)
# Pre-choruses: lead plays rising chord tones on the quarters (the 4/4 pulse) over the keys' 3-ostinato
PRE_LEAD = {17: ["D5", "F5", "A4", "C5"], 18: ["C5", "A4", "G4", "F4"], 19: ["G4", "A4", "C5", "E5"],
            20: ["E5", "D5", "C5", "A4"], 21: ["D5", "F5", "A5", "F5"], 22: ["C5", "A4", "G4", "F4"],
            23: ["B4", "D5", "A4", "G4"], 45: ["D5", "F5", "A4", "C5"], 46: ["C5", "A4", "G4", "F4"],
            47: ["B4", "A4", "G4", "D5"]}
for b, seq in PRE_LEAD.items():
    for i, nm in enumerate(seq):
        assert nm[0] in SAFE[CH[b]], (b, nm)
        lead_line(b, [(nm, 4 * i, 3)], 79)
# Choruses: lead doubles the hook an octave? keep counter-lines in gaps: sustained top notes + fills at bar ends
CHORUS_LEAD = {26: [("D5", 14, 2)], 28: [("E5", 14, 2)], 30: [("D5", 14, 2)], 32: [("E5", 12, 2), ("D5", 14, 2)],
               50: [("D5", 14, 2)], 52: [("E5", 14, 2)], 54: [("D5", 14, 2)], 56: [("G5", 12, 2), ("E5", 14, 2)],
               74: [("D5", 14, 2)], 76: [("E5", 14, 2)], 78: [("D5", 14, 2)], 80: [("G5", 12, 2), ("E5", 14, 2)]}
for b, lst in CHORUS_LEAD.items():
    for nm, sl, ln in lst:
        assert nm[0] in SAFE[CH[b]], (b, nm)
    lead_line(b, lst, 95)
# Trade: lead silent (rhythm guitar answers the bass)
# Bridge: lead in quarter-note triplets, answering the vocal (slow triplets)
lead_trip(66, [("D5", 4, 1), ("C5", 5, 1)], 95)
lead_trip(68, [("E5", 4, 1), ("D5", 5, 1)], 95)
lead_trip(69, [("A4", 0, 1), ("C5", 1, 1), ("D5", 2, 1), ("F5", 3, 1), ("D5", 4, 2)], 95)
lead_trip(70, [("B4", 0, 1), ("D5", 1, 1), ("G5", 2, 2), ("D5", 4, 1), ("B4", 5, 1)], 95)
lead_trip(71, [("B4", 0, 2), ("A4", 2, 1), ("G4", 3, 1), ("E4", 4, 2)], 95)
lead_trip(72, [], 95)
lead_line(72, [("A4", 0, 2), ("G4", 4, 2)], 79)
# Outro: theme returns
lead_line(81, THEME_A, 95)
lead_line(82, [("A4", 0, 2), ("G4", 2, 2), ("F4", 4, 4), ("D4", 8, 2), ("F4", 10, 2), ("G4", 12, 4)], 95)
lead_line(83, [("A4", 0, 3), ("G4", 3, 1), ("E4", 4, 4), ("D4", 8, 2), ("E4", 10, 2), ("G4", 12, 4)], 95)
lead_line(84, [("A4", 0, 2), ("B4", 2, 2), ("A4", 4, 4), ("G4", 8, 8)], 95)
lead_line(85, [("F4", 0, 4), ("D4", 4, 12)], 79)
lead_line(86, [("D4", 0, 16)], 63)
lead_line(87, [("D4", 0, 16)], 63)

# ================================================================== BASS arrangement
def bass_bar(b):
    s, k = SEC_OF[b - 1], k_of(b)
    ch = CH[b]; r = ROOT[ch]; f = FIFTH[ch]; oc = octave_of(r)
    if oc > midi("A2"):
        oc = r
    nxt_app = approach(b)
    if s == "Intro":
        if k == 1:
            bass_note(b, 0, 8, r, 79); bass_note(b, 8, 8, r, 63)
        elif k == 2:
            bass_note(b, 0, 6, r, 79); bass_note(b, 8, 4, f, 79); bass_note(b, 14, 2, oc, 63)
        elif k == 3:
            bass_note(b, 0, 4, r, 79); bass_note(b, 6, 2, r, 63); bass_note(b, 8, 4, f, 79); bass_note(b, 14, 1, nxt_app, 63)
        else:
            bass_note(b, 0, 4, r, 79); bass_note(b, 4, 2, f, 63); bass_note(b, 8, 4, r, 79); bass_note(b, 12, 2, oc, 63); bass_note(b, 15, 1, nxt_app, 63)
    elif s in ("Verse 1", "Verse 2"):
        v = (k - 1) % 4
        if s == "Verse 2" and k > 6:
            v = (k) % 4
        if v == 0:
            bass_note(b, 0, 3, r, 95); bass_note(b, 6, 2, r, 79); bass_note(b, 8, 3, f, 95); bass_note(b, 13, 1, oc, 63)
            bass_note(b, 11, 1, r, 47, dead=True)
        elif v == 1:
            bass_note(b, 0, 4, r, 95); bass_note(b, 6, 1, oc, 63); bass_note(b, 8, 4, f, 95); bass_note(b, 14, 2, nxt_app, 63)
        elif v == 2:
            bass_note(b, 0, 2, r, 95); bass_note(b, 3, 1, r, 47, dead=True); bass_note(b, 4, 2, r, 79)
            bass_note(b, 8, 3, f, 95); bass_note(b, 12, 2, oc, 63); bass_note(b, 15, 1, nxt_app, 63)
        else:
            bass_note(b, 0, 6, r, 95); bass_note(b, 6, 2, oc, 63); bass_note(b, 8, 2, f, 95)
            bass_note(b, 11, 1, f, 47, dead=True); bass_note(b, 14, 2, nxt_app, 79)
    elif s in ("Pre-Chorus 1", "Pre-Chorus 2"):
        n = 8 if s == "Pre-Chorus 1" else 4
        if k == n:
            bass_note(b, 0, 2, r, 111); bass_note(b, 4, 2, f, 95)         # stop-time punch
        elif k % 2:
            bass_note(b, 0, 4, r, 95); bass_note(b, 4, 4, r, 79); bass_note(b, 8, 4, f, 95); bass_note(b, 12, 2, f, 79); bass_note(b, 14, 2, oc, 63)
        else:
            bass_note(b, 0, 4, r, 95); bass_note(b, 4, 2, r, 79); bass_note(b, 6, 2, oc, 63); bass_note(b, 8, 4, f, 95); bass_note(b, 12, 2, f, 79); bass_note(b, 14, 2, nxt_app, 63)
    elif s in ("Chorus 1", "Chorus 2", "Climax Chorus"):
        v = (k - 1) % 4
        if v == 0:
            for sl in (0, 2, 4, 6):
                bass_note(b, sl, 2, r, 95 if sl == 0 else 79)
            bass_note(b, 8, 2, f, 95); bass_note(b, 10, 2, f, 79); bass_note(b, 12, 2, r, 79); bass_note(b, 14, 2, oc, 79)
        elif v == 1:
            bass_note(b, 0, 3, r, 95); bass_note(b, 3, 1, r, 63); bass_note(b, 4, 2, r, 79); bass_note(b, 6, 2, oc, 79)
            bass_note(b, 8, 3, f, 95); bass_note(b, 11, 1, f, 63); bass_note(b, 12, 2, f, 79); bass_note(b, 14, 2, nxt_app, 79)
        elif v == 2:
            for sl in (0, 2, 4):
                bass_note(b, sl, 2, r, 95 if sl == 0 else 79)
            bass_note(b, 6, 2, oc, 79); bass_note(b, 8, 2, f, 95); bass_note(b, 10, 2, f, 79)
            bass_note(b, 12, 1, r, 47, dead=True); bass_note(b, 14, 2, nxt_app, 79)
        else:
            bass_note(b, 0, 2, r, 95); bass_note(b, 2, 2, r, 79); bass_note(b, 4, 4, r, 79); bass_note(b, 8, 2, f, 95)
            bass_note(b, 10, 2, oc, 79); bass_note(b, 12, 2, f, 79); bass_note(b, 14, 2, nxt_app, 79)
        if s == "Climax Chorus" and v == 3:
            pass
    elif s == "Bass vs Guitar Trade":
        if k % 2 == 1:   # odd bars: bass LEADS the riff (syncopated 16ths, octaves, ghost notes)
            riff = {1: [(0, 3, "r"), (3, 1, "o"), (6, 2, "r"), (8, 2, "f"), (10, 1, "x"), (12, 2, "f"), (14, 2, "o")],
                    3: [(0, 2, "r"), (2, 1, "r"), (4, 2, "o"), (6, 2, "r"), (8, 3, "f"), (11, 1, "x"), (12, 2, "o"), (14, 2, "a")],
                    5: [(0, 3, "r"), (4, 2, "r"), (6, 1, "o"), (8, 2, "f"), (10, 2, "f"), (12, 1, "x"), (14, 2, "a")],
                    7: [(0, 2, "r"), (3, 1, "o"), (4, 2, "r"), (6, 2, "f"), (8, 2, "f"), (11, 1, "o"), (12, 2, "f"), (14, 2, "a")]}[k]
        else:           # even bars: bass supports while guitar answers
            riff = [(0, 4, "r"), (4, 2, "r"), (8, 4, "f"), (12, 2, "f"), (14, 2, "a")] if k % 4 == 2 else [(0, 6, "r"), (6, 2, "o"), (8, 4, "f"), (14, 2, "a")]
        for sl, ln, kind in riff:
            if kind == "r":
                bass_note(b, sl, ln, r, 111 if (k % 2 == 1 and sl == 0) else 95)
            elif kind == "f":
                bass_note(b, sl, ln, f, 95)
            elif kind == "o":
                bass_note(b, sl, ln, oc, 79)
            elif kind == "x":
                bass_note(b, sl, 1, r, 47, dead=True)
            elif kind == "a":
                bass_note(b, sl, ln, nxt_app if b < 64 else FIFTH[ch], 79)   # bar 64: D (5th of G) anticipates Dm, avoids a 5-fret jump
    elif s == "Bridge":
        if k == 8:
            bass_note(b, 0, 2, r, 111); bass_note(b, 4, 2, f, 95)
        elif k <= 4:
            bass_note(b, 0, 8, r, 79); bass_note(b, 8, 6, f, 79); bass_note(b, 14, 2, nxt_app, 63)
        else:
            # quarter-note triplet pushes in the second half of the bridge
            bass_note(b, 0, 4, r, 95)
            for i, (kind) in enumerate(["r", "o", "f"]):
                p = {"r": r, "o": oc, "f": f}[kind]
                bass_note(b, 4 + i * QT, QT, p, 79, trip=True)
            bass_note(b, 12, 2, f, 79); bass_note(b, 14, 2, nxt_app, 63)
    elif s == "Outro":
        if k <= 2:
            bass_note(b, 0, 4, r, 95); bass_note(b, 6, 2, oc, 63); bass_note(b, 8, 4, f, 79); bass_note(b, 14, 2, nxt_app, 63)
        elif k <= 4:
            bass_note(b, 0, 8, r, 79); bass_note(b, 8, 8, f, 63)
        elif k <= 6:
            bass_note(b, 0, 12, r, 63)
        else:
            bass_note(b, 0, 16, r, 63)
for b in range(1, 88):
    bass_bar(b)

print("part B defined")

# ================================================================== DRUMS
# rows: hats/ride/crash 'h' 'H' open 'o' ride 'r' crash 'c'; snare 's' ghost 'g' ; kick 'k'; toms
K, SN, GS, HH, OH, CR, RD, RB, TH, TM, TL = 36, 38, 38, 42, 46, 49, 51, 53, 48, 47, 45
DRUM_STRING = {49: 1, 57: 1, 51: 2, 53: 2, 42: 3, 46: 3, 48: 4, 50: 4, 38: 5, 37: 5, 47: 6, 45: 6, 43: 6, 36: 7}
FILL_BARS = set()
def d(b, slot, hits, vel):
    notes, used = [], set()
    for h, v in hits:
        st = DRUM_STRING[h]; assert st not in used, (b, slot, hits); used.add(st)
        notes.append((st, h, "normal", v))
    DR.append(dict(start=b0(b) + slot, length=1.0, notes=notes, vel=vel, no_tie=True))
def dtrip(b, idx, hits, vel):
    notes, used = [], set()
    for h, v in hits:
        st = DRUM_STRING[h]; assert st not in used; used.add(st)
        notes.append((st, h, "normal", v))
    DR.append(dict(start=b0(b) + idx * QT, length=QT, notes=notes, vel=vel, no_tie=True, trip=True))

def groove(b, hat, snare, kick, hv=79, crash=False, ride=False):
    """hat/snare/kick: 16-char strings; hat chars h H o . ; snare s S g . ; kick k K ."""
    for i in range(16):
        hits = []
        c = hat[i]
        if c == "h": hits.append((HH, hv))
        elif c == "H": hits.append((HH, 111))
        elif c == "o": hits.append((OH, 95))
        elif c == "r": hits.append((RD, hv))
        elif c == "R": hits.append((RB, 95))
        c = snare[i]
        if c == "s": hits.append((SN, 111))
        elif c == "S": hits.append((SN, 95))
        elif c == "g": hits.append((GS, 47))
        c = kick[i]
        if c == "k": hits.append((K, 111))
        elif c == "K": hits.append((K, 95))
        if crash and i == 0: hits.append((CR, 111))
        if hits:
            d(b, i, hits, 95)

def fill(b, kind, crash_next=False):
    FILL_BARS.add(b)
    if kind == 0:   # snare/tom descent
        groove(b, "h-h-h-h-........", "----s-------g---", "k-------k-------")
        for sl, t in [(8, TH), (10, TH), (11, TM), (12, TM), (13, TL), (14, TL), (15, TL)]:
            d(b, sl, [(t, 95 if sl % 2 == 0 else 79)], 95)
    elif kind == 1: # syncopated snare fill
        groove(b, "h-h-h-h-h-h-----", "----s-----s-ss--", "k-----k-k-------")
        for sl, t in [(12, TM), (14, TL), (15, TL)]:
            d(b, sl, [(t, 95)], 95)
    elif kind == 2: # 16th snare crescendo into crash
        groove(b, "h-h-r-r-........", "----s-------....", "k-------k-k-----")
        for j, sl in enumerate(range(8, 16)):
            d(b, sl, [(SN, 63 + 8 * (j // 2))], 95)
    elif kind == 3: # kick + floor tom
        groove(b, "r-r-r-r-........", "----s-----g-----", "k-------k-------")
        for sl, t in [(8, SN), (9, SN), (10, TH), (11, TM), (12, TL), (13, TL), (14, K), (15, TL)]:
            d(b, sl, [(t, 95)], 95)
    elif kind == 4: # short fill, second half only last beat
        groove(b, "h-h-h-h-h-h-h---", "----s-------s---", "k-----k-k-------")
        for sl, t in [(14, TM), (15, TL)]:
            d(b, sl, [(t, 95)], 95)

INTRO_D = [("--------r-r-r-r-", "----------------", "k-------k-------"),
           ("--h---h---h---h-", "----------------", "k-------k-----k-"),
           ("h-h-h-h-h-h-h-h-", "--------s-------", "k-------k---k---"),
           ("h-h-h-h-h-h-h-hh", "--------s---g-ss", "k-------k-k-----")]
VERSE_D = [("h-h-h-h-h-h-h-h-", "----s-------s---", "k-----k-k-------"),
           ("h-h-h-h-h-h-h-hh", "----s--g----s---", "k-----k-k----k--"),
           ("h-hh-h-hh-h-hh-h", "----s-------s-g-", "k-----k---k-----"),
           ("h-h-h-h-h-h-h-ho", "----s--g----s---", "k-----k-k--k----"),
           ("h-h-H-h-h-h-H-h-", "----s-------s--g", "k-----k-k-------"),
           ("hh-hh-hh-hh-hh-h", "----s--g----s---", "k-----k---k-k---")]
CHOR_D = [("h-h-h-h-h-h-h-h-", "----s-------s---", "k-------k-k-----"),
          ("h-h-h-h-h-h-h-hh", "----s-------s--g", "k--k----k-k---k-"),
          ("H-h-h-h-H-h-h-h-", "----s--g----s---", "k-------k-k-k---"),
          ("h-h-h-h-h-h-h-ho", "----s-------s-g-", "k--k----k-k-----"),
          ("r-r-r-r-r-r-r-r-", "----s-------s---", "k-------k-k---k-"),
          ("h-hh-h-hh-h-hh-h", "----s--g----s---", "k-------k-k-----")]
PRE_D = [("h-h-h-h-h-h-h-h-", "----s-------s---", "k-----k---k---k-"),
         ("r-r-r-r-r-r-r-r-", "----s--g----s---", "k---k---k---k---"),
         ("hh-hh-hh-hh-hh-h", "----s-------s-g-", "k-----k-k-----k-"),
         ("h-h-H-h-h-h-H-hh", "----s--g----s--g", "k---k-----k-k---")]
TRADE_D = [("h-h-h-h-h-h-h-h-", "----S--g----S---", "k--k--k---k--k--"),
           ("r-r-r-r-r-r-r-r-", "----s-------s-g-", "k-----kk--k-----"),
           ("h-hh-h-h-hh-h-h-", "----s--g----s---", "k--k----k--k--k-"),
           ("H-h-h-h-H-h-h-hh", "----s-------s--g", "k-----k---k---k-")]

for b in range(1, 88):
    s, k = SEC_OF[b - 1], k_of(b)
    if s == "Intro":
        h, sn, kk = INTRO_D[k - 1]; groove(b, h, sn, kk, 63 if k < 3 else 79)
    elif s in ("Verse 1", "Verse 2"):
        if k == 12:
            fill(b, 0 if s == "Verse 1" else 3)
        else:
            h, sn, kk = VERSE_D[(k - 1 + (2 if s == "Verse 2" else 0)) % 6]; groove(b, h, sn, kk, 79)
    elif s in ("Pre-Chorus 1", "Pre-Chorus 2"):
        n = 8 if s == "Pre-Chorus 1" else 4
        if k == n:   # stop-time punch
            d(b, 0, [(CR, 111), (K, 111)], 111); d(b, 2, [(HH, 79)], 79); d(b, 4, [(SN, 111), (K, 95)], 95); d(b, 6, [(SN, 79)], 79)
        elif k == n - 1:
            fill(b, 2)
        else:
            h, sn, kk = PRE_D[(k - 1) % 4]; groove(b, h, sn, kk, 79)
    elif s in ("Chorus 1", "Chorus 2", "Climax Chorus"):
        if k == 8:
            fill(b, {"Chorus 1": 1, "Chorus 2": 3, "Climax Chorus": 0}[s])
        else:
            h, sn, kk = CHOR_D[(k - 1 + (1 if s == "Chorus 2" else 3 if s == "Climax Chorus" else 0)) % 6]
            if s == "Climax Chorus":
                h = h.replace("h", "r")
            groove(b, h, sn, kk, 95, crash=(k == 1))
    elif s == "Bass vs Guitar Trade":
        if k == 8:
            fill(b, 4)
        else:
            h, sn, kk = TRADE_D[(k - 1) % 4]; groove(b, h, sn, kk, 79, crash=(k == 1))
    elif s == "Bridge":
        if k == 8:   # stop-time into the climax
            d(b, 0, [(CR, 111), (K, 111)], 111); d(b, 4, [(SN, 111), (K, 95)], 95)
        elif k <= 4:
            groove(b, "r---r---r---r---" if k % 2 else "r---r---r---r-r-", "----S-------S---", "k-------k-------", 63 + 8 * k, crash=(k == 1))
            if k >= 3:
                d(b, 14, [(GS, 47)], 47)
        else:
            # slow-triplet tom swell: quarter-note triplets across the bar, crescendo
            FILL_BARS.add(b)
            toms = [TH, TH, TM, TM, TL, TL]
            for i in range(6):
                hits = [(toms[i], 63 + 10 * (k - 5) + 4 * i)]
                if i in (0, 3):
                    hits.append((K, 95))
                if i in (1, 4) and k == 7:
                    hits.append((RD, 63))
                dtrip(b, i, hits, 95)
    elif s == "Outro":
        if k <= 3:
            h, sn, kk = CHOR_D[(k + 1) % 6]; groove(b, h.replace("h", "r"), sn, kk, 79, crash=(k == 1))
        elif k == 4:
            fill(b, 1)
        elif k == 5:
            groove(b, "r-------r-------", "----------------", "k-------k-------", 63)
        elif k == 6:
            groove(b, "r-------r-------", "----------------", "k---------------", 47)
        else:
            d(b, 0, [(CR, 95), (K, 95)], 95)

print("drums defined", len(DR))

# ================================================================== RENDER
TICK = 240
def split_grid(s, e):
    """split [s,e) (ticks within bar) at quarter-note boundaries, then into writable durations."""
    out = []
    while s < e:
        q_end = (s // 960 + 1) * 960
        seg_end = min(e, q_end)
        # inside one quarter: further split only if needed (max piece 960)
        out.append((s, seg_end - s)); s = seg_end
    # combine? not necessary
    res = []
    for st, ln in out:
        # pieces are <= 960 and never cross a quarter boundary
        while ln > 0:
            off = st % 960
            if off == 0:
                c = 960 if ln >= 960 else (720 if ln >= 720 else (480 if ln >= 480 else ln))
            elif off == 480:
                c = min(ln, 480)
            elif off == 240:
                c = min(ln, 720) if ln >= 720 else min(ln, 480)
            else:
                c = min(ln, 240)
            # only multiples of 240 expected
            res.append((st, c)); st += c; ln -= c
    return res

DURMAP = {3840: (1, False), 1920: (2, False), 1440: (2, True), 960: (4, False), 720: (8, True),
          480: (8, False), 360: (16, True), 240: (16, False)}

def mk_beat(voice, ticks, e, tied, trip=False):
    if trip:
        if ticks == 640:
            dur = Duration(value=4, tuplet=Tuplet(3, 2))
        elif ticks == 1280:
            dur = Duration(value=2, tuplet=Tuplet(3, 2))
        else:
            raise ValueError(("triplet length", ticks))
    else:
        v, dot = DURMAP[ticks]
        dur = Duration(value=v, isDotted=dot)
    beat = Beat(voice, duration=dur)
    if e is None:
        beat.status = BeatStatus.rest
    else:
        beat.status = BeatStatus.normal
        if e.get("text") and not tied:
            beat.text = e["text"]
        for item in e["notes"]:
            st, fr, typ = item[0], item[1], item[2]
            vel = item[3] if len(item) > 3 else e["vel"]
            nt = Note(beat, value=fr, velocity=vel, string=st,
                      type=NoteType.tie if tied else (NoteType.dead if typ == "dead" else NoteType.normal))
            if not tied:
                nt.effect.palmMute = bool(e.get("palm"))
                nt.effect.staccato = bool(e.get("stacc"))
                nt.effect.accentuatedNote = bool(e.get("accent"))
            beat.notes.append(nt)
    voice.beats.append(beat)

def render(track, events, drums=False):
    evs = sorted(events, key=lambda e: e["start"])
    for b in range(NB):
        bs, be = b * 3840, (b + 1) * 3840
        meas = Measure(track, song.measureHeaders[b]); v = meas.voices[0]
        # collect pieces (start_tick, end_tick, event or None, tied)
        local = []
        for i, e in enumerate(evs):
            st = int(round(e["start"] * TICK)); ln = int(round(e["length"] * TICK))
            # clip to next event
            if i + 1 < len(evs):
                nxt = int(round(evs[i + 1]["start"] * TICK))
                if not drums:
                    ln = min(ln, nxt - st)
            en = st + ln
            if en <= bs or st >= be:
                continue
            local.append((max(st, bs), min(en, be), e, st < bs))
        if drums:
            # merge hits at identical starts
            merged = {}
            for st, en, e, cont in local:
                if st in merged:
                    merged[st][2]["notes"] = merged[st][2]["notes"] + e["notes"]
                else:
                    merged[st] = [st, en, dict(e, notes=list(e["notes"])), cont]
            local = [tuple(x) for x in merged.values()]
        local.sort(key=lambda x: x[0])
        cur = bs
        pieces = []   # (ticks, event, tied, trip)
        for idx, (st, en, e, cont) in enumerate(local):
            if idx + 1 < len(local):
                en = min(en, local[idx + 1][0])
            if st > cur:
                pieces.append((cur, st, None, False, False)); cur = st
            if en <= st:
                continue
            trip = bool(e.get("trip"))
            pieces.append((st, en, e, cont, trip)); cur = en
            if drums:
                pass
        if cur < be:
            pieces.append((cur, be, None, False, False))
        for st, en, e, cont, trip in pieces:
            a, z = st - bs, en - bs
            if trip and e is not None:
                mk_beat(v, z - a, e, cont, trip=True)
                continue
            # mixed grid: normal pieces may start/end on a quarter-note-triplet boundary (multiples of 640 ticks).
            # Points that lie on both grids are the multiples of 1920.
            segs = []   # (c0, c1, is_trip)
            p_ = a
            guard = 0
            while p_ < z:
                guard += 1; assert guard < 50, (a, z)
                if p_ % 240 == 0 and z % 240 == 0:
                    segs.append((p_, z, False)); p_ = z
                elif p_ % 240 == 0:
                    tgt = (z // 1920) * 1920
                    if tgt > p_:
                        segs.append((p_, tgt, False)); p_ = tgt
                    else:
                        assert p_ % 640 == 0 and (z - p_) % 640 == 0, (a, z, p_)
                        segs.append((p_, z, True)); p_ = z
                else:
                    q = min(z, (p_ // 640 + 1) * 640)
                    segs.append((p_, q, True)); p_ = q
            first = True
            for c0, c1, is_trip_seg in segs:
                ln = c1 - c0
                if not is_trip_seg:
                    for pst, l2 in split_grid(c0, c1):
                        mk_beat(v, l2, e, cont or not first)
                        first = False
                else:
                    mk_beat(v, ln, e, cont or not first, trip=True)
                    first = False
        track.measures.append(meas)

song = Song()
song.title = "The Signalman's Last Shift"
song.artist = "Mario Lucki"
song.tempo = TEMPO
song.measureHeaders = []
tick = 960
for i, bar in enumerate(BARS_HEADERS := range(NB)):
    h = MeasureHeader(number=i + 1, start=tick)
    if SEC_OF[i] and (i == 0 or SEC_OF[i] != SEC_OF[i - 1]):
        h.marker = Marker(title=SEC_OF[i])
    song.measureHeaders.append(h)
    tick += 3840

def mk_track(num, name, tuning, channel, instrument, perc=False):
    t = Track(song, number=num, name=name, isPercussionTrack=perc)
    t.strings = [GuitarString(i + 1, p) for i, p in enumerate(tuning)]
    t.channel = MidiChannel(channel=channel, effectChannel=channel, instrument=instrument)
    t.measures = []
    return t

tracks = [mk_track(1, "Rhythm Guitar (Crunch, Drop D)", RG_TUNE, 0, 29),
          mk_track(2, "Lead Guitar (Distortion, Drop D)", RG_TUNE, 1, 30),
          mk_track(3, "Electric Piano", KEYS_TUNE, 2, 4),
          mk_track(4, "Bass (Picked, Drop D)", BS_TUNE, 3, 34),
          mk_track(5, "Voice", VOX_TUNE, 4, 53),
          mk_track(6, "Drums", [0, 0, 0, 0, 0, 0, 0], 9, 0, True)]
song.tracks = tracks
render(tracks[0], RG); render(tracks[1], LG); render(tracks[2], KY); render(tracks[3], BS)
render(tracks[4], VO); render(tracks[5], DR, drums=True)

lyr = song.lyrics
lyr.trackChoice = 4
lyr.lines[0].startingMeasure = 1
lyr.lines[0].lyrics = " ".join(LYRIC_LINES)
gp.write(song, OUT)
print("wrote", OUT)
