# -*- coding: utf-8 -*-
"""
Extra JEE Main / NEET chemistry makers (fn(R, lv) -> item) for in_exam, for the units whose NCERT chapters have few
questions: atomic structure, periodicity, chemical bonding, redox, hydrocarbons, p-block, d- and f-block and
coordination compounds. Data are standard values (atomic numbers, configurations, oxidation states, hybridisation).
M[name] = [(weight, maker)].
"""
import math
from uk_alsci import nf, nq, tq

SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
SUP = str.maketrans("0123456789+-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻")


def N(q, v, ws, unit, e, sf=3):
    u = (" " + unit) if unit and unit[0] not in "°%" else unit
    return nq(q, v, [w for w in ws if w is not None], u, e, sf)


def n(x):
    return nf(x)


# ------------------------------------------------------------------ elements
SYM = ["", "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne", "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K", "Ca",
       "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn", "Ga", "Ge", "As", "Se", "Br", "Kr", "Rb", "Sr"]
ORDER = ["1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p", "5s"]
CAP = {"s": 2, "p": 6, "d": 10}


def config(Z):
    out = []
    left = Z
    for o in ORDER:
        c = min(CAP[o[1]], left)
        if c:
            out.append([o, c])
        left -= c
        if not left:
            break
    if Z in (24, 29):   # Cr and Cu: half-filled / full 3d
        for x in out:
            if x[0] == "4s":
                x[1] = 1
            if x[0] == "3d":
                x[1] += 1
    return out


def cfg_s(cf, short=True):
    s = " ".join("%s%s" % (o, str(c).translate(SUP)) for o, c in sorted(cf, key=lambda x: ("1s 2s 2p 3s 3p 3d 4s 4p 5s".split().index(x[0]))))
    if short:
        for core, nm in [("1s² 2s² 2p⁶ 3s² 3p⁶", "[Ar]"), ("1s² 2s² 2p⁶", "[Ne]"), ("1s²", "[He]")]:
            if s.startswith(core + " "):
                return nm + s[len(core):]
    return s


def ion_cfg(Z, q):
    cf = [list(x) for x in config(Z)]
    for _ in range(q):
        for o in ("4p", "4s", "3d", "3p", "3s", "2p", "2s", "1s"):
            x = [y for y in cf if y[0] == o and y[1] > 0]
            if x:
                x[0][1] -= 1
                break
    return [x for x in cf if x[1] > 0]


def unpaired(cf):
    u = 0
    for o, c in cf:
        orbs = {"s": 1, "p": 3, "d": 5}[o[1]]
        u += c if c <= orbs else 2 * orbs - c
    return u


def ch_config(R, lv):
    k = R.choice(["atom", "ion", "unp", "qn"])
    if k == "atom":
        Z = R.randint(3, 36)
        right = cfg_s(config(Z))
        ws = {cfg_s(config(Z - 1)), cfg_s(config(Z + 1))}
        if Z in (24, 29):
            alt = config(Z)
            alt = [[o, (2 if o == "4s" else c - 1 if o == "3d" else c)] for o, c in alt]
            ws.add(cfg_s(alt))
        if Z > 20:
            wrong = [[o, c] for o, c in config(Z) if o != "4s"]
            d = [x for x in wrong if x[0] == "3d"]
            if d:
                d[0][1] += 2 if Z not in (24, 29) else 1
            ws.add(cfg_s(wrong))
        ws.add(cfg_s(config(Z + 2)))
        ws.discard(right)
        return tq("What is the ground-state electronic configuration of %s (Z = %d)?" % (SYM[Z], Z), right, sorted(ws)[:3] if len(ws) >= 3 else sorted(ws) + [cfg_s(config(Z - 2))],
                  "Fill 1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p in order%s: <b>%s</b>." % ("; Cr and Cu take 4s¹ for a half-filled or full 3d" if Z in (24, 29) else "", right))
    if k == "ion":
        Z, q = R.choice([(26, 2), (26, 3), (25, 2), (24, 3), (29, 1), (29, 2), (27, 2), (28, 2), (30, 2), (22, 2), (22, 3), (23, 3), (21, 3), (27, 3), (25, 3), (24, 2)])
        right = cfg_s(ion_cfg(Z, q))
        wrong1 = [list(x) for x in config(Z)]
        for _ in range(q):
            x = [y for y in wrong1 if y[0] == "3d" and y[1] > 0] or [y for y in wrong1 if y[0] == "4s" and y[1] > 0]
            x[0][1] -= 1
        ws = {cfg_s([x for x in wrong1 if x[1]]), cfg_s(ion_cfg(Z, q - 1)) if q > 1 else cfg_s(config(Z)), cfg_s(ion_cfg(Z, q + 1))}
        ws.discard(right)
        return tq("What is the electronic configuration of %s%s (Z = %d)?" % (SYM[Z], ("%d+" % q if q > 1 else "+").translate(SUP), Z), right, sorted(ws),
                  "Remove 4s electrons before 3d: <b>%s</b>." % right)
    if k == "unp":
        Z, q = R.choice([(26, 2), (26, 3), (25, 2), (24, 3), (29, 1), (29, 2), (27, 2), (28, 2), (30, 2), (22, 3), (23, 3), (21, 3), (27, 3), (23, 2), (24, 2), (22, 2), (26, 0), (24, 0), (29, 0), (25, 0), (7, 0), (8, 0), (15, 0), (16, 0)])
        u = unpaired(ion_cfg(Z, q))
        mu = math.sqrt(u * (u + 2))
        nm = SYM[Z] + (("%d+" % q if q > 1 else "+").translate(SUP) if q else "")
        if R.random() < 0.5 or not u:
            return N("How many unpaired electrons does %s (Z = %d) have in its ground state?" % (nm, Z), u, [u + 1, abs(u - 1) if u != 1 else 3, u + 2], "",
                     "%s: %s, so <b>%d</b> unpaired." % (nm, cfg_s(ion_cfg(Z, q)), u))
        return N("What is the spin-only magnetic moment of %s (Z = %d)?" % (nm, Z), mu, [math.sqrt((u + 1) * (u + 3)), math.sqrt(abs(u - 1) * (u + 1)) if u > 1 else 2.83, u * 1.0 if u > 1 else 3.87], "BM",
                 "%d unpaired electrons: μ = √(n(n + 2)) = √%d = <b>%s BM</b>." % (u, u * (u + 2), n(mu)))
    nn = R.randint(1, 6)
    l = R.randint(0, min(nn - 1, 3))
    name = "spdf"[l]
    kk = R.choice(["orb", "e", "rad", "ang"])
    if kk == "orb":
        return N("How many orbitals are there in the %d%s subshell?" % (nn, name), 2 * l + 1, [2 * (2 * l + 1), l + 1, 2 * l if l else 3], "",
                 "A subshell with l = %d has 2l + 1 = <b>%d</b> orbitals." % (l, 2 * l + 1))
    if kk == "e":
        return N("What is the greatest number of electrons in the shell n = %d?" % nn, 2 * nn * nn, [nn * nn, 2 * nn, 8 if nn != 2 else 18], "", "2n² = <b>%d</b>." % (2 * nn * nn))
    if kk == "rad":
        return N("How many radial nodes does a %d%s orbital have?" % (nn, name), nn - l - 1, [nn - 1, l, nn - l], "", "Radial nodes = n − l − 1 = %d − %d − 1 = <b>%d</b>." % (nn, l, nn - l - 1))
    return N("How many nodes in all (radial + angular) does a %d%s orbital have?" % (nn, name), nn - 1, [nn - l - 1 if l else nn, l if l != nn - 1 else nn, nn + 1], "",
             "Total nodes = n − 1 = <b>%d</b> (radial %d, angular %d)." % (nn - 1, nn - l - 1, l))


def ch_quantum(R, lv):
    k = R.choice(["wave", "photon", "debroglie", "bohr", "mole", "unc"])
    if k == "wave":
        lam = R.randint(100, 900)
        E = 6.626e-34 * 3e8 / (lam * 1e-9)
        return N("What is the energy of a photon of wavelength %d nm? (h = 6.626 × 10<sup>−34</sup> J s, c = 3 × 10⁸ m/s)" % lam, E, [6.626e-34 * lam * 1e-9 / 3e8, 6.626e-34 * 3e8 / lam, E * 1e3], "J", "E = hc/λ = <b>%s J</b>." % n(E))
    if k == "photon":
        f = R.randint(2, 99) / 10 * 1e14
        E = 6.626e-34 * f
        return N("What is the energy of a photon of frequency %s Hz? (h = 6.626 × 10<sup>−34</sup> J s)" % n(f), E, [6.626e-34 / f, E / 1.6e-19, f / 6.626e-34], "J", "E = hf = <b>%s J</b>." % n(E))
    if k == "debroglie":
        m, v = R.choice([(9.1e-31, "an electron"), (1.67e-27, "a proton")]), R.randint(1, 300) * 1e4
        lam = 6.626e-34 / (m[0] * v)
        return N("What is the de Broglie wavelength of %s (m = %s kg) moving at %s m/s? (h = 6.626 × 10<sup>−34</sup> J s)" % (m[1], n(m[0]), n(v)), lam, [6.626e-34 * m[0] * v, m[0] * v / 6.626e-34, 6.626e-34 / (m[0] * v * v)], "m",
                 "λ = h/mv = <b>%s m</b>." % n(lam))
    if k == "mole":
        lam = R.randint(100, 900)
        E = 6.022e23 * 6.626e-34 * 3e8 / (lam * 1e-9) / 1000
        return N("What is the energy of one mole of photons of wavelength %d nm? (h = 6.626 × 10<sup>−34</sup> J s, c = 3 × 10⁸ m/s, N<sub>A</sub> = 6.022 × 10²³)" % lam, E,
                 [E / 6.022e23 * 1000, E * 1000, E / 2], "kJ/mol", "E = N<sub>A</sub>hc/λ = <b>%s kJ/mol</b>." % n(E))
    if k == "unc":
        dx = R.randint(1, 99) / 10
        m = 9.1e-31
        dv = 6.626e-34 / (4 * math.pi * m * dx * 1e-10)
        return N("The position of an electron is known to within %s Å. What is the least uncertainty in its velocity? (h = 6.626 × 10<sup>−34</sup> J s, m = 9.1 × 10<sup>−31</sup> kg)" % n(dx), dv,
                 [6.626e-34 / (m * dx * 1e-10), 6.626e-34 / (4 * math.pi * m * dx * 1e-9), 6.626e-34 / (2 * math.pi * m * dx * 1e-10)], "m/s", "Δx · mΔv ≥ h/4π, so Δv = h/(4πmΔx) = <b>%s m/s</b>." % n(dv))
    n1 = R.randint(1, 5)
    n2 = R.randint(n1 + 1, n1 + 6)
    E = 2.18e-18 * (1 / n1 ** 2 - 1 / n2 ** 2)
    return N("How much energy is given out when the electron of a hydrogen atom falls from n = %d to n = %d? (E<sub>n</sub> = −2.18 × 10<sup>−18</sup>/n² J)" % (n2, n1), E, [2.18e-18 * (1 / n1 - 1 / n2), 2.18e-18 / n2 ** 2, 2.18e-18 * (1 / n1 ** 2 + 1 / n2 ** 2)], "J",
             "ΔE = 2.18 × 10<sup>−18</sup>(1/%d² − 1/%d²) = <b>%s J</b>." % (n1, n2, n(E)))


# ------------------------------------------------------------------ periodicity
IE1 = {"Li": 520, "Be": 899, "B": 801, "C": 1086, "N": 1402, "O": 1314, "F": 1681, "Ne": 2081, "Na": 496, "Mg": 738, "Al": 578, "Si": 787, "P": 1012, "S": 1000, "Cl": 1251, "Ar": 1521,
       "K": 419, "Ca": 590, "Rb": 403, "Sr": 550}
RAD = {"Li": 152, "Be": 111, "B": 88, "C": 77, "N": 74, "O": 66, "F": 64, "Na": 186, "Mg": 160, "Al": 143, "Si": 117, "P": 110, "S": 104, "Cl": 99, "K": 231, "Ca": 197, "Rb": 244, "Sr": 215, "Br": 114, "I": 133}
EN = {"H": 2.1, "Li": 1.0, "Be": 1.5, "B": 2.0, "C": 2.5, "N": 3.0, "O": 3.5, "F": 4.0, "Na": 0.9, "Mg": 1.2, "Al": 1.5, "Si": 1.8, "P": 2.1, "S": 2.5, "Cl": 3.0, "K": 0.8, "Ca": 1.0, "Br": 2.8, "I": 2.5, "Rb": 0.8}
GROUPS = {"alkali metals": ["Li", "Na", "K", "Rb", "Cs"], "alkaline earth metals": ["Be", "Mg", "Ca", "Sr", "Ba"], "halogens": ["F", "Cl", "Br", "I"], "noble gases": ["He", "Ne", "Ar", "Kr", "Xe"],
          "chalcogens": ["O", "S", "Se", "Te"], "group 15 elements (pnictogens)": ["N", "P", "As", "Sb", "Bi"], "group 13 elements": ["B", "Al", "Ga", "In", "Tl"], "group 14 elements": ["C", "Si", "Ge", "Sn", "Pb"]}


def ch_period(R, lv):
    k = R.choice(["ie", "rad", "en", "ie", "block"])
    data, word, big = {"ie": (IE1, "first ionisation enthalpy", True), "rad": (RAD, "atomic radius", True), "en": (EN, "electronegativity (Pauling)", True)}.get(k, (None, None, None))
    if k == "block":
        Z = R.randint(1, 38)
        cf = config(Z)
        last = [o for o, c in cf][-1][1]
        blk = "%s-block" % last
        per = max(int(o[0]) for o, c in cf if o[1] != "d")
        right = "period %d, %s" % (per, blk)
        ws = ["period %d, %s" % (per + 1, blk), "period %d, %s" % (per, "d-block" if last != "d" else "s-block"), "period %d, %s" % (per - 1 if per > 1 else 3, blk)]
        return tq("In which period and block is the element with Z = %d?" % Z, right, ws, "%s: %s, so <b>%s</b>." % (SYM[Z], cfg_s(cf), right))
    els = R.sample(sorted(data), 4)
    vals = [data[e] for e in els]
    if len(set(vals)) < 4:
        return None
    hi = R.random() < 0.5
    pick = els[vals.index(max(vals) if hi else min(vals))]
    ws = [e for e in els if e != pick]
    return tq("Which of these has the %s %s: %s?" % ("highest" if hi else "lowest", word, ", ".join(els)), pick, ws,
              "Values: %s. So <b>%s</b>." % (", ".join("%s %s" % (e, n(data[e])) for e in els), pick))


# ------------------------------------------------------------------ chemical bonding
SHAPES = [("CH₄", "sp³", "tetrahedral", 109.5, 0), ("NH₃", "sp³", "trigonal pyramidal", 107, 1), ("H₂O", "sp³", "bent", 104.5, 2), ("BF₃", "sp²", "trigonal planar", 120, 0),
          ("BeCl₂", "sp", "linear", 180, 0), ("CO₂", "sp", "linear", 180, 0), ("PCl₅", "sp³d", "trigonal bipyramidal", 90, 0), ("SF₆", "sp³d²", "octahedral", 90, 0),
          ("SF₄", "sp³d", "see-saw", 90, 1), ("ClF₃", "sp³d", "T-shaped", 90, 2), ("XeF₂", "sp³d", "linear", 180, 3), ("XeF₄", "sp³d²", "square planar", 90, 2),
          ("BrF₅", "sp³d²", "square pyramidal", 90, 1), ("SO₂", "sp²", "bent", 119, 1), ("NH₄⁺", "sp³", "tetrahedral", 109.5, 0), ("H₃O⁺", "sp³", "trigonal pyramidal", 107, 1),
          ("C₂H₄", "sp²", "trigonal planar about each C", 120, 0), ("C₂H₂", "sp", "linear", 180, 0), ("SiCl₄", "sp³", "tetrahedral", 109.5, 0), ("PCl₃", "sp³", "trigonal pyramidal", 107, 1),
          ("SO₃", "sp²", "trigonal planar", 120, 0), ("NO₂⁻", "sp²", "bent", 115, 1), ("CO₃²⁻", "sp²", "trigonal planar", 120, 0), ("XeO₃", "sp³", "trigonal pyramidal", 103, 1),
          ("IF₇", "sp³d³", "pentagonal bipyramidal", 72, 0), ("ICl₄⁻", "sp³d²", "square planar", 90, 2), ("I₃⁻", "sp³d", "linear", 180, 3), ("BCl₃", "sp²", "trigonal planar", 120, 0)]
MO = [("H₂", 2), ("H₂⁺", 1), ("He₂⁺", 3), ("Li₂", 6), ("B₂", 10), ("C₂", 12), ("N₂", 14), ("N₂⁺", 13), ("O₂", 16), ("O₂⁺", 15), ("O₂⁻", 17), ("O₂²⁻", 18), ("F₂", 18), ("NO", 15), ("CO", 14), ("CN⁻", 14), ("NO⁺", 14)]


def mo_bo(ne):
    """bond order and unpaired electrons for a homonuclear-type diatomic with ne electrons (σ2p above π2p for ne > 14)"""
    fill_lo = ["s1s", "s*1s", "s2s", "s*2s"]
    if ne <= 14:
        seq = fill_lo + ["pi", "s2p", "pi*", "s*2p"]
    else:
        seq = fill_lo + ["s2p", "pi", "pi*", "s*2p"]
    cap = {"pi": 4, "pi*": 4}
    b = a = 0
    left = ne
    unp = 0
    for o in seq:
        c = min(cap.get(o, 2), left)
        left -= c
        if "*" in o:
            a += c
        else:
            b += c
        if o in ("pi", "pi*"):
            unp += c if c <= 2 else 4 - c
        elif c == 1:
            unp += 1
    return (b - a) / 2, unp


def ch_bond(R, lv):
    k = R.choice(["hyb", "shape", "lp", "bo", "mag", "bo"])
    if k in ("hyb", "shape", "lp"):
        f, h, s, ang, lp = R.choice(SHAPES)
        if k == "hyb":
            ws = sorted({x[1] for x in SHAPES} - {h})
            R.shuffle(ws)
            return tq("What is the hybridisation of the central atom in %s?" % f, h, ws, "%s: %s, %s." % (f, h, s))
        if k == "shape":
            ws = sorted({x[2] for x in SHAPES if x[2] != s and x[1] == h} | {x[2] for x in SHAPES if x[2] != s and R.random() < 0.3})
            R.shuffle(ws)
            return tq("What is the shape of %s?" % f, s, ws, "%s has %s hybridisation with %d lone pair%s on the central atom: <b>%s</b>." % (f, h, lp, "" if lp == 1 else "s", s))
        return N("How many lone pairs are there on the central atom of %s?" % f, lp, [lp + 1, abs(lp - 1) if lp else 2, lp + 2], "", "%s is %s: <b>%d</b> lone pair%s on the central atom." % (f, s, lp, "" if lp == 1 else "s"))
    sp, ne = R.choice(MO)
    bo, unp = mo_bo(ne)
    if k == "bo":
        return N("Using molecular orbital theory, what is the bond order of %s?" % sp, bo, [bo + 0.5, bo - 0.5 if bo > 0.5 else 2, bo + 1, ne / 2], "",
                 "%s has %d electrons; bond order = ½(N<sub>b</sub> − N<sub>a</sub>) = <b>%s</b>." % (sp, ne, n(bo)))
    return tq("According to molecular orbital theory, is %s paramagnetic or diamagnetic?" % sp, "paramagnetic, %d unpaired electron%s" % (unp, "" if unp == 1 else "s") if unp else "diamagnetic, no unpaired electrons",
              ["paramagnetic, %d unpaired electrons" % (unp + 2), "diamagnetic, no unpaired electrons" if unp else "paramagnetic, 2 unpaired electrons", "paramagnetic, %d unpaired electron%s" % (unp + 1, "" if unp + 1 == 1 else "s")],
              "%s has %d electrons and <b>%d</b> unpaired." % (sp, ne, unp))


POLAR = {"H₂O": 1, "NH₃": 1, "CO₂": 0, "CH₄": 0, "BF₃": 0, "HCl": 1, "CCl₄": 0, "CHCl₃": 1, "SO₂": 1, "BeCl₂": 0, "PCl₅": 0, "SF₆": 0, "H₂S": 1, "NF₃": 1,
         "XeF₄": 0, "SF₄": 1, "ClF₃": 1, "C₆H₆": 0, "CH₂Cl₂": 1, "SO₃": 0, "HF": 1, "BCl₃": 0, "PCl₃": 1, "CS₂": 0, "XeF₂": 0, "O₃": 1, "CH₃Cl": 1, "SiF₄": 0}
SIGPI = [("N₂", 1, 2), ("CO₂", 2, 2), ("HCN", 2, 2), ("C₂H₄", 5, 1), ("C₂H₂", 3, 2), ("C₆H₆ (benzene)", 12, 3), ("O₂", 1, 1), ("CH₄", 4, 0), ("C₂H₆", 7, 0), ("HCHO", 3, 1),
         ("CH₃COOH", 7, 1), ("C₃H₄ (propyne)", 6, 2), ("CH₂=CH–CN (acrylonitrile)", 6, 3), ("C₄H₆ (buta-1,3-diene)", 9, 2), ("H₂SO₄", 6, 2), ("SO₃", 3, 3), ("CH₃CN", 5, 2), ("CO", 1, 2)]


def ch_bond2(R, lv):
    k = R.choice(["angle", "bo", "para", "dip", "sp", "same"])
    if k == "angle":
        xs = R.sample(SHAPES, 4)
        angs = [x[3] for x in xs]
        if len(set(angs)) < 4:
            return None
        lo = R.random() < 0.5
        pick = xs[angs.index(min(angs) if lo else max(angs))]
        return tq("Which of these has the %s bond angle at the central atom: %s?" % ("smallest" if lo else "largest", ", ".join(x[0] for x in xs)), pick[0], [x[0] for x in xs if x != pick],
                  "Bond angles: %s. So <b>%s</b>." % (", ".join("%s about %s°" % (x[0], n(x[3])) for x in xs), pick[0]))
    if k in ("bo", "para"):
        xs = R.sample(MO, 4)
        bos = [mo_bo(e) for _, e in xs]
        if k == "bo":
            b = [x[0] for x in bos]
            if len(set(b)) < 4:
                return None
            hi = R.random() < 0.5
            pick = xs[b.index(max(b) if hi else min(b))][0]
            return tq("According to molecular orbital theory, which of these has the %s bond order: %s?" % ("highest" if hi else "lowest", ", ".join(x[0] for x in xs)), pick, [x[0] for x in xs if x[0] != pick],
                      "Bond orders: %s. So <b>%s</b>." % (", ".join("%s %s" % (x[0], n(bo[0])) for x, bo in zip(xs, bos)), pick))
        par = [x[0] for x, bo in zip(xs, bos) if bo[1]]
        dia = [x[0] for x, bo in zip(xs, bos) if not bo[1]]
        want = R.random() < 0.5
        good, bad = (par, dia) if want else (dia, par)
        if len(good) != 1:
            return None
        return tq("According to molecular orbital theory, which one of these is %s: %s?" % ("paramagnetic" if want else "diamagnetic", ", ".join(x[0] for x in xs)), good[0], bad,
                  "Unpaired electrons: %s. Only <b>%s</b> is %s." % (", ".join("%s %d" % (x[0], bo[1]) for x, bo in zip(xs, bos)), good[0], "paramagnetic" if want else "diamagnetic"))
    if k == "dip":
        ks = sorted(POLAR)
        want = R.random() < 0.5
        good = [x for x in ks if POLAR[x] == (0 if want else 1)]
        bad = [x for x in ks if POLAR[x] == (1 if want else 0)]
        g = R.choice(good)
        bs = R.sample(bad, 3)
        return tq("Which of these molecules has %s dipole moment: %s?" % ("zero" if want else "a non-zero", ", ".join(sorted([g] + bs))), g, bs,
                  "%s is %s, so its bond dipoles %s." % (g, "symmetrical" if want else "not symmetrical", "cancel" if want else "do not cancel"))
    if k == "sp":
        f, s_, p = R.choice(SIGPI)
        return tq("How many σ and π bonds are there in %s?" % f, "%d σ, %d π" % (s_, p), ["%d σ, %d π" % (s_ + p, p), "%d σ, %d π" % (s_, p + 1), "%d σ, %d π" % (max(s_ - p, 1), p + 2)],
                  "Every bond has one σ; each double bond adds one π and each triple bond two: <b>%d σ, %d π</b>." % (s_, p))
    xs = R.sample(SHAPES, 2)
    if xs[0][1] != xs[1][1]:
        others = [x for x in SHAPES if x[1] == xs[0][1] and x != xs[0]]
        if not others:
            return None
        xs[1] = R.choice(others)
    good = "%s and %s" % (xs[0][0], xs[1][0])
    bad = []
    for _ in range(30):
        a, b = R.sample(SHAPES, 2)
        if a[1] != b[1] and "%s and %s" % (a[0], b[0]) not in bad:
            bad.append("%s and %s" % (a[0], b[0]))
        if len(bad) == 3:
            break
    return tq("In which pair do both central atoms have the same hybridisation?", good, bad, "%s are both %s." % (good, xs[0][1]))


# ------------------------------------------------------------------ redox: oxidation numbers
OX = [("Mn", "KMnO₄", 7), ("Mn", "MnO₂", 4), ("Mn", "K₂MnO₄", 6), ("Mn", "MnSO₄", 2), ("Cr", "K₂Cr₂O₇", 6), ("Cr", "Cr₂O₃", 3), ("Cr", "CrO₄²⁻", 6), ("Cr", "CrO₅", 6),
      ("S", "H₂SO₄", 6), ("S", "SO₂", 4), ("S", "H₂S", -2), ("S", "Na₂S₂O₃", 2), ("S", "S₈", 0), ("S", "Na₂S₄O₆", 2.5), ("S", "H₂S₂O₈", 6),
      ("N", "HNO₃", 5), ("N", "NO₂", 4), ("N", "NH₃", -3), ("N", "N₂O", 1), ("N", "NH₂OH", -1), ("N", "N₂H₄", -2), ("N", "NaN₃", -1 / 3), ("N", "HNO₂", 3),
      ("Cl", "HClO₄", 7), ("Cl", "KClO₃", 5), ("Cl", "NaClO", 1), ("Cl", "Cl₂O₇", 7), ("Cl", "ClO₂", 4), ("Cl", "HCl", -1),
      ("P", "H₃PO₄", 5), ("P", "H₃PO₃", 3), ("P", "H₃PO₂", 1), ("P", "PH₃", -3), ("P", "P₄O₁₀", 5),
      ("Fe", "Fe₃O₄", 8 / 3), ("Fe", "K₄[Fe(CN)₆]", 2), ("Fe", "K₃[Fe(CN)₆]", 3), ("Fe", "Fe₂O₃", 3), ("O", "H₂O₂", -1), ("O", "OF₂", 2), ("O", "KO₂", -0.5), ("O", "Na₂O₂", -1),
      ("C", "CO₂", 4), ("C", "CH₄", -4), ("C", "CO", 2), ("C", "HCHO", 0), ("C", "C₃O₂", 4 / 3), ("Os", "OsO₄", 8), ("V", "V₂O₅", 5), ("U", "UO₂²⁺", 6), ("Xe", "XeO₃", 6), ("Xe", "XeF₄", 4),
      ("I", "KIO₃", 5), ("I", "IF₇", 7), ("Br", "KBrO₃", 5), ("Co", "[Co(NH₃)₆]Cl₃", 3), ("Ni", "Ni(CO)₄", 0), ("Pt", "[PtCl₆]²⁻", 4), ("Cu", "[Cu(NH₃)₄]SO₄", 2), ("H", "NaH", -1), ("H", "CaH₂", -1)]


def oxs(v):
    from fractions import Fraction as F
    f = F(v).limit_denominator(6)
    s = ("+" if f > 0 else "−" if f < 0 else "") + (str(abs(f.numerator)) if f.denominator == 1 else "%d/%d" % (abs(f.numerator), f.denominator))
    return s


def ch_ox(R, lv):
    el, f, v = R.choice(OX)
    ws = {oxs(w) for w in (v + 1, v - 1, -v, v + 2, v - 2) if w != v}
    ws = sorted(ws)
    R.shuffle(ws)
    return tq("What is the oxidation number of %s in %s?" % (el, f), oxs(v), ws, "The oxidation numbers in %s add up to its charge, which gives %s = <b>%s</b>." % (f, el, oxs(v)))


def ch_nf(R, lv):
    """n-factor and equivalent weight"""
    sp, M, nf_, med = R.choice([("KMnO₄", 158, 5, "acidic"), ("KMnO₄", 158, 3, "neutral"), ("KMnO₄", 158, 1, "strongly alkaline"), ("K₂Cr₂O₇", 294, 6, "acidic"),
                                ("H₂C₂O₄", 90, 2, "acidic (oxidised to CO₂)"), ("FeSO₄", 152, 1, "acidic (oxidised to Fe³⁺)"), ("H₂O₂", 34, 2, "acidic (as an oxidising agent)"),
                                ("Na₂S₂O₃", 158, 1, "reaction with iodine"), ("H₂SO₄", 98, 2, "full neutralisation"), ("H₃PO₄", 98, 3, "full neutralisation"), ("H₃PO₃", 82, 2, "neutralisation (dibasic)"),
                                ("Ca(OH)₂", 74, 2, "neutralisation"), ("Al(OH)₃", 78, 3, "neutralisation")])
    E = M / nf_
    return N("What is the equivalent mass of %s (M = %d g/mol) in %s?" % (sp, M, med), E, [M, M * nf_, M / (nf_ + 1)], "g", "n-factor = %d, so E = M/n = %d ÷ %d = <b>%s g</b>." % (nf_, M, nf_, n(E)))


# ------------------------------------------------------------------ hydrocarbons
ALK = ["meth", "eth", "prop", "but", "pent", "hex", "hept", "oct", "non", "dec"]
ISOMERS = {4: 2, 5: 3, 6: 5, 7: 9, 8: 18}


def formula(c, h, o=0, x=None):
    s = "C" + (str(c).translate(SUB) if c > 1 else "") + "H" + str(h).translate(SUB)
    if o:
        s += "O" + (str(o).translate(SUB) if o > 1 else "")
    return s


def ch_hc(R, lv):
    k = R.choice(["formula", "name", "o2", "dbe", "iso", "bonds", "mass"])
    c = R.randint(1, 10)
    fam = R.choice(["ane", "ene", "yne"]) if c > 1 else "ane"
    h = {"ane": 2 * c + 2, "ene": 2 * c, "yne": 2 * c - 2}[fam]
    nm = ALK[c - 1] + ({"ane": "ane", "ene": "-1-ene" if c > 3 else "ene", "yne": "-1-yne" if c > 3 else "yne"}[fam])
    if fam != "ane" and c > 3:
        nm = ALK[c - 1] + ("-1-ene" if fam == "ene" else "-1-yne")
    if k == "formula":
        ws = [formula(c, x) for x in (2 * c + 2, 2 * c, 2 * c - 2, 2 * c + 4) if x != h and x > 0]
        return tq("What is the molecular formula of %s?" % nm, formula(c, h), ws, "%s: C<sub>n</sub>H<sub>%s</sub> with n = %d gives <b>%s</b>." % (nm, {"ane": "2n+2", "ene": "2n", "yne": "2n−2"}[fam], c, formula(c, h)))
    if k == "name":
        ws = [ALK[c - 1] + s for s in ("ane", "ene", "yne") if s != fam] + [ALK[c] + fam if c < 10 else ALK[c - 2] + fam]
        ws = [w.replace("ene", "-1-ene" if c > 3 else "ene").replace("yne", "-1-yne" if c > 3 else "yne") if not w.endswith("ane") else w for w in ws]
        return tq("Which hydrocarbon has the molecular formula %s and is a straight chain with %s?" % (formula(c, h), {"ane": "only single bonds", "ene": "one C=C double bond at the end", "yne": "one C≡C triple bond at the end"}[fam]),
                  nm, [w for w in ws if w != nm], "%d carbons = %s-, family %s: <b>%s</b>." % (c, ALK[c - 1], fam, nm))
    if k == "o2":
        o2 = c + h / 4
        return N("How many moles of oxygen are needed to burn 1 mol of %s (%s) completely?" % (nm, formula(c, h)), o2, [c + h / 2, c, 2 * c + h / 4, (c + h / 4) * 2], "mol",
                 "C<sub>x</sub>H<sub>y</sub> + (x + y/4)O₂ → xCO₂ + (y/2)H₂O: %d + %d/4 = <b>%s mol</b>." % (c, h, n(o2)))
    if k == "dbe":
        cc = R.randint(2, 12)
        hh = R.randint(max(0, cc - 6), 2 * cc + 2)
        nn = R.randint(0, 2)
        xx = R.randint(0, 2)
        hh -= (hh + nn + xx) % 2 if (hh + nn + xx) % 2 else 0
        d = cc - (hh + xx) / 2 + nn / 2 + 1
        if d < 0 or d != int(d):
            return None
        fm = "C" + str(cc).translate(SUB) + "H" + str(hh).translate(SUB) + ("N" + (str(nn).translate(SUB) if nn > 1 else "") if nn else "") + ("Cl" + (str(xx).translate(SUB) if xx > 1 else "") if xx else "")
        return N("What is the degree of unsaturation (double bond equivalent) of %s?" % fm, int(d), [int(d) + 1, abs(int(d) - 1) if d != 1 else 3, int(cc - hh / 2 + 1) if int(cc - hh / 2 + 1) != d else int(d) + 2], "",
                 "DBE = C − (H + X)/2 + N/2 + 1 = %d − %s + %s + 1 = <b>%d</b>." % (cc, n((hh + xx) / 2), n(nn / 2), d))
    if k == "iso":
        cc = R.choice(sorted(ISOMERS))
        v = ISOMERS[cc]
        return N("How many structural isomers does the alkane %s (C%sH%s) have?" % (ALK[cc - 1] + "ane", str(cc).translate(SUB), str(2 * cc + 2).translate(SUB)), v, [v + 1, v - 1, v + 2], "",
                 "%s has <b>%d</b> structural (chain) isomers." % (formula(cc, 2 * cc + 2), v))
    if k == "bonds":
        sig = c - 1 + h
        pi = {"ane": 0, "ene": 1, "yne": 2}[fam]
        if R.random() < 0.5:
            return N("How many σ bonds are there in %s (%s, straight chain)?" % (nm, formula(c, h)), sig, [sig + pi, sig - 1, c + h], "", "C–C bonds %d + C–H bonds %d = <b>%d</b> σ bonds (plus %d π)." % (c - 1, h, sig, pi))
        return tq("How many σ and π bonds are there in %s (%s)?" % (nm, formula(c, h)), "%d σ, %d π" % (sig, pi), ["%d σ, %d π" % (sig + pi, pi), "%d σ, %d π" % (sig, pi + 1), "%d σ, %d π" % (sig - pi, 2 * pi if pi else 1)],
                  "Every bond has one σ; a double bond adds one π and a triple bond two: <b>%d σ, %d π</b>." % (sig, pi))
    M = 12 * c + h
    return N("What is the molar mass of %s (%s)? (C = 12, H = 1)" % (nm, formula(c, h)), M, [12 * c + 2 * h, 12 * c, 6 * c + h], "g/mol", "%d × 12 + %d × 1 = <b>%d g/mol</b>." % (c, h, M))


# ------------------------------------------------------------------ coordination compounds and d-block
CPLX = [("[Co(NH₃)₆]Cl₃", "Co", 27, 3, 6), ("[Fe(CN)₆]³⁻", "Fe", 26, 3, 6), ("[Fe(CN)₆]⁴⁻", "Fe", 26, 2, 6), ("[Ni(CO)₄]", "Ni", 28, 0, 4), ("[Cu(NH₃)₄]²⁺", "Cu", 29, 2, 4),
        ("[PtCl₄]²⁻", "Pt", 78, 2, 4), ("[Cr(H₂O)₆]³⁺", "Cr", 24, 3, 6), ("[Co(en)₃]³⁺", "Co", 27, 3, 6), ("[Fe(C₂O₄)₃]³⁻", "Fe", 26, 3, 6), ("[Ag(NH₃)₂]⁺", "Ag", 47, 1, 2),
        ("[Zn(NH₃)₄]²⁺", "Zn", 30, 2, 4), ("[CoCl₂(en)₂]⁺", "Co", 27, 3, 6), ("[Pt(NH₃)₂Cl₂]", "Pt", 78, 2, 4), ("[Mn(H₂O)₆]²⁺", "Mn", 25, 2, 6), ("K₄[Fe(CN)₆]", "Fe", 26, 2, 6),
        ("[Ni(CN)₄]²⁻", "Ni", 28, 2, 4), ("[NiCl₄]²⁻", "Ni", 28, 2, 4), ("[Co(NH₃)₅Cl]Cl₂", "Co", 27, 3, 6), ("[Cr(NH₃)₄Cl₂]Cl", "Cr", 24, 3, 6), ("[Fe(H₂O)₆]²⁺", "Fe", 26, 2, 6),
        ("[Ti(H₂O)₆]³⁺", "Ti", 22, 3, 6), ("[V(H₂O)₆]³⁺", "V", 23, 3, 6), ("[Co(NO₂)₆]³⁻", "Co", 27, 3, 6), ("[Fe(CO)₅]", "Fe", 26, 0, 5)]


def ch_coord(R, lv):
    f, m, Z, ox, cn = R.choice(CPLX)
    k = R.choice(["ox", "cn", "ean", "d"])
    if k == "ox":
        ws = sorted({oxs(w) for w in (ox + 1, ox - 1, ox + 2, cn, -ox) if w != ox} - {oxs(ox)})
        R.shuffle(ws)
        return tq("What is the oxidation state of %s in %s?" % (m, f), oxs(ox) if ox else "0", ws, "Ligand charges and the overall charge give %s = <b>%s</b>." % (m, oxs(ox) if ox else "0"))
    if k == "cn":
        return N("What is the coordination number of %s in %s?" % (m, f), cn, [cn // 2 if cn > 2 else 4, cn + 2, ox if ox and ox != cn else cn - 1], "",
                 "Count donor atoms (en and C₂O₄²⁻ are didentate): <b>%d</b>." % cn)
    if k == "ean":
        e = Z - ox + 2 * cn
        return N("What is the effective atomic number (EAN) of %s in %s? (Z = %d)" % (m, f, Z), e, [Z + 2 * cn, Z - ox + cn, Z + ox + 2 * cn], "", "EAN = Z − oxidation state + 2 × CN = %d − %d + %d = <b>%d</b>." % (Z, ox, 2 * cn, e))
    if Z > 36:
        return None
    d = Z - 18 - ox if Z > 20 else 0
    return N("How many d electrons does the metal ion have in %s?" % f, d, [d + 2, abs(d - 2), Z - 18 if Z - 18 != d else d + 1], "", "%s (Z = %d) in oxidation state %s: 3d<sup>%d</sup>, so <b>%d</b>." % (m, Z, oxs(ox) if ox else "0", d, d))


def L(*fs):
    return [(4.0, f) for f in fs]


M = {"atom": L(ch_config, ch_quantum, ch_quantum),
     "period": L(ch_period, ch_config),
     "bond": L(ch_bond, ch_bond2, ch_bond2),
     "redox": L(ch_ox, ch_nf),
     "hc": L(ch_hc, ch_hc),
     "coord": L(ch_coord, ch_config)}


# ------------------------------------------------------------------ organic: straight-chain names and reactions
PRE = ["meth", "eth", "prop", "but", "pent", "hex", "hept", "oct"]


def oname(fam, c):
    p = PRE[c - 1]
    if fam == "alkane":
        return p + "ane"
    if fam == "alkene":
        return p + ("ene" if c <= 3 else "-1-ene")
    if fam == "alkyne":
        return p + ("yne" if c <= 3 else "-1-yne")
    if fam == "alcohol":
        return p + ("anol" if c <= 2 else "an-1-ol")
    if fam == "aldehyde":
        return p + "anal"
    if fam == "acid":
        return p + "anoic acid"
    if fam == "amine":
        return p + ("anamine" if c <= 2 else "an-1-amine")
    if fam == "amide":
        return p + "anamide"
    if fam == "nitrile":
        return p + "anenitrile"
    if fam == "chloride":
        return ("chloro" if c <= 2 else "1-chloro") + p + "ane"
    if fam == "bromide":
        return ("bromo" if c <= 2 else "1-bromo") + p + "ane"
    if fam == "2-bromide":
        return "2-bromo" + p + "ane"
    if fam == "alcohol-2":
        return p + "an-2-ol"
    if fam == "iodide":
        return ("iodo" if c <= 2 else "1-iodo") + p + "ane"
    if fam == "ether":
        return ("methoxy" if c <= 2 else "1-methoxy") + p + "ane"


def cond(fam, c):
    """condensed formula of the straight-chain compound"""
    chain = lambda k: "CH₃" + "CH₂" * (k - 1) if k >= 1 else ""
    if fam == "alcohol":
        return (chain(c - 1) if c > 1 else "CH₃") + ("CH₂OH" if c > 1 else "OH").replace("CH₃OH", "CH₃OH")
    if fam == "aldehyde":
        return "HCHO" if c == 1 else chain(c - 1) + "CHO"
    if fam == "acid":
        return "HCOOH" if c == 1 else chain(c - 1) + "COOH"
    if fam == "amine":
        return chain(c) + "NH₂"
    if fam == "nitrile":
        return "HCN" if c == 1 else chain(c - 1) + "CN"
    if fam == "chloride":
        return chain(c) + "Cl"
    if fam == "amide":
        return "HCONH₂" if c == 1 else chain(c - 1) + "CONH₂"
    return None


RXN = [  # (from family, reagent, to family, carbon change, min C, what happens)
    ("alcohol", "PCC (pyridinium chlorochromate)", "aldehyde", 0, 1, "PCC stops the oxidation of a primary alcohol at the aldehyde"),
    ("alcohol", "acidified KMnO₄", "acid", 0, 2, "a strong oxidising agent takes a primary alcohol to the carboxylic acid"),
    ("aldehyde", "NaBH₄", "alcohol", 0, 1, "reduction of an aldehyde gives a primary alcohol"),
    ("acid", "soda lime (NaOH + CaO), heat", "alkane", -1, 2, "decarboxylation removes CO₂, so the chain is one carbon shorter"),
    ("amide", "Br₂ and NaOH (Hofmann bromamide degradation)", "amine", -1, 2, "the Hofmann reaction gives an amine with one carbon fewer"),
    ("nitrile", "LiAlH₄", "amine", 0, 2, "reduction of –C≡N gives –CH₂NH₂"),
    ("nitrile", "dilute acid, heat (hydrolysis)", "acid", 0, 2, "hydrolysis turns –CN into –COOH"),
    ("chloride", "alcoholic KCN", "nitrile", 1, 1, "CN⁻ replaces Cl, adding one carbon"),
    ("chloride", "aqueous KOH", "alcohol", 0, 1, "OH⁻ replaces the halogen (nucleophilic substitution)"),
    ("chloride", "sodium in dry ether (Wurtz reaction)", "alkane", "x2", 1, "two alkyl groups join, doubling the chain"),
    ("chloride", "alcoholic KOH, heat", "alkene", 0, 2, "dehydrohalogenation removes HCl and makes a C=C bond"),
    ("acid", "NH₃, then strong heat", "amide", 0, 1, "the ammonium salt loses water to give the amide"),
    ("alkene", "HBr (Markovnikov addition)", "2-bromide", 0, 3, "Br goes to the carbon with fewer hydrogens"),
    ("alkyne", "H₂ with Lindlar's catalyst", "alkene", 0, 2, "partial hydrogenation stops at the alkene"),
    ("alkene", "H₂ with Ni catalyst", "alkane", 0, 2, "hydrogenation saturates the double bond"),
    ("amine", "NaNO₂ + dilute HCl (then warming)", "alcohol", 0, 1, "a primary aliphatic amine gives an alcohol and N₂"),
    ("alcohol", "SOCl₂ (thionyl chloride)", "chloride", 0, 1, "SOCl₂ replaces –OH by –Cl, giving off SO₂ and HCl"),
    ("alcohol", "PCl₅", "chloride", 0, 1, "PCl₅ replaces –OH by –Cl"),
    ("chloride", "NaI in dry acetone (Finkelstein reaction)", "iodide", 0, 1, "I⁻ replaces Cl; NaCl precipitates in acetone"),
    ("chloride", "excess alcoholic NH₃", "amine", 0, 1, "NH₃ replaces the halogen to give the primary amine"),
    ("chloride", "sodium methoxide (Williamson synthesis)", "ether", 0, 1, "CH₃O⁻ replaces the halogen to give an ether"),
    ("bromide", "alcoholic KOH, heat", "alkene", 0, 2, "dehydrohalogenation removes HBr and makes a C=C bond"),
    ("bromide", "aqueous KOH", "alcohol", 0, 1, "OH⁻ replaces the halogen (nucleophilic substitution)"),
    ("bromide", "alcoholic KCN", "nitrile", 1, 1, "CN⁻ replaces Br, adding one carbon"),
    ("alkene", "dilute H₂SO₄, then water (acid-catalysed hydration)", "alcohol-2", 0, 3, "water adds by Markovnikov's rule: OH goes to the middle carbon"),
]
FAMS = ["alkane", "alkene", "alcohol", "aldehyde", "acid", "amine", "amide", "nitrile", "chloride"]


def ch_org(R, lv, fams=None):
    rx = [r for r in RXN if not fams or r[0] in fams or r[2] in fams]
    a, reag, b, dc, mn, why = R.choice(rx)
    c = R.randint(max(mn, 1), 5 if dc == "x2" else 7)
    c2 = 2 * c if dc == "x2" else c + dc
    if c2 < 1 or c2 > 8 or (b in ("alkene", "alkyne") and c2 < 2) or (b in ("2-bromide", "alcohol-2") and c2 < 3):
        return None
    k = R.choice(["prod", "prod", "reag"])
    right = oname(b, c2)
    if k == "prod":
        ws = {oname(b, x) for x in (c2 - 1, c2 + 1, c) if 1 <= x <= 8 and x != c2 and not (b in ("alkene", "alkyne") and x < 2) and not (b in ("2-bromide", "alcohol-2") and x < 3)}
        ws |= {oname(f, c2) for f in FAMS if f != b and not (f in ("alkene",) and c2 < 2)}
        ws.discard(right)
        ws = sorted(ws)
        R.shuffle(ws)
        return tq("What is the main organic product when %s reacts with %s?" % (oname(a, c), reag), right, ws[:3], "%s: <b>%s</b>." % (why[0].upper() + why[1:], right))
    others = sorted({r[1] for r in RXN if r[1] != reag})
    R.shuffle(others)
    bad = [o for o in others if not any(r[1] == o and r[0] == a and r[2] == b for r in RXN)]
    return tq("Which reagent turns %s into %s?" % (oname(a, c), right), reag, bad[:3], "%s." % (why[0].upper() + why[1:]))


def ch_names(R, lv, fams=None):
    fs = [f for f in (fams or FAMS) if cond(f, 2)]
    f = R.choice(fs)
    c = R.randint(1, 7)
    if f in ("alkene",):
        return None
    fm = cond(f, c)
    right = oname(f, c)
    ws = {oname(g, c) for g in fs if g != f} | {oname(f, x) for x in (c - 1, c + 1) if 1 <= x <= 8}
    ws.discard(right)
    ws = sorted(ws)
    R.shuffle(ws)
    if R.random() < 0.5:
        return tq("What is the IUPAC name of %s?" % fm, right, ws[:3], "%d carbon%s in the chain and the %s group: <b>%s</b>." % (c, "" if c == 1 else "s", f if f != "chloride" else "chloro", right))
    fws = sorted({cond(g, c) for g in fs if g != f} | {cond(f, x) for x in (c - 1, c + 1) if 1 <= x <= 8} - {fm})
    R.shuffle(fws)
    return tq("What is the condensed formula of %s?" % right, fm, fws[:3], "%s is %s." % (right[0].upper() + right[1:], fm))


def ch_analysis(R, lv, kind=None):
    """Carius (halogens, sulphur), Kjeldahl and Dumas (nitrogen) estimations"""
    k = kind or R.choice(["Cl", "Br", "I", "S", "kj", "du"])
    m = R.randint(10, 60) / 100
    if k in ("Cl", "Br", "I"):
        Mx, Ma = {"Cl": (35.5, 143.5), "Br": (80, 188), "I": (127, 235)}[k]
        ma = R.randint(10, 90) / 100
        p = Mx / Ma * ma / m * 100
        if p > 95:
            return None
        return N("In a Carius estimation, %g g of an organic compound gave %g g of Ag%s. What is the percentage of %s in the compound? (Ag%s = %g, %s = %g)" % (m, ma, k, {"Cl": "chlorine", "Br": "bromine", "I": "iodine"}[k], k, Ma, k, Mx), p,
                 [ma / m * 100, Mx / Ma * m / ma * 100, 108 / Ma * ma / m * 100], "%", "%% = (%g/%g) × (%g/%g) × 100 = <b>%s%%</b>." % (Mx, Ma, ma, m, n(p)))
    if k == "S":
        mb = R.randint(10, 90) / 100
        p = 32 / 233 * mb / m * 100
        if p > 95:
            return None
        return N("In a Carius estimation, %g g of an organic compound gave %g g of BaSO₄. What is the percentage of sulphur? (BaSO₄ = 233, S = 32)" % (m, mb), p, [mb / m * 100, 32 / 233 * m / mb * 100, 96 / 233 * mb / m * 100], "%",
                 "%% S = (32/233) × (%g/%g) × 100 = <b>%s%%</b>." % (mb, m, n(p)))
    if k == "kj":
        V, Nn = R.randint(5, 40), R.choice([0.05, 0.1, 0.2, 0.5, 1])
        p = 1.4 * V * Nn / m
        if p > 90:
            return None
        return N("In Kjeldahl's method, the ammonia from %g g of an organic compound neutralised %d mL of %g N H₂SO₄. What is the percentage of nitrogen?" % (m, V, Nn), p, [14 * V * Nn / m, 1.4 * V * Nn * m, 2.8 * V * Nn / m], "%",
                 "%% N = 1.4 × V × N ÷ m = 1.4 × %d × %g ÷ %g = <b>%s%%</b>." % (V, Nn, m, n(p)))
    V = R.randint(10, 80)
    p = 28 / 22400 * V / m * 100
    return N("In Dumas' method, %g g of an organic compound gave %d mL of N₂ at STP. What is the percentage of nitrogen? (22,400 mL of N₂ at STP has mass 28 g)" % (m, V), p, [14 / 22400 * V / m * 100, 28 / 22400 * V * m * 100, 28 / 22.4 * V / m], "%",
             "%% N = (28/22,400) × (%d/%g) × 100 = <b>%s%%</b>." % (V, m, n(p)))


def organic(*fams, anal=None):
    out = [(4.0, lambda R, lv: ch_org(R, lv, fams)), (3.0, lambda R, lv: ch_names(R, lv, fams))]
    if anal:
        out.append((3.0, lambda R, lv: ch_analysis(R, lv, R.choice(anal))))
    return out


# ------------------------------------------------------------------ d-block ions and Werner complexes
DION = [("Sc", 21, 3), ("Ti", 22, 4), ("Ti", 22, 3), ("V", 23, 3), ("V", 23, 2), ("Cr", 24, 3), ("Cr", 24, 2), ("Mn", 25, 2), ("Mn", 25, 3), ("Fe", 26, 2), ("Fe", 26, 3),
        ("Co", 27, 2), ("Co", 27, 3), ("Ni", 28, 2), ("Cu", 29, 1), ("Cu", 29, 2), ("Zn", 30, 2), ("V", 23, 4), ("Mn", 25, 4)]


def ion_name(s, q):
    return s + (("%d+" % q) if q > 1 else "+").translate(SUP)


def ch_dblock(R, lv):
    xs = R.sample(DION, 4)
    ds = [Z - 18 - q for _, Z, q in xs]
    names = [ion_name(s, q) for s, _, q in xs]
    k = R.choice(["col", "mu", "mu", "d"])
    if k == "col":
        cl = [nm for nm, d in zip(names, ds) if d in (0, 10)]
        co = [nm for nm, d in zip(names, ds) if d not in (0, 10)]
        if len(cl) == 1:
            return tq("Which of these ions is colourless in aqueous solution: %s?" % ", ".join(names), cl[0], co, "%s has d<sup>%d</sup>, so no d–d transition is possible; the others have partly filled d orbitals." % (cl[0], ds[names.index(cl[0])]))
        if len(co) == 1:
            return tq("Which of these ions is coloured in aqueous solution: %s?" % ", ".join(names), co[0], cl, "%s has a partly filled d subshell (d<sup>%d</sup>); the others are d⁰ or d¹⁰." % (co[0], ds[names.index(co[0])]))
        return None
    us = [unpaired(ion_cfg(Z, q)) for _, Z, q in xs]
    if k == "mu":
        if len(set(us)) < 4:
            return None
        hi = R.random() < 0.5
        pick = names[us.index(max(us) if hi else min(us))]
        return tq("Which of these ions has the %s spin-only magnetic moment: %s?" % ("highest" if hi else "lowest", ", ".join(names)), pick, [x for x in names if x != pick],
                  "Unpaired electrons: %s. So <b>%s</b>." % (", ".join("%s %d" % (a, b) for a, b in zip(names, us)), pick))
    s, Z, q = xs[0]
    return N("How many 3d electrons are there in %s (Z = %d)?" % (ion_name(s, q), Z), ds[0], [Z - 18, ds[0] + 1, ds[0] + 2 if Z - 18 != ds[0] + 2 else ds[0] - 1], "",
             "%s has lost its 4s electrons first: 3d<sup>%d</sup>." % (ion_name(s, q), ds[0]))


def werner():
    out = []
    for m, ox in (("Co", 3), ("Cr", 3)):
        for x in range(3):
            out.append(("[%s(NH₃)%s%s]%s" % (m, str(6 - x).translate(SUB) if 6 - x > 1 else "", "Cl" + (str(x).translate(SUB) if x > 1 else "") if x else "", "Cl" + (str(ox - x).translate(SUB) if ox - x > 1 else "")), ox - x))
    for x in range(5):
        cl = 4 - x
        out.append(("[Pt(NH₃)%s%s]%s" % (str(6 - x).translate(SUB) if 6 - x > 1 else "", "Cl" + (str(x).translate(SUB) if x > 1 else "") if x else "", ("Cl" + (str(cl).translate(SUB) if cl > 1 else "")) if cl else ""), cl))
    return out


WERNER = werner()


def ch_werner(R, lv):
    f, k_ = R.choice(WERNER)
    k = R.choice(["agcl", "ions", "mass"])
    if k == "ions" or (k_ == 0 and k != "ions"):
        n_ = k_ + 1
        return N("How many ions does one formula unit of %s give in water?" % f, n_, [n_ + 1, k_ if k_ else 2, n_ + 2], "", "The %d chloride%s outside the bracket ionise%s, plus the complex ion: <b>%d</b> ions." % (k_, "" if k_ == 1 else "s", "s" if k_ == 1 else "", n_))
    mol = R.randint(1, 40) / 100
    ms = "%g" % mol
    if k == "agcl":
        return N("%s mol of %s is treated with excess AgNO₃ solution. How many moles of AgCl are precipitated?" % (ms, f), mol * k_, [mol * (k_ + 1), mol, mol * 3 if k_ != 3 else mol * 4], "mol",
                 "Only the chloride ions outside the brackets (%d) are precipitated: %s × %d = <b>%s mol</b>." % (k_, ms, k_, n(mol * k_)))
    return N("%s mol of %s is treated with excess AgNO₃. What mass of AgCl is precipitated? (AgCl = 143.5 g/mol)" % (ms, f), mol * k_ * 143.5, [mol * (k_ + 1) * 143.5, mol * 143.5, mol * k_ * 108], "g",
             "%d ionisable Cl⁻: %s × %d × 143.5 = <b>%s g</b>." % (k_, ms, k_, n(mol * k_ * 143.5)))


# ------------------------------------------------------------------ biomolecules
def ch_biomol(R, lv):
    k = R.choice(["peptide", "water", "dna", "seq", "glyco"])
    if k == "peptide":
        m = R.randint(3, 60)
        return N("How many peptide bonds are there in a single chain of %d amino acids?" % m, m - 1, [m, m + 1, 2 * (m - 1)], "", "One fewer than the number of amino acids: <b>%d</b>." % (m - 1))
    if k == "water":
        m = R.randint(3, 120)
        return N("How many water molecules are given out when %d amino acids join to form one polypeptide chain?" % m, m - 1, [m, m + 1, m // 2], "", "Each peptide bond releases one H₂O: <b>%d</b>." % (m - 1))
    if k == "dna":
        a = R.randint(10, 40)
        g = 50 - a
        base = R.choice(["adenine", "thymine", "guanine", "cytosine"])
        given = {"adenine": a, "thymine": a, "guanine": g, "cytosine": g}
        ask = R.choice([x for x in given if x != base])
        return N("A double-stranded DNA molecule has %d%% %s. What percentage of its bases is %s?" % (given[base], base, ask), given[ask], [given[base], 100 - given[base], 50 - given[ask] if given[ask] != 25 else 35], "%",
                 "A = T and G = C, and A + G = 50%%: so %s = <b>%d%%</b>." % (ask, given[ask]))
    if k == "seq":
        kk, m = R.randint(2, 20), R.randint(2, 5)
        if kk ** m > 10 ** 7:
            return None
        return N("How many different peptides of %d amino acids can be made from %d kinds of amino acid (any may repeat)?" % (m, kk), kk ** m, [kk * m, m ** kk if m ** kk != kk ** m else kk ** m + 1, kk ** (m - 1)], "",
                 "Each of the %d places can be any of %d: %d<sup>%d</sup> = <b>%s</b>." % (m, kk, kk, m, n(kk ** m)))
    m = R.randint(2, 50)
    return N("How many glycosidic bonds are there in a straight (unbranched) chain of %d glucose units?" % m, m - 1, [m, m + 1, 2 * m], "", "One bond joins each pair of neighbours: <b>%d</b>." % (m - 1))


M["dblock"] = L(ch_dblock, ch_dblock, ch_config)
M["coord"] = L(ch_coord, ch_werner, ch_werner)
M["biomol"] = L(ch_biomol, ch_biomol)


PKA = [("methanoic acid (HCOOH)", 3.75), ("ethanoic acid (CH₃COOH)", 4.76), ("chloroethanoic acid", 2.86), ("dichloroethanoic acid", 1.29), ("trichloroethanoic acid", 0.65),
       ("fluoroethanoic acid", 2.59), ("benzoic acid", 4.20), ("phenol", 10.0), ("4-nitrophenol", 7.15), ("2,4,6-trinitrophenol (picric acid)", 0.38), ("ethanol", 15.9),
       ("4-methylphenol (p-cresol)", 10.26), ("propanoic acid", 4.87), ("4-nitrobenzoic acid", 3.44), ("4-methoxybenzoic acid", 4.47), ("water", 15.7)]
BP = [("methane", -162), ("ethane", -89), ("propane", -42), ("butane", -0.5), ("2-methylpropane", -12), ("pentane", 36), ("2-methylbutane", 28), ("2,2-dimethylpropane", 9.5),
      ("hexane", 69), ("heptane", 98), ("octane", 126), ("ethanol", 78), ("methanol", 65), ("propan-1-ol", 97), ("ethanoic acid", 118), ("propanal", 49), ("propanone", 56), ("ethoxyethane", 35)]


def ch_compare(R, lv, which):
    data = PKA if which == "acid" else BP
    xs = R.sample(data, 4)
    vs = [v for _, v in xs]
    if len(set(vs)) < 4:
        return None
    hi = R.random() < 0.5
    if which == "acid":
        pick = xs[vs.index(min(vs) if hi else max(vs))][0]
        q = "Which of these is the %s acid: %s?" % ("strongest" if hi else "weakest", ", ".join(x for x, _ in xs))
        e = "pK<sub>a</sub> values: %s. A smaller pK<sub>a</sub> means a stronger acid, so <b>%s</b>." % (", ".join("%s %s" % (x, n(v)) for x, v in xs), pick)
    else:
        pick = xs[vs.index(max(vs) if hi else min(vs))][0]
        q = "Which of these has the %s boiling point: %s?" % ("highest" if hi else "lowest", ", ".join(x for x, _ in xs))
        e = "Boiling points: %s. So <b>%s</b>." % (", ".join("%s %s °C" % (x, n(v)) for x, v in xs), pick)
    return tq(q, pick, [x for x, _ in xs if x != pick], e)


def ch_burn(R, lv):
    c = R.randint(1, 8)
    fam = R.choice(["alkane", "alkene", "alkyne"]) if c > 1 else "alkane"
    h = {"alkane": 2 * c + 2, "alkene": 2 * c, "alkyne": 2 * c - 2}[fam]
    V = R.randint(1, 40) * 5
    k = R.choice(["co2", "o2"])
    nm = oname(fam, c)
    if k == "co2":
        return N("%d mL of %s gas is burnt completely. What volume of CO₂ is formed at the same temperature and pressure?" % (V, nm), c * V, [V, (c + h / 4) * V, h / 2 * V], "mL",
                 "1 volume of C<sub>%d</sub> hydrocarbon gives %d volumes of CO₂: <b>%d mL</b>." % (c, c, c * V))
    return N("What volume of oxygen is needed to burn %d mL of %s completely, at the same temperature and pressure?" % (V, nm), (c + h / 4) * V, [c * V, (c + h / 2) * V, (2 * c + h / 4) * V], "mL",
             "C<sub>x</sub>H<sub>y</sub> needs (x + y/4) volumes of O₂: (%d + %d/4) × %d = <b>%s mL</b>." % (c, h, V, n((c + h / 4) * V)))
