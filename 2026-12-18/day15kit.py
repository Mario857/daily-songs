"""2026-12-15 shared helpers (on top of gpcore + mix06 + day09kit + day14kit), metre-agnostic.
Token lines for hand-written melodic parts (voice, lead, bass, keys):  'A3:2 r:2 Bb3:4 C4:q3 ...'
  pitch:dur  - dur in sixteenth SLOTS (may be fractional, e.g. 1.5), or 'e3' (eighth triplet), 'q3' (quarter triplet),
               'h3' (half-note triplet), 's3' (sixteenth triplet), '5' (one 16th quintuplet); r:dur = rest.
Drum rows: dict gm -> pattern string; one char per step (default a 16th); X=127 x=111 o=95 g=63 '.'=none."""
import gpcore
from day09kit import N, BS
S = 105
TOK = {'e3': 140, 'q3': 280, 'h3': 560, 's3': 70, '5': 84, '5x2': 168, '5x3': 252}

def dur(tok):
    return TOK[tok] if tok in TOK else int(round(float(tok) * S))

def spec(bar, s, offset=0):
    """parse a token line into [(pos_units, len_units, pitch, grid)] starting at the bar start (+ offset in slots)"""
    out, t = [], BS(bar) + int(round(offset * S))
    for tok in s.split():
        p, d = tok.split(':')
        ln = dur(d)
        if p != 'r':
            gr = 'quint' if d.startswith('5') else ('trip' if (ln % S or t % S) else 'straight')
            out.append((t, ln, p, gr))
        t += ln
    return out

def sing(V, bar, s, text, offset=0, vel=111):
    V.sing(spec(bar, s, offset), text, vel=vel)

def play(tb, hand, bar, s, vel=95, offset=0, **kw):
    for p, ln, m, gr in spec(bar, s, offset):
        tb.put(p, ln, [hand(m)], vel, grid=gr, **kw)

def chord(tb, bar, slot, length, notes, vel=95, text=None, **kw):
    e = tb.put(BS(bar) + int(round(slot * S)), int(round(length * S)), notes, vel, grid='straight', **kw)
    if text: e['text'] = text
    return e

VEL = {'X': 127, 'x': 111, 'o': 95, 'g': 63, 'h': 79}
def drow(DR, bar, rows, step=S, offset=0):
    b0 = BS(bar) + int(round(offset * S))
    for gm, pat in rows.items():
        for i, ch in enumerate(pat):
            if ch in '.- ': continue
            p = b0 + i * step
            gr = 'straight' if p % S == 0 else ('quint' if p % 84 == 0 and step == 84 else 'trip')
            DR.hit(p, gm, VEL[ch], grid=gr)

def bar_len_units(bar):
    return gpcore.BARS[bar - 1]['len'] * S

def silent(tbs, t0, t1):
    """True if no (non-dead) note of the given tracks sounds anywhere in [t0, t1)"""
    for tb in tbs:
        for e in tb.ev:
            if e['start'] < t1 and e['start'] + e['length'] > t0 and any(n[2] != 'dead' for n in e['notes']):
                return False
    return True

def pitches_at(tbs, t):
    out = []
    for tb in tbs:
        for e in tb.ev:
            if e['start'] <= t < e['start'] + e['length']:
                out += [tb.tuning[s_ - 1] + f for s_, f, typ in e['notes'] if typ != 'dead']
    return out
