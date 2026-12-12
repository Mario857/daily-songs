"""Shared kit for the 2026-12-09 songs (on top of gpcore.py + mix06.py, copied from 2026-12-07).
Positions are absolute UNITS for the mixed-tuplet engine (mix06: beat = 420 units, straight 16th = 105,
quint 16th = 84, triplet 8th = 140) or SLOTS for the plain sixteenth engine (gpcore.render).
Gives: hand-position-aware note placement, a drum accumulator, a lyric placer that asserts
syllables == sung notes, and a writer that renders every track and stores the checker config."""
import json, os
import gpcore
from gpcore import *
from theory import chord_pcs, chord_root_fifth

NAMES = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'D#': 3, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'Gb': 6,
         'G': 7, 'G#': 8, 'Ab': 8, 'A': 9, 'A#': 10, 'Bb': 10, 'B': 11}
def N(s):
    if isinstance(s, int): return s
    i = 2 if len(s) > 2 and s[1] in '#b' else 1
    return NAMES[s[:i]] + 12 * (int(s[i:]) + 1)

class Hand:
    """keeps one fretting position per track: picks the string/fret for a pitch nearest the last fret"""
    def __init__(self, tb, lo=0, hi=15, start=3, capo=0):
        self.tb, self.lo, self.hi, self.last, self.capo = tb, lo, hi, start, capo
    def __call__(self, m):
        m = N(m) - self.capo
        c = [(i + 1, m - t) for i, t in enumerate(self.tb.tuning) if self.lo <= m - t <= self.hi]
        if not c: raise ValueError(f'{self.tb.name}: cannot place {m + self.capo}')
        s, f = min(c, key=lambda x: (abs(x[1] - self.last) if x[1] else 1.5, -x[0]))
        if f: self.last = f
        return (s, f, 'normal')

class Drums:
    def __init__(self, unit_beat):
        self.D, self.G, self.ub = {}, {}, unit_beat
    def hit(self, p, gms, vel=95, grid=None):
        d = self.D.setdefault(p, {})
        for g in (gms if isinstance(gms, (list, tuple)) else [gms]): d[g] = max(d.get(g, 0), vel)
        if grid: self.G[p] = grid
    def flush(self, tb, total, mix=True):
        ps = sorted(self.D)
        for i, p in enumerate(ps):
            nxt = ps[i + 1] if i + 1 < len(ps) else total
            ln = max(1, min(nxt - p, (p // self.ub + 1) * self.ub - p))
            kw = dict(no_tie=True)
            if mix: kw['grid'] = self.G.get(p, 'straight')
            gms = sorted(self.D[p])[:6]
            tb.put(p, ln, [(k + 1, g, 'normal') for k, g in enumerate(gms)], max(self.D[p].values()), **kw)

class Voice:
    def __init__(self, tb, hand):
        self.tb, self.hand, self.parts, self.count = tb, hand, [], 0
    def sing(self, spec, text, vel=111, **kw):
        """spec: list of (pos, length, pitch[, grid]); one note per syllable (hyphens split syllables)"""
        syl = [s for s in text.replace('-', ' ').split(' ') if s]
        assert len(syl) == len(spec), f'lyric mismatch {len(syl)} syl vs {len(spec)} notes: {text}'
        for it in spec:
            extra = dict(kw)
            if len(it) > 3: extra['grid'] = it[3]
            self.tb.put(it[0], it[1], [self.hand(it[2])], vel, **extra)
        self.parts.append(text); self.count += len(syl)
    def text(self): return ' '.join(self.parts)

def dedupe(tb):
    seen, out = set(), []
    for e in sorted(tb.ev, key=lambda e: e['start']):
        if e['start'] in seen:
            print('DUP', tb.name, e['start']); continue
        seen.add(e['start']); out.append(e)
    tb.ev = out

# ---------------- 2026-12-09 additions: slow-triplet friendly tokens on the mix06 unit grid ----------------
Q, E, S, T, H3, ET = 420, 210, 105, 280, 560, 140   # beat, 8th, 16th, quarter-triplet, half-note-triplet, 8th-triplet (units)
def BS(bar): return gpcore.BARS[bar - 1]['start'] * 105
def fix_grids(tb):
    """clip lengths to the next event and tag every event that starts or ends off the straight 16th grid as a triplet"""
    ev = sorted(tb.ev, key=lambda e: e['start'])
    for i, e in enumerate(ev):
        if i + 1 < len(ev) and ev[i + 1]['start'] > e['start']:
            e['length'] = min(e['length'], ev[i + 1]['start'] - e['start'])
        if e.get('grid') in ('quint', 'sext', 'sept'): continue
        if e['start'] % 105 or (e['start'] + e['length']) % 105: e['grid'] = 'trip'
        else: e['grid'] = 'straight'
    tb.ev = ev
def riff(tb, bar, toks, shapes, vel=None, ring=False, label=False, **kw):
    """toks: (offset_units, length_units, shape_name, kind) kind X accent / x medium / p palm / g ghost / m dead"""
    vel = vel or {'X': 127, 'x': 95, 'p': 95, 'g': 63, 'm': 63}
    for p, ln, nm, k in toks:
        notes = shapes[nm]
        if k == 'm': notes = [(s_, f, 'dead') for s_, f, _ in notes]
        e = tb.put(BS(bar) + p, ln, notes, vel[k], palm=(k == 'p'), ring=ring and k != 'p', accent=(k == 'X'), **kw)
        if label and k != 'm': e['text'] = nm
def line(tb, hand, bar, toks, vel=95, **kw):
    """single-note line: (offset_units, length_units, pitch) relative to the bar start (offsets may run past the bar)"""
    for p, ln, m in toks: tb.put(BS(bar) + p, ln, [hand(m)], vel, **kw)

def write(out, title, tempo, tracks, H, scale, lyrics=None, mix=True, extra_cfg=None, pulse=None):
    """tracks: list of (TrackBuilder, program, channel, percussion, capo). H: bar(1-based) -> [(slot, chord)].
    pulse: optional (drum_track_index0, events) rendered as voice 2 (mix engine)."""
    from mix06 import mrender
    song = new_song(title, tempo, 'Composed for Mario Lucki')
    for k, (tb, prog, ch, perc, capo) in enumerate(tracks):
        dedupe(tb)
        if mix: fix_grids(tb)
        t = add_track(tb.name, tb.tuning, prog, ch, percussion=perc)
        t.offset = capo
        if mix: mrender(t, tb.ev)
        else: render(t, tb.ev)
        if pulse and pulse[0] == k: mrender(t, pulse[1], voice=1, append=False)
    if lyrics: attach_lyrics(lyrics[0], lyrics[1])
    gp.write(gpcore.song, out)
    secs = gpcore.dur_seconds(tempo)
    print('wrote', os.path.basename(out), len(gpcore.BARS), 'bars', '%d:%04.1f' % (secs // 60, secs % 60))
    bc = []
    for b in range(1, len(gpcore.BARS) + 1):
        row = []
        for s_, c in H[b]:
            r, f = chord_root_fifth(c); row.append([s_, r, f, chord_pcs(c)])
        bc.append(row)
    cfg = dict(scale=scale, bar_chords=bc, strong_vel=111, doubling_pairs=[], intended_outside=[])
    cfg.update(extra_cfg or {})
    json.dump(cfg, open(out.replace('.gp5', '_cfg.json'), 'w'))
