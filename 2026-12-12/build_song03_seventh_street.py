"""Song 03 (2026-12-12): 'The Bell on Seventh Street' - West Coast G-funk rap groove (swung 16ths, Moog-style synth bass with
slides, high portamento synth whine, Rhodes, clean guitar stabs, music-box chime as the ice-cream-truck theme).
G Dorian (G A Bb C D E F; the E natural is the Dorian 6th, heard in Am7 and C9). Tempo 92, 4/4 throughout, 70 bars = 3:02.6.
Guitar in OPEN G MINOR (D2 G2 D3 G3 Bb3 D4; every open string is in the key); 4-string standard bass as the synth bass.
Story: 104 degrees on the bank clock; Willie's ice-cream truck has played the same little tune for forty years; the power
grid fails, every freezer on the block starts to melt, and Willie - whose freezer runs off the engine - drives block after
block giving everything away free (rocket pops for the nurses, vanilla for Grandma like in '58) until the tank runs dry;
at midnight the lights come back and nobody goes inside.
Rhythm (docs): swung 16ths written as 16th-note triplets (2+1 per eighth; Slow Triplets sheet: triplets / nested triplets);
rap flows built from one-beat sixteenth permutations (Sixteenth Notes Permutations sheet; RRG L20); blackout bridge drops
the swing and runs a 3-against-4 chime cell (accent every 3 sixteenths; Polymeter sheet 'Three Against Four'); guitar
stabs on the upbeats with dead-note scratches as rests (RRG L4, L13 percussive rests); Rhodes pushes on the 'a' of 4 (RRG L12).
Engine: mix06 units (beat = 420; swung 16ths at 0, 140, 210, 350; straight 16ths = 105 in the bridge only)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from day09kit import N, Hand, Drums, Voice, write, BS
from theory import chord_pcs, chord_root_fifth

TEMPO = 92
SCALE = [7, 9, 10, 0, 2, 4, 5]                  # G A Bb C D E F
OGM = [62, 58, 55, 50, 43, 38]                  # open G minor, high -> low (D4 Bb3 G3 D3 G2 D2)
BASS = [43, 38, 33, 28]
STD = [64, 59, 55, 50, 45, 40]
HI = [88, 83, 79, 74, 69, 64]                    # high staff for chime / synth lead / Rhodes
Q = 420
SW = [0, 140, 210, 350]                          # swung 16th positions inside a beat (16th-triplet grid)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '03_The_Bell_on_Seventh_Street_g-funk-rap_G-dorian_openGm.gp5')
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro (the truck tune)', 4)                # 1
sec('Hook 1', 8)                                # 5
sec('Verse 1 (104 degrees)', 12)                # 13
sec('Hook 2', 8)                                # 25
sec('Verse 2 (free today)', 12)                 # 33
sec('Bridge: blackout (3 against 4, no swing)', 8)  # 45
sec('Verse 3 (midnight)', 4)                    # 53
sec('Hook 3', 8)                                # 57
sec('Outro', 6)                                 # 65
NB = len(gpcore.BARS); assert NB == 70
INTRO, HK1, V1, HK2, V2, BRG, V3, HK3, OUTRO = SEC.values()

gt = TrackBuilder(OGM, 'Clean Guitar (open Gm)')
rh = TrackBuilder([76, 69, 62, 55, 48, 41], 'Rhodes')
ch = TrackBuilder(HI, 'Music Box (truck chime)')
ld = TrackBuilder(HI, 'Synth Lead (whine)')
ba = TrackBuilder(BASS, 'Synth Bass')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
V = Voice(vo, Hand(vo, 0, 14, 4))
bh = Hand(ba, 0, 10, 3); chh = Hand(ch, 0, 20, 5); ldh = Hand(ld, 0, 20, 5); rhh = Hand(rh, 0, 20, 5)

def sw(i):            # swung 16th index (0..15 in the bar) -> units
    return (i // 4) * Q + SW[i % 4]
def swl(i, n):        # length in units of n swung 16ths starting at index i
    return sw(i + n) - sw(i) if i + n <= 16 else 1680 - sw(i) + (sw(i + n - 16) if i + n > 16 else 0)

# ---------------- harmony ----------------
H = {}
def chords_of(bar, lst):  # lst: [(slot16, chord)]
    H[bar] = lst
VERSE_LOOP = [[(0, 'Gm6')], [(0, 'Bb6'), (8, 'Am7')]]
HOOK_LOOP = [[(0, 'Bb6')], [(0, 'Am7')], [(0, 'Gm6')], [(0, 'C9')]]
def chord_at(bar, slot):
    c = H[bar][0][1]
    for s_, x in H[bar]:
        if s_ <= slot: c = x
    return c

# guitar shapes (open Gm tuning; frets high -> low)
GS = {'Gm6': gt.shape([2, 0, 0, 0, 'x', 'x']),    # E4 Bb3 G3 D3 (the Dorian 6th on top)
      'Bb6': gt.shape([5, 7, 7, 8, 'x', 'x']),    # G4 F4 D4 Bb3
      'Am7': gt.shape([5, 6, 5, 7, 'x', 'x']),       # G4 E4 C4 A3
      'C9': gt.shape([0, 0, 5, 2, 'x', 'x'])}        # D4 Bb3 C4 E3
RV = {'Gm6': ['G3', 'Bb3', 'D4', 'E4'], 'Bb6': ['Bb3', 'D4', 'F4', 'G4'], 'Am7': ['A3', 'C4', 'E4', 'G4'], 'C9': ['E3', 'Bb3', 'D4', 'G4']}
BROOT = {'Gm6': 'G1', 'Bb6': 'Bb1', 'Am7': 'A1', 'C9': 'C2'}
BFIFTH = {'Gm6': 'D2', 'Bb6': 'F1', 'Am7': 'E1', 'C9': 'G1'}

# full harmony map first (bass approach notes look one bar ahead)
for k in range(4): H[INTRO + k] = [VERSE_LOOP[0], VERSE_LOOP[1], VERSE_LOOP[0], [(0, 'C9')]][k]
for b0 in (HK1, HK2, HK3):
    for k in range(8): H[b0 + k] = HOOK_LOOP[k % 4]
for b0, n in ((V1, 12), (V2, 12), (V3, 4)):
    for k in range(n): H[b0 + k] = VERSE_LOOP[k % 2]
for k in range(8): H[BRG + k] = [(0, 'Gm6')] if k < 6 else [(0, 'C9')]
for k in range(6): H[OUTRO + k] = HOOK_LOOP[k % 4] if k < 4 else [(0, 'Gm6')]
def rchord(names):
    """place a chord on distinct strings of the Rhodes staff (highest pitch on the highest free string)"""
    ps = sorted((N(m) for m in names), reverse=True); out = []; used = set()
    for m in ps:
        for i, t in enumerate(rh.tuning):
            if i + 1 not in used and 0 <= m - t <= 20 and all(i + 1 > u for u in used):
                out.append((i + 1, m - t, 'normal')); used.add(i + 1); break
        else: raise ValueError(names)
    return out
# ---------------- parts ----------------
GPAT = {'A': '..m.X..m..m.X.m.', 'B': 'm...X.m...m.X..m', 'C': '..m.X.m...X.X.m.'}
def guitar(bar, pat='A', vel=95):
    for i, c in enumerate(GPAT[pat]):
        if c == '.': continue
        chd = chord_at(bar, i)
        if c == 'X':
            e = gt.put(BS(bar) + sw(i), swl(i, 2), GS[chd], vel, stacc=True, accent=True)
            e['text'] = chd
        else:
            gt.put(BS(bar) + sw(i), swl(i, 1), [(s_, f, 'dead') for s_, f, _ in GS[chd]], 63)
def rhodes(bar, push=True, vel=79):
    row = H[bar]
    for k, (s_, chd) in enumerate(row):
        end = row[k + 1][0] if k + 1 < len(row) else (15 if push else 16)
        rh.put(BS(bar) + sw(s_), sw(end) - sw(s_) if end < 16 else 1680 - sw(s_), rchord(RV[chd]), vel)
    if push and bar < NB:
        pass
BT = {'A': [(0, 6, 'R'), (7, 1, 'R'), (8, 3, '5'), (11, 1, 'O'), (12, 3, 'R'), (15, 1, 'A')],
      'B': [(0, 3, 'R'), (3, 1, 'O'), (4, 4, 'R'), (10, 2, '5'), (12, 2, 'R'), (14, 1, '5'), (15, 1, 'A')],
      'half': [(0, 3, 'R'), (3, 1, 'O'), (4, 3, 'R'), (7, 1, 'A')]}
def next_root(bar):
    nb = bar + 1 if bar < NB else bar
    return N(BROOT[H[nb][0][1]])
def bass(bar, tmpl='A', vel=111, slide_end=True):
    row = H[bar]
    if len(row) > 1:
        segs = [(0, row[0][1], 8), (8, row[1][1], 8)]
        toks = [(o + p, ln, d, c) for o, c, L in segs for p, ln, d in BT['half']]
    else:
        toks = [(p, ln, d, row[0][1]) for p, ln, d in BT[tmpl]]
    for k, (p, ln, d, chd) in enumerate(toks):
        r = N(BROOT[chd])
        if d == 'R': m = r
        elif d == 'O': m = r + 12 if r + 12 <= N(RV[chd][0]) - 5 else N(BFIFTH[chd])
        elif d == '5': m = N(BFIFTH[chd])
        else:   # approach: a scale step into the next chord's root (or into the second half's root)
            tgt = N(BROOT[toks[k + 1][3]]) if k + 1 < len(toks) else next_root(bar)
            pcs = chord_pcs(chd)
            m = None
            for dd in (1, -1, 2, -2):
                c = tgt + dd
                if c % 12 in SCALE and not any((c - x) % 12 in (1, 11) for x in pcs) and c >= 28: m = c; break
            if m is None: m = N(BFIFTH[chd])
        e = ba.put(BS(bar) + sw(p), swl(p, ln), [bh(m)], vel if d in 'R5' else vel - 16)
        if d == 'R' and p == 0 and ln >= 6 and slide_end: pass
def chime(bar, toks, vel=79):
    for i, n, m in toks:
        ch.put(BS(bar) + sw(i), swl(i, n), [chh(m)], vel)
def lead(bar, toks, vel=79):
    for i, n, m, *sl in toks:
        e = ld.put(BS(bar) + sw(i), swl(i, n) if i + n <= 16 else 1680 - sw(i) + sw(i + n - 16), [ldh(m)], vel)
        if sl: e['slide'] = True

# the truck tune (theme): a bright little figure that leans on the Dorian E
TUNE_A = [(0, 2, 'D6'), (2, 2, 'E6'), (4, 2, 'D6'), (6, 2, 'Bb5'), (8, 2, 'C6'), (10, 2, 'D6'), (12, 4, 'G5')]
TUNE_B = [(0, 2, 'D6'), (2, 2, 'E6'), (4, 2, 'G6'), (6, 2, 'E6'), (8, 4, 'D6'), (12, 2, 'C6'), (14, 2, 'Bb5')]
TUNE_HOOK = [(0, 2, 'D6'), (2, 2, 'C6'), (4, 2, 'G5'), (6, 2, 'F5'), (8, 8, 'G5')]          # over Bb6 (no E, no A)
TUNE_HOOK2 = [(0, 2, 'C6'), (2, 2, 'A5'), (4, 2, 'G5'), (6, 2, 'E5'), (8, 8, 'G5')]         # over Am7

# ---------------- drums ----------------
K_, SN, CLAP, SS, HAT, OHAT, RIDE, CRASH, SHK, T1, T3 = 36, 38, 39, 37, 42, 46, 51, 49, 70, 48, 41
DR = Drums(Q)
def dh(p, g, v, swing=True):
    off = p % Q
    DR.hit(p, g, v, grid='trip' if swing and off in (140, 350, 70, 280) else None)
def groove(bar, var=0, crash=False, sparse=False, roll=False):
    b0 = BS(bar)
    for i in range(16):
        if sparse and i % 2: continue
        dh(b0 + sw(i), HAT, 95 if i % 4 == 0 else (79 if i % 2 == 0 else 63))
    kicks = [0, 6, 10] if var % 2 == 0 else [0, 7, 10, 15]
    if var == 2: kicks = [0, 3, 10, 11]
    for k in kicks: dh(b0 + sw(k), K_, 111)
    for p in (4, 12): dh(b0 + sw(p), [SN, CLAP], 111)
    if not sparse: dh(b0 + sw(14), OHAT, 79)
    if crash: dh(b0, CRASH, 111)
    if roll:
        for i in (13, 14, 15): dh(b0 + sw(i), SN, 79 + 16 * (i - 13))

# ---------------- voice ----------------
def sing(bar, toks, text):
    V.sing([(BS(bar) + sw(i), swl(i, n), m) for i, n, m in toks], text)
TPL = {6: ['x.x.x.x.x...x---'], 7: ['x.x.x.x.x.x.x---'], 8: ['..xxx.x.x.xx.x--', 'x.x.xx.x..x.xx--'],
       9: ['x.xxx.x.xx.x.x--', '..xx.xx.xx.xx.x-'], 10: ['.xxx.xx.xx.xx.x-', 'x.xxx.xxx.xx.x--'],
       11: ['xx.xx.xxx.xx.xx-', '.xxx.xxx.xxx.xx-'], 12: ['.xxxxx.xxx.xxxx-', 'xxx.xxx.xxx.xxx-'],
       13: ['xxxx.xxxx.xxxxx-']}
for n, ts in TPL.items():
    for t in ts: assert t.count('x') == n and len(t) == 16, (n, t)
def chord_tone_near(chd, target, lo=N('Bb3'), hi=N('F4')):
    pcs = chord_pcs(chd)
    cands = [m for m in range(lo, hi + 1) if m % 12 in pcs]
    return min(cands, key=lambda m: (abs(m - target), m))
def rap_bar(bar, text, k):
    syl = [s for s in text.replace('-', ' ').split(' ') if s]
    t = TPL[len(syl)][k % len(TPL[len(syl)])]
    on = [i for i, c in enumerate(t) if c == 'x']
    toks = []
    for j, i in enumerate(on):
        end = on[j + 1] if j + 1 < len(on) else 16
        while end > i + 1 and t[end - 1] == '.': end -= 1
        if j + 1 == len(on):
            end = i + 1 + sum(1 for c in t[i + 1:] if c == '-')
        chd = chord_at(bar, i)
        if j + 1 == len(on): m = chord_tone_near(chd, N('G3') if k % 2 else N('Bb3'), lo=N('G3'))
        elif i % 4 == 0 and (i // 4) % 2 == 1: m = chord_tone_near(chd, N('F4'))
        elif i % 4 == 0: m = chord_tone_near(chd, N('D4'))
        else: m = chord_tone_near(chd, N('D4') if j % 3 else N('C4'))
        toks.append((i, end - i, m))
    sing(bar, toks, text)

# ================= Intro: the truck tune over the verse loop =================
for k in range(4): chords_of(INTRO + k, [VERSE_LOOP[0], VERSE_LOOP[1], VERSE_LOOP[0], [(0, 'C9')]][k])
chime(INTRO, TUNE_A, 95); chime(INTRO + 1, [(0, 2, 'D6'), (2, 2, 'C6'), (4, 2, 'G5'), (6, 2, 'F5'), (8, 2, 'G5'), (10, 2, 'A5'), (12, 4, 'E5')], 95)
chime(INTRO + 2, TUNE_B, 95); chime(INTRO + 3, [(0, 2, 'E6'), (2, 2, 'D6'), (4, 2, 'C6'), (6, 2, 'Bb5'), (8, 8, 'G5')], 95)
for k in range(4): rhodes(INTRO + k, vel=63)
for k in (2, 3):
    bass(INTRO + k, 'A' if k == 2 else 'B'); groove(INTRO + k, var=k, sparse=(k == 2), roll=(k == 3))

# ================= Hooks =================
HKA = [(0, 2, 'F4'), (2, 2, 'F4'), (4, 1, 'D4'), (5, 3, 'F4'), (8, 2, 'G4'), (10, 2, 'Bb4'), (12, 2, 'G4'), (14, 10, 'G4')]
HKB = [(0, 2, 'D5'), (2, 2, 'Bb4'), (4, 2, 'G4'), (6, 2, 'E4'), (8, 2, 'G4'), (10, 2, 'Bb4'), (12, 12, 'G4')]
HKC = [(0, 2, 'D5'), (2, 2, 'Bb4'), (4, 2, 'G4'), (6, 2, 'E4'), (8, 2, 'G4'), (10, 2, 'Bb4'), (12, 12, 'C5')]
def sing2(bar, toks, text):
    """hook phrases may run past the barline (index >= 16)"""
    V.sing([(BS(bar) + (i // 16) * 1680 + sw(i % 16), (BS(bar) + ((i + n) // 16) * 1680 + sw((i + n) % 16)) - (BS(bar) + (i // 16) * 1680 + sw(i % 16)), m)
            for i, n, m in toks], text)
def hook(b0, last_line, big=False):
    for k in range(8): chords_of(b0 + k, HOOK_LOOP[k % 4])
    sing2(b0, HKA, 'Here comes the bell on Sev-enth Street')
    sing2(b0 + 2, HKB, 'cold as hea-ven in the heat')
    sing2(b0 + 4, HKA, 'Here comes the bell on Sev-enth Street')
    sing2(b0 + 6, HKC, last_line)
    for k in range(8):
        rhodes(b0 + k); bass(b0 + k, 'A' if k % 2 == 0 else 'B')
        guitar(b0 + k, 'A' if k % 2 == 0 else 'B')
        groove(b0 + k, var=k % 3, crash=(k == 0), roll=(k == 7))
    # the whine: long portamento notes, F -> E half-step fall between chords (sequential, never together)
    for k in (0, 4):
        lead(b0 + k, [(0, 16, 'F5')], 63 if not big else 79)
        lead(b0 + k + 1, [(0, 12, 'E5'), (12, 4, 'G5', 1)], 63 if not big else 79)
        lead(b0 + k + 2, [(0, 8, 'D5'), (8, 8, 'Bb4')], 63 if not big else 79)
        lead(b0 + k + 3, [(0, 12, 'C5', 1), (12, 4, 'E5')], 63 if not big else 79)
    if big:
        chime(b0 + 1, [(12, 2, 'C6'), (14, 2, 'A5')], 63); chime(b0 + 5, [(12, 2, 'C6'), (14, 2, 'A5')], 63)
hook(HK1, 'Wil-lie, ring it, ring it sweet')
hook(HK2, 'Wil-lie, ring it, ring it sweet')
hook(HK3, 'Wil-lie, ring it one more time', big=True)

# ================= Verses (rap) =================
def verse(b0, lines, band=True):
    for k in range(len(lines)):
        chords_of(b0 + k, VERSE_LOOP[k % 2])
        rap_bar(b0 + k, lines[k], k)
        rhodes(b0 + k, vel=63)
        bass(b0 + k, 'A' if k % 4 < 2 else 'B')
        if band or k >= 4: guitar(b0 + k, 'C' if k % 4 == 3 else ('A' if k % 2 == 0 else 'B'), vel=79)
        groove(b0 + k, var=(k % 4 == 3) * 2 + (k % 2), crash=(k == 0), sparse=(not band and k < 4), roll=(k == len(lines) - 1))
    # the truck tune answers at the end of every 4 bars (in the rap's held last note)
    for k in range(3, len(lines), 4):
        chime(b0 + k, [(12, 1, 'D6'), (13, 1, 'E6'), (14, 2, 'D6')] if VERSE_LOOP[k % 2] == VERSE_LOOP[0] else [(12, 1, 'C6'), (13, 1, 'A5'), (14, 2, 'G5')], 63)
verse(V1, ['Hun-dred and four on the bank clock, Ju-ly', 'tar get-ting soft and the dogs don\'t bark',
           'Wil-lie\'s white truck with the rust on the side', 'same lit-tle song since be-fore I was born',
           'Grand-ma on the stoop with a fan and a hymn', 'post-man in the shade, his shirt all wet',
           'kids count quar-ters in a lit-tle brown hand', 'ev-ery-bo-dy wait-ing on the first note yet',
           'then the grid goes dark, ev-ery fan goes still', 'cor-ner store freez-er start sweat-ing on the floor',
           'Ah-med at the coun-ter says it\'s all gon-na melt', 'then we hear the bell come round the cor-ner'], band=False)
verse(V2, ['Wil-lie leans out, says the fridge in the back', 'runs off the en-gine, it will hold till dark',
           'but it\'s al-rea-dy soft-en-ing, no sense to sell', 'so it\'s free to-day, tell the whole street',
           'Rock-et pops for the nurs-es on the clin-ic step', 'ice cream sand-wich for the man with the cane',
           'lit-tle Ma-ya gets a cone and she can\'t be-lieve', 'Grand-ma gets va-nil-la like she did in fif-ty-eight',
           'block af-ter block till the tank runs low', 'song on re-peat, the on-ly sound in town',
           'sun go-ing down and the truck\'s run dry', 'Wil-lie just laughs, says cold don\'t keep a-ny-way'])
verse(V3, ['Mid-night the lights come back on with a hum', 'ev-ery fan spin-ning, but no-bo-dy moves',
           'whole block sit-ting out like it\'s still in the dark', 'hum-ming that song, and I swear I still hear it'])

# ================= Bridge: blackout - no swing, a 3-sixteenth chime cell against the 4/4 bar (3:4 polymeter) =================
for k in range(8): chords_of(BRG + k, [(0, 'Gm6')] if k < 6 else [(0, 'C9')])
CELL = ['D6', 'Bb5', 'G5']          # accented first note every 3 sixteenths -> realigns with the bar every 3 bars (48 sixteenths)
for j in range(8 * 16 // 3):
    p = BS(BRG) + j * 3 * 105
    bar = (p // 1680) + 1; slot = (p - BS(bar)) // 105
    m = CELL[j % 3] if bar < BRG + 6 else ['E6', 'D6', 'G5'][j % 3]
    if bar >= BRG + 8: break
    ch.put(p, 3 * 105, [chh(m)], 95 if j % 3 == 0 else 63)
for k in range(8):
    b0 = BS(BRG + k)
    chd = H[BRG + k][0][1]
    ba.put(b0, 1680 if k < 6 else 840, [bh(BROOT[chd])], 79)
    if k >= 6: ba.put(b0 + 840, 840, [bh(BFIFTH[chd])], 95)
    for i in range(0, 16, 4): DR.hit(b0 + i * 105, K_ if i in (0, 8) else SS, 79)
    if k >= 4:
        for i in range(16): DR.hit(b0 + i * 105, HAT, 63 if i % 4 else 79)
    if k >= 6: DR.hit(b0 + 4 * 105, CLAP, 95); DR.hit(b0 + 12 * 105, CLAP, 111)
    if k in (2, 3, 4, 5): rh.put(b0, 1680, rchord(RV[chd]), 47 + 16 * (k >= 4))
    if k >= 6: rh.put(b0, 1680, rchord(RV[chd]), 79)
lead(BRG + 6, [(0, 16, 'E5')], 63); lead(BRG + 7, [(0, 8, 'G5'), (8, 8, 'Bb5', 1)], 79)
for i in range(4): DR.hit(BS(BRG + 7) + (12 + i) * 105, SN, 79 + 16 * i)

# ================= Outro: hook loop with the truck tune, then the tune alone =================
for k in range(6): chords_of(OUTRO + k, HOOK_LOOP[k % 4] if k < 4 else [(0, 'Gm6')])
for k in range(4):
    rhodes(OUTRO + k, vel=63); bass(OUTRO + k, 'A' if k % 2 == 0 else 'B'); groove(OUTRO + k, var=k % 3, crash=(k == 0), sparse=(k == 3))
chime(OUTRO, TUNE_HOOK, 95); chime(OUTRO + 1, TUNE_HOOK2, 95)
chime(OUTRO + 2, [(0, 2, 'D6'), (2, 2, 'G5'), (4, 2, 'Bb5'), (6, 2, 'G5'), (8, 8, 'D6')], 95)
chime(OUTRO + 3, [(0, 2, 'E6'), (2, 2, 'D6'), (4, 2, 'C6'), (6, 2, 'Bb5'), (8, 8, 'G5')], 95)
chime(OUTRO + 4, TUNE_A, 79); chime(OUTRO + 5, [(0, 16, 'G5')], 63)
rh.put(BS(OUTRO + 4), 2 * 1680, rchord(RV['Gm6']), 47)
ba.put(BS(OUTRO + 4), 1680, [bh('G1')], 79)
DR.hit(BS(OUTRO + 5), [K_, CRASH], 95)

# ---------------- render ----------------
missing = sorted(set(range(1, NB + 1)) - set(H)); assert not missing, missing
DR.flush(dr, gpcore.cursor * 105)
Hs = {b: [(s_, c) for s_, c in row] for b, row in H.items()}
write(OUT, 'The Bell on Seventh Street', TEMPO,
      [(gt, 27, 0, False, 0), (rh, 4, 1, False, 0), (ch, 10, 2, False, 0), (ld, 80, 3, False, 0), (ba, 38, 4, False, 0),
       (vo, 53, 5, False, 0), (dr, 0, 9, True, 0)],
      Hs, SCALE, lyrics=(6, V.text()),
      extra_cfg=dict(bass_track=5, rhythm_tracks=[1, 2], drum_track=7, vocal=True))
print(SEC, 'syllables', V.count)
