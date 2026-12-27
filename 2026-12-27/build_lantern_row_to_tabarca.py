#!/usr/bin/env python3
"""Lantern Row to Tabarca - cinematic folk-rock storytelling song.
Written from scratch on 2026-12-27. Key B Aeolian, acoustic in DADGAD, 6/8 + 3/4 + 12/8 + 4/4 at a constant eighth note."""
import bisect, os, sys
import guitarpro as gp
from guitarpro.models import (Song, Track, Measure, MeasureHeader, Beat, Note, Duration, BeatStatus,
                              NoteType, GuitarString, MidiChannel, TimeSignature, Marker, Lyrics)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '01_Lantern_Row_to_Tabarca_cinematic-folk-rock_B-aeolian_6-8_12-8_DADGAD.gp5')
TEMPO = 112
SCALE = {11, 1, 2, 4, 6, 7, 9}                       # B C# D E F# G A
SAFE = {'Bm': {11, 2, 4, 6, 9}, 'D': {2, 4, 6, 9, 11}, 'G': {7, 9, 11, 2, 4}, 'Em': {4, 7, 9, 11, 2},
        'A': {9, 11, 1, 4, 6}, 'F#m': {6, 9, 11, 1, 4}}          # chord-safe pentatonics: no semitone pairs
ROOTP = {'Bm': 35, 'G': 31, 'D': 38, 'A': 33, 'Em': 28, 'F#m': 30}
FIFTHP = {'Bm': 30, 'G': 38, 'D': 33, 'A': 28, 'Em': 35, 'F#m': 37}
BASS_MAX = {'Bm': 42, 'G': 38, 'D': 40, 'A': 40, 'Em': 35, 'F#m': 37}   # a 4th under the acoustic's lowest note

NN = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11}
def P(name):
    return NN[name[:-1]] + 12 * (int(name[-1]) + 1)

# ---------------- form ----------------
METERS = {'6/8': (12, 6, 8, [6, 6]), '3/4': (12, 3, 4, [4, 4, 4]),
          '12/8': (24, 12, 8, [6, 6, 6, 6]), '4/4': (16, 4, 4, [4, 4, 4, 4])}
BARS, CH, cursor = [], [], 0
def section(name, meter, chords):
    global cursor
    L, num, den, groups = METERS[meter]
    starts = []
    for i, c in enumerate(chords):
        BARS.append(dict(start=cursor, len=L, ts=(num, den), groups=groups, meter=meter, marker=name if i == 0 else None))
        cs = c if isinstance(c, list) else [c]
        w = L // len(cs)
        for k, cn in enumerate(cs):
            CH.append((cursor + k * w, cursor + (k + 1) * w, cn))
        starts.append(cursor); cursor += L
    return starts

CHORUS = [['D', 'A'], ['Bm', 'G'], ['D', 'A'], ['Em', 'F#m'], ['D', 'A'], ['Bm', 'G'], ['Em', 'A'], ['Bm']]
INTRO = section('Intro', '6/8', ['Bm', 'Bm', 'G', 'D', 'Bm', 'G', 'D', 'A'])
V1 = section('Verse 1', '6/8', ['Bm', 'Bm', 'G', 'D', 'Em', 'G', 'A', 'A', 'Bm', 'Bm', 'G', 'D', 'Em', 'F#m', 'G', 'A'])
P1 = section('Pre-Chorus 1 (3/4 hemiola)', '3/4', ['G', 'A', 'Em', 'F#m'])
C1 = section('Chorus 1', '12/8', CHORUS)
V2 = section('Verse 2', '6/8', ['Bm', 'Bm', 'G', 'D', 'Em', 'G', 'A', 'A', 'Em', 'F#m', 'G', 'A'])
P2 = section('Pre-Chorus 2 (3/4 hemiola)', '3/4', ['G', 'A', 'Em', 'F#m'])
C2 = section('Chorus 2', '12/8', CHORUS)
BR = section('Bridge: The Storm (4/4, 5:4 polymeter)', '4/4', ['Bm'] * 5 + ['G', 'A', 'Em', 'F#m', 'F#m'])
CL = section('Climax Chorus', '12/8', CHORUS[:7] + [['G', 'A']])
OU = section('Outro', '6/8', ['Bm', 'G', 'D', 'A', 'Bm', 'Em', 'G', 'Bm'])
CH_STARTS = [c[0] for c in CH]
def chord_at(s):
    return CH[bisect.bisect_right(CH_STARTS, s) - 1]
def bar_of(s):
    return BARS[bisect.bisect_right([b['start'] for b in BARS], s) - 1]

# ---------------- events ----------------
TR = {}
def ev(track, start, length, notes, vel=79, pitched=True, **fl):
    """notes: list of (string, fret, kind[, vel]); kind 'n' or 'dead'."""
    if pitched:
        c0, c1, cn = chord_at(start)
        length = min(length, c1 - start)                 # nothing rings across a chord change
        for st, fr, kind, *_ in notes:
            if kind != 'dead':
                pc = (TUN[track][st - 1] + fr) % 12
                assert pc in SAFE[cn], (track, start, cn, st, fr)
    TR.setdefault(track, []).append(dict(start=start, length=length, notes=notes, vel=vel, **fl))

STD = [64, 59, 55, 50, 45, 40]
TUN = {'ac': [62, 57, 55, 50, 45, 38],                     # DADGAD
       'lead': STD, 'piano': STD, 'voice': STD, 'bass': [43, 38, 33, 28], 'dr': [0] * 6}

def place(track, pitch, prev=[None]):
    tun = TUN[track]
    opts = [(st + 1, pitch - t) for st, t in enumerate(tun) if 0 <= pitch - t <= (24 if track == 'piano' else 20)]
    assert opts, (track, pitch)
    ref = LASTFRET.get(track, 5)
    if track == 'bass':
        opts = [min(opts, key=lambda o: (o[1], -o[0]))]
    elif track == 'lead' and any(4 <= o[1] <= 17 for o in opts):
        opts = [o for o in opts if 4 <= o[1] <= 17]
    st, fr = min(opts, key=lambda o: (abs(o[1] - ref), o[0]))
    LASTFRET[track] = fr
    return st, fr
LASTFRET = {'lead': 9, 'voice': 5, 'piano': 8, 'bass': 2}

def line(track, start, spec, vel=79, **fl):
    """spec 'F#4:2 r:2 ...' -> single notes; returns list of note starts"""
    s, out = start, []
    for tok in spec.split():
        n, l = tok.split(':'); l = int(l)
        if n != 'r':
            st, fr = place(track, P(n) if not n.isdigit() else int(n))
            ev(track, s, l, [(st, fr, 'n')], vel=vel, **fl); out.append((s, l))
        s += l
    return out

def chordnotes(track, start, length, pitches, vel=79, **fl):
    used, notes = set(), []
    for p in sorted(pitches, reverse=True):
        for st, t in enumerate(TUN[track]):
            if st + 1 not in used and 0 <= p - t <= (24 if track == 'piano' else 20):
                used.add(st + 1); notes.append((st + 1, p - t, 'n')); break
        else:
            raise AssertionError((track, p))
    ev(track, start, length, notes, vel=vel, **fl)

# ---------------- acoustic (DADGAD) ----------------
VOIC = {'Bm': {5: 2, 4: 4, 3: 4, 2: 0, 1: 0}, 'G': {6: 5, 5: 2, 4: 0, 3: 0, 2: 0, 1: 0},
        'D': {5: 0, 4: 0, 3: 2, 2: 0, 1: 4}, 'A': {5: 0, 4: 2, 3: 2, 2: 4, 1: 2},
        'Em': {6: 2, 5: 2, 4: 2, 3: 0, 2: 2, 1: 0}, 'F#m': {6: 4, 5: 4, 4: 4, 3: 2, 2: 4, 1: 2}}
def vstrings(cn):
    return sorted(VOIC[cn], reverse=True)                 # low string first

STRUM_VEL = {'X': 111, 'x': 79, 'g': 47, 'p': 79, 'm': 63}
def strum(start, pat, ramp=False):
    hits = [i for i, ch in enumerate(pat) if ch not in '-.']
    for n, i in enumerate(hits):
        j = i + 1
        while j < len(pat) and pat[j] == '-': j += 1
        ch = pat[i]; s = start + i
        cn = chord_at(s)[2]; strs = vstrings(cn)
        if ch == 'X': use = strs
        elif ch == 'x': use = strs[-4:]
        elif ch == 'g': use = strs[-3:]
        elif ch == 'p': use = strs[:3]
        else: use = strs
        kind = 'dead' if ch == 'm' else 'n'
        vel = STRUM_VEL[ch]
        if ramp: vel = [47, 63, 79, 95, 111, 127][min(5, n * 6 // len(hits))]
        ev('ac', s, j - i, [(st, VOIC[cn][st] if kind == 'n' else 0, kind) for st in use], vel=vel,
           palm=(ch == 'p'), stacc=(ch == 'm'), accent=(ch == 'X'), text=None)

def arp(start, pat):
    hits = [i for i, ch in enumerate(pat) if ch not in '-.']
    for i in hits:
        j = i + 1
        while j < len(pat) and pat[j] == '-': j += 1
        s = start + i; cn = chord_at(s)[2]; strs = vstrings(cn)
        st = strs[min(int(pat[i]), len(strs) - 1)]
        vel = 95 if i == 0 else (47 if (j - i) == 1 else 63)
        ev('ac', s, j - i, [(st, VOIC[cn][st], 'n')], vel=vel, ring=True)

ARP1, ARP2, ARP3 = '0-2-3-4-3-2-', '0-234-3-2-1-', '0-3-4-1-3-4-'
ARP_END = '0-1-2-3-4---'
for i, s in enumerate(INTRO):
    arp(s, ARP_END if i in (3, 7) else ARP1 if i % 2 == 0 else ARP2)
for i, s in enumerate(V1):
    arp(s, (ARP1 if i % 2 == 0 else ARP2) if i < 8 else (ARP3 if i % 2 == 0 else ARP2))
for i, s in enumerate(P1):
    strum(s, 'X---x---x---' if i < 3 else 'X---x---xgxg')
H1, H2, H3, H4 = 'X-g-xgX-x-g-', 'X-x-g-X-gxx-', 'X-gxx-m-x-gx', 'X-g-x-X-xgxg'
def chorus_ac(starts, a, b):
    for i, s in enumerate(starts):
        if i == 3: strum(s, a + 'X-----------')
        elif i == 7: strum(s, 'X-----------x-----g-x-g-')
        else: strum(s, (a + b) if i % 2 == 0 else (b + a))
chorus_ac(C1, H1, H2)
for i, s in enumerate(V2):
    strum(s, ['X-g-x-m-x-gx', 'x-g-X-m-gxg-', 'X-gxx-m-x-g-', 'x-g-x-m-Xgx-'][i % 4])
for i, s in enumerate(P2):
    strum(s, 'X---x-g-x---' if i < 3 else 'X-g-x-g-xgxg')
chorus_ac(C2, H3, H4)
strum(BR[0], 'X---------------')
for i, s in enumerate(BR[1:5]):
    strum(s, ['x---------------', 'g---------------', 'x---------------', 'X-----------g---'][i])
BR_PM = ['p-pppp-pX-ppp-X-', 'pp-pp-ppX---p-pp', 'p-ppp-p-X-pppppp', 'pp-pX-ppp-p-X-x-']
for i, s in enumerate(BR[5:9]):
    strum(s, BR_PM[i])
strum(BR[9], 'pppppppppppppppp', ramp=True)
for i, s in enumerate(CL):
    if i in (0, 4): strum(s, 'X-------X-------X-------')          # 3 even hits across 4 pulses (3:4)
    elif i == 3: strum(s, H4 + 'X-----------')
    elif i == 7: strum(s, H3 + 'X-g-x-X-g-X-')
    else: strum(s, (H4 + H3) if i % 2 else (H1 + H4))
for i, s in enumerate(OU):
    if i == 7: strum(s, 'X-----------')
    else: arp(s, [ARP1, ARP2, ARP1, ARP_END, ARP3, ARP2, ARP3][i])

# ---------------- bass ----------------
def approach(s):
    cur = chord_at(s)[2]; nxt_start = chord_at(s)[1]
    nxt = chord_at(nxt_start)[2] if nxt_start < cursor else 'Bm'
    t = ROOTP[nxt]
    for c in (t - 1, t + 1, t - 2, t + 2):
        if c % 12 in SCALE and c % 12 in SAFE[cur] and c <= BASS_MAX[cur] and c >= 28 and c != ROOTP[cur]:
            return c
    return FIFTHP[cur]
def bassline(start, spec, vel=95):
    s = start
    for tok in spec.split():
        n, l = tok.split(':'); l = int(l)
        if n != 'r':
            cn = chord_at(s)[2]
            p = ROOTP[cn] if n == 'R' else FIFTHP[cn] if n == 'F' else approach(s) if n == 'A' else P(n)
            st, fr = place('bass', p)
            v = vel if n in 'RF' else 63
            ev('bass', s, l, [(st, fr, 'n')], vel=v)
        s += l

BI, BV, BV2 = 'R:6 F:6', 'R:6 R:4 A:2', 'R:4 R:2 F:4 A:2'
for i, s in enumerate(INTRO[2:]):
    bassline(s, BV if i == 4 else BI, vel=79)
for i, s in enumerate(V1):
    bassline(s, (BI if i % 2 == 0 else BV) if i < 8 else (BV2 if i % 2 == 0 else BV))
for i, s in enumerate(P1 + P2):
    bassline(s, 'R:6 R:4 A:2' if i % 4 == 3 else 'R:6 F:6')     # dotted quarters under quarter-note strums = 3:2
for i, s in enumerate(C1):
    if i == 3: bassline(s, 'R:6 F:4 A:2 R:12')
    elif i == 7: bassline(s, 'R:6 F:6 R:10 A:2')
    else: bassline(s, 'R:6 F:4 A:2 R:6 F:4 A:2')
for i, s in enumerate(V2):
    bassline(s, 'R:2 R:2 F:2 R:4 A:2' if i % 2 else 'R:6 F:4 R:2')
for i, s in enumerate(C2):
    if i == 7: bassline(s, 'R:2 R:2 R:2 F:2 F:2 R:2 R:6 F:4 A:2')
    else: bassline(s, 'R:2 R:2 R:2 F:2 F:2 A:2 R:2 R:2 R:2 F:2 F:2 A:2')
for k in range(4):                                         # 5-beat bass phrase x4 over five 4/4 bars (5:4 polymeter)
    bassline(BR[0] + 20 * k, 'B1:8 F#1:4 B1:4 F#1:4', vel=111 if k == 0 else 95)
for s in BR[5:9]:
    bassline(s, 'R:3 R:1 R:2 F:2 R:4 R:2 A:2')
bassline(BR[9], 'R:2 R:2 R:2 R:2 F:2 F:2 R:2 A:2', vel=111)
for i, s in enumerate(CL):
    if i in (0, 4): bassline(s, 'R:8 R:4 R:4 R:8', vel=111)
    elif i == 7: bassline(s, 'R:2 R:2 F:2 F:2 R:2 A:2 R:2 R:2 F:2 F:2 R:2 A:2')
    else: bassline(s, 'R:2 R:2 F:2 F:2 R:2 A:2 R:2 R:2 F:2 F:2 R:2 A:2')
for i, s in enumerate(OU):
    bassline(s, 'R:12' if i == 7 else BV if i in (3, 6) else BI, vel=79)

# ---------------- lead guitar: the Lantern motif ----------------
MOTIF = ['B4:2 D5:2 F#5:2 A5:6', 'A5:2 G5:2 E5:2 D5:6', 'A5:2 F#5:2 E5:2 D5:4 E5:2', 'E5:2 C#5:2 B4:2 A4:6']
for k in range(4):
    line('lead', INTRO[4 + k], MOTIF[k], vel=79)
line('lead', C1[3] + 12, 'A5:2 F#5:2 E5:2 C#5:6', vel=95)
line('lead', C1[7], 'B4:2 D5:2 F#5:2 A5:6 F#5:4 E5:4 D5:4', vel=95)
for s, spec in zip(C2, ['F#5:12 E5:12', 'D5:12 B4:12', 'D5:12 C#5:12', 'B4:12 C#5:2 E5:2 F#5:2 A5:6',
                         'F#5:12 E5:12', 'D5:12 B4:12', 'E5:12 C#5:12', 'F#5:2 A5:2 B5:2 A5:6 F#5:6 D5:6']):
    line('lead', s, spec, vel=63 if '12' in spec.split()[0] else 95)
line('lead', BR[9], 'F#4:2 A4:2 B4:2 C#5:2 E5:2 F#5:2 A5:2 B5:2', vel=111)
for s, spec in zip(CL, ['A5:12 E5:12', 'F#5:12 G5:12', 'A5:12 A5:12', 'G5:12 A5:2 B5:2 A5:2 F#5:6',
                         'F#5:6 A5:6 E5:12', 'D5:12 D5:12', 'B4:12 C#5:12', 'A5:2 G5:2 E5:2 D5:6 E5:2 C#5:2 B4:2 A4:6']):
    line('lead', s, spec, vel=95)
OUT_MOTIF = ['B4:2 D5:2 F#5:2 A5:6', 'A5:2 G5:2 E5:2 D5:6', 'A5:2 F#5:2 E5:2 D5:6', 'C#5:6 B4:2 A4:4']
for k in range(4):
    line('lead', OU[k], OUT_MOTIF[k], vel=63)
line('lead', OU[7], 'B4:12', vel=47, ring=True)

# ---------------- piano ----------------
PV = {'Bm': [62, 66, 71], 'G': [62, 67, 71], 'D': [62, 66, 69], 'A': [61, 64, 69], 'Em': [64, 67, 71], 'F#m': [61, 66, 69]}
def pstab(start, pat, octave=0):
    hits = [i for i, ch in enumerate(pat) if ch not in '-.']
    for i in hits:
        j = i + 1
        while j < len(pat) and pat[j] == '-': j += 1
        cn = chord_at(start + i)[2]
        chordnotes('piano', start + i, j - i, [p + octave for p in PV[cn]], vel={'X': 95, 'x': 63, 'g': 47}[pat[i]])
def ripple(start, length, octave=0, rot=0):
    for o in range(0, length, 2):
        cn = chord_at(start + o)[2]; v = PV[cn] + [PV[cn][0] + 12]
        p = v[[0, 1, 2, 3, 2, 1][(o // 2 + rot) % 6]] + octave
        st, fr = place('piano', p)
        ev('piano', start + o, 2, [(st, fr, 'n')], vel=63 if o % 6 == 0 else 47)
for s in P1:
    pstab(s, 'X---x---x---')
for i, s in enumerate(C1):
    if i == 3: pstab(s, 'X-----x---g-X-----------')
    elif i == 7: pstab(s, 'X-----x-----X-----x---g-')
    else: pstab(s, 'X-----x---g-X-----x---g-')
ANS = {1: 'F#5:2 E5:2 D5:2', 3: 'A5:2 F#5:2 E5:2', 5: 'G5:2 E5:2 D5:2', 7: 'E5:2 C#5:2 B4:2',
       9: 'F#5:2 E5:2 C#5:2', 11: 'E5:2 F#5:2 A5:2'}
for i, s in enumerate(V2):
    if i in ANS: line('piano', s + 6, ANS[i], vel=63)
    else:
        cn = chord_at(s)[2]; chordnotes('piano', s, 6, PV[cn][1:], vel=47)
for s in P2:
    ripple(s, 12)
for i, s in enumerate(C2):
    if i == 3: ripple(s, 12); pstab(s + 12, 'X-----------')
    else: ripple(s, 24, 0, 0 if i % 2 == 0 else 3)
for b in range(5):                                         # 4-beat figure against the bass's 5-beat phrase
    line('piano', BR[b], 'B4:4 D5:4 F#5:4 A5:4', vel=79 if b == 0 else 63)
for s in BR[5:9]:
    pstab(s, 'X-------x-------', 12)
for i, s in enumerate(CL):
    if i in (0, 4): pstab(s, 'X-------X---X---X-------', 12)
    elif i == 7: pstab(s, 'X-----x-----X-----x-x-x-', 12)
    else: pstab(s, 'X-----x---g-X-----x---g-', 12)
line('piano', OU[5] + 6, 'G5:2 E5:2 D5:2', vel=47)
line('piano', OU[6], 'B5:2 A5:2 G5:2', vel=47)
chordnotes('piano', OU[7], 12, [62, 66, 71, 74], vel=63, ring=True)

DUR = {24: (1, True), 16: (1, False), 12: (2, True), 8: (2, False), 6: (4, True), 4: (4, False),
       3: (8, True), 2: (8, False), 1: (16, False)}
def chunks(bar, s, n):
    out, G, L = [], bar['groups'], bar['len']
    while n > 0:
        acc = 0
        for gi, g in enumerate(G):
            if s < acc + g: break
            acc += g
        pos = s - acc
        if s == 0 and n >= L: c = L
        elif pos == 0 and L == 24 and s % 12 == 0 and n >= 12: c = 12
        elif pos == 0 and g == 4 and s % 8 == 0 and n >= 8 and gi + 1 < len(G): c = 8
        elif pos == 0 and n >= g: c = g
        elif pos == 0 and n >= 4: c = 4
        elif pos == 0 and n == 3: c = 3
        elif pos == 0: c = min(n, 2)
        elif pos % 2 == 0: c = 4 if (n >= 4 and g - pos >= 4) else min(n, 2)
        else: c = 1
        out.append(c); s += c; n -= c
    return out

# ---------------- voice ----------------
SUNG, LYR = [], []
def sing(start, bars, words):
    syl = words.replace('-', ' ').split()
    s, notes = start, []
    for b, spec in enumerate(bars):
        bs = start + sum(BARS_LEN(start, k) for k in range(b))
        s = bs
        for tok in spec.split():
            n, l = tok.split(':'); l = int(l)
            if n != 'r':
                bar = bar_of(s); off = s - bar['start']
                assert len(chunks(bar, off, l)) == 1, ('vocal note would tie', s, tok)
                notes.append((s, l, n))
            s += l
    assert len(notes) == len(syl), (words, len(notes), len(syl))
    for s, l, n in notes:
        st, fr = place('voice', P(n)); ev('voice', s, l, [(st, fr, 'n')], vel=95)
    LYR.append(words)
def BARS_LEN(start, k):
    i = [b['start'] for b in BARS].index(start)
    return BARS[i + k]['len']

sing(V1[0], ['r:2 B3:2 B3:2 D4:2 E4:2 F#4:2', 'E4:2 D4:4 B3:6', 'r:2 B3:2 B3:2 D4:2 E4:2 G4:2', 'F#4:6 D4:6'],
     'Win-ter wind on San-ta Po-la, fa-ther\'s boat is still at sea,')
sing(V1[4], ['r:2 E4:2 E4:2 G4:2 A4:2 G4:2', 'E4:2 D4:2 E4:2 B3:6', 'r:2 C#4:2 E4:2 F#4:4 E4:2', 'C#4:4 B3:2 A3:6'],
     'out on Ta-bar-ca the tow-er\'s dark, no light burn-ing on the lee.')
sing(V1[8], ['r:2 F#4:2 F#4:2 A4:2 F#4:2 E4:2', 'D4:2 E4:2 F#4:2 E4:6', 'r:2 D4:2 D4:2 E4:2 G4:2 E4:2', 'r:4 E4:2 D4:6'],
     'Lu-ci-a takes the oil and lan-tern, pulls the old skiff from the sand,')
sing(V1[12], ['r:2 B3:2 D4:2 E4:2 G4:2 E4:2', 'F#4:2 E4:4 C#4:6', 'r:2 B3:2 D4:2 E4:2 D4:2 B3:2', 'C#4:6 A3:6'],
     'rows a-gainst the black-ened wa-ter, prays the tide will un-der-stand.')
sing(P1[0], ['D4:4 E4:4 G4:4', 'F#4:4 E4:4 C#4:4', 'B3:4 D4:4 E4:4', 'C#4:4 E4:4 F#4:4'],
     'Strike the match, cup the flame, call the wind by its name.')
CHM = ['F#4:6 F#4:6 E4:6 E4:6', 'F#4:4 E4:2 D4:4 E4:2 D4:6 B3:6', 'r:2 A4:2 A4:2 B4:6 A4:4 F#4:2 E4:4 C#4:2',
       'E4:12 r:12', 'F#4:6 F#4:6 E4:6 C#4:6', 'r:2 D4:2 E4:2 F#4:4 E4:2 D4:12', 'r:2 B3:2 D4:2 E4:4 G4:2 E4:6 C#4:2 B3:4']
sing(C1[0], CHM, 'Burn on, burn on, lan-tern of Ta-bar-ca, throw your gold on the rest-less sea; '
                 'burn on, burn on, till the morn-ing comes, bring my fa-ther home to me.')
sing(V2[0], ['r:4 B3:2 D4:2 F#4:2 F#4:2', 'A4:2 F#4:2 E4:2 D4:6', 'r:2 G4:2 E4:2 D4:2 E4:4', 'F#4:2 E4:4 D4:6'],
     'Oars of ash and rope-worn fin-gers, spray like nee-dles in her eyes,')
sing(V2[4], ['r:2 G4:2 G4:2 A4:2 B4:2 A4:2', 'G4:2 E4:4 D4:6', 'r:2 E4:2 E4:2 F#4:2 E4:2 C#4:2', 'B3:6 A3:6'],
     'half the night be-tween two har-bours, one small flame be-neath the skies.')
sing(V2[8], ['r:2 B3:2 B3:2 D4:2 E4:2 D4:2', 'E4:2 F#4:4 E4:6', 'r:2 D4:2 E4:2 G4:2 A4:2 G4:2', 'r:4 E4:2 A4:6'],
     'Reach the jet-ty, climb the stair-case, hun-dred steps in-to the cold.')
sing(P2[0], ['D4:4 G4:4 B4:4', 'A4:4 F#4:4 E4:4', 'G4:4 E4:4 D4:4', 'E4:4 F#4:4 A4:4'],
     'Turn the brass, wind the clock, let it burn on the rock.')
sing(C2[0], CHM, 'Burn on, burn on, lan-tern of Ta-bar-ca, write his name on the an-gry sea; '
                 'burn on, burn on, till the morn-ing comes, bring my fa-ther home to me.')
sing(BR[5], ['r:4 D4:4 E4:4 G4:4', 'E4:8 r:8', 'r:4 G4:4 E4:4 D4:4', 'C#4:2 E4:2 F#4:4 A4:8'],
     'Now the lamp turns, sweep-ing white a-cross the night.')
sing(CL[0], CHM[:6] + ['r:2 B3:2 D4:2 E4:4 G4:2 A4:6 F#4:2 E4:4'],
     'Burn on, burn on, lan-tern of Ta-bar-ca, far-off mast on the sil-ver sea; '
     'burn on, burn on, now the morn-ing comes, fa-ther\'s sail comes home to me.')
sing(OU[4], ['r:2 F#4:2 E4:2 D4:2 E4:4', 'D4:6 B3:6', 'r:6 E4:2 D4:4'], 'Lan-tern of Ta-bar-ca, burn on.')

# ---------------- drums ----------------
DR = {'k': (6, 36), 's': (5, 38), 'S': (5, 37), 'h': (4, 42), 'o': (4, 46), 'c': (1, 49), 'r': (2, 51),
      'b': (2, 53), 't': (3, 48), 'u': (3, 45), 'f': (3, 41)}
DV = {'X': 127, 'x': 95, 'g': 47}
def dbar(start, rows, L):
    hits = {}
    for key, pat in rows.items():
        st, num = DR[key]
        for i, ch in enumerate(pat):
            if ch in DV:
                lst = hits.setdefault(i, [])
                lst[:] = [h for h in lst if h[0] != st]
                lst.append((st, num, 'n', DV[ch]))
    pos = sorted(hits)
    for n, i in enumerate(pos):
        nxt = pos[n + 1] if n + 1 < len(pos) else L
        ev('dr', start + i, nxt - i, hits[i], vel=95, pitched=False, no_tie=True)
def blank(L, idxs, ch='x'):
    return ''.join(ch if i in idxs else '.' for i in range(L))

K68 = ['X.....x.....', 'X.........x.', 'X.....x...x.', 'X...x.x.....']
H68 = ['x.x.x.x.x.x.', 'x.g.x.x.g.x.', 'x.x.g.x.x.g.', 'xgx.x.x.xgx.']
G68 = ['............', '...........g', '...g........', '..........g.']
for i, s in enumerate(INTRO[4:]):
    dbar(s, {'h': 'x.....x.....' if i < 2 else 'x...x.x...x.', 'S': blank(12, [6]) if i >= 2 else '', 'k': 'x...........'}, 12)
def verse_drums(starts, snare, cym, off):
    for i, s in enumerate(starts):
        rows = {'k': K68[(i + off) % 4], cym: H68[(i // 2 + i + off) % 4], 's': G68[(i * 3 + off) % 4]}
        rows[snare] = blank(12, [6], 'x')
        if i % 4 == 3:
            rows['k'] = rows['k'][:8] + '....'; rows[cym] = rows[cym][:8] + '....'
            rows['t'] = blank(12, [8, 9] if i % 8 == 3 else [8]); rows['u'] = blank(12, [10] if i % 8 == 3 else [9, 10])
            rows['f'] = blank(12, [11])
        dbar(s, rows, 12)
verse_drums(V1[:8], 'S', 'h', 0)
verse_drums(V1[8:], 's', 'h', 1)
verse_drums(V2, 's', 'r', 2)
def pre_drums(starts, var):
    for i, s in enumerate(starts):
        rows = {'k': 'X...x...x...', 'h': '..x...x...x.' if var == 0 else 'x.x.x.x.x.x.'}
        if i == 0: rows['c'] = 'X...........'
        if i < 3: rows['s'] = '........x...' if var == 0 else '....x...x..g'
        else: rows['s'] = 'x...x...gxxX' if var == 0 else 'x...g.x.xxxX'
        if var == 1 and i < 3: rows['u'] = '..x.......x.'
        dbar(s, rows, 12)
pre_drums(P1, 0); pre_drums(P2, 1)
KC = ['X.........x.X.........x.', 'X...x.....x.X.........x.', 'X.........x.X...x...x...', 'X.....x...x.X.......x...']
def chorus_drums(starts, cym, off):
    for i, s in enumerate(starts):
        rows = {'k': KC[(i + off) % 4], cym: 'x.x.x.' * 4, 's': blank(24, [6, 18])}
        if i in (0, 4): rows['c'] = 'X' + '.' * 23
        if i % 2 == 1 and cym == 'h': rows['o'] = blank(24, [22])
        if (i + off) % 3 == 1: rows['s'] = rows['s'][:21] + 'g..'
        if i == 3:
            rows['k'] = rows['k'][:18] + '......'; rows[cym] = rows[cym][:18] + '......'
            rows['t'] = blank(24, [18, 19]); rows['u'] = blank(24, [20, 21]); rows['f'] = blank(24, [22, 23])
        if i == 7:
            rows['k'] = rows['k'][:12] + 'x.....x.....'; rows[cym] = rows[cym][:12] + '.' * 12
            rows['s'] = blank(24, [6, 12, 14, 16, 18, 19, 20, 21, 22, 23])
        dbar(s, rows, 24)
chorus_drums(C1, 'h', 0); chorus_drums(C2, 'r', 1)
PH = [0, 20, 40, 60]
for b, s in enumerate(BR[:5]):
    rows = {'b': 'x...x...x...x...', 'k': blank(16, [p - 16 * b for p in PH if 16 * b <= p < 16 * b + 16], 'X')}
    if b >= 3: rows['S'] = blank(16, [4, 12], 'g')
    dbar(s, rows, 16)
K44 = ['X..x....X...x...', 'X..x....X.x.....', 'X..x..x.X...x...', 'X.....x.X..x..x.']
G44 = ['..g........g....', '......g......g..', '.g.......g......', '..g...g....g....']
for i, s in enumerate(BR[5:9]):
    sn = list(G44[i]); sn[4] = 'X'; sn[12] = 'X'
    dbar(s, {'k': K44[i], 's': ''.join(sn), 'h': 'xgxg' * 4 if i % 2 == 0 else 'x.x.' * 4}, 16)
dbar(BR[9], {'s': 'gggggxxxxxxXXXXX', 'k': 'x...x...x...x...', 'u': blank(16, [14]), 'f': blank(16, [15])}, 16)
for i, s in enumerate(CL):
    if i in (0, 4):
        rows = {'k': blank(24, [0, 8, 16], 'X'), 'c': blank(24, [0, 8, 16], 'X'), 's': blank(24, [12, 20], 'g'),
                'h': blank(24, [4, 12, 20])}
    else:
        rows = {'k': ['X.x.......x.X.x.......x.', 'X.........x.X.x...x.....', 'X.x.......x.X.....x.x...'][i % 3],
                'r': 'x.x.x.' * 4, 's': blank(24, [6, 18], 'X'), 'c': blank(24, [12]) if i % 2 == 0 else ''}
        if i == 3: rows['s'] = blank(24, [6, 18, 20, 21, 22, 23], 'x')
        if i == 7: rows['t'] = blank(24, [12, 13]); rows['u'] = blank(24, [14, 15, 16]); rows['f'] = blank(24, [17, 20, 22]); rows['r'] = rows['r'][:12] + '.' * 12; rows['s'] = blank(24, [6, 18, 19, 21, 23])
    dbar(s, rows, 24)
for i, s in enumerate(OU):
    if i < 4: dbar(s, {'k': K68[i], 'h': H68[(i + 1) % 4], 'S': blank(12, [6])}, 12)
    elif i < 7: dbar(s, {'h': ['x.....x.....', 'x.....x...g.', 'x...........'][i - 4], 'k': 'x...........' if i < 6 else ''}, 12)
    else: dbar(s, {'k': 'X...........', 'c': 'X...........'}, 12)

# ---------------- render ----------------
def add(voice, bar, o, n, e=None, cont=False):
    for k, c in enumerate(chunks(bar, o, n)):
        val, dot = DUR[c]
        beat = Beat(voice, duration=Duration(value=val, isDotted=dot))
        if e is None or (e.get('no_tie') and k > 0):
            beat.status = BeatStatus.rest
        else:
            beat.status = BeatStatus.normal
            tied = k > 0 or cont
            if e.get('text') and not tied: beat.text = e['text']
            for st, fr, kind, *v in e['notes']:
                nt = Note(beat, value=fr, velocity=(v[0] if v else e['vel']), string=st,
                          type=NoteType.tie if tied else (NoteType.dead if kind == 'dead' else NoteType.normal))
                nt.effect.letRing = bool(e.get('ring')); nt.effect.palmMute = bool(e.get('palm'))
                nt.effect.staccato = bool(e.get('stacc')) and not tied
                nt.effect.accentuatedNote = bool(e.get('accent')) and not tied
                beat.notes.append(nt)
        voice.beats.append(beat)

song = Song(); song.title = 'Lantern Row to Tabarca'; song.artist = 'Mario Lucki'; song.tempo = TEMPO
song.words = 'Original lyrics, 2026-12-27'; song.measureHeaders = []; song.tracks = []
for i, b in enumerate(BARS):
    h = MeasureHeader(number=i + 1, start=960 + b['start'] * 240)
    h.timeSignature = TimeSignature(); h.timeSignature.numerator = b['ts'][0]
    h.timeSignature.denominator = Duration(value=b['ts'][1])
    if b['marker']: h.marker = Marker(title=b['marker'])
    song.measureHeaders.append(h)

def chord_names(track):
    if track != 'ac': return
    seen = set()
    for e in sorted(TR['ac'], key=lambda e: e['start']):
        c = chord_at(e['start'])
        if c[0] not in seen and e['notes'][0][2] != 'dead':
            seen.add(c[0]); e['text'] = c[2]

TRACKS = [('ac', 'Acoustic Guitar (DADGAD)', 25, False), ('lead', 'Lead Guitar (Overdrive)', 29, False),
          ('piano', 'Piano', 0, False), ('bass', 'Fingered Bass', 33, False), ('voice', 'Voice (lyrics)', 53, False),
          ('dr', 'Drums', 0, True)]
starts = [b['start'] for b in BARS]
for n, (key, name, inst, perc) in enumerate(TRACKS):
    chord_names(key)
    t = Track(song, number=n + 1, name=name, isPercussionTrack=perc)
    t.strings = [GuitarString(i + 1, p) for i, p in enumerate(TUN[key])]
    ch = 9 if perc else (n if n < 9 else n + 1)
    t.channel = MidiChannel(channel=ch, effectChannel=ch, instrument=inst)
    t.measures = []
    events = sorted(TR[key], key=lambda e: e['start'])
    per = [[] for _ in BARS]
    for i, e in enumerate(events):
        if i + 1 < len(events):
            e['length'] = min(e['length'], events[i + 1]['start'] - e['start'])
        assert e['length'] > 0, (key, e)
        s, ln, cont = e['start'], e['length'], False
        while ln > 0 and s < cursor:
            b = bisect.bisect_right(starts, s) - 1
            o = s - starts[b]; m = min(ln, BARS[b]['len'] - o)
            per[b].append((o, m, e, cont)); s += m; ln -= m; cont = True
            if e.get('no_tie'): break
    for b, bar in enumerate(BARS):
        meas = Measure(t, song.measureHeaders[b]); v = meas.voices[0]; cur = 0
        for o, m, e, cont in per[b]:
            if o > cur: add(v, bar, cur, o - cur)
            add(v, bar, o, m, e, cont); cur = o + m
        if cur < bar['len']: add(v, bar, cur, bar['len'] - cur)
        t.measures.append(meas)
    song.tracks.append(t)

lyr = Lyrics(trackChoice=5)
lyr.lines[0].startingMeasure = 1
lyr.lines[0].lyrics = ' '.join(LYR)
song.lyrics = lyr
gp.write(song, OUT)
print('wrote', OUT, 'bars', len(BARS), 'quarters', cursor / 4, 'seconds %.1f' % (cursor / 4 * 60 / TEMPO))
