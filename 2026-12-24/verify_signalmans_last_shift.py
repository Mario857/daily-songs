#!/usr/bin/env python3
"""Read-back verification for The Signalman's Last Shift. Run: python3 -B verify_signalmans_last_shift.py"""
import json, os, sys
import guitarpro as gp

HERE = os.path.dirname(os.path.abspath(__file__))
GP5 = os.path.join(HERE, "01_The_Signalmans_Last_Shift_prog-alt-rock_D-dorian_drop-D.gp5")
OUTJ = os.path.join(HERE, "01_The_Signalmans_Last_Shift_verify.json")
song = gp.parse(GP5)

DORIAN = {2, 4, 5, 7, 9, 11, 0}
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
def nm(p): return NAMES[p % 12] + str(p // 12 - 1)

# harmony map (same as the composition plan)
CH = {}
def setch(a, seq):
    for i, c in enumerate(seq): CH[a + i] = c
setch(1,  ["Dm7", "Dm7", "F6", "C"])
setch(5,  ["Dm7", "Dm7", "F6", "C", "Dm7", "Am7", "F6", "G", "Dm7", "Dm7", "F6", "C"])
setch(17, ["Dm7", "F6", "C", "Am7", "Dm7", "F6", "G", "Dm7"])
setch(25, ["Dm7", "G", "C", "Am7", "Dm7", "G", "F6", "C"])
setch(33, ["Dm7", "F6", "C", "Am7", "Dm7", "F6", "G", "Em7", "Dm7", "F6", "C", "G"])
setch(45, ["Dm7", "F6", "G", "Dm7"])
setch(49, ["Dm7", "G", "C", "Am7", "Dm7", "G", "F6", "C"])
setch(57, ["Dm7", "Dm7", "F6", "F6", "C", "C", "G", "G"])
setch(65, ["Dm7", "F6", "C", "Am7", "Dm7", "G", "Em7", "Dm7"])
setch(73, ["Dm7", "G", "C", "Am7", "Dm7", "G", "F6", "C"])
setch(81, ["Dm7", "F6", "C", "G", "Dm7", "Dm7", "Dm7"])
ROOTPC = {"Dm7": 2, "F6": 5, "G": 7, "C": 0, "Am7": 9, "Em7": 4}
FIFTHPC = {c: (r + 7) % 12 for c, r in ROOTPC.items()}

tracks = song.tracks
names = [t.name for t in tracks]
NB = len(song.measureHeaders)
report = {"file": os.path.basename(GP5), "title": song.title, "tempo": song.tempo, "bars": NB, "tracks": names}
fails = []

# ---------- timeline per track: list of notes with absolute tick spans
def bar_starts():
    return [h.start - 960 for h in song.measureHeaders]
BS = bar_starts()

def timeline(track):
    """returns list of dict(bar, start, end, pitches, strings, frets, dead, vel, tie, trip) per beat that sounds, and beat sums"""
    out, sums = [], []
    for bi, m in enumerate(track.measures):
        v = m.voices[0]
        t = BS[bi]; total = 0
        for beat in v.beats:
            d = beat.duration.time
            sounding = beat.status == gp.BeatStatus.normal
            notes = []
            for n in beat.notes:
                tie = n.type == gp.NoteType.tie
                dead = n.type == gp.NoteType.dead
                p = track.strings[n.string - 1].value + n.value + track.offset
                notes.append(dict(string=n.string, fret=n.value, pitch=p, dead=dead, tie=tie, vel=n.velocity))
            out.append(dict(bar=bi + 1, start=t, end=t + d, notes=notes, sounding=sounding, rest=beat.status != gp.BeatStatus.normal,
                            trip=(beat.duration.tuplet.enters, beat.duration.tuplet.times), text=beat.text,
                            dotted=beat.duration.isDotted, value=beat.duration.value))
            t += d; total += d
        sums.append(total)
    return out, sums

TL, SUMS = {}, {}
for t in tracks:
    TL[t.name], SUMS[t.name] = timeline(t)

# 1. bar sums
bar_sum_errors = []
for t in tracks:
    for bi, s in enumerate(SUMS[t.name]):
        if s != 3840:
            bar_sum_errors.append((t.name, bi + 1, s))
    if len(t.measures) != NB:
        bar_sum_errors.append((t.name, "measure count", len(t.measures)))
ts_bad = [i + 1 for i, h in enumerate(song.measureHeaders) if h.timeSignature.numerator != 4 or h.timeSignature.denominator.value != 4]
report["bar_sum_errors"] = len(bar_sum_errors); report["bar_sum_error_list"] = bar_sum_errors[:20]
report["non_4_4_bars"] = ts_bad
report["markers"] = {h.marker.title: h.number for h in song.measureHeaders if h.marker and h.marker.title}

# note spans: merge ties into sustained spans
pitched = [t for t in tracks if not t.isPercussionTrack]
SPANS = {}
for t in pitched:
    spans = []
    open_by_string = {}
    for bt in TL[t.name]:
        if bt["rest"]:
            open_by_string.clear(); continue
        cur_strings = set()
        for n in bt["notes"]:
            cur_strings.add(n["string"])
            if n["tie"] and n["string"] in open_by_string:
                sp = open_by_string[n["string"]]; sp["end"] = bt["end"]; continue
            sp = dict(track=t.name, bar=bt["bar"], start=bt["start"], end=bt["end"], pitch=n["pitch"], dead=n["dead"],
                      string=n["string"], fret=n["fret"], vel=n["vel"], beat_start=bt["start"])
            spans.append(sp); open_by_string[n["string"]] = sp
        for s_ in list(open_by_string):
            if s_ not in cur_strings:
                del open_by_string[s_]
    SPANS[t.name] = spans

# 2. key
outside = [(s["track"], s["bar"], nm(s["pitch"])) for t in pitched for s in SPANS[t.name] if not s["dead"] and s["pitch"] % 12 not in DORIAN]
report["notes_outside_D_dorian"] = len(outside); report["outside_list"] = outside[:20]
report["pitched_note_count"] = sum(1 for t in pitched for s in SPANS[t.name] if not s["dead"])

# 3. lyrics
voice = [t for t in tracks if t.name == "Voice"][0]
sung = 0
for bt in TL["Voice"]:
    if bt["rest"]: continue
    for n in bt["notes"]:
        if not n["tie"]: sung += 1
lyr = song.lyrics
lines = [l.lyrics for l in lyr.lines if l.lyrics.strip()]
text = " ".join(lines)
syll = [x for x in text.replace("-", " ").split() if x]
report["lyrics_track_choice"] = lyr.trackChoice
report["lyrics_syllables"] = len(syll); report["sung_notes"] = sung
report["lyrics_match"] = len(syll) == sung and lyr.trackChoice == tracks.index(voice)
report["lyrics_text"] = text

# 4. playability
collisions, stretches, jumps = [], [], []
fret_range = {}
for t in pitched:
    for bt in TL[t.name]:
        sts = [n["string"] for n in bt["notes"]]
        if len(sts) != len(set(sts)):
            collisions.append((t.name, bt["bar"]))
        fr = [n["fret"] for n in bt["notes"] if not n["dead"] and n["fret"] > 0]
        if len(bt["notes"]) > 1 and fr and max(fr) - min(fr) > 4:
            stretches.append((t.name, bt["bar"], fr))
    fr_all = [n["fret"] for bt in TL[t.name] for n in bt["notes"]]
    fret_range[t.name] = [min(fr_all), max(fr_all)] if fr_all else None
    # fast jumps on one string between consecutive single-note attacks
    prev = None
    for s in SPANS[t.name]:
        if s["dead"]:
            prev = None; continue
        if prev is not None and prev["string"] == s["string"]:
            gap = s["start"] - prev["start"]
            if abs(s["fret"] - prev["fret"]) > 4 and gap <= 480 and t.name != "Voice":
                jumps.append((t.name, s["bar"], prev["fret"], s["fret"], gap))
        prev = s
report["same_string_collisions"] = len(collisions)
report["chord_stretch_over_4"] = len(stretches); report["stretch_list"] = stretches[:10]
report["fast_jumps_over_4_frets"] = len(jumps); report["jump_list"] = jumps[:10]
report["fret_ranges"] = fret_range
# voice leaps (informational)
vl = []
vs = [s for s in SPANS["Voice"]]
for a, b in zip(vs, vs[1:]):
    vl.append(abs(a["pitch"] - b["pitch"]))
report["voice_max_leap_semitones"] = max(vl) if vl else 0

# 5. rubs between simultaneous pitched notes across different tracks
def overlapping_pairs():
    allt = [(t.name, s) for t in pitched for s in SPANS[t.name] if not s["dead"]]
    allt.sort(key=lambda x: x[1]["start"])
    res = []
    for i, (tn, s) in enumerate(allt):
        j = i + 1
        while j < len(allt) and allt[j][1]["start"] < s["end"]:
            tn2, s2 = allt[j]
            if tn2 != tn and s2["end"] > s["start"]:
                res.append((tn, s, tn2, s2))
            j += 1
    return res
pairs = overlapping_pairs()
rubs = []
for tn, s, tn2, s2 in pairs:
    d = abs(s["pitch"] - s2["pitch"])
    if d % 12 in (1, 11) and d != 0:
        rubs.append((s["bar"], tn, nm(s["pitch"]), tn2, nm(s2["pitch"]), d))
semi = [r for r in rubs if r[5] % 12 == 1]
maj7 = [r for r in rubs if r[5] % 12 == 11]
report["semitone_rubs"] = len(semi); report["maj7_rubs"] = len(maj7); report["rub_list"] = rubs[:20]
report["simultaneous_cross_track_pairs_checked"] = len(pairs)

# 6. bass within a 4th
bass_name = [t.name for t in tracks if t.name.startswith("Bass")][0]
upper = [t.name for t in pitched if t.name != bass_name and t.name != "Voice"]
bviol = []
min_gap = 99
for bs_ in SPANS[bass_name]:
    if bs_["dead"]: continue
    for un in upper:
        for u in SPANS[un]:
            if u["dead"]: continue
            if u["start"] < bs_["end"] and bs_["start"] < u["end"]:
                gap = u["pitch"] - bs_["pitch"]
                min_gap = min(min_gap, gap)
                if gap < 5:
                    bviol.append((bs_["bar"], nm(bs_["pitch"]), un, nm(u["pitch"])))
report["bass_within_4th_violations"] = len(bviol); report["bass_violation_list"] = bviol[:10]
report["min_semitones_between_bass_and_guitar_or_keys"] = min_gap

# 7. bass on-beat roots/fifths; off-beat notes stepwise & rub-free
bass_notes = sorted(SPANS[bass_name], key=lambda s: s["start"])
onbeat_bad, offbeat_bad, approaches = [], [], []
for i, s in enumerate(bass_notes):
    bar = int((s["start"]) // 3840) + 1
    ch = CH[bar]
    if s["dead"]:
        continue
    pos = s["start"] % 960
    if pos == 0:
        if s["pitch"] % 12 not in (ROOTPC[ch], FIFTHPC[ch]):
            onbeat_bad.append((bar, nm(s["pitch"]), ch))
    else:
        # off-beat: either same pitch-class as root/fifth/octave or a stepwise approach to the next bass note
        nxt = next((x for x in bass_notes[i + 1:] if not x["dead"]), None)
        pc = s["pitch"] % 12
        if pc in (ROOTPC[ch], FIFTHPC[ch]):
            kind = "chord tone (root/5th/octave)"
        else:
            kind = "passing/approach"
            approaches.append((bar, nm(s["pitch"])))
            if nxt is None or abs(nxt["pitch"] - s["pitch"]) > 2 or nxt["pitch"] == s["pitch"]:
                offbeat_bad.append((bar, nm(s["pitch"]), "not stepwise into next note"))
        # rub check vs other tracks during its span
        for un in [t.name for t in pitched if t.name != bass_name]:
            for u in SPANS[un]:
                if u["dead"]: continue
                if u["start"] < s["end"] and s["start"] < u["end"] and abs(u["pitch"] - s["pitch"]) % 12 in (1, 11):
                    offbeat_bad.append((bar, nm(s["pitch"]), "rub"))
report["bass_notes"] = len(bass_notes)
report["bass_onbeat_not_root_or_fifth"] = len(onbeat_bad); report["bass_onbeat_bad_list"] = onbeat_bad[:10]
report["bass_offbeat_passing_notes"] = len(approaches)
report["bass_offbeat_violations"] = len(offbeat_bad); report["bass_offbeat_bad_list"] = offbeat_bad[:10]
report["bass_dead_ghost_notes"] = sum(1 for s in bass_notes if s["dead"])

# 8. duration
total_ticks = sum(3840 for _ in range(NB))
secs = NB * 4 * 60.0 / song.tempo
report["duration_seconds"] = round(secs, 3)
report["duration_mmss"] = f"{int(secs // 60)}:{secs % 60:04.1f}"
report["duration_ok"] = 170 <= secs <= 195

# 9. drums variety + polymeter
dtl = TL["Drums"]
drum_bars = {}
for bt in dtl:
    if bt["rest"]: continue
    drum_bars.setdefault(bt["bar"], []).append((bt["start"] % 3840, tuple(sorted(n["fret"] for n in bt["notes"])), tuple(sorted(n["vel"] for n in bt["notes"]))))
sigs = [tuple(drum_bars.get(b, [])) for b in range(1, NB + 1)]
distinct = len(set(sigs))
longest, run = 1, 1
for a, b in zip(sigs, sigs[1:]):
    run = run + 1 if a == b else 1
    longest = max(longest, run)
TOMSET = {41, 43, 45, 47, 48, 50}
fill_bars = []
for b in range(1, NB + 1):
    hits = drum_bars.get(b, [])
    toms = sum(1 for h in hits if any(f in TOMSET for f in h[1]))
    snares16 = sum(1 for h in hits if 38 in h[1])
    if toms >= 2 or (b in (23, 47) and snares16 >= 5):
        fill_bars.append(b)
report["drums"] = {"distinct_bars": distinct, "longest_identical_consecutive_run": longest, "fill_bars": fill_bars,
                   "fill_bar_count": len(fill_bars), "distinct_fill_bars": len({sigs[b - 1] for b in fill_bars}),
                   "ghost_snare_hits_vel47": sum(1 for b in drum_bars for h in drum_bars[b] if 38 in h[1] and 47 in h[2])}
trip_drum = sorted({bt["bar"] for bt in dtl if bt["trip"] == (3, 2) and not bt["rest"]})
trip_voice = sorted({bt["bar"] for bt in TL["Voice"] if bt["trip"] == (3, 2) and not bt["rest"]})
trip_lead = sorted({bt["bar"] for bt in TL[tracks[1].name] if bt["trip"] == (3, 2) and not bt["rest"]})
trip_keys = sorted({bt["bar"] for bt in TL["Electric Piano"] if bt["trip"] == (3, 2) and not bt["rest"]})
report["quarter_triplet_bars"] = {"voice": trip_voice, "lead": trip_lead, "keys": trip_keys, "drums": trip_drum}

# polymeter: keys attacks every 3 sixteenths in pre-choruses
poly = {}
for label, (a, z) in {"Pre-Chorus 1": (17, 23), "Pre-Chorus 2": (45, 47)}.items():
    att = []
    for s in SPANS["Electric Piano"]:
        if a <= s["bar"] <= z:
            att.append((s["bar"], (s["start"] % 3840) / 240.0))
    att.sort()
    absol = [ (bar - a) * 16 + pos for bar, pos in att]
    diffs = [round(y - x, 3) for x, y in zip(absol, absol[1:])]
    poly[label] = {"attacks_bar_slot": [[b, p] for b, p in att], "count": len(att),
                   "all_gaps_3_sixteenths": all(abs(d - 3) < 1e-6 for d in diffs),
                   "positions_mod_4_beats_cycle": sorted({round(x % 4, 3) for x in absol})}
report["polymeter"] = poly

# loudness levels on rhythm guitar
rgv = {}
for s in SPANS[tracks[0].name]:
    rgv[s["vel"]] = rgv.get(s["vel"], 0) + 1
report["rhythm_guitar_velocity_counts"] = {str(k): v for k, v in sorted(rgv.items())}
report["rhythm_guitar_dead_chucks"] = sum(1 for s in SPANS[tracks[0].name] if s["dead"])

# beat-3 visibility: no beat may start before and end after tick 1920 of its bar (except tuplet beats)
hidden = []
for t in tracks:
    for bt in TL[t.name]:
        bs_ = bt["start"] % 3840; be_ = bs_ + (bt["end"] - bt["start"])
        if bs_ < 1920 < be_ and bt["trip"] != (3, 2):
            hidden.append((t.name, bt["bar"]))
        # sixteenth beams across beats: a beat crossing any quarter boundary
        for q in (960, 2880):
            if bs_ < q < be_ and bt["trip"] != (3, 2):
                hidden.append((t.name, bt["bar"], "crosses beat"))
report["beats_crossing_beat_boundaries"] = len(hidden); report["hidden_list"] = hidden[:10]

# 10. samples
def sample(tname, bars):
    res = {}
    for b in bars:
        items = []
        for bt in TL[tname]:
            if bt["bar"] != b: continue
            pos = (bt["start"] % 3840) / 240.0
            if bt["rest"]:
                items.append(f"{pos:g}:rest/{bt['value']}{'d' if bt['dotted'] else ''}")
            else:
                ns = " ".join(("x" if n["dead"] else f"{n['string']}/{n['fret']}={nm(n['pitch'])}") + ("(tie)" if n["tie"] else "") for n in bt["notes"])
                items.append(f"{pos:g}:{ns} v{bt['notes'][0]['vel'] if bt['notes'] else ''}" + (" q3" if bt["trip"] == (3, 2) else ""))
        res[str(b)] = items
    return res
report["samples"] = {
    tracks[0].name: sample(tracks[0].name, [6, 27, 58]),
    tracks[1].name: sample(tracks[1].name, [3, 69]),
    "Electric Piano": sample("Electric Piano", [18, 70]),
    bass_name: sample(bass_name, [9, 57, 58]),
    "Voice": sample("Voice", [5, 25, 65]),
    "Drums": sample("Drums", [10, 29, 70]),
}

checks = {
    "bar_sums": report["bar_sum_errors"] == 0 and not ts_bad,
    "key": report["notes_outside_D_dorian"] == 0,
    "lyrics": report["lyrics_match"],
    "playability": report["same_string_collisions"] == 0 and report["chord_stretch_over_4"] == 0 and report["fast_jumps_over_4_frets"] == 0,
    "rubs": report["semitone_rubs"] == 0 and report["maj7_rubs"] == 0,
    "bass_register": report["bass_within_4th_violations"] == 0,
    "bass_harmony": report["bass_onbeat_not_root_or_fifth"] == 0 and report["bass_offbeat_violations"] == 0,
    "duration": report["duration_ok"],
    "beat_visibility": report["beats_crossing_beat_boundaries"] == 0,
    "polymeter": all(p["all_gaps_3_sixteenths"] for p in poly.values()),
    "tracks": len(tracks) == 6 and NB == 87,
}
report["checks"] = checks
report["PASS"] = all(checks.values())
json.dump(report, open(OUTJ, "w"), indent=1, ensure_ascii=False)
short = {k: report[k] for k in report if k not in ("samples", "lyrics_text", "polymeter")}
print(json.dumps(short, indent=1, ensure_ascii=False))
for k, v in poly.items():
    print(k, v["count"], v["all_gaps_3_sixteenths"], v["attacks_bar_slot"])
print(json.dumps(report["samples"], indent=0, ensure_ascii=False))
