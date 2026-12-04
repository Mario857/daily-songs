"""Print bars of a parsed gp5 as slot grids per track."""
import sys
sys.path.insert(0, '/workspace/songs/2026-12-04')
import guitarpro as gp
from verify import collect, PC
path = sys.argv[1]; b0 = int(sys.argv[2]); b1 = int(sys.argv[3])
song = gp.parse(path)
notes, bar_slots, bar_len = collect(song)
names = 'C C# D Eb E F F# G Ab A Bb B'.split()
for b in range(b0, b1 + 1):
    h = song.measureHeaders[b - 1]
    print(f'--- bar {b} {h.timeSignature.numerator}/{h.timeSignature.denominator.value} {h.marker.title if h.marker else ""}')
    L = bar_len[b - 1]
    for ti, tr in enumerate(song.tracks):
        row = ['.'] * L
        for n in notes[ti]:
            if n['bar'] != b: continue
            o = int(round(n['start'] - bar_slots[b - 1]))
            if tr.isPercussionTrack:
                lab = {36:'K',35:'K',38:'S',37:'X',42:'h',46:'H',49:'C',51:'R',48:'t',45:'T',41:'F',43:'T'}.get(n['midi'], str(n['midi']))
            else:
                lab = names[n['midi'] % 12] + ('x' if n['dead'] else '')
            if row[o] == '.': row[o] = lab
            else: row[o] += '/' + lab
        if all(c == '.' for c in row): continue
        print(f'  {tr.name[:22]:22s} ' + ' '.join(f'{c:5s}' for c in row))
