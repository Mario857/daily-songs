#!/usr/bin/env python3
"""Original song for 2026-12-29: Cut the Silver Strings."""
import json
import os
from fractions import Fraction as F
import guitarpro as gp

HERE = os.path.dirname(os.path.abspath(__file__))
TITLE = "Cut the Silver Strings"
TEMPO = 84
FILENAME = "01_Cut_the_Silver_Strings_gothic-doom-metal_C-phrygian_drop-C-fourths.gp5"
Q = 960

GTR = [63, 58, 53, 48, 43, 36]   # Eb4 Bb3 F3 C3 G2 C2
BAS = [41, 36, 31, 24]           # F2 C2 G1 C1
DRUM_STRINGS = [64, 59, 55, 50, 45, 40]

def midi(name):
    if isinstance(name, int):
        return name
    base = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[name[0]]
    i = 1
    if name[i] == "b":
        base -= 1
        i += 1
    elif name[i] == "#":
        base += 1
        i += 1
    return 12 * (int(name[i:]) + 1) + base

SECTIONS = [
    ("Intro", 4, "4/4"),
    ("Verse 1", 8, "4/4"),
    ("Pre-Chorus 1", 4, "3/4"),
    ("Chorus 1", 8, "4/4"),
    ("Verse 2", 8, "4/4"),
    ("Pre-Chorus 2", 4, "3/4"),
    ("Chorus 2", 8, "4/4"),
    ("Riff Trade", 4, "4/4"),
    ("Bridge", 5, "4/4"),
    ("Final Chorus", 8, "4/4"),
    ("Outro", 4, "4/4"),
]

BARS = []
SEC = {}
cursor = 0
for sec_name, count, meter in SECTIONS:
    SEC[sec_name] = len(BARS) + 1
    num, den = map(int, meter.split("/"))
    for j in range(count):
        length = num * 4 * Q // den
        BARS.append(dict(n=len(BARS) + 1, start=cursor, len=length, meter=meter,
                         section=sec_name, idx=j, marker=sec_name if j == 0 else None,
                         chord=None, push=None))
        cursor += length

TRACKS = ["Rhythm Guitar", "Lead Guitar", "Strings", "Bass", "Drums", "Voice"]
EV = {t: [[] for _ in BARS] for t in TRACKS}
LYRICS = []  # (bar, syllable)

def B(i):
    return BARS[i - 1]

def tick(x):
    v = F(x) * Q
    assert v.denominator == 1, x
    return int(v)

# Rhythm guitar shapes: (string, fret), low pitch to high pitch.
SHAPES = {
    "Cm": [(4, 0), (3, 2), (2, 2)],  # C3 G3 C4
    "Db": [(4, 1), (3, 3), (2, 3)],  # Db3 Ab3 Db4
    "Fm": [(3, 0), (2, 2), (1, 2)],  # F3 C4 F4
    "Ab": [(3, 3), (2, 5), (1, 5)],  # Ab3 Eb4 Ab4
    "Eb": [(4, 3), (3, 5), (2, 5)],  # Eb3 Bb3 Eb4
}
CHORDS = {
    "Cm": dict(root=0, fifth=7, tones=[0, 3, 7], safe=[0, 3, 5, 7, 10]),
    "Db": dict(root=1, fifth=8, tones=[1, 5, 8], safe=[1, 3, 5, 8, 10]),
    "Fm": dict(root=5, fifth=0, tones=[5, 8, 0], safe=[0, 3, 5, 8, 10]),
    "Ab": dict(root=8, fifth=3, tones=[8, 0, 3], safe=[0, 3, 5, 8, 10]),
    "Eb": dict(root=3, fifth=10, tones=[3, 7, 10], safe=[0, 3, 5, 7, 10]),
}

def add(track, bar, start, dur, content, vel=79, family=None, **flags):
    """content: None for rest, a MIDI pitch/name, or a list of pitches.
    start and dur are quarter-note units (fractions allowed)."""
    st, du = tick(start), tick(dur)
    barlen = B(bar)["len"]
    assert du > 0 and st >= 0 and st + du <= barlen, (track, bar, start, dur, content)
    if content is None:
        pitches = None
    elif track == "Drums":
        pitches = list(content)
    elif isinstance(content, (list, tuple)):
        pitches = [midi(p) for p in content]
    else:
        pitches = [midi(content)]
    e = dict(start=st, dur=du, pitches=pitches, vel=vel, family=family, **flags)
    EV[track][bar - 1].append(e)
    return e

def dur_units(code):
    dotted = code.endswith("d")
    if dotted:
        code = code[:-1]
    v = F(4, int(code))
    return v * F(3, 2) if dotted else v

def seq(track, bar, pattern, fn, start=0):
    """Space-separated tokens: SYMBOL:duration.
    Q[abcde] = one beat of sixteenth quintuplets.
    T[abc] = one beat of eighth triplets.
    Slower triplets are written with slow().
    A symbol '-' ties to the preceding note; '.' is a rest.
    fn(symbol, position) -> (content, vel, flags).
    """
    pos = F(start)
    prev = None
    for tok in pattern.split():
        if tok.startswith(("Q[", "T[")):
            body = tok[2:-1]
            fam = "q5" if tok[0] == "Q" else "t3"
            assert len(body) == (5 if fam == "q5" else 3), tok
            step = F(1, len(body))
            pieces = [(ch, step, fam) for ch in body]
        else:
            sym, code = tok.rsplit(":", 1)
            pieces = [(sym, dur_units(code), None)]
        for sym, du, fam in pieces:
            if sym == ".":
                add(track, bar, pos, du, None, family=fam)
                prev = None
            elif sym == "-":
                assert prev is not None, (track, bar, pattern)
                # Extend the same event when it is contiguous.
                assert prev["start"] + prev["dur"] == tick(pos)
                prev["dur"] += tick(du)
                if prev["family"] != fam:
                    prev["family"] = None
            else:
                content, vel, flags = fn(sym, pos)
                prev = add(track, bar, pos, du, content, vel=vel, family=fam, **flags)
            pos += du
    assert tick(pos) <= B(bar)["len"], (track, bar, pattern, pos)
    return pos

def shape_pitches(ch):
    return [GTR[s - 1] + f for s, f in SHAPES[ch]]

def gtr(bar, pattern, ch=None, start=0, level=0, label=True):
    ch = ch or B(bar)["chord"]
    full = shape_pitches(ch)
    labelled = [not label]

    def fn(sym, pos):
        flags = {}
        if sym == "X":
            content, vel = full, 111
            flags["accent"] = True
        elif sym == "O":
            content, vel = full, 95
        elif sym == "M":
            content, vel = full[:2], 79
            flags["palm"] = True
        elif sym == "p":
            content, vel = full[:1], 63
            flags["palm"] = True
        elif sym == "g":
            content, vel = full[:1], 47
            flags["palm"] = True
        elif sym == "S":  # staccato full chord
            content, vel = full, 95
            flags["stacc"] = True
        elif sym == "s":  # soft staccato upper part
            content, vel = full[1:], 63
            flags["stacc"] = True
        elif sym == "w":  # soft open chord
            content, vel = full, 63
        elif sym == "v":  # medium open chord
            content, vel = full, 79
        else:
            raise ValueError(sym)
        vel = max(15, min(127, vel + level))
        if not labelled[0]:
            flags["text"] = ch + "5"
            labelled[0] = True
        # Alternate picking: down on the start of each eighth, up between.
        eighth_pos = F(pos) * 2
        flags["stroke"] = "down" if eighth_pos.denominator == 1 else "up"
        if sym in ("X", "M", "p", "g"):
            # Low metal chugs are downpicked.
            flags["stroke"] = "down"
        flags["fixed"] = {pitch: sf for pitch, sf in zip(full, SHAPES[ch])}
        flags["chord"] = ch
        return content, vel, flags

    return seq("Rhythm Guitar", bar, pattern, fn, start=start)

# ---------- rendering ----------
STRAIGHT = []
for val in [1, 2, 4, 8, 16, 32, 64]:
    STRAIGHT.append((3840 // val, val, False, (1, 1)))
    if val <= 32:
        STRAIGHT.append((3840 // val * 3 // 2, val, True, (1, 1)))
STRAIGHT.sort(reverse=True)

def family_durations(fam):
    ratio = {"q5": (5, 4), "t3": (3, 2)}[fam]
    out = []
    for val in [1, 2, 4, 8, 16, 32, 64]:
        t = F(3840 // val) * F(ratio[1], ratio[0])
        if t.denominator == 1:
            out.append((int(t), val, False, ratio))
            td = t * F(3, 2)
            if td.denominator == 1 and val in (4, 8, 16):
                out.append((int(td), val, True, ratio))
    return sorted(out, reverse=True)

FAMILIES = {f: family_durations(f) for f in ("q5", "t3")}

def decompose(bar, start, end, family=None):
    """Split into notatable durations, respecting the midpoint and beats."""
    length = B(bar)["len"]
    if family:
        exact = [d for d in FAMILIES[family] if d[0] == end - start]
        # A tuplet event that crosses ordinary beats is allowed only as a
        # slow-triplet note inside its own two- or four-beat span.
        if exact:
            return exact[:1]
    out = []
    s = start
    while s < end:
        remaining = end - s
        chosen = None
        # Whole-bar values and aligned half notes.
        if s == 0 and remaining == length:
            whole = [d for d in STRAIGHT if d[0] == length]
            if whole:
                chosen = whole[0]
        if chosen is None and B(bar)["meter"] == "4/4" and s in (0, 1920) and remaining >= 1920:
            chosen = (1920, 2, False, (1, 1))
        if chosen is None:
            beat_end = (s // Q + 1) * Q
            limit = min(end, beat_end)
            span = limit - s
            candidates = []
            if s % 240 == 0 and span % 240 == 0:
                candidates = STRAIGHT
            else:
                # Prefer the family that fits both endpoints.
                opts = []
                if s % 192 == 0 and span % 192 == 0:
                    opts.append(FAMILIES["q5"])
                if s % 160 == 0 and span % 160 == 0:
                    opts.append(FAMILIES["t3"])
                if s % 120 == 0 and span % 120 == 0:
                    opts.append(STRAIGHT)
                if family in FAMILIES:
                    opts.insert(0, FAMILIES[family])
                # Choose a candidate set that can express the remainder exactly.
                for op in opts:
                    if op:
                        candidates = op
                        break
            fits = [d for d in candidates if d[0] <= span]
            # Avoid dotted values that start off the grid of their own base.
            good = []
            for d in fits:
                if d[2]:
                    base = 3840 // d[1]
                    if d[3] != (1, 1):
                        base = F(base) * F(d[3][1], d[3][0])
                    if F(s % Q) % base != 0:
                        continue
                good.append(d)
            if not good:
                raise ValueError(("cannot notate", bar, s, end, family))
            chosen = good[0]
        out.append(chosen)
        s += chosen[0]
    return out

def fingering(track, tuning):
    """Assign frets. Rhythm guitar keeps its written shapes; other parts use
    dynamic programming to stay in a comfortable position."""
    events = [e for bar in EV[track] for e in sorted(bar, key=lambda z: z["start"]) if e["pitches"] is not None]
    if track == "Drums":
        for e in events:
            e["frets"] = [(i + 1, p) for i, p in enumerate(e["pitches"])]
        return

    def options(e):
        ps = e["pitches"]
        if e.get("fixed"):
            return [[e["fixed"][p] for p in ps]]
        if len(ps) == 1:
            p = ps[0]
            opts = []
            for si, op in enumerate(tuning):
                fr = p - op
                if 0 <= fr <= 17:
                    opts.append([(si + 1, fr)])
            return opts
        # Chords: search strings from low to high.
        results = []
        order = sorted(range(len(ps)), key=lambda i: ps[i])
        def rec(k, max_string, acc):
            if k == len(order):
                fretted = [f for _, f in acc if f > 0]
                if not fretted or max(fretted) - min(fretted) <= 4:
                    res = [None] * len(ps)
                    for j, item in zip(order, acc):
                        res[j] = item
                    results.append(res)
                return
            p = ps[order[k]]
            for st in range(max_string, 0, -1):
                fr = p - tuning[st - 1]
                if 0 <= fr <= 15:
                    rec(k + 1, st - 1, acc + [(st, fr)])
        rec(0, len(tuning), [])
        return results

    def position(opt):
        fretted = [f for _, f in opt if f > 0]
        if not fretted:
            return 0
        return sum(fretted) / len(fretted)

    if not events:
        return
    costs, backs, allopts = [], [], []
    for ei, e in enumerate(events):
        opts = options(e)
        if not opts:
            raise ValueError(("unplayable", track, e))
        allopts.append(opts)
        cur, back = [], []
        for op in opts:
            local = sum((f * 0.12) for _, f in op) + sum(0.0 if f <= 12 else 2.0 for _, f in op)
            if ei == 0:
                cur.append(local)
                back.append(None)
            else:
                prev = events[ei - 1]
                best, bi = None, None
                for pi, pp in enumerate(allopts[ei - 1]):
                    move = abs(position(op) - position(pp))
                    c = costs[ei - 1][pi] + move
                    if prev["pitches"] == e["pitches"] and pp != op:
                        c += 2
                    if best is None or c < best:
                        best, bi = c, pi
                cur.append(best + local)
                back.append(bi)
        costs.append(cur)
        backs.append(back)
    idx = min(range(len(costs[-1])), key=lambda i: costs[-1][i])
    for ei in range(len(events) - 1, -1, -1):
        events[ei]["frets"] = list(allopts[ei][idx])
        idx = backs[ei][idx]

def build_file():
    song = gp.Song()
    song.title = TITLE
    song.artist = "Mario Lucki"
    song.album = "Daily Songs"
    song.tempo = TEMPO
    song.tempoName = ""
    song.music = "Mario Lucki"
    song.words = "Mario Lucki"
    # C Phrygian has four flats: Bb, Eb, Ab, Db (= F minor signature).
    song.key = gp.KeySignature.FMinor
    song.measureHeaders = []
    for b in BARS:
        h = gp.MeasureHeader(number=b["n"], start=960 + b["start"])
        num, den = map(int, b["meter"].split("/"))
        h.timeSignature = gp.TimeSignature(numerator=num, denominator=gp.Duration(value=den))
        h.keySignature = song.key
        if b["marker"]:
            h.marker = gp.Marker(title=b["marker"])
        song.measureHeaders.append(h)

    setup = [
        ("Rhythm Guitar", GTR, 0, 30, 105, 32),
        ("Lead Guitar", GTR, 1, 29, 88, 96),
        ("Strings", GTR, 2, 48, 70, 64),
        ("Bass", BAS, 3, 34, 108, 64),
        ("Drums", DRUM_STRINGS, 9, 0, 100, 64),
        ("Voice", GTR, 4, 53, 110, 64),
    ]
    song.tracks = []
    for ti, (name, tuning, channel, instrument, volume, balance) in enumerate(setup):
        fingering(name, tuning)
        tr = gp.Track(song=song, number=ti + 1, name=name, isPercussionTrack=(name == "Drums"))
        tr.strings = [gp.GuitarString(i + 1, p) for i, p in enumerate(tuning)]
        tr.channel = gp.MidiChannel(channel=channel, effectChannel=channel if channel == 9 else channel + 8,
                                    instrument=instrument, volume=volume, balance=balance)
        tr.measures = []
        for bi, b in enumerate(BARS):
            h = song.measureHeaders[bi]
            meas = gp.Measure(tr, h)
            voice = meas.voices[0]
            evs = sorted(EV[name][bi], key=lambda e: e["start"])
            timeline = []
            cur = 0
            for e in evs:
                if e["start"] < cur:
                    raise ValueError(("overlap", name, bi + 1, cur, e["start"], e))
                if e["start"] > cur:
                    timeline.append((cur, e["start"], None))
                timeline.append((e["start"], e["start"] + e["dur"], e))
                cur = e["start"] + e["dur"]
            if cur < b["len"]:
                timeline.append((cur, b["len"], None))

            for st, en, e in timeline:
                fam = e["family"] if e else None
                parts = decompose(bi + 1, st, en, fam)
                for k, (tm, val, dotted, ratio) in enumerate(parts):
                    beat = gp.Beat(voice, duration=gp.Duration(value=val, isDotted=dotted,
                                                               tuplet=gp.Tuplet(ratio[0], ratio[1])))
                    beat.start = h.start + st
                    st += tm
                    if e is None or e["pitches"] is None:
                        beat.status = gp.BeatStatus.rest
                    else:
                        beat.status = gp.BeatStatus.normal
                        tied = k > 0 or e.get("tie_in", False)
                        for string, fret in e["frets"]:
                            nt = gp.Note(beat, value=fret, velocity=e["vel"], string=string,
                                         type=gp.NoteType.tie if tied else gp.NoteType.normal)
                            nt.effect.palmMute = bool(e.get("palm"))
                            nt.effect.staccato = bool(e.get("stacc")) and not tied
                            nt.effect.accentuatedNote = bool(e.get("accent")) and not tied
                            nt.effect.letRing = False
                            if name == "Drums" and "drum_vels" in e:
                                nt.velocity = e["drum_vels"][string - 1]
                            beat.notes.append(nt)
                        if k == 0:
                            if e.get("text"):
                                beat.text = e["text"]
                            if e.get("stroke"):
                                beat.effect.pickStroke = gp.BeatStrokeDirection[e["stroke"]]
                    voice.beats.append(beat)
            tr.measures.append(meas)
        song.tracks.append(tr)

    lyr = gp.Lyrics(trackChoice=TRACKS.index("Voice") + 1)
    lyr.lines[0].startingMeasure = 1
    lyr.lines[0].lyrics = lyric_text()
    song.lyrics = lyr
    path = os.path.join(HERE, FILENAME)
    gp.write(song, path)

    meta = dict(
        title=TITLE, tempo=TEMPO,
        sections=[dict(name=n, start=SEC[n], count=c, meter=m) for n, c, m in SECTIONS],
        bars=[dict(n=b["n"], meter=b["meter"], chord=b["chord"], push=b["push"]) for b in BARS],
        chords=CHORDS,
        lyrics=[s for _, s in LYRICS],
    )
    with open(os.path.join(HERE, "song-data.json"), "w") as f:
        json.dump(meta, f, indent=1)
    print(path)

LYRIC_LINES = []

def lyric_text():
    return " ".join(LYRIC_LINES)

def sing(bar, notes, words, start=0, vel=95):
    """notes: 'Eb4:8 G4:4 .:4 ...' ; words separated by spaces, hyphens mark syllables.
    Triplet vocal groups: T[C4,Eb4,G4]."""
    syllables = []
    for word in words.split():
        bits = word.split("-")
        syllables.extend(bits)
    tokens = []
    for tok in notes.split():
        if tok.startswith("T["):
            inner = tok[2:-1].split(",")
            assert len(inner) == 3
            for x in inner:
                tokens.append((x, F(1, 3), "t3"))
        else:
            x, d = tok.rsplit(":", 1)
            tokens.append((x, dur_units(d), None))
    sung = [t for t in tokens if t[0] != "."]
    assert len(sung) == len(syllables), (bar, words, len(syllables), len(sung))
    pos = F(start)
    for x, du, fam in tokens:
        if x != ".":
            add("Voice", bar, pos, du, x, vel=vel, family=fam)
        pos += du
    assert tick(pos) <= B(bar)["len"], (bar, notes, pos)
    for s in syllables:
        LYRICS.append((bar, s))
    LYRIC_LINES.append(words)


# ---------- harmony ----------
VERSE_CH = ["Cm", "Cm", "Db", "Cm", "Cm", "Cm", "Fm", "Db"]
PRE_CH = ["Fm", "Fm", "Db", "Db"]
CHORUS_CH = ["Cm", "Ab", "Cm", "Fm", "Ab", "Fm", "Db", "Cm"]
PLAN = {
    "Intro": ["Cm", "Cm", "Cm", "Db"],
    "Verse 1": VERSE_CH,
    "Pre-Chorus 1": PRE_CH,
    "Chorus 1": CHORUS_CH,
    "Verse 2": VERSE_CH,
    "Pre-Chorus 2": PRE_CH,
    "Chorus 2": CHORUS_CH,
    "Riff Trade": ["Cm", "Cm", "Db", "Db"],
    "Bridge": ["Fm"] * 5,
    "Final Chorus": CHORUS_CH,
    "Outro": ["Cm", "Db", "Cm", "Cm"],
}
for n, chs in PLAN.items():
    for i, c in enumerate(chs):
        B(SEC[n] + i)["chord"] = c

# ---------- riff cells ----------
# Sixteenth quintuplets: 3+2 = [X p .] [M g]; 2+3 = [X .] [M p g].
CELL_32 = "Q[Xp.Mg]"
CELL_23 = "Q[X.Mpg]"
RIFF_A = f"{CELL_32} p:4 {CELL_23} .:4"
RIFF_B = f"{CELL_32} M:4 .:4 M:8 .:8"

SOFT_A = "Q[Mp.pg] p:4 Q[M.ppg] .:4"
SOFT_B = "Q[Mp.pg] p:4 .:4 p:8 .:8"

BASS_NOTES = {
    # root, fifth, colour (b7 or other chord-safe off-beat note), next colour
    "Cm": ("C2", "G1", "Bb1", "Eb2"),
    "Db": ("Db2", "Ab1", "Bb1", "F2"),
    "Fm": ("F2", "C2", "Eb2", "Ab1"),
    "Ab": ("Ab1", "Eb2", "Bb1", "C2"),
    "Eb": ("Eb2", "Bb1", "C2", "F2"),
}

def bass(bar, pattern, ch=None, vel=95):
    ch = ch or B(bar)["chord"]
    r, f, c, d = BASS_NOTES[ch]
    # F for Ab: Eb2 is the fifth. Keep Ab fifth on Eb2 (39), below Ab3 (56).
    mp = {"r": r, "f": f, "c": c, "d": d}
    if ch == "Cm":
        mp["u"] = "G2"   # upper fifth, still a fourth or more below Cm guitar (C3)
    elif ch == "Fm":
        mp["u"] = "C2"
    else:
        mp["u"] = r

    def fn(sym, pos):
        if sym == "R":
            return mp["r"], min(127, vel + 16), {"accent": True}
        if sym in ("r", "f", "c", "d", "u"):
            v = vel if sym in ("r", "f") else vel - 16
            return mp[sym], v, {}
        if sym in ("q", "z"):
            return (mp["r"] if sym == "q" else mp["f"]), vel - 32, {"stacc": True}
        raise ValueError(sym)
    return seq("Bass", bar, pattern, fn)

def mel(bar, track, pattern, vel=79, **flags):
    pos = F(0)
    for tok in pattern.split():
        if tok.startswith(("Q[", "T[")):
            inner = tok[2:-1].split(",")
            fam = "q5" if tok[0] == "Q" else "t3"
            assert len(inner) == (5 if fam == "q5" else 3), tok
            for x in inner:
                du = F(1, len(inner))
                if x == "-":
                    prev = EV[track][bar - 1][-1]
                    assert prev["pitches"] is not None and prev["start"] + prev["dur"] == tick(pos)
                    prev["dur"] += tick(du)
                elif x != ".":
                    add(track, bar, pos, du, x, vel=vel, family=fam, **flags)
                pos += du
        else:
            x, d = tok.rsplit(":", 1)
            du = dur_units(d)
            if x == "-":
                prev = EV[track][bar - 1][-1]
                assert prev["pitches"] is not None and prev["start"] + prev["dur"] == tick(pos)
                prev["dur"] += tick(du)
                prev["family"] = None
            elif x != ".":
                add(track, bar, pos, du, x, vel=vel, **flags)
            pos += du
    assert tick(pos) <= B(bar)["len"], (track, bar, pattern, pos)
    return pos

def slow(track, bar, kind, notes, start=0, vel=79, **flags):
    """Quarter-note triplets (3 in 2 beats) or half-note triplets (3 in 4 beats)."""
    du = F(2, 3) if kind == "quarter" else F(4, 3)
    assert len(notes) == 3
    for i, x in enumerate(notes):
        if x is not None:
            add(track, bar, F(start) + i * du, du, x, vel=vel, family="t3", **flags)
        else:
            add(track, bar, F(start) + i * du, du, None, family="t3")

# Strings voicings with a controlled upper line.
STRING_VOICING = {
    "Cm": ["G3", "C4", "Eb4"],
    "Db": ["Ab3", "Db4", "F4"],
    "Fm": ["Ab3", "C4", "F4"],
    "Ab": ["Ab3", "C4", "Eb4"],
    "Eb": ["G3", "Bb3", "Eb4"],
}

def strings_bar(bar, mode="a", vel=63):
    ch = B(bar)["chord"]
    v = STRING_VOICING[ch]
    meter = B(bar)["meter"]
    if mode == "a":
        # Dotted quarter, then an off-beat upper dyad, then a held upper note.
        add("Strings", bar, 0, F(3, 2), v[:2], vel=vel)
        add("Strings", bar, F(3, 2), F(1, 2), v[1:], vel=vel + 16)
        add("Strings", bar, 2, 2, [v[0], v[2]], vel=vel)
    elif mode == "b":
        add("Strings", bar, F(1, 2), F(3, 2), v, vel=vel)
        add("Strings", bar, 2, F(3, 2), v[1:], vel=vel + 16)
    elif mode == "waltz":
        add("Strings", bar, 0, 2, v[:2], vel=vel)
        add("Strings", bar, 2, 1, v[1:], vel=vel + 16)
    elif mode == "short":
        add("Strings", bar, 0, 2, v[:2], vel=vel)
        add("Strings", bar, 2, 1, v[1:], vel=vel + 16)
    elif mode == "end":
        add("Strings", bar, 0, 4, v, vel=vel)
    else:
        raise ValueError(mode)

# Drums: each row is a 16th-note grid for one bar.
K, SN, SS, CH, OH, CR, RD = 36, 38, 37, 42, 46, 49, 51
HT, MT, LT = 48, 45, 41

def drums(bar, *rows):
    slots = B(bar)["len"] // 240
    grid = [[] for _ in range(slots)]
    for row in rows:
        drum, pat = row[:2]
        vel = row[2] if len(row) > 2 else 79
        assert len(pat) == slots, (bar, drum, pat, len(pat), slots)
        for i, c in enumerate(pat):
            if c != ".":
                grid[i].append((drum, 111 if c == "X" else 47 if c == "g" else vel))
    for i, hits in enumerate(grid):
        if not hits:
            continue
        assert len(hits) <= 6, (bar, i, hits)
        e = add("Drums", bar, F(i, 4), F(1, 4), [h[0] for h in hits], vel=max(h[1] for h in hits))
        e["drum_vels"] = [h[1] for h in hits]

def drum_q(bar, pos, pattern, mapping):
    """Add a sixteenth-quintuplet drum figure to an existing drum bar.
    mapping: char -> (drum list, velocity)."""
    assert len(pattern) == 5
    for i, c in enumerate(pattern):
        if c == ".":
            continue
        ds, v = mapping[c]
        st = tick(F(pos) + F(i, 5))
        existing = next((e for e in EV["Drums"][bar - 1] if e["start"] == st), None)
        if existing:
            existing["pitches"] += list(ds)
            existing["drum_vels"] += [v] * len(ds)
            existing["vel"] = max(existing["vel"], v)
        else:
            e = add("Drums", bar, F(pos) + F(i, 5), F(1, 5), list(ds), vel=v)
            e["drum_vels"] = [v] * len(ds)

# ---------- motifs ----------
# Theme: G4 Eb4-area neighbour figure, hand-written per chord.
THEME = {
    "Cm": "G4:8d F4:16 Eb4:8 F4:8 G4:4d",
    "Db": "Ab4:8d F4:16 Eb4:8 F4:8 Ab4:4d",
    "Fm": "Ab4:8d F4:16 Eb4:8 F4:8 Ab4:4d",
    "Ab": "Ab4:8d F4:16 Eb4:8 F4:8 Ab4:4d",
    "Eb": "Bb4:8d G4:16 Eb4:8 G4:8 Bb4:4d",
}
ANSWER = {
    "Cm": ".:4 Eb4:8 F4:8 G4:4 C4:4",
    "Db": ".:4 F4:8 Eb4:8 Db4:2",
    "Fm": ".:4 C5:8 Ab4:8 F4:2",
    "Ab": ".:4 C5:8 Bb4:8 Ab4:2",
    "Eb": ".:4 Bb4:8 G4:8 Eb4:2",
}

# ---------- INTRO ----------
s = SEC["Intro"]
# Bass leads: it states the main riff's tuplet rhythm on its own.
mel(s, "Bass", "Q[C2,C2,.,G1,C2] C2:4 Q[C2,.,Bb1,C2,.] .:4", 95)
mel(s + 1, "Bass", "Q[C2,C2,.,G1,C2] C2:4 .:8 Bb1:8 C2:4", 95)
bass(s + 2, "R:2 .:4 f:4", vel=95)
bass(s + 3, "R:4 f:4 .:4 f:8 c:8", vel=95)

drums(s, (SS, "X.......x.......", 63), (K, "x...............", 63))
drums(s + 1, (SS, "X.......x.....x.", 63), (K, "x.......x.......", 63), (CH, "..g...g...g...g.", 47))

gtr(s + 2, RIFF_A, level=-16)
gtr(s + 3, RIFF_B)
mel(s + 2, "Lead Guitar", THEME["Cm"], 79)
mel(s + 3, "Lead Guitar", "Ab4:4 F4:4 Eb4:8 F4:8 Db4:4", 79)
strings_bar(s + 1, "b", 47)
strings_bar(s + 2, "a", 47)
strings_bar(s + 3, "a", 63)
for i in range(2, 4):
    b = s + i
    drums(b,
          (CR if i == 2 else RD, "X..............." if i == 2 else "x...x...x.......", 79),
          (K, "x.....x...x.....", 95),
          (SN, "........X.......", 95),
          (CH, "x.x.x.x.x.x.x.x." if i == 2 else "x.x.x.x.x.x.....", 63))
drums(s + 3, (HT, "............x...", 95), (MT, ".............x..", 95), (LT, "..............xx", 111))


# ---------- VERSES ----------
VERSE_1 = [
    ("C4:8 C4:8 Eb4:8 F4:8 Eb4:4", "Cor-vin climbs the stairs"),
    (".:8 C4:8 Bb3:8 C4:8 Bb3:8 G3:4", "Dust lies on these seats"),
    ("Eb4:8 Eb4:8 F4:8 Eb4:8 Db4:4", "Pup-pets wait in rows"),
    None,
    ("C4:8 C4:8 Eb4:8 F4:8 Eb4:4", "For-ty years of strings"),
    (".:8 G3:8 Bb3:8 C4:8 C4:8 Bb3:4", "For-ty years of bows"),
    ("C4:8 Eb4:8 F4:8 Ab4:8 F4:4", "Morn-ing brings the flames"),
    None,
]

VERSE_2 = [
    ("C4:8 C4:8 Eb4:8 F4:8 Eb4:4", "Sil-ver fills the floor"),
    (".:8 C4:8 Bb3:8 C4:8 Bb3:8 G3:4", "Lace queen lifts her head"),
    ("Eb4:8 Eb4:8 F4:8 Ab4:8 F4:4", "Sol-dier drops his sword"),
    None,
    ("C4:8 Eb4:8 F4:8 G4:8 Eb4:4", "Clown un-locks the gate"),
    (".:8 G3:8 Bb3:8 C4:8 C4:8 Eb4:4", "Foot-steps fill the street"),
    ("C4:8 F4:8 Eb4:8 C4:8 F4:4", "Rain falls on their heads"),
    None,
]

for verse_name, verse_lines in [("Verse 1", VERSE_1), ("Verse 2", VERSE_2)]:
    s = SEC[verse_name]
    second = verse_name == "Verse 2"
    for i in range(8):
        b = s + i
        ch = B(b)["chord"]
        if verse_lines[i]:
            nt, wd = verse_lines[i]
            sing(b, nt, wd, vel=79 if not second else 95)

        if not second and i < 2:
            # First two bars: bass leads; guitar only answers in plain quarters.
            if i == 0:
                mel(b, "Bass", "Q[C2,C2,.,G1,C2] C2:4 Q[C2,.,Bb1,C2,.] .:4", 95)
                gtr(b, ".:2 .:4 X:4", level=-32)
            else:
                bass(b, "r:4 .:8 c:8 f:4 .:8 c:8")
                gtr(b, ".:4 M:4 .:4 X:4", level=-32)
        elif i % 2 == 0:
            gtr(b, RIFF_A if second else SOFT_A)
            bass(b, "r:4 .:4 f:4 f:8 c:8" if not second else "r:4 .:8 c:8 f:4 r:8 c:8")
        else:
            gtr(b, RIFF_B if second else SOFT_B)
            bass(b, "r:4 .:4 f:4 f:8 c:8")

        # Drums: half-time doom groove.
        if i == 7:
            drums(b, (K, "x.....x...x.....", 95),
                  (SN, "........X...x.x.", 95),
                  (CH, "x.x.x.x.x.x.....", 63),
                  (LT, ".............x.x", 95))
        elif i == 3:
            drums(b, (K, "x.....x.....x...", 95),
                  (SN, "........X.......", 95),
                  (CH, "x.x.x.x.x...x.x.", 63),
                  (HT, "............x...", 79),
                  (MT, "..............x.", 79))
        elif not second and i < 4:
            drums(b, (K, "x.........x....." if i % 2 == 0 else "x.......x.......", 79),
                  (SS, "........x.......", 79),
                  (CH, "x...x...x...x..." if i < 2 else "x.x.x.x.x.x.x.x.", 63))
        else:
            drums(b, (K, "x.....x...x....." if i % 2 == 0 else "x.......x.....x.", 95),
                  (SN, "........X.......", 95),
                  (RD if second else CH, "x.x.x.x.x.x.x.x.", 63 if not second else 79))
        if i == 0 and second:
            first_drum = next(e for e in EV["Drums"][b - 1] if e["start"] == 0)
            first_drum["pitches"].append(CR)
            first_drum["drum_vels"].append(95)

        if i in (3, 7):
            mel(b, "Lead Guitar", ANSWER[ch], 79 if not second else 95)
        if second and i >= 4:
            strings_bar(b, "b", 47)
        elif second and i in (2,):
            strings_bar(b, "a", 47)

# ---------- PRE-CHORUSES (simple triple 3/4) ----------
PRE_1 = [
    ("C4:8 C4:8 F4:8 F4:4", "See the tor-ches"),
    ("Eb4:8 Eb4:8 F4:8 Ab4:4", "See them trem-ble"),
    ("F4:8 F4:8 Ab4:8 F4:4", "Lift the scis-sors"),
    ("Ab4:8 Ab4:8 F4:8 Db4:4", "Give them free-dom"),
]
PRE_2 = [
    ("C4:8 C4:8 Eb4:8 F4:4", "Cor-vin stays here"),
    ("F4:8 F4:8 Eb4:8 C4:4", "Bows to no one"),
    ("Db4:8 F4:8 Ab4:8 Bb4:4", "Flames climb high-er"),
    ("Ab4:8 F4:8 Eb4:8 F4:4", "Then they turn back"),
]

for pre_name, pre_lines in [("Pre-Chorus 1", PRE_1), ("Pre-Chorus 2", PRE_2)]:
    s = SEC[pre_name]
    for i in range(4):
        b = s + i
        sing(b, *pre_lines[i], vel=79 + 16 * (i // 2))
        # Upbeat accents: the last eighth-position chords fall between the pulses.
        if i == 0:
            gtr(b, "g:8 p:8 g:8 M:8 g:4")
        elif i == 1:
            gtr(b, "p:8 M:8 p:8 M:8 p:8 M:8")
        elif i == 2:
            gtr(b, "p:8 X:8 p:8 X:8 M:4")
        else:
            gtr(b, "M:4 X:4 S:8 .:8")
        if i < 3:
            bass(b, ["r:4 f:4 .:8 c:8", "r:4 .:8 c:8 f:4", "r:4 f:4 f:8 c:8"][i])
        else:
            bass(b, "r:4 f:4 .:4")
        strings_bar(b, "waltz", [47, 47, 63, 79][i]) if i < 3 else add("Strings", b, 0, 2, STRING_VOICING["Db"], vel=79)
        if pre_name == "Pre-Chorus 2" and i == 1:
            mel(b, "Lead Guitar", ".:2 Ab4:4", 79)
        v = [63, 79, 95, 111][i]
        if i < 3:
            drums(b, (K, "x..........." if i == 0 else "x.....x.....", v),
                  (SN, "....x...x...", v - 16),
                  (CH, "x.x.x.x.x.x.", v - 16))
        else:
            drums(b, (K, "x...x...x...", 95),
                  (SN, "....x...x.x.", 95),
                  (HT, "........x...", 95),
                  (MT, "..........x.", 111))

# ---------- CHORUSES ----------
HOOK = "G4:8d F4:16 Eb4:8 F4:8 G4:4d"
CHORUS_VOX = [
    (HOOK, "Cut the sil-ver strings"),
    ("Ab4:4 Ab4:8 F4:8 Eb4:8 C4:4", "Send them through the door"),
    (HOOK, "Cut the sil-ver strings"),
    ("C5:8d Bb4:16 Ab4:8 F4:8 F4:4", "They will kneel no more"),
    ("Eb4:8 F4:8 Ab4:4 F4:8 Eb4:4", "Lit-tle wood-en hands"),
    ("F4:8 Ab4:8 Bb4:4 Ab4:8 F4:4", "O-pen in the rain"),
    ("Ab4:8d Ab4:16 F4:8 Eb4:8 Db4:4", "Dance be-yond these walls"),
    None,
]
FINAL_VOX = list(CHORUS_VOX)
FINAL_VOX[6] = ("Ab4:8d Ab4:16 F4:8 Eb4:8 Db4:4", "Home at last to-night")

CHORUS_A = "X:4d M:8 X:4 .:4"
CHORUS_B = "X:4 .:8 O:8 M:8 M:8 .:4"

for chor_name in ["Chorus 1", "Chorus 2", "Final Chorus"]:
    s = SEC[chor_name]
    final = chor_name == "Final Chorus"
    second = chor_name == "Chorus 2"
    for i in range(8):
        b = s + i
        ch = B(b)["chord"]
        line = (FINAL_VOX if final else CHORUS_VOX)[i]
        if line:
            sing(b, *line, vel=95 if not final else 111)

        if i == 4:
            # Tied continuation of the Ab chord anticipated at the end of the previous bar.
            gtr(b, "X:4 M:8 M:8 X:4 .:4")
            first = sorted(EV["Rhythm Guitar"][b - 1], key=lambda e: e["start"])[0]
            first["tie_in"] = True
            first["accent"] = False
            first.pop("text", None)
        elif final and i in (0, 2):
            gtr(b, RIFF_A)
        elif i == 7:
            gtr(b, "X:4 M:4 .:4 M:8 .:8" if not final else RIFF_B)
        else:
            gtr(b, CHORUS_A if i % 2 == 0 else CHORUS_B)

        # Bass enters with the shared downbeat, then leaves guitar's accents
        # and fills the spaces on beats 2 and 4.
        if i == 3:
            bass(b, "r:4 .:8 c:8 f:4 .:4")
        elif i == 7:
            bass(b, "r:4 .:4 f:4 f:8 c:8")
        elif i % 2 == 0:
            if final and i in (0, 2):
                bass(b, "r:4 .:4 f:4 f:8 c:8")
            else:
                bass(b, "r:4 .:8 c:8 f:4 f:8 c:8")
        else:
            bass(b, "r:8 .:8 f:4 .:4 r:8 c:8")

        # Anticipated change: Fm -> Ab on the "and" of beat 4.
        if i == 3:
            B(b)["push"] = "Ab"
            for trk in ("Rhythm Guitar", "Bass"):
                EV[trk][b - 1] = [e for e in EV[trk][b - 1]
                                  if not (e["pitches"] is None and e["start"] >= tick(3))]
            add("Rhythm Guitar", b, F(7, 2), F(1, 2), shape_pitches("Ab"), vel=111,
                accent=True, stroke="down", text="Ab5",
                fixed={p: sf for p, sf in zip(shape_pitches("Ab"), SHAPES["Ab"])}, chord="Ab")
            add("Bass", b, F(7, 2), F(1, 2), "Ab1", vel=95)

        if i == 7:
            if final:
                mel(b, "Lead Guitar", ".:2 Eb5:8 C5:8 G4:4", 95)
            elif second:
                mel(b, "Lead Guitar", ".:8 G4:8 F4:8 Eb4:8 F4:4 G4:4", 95)
            else:
                mel(b, "Lead Guitar", ".:4 G4:8d F4:16 Eb4:8 F4:8 G4:8 .:8", 95)
        elif second and i == 1:
            mel(b, "Lead Guitar", ".:2 .:4 C5:8 Ab4:8", 79)
        elif final and i in (1, 5):
            if i == 1:
                mel(b, "Lead Guitar", ".:2 .:4 Eb5:8 C5:8", 79)
            else:
                mel(b, "Lead Guitar", ".:2 .:4 C5:8 Ab4:8", 79)

        if i == 3:
            strings_bar(b, "short", 63 if not final else 79)
        elif chor_name == "Chorus 1" and i < 4:
            pass
        else:
            strings_bar(b, "a" if i % 2 == 0 else "b", 79 if final else 63)

        crash = i in (0, 4)
        if i == 7:
            drums(b, (CR, "X...............", 95),
                  (K, "x.....x.x.......", 95),
                  (SN, "....X.......xx..", 95),
                  (CH, "x.x.x.x.x.x.....", 79),
                  (HT, "..........x.....", 95),
                  (MT, "..............x.", 95),
                  (LT, "...............x", 111))
        elif i == 3:
            drums(b, (K, "x.....x.x.....x.", 95),
                  (SN, "....X.......X...", 111),
                  (CH, "x.x.x.x.x.x.x...", 79),
                  (OH, "..............X.", 95))
        else:
            kick = "x.....x.x......." if i % 2 == 0 else "x...x...x..x...."
            if final:
                kick = "x.....x...x...x." if i % 2 == 0 else "x..x..x.x.....x."
            elif second and i >= 4:
                kick = "x.....x.x.x....." if i % 2 == 0 else "x..x....x.....x."
            rows = [
                (K, kick, 95),
                (SN, "....X.......X...", 111),
                (RD if (second or final) else CH,
                 "..x.x.x.x.x.x.x." if crash else "x.x.x.x.x.x.x.x.", 79),
            ]
            if crash:
                rows.append((CR, "X...............", 111))
            if i == 5:
                rows.append((OH, "..............x.", 79))
            drums(b, *rows)

# ---------- RIFF TRADE: bass leads, guitar answers ----------
s = SEC["Riff Trade"]
# Bar 45: bass alone leads with a quintuplet call.
mel(s, "Bass", "Q[C2,.,C2,G1,.] C2:4 .:8 Bb1:8 C2:4", 95)
# Bar 46: guitar answers with the same rhythmic call; bass stays out until the end.
gtr(s + 1, "Q[X.pMg] X:4 M:4 .:4")
bass(s + 1, ".:2 .:4 .:8 c:8")

# Bar 47: bass leads again over Db.
mel(s + 2, "Bass", "Q[Db2,.,Db2,Ab1,.] Db2:4 .:8 Bb1:8 Db2:4", 95)
# Bar 48: guitar answers; both trade the last beat back toward the bridge.
gtr(s + 3, "Q[X.pMg] X:4 M:4 .:4")
bass(s + 3, ".:2 .:4 .:8 c:8")

drums(s, (K, "x.....x...x.....", 95), (SS, "........x.......", 79), (CH, "x...x...x...x...", 63))
drums(s + 1, (CR, "X...............", 95), (K, "x.....x...x.....", 95),
      (SN, "........X.......", 95), (CH, "x.x.x.x.x.x.x.x.", 63))
drums(s + 2, (K, "x.....x...x.....", 95), (SS, "........x.......", 79),
      (HT, "x...x...x...x...", 63))
drums(s + 3, (CR, "X...............", 95), (K, "x.....x...x.....", 95),
      (SN, "........X...x...", 95), (MT, "..............x.", 79), (LT, "...............x", 95))

# ---------- BRIDGE: 5:4 polymeter, 5 bars of 4/4 ----------
# Bass cycle = 5 beats x 4 cycles; lead cycle = 4 beats x 5 cycles.
s = SEC["Bridge"]

def add_global(track, bar, global_quarter, dur, content, vel=79, **flags):
    """Place a note on a timeline starting at 'bar', splitting across barlines with ties."""
    absolute = F(global_quarter)
    remaining = F(dur)
    bi = bar
    while absolute >= F(B(bi)["len"], Q):
        absolute -= F(B(bi)["len"], Q)
        bi += 1
    cont = False
    while remaining > 0:
        avail = F(B(bi)["len"], Q) - absolute
        take = min(avail, remaining)
        if content is not None:
            fl = dict(flags)
            if cont:
                fl["tie_in"] = True
                fl.pop("accent", None)
                fl.pop("text", None)
            add(track, bi, absolute, take, content, vel=vel, **fl)
        remaining -= take
        bi += 1
        absolute = F(0)
        cont = True

# Five-beat bass phrase: F2 (2 beats), C2 (1), two eighths, then a quarter rest.
POLY_BASS = [
    (F(0), F(2), "F2"),
    (F(2), F(1), "C2"),
    (F(3), F(1, 2), "F2"),
    (F(7, 2), F(1, 2), "Eb2"),
    (F(4), F(1), None),
]
for cycle in range(4):
    for off, du, pt in POLY_BASS:
        add_global("Bass", s, cycle * 5 + off, du, pt, vel=95 if off == 0 else 79,
                   accent=(off == 0))

# Lead: three half-note triplets per bar (3 against 4), repeating one 4-beat phrase.
for i in range(5):
    b = s + i
    if i in (0, 2):
        slow("Lead Guitar", b, "half", ["F4", "Ab4", "C5"], vel=63)
    elif i in (1, 3):
        slow("Lead Guitar", b, "half", ["C5", "Ab4", "F4"], vel=63)
    else:
        slow("Lead Guitar", b, "half", ["F4", "Ab4", "Bb4"], vel=79)


# Bridge vocals alternate with the lead: lead rests while Corvin sings.
for bi in (s + 1, s + 3):
    EV["Lead Guitar"][bi - 1] = []

def sing_slow(bar, notes, tail, words, vel=79):
    syllables = [z for w in words.split() for z in w.split("-")]
    assert len(syllables) == len(notes) + 1, (words, syllables, notes)
    for i, x in enumerate(notes):
        add("Voice", bar, F(2 * i, 3), F(2, 3), x, vel=vel, family="t3")
    add("Voice", bar, F(2 * len(notes), 3), F(3, 2) if len(notes) == 3 else F(1), tail, vel=vel)
    for z in syllables:
        LYRICS.append((bar, z))
    LYRIC_LINES.append(words)

sing_slow(s + 1, ["C4", "Eb4", "F4"], "Ab4", "Small hands reach back")
sing_slow(s + 3, ["Ab4", "F4", "Eb4"], "C4", "Lead him out-side")

# Strings enter late in the two vocal bars with a soft answering dyad.
for bi in (s + 1, s + 3):
    add("Strings", bi, F(7, 2), F(1, 2), ["F3", "C4"], vel=63)

# Use strings as a sparse 4-beat counterweight: one pulse pattern per bar.
for i in range(5):
    b = s + i
    if i in (0, 2):
        add("Strings", b, 0, 2, ["F3", "C4"], vel=47)
        add("Strings", b, 2, 2, ["Ab3", "C4"], vel=47)

# Rhythm guitar returns at the end of the bridge, with a short 3:4 polymetric syncopation.
# Brief dotted-eighth cycle: attacks on sixteenth slots 0, 3, 6, 9, then 12.
gtr(s + 3, "p:8d p:8d M:8d M:8d M:4", level=-16)
gtr(s + 4, "M:8d M:8d M:8d X:8d X:4")


for i in range(5):
    b = s + i
    if i < 4:
        drums(b, (K, "x.......x......." if i % 2 == 0 else "x.......x.....x.", 63 + (16 if i >= 2 else 0)),
              (SS, "....x.......x..." if i < 2 else "....x.......x..g", 63),
              (CH, "x...x...x...x...", 47))
    else:
        drums(b, (K, "x.....x.....x...", 95),
              (SN, "....x...x...x.x.", 95),
              (HT, "..x.............", 79),
              (MT, "..............x.", 95),
              (LT, "...............x", 111))

# ---------- OUTRO ----------
s = SEC["Outro"]
gtr(s, RIFF_A)
bass(s, "r:4 .:4 f:4 f:8 c:8")
mel(s, "Lead Guitar", THEME["Cm"], 95)
strings_bar(s, "a", 63)
drums(s, (CR, "X...............", 111), (K, "x.....x...x.....", 95),
      (SN, "........X.......", 95), (CH, "x.x.x.x.x.x.x.x.", 63))

gtr(s + 1, RIFF_B, level=-16)
bass(s + 1, "r:4 .:4 f:4 f:8 c:8", vel=79)
mel(s + 1, "Lead Guitar", ANSWER["Db"], 79)
strings_bar(s + 1, "b", 47)
drums(s + 1, (K, "x.......x.......", 79), (SN, "........x.......", 79),
      (CH, "x...x...x...x...", 47))

# Last statement of the theme, then bass alone echoes its opening figure.
gtr(s + 2, "v:4 .:4 p:4 .:4")
mel(s + 2, "Bass", "C2:4 .:4 .:2", 79)
mel(s + 2, "Lead Guitar", "G4:8d F4:16 Eb4:8 F4:8 Eb4:4 .:4", 63)
add("Strings", s + 2, 0, 2, ["G3", "C4", "Eb4"], vel=47)
drums(s + 2, (K, "x...............", 63), (SS, "........x.......", 47))

gtr(s + 3, "w:1")
bass(s + 3, "r:1", vel=63)
mel(s + 3, "Lead Guitar", "C4:1", 47)
strings_bar(s + 3, "end", 47)
drums(s + 3, (K, "x...............", 63), (CR, "x...............", 47))

if __name__ == "__main__":
    build_file()
