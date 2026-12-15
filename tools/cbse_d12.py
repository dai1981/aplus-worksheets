# -*- coding: utf-8 -*-
"""CBSE Class 12 board-exam data per NCERT chapter: AR = (A true, A false, R true, R false) where R explains A,
TF = (true statement, false version), OWN = own makers (weight, fn(R, lv))."""
import math
import cbse_org as O
from sci_common import item


def _it(q, a, ws, e):
    try:
        return item(q, a, ws, e)
    except AssertionError:
        return None


def nf(x, d=3):
    """number to d significant figures, plain"""
    if x == 0:
        return "0"
    p = d - 1 - int(math.floor(math.log10(abs(x))))
    v = round(x, p)
    s = ("%.*f" % (max(p, 0), v)) if p > 0 else "%d" % round(v)
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace("-", "−")


def nq(q, val, unit, wrongs, e):
    a = nf(val) + unit
    ws = []
    for w in wrongs:
        if w and w > 0:
            t = nf(w) + unit
            if t != a and t not in ws:
                ws.append(t)
    if len(ws) < 3:
        return None
    return _it(q, a, ws[:3], e)


# ------------------------------------------------------------------ physics own makers
def bohr(R, lv):
    k = R.choice(["E", "r", "ion", "trans", "lam", "v", "lines", "ratio"])
    Z = R.choice([1, 1, 2, 3])
    atom = {1: "a hydrogen atom", 2: "a He⁺ ion", 3: "a Li²⁺ ion"}[Z]
    n = R.randint(1, 6)
    if k == "E":
        v = 13.6 * Z * Z / n ** 2
        a = "−" + nf(v) + " eV"
        ws = ["−" + nf(x) + " eV" for x in (13.6 * Z / n, 13.6 * Z * Z / n, 13.6 / n ** 2 if Z > 1 else 13.6 * 4 / n ** 2, 13.6 * Z * Z / (n + 1) ** 2)] + [nf(v) + " eV"]
        ws = [w for w in dict.fromkeys(ws) if w != a][:3]
        return _it("What is the energy of the electron in the orbit n = %d of %s? (E = −13.6 Z²/n² eV)" % (n, atom), a, ws, "E = −13.6 × %d²/%d² = %s." % (Z, n, a))
    if k == "r":
        v = 0.529 * n * n / Z
        return nq("What is the radius of the orbit n = %d of %s? (r₁ = 0.529 Å for hydrogen)" % (n, atom), v, " Å",
                  [0.529 * n / Z, 0.529 * n * n * Z, 0.529 * (n + 1) ** 2 / Z, 0.529 / (n * n)], "rₙ = 0.529 n²/Z = 0.529 × %d/%d = %s Å." % (n * n, Z, nf(v)))
    if k == "ion":
        v = 13.6 * Z * Z / n ** 2
        return nq("What energy is needed to remove the electron of %s from the orbit n = %d?" % (atom, n), v, " eV",
                  [13.6 * Z / n, 13.6 * Z * Z * n, 13.6 * Z * Z / (n + 1) ** 2, 13.6 * Z * Z / n], "The electron must reach E = 0: 13.6 Z²/n² = %s eV." % nf(v))
    if k == "v":
        v = 2.19 * Z / n
        return nq("The speed of the electron in the first orbit of hydrogen is 2.19 × 10⁶ m/s. What is its speed in the orbit n = %d of %s?" % (n, atom), v, " × 10⁶ m/s",
                  [2.19 * Z * n, 2.19 / (n * Z) if Z > 1 else 2.19 / n ** 2, 2.19 * Z * Z / n, 2.19 * n], "vₙ = v₁ Z/n = 2.19 × %d/%d = %s × 10⁶ m/s." % (Z, n, nf(v)))
    if k == "lines":
        n = R.randint(3, 9)
        return _it("Electrons in hydrogen atoms are excited to the level n = %d. How many different spectral lines can be emitted as they return to the ground state?" % n,
                   str(n * (n - 1) // 2), [str(n - 1), str(n * n), str(n * (n + 1) // 2)], "Number of lines = n(n − 1)/2 = %d × %d/2 = %d." % (n, n - 1, n * (n - 1) // 2))
    if k == "ratio":
        a, b = sorted(R.sample(range(1, 7), 2))
        what = R.choice(["radii", "energies"])
        if what == "radii":
            return _it("What is the ratio of the radii of the orbits n = %d and n = %d in a hydrogen atom?" % (a, b), "%d : %d" % (a * a, b * b),
                       ["%d : %d" % (a, b), "%d : %d" % (b * b, a * a), "%d : %d" % (a ** 3, b ** 3)], "r ∝ n², so the ratio is %d² : %d² = %d : %d." % (a, b, a * a, b * b))
        return _it("What is the ratio of the energies E(n = %d) : E(n = %d) in a hydrogen atom?" % (a, b), "%d : %d" % (b * b, a * a),
                   ["%d : %d" % (a * a, b * b), "%d : %d" % (b, a), "%d : %d" % (a, b)], "E ∝ 1/n², so E%d : E%d = %d² : %d² = %d : %d." % (a, b, b, a, b * b, a * a))
    a, b = sorted(R.sample(range(1, 7), 2))
    dE = 13.6 * Z * Z * (1 / a ** 2 - 1 / b ** 2)
    if k == "trans":
        return nq("How much energy is emitted when the electron of %s falls from n = %d to n = %d?" % (atom, b, a), dE, " eV",
                  [13.6 * Z * Z * (1 / a - 1 / b), 13.6 * Z * Z / b ** 2, 13.6 * Z * Z * (1 / a ** 2 + 1 / b ** 2), 13.6 * Z * (1 / a ** 2 - 1 / b ** 2)],
                  "ΔE = 13.6 Z²(1/%d² − 1/%d²) = %s eV." % (a, b, nf(dE)))
    lam = 1240 / dE
    return nq("What is the wavelength of the photon emitted when the electron of %s falls from n = %d to n = %d? (hc = 1240 eV nm)" % (atom, b, a), lam, " nm",
              [dE * 1000 / 1240 * 100, 1240 / (13.6 * Z * Z / b ** 2), 1240 / (13.6 * Z * Z / a ** 2), lam * 2], "ΔE = %s eV, λ = 1240/ΔE = %s nm." % (nf(dE), nf(lam)))


def series(R, lv):
    rows = [("Lyman series", "ultraviolet region, transitions to n = 1"), ("Balmer series", "visible region, transitions to n = 2"),
            ("Paschen series", "infrared region, transitions to n = 3"), ("Brackett series", "infrared region, transitions to n = 4"),
            ("Pfund series", "far infrared region, transitions to n = 5")]
    i = R.randrange(5)
    if R.random() < 0.5:
        return _it("In which region and to which level are the transitions of the %s in hydrogen?" % rows[i][0], rows[i][1], R.sample([r[1] for j, r in enumerate(rows) if j != i], 3),
                   "The %s: %s." % (rows[i][0], rows[i][1]))
    return _it("Which series of the hydrogen spectrum lies in the %s?" % rows[i][1], rows[i][0], R.sample([r[0] for j, r in enumerate(rows) if j != i], 3),
               "The %s lies in the %s." % (rows[i][0], rows[i][1]))


def em_wave(R, lv):
    k = R.choice(["lam", "f", "B", "n", "E"])
    if k == "lam":
        f = R.randint(1, 300)
        lam = 300 / f
        return nq("What is the wavelength of an electromagnetic wave of frequency %d MHz in vacuum?" % f, lam, " m", [f / 300, lam * 10, lam / 10, 3 * f],
                  "λ = c/f = 3 × 10⁸ ÷ (%d × 10⁶) = %s m." % (f, nf(lam)))
    if k == "f":
        lam = R.randint(1, 600)
        return nq("An electromagnetic wave has a wavelength of %d m in vacuum. What is its frequency?" % lam, 300 / lam, " MHz", [lam / 300, 3000 / lam, 30 / lam, 3 * lam],
                  "f = c/λ = 3 × 10⁸ ÷ %d = %s × 10⁶ Hz." % (lam, nf(300 / lam)))
    if k == "B":
        E0 = R.randint(3, 300)
        return nq("The peak electric field of an electromagnetic wave in vacuum is %d V/m. What is the peak magnetic field?" % E0, E0 / 3 * 10, " nT",
                  [E0 * 3, E0 / 3, E0 * 100 / 3, E0 * 10], "B₀ = E₀/c = %d ÷ (3 × 10⁸) T = %s nT." % (E0, nf(E0 / 3 * 10)))
    if k == "E":
        B0 = R.randint(1, 200)
        return nq("The peak magnetic field of an electromagnetic wave in vacuum is %d nT. What is the peak electric field?" % B0, B0 * 0.3, " V/m",
                  [B0 / 0.3, B0 * 3, B0 * 30, B0 * 0.03], "E₀ = cB₀ = 3 × 10⁸ × %d × 10⁻⁹ = %s V/m." % (B0, nf(B0 * 0.3)))
    n = R.choice([1.2, 1.25, 1.3, 1.33, 1.4, 1.44, 1.5, 1.52, 1.6, 1.65, 1.8, 2.0, 2.4, 2.42])
    return nq("Light travels through a medium of refractive index %s. What is its speed in the medium?" % nf(n), 3 / n, " × 10⁸ m/s", [3 * n, 3 / n + 0.5, 3 - n, 1 / n],
              "v = c/n = 3 × 10⁸ ÷ %s = %s × 10⁸ m/s." % (nf(n), nf(3 / n)))


def magnet(R, lv):
    k = R.choice(["m", "torque", "U", "earth"])
    if k == "m":
        p = R.choice([0.5, 1, 1.5, 2, 2.5, 3, 4])
        l = R.choice([5, 8, 10, 12, 15, 20])
        return nq("A bar magnet has pole strength %s A m and magnetic length %d cm. What is its magnetic moment?" % (nf(p), l), p * l / 100, " A m²",
                  [p * l, p / (l / 100), p * l / 10], "m = q_m × 2l = %s × %s = %s A m²." % (nf(p), nf(l / 100), nf(p * l / 100)))
    if k == "torque":
        m = R.choice([0.2, 0.4, 0.5, 0.8, 1, 1.5, 2])
        B = R.choice([0.1, 0.2, 0.25, 0.4, 0.5])
        th = R.choice([30, 90, 60])
        s = {30: 0.5, 60: math.sqrt(3) / 2, 90: 1}[th]
        return nq("A magnet of moment %s A m² is placed at %d° to a uniform field of %s T. What torque acts on it?" % (nf(m), th, nf(B)), m * B * s, " N m",
                  [m * B, m * B * (math.sqrt(1 - s * s) or 0.5), m / B], "τ = mB sin θ = %s × %s × sin %d° = %s N m." % (nf(m), nf(B), th, nf(m * B * s)))
    if k == "U":
        m = R.choice([0.5, 1, 2, 4])
        B = R.choice([0.1, 0.2, 0.5])
        return nq("How much work is needed to turn a magnet of moment %s A m² from the direction of a %s T field to the opposite direction?" % (nf(m), nf(B)), 2 * m * B, " J",
                  [m * B, 4 * m * B, m * B / 2], "W = U(180°) − U(0°) = mB − (−mB) = 2mB = %s J." % nf(2 * m * B))
    BH = R.choice([0.3, 0.32, 0.34, 0.35, 0.4])
    d = R.choice([30, 45, 60])
    t = {30: 1 / math.sqrt(3), 45: 1, 60: math.sqrt(3)}[d]
    return nq("At a place the horizontal component of the earth’s field is %s G and the angle of dip is %d°. What is the vertical component?" % (nf(BH), d), BH * t, " G",
              [BH / t, BH * math.cos(math.radians(d)), BH * math.sin(math.radians(d))], "B_V = B_H tan δ = %s × tan %d° = %s G." % (nf(BH), d, nf(BH * t)))


def nucleus(R, lv):
    k = R.choice(["half", "radius", "be", "comp"])
    if k == "half":
        T = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 20])
        n = R.choice([2, 3, 4, 5])
        return nq("The half-life of a radioactive sample is %d days. What fraction of the sample is left after %d days?" % (T, n * T), 100 / 2 ** n, " %",
                  [100 / n, 100 / 2 ** (n + 1), 100 - 100 / 2 ** n], "After %d half-lives, (1/2)^%d = %s%% is left." % (n, n, nf(100 / 2 ** n)))
    if k == "radius":
        A = R.choice([8, 27, 64, 125, 216, 343])
        c = round(A ** (1 / 3))
        return nq("Taking R₀ = 1.2 fm, what is the radius of a nucleus of mass number %d?" % A, 1.2 * c, " fm", [1.2 * A, 1.2 * c * c, 1.2 / c],
                  "R = R₀A^(1/3) = 1.2 × %d = %s fm." % (c, nf(1.2 * c)))
    if k == "be":
        dm = R.choice([0.01, 0.02, 0.03, 0.05, 0.1, 0.12, 0.2])
        return nq("The mass defect of a nucleus is %s u. What is its binding energy? (1 u = 931.5 MeV/c²)" % nf(dm), dm * 931.5, " MeV", [dm * 931.5 / 10, dm * 9 * 10, 931.5 / dm],
                  "BE = Δm × 931.5 = %s × 931.5 = %s MeV." % (nf(dm), nf(dm * 931.5)))
    Z = R.randint(6, 92)
    A = Z * 2 + R.randint(0, 50)
    return _it("How many neutrons are there in a nucleus with Z = %d and A = %d?" % (Z, A), str(A - Z), [str(A), str(Z), str(A + Z)], "N = A − Z = %d − %d = %d." % (A, Z, A - Z))


SER = {1: "Lyman", 2: "Balmer", 3: "Paschen", 4: "Brackett", 5: "Pfund"}


def series2(R, lv):
    a = R.randint(1, 5)
    b = R.randint(a + 1, 8)
    return _it("To which series of the hydrogen spectrum does the line for the transition n = %d → n = %d belong?" % (b, a), SER[a] + " series",
               R.sample([SER[x] + " series" for x in SER if x != a], 3), "The series is named by the lower level: n = %d is the %s series." % (a, SER[a]))


def closest(R, lv):
    met = R.choice([("gold", 79), ("silver", 47), ("copper", 29), ("aluminium", 13), ("platinum", 78), ("lead", 82)])
    K = R.choice([1, 2, 3, 4, 5, 6, 7.7, 8, 10, 12])
    d = 2.88 * met[1] / K
    return nq("An alpha particle of kinetic energy %s MeV moves head-on towards a %s nucleus (Z = %d). What is its distance of closest approach? (e²/4πε₀ = 1.44 MeV fm)" % (nf(K), met[0], met[1]),
              d, " fm", [1.44 * met[1] / K, 2.88 * K / met[1] * 100, d * 2, 2.88 * met[1] * K], "At closest approach K = (1/4πε₀)(2e)(Ze)/d, so d = 2 × 1.44 × %d/%s = %s fm." % (met[1], nf(K), nf(d)))


def semi(R, lv):
    k = R.choice(["np", "rect", "led"])
    if k == "np":
        ni = R.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6])
        ne = R.choice([1, 2, 4, 5, 8, 10, 20, 25, 50])
        nh = ni * ni / ne
        return nq("In a doped semiconductor nᵢ = %s × 10¹⁶ m⁻³ and the electron density is %d × 10²² m⁻³. What is the hole density?" % (nf(ni), ne),
                  nh * 1e10 / 1e10, " × 10¹⁰ m⁻³", [ni / ne, ni * ne, ni * ni * ne, nh * 10], "nₑnₕ = nᵢ², so nₕ = (%s × 10¹⁶)² ÷ (%d × 10²²) = %s × 10¹⁰ m⁻³." % (nf(ni), ne, nf(nh)))
    if k == "rect":
        f = R.choice([50, 60, 100, 120, 200, 400, 500, 1000])
        full = R.random() < 0.5
        good = 2 * f if full else f
        return _it("The input frequency of a %s rectifier is %d Hz. What is the frequency of the ripple in its output?" % ("full-wave" if full else "half-wave", f),
                   "%d Hz" % good, ["%d Hz" % x for x in dict.fromkeys([f // 2, 4 * f, f if full else 2 * f, 3 * f]) if x != good][:3],
                   "A %s rectifier gives %s output pulse per input cycle, so the ripple frequency is %d Hz." % ("full-wave" if full else "half-wave", "two" if full else "one", good))
    Eg = R.choice([1.4, 1.55, 1.8, 1.9, 2.0, 2.1, 2.25, 2.48, 2.6, 2.75, 3.1])
    return nq("An LED is made from a semiconductor of band gap %s eV. What is the wavelength of the light it emits? (hc = 1240 eV nm)" % nf(Eg), 1240 / Eg, " nm",
              [Eg * 1240 / 10, 1240 * Eg / 1000 * 100, 1240 / Eg / 2, 124 / Eg * 100 * 2], "λ = hc/E = 1240/%s = %s nm." % (nf(Eg), nf(1240 / Eg)))


DATA = {
    # ============================== physics
    "electric-charges-and-fields": {"AR": [
        ("Charge is quantised.", "Charge can take any continuous value.", "Every charge is an integral multiple of e = 1.6 × 10⁻¹⁹ C.", "Charge can be divided below e in ordinary bodies."),
        ("Electric field lines never cross each other.", "Electric field lines can cross each other.", "At any point the field has only one direction.", "Field lines are closed loops."),
        ("The electric field inside a charged conductor is zero.", "The electric field inside a charged conductor is maximum.", "The charges reside on the outer surface of a conductor.", "Charges spread evenly through the volume of a conductor."),
        ("The flux through a closed surface with no charge inside is zero.", "The flux through any closed surface is always zero.", "Flux through a closed surface = q(enclosed)/ε₀.", "Flux depends on the charges outside the surface."),
        ("A dipole in a uniform field feels a torque but no net force.", "A dipole in a uniform field feels a large net force.", "The forces on its two charges are equal and opposite.", "The forces on its two charges are in the same direction.")],
        "TF": [("The SI unit of electric flux is N m² C⁻¹.", "The SI unit of electric flux is N C⁻¹."),
               ("Coulomb’s force varies as 1/r².", "Coulomb’s force varies as 1/r."),
               ("Electric field lines start on positive charges and end on negative charges.", "Electric field lines start on negative charges."),
               ("The field due to an infinite plane sheet is independent of distance.", "The field due to an infinite plane sheet varies as 1/r."),
               ("The dipole moment points from the negative to the positive charge.", "The dipole moment points from the positive to the negative charge."),
               ("Charge is conserved in an isolated system.", "Charge can be created in an isolated system.")]},
    "electrostatic-potential-and-capacitance": {"AR": [
        ("No work is done in moving a charge along an equipotential surface.", "Work is needed to move a charge along an equipotential surface.", "The potential difference between two points on it is zero.", "The field along the surface is maximum."),
        ("The capacitance of a capacitor increases when a dielectric is inserted.", "The capacitance falls when a dielectric is inserted.", "The dielectric reduces the field between the plates for the same charge.", "The dielectric increases the field between the plates."),
        ("Electric field is perpendicular to an equipotential surface.", "Electric field is parallel to an equipotential surface.", "The field points in the direction of the steepest fall of potential.", "Potential is the same everywhere in a field."),
        ("Capacitors in series have a smaller total capacitance.", "Capacitors in series have a larger total capacitance.", "1/C = 1/C₁ + 1/C₂ for series capacitors.", "C = C₁ + C₂ for series capacitors."),
        ("The potential inside a charged conducting sphere is constant.", "The potential inside a charged conducting sphere is zero always.", "The field inside the conductor is zero.", "The field inside the conductor is maximum.")],
        "TF": [("Energy stored in a capacitor is ½CV².", "Energy stored in a capacitor is CV²."),
               ("The SI unit of capacitance is the farad.", "The SI unit of capacitance is the henry."),
               ("The potential due to a point charge varies as 1/r.", "The potential due to a point charge varies as 1/r²."),
               ("Potential is a scalar quantity.", "Potential is a vector quantity."),
               ("Capacitors in parallel add directly: C = C₁ + C₂.", "Capacitors in parallel add as reciprocals."),
               ("Electric potential energy of two like charges is positive.", "Electric potential energy of two like charges is negative.")]},
    "current-electricity": {"AR": [
        ("Resistivity of a metal increases with temperature.", "Resistivity of a metal decreases with temperature.", "Electrons collide more often as the ions vibrate more.", "The number of free electrons falls sharply."),
        ("A potentiometer is preferred to a voltmeter for measuring emf.", "A voltmeter is better than a potentiometer for measuring emf.", "At balance no current is drawn from the cell.", "A potentiometer has a very small resistance."),
        ("Kirchhoff’s junction rule follows from conservation of charge.", "Kirchhoff’s junction rule follows from conservation of energy.", "Charge cannot pile up at a junction.", "Energy is lost at every junction."),
        ("The terminal voltage of a cell is less than its emf when it gives current.", "The terminal voltage equals the emf when it gives current.", "Some voltage is lost across the internal resistance.", "The internal resistance increases the voltage."),
        ("Drift speed of electrons is very small.", "Drift speed of electrons is close to the speed of light.", "Electrons collide repeatedly with ions in the lattice.", "Electrons move without any collision.")],
        "TF": [("Resistance R = ρl/A.", "Resistance R = ρA/l."),
               ("In a balanced Wheatstone bridge P/Q = R/S.", "In a balanced Wheatstone bridge P × Q = R × S always."),
               ("Resistors in series carry the same current.", "Resistors in series have the same voltage."),
               ("Power dissipated is I²R.", "Power dissipated is IR²."),
               ("The SI unit of resistivity is ohm metre.", "The SI unit of resistivity is ohm per metre."),
               ("The loop rule follows from conservation of energy.", "The loop rule follows from conservation of mass.")]},
    "moving-charges-and-magnetism": {"AR": [
        ("A magnetic force does no work on a moving charge.", "A magnetic force always increases the speed of a charge.", "The force is perpendicular to the velocity.", "The force is along the velocity."),
        ("Two parallel wires with currents in the same direction attract.", "Two parallel wires with currents in the same direction repel.", "Each wire lies in the other’s field and feels a force towards it.", "Like currents always repel each other."),
        ("A galvanometer is converted into an ammeter with a low shunt resistance in parallel.", "A galvanometer is made into an ammeter with a high series resistance.", "Most of the current must bypass the coil.", "All of the current must pass through the coil."),
        ("A charge moving parallel to a magnetic field feels no force.", "A charge moving parallel to a magnetic field feels maximum force.", "F = qvB sin θ and sin 0° = 0.", "F = qvB cos θ."),
        ("The field inside a long solenoid is nearly uniform.", "The field inside a long solenoid is zero.", "B = μ₀nI inside a long solenoid.", "B = μ₀I/2πr inside a solenoid.")],
        "TF": [("The field at the centre of a circular loop is μ₀I/2R.", "The field at the centre of a circular loop is μ₀I/2πR."),
               ("The radius of the circular path of a charge is mv/qB.", "The radius of the circular path of a charge is qB/mv."),
               ("The cyclotron frequency does not depend on the speed of the particle.", "The cyclotron frequency increases with the speed of the particle."),
               ("A voltmeter is made by putting a high resistance in series with a galvanometer.", "A voltmeter is made with a small shunt in parallel."),
               ("The field of a long straight wire varies as 1/r.", "The field of a long straight wire varies as 1/r²."),
               ("Ampere’s law relates ∮B·dl to μ₀ times the enclosed current.", "Ampere’s law relates ∮B·dl to the enclosed charge.")]},
    "magnetism-and-matter": {"AR": [
        ("Diamagnetic substances are weakly repelled by a magnet.", "Diamagnetic substances are strongly attracted by a magnet.", "Their induced magnetisation is opposite to the applied field.", "Their atoms have large permanent moments aligned with the field."),
        ("Soft iron is used for electromagnet cores.", "Steel is preferred for electromagnet cores.", "Soft iron has high permeability and low retentivity.", "Soft iron has very high coercivity."),
        ("Ferromagnetism disappears above the Curie temperature.", "Ferromagnetism becomes stronger above the Curie temperature.", "Thermal agitation destroys the alignment of domains.", "Domains grow larger when heated."),
        ("Steel is used to make permanent magnets.", "Soft iron is the best material for permanent magnets.", "Steel has high retentivity and high coercivity.", "Steel has very low coercivity."),
        ("Magnetic field lines form closed loops.", "Magnetic field lines start and end on poles like electric lines.", "Magnetic monopoles do not exist.", "Isolated magnetic poles exist in bar magnets.")],
        "TF": [("Paramagnetic substances have a small positive susceptibility.", "Paramagnetic substances have a negative susceptibility."),
               ("Superconductors are perfect diamagnets.", "Superconductors are strong ferromagnets."),
               ("Susceptibility of a paramagnet varies inversely with temperature.", "Susceptibility of a paramagnet increases with temperature."),
               ("The magnetic moment of a bar magnet points from S to N inside the magnet.", "The magnetic moment points from N to S inside the magnet."),
               ("Iron, cobalt and nickel are ferromagnetic.", "Copper and bismuth are ferromagnetic."),
               ("Gauss’s law for magnetism says the net flux through a closed surface is zero.", "Gauss’s law for magnetism says the net flux equals the pole strength.")],
        "OWN": [(4, magnet)], "TABLES": 0.36, "SHARE": 0.3},
    "electromagnetic-induction": {"AR": [
        ("Eddy currents are reduced by laminating the core.", "Eddy currents are increased by laminating the core.", "Insulated layers break up the current paths.", "Laminations lower the resistance of the core."),
        ("Lenz’s law is a consequence of conservation of energy.", "Lenz’s law is a consequence of conservation of charge.", "The induced current opposes the change that causes it.", "The induced current supports the change that causes it."),
        ("A moving rod in a magnetic field develops an emf Blv.", "A moving rod in a magnetic field develops an emf B/lv.", "The charges in the rod feel a magnetic force qvB.", "The rod feels an electric force only."),
        ("Self-inductance opposes a change of current in a coil.", "Self-inductance helps the current to change quickly.", "A changing current induces a back emf in the same coil.", "A steady current induces a large emf."),
        ("A falling magnet slows down inside a copper tube.", "A falling magnet speeds up inside a copper tube.", "Induced eddy currents oppose its motion.", "Copper attracts the magnet strongly.")],
        "TF": [("The SI unit of inductance is the henry.", "The SI unit of inductance is the tesla."),
               ("Induced emf = −dΦ/dt.", "Induced emf = −Φ/t² always."),
               ("The SI unit of magnetic flux is the weber.", "The SI unit of magnetic flux is the gauss metre."),
               ("Energy stored in an inductor is ½LI².", "Energy stored in an inductor is LI²."),
               ("Mutual inductance depends on the geometry of the two coils.", "Mutual inductance depends only on the current."),
               ("An AC generator converts mechanical energy into electrical energy.", "An AC generator converts electrical energy into mechanical energy.")]},
    "alternating-current": {"AR": [
        ("In a pure inductor the current lags the voltage by 90°.", "In a pure inductor the current leads the voltage by 90°.", "The back emf delays the growth of current.", "The inductor stores charge on its plates."),
        ("A capacitor blocks DC but allows AC.", "A capacitor blocks AC but allows DC.", "Capacitive reactance 1/ωC is infinite when ω = 0.", "Capacitive reactance is zero when ω = 0."),
        ("At resonance the impedance of a series LCR circuit is minimum.", "At resonance the impedance of a series LCR circuit is maximum.", "X_L = X_C, so Z = R.", "X_L + X_C is maximum at resonance."),
        ("A transformer does not work on DC.", "A transformer works best on DC.", "A steady current produces no change in flux.", "DC produces a rapidly changing flux."),
        ("Average power in a pure inductor is zero.", "Average power in a pure inductor is maximum.", "The power factor cos 90° is zero.", "The power factor of an inductor is 1.")],
        "TF": [("I(rms) = I₀/√2.", "I(rms) = I₀√2."),
               ("Inductive reactance X_L = ωL.", "Inductive reactance X_L = 1/ωL."),
               ("The resonant frequency is 1/(2π√(LC)).", "The resonant frequency is 2π√(LC)."),
               ("A step-up transformer has more turns in the secondary.", "A step-up transformer has fewer turns in the secondary."),
               ("Power factor = cos φ.", "Power factor = sin φ."),
               ("A wattless current flows in a circuit with zero power factor.", "A wattless current flows only in pure resistors.")]},
    "electromagnetic-waves": {"AR": [
        ("Electromagnetic waves can travel through vacuum.", "Electromagnetic waves need a medium to travel.", "They consist of oscillating electric and magnetic fields.", "They are vibrations of the particles of a medium."),
        ("Electromagnetic waves are transverse.", "Electromagnetic waves are longitudinal.", "E and B are perpendicular to the direction of travel.", "E is along the direction of travel."),
        ("Ozone in the stratosphere protects life on earth.", "Ozone in the stratosphere lets all UV rays pass.", "It absorbs most of the harmful ultraviolet radiation.", "It absorbs radio waves."),
        ("Infrared radiation is called heat waves.", "Ultraviolet radiation is called heat waves.", "Infrared readily raises the internal energy of molecules.", "Infrared has the highest frequency of all EM waves."),
        ("A displacement current exists between the plates of a charging capacitor.", "No current of any kind exists between the plates of a charging capacitor.", "The electric flux between the plates is changing.", "Charges flow through the gap between the plates.")],
        "TF": [("c = 1/√(μ₀ε₀).", "c = √(μ₀ε₀)."),
               ("Gamma rays have the shortest wavelength.", "Radio waves have the shortest wavelength."),
               ("X-rays are used in medical diagnosis.", "Radio waves are used to take bone images."),
               ("Microwaves are used in radar.", "Gamma rays are used in radar."),
               ("E₀/B₀ = c for an electromagnetic wave.", "E₀ × B₀ = c for an electromagnetic wave."),
               ("Visible light lies between infrared and ultraviolet.", "Visible light lies between X-rays and gamma rays.")],
        "OWN": [(4, em_wave)], "TABLES": 0.35, "SHARE": 0.3},
    "ray-optics-and-optical-instruments": {"AR": [
        ("Diamonds sparkle brilliantly.", "Diamonds sparkle because they absorb all light.", "Their small critical angle causes repeated total internal reflection.", "Diamond has a refractive index less than 1."),
        ("A convex lens can form a virtual image.", "A convex lens always forms a real image.", "When the object is inside F, the rays diverge after refraction.", "A convex lens always makes rays diverge."),
        ("Optical fibres carry light over long distances.", "Optical fibres work by absorbing light.", "Light is guided by total internal reflection.", "Light is guided by diffraction."),
        ("The sky appears blue.", "The sky appears blue because of total internal reflection.", "Blue light is scattered more than red light by air molecules.", "Red light is scattered more than blue light."),
        ("A large objective aperture improves a telescope’s resolving power.", "A small objective improves a telescope’s resolving power.", "Resolving power is proportional to the aperture.", "Resolving power falls as the aperture grows.")],
        "TF": [("Lens formula: 1/v − 1/u = 1/f.", "Lens formula: 1/v + 1/u = 1/f for a lens."),
               ("Power of a lens P = 1/f (in metres).", "Power of a lens P = f (in metres)."),
               ("Total internal reflection needs light to go from a denser to a rarer medium.", "Total internal reflection needs light to go from a rarer to a denser medium."),
               ("Magnification of a compound microscope is m₀ × m_e.", "Magnification of a compound microscope is m₀ + m_e."),
               ("A concave mirror can form a real image.", "A convex mirror can form a real image of a real object."),
               ("The focal length of a mirror is half its radius of curvature.", "The focal length of a mirror equals twice its radius.")]},
    "wave-optics": {"AR": [
        ("Interference needs coherent sources.", "Interference is seen with any two independent bulbs.", "A constant phase difference keeps the fringes steady.", "The sources must have different frequencies."),
        ("Fringe width increases when red light replaces blue light.", "Fringe width decreases when red light replaces blue light.", "β = λD/d and red light has a longer wavelength.", "β = d/λD."),
        ("Polarisation shows that light is a transverse wave.", "Polarisation shows that light is longitudinal.", "Only transverse waves can be polarised.", "Sound can also be polarised."),
        ("At Brewster’s angle the reflected light is completely polarised.", "At Brewster’s angle the reflected light is unpolarised.", "tan i_B = μ, and reflected and refracted rays are at 90°.", "sin i_B = 1/μ."),
        ("A central bright fringe forms in single-slit diffraction.", "A dark fringe forms at the centre of single-slit diffraction.", "All waves from the slit arrive in phase at the centre.", "Waves cancel completely at the centre.")],
        "TF": [("Huygens’ principle treats each point on a wavefront as a source of secondary wavelets.", "Huygens’ principle treats light as a stream of particles only."),
               ("Malus’s law: I = I₀ cos² θ.", "Malus’s law: I = I₀ cos θ."),
               ("For constructive interference the path difference is nλ.", "For constructive interference the path difference is (n + ½)λ."),
               ("The width of the central maximum is 2λD/a in single-slit diffraction.", "The width of the central maximum is λD/2a."),
               ("Unpolarised light loses half its intensity through a polaroid.", "Unpolarised light keeps its full intensity through a polaroid."),
               ("Coherent sources have a constant phase difference.", "Coherent sources have a randomly changing phase difference.")]},
    "dual-nature-of-radiation-and-matter": {"AR": [
        ("Photoelectric emission is instantaneous.", "Photoelectric emission needs a long time at low intensity.", "One photon gives all its energy to one electron.", "Energy builds up slowly in the electron."),
        ("Below the threshold frequency no electrons are emitted.", "Electrons are emitted at any frequency if the light is bright.", "Each photon must have energy at least equal to the work function.", "Intensity alone decides emission."),
        ("Stopping potential increases with frequency.", "Stopping potential increases with intensity.", "eV₀ = hν − φ.", "eV₀ = intensity × time."),
        ("A heavier particle has a shorter de Broglie wavelength at the same speed.", "A heavier particle has a longer de Broglie wavelength at the same speed.", "λ = h/mv.", "λ = mv/h."),
        ("Photocurrent increases with intensity above threshold.", "Photocurrent decreases with intensity.", "More photons eject more electrons per second.", "Brighter light gives each photon more energy.")],
        "TF": [("Photon energy E = hν.", "Photon energy E = h/ν."),
               ("The work function is the minimum energy needed to eject an electron.", "The work function is the maximum kinetic energy of electrons."),
               ("Davisson and Germer confirmed the wave nature of electrons.", "Davisson and Germer proved electrons have no wave nature."),
               ("The maximum kinetic energy of photoelectrons depends on frequency.", "The maximum kinetic energy depends on intensity."),
               ("h = 6.63 × 10⁻³⁴ J s.", "h = 6.63 × 10³⁴ J s."),
               ("de Broglie wavelength of an electron accelerated through V volts is 1.227/√V nm.", "It is 1.227 × V nm.")]},
    "atoms": {"AR": [
        ("Most alpha particles passed straight through the gold foil.", "Most alpha particles bounced straight back from the gold foil.", "Most of the atom is empty space.", "The positive charge is spread evenly through the atom."),
        ("The hydrogen spectrum is a line spectrum.", "The hydrogen spectrum is continuous.", "Electrons occupy only definite energy levels.", "Electrons can have any energy in the atom."),
        ("The energy of the electron in a Bohr orbit is negative.", "The energy of the electron in a Bohr orbit is positive.", "The electron is bound to the nucleus.", "The electron is free of the nucleus."),
        ("A few alpha particles were deflected by more than 90°.", "No alpha particle was deflected by more than 1°.", "The positive charge is concentrated in a tiny nucleus.", "The nucleus is larger than the atom."),
        ("Bohr’s angular momentum is quantised.", "Bohr’s angular momentum can take any value.", "L = nh/2π.", "L = 2πn/h.")],
        "TF": [("The radius of the nth Bohr orbit is proportional to n².", "The radius of the nth Bohr orbit is proportional to n."),
               ("The ionisation energy of hydrogen is 13.6 eV.", "The ionisation energy of hydrogen is 1.36 eV."),
               ("The Balmer series lies in the visible region.", "The Balmer series lies in the ultraviolet region."),
               ("Rutherford’s model could not explain the stability of the atom.", "Rutherford’s model fully explained the line spectrum."),
               ("The energy of a level is proportional to −1/n².", "The energy of a level is proportional to −n²."),
               ("The speed of the electron in a Bohr orbit is proportional to 1/n.", "The speed of the electron is proportional to n².")],
        "OWN": [(7, bohr), (2, series), (3, series2), (4, closest)], "TABLES": 0.36, "SHARE": 0.3,
        "ROWS": [[("J. J. Thomson", "plum-pudding model of the atom"), ("Ernest Rutherford", "nuclear model from alpha scattering"),
                  ("Niels Bohr", "stationary orbits with quantised angular momentum"), ("Geiger and Marsden", "alpha-particle scattering experiment"),
                  ("Louis de Broglie", "wave nature of the orbiting electron"), ("James Chadwick", "discovery of the neutron")]]},
    "nuclei": {"AR": [
        ("Nuclear forces are short range.", "Nuclear forces act over very long distances.", "They act only within a few femtometres.", "They decrease as 1/r² like gravity."),
        ("Heavy nuclei release energy in fission.", "Light nuclei release energy in fission.", "The binding energy per nucleon of the products is higher.", "Binding energy per nucleon is highest for uranium."),
        ("Fusion needs very high temperatures.", "Fusion happens easily at room temperature.", "Nuclei must overcome electrostatic repulsion.", "Nuclei attract each other at large distances."),
        ("Nuclear density is nearly the same for all nuclei.", "Nuclear density is much higher for heavy nuclei.", "R = R₀A^(1/3), so volume is proportional to A.", "R is proportional to A."),
        ("The mass of a nucleus is less than the sum of its nucleons.", "The mass of a nucleus is more than the sum of its nucleons.", "The mass defect appears as binding energy.", "Mass is created when nucleons join.")],
        "TF": [("1 u = 931.5 MeV/c².", "1 u = 9.315 MeV/c²."),
               ("Isotopes have the same atomic number.", "Isotopes have the same mass number."),
               ("Binding energy per nucleon is highest near A = 56.", "Binding energy per nucleon is highest for hydrogen."),
               ("Nuclear forces are charge-independent.", "Nuclear forces act only between protons."),
               ("Neutrons have no charge.", "Neutrons carry a positive charge."),
               ("Controlled chain reactions run nuclear reactors.", "Nuclear reactors use uncontrolled chain reactions.")],
        "OWN": [(3, nucleus)], "SHARE": 0.3},
    "semiconductor-electronics": {"KB": "n-type: electrons; p-type: holes", "OWN": [(10, semi)], "AR": [
        ("A p-n junction conducts in forward bias.", "A p-n junction conducts well in reverse bias.", "Forward bias lowers the potential barrier.", "Forward bias widens the depletion region."),
        ("A full-wave rectifier uses both halves of the AC cycle.", "A full-wave rectifier uses only one half of the cycle.", "Two diodes conduct in turn.", "One diode conducts all the time."),
        ("Silicon has a band gap of about 1.1 eV.", "Silicon is a conductor with no band gap.", "It is a semiconductor.", "Its valence and conduction bands overlap."),
        ("Doping with phosphorus makes n-type silicon.", "Doping with phosphorus makes p-type silicon.", "Phosphorus has five valence electrons and donates one.", "Phosphorus has three valence electrons."),
        ("Doping with boron makes p-type silicon.", "Doping with boron makes n-type silicon.", "Boron has three valence electrons and creates holes.", "Boron has five valence electrons.")],
        "TF": [("In an n-type semiconductor electrons are the majority carriers.", "In an n-type semiconductor holes are the majority carriers."),
               ("A depletion region has no free charge carriers.", "A depletion region is full of free electrons."),
               ("A Zener diode is used as a voltage regulator.", "A Zener diode is used as an amplifier only."),
               ("In an intrinsic semiconductor nₑ = nₕ.", "In an intrinsic semiconductor nₑ is much greater than nₕ."),
               ("Conductivity of a semiconductor increases with temperature.", "Conductivity of a semiconductor decreases with temperature."),
               ("A light-emitting diode works in forward bias.", "A light-emitting diode works in reverse bias.")]},
}


DATA.update({
    # ============================== chemistry
    "solutions": {"AR": [
        ("The boiling point of a solution is higher than that of the pure solvent.", "The boiling point of a solution is lower than that of the pure solvent.", "A non-volatile solute lowers the vapour pressure of the solvent.", "A non-volatile solute raises the vapour pressure."),
        ("Molality does not change with temperature.", "Molarity does not change with temperature.", "Molality is based on mass, which does not change with temperature.", "Volume does not change with temperature."),
        ("Red blood cells swell in pure water.", "Red blood cells shrink in pure water.", "Water enters the cells by osmosis.", "Salt leaves the cells by osmosis."),
        ("Ethanol and water show a positive deviation from Raoult’s law.", "Ethanol and water obey Raoult’s law exactly.", "Hydrogen bonds between ethanol and water are weaker than in the pure liquids.", "The mixture forms stronger bonds than the pure liquids."),
        ("The van’t Hoff factor of NaCl in water is close to 2.", "The van’t Hoff factor of NaCl in water is 1.", "NaCl dissociates into two ions.", "NaCl does not dissociate in water.")],
        "TF": [("Colligative properties depend on the number of solute particles.", "Colligative properties depend on the nature of the solute."),
               ("Osmotic pressure π = CRT.", "Osmotic pressure π = C/RT."),
               ("Henry’s law: the solubility of a gas is proportional to its partial pressure.", "The solubility of a gas falls as its partial pressure rises."),
               ("Reverse osmosis is used to desalinate sea water.", "Reverse osmosis is used to add salt to water."),
               ("ΔT_f = K_f × m.", "ΔT_f = K_f ÷ m."),
               ("Azeotropes boil at a constant temperature.", "Azeotropes can be separated by simple distillation.")]},
    "electrochemistry": {"AR": [
        ("Molar conductivity increases on dilution.", "Molar conductivity decreases on dilution.", "Ions move more freely and weak electrolytes ionise more.", "The number of ions per litre increases."),
        ("A salt bridge keeps a galvanic cell working.", "A salt bridge stops a galvanic cell.", "It completes the circuit and keeps both solutions neutral.", "It supplies electrons to the anode."),
        ("Oxidation takes place at the anode.", "Oxidation takes place at the cathode.", "The anode loses electrons.", "The anode gains electrons."),
        ("Zinc displaces copper from copper sulphate solution.", "Copper displaces zinc from zinc sulphate solution.", "E° of zinc is lower than E° of copper.", "E° of zinc is higher than E° of copper."),
        ("ΔG° is negative for a spontaneous cell reaction.", "ΔG° is positive for a spontaneous cell reaction.", "ΔG° = −nFE°cell and E°cell is positive.", "ΔG° = nFE°cell.")],
        "TF": [("1 F = 96487 C mol⁻¹ (about 96500).", "1 F = 9650 C mol⁻¹."),
               ("Conductivity decreases on dilution.", "Conductivity increases on dilution."),
               ("The standard hydrogen electrode has E° = 0 V.", "The standard hydrogen electrode has E° = 1 V."),
               ("Corrosion of iron is an electrochemical process.", "Corrosion of iron needs no water."),
               ("Lead storage batteries are secondary cells.", "Lead storage batteries are primary cells."),
               ("Hydrogen–oxygen fuel cells produce water.", "Hydrogen–oxygen fuel cells produce carbon dioxide.")]},
    "chemical-kinetics": {"AR": [
        ("The half-life of a first-order reaction is independent of the initial concentration.", "The half-life of a first-order reaction doubles when the concentration doubles.", "t½ = 0.693/k.", "t½ = [A]₀/2k for a first-order reaction."),
        ("A catalyst increases the rate of a reaction.", "A catalyst decreases the activation energy and the rate.", "It provides a path of lower activation energy.", "It shifts the equilibrium towards products."),
        ("Rate usually rises with temperature.", "Rate usually falls with temperature.", "More molecules have energy greater than the activation energy.", "Molecules collide less often when hot."),
        ("Order of a reaction can be fractional.", "Order of a reaction is always a whole number.", "Order is found by experiment.", "Order always equals the stoichiometric coefficients."),
        ("Molecularity cannot be zero.", "Molecularity can be zero.", "At least one molecule must take part in an elementary step.", "Molecularity is found by experiment.")],
        "TF": [("The unit of k for a first-order reaction is s⁻¹.", "The unit of k for a first-order reaction is mol L⁻¹ s⁻¹."),
               ("Arrhenius equation: k = A e^(−Ea/RT).", "Arrhenius equation: k = A e^(Ea/RT)."),
               ("For a zero-order reaction rate = k.", "For a zero-order reaction rate = k[A]²."),
               ("A pseudo first-order reaction has one reactant in large excess.", "A pseudo first-order reaction has all reactants in equal amounts."),
               ("The rate constant changes with temperature.", "The rate constant changes with concentration."),
               ("The slope of ln k against 1/T is −Ea/R.", "The slope of ln k against 1/T is Ea × R.")]},
    "the-d-and-f-block-elements": {"OWN": [(10, O.dblock)], "AR": [
        ("Transition metals form coloured ions.", "Ions of transition metals are always colourless.", "d–d transitions absorb visible light.", "Their s orbitals are completely empty."),
        ("Zn²⁺ is colourless.", "Zn²⁺ is deep blue.", "Zn²⁺ has a full 3d¹⁰ configuration.", "Zn²⁺ has unpaired d electrons."),
        ("Transition metals are good catalysts.", "Transition metals are poor catalysts.", "They show variable oxidation states and form complexes.", "They have only one oxidation state."),
        ("Lanthanoid contraction makes Zr and Hf similar in size.", "Hf is much larger than Zr.", "Poor shielding by 4f electrons pulls the outer shell inwards.", "4f electrons shield the nucleus very well."),
        ("KMnO₄ is a strong oxidising agent.", "KMnO₄ is a strong reducing agent.", "Mn is in the +7 state and is easily reduced.", "Mn is in the +2 state.")],
        "TF": [("Cu⁺ has the configuration 3d¹⁰.", "Cu⁺ has the configuration 3d⁹."),
               ("Mn shows the highest oxidation state of +7 in the 3d series.", "Sc shows the highest oxidation state of +7."),
               ("Actinoids are radioactive.", "Lanthanoids are all radioactive."),
               ("Interstitial compounds are hard and have high melting points.", "Interstitial compounds are soft and low melting."),
               ("Magnetic moment μ = √(n(n + 2)) BM.", "Magnetic moment μ = n(n + 2) BM."),
               ("K₂Cr₂O₇ is orange.", "K₂Cr₂O₇ is purple.")]},
    "coordination-compounds": {"OWN": [(2, O.complex_q)], "AR": [
        ("[Ni(CO)₄] is tetrahedral.", "[Ni(CO)₄] is square planar.", "Ni uses sp³ hybrid orbitals in this complex.", "Ni uses dsp² hybrid orbitals here."),
        ("EDTA forms very stable complexes.", "EDTA forms only weak complexes.", "It is a hexadentate chelating ligand.", "It is a monodentate ligand."),
        ("[Co(NH₃)₆]³⁺ is diamagnetic.", "[Co(NH₃)₆]³⁺ is strongly paramagnetic.", "NH₃ is a strong-field ligand and pairs the d electrons.", "NH₃ is a weak-field ligand."),
        ("Ambidentate ligands give linkage isomers.", "Ambidentate ligands cannot form isomers.", "They can bind through two different atoms.", "They bind through two atoms at once."),
        ("[CoCl₂(NH₃)₄]⁺ shows cis–trans isomerism.", "[CoCl₂(NH₃)₄]⁺ shows no geometrical isomerism.", "The two Cl ligands can be adjacent or opposite.", "All six ligands are identical.")],
        "TF": [("The coordination number is the number of ligand donor atoms bound to the metal.", "The coordination number is the oxidation state of the metal."),
               ("CN⁻ is a strong-field ligand.", "CN⁻ is a weak-field ligand."),
               ("Werner’s primary valency is the oxidation state.", "Werner’s primary valency is the coordination number."),
               ("Ethylenediamine is a bidentate ligand.", "Ethylenediamine is a monodentate ligand."),
               ("Haemoglobin is a complex of iron.", "Haemoglobin is a complex of magnesium."),
               ("Chlorophyll contains magnesium.", "Chlorophyll contains cobalt.")]},
    "haloalkanes-and-haloarenes": {"OWN": [(8, O.iupac), (3, O.molar)], "AR": [
        ("Haloarenes are less reactive than haloalkanes towards nucleophilic substitution.", "Haloarenes are more reactive towards nucleophilic substitution.", "The C–X bond in haloarenes has partial double-bond character.", "The C–X bond in haloarenes is very weak."),
        ("Tertiary halides react fastest by SN1.", "Primary halides react fastest by SN1.", "They form the most stable carbocation.", "They form the least stable carbocation."),
        ("SN2 reactions occur with inversion of configuration.", "SN2 reactions occur with retention of configuration.", "The nucleophile attacks from the side opposite the leaving group.", "The nucleophile attacks from the same side."),
        ("Chloroform is stored in dark bottles.", "Chloroform is stored in clear bottles in sunlight.", "Light and air oxidise it to poisonous phosgene.", "Light turns it into ethanol."),
        ("Haloalkanes are only slightly soluble in water.", "Haloalkanes dissolve easily in water.", "They cannot form hydrogen bonds with water.", "They form strong hydrogen bonds with water.")],
        "TF": [("Alcoholic KOH gives elimination; aqueous KOH gives substitution.", "Aqueous KOH gives elimination; alcoholic KOH gives substitution."),
               ("The Wurtz reaction uses sodium in dry ether.", "The Wurtz reaction uses aqueous NaOH."),
               ("DDT is a non-biodegradable insecticide.", "DDT breaks down quickly in the environment."),
               ("A racemic mixture is optically inactive.", "A racemic mixture rotates light to the right."),
               ("Grignard reagents are made with Mg in dry ether.", "Grignard reagents are made with Zn in water."),
               ("C–I is the weakest carbon–halogen bond.", "C–F is the weakest carbon–halogen bond.")]},
    "alcohols-phenols-and-ethers": {"OWN": [(8, O.iupac), (3, O.molar)], "AR": [
        ("Phenol is more acidic than ethanol.", "Ethanol is more acidic than phenol.", "The phenoxide ion is stabilised by resonance.", "The ethoxide ion is stabilised by resonance."),
        ("Alcohols have higher boiling points than ethers of similar mass.", "Ethers have higher boiling points than alcohols of similar mass.", "Alcohols form intermolecular hydrogen bonds.", "Ethers form strong hydrogen bonds with each other."),
        ("o-Nitrophenol is steam volatile.", "p-Nitrophenol is more steam volatile than o-nitrophenol.", "It has intramolecular hydrogen bonding.", "It has strong intermolecular hydrogen bonding."),
        ("Lucas test distinguishes primary, secondary and tertiary alcohols.", "Lucas test distinguishes ethers from alkanes.", "Tertiary alcohols react fastest with ZnCl₂/HCl.", "Primary alcohols react fastest with ZnCl₂/HCl."),
        ("Phenol gives a violet colour with neutral FeCl₃.", "Ethanol gives a violet colour with neutral FeCl₃.", "Phenols form coloured complexes with Fe³⁺.", "Alcohols form coloured complexes with Fe³⁺.")],
        "TF": [("Reimer–Tiemann reaction gives salicylaldehyde.", "Reimer–Tiemann reaction gives benzoic acid."),
               ("Kolbe’s reaction gives salicylic acid.", "Kolbe’s reaction gives acetic acid."),
               ("Williamson synthesis makes ethers.", "Williamson synthesis makes alcohols only."),
               ("Primary alcohols oxidise to aldehydes and then acids.", "Tertiary alcohols oxidise easily to acids."),
               ("Hydroboration–oxidation gives anti-Markovnikov alcohols.", "Hydroboration–oxidation gives Markovnikov alcohols."),
               ("Methanol is poisonous.", "Methanol is safe to drink.")]},
    "aldehydes-ketones-and-carboxylic-acids": {"OWN": [(8, O.iupac), (3, O.molar)], "AR": [
        ("Aldehydes are more reactive than ketones towards nucleophiles.", "Ketones are more reactive than aldehydes towards nucleophiles.", "Aldehydes have less steric hindrance and a more positive carbonyl carbon.", "Ketones have no alkyl groups."),
        ("Aldehydes give a silver mirror with Tollens’ reagent.", "Ketones give a silver mirror with Tollens’ reagent.", "Aldehydes are easily oxidised.", "Aldehydes are strong oxidising agents."),
        ("Carboxylic acids have high boiling points.", "Carboxylic acids have very low boiling points.", "They form hydrogen-bonded dimers.", "They cannot form hydrogen bonds."),
        ("Chloroacetic acid is stronger than acetic acid.", "Acetic acid is stronger than chloroacetic acid.", "The –I effect of Cl stabilises the carboxylate ion.", "Cl donates electrons to the carboxylate ion."),
        ("Benzaldehyde does not show aldol condensation.", "Benzaldehyde shows aldol condensation easily.", "It has no α-hydrogen.", "It has three α-hydrogens.")],
        "TF": [("Cannizzaro reaction occurs in aldehydes without α-hydrogen.", "Cannizzaro reaction needs α-hydrogens."),
               ("Iodoform test is given by methyl ketones.", "Iodoform test is given by all aldehydes."),
               ("Clemmensen reduction uses Zn–Hg and HCl.", "Clemmensen reduction uses NaBH₄."),
               ("Wolff–Kishner reduction converts C=O to CH₂.", "Wolff–Kishner reduction converts C=O to an alcohol."),
               ("Fehling’s test is given by aliphatic aldehydes.", "Fehling’s test is given by ketones."),
               ("Hell–Volhard–Zelinsky reaction gives α-halo acids.", "Hell–Volhard–Zelinsky reaction gives esters.")]},
    "amines": {"OWN": [(8, O.iupac), (3, O.molar)], "AR": [
        ("Aniline is a weaker base than methylamine.", "Aniline is a stronger base than methylamine.", "The lone pair of aniline is delocalised into the ring.", "Aniline has two lone pairs on N."),
        ("Primary amines give the carbylamine test.", "Tertiary amines give the carbylamine test.", "They react with CHCl₃ and KOH to form isocyanides.", "They have no N–H bonds."),
        ("Hinsberg’s reagent distinguishes 1°, 2° and 3° amines.", "Hinsberg’s reagent cannot distinguish amines.", "The sulphonamides formed differ in solubility in alkali.", "All amines react in the same way."),
        ("Aryl diazonium salts are useful in synthesis.", "Aryl diazonium salts are useless in synthesis.", "N₂ is an excellent leaving group.", "N₂ is a very poor leaving group."),
        ("Amines are soluble in dilute HCl.", "Amines are insoluble in dilute HCl.", "They form water-soluble ammonium salts.", "They are acidic.")],
        "TF": [("Gabriel phthalimide synthesis gives primary amines.", "Gabriel phthalimide synthesis gives tertiary amines."),
               ("Hoffmann bromamide reaction gives an amine with one carbon fewer.", "Hoffmann bromamide reaction adds one carbon."),
               ("Benzene diazonium chloride is made at 0–5 °C.", "Benzene diazonium chloride is made at 100 °C."),
               ("Aniline gives a white precipitate with bromine water.", "Aniline does not react with bromine water."),
               ("Coupling with phenol gives an orange azo dye.", "Coupling with phenol gives a colourless gas."),
               ("Amines are named with the suffix -amine.", "Amines are named with the suffix -ol.")]},
    "biomolecules": {"OWN": [(3, O.biomol)], "ROWS": [[("vitamin A", "night blindness"), ("vitamin B₁", "beriberi"), ("vitamin C", "scurvy"), ("vitamin D", "rickets"),
                               ("vitamin K", "delayed blood clotting"), ("vitamin B₁₂", "pernicious anaemia"), ("vitamin E", "fragility of red blood cells")],
                              [("starch", "α-glucose"), ("cellulose", "β-glucose"), ("sucrose", "glucose and fructose"), ("lactose", "glucose and galactose"),
                               ("maltose", "two α-glucose units"), ("proteins", "α-amino acids"), ("nucleic acids", "nucleotides")]], "TABLES": 0.4, "AR": [
        ("Glucose is a reducing sugar.", "Sucrose is a reducing sugar.", "Glucose has a free aldehyde group in solution.", "Glucose has no carbonyl group."),
        ("Proteins lose their function on denaturation.", "Denaturation strengthens protein structure.", "Their secondary and tertiary structures are destroyed.", "Their peptide bonds are formed."),
        ("DNA is double-stranded.", "DNA is single-stranded.", "Complementary bases pair by hydrogen bonds.", "Bases pair by peptide bonds."),
        ("Amino acids exist as zwitterions.", "Amino acids never carry charges.", "They have both an acidic –COOH and a basic –NH₂ group.", "They have only acidic groups."),
        ("Vitamin C must be taken daily.", "Vitamin C is stored in body fat.", "It is water-soluble and is excreted.", "It is fat-soluble and stored.")],
        "TF": [("Starch is a polymer of α-glucose.", "Starch is a polymer of β-glucose."),
               ("Cellulose is a polymer of β-glucose.", "Cellulose is a polymer of fructose."),
               ("Enzymes are biological catalysts.", "Enzymes are consumed in reactions."),
               ("RNA contains uracil instead of thymine.", "DNA contains uracil instead of thymine."),
               ("Sucrose gives glucose and fructose on hydrolysis.", "Sucrose gives two glucose units on hydrolysis."),
               ("Deficiency of vitamin D causes rickets.", "Deficiency of vitamin D causes scurvy.")]},
})

DATA.update({
    # ============================== biology
    "sexual-reproduction-in-flowering-plants": {"AR": [
        ("The endosperm of angiosperms is triploid.", "The endosperm of angiosperms is diploid.", "It forms from the fusion of a male gamete with the two polar nuclei.", "It forms from the fusion of two male gametes."),
        ("Pollen grains are well preserved as fossils.", "Pollen grains decay within days.", "Their exine is made of sporopollenin.", "Their exine is made of cellulose only."),
        ("Self-incompatibility prevents self-fertilisation.", "Self-incompatibility promotes self-fertilisation.", "Pollen from the same plant cannot germinate on its stigma.", "Pollen from other plants is blocked."),
        ("Apomixis produces seeds without fertilisation.", "Apomixis needs double fertilisation.", "The embryo develops from a cell of the ovule without fusion of gametes.", "The embryo develops from the pollen tube."),
        ("Coconut water is free-nuclear endosperm.", "Coconut water is the cotyledon.", "The endosperm in coconut stays free-nuclear in its liquid part.", "The coconut has no endosperm.")],
        "TF": [("Double fertilisation is unique to flowering plants.", "Double fertilisation occurs in all gymnosperms."),
               ("The embryo sac of most angiosperms is 7-celled and 8-nucleate.", "The embryo sac of most angiosperms is 8-celled and 7-nucleate."),
               ("Syngamy forms the diploid zygote.", "Syngamy forms the triploid endosperm."),
               ("The filiform apparatus guides the pollen tube.", "The filiform apparatus produces the egg."),
               ("Parthenocarpic fruits are seedless.", "Parthenocarpic fruits always have many seeds."),
               ("Wind-pollinated flowers produce a large number of light pollen grains.", "Wind-pollinated flowers produce sticky, heavy pollen.")]},
    "human-reproduction": {"AR": [
        ("Testes lie outside the abdominal cavity in the scrotum.", "Testes lie deep inside the abdominal cavity.", "Sperm production needs a temperature 2–2.5 °C below body temperature.", "Sperm production needs a temperature above body temperature."),
        ("Ovulation occurs around the 14th day of a 28-day cycle.", "Ovulation occurs on the 1st day of the cycle.", "An LH surge triggers the release of the ovum.", "A fall in LH triggers ovulation."),
        ("The corpus luteum secretes progesterone.", "The corpus luteum secretes testosterone.", "Progesterone maintains the endometrium.", "Progesterone breaks down the endometrium."),
        ("Only one sperm fertilises an ovum.", "Many sperms fertilise one ovum.", "Changes in the zona pellucida block other sperms.", "The ovum has no outer layer."),
        ("The placenta acts as an endocrine tissue.", "The placenta produces no hormones.", "It secretes hCG, hPL, oestrogens and progesterone.", "It secretes only insulin.")],
        "TF": [("Fertilisation usually takes place in the ampulla of the fallopian tube.", "Fertilisation usually takes place in the uterus."),
               ("Spermatogenesis begins at puberty.", "Spermatogenesis begins before birth."),
               ("Leydig cells secrete androgens.", "Sertoli cells secrete testosterone."),
               ("The blastocyst implants in the endometrium.", "The morula implants in the ovary."),
               ("Oogenesis begins during foetal development.", "Oogenesis begins only after menopause."),
               ("Oxytocin causes uterine contractions during birth.", "Oxytocin stops uterine contractions.")]},
    "reproductive-health": {"AR": [
        ("Amniocentesis is banned for sex determination in India.", "Amniocentesis is encouraged for sex determination.", "It was misused to kill female foetuses.", "It is a contraceptive method."),
        ("Copper-releasing IUDs prevent fertilisation.", "Copper IUDs increase sperm motility.", "Cu ions reduce sperm motility and fertilising ability.", "Cu ions feed the sperm."),
        ("Oral pills prevent ovulation.", "Oral pills cause ovulation.", "They contain progestogens or progestogen–oestrogen combinations.", "They contain antibiotics."),
        ("Condoms help prevent STIs.", "Condoms spread STIs.", "They stop contact between body fluids.", "They kill all viruses inside the body."),
        ("IVF is used to help infertile couples.", "IVF is a method of contraception.", "The ovum is fertilised outside the body and the embryo is transferred.", "The ovum is destroyed outside the body.")],
        "TF": [("Vasectomy is a sterilisation method for men.", "Tubectomy is a sterilisation method for men."),
               ("ZIFT transfers a zygote into the fallopian tube.", "ZIFT transfers a zygote into the stomach."),
               ("MTP is legal in India under certain conditions.", "MTP is completely banned in India."),
               ("Saheli is a non-steroidal oral pill.", "Saheli is an intrauterine device."),
               ("Hepatitis B is a sexually transmitted infection.", "Hepatitis B spreads only through mosquitoes."),
               ("GIFT transfers an ovum into the fallopian tube.", "GIFT transfers sperm into the ovary.")]},
    "principles-of-inheritance-and-variation": {"OWN": [(4, O.genetics)], "AR": [
        ("The F₂ ratio of a monohybrid cross is 3 : 1.", "The F₂ ratio of a monohybrid cross is 9 : 3 : 3 : 1.", "Alleles separate during gamete formation.", "Alleles blend in the offspring."),
        ("Haemophilia is more common in males.", "Haemophilia is more common in females.", "It is X-linked recessive and males have one X chromosome.", "It is Y-linked dominant."),
        ("Snapdragon flower colour shows a 1 : 2 : 1 F₂ phenotypic ratio.", "Snapdragon flower colour shows a 3 : 1 F₂ ratio.", "The heterozygote is pink because of incomplete dominance.", "Red is completely dominant over white."),
        ("Blood group AB shows codominance.", "Blood group AB shows incomplete dominance.", "Both I^A and I^B are expressed fully.", "Neither allele is expressed."),
        ("Down’s syndrome is caused by trisomy of chromosome 21.", "Down’s syndrome is caused by a missing X chromosome.", "It results from non-disjunction.", "It results from a point mutation in haemoglobin.")],
        "TF": [("Sickle-cell anaemia is autosomal recessive.", "Sickle-cell anaemia is X-linked dominant."),
               ("Turner’s syndrome is 45, X0.", "Turner’s syndrome is 47, XXY."),
               ("A test cross uses a homozygous recessive parent.", "A test cross uses a homozygous dominant parent."),
               ("Linked genes tend to be inherited together.", "Linked genes always separate."),
               ("In birds, the female is ZW.", "In birds, the female is ZZ."),
               ("Phenylketonuria is an inborn error of metabolism.", "Phenylketonuria is caused by a virus.")]},
    "molecular-basis-of-inheritance": {"OWN": [(4, O.biomol), (3, O.genetics)], "AR": [
        ("DNA replication is semi-conservative.", "DNA replication is fully conservative.", "Each new molecule has one old strand and one new strand.", "Both old strands stay together."),
        ("Okazaki fragments form on the lagging strand.", "Okazaki fragments form on the leading strand.", "DNA polymerase works only in the 5′ → 3′ direction.", "DNA polymerase works in both directions equally."),
        ("The genetic code is degenerate.", "Every amino acid has exactly one codon.", "Some amino acids are coded by more than one codon.", "Each codon codes for two amino acids."),
        ("The lac operon is switched on by lactose.", "The lac operon is switched on by glucose only.", "Lactose (allolactose) inactivates the repressor.", "Lactose activates the repressor."),
        ("AUG acts as the start codon.", "UAA acts as the start codon.", "It codes for methionine and starts translation.", "It codes for no amino acid.")],
        "TF": [("RNA polymerase makes RNA from a DNA template.", "DNA polymerase makes RNA."),
               ("Introns are removed during splicing.", "Exons are removed during splicing."),
               ("UAA, UAG and UGA are stop codons.", "AUG, UAA and GGG are stop codons."),
               ("Meselson and Stahl used ¹⁵N to show semi-conservative replication.", "Meselson and Stahl used radioactive sulphur."),
               ("Hershey and Chase showed that DNA is the genetic material.", "Hershey and Chase showed that protein is the genetic material."),
               ("Human genome has about 3 × 10⁹ base pairs.", "Human genome has about 3 × 10³ base pairs.")]},
    "evolution": {"AR": [
        ("Industrial melanism supports natural selection.", "Industrial melanism disproves natural selection.", "Dark moths survived better on soot-covered trees.", "Moths changed colour by choice."),
        ("Darwin’s finches show adaptive radiation.", "Darwin’s finches show convergent evolution.", "Different beaks evolved from one ancestor for different foods.", "Unrelated birds became alike."),
        ("The wings of a bat and the arm of a human are homologous.", "The wings of a bat and the arm of a human are analogous.", "They have the same basic structure from a common ancestor.", "They have different structures but the same function."),
        ("Wings of insects and birds are analogous.", "Wings of insects and birds are homologous.", "They do the same job but have different origins.", "They have the same origin."),
        ("Hardy–Weinberg equilibrium is disturbed by genetic drift.", "Genetic drift keeps allele frequencies constant.", "Chance changes allele frequencies in small populations.", "Chance never affects allele frequencies.")],
        "TF": [("Miller’s experiment produced amino acids from simple gases.", "Miller’s experiment produced whole cells."),
               ("In Hardy–Weinberg equilibrium p² + 2pq + q² = 1.", "In Hardy–Weinberg equilibrium p + q = 2."),
               ("Australian marsupials show adaptive radiation.", "Australian marsupials evolved from placental mammals."),
               ("Lamarck proposed inheritance of acquired characters.", "Darwin proposed inheritance of acquired characters."),
               ("Hugo de Vries proposed the mutation theory.", "Hugo de Vries proposed natural selection."),
               ("Archaeopteryx shows features of reptiles and birds.", "Archaeopteryx is a modern fish.")]},
    "human-health-and-disease": {"AR": [
        ("Antibodies are produced by B-lymphocytes.", "Antibodies are produced by red blood cells.", "B-cells make proteins that recognise specific antigens.", "Red blood cells carry antigens only."),
        ("Vaccination gives active immunity.", "Vaccination gives only passive immunity.", "The body makes its own antibodies and memory cells.", "Ready-made antibodies are injected."),
        ("Malaria is spread by the female Anopheles mosquito.", "Malaria is spread by the housefly.", "Plasmodium completes part of its life cycle in the mosquito.", "Plasmodium lives in water only."),
        ("HIV weakens the immune system.", "HIV strengthens the immune system.", "It destroys helper T-cells.", "It increases the number of helper T-cells."),
        ("Colostrum protects a newborn.", "Colostrum harms a newborn.", "It contains IgA antibodies.", "It contains only fat.")],
        "TF": [("Typhoid is caused by Salmonella typhi.", "Typhoid is caused by a virus."),
               ("Ascariasis is caused by a roundworm.", "Ascariasis is caused by a fungus."),
               ("Allergy is caused by IgE antibodies.", "Allergy is caused by IgA antibodies."),
               ("The ELISA test detects HIV infection.", "The ELISA test detects malaria parasites only."),
               ("Cancer cells lose contact inhibition.", "Cancer cells show strong contact inhibition."),
               ("Interferons protect non-infected cells from viruses.", "Interferons kill bacteria directly.")]},
    "microbes-in-human-welfare": {"AR": [
        ("Curd is made from milk by Lactobacillus.", "Curd is made from milk by yeast.", "Lactic acid bacteria convert lactose into lactic acid.", "Yeast converts lactose into alcohol."),
        ("Biogas is produced by methanogens.", "Biogas is produced by aerobic bacteria.", "Methanogens produce methane under anaerobic conditions.", "Methanogens need oxygen."),
        ("Penicillin is an antibiotic.", "Penicillin is a vaccine.", "It is produced by Penicillium and kills bacteria.", "It is produced by yeast and kills viruses."),
        ("Rhizobium enriches the soil with nitrogen.", "Rhizobium removes nitrogen from soil.", "It fixes atmospheric nitrogen in root nodules.", "It fixes oxygen."),
        ("A high BOD shows heavily polluted water.", "A high BOD shows very clean water.", "Microbes use a lot of oxygen to break down organic matter.", "Organic matter adds oxygen to water.")],
        "TF": [("Statins lower blood cholesterol.", "Statins raise blood cholesterol."),
               ("Cyclosporin A is an immunosuppressant.", "Cyclosporin A is an antibiotic for TB."),
               ("Streptokinase is used as a clot buster.", "Streptokinase causes blood clotting."),
               ("Baculoviruses are used as biocontrol agents.", "Baculoviruses are used to make curd."),
               ("Swiss cheese gets its holes from CO₂ made by Propionibacterium.", "Swiss cheese gets its holes from oxygen."),
               ("Primary sewage treatment removes floating and settling solids.", "Primary treatment uses activated sludge.")]},
    "biotechnology-principles-and-processes": {"AR": [
        ("Restriction enzymes cut DNA at specific sites.", "Restriction enzymes cut DNA at random sites.", "They recognise palindromic sequences.", "They recognise only proteins."),
        ("DNA ligase joins DNA fragments.", "DNA ligase cuts DNA fragments.", "It forms phosphodiester bonds.", "It forms peptide bonds."),
        ("PCR amplifies DNA.", "PCR breaks down DNA.", "Repeated cycles of denaturation, annealing and extension copy the DNA.", "PCR uses only one cycle."),
        ("Taq polymerase is used in PCR.", "Human DNA polymerase is used in PCR.", "It is stable at high temperatures.", "It works only at 0 °C."),
        ("Insertional inactivation helps select recombinants.", "Insertional inactivation kills all bacteria.", "Inserting DNA into a marker gene switches it off.", "Inserted DNA always makes the marker stronger.")],
        "TF": [("EcoRI is a restriction enzyme.", "EcoRI is a DNA ligase."),
               ("Gel electrophoresis separates DNA by size.", "Gel electrophoresis separates DNA by colour."),
               ("DNA moves towards the anode in electrophoresis.", "DNA moves towards the cathode in electrophoresis."),
               ("pBR322 is a cloning vector.", "pBR322 is a restriction enzyme."),
               ("A bioreactor is used to grow cells on a large scale.", "A bioreactor is used to cut DNA."),
               ("Ethidium bromide stains DNA for viewing under UV light.", "Ethidium bromide joins DNA fragments.")]},
    "biotechnology-and-its-applications": {"AR": [
        ("Bt cotton is resistant to bollworms.", "Bt cotton is resistant to all fungi.", "It makes a Cry protein that is toxic to certain insects.", "It makes antibiotics."),
        ("The Bt toxin does not kill the bacterium that makes it.", "The Bt toxin kills Bacillus thuringiensis itself.", "It exists as an inactive protoxin inside the bacterium.", "The bacterium has no toxin."),
        ("RNA interference protects tobacco from nematodes.", "RNA interference makes tobacco weaker.", "dsRNA silences a specific nematode mRNA.", "dsRNA adds a new gene to the nematode."),
        ("Human insulin is now made using rDNA technology.", "Human insulin can be made only from pigs.", "The A and B chains are made in E. coli and joined.", "Insulin is made by viruses."),
        ("Gene therapy was first used for ADA deficiency.", "Gene therapy was first used for malaria.", "A functional ADA gene was introduced into lymphocytes.", "A virus was killed with antibiotics.")],
        "TF": [("Rosie the cow produced protein-enriched milk.", "Rosie the cow was a cloned sheep."),
               ("Golden rice is rich in vitamin A precursor.", "Golden rice is rich in vitamin C."),
               ("GEAC regulates GM research in India.", "GEAC is an insect species."),
               ("Biopiracy is the use of bio-resources without authorisation.", "Biopiracy is a type of PCR."),
               ("Transgenic animals have a foreign gene.", "Transgenic animals have no DNA."),
               ("ELISA works on the antigen–antibody interaction.", "ELISA works on the photosynthesis reaction.")]},
    "organisms-and-populations": {"OWN": [(2, O.ecology)], "AR": [
        ("Logistic growth gives an S-shaped curve.", "Logistic growth gives a J-shaped curve.", "Growth slows as the population nears the carrying capacity.", "Resources are unlimited."),
        ("Desert plants have a thick cuticle.", "Desert plants have a thin, wet cuticle.", "It reduces water loss.", "It increases water loss."),
        ("Cuckoo is a brood parasite.", "Cuckoo is a predator of crows.", "It lays its eggs in the nest of another bird.", "It eats the eggs of other birds."),
        ("Lichen is an example of mutualism.", "Lichen is an example of parasitism.", "The alga and the fungus both benefit.", "One partner is harmed."),
        ("Small animals are rare in polar regions.", "Small animals are common in polar regions.", "They lose heat fast because of a large surface area to volume ratio.", "They have a small surface area to volume ratio.")],
        "TF": [("Exponential growth: dN/dt = rN.", "Exponential growth: dN/dt = r/N."),
               ("Orchid on a mango branch is commensalism.", "Orchid on a mango branch is parasitism."),
               ("Competitive exclusion: two species cannot share the same niche forever.", "Two species can always share the same niche forever."),
               ("Natality increases population density.", "Mortality increases population density."),
               ("Stenothermal organisms tolerate a narrow range of temperature.", "Stenothermal organisms tolerate a wide range."),
               ("Predation helps control prey populations.", "Predation always increases prey numbers.")]},
    "ecosystem": {"OWN": [(2, O.ecology)], "AR": [
        ("Energy flow in an ecosystem is unidirectional.", "Energy flow in an ecosystem is cyclic.", "Energy is lost as heat at each trophic level.", "Energy returns to producers."),
        ("The pyramid of energy is always upright.", "The pyramid of energy can be inverted.", "Energy decreases at each higher level.", "Energy increases at each higher level."),
        ("Decomposers recycle nutrients.", "Decomposers stop nutrient recycling.", "They break down dead matter into inorganic substances.", "They make dead matter last forever."),
        ("Bare rock is colonised first by lichens.", "Bare rock is colonised first by trees.", "Lichens can grow without soil and help form soil.", "Trees need no soil."),
        ("Phosphorus cycle has no atmospheric phase.", "Phosphorus cycle has a large atmospheric phase.", "Phosphorus is found mainly in rocks.", "Phosphorus is mainly a gas.")],
        "TF": [("Producers are at the first trophic level.", "Carnivores are at the first trophic level."),
               ("GPP − respiration = NPP.", "NPP − respiration = GPP."),
               ("A climax community is stable.", "A climax community is the first stage of succession."),
               ("Detritus food chain begins with dead matter.", "Detritus food chain begins with sunlight on leaves."),
               ("Only about 10% of energy passes to the next level.", "About 90% of energy passes to the next level."),
               ("Humification forms humus.", "Humification forms rocks.")]},
    "biodiversity-and-conservation": {"AR": [
        ("Tropical regions have the highest biodiversity.", "Polar regions have the highest biodiversity.", "They have a stable climate and long evolutionary time.", "They have the harshest climate."),
        ("Habitat loss is the main cause of extinction.", "Habitat loss has no effect on extinction.", "Species lose their food and shelter.", "Species gain new habitats."),
        ("Sacred groves help conserve biodiversity.", "Sacred groves destroy biodiversity.", "They are protected by local communities.", "They are cleared for farming every year."),
        ("Introduced species can cause extinction.", "Introduced species always protect native species.", "Alien species may out-compete native species.", "Alien species never compete."),
        ("Biosphere reserves are in-situ conservation.", "Biosphere reserves are ex-situ conservation.", "Species are protected in their natural habitat.", "Species are moved to zoos.")],
        "TF": [("Zoos and seed banks are ex-situ conservation.", "National parks are ex-situ conservation."),
               ("India has four of the world’s biodiversity hotspots.", "India has no biodiversity hotspot."),
               ("The Western Ghats is a biodiversity hotspot.", "The Thar Desert is a biodiversity hotspot."),
               ("Species–area relationship: log S = log C + Z log A.", "Species–area relationship: S = C − ZA."),
               ("The Nile perch caused extinction of cichlid fish in Lake Victoria.", "The Nile perch saved cichlid fish."),
               ("The ‘rivet popper’ hypothesis explains loss of species.", "The ‘rivet popper’ hypothesis explains photosynthesis.")]},
})
