# -*- coding: utf-8 -*-
"""ACT Science: experiments with tables and graphs (made from formulas so every number is consistent), experimental design,
conflicting viewpoints and predictions. All contexts are written here."""
from fractions import Fraction as F
from sci_common import lesson
from us_sat_h import TIER, mcq, pick, tbl, grid_plot, com, D, QN

IOD, SIN, EOM = "Interpretation of Data", "Scientific Investigation", "Evaluation of Models, Inferences and Experimental Results"
# (topic, independent variable, unit, values, dependent variable, unit, slope sign, base range, step range, what is measured, organism/material options, held constant)
CTX = [("Enzyme activity", "temperature", "°C", (10, 15, 20, 25, 30), "reaction rate", "mL of gas per minute", 1, (4, 12), (2, 5), "the volume of oxygen released by catalase", ("potato extract", "liver extract", "yeast extract"), "the amount of hydrogen peroxide"),
       ("Plant growth", "hours of light per day", "hr", (4, 6, 8, 10, 12), "height after 3 weeks", "cm", 1, (2, 6), (1, 3), "the height of bean seedlings", ("bean seedlings", "pea seedlings", "radish seedlings"), "the type of soil and the amount of water"),
       ("Dissolved oxygen", "water temperature", "°C", (5, 10, 15, 20, 25), "dissolved oxygen", "mg/L", -1, (14, 20), (1, 2), "the oxygen dissolved in pond water", ("pond water", "river water", "lake water"), "the depth at which samples were taken"),
       ("Pendulum", "string length", "cm", (20, 40, 60, 80, 100), "time for 10 swings", "s", 1, (8, 10), (2, 4), "how long a pendulum takes to swing", ("a steel ball", "a brass ball", "a lead ball"), "the mass of the ball and the starting angle"),
       ("Solubility", "water temperature", "°C", (20, 30, 40, 50, 60), "mass that dissolves in 100 g of water", "g", 1, (30, 40), (4, 8), "how much salt dissolves", ("potassium nitrate", "potassium chloride", "sodium nitrate"), "the volume of water and the stirring time"),
       ("Wire resistance", "wire length", "m", (1, 2, 3, 4, 5), "resistance", "Ω", 1, (0, 2), (2, 6), "the electrical resistance of a wire", ("copper wire", "aluminum wire", "nickel wire"), "the thickness of the wire and the room temperature"),
       ("Bacteria", "concentration of an antibiotic", "mg/L", (0, 2, 4, 6, 8), "number of colonies", "colonies", -1, (80, 120), (8, 15), "the number of bacterial colonies", ("E. coli", "Bacillus subtilis", "Staphylococcus epidermidis"), "the incubation temperature and time"),
       ("Ramps", "ramp height", "cm", (10, 20, 30, 40, 50), "speed at the bottom", "cm/s", 1, (40, 80), (15, 30), "the speed of a cart at the bottom of a ramp", ("a wooden cart", "a plastic cart", "a metal cart"), "the length of the ramp and the mass of the cart"),
       ("Evaporation", "wind speed", "km/h", (0, 5, 10, 15, 20), "water lost in 1 hour", "g", 1, (5, 10), (3, 6), "how much water evaporates from a dish", ("tap water", "salt water", "rainwater"), "the temperature and the area of the dish"),
       ("Altitude", "altitude", "km", (0, 1, 2, 3, 4), "boiling point of water", "°C", -1, (100, 100), (3, 3), "the temperature at which water boils", ("tap water", "distilled water", "spring water"), "the volume of water and the type of pot"),
       ("Photosynthesis", "distance from the lamp", "cm", (10, 20, 30, 40, 50), "bubbles of oxygen per minute", "bubbles/min", -1, (40, 60), (6, 9), "the bubbles released by pondweed", ("Elodea", "Cabomba", "hornwort"), "the water temperature and the lamp's power"),
       ("Reaction rate", "acid concentration", "mol/L", (1, 2, 3, 4, 5), "volume of gas in 1 minute", "mL", 1, (4, 10), (6, 12), "the gas made when magnesium reacts with acid", ("magnesium ribbon", "zinc granules", "calcium carbonate chips"), "the mass of metal and the temperature"),
       ("Springs", "mass hung on the spring", "g", (0, 50, 100, 150, 200), "stretch of the spring", "cm", 1, (0, 0), (2, 4), "how far a spring stretches", ("spring A", "spring B", "spring C"), "the starting length of the spring"),
       ("Sound", "air temperature", "°C", (0, 10, 20, 30, 40), "speed of sound", "m/s", 1, (331, 331), (6, 6), "how fast sound travels through air", ("dry air", "air at sea level", "air in a sealed tube"), "the air pressure and humidity"),
       ("Heart rate", "minutes of exercise", "min", (0, 2, 4, 6, 8), "heart rate", "beats per minute", 1, (60, 75), (8, 14), "students' heart rates during exercise", ("jumping jacks", "running in place", "step-ups"), "the pace of the exercise"),
       ("Insulation", "thickness of insulation", "mm", (0, 5, 10, 15, 20), "temperature drop in 30 minutes", "°C", -1, (30, 40), (4, 6), "how quickly hot water cools in a cup", ("foam insulation", "wool insulation", "cotton insulation"), "the starting water temperature and volume")]


def ctx_data(R, c, lv):
    """makes a consistent data set: y = base + slope*index (+ small curve at higher levels); returns xs, ys (ints or exact decimals)"""
    topic, xn, xu, xs, yn, yu, sg, br, st, what, things, const = c
    base = R.randint(*br)
    step = R.randint(*st)
    ys = [base + sg * step * i for i in range(len(xs))]
    if lv > 0.6 and R.random() < 0.4 and sg > 0:
        ys = [base + step * i + (i * i // 2) for i in range(len(xs))]
    if min(ys) < 0:
        return None
    return xs, ys


def table_for(c, xs, ys, trials=None):
    topic, xn, xu, _, yn, yu = c[:6]
    head = ["%s (%s)" % (xn.capitalize(), xu), "%s (%s)" % (yn.capitalize(), yu)]
    return tbl(head, [[str(x), com(y)] for x, y in zip(xs, ys)])


def graph_for(c, xs, ys):
    topic, xn, xu, _, yn, yu = c[:6]
    ymax = max(ys)
    step = 1
    for s_ in (1, 2, 5, 10, 20, 25, 50, 100):
        if ymax / s_ <= 8:
            step = s_
            break
    top = ((ymax // step) + 1) * step
    xmax = max(xs)
    xstep = xs[1] - xs[0]
    pts = list(zip(xs, ys))
    lab = "graph of %s against %s" % (yn, xn)
    g = grid_plot(xmax, top, pts=pts, curve=pts, xl="%s (%s)" % (xn, xu), yl="%s (%s)" % (yn, yu), label=lab, xstep=xstep, ystep=step)
    return g if min(xs) == 0 else g.replace("<svg ", "<svg ", 1)


def interp(R, lv):
    c = R.choice(CTX)
    d = ctx_data(R, c, lv)
    if not d:
        return None
    xs, ys = d
    topic, xn, xu, _, yn, yu, sg = c[:7]
    thing = R.choice(c[10])
    intro = "Students studied %s using %s. They changed the %s and recorded the %s." % (c[9], thing, xn, yn)
    usegraph = R.random() < 0.4 and min(xs) == 0
    data = graph_for(c, xs, ys) if usegraph else table_for(c, xs, ys)
    k = pick(R, TIER(lv, ("read", "trend", "max"), ("read", "trend", "between", "max"), ("between", "extra", "trend", "diff"), ("extra", "diff", "between", "rel")))
    i = R.randrange(len(xs))
    if k == "read":
        return QN("%s%s<br>According to the data, what was the %s when the %s was %s %s?" % (intro, data, yn, xn, xs[i], xu), ys[i],
                  [ys[i - 1] if i else ys[i + 1], ys[i + 1] if i + 1 < len(ys) else ys[i - 2], xs[i]], "Read across from %s %s: the %s was <b>%s %s</b>." % (xs[i], xu, yn, com(ys[i]), yu),
                  f=lambda v: com(v) + " " + yu)
    if k == "trend":
        up = ys[-1] > ys[0]
        ans = "As the %s increased, the %s %s." % (xn, yn, "increased" if up else "decreased")
        return mcq("%s%s<br>Which statement best describes the relationship shown by the data?" % (intro, data), ans,
                   ["As the %s increased, the %s %s." % (xn, yn, "decreased" if up else "increased"), "As the %s increased, the %s stayed the same." % (xn, yn),
                    "As the %s increased, the %s first increased and then decreased." % (xn, yn)],
                   "Compare the first and last rows: %s %s → %s %s. The %s %s steadily." % (com(ys[0]), yu, com(ys[-1]), yu, yn, "increased" if up else "decreased"))
    if k == "max":
        hi = R.random() < 0.5
        j = ys.index(max(ys)) if hi else ys.index(min(ys))
        return mcq("%s%s<br>At which %s was the %s %s?" % (intro, data, xn, yn, "greatest" if hi else "least"), "%s %s" % (xs[j], xu), ["%s %s" % (x, xu) for x in xs if x != xs[j]],
                   "The %s value of the %s, %s %s, was recorded at <b>%s %s</b>." % ("largest" if hi else "smallest", yn, com(ys[j]), yu, xs[j], xu))
    if k == "between":
        j = R.randrange(len(xs) - 1)
        xm = F(xs[j] + xs[j + 1], 2)
        lo, hi_ = sorted((ys[j], ys[j + 1]))
        if hi_ - lo < 2:
            return None
        ans = "Between %s and %s %s" % (com(lo), com(hi_), yu)
        opts = ["Less than %s %s" % (com(lo), yu), "Greater than %s %s" % (com(hi_), yu), "Between %s and %s %s" % (com(min(ys)), com(lo), yu) if min(ys) < lo else "Exactly %s %s" % (com(lo + hi_ + 1), yu)]
        return mcq("%s%s<br>If the students had tested %s of %s %s, the %s would most likely have been:" % (intro, data, art(xn), D(xm) or str(xm), xu, yn), ans, opts,
                   "%s %s lies between %s and %s %s, so the %s should lie between the values recorded there: <b>%s</b>." % (D(xm), xu, xs[j], xs[j + 1], xu, yn, ans.lower()))
    if k == "extra":
        dx = xs[1] - xs[0]
        nx = xs[-1] + dx
        ny = ys[-1] + (ys[-1] - ys[-2])
        if ny < 0:
            return None
        return QN("%s%s<br>If the pattern continues, what would the %s most likely be at %s of %s %s?" % (intro, data, yn, art(xn), nx, xu), ny,
                  [ys[-1], ys[-1] - (ys[-1] - ys[-2]), ny + 2 * (ys[-1] - ys[-2])], "Each step of %s %s changes the %s by about %s, so the next value is about <b>%s %s</b>." % (
                      dx, xu, yn, com(ys[-1] - ys[-2]), com(ny), yu), f=lambda v: com(v) + " " + yu)
    if k == "diff":
        a, b = sorted(R.sample(range(len(xs)), 2))
        return QN("%s%s<br>By how much did the %s change when the %s went from %s to %s %s?" % (intro, data, yn, xn, xs[a], xs[b], xu), abs(ys[b] - ys[a]),
                  [ys[b] + ys[a], abs(xs[b] - xs[a]), abs(ys[b] - ys[a]) * 2], "%s − %s = <b>%s %s</b>." % (com(max(ys[a], ys[b])), com(min(ys[a], ys[b])), com(abs(ys[b] - ys[a])), yu),
                  f=lambda v: com(v) + " " + yu)
    # rel: is it linear (constant change)?
    diffs = {ys[i + 1] - ys[i] for i in range(len(ys) - 1)}
    lin = len(diffs) == 1
    ans = "the %s changed by the same amount for each equal increase in %s." % (yn, xn) if lin else "the %s changed by larger amounts as the %s increased." % (yn, xn)
    other = "the %s changed by larger amounts as the %s increased." % (yn, xn) if lin else "the %s changed by the same amount for each equal increase in %s." % (yn, xn)
    return mcq("%s%s<br>Based on the data, as the %s increased in equal steps:" % (intro, data, xn), cap(ans), [cap(other), "the %s did not change at all." % yn.capitalize() if False else "The %s did not change at all." % yn, "The %s changed in a random way." % yn],
               "Find the change between neighboring rows: %s. So <b>%s</b>" % (", ".join(com(d_) for d_ in sorted(diffs)), ans))


def art(w):
    return ("an " if w[0] in "aeiou" else "a ") + w


def cap(s):
    return s[0].upper() + s[1:]


def data_rep(G):
    sets = G.sets([(1, interp)])
    body = lesson(
        "<p>The ACT Science test (40 questions in 40 minutes, optional on the enhanced ACT) is mostly about <b>reading data</b>. You rarely need outside science knowledge.</p>"
        "<ul><li>Read the labels and units on every table column and graph axis first.</li>"
        "<li>For a trend, compare the first and last values. For a value between two tested points, it lies between their results.</li>"
        "<li>To predict beyond the data, continue the pattern (the same change per step).</li></ul>",
        [("At 20 °C the rate was 14; at 25 °C it was 17. Rate at 22.5 °C?", ["Halfway between"], "between 14 and 17"),
         ("Light 4 h → 3 cm, 6 h → 5 cm, 8 h → 7 cm. At 10 h?", ["+2 cm each step"], "about 9 cm")],
        ["Reading the wrong column or the wrong unit.",
         "Using outside knowledge instead of the data given.",
         "Reversing the trend (increasing vs decreasing)."])
    return dict(short="Interpretation of Data", title="ACT Science: Reading Tables and Graphs",
                meta="ACT Science practice: 1000 data questions on tables and graphs from biology, chemistry, physics and earth science experiments, with explanations.",
                kb="Read the labels and units first", ks="Most ACT Science questions are answered by reading a table or graph: find the trend, read values, and continue the pattern.",
                std="Interpret data: select data from tables and graphs, identify trends, interpolate and extrapolate",
                body=body, sets=sets,
                faq=[("Do I need to memorize science facts?", "Very little. Almost every answer comes from the passage, tables and graphs."),
                     ("Is the Science test required?", "On the enhanced ACT (from 2025) Science is optional, but many colleges and scholarships still use it."),
                     ("How do I go faster?", "Skip the long introduction at first, go to the question, then look at the table or graph it points to.")])


# ============================================================ experimental design
def design(R, lv):
    c = R.choice(CTX)
    topic, xn, xu, xs, yn, yu = c[:6]
    thing = R.choice(c[10])
    const = c[11]
    trials = R.choice((3, 4, 5))
    intro = ("<span class='pas'>Experiment: Students studied %s using %s. They tested %s values of %s (%s %s). For each value they ran %d trials and recorded the average %s. "
             "They kept %s the same in every trial.</span>" % (c[9], thing, len(xs), xn, ", ".join(str(x) for x in xs), xu, trials, yn, const))
    k = pick(R, TIER(lv, ("indep", "dep", "const"), ("indep", "dep", "const", "trials"), ("purpose", "const", "hyp", "trials", "control"), ("hyp", "control", "purpose", "improve", "const")))
    others = [x for x in CTX if x is not c]
    if k == "indep":
        return mcq("%s<br><br>What was the independent variable in this experiment?" % intro, "The %s" % xn, ["The %s" % yn, "The number of trials", cap(const.split(" and ")[0])],
                   "The independent variable is the one the students changed on purpose: <b>the %s</b>." % xn)
    if k == "dep":
        return mcq("%s<br><br>What was the dependent variable in this experiment?" % intro, "The %s" % yn, ["The %s" % xn, "The number of trials", cap(const.split(" and ")[0])],
                   "The dependent variable is the one the students measured: <b>the %s</b>." % yn)
    if k == "const":
        cc = const.split(" and ")[0]
        return mcq("%s<br><br>Which of the following was held constant in the experiment?" % intro, cap(cc), ["The %s" % xn, "The %s" % yn, cap(R.choice(others)[11].split(" and ")[0])],
                   "The students kept %s the same, so <b>%s</b> was a controlled variable." % (const, cc))
    if k == "trials":
        return mcq("%s<br><br>Why did the students run %d trials for each value and record the average?" % (intro, trials), "To reduce the effect of random errors in single measurements",
                   ["To change the independent variable more quickly", "To make sure the dependent variable did not change", "To test more than one hypothesis at once"],
                   "Repeating trials and averaging makes the result more reliable: <b>it reduces the effect of random errors</b>.")
    if k == "purpose":
        return mcq("%s<br><br>The experiment was most likely designed to answer which question?" % intro, "How does the %s affect the %s?" % (xn, yn),
                   ["How does the %s affect the %s?" % (yn, xn), "How does %s affect the %s?" % (const.split(" and ")[0], yn), "How does the %s affect the %s?" % (R.choice(others)[1], yn)],
                   "The students changed the %s and measured the %s: <b>how does the %s affect the %s?</b>" % (xn, yn, xn, yn))
    if k == "hyp":
        up = c[6] > 0
        return mcq("%s<br><br>Which hypothesis would the results support if the %s %s as the %s increased?" % (intro, yn, "rose" if up else "fell", xn),
                   "Increasing the %s %s the %s." % (xn, "increases" if up else "decreases", yn),
                   ["Increasing the %s %s the %s." % (xn, "decreases" if up else "increases", yn), "The %s has no effect on the %s." % (xn, yn), "Increasing the %s increases the %s." % (yn, xn)],
                   "If the %s %s as the %s increased, the data support <b>increasing the %s %s the %s</b>." % (yn, "rose" if up else "fell", xn, xn, "increases" if up else "decreases", yn))
    if k == "control":
        zero = xs[0] == 0
        if zero:
            return mcq("%s<br><br>Which trial served as a control for comparison?" % intro, "The trial with a %s of 0 %s" % (xn, xu),
                       ["The trial with a %s of %s %s" % (xn, xs[-1], xu), "The trial with the largest %s" % yn, "There was no way to compare the trials"],
                       "The trial with none of the independent variable (0 %s) shows what happens without it, so it is the <b>control</b>." % xu)
        return mcq("%s<br><br>Suppose the students also changed %s from trial to trial. Why would that be a problem?" % (intro, const.split(" and ")[0]),
                   "They could not tell whether changes in the %s were caused by the %s or by the other change" % (yn, xn),
                   ["The %s could no longer be measured" % yn, "They would need fewer trials", "The %s would become the dependent variable" % xn],
                   "Changing two things at once means the effect of the %s cannot be separated from the other change: <b>the result would be confounded</b>." % xn)
    return mcq("%s<br><br>Which change would best test whether the result also holds for a different material?" % intro, "Repeat the experiment with %s instead of %s, keeping everything else the same" % (
        [t for t in c[10] if t != thing][0], thing), ["Repeat the experiment with fewer values of %s" % xn, "Measure the %s only once at each value" % yn, "Change the %s and %s at the same time" % (xn, const.split(" and ")[0])],
               "To test another material, change only the material and keep the other conditions the same.")


def investigation(G):
    sets = G.sets([(1, design)])
    body = lesson(
        "<p>Scientific Investigation questions ask how an experiment was designed.</p>"
        "<ul><li><b>Independent variable</b>: what the scientists change on purpose. <b>Dependent variable</b>: what they measure.</li>"
        "<li><b>Controlled variables</b>: kept the same so the test is fair. A <b>control group</b> (for example 0 mg of a drug) shows what happens without the change.</li>"
        "<li>Repeated trials and averages reduce random error. To test a new idea, change only one variable.</li></ul>",
        [("Students change the light and measure plant height.", ["changed → independent", "measured → dependent"], "independent: light; dependent: height"),
         ("Why keep the water the same?", ["Fair test"], "so only light can explain the result")],
        ["Swapping the independent and dependent variables.",
         "Thinking more variables changed at once gives a better test.",
         "Confusing a controlled variable with the control group."])
    return dict(short="Scientific Investigation", title="ACT Science: Experimental Design and Variables",
                meta="ACT Science practice: 1000 questions on independent, dependent and controlled variables, controls, trials and testing hypotheses, with explanations.",
                kb="Changed = independent, measured = dependent", ks="Name the variable that was changed, the one measured and the ones held constant; repeated trials reduce random error.",
                std="Understand experimental design: identify variables and controls, the purpose of an experiment, and how to test a hypothesis",
                body=body, sets=sets,
                faq=[("What is a research summary passage?", "An ACT Science passage that describes one or more experiments and their results."),
                     ("What is a controlled variable?", "A condition kept the same in every trial so that it cannot explain the results."),
                     ("Why repeat trials?", "Averages of several trials are less affected by random errors.")])


# ============================================================ conflicting viewpoints
VIEWS = [("why the dinosaurs died out", "An asteroid impact about 66 million years ago caused a sudden mass extinction.", "Huge volcanic eruptions over hundreds of thousands of years changed the climate and caused the extinction.",
          "a thin layer rich in iridium, a metal common in asteroids, found worldwide at the boundary", "thick layers of ancient lava in India that formed over a long period around the same time",
          "many species disappeared at about the same time", "Scientist 1"),
         ("why a lake has become greener", "Fertilizer running off nearby farms adds nutrients that feed algae.", "Warmer summers have made the water warm enough for algae to grow faster.",
          "the most algae is found near the stream that drains the farms", "algae increased most in the hottest summers, even in years with little rain",
          "the amount of algae in the lake has increased", "Student 1"),
         ("how a mountain range formed", "Two continental plates collided and pushed the rock upward.", "Molten rock rose from below and pushed the crust upward like a dome.",
          "folded layers of ocean rock and fossils of sea animals near the peaks", "large bodies of cooled igneous rock beneath the range",
          "the mountains are made of rock that was once lower than it is now", "Geologist 1"),
         ("why the moon has phases", "The moon's phases are caused by the changing angle between the sun, Earth and the moon.", "The moon's phases are caused by Earth's shadow falling on the moon.",
          "a crescent moon can be seen in the evening sky near the setting sun", "during a lunar eclipse the moon turns dark red for a few hours",
          "the moon reflects light from the sun", "Student 1"),
         ("how a new island formed", "An underwater volcano erupted and built up layers of lava until they broke the surface.", "Coral reefs grew upward over thousands of years until they reached the surface.",
          "the island's rock is basalt, a volcanic rock, and it formed within a few years", "the island is made of limestone containing coral fossils",
          "the island did not exist above the water a long time ago", "Scientist 1"),
         ("why a population of frogs declined", "A fungal disease spread through the population.", "Pesticides washing into the ponds harmed the frogs.",
          "dead frogs from many ponds carried the same fungus on their skin", "the frogs declined most in ponds closest to sprayed fields",
          "the number of frogs dropped sharply over ten years", "Biologist 1"),
         ("why ice cubes float", "Ice floats because water expands and becomes less dense when it freezes.", "Ice floats because air bubbles trapped inside it make it lighter.",
          "clear ice with no bubbles still floats", "cloudy ice with many bubbles floats slightly higher than clear ice",
          "ice floats on liquid water", "Student 1"),
         ("why a forest's trees are dying", "A beetle that bores into bark is killing the trees.", "Several years of drought have weakened and killed the trees.",
          "beetle tunnels are found under the bark of nearly every dead tree", "trees on dry slopes died first, while trees near streams survived",
          "more trees are dying than ten years ago", "Ecologist 1"),
         ("where the moon came from", "The moon formed from debris after a large object struck the early Earth.", "The moon formed separately and was later captured by Earth's gravity.",
          "moon rocks have nearly the same oxygen isotopes as rocks on Earth", "some moons of other planets orbit in directions that suggest they were captured",
          "the moon has orbited Earth for billions of years", "Scientist 1"),
         ("why a river's fish are smaller than before", "Heavy fishing removed most of the large fish, so smaller fish now make up the population.", "Warmer water has slowed the growth of the fish.",
          "fish in a nearby protected section, where fishing is banned, are still large", "fish grew more slowly in years when the water was warmest",
          "the average size of the fish has decreased", "Biologist 1"),
         ("how a desert's sand dunes move", "Strong winds from one direction push the dunes steadily across the desert.", "Seasonal winds from different directions move the dunes back and forth.",
          "the dunes moved 20 meters east each year for ten years", "the dunes moved east in summer and west in winter",
          "wind moves the sand", "Geologist 1"),
         ("why some birds migrate at night", "Birds migrate at night to avoid predators such as hawks.", "Birds migrate at night because the air is cooler and they lose less water.",
          "species that are often hunted by hawks are more likely to fly at night", "night migration is most common in hot, dry regions",
          "many birds migrate at night", "Student 1")]


def viewq(R, lv):
    topic, v1, v2, e1, e2, both, lab = R.choice(VIEWS)
    a, b = (lab, lab.replace("1", "2"))
    names = R.choice((("Scientist 1", "Scientist 2"), ("Student 1", "Student 2"), (a, b), ("Hypothesis 1", "Hypothesis 2")))
    swap = R.random() < 0.5
    t1, t2 = (v2, v1) if swap else (v1, v2)
    f1, f2 = (e2, e1) if swap else (e1, e2)
    intro = "<span class='pas'>Two explanations of %s are given below.<br><b>%s:</b> %s<br><b>%s:</b> %s</span>" % (topic, names[0], t1, names[1], t2)
    k = pick(R, TIER(lv, ("which1", "which2"), ("support1", "support2", "both"), ("support1", "support2", "both", "weaken"), ("weaken", "support1", "both", "support2")))
    n1, n2 = names
    if k in ("which1", "which2"):
        nm, v = (n1, t1) if k == "which1" else (n2, t2)
        return mcq("%s<br><br>According to %s, what is the main cause?" % (intro, nm), v.rstrip("."), [x.rstrip(".") for x in (t2 if nm == n1 else t1, "Neither explanation names a cause", "Both causes acted together equally")],
                   "%s states: <b>%s</b>" % (nm, v))
    if k in ("support1", "support2"):
        nm, ev = (n1, f1) if k == "support1" else (n2, f2)
        oth = f2 if nm == n1 else f1
        return mcq("%s<br><br>Which observation would most strongly support the explanation of %s?" % (intro, nm), cap(ev) + ".",
                   [cap(oth) + ".", "Scientists agree that %s." % both, cap(R.choice([x for x in VIEWS if x[0] != topic])[3]) + "."],
                   "This observation fits %s's explanation directly: <b>%s</b>." % (nm, ev))
    if k == "both":
        return mcq("%s<br><br>Both explanations agree that:" % intro, cap(both) + ".", [t1.rstrip(".").lower().capitalize() + " (and nothing else).", t2.rstrip(".") + ", and nothing else did.", "The question can never be answered."],
                   "The two explanations disagree about the cause but both accept that <b>%s</b>." % both)
    nm, ev = (n1, f2) if R.random() < 0.5 else (n2, f1)
    return mcq("%s<br><br>Which observation would most weaken the explanation of %s?" % (intro, nm), cap(ev) + ".",
               [cap(f1 if ev == f2 else f2) + ".", "Scientists agree that %s." % both, "The topic has been studied for many years."],
               "This observation supports the other explanation, so it weakens %s's: <b>%s</b>." % (nm, ev))


def viewpoints(G):
    sets = G.sets([(2, viewq), (1, design)])
    body = lesson(
        "<p>A Conflicting Viewpoints passage gives two or more explanations of the same observations. Before the questions, write one short line for each view: what does it say causes the effect?</p>"
        "<ul><li>Evidence <b>supports</b> a view when it is what that view predicts. The same evidence often <b>weakens</b> the other view.</li>"
        "<li>Look for what the views agree on: usually the observation itself, not its cause.</li></ul>",
        [("Iridium layer worldwide", ["Asteroids are rich in iridium."], "supports the asteroid view"),
         ("Both views agree …", ["Many species died at the same time."], "the observation")],
        ["Mixing up which scientist said what.",
         "Choosing evidence that supports the other view.",
         "Thinking the views agree on the cause."])
    return dict(short="Conflicting Viewpoints", title="ACT Science: Conflicting Viewpoints",
                meta="ACT Science practice: 1000 questions on comparing scientific explanations, evidence that supports or weakens each view, and experimental design.",
                kb="Summarize each view in one line", ks="Note what each scientist thinks causes the effect, then ask which evidence fits which view.",
                std="Evaluate models: compare competing explanations and determine which evidence supports or weakens each",
                body=body, sets=sets,
                faq=[("How many Conflicting Viewpoints passages are there?", "Usually one per ACT Science test."),
                     ("Do I have to decide which view is right?", "No. You only judge what each view says and which evidence fits it."),
                     ("Is it the hardest passage?", "Many students find it hardest because it has more reading and fewer graphs.")])


# ============================================================ predictions and combining experiments
def predict(R, lv):
    c = R.choice(CTX)
    d = ctx_data(R, c, 0.3)
    if not d:
        return None
    xs, ys = d
    topic, xn, xu, _, yn, yu, sg = c[:7]
    t1, t2 = R.choice((("Sample A", "Sample B"), ("Sample 1", "Sample 2"), ("Batch X", "Batch Y")))
    f = R.choice((F(1, 2), F(3, 2), 2))
    ys2 = [y * f for y in ys]
    if any(v.denominator != 1 for v in ys2):
        return None
    ys2 = [int(v) for v in ys2]
    head = ["%s (%s)" % (xn.capitalize(), xu), "%s with %s (%s)" % (cap(yn), t1, yu), "%s with %s (%s)" % (cap(yn), t2, yu)]
    data = tbl(head, [[str(x), com(a), com(b)] for x, a, b in zip(xs, ys, ys2)])
    intro = "<span class='pas'>Students measured %s for two different samples, %s and %s, under the same conditions.</span>%s" % (c[9], t1, t2, data)
    k = pick(R, TIER(lv, ("higher", "read2"), ("higher", "same", "read2"), ("same", "ratio", "find"), ("ratio", "find", "same", "higher")))
    if k == "higher":
        hi = t2 if f > 1 else t1
        return mcq("%s<br>At every %s tested, which sample gave the greater %s?" % (intro, xn, yn), hi, [t1 if hi == t2 else t2, "Both gave the same value", "It depended on the %s" % xn],
                   "Compare the two columns row by row: %s gave the larger values each time." % hi)
    if k == "read2":
        i = R.randrange(len(xs))
        return QN("%s<br>What was the %s with %s at a %s of %s %s?" % (intro, yn, t2, xn, xs[i], xu), ys2[i], [ys[i], ys2[i - 1] if i else ys2[1], ys2[i] + ys[i]],
                  "Read the %s column: <b>%s %s</b>." % (t2, com(ys2[i]), yu), f=lambda v: com(v) + " " + yu)
    if k == "same":
        up = ys[-1] > ys[0]
        return mcq("%s<br>How did the %s affect the %s for both samples?" % (intro, xn, yn), "It %s the %s for both samples." % ("increased" if up else "decreased", yn),
                   ["It %s the %s for both samples." % ("decreased" if up else "increased", yn), "It increased the %s for %s only." % (yn, t1), "It had no effect on either sample."],
                   "Both columns %s as the %s increases." % ("rise" if up else "fall", xn))
    if k == "ratio":
        i = R.randrange(1, len(xs))
        if ys[i] == 0:
            return None
        return mcq("%s<br>At a %s of %s %s, the %s with %s was about how many times the value with %s?" % (intro, xn, xs[i], xu, yn, t2, t1), D(f) if f != 2 else "2",
                   [x for x in ("½", "1", "1.5", "2", "3") if x != (D(f) if f != 2 else "2") and not (f == F(1, 2) and x == "½")][:3] if f != F(1, 2) else ["1", "1.5", "2"],
                   "%s ÷ %s = <b>%s</b>." % (com(ys2[i]), com(ys[i]), D(f)))
    target = ys2[R.randrange(len(xs))]
    j = ys2.index(target)
    return mcq("%s<br>For %s, at what %s was the %s %s %s?" % (intro, t2, xn, yn, com(target), yu), "%s %s" % (xs[j], xu), ["%s %s" % (x, xu) for x in xs if x != xs[j]],
               "Find %s in the %s column and read across: <b>%s %s</b>." % (com(target), t2, xs[j], xu))


def inferences(G):
    sets = G.sets([(2, predict), (2, interp)])
    body = lesson(
        "<p>Inference and prediction questions ask you to combine results, compare two experiments, or predict a result that was not tested.</p>"
        "<ul><li>When two materials are compared, check whether one is always higher or whether they cross.</li>"
        "<li>For “how many times” questions, divide the two values.</li>"
        "<li>For a prediction, follow the trend in the data; do not use outside knowledge.</li></ul>",
        [("12 vs 24 mL", ["24 ÷ 12"], "2 times"), ("Both columns rise with temperature", ["same trend"], "temperature increases both")],
        ["Comparing values from different rows.",
         "Subtracting when the question asks how many times.",
         "Predicting from a single data point instead of the trend."])
    return dict(short="Predictions and Experimental Results", title="ACT Science: Predictions and Comparing Results",
                meta="ACT Science practice: 1000 questions on comparing experiments, combining results, ratios and predicting untested values, with explanations.",
                kb="Follow the trend, compare row by row", ks="Compare two columns at the same condition, divide for how many times, and continue the trend to predict.",
                std="Make predictions and draw conclusions by combining and comparing experimental results",
                body=body, sets=sets,
                faq=[("What if the two lines on a graph cross?", "Then which material is greater depends on the condition; answer for the value asked."),
                     ("How precise should predictions be?", "ACT choices are usually far apart, so an estimate from the trend is enough."),
                     ("Can I use what I know from class?", "Only rarely; the data should decide the answer.")])


UNITS = [("interpretation-of-data", 1, data_rep, IOD, "Interpretation of data"),
         ("scientific-investigation", 2, investigation, SIN, "Scientific investigation"),
         ("conflicting-viewpoints", 3, viewpoints, EOM, "Evaluation of models"),
         ("predictions-and-experimental-results", 4, inferences, EOM, "Inferences and experimental results")]
