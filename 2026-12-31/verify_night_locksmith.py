#!/usr/bin/env python3
# Read-back checks for The Night Locksmith (parses the .gp5 file, not the build script data).
import glob, json, os, sys
import guitarpro as gp
HERE = os.path.dirname(os.path.abspath(__file__))
f = glob.glob(os.path.join(HERE, '01_The_Night_Locksmith*.gp5'))[0]
plan = json.load(open(os.path.join(HERE, 'night_locksmith_plan.json')))
song = gp.parse(f)
SCALE = {2, 4, 5, 7, 9, 10, 0}
CH = {'Dm': (2, [2,5,9]), 'F': (5, [5,9,0]), 'G5': (7, [7,2]), 'Gm': (7, [7,10,2]), 'C': (0, [0,4,7]),
      'C5': (0, [0,7]), 'Bb': (10, [10,2,5]), 'Am': (9, [9,0,4]), 'D5': (2, [2,9]), 'F5': (5, [5,0])}
harm = sorted(plan['harm'])
hs = [h[0] for h in harm]
import bisect
def chord_at(slot): return harm[bisect.bisect_right(hs, slot) - 1][1]
ok = True
def fail(msg):
    global ok; ok = False; print('FAIL', msg)

# notes: (track, start_slot, end_slot, pitch, string, fret, bar)
notes = {t.name: [] for t in song.tracks}
attacks = {t.name: [] for t in song.tracks}
barsums = 0; drumbars = []
for t in song.tracks:
    tun = {s.number: s.value for s in t.strings}
    open_notes = {}
    for bi, m in enumerate(t.measures):
        h = m.header
        expect = h.timeSignature.numerator * (3840 // h.timeSignature.denominator.value)
        pos = h.start; tot = 0; sig = []
        for b in m.voices[0].beats:
            d = b.duration.time
            for n in b.notes:
                if t.isPercussionTrack:
                    sig.append(((pos - h.start), n.value)); continue
                p = tun[n.string] + n.value
                if n.type == gp.NoteType.tie and n.string in open_notes:
                    open_notes[n.string][2] = (pos + d - 960) // 80
                else:
                    rec = [t.name, (pos - 960) // 80, (pos + d - 960) // 80, p, n.string, n.value, bi + 1, n.type == gp.NoteType.dead]
                    notes[t.name].append(rec); open_notes[n.string] = rec
                    attacks[t.name].append(rec)
            pos += d; tot += d
        if tot != expect: fail(f'{t.name} bar {bi+1} sums {tot} != {expect}')
        barsums += 1
        if t.isPercussionTrack: drumbars.append(tuple(sig))
print('track-bars checked', barsums, 'bars', len(song.measureHeaders))
print('markers', [(h.number, h.marker.title) for h in song.measureHeaders if h.marker])
from collections import Counter
print('metres', Counter(f'{h.timeSignature.numerator}/{h.timeSignature.denominator.value}' for h in song.measureHeaders))
secs = sum(h.timeSignature.numerator * (4 / h.timeSignature.denominator.value) for h in song.measureHeaders) * 60 / song.tempo
print('length', f'{int(secs // 60)}:{secs % 60:04.1f}', 'tempo', song.tempo)

pitched = [t.name for t in song.tracks if not t.isPercussionTrack]
out = 0
for nm in pitched:
    for r in notes[nm]:
        if r[3] % 12 not in SCALE: out += 1; print('  out of key', nm, 'bar', r[6], r[3])
print('notes outside D Aeolian:', out, 'of', sum(len(notes[n]) for n in pitched))
if out: ok = False

# frets and jumps
for nm in pitched:
    fr = [r[5] for r in notes[nm]]
    jumps = 0
    bystr = {}
    for r in sorted(notes[nm], key=lambda r: r[1]):
        prev = bystr.get(r[4])
        if prev and r[5] != 0 and r[1] - prev[1] <= 6 and abs(r[5] - prev[5]) > 4:
            jumps += 1; print('    jump', nm, 'bar', r[6], prev[5], '->', r[5], 'string', r[4])
        bystr[r[4]] = r
    print(f'  {nm}: frets {min(fr)}-{max(fr)}, fast same-string jumps >4: {jumps}')

# semitone rubs
rubs = Counter(); rublist = []
for i, a in enumerate(pitched):
    for b in pitched[i + 1:]:
        for x in notes[a]:
            for y in notes[b]:
                if x[1] < y[2] and y[1] < x[2] and (x[3] - y[3]) % 12 in (1, 11):
                    rubs[(a, b)] += 1; rublist.append((x[6], a, x[3], b, y[3], x[1], y[1]))
# within one track (chords and ringing)
print('semitone rubs between tracks:', sum(rubs.values()), dict(rubs))
for r in rublist[:15]: print('   ', r)
if rubs: ok = False

# lyrics
lyr = song.lyrics.lines[0].lyrics
syl = len(lyr.replace('-', ' ').split())
sung = len(notes['Voice (rap + hook)'])
print('lyrics syllables', syl, 'sung notes', sung)
if syl != sung: fail('lyrics mismatch')

# bass rules
bass = sorted(notes['Bass (picked)'], key=lambda r: r[1])
onb = bad = 0
chordtracks = ['Rhythm Guitar (distortion)', 'Rhodes', 'Clean Guitar (theme)']
mingap = 99; fills = 0
starts = [(h.start - 960) // 80 for h in song.measureHeaders]
def beatlen(bar): 
    h = song.measureHeaders[bar - 1]; return 18 if h.timeSignature.denominator.value == 8 else 12
for k, r in enumerate(bass):
    bar = r[6]; off = r[1] - starts[bar - 1]
    root, tones = CH[chord_at(r[1])]
    if off % beatlen(bar) == 0:
        onb += 1
        if r[3] % 12 not in (root, (root + 7) % 12):
            bad += 1; print('  bass on-beat not root/5th: bar', bar, 'slot', off, r[3], chord_at(r[1]))
    else:
        prev = bass[k - 1][3] if k else None; nxt = bass[k + 1][3] if k + 1 < len(bass) else None
        syncopated = r[1] in hs and r[3] % 12 == root   # root of a chord that arrives on this off-beat (Lizzio L12)
        if not (syncopated or r[3] == prev or (nxt is not None and abs(r[3] - nxt) <= 2)):
            bad += 1; print('  bass off-beat not repeat/step: bar', bar, 'slot', off, r[3], 'next', nxt)
    for nm in ['Rhythm Guitar (distortion)', 'Rhodes']:
        for y in notes[nm]:
            if y[1] < r[2] and r[1] < y[2]:
                mingap = min(mingap, y[3] - r[3])
    rgn = [y for y in notes['Rhythm Guitar (distortion)'] if y[1] <= r[1] < y[2]]
    if not rgn: fills += 1
print('bass on-beat notes', onb, 'rule breaks', bad, 'min distance below guitar/rhodes', mingap, 'semitones;',
      fills, 'of', len(bass), 'bass attacks fall in rhythm-guitar rests')
if bad or mingap < 5: ok = False

# drums
dist = len(set(drumbars)); run = best = 1
for i in range(1, len(drumbars)):
    run = run + 1 if drumbars[i] == drumbars[i - 1] else 1; best = max(best, run)
print('drums distinct bars', dist, 'longest identical run', best)

# show a few bars
def show(nm, bar):
    rs = [r for r in notes[nm] if r[6] == bar]
    print(f'  {nm} bar {bar}:', [(r[1] - starts[bar - 1], r[2] - r[1], r[3]) for r in rs][:20])
for nm, bar in [('Rhythm Guitar (distortion)', 5), ('Bass (picked)', 5), ('Voice (rap + hook)', 29),
                ('Voice (rap + hook)', 33), ('Rhythm Guitar (distortion)', 43), ('Clean Guitar (theme)', 59),
                ('Clean Guitar (theme)', 51), ('Voice (rap + hook)', 51), ('Bass (picked)', 55)]:
    show(nm, bar)
print('RESULT', 'PASS' if ok else 'FAIL')
