"""print the top-string (string 1) chord-melody pitch per bar for one track (capo/offset aware)."""
import sys, guitarpro as gp
from verify import PC
song = gp.parse(sys.argv[1]); tr = song.tracks[int(sys.argv[2]) - 1]
out = []
for mi, m in enumerate(tr.measures):
    tops = []
    for b in m.voices[0].beats:
        for n in b.notes:
            if n.string == 1 and n.type == gp.NoteType.normal:
                p = tr.strings[0].value + n.value + tr.offset
                nm = PC[p % 12] + str(p // 12 - 1)
                if not tops or tops[-1] != nm: tops.append(nm)
    out.append(f'{mi + 1}:' + '/'.join(tops) if tops else f'{mi + 1}:-')
print(' '.join(out))
