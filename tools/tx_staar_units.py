# -*- coding: utf-8 -*-
"""Units of the Texas STAAR practice (tools/tx_staar.py): Grades 3–8 Mathematics and Reading Language Arts, Grade 5 and 8 Science,
Grade 8 Social Studies, and the end-of-course assessments Algebra I, English I, English II, Biology and U.S. History."""
import os
from ca_eqao_units import U

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
URL = "https://tea.texas.gov/student-assessment/staar"
STD = "State of Texas Assessments of Academic Readiness (STAAR), %s, based on the Texas Essential Knowledge and Skills (TEKS)"
SECT = {}
for _g in range(3, 9):
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, STD % ("Grade %d Mathematics" % _g))
    SECT["grade-%d-reading" % _g] = ("Grade %d Reading Language Arts" % _g, URL, STD % ("Grade %d Reading Language Arts" % _g))
SECT.update({
    "grade-5-science": ("Grade 5 Science", URL, STD % "Grade 5 Science"),
    "grade-8-science": ("Grade 8 Science", URL, STD % "Grade 8 Science"),
    "grade-8-social-studies": ("Grade 8 Social Studies", URL, STD % "Grade 8 Social Studies"),
    "algebra-i": ("Algebra I", URL, STD % "Algebra I end-of-course assessment"),
    "english-i": ("English I", URL, STD % "English I end-of-course assessment"),
    "english-ii": ("English II", URL, STD % "English II end-of-course assessment"),
    "biology": ("Biology", URL, STD % "Biology end-of-course assessment"),
    "us-history": ("U.S. History", URL, STD % "U.S. History end-of-course assessment"),
})
ORDER = list(SECT)


def label(sect):
    return "STAAR " + SECT[sect][0]


def subject(sect):
    return "staar"


def _x(path, *s):
    import ca_eqao
    return ca_eqao.X(path, *s)


def M(g, *s):                       # Texas math unit and new variants of it
    return _x("us-tx/math/" + (g if isinstance(g, str) else "grade-%d" % g), *s)


def L(g, *s):
    """Texas ELAR unit, new variants of it (tx_ela.py) and of the US ELA unit it was made from (ela_run.py)"""
    g = g if isinstance(g, str) else "grade-%d" % g
    usg = {"english-1": "grades-9-10", "english-2": "grades-9-10", "english-3": "grades-11-12", "english-4": "grades-11-12"}.get(g, g)
    out = []
    for x in s:
        assert os.path.exists(os.path.join(ROOT, "content", "us-tx/ela", g, x + ".json")), (g, x)
        out += [("content", "us-tx/ela/" + g, x), ("gen", "tx_ela.py %s %s" % (g, x), "us-tx/ela/%s/%s" % (g, x)),
                ("gen", "ela_run.py %s %s" % (usg, x), "us/ela/%s/%s" % (usg, x))]
    return out


_US = {"gk": "kindergarten", "bio": "biology", "chem": "chemistry", "phys": "physics", "ess": "earth-and-space-science"}


def S(g, *s):
    """Texas science unit and new variants: the US NGSS generator it was made from (tx_sci.py) or tx_own.py"""
    import tx_sci
    g = g if isinstance(g, str) else "grade-%d" % g
    keys = {k.split("_", 1)[1].replace("_", "-"): k for k, _, _ in tx_sci.G.get(g, [])}
    out = []
    for x in s:
        assert os.path.exists(os.path.join(ROOT, "content", "us-tx/science", g, x + ".json")), (g, x)
        out.append(("content", "us-tx/science/" + g, x))
        if x in keys:
            k = keys[x]
            pre = k.split("_", 1)[0]
            usg = _US.get(pre) or "grade-" + pre[1:]
            assert os.path.exists(os.path.join(HERE, "gen_us_science_%s.py" % k)), k
            out.append(("gen", "gen_us_science_%s.py" % k, "us/science/%s/%s" % (usg, x)))
        else:
            out.append(("gen", "tx_own.py %s %s" % (g, x), "us-tx/science/%s/%s" % (g, x)))
    return out


def SS(path, *s):
    """US social studies unit and new variants (us_ss.py)"""
    out = []
    for x in s:
        assert os.path.exists(os.path.join(ROOT, "content", "us/social-studies", path, x + ".json")), (path, x)
        out += [("content", "us/social-studies/" + path, x), ("gen", "us_ss.py %s %s" % (path, x), "us/social-studies/%s/%s" % (path, x))]
    return out


def AP(*s):
    return [("content", "us/ap/us-history", x) for x in s]


def OWN(periods, n=500):
    """the AP U.S. History question makers of these periods, as own questions"""
    import uk_gcse_own, us_ap_ush
    name = "staar_ush" + "".join(map(str, periods))
    mk = []
    for p in periods:
        mk += [(5, us_ap_ush.MAKERS["ush_terms%d" % p]), (3, us_ap_ush.MAKERS["ush_events%d" % p]), (2, us_ap_ush.MAKERS["ush_cause%d" % p]),
               (2, us_ap_ush.MAKERS["ush_people%d" % p]), (1, us_ap_ush.MAKERS["ush_period%d" % p])]
    uk_gcse_own.MAKERS[name] = mk
    return "%s:%d" % (name, n)


NR, CA, GM, DA = ("Numerical Representations and Relationships", "Computations and Algebraic Relationships", "Geometry and Measurement",
                  "Data Analysis and Personal Financial Literacy")


def USM(g, *s):                     # US (Common Core) math unit and new variants of it
    return _x("us/math/grade-%d" % g, *s)


EXTRA = {(4, "lines-angles-and-symmetry"): ("measuring-angles", "lines-angles-shapes", "line-symmetry"),
         (5, "coordinate-plane-and-measurement"): ("coordinate-plane", "measurement-conversions"),
         (7, "probability"): ("probability", "compound-probability"),
         (7, "data-and-sampling"): ("random-sampling", "comparing-data-distributions"),
         (8, "transformations-and-angles"): ("transformations", "congruence-and-similarity", "angle-relationships-parallel-lines"),
         (8, "pythagorean-theorem-and-distance"): ("pythagorean-theorem", "distance-on-coordinate-plane")}


OTHER = {(4, "lines-angles-and-symmetry"): [("au/maths/year-4", "comparing-angles", "symmetry"), ("ca-bc/math/grade-4", "line-symmetry", "regular-and-irregular-polygons"),
                                            ("ca-on/math/grade-4", "angles-and-rectangles"), ("au/maths/year-5", "measuring-angles")],
         (5, "coordinate-plane-and-measurement"): [("ca-on/math/grade-5", "coordinates-and-transformations", "metric-conversions"),
                                                   ("au/maths/year-5", "coordinates-and-transformations", "metric-units")],
         (7, "data-and-sampling"): [("au/maths/year-7", "mean-median-mode-and-range", "stem-and-leaf-plots"), ("ca-bc/math/grade-8", "central-tendency"),
                                    ("ca-on/math/grade-7", "circle-graphs-and-data")],
         (8, "pythagorean-theorem-and-distance"): [("au/maths/year-8", "pythagoras-theorem"), ("ca-bc/math/grade-8", "pythagorean-theorem"),
                                                   ("ca-on/math/grade-8", "pythagorean-theorem"), ("uk/maths/year-9", "pythagoras-theorem")]}


def _other(g, slug):
    out = []
    for path, *s in OTHER.get((g, slug), []):
        out += _x(path, *s)
    return out


def _m(g, rows):
    return [U(slug, dom, title, kb, ks, std, M(g, *src) + (USM(g, *EXTRA[(g, slug)]) if (g, slug) in EXTRA else []) + _other(g, slug)) for slug, dom, title, kb, ks, std, src in rows]


def grade_3_math():
    return _m(3, [
        ("place-value-and-comparing-numbers", NR, "Place Value, Comparing and Rounding", "Each place is worth 10 times the place to its right.",
         "Read and write numbers to 100,000, compare and order them, and round to the nearest 10 or 100.",
         "compose and decompose numbers to 100,000, compare and order whole numbers, and round to the nearest 10 or 100 (3.2)",
         ("place-value-to-100000", "comparing-and-ordering-numbers", "rounding-and-estimating")),
        ("fractions", NR, "Fractions", "A fraction names equal parts of one whole.",
         "Name fractions with pictures and number lines, find equivalent fractions and compare fractions.",
         "represent fractions with denominators 2, 3, 4, 6 and 8, on number lines, and compare and find equivalent fractions (3.3)",
         ("fractions", "fractions-on-a-number-line", "equivalent-and-comparing-fractions")),
        ("addition-and-subtraction", CA, "Adding and Subtracting within 1,000", "Line up the places, then regroup when needed.",
         "Add and subtract within 1,000, solve one- and two-step problems and tell odd and even numbers.",
         "solve one-step and two-step problems with addition and subtraction within 1,000 and determine whether a number is even or odd (3.4A, 3.4E)",
         ("adding-and-subtracting-within-1000", "odd-and-even-numbers")),
        ("multiplication-and-division", CA, "Multiplication and Division", "Multiplication and division are related facts.",
         "Know the facts to 10 × 10, divide with arrays and equal groups, and multiply a two-digit number by a one-digit number.",
         "recall facts to 10 × 10, multiply a two-digit number by a one-digit number and determine quotients (3.4D–3.4K)",
         ("multiplication-facts", "division-facts", "multiplying-two-digit-by-one-digit")),
        ("word-problems-and-input-output-tables", CA, "Word Problems and Input-Output Tables", "Read the problem, choose the operation, then check.",
         "Solve multiplication and division word problems, find missing factors and complete input-output tables.",
         "solve one-step and two-step problems with multiplication and division and represent relationships with input-output tables (3.5)",
         ("multiplication-and-division-word-problems", "missing-factors-and-input-output-tables")),
        ("figures-area-and-perimeter", GM, "Figures, Area and Perimeter", "Area covers the inside; perimeter goes around.",
         "Classify two- and three-dimensional figures, find area by counting squares and multiplying, and find perimeter.",
         "classify figures by attributes, determine area of rectangles and composite figures, and determine perimeter (3.6, 3.7B)",
         ("2d-and-3d-figures", "area", "perimeter")),
        ("time-liquid-volume-and-weight", GM, "Time, Liquid Volume and Weight", "Count on in minutes to find elapsed time.",
         "Find start, end and elapsed times, and measure liquid volume and weight with the right units.",
         "determine elapsed time in minutes and measure liquid volume (capacity) and weight (3.7C–3.7E)",
         ("time-intervals", "liquid-volume-and-weight")),
        ("data-and-personal-financial-literacy", DA, "Data and Personal Financial Literacy", "Read the scale before you read the bar.",
         "Read frequency tables, dot plots and bar graphs, count coins and bills, and make smart choices with money.",
         "summarize data in frequency tables, dot plots, pictographs and bar graphs, and explain income, saving, spending and credit (3.8, 3.9)",
         ("frequency-tables-dot-plots-and-bar-graphs", "personal-financial-literacy", "value-of-coins-and-bills")),
    ])


def grade_4_math():
    return _m(4, [
        ("whole-numbers-place-value-and-rounding", NR, "Whole Numbers, Place Value and Rounding", "Each place is worth 10 times the place to its right.",
         "Read numbers to 1,000,000,000, compare and order them, round them and estimate.",
         "represent, compare and order whole numbers to 1,000,000,000 and round to the nearest 10, 100 or 1,000 (4.2A–4.2D, 4.4G)",
         ("place-value-to-billions", "comparing-and-rounding-whole-numbers", "estimating-with-rounding-and-compatible-numbers")),
        ("decimals", NR, "Decimals", "Tenths and hundredths are fractions with 10 and 100.",
         "Read and write decimals to hundredths, relate them to fractions and compare them on a number line.",
         "represent decimals to hundredths, relate decimals to fractions with denominators 10 and 100, and compare decimals (4.2E–4.2H)",
         ("decimals-tenths-and-hundredths", "comparing-decimals-and-number-lines")),
        ("fractions", NR, "Fractions", "Equivalent fractions name the same amount.",
         "Decompose fractions, find equivalent fractions, compare fractions and add and subtract fractions with like denominators.",
         "decompose fractions, determine equivalent fractions, compare fractions and add and subtract fractions with equal denominators (4.3)",
         ("decomposing-fractions", "equivalent-and-comparing-fractions", "adding-and-subtracting-fractions")),
        ("addition-subtraction-and-multi-step-problems", CA, "Addition, Subtraction and Multi-Step Problems", "Draw a strip diagram to see the problem.",
         "Add and subtract whole numbers and decimals, and solve multi-step problems with strip diagrams and equations.",
         "add and subtract whole numbers and decimals to hundredths and represent multi-step problems with strip diagrams and equations (4.4A, 4.5A)",
         ("adding-and-subtracting-whole-numbers-and-decimals", "multi-step-problems-and-strip-diagrams")),
        ("multiplication", CA, "Multiplication", "Break numbers into place-value parts to multiply.",
         "Multiply by 10 and 100, multiply up to four digits by one digit and two digits by two digits.",
         "multiply a whole number by 10 and 100, up to four digits by one digit, and two digits by two digits (4.4B–4.4D)",
         ("multiplying-by-10-and-100", "multiplying-by-one-digit-numbers", "multiplying-two-digit-numbers")),
        ("division-word-problems-and-patterns", CA, "Division, Word Problems and Patterns", "Divide, then check by multiplying.",
         "Divide up to four digits by one digit, solve multiplication and division word problems and find number patterns.",
         "divide up to four-digit dividends by one-digit divisors, solve problems and generate numerical patterns (4.4E–4.4H, 4.5B)",
         ("long-division", "multiplication-and-division-word-problems", "input-output-tables-and-number-patterns")),
        ("lines-angles-and-symmetry", GM, "Lines, Angles and Symmetry", "A right angle measures exactly 90°.",
         "Identify points, lines, rays and angles, classify triangles, find lines of symmetry and measure angles.",
         "identify geometric parts, lines of symmetry and classify figures, and measure and draw angles (4.6, 4.7)",
         ("lines-angles-and-triangles", "lines-of-symmetry", "measuring-angles")),
        ("measurement-area-and-perimeter", GM, "Measurement, Area and Perimeter", "Bigger unit, smaller number.",
         "Convert units within one system, solve measurement problems and use area and perimeter formulas.",
         "convert measurements, solve problems with length, time, liquid volume, mass and money, and use area and perimeter formulas (4.5D, 4.8)",
         ("measurement-conversions", "measurement-word-problems", "area-and-perimeter-formulas")),
        ("data-and-personal-financial-literacy", DA, "Data and Personal Financial Literacy", "Count every item on a dot plot.",
         "Read frequency tables, dot plots and stem-and-leaf plots, and make choices about income, saving and budgets.",
         "represent and solve problems with frequency tables, dot plots and stem-and-leaf plots, and explain financial decisions (4.9, 4.10)",
         ("frequency-tables-dot-plots-and-stem-and-leaf-plots", "personal-financial-literacy")),
    ])


def grade_5_math():
    return _m(5, [
        ("decimals-and-number-properties", NR, "Decimals and Number Properties", "Line up the decimal points to compare.",
         "Read decimals to thousandths, compare and round them, and tell prime and composite numbers.",
         "represent, compare and round decimals to thousandths and classify numbers as prime or composite (5.2, 5.4A)",
         ("decimal-place-value-to-thousandths", "comparing-and-rounding-decimals", "prime-and-composite-numbers")),
        ("whole-number-operations", CA, "Multiplying and Dividing Whole Numbers", "Estimate first so you can check the answer.",
         "Multiply three-digit by two-digit numbers, divide by two-digit divisors and estimate.",
         "estimate, multiply with fluency a three-digit by a two-digit number and divide up to four digits by two digits (5.3A–5.3C)",
         ("multiplying-three-digit-by-two-digit-numbers", "dividing-by-two-digit-divisors", "estimating")),
        ("decimal-operations", CA, "Operations with Decimals", "Count the decimal places to place the point.",
         "Add, subtract, multiply and divide decimals and solve problems with them.",
         "add, subtract, multiply and divide decimals to hundredths (5.3D–5.3G, 5.3K)",
         ("adding-and-subtracting-decimals", "multiplying-decimals", "dividing-decimals")),
        ("fraction-operations", CA, "Operations with Fractions", "Use a common denominator to add or subtract.",
         "Add and subtract fractions with unlike denominators, multiply fractions by whole numbers and divide with unit fractions.",
         "add and subtract positive rational numbers, multiply a whole number and a fraction, and divide with unit fractions (5.3H–5.3L)",
         ("adding-and-subtracting-fractions", "multiplying-whole-numbers-and-fractions", "dividing-with-unit-fractions")),
        ("expressions-equations-and-patterns", CA, "Expressions, Equations and Patterns", "Parentheses first, then multiply and divide.",
         "Use the order of operations, write equations for multi-step problems and graph numerical patterns.",
         "simplify expressions with the order of operations, represent multi-step problems with equations and generate numerical patterns (5.4)",
         ("order-of-operations", "multi-step-problems-and-equations", "numerical-patterns-and-graphs")),
        ("geometry-and-volume", GM, "Figures, Area and Volume", "Volume = length × width × height.",
         "Classify two-dimensional figures and find perimeter, area and volume of rectangular prisms.",
         "classify two-dimensional figures and solve problems with perimeter, area and volume (5.4H, 5.5, 5.6)",
         ("classifying-two-dimensional-figures", "volume-of-rectangular-prisms", "perimeter-area-and-volume-problems")),
        ("coordinate-plane-and-measurement", GM, "Coordinate Plane and Measurement", "Over first (x), then up (y).",
         "Graph points in the first quadrant and convert units of measurement.",
         "graph ordered pairs in the first quadrant and convert units within a measurement system (5.7, 5.8)",
         ("coordinate-plane", "measurement-conversions")),
        ("data-and-personal-financial-literacy", DA, "Data and Personal Financial Literacy", "A scatterplot shows how two things are related.",
         "Read dot plots, stem-and-leaf plots and scatterplots, and plan budgets, taxes and savings.",
         "represent and solve problems with data, and explain taxes, payment methods, records and budgets (5.9, 5.10)",
         ("data-and-scatterplots", "personal-financial-literacy")),
    ])


def grade_6_math():
    return _m(6, [
        ("integers-and-rational-numbers", NR, "Integers and Rational Numbers", "Farther left on the number line means smaller.",
         "Classify rational numbers, compare and order them, and change between fractions, decimals and percents.",
         "classify, compare and order rational numbers and represent them as fractions, decimals and percents (6.2, 6.4E–6.4G)",
         ("integers-and-rational-numbers", "comparing-and-ordering-rational-numbers", "fractions-decimals-and-percents")),
        ("operations-with-integers", CA, "Operations with Integers", "Same signs add; different signs subtract.",
         "Add, subtract, multiply and divide integers.",
         "add, subtract, multiply and divide integers fluently (6.3C, 6.3D)",
         ("adding-and-subtracting-integers", "multiplying-and-dividing-integers")),
        ("fractions-and-decimals", CA, "Dividing Fractions and Decimal Operations", "To divide by a fraction, multiply by its reciprocal.",
         "Divide fractions and multiply and divide decimals.",
         "multiply and divide positive rational numbers fluently (6.3A, 6.3E)",
         ("dividing-fractions", "multiplying-and-dividing-decimals")),
        ("ratios-rates-and-percents", NR, "Ratios, Rates and Percents", "A unit rate compares to 1.",
         "Use ratios, rates and ratio tables, solve percent problems and convert units.",
         "represent ratios and rates, solve problems with percents, and convert units with ratios (6.4, 6.5)",
         ("ratios-and-rates", "ratio-tables-and-graphs", "percent-problems", "converting-units")),
        ("expressions-and-relationships", CA, "Expressions and Relationships", "Exponents first, then multiply and divide.",
         "Evaluate expressions with exponents, write equivalent expressions and describe independent and dependent quantities.",
         "generate equivalent expressions, evaluate expressions and describe independent and dependent quantities (6.6, 6.7)",
         ("exponents-and-order-of-operations", "expressions-and-equations", "equivalent-expressions", "independent-and-dependent-quantities")),
        ("equations-and-inequalities", CA, "Equations and Inequalities", "Do the same thing to both sides.",
         "Write and solve one-variable, one-step equations and inequalities.",
         "write and solve one-variable, one-step equations and inequalities (6.9, 6.10)",
         ("one-step-equations", "one-step-inequalities")),
        ("geometry-and-measurement", GM, "Geometry and Measurement", "The angles of a triangle add to 180°.",
         "Use triangle properties, find area of triangles, parallelograms and trapezoids, find volume and graph points.",
         "use triangle properties, determine area and volume, and graph points in all four quadrants (6.8, 6.11)",
         ("triangle-properties", "area-of-triangles-parallelograms-and-trapezoids", "volume-of-rectangular-prisms", "coordinate-plane")),
        ("data-and-personal-financial-literacy", DA, "Data Analysis and Personal Financial Literacy", "The median is the middle value.",
         "Read dot plots, histograms and box plots, find mean, median, range and IQR, and make financial decisions.",
         "represent and summarize data, and explain checking accounts, credit and income (6.12–6.14)",
         ("dot-plots-histograms-and-box-plots", "mean-median-range-and-iqr", "categorical-data-and-relative-frequency", "personal-financial-literacy")),
    ])


def grade_7_math():
    return _m(7, [
        ("rational-numbers", NR, "Rational Numbers", "A negative times a negative is positive.",
         "Classify rational numbers and add, subtract, multiply and divide them in problems.",
         "classify rational numbers and add, subtract, multiply and divide rational numbers fluently (7.2, 7.3)",
         ("sets-of-rational-numbers", "adding-and-subtracting-rational-numbers", "multiplying-and-dividing-rational-numbers", "rational-number-word-problems")),
        ("proportional-relationships", NR, "Proportional Relationships", "In y = kx, k is the constant of proportionality.",
         "Find unit rates and constant rates of change and identify the constant of proportionality.",
         "represent constant rates of change, unit rates and the constant of proportionality (7.4A–7.4D)",
         ("constant-rate-of-change", "unit-rates-with-fractions", "constant-of-proportionality")),
        ("percents-and-financial-literacy", DA, "Percents and Personal Financial Literacy", "Percent change = change ÷ original.",
         "Solve percent increase and decrease, sales tax, income tax, budgets, interest and net worth problems.",
         "solve problems with percents, and calculate sales tax, income tax, budgets, net worth and interest (7.4D, 7.13)",
         ("percent-increase-and-decrease", "sales-tax-income-tax-and-budgets", "interest-net-worth-and-incentives")),
        ("similarity-scale-and-conversions", GM, "Similar Figures, Scale Drawings and Conversions", "Corresponding sides of similar figures are proportional.",
         "Convert between measurement systems, find missing sides of similar figures and use scale drawings.",
         "convert between measurement systems and solve problems with similar figures and scale drawings (7.4E, 7.5)",
         ("converting-between-measurement-systems", "similar-figures", "scale-drawings")),
        ("circles-area-and-volume", GM, "Circles, Area, Surface Area and Volume", "Area of a circle = πr².",
         "Find circumference and area of circles, area of composite figures, volume and surface area.",
         "determine circumference and area of circles, area of composite figures, and volume and surface area of prisms and pyramids (7.8, 7.9)",
         ("circumference-and-area-of-circles", "area-of-composite-figures", "volume-of-prisms-and-pyramids", "lateral-and-total-surface-area")),
        ("equations-and-inequalities", CA, "Equations and Inequalities", "Undo the steps in reverse order.",
         "Represent linear relationships and write and solve two-step equations and inequalities, including with angles.",
         "represent linear relationships, write and solve two-step equations and inequalities and use them with angles (7.7, 7.10, 7.11)",
         ("linear-relationships", "two-step-equations", "two-step-inequalities", "equations-with-angles-and-triangles")),
        ("probability", DA, "Probability", "Probability = favorable outcomes ÷ total outcomes.",
         "Find experimental and theoretical probability, make predictions and find sample spaces for compound events.",
         "represent sample spaces, find probabilities of simple and compound events and make predictions (7.6A–7.6I)",
         ("probability-and-predictions", "sample-spaces-and-compound-events")),
        ("data-and-sampling", DA, "Data, Samples and Comparisons", "A random sample represents the whole population.",
         "Make inferences from random samples and compare two data sets with dot plots and box plots.",
         "make inferences from random samples and compare two populations with dot plots and box plots (7.6F, 7.12)",
         ("random-samples-and-inferences", "comparing-data-with-dot-plots-and-box-plots")),
    ])


def grade_8_math():
    return _m(8, [
        ("real-numbers-and-scientific-notation", NR, "Real Numbers and Scientific Notation", "√50 is between 7 and 8.",
         "Classify and order real numbers, approximate irrational numbers and write numbers in scientific notation.",
         "classify and order real numbers, approximate irrational numbers and convert to scientific notation (8.2)",
         ("sets-of-real-numbers", "approximating-irrational-numbers", "ordering-real-numbers", "scientific-notation")),
        ("proportional-and-linear-relationships", CA, "Proportional and Linear Relationships", "Slope = rise ÷ run.",
         "Find slope, tell proportional from non-proportional relationships, write linear equations and identify functions.",
         "use slope, distinguish proportional and non-proportional relationships, write linear equations and identify functions (8.4, 8.5)",
         ("proportional-and-non-proportional-relationships", "slope", "writing-linear-equations", "functions")),
        ("equations-and-systems", CA, "Equations and Systems", "Collect the variables on one side.",
         "Solve equations with variables on both sides and find the solution of a system of two linear equations.",
         "write and solve equations with variables on both sides and identify solutions of systems of equations (8.8, 8.9)",
         ("equations-with-variables-on-both-sides", "systems-of-equations")),
        ("transformations-and-angles", GM, "Transformations and Angle Relationships", "A dilation changes size, not shape.",
         "Describe translations, reflections, rotations and dilations, and use angle relationships with parallel lines.",
         "describe transformations and dilations on the coordinate plane and use angle relationships (8.3, 8.8D, 8.10)",
         ("transformations", "dilations", "angle-relationships-and-parallel-lines")),
        ("pythagorean-theorem-and-distance", GM, "Pythagorean Theorem and Distance", "a² + b² = c².",
         "Use the Pythagorean theorem to find missing sides and the distance between two points.",
         "use the Pythagorean theorem and its converse and determine the distance between two points (8.6C, 8.7C, 8.7D)",
         ("pythagorean-theorem", "distance-on-the-coordinate-plane")),
        ("volume-and-surface-area", GM, "Volume and Surface Area", "A cone holds one third of a cylinder.",
         "Find volume of cylinders, cones and spheres and surface area of prisms and cylinders.",
         "solve problems with the volume of cylinders, cones and spheres and the surface area of prisms and cylinders (8.6, 8.7A, 8.7B)",
         ("volume-of-cylinders-cones-and-spheres", "surface-area-of-prisms-and-cylinders")),
        ("data-and-statistics", DA, "Data and Statistics", "A trend line follows the pattern of the points.",
         "Use scatterplots and trend lines, find mean absolute deviation and use random samples.",
         "use scatterplots and trend lines, mean absolute deviation and random samples (8.5C, 8.5D, 8.11)",
         ("scatterplots-and-trend-lines", "mean-absolute-deviation", "random-samples-and-simulations")),
        ("personal-financial-literacy", DA, "Personal Financial Literacy", "Compound interest earns interest on interest.",
         "Compare credit and loans, saving and investing, payment methods and ways to pay for college.",
         "analyze the cost of credit, the time value of money, payment methods and ways to pay for college (8.12)",
         ("cost-of-credit-and-loans", "saving-and-investing-over-time", "payment-methods-and-financial-responsibility", "paying-for-college")),
    ])


A1N, A1D, A1W, A1Q, A1E = ("Number and Algebraic Methods", "Describing and Graphing Linear Functions, Equations, and Inequalities",
                           "Writing and Solving Linear Functions, Equations, and Inequalities", "Quadratic Functions and Equations",
                           "Exponential Functions and Equations")


def algebra_i():
    return _m("algebra-1", [
        ("functions-domain-and-range", A1D, "Functions, Domain and Range", "Each input has exactly one output.",
         "Decide whether a relation is a function, use function notation and find domain and range.",
         "decide whether relations are functions, use function notation and determine domain and range (A.2A, A.12A, A.12B)",
         ("functions-and-function-notation", "domain-and-range")),
        ("slope-and-graphing-linear-functions", A1D, "Slope and Graphing Linear Functions", "In y = mx + b, m is the slope.",
         "Find slope and rate of change, graph linear functions and describe how changing m and b moves the graph.",
         "calculate rate of change, graph linear functions and determine the effects of changes on the graph (A.3A–A.3E)",
         ("slope-and-rate-of-change", "graphing-linear-functions", "transformations-of-linear-functions")),
        ("writing-linear-equations", A1W, "Writing Linear Equations", "Parallel lines have equal slopes.",
         "Write linear equations from points, slopes and graphs, including parallel, perpendicular and direct variation.",
         "write linear equations in different forms, including parallel and perpendicular lines and direct variation (A.2B–A.2G)",
         ("writing-linear-equations", "parallel-and-perpendicular-lines", "direct-variation")),
        ("linear-equations-and-inequalities", A1W, "Linear Equations and Inequalities", "Flip the sign when you multiply by a negative.",
         "Solve linear equations and inequalities, and solve formulas for a given variable.",
         "solve linear equations and inequalities and solve literal equations for a given variable (A.5A, A.5B, A.12E)",
         ("solving-linear-equations", "linear-inequalities", "literal-equations-and-formulas")),
        ("systems-and-lines-of-fit", A1W, "Systems and Lines of Fit", "The solution is where the lines meet.",
         "Solve systems of linear equations and inequalities and use correlation and lines of best fit.",
         "solve systems of linear equations and inequalities and use correlation coefficients and lines of fit (A.2I, A.3F–A.3H, A.4, A.5C)",
         ("systems-of-linear-equations", "systems-of-linear-inequalities", "correlation-and-lines-of-fit")),
        ("polynomials-and-factoring", A1N, "Polynomials and Factoring", "Factor out the greatest common factor first.",
         "Add, subtract, multiply and divide polynomials and factor trinomials and differences of squares.",
         "add, subtract, multiply and divide polynomials and factor them (A.10)",
         ("polynomial-operations", "dividing-polynomials", "factoring")),
        ("quadratic-functions", A1Q, "Quadratic Functions", "The vertex is the turning point of the parabola.",
         "Graph quadratic functions, find the vertex, axis and zeros, write quadratic functions and describe transformations.",
         "graph quadratic functions, write them from key attributes and determine the effects of changes on the graph (A.6, A.7)",
         ("graphing-quadratic-functions", "writing-quadratic-functions", "transformations-of-quadratic-functions")),
        ("quadratic-equations-and-radicals", A1Q, "Quadratic Equations, Exponents and Radicals", "Set the equation equal to 0 before factoring.",
         "Solve quadratic equations by factoring, square roots and the quadratic formula, and simplify exponents and radicals.",
         "solve quadratic equations and simplify numerical radical expressions and expressions with exponents (A.8, A.11)",
         ("solving-quadratic-equations", "exponents-and-radicals")),
        ("exponential-functions-and-sequences", A1E, "Exponential Functions and Sequences", "Growth multiplies; linear change adds.",
         "Use exponential growth and decay and arithmetic and geometric sequences.",
         "write and graph exponential functions and identify terms of arithmetic and geometric sequences (A.9, A.12C, A.12D)",
         ("exponential-functions", "arithmetic-and-geometric-sequences")),
    ])


RV, RL, RI, RW, RE = ("Vocabulary and Reading Skills", "Understanding and Analysis of Literary Texts", "Understanding and Analysis of Informational Texts",
                      "Composition: Revising", "Composition: Editing")


def _r(rows):
    return [U(slug, dom, title, kb, ks, std, [x for g, ss in src for x in L(g, *ss)]) for slug, dom, title, kb, ks, std, src in rows]


def grade_3_reading():
    return _r([
        ("vocabulary", RV, "Vocabulary", "Use clues around a word to find its meaning.",
         "Use context clues, prefixes, suffixes and roots, and tell literal from figurative language and shades of meaning.",
         "use context, affixes and roots to determine meaning and distinguish literal and nonliteral language (3.3, 3.10D)",
         [(3, ("context-clues", "prefixes-and-suffixes", "root-words", "shades-of-meaning", "literal-and-nonliteral-language"))]),
        ("literary-texts", RL, "Literary Texts", "The central message is what the story teaches.",
         "Describe characters, find the central message of fables and folktales, tell the order of events and the point of view.",
         "infer themes, explain characters and plot, and identify point of view in literary texts (3.6, 3.7, 3.9)",
         [(3, ("character-traits-and-feelings", "fables-folktales-and-central-message", "sequence", "point-of-view"))]),
        ("informational-texts", RI, "Informational Texts", "The main idea is what the whole text is about.",
         "Find the main idea and details, use text features and explain cause and effect.",
         "identify main idea, text features and organizational patterns such as cause and effect (3.9D)",
         [(3, ("main-idea-and-details", "text-features", "cause-and-effect"))]),
        ("revising-grammar", RW, "Revising: Grammar", "The verb must agree with its subject.",
         "Choose the right nouns, verbs, adjectives and conjunctions to make sentences correct and clear.",
         "edit and revise drafts using complete sentences, verb tense, agreement, adjectives and conjunctions (3.11D)",
         [(3, ("parts-of-speech", "plural-nouns", "irregular-verbs", "verb-tenses", "subject-verb-agreement", "comparative-and-superlative", "conjunctions", "abstract-nouns"))]),
        ("editing-conventions", RE, "Editing: Capitalization, Punctuation and Spelling", "Names, places and holidays start with capitals.",
         "Use capital letters, commas, quotation marks and apostrophes correctly and spell words with suffixes.",
         "edit drafts for capitalization, punctuation including apostrophes and commas, and spelling (3.2B, 3.11D)",
         [(3, ("capitalization", "commas-and-quotation-marks", "possessive-nouns", "spelling-with-suffixes"))]),
    ])


def grade_4_reading():
    return _r([
        ("vocabulary", RV, "Vocabulary", "Greek and Latin roots help with new words.",
         "Use Greek and Latin roots, synonyms and antonyms, idioms, adages and figurative language to find meaning.",
         "use roots, affixes and context to determine meaning, and explain figurative language (4.3, 4.10D)",
         [(4, ("greek-and-latin-roots", "synonyms-and-antonyms", "idioms-adages-and-proverbs", "similes-and-metaphors")),
          (3, ("context-clues", "shades-of-meaning", "literal-and-nonliteral-language"))]),
        ("literary-texts", RL, "Literary Texts", "A theme is a lesson the whole story shows.",
         "Find themes, tell how poems, drama and prose differ, and describe characters and points of view.",
         "infer themes, explain structure in poetry, drama and prose, and analyze characters (4.6, 4.7, 4.9)",
         [(4, ("theme", "poems-drama-and-prose")), (3, ("character-traits-and-feelings", "point-of-view"))]),
        ("informational-texts", RI, "Informational Texts", "Text structure shows how ideas are organized.",
         "Recognize text structure, compare firsthand and secondhand accounts and find reasons and evidence.",
         "recognize organizational patterns, compare accounts and explain how authors use reasons and evidence (4.9D, 4.10)",
         [(4, ("text-structure", "firsthand-and-secondhand-accounts", "reasons-and-evidence")), (3, ("main-idea-and-details",))]),
        ("revising-sentences", RW, "Revising: Sentences", "A sentence needs a subject and a verb.",
         "Fix fragments and run-ons and use relative pronouns, progressive tenses, modal auxiliaries, adjectives and prepositional phrases.",
         "edit and revise drafts for complete sentences, verb tenses, pronouns, adjectives and prepositional phrases (4.11D)",
         [(4, ("fragments-and-run-ons", "relative-pronouns-and-adverbs", "progressive-verb-tenses", "modal-auxiliaries", "order-of-adjectives", "prepositional-phrases"))]),
        ("editing-conventions", RE, "Editing: Capitalization, Punctuation and Word Choice", "Their, there and they’re are different words.",
         "Use capital letters, commas and quotation marks and choose between commonly confused words.",
         "edit drafts for capitalization, punctuation and correct use of frequently confused words (4.11D)",
         [(4, ("capitalization", "commas-and-quotation-marks", "commonly-confused-words"))]),
    ])


RLT = "Understanding and Analysis of Literary and Informational Texts"


def grade_5_reading():
    return _r([
        ("vocabulary", RV, "Vocabulary", "Homographs are spelled the same but mean different things.",
         "Use Greek and Latin roots, homographs, synonyms, idioms and figurative language to find meaning.",
         "use roots, affixes and context to determine meaning, and explain figurative language (5.3, 5.10D)",
         [(5, ("greek-and-latin-roots", "homographs", "figurative-language")), (4, ("synonyms-and-antonyms", "idioms-adages-and-proverbs", "similes-and-metaphors")),
          (6, ("greek-and-latin-affixes",))]),
        ("literary-and-informational-texts", RLT, "Reading Literary and Informational Texts", "An inference uses clues plus what you know.",
         "Make inferences, find themes, summarize, recognize text structure and evaluate reasons and evidence.",
         "make inferences, infer themes, summarize and analyze literary and informational texts (5.6F, 5.6G, 5.7, 5.9)",
         [(5, ("making-inferences", "summarizing")), (4, ("theme", "poems-drama-and-prose", "text-structure", "reasons-and-evidence", "firsthand-and-secondhand-accounts"))]),
        ("revising-and-editing", RW, "Revising and Editing", "Keep the verb tense the same unless time changes.",
         "Use conjunctions, perfect tenses and consistent tense, and edit commas, titles and commonly confused words.",
         "edit and revise drafts for complete sentences, verb tenses, conjunctions and punctuation (5.11D)",
         [(5, ("conjunctions-prepositions-and-interjections", "correlative-conjunctions", "perfect-verb-tenses", "verb-tense-shifts",
               "commas-in-a-series-and-after-introductions", "commas-with-yes-no-tag-questions-and-names", "punctuating-titles")), (4, ("commonly-confused-words",))]),
    ])


def grade_6_reading():
    return _r([
        ("vocabulary", RV, "Vocabulary", "Connotation is the feeling a word carries.",
         "Use Greek and Latin affixes, analogies, connotation and denotation, and personification.",
         "use affixes and context to determine meaning, explain connotation and figurative language (6.2, 6.9D)",
         [(6, ("greek-and-latin-affixes", "word-relationships-and-analogies", "connotation-and-denotation", "personification-and-figurative-language"))]),
        ("literary-and-informational-texts", RLT, "Reading Literary and Informational Texts", "A claim needs evidence to support it.",
         "Analyze point of view, themes and inferences, find the central idea and identify claims and evidence.",
         "analyze point of view, infer themes, determine central ideas, and identify claims and evidence (6.6F, 6.6G, 6.7, 6.8E)",
         [(6, ("narrators-point-of-view", "central-idea", "claims-and-evidence")), (5, ("making-inferences", "summarizing")), (4, ("theme",))]),
        ("revising-and-editing", RW, "Revising and Editing", "Each pronoun needs a clear antecedent.",
         "Combine sentences, fix pronoun shifts and vague pronouns, and edit pronoun case and punctuation.",
         "edit and revise drafts to combine sentences and for pronouns and punctuation (6.11D)",
         [(6, ("combining-sentences", "pronoun-shifts-and-vague-pronouns", "pronoun-case", "intensive-pronouns", "commas-parentheses-and-dashes"))]),
    ])


def grade_7_reading():
    return _r([
        ("vocabulary", RV, "Vocabulary, Allusions and Word Choice", "An allusion points to a known story or event.",
         "Use Greek and Latin roots, recognize allusions, connotation and analogies, and choose concise words.",
         "use roots and context to determine meaning and explain allusions and author’s word choice (7.2, 7.9D)",
         [(7, ("greek-and-latin-roots", "allusions", "concise-language")), (6, ("connotation-and-denotation", "word-relationships-and-analogies"))]),
        ("literary-and-informational-texts", RLT, "Reading Literary and Informational Texts", "A strong argument has relevant evidence.",
         "Infer themes, analyze poetry, identify the author’s point of view and evaluate arguments.",
         "infer themes, explain sound devices, and analyze the author’s point of view and arguments (7.7A, 7.8B, 7.8E, 7.9A)",
         [(7, ("theme", "sound-devices-in-poetry", "authors-point-of-view", "evaluating-arguments")), (6, ("narrators-point-of-view", "claims-and-evidence"))]),
        ("revising-and-editing", RW, "Revising and Editing", "Place a modifier next to the word it describes.",
         "Revise sentence types, modifiers, phrases and clauses, and edit commas and spelling.",
         "edit and revise drafts for sentence variety, modifiers, punctuation and spelling (7.11D)",
         [(7, ("simple-compound-and-complex-sentences", "misplaced-and-dangling-modifiers", "phrases-and-clauses", "coordinate-adjectives",
               "commonly-misspelled-words")), (6, ("commas-parentheses-and-dashes",))]),
    ])


def grade_8_reading():
    return _r([
        ("vocabulary", RV, "Vocabulary and Word Choice", "Words can share a meaning but differ in feeling.",
         "Use Greek and Latin roots, shades of connotation, verbal irony, puns and allusions.",
         "use roots and context to determine meaning and explain word choice and figurative language (8.2, 8.9D)",
         [(8, ("greek-and-latin-roots", "shades-of-connotation", "verbal-irony-and-puns")), (7, ("allusions", "concise-language"))]),
        ("literary-and-informational-texts", RLT, "Reading Literary and Informational Texts", "Dramatic irony: the reader knows more than the character.",
         "Analyze dialogue, character and dramatic irony, and evaluate evidence and conflicting information.",
         "analyze characters and irony, and evaluate evidence and conflicting information (8.6H, 8.7B, 8.8E, 8.9E)",
         [(8, ("dialogue-and-character", "dramatic-irony", "relevant-and-irrelevant-evidence", "conflicting-information")),
          (7, ("theme", "evaluating-arguments"))]),
        ("revising-and-editing", RW, "Revising and Editing", "Active voice says who does the action.",
         "Use active and passive voice, verb moods and verbals, and edit ellipses, dashes and commas.",
         "edit and revise drafts for voice, mood, verbals and punctuation (8.11D)",
         [(8, ("active-and-passive-voice", "verb-moods", "shifts-in-voice-and-mood", "verbals", "ellipses-and-dashes")), (7, ("coordinate-adjectives",))]),
    ])


def english_i():
    return _r([
        ("revising-and-editing", RW, "Revising and Editing", "Parallel items share the same form.",
         "Revise sentence structure with phrases, clauses and parallelism, and edit punctuation and word forms.",
         "edit and revise drafts for sentence structure, parallelism, punctuation and word forms (E1.9D)",
         [("english-1", ("parallel-structure", "types-of-phrases", "noun-relative-and-adverbial-clauses", "semicolons-and-conjunctive-adverbs", "colons",
                         "word-forms-and-suffixes")),
          (8, ("shifts-in-voice-and-mood", "active-and-passive-voice", "verbals", "ellipses-and-dashes")), (7, ("misplaced-and-dangling-modifiers",))]),
        ("vocabulary-and-literary-texts", RL, "Vocabulary and Literary Texts", "Tone is the author’s attitude.",
         "Use word meanings and connotation, and analyze story structure, tone, irony and characters.",
         "determine word meanings and analyze plot, characters, tone and irony in literary texts (E1.2, E1.6, E1.7)",
         [("english-2", ("nuances-in-word-meaning", "euphemism-and-oxymoron", "story-structure", "tone-and-word-choice")),
          (8, ("dramatic-irony", "dialogue-and-character", "shades-of-connotation", "verbal-irony-and-puns")), (7, ("sound-devices-in-poetry", "allusions"))]),
        ("informational-and-argumentative-texts", RI, "Rhetoric and Argument", "Ethos, pathos and logos persuade in different ways.",
         "Identify rhetorical appeals and logical fallacies and evaluate claims and evidence in arguments.",
         "analyze rhetorical devices, logical fallacies, claims and evidence in argumentative texts (E1.6, E1.7E)",
         [("english-2", ("rhetorical-appeals", "logical-fallacies")), (8, ("conflicting-information", "relevant-and-irrelevant-evidence")),
          (7, ("evaluating-arguments", "authors-point-of-view")), (6, ("claims-and-evidence", "central-idea"))]),
    ])


def english_ii():
    return _r([
        ("revising-and-editing", RW, "Revising and Editing: Syntax, Usage and Punctuation", "Hyphenate compound adjectives before a noun.",
         "Revise for sentence variety and parallelism, and edit hyphens, semicolons, colons and commonly confused words.",
         "edit and revise drafts for sentence variety, syntax, punctuation and correct usage (E2.9D)",
         [("english-3", ("sentence-variety-and-syntax", "hyphenation", "commonly-confused-words", "contested-usage")),
          ("english-1", ("parallel-structure", "types-of-phrases", "noun-relative-and-adverbial-clauses", "semicolons-and-conjunctive-adverbs", "colons",
                         "word-forms-and-suffixes"))]),
        ("vocabulary-and-literary-texts", RL, "Figurative Language and Literary Texts", "An unreliable narrator cannot be fully trusted.",
         "Analyze hyperbole, paradox and understatement, academic words, narrative point of view, satire, irony and tone.",
         "determine meanings and analyze figurative language, point of view, irony and tone (E2.2, E2.6, E2.7)",
         [("english-3", ("hyperbole-paradox-and-understatement", "latin-and-foreign-phrases")),
          ("english-4", ("academic-vocabulary", "narrative-point-of-view-and-unreliable-narrators", "satire-and-irony")),
          ("english-2", ("tone-and-word-choice", "story-structure", "nuances-in-word-meaning", "euphemism-and-oxymoron"))]),
        ("informational-and-argumentative-texts", RI, "Argument, Rhetoric and Sources", "A credible source is current and expert.",
         "Analyze argument structure, rhetorical devices and fallacies and evaluate the credibility of sources.",
         "analyze argument structure, rhetorical devices and the credibility of sources (E2.6, E2.7E)",
         [("english-4", ("argument-structure", "advanced-rhetorical-devices", "evaluating-sources")), ("english-2", ("rhetorical-appeals", "logical-fallacies")),
          (8, ("conflicting-information", "relevant-and-irrelevant-evidence"))]),
    ])


ME, FM, ES, OE = "Matter and Energy", "Force, Motion, and Energy", "Earth and Space", "Organisms and Environments"


def _s(rows):
    return [U(slug, dom, title, kb, ks, std, [x for g, ss in src for x in S(g, *ss)]) for slug, dom, title, kb, ks, std, src in rows]


def grade_5_science():
    return _s([
        ("matter-and-its-properties", ME, "Matter and Its Properties", "Mass stays the same when matter changes form.",
         "Classify matter by its properties, describe mixtures and solutions and show that mass is conserved.",
         "classify matter by physical properties, demonstrate that mixtures keep their properties and that mass is conserved (5.6)",
         [(5, ("properties-of-materials", "matter-is-made-of-particles", "mixtures-keep-their-properties", "conservation-of-mass")),
          (4, ("classifying-matter-by-properties", "mixtures-and-solutions")), (3, ("solids-liquids-gases-and-changes-of-state",))]),
        ("forces-and-motion", FM, "Forces and Motion", "Unbalanced forces change motion.",
         "Describe balanced and unbalanced forces, gravity, friction, magnetism and collisions.",
         "investigate how equal and unequal forces, gravity, friction and magnetism affect objects (5.7)",
         [(5, ("testing-forces-with-ramps-and-rockets", "collisions")), (4, ("gravity",)),
          (3, ("balanced-and-unbalanced-forces", "patterns-of-motion", "magnets-and-static-electricity"))]),
        ("energy-light-and-circuits", FM, "Energy, Light and Circuits", "A circuit must be complete for current to flow.",
         "Describe forms of energy, build circuits, and explain how light reflects, refracts and is absorbed.",
         "investigate forms of energy, electric circuits and the behavior of light (5.8)",
         [(5, ("complete-circuits-and-energy", "energy-conversions", "light-and-how-we-see")), (4, ("electric-circuits", "energy-transfer", "waves")),
          (3, ("forms-of-energy",))]),
        ("sun-moon-water-and-weather", ES, "Sun, Moon, Water Cycle and Weather", "Earth’s rotation causes day and night.",
         "Explain day and night, shadows, patterns in the sky, the water cycle and weather.",
         "explain Earth’s rotation and patterns in the sky, the water cycle and weather (5.9, 5.10)",
         [(5, ("shadows-day-and-night", "the-water-cycle")), (4, ("patterns-in-the-night-sky", "water-on-earth", "climates-of-the-world")),
          (3, ("sun-earth-moon-and-the-planets", "weather-data"))]),
        ("earths-surface-and-resources", ES, "Earth’s Surface and Natural Resources", "Sediments build up in layers over time.",
         "Explain how landforms, sedimentary rock and fossil fuels form and how to conserve natural resources.",
         "explain how landforms and sedimentary rocks form, and how to conserve natural resources (5.10, 5.11)",
         [(5, ("earths-features-and-maps", "sedimentary-rocks-and-fossil-fuels", "protecting-earths-resources")),
          (4, ("weathering-and-erosion", "rock-layers-and-fossils", "energy-resources")), (3, ("how-soil-forms", "using-and-conserving-natural-resources"))]),
        ("ecosystems-and-food-webs", OE, "Ecosystems and Food Webs", "Energy flows from the Sun to producers to consumers.",
         "Describe food chains and food webs, decomposers and how organisms depend on each other.",
         "describe the flow of energy in food webs and the roles of producers, consumers and decomposers (5.12)",
         [(5, ("decomposers-and-the-cycle-of-matter", "energy-in-food", "healthy-ecosystems")), (4, ("food-webs", "what-plants-need-to-grow")),
          (3, ("energy-in-food-chains", "habitats-and-survival"))]),
        ("traits-adaptations-and-life-cycles", OE, "Traits, Adaptations and Life Cycles", "Adaptations help organisms survive.",
         "Tell inherited traits from learned behaviors, describe adaptations and compare life cycles.",
         "compare structures and behaviors that help organisms survive and inherited and learned traits (5.13)",
         [(5, ("structures-and-behaviors-for-survival",)), (4, ("inherited-traits", "traits-and-the-environment", "plant-structures")),
          (3, ("life-cycles", "animal-structures", "migration-hibernation-and-dormancy", "fossils-and-past-environments"))]),
    ])


def grade_8_science():
    return _s([
        ("matter-and-chemical-reactions", ME, "Matter and Chemical Reactions", "Atoms are rearranged, never lost, in a reaction.",
         "Describe elements, compounds and mixtures, the properties of water, acids and bases and how atoms are conserved.",
         "describe atoms, elements and compounds, chemical reactions and conservation of mass, and acids and bases (8.6)",
         [(8, ("elements-compounds-and-the-properties-of-water", "conservation-of-atoms", "acids-and-bases")),
          (7, ("atoms-and-molecules", "properties-and-chemical-reactions", "solutions-and-dissolving")),
          (6, ("pure-substances-and-mixtures", "metals-nonmetals-and-metalloids", "density", "physical-and-chemical-changes"))]),
        ("force-motion-and-energy", FM, "Force, Motion and Energy", "Every action has an equal and opposite reaction.",
         "Use Newton’s laws, calculate speed and net force, and describe kinetic and potential energy.",
         "investigate Newton’s laws, speed and acceleration, and kinetic and potential energy (8.7)",
         [(8, ("forces-and-motion",)), (7, ("newtons-first-law-and-inertia", "speed-velocity-and-distance-time-graphs")),
          (6, ("net-force-and-unbalanced-forces", "newtons-third-law", "kinetic-energy", "potential-energy"))]),
        ("waves-and-thermal-energy", FM, "Waves and Thermal Energy", "Heat moves from warmer to cooler objects.",
         "Describe wave properties, digital signals, light and sound waves and heat transfer.",
         "describe the properties of waves and how thermal energy is transferred (8.8)",
         [(8, ("wave-properties", "digital-signals")), (7, ("thermal-energy-and-temperature", "designing-to-control-heat-transfer")),
          (6, ("light-and-sound-waves",))]),
        ("earth-and-space", ES, "The Solar System and the Universe", "Gravity holds the solar system together.",
         "Describe stars, galaxies and the universe, gravity in the solar system, seasons and tides.",
         "describe the life cycle of stars, galaxies, gravity in the solar system, seasons and tides (8.9)",
         [(8, ("stars-galaxies-and-the-universe",)), (7, ("gravity-in-the-solar-system", "scale-of-the-solar-system")),
          (6, ("earth-moon-sun-system", "seasons-and-tides"))]),
        ("weather-climate-and-earth-systems", ES, "Weather, Climate and Earth Systems", "Air masses meet at fronts.",
         "Describe air masses and fronts, ocean and atmosphere circulation, climate change and the carbon cycle.",
         "describe weather systems, ocean currents, climate and the carbon cycle (8.10)",
         [(8, ("air-masses-and-weather", "ocean-and-atmosphere-circulation", "global-temperature-and-climate-change", "natural-climate-change-and-the-carbon-cycle")),
          (7, ("earth-conditions-watersheds-and-oceans",)), (6, ("earths-systems",))]),
        ("earth-structure-and-resources", ES, "Plate Tectonics, Rocks and Resources", "Plates move a few centimeters each year.",
         "Explain plate tectonics, the rock cycle, the geologic time scale and how humans affect Earth’s resources.",
         "describe plate tectonics, the rock cycle, Earth’s layers and the use of natural resources (8.10, 8.11)",
         [(7, ("plate-tectonics", "shaping-earths-surface", "geologic-time-scale", "human-impact-on-the-environment")),
          (6, ("earths-layers", "the-rock-cycle", "natural-resources"))]),
        ("cells-and-body-systems", OE, "Cells, Photosynthesis and Body Systems", "The cell is the basic unit of life.",
         "Describe cell parts, photosynthesis, levels of organization and human body systems.",
         "describe cell structures, photosynthesis, levels of organization and body systems (8.12, 8.13)",
         [(8, ("parts-of-a-cell", "photosynthesis")), (7, ("body-systems", "classifying-living-things")),
          (6, ("cells-and-cell-theory", "levels-of-organization-and-cell-types"))]),
        ("genetics-adaptation-and-ecosystems", OE, "Genetics, Adaptation and Ecosystems", "Helpful traits become more common over time.",
         "Describe genes and mutations, natural selection, reproduction, ecosystems and biodiversity.",
         "describe genes and mutations, natural selection and adaptations, and interactions in ecosystems (8.12, 8.13)",
         [(8, ("genes-and-mutations", "adaptations-and-survival", "ecosystem-changes", "protecting-biodiversity")),
          (7, ("natural-selection", "asexual-and-sexual-reproduction", "artificial-selection-and-genetic-engineering", "fossil-record", "cycling-of-matter-and-energy-flow")),
          (6, ("interactions-in-ecosystems", "resources-and-populations", "variation-and-survival"))]),
    ])


B1, B2, B3, B4, B5 = ("Cell Structure and Function", "Mechanisms of Genetics", "Biological Evolution", "Biological Processes and Systems",
                      "Interdependence within Environmental Systems")


def biology():
    return _s([
        ("biomolecules-cells-and-viruses", B1, "Biomolecules, Cells and Viruses", "Prokaryotes have no nucleus.",
         "Compare prokaryotic and eukaryotic cells and viruses, and describe the four biomolecules and levels of organization.",
         "compare cells and viruses, describe biomolecules and the levels of organization (B.5A, B.5D, B.12)",
         [("biology", ("carbon-and-macromolecules", "prokaryotes-eukaryotes-and-viruses", "levels-of-organization"))]),
        ("cell-transport-enzymes-and-homeostasis", B1, "Cell Transport, Enzymes and Homeostasis", "Water moves toward higher solute concentration.",
         "Explain passive and active transport, how enzymes work and how feedback keeps homeostasis.",
         "investigate cellular transport, enzymes and homeostasis (B.5B, B.11B, B.12)",
         [("biology", ("cell-membrane-transport", "enzymes", "homeostasis-and-feedback"))]),
        ("cell-cycle-and-cell-division", B1, "The Cell Cycle and Cell Division", "Mitosis makes two identical cells.",
         "Describe the cell cycle, mitosis and meiosis, cell differentiation and cancer.",
         "describe the cell cycle, mitosis and meiosis, cell differentiation and disruptions such as cancer (B.5C, B.7)",
         [("biology", ("cell-cycle-regulation-and-cancer", "cell-division-and-differentiation", "meiosis-and-genetic-variation"))]),
        ("dna-and-genetics", B2, "DNA, Protein Synthesis and Genetics", "DNA → RNA → protein.",
         "Explain DNA replication and protein synthesis, mutations and biotechnology, and solve Punnett squares.",
         "describe DNA and protein synthesis, mutations and genetic technologies, and predict inheritance (B.6, B.7)",
         [("biology", ("dna-and-protein-synthesis", "mutations-and-molecular-technologies", "punnett-squares-and-heredity"))]),
        ("evolution", B3, "Evolution", "Natural selection acts on variation.",
         "Analyze evidence for evolution, natural selection, changes in trait frequency and speciation.",
         "analyze evidence of common ancestry and the mechanisms of evolution (B.9, B.10)",
         [("biology", ("evidence-for-evolution", "natural-selection-and-adaptation", "changes-in-trait-frequency", "speciation-extinction-and-biodiversity"))]),
        ("photosynthesis-respiration-and-plants", B4, "Photosynthesis, Respiration and Plant Systems", "Photosynthesis stores energy; respiration releases it.",
         "Explain photosynthesis and cellular respiration and describe plant systems.",
         "explain photosynthesis and cellular respiration and analyze plant systems (B.11, B.12)",
         [("biology", ("photosynthesis", "cellular-respiration", "plant-systems"))]),
        ("ecological-relationships-and-populations", B5, "Ecological Relationships and Populations", "Carrying capacity limits population size.",
         "Describe symbiosis, predation and competition, population growth, carrying capacity and the nitrogen cycle.",
         "describe relationships between organisms, population dynamics and the nitrogen cycle (B.13)",
         [("biology", ("ecological-relationships-and-the-nitrogen-cycle", "populations-and-carrying-capacity", "group-behavior"))]),
        ("ecosystems-energy-and-cycles", B5, "Energy Flow, Cycles and Ecosystem Stability", "Only about 10% of energy passes to the next level.",
         "Explain energy flow and matter cycling, the carbon cycle and what keeps ecosystems stable.",
         "analyze energy flow, the carbon cycle and ecosystem stability and change (B.13)",
         [("biology", ("energy-flow-and-matter-cycling", "carbon-cycle", "ecosystem-stability-and-biodiversity"))]),
    ])


H, G_, C_, E_ = "History", "Geography and Culture", "Government and Citizenship", "Economics, Science, Technology, and Society"


def _ss(rows):
    out = []
    for slug, dom, title, kb, ks, std, src, own in rows:
        u = U(slug, dom, title, kb, ks, std, list(src))
        if own:
            u["own"] = OWN(own)
        out.append(u)
    return out


def grade_8_social_studies():
    return _ss([
        ("exploration-and-the-thirteen-colonies", H, "Exploration and the Thirteen Colonies", "Each colonial region had its own economy.",
         "Explain why Europeans explored and colonized North America and compare the New England, Middle and Southern colonies.",
         "explain reasons for exploration and colonization and compare the colonial regions (8.1, 8.2, 8.10, 8.11)",
         SS("grade-5", "european-explorers", "thirteen-colonies") + AP("period-1-1491-1607", "period-2-1607-1754"), None),
        ("the-american-revolution", H, "The American Revolution", "No taxation without representation.",
         "Explain the causes, key events and people of the American Revolution and the Declaration of Independence.",
         "explain the causes and events of the American Revolution and the ideas of the Declaration of Independence (8.4)",
         SS("grade-5", "road-to-revolution", "american-revolution") + SS("us-history", "colonial-america-and-the-revolution") + AP("period-3-1754-1800"), None),
        ("the-constitution-and-government", C_, "The Constitution and Government", "Checks and balances limit each branch.",
         "Explain the Articles of Confederation, the Constitution, its principles and the Bill of Rights.",
         "identify the principles of the Constitution, the Bill of Rights and the rights and responsibilities of citizens (8.15–8.20)",
         SS("grade-5", "the-constitution") + SS("us-government", "foundations-of-american-government", "principles-of-the-constitution",
                                                 "the-bill-of-rights-and-amendments", "citizenship-and-civic-participation"), None),
        ("the-early-republic-and-the-age-of-jackson", H, "The Early Republic and the Age of Jackson", "Washington set precedents for later presidents.",
         "Describe the new nation, Washington to Jackson, the War of 1812, the Monroe Doctrine and Indian removal.",
         "explain the challenges of the early republic and the age of Jackson (8.5)",
         SS("grade-8", "the-early-republic", "the-age-of-jackson") + SS("grade-5", "the-new-nation") + SS("us-history", "the-constitution-and-the-early-republic"),
         (4,)),
        ("westward-expansion-and-reform", G_, "Westward Expansion and Reform", "Manifest Destiny drove settlers west.",
         "Explain Manifest Destiny, the Louisiana Purchase, the Mexican-American War, reform movements and the Industrial Revolution.",
         "explain westward expansion, reform movements and economic changes in the 1800s (8.6, 8.11, 8.12, 8.24)",
         SS("grade-8", "westward-expansion") + SS("us-history", "westward-expansion-and-reform"), (4, 5)),
        ("sectionalism-and-the-civil-war", H, "Sectionalism and the Civil War", "Slavery divided the North and South.",
         "Explain sectional differences, compromises over slavery, causes and key events of the Civil War.",
         "explain the causes, major events and effects of the Civil War (8.7, 8.8)",
         SS("grade-8", "sectionalism-and-slavery", "the-civil-war") + SS("us-history", "civil-war-and-reconstruction") + AP("period-5-1844-1877"), None),
        ("reconstruction", H, "Reconstruction", "The 13th, 14th and 15th Amendments changed the Constitution.",
         "Explain the plans for Reconstruction, the Reconstruction Amendments and their effects.",
         "explain the effects of Reconstruction and the 13th, 14th and 15th Amendments (8.9)",
         SS("grade-8", "reconstruction") + SS("us-history", "civil-war-and-reconstruction"), (5,)),
    ])


def us_history():
    return _ss([
        ("gilded-age-and-industrialization", E_, "The Gilded Age and Industrialization", "Industry and immigration transformed cities.",
         "Explain industrialization, big business, labor unions, immigration and urbanization from 1877 to 1898.",
         "explain the effects of industrialization, immigration and urbanization in the late 1800s (US.2, US.15, US.20)",
         SS("us-history", "industrialization-and-immigration") + AP("period-6-1865-1898"), None),
        ("progressive-era-and-imperialism", H, "The Progressive Era and Imperialism", "Progressives fought corruption and unsafe work.",
         "Explain Progressive reforms, muckrakers, the Spanish-American War and U.S. expansion overseas.",
         "explain Progressive Era reforms and American expansion overseas (US.3, US.4)",
         SS("us-history", "progressive-era-and-imperialism") + AP("period-7-1890-1945"), None),
        ("world-war-i-and-the-1920s", H, "World War I and the 1920s", "The 1920s brought both prosperity and conflict.",
         "Explain U.S. involvement in World War I, the Red Scare, the Harlem Renaissance and the 1920s economy.",
         "explain World War I and the social and economic changes of the 1920s (US.4, US.5)",
         SS("us-history", "world-war-i-and-the-1920s"), (7,)),
        ("great-depression-and-world-war-ii", H, "The Great Depression and World War II", "The New Deal expanded the federal government.",
         "Explain the causes of the Great Depression, the New Deal and the American role in World War II.",
         "explain the Great Depression, the New Deal and U.S. involvement in World War II (US.6, US.7, US.17)",
         SS("us-history", "great-depression-and-the-new-deal", "world-war-ii"), (7,)),
        ("the-cold-war", H, "The Cold War", "Containment aimed to stop the spread of communism.",
         "Explain containment, the Korean and Vietnam Wars, the space race and the end of the Cold War.",
         "explain the Cold War, containment and the conflicts in Korea and Vietnam (US.8, US.9)",
         SS("us-history", "the-cold-war") + AP("period-8-1945-1980"), None),
        ("civil-rights", C_, "The Civil Rights Movement", "Brown v. Board ended legal school segregation.",
         "Explain the civil rights movement, its leaders, court cases and laws, and other rights movements.",
         "explain the civil rights movement and its key leaders, court cases and legislation (US.10, US.24)",
         SS("us-history", "the-civil-rights-movement"), (8,)),
        ("modern-america", E_, "Modern America", "Technology and globalization reshaped the economy.",
         "Explain the conservative resurgence, the end of the Cold War, globalization, technology and terrorism since 1980.",
         "explain political, economic and social changes in the United States since 1980 (US.11, US.12)",
         SS("us-history", "modern-america") + AP("period-9-1980-present"), None),
    ])


def units(sect):
    return globals()[sect.replace("-", "_")]()
