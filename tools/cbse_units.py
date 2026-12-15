# -*- coding: utf-8 -*-
"""Units of the CBSE board exam practice (cbse_exam.py): one NCERT chapter per unit."""
from cbse_exam import U


def maths10():
    import cbse_m10 as M
    D = M.DATA
    NS, AL, CG, GE, TR, ME, SP = ("Number Systems", "Algebra", "Coordinate Geometry", "Geometry", "Trigonometry",
                                  "Mensuration", "Statistics and Probability")
    f = lambda s: "gen_in_maths_c10_" + s.replace("-", "_")
    return [
        U("real-numbers", NS, "Real Numbers", "real numbers", "HCF × LCM = product of two numbers",
          "Prime factorisation, HCF and LCM, irrational numbers and proofs, and word problems on HCF and LCM.",
          "Fundamental Theorem of Arithmetic; proofs of the irrationality of √2, √3 and √5.",
          [("m10", f("real-numbers"))], D["real-numbers"], "real numbers", 1),
        U("polynomials", AL, "Polynomials", "polynomials", "Sum of zeroes −b/a, product c/a",
          "Zeroes of a polynomial, graphs, the relation between the zeroes and coefficients, and forming a quadratic polynomial.",
          "Zeroes of a polynomial; relationship between zeroes and coefficients of quadratic polynomials.",
          [("m10", f("polynomials"))], D["polynomials"], "polynomials", 2),
        U("pair-of-linear-equations-in-two-variables", AL, "Pair of Linear Equations in Two Variables", "pair of linear equations",
          "Compare a₁/a₂, b₁/b₂ and c₁/c₂",
          "Consistency of a pair of equations, the graphical method, substitution and elimination, and word problems.",
          "Pair of linear equations in two variables and graphical method of their solution; consistency and inconsistency; algebraic methods of solving: substitution and elimination; simple situational problems.",
          [("m10", f("pair-of-linear-equations"))], D["pair-of-linear-equations"], "pairs of linear equations", 3),
        U("quadratic-equations", AL, "Quadratic Equations", "quadratic equations", "D = b² − 4ac decides the roots",
          "Standard form, solving by factorisation and the quadratic formula, the nature of roots and word problems.",
          "Standard form of a quadratic equation ax² + bx + c = 0 (a ≠ 0); solutions by factorisation and by the quadratic formula; relationship between discriminant and nature of roots; situational problems.",
          [("m10", f("quadratic-equations"))], D["quadratic-equations"], "quadratic equations", 4),
        U("arithmetic-progressions", AL, "Arithmetic Progressions", "arithmetic progressions", "aₙ = a + (n − 1)d",
          "Common difference, the nth term, the sum of the first n terms and daily-life problems on APs.",
          "Motivation for studying arithmetic progression; derivation of the nth term and sum of the first n terms of an AP and their application in solving daily life problems.",
          [("m10", f("arithmetic-progressions"))], D["arithmetic-progressions"], "arithmetic progressions", 5),
        U("triangles", GE, "Triangles", "triangles", "Similar triangles: equal angles, sides in ratio",
          "Similar figures, the Basic Proportionality Theorem and the AAA, SSS and SAS criteria for similar triangles.",
          "Definitions, examples and counter examples of similar triangles; Basic Proportionality Theorem and its converse; criteria for similarity of triangles (AA, SSS, SAS).",
          [("m10", f("triangles"))], D["triangles"], "triangles", 6),
        U("coordinate-geometry", CG, "Coordinate Geometry", "coordinate geometry", "Distance √((x₂ − x₁)² + (y₂ − y₁)²)",
          "The distance formula, the section formula, midpoints, collinear points and points on the axes.",
          "Concepts of coordinate geometry; distance formula; section formula (internal division).",
          [("m10", f("coordinate-geometry"))], D["coordinate-geometry"], "coordinate geometry", 7),
        U("introduction-to-trigonometry", TR, "Introduction to Trigonometry", "trigonometric ratios", "sin²A + cos²A = 1",
          "Trigonometric ratios of an acute angle, values at 0°, 30°, 45°, 60° and 90°, and the three identities.",
          "Trigonometric ratios of an acute angle of a right-angled triangle; values of the ratios of 30°, 45° and 60°; relationships between the ratios; proof and applications of the identity sin²A + cos²A = 1.",
          [("m10", f("introduction-to-trigonometry"))], D["introduction-to-trigonometry"], "trigonometric ratios", 8),
        U("some-applications-of-trigonometry", TR, "Some Applications of Trigonometry", "heights and distances", "tan θ = height ÷ distance",
          "Angles of elevation and depression, heights of towers, distances, shadows, ladders and kites.",
          "Simple problems on heights and distances; angles of elevation and depression (not more than two right triangles; angles 30°, 45° and 60°).",
          [("m10", f("some-applications-of-trigonometry"))], D["some-applications-of-trigonometry"], "heights and distances", 9),
        U("circles", GE, "Circles", "tangents to a circle", "Tangent ⟂ radius at the point of contact",
          "Tangents and the radius, tangents from an external point, angles between tangents and circumscribed quadrilaterals.",
          "Tangent to a circle at the point of contact; the tangent is perpendicular to the radius; lengths of tangents drawn from an external point are equal.",
          [("m10", f("circles"))], D["circles"], "tangents to a circle", 10),
        U("areas-related-to-circles", ME, "Areas Related to Circles", "areas related to circles", "Sector area = (θ/360) × πr²",
          "Areas of sectors and segments, arc lengths, perimeters of sectors, clock hands, rings and wheels.",
          "Area of sectors and segments of a circle (central angles 60°, 90° and 120° in segment problems).",
          [("m10", f("areas-related-to-circles"))], D["areas-related-to-circles"], "areas related to circles", 11),
        U("surface-areas-and-volumes", ME, "Surface Areas and Volumes", "surface areas and volumes", "Add the parts; skip the hidden faces",
          "Surface areas and volumes of combinations of cubes, cuboids, spheres, hemispheres, cylinders and cones.",
          "Surface areas and volumes of combinations of any two of the following: cubes, cuboids, spheres, hemispheres and right circular cylinders and cones.",
          [("m10", f("surface-areas-and-volumes"))], D["surface-areas-and-volumes"], "surface areas and volumes", 12),
        U("statistics", SP, "Statistics", "statistics of grouped data", "Mean, median and mode of grouped data",
          "Mean by the direct, assumed-mean and step-deviation methods, the median and the mode of grouped data.",
          "Mean, median and mode of grouped data (bimodal situations to be avoided).",
          [("m10", f("statistics"))], D["statistics"], "statistics", 13),
        U("probability", SP, "Probability", "probability", "P(E) = favourable ÷ all outcomes",
          "Classical probability with coins, dice, cards, bags of balls and numbers, and complementary events.",
          "Classical definition of probability; simple problems on finding the probability of an event.",
          [("m10", f("probability"))], D["probability"], "probability", 14),
    ]


def science10():
    import cbse_s10 as S
    D = S.DATA
    C, W, N, E, NR = ("Chemical Substances – Nature and Behaviour", "World of Living", "Natural Phenomena", "Effects of Current", "Natural Resources")
    rows = [
        ("chemical-reactions-and-equations", C, "Chemical Reactions and Equations", "chemical reactions", "Balance every equation: atoms in = atoms out",
         "Writing and balancing equations, types of reactions, oxidation and reduction, corrosion and rancidity.", "chemical reactions", 1),
        ("acids-bases-and-salts", C, "Acids, Bases and Salts", "acids, bases and salts", "pH below 7 acidic, 7 neutral, above 7 basic",
         "Indicators, reactions of acids and bases, the pH scale, neutralisation and salts in daily life.", "acids, bases and salts", 2),
        ("metals-and-non-metals", C, "Metals and Non-metals", "metals and non-metals", "A more reactive metal displaces a less reactive one",
         "Properties of metals and non-metals, the reactivity series, ionic compounds, extraction of metals, corrosion and alloys.", "metals and non-metals", 3),
        ("carbon-and-its-compounds", C, "Carbon and its Compounds", "carbon compounds", "Alkane CₙH₂ₙ₊₂, alkene CₙH₂ₙ, alkyne CₙH₂ₙ₋₂",
         "Covalent bonding, homologous series, naming, functional groups, reactions of carbon compounds, ethanol, ethanoic acid and soaps.", "carbon compounds", 4),
        ("life-processes", W, "Life Processes", "life processes", "Nutrition, respiration, transport, excretion",
         "Nutrition in plants and animals, human digestion, respiration, the heart and blood vessels, transport in plants and excretion.", "life processes", 5),
        ("control-and-coordination", W, "Control and Coordination", "control and coordination", "Nerves are fast; hormones are slow and lasting",
         "Neurons, reflex actions, the brain, plant movements and hormones, and the endocrine glands of humans.", "control and coordination", 6),
        ("how-do-organisms-reproduce", W, "How do Organisms Reproduce?", "reproduction", "Asexual: one parent; sexual: two parents",
         "Asexual reproduction, sexual reproduction in flowering plants, human reproduction and reproductive health.", "reproduction", 7),
        ("heredity", W, "Heredity", "heredity", "Monohybrid F₂ 3 : 1, dihybrid 9 : 3 : 3 : 1",
         "Mendel’s experiments, dominant and recessive traits, monohybrid and dihybrid crosses and sex determination.", "heredity", 8),
        ("light-reflection-and-refraction", N, "Light – Reflection and Refraction", "light", "Mirror 1/v + 1/u = 1/f; lens 1/v − 1/u = 1/f",
         "Spherical mirrors, image formation, the mirror and lens formulae, magnification, refraction, refractive index and power of a lens.", "light", 9),
        ("the-human-eye-and-the-colourful-world", N, "The Human Eye and the Colourful World", "the human eye", "Myopia concave lens; hypermetropia convex lens",
         "Parts of the eye, defects of vision and their correction, dispersion, atmospheric refraction and scattering of light.", "the human eye and light", 10),
        ("electricity", E, "Electricity", "electricity", "V = IR, P = VI, H = I²Rt",
         "Current, potential difference, Ohm’s law, resistance and resistivity, series and parallel circuits, heating effect and electric power.", "electricity", 11),
        ("magnetic-effects-of-electric-current", E, "Magnetic Effects of Electric Current", "magnetic effects of current", "A current makes a magnetic field",
         "Field lines, fields of a wire, loop and solenoid, the force on a conductor, Fleming’s rule and domestic circuits.", "magnetic effects of current", 12),
        ("our-environment", NR, "Our Environment", "our environment", "Only about 10% of energy passes up a level",
         "Ecosystems, food chains and webs, the 10 per cent law, biological magnification, the ozone layer and waste management.", "our environment", 13),
    ]
    out = []
    for slug, dom, title, short, kb, ks, topic, ch in rows:
        import in_sci10
        out.append(U(slug, dom, title, short, kb, ks, _std10(slug), [("s10", slug)], D[slug], topic, ch))
    return out


def _std10(slug):
    from cbse_exam import s10_unit
    return s10_unit(slug)[0]["std"]


def english10():
    import cbse_en10
    out = []
    for d in cbse_en10.units():
        x = U(d["slug"], d["dom"], d["title"], d["short"], d["kb"], d["ks"], d["std"], [("fn", d["src"])], data=d["data"], topic=d["short"])
        x["text"] = d["text"]
        out.append(x)
    return out


def sci12(mod):
    import in_exam as E
    import importlib
    try:
        import cbse_d12
        DATA = cbse_d12.DATA
    except ImportError:
        DATA = {}
    m = importlib.import_module(mod)
    out = []
    E.sci_unit(mod, None) if False else None
    for x in sorted(E._SCI.get(mod, {}).values(), key=lambda t: t[0]["sort"]) if mod in E._SCI else []:
        pass
    E.sci_unit(mod, m.UNITS()[0]["slug"]) if mod not in E._SCI else None
    for x, _ in sorted(E._SCI[mod].values(), key=lambda t: t[0]["sort"]):
        title = " ".join(w if w in ("and", "of", "to", "in") else w[0].upper() + w[1:] for w in x["slug"].split("-"))
        title = {"the-d-and-f-block-elements": "The d- and f-Block Elements", "atoms": "Atoms", "nuclei": "Nuclei"}.get(x["slug"], title)
        kb = x["kb"] if len(x["kb"]) <= 60 else DATA.get(x["slug"], {}).get("KB", title)
        ks = x["ks"] if len(x["ks"]) <= 150 else x["ks"][:x["ks"].rfind(";", 0, 150)] + "."
        out.append(U(x["slug"], x["unit_name"], title, title.lower(), kb, ks, x["std"],
                     [("s12", mod, x["slug"])], data=DATA.get(x["slug"], {}), topic=x["short"].lower(), chapter=x["chapter"]))
    return out


def maths12():
    import in_exam as E, glob, re as _re
    import cbse_m12
    DATA = cbse_m12.DATA_M
    E.maths_spec(12, "matrices")
    out = []
    for slug, a in sorted(E._MATHS[12].items(), key=lambda t: int(t[1][1])):
        t = E.maths_texts(12, slug)
        import in_common
        dom = in_common.UNITS.get(a[4], a[4])
        if a[4] == "II" or slug in ("matrices", "determinants"):
            dom = "Algebra"
        title = " ".join(w if w in ("and", "of", "to") else w[0].upper() + w[1:] for w in slug.split("-"))
        d = dict(DATA.get(slug, {}))
        d.setdefault("SHARE", 0.12)
        kb = d.get("KB", a[9]) if len(a[9]) > 60 else a[9]
        ks = a[10] if len(a[10]) <= 150 else a[10][:a[10].rfind(";", 0, 150)] + "."
        out.append(U(slug, dom, title, title.lower(), kb, ks, a[7], [("m12", slug)], data=d, topic=title.lower(), chapter=int(a[1])))
    return out


def units(exam, sect):
    if exam == "cbse-class-12":
        if sect == "mathematics":
            return maths12()
        return sci12({"physics": "in_s12p", "chemistry": "in_s12c", "biology": "in_s12b"}[sect])
    if exam == "cbse-class-10" and sect == "english":
        return english10()
    if exam == "cbse-class-10" and sect == "science":
        return science10()
    if exam == "cbse-class-10" and sect == "mathematics":
        return maths10()
    raise SystemExit("no units for %s %s" % (exam, sect))
