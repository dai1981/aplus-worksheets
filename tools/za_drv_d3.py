# -*- coding: utf-8 -*-
"""South African K53 learner's licence test practice, part 3: vehicle controls, licences and roadworthiness, alcohol and fatigue, lights, weather and crashes
(drv.py za vehicle-controls-and-safe-driving)."""
import drv
from sci_common import item
from us_dmv import near, cap
from au_drv_d3 import microsleep, microsleep2, skid, see_stop, belt, checks
from za_drv_d2 import yn


def U(*a, **k):
    return drv.U("za", *a, **k)


def ctx(f, opts):
    def g(R, lv):
        it = f(R, lv)
        if it:
            c = R.choice(opts)
            if c:
                it["q"] = c + " " + it["q"]
        return it
    g.__name__ = f.__name__
    return g


GEN = ["", "You are a learner driver.", "You are driving a light motor vehicle.", "You are driving a bakkie.", "You have two passengers in the car.",
       "You are driving your family's car.", "You are driving a hired car."]

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

# ================================================================ vehicle controls
CTRL = [("accelerator", "to make the engine go faster and the vehicle speed up"), ("brake pedal", "to slow down or stop the vehicle"),
        ("clutch pedal", "to disconnect the engine from the wheels so that you can change gear or stop without stalling"),
        ("gear lever", "to select the gear the vehicle needs"), ("parking brake (handbrake)", "to keep the vehicle still when it is parked or stopped"),
        ("steering wheel", "to control the direction of the vehicle"), ("indicator lever", "to show other road users that you plan to turn or change lanes"),
        ("hooter", "to warn other road users of danger"), ("rear-view mirror", "to see traffic behind you through the rear window"),
        ("side mirrors", "to see traffic behind and beside you"), ("windscreen wipers", "to clear rain from the windscreen"),
        ("hazard warning lights switch", "to make all indicators flash when your vehicle is a hazard, for example after a breakdown"),
        ("headlight switch and dipswitch", "to switch on the headlights and change between main and dipped beam"),
        ("speedometer", "to show how fast you are driving"), ("fuel gauge", "to show how much fuel is in the tank"),
        ("temperature gauge", "to show whether the engine is overheating")]
CTRL_QA = [
    ("Which pedal is on the far left in a car with a manual gearbox?", "The clutch", ["The brake", "The accelerator", "The parking brake"],
     "In a manual car the pedals from left to right are: clutch, brake, accelerator."),
    ("Which pedal is on the far right in a car?", "The accelerator", ["The brake", "The clutch", "The footrest"], "The accelerator is always on the right, operated with the right foot."),
    ("Which foot should you use for the brake pedal?", "Your right foot", ["Your left foot", "Either foot", "Both feet"], "Use your right foot for the brake and the accelerator, and your left foot for the clutch."),
    ("Which foot do you use for the clutch?", "Your left foot", ["Your right foot", "Either foot", "Both feet"], "The left foot works the clutch; the right foot moves between brake and accelerator."),
    ("How many pedals does a car with an automatic gearbox have?", "Two: the brake and the accelerator", ["Three: clutch, brake and accelerator", "One: the accelerator", "Four"],
     "Automatic cars have no clutch pedal."),
    ("Why do you press the clutch when you stop a manual car?", "So that the engine does not stall", ["To make the car stop faster", "To switch on the brake lights", "To save fuel"],
     "Pressing the clutch disconnects the engine from the wheels."),
    ("Which gear do you normally use to pull away from a stop?", "First gear", ["Third gear", "Fifth gear", "Reverse"], "First gear gives the most pulling power at low speed."),
    ("What should you do before you start the engine of a manual car?", "Check that the parking brake is on and the gear lever is in neutral",
     ["Press the accelerator hard", "Put the car in first gear", "Switch on the hazard lights"], "This stops the car from jumping forward when the engine starts."),
    ("A red oil pressure warning light comes on while you are driving. What should you do?", "Stop safely and switch off the engine",
     ["Keep driving to your destination", "Drive faster to reach a garage", "Ignore it if the engine sounds normal"], "Driving without oil pressure can quickly ruin the engine."),
    ("The temperature gauge shows the engine is overheating. What should you do?", "Stop safely, switch off and let the engine cool; do not open a hot radiator cap",
     ["Open the radiator cap at once", "Keep driving fast to cool it with air", "Pour cold water on the hot engine"], "Hot coolant under pressure can cause serious burns."),
    ("Why should you use a lower gear when driving down a long, steep hill?", "To let the engine help control your speed so the brakes do not overheat",
     ["To save fuel", "To make the car go faster", "Because the clutch needs rest"], "Riding the brakes downhill can make them fade."),
    ("When must you use your indicators?", "Before you turn, change lanes or pull away, in good time", ["Only when other cars are near", "Only on freeways", "Only after you have turned"],
     "Signal in good time so that others know what you plan to do."),
    ("What does the hazard warning lights switch do?", "It makes all the indicators flash together", ["It switches on the fog lights", "It sounds the hooter", "It switches on the interior light"],
     "Use hazard lights when your vehicle is a hazard to others, such as after a breakdown."),
    ("What is the dipswitch used for?", "To change the headlights between main beam and dipped beam", ["To dip the mirrors", "To lower the seat", "To clean the windscreen"],
     "Dip your lights when main beam could dazzle other road users."),
]
CTRL_TF = [
    "in a manual car the pedals from left to right are [clutch, brake, accelerator|brake, clutch, accelerator|accelerator, brake, clutch|clutch, accelerator, brake]",
    "you should press the brake with your [right foot|left foot|either foot|both feet]",
    "an automatic car has no [clutch pedal|brake pedal|accelerator|steering wheel]",
    "you normally pull away in [first gear|third gear|fifth gear|neutral]",
    "before starting the engine, the gear lever should be in [neutral|first gear|reverse|fourth gear]",
    "the parking brake keeps the vehicle still when it is [parked|overtaking|turning|accelerating]",
    "a red oil pressure light means you should [stop safely and switch off the engine|drive faster|ignore it|switch on the wipers]",
    "on a long steep downhill you should use a [lower gear|higher gear|neutral gear|reverse gear]",
    "the hooter is used to [warn other road users of danger|greet friends|hurry pedestrians|show anger]",
    "the dipswitch changes the headlights between [main and dipped beam|left and right|front and rear|on and hazard]",
    "you should never open the radiator cap when the engine is [hot|cold|switched off for hours|new]",
    "the side mirrors let you see traffic [behind and beside you|in front of you|on the next street|under the car]",
    "you use the indicator to show that you plan to [turn or change lanes|stop suddenly|hoot|reverse quickly]",
    "the clutch is worked with your [left foot|right foot|left hand|right hand]",
    "the accelerator is the pedal on the [far right|far left|middle|floor under the seat]",
    "in a manual car the middle pedal is the [brake|clutch|accelerator|footrest]",
    "the hazard warning lights make [all the indicators flash together|the headlights flash|the hooter sound|the brake lights stay on]",
    "the temperature gauge shows whether the [engine is overheating|tyres are flat|fuel is low|oil is old]",
    "the fuel gauge shows [how much fuel is in the tank|how fast you are driving|the engine temperature|the oil level]",
    "you should press the clutch just before the car stops so that the engine does not [stall|overheat|use fuel|make noise]",
    "to change to a higher gear you press the clutch, move the [gear lever|indicator|parking brake|dipswitch] and release the clutch",
    "before opening your door to get out you should check your [mirrors|fuel gauge|radio|speedometer]",
    "first gear gives the most [pulling power at low speed|speed on the freeway|fuel saving|comfort]",
    "the speedometer shows [how fast you are driving|how far you can drive|the engine speed|the time]",
]

TASK = [("stop the vehicle smoothly in a car with a manual gearbox", ["brake", "clutch"]),
        ("change to a higher gear", ["clutch", "gear lever", "accelerator"]),
        ("turn left at an intersection", ["indicator", "brake", "steering wheel"]),
        ("make the vehicle go faster", ["accelerator"]),
        ("warn a pedestrian who is about to step into your path", ["hooter"]),
        ("keep a parked vehicle from rolling", ["parking brake"]),
        ("show that you plan to change lanes", ["indicator"]),
        ("see traffic behind you before you slow down", ["mirrors"]),
        ("warn others that your vehicle has broken down", ["hazard lights"]),
        ("clear rain from the windscreen", ["wipers"]),
        ("pull away on a level road", ["clutch", "gear lever", "accelerator", "parking brake"]),
        ("avoid dazzling an oncoming driver at night", ["dipswitch"])]
ALLC = ["brake", "clutch", "accelerator", "gear lever", "indicator", "steering wheel", "hooter", "parking brake", "mirrors", "hazard lights", "wipers", "dipswitch"]


def _fmt(cs):
    cs = [x for x in ALLC if x in cs]
    if len(cs) == 1:
        return cap(cs[0])
    return cap(", ".join(cs[:-1]) + " and " + cs[-1])


def task(R, lv):
    t, cs = R.choice(TASK)
    a = _fmt(cs)
    w = set()
    for _ in range(40):
        k = len(cs) + R.choice([-1, 0, 0, 1])
        k = max(1, min(4, k))
        c = R.sample(ALLC, k)
        if set(c) != set(cs) and not (set(c) < set(cs) and len(cs) > 2 and R.random() < 0.5):
            w.add(_fmt(c))
        if len(w) >= 6:
            break
    w = sorted(w)
    R.shuffle(w)
    w = near(R, w, a)
    if len(w) < 3:
        return None
    c = R.choice(["", "You are driving a car with a manual gearbox. ", "You are a learner driving in town. ", "You are driving a bakkie on a rural road. ",
                  "You are driving in heavy traffic. ", "You are driving at night. "])
    return item("%sWhich controls do you use to %s?" % (c, t), a, w, "To %s you use: %s." % (t, a.lower()))


def ctrl(R, lv):
    nm, use = R.choice(CTRL)
    if R.random() < 0.5:
        w = near(R, [cap(x[1]) for x in CTRL if x[0] != nm], cap(use))
        return item("What is the %s used for?" % nm, cap(use), w, "The %s is used %s." % (nm, use))
    w = [cap("the " + x[0]) for x in CTRL if x[0] != nm]
    R.shuffle(w)
    return item("Which control do you use %s?" % use, cap("the " + nm), w[:3], "You use the %s %s." % (nm, use))


GEAR = [("pull away from a stop", "First gear"), ("drive down a long, steep mountain pass", "A low gear, such as second or third"),
        ("cruise on an open freeway at 120 km/h", "The highest gear"), ("reverse into a parking bay", "Reverse gear"),
        ("start the engine of a manual car", "Neutral, with the parking brake on"), ("climb a steep hill slowly behind a truck", "A low gear, such as first or second")]


def gear(R, lv):
    s, a = R.choice(GEAR)
    w = near(R, [x[1] for x in GEAR if x[1] != a] + ["Any gear; it makes no difference"], a)
    return item("Which gear should you use to %s?" % s, a, w, "Low gears give pulling power and engine braking; high gears are for steady, faster driving.")


WARNL = [("The red oil pressure light comes on.", "Stop safely and switch off the engine"),
         ("The red battery (charging) light stays on while driving.", "Have the charging system checked as soon as possible"),
         ("The temperature gauge moves into the red zone.", "Stop safely, switch off and let the engine cool"),
         ("The parking brake warning light stays on after you pull away.", "Release the parking brake fully"),
         ("The fuel gauge shows nearly empty.", "Fill up at the next safe opportunity"),
         ("The brake warning light comes on and the pedal feels soft.", "Stop safely and have the brakes checked before driving on")]


def warn_light(R, lv):
    s, a = R.choice(WARNL)
    c = R.choice(["", " You are on a freeway.", " You are in town.", " It is night."])
    w = near(R, [x[1] for x in WARNL if x[1] != a] + ["Ignore it until your next service", "Drive faster to get home"], a)
    return item("%s%s What should you do?" % (s, c), a, w, "Warning lights tell you about faults. Red lights usually mean stop as soon as it is safe.")


FOOT = [("press the clutch to change gear", "Your left foot"), ("brake to stop at a robot", "Your right foot"), ("press the accelerator to speed up", "Your right foot"),
        ("hold the clutch down while you wait in first gear", "Your left foot"), ("brake gently on a downhill", "Your right foot"),
        ("brake in a car with an automatic gearbox", "Your right foot")]


def foot(R, lv):
    s, a = R.choice(FOOT)
    c = R.choice(["", " You are a learner.", " It is raining.", " You are in town."])
    w = [x for x in ["Your left foot", "Your right foot", "Either foot", "Both feet"] if x != a]
    return item("You want to %s.%s Which foot should you use?" % (s, c), a, w,
                "Use your left foot only for the clutch. Your right foot moves between the brake and the accelerator, so you can never press both at once by mistake.")


SEQ = {"pull away": ["Check your mirrors and blind spot", "Signal your intention", "Press the clutch and select first gear",
                     "Release the parking brake", "Release the clutch slowly while pressing the accelerator gently"],
       "stop at the side of the road": ["Check your mirrors", "Signal left", "Brake gently", "Press the clutch just before the car stops",
                                        "Apply the parking brake and select neutral"],
       "change to a higher gear": ["Ease off the accelerator", "Press the clutch fully", "Move the gear lever to the next gear",
                                   "Release the clutch smoothly", "Press the accelerator again"]}


def sequence(R, lv):
    t = R.choice(list(SEQ))
    st = SEQ[t]
    i = R.randrange(len(st) - 1)
    a = st[i + 1]
    w = [x for x in st if x not in (a, st[i])]
    R.shuffle(w)
    c = R.choice(["", " You are driving a car with a manual gearbox.", " You are a learner on a quiet street."])
    return item("You want to %s.%s You have just done this: “%s”. What comes next?" % (t, c, st[i].lower()), a, w[:3],
                "To %s: %s." % (t, "; ".join(x.lower() for x in st)))


FUEL = [(40, "a quarter"), (48, "a quarter"), (60, "a quarter"), (40, "half"), (50, "half"), (60, "half"), (45, "a third"), (60, "a third")]


def fuel(R, lv):
    tank, frac = R.choice(FUEL)
    f = {"a quarter": 0.25, "half": 0.5, "a third": 1 / 3.0}[frac]
    use = R.choice([5, 6, 8, 10, 12])
    litres = tank * f
    if abs(litres - round(litres)) > 0.01:
        return None
    litres = int(round(litres))
    km = litres * 100.0 / use
    if abs(km - round(km)) > 0.01:
        return None
    km = int(round(km))
    w = sorted({x for x in (litres * use, km * 2, km // 2, km + 50, tank * 100 // use) if x != km and x > 0})
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item("The fuel gauge shows %s of a %d-litre tank. Your car uses about %d litres per 100 km. About how far can you drive before the tank is empty?" % (frac, tank, use),
                "About %d km" % km, ["About %d km" % x for x in w[:3]],
                "%s of %d litres = %d litres. %d ÷ %d × 100 = %d km. Fill up well before the tank is empty." % (cap(frac), tank, litres, litres, use, km))


MIRROR = [("before you slow down", True), ("before you change lanes", True), ("before you pull away", True), ("before you open your door to get out", True),
          ("while you are stopped with the parking brake on and the engine off in a garage", False), ("before you turn at an intersection", True),
          ("before you overtake", True)]


def mirror(R, lv):
    s, ok = R.choice(MIRROR)
    c = R.choice(["", " You are driving in town.", " You are on a freeway.", " You are a learner."])
    a, w = yn(ok, "Yes, always check your mirrors", "No, there is no need", ("Only at night", "Only if you hear a hooter"))
    return item("Should you check your mirrors %s?%s" % (s, c), a, w,
                "Check your mirrors before you change speed or direction, and before you open a door. Check your blind spot too.")


# ================================================================ learner's licence and roadworthy vehicles
LIC_QA = [
    ("What is the minimum age for a learner's licence for a light motor vehicle?", "17", ["16", "18", "21"],
     "You may apply for a learner's licence for a light motor vehicle from 17. A driving licence for a light motor vehicle (Code B) needs you to be 18."),
    ("What is the minimum age for a driving licence for a light motor vehicle (Code B)?", "18", ["17", "16", "21"], "You must be at least 18 to get a Code B driving licence."),
    ("For how long is a learner's licence valid?", "24 months", ["6 months", "12 months", "5 years"], "A learner's licence is valid for 24 months. Pass your driving test before it expires."),
    ("Who must sit next to you when you drive on a learner's licence?", "A person who holds a driving licence for that kind of vehicle",
     ["Any adult passenger", "Another learner driver", "Nobody, if you drive slowly"], "A learner must be accompanied by someone with a valid driving licence for the vehicle, seated beside them."),
    ("What must you carry with you when you drive?", "Your learner's or driving licence", ["Your birth certificate", "Your school report", "Your bank card"],
     "You must carry your licence and show it to a traffic officer when asked."),
    ("What test must you pass at the testing centre before the learner's test?", "An eye test", ["A blood test", "A hearing test", "A fitness test"],
     "Your eyesight is tested before you write the learner's licence test."),
    ("How often must a driving licence card be renewed?", "Every five years", ["Every year", "Every ten years", "Never"], "Driving licence cards must be renewed every five years."),
    ("How often must the licence disc of a vehicle be renewed?", "Every year", ["Every five years", "Every two years", "Only when the vehicle is sold"],
     "The vehicle licence must be renewed every year, and the disc must be displayed on the windscreen."),
    ("When is a roadworthy certificate needed?", "When a used vehicle changes ownership and is registered to the new owner",
     ["Every time you fill up with petrol", "Only for new vehicles", "Only for motorcycles"], "A roadworthy certificate shows that the vehicle is safe to use on public roads."),
    ("What is the minimum tread depth for the tyres of a light motor vehicle?", "1 mm", ["0.5 mm", "3 mm", "5 mm"], "Tyres must have a tread depth of at least 1 mm."),
    ("From how far away must a vehicle's hooter be heard?", "90 metres", ["9 metres", "900 metres", "30 metres"], "A hooter must be audible from at least 90 metres."),
    ("Which learner's licence code is for a light motor vehicle?", "Code 2", ["Code 1", "Code 3", "Code 8"],
     "Learner's licence codes: 1 for motorcycles, 2 for light motor vehicles and 3 for heavy vehicles. The driving licence for a light motor vehicle is Code B, often called Code 8."),
    ("What must happen before you use a vehicle on a public road?", "It must be registered, licensed and roadworthy", ["It must be less than five years old",
     "It must have a full tank", "It must have been washed"], "Only registered, licensed and roadworthy vehicles may be used on public roads."),
    ("Which lights must work on a car?", "Headlights, rear lights, brake lights, indicators and number plate light", ["Only the headlights",
     "Only the brake lights", "Only the indicators"], "All required lights must work so that you can see and be seen."),
]
LIC_TF = [
    "the minimum age for a learner's licence for a light motor vehicle is [17|16|18|21]",
    "the minimum age for a Code B driving licence is [18|17|16|21]",
    "a learner's licence is valid for [24 months|6 months|12 months|5 years]",
    "a learner must be accompanied by someone who holds a [driving licence for that kind of vehicle|learner's licence|passport|school leaving certificate]",
    "the person accompanying a learner must sit [beside the learner|in the back seat|in another car|on the roof]",
    "a driving licence card must be renewed every [five years|year|ten years|six months]",
    "a vehicle licence disc must be renewed every [year|five years|two years|ten years]",
    "the minimum tyre tread depth for a light motor vehicle is [1 mm|0.5 mm|3 mm|5 mm]",
    "a hooter must be audible from at least [90 metres|9 metres|900 metres|30 metres]",
    "you must carry your [licence|birth certificate|passport photo|school report] when you drive",
    "a roadworthy certificate is needed when a used vehicle [changes ownership|is washed|is filled with fuel|is parked]",
    "the learner's licence code for a light motor vehicle is [Code 2|Code 1|Code 3|Code 10]",
    "before the learner's licence test you must pass an [eye test|blood test|swimming test|hearing test]",
    "a vehicle used on a public road must be registered, licensed and [roadworthy|new|washed|painted white]",
    "the vehicle licence disc must be displayed on the [windscreen|boot|rear bumper|roof]",
    "a tyre must not have a cut longer than [25 mm|250 mm|2.5 mm|75 mm] or 10% of its width",
    "Code 8 is the old name for the [Code B|Code A|Code C1|Code EC] driving licence",
    "a Code B driving licence is for [light motor vehicles|heavy trucks|buses|motorcycles]",
    "a learner's licence for a light motor vehicle lets you drive only when you are [accompanied by a licensed driver|alone at night|on freeways only|carrying passengers]",
    "the person beside a learner must hold a valid [driving licence for that kind of vehicle|learner's licence|passport|firearm licence]",
    "brake lights must work so that drivers behind you know when you are [slowing down|turning on the radio|parking|refuelling]",
    "number plates must be fitted to the [front and rear of the vehicle|roof only|left door|windscreen]",
]

ACC = [("your father, who has had a Code B driving licence for 20 years", True), ("your friend, who has a learner's licence too", False),
       ("your aunt, who has a valid Code B driving licence", True), ("your cousin, who has only a motorcycle licence", False),
       ("your neighbour, whose driving licence card has expired", False), ("a driving instructor with a valid Code B licence", True),
       ("your 16-year-old brother", False), ("your mother, who has a valid Code B licence but sits in the back seat", False)]


def accompany(R, lv):
    who, ok = R.choice(ACC)
    a, w = yn(ok, "Yes", "No", ("Only at night", "Only on freeways"))
    c = R.choice(["", " You plan to drive to the shops.", " It is a Sunday afternoon.", " You want to practise on a quiet road."])
    return item("You have a learner's licence for a light motor vehicle.%s May you drive a car on a public road with %s?" % (c, who), a, w,
                "A learner must be accompanied by a person with a valid driving licence for that kind of vehicle, sitting beside the learner.")


def lic_expiry(R, lv):
    m = R.randrange(12)
    y = R.choice([2026, 2027])
    a = "%s %d" % (MONTHS[m], y + 2)
    w = ["%s %d" % (MONTHS[m], y + 1), "%s %d" % (MONTHS[m], y + 5), "%s %d" % (MONTHS[(m + 6) % 12], y + (1 if m + 6 >= 12 else 0))]
    return item("You got your learner's licence in %s %d. Until about when is it valid?" % (MONTHS[m], y), a, w,
                "A learner's licence is valid for 24 months: %s %d + 2 years = %s." % (MONTHS[m], y, a))


def tread(R, lv):
    d = R.choice([0.4, 0.6, 0.8, 1.0, 1.2, 1.5, 2, 3, 4, 6])
    ok = d >= 1
    ds = ("%.1f" % d).rstrip("0").rstrip(".")
    a, w = yn(ok, "Yes, it meets the minimum", "No, it must be replaced", ("Yes, if you drive slowly", "Only in dry weather"))
    return item("The tread on one of your car's tyres is %s mm deep. Is the tyre legal?" % ds, a, w,
                "Tyres must have at least 1 mm of tread. Deeper tread grips better in the wet, so replace tyres before they reach the limit.")


ROADW = [("The licence disc on your windscreen expired three months ago.", "Renew the vehicle licence before you use the vehicle on the road"),
         ("One brake light does not work.", "Have it repaired before you drive"),
         ("A tyre has a deep cut in the side wall.", "Replace the tyre before driving"),
         ("You are buying a used car from a private seller.", "Get a roadworthy certificate so that the car can be registered to you"),
         ("Your windscreen wipers smear and leave streaks.", "Replace the wiper blades"),
         ("The hooter does not work.", "Have it repaired: it must be heard from 90 metres")]


def roadworthy(R, lv):
    s, a = R.choice(ROADW)
    c = R.choice(["", " You want to drive to work today.", " It is the rainy season."])
    w = near(R, [x[1] for x in ROADW if x[1] != a] + ["Carry on; it does not matter", "Drive only at night"], a)
    return item("%s%s What should you do?" % (s, c), a, w, "Vehicles on public roads must be registered, licensed and roadworthy.")


AGE = [("a learner's licence for a light motor vehicle", 17), ("a Code B driving licence", 18)]


def age(R, lv):
    what, need = R.choice(AGE)
    y = R.choice([15, 16, 17, 18, 19])
    extra = R.choice(["", " and a half", ", turning %d next month" % (y + 1)])
    ok = y >= need
    a, w = yn(ok, "Yes", "No, you are too young", ("Only with a parent's letter", "Only in your home province"))
    return item("You are %d%s. May you apply for %s?" % (y, extra, what), a, w,
                "The minimum age is 17 for a learner's licence for a light motor vehicle and 18 for a Code B driving licence.")


def card(R, lv):
    m = R.randrange(12)
    y = R.choice([2021, 2022, 2023, 2024, 2025, 2026])
    a = "%s %d" % (MONTHS[m], y + 5)
    w = ["%s %d" % (MONTHS[m], y + 1), "%s %d" % (MONTHS[m], y + 10), "%s %d" % (MONTHS[m], y + 2)]
    return item("Your driving licence card was issued in %s %d. When must it be renewed?" % (MONTHS[m], y), a, w,
                "Driving licence cards are valid for five years: %d + 5 = %d. Apply to renew it before it expires." % (y, y + 5))


def disc(R, lv):
    m = R.randrange(12)
    y = R.choice([2026, 2027])
    a = "The end of %s %d" % (MONTHS[m], y + 1)
    w = ["The end of %s %d" % (MONTHS[m], y + 5), "The end of %s %d" % (MONTHS[(m + 6) % 12], y), "The end of %s %d" % (MONTHS[m], y + 2)]
    return item("You renew your car's licence disc, which expired at the end of %s %d. Until when is the new disc valid?" % (MONTHS[m], y), a, w,
                "A vehicle licence is renewed every year, so the new disc is valid for twelve months, until the end of %s %d." % (MONTHS[m], y + 1))


def cut(R, lv):
    wid = R.choice([150, 175, 185, 195, 205, 215, 225, 250])
    c = R.choice([5, 10, 12, 15, 18, 20, 24, 28, 30, 35, 40])
    lim = min(25, wid * 0.1)
    if abs(c - lim) < 1:
        return None
    ok = c < lim
    a, w = yn(ok, "Yes, the cut is within the limit", "No, the tyre must not be used", ("Yes, if you inflate it more", "Only on short trips"))
    return item("A tyre %d mm wide has a cut %d mm long. May you use it?" % (wid, c), a, w,
                "A tyre must not have a cut longer than 25 mm or 10%% of the tyre's width, whichever is less. Here the limit is %s mm, so a %d mm cut is %s."
                % (("%.1f" % lim).rstrip("0").rstrip("."), c, "within it" if ok else "too long"))


def test_time(R, lv):
    m = R.randrange(12)
    y = R.choice([2026, 2027])
    exp_m, exp_y = m, y + 2
    gap = R.choice([-5, -3, -1, 1, 2, 4])
    tm = (exp_m + gap) % 12
    ty = exp_y + (exp_m + gap) // 12
    ok = gap < 0
    a, w = yn(ok, "Yes, the learner's licence will still be valid", "No, the learner's licence will have expired", ("Yes, expired licences are accepted for a month", "Only if you pay double"))
    return item("You got your learner's licence in %s %d. Your driving test is booked for %s %d. Will your learner's licence be valid for the test?" % (MONTHS[m], y, MONTHS[tm], ty), a, w,
                "A learner's licence is valid for 24 months, so it expires around %s %d." % (MONTHS[exp_m], exp_y))


# ================================================================ alcohol, drugs, fatigue and phones
ALC_QA = [
    ("What is the legal limit of alcohol in the blood for an ordinary driver?", "Less than 0.05 g per 100 ml of blood", ["Less than 0.5 g per 100 ml",
     "Less than 0.08 g per 100 ml", "There is no limit"], "The limit for most drivers is a concentration of less than 0.05 g per 100 ml of blood."),
    ("What is the legal limit of alcohol in the breath for an ordinary driver?", "Less than 0.24 mg per 1 000 ml of breath", ["Less than 2.4 mg per 1 000 ml",
     "Less than 0.05 mg per 100 ml", "Less than 1 mg per litre"], "The breath limit for most drivers is less than 0.24 mg per 1 000 ml."),
    ("What is the blood alcohol limit for professional drivers?", "Less than 0.02 g per 100 ml of blood", ["Less than 0.05 g per 100 ml",
     "Less than 0.2 g per 100 ml", "The same as for other drivers"], "Professional drivers (with a professional driving permit) have a lower limit: less than 0.02 g per 100 ml."),
    ("What is the only thing that removes alcohol from your body?", "Time", ["Strong coffee", "A cold shower", "Eating a big meal"],
     "Coffee, showers and food do not make you sober; only time does."),
    ("What does alcohol do to your driving?", "It slows your reactions and makes you take more risks", ["It makes you a more careful driver",
     "It improves your night vision", "It has no effect on small amounts"], "Even a little alcohol affects your judgement."),
    ("May you hold your cellphone while driving?", "No, only a hands-free device may be used", ["Yes, to read messages", "Yes, while stopped at a robot",
     "Yes, if you drive slowly"], "Holding a cellphone while driving is not allowed. Use a hands-free kit, or pull over safely."),
    ("What should you do if you feel sleepy while driving?", "Stop at a safe place and rest", ["Open the window and drive faster", "Turn up the radio", "Drink alcohol to stay awake"],
     "Only rest or sleep cures tiredness. Plan a break at least every two hours."),
    ("How often should you take a break on a long trip?", "At least every two hours", ["Every eight hours", "Only when you need fuel", "Never, to arrive sooner"],
     "Stop every two hours or about 200 km to rest and stretch."),
    ("You are taking medicine that may cause drowsiness. What should you do?", "Read the label or ask a pharmacist, and do not drive if it affects you",
     ["Drink coffee with it and drive", "Drive only at night", "Drive faster to get home before it works"], "Some medicines affect driving as much as alcohol."),
    ("Which drugs can affect your driving?", "Illegal drugs, and some prescription and over-the-counter medicines", ["Only illegal drugs", "Only alcohol", "None, if you feel fine"],
     "Many substances can slow reactions or cause drowsiness."),
    ("Is it safe to drive the morning after heavy drinking?", "Not necessarily; there may still be alcohol in your blood", ["Yes, always, after a night's sleep",
     "Yes, if you eat breakfast", "Yes, if you drink coffee"], "Your body removes alcohol slowly. You may still be over the limit the next morning."),
]
ALC_TF = [
    "the blood alcohol limit for an ordinary driver is less than [0.05 g|0.5 g|0.08 g|1 g] per 100 ml",
    "the breath alcohol limit for an ordinary driver is less than [0.24 mg|2.4 mg|0.5 mg|1 mg] per 1 000 ml",
    "the blood alcohol limit for professional drivers is less than [0.02 g|0.05 g|0.2 g|0.08 g] per 100 ml",
    "only [time|coffee|a cold shower|food] removes alcohol from your body",
    "while driving you may use a cellphone only [hands-free|in your hand|while stopped at a robot|to send short messages]",
    "on a long trip you should take a break at least every [two hours|eight hours|ten hours|day]",
    "when you feel sleepy you should [stop and rest|drive faster|open the window and carry on|drink alcohol]",
    "some medicines can affect your driving [as much as alcohol|only in the morning|only on freeways|never]",
    "alcohol makes your reactions [slower|faster|more accurate|no different]",
    "the breath alcohol limit for professional drivers is less than [0.10 mg|0.24 mg|1 mg|0.5 mg] per 1 000 ml",
    "coffee and a cold shower [do not make you sober|remove alcohol from your blood|halve your alcohol level|are as good as sleep]",
    "the morning after heavy drinking you may still be [over the limit|completely sober|immune to alcohol|safer than usual]",
    "a hands-free cellphone kit lets you talk without [holding the phone|watching the road|wearing a seatbelt|using your mirrors]",
    "a microsleep can last [a few seconds|a few minutes|an hour|a whole trip]",
    "at 100 km/h a 3-second microsleep means the car travels about [83 metres|8 metres|300 metres|30 metres] with no one in control",
    "a passenger may [read your messages for you|hold the steering wheel|press the brake|change your gears]",
    "medicines that may cause drowsiness should be checked with a [pharmacist|mechanic|traffic officer|passenger]",
    "you are most likely to feel sleepy when driving [in the early hours of the morning|just after a good night's sleep|on short trips|in the morning sun]",
    "tiredness can only be cured by [rest or sleep|loud music|cold air|driving faster]",
    "drinking and driving increases the risk of a [crash|clean driving record|lower fuel bill|faster trip]",
]

DRV_T = [("an ordinary driver", 0.05, 0.24), ("a bus driver with a professional driving permit", 0.02, 0.10), ("a minibus taxi driver with a professional driving permit", 0.02, 0.10),
         ("a learner driver", 0.05, 0.24)]


def bac(R, lv):
    who, lb, lbr = R.choice(DRV_T)
    if R.random() < 0.6:
        v = R.choice([0.01, 0.015, 0.018, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.055, 0.06, 0.07, 0.08, 0.1, 0.12])
        ok = v < lb
        txt = "%s g per 100 ml of blood" % ("%.3f" % v).rstrip("0").rstrip(".")
        lim = "less than %s g per 100 ml" % ("%.2f" % lb).rstrip("0").rstrip(".")
    else:
        v = R.choice([0.05, 0.08, 0.09, 0.1, 0.12, 0.15, 0.18, 0.2, 0.22, 0.24, 0.26, 0.3, 0.35, 0.4])
        ok = v < lbr
        txt = "%s mg per 1 000 ml of breath" % ("%.2f" % v).rstrip("0").rstrip(".")
        lim = "less than %s mg per 1 000 ml" % ("%.2f" % lbr).rstrip("0").rstrip(".")
    a, w = yn(ok, "Yes, it is under the legal limit", "No, it is over the legal limit", ("Yes, if you drive slowly", "It depends on your weight only"))
    return item("You are %s and a test shows %s. Is that under the legal limit?" % (who, txt), a, w,
                "The limit for %s is %s. Even below the limit, alcohol affects your driving: the safest choice is not to drink at all." % (who, lim))


PHONE = [("hold the phone to your ear for a quick call", False), ("use a hands-free kit to answer a call", True),
         ("read a message while stopped at a red robot", False), ("type a message while driving slowly in traffic", False),
         ("pull over and park safely, then make a call", True), ("ask a passenger to read a message for you", True),
         ("hold the phone to check a map while driving", False)]


def phone(R, lv):
    s, ok = R.choice(PHONE)
    c = R.choice(["", " You are on a freeway.", " You are in town.", " It is night."])
    a, w = yn(ok, "Yes", "No", ("Only at a red robot", "Only on quiet roads"))
    return item("You are driving.%s May you %s?" % (c, s), a, w, "You may not hold a cellphone while driving. A hands-free device is allowed, but it is safest to pull over.")


def breaks(R, lv):
    h0 = R.choice([5, 6, 7, 8, 9])
    m0 = R.choice([0, 15, 30, 45])
    n = R.choice([1, 2, 3])
    t = h0 * 60 + m0 + 120 * n
    a = "%02d:%02d" % (t // 60, t % 60)
    w = ["%02d:%02d" % ((t + d) // 60, (t + d) % 60) for d in (60, -60, 120) if t + d > h0 * 60 + m0]
    if len(w) < 3:
        return None
    return item("You start a long trip at %02d:%02d and take a break every two hours. When should your %s break be?" % (h0, m0, ["first", "second", "third"][n - 1]), a, w[:3],
                "Two hours × %d = %d hours after %02d:%02d is %s." % (n, 2 * n, h0, m0, a))


FAT = [("You keep yawning and your eyes feel heavy.", "Pull over somewhere safe and rest or sleep"),
       ("You have been driving for two hours without a break.", "Stop for a break before you go on"),
       ("You drifted onto the yellow line and cannot remember the last few kilometres.", "Pull over somewhere safe and rest or sleep"),
       ("You start a long trip after a full night's sleep.", "Plan breaks every two hours and share the driving if you can"),
       ("It is 02:00, you are tired and you have 60 km to go.", "Pull over somewhere safe and rest or sleep")]


def fatigue(R, lv):
    s, a = R.choice(FAT)
    w = near(R, [x[1] for x in FAT if x[1] != a] + ["Open the window and turn up the radio", "Drive faster to get there sooner"], a)
    c = R.choice(["", " You are on the N1.", " You are on a quiet rural road.", " Your passenger is asleep."])
    return item("%s%s What should you do?" % (s, c), a, w, "Tiredness is a major cause of crashes. Only rest or sleep helps.")


def drinks_time(R, lv):
    n = R.choice([2, 3, 4, 5, 6])
    h = R.choice([18, 19, 20, 21, 22, 23])
    t = (h + n) % 24
    a = "About %02d:00" % t
    w = list(dict.fromkeys("About %02d:00" % ((h + x) % 24) for x in (1, n + 2, n * 2, n + 4) if (h + x) % 24 != t))
    return item("You finish your last drink at %02d:00. You had %d standard drinks. If your body removes about one standard drink per hour, when will the alcohol be gone?" % (h, n), a, w[:3],
                "About one standard drink per hour: %d drinks ≈ %d hours after %02d:00, so about %02d:00. This is only a rough guide; the safe choice is not to drive at all after drinking." % (n, n, h, t))


def slow_react(R, lv):
    v = R.choice([36, 45, 54, 60, 72, 80, 90, 100, 108, 120])
    t1, t2 = R.choice([(1.0, 1.5), (1.0, 2.0), (0.75, 1.5), (1.0, 2.5), (0.5, 1.5), (0.75, 2.0)])
    mps = v / 3.6
    d1, d2 = mps * t1, mps * t2
    diff = int(round(d2 - d1))
    w = sorted({x for x in (int(round(d2)), int(round(d1)), diff * 2, diff + 10) if x != diff and x > 0})
    R.shuffle(w)
    if len(w) < 3:
        return None
    f = lambda x: ("%.2f" % x).rstrip("0").rstrip(".")
    return item("Alcohol slows your reaction time from %s to %s seconds. At %d km/h, how much farther do you travel before you even start to brake?" % (f(t1), f(t2), v),
                "About %d metres" % diff, ["About %d metres" % x for x in w[:3]],
                "%d km/h = %s m/s. %s × (%s − %s) ≈ %d metres more." % (v, f(mps), f(mps), f(t2), f(t1), diff))


MED = [("Your medicine label says it may cause drowsiness.", "Do not drive until you know it does not affect you"),
       ("You took a strong painkiller and feel dizzy.", "Do not drive; ask someone else to drive or wait"),
       ("A friend offers you a pill to stay awake on a long trip.", "Refuse it and stop to rest instead"),
       ("You are not sure whether your cold tablets affect driving.", "Ask a pharmacist before you drive"),
       ("You had a drink and also took allergy tablets.", "Do not drive: the two together can be even more dangerous")]


def medicine(R, lv):
    s, a = R.choice(MED)
    c = R.choice(["", " You need to drive to work.", " It is late at night."])
    w = near(R, [x[1] for x in MED if x[1] != a] + ["Drive slowly with the windows open", "Drink strong coffee and drive"], a)
    return item("%s%s What should you do?" % (s, c), a, w, "Many medicines and drugs affect driving. If in doubt, do not drive.")


# ================================================================ lights, weather and crashes
HAZ_QA = [
    ("When must you switch on your headlights?", "Between sunset and sunrise, and whenever you cannot see people and vehicles clearly at 150 metres",
     ["Only after 22:00", "Only on freeways", "Only when it is raining"], "Use headlights from sunset to sunrise and whenever visibility is poor."),
    ("When must you dip your headlights?", "When your main beam could dazzle other road users", ["Only in town", "Only when a traffic officer asks", "Never at night"],
     "Switch to dipped beam when meeting oncoming traffic or following another vehicle."),
    ("What should you do if you are dazzled by oncoming headlights?", "Slow down and look towards the left edge of the road", ["Switch on your main beam",
     "Close your eyes for a moment", "Speed up to pass quickly"], "Do not look straight into the lights; slow down until you can see again."),
    ("What should you do in thick mist?", "Slow down, use dipped headlights and keep a longer following distance", ["Use main beam to see further",
     "Follow the car in front closely", "Switch on hazard lights and drive at the limit"], "Main beam reflects off mist and makes it harder to see."),
    ("What should you do first after a crash in which someone is injured?", "Stop, make the scene safe and call for help", ["Drive to the nearest police station",
     "Move the injured person into your car", "Leave and report it the next week"], "You must stop, help the injured and call for emergency help."),
    ("Which number do you call for the police in South Africa?", "10111", ["10177", "1022", "0800"], "Dial 10111 for the police. From a cellphone you can also dial 112."),
    ("Which number do you call for an ambulance?", "10177", ["10111", "1022", "1077"], "Dial 10177 for an ambulance, or 112 from a cellphone."),
    ("If no police or traffic officer came to the scene, when must you report a crash?", "Within 24 hours", ["Within a week", "Within a month", "Only if someone died"],
     "Report the crash at a police station within 24 hours if it was not reported to an officer at the scene."),
    ("What information must you give after a crash, if asked?", "Your name and address, your licence and the vehicle's registration details", ["Your bank details",
     "Your employer's salary records", "Nothing at all"], "Drivers involved in a crash must give their details to anyone with reason to ask."),
    ("Who must wear a seatbelt?", "The driver and all passengers, where seatbelts are fitted", ["Only the driver", "Only front-seat passengers", "Only on freeways"],
     "Everyone must wear a seatbelt where one is fitted."),
    ("How must a child under 3 travel in a car?", "In a child restraint (car seat) that suits the child's size", ["On an adult's lap", "Sharing a seatbelt",
     "Loose on the back seat"], "Children under 3 must be in a suitable child restraint."),
    ("Your car starts to aquaplane on a flooded road. What should you do?", "Ease off the accelerator and hold the steering straight; do not brake hard",
     ["Brake as hard as you can", "Steer sharply", "Speed up"], "The tyres have lost contact with the road. Let the car slow down until the tyres grip again."),
    ("What should you do on a road covered with flowing water?", "Do not drive through it unless you are sure it is shallow and safe", ["Drive through quickly",
     "Follow other cars closely", "Drive through in neutral"], "A small depth of fast-flowing water can sweep a car away."),
]
HAZ_TF = [
    "you must use your headlights between [sunset and sunrise|midnight and 04:00|noon and sunset|sunrise and noon]",
    "you must also use headlights whenever you cannot see clearly at [150 metres|15 metres|1 500 metres|50 metres]",
    "you should dip your headlights when main beam could [dazzle other road users|light the road|help you see|save fuel]",
    "in thick mist you should use [dipped headlights|main beam|parking lights only|no lights]",
    "the police emergency number is [10111|10177|1022|0800]",
    "the ambulance emergency number is [10177|10111|1077|1022]",
    "from a cellphone you can dial [112|1010|10000|0000] for emergencies",
    "if no officer attended, a crash must be reported within [24 hours|a week|a month|a year]",
    "everyone in a car must wear a seatbelt [where one is fitted|only on freeways|only at night|only in front]",
    "a child under 3 must travel in [a child restraint|an adult's lap|a shared seatbelt|the boot]",
    "if your car aquaplanes you should [ease off the accelerator|brake hard|steer sharply|speed up]",
    "after a crash with injuries you must [stop and help|drive away|wait a week to report it|move all the cars at once]",
    "when dazzled by oncoming headlights you should look towards the [left edge of the road|oncoming lights|centre line|rear-view mirror]",
    "headlights must be on whenever visibility is less than [150 metres|1 500 metres|15 metres|50 centimetres], even in daytime",
    "main beam [reflects off mist and makes it harder to see|is best in thick mist|lets you see further in mist|is required in mist]",
    "you should not drive through [flowing water across the road|a dry road|a car wash|a parking area]",
    "in heavy rain you should [increase your following distance|follow closely|use cruise control|turn off your lights]",
    "do not move an injured person unless they are in [immediate danger|the shade|a car|a hurry]",
    "a child under 3 must not travel on [an adult's lap|a child restraint|a car seat|a booster seat fitted correctly]",
    "a seatbelt should be worn [snugly, not twisted|loosely behind your back|under your arm|only on long trips]",
    "you must exchange details after a crash even if [no one was hurt|it was your fault only|it was raining|you were late]",
    "after a breakdown, you should switch on your [hazard lights|main beam|interior light|fog lights]",
    "if your car skids, you should [ease off and steer smoothly|brake as hard as you can|steer sharply|accelerate]",
    "gravel and loose stones on a curve mean you should slow down [before the curve|in the curve|after the curve|only if it is wet]",
]


def lights_on(R, lv):
    sit, need = R.choice([("It is 19:30 in winter and the sun has set.", True), ("It is 12:00 on a clear day.", False),
                          ("It is 15:00, but heavy rain means you can see only 100 metres.", True), ("It is 06:00 and the sun has not risen.", True),
                          ("It is 10:00 and mist lets you see only 80 metres.", True), ("It is 16:00 on a sunny day with clear views.", False),
                          ("It is 17:00 and smoke from a veld fire cuts your view to 120 metres.", True)])
    a, w = yn(need, "Yes", "No, but you may use them", ("Only main beam", "Only parking lights"))
    return item("%s Must you have your headlights on?" % sit, a, w,
                "Headlights must be on between sunset and sunrise and whenever people and vehicles are not clearly visible at 150 metres.")


DIP = [("An oncoming car appears over the hill ahead.", True), ("You are following another car closely on a dark road.", True),
       ("You are alone on a dark country road with nothing ahead.", False), ("A cyclist is riding towards you on an unlit road.", True),
       ("You are on a well-lit city street.", True)]


def dip(R, lv):
    s, must = R.choice(DIP)
    a = "Use dipped beam" if must else "You may use main beam, ready to dip"
    w = [x for x in ["Use dipped beam", "You may use main beam, ready to dip", "Switch off all lights", "Use hazard lights"] if x != a]
    c = R.choice(["", " You are driving at 80 km/h.", " It is raining lightly."])
    return item("It is night.%s %s Which headlights should you use?" % (c, s), a, w, "Use main beam only when it will not dazzle anyone; dip for oncoming traffic, when following, and in lit areas.")


CRASH = ["Stop and switch on your hazard lights", "Make the scene safe and warn other traffic", "Check for injured people and call 10177 or 112",
         "Exchange details with the other driver", "Report the crash to the police within 24 hours if no officer attended"]


def crash_order(R, lv):
    i = R.randrange(len(CRASH) - 1)
    a = CRASH[i + 1]
    w = [x for x in CRASH if x not in (a, CRASH[i])] + ["Drive away before the police arrive"]
    R.shuffle(w)
    return item("After a crash, you have just done this: “%s”. What should you do next?" % CRASH[i].lower(), a, w[:3],
                "Order: stop, make the scene safe, help the injured and call for help, exchange details, then report the crash within 24 hours if no officer attended.")


def report_time(R, lv):
    d = R.randrange(7)
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    h = R.choice([7, 9, 13, 16, 18, 21, 23])
    a = "By %02d:00 on %s" % (h, days[(d + 1) % 7])
    w = ["By %02d:00 on %s" % (h, days[(d + 3) % 7]), "By %02d:00 on %s next week" % (h, days[d]), "By the end of the following month"]
    return item("You had a minor crash at %02d:00 on %s and no officer came. By when must you report it to the police?" % (h, days[d]), a, w,
                "A crash must be reported within 24 hours: %02d:00 on %s + 24 hours = %02d:00 on %s." % (h, days[d], h, days[(d + 1) % 7]))


NUM = [("the police", "10111"), ("an ambulance", "10177"), ("any emergency service from a cellphone", "112")]


def numbers(R, lv):
    who, a = R.choice(NUM)
    w = [x for x in ["10111", "10177", "112", "1022", "1077"] if x != a]
    R.shuffle(w)
    c = R.choice(["Someone is injured in a crash.", "You see a crash on the freeway.", "A car has overturned."])
    return item("%s Which number do you call for %s?" % (c, who), a, w[:3], "Police: 10111. Ambulance: 10177. From a cellphone: 112.")


def child_seat(R, lv):
    age, u = R.choice([(4, "months"), (9, "months"), (1, "year"), (18, "months"), (2, "years"), (30, "months"), (3, "years"), (5, "years"), (8, "years")])
    m = age if u.startswith("month") else age * 12
    if m < 36:
        a = "In a child restraint (car seat) that suits the child's size"
    else:
        a = "In a booster seat or child restraint until the adult seatbelt fits properly"
    w = [x for x in ["In a child restraint (car seat) that suits the child's size", "In a booster seat or child restraint until the adult seatbelt fits properly",
                     "On an adult's lap", "Sharing a seatbelt with an older child", "Loose on the back seat"] if x != a]
    R.shuffle(w)
    return item("How should a child aged %d %s travel in your car?" % (age, u), a, w[:3],
                "Children under 3 must be in a suitable child restraint. Older children are safest in a booster seat or child restraint until the adult belt fits across the shoulder and hips.")


WX = [("Heavy rain makes it hard to see the road markings.", "Slow down, switch on your headlights and increase your following distance"),
      ("Thick mist lets you see only 50 metres ahead.", "Slow down, use dipped headlights and be ready to stop"),
      ("Water is flowing across a low-water bridge in front of you.", "Do not drive in; wait or find another route"),
      ("Smoke from a veld fire is drifting across the road.", "Slow down, switch on your headlights and be ready to stop"),
      ("A kudu is standing beside the road at dusk.", "Slow down, cover the brake and be ready to stop"),
      ("Loose gravel covers a sharp curve ahead.", "Slow down before the curve and avoid sudden braking"),
      ("A strong crosswind is blowing on an open road.", "Slow down and hold the steering wheel firmly")]


def weather(R, lv):
    s, a = R.choice(WX)
    c = R.choice(["", " You are on a rural road.", " It is night.", " You are on a freeway."])
    w = near(R, [x[1] for x in WX if x[1] != a] + ["Keep your speed and switch on main beam", "Follow the car in front closely"], a)
    return item("%s%s What should you do?" % (s, c), a, w, "In bad conditions, slow down, make yourself visible and leave more room.")


def visibility(R, lv):
    d = R.choice([40, 60, 80, 100, 120, 140, 160, 200, 300, 500])
    why = R.choice(["rain", "mist", "smoke from a veld fire", "dust from a gravel road"])
    t = R.choice(["10:00", "13:30", "15:00"])
    ok = d < 150
    a, w = yn(ok, "Yes, switch on your headlights", "No, but you may switch them on", ("Only your hazard lights", "Only main beam"))
    return item("It is %s and %s means you can see people and vehicles clearly only up to %d metres. Must your headlights be on?" % (t, why, d), a, w,
                "Headlights must be on whenever people and vehicles are not clearly visible at 150 metres, even in daytime. %d metres is %s 150." % (d, "less than" if ok else "more than"))


DETAILS = [("The other driver asks for your name and address.", True), ("The other driver asks to see your bank card.", False),
           ("A traffic officer asks to see your driving licence.", True), ("A bystander asks for your cellphone PIN.", False),
           ("The owner of a damaged wall asks for your vehicle's registration number.", True), ("The other driver demands cash on the spot.", False)]


def details(R, lv):
    s, ok = R.choice(DETAILS)
    c = R.choice(["", " No one was hurt.", " The crash happened in a parking area at a shopping centre."])
    a, w = yn(ok, "Yes, you must give it", "No, you do not have to", ("Only if you caused the crash", "Only after a week"))
    return item("You were in a crash.%s %s Must you give it?" % (c, s), a, w,
                "After a crash you must give your name and address, your licence details and the vehicle's details to anyone with reason to ask, and to a traffic officer. You do not have to hand over money or private information.")


UNITS = [
    U("vehicle-controls", 1, "Vehicle Controls: Pedals, Gears, Switches and Warning Lights", "Vehicle Controls",
      "K53 learner's licence test practice on vehicle controls: clutch, brake and accelerator, gear lever and parking brake, indicators, hooter, mirrors, lights and warning lights, with answers.",
      "Clutch, brake, accelerator: left to right", "Pedals and which foot to use, gears, parking brake, indicators, hooter, mirrors, dipswitch, hazard lights and warning lights.",
      "Vehicle controls and what they are used for",
      ["In a manual car the pedals are <b>clutch, brake, accelerator</b> from left to right. Use your <b>left foot</b> for the clutch and your <b>right foot</b> for the brake and accelerator.",
       "Start the engine in <b>neutral</b> with the <b>parking brake</b> on. Pull away in <b>first gear</b>; use a <b>lower gear</b> on steep hills.",
       "Signal with the <b>indicator</b> in good time. Use the <b>hooter</b> only to warn of danger. A red <b>oil</b> or <b>temperature</b> warning means stop safely."],
      [("Which controls do you use to change to a higher gear?", ["Press the clutch", "Move the gear lever", "Release the clutch while using the accelerator"], "Clutch, gear lever and accelerator")],
      ["Using the left foot for the brake.", "Starting the engine in gear.", "Riding the brakes down a long hill."],
      [("How many vehicle controls questions are on the learner's test?", "Usually 8, and you need 6 correct. The questions ask which controls you use to do something, such as stop, change gear or turn."),
       ("Do I need to know an automatic car?", "The test is about the controls of the vehicle class. An automatic car has no clutch pedal, and you brake with your right foot.")],
      dict(qa=CTRL_QA, tf=CTRL_TF, topic="vehicle controls"),
      [(30, ctx(task, GEN)), (24, ctx(ctrl, GEN)), (14, ctx(gear, GEN)), (16, ctx(warn_light, GEN)), (16, ctx(foot, GEN)), (24, ctx(sequence, GEN)), (20, ctx(fuel, GEN)), (14, mirror)]),
    U("learners-licence-and-roadworthy-vehicles", 2, "Learner's Licence, Driving Licence and Roadworthy Vehicles", "Licences and Roadworthy Vehicles",
      "K53 learner's licence test practice on learner's licence ages and codes, the 24-month validity, accompanying drivers, licence discs, roadworthy certificates, tyres and hooters, with answers.",
      "Learners must be accompanied by a licensed driver", "Learner's licence at 17, Code B at 18, valid 24 months, accompanying drivers, licence discs, roadworthy certificates, 1 mm tread and hooters.",
      "Learner's and driving licences and roadworthy vehicles",
      ["You can get a learner's licence for a light motor vehicle at <b>17</b> and a <b>Code B</b> driving licence at <b>18</b>. A learner's licence is valid for <b>24 months</b>.",
       "A learner must be accompanied by someone with a <b>driving licence for that vehicle</b>, sitting <b>beside</b> them. Always carry your licence.",
       "Vehicles must be <b>registered, licensed and roadworthy</b>. Renew the licence disc <b>every year</b>. Tyres need at least <b>1 mm</b> of tread."],
      [("You got your learner's licence in March 2026. Until when is it valid?", ["Valid for 24 months", "March 2026 + 2 years"], "Until about March 2028")],
      ["Driving alone on a learner's licence.", "Letting another learner sit with you as your supervisor.", "Driving with an expired licence disc."],
      [("What is the difference between Code B and Code 8?", "They are the same: Code 8 is the old name for the licence for light motor vehicles, which is now Code B."),
       ("What do I need to bring to the learner's test?", "Usually your ID, photos, proof of address and the fee. Check with your driving licence testing centre, because requirements can change.")],
      dict(qa=LIC_QA, tf=LIC_TF, topic="licences and roadworthy vehicles"),
      [(26, accompany), (16, lic_expiry), (14, ctx(tread, GEN)), (16, ctx(roadworthy, GEN)), (10, ctx(checks, GEN)), (18, age), (18, card), (18, disc), (30, cut), (20, test_time)]),
    U("alcohol-drugs-fatigue-and-cellphones", 3, "Alcohol, Drugs, Fatigue and Cellphones", "Alcohol, Fatigue and Cellphones",
      "K53 learner's licence test practice on the alcohol limits of 0.05 g and 0.02 g per 100 ml, breath limits, drugs and medicines, fatigue and microsleeps, and cellphones, with answers.",
      "Never drink and drive", "Limits of 0.05 g and 0.02 g per 100 ml of blood, 0.24 mg and 0.10 mg of breath, medicines, breaks every two hours, microsleeps and hands-free phones.",
      "Alcohol, drugs, fatigue and cellphones",
      ["The limit is less than <b>0.05 g</b> of alcohol per 100 ml of blood (<b>0.24 mg</b> per 1 000 ml of breath). Professional drivers: <b>0.02 g</b> and <b>0.10 mg</b>.",
       "Only <b>time</b> removes alcohol. Some <b>medicines</b> affect driving as much as alcohol.",
       "Take a break at least every <b>two hours</b>. Never hold a <b>cellphone</b> while driving; use a hands-free device or pull over."],
      [("A professional driver's breath test shows 0.15 mg per 1 000 ml. Is that under the limit?", ["Professional limit: less than 0.10 mg", "0.15 is more than 0.10"], "No, it is over the limit")],
      ["Thinking coffee or a cold shower sobers you up.", "Reading a message while stopped at a robot.", "Driving on when you keep yawning."],
      [("Is there a lower limit for new drivers?", "No. The lower limit applies to professional drivers. For all drivers, the safest choice is not to drink at all before driving."),
       ("May I use my phone as a GPS?", "Yes, if it is in a fixed holder and you do not hold it while driving. Set the route before you start.")],
      dict(qa=ALC_QA, tf=ALC_TF, topic="alcohol, fatigue and cellphones"),
      [(30, bac), (20, phone), (14, breaks), (12, ctx(fatigue, GEN)), (10, microsleep), (14, microsleep2), (24, drinks_time), (24, slow_react), (14, ctx(medicine, GEN))]),
    U("lights-weather-and-collisions", 4, "Lights, Bad Weather, Seatbelts and Collisions", "Lights, Weather and Collisions",
      "K53 learner's licence test practice on headlights between sunset and sunrise and the 150-metre rule, dipping, mist and rain, skids, seatbelts and child restraints, and what to do after a crash, with answers.",
      "Lights on from sunset to sunrise", "Headlights and the 150-metre rule, dipped and main beam, mist, rain, floods, skids, seatbelts, child restraints, crash duties and 10111 and 10177.",
      "Lights, bad weather, seatbelts and collisions",
      ["Headlights must be on between <b>sunset and sunrise</b> and whenever you cannot see clearly at <b>150 metres</b>. Dip when main beam could <b>dazzle</b> others.",
       "In rain or mist, <b>slow down</b> and increase your following distance. If you aquaplane, <b>ease off</b>; do not brake hard.",
       "After a crash: stop, make the scene safe, help the injured, call <b>10111</b> (police) or <b>10177</b> (ambulance), exchange details and report within <b>24 hours</b>."],
      [("You crashed at 18:00 on Friday and no officer came. By when must you report it?", ["Report within 24 hours", "18:00 Friday + 24 hours"], "By 18:00 on Saturday")],
      ["Using main beam in mist.", "Driving through flowing water.", "Leaving the scene of a crash without giving your details."],
      [("Which emergency numbers should I know?", "10111 for the police and 10177 for an ambulance. From a cellphone you can also dial 112."),
       ("Must passengers in the back wear seatbelts?", "Yes. Everyone in the vehicle must wear a seatbelt where one is fitted, and young children must use a suitable child restraint.")],
      dict(qa=HAZ_QA, tf=HAZ_TF, topic="lights, weather and collisions"),
      [(18, lights_on), (14, dip), (14, ctx(crash_order, GEN)), (16, report_time), (10, ctx(numbers, GEN)), (14, ctx(child_seat, GEN)), (12, weather), (10, ctx(skid, GEN)), (16, see_stop), (8, ctx(belt, GEN)), (24, visibility), (14, ctx(details, GEN))]),
]
