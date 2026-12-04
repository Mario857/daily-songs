# ================= BASS =================
def bass_note(slot, ln, pc, vel=MED):
    midi_ = 24 + pc
    while midi_ < 28: midi_ += 12
    while midi_ > 40: midi_ -= 12
    st, fr = ba.pitch(midi_, 0, 17)
    ba.put(slot, ln, [(st, fr, 'normal')], vel)

def bass_bar(bar, style):
    s = bs(bar)
    c = chord_at(bar, 0)
    r, f = chord_root_fifth(c)
    if style == 'dotted':          # long-short: root on beat 1, 5th on beat 2 (compound beats at slots 0 and 6)
        bass_note(s + 0, 6, r, MED)
        bass_note(s + 6, 6, f, MED)
    elif style == 'root':
        bass_note(s + 0, 12, r, MED)
    elif style == 'eighths':       # compound eighth pulse: root root root | 5th 5th 5th
        for i in range(3):
            bass_note(s + i * 2, 2, r, MED if i == 0 else GHO + 16)
        for i in range(3):
            bass_note(s + 6 + i * 2, 2, f, MED if i == 0 else GHO + 16)
    elif style == 'motif':         # bass plays motif rhythm long-short
        bass_note(s + 0, 4, r, MED)
        bass_note(s + 4, 2, r, MED)
        bass_note(s + 6, 4, f, MED)
        bass_note(s + 10, 2, r, MED)

for b in range(1, 7): bass_bar(b, 'motif')
for b in range(7, 23): bass_bar(b, 'dotted')
for b in range(23, 31): bass_bar(b, 'eighths')
for b in range(31, 47): bass_bar(b, 'dotted')
for b in range(47, 55): bass_bar(b, 'eighths')
for b in range(55, 59): pass                      # bridge first half: bass out
for b in range(59, 63): bass_bar(b, 'dotted')
for b in range(63, 71): bass_bar(b, 'eighths')
for b in range(71, 87): bass_bar(b, 'eighths')
for b in range(87, 91): bass_bar(b, 'motif')
bass_bar(91, 'dotted')
bass_note(bs(92), 12, 2, ACC)

# ================= DRUMS =================
K, SN, HH, OH, CR, RD, T1, T2, FT = 36, 38, 42, 46, 49, 51, 48, 45, 41
def drum(bar, rows):
    drums_pattern(dr, bs(bar), rows)

# 6/8 = 12 slots, two compound beats (slots 0 and 6)
for k in range(6):
    rows = [(RD, 'x---x-x---x-' if k % 2 == 0 else 'x-x-x-x-x-x-')]
    if k >= 4:
        rows.append((K, 'X-----X-----'))
    drum(1 + k, rows)

def d_verse(start, second=False):
    for k in range(16):
        if not second:
            rows = [(K, 'X-----X-----'), (37, '------X-----'), (HH, 'x-x-x-x-x-x-')]
        else:
            rows = [(K, 'X---X-X-----' if k % 2 == 0 else 'X-----X---X-'), (SN, '------X-----'), (HH, 'x-x-x-x-x-x-')]
        if k == 15:
            rows = [(K, 'X-----X-----'), (SN, '------x-x-X-'), (T1, '--------X---'), (FT, '----------X-')]
        drum(start + k, rows)
d_verse(7); d_verse(31, True)

def d_chorus(start, nbars=8, ride=False):
    for k in range(nbars):
        cym = RD if ride else CR
        rows = [(K, 'X-----X---X-' if k % 2 == 0 else 'X---X-X-----'), (SN, '------X-----'), (cym, 'x-x-x-x-x-x-')]
        if k % 8 == 0: rows.append((CR, 'X-----------'))
        if k == nbars - 1:
            rows = [(K, 'X-----X-----'), (SN, '------x-x-X-'), (T1, '--------X-X-'), (FT, '----------X-')]
        drum(start + k, rows)
d_chorus(23); d_chorus(47, 8, True); d_chorus(71, 16, False)

for k in range(8):
    if k < 4:
        rows = [(HH, 'x-----x-----')]      # bridge: hats only on the compound beats
    else:
        rows = [(K, 'X-----X-----'), (37, '------X-----'), (HH, 'x-x-x-x-x-x-')]
    if k == 7:
        rows = [(SN, '------x-x-X-'), (T1, '--------X-X-'), (FT, '----------X-'), (CR, '----------X-')]
    drum(55 + k, rows)

for k in range(8):
    rows = [(K, 'X-----X---X-' if k % 2 == 0 else 'X---X-X-----'), (SN, '------X-----'), (RD, 'x-x-x-x-x-x-')]
    if k == 0: rows.append((CR, 'X-----------'))
    if k == 7:
        rows = [(K, 'X-----X-----'), (SN, '------x-x-X-'), (T1, '--------X-X-'), (FT, '----------X-')]
    drum(63 + k, rows)

for k in range(6):
    if k < 4:
        rows = [(K, 'X-----X-----'), (RD, 'x---x-x---x-')]
    else:
        rows = [(K, 'X-----------'), (CR, 'X-----------')]
    drum(87 + k, rows)

# ================= VOCALS =================
ly = LyricPlacer(vo)
def V(nm, oc): return M(nm, oc)
def phrase(bar, offsets, pitches, text, lens=None, end=12):
    s = bs(bar)
    notes = []
    for i, off in enumerate(offsets):
        nxt = offsets[i + 1] if i + 1 < len(offsets) else end
        ln = lens[i] if lens else max(1, min(nxt - off, 4))
        notes.append((pitches[i], ln, off))
    ly.sing(s, notes, text)

# Verse lines are 2 bars of 6/8 = 24 slots. Rhythm: starts on beat 2 of bar 1 (slot 6), long-short.
VR_A = [6, 8, 10, 12, 16, 18, 20]      # 7 syllables
VR_B = [0, 2, 4, 6, 10, 12, 16, 18]    # 8 syllables
PA = [V('A',4), V('B',4), V('A',4), V('F#',4), V('E',4), V('F#',4), V('D',4)]
PB = [V('F#',4), V('E',4), V('D',4), V('E',4), V('F#',4), V('A',4), V('B',4), V('A',4)]
PC = [V('D',5), V('C#',5), V('B',4), V('A',4), V('B',4), V('A',4), V('F#',4)]
PD = [V('A',4), V('B',4), V('D',5), V('C#',5), V('B',4), V('A',4), V('G',4), V('F#',4)]

phrase(7, VR_A, PA, 'Ev-ery night she climbs the stair', end=24)
phrase(9, VR_B, PB, 'To the lamp her fa-ther tend-ed there', end=24)
phrase(11, VR_A, PC, 'She counts the ships that pass be-low', end=24)
phrase(13, VR_B, PD, 'And the ones that nev-er come back home', end=24)
phrase(15, VR_A, PA, 'He told her keep the fire a-light', end=24)
phrase(17, VR_B, PB, 'E-ven when the fog rolls in at night', end=24)
phrase(19, VR_A, PC, 'So she pol-ish-es the glass a-lone', end=24)
phrase(21, VR_B, PD, 'And she sings to the sea in a qui-et tone', end=24)

# Chorus hook: motif rhythm long-short in 6/8 (slots 0,4 | 6,10) per bar
CH_R = [0, 4, 6, 10, 12, 16, 18, 22]    # 8 syllables across 2 bars
HA = [V('D',5), V('F#',5), V('A',5), V('B',5), V('A',5), V('F#',5), V('E',5), V('D',5)]
HB = [V('B',4), V('D',5), V('E',5), V('D',5), V('C#',5), V('B',4), V('A',4), V('B',4)]
HC = [V('A',5), V('G',5), V('F#',5), V('E',5), V('F#',5), V('E',5), V('D',5), V('D',5)]
def chorus_line(bar, pitches, text):
    phrase(bar, CH_R, pitches, text, lens=[4, 2, 4, 2, 4, 2, 4, 2], end=24)
def chorus_vox(start):
    chorus_line(start + 0, HA, 'Shine on, light-house, shine on me')
    chorus_line(start + 2, HB, 'Guide me home a-cross the sea')
    chorus_line(start + 4, HA, 'Shine on, light-house, shine on me')
    chorus_line(start + 6, HC, 'Till the morn-ing sets me free')
chorus_vox(23)
chorus_vox(47)

# Verse 2
phrase(31, VR_A, PA, 'One De-cem-ber came a storm so wild', end=24)
phrase(33, VR_B, PB, 'And the light went dark a-bove the child', end=24)
phrase(35, VR_A, PC, 'She climbed the i-ron lad-der high', end=24)
phrase(37, VR_B, PD, 'With a match cupped tight a-gainst the sky', end=24)
phrase(39, VR_A, PA, 'And the beam came back and swept the bay', end=24)
phrase(41, VR_B, PB, 'And a fish-ing boat found its way', end=24)
phrase(43, VR_A, PC, 'Now the town still tells the sto-ry true', end=24)
phrase(45, VR_B, PD, 'Of the girl who lit the light for you', end=24)

chorus_vox(71)

# Bridge 55-62
BR_R = [0, 4, 6, 10, 12, 16, 18]
phrase(55, BR_R, [V('B',4), V('D',5), V('F#',5), V('E',5), V('D',5), V('C#',5), V('B',4)], 'Did she know how brave she was', end=24)
phrase(57, BR_R, [V('G',4), V('A',4), V('B',4), V('D',5), V('B',4), V('A',4), V('G',4)], 'Or just do what love does', end=24)
phrase(59, BR_R, [V('E',4), V('G',4), V('B',4), V('A',4), V('G',4), V('F#',4), V('E',4)], 'Now I stand where she stood', end=24)
phrase(61, BR_R, [V('A',4), V('B',4), V('C#',5), V('B',4), V('A',4), V('G',4), V('E',4)], 'And I keep the light for good', end=24)

chorus_vox(79)

# Outro
phrase(91, [0, 4, 6, 10], [V('D',5), V('F#',5), V('A',5), V('B',5)], 'Shine on, light-house', end=12)
ly.sing(bs(92), [(V('D',5), 12)], 'Shine')

for e in vo.ev:
    sy.ev.append(dict(e, vel=GHO, notes=list(e['notes'])))

# ================= write file =================
song = new_song("The Lighthouse Keeper's Daughter", TEMPO, artist='Music Producer (for Mario)')
t_ac = add_track('Acoustic Guitar', GTR, 25, 0)
t_el = add_track('Electric Guitar (clean)', GTR, 27, 1)
t_ld = add_track('Lead Guitar', GTR, 27, 2)
t_ba = add_track('Bass', BASS, 33, 3)
t_dr = add_track('Drums', [0] * 6, 0, 9, percussion=True)
t_pn = add_track('Piano', GTR, 0, 4)
t_vo = add_track('Voice', GTR, 53, 5)
t_sy = add_track('Synth (doubles voice)', GTR, 81, 6)
for t, tb in ((t_ac, ac), (t_el, el), (t_ld, ld), (t_ba, ba), (t_dr, dr), (t_pn, pn), (t_vo, vo), (t_sy, sy)):
    render(t, tb.ev)
attach_lyrics(7, ly.lyrics_string())
OUT = '/workspace/songs/2026-12-04/03_Lighthouse_Keepers_Daughter_pop-rock_D-major_6-8.gp5'
gp.write(gpcore.song, OUT)
secs = gpcore.dur_seconds(TEMPO)
print('wrote', OUT, 'bars', NBARS, 'slots', gpcore.cursor, 'dur %d:%04.1f' % (secs // 60, secs % 60))

bar_chords = []
for b in range(1, NBARS + 1):
    row = []
    for s_, c in H[b]:
        r, f = chord_root_fifth(c)
        row.append([s_, r, f, chord_pcs(c)])
    bar_chords.append(row)
cfg = dict(scale=SCALE, bass_track=4, chord_tracks=[1, 6], drum_track=5, bar_chords=bar_chords, doubling_pairs=[[7, 8]])
json.dump(cfg, open(OUT.replace('.gp5', '_verify.json'), 'w'))
