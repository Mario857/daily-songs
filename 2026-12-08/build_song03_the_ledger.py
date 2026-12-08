"""Song 03 (2026-12-08): 'The Ledger' - dusty soul/jazz-rap groove (rapped storytelling verses, sung hook) with a
5-against-4 POLYMETER bridge. G# natural minor (G# A# B C# D# E F#), 88 BPM, 4/4, 66 bars = 3:00.0.
Clean guitar in drop Db (Db Ab Db Gb Bb Eb; the open Ab string is the root), Rhodes, 4-string drop Db bass.
Story: a boy watches his family pawn his grandmother's walnut radio for rent, mows lawns and washes cars for a
hundred and three days, writes every dollar in a notebook ledger, and the pawnbroker, who kept it on the back shelf
for him, tears up the ticket; the radio hums again in grandma's kitchen.
Engine: plain sixteenth-slot grid (gpcore.render), no tuplets."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day08kit import N, Hand, Drums, Voice, write

TEMPO = 88
SCALE = [8, 10, 11, 1, 3, 4, 6]
GTR = [63, 58, 54, 49, 44, 37]          # drop Db (high to low): Eb Bb Gb Db Ab Db
BASS = [42, 37, 32, 25]                 # 4-string drop Db: Gb Db Ab Db
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '03_The_Ledger_jazz-rap_G-sharp-minor_dropDb.gp5')
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro (ledger motif)', 4)                 # 1
sec('Verse 1 (rap: the radio goes)', 8)        # 5
sec('Hook 1', 8)                               # 13
sec('Verse 2 (rap: lawns and cars)', 8)        # 21
sec('Hook 2', 8)                               # 29
sec('Bridge: 5-beat bass vs 4-beat keys (polymeter)', 10)   # 37
sec('Verse 3 (rap: bringing it home)', 8)      # 47
sec('Hook 3', 8)                               # 55
sec('Outro (radio on)', 4)                     # 63
NB = len(gpcore.BARS); assert NB == 66
INTRO, V1, HK1, V2, HK2, BR, V3, HK3, OUTRO = SEC.values()
def bs(bar): return gpcore.BARS[bar - 1]['start']

H = {}
def setH(b0, lst):
    for i, c in enumerate(lst): H[b0 + i] = [(0, c)]
LOOP = ['G#m9', 'Emaj7', 'B', 'F#']               # i - bVI - bIII - bVII
HOOK_H = ['Emaj7', 'F#', 'D#m7', 'G#m9'] * 2
setH(INTRO, ['G#m9'] * 4)
for b0 in (V1, V2, V3): setH(b0, LOOP * 2)
for b0 in (HK1, HK2, HK3): setH(b0, HOOK_H)
setH(BR, ['G#m9'] * 10); setH(OUTRO, ['G#m9', 'Emaj7', 'F#', 'G#m9'])
assert len(H) == NB
import theory
theory.FORMULA['m9'] = [0, 3, 7, 10, 14]
ROOT = {'G#m9': 8, 'Emaj7': 4, 'B': 11, 'F#': 6, 'D#m7': 3}
def ch(bar): return H[bar][0][1]

gt = TrackBuilder(GTR, 'Clean Guitar (drop Db)')
rh = TrackBuilder(GTR, 'Rhodes')
ba = TrackBuilder(BASS, 'Bass (drop Db)')
vo = TrackBuilder(GTR, 'Voice (rap + hook)')
dr = TrackBuilder([0] * 6, 'Drums')
bh = Hand(ba, 0, 12, 2); rhh = Hand(rh, 0, 19, 7)
V = Voice(vo, Hand(vo, 0, 14, 3))

# guitar voicings (string, fret), high string = 1. b3 and 9 kept a 7th apart (skill: voicing extended chords)
VOI = {'G#m9': [(5, 0), (4, 5), (3, 5), (2, 5)],              # G#2 F#3 B3 D#4 (the 9th, A#, is left to the Rhodes and the voice, a maj 7th above B3)
       'Emaj7': [(6, 3), (4, 3), (3, 2), (2, 1), (1, 0)],     # E2 E3 G#3 B3 D#4
       'B': [(5, 3), (4, 5), (3, 7), (2, 5)],                 # B2 F#3 C#4 D#4 (add9)
       'F#': [(6, 5), (4, 5), (3, 4), (2, 3), (1, 0)],        # F#2 F#3 A#3 C#4 D#4 (6th on top)
       'D#m7': [(4, 2), (3, 4), (2, 3), (1, 3)]}              # D#3 A#3 C#4 F#4
def voic(c, top=None):
    v = [(s, f, 'normal') for s, f in VOI[c]]
    return v[-top:] if top else v
VEL = {'X': ACC, 'x': MED, 'g': GHO}
def gpat(bar, pat, top=None, ln=2):
    """stabs: X accent, x medium, g ghost (top 3 notes), m dead-note scratch; each stab short (staccato) to leave room for the rap"""
    for i, c in enumerate(pat):
        if c in '.-': continue
        if c == 'm':
            gt.put(bs(bar) + i, 1, [(4, 0, 'dead'), (3, 0, 'dead'), (2, 0, 'dead')], GHO); continue
        notes = voic(ch(bar), 3 if c == 'g' else top)
        j = i + 1
        while j < len(pat) and pat[j] == '-': j += 1
        gt.put(bs(bar) + i, max(ln, j - i) if j - i > 1 else 1 if ln == 1 else min(ln, j - i + ln - 1), notes, VEL[c],
               stacc=(j - i == 1), accent=(c == 'X'), ring=(j - i > 2), text=ch(bar) if i == 0 else None)
# call/response stab bars (Polymeter sheet 'small doses' of 3:4: stabs every 3 sixteenths), busy early in A, late in B
GA = 'X..X..X...m.....'
GB = '....m...X..X..X.'
GC = 'X..X..X.....g.g.'
GHK = 'X-----x-g-..x-..'          # hook: longer chords, upstroke ghosts (RRG L7 upstrokes)
DR = Drums(4)
K_, SNR, SS, HAT, OHAT, PH, RIDE, CRASH, T1, T2, T3, SH = 36, 38, 37, 42, 46, 44, 51, 49, 48, 45, 41, 70
def dpat(bar, rows):
    for gm, pat in rows.items():
        for i, c in enumerate(pat):
            if c in '.-': continue
            DR.hit(bs(bar) + i, gm, VEL[c])
def bmidi(pc, lo=32, hi=43): return [m for m in range(lo, hi + 1) if m % 12 == pc][0]
def approach(t):
    for m in (t - 1, t + 1, t - 2, t + 2):
        if m % 12 in SCALE and 25 <= m <= 47: return m

# ---------------- the rap engine: hand-written rhythm cells per line, X = stressed (B3), x = unstressed (G#3), last syllable falls
RAP = {7: ['..x.X.x.X.xx.X..'],
       9: ['x.xX.x.xX.xx.X..', '..xXx.x.XxXx.X..'],
       11: ['.xxXx.xxXx.xX.x.', 'xx.Xx.xxX.xxX.x.', '..xXxxx.Xx.xX.xx'],
       12: ['xxxXx.xxXx.xX.x.', '.xxXxxx.XxxxXx..'],
       13: ['xxxXxxx.Xx.xXxx.', 'xxxXx.xxXxxxX.x.'],
       14: ['xxxXxxxxXx.xXxx.']}
for _n, _ps in RAP.items(): assert all(sum(c != '.' for c in _p) == _n for _p in _ps), _n
RAPPC = {'G#m9': ('B3', 'G#3'), 'Emaj7': ('B3', 'G#3'), 'B': ('B3', 'F#3'), 'F#': ('C#4', 'A#3')}   # stressed / unstressed rap pitch per chord
def rap_line(bar, text, k, lift=False):
    syl = [s for s in text.replace('-', ' ').split(' ') if s]
    pats = RAP[len(syl)]; pat = pats[k % len(pats)]
    on = [i for i, c in enumerate(pat) if c != '.']
    spec = []
    for j, i in enumerate(on):
        nxt = on[j + 1] if j + 1 < len(on) else 16
        last = j == len(on) - 1
        hi_, lo_ = RAPPC[ch(bar)]
        m = ('D#4' if lift else 'F#3') if last else (hi_ if pat[i] == 'X' else lo_)
        spec.append((bs(bar) + i, min(nxt - i, 3 if last else 2), m))
    V.sing(spec, text, vel=ACC if lift else MED + 16)
def rap_verse(b0, lines):
    for k, t in enumerate(lines): rap_line(b0 + k, t, k + b0, lift=(k in (3, 7)))

def hook_vocal(b0, last):
    def line(bar, poss, notes, text, hold=8):
        sp = [(bs(bar) + p, ((poss[i + 1] - p) if i + 1 < len(poss) else hold), n) for i, (p, n) in enumerate(zip(poss, notes))]
        V.sing(sp, text, vel=ACC)
    T = [0, 3, 6, 8, 12, 14, 16]
    line(b0, T, ['B4', 'G#4', 'B4', 'G#4', 'F#4', 'G#4', 'A#4'], 'Ev-ery Fri-day, one more line')
    line(b0 + 2, T, ['A#4', 'F#4', 'A#4', 'F#4', 'D#4', 'F#4', 'G#4'], 'ten more dol-lars, near-ly mine')
    line(b0 + 4, [0, 2, 3, 6, 8, 10, 12, 16], ['B4', 'B4', 'C#5', 'B4', 'G#4', 'F#4', 'G#4', 'A#4'], 'Gran-ma\'s ra-di-o in the glass')
    line(b0 + 6, T, ['A#4', 'A#4', 'F#4', 'F#4', 'D#4', 'F#4', 'G#4'], last)

MOTIF = [(0, 3, 'B4'), (3, 3, 'A#4'), (6, 2, 'G#4'), (8, 8, 'D#4')]     # the ledger motif, 3+3+2 like the guitar's A bar
def motif(bar, vel=MED, up=0):
    for o, l, n in MOTIF: rh.put(bs(bar) + o, l, [rhh(N(n) + up)], vel)

# ================= ARRANGEMENT =================
for k in range(4):
    bar = INTRO + k
    motif(bar, MED if k < 2 else ACC)
    if k >= 2:
        gpat(bar, 'X-----..........' if k == 2 else 'X..X..X.........')
        ba.put(bs(bar), 6, [bh(32)], MED); ba.put(bs(bar) + 10, 2, [bh(39)], GHO + 16); ba.put(bs(bar) + 14, 2, [bh(37 if k == 2 else 34)], MED)
    dpat(bar, {SH: 'x.x.x.x.x.x.x.x.'} if k < 2 else {HAT: 'x.x.x.x.x.x.x.xg', SS: '....x.......x...', K_: 'x.........x.....'})
    if k == 3: dpat(bar, {SNR: '............x.xx'})

def verse_band(b0):
    for k in range(8):
        bar = b0 + k; c = ch(bar); r = bmidi(ROOT[c])
        pat = [GA, GB, GA, GC][k % 4]
        if k == 7: pat = 'X..X..X.....X.X.'
        gpat(bar, pat)
        # bass: long-short, locks with the kick on 1 and the '&' of 2... pushes go in the guitar's rests (slots 10 and 14 in A bars)
        nr = bmidi(ROOT[ch(bar + 1)])
        if pat in (GA, GC):
            ba.put(bs(bar), 6, [bh(r)], ACC); ba.put(bs(bar) + 9, 1, [bh(r)], MED)
            ba.put(bs(bar) + 10, 3, [bh(r + 7 if r + 7 <= 47 else r - 5)], MED); ba.put(bs(bar) + 14, 2, [bh(approach(nr) if nr != r else r + 12)], MED)
        else:
            ba.put(bs(bar), 3, [bh(r)], ACC); ba.put(bs(bar) + 3, 3, [bh(r + 12)], GHO + 16); ba.put(bs(bar) + 6, 2, [bh(r + 7 if r + 7 <= 47 else r - 5)], MED)
            ba.put(bs(bar) + 8, 3, [bh(r)], ACC); ba.put(bs(bar) + 14, 2, [bh(r)], MED)
        rows = {HAT: 'x.xgx.xgx.xgx.xg', SNR: '....X..g....X...', K_: 'X.....x..x......' if pat in (GA, GC) else 'X.......x.....x.'}
        if k == 7: rows[SNR] = '....X..g....X.xx'
        if k == 0: rows[CRASH] = 'x...............'
        dpat(bar, rows)
        if k in (0, 4): motif(bar, GHO + 16)
def hook_band(b0, final=False):
    for k in range(8):
        bar = b0 + k; c = ch(bar); r = bmidi(ROOT[c])
        gpat(bar, GHK if k % 4 != 3 else 'X..X..X...x...x.')
        ba.put(bs(bar), 6, [bh(r)], ACC); ba.put(bs(bar) + 6, 2, [bh(r)], MED); ba.put(bs(bar) + 8, 4, [bh(r + 7 if r + 7 <= 47 else r - 5)], MED)
        nr = bmidi(ROOT[ch(bar + 1)]) if bar < NB else r
        ba.put(bs(bar) + 12, 2, [bh(r)], GHO + 16); ba.put(bs(bar) + 14, 2, [bh(approach(nr) if nr != r else r)], MED)
        rows = {OHAT: 'x...x...x...x...', HAT: '..x...x...x...x.', SNR: '....X.......X...', K_: 'X.....x.X.....x.'}
        if k % 4 == 0: rows[CRASH] = 'X...............'
        if k == 7 and not final: rows[SNR] = '....X.......XxXX'
        dpat(bar, rows)
        if k % 4 == 3: motif(bar, MED)
        else: rh.put(bs(bar), 12, [rhh({'Emaj7': 'G#4', 'F#': 'A#4', 'D#m7': 'A#4', 'G#m9': 'B4'}[c])], GHO + 16)
verse_band(V1); verse_band(V2); verse_band(V3)
hook_band(HK1); hook_band(HK2); hook_band(HK3, True)
rap_verse(V1, ['Gran-ma had a ra-di-o, wal-nut and brass', 'sang to her each eve-ning through the kitch-en glass',
               'Win-ter came, the rent came, and the mon-ey went', 'Pops took it to Sil-ver-man\'s to make the rent',
               'For-ty bucks, a pink slip, nine-ty days to pay', 'Gran-ma did-n\'t say a word, she just looked a-way',
               'I was twelve, I had a lawn mow-er and a plan', 'wrote it in a note-book like a grown-up man'])
rap_verse(V2, ['Sat-ur-days I cut the grass on Mis-sion Street', 'Sun-days washed the cars un-til I could-n\'t feel my feet',
               'Five here, ten there, write it in the line', 'Sil-ver-man would see me through the win-dow ev-ery time',
               'Nine-ty days turned in-to a hun-dred and three', 'he kept it on the back shelf, he was wait-ing on me',
               'Said kid, I could-a sold it twice to men in suits', 'but a dol-lar from a kid\'s got deep-er roots'])
rap_verse(V3, ['Last Fri-day, coun-ted out the last ten-dol-lar bill', 'walked it ov-er, hands shak-ing, heart stand-ing still',
               'Sil-ver-man just smiled and tore the tick-et in two', 'said son, this old ra-di-o\'s been wait-ing for you',
               'Car-ried it home like a ba-by through the rain', 'plugged it in the kitch-en, and it hummed a-gain',
               'Gran-ma turned the dial and found her song', 'now the led-ger\'s closed, but the ra-di-o\'s on'])
hook_vocal(HK1, 'I\'ll be back to bring it home')
hook_vocal(HK2, 'I\'ll be back to bring it home')
hook_vocal(HK3, 'Fri-day came, I brought it home')

# ---- bridge 37-46: POLYMETER (Polymeter sheet, 5 against 4). Bass + kick loop a 5-beat phrase, Rhodes loops a 4-beat phrase;
# they line up again only after 20 beats (5 bars): bars 37 and 42. Guitar adds dotted-eighth (3-sixteenth) swells in bars 44-45.
BPHR = [(0, 3, 'G#1'), (3, 1, 'G#2'), (4, 4, 'D#2'), (8, 4, 'F#2'), (12, 2, 'D#2'), (14, 2, 'C#2'), (16, 4, 'B1')]
b0s = bs(BR)
for rep in range(8):
    base = b0s + rep * 20
    for o, l, n in BPHR:
        ba.put(base + o, l, [bh(N(n))], ACC if o == 0 else MED)
    DR.hit(base, K_, ACC); DR.hit(base + 3, K_, GHO + 16); DR.hit(base + 8, K_, MED)
KPHR = [(0, 2, 'D#4'), (2, 2, 'F#4'), (4, 4, 'G#4'), (8, 3, 'B4'), (11, 5, 'A#4')]
for k in range(10):
    bar = BR + k
    for o, l, n in KPHR: rh.put(bs(bar) + o, l, [rhh(n)], MED if o in (0, 8) else GHO + 16)
    dpat(bar, {HAT: 'x.x.x.x.x.x.x.x.', SNR: '........X.......', SH: '.x.x.x.x.x.x.x.x'})
    if k in (0, 5): dpat(bar, {CRASH: 'x...............'})
    if k in (2, 3, 6):
        gt.put(bs(bar), 16, voic('G#m9'), GHO + 16, ring=True, text='G#m9' if k == 2 else None)
    if k in (7, 8):
        for i in (0, 3, 6, 9, 12):
            gt.put(bs(bar) + i, 3, voic('G#m9', 3), ACC if i == 0 else MED, accent=(i == 0))
    if k == 9:
        gpat(bar, 'X..X..X.........'); dpat(bar, {SNR: '............XxXX'})
def bline(bar, poss, notes, text, hold):
    sp = [(bs(bar) + p, ((poss[i + 1] - p) if i + 1 < len(poss) else hold), n) for i, (p, n) in enumerate(zip(poss, notes))]
    V.sing(sp, text, vel=MED + 16)
bline(BR + 1, [0, 4, 8, 10, 12], ['D#4', 'F#4', 'B4', 'G#4', 'F#4'], 'Turn the dial slow-ly', 12)
bline(BR + 3, [0, 4, 8, 10, 12], ['F#4', 'G#4', 'B4', 'G#4', 'D#4'], 'find the song she knows', 12)
bline(BR + 5, [0, 2, 4, 8, 10, 12], ['D#4', 'D#4', 'F#4', 'G#4', 'G#4', 'A#4'], 'ev-ery note I saved for', 12)
bline(BR + 7, [0, 4, 6, 8, 10, 12], ['B4', 'A#4', 'G#4', 'F#4', 'D#4', 'G#4'], 'brings her ra-di-o home', 16)

# ---- outro 63-66: radio on - Rhodes motif, guitar rings, last word
for k in range(4):
    bar = OUTRO + k; c = ch(bar); r = bmidi(ROOT[c])
    if k < 3:
        motif(bar, MED) if c == 'G#m9' else rh.put(bs(bar), 16, [rhh({'Emaj7': 'G#4', 'F#': 'A#4'}[c])], GHO + 16)
        gt.put(bs(bar), 12, voic(c), MED, ring=True, text=c)
        ba.put(bs(bar), 6, [bh(r)], MED); ba.put(bs(bar) + 10, 2, [bh(r + 7 if r + 7 <= 47 else r - 5)], GHO + 16)
        dpat(bar, {SH: 'x.x.x.x.x.x.x.x.', SS: '....x.......x...', K_: 'x.........x.....'})
    else:
        gt.put(bs(bar), 16, voic('G#m9'), MED, ring=True, text='G#m9')
        rh.put(bs(bar), 16, [rhh('D#4')], MED); ba.put(bs(bar), 16, [bh(32)], ACC)
        DR.hit(bs(bar), [K_, CRASH], MED)
bline(OUTRO + 1, [0, 3, 6, 8], ['B4', 'A#4', 'G#4', 'D#4'], 'ra-di-o\'s on', 8)

DR.flush(dr, gpcore.cursor, mix=False)
write(OUT, 'The Ledger', TEMPO,
      [(gt, 27, 0, False, 0), (rh, 4, 1, False, 0), (ba, 33, 2, False, 0), (vo, 53, 3, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(4, V.text()), mix=False,
      extra_cfg=dict(bass_track=3, rhythm_tracks=[1], drum_track=5, vocal=True))
print(SEC, 'syllables', V.count)
