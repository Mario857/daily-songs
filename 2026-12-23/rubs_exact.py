"""list half-step rubs split into true semitones (1 apart) and major-7th spacings (11 apart) per track pair."""
import sys, guitarpro as gp
from collections import Counter
from verify import collect, PC
song = gp.parse(sys.argv[1]); notes, bs_, bl = collect(song)
import bisect
names = [t.name for t in song.tracks]
pit = [i for i in notes if not song.tracks[i].isPercussionTrack]
for a in range(len(pit)):
    for b in range(a + 1, len(pit)):
        ta, tb = pit[a], pit[b]; c = Counter()
        for x in notes[ta]:
            if x['dead']: continue
            for y in notes[tb]:
                if y['dead'] or y['end'] <= x['start'] + 1e-6 or y['start'] >= x['end'] - 1e-6: continue
                d = abs(x['midi'] - y['midi'])
                if d in (1, 11): c[(d, bisect.bisect_right(bs_, max(x['start'], y['start']) + 1e-6), PC[x['midi'] % 12] + '/' + PC[y['midi'] % 12])] += 1
        if c:
            semi = sorted(k for k in c if k[0] == 1); sev = sorted(k for k in c if k[0] == 11)
            print(f'{names[ta]} / {names[tb]}: semitone {sum(c[k] for k in semi)} {semi[:12]} | maj7 spacing {sum(c[k] for k in sev)}')
