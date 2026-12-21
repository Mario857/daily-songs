"""2026-12-13 extra read-back check: no beat holds two notes on the same string (would corrupt / mis-read a GP5)."""
import sys, guitarpro as gp
song = gp.parse(sys.argv[1]); bad = []
for tr in song.tracks:
    for mi, m in enumerate(tr.measures):
        for v in m.voices:
            for b in v.beats:
                ss = [n.string for n in b.notes]
                if len(ss) != len(set(ss)): bad.append((tr.name, mi + 1))
print('same-string collisions:', bad[:10] if bad else 0)
