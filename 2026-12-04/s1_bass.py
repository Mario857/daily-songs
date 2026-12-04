# ---------------- BASS ----------------
def bass_notes_for(ch, octave=1):
    r = CH[ch][0]
    return r
def bass_put(slot, ln, pc, oct_, vel=MED, **kw):
    midi = 12 * (oct_ + 1) + pc
    st, fr = ba.pitch(midi, 0, 19)
    ba.put(slot, ln, [(st, fr, 'normal')], vel, **kw)

def bass_lock_rhythm_guitar(track_src):
    """bass doubles every rhythm-guitar attack with the lowest pitch of that attack, one octave down-ish"""
    pass

# We'll build bass from same rhythm as rhythm guitar: iterate rg events
def build_bass_from_rg():
    for e in sorted(rg.ev, key=lambda e: e['start']):
        lows = []
        for st, fr, typ in e['notes']:
            lows.append(GTR[st - 1] + fr)
        m = min(lows)
        pc = m % 12
        # place bass in octave 1 (midi 24..35) unless note is higher; keep within one octave range E1..Eb2
        midi = 24 + pc
        if midi < 28:   # below E1 -> raise octave to keep register tight? keep >= E1 (28)
            midi += 12
        if midi > 40:   # keep <= E2
            midi -= 12
        st, fr = ba.pitch(midi, 0, 19)
        ba.put(e['start'], e['length'], [(st, fr, 'dead' if typ == 'dead' else 'normal')], e['vel'],
               palm=e.get('palm', False))
build_bass_from_rg()
# intro: bass silent in 1-2, doubles lead theme in 3-4 (low)
for e in list(lg.ev):
    b = bisect_bar = None
# intro bass doubles theme one octave down? keep simple: bass enters at bar 3 with root E pedals on beat
for bar in (3, 4):
    s = bs(bar)
    for off in (0, 4, 8, 12):
        bass_put(s + off, 4, 4, 1, MED)

