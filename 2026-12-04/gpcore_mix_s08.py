"""Song-08 mixed tuplet engine: real 5:4 quintuplets + 6:4 sextuplets (+ straight) in one 4/4 bar.
Unit = 16 ticks.  Quarter beat = 60 units (960 ticks); bar = 240 units (3840 ticks).
  straight 16th = 240 ticks = 15 units; straight 8th = 480 = 30
  quintuplet 16th (5:4 per quarter) = 192 = 12; quint 8th = 384 = 24; dotted quint 8th = 576 = 36; quint quarter = 768 = 48
  sextuplet 16th (6:4 per quarter) = 160 = 10; sext 8th = 320 = 20; dotted sext 8th = 480 = 30; sext quarter = 640 = 40
Every piece is split at quarter-beat boundaries (except plain whole-beat values that start on a beat)."""
import bisect
from fractions import Fraction
import gpcore_s08 as gpcore
from gpcore_s08 import *
from guitarpro import Duration, Beat, Note, BeatStatus, NoteType, Measure, Tuplet

U = 16
BEAT = 60
BARU = 240
T54 = Tuplet(5, 4)
T64 = Tuplet(6, 4)

# piece length (units) -> Duration, for pieces inside one beat
Q5 = {12: Duration(16, False, T54), 24: Duration(8, False, T54), 36: Duration(8, True, T54), 48: Duration(4, False, T54)}
Q6 = {10: Duration(16, False, T64), 20: Duration(8, False, T64), 30: Duration(8, True, T64), 40: Duration(4, False, T64)}
ST = {15: Duration(16), 30: Duration(8), 45: Duration(8, True)}
# spans that start on a beat and cover whole beats
PLAIN = {60: Duration(4), 120: Duration(2), 180: Duration(2, True), 240: Duration(1)}

def _expected_ticks(d):
    TICK = {1: 3840, 2: 1920, 4: 960, 8: 480, 16: 240, 32: 120, 64: 60}
    nominal = TICK[d.value] * (Fraction(3, 2) if d.isDotted else 1)
    return nominal * Fraction(d.tuplet.times, d.tuplet.enters)

def _grids_for(pos, grid):
    """Candidate piece tables for a piece starting at `pos` inside the beat, in preference order."""
    q5_ok = pos % 12 == 0
    q6_ok = pos % 10 == 0
    st_ok = pos % 15 == 0
    order = {'quint': ['quint', 'sext', 'straight'], 'sext': ['sext', 'quint', 'straight'],
             'straight': ['straight', 'quint', 'sext']}.get(grid, ['straight', 'quint', 'sext'])
    out = []
    for g in order:
        if g == 'quint' and q5_ok: out.append(Q5)
        if g == 'sext' and q6_ok: out.append(Q6)
        if g == 'straight' and st_ok: out.append(ST)
    return out

def split_span(o, n, bar_len, grid='auto'):
    """Split span [o, o+n) (units, inside one bar) into (start, length) pieces."""
    out = []
    s = o
    while n > 0:
        beat_start = (s // BEAT) * BEAT
        room = beat_start + BEAT - s
        pos = s - beat_start
        if pos == 0 and n >= BEAT:
            c = BEAT * min(n // BEAT, 4, (bar_len - s) // BEAT)
            if c >= BEAT:
                out.append((s, c)); s += c; n -= c; continue
        best = None
        for table in _grids_for(pos, grid):
            cands = [k for k in sorted(table, reverse=True) if k <= n and k <= room]
            if cands:
                best = cands[0]; break
        if best is None:
            raise ValueError(f'cannot notate: start {s} len {n} grid {grid} pos {pos} room {room}')
        out.append((s, best)); s += best; n -= best
    return out

def _dur_for(ps, pc):
    if pc in PLAIN and ps % BEAT == 0:
        return PLAIN[pc]
    for table in (Q5, Q6, ST):
        if pc in table:
            # dotted-8th: 30 units appears in Q6 (dotted sext 8th) and ST (straight 8th). 6:4 dotted 8th = 480 = straight 8th,
            # so prefer straight 8th for display when pos is on the straight grid; but both are the same ticks.
            if pc == 30 and table is Q6 and ps % 15 == 0:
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
            beat.notes.append(nt)
        if not tied_in and e.get('text') and beat.notes:
            beat.text = e['text']
    voice.beats.append(beat)

def mrender(track, events, voice=0, append=True):
    """events: start/length in UNITS (16 ticks); optional 'grid' ('quint'|'sext'|'straight'|'auto')."""
    events = sorted(events, key=lambda e: e['start'])
    starts = [b['start'] * 15 for b in gpcore.BARS]
    lens = [b['len'] * 15 for b in gpcore.BARS]
    total = gpcore.cursor * 15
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
    for b, bar in enumerate(gpcore.BARS):
        if append:
            meas = Measure(track, gpcore.song.measureHeaders[b])
        else:
            meas = track.measures[b]
        v = meas.voices[voice]
        pieces = []
        cur = 0
        for o, n, e, cont in per[b]:
            if o > cur:
                for ps, pc in split_span(cur, o - cur, lens[b], 'straight'):
                    pieces.append((ps, pc, None, False))
            first = True
            for ps, pc in split_span(o, n, lens[b], e.get('grid', 'auto')):
                ev = e
                tied = cont or not first
                if e.get('no_tie') and tied:
                    ev = None
                pieces.append((ps, pc, ev, tied and ev is not None))
                first = False
            cur = o + n
        if cur < lens[b]:
            for ps, pc in split_span(cur, lens[b] - cur, lens[b], 'straight'):
                pieces.append((ps, pc, None, False))
        for ps, pc, ev, tied in pieces:
            dur = _dur_for(ps, pc)
            assert _expected_ticks(dur) == pc * U, (ps, pc, dur.value, dur.tuplet.enters)
            _make_beat(v, dur, ev, tied)
        if append:
            track.measures.append(meas)
