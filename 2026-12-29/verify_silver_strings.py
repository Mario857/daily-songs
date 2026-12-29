#!/usr/bin/env python3
"""Read-back checks for Cut the Silver Strings."""
import json
import os
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
import guitarpro as gp

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "01_Cut_the_Silver_Strings_gothic-doom-metal_C-phrygian_drop-C-fourths.gp5")
meta = json.load(open(os.path.join(HERE, "song-data.json")))
song = gp.parse(PATH)
errors = []

def check(cond, msg):
    if not cond:
        errors.append(msg)

NAMES = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
def nn(p):
    return f"{NAMES[p % 12]}{p // 12 - 1}"

SCALE = {0, 1, 3, 5, 7, 8, 10}
check(song.title == meta["title"], "title mismatch")
check(song.tempo == meta["tempo"], "tempo mismatch")
check(len(song.measureHeaders) == len(meta["bars"]), "bar count mismatch")

expected_markers = {s["start"]: s["name"] for s in meta["sections"]}
total_ticks = F(0)
for i, h in enumerate(song.measureHeaders):
    n = i + 1
    meter = f"{h.timeSignature.numerator}/{h.timeSignature.denominator.value}"
    check(meter == meta["bars"][i]["meter"], f"bar {n}: meter {meter}")
    marker = h.marker.title if h.marker else None
    check(marker == expected_markers.get(n), f"bar {n}: marker {marker}")
    check(h.start == 960 + total_ticks, f"bar {n}: header start")
    total_ticks += F(h.length)

seconds = float(total_ticks) / 960 * 60 / song.tempo
check(170 <= seconds <= 195, f"length {seconds:.2f}s out of range")

notes = defaultdict(list)   # tied continuations merged into sounding notes
bar_dump = defaultdict(dict)
frets = defaultdict(list)
outside = []
bad_bars = 0
bar_checks = 0

for tr in song.tracks:
    tuning = {st.number: st.value for st in tr.strings}
    active = {}
    for bi, m in enumerate(tr.measures):
        n = bi + 1
        h = song.measureHeaders[bi]
        voice = m.voices[0]
        pos = F(0)
        dump = []
        for beat in voice.beats:
            d = F(beat.duration.time)
            absolute = F(h.start - 960) + pos
            if beat.notes:
                seen = set()
                desc = []
                for nt in beat.notes:
                    check(nt.string not in seen, f"{tr.name} bar {n}: duplicate string")
                    seen.add(nt.string)
                    if tr.isPercussionTrack:
                        desc.append(str(nt.value))
                        continue
                    p = tuning[nt.string] + nt.value + tr.offset
                    frets[tr.name].append(nt.value)
                    desc.append(("~" if nt.type == gp.NoteType.tie else "") + nn(p) + f"(s{nt.string}f{nt.value})")
                    if p % 12 not in SCALE and nt.type != gp.NoteType.dead:
                        outside.append((tr.name, n, nn(p)))
                    if nt.type == gp.NoteType.tie:
                        prev = active.get(nt.string)
                        if prev is None or prev["end"] != absolute or prev["pitch"] != p:
                            errors.append(f"{tr.name} bar {n}: orphan tie at {float(pos)/960}")
                        else:
                            prev["end"] = absolute + d
                    else:
                        item = dict(track=tr.name, bar=n, start=absolute, end=absolute + d,
                                    offset=pos, pitch=p, fret=nt.value, string=nt.string,
                                    vel=nt.velocity, text=beat.text)
                        notes[tr.name].append(item)
                        active[nt.string] = item
                dump.append(f"{float(pos)/960:g}:" + "+".join(desc) + f"/{float(d)/960:g}")
            pos += d
        bar_checks += 1
        if pos != h.length:
            bad_bars += 1
            errors.append(f"{tr.name} bar {n}: duration {pos} != {h.length}")
        bar_dump[tr.name][n] = " ".join(dump) if dump else "(rest)"

check(not outside, f"out-of-scale notes: {outside}")

def chord_at(bar, offset):
    b = meta["bars"][bar - 1]
    if b["push"] and offset >= 3360:
        return b["push"]
    return b["chord"]

# Each note against the chord palette in force, including sustained portions.
palette_issues = []
for t, ns in notes.items():
    for e in ns:
        for bi, h in enumerate(song.measureHeaders):
            hs = F(h.start - 960)
            he = hs + h.length
            if e["end"] <= hs or e["start"] >= he:
                continue
            b = meta["bars"][bi]
            segments = [(hs, he, b["chord"])]
            if b["push"]:
                segments = [(hs, hs + 3360, b["chord"]), (hs + 3360, he, b["push"])]
            for a, z, c in segments:
                if e["start"] < z and e["end"] > a:
                    if e["pitch"] % 12 not in meta["chords"][c]["safe"]:
                        palette_issues.append((t, bi + 1, nn(e["pitch"]), c))
check(not palette_issues, f"notes outside chord-safe palette: {palette_issues}")

# Semitone clashes between parts, and within each part.
pitched = [t.name for t in song.tracks if not t.isPercussionTrack]
rubs = Counter()
rub_examples = []
for ai in range(len(pitched)):
    for bi in range(ai, len(pitched)):
        a, b = pitched[ai], pitched[bi]
        for x in notes[a]:
            for y in notes[b]:
                if a == b and y["start"] < x["start"]:
                    continue
                if x is y:
                    continue
                if x["start"] < y["end"] and y["start"] < x["end"]:
                    if (x["pitch"] - y["pitch"]) % 12 in (1, 11):
                        rubs[(a, b)] += 1
                        if len(rub_examples) < 12:
                            rub_examples.append((a, b, x["bar"], nn(x["pitch"]), nn(y["pitch"])))
check(not rubs, f"semitone rubs: {dict(rubs)} {rub_examples}")

# Bass function and register.
bass_on = 0
bass_bad = []
for e in notes["Bass"]:
    c = chord_at(e["bar"], e["offset"])
    if e["offset"] % 960 == 0:
        bass_on += 1
        cd = meta["chords"][c]
        if e["pitch"] % 12 not in (cd["root"], cd["fifth"]):
            bass_bad.append((e["bar"], float(e["offset"]) / 960, nn(e["pitch"]), c))
check(not bass_bad, f"bass on-beat notes not root/fifth: {bass_bad}")

min_gap = 999
gap_bad = []
for x in notes["Bass"]:
    for t in pitched:
        if t == "Bass":
            continue
        for y in notes[t]:
            if x["start"] < y["end"] and y["start"] < x["end"]:
                gap = y["pitch"] - x["pitch"]
                min_gap = min(min_gap, gap)
                if gap < 5:
                    gap_bad.append((x["bar"], t, nn(x["pitch"]), nn(y["pitch"]), gap))
check(not gap_bad, f"bass less than a fourth below other parts: {len(gap_bad)} {gap_bad[:15]}")

# Rhythm guitar chords: only root, fifth and octave of the labelled chord.
groups = defaultdict(list)
for e in notes["Rhythm Guitar"]:
    groups[(e["bar"], e["offset"])].append(e)
chord_count = 0
top_lines = defaultdict(list)
for (bar, off), es in sorted(groups.items()):
    c = chord_at(bar, off)
    cd = meta["chords"][c]
    pcs = {e["pitch"] % 12 for e in es}
    check(pcs <= {cd["root"], cd["fifth"]}, f"Rhythm Guitar bar {bar}: chord tones don't match {c}")
    if len(es) > 1:
        chord_count += 1
    top = nn(max(e["pitch"] for e in es))
    if not top_lines[bar] or top_lines[bar][-1] != top:
        top_lines[bar].append(top)

# Playability.
max_frets = {}
fast_jumps = []
for t, fs in frets.items():
    max_frets[t] = max(fs)
    check(min(fs) >= 0 and max(fs) <= 17, f"{t}: fret range")
for t in ("Rhythm Guitar", "Lead Guitar", "Bass"):
    last = {}
    for e in notes[t]:
        prev = last.get(e["string"])
        if prev and e["fret"] > 0 and prev["fret"] > 0:
            if e["start"] - prev["start"] <= 480 and abs(e["fret"] - prev["fret"]) > 4:
                fast_jumps.append((t, e["bar"], prev["fret"], e["fret"]))
        last[e["string"]] = e
check(not fast_jumps, f"fast same-string jumps > 4 frets: {fast_jumps}")

chords_spread = 0
spans = defaultdict(list)
for t in pitched:
    g = defaultdict(list)
    for e in notes[t]:
        g[(e["bar"], e["offset"])].append(e["fret"])
    for (bar, _), fs in g.items():
        fr = [f for f in fs if f > 0]
        if fr:
            spread = max(fr) - min(fr)
            spans[t].append(spread)
            if spread > 4:
                errors.append(f"{t} bar {bar}: chord stretch {spread}")

# Lyrics.
lyric_track = song.lyrics.trackChoice
check(lyric_track == [t.name for t in song.tracks].index("Voice") + 1, f"lyric track {lyric_track}")
text = song.lyrics.lines[0].lyrics
parsed_syllables = [z for w in text.replace(",", " ").split() for z in w.split("-") if z]
check(parsed_syllables == meta["lyrics"], "lyrics differ after read-back")
check(len(parsed_syllables) == len(notes["Voice"]),
      f"syllables {len(parsed_syllables)} != vocal notes {len(notes['Voice'])}")

# Tuplet and polymeter positions.
def attacks(t, bar):
    return [str(x) for x in sorted({F(e["offset"], 960) for e in notes[t] if e["bar"] == bar})]

expected_riff_a = ["0", "1/5", "3/5", "4/5", "1", "2", "12/5", "13/5", "14/5"]
expected_riff_a = sorted(set(["0", "1/5", "3/5", "4/5", "1", "2", "12/5", "13/5", "14/5"]), key=F)
check(attacks("Rhythm Guitar", 3) == expected_riff_a,
      f"bar 3 riff positions {attacks('Rhythm Guitar', 3)} != {expected_riff_a}")

bridge = next(s for s in meta["sections"] if s["name"] == "Bridge")
bs = song.measureHeaders[bridge["start"] - 1].start - 960
bridge_len = sum(song.measureHeaders[bridge["start"] - 1 + i].length for i in range(bridge["count"]))
# Pitch-based cycles: verify the bass cycle repeats every five quarter notes.
bass_bridge = [(F(e["start"] - bs, 960), e["pitch"]) for e in notes["Bass"]
               if bs <= e["start"] < bs + bridge_len]
cycle = [(p, x) for p, x in bass_bridge if p < 5]
expected_cycle = [(p + 5 * c, x) for c in range(4) for p, x in cycle]
check(bass_bridge == expected_cycle, f"bridge bass polymeter mismatch: {bass_bridge}")
check(bridge_len == 20 * 960, "bridge length")

# Tuplets stored in the file.
tup = Counter()
for tr in song.tracks:
    for m in tr.measures:
        for bt in m.voices[0].beats:
            tp = bt.duration.tuplet
            if (tp.enters, tp.times) != (1, 1):
                tup[(tr.name, f"{bt.duration.value}", f"{tp.enters}:{tp.times}")] += 1

drum = next(t for t in song.tracks if t.isPercussionTrack)
sigs = []
for m in drum.measures:
    sig = tuple((b.duration.time, tuple((n.value, n.velocity) for n in b.notes)) for b in m.voices[0].beats)
    sigs.append(sig)
longest = run = 1
for a, b in zip(sigs, sigs[1:]):
    run = run + 1 if a == b else 1
    longest = max(longest, run)

# Bass independence: bass attacks that occur while rhythm guitar is silent.
silent_fills = 0
same_attack = 0
g_attacks = {e["start"] for e in notes["Rhythm Guitar"]}
for e in notes["Bass"]:
    if e["start"] in g_attacks:
        same_attack += 1
    if not any(g["start"] <= e["start"] < g["end"] for g in notes["Rhythm Guitar"]):
        silent_fills += 1

print(f"File: {os.path.basename(PATH)}")
print(f"GP version: {song.versionTuple}; title: {song.title}; tempo: {song.tempo}")
print(f"Bars: {len(song.measureHeaders)}; tracks: {len(song.tracks)}; length: {int(seconds)//60}:{seconds%60:04.1f}")
print(f"Bar checks: {bar_checks}; bad bars: {bad_bars}")
print("Sections:", " | ".join(f"{s['start']} {s['name']} ({s['meter']})" for s in meta["sections"]))
print("Pitched notes:", sum(len(v) for v in notes.values()), "outside scale:", len(outside),
      "outside chord palette:", len(palette_issues))
print("Semitone rubs:", sum(rubs.values()))
print(f"Bass on-beat notes: {bass_on}; not root/5th: {len(bass_bad)}; minimum gap below other parts: {min_gap}")
print(f"Bass attacks: {len(notes['Bass'])}; in rhythm-guitar rests: {silent_fills}; simultaneous with guitar attack: {same_attack}")
print("Rhythm guitar multi-note chords checked:", chord_count)
print("Highest frets:", max_frets)
print("Fast same-string jumps:", len(fast_jumps))
print(f"Lyrics: {len(parsed_syllables)} syllables; voice notes: {len(notes['Voice'])}")
vr = [e["pitch"] for e in notes["Voice"]]
print("Voice range:", nn(min(vr)), "-", nn(max(vr)))
print(f"Drums: {len(set(sigs))} distinct bars; longest identical run: {longest}")
print("Main riff attacks, bar 3 (quarter-note offsets):", attacks("Rhythm Guitar", 3))
print("Bridge bass cycle starts at quarter offsets:", [c * 5 for c in range(4)])
print("Tuplets:", dict(tup))
print("Chorus 1 highest rhythm-guitar notes:", {b: top_lines[b] for b in range(17, 25)})

if "--dump" in sys.argv:
    wanted = sys.argv[sys.argv.index("--dump") + 1]
    chosen = range(1, len(song.measureHeaders) + 1) if wanted == "all" else [int(x) for x in wanted.split(",")]
    for b in chosen:
        print(f"--- bar {b}: {meta['bars'][b-1]['chord']} {meta['bars'][b-1]['meter']}")
        for tr in song.tracks:
            print(f"  {tr.name}: {bar_dump[tr.name][b]}")

if errors:
    print(f"FAIL ({len(errors)} errors)")
    for e in errors[:60]:
        print(" -", e)
    sys.exit(1)
print("PASS")
