"""Per-bar rhythm-guitar riff signature (attacks + tuplets per beat) -> distinct patterns and how long each repeats."""
import guitarpro as gp
s = gp.parse('/workspace/songs/2026-12-04/10_Under_the_Ice_djent_B-minor.gp5')
def sig(ti, bar):
    m = s.tracks[ti].measures[bar - 1]; out = []
    for k in range(4):
        b0 = k * 960; b1 = b0 + 960; t = 0; att = []; labs = set()
        for b in m.voices[0].beats:
            if b0 <= t < b1 and b.duration.tuplet.enters != 1:
                labs.add(f'{b.duration.tuplet.enters}:{b.duration.tuplet.times}')
            if b.notes and b.status != gp.BeatStatus.rest and b0 <= t < b1:
                att.append(round(t - b0))
            t += b.duration.time
        out.append((tuple(att), '/'.join(sorted(labs)) or 'plain'))
    return tuple(out)
def fmt(sg):
    return ' | '.join((' '.join(str(a) for a in att) if att else '-') + f'({lab})' for att, lab in sg)
sigs = [sig(0, b) for b in range(1, 85)]
runs = []
for b, sg in enumerate(sigs, 1):
    if runs and runs[-1][2] == sg: runs[-1][1] = b
    else: runs.append([b, b, sg])
for a, z, sg in runs:
    print(f'bars {a:2d}-{z:2d} ({z - a + 1} bars): {fmt(sg)}')
played = [sg for sg in sigs if any(a for a, _ in sg)]
print('distinct rhythm-guitar bar patterns (incl. silent):', len(set(sigs)), '; distinct non-silent:', len(set(played)))
