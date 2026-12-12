"""bass check: for every bass note that is not a chord tone of the chord in force, show the step to the next bass note
(approach notes should be a half or whole step from the note they lead into); also list bars where the bass is within a 4th of the rhythm guitar."""
import sys, json, bisect, guitarpro as gp
from collections import Counter
from verify import collect, PC
path = sys.argv[1]; cfg = json.load(open(path.replace('.gp5', '_cfg.json')))
song = gp.parse(path); notes, bs_, bl = collect(song)
bt = cfg['bass_track'] - 1; bc = cfg['bar_chords']
bn = sorted([n for n in notes[bt] if not n['dead']], key=lambda n: n['start'])
steps = Counter(); far = []
for i, n in enumerate(bn[:-1]):
    b = n['bar']; o = n['start'] - bs_[b - 1]; cur = bc[b - 1][0]
    for c in bc[b - 1]:
        if c[0] <= o + 1e-6: cur = c
    if n['midi'] % 12 in cur[3]: continue
    d = abs(bn[i + 1]['midi'] - n['midi']); steps[d] += 1
    if d > 2: far.append((b, PC[n['midi'] % 12], PC[bn[i + 1]['midi'] % 12]))
print('non-chord bass notes by step to next note (semitones):', dict(sorted(steps.items())))
print('non-chord notes not a step from the next (bar, note, next):', far[:40])
low = set()
for gt in cfg.get('rhythm_tracks', []):
    for n in bn:
        for y in notes[gt - 1]:
            if not y['dead'] and y['start'] < n['end'] - 1e-6 and y['end'] > n['start'] + 1e-6 and y['midi'] - n['midi'] < 5: low.add((n['bar'], PC[n['midi'] % 12], PC[y['midi'] % 12]))
print('bass within a 4th of the guitar (bar, bass, guitar):', sorted(low)[:30])
