#!/usr/bin/env python3
# The Night Locksmith - original rap-rock storytelling song, written from scratch 2026-12-31.
import bisect, os
import guitarpro as gp
from guitarpro import (Song, Track, Measure, MeasureHeader, TimeSignature, Duration, Beat, Note,
                       NoteType, BeatStatus, GuitarString, MidiChannel, Marker, Tuplet)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
      '01_The_Night_Locksmith_rap-rock-groove_D-aeolian_4-4_12-8_2-4_D-standard.gp5')
TEMPO = 92
Q = 12                         # slots per quarter note (16th = 3, 8th-triplet = 4)
S = 3                          # one sixteenth
METERS = {'4/4': (48, 4, 4, [12]*4), '2/4': (24, 2, 4, [12]*2), '12/8': (72, 12, 8, [18]*4)}
BARS, cursor = [], 0
def bars(name, meter, n):
    global cursor
    st = []
    for i in range(n):
        L, num, den, g = METERS[meter]
        BARS.append(dict(start=cursor, len=L, ts=(num, den), groups=g, meter=meter, marker=name if i == 0 else None))
        st.append(cursor); cursor += L
    return st

INTRO = bars('Intro', '4/4', 4)
V1 = bars('Verse 1 - Midnight Calls', '4/4', 16)
H1 = bars('Hook 1', '4/4', 8)
V2 = bars('Verse 2 - The Last Call (triplet flow)', '4/4', 12)
KN = bars('Knock Knock (2/4)', '2/4', 2)
H2 = bars('Hook 2', '4/4', 8)
BR = bars('Bridge - Sunrise (12/8)', '12/8', 4)
TR = bars('Bass vs Guitar Trade', '4/4', 4)
H3 = bars('Final Hook', '4/4', 8)
OUTRO = bars('Outro', '4/4', 4)

# ---------- pitches / tunings ----------
NAMES = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'Bb':10}
def P(s):                       # 'D5' -> midi, 'Bb4' -> midi
    n, o = (s[:2], s[2:]) if s[:2] == 'Bb' else (s[:1], s[1:])
    return 12 * (int(o) + 1) + NAMES[n]
GTR = [62, 57, 53, 48, 43, 38]         # D standard, high to low
BAS = [41, 36, 31, 26]                 # D standard bass F2 C2 G1 D1
VOX = [64, 59, 55, 50, 45, 40]

def place(pitch, tuning, lo, hi, prev=None):
    opts = [(s + 1, pitch - t) for s, t in enumerate(tuning) if lo <= pitch - t <= hi]
    if not opts:
        opts = [(s + 1, pitch - t) for s, t in enumerate(tuning) if 0 <= pitch - t <= 24]
    assert opts, pitch
    if prev is not None:
        opts.sort(key=lambda o: abs(o[1] - prev))
    return opts[0]

VEL = {'X': 111, 'x': 79, 'g': 47}
def ev(start, length, notes, vel=79, **kw):
    d = dict(start=start, length=length, notes=notes, vel=vel); d.update(kw); return d

# ---------- harmony timeline (for checks) ----------
HARM = []                        # (slot, chordname)
CH = {'Dm': (2, [2,5,9]), 'F': (5, [5,9,0]), 'G5': (7, [7,2]), 'Gm': (7, [7,10,2]), 'C': (0, [0,4,7]),
      'C5': (0, [0,7]), 'Bb': (10, [10,2,5]), 'Am': (9, [9,0,4]), 'D5': (2, [2,9]), 'F5': (5, [5,0])}
def harm(slot, name): HARM.append((slot, name))

# ---------- distorted rhythm guitar ----------
LOWPC = {'D5': [(6,0),(5,2),(4,2)], 'F5': [(6,3),(5,5),(4,5)], 'G5': [(6,5),(5,7),(4,7)],
         'Bb5': [(5,3),(4,5),(3,5)], 'C5': [(5,5),(4,7),(3,7)]}
CHUG = {'D5': (6,0), 'F5': (6,3), 'G5': (6,5), 'Bb5': (5,3), 'C5': (5,5)}
HIGH = {'Bb': [(5,3),(4,5),(3,5)], 'C': [(5,5),(4,7),(3,7)], 'Dm': [(5,7),(4,9),(3,9)],
        'Gm': [(6,5),(5,7),(4,7)], 'Am': [(6,7),(5,9),(4,9)]}
SYM = {'D': 'D5', 'F': 'F5', 'G': 'G5', 'B': 'Bb5', 'C': 'C5'}
HNAME = {'D5': 'Dm', 'F5': 'F5', 'G5': 'G5', 'Bb5': 'Bb', 'C5': 'C5'}
def riff(bar0, pat, vscale=1.0, label=True):
    out, cur, i = [], None, 0
    while i < 16:
        c = pat[i]; j = i + 1
        while j < 16 and pat[j] == '-': j += 1
        st = bar0 + i * S; ln = (j - i) * S
        if c in SYM:
            cur = SYM[c]
            out.append(ev(st, ln, LOWPC[cur], int(111 * vscale), accent=True, text=cur if label else None))
            harm(st, HNAME[cur])
        elif c == 'p':
            out.append(ev(st, ln, [CHUG[cur]], int(79 * vscale), palm=True))
        i = j
    for e in out: e['vel'] = max(15, min(127, e['vel']))
    return out

R_A  = 'D-pp.p..F-.pG---'
R_A2 = 'D-pp.p..F-.pG-.p'
R_B  = 'D-.p..p.C-B-....'
R_C  = 'D-pp..p.B---C-.p'

def strum(bar0, chord, pat, base=0):
    out = []
    for i, c in enumerate(pat):
        if c in 'Xxg':
            j = i + 1
            while j < len(pat) and pat[j] == '-': j += 1
            shape = HIGH[chord] if c != 'g' else HIGH[chord][:2]
            out.append(ev(bar0 + i * S, (j - i) * S, shape, VEL[c], accent=(c == 'X'),
                          text=chord if i == 0 else None, palm=(c == 'g')))
    return out

rg, bass, cln, rho, vox, drm = [], [], [], [], [], []

# ---------- bass helpers ----------
def bline(bar0, items):         # items: (16th offset, pitch name, 16ths)
    for o, p, n in items:
        bass.append(ev(bar0 + o * S, n * S, [place(P(p), BAS, 0, 7)], 95))
B_A = [(0,'D1',2),(4,'A1',2),(6,'A1',1),(7,'G1',1),(8,'F1',2),(10,'F1',1),(12,'G1',4)]
B_A2 = [(0,'D1',2),(4,'A1',2),(6,'A1',1),(7,'G1',1),(8,'F1',2),(10,'F1',1),(12,'G1',3)]
B_B = [(0,'D1',2),(4,'A1',2),(8,'C2',2),(10,'Bb1',2),(12,'F1',2),(14,'F1',1),(15,'E1',1)]
B_C = [(0,'D1',2),(4,'A1',1),(5,'A1',1),(7,'C2',1),(8,'Bb1',4),(12,'C2',2),(14,'C2',1),(15,'E1',1)]
B_C_TO_BB = B_C[:-1] + [(15,'C2',1)]

# ---------- clean guitar helper ----------
def cline(bar0, items, vel=79, lo=5, hi=17):
    prev = 12
    for o, p, n in items:          # o, n in slots (12 per quarter)
        s, f = place(P(p), GTR, lo, hi, prev); prev = f
        cln.append(ev(bar0 + o, n, [(s, f)], vel))
# theme: "key motif"  D5 . . C5 | A4 . C5 . | D5 ----- .   then answer F5 . . D5 | C5 . A4 . | D5 held
MOTIF_CALL = [(0,'D5',9),(9,'C5',3),(12,'A4',6),(18,'C5',6),(24,'D5',18)]
MOTIF_ANS  = [(0,'F5',9),(9,'D5',3),(12,'C5',6),(18,'A4',6),(24,'D5',24)]
ANS_B = [(36,'D5',3),(39,'C5',3),(42,'D5',6)]           # beats 3-4 of riff bar B
ANS_C = [(24,'F5',6),(30,'D5',6),(36,'C5',12)]          # beats 3-4 of riff bar C

# ---------- drums ----------
KD = {'k': 36, 's': 38, 'c': 37, 'h': 42, 'o': 46, 'C': 49, 'r': 51, 't': 48, 'm': 45, 'f': 41, 'l': 39}
def drums(bar0, rows, unit=S):
    hits = {}
    for inst, row in rows.items():
        for i, ch in enumerate(row):
            if ch in 'Xxg':
                hits.setdefault(i, []).append((KD[inst], VEL[ch]))
    for i in sorted(hits):
        hs = hits[i]
        drm.append(ev(bar0 + i * unit, unit, [(k + 1, p) for k, (p, v) in enumerate(hs)],
                      max(v for p, v in hs), no_tie=True))

HAT8 = 'x-g-x-g-x-g-x-g-'
D_INTRO1 = dict(h='x-x-x-x-x-x-x-x-', c='----x-------x---')
D_INTRO2 = dict(h='x-x-x-x-x-x-x-x-', c='----x-------x---', k='X-------------x-')
D_VA = dict(h=HAT8, s='----X-------X---', k='X--x----X--x----')
D_VB = dict(h='x-g-x-g-x-g-x-o-', s='----X--g----X---', k='X-----x-X-x-----')
D_VA2 = dict(h=HAT8, s='----X-------X--g', k='X--x----X--x----')
D_VC = dict(h=HAT8, s='----X-------X-g-', k='X--x-x--X---x---')
D_FILL = dict(h='x-g-x-g-........', s='----X-----g-x-x-', k='X--x----X-------', t='--------x-------', m='----------x-----', f='-------------x-x')
def verse_drums(starts, ride=False, ghost=False):
    for i, b in enumerate(starts):
        k = i % 4
        d = [D_VA, D_VB, D_VA2 if ghost else D_VA, D_VC][k]
        d = dict(d)
        if ride: d['h'] = 'x-x-x-x-x-x-x-x-'.replace('x', 'g'); d['r'] = 'x---x---x---x---'
        if i == 0: d['C'] = 'X---------------'
        if i == len(starts) - 1: d = dict(D_FILL)
        drums(b, d)

# ================= INTRO =================
cline(INTRO[0], MOTIF_CALL, 95)
cline(INTRO[1], MOTIF_ANS, 95)
harm(INTRO[0], 'Dm')
drums(INTRO[0], D_INTRO1); drums(INTRO[1], D_INTRO2)
rg += riff(INTRO[2], R_A); rg += riff(INTRO[3], R_B)
bline(INTRO[2], B_A); bline(INTRO[3], B_B)
d = dict(D_VA); d['C'] = 'X---------------'; drums(INTRO[2], d)
drums(INTRO[3], dict(h='x-g-x-g-x-g-....', s='----X-------x-x-', k='X-----x-X-------', f='------------x-x-'))

# ---------- rhodes ----------
RH = {'Dm': ['D4','F4','A4'], 'Bb': ['D4','F4','Bb4'], 'C': ['E4','G4','C5'], 'Gm': ['D4','G4','Bb4'],
      'Am': ['E4','A4','C5'], 'F': ['F4','A4','C5']}
def rchord(slot, n, name, vel=63, text=True, top=None):
    ps = [P(x) for x in RH[name]]
    if top: ps = ps[1:] + [P(top)]
    notes, used = [], set()
    for p in sorted(ps, reverse=True):
        for s, t in enumerate(GTR):
            if s + 1 not in used and 0 <= p - t <= 12:
                notes.append((s + 1, p - t)); used.add(s + 1); break
    rho.append(ev(slot, n, notes, vel, text=name if text else None))

# ---------- voice helpers ----------
LYR = []
VP = {'D': 'D4', 'F': 'F4', 'C': 'C4', 'A': 'A3', 'G': 'G4'}
def flow(start, cells, words, contour, unit_beat=Q, compound=False):
    syl = words.replace('-', ' ').split()
    hits, pos = [], start
    for tok in cells:
        if tok[0] == 'Q':
            step, chars = 8, tok[1:]
        elif compound:
            step, chars = 6, tok
        elif len(tok) == 4:
            step, chars = 3, tok
        else:
            step, chars = 4, tok
        for ch in chars:
            if ch == 'x': hits.append([pos, step])
            elif ch == '-': hits[-1][1] += step
            pos += step
    assert len(hits) == len(syl) == len(contour), (words, len(hits), len(syl), len(contour))
    for (s, n), c in zip(hits, contour):
        p = P(VP[c]) if c in VP else P(c)
        vox.append(ev(s, n, [place(p, VOX, 0, 14)], 95))
    LYR.append(words)

def sing(start, items, words):  # items: (16th offset, 16ths, pitch)
    syl = words.replace('-', ' ').split()
    assert len(items) == len(syl), (words, len(items), len(syl))
    for o, n, p in items:
        vox.append(ev(start + o * S, n * S, [place(P(p), VOX, 0, 14)], 95))
    LYR.append(words)

# ================= VERSE 1 =================
RIFF4 = [R_A, R_B, R_A, R_C]; BASS4 = [B_A, B_B, B_A, B_C]
for i, b in enumerate(V1):
    rg += riff(b, RIFF4[i % 4]); bline(b, B_C_TO_BB if i == len(V1) - 1 else BASS4[i % 4])
    if i >= 8:
        if i % 4 == 1: cline(b, ANS_B, 63)
        if i % 4 == 3: cline(b, ANS_C, 63)
verse_drums(V1[:8]); verse_drums(V1[8:], ghost=True)
V1L = [
 (['x-xx','x-x-','xxx-','x-x-','x---','....'], 'Mid-night the phone lights up a-gain on the dash', 'DDFDDDFDDDC'),
 (['xxxx','x-x-','x-xx','x-x-','x---','....'], 'Nurse off a dou-ble shift her keys be-hind the glass', 'DDDFDDDDFDDC'),
 (['..xx','x-xx','x-x-','xx-.','x---','....'], 'I kneel with a pick and a ten-sion wrench', 'DDDDFDDFDC'),
 (['x-x-','xxx-','..x-','x-x-','x-x-','....'], 'Feel five lit-tle pins they give one by one', 'DDFDDDDFDC'),
 (['x-xx','x-xx','x-x-','xx-x','x---','....'], 'One a. m. a kid on a drain-pipe he\'s shak-ing', 'FDDDDDFDDDDC'),
 (['x-xx','xx-x','..x-','xxx-','x---','....'], 'Swears he was stud-y-ing his mom is wait-ing', 'DDFDDDDDFDC'),
 (['..xx','x-x-','x-.x','xxxx','x-x-','....'], 'I don\'t ask ques-tions I just turn the cyl-in-der', 'DDFDDDDFDDDC'),
 (['xx-x','x-x-','xx-x','x-x-','x---','....'], 'Ev-ery lock\'s a heart-beat if you lis-ten close', 'DDDFDDDDFDD'),
]
for k, (cells, w, c) in enumerate(V1L):
    flow(V1[2 * k], cells, w, c)

# ================= HOOKS =================
HOOK_CH = ['Bb', 'C', 'Dm', 'Dm', 'Bb', 'C', 'Gm', 'Am']
HOOK_LINES = [
 ([(0,3,'D5'),(3,1,'C5'),(4,4,'Bb4'),(8,2,'D5'),(10,2,'C5'),(16,8,'G4')], 'Turn it slow feel the pin'),
 ([(0,3,'A4'),(3,1,'C5'),(4,4,'D5'),(8,2,'C5'),(10,2,'A4'),(12,2,'C5'),(16,8,'D5')], 'Ev-ery door lets some-one in'),
 ([(0,3,'D5'),(3,1,'C5'),(4,4,'Bb4'),(8,2,'D5'),(10,2,'F5'),(12,2,'D5'),(16,8,'C5')], 'Three a. m. the cit-y sleeps'),
 ([(0,2,'D5'),(2,2,'D5'),(4,4,'Bb4'),(8,2,'G4'),(10,2,'Bb4'),(12,2,'C5'),(16,12,'A4')], 'I\'m the one who holds the keys'),
]
FINAL_L4 = ([(0,2,'D5'),(2,2,'D5'),(4,4,'Bb4'),(8,2,'G4'),(10,2,'Bb4'),(12,2,'C5'),(16,16,'D5')], 'Some-one held the door for me')
HOOK_ANS = {1: [(24,'D5',6),(30,'C5',6),(36,'G4',12)], 3: [(24,'A4',6),(30,'C5',6),(36,'D5',12)],
            5: [(24,'D5',6),(30,'C5',6),(36,'G4',12)], 7: [(36,'C5',6),(42,'E5',6)]}
POLY = 'X--x--x--x--X-x-'
def hook(starts, kind, endappr=None):
    chords = list(HOOK_CH)
    if kind == 'final': chords[7] = 'Dm'
    for i, b in enumerate(starts):
        ch = chords[i]; harm(b, ch)
        # rhythm guitar
        if kind == 'h1':
            pat = 'X-x-X-x-X-x-x-x-' if i % 2 == 0 else 'X-------x-x-X---'
        else:
            pat = POLY if i % 4 != 3 else 'X-------x--x-x--'
        if kind == 'final' and i == 7: pat = 'X---------------'
        rg.extend(strum(b, ch, pat))
        # bass follows the guitar accents; on-beats root/5th, last off-beat a step to the next root
        root = {'Bb':'Bb1','C':'C2','Dm':'D2','Gm':'G1','Am':'A1'}[ch]
        fifth = {'Bb':'F2','C':'G1','Dm':'A1','Gm':'D2','Am':'E2'}[ch]
        nxt = chords[i + 1] if i + 1 < 8 else None
        appr = {('Bb','C'):'D2', ('C','Dm'):'C2', ('Dm','Dm'):'D2', ('Dm','Bb'):'C2', ('Gm','Am'):'Bb1',
                ('Gm','Dm'):'C2'}.get((ch, nxt), fifth)
        if nxt is None and endappr: appr = endappr
        if 'X--x--x--x--X-x-' == pat:
            items = [(0,root,3),(3,root,3),(6,root,3),(9,root,3),(12,fifth,2),(14,appr,2)]
        elif pat.startswith('X-x-'):
            items = [(0,root,4),(4,fifth,2),(6,fifth,2),(8,root,4),(12,fifth,2),(14,appr,2)]
        elif pat == 'X---------------':
            items = [(0,root,16)]
        else:
            items = [(0,root,6),(6,root,2),(8,fifth,3),(11,fifth,1),(12,root,2),(14,appr,2)]
        bline(b, items)
        # rhodes
        if kind != 'h1' or i >= 4:
            if kind == 'final' and i == 7: rchord(b, 48, ch, 79)
            else:
                rchord(b, 21, ch, 63); rchord(b + 24, 18, ch, 63, text=False)
        # clean guitar answers / lead
        if kind == 'h2' and i in HOOK_ANS: cline(b, HOOK_ANS[i], 79)
        if kind == 'final':
            TRIP = {0:['D5','F5','D5'], 1:['E5','G5','E5'], 2:['F5','D5','A4'], 3:['A4','D5','F5'],
                    4:['D5','F5','D5'], 5:['G5','E5','C5'], 6:['D5','Bb4','G4'], 7:None}
            if TRIP[i]:
                for k, p in enumerate(TRIP[i]): cline(b, [(k * 16, p, 16)], 63)
            else:
                cline(b, MOTIF_CALL, 79)
        # drums
        d = dict(h='x-x-x-x-x-x-x-o-', s='----X-------X---', k='X--x--x--x--X-x-' if pat == POLY else 'X-x-----X-x-----')
        if kind == 'h1': d['k'] = 'X-------X-x-----' if i % 2 == 0 else 'X-----x-X-------'
        if kind == 'final': d['l'] = '----x-------x---'; d['h'] = 'x-x-x-x-x-x-x-x-'.replace('x','g'); d['r'] = 'x-x-x-x-x-x-x-x-'
        if i == 0: d['C'] = 'X---------------'
        if i == 4: d['C'] = 'x---------------'
        if i == 7 and kind != 'final': d = dict(h='x-x-x-x-........', s='----X---X-x-x-xX', k='X-------X-------', f='----------x---x-')
        if i == 7 and kind == 'final': d = dict(C='X---------------', k='X---------------')
        drums(b, d)
    for k, (items, words) in enumerate(HOOK_LINES):
        if kind == 'final' and k == 3: items, words = FINAL_L4
        sing(starts[2 * k], items, words)
hook(H1, 'h1', 'E1')

# ================= VERSE 2 (triplet flow) =================
RIFF4b = [R_A2, R_B, R_A, R_C]; BASS4b = [B_A2, B_B, B_A, B_C]
for i, b in enumerate(V2):
    rg += riff(b, RIFF4b[i % 4], 0.9); bline(b, BASS4b[i % 4])
    if i % 4 == 1: cline(b, ANS_B, 63)
    if i % 4 == 3: cline(b, ANS_C, 63)
    # rhodes off-beat stabs (one sixteenth) with the chord in force
    for sl, nm in [(6, 'Dm'), (18, 'Dm')]:
        rchord(b + sl, 3, nm, 47, text=False)
verse_drums(V2, ride=True)
V2L = [
 (['xxx','x-x','xxx','xx-','x-x','x--','...','...'], 'Three a. m. the last call an old wom-an on the stairs', 'DDDFDDDFDDDDC'),
 (['xxx','x-x','xxx','x-x','xx-','---','...','...'], 'Six-ty years in that flat now the bank owns the place', 'DDFDDDDDFDDC'),
 (['Qxxx','x-x','x-x','Qxxx','...','...'], 'She don\'t want to stay she just wants to see', 'FDDDCFDDDC'),
 (['xxx','x-x','x--','xxx','x-x','x--','...','...'], 'The kit-chen one more time the win-dow and the sea', 'DDDFDCDDDFDC'),
 (['Qxxx','xxx','xxx','Qxxx','...','...'], 'So I break my own rule and I let her walk in', 'DDFDDDDDFDDC'),
 (['xxx','x-x','x--','xxx','x--','x--','...','...'], 'She thanks ev-ery wall then I lock it a-gain', 'DDFDCDDDFDD'),
]
for k, (cells, w, c) in enumerate(V2L):
    flow(V2[2 * k], cells, w, c)

# ================= KNOCK (2/4) =================
for i, b in enumerate(KN):
    harm(b, 'Dm')
    pat = [(0, 4), (12, 4)] if i == 0 else [(0, 4), (12, 3), (18, 3)]
    for o, n in pat:
        rg.append(ev(b + o, n, LOWPC['D5'], 111, stacc=True, accent=True, text='D5' if o == 0 else None))
        bass.append(ev(b + o, n, [place(P('D1'), BAS, 0, 7)], 111))
    drums(b, dict(s='X---X---', k='X---X---', C='X-------' if i == 0 else '--------') if i == 0 else dict(s='X---X-X-', k='X---X-X-', f='------x-'))
sing(KN[0], [(0,4,'D4'),(4,4,'D4')], 'Knock knock')
sing(KN[1], [(0,4,'F4'),(4,4,'D4')], 'lock-smith')

hook(H2, 'h2', 'A1')

# ================= BRIDGE (12/8) =================
BR_CH = ['Gm', 'Dm', 'Bb', 'C']
ARP = {'Gm': ['G3','D4','Bb3','G4','D4','Bb3','D4','G3'], 'Dm': ['D4','A3','F3','D4','A3','F3','A3','D4'],
       'Bb': ['Bb3','F4','D4','Bb4','F4','D4','F4','Bb3'], 'C': ['C4','G4','E4','C5','G4','E4','G4','C4']}
ARP_RH = ['x.x', 'xxx', 'x.x', 'x..']     # eighth slots per dotted beat (x = note)
for i, b in enumerate(BR):
    ch = BR_CH[i]; harm(b, ch)
    seq = iter(ARP[ch]); prev = 5
    for beat, cell in enumerate(ARP_RH):
        for k, cc in enumerate(cell):
            if cc == 'x':
                s, f = place(P(next(seq)), GTR, 0, 10, prev); prev = f
                cln.append(ev(b + beat * 18 + k * 6, 6, [(s, f)], 63, ring=False))
    rchord(b, 36, ch, 47); rchord(b + 36, 36, ch, 47, text=False)
    root = {'Gm':'G1','Dm':'D2','Bb':'Bb1','C':'C2'}[ch]; fifth = {'Gm':'D2','Dm':'A1','Bb':'F2','C':'G1'}[ch]
    nxt = {'Gm':'D2','Dm':'Bb1','Bb':'C2','C':'D2'}[ch]
    appr = {'Gm':'C2','Dm':'C2','Bb':'D2','C':'E1'}[ch]
    for o, p, n in [(0,root,18),(18,fifth,12),(30,root,6),(36,root,18),(54,fifth,12),(66,appr,6)]:
        bass.append(ev(b + o, n, [place(P(p), BAS, 0, 7)], 79))
    if i < 3:
        drums(b, dict(h='xgxxgxxgxxgx', k='X.......x...', s='......X.....', C='x...........' if i == 0 else '............'), unit=6)
    else:
        drums(b, dict(h='xgxxgxxg....', k='X.......x...', s='......X..xxX', t='.........x..', f='...........x'), unit=6)
        for k in range(12):                      # crescendo eighth strums back into the band
            rg.append(ev(b + k * 6, 6, HIGH['C'], [47,47,47,63,63,63,79,79,79,95,111,127][k],
                         text='C' if k == 0 else None, palm=(k < 6)))
BRL = [
 (['x-x','xx-','x--','...'], 'Dawn on the ring road', ['D5','Bb4','G4','Bb4','D5']),
 (['x-x','xx-','x--','...'], 'I\'m fi-nal-ly home', ['A4','D5','C5','A4','D5']),
 (['x-x','xx-','x--','...'], 'Key snaps in my door', ['F5','D5','C5','Bb4','D5']),
 (['x-x','xx-','x--','...'], 'she o-pens it wide', ['G4','C5','E5','D5','E5']),
]
for k, (cells, w, c) in enumerate(BRL):
    flow(BR[k], cells, w, c, compound=True)

# ================= TRADE =================
T1 = [(0,'D1',2),(2,'D1',1),(3,'G1',1),(4,'A1',2),(6,'A1',1),(7,'C2',1),(8,'D2',3),(11,'Bb1',1),(12,'A1',2),(14,'F1',1),(15,'E1',1)]
T3 = [(0,'A1',2),(2,'C2',1),(3,'C2',1),(4,'D2',3),(7,'Bb1',1),(8,'A1',2),(10,'A1',1),(11,'G1',1),(12,'A1',2),(14,'F1',1),(15,'E1',1)]
harm(TR[0], 'Dm'); harm(TR[2], 'Dm')
bline(TR[0], T1); bline(TR[2], T3)
rg += riff(TR[1], R_A); bline(TR[1], [(0,'D1',2)])
rg += riff(TR[3], R_C); bline(TR[3], B_C_TO_BB)
drums(TR[0], dict(h='x-g-x-g-x-g-x-g-', k='X-------X-------', c='----x-------x---'))
drums(TR[1], dict(h=HAT8, s='----X-------X---', k='X--x----X--x----', C='X---------------'))
drums(TR[2], dict(h='x-g-x-g-x-g-x-g-', k='X-----x-X-------', c='----x-------x-x-'))
drums(TR[3], dict(h='x-g-x-g-........', s='----X-------X-xX', k='X--x----X--x----', m='--------x-x-----', f='----------------'))

hook(H3, 'final')

# ================= OUTRO =================
OUT_R = [R_A, R_B, R_A2]
for i, b in enumerate(OUTRO[:3]):
    rg += riff(b, OUT_R[i], [0.9, 0.75, 0.6][i]); bline(b, [B_A, B_B, B_A2][i])
cline(OUTRO[0], MOTIF_CALL, 79); cline(OUTRO[1], MOTIF_ANS, 63)
rg.append(ev(OUTRO[3], 48, LOWPC['D5'], 79, text='D5')); harm(OUTRO[3], 'Dm')
bass.append(ev(OUTRO[3], 48, [place(P('D1'), BAS, 0, 7)], 79))
cline(OUTRO[3], [(0, 'D5', 48)], 63)
rchord(OUTRO[2], 48, 'Dm', 31)
drums(OUTRO[0], dict(h=HAT8, s='----X-------X---', k='X--x----X--x----'))
drums(OUTRO[1], dict(h='g-g-g-g-g-g-g-g-', s='----x-------x---', k='x-----x-x-------'))
drums(OUTRO[2], dict(h='g---g---g---g---', c='----g-------g---', k='x-------x-------'))
drums(OUTRO[3], dict(C='x---------------', k='x---------------'))

# ================= render =================
DUR = {48:(1,False), 36:(2,True), 24:(2,False), 18:(4,True), 12:(4,False), 9:(8,True), 6:(8,False), 3:(16,False)}
TRIPV = {8: 4, 4: 8}
def chunks(bar, s, n):
    out = []
    while n > 0:
        if s % 3 == 0 and n % 3 == 0:
            if bar['meter'] == '12/8':
                pos = s % 18
                if pos == 0: c = 18 if n >= 18 else 12 if n >= 12 else 6 if n >= 6 else 3
                elif pos == 6: c = 12 if n >= 12 else 6 if n >= 6 else 3
                elif pos == 12: c = 6 if n >= 6 else 3
                else: c = 3
            else:
                pos = s % 12
                if pos == 0:
                    if s == 0 and n >= 48 and bar['len'] == 48: c = 48
                    elif s % 24 == 0 and n >= 24: c = 24
                    elif n >= 12: c = 12
                    elif n >= 9: c = 9
                    elif n >= 6: c = 6
                    else: c = 3
                elif pos == 3: c = 9 if n >= 9 else 6 if n >= 6 else 3
                elif pos == 6: c = 6 if n >= 6 else 3
                else: c = 3
            out.append((c, False))
        else:
            assert s % 4 == 0 and n % 4 == 0, (s, n)
            c = 8 if n >= 8 else 4
            out.append((c, True))
        s += c; n -= c
    return out

def add(voice, bar, o, n, e=None, cont=False, chord_txt=True):
    for k, (c, trip) in enumerate(chunks(bar, o, n)):
        if trip: dur = Duration(value=TRIPV[c], isDotted=False, tuplet=Tuplet(3, 2))
        else:
            val, dot = DUR[c]; dur = Duration(value=val, isDotted=dot)
        beat = Beat(voice, duration=dur)
        if e is None or (e.get('no_tie') and (k > 0 or cont)):
            beat.status = BeatStatus.rest
        else:
            beat.status = BeatStatus.normal
            tied = k > 0 or cont
            for st, fr in e['notes']:
                nt = Note(beat, value=fr, velocity=e['vel'], string=st,
                          type=NoteType.tie if tied else NoteType.normal)
                nt.effect.palmMute = bool(e.get('palm'))
                nt.effect.staccato = bool(e.get('stacc')) and not tied
                nt.effect.accentuatedNote = bool(e.get('accent')) and not tied
                beat.notes.append(nt)
            if not tied and e.get('text'):
                beat.text = e['text']
        voice.beats.append(beat)

song = Song(); song.title = 'The Night Locksmith'; song.artist = 'Daily song for Mario - 2026-12-31'
song.tempo = TEMPO; song.measureHeaders = []; song.tracks = []
tick = 960
for i, b in enumerate(BARS):
    h = MeasureHeader(number=i + 1, start=tick)
    h.timeSignature = TimeSignature(); h.timeSignature.numerator = b['ts'][0]
    h.timeSignature.denominator = Duration(value=b['ts'][1])
    if b['marker']: h.marker = Marker(title=b['marker'])
    song.measureHeaders.append(h); tick += b['len'] * 80

def render(track, events):
    events = sorted(events, key=lambda e: e['start'])
    starts = [b['start'] for b in BARS]; per = [[] for _ in BARS]
    for i, e in enumerate(events):
        if i + 1 < len(events):
            e['length'] = min(e['length'], events[i + 1]['start'] - e['start'])
        assert e['length'] > 0, (track.name, e)
        s, n, cont = e['start'], e['length'], False
        while n > 0 and s < cursor:
            b = bisect.bisect_right(starts, s) - 1
            o = s - starts[b]; m = min(n, BARS[b]['len'] - o)
            per[b].append((o, m, e, cont)); s += m; n -= m; cont = True
            if e.get('no_tie'): break
    for b, bar in enumerate(BARS):
        meas = Measure(track, song.measureHeaders[b]); v = meas.voices[0]; cur = 0
        for o, n, e, cont in per[b]:
            if o > cur: add(v, bar, cur, o - cur)
            add(v, bar, o, n, e, cont); cur = o + n
        if cur < bar['len']: add(v, bar, cur, bar['len'] - cur)
        track.measures.append(meas)

def mk(num, name, tuning, inst, chan, events, perc=False):
    t = Track(song, number=num, name=name, isPercussionTrack=perc)
    t.strings = [GuitarString(i + 1, p) for i, p in enumerate(tuning)]
    t.channel = MidiChannel(channel=chan, effectChannel=chan + 1 if chan != 9 else 9, instrument=inst)
    t.measures = []; render(t, events); song.tracks.append(t); return t

mk(1, 'Rhythm Guitar (distortion)', GTR, 30, 0, rg)
mk(2, 'Clean Guitar (theme)', GTR, 27, 2, cln)
mk(3, 'Bass (picked)', BAS, 34, 4, bass)
mk(4, 'Rhodes', GTR, 4, 6, rho)
mk(5, 'Voice (rap + hook)', VOX, 53, 10, vox)
mk(6, 'Drums', [0] * 6, 0, 9, drm, perc=True)

lyr = gp.Lyrics(trackChoice=5)
lyr.lines[0].startingMeasure = 1
lyr.lines[0].lyrics = '\n'.join(LYR)
song.lyrics = lyr
gp.write(song, OUT)

import json
json.dump(dict(harm=HARM, bars=[(b['start'], b['len'], b['meter']) for b in BARS], lyrics=LYR),
          open(os.path.join(os.path.dirname(OUT), 'night_locksmith_plan.json'), 'w'))
print('wrote', OUT, 'bars', len(BARS), 'seconds', round(cursor / Q * 60 / TEMPO, 1))
