# ================= THEME (Riff A) =================
# Motif: E Phrygian. Rhythm = gallop (1 . & a) | reverse gallop with the b2 F | gallop | G F E
def lead_theme(bar, octave=1, track=None):
    track = track or lg
    s = bs(bar)
    fig = [
        (0, 2, 'E'), (2, 1, 'E'), (3, 1, 'E'),
        (4, 1, 'E'), (5, 1, 'E'), (6, 2, 'F'),
        (8, 2, 'E'), (10, 1, 'E'), (11, 1, 'E'),
        (12, 2, 'G'), (14, 1, 'F'), (15, 1, 'E'),
    ]
    for off, ln, nm in fig:
        st, fr = track.pitch(P(nm, 3 + octave), 0, 19, prefer='low')
        track.put(s + off, ln, [(st, fr, 'normal')], MED)
def lead_theme2(bar, octave=1, track=None):
    """answer phrase B: F E D | C B | E gallop | F E"""
    track = track or lg
    s = bs(bar)
    fig = [(0, 2, 'F'), (2, 2, 'E'), (4, 2, 'D'), (6, 2, 'C'), (8, 2, 'B'),
           (10, 2, 'E'), (12, 1, 'E'), (13, 1, 'E'), (14, 1, 'F'), (15, 1, 'E')]
    for off, ln, nm in fig:
        st, fr = track.pitch(P(nm, 3 + octave), 0, 19, prefer='low')
        track.put(s + off, ln, [(st, fr, 'normal')], MED)

def riffA_bar1(bar):
    s = bs(bar)
    e = power('E5'); f = power('F5'); g = power('G5')
    for off, ln in ((0, 2), (2, 1), (3, 1)):
        rg.put(s + off, ln, rg.shape(e), MED, palm=True)
    rg.put(s + 4, 1, rg.shape(e), MED, palm=True)
    rg.put(s + 5, 1, rg.shape(e), MED, palm=True)
    rg.put(s + 6, 2, rg.shape(f), ACC)
    for off, ln in ((8, 2), (10, 1), (11, 1)):
        rg.put(s + off, ln, rg.shape(e), MED, palm=True)
    rg.put(s + 12, 2, rg.shape(g), ACC)
    rg.put(s + 14, 1, rg.shape(f), MED, palm=True)
    rg.put(s + 15, 1, rg.shape(e), MED, palm=True)

def riffA_bar2(bar):
    s = bs(bar)
    for off, ln, ch in [(0, 2, 'F5'), (2, 2, 'E5'), (4, 2, 'D5'), (6, 2, 'C5')]:
        rg.put(s + off, ln, rg.shape(power(ch)), MED, palm=(off == 2))
    rg.put(s + 8, 2, rg.shape(single_low(11)), MED)   # single B: B5 power chord would carry F#, outside E Phrygian
    e = power('E5')
    for off, ln in ((10, 2), (12, 1), (13, 1)):
        rg.put(s + off, ln, rg.shape(e), MED, palm=True)
    rg.put(s + 14, 1, rg.shape(power('F5')), ACC)
    rg.put(s + 15, 1, rg.shape(e), MED, palm=True)

def riffA(start, nbars):
    for k in range(0, nbars, 2):
        riffA_bar1(start + k); riffA_bar2(start + k + 1)

# intro: drums 1-2 (toms), lead states theme 3-6 (2x), bass enters 3
lead_theme(3); lead_theme2(4); lead_theme(5); lead_theme2(6)
riffA(7, 8)
riffA(39, 4)
riffA(111, 8)
# outro final hits
rg.put(bs(119), 16, rg.shape(power('E5')), ACC, ring=True)
rg.put(bs(120), 8, rg.shape(power('F5')), ACC, ring=True)
rg.put(bs(120) + 8, 8, rg.shape(power('E5')), 127, ring=True)

# ---------- Verse (15-30, 43-58): chugging pedal E with F/G pushes (syncopated chord changes) ----------
def verse_guitars(start, second=False):
    for k in range(16):
        bar = start + k
        s = bs(bar)
        e = power('E5')
        tgt = power(bar_chord_names[bar + 1]) if k % 4 in (0, 2) else power(bar_chord_names[bar])
        m = k % 4
        if m in (0, 2) and not (second and m == 2):
            # A bar: straight palm-muted 16th chug on E; last 2 sixteenths push to next chord (syncopated chord change, L12)
            for i in range(14):
                rg.put(s + i, 1, rg.shape(e), GHO if i % 4 else MED, palm=True)
            rg.put(s + 14, 2, rg.shape(tgt), ACC, palm=True)
        elif m == 1:
            # B bar: target chord in gallops, answer
            for i in range(4):
                for off, ln in ((0, 2), (2, 1), (3, 1)):
                    rg.put(s + i * 4 + off, ln, rg.shape(power(bar_chord_names[bar])), MED, palm=True)
        elif m == 2 and second:
            # verse 2 C': dotted-8th + 16th cell (1 . . a) accents
            for i in range(4):
                rg.put(s + i * 4, 3, rg.shape(e), MED, palm=True)
                rg.put(s + i * 4 + 3, 1, rg.shape(e if i < 3 else tgt), ACC if i == 3 else GHO, palm=True)
        else:
            # C bar: sixteenth + dotted eighth (syncopated 16ths) on E, then ringing stab
            for i in range(3):
                rg.put(s + i * 4, 1, rg.shape(e), MED, palm=True)
                rg.put(s + i * 4 + 1, 3, rg.shape(e), GHO, palm=True)
            rg.put(s + 12, 2, rg.shape(tgt), ACC)
            rg.put(s + 14, 1, rg.shape(e), MED, palm=True)
            rg.put(s + 15, 1, rg.shape(e), MED, palm=True)
verse_guitars(15)
verse_guitars(43, True)

# lead answers in verse 2: short Phrygian fills in gaps (bars 50, 54, 58)
def lead_fill(bar, seq, track=None):
    track = track or lg
    s = bs(bar)
    for off, ln, nm, oc in seq:
        st, fr = track.pitch(P(nm, oc), 0, 19)
        track.put(s + off, ln, [(st, fr, 'normal')], MED)
lead_fill(50, [(8, 2, 'B', 4), (10, 2, 'C', 5), (12, 4, 'B', 4)])
lead_fill(54, [(8, 1, 'E', 5), (9, 1, 'F', 5), (10, 2, 'E', 5), (12, 4, 'D', 5)])
lead_fill(58, [(8, 2, 'G', 4), (10, 1, 'F', 4), (11, 1, 'E', 4), (12, 4, 'F', 4)])

# ---------- Chorus (31-38, 59-66, 95-110): ringing power chords C5 D5 E5 ----------
def chorus_guitars(start, nbars=8, halftime_from=None):
    for k in range(nbars):
        bar = start + k
        s = bs(bar)
        c = power(bar_chord_names[bar])
        halftime = halftime_from is not None and k >= halftime_from
        if not halftime:
            if k % 2 == 0:
                for off, ln, v in ((0, 4, ACC), (4, 2, ACC), (6, 2, MED), (8, 4, ACC), (12, 1, MED), (13, 1, MED), (14, 2, ACC)):
                    rg.put(s + off, ln, rg.shape(c), v, ring=True, accent=(v == ACC))
            else:
                for off, ln, v in ((2, 2, ACC), (4, 4, ACC), (8, 2, ACC), (10, 1, MED), (11, 1, MED), (12, 4, ACC)):
                    rg.put(s + off, ln, rg.shape(c), v, ring=True, accent=(v == ACC))
        else:
            if k % 2 == 0:
                rg.put(s + 0, 12, rg.shape(c), ACC, ring=True)
                rg.put(s + 12, 1, rg.shape(c), MED, ring=True)
                rg.put(s + 13, 3, rg.shape(c), ACC, ring=True)
            else:
                rg.put(s + 0, 8, rg.shape(c), ACC, ring=True)
                rg.put(s + 8, 6, rg.shape(c), MED, ring=True)
                rg.put(s + 14, 2, rg.shape(c), ACC, ring=True)
chorus_guitars(31); chorus_guitars(59); chorus_guitars(95, 16, halftime_from=8)

# ---------- Solo (67-82): rhythm = riff A (67-74) then chorus chords (75-82); lead plays the theme, then develops it ----------
riffA(67, 8)
chorus_guitars(75, 8)
for b in (67, 71):
    lead_theme(b, 1); lead_theme2(b + 1, 1)
# development: sequence of the motif rising: starts on G, on A
def lead_dev(bar, seq):
    s = bs(bar)
    for off, ln, nm, oc in seq:
        st, fr = lg.pitch(P(nm, oc), 0, 19, prefer='low')
        lg.put(s + off, ln, [(st, fr, 'normal')], ACC if off % 4 == 0 else MED)
lead_dev(69, [(0, 2, 'G', 4), (2, 1, 'G', 4), (3, 1, 'G', 4), (4, 1, 'G', 4), (5, 1, 'G', 4), (6, 2, 'A', 4),
              (8, 2, 'G', 4), (10, 1, 'G', 4), (11, 1, 'G', 4), (12, 2, 'B', 4), (14, 1, 'A', 4), (15, 1, 'G', 4)])
lead_dev(70, [(0, 2, 'A', 4), (2, 2, 'G', 4), (4, 2, 'F', 4), (6, 2, 'E', 4), (8, 2, 'D', 4),
              (10, 2, 'E', 4), (12, 1, 'E', 4), (13, 1, 'E', 4), (14, 2, 'F', 4)])
lead_dev(73, [(0, 2, 'B', 4), (2, 1, 'B', 4), (3, 1, 'B', 4), (4, 1, 'C', 5), (5, 1, 'B', 4), (6, 2, 'A', 4),
              (8, 2, 'G', 4), (10, 1, 'A', 4), (11, 1, 'G', 4), (12, 2, 'F', 4), (14, 1, 'E', 4), (15, 1, 'D', 4)])
lead_dev(74, [(0, 4, 'E', 4), (4, 4, 'F', 4), (8, 8, 'E', 4)])
# solo over chorus chords: singing longer notes + motif rhythm bursts, A B A C
lead_dev(75, [(0, 2, 'E', 5), (2, 1, 'E', 5), (3, 1, 'E', 5), (4, 1, 'D', 5), (5, 1, 'E', 5), (6, 2, 'G', 5),
              (8, 4, 'E', 5), (12, 2, 'D', 5), (14, 2, 'C', 5)])
lead_dev(76, [(0, 2, 'D', 5), (2, 1, 'D', 5), (3, 1, 'D', 5), (4, 2, 'E', 5), (6, 2, 'D', 5),
              (8, 2, 'C', 5), (10, 2, 'A', 4), (12, 4, 'A', 4)])
lead_dev(77, [(0, 2, 'B', 4), (2, 1, 'B', 4), (3, 1, 'B', 4), (4, 1, 'C', 5), (5, 1, 'B', 4), (6, 2, 'A', 4),
              (8, 2, 'G', 4), (10, 1, 'A', 4), (11, 1, 'B', 4), (12, 4, 'B', 4)])
lead_dev(78, [(0, 2, 'E', 5), (2, 2, 'D', 5), (4, 2, 'C', 5), (6, 2, 'B', 4), (8, 8, 'B', 4)])
lead_dev(79, [(0, 2, 'G', 5), (2, 1, 'G', 5), (3, 1, 'G', 5), (4, 1, 'A', 5), (5, 1, 'G', 5), (6, 2, 'E', 5),
              (8, 4, 'G', 5), (12, 2, 'E', 5), (14, 2, 'D', 5)])
lead_dev(80, [(0, 2, 'D', 5), (2, 1, 'E', 5), (3, 1, 'D', 5), (4, 2, 'C', 5), (6, 2, 'D', 5),
              (8, 2, 'E', 5), (10, 2, 'D', 5), (12, 4, 'A', 4)])
lead_dev(81, [(0, 2, 'C', 5), (2, 2, 'D', 5), (4, 2, 'E', 5), (6, 2, 'F', 5), (8, 2, 'E', 5), (10, 2, 'D', 5),
              (12, 2, 'C', 5), (14, 2, 'B', 4)])
lead_dev(82, [(0, 1, 'A', 4), (1, 1, 'B', 4), (2, 2, 'C', 5), (4, 2, 'B', 4), (6, 2, 'A', 4), (8, 8, 'G', 4)])

# ---------- Breakdown 83-94 in 7/8 (2+2+3): A B A C on E5/F5 (Phrygian bII) ----------
def breakdown(start):
    for k in range(12):
        bar = start + k
        s = bs(bar)
        c = power(bar_chord_names[bar])
        grp = k % 4
        if grp == 0:    # A: accent at each group start: (2)(2)(3) -> slots 0,4,8
            pat = 'X-p-X-p-X-p-p-'
        elif grp == 1:  # B: off-beat answers inside groups
            pat = 'X-p-p-X-p-X-p-'
        elif grp == 2:  # A
            pat = 'X-p-X-p-X-p-p-'
        else:           # C: combines, with dead-note choke and gallop in the 3-group
            pat = 'X-p-X-D-X-ppX-'
        rg.pattern(s, pat, c)
breakdown(83)
