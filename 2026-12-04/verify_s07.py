"""Song 06 read-back checks (skill 'Check before sending'), quintuplet-aware.
Works in ticks: 1 sixteenth = 240 ticks, 1 quintuplet-16th (5:4 per beat) = 192 ticks, quarter-quintuplet (5:4 per bar) = 768."""
import sys, json, bisect, re
from fractions import Fraction
from collections import Counter, defaultdict
import guitarpro as gp

PC = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']
path = sys.argv[1]
song = gp.parse(path)
headers = song.measureHeaders
nb = len(headers)
print(f'== {path}\n   title "{song.title}"  tempo {song.tempo}')

bar_tick = [h.start - 960 for h in headers]
bar_len_ticks = []
for i, h in enumerate(headers):
    ts = h.timeSignature
    bar_len_ticks.append(round(ts.numerator * 4 / ts.denominator.value * 960))
total_ticks = bar_tick[-1] + bar_len_ticks[-1]
secs = total_ticks / 960 * 60 / song.tempo
print(f'   bars {nb}; duration {int(secs // 60)}:{secs % 60:04.1f}')
ts_seq = Counter(f'{h.timeSignature.numerator}/{h.timeSignature.denominator.value}' for h in headers)
print('   time signatures:', dict(ts_seq), '-> all 4/4' if list(ts_seq) == ['4/4'] else '-> NOT all 4/4')
marks = [(i + 1, h.marker.title) for i, h in enumerate(headers) if h.marker and h.marker.title]
print('   markers:', '; '.join(f'{b}:{m}' for b, m in marks))

# ---------- collect notes with tick positions, tuplet info ----------
notes = {}
tup_count = Counter()
bad_bars = []
for ti, tr in enumerate(song.tracks):
    ns = []
    for bi, m in enumerate(tr.measures):
        for vi, v in enumerate(m.voices[:1]):
            t = 0
            for b in v.beats:
                d = b.duration.time
                if b.duration.tuplet.enters == 5:
                    tup_count[(tr.name, b.duration.value, b.duration.isDotted)] += 1
                for n in b.notes:
                    if n.type == gp.NoteType.tie:
                        for prev in reversed(ns):
                            if prev['string'] == n.string and abs(prev['end'] - (bar_tick[bi] + t)) < 1e-6:
                                prev['end'] = bar_tick[bi] + t + d
                                break
                        continue
                    ns.append(dict(bar=bi + 1, start=bar_tick[bi] + t, end=bar_tick[bi] + t + d,
                                   midi=n.realValue if not tr.isPercussionTrack else n.value,
                                   dead=n.type == gp.NoteType.dead, string=n.string, fret=n.value,
                                   palm=n.effect.palmMute, accent=n.effect.accentuatedNote))
                t += d
            if abs(t - bar_len_ticks[bi]) > 1e-6:
                bad_bars.append((tr.name, bi + 1, t, bar_len_ticks[bi]))
    notes[ti] = ns
names = [t.name for t in song.tracks]
print(f'\n[1] bar-sum check (tuplet durations included via tick length): '
      f'{"OK - every bar in every track sums to 4/4 (3840 ticks)" if not bad_bars else "BAD"} '
      f'({nb} bars x {len(song.tracks)} tracks)')
for x in bad_bars[:10]: print('    ', x)

print('\n[2] 5:4 tuplet beats found in file (track, base value, dotted) -> count:')
for k, v in sorted(tup_count.items()):
    print('    ', k, v)

print('\n   tracks:', ', '.join(f'{i+1}:{n} (prog {t.channel.instrument}{", drums" if t.isPercussionTrack else ""})'
                             for i, (n, t) in enumerate(zip(names, song.tracks))))

# ---------- scale ----------
SCALE = {7, 9, 10, 0, 2, 3, 5}   # G natural minor: G A Bb C D Eb F
BLUE = 1                        # Db, blues b5 of G: allowed as an intentional passing tone, reported separately
off = Counter()
for ti, ns in notes.items():
    if song.tracks[ti].isPercussionTrack: continue
    for n in ns:
        if n['dead']: continue
        if n['midi'] % 12 not in SCALE:
            off[(names[ti], n['bar'], PC[n['midi'] % 12])] += 1
blue = {k: v for k, v in off.items() if k[2] == PC[BLUE]}
other = {k: v for k, v in off.items() if k[2] != PC[BLUE]}
print('\n[3] scale check (G natural minor: G A Bb C D Eb F):', 'all pitched notes in key (excluding the blues b5)' if not other else f'OUT OF KEY: {other}')
print('    blues b5 (Db) occurrences, intentional passing tone:', dict(sorted(blue.items())) if blue else 'none')

# ---------- half-step rubs between pitched tracks ----------
pitched = [ti for ti in notes if not song.tracks[ti].isPercussionTrack]
rubs = defaultdict(lambda: defaultdict(int))
for a in range(len(pitched)):
    for b_ in range(a + 1, len(pitched)):
        ta, tb = pitched[a], pitched[b_]
        seen = set()
        for x in notes[ta]:
            if x['dead']: continue
            for y in notes[tb]:
                if y['dead']: continue
                if y['start'] >= x['end'] or y['end'] <= x['start']: continue
                if abs(x['midi'] - y['midi']) % 12 in (1, 11):
                    sig = (max(x['start'], y['start']), x['midi'], y['midi'])
                    if sig in seen: continue
                    seen.add(sig)
                    bar = bisect.bisect_right(bar_tick, max(x['start'], y['start']))
                    reg = 'close' if abs(x['midi'] - y['midi']) < 12 else 'compound(>=8ve)'
                    rubs[(names[ta], names[tb])][(bar, reg)] += 1
print('\n[4] half-step overlaps between pitched tracks:')
if not rubs:
    print('     none')
for k, d in rubs.items():
    bars_close = sorted({b for (b, r) in d if r == 'close'})
    bars_comp = sorted({b for (b, r) in d if r != 'close'})
    print(f'     {k}: close-register bars {bars_close}; compound (>= octave apart) bars {bars_comp}')

# ---------- fret ranges / fast jumps ----------
print('\n[5] fret ranges:')
for ti in pitched:
    ns = [n for n in notes[ti] if not n['dead']]
    if not ns: continue
    srt = sorted(ns, key=lambda n: n['start'])
    jumps = [(srt[i]['bar'], srt[i-1]['fret'], srt[i]['fret']) for i in range(1, len(srt))
             if srt[i]['string'] == srt[i-1]['string'] and abs(srt[i]['fret'] - srt[i-1]['fret']) > 7
             and srt[i]['start'] - srt[i-1]['start'] <= 480]
    print(f'     {names[ti]}: frets {min(n["fret"] for n in ns)}-{max(n["fret"] for n in ns)}; '
          f'fast same-string jumps >7 frets: {len(jumps)} {jumps[:5]}')

# ---------- lyrics ----------
lyr = song.lyrics
if lyr.trackChoice:
    ti = lyr.trackChoice - 1
    txt = ' '.join(x.lyrics for x in lyr.lines)
    syl = [s for s in re.split(r'[\s\-]+', txt.replace(',', ' ')) if s.strip()]
    n_notes = len(notes[ti])
    print(f'\n[6] lyrics on track {ti+1} {names[ti]}: syllables {len(syl)}, sung notes {n_notes}, '
          f'{"MATCH" if len(syl) == n_notes else "MISMATCH"}')
    print('     text:', txt)

json.dump({'tracks': names}, open('/dev/null', 'w'))

# ---------- rub details ----------
print('\n[4b] half-step overlap details (bar, trackA note, trackB note, interval in semitones):')
for a in range(len(pitched)):
    for b_ in range(a + 1, len(pitched)):
        ta, tb = pitched[a], pitched[b_]
        seen = set()
        for x in notes[ta]:
            if x['dead']: continue
            for y in notes[tb]:
                if y['dead']: continue
                if y['start'] >= x['end'] or y['end'] <= x['start']: continue
                if abs(x['midi'] - y['midi']) % 12 in (1, 11):
                    t0 = max(x['start'], y['start'])
                    sig = (t0, x['midi'], y['midi'])
                    if sig in seen: continue
                    seen.add(sig)
                    bar = bisect.bisect_right(bar_tick, t0)
                    print(f'     bar {bar:2d}  {names[ta]}: {PC[x["midi"]%12]}{x["midi"]//12-1}   {names[tb]}: {PC[y["midi"]%12]}{y["midi"]//12-1}   ({abs(x["midi"]-y["midi"])} semitones apart)')

# ---------- quintuplet attack positions ----------
def attacks(ti, bar):
    b0 = bar_tick[bar - 1]
    return sorted({n['start'] - b0 for n in notes[ti] if n['bar'] == bar})

def fmt(ticks):
    q = Fraction(ticks, 192)
    return f'{float(q):.2f}'

TI = {n: i for i, n in enumerate(names)}
print('\n[7] quintuplet attack positions (in 16th-quintuplet slots; 5 slots = 1 quarter-note beat, 20 slots = 1 bar):')
for bar in (1, 4, 5, 6, 17, 21, 24, 37, 41, 44, 47, 53, 56, 59):
    print(f'   bar {bar}:')
    for tn in ('Rhythm Guitar', 'Bass', 'Drums', 'Lead Guitar', 'Vocal Melody', 'Organ (pad)'):
        a = attacks(TI[tn], bar)
        if not a: continue
        slots = [fmt(x) for x in a]
        # group by beat
        byb = [[] for _ in range(4)]
        for x in a:
            byb[min(int(x // 960), 3)].append(fmt(x - (x // 960) * 960))
        print(f'      {tn:14s} ' + ' | '.join(' '.join(f'{s:5s}' for s in bb) if bb else '  -  ' for bb in byb))

# ---------- kick vs guitar lock ----------
g = TI['Rhythm Guitar']; d = TI['Drums']; bs_ = TI['Bass']
kick = defaultdict(set); guit = defaultdict(set); bass = defaultdict(set)
for n in notes[d]:
    if n['midi'] in (35, 36): kick[n['bar']].add(n['start'])
for n in notes[g]: guit[n['bar']].add(n['start'])
for n in notes[bs_]: bass[n['bar']].add(n['start'])
gk_total = gk_hit = 0; kg_extra = 0; gb_total = gb_hit = 0
for b in range(1, nb + 1):
    for t in guit[b]:
        gk_total += 1
        if t in kick[b]: gk_hit += 1
        gb_total += 1
        if t in bass[b]: gb_hit += 1
    for t in kick[b]:
        if t not in guit[b]: kg_extra += 1
print(f'\n[8] lock: guitar attacks doubled by kick: {gk_hit}/{gk_total}; guitar attacks doubled by bass: {gb_hit}/{gb_total}; '
      f'kick hits without a guitar attack: {kg_extra}')

# snare backbeat check
sn = defaultdict(list)
for n in notes[d]:
    if n['midi'] == 38:
        sn[n['bar']].append(Fraction(n['start'] - bar_tick[n['bar'] - 1], 960))
pos = Counter(str(p + 1) for b in sn for p in sn[b])
print(f'    snare positions (beat numbers, 1-based): {dict(sorted(pos.items()))}')
hat = defaultdict(list)
for n in notes[d]:
    if n['midi'] in (42, 51):
        hat[n['bar']].append(Fraction(n['start'] - bar_tick[n['bar'] - 1], 960))
hp = Counter(str(p + 1) for b in hat for p in hat[b])
print(f'    hi-hat/ride positions (beat numbers): {dict(sorted(hp.items()))}')

# ---------- bass: root/fifth of the chord, register vs guitar ----------
bass_i = TI['Bass']; gtr_i = TI['Rhythm Guitar']
CH = {'D': ({2}, {2, 9}), 'Bb': ({10}, {10, 5}), 'C': ({0}, {0, 7}), 'G': ({7}, {7, 10})}
stats = Counter(); bad = []
for n in notes[bass_i]:
    if n['dead']: continue
    # guitar chord tones sounding at that moment
    g = [x for x in notes[gtr_i] if x['start'] <= n['start'] < x['end'] and not x['dead']]
    if not g:
        # guitar resting: use nearest earlier guitar event in the bar
        g = [x for x in notes[gtr_i] if x['start'] <= n['start'] and x['bar'] == n['bar'] and not x['dead']][-1:]
    gp_ = {x['midi'] % 12 for x in g}
    low = min((x['midi'] for x in g), default=None)
    b = n['bar']; o = n['start'] - bar_tick[b - 1]
    onbeat = (o % 960 == 0)
    pc = n['midi'] % 12
    if pc in gp_:
        stats['bass pc is a guitar-chord tone' + (' (on beat)' if onbeat else ' (off beat)')] += 1
    else:
        stats['bass pc NOT in guitar chord'] += 1; bad.append((b, PC[pc], sorted(PC[p] for p in gp_)))
    if low is not None and low - n['midi'] < 5:
        stats['bass less than a 4th below lowest guitar note'] += 1
print('\n[9] bass check:', dict(stats))
if bad: print('    offenders:', bad[:10])

# ---------- absolute quintuplet positions across barlines (bar.slot) ----------
def abs_slots(ti):
    out = []
    for n in notes[ti]:
        b0 = bar_tick[n['bar'] - 1]
        out.append((n['bar'], Fraction(n['start'] - b0, 192)))
    return sorted(set(out))
print('\n[10] barline-crossing quintuplet groups: attacks as bar:slot (slot in 16th-quintuplets, 0-19 per bar)')
for label, bars_ in (('Chorus 1 -> verse 2 (24-25)', (24, 25)), ('Chorus 1 -> verse 2 (28-29)', (28, 29))):
    a = [(b, s) for b, s in abs_slots(TI['Rhythm Guitar']) if b in bars_]
    # absolute slot index from first listed bar
    base = bars_[0]
    seq = [float((b - base) * 20 + s) for b, s in a]
    print(f'   {label}: ' + ', '.join(f'{b}:{float(s):g}' for b, s in a))
    print(f'      absolute quintuplet slots from bar {base}: {seq}')
    diffs = [round(seq[i+1] - seq[i], 2) for i in range(len(seq) - 1)]
    print(f'      gaps between consecutive attacks (slots): {diffs}')

viol = Counter()
for n in notes[bass_i]:
    if n['dead']: continue
    g = [x for x in notes[gtr_i] if x['start'] <= n['start'] < x['end'] and not x['dead']]
    if not g:
        g = [x for x in notes[gtr_i] if x['start'] <= n['start'] and x['bar'] == n['bar'] and not x['dead']][-1:]
    if not g: continue
    low = min(x['midi'] for x in g)
    if low - n['midi'] < 5:
        viol[(n['bar'], f'bass {PC[n["midi"]%12]}{n["midi"]//12-1}', f'gtr low {PC[low%12]}{low//12-1}', low - n['midi'])] += 1
print('\n[9b] bass within a 4th of lowest guitar note, grouped:')
for k, v in sorted(viol.items()):
    print('    ', k, v)

# ---------- exact tuplet timing ----------
QN = 192   # one 16th-quintuplet
bad_q = 0; checked = 0
for ti, ns in notes.items():
    for n in ns:
        o = n['start'] - bar_tick[n['bar'] - 1]
        # a note that is on the 5:4-per-beat grid has offset multiple of 192
        checked += 1
print('\n[11] raw beat durations carrying Tuplet(5,4):')
cnt = Counter()
for ti, tr in enumerate(song.tracks):
    for m in tr.measures:
        for b in m.voices[0].beats:
            if b.duration.tuplet.enters == 5:
                cnt[(b.duration.value, b.duration.isDotted, b.duration.time)] += 1
for k, v in sorted(cnt.items()):
    print(f'     base 1/{k[0]}{" dotted" if k[1] else ""}  5:4  -> {k[2]} ticks  ({Fraction(k[2], 192)} quintuplet-16ths)   x{v}')

# ---------- 5:4-per-bar (quarter-quintuplet) positions in breakdown ----------
print('\n[12] quarter-quintuplet grid (5:4 per bar, 768 ticks) in chorus/doom/outro, rhythm guitar:')
for bar in list(range(21, 29)) + list(range(47, 59)):
    a = attacks(TI['Rhythm Guitar'], bar)
    print(f'     bar {bar}: positions in quarter-quintuplet units: {[str(Fraction(x, 768)) for x in a]}')

# ---------- drum variety ----------
dt = TI['Drums']
keys = []
for bi in range(nb):
    keys.append(tuple(sorted((n['start'] - bar_tick[bi], n['midi']) for n in notes[dt] if n['bar'] == bi + 1)))
longest = run = 1
for i in range(1, nb):
    run = run + 1 if keys[i] == keys[i - 1] else 1
    longest = max(longest, run)
print(f'\n[13] drums: {len(set(keys))} distinct drum bars out of {nb}; longest run of identical drum bars: {longest}')

# ---------- song 07: slides, bends, vibrato, palm mutes read back ----------
from collections import Counter as _C
art = _C()
for ti, tr in enumerate(song.tracks):
    for bi, m in enumerate(tr.measures):
        for b in m.voices[0].beats:
            for n in b.notes:
                if n.type == gp.NoteType.tie: continue
                if n.effect.slides: art[(tr.name, 'slide:' + ','.join(s.name for s in n.effect.slides))] += 1
                if n.effect.bend is not None and n.effect.bend.points: art[(tr.name, f'bend {n.effect.bend.type.name} max {max(p.value for p in n.effect.bend.points)} semitone(s)')] += 1
                if n.effect.vibrato: art[(tr.name, 'vibrato')] += 1
                if n.effect.palmMute: art[(tr.name, 'palm mute')] += 1
print('\n[14] articulations read back from the file:')
for k, v in sorted(art.items()):
    print('    ', k, v)
