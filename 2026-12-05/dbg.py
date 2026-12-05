import sys, guitarpro as gp
from verify import collect, PC
song = gp.parse(sys.argv[1]); notes, bs_, bl = collect(song)
ta, tb = int(sys.argv[2]) - 1, int(sys.argv[3]) - 1; mode = sys.argv[4]
nm = lambda m: PC[m % 12] + str(m // 12 - 1)
cnt = 0
for x in notes[ta]:
    if x['dead']: continue
    for y in notes[tb]:
        if y['dead'] or y['start'] >= x['end'] or y['end'] <= x['start']: continue
        d = x['midi'] - y['midi']
        if (mode == 'rub' and d % 12 in (1, 11) and abs(d) < 12) or (mode == 'low' and y['midi'] - x['midi'] < 5):
            print(x['bar'], round(x['start'] - bs_[x['bar'] - 1], 2), nm(x['midi']), '|', round(y['start'] - bs_[y['bar'] - 1], 2), nm(y['midi']), round(y['end']-y['start'],2))
            cnt += 1
            if cnt > int(sys.argv[5]) if len(sys.argv) > 5 else 40: sys.exit()
