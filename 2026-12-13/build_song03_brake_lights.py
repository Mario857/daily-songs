"""Song 03 (2026-12-13): 'Brake Lights on Lamar' - Memphis-style phonk rap groove.
Eb natural minor (Eb F Gb Ab Bb Cb Db; the loop is i - bVI - bVII: Ebm | Cb Db). 132 BPM with a half-time feel (clap on 3),
4/4 throughout, 100 bars = 3:01.8.
Research (2026-12-13): Memphis/classic phonk ~130-145 BPM, snare/clap on beat three so it grooves at half speed; a pitched 808
cowbell carries a 1-2 bar minor-key loop of short 16ths and triplets with small gaps and an octave jump at the end of the bar;
the 808 is tuned to the key and glides into the next note at the end of a bar; trap kit: sparse kick on 1 plus a syncopated kick
late in the bar, hats in straight 8ths with bursts of triplets, snare rolls every 4th/8th bar; Memphis chants / triplet flow;
one repeated minor riff rather than lush chords (cedarsoundstudios.com 'How to make phonk beats' 2026-10; neume.io 'How to make
phonk' 2026-10; bpmlab.io 'How to make phonk beats' 2026-11; LANDR 'What is phonk').
Tracks: Cowbell (GM agogo, the pitched-bell lead), Guitar (Eb standard: Eb2 Ab2 Db3 Gb3 Bb3 Eb4, overdrive, palm-muted low riff and
power chords in the hooks), 808 (synth bass on a 5-string Eb-standard bass staff Bb0 Eb1 Ab1 Db2 Gb2, glides), Pad (choir, only in hooks and bridge),
Voice (rap verses in 8th-note TRIPLET flow, sung hook), Drums.
Story: big brother built a candy-red Cressida, raced it on Lamar and died one wet July night; three years later the younger
brother (15) restores it, gets called to the midnight race under the overpass where his brother's name is sprayed in white,
watches the light turn green, doesn't move - and drives home slow to his mother, brake lights on.
Engine: mixed-grid units (beat = 420; straight 16th = 105; 8th triplet = 140; 16th triplet = 70)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpcore
from gpcore import *
from voicing import chord_notes
from day09kit import N, Hand, Drums, Voice, write, BS
import day09kit, theory
day09kit.NAMES['Cb'] = -1                         # Cb1 = B0 (spelled as in Eb minor)
_pc = theory.pc_of
theory.pc_of = lambda n: 11 if n.strip() == 'Cb' else _pc(n)

TEMPO = 132
SCALE = [3, 5, 6, 8, 10, 11, 1]                  # Eb F Gb Ab Bb Cb Db
GTR = [63, 58, 54, 49, 44, 39]                   # Eb standard
BASS = [42, 37, 32, 27, 22]                      # 5-string Eb-standard bass staff (Bb0 Eb1 Ab1 Db2 Gb2) for the 808
BELL = [84, 79, 74, 69, 64, 59]
STD = [64, 59, 55, 50, 45, 40]
Q, S, ET, ST3 = 420, 105, 140, 70
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '03_Brake_Lights_on_Lamar_phonk-rap_E-flat-minor_Eb-standard.gp5')
reset()
SEC = {}
def sec(name, n): SEC[name] = section(name, n) // 16 + 1
sec('Intro (cowbell alone)', 4)                         # 1
sec('Hook', 8)                                          # 5
sec('Verse 1 (big bro)', 16)                            # 13
sec('Hook 2', 8)                                        # 29
sec('Verse 2 (the call)', 16)                           # 37
sec('Bridge: green light (stripped)', 8)                # 53
sec('Drift: 808 and guitar trade (808 leads)', 8)       # 61
sec('Verse 3 (home slow)', 16)                          # 69
sec('Final hook', 8)                                    # 85
sec('Outro', 8)                                         # 93
NB = len(gpcore.BARS); assert NB == 100
INTRO, HK1, V1, HK2, V2, BR, DRIFT, V3, HKF, OUTRO = SEC.values()

cb = TrackBuilder(BELL, 'Cowbell (agogo)')
gt = TrackBuilder(GTR, 'Guitar (Eb standard)')
bs8 = TrackBuilder(BASS, '808 Bass')
pd = TrackBuilder(BELL, 'Pad (choir)')
vo = TrackBuilder(STD, 'Voice')
dr = TrackBuilder([0] * 6, 'Drums')
ch_ = Hand(cb, 0, 20, 5); gh = Hand(gt, 0, 12, 1); b8 = Hand(bs8, 0, 9, 1); ph = Hand(pd, 0, 20, 5)
V = Voice(vo, Hand(vo, 0, 14, 4))

# ---------------- harmony per bar: list of (slot, chord) ----------------
H = {}
LOOP = [[(0, 'Ebm')], [(0, 'Cb'), (8, 'Db')]]               # verse loop (2 bars)
HOOKH = [[(0, 'Ebm')], [(0, 'Ebm')], [(0, 'Cb')], [(0, 'Db')]]
def seth(b0, n, pat):
    for k in range(n): H[b0 + k] = pat[k % len(pat)]
def chord_at(t):
    bar = t // (16 * S) + 1; o = (t - BS(bar)) / S; ch = H[bar][0][1]
    for s_, c in H[bar]:
        if s_ <= o + 1e-6: ch = c
    return ch
TONES = {'Ebm': ('Bb3', 'Gb3', 'Eb3'), 'Cb': ('Gb3', 'Eb3', 'Eb3'), 'Db': ('Ab3', 'F3', 'Db3')}   # rap pitches: strong, weak, line end
ROOT = {'Ebm': 'Eb1', 'Cb': 'Cb1', 'Db': 'Db1'}
FIFTH = {'Ebm': 'Bb1', 'Cb': 'Gb1', 'Db': 'Ab1'}

def gr_of(p, ln):
    return 'straight' if p % S == 0 and ln % S == 0 else 'trip'

# ---------------- cowbell loop (2 bars): short 16ths, gaps, octave jump at the end ----------------
BELL_A = [(0, 'Eb5'), (3, 'Eb5'), (6, 'Gb5'), (8, 'Bb4'), (10, 'Eb5'), (12, 'Db5'), (15, 'Eb6')]
BELL_B = [(0, 'Eb5'), (3, 'Eb5'), (6, 'Gb5'), (8, 'F5'), (10, 'Ab5'), (12, 'F5'), (14, 'Db5'), (15, 'Db6')]
BELL_C = [(0, 'Eb5'), (3, 'Eb5'), (6, 'Gb5'), (8, 'Eb5'), (10, 'Ab5'), (12, 'Gb5'), (14, 'Db5'), (15, 'Eb6')]      # hook bar over Cb (no F against the Gb)
BELL_D = [(0, 'Db5'), (3, 'Db5'), (6, 'F5'), (8, 'Ab5'), (10, 'F5'), (12, 'Eb5'), (14, 'Db5'), (15, 'Db6')]       # hook bar over Db (no Gb against the F)
BELL_A2 = [(0, 'Eb5'), (3, 'Eb5'), (6, 'Gb5'), (8, 'Bb4'), (10, 'Eb5'), (12, 'Gb5'), (14, 'Eb5')]      # variation: no jump, ends low
BELL_POLY = [(0, 'Eb5'), (3, 'Gb5'), (6, 'Eb5'), (9, 'Gb5'), (12, 'Eb5'), (15, 'Gb5')]                # dotted 8ths: 3 against 4
BELL_POLY_B = [(2, 'Eb5'), (5, 'F5'), (8, 'Ab5'), (11, 'F5'), (14, 'Ab5')]                              # continues the 3-cycle across the barline (over Db)
BELL_POLY_E = [(2, 'Eb5'), (5, 'Gb5'), (8, 'Bb4'), (11, 'Db5'), (14, 'Bb4')]                             # same cycle over Ebm
def bell(bar, pat, vel=95, loud=()):
    for i, (p, m) in enumerate(pat):
        cb.put(BS(bar) + p * S, S, [ch_(m)], 111 if i in loud or p == 0 else vel, grid='straight')

# ---------------- guitar ----------------
# shapes from pitches (Eb standard high->low 63 58 54 49 44 39)
PC = {'E5': [(6, 0, 'normal'), (5, 2, 'normal'), (4, 2, 'normal')],      # Eb2 Bb2 Eb3
      'C5': [(5, 3, 'normal'), (4, 5, 'normal')],                        # Cb3 Gb3
      'D5': [(5, 5, 'normal'), (4, 7, 'normal')],                        # Db3 Ab3
      'e': [(6, 0, 'normal')], 'c': [(5, 3, 'normal')], 'd': [(5, 5, 'normal')], 'g': [(6, 3, 'normal')]}   # palm-muted roots (g = Gb2)
GL = {'E5': 'Ebm', 'C5': 'Cb', 'D5': 'Db'}
GV_A = [(0, 2, 'E5', 'X'), (3, 1, 'e', 'p'), (6, 1, 'e', 'p'), (10, 2, 'e', 'p'), (11, 1, 'g', 'p')]          # 1, 1a, 2&, 3&(kick), 3a
GV_B = [(0, 4, 'C5', 'X'), (6, 1, 'c', 'p'), (8, 4, 'D5', 'X'), (14, 1, 'd', 'p')]
GV_A2 = [(0, 2, 'E5', 'X'), (3, 1, 'e', 'p'), (7, 1, 'e', 'p'), (10, 2, 'e', 'p')]                            # permutation: 2e -> 2a
GH_A = [(0, 16, 'E5', 'R')]; GH_B = [(0, 8, 'E5', 'R'), (10, 1, 'e', 'p'), (11, 1, 'e', 'p'), (12, 4, 'E5', 'X')]
GH_C = [(0, 16, 'C5', 'R')]; GH_D = [(0, 12, 'D5', 'R'), (14, 1, 'd', 'p'), (15, 1, 'd', 'p')]
GEV = []      # (abs unit start, len, kind) for the bass push logic
def guitar(bar, pat, vel=(111, 79)):
    for p, ln, nm, k in pat:
        acc = k in 'XR'
        e = gt.put(BS(bar) + p * S, ln * S, PC[nm], vel[0] if acc else vel[1], palm=(k == 'p'), ring=(k == 'R'), accent=(k == 'X'), grid='straight')
        if acc: e['text'] = {'E5': 'Eb5', 'C5': 'Cb5', 'D5': 'Db5'}[nm]
        GEV.append((BS(bar) + p * S, ln * S, acc))

# ---------------- 808: long roots with glides, short pushes into the guitar's rests ----------------
def b808(bar, toks, vel=111):
    for it in toks:
        p, ln, m = it[:3]; slide = len(it) > 3 and it[3]
        bs8.put(BS(bar) + p, ln, [b8(m)], vel, grid=gr_of(p, ln), slide=slide)
B_A = [(0, 10 * S, 'Eb1'), (10 * S, 2 * S, 'Eb1'), (14 * S, 2 * S, 'Db1', True)]           # glide on the last note into the next bar
B_B = [(0, 6 * S, 'Cb1'), (6 * S, 2 * S, 'Cb1'), (8 * S, 6 * S, 'Db1'), (14 * S, 2 * S, 'Db1', True)]
B_HK = {0: [(0, 12 * S, 'Eb1'), (14 * S, 2 * S, 'Eb1')], 1: [(0, 8 * S, 'Eb1'), (8 * S, 2 * S, 'Bb1'), (10 * S, 2 * S, 'Eb1'), (14 * S, 2 * S, 'Db1', True)],
        2: [(0, 12 * S, 'Cb1'), (14 * S, 2 * S, 'Db1')], 3: [(0, 12 * S, 'Db1'), (12 * S, 2 * S, 'Ab1'), (14 * S, 2 * S, 'Db1', True)]}

# ---------------- voice ----------------
def rap(bar, pat, text, vel=95):
    """pat: 12 chars on the 8th-triplet grid (3 per beat): x = syllable onset, - = hold, . = rest"""
    assert len(pat) == 12, pat
    on = [i for i, c in enumerate(pat) if c == 'x']
    spec = []
    for j, i in enumerate(on):
        n = 1
        while i + n < 12 and pat[i + n] == '-': n += 1
        p = BS(bar) + i * ET
        st, wk, end = TONES[chord_at(p)]
        m = end if j == len(on) - 1 else (st if i % 3 == 0 else wk)
        spec.append((p, n * ET, m, 'trip'))
    V.sing(spec, text, vel=vel)
def sing(bar, toks, text):
    V.sing([(BS(bar) + p * S, ln * S, m) for p, ln, m in toks], text)

# ================= Intro 1-4: cowbell alone, then the 808 =================
seth(INTRO, 4, LOOP)
for k in range(4): bell(INTRO + k, BELL_A if k % 2 == 0 else BELL_B, vel=79)
for k in (2, 3): b808(INTRO + k, B_A if k % 2 == 0 else B_B, vel=95)

# ================= Hooks =================
def hook(b0, l2='red as a scar', final=False):
    seth(b0, 8, HOOKH)
    for k in range(8):
        bell(b0 + k, [BELL_A, BELL_A, BELL_C, BELL_D][k % 4] if not (final and k == 7) else BELL_D[:6], vel=95)
        guitar(b0 + k, [GH_A, GH_B, GH_C, GH_D][k % 4])
        b808(b0 + k, B_HK[k % 4])
        if k % 4 != 1:
            ch = H[b0 + k][0][1]
            pd.put(BS(b0 + k), (2 if k % 4 == 0 else 1) * 16 * S, chord_notes(pd, {'Ebm': ['Gb4', 'Bb4'], 'Cb': ['Gb4', 'Eb5'], 'Db': ['F4', 'Ab4']}[ch]), 63, grid='straight')
    sing(b0, [(0, 3, 'Bb3'), (3, 3, 'Db4'), (6, 2, 'Eb4'), (8, 4, 'Gb4'), (12, 14, 'Eb4')], 'Brake lights on La-mar')
    sing(b0 + 2, [(0, 3, 'Gb4'), (3, 3, 'Gb4'), (6, 2, 'Eb4'), (8, 20, 'Eb4')], l2)
    sing(b0 + 4, [(0, 4, 'Gb4'), (4, 2, 'Eb4'), (6, 10, 'Db4'), (16, 4, 'Gb4'), (20, 2, 'Eb4'), (22, 8, 'Bb3')], 'Slow it down, slow it down')
    sing(b0 + 6, [(0, 2, 'Eb4'), (2, 2, 'Eb4'), (4, 2, 'Gb4'), (6, 2, 'Eb4'), (8, 6, 'Db4'), (16, 12, 'F4')], 'I ain\'t go-in\' that far')
hook(HK1); hook(HK2)

# ================= Verses: triplet flow =================
def verse(b0, bars, sparse_first=False):
    seth(b0, 16, LOOP)
    for k in range(16):
        bell(b0 + k, (BELL_A if k % 4 == 0 else BELL_A2) if k % 2 == 0 else BELL_B, vel=79)
        if not (sparse_first and k < 4):
            guitar(b0 + k, (GV_A if k % 4 < 2 else GV_A2) if k % 2 == 0 else GV_B)
        b808(b0 + k, B_A if k % 2 == 0 else B_B)
    for k, (pat, txt) in enumerate(bars):
        if txt: rap(b0 + k, pat, txt)
V1L = [
 ('xxxxxxxxxxx-', 'Big bro built a Cres-si-da in Grand-ma\'s yard'),
 ('xxxxxxxxxx-.', 'can-dy red, the col-or of a fresh scar'),
 ('xxxxxxxxxxx-', 'Sat-ur-day nights on La-mar he was the star'),
 ('xxxxxxxxxxx.', 'neigh-bor-hood kids used to chase him in the dark'),
 ('xxxxxxxxxxx-', 'mo-tor like a choir in the church of the street'),
 ('xxx.xxxxx-..', 'sprayed his name on the bridge in white'),
 ('xxx.xxxxxx-.', 'one wet night in the heat of Ju-ly'),
 ('xx.xx.xxxxxx', 'brake lights, then no lights, then the si-rens cried'),
 ('xxx.xxxxxx-.', 'Ma kept the keys in a cof-fee can'),
 ('xxx.xxxxxx-.', 'car sat cov-ered for a whole three years'),
 ('xxxxxxxxxx-.', 'I was twelve, now I\'m fif-teen, got his hands'),
 ('xxx.xxx.xxx-', 'got his eyes, got his ways, got his fears'),
 ('xxxxxxxxxxx-', 'pulled off the tarp in the mid-dle of the night'),
 ('xxx.xxxxxx-.', 'dust on the hood like snow in the light'),
 ('xxx.xxxxxxx-', 'turned the key, she coughed, then she came a-live'),
 ('xxxxxxxxxxx.', 'heard my bro-ther laugh from the pas-sen-ger side')]
V2L = [
 ('xxxxxxxxxxx-', 'Spent the sum-mer with a wrench and a flash-light'),
 ('xxx.xxxxxx-.', 'You-Tube vid-e-os and his old notes'),
 ('xx.xx.xxx-..', 'new belts, new plugs, same old ghost'),
 ('xxxxxxxxxx-.', 'run-nin\' in the wires when the en-gine goes'),
 ('xxx.xxxxxx-.', 'word got a-round that the red car\'s back'),
 ('xxx.xxxxxx-.', 'boys from the o-ver-pass hit my phone'),
 ('xxx.xxxxxx-.', 'race at the riv-er road, mid-night, flat'),
 ('xxxxxxxxxx-.', 'win-ner takes the pink slip, lo-ser walks home'),
 ('xxx.xxx.x-..', 'Ma said ba-by, don\'t you dare'),
 ('xxx.xxx.x-..', 'I said Ma, it\'s on-ly one'),
 ('xxx...xxx-..', 'she said that\'s what he said'),
 ('xxx.xxx.x-..', 'then she turned and closed the door'),
 ('xxx.xxxxxx-.', 'Fri-day night and the town is hum-min\''),
 ('xxx.xxxxxx-.', 'sub-woof-ers shak-in\' the gas sta-tion'),
 ('xxx.xxxxx-..', 'twen-ty cars lined up un-der-neath'),
 ('xxx.xxxxxx-.', 'the bridge where my bro-ther wrote his name')]
V3L = [
 ('xxxxxxxxxx-.', 'Watched their tail-lights die on the riv-er bend'),
 ('xxxxxxxxxx-.', 'smoke in the air like the end of a song'),
 ('xxx.xxxxxx-.', 'put it in first, let the mo-tor breathe'),
 ('xxx.xxxxxx-.', 'rolled down La-mar with the win-dows down'),
 ('xxx.xxxxxx-.', 'ev-ery red light I stopped like a prayer'),
 ('xxx.xxxxxx-.', 'ev-ery stop sign I gave it the time'),
 ('xxx.xxxxxx-.', 'pulled in the yard and my Ma was there'),
 ('xxx.xxxxxx-.', 'porch light on at a quar-ter to nine'),
 ('xxx.xxxxxx-.', 'she ain\'t say no-thin\', just held my face'),
 ('xxxxxxxxxx-.', 'I gave her the keys and the cof-fee can'),
 ('xxx...xxx-..', 'some cars race, some cars wait'),
 ('xxx.xxxxx-..', 'some cars car-ry you home a-gain'),
 ('xxx.xxxxxx-.', 'Big bro, I ain\'t win, but I came home'),
 ('xxx.xxxxx-..', 'red paint shin-in\' un-der yard lights'),
 ('xxx.xxxxxx-.', 'brake lights on and I\'m tak-in\' it slow'),
 ('xx.xxx.xx-..', 'tak-in\' it, tak-in\' it slow')]
verse(V1, V1L, sparse_first=True); verse(V2, V2L); verse(V3, V3L)

# ================= Bridge 53-60: stripped, half-time, cowbell in dotted 8ths (3 against 4), sung =================
seth(BR, 8, [[(0, 'Cb')], [(0, 'Db')], [(0, 'Ebm')], [(0, 'Ebm')]])
for k in range(8):
    ch = H[BR + k][0][1]
    bell(BR + k, [BELL_POLY, BELL_POLY_B, BELL_POLY, BELL_POLY_E][k % 4], vel=63)
    b808(BR + k, [(0, 16 * S, ROOT[ch])], vel=95)
    if k % 4 != 3: pd.put(BS(BR + k), (2 if k % 4 == 2 else 1) * 16 * S, chord_notes(pd, {'Cb': ['Gb4', 'Eb5'], 'Db': ['F4', 'Ab4'], 'Ebm': ['Gb4', 'Bb4']}[ch]), 79, grid='straight')
for k in range(0, 8, 4): guitar(BR + k + 3, [(12, 4, 'E5', 'X')])
sing(BR, [(0, 4, 'Eb4'), (4, 4, 'Eb4'), (8, 8, 'Gb4'), (16, 2, 'F4'), (18, 2, 'F4'), (20, 4, 'Ab4'), (24, 8, 'Ab4')], 'Light turns green and I don\'t move')
sing(BR + 2, [(0, 2, 'Bb3'), (2, 6, 'Db4'), (8, 2, 'Eb4'), (10, 6, 'Gb4'), (16, 2, 'Gb4'), (18, 6, 'Eb4'), (24, 2, 'Db4'), (26, 6, 'Eb4')], 'his name in white a-bove the road')
sing(BR + 4, [(0, 2, 'Eb4'), (2, 2, 'Eb4'), (4, 2, 'Gb4'), (6, 2, 'Eb4'), (8, 8, 'Eb4'), (16, 4, 'F4'), (20, 12, 'Ab4')], 'ev-ery-bo-dy gone but me')
sing(BR + 6, [(0, 2, 'Bb3'), (2, 2, 'Bb3'), (4, 4, 'Db4'), (8, 4, 'Eb4'), (12, 4, 'Gb4'), (16, 4, 'Eb4'), (20, 10, 'Eb4')], 'and the en-gine sing-ing low')

# ================= Drift 61-68: 808 and guitar trade in 4/4 (the 808 leads, Schism-style) =================
seth(DRIFT, 8, LOOP)
LEAD808 = [(0, 3 * S, 'Eb1'), (3 * S, 3 * S, 'Gb1'), (6 * S, 2 * S, 'Ab1', True), (8 * S, ET, 'Bb1'), (8 * S + ET, ET, 'Ab1'), (8 * S + 2 * ET, ET, 'Gb1')]
LEAD808B = [(0, 3 * S, 'Cb1'), (3 * S, 3 * S, 'Cb1'), (6 * S, 2 * S, 'Db1', True), (8 * S, ET, 'Db1'), (8 * S + ET, ET, 'Ab1'), (8 * S + 2 * ET, ET, 'Db1')]
GANS = [(12, 1, 'e', 'p'), (13, 1, 'e', 'p'), (14, 2, 'E5', 'X')]            # guitar answers in beat 4
GANS_B = [(12, 1, 'd', 'p'), (13, 1, 'd', 'p'), (14, 2, 'D5', 'X')]
for k in range(8):
    bell(DRIFT + k, BELL_A if k % 2 == 0 else BELL_B, vel=63)
    if k < 4:            # 808 owns beats 1-3, guitar answers in beat 4
        b808(DRIFT + k, LEAD808 if k % 2 == 0 else LEAD808B)
        guitar(DRIFT + k, GANS if k % 2 == 0 else GANS_B)
    elif k < 6:          # swap: the guitar takes beats 1-2 with the verse cell, the 808 answers in 3-4
        guitar(DRIFT + k, [(0, 2, 'E5', 'X'), (3, 1, 'e', 'p'), (6, 1, 'e', 'p')] if k % 2 == 0 else [(0, 4, 'C5', 'X'), (6, 1, 'c', 'p')])
        b808(DRIFT + k, [(8 * S, ET, 'Bb1'), (8 * S + ET, ET, 'Ab1'), (8 * S + 2 * ET, ET, 'Gb1'), (12 * S, 4 * S, 'Eb1', True)] if k % 2 == 0 else
                        [(8 * S, ET, 'Db1'), (8 * S + ET, ET, 'Ab1'), (8 * S + 2 * ET, ET, 'Db1'), (12 * S, 4 * S, 'Db1', True)])
    else:                # together: unison on the verse groove
        guitar(DRIFT + k, GV_A if k % 2 == 0 else GV_B)
        b808(DRIFT + k, B_A if k % 2 == 0 else B_B)

# ================= Final hook + outro =================
hook(HKF, 'home to my Ma', final=True)
seth(OUTRO, 8, LOOP)
for k in range(8):
    if k < 6: bell(OUTRO + k, BELL_A if k % 2 == 0 else BELL_B, vel=79 - 8 * (k // 2))
    if k < 4: b808(OUTRO + k, B_A if k % 2 == 0 else B_B, vel=95)
    if k < 2: guitar(OUTRO + k, GV_A if k % 2 == 0 else GV_B)
rap(OUTRO + 2, 'xx.xxx.xx-..', 'tak-in\' it, tak-in\' it slow')
rap(OUTRO + 4, 'x--x--x-xx-.', 'brake lights on La-mar')
bs8.put(BS(OUTRO + 6), 2 * 16 * S, [b8('Eb1')], 79, grid='straight'); bell(OUTRO + 6, [(0, 'Eb5')], vel=63)
guitar(OUTRO + 6, [(0, 32, 'E5', 'R')])
seth(OUTRO + 6, 2, [[(0, 'Ebm')]])

# ---------------- 808 pushes: fill empty guitar-rest slots right before accented guitar hits on a beat ----------------
def sounding(tbs, t):
    out = []
    for tb in tbs:
        for e in tb.ev:
            if e['start'] <= t < e['start'] + e['length']:
                out += [tb.tuning[s_ - 1] + f for s_, f, typ in e['notes'] if typ != 'dead']
    return out
gspans = sorted((p, p + ln) for p, ln, a in GEV)
def g_on(t): return any(a <= t < b for a, b in gspans)
APP = {'Eb1': ['Db1', 'F1'], 'Cb1': ['Db1', 'Bb0'], 'Db1': ['Eb1', 'Cb1']}
pushes = 0
for p, ln, acc in GEV:
    if not acc or p % Q: continue
    bar = p // (16 * S) + 1
    if bar >= BR and bar < DRIFT + 8: continue        # leave the bridge and the trade as written
    q = p - S
    if g_on(q): continue
    # shorten a held 808 note so the push can sound in the rest
    hold = [e for e in bs8.ev if e['start'] < q < e['start'] + e['length']]
    if any(e['start'] == q for e in bs8.ev): continue
    tgt = ROOT[chord_at(p)]
    for m in APP[tgt] + [FIFTH[chord_at(q)]]:
        if N(m) % 12 in SCALE and not any((N(m) - x) % 12 in (1, 11) for x in sounding((vo, cb, pd), q)):
            for e in hold: e['length'] = q - e['start']
            bs8.put(q, S, [b8(m)], 95, grid='straight'); pushes += 1; break

# ---------------- drums (half-time: clap/snare on 3) ----------------
K_, SN, CLAP, RIM, HAT, OHAT, CRASH, T1, T3, COWB = 36, 38, 39, 37, 42, 46, 49, 48, 41, 56
DR = Drums(Q)
def dh(p, g, v):
    rel = p % Q
    DR.hit(p, g, v, grid='straight' if rel % S == 0 else 'trip')
def beat_bar(bar, kicks=(0, 10), roll=None, hats='8', crash=False, snare=True):
    b0 = BS(bar)
    for s in kicks: dh(b0 + s * S, K_, 111 if s == 0 else 95)
    if snare: dh(b0 + 8 * S, [SN, CLAP], 111)
    if hats == '8':
        for i in range(8): dh(b0 + i * 2 * S, HAT, 79 if i % 2 == 0 else 63)
    elif hats == 'trip':      # beat 4: a burst of 16th triplets (nested triplets on the Slow Triplets sheet)
        for i in range(6): dh(b0 + i * 2 * S, HAT, 79 if i % 2 == 0 else 63)
        for i in range(6): dh(b0 + 3 * Q + i * ST3, HAT, 63 + 8 * (i % 3))
    elif hats == 'trip8':     # beats 3-4 in 8th triplets
        for i in range(4): dh(b0 + i * 2 * S, HAT, 79 if i % 2 == 0 else 63)
        for i in range(6): dh(b0 + 2 * Q + i * ET, HAT, 79 if i % 3 == 0 else 63)
    if roll:
        for i in range(6): dh(b0 + 3 * Q + i * ST3, SN, 63 + 16 * (i // 2))     # 16th-triplet snare roll (nested triplets)
    if crash: dh(b0, CRASH, 111)
for k in (2, 3): beat_bar(INTRO + k, kicks=(0,), snare=(k == 3), hats='8' if k == 3 else None)
for b0 in (HK1, HK2, HKF):
    for k in range(8):
        beat_bar(b0 + k, kicks=(0, 10, 11) if k % 2 else (0, 10), hats='trip' if k % 2 else '8', crash=(k in (0, 4)), roll=(k == 7))
for b0 in (V1, V2, V3):
    for k in range(16):
        if b0 == V1 and k < 4: beat_bar(b0 + k, kicks=(0,), hats='8'); continue
        beat_bar(b0 + k, kicks=(0, 10) if k % 2 == 0 else (0, 8, 14), hats='trip8' if k % 4 == 3 else '8', roll=(k == 15), crash=(k == 0 and b0 != V1))
for k in range(8):
    b0 = BS(BR + k)
    dh(b0, K_, 95 if k % 2 == 0 else 79); dh(b0 + 8 * S, RIM, 79)
    if k % 2 == 1 and k != 7: dh(b0 + 11 * S, K_, 63)
    if k in (2, 3, 6):                      # floor tom doubles the cowbell's dotted-8th 3-against-4 cycle
        for p in ((0, 6, 12) if k % 2 == 0 else (2, 8, 14)): dh(b0 + p * S, T3, 63)
    for i in range(4): dh(b0 + i * Q, HAT, 63)
    if k == 7:
        for i in range(6): dh(b0 + 2 * Q + i * ET, SN, 63 + 8 * i)
for k in range(8):
    b0 = BS(DRIFT + k)
    for p, ln, m, *r in (LEAD808 if k % 2 == 0 else LEAD808B) if k < 4 else []:
        if p % S == 0: dh(b0 + p, K_, 95)
    beat_bar(DRIFT + k, kicks=(0,) if k < 6 else (0, 10), hats='trip8' if k in (3, 5) else '8', crash=(k in (0, 4, 6)))
for k in range(6): beat_bar(OUTRO + k, kicks=(0, 10) if k < 4 else (0,), hats='8' if k < 4 else None, snare=(k < 4))
dh(BS(OUTRO + 6), [K_, CRASH], 95)

for b in range(1, NB + 1): assert b in H, b
DR.flush(dr, gpcore.cursor * 105)
write(OUT, 'Brake Lights on Lamar', TEMPO,
      [(cb, 113, 0, False, 0), (gt, 29, 1, False, 0), (bs8, 38, 2, False, 0), (pd, 52, 3, False, 0), (vo, 53, 4, False, 0), (dr, 0, 9, True, 0)],
      H, SCALE, lyrics=(5, V.text()),
      extra_cfg=dict(bass_track=3, rhythm_tracks=[2], drum_track=6, vocal=True))
print(SEC, 'syllables', V.count, '808 pushes', pushes)
