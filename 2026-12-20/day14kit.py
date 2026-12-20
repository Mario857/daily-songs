"""2026-12-14 shared riff/bass/drum helpers on top of day09kit + mix06 (generalised from the 2026-12-13 Spillway build).
Riff language (one string per bar, groups separated by spaces, groups cover 4 beats):
  4 chars = one beat of straight 16ths; '5'+5 chars = one beat of 16th QUINTUPLETS (5:4); 'T'+3 chars = QUARTER-NOTE TRIPLETS over two beats (3:2);
  'H'+3 chars = HALF-NOTE TRIPLETS over the bar (3:4); 'E'+... see per-song shapes. Upper case = accented chord, lower case = palm-muted chug,
  'x' = dead scratch, '-' = hold, '.' = rest."""
import gpcore
from day09kit import N, BS, Drums
Q, S, QU, QT, HT, ET = 420, 105, 84, 280, 560, 140

class Riff:
    def __init__(self, tb, shapes, labels, nb, dead='f'):
        self.tb, self.SH, self.LABEL, self.nb, self.dead = tb, shapes, labels, nb, dead
        self.R, self.PL, self.VEL, self.RING = {}, {}, {}, set()
        self.QB, self.TB, self.EVB, self.EL = set(), set(), {}, []
    def play(self, bar, name, vel=(127, 95), ring=False):
        self.PL[bar] = name; self.VEL[bar] = vel
        if ring: self.RING.add(bar)
    def run(self):
        ev = []
        for bar in range(1, self.nb + 1):
            name = self.PL.get(bar)
            if not name: continue
            base = BS(bar); beat = 0
            for g in self.R[name].split(' '):
                b0 = base + beat * Q
                if g[0] == '5' and len(g) == 6:
                    self.QB.add(b0); cells = [(b0 + k * QU, QU, c, 'quint') for k, c in enumerate(g[1:])]; beat += 1
                elif g[0] == 'T' and len(g) == 4:
                    self.TB.update([b0, b0 + Q]); cells = [(b0 + k * QT, QT, c, 'trip') for k, c in enumerate(g[1:])]; beat += 2
                elif g[0] == 'H' and len(g) == 4:
                    self.TB.update([b0 + i * Q for i in range(4)]); cells = [(b0 + k * HT, HT, c, 'trip') for k, c in enumerate(g[1:])]; beat += 4
                else:
                    assert len(g) == 4, (name, g); cells = [(b0 + k * S, S, c, 'straight') for k, c in enumerate(g)]; beat += 1
                for p, ln, c, gr in cells:
                    if c == '.': continue
                    if c == '-':
                        if ev and ev[-1][0] + ev[-1][1] == p: ev[-1][1] += ln
                        continue
                    ev.append([p, ln, c, bar, gr])
            assert beat == 4, (name, beat)
        self.EL = ev
        for p, ln, c, bar, gr in ev:
            av, cv = self.VEL[bar]
            if c == 'x':
                self.tb.put(p, ln, [(s_, f, 'dead') for s_, f, _ in self.SH[self.dead]], 63, grid=gr); continue
            acc = c.isupper()
            e = self.tb.put(p, ln, self.SH[c], av if acc else cv, palm=not acc, accent=acc and av >= 127, ring=acc and bar in self.RING, grid=gr)
            if acc: e['text'] = self.LABEL[c]
            self.EVB.setdefault(bar, []).append((p, ln, c, gr))
        return ev

def derive_harmony(H, riff, CHORD, ROOT, FIFTH, start, nb):
    """H[bar] = [(slot, chord)] from the riff events (accents change the chord; chugs only if the root is not root/5th of the chord)"""
    cur = start
    for bar in range(1, nb + 1):
        if bar in H: cur = H[bar][-1][1]; continue
        row = [(0, cur)]
        for p, ln, c, gr in riff.EVB.get(bar, []):
            if c == 'x': continue
            ch = CHORD[c]
            if c.isupper() or N(ROOT[ch]) % 12 not in [x % 12 for x in (N(ROOT[cur]), N(FIFTH[cur]))]:
                if ch != cur: row.append(((p - BS(bar)) / S, ch)); cur = ch
        out = []
        for s_, ch in row:
            if out and abs(out[-1][0] - s_) < 1e-9: out[-1] = (s_, ch)
            elif not out or out[-1][1] != ch: out.append((s_, ch))
        H[bar] = out; cur = H[bar][-1][1]
    return H

def chord_at(H, t):
    bar = t // (16 * S) + 1; o = (t - BS(bar)) / S; ch = H[bar][0][1]
    for s_, c in H[bar]:
        if s_ <= o + 1e-6: ch = c
    return ch

def sounding(tbs, t):
    out = []
    for tb in tbs:
        for e in tb.ev:
            if e['start'] <= t < e['start'] + e['length']:
                out += [tb.tuning[s_ - 1] + f for s_, f, typ in e['notes'] if typ != 'dead']
    return out

def auto_bass(ba, bh, riff, H, CHORD, ROOT, FIFTH, APPROACH, SCALE, nb, MANUAL, EXTRA, rubtracks, guitars, skip_push=lambda bar: False, vel_hit=111):
    """roots under accents and on-beat chugs; short pushes (approach / fifth) into the guitar's rests right before accented beat hits.
    Returns number of pushes."""
    gs = sorted([(p, p + ln) for p, ln, c, bar, gr in riff.EL if c != 'x'])
    def guitar_on(t): return any(a <= t < b for a, b in gs)
    def rubs(m, t): return any((m - x) % 12 in (1, 11) for x in sounding(rubtracks, t))
    def bput(p, ln, m, v, gr=None, slide=False):
        if gr is None: gr = 'quint' if (p % S and p % QU == 0) else ('trip' if (p % S or ln % S) else 'straight')
        ba.put(p, ln, [bh(m)], v, grid=gr, slide=slide)
    pushes = 0
    for bar in range(1, nb + 1):
        b0 = BS(bar)
        if bar in MANUAL:
            for it in MANUAL[bar]: bput(b0 + it[0], it[1], it[2], vel_hit, slide=(len(it) > 3 and bool(it[3])))
            continue
        evs = riff.EVB.get(bar, [])
        for p, ln, c, gr in evs:
            if c == 'x': continue
            if c.isupper() or (p - b0) % Q == 0:
                bput(p, ln, ROOT[CHORD[c]], vel_hit if c.isupper() else 95, gr)
        for p, ln, m in EXTRA.get(bar, []):
            if not any(e['start'] == b0 + p for e in ba.ev): bput(b0 + p, ln, m, 95)
        if skip_push(bar): continue
        for p, ln, c, gr in evs:
            if c == 'x' or not c.isupper() or (p - b0) % Q: continue
            if p == b0 and bar - 1 in MANUAL: continue
            beat = ((p - 1) // Q) * Q
            if beat in riff.QB: step = QU
            elif beat in riff.TB: continue
            else: step = S
            q = p - step
            if guitar_on(q) or any(e['start'] <= q < e['start'] + e['length'] for e in ba.ev): continue
            tgt = ROOT[CHORD[c]]; chq = chord_at(H, q)
            cands = APPROACH[tgt] + [FIFTH[chq], tgt]
            low = [x for t_ in (q, q + step - 1) for x in sounding(guitars, t_)]
            m = next((x for x in cands if N(x) % 12 in SCALE and not rubs(N(x), q) and (not low or min(low) - N(x) >= 5)), None)
            if m is None: continue
            bput(q, step, m, 95, 'quint' if step == QU else 'straight'); pushes += 1
    return pushes

# ---------------- drums ----------------
K_, SN, SS, HAT, OHAT, RIDE, CRASH, CHINA, T1, T2, T3, CLAP, COWB = 36, 38, 37, 42, 46, 51, 49, 52, 48, 45, 41, 39, 56
def make_dh(DR):
    def dh(p, g, v):
        rel = p % Q
        gr = 'straight' if rel % S == 0 else ('quint' if rel % QU == 0 else 'trip')
        DR.hit(p, g, v, grid=gr)
    return dh

def make_kit(dh, riff):
    def kit(bar, feel='full', cym=HAT, crash=False, eighths=True, fill=None, kick='acc'):
        b0 = BS(bar)
        for p, ln, c, gr in riff.EVB.get(bar, []):
            if c == 'x': continue
            if kick == 'all' or c.isupper() or (p - b0) % Q == 0: dh(p, K_, 111)
        for p in ([Q, 3 * Q] if feel != 'half' else [2 * Q]): dh(b0 + p, SN, 111)
        for beat in range(4):
            bb = b0 + beat * Q
            if fill and beat == 3: continue
            dh(bb, cym, 95 if beat % 2 == 0 else 79)
            if eighths and bb not in riff.QB and bb not in riff.TB: dh(bb + 2 * S, cym, 63)
        if fill:
            bb = b0 + 3 * Q
            if bb in riff.QB:
                for i, g in enumerate(fill): dh(bb + i * QU, g, 95 + 16 * (i >= 3))
            elif bb in riff.TB: pass
            else:
                for i, g in enumerate(fill[1:]): dh(bb + i * S, g, 95 + 16 * (i >= 2))
        if crash: dh(b0, CRASH, 127)
    return kit
