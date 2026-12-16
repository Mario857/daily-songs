"""Shared build engine for the daily songs (follows the Guitar Tab Composer skill)."""
import bisect, sys
from guitarpro import (Song, Track, MeasureHeader, Measure, Voice, Beat, Note, Duration,
                       BeatStatus, NoteType, GuitarString, MidiChannel, Marker, TimeSignature)
import guitarpro as gp

# ---------------- bar list with metre support ----------------
BARS, cursor = [], 0
METERS = {
    '4/4': (16, 4, 4, [4, 4, 4, 4]), '3/4': (12, 3, 4, [4, 4, 4]), '2/4': (8, 2, 4, [4, 4]),
    '5/4': (20, 5, 4, [4, 4, 4, 4, 4]), '7/4': (28, 7, 4, [4] * 7), '6/4': (24, 6, 4, [4] * 6), '6/8': (12, 6, 8, [6, 6]), '9/8': (18, 9, 8, [6, 6, 6]),
    '12/8': (24, 12, 8, [6, 6, 6, 6]), '7/8': (14, 7, 8, [4, 4, 6]), '5/8': (10, 5, 8, [6, 4]),
}

def reset():
    global BARS, cursor
    BARS, cursor = [], 0

def bars(name, meters):
    """Append bars with given metres ['4/4', '7/8', ...]; returns list of start slots."""
    global cursor
    starts = []
    for i, m in enumerate(meters):
        L, num, den, groups = METERS[m]
        BARS.append(dict(start=cursor, len=L, ts=(num, den), groups=list(groups),
                         meter=m, marker=name if i == 0 else None))
        starts.append(cursor); cursor += L
    return starts

def section(name, n, meter='4/4'):
    return bars(name, [meter] * n)[0]

def dur_seconds(tempo):
    # one slot = one sixteenth = 15/tempo seconds (tempo = quarter-note BPM)
    return cursor * 15.0 / tempo

# ---------------- duration splitting ----------------
def chunks(bar, s, n):
    out, G = [], bar['groups']
    while n > 0:
        acc = 0
        for gi, g in enumerate(G):
            if s < acc + g:
                break
            acc += g
        pos = s - acc
        if pos == 0:
            if bar['len'] == 16 and s == 0 and n >= 16: c = 16
            elif g == 4 and s % 8 == 0 and n >= 8 and gi + 1 < len(G) and G[gi + 1] == 4: c = 8
            elif n >= g: c = g
            elif n >= 4: c = 4
            elif n == 3: c = 3
            else: c = min(n, 2)
        elif pos % 2 == 0:
            c = 4 if (n >= 4 and g - pos >= 4) else (2 if n >= 2 else 1)
        else:
            c = 1
        out.append(c); s += c; n -= c
    return out

DUR = {16: (1, False), 12: (2, True), 8: (2, False), 6: (4, True), 4: (4, False),
       3: (8, True), 2: (8, False), 1: (16, False)}

def add(voice, bar, o, n, e=None, cont=False):
    for k, c in enumerate(chunks(bar, o, n)):
        val, dot = DUR[c]
        beat = Beat(voice, duration=Duration(value=val, isDotted=dot))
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

def render(track, events):
    events = sorted(events, key=lambda e: e['start'])
    starts = [b['start'] for b in BARS]; per = [[] for _ in BARS]
    for i, e in enumerate(events):
        for j in range(i + 1, len(events)):
            if events[j]['start'] > e['start']:
                e['length'] = min(e['length'], events[j]['start'] - e['start']); break
            else:
                raise AssertionError(f'two events on same slot in {track.name}: {e} / {events[j]}')
        assert e['length'] > 0, e
        s, n, cont = e['start'], e['length'], False
        while n > 0 and s < cursor:
            b = bisect.bisect_right(starts, s) - 1
            o = s - starts[b]; m = min(n, BARS[b]['len'] - o)
            per[b].append((o, m, e, cont)); s += m; n -= m; cont = True
            if e.get('no_tie'): break
    for b, bar in enumerate(BARS):
        meas = Measure(track, song.measureHeaders[b]); v = meas.voices[0]; cur = 0
        for o, n, e, cont in per[b]:
            if o > cur: add(v, bar, cur, o - cur)
            add(v, bar, o, n, e, cont); cur = o + n
        if cur < bar['len']: add(v, bar, cur, bar['len'] - cur)
        track.measures.append(meas)

# ---------------- song / tracks ----------------
song = None
def new_song(title, tempo, artist=''):
    global song
    song = Song()
    song.title = title; song.artist = artist; song.tempo = tempo
    song.measureHeaders = []
    tick = 960
    for i, b in enumerate(BARS):
        h = MeasureHeader(number=i + 1, start=tick)
        num, den = b['ts']
        h.timeSignature = TimeSignature(numerator=num, denominator=Duration(value=den))
        if b['marker']:
            h.marker = Marker(title=b['marker'])
        song.measureHeaders.append(h)
        tick += b['len'] * 240
    song.tracks = []
    return song

def add_track(name, tuning, instrument, channel, percussion=False):
    t = Track(song, number=len(song.tracks) + 1, name=name, isPercussionTrack=percussion)
    t.strings = [GuitarString(i + 1, p) for i, p in enumerate(tuning)]
    ch = channel
    t.channel = MidiChannel(channel=ch, effectChannel=ch, instrument=instrument)
    t.measures = []
    song.tracks.append(t)
    return t

# ---------------- helpers for events ----------------
ACC, MED, GHO = 127, 95, 63   # loudness levels at least two steps apart

class TrackBuilder:
    """Holds events for one track and offers pattern helpers."""
    def __init__(self, tuning, name):
        self.tuning = tuning   # high to low
        self.name = name
        self.ev = []
        self.nstrings = len(tuning)

    def shape(self, frets, typ='normal'):
        """frets high-string-first list, 'x' = skip string, else fret number."""
        out = []
        for i, f in enumerate(frets):
            if f == 'x' or f is None:
                continue
            out.append((i + 1, int(f), typ))
        return out

    def pitch(self, midi, lo_fret=0, hi_fret=17, prefer=None):
        """Find (string, fret) for a midi pitch; prefer lower-numbered (higher) strings if prefer='high'."""
        cands = []
        for i, t in enumerate(self.tuning):
            f = midi - t
            if lo_fret <= f <= hi_fret:
                cands.append((i + 1, f))
        if not cands:
            raise ValueError(f'{self.name}: cannot place midi {midi}')
        if prefer == 'low':   # lower-pitched strings = higher string numbers
            cands.sort(key=lambda c: -c[0])
        else:
            cands.sort(key=lambda c: (c[1] if prefer is None else c[0]))
        return cands[0]

    def put(self, start, length, notes, vel=MED, **kw):
        e = dict(start=start, length=length, vel=vel, notes=notes)
        e.update(kw)
        self.ev.append(e)
        return e

    def pattern(self, start, pat, frets, vel_map=None, lengths=None, **kw):
        """Pattern string, one char per slot: X accent, x medium, g ghost, p palm-muted,
        D dead-note accent, m dead ghost, - hold (handled by chord length), . rest.
        Returns list of placed events."""
        vel_map = vel_map or {}
        notes = self.shape(frets)
        placed = []
        for i, ch in enumerate(pat):
            if ch in '-.':
                continue
            n = 1
            if lengths is not None:
                n = lengths[i]
            else:
                j = i + 1
                while j < len(pat) and pat[j] == '-':
                    j += 1
                n = j - i
            vel = vel_map.get(ch, {'X': ACC, 'x': MED, 'g': GHO, 'p': MED, 'D': ACC, 'm': GHO}.get(ch, MED))
            if ch in 'Dm':
                nt = [(s, f, 'dead') for s, f, _ in notes]
                e = self.put(start + i, n, nt, vel, **kw)
            else:
                e = self.put(start + i, n, notes, vel, palm=(ch == 'p') or kw.get('palm', False),
                             **{k: v for k, v in kw.items() if k != 'palm'})
            placed.append(e)
        return placed

def drums_pattern(tb, start, rows, vel=None):
    """rows: list of (gm_drum_number, pattern_string) with one char per slot. Drums: different string per hit."""
    vel = vel or {}
    hits = {}
    for gm, pat in rows:
        for i, ch in enumerate(pat):
            if ch in '-.':
                continue
            hits.setdefault(i, []).append((gm, ch))
    for i in sorted(hits):
        lst = []; seen = set()
        for gm, ch in hits[i]:
            if gm in seen: continue
            seen.add(gm); lst.append((gm, ch))
        notes = []; v = 0
        for k, (gm, ch) in enumerate(lst):
            notes.append((k + 1, gm, 'normal'))
            v = max(v, vel.get(ch, {'X': ACC, 'x': MED, 'g': GHO}.get(ch, MED)))
        # if more hits than strings, extend virtual strings not needed; GP drums use up to 6 strings
        assert len(notes) <= 6, (i, notes)
        tb.put(start + i, 1, notes, v, no_tie=True)

NOTE_NAMES = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']
def pname(m):
    return f'{NOTE_NAMES[m % 12]}{m // 12 - 1}'

# ---------------- lyrics ----------------
class LyricPlacer:
    def __init__(self, tb):
        self.tb = tb
        self.parts = []
    def sing(self, start, notes, text, vel=ACC, lo_fret=0, hi_fret=14, **kw):
        """notes: list of (midi, length_slots) or (midi, length_slots, offset_slots)."""
        syl = [s for s in text.replace('-', ' ').split(' ') if s]
        assert len(syl) == len(notes), f'lyric mismatch: {len(syl)} syllables vs {len(notes)} notes: {text}'
        t = start
        placed = []
        for nt in notes:
            midi, ln = nt[0], nt[1]
            if len(nt) > 2:          # absolute offset from start -> use a positional timeline
                pos = start + nt[2]
            else:
                pos = t
            s, f = self.tb.pitch(midi, lo_fret, hi_fret, prefer=getattr(self, 'prefer', None))
            placed.append([pos, ln, (s, f, 'normal')])
            t = pos + ln
        # clip each note so it ends before the next note starts (rests in between are kept)
        for i in range(len(placed) - 1):
            if placed[i][0] + placed[i][1] > placed[i + 1][0]:
                placed[i][1] = placed[i + 1][0] - placed[i][0]
        for pos, ln, n in placed:
            assert ln > 0, (pos, ln)
            self.tb.put(pos, ln, [n], vel)
        self.parts.append(text)
        return t
    def lyrics_string(self):
        return ' '.join(self.parts)

def attach_lyrics(track_number, text):
    lyr = gp.Lyrics(trackChoice=track_number)
    lyr.lines[0].startingMeasure = 1
    lyr.lines[0].lyrics = text
    sys.modules[__name__].song.lyrics = lyr
