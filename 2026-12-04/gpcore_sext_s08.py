"""Sextuplet-grid extension of gpcore. Unit = 80 ticks (1/3 of a sixteenth).
A beat (quarter = 960 ticks) = 12 units.
  sextuplet 16th (6:4) = 160 ticks = 2 units; sextuplet 8th (6:4) = 320 = 4; dotted sext. 8th = 480 = 6
  straight 16th = 240 = 3 units; straight 8th = 480 = 6
Durations inside a beat are chosen from the track's grid ('sext' or 'straight'); spans crossing a beat
boundary are split there, and longer spans on beat starts use ordinary (non-tuplet) values."""
import bisect
import gpcore_s08 as gpcore
from gpcore_s08 import *
from guitarpro import Duration, Beat, Note, BeatStatus, NoteType, Measure, Tuplet

U = 80
BEAT = 12          # units per quarter-note beat
T64 = Tuplet(6, 4)

# units -> Duration within a beat, per grid
SEXT = {2: Duration(16, False, T64), 4: Duration(8, False, T64), 6: Duration(8, True, T64),
        8: Duration(4, False, T64)}   # 10 units (5 sextuplets) is not a single value: split
STRAIGHT = {3: Duration(16), 6: Duration(8), 9: Duration(8, True)}
# units -> Duration for spans that start on a beat and cover whole beats
PLAIN = {12: Duration(4), 24: Duration(2), 36: Duration(2, True), 48: Duration(1)}

def _dur(ticks):
    return Duration.fromTime(ticks)

def _options(grid, pos):
    """Allowed piece lengths (units) for a span starting at `pos` inside a beat, with their Duration."""
    opts = {}
    if grid == 'sext':
        if pos % 2 == 0:
            opts = {k: v for k, v in SEXT.items()}
        elif pos % 3 == 0:
            opts = {3: Duration(16), 6: Duration(8), 9: Duration(8, True)}
        else:   # position 1,5,7,11 inside beat
            opts = {1: Duration(32, False, T64)}
    else:
        if pos % 3 == 0:
            opts = {3: Duration(16), 6: Duration(8), 9: Duration(8, True)}
        elif pos % 2 == 0:
            opts = {2: Duration(16, False, T64), 4: Duration(8, False, T64), 8: Duration(4, False, T64)}
        else:
            opts = {1: Duration(32, False, T64)}
    # pieces must end on the grid of the same kind where possible; keep generic
    return opts

def _within(grid, pos, room, n):
    opts = _options(grid, pos)
    cands = [k for k in sorted(opts, reverse=True) if k <= n and k <= room]
    if not cands:
        # try to reach next grid point with the smallest representable piece
        for k in (1,):
            if k <= n and k <= room:
                return k, Duration(32, False, T64)
        raise ValueError(f'cannot represent span grid={grid} pos={pos} n={n} room={room}')
    return cands[0], opts[cands[0]]

def _beat_starts(bar):
    out, acc = [], 0
    for g in bar['groups']:
        out.append(acc); acc += g * 3
    out.append(acc)
    return out

def _ends_on_beat(bar, pos):
    return pos in _beat_starts(bar)

def xchunks(bar, s, n, grid):
    """Return list of (units, Duration) covering [s, s+n) in this bar."""
    out = []
    groups = [g * 3 for g in bar['groups']]    # beat groups in units
    while n > 0:
        acc = 0
        for g in groups:
            if s < acc + g:
                break
            acc += g
        room = acc + g - s
        pos = s - acc
        if pos == 0:
            # whole-beat spans: allowed only when they end on a beat boundary (end of span is a beat start or later
            # split at next boundaries anyway) -> take as many whole beats as fit before the end of the span / bar
            avail = min(n, bar['len'] * 3 - s)
            whole = [k for k in sorted(PLAIN, reverse=True) if k <= avail and _ends_on_beat(bar, s + k)]
            if whole:
                c = whole[0]
                out.append((c, PLAIN[c])); s += c; n -= c
                continue
        c, dur = _within(grid, pos, room, n)
        out.append((c, dur)); s += c; n -= c
    return out

def xadd(voice, bar, o, n, grid, e=None, cont=False):
    for k, (c, dur) in enumerate(xchunks(bar, o, n, grid)):
        beat = Beat(voice, duration=Duration(dur.value, dur.isDotted, Tuplet(dur.tuplet.enters, dur.tuplet.times)))
        if e is None or (e.get('no_tie') and k > 0):
            beat.status = BeatStatus.rest
        else:
            beat.status = BeatStatus.normal
            tied = k > 0 or cont
            for st, fr, typ in e['notes']:
                nt = Note(beat, value=fr, velocity=e['vel'], string=st,
                          type=NoteType.tie if tied else (NoteType.dead if typ == 'dead' else NoteType.normal))
                nt.effect.letRing = bool(e.get('ring'))
                nt.effect.palmMute = bool(e.get('palm'))
                nt.effect.staccato = bool(e.get('stacc')) and not tied
                nt.effect.hammer = bool(e.get('hammer')) and not tied
                nt.effect.accentuatedNote = bool(e.get('accent')) and not tied
                beat.notes.append(nt)
            if k == 0 and not cont and e.get('text') and beat.notes:
                beat.text = e['text']
        voice.beats.append(beat)

def units_cursor():
    return gpcore.cursor * 3

def xrender(track, events, grid='sext'):
    """events positions/lengths in UNITS (80 ticks)."""
    events = sorted(events, key=lambda e: e['start'])
    starts = [b['start'] * 3 for b in gpcore.BARS]
    lens = [b['len'] * 3 for b in gpcore.BARS]
    per = [[] for _ in gpcore.BARS]
    total = units_cursor()
    for i, e in enumerate(events):
        for j in range(i + 1, len(events)):
            if events[j]['start'] > e['start']:
                e['length'] = min(e['length'], events[j]['start'] - e['start']); break
            else:
                raise AssertionError(f'two events on same slot in {track.name}: {e} / {events[j]}')
        assert e['length'] > 0, e
        s, n, cont = e['start'], e['length'], False
        while n > 0 and s < total:
            b = bisect.bisect_right(starts, s) - 1
            o = s - starts[b]; m = min(n, lens[b] - o)
            per[b].append((o, m, e, cont)); s += m; n -= m; cont = True
            if e.get('no_tie'): break
    for b, bar in enumerate(gpcore.BARS):
        meas = Measure(track, gpcore.song.measureHeaders[b]); v = meas.voices[0]; cur = 0
        for o, n, e, cont in per[b]:
            if o > cur: xadd(v, bar, cur, o - cur, grid)
            xadd(v, bar, o, n, grid, e, cont); cur = o + n
        if cur < lens[b]: xadd(v, bar, cur, lens[b] - cur, grid)
        track.measures.append(meas)
