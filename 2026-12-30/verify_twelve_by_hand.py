#!/usr/bin/env python3
"""Read-back checks for Twelve by Hand (parses the GP5 file; harmony plan from the plan JSON)."""
import json, sys, os, glob, itertools
import guitarpro as gp
D = os.path.dirname(os.path.abspath(__file__))
f = glob.glob(os.path.join(D, '*.gp5'))[0]
plan = json.load(open(f[:-4] + '_plan.json'))
song = gp.parse(f)
SCALE = set(plan['scale']); CT = plan['chord_tones']; ROOT = plan['root']; CHORDS = plan['chords']
PAL = {'A': {9, 11, 1, 4, 6}, 'G': {7, 9, 11, 2, 4}, 'D': {2, 4, 6, 9, 11}, 'Em': {4, 7, 9, 11, 2}, 'Bm': {11, 2, 4, 6, 9}}
hdrs = song.measureHeaders
res = {}; fails = []
# 1. bar sums + markers + time signatures
bad = 0
for t in song.tracks:
    for i, m in enumerate(t.measures):
        tot = sum(b.duration.time for b in m.voices[0].beats)
        if tot != m.header.length: bad += 1; fails.append((t.name, i + 1, tot, m.header.length))
res['bar_sum_failures'] = bad
res['bars'] = len(hdrs)
res['markers'] = [(h.number, h.marker.title, '%d/%d' % (h.timeSignature.numerator, h.timeSignature.denominator.value)) for h in hdrs if h.marker]
ts34 = [h.number for h in hdrs if h.timeSignature.numerator == 3]
res['3/4 bars'] = (ts34[0], ts34[-1], len(ts34))
# collect notes with absolute spans
def notes_of(t):
    out = []; last = {}
    for mi, m in enumerate(t.measures):
        for b in m.voices[0].beats:
            for n in b.notes:
                p = t.strings[n.string - 1].value + n.value
                if n.type == gp.NoteType.tie and n.string in last:
                    last[n.string]['end'] = b.start + b.duration.time
                    continue
                d = dict(start=b.start, end=b.start + b.duration.time, pitch=p, string=n.string, fret=n.value,
                         bar=mi + 1, dead=n.type == gp.NoteType.dead, vel=n.velocity)
                out.append(d); last[n.string] = d
    return out
TR = {t.name: notes_of(t) for t in song.tracks}
pitched = [t.name for t in song.tracks if not t.isPercussionTrack]
def bar_at(tick):
    lo = 0
    for i, h in enumerate(hdrs):
        if h.start <= tick: lo = i
    return lo
def chord_at(tick): return CHORDS[bar_at(tick)]
# 2. scale
oos = [(n, nn['bar'], nn['pitch']) for n in pitched for nn in TR[n] if not nn['dead'] and nn['pitch'] % 12 not in SCALE]
res['out_of_scale'] = len(oos)
# 3. semitone rubs between tracks
rubs = {}
for a, b in itertools.combinations(pitched, 2):
    c = 0; ex = []
    for x in TR[a]:
        if x['dead']: continue
        for y in TR[b]:
            if y['dead'] or y['start'] >= x['end'] or x['start'] >= y['end']: continue
            if (x['pitch'] - y['pitch']) % 12 in (1, 11):
                c += 1; ex.append((x['bar'], x['pitch'], y['pitch']))
    if c: rubs[a + ' x ' + b] = (c, ex[:6])
res['semitone_rubs'] = rubs
# 3b. notes outside the palette of the chord in force (at attack)
offpal = {}
for n in pitched:
    for x in TR[n]:
        if x['dead']: continue
        ch = chord_at(x['start'])
        if x['pitch'] % 12 not in PAL[ch]: offpal.setdefault(n, []).append((x['bar'], x['pitch'], ch))
res['off_palette'] = {k: (len(v), v[:6]) for k, v in offpal.items()}
# acoustic chords match harmony (allowing the deliberate 16th anticipations)
ac = TR['Acoustic Rhythm Guitar']; mism = []
for x in ac:
    if x['dead']: continue
    ch = chord_at(x['start'])
    if x['pitch'] % 12 not in CT[ch]:
        nxt = chord_at(x['start'] + 240)
        if x['pitch'] % 12 in CT[nxt]: continue
        mism.append((x['bar'], x['pitch'], ch))
res['acoustic_not_chord_tone'] = len(mism), mism[:5]
# 4. lyrics
vox = [x for x in TR['Voice - Tomas story']]
syl = len(song.lyrics.lines[0].lyrics.replace('-', ' ').split())
res['lyrics'] = dict(syllables=syl, sung_notes=len(vox), plan=plan['syllables'])
# 5. bass
bass = TR['Bass']; onb = 0; onbad = []; offn = 0; offbad = []
for i, x in enumerate(bass):
    h = hdrs[bar_at(x['start'])]; rel = x['start'] - h.start; ch = chord_at(x['start'])
    roles = {ROOT[ch], (ROOT[ch] + 7) % 12}
    if rel % 960 == 0:
        onb += 1
        if x['pitch'] % 12 not in roles: onbad.append((x['bar'], rel // 240, x['pitch']))
    else:
        offn += 1
        if x['pitch'] % 12 not in roles:
            nx = bass[i + 1]['pitch'] if i + 1 < len(bass) else None
            if nx is None or abs(nx - x['pitch']) > 2: offbad.append((x['bar'], x['pitch'], nx))
res['bass'] = dict(onbeat=onb, onbeat_not_root5=onbad, offbeat=offn, approach_not_step=offbad)
gapmin = 99; gapbad = []
for x in bass:
    for nm in ('Acoustic Rhythm Guitar', 'Drawbar Organ'):
        for y in TR[nm]:
            if y['dead'] or y['start'] >= x['end'] or x['start'] >= y['end']: continue
            g = y['pitch'] - x['pitch']; gapmin = min(gapmin, g)
            if g < 5: gapbad.append((x['bar'], x['pitch'], y['pitch']))
res['bass_gap'] = dict(min=gapmin, violations=len(gapbad), ex=gapbad[:5])
# 6. frets and jumps
fr = {}; jumps = {}
for n in pitched:
    xs = [x for x in TR[n] if not x['dead']]
    fr[n] = (min(x['fret'] for x in xs), max(x['fret'] for x in xs))
    bys = {}
    for x in xs: bys.setdefault(x['string'], []).append(x)
    c = 0
    for s, L in bys.items():
        for a, b in zip(L, L[1:]):
            if b['start'] - a['start'] <= 480 and abs(b['fret'] - a['fret']) > 4: c += 1
    jumps[n] = c
res['frets'] = fr; res['fast_jumps_gt4'] = jumps
# 7. drums variety
dr = [t for t in song.tracks if t.isPercussionTrack][0]
sig = []
for m in dr.measures:
    sig.append(tuple((b.start - m.header.start, b.duration.time, tuple(sorted(n.value for n in b.notes))) for b in m.voices[0].beats))
run = best = 1
for a, b in zip(sig, sig[1:]):
    run = run + 1 if a == b and a else 1; best = max(best, run)
res['drums'] = dict(distinct=len(set(sig)), longest_identical_run=best)
# 8. length
quarters = sum(h.length for h in hdrs) / 960
sec = quarters * 60 / song.tempo
res['length'] = '%d:%04.1f (%.1f s, %d quarter notes at %d BPM)' % (sec // 60, sec % 60, sec, quarters, song.tempo)
# 9. positional ideas
def attacks(name, bar):
    h = hdrs[bar - 1]
    return sorted(set((x['start'] - h.start) // 240 if (x['start'] - h.start) % 240 == 0 else round((x['start'] - h.start) / 240, 2) for x in TR[name] if x['bar'] == bar))
pre = [i + 1 for i, h in enumerate(hdrs) if h.marker and h.marker.title.startswith('Pre-Chorus 1')][0]
res['pre1_bass_attack_slots'] = [attacks('Bass', pre + k) for k in range(3)]
bd = [i + 1 for i, h in enumerate(hdrs) if h.marker and h.marker.title.startswith('Breakdown')][0]
res['breakdown_acoustic_attacks(16th units)'] = attacks('Acoustic Rhythm Guitar', bd)
res['breakdown_lead_attacks bar3'] = attacks('Lead Guitar (overdrive)', bd + 2)
br = [i + 1 for i, h in enumerate(hdrs) if h.marker and h.marker.title.startswith('Bridge')][0]
res['bridge_bells'] = [(x['bar'], x['pitch'], x['vel']) for x in TR['Lead Guitar (overdrive)'] if br <= x['bar'] < br + 12 and x['string'] == 2]
for k, v in res.items(): print(k, ':', v)
ok = (bad == 0 and not oos and not rubs and syl == len(vox) and not onbad and not offbad and not gapbad and not mism)
print('RESULT', 'PASS' if ok else 'FAIL', fails[:5])
json.dump(res, open(f[:-4] + '_verify.json', 'w'), indent=1, default=str)
