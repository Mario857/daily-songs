#!/usr/bin/env python3
"""Read-back checks for Lantern Row to Tabarca."""
import glob, os, sys, itertools
import guitarpro as gp
from guitarpro.models import NoteType
here = os.path.dirname(os.path.abspath(__file__))
f = glob.glob(os.path.join(here, '*.gp5'))[0]
song = gp.parse(f)
SCALE = {11, 1, 2, 4, 6, 7, 9}
hdr = song.measureHeaders
print('tempo', song.tempo, 'bars', len(hdr))
print('markers', [(i + 1, h.marker.title, '%d/%d' % (h.timeSignature.numerator, h.timeSignature.denominator.value)) for i, h in enumerate(hdr) if h.marker])
bad, notes, frets, beats_by = 0, {}, {}, {}
total = 0
for t in song.tracks:
    tun = {s.number: s.value for s in t.strings}
    lst, last = [], {}
    fr = []
    for mi, m in enumerate(t.measures):
        h = hdr[mi]; exp = h.timeSignature.numerator * (3840 // h.timeSignature.denominator.value)
        pos = 0
        for b in m.voices[0].beats:
            d = b.duration.time
            if b.notes and not t.isPercussionTrack:
                bf = [n.value for n in b.notes if n.type == NoteType.normal and n.value > 0]
                if bf: fr.append((mi + 1, max(bf) - min(bf)))
            for n in b.notes:
                if t.isPercussionTrack:
                    lst.append((h.start + pos, n.value, mi)); continue
                if n.type == NoteType.tie and n.string in last:
                    last[n.string][1] = h.start + pos + d; continue
                if n.type == NoteType.dead: continue
                rec = [h.start + pos, h.start + pos + d, tun[n.string] + n.value, mi + 1, n.string, n.value]
                lst.append(rec); last[n.string] = rec
            pos += d
        if pos != exp: bad += 1; print('BAR SUM', t.name, mi + 1, pos, exp)
        if t is song.tracks[0]: total += exp
    notes[t.name] = lst; frets[t.name] = fr
print('bar-sum errors', bad)
print('seconds %.1f' % (total / 960 * 60 / song.tempo))
pitched = [t.name for t in song.tracks if not t.isPercussionTrack]
for nm in pitched:
    out = [(r[3], r[2]) for r in notes[nm] if r[2] % 12 not in SCALE]
    fs = [r[5] for r in notes[nm]]
    st = max([x[1] for x in frets[nm]] or [0])
    # fast same-string jumps (notes within an eighth of each other)
    jumps = 0
    byst = {}
    for r in sorted(notes[nm]):
        p = byst.get(r[4])
        if p and r[0] - p[0] <= 480 and abs(r[5] - p[5]) > 4 and p[5] > 0 and r[5] > 0: jumps += 1
        byst[r[4]] = r
    print('%-26s notes %4d  out-of-key %d  frets %d-%d  max stretch %d  fast jumps>4 %d' % (nm, len(notes[nm]), len(out), min(fs), max(fs), st, jumps))
for a, b in itertools.combinations(pitched, 2):
    c = 0
    for x in notes[a]:
        for y in notes[b]:
            if x[0] < y[1] and y[0] < x[1] and (x[2] - y[2]) % 12 in (1, 11): c += 1
    if c: print('RUB', a, b, c)
print('rub check done')
bass = notes['Fingered Bass']; zone = 0; mingap = 99
for x in bass:
    for nm in ('Acoustic Guitar (DADGAD)', 'Piano'):
        for y in notes[nm]:
            if x[0] < y[1] and y[0] < x[1]:
                mingap = min(mingap, y[2] - x[2])
                if y[2] - x[2] < 5: zone += 1
print('bass within a 4th of chords:', zone, 'min gap', mingap)
# drums variety
dr = notes['Drums']; bars = {}
for s, v, mi in dr: bars.setdefault(mi, []).append((s - hdr[mi].start, v))
pats = [tuple(sorted(bars.get(i, []))) for i in range(len(hdr))]
run = best = 1
for i in range(1, len(pats)):
    run = run + 1 if pats[i] == pats[i - 1] else 1; best = max(best, run)
print('drum distinct bars', len(set(pats)), 'longest identical run', best)
voice = [r for r in notes['Voice (lyrics)']]
syl = song.lyrics.lines[0].lyrics.replace('-', ' ').split()
print('sung notes', len(voice), 'syllables', len(syl), 'lyrics track', song.lyrics.trackChoice)
