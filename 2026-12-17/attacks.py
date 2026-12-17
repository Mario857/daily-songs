"""print attack positions (in beats, as fractions) of chosen tracks/bars: for positional rhythm ideas (triplets, 3+3+2, hemiola)."""
import sys, guitarpro as gp
from fractions import Fraction
from verify import collect
song = gp.parse(sys.argv[1]); notes, bs_, bl = collect(song)
tracks = [int(x) for x in sys.argv[2].split(',')]; b0, b1 = int(sys.argv[3]), int(sys.argv[4])
for bar in range(b0, b1 + 1):
    for ti in tracks:
        at = sorted(set(Fraction(n['start'] - bs_[bar - 1]).limit_denominator(24) / 4 for n in notes[ti - 1] if n['bar'] == bar and not n['dead']))
        print(f'bar {bar:3d} {song.tracks[ti-1].name[:16]:16s} beats:', ' '.join(str(a + 1) for a in at))
