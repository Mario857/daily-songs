"""Per-bar, per-track-pair half-step overlaps with the harmony chord of that bar (uses verify config bar_chords)."""
import sys, json, guitarpro as gp
from collections import defaultdict
f, cfgf = sys.argv[1], sys.argv[2]
cfg = json.load(open(cfgf))
song = gp.parse(f)
PC = ['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B']
headers = song.measureHeaders
starts = [(h.start - 960) / 240 for h in headers]
def bar_of(t):
    b = 0
    for i, s in enumerate(starts):
        if s <= t + 1e-6: b = i
    return b
names = [t.name for t in song.tracks]
dbl = set(tuple(sorted(p)) for p in cfg.get('doubling_pairs', []))
segs = defaultdict(list)
for ti, tr in enumerate(song.tracks):
    if tr.isPercussionTrack: continue
    tun = {s.number: s.value for s in tr.strings}
    for mi, m in enumerate(tr.measures):
        for v in m.voices[:1]:
            t = starts[mi]
            for bt in v.beats:
                d = bt.duration.time / 240
                for n in bt.notes:
                    if n.type.value == 3: continue
                    pitch = tun[n.string] + n.value + tr.offset
                    if n.type.value == 2 and segs[ti]:   # tie: extend
                        prev = segs[ti][-1]
                        if prev[4] == (n.string, n.value) and abs(prev[1] - t) < 1e-6:
                            segs[ti][-1] = (prev[0], t + d, prev[2], prev[3], prev[4]); continue
                    segs[ti].append((t, t + d, pitch, mi + 1, (n.string, n.value)))
                t += d
out = defaultdict(lambda: defaultdict(int))
tl = sorted(segs)
for i in range(len(tl)):
    for j in range(i + 1, len(tl)):
        a, b = tl[i], tl[j]
        if tuple(sorted((a + 1, b + 1))) in dbl: continue
        for (s1, e1, p1, bar1, _) in segs[a]:
            for (s2, e2, p2, bar2, _) in segs[b]:
                if s2 >= e1: break
                if min(e1, e2) - max(s1, s2) > 1e-6 and abs(p1 - p2) % 12 in (1, 11):
                    bar = bar_of(max(s1, s2)) + 1
                    cm = cfg['bar_chords'][bar - 1]
                    chord = '/'.join(sorted(set(PC[c[1]] + '' for c in cm)))
                    out[(names[a], names[b])][(bar, tuple(sorted((PC[p1 % 12], PC[p2 % 12]))), chord)] += 1
for k, d in out.items():
    bars = sorted(set(x[0] for x in d))
    agg = defaultdict(int)
    for (bar, pair, chord), n in d.items():
        agg[(pair, 'root:' + chord)] += n
    print(k, 'bars', bars)
    print('   ', dict(agg))
