"""Quintuplet-grid engine for song 07 (extends a private copy of gpcore, gpcore_s07.py).
Unit = 48 ticks.
  sixteenth-quintuplet (5:4 per quarter) = 192 ticks = 4 units
  straight 16th = 240 = 5; straight 8th = 480 = 10
  quarter-quintuplet (5:4 per bar, i.e. 5 per 4 quarters) = 768 = 16 units
  2-quintuplet group = 384 = 8; 3-quintuplet group = 576 = 12; 4-group = 768 = 16
Beats/bars in 4/4: beat = 20 units, bar = 80 units, 4/4 sixteenth slot = 5 units."""
import bisect
import gpcore_s07
from gpcore_s07 import *
from guitarpro import Duration, Beat, Note, BeatStatus, NoteType, Measure, Tuplet, SlideType, BendEffect, BendType, BendPoint

SLIDES = {'shift': SlideType.shiftSlideTo, 'legato': SlideType.legatoSlideTo,
          'out_down': SlideType.outDownwards, 'out_up': SlideType.outUpwards,
          'in_below': SlideType.intoFromBelow, 'in_above': SlideType.intoFromAbove}

def bend_points(semis, release=False):
    """Bend up to `semis` semitones and hold (bend), or up and back (bend_release). GP bend values: 1 semitone = 1."""
    v = int(round(semis))
    if release:
        return [BendPoint(0, 0), BendPoint(3, v), BendPoint(6, v), BendPoint(9, 0), BendPoint(12, 0)]
    return [BendPoint(0, 0), BendPoint(3, v), BendPoint(12, v)]

U = 48
BEAT = 20
BAR = 80
T54 = Tuplet(5, 4)

# piece length (units) -> Duration, for pieces inside one beat (and for bar-crossing 5:4 groupings)
DUR_U = {
    4:  Duration(16, False, T54),     # 16th quintuplet
    8:  Duration(8,  False, T54),     # 8th quintuplet (2 x 16th quint)
    12: Duration(8,  True,  T54),     # dotted 8th quintuplet (3 x 16th quint)
    16: Duration(4,  False, T54),     # quarter quintuplet (4 x 16th quint) / quarter-quintuplet
    2:  Duration(32, False, T54),     # 32nd quintuplet (tie fragments only)
    5:  Duration(16),                 # straight 16th
    10: Duration(8),                  # straight 8th
    15: Duration(8, True),            # dotted 8th
    20: Duration(4),                  # quarter
}
# spans that start on a beat and cover whole beats
PLAIN_U = {20: Duration(4), 40: Duration(2), 60: Duration(2, True), 80: Duration(1)}
QBAR_U = {16: Duration(4, False, T54), 32: Duration(2, False, T54)}

def _make_beat(voice, dur, e, tied_in):
    """Write one beat. e=None -> rest. tied_in -> notes are ties of the previous piece."""
    beat = Beat(voice, duration=dur)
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
            nt.effect.hammer = bool(e.get('hammer')) and not tied_in
            nt.effect.accentuatedNote = bool(e.get('accent')) and not tied_in
            if not tied_in:
                # song 07 additions: slides, bends, vibrato (stoner-metal articulation)
                if e.get('slide'):
                    nt.effect.slides = [SLIDES[e['slide']]]
                if e.get('vibrato'):
                    nt.effect.vibrato = True
                if e.get('bend') is not None:
                    semis = e['bend']              # bend amount in semitones (1 = whole step? no: 1 semitone = half step)
                    nt.effect.bend = BendEffect(type=BendType.bendRelease if e.get('bend_release') else BendType.bend,
                                                value=int(round(semis * 100)),
                                                points=bend_points(semis, release=bool(e.get('bend_release'))))
            beat.notes.append(nt)
        if not tied_in and e.get('text') and beat.notes:
            beat.text = e['text']
    voice.beats.append(beat)
    return beat

def split_span(o, n, bar_len, grid='auto'):
    """Split span [o, o+n) (units, inside one bar) into notatable pieces.
    - pieces never cross a quarter-beat boundary, except plain whole-beat values and quarter-quintuplets (16 units)
      on the 5:4-per-bar grid;
    - on the 5:4-per-bar grid (positions multiple of 8) pieces are eighth-quintuplets (8) / quarter-quintuplets (16);
    - on the 5:4-per-beat grid (positions multiple of 4) pieces are 16th/8th/dotted-8th quintuplets;
    - on the straight 16th grid (positions multiple of 5) pieces are straight 16ths/8ths/dotted 8ths;
    - tie fragments of 2 units (32nd quintuplet) are allowed."""
    out = []
    s = o
    while n > 0:
        if s % 16 == 0 and n >= 16 and s + 16 <= bar_len and (grid == 'qbar' or s % BEAT != 0 or n % BEAT != 0):
            c = 32 if (n >= 32 and s + 32 <= bar_len) else 16
            out.append((s, c)); s += c; n -= c; continue
        beat_start = (s // BEAT) * BEAT
        room = beat_start + BEAT - s
        pos = s - beat_start
        if pos == 0 and n >= BEAT:
            c = BEAT * min(n // BEAT, 4)
            out.append((s, c)); s += c; n -= c; continue
        g = grid
        if g == 'auto':
            if pos % 4 == 0 and pos % 5 != 0: g = 'quint'
            elif pos % 5 == 0 and pos % 4 != 0: g = 'straight'
            else: g = 'straight' if (n % 5 == 0 and n % 4 != 0) else 'quint'
        if g == 'qbar':
            opts = [8] if s % 8 == 0 else []
        elif g == 'quint':
            opts = [12, 8, 4] if pos % 4 == 0 else []
        else:
            opts = [15, 10, 5] if pos % 5 == 0 else []
        cands = [k for k in opts if k <= n and k <= room]
        if cands:
            c = cands[0]
        else:
            # tie fragment up to the next grid point / beat boundary
            pts = {beat_start + BEAT}
            for step in (4, 5, 8):
                pts.add(s + (step - s % step if s % step else step))
            nxt = [x for x in pts if s < x <= s + n]
            if not nxt:
                raise ValueError(f'cannot notate: span start {s} len {n} grid {grid} pos {pos} room {room}')
            c = min(nxt) - s
            if c not in DUR_U:
                raise ValueError(f'cannot notate fragment {c} at {s} (span len {n}, grid {grid})')
        out.append((s, c)); s += c; n -= c
    return out

def qrender(track, events):
    """events: start/length in UNITS (48 ticks). Events may cross barlines (split + tied)."""
    events = sorted(events, key=lambda e: e['start'])
    starts = [b['start'] * 5 for b in gpcore_s07.BARS]
    lens = [b['len'] * 5 for b in gpcore_s07.BARS]
    total = gpcore_s07.cursor * 5
    per = [[] for _ in gpcore_s07.BARS]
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
    for b, bar in enumerate(gpcore_s07.BARS):
        meas = Measure(track, gpcore_s07.song.measureHeaders[b]); v = meas.voices[0]; cur = 0
        pieces = []          # (pos, len, event-or-None, tied_in)
        for o, n, e, cont in per[b]:
            if o > cur:
                for ps, pc in split_span(cur, o - cur, lens[b], 'auto'):
                    pieces.append((ps, pc, None, False))
            first = True
            for ps, pc in split_span(o, n, lens[b], e.get('grid', 'auto')):
                ev = e
                tied = cont or not first
                if e.get('no_tie') and tied:
                    ev = None          # drums / dead: no tie, the continuation becomes a rest
                pieces.append((ps, pc, ev, tied and ev is not None))
                first = False
            cur = o + n
        if cur < lens[b]:
            for ps, pc in split_span(cur, lens[b] - cur, lens[b], 'auto'):
                pieces.append((ps, pc, None, False))
        for ps, pc, ev, tied in pieces:
            if pc in PLAIN_U and ps % BEAT == 0:
                dur = PLAIN_U[pc]
            elif pc in QBAR_U:
                dur = QBAR_U[pc]
            elif pc in DUR_U:
                dur = DUR_U[pc]
            else:
                raise ValueError(f'cannot notate piece of {pc} units at {ps} in bar {b+1} ({track.name})')
            _make_beat(v, dur, ev, tied)
        track.measures.append(meas)
