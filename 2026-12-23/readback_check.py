"""Custom read-back checks (2026-12-23) on top of verify.collect. Usage: python3 readback_check.py song.gp5"""
import sys, json
sys.dont_write_bytecode = True
import guitarpro as gp
from verify import collect
path = sys.argv[1]
cfg = json.load(open(path.replace('.gp5', '_cfg.json')))
song = gp.parse(path)
notes, bar_slots, bar_len = collect(song)
scale = set(cfg['scale']); bt = cfg.get('bass_track'); dt = cfg.get('drum_track')
R = {}
# bar sums straight from the beats
bad = []
for ti, tr in enumerate(song.tracks):
    for bi, m in enumerate(tr.measures):
        need = bar_len[bi] * 240
        for vi, v in enumerate(m.voices):
            if not v.beats: continue
            tot = sum(b.duration.time for b in v.beats)
            if tot != need and not (vi > 0 and tot == 0): bad.append((ti + 1, bi + 1, vi, tot, need))
R['bar_sum_errors'] = len(bad)
# same-string collisions inside a beat
coll = 0
for tr in song.tracks:
    for m in tr.measures:
        for v in m.voices:
            for b in v.beats:
                st = [n.string for n in b.notes]
                coll += len(st) - len(set(st))
R['same_string_collisions'] = coll
pitched = [ti for ti in notes if not song.tracks[ti].isPercussionTrack]
R['outside_scale'] = sum(1 for ti in pitched for n in notes[ti] if not n['dead'] and n['midi'] % 12 not in scale)
semi = maj7 = semi_c = maj7_c = 0; pairs = {}
for a in range(len(pitched)):
    for b in range(a + 1, len(pitched)):
        A = [n for n in notes[pitched[a]] if not n['dead']]; B = [n for n in notes[pitched[b]] if not n['dead']]
        for x in A:
            for y in B:
                if y['start'] < x['end'] - 1e-6 and y['end'] > x['start'] + 1e-6:
                    d = abs(x['midi'] - y['midi'])
                    if d % 12 in (1, 11):
                        k = (pitched[a] + 1, pitched[b] + 1); pairs[str(k)] = pairs.get(str(k), 0) + 1
                        if d == 1: semi += 1
                        elif d == 11: maj7 += 1
                        elif d % 12 == 1: semi_c += 1
                        else: maj7_c += 1
R['rubs'] = dict(semitone=semi, maj7=maj7, compound_semitone=semi_c, compound_maj7=maj7_c, pairs=pairs)
bw = 0
if bt:
    others = [ti for ti in pitched if ti != bt - 1 and 'Voice' not in song.tracks[ti].name]
    for x in notes[bt - 1]:
        if x['dead']: continue
        for ti in others:
            if any((not y['dead']) and y['start'] < x['end'] - 1e-6 and y['end'] > x['start'] + 1e-6 and y['midi'] - x['midi'] < 5 for y in notes[ti]):
                bw += 1; break
R['bass_within_4th'] = bw
jumps = {}; hi = {}
for ti in pitched:
    nm = song.tracks[ti].name
    ps = sorted([n for n in notes[ti] if not n['dead']], key=lambda n: n['start'])
    hi[nm] = max(n['fret'] for n in ps)
    j = 0
    for i in range(1, len(ps)):
        p, q = ps[i - 1], ps[i]
        if q['string'] == p['string'] and q['start'] - p['start'] <= 2.01 and p['fret'] > 0 and q['fret'] > 0 and abs(q['fret'] - p['fret']) > 4: j += 1
    jumps[nm] = j
R['fret_jumps_gt4'] = jumps; R['max_fret'] = hi
if dt:
    keys = [tuple(sorted((round(n['start'] - bar_slots[bi], 3), n['midi']) for n in notes[dt - 1] if n['bar'] == bi + 1)) for bi in range(len(bar_slots))]
    run = lg = 1
    for i in range(1, len(keys)):
        run = run + 1 if keys[i] == keys[i - 1] else 1; lg = max(lg, run)
    R['drums'] = dict(distinct=len(set(keys)), longest_identical_run=lg)
print(json.dumps(R))
