"""Shared composition helpers for the 2026-12-05 songs (on top of gpcore.py).
Follows the Guitar Tab Composer skill: slot grid, pattern strings, events -> beats.
Mario's steering: bass doubles the guitar on strong attacks and fills the guitar's rests."""
import json, bisect
import gpcore
from gpcore import *
from theory import chord_pcs, chord_root_fifth, parse_chord

NAMES = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'D#': 3, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'Gb': 6,
         'G': 7, 'G#': 8, 'Ab': 8, 'A': 9, 'A#': 10, 'Bb': 10, 'B': 11, 'Cb': 11}

def N(s):
    """'Ab3' -> midi 56."""
    i = 2 if len(s) > 2 and s[1] in '#b' else 1
    return NAMES[s[:i]] + 12 * (int(s[i:]) + 1)

H = {}            # bar (1-based) -> [(slot, chord)]
def bs(bar): return gpcore.BARS[bar - 1]['start']
def blen(bar): return gpcore.BARS[bar - 1]['len']
def nbars(): return len(gpcore.BARS)

def setH(b0, lst):
    for i, c in enumerate(lst):
        H[b0 + i] = c if isinstance(c, list) else [(0, c)]

def chord_at(bar, slot):
    cur = None
    for s_, c in H[bar]:
        if s_ <= slot: cur = c
    return cur if cur is not None else H[bar][0][1]

def chord_at_abs(slot):
    starts = [b['start'] for b in gpcore.BARS]
    b = bisect.bisect_right(starts, slot) - 1
    return chord_at(b + 1, slot - starts[b])

def bar_of_abs(slot):
    starts = [b['start'] for b in gpcore.BARS]
    return bisect.bisect_right(starts, slot)

VEL = {'X': ACC, 'x': MED, 'g': GHO, 'p': MED, 'k': GHO, 'P': ACC}

def strum(tb, bar, pat, voic, ring=False, label=True, labelled=None, top=3, low=3, **kw):
    """Pattern per slot: X accent full chord, x medium full chord, g ghost (top strings only),
    p palm-muted low strings, P accented palm-muted low strings, k percussive dead strum (staccato),
    '-' hold, '.' rest. Chord comes from the harmony map H (so early/syncopated changes follow H)."""
    s0 = bs(bar); L = len(pat); out = []
    for i, ch in enumerate(pat):
        if ch in '-.': continue
        j = i + 1
        while j < L and pat[j] == '-': j += 1
        c = chord_at_abs(s0 + i)
        notes = tb.shape(voic[c])
        if ch == 'g': notes = sorted(notes)[:top]
        if ch in 'pP': notes = sorted(notes)[-low:]
        if ch == 'k': notes = [(st, fr, 'dead') for st, fr, _ in sorted(notes)[:4]]
        extra = dict(kw)
        bi = bar_of_abs(s0 + i); oi = s0 + i - bs(bi)
        if label and (i == 0 or any(s_ == oi for s_, _ in H[bi])):
            extra['text'] = c
        out.append(tb.put(s0 + i, j - i, notes, VEL[ch], palm=ch in 'pP', ring=ring and ch not in 'pPk',
                          stacc=ch == 'k', accent=ch in 'XP', **extra))
    return out

def place(tb, m, lo=0, hi=17, prefer=None, string=None):
    if string is not None:
        return (string, m - tb.tuning[string - 1], 'normal')
    s, f = tb.pitch(m, lo, hi, prefer)
    return (s, f, 'normal')

def place_chord(tb, ms, lo=0, hi=17):
    """distinct strings for a chord: highest pitch on the highest usable string, then downwards."""
    best = None
    def rec(i, used, acc):
        nonlocal best
        if i == len(ms):
            span = max(f for _, f, _ in acc) - min(f for _, f, _ in acc)
            if best is None or span < best[0]: best = (span, list(acc))
            return
        for st, t in enumerate(tb.tuning):
            f = ms[i] - t
            if (st + 1) not in used and lo <= f <= hi:
                acc.append((st + 1, f, 'normal')); used.add(st + 1)
                rec(i + 1, used, acc)
                acc.pop(); used.discard(st + 1)
    rec(0, set(), [])
    if best is None: raise ValueError(f'cannot voice {ms}')
    return best[1]

def line(tb, bar, seq, vel=MED, lo=0, hi=17, prefer=None, **kw):
    """seq: (off, len, pitch) where pitch is midi int, note name 'Ab3', (string, fret) tuple,
    or a list of those (double stop / power chord). Optional 4th item: dict of extra flags."""
    s0 = bs(bar); out = []
    for item in seq:
        off, ln, p = item[:3]
        fl = dict(kw); fl.update(item[3] if len(item) > 3 else {})
        v = fl.pop('vel', vel)
        ps = p if isinstance(p, list) else [p]
        notes = []
        if len(ps) > 1 and not any(isinstance(q, tuple) for q in ps):
            notes = place_chord(tb, [N(q) if isinstance(q, str) else q for q in ps], lo, hi)
        else:
          for q in ps:
            if isinstance(q, tuple): notes.append((q[0], q[1], 'normal'))
            else: notes.append(place(tb, N(q) if isinstance(q, str) else q, lo, hi, prefer, fl.pop('string', None)))
        assert len(set(n[0] for n in notes)) == len(notes), ('two notes on one string', notes)
        out.append(tb.put(s0 + off, ln, notes, v, **fl))
    return out

def drum(tb, bar, rows, vel=None):
    """rows: dict gm -> pattern string (X loud, x medium, g ghost, '.' none)."""
    drums_pattern(tb, bs(bar), list(rows.items()), vel)

K, SN, SS, HH, HO, PH, CR, RD, T1, T2, T3, CB, SP = 36, 38, 37, 42, 46, 44, 49, 51, 48, 45, 41, 53, 55

def tb_notes(tb, a, b):
    return sorted([e for e in tb.ev if a <= e['start'] < b], key=lambda e: e['start'])

def nearest(pc, lo, hi, near):
    cands = [m for m in range(lo, hi + 1) if m % 12 == pc]
    return min(cands, key=lambda m: (abs(m - near), m))

def bass_follow(ba, gtrs, bars, scale, lo, hi, strong=MED, src='harm', fill_every=4, home=None,
                fill_mode='auto', vel_double=ACC, vel_fill=MED, skip_bars=(), root_map=None, alt5=(), beat=4, min_gap=2, push_only=False):
    """Bass doubles every guitar attack with velocity >= strong (root from harmony, or the guitar's
    lowest note when src='gtr'), and puts short fills only where no guitar note is sounding
    (rest gaps >= 2 slots): octave/5th pops, or a scale-step approach into the next chord on the
    last eighth before a change.  Returns stats dict."""
    stats = dict(doubles=0, fills=0)
    near = home if home is not None else (lo + hi) // 2
    for bar in bars:
        if bar in skip_bars: continue
        a, L = bs(bar), blen(bar); b = a + L
        evs = []
        for g in gtrs:
            evs += [e for e in g.ev if a <= e['start'] < b and any(n[2] != 'dead' for n in e['notes'])]
        evs.sort(key=lambda e: e['start'])
        # sounding mask
        snd = [False] * L
        for g in gtrs:
            for e in g.ev:
                if e['start'] < b and e['start'] + e['length'] > a and any(n[2] != 'dead' for n in e['notes']):
                    for t in range(max(a, e['start']), min(b, e['start'] + e['length'])):
                        snd[t - a] = True
        strong_slots = set(e['start'] - a for e in evs if e['vel'] >= strong)
        hits = {}
        for e in evs:
            if e['vel'] < strong: continue
            off = e['start'] - a
            if off in hits: continue
            if src == 'gtr':
                lowm = e.get('_low')
                pc = lowm % 12 if lowm is not None else chord_root_fifth(chord_at(bar, off))[0]
            else:
                cc = chord_at(bar, off)
                pc = chord_root_fifth(cc)[0]
                if root_map and cc in root_map: pc = root_map[cc]
                if off in alt5: pc = chord_root_fifth(cc)[1]
            m = nearest(pc, lo, hi, home if home is not None else near)
            hits[off] = ('d', m)
        # gaps
        t = 0
        while t < L:
            if snd[t]: t += 1; continue
            g0 = t
            while t < L and not snd[t]: t += 1
            gl = t - g0
            if gl < min_gap: continue
            if push_only:
                if t != L and t not in strong_slots: continue
                offs_ = [t - 1]
            else:
                offs_ = range(g0, t, fill_every)
            for k, off in enumerate(offs_):
                if t - off < 2 and k > 0: break
                if off in hits: continue
                c = chord_at(bar, off)
                r, f5 = chord_root_fifth(c)
                if root_map and c in root_map: r = root_map[c]
                # next chord (after the gap)
                nxt_slot = a + t
                nc = chord_at_abs(nxt_slot) if nxt_slot < gpcore.cursor else c
                onbeat = off % beat == 0
                last_eighth = (t - off) <= 2 and k > 0
                prev = [hits[o][1] for o in sorted(hits) if o < off]
                pm = prev[-1] if prev else nearest(r, lo, hi, near)
                if nc != c and not onbeat and (t - off) <= 2:
                    nr = chord_root_fifth(nc)[0]
                    target = nearest(nr, lo, hi, pm)
                    cand = [x for x in (target - 1, target + 1, target - 2, target + 2) if x % 12 in scale and lo <= x <= hi]
                    m = cand[0] if cand else nearest(f5, lo, hi, pm)
                else:
                    choice = (k + bar) % 2
                    if fill_mode == 'fifth' or (fill_mode == 'auto' and choice == 1):
                        m = nearest(f5, lo, hi, pm + 3)
                    else:
                        m = nearest(r, lo, hi, pm + 12) if pm + 12 <= hi else nearest(r, lo, hi, pm)
                hits[off] = ('f', m)
        offs = sorted(hits)
        for i, off in enumerate(offs):
            kind, m = hits[off]
            end = offs[i + 1] if i + 1 < len(offs) else L
            if kind == 'f':
                end = min(end, off + 2)
                ba.put(a + off, end - off, [place_near(ba, m, POS)], vel_fill)
                stats['fills'] += 1
            else:
                # doubled note lasts as long as the guitar attack it doubles (min with next bass event)
                ge = [e for e in evs if e['start'] - a == off]
                gl_ = max(e['length'] for e in ge) if ge else 2
                end = min(end, off + max(1, gl_))
                ba.put(a + off, end - off, [place_near(ba, m, POS)], vel_double)
                stats['doubles'] += 1
                near = m
    return stats

POS = {}
def place_near(tb, m, pos, maxf=12):
    """choose the string/fret for m closest to the previous fret (keeps the bass in one hand position)."""
    last = pos.get(id(tb))
    cands = [(i + 1, m - t) for i, t in enumerate(tb.tuning) if 0 <= m - t <= maxf]
    if not cands: raise ValueError(f'cannot place {m}')
    if last is None: c = max(cands, key=lambda c: c[0])
    else: c = min(cands, key=lambda c: (abs(c[1] - last) if c[1] else 2, -c[0]))
    pos[id(tb)] = c[1] if c[1] else last
    return (c[0], c[1], 'normal')

def ba_midi(tb, n):
    return tb.tuning[n[0] - 1] + n[1]

def mark_low(tb):
    """store lowest sounding midi on each event (for src='gtr' bass doubling)."""
    for e in tb.ev:
        ms = [tb.tuning[n[0] - 1] + n[1] for n in e['notes'] if n[2] != 'dead']
        e['_low'] = min(ms) if ms else None

def bar_chords_cfg():
    out = []
    for b in range(1, nbars() + 1):
        row = []
        for s_, c in H[b]:
            r, f = chord_root_fifth(c)
            row.append([s_, r, f, chord_pcs(c)])
        out.append(row)
    return out

def finish(out_path, title, tempo, tracks, lyrics=None, cfg=None):
    """tracks: list of (name, tuning, program, channel, TrackBuilder, percussion)."""
    song = new_song(title, tempo, artist='Composed for Mario Lucki')
    for name, tun, prog, ch, tb, perc in tracks:
        t = add_track(name, tun, prog, ch, percussion=perc)
        for e in tb.ev: e.pop('_low', None)
        render(t, tb.ev)
    if lyrics:
        attach_lyrics(lyrics[0], lyrics[1])
    gp.write(gpcore.song, out_path)
    secs = gpcore.dur_seconds(tempo)
    print('wrote', out_path, 'bars', nbars(), 'dur %d:%04.1f' % (secs // 60, secs % 60))
    if cfg is not None:
        cfg['bar_chords'] = bar_chords_cfg()
        json.dump(cfg, open(out_path.replace('.gp5', '_cfg.json'), 'w'))
