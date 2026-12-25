# -*- coding: utf-8 -*-
"""Class 9 Science from 2026-27 (NCERT "Exploration"): the chapters and topics that the older book did not have.
   1 Entering the World of Secondary Science, 7 Simple machines, 11 Reproduction, 12 Diversity and classification, 13 Earth as a system."""
from uk_alsci import tq, nq, once_maker
from in_sci import pairs, _R, U
from in_sci9b import odd_one


def ch(xs):
    return _R[0].choice(xs)


def g(x):
    return "{:,}".format(x) if isinstance(x, int) else "{:g}".format(round(x, 6))


# =================================================================== Chapter 1: entering secondary science
SI = [("length", "metre (m)"), ("mass", "kilogram (kg)"), ("time", "second (s)"), ("electric current", "ampere (A)"), ("temperature", "kelvin (K)"), ("amount of substance", "mole (mol)"),
      ("force", "newton (N)"), ("energy", "joule (J)"), ("power", "watt (W)"), ("pressure", "pascal (Pa)"), ("frequency", "hertz (Hz)"), ("luminous intensity", "candela (cd)")]
DERIV = [("speed", "m/s"), ("acceleration", "m/s²"), ("density", "kg/m³"), ("area", "m²"), ("volume", "m³"), ("momentum", "kg m/s")]
PRE = [("kilo", 1000), ("centi", 0.01), ("milli", 0.001), ("mega", 10 ** 6), ("micro", 10 ** -6), ("nano", 10 ** -9)]
PREP = [("kilo", "10³"), ("mega", "10⁶"), ("giga", "10⁹"), ("centi", "10⁻²"), ("milli", "10⁻³"), ("micro", "10⁻⁶"), ("nano", "10⁻⁹")]


def c_conv():
    R = _R[0]
    k = R.randrange(8)
    if k == 0:
        a = R.choice([1.2, 2.5, 3.4, 0.75, 4.05, 6.8, 12.5]); return nq("The road from a village to the bus stand is %s km. How many metres is that?" % g(a), a * 1000, [a * 100, a * 10, a / 1000], " m", "1 km = 1000 m, so %s × 1000." % g(a), 6)
    if k == 1:
        a = R.choice([250, 480, 75, 1250, 640, 90]); return nq("A spice packet holds %s g. What is this in kilograms?" % g(a), a / 1000, [a / 100, a / 10, a * 1000], " kg", "1000 g = 1 kg, so divide by 1000.", 6)
    if k == 2:
        a = R.choice([1.5, 2, 2.5, 0.5, 3, 4]); return nq("A science lab period lasts %s hours. How many seconds is that?" % g(a), int(a * 3600), [int(a * 60), int(a * 360), int(a * 1000)], " s", "1 hour = 60 × 60 = 3600 s.", 6)
    if k == 3:
        a = R.choice([27, 37, 20, 100, 0, 47, -3]); return nq("A thermometer in a lab reads %s °C. What is this on the kelvin scale? (Use K = °C + 273.)" % str(a).replace("-", "−"), a + 273, [a - 273 if a > 273 else 273 - a, a + 100, a + 373], " K", "Add 273.", 6)
    if k == 4:
        a = R.choice([36, 54, 72, 90, 18, 108]); return nq("A bus moves at %s km/h. What is its speed in m/s?" % a, a * 5 // 18, [a * 18 // 5, a // 10 + 1, a * 1000 // 60], " m/s", "Multiply by 1000 m and divide by 3600 s: × 5/18.", 6)
    if k == 5:
        a = R.choice([7.2, 0.35, 5, 0.08, 12]); return nq("A cell is seen under a microscope. A wire beside it is %s mm thick. How many micrometres is that?" % g(a), a * 1000, [a * 100, a * 10, a / 1000], " μm", "1 mm = 1000 μm.", 6)
    if k == 6:
        a = R.choice([250, 750, 1250, 330, 200]); return nq("A water bottle holds %s mL. What is its volume in litres?" % g(a), a / 1000, [a / 100, a / 10, a * 1000], " L", "1000 mL = 1 L.", 6)
    a = R.choice([2, 3, 5, 0.5, 1.5]); return nq("A field measures %s m². How many cm² is that?" % g(a), a * 10000, [a * 100, a * 1000, a * 1000000], " cm²", "1 m = 100 cm, so 1 m² = 100 × 100 cm² = 10,000 cm².", 6)


def c_fermi():
    R = _R[0]
    k = R.randrange(6)
    if k == 0:
        b = R.choice([12, 15, 16, 18, 20]); return nq("You take about %d breaths a minute. Estimate how many breaths you take in one day." % b, b * 1440, [b * 60, b * 24, b * 144], "", "A day has 24 × 60 = 1440 minutes, so %d × 1440." % b, 5)
    if k == 1:
        f, r = R.choice([10, 12, 15, 20]), R.choice([20, 25, 30, 40]); return nq("A building has %d floors with %d stairs between two floors. About how many stairs lead from the ground floor to the top floor (floor %d)?" % (f, r, f), f * r, [f + r, f * r * 10, f * r // 2], "", "Floor %d is %d storeys up, with %d stairs each." % (f, f, r), 5)
    if k == 2:
        p, l = R.choice([400, 600, 800, 1200]), R.choice([2, 3]); return nq("A school has %d students. Each drinks about %d litres of water in a school day. Estimate the water needed for a week of 6 days." % (p, l), p * l * 6, [p * l, p * 6, p * l * 60], " L", "%d × %d × 6." % (p, l), 6)
    if k == 3:
        n, m = R.choice([20, 25, 50, 100]), R.choice([4, 5, 10]); return nq("A stack of %d identical coins weighs %d g. Estimate the mass of one coin." % (n, n * m), m, [n * m // 10 + 1, m * 10, n], " g", "Divide the total mass by the number of coins. Measuring many and dividing gives a better value than weighing one.", 4)
    if k == 4:
        h = R.choice([70, 72, 75, 80]); return nq("A heart beats about %d times a minute. Estimate the beats in one hour." % h, h * 60, [h * 24, h * 600, h * 6], "", "%d × 60 minutes." % h, 6)
    n, t = R.choice([10, 20, 25]), R.choice([1.5, 2, 1.2, 1.8]); return nq("A student times %d swings of a pendulum: %s s. What is the time for one swing?" % (n, g(n * t)), t, [n * t, t * 10, n / t if n / t != t else 7], " s", "Divide the total time by %d. The reaction-time error is shared by all swings." % n, 4)


MODELS = [("a globe", "the shape of the Earth and the places of continents"), ("a ball-and-stick model", "how atoms are joined in a molecule"), ("a map", "distances and directions between places"),
          ("a food web drawing", "who eats whom in an ecosystem"), ("a wind tunnel model of a train", "how air flows past the real train"), ("a computer weather model", "how the weather may develop in the next days"),
          ("a circuit diagram", "how electrical parts are connected"), ("a graph of distance and time", "how the position of an object changes")]
STEPS = [("an observation", "The leaves near the window are greener."), ("a question", "Does the amount of light change how green the leaves are?"), ("a hypothesis", "Less light makes leaves paler, because they form less chlorophyll."),
         ("a prediction", "The plant in the cupboard will be yellow by Sunday."), ("a conclusion", "In this test, the plants with less light had paler leaves.")]
VARS = [("which soil holds more water", "the type of soil", "the amount of water poured"), ("whether hot water dissolves sugar faster", "the temperature of the water", "the amount of sugar"),
        ("whether a longer pendulum swings more slowly", "the length of the string", "the mass of the bob"), ("which cloth dries fastest", "the type of cloth", "the size of the cloth pieces"),
        ("whether seeds sprout faster in warmth", "the temperature", "the kind of seed"), ("how the slope changes the speed of a toy car", "the height of the ramp", "the toy car used")]


def c_var():
    R = _R[0]
    t, ind, con = R.choice(VARS)
    if R.random() < 0.5:
        return tq("A student wants to find out %s. What should be changed on purpose?" % t, ind, [con, "nothing at all", "everything at the same time"], "Change only the thing you are testing.")
    return tq("A student wants to find out %s. Which of these must be kept the same?" % t, con, [ind, "the result that is measured", "nothing; all things may change"], "Keep all other conditions the same, or you cannot tell what caused the result.")


BANK1 = [("Why do scientists use models?", "to study things that are too big, small, fast or complex", ["because models are always exactly true", "to avoid doing any experiments at all", "because models never have to be changed"], "A model keeps the important features and leaves out the rest."),
         ("What happens when new evidence does not fit a scientific model?", "the model is improved or replaced", ["the evidence is thrown away", "the model stays; it cannot be wrong", "scientists vote on the result"], "Science corrects itself: the models of the atom changed several times."),
         ("Which statement about a scientific law is correct?", "it describes a regular pattern in nature", ["it is passed by the Parliament", "it is only a guess without tests", "it can never be tested again"], "A law tells what happens; a theory explains why."),
         ("What is a scientific theory?", "a well-tested explanation of many observations", ["a guess made before an experiment", "an opinion of one famous scientist", "a rule that nobody may question"], "In everyday talk 'theory' may mean a guess; in science it does not."),
         ("A message says, “This drink makes you 10 cm taller in a week.” What is the best first question?", "What is the evidence, and who tested it?", ["How many people forwarded it?", "Does the bottle look nice?", "Is it written in capital letters?"], "Popularity is not evidence."),
         ("A friend says that a paper cup weighs 5 kg. Without a balance, how do you know this is wrong?", "5 kg is as heavy as a full bag of rice", ["paper cannot be weighed", "cups have no mass", "the unit kg is not allowed for paper"], "Compare with something you know: a rough estimate catches big mistakes."),
         ("Why do scientists all over the world use SI units?", "so that everyone can compare results", ["because other units do not exist", "because SI units are more beautiful", "so that results stay secret"], "A common language of measurement prevents mistakes."),
         ("Which of these is written correctly?", "12 kg", ["12 KG.", "12 kgs", "12 kilo.g"], "Symbols have no plural and no full stop. k for kilo is a small letter."),
         ("Which of these is written correctly?", "50 N", ["50 Newtons.", "50 Ns", "50 nt"], "The symbol of a unit named after a person has a capital letter: N, J, W, Pa."),
         ("Why is an experiment repeated several times?", "to see if the result is reliable", ["to use up the material", "because the first result is always wrong", "to make it take longer"], "One reading may be a slip. Similar readings give confidence."),
         ("Four readings of a length are 12.1 cm, 12.2 cm, 15.8 cm and 12.1 cm. What should the student do?", "check the reading 15.8 cm again", ["take 15.8 cm as the answer", "write that all are the same", "add the four readings"], "One value is far from the others; it is probably a mistake."),
         ("What does a mathematical relation such as v = s/t give to science?", "a short, exact way to predict", ["a decoration for the page", "a reason not to measure", "a rule only for exams"], "Mathematics is the language in which many models are written."),
         ("Which estimate for the height of a classroom door is sensible?", "about 2 m", ["about 20 m", "about 20 cm", "about 2 km"], "An adult is less than 2 m tall and walks through."),
         ("Which estimate for the mass of a cricket ball is sensible?", "about 160 g", ["about 16 kg", "about 1.6 g", "about 1,600 kg"], "It is about as heavy as a medium apple."),
         ("Which estimate for the thickness of a sheet of paper is sensible?", "about 0.1 mm", ["about 1 cm", "about 10 mm", "about 1 m"], "500 sheets are about 5 cm high; 50 mm ÷ 500 = 0.1 mm."),
         ("Which is a testable statement?", "Salt water boils at a higher temperature than pure water.", ["Blue is the best colour.", "Everybody should like science.", "Mangoes are nicer than bananas."], "You can check it with a thermometer. The others are opinions."),
         ("Who should be thanked in a project report when you use their photographs or ideas?", "the people who made them", ["nobody", "only the printer", "only your class"], "Giving credit is a part of honest science."),
         ("What does a scientist do with a result that surprises her?", "she repeats it and asks others to check", ["she hides it", "she changes the numbers", "she stops working"], "Many discoveries began with a surprise that could be repeated.")]

# =================================================================== Chapter 7: simple machines
LEV = {"a first-class lever (fulcrum in the middle)": ["a see-saw", "a pair of scissors", "a crowbar resting on a stone", "a beam balance", "a claw hammer pulling a nail"],
       "a second-class lever (load in the middle)": ["a wheelbarrow", "a lemon squeezer", "a nutcracker", "a bottle opener"],
       "a third-class lever (effort in the middle)": ["a pair of tongs (chimta)", "a fishing rod", "a broom", "tweezers", "the human forearm lifting a book"]}
MACH = [("a ramp for wheelchairs", "an inclined plane"), ("the wheel over a village well", "a pulley"), ("a see-saw", "a lever"), ("a doorstop pushed under a door", "a wedge"), ("the lid of a pickle jar", "a screw"),
        ("the steering wheel of a bus", "a wheel and axle"), ("a flagpole rope at the top", "a pulley"), ("the blade of an axe", "a wedge"), ("a crowbar", "a lever"), ("a winding road up a hill", "an inclined plane")]
MACH_KINDS = ["an inclined plane", "a pulley", "a lever", "a wedge", "a screw", "a wheel and axle"]


def m_mach():
    R = _R[0]
    a, b = R.choice(MACH)
    return tq("Which simple machine is %s?" % a, b, R.sample([x for x in MACH_KINDS if x != b], 3), "%s is %s." % (a[0].upper() + a[1:], b))


def m_ma():
    R = _R[0]
    e, m = R.choice([20, 25, 40, 50, 60, 75, 80, 120]), R.choice([2, 3, 4, 5, 6])
    k = R.randrange(3)
    if k == 0:
        return nq("With a machine, an effort of %d N lifts a load of %d N. What is the mechanical advantage?" % (e, e * m), m, [m * e, e * m - e, m + 1, 1 / m], "", "MA = load ÷ effort = %d ÷ %d. It has no unit." % (e * m, e), 4)
    if k == 1:
        return nq("A machine has a mechanical advantage of %d. What effort is needed for a load of %d N?" % (m, e * m), e, [e * m * m, e * m + m, e * m - m], " N", "Effort = load ÷ MA = %d ÷ %d." % (e * m, m), 5)
    return nq("A machine has a mechanical advantage of %d. What load can an effort of %d N lift?" % (m, e), e * m, [e // m if e % m == 0 else e + m, e + m * 10, e * m * 10], " N", "Load = effort × MA = %d × %d." % (e, m), 5)


def m_lever():
    R = _R[0]
    d1, d2 = R.choice([10, 15, 20, 25, 30, 40]), R.choice([60, 80, 90, 100, 120, 150])
    L = R.choice([120, 180, 240, 300, 360, 600])
    if (L * d1) % d2 or L * d1 // d2 < 10:
        return None
    E = L * d1 // d2
    if R.random() < 0.6:
        return nq("A %d N stone is lifted with a crowbar. The stone is %d cm from the fulcrum and the hands are %d cm from it. What effort is needed?" % (L, d1, d2), E, [L * d2 // d1, L, L - E if L - E != E else E + 5], " N",
                  "Load × load arm = effort × effort arm: %d × %d = E × %d." % (L, d1, d2), 5)
    return nq("On a see-saw, a child of weight %d N sits %d cm from the fulcrum. How far from the fulcrum must a child of weight %d N sit to balance?" % (L, d1 * 4, L * 4 // 3), d1 * 3, [d1 * 4, d1 * 16 // 3, d1 * 2], " cm",
              "Weight × distance must be equal on both sides: %d × %d ÷ %d." % (L, d1 * 4, L * 4 // 3), 5)


def m_ramp():
    R = _R[0]
    h, m = R.choice([1, 2, 0.5, 1.5]), R.choice([2, 3, 4, 5, 6, 8])
    l, W = h * m, R.choice([240, 480, 600, 960, 1200])
    k = R.randrange(3)
    if k == 0:
        return nq("A smooth ramp is %s m long and %s m high. What is its mechanical advantage?" % (g(l), g(h)), m, [h / l, l + h, l * h if l * h != m else l * h + 1], "", "MA of a smooth ramp = length ÷ height = %s ÷ %s." % (g(l), g(h)), 4)
    if k == 1:
        return nq("A drum of weight %d N is rolled up a smooth ramp %s m long into a truck %s m high. What force is needed along the ramp?" % (W, g(l), g(h)), W / m, [W, W * m, W - W / m if W - W / m != W / m else W / 4], " N",
                  "Work is the same: F × %s = %d × %s." % (g(l), W, g(h)), 5)
    return nq("A drum of weight %d N is taken up to a truck %s m high along a smooth ramp %s m long. How much work is done?" % (W, g(h), g(l)), W * h, [W * l, W / m, W / h if h != 1 else W + 1], " J", "Work = weight × height = %d × %s. The ramp saves force, not work." % (W, g(h)), 5)


def m_work():
    R = _R[0]
    k = R.randrange(4)
    if k == 0:
        F, s = R.choice([20, 35, 50, 80, 120]), R.choice([2, 3, 4, 5, 6, 10]); return nq("A trolley is pushed with %d N for %d m in the direction of the force. How much work is done?" % (F, s), F * s, [F + s, F // s, F * s * 10], " J", "W = F × s = %d × %d." % (F, s), 5)
    if k == 1:
        m, h = R.choice([2, 5, 10, 15, 20, 40]), R.choice([1, 2, 3, 4, 5]); return nq("A %d kg sack is lifted %d m. How much potential energy does it gain? (Take g = 10 m/s².)" % (m, h), m * h * 10, [m * h, m * 10, m * h * 100], " J", "PE = mgh = %d × 10 × %d." % (m, h), 6)
    if k == 2:
        W, t = R.choice([600, 1200, 1800, 2400, 3000]), R.choice([10, 20, 30, 60]); return nq("A pump does %s J of work in %d s. What is its power?" % (g(W), t), W // t, [W * t, W // t * 60, W - t], " W", "P = W ÷ t = %s ÷ %d." % (g(W), t), 6)
    m, v = R.choice([2, 4, 10, 20, 50]), R.choice([2, 3, 4, 5, 6, 10]); return nq("A %d kg load on a trolley moves at %d m/s. What is its kinetic energy?" % (m, v), m * v * v // 2, [m * v, m * v * v, m * v // 2], " J", "KE = ½mv² = ½ × %d × %d²." % (m, v), 6)


BANK7 = [("What does a simple machine do?", "it makes work easier by changing a force", ["it creates energy from nothing", "it makes the load lighter", "it stops gravity"], "It may change the size or the direction of the force."),
         ("A ramp lets you use a smaller force. What do you pay for it?", "you push over a longer distance", ["you do no work at all", "the load becomes heavier", "nothing, it is free"], "Force × distance stays at least the same."),
         ("A single fixed pulley over a well has a mechanical advantage of 1. Why is it still useful?", "you can pull downwards with your weight", ["it halves the effort", "it doubles the water", "it needs no rope"], "It changes only the direction of the force."),
         ("Why can no real machine give out more work than is put in?", "energy cannot be created", ["machines are always small", "loads have no weight", "effort is always zero"], "Friction even turns a part into heat, so the useful work is less."),
         ("What is the fixed point of a lever called?", "the fulcrum", ["the effort", "the load", "the axle rod"], "The lever turns about the fulcrum."),
         ("Where should you hold a long spanner to loosen a tight nut most easily?", "at the far end", ["close to the nut", "in the middle", "it makes no difference"], "A longer effort arm needs a smaller force."),
         ("Why are the blades of cloth scissors long and those of metal cutters short?", "metal needs a larger force, so the load arm is short", ["short blades look better", "cloth is heavier than metal", "long blades are cheaper"], "A short load arm and long handles give a large force."),
         ("Tongs (chimta) have a mechanical advantage less than 1. Why do we use them?", "they keep the hand away and give a wide movement", ["they lift heavier loads", "they create heat", "they need no effort"], "Third-class levers win distance and safety, not force."),
         ("A mountain road goes up in bends. Which idea does it use?", "a long gentle inclined plane needs less force", ["a bend removes gravity", "the road works as a pulley", "bends make the bus lighter"], "The bus climbs the same height over a longer way."),
         ("What is a movable pulley?", "a pulley fixed to the load, moving with it", ["a pulley fixed to the ceiling", "a wheel without a rope", "a pulley on a truck"], "Two parts of the rope share the load, so MA is 2 (without friction)."),
         ("A machine with a mechanical advantage of 4 lifts a load by 1 m. How far does the effort move, without friction?", "4 m", ["1 m", "0.25 m", "5 m"], "What is won in force is lost in distance."),
         ("A person holds a heavy bag still for one minute. How much work is done on the bag?", "zero", ["a great deal", "its weight × 60", "60 J"], "There is no displacement, so W = F × 0 = 0."),
         ("Oil is put on the axle of a pulley. What changes?", "less effort is wasted against friction", ["the load becomes lighter", "gravity is weaker", "the rope becomes longer"], "More of the work becomes useful work."),
         ("Which measure compares load and effort?", "mechanical advantage", ["power", "potential energy", "displacement"], "MA = load ÷ effort. It has no unit.")]

# =================================================================== Chapter 11: reproduction
ASEX = [("Amoeba", "binary fission"), ("yeast", "budding"), ("bread mould (Rhizopus)", "spore formation"), ("a potato tuber", "vegetative propagation"), ("Planaria", "regeneration"), ("Hydra with a small bud on its side", "budding"),
        ("Spirogyra breaking into pieces", "fragmentation"), ("Plasmodium", "multiple fission"), ("Bryophyllum with plantlets on its leaves", "vegetative propagation"), ("Paramecium", "binary fission"), ("a money plant grown from a cutting", "vegetative propagation")]
ASEX_K = ["binary fission", "budding", "spore formation", "vegetative propagation", "regeneration", "fragmentation", "multiple fission"]
VEG = [("potato", "a stem tuber"), ("ginger", "a rhizome (underground stem)"), ("onion", "a bulb"), ("Bryophyllum", "a leaf"), ("sweet potato", "a root"), ("sugar cane", "a stem cutting"), ("mint", "a runner (creeping stem)")]
FLOW = [("sepals", "protecting the flower in the bud"), ("petals", "attracting insects with colour"), ("the anther", "making pollen grains"), ("the filament", "holding up the anther"), ("the stigma", "receiving pollen"),
        ("the style", "joining the stigma to the ovary"), ("the ovary", "containing the ovules"), ("the ovule", "holding the egg cell")]
AFTER = [("the ovary", "the fruit"), ("the ovule", "the seed"), ("the zygote", "the embryo"), ("the wall of the ovary", "the wall of the fruit")]
POLL = {"pollinated mainly by wind": ["maize", "bajra", "a pine tree", "most grasses", "the date palm"], "pollinated mainly by insects": ["sunflower", "mustard", "marigold", "mango"], "pollinated by water": ["Vallisneria", "Hydrilla"]}
HUM = [("the testes", "making sperm"), ("the ovaries", "releasing an ovum about once a month"), ("the oviduct (fallopian tube)", "the place where fertilisation takes place"), ("the uterus", "the place where the baby develops"),
       ("the placenta", "passing oxygen and food from mother to baby"), ("the umbilical cord", "joining the baby to the placenta")]
DEV = [("a frog", "fertilisation outside the body, in water"), ("a hen", "fertilisation inside the body, then eggs with a shell"), ("a cow", "fertilisation inside the body; the young develop in the uterus")]


def m_asex():
    R = _R[0]
    a, b = R.choice(ASEX)
    return tq("How does this reproduce: %s?" % a, b, R.sample([x for x in ASEX_K if x != b], 3), "%s: %s." % (a[0].upper() + a[1:], b))


def m_double():
    R = _R[0]
    k = R.randrange(6)
    if k == 3:
        n, p = R.choice([50, 100, 200, 40, 25]), R.choice([80, 60, 92, 76, 48, 84]); return nq("A farmer tests %d moong seeds on wet cloth. %d sprout. What is the germination rate?" % (n, n * p // 100), p, [100 - p, n * p // 100 if n != 100 else p + 10, p // 2], "%", "%d ÷ %d × 100." % (n * p // 100, n), 5)
    if k == 4:
        n, m = R.choice([6, 8, 9, 10]), R.choice([2, 3, 4]); return nq("The ovary of a pea flower holds %d ovules. Only %d of them are fertilised. How many seeds can the pod have at most?" % (n, n - m), n - m, [n, m, n + m], "", "Only a fertilised ovule becomes a seed.", 5)
    if k == 5:
        e, s = R.choice([2000, 3000, 4000, 5000]), R.choice([1, 2, 3]); return nq("A frog lays %s eggs. Only %d in every 1,000 survive to become adults. How many adults come from these eggs?" % (g(e), s), e * s // 1000, [e // 10, s * 1000, e * s // 100], "", "%s ÷ 1,000 × %d. External fertilisation goes with great losses." % (g(e), s), 6)
    if k == 0:
        t, n = R.choice([20, 30]), R.choice([3, 4, 5, 6]); return nq("A bacterium divides into two every %d minutes. How many bacteria come from one bacterium after %d minutes?" % (t, t * n), 2 ** n, [2 * n, 2 ** (n - 1), n * n if n * n != 2 ** n else n + 3, 2 ** (n + 1)], "", "%d divisions: 2 × 2 × … (%d times) = %d." % (n, n, 2 ** n), 6)
    if k == 1:
        c = R.choice([(46, "a human being"), (14, "a pea plant"), (20, "a maize plant"), (24, "a rice plant"), (38, "a cat"), (78, "a dog"), (40, "a mango tree")]); return nq("The body cells of %s have %d chromosomes. How many are in one of its gametes?" % (c[1], c[0]), c[0] // 2, [c[0], c[0] * 2, c[0] // 2 + 2], "", "A gamete has half the number, so that the zygote gets the full number again.", 5)
    c = R.choice([(23, "human"), (7, "pea"), (12, "rice"), (10, "maize"), (20, "mango")]); return nq("A %s gamete has %d chromosomes. How many has the zygote?" % (c[1], c[0]), c[0] * 2, [c[0], c[0] * 4, c[0] + 2], "", "Two gametes join: %d + %d." % (c[0], c[0]), 5)


BANK11 = [("Why is reproduction needed, although an individual can live without it?", "it keeps the species going", ["it gives the parent more energy", "it repairs the parent's body", "it stops ageing"], "Nutrition keeps the individual alive; reproduction keeps the species alive."),
          ("What is the main advantage of sexual reproduction?", "it produces variation", ["it is always faster", "it needs only one parent", "all young are identical"], "Variation helps some members of a species to survive when conditions change."),
          ("What is true of plants grown from cuttings of one rose bush?", "they are almost identical to the parent", ["they are all different", "they never flower", "they come from seeds"], "One parent, no joining of gametes: the DNA is copied."),
          ("Why do growers propagate bananas from suckers and not from seeds?", "edible bananas have no good seeds", ["seeds are too heavy", "suckers are sweeter", "bananas have no stem"], "Vegetative propagation is the only easy way for seedless plants."),
          ("What is pollination?", "the transfer of pollen from anther to stigma", ["the joining of two gametes", "the opening of a seed", "the falling of petals"], "The joining of the gametes comes later: that is fertilisation."),
          ("What is cross-pollination?", "pollen reaches a flower of another plant of the same kind", ["pollen falls on the leaves", "pollen reaches a different species", "pollen stays in the anther"], "Pollen from another plant mixes the characters."),
          ("Why is a pollen tube needed?", "it carries the male gamete to the ovule", ["it feeds the insects", "it holds up the flower", "it makes nectar"], "It grows from the stigma through the style."),
          ("What does a seed need to germinate?", "water, air and a suitable temperature", ["soil, light and manure", "only sunlight", "only soil"], "Gram sprouts on wet cloth in a dark cupboard."),
          ("What is the part of the seed that grows into the root?", "the radicle", ["the plumule", "the cotyledon", "the seed coat"], "The plumule grows into the shoot."),
          ("What do the cotyledons of a gram seed do?", "store food for the young plant", ["make pollen", "take in light before sprouting", "protect the pod"], "The seedling lives on this store until it has green leaves."),
          ("Why does a frog lay hundreds of eggs, but a cow has usually one calf?", "most frog eggs and tadpoles are lost in water", ["frogs are larger", "cows live much longer than frogs", "frog eggs are heavier"], "External fertilisation and no care: great losses are balanced by numbers."),
          ("What is a zygote?", "the single cell formed when two gametes join", ["a ripe ovary", "a young root", "a grain of pollen"], "It divides again and again and becomes the embryo."),
          ("At puberty the body changes. Which statement is correct?", "the changes start at different ages and are normal", ["everyone changes on the same birthday", "only girls change", "the changes are a disease"], "Hormones start these changes, often between 10 and 15 years."),
          ("What is menstruation?", "the monthly shedding of the lining of the uterus", ["an illness that must be hidden", "the start of digestion", "a kind of injury"], "It is a natural process. Hygiene matters; there is no reason for shame."),
          ("What is the legal minimum age of marriage for women in India at present?", "18 years", ["14 years", "15 years", "16 years"], "Early pregnancy is a danger to the health of mother and child."),
          ("A farmer dusts pollen by hand on bottle gourd flowers. Why?", "too few insects visit the flowers", ["to clean the flowers", "to stop the fruits from growing", "to change the soil"], "Without pollination there is no fruit."),
          ("Which of these joins in fertilisation?", "a male gamete and an egg cell", ["a stigma and a style", "two pollen grains", "a root and a shoot"], "Together they form the zygote."),
          ("What is grafting?", "joining a cut stem of one plant to the rooted stem of another", ["planting many seeds in a pot", "putting manure round the roots", "drying seeds in the sun"], "Alphonso and Dasheri mango trees are multiplied like this.")]

# =================================================================== Chapter 12: diversity and classification
KING = {"Monera": ["bacteria", "cyanobacteria (blue-green algae)", "Rhizobium", "E. coli"], "Protista": ["Amoeba", "Paramecium", "Euglena", "Plasmodium"], "Fungi": ["yeast", "mushroom", "bread mould", "Penicillium"],
        "Plantae": ["fern", "moss", "deodar", "mustard"], "Animalia": ["sponge", "earthworm", "butterfly", "sparrow"]}
KFEAT = [("Monera", "single cells without a true nucleus"), ("Protista", "mostly single cells with a true nucleus"), ("Fungi", "cell walls of chitin; they absorb food"), ("Plantae", "cell walls of cellulose; they make their own food"),
         ("Animalia", "no cell wall; they eat other organisms")]
PLANT = {"Thallophyta (algae)": ["Spirogyra", "Ulva", "Chara", "Ulothrix"], "Bryophyta": ["Funaria (moss)", "Marchantia", "Riccia"], "Pteridophyta": ["a fern", "Marsilea", "Equisetum (horsetail)"], "Gymnosperms": ["Pinus", "deodar", "Cycas"],
         "Angiosperms": ["mango", "wheat", "sunflower", "banyan"]}
PFEAT = [("Thallophyta (algae)", "body not divided into root, stem and leaves"), ("Bryophyta", "small land plants without vessels; they need water to reproduce"), ("Pteridophyta", "roots, stem, leaves and vessels, but no seeds"),
         ("Gymnosperms", "naked seeds, often in cones"), ("Angiosperms", "seeds inside a fruit")]
ANIM = {"Porifera": ["Sycon", "Spongilla", "a bath sponge"], "Coelenterata (Cnidaria)": ["Hydra", "a jellyfish", "a coral", "a sea anemone"], "Platyhelminthes": ["Planaria", "a tapeworm", "a liver fluke"], "Nematoda": ["Ascaris (roundworm)", "Wuchereria (filarial worm)"],
        "Annelida": ["an earthworm", "a leech"], "Arthropoda": ["a prawn", "a scorpion", "a mosquito", "a crab"], "Mollusca": ["a snail", "an octopus", "Pila"], "Echinodermata": ["a starfish", "a sea urchin"], "Chordata": ["a rohu fish", "a frog", "a peacock", "an elephant"]}
AFEAT = [("Porifera", "a body with many pores and a canal system"), ("Coelenterata (Cnidaria)", "a hollow body with stinging cells"), ("Platyhelminthes", "a flat, ribbon-like body"), ("Nematoda", "a round, unsegmented thread-like body"), ("Annelida", "a body made of ring-like segments"),
         ("Arthropoda", "jointed legs and a hard outer skeleton"), ("Mollusca", "a soft body, often with a shell"), ("Echinodermata", "a spiny skin and a water-filled tube system"), ("Chordata", "a notochord at some stage of life")]
VERT = {"a fish": ["rohu", "a seahorse", "a shark", "hilsa"], "an amphibian": ["a frog", "a toad", "a salamander"], "a reptile": ["a gharial", "a tortoise", "a king cobra", "a house lizard"], "a bird": ["an ostrich", "a penguin", "a peacock", "a hornbill"],
        "a mammal": ["a bat", "a whale", "a Gangetic dolphin", "an elephant", "a platypus"]}
SCI = [("mango", "Mangifera indica"), ("tiger", "Panthera tigris"), ("peacock", "Pavo cristatus"), ("banyan", "Ficus benghalensis"), ("lotus", "Nelumbo nucifera"), ("Asian elephant", "Elephas maximus"), ("human being", "Homo sapiens"), ("neem", "Azadirachta indica"),
       ("rice", "Oryza sativa"), ("pea", "Pisum sativum"), ("Asiatic lion", "Panthera leo"), ("king cobra", "Ophiophagus hannah")]
WHO = [("Carl Linnaeus", "the two-part scientific names"), ("Aristotle", "an early grouping of animals by where they live"), ("Robert Whittaker", "the five-kingdom system of 1969"), ("Carl Woese", "the three domains, from the study of RNA"),
       ("Charles Darwin", "the idea of evolution by natural selection"), ("Birbal Sahni", "the study of fossil plants in India"), ("Salim Ali", "the study of the birds of India")]
RANK = ["kingdom", "phylum", "class", "order", "family", "genus", "species"]


def grp(d, q):
    def f():
        R = _R[0]
        k = R.choice(sorted(d)); a = R.choice(d[k])
        return tq(q % a, k, R.sample([x for x in sorted(d) if x != k], 3), "%s belongs to %s." % (a[0].upper() + a[1:], k))
    return f


def m_rank():
    R = _R[0]
    i = R.randrange(7)
    k = R.randrange(3)
    if k == 0 and i < 6:
        a = RANK[i + 1]; return tq("Which rank comes directly below %s?" % RANK[i], a, R.sample([x for x in RANK if x not in (a, RANK[i])], 3), "The order is kingdom, phylum, class, order, family, genus, species.")
    if k == 1 and i > 0:
        a = RANK[i - 1]; return tq("Which rank comes directly above %s?" % RANK[i], a, R.sample([x for x in RANK if x not in (a, RANK[i])], 3), "The order is kingdom, phylum, class, order, family, genus, species.")
    s = sorted(R.sample(range(7), 4)); hi = R.random() < 0.5
    a = RANK[s[0]] if hi else RANK[s[-1]]
    return tq("Which of these groups contains the %s kinds of living things: %s?" % ("most" if hi else "fewest", ", ".join(RANK[x] for x in s)), a, [RANK[x] for x in s if RANK[x] != a], "Going down from kingdom to species, the groups get smaller and their members more alike.")


BANK12 = [("Why do we classify living things?", "to study a huge variety in an orderly way", ["to make their names longer", "because they never change", "to keep them in zoos"], "Groups with common features also show how organisms are related."),
          ("Which way of writing a scientific name is correct?", "genus with a capital, species with a small letter", ["both words with a capital letter", "both words with a small letter", "species first, then the genus"], "Print it in italics: <i>Panthera tigris</i>. By hand, underline both words."),
          ("Tiger (Panthera tigris) and lion (Panthera leo) share the first word. What does it show?", "they belong to the same genus", ["they are the same species", "they live in the same forest", "they have the same colour"], "The first word is the genus."),
          ("Why are common names not enough?", "the same plant has different names in different languages", ["they are too short", "scientists may not use them", "they change every day"], "Mango is aam, maavinkai, mamidi, maanga … but everywhere Mangifera indica."),
          ("Where do viruses belong in the five kingdoms?", "they are not placed in any of them", ["in Monera", "in Protista", "in Fungi"], "They have no cells and multiply only inside living cells."),
          ("Why are fungi no longer grouped with plants?", "they have no chlorophyll and walls of chitin", ["they are always poisonous", "they can walk", "they have no cells"], "They absorb food from dead or living matter."),
          ("Why is a bat a mammal and not a bird?", "it has hair and feeds its young with milk", ["it flies at night", "it has two legs", "it lays no eggs in trees"], "Flying alone does not make a bird."),
          ("Why is a whale not a fish?", "it breathes with lungs and feeds its young with milk", ["it is too big", "it lives in salt water", "it has no tail"], "It is a mammal that lives in the sea."),
          ("What is a species?", "organisms that can breed with each other and have fertile young", ["all animals in one forest", "all plants of the same height", "animals of the same colour"], "A mule, the young of a horse and a donkey, is usually not fertile."),
          ("What is a biodiversity hotspot?", "a region rich in species found nowhere else and under threat", ["the hottest place of a country", "a zoo with many animals", "a desert without life"], "The Western Ghats and the Himalaya are examples in India."),
          ("Which of these is a biodiversity hotspot?", "the Western Ghats", ["the Thar Desert", "the city of Delhi", "the Deccan railway"], "Thousands of species live there, many of them nowhere else."),
          ("What does endemic mean?", "found only in one region", ["found everywhere", "dangerous", "extinct"], "The Nilgiri tahr is endemic to the southern Western Ghats."),
          ("Similar bones in the arm of a man, the wing of a bat and the flipper of a whale point to …", "a common ancestor", ["the same food", "the same size", "the same home"], "They do different work but have the same plan."),
          ("What does a dichotomous key ask at every step?", "a question with two possible answers", ["the price of the animal", "three names to learn", "the date of discovery"], "Answer yes or no until one name is left."),
          ("Which feature is best for a first division of living things into groups?", "whether the cells have a true nucleus", ["the colour of the body", "the size of the body", "the name in Hindi"], "Basic features of the cell decide much of the rest."),
          ("Which feature do all vertebrates share?", "a backbone", ["warm blood", "four legs", "hair"], "Fish, amphibians, reptiles, birds and mammals have a backbone."),
          ("Moss is called the amphibian of the plant kingdom. Why?", "it lives on land but needs water to reproduce", ["it can jump", "it eats insects", "it has a green skin"], "Its male gametes swim to the egg."),
          ("What is the best way to protect the wild tiger as a species?", "protect its forest and its prey", ["put all tigers in cages", "feed them with bread", "remove the deer"], "A species lives in a web with other species.")]

# =================================================================== Chapter 13: Earth as a system
SPH = {"the atmosphere": ["wind", "oxygen in the air", "ozone", "water vapour"], "the hydrosphere": ["the Ganga", "groundwater", "the Arabian Sea", "a village pond"], "the geosphere": ["the Deccan basalt", "soil minerals", "a sandstone hill", "magma"],
       "the biosphere": ["a banyan tree", "soil bacteria", "a herd of cows", "people"], "the cryosphere": ["the Gangotri glacier", "snow on Nanda Devi", "Antarctic ice", "frozen ground in Ladakh"]}
LINK = [("rain wears away a hill", "the hydrosphere acts on the geosphere"), ("a volcano sends gas into the air", "the geosphere acts on the atmosphere"), ("trees give out oxygen", "the biosphere acts on the atmosphere"), ("warm air melts a glacier", "the atmosphere acts on the cryosphere"),
        ("roots split a rock", "the biosphere acts on the geosphere"), ("a melting glacier fills a river", "the cryosphere acts on the hydrosphere")]
WIND = [("a sea breeze", "from the sea to the land, by day"), ("a land breeze", "from the land to the sea, at night"), ("the southwest monsoon", "from the sea to the land, June to September"), ("the northeast (retreating) monsoon", "from the land to the sea, in winter")]
NIT = [("nitrogen fixation", "turning nitrogen of the air into compounds in the soil"), ("nitrification", "turning ammonia into nitrites and nitrates"), ("assimilation", "taking up nitrates and building proteins"), ("ammonification", "turning dead matter and waste into ammonia"),
       ("denitrification", "turning nitrates back into nitrogen gas")]
CARB = [("photosynthesis", "takes carbon dioxide out of the air"), ("burning of coal", "adds carbon dioxide to the air quickly"), ("the making of coal and limestone", "stores carbon for millions of years"), ("carbon dioxide dissolving in the sea", "moves carbon from air to water")]
CARB_W = ["turns carbon into nitrogen", "has nothing to do with carbon"]
WAT = [("evaporation", "liquid water of seas and ponds becomes vapour"), ("transpiration", "plants give out water vapour through their leaves"), ("condensation", "water vapour turns into the droplets of a cloud"), ("precipitation", "water falls as rain, snow or hail"),
       ("infiltration", "water soaks into the ground"), ("run-off", "water flows over the land into rivers")]
ALB = [("fresh snow", 80), ("sand", 40), ("grass", 25), ("dark forest", 15), ("fresh asphalt", 5), ("a white-washed roof", 70), ("a dark roof", 15)]


def m_alb():
    R = _R[0]
    if R.random() < 0.45:
        xs = R.sample(ALB, 4)
        if len({v for _, v in xs}) < 4:
            return None
        hi = R.random() < 0.5
        xs.sort(key=lambda t: t[1])
        a = xs[-1] if hi else xs[0]
        return tq("Which of these surfaces %s sunlight: %s?" % ("reflects the most" if hi else "absorbs the most", ", ".join(x for x, _ in sorted(xs))), a[0], [x for x, _ in xs if x != a[0]], "Light surfaces reflect more; dark surfaces absorb more and become hotter.")
    s, v = R.choice(ALB); E = R.choice([400, 500, 600, 800, 1000])
    if R.random() < 0.5:
        return nq("%s reflects about %d%% of the sunlight. %s W/m² fall on it. How much is absorbed?" % (s[0].upper() + s[1:], v, g(E)), E * (100 - v) // 100, [E * v // 100, E - v, E * (100 - v) // 1000], " W/m²", "%d%% is absorbed: %s × %s." % (100 - v, g(E), g((100 - v) / 100)), 6)
    return nq("%s W/m² of sunlight fall on %s and %s W/m² are reflected. What is its albedo in per cent?" % (g(E), s, g(E * v // 100)), v, [100 - v, v / 10, E * v // 1000 if E * v // 1000 != v else v + 7], "%", "Albedo = reflected ÷ incoming = %s ÷ %s." % (g(E * v // 100), g(E)), 5)


def m_budget():
    R = _R[0]
    k = R.randrange(3)
    if k == 0:
        r = R.choice([28, 30, 31, 35]); return nq("Of 100 units of sunlight that reach the Earth, %d are reflected back to space. How many are absorbed by air, land and sea?" % r, 100 - r, [r, 100, 100 - r - 20], " units", "100 − %d." % r, 5)
    if k == 1:
        a, b = R.choice([(315, 420), (320, 416), (340, 425), (350, 420)]); return nq("The carbon dioxide in the air rose from %d ppm to %d ppm. By how many ppm did it rise?" % (a, b), b - a, [b + a, b, (b - a) * 10], " ppm", "%d − %d." % (b, a), 6)
    a, y = R.choice([2, 2.5, 3]), R.choice([10, 20, 30, 40]); return nq("Carbon dioxide rises by about %s ppm a year. How much does it rise in %d years at this rate?" % (g(a), y), a * y, [a + y, a * y * 10, y / a], " ppm", "%s × %d." % (g(a), y), 6)


BANK13 = [("What does it mean that the Earth is a system?", "its parts act on one another", ["it has only one part", "nothing on it changes", "it gets no energy from outside"], "A change in one sphere spreads to the others."),
          ("What is the main source of energy for winds, ocean currents and the water cycle?", "the Sun", ["the Moon", "the wind itself", "coal"], "The uneven heating of the Earth sets air and water in motion."),
          ("Why is it hotter near the Equator than near the poles?", "sunlight falls there more directly", ["the Equator is nearer to the Moon", "the poles have no air", "the Earth is hotter inside there"], "At the poles the same light is spread over a larger area."),
          ("Why does land become hot faster than the sea?", "water needs more heat for the same rise in temperature", ["the sea is always in shade", "sand has no mass", "land is nearer to the Sun"], "This difference drives sea breezes and the monsoon."),
          ("Why is a big city warmer at night than the villages around it?", "concrete and roads store heat by day", ["cities are nearer to the Sun", "there are more stars above it", "villages have no air"], "This is called the urban heat island."),
          ("What would cool a hot city?", "more trees and light-coloured roofs", ["more dark roads", "fewer lakes", "taller glass walls"], "Trees shade and give out water vapour; light roofs have a high albedo."),
          ("What do greenhouse gases do?", "they absorb heat that the Earth gives out", ["they block all sunlight", "they make a hole in the air", "they cool the ground"], "Without them the Earth would be about 33 °C colder. Too much of them warms it."),
          ("Which of these is a greenhouse gas?", "methane", ["nitrogen", "oxygen", "argon"], "Carbon dioxide, methane and water vapour are greenhouse gases."),
          ("What does the ozone layer do?", "it absorbs harmful ultraviolet rays", ["it keeps the rain away", "it gives us oxygen to breathe", "it makes the sky blue"], "It lies in the stratosphere."),
          ("Why do farmers grow dal crops between two cereal crops?", "their root bacteria add nitrogen compounds to the soil", ["dal plants need no water", "they make the soil dry", "they drive away the rain"], "Rhizobium lives in the root nodules."),
          ("Most of the air is nitrogen. Why can plants not simply use it?", "they need it as compounds such as nitrates", ["it is too heavy", "it is poisonous for them", "it is only high in the sky"], "Bacteria and lightning turn it into compounds."),
          ("Which part of the carbon cycle is slow and takes millions of years?", "dead organisms become coal and oil", ["a cow breathes out", "a leaf makes sugar", "a log burns"], "Burning them returns that carbon within a few decades."),
          ("How do forests bring rain?", "their leaves give out much water vapour", ["their roots pull clouds down", "they stop the wind", "their shade is wet"], "Cutting them changes the water cycle of the region."),
          ("Himalayan glaciers shrink. Who is affected?", "millions of people along the rivers they feed", ["only mountain climbers", "nobody, it is far away", "only the penguins"], "First there is more water, later less in the dry season."),
          ("What moves warm water from the Equator towards the poles?", "ocean currents", ["earthquakes", "rainbows", "the Moon's light"], "They share out the heat of the Earth."),
          ("Which action takes load off several spheres at once?", "using less and reusing water, paper and energy", ["burning plastic waste", "covering all soil with concrete", "leaving lights on"], "Small savings by many people add up."),
          ("What is a biogeochemical cycle?", "the movement of a substance between living things, air, water and rock", ["the life story of an animal", "a bicycle made of plants", "the change of the seasons"], "Matter is used again and again; energy flows through and is lost as heat."),
          ("What is the difference between energy and matter on the Earth?", "matter goes round, energy flows through", ["energy goes round, matter is lost", "both are lost every day", "both come from the Moon"], "New energy arrives daily from the Sun; the atoms remain.")]

A, B_, C, D, E = "Scientific Inquiry", "Motion, Force and Work", "Organization in the Living World", "Organization in the Living World", "Earth as a System"
FREE = "Free CBSE Class 9 Science worksheets for the NCERT book Exploration (2026-27), Chapter %d: %s. 100 questions with answers."


def UNITS9d():
    b = {k: once_maker(v) for k, v in (("1", BANK1), ("7", BANK7), ("11", BANK11), ("12", BANK12), ("13", BANK13))}
    si = pairs(SI, "What is the SI unit of %s?", "Which quantity is measured in %s?")
    der = pairs(DERIV, "What is the SI unit of %s?", "Which quantity has the unit %s?")
    pre = pairs(PREP, "What does the prefix %s stand for?", "Which prefix stands for %s?")
    mod = pairs(MODELS, "What does %s help us to understand?", "Which model shows %s?")
    step = pairs([(x, "“%s”" % y) for x, y in STEPS], "Which sentence is %s?", "What kind of sentence is this? %s")
    asex2 = pairs(VEG, "From which part do we usually grow new plants of %s?", "Which plant is usually grown from %s?")
    fl = pairs(FLOW, "What is the job of %s in a flower?", "Which part of the flower has the job of %s?")
    aft = pairs(AFTER, "What does this become after fertilisation: %s?", "What develops into %s after fertilisation?")
    hum = pairs(HUM, "What belongs to %s in human reproduction?", "Which part fits: %s?")
    kf = pairs(KFEAT, "Which description fits the kingdom %s?", "Which kingdom fits: %s?")
    pf = pairs(PFEAT, "Which description fits %s?", "Which plant group fits: %s?")
    af = pairs(AFEAT, "Which feature is typical of %s?", "Which animal phylum has %s?")
    sn = pairs(SCI, "What is the scientific name of the %s?", "What is the common name of %s?")
    who = pairs(WHO, "For what is %s known?", "Who is known for %s?")
    lk = pairs(LINK, "What does this show: %s?", "Which event shows that %s?")
    wi = pairs(WIND, "How does %s blow?", "Which wind blows %s?")
    ni = pairs(NIT, "What happens in %s?", "Which step of the nitrogen cycle is this: %s?")
    ca = pairs(CARB, "What does this do in the carbon cycle: %s?", None, CARB_W)
    wa = pairs(WAT, "What happens in %s?", "Which step of the water cycle is this: %s?")
    lev = odd_one(LEV, "Which of these is %s?", "Which of these is not %s?")
    pol = grp(dict(POLL, **{"pollinated mainly by birds": ["semal (red silk cotton tree)"]}), "How is this plant pollinated: %s?")
    vert = odd_one(VERT, "Which of these is %s?", "Which of these is not %s?")
    sph = grp(SPH, "To which sphere of the Earth does this belong: %s?")
    return [
        U(21, "entering-secondary-science", 1, A,
          "Nature of science: observations, questions, models, laws and theories; SI units and prefixes; estimation; fair tests and checking claims with evidence.",
          "Entering Secondary Science: Models, Units and Estimates", "models, units and estimates", FREE % (1, "scientific models, SI units and prefixes, estimation, fair tests and checking claims"),
          "Measure with units, estimate first, and ask for evidence.", "A model keeps what matters and leaves out the rest.",
          "<p>Science describes nature with <b>models</b>, measures with common <b>SI units</b> and tests ideas with <b>evidence</b>. A law states a regular pattern; a theory explains it and has passed many tests. Both can be improved.</p>"
          "<p>Before you calculate, <b>estimate</b>. A rough answer shows at once whether the exact one can be right.</p>",
          [("About how many breaths do you take in a day?", ["about 15 a minute", "24 × 60 = 1440 minutes", "15 × 1440 = 21,600"], "about 20,000"), ("Is a 5 kg mobile phone possible?", ["5 kg is a bag of rice", "a phone weighs about 200 g"], "no, the unit or the number is wrong")],
          ["Writing kgs or Kg instead of kg.", "Changing two things at once in a test.", "Believing a message because many people sent it."],
          [("What is the difference between a law and a theory?", "A law says what happens, often as a formula. A theory explains why. Both rest on evidence."), ("Why do we estimate if we have a calculator?", "Because a calculator does not notice a wrong key or a wrong unit; your estimate does.")],
          lambda: [("Units and prefixes", [(si, 12), (pre, 5), (der, 3)]), ("Changing units", [(c_conv, 16), (der, 4)]), ("Models, laws and theories", [(mod, 8), (step, 5), (b["1"], 7)]),
                   ("Estimates", [(c_fermi, 16), (b["1"], 4)]), ("Fair tests and claims", [(c_var, 9), (b["1"], 7), (c_conv, 4)])]),
        U(22, "simple-machines", 7, B_,
          "Work, kinetic and potential energy and power in simple machines; inclined plane, lever and pulley; mechanical advantage; work is not saved by a machine.",
          "Simple Machines and Mechanical Advantage", "simple machines", FREE % (7, "levers, pulleys and ramps, mechanical advantage, load and effort, and work in simple machines"),
          "Mechanical advantage = load ÷ effort.", "A machine saves force, never work.",
          "<p>A <b>simple machine</b> changes the size or the direction of a force. Its <b>mechanical advantage</b> is load ÷ effort. A lever balances when load × load arm = effort × effort arm. For a smooth ramp, MA = length ÷ height.</p>"
          "<p>What you win in force you lose in distance: the work put in is never smaller than the work you get out.</p>",
          [("A 300 N stone is 20 cm from the fulcrum, your hands 120 cm. Effort?", ["300 × 20 = E × 120", "E = 6000 ÷ 120"], "50 N"), ("A smooth ramp is 6 m long and 1.5 m high. MA?", ["length ÷ height", "6 ÷ 1.5"], "4")],
          ["Giving the mechanical advantage a unit.", "Thinking that a ramp saves work.", "Mixing up the load arm and the effort arm."],
          [("Can the mechanical advantage be less than 1?", "Yes. Tongs and brooms need more force than the load, but the far end moves further and faster."), ("Why does a fixed pulley help if its MA is 1?", "Because you can pull downwards and use the weight of your body.")],
          lambda: [("Which machine is it?", [(m_mach, 9), (lev, 11)]), ("Mechanical advantage", [(m_ma, 14), (b["7"], 6)]), ("Levers", [(m_lever, 14), (lev, 6)]),
                   ("Ramps", [(m_ramp, 16), (b["7"], 4)]), ("Work, energy and power", [(m_work, 14), (b["7"], 4), (m_ma, 2)])]),
        U(23, "reproduction-how-life-continues", 11, C,
          "Asexual reproduction (fission, budding, spores, fragmentation, regeneration, vegetative propagation); sexual reproduction in flowering plants and animals; pollination, fertilisation and development; variation.",
          "Reproduction: How Life Continues", "how life continues", FREE % (11, "asexual reproduction, vegetative propagation, flowers, pollination, fertilisation, seeds and reproduction in animals"),
          "One parent gives copies; two parents give variety.", "Pollination brings the pollen; fertilisation joins the gametes.",
          "<p>In <b>asexual</b> reproduction one parent makes young that are almost identical to it. In <b>sexual</b> reproduction two gametes join to form a <b>zygote</b>, and the young differ from both parents.</p>"
          "<p>In a flower, pollen moves from the anther to the stigma (pollination). A pollen tube brings the male gamete to the egg cell in the ovule (fertilisation). The ovule becomes the seed and the ovary the fruit.</p>",
          [("A bacterium divides every 20 minutes. How many after one hour?", ["3 divisions", "2 × 2 × 2"], "8"), ("Body cells of rice have 24 chromosomes. A gamete?", ["half the number"], "12")],
          ["Mixing up pollination and fertilisation.", "Saying that the ovary becomes the seed.", "Thinking that a seed needs soil or light to germinate."],
          [("Why is variation useful?", "When conditions change, some members of a varied species may survive; identical ones may all die."), ("Is this chapter also in Class 10?", "Yes. Class 10 goes further into the human system and reproductive health.")],
          lambda: [("One parent", [(m_asex, 10), (asex2, 8), (b["11"], 2)]), ("The flower", [(fl, 12), (aft, 6), (b["11"], 2)]), ("Pollination and seeds", [(pol, 9), (b["11"], 8), (m_double, 3)]),
                   ("Animals and people", [(hum, 9), (b["11"], 4), (m_double, 7)]), ("Mixed problems", [(m_double, 14), (asex2, 5), (b["11"], 1)])]),
        U(24, "patterns-in-life-diversity-and-classification", 12, D,
          "Biodiversity and the need for classification; hierarchy of groups; two-kingdom to five-kingdom systems and three domains; groups of plants and animals; scientific names; conservation.",
          "Patterns in Life: Diversity and Classification", "diversity and classification", FREE % (12, "the five kingdoms, plant groups, animal phyla, scientific names and biodiversity in India"),
          "Group by basic features, not by looks.", "Kingdom, phylum, class, order, family, genus, species.",
          "<p>Living things are put into groups by basic features: the kind of cell, one cell or many, the way they get food, the plan of the body. Whittaker’s <b>five kingdoms</b> are Monera, Protista, Fungi, Plantae and Animalia.</p>"
          "<p>From kingdom to species the groups become smaller and their members more alike. The <b>scientific name</b> has two words: genus and species, such as <i>Mangifera indica</i>.</p>",
          [("A cell has a nucleus, a wall of chitin, no chlorophyll. Kingdom?", ["true nucleus: not Monera", "chitin and no chlorophyll: not a plant"], "Fungi"), ("Prawn, scorpion and mosquito: which phylum?", ["jointed legs", "a hard outer skeleton"], "Arthropoda")],
          ["Calling a whale a fish or a bat a bird.", "Writing the species name with a capital letter.", "Putting blue-green algae with the plants: they are Monera."],
          [("Why is the five-kingdom system still taught when there are three domains?", "It uses features you can observe. The three domains rest on the study of RNA and separate two kinds of prokaryotes."), ("Are viruses alive?", "They stand at the edge: no cells, no life of their own outside a host. No kingdom includes them.")],
          lambda: [("Five kingdoms", [(grp(KING, "To which kingdom does this belong: %s?"), 13), (kf, 7)]), ("Plant groups", [(grp(PLANT, "To which plant group does this belong: %s?"), 12), (pf, 8)]),
                   ("Animal phyla", [(grp(ANIM, "To which animal phylum does this belong: %s?"), 11), (af, 9)]), ("Names and ranks", [(sn, 9), (m_rank, 8), (who, 3)]), ("Mixed problems", [(b["12"], 12), (vert, 6), (who, 2)])]),
        U(25, "earth-as-a-system", 13, E,
          "Earth's spheres and how they interact; solar heating, albedo, winds, monsoon and ocean currents; greenhouse effect and ozone; water, carbon, nitrogen and oxygen cycles; human impact.",
          "Earth as a System: Energy, Matter and Life", "Earth as a system", FREE % (13, "the five spheres, heating of the Earth, albedo, the monsoon, the water, carbon and nitrogen cycles and climate change"),
          "Matter goes round; energy flows through.", "Air, water, ice, rock and life act on one another.",
          "<p>The Earth has five linked <b>spheres</b>: atmosphere, hydrosphere, cryosphere, geosphere and biosphere. The Sun heats them unevenly, and this drives winds, ocean currents and the monsoon.</p>"
          "<p>Water, carbon, nitrogen and oxygen move in <b>cycles</b> between living things, air, water and rock. If one step is changed, for example by burning coal, all the spheres feel it.</p>",
          [("A dark roof reflects 15% of 800 W/m². How much does it absorb?", ["85% is absorbed", "800 × 0.85"], "680 W/m²"), ("Why does the sea breeze blow by day?", ["land heats up faster", "warm air rises over the land", "cool air comes in from the sea"], "from the sea to the land")],
          ["Confusing the ozone layer with the greenhouse effect.", "Thinking that plants use the nitrogen of the air directly.", "Believing that energy goes round like matter."],
          [("Is the greenhouse effect bad?", "The natural one keeps the Earth warm enough for life. The problem is the extra carbon dioxide and methane that make it stronger."), ("What is albedo?", "The share of sunlight that a surface reflects. Fresh snow has a high one, a tarred road a low one.")],
          lambda: [("The five spheres", [(sph, 14), (lk, 6)]), ("Heating the Earth", [(m_alb, 13), (b["13"], 4), (m_budget, 3)]), ("Winds and water", [(wi, 6), (wa, 9), (b["13"], 5)]),
                   ("Carbon and nitrogen", [(ni, 9), (ca, 4), (b["13"], 5), (m_budget, 2)]), ("Mixed problems", [(m_alb, 7), (b["13"], 5), (lk, 3), (m_budget, 5)])]),
    ]


# 2026-27 numbering: slug -> (sort, chapter of Exploration, title of the chapter)
EXP = {"entering-secondary-science": (1, 1), "the-fundamental-unit-of-life": (2, 2), "tissues": (3, 3), "motion": (4, 4), "is-matter-around-us-pure": (5, 5), "force-and-laws-of-motion": (6, 6), "work-and-energy": (7, 7), "simple-machines": (8, 7),
       "structure-of-the-atom": (9, 8), "atoms-and-molecules": (10, 9), "sound": (11, 10), "reproduction-how-life-continues": (12, 11), "patterns-in-life-diversity-and-classification": (13, 12), "earth-as-a-system": (14, 13),
       "matter-in-our-surroundings": (15, 0), "gravitation": (16, 0), "improvement-in-food-resources": (17, 0)}
CHN = {1: "Entering the World of Secondary Science", 2: "Cell: The Building Block of Life", 3: "Tissues in Action", 4: "Describing Motion Around Us", 5: "Exploring Mixtures and their Separation", 6: "How Forces Affect Motion", 7: "Work, Energy, and Simple Machines",
       8: "Journey Inside the Atom", 9: "Atomic Foundations of Matter", 10: "Sound Waves: Characteristics and Applications", 11: "Reproduction: How Life Continues", 12: "Patterns in Life: Diversity and Classification", 13: "Earth as a System: Energy, Matter, and Life"}
NEW = {"the-fundamental-unit-of-life": ("Cells: The Building Blocks of Life", "cells"), "tissues": ("Tissues in Plants and Animals", "tissues"), "motion": ("Describing Motion", "motion"), "is-matter-around-us-pure": ("Mixtures and their Separation", "mixtures"),
       "force-and-laws-of-motion": ("Forces and the Laws of Motion", "forces and motion"), "structure-of-the-atom": ("Inside the Atom", "inside the atom"), "atoms-and-molecules": ("Atoms, Molecules and Formulae", "atoms and molecules"), "sound": ("Sound Waves", "sound waves")}
URL9 = "https://ncert.nic.in/textbook.php"


def renumber(path):
    """rewrite sort, codes and titles of a Class 9 unit for the 2026-27 book"""
    import json, re
    d = json.load(open(path, encoding="utf-8"))
    if d["slug"] not in EXP:
        return
    sort, c = EXP[d["slug"]]
    if d["slug"] in NEW:
        d["title"], d["short_title"] = NEW[d["slug"]]
    h = {"simple-machines": "Simple Machines", "entering-secondary-science": "Models, Units and Estimates", "patterns-in-life-diversity-and-classification": "Diversity and Classification",
         "the-fundamental-unit-of-life": "Cells"}.get(d["slug"], d["title"].split(":")[0])
    d["sort"], d["standard_url"] = sort, URL9
    if c:
        d["standard_code"] = "Class 9, Exploration Chapter %d: %s" % (c, CHN[c])
        d["seo_title"] = "%s Class 9 Science Worksheet with Answers (Exploration Ch %d)" % (h, c)
        d["meta_desc"] = re.sub(r"NCERT Chapter \d+", "NCERT Exploration Chapter %d" % c, d["meta_desc"])
    else:
        d["standard_code"] = "Class 9 Science, earlier NCERT syllabus: %s" % h
        d["seo_title"] = "%s Class 9 Science Worksheet with Answers" % h
        d["domain"] = "More practice: earlier Class 9 chapters"
        d["meta_desc"] = re.sub(r" for NCERT Chapter \d+", "", d["meta_desc"])
    json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
