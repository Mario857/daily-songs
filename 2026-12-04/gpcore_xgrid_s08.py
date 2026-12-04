"""Per-track mixed grid rendering: each event may carry 'grid' ('sext' or 'straight')."""
import bisect
import gpcore_s08 as gpcore
from gpcore_sext_s08 import xchunks, U
from guitarpro import Duration, Beat, Note, BeatStatus, NoteType, Measure, Tuplet

from fractions import Fraction
TICK = {1: 3840, 2: 1920, 4: 960, 8: 480, 16: 240, 32: 120, 64: 60}

from gpcore_sext_s08 import xchunks as _xc

def _score(chunks):
    """smaller is better: penalise 32nd sextuplets heavily, then number of pieces, then tuplet pieces lightly"""
    sc = 0
    for c, d in chunks:
        if d.value == 32: sc += 100
        if d.tuplet.enters != 1: sc += 1
    return sc + 0.1 * len(chunks)

def smart_chunks(bar, s, n):
    best = None
    for g in ('sext', 'straight'):
        try:
            ch = _xc(bar, s, n, g)
        except Exception:
            continue
        sc = _score(ch)
        if best is None or sc < best[0]:
            best = (sc, ch)
    if best is None:
        raise ValueError('no representation')
    return best[1]

def _mk(v, dur, e, tied, first):
    beat = Beat(v, duration=Duration(dur.value, dur.isDotted, Tuplet(dur.tuplet.enters, dur.tuplet.times)))
    if e is None:
        beat.status = BeatStatus.rest
    else:
        beat.status = BeatStatus.normal
        for st, fr, typ in e['notes']:
            nt = Note(beat, value=fr, velocity=e['vel'], string=st,
                      type=NoteType.tie if tied else (NoteType.dead if typ == 'dead' else NoteType.normal))
            nt.effect.letRing = bool(e.get('ring'))
            nt.effect.palmMute = bool(e.get('palm'))
            nt.effect.staccato = bool(e.get('stacc')) and not tied
            nt.effect.accentuatedNote = bool(e.get('accent')) and not tied
            beat.notes.append(nt)
    v.beats.append(beat)

def render_mixed(track, events, default_grid='sext'):
    events = sorted(events, key=lambda e: e['start'])
    starts = [b['start'] * 3 for b in gpcore.BARS]
    lens = [b['len'] * 3 for b in gpcore.BARS]
    per = [[] for _ in gpcore.BARS]
    total = gpcore.cursor * 3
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
        meas = Measure(track, gpcore.song.measureHeaders[b]); v = meas.voices[0]
        pieces = []          # (pos, len, event-or-None, tied)
        cur = 0
        for o, n, e, cont in per[b]:
            if o > cur: pieces.append((cur, o - cur, None, False))
            pieces.append((o, n, e, cont)); cur = o + n
        if cur < lens[b]: pieces.append((cur, lens[b] - cur, None, False))
        # assign grid per piece: events carry grid; rests take the grid of the surrounding events
        grids = []
        for pos, n, e, tied in pieces:
            grids.append(e.get('grid') if e is not None else None)
        for i in range(len(grids)):
            if grids[i] is None:
                # nearest previous event grid, else next, else default
                g = None
                for j in range(i - 1, -1, -1):
                    if grids[j]: g = grids[j]; break
                if g is None:
                    for j in range(i + 1, len(grids)):
                        if grids[j]: g = grids[j]; break
                grids[i] = g or default_grid
        # split rests between a sext piece and a straight piece at... handled by beat boundaries via chunking; gaps may need 32nds
        for (pos, n, e, tied), g in zip(pieces, grids):
            k = 0
            for c, dur in smart_chunks(bar, pos, n):
                _mk(v, dur, e, tied or k > 0, k == 0)
                k += 1
        # safety: every written duration must equal its nominal unit count in ticks (catches bad tuplet tables)
        t = 0
        for (pos, n, e, tied) in pieces:
            pass
        track.measures.append(meas)
        tot = sum(b.duration.time for b in v.beats)
        assert tot == lens[b] * U, (track.name, b + 1, tot, lens[b] * U)
        t = 0
        for bt in v.beats:
            d = bt.duration
            nominal = TICK[d.value] * (Fraction(3, 2) if d.isDotted else 1)
            real = nominal * Fraction(d.tuplet.times, d.tuplet.enters)
            assert real == d.time, (d.value, d.tuplet.enters, d.time)
            t += d.time
