#!/usr/bin/env python3
"""Twelve by Hand - original storytelling heartland rock song, A Mixolydian, 120 BPM, 4/4 with a 3/4 bridge.
Composed from scratch for 2026-12-30. Standard tuning. Builds a GP5 file plus a plan JSON used by the checker."""
import bisect, json, os
import guitarpro as gp
from guitarpro.models import (Song, Track, Measure, Beat, Note, Duration, Tuplet, MeasureHeader, Marker,
                              GuitarString, MidiChannel, BeatStatus, NoteType, Lyrics, TimeSignature)

OUT = os.path.dirname(os.path.abspath(__file__))
NAME = '01_Twelve_by_Hand_storytelling-heartland-rock_A-mixolydian_4-4_3-4_standard'
TEMPO = 120
STD = [64, 59, 55, 50, 45, 40]          # high e .. low E
BASS_T = [43, 38, 33, 28]
SCALE = {9, 11, 1, 2, 4, 6, 7}          # A Mixolydian
CHORD_TONES = {'A': [9, 1, 4], 'G': [7, 11, 2], 'D': [2, 6, 9], 'Em': [4, 7, 11], 'Bm': [11, 2, 6]}
ROOT = {'A': 9, 'G': 7, 'D': 2, 'Em': 4, 'Bm': 11}
# pentatonic palette of each chord: no member is a half step from a chord tone
PAL = {'A': {9, 11, 1, 4, 6}, 'G': {7, 9, 11, 2, 4}, 'D': {2, 4, 6, 9, 11}, 'Em': {4, 7, 9, 11, 2}, 'Bm': {11, 2, 4, 6, 9}}

# ---------------- form ----------------
V = ['A', 'G', 'D', 'A', 'A', 'G', 'D', 'Em', 'A', 'G', 'D', 'A', 'Bm', 'D', 'G', 'A']
CH = ['D', 'A', 'G', 'A', 'D', 'A', 'G', 'A']
PRE = ['D', 'Em', 'G', 'A']
FORM = [('Intro', '4/4', ['A', 'G', 'D', 'A']), ('Verse 1', '4/4', V), ('Pre-Chorus 1', '4/4', PRE),
        ('Chorus 1', '4/4', CH), ('Interlude', '4/4', ['A', 'G', 'D', 'A']), ('Verse 2', '4/4', V),
        ('Pre-Chorus 2', '4/4', PRE), ('Chorus 2', '4/4', CH),
        ('Breakdown - The Clock Stops', '4/4', ['Bm', 'G', 'D', 'Em']),
        ('Bridge - Twelve Strikes', '3/4', ['A', 'A', 'G', 'G', 'D', 'D', 'Em', 'Em', 'G', 'G', 'A', 'A']),
        ('Final Chorus', '4/4', CH), ('Outro', '4/4', ['A', 'G', 'D', 'A', 'G', 'A'])]
METERS = {'4/4': (16, 4, 4, [4, 4, 4, 4]), '3/4': (12, 3, 4, [4, 4, 4])}
BARS, SEC, cursor = [], {}, 0
for name, m, chords in FORM:
    L, num, den, groups = METERS[m]
    SEC[name] = []
    for i, c in enumerate(chords):
        BARS.append(dict(start=cursor, len=L, ts=(num, den), groups=groups, marker=name if i == 0 else None,
                         chord=c, sec=name, idx=i))
        SEC[name].append(len(BARS) - 1); cursor += L
STARTS = [b['start'] for b in BARS]

def bar_of(slot): return bisect.bisect_right(STARTS, slot) - 1
def chord_at(slot): return BARS[bar_of(slot)]['chord']

# ---------------- events engine (from the skill, metre-aware) ----------------
DUR = {16: (1, False), 12: (2, True), 8: (2, False), 6: (4, True), 4: (4, False), 3: (8, True), 2: (8, False), 1: (16, False)}

def chunks(bar, s, n):
    out, G = [], bar['groups']
    while n > 0:
        acc = 0
        for gi, g in enumerate(G):
            if s < acc + g: break
            acc += g
        pos = s - acc
        if pos == 0:
            if bar['len'] == 16 and s == 0 and n >= 16: c = 16
            elif g == 4 and s % 8 == 0 and n >= 8 and gi + 1 < len(G) and G[gi + 1] == 4: c = 8
            elif n >= g: c = g
            elif n == 3: c = 3
            else: c = min(n, 2)
        elif pos % 2 == 0:
            c = 2 if n >= 2 else 1
        else:
            c = 1
        out.append(c); s += c; n -= c
    return out

def mknotes(beat, e, tied):
    for st, fr, typ in e['notes']:
        nt = Note(beat, value=fr, velocity=e['vel'], string=st,
                  type=NoteType.tie if tied else (NoteType.dead if typ == 'dead' else NoteType.normal))
        nt.effect.letRing = bool(e.get('ring')); nt.effect.palmMute = bool(e.get('palm'))
        nt.effect.staccato = bool(e.get('stacc')) and not tied
        nt.effect.accentuatedNote = bool(e.get('accent')) and not tied
        beat.notes.append(nt)

def add(voice, bar, o, n, e=None, cont=False):
    for k, c in enumerate(chunks(bar, o, n)):
        val, dot = DUR[c]
        beat = Beat(voice, duration=Duration(value=val, isDotted=dot))
        if e is None or (e.get('no_tie') and k > 0):
            beat.status = BeatStatus.rest
        else:
            beat.status = BeatStatus.normal
            mknotes(beat, e, k > 0 or cont)
            if k == 0 and not cont and e.get('text'): beat.text = e['text']
        voice.beats.append(beat)

def add_raw(voice, items):
    # items: (value, tuplet(bool), event-or-None)
    for val, trip, e in items:
        d = Duration(value=val)
        if trip: d.tuplet = Tuplet(enters=3, times=2)
        beat = Beat(voice, duration=d)
        if e is None: beat.status = BeatStatus.rest
        else:
            beat.status = BeatStatus.normal; mknotes(beat, e, False)
            if e.get('text'): beat.text = e['text']
        voice.beats.append(beat)

def render(song, track, events, raw):
    events = sorted(events, key=lambda e: e['start'])
    per = [[] for _ in BARS]
    for i, e in enumerate(events):
        if i + 1 < len(events):
            e['length'] = min(e['length'], events[i + 1]['start'] - e['start'])
        assert e['length'] > 0, (track.name, e)
        s, n, cont = e['start'], e['length'], False
        while n > 0 and s < cursor:
            b = bar_of(s)
            assert b not in raw, (track.name, 'event in raw bar', b)
            o = s - STARTS[b]; m = min(n, BARS[b]['len'] - o)
            per[b].append((o, m, e, cont)); s += m; n -= m; cont = True
            if e.get('no_tie'): break
    for b, bar in enumerate(BARS):
        meas = Measure(track, song.measureHeaders[b]); v = meas.voices[0]
        if b in raw:
            add_raw(v, raw[b])
        else:
            cur = 0
            for o, n, e, cont in per[b]:
                if o > cur: add(v, bar, cur, o - cur)
                add(v, bar, o, n, e, cont); cur = o + n
            if cur < bar['len']: add(v, bar, cur, bar['len'] - cur)
        track.measures.append(meas)

# ---------------- helpers ----------------
def place(pitch, pos, tuning=STD, maxf=17):
    best = None
    for s, base in enumerate(tuning):
        f = pitch - base
        if 0 <= f <= maxf:
            score = abs(f - (pos + 1.5))
            if best is None or score < best[0]: best = (score, s + 1, f)
    assert best, (pitch, pos)
    return best[1], best[2]

def note_ev(start, length, pitches, vel, pos, tuning=STD, **fl):
    if isinstance(pitches, int): pitches = [pitches]
    notes, used = [], set()
    for p in sorted(pitches, reverse=True):
        s, f = place(p, pos, tuning)
        if s in used:                       # force next lower string
            for s2 in range(1, len(tuning) + 1):
                if s2 not in used and 0 <= p - tuning[s2 - 1] <= 17 and s2 > max(used):
                    s, f = s2, p - tuning[s2 - 1]; break
        assert s not in used, (start, pitches)
        used.add(s); notes.append((s, f, 'normal'))
    return dict(start=start, length=length, vel=vel, notes=notes, **fl)

# ---- acoustic chord shapes (strings 6..1)
SHAPES = {'A': [None, 0, 2, 2, 2, 0], 'G': [3, 2, 0, 0, 0, 3], 'D': [None, None, 0, 2, 3, 2],
          'Em': [0, 2, 2, 0, 0, 0], 'Bm': [None, 2, 4, 4, 3, 2]}
def shape_notes(ch, which):
    sh = SHAPES[ch]
    strs = [(6 - i, f) for i, f in enumerate(sh) if f is not None]      # (string, fret) low->high
    if which == 'all': sel = strs
    elif which == 'top4': sel = strs[-4:]
    elif which == 'top3': sel = strs[-3:]
    elif which == 'low3': sel = strs[:3]
    return [(s, f, 'normal') for s, f in sel]

ACOU, LEAD, BASS, ORG, VOX, DRUM = [], [], [], [], [], []
RAW = {k: {} for k in ['acou', 'lead', 'bass', 'org', 'vox', 'drum']}

def strum(b, pat, ring=False):
    bar = BARS[b]; st = bar['start']; assert len(pat) == bar['len'], (b, pat)
    last_chord = None
    for i, c in enumerate(pat):
        if c in '-.': continue
        n = 1
        while i + n < len(pat) and pat[i + n] == '-': n += 1
        if i + n >= len(pat) and c != '.':
            # hold may continue into the next bar if it starts with '-' (handled by length)
            pass
        ch = bar['chord']
        if c == 'N': ch = BARS[b + 1]['chord']
        e = None
        if c in 'XN': e = dict(notes=shape_notes(ch, 'all'), vel=111, accent=True, stroke='down')
        elif c == 's': e = dict(notes=shape_notes(ch, 'all'), vel=111, stacc=True, accent=True)
        elif c == 'x': e = dict(notes=shape_notes(ch, 'top4'), vel=79)
        elif c == 'g': e = dict(notes=shape_notes(ch, 'top3'), vel=47)
        elif c == 'p': e = dict(notes=shape_notes(ch, 'low3'), vel=79, palm=True)
        elif c == 'm': e = dict(notes=[(s, 0, 'dead') for s in range(1, 7)], vel=79, no_tie=True)
        else: raise ValueError(c)
        if ch != last_chord and c not in 'm': e['text'] = ch; last_chord = ch
        e['start'] = st + i; e['length'] = n + (99 if c == 'N' else 0); e['ring'] = ring
        ACOU.append(e)

def strum_seq(bars, pats, ring=False):
    for k, b in enumerate(bars): strum(b, pats[k % len(pats)] if isinstance(pats, list) else pats, ring)

# ---- organ voicings (3 notes, above the acoustic's top in most chords)
ORGV = {'A': [61, 64, 69], 'G': [59, 62, 67], 'D': [62, 66, 69], 'Em': [64, 67, 71], 'Bm': [62, 66, 71]}
def organ(b, pat, vel_hi=95, vel_lo=63):
    bar = BARS[b]; st = bar['start']; assert len(pat) == bar['len'], (b, pat)
    for i, c in enumerate(pat):
        if c in '-.': continue
        n = 1
        while i + n < len(pat) and pat[i + n] == '-': n += 1
        vel = {'O': vel_hi, 'o': vel_lo, 'q': 47, 's': vel_lo}[c]
        ORG.append(note_ev(st + i, n, ORGV[bar['chord']], vel, 4, stacc=(c == 's')))

# ---- bass
BASSROOT = {'A': 33, 'G': 31, 'D': 38, 'Em': 28, 'Bm': 35}
BASS5 = {'A': 40, 'G': 38, 'D': 33, 'Em': 35, 'Bm': 30}
LOWG = {'A': 45, 'G': 43, 'D': 50, 'Em': 40, 'Bm': 47}   # lowest acoustic note per chord
def approach(b, slot):
    """note for the off-beat before the next bar's root: whole/half step from the key and the current chord's palette"""
    cur = BARS[b]['chord']; nb = b + 1 if b + 1 < len(BARS) else b
    nxt = BARS[nb]['chord']; T = BASSROOT[nxt]
    if nxt == cur or BASS5[cur] % 12 == T % 12: return BASS5[cur]
    for p in (T + 2, T - 2, T + 1, T - 1):
        if p % 12 in PAL[cur] and p % 12 in SCALE and 28 <= p <= LOWG[cur] - 5: return p
    return BASS5[cur]
def bass(b, pat, vel=95):
    """pat: list of (slot, len, role) role R=root 5=fifth A=approach O=root octave-free repeat"""
    bar = BARS[b]; st = bar['start']; ch = bar['chord']
    for s, n, r in pat:
        p = {'R': BASSROOT[ch], '5': BASS5[ch]}.get(r) if r != 'A' else approach(b, s)
        BASS.append(note_ev(st + s, n, p, vel, 3, BASS_T, accent=(r == 'R' and s == 0 and vel > 100)))

# ---- lead
def lead(b, notes, pos=10, vel=95, **fl):
    st = BARS[b]['start']
    for s, n, p in notes:
        LEAD.append(note_ev(st + s, n, p, vel, pos, **fl))

# ---- voice
SYL = []
def sing(b, rhythm, pitches, words, vel=95):
    syl = words.split()
    flat = []
    for w in syl: flat += w.split('-')
    assert len(rhythm) == len(pitches) == len(flat), (b, len(rhythm), len(pitches), len(flat), words)
    st = BARS[b]['start']
    for (s, n), p in zip(rhythm, pitches):
        VOX.append(note_ev(st + s, n, p, vel, 7))
    SYL.append(words)

# ---- drums
DR = {'k': 36, 's': 38, 't': 37, 'h': 42, 'o': 46, 'c': 49, 'r': 51, 'H': 48, 'M': 45, 'F': 41, 'g': 38}
DVEL = {'k': 111, 's': 111, 't': 79, 'h': 63, 'o': 79, 'c': 111, 'r': 79, 'H': 95, 'M': 95, 'F': 95, 'g': 31}
def drums(b, rows):
    bar = BARS[b]; st = bar['start']; hits = {}
    for row in rows:
        assert len(row) == bar['len'], (b, row)
        for i, c in enumerate(row):
            if c in '-.': continue
            hits.setdefault(i, []).append(c)
    slots = sorted(hits)
    for k, i in enumerate(slots):
        n = (slots[k + 1] if k + 1 < len(slots) else bar['len']) - i
        cs = []
        for c in hits[i]:
            if DR[c] not in [DR[x] for x in cs]: cs.append(c)
        notes = [(j + 1, DR[c], 'normal') for j, c in enumerate(cs[:6])]
        vel = max(DVEL[c] for c in cs)
        DRUM.append(dict(start=st + i, length=n, vel=vel, notes=notes, no_tie=True))

# =====================================================================
#                              COMPOSITION
# =====================================================================
# Theme (motif): dotted-eighth + sixteenth pickup into a held note, then falling chord tones.
THEME = {
    0: [(0, 3, 76), (3, 1, 78), (4, 4, 76), (8, 2, 73), (10, 2, 71), (12, 4, 69)],     # over A
    1: [(0, 3, 74), (3, 1, 76), (4, 4, 74), (8, 2, 71), (10, 2, 69), (12, 4, 67)],     # over G
    2: [(0, 3, 78), (3, 1, 76), (4, 4, 74), (8, 4, 69), (12, 4, 71)],                  # over D
    3: [(0, 6, 73), (6, 2, 71), (8, 8, 69)],                                           # over A
}

# ---------------- Intro ----------------
I = SEC['Intro']
for k, b in enumerate(I): lead(b, THEME[k], pos=10, vel=95)
strum_seq(I, ['X-----gxX---x-gx', 'X-----gxX---x-gx', 'X-----gxX---x-gx', 'X-----gxX-x-x-gx'], ring=True)
bass(I[2], [(0, 6, 'R'), (6, 2, 'R'), (8, 6, '5'), (14, 2, 'A')])
bass(I[3], [(0, 6, 'R'), (6, 2, 'R'), (8, 8, '5')])
drums(I[2], ['h-h-h-h-h-h-h-h-', 'k-------k-------'])
drums(I[3], ['h-h-h-h-h-h-h---', '----s-------s-ss', 'k-----k-k-------'])

# ---------------- Verse helpers ----------------
RA = [(2, 2), (4, 2), (6, 2), (8, 4), (12, 2), (14, 2), (16, 10)]
RB = [(6, 2), (8, 2), (10, 3), (13, 3), (16, 2), (18, 2), (20, 8)]
VMEL = [  # (rhythm, pitches) per line; lines sit on bar pairs (A,G)(D,A)(A,G)(D,Em)(A,G)(D,A)(Bm,D)(G,A)
    (RA, [61, 64, 64, 66, 64, 61, 59]),
    (RB, [66, 66, 64, 62, 61, 64, 57]),
    (RA, [64, 64, 66, 69, 66, 64, 62]),
    (RB, [69, 66, 64, 62, 64, 67, 64]),
    (RA, [61, 61, 64, 66, 64, 61, 62]),
    (RB, [62, 64, 66, 69, 66, 64, 61]),
    (RA, [59, 62, 66, 71, 69, 66, 69]),
    (RB, [67, 69, 71, 74, 73, 71, 69]),
]
V1_WORDS = ['Old To-más keeps the tow-er', 'nine-ty steps a-bove the square', 'oil and rope and rust-y keys',
            'fif-ty years of climb-ing there', 'Ev-ery year on New Year\'s Eve', 'all Al-i-can-te looks up',
            'twelve green grapes in ev-ery hand', 'cups of ca-va filled to top']
V2_WORDS = ['Five to mid-night, then he hears', 'gears that grind and then go still',
            'both hands fro-zen, fif-ty-eight', 'and a town be-low the hill', 'no-one knows the clock has died',
            'grapes held up and glass-es raised', 'Old To-más grabs the ham-mer', 'climbs up through the dust and haze']
def verse_vocals(sec, words):
    bs = SEC[sec]
    for L in range(8):
        r, p = VMEL[L]
        # VMEL slots are relative to the first bar of the pair (pair = 32 slots)
        sing(bs[2 * L], r, p, words[L])

# ---------------- Verse 1 ----------------
V1 = SEC['Verse 1']
verse_vocals('Verse 1', V1_WORDS)
for k, b in enumerate(V1):
    strum(b, ['X--gx--gX--gx-g-', 'X--gx-gxX-.-x-gx'][(k // 2) % 2] if k % 4 != 3 else 'X--gx--gX---x-gx')
    if k % 4 == 3: bass(b, [(0, 8, 'R'), (8, 4, '5'), (12, 2, '5'), (14, 2, 'A')])
    else: bass(b, [(0, 6, 'R'), (6, 2, 'R'), (8, 6, '5'), (14, 2, 'A')])
    kick = ['k-----k-k-------', 'k-----k-k-----k-', 'k-----k-k-------', 'k-----k-k-----k-'][k % 4]
    hat = 'h-h-h-h-h-h-h-h-' if k < 8 else 'h-h-h-h-h-h-hhhh'
    if k % 4 == 2: hat = hat[:14] + 'o-'
    stick = '----t-------t---'
    rows = [hat, stick, kick]
    if k % 4 == 3:
        rows = [hat[:12] + '....', '----t-------' + ('ssgs' if k == 15 else 'HHMF'), kick]
    if k == 0: rows[0] = 'c' + rows[0][1:]
    drums(b, rows)
    if k >= 8: organ(b, 'o-----o---------' if k % 2 == 0 else 'o-------o-----q-', vel_lo=63)

# ---------------- Pre-chorus (3-against-4 polymeter, stop-time bar) ----------------
PRE_LINES = {
    'Pre-Chorus 1': ['and the whole pla-za holds its breath', 'just one old man and one last chance'],
    'Pre-Chorus 2': ['the long-est min-ute of the year', 'his hands are shak-ing, mid-night\'s near'],
}
PRE_R1 = [(0, 3), (3, 3), (6, 3), (9, 3), (12, 4), (16, 3), (19, 3), (22, 10)]
def pre_section(sec, second):
    bs = SEC[sec]
    sing(bs[0], PRE_R1, [69, 69, 66, 64, 62, 64, 67, 71], PRE_LINES[sec][0])
    sing(bs[2], PRE_R1, [71, 71, 69, 67, 64, 69, 71, 73], PRE_LINES[sec][1])
    st0 = BARS[bs[0]]['start']
    acc = set(range(0, 48, 3))            # every 3 sixteenths across 3 bars = 16 accents, realigns after 48
    for k in range(3):
        b = bs[k]
        pat = ''.join('X' if (16 * k + i) in acc else ('g' if (16 * k + i) % 3 == 1 else 'x' if second else '-')
                      for i in range(16))
        strum(b, pat)
        # bass on the accents: chord root, three sixteenths each (tied over the barline where it falls)
        bar = BARS[b]
        for i in range(16):
            if (16 * k + i) in acc:
                BASS.append(note_ev(bar['start'] + i, 3, BASSROOT[bar['chord']], 95, 3, BASS_T))
        organ(b, ''.join('s' if (16 * k + i) in acc else '.' for i in range(16)) if not second else
              ''.join('O' if (16 * k + i) in acc else '-' for i in range(16)), vel_lo=63)
        kick = ''.join('k' if (16 * k + i) in acc else '-' for i in range(16))
        hat = 'h---h---h---h---' if not second else 'h-h-h-h-h-h-h-h-'
        drums(b, [hat, '------------s---' if k < 2 else '----s-------s---', kick])
    b = bs[3]
    strum(b, 's.....s.........')
    BASS.append(note_ev(BARS[b]['start'], 2, BASSROOT['A'], 111, 3, BASS_T, stacc=True))
    BASS.append(note_ev(BARS[b]['start'] + 6, 2, BASSROOT['A'], 111, 3, BASS_T, stacc=True))
    organ(b, 's.....s.........', vel_lo=95)
    drums(b, ['c.....c.........', 'k.....k.........', '.............sss' if not second else '............gsss'])
pre_section('Pre-Chorus 1', False)

# ---------------- Chorus ----------------
CH_WORDS = {
    'Chorus 1': ['Twelve by hand, twelve by hand', 'let the bronze ring out the old year',
                 'Twelve by hand, twelve by hand', 'one grape for ev-ery bell you hear'],
    'Chorus 2': ['Twelve by hand, twelve by hand', 'let the bronze ring out the old year',
                 'Twelve by hand, twelve by hand', 'one grape for ev-ery bell you hear'],
    'Final Chorus': ['Twelve by hand, twelve by hand', 'let the bronze ring in the new year',
                     'Twelve by hand, twelve by hand', 'Old To-más, the whole pla-za cheers'],
}
HOOK_R = [(0, 3), (3, 1), (4, 4), (8, 2), (10, 2), (12, 12)]
ANS_R = [(4, 2), (6, 2), (8, 2), (10, 2), (12, 4), (16, 2), (18, 2), (20, 8)]
def chorus(sec, level):
    bs = SEC[sec]
    W = CH_WORDS[sec]
    sing(bs[0], HOOK_R, [69, 71, 69, 66, 62, 64], W[0])
    sing(bs[2], ANS_R, [74, 74, 71, 69, 71, 69, 66, 64], W[1])
    sing(bs[4], HOOK_R, [69, 71, 69, 66, 62, 69], W[2])
    sing(bs[6], ANS_R, [67, 69, 71, 74, 71, 73, 71, 69], W[3])
    for k, b in enumerate(bs):
        antic = k in (1, 5)
        if level == 0: pat = 'X-xgx-XgX-xgx-Xg'
        elif level == 1: pat = 'X-xgm-xgX-xgm-Xg'
        else: pat = 'X-gxm-xgX-gxm-Xg' if k % 2 == 0 else 'X-gxm-xgXgxgm-xg'
        if antic: pat = pat[:15] + 'N'
        if k in (2, 6): pat = '-' + pat[1:]
        if k == 7 and level == 2: pat = 'X-gxm-xgX-X-X-X-'
        strum(b, pat)
        # bass: pumping eighths, approach on the last eighth
        pumps = [(0, 2, 'R'), (2, 2, 'R'), (4, 2, 'R'), (6, 2, 'R'), (8, 2, '5'), (10, 2, '5'), (12, 2, 'R'), (14, 2, 'A')]
        if level == 2 and k % 2 == 1:
            pumps = [(0, 3, 'R'), (3, 3, 'R'), (6, 2, 'R'), (8, 2, '5'), (10, 2, '5'), (12, 2, 'R'), (14, 2, 'A')]
        bass(b, pumps, vel=111 if k % 4 == 0 else 95)
        # organ
        if level == 2: organ(b, 'O-----o-O-----o-' if not antic else 'O-----o-O-----.' + '.')
        else: organ(b, '..s...s...s...s.' if not antic else '..s...s...s.....')
        # drums
        if level == 0:
            hat = 'h-h-h-h-h-h-h-o-'; snare = '----s-------s---'; kick = 'k-------k-k-----'
        elif level == 1:
            hat = 'r-r-r-r-r-r-r-r-'; snare = '----s--g----s--g'; kick = 'k-------k-k---k-'
        else:
            hat = 'r-rrr-rrr-rrr-r-'; snare = '----s--g----s-gg'; kick = 'k-----k-k-k---k-'
        if k == 3: kick = 'k-----k-k-k-----'
        if k in (0, 4) or (level == 2 and k % 2 == 0): hat = 'c' + hat[1:]
        rows = [hat, snare, kick]
        if k == 7:
            rows = [hat[:8] + '........', '----s---' + ('sgss' if level == 0 else 'HHMM') + ('sFsF' if level == 0 else 'FFss'), kick[:8] + 'k-------']
        drums(b, rows)
    # lead answers (theme head) after the hooks, from Chorus 2 on
    if level >= 1:
        for hb in (bs[1], bs[5]):
            lead(hb, [(8, 3, 76), (11, 1, 78), (12, 3, 76)], pos=10, vel=95)
        lead(bs[7], [(12, 2, 73), (14, 2, 76)], pos=10, vel=95)
    if level == 2:
        lead(bs[3], [(13, 1, 76), (14, 2, 78)], pos=10, vel=79)
chorus('Chorus 1', 0)

# ---------------- Interlude: theme an octave lower over palm-muted chugs ----------------
IL = SEC['Interlude']
THEME_LOW = {0: [(0, 3, 64), (3, 1, 66), (4, 4, 64), (8, 2, 61), (10, 2, 59), (12, 4, 57)],
             1: [(0, 3, 62), (3, 1, 64), (4, 4, 62), (8, 2, 59), (10, 2, 57), (12, 4, 55)],
             2: [(0, 3, 66), (3, 1, 69), (4, 4, 66), (8, 4, 62), (12, 4, 64)],
             3: [(0, 2, 61), (2, 2, 64), (4, 2, 66), (6, 2, 69), (8, 8, 73)]}
for k, b in enumerate(IL):
    lead(b, THEME_LOW[k], pos=4, vel=95)
    strum(b, ['p-p-p-pXp-p-p-X-', 'p-p-p-pXp-p-pXp-', 'p-p-p-pXp-p-p-X-', 'p-p-p-pXX-x-x-X-'][k])
    bass(b, [(0, 6, 'R'), (6, 2, 'R'), (8, 2, '5'), (10, 2, '5'), (12, 2, 'R'), (14, 2, 'A')])
    organ(b, 'q---------------' if k < 3 else 'q-------o-------')
    drums(b, [['F-F-F-F-F-F-F-F-', 'F-F-F-F-F-F-FFF-', 'F-F-F-F-F-F-F-F-', 'F-F-F-F-....HHMM'][k],
              '------------s---' if k < 3 else '------------....', 'k-------k-------' if k != 1 else 'k-----k-k-------'])

# ---------------- Verse 2 (busier sixteenths, organ, lead answers) ----------------
V2 = SEC['Verse 2']
verse_vocals('Verse 2', V2_WORDS)
FILL = {'A': [78, 76, 73], 'G': [76, 74, 71], 'Em': [74, 71, 67], 'D': [71, 69, 66]}
for k, b in enumerate(V2):
    strum(b, ['X-gxx-gxX-gxx-gx', 'Xgx-xgxgX-x-xgxg'][k % 2] if k % 4 != 3 else 'X-gxx-gxX-gxX---')
    if k % 4 == 3: bass(b, [(0, 3, 'R'), (3, 3, 'R'), (6, 2, 'R'), (8, 4, '5'), (12, 4, 'R')])
    else: bass(b, [(0, 3, 'R'), (3, 3, 'R'), (6, 2, 'R'), (8, 4, '5'), (12, 2, '5'), (14, 2, 'A')])
    organ(b, ['q-----o-q-------', 'q-------q-----o-'][k % 2] if k < 12 else 'o-----o-o-----o-')
    if k % 2 == 1:
        ch = BARS[b]['chord']; f = FILL[ch]
        lead(b, [(12, 1, f[0]), (13, 1, f[1]), (14, 2, f[2])], pos=9, vel=79)
    kick = ['k-----k-k-------', 'k-----k-k-k-----', 'k-----k-k-----k-', 'k-----k-k-k-----'][k % 4]
    hat = ['h-h-h-h-h-h-hhhh', 'h-h-h-h-h-hhh-h-'][(k // 4) % 2]
    snare = '----s-------s---' if k % 4 != 1 else '----s------gs---'
    rows = [hat, snare, kick]
    if k % 4 == 3: rows = [hat[:12] + '....', '----s-------' + ['sMMF', 'HMsF', 'sHMF', 'ssss'][k // 4], kick]
    if k == 0: rows[0] = 'c' + rows[0][1:]
    drums(b, rows)

pre_section('Pre-Chorus 2', True)
chorus('Chorus 2', 1)

# ---------------- Breakdown: the clock stops (slow triplets) ----------------
BD = SEC['Breakdown - The Clock Stops']
HT = 'half-note triplets'
for k, b in enumerate(BD):
    ch = BARS[b]['chord']
    # acoustic and organ: three half-note triplets per 4/4 bar (3:4 against the quarter pulse)
    RAW['acou'][b] = [(2, True, dict(notes=shape_notes(ch, 'all' if i == 0 else 'top4'), vel=95 if i == 0 else 79,
                                    ring=True, text=ch if i == 0 else None)) for i in range(3)]
    RAW['org'][b] = [(2, True, note_ev(0, 1, ORGV[ch], 63, 4)) for i in range(3)]
    bass(b, [(0, 12, 'R'), (12, 4, '5')], vel=79)
    drums(b, ['h---h---h---h---', '--------s-------', 'k-------' + ('--------' if k < 3 else 'F-F-F-F-')])
lead(BD[0], [(0, 16, 78)], pos=12, vel=79)
lead(BD[1], [(0, 16, 74)], pos=12, vel=79)
# lead: quarter-note triplets (3:2) in bars 3-4
QT3 = [69, 71, 74, 78, 76, 74]
QT4 = [76, 74, 71, 67, 69, 71]
RAW['lead'][BD[2]] = [(4, True, note_ev(0, 1, p, 95, 10)) for p in QT3]
RAW['lead'][BD[3]] = [(4, True, note_ev(0, 1, p, 95, 10)) for p in QT4]

# ---------------- Bridge: twelve strikes (3/4) ----------------
BR = SEC['Bridge - Twelve Strikes']
COUNT = ['u-no', 'dos', 'tres', 'cua-tro', 'cin-co', 'seis', 'sie-te', 'o-cho', 'nue-ve', 'diez', 'on-ce', 'do-ce']
CPITCH = [[61, 64], [64], [62], [62, 64], [69, 64], [66], [67, 64], [67, 71], [71, 69], [71], [73, 71], [73, 69]]
bell_vel = [63, 63, 79, 79, 79, 95, 95, 95, 111, 111, 127, 127]
for k, b in enumerate(BR):
    ch = BARS[b]['chord']
    LEAD.append(dict(start=BARS[b]['start'], length=12, vel=bell_vel[k], ring=True, accent=k >= 8,
                     notes=[(1, 12, 'normal'), (2, 10, 'normal')], text='bell %d' % (k + 1)))
    rh = [(4, 4), (8, 4)] if len(CPITCH[k]) == 2 else [(4, 8)]
    sing(b, rh, CPITCH[k], COUNT[k])
    if k < 4:
        bass(b, [(0, 12, 'R')], vel=79)
        organ(b, 'o-----------', vel_lo=63)
    elif k < 8:
        strum(b, 'X-----x-g-x-')
        bass(b, [(0, 8, 'R'), (8, 4, '5')], vel=95)
        organ(b, 'o-----------', vel_lo=63)
        drums(b, [['h-h-h-h-h-h-', 'h-h-h-h-h-h-', 'h-h-h-h-h-o-', 'h-h-h-hhh-h-'][k - 4], '----t---t---' if k != 7 else '----t---tttt', ['k-----------', 'k-------k---', 'k-----------', 'k-----k-----'][k - 4]])
    else:
        strum(b, 'X-gxX-gxX-gx' if k < 11 else 'ggggxxxxXXXX')
        bass(b, [(0, 4, 'R'), (4, 4, '5'), (8, 4, 'R' if k < 11 else 'A')], vel=111)
        organ(b, 'O---o---o---')
        if k < 11: drums(b, [('c' if k == 8 else 'h') + '-h-h-h-h-h-', '----s---s---', 'k-----k-----'])
        else: drums(b, ['h-h-h-h-....', '----s---gsss', 'k-----k-----'])

# ---------------- Final chorus ----------------
chorus('Final Chorus', 2)

# ---------------- Outro ----------------
O = SEC['Outro']
OTHEME = {0: THEME[0], 1: THEME[1], 2: THEME[2],
          3: [(0, 6, 73), (6, 2, 76), (8, 8, 78)],
          4: [(0, 4, 76), (4, 4, 74), (8, 8, 71)]}
for k, b in enumerate(O):
    if k < 5: lead(b, OTHEME[k], pos=10, vel=[95, 95, 79, 79, 63][k])
    else: LEAD.append(dict(start=BARS[b]['start'], length=16, vel=79, ring=True,
                           notes=[(1, 9, 'normal'), (2, 10, 'normal')]))
    if k < 5:
        strum(b, ['X-------x---g---', 'X-------x---g---', 'X-------x-g-x---', 'X-----g-x-------', 'X-------x-------'][k])
        bass(b, [(0, 8, 'R'), (8, 6, '5'), (14, 2, 'A')], vel=79)
        organ(b, 'o---------------', vel_lo=47)
        drums(b, [['r---r---r---r---', 'r---r---r---r---', 'r---r---r---r-r-', 'r---r---r---r---', 'r---r---....FFF-'][k],
                  '--------t-------', 'k-------k-------' if k != 2 else 'k-----k-k-------'])
    else:
        strum(b, 'X---------------', ring=True)
        bass(b, [(0, 16, 'R')], vel=79)
        organ(b, 'o---------------', vel_lo=47)
        drums(b, ['c---------------', 'k---------------'])

# =====================================================================
#                              WRITE FILE
# =====================================================================
song = Song()
song.title = 'Twelve by Hand'
song.artist = 'Music Producer for Mario Lucki'
song.album = 'Daily songs 2026-12-30'
song.tempo = TEMPO
song.measureHeaders = []
tick = 960
for i, bar in enumerate(BARS):
    h = MeasureHeader(number=i + 1, start=tick)
    h.timeSignature = TimeSignature()
    h.timeSignature.numerator = bar['ts'][0]
    h.timeSignature.denominator = Duration(value=bar['ts'][1])
    try: h.keySignature = gp.KeySignature.DMajor
    except Exception: pass
    if bar['marker']: h.marker = Marker(title=bar['marker'])
    song.measureHeaders.append(h); tick += bar['len'] * 240
song.tracks = []
TRACKS = [('Acoustic Rhythm Guitar', 25, STD, ACOU, 'acou'), ('Lead Guitar (overdrive)', 29, STD, LEAD, 'lead'),
          ('Bass', 34, BASS_T, BASS, 'bass'), ('Drawbar Organ', 16, STD, ORG, 'org'),
          ('Voice - Tomas story', 53, STD, VOX, 'vox')]
ch = 0
for n, (name, inst, tun, evs, key) in enumerate(TRACKS):
    t = Track(song, number=n + 1, name=name, isPercussionTrack=False)
    t.strings = [GuitarString(i + 1, p) for i, p in enumerate(tun)]
    t.channel = MidiChannel(channel=ch, effectChannel=ch + 1, instrument=inst); ch += 2
    t.measures = []
    render(song, t, evs, RAW[key])
    song.tracks.append(t)
dt = Track(song, number=6, name='Drums', isPercussionTrack=True)
dt.strings = [GuitarString(i + 1, 0) for i in range(6)]
dt.channel = MidiChannel(channel=9, effectChannel=9, instrument=0)
dt.measures = []
render(song, dt, DRUM, RAW['drum'])
song.tracks.append(dt)

lyr = Lyrics(trackChoice=5)
lyr.lines[0].startingMeasure = 1
lyr.lines[0].lyrics = ' '.join(SYL)
song.lyrics = lyr

path = os.path.join(OUT, NAME + '.gp5')
gp.write(song, path)
plan = dict(name=NAME, tempo=TEMPO, scale=sorted(SCALE), chords=[b['chord'] for b in BARS],
            bars=[dict(start=b['start'], len=b['len'], ts=b['ts'], sec=b['sec'], marker=b['marker']) for b in BARS],
            chord_tones=CHORD_TONES, root=ROOT, lowg=LOWG, syllables=sum(len(w.replace('-', ' ').split()) for w in SYL),
            lyrics=' '.join(SYL))
json.dump(plan, open(os.path.join(OUT, NAME + '_plan.json'), 'w'), indent=1)
print('wrote', path, 'bars', len(BARS), 'slots', cursor)
