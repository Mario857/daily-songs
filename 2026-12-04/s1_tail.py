# ================= BASS =================
def build_bass_from_rg():
    for e in sorted(rg.ev, key=lambda e: e['start']):
        lows = [GTR[st - 1] + fr for st, fr, typ in e['notes']]
        pc = min(lows) % 12
        midi = 24 + pc
        if midi < 28: midi += 12        # keep >= E1
        if midi > 40: midi -= 12        # keep <= E2
        dead = any(typ == 'dead' for _, _, typ in e['notes'])
        st, fr = ba.pitch(midi, 0, 19)
        ba.put(e['start'], e['length'], [(st, fr, 'dead' if dead else 'normal')], e['vel'], palm=e.get('palm', False))
build_bass_from_rg()
# intro 3-6: bass doubles the lead theme an octave+ below (same rhythm = shared rhythm of the theme)
lead_theme(3, -1, ba); lead_theme2(4, -1, ba); lead_theme(5, -1, ba); lead_theme2(6, -1, ba)

# ================= DRUMS =================
K, SN, HH, OH, CR, RD, T1, T2, FT = 36, 38, 42, 46, 49, 51, 48, 45, 41
def drum(bar, rows):
    drums_pattern(dr, bs(bar), rows)

drum(1, [(FT, 'X-------x-------'), (T2, '----x-------x---')])
drum(2, [(FT, 'X-------x-------'), (T2, '----x-------x---'), (SN, '------------x-x-')])
drum(3, [(K, 'X-XXX-XXX-XXX-XX'), (HH, 'x-x-x-x-x-x-x-x-'), (CR, 'X---------------')])
drum(4, [(K, 'X-XXX-XXX-XXX-XX'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')])
drum(5, [(K, 'X-XXX-XXX-XXX-XX'), (SN, '----X-------X---'), (RD, 'x-x-x-x-x-x-x-x-')])
drum(6, [(K, 'X-XXX-XX--------'), (SN, '----X---x-x-X-X-'), (T1, '--------X-X-----'), (FT, '------------X-X-')])

def d_riff(bar, k, fill=False, nbars=8):
    # kick locks to gallop rhythm of riff: 0 2 3 | 4 5 6 | 8 10 11 | 12 14 15
    if k % 2 == 0:
        rows = [(K, 'X-XXX-XXX-XXX-XX'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')]
    else:
        rows = [(K, 'X-X-X-X-X-XXX-X-'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')]
    if k == 0:
        rows.append((CR, 'X---------------'))
    if fill:
        rows = [(K, 'X-XXX-XX--------'), (SN, '----X---x-x-X-X-'), (T1, '--------X-X-----'), (FT, '------------X-X-')]
    drum(bar, rows)
for start, n in ((7, 8), (39, 4), (111, 8)):
    for k in range(n):
        d_riff(start + k, k, fill=(k == n - 1))

def d_verse(start, second=False):
    for k in range(16):
        if not second:
            if k < 8:
                rows = [(K, 'X-X-X-X-X-X-X-XX'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')]
            else:
                rows = [(K, 'X-XXX-XXX-X-X-XX'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')]
        else:
            if k < 8:
                rows = [(K, 'XXXXXXXXXXXXXXXX'), (SN, '----X-------X---'), (RD, 'x-x-x-x-x-x-x-x-')]
            else:
                rows = [(K, 'XXX-XXX-XXX-XXXX'), (SN, '----X-------X---'), (RD, 'x-x-x-x-x-x-x-x-')]
        if k == 0: rows.append((CR, 'X---------------'))
        if k == 15:
            rows = [(K, 'X-X-X-X---------'), (SN, '----X---x-x-X-X-'), (T1, '--------X-X-----'), (T2, '------------X---'), (FT, '--------------X-')]
        drum(start + k, rows)
d_verse(15); d_verse(43, True)

def d_chorus(start, nbars=8, variant=0):
    for k in range(nbars):
        v = variant(k) if callable(variant) else variant
        if v == 0:
            rows = [(K, 'X-------X-X-----'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')]
        elif v == 1:
            rows = [(K, 'X-----X-X-X---X-'), (SN, '----X-------X---'), (RD, 'x---x---x---x---')]
        else:  # half-time
            rows = [(K, 'X---------X-----'), (SN, '--------X-------'), (RD, 'x---x---x---x---')]
        if k % 4 == 0: rows.append((CR, 'X---------------'))
        if k == nbars - 1:
            rows = [(K, 'X-------X-------'), (SN, '----X---x-x-X-X-'), (T1, '--------X-X-----'), (FT, '------------X-X-'), (CR, '--------------X-')]
        drum(start + k, rows)
d_chorus(31, 8, 0); d_chorus(59, 8, 1)
d_chorus(95, 16, lambda k: 0 if k < 8 else 2)

# solo drums
for k in range(16):
    bar = 67 + k
    if k < 8:
        rows = [(K, 'X-XXX-XXX-XXX-XX' if k % 2 == 0 else 'X-X-X-X-X-XXX-X-'), (SN, '----X-------X---'), (RD, 'x-x-x-x-x-x-x-x-')]
    else:
        rows = [(K, 'X-------X-X-----' if k % 2 == 0 else 'X-----X-X---X---'), (SN, '----X-------X---'), (CR if k % 4 == 0 else RD, 'x---x---x---x---')]
    if k in (0, 8): rows.append((CR, 'X---------------'))
    if k == 15:
        rows = [(K, 'X-------X-------'), (SN, '----X---X-X-X-X-'), (T1, '--------X-X-----'), (FT, '------------X-X-')]
    drum(bar, rows)

def d_break(start):
    for k in range(12):
        g = k % 4
        if g == 0:
            rows = [(K, 'X---X---X---X-'), (SN, '--------X-----'), (HH, 'x-x-x-x-x-x-x-')]
        elif g == 1:
            rows = [(K, 'X---X-X-X---X-'), (SN, '--------X-----'), (HH, 'x-x-x-x-x-x-x-')]
        elif g == 2:
            rows = [(K, 'X---X---X---X-'), (SN, '--------X---X-'), (RD, 'x---x---x---x-')]
        else:
            rows = [(K, 'X---X---X-XXX-'), (SN, '--------X-----'), (T1, '----X---------'), (FT, '------------X-')]
        if k == 0: rows.append((CR, 'X-------------'))
        if k == 11:
            rows = [(SN, 'X-X-X-X-X-X-X-'), (T1, '--X---X-------'), (FT, '--------X-X-X-'), (CR, '-------------X')]
        drum(start + k, rows)
d_break(83)
drum(119, [(K, 'X---------------'), (CR, 'X---------------')])
drum(120, [(K, 'X-------X-------'), (CR, 'X-------X-------'), (FT, '------------X---')])

# ================= VOCALS =================
ly = LyricPlacer(vo)
def V(nm, oc): return P(nm, oc)

VR = [(2, 2), (4, 2), (6, 1), (7, 1), (8, 4), (12, 2), (16, 2), (18, 2), (20, 4), (24, 6)]  # 10 syllables / 2 bars
def vline(bar, pitches, text, rhythm=VR):
    s = bs(bar)
    notes = [(p, ln, off - rhythm[0][0]) for (off, ln), p in zip(rhythm, pitches)]
    ly.sing(s + rhythm[0][0], notes, text)

VA1 = [V('E',4), V('F',4), V('E',4), V('E',4), V('G',4), V('F',4), V('E',4), V('D',4), V('E',4), V('E',4)]
VB1 = [V('E',4), V('F',4), V('G',4), V('F',4), V('E',4), V('D',4), V('C',4), V('D',4), V('E',4), V('F',4)]
VA2 = [V('E',4), V('F',4), V('E',4), V('E',4), V('G',4), V('F',4), V('E',4), V('D',4), V('E',4), V('G',4)]
VC1 = [V('A',4), V('G',4), V('F',4), V('E',4), V('D',4), V('C',4), V('D',4), V('E',4), V('F',4), V('E',4)]

vline(15, VA1, 'Deep un-der the hill the fur-na-ces breathe')
vline(17, VB1, 'And the el-ders count the long hours in chains')
vline(19, VA2, 'Ev-ery spark we steal we hide in our sleeves')
vline(21, VC1, 'Till the dark be-low is hum-ming our names')
vline(23, VA1, 'I was born with i-ron dust in my lungs')
vline(25, VB1, "And a moth-er's song that no-bod-y hears")
vline(27, VA2, 'She said keep one lan-tern lit for the young')
vline(29, VC1, 'So I car-ried it through thir-ty long years')

CR_R = [(0, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 2), (8, 2), (10, 2), (12, 2), (14, 2)]  # 10 syll, motif rhythm
def cline(bar, pitches, text, rhythm):
    s = bs(bar)
    notes = [(p, ln, off - rhythm[0][0]) for (off, ln), p in zip(rhythm, pitches)]
    ly.sing(s + rhythm[0][0], notes, text)
CHOR_A = [V('E',4), V('G',4), V('A',4), V('B',4), V('C',5), V('B',4), V('A',4), V('G',4), V('F',4), V('E',4)]
CHOR_B = [V('C',5), V('D',5), V('E',5), V('D',5), V('B',4), V('A',4), V('B',4), V('C',5), V('B',4), V('A',4)]
CHOR_C = [V('C',5), V('B',4), V('A',4), V('G',4), V('B',4), V('C',5), V('B',4), V('A',4), V('G',4), V('E',4)]
CHOR_D = [V('G',4), V('A',4), V('B',4), V('C',5), V('B',4), V('A',4), V('G',4), V('F',4), V('E',4), V('E',4)]
def chorus_vox(start, last='C'):
    cline(start + 0, CHOR_A, 'Hold up the i-ron lan-tern, hold it high', CR_R)
    cline(start + 2, CHOR_B, 'Let the ones who crawl be-low see the sky', CR_R)
    cline(start + 4, CHOR_A, 'Hold up the i-ron lan-tern, hold it high', CR_R)
    cline(start + 6, CHOR_C if last == 'C' else CHOR_D, 'We were forged in fi-re, we will not die', CR_R)
chorus_vox(31)
chorus_vox(59)

vline(43, VA1, 'Now the young ones whis-per down in the mine')
vline(45, VB1, 'Of a light that climbs the shaft to the door')
vline(47, VA2, 'Ev-ery hand that reach-es out grabs a sign')
vline(49, VC1, 'And the el-ders can-not count an-y more')
vline(51, VA1, 'Hear the ham-mers turn-ing in-to a drum')
vline(53, VB1, 'Hear the chains go qui-et one by one now')
vline(55, VA2, 'Ev-ery spark we hid is ris-ing to come')
vline(57, VC1, 'And the dark is break-ing un-der the sun')

BD_R = [(0, 4), (4, 4), (8, 6), (14, 4), (18, 4), (22, 6)]  # 6 syll per 2 bars (7/8), accents on group starts 0,4,8
def bdline(bar, pitches, text):
    s = bs(bar)
    notes = [(p, ln, off - BD_R[0][0]) for (off, ln), p in zip(BD_R, pitches)]
    ly.sing(s + BD_R[0][0], notes, text)
bdline(83, [V('E',4), V('F',4), V('E',4), V('B',3), V('C',4), V('B',3)], 'Break the lock, break the chain')
bdline(85, [V('E',4), V('F',4), V('D',4), V('C',4), V('D',4), V('E',4)], 'Call the fire by its name')
bdline(87, [V('E',4), V('F',4), V('E',4), V('B',3), V('C',4), V('B',3)], 'Break the lock, break the chain')
bdline(89, [V('G',4), V('F',4), V('E',4), V('C',4), V('D',4), V('E',4)], 'None crawl back down a-gain')

# Chorus 3 (95-110): 95-102 normal chorus, 103-110 half-time with longer notes
chorus_vox(95)
HT_R = [(0, 4), (4, 2), (6, 2), (8, 4), (12, 4), (16, 6), (22, 2), (24, 4), (28, 4)]  # 9 syll / 2 bars, half-time
cline(103, [V('E',4), V('G',4), V('A',4), V('B',4), V('C',5), V('B',4), V('A',4), V('G',4), V('E',4)],
      'Hold up the i-ron lan-tern, hold high', HT_R)
cline(105, [V('C',5), V('D',5), V('E',5), V('D',5), V('B',4), V('A',4), V('B',4), V('G',4), V('E',4)],
      'Now the dark be-low can fi-nal-ly see', HT_R)
ly.sing(bs(107), [(V('A',4), 4), (V('B',4), 4), (V('C',5), 4), (V('B',4), 4), (V('A',4), 4), (V('G',4), 4), (V('F',4), 8)],
        'We are the light we car-ried')
ly.sing(bs(109), [(V('G',4), 4), (V('A',4), 4), (V('B',4), 8), (V('A',4), 4), (V('G',4), 4), (V('F',4), 4), (V('E',4), 4)],
        'Through the thir-ty years of night')

# Outro 111-120
lead_theme(111, 1); lead_theme2(112, 1); lead_theme(113, 1); lead_theme2(114, 1)
ly.sing(bs(115), [(V('B',4), 4), (V('C',5), 4), (V('B',4), 4), (V('A',4), 4), (V('G',4), 4), (V('F',4), 4), (V('E',4), 8)],
        'Hold up the i-ron lan-tern')
ly.sing(bs(119), [(V('E',4), 16)], 'High')

for e in vo.ev:
    sy.ev.append(dict(e, vel=GHO, notes=list(e['notes'])))

# ================= write file =================
song = new_song('Iron Lantern', TEMPO, artist='Music Producer (for Mario)')
t_rg = add_track('Rhythm Guitar (drop C)', GTR, 30, 0)
t_lg = add_track('Lead Guitar (drop C)', GTR, 29, 1)
t_ba = add_track('Bass (drop C)', BASS, 34, 2)
t_dr = add_track('Drums', [0] * 6, 0, 9, percussion=True)
t_vo = add_track('Voice', GTR, 53, 3)
t_sy = add_track('Synth (doubles voice)', GTR, 81, 4)
for t, tb in ((t_rg, rg), (t_lg, lg), (t_ba, ba), (t_dr, dr), (t_vo, vo), (t_sy, sy)):
    render(t, tb.ev)
attach_lyrics(5, ly.lyrics_string())
OUT = '/workspace/songs/2026-12-04/01_Iron_Lantern_metal_E-phrygian_dropC.gp5'
gp.write(song, OUT)
secs = gpcore.dur_seconds(TEMPO)
print('wrote', OUT, 'bars', NBARS, 'slots', gpcore.cursor, 'dur %d:%04.1f' % (secs // 60, secs % 60))

bar_chords = []
for b in range(1, NBARS + 1):
    r, f, tones = CH[bar_chord_names[b]]
    bar_chords.append([[0, r, f, tones]])
cfg = dict(scale=SCALE, bass_track=3, chord_tracks=[1], drum_track=4, bar_chords=bar_chords)
json.dump(cfg, open(OUT.replace('.gp5', '_verify.json'), 'w'))
