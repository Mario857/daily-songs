import guitarpro as gp
s=gp.parse('/workspace/songs/2026-12-04/09_Six_Seven_Switch_tech-groove-metal_F-phrygian_dropBb.gp5')
import sys
for bar in [int(x) for x in sys.argv[1:]]:
    m=s.tracks[3].measures[bar-1]; t=0
    sn=[];cy=[]
    for vi in (0,1):
        t=0
        for b in m.voices[vi].beats:
            if b.notes:
                gms=[n.value for n in b.notes]
                if any(g in (38,40) for g in gms): sn.append(round(t/960,2))
                if any(g in (42,46,51,49,52) for g in gms): cy.append((round(t/960,2), 'q' if b.duration.tuplet.enters==1 else 'tup', 'v'+str(vi)))
            t+=b.duration.time
    print(bar,'snare beats',sn,'| hat/ride/crash',cy)
