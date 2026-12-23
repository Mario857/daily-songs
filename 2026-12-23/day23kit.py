"""2026-12-23 helpers (on top of gpcore + mix06 + day09kit):
- Harm: one chord per bar with a 'safe set' of pitch classes that never contains a semitone pair, so any
  combination of notes drawn from it can never make a semitone or maj7 rub (close or compound).
- Win: fretting window of at most 5 frets (hi - lo <= 4) per track, so consecutive fretted notes never jump > 4 frets.
- flow: lays a lyric line on a rhythm cycle, one note per syllable (asserted by day09kit.Voice).
- audit: build-time proof (safe set, bar clipping, bass >= a 4th below every other pitched note)."""
import bisect
import gpcore
from day09kit import N, BS
S = 105
PCN = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11}

class Harm:
    def __init__(self, safe):
        self.safe = {k: {PCN[x] for x in v} for k, v in safe.items()}
        for k, v in self.safe.items():
            assert not any((a - b) % 12 in (1, 11) for a in v for b in v), k
        self.H = {}
    def set(self, start, chords):
        for i, c in enumerate(chords): self.H[start + i] = c
    def bar_at(self, pos):
        return bisect.bisect_right([b['start'] * S for b in gpcore.BARS], pos)
    def chord_at(self, pos): return self.H[self.bar_at(pos)]
    def ok(self, m, pos): return m % 12 in self.safe[self.chord_at(pos)]
    def snap(self, m, pos, lo=0, hi=127):
        m = N(m); sp = self.safe[self.chord_at(pos)]
        for d in (0, -1, 1, -2, 2, -3, 3, -4, 4, -5, 5, -7, 7, -12, 12):
            c = m + d
            if lo <= c <= hi and c % 12 in sp: return c
        raise ValueError((m, pos))

class Win:
    def __init__(self, tb, lo, hi, opens=True):
        assert hi - lo <= 4
        self.tb, self.lo, self.hi, self.opens, self.last = tb, lo, hi, opens, lo + 2
    def cands(self, m, used=frozenset()):
        return [(i + 1, m - t) for i, t in enumerate(self.tb.tuning)
                if i + 1 not in used and (self.lo <= m - t <= self.hi or (self.opens and m == t))]
    def __call__(self, m):
        m = N(m); c = self.cands(m)
        if not c: raise ValueError(f'{self.tb.name}: cannot place {m}')
        s, f = min(c, key=lambda x: (abs(x[1] - self.last) if x[1] else 0.5, x[0]))
        if f: self.last = f
        return (s, f, 'normal')
    def chord(self, ms):
        ms = sorted((N(m) for m in ms), reverse=True); best = [None]
        def rec(i, used, acc):
            if i == len(ms):
                fr = [f for _, f, _ in acc if f]; sp = (max(fr) - min(fr)) if fr else 0
                if best[0] is None or sp < best[0][0]: best[0] = (sp, list(acc))
                return
            for s, f in self.cands(ms[i], used):
                acc.append((s, f, 'normal')); rec(i + 1, used | {s}, acc); acc.pop()
        rec(0, frozenset(), [])
        if best[0] is None: raise ValueError(f'{self.tb.name}: cannot voice {ms}')
        return best[0][1]

def flow(V, harm, pos, text, durs, contour, lo, hi, last, limit=None, vel=111):
    syl = [s for s in text.replace('-', ' ').split() if s]
    spec = []
    for i in range(len(syl)):
        ln = last if i == len(syl) - 1 else durs[i % len(durs)]
        m = harm.snap(contour[i % len(contour)], pos, lo, hi)
        gr = 'trip' if (ln % S or pos % S) else 'straight'
        spec.append((pos, ln, m, gr)); pos += ln
    if limit is not None: assert pos <= limit, (text, pos, limit)
    V.sing(spec, text, vel=vel)
    return pos

def pitch(tb, n): return tb.tuning[n[0] - 1] + n[1]

def clip(harm, tbs):
    for tb in tbs:
        ev = sorted(tb.ev, key=lambda e: e['start'])
        for i, e in enumerate(ev):
            if i + 1 < len(ev): e['length'] = min(e['length'], ev[i + 1]['start'] - e['start'])
            b = gpcore.BARS[harm.bar_at(e['start']) - 1]
            e['length'] = min(e['length'], (b['start'] + b['len']) * S - e['start'])
            assert e['length'] > 0, (tb.name, e)

def audit(harm, tbs, bass):
    clip(harm, tbs)
    bad_pc, bad_bass, rubs = [], [], 0
    for tb in tbs:
        for e in tb.ev:
            for n in e['notes']:
                if n[2] != 'dead' and not harm.ok(pitch(tb, n), e['start']):
                    bad_pc.append((tb.name, harm.bar_at(e['start']), pitch(tb, n)))
    for e in bass.ev:
        bp = [pitch(bass, n) for n in e['notes'] if n[2] != 'dead']
        if not bp: continue
        for tb in tbs:
            if tb is bass: continue
            for y in tb.ev:
                if y['start'] < e['start'] + e['length'] and y['start'] + y['length'] > e['start']:
                    for n in y['notes']:
                        if n[2] != 'dead' and pitch(tb, n) - max(bp) < 5:
                            bad_bass.append((tb.name, harm.bar_at(e['start'])))
    assert not bad_pc, bad_pc[:10]
    assert not bad_bass, bad_bass[:10]
    print('build audit OK: all pitched notes in chord safe sets; bass >= 4th below all parts')
