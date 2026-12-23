"""2026-12-23 custom read-back checks (pyguitarpro): adds a 'custom' block to <song>_verify.json.
Usage: python3 check23.py song.gp5"""
import sys, json, re
from collections import Counter
import guitarpro as gp
from verify import collect
TOMS = {41, 43, 45, 47, 48, 50}

def main(path):
    cfg = json.load(open(path.replace('.gp5', '_cfg.json')))
    song = gp.parse(path); notes, bar_slots, bar_len = collect(song)
    H = song.measureHeaders; nb = len(H); names = [t.name for t in song.tracks]
    C = {}
    bad = []
    for tr in song.tracks:
        for bi, m in enumerate(tr.measures):
            ts = H[bi].timeSignature; want = round(ts.numerator * 4 / ts.denominator.value * 960)
            for vi, v in enumerate(m.voices):
                if v.beats and sum(b.duration.time for b in v.beats) != want: bad.append(f'{tr.name} bar {bi+1} v{vi+1}')
    C['bar_sum_errors'] = len(bad)
    total = bar_slots[-1] + bar_len[-1]; secs = total * 15.0 / song.tempo
    C['bars'] = nb; C['duration'] = '%d:%04.1f' % (secs // 60, secs % 60); C['duration_ok'] = 170 <= secs <= 195
    ms = Counter(f'{h.timeSignature.numerator}/{h.timeSignature.denominator.value}' for h in H); C['metre_counts'] = dict(ms)
    coll = 0
    for tr in song.tracks:
        for m in tr.measures:
            for v in m.voices:
                for b in v.beats:
                    ss = [n.string for n in b.notes]
                    if len(ss) != len(set(ss)): coll += 1
    C['same_string_collisions'] = coll
    pitched = [i for i, t in enumerate(song.tracks) if not t.isPercussionTrack]
    C['outside_scale_notes'] = sum(1 for ti in pitched for n in notes[ti] if not n['dead'] and n['midi'] % 12 not in cfg['scale'])
    lyr = song.lyrics; C['lyrics'] = None
    for l in (lyr if isinstance(lyr, list) else [lyr]):
        if l and l.trackChoice:
            txt = ' '.join(x.lyrics for x in l.lines if x.lyrics)
            if txt.strip():
                syl = [s for s in re.split(r'[\s\-]+', txt) if s.strip()]
                sung = len([n for n in notes[l.trackChoice - 1] if not n['dead']])
                C['lyrics'] = dict(syllables=len(syl), sung_notes=sung, match=len(syl) == sung)
    fr = {}
    for ti in pitched:
        prev = None; jumps = stretch = 0; mx = 0; mn = 99
        for m in song.tracks[ti].measures:
            for b in m.voices[0].beats:
                f = [n.value for n in b.notes if n.type == gp.NoteType.normal and n.value > 0]
                if not f: continue
                mx = max(mx, max(f)); mn = min(mn, min(f))
                if max(f) - min(f) > 4: stretch += 1
                if prev is not None and abs(min(f) - prev) > 4: jumps += 1
                prev = min(f)
        fr[names[ti]] = dict(fretted_min=mn, fretted_max=mx, jumps_gt4=jumps, stretches_gt4=stretch)
    C['frets'] = fr
    rub = Counter()
    for a in range(len(pitched)):
        for b_ in range(a + 1, len(pitched)):
            A = [x for x in notes[pitched[a]] if not x['dead']]; B = [y for y in notes[pitched[b_]] if not y['dead']]
            for x in A:
                for y in B:
                    if y['start'] < x['end'] - 1e-6 and y['end'] > x['start'] + 1e-6:
                        d = abs(x['midi'] - y['midi'])
                        if d % 12 == 1: rub['semitone_close' if d == 1 else 'semitone_compound'] += 1
                        if d % 12 == 11: rub['maj7_close' if d == 11 else 'maj7_compound'] += 1
    C['rubs'] = {k: rub.get(k, 0) for k in ('semitone_close', 'semitone_compound', 'maj7_close', 'maj7_compound')}
    bt = cfg['bass_track'] - 1; viol = 0
    for n in notes[bt]:
        if n['dead']: continue
        for ti in pitched:
            if ti == bt: continue
            if any(not y['dead'] and y['start'] < n['end'] - 1e-6 and y['end'] > n['start'] + 1e-6 and y['midi'] - n['midi'] < 5 for y in notes[ti]):
                viol += 1; break
    C['bass_within_4th_violations'] = viol
    dt = cfg['drum_track'] - 1; keys = []; fills = []; vel = []
    for bi, m in enumerate(song.tracks[dt].measures):
        k = []; vs = []
        t = 0
        for b in m.voices[0].beats:
            for n in b.notes: k.append((t, n.value)); vs.append(n.velocity)
            t += b.duration.time
        keys.append(tuple(sorted(k))); vel.append(sum(vs) / len(vs) if vs else 0)
        if any(g in TOMS for _, g in k): fills.append(tuple(sorted(x for x in k if x[1] in TOMS)))
    run = longest = 1
    for i in range(1, nb):
        run = run + 1 if keys[i] == keys[i - 1] else 1; longest = max(longest, run)
    secv = {}; cur = None
    for i, h in enumerate(H):
        if h.marker and h.marker.title: cur = h.marker.title.split(':')[0]; secv.setdefault(cur, [])
        secv[cur].append(vel[i])
    C['drums'] = dict(distinct_bars=len(set(keys)), longest_identical_run=longest, fill_bars=len(fills),
                      distinct_fills=len(set(fills)), section_avg_velocity={k: round(sum(v) / len(v)) for k, v in secv.items()})
    errs = C['bar_sum_errors'] + coll + C['outside_scale_notes'] + sum(C['rubs'].values()) + viol \
        + sum(v['jumps_gt4'] + v['stretches_gt4'] for v in fr.values()) + (0 if C['duration_ok'] else 1) \
        + (0 if (C['lyrics'] is None or C['lyrics']['match']) else 1) + (0 if longest <= 2 else 1)
    C['total_errors'] = errs; C['PASS'] = errs == 0
    vp = path.replace('.gp5', '_verify.json'); R = json.load(open(vp)); R['custom'] = C
    R['PASS'] = R['PASS'] and C['PASS']; json.dump(R, open(vp, 'w'), indent=1)
    print(json.dumps(C, indent=1))

if __name__ == '__main__':
    main(sys.argv[1])
