"""Triplet-grid extension of gpcore (unit = 1/3 of a sixteenth = 80 ticks). Supports eighth-note triplets
(3 per quarter), 16th triplets (6 per quarter) and quarter-note triplets (a 3:2 feel, 2 units-of-4)."""
import bisect
from fractions import Fraction
import gpcore
from gpcore import *
from guitarpro import Duration, Beat, Note, BeatStatus, NoteType, Measure

U = 80   # ticks per unit
UNIT_SLOTS = Fraction(1, 3)   # one unit in sixteenth-slots

TDUR = {}
for ticks in (3840, 2880, 1920, 1440, 1280, 960, 720, 640, 480, 320, 240, 160, 120, 80):
    TDUR[ticks // U] = Duration.fromTime(ticks)

def tchunks(bar, s, n):
    """Split [s, s+n) (units) at beat boundaries; each piece must be representable."""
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
        # candidates largest first
        cands = [k for k in sorted(TDUR, reverse=True) if k <= n and k <= room]
        if pos % 2 == 1:
            # odd unit offset inside a beat: only single units fit cleanly unless crossing? choose unit
            cands = [k for k in cands if k == 1] or [1]
        c = cands[0]
        out.append(c); s += c; n -= c
    return out

def tadd(voice, bar, o, n, e=None, cont=False):
    for k, c in enumerate(tchunks(bar, o, n)):
        beat = Beat(voice, duration=TDUR[c])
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

def trender(track, events):
    """events positions/lengths in UNITS (1/3 sixteenth)."""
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
            if o > cur: tadd(v, bar, cur, o - cur)
            tadd(v, bar, o, n, e, cont); cur = o + n
        if cur < lens[b]: tadd(v, bar, cur, lens[b] - cur)
        track.measures.append(meas)
