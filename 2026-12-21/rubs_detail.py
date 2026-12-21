"""List every semitone/maj7 (pc distance 1 or 11) overlap between two tracks: bar, offset(16ths), pitches."""
import sys, bisect, guitarpro as gp
from verify import collect, PC
s = gp.parse(sys.argv[1]); n, bs, bl = collect(s)
for pair in sys.argv[2:]:
    a, b = map(int, pair.split(','))
    seen = set()
    for x in n[a]:
        if x['dead']: continue
        for y in n[b]:
            if y['dead'] or y['end'] <= x['start'] + 1e-6 or y['start'] >= x['end'] - 1e-6: continue
            if (x['midi'] - y['midi']) % 12 in (1, 11):
                t = max(x['start'], y['start']); bar = bisect.bisect_right(bs, t + 1e-6)
                seen.add((bar, round((t - bs[bar - 1]) * 4, 2), PC[x['midi'] % 12] + str(x['midi'] // 12 - 1), PC[y['midi'] % 12] + str(y['midi'] // 12 - 1), round((y['start'] - bs[y['bar'] - 1]) * 4, 2)))
    for k in sorted(seen): print(s.tracks[a].name[:10], '/', s.tracks[b].name[:10], k)
