"""Song 03 (2026-12-23): 'Chess Clock in the Park' - head-nodding Afro-funk / neo-soul storytelling rap groove in B Dorian.
96 BPM, 4/4 throughout, 72 bars = 288 beats = 3:00.0.
Key: B Dorian (B C# D E F# G# A; G# = Dorian 6th, heard in E9). Palette: Bm7, E9, A6 (Amaj7 colour without the G#/A rub),
D6add9 (Dmaj7 colour without the C#/D rub), F#m7, C#m7. Every chord has a semitone-free 'safe set' so no rubs can occur.
Tracks: Clean Electric Guitar (27, frets 7-11), Rhodes Electric Piano (4), Vibraphone (11), Pocket Funk Bass (33), Voice (53), Drums.
Docs:
- Sixteenth-Note Permutations: guitar chop cells built from one-beat permutations ('..X-', '.m.x', 'd.m.') displaced to off-beats,
  16th/8th rap flow cells in the verses.
- Real Rhythm Guitar (Lizzio, Lesson 3 Accents / muting): accented upbeat chops vs soft partial double-stops, dead-note chucks at 111/79/47.
- Polymeter ('Three Against Four'): Vibraphone hook placed every 3 sixteenths (dotted 8ths) for 3 bars = 16 groups, with a 4-note
  pitch cycle; bar 4 of each phrase is the bass's answer (call-and-response). Small doses of 3:4 in verses.
- Slow Triplets: quarter-note-triplet vocal lines + vibe answers in the Bridge.
Story: Retiro Park, Madrid - retired watchmaker Don Esteban plays two-euro blitz against cocky students, slapping the brass clock
in time with a boombox, until a quiet twelve-year-old sacrifices her rook, traps his queen with three seconds left and wins his grinning handshake."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Drums, Voice, write, BS
from day15kit import drow
from day23kit import Harm, Win, flow, audit, S
from theory import parse_chord

TEMPO = 96
SCALE = [11, 1, 2, 4, 6, 8, 9]
STD = [64, 59, 55, 50, 45, 40]; BASSN = [43, 38, 33, 28]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '03_Chess_Clock_in_the_Park_afro-funk-rap_B-dorian_standard.gp5')

reset(); SEC = {}
def sec(name, n):
    SEC[name] = len(gpcore.BARS) + 1; section(name, n, meter='4/4')
sec('Intro: boombox under the plane trees', 4)            # 1-4
sec('Hook 1: slap the brass clock', 8)                    # 5-12
sec('Verse 1: Don Esteban holds court (16th flow)', 16)   # 13-28
sec('Hook 2: slap the brass clock', 8)                    # 29-36
sec('Verse 2: the quiet girl sits down', 16)              # 37-52
sec('Bridge: the rook sacrifice (quarter-note triplets)', 8)  # 53-60
sec('Hook 3: the grinning handshake', 8)                  # 61-68
sec('Outro: pigeons and plane trees', 4)                  # 69-72
assert len(gpcore.BARS) == 72
INTRO, HK1, V1, HK2, V2, BRG, HK3, OUTRO = SEC.values()
HOOKS = (HK1, HK2, HK3)

harm = Harm({'Bm7': ['B', 'D', 'E', 'F#', 'A'], 'E9': ['E', 'F#', 'G#', 'B', 'D'], 'A6': ['A', 'C#', 'E', 'F#', 'B'],
             'D6add9': ['D', 'E', 'F#', 'A', 'B'], 'F#m7': ['F#', 'A', 'B', 'C#', 'E'], 'C#m7': ['C#', 'E', 'F#', 'G#', 'B']})
HOOKP = ['Bm7', 'E9', 'A6', 'D6add9', 'Bm7', 'E9', 'F#m7', 'E9']
VERSEP = ['Bm7', 'Bm7', 'E9', 'E9', 'Bm7', 'Bm7', 'C#m7', 'E9', 'D6add9', 'D6add9', 'A6', 'A6', 'F#m7', 'F#m7', 'E9', 'E9']
BRGP = ['D6add9', 'C#m7', 'Bm7', 'A6', 'D6add9', 'C#m7', 'F#m7', 'E9']
harm.set(INTRO, ['Bm7', 'E9', 'Bm7', 'E9'])
for h in HOOKS: harm.set(h, HOOKP)
harm.set(V1, VERSEP); harm.set(V2, VERSEP); harm.set(BRG, BRGP); harm.set(OUTRO, ['Bm7', 'E9', 'Bm7', 'Bm7'])
LABEL = {'Bm7': 'Bm7', 'E9': 'E9', 'A6': 'A6 (Amaj7 colour)', 'D6add9': 'D6/9 (Dmaj7 colour)', 'F#m7': 'F#m7', 'C#m7': 'C#m7'}

gt = TrackBuilder(STD, 'Clean Electric Guitar'); rh = TrackBuilder(STD, 'Rhodes Electric Piano')
vb = TrackBuilder(STD, 'Vibraphone'); ba = TrackBuilder(BASSN, 'Pocket Funk Bass')
vo = TrackBuilder(STD, 'Voice'); dr = TrackBuilder([0] * 6, 'Drums')
gw = Win(gt, 7, 11, opens=False); rw = Win(rh, 2, 6, opens=False); vw = Win(vb, 10, 14, opens=False)
bw = Win(ba, 0, 4); V = Voice(vo, Win(vo, 3, 7, opens=False))

GV = {'Bm7': ['D5', 'A4', 'F#4'], 'E9': ['D5', 'G#4', 'E4'], 'A6': ['C#5', 'F#4', 'E4'],
      'D6add9': ['B4', 'F#4', 'D4'], 'F#m7': ['C#5', 'F#4', 'E4'], 'C#m7': ['B4', 'G#4', 'E4']}
RV = {'Bm7': ['F#3', 'A3', 'D4'], 'E9': ['G#3', 'D4', 'F#4'], 'A6': ['F#3', 'A3', 'C#4'],
      'D6add9': ['F#3', 'B3', 'E4'], 'F#m7': ['A3', 'C#4', 'F#4'], 'C#m7': ['G#3', 'B3', 'E4']}
BROOT = {11: 35, 4: 28, 9: 33, 2: 38, 6: 30, 1: 37}

# ---------------- guitar: rotated off-beat 16th chops (X=chord 111, x=double-stop 79, D/d/m=dead chucks 111/79/47) ----------------
G_HOOK = ['..X-.m.x..X-d.m.', '..X-.m.x..X-d.m.', '..X-.m.x.D..x-.m', '.X.m..x..X.m....']
G_VERSE = ['....m.x-....D.x-', '..x-....m.x-....', '....m.x-....D.x-', '.m..d...x-..m.X.']
G_BRIDGE = ['....X---........', '........x-..m...']
def gtr_bar(bar, pat):
    ch = harm.H[bar]; full = gw.chord(GV[ch]); top = full[:2]; b0 = BS(bar); first = True
    for i, c in enumerate(pat):
        if c in '.-': continue
        j = i + 1
        while j < len(pat) and pat[j] == '-': j += 1
        if c == 'X': nt, v = full, 111
        elif c == 'x': nt, v = top, 79
        else: nt, v = [(s_, f, 'dead') for s_, f, _ in full], {'D': 111, 'd': 79, 'm': 47}[c]
        e = gt.put(b0 + i * S, (j - i) * S, nt, v, stacc=c in 'Ddm')
        if first and c in 'Xx': e['text'] = LABEL[ch]; first = False

# ---------------- bass ----------------
def bnote(tok, ch, pos):
    r = BROOT[parse_chord(ch)[0]]
    return {'R': r, '5': r + 7, 'O': r + 12 if r + 12 <= 47 else r + 7}.get(tok) or harm.snap(r + 3, pos, 28, 47)
B_A = [(0, 3, 'R', 111), (3, 1, 'd', 47), (6, 2, 'O', 79), (8, 2, '5', 111), (10, 1, 'd', 47), (11, 2, 'R', 79), (14, 2, 'P', 79)]
B_B = [(0, 4, 'R', 111), (6, 1, 'd', 47), (7, 3, '5', 79), (10, 2, 'O', 111), (13, 1, 'P', 79), (14, 2, '5', 79)]
B_V = [(0, 6, 'R', 111), (7, 1, 'd', 47), (8, 3, '5', 79), (12, 1, 'd', 47), (14, 2, 'P', 79)]
B_V2 = [(0, 3, 'R', 111), (3, 3, 'O', 79), (8, 4, '5', 111), (13, 1, 'd', 47), (14, 2, 'R', 79)]
B_ANS = [(0, 2, 'R', 111), (2, 1, 'd', 47), (3, 1, '5', 79), (4, 2, 'O', 111), (6, 1, 'P', 79), (7, 1, '5', 79), (8, 2, 'R', 111),
         (10, 1, 'd', 47), (11, 1, 'P', 79), (12, 2, 'O', 111), (14, 1, '5', 79), (15, 1, 'P', 79)]
B_BRG = [(0, 8, 'R', 111), (8, 2, 'd', 47), (10, 4, '5', 79), (14, 2, 'P', 79)]
B_END = [(0, 16, 'R', 111)]
def bass_bar(bar, pat):
    ch = harm.H[bar]; b0 = BS(bar)
    for sl, ln, tok, vel in pat:
        pos = b0 + sl * S
        if tok == 'd':
            n = bw(BROOT[parse_chord(ch)[0]]); ba.put(pos, ln * S, [(n[0], n[1], 'dead')], vel)
        else:
            ba.put(pos, ln * S, [bw(bnote(tok, ch, pos))], vel)

# ---------------- Rhodes, Vibraphone ----------------
def rh_bar(bar, hits):
    ch = harm.H[bar]; vs = rw.chord(RV[ch])
    for sl, ln, v in hits: rh.put(BS(bar) + sl * S, ln * S, vs, v)
R_HOOK = [(0, 6, 79), (10, 6, 79)]; R_VERSE = [(0, 10, 79), (14, 2, 47)]; R_PAD = [(0, 16, 79)]
HOOKCYC = ['F#5', 'D5', 'B4', 'E5']
def vibe_hook(bar):          # 3 bars = 48 sixteenths = 16 dotted-8th groups (3-against-4 polymeter)
    b0 = BS(bar)
    for k in range(16):
        pos = b0 + k * 3 * S
        vb.put(pos, 2 * S, [vw(harm.snap(HOOKCYC[k % 4], pos, 64, 78))], 111 if k % 4 == 0 else 79)
def vibe_dose(bar):          # small dose of 3:4 on beats 3-4
    for k, sl in enumerate((8, 11, 14)):
        pos = BS(bar) + sl * S
        vb.put(pos, 2 * S, [vw(harm.snap(HOOKCYC[k], pos, 64, 78))], 79 if k else 111)

# ---------------- arrangement ----------------
for i in range(4):                                     # Intro
    b = INTRO + i
    rh_bar(b, R_PAD)
    if i >= 2: gtr_bar(b, G_HOOK[0 if i == 2 else 3])
    bass_bar(b, B_ANS if i == 3 else B_V)
vibe_hook(INTRO)
for h in HOOKS:
    for i in range(8):
        b = h + i
        gtr_bar(b, G_HOOK[i % 4]); rh_bar(b, R_HOOK)
        bass_bar(b, B_ANS if i % 4 == 3 else (B_A if i % 2 == 0 else B_B))
    vibe_hook(h); vibe_hook(h + 4)
for v in (V1, V2):
    for i in range(16):
        b = v + i
        gtr_bar(b, G_VERSE[i % 4]); rh_bar(b, R_VERSE)
        bass_bar(b, B_V if i % 2 == 0 else B_V2)
        if i % 4 == 3: vibe_dose(b)
for i in range(8):
    b = BRG + i
    gtr_bar(b, G_BRIDGE[i % 2]); rh_bar(b, R_PAD); bass_bar(b, B_BRG)
for i in range(4):
    b = OUTRO + i
    rh_bar(b, R_PAD if i < 3 else [(0, 16, 47)])
    if i < 3: gtr_bar(b, G_HOOK[i])
    bass_bar(b, B_END if i == 3 else B_A)
vibe_hook(OUTRO)

# ---------------- voice ----------------
LO, HI = 55, 71
HOOK_TXT = ['Slap the brass clock, tick-tock in the shade,', 'two eu-ros on the ta-ble where the stu-dents get played,',
            'plane trees sway-in, box-y bass in the park,', 'Don Es-te-ban moves be-fore the twi-light gets dark.']
HOOK3_TXT = HOOK_TXT[:2] + ['old man stands up grin-nin, shakes her hand in the park,', 'Don Es-te-ban bows be-fore the twi-light gets dark.']
V1_TXT = ['Sun on the gra-vel, Re-ti-ro at noon,', 'old Don Es-te-ban hum-ming a bo-le-ro tune,',
          'used to fix watch-es on Cal-le Ma-yor,', 'now he fix-es stu-dents who think they can score,',
          'five min-ute blitz, two eu-ros a game,', 'cock-y kids with phones and they all play the same,',
          'he slaps the brass but-ton right on the snare,', 'box-y boom-box knock-in, pi-geons in the air.']
V2_TXT = ['Then a qui-et girl, twelve, with a yel-low scarf,', 'sits down slow while the col-lege boys laugh,',
          'she dont say a word, just sets up the board,', 'pawn to e four, and the old man is floored,',
          'she trades in the cen-ter, she cas-tles a-way,', 'his queen gets greed-y on the edge of the fray,',
          'clock keeps tick-ing like a hi-hat in time,', 'whole crowd lean-ing in to the end of the line.']
BR_TXT = ['she sac-ri-fic-es the rook', 'his greed-y queen grabs the bait', 'three sec-onds left on the brass', 'knight to f six, queens locked down']
C_HOOK = ['F#4', 'A4', 'B4', 'A4', 'F#4', 'E4', 'F#4', 'D4']
C_V1 = ['F#4', 'F#4', 'E4', 'D4', 'E4', 'F#4', 'A4', 'F#4', 'E4', 'D4']
C_V2 = ['D4', 'E4', 'F#4', 'F#4', 'A4', 'F#4', 'E4', 'D4', 'B3']
C_BR = ['B4', 'A4', 'F#4', 'A4', 'B4', 'A4', 'F#4']
def two_bar(b): return BS(b) + 32 * S
for h in HOOKS:
    for k, txt in enumerate(HOOK3_TXT if h == HK3 else HOOK_TXT):
        b = h + 2 * k; flow(V, harm, BS(b), txt, [210, 210, 105, 105, 210], C_HOOK, LO, HI, 420, two_bar(b) - 2 * S)
for k, txt in enumerate(V1_TXT):
    b = V1 + 2 * k; flow(V, harm, BS(b), txt, [210, 105, 105, 210, 210, 105, 105], C_V1, LO, HI, 420, two_bar(b) - 2 * S)
for k, txt in enumerate(V2_TXT):
    b = V2 + 2 * k; flow(V, harm, BS(b) + 2 * S, txt, [105, 105, 210, 210, 105, 105, 210], C_V2, LO, HI, 420, two_bar(b) - 2 * S)
for k, txt in enumerate(BR_TXT):        # quarter-note triplets: 6 x q3 + a 2-q3 last note, vibe answers in q3
    b = BRG + 2 * k; end = flow(V, harm, BS(b), txt, [280], C_BR, LO, HI, 560, two_bar(b))
    for j in range(4):
        pos = end + j * 280
        vb.put(pos, 280, [vw(harm.snap(['B4', 'D5', 'F#5', 'E5'][j], pos, 64, 78))], 111 if j == 0 else 79, grid='trip')

audit(harm, [gt, rh, vb, ba, vo], ba)

# ---------------- drums ----------------
DR = Drums(420)
KICKS = ['x.....x...x.....', 'x......x..x...o.', 'x.....x.o.....x.', 'x..o......x.....']
FILLS = {HK1: {48: '........x.x.....', 45: '............x.x.', 41: '..............x.'},
         V1: {38: '....x.......g.go', 48: '.............x..', 41: '..............x.'},
         HK2: {48: '............xx..', 45: '..............xx', 36: 'x...........x...'},
         V2: {38: '....x...g.g.g.go', 45: '............x...', 41: '..............xx'},
         BRG: {37: '....x.......', 48: '........o.o.o.o.', 41: '..............xx'},
         HK3: {38: 'x.x.x.x.....', 48: '............x...', 45: '.............x..', 41: '..............x.'},
         INTRO: {37: '....x.......', 45: '..........o.o.x.'}}
def sec_of(b): return max(s for s in SEC.values() if s <= b)
NEXT = {INTRO: HK1, HK1: V1, V1: HK2, HK2: V2, V2: BRG, BRG: HK3, HK3: OUTRO}
for b in range(1, 73):
    s0 = sec_of(b); i = b - s0; nxt = NEXT.get(s0); last = nxt is not None and b == nxt - 1
    if s0 == INTRO:
        drow(DR, b, {42: 'h.g.h.g.h.g.h.gh' if i % 2 else 'h.g.h.g.h.g.h.g.', 37: '....o.......o...' if i < 2 else '....o..g....o...',
                     36: 'o.........o.....' if i < 2 else KICKS[i]})
    elif s0 in HOOKS:
        hats = 'x.o.x.o.x.o.x.X.' if i % 4 != 3 else 'xgoxxgoxxgoxxgox'
        if s0 == HK3: hats = 'xgogxgogxgogxgoX'
        drow(DR, b, {42: hats, 36: KICKS[(i + (1 if s0 == HK2 else 0)) % 4], 38: '....x.......x...' if s0 != HK3 else '....X.......X...',
                     39: '....x.......x...' if s0 != HK1 else '............x...'})
        if i % 2: drow(DR, b, {38: '.......g......g.'})
    elif s0 in (V1, V2):
        hat = 'o.h.o.h.o.h.o.h.' if s0 == V1 else 'o.hgo.h.o.hgo.h.'
        drow(DR, b, {42: hat, 36: KICKS[(i * 3) % 4], 38: '....x.......x...'})
        if i % 2 == 1: drow(DR, b, {38: '.g.....g..g.....'})
        if i % 4 == 2: drow(DR, b, {46: '..............o.'})
    elif s0 == BRG:
        drow(DR, b, {51: 'o.h.o.h.o.h.o.h.' if i % 2 == 0 else 'o.hgo.h.o.hgo.hg', 36: 'x.......x.o.....' if i % 2 == 0 else 'x......o....x...',
                     37: '........x.......'})
    else:
        drow(DR, b, {42: 'h.g.h.g.h.g.h.g.' if i < 3 else 'h...............', 36: KICKS[i] if i < 3 else 'x...............',
                     38: '....o.......o...' if i < 3 else '................'})
    if b in (1, HK1, V1, HK2, V2, BRG, HK3, OUTRO): drow(DR, b, {49: 'x...............'})
    if last: drow(DR, b, FILLS[s0])
    elif s0 in (V1, V2) and i == 7: drow(DR, b, {45: '............o...', 41: '..............o.'})
DR.flush(dr, gpcore.cursor * 105)

H = {b: [(0, c)] for b, c in harm.H.items()}
write(OUT, 'Chess Clock in the Park', TEMPO,
      [(gt, 27, 0, False, 0), (rh, 4, 1, False, 0), (vb, 11, 2, False, 0), (ba, 33, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()), extra_cfg=dict(bass_track=4, rhythm_tracks=[1, 2, 3], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count)
