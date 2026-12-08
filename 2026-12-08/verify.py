"""Read back a .gp5 and check it (skill: 'Check before sending').
Usage: python verify.py file.gp5 config.json"""
import sys, json, bisect
import guitarpro as gp

PC = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']

def ticks_per_slot_num():
    return 240

def collect(song):
    """Return per-track list of notes: dict(track, bar, start(slots, float), end, midi, drum, dead, string, fret)"""
    headers = song.measureHeaders
    bar_slots = [round((h.start - 960) / 240) for h in headers]
    bar_len = []
    for i, h in enumerate(headers):
        nxt = headers[i + 1].start if i + 1 < len(headers) else None
        ts = h.timeSignature
        q = ts.numerator * 4 / ts.denominator.value
        bar_len.append(round(q * 4))
    out = {}
    for ti, tr in enumerate(song.tracks):
        notes = []
        for bi, m in enumerate(tr.measures):
            for v in m.voices:
                t = 0
                for b in v.beats:
                    d = b.duration.time
                    s0 = t / 240.0
                    for n in b.notes:
                        st = tr.strings[n.string - 1].value
                        if n.type == gp.NoteType.tie:
                            # extend previous note on same string
                            for prev in reversed(notes):
                                if prev['string'] == n.string and abs(prev['end'] - (bar_slots[bi] + s0)) < 1e-6:
                                    prev['end'] = bar_slots[bi] + s0 + d / 240.0
                                    break
                            continue
                        midi = (n.realValue + (tr.offset or 0)) if not tr.isPercussionTrack else n.value   # + capo (track.offset)
                        notes.append(dict(track=ti, bar=bi + 1, start=bar_slots[bi] + s0,
                                          end=bar_slots[bi] + s0 + d / 240.0, midi=midi,
                                          drum=tr.isPercussionTrack, dead=n.type == gp.NoteType.dead,
                                          string=n.string, fret=n.value, status=b.status))
                    t += d
        out[ti] = notes
    return out, bar_slots, bar_len

def main(path, cfgpath):
    cfg = json.load(open(cfgpath))
    song = gp.parse(path)
    print(f'== {path}: "{song.title}" tempo {song.tempo}')
    notes, bar_slots, bar_len = collect(song)
    problems = []
    headers = song.measureHeaders
    nbars = len(headers)
    total_slots = bar_slots[-1] + bar_len[-1]
    secs = total_slots * 15.0 / song.tempo
    ts_list = [f'{h.timeSignature.numerator}/{h.timeSignature.denominator.value}' for h in headers]
    print(f'bars: {nbars}; total sixteenth slots: {total_slots}; duration {int(secs // 60)}:{secs % 60:04.1f}')
    # metre sequence summary
    seq = []
    for t in ts_list:
        if seq and seq[-1][0] == t: seq[-1][1] += 1
        else: seq.append([t, 1])
    print('metres:', ', '.join(f'{t} x{n}' for t, n in seq))
    # markers
    marks = [(i + 1, h.marker.title) for i, h in enumerate(headers) if h.marker and h.marker.title]
    print('markers:', '; '.join(f'{b}:{m}' for b, m in marks))

    # 1. bar sums
    bad = 0
    for ti, tr in enumerate(song.tracks):
        for bi, m in enumerate(tr.measures):
            ts = headers[bi].timeSignature
            want = round(ts.numerator * 4 / ts.denominator.value * 960)
            for v in m.voices[:1]:
                if not v.beats: continue
                tot = 0
                for b in v.beats:
                    d = b.duration.time
                    tot += d
                if abs(tot - want) > 1e-6:
                    bad += 1
                    problems.append(f'track {tr.name} bar {bi + 1}: sums {tot} vs {want}')
    print(f'bar-sum check: {"OK" if bad == 0 else str(bad) + " BAD"} ({nbars} bars x {len(song.tracks)} tracks)')

    # tracks
    names = [t.name for t in song.tracks]
    print('tracks:', ', '.join(f'{i + 1}:{n} (prog {t.channel.instrument}{", drums" if t.isPercussionTrack else ""})'
                               for i, (n, t) in enumerate(zip(names, song.tracks))))

    def bar_of(slot):
        return bisect.bisect_right(bar_slots, slot)

    # 2. scale check
    scale = set(cfg['scale'])
    chords = cfg.get('chords', [])  # list of [start_bar, end_bar, name, root_pc, fifth_pc, tones]
    def chord_at(slot):
        b = bar_of(slot)
        for c in chords:
            if c[0] <= b <= c[1]:
                # optional sub-bar split
                if len(c) > 6 and c[6] is not None:
                    pass
                return c
        return None
    off = []
    for ti, ns in notes.items():
        if song.tracks[ti].isPercussionTrack: continue
        for n in ns:
            if n['dead']: continue
            if n['midi'] % 12 not in scale:
                tag = 'intended' if any(o[0] == ti and o[1] <= n['bar'] <= o[2] and o[3] == n['midi'] % 12 for o in cfg.get('intended_outside', [])) else 'OUT'
                off.append((ti, n['bar'], PC[n['midi'] % 12], tag))
    if off:
        from collections import Counter
        c = Counter((names[t], b, p, tag) for t, b, p, tag in off)
        print('notes outside scale:', dict(c))
    else:
        print('scale check: all pitched notes in', [PC[x] for x in cfg['scale']])

    # 3. half-step rubs between pitched tracks
    from collections import Counter
    rubs = Counter(); rub_bars = {}
    pitched = [ti for ti in notes if not song.tracks[ti].isPercussionTrack]
    for a in range(len(pitched)):
        for b_ in range(a + 1, len(pitched)):
            ta, tb = pitched[a], pitched[b_]
            for x in notes[ta]:
                if x['dead']: continue
                for y in notes[tb]:
                    if y['dead']: continue
                    if y['start'] >= x['end']: continue
                    if y['end'] <= x['start']: continue
                    d = abs(x['midi'] - y['midi']) % 12
                    if d in (1, 11):
                        key = (names[ta], names[tb])
                        rubs[key] += 1
                        rub_bars.setdefault(key, set()).add(x['bar'])
    if rubs:
        for k, v in rubs.items():
            print(f'half-step overlaps {k}: {v}  bars {sorted(rub_bars[k])}')
    else:
        print('half-step check: none between pitched tracks')

    # 4. fret ranges / jumps
    for ti, ns in notes.items():
        if song.tracks[ti].isPercussionTrack: continue
        fr = [n['fret'] for n in ns if not n['dead']]
        if not fr: continue
        # jumps on same string between consecutive notes
        srt = sorted(ns, key=lambda n: n['start'])
        big = 0
        for i in range(1, len(srt)):
            if srt[i]['string'] == srt[i - 1]['string'] and abs(srt[i]['fret'] - srt[i - 1]['fret']) > 7 \
               and srt[i]['start'] - srt[i - 1]['start'] <= 2:
                big += 1
        print(f'frets {names[ti]}: {min(fr)}-{max(fr)}; fast same-string jumps >7 frets: {big}')

    # 6. bass check
    if cfg.get('bass_track') is not None:
        bt = cfg['bass_track'] - 1
        bn = sorted([n for n in notes[bt] if not n['dead']], key=lambda n: n['start'])
        onbeat_bad = []; appr_bad = []; appr_ok = 0
        chordmap = cfg['bar_chords']  # list per bar: [[slot_in_bar, root_pc, fifth_pc, [chord tone pcs]], ...]
        def chord_for(slot):
            b = bar_of(slot) - 1
            o = slot - bar_slots[b]
            cur = chordmap[b][0]
            for c in chordmap[b]:
                if c[0] <= o + 1e-6: cur = c
            return cur
        low_viol = 0
        for i, n in enumerate(bn):
            b = bar_of(n['start']) - 1
            o = n['start'] - bar_slots[b]
            c = chord_for(n['start'])
            onbeat = abs(o % 4) < 1e-6
            pc = n['midi'] % 12
            if onbeat:
                if pc not in (c[1], c[2]):
                    onbeat_bad.append((n['bar'], PC[pc], c))
            else:
                if pc in (c[1], c[2]):
                    continue
                nxt = bn[i + 1] if i + 1 < len(bn) else None
                if nxt is not None and abs(nxt['midi'] - n['midi']) % 12 in (1, 2) and nxt['start'] - n['start'] <= 2.01:
                    appr_ok += 1
                else:
                    appr_bad.append((n['bar'], PC[pc]))
        # bass below lowest chord note
        gts = [t - 1 for t in cfg.get('chord_tracks', [])]
        for n in bn:
            lows = []
            for gt in gts:
                for y in notes[gt]:
                    if y['dead']: continue
                    if y['start'] < n['end'] and y['end'] > n['start']:
                        lows.append(y['midi'])
            if lows and min(lows) - n['midi'] < 5:
                low_viol += 1
        print(f'bass ({names[bt]}): on-beat notes not root/5th: {len(onbeat_bad)} {onbeat_bad[:8]}; '
              f'approach notes ok: {appr_ok}; off-beat non-chord not approach: {len(appr_bad)} {appr_bad[:8]}; '
              f'bass within a fourth of lowest chord note: {low_viol}')

    # 7. drum variety
    if cfg.get('drum_track') is not None:
        dt = cfg['drum_track'] - 1
        pats = {}
        for bi in range(nbars):
            key = tuple(sorted((round(n['start'] - bar_slots[bi], 3), n['midi']) for n in notes[dt]
                               if n['bar'] == bi + 1))
            pats.setdefault(key, []).append(bi + 1)
        runs = 1; longest = 1
        keys = []
        for bi in range(nbars):
            key = tuple(sorted((round(n['start'] - bar_slots[bi], 3), n['midi']) for n in notes[dt]
                               if n['bar'] == bi + 1))
            keys.append(key)
        for i in range(1, nbars):
            runs = runs + 1 if keys[i] == keys[i - 1] else 1
            longest = max(longest, runs)
        print(f'drums: {len(pats)} distinct drum bars out of {nbars}; longest run of identical drum bars: {longest}')

    # 8. chord-top line
    if cfg.get('chord_top_track') is not None:
        ct = cfg['chord_top_track'] - 1
        seq = {}
        for n in notes[ct]:
            if n['dead']: continue
            seq.setdefault(round(n['start'], 3), []).append(n['midi'])
        tops = []
        for s in sorted(seq):
            tops.append((bar_of(s), PC[max(seq[s]) % 12]))
        # compress: per bar unique tops in order
        perbar = {}
        for b, p in tops:
            if b not in perbar or perbar[b][-1] != p:
                perbar.setdefault(b, []).append(p)
        print('chord tops per bar:', ' '.join(f'{b}:{"-".join(v)}' for b, v in sorted(perbar.items())))

    if problems:
        print('PROBLEMS:'); [print('  ', p) for p in problems]

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])

# ================= extended analysis =================
def sounding_segments(notes_list):
    segs = sorted([(n['start'], n['end'], n['midi']) for n in notes_list if not n['dead']])
    return segs

def sounding_at(segs, t, eps=1e-6):
    return [m for s, e, m in segs if s <= t + eps and e > t + eps]

def extended(path, cfgpath):
    from collections import Counter, defaultdict
    cfg = json.load(open(cfgpath))
    song = gp.parse(path)
    notes, bar_slots, bar_len = collect(song)
    names = [t.name for t in song.tracks]
    nb = len(bar_slots)
    def bar_of(slot):
        return bisect.bisect_right(bar_slots, slot + 1e-6)
    pitched = [ti for ti in notes if not song.tracks[ti].isPercussionTrack]
    segs = {ti: sounding_segments(notes[ti]) for ti in pitched}
    doubling = set(tuple(sorted(x)) for x in cfg.get('doubling_pairs', []))
    voice_like = set(cfg.get('voice_tracks', []))  # 1-based track numbers for voice + its doublers

    # ---- half-step rubs, split into low-register (one note below midi 52) vs upper ----
    res = defaultdict(lambda: {'compound': Counter(), 'close': Counter()})
    for a in range(len(pitched)):
        for b_ in range(a + 1, len(pitched)):
            ta, tb = pitched[a], pitched[b_]
            if tuple(sorted((ta + 1, tb + 1))) in doubling:
                continue
            key = (names[ta], names[tb])
            seen = set()
            for x in notes[ta]:
                if x['dead']: continue
                for y in notes[tb]:
                    if y['dead']: continue
                    if y['start'] >= x['end'] - 1e-6 or y['end'] <= x['start'] + 1e-6: continue
                    d = (x['midi'] - y['midi']) % 12
                    if d in (1, 11):
                        t0 = max(x['start'], y['start'])
                        sig = (round(t0, 3), x['midi'], y['midi'])
                        if sig in seen: continue
                        seen.add(sig)
                        # compound: pitch-class semitone (b9 / b2 colour) far apart in register
                        reg = 'compound' if abs(x['midi'] - y['midi']) >= 12 else 'close'
                        pair = tuple(sorted([PC[x['midi'] % 12] + str(x['midi'] // 12 - 1), PC[y['midi'] % 12] + str(y['midi'] // 12 - 1)]))
                        res[key][reg][(bar_of(t0), pair)] += 1
    print('--- half-step overlaps (doubling pairs excluded):')
    for key, d in res.items():
        for reg in ('compound', 'close'):
            if d[reg]:
                bars_ = sorted(set(b for b, p in d[reg]))
                pcs = Counter(p for b, p in d[reg] for _ in range(d[reg][(b, p)]))
                print(f'  {key} [{reg}]: {sum(d[reg].values())}  bars {bars_}  pairs {dict(pcs)}')

    # ---- chord-tone check using sounding harmony (lowest notes of chord tracks) ----
    chord_tracks = [t - 1 for t in cfg.get('chord_tracks', [])]
    harm = []
    for ct in chord_tracks:
        harm += segs.get(ct, [])
    bass_t = cfg.get('bass_track')
    if bass_t:
        bt = bass_t - 1
        bn = sorted([n for n in notes[bt] if not n['dead']], key=lambda n: n['start'])
        scale = set(cfg['scale'])
        stats = Counter(); bad_on = []; appr = []
        for i, n in enumerate(bn):
            h = sounding_at(harm, n['start'])
            b = bar_of(n['start'])
            o = n['start'] - bar_slots[b - 1]
            onbeat = abs(o % 4) < 1e-6
            if cfg.get('compound'):
                onbeat = abs(o % 6) < 1e-6
            if cfg.get('bar_chords'):
                cm = cfg['bar_chords'][b - 1]
                cur = cm[0]
                for c_ in cm:
                    if c_[0] <= o + 1e-6: cur = c_
                ok_pcs = {cur[1], cur[2]}
            elif h:
                root = min(h) % 12
                fifth = None
                pcs = set(m % 12 for m in h)
                for cand in pcs:
                    if (cand - root) % 12 == 7: fifth = cand
                ok_pcs = {root} | ({fifth} if fifth is not None else set())
            else:
                ok_pcs = None
            pc = n['midi'] % 12
            if ok_pcs is None and not cfg.get('bar_chords'):
                stats['no_harmony_sounding'] += 1
                continue
            if pc in ok_pcs:
                stats['root_or_5th' + ('_onbeat' if onbeat else '_offbeat')] += 1
                continue
            nxt = None
            for m in bn[i + 1:]:
                if m['start'] > n['start'] + 1e-6:
                    nxt = m; break
            if nxt is not None and (nxt['start'] - n['start']) <= 2.01 and abs(nxt['midi'] - n['midi']) in (1, 2) \
               and (nxt['midi'] % 12) != pc:
                # is next note a root/5th?
                h2 = sounding_at(harm, nxt['start'])
                if h2:
                    r2 = min(h2) % 12
                    stats['approach_note'] += 1
                    appr.append((b, PC[pc], PC[nxt['midi'] % 12]))
                    continue
            if pc in scale:
                stats['other_scale_tone'] += 1
            else:
                stats['outside_scale'] += 1
            if onbeat:
                bad_on.append((b, PC[pc], sorted(PC[p] for p in ok_pcs)))
        print('--- bass vs sounding harmony:', dict(stats))
        if bad_on:
            print('    on-beat bass notes that are neither root nor 5th:', bad_on[:20], '...' if len(bad_on) > 20 else '')
        if appr:
            print('    approach notes (bar, note -> next):', appr[:20])

    # ---- lyrics ----
    lyr = song.lyrics
    lyrs = lyr if isinstance(lyr, list) else [lyr]
    for l in lyrs:
        if l.trackChoice:
            ti = l.trackChoice - 1
            txt = ' '.join(x.lyrics for x in l.lines)
            if not txt.strip(): continue
            import re as _re
            syl = [s for s in _re.split(r'[\s\-]+', txt.replace(',', ' ')) if s.strip()]
            n_notes = len([n for n in notes[ti]])
            print(f'--- lyrics on track {ti + 1} {names[ti]}: syllables {len(syl)}, sung notes {n_notes}, '
                  f'{"MATCH" if len(syl) == n_notes else "MISMATCH"}')

    # ---- fret / jumps detail ----
    for ti in pitched:
        srt = sorted([n for n in notes[ti] if not n['dead']], key=lambda n: n['start'])
        jumps = []
        for i in range(1, len(srt)):
            if srt[i]['string'] == srt[i - 1]['string'] and abs(srt[i]['fret'] - srt[i - 1]['fret']) > 7 \
               and srt[i]['start'] - srt[i - 1]['start'] <= 2:
                jumps.append((srt[i]['bar'], srt[i - 1]['fret'], srt[i]['fret']))
        hi = max((n['fret'] for n in srt), default=0)
        print(f'--- {names[ti]}: highest fret {hi}; fast same-string jumps >7 frets: {len(jumps)} {jumps[:6]}')

if __name__ == '__main__' and len(sys.argv) > 3 and sys.argv[3] == 'ext':
    extended(sys.argv[1], sys.argv[2])
