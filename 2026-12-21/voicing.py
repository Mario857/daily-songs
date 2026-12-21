"""2026-12-13: place several pitches on DIFFERENT strings (a GP5 beat cannot hold two notes on one string)."""
from day09kit import N
def chord_notes(tb, names, lo=0, hi=20):
    ms = sorted((N(m) for m in names), reverse=True)          # highest pitch first -> highest free string
    used, out = set(), []
    for m in ms:
        c = [(i + 1, m - t) for i, t in enumerate(tb.tuning) if lo <= m - t <= hi and i + 1 not in used]
        if not c: raise ValueError(f'{tb.name}: cannot voice {names}')
        s, f = min(c, key=lambda x: (x[1] > 12, x[0]))
        used.add(s); out.append((s, f, 'normal'))
    return out
