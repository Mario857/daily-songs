"""Song 03 (2026-12-21): 'Rooftop Pigeon Courier' - soul-funk / boom-bap storytelling rap groove in F Mixolydian, 92 BPM, 70 bars (4/4) = 3:02.6.
Key: F Mixolydian (F G A Bb C D Eb; Eb is the Mixolydian b7, heard in F9 and the Cm7 v-chord vamp).
Palette: F9, Cm7, Bbmaj7, Ebmaj7, Gm7, Dm7 (100% diatonic in F Mixolydian).
Tracks: Clean Funk Guitar (27, frets 5-8), Rhodes Electric Piano (4), Trumpet Lead (56), Funk Bass (33), Voice (53, lyrics), Drums (ch 9).
Docs:
- Sixteenth-Note Permutations: rotated off-beat 16th funk chops + crisp 16th-note rap flow in Verse 1.
- Real Rhythm Guitar (Lizzio): dead-note chucks, tight accents (111/79/47), rests & space for bass fills.
- Polymeter: 3-against-4 dotted-eighth Rhodes & Trumpet syncopation in the Bridge.
- Slow Triplets: quarter-note-triplet sung hook (vs 16th verse flow), 8th-note triplet flow in Verse 2, q3 horn & vocal swells in Bridge/Outro.
- Understanding Meter: simple quadruple 4/4 boom-bap pocket with a 4/4 Bass-vs-Guitar Trade.
Story: Old-school bike messenger Sal keeps a coop of homing pigeons above his repair shop in Marseille; when a city-wide transit strike
gridlocks every boulevard before a wedding, he races the skyline with a ring box and a brass whistle."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, CLAP, COWB, Q
from day15kit import spec, sing as vsing, play, chord as cput, drow, S

TEMPO = 92
SCALE = [5, 7, 9, 10, 0, 2, 3]           # F G A Bb C D Eb (F Mixolydian)
STD   = [64, 59, 55, 50, 45, 40]
BASSN = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '03_Rooftop_Pigeon_Courier_soul-funk-rap_F-mixolydian_standard.gp5')

reset(); SEC = {}
def sec(name, n):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter='4/4')

sec('Intro: coop above the repair shop', 4)                        # 1-4
sec('Hook 1: rooftop pigeon courier', 8)                       # 5-12
sec('Verse 1: strike day in Marseille (16th flow)', 12)               # 13-24
sec('Hook 2: rooftop pigeon courier', 8)                       # 25-32
sec('Verse 2: racing the skyline (8th triplets)', 12)     # 33-44
sec('Bridge: wings over the church (3v4 dotted-8th + q3)', 8)  # 45-52
sec('Trade: bass vs guitar pocket chase', 8)                   # 53-60
sec('Hook 3: wedding bells ring', 8)                 # 61-68
sec('Outro: coop at dusk', 2)
NB = len(gpcore.BARS); assert NB == 70
INTRO, HK1, V1, HK2, V2, BRG, TRADE, HK3, OUTRO = SEC.values()

fg = TrackBuilder(STD, 'Clean Funk Guitar')
rh = TrackBuilder(STD, 'Rhodes Electric Piano')
sx = TrackBuilder(STD, 'Trumpet Lead')
ba = TrackBuilder(BASSN, 'Funk Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

bh   = Hand(ba, 0, 12, 3)
rh_h = Hand(rh, 0, 15, 5)
sx_h = Hand(sx, 2, 14, 7)
V    = Voice(vo, Hand(vo, 0, 14, 5))

# High-register jazz/funk guitar voicings (strings 1-4, frets 5-10)
# Designed so no cross-track semitone or maj7 rub ever occurs against Rhodes, Sax, Voice, or Bass.
FG_SH = {
    'Cm7':    fg.shape([6, 8, 8, 10, 'x', 'x']),   # C4 Eb4 G4 Bb4 (drop-2)
    'F9':     fg.shape([5, 8, 8, 7, 'x', 'x']),    # A3 Eb4 G4 A4 (rootless 3-b7-9; Eb = Mixolydian b7)
    'Bbmaj7': fg.shape([6, 6, 7, 5, 'x', 'x']),    # G3 D4 F4 Bb4 (Bb6 colour, no maj7 rub vs bass root)
    'Ebmaj7': fg.shape([6, 8, 8, 5, 'x', 'x']),    # G3 Eb4 G4 Bb4 (triad colour, no maj7 rub vs bass root)
    'Gm7':    fg.shape([6, 6, 7, 8, 'x', 'x']),    # Bb3 D4 F4 Bb4
    'Dm7':    fg.shape([5, 6, 5, 7, 'x', 'x']),    # A3 C4 F4 A4
}

# Rhodes Electric Piano warm Dorian voicings (never rubbing Guitar or Bass)
RH_V = {
    'Cm7':   ['G3', 'Bb3', 'Eb4'],
    'F9':    ['F3', 'C4', 'Eb4'],
    'Bbmaj7': ['D3', 'F3', 'D4'],
    'Ebmaj7': ['G3', 'Bb3', 'G4'],
    'Gm7':   ['F3', 'Bb3', 'D4'],
    'Dm7':  ['F3', 'A3', 'C4'],
}

H = {}
def set_prog(start, chords):
    for i, ch in enumerate(chords):
        H[start + i] = [(0, ch)]

set_prog(INTRO, ['Cm7', 'F9', 'Cm7', 'F9'])
hk_8 = ['Cm7', 'F9', 'Bbmaj7', 'Gm7', 'Cm7', 'F9', 'Ebmaj7', 'Dm7']
v_12 = ['Cm7', 'F9', 'Cm7', 'F9', 'Ebmaj7', 'Dm7', 'Cm7', 'F9', 'Bbmaj7', 'Gm7', 'Dm7', 'F9']
set_prog(HK1, hk_8)
set_prog(V1, v_12)
set_prog(HK2, hk_8)
set_prog(V2, v_12)
set_prog(BRG, ['Ebmaj7', 'Dm7', 'Cm7', 'F9', 'Bbmaj7', 'Gm7', 'Dm7', 'F9'])
set_prog(TRADE, ['Cm7', 'Cm7', 'F9', 'F9', 'Ebmaj7', 'Ebmaj7', 'Gm7', 'F9'])
set_prog(HK3, hk_8)
set_prog(OUTRO, ['F9', 'F9'])

# ---------------- Clean Jazz Guitar: permuted 16th-note funk chops + dead-note chucks (Lizzio) ----------------
# (slot, len, vel, dead, staccato) - three loudness levels: 111 / 79 / 47
PAT_A = [(1, 1, 79, False, True), (2, 1, 111, False, True), (3, 1, 47, True, False),
         (6, 1, 111, False, True), (7, 1, 47, True, False),
         (10, 1, 111, False, True), (11, 1, 47, True, False),
         (13, 1, 79, False, True), (14, 1, 111, False, True)]
PAT_B = [(0, 1, 47, True, False), (2, 1, 111, False, True), (3, 1, 79, False, True),
         (5, 1, 47, True, False), (6, 1, 111, False, True),
         (10, 1, 111, False, True), (12, 1, 47, True, False), (14, 1, 111, False, True), (15, 1, 79, False, True)]
PAT_C = [(2, 1, 111, False, True), (3, 1, 47, True, False), (6, 1, 79, False, True), (7, 1, 47, True, False),
         (10, 1, 111, False, True), (11, 1, 79, False, True), (14, 1, 111, False, True)]
PAT_SPARSE = [(2, 1, 111, False, True), (3, 1, 47, True, False), (10, 1, 111, False, True)]
PAT_ANS = [(0, 1, 47, True, False), (1, 1, 111, False, True), (2, 1, 79, False, True), (3, 1, 47, True, False),
           (5, 1, 111, False, True), (6, 1, 47, True, False), (8, 1, 111, False, True),
           (10, 1, 79, False, True), (11, 1, 47, True, False), (13, 1, 111, False, True), (14, 1, 111, False, True)]

def funk_bar(bar, pat):
    ch = H[bar][0][1]; labeled = False
    for sl, ln, v, dead, stacc in pat:
        notes = [(s_, f, 'dead') for s_, f, _ in FG_SH[ch]] if dead else FG_SH[ch]
        txt = ch if (not dead and not labeled) else None
        if txt: labeled = True
        cput(fg, bar, sl, ln, notes, vel=v, text=txt, stacc=stacc, accent=(v >= 111))

hooks = lambda b: (HK1 <= b < V1) or (HK2 <= b < V2) or (HK3 <= b < OUTRO)

for b in range(1, NB + 1):
    i = b - 1
    if b == NB:
        cput(fg, b, 0, 16, FG_SH['F9'], vel=111, text='F9', ring=True)
    elif TRADE <= b < HK3:
        # 4/4 Bass-vs-Guitar Trade: bass leads odd bars (53, 55, 57, 59), guitar answers even bars (54, 56, 58, 60)
        if b % 2 == 1:
            cput(fg, b, 0, 1, FG_SH[H[b][0][1]], vel=79, text=H[b][0][1], stacc=True)
        else:
            funk_bar(b, PAT_ANS)
    elif BRG <= b < TRADE:
        funk_bar(b, PAT_SPARSE)
    elif hooks(b):
        funk_bar(b, [PAT_A, PAT_B, PAT_A, PAT_C][i % 4])
    elif V1 <= b < HK2:
        funk_bar(b, [PAT_C, PAT_A, PAT_B][i % 3])
    elif V2 <= b < BRG:
        funk_bar(b, [PAT_B, PAT_SPARSE][i % 2])
    else:
        funk_bar(b, [PAT_SPARSE, PAT_C][i % 2])

# ---------------- Rhodes Electric Piano: warm comp; Bridge = 3-against-4 dotted-eighth polymeter ----------------
def distinct(tb, names):
    used = set(); out = []
    for m in sorted(names, key=N, reverse=True):
        mm = N(m)
        cands = [(k + 1, mm - t) for k, t in enumerate(tb.tuning) if 0 <= mm - t <= 15 and (k + 1) not in used]
        s_, f = min(cands, key=lambda x: abs(x[1] - 5))
        used.add(s_); out.append((s_, f, 'normal'))
    return out

for b in range(1, NB + 1):
    ch = H[b][0][1]
    notes = distinct(rh, RH_V[ch])
    if b == NB:
        cput(rh, b, 0, 16, notes, vel=87, ring=True)
    elif BRG <= b < TRADE:
        pass  # filled below with continuous 3-against-4 dotted-eighth pulse
    elif TRADE <= b < HK3:
        if b % 2 == 0:
            cput(rh, b, 0, 4, notes, vel=71, ring=True)
    elif hooks(b):
        cput(rh, b, 0, 6, notes, vel=87, ring=True)
        cput(rh, b, 8, 6, notes, vel=79, ring=True)
    elif V1 <= b < HK2 or V2 <= b < BRG:
        cput(rh, b, 0, 8, notes, vel=71, ring=True)
    else:
        cput(rh, b, 0, 12, notes, vel=79, ring=True)

# Bridge (bars 45-52): 3-against-4 dotted-eighth (every 3 sixteenth slots) Rhodes syncopation across 8 bars!
brg_start = gpcore.BARS[BRG - 1]['start']
brg_end = gpcore.BARS[TRADE - 1]['start']
sl_cur = brg_start
step_i = 0
while sl_cur < brg_end:
    # find bar for sl_cur
    b = (sl_cur // 16) + 1
    ch = H[b][0][1]
    notes = distinct(rh, RH_V[ch])
    ln = min(2, brg_end - sl_cur, 16 - (sl_cur % 16))
    vel = 95 if step_i % 4 == 0 else 71
    rh.put(sl_cur * S, ln * S, notes, vel, grid='straight', ring=True)
    sl_cur += 3   # dotted-eighth = 3 sixteenths -> 3-against-4 polymeter over 4/4!
    step_i += 1

# ---------------- Tenor Sax (GM 66): soulful recurring E Dorian motif + Bridge 3v4 dotted-8th & q3 swells ----------------
# Motif A (Em7 -> A9): E4 G4 A4 B4 | A4 G4 E4 C#4 (C# Dorian 6th!)
def sax_intro_outro(start):
    play(sx, sx_h, start,     'r:2 C4:2 Eb4:2 F4:2 G4:4 F4:2 Eb4:2', 95)
    play(sx, sx_h, start + 1, 'F4:2 Eb4:2 C4:4 A3:4 r:4', 95)
    play(sx, sx_h, start + 2, 'r:2 C4:2 Eb4:2 G4:2 F4:4 Eb4:2 C4:2', 95)
    play(sx, sx_h, start + 3, 'Eb4:2 F4:2 C4:6 r:6', 95)

sax_intro_outro(INTRO)

# Hook sax responses (in gaps between vocal phrases so only one busy part speaks at a time)
def sax_hook(start):
    play(sx, sx_h, start + 1, 'r:8 F4:2 Eb4:2 C4:2 A3:2', 95)
    play(sx, sx_h, start + 3, 'r:8 D4:2 F4:2 G4:4', 95)
    play(sx, sx_h, start + 5, 'r:8 F4:2 Eb4:2 C4:2 A3:2', 95)
    play(sx, sx_h, start + 7, 'r:8 F4:2 C4:2 A3:4', 95)

sax_hook(HK1); sax_hook(HK2); sax_hook(HK3)

# Bridge bars 45-48: 3-against-4 dotted-eighth (3 slots each) Tenor Sax riff in E Dorian
play(sx, sx_h, BRG,     'G4:3 F4:3 G4:3 Bb4:3 G4:2 r:2', 103)         # Gmaj7 (safe: B, A, D)
play(sx, sx_h, BRG + 1, 'F4:3 C4:3 A3:3 C4:3 F4:2 r:2', 103)        # F#m7 (safe: A, E, C#)
play(sx, sx_h, BRG + 2, 'G4:3 Eb4:3 C4:3 Eb4:3 G4:2 r:2', 103)         # Em7
play(sx, sx_h, BRG + 3, 'F4:3 Eb4:3 C4:3 A3:3 C4:2 r:2', 103)        # A9
# Bridge bars 49-52: quarter-note triplet (q3) soulful horn swells (Slow Triplets)
play(sx, sx_h, BRG + 4, 'r:8 D4:q3 F4:q3 G4:q3', 103)               # Dmaj7
play(sx, sx_h, BRG + 5, 'r:8 Bb4:q3 G4:q3 F4:q3', 103)                # Bm7
play(sx, sx_h, BRG + 6, 'r:8 F4:q3 C4:q3 A3:q3', 103)               # F#m7
play(sx, sx_h, BRG + 7, 'r:8 C4:q3 Eb4:q3 F4:q3', 103)                # A9

# Outro: motif returns with quarter-note triplet sign-off
play(sx, sx_h, OUTRO,     'r:2 C4:2 Eb4:2 F4:2 G4:4 F4:2 Eb4:2', 95)
play(sx, sx_h, OUTRO + 1, 'F4:2 Eb4:2 C4:4 A3:4 r:4', 95)

# ---------------- Voice (GM 53): conversational rap-sung storytelling + catchy sung hook ----------------
# Safe pitch check per chord (no semitone or maj7 rub against Guitar/Rhodes):
# Em7: E4 G4 A4 B4 D4 E3 (all safe vs B3 D4 E4 G4 D5)
# A9: E4 G4 A4 B4 C#4 (avoid F#4? F#4 vs G4 is 1 semitone! So avoid F#4 on A9!)
# Dmaj7: E4 F#4 A4 B4 (avoid D4 vs C#4!)
# Gmaj7: D4 E4 A4 B4 D5 (avoid G4 vs F#4!)
# Bm7: D4 E4 F#4 A4 B4 (avoid G4 vs F#4!)
# F#m7: E4 F#4 A4 B4 C#4 (avoid D4 vs C#4!)

def sing_hook(start, finale=False):
    vsing(V, start,     'C4:q3 Eb4:q3 F4:q3 G4:q3 F4:q3 Eb4:q3', 'Roof-top pi-geon cour-ier')
    vsing(V, start + 1, 'F4:q3 Eb4:q3 C4:q3 C4:4 r:4', 'brass whis-tle blows')
    vsing(V, start + 2, 'D4:q3 F4:q3 G4:q3 F4:q3 D4:q3 C4:q3', 'Sal rides the sky a-bove')
    vsing(V, start + 3, 'G4:q3 F4:q3 D4:q3 D4:4 r:4', 'jammed roads be-low')
    vsing(V, start + 4, 'C4:q3 Eb4:q3 F4:q3 G4:q3 F4:q3 Eb4:q3', 'Roof-top pi-geon cour-ier')
    vsing(V, start + 5, 'F4:q3 Eb4:q3 C4:q3 C4:4 r:4', 'wings o-ver stone')
    if not finale:
        vsing(V, start + 6, 'G4:q3 F4:q3 C4:q3 Bb3:q3 G3:q3 G3:q3', 'ring box safe on her wing')
        vsing(V, start + 7, 'F4:q3 C4:q3 A3:q3 A3:4 r:4', 'all the way home')
    else:
        vsing(V, start + 6, 'G4:q3 F4:q3 C4:q3 Bb3:q3 G3:q3 G3:q3', 'Mar-seille bells ring for two')
        vsing(V, start + 7, 'F4:q3 C4:q3 A3:q3 A3:4 r:4', 'vows in the sun')

sing_hook(HK1)

# Verse 1 (bars 13-24): crisp 16th-note permutation rap-sung flow
vsing(V, V1,      'C4:2 Eb4:1 C4:1 F4:2 Eb4:2 G4:2 Eb4:2 r:4', 'Sal trues a wheel in his shop')
vsing(V, V1 + 1,  'F4:2 Eb4:1 C4:1 A3:2 C4:2 Eb4:2 C4:2 r:4', 'up-stairs the coop hums with wings')
vsing(V, V1 + 2,  'C4:2 Eb4:1 F4:1 G4:2 F4:2 Eb4:2 C4:2 r:4', 'thir-ty grey birds know the way')
vsing(V, V1 + 3,  'F4:2 Eb4:2 C4:2 C4:2 r:8', 'home to Mar-seille')
vsing(V, V1 + 4,  'G4:2 F4:1 C4:1 Bb3:2 C4:2 F4:2 G4:2 r:4', 'Then the strike hits ev-ery line')
vsing(V, V1 + 5,  'F4:2 C4:1 A3:1 C4:2 D4:2 F4:2 C4:2 r:4', 'trams stand still on the main road')
vsing(V, V1 + 6,  'C4:2 Eb4:1 C4:1 F4:2 Eb4:2 G4:2 Eb4:2 r:4', 'horns lock up from port to hill')
vsing(V, V1 + 7,  'F4:2 Eb4:2 C4:2 C4:2 r:8', 'no-thing moves now')
vsing(V, V1 + 8,  'D4:2 F4:1 D4:1 G4:2 F4:2 D4:2 C4:2 r:4', 'Phone rings, the groom is in tears')
vsing(V, V1 + 9,  'G4:2 F4:1 D4:1 Bb3:2 D4:2 F4:2 G4:2 r:4', 'ring box stuck a-cross the town')
vsing(V, V1 + 10, 'F4:2 D4:1 C4:1 A3:2 C4:2 D4:2 F4:2 r:4', 'church bells ring at noon to-day')
vsing(V, V1 + 11, 'Eb4:2 F4:2 C4:4 r:8', 'Sal grins wide')

sing_hook(HK2)

# Verse 2 (bars 33-44): 8th-note triplet rap flow (Slow Triplets) - power outage!
vsing(V, V2,      'C4:e3 Eb4:e3 F4:e3 G4:e3 F4:e3 Eb4:e3 r:8', 'Sal climbs up to the roof')
vsing(V, V2 + 1,  'F4:e3 Eb4:e3 C4:e3 A3:e3 C4:e3 Eb4:e3 r:8', 'picks the fast-est blue hen')
vsing(V, V2 + 2,  'C4:e3 Eb4:e3 G4:e3 F4:e3 Eb4:e3 C4:e3 r:8', 'ties the box with waxed string')
vsing(V, V2 + 3,  'F4:e3 Eb4:e3 C4:e3 r:12', 'blows brass loud')
vsing(V, V2 + 4,  'G4:e3 F4:e3 C4:e3 Bb3:e3 C4:e3 G4:e3 r:8', 'Wings clap o-ver the port')
vsing(V, V2 + 5,  'F4:e3 C4:e3 A3:e3 C4:e3 D4:e3 F4:e3 r:8', 'Sal rides hard down the stairs')
vsing(V, V2 + 6,  'C4:e3 Eb4:e3 F4:e3 G4:e3 F4:e3 Eb4:e3 r:8', 'bike weaves through the dead cars')
vsing(V, V2 + 7,  'F4:e3 Eb4:e3 C4:e3 r:12', 'chase the bird')
vsing(V, V2 + 8,  'D4:e3 F4:e3 G4:e3 F4:e3 D4:e3 C4:e3 r:8', 'Roof to roof, she flies true')
vsing(V, V2 + 9,  'G4:e3 F4:e3 D4:e3 Bb3:e3 D4:e3 F4:e3 r:8', 'he cuts through ev-ery lane')
vsing(V, V2 + 10, 'F4:e3 D4:e3 C4:e3 A3:e3 C4:e3 D4:e3 r:8', 'church doors swing on the hill')
vsing(V, V2 + 11, 'Eb4:e3 F4:e3 C4:e3 r:12', 'right on time')

# Bridge (bars 45-52): soulful quarter-note triplets (q3) in bars 49-52 (bars 45-48 spotlight the 3v4 sax & Rhodes!)
vsing(V, BRG + 4, 'D4:q3 F4:q3 G4:q3 r:8', 'feath-ers fall')
vsing(V, BRG + 5, 'G4:q3 F4:q3 D4:q3 r:8', 'crowd looks up')
vsing(V, BRG + 6, 'F4:q3 C4:q3 A3:q3 r:8', 'bride un-ties')
vsing(V, BRG + 7, 'C4:q3 Eb4:q3 F4:q3 r:8', 'gold ring shines')

# Trade (bars 53-60): Voice rests for Bass-vs-Guitar pocket battle!
sing_hook(HK3, finale=True)

# Outro (bars 69-72): warm closing lines
vsing(V, OUTRO,     'C4:q3 Eb4:q3 F4:q3 r:8', 'coop at dusk')
vsing(V, OUTRO + 1, 'F4:q3 Eb4:q3 C4:q3 r:8', 'home to roost')

# ---------------- Fingered Bass (GM 33): syncopated pushes/fills in guitar rests + odd-bar Trade lead ----------------
ROOT = {'Cm7': 'C2', 'F9': 'F1', 'Bbmaj7': 'Bb1', 'Ebmaj7': 'Eb2', 'Gm7': 'G1', 'Dm7': 'D2'}
FIF  = {'Cm7': 'G1', 'F9': 'C2', 'Bbmaj7': 'F1', 'Ebmaj7': 'Bb1', 'Gm7': 'D2', 'Dm7': 'A1'}
COL  = {'Cm7': 'Bb1', 'F9': 'Eb2', 'Bbmaj7': 'D2', 'Ebmaj7': 'G1', 'Gm7': 'F1', 'Dm7': 'C2'}

# Stepwise approach note (within 1-2 semitones of next bar's root, strictly in F Mixolydian!)
def step_approach(ch, nxt):
    tgt = N(ROOT[nxt])
    # prefer a diatonic note 1 or 2 semitones away from tgt (and in bass range E1..E2)
    # pitch classes sounding above (guitar voicing + Rhodes) - skip any approach that would rub a half step against them
    above = set((STD[s_ - 1] + f) % 12 for s_, f, _ in FG_SH[ch]) | set(N(x) % 12 for x in RH_V[ch])
    cands = []
    for d in (-2, -1, 1, 2):
        m = tgt + d
        if m % 12 in SCALE and 28 <= m <= 43 and not any((m - p) % 12 in (1, 11) for p in above):
            cands.append(m)
    if cands:
        return cands[0]
    return N(COL[ch])

def nname(m):
    pc_names = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    return f'{pc_names[m % 12]}{m // 12 - 1}'

for b in range(1, NB + 1):
    ch = H[b][0][1]; nxt = H[b + 1][0][1] if b < NB else 'Cm7'
    r0, f0, c0 = ROOT[ch], FIF[ch], COL[ch]
    ap = nname(step_approach(ch, nxt))
    if b == NB:
        play(ba, bh, b, 'F1:16', 111)
    elif TRADE <= b < HK3:
        if b % 2 == 1:
            # Odd bars: Bass leads with busy funk pocket riff while guitar rests!
            play(ba, bh, b, f'{r0}:2 {r0}:1 {f0}:1 {c0}:2 {r0}:2 {f0}:2 {c0}:1 {r0}:1 {f0}:2 {ap}:2', 111)
        else:
            # Even bars: Bass gives room for Guitar's answer chops
            play(ba, bh, b, f'{r0}:4 r:4 {f0}:4 r:2 {ap}:2', 103)
    elif BRG <= b < TRADE:
        play(ba, bh, b, f'{r0}:3 r:1 {f0}:2 r:2 {r0}:3 r:1 {c0}:2 {ap}:2', 103)
    elif hooks(b):
        # Pushes and fills landing in guitar's rests (slots 4-5, 8-9, 15)
        play(ba, bh, b, f'{r0}:3 {r0}:1 {f0}:2 r:2 {c0}:2 {r0}:2 r:2 {ap}:2', 111)
    elif V1 <= b < HK2 or V2 <= b < BRG:
        if b % 2 == 1:
            play(ba, bh, b, f'{r0}:4 {f0}:2 r:2 {c0}:2 {f0}:2 {r0}:2 {ap}:2', 111)
        else:
            play(ba, bh, b, f'{r0}:3 r:1 {f0}:1 {r0}:1 r:2 {c0}:2 {r0}:2 {f0}:2 {ap}:2', 111)
    else:
        play(ba, bh, b, f'{r0}:6 r:2 {f0}:2 {c0}:2 {r0}:2 {ap}:2', 103)

# ---------------- Drums: East-Coast boom-bap pocket, claps in Hook 3, varied kicks & triplet fills ----------------
DR = Drums(Q); dh = make_dh(DR)
KICKS = [[0, 7, 10], [0, 3, 10, 14], [0, 6, 10], [0, 3, 7, 10], [0, 9, 10], [0, 7, 10, 15]]

for b in range(1, NB + 1):
    b0 = BS(b); m = (b - 1) % 4; i = b - 1
    if b == NB:
        dh(b0, [K_, CRASH], 119); continue
    if TRADE <= b < HK3:
        # Tight pocket for Bass-vs-Guitar Trade
        dh(b0, K_, 111)
        if b % 2 == 1:
            dh(b0 + 6 * S, K_, 95); dh(b0 + 10 * S, K_, 103)
        else:
            dh(b0 + 7 * S, K_, 95); dh(b0 + 14 * S, K_, 95)
        dh(b0 + 4 * S, SN, 111); dh(b0 + 12 * S, SN, 111)
        for sl in range(0, 16, 2):
            dh(b0 + sl * S, RIDE if b % 2 == 1 else HAT, 87 if sl % 4 == 0 else 55)
        if b == HK3 - 1:
            dh(b0 + 13 * S, T1, 95); dh(b0 + 14 * S, T2, 103); dh(b0 + 15 * S, [T3, K_], 111)
        continue
    if BRG <= b < TRADE:
        # Bridge: 3-against-4 dotted-eighth ride/cowbell shimmer + rimshot pocket
        dh(b0, [K_, CRASH] if b in (BRG, BRG + 4) else K_, 103)
        dh(b0 + (10 if m % 2 == 0 else 7) * S, K_, 95)
        if m == 2: dh(b0 + 14 * S, K_, 87)
        dh(b0 + 4 * S, SS, 95); dh(b0 + 12 * S, SS, 103)
        if m == 1 and b < BRG + 4: dh(b0 + 9 * S, SN, 55)
        if b >= BRG + 4 and m % 2 == 1 and b != TRADE - 1:
            for sl in (0, 3, 6): dh(b0 + sl * S, RIDE, 87 if sl % 6 == 0 else 63)
            for kk in range(3):
                dh(b0 + 2 * Q + kk * 280, COWB, 71)
        else:
            for sl in (0, 3, 6, 9, 12, 15):
                dh(b0 + sl * S, RIDE, 87 if sl % 6 == 0 else 63)
        if b == TRADE - 1:
            dh(b0 + 13 * S, T1, 95); dh(b0 + 14 * S, T2, 103); dh(b0 + 15 * S, T3, 111)
        continue
    for sl in KICKS[(i * 5 + (2 if hooks(b) else 0)) % 6]:
        if V2 <= b < BRG and m == 3 and sl >= 12: continue
        dh(b0 + sl * S, K_, 111)
    # Hook 3: the whole platform claps together!
    if HK3 <= b < OUTRO:
        dh(b0 + 4 * S, [SN, CLAP], 119); dh(b0 + 12 * S, [SN, CLAP], 119)
    else:
        back = CLAP if hooks(b) else SN
        dh(b0 + 4 * S, back, 111); dh(b0 + 12 * S, back, 111)
    if m % 2 == 1:
        dh(b0 + 9 * S, SN, 55)
    if V2 <= b < BRG:
        for sl in range(0, 12, 2):
            dh(b0 + sl * S, HAT, 87 if sl % 4 == 0 else 63)
        if m == 3:
            for kk in range(3):
                dh(b0 + 3 * Q + kk * 140, [SN, T1, T2][kk], 103)
        else:
            dh(b0 + 12 * S, HAT, 87); dh(b0 + 14 * S, OHAT, 87)
    else:
        for sl in range(0, 16, 1 if (hooks(b) and m == 2) else 2):
            dh(b0 + sl * S, OHAT if (sl == 14 and m == 3) else HAT, 87 if sl % 4 == 0 else 55)
    if b in (1, HK1, V1, HK2, V2, BRG, HK3, OUTRO):
        dh(b0, CRASH, 111)
    if b in (4, HK1 + 7, V1 + 11, HK2 + 7, HK3 + 7):
        dh(b0 + 13 * S, T1, 95); dh(b0 + 14 * S, T2, 103); dh(b0 + 15 * S, [T3, K_], 111)

DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Rooftop Pigeon Courier', TEMPO,
      [(fg, 27, 0, False, 0), (rh, 4, 1, False, 0), (sx, 56, 2, False, 0),
       (ba, 33, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2, 3], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
