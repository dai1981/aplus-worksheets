# -*- coding: utf-8 -*-
"""New Zealand learner licence theory test practice, part 3: licences, alcohol and distraction, hazards, seatbelts and crashes (drv.py nz safe-driving)."""
import drv
from sci_common import item
from us_dmv import near, cap
from au_drv_d3 import microsleep, microsleep2, skid, dip, dip2, tread, see_stop, first_aid, belt, checks, details_not, yn


def U(*a, **k):
    return drv.U("nz", *a, **k)


# ================================================================ licences and demerit points
LIC_QA = [
    ("What is the minimum age to get a car learner licence in New Zealand?", "16", ["15", "17", "18"],
     "You can apply for a learner licence from age 16, after passing an eyesight check and the theory test."),
    ("How many questions are on the learner licence theory test, and how many must you get right?", "35 questions; you need 32 correct",
     ["50 questions; you need 40 correct", "20 questions; you need 15 correct", "35 questions; you need 25 correct"],
     "The theory test has 35 multiple-choice questions from the Road Code. You must answer at least 32 correctly."),
    ("Who must sit beside you when you drive on a learner licence?", "A supervisor who has held a full licence for at least 2 years",
     ["Any friend aged 16 or over", "Anyone with a restricted licence", "Nobody, if you drive in daylight"],
     "A learner must always be supervised by someone who has held a full licence for at least 2 years, sitting in the front passenger seat."),
    ("Where must the L plate be displayed when you drive on a learner licence?", "On the back of the car, where it can be seen clearly",
     ["Only on the dashboard", "Only on the front windscreen", "Nowhere, if your supervisor is with you"],
     "An L plate must be clearly shown on the back of the vehicle whenever a learner is driving."),
    ("From 25 January 2027, how long must a driver under 25 hold a learner licence before sitting the restricted test?", "12 months, or 6 months with an approved course or logged practice",
     ["3 months", "2 years", "No minimum time"],
     "Under the new rules, drivers under 25 must hold their learner licence for 12 months, which can be cut to 6 months by completing an approved course or logging supervised driving."),
    ("From 25 January 2027, how long must a driver aged 25 or over hold a learner licence before the restricted test?", "6 months",
     ["12 months", "2 years", "1 month"], "Drivers aged 25 and over stay on a 6-month minimum learner period."),
    ("On a restricted licence, during which hours may you drive on your own?", "From 5 am to 10 pm",
     ["Any time of day or night", "From 7 am to 7 pm", "From 6 am to midnight"],
     "Between 10 pm and 5 am a restricted driver must have a supervisor sitting in the front passenger seat."),
    ("Who may you carry as a passenger on a restricted licence without a supervisor?", "Only your spouse or partner, or people you care for such as your children",
     ["Any friends, as long as they have seatbelts", "Up to three passengers aged under 20", "Anyone over 18"],
     "Without a supervisor, a restricted driver may only carry a spouse or partner, or people they care for (such as their children). Other passengers need a supervisor present."),
    ("From 25 January 2027, how long is the restricted period for a driver under 25?", "12 months, extended by 6 months each time you get demerit points",
     ["18 months, with no extensions", "3 months", "5 years"],
     "Drivers under 25 must hold a restricted licence for 12 months (25 and over: 6 months). Every time you get demerit points, 6 months are added."),
    ("From 25 January 2027, what must you do to move from a restricted licence to a full licence?", "Finish the restricted period without new demerit extensions and apply; there is no second driving test",
     ["Pass a second practical driving test", "Pass the theory test again", "Nothing; the licence becomes full by itself after a month"],
     "The full licence test is removed. When the restricted period is over, you apply for your full licence."),
    ("What happens if you get 100 or more demerit points within two years?", "Your licence is suspended for 3 months",
     ["You get a written warning only", "You must resit the theory test", "Nothing, unless you crash"],
     "Reaching 100 demerit points in two years leads to a 3-month suspension."),
    ("What is the alcohol limit for drivers under 20?", "Zero", ["Under 50 mg per 100 mL of blood", "Under 80 mg per 100 mL of blood", "There is no limit"],
     "Drivers under 20 must not have any alcohol in their system. From 2027 the zero limit is being extended to all learner and restricted drivers."),
    ("Must you carry your driver licence when you drive?", "Yes, at all times", ["Only on long trips", "No, police can look it up", "Only at night"],
     "You must carry your licence whenever you drive and show it to police if asked."),
    ("What must you have before you drive a car on a public road?", "A licence for that kind of vehicle, and the car must have a current warrant of fitness and registration",
     ["Only a car with fuel", "Only insurance", "Only a supervisor's permission"],
     "Drive only with the right licence, in a car with a current warrant (or certificate) of fitness and current registration (licence label)."),
    ("How often must a car driver licence be renewed?", "Every 10 years", ["Every year", "Every 3 years", "Never"],
     "Learner, restricted and full car licences must be renewed every 10 years (more often when you are older)."),
]
LIC_TF = [
    "the minimum age for a car learner licence is [16|15|17|18]",
    "the learner licence theory test has [35|20|45|50] questions",
    "to pass the theory test you must answer at least [32|25|30|35] questions correctly",
    "a learner driver's supervisor must have held a full licence for at least [2 years|6 months|10 years|1 month]",
    "a learner's supervisor must sit in the [front passenger seat|back seat|driver's seat|boot]",
    "an L plate must be shown on the [back of the car|roof|bonnet only|inside of the glovebox]",
    "a restricted driver may drive alone between [5 am and 10 pm|10 pm and 5 am|midnight and 6 am|9 am and 3 pm]",
    "between 10 pm and 5 am a restricted driver needs [a supervisor in the front passenger seat|a passenger of any age|hazard lights on|an L plate]",
    "from 25 January 2027, any demerit points on a restricted licence add [6 months|1 week|5 years|nothing] to the restricted period",
    "from 25 January 2027, drivers get a full licence [without a second driving test|after a second driving test|only after age 25|after a new theory test]",
    "a licence is suspended for 3 months if the driver gets [100|20|50|500] demerit points within two years",
    "drivers under 20 must have an alcohol level of [zero|under 50 mg per 100 mL of blood|under 80 mg per 100 mL|any amount]",
    "you must carry your driver licence [whenever you drive|only on motorways|only at night|only when towing]",
    "a car driven on the road must have a current [warrant of fitness and registration|parking permit|toll pass|ferry ticket]",
    "car driver licences must be renewed every [10 years|year|2 years|50 years]",
]

STAGE = [("a learner licence", "L"), ("a restricted licence", "R"), ("a full licence", "F")]
SIT = [("drive alone at 3 pm", {"L": False, "R": True, "F": True}),
       ("drive alone at 11 pm", {"L": False, "R": False, "F": True}),
       ("drive at 11 pm with your supervisor (full licence for 5 years) beside you", {"L": True, "R": True, "F": True}),
       ("drive two school friends home at 4 pm with no supervisor", {"L": False, "R": False, "F": True}),
       ("drive your own child to day care at 8 am with no supervisor", {"L": False, "R": True, "F": True}),
       ("drive with your partner in the car at 7 pm and no supervisor", {"L": False, "R": True, "F": True}),
       ("drive with your older brother, who got his full licence 6 months ago, as your supervisor", {"L": False, "R": True, "F": True}),
       ("drive alone at 5:30 am to an early shift", {"L": False, "R": True, "F": True})]


def lic_rule(R, lv):
    s, d = R.choice(SIT)
    nm, k = R.choice(STAGE)
    ok = d[k]
    a, w = yn(R, ok, "Yes", "No", ["Only if you drive under 50 km/h", "Only on quiet roads"])
    why = {"L": "A learner must always have a supervisor (full licence for at least 2 years) in the front passenger seat.",
           "R": "A restricted driver may drive alone from 5 am to 10 pm, and may carry only a spouse or partner or people they care for, unless a supervisor is present.",
           "F": "A full licence has no time or passenger conditions."}[k]
    return item("You hold %s. May you %s?" % (nm, s), a, w, why)


def periods(R, lv):
    age = R.choice([16, 17, 18, 19, 21, 23, 24, 25, 28, 34, 45])
    young = age < 25
    stage = R.choice(["learner", "restricted"])
    a = ("12 months" if young else "6 months")
    if stage == "learner" and young:
        a = "12 months (or 6 months with an approved course or logged practice)"
    opts = ["12 months (or 6 months with an approved course or logged practice)", "12 months", "6 months", "18 months", "3 months", "2 years"]
    w = [x for x in opts if x != a and not (a.startswith("12 months") and x.startswith("12 months"))]
    R.shuffle(w)
    return item("From 25 January 2027, you are %d and have just got your %s licence. What is the minimum time you must hold it (without any demerit extensions)?" % (age, stage), a, w[:3],
                "From 25 January 2027: under 25 – 12 months on a learner licence (6 with an approved course or logged practice) and 12 months on a restricted licence; "
                "25 and over – 6 months for each.")


def extend(R, lv):
    young = R.random() < 0.6
    base = 12 if young else 6
    n_ = R.choice([0, 1, 2, 3])
    a = base + 6 * n_
    w = sorted({x for x in (base, base + 6 * (n_ + 1), base + 12 * n_ if n_ else base + 3, base + 6 * (n_ + 2), 36, 48, 9) if x != a})
    R.shuffle(w)
    times = {0: "never", 1: "once", 2: "on two separate occasions", 3: "on three separate occasions"}[n_]
    return item("From 25 January 2027, you get your restricted licence at age %d. You receive demerit points %s. How long must you hold the restricted licence in total?" % (19 if young else 27, times),
                "%d months" % a, ["%d months" % x for x in w[:3]],
                "The restricted period is %d months (%s) plus 6 months each time you get demerit points: %d + 6 × %d = %d months." % (base, "under 25" if young else "25 and over", base, n_, a))


OFF = [("driving at 15 km/h over the limit", 20), ("using a hand-held mobile phone while driving", 20), ("driving at 30 km/h over the limit", 35),
       ("failing to give way", 35), ("not stopping at a stop sign", 35), ("driving at 5 km/h over the limit", 10)]


def points(R, lv):
    have = R.choice([20, 35, 50, 60, 70, 75, 80, 85, 90])
    off, p = R.choice(OFF)
    tot = have + p
    if R.random() < 0.5:
        a = "%d points" % tot
        w = ["%d points" % x for x in sorted({have, p, tot + 10, tot - 5}) if x != tot][:3]
        return item("You already have %d demerit points from the last two years. You get %d more for %s. How many points do you now have?" % (have, p, off), a, w,
                    "%d + %d = %d demerit points." % (have, p, tot))
    susp = tot >= 100
    a = "Yes, you have reached 100 points" if susp else "No, you are still under 100 points"
    w = [x for x in ["Yes, you have reached 100 points", "No, you are still under 100 points", "Only if you also crashed", "Only if you are under 20"] if x != a]
    return item("You have %d demerit points from the last two years and get %d more for %s. Will your licence be suspended for 3 months?" % (have, p, off), a, w,
                "%d + %d = %d. A 3-month suspension applies at 100 or more points within two years." % (have, p, tot))


WHO = ["your mum", "your dad", "your aunt", "your uncle", "your older sister", "your older brother", "a family friend", "your grandmother", "your neighbour", "your driving instructor"]


def supervisor(R, lv):
    who = R.choice(WHO)
    if R.random() < 0.5:
        m = R.choice([3, 6, 9, 11, 13, 18, 20, 23, 25, 30, 36, 60, 120])
        held = "%d months" % m if m < 24 else "%d years" % (m // 12)
        ok = m >= 24
    else:
        lic = R.choice(["a restricted licence", "a learner licence"])
        held, ok, m = "%s for %d years" % (lic, R.choice([1, 2, 3])), False, 0
        a, w = yn(R, False, "Yes", "No", ["Only on quiet roads", "Only in daylight"])
        return item("You hold a learner licence. %s has held %s. Can %s be your supervisor?" % (cap(who), held, who.replace("your ", "they ") if False else "this person"), a, w,
                    "A supervisor must hold a full licence, and must have held it for at least 2 years.")
    a, w = yn(R, ok, "Yes", "No", ["Only on quiet roads", "Only in daylight"])
    return item("You hold a learner licence. %s has held a full licence for %s. Can this person be your supervisor?" % (cap(who), held), a, w,
                "A supervisor must have held a full licence for at least 2 years; %s is %s." % (held, "enough" if ok else "not enough"))


def apply_age(R, lv):
    y = R.choice([14, 15, 15, 16, 16, 17])
    mo = R.choice([0, 1, 3, 6, 8, 11])
    ok = y >= 16
    age = "%d years%s" % (y, "" if mo == 0 else " and %d month%s" % (mo, "" if mo == 1 else "s"))
    a, w = yn(R, ok, "Yes", "No", ["Only with a parent's letter", "Only if you pass a driving test first"])
    return item("You are %s old. Can you apply for a car learner licence?" % age, a, w,
                "The minimum age for a car learner licence is 16. %s" % ("You are old enough." if ok else "You must wait until your 16th birthday."))


def clock(R, lv):
    h = R.choice(list(range(0, 24)))
    mi = R.choice([0, 10, 15, 30, 45, 50])
    t = h * 60 + mi
    ok = 300 <= t < 1320
    def f(x):
        hh, mm = divmod(x, 60)
        return "%d:%02d %s" % ((hh - 1) % 12 + 1, mm, "am" if hh < 12 else "pm")
    pas = R.choice(["on your own", "with only your partner in the car", "with your own children in the car"])
    a, w = yn(R, ok, "Yes", "No", ["Only on the open road", "Only with hazard lights on"])
    return item("You hold a restricted licence and have no supervisor. It is %s. May you drive %s?" % (f(t), pas), a, w,
                "Without a supervisor, a restricted driver may drive only between 5 am and 10 pm (carrying only a partner or people they care for). %s is %s that time." % (f(t), "within" if ok else "outside"))


SPEEDING = [(5, 10), (8, 10), (10, 10), (11, 20), (14, 20), (18, 20), (20, 20), (21, 35), (25, 35), (30, 35)]


def speed_points(R, lv):
    over, p = R.choice(SPEEDING)
    lim = R.choice([30, 50, 60, 80, 100])
    sp = lim + over
    w = sorted({x for x in (10, 20, 35, 50, 0, 100) if x != p})
    R.shuffle(w)
    return item("You are caught driving at %d km/h in a %d km/h zone. How many demerit points do you get for exceeding the limit by %d km/h?" % (sp, lim, over),
                "%d points" % p, ["%d points" % x for x in w[:3]],
                "Speeding demerit points: up to 10 km/h over – 10 points; 11 to 20 km/h over – 20 points; 21 to 30 km/h over – 35 points. You were %d km/h over." % over)


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def earliest(R, lv):
    age = R.choice([16, 17, 18, 19, 20, 22, 24, 26, 30, 40])
    m = R.randrange(12)
    y = R.choice([2027, 2028])
    per = 12 if age < 25 else 6
    k = m + per
    a = "%s %d" % (MONTHS[k % 12], y + k // 12)
    w = []
    for d in (6, 18, 3, 24, -6 if per == 12 else 12):
        kk = m + d
        x = "%s %d" % (MONTHS[kk % 12], y + kk // 12)
        if x != a and x not in w and d > 0:
            w.append(x)
    R.shuffle(w)
    return item("Under the rules from 25 January 2027, you get your learner licence in %s %d at age %d. You do not do an approved course or log extra practice. When is the earliest you can sit the restricted test?" % (MONTHS[m], y, age),
                a, w[:3], "%s: the learner period is %d months, so the earliest is %d months after %s %d." % ("Under 25" if age < 25 else "25 and over", per, per, MONTHS[m], y))


# ================================================================ alcohol, drugs, fatigue and phones
ALC_QA = [
    ("What is the breath alcohol limit for a full licence driver aged 20 or over?", "250 micrograms of alcohol per litre of breath",
     ["Zero", "400 micrograms per litre of breath", "800 micrograms per litre of breath"],
     "For drivers 20 and over the limit is 250 mcg per litre of breath, or 50 mg per 100 mL of blood. Under 20 it is zero."),
    ("What is the blood alcohol limit for a full licence driver aged 20 or over?", "50 milligrams of alcohol per 100 millilitres of blood",
     ["Zero", "80 milligrams per 100 millilitres", "150 milligrams per 100 millilitres"],
     "The adult limit is 50 mg per 100 mL of blood, which matches 250 mcg per litre of breath."),
    ("What is the only thing that removes alcohol from your body?", "Time", ["Coffee", "A cold shower", "Eating a big meal"],
     "Your liver removes about one standard drink an hour. Nothing speeds it up."),
    ("How much pure alcohol is in one New Zealand standard drink?", "10 grams", ["1 gram", "50 grams", "100 grams"],
     "A standard drink contains 10 grams of pure alcohol. The number of standard drinks is shown on the label."),
    ("What does alcohol do to a driver?", "It slows reactions, affects judgement and makes risk-taking more likely",
     ["It sharpens reactions", "It improves night vision", "It has no effect below the limit"],
     "Even small amounts of alcohol affect your driving, especially for new drivers."),
    ("Police signal you to stop at a checkpoint for a breath test. What must you do?", "Stop and take the test",
     ["Drive past if you have not been drinking", "Turn around before you reach it", "Refuse unless you have crashed"],
     "Police can stop any driver for a breath test at any time. Refusing is an offence."),
    ("What should you do before taking a new medicine and driving?", "Read the label and ask a pharmacist or doctor whether it is safe to drive",
     ["Drive as usual; medicines never affect driving", "Take double the dose to get it over with", "Drink coffee with it"],
     "Some medicines cause drowsiness or slow reactions. Check before you drive."),
    ("What are early signs of fatigue?", "Yawning, sore eyes, drifting in your lane and not remembering the last few kilometres",
     ["Feeling hungry", "Wanting to listen to music", "Having cold hands"],
     "When you notice these signs, stop somewhere safe and rest."),
    ("How often should you take a break on a long drive?", "At least every two hours", ["Every six hours", "Only when you need fuel", "Only at night"],
     "Take a break of at least 15 minutes every two hours, and share the driving if you can."),
    ("What is the only real cure for fatigue?", "Sleep", ["Loud music", "An open window", "An energy drink"],
     "Caffeine and fresh air help only for a short time. Only sleep removes tiredness."),
    ("May you hold a mobile phone to make a call while driving?", "No; you must not hold or use a hand-held phone while driving", ["Yes, for short calls", "Yes, if you drive slowly", "Yes, on the open road"],
     "Using a hand-held mobile phone while driving is illegal and earns a fine and 20 demerit points."),
    ("When may you make a phone call while driving?", "Only hands-free, with the phone secured in a mount, touching it rarely and briefly", ["Any time, if you hold it on speaker", "Only when stopped at traffic lights", "Never with any phone"],
     "You may use a phone hands-free (for example through Bluetooth) if it is secured in the car and you touch it only rarely and briefly. No texting, browsing or video."),
    ("You are stopped in a traffic queue. May you read a text message on your hand-held phone?", "No; the phone rules still apply in traffic queues", ["Yes, because the car is not moving", "Yes, if the engine is idling", "Yes, at red lights only"],
     "You are still driving when you are stopped in traffic or at lights. Pull over and park safely to use your phone."),
    ("What should you do if you feel tired while driving at night?", "Pull over somewhere safe and rest or sleep", ["Drive faster to get home sooner", "Open the window and keep going", "Turn up the radio"],
     "A short sleep (about 20 minutes) can help. Do not keep driving tired."),
]
ALC_TF = [
    "drivers aged 20 and over must have a breath alcohol level under [250 micrograms per litre|500 micrograms per litre|50 micrograms per litre|1000 micrograms per litre]",
    "drivers aged 20 and over must have a blood alcohol level under [50 mg per 100 mL|80 mg per 100 mL|20 mg per 100 mL|150 mg per 100 mL]",
    "drivers under 20 must have [no alcohol at all|less than half a drink|up to one drink|any amount if they eat]",
    "a New Zealand standard drink contains [10 grams|1 gram|25 grams|100 grams] of pure alcohol",
    "your body removes about [one standard drink an hour|one standard drink a minute|four standard drinks an hour|one standard drink a day]",
    "the only thing that removes alcohol from your body is [time|coffee|a cold shower|exercise]",
    "police may stop any driver for a breath test [at any time|only after a crash|only at night|only on motorways]",
    "refusing a breath test when police ask is [an offence|allowed|only a warning|allowed for learners]",
    "fatigue can be as dangerous as driving [after drinking alcohol|with your seatbelt on|at the speed limit|in daylight]",
    "you should take a break at least every [two hours|six hours|ten hours|day] on a long drive",
    "the only real cure for fatigue is [sleep|coffee|loud music|an open window]",
    "using a hand-held mobile phone while driving earns a fine and [20 demerit points|no demerit points|100 demerit points|a warning only]",
    "you may use a phone while driving only if it is [hands-free and secured in a mount|held in your hand|on your lap|on the passenger seat]",
    "you are still driving, for the phone rules, when you are [stopped in a traffic queue|parked out of traffic with the engine off|at home|in a shop]",
    "some medicines can [make you drowsy and slow your reactions|make you a safer driver|cure tiredness|improve your eyesight]",
]


def bac3(R, lv):
    age = R.choice([16, 17, 18, 19, 20, 21, 24, 30, 42, 55, 67])
    blood = R.random() < 0.4
    if blood:
        v = R.choice([0, 10, 20, 30, 40, 49, 50, 60, 80, 120])
        ok = v == 0 if age < 20 else v < 50
        what = "%d milligrams of alcohol per 100 millilitres of blood" % v
        rule = "under 50 mg per 100 mL of blood"
    else:
        v = R.choice(list(range(0, 700, 30)) + [240, 245, 250, 255])
        ok = v == 0 if age < 20 else v < 250
        what = "%d micrograms of alcohol per litre of breath" % v
        rule = "under 250 mcg per litre of breath"
    a = "Yes, it is under the limit" if ok else "No, it is over the limit"
    w = [x for x in ["Yes, it is under the limit", "No, it is over the limit", "Yes, if you drive slowly", "Only if you drink water first"] if x != a]
    return item("You are %d. A test shows %s. May you legally drive?" % (age, what), a, w,
                ("Drivers under 20 must have zero alcohol." if age < 20 else "Drivers aged 20 and over must be %s." % rule))


def glance(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80, 90, 100])
    s = R.choice([1, 2, 3, 4, 5])
    act = R.choice(["read a text", "look at a notification", "pick up a dropped phone", "change a song on your phone", "look at a map on your lap"])
    mps = v / 3.6
    d = int(round(mps * s))
    w = sorted({x for x in (int(round(mps)), d * 2, d + 30, max(3, d - 10), v * s) if x != d})
    R.shuffle(w)
    return item("You take your eyes off the road for %d second%s to %s while driving at %d km/h. About how far do you travel without looking?" % (s, "" if s == 1 else "s", act, v),
                "About %d metres" % d, ["About %d metres" % x for x in w[:3]],
                "%d km/h ÷ 3.6 ≈ %.1f m/s; × %d s ≈ %d metres driven blind." % (v, mps, s, d))


def breaks(R, lv):
    h = R.choice([5, 6, 7, 8, 9, 10, 11, 13, 14, 15])
    mi = R.choice([0, 15, 30, 45])
    trip = R.choice([3, 4, 5, 6, 7, 8])
    t = h * 60 + mi + 120
    def f(x):
        hh, mm = divmod(x % 1440, 60)
        return "%d:%02d %s" % ((hh - 1) % 12 + 1, mm, "am" if hh < 12 else "pm")
    a = "By about %s" % f(t)
    w = ["By about %s" % f(t + d) for d in (60, 120, 240)]
    return item("You set off at %s on a %d-hour drive. Following the advice to rest every two hours, by about when should you take your first break?" % (f(h * 60 + mi), trip),
                a, w, "Take a break of at least 15 minutes every two hours: %s + 2 hours = %s." % (f(h * 60 + mi), f(t)))


DRINK = [("a 330 mL bottle of beer (5% alcohol)", 330, 5.0), ("a 330 mL can of beer (4% alcohol)", 330, 4.0), ("a 440 mL can of beer (5% alcohol)", 440, 5.0),
         ("a 150 mL glass of wine (13% alcohol)", 150, 13.0), ("a 100 mL glass of wine (13% alcohol)", 100, 13.0), ("a 30 mL shot of spirits (40% alcohol)", 30, 40.0),
         ("a 250 mL can of ready-to-drink spirits (7% alcohol)", 250, 7.0), ("a 750 mL bottle of wine (13% alcohol)", 750, 13.0), ("a 500 mL bottle of cider (5% alcohol)", 500, 5.0)]


def std_drinks(R, lv):
    d, ml, pc = R.choice(DRINK)
    n_ = R.choice([1, 1, 2, 3])
    sd = ml / 1000.0 * pc * 0.789 * n_
    a = "About %.1f standard drinks" % sd
    w = []
    for f in (0.5, 2.0, 1.6, 1.5, 0.7):
        x = "About %.1f standard drinks" % (sd * f)
        if x != a and x not in w and sd * f > 0.2:
            w.append(x)
    R.shuffle(w)
    if len(w) < 3:
        return None
    what = (d if n_ == 1 else "%d of %s" % (n_, d.replace("a ", "", 1)))
    return item("About how many standard drinks are in %s?" % what, a, w[:3],
                "Standard drinks = litres × %% alcohol × 0.789 (the density of alcohol): %.3f × %s × 0.789%s ≈ %.1f." %
                (ml / 1000.0, ("%.1f" % pc).rstrip("0").rstrip("."), " × %d" % n_ if n_ > 1 else "", sd))


def drinks(R, lv):
    n_ = R.choice([1, 2, 3, 4, 5, 6])
    st = R.choice([18, 19, 20, 21, 22, 23])
    gone = st + n_
    w = sorted({x for x in (st + 1, gone + 2, st + n_ * 2, gone - 1) if x != gone and x > st})
    R.shuffle(w)
    if len(w) < 3:
        return None

    def tt(h):
        h %= 24
        return "%d %s" % ((h - 1) % 12 + 1, "am" if h < 12 else "pm")
    return item("You finish drinking %d standard drink%s at %s. Using the rule of thumb that the body removes about one standard drink an hour, about when would the alcohol be gone?"
                % (n_, "" if n_ == 1 else "s", tt(st)), "Around %s, at the earliest" % tt(gone), ["Around %s, at the earliest" % tt(x) for x in w[:3]],
                "About one hour per standard drink: %s + %d hour%s = %s. This is only a rough guide; for some people it takes longer."
                % (tt(st), n_, "" if n_ == 1 else "s", tt(gone)))


AGEB = [(17, "learner"), (19, "restricted"), (19, "full"), (22, "full"), (35, "full"), (45, "full"), (18, "full")]


def bac(R, lv):
    age, lic = R.choice(AGEB)
    v = R.choice([0, 50, 100, 150, 200, 249, 250, 300, 400, 600])
    zero = age < 20
    ok = v == 0 if zero else v < 250
    a = "Yes, it is under the limit" if ok else "No, it is over the limit"
    w = [x for x in ["Yes, it is under the limit", "No, it is over the limit", "Yes, if you drive slowly", "Only if you drink water first"] if x != a]
    why = ("Drivers under 20 must have zero alcohol." if zero else "Drivers aged 20 and over must be under 250 micrograms per litre of breath.") + \
          " A reading of %d micrograms per litre is %s." % (v, "legal" if ok else "over the limit")
    return item("You are %d and hold a %s licence. A breath test shows %d micrograms of alcohol per litre of breath. May you legally drive?" % (age, lic, v), a, w, why)


FAT = [("You keep yawning and your eyes feel heavy.", "Pull over somewhere safe and rest or sleep"),
       ("You have been driving for two hours.", "Stop for a break of at least 15 minutes"),
       ("You drifted onto the edge line and cannot remember the last few kilometres.", "Pull over somewhere safe and rest or sleep"),
       ("You start a long trip after a full night's sleep.", "Plan breaks every two hours and share the driving if you can"),
       ("It is 2 am and you are tired, with 50 km to go.", "Pull over somewhere safe and rest or sleep"),
       ("A passenger has a full licence and is well rested.", "Share the driving and swap at your next break")]


def fatigue(R, lv):
    s, a = R.choice(FAT)
    w = near(R, [x[1] for x in FAT if x[1] != a] + ["Turn up the radio and open the window", "Drink an energy drink and keep going", "Drive faster to get there sooner"], a)
    where = R.choice(["", " You are on the Desert Road.", " You are on a long motorway trip.", " You are driving home from a late shift."])
    return item("%s%s What should you do?" % (s, where), a, w, "Opening a window, loud music or caffeine do not cure fatigue. Only rest and sleep do.")


PHONE = [("make a hands-free call through Bluetooth, with the phone secured in a mount", True),
         ("use the map on a phone secured in a mount, touching it only briefly", True),
         ("read a text message while waiting at a red light", False),
         ("hold the phone to answer a call while driving", False),
         ("use the phone after parking legally with the engine off", True),
         ("type a new address into the map app while driving", False),
         ("scroll through social media while stopped in a traffic queue", False),
         ("have a passenger send a text for you", True),
         ("watch a video on the phone while stuck in a traffic jam", False),
         ("rest the phone on your lap to read a map", False)]


def phone(R, lv):
    act, ok = R.choice(PHONE)
    nm = R.choice(["a learner licence (with your supervisor)", "a restricted licence", "a full licence"])
    a, w = yn(R, ok, "Yes", "No", ["Only if the car is moving slowly", "Only on a quiet road"])
    return item("You hold %s. May you %s?" % (nm, act), a, w,
                "You must not use a hand-held phone while driving, even when stopped in traffic. You may use it hands-free if it is secured in the car and you touch it only rarely and briefly. No texting, browsing or video.")


DRUG = [("You took a cold medicine whose label says it may cause drowsiness.", "Do not drive until you know it does not affect you"),
        ("A friend offers you a lift after using cannabis at a party.", "Do not get in; find another way home"),
        ("Police signal you to stop for a breath test.", "Stop as directed and take the test"),
        ("You are 19 and had one small beer an hour ago.", "Do not drive; drivers under 20 must have zero alcohol"),
        ("You had three drinks at dinner and are 30 with a full licence.", "Do not drive; take a taxi, a bus or get a sober driver"),
        ("You feel fine the morning after a big night of drinking.", "Remember you may still be over the limit; wait or use other transport"),
        ("Your doctor gives you a new strong painkiller.", "Ask the doctor or pharmacist whether you can drive safely"),
        ("Your group is going to a party and someone must drive home.", "Choose a sober driver who will not drink at all")]


def drug(R, lv):
    s, a = R.choice(DRUG)
    w = near(R, [x[1] for x in DRUG if x[1] != a] + ["Drink coffee and then drive", "Drive slowly with the windows open"], a)
    return item("%s What should you do?" % s, a, w, "Alcohol, drugs and some medicines affect your driving. Plan a safe way home before you go out.")


# ================================================================ hazards, weather and night driving
HAZ_QA = [
    ("When must your headlights be on?", "From 30 minutes after sunset to 30 minutes before sunrise, and whenever you cannot clearly see 100 metres ahead",
     ["Only after midnight", "Only on motorways", "Only when it rains"], "Use your headlights at night and whenever visibility is poor."),
    ("When must you dip your high beam?", "When a vehicle is coming towards you, or you are following one, within 200 metres",
     ["Only when the other driver flashes you", "Only in towns", "Never; high beam is always safer"], "Dip to low beam so you do not dazzle other drivers."),
    ("Which lights should you use in thick fog?", "Low beam, and fog lights if your car has them", ["High beam", "Parking lights only", "No lights"],
     "High beam reflects off fog and makes it harder to see. Use low beam and fog lights."),
    ("What is aquaplaning?", "When the tyres ride on a film of water and lose grip on the road", ["When the car is washed", "When you drive through a ford", "When the windscreen fogs up"],
     "Slow down in heavy rain. If you aquaplane, ease off the accelerator and keep the wheel straight."),
    ("What is black ice?", "A thin, clear layer of ice that is hard to see, often on shaded roads and bridges in cold weather",
     ["Ice painted black for warning", "Hail on the road", "Oil on the road"], "Be careful on cold mornings, especially in shaded corners, bridges and high areas."),
    ("What should you carry when driving on alpine roads in winter?", "Snow chains, and know how to fit them", ["Nothing extra", "A spare steering wheel", "A beach umbrella"],
     "On roads like mountain passes, signs may require chains in snow and ice."),
    ("How should you brake on gravel or loose chip seal?", "Gently and early, with no sudden movements", ["Hard and late", "Only with the handbrake", "Not at all"],
     "Loose surfaces reduce grip. Slow down before curves and avoid sudden braking or steering."),
    ("What should you do if you are dazzled by oncoming headlights?", "Slow down and look towards the left edge of the road", ["Switch on high beam to dazzle them back", "Close your eyes for a moment", "Speed up"],
     "Looking at the left edge helps you keep your lane until your eyes recover."),
    ("How should you approach a one-lane bridge?", "Slow down, read the priority sign and check for oncoming vehicles", ["Speed up to get across first", "Sound your horn and drive on", "Flash your lights"],
     "One-lane bridges are common on rural roads. Never drive onto the bridge while another vehicle is on it."),
    ("What is the safest way to deal with an animal suddenly on the road at speed?", "Brake firmly in a straight line and do not swerve",
     ["Swerve sharply", "Speed up", "Steer onto the gravel"], "Swerving can make you lose control or hit oncoming traffic."),
    ("When might a road be most slippery?", "When it first starts raining after a long dry spell", ["After a week of steady rain", "On a hot dry day", "At midday in summer"],
     "Oil and rubber on the road mix with the first rain and make a slippery film."),
    ("What does hazard perception mean?", "Seeing what might happen ahead and acting early", ["Using hazard lights", "Avoiding all main roads", "Driving only in daylight"],
     "Scan ahead, check mirrors and be ready to slow down before a hazard becomes a crash."),
]
HAZ_TF = [
    "headlights must be on from [30 minutes after sunset to 30 minutes before sunrise|midnight to 4 am|sunrise to sunset|only in winter]",
    "you must dip your high beam when another vehicle is within [200 metres|20 metres|2 kilometres|500 metres]",
    "in thick fog you should use [low beam|high beam|parking lights only|no lights]",
    "black ice is most likely on [shaded corners and bridges on cold mornings|sunny straights at midday|car parks in summer|wet sand]",
    "on alpine roads in winter you may need to fit [snow chains|bigger mirrors|a tow bar|roof racks]",
    "on gravel you should brake [gently and early|hard and late|only with the handbrake|never]",
    "if you are dazzled by oncoming lights, look towards the [left edge of the road|oncoming lights|centre line|sky]",
    "the road is often most slippery when it [first rains after a dry spell|has rained for days|is dry and hot|is freshly swept]",
    "if you aquaplane you should [ease off the accelerator and keep the wheel straight|brake hard|steer sharply|speed up]",
    "you should be able to stop [within the distance you can see to be clear|only after you see a hazard|within 1 metre|at any speed]",
    "cruise control should not be used on [wet or icy roads|dry motorways|straight roads in daylight|quiet roads]",
    "when you see brake lights ahead you should [check your mirrors and be ready to slow down|speed up to close the gap|change lanes without looking|use high beam]",
]

HP = [("A ball bounces onto the road from between parked cars.", "Slow down and be ready to stop: a child may follow"),
      ("A bus has stopped at a bus stop on your side of the road.", "Slow down and watch for pedestrians stepping out in front of it"),
      ("Brake lights come on in several cars ahead of you.", "Check your mirrors, ease off and be ready to brake"),
      ("A parked car's driver door is starting to open.", "Slow down and move out a little if it is safe, or stop"),
      ("A car in a side street is edging forward towards your lane.", "Slow down, cover the brake and be ready to stop"),
      ("A cyclist ahead looks over their shoulder.", "Slow down; the cyclist may move out to turn or pass something"),
      ("A pedestrian near a crossing is looking at their phone.", "Slow down and be ready to stop in case they step out"),
      ("An oncoming car is drifting over the centre line on a curve.", "Slow down and keep well to the left"),
      ("Children are walking home from school along the footpath.", "Slow down and watch for children running onto the road"),
      ("Traffic lights ahead have been green for a long time.", "Be ready to stop, because they may soon change"),
      ("Sheep are standing near an unfenced road edge.", "Slow down and be ready to stop without swerving"),
      ("A logging truck is coming round a tight bend towards you.", "Slow down and keep as far left as is safe")]


def hazard(R, lv):
    s, a = R.choice(HP)
    where = R.choice(["on a suburban street", "on a busy main road", "near a school", "on a country road", "in a shopping street"])
    w = near(R, [x[1] for x in HP if x[1] != a] + ["Keep going at the same speed", "Sound your horn and speed up"], a)
    return item("You are driving %s. %s What is the safest action?" % (where, s), a, w,
                "Hazard perception means spotting what might happen next and acting early: slow down, make space and be ready to stop.")


WX = [("Heavy rain makes it hard to see the road markings.", "Slow down, turn on your headlights and use the 4-second rule"),
      ("Thick fog lets you see only 50 metres ahead.", "Slow down, use low beam (and fog lights) and be ready to stop"),
      ("Water is flowing across the road in front of you.", "Do not drive in; wait or find another route"),
      ("Snow is falling on a mountain pass and a sign says chains must be fitted.", "Fit your snow chains before you go on"),
      ("A frosty morning has left the shaded corners shiny.", "Slow down and avoid sudden braking or steering, as there may be black ice"),
      ("Your car begins to aquaplane on a wet motorway.", "Ease off the accelerator, keep the wheel straight and do not brake hard"),
      ("You are dazzled by the headlights of an oncoming car.", "Slow down and look towards the left edge of the road"),
      ("Loose chip seal covers a sharp curve ahead.", "Slow down before the curve and avoid sudden braking"),
      ("Strong gusts of wind are hitting the car on an open bridge.", "Slow down and hold the wheel firmly")]


def weather(R, lv):
    s, a = R.choice(WX)
    t = R.choice(["", " You are on a country road.", " It is night.", " You are on a busy highway."])
    w = near(R, [x[1] for x in WX if x[1] != a] + ["Speed up to get through quickly", "Turn on your hazard lights and keep driving at the limit"], a)
    return item("%s%s What should you do?" % (s, t), a, w, "Drive to the conditions: slow down, see and be seen, and leave more room to stop.")


def lights_on(R, lv):
    if R.random() < 0.5:
        h, m = R.choice([(17, 20), (17, 45), (18, 5), (18, 30), (19, 10), (19, 50), (20, 5), (20, 40)])
        d = R.choice([-20, 5, 15, 25, 35, 45, 90])
        t = h * 60 + m + d
        need = d >= 30
        hh = lambda x: "%d:%02d pm" % ((x // 60) - 12, x % 60)
        q = "Sunset today is at %s. It is %s, the sky is clear and you can see well. Must your headlights be on?" % (hh(h * 60 + m), hh(t))
    else:
        h, m = R.choice([(6, 10), (6, 35), (7, 5), (7, 40)])
        d = R.choice([-50, -40, -25, -10, 5, 30])
        t = h * 60 + m + d
        need = d < -30
        hh = lambda x: "%d:%02d am" % (x // 60, x % 60)
        q = "Sunrise today is at %s. It is %s and you can see well. Must your headlights be on?" % (hh(h * 60 + m), hh(t))
    a = "Yes" if need else "Not by law, but switching them on helps others see you"
    w = [x for x in ["Yes", "Not by law, but switching them on helps others see you", "Only on high beam", "Only if you are on a motorway"] if x != a]
    return item(q, a, w, "Headlights must be on from 30 minutes after sunset to 30 minutes before sunrise, and whenever you cannot see clearly 100 metres ahead.")


def flood(R, lv):
    d = R.choice([10, 15, 20, 30, 40, 50, 60])
    flow = R.random() < 0.6
    a = "No, turn around and find another route"
    w = ["Yes, if you drive slowly", "Yes, if the car in front made it", "Yes, if you drive fast to make a bow wave"]
    return item("The road ahead is covered by %swater about %d centimetres deep. Should you drive through?" % ("fast-flowing " if flow else "", d), a, w,
                "Even shallow flowing water can sweep a car away, and the road under the water may be damaged. Turn around and find another route.")


# ================================================================ seatbelts, children and crashes
CRASH_QA = [
    ("Who is responsible for making sure passengers under 15 wear a seatbelt or child restraint?", "The driver", ["The passengers themselves", "Their parents only", "Nobody"],
     "Drivers must make sure all passengers under 15 are properly restrained. Passengers 15 and over are responsible for themselves."),
    ("Until what age must a child use an approved child restraint?", "Until their 7th birthday", ["Until their 3rd birthday", "Until their 12th birthday", "Until they can walk"],
     "Children must be in an approved child restraint until their 7th birthday. From 7 to 8 they must use one if it is available."),
    ("Where is the safest place for young children to travel in a car?", "In the back seat, in a suitable restraint", ["On an adult's lap in the front", "In the front seat with an airbag", "In the boot"],
     "The back seat is safest for children. Never put a rearward-facing restraint in front of an active airbag."),
    ("What number should you call in New Zealand if someone is injured in a crash?", "111", ["112", "999", "911"],
     "Call 111 for police, ambulance or fire if anyone is hurt, or if the crash is a danger to other traffic."),
    ("What must you do if you are involved in a crash?", "Stop, help anyone injured and give your details", ["Drive away if your car still works", "Only stop if you caused it", "Wait until the next day to report it"],
     "Every driver in a crash must stop, check for injuries, give help and exchange details."),
    ("If someone is injured in a crash, when must it be reported to police?", "As soon as possible, and within 24 hours", ["Within a month", "Only if the car is badly damaged", "Never, if they go to hospital"],
     "Report any crash where someone is hurt to the police as soon as possible, and no later than 24 hours."),
    ("What is the minimum legal tread depth for car tyres in New Zealand?", "1.5 mm", ["0.5 mm", "3 mm", "5 mm"],
     "Tyres must have at least 1.5 mm of tread across the main tread area. More tread is safer in the wet."),
    ("What is a warrant of fitness (WoF)?", "A regular safety check that shows a car meets basic safety standards", ["A licence to drive", "A type of car insurance", "A parking permit"],
     "Most cars must have a current WoF to be driven on the road."),
    ("Where should the lap part of a seatbelt sit?", "Low across the hips", ["Across the stomach", "Around the chest", "Under the arms"],
     "A low lap belt holds you by the strong hip bones in a crash."),
    ("Your car breaks down on a motorway. What should you do?", "Pull onto the shoulder, turn on your hazard lights and get everyone out on the side away from traffic",
     ["Stay in your lane and wait inside", "Stand behind the car to wave traffic past", "Walk across the motorway to get help"],
     "Get yourself and your passengers away from traffic and call for help."),
    ("Your car stalls on a railway crossing and a train is coming. What should you do?", "Get everyone out and away from the tracks at once", ["Try to restart the car", "Stay inside with seatbelts on", "Push the car off the tracks"],
     "A train cannot stop in time. Get out and move well away, then call for help."),
    ("When should you use your hazard warning lights?", "When your stopped vehicle is a danger to other traffic, or to warn of a sudden hazard ahead", ["Whenever you double park", "When driving in light rain", "When you are lost"],
     "Hazard lights warn others. Do not use them as an excuse to park illegally."),
]
CRASH_TF = [
    "the driver is responsible for passengers under [15|7|18|5] wearing seatbelts or child restraints",
    "children must use an approved child restraint until their [7th|3rd|12th|15th] birthday",
    "a rearward-facing child restraint must not be placed in front of an [active airbag|open window|empty seat|armrest]",
    "in New Zealand the emergency phone number is [111|112|911|999]",
    "a crash where someone is injured must be reported to police within [24 hours|a month|one week|one year]",
    "the minimum legal tread depth for car tyres is [1.5 mm|0.5 mm|3 mm|10 mm]",
    "most cars must have a current [warrant of fitness|parking permit|fishing licence|toll tag] to be driven on the road",
    "the lap part of a seatbelt should sit [low across the hips|across the stomach|around the neck|under the arms]",
    "the sash part of a seatbelt should cross the [middle of the shoulder|neck|upper arm|back]",
    "a seatbelt should never be [twisted|worn snugly|adjusted for height|fastened before driving]",
    "if your car stalls on a railway crossing with a train coming, you should [get everyone out and away|try to restart it|stay inside|wave at the train]",
    "after a crash you should [warn other traffic and switch on hazard lights|leave the cars in the lane with no lights|stand in the traffic lane|turn off all lights]",
    "do not move an injured person unless they are in [immediate danger|the back seat|a comfortable position|the shade]",
    "a tyre with a bulge or cut in the side wall [must be replaced|is safe if inflated|is legal on country roads|is fine for short trips]",
]

AGES = [(4, "months"), (9, "months"), (1, "year"), (2, "years"), (4, "years"), (5, "years"), (6, "years"), (7, "years"), (8, "years"), (10, "years"), (13, "years"), (16, "years")]


def restraint(R, lv):
    n_, u = R.choice(AGES)
    m = n_ if u == "months" else n_ * 12
    if m < 84:
        a = "An approved child restraint that suits the child's size"
    elif m < 96:
        a = "An approved child restraint if one is available, otherwise a seatbelt"
    else:
        a = "A properly fitted seatbelt (or a booster seat if the belt does not fit well)"
    w = [x for x in ["An approved child restraint that suits the child's size", "An approved child restraint if one is available, otherwise a seatbelt",
                     "A properly fitted seatbelt (or a booster seat if the belt does not fit well)", "An adult's lap, held tightly", "No restraint on short trips"] if x != a]
    R.shuffle(w)
    age = "%d %s" % (n_, u if n_ != 1 else u.rstrip("s"))
    who = "the driver is" if m < 180 else "the passenger is"
    return item("A child aged %s is travelling in your car. What must the child use?" % age, a, w[:3],
                "Under 7: an approved child restraint. From 7 until 8: a restraint if one is available. Older children: a seatbelt, with a booster until the belt fits. For passengers under 15, the driver is responsible; here %s responsible." % who)


def responsible(R, lv):
    age = R.choice([3, 6, 9, 12, 14, 15, 16, 17, 25, 40])
    a = "The driver" if age < 15 else "The passenger"
    w = [x for x in ["The driver", "The passenger", "The car owner", "Nobody, if the trip is short"] if x != a]
    return item("A %d-year-old passenger in your car is not wearing a seatbelt. Who is responsible?" % age, a, w,
                "Drivers are responsible for passengers under 15. Passengers aged 15 and over are responsible for wearing their own seatbelt.")


STEPS = ["Stop and turn on your hazard lights", "Check for danger and help anyone injured", "Call 111 if anyone is hurt", "Exchange details with the other drivers"]


def crash_order(R, lv):
    i = R.randrange(3)
    a = STEPS[i + 1]
    w = [x for x in STEPS if x not in (a, STEPS[i])] + ["Drive to the nearest town"]
    R.shuffle(w)
    return item("You have been in a crash. You have just done this: <b>%s</b>. What should you do next?" % STEPS[i], a, w[:3],
                "Make the scene safe, help the injured, call 111 if anyone is hurt, then exchange details.")


DETAILS = [("No one is hurt and both drivers have swapped details.", False), ("A passenger in the other car has a broken arm.", True),
           ("The other driver smells of alcohol.", True), ("The other driver drove off without giving any details.", True),
           ("Your car scraped a parked car and you found its owner, who took your details.", False), ("The crash has left a car blocking a busy road.", True)]


def police(R, lv):
    s, call = R.choice(DETAILS)
    where = R.choice(["at an intersection", "in a car park", "on a state highway", "on a quiet street"])
    a = "Yes, call the police" if call else "No, police do not need to come in this case"
    w = [x for x in ["Yes, call the police", "No, police do not need to come in this case", "Only if it happened at night", "Only if your car is new"] if x != a]
    return item("You have had a crash %s. %s Should you call the police?" % (where, s), a, w,
                "Call 111 if anyone is injured, if a driver does not stop or give details, if a driver seems impaired, or if the crash blocks the road or is a danger.")


BREAK = [("Your car breaks down on a motorway with a wide shoulder.", "Pull onto the shoulder, put on hazard lights and get everyone out on the side away from traffic"),
         ("Your car stops in a traffic lane and will not restart.", "Turn on hazard lights, stay buckled in if it is unsafe to get out, and call for help"),
         ("You have a flat tyre on a busy road.", "Drive slowly to a safe place off the road before changing it"),
         ("Your car breaks down at night on a country road.", "Move off the road, use hazard lights and a warning triangle if you have one"),
         ("Smoke starts coming from under the bonnet.", "Pull over, turn off the engine and get everyone out and well away"),
         ("Your car stalls on a railway level crossing and a train is coming.", "Get everyone out and away from the tracks at once")]


def breakdown(R, lv):
    s, a = R.choice(BREAK)
    t = R.choice(["", " It is raining.", " It is night.", " You have two passengers."])
    w = near(R, [x[1] for x in BREAK if x[1] != a] + ["Stay in the car with the engine running", "Stand behind the car to wave traffic past"], a)
    return item("%s%s What should you do?" % (s, t), a, w, "Get the vehicle and people away from traffic, make the vehicle easy to see and call for help.")


HZL = [("Your car has broken down and is stopped in a traffic lane.", True), ("You are driving slowly in heavy rain.", False),
       ("You are parked legally in a parking bay to buy a coffee.", False), ("You have stopped at a crash scene on the shoulder of a highway.", True),
       ("You are double parked to drop off a friend.", False), ("You are being towed after a breakdown.", True), ("You are lost and driving slowly looking for a street.", False),
       ("Traffic ahead on the motorway has suddenly stopped and you are braking hard.", True)]


def hazard_lights(R, lv):
    s, ok = R.choice(HZL)
    a, w = yn(R, ok, "Yes", "No", ["Only at night", "Only on country roads"])
    return item("%s Should you use your hazard warning lights?" % s, a, w,
                "Use hazard lights when your stopped vehicle is a hazard or obstruction, when it is being towed, or to warn of a sudden stop ahead on a fast road.")


WOF = [("Your warrant of fitness ran out last month.", "Get a new WoF before you drive the car on the road"),
       ("Your registration (licence label) has expired.", "Renew the registration before you drive"),
       ("A brake light is not working.", "Have it fixed before you drive at night or in traffic"),
       ("Your windscreen has a large crack across your view.", "Have it repaired before you drive"),
       ("A red oil warning light comes on while you drive.", "Stop safely and turn off the engine"),
       ("Your tyres look a little flat.", "Check and adjust the pressure when the tyres are cold")]


def wof(R, lv):
    s, a = R.choice(WOF)
    w = near(R, [x[1] for x in WOF if x[1] != a] + ["Ignore it until your next service", "Drive faster to get it home"], a)
    return item("%s What should you do?" % s, a, w, "Your car must be safe and legal: a current WoF and registration, working lights and brakes, and good tyres.")



REL = ["your nephew", "your niece", "your son", "your daughter", "a neighbour's child", "your friend's son", "your friend's daughter", "your little brother", "your little sister", "a classmate", "your cousin", "your grandson", "your granddaughter"]


def restraint3(R, lv):
    who = R.choice(REL)
    y = R.randint(0, 13)
    mo = R.choice([0, 2, 5, 8, 10])
    m = y * 12 + mo
    if m < 3:
        return None
    if m < 84:
        a = "An approved child restraint that suits the child's size"
    elif m < 96:
        a = "An approved child restraint if one is available, otherwise a seatbelt"
    else:
        a = "A properly fitted seatbelt (or a booster seat if the belt does not fit well)"
    w = [x for x in ["An approved child restraint that suits the child's size", "An approved child restraint if one is available, otherwise a seatbelt",
                     "A properly fitted seatbelt (or a booster seat if the belt does not fit well)", "An adult's lap, held tightly", "No restraint on short trips"] if x != a]
    R.shuffle(w)
    age = ("%d year%s" % (y, "" if y == 1 else "s") if y else "") + (" and " if y and mo else "") + ("%d months" % mo if mo else "")
    return item("You are driving %s, who is %s old. What must the child use?" % (who, age), a, w[:3],
                "Under 7: an approved child restraint. From 7 until the 8th birthday: a restraint if one is available. Older: a seatbelt, with a booster seat until the belt fits.")


def responsible2(R, lv):
    who = R.choice(["your friend", "your cousin", "a neighbour", "your classmate", "your workmate", "your grandmother", "your brother", "your sister"])
    age = R.randint(3, 80)
    a = "The driver" if age < 15 else "The passenger"
    w = [x for x in ["The driver", "The passenger", "The car owner", "Nobody, if the trip is short"] if x != a]
    return item("%s, aged %d, is riding in your car without a seatbelt. Who can be fined for this?" % (cap(who), age), a, w,
                "Drivers are responsible for passengers under 15. Passengers aged 15 and over are responsible for wearing their own seatbelt.")


def tread2(R, lv):
    d = R.choice([x / 10.0 for x in range(4, 61)])
    ok = d >= 1.5
    where = R.choice(["front left", "front right", "rear left", "rear right"])
    a = "Yes, it is at or above the 1.5 mm minimum" if ok else "No, it is below the 1.5 mm minimum"
    w = [x for x in ["Yes, it is at or above the 1.5 mm minimum", "No, it is below the 1.5 mm minimum", "Yes, tread depth does not matter", "No, the minimum is 5 mm"] if x != a]
    return item("You measure %.1f mm of tread on your %s tyre. Is the tyre legal?" % (d, where), a, w,
                "The legal minimum tread depth for car tyres is 1.5 mm. %.1f mm is %s." % (d, "legal" if ok else "too little"))


DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def report_by(R, lv):
    d = R.randrange(7)
    h = R.randrange(24)
    mi = R.choice([0, 10, 20, 30, 40, 50])
    def f(hh):
        return "%d:%02d %s" % ((hh - 1) % 12 + 1, mi, "am" if hh < 12 else "pm")
    a = "By %s on %s" % (f(h), DAYS[(d + 1) % 7])
    w = ["By %s on %s" % (f(h), DAYS[(d + k) % 7]) for k in (7, 2, 3)]
    w[0] = "By %s on %s" % (f((h + 6) % 24), DAYS[d] if h + 6 < 24 else DAYS[(d + 1) % 7])
    if w[0] == a:
        w[0] = "By %s next week" % DAYS[d]
    return item("You were in a crash at %s on %s. A cyclist was hurt, and police did not attend. By when at the latest must you report it to police?" % (f(h), DAYS[d]), a, w,
                "An injury crash must be reported to police as soon as possible, and no later than 24 hours after it happened.")


UNITS = [
    U("licences-and-demerit-points", 1, "Learner, Restricted and Full Licences, and Demerit Points", "Licences and Demerit Points",
      "NZ Road Code theory test practice on the graduated driver licence: learner supervisors and L plates, restricted hours and passengers, the 2027 changes, and demerit points, with answers.",
      "Learner: always with a supervisor", "Theory test, supervisors and L plates, restricted 5 am to 10 pm and passengers, learner and restricted periods from 2027, and demerit points.",
      "The New Zealand graduated driver licensing system for car drivers",
      ["A <b>learner</b> (16+) must always have a supervisor who has held a full licence for <b>2 years</b>, and show an <b>L plate</b> on the back.",
       "A <b>restricted</b> driver may drive alone from <b>5 am to 10 pm</b>, carrying only a partner or people they care for unless a supervisor is present.",
       "From <b>25 January 2027</b>: under 25, 12 months learner and 12 months restricted; demerit points add <b>6 months</b>; no full licence test. <b>100 points</b> in 2 years = suspension."],
      [("From 25 January 2027 you get your restricted licence at 18 and receive demerit points once. How long is your restricted period?",
        ["Under 25: 12 months", "+6 months for the demerit points"], "18 months")],
      ["Driving alone on a learner licence.", "Driving friends home late at night on a restricted licence.", "Thinking a supervisor only needs a full licence for a few months."],
      [("What changes on 25 January 2027?", "The full licence test is removed, learner and restricted periods change for drivers under 25, and demerit points on a restricted licence add 6 months. Check NZTA's website for the latest details."),
       ("Do I need plates on a restricted licence?", "No. Only learner drivers must show an L plate.")],
      dict(qa=LIC_QA, tf=LIC_TF, topic="licences and demerit points"),
      [(24, lic_rule), (12, periods), (16, extend), (22, points), (24, supervisor), (14, apply_age), (14, clock), (24, speed_points), (12, earliest)]),
    U("alcohol-drugs-fatigue-and-distraction", 2, "Alcohol, Drugs, Fatigue and Mobile Phones", "Alcohol, Fatigue and Phones",
      "NZ Road Code theory test practice on alcohol limits, the zero limit under 20, standard drinks, medicines and drugs, fatigue and microsleeps, and mobile phone rules, with answers.",
      "Under 20: zero alcohol. No hand-held phones", "Breath and blood limits, the zero limit under 20, standard drinks, medicines and drugs, fatigue and microsleeps, and phone rules.",
      "Driving under the influence, fatigue and distraction",
      ["Drivers 20 and over: under <b>250 mcg</b> per litre of breath (50 mg per 100 mL of blood). Under 20: <b>zero</b>. The body clears about <b>one standard drink an hour</b>.",
       "Take a break <b>every two hours</b>. Yawning, sore eyes and drifting mean <b>stop and rest</b>: only sleep cures fatigue.",
       "Never use a <b>hand-held phone</b> while driving, even in traffic queues. Hands-free only, with the phone secured and touched rarely."],
      [("You have a 3-second microsleep at 90 km/h (25 m/s). How far does the car go with no one in control?", ["25 m/s × 3 s"], "About 75 metres")],
      ["Thinking coffee or a shower sobers you up.", "Reading a text at a red light.", "Pushing on when tired to get home sooner."],
      [("Can I have one drink if I am 19?", "No. Drivers under 20 must have no alcohol at all."),
       ("Is it legal to use my phone for navigation?", "Yes, if it is secured in a mount and you touch it only rarely and briefly. You must not hold it.")],
      dict(qa=ALC_QA, tf=ALC_TF, topic="alcohol, fatigue and distraction"),
      [(14, bac), (24, bac3), (12, drinks), (20, std_drinks), (6, microsleep), (14, microsleep2), (22, glance), (20, breaks), (12, fatigue), (20, phone), (12, drug)]),
    U("hazards-weather-and-night-driving", 3, "Hazards, Weather, Night Driving and Rural Roads", "Hazards and Night Driving",
      "NZ Road Code theory test practice on hazard perception, headlights and high beam, fog, rain, ice and snow, floods, skids, gravel and rural roads, with answers.",
      "Dip high beam within 200 metres", "Headlights and high beam, fog, rain and aquaplaning, black ice and snow chains, floods, skids, gravel, glare and one-lane bridges.",
      "Recognising hazards and driving in poor conditions",
      ["Headlights on from <b>30 minutes after sunset to 30 minutes before sunrise</b>. Dip high beam within <b>200 m</b> of other vehicles.",
       "In rain, use the <b>4-second rule</b>. Watch for <b>black ice</b> on shaded corners, carry <b>snow chains</b> on alpine roads, and never drive into flowing floodwater.",
       "In a skid, <b>ease off and steer</b> where you want to go. With ABS, <b>press hard and hold</b>."],
      [("You are on high beam and an oncoming car is 150 metres away. What do you do?", ["The rule is 200 metres", "150 is less than 200"], "Dip to low beam now")],
      ["Keeping high beam on until the oncoming car is close.", "Driving into floodwater that looks shallow.", "Braking hard on black ice."],
      [("When must my headlights be on?", "From 30 minutes after sunset to 30 minutes before sunrise, and whenever you cannot clearly see 100 metres ahead."),
       ("What should I do if I skid?", "Ease off the accelerator, look and steer where you want to go, and avoid sudden braking.")],
      dict(qa=HAZ_QA, tf=HAZ_TF, topic="hazards and night driving"),
      [(12, dip), (16, dip2), (24, weather), (8, flood), (24, lights_on), (26, hazard), (12, skid), (20, see_stop)]),
    U("seatbelts-children-and-crashes", 4, "Seatbelts, Child Restraints, Crashes and Breakdowns", "Seatbelts and Crashes",
      "NZ Road Code theory test practice on seatbelts, child restraints until age 7, what to do after a crash, calling 111, first aid, breakdowns, tyres and the warrant of fitness, with answers.",
      "Drivers answer for passengers under 15", "Seatbelts, child restraints until 7, who is responsible, crash steps and 111, first aid, breakdowns, tyres and WoF.",
      "Restraining passengers and what to do after a crash or breakdown",
      ["The driver is responsible for passengers <b>under 15</b>. Children must use an approved child restraint until their <b>7th birthday</b>.",
       "Never put a rearward-facing restraint in front of an <b>active airbag</b>. The back seat is safest for children.",
       "After a crash: stop, make it safe, help the injured, call <b>111</b>, and exchange details. Report injury crashes to police within <b>24 hours</b>."],
      [("A 6-year-old is travelling in your car. What must the child use?",
        ["Under 7: approved child restraint", "The driver is responsible"], "An approved child restraint that suits the child's size")],
      ["Letting a young child travel without a restraint on a short trip.", "Leaving the scene of a crash before exchanging details.", "Driving on tyres with less than 1.5 mm of tread."],
      [("Who gets fined if a 12-year-old passenger is not wearing a seatbelt?", "The driver. Drivers are responsible for passengers under 15."),
       ("Do I have to call the police after every crash?", "No, but you must if anyone is hurt, and report an injury crash within 24 hours. Call 111 if anyone is hurt or the road is blocked.")],
      dict(qa=CRASH_QA, tf=CRASH_TF, topic="seatbelts and crashes"),
      [(10, restraint), (22, restraint3), (6, responsible), (20, responsible2), (8, crash_order), (4, tread), (20, tread2), (20, report_by), (14, police), (12, first_aid), (12, breakdown), (12, belt), (10, wof), (10, hazard_lights), (6, details_not)]),
]
