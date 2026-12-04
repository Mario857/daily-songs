"""Print bars of a parsed gp5 on a quintuplet grid (20 columns per quarter? no: 5 columns per quarter beat = 20 per bar)
plus the notated durations with tuplet markers. Usage: dump_quint_s06.py file.gp5 b0 b1 [track_index...]"""
import sys
import guitarpro as gp
PC = 'C C# D Eb E F F# G Ab A Bb B'.split()
DR = {36: 'K', 35: 'K', 38: 'S', 37: 'X', 42: 'h', 46: 'H', 49: 'C', 51: 'R', 48: 't', 45: 'T', 41: 'F', 43: 'T'}
path, b0, b1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
only = [int(x) for x in sys.argv[4:]]
song = gp.parse(path)
for b in range(b0, b1 + 1):
    h = song.measureHeaders[b - 1]
    print(f'--- bar {b} {h.timeSignature.numerator}/{h.timeSignature.denominator.value} {h.marker.title if h.marker else ""}')
    for ti, tr in enumerate(song.tracks):
        if only and ti not in only: continue
        m = tr.measures[b - 1]
        cols = ['.'] * 20      # 20 quintuplet-16th slots per bar
        durs = []
        t = 0
        for beat in m.voices[0].beats:
            d = beat.duration
            q = 'q' if d.tuplet.enters == 5 else ''
            nm = {3840: '1', 1920: '2', 960: '4', 480: '8', 240: '16', 768: '4', 384: '8', 576: '8.', 192: '16', 1536: '2', 96: '32'}
            durs.append(f"{nm.get(d.time, d.time)}{'.' if d.isDotted and not q else ''}{q}{'(r)' if beat.status == gp.BeatStatus.rest else ''}")
            if beat.notes and abs(t % 192) < 1e-6:
                ci = int(round(t / 192))
                labs = []
                for n in beat.notes:
                    if n.type == gp.NoteType.tie:
                        labs.append('~')
                    elif tr.isPercussionTrack:
                        labs.append(DR.get(n.value, str(n.value)))
                    else:
                        midi = tr.strings[n.string - 1].value + n.value
                        labs.append(PC[midi % 12] + ('x' if n.type == gp.NoteType.dead else ''))
                if ci < 20:
                    cols[ci] = '/'.join(labs) if cols[ci] == '.' else cols[ci]
            elif beat.notes:
                ci = t / 192
                cols_extra = f'[off-grid {ci:.2f}]'
                durs.append(cols_extra)
            t += d.time
        if all(c == '.' for c in cols):
            continue
        grouped = ' | '.join(' '.join(f'{c:4s}' for c in cols[i:i + 5]) for i in range(0, 20, 5))
        print(f'  {tr.name[:16]:16s} {grouped}')
        print(f'  {"":16s} durs: {" ".join(durs)}')
