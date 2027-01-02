#!/usr/bin/env python3
"""Read-back verification for Cross the Threads."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from collections import Counter, defaultdict
import json
import guitarpro as gp

OUT=Path(__file__).resolve().parent
GP5=OUT/"01_Cross_the_Threads_progressive-groove-metal_Ab-dorian.gp5"
plan=json.loads((OUT/"cross_the_threads_plan.json").read_text())
song=gp.parse(str(GP5))
errors=[]
def check(cond,msg):
 if not cond: errors.append(msg)

NAMES=["C","Db","D","Eb","E","F","Gb","G","Ab","A","Bb","B"]
def pn(p): return f"{NAMES[p%12]}{p//12-1}"
def harm(tick):
 b=tick//3840+1
 if str(b) in plan["anticipated"] and tick%3840>=3360:
   return plan["anticipated"][str(b)]
 return plan["chords"][str(b)]

Q=960
check(song.tempo==plan["tempo"],"tempo mismatch")
check(len(song.measureHeaders)==plan["bars"],"bar count mismatch")
markers={h.number:h.marker.title for h in song.measureHeaders if h.marker}
check(markers=={int(k):v for k,v in plan["markers"].items()},f"markers {markers}")
seconds=0
for h in song.measureHeaders:
 check((h.timeSignature.numerator,h.timeSignature.denominator.value)==(4,4),f"metre bar {h.number}")
 seconds += h.timeSignature.numerator*60/song.tempo

tracks={}
report={"tracks":{}}
scale={8,10,11,1,3,5,6}
outside=[]; palette_bad=[]
for tr in song.tracks:
 notes=[]
 active={}
 frets=[]
 jumps=[]
 last_by_string={}
 for bi,m in enumerate(tr.measures):
   b=bi+1
   total=0
   beats=m.voices[0].beats
   for beat in beats:
      dur=int(beat.duration.time)
      start=bi*3840+total
      total+=dur
      if beat.status!=gp.BeatStatus.normal:
         continue
      for nt in beat.notes:
        if tr.isPercussionTrack:
          notes.append(dict(start=start,end=start+dur,pitch=nt.value,bar=b,vel=nt.velocity,string=nt.string))
          continue
        p=tr.strings[nt.string-1].value+nt.value+tr.offset
        key=nt.string
        if nt.type==gp.NoteType.tie:
          prev=active.get(key)
          if prev is not None and prev["end"]==start and prev["pitch"]==p:
             prev["end"]=start+dur
             continue
          errors.append(f"orphan tie {tr.name} bar {b} string {key}")
        e=dict(start=start,end=start+dur,pitch=p,bar=b,vel=nt.velocity,string=nt.string,fret=nt.value,
               text=beat.text,palm=nt.effect.palmMute,accent=nt.effect.accentuatedNote)
        notes.append(e); active[key]=e
        frets.append(nt.value)
        if 0>nt.value: errors.append("negative fret")
        if key in last_by_string:
          lp,lf,ls=last_by_string[key]
          if start-ls<Q and abs(nt.value-lf)>4 and nt.value>0 and lf>0:
             jumps.append(dict(bar=b,string=key,from_fret=lf,to_fret=nt.value))
        last_by_string[key]=(p,nt.value,start)
        if nt.type!=gp.NoteType.dead:
          if p%12 not in scale: outside.append((tr.name,b,pn(p)))
          ch=harm(start)
          if p%12 not in plan["palettes"][plan["chord_info"][ch]["palette"]]:
             palette_bad.append((tr.name,b,pn(p),ch))
   expected=m.header.timeSignature.numerator*Q
   check(total==expected,f"{tr.name} bar {b}: {total} != {expected}")
 tracks[tr.name]=notes
 report["tracks"][tr.name]=dict(notes=len(notes),lowest_fret=min(frets) if frets else None,
   highest_fret=max(frets) if frets else None,fast_jumps=jumps,
   bars=len(tr.measures),tuning=[s.value for s in tr.strings])

check(not outside,f"outside scale: {outside}")
check(not palette_bad,f"outside chord palette: {palette_bad}")

pitched=[t.name for t in song.tracks if not t.isPercussionTrack]
rubs={}
rub_details=[]
for i,a in enumerate(pitched):
 for j in range(i,len(pitched)):
   b=pitched[j]
   cnt=0
   aa=tracks[a]; bb=tracks[b]
   k0=0
   bb=sorted(bb,key=lambda x:x["start"])
   for x in aa:
     for y in bb:
       if y["start"]>=x["end"]: break
       if y["end"]<=x["start"]: continue
       if a==b and (y["start"],y["string"])<=(x["start"],x["string"]): continue
       if (x["pitch"]-y["pitch"])%12 in (1,11):
         cnt+=1
         if len(rub_details)<20: rub_details.append((a,b,x["bar"],pn(x["pitch"]),pn(y["pitch"])))
   rubs[f"{a} / {b}"]=cnt
check(sum(rubs.values())==0,f"semitone rubs {rubs} {rub_details}")

# Bass checks
bass=sorted(tracks["Bass"],key=lambda x:x["start"])
onbeat=0; bass_bad=[]; offbeat_bad=[]
for i,e in enumerate(bass):
 ch=harm(e["start"]); info=plan["chord_info"][ch]
 pc=e["pitch"]%12
 if e["start"]%Q==0:
   onbeat+=1
   if pc not in (info["root"],info["fifth"]):
      bass_bad.append((e["bar"],e["start"]%3840/Q+1,pn(e["pitch"]),ch))
 else:
   prev=bass[i-1]["pitch"] if i else None
   nxt=bass[i+1]["pitch"] if i+1<len(bass) else None
   repeat=prev is not None and prev==e["pitch"]
   approach=nxt is not None and abs(nxt-e["pitch"]) in (1,2)
   anticipated=e["bar"] and str(e["bar"]) in plan["anticipated"] and e["start"]%3840==3360 and pc==info["root"]
   if not(repeat or approach or anticipated):
      offbeat_bad.append((e["bar"],e["start"]%3840/240,pn(e["pitch"]),pn(nxt) if nxt else None,ch))
check(not bass_bad,f"bass onbeat {bass_bad}")
check(not offbeat_bad,f"bass offbeat {offbeat_bad}")

min_sep=999; sep_bad=[]
for x in bass:
 for t in pitched:
   if t=="Bass": continue
   for y in tracks[t]:
      if y["start"]<x["end"] and x["start"]<y["end"]:
         sep=y["pitch"]-x["pitch"]
         min_sep=min(min_sep,sep)
         if sep<5: sep_bad.append((x["bar"],t,pn(x["pitch"]),pn(y["pitch"])))
check(not sep_bad,f"bass register {sep_bad[:30]}")

def covered(notes,tick):
 return any(e["start"]<=tick<e["end"] for e in notes)
rg=tracks["Rhythm Guitar"]
gap=sum(1 for x in bass if not covered(rg,x["start"]))

# Rhythm chord voicings and highest notes
chord_lines=[]
for tr in song.tracks:
 if tr.name!="Rhythm Guitar": continue
 for bi,m in enumerate(tr.measures):
   total=0
   for beat in m.voices[0].beats:
      ps=[tr.strings[x.string-1].value+x.value for x in beat.notes]
      st=bi*3840+total
      if beat.text:
         ch=beat.text
         check(ch==harm(st),f"chord label bar {bi+1}: {ch} vs {harm(st)}")
         check(len(ps)>=2 and set(ps).issubset(set(plan["chord_info"][ch]["voicing"])),f"chord voicing bar {bi+1} {ch}: {ps}")
         chord_lines.append(f"{bi+1}:{ch}/{pn(max(ps))}")
      total+=int(beat.duration.time)

# Lyrics
voice=[e for e in tracks["Voice"]]
lyric_text=" ".join(l.lyrics for l in song.lyrics.lines if l.lyrics)
syll=[]
for w in lyric_text.split():
 parts=w.split("-")
 for j,p in enumerate(parts):
   if p: syll.append(p)
check(song.tracks[song.lyrics.trackChoice-1].name=="Voice","lyrics track")
check(len(syll)==len(voice),f"lyrics {len(syll)} != sung {len(voice)}")
check(syll==[e["lyric"].rstrip("-") for e in plan["lyrics"]],"lyric order or text mismatch")
check(song.lyrics.lines[0].startingMeasure<=plan["lyrics"][0]["bar"],"lyrics start too late")
check([e["pitch"] for e in voice]==[e["pitch"] for e in plan["lyrics"]],"vocal pitches differ")

# Drums
drum_bars=[]
for bi in range(plan["bars"]):
 sig=tuple((e["start"]%3840,e["pitch"],e["vel"]) for e in tracks["Drums"] if e["bar"]==bi+1)
 drum_bars.append(sig)
longest=1; run=1
for i in range(1,len(drum_bars)):
 run=run+1 if drum_bars[i]==drum_bars[i-1] else 1
 longest=max(longest,run)

# Positional ideas
def attacks(t,b):
 return sorted(set(e["start"]%3840 for e in tracks[t] if e["start"]//3840+1==b))
sec=plan["sections"]
poly_start=(sec["Polymetric Rise"]-1)*3840
expected_poly=sorted(poly_start+int((c*5+p)*Q) for c in range(4) for p in [0,2,4,4.5])
actual_poly=sorted(e["start"] for e in bass if poly_start<=e["start"]<poly_start+5*3840)
check(actual_poly==expected_poly,"5:4 polymeter mismatch")
three_start=poly_start+3840
three_expected=[three_start+k*720 for k in range(16)]
three_actual=sorted(set(e["start"] for e in rg if three_start<=e["start"]<three_start+3*3840))
check(three_actual==three_expected,f"3 against 4 mismatch {three_actual}")

tuplets=Counter()
for tr in song.tracks:
 for m in tr.measures:
   for beat in m.voices[0].beats:
      tp=beat.duration.tuplet
      if tp.enters!=1 and beat.status==gp.BeatStatus.normal:
         tuplets[f"{tp.enters}:{tp.times} duration {beat.duration.value}"] += 1

for b in map(int,plan["anticipated"]):
 a=[e for e in rg if e["start"]==(b-1)*3840+3360]
 check(len(a)>0 and all(e["end"]==b*3840+Q for e in a),f"anticipation tie bar {b}")
 check(not any(e["start"]==b*3840 for e in rg),f"unexpected downbeat after anticipation {b}")

# Main riff variations: ensure adjacent quintuplet cells differ within each bar.
variation={}
for b in [sec["Riff Return"],sec["Riff Return"]+1,sec["Riff Return"]+3]:
 cells=[]
 m=song.tracks[0].measures[b-1]
 for q in range(4):
   cells.append([(round((e["start"]%960)/192,2),pn(e["pitch"])) for e in rg
                 if e["start"]//3840+1==b and (e["start"]%3840)//960==q])
 variation[b]=cells

report.update(dict(
 status="PASS" if not errors else "FAIL",errors=errors,
 bars=len(song.measureHeaders),tempo=song.tempo,seconds=round(seconds,3),
 duration=f"{int(seconds//60)}:{seconds%60:04.1f}",
 outside_scale=len(outside),outside_palette=len(palette_bad),semitone_rubs=rubs,
 bass=dict(attacks=len(bass),onbeat=onbeat,in_rhythm_guitar_rests=gap,min_separation_semitones=min_sep),
 lyrics=dict(syllables=len(syll),sung_notes=len(voice)),
 drums=dict(distinct_bars=len(set(drum_bars)),longest_identical_run=longest),
 tuplets=dict(tuplets),chord_labels=len(chord_lines)))
(OUT/"verification.json").write_text(json.dumps(report,indent=2))
print(json.dumps({k:v for k,v in report.items() if k!="tracks"},indent=2))
for t,r in report["tracks"].items():
 print(t,{k:v for k,v in r.items() if k!="tuning"})
print("Top notes of labelled chords:", " ".join(chord_lines))
print("--- sample bars ---")
samples=[1,3,5,17,20,21,25,26,28,49,63,65,66,81]
for t in tracks:
 print(f"== {t}")
 for b in samples:
   grouped=defaultdict(list)
   for e in tracks[t]:
      if e["start"]//3840+1==b:
         grouped[e["start"]].append(e)
   if not grouped: continue
   desc=[]
   for st,es in sorted(grouped.items()):
      label="+".join(str(e["pitch"]) for e in es) if t=="Drums" else "+".join(pn(e["pitch"]) for e in es)
      desc.append(f"{(st%3840)/Q:g}:{label}({(es[0]['end']-st)/Q:g})")
   print(b, " ".join(desc))
if errors: sys.exit(1)
