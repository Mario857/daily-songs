"""Show each beat as a cell string (one char per tuplet slot) with tuplet label, for rhythm guitar / bass / kick."""
import guitarpro as gp
s=gp.parse('/workspace/songs/2026-12-04/09_Six_Seven_Switch_tech-groove-metal_F-phrygian_dropBb.gp5')
def beat_cells(ti, bar, kick_only=False):
    m=s.tracks[ti].measures[bar-1]; t=0
    beats=[]
    for k in range(4):
        beats.append([])
    evs=[]
    for b in m.voices[0].beats:
        if b.notes and b.status!=gp.BeatStatus.rest:
            evs.append((t, b))
        t+=b.duration.time
    out=[]
    for k in range(4):
        b0=k*960; b1=b0+960
        inside=[(t,b) for t,b in evs if b0<=t<b1]
        if kick_only:
            inside=[(t,b) for t,b in inside if any(n.value in (35,36) for n in b.notes)]
        # tuplet labels of the beats in this quarter (including rests)
        labs=set()
        t=0
        for b in m.voices[0].beats:
            if b0<=t<b1:
                d=b.duration
                if d.tuplet.enters!=1: labs.add(f'{d.tuplet.enters}:{d.tuplet.times}')
            t+=b.duration.time
        lab='/'.join(sorted(labs)) if labs else 'straight'
        div={'5:4':5,'6:4':6,'7:4':7}.get(lab,4)
        slot=960/div
        chars=['.']*div
        for t,b in inside:
            i=round((t-b0)/slot)
            if 0<=i<div:
                vel=b.notes[0].velocity
                pm=any(n.effect.palmMute for n in b.notes)
                chars[i]='X' if vel>=120 else ('p' if pm else 'x')
        out.append(f"{''.join(chars)}({lab if lab!='straight' else ('4' if div==4 else lab)})")
    return ' '.join(out)
import sys
bars=[int(x) for x in sys.argv[1:]]
for bar in bars:
    print(f'bar {bar:3d}  GTR : {beat_cells(0,bar)}')
    print(f'         BASS: {beat_cells(2,bar)}')
    print(f'         KICK: {beat_cells(3,bar,kick_only=True)}')
