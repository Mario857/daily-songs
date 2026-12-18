"""Song 04 (2026-12-18): 'Mount Mosor Observatory' - cinematic progressive storytelling ballad in compound 12/8 and aksak 9/8 (2+2+2+3), quarter = 108 BPM (eighth = 216 constant; dotted-quarter = 72 BPM in 12/8), 58 bars (42 x 12/8 + 16 x 9/8) = 3:00.0.
Key: B Aeolian / natural minor (B C# D E F# G A; chords Bm7, Gadd9, D, Asus4, Em7, F#m7 - every open string of DADGAD is in B Aeolian).
Tuning: Acoustic Guitar in DADGAD (D4 A3 G3 D3 A2 D2, high -> low), Piano, Strings Ensemble, Fretless Bass (35), Voice (53), Drums/Percussion (ch 9).
Story: On a freezing December night atop Mount Mosor, young astronomer Elena opens the rusted dome of the old mountain observatory during a rare meteor shower to track a comet her late mentor predicted thirty years ago; when the clouds part at 3 a.m., the tail flares green across the Adriatic sky and she logs its coordinates in his old leather notebook."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from day14kit import make_dh, K_, SN, SS, HAT, OHAT, RIDE, CRASH, T1, T2, T3, Q
from day15kit import spec, sing as vsing, play, chord as cput, drow, S

gpcore.METERS['9/8a'] = (18, 9, 8, [4, 4, 4, 6])   # aksak 9/8 grouped 2+2+2+3

TEMPO = 108
SCALE = [11, 1, 2, 4, 6, 7, 9]          # B C# D E F# G A (B Aeolian)
DADGAD = [62, 57, 55, 50, 45, 38]       # D4 A3 G3 D3 A2 D2 (high -> low)
STD    = [64, 59, 55, 50, 45, 40]
BASSN  = [43, 38, 33, 28]               # 4-string fretless bass
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '04_Mount_Mosor_Observatory_cinematic-prog_B-aeolian_12-8_9-8_DADGAD.gp5')

reset(); SEC = {}
def sec(name, n, meter='12/8'):
    SEC[name] = len(gpcore.BARS) + 1
    section(name, n, meter=meter)

sec('Intro: freezing December dome (12/8)', 4, '12/8')       # 1-4
sec('Verse 1: the rusted shutter (12/8)', 8, '12/8')         # 5-12
sec('Pre-chorus 1: clouds across Mosor (9/8)', 4, '9/8a')    # 13-16
sec('Chorus 1: thirty years in ink (12/8)', 8, '12/8')       # 17-24
sec('Verse 2: his leather notebook (12/8)', 8, '12/8')       # 25-32
sec('Pre-chorus 2: three a.m. break (9/8)', 4, '9/8a')       # 33-36
sec('Trade: comet search (9/8 polymeter)', 8, '9/8a')        # 37-44
sec('Climax: green tail over the Adriatic (12/8)', 8, '12/8')# 45-52
sec('Outro: coordinates logged (12/8)', 6, '12/8')           # 53-58
NB = len(gpcore.BARS); assert NB == 58
INTRO, V1, P1, C1, V2, P2, TRADE, CLMX, OUTRO = SEC.values()

ac = TrackBuilder(DADGAD, 'Acoustic Guitar (DADGAD)')
pn = TrackBuilder(STD, 'Piano')
st = TrackBuilder(STD, 'Strings Ensemble')
ba = TrackBuilder(BASSN, 'Fretless Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')

bh = Hand(ba, 0, 12, 3)
ph = Hand(pn, 0, 15, 5)
V  = Voice(vo, Hand(vo, 0, 14, 5))

# DADGAD voicings (high -> low strings, frets 0-5, all >= 4th above bass, zero internal semitones)
AC_SH = {
    'Bm7':   ac.shape([0, 0, 4, 4, 2, 'x']),   # B2 F#3 B3 A3 D4
    'Gadd9': ac.shape([0, 0, 0, 0, 2, 5]),     # G2 B2 D3 G3 A3 D4
    'D':     ac.shape([4, 0, 'x', 0, 0, 'x']), # A2 D3 A3 F#4
    'Asus4': ac.shape([0, 0, 'x', 2, 0, 'x']), # A2 E3 A3 D4
    'Em7':   ac.shape([0, 2, 0, 2, 2, 2]),     # E2 B2 E3 G3 B3 D4
    'F#m7':  ac.shape([2, 0, 'x', 4, 4, 4]),   # F#2 C#3 F#3 A3 E4
}

# Fingerpicking arpeggio cells (string, fret) for 12/8 (6-note cycle x2) and 9/8 (2+2+2+3)
AC_ARP6 = {
    'Bm7':   [(5, 2), (4, 4), (3, 4), (2, 0), (1, 0), (2, 0)],
    'Gadd9': [(6, 5), (5, 2), (4, 0), (3, 0), (2, 0), (1, 0)],
    'D':     [(5, 0), (4, 0), (2, 0), (1, 4), (2, 0), (4, 0)],
    'Asus4': [(5, 0), (4, 2), (2, 0), (1, 0), (2, 0), (4, 2)],
    'Em7':   [(6, 2), (5, 2), (4, 2), (3, 0), (2, 2), (1, 0)],
    'F#m7':  [(6, 4), (5, 4), (4, 4), (2, 0), (1, 2), (2, 0)],
}

ST_VOI = {
    'Bm7':   ['B3', 'D4', 'F#4'],
    'Gadd9': ['G3', 'B3', 'D4'],
    'D':     ['A3', 'D4', 'F#4'],
    'Asus4': ['A3', 'D4', 'E4'],
    'Em7':   ['G3', 'B3', 'E4'],
    'F#m7':  ['A3', 'C#4', 'F#4'],
}

# Harmony table
H = {}
def set_prog(start, chords):
    for i, ch in enumerate(chords):
        H[start + i] = [(0, ch)]

set_prog(INTRO, ['Bm7', 'Gadd9', 'D', 'Asus4'])
v_8 = ['Bm7', 'Gadd9', 'D', 'Asus4', 'Em7', 'Bm7', 'Gadd9', 'F#m7']
set_prog(V1, v_8)
p_4 = ['Em7', 'F#m7', 'Gadd9', 'Asus4']
set_prog(P1, p_4)
c_8 = ['Gadd9', 'D', 'Bm7', 'Asus4', 'Gadd9', 'D', 'Em7', 'F#m7']
set_prog(C1, c_8)
set_prog(V2, v_8)
set_prog(P2, p_4)
set_prog(TRADE, ['Bm7', 'Bm7', 'Gadd9', 'Gadd9', 'Em7', 'Em7', 'F#m7', 'Asus4'])
set_prog(CLMX, c_8)
set_prog(OUTRO, ['Bm7', 'Gadd9', 'D', 'Asus4', 'Gadd9', 'Bm7'])

# ---------------- Acoustic Guitar (DADGAD): 12/8 fingerpicking, 9/8 aksak strums, Trade answers ----------------
def arp_12_8(bar):
    ch = H[bar][0][1]
    pts = AC_ARP6[ch]
    for i in range(12):
        s_, f = pts[i % 6]
        v = 103 if i in (0, 6) else (87 if i in (3, 9) else 71)
        cput(ac, bar, i * 2, 2, [(s_, f, 'normal')], vel=v, text=(ch if i == 0 else None), ring=True)

def strum_12_8(bar, vel_hi=111):
    # Three loudness levels (111 / 79 / 47) compound quadruple feel
    ch = H[bar][0][1]
    pat = [(0, 4, vel_hi), (4, 2, 47), (6, 4, 79), (10, 2, 47),
           (12, 4, vel_hi), (16, 2, 47), (18, 4, 79), (22, 2, 79)]
    for sl, ln, v in pat:
        cput(ac, bar, sl, ln, AC_SH[ch], vel=v, text=(ch if sl == 0 else None), accent=(v >= 111), ring=True)

def strum_9_8a(bar):
    # Aksak 2+2+2+3 (slots 0, 4, 8, 12..17) with 3 loudness levels
    ch = H[bar][0][1]
    pat = [(0, 4, 111), (4, 2, 79), (6, 2, 47), (8, 4, 111), (12, 4, 111), (16, 2, 79)]
    for sl, ln, v in pat:
        cput(ac, bar, sl, ln, AC_SH[ch], vel=v, text=(ch if sl == 0 else None), accent=(v >= 111), ring=True)

for b in range(1, NB + 1):
    if b == NB:
        cput(ac, b, 0, 24, AC_SH['Bm7'], vel=103, text='Bm7', ring=True)
    elif INTRO <= b < V1 or V1 <= b < P1 or V2 <= b < P2 or OUTRO <= b < NB:
        arp_12_8(b)
    elif P1 <= b < C1 or P2 <= b < TRADE:
        strum_9_8a(b)
    elif C1 <= b < V2:
        strum_12_8(b, 111)
    elif CLMX <= b < OUTRO:
        strum_12_8(b, 119)
    elif TRADE <= b < CLMX:
        # Trade (37-44): Fretless bass leads odd bars (37, 39, 41, 43); DADGAD acoustic answers even bars (38, 40, 42, 44)!
        if (b - TRADE) % 2 == 0:
            # Sparse single ringing chord on beat 1 to leave space for bass solo
            ch = H[b][0][1]
            cput(ac, b, 0, 6, AC_SH[ch], vel=87, text=ch, ring=True)
        else:
            # Acoustic lyrical DADGAD arpeggio answer in 9/8 (2+2+2+3)
            ch = H[b][0][1]
            pts = AC_ARP6[ch]
            for i in range(9):
                s_, f = pts[i % 6]
                v = 111 if i in (0, 2, 4, 6) else 79
                cput(ac, b, i * 2, 2, [(s_, f, 'normal')], vel=v, text=(ch if i == 0 else None), ring=True)

# ---------------- Piano: 4-eighth polymetric ostinato across 9/8 (Polymeter sheet!), 3-against-2 in Climax ----------------
# Safe chord arpeggio pools (4 notes per chord, zero semitone clashes with chord!)
PN_POOL = {
    'Bm7':   ['B3', 'D4', 'F#4', 'A4'],
    'Gadd9': ['G3', 'B3', 'D4', 'A4'],
    'D':     ['D4', 'F#4', 'A4', 'D5'],
    'Asus4': ['A3', 'D4', 'E4', 'A4'],
    'Em7':   ['E4', 'G4', 'B4', 'D5'],
    'F#m7':  ['F#3', 'A3', 'C#4', 'E4'],
}

# Intro & Outro gentle piano echoes
for b in (INTRO + 2, INTRO + 3, OUTRO + 2, OUTRO + 3, OUTRO + 4):
    ch = H[b][0][1]
    p0, p1, p2, p3 = PN_POOL[ch]
    play(pn, ph, b, f'{p2}:6 {p3}:6 {p1}:6 {p2}:6', 79, ring=True)
play(pn, ph, NB, 'B3:24', 79, ring=True)

# Pre-chorus 1, Pre-chorus 2, and Trade (all 9/8 bars!):
# 4-eighth polymetric ostinato looping continuously across 9/8 bars! (4 against 9 polymeter!)
for sec_start, sec_len in ((P1, 4), (P2, 4), (TRADE, 8)):
    step_idx = 0
    for off in range(sec_len):
        b = sec_start + off
        ch = H[b][0][1]
        pool = PN_POOL[ch]
        for eighth in range(9):
            note_name = pool[step_idx % 4]
            vel = 103 if (step_idx % 4 == 0) else 79   # accent every 4 eighths -> audibly drifts across 9/8!
            pn.put(BS(b) + eighth * 2 * S, 2 * S, [ph(note_name)], vel, ring=True)
            step_idx += 1

# Chorus 1: broad dotted-quarter piano chords/arpeggios
for i in range(8):
    b = C1 + i; ch = H[b][0][1]
    p0, p1, p2, p3 = PN_POOL[ch]
    play(pn, ph, b, f'{p0}:6 {p2}:6 {p3}:6 {p1}:6', 95, ring=True)

# Climax (45-52): 3-against-2 cross-rhythm (quarter notes = 4 slots across 12/8 = 6 quarter notes against 4 dotted-quarters!)
for i in range(8):
    b = CLMX + i; ch = H[b][0][1]
    p0, p1, p2, p3 = PN_POOL[ch]
    # 6 even quarter notes (4 slots each) across the 24-slot 12/8 bar -> classic 3-against-2 hemiola!
    play(pn, ph, b, f'{p0}:4 {p1}:4 {p2}:4 {p3}:4 {p2}:4 {p1}:4', 103, ring=True)

# ---------------- Strings Ensemble: lush swells in Choruses, Pre-choruses, and Climax ----------------
sh = Hand(st, 0, 15, 5)
def pad_bar(bar, vel=87):
    ch = H[bar][0][1]
    L = gpcore.BARS[bar - 1]['len']
    notes = [sh(m) for m in ST_VOI[ch]]
    # Ensure distinct strings
    used = set(); clean = []
    for m in ST_VOI[ch]:
        mm = N(m)
        cands = [(k + 1, mm - t) for k, t in enumerate(st.tuning) if 0 <= mm - t <= 15 and (k + 1) not in used]
        s_, f = min(cands, key=lambda x: x[1])
        used.add(s_); clean.append((s_, f, 'normal'))
    cput(st, bar, 0, L, clean, vel=vel, ring=True)

for b in list(range(P1, P1 + 4)) + list(range(C1, C1 + 8)) + list(range(P2, P2 + 4)) + list(range(CLMX, CLMX + 8)) + [OUTRO, OUTRO + 1, NB]:
    pad_bar(b, vel=(103 if CLMX <= b < OUTRO else (87 if C1 <= b < V2 else 79)))

# ---------------- Vocal Melody & Original Lyrics (Elena at Mount Mosor Observatory) ----------------
# Safe tones per chord:
# Bm7: B, D, F#, A, E (avoid C#, G)
# Gadd9: G, A, B, D, E (avoid F#, C#)
# D: D, E, F#, A, B (avoid C#, G)
# Asus4: A, B, D, E, F# (avoid C#, G)
# Em7: E, G, A, B, D (avoid F#, C#)
# F#m7: F#, A, B, C#, E (avoid D, G)

# Verse 1 (5-12, 12/8 = 24 slots per bar)
vsing(V, V1,     'B4:2 A4:2 F#4:2 D4:2 F#4:2 A4:2 B4:6 r:6', 'Freez-ing wind on Mo-sor peak')
vsing(V, V1 + 1, 'G4:2 A4:2 B4:2 D5:2 B4:2 A4:2 G4:6 r:6', 'E-le-na cranks the old dome')
vsing(V, V1 + 2, 'A4:2 F#4:2 D4:2 F#4:2 A4:2 F#4:2 D4:6 r:6', 'rus-ted shut-ters groan a-part')
vsing(V, V1 + 3, 'E4:6 D4:6 A4:6 r:6', 'stars pour in')
vsing(V, V1 + 4, 'G4:2 B4:2 E5:2 D5:2 B4:2 G4:2 B4:6 r:6', 'Me-teors streak the win-ter black')
vsing(V, V1 + 5, 'B4:2 A4:2 F#4:2 D4:2 F#4:2 A4:2 F#4:6 r:6', 'lens points south a-cross the ridge')
vsing(V, V1 + 6, 'G4:2 A4:2 B4:2 D5:2 B4:2 A4:2 B4:6 r:6', 'search-ing for the com-et path')
vsing(V, V1 + 7, 'C#5:6 A4:6 F#4:6 r:6', 'he once drew')

# Pre-chorus 1 (13-16, 9/8 = 18 slots per bar, aksak 2+2+2+3)
vsing(V, P1,     'E4:2 G4:2 B4:4 D5:4 B4:6', 'Clouds drift slow and grey')
vsing(V, P1 + 1, 'C#5:2 A4:2 F#4:4 A4:4 E4:6', 'hid-ing half the sky')
vsing(V, P1 + 2, 'G4:2 B4:2 D5:4 B4:4 A4:6', 'clock ticks past two now')
vsing(V, P1 + 3, 'A4:4 D5:4 E5:4 r:6', 'wait for light')

def sing_chorus(bar, end_line):
    vsing(V, bar,     'G4:2 B4:2 D5:2 B4:2 A4:2 B4:2 G4:6 r:6', 'Thir-ty years in fad-ed ink')
    vsing(V, bar + 1, 'F#4:2 A4:2 D5:2 A4:2 F#4:2 A4:2 F#4:6 r:6', 'men-tors hand still guides her eye')
    vsing(V, bar + 2, 'B4:2 D5:2 F#5:2 D5:2 B4:2 A4:2 B4:6 r:6', 'o-ver Mo-sors fro-zen stone')
    vsing(V, bar + 3, 'E5:6 D5:6 A4:6 r:6', 'keep the watch')
    vsing(V, bar + 4, 'G4:2 B4:2 D5:2 E5:2 D5:2 B4:2 G4:6 r:6', 'Through the glass a faint green flare')
    vsing(V, bar + 5, 'F#4:2 A4:2 D5:2 F#4:2 A4:2 F#4:2 D4:6 r:6', 'breaks a-cross the cold sea dark')
    vsing(V, bar + 6, 'E4:2 G4:2 B4:2 D5:2 B4:2 G4:2 B4:6 r:6', 'right where he said it would burn')
    vsing(V, bar + 7, 'C#5:6 A4:6 F#4:6 r:6', end_line)

sing_chorus(C1, 'right on time')

# Verse 2 (25-32)
vsing(V, V2,     'B4:2 A4:2 F#4:2 D4:2 F#4:2 A4:2 B4:6 r:6', 'Lea-ther note-book by her hand')
vsing(V, V2 + 1, 'G4:2 A4:2 B4:2 D5:2 B4:2 A4:2 G4:6 r:6', 'mar-gins filled with pen-cil arcs')
vsing(V, V2 + 2, 'A4:2 F#4:2 D4:2 F#4:2 A4:2 F#4:2 D4:6 r:6', 'num-bers writ-ten long a-go')
vsing(V, V2 + 3, 'E4:6 D4:6 A4:6 r:6', 'wait-ing here')
vsing(V, V2 + 4, 'G4:2 B4:2 E5:2 D5:2 B4:2 G4:2 B4:6 r:6', 'Frost climbs up the cop-per tube')
vsing(V, V2 + 5, 'B4:2 A4:2 F#4:2 D4:2 F#4:2 A4:2 F#4:6 r:6', 'breath hangs white in red lamp glow')
vsing(V, V2 + 6, 'G4:2 A4:2 B4:2 D5:2 B4:2 A4:2 B4:6 r:6', 'then the north wind clears the ridge')
vsing(V, V2 + 7, 'C#5:6 A4:6 F#4:6 r:6', 'at three sharp')

# Pre-chorus 2 (33-36, 9/8)
vsing(V, P2,     'E4:2 G4:2 B4:4 D5:4 B4:6', 'Veil of cloud parts wide')
vsing(V, P2 + 1, 'C#5:2 A4:2 F#4:4 A4:4 E4:6', 'sea shines far be-low')
vsing(V, P2 + 2, 'G4:2 B4:2 D5:4 B4:4 A4:6', 'there a-bove the wave')
vsing(V, P2 + 3, 'A4:4 D5:4 E5:4 r:6', 'em-rald fire')

# Climax / Final Chorus (45-52)
sing_chorus(CLMX, 'logged in ink')

# Outro quiet coda line (53-55)
vsing(V, OUTRO,     'B4:6 A4:6 F#4:6 r:6', 'Dome rolls shut')
vsing(V, OUTRO + 1, 'G4:6 B4:6 D5:6 r:6', 'stars stay bright')
vsing(V, OUTRO + 2, 'A4:6 F#4:6 D4:6 r:6', 'found at last')

# ---------------- Fretless Bass: lyrical line + 9/8 Trade solo ----------------
ROOT  = {'Bm7': 'B1', 'Gadd9': 'G1', 'D': 'D2', 'Asus4': 'A1', 'Em7': 'E1', 'F#m7': 'F#1'}
FIFTH = {'Bm7': 'F#1','Gadd9': 'D2', 'D': 'A1', 'Asus4': 'E1', 'Em7': 'B1', 'F#m7': 'C#2'}
COLR  = {'Bm7': 'A1', 'Gadd9': 'B1', 'D': 'F#1','Asus4': 'D2', 'Em7': 'G1', 'F#m7': 'A1'}

for b in range(1, NB + 1):
    ch = H[b][0][1]
    r0, f0, c0 = ROOT[ch], FIFTH[ch], COLR[ch]
    if b == NB:
        play(ba, bh, b, 'B1:24', 95)
    elif INTRO <= b < V1:
        if b >= INTRO + 1:
            play(ba, bh, b, f'{r0}:12 {f0}:6 {c0}:6', 87)
    elif TRADE <= b < CLMX:
        # Trade (37-44): Fretless bass LEADS odd bars (37, 39, 41, 43) with lyrical 9/8 (2+2+2+3) melody!
        if (b - TRADE) % 2 == 0:
            play(ba, bh, b, f'{r0}:4 {f0}:2 {c0}:2 {r0}:4 {c0}:2 {f0}:4', 111)
        else:
            # Supports acoustic answer with spacious sustained tones
            play(ba, bh, b, f'{r0}:8 r:4 {f0}:6', 95)
    elif P1 <= b < C1 or P2 <= b < TRADE:
        # Aksak 9/8 (2+2+2+3): roots + lyrical fills
        play(ba, bh, b, f'{r0}:4 {f0}:4 {c0}:4 {r0}:4 {f0}:2', 103)
    elif V1 <= b < P1 or V2 <= b < P2:
        # 12/8 verses: singing fretless bass leaving space
        play(ba, bh, b, f'{r0}:6 r:4 {f0}:2 {c0}:6 {f0}:4 {r0}:2', 95)
    elif CLMX <= b < OUTRO:
        # Climax 12/8: locks with 3-against-2 hemiola feel on second half!
        play(ba, bh, b, f'{r0}:6 {f0}:6 {r0}:4 {c0}:4 {f0}:4', 111)
    elif C1 <= b < V2:
        play(ba, bh, b, f'{r0}:6 {f0}:4 {c0}:2 {r0}:6 {f0}:6', 103)
    else:
        play(ba, bh, b, f'{r0}:12 {f0}:12', 87)

# ---------------- Drums / Percussion: compound 12/8, aksak 9/8 (2+2+2+3), and 3-against-2 Climax ----------------
DR = Drums(Q); dh = make_dh(DR)
for b in range(1, NB + 1):
    b0 = BS(b)
    if b == NB:
        dh(b0, [K_, CRASH], 95)
        continue
    meter = gpcore.BARS[b - 1]['meter']
    m = (b - 1) % 4

    if meter == '9/8a':
        # Aksak 2+2+2+3 (slots 0, 4, 8, 12..17)
        if TRADE <= b < CLMX and (b - TRADE) % 2 == 0:
            # Under fretless bass solo: subtle ride + rimshot + floor tom pulse
            dh(b0 + 0 * S, [K_, RIDE], 95)
            dh(b0 + 4 * S, [RIDE], 79)
            dh(b0 + 8 * S, [SS, RIDE], 95)
            dh(b0 + 12 * S, [K_, T3], 95)
            dh(b0 + 16 * S, [RIDE], 71)
        else:
            dh(b0 + 0 * S, [K_, CRASH if m == 0 else RIDE], 111)
            dh(b0 + 4 * S, [K_ if m % 2 else HAT, RIDE], 87)
            dh(b0 + 8 * S, [SN, RIDE], 111)
            dh(b0 + 12 * S, [K_, RIDE], 103)
            dh(b0 + 14 * S, [T2 if m == 3 else RIDE], 87)
            dh(b0 + 16 * S, [SN if m == 3 else RIDE], 95)
    else:
        # 12/8 (24 slots = 4 dotted-quarter beats at slots 0, 6, 12, 18)
        if INTRO <= b < V1:
            if b >= INTRO + 2:
                dh(b0, [RIDE, K_], 79)
                dh(b0 + 6 * S, [RIDE], 63)
                dh(b0 + 12 * S, [RIDE, SS], 79)
                dh(b0 + 18 * S, [RIDE], 63)
        elif OUTRO <= b < NB:
            if b < NB - 1:
                dh(b0, [RIDE, K_], 79)
                if b % 2 == 0: dh(b0 + 6 * S, [RIDE], 63)
                dh(b0 + 12 * S, [RIDE, SS if b < NB - 2 else T3], 79)
        elif CLMX <= b < OUTRO:
            # Climax: 3-against-2 hemiola accents (crash/ride on 0, 4, 8, 12, 16, 20) over 12/8 backbeat!
            dh(b0 + 0 * S, [K_, CRASH if m in (0, 2) else RIDE], 119)
            dh(b0 + 4 * S, [RIDE if m % 2 == 0 else OHAT], 95)
            dh(b0 + 6 * S, [SN], 111)
            dh(b0 + 8 * S, [K_, RIDE], 103)
            dh(b0 + 12 * S, [K_, CRASH if m == 1 else RIDE], 111)
            dh(b0 + 16 * S, [RIDE], 95)
            dh(b0 + 18 * S, [SN], 119)
            dh(b0 + 20 * S, [K_, RIDE], 103)
            if m == 3:
                dh(b0 + 18 * S, [SN], 119); dh(b0 + 20 * S, [T1], 103); dh(b0 + 22 * S, [T2, T3], 111)
        elif C1 <= b < V2:
            # Sweeping compound 12/8 rock ballad groove
            for sl in range(0, 24, 2):
                dh(b0 + sl * S, RIDE, 95 if sl % 6 == 0 else 63)
            if m == 0: dh(b0, CRASH, 111)
            for sl in ([0, 10, 12] if m % 2 == 0 else [0, 4, 10, 12, 22]):
                dh(b0 + sl * S, K_, 111)
            dh(b0 + 6 * S, SN, 111)
            dh(b0 + 18 * S, SN, 111)
            if m == 3:
                dh(b0 + 20 * S, T1, 95); dh(b0 + 22 * S, T2, 103)
        else:
            # Verses: delicate 12/8 groove with cross-stick (V1) or snare (V2)
            for sl in range(0, 24, 2):
                dh(b0 + sl * S, HAT, 87 if sl % 6 == 0 else 55)
            for sl in ([0, 10, 12] if m % 2 == 0 else [0, 12, 22]):
                dh(b0 + sl * S, K_, 95)
            back = SS if V1 <= b < P1 else SN
            dh(b0 + 6 * S, back, 95)
            dh(b0 + 18 * S, back, 103)
            if m == 3:
                dh(b0 + 20 * S, T2, 87); dh(b0 + 22 * S, T3, 95)

DR.flush(dr, gpcore.cursor * 105)

write(OUT, 'Mount Mosor Observatory', TEMPO,
      [(ac, 25, 0, False, 0), (pn, 0, 1, False, 0), (st, 48, 2, False, 0),
       (ba, 35, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2, 3], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
