"""Read-back verification for the 2026-12-05 songs (skill: 'Check before sending').
Usage: python3 verify_day.py song.gp5   (reads song_cfg.json, writes song_verify.json)"""
import sys, json, bisect, re
from collections import Counter, defaultdict
import guitarpro as gp
from verify import collect, PC

def main(path):
    cfg = json.load(open(path.replace('.gp5', '_cfg.json')))
    song = gp.parse(path)
    notes, bar_slots, bar_len = collect(song)
    H = song.measureHeaders; nb = len(H); names = [t.name for t in song.tracks]
    R = dict(file=path.split('/')[-1], title=song.title, tempo=song.tempo, bars=nb)
    total = bar_slots[-1] + bar_len[-1]
    secs = total * 15.0 / song.tempo
    R['seconds'] = round(secs, 1); R['length'] = '%d:%04.1f' % (secs // 60, secs % 60)
    R['length_ok'] = 170 <= secs <= 195
    seq = []
    for h in H:
        t = f'{h.timeSignature.numerator}/{h.timeSignature.denominator.value}'
        if seq and seq[-1][0] == t: seq[-1][1] += 1
        else: seq.append([t, 1])
    R['metres'] = ', '.join(f'{t} x{n}' for t, n in seq)
    R['markers'] = [f'{i + 1}:{h.marker.title}' for i, h in enumerate(H) if h.marker and h.marker.title]
    R['tracks'] = [f'{i + 1}:{t.name} (prog {t.channel.instrument}{", drums" if t.isPercussionTrack else ""})' for i, t in enumerate(song.tracks)]
    def bar_of(slot): return bisect.bisect_right(bar_slots, slot + 1e-6)
    # 1 bar sums (every voice that has beats)
    bad = []
    for ti, tr in enumerate(song.tracks):
        for bi, m in enumerate(tr.measures):
            ts = H[bi].timeSignature
            want = round(ts.numerator * 4 / ts.denominator.value * 960)
            for vi, v in enumerate(m.voices):
                if not v.beats: continue
                tot = sum(b.duration.time for b in v.beats)
                if tot != want: bad.append(f'{tr.name} bar {bi + 1} voice {vi + 1}: {tot} vs {want}')
    R['bar_sums_ok'] = not bad; R['bar_sum_errors'] = bad[:20]
    # 2 scale
    scale = set(cfg['scale']); intended = cfg.get('intended_outside', [])
    off = Counter()
    for ti, ns in notes.items():
        if song.tracks[ti].isPercussionTrack: continue
        for n in ns:
            if n['dead']: continue
            pc = n['midi'] % 12
            if pc not in scale:
                tag = 'intended' if any(o[0] == ti + 1 and o[1] <= n['bar'] <= o[2] and o[3] == pc for o in intended) else 'OUT'
                off[(names[ti], n['bar'], PC[pc], tag)] += 1
    R['in_key_ok'] = not any(k[3] == 'OUT' for k in off)
    R['outside_notes'] = [f'{k[0]} bar {k[1]} {k[2]} x{v} ({k[3]})' for k, v in sorted(off.items())][:30]
    # 3 lyrics
    lyr = song.lyrics; R['lyrics'] = None
    for l in (lyr if isinstance(lyr, list) else [lyr]):
        if l and l.trackChoice:
            txt = ' '.join(x.lyrics for x in l.lines if x.lyrics)
            if not txt.strip(): continue
            syl = [s for s in re.split(r'[\s\-]+', txt) if s.strip()]
            sung = len([n for n in notes[l.trackChoice - 1] if not n['dead']])
            R['lyrics'] = dict(track=l.trackChoice, syllables=len(syl), sung_notes=sung, match=len(syl) == sung)
    R['lyrics_ok'] = (R['lyrics'] is None and not cfg.get('vocal')) or bool(R['lyrics'] and R['lyrics']['match'])
    # 4 frets / jumps
    fr = {}; play_ok = True
    for ti, ns in notes.items():
        if song.tracks[ti].isPercussionTrack: continue
        ps = [n for n in ns if not n['dead']]
        if not ps: continue
        f = [n['fret'] for n in ps]
        srt = sorted(ps, key=lambda n: n['start'])
        j4 = j7 = 0
        for i in range(1, len(srt)):
            if srt[i]['string'] == srt[i - 1]['string'] and srt[i]['start'] - srt[i - 1]['start'] <= 2.01 \
               and srt[i]['fret'] > 0 and srt[i - 1]['fret'] > 0:        # moves to/from an open string need no shift
                d = abs(srt[i]['fret'] - srt[i - 1]['fret'])
                if d > 4: j4 += 1
                if d > 7: j7 += 1
        limit = 15 if 'Bass' in names[ti] else (20 if 'Voice' not in names[ti] else 24)
        fretted = 'Guitar' in names[ti] or 'Bass' in names[ti]
        ok = max(f) <= limit and (j7 == 0 or not fretted)
        play_ok &= ok
        fr[names[ti]] = dict(min=min(f), max=max(f), fast_jumps_gt4=j4, fast_jumps_gt7=j7, fretted=fretted, ok=ok)
    R['frets'] = fr; R['frets_ok'] = play_ok
    # 5 half-step rubs (close = within an octave; compound = octave+ apart), doubling pairs excluded
    pitched = [ti for ti in notes if not song.tracks[ti].isPercussionTrack]
    dbl = set(tuple(sorted(x)) for x in cfg.get('doubling_pairs', []))
    rubs = {}
    for a in range(len(pitched)):
        for b_ in range(a + 1, len(pitched)):
            ta, tb = pitched[a], pitched[b_]
            if tuple(sorted((ta + 1, tb + 1))) in dbl: continue
            close = Counter(); comp = Counter()
            B = sorted([y for y in notes[tb] if not y['dead']], key=lambda y: y['start'])
            bst = [y['start'] for y in B]
            for x in notes[ta]:
                if x['dead']: continue
                for y in B[:bisect.bisect_left(bst, x['end'] - 1e-6)]:
                    if y['end'] <= x['start'] + 1e-6: continue
                    if (x['midi'] - y['midi']) % 12 in (1, 11):
                        (close if abs(x['midi'] - y['midi']) < 12 else comp)[bar_of(max(x['start'], y['start']))] += 1
            if close or comp:
                rubs[f'{names[ta]} / {names[tb]}'] = dict(close=sum(close.values()), close_bars=sorted(close)[:20],
                                                          compound=sum(comp.values()), compound_bars=sorted(comp)[:20])
    R['half_step_rubs'] = rubs
    # 6 bass vs harmony + bass/guitar relationship
    if cfg.get('bass_track'):
        bt = cfg['bass_track'] - 1
        bn = sorted([n for n in notes[bt] if not n['dead']], key=lambda n: n['start'])
        bc = cfg['bar_chords']
        st = Counter(); bad_on = []
        for n in bn:
            b = bar_of(n['start']); o = n['start'] - bar_slots[b - 1]
            cur = bc[b - 1][0]
            for c in bc[b - 1]:
                if c[0] <= o + 1e-6: cur = c
            grid = cfg.get('beat_slots', 4)
            onb = abs(o % grid) < 1e-6
            pc = n['midi'] % 12
            if pc in (cur[1], cur[2]): st['root_or_5th'] += 1
            elif pc in cur[3]: st['other_chord_tone'] += 1
            else: st['passing/approach'] += 1
            if onb and pc not in (cur[1], cur[2]) and pc not in cur[3]: bad_on.append(n['bar'])
        R['bass_notes'] = dict(st); R['bass_onbeat_nonchord_bars'] = sorted(set(bad_on))[:30]
        # doubling of strong guitar attacks and fills in guitar rests
        gts = [t - 1 for t in cfg.get('rhythm_tracks', [])]
        gatt = defaultdict(int); gsound = []
        for gt in gts:
            for n in notes[gt]:
                if n['dead']: continue
                gsound.append((n['start'], n['end']))
        vel = {}
        for gt in gts:
            tr = song.tracks[gt]
            for bi, m in enumerate(tr.measures):
                t = 0
                for b in m.voices[0].beats:
                    real = [n for n in b.notes if n.type == gp.NoteType.normal]
                    if real:
                        s = bar_slots[bi] + t / 240.0
                        vel[round(s, 3)] = max(vel.get(round(s, 3), 0), max(n.velocity for n in real))
                    t += b.duration.time
        strong = [s for s, v in vel.items() if v >= cfg.get('strong_vel', 111)]
        bstarts = set(round(n['start'], 3) for n in bn)
        dbl_n = sum(1 for s in strong if s in bstarts)
        gs = sorted(gsound); gst = [g[0] for g in gs]
        def sounding(t):
            return any(g[0] <= t + 1e-6 and g[1] > t + 1e-6 for g in gs[max(0, bisect.bisect_right(gst, t) - 40):bisect.bisect_right(gst, t + 1e-6)])
        ingap = sum(1 for n in bn if not sounding(n['start']))
        R['bass_vs_guitar'] = dict(strong_guitar_attacks=len(strong), doubled_by_bass=dbl_n,
                                   bass_attacks=len(bn), bass_attacks_in_guitar_rests=ingap)
        # bass under chords
        low_v = 0
        for n in bn:
            for gt in gts:
                for y in notes[gt]:
                    if not y['dead'] and y['start'] < n['end'] - 1e-6 and y['end'] > n['start'] + 1e-6 and y['midi'] - n['midi'] < 5:
                        low_v += 1; break
        R['bass_within_fourth_of_guitar'] = low_v
    # 7 drums
    if cfg.get('drum_track'):
        dt = cfg['drum_track'] - 1
        keys = []
        for bi in range(nb):
            keys.append(tuple(sorted((round(n['start'] - bar_slots[bi], 3), n['midi']) for n in notes[dt] if n['bar'] == bi + 1)))
        run = longest = 1
        for i in range(1, nb):
            run = run + 1 if keys[i] == keys[i - 1] else 1; longest = max(longest, run)
        R['drums'] = dict(distinct_bars=len(set(keys)), longest_identical_run=longest)
    R['PASS'] = all(R[k] for k in ('bar_sums_ok', 'in_key_ok', 'lyrics_ok', 'frets_ok', 'length_ok'))
    json.dump(R, open(path.replace('.gp5', '_verify.json'), 'w'), indent=1)
    print(json.dumps(R, indent=1))

if __name__ == '__main__':
    main(sys.argv[1])
