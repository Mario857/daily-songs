"""Song 04 (2026-12-10) extra read-back checks for 10/8 (groups 3+3+2+2 = slots 0,6,12,16; 2+2+3+3 = 0,4,8,14).
1 bass on every group start = root or 5th; approach notes and their step into the next note
2 bass attacks that fall in the electric guitar's rests (the pushes/fills), per section
3 attack positions of the polymeter ostinato (in eighths) against the 10/8 group starts
4 top note of every electric chord stab in the choruses
usage: python3 s04_checks.py file.gp5"""
import sys, json, guitarpro as gp
from collections import Counter
from verify import collect, PC
path = sys.argv[1]; cfg = json.load(open(path.replace('.gp5', '_cfg.json')))
song = gp.parse(path); notes, bs_, bl = collect(song)
H = song.measureHeaders
def groups(bi):
    ts = H[bi].timeSignature
    if ts.numerator == 4: return [0, 4, 8, 12]
    return [0, 6, 12, 16] if 'Chorus' not in sec_of(bi) else [0, 4, 8, 14]
SECS = [(i, h.marker.title) for i, h in enumerate(H) if h.marker and h.marker.title]
def sec_of(bi): return [t for i, t in SECS if i <= bi][-1]
bt = cfg['bass_track'] - 1; bc = cfg['bar_chords']
bn = sorted([n for n in notes[bt] if not n['dead']], key=lambda n: n['start'])
def cur_chord(bi, o):
    cur = bc[bi][0]
    for c in bc[bi]:
        if c[0] <= o + 1e-6: cur = c
    return cur
on = Counter(); bad = []; appr = Counter(); apb = []
for i, n in enumerate(bn):
    bi = n['bar'] - 1; o = n['start'] - bs_[bi]; c = cur_chord(bi, o); pc = n['midi'] % 12
    if any(abs(o - g) < 1e-6 for g in groups(bi)):
        if pc in (c[1], c[2]): on['root/5th'] += 1
        else: bad.append((n['bar'], o, PC[pc]))
    elif pc not in c[3] and i + 1 < len(bn):
        d = bn[i + 1]['midi'] - n['midi']; appr[abs(d)] += 1
        if abs(d) > 2: apb.append((n['bar'], PC[pc], PC[bn[i + 1]['midi'] % 12]))
print('1 bass on group starts:', dict(on), 'non root/5th:', bad)
print('  non-chord bass notes by step into next note (semitones):', dict(appr), 'not a step:', apb)
el = [n for n in notes[1] if not n['dead']]
def el_sounding(t): return any(y['start'] <= t + 1e-6 < y['end'] - 1e-6 for y in el)
gap = Counter(); tot = Counter()
for n in bn:
    s = sec_of(n['bar'] - 1).split(' (')[0]; tot[s] += 1
    if not el_sounding(n['start']): gap[s] += 1
print('2 bass attacks in electric rests per section:', {k: f'{gap[k]}/{tot[k]}' for k in tot})
print('3 polymeter ostinato attacks (eighth positions 0-9 in each 10/8 bar; * = accented cell start; groups at 0 3 6 8):')
eltr = song.tracks[1]
for bi in range(32, 42):
    t = 0; row = []
    for b in eltr.measures[bi].voices[0].beats:
        real = [x for x in b.notes if x.type != gp.NoteType.tie]
        if real: row.append(('*' if real[0].velocity >= 111 or real[0].effect.accentuatedNote else '') + f'{t / 480:g}')
        t += b.duration.time
    print(f'   bar {bi + 1}:', ' '.join(row))
print('4 electric chord stabs in choruses, top note per stab:')
for bi in range(len(H)):
    if 'chorus' not in sec_of(bi).lower(): continue
    stabs = {}
    for n in el:
        if n['bar'] == bi + 1: stabs.setdefault(round(n['start'] - bs_[bi], 2), []).append(n['midi'])
    print(f'   bar {bi + 1}:', ' '.join(f'{o / 2:g}:{PC[max(v) % 12]}{max(v) // 12 - 1}' for o, v in sorted(stabs.items())))
