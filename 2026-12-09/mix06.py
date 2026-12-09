"""Song-09 mixed tuplet engine (extended to 7:4 septuplets): real 5:4 quintuplets + 6:4 sextuplets (+ straight) in one 4/4 bar.
Unit = 16/7 ticks (so 4, 5, 6 and 7 subdivisions of a quarter are all whole units).
Quarter beat = 420 units (960 ticks); bar = 1680 units (3840 ticks).
  straight 16th = 240 ticks = 105 units; straight 8th = 480 = 210
  quintuplet 16th (5:4 per quarter) = 192 = 84; quint 8th = 384 = 168; dotted quint 8th = 576 = 252; quint quarter = 768 = 336
  sextuplet 16th (6:4 per quarter) = 160 = 70; sext 8th = 320 = 140; dotted sext 8th = 480 = 210; sext quarter = 640 = 280
  septuplet 16th (7:4 per quarter) = 960/7 = 60; sept 8th = 120; dotted sept 8th = 180; sept quarter = 240
Every piece is split at quarter-beat boundaries (except plain whole-beat values that start on a beat)."""
import bisect
from fractions import Fraction
import gpcore
import guitarpro as gp
from gpcore import *
from guitarpro import Duration, Beat, Note, BeatStatus, NoteType, Measure, Tuplet

U = Fraction(16, 7)
BEAT = 420
BARU = 1680
GP_SLOT_UNITS = 105      # one gpcore sixteenth slot = 240 ticks = 105 units
T54 = Tuplet(5, 4)
T64 = Tuplet(6, 4)
T74 = Tuplet(7, 4)
T32 = Tuplet(3, 2)

# piece length (units) -> Duration, for pieces inside one beat
Q5 = {84: Duration(16, False, T54), 168: Duration(8, False, T54), 252: Duration(8, True, T54), 336: Duration(4, False, T54)}
Q6 = {70: Duration(16, False, T64), 140: Duration(8, False, T64), 210: Duration(8, True, T64), 280: Duration(4, False, T64)}
Q7 = {60: Duration(16, False, T74), 120: Duration(8, False, T74), 180: Duration(8, True, T74), 240: Duration(4, False, T74)}
# triplet (3:2): eighth triplet = 320 ticks = 140 units; quarter triplet = 640 = 280; sixteenth triplet = 160 = 70 (same lengths as 6:4 values, so the grid tag decides the label)
TR = {70: Duration(16, False, T32), 140: Duration(8, False, T32), 280: Duration(4, False, T32)}
ST = {105: Duration(16), 210: Duration(8), 315: Duration(8, True)}
# spans that start on a beat and cover whole beats
PLAIN = {420: Duration(4), 840: Duration(2), 1260: Duration(2, True), 1680: Duration(1)}

def _expected_ticks(d):
    TICK = {1: 3840, 2: 1920, 4: 960, 8: 480, 16: 240, 32: 120, 64: 60}
    nominal = TICK[d.value] * (Fraction(3, 2) if d.isDotted else 1)
    return nominal * Fraction(d.tuplet.times, d.tuplet.enters)

def _grids_for(pos, grid):
    """Candidate piece tables for a piece starting at `pos` inside the beat, in preference order."""
    ok = {'quint': pos % 84 == 0, 'sext': pos % 70 == 0, 'sept': pos % 60 == 0, 'straight': pos % 105 == 0, 'trip': pos % 70 == 0}
    tables = {'quint': Q5, 'sext': Q6, 'sept': Q7, 'straight': ST, 'trip': TR}
    default = ['straight', 'quint', 'sext', 'sept']
    order = {'quint': ['quint', 'straight', 'sext', 'sept'], 'sext': ['sext', 'straight', 'quint', 'sept'],
             'sept': ['sept', 'straight', 'quint', 'sext'], 'straight': default,
             'trip': ['trip', 'straight', 'quint', 'sext', 'sept']}.get(grid, default)
    return [tables[g] for g in order if ok[g]]

def _split(o, n, bar_len, grid):
    out = []
    s = o
    while n > 0:
        beat_start = (s // BEAT) * BEAT
        room = beat_start + BEAT - s
        pos = s - beat_start
        if pos == 0 and n >= BEAT:
            c = BEAT * min(n // BEAT, 4, (bar_len - s) // BEAT)
            if c >= BEAT:
                out.append((s, c, None)); s += c; n -= c; continue
        cands = []
        for ti, table in enumerate(_grids_for(pos, grid)):
            for k in sorted(table, reverse=True):
                if k <= n and k <= room and all(k != c[0] for c in cands):
                    cands.append((k, ti, table))
        cands.sort(key=lambda c: (-c[0], c[1]))   # longest first, preferred grid first on ties
        chosen = None
        for k, ti, table in cands:
            rest = _split(s + k, n - k, bar_len, grid) if n - k > 0 else []
            if rest is not None:
                tag = 'trip' if table is TR else None
                chosen = [(s, k, tag)] + rest
                break
        if chosen is None:
            return None
        out.extend(chosen)
        return out
    return out


_CUR = ['?', 0]
def split_span(o, n, bar_len, grid='auto'):
    r = _split(o, n, bar_len, grid)
    if r is None:
        beat_start = (o // BEAT) * BEAT
        raise ValueError(f'cannot notate: start {o} len {n} grid {grid} pos {o - beat_start} room {beat_start + BEAT - o} (track {_CUR[0]}, bar {_CUR[1]})')
    return r

def _dur_for(ps, pc, grid='auto'):
    if grid == 'trip' and pc in TR:
        return TR[pc]
    if pc in PLAIN and ps % BEAT == 0:
        return PLAIN[pc]
    for table in (ST, Q5, Q6, Q7):
        if pc in table:
            # 210 units = straight 8th = dotted sext 8th (both 480 ticks): prefer the straight one when the piece starts on the straight grid
            if pc == 210 and table is Q6 and ps % 105 == 0:
                continue
            return table[pc]
    raise ValueError(f'no duration for {pc} units at {ps}')

def _make_beat(voice, dur, e, tied_in):
    beat = Beat(voice, duration=Duration(dur.value, dur.isDotted, Tuplet(dur.tuplet.enters, dur.tuplet.times)))
    if e is None:
        beat.status = BeatStatus.rest
    else:
        beat.status = BeatStatus.normal
        for st, fr, typ in e['notes']:
            nt = Note(beat, value=fr, velocity=e['vel'], string=st,
                      type=NoteType.tie if tied_in else (NoteType.dead if typ == 'dead' else NoteType.normal))
            nt.effect.letRing = bool(e.get('ring'))
            nt.effect.palmMute = bool(e.get('palm'))
            nt.effect.staccato = bool(e.get('stacc')) and not tied_in
            nt.effect.accentuatedNote = bool(e.get('accent')) and not tied_in
            if e.get('slide') and not tied_in:          # 2026-12-09: legato slide into the next note (808-style glide)
                nt.effect.slides = [gp.SlideType.legatoSlideTo]
            beat.notes.append(nt)
        if not tied_in and e.get('text') and beat.notes:
            beat.text = e['text']
    voice.beats.append(beat)

def mrender(track, events, voice=0, append=True):
    """events: start/length in UNITS (16 ticks); optional 'grid' ('quint'|'sext'|'straight'|'auto')."""
    events = sorted(events, key=lambda e: e['start'])
    starts = [b['start'] * GP_SLOT_UNITS for b in gpcore.BARS]
    lens = [b['len'] * GP_SLOT_UNITS for b in gpcore.BARS]
    total = gpcore.cursor * GP_SLOT_UNITS
    per = [[] for _ in gpcore.BARS]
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
    def _gap_grid(lo, hi):
        """a rest gap inside a beat takes the tuplet grid of the neighbouring events in that same beat"""
        bb = (lo // BEAT) * BEAT
        g_prev = g_next = None
        for o2, n2, e2, c2 in per[b]:
            if o2 + n2 == lo and o2 >= bb:
                g_prev = e2.get('grid', 'auto')
            if o2 == hi and o2 < bb + BEAT:
                g_next = e2.get('grid', 'auto')
        for g in (g_next, g_prev):
            if g in ('trip', 'quint', 'sext', 'sept'):
                return g
        return 'straight'

    for b, bar in enumerate(gpcore.BARS):
        _CUR[0], _CUR[1] = track.name, b + 1
        if append:
            meas = Measure(track, gpcore.song.measureHeaders[b])
        else:
            meas = track.measures[b]
        v = meas.voices[voice]
        pieces = []
        cur = 0
        for o, n, e, cont in per[b]:
            if o > cur:
                for ps, pc, tg in split_span(cur, o - cur, lens[b], _gap_grid(cur, o)):
                    pieces.append((ps, pc, None, False, tg))
            first = True
            for ps, pc, tg in split_span(o, n, lens[b], e.get('grid', 'auto')):
                ev = e
                tied = cont or not first
                if e.get('no_tie') and tied:
                    ev = None
                pieces.append((ps, pc, ev, tied and ev is not None, tg))
                first = False
            cur = o + n
        if cur < lens[b]:
            for ps, pc, tg in split_span(cur, lens[b] - cur, lens[b], _gap_grid(cur, lens[b])):
                pieces.append((ps, pc, None, False, tg))
        for ps, pc, ev, tied, tg in pieces:
            g = (ev or {}).get('grid', 'auto')
            if tg == 'trip':
                g = 'trip'
            dur = _dur_for(ps, pc, g)
            assert _expected_ticks(dur) == pc * U, (ps, pc, dur.value, dur.tuplet.enters)
            _make_beat(v, dur, ev, tied)
        if append:
            track.measures.append(meas)
