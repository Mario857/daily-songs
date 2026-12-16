"""Small theory helpers shared by the song build scripts."""
NAMES_SHARP = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
NAMES_FLAT = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab', 'A', 'Bb', 'B']

def pc_of(name):
    name = name.strip()
    for tbl in (NAMES_SHARP, NAMES_FLAT):
        if name in tbl:
            return tbl.index(name)
    raise ValueError(name)

def midi(name, octave):
    return pc_of(name) + 12 * (octave + 1)

# chord formulas (semitones above root) and labels
FORMULA = {
    '': [0, 4, 7], 'm': [0, 3, 7], '5': [0, 7], 'sus2': [0, 2, 7], 'sus4': [0, 5, 7],
    '7': [0, 4, 7, 10], 'maj7': [0, 4, 7, 11], 'm7': [0, 3, 7, 10], 'add9': [0, 4, 7, 14],
    'madd9': [0, 3, 7, 14], '6': [0, 4, 7, 9], 'm6': [0, 3, 7, 9], '9': [0, 4, 7, 10, 14],
    'm9': [0, 3, 7, 10, 14], 'dim': [0, 3, 6], 'aug': [0, 4, 8], '7sus4': [0, 5, 7, 10],
    'maj9': [0, 4, 7, 11, 14], 'm11': [0, 3, 7, 10, 14, 17], 'm7b5': [0, 3, 6, 10], '6add9': [0, 4, 7, 9, 14],
    '7#9': [0, 4, 7, 10, 15], 'sus2add6': [0, 2, 7, 9], 'add9no3': [0, 7, 14], '13': [0, 4, 10, 14, 21],
}

def parse_chord(sym):
    """'Am7' -> (root_pc, 'm7'); 'F#m' ; 'Bb'."""
    sym = sym.strip()
    i = 2 if len(sym) > 1 and sym[1] in '#b' else 1
    root = pc_of(sym[:i])
    qual = sym[i:]
    if qual not in FORMULA:
        raise ValueError(sym)
    return root, qual

def chord_pcs(sym):
    r, q = parse_chord(sym)
    return [(r + x) % 12 for x in FORMULA[q]]

def chord_root_fifth(sym):
    r, q = parse_chord(sym)
    f = FORMULA[q]
    fifth = (r + (6 if 6 in f and 7 not in f else (8 if 8 in f and 7 not in f else 7))) % 12
    return r, fifth
