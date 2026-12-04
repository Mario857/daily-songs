import guitarpro as gp
s=gp.parse('/workspace/songs/2026-12-04/09_Six_Seven_Switch_tech-groove-metal_F-phrygian_dropBb.gp5')
def attacks(ti, bar, voice=0, kick_only=False):
    m=s.tracks[ti].measures[bar-1]; v=m.voices[voice]; t=0; o=[]
    for b in v.beats:
        if b.notes and b.status!=gp.BeatStatus.rest:
            if not kick_only or any(n.value in (35,36) for n in b.notes):
                o.append(round(t,2))
        t+=b.duration.time
    return o
def per_beat(pos):
    out=[]
    for k in range(4):
        out.append([round(p-960*k,2) for p in pos if 960*k<=p<960*(k+1)])
    return ' | '.join(' '.join(f'{x:g}' for x in b) if b else '-' for b in out)
import sys
for bar in [int(x) for x in sys.argv[1:]]:
    print(f'--- bar {bar}  (attack positions in TICKS; a beat = 960 ticks; 5:4 slot = 192, 6:4 slot = 160, 7:4 slot = 960/7 = 137.14, straight 16th = 240)')
    for ti,name in ((0,'Rhythm gtr'),(2,'Bass')):
        print(f'   {name:10s}: {per_beat(attacks(ti,bar))}')
    print(f'   {"Kick":10s}: {per_beat(attacks(3,bar,0,kick_only=True))}')
    print(f'   {"Pulse v2":10s}: {per_beat(attacks(3,bar,1))}')
    if attacks(1,bar): print(f'   {"Lead":10s}: {per_beat(attacks(1,bar))}')
