"""Count bass attacks that fall where no rhythm-guitar note is sounding (guitar rests / gaps), and show a bar's attack positions."""
import guitarpro as gp
from collections import Counter
s = gp.parse('/workspace/songs/2026-12-04/10_Under_the_Ice_djent_B-minor.gp5')
H = s.measureHeaders
def collect(ti):
    tr = s.tracks[ti]; out = []
    for bi, m in enumerate(tr.measures):
        for v in m.voices:
            t = 0
            for b in v.beats:
                d = b.duration.time
                if b.notes and b.status != gp.BeatStatus.rest:
                    out.append(dict(bar=bi + 1, start=H[bi].start + t, end=H[bi].start + t + d))
                t += d
    return out
RG = collect(0); BA = collect(3)
SEC = [(1, 8, 'Intro'), (9, 16, 'Main groove'), (17, 24, 'Verse 1'), (25, 32, 'Chorus 1'), (33, 40, 'Verse 2'),
       (41, 48, 'Chorus 2'), (49, 56, 'Bridge (battle)'), (57, 64, 'Breakdown'), (65, 72, 'Solo'), (73, 80, 'Final chorus'), (81, 84, 'Outro')]
def sec_of(b):
    for a, z, n in SEC:
        if a <= b <= z: return n
tot = Counter(); gap = Counter()
gap_notes = []
for n in BA:
    inside = any(g['start'] <= n['start'] < g['end'] for g in RG)
    tot[sec_of(n['bar'])] += 1
    if not inside:
        gap[sec_of(n['bar'])] += 1; gap_notes.append(n)
print('section            bass attacks  bass attacks in guitar gaps')
for a, z, n in SEC:
    print(f'{n:18s} {tot[n]:12d}  {gap[n]:12d}')
print(f'{"TOTAL":18s} {sum(tot.values()):12d}  {sum(gap.values()):12d}')
