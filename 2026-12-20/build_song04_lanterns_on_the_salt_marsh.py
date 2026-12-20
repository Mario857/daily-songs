"""Song 04 (2026-12-20): 'Lanterns on the Salt Marsh' - cinematic progressive folk-rock storytelling piece alternating
compound double 6/8 (3+3) and additive 7/8 (2+2+3 in Choruses/Bridge, regrouped 3+2+2 in Trade/Climax) at a constant eighth-note pulse.
Tempo: quarter = 112 BPM (constant eighth = 224 BPM). 52 x 6/8 (312 eighths) + 52 x 7/8 (364 eighths) = 104 bars (676 eighths) = 3:01.1.
Key/Mode: D Lydian (D E F# G# A B C#; G# is the Lydian #4; signature I-II lift D - E, plus Bm7, F#m7, A, C#m7 - 100% diatonic).
Tuning: Steel Acoustic Guitar in OPEN D (D4 A3 F#3 D3 A2 D2, MIDI [62, 57, 54, 50, 45, 38], low D2 muted so Fretless Bass stays >= 4th below).
Tracks: Acoustic Guitar Open D (25), Piano (0), Strings Ensemble (48), Fretless Bass (35), Voice (53, lyrics), Drums (ch 9).
Docs:
- Understanding Meter: compound double 6/8 (3+3) vs additive 7/8 grouped 2+2+3 and regrouped 3+2+2 at constant eighth pulse.
- Polymeter: shimmering 5-eighth piano lantern-chime ostinato drifting across 7/8 (5v7) in Bridge/Climax and 6/8 (5v6) in Outro.
- Slow Triplets: quarter-note triplet (q3) swells in Strings Ensemble and Voice during the Climax.
- Real Rhythm Guitar (Lizzio): fingerpicked Open-D arpeggios in 6/8 vs three-loudness-level (111/79/47) ringing strums in 7/8.
Story: On the shortest night of December, two siblings walk the wooden boardwalk over the Camargue salt marshes with paper lanterns
to guide the winter flamingos back from the fog-bound lagoon before the frost sets in."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, chord as cput, drow, S

gpcore.METERS['7/8a'] = (14, 7, 8, [4, 4, 6])   # additive 2+2+3 (Choruses & Bridge)
gpcore.METERS['7/8b'] = (14, 7, 8, [6, 4, 4])   # regrouped 3+2+2 (Trade & Climax)

TEMPO = 112
SCALE = [2, 4, 6, 8, 9, 11, 1]                  # D E F# G# A B C# (D Lydian)
OPEND = [62, 57, 54, 50, 45, 38]                # D4 A3 F#3 D3 A2 D2 (high -> low)
STD   = [64, 59, 55, 50, 45, 40]
BASSN = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '04_Lanterns_on_the_Salt_Marsh_cinematic-prog_D-lydian_6-8_7-8_open-D.gp5')

reset(); SEC = {}
def sec(name, n, meter):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter=meter)

sec('Intro: wooden boardwalk in the fog (6/8)', 8, '6/8')                   # 1-8
sec('Verse 1: shortest night of December (6/8)', 16, '6/8')                 # 9-24
sec('Chorus 1: paper lanterns over the marsh (7/8 2+2+3)', 12, '7/8a')      # 25-36
sec('Verse 2: wingbeats in the winter mist (6/8)', 16, '6/8')               # 37-52
sec('Chorus 2: paper lanterns over the marsh (7/8 2+2+3)', 12, '7/8a')      # 53-64
sec('Bridge: five-eighth lantern chime (7/8 2+2+3, 5v7)', 8, '7/8a')        # 65-72
sec('Trade: fretless bass vs Open-D acoustic (7/8 3+2+2)', 8, '7/8b')       # 73-80
sec('Climax: flamingos rise through frost (7/8 3+2+2, 5v7 + q3)', 12, '7/8b') # 81-92
sec('Outro: frost on the boardwalk (6/8, 5v6 chime)', 12, '6/8')            # 93-104
NB = len(gpcore.BARS); assert NB == 104
INTRO, V1, C1, V2, C2, BRG, TRADE, CLMX, OUTRO = SEC.values()

ac = TrackBuilder(OPEND, 'Acoustic Guitar (Open D)')
pn = TrackBuilder(STD, 'Piano')
st = TrackBuilder(STD, 'Strings Ensemble')
ba = TrackBuilder(BASSN, 'Fretless Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

bh = Hand(ba, 0, 12, 3)
ph = Hand(pn, 0, 15, 5)
V  = Voice(vo, Hand(vo, 0, 14, 5))

# Open-D shapes (strings 1..6 = D4 A3 F#3 D3 A2 D2); low D2 string muted ('x') so bass always stays >= 4th below!
AC_SH = {
    'D':    ac.shape([0, 0, 0, 0, 0, 'x']),    # A2 D3 F#3 A3 D4
    'E':    ac.shape([2, 2, 2, 2, 2, 'x']),    # B2 E3 G#3 B3 E4 (Lydian II lift!)
    'Bm7':  ac.shape([0, 0, 0, 0, 2, 'x']),    # B2 D3 F#3 A3 D4
    'F#m7': ac.shape([2, 4, 3, 4, 'x', 'x']),  # F#3 A3 C#4 E4
    'A':    ac.shape([2, 4, 3, 2, 0, 'x']),    # A2 E3 A3 C#4 E4
    'C#m7': ac.shape([2, 2, 2, 2, 4, 'x']),    # C#3 E3 G#3 B3 E4
}

def arp_cells(ch):
    n = sorted(AC_SH[ch], key=lambda x: -x[0])  # low string first
    if len(n) >= 5:
        return [n[0], n[1], n[2], n[4], n[3], n[2]]
    return [n[0], n[1], n[2], n[3], n[2], n[1]]

# Strings Ensemble voicings (pure chord tones, zero semitone/maj7 rubs)
ST_VOI = {
    'D':    ['A3', 'D4', 'F#4'],
    'E':    ['B3', 'E4', 'G#4'],
    'Bm7':  ['B3', 'D4', 'F#4'],
    'F#m7': ['A3', 'C#4', 'F#4'],
    'A':    ['A3', 'C#4', 'E4'],
    'C#m7': ['B3', 'E4', 'G#4'],
}

# Piano 5-eighth lantern-chime ostinato pool (high register, strictly chord tones -> zero rubs!)
CHIME = {
    'D':    ['D5', 'A4', 'F#5', 'D5', 'A4'],
    'E':    ['E5', 'B4', 'G#4', 'E5', 'B4'],
    'Bm7':  ['F#5', 'D5', 'B4', 'F#5', 'A4'],
    'F#m7': ['F#5', 'C#5', 'A4', 'E5', 'C#5'],
    'A':    ['E5', 'C#5', 'A4', 'E5', 'C#5'],
    'C#m7': ['E5', 'B4', 'G#4', 'E5', 'G#4'],
}

# Piano warm arpeggio tones for Verses/Choruses
PN_VOI = {
    'D':    ['D4', 'F#4', 'A4'],
    'E':    ['E4', 'G#4', 'B4'],
    'Bm7':  ['D4', 'F#4', 'B4'],
    'F#m7': ['A3', 'C#4', 'F#4'],
    'A':    ['A3', 'C#4', 'E4'],
    'C#m7': ['E4', 'G#4', 'B4'],
}

H = {}
def set_prog(start, chords):
    for i, ch in enumerate(chords):
        H[start + i] = [(0, ch)]

set_prog(INTRO, ['D', 'E', 'D', 'E', 'Bm7', 'F#m7', 'E', 'D'])
v16 = ['D', 'E', 'Bm7', 'F#m7', 'D', 'E', 'A', 'A',
       'Bm7', 'F#m7', 'E', 'C#m7', 'D', 'E', 'A', 'D']
c12 = ['D', 'E', 'F#m7', 'Bm7', 'D', 'E', 'A', 'C#m7', 'Bm7', 'F#m7', 'E', 'D']
set_prog(V1, v16)
set_prog(C1, c12)
set_prog(V2, v16)
set_prog(C2, c12)
set_prog(BRG, ['Bm7', 'E', 'C#m7', 'F#m7', 'D', 'E', 'A', 'E'])
set_prog(TRADE, ['D', 'D', 'E', 'E', 'Bm7', 'Bm7', 'F#m7', 'E'])
set_prog(CLMX, ['D', 'E', 'F#m7', 'Bm7', 'D', 'E', 'A', 'C#m7', 'Bm7', 'F#m7', 'E', 'D'])
set_prog(OUTRO, ['D', 'E', 'D', 'E', 'Bm7', 'F#m7', 'E', 'D', 'D', 'E', 'D', 'D'])

LEN = lambda b: gpcore.BARS[b - 1]['len']
MET = lambda b: gpcore.BARS[b - 1]['meter']

def distinct(tb, names):
    used = set(); out = []
    for m in sorted(names, key=N, reverse=True):
        mm = N(m)
        cands = [(k + 1, mm - t) for k, t in enumerate(tb.tuning) if 0 <= mm - t <= 15 and (k + 1) not in used]
        s_, f = min(cands, key=lambda x: abs(x[1] - 5))
        used.add(s_); out.append((s_, f, 'normal'))
    return out

# ---------------- Acoustic Guitar (Open D): 6/8 fingerpicked arpeggios vs 7/8 111/79/47 strums ----------------
def arp_bar(b, vel0=95):
    ch = H[b][0][1]; cells = arp_cells(ch); n = LEN(b) // 2
    for i in range(n):
        s_, f, _ = cells[i % len(cells)]
        v = vel0 if i == 0 else (79 if i == 3 else 63)
        cput(ac, b, i * 2, 2, [(s_, f, 'normal')], vel=v, text=(ch if i == 0 else None), ring=True)

# Three-loudness-level (111 / 79 / 47) ringing strums in 7/8 (14 slots)
STRUM_223 = [(0, 3, 111), (4, 2, 47), (6, 2, 79), (8, 3, 111), (12, 1, 79)]                  # 2+2+3 with space for bass
STRUM_322 = [(0, 3, 111), (4, 2, 47), (6, 2, 111), (8, 1, 79), (10, 2, 111)]                 # 3+2+2 with space for bass

def strum_bar(b, pat, boost=0):
    ch = H[b][0][1]
    for sl, ln, v in pat:
        cput(ac, b, sl, ln, AC_SH[ch], vel=min(127, v + boost),
             text=(ch if sl == 0 else None), accent=(v >= 111), ring=True)

for b in range(1, NB + 1):
    ch = H[b][0][1]
    if b == NB:
        cput(ac, b, 0, 12, AC_SH['D'], vel=95, text='D', ring=True)
    elif TRADE <= b < CLMX:
        # 7/8 (3+2+2) Trade: Fretless Bass leads odd bars (73, 75, 77, 79), Open-D acoustic answers even bars (74, 76, 78, 80)
        if b % 2 == 1:
            cput(ac, b, 0, 6, AC_SH[ch], vel=79, text=ch, ring=True)
        else:
            arp_bar(b, vel0=103)
    elif MET(b) == '6/8':
        arp_bar(b, vel0=95 if b >= V1 else 87)
    elif MET(b) == '7/8a':
        strum_bar(b, STRUM_223, boost=0 if BRG <= b < TRADE else 8)
    else:
        strum_bar(b, STRUM_322, boost=8)

# ---------------- Piano: gentle chord pulses in Intro/Verses/Choruses; 5-eighth polymetric chime in Bridge/Climax/Outro ----------------
for b in range(1, BRG):
    ch = H[b][0][1]
    notes = distinct(pn, PN_VOI[ch])
    if INTRO <= b < V1:
        if b % 2 == 1:
            cput(pn, b, 0, 6, notes, vel=71, ring=True)
    elif V1 <= b < C1 or V2 <= b < C2:
        cput(pn, b, 0, 6, notes, vel=63, ring=True)
    else:
        # Choruses (7/8a 2+2+3)
        cput(pn, b, 0, 4, notes, vel=79, ring=True)
        cput(pn, b, 8, 6, notes, vel=71, ring=True)

# 5-eighth (10 sixteenth slots) lantern-chime ostinato across Bridge (7/8 -> 5v7), Climax (7/8 -> 5v7), and Outro (6/8 -> 5v6)!
def add_five_eighth_chimes(b_start, b_end_excl, vel_accent=95, vel_soft=71):
    slot_start = gpcore.BARS[b_start - 1]['start']
    slot_end = gpcore.BARS[b_end_excl - 1]['start'] if b_end_excl <= NB else gpcore.cursor
    bar_starts = [bar['start'] for bar in gpcore.BARS]
    sl_cur = slot_start
    idx = 0
    while sl_cur < slot_end:
        bi = bisect.bisect_right(bar_starts, sl_cur) - 1
        b = bi + 1
        bar_end = bar_starts[bi] + gpcore.BARS[bi]['len']
        ch = H[b][0][1]
        p = CHIME[ch][idx % len(CHIME[ch])]
        # hold up to 4 slots (2 eighths), clamped at bar boundary so no chord-change bleed rubs!
        ln = min(4, slot_end - sl_cur, bar_end - sl_cur)
        pn.put(sl_cur * S, ln * S, [ph(p)], vel_accent if idx % 5 == 0 else vel_soft, grid='straight', ring=True)
        sl_cur += 10  # 5 eighths = 10 sixteenth slots!
        idx += 1

add_five_eighth_chimes(BRG, TRADE, vel_accent=95, vel_soft=71)      # 5-against-7 in Bridge!
add_five_eighth_chimes(CLMX, OUTRO, vel_accent=103, vel_soft=79)    # 5-against-7 in Climax!
add_five_eighth_chimes(OUTRO, NB, vel_accent=79, vel_soft=55)       # 5-against-6 in Outro!
cput(pn, NB, 0, 12, distinct(pn, PN_VOI['D']), vel=71, ring=True)

# ---------------- Strings Ensemble (GM 48): lyrical pads + Climax quarter-note triplet (q3) swells ----------------
for b in range(1, NB + 1):
    ch = H[b][0][1]
    notes = distinct(st, ST_VOI[ch])
    if b == NB:
        cput(st, b, 0, 12, notes, vel=87, ring=True)
    elif C1 <= b < V2 or C2 <= b < BRG:
        cput(st, b, 0, 8, notes, vel=79, ring=True)
        cput(st, b, 8, 6, notes, vel=71, ring=True)
    elif BRG <= b < TRADE:
        cput(st, b, 0, 14, notes, vel=79, ring=True)
    elif CLMX <= b < OUTRO:
        # Climax (7/8b): soaring quarter-note triplet (q3) swells across beats 1-2 (slots 0..8 = 840 units = 3 x q3) + held 6 slots!
        b0 = BS(b)
        v_tri = [95, 103, 111]
        for kk in range(3):
            st.put(b0 + kk * 280, 280, notes, v_tri[kk], grid='trip', ring=True)
        cput(st, b, 8, 6, notes, vel=95, ring=True)
    elif OUTRO <= b < OUTRO + 8:
        cput(st, b, 0, 12, notes, vel=63, ring=True)

# ---------------- Voice (GM 53): storytelling verses (6/8), soaring choruses (7/8), q3 swells in Climax ----------------
# Verse 1 (bars 9-24, 6/8 = 12 slots per bar)
vsing(V, V1,      'F#4:2 A4:2 F#4:2 E4:2 D4:4', 'Short-est night of frost')
vsing(V, V1 + 1,  'E4:2 G#4:2 B4:2 G#4:2 E4:4', 'down the salt marsh planks')
vsing(V, V1 + 2,  'F#4:2 D4:2 B3:2 D4:2 F#4:4', 'sis-ter shields the flame')
vsing(V, V1 + 3,  'E4:2 C#4:2 A3:4 r:4', 'in cold air')
vsing(V, V1 + 4,  'D4:2 F#4:2 A4:2 F#4:2 D4:4', 'Pa-per lan-terns bloom')
vsing(V, V1 + 5,  'E4:2 G#4:2 B4:2 G#4:2 E4:4', 'am-ber on the mist')
vsing(V, V1 + 6,  'E4:2 C#4:2 A3:2 C#4:2 E4:4', 'boards creak un-der boot')
vsing(V, V1 + 7,  'E4:2 C#4:2 A3:4 r:4', 'step by step')
vsing(V, V1 + 8,  'B3:2 D4:2 F#4:2 D4:2 B3:4', 'Out be-yond the reeds')
vsing(V, V1 + 9,  'C#4:2 E4:2 F#4:2 E4:2 C#4:4', 'fog hides the la-goon')
vsing(V, V1 + 10, 'E4:2 G#4:2 B4:2 G#4:2 E4:4', 'where the pale birds wait')
vsing(V, V1 + 11, 'G#4:2 E4:2 C#4:4 r:4', 'lost in grey')
vsing(V, V1 + 12, 'F#4:2 A4:2 F#4:2 E4:2 D4:4', 'Bro-ther lifts his pole')
vsing(V, V1 + 13, 'E4:2 G#4:2 B4:2 G#4:2 E4:4', 'gold shines on the tide')
vsing(V, V1 + 14, 'C#4:2 E4:2 A4:4 r:4', 'call them home')
vsing(V, V1 + 15, 'F#4:4 D4:4 r:4', 'walk on')

# Chorus helper (12 bars of 7/8a = 14 slots per bar: 2+2+3)
def sing_chorus(start):
    vsing(V, start,      'F#4:2 A4:2 B4:2 A4:2 F#4:6', 'Lan-terns on the marsh')
    vsing(V, start + 1,  'G#4:2 B4:2 G#4:2 E4:2 G#4:6', 'burn through win-ter fog')
    vsing(V, start + 2,  'A4:2 F#4:2 E4:2 C#4:2 F#4:6', 'fol-low the warm light')
    vsing(V, start + 3,  'F#4:2 D4:2 B3:4 r:6', 'back to shore')
    vsing(V, start + 4,  'F#4:2 A4:2 B4:2 A4:2 F#4:6', 'Lan-terns on the marsh')
    vsing(V, start + 5,  'G#4:2 B4:2 G#4:2 E4:2 G#4:6', 'float a-bove the brine')
    vsing(V, start + 6,  'A4:2 E4:2 C#4:2 E4:2 A4:6', 'guide the pink wings home')
    vsing(V, start + 7,  'G#4:2 E4:2 C#4:4 r:6', 'past the frost')
    vsing(V, start + 8,  'B3:2 D4:2 F#4:2 A4:2 F#4:6', 'two small flames a-glow')
    vsing(V, start + 9,  'C#4:2 E4:2 F#4:2 E4:2 C#4:6', 'o-ver qui-et reeds')
    vsing(V, start + 10, 'E4:2 G#4:2 B4:2 G#4:2 E4:6', 'hold the dark a-way')
    vsing(V, start + 11, 'F#4:4 D4:4 r:6', 'till dawn')

sing_chorus(C1)

# Verse 2 (bars 37-52, 6/8 = 12 slots per bar)
vsing(V, V2,      'F#4:2 A4:2 F#4:2 E4:2 D4:4', 'Ice creeps on the pool')
vsing(V, V2 + 1,  'E4:2 G#4:2 B4:2 G#4:2 E4:4', 'wind bites through their sleeves')
vsing(V, V2 + 2,  'F#4:2 D4:2 B3:2 D4:2 F#4:4', 'then a far call rings')
vsing(V, V2 + 3,  'E4:2 C#4:2 A3:4 r:4', 'soft and high')
vsing(V, V2 + 4,  'D4:2 F#4:2 A4:2 F#4:2 D4:4', 'Sha-dows stir the mist')
vsing(V, V2 + 5,  'E4:2 G#4:2 B4:2 G#4:2 E4:4', 'feath-ers catch the gold')
vsing(V, V2 + 6,  'E4:2 C#4:2 A3:2 C#4:2 E4:4', 'one by one they turn')
vsing(V, V2 + 7,  'E4:2 C#4:2 A3:4 r:4', 'to the glow')
vsing(V, V2 + 8,  'B3:2 D4:2 F#4:2 D4:2 B3:4', 'Long necks lean to land')
vsing(V, V2 + 9,  'C#4:2 E4:2 F#4:2 E4:2 C#4:4', 'wa-ding through the reeds')
vsing(V, V2 + 10, 'E4:2 G#4:2 B4:2 G#4:2 E4:4', 'rib-bons of pale rose')
vsing(V, V2 + 11, 'G#4:2 E4:2 C#4:4 r:4', 'in the night')
vsing(V, V2 + 12, 'F#4:2 A4:2 F#4:2 E4:2 D4:4', 'Sis-ter laughs out loud')
vsing(V, V2 + 13, 'E4:2 G#4:2 B4:2 G#4:2 E4:4', 'bro-ther swings the light')
vsing(V, V2 + 14, 'C#4:2 E4:2 A4:4 r:4', 'all come home')
vsing(V, V2 + 15, 'F#4:4 D4:4 r:4', 'safe now')

sing_chorus(C2)

# Bridge (bars 65-72, 7/8a): sparse lyrical phrases over 5-against-7 lantern chime
vsing(V, BRG,     'D4:2 F#4:2 A4:4 r:6', 'five bell notes')
vsing(V, BRG + 1, 'G#4:2 B4:2 E4:4 r:6', 'drift in mist')
vsing(V, BRG + 2, 'E4:2 G#4:2 B4:4 r:6', 'warm red wings')
vsing(V, BRG + 3, 'A4:2 F#4:2 C#4:4 r:6', 'cross the bar')
vsing(V, BRG + 4, 'F#4:2 A4:2 D4:4 r:6', 'frost stands still')
vsing(V, BRG + 5, 'G#4:2 B4:2 E4:4 r:6', 'reeds stand guard')
vsing(V, BRG + 6, 'E4:2 C#4:2 A3:4 r:6', 'marsh wakes up')
vsing(V, BRG + 7, 'B4:2 G#4:2 E4:4 r:6', 'in the light')

# Trade (bars 73-80, 7/8b): Voice rests for Fretless Bass vs Open-D Acoustic battle!

# Climax (bars 81-92, 7/8b = 14 slots): soaring quarter-note triplet (q3) vocal swells matching Strings!
# 3 x q3 = 840 units = slots 0..8, followed by r:6 (slots 8..14)
vsing(V, CLMX,      'F#4:q3 A4:q3 B4:q3 r:6', 'Lan-terns burn')
vsing(V, CLMX + 1,  'G#4:q3 B4:q3 E4:q3 r:6', 'high and bright')
vsing(V, CLMX + 2,  'A4:q3 F#4:q3 C#4:q3 r:6', 'win-ter flock')
vsing(V, CLMX + 3,  'D4:q3 F#4:q3 B3:q3 r:6', 'home at last')
vsing(V, CLMX + 4,  'F#4:q3 A4:q3 B4:q3 r:6', 'o-ver salt')
vsing(V, CLMX + 5,  'G#4:q3 B4:q3 E4:q3 r:6', 'o-ver frost')
vsing(V, CLMX + 6,  'A4:q3 E4:q3 C#4:q3 r:6', 'two small hands')
vsing(V, CLMX + 7,  'G#4:q3 E4:q3 B4:q3 r:6', 'lit the way')
vsing(V, CLMX + 8,  'D4:q3 F#4:q3 A4:q3 r:6', 'pale pink wings')
vsing(V, CLMX + 9,  'F#4:q3 C#4:q3 A3:q3 r:6', 'rest in reeds')
vsing(V, CLMX + 10, 'E4:q3 G#4:q3 B4:q3 r:6', 'safe till dawn')
vsing(V, CLMX + 11, 'A4:q3 F#4:q3 D4:q3 r:6', 'on the marsh')

# Outro (bars 93-104, 6/8): quiet coda
vsing(V, OUTRO + 4, 'B3:2 D4:2 F#4:2 D4:6', 'frost on the wood')
vsing(V, OUTRO + 5, 'C#4:2 E4:2 A3:2 C#4:6', 'the flame burns low')
vsing(V, OUTRO + 6, 'E4:2 G#4:2 B4:2 G#4:6', 'the birds all sleep')
vsing(V, OUTRO + 7, 'F#4:4 D4:4 r:4', 'walk home')

# ---------------- Fretless Bass (GM 35): lyrical lines, pushes in rests, odd-bar Trade lead ----------------
# All bass pitches in E1(28)..E2(40), guaranteeing >= 5 semitones below Open-D Guitar (lowest A2=45)!
ROOT = {'D': 'D2', 'E': 'E1', 'Bm7': 'B1', 'F#m7': 'F#1', 'A': 'A1', 'C#m7': 'C#2'}
FIF  = {'D': 'A1', 'E': 'B1', 'Bm7': 'F#1', 'F#m7': 'C#2', 'A': 'E1', 'C#m7': 'G#1'}
THI  = {'D': 'F#1', 'E': 'G#1', 'Bm7': 'D2', 'F#m7': 'A1', 'A': 'C#2', 'C#m7': 'E1'}

def nname(m):
    pc_names = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    return f'{pc_names[m % 12]}{m // 12 - 1}'

def step_approach(ch, nxt):
    tgt = N(ROOT[nxt])
    cands = []
    for d in (-2, -1, 1, 2):
        m = tgt + d
        if m % 12 in SCALE and 28 <= m <= 40:
            cands.append(m)
    if cands:
        return nname(cands[0])
    return FIF[ch]

for b in range(1, NB + 1):
    ch = H[b][0][1]; nxt = H[b + 1][0][1] if b < NB else 'D'
    r0, f0, t0 = ROOT[ch], FIF[ch], THI[ch]
    ap = step_approach(ch, nxt)
    if b == NB:
        play(ba, bh, b, 'D2:12', 95)
    elif TRADE <= b < CLMX:
        # 7/8b (3+2+2 = 14 slots): Fretless Bass leads odd bars (73, 75, 77, 79), rests/answers even bars
        if b % 2 == 1:
            play(ba, bh, b, f'{r0}:2 {t0}:2 {f0}:2 {r0}:2 {f0}:2 {t0}:2 {f0}:1 {ap}:1', 111)
        else:
            play(ba, bh, b, f'{r0}:6 r:7 {ap}:1', 95)
    elif MET(b) == '6/8':
        if INTRO <= b < V1:
            if b >= INTRO + 4:
                play(ba, bh, b, f'{r0}:6 {f0}:4 {ap}:2', 87)
        elif OUTRO <= b <= NB:
            if b < OUTRO + 8:
                play(ba, bh, b, f'{r0}:6 {f0}:4 {ap}:2', 87)
            else:
                play(ba, bh, b, f'{r0}:12', 79)
        else:
            # Verses (6/8): lyrical flowing bass with pushes on beat 2.5 and bar-end approach
            if b % 2 == 1:
                play(ba, bh, b, f'{r0}:4 r:2 {f0}:2 {t0}:2 {ap}:2', 103)
            else:
                play(ba, bh, b, f'{r0}:6 {t0}:2 {f0}:2 {ap}:2', 103)
    elif MET(b) == '7/8a':
        # Choruses & Bridge (7/8 2+2+3 = 14 slots): pushes on slots 4, 8, 12
        if b % 2 == 1:
            play(ba, bh, b, f'{r0}:3 {t0}:1 {f0}:4 {r0}:3 {t0}:2 {ap}:1', 111)
        else:
            play(ba, bh, b, f'{r0}:3 {f0}:3 {t0}:2 {r0}:3 {f0}:2 {ap}:1', 111)
    else:
        # Climax (7/8 3+2+2 = 14 slots): driving 3+2+2 bassline
        if b % 2 == 1:
            play(ba, bh, b, f'{r0}:3 {t0}:3 {f0}:3 {r0}:3 {f0}:1 {ap}:1', 119)
        else:
            play(ba, bh, b, f'{r0}:4 {f0}:2 {t0}:3 {f0}:3 {r0}:1 {ap}:1', 119)

# ---------------- Drums: flowing 6/8 vs 7/8 (2+2+3 and 3+2+2), high variety ----------------
DR = Drums(Q); dh = make_dh(DR)

for b in range(1, NB + 1):
    b0 = BS(b); m = (b - 1) % 4; met = MET(b)
    if b == NB:
        dh(b0, [K_, CRASH], 103); continue
    if INTRO <= b < V1:
        if b in (1, 3): dh(b0, RIDE, 55)
        elif b == 2: dh(b0 + 6 * S, RIDE, 47)
        elif b == 4: dh(b0, RIDE, 63); dh(b0 + 10 * S, SS, 55)
        else:
            for sl in (0, 6): dh(b0 + sl * S, RIDE, 71 if sl == 0 else 55)
            if b % 2 == 1: dh(b0 + 4 * S, RIDE, 47)
            if m == 3: dh(b0 + 10 * S, SS, 63)
        continue
    if OUTRO <= b <= NB:
        if b < OUTRO + 8:
            dh(b0, K_, 79)
            for sl in range(0, 12, 2): dh(b0 + sl * S, RIDE, 79 if sl in (0, 6) else 55)
            dh(b0 + 6 * S, SS, 71)
            if m == 1: dh(b0 + 10 * S, K_, 63)
            elif m == 2: dh(b0 + 4 * S, K_, 55)
            elif m == 3: dh(b0 + 8 * S, K_, 63); dh(b0 + 10 * S, SS, 55)
        elif b == OUTRO + 8: dh(b0, RIDE, 63); dh(b0 + 6 * S, RIDE, 47)
        elif b == OUTRO + 9: dh(b0, RIDE, 55)
        elif b == OUTRO + 10: dh(b0 + 6 * S, RIDE, 47)
        continue
    if met == '6/8':
        # Compound double 6/8 (3+3 = 12 slots)
        for sl in range(0, 12, 2):
            dh(b0 + sl * S, HAT, 87 if sl in (0, 6) else 55)
        dh(b0, [K_, CRASH] if b in (V1, V2) else K_, 103)
        dh(b0 + 6 * S, SS if (V1 <= b < V1 + 8) else SN, 95)
        if m == 1: dh(b0 + 4 * S, K_, 79)
        elif m == 2: dh(b0 + 10 * S, K_, 87)
        elif m == 3:
            dh(b0 + 8 * S, K_, 87)
            dh(b0 + 10 * S, T1, 87); dh(b0 + 11 * S, T2, 95)
        if b % 3 == 0: dh(b0 + 2 * S, OHAT, 63)
    elif met == '7/8a':
        # Additive 7/8 grouped 2+2+3 (slots 0, 4, 8 = 14 slots)
        cym = RIDE if BRG <= b < TRADE else HAT
        for sl in range(0, 14, 2):
            dh(b0 + sl * S, cym, 95 if sl in (0, 4, 8) else 63)
        dh(b0, [K_, CRASH] if b in (C1, C2, BRG) or (m == 0 and b in (C1 + 4, C1 + 8, C2 + 4, C2 + 8)) else K_, 111)
        dh(b0 + 4 * S, SN, 103)
        dh(b0 + 8 * S, K_, 103)
        dh(b0 + 12 * S, SN, 103)
        if m == 1: dh(b0 + 6 * S, K_, 79)
        elif m == 2: dh(b0 + 10 * S, K_, 87)
        elif m == 3:
            dh(b0 + 10 * S, T1, 95); dh(b0 + 12 * S, T2, 103); dh(b0 + 13 * S, T3, 103)
        if b % 5 == 0: dh(b0 + 2 * S, K_, 71)
    else:
        # Regrouped 7/8 (3+2+2 = slots 0, 6, 10 = 14 slots) for Trade & Climax
        for sl in range(0, 14, 2):
            dh(b0 + sl * S, RIDE if CLMX <= b < OUTRO else (HAT if b % 2 == 0 else RIDE), 95 if sl in (0, 6, 10) else 63)
        dh(b0, [K_, CRASH] if (b in (TRADE, CLMX) or (CLMX <= b < OUTRO and m == 0)) else K_, 119)
        dh(b0 + 6 * S, SN, 111)
        dh(b0 + 10 * S, K_, 111)
        if b % 2 == 1: dh(b0 + 4 * S, K_, 87)
        else: dh(b0 + 12 * S, SN, 95)
        if m == 2: dh(b0 + 2 * S, K_, 87)
        elif m == 3:
            dh(b0 + 11 * S, T1, 95); dh(b0 + 12 * S, T2, 103); dh(b0 + 13 * S, T3, 111)

DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Lanterns on the Salt Marsh', TEMPO,
      [(ac, 25, 0, False, 0), (pn, 0, 1, False, 0), (st, 48, 2, False, 0),
       (ba, 35, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2, 3], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
