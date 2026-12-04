# ================= BASS =================
def bass_note(slot, ln, pc, vel=MED, octave_hint=None, **kw):
    """place bass pitch class pc in the low register E1..E2 (midi 28..40)"""
    midi_ = 24 + pc
    while midi_ < 28: midi_ += 12
    while midi_ > 40: midi_ -= 12
    st, fr = ba.pitch(midi_, 0, 17)
    ba.put(slot, ln, [(st, fr, 'normal')], vel, **kw)

def bass_bar(bar, style):
    s = bs(bar)
    segs = H[bar]
    def chord_for(slot):
        c = segs[0][1]
        for s_, cc in segs:
            if s_ <= slot: c = cc
        return c
    if style == 'eighth':          # pumping eighths: root; 5th on the '&' of 2 and '&' of 4
        for i in range(8):
            slot = i * 2
            c = chord_for(slot)
            r, f = chord_root_fifth(c)
            pc = f if i in (3, 7) else r
            bass_note(s + slot, 2, pc, MED if i % 2 == 0 else GHO + 16)
    elif style == 'root5':         # root on beats, 5th on the '&'
        for i in range(8):
            slot = i * 2
            c = chord_for(slot)
            r, f = chord_root_fifth(c)
            pc = f if i in (3, 7) else r
            ln = 2
            bass_note(s + slot, ln, pc, MED)
    elif style == 'half':          # half-note roots (bridge, spacious)
        for s_, c in segs:
            r, f = chord_root_fifth(c)
            bass_note(s + s_, 8, r, MED)
        if len(segs) == 1:
            r, f = chord_root_fifth(segs[0][1])
            bass_note(s + 8, 8, f, GHO + 16)
    elif style == 'quarters':
        for i in range(4):
            slot = i * 4
            c = chord_for(slot)
            r, f = chord_root_fifth(c)
            bass_note(s + slot, 4, r if i != 3 else f, MED)
    elif style == 'motif':         # bass plays the motif rhythm: 3+3+2
        c = chord_for(0)
        r, f = chord_root_fifth(c)
        bass_note(s + 0, 6, r, MED)
        bass_note(s + 6, 6, r, MED)
        bass_note(s + 12, 4, f, MED)

for b in range(1, 5): bass_bar(b, 'motif')
for b in range(5, 21): bass_bar(b, 'eighth' if b < 13 else 'root5')
for b in range(21, 29): bass_bar(b, 'eighth')
for b in range(29, 45): bass_bar(b, 'eighth')
for b in range(45, 53): bass_bar(b, 'eighth')
for b in range(53, 61): bass_bar(b, 'root5')
for b in range(61, 65): pass                      # bridge first half: bass out
for b in range(65, 69): bass_bar(b, 'half')
for b in range(69, 85): bass_bar(b, 'eighth')
for b in range(85, 89): bass_bar(b, 'motif')
bass_bar(89, 'half')
bass_note(bs(90), 16, 9, ACC)

# ================= DRUMS =================
K, SN, HH, OH, CR, RD, T1, T2, FT = 36, 38, 42, 46, 49, 51, 48, 45, 41
def drum(bar, rows):
    drums_pattern(dr, bs(bar), rows)

drum(1, [(FT, 'X-----------x---'), (RD, 'x-----x---x-----')])
drum(2, [(FT, 'X-----------x---'), (RD, 'x-----x---x-----')])
drum(3, [(FT, 'X-----------x---'), (RD, 'x-----x---x-----'), (SN, '--------g-------')])
drum(4, [(K, 'X-----X---X-----'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')])

def d_verse(start, second=False):
    for k in range(16):
        if not second:
            rows = [(K, 'X-------X-X-----' if k % 2 == 0 else 'X-------X-----X-'), (SN, '----g-------g---'), (HH, 'x-x-x-x-x-x-x-x-')]
            # cross-stick on 2 & 4 in verse 1 (quiet)
            rows = [(K, 'X-------X-X-----' if k % 2 == 0 else 'X-------X-----X-'), (37, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')]
        else:
            rows = [(K, 'X-------X-X-----' if k % 2 == 0 else 'X-----X-X-------'), (SN, '----X-------X---'), (HH, 'x-x-x-x-x-x-x-x-')]
        if k == 15:
            rows = [(K, 'X-------X-------'), (SN, '----X---x-x-X-X-'), (T1, '--------X-X-----'), (FT, '------------X-X-')]
        drum(start + k, rows)
d_verse(5); d_verse(29, True)

def d_chorus(start, nbars=8, ride=False):
    for k in range(nbars):
        cym = RD if ride else HH
        rows = [(K, 'X-------X-X-----' if k % 2 == 0 else 'X-----X-X---X---'), (SN, '----X-------X---'), (cym, 'x-x-x-x-x-x-x-x-')]
        if k % 8 == 0: rows.append((CR, 'X---------------'))
        if k == nbars - 1:
            rows = [(K, 'X-------X-------'), (SN, '----X---x-x-X-X-'), (T1, '--------X-X-----'), (FT, '------------X-X-'), (CR, '--------------X-')]
        drum(start + k, rows)
d_chorus(21); d_chorus(45, 8, True); d_chorus(69, 16, False)

for k in range(8):
    rows = [(K, 'X-------X-X-----' if k % 2 == 0 else 'X-----X-X---X---'), (SN, '----X-------X---'), (RD, 'x-x-x-x-x-x-x-x-')]
    if k == 0: rows.append((CR, 'X---------------'))
    if k == 7:
        rows = [(K, 'X-------X-------'), (SN, '----X---x-x-X-X-'), (T1, '--------X-X-----'), (FT, '------------X-X-')]
    drum(53 + k, rows)

for k in range(8):
    if k < 4:
        rows = [(RD, 'x-----x---x-----')]          # bridge: ride bell-like pulse only
    else:
        rows = [(K, 'X---------X-----'), (SN, '--------X-------'), (HH, 'x---x---x---x---')]   # half-time
    if k == 7:
        rows = [(SN, '--------x-x-X-X-'), (T1, '----------X-X---'), (FT, '------------X-X-'), (CR, '--------------X-')]
    drum(61 + k, rows)

for k in range(6):
    if k < 4:
        rows = [(K, 'X-----X---X-----'), (SN, '----X-------X---'), (RD, 'x-----x---x-----')]
    else:
        rows = [(K, 'X---------------'), (CR, 'X---------------')]
    drum(85 + k, rows)

# ================= VOCALS =================
ly = LyricPlacer(vo)
def V(nm, oc): return M(nm, oc)
def vline(bar, notes_spec, text):
    """notes_spec: list of (pitch, length, offset_from_bar_start)"""
    s = bs(bar)
    ly.sing(s, [(p, ln, off) for (p, ln, off) in notes_spec], text)

# Verse lines are 2 bars long; rhythm of the vocal follows the 3+3+2 motif feel
# Phrase A (call): starts on the '&' of 1 ; B (answer): starts on beat 1 with longer notes
VR_A = [2, 4, 6, 8, 10, 12, 14, 16, 20, 24]      # offsets (slots) of 10 syllables across 2 bars
VR_B = [0, 2, 4, 6, 8, 12, 16, 18, 20, 24]
def phrase(bar, offsets, pitches, text, lens=None):
    s = bs(bar)
    notes = []
    for i, off in enumerate(offsets):
        nxt = offsets[i + 1] if i + 1 < len(offsets) else off + 4
        ln = (lens[i] if lens else max(1, min(nxt - off, 4)))
        notes.append((pitches[i], ln, off))
    ly.sing(s, notes, text)

PA = [V('E',4), V('E',4), V('F#',4), V('E',4), V('C#',4), V('E',4), V('D',4), V('C#',4), V('B',3), V('C#',4)]
PB = [V('C#',4), V('D',4), V('E',4), V('D',4), V('C#',4), V('B',3), V('A',3), V('B',3), V('C#',4), V('B',3)]
PA2 = [V('E',4), V('F#',4), V('E',4), V('C#',4), V('E',4), V('F#',4), V('E',4), V('D',4), V('C#',4), V('B',3)]
PC_ = [V('A',4), V('G',4), V('F#',4), V('E',4), V('D',4), V('C#',4), V('B',3), V('C#',4), V('D',4), V('C#',4)]

phrase(5, VR_A, PA, 'Thir-ty years of dust on a card-board box')
phrase(7, VR_B, PB, 'In the at-tic where the win-ter wind knocks')
phrase(9, VR_A, PA2, "Found a let-ter in my fa-ther's own hand")
phrase(11, VR_B, PC_, "And a map to a town that I don't un-der-stand")
phrase(13, VR_A, PA, 'So I packed the truck and I chased the dawn')
phrase(15, VR_B, PB, 'The ra-di-o low and the mile signs gone')
phrase(17, VR_A, PA2, 'Ev-ery town I pass has a church, a store')
phrase(19, VR_B, PC_, 'And a road that keeps on ask-ing for more')

# Chorus hook: motif rhythm 3+3+2 in the voice: "Mile marker nine, I'm coming home"
# Chorus hook: motif rhythm (dotted-quarter, dotted-quarter, quarter = 3+3+2 eighths) in bar 1 of each 2-bar line
CH_R = [0, 6, 12, 16, 18, 20, 22, 24, 28]          # 9 syllables across 2 bars
def chorus_line(bar, pitches, text):
    phrase(bar, CH_R, pitches, text, lens=[6, 6, 4, 2, 2, 2, 2, 4, 4])
HA = [V('A',4), V('B',4), V('C#',5), V('C#',5), V('B',4), V('A',4), V('B',4), V('C#',5), V('B',4)]
HB = [V('E',5), V('D',5), V('C#',5), V('B',4), V('C#',5), V('D',5), V('C#',5), V('B',4), V('A',4)]
HC = [V('A',4), V('B',4), V('C#',5), V('D',5), V('C#',5), V('B',4), V('A',4), V('B',4), V('A',4)]
def chorus_vox(start, last=HC):
    chorus_line(start + 0, HA, 'Mile mar-ker nine, I\'m com-ing home')
    chorus_line(start + 2, HB, 'Down the long road I used to roam')
    chorus_line(start + 4, HA, 'Mile mar-ker nine, I\'m com-ing home')
    chorus_line(start + 6, last, 'To the let-ter that I left a-lone')
chorus_vox(21)
chorus_vox(45)

# Verse 2
phrase(29, VR_A, PA, 'At the din-er by the coun-ty line')
phrase(31, VR_B, PB, 'Sits a wai-tress with my moth-er\'s eyes')
phrase(33, VR_A, PA2, 'She said son, you look like some-one I knew')
phrase(35, VR_B, PC_, 'He drove west with a heart-ache or two')
phrase(37, VR_A, PA, 'So I showed her the let-ter, she read it slow')
phrase(39, VR_B, PB, 'Said he wrote it the night he had to go')
phrase(41, VR_A, PA2, 'And the map was a pro-mise he could-n\'t keep')
phrase(43, VR_B, PC_, 'But the road still calls and it runs so deep')

chorus_vox(69)
# chorus 3 second half (77-84): same hook, fuller
chorus_vox(77, HC)

# Bridge 61-68: stripped, new words, motif in voice
BR_R = [0, 6, 12, 16, 22, 28]
phrase(61, BR_R, [V('F#',4), V('A',4), V('C#',5), V('B',4), V('A',4), V('F#',4)], 'Did he find what he was look-ing for', lens=[6, 6, 4, 6, 6, 4])
phrase(63, BR_R, [V('D',5), V('C#',5), V('A',4), V('B',4), V('A',4), V('F#',4)], 'Or just a high-way and a clos-ing door', lens=[6, 6, 4, 6, 6, 4])
phrase(65, BR_R, [V('E',4), V('F#',4), V('G',4), V('A',4), V('B',4), V('C#',5)], 'I don\'t know, but I\'ll drive on', lens=[6, 6, 4, 6, 6, 4])
phrase(67, BR_R, [V('D',5), V('C#',5), V('B',4), V('A',4), V('G',4), V('E',4)], 'Till the last of the night is gone', lens=[6, 6, 4, 6, 6, 4])

# Outro
phrase(89, [0, 6, 12], [V('A',4), V('B',4), V('C#',5)], 'Mile mar-ker nine', lens=[6, 6, 4])
ly.sing(bs(90), [(V('A',4), 16)], 'Home')

for e in vo.ev:
    sy.ev.append(dict(e, vel=GHO, notes=list(e['notes'])))

# ================= write file =================
song = new_song('Last Letter on the Highway', TEMPO, artist='Music Producer (for Mario)')
t_ac = add_track('Acoustic Guitar', GTR, 25, 0)
t_el = add_track('Electric Guitar (rhythm)', GTR, 29, 1)
t_ld = add_track('Lead Guitar', GTR, 30, 2)
t_ba = add_track('Bass', BASS, 33, 3)
t_dr = add_track('Drums', [0] * 6, 0, 9, percussion=True)
t_og = add_track('Hammond Organ', GTR, 16, 4)
t_vo = add_track('Voice', GTR, 53, 5)
t_sy = add_track('Synth (doubles voice)', GTR, 81, 6)
for t, tb in ((t_ac, ac), (t_el, el), (t_ld, ld), (t_ba, ba), (t_dr, dr), (t_og, og), (t_vo, vo), (t_sy, sy)):
    render(t, tb.ev)
attach_lyrics(7, ly.lyrics_string())
OUT = '/workspace/songs/2026-12-04/02_Last_Letter_on_the_Highway_classic-rock_A-mixolydian.gp5'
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
cfg = dict(scale=SCALE, bass_track=4, chord_tracks=[1, 2], drum_track=5, bar_chords=bar_chords, doubling_pairs=[[7, 8]])
json.dump(cfg, open(OUT.replace('.gp5', '_verify.json'), 'w'))

