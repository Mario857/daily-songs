#!/usr/bin/env python3
"""Read-back checks for Marigolds on Market Morning (written from scratch)."""
import os, sys
from collections import defaultdict
import guitarpro as gp

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "01_Marigolds_on_Market_Morning_pop-rock_Eb-ionian_Eb-standard.gp5")
song = gp.parse(PATH)
fails = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)

NAMES = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab', 'A', 'Bb', 'B']
SCALE = {3, 5, 7, 8, 10, 0, 2}   # Eb Ionian
print("title:", song.title, "| tempo:", song.tempo, "| tracks:", [t.name for t in song.tracks])
check(song.tempo == 126, "tempo 126")

headers = song.measureHeaders
NB = len(headers)
ts = [(h.timeSignature.numerator, h.timeSignature.denominator.value) for h in headers]
markers = [(h.number, h.marker.title) for h in headers if h.marker]
print("markers:", markers)
expected_markers = [("Intro", 1), ("Verse 1", 9), ("Pre-Chorus 1", 25), ("Chorus 1", 32), ("Verse 2", 40),
                    ("Pre-Chorus 2", 56), ("Chorus 2", 63), ("Bridge", 71), ("Guitar Solo", 75),
                    ("Final Chorus", 83), ("Outro", 91)]
check([(m, n) for n, m in markers] == expected_markers, "section markers at intended bars")
odd = [(i + 1, t) for i, t in enumerate(ts) if t != (4, 4)]
print("non-4/4 bars:", odd)
check(odd == [(31, (2, 4)), (62, (2, 4)), (71, (6, 4)), (72, (6, 4)), (73, (6, 4)), (74, (6, 4))], "metre plan: 2/4 at 31 & 62, 6/4 at 71-74")

# duration
total_quarters = sum(n * 4 / d for n, d in ts)
secs = total_quarters * 60 / song.tempo
print(f"bars: {NB}, quarter-note beats: {total_quarters}, duration {int(secs // 60)}:{secs % 60:04.1f}")
check(170 <= secs <= 195, "length within 2:50-3:15")

# ---- flatten notes with absolute tick positions
def bar_ticks(i):
    n, d = ts[i]; return int(3840 * n / d)
BARSTART = []
t = 0
for i in range(NB):
    BARSTART.append(t); t += bar_ticks(i)
TOTAL = t

def beat_ticks(b):
    d = b.duration
    base = 3840 / d.value
    if d.isDotted: base *= 1.5
    return base * d.tuplet.times / d.tuplet.enters

events = {}   # track idx -> list of dicts
for ti, tr in enumerate(song.tracks):
    evs = []
    for mi, m in enumerate(tr.measures):
        v = m.voices[0]
        pos = 0.0
        total = 0.0
        for b in v.beats:
            bt = beat_ticks(b)
            if b.status == gp.BeatStatus.normal:
                for n in b.notes:
                    if n.type == gp.NoteType.tie:
                        # extend previous note on same string
                        for e in reversed(evs):
                            if e['string'] == n.string and abs(e['end'] - (BARSTART[mi] + pos)) < 1:
                                e['end'] += bt; break
                        continue
                    pitch = None if tr.isPercussionTrack else tr.strings[n.string - 1].value + n.value + tr.offset
                    evs.append(dict(bar=mi + 1, start=BARSTART[mi] + pos, end=BARSTART[mi] + pos + bt,
                                    string=n.string, fret=n.value, pitch=pitch, dead=n.type == gp.NoteType.dead,
                                    text=b.text, vel=n.velocity))
            pos += bt
        total = pos
        if abs(total - bar_ticks(mi)) > 0.5:
            fails.append(f"bar sum {tr.name} bar {mi+1}: {total} vs {bar_ticks(mi)}")
    events[ti] = evs
check(not any(f.startswith("bar sum") for f in fails), f"every bar sums to its time signature in all {len(song.tracks)} tracks ({NB} bars)")
for f in fails:
    if f.startswith("bar sum"): print("  ", f)

# ---- scale
offenders = []
for ti, tr in enumerate(song.tracks):
    if tr.isPercussionTrack: continue
    for e in events[ti]:
        if e['dead']: continue
        if e['pitch'] % 12 not in SCALE:
            offenders.append((tr.name, e['bar'], NAMES[e['pitch'] % 12]))
check(not offenders, f"0 notes outside Eb Ionian (offenders: {offenders[:10]})")

# ---- half-step rubs between pitched tracks (overlapping spans, diff 1 or 11 mod 12, not unison/octave)
pitched = [ti for ti, tr in enumerate(song.tracks) if not tr.isPercussionTrack]
rubs = []
for a_i in range(len(pitched)):
    for b_i in range(a_i + 1, len(pitched)):
        A, B = events[pitched[a_i]], events[pitched[b_i]]
        for ea in A:
            if ea['dead']: continue
            for eb in B:
                if eb['dead']: continue
                if ea['start'] < eb['end'] - 0.5 and eb['start'] < ea['end'] - 0.5:
                    d = abs(ea['pitch'] - eb['pitch']) % 12
                    if d in (1, 11):
                        rubs.append((song.tracks[pitched[a_i]].name, song.tracks[pitched[b_i]].name, ea['bar'],
                                     NAMES[ea['pitch'] % 12], ea['pitch'], NAMES[eb['pitch'] % 12], eb['pitch']))
by_pair = defaultdict(int)
for r in rubs: by_pair[(r[0], r[1])] += 1
check(not rubs, f"semitone rubs between tracks: {len(rubs)} {dict(by_pair)}")
for r in rubs: print("   rub", r)

# ---- lyrics
vo = [ti for ti, tr in enumerate(song.tracks) if tr.name == "Voice"][0]
sung = [e for e in events[vo] if not e['dead']]
lyr = song.lyrics.lines[0].lyrics
syl = [s for s in lyr.replace('-', ' ').split() if s]
print("lyrics trackChoice:", song.lyrics.trackChoice)
check(len(sung) == len(syl), f"sung notes {len(sung)} == syllables {len(syl)}")
check(song.lyrics.trackChoice == vo + 1, "lyrics attached to the Voice track")

# ---- frets and jumps
for ti, tr in enumerate(song.tracks):
    if tr.isPercussionTrack: continue
    frets = [e['fret'] for e in events[ti] if not e['dead']]
    # fast jumps > 4 frets on same string between consecutive single notes closer than a quarter
    line_notes = sorted([e for e in events[ti] if not e['dead']], key=lambda e: e['start'])
    jumps = 0
    prev = None
    for e in line_notes:
        if prev and e['string'] == prev['string'] and abs(e['fret'] - prev['fret']) > 4 and e['start'] - prev['start'] <= 480 and prev['fret'] != 0 and e['fret'] != 0:
            jumps += 1
        prev = e
    # chord stretch
    bystart = defaultdict(list)
    for e in line_notes: bystart[e['start']].append(e['fret'])
    stretch = max((max(f) - min([x for x in f if x > 0] or [0])) for f in bystart.values())
    print(f"  {tr.name}: frets {min(frets)}-{max(frets)}, max chord stretch {stretch}, fast same-string jumps >4: {jumps}")
    check(max(frets) <= 17 and jumps == 0, f"{tr.name} playable (max fret {max(frets)}, jumps {jumps})")

# ---- bass: on-beat notes root/fifth, register below chord instruments
CHORDS = {'Eb': {3, 10}, 'Ab': {8, 3}, 'Bb': {10, 5}, 'Cm': {0, 7}, 'Fm': {5, 0}, 'Gm': {7, 2}, 'Bbsus4': {10, 3}}
# chord timeline from acoustic chord texts
ac = 0
timeline = []
for e in sorted(events[ac], key=lambda e: e['start']):
    if e['text']:
        timeline.append((e['start'], e['text']))
# electric may carry syncopated changes; also read electric texts
el = 1
for e in sorted(events[el], key=lambda e: e['start']):
    if e['text']:
        timeline.append((e['start'], e['text']))
timeline.sort()
def chord_at(tick):
    c = None
    for s, name in timeline:
        if s <= tick + 0.5: c = name
        else: break
    return c
bsi = 3
bass = sorted(events[bsi], key=lambda e: e['start'])
onbeat_bad = []
onbeat = 0
for e in bass:
    bar = e['bar']
    inbar = e['start'] - BARSTART[bar - 1]
    if abs(inbar % 960) < 1:
        onbeat += 1
        c = chord_at(e['start'])
        if e['pitch'] % 12 not in CHORDS[c]:
            onbeat_bad.append((bar, NAMES[e['pitch'] % 12], c))
check(not onbeat_bad, f"bass on-beat notes are root/5th of the chord ({onbeat} on-beat notes; bad {onbeat_bad[:8]})")
# approach notes: bass note not root/5th must be step to next
appr = []
for i, e in enumerate(bass[:-1]):
    c = chord_at(e['start'])
    if e['pitch'] % 12 not in CHORDS[c]:
        nxt = bass[i + 1]['pitch']
        appr.append((e['bar'], NAMES[e['pitch'] % 12], abs(nxt - e['pitch'])))
print("  bass non-chord-tone notes:", appr)
# bass below chord instruments by >= a fourth
gaps = []
chord_tracks = [0, 1]
low_by_time = []
for e in bass:
    lows = []
    for ti in chord_tracks:
        for c in events[ti]:
            if c['dead']: continue
            if c['start'] < e['end'] - 0.5 and e['start'] < c['end'] - 0.5:
                lows.append(c['pitch'])
    if lows:
        gaps.append(min(lows) - e['pitch'])
print(f"  bass range midi {min(e['pitch'] for e in bass)}-{max(e['pitch'] for e in bass)}; min gap to lowest simultaneous acoustic/electric note: {min(gaps)} semitones; overlaps checked {len(gaps)}")
check(min(gaps) >= 5, "bass at least a fourth below chord instruments")

# ---- drums variety
dr = [ti for ti, tr in enumerate(song.tracks) if tr.isPercussionTrack][0]
sigs = []
for mi, m in enumerate(song.tracks[dr].measures):
    sig = []
    pos = 0
    for b in m.voices[0].beats:
        if b.status == gp.BeatStatus.normal:
            sig.append((round(pos), tuple(sorted(n.value for n in b.notes))))
        pos += beat_ticks(b)
    sigs.append((ts[mi], tuple(sig)))
distinct = len(set(sigs))
run = best = 1
for i in range(1, NB):
    run = run + 1 if sigs[i] == sigs[i - 1] else 1
    best = max(best, run)
print(f"  drums: {distinct} distinct bars, longest identical run {best}")
check(distinct >= 20 and best <= 4, "drum part varies (distinct >= 20, longest run <= 4)")

# ---- polymeter in bridge: lead attacks every 4 quarters? phrase of 4 beats
lead = 2
br = [e for e in events[lead] if 71 <= e['bar'] <= 74]
att = [round((e['start'] - BARSTART[70]) / 960, 2) for e in br]
print("  bridge lead attacks (quarter offsets from bar 71):", att)
bassbr = [round((e['start'] - BARSTART[70]) / 960, 2) for e in bass if 71 <= e['bar'] <= 74]
print("  bridge bass attacks (quarter offsets):", bassbr)

# ---- hook motif present: print electric bars 1-4 and outro 91-93
def show(ti, bars):
    for bn in bars:
        es = [e for e in events[ti] if e['bar'] == bn]
        txt = ' '.join(f"{NAMES[e['pitch']%12]}{e['pitch']//12-1}@{round((e['start']-BARSTART[bn-1])/240,2)}" for e in sorted(es, key=lambda e: e['start']) if not e['dead'])
        print(f"   {song.tracks[ti].name} bar {bn}: {txt}")
show(1, [1, 2, 3, 4, 91, 92, 93])
show(vo, [9, 32, 33, 71])
show(0, [1, 9, 10, 32, 71])
show(3, [32, 9])

# velocity levels used
vels = sorted(set(e['vel'] for ti in events for e in events[ti]))
print("velocities used:", vels)

print("\nRESULT:", "PASS" if not fails else f"FAIL ({len(fails)})")
for f in fails: print("  -", f)

# ---- extra checks: chord shapes vs chord names, polymeter phrases, bass fifths, lyric text
print("\n--- extra checks ---")
CH_TONES = {'Eb': {3, 7, 10}, 'Ab': {8, 0, 3}, 'Bb': {10, 2, 5}, 'Cm': {0, 3, 7}, 'Fm': {5, 8, 0}, 'Gm': {7, 10, 2}}
shape_bad = []
for ti in (0, 1):
    tl2 = sorted([(e['start'], e['text']) for e in events[ti] if e['text']])
    for e in events[ti]:
        if e['dead'] or len([x for x in events[ti] if x['start'] == e['start']]) < 2:
            continue
        name = None
        for st, nm in tl2:
            if st <= e['start'] + 0.5: name = nm
        pcs = set(x['pitch'] % 12 for x in events[ti] if x['start'] == e['start'] and not x['dead'])
        if name and not pcs <= CH_TONES[name]:
            shape_bad.append((song.tracks[ti].name, e['bar'], name, sorted(pcs)))
check(not shape_bad, f"every multi-note guitar chord contains only the tones of its chord label ({len(shape_bad)} bad) {shape_bad[:5]}")

# lead bridge phrase: quarter notes, 4-beat phrase C5 Bb4 F5 Bb4
lb = sorted([e for e in events[2] if 71 <= e['bar'] <= 74], key=lambda e: e['start'])
seq = [NAMES[e['pitch'] % 12] for e in lb]
lens = set(round((e['end'] - e['start']) / 960, 2) for e in lb)
print("  bridge lead phrase notes:", seq, "lengths(quarters):", lens)
check(seq == ['C', 'Bb', 'F', 'Bb'] * 6 and lens == {1.0}, "bridge lead repeats the 4-beat phrase C-Bb-F-Bb six times across four 6/4 bars")
bb = sorted([e for e in events[3] if 71 <= e['bar'] <= 74], key=lambda e: e['start'])
bl = [round((e['end'] - e['start']) / 960, 2) for e in bb]
print("  bridge bass lengths (quarters):", bl, "notes:", [NAMES[e['pitch'] % 12] for e in bb])
bass_starts = [round((e['start'] - BARSTART[70]) / 960, 2) for i, e in enumerate(bb) if i % 3 == 0]
print("  bass phrase starts (quarter offsets):", bass_starts)
check(bl == [2, 1, 1] * 6 and bass_starts == [0, 4, 8, 12, 16, 20], "bridge bass repeats a 4-beat phrase (half + quarter + quarter) six times")
# phrase starts vs bar starts
lead_starts = [round((e['start'] - BARSTART[70]) / 960, 2) for i, e in enumerate(lb) if i % 4 == 0]
print("  lead phrase starts (quarter offsets):", lead_starts, " 6/4 bar starts:", [0, 6, 12, 18])

# bass fifths / off-beat chord tones
bad_off = []
for e in bass:
    c = chord_at(e['start'])
    if e['pitch'] % 12 not in CH_TONES[c]:
        bad_off.append((e['bar'], NAMES[e['pitch'] % 12], c))
print("  bass notes outside the chord in force (syncopated early chord arrivals, checked for rubs above):", bad_off)

print("\nLYRICS:\n" + lyr)
print("\nRESULT(extra):", "PASS" if not fails else f"FAIL ({len(fails)})")
