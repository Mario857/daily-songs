"""Song 4 (2026-12-04): 'Corner Store, 3 A.M.' - boom-bap hip-hop groove with a rapped vocal line,
C minor, 90 BPM, 4/4 with swing-16th hats on a triplet grid and a 3-against-4 polymeter hook."""
import sys, json
sys.path.insert(0, '/workspace/songs/2026-12-04')
import gpcore
from gpcore import *
import gpcore_triplet as gt
from gpcore_triplet import trender
from theory import midi, chord_pcs, chord_root_fifth

TEMPO = 90
# C natural minor: C D Eb F G Ab Bb
SCALE = [0, 2, 3, 5, 7, 8, 10]
def M(n, o): return midi(n, o)
S = lambda x: 3 * x          # sixteenth slot -> units
T = lambda x: 2 * x          # eighth-triplet index within ... (helper)

GTR = [64, 59, 55, 50, 45, 40]
BASS = [43, 38, 33, 28]

reset()
SEC = {}
def sec(name, n):
    SEC[name] = section(name, n, '4/4') + 1
sec('Intro (3-against-4 hook)', 4)
sec('Verse 1', 12)
sec('Hook', 8)
sec('Verse 2', 12)
sec('Hook 2', 4)
sec('Breakdown (half-time)', 8)
sec('Verse 3 (polymeter accents)', 8)
sec('Final hook', 8)
sec('Outro (hook returns)', 4)
BAR_START = {i + 1: b['start'] * 3 for i, b in enumerate(gpcore.BARS)}   # units
def bs(bar): return BAR_START[bar]
NBARS = len(gpcore.BARS)
print('bars', NBARS)

H = {}
def setH(b0, lst):
    for i, c in enumerate(lst):
        H[b0 + i] = c
LOOP = ['Cm', 'Cm', 'Ab', 'Bb']
setH(1, LOOP)
for b in range(5, 69, 4):
    setH(b, LOOP)
assert len(H) == NBARS, (len(H), NBARS)

# voicings high-string-first (guitar/keys): minor 7 / add9 colours, mid register
VOIC = {
    'Cm':  ['x', 4, 5, 5, 3, 'x'],      # Eb G C Eb
    'Ab':  [4, 4, 5, 6, 6, 4],          # Ab Eb C Ab Eb Ab
    'Bb':  [6, 6, 7, 8, 8, 6],          # Bb F D Bb F Bb
}
STAB = {                                # smaller chord stabs for the keys/guitar chops (top strings)
    'Cm':  [3, 4, 5, 'x', 'x', 'x'],    # G Eb C
    'Ab':  [4, 4, 5, 'x', 'x', 'x'],    # Ab Eb C
    'Bb':  [6, 6, 7, 'x', 'x', 'x'],    # Bb F D
}
CHOP = {                                # single-note chop pitches (sample-chop style, chord tones)
    'Cm': [(0, 'C', 4), (2, 'Eb', 4), (4, 'G', 4)],
    'Ab': [(0, 'C', 4), (2, 'Eb', 4), (4, 'Ab', 4)],
    'Bb': [(0, 'D', 4), (2, 'F', 4), (4, 'Bb', 4)],
}

keys = TrackBuilder(GTR, 'Electric Piano (chop)')
ld = TrackBuilder(GTR, 'Lead Synth')
ba = TrackBuilder(BASS, 'Bass')
dr = TrackBuilder([0] * 6, 'Drums')
vo = TrackBuilder(GTR, 'Rap Vocal')
sy = TrackBuilder(GTR, 'Synth doubling rap')

def chop_note(tb, slot_units, ln_units, nm, oc, vel=MED, ring=False):
    st, fr = tb.pitch(M(nm, oc), 0, 17)
    tb.put(slot_units, ln_units, [(st, fr, 'normal')], vel, ring=ring)

# ---------------- HOOK MOTIF "corner light": 3-against-4 polymeter accents ----------------
# Three-sixteenth dotted-eighth accents: units 0, 9, 18, 27, 36, 45 (every 3 sixteenths) over the 4/4 grid.
# Pitches: C Eb G | Bb Ab G  (call) ; answer drops to Eb
HOOK_POS = [0, 9, 18, 27, 36, 45]
HOOK_A = [('C', 4), ('Eb', 4), ('G', 4), ('Bb', 4), ('Ab', 4), ('G', 4)]
HOOK_B = [('G', 4), ('Ab', 4), ('Bb', 4), ('G', 4), ('Eb', 4), ('C', 4)]
def hook(tb, bar, notes=HOOK_A, vel=ACC, ln=9):
    s = bs(bar)
    c = H[bar]
    if notes is HOOK_A:
        notes = {'Cm': HOOK_A, 'Ab': [('C', 4), ('Eb', 4), ('Ab', 4), ('C', 5), ('Bb', 4), ('Ab', 4)],
                 'Bb': [('D', 4), ('F', 4), ('Bb', 4), ('D', 5), ('C', 5), ('Bb', 4)]}[c]
    else:
        notes = {'Cm': HOOK_B, 'Ab': [('Ab', 4), ('Bb', 4), ('C', 5), ('Ab', 4), ('Eb', 4), ('C', 4)],
                 'Bb': [('Bb', 4), ('C', 5), ('D', 5), ('Bb', 4), ('F', 4), ('D', 4)]}[c]
    for pos, (nm, oc) in zip(HOOK_POS, notes):
        chop_note(tb, s + pos, ln, nm, oc, vel, ring=True)

# Intro 1-4: hook on keys, bass root pulses
for k in range(4):
    hook(keys, 1 + k, HOOK_A if k % 2 == 0 else HOOK_B)

# ================= CHOPS (keys) =================
def keys_chop(bar, kind):
    """sample-chop style: short chord stabs on a swung/syncopated grid."""
    s = bs(bar)
    c = H[bar]
    notes = keys.shape(STAB[c])
    if kind == 'verse':
        # stab on 1, and-of-2 (swung late = unit 22), beat 4
        for off, ln, vel in ((0, 6, MED), (22, 4, GHO + 16), (36, 6, MED)):
            keys.put(s + off, ln, notes, vel, stacc=True, **({'text': c} if off == 0 else {}))
    elif kind == 'hook':
        for off, ln, vel in ((6, 3, GHO + 16), (24, 6, MED), (42, 3, GHO + 16)):
            keys.put(s + off, ln, notes, vel, stacc=True, **({'text': c} if off == 6 else {}))
    elif kind == 'sparse':
        keys.put(s + 0, 24, keys.shape(VOIC[c]), GHO + 16, ring=True, text=c)


# ================= arrangement (68 bars) =================
# 1-4 Intro | 5-16 V1 | 17-24 Hook | 25-36 V2 | 37-40 Hook2 | 41-48 Breakdown | 49-56 V3 | 57-64 Final hook | 65-68 Outro
for b in range(5, 17):
    keys_chop(b, 'verse')
for b in range(17, 25):
    hook(ld, b, HOOK_A if (b - 17) % 2 == 0 else HOOK_B, vel=MED)
for b in range(25, 37):
    keys_chop(b, 'verse')
for b in range(37, 41):
    hook(ld, b, HOOK_A if (b - 37) % 2 == 0 else HOOK_B, vel=MED)
for b in range(41, 49):
    keys_chop(b, 'sparse')
for b in range(49, 57):
    keys_chop(b, 'verse')
for b in range(57, 65):
    hook(ld, b, HOOK_A if (b - 57) % 2 == 0 else HOOK_B, vel=ACC)
for b in range(65, 68):
    hook(keys, b, HOOK_A if (b - 65) % 2 == 0 else HOOK_B, vel=MED)
H[68] = 'Cm'
keys.put(bs(68), 48, keys.shape(VOIC['Cm']), MED, ring=True, text='Cm')

# ================= BASS =================
def bass_note(slot, ln, pc, oct_lo=28, vel=MED):
    midi_ = pc
    while midi_ < oct_lo: midi_ += 12
    while midi_ > oct_lo + 12: midi_ -= 12
    st, fr = ba.pitch(midi_, 0, 17)
    ba.put(slot, ln, [(st, fr, 'normal')], vel)

ROOT = {'Cm': 0, 'Ab': 8, 'Bb': 10}
FIFTH = {'Cm': 7, 'Ab': 3, 'Bb': 5}
def bass_bar(bar, style):
    s = bs(bar)
    c = H[bar]
    r, f = ROOT[c], FIFTH[c]
    if style == 'boom':
        # locks with kick: 1, the swung 'a' of 1 (unit 10), beat 3  -> long-short boom-bap bass
        bass_note(s + 0, 10, r, vel=MED)
        bass_note(s + 10, 14, r, vel=GHO + 16)
        bass_note(s + 24, 12, f, vel=MED)
        bass_note(s + 40, 8, r, vel=GHO + 16)
    elif style == 'root':
        bass_note(s + 0, 48, r, vel=MED)
    elif style == 'hook':
        # bass doubles hook rhythm (3-against-4 accents)
        for k, pos in enumerate(HOOK_POS):
            bass_note(s + pos, 6, r if k % 2 == 0 else f, vel=MED if k % 2 == 0 else GHO + 16)

for b in range(1, 5): bass_bar(b, 'hook')
for b in range(5, 17): bass_bar(b, 'boom')
for b in range(17, 25): bass_bar(b, 'hook')
for b in range(25, 37): bass_bar(b, 'boom')
for b in range(37, 41): bass_bar(b, 'hook')
for b in range(41, 45): pass                          # breakdown: bass out first half
for b in range(45, 49): bass_bar(b, 'root')
for b in range(49, 57): bass_bar(b, 'boom')
for b in range(57, 68): bass_bar(b, 'hook')
bass_note(bs(68), 48, 0, vel=ACC)

# ================= DRUMS (triplet grid; swung 16th hats = 3 + 3 sixteenths pattern per beat) =================
K, SN, HH, OH, CR, RD = 36, 38, 42, 46, 49, 51
# beat offsets in units: 0, 12, 24, 36. Swung-16th positions inside a beat: 0, 4, 6, 10 (triplet-16ths)
SW16 = [0, 4, 6, 10]

def drums(bar, hits):
    """hits: list of (gm, unit_offset, vel)"""
    s = bs(bar)
    byslot = {}
    for gm, off, vel in hits:
        byslot.setdefault(off, []).append((gm, vel))
    for off, lst in byslot.items():
        notes = []; v = 0; seen = set()
        for gm, vel in lst:
            if gm in seen: continue
            seen.add(gm); notes.append((len(notes) + 1, gm, 'normal')); v = max(v, vel)
        dr.put(s + off, 1, notes, v, no_tie=True)

def swung_hats(level_main=MED, level_soft=GHO, skip=()):
    out = []
    for beat in range(4):
        for k, p in enumerate(SW16):
            off = beat * 12 + p
            if off in skip: continue
            out.append((HH, off, level_main if k in (0, 2) else level_soft))
    return out

def d_intro(bar, k):
    h = [(RD, beat * 12 + p, MED if p == 0 else GHO) for beat in range(4) for p in (0, 4, 8)]
    if k >= 2:
        h += [(K, 0, ACC), (K, 30, MED), (SN, 12, ACC), (SN, 36, ACC)]
    drums(bar, h)

def d_verse(bar, k, var=0):
    h = swung_hats()
    kick = [(K, 0, ACC), (K, 22, MED)]                 # boom, and boom on swung 'and' of 2
    if k % 2 == 1:
        kick += [(K, 30, MED)]
    if var and k % 4 == 3:
        kick += [(K, 42, GHO + 16)]
    if k >= 8:
        kick += [(K, 16, GHO + 16)]                     # extra push on the 'e' of 2 in the second half of the verse
        h = [x for x in h if not (x[0] == HH and x[1] in (4, 28))] + [(OH, 46, GHO + 16)]
    sn = [(SN, 12, ACC), (SN, 36, ACC)]
    if k % 2 == 1:
        sn += [(SN, 33, GHO)]                          # ghost snare before 4
    if k % 4 == 3:
        sn += [(SN, 44, GHO), (SN, 46, MED)]           # two-hit pickup into next bar
    drums(bar, h + kick + sn)

def d_hook(bar, k):
    h = swung_hats(MED, GHO)
    h += [(K, 0, ACC), (K, 22, MED), (K, 28, GHO + 16), (SN, 12, ACC), (SN, 36, ACC)]
    if k % 2 == 1:
        h += [(OH, 46, MED)]
    if k % 4 == 0:
        h += [(CR, 0, ACC)]
    if k % 4 == 3:
        h += [(SN, 42, GHO), (SN, 45, MED)]
    if k >= 4:
        h += [(K, 16, GHO + 16)]
    drums(bar, h)

def d_break(bar, k):
    if k < 4:
        h = [(HH, beat * 12, GHO) for beat in range(4)] + [(K, 0, MED)]
    else:
        # half-time: snare on 3
        h = swung_hats(GHO + 16, GHO) + [(K, 0, ACC), (K, 34, MED), (SN, 24, ACC)]
    if k == 7:
        h += [(SN, 40, MED), (SN, 44, ACC)]
    drums(bar, h)

def d_v3(bar, k):
    h = swung_hats()
    h += [(K, 0, ACC), (K, 22, MED), (SN, 12, ACC), (SN, 36, ACC)]
    # 3-against-4 polymeter accents on the rim/cross-stick every 3 sixteenths (units 0,9,18,27,36,45)
    for pos in HOOK_POS:
        if pos not in (0, 36):
            h.append((37, pos, GHO + 16))
    if k % 2 == 1:
        h += [(K, 30, MED)]
    if k % 4 == 3:
        h += [(SN, 44, GHO), (SN, 46, MED)]
    if k >= 4:
        h += [(OH, 22, GHO + 16)]
    drums(bar, h)

for k in range(4): d_intro(1 + k, k)
for k in range(12): d_verse(5 + k, k)
for k in range(8): d_hook(17 + k, k)
for k in range(12): d_verse(25 + k, k, var=1)
for k in range(4): d_hook(37 + k, k)
for k in range(8): d_break(41 + k, k)
for k in range(8): d_v3(49 + k, k)
for k in range(8): d_hook(57 + k, k)
for k in range(3): d_intro(65 + k, k + 2)
drums(68, [(K, 0, ACC), (CR, 0, ACC)])

# ================= RAP VOCAL =================
# Straight/swung 16th flow grid inside each beat (units): 0, 3, 6, 9 straight; swung uses 0, 4, 6, 10.
def F(p16):
    """flow position: p16 = sixteenth index 0..15 in the bar -> units on the swung grid
    (each beat: 16ths 0,1,2,3 -> units 0,4,6,10)."""
    beat, k = divmod(p16, 4)
    return beat * 12 + SW16[k]

_last = {'end': -1}
def rap(bar, items, voice_pc_oct=('C', 4), vel=ACC):
    """items: list of (p16, syllable_text, length_in_16ths_optional)."""
    s = bs(bar)
    notes = []
    texts = []
    for it in items:
        p16, txt = it[0], it[1]
        ln16 = it[2] if len(it) > 2 else 1
        st = F(p16)
        en = F(p16 + ln16) if p16 + ln16 <= 16 else 48
        notes.append((M(*voice_pc_oct), max(1, en - st), st))
        texts.append(txt)
    ly.sing(s, notes, ' '.join(texts))

ly = LyricPlacer(vo)
C4 = ('C', 4); Eb4 = ('Eb', 4); G4 = ('G', 4); Bb3 = ('Bb', 3); D4 = ('D', 4); F4 = ('F', 4); Ab4 = ('Ab', 4)

# Verse 1 (bars 5-16): the night-shift clerk and the kid at the window. 2-bar couplets.
rap(5,  [(0, 'Three'), (2, 'in'), (3, 'the'), (4, 'morn-'), (5, 'ing,'), (8, 'fluo-'), (10, 'res-'), (11, 'cent'), (12, 'hum')], C4)
rap(6,  [(0, 'Count-'), (2, 'ing'), (4, 'the'), (5, 'change'), (8, 'till'), (10, 'the'), (11, 'morn-'), (12, 'ing'), (14, 'comes')], C4)
rap(7,  [(0, 'Coff-'), (1, 'ee'), (2, 'gone'), (4, 'cold'), (6, 'and'), (8, 'the'), (9, 'ra-'), (10, 'di-'), (11, 'o'), (12, 'low')], Eb4)
rap(8,  [(0, 'Same'), (2, 'old'), (4, 'songs'), (6, 'that'), (8, 'I'), (10, 'al-'), (11, 'read-'), (12, 'y'), (14, 'know')], Eb4)
rap(9,  [(0, 'Kid'), (2, 'at'), (3, 'the'), (4, 'win-'), (5, 'dow'), (8, 'with'), (9, 'a'), (10, 'note-'), (11, 'book'), (12, 'tight')], C4)
rap(10, [(0, 'Writ-'), (2, 'ing'), (4, 'down'), (6, 'rhymes'), (8, 'by'), (10, 'the'), (11, 'cor-'), (12, 'ner'), (14, 'light')], C4)
rap(11, [(0, 'He'), (2, 'says'), (4, 'Mis-'), (5, 'ter,'), (8, 'you'), (10, 'got'), (11, 'a'), (12, 'min-'), (14, 'ute?')], G4)
rap(12, [(0, 'I'), (2, 'got'), (4, 'a'), (6, 'whole'), (8, 'night'), (10, 'shift'), (12, 'in'), (14, 'it')], G4)
rap(13, [(0, 'He'), (2, 'reads'), (4, 'me'), (6, 'a'), (8, 'verse'), (10, 'a-'), (11, 'bout'), (12, 'his'), (14, 'block')], Eb4)
rap(14, [(0, 'A-'), (1, 'bout'), (2, 'his'), (4, 'moms'), (6, 'and'), (8, 'the'), (10, 'cor-'), (11, 'ner'), (12, 'store'), (14, 'clock')], Eb4)
rap(15, [(0, 'I'), (2, 'used'), (4, 'to'), (6, 'write'), (8, 'like'), (10, 'that'), (12, 'back'), (14, 'then')], C4)
rap(16, [(0, 'Be-'), (2, 'fore'), (4, 'the'), (6, 'rent'), (8, 'and'), (10, 'the'), (12, 'night'), (14, 'shift'), (15, 'came')], C4)

# Hook (17-24): chanted hook on the 3-against-4 positions (sixteenth indices 0,3,6,9,12,15)
def hook_rap(start, texts_a, texts_b=None, nbars=8):
    pos16 = [0, 3, 6, 9, 12, 15]
    for k in range(nbars):
        bar = start + k
        tx = texts_a if (k % 4) < 2 else (texts_b or texts_a)
        if k % 2 == 1:
            tx = tx[1]
        else:
            tx = tx[0]
        rap(bar, [(p, t, 3) for p, t in zip(pos16, tx)], G4 if k % 2 == 0 else Eb4)
HA_ = [('Cor-', 'ner', 'store,', 'three', 'A.', 'M.'), ('Keep', 'the', 'light', 'on', 'for', 'them')]
HB_ = [('Cor-', 'ner', 'store,', 'three', 'A.', 'M.'), ('Ev-', 'ery', 'dream', 'starts', 'a-', 'gain')]
hook_rap(17, HA_, HB_)
# Verse 2 (25-36): backstory - the clerk used to rap, lost the notebook
rap(25, [(0, 'I'), (2, 'had'), (4, 'a'), (5, 'note-'), (6, 'book'), (8, 'full'), (10, 'of'), (11, 'ci-'), (12, 'phers'), (14, 'too')], C4)
rap(26, [(0, 'Wrote'), (2, 'on'), (3, 'the'), (4, 'bus'), (6, 'and'), (8, 'the'), (10, 'lunch'), (11, 'line'), (12, 'queue')], C4)
rap(27, [(0, 'Then'), (2, 'my'), (4, 'pops'), (6, 'got'), (8, 'sick'), (10, 'and'), (11, 'the'), (12, 'bills'), (14, 'came')], Eb4)
rap(28, [(0, 'And'), (2, 'the'), (4, 'rhymes'), (6, 'got'), (8, 'bur-'), (9, 'ied'), (10, 'un-'), (11, 'der'), (12, 'the'), (14, 'shame')], Eb4)
rap(29, [(0, 'Now'), (2, 'I'), (4, 'scan'), (6, 'the'), (8, 'cans'), (10, 'and'), (11, 'the'), (12, 'lot-'), (13, 'to'), (14, 'slips')], C4)
rap(30, [(0, 'While'), (2, 'the'), (4, 'kid'), (6, 'keeps'), (8, 'writ-'), (9, 'ing'), (10, 'with'), (11, 'his'), (12, 'lips')], C4)
rap(31, [(0, 'He'), (2, 'asks'), (4, 'me'), (6, 'to'), (8, 'hear'), (10, 'his'), (11, 'sec-'), (12, 'ond'), (14, 'verse')], G4)
rap(32, [(0, 'And'), (2, 'I'), (4, 'hear'), (6, 'my'), (8, 'own'), (10, 'voice'), (12, 're-'), (14, 'hearse')], G4)
rap(33, [(0, 'So'), (2, 'I'), (4, 'pull'), (6, 'a'), (8, 'pen'), (10, 'from'), (11, 'the'), (12, 'reg-'), (13, 'is-'), (14, 'ter')], Eb4)
rap(34, [(0, 'And'), (2, 'I'), (4, 'write'), (6, 'one'), (8, 'line'), (10, 'just'), (11, 'for'), (12, 'the'), (14, 'kid')], Eb4)
rap(35, [(0, 'He'), (2, 'reads'), (4, 'it'), (6, 'twice'), (8, 'and'), (10, 'he'), (12, 'grins'), (14, 'wide')], C4)
rap(36, [(0, 'Says'), (2, 'Mis-'), (3, 'ter,'), (4, 'you'), (6, 'still'), (8, 'got'), (10, 'it'), (12, 'in-'), (14, 'side')], C4)

hook_rap(37, HA_, HB_, 4)

# Breakdown (41-48): half-time, reflective
rap(41, [(0, 'Some'), (4, 'nights'), (8, 'the'), (12, 'street'), (14, 'goes')], Eb4)
rap(43, [(0, 'qui-'), (4, 'et'), (8, 'as'), (12, 'a'), (14, 'prayer')], Eb4)
rap(45, [(0, 'And'), (4, 'I'), (8, 're-'), (10, 'mem-'), (12, 'ber')], C4)
rap(47, [(0, 'why'), (4, 'I'), (8, 'start-'), (10, 'ed'), (14, 'there')], C4)

# Verse 3 (49-56): passing it on, the open mic
rap(49, [(0, 'Next'), (2, 'Fri-'), (3, 'day'), (4, 'the'), (6, 'kid'), (8, 'brings'), (10, 'a'), (11, 'fly-'), (12, 'er'), (14, 'in')], C4)
rap(50, [(0, 'O-'), (1, 'pen'), (2, 'mic'), (4, 'at'), (6, 'the'), (8, 'laun-'), (9, 'dro-'), (10, 'mat'), (12, 'at'), (14, 'ten')], C4)
rap(51, [(0, 'He'), (2, 'says'), (4, 'come'), (6, 'through'), (8, 'Mis-'), (9, 'ter,'), (10, "don't"), (12, 'be'), (14, 'shy')], Eb4)
rap(52, [(0, 'I'), (2, 'clock'), (4, 'out'), (6, 'ear-'), (7, 'ly'), (8, 'so'), (10, 'I'), (12, "won't"), (14, 'miss'), (15, 'it')], Eb4)
rap(53, [(0, 'The'), (2, 'room'), (4, 'is'), (6, 'small'), (8, 'but'), (10, 'the'), (12, 'beat'), (14, 'is'), (15, 'fat')], G4)
rap(54, [(0, 'He'), (2, 'goes'), (4, 'first'), (6, 'and'), (8, 'the'), (10, 'crowd'), (12, 'goes'), (14, 'mad')], G4)
rap(55, [(0, 'Then'), (2, 'he'), (4, 'calls'), (6, 'my'), (8, 'name'), (10, 'to'), (11, 'the'), (12, 'stage')], Eb4)
rap(56, [(0, 'And'), (2, 'I'), (4, 'open'), (6, 'up'), (8, 'that'), (10, 'old'), (12, 'page')], Eb4)

hook_rap(57, HA_, HB_)

# Outro
rap(65, [(p, t, 3) for p, t in zip([0, 3, 6, 9, 12, 15], ['Cor-', 'ner', 'store,', 'three', 'A.', 'M.'])], G4)
rap(66, [(p, t, 3) for p, t in zip([0, 3, 6, 9, 12, 15], ['Keep', 'the', 'light', 'on', 'for', 'them'])], Eb4)
ly.sing(bs(67), [(M('C', 4), 24)], 'Light')

for e in vo.ev:
    sy.ev.append(dict(e, vel=GHO, notes=list(e['notes'])))

# ================= write file =================
song = new_song('Corner Store, 3 A.M.', TEMPO, artist='Music Producer (for Mario)')
t_keys = add_track('Electric Piano (chop)', GTR, 4, 0)
t_ld = add_track('Lead Synth (hook)', GTR, 81, 1)
t_ba = add_track('Bass', BASS, 33, 2)
t_dr = add_track('Drums', [0] * 6, 0, 9, percussion=True)
t_vo = add_track('Rap Vocal', GTR, 53, 3)
t_sy = add_track('Synth doubling rap', GTR, 81, 4)
for t, tb in ((t_keys, keys), (t_ld, ld), (t_ba, ba), (t_dr, dr), (t_vo, vo), (t_sy, sy)):
    trender(t, tb.ev)
attach_lyrics(5, ly.lyrics_string())
OUT = '/workspace/songs/2026-12-04/04_Corner_Store_3AM_boom-bap-rap_C-minor.gp5'
gp.write(gpcore.song, OUT)
secs = gpcore.dur_seconds(TEMPO)
print('wrote', OUT, 'bars', NBARS, 'slots', gpcore.cursor, 'dur %d:%04.1f' % (secs // 60, secs % 60))

bar_chords = []
for b in range(1, NBARS + 1):
    c = H[b]
    bar_chords.append([[0, ROOT[c], FIFTH[c], chord_pcs(c)]])
cfg = dict(scale=SCALE, bass_track=3, chord_tracks=[1], drum_track=4, bar_chords=bar_chords, doubling_pairs=[[5, 6]])
json.dump(cfg, open(OUT.replace('.gp5', '_verify.json'), 'w'))
