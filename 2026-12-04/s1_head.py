"""Song 1 (2026-12-04): 'Iron Lantern' - thrash/modern metal in E Phrygian, drop C, 170 BPM, 4/4."""
import sys, json
sys.path.insert(0, '/workspace/songs/2026-12-04')
import gpcore
from gpcore import *

TEMPO = 170
# E Phrygian: E F G A B C D
SCALE = [4, 5, 7, 9, 11, 0, 2]
P = lambda name, oct_: ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B'].index(name) + 12 * (oct_ + 1)

# ---------------- form ----------------
reset()
S = {}
def sec(name, n):
    S[name] = section(name, n) + 1
    return S[name]
def sec7(name, n):
    S[name] = bars(name, ['7/8'] * n)[0] + 1
sec('Intro', 6)
sec('Riff A (theme)', 8)
sec('Verse 1', 16)
sec('Chorus 1', 8)
sec('Riff A (return)', 4)
sec('Verse 2', 16)
sec('Chorus 2', 8)
sec('Solo (theme in lead)', 16)
sec7('Breakdown 7/8', 12)
sec('Chorus 3', 16)
sec('Outro: Riff A', 8)
sec('Outro: final hit', 2)
BAR_START = {i + 1: b["start"] for i, b in enumerate(gpcore.BARS)}
def bs(bar): return BAR_START[bar]
import gpcore
NBARS = len(gpcore.BARS)

# ---------------- harmony per bar ----------------
# chords: E5 (E B), F5 (F C), G5, C5, D5, B5
CH = {
    'E5': (4, 11, [4, 11]), 'F5': (5, 0, [5, 0]), 'G5': (7, 2, [7, 2]),
    'C5': (0, 7, [0, 7]), 'D5': (2, 9, [2, 9]), 'B5': (11, 6, [11, 6]),
    'E': (4, 11, [4, 7, 11]), 'Am': (9, 4, [9, 0, 4]), 'F': (5, 0, [5, 9, 0]),
    'C': (0, 7, [0, 4, 7]), 'G': (7, 2, [7, 11, 2]), 'D': (2, 9, [2, 6, 9]), 'B': (11, 6, [11, 3, 6]),
    'Bb5': (10, 5, [10, 5]),
}
bar_chord_names = {}
def setc(b0, names):
    for i, n in enumerate(names):
        bar_chord_names[b0 + i] = n
V16 = ['E5', 'F5'] * 3 + ['G5', 'F5']
setc(1, ['E5'] * 6)
setc(7, ['E5', 'E5', 'F5', 'E5'] * 2)
setc(15, V16 * 2)
setc(31, ['C5', 'D5', 'E5', 'E5', 'C5', 'D5', 'F5', 'E5'])
setc(39, ['E5', 'E5', 'F5', 'E5'])
setc(43, V16 * 2)
setc(59, ['C5', 'D5', 'E5', 'E5', 'C5', 'D5', 'F5', 'E5'])
setc(67, (['E5', 'E5', 'F5', 'E5'] * 2) + ['C5', 'D5', 'E5', 'E5', 'C5', 'D5', 'F5', 'E5'])
setc(83, ['E5', 'F5'] * 6)
setc(95, ['C5', 'D5', 'E5', 'E5'] * 4)
setc(111, ['E5', 'E5', 'F5', 'E5'] * 2)
setc(119, ['E5', 'E5'])
assert len(bar_chord_names) == NBARS, (len(bar_chord_names), NBARS)

# ---------------- tunings ----------------
GTR = [62, 57, 53, 48, 43, 36]      # drop C
BASS = [43, 38, 33, 24]            # drop C bass, 4-string
def gtr_low(pc, octave_midi_base=36):
    """root on low string 6 (C2=36) for pc; returns fret"""
    return (pc - 0) % 12
def gtr_5(pc):
    return (pc - 7) % 12   # string 5 = G2 (43)
def gtr_4(pc):
    return (pc - 0) % 12   # string 4 = C3 (48)

# ---------------- guitar rhythm ----------------
rg = TrackBuilder(GTR, 'Rhythm Guitar')
lg = TrackBuilder(GTR, 'Lead Guitar')
ba = TrackBuilder(BASS, 'Bass')
dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(GTR, 'Voice (sung)')
sy = TrackBuilder(GTR, 'Synth doubling voice')

def _fr(open_midi, pc):
    return (pc - open_midi) % 12
def power(ch):
    """root + 5th + octave, each computed on its own string (drop C: s6=C2, s5=G2, s4=C3), so no out-of-key 5ths."""
    r, f5, _ = CH[ch]
    return ['x', 'x', 'x', _fr(48, r), _fr(43, f5), _fr(36, r)]
def power3(ch):
    return power(ch)
def single_low(pc):
    return ['x', 'x', 'x', 'x', 'x', _fr(36, pc)]

def gp_(bar, pat, ch, **kw):
    rg.pattern(bs(bar), pat, power(ch), **kw)

# cell strings (16 slots per 4/4 bar), 'p' = palm-muted, 'X' = accented ringing, 'x' medium ringing, 'D' dead
THRASH_8 = 'pppppppppppppppp'
GALLOP = 'p-pp'          # forward gallop 1 . & a
RGALLOP = 'pp-p'         # reverse gallop 1 e & .
SNAP = 'p--p'            # 1 . . a
DOT8_16 = 'pp.-'         # sixteenth + dotted eighth (syncopated 16ths)

