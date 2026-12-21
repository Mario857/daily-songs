"""print the notes of chosen bars for every track (skill: read a few bars back)."""
import sys, guitarpro as gp
from verify import collect, PC
song = gp.parse(sys.argv[1]); notes, bs_, bl = collect(song)
for bar in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
    print(f'--- bar {bar} ({bl[bar-1]} slots)')
    for ti, tr in enumerate(song.tracks):
        ev = {}
        for n in notes[ti]:
            if n['bar'] != bar: continue
            o = round(n['start'] - bs_[bar - 1], 2)
            nm = str(n['midi']) if tr.isPercussionTrack else ('x' if n['dead'] else PC[n['midi'] % 12] + str(n['midi'] // 12 - 1))
            ev.setdefault(o, []).append(nm)
        print(f'  {tr.name[:14]:14s}', ' '.join(f'{o}:{"/".join(v)}' for o, v in sorted(ev.items())))
