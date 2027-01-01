#!/usr/bin/env python3
"""Read-back checks for The January Sea. Reads the saved GP5 and its plan."""
import json
import sys
from pathlib import Path
from fractions import Fraction as F
from collections import Counter, defaultdict
import guitarpro as gp

HERE = Path(__file__).resolve().parent
plan = json.loads((HERE / "january_sea_plan.json").read_text())
song = gp.parse(str(HERE / plan["file"]))
errors = []

def check(cond, msg):
    if not cond:
        errors.append(msg)

NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
def nm(p):
    return NAMES[p % 12] + str(p // 12 - 1)

check(song.title == plan["title"], "title mismatch")
check(song.tempo == plan["tempo"], "tempo mismatch")
check(len(song.measureHeaders) == len(plan["bars"]), "bar count mismatch")

bar_start = []
total = F(0)
for i, (h, pb) in enumerate(zip(song.measureHeaders, plan["bars"])):
    meter = f"{h.timeSignature.numerator}/{h.timeSignature.denominator.value}"
    check(meter == pb["meter"], f"bar {i+1}: meter {meter}, expected {pb['meter']}")
    marker = h.marker.title if h.marker else None
    check(marker == pb["marker"], f"bar {i+1}: marker {marker}, expected {pb['marker']}")
    bar_start.append(total)
    total += F(h.length, 240)
bar_start.append(total)

def chord_at(bi, local):
    pb = plan["bars"][bi]
    if "change" in pb and local >= pb["change"]:
        return pb["next"]
    return pb["chord"]

notes = {}
frets = {}
drum_bars = []
top_line = []
checked = 0

for t in song.tracks:
    tuning = [s.value for s in t.strings]
    check(tuning == plan["tunings"][t.name], f"{t.name}: tuning mismatch")
    check(len(t.measures) == len(plan["bars"]), f"{t.name}: measure count")
    ns = []
    active = {}
    fs = []
    for bi, m in enumerate(t.measures):
        voice = m.voices[0]
        pos = F(0)
        sig = []
        for beat in voice.beats:
            d = beat.duration
            dur = F(16, d.value)
            if d.isDotted:
                dur *= F(3, 2)
            dur *= F(d.tuplet.times, d.tuplet.enters)
            seen = set()
            if beat.status == gp.BeatStatus.normal:
                for n in beat.notes:
                    check(n.string not in seen, f"{t.name} bar {bi+1}: duplicate string")
                    seen.add(n.string)
                    check(1 <= n.string <= len(tuning), f"{t.name}: bad string")
                    pitch = n.value if t.isPercussionTrack else tuning[n.string - 1] + n.value + t.offset
                    absolute = bar_start[bi] + pos
                    if n.type == gp.NoteType.tie:
                        prev = active.get(n.string)
                        if prev is None or prev["end"] != absolute:
                            errors.append(f"{t.name} bar {bi+1}: orphan tie on string {n.string}")
                        else:
                            prev["end"] = absolute + dur
                            check(prev["pitch"] == pitch, f"{t.name} bar {bi+1}: tie pitch mismatch")
                    else:
                        item = dict(start=absolute, end=absolute + dur, pitch=pitch, bar=bi,
                                    local=pos, string=n.string, fret=n.value,
                                    dead=n.type == gp.NoteType.dead, accent=n.effect.accentuatedNote,
                                    vel=n.velocity)
                        ns.append(item)
                        active[n.string] = item
                    if not t.isPercussionTrack:
                        fs.append(n.value)
                    if t.isPercussionTrack:
                        sig.append((str(pos), n.value))
            pos += dur
        checked += 1
        expected = F(m.header.length, 240)
        check(pos == expected, f"{t.name} bar {bi+1}: duration {pos}, expected {expected}")
        if t.isPercussionTrack and sig:
            drum_bars.append((bi, str(plan["bars"][bi]["meter"]) + repr(sig)))
    notes[t.name] = ns
    if not t.isPercussionTrack:
        frets[t.name] = (min(fs), max(fs)) if fs else None
        check(all(0 <= f <= 15 for f in fs), f"{t.name}: fret out of range {frets[t.name]}")

pitched = [t.name for t in song.tracks if not t.isPercussionTrack]

# Scale
outside = []
count = 0
for tn in pitched:
    for n in notes[tn]:
        if n["dead"]:
            continue
        count += 1
        if n["pitch"] % 12 not in plan["scale"]:
            outside.append((tn, n["bar"] + 1, nm(n["pitch"])))
check(not outside, f"out-of-scale notes: {outside}")

# Notes must stop at barlines unless tied into a bar with the same harmony,
# and must not ring across an anticipated chord change.
crossings = 0
for tn in pitched:
    for n in notes[tn]:
        bi = n["bar"]
        endbar = bar_start[bi + 1]
        pb = plan["bars"][bi]
        if "change" in pb:
            change = bar_start[bi] + pb["change"]
            if n["start"] < change < n["end"]:
                errors.append(f"{tn} bar {bi+1}: note rings across chord change")
        if n["end"] > endbar:
            crossings += 1
            if tn != "Bass" or plan["bars"][bi]["section"] != "Rebuild":
                if bi + 1 not in plan["anticipated"]:
                    errors.append(f"{tn} bar {bi+1}: unexpected cross-bar sustain")

# Half-step clashes between every pair, including different notes within one track.
rubs = []
pair_counts = Counter()
for ai, a in enumerate(pitched):
    for b in pitched[ai:]:
        bn = sorted(notes[b], key=lambda x: x["start"])
        for x in notes[a]:
            if x["dead"]:
                continue
            for y in bn:
                if y["start"] >= x["end"]:
                    break
                if y["end"] <= x["start"]:
                    continue
                if a == b and id(y) <= id(x):
                    continue
                if abs(x["pitch"] - y["pitch"]) % 12 in (1, 11):
                    pair_counts[(a, b)] += 1
                    rubs.append((a, b, x["bar"] + 1, float(x["local"]), nm(x["pitch"]),
                                 y["bar"] + 1, float(y["local"]), nm(y["pitch"])))
check(not rubs, f"{len(rubs)} semitone rubs")

# Bass rules
bass = sorted(notes["Bass"], key=lambda n: n["start"])
onbeat = 0
approaches = 0
bass_issues = []
for k, n in enumerate(bass):
    bi, local = n["bar"], n["local"]
    ch = chord_at(bi, local)
    tr = plan["triads"][ch]
    meter = plan["bars"][bi]["meter"]
    if meter == "9/8":
        is_beat = local % 6 == 0
    elif meter == "7/8":
        is_beat = local in (0, 4, 8)
    else:
        is_beat = local % 4 == 0
    pc = n["pitch"] % 12
    if is_beat:
        onbeat += 1
        if pc not in (tr["root"], tr["fifth"]):
            bass_issues.append(f"bar {bi+1} slot {local}: on-beat {nm(n['pitch'])} over {ch}")
    else:
        if pc in (tr["root"], tr["fifth"]):
            continue
        nxt = bass[k + 1] if k + 1 < len(bass) else None
        if nxt and abs(nxt["pitch"] - n["pitch"]) in (1, 2) and (n["end"] - n["start"]) <= 2:
            approaches += 1
        else:
            bass_issues.append(f"bar {bi+1} slot {local}: off-beat {nm(n['pitch'])} over {ch}")
check(not bass_issues, "bass issues: " + "; ".join(bass_issues))

min_sep = None
sep_issues = []
for tn in ("Acoustic Guitar", "Piano", "Strings"):
    other = sorted(notes[tn], key=lambda x: x["start"])
    for x in bass:
        for y in other:
            if y["start"] >= x["end"]:
                break
            if y["end"] > x["start"]:
                sep = y["pitch"] - x["pitch"]
                min_sep = sep if min_sep is None else min(min_sep, sep)
                if sep < 5:
                    sep_issues.append((tn, x["bar"] + 1, nm(x["pitch"]), nm(y["pitch"])))
check(not sep_issues, f"bass too close to chords: {sep_issues[:10]}")

# Playability: same-string leaps in quick succession.
jumps = []
for tn in pitched:
    last = {}
    by_start = defaultdict(list)
    for n in notes[tn]:
        by_start[n["start"]].append(n)
    for st in sorted(by_start):
        group = by_start[st]
        fr = [n["fret"] for n in group if n["fret"] > 0]
        if fr and max(fr) - min(fr) > 5:
            jumps.append((tn, group[0]["bar"] + 1, "span", fr))
        for n in group:
            prev = last.get(n["string"])
            if prev and n["start"] - prev["start"] <= 2:
                if prev["fret"] and n["fret"] and abs(prev["fret"] - n["fret"]) > 4:
                    jumps.append((tn, n["bar"] + 1, n["string"], prev["fret"], n["fret"]))
            last[n["string"]] = n
check(not jumps, f"fast jumps: {len(jumps)} {jumps[:20]}")

# Lyrics
voice_track = next(t for t in song.tracks if t.name == "Voice")
check(song.lyrics.trackChoice == voice_track.number, "lyrics assigned to wrong track")
check(voice_track.channel.instrument == 53, "voice sound is not a voice")
lyric_text = " ".join(l.lyrics for l in song.lyrics.lines if l and l.lyrics)
syllables = [s for w in lyric_text.split() for s in w.split("-") if s]
sung = notes["Voice"]
check(len(syllables) == len(sung), f"lyrics {len(syllables)} syllables vs {len(sung)} sung notes")
voice_range = (min(n["pitch"] for n in sung), max(n["pitch"] for n in sung))

# Chord-carried tune
ac_groups = defaultdict(list)
for n in notes["Acoustic Guitar"]:
    ac_groups[(n["bar"] + 1, float(n["local"]))].append(n["pitch"])
actual_tops = [[b, s, max(ps)] for (b, s), ps in sorted(ac_groups.items())]
check(actual_tops == plan["acoustic_tops"], "acoustic top-note line differs from plan")

# Anticipated changes
for b in plan["anticipated"]:
    bi = b - 1
    at = bar_start[bi] + plan["bars"][bi]["change"]
    hits = [n for n in notes["Acoustic Guitar"] if n["start"] == at]
    check(bool(hits) and all(n["end"] > bar_start[bi + 1] for n in hits),
          f"bar {b}: anticipated chord is not tied into next bar")
    check(not any(n["start"] == bar_start[bi + 1] for n in notes["Acoustic Guitar"]),
          f"bar {b+1}: downbeat restruck after anticipation")

# Polymeter
rb = plan["rebuild"]
rb0 = bar_start[rb[0] - 1]
poly = [n for n in bass if n["bar"] + 1 in rb]
cycle_starts = [float((n["start"] - rb0) / 4) for n in poly if n["accent"]]
check(cycle_starts == [0.0, 5.0, 10.0, 15.0], f"polymeter accents {cycle_starts}")

# Triplets read from file
triplet_counts = Counter()
for t in song.tracks:
    for m in t.measures:
        for beat in m.voices[0].beats:
            if beat.status == gp.BeatStatus.normal and beat.duration.tuplet.enters == 3:
                triplet_counts[(t.name, beat.duration.value)] += 1
check(any(v == 2 for (_, v) in triplet_counts), "no half-note triplets")
check(any(v == 4 for (_, v) in triplet_counts), "no quarter-note triplets")
check(any(v == 8 for (_, v) in triplet_counts), "no eighth-note triplets")

# Drums
distinct = len(set(s for _, s in drum_bars))
longest = run = 0
previous = None
prevbar = -2
for bi, s in drum_bars:
    if s == previous and bi == prevbar + 1:
        run += 1
    else:
        run = 1
    longest = max(longest, run)
    previous, prevbar = s, bi
check(longest <= 2, f"drum pattern repeated {longest} bars in a row")

seconds = float(total) / 4 * 60 / song.tempo
check(170 <= seconds <= 195, f"length {seconds:.1f}s outside range")

print(f"{song.title}: {len(song.measureHeaders)} bars, {len(song.tracks)} tracks, {song.tempo} BPM")
print(f"Duration: {int(seconds // 60)}:{seconds % 60:04.1f}")
print(f"Track-bars checked: {checked}")
print("Sections:", " | ".join(f"{i+1} {h.marker.title}" for i, h in enumerate(song.measureHeaders) if h.marker))
print("Meters:", dict(Counter(plan_b["meter"] for plan_b in plan["bars"])))
print(f"Pitched notes: {count}; outside Bb Lydian: {len(outside)}")
print(f"Semitone rubs: {len(rubs)} {dict(pair_counts)}")
for r in rubs[:30]:
    print("  rub:", r)
print("Fret ranges:", frets)
print(f"Bass: {len(bass)} notes, {onbeat} on-beat, {approaches} off-beat approaches; minimum separation from chord instruments: {min_sep} semitones")
print(f"Lyrics: {len(syllables)} syllables, {len(sung)} sung notes; voice range {nm(voice_range[0])}-{nm(voice_range[1])}")
print("Triplets:", {f"{k[0]} 1/{k[1]}": v for k, v in sorted(triplet_counts.items())})
print("Rebuild bass cycle starts (quarter-note offsets):", cycle_starts)
print(f"Drums: {len(drum_bars)} played bars, {distinct} distinct, longest identical run {longest}")

print("Acoustic highest note at each chord (first attack in bar / early change):")
for bi in range(len(plan["bars"])):
    entries = [(s, top) for (b, s), top in [((a[0], a[1]), a[2]) for a in actual_tops] if b == bi + 1]
    if entries:
        labels = []
        prev_ch = None
        for s, top in entries:
            ch = chord_at(bi, F(s))
            if ch != prev_ch:
                labels.append(f"{ch}:{nm(top)}")
                prev_ch = ch
        print(f"{bi+1}:" + ",".join(labels), end="  ")
        if (bi + 1) % 8 == 0:
            print()
print()

if errors:
    for e in errors:
        print("ERROR:", e)
    print("FAIL")
    sys.exit(1)
print("PASS")
