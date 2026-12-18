import guitarpro as gp, sys, bisect
from verify import collect, PC
s=gp.parse(sys.argv[1]); n,bs,bl=collect(s)
names=[t.name for t in s.tracks]
want=[tuple(map(int,a.split(','))) for a in sys.argv[2:]]
for a,b in want:
    seen=set()
    for x in n[a]:
        for y in n[b]:
            if x['dead'] or y['dead'] or y['end']<=x['start']+1e-6 or y['start']>=x['end']-1e-6: continue
            if abs(x['midi']-y['midi'])==1:
                t=max(x['start'],y['start']); bar=bisect.bisect_right(bs,t+1e-6)
                k=(bar, round(t-bs[bar-1],2), PC[x['midi']%12]+str(x['midi']//12-1), round(x['end']-x['start'],2), PC[y['midi']%12]+str(y['midi']//12-1), round(y['start']-bs[y['bar']-1],2), round(y['end']-y['start'],2))
                seen.add(k)
    for k in sorted(seen): print(names[a][:6],'/',names[b][:6],k)
