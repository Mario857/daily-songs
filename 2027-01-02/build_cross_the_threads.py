#!/usr/bin/env python3
"""Cross the Threads — original progressive groove metal for 2027-01-02."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
from fractions import Fraction as F
import itertools, json
import guitarpro as gp

OUT = Path(__file__).resolve().parent
GP5 = OUT / "01_Cross_the_Threads_progressive-groove-metal_Ab-dorian.gp5"
Q, BAR, TEMPO = 960, 3840, 115
GUITAR = [66, 61, 56, 51, 46, 39]  # high -> low: Gb4 Db4 Ab3 Eb3 Bb2 Eb2
BASS = [44, 39, 34, 27]            # high -> low: Ab2 Eb2 Bb1 Eb1

def n(name):
    if isinstance(name, int):
        return name
    base = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[name[0]]
    i = 1
    while i < len(name) and name[i] in "b#":
        base += -1 if name[i] == "b" else 1
        i += 1
    return 12 * (int(name[i:]) + 1) + base

def pcs(s):
    return {n(x + "3") % 12 for x in s.split()}

SCALE = pcs("Ab Bb Cb Db Eb F Gb")
PAL = {
    "M": pcs("Ab Cb Db Eb Gb"),
    "D": pcs("Ab Cb Db Eb F"),
    "G": pcs("Ab Bb Db Eb Gb"),
}
# root, fifth, palette, voicing as (string, fret)
CH = {
    "Ab5":  ("Ab", "Eb", "M", [(6,5),(5,5),(4,5)]),
    "Abm6": ("Ab", "Eb", "D", [(6,5),(5,5),(3,3)]),
    "Cb5":  ("Cb", "Gb", "M", [(5,1),(4,3),(3,3)]),
    "Db5":  ("Db", "Ab", "M", [(5,3),(4,5),(3,5)]),
    "Gb5":  ("Gb", "Db", "M", [(4,3),(3,5),(2,5)]),
    "Db":   ("Db", "Ab", "D", [(5,3),(4,5),(2,4)]),
    "Gb":   ("Gb", "Db", "G", [(5,3),(4,3),(3,2)]),
    "Ebm":  ("Eb", "Bb", "G", [(4,0),(3,2),(1,0)]),
    "Fm":   ("F", "Cb", "D", [(4,2),(3,3),(2,4)]),
}
def vp(chord):
    return [GUITAR[s-1] + f for s, f in CH[chord][3]]

VERSE_CH = "Ab5 Ab5 Ab5 Cb5 Ab5 Ab5 Db5 Ab5"
CHORUS_CH = "Abm6 Db Gb Ebm Abm6 Db Fm Gb"
SECTIONS = [
    ("Intro", "Ab5 Ab5 Ab5 Ab5"),
    ("Verse 1", VERSE_CH),
    ("Pre-Chorus 1", "Db Fm Gb Ebm"),
    ("Chorus 1", CHORUS_CH),
    ("Riff Return", "Ab5 Ab5 Ab5 Ab5"),
    ("Verse 2", VERSE_CH),
    ("Pre-Chorus 2", "Db Fm Gb Ebm"),
    ("Chorus 2", CHORUS_CH),
    ("Riff Battle", " ".join(["Ab5"] * 12)),
    ("Quiet Bridge", "Ab5 Ab5 Fm Db"),
    ("Polymetric Rise", " ".join(["Ab5"] * 5)),
    ("Final Chorus", CHORUS_CH),
    ("Final Riff", "Ab5 Ab5 Ab5 Ab5"),
    ("Outro", "Ab5 Cb5 Db5 Ab5"),
]
CHORDS, SEC, START, MARKERS = {}, {}, {}, {}
for title, chords in SECTIONS:
    START[title] = len(CHORDS) + 1
    for i, c in enumerate(chords.split()):
        b = len(CHORDS) + 1
        CHORDS[b], SEC[b] = c, title
        if i == 0:
            MARKERS[b] = title
NB = len(CHORDS)

TRACKS = ["Rhythm Guitar", "Lead Guitar", "Clean Guitar", "Bass", "Voice", "Drums"]
RG, LG, CG, BS, VO, DR = TRACKS
EV = {t: [] for t in TRACKS}
ANTICIPATED = {}  # bar -> chord arriving on the "and" of beat 4

def T(b, pos=0):
    v = (b - 1) * BAR + F(pos) * Q
    assert F(v).denominator == 1, (b, pos, v)
    return int(v)

def put(t, b, pos, dur, pitches, vel=79, **flags):
    if not isinstance(pitches, (list, tuple)):
        pitches = [pitches]
    ps = [n(p) for p in pitches]
    st, en = T(b, pos), T(b, F(pos) + F(dur))
    assert st < en <= NB * BAR, (t, b, pos, dur)
    e = dict(start=st, end=en, pitches=ps, vel=vel, **flags)
    EV[t].append(e)
    return e

def line(t, b, spec, vel=79, **flags):
    """Space-separated position:duration:pitch items, in sixteenth-note units."""
    out = []
    for item in spec.split():
        v = vel
        if "@" in item:
            item, vs = item.split("@")
            v = int(vs)
        p, d, name = item.split(":")
        out.append(put(t, b, F(p)/4, F(d)/4, name.split("+"), v, **flags))
    return out

CHUG = {
    "Ab5": ("Ab2","Eb3"), "Abm6": ("Ab2","Eb3"), "Cb5": ("Cb3","Gb3"),
    "Db5": ("Db3","Ab3"), "Gb5": ("Gb3","Db4"), "Db": ("Db3","Ab3"),
    "Gb": ("Db3","Gb3"), "Ebm": ("Eb3","Gb3"), "Fm": ("F3","Cb4"),
}
ALT = {
    "Ab5": ("Db5","Gb5"), "Cb5": ("Ab5","Gb5"), "Db5": ("Ab5","Gb5"),
}

CHUG_POS={"Ab2":(6,5),"Eb3":(5,5),"Cb3":(5,1),"Gb3":(4,3),"Db3":(5,3),"Ab3":(4,5),"F3":(4,2),"Cb4":(3,3)}
for _p,(_s,_f) in CHUG_POS.items():
 assert GUITAR[_s-1]+_f==n(_p),_p

def chord_hit(b, pos, dur, chord=None, kind="X", vel=None, text=True, **flags):
    chord = chord or CHORDS[b]
    voicing = list(CH[chord][3])
    opts = dict(flags)
    if kind in ("p","q","g"):
        pitches = [n(CHUG[chord][1 if kind == "q" else 0])]
        opts["fixed"] = [CHUG_POS[CHUG[chord][1 if kind == "q" else 0]]]
        v = 47 if kind == "g" else 79
        opts["palm"] = True
        if kind == "g":
            opts["ghost"] = True
    else:
        if kind == "m":
            voicing = voicing[:2]
        pitches = [GUITAR[s-1]+f for s,f in voicing]
        opts["fixed"] = voicing
        v = {"X":111, "m":79, "s":95, "g":47}.get(kind, 111)
        if kind == "X":
            opts["accent"] = True
        if kind == "s":
            opts["stacc"] = True
    if text and kind in ("X","m","s"):
        opts["chord"] = chord
    return put(RG, b, pos, dur, pitches, vel if vel is not None else v, **opts)

def rhythm(b, pattern, velshift=0, text=True):
    beats = pattern.split()
    assert len(beats) == 4, (b, pattern)
    chord = CHORDS[b]
    prev = None
    labelled = False
    for bi, cell in enumerate(beats):
        size = len(cell)
        assert size in (3,4,5,6), (b, cell)
        step = F(1, size)
        for j, c in enumerate(cell):
            pos = bi + j * step
            if c == "-":
                assert prev is not None and prev["end"] == T(b,pos), (b,pattern,bi,j)
                prev["end"] = T(b, pos + step)
            elif c == ".":
                prev = None
            else:
                target = chord
                kind = c
                if c in ("Y","Z"):
                    target = ALT[chord][0 if c == "Y" else 1]
                    kind = "X"
                show = text and not labelled and kind in ("X","m","s") and target == chord
                # Keep chord changes visible even on a repeated chord at phrase starts.
                if show:
                    same = b > 3 and CHORDS[b-1] == chord and b not in MARKERS
                    show = not same or (b - START[SEC[b]]) % 4 == 0
                e = chord_hit(b, pos, step, target, kind, text=show)
                if show:
                    labelled = True
                if velshift:
                    e["vel"] = min(127, max(15, e["vel"] + velshift))
                prev = e

# Main hook: varied quintuplet permutations, plain quarters, and open space.
RA = "X-pp. ..Y-. .... X---"
RB = "X..pp .pZ-. X--- ...."
RC = "X-.pp .Y-p. ..X.. ...."
RD = "X-p.p ...Y- X--- ...."

VA = "p-pg. ..m-. .... p---"
VB = "p..pg .gm-. p--- ...."
VC = "p-.pg .m--g p--- ...."
VB2 = ".p-pg ..m-. p--- ...."

CA = "X--m ..m- X--- ...."
CB = "X--- --.. X-m- ...."
CC = "X-m. ..X- m--- ...."

BASS_RF = {
 "Ab5":("Ab1","Eb2"), "Abm6":("Ab1","Eb2"), "Cb5":("Cb2","Gb1"),
 "Db5":("Db2","Ab1"), "Db":("Db2","Ab1"), "Gb":("Gb1","Db2"),
 "Gb5":("Gb1","Db2"), "Ebm":("Eb2","Bb1"), "Fm":("F1","Cb2"),
}

def bass(b, spec, vel=95):
    """R=root, L=fifth, A=approach to following bass note, N=next bar root."""
    root, fifth = BASS_RF[CHORDS[b]]
    for item in spec.split():
        p, d, sym = item.split(":")
        if sym == "R": pitch = root
        elif sym == "L": pitch = fifth
        elif sym == "A": pitch = 0
        elif sym == "N":
            pitch = BASS_RF[CHORDS[b+1]][0]
        else: pitch = sym
        e = put(BS, b, F(p)/4, F(d)/4, pitch, vel)
        if sym == "A":
            e["approach"] = True

# Intro: bass states its own hook first.
BASS_LEAD_A = "0:3:R 4:2:L 6:1:L 8:3:R 12:2:L 15:1:A"
BASS_LEAD_B = "0:2:R 2:1:R 4:3:L 8:2:R 10:1:A 12:2:L 14:1:L 15:1:A"
BASS_LEAD_C = "0:2:R 3:1:A 4:2:L 8:2:L 10:2:A 12:2:R 15:1:A"

# Middle-gap and end-gap answers.
BM1 = "0:2:R 8:2:L 11:1:A"
BM2 = "0:1:R 8:1:L 9:1:A 10:2:R"
BM3 = "0:2:R 8:4/3:L 28/3:4/3:A"
BE1 = "0:2:R 12:2:L 15:1:A"
BE2 = "0:1:R 12:4/3:L 40/3:4/3:A"
BE3 = "0:2:R 12:2:L 14:1:L 15:1:A"
BE4 = "0:3:L 12:3:R 15:1:A"

def groove(b, pattern, bspec, velshift=0):
    rhythm(b, pattern, velshift=velshift)
    bass(b, bspec)

# Intro
bass(1, BASS_LEAD_A)
bass(2, BASS_LEAD_B)
groove(3, RA, BM1)
groove(4, RB, BE2)

# Verses
for vi, name in enumerate(["Verse 1", "Verse 2"]):
    s = START[name]
    for i in range(8):
        b = s+i
        k = i % 4
        if vi == 0:
            pat = [VA, VB, VA, VC][k]
        else:
            pat = [VA, VB2, VC, RB][k]
        if i == 7:
            pat = RC
        if pat in (RA, VA):
            bs = BM1 if (i//4 + vi) % 2 == 0 else BM3
        else:
            bs = [BE1, BE2, BE4, BE1][(i + vi) % 4]
        groove(b, pat, bs, velshift=-16 if vi == 0 else 0)

# Pre-choruses: staccato, growing louder.
PRE = [
 "s... s... s... ....",
 "s.s. ..s. s--- ....",
 "s.ss ..s. s.s. ....",
 "s.ss s.s. ss.. ....",
]
for pi, name in enumerate(["Pre-Chorus 1", "Pre-Chorus 2"]):
    s = START[name]
    for i in range(4):
        b=s+i
        pat=PRE[i]
        if pi == 1 and i == 1:
            pat="s.s. s... ..s. ...."
        rhythm(b,pat)
        for e in EV[RG]:
            if (b-1)*BAR <= e["start"] < b*BAR:
                level = i*4 + (e["start"]-(b-1)*BAR)//Q
                e["vel"] = [47,63,63,79,79,79,79,95,95,95,95,111,111,111,111,127][min(level,15)]
        bass(b, ["0:4:R 12:2:L 15:1:A",
                 "0:2:R 8:2:L 12:2:R 15:1:A",
                 "0:2:R 4:2:L 12:4/3:L 40/3:4/3:A",
                 "0:2:R 8:2:L 12:2:R 14:1:R 15:1:A"][i])

# Choruses. Bar 4 anticipates the return to Abm6.
def chorus(name, final=False, second=False):
    s=START[name]
    for i in range(8):
        b=s+i
        if i == 3:
            rhythm(b, "X--- --.. X-m- ....")
            ANTICIPATED[b] = CHORDS[b+1]
            nxt = CHORDS[b+1]
            e = chord_hit(b, F(7,2), F(3,2), nxt, "X", text=True)
            bass(b, "0:2:R 4:2:L 12:2:L 14:2:N")
            continue
        if i == 4:
            # Tied continuation from the previous bar; no new downbeat attack.
            pat = "---- ..m- X--- ...." if not final else "---- ..X- m-m- ...."
            prev=EV[RG][-1]
            assert prev["end"] == T(b,1)
            rhythm(b, "X--- ..m- X--- ...." if not final else "X--- ..X- m-m- ....")
            first=[e for e in EV[RG] if e["start"]==T(b)][0]
            EV[RG].remove(first)
            prev["end"]=first["end"]
            bass(b, BE1)
            continue
        if i in (0,5):
            pat=CA
        elif i in (1,6):
            pat=CB
        elif i == 2:
            pat=CC if (second or final) else CA
        else:
            pat=CC
        if final and i == 0:
            pat="X--m ..X- X-p. ...."
        rhythm(b,pat,velshift=0)
        if pat == CB:
            # Beat 3 starts with guitar; beat 2 has gaps. Use end gap.
            bs = BE2 if i % 2 else BE1
        else:
            bs = [BE1, BE3, BE2, BE4][(i + int(second) + int(final)) % 4]
        bass(b,bs)

chorus("Chorus 1")
chorus("Chorus 2", second=True)
chorus("Final Chorus", final=True)

for i in range(4):
    b=START["Riff Return"]+i
    groove(b,[RA,RB,RA,RC][i],[BM1,BE3,BM3,BE2][i])

# Battle: bass leads, guitar answers, then trades shorten.
s=START["Riff Battle"]
for i in range(12):
    b=s+i
    if i in (0,4):
        bass(b,BASS_LEAD_A if i==0 else BASS_LEAD_C)
    elif i in (1,5):
        bass(b,BASS_LEAD_B if i==1 else "0:2:L 3:1:A 4:2:R 6:2:A 8:2:L 12:4/3:R 40/3:4/3:A")
    elif i in (2,6):
        groove(b,RA if i==2 else RD, BM1 if i==2 else BE3)
    elif i in (3,7):
        groove(b,RB if i==3 else RC, BE2 if i==3 else BE1)
    elif i==8:
        bass(b,BASS_LEAD_C)
    elif i==9:
        groove(b,RD,BE3)
    elif i==10:
        rhythm(b,".... .... X-pp. ..Y-.")
        bass(b,"0:2:R 2:1:R 4:2:L 6:1:L 7:1:Gb1")
    elif i==11:
        rhythm(b,"X..pp .pZ-. .... ....")
        bass(b,"8:2:R 10:1:R 11:1:Db2 12:2:L 15:1:A")

# Quiet bridge: drone, then slow triplets.
s=START["Quiet Bridge"]
bass(s,"0:16:R",79)
bass(s+1,"0:12:R 12:4:L",79)
bass(s+2,"0:8:L 8:4:R 12:3:L",79)
bass(s+3,"0:6:R 8:4:L 12:3:R 15:1:A",79)

# Five-bar bridge: four cycles of five beats against twenty beats of 4/4.
s=START["Polymetric Rise"]
poly_cycle=[(0,F(3,2),"Ab1"),(2,1,"Eb2"),(4,F(1,2),"Ab1"),(F(9,2),F(1,2),"Gb1")]
for cyc in range(4):
    for p,d,pitch in poly_cycle:
        absolute=cyc*5+F(p)
        b=s+int(absolute//4)
        put(BS,b,absolute%4,d,pitch,111 if p==0 else 95,accent=(p==0))

rhythm(s,"X--- .... X--- ....",velshift=-16)
# 3-against-4: guitar accents every three sixteenths for three bars.
for k in range(16):
    absolute16=k*3
    b=s+1+absolute16//16
    off=absolute16%16
    chord_hit(b,F(off,4),F(1,2),"Ab5" if k%4!=3 else "Db5","X",vel=95 if k else 111,text=(k==0))
rhythm(s+4,"p.pp p.p. X-p. X...",velshift=0)
for e in EV[RG]:
    if (s+3)*BAR <= e["start"] < (s+4)*BAR:
        e["vel"]=[63,79,95,111][(e["start"]-(s+3)*BAR)//Q]

for i in range(4):
    b=START["Final Riff"]+i
    groove(b,[RA,RB,RD,RC][i],[BM1,BE3,BE2,BE1][i],velshift=16)

s=START["Outro"]
rhythm(s,"X--- .... .... ....",velshift=-16)
bass(s,"0:6:R 8:2:L 12:2:R 15:1:A",79)
rhythm(s+1,"m--- .... m--- ....",velshift=-16)
bass(s+1,"0:6:R 8:4:L 12:3:R 15:1:A",79)
rhythm(s+2,"m--- .... .... ....",velshift=-16)
bass(s+2,"0:6:R 8:4:L 12:2:R 15:1:A",79)
chord_hit(s+3,0,4,kind="X",vel=79)
bass(s+3,"0:16:R",79)


# ---------------- Melodic material ----------------
THEME = "2:2:Cb4 4:2:Eb4 6:3:Eb4 9:1:Db4 10:2:Cb4 12:3:Ab3"
ANSWER = "2:2:Db4 4:2:F4 6:3:F4 9:1:Eb4 10:2:Db4 12:3:Ab3"

SYLLABLES = []
LYRIC_LINES = []

def sing(b, words, spec, vel=95, direct=False):
    words_clean = words
    syl = []
    for w in words_clean.replace(",", "").replace("?", "").replace("!", "").replace('"', "").split():
        parts = w.split("-")
        for j,p in enumerate(parts):
            syl.append(p + ("-" if j < len(parts)-1 else ""))
    items=spec.split()
    assert len(syl)==len(items), (b,words,len(syl),len(items))
    evs=line(VO,b,spec,vel)
    for e,sy in zip(evs,syl):
        e["lyric"]=sy
        if direct:
            e["direct"]=True
    # Preserve word spacing while retaining hyphens between syllables.
    joined=""
    for j,sy in enumerate(syl):
        joined += sy
        if not sy.endswith("-") and j < len(syl)-1:
            joined += " "
    LYRIC_LINES.append((b,joined))
    SYLLABLES.extend(syl)

V_A="2:2:Ab3 4:1:Ab3 5:1:Cb4 6:2:Db4 8:2:Eb4 10:2:Db4 12:3:Cb4"
V_B="2:2:Eb4 4:2:Db4 6:1:Cb4 7:1:Db4 8:2:Cb4 10:2:Ab3 12:3:Ab3"
V_C="1:1:Ab3 2:2:Cb4 4:2:Eb4 6:2:Gb4 8:2:Eb4 10:1:Db4 11:4:Ab3"
V_CB="2:2:Cb4 4:1:Cb4 5:1:Db4 6:2:Eb4 8:2:Gb4 10:2:Eb4 12:3:Cb4"
V_DB="2:2:Db4 4:2:Eb4 6:1:Eb4 7:1:Db4 8:2:Ab3 10:2:Cb4 12:3:Db4"
V_END="2:2:Cb4 4:2:Db4 6:2:Eb4 8:1:Db4 9:1:Cb4 10:2:Ab3 12:3:Ab3"

verse1=[
 ("A-da pulls the black wool tight",V_A),
 ("Yu-na threads the cop-per yarn",V_B),
 ("Each one keeps her half a-part",V_C),
 ("Nei-ther speaks be-side the fire",V_CB),
 ("Af-ter dark they wake a-gain",V_A),
 ("Each un-picks the oth-er's row",V_B),
 ("Half a tap-es-try re-mains",V_DB),
 ("Win-ter knocks up-on the door",V_END),
]
verse2=[
 ("A-da throws her shut-tle down",V_A),
 ("Yu-na holds the fall-en beam",V_B),
 ("Take my cor-ner Yu-na shouts",V_C),
 ("A-da turns a-way in rage",V_CB),
 ("Wa-ter soaks the cop-per yarn",V_C),
 ("Chil-dren hud-dle by the wall",V_B),
 ("Both re-mem-ber fa-ther's hands",V_DB),
 ("Nei-ther one can lift a-lone",V_END),
]
for name, content in [("Verse 1",verse1),("Verse 2",verse2)]:
 for i,(w,m) in enumerate(content):
   sing(START[name]+i,w,m,79 if name=="Verse 1" else 95)

PRE_MEL=[
 "0:2:Db4 2:2:Db4 4:2:F4 6:2:F4 8:3:Ab4 11:1:F4 12:3:Eb4",
 "0:2:F4 2:2:F4 4:2:Ab4 6:2:Ab4 8:2:F4 10:2:Eb4 12:3:Cb4",
 "0:2:Bb3 2:2:Db4 4:2:Eb4 6:2:Gb4 8:3:Eb4 11:1:Db4 12:3:Bb3",
 "0:2:Eb4 2:2:Eb4 4:2:Gb4 6:2:Eb4 8:3:Gb4 11:1:Gb4 12:3:Eb4",
]
pres=[
 ["Thun-der splits the ce-dar beam","Rain comes down up-on the floor",
  "Chil-dren run in from the square","Who will close the bro-ken door?"],
 ["Snow blows through the gap a-bove","Neigh-bors crowd be-neath the loom",
  "Yours or mine their voic-es rise","Nei-ther sis-ter will give in"],
]
for pi,name in enumerate(["Pre-Chorus 1","Pre-Chorus 2"]):
 for i,w in enumerate(pres[pi]):
   sing(START[name]+i,w,PRE_MEL[i],[79,79,95,111][i])

chorus_words=[
 ("Pull the thread, hold the line",THEME),
 ("Two hands, weave through the night",ANSWER),
 ("Cross the threads a-bove us","1:1:Db4 2:2:Eb4 4:3:Gb4 7:1:Eb4 8:4:Db4 12:3:Bb3"),
 ("Shel-ter from the rain","2:3:Eb4 5:1:Db4 6:2:Bb3 8:2:Db4 10:4:Eb4"),
 ("Pull the thread, hold the line",THEME),
 ("Two hands, weave through the night",ANSWER),
 ("Lift the heav-y cloth","2:2:F4 4:2:Ab4 6:2:Ab4 8:2:F4 10:4:Cb4"),
 ("Two hands hold as one","2:2:Gb4 4:2:Eb4 6:3:Db4 9:1:Eb4 10:4:Db4"),
]
for ci,name in enumerate(["Chorus 1","Chorus 2","Final Chorus"]):
 for i,(w,m) in enumerate(chorus_words):
   if ci==2 and i==3:
      w="Shel-ter for us all"
      m="2:3:Bb3 5:1:Db4 6:2:Eb4 8:2:Gb4 10:4:Eb4"
   if ci==2 and i==7:
      w="Both our names will stay"
      m="2:2:Eb4 4:2:Gb4 6:3:Eb4 9:1:Db4 10:4:Bb3"
   sing(START[name]+i,w,m,111 if ci==2 else 95)

# Quarter-note triplets: six equal notes across two groups of three.
s=START["Quiet Bridge"]
sing(s+2,"Our fa-ther hummed this tune",
     "0:8/3:F4 8/3:8/3:Ab4 16/3:8/3:F4 8:8/3:Eb4 32/3:8/3:Db4 40/3:8/3:Cb4",79,direct=True)
sing(s+3,"Now sing it back to me",
     "0:8/3:Db4 8/3:8/3:Eb4 16/3:8/3:F4 8:8/3:Ab4 32/3:8/3:F4 40/3:8/3:Eb4",79,direct=True)

sing(START["Outro"]+2,"Two names on the loom","2:2:Db4 4:2:Eb4 6:3:Cb4 9:1:Db4 10:5:Ab3",79)
sing(START["Outro"]+3,"Hold the line","4:4:Cb4 8:2:Cb4 10:6:Ab3",63)

def transpose_spec(spec, semis):
 out=[]
 for item in spec.split():
   p,d,name=item.split(":")
   out.append(f"{p}:{d}:{n(name)+semis}")
 # Numeric pitches are supported by line() through a custom wrapper below.
 return out

def lead(b,spec,vel=95,octave=0,**flags):
 out=[]
 for item in spec.split():
   p,d,name=item.split(":")
   out.append(put(LG,b,F(p)/4,F(d)/4,n(name)+12*octave,vel,**flags))
 return out

def half_triplets(b,names,vel=79):
 for j,name in enumerate(names):
   put(LG,b,F(4*j,3),F(4,3),name,vel,direct=True)

# Intro theme and response.
lead(3,THEME,95,octave=1)
lead(4,"2:2:Ab4 4:2:Gb4 6:2:Eb4 8:4:Db4 12:4/3:Eb4 40/3:4/3:Db4 44/3:4/3:Ab3",79)

# Instrumental return develops the theme.
s=START["Riff Return"]
lead(s,THEME,95,octave=1)
lead(s+1,"2:2:Ab4 4:2:Cb5 6:3:Cb5 9:1:Ab4 10:2:Gb4 12:3:Eb4",95)
lead(s+2,THEME,111,octave=1)
lead(s+3,"4:4/3:Eb4 16/3:4/3:Gb4 20/3:4/3:Ab4 8:3:Cb5 11:1:Ab4 12:3:Eb4",95)

# Sparse responses: in verses, lead enters only near the end of every fourth bar.
# Most vocal bars are full, so the lead instead answers during instrumental battles.
s=START["Riff Battle"]
lead(s+1,"8:2:Eb4 10:2:Db4 12:3:Cb4",79)
lead(s+5,"8:4/3:Ab4 28/3:4/3:Gb4 32/3:4/3:Eb4 12:3:Db4",79)
lead(s+8,"8:2:Gb4 10:2:Ab4 12:3:Eb4",79)

s=START["Quiet Bridge"]
half_triplets(s+1,["Eb4","Db4","Cb4"],79)

s=START["Polymetric Rise"]
half_triplets(s,["Ab3","Cb4","Eb4"],79)
lead(s+2,"2:3:Eb4 5:3:Gb4 8:3:Ab4 11:3:Cb5",95)
half_triplets(s+3,["Cb5","Ab4","Gb4"],95)

# Final chorus: lead doubles selected phrases one octave above, quietly.
s=START["Final Chorus"]
lead(s,THEME,79,octave=1)
lead(s+4,THEME,79,octave=1)
lead(s+6,"2:2:Ab4 4:2:Cb5 6:4:Cb5 10:5:Ab4",79)

s=START["Final Riff"]
lead(s,THEME,111,octave=1)
lead(s+1,"2:2:Ab4 4:2:Cb5 6:3:Db5 9:1:Cb5 10:2:Ab4 12:3:Gb4",111)
lead(s+2,THEME,111,octave=1)
lead(s+3,"2:2:Eb5 4:2:Db5 6:2:Cb5 8:4:Ab4 12:3:Eb4",95)

s=START["Outro"]
lead(s,THEME,79,octave=1)
half_triplets(s+3,["Eb4","Cb4","Ab3"],63)

# Clean guitar: broken chords and pick-pick-strum figures.
CLEAN={
 "Ab5":("Ab3","Eb4","Cb4","Gb4"),
 "Abm6":("Ab3","Eb4","Cb4","F4"),
 "Cb5":("Gb3","Eb4","Cb4","Ab4"),
 "Db5":("Ab3","Db4","Eb4","Ab4"),
 "Db":("Ab3","Db4","F4","Eb4"),
 "Gb":("Bb3","Db4","Gb4","Eb4"),
 "Ebm":("Bb3","Eb4","Gb4","Db4"),
 "Fm":("Ab3","Cb4","F4","Eb4"),
}
def clean_arp(b,variant=0,vel=63):
 a,c,d,e=CLEAN[CHORDS[b]]
 if variant==0:
   spec=f"2:2:{a} 4:3:{c} 7:1:{d} 8:4:{e} 14:2:{c}"
 elif variant==1:
   # Pick-pick-strum.
   spec=f"0:2:{a} 2:2:{c} 4:6:{d}+{e} 11:1:{c} 12:3:{d}"
 elif variant==2:
   # Quarter-note triplets.
   spec=f"0:8/3:{a} 8/3:8/3:{d} 16/3:8/3:{c} 8:8/3:{e} 32/3:8/3:{d} 40/3:8/3:{c}"
 elif variant==3:
   spec=f"1:2:{c} 3:3:{d} 6:2:{e} 8:3:{d} 12:4:{c}+{e}"
 else:
   spec=f"0:3:{a} 3:3:{c} 6:2:{d} 8:6:{e}"
 es=line(CG,b,spec,vel)
 if variant==2:
   for x in es: x["direct"]=True

for b in range(1,NB+1):
 sec=SEC[b]; i=b-START[sec]
 if sec=="Intro":
   clean_arp(b,[0,1,0,4][i])
 elif sec=="Verse 1":
   clean_arp(b,0 if i<4 else (1 if i%2==0 else 4),63)
 elif sec=="Pre-Chorus 1" and i<2:
   clean_arp(b,4,63)
 elif sec=="Chorus 1" and i>=4:
   clean_arp(b,1,63)
 elif sec=="Verse 2":
   if i<4:
      clean_arp(b,2 if i%2 else 3,63)
   elif i%2==0:
      clean_arp(b,1,79)
 elif sec=="Pre-Chorus 2" and i<2:
   clean_arp(b,3,63)
 elif sec=="Chorus 2":
   clean_arp(b,1 if i%2==0 else 3,79)
 elif sec=="Riff Battle" and i in (0,1,4,5):
   clean_arp(b,4,47)
 elif sec=="Quiet Bridge":
   if i==0:
      line(CG,b,"4:2:Ab3 6:2:Eb4 8:6:Cb4+Eb4",63)
   elif i==1:
      clean_arp(b,0,47)
   elif i==2:
      clean_arp(b,1,63)
   else:
      clean_arp(b,1,79)
 elif sec=="Polymetric Rise" and i<2:
   clean_arp(b,4,63)
 elif sec=="Final Chorus":
   clean_arp(b,2 if i in (1,5) else (1 if i%2==0 else 3),79)
 elif sec=="Outro":
   if i<3: clean_arp(b,[0,1,1][i],63)
   else: line(CG,b,"0:16:Ab3+Eb4",47)

# Correct clean-guitar notes during anticipated chord changes later if needed.

# ---------------- Drums ----------------
KIT={
 "k":(36,6),"s":(38,5),"x":(37,5),"h":(42,1),"o":(46,1),
 "c":(49,2),"r":(51,3),"t":(48,4),"u":(45,4),"v":(41,4),
}
DRUMS={}  # absolute tick -> string -> (midi, vel)
def drum(b,pos,key,vel=79):
 st=T(b,pos)
 midi,string=KIT[key]
 DRUMS.setdefault(st,{})[string]=(midi,vel)

def drum_row(b,pattern,key,vel):
 assert len(pattern)==16,(pattern,len(pattern))
 for j,c in enumerate(pattern):
   if c=="X": drum(b,F(j,4),key,min(127,vel+16))
   elif c=="x": drum(b,F(j,4),key,vel)
   elif c=="g": drum(b,F(j,4),key,47)

for b in range(1,NB+1):
 sec=SEC[b]; i=b-START[sec]
 sec_count=sum(1 for x in SEC.values() if x==sec)
 last=i==sec_count-1

 if sec=="Quiet Bridge":
   if i==1:
      drum(b,0,"k",47); drum(b,2,"h",47)
   elif i==2:
      drum(b,0,"k",63); drum(b,2,"x",63); drum(b,3,"h",47)
   elif i==3:
      drum_row(b,"x...x...x...x.x.","x",63)
      drum_row(b,"x.......x.......","k",63)
   continue
 if sec=="Intro" and i<2:
   drum_row(b,"x.....x...x....." if i==0 else "x.....x...x...x.","k",79)
   drum_row(b,"....x.......x...","x",63)
   drum_row(b,"x.x.x.x.x.x.x.x." if i==1 else "x...x...x...x...","h",47)
   continue
 if sec=="Outro":
   if i==0:
      drum(b,0,"c",79); drum(b,0,"k",79); drum(b,2,"x",63); drum(b,3,"h",47)
   elif i==1:
      drum(b,0,"k",63); drum(b,1,"h",47); drum(b,2,"x",63); drum(b,3,"r",47)
   elif i==2:
      drum(b,0,"k",63); drum(b,2,"x",47); drum(b,3.5,"h",47)
   else:
      drum(b,0,"c",63); drum(b,0,"k",63)
   continue

 # Remove cymbal conflicts by writing one timekeeping voice.
 chorus_sec="Chorus" in sec
 heavy=sec in ("Riff Return","Final Riff","Riff Battle")
 if chorus_sec:
   kicks=["x.....x.x.....x.","x..x..x...x..x..","x.....x...x.x...","x..x....x..x.x.."]
   kick=kicks[i%4]
   if i==4: kick="..x...x.x.....x."
   drum_row(b,kick,"k",111)
   drum_row(b,"....X.......X..." if i%2==0 else "....X..g....X...","s",95)
   if i in (0,4):
      drum(b,0,"c",111)
      drum_row(b,"..x.x.x.x.x.x.x.","r" if sec!="Chorus 1" else "h",79)
   else:
      drum_row(b,"x.x.x.x.x.x.x.x." if i%2==0 else "x.x.x.x.x.x.x...", "r" if sec=="Final Chorus" else "h",79)
      if i%2: drum(b,F(7,2),"o",79)
 elif sec.startswith("Pre-Chorus"):
   kick=["x.......x.......","x.....x.x.......","x...x...x...x...","x.x.x.x.x.x....."][i]
   drum_row(b,kick,"k",79 if i<2 else 95)
   if i<3:
      drum_row(b,"....x.......x..." if i!=1 else "....x.......x..g","s",79+16*min(i,1))
      drum_row(b,"x.x.x.x.x.x.x.x." if i else "x...x...x...x...","h",63+16*(i>0))
   else:
      drum_row(b,"x...x...x.x.xxxx","s",95)
      drum_row(b,"x.x.x.x.........","h",79)
 elif sec.startswith("Verse"):
   kicks=["x.....x...x.....","x..x....x.....x.","x.....x.x..x....","x..x..x...x....."]
   drum_row(b,kicks[(i+ (1 if sec=="Verse 2" else 0))%4],"k",95)
   if sec=="Verse 1" and i<4:
      drum_row(b,"........X.......","s",95)  # half-time
   else:
      drum_row(b,"....X.......X..." if i%2==0 else "....X.......X..g","s",95)
   if sec=="Verse 2" and i>=4:
      drum_row(b,"x.x.x.x.x.x.x.x." if i%2 else "x..x..x.x..x..x.","r",63)
   else:
      drum_row(b,"x.x.x.x.x.x.x.x." if i%2==0 else "x.xxx.x.x.x.x.x.","h",63)
 elif sec=="Polymetric Rise":
   drum_row(b,["x.......x.......","x..x..x...x..x..","x...x.x...x...x.","x..x....x..x..x.","x.x.x.x.x.x.x..."][i],"k",95)
   if i<4:
      drum_row(b,"........X.......","s",95)
   drum_row(b,"x...x...x...x..." if i<3 else "x.x.x.x.x.x.x.x.","r",79)
 elif heavy:
   kicks=["x..x..x.....x...","x...x.x...x.....","x..x....x.x.....","x.....x...x..x.."]
   drum_row(b,kicks[i%4],"k",111)
   if sec=="Riff Battle" and i in (0,1,4,5,8):
      drum_row(b,"........X.......","s",111)
      drum_row(b,"x.x.x.x.x.x.x.x.","r",63)
   else:
      drum_row(b,"....X.......X..." if i%2==0 else "....X.......X.g.","s",111)
      drum_row(b,"x.x.x.x.x.x.x.x." if i%2==0 else "x.xxx.x.x.xxx.x.","h",79)
 else: # intro bars 3-4
   drum_row(b,"x.....x...x....." if i==2 else "x...x...x.x.....","k",95)
   drum_row(b,"........X......." if i==2 else "....x.......x...","s",95)
   drum_row(b,"x.x.x.x.x.x.x.x.","h",63)

 if i==0 and not chorus_sec:
   drum(b,0,"c",95)

 if (last or (sec_count>=8 and i==sec_count//2-1)) and not sec.startswith("Pre-Chorus"):
   # Phrase-ending tom fill; clear existing timekeeping and snare in beat 4.
   for j in range(12,16):
      st=T(b,F(j,4))
      if st in DRUMS:
        for string in [1,3,4,5]:
          DRUMS[st].pop(string,None)
        if not DRUMS[st]: del DRUMS[st]
   fills=[
      [(12,"s"),(13,"t"),(14,"u"),(15,"v")],
      [(12,"t"),(14,"u"),(15,"v")],
      [(12,"s"),(14,"t"),(14.5,"u"),(15,"v"),(15.5,"v")],
   ]
   for p,key in fills[(b//4)%3]:
      drum(b,F(p)/4,key,95 if p<15 else 111)

# Add a few extra quiet details so repeated verse grooves remain distinct.
for b in range(1,NB+1):
 if SEC[b].startswith("Verse") and (b-START[SEC[b]]) in (1,2,5):
   drum(b,F(9,4),"s",47)

# Pack drum hits.
ordered=sorted(DRUMS)
for idx,st in enumerate(ordered):
 b=st//BAR+1
 end=min((b)*BAR, st+240)
 if idx+1<len(ordered):
   end=min(end,ordered[idx+1])
 notes=[(string,midi) for string,(midi,vel) in sorted(DRUMS[st].items())]
 EV[DR].append(dict(start=st,end=end,pitches=[m for _,m in notes],
                    vel=max(v for _,v in DRUMS[st].values()),
                    drumnotes=[(string,midi,vel) for string,(midi,vel) in sorted(DRUMS[st].items())],
                    no_tie=True))


# ---------------- Resolve harmonic timing and bass approaches ----------------
def harmony_at(st):
 b=st//BAR+1
 if b in ANTICIPATED and st-(b-1)*BAR >= 14*240:
   return ANTICIPATED[b]
 return CHORDS[b]

# Stop accompanying clean chords at an early chord change.
for t in [CG,LG,VO]:
 for e in EV[t]:
   b=e["start"]//BAR+1
   change=T(b,F(7,2))
   if b in ANTICIPATED and e["start"]<change<e["end"]:
      e["end"]=change

EV[BS].sort(key=lambda e:e["start"])
for i,e in enumerate(EV[BS]):
 if not e.get("approach"): continue
 ch=harmony_at(e["start"])
 pal=PAL[CH[ch][2]]
 target=EV[BS][i+1]["pitches"][0] if i+1<len(EV[BS]) else n("Ab1")
 previous=EV[BS][i-1]["pitches"][0] if i else target
 candidates=[]
 for p in range(29,40):
   if p%12 in pal and abs(p-target) in (1,2):
      candidates.append(p)
 if candidates:
   candidates.sort(key=lambda p:(abs(p-previous),abs(p-target)!=2,p))
   e["pitches"]=[candidates[0]]
 elif previous%12 in pal:
   e["pitches"]=[previous]
   e["approach"]=False
 else:
   raise AssertionError(("cannot resolve bass approach",e))

# ---------------- Render Guitar Pro ----------------
def build():
 song=gp.Song()
 song.title="Cross the Threads"
 song.artist="Mario Lucki"
 song.subtitle="Progressive groove metal"
 song.tempo=TEMPO
 song.key=gp.KeySignature.GMajorFlat
 song.words="Original lyrics, 2027-01-02"
 song.music="Original composition, 2027-01-02"
 song.measureHeaders=[]
 song.tracks=[]
 for b in range(1,NB+1):
   h=gp.MeasureHeader(number=b,start=960+(b-1)*BAR)
   h.timeSignature=gp.TimeSignature(numerator=4,denominator=gp.Duration(value=4))
   h.keySignature=song.key
   if b in MARKERS: h.marker=gp.Marker(title=MARKERS[b])
   song.measureHeaders.append(h)

 programs={RG:30,LG:29,CG:27,BS:34,VO:53,DR:0}
 volumes={RG:100,LG:91,CG:76,BS:105,VO:108,DR:100}
 channels={RG:0,LG:1,CG:2,BS:3,VO:4,DR:9}
 pans={RG:42,LG:82,CG:88,BS:64,VO:64,DR:64}

 for ti,t in enumerate(TRACKS):
   track=gp.Track(song,number=ti+1,name=t,isPercussionTrack=(t==DR))
   tuning=BASS if t==BS else ([64,59,55,50,45,40] if t==DR else GUITAR)
   track.strings=[gp.GuitarString(i+1,p) for i,p in enumerate(tuning)]
   track.channel=gp.MidiChannel(channel=channels[t],effectChannel=channels[t] if t==DR else [5,6,7,8,10][channels[t]],
                                instrument=programs[t],volume=volumes[t],balance=pans[t])
   track.measures=[]
   events=sorted(EV[t],key=lambda e:e["start"])
   for i in range(len(events)-1):
      assert events[i]["end"]<=events[i+1]["start"], (t,"overlap",events[i],events[i+1],events[i]["start"]//BAR+1)
   fretted=fingerings(t,events,tuning)
   segments=[[] for _ in range(NB)]
   for e,fs in zip(events,fretted):
      st=e["start"]
      cont=False
      while st<e["end"]:
        b=st//BAR
        en=min(e["end"],(b+1)*BAR)
        segments[b].append((st-b*BAR,en-b*BAR,e,fs,cont))
        st=en; cont=True

   for b in range(NB):
      meas=gp.Measure(track,song.measureHeaders[b])
      voice=meas.voices[0]
      segs=segments[b]
      timeline=[]
      cur=0
      for st,en,e,fs,cont in segs:
        if st>cur: timeline.append((cur,st,None,[],False))
        timeline.append((st,en,e,fs,cont))
        cur=en
      if cur<BAR: timeline.append((cur,BAR,None,[],False))

      # Determine the subdivision used by each quarter-note beat.
      grids={}
      for q in range(4):
        offs=set()
        for st,en,e,fs,cont in timeline:
          for x in (st,en):
            if q*Q < x < (q+1)*Q:
              offs.add(x-q*Q)
        if all(o%240==0 for o in offs): grids[q]=(1,1)
        elif all(o%192==0 for o in offs): grids[q]=(5,4)
        elif all(o%320==0 for o in offs): grids[q]=(3,2)
        elif all(o%160==0 for o in offs): grids[q]=(6,4)
        elif all(o%120==0 for o in offs): grids[q]=(1,1)
        else: raise AssertionError((t,b+1,q,offs))

      for st,en,e,fs,cont in timeline:
        pieces=split_time(st,en,grids,bool(e and e.get("direct")))
        pos=st
        for pi,(length,dur) in enumerate(pieces):
          tied=cont or pi>0
          beat=gp.Beat(voice,duration=clone_duration(dur),start=960+b*BAR+pos)
          if e is None or (e.get("no_tie") and tied):
            beat.status=gp.BeatStatus.rest
          else:
            beat.status=gp.BeatStatus.normal
            if t==DR:
              for string,midi,vel in e["drumnotes"]:
                beat.notes.append(gp.Note(beat,value=midi,velocity=vel,string=string,type=gp.NoteType.normal))
            else:
              for string,fret in fs:
                nt=gp.Note(beat,value=fret,velocity=e["vel"],string=string,
                           type=gp.NoteType.tie if tied else gp.NoteType.normal)
                nt.effect.palmMute=bool(e.get("palm"))
                nt.effect.staccato=bool(e.get("stacc")) and not tied
                nt.effect.accentuatedNote=bool(e.get("accent")) and not tied
                nt.effect.ghostNote=bool(e.get("ghost")) and not tied
                beat.notes.append(nt)
              if not tied:
                if e.get("chord"):
                  beat.text=e["chord"]
                if t in (RG,CG):
                  off=pos%Q
                  # Palm-muted chugs are downstrokes; other parts follow the alternating hand.
                  down=bool(e.get("palm")) or off in (0,480)
                  beat.effect.pickStroke=gp.BeatStrokeDirection.down if down else gp.BeatStrokeDirection.up
          voice.beats.append(beat)
          pos+=length
      track.measures.append(meas)
   song.tracks.append(track)

 lyr=gp.Lyrics(trackChoice=TRACKS.index(VO)+1)
 ordered_lyrics=sorted(LYRIC_LINES,key=lambda item:item[0])
 lyr.lines[0].startingMeasure=ordered_lyrics[0][0]
 lyr.lines[0].lyrics=" ".join(w for _,w in ordered_lyrics)
 song.lyrics=lyr
 gp.write(song,str(GP5))
 return song

def clone_duration(d):
 return gp.Duration(value=d.value,isDotted=d.isDotted,tuplet=gp.Tuplet(d.tuplet.enters,d.tuplet.times))

DCACHE={}
def durations(tup):
 if tup not in DCACHE:
   ds={}
   for tp in ([(1,1)] if tup==(1,1) else [(1,1),tup]):
     for val in (1,2,4,8,16,32,64):
       for dot in (False,True):
         d=gp.Duration(value=val,isDotted=dot,tuplet=gp.Tuplet(*tp))
         tm=F(d.time)
         if tm.denominator==1 and tm>0 and int(tm) not in ds:
            ds[int(tm)]=d
   DCACHE[tup]=ds
 return DCACHE[tup]

def split_time(st,en,grids,direct=False):
 if direct:
   for tup in [(3,2),(5,4),(6,4)]:
      ds=durations(tup)
      if en-st in ds:
         return [(en-st,ds[en-st])]
   raise AssertionError(("direct",st,en))
 out=[]
 cur=st
 while cur<en:
   length=en-cur
   # Preserve the midpoint: whole bars and half bars are the only long values.
   if cur==0 and length==BAR:
      out.append((BAR,gp.Duration(value=1))); break
   if cur in (0,2*Q) and length>=2*Q:
      out.append((2*Q,gp.Duration(value=2))); cur+=2*Q; continue
   q=cur//Q
   limit=min(en,(q+1)*Q)
   remain=limit-cur
   ds=durations(grids[q])
   choices=[d for d in ds if d<=remain and (cur-q*Q)%1==0]
   # Avoid a tuplet spelling for a straight duration when straight notation works,
   # but prefer consistent tuplet notation inside a tuplet beat.
   if grids[q]!=(1,1):
      preferred=[d for d in choices if (ds[d].tuplet.enters,ds[d].tuplet.times)==grids[q]]
      if preferred and max(preferred)==max(choices):
         choices=preferred
   assert choices,(st,en,cur,grids)
   d=max(choices)
   out.append((d,ds[d]))
   cur+=d
 return out

def fingerings(t,events,tuning):
 out=[]
 prev=5
 prev_notes=None
 prev_end=-10000
 for e in events:
   if t==DR:
      out.append([]); continue
   if e.get("fixed"):
      fs=list(e["fixed"])
   else:
      pitches=e["pitches"]
      options=[]
      for p in pitches:
        op=[]
        for s,openp in enumerate(tuning,1):
          f=p-openp
          if 0<=f<=(5 if t==BS else 12):
            op.append((s,f))
        assert op,(t,p,e)
        options.append(op)
      best=None
      for combo in itertools.product(*options):
        strings=[s for s,f in combo]
        if len(set(strings))!=len(strings): continue
        frets=[f for s,f in combo if f>0]
        center=(sum(frets)/len(frets)) if frets else prev
        spread=(max(frets)-min(frets)) if frets else 0
        cost=abs(center-prev)*1.8+spread*3+max([0]+frets)*0.12
        if prev_notes and e["start"]-prev_end<=240:
          for s,f in combo:
            for ps,pf in prev_notes:
              if s==ps and abs(f-pf)>4 and f>0 and pf>0:
                 cost+=30
        if best is None or cost<best[0]:
          best=(cost,list(combo))
      assert best is not None,(t,e)
      fs=best[1]
   frets=[f for s,f in fs if f>0]
   if frets: prev=sum(frets)/len(frets)
   prev_notes=fs
   prev_end=e["end"]
   out.append(fs)
 return out

if __name__=="__main__":
 build()
 plan=dict(tempo=TEMPO,bars=NB,chords=CHORDS,sections=START,markers=MARKERS,
           anticipated=ANTICIPATED,palettes={k:sorted(v) for k,v in PAL.items()},
           chord_info={k:dict(root=n(v[0]+"3")%12,fifth=n(v[1]+"3")%12,palette=v[2],voicing=vp(k)) for k,v in CH.items()},
           lyrics=[dict(bar=e["start"]//BAR+1,start=e["start"],lyric=e["lyric"],pitch=e["pitches"][0])
                   for e in sorted(EV[VO],key=lambda x:x["start"])])
 (OUT/"cross_the_threads_plan.json").write_text(json.dumps(plan,indent=2))
 print(f"Wrote {GP5}")
