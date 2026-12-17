# -*- coding: utf-8 -*-
"""Makers for AP Music Theory (us_ap.py). All questions are computed from pitch arithmetic:
notes are (letter 0–6, accidental −1..1); intervals, scales, keys, chords, Roman numerals,
secondary dominants, transposition, modes and meter are worked out here, plus term tables."""
from us_ap_own import item, body
import us_ap_psych as P

L = "CDEFGAB"
SEMI = [0, 2, 4, 5, 7, 9, 11]
ACC = {-1: "♭", 0: "", 1: "♯"}


def nm(n):
    return L[n[0]] + ACC[n[1]]


def pc(n):
    return (SEMI[n[0]] + n[1]) % 12


def up(n, num, semis):
    """note num-th above n (num 1 = unison) that lies `semis` semitones above; None if double accidental"""
    l = (n[0] + num - 1) % 7
    want = (pc(n) + semis) % 12
    a = (want - SEMI[l]) % 12
    a = a - 12 if a > 6 else a
    if a not in ACC:
        return None
    return (l, a)


PERF = {1: 0, 4: 5, 5: 7, 8: 12}
MAJ = {2: 2, 3: 4, 6: 9, 7: 11}
NUMW = {1: "unison", 2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh", 8: "octave"}
QW = {"P": "perfect", "M": "major", "m": "minor", "A": "augmented", "d": "diminished"}


def ivl_semis(q, num):
    if num in PERF:
        return PERF[num] + {"P": 0, "A": 1, "d": -1}[q]
    return MAJ[num] + {"M": 0, "m": -1, "A": 1, "d": -2}[q]


def ivl_name(q, num):
    if num == 8 and q == "P":
        return "perfect octave"
    return "%s %s" % (QW[q], NUMW[num])


QUALS = [(q, n) for n in range(1, 9) for q in (("P", "A", "d") if n in PERF else ("M", "m", "A", "d"))]
COMMON = [(q, n) for q, n in QUALS if q in "PMm" and n != 1] + [("A", 4), ("d", 5)]

NOTES = [(l, a) for l in range(7) for a in (-1, 0, 1)]
PLAIN = [(l, 0) for l in range(7)] + [(6, -1), (2, -1), (0, 1), (3, 1), (1, -1), (5, -1), (4, 1)]

# major keys with signatures: tonic, number (+ sharps, − flats)
KEYS = [((0, 0), 0), ((4, 0), 1), ((1, 0), 2), ((5, 0), 3), ((2, 0), 4), ((6, 0), 5), ((3, 1), 6), ((0, 1), 7),
        ((3, 0), -1), ((6, -1), -2), ((2, -1), -3), ((5, -1), -4), ((1, -1), -5), ((4, -1), -6), ((0, -1), -7)]
SHARP_ORDER = "FCGDAEB"
FLAT_ORDER = "BEADGCF"


def sig_text(k):
    if k == 0:
        return "no sharps or flats"
    n = abs(k)
    return "%d %s" % (n, ("sharp" if k > 0 else "flat") + ("" if n == 1 else "s"))


def major_scale(t):
    out = [t]
    for num, s in ((2, 2), (3, 4), (4, 5), (5, 7), (6, 9), (7, 11)):
        out.append(up(t, num, s))
    return out


def minor_scale(t, kind="natural"):
    sc = [t, up(t, 2, 2), up(t, 3, 3), up(t, 4, 5), up(t, 5, 7), up(t, 6, 8), up(t, 7, 10)]
    if kind in ("harmonic", "melodic"):
        sc[6] = up(t, 7, 11)
    if kind == "melodic":
        sc[5] = up(t, 6, 9)
    return sc


def rel_minor(t):
    return up(t, 6, 9)


def rel_major(t):
    return up(t, 3, 3)


DEG = ["tonic", "supertonic", "mediant", "subdominant", "dominant", "submediant", "leading tone"]

TRI = {"major": (4, 7), "minor": (3, 7), "diminished": (3, 6), "augmented": (4, 8)}
SEV = {"major seventh": (4, 7, 11), "dominant seventh": (4, 7, 10), "minor seventh": (3, 7, 10),
       "half-diminished seventh": (3, 6, 10), "fully diminished seventh": (3, 6, 9)}


def chord(root, qual):
    iv = TRI.get(qual) or SEV[qual]
    out = [root]
    for num, s in zip((3, 5, 7), iv):
        n = up(root, num, s)
        if n is None:
            return None
        out.append(n)
    return out


def spell(ns):
    return "–".join(nm(n) for n in ns)


def roman(deg, qual, minor=False):
    r = ["I", "II", "III", "IV", "V", "VI", "VII"][deg]
    if qual in ("minor", "diminished"):
        r = r.lower()
    return r + {"diminished": "°", "augmented": "+"}.get(qual, "")


def key_chords(t, minor):
    sc = minor_scale(t, "harmonic") if minor else major_scale(t)
    if minor:
        sc6 = minor_scale(t)
    out = []
    for d in range(7):
        r = sc[d]
        if minor and d == 2:
            r = minor_scale(t)[2]
        tri = [r, sc[(d + 2) % 7], sc[(d + 4) % 7]]
        if minor and d == 2:
            tri = [minor_scale(t)[2], minor_scale(t)[4], minor_scale(t)[6]]
        if None in tri:
            return None
        s3, s5 = (pc(tri[1]) - pc(r)) % 12, (pc(tri[2]) - pc(r)) % 12
        q = next((k for k, v in TRI.items() if v == (s3, s5)), None)
        out.append((tri, q))
    return out


def key_name(t, minor):
    return "%s %s" % (nm(t), "minor" if minor else "major")


def rkey(R, minor=None):
    t, k = R.choice(KEYS)
    if abs(k) > 5:
        return None
    if minor is None:
        minor = R.random() < 0.4
    if minor:
        t = rel_minor(t)
    if t is None:
        return None
    return t, minor, k


# ------------------------------------------------------------------ makers
def m_interval(R, lv):
    a = R.choice(PLAIN if lv < 0.5 else NOTES)
    q, num = R.choice(COMMON if lv < 0.6 else [x for x in QUALS if x[1] not in (1, 8)])
    b = up(a, num, ivl_semis(q, num))
    if b is None:
        return None
    ans = ivl_name(q, num)
    same = [ivl_name(x, num) for x, n in QUALS if n == num and x != q]
    near = [ivl_name(q2, n2) for q2, n2 in QUALS if abs(n2 - num) == 1 and q2 in ("P", "M", "m")]
    R.shuffle(near)
    k = R.randrange(3)
    if k == 0:
        qq = "What is the interval from %s up to %s?" % (nm(a), nm(b))
    elif k == 1:
        qq = "Name the ascending interval %s–%s." % (nm(a), nm(b))
    else:
        qq = "A melody leaps up from %s to %s. What interval is it?" % (nm(a), nm(b))
    return item(qq, ans, same[:2] + near, "Count letters %s to %s inclusive: a %s. %s semitones make it %s." %
                (L[a[0]], L[b[0]], NUMW[num], ivl_semis(q, num), ans))


def m_build(R, lv):
    a = R.choice(PLAIN if lv < 0.5 else NOTES)
    q, num = R.choice(COMMON)
    b = up(a, num, ivl_semis(q, num))
    if b is None:
        return None
    w = set()
    for d in (-1, 1):
        x = up(a, num, ivl_semis(q, num) + d)
        if x:
            w.add(nm(x))
    for n2 in (num - 1, num + 1):
        if 2 <= n2 <= 7:
            x = up(a, n2, ivl_semis(q, num))
            if x:
                w.add(nm(x))
    for x in NOTES:
        if pc(x) == pc(b) and x != b:
            w.add(nm(x))
    dn = up(a, 9 - num if num < 8 else 8, (12 - ivl_semis(q, num)) % 12)
    if dn:
        w.add(nm(dn))
    w.discard(nm(b))
    w = sorted(w)
    R.shuffle(w)
    return item("Which note is a %s above %s?" % (ivl_name(q, num), nm(a)), nm(b), w,
                "A %s spans %d letter names and %d semitones above %s: %s." % (ivl_name(q, num), num, ivl_semis(q, num), nm(a), nm(b)))


def m_invert(R, lv):
    q, num = R.choice([x for x in QUALS if 2 <= x[1] <= 7])
    iq = {"P": "P", "M": "m", "m": "M", "A": "d", "d": "A"}[q]
    inum = 9 - num
    ans = ivl_name(iq, inum)
    w = [ivl_name(x, inum) for x, n in QUALS if n == inum and x != iq]
    w += [ivl_name(q, num)] + [ivl_name(x, num) for x, n in QUALS if n == num and x != q]
    w = [x for x in w if x != ans]
    try:
        ivl_semis(iq, inum)
    except KeyError:
        return None
    return item("What does a %s become when it is inverted?" % ivl_name(q, num), ans, w,
                "Inversions add up to 9 (%d + %d) and swap quality: major ↔ minor, augmented ↔ diminished, perfect stays perfect." % (num, inum))


def m_semis(R, lv):
    q, num = R.choice(COMMON)
    s = ivl_semis(q, num)
    return item("How many half steps are in a %s?" % ivl_name(q, num), str(s), [str(s + 1), str(s - 1), str(num)],
                "A %s spans %d half steps." % (ivl_name(q, num), s))


def m_consonance(R, lv):
    q, num = R.choice(COMMON + [("P", 1), ("P", 8)])
    if (q, num) in (("P", 1), ("P", 5), ("P", 8)):
        ans = "perfect consonance"
    elif (q, num) in (("M", 3), ("m", 3), ("M", 6), ("m", 6)):
        ans = "imperfect consonance"
    else:
        ans = "dissonance"
    extra = " (the perfect fourth counts as a dissonance above the bass in common-practice harmony)" if (q, num) == ("P", 4) else ""
    return item("In common-practice harmony, how is a %s classified?" % ivl_name(q, num), ans,
                [x for x in ("perfect consonance", "imperfect consonance", "dissonance", "neutral interval") if x != ans],
                "Unisons, fifths and octaves are perfect consonances; thirds and sixths are imperfect consonances; seconds, sevenths and tritones are dissonances%s." % extra)


def m_keysig(R, lv):
    t, k = R.choice(KEYS)
    minor = R.random() < 0.4
    tt = rel_minor(t) if minor else t
    if tt is None:
        return None
    kn = key_name(tt, minor)
    form = R.randrange(3)
    if form == 0:
        others = sorted({sig_text(x) for x in (k + 1, k - 1, -k, k + 2 if k >= 0 else k - 2) if abs(x) <= 7 and x != k})
        R.shuffle(others)
        return item("How many sharps or flats are in the key signature of %s?" % kn, sig_text(k), others,
                    "%s %s." % (kn, ("shares its signature with " + key_name(t, False) + ", " if minor else "has ") + sig_text(k)))
    if form == 1:
        others = [key_name(rel_minor(x[0]) if minor else x[0], minor) for x in KEYS if x[1] != k and abs(x[1] - k) <= 2]
        R.shuffle(others)
        return item("Which %s key has %s?" % ("minor" if minor else "major", sig_text(k)), kn, others,
                    "%s has %s%s." % (kn, sig_text(k), " (relative of %s)" % key_name(t, False) if minor else ""))
    if k == 0:
        return None
    order = SHARP_ORDER if k > 0 else FLAT_ORDER
    n = abs(k)
    ans = ", ".join(c + ("♯" if k > 0 else "♭") for c in order[:n])
    w = [", ".join(c + ("♯" if k > 0 else "♭") for c in order[:m]) for m in (n - 1, n + 1) if 1 <= m <= 7]
    w.append(", ".join(c + ("♭" if k > 0 else "♯") for c in (FLAT_ORDER if k > 0 else SHARP_ORDER)[:n]))
    w.append(", ".join(c + ("♯" if k > 0 else "♭") for c in sorted(order[:n])))
    return item("Which accidentals appear in the key signature of %s?" % kn, ans, w,
                "Sharps are added in the order F C G D A E B, flats in the order B E A D G C F. %s uses the first %d." % (kn, n))


def m_relative(R, lv):
    t, k = R.choice(KEYS)
    if abs(k) > 6:
        return None
    if R.random() < 0.5:
        m = rel_minor(t)
        ans = key_name(m, True)
        w = [key_name(t, True), key_name(up(t, 3, 4) or t, True), key_name(up(t, 5, 7) or t, True), key_name(up(t, 6, 8) or t, True)]
        q = "What is the relative minor of %s?" % key_name(t, False)
        e = "The relative minor starts on the sixth degree of the major scale (a minor third below): %s." % nm(m)
    else:
        m = rel_minor(t)
        ans = key_name(t, False)
        w = [key_name(m, False), key_name(up(m, 3, 4) or t, False), key_name(up(m, 4, 5) or t, False), key_name(up(m, 5, 7) or t, False)]
        q = "What is the relative major of %s?" % key_name(m, True)
        e = "The relative major starts a minor third above the minor tonic: %s." % nm(t)
    w = [x for x in w if x != ans]
    if R.random() < 0.3:
        par = key_name(t, True) if "relative minor" in q else key_name(m, False)
        return item(("What is the parallel minor of %s?" % key_name(t, False)) if "relative minor" in q else
                    ("What is the parallel major of %s?" % key_name(m, True)), par, [ans] + w,
                    "Parallel keys share the same tonic; relative keys share the same key signature.")
    return item(q, ans, w, e)


def m_degree(R, lv):
    kk = rkey(R)
    if not kk:
        return None
    t, minor, _ = kk
    kind = R.choice(["natural", "harmonic", "melodic"]) if minor else "major"
    sc = minor_scale(t, kind) if minor else major_scale(t)
    if None in sc:
        return None
    d = R.randrange(1, 7)
    label = key_name(t, minor) + ("" if not minor else " (%s minor)" % kind if kind != "natural" else " (natural minor)")
    if R.random() < 0.5:
        w = sorted({nm(x) for x in sc if x != sc[d]})
        R.shuffle(w)
        alt = up(sc[d], 1, 1 if sc[d][1] < 1 else -1)
        if alt:
            w = [nm(alt)] + w
        return item("What is scale degree %d in %s?" % (d + 1, label), nm(sc[d]), w,
                    "%s: %s. Degree %d is %s." % (label, " ".join(nm(x) for x in sc), d + 1, nm(sc[d])))
    name = DEG[d] if not (minor and d == 6 and kind == "natural") else "subtonic"
    w = [x for x in DEG + ["subtonic"] if x != name]
    R.shuffle(w)
    return item("In %s, what is the name of the scale degree %s?" % (label, nm(sc[d])), name, w,
                "%s is degree %d of %s, the %s." % (nm(sc[d]), d + 1, key_name(t, minor), name))


def m_minorform(R, lv):
    kk = rkey(R, True)
    if not kk:
        return None
    t = kk[0]
    kind = R.choice(["natural", "harmonic", "melodic"])
    sc = minor_scale(t, kind)
    if any(None in minor_scale(t, k2) for k2 in ("natural", "harmonic", "melodic")):
        return None
    ans = " ".join(nm(x) for x in sc + [t])
    w = [" ".join(nm(x) for x in minor_scale(t, k2) + [t]) for k2 in ("natural", "harmonic", "melodic") if k2 != kind]
    ms = major_scale(t)
    if None not in ms:
        w.append(" ".join(nm(x) for x in ms + [t]))
    return item("Which is the ascending %s form of %s?" % (kind, key_name(t, True)), ans, w,
                {"natural": "Natural minor follows the key signature.", "harmonic": "Harmonic minor raises the seventh degree.",
                 "melodic": "Ascending melodic minor raises the sixth and seventh degrees."}[kind])


def m_triad(R, lv):
    root = R.choice(PLAIN if lv < 0.4 else NOTES)
    qual = R.choice(list(TRI)) if lv > 0.3 else R.choice(["major", "minor"])
    ch = chord(root, qual)
    if not ch:
        return None
    k = R.randrange(2)
    if k == 0:
        return item("What is the quality of the triad %s?" % spell(ch), qual, [x for x in TRI if x != qual],
                    "From %s: a %s third and a %s fifth make a %s triad." % (nm(root), "major" if TRI[qual][0] == 4 else "minor",
                                                                            {7: "perfect", 6: "diminished", 8: "augmented"}[TRI[qual][1]], qual))
    w = []
    for q2 in TRI:
        if q2 != qual:
            c2 = chord(root, q2)
            if c2:
                w.append(spell(c2))
    return item("Which notes spell %s %s triad on %s?" % ("an" if qual[0] in "aeiou" else "a", qual, nm(root)), spell(ch), w,
                "A %s triad stacks %s: %s." % (qual, {"major": "a major third and a minor third", "minor": "a minor third and a major third",
                                                    "diminished": "two minor thirds", "augmented": "two major thirds"}[qual], spell(ch)))


def m_seventh(R, lv):
    root = R.choice(PLAIN if lv < 0.5 else NOTES)
    qual = R.choice(list(SEV))
    ch = chord(root, qual)
    if not ch:
        return None
    if R.random() < 0.5:
        return item("What is the quality of the seventh chord %s?" % spell(ch), qual, [x for x in SEV if x != qual],
                    "Check the triad and the seventh above the root: %s is a %s chord." % (spell(ch), qual))
    w = [spell(c2) for q2 in SEV if q2 != qual for c2 in [chord(root, q2)] if c2]
    return item("Which notes spell %s %s chord on %s?" % ("an" if qual[0] in "aeiou" else "a", qual, nm(root)), spell(ch), w, "%s chord on %s: %s." % (qual.capitalize(), nm(root), spell(ch)))


INV3 = [("root position", "5/3"), ("first inversion", "6/3 (6)"), ("second inversion", "6/4")]
INV7 = [("root position", "7"), ("first inversion", "6/5"), ("second inversion", "4/3"), ("third inversion", "4/2")]


def m_inversion(R, lv):
    root = R.choice(NOTES)
    seven = R.random() < 0.5
    qual = R.choice(list(SEV if seven else TRI))
    ch = chord(root, qual)
    if not ch:
        return None
    tab = INV7 if seven else INV3
    i = R.randrange(len(tab))
    bass = ch[i]
    upper = ch[i + 1:] + ch[:i]
    voicing = "%s (bass), %s" % (nm(bass), ", ".join(nm(x) for x in upper))
    if R.random() < 0.5:
        return item("A %s chord on %s is voiced %s. What position is it in?" % (qual, nm(root), voicing), tab[i][0],
                    [x[0] for x in tab if x != tab[i]] + ["second inversion", "third inversion"],
                    "The bass is the chord’s %s, so it is in %s." % (["root", "third", "fifth", "seventh"][i], tab[i][0]))
    w = [x[1] for x in tab if x != tab[i]] + [x[1] for x in (INV3 if seven else INV7) if x[1] != tab[i][1]]
    return item("Which figured-bass symbol shows a %s chord with its %s in the bass?" % ("seventh chord" if seven else "triad",
                                                                                   ["root", "third", "fifth", "seventh"][i]), tab[i][1], w,
                "%s: %s." % (tab[i][0].capitalize(), tab[i][1]))


def m_roman(R, lv):
    kk = rkey(R)
    if not kk:
        return None
    t, minor, _ = kk
    cs = key_chords(t, minor)
    if not cs:
        return None
    d = R.randrange(7)
    tri, q = cs[d]
    if q is None:
        return None
    rn = roman(d, q)
    others = [roman(x, cs[x][1]) for x in range(7) if x != d and cs[x][1]]
    if R.random() < 0.5:
        alt = roman(d, "minor" if q == "major" else "major")
        return item("In %s, which Roman numeral labels the triad %s?" % (key_name(t, minor), spell(tri)), rn, [alt] + others,
                    "%s is built on degree %d (%s) and is %s, so it is %s." % (spell(tri), d + 1, nm(tri[0]), q, rn))
    w = [spell(cs[x][0]) for x in range(7) if x != d]
    R.shuffle(w)
    return item("In %s, which notes make the %s chord?" % (key_name(t, minor), rn), spell(tri), w,
                "%s in %s is built on %s: %s%s." % (rn, key_name(t, minor), nm(tri[0]), spell(tri),
                                                   " (the leading tone is raised, as in harmonic minor)" if minor and d in (4, 6) else ""))


def m_quality_in_key(R, lv):
    minor = R.random() < 0.5
    d = R.randrange(7)
    if minor:
        q = ["minor", "diminished", "major", "minor", "major", "major", "diminished"][d]
        mode = "a minor key (with the raised leading tone in V and vii°)"
    else:
        q = ["major", "minor", "minor", "major", "major", "minor", "diminished"][d]
        mode = "a major key"
    if minor and d == 2:
        mode = "a minor key (III uses the natural seventh)"
    return item("In %s, what is the quality of the triad on scale degree %d (%s)?" % (mode, d + 1, DEG[d] if not (minor and d == 6) else "leading tone"), q,
                [x for x in TRI if x != q], "Diatonic triads in %s: %s." % ("minor" if minor else "major",
                                                                            "i ii° III iv V VI vii°" if minor else "I ii iii IV V vi vii°"))


def m_secondary(R, lv):
    t, k = R.choice(KEYS[:13])
    if abs(k) > 4:
        return None
    sc = major_scale(t)
    tgt = R.choice([1, 2, 3, 4, 5])
    tn = sc[tgt]
    lab = ["I", "ii", "iii", "IV", "V", "vi"][tgt]
    seven = R.random() < 0.5
    if R.random() < 0.3 and tgt != 2:
        root = up(tn, 7, 11)
        ch = chord(root, "fully diminished seventh" if seven else "diminished") if root else None
        sym = ("vii°7/%s" if seven else "vii°/%s") % lab
    else:
        root = up(tn, 5, 7)
        ch = chord(root, "dominant seventh" if seven else "major") if root else None
        sym = ("V7/%s" if seven else "V/%s") % lab
    if not ch:
        return None
    w = []
    for r2 in (sc[tgt], up(tn, 4, 5), root and up(root, 2, 2)):
        if r2:
            c2 = chord(r2, "dominant seventh" if seven else "major")
            if c2 and spell(c2) != spell(ch):
                w.append(spell(c2))
    if R.random() < 0.5:
        return item("In %s, which notes spell %s?" % (key_name(t, False), sym), spell(ch), w,
                    "%s is the %s of %s (%s): %s." % (sym, "dominant" if sym.startswith("V") else "leading-tone chord", lab, nm(tn), spell(ch)))
    w2 = [s.replace("/" + lab, "/" + o) for o in ("I", "ii", "iii", "IV", "V", "vi") if o != lab for s in [sym]][:3]
    return item("In %s, a chord %s resolves to %s. What is its Roman numeral?" % (key_name(t, False), spell(ch), nm(tn)), sym, w2 + ["V7", "vii°7"],
                "The chord borrows the leading tone of %s, so it is %s." % (nm(tn), sym))


def m_member(R, lv):
    root = R.choice(NOTES)
    qual = R.choice(list(TRI) + list(SEV))
    ch = chord(root, qual)
    if not ch:
        return None
    i = R.randrange(1, len(ch))
    mem = ["root", "third", "fifth", "seventh"][i]
    w = sorted({nm(x) for x in ch if x != ch[i]})
    alt = up(ch[i], 1, 1 if ch[i][1] < 1 else -1)
    if alt:
        w.append(nm(alt))
    R.shuffle(w)
    art = "an" if qual[0] in "aeiou" else "a"
    return item("What is the %s of %s %s %s on %s?" % (mem, art, qual, "triad" if qual in TRI else "chord", nm(root)), nm(ch[i]), w,
                "%s %s on %s: %s. Its %s is %s." % (qual.capitalize(), "triad" if qual in TRI else "chord", nm(root), spell(ch), mem, nm(ch[i])))


def m_figured(R, lv):
    kk = rkey(R)
    if not kk:
        return None
    t, minor, _ = kk
    cs = key_chords(t, minor)
    if not cs:
        return None
    if R.random() < 0.35:
        sc = minor_scale(t, "harmonic") if minor else major_scale(t)
        ch = chord(sc[4], "dominant seventh")
        if not ch:
            return None
        i = R.randrange(4)
        sym = "V" + ["7", "6/5", "4/3", "4/2"][i]
        tab = ch
    else:
        d = R.choice([0, 1, 3, 4, 5] if not minor else [0, 3, 4, 5])
        tri, q = cs[d]
        if not q:
            return None
        i = R.randrange(3)
        sym = roman(d, q) + ["", "6", "6/4"][i]
        tab = tri
    voic = [tab[i]] + tab[i + 1:] + tab[:i]
    ans = "%s in the bass: %s" % (nm(voic[0]), spell(voic))
    w = []
    for j in range(len(tab)):
        if j != i:
            v2 = [tab[j]] + tab[j + 1:] + tab[:j]
            w.append("%s in the bass: %s" % (nm(v2[0]), spell(v2)))
    R.shuffle(w)
    return item("In %s, which voicing shows %s (bass note first)?" % (key_name(t, minor), sym), ans, w,
                "%s puts the chord’s %s in the bass: %s." % (sym, ["root", "third", "fifth", "seventh"][i], spell(voic)))


def m_fifths(R, lv):
    i = R.randrange(1, 12)
    t, k = KEYS[i] if i < 8 else KEYS[i]
    k2 = k + (1 if R.random() < 0.5 else -1)
    tgt = next((x for x in KEYS if x[1] == k2), None)
    if not tgt or abs(k2) > 6:
        return None
    rel = "dominant" if k2 > k else "subdominant"
    ans = key_name(tgt[0], False)
    w = [key_name(x[0], False) for x in KEYS if x[1] in (k - 1 if k2 > k else k + 1, k + 2, k - 2, k + 3) and x[1] != k2 and abs(x[1]) <= 7]
    R.shuffle(w)
    return item("Which key is the %s key of %s (one step %s on the circle of fifths)?" % (rel, key_name(t, False), "clockwise" if k2 > k else "counterclockwise"),
                ans, w, "Moving %s on the circle of fifths %s: %s has %s." % ("clockwise" if k2 > k else "counterclockwise",
                                                                             "adds a sharp or removes a flat" if k2 > k else "adds a flat or removes a sharp", ans, sig_text(k2)))


TS = [("2/4", "simple duple", "quarter note"), ("3/4", "simple triple", "quarter note"), ("4/4", "simple quadruple", "quarter note"),
      ("2/2", "simple duple", "half note"), ("3/8", "simple triple", "eighth note"), ("3/2", "simple triple", "half note"),
      ("6/8", "compound duple", "dotted quarter note"), ("9/8", "compound triple", "dotted quarter note"),
      ("12/8", "compound quadruple", "dotted quarter note"), ("6/4", "compound duple", "dotted half note"),
      ("9/16", "compound triple", "dotted eighth note"), ("12/16", "compound quadruple", "dotted eighth note"), ("4/2", "simple quadruple", "half note")]
METERS = ["simple duple", "simple triple", "simple quadruple", "compound duple", "compound triple", "compound quadruple"]
DUR = [("whole note", 16), ("dotted half note", 12), ("half note", 8), ("dotted quarter note", 6), ("quarter note", 4),
       ("dotted eighth note", 3), ("eighth note", 2), ("sixteenth note", 1)]


def m_meter(R, lv):
    ts, mt, beat = R.choice(TS)
    if R.random() < 0.5:
        return item("Which meter does the time signature %s show?" % ts, mt, [x for x in METERS if x != mt],
                    "%s: %s, with the %s as the beat." % (ts, mt, beat))
    bw = sorted({b for _, _, b in TS} - {beat})
    R.shuffle(bw)
    return item("In %s time, which note value gets one beat?" % ts, beat, bw,
                "In %s meter the beat is a %s." % ("compound" if "compound" in mt else "simple", beat))


def m_duration(R, lv):
    a, b = R.sample(DUR, 2)
    if a[1] <= b[1] or a[1] % b[1]:
        return None
    n = a[1] // b[1]
    return item("How many %ss equal one %s?" % (b[0], a[0]), str(n), [str(x) for x in (n + 1, n - 1, n * 2, n + 2) if x > 0 and x != n],
                "A %s lasts %d sixteenths and a %s lasts %d, so %d of them." % (a[0], a[1], b[0], b[1], n))


def m_measure(R, lv):
    ts, mt, beat = R.choice(TS[:9])
    top, bot = map(int, ts.split("/"))
    total = top * 16 // bot
    picks = []
    for _ in range(12):
        left = total - sum(x[1] for x in picks)
        if left <= 0:
            break
        opt = [d for d in DUR if d[1] <= left]
        picks.append(R.choice(opt))
    if sum(x[1] for x in picks) != total or len(picks) < 2:
        return None
    last = picks[-1]
    given = ", ".join(x[0] for x in picks[:-1])
    w = [d[0] for d in DUR if d != last]
    R.shuffle(w)
    return item("A measure of %s contains %s. Which single note completes the measure?" % (ts, given), last[0], w,
                "%s holds %d sixteenths; the notes so far use %d, leaving %d: a %s." % (ts, total, total - last[1], last[1], last[0]))


TRANS = [("B♭ clarinet", 2, 2, "major second lower"), ("B♭ trumpet", 2, 2, "major second lower"), ("F horn", 5, 7, "perfect fifth lower"),
         ("E♭ alto saxophone", 6, 9, "major sixth lower"), ("A clarinet", 3, 3, "minor third lower"), ("English horn (in F)", 5, 7, "perfect fifth lower")]


def m_transpose(R, lv):
    k = R.random()
    if k < 0.5:
        a = R.choice(NOTES)
        q, num = R.choice(COMMON)
        b = up(a, num, ivl_semis(q, num))
        if not b:
            return None
        w = [nm(x) for x in (up(a, num, ivl_semis(q, num) + 1), up(a, num, ivl_semis(q, num) - 1), up(a, num + 1 if num < 7 else num - 1, ivl_semis(q, num))) if x]
        return item("Transpose %s up a %s." % (nm(a), ivl_name(q, num)), nm(b), w,
                    "Move up %d letters and %d semitones: %s." % (num - 1, ivl_semis(q, num), nm(b)))
    ins, num, s, txt = R.choice(TRANS)
    wr = R.choice(PLAIN)
    snd = up(wr, 9 - num, 12 - s)
    if not snd:
        return None
    w = [nm(x) for x in (up(wr, num, s), wr, up(wr, 9 - num, 12 - s + 1)) if x]
    return item("The %s plays a written %s. What concert pitch sounds?" % (ins, nm(wr)), nm(snd), w,
                "The %s sounds a %s than written, so written %s sounds %s." % (ins, txt, nm(wr), nm(snd)))


MODES = [("Ionian", 0, "the major scale itself"), ("Dorian", 1, "a minor mode with a raised sixth"), ("Phrygian", 2, "a minor mode with a lowered second"),
         ("Lydian", 3, "a major mode with a raised fourth"), ("Mixolydian", 4, "a major mode with a lowered seventh"),
         ("Aeolian", 5, "the natural minor scale"), ("Locrian", 6, "a diminished mode with a lowered second and fifth")]


def m_mode(R, lv):
    k = R.random()
    if k < 0.35:
        md = R.choice(MODES)
        w = [x[0] for x in MODES if x != md]
        R.shuffle(w)
        return item("Which mode uses only the white keys from %s to %s?" % (L[md[1]], L[md[1]]), md[0], w,
                    "The white-key mode starting on %s is %s." % (L[md[1]], md[0]))
    if k < 0.6:
        md = R.choice(MODES)
        w = [x[0] for x in MODES if x != md]
        R.shuffle(w)
        return item("Which mode is %s?" % md[2], md[0], w, "%s is %s." % (md[0], md[2]))
    md = R.choice(MODES[1:5] + MODES[6:])
    pk, kk = R.choice(KEYS)
    if abs(kk) > 4:
        return None
    sc = major_scale(pk)
    t = sc[md[1]]
    rot = sc[md[1]:] + sc[:md[1]]
    ans = " ".join(nm(x) for x in rot)
    w = []
    for o in MODES:
        if o[0] == md[0]:
            continue
        p2 = None
        for kp, _ in KEYS:
            s2 = major_scale(kp)
            if None not in s2 and s2[o[1]] == t:
                p2 = s2
        if p2:
            w.append(" ".join(nm(x) for x in p2[o[1]:] + p2[:o[1]]))
    return item("Which scale is %s %s?" % (nm(t), md[0]), ans, w,
                "%s %s uses the notes of %s starting on %s." % (nm(t), md[0], key_name(pk, False), nm(t)))


CAD = [("authentic cadence", "V (or V7) to I"), ("plagal cadence", "IV to I"), ("half cadence", "a phrase ending on V"),
       ("deceptive cadence", "V to vi")]


def m_cadence(R, lv):
    kk = rkey(R, False)
    if not kk:
        return None
    t = kk[0]
    cs = key_chords(t, False)
    if not cs:
        return None
    ty = R.randrange(4)
    pairs = {0: (4, 0), 1: (3, 0), 2: (R.choice([0, 1, 3]), 4), 3: (4, 5)}
    a, b = pairs[ty]
    ans = CAD[ty][0]
    w = [x[0] for x in CAD if x[0] != ans] + ["Phrygian half cadence"]
    return item("In %s, a phrase ends with %s followed by %s. What cadence is it?" % (key_name(t, False), spell(cs[a][0]), spell(cs[b][0])), ans, w,
                "%s → %s is %s → %s: a %s (%s)." % (spell(cs[a][0]), spell(cs[b][0]), roman(a, cs[a][1]), roman(b, cs[b][1]), ans, CAD[ty][1]))


GN = {"tmp": "tempo markings", "dyn": "dynamics", "art": "articulation and expression", "tex": "texture and scales",
      "frm": "musical form", "nct": "nonchord tones", "vl": "voice leading", "mot": "melody and rhythm",
      "phr": "phrases and cadences", "fun": "harmonic function", "rng": "voice ranges"}

T = {
    1: [("tmp", "largo", "very slow and broad", ["A funeral march is marked largo."]),
        ("tmp", "adagio", "slow, at ease", ["The slow movement of a sonata is marked adagio."]),
        ("tmp", "andante", "at a walking pace", ["A gentle song moves along andante."]),
        ("tmp", "moderato", "at a moderate speed", ["A folk tune is played moderato."]),
        ("tmp", "allegro", "fast and lively", ["The first movement of a symphony is marked allegro."]),
        ("tmp", "presto", "very fast", ["A finale races by presto."]),
        ("tmp", "ritardando", "gradually slowing down", ["The final bars are marked rit."]),
        ("tmp", "accelerando", "gradually speeding up", ["The dance gets faster and faster: accel."]),
        ("tmp", "a tempo", "return to the original speed", ["After the ritardando the music resumes a tempo."]),
        ("tmp", "rubato", "flexible tempo, stretching and pushing the beat for expression", ["A Chopin nocturne is played with rubato."]),
        ("dyn", "pianissimo", "very soft (pp)", ["A lullaby ends pp."]),
        ("dyn", "piano", "soft (p)", ["The second theme enters p."]),
        ("dyn", "mezzo forte", "moderately loud (mf)", ["A melody is marked mf."]),
        ("dyn", "fortissimo", "very loud (ff)", ["The climax is ff."]),
        ("dyn", "crescendo", "gradually getting louder", ["A hairpin opens wider under the notes."]),
        ("dyn", "decrescendo", "gradually getting softer", ["A hairpin closes under the notes."]),
        ("dyn", "sforzando", "a sudden strong accent (sfz)", ["One chord is marked sfz."]),
        ("art", "staccato", "short and detached", ["Dots appear above the notes."]),
        ("art", "legato", "smooth and connected", ["A slur covers the whole phrase."]),
        ("art", "fermata", "hold the note longer than its value", ["A bird’s-eye symbol sits over the last chord."]),
        ("art", "tenuto", "hold the note for its full value, slightly stressed", ["A short line appears above each note."]),
        ("art", "dolce", "sweetly", ["The melody is marked dolce."])],
    2: [("tex", "monophony", "a single melodic line with no accompaniment", ["A chant sung in unison."]),
        ("tex", "homophony", "a melody supported by chords", ["A singer with guitar strumming chords."]),
        ("tex", "polyphony", "two or more independent melodic lines at once", ["A fugue for four voices."]),
        ("tex", "heterophony", "simultaneous variations of the same melody", ["Several players decorate one tune differently."]),
        ("tex", "homorhythm", "all voices moving in the same rhythm", ["A hymn sung chord by chord."]),
        ("tex", "imitation", "one voice repeating a melody another voice has just played", ["A round such as Row, Row, Row Your Boat."]),
        ("tex", "counterpoint", "the combination of independent melodic lines", ["Two-part inventions for keyboard."]),
        ("tex", "ostinato", "a short pattern repeated persistently", ["A bass line repeats every two bars."]),
        ("tex", "drone", "a long sustained pitch under a melody", ["Bagpipes hold one low note throughout."]),
        ("tex", "call and response", "a phrase answered by another phrase", ["A leader sings and the group answers."])],
    3: [("rng", "soprano range", "about C4 to G5", ["The highest choir part."]),
        ("rng", "alto range", "about G3 to D5", ["The lower women’s part."]),
        ("rng", "tenor range", "about C3 to G4", ["The higher men’s part, written in treble clef an octave higher."]),
        ("rng", "bass range", "about E2 to C4", ["The lowest choir part."]),
        ("vl", "parallel fifths", "two voices moving in the same direction a perfect fifth apart, which is avoided", ["Soprano and bass both move up a step, a fifth apart."]),
        ("vl", "parallel octaves", "two voices moving a perfect octave or unison apart in the same direction, which is avoided", ["Tenor and bass both move from G to A, an octave apart."]),
        ("vl", "direct fifths", "outer voices moving in similar motion into a perfect fifth with a leap in the soprano", ["Soprano leaps up into a fifth above the rising bass."]),
        ("vl", "voice crossing", "a lower voice moving above a higher voice", ["The alto sings above the soprano."]),
        ("vl", "voice overlap", "a voice moving past the previous pitch of an adjacent voice", ["The tenor moves above the alto’s last note."]),
        ("vl", "spacing error", "more than an octave between soprano and alto or alto and tenor", ["Soprano on E5 and alto on C4."]),
        ("vl", "contrary motion", "two voices moving in opposite directions", ["Soprano rises while bass falls."]),
        ("vl", "oblique motion", "one voice stays while the other moves", ["The alto holds a note while the bass moves."]),
        ("vl", "similar motion", "two voices moving in the same direction by different intervals", ["Both voices rise, one by a step, one by a third."]),
        ("vl", "tendency tone", "a note that strongly pulls toward a particular resolution", ["The leading tone rises to the tonic."]),
        ("vl", "doubling", "assigning the same chord member to two voices", ["The root of a root-position triad is doubled."]),
        ("vl", "unequal fifths", "a diminished fifth moving to a perfect fifth, usually avoided between the outer voices", ["Alto and bass move from a tritone into a perfect fifth."])],
    4: [("fun", "tonic function", "the chords of rest and stability (I and sometimes vi)", ["A piece ends on I."]),
        ("fun", "predominant function", "chords that lead toward the dominant (IV, ii)", ["ii6 comes before V at a cadence."]),
        ("fun", "dominant function", "chords that create tension toward the tonic (V, vii°)", ["V7 resolves to I."]),
        ("phr", "phrase", "a musical thought that ends with a cadence", ["Four bars ending on V."]),
        ("phr", "period", "two phrases in an antecedent–consequent relationship", ["A phrase ending on V answered by one ending on I."]),
        ("phr", "antecedent", "the first phrase of a period, ending with a weaker cadence", ["A phrase ending with a half cadence."]),
        ("phr", "consequent", "the second phrase of a period, ending with a stronger cadence", ["A phrase ending with a perfect authentic cadence."]),
        ("phr", "parallel period", "a period whose phrases begin with the same material", ["Both phrases start with the same melody."]),
        ("phr", "contrasting period", "a period whose phrases begin with different material", ["The second phrase starts with a new melody."]),
        ("phr", "perfect authentic cadence", "V–I with both chords in root position and the tonic in the soprano", ["Bass G to C, soprano ends on C in C major."]),
        ("phr", "imperfect authentic cadence", "V–I with an inversion or with the third or fifth in the soprano", ["V to I with E on top in C major."]),
        ("phr", "Phrygian half cadence", "iv6 to V in minor, with a half step down in the bass", ["In A minor: D minor first inversion to E major."]),
        ("phr", "Picardy third", "ending a minor-key piece on a major tonic chord", ["A piece in D minor ends on D major."]),
        ("phr", "cadential six-four", "a I6/4 that embellishes V at a cadence", ["I6/4 to V to I."])],
    5: [("nct", "passing tone", "a non-chord tone that moves by step between two different chord tones", ["C–D–E over a C chord."]),
        ("nct", "neighbor tone", "a non-chord tone that steps away and returns to the same note", ["E–F–E over a C chord."]),
        ("nct", "suspension", "a note held over from the previous chord and then resolved down by step", ["A 4–3 over the dominant."]),
        ("nct", "retardation", "a held note that resolves up by step", ["B held over a C chord, then rising to C."]),
        ("nct", "anticipation", "a note that arrives early, before the chord it belongs to", ["The tonic sounds just before the final I chord."]),
        ("nct", "appoggiatura", "an accented non-chord tone reached by leap and resolved by step", ["A leap up to F that falls to E over a C chord."]),
        ("nct", "escape tone", "a non-chord tone reached by step and left by leap in the other direction", ["D–E–C over C chords, stepping up then leaping down."]),
        ("nct", "pedal point", "a sustained note, usually in the bass, while harmonies change above it", ["A long low G under several chords."]),
        ("fun", "deceptive progression", "V moving to vi instead of I", ["G7 to A minor in C major."]),
        ("fun", "circle-of-fifths progression", "roots falling by fifths, such as vi–ii–V–I", ["A minor, D minor, G, C."]),
        ("fun", "secondary dominant", "a dominant chord of a chord other than the tonic, written V/x", ["D major leading to G in C major (V/V)."]),
        ("fun", "tonicization", "briefly treating a chord other than I as a temporary tonic", ["A V/V moving to V."]),
        ("fun", "modulation", "a lasting change of key", ["The second theme settles in the dominant key."]),
        ("fun", "pivot chord", "a chord shared by two keys that links a modulation", ["A minor is vi in C and ii in G."]),
        ("fun", "closely related key", "a key whose signature differs by no more than one accidental", ["G major and E minor are close to C major."])],
    6: [("mot", "motive", "a short, recognizable musical idea", ["The four-note opening of a symphony."]),
        ("mot", "sequence", "a pattern repeated at a higher or lower pitch level", ["The same figure starts on C, then D, then E."]),
        ("mot", "melodic inversion", "a melody turned upside down, with directions reversed", ["Up a third becomes down a third."]),
        ("mot", "retrograde", "a melody played backward", ["C–D–G becomes G–D–C."]),
        ("mot", "augmentation", "a melody with lengthened note values", ["Quarter notes become half notes."]),
        ("mot", "diminution", "a melody with shortened note values", ["Half notes become quarter notes."]),
        ("mot", "fragmentation", "using only part of a motive", ["Only the first two notes of the theme are repeated."]),
        ("mot", "conjunct motion", "a melody moving mostly by step", ["A scale-like line."]),
        ("mot", "disjunct motion", "a melody moving mostly by leap", ["A line that jumps by fourths and sixths."]),
        ("mot", "syncopation", "accents on weak beats or off the beat", ["A tied note across the bar line."]),
        ("mot", "hemiola", "a shift that makes two bars of triple meter sound like three bars of duple", ["Three half notes across two bars of 3/4."]),
        ("mot", "anacrusis", "a pickup note or notes before the first full measure", ["A melody that begins on beat four."])],
    8: [("frm", "binary form", "two sections, AB, each often repeated", ["A Baroque dance with two repeated halves."]),
        ("frm", "rounded binary form", "binary form in which the opening returns at the end of the second section", ["A || B A′"]),
        ("frm", "ternary form", "three sections, ABA", ["A minuet and trio with the minuet repeated."]),
        ("frm", "rondo form", "a returning refrain alternating with episodes, such as ABACA", ["A finale in which the main tune keeps coming back."]),
        ("frm", "strophic form", "the same music repeated for each verse of a song", ["A hymn with four verses sung to one tune."]),
        ("frm", "through-composed form", "a song with new music for each section of text", ["A ballad whose music changes with the story."]),
        ("frm", "theme and variations", "a theme followed by altered versions of it", ["A tune decorated in a new way each time."]),
        ("frm", "twelve-bar blues", "a 12-bar pattern built on I, IV and V", ["I–I–I–I–IV–IV–I–I–V–IV–I–I."]),
        ("frm", "32-bar song form", "AABA, with each section eight bars long", ["A popular standard with a contrasting bridge."]),
        ("frm", "sonata form", "exposition, development and recapitulation", ["A first movement whose themes return in the tonic."]),
        ("frm", "fugue", "a contrapuntal piece built on a subject imitated in several voices", ["Bach’s keyboard fugues."]),
        ("tex", "whole-tone scale", "a scale of six notes, each a whole step apart", ["C–D–E–F♯–G♯–A♯."]),
        ("tex", "pentatonic scale", "a five-note scale such as C–D–E–G–A", ["The black keys of the piano."]),
        ("tex", "chromatic scale", "a scale of all twelve half steps", ["C–C♯–D–D♯ and so on."]),
        ("tex", "blues scale", "a scale with flatted third, fifth and seventh inflections", ["C–E♭–F–G♭–G–B♭."])],
}
T[7] = T[5][8:] + T[4][:3]

MAKERS = {"mt_interval": m_interval, "mt_build": m_build, "mt_invert": m_invert, "mt_semis": m_semis, "mt_cons": m_consonance,
          "mt_keysig": m_keysig, "mt_relative": m_relative, "mt_degree": m_degree, "mt_minorform": m_minorform,
          "mt_triad": m_triad, "mt_seventh": m_seventh, "mt_inversion": m_inversion, "mt_roman": m_roman,
          "mt_qinkey": m_quality_in_key, "mt_secondary": m_secondary, "mt_meter": m_meter, "mt_duration": m_duration,
          "mt_measure": m_measure, "mt_transpose": m_transpose, "mt_mode": m_mode, "mt_cadence": m_cadence, "mt_member": m_member, "mt_figured": m_figured, "mt_fifths": m_fifths}
for _u in T:
    MAKERS["mt_terms%d" % _u] = P.term_maker(_u, T[_u], lambda g: GN[g], {})
MAKERS["mt_all"] = P.term_maker(0, [r for u in T for r in T[u]], lambda g: GN[g], {})


def _f(*qa):
    return [{"q": q, "a": a} for q, a in qa]


TEXT = {
    "mt1": (body(["Pitches use seven letters, A to G, changed by sharps (♯, up a half step) and flats (♭, down a half step).",
                  "A <b>major scale</b> follows whole and half steps W W H W W W H. The <b>key signature</b> collects its sharps (F C G D A E B) or flats (B E A D G C F).",
                  "<b>Meter</b> groups beats: simple meters divide the beat in two, compound meters in three (6/8 has two dotted-quarter beats)."],
                 [("How many sharps are in E major?", ["E F♯ G♯ A B C♯ D♯ E", "Sharps: F, C, G, D"], "4 sharps")],
                 ["Counting the time signature’s top number as the number of beats in 6/8 (it has two beats).", "Writing the sharps out of order.",
                  "Forgetting that E–F and B–C are already half steps."]),
            _f(("How do I find a major key from its sharps?", "Go up a half step from the last sharp: four sharps end with D♯, so the key is E major."),
               ("How do I find a major key from its flats?", "The second-to-last flat names the key: B♭, E♭, A♭ gives E♭ major. One flat is F major."))),
    "mt2": (body(["Every major key has a <b>relative minor</b> on its sixth degree with the same signature (C major and A minor).",
                  "Minor has three forms: <b>natural</b>, <b>harmonic</b> (raised 7) and <b>melodic</b> (raised 6 and 7 going up).",
                  "Name an <b>interval</b> by counting letters (the number) and then half steps (the quality: perfect, major, minor, augmented, diminished)."],
                 [("What is the interval from E up to C?", ["Letters E F G A B C: a sixth", "8 half steps"], "Minor sixth")],
                 ["Counting half steps first and getting the number wrong (G♯ and A♭ give different intervals).", "Raising the sixth in harmonic minor.",
                  "Mixing up relative keys (same signature) and parallel keys (same tonic)."]),
            _f(("What happens when you invert an interval?", "The numbers add to nine and the quality flips: a major third becomes a minor sixth; perfect stays perfect."),
               ("Why does harmonic minor raise the seventh?", "It creates a leading tone a half step below the tonic, giving a major V chord that pulls strongly home."))),
    "mt3": (body(["A <b>triad</b> stacks two thirds: major (M3 + m3), minor (m3 + M3), diminished (two m3) or augmented (two M3).",
                  "<b>Seventh chords</b> add a seventh: major seventh, dominant seventh, minor seventh, half-diminished and fully diminished.",
                  "Inversions depend on the bass: triads 5/3, 6, 6/4; seventh chords 7, 6/5, 4/3, 4/2."],
                 [("Name the chord B–D–F–A.", ["B–D minor third, B–F diminished fifth", "B–A minor seventh"], "Half-diminished seventh")],
                 ["Naming the chord from its lowest note instead of its root.", "Calling a half-diminished chord fully diminished.",
                  "Using 6/4 for a first-inversion triad."]),
            _f(("How do I find the root of a chord?", "Rearrange the notes into stacked thirds; the bottom note of the stack is the root."),
               ("What does 4/2 mean?", "A seventh chord with the seventh in the bass (third inversion)."))),
    "mt4": (body(["Chords have <b>functions</b>: tonic (I, vi), predominant (IV, ii) and dominant (V, vii°). Progressions usually move T – PD – D – T.",
                  "<b>Cadences</b> end phrases: authentic (V–I), plagal (IV–I), half (ending on V) and deceptive (V–vi).",
                  "Four-part writing keeps voices in range, avoids parallel fifths and octaves, and resolves tendency tones."],
                 [("In G major, a phrase ends D–F♯–A to E–G–B. What cadence is it?", ["D major is V, E minor is vi"], "Deceptive cadence")],
                 ["Calling V–I plagal.", "Doubling the leading tone.", "Ignoring the soprano note when deciding perfect versus imperfect authentic."]),
            _f(("What is the difference between a perfect and an imperfect authentic cadence?", "A PAC has V and I in root position with the tonic in the soprano; otherwise it is imperfect."),
               ("Why are parallel fifths avoided?", "They make two voices sound like one and weaken the independence of the parts in common-practice style."))),
    "mt5": (body(["<b>Nonchord tones</b> decorate a line: passing and neighbor tones move by step; suspensions are held and resolve down.",
                  "Strong progressions often fall by fifths (vi–ii–V–I). V moving to vi is deceptive.",
                  "The cadential six-four (I6/4) acts as a dominant: I6/4–V–I."],
                 [("A held C over a G chord falls to B. What is it?", ["Held from the previous chord", "Resolves down by step"], "Suspension (4–3)")],
                 ["Confusing a passing tone with a neighbor tone.", "Calling a suspension that resolves up a suspension (it is a retardation).",
                  "Treating a cadential six-four as tonic function."]),
            _f(("How are suspensions labeled?", "By the intervals above the bass before and after resolution: 4–3, 7–6, 9–8 and 2–3 in the bass."),
               ("What is a pedal point?", "A note sustained, usually in the bass, while harmonies change above it."))),
    "mt6": (body(["Composers develop a <b>motive</b> by sequence, inversion, retrograde, augmentation, diminution and fragmentation.",
                  "Melodies move by step (conjunct) or leap (disjunct), and rhythm adds interest with syncopation and hemiola.",
                  "Phrases join into <b>periods</b>: an antecedent with a weaker cadence and a consequent with a stronger one."],
                 [("A melody C–E–G returns as C–A–F. What happened?", ["C up to E is up a third; C down to A is down a third", "E up to G becomes A down to F"], "Melodic inversion")],
                 ["Mixing up inversion (upside down) with retrograde (backward).", "Calling any repetition a sequence (it must move to a new pitch level).",
                  "Thinking a parallel period must have identical endings."]),
            _f(("What is a hemiola?", "A rhythmic shift in which two bars of triple meter are grouped like three bars of duple meter, common before cadences."),
               ("What is an anacrusis?", "A pickup: one or more notes before the first strong beat."))),
    "mt7": (body(["A <b>secondary dominant</b> is the V or V7 of a chord other than I, written V/V, V7/IV and so on.",
                  "Its root is a perfect fifth above the target, and it usually adds an accidental (the leading tone of the target).",
                  "Secondary leading-tone chords (vii°7/x) work the same way, a half step below the target."],
                 [("In C major, spell V7/V.", ["V is G", "The dominant of G is D: D–F♯–A–C"], "D–F♯–A–C")],
                 ["Building the chord a fifth below the target.", "Forgetting the raised third (F♯ in V/V of C major).",
                  "Writing V/vii°, which is not used because vii° is not a stable target."]),
            _f(("How do I recognize a secondary dominant?", "Look for a major or dominant-seventh chord with an accidental that resolves down a fifth to a diatonic chord."),
               ("What is a pivot chord?", "A chord that belongs to both the old and the new key, used to begin a modulation."))),
    "mt8": (body(["The church <b>modes</b> rotate the major scale: Dorian (raised 6), Phrygian (lowered 2), Lydian (raised 4), Mixolydian (lowered 7).",
                  "Common <b>forms</b> include binary, rounded binary, ternary, rondo, strophic, through-composed and theme and variations.",
                  "Other scales: pentatonic, whole-tone, chromatic and blues."],
                 [("Which mode is D–E–F–G–A–B–C–D?", ["White keys from D", "Minor with a raised sixth"], "Dorian")],
                 ["Treating any minor-sounding scale as Aeolian.", "Mixing up strophic and through-composed.",
                  "Calling ABA binary form."]),
            _f(("How do I name a mode quickly?", "Find the major key whose notes it uses, then note which degree it starts on: degree 2 Dorian, 3 Phrygian, 4 Lydian, 5 Mixolydian, 6 Aeolian, 7 Locrian."),
               ("What is rounded binary form?", "A two-part form in which the opening material returns at the end of the second part: ||: A :||: B A′ :||."))),
}
