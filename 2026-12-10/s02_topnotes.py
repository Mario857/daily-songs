"""Song 02 check: highest note of every acoustic strum (open-E drone line) per bar, and the open strings each chord rings."""
import sys, guitarpro as gp
from collections import defaultdict
from verify import collect, PC
song = gp.parse(sys.argv[1]); notes, bs_, bl = collect(song)
by = defaultdict(list)
for n in notes[0]:
    if not n['dead']: by[(n['bar'], round(n['start'], 2))].append(n['midi'])
rows = defaultdict(list)
for (bar, st), ms in sorted(by.items()):
    rows[bar].append(PC[max(ms) % 12] + str(max(ms) // 12 - 1))
b0, b1 = int(sys.argv[2]), int(sys.argv[3])
for bar in range(b0, b1 + 1):
    seq = rows[bar]; comp = []
    for x in seq:
        if not comp or comp[-1][0] != x: comp.append([x, 1])
        else: comp[-1][1] += 1
    print(f'bar {bar:3d}:', ' '.join(f'{x}x{c}' for x, c in comp))
