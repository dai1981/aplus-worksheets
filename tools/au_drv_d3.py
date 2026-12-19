# -*- coding: utf-8 -*-
"""Australian Driver Knowledge Test practice, part 3: safe driving, licences, alcohol, hazards and crashes (drv.py au safe-driving)."""
import drv
from sci_common import item
from us_dmv import near, cap


def U(*a, **k):
    return drv.U("au", *a, **k)


def yn(R, ok, yes, no, extra):
    a = yes if ok else no
    return a, [x for x in [yes, no] + extra if x != a][:3]


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
LIC = {"L": "a learner (L) licence", "P1": "a P1 (red P) licence", "P2": "a P2 (green P) licence", "F": "a full (unrestricted) licence"}

# ================================================================ licences and demerit points
LIC_QA = [
    ("What is the youngest age at which you can get a learner licence in NSW?", "16", ["15", "17", "18"], "You can sit the Driver Knowledge Test and get a learner licence from age 16."),
    ("Which test must you pass to get your learner licence in NSW?", "The Driver Knowledge Test (DKT)", ["The Hazard Perception Test", "The driving test", "An eyesight test only"],
     "The DKT is a computer test on road rules and safe driving. You also need an eyesight test."),
    ("How many hours of supervised driving must a learner under 25 record in the log book?", "120 hours, including 20 hours at night",
     ["50 hours, including 10 at night", "200 hours, all at night", "No hours are needed"],
     "Learners under 25 must record at least 120 hours of supervised driving, including at least 20 hours at night."),
    ("How long must a learner under 25 hold the learner licence before taking the driving test?", "At least 10 months", ["At least 1 month", "At least 3 years", "At least 6 weeks"],
     "Learners under 25 must hold the licence for at least 10 months."),
    ("Who may supervise a learner driver?", "A driver with a full Australian licence for the type of vehicle", ["Any P2 driver", "Any adult passenger", "A friend with a learner licence"],
     "The supervising driver must hold a full (unrestricted) Australian licence, not a provisional one."),
    ("Where must L plates be shown?", "On the front and back of the vehicle, clearly visible", ["Only on the back window", "Inside the glovebox", "Only on the front"],
     "L plates (black L on yellow) must be clearly displayed on the outside front and back of the vehicle."),
    ("Which test must you pass before your P1 driving test?", "The Hazard Perception Test", ["The Driver Knowledge Test again", "A written road rules essay", "No other test"],
     "Learners must pass the Hazard Perception Test, then the driving test, to get a P1 licence."),
    ("How long must you hold a P1 licence before moving to P2?", "At least 12 months", ["At least 3 months", "At least 3 years", "There is no minimum"],
     "P1 drivers must hold the licence for at least 12 months."),
    ("How long must you hold a P2 licence before moving to a full licence?", "At least 24 months", ["At least 12 months", "At least 6 months", "At least 5 years"],
     "P2 drivers must hold the licence for at least 24 months."),
    ("How many demerit points can a learner or P1 driver have before the licence is suspended?", "4 or more points", ["7 or more points", "13 or more points", "1 point"],
     "Learner and P1 licences are suspended when the driver reaches 4 demerit points."),
    ("How many demerit points can a P2 driver have before the licence is suspended?", "7 or more points", ["4 or more points", "13 or more points", "10 or more points"],
     "P2 licences are suspended at 7 demerit points."),
    ("How many demerit points can a full licence holder get in three years before the licence is suspended?", "13 or more", ["4 or more", "7 or more", "20 or more"],
     "Unrestricted licence holders face suspension at 13 or more points in a three-year period (more for professional drivers)."),
    ("What are double demerits?", "Extra demerit points for some offences during holiday periods",
     ["Two licences for one driver", "Points for two passengers", "A fine for parking twice"],
     "In NSW, double demerit points apply to speeding, seatbelt, mobile phone and motorcycle helmet offences during long weekends and holiday periods."),
    ("What alcohol limit applies to learner, P1 and P2 drivers?", "Zero: no alcohol at all", ["Under 0.05", "Under 0.02", "Under 0.08"],
     "Learner and provisional drivers must not have any alcohol in their blood or breath."),
    ("Between 11 pm and 5 am, how many passengers under 21 may a P1 driver under 25 carry?", "One", ["None", "Three", "As many as there are seatbelts"],
     "P1 drivers under 25 may carry only one passenger under 21 between 11 pm and 5 am."),
    ("What colour are P1 and P2 plates in NSW?", "P1 is red and P2 is green", ["P1 is green and P2 is red", "Both are yellow", "Both are blue"],
     "P1 drivers display red P plates and P2 drivers display green P plates."),
    ("May a P1 driver drive a high-performance vehicle?", "No, provisional drivers are banned from high-performance vehicles",
     ["Yes, at any time", "Yes, only at night", "Yes, if a full licence holder is a passenger"],
     "Provisional drivers must not drive prohibited high-performance vehicles, which have a very high power-to-weight ratio or certain engine changes."),
    ("Do you need to carry your licence when driving?", "Yes, you must carry it (paper card or digital licence) and show it to police if asked",
     ["Only learners need to carry it", "No, police can look it up", "Only on country roads"],
     "Carry your licence whenever you drive."),
]
LIC_TF = [
    "you can get a NSW learner licence from age [16|15|17|18]",
    "learners under 25 must log at least [120|50|80|200] hours of supervised driving",
    "learners under 25 must log at least [20|5|10|60] hours of driving at night",
    "learners under 25 must hold their learner licence for at least [10 months|1 month|3 years|6 weeks]",
    "a learner's supervisor must hold a [full Australian licence|P2 licence|learner licence|P1 licence]",
    "L plates have a black L on a [yellow|red|green|white] background",
    "you must pass the [Hazard Perception Test|Driver Knowledge Test again|eyesight test only|log book test] before the P1 driving test",
    "P1 drivers display [red|green|yellow|blue] P plates",
    "P2 drivers display [green|red|yellow|blue] P plates",
    "a P1 licence must be held for at least [12 months|6 months|24 months|3 months]",
    "a P2 licence must be held for at least [24 months|12 months|6 months|36 months]",
    "learner and P1 licences are suspended at [4|7|13|2] demerit points",
    "P2 licences are suspended at [7|4|13|10] demerit points",
    "full licence holders may be suspended at [13|4|7|20] or more demerit points in three years",
    "learner and provisional drivers must have a blood alcohol level of [zero|under 0.05|under 0.02|under 0.08]",
    "learner drivers must not drive faster than [90 km/h|80 km/h|100 km/h|110 km/h]",
    "P2 drivers must not drive faster than [100 km/h|90 km/h|110 km/h|80 km/h]",
    "learner, P1 and P2 drivers must not use a mobile phone [at all while driving|only for texting|only after 11 pm|only on motorways]",
    "double demerit points apply during [holiday periods|every weekend|school days|the first year of your licence]",
    "between 11 pm and 5 am, a P1 driver under 25 may carry only [one passenger under 21|no passengers|two passengers under 21|three passengers]",
]

LIC_RULE = [
    ("drive alone", {"L": False, "P1": True, "P2": True, "F": True}, "Learners must always have a supervising driver with a full licence in the front seat."),
    ("drive at 100 km/h on a highway signed 100 km/h", {"L": False, "P1": False, "P2": True, "F": True}, "L and P1 drivers may not exceed 90 km/h; P2 may drive up to 100 km/h."),
    ("drive at 110 km/h on a motorway signed 110 km/h", {"L": False, "P1": False, "P2": False, "F": True}, "Only full licence holders may drive at 110 km/h; P2 is limited to 100 km/h."),
    ("drive after one glass of wine", {"L": False, "P1": False, "P2": False, "F": None}, "L, P1 and P2 drivers must have zero alcohol."),
    ("use a phone in a cradle for navigation while driving", {"L": False, "P1": False, "P2": False, "F": True},
     "Learner and provisional drivers may not use a phone at all while driving; full licence holders may use a properly mounted phone for navigation."),
    ("take a hands-free call through Bluetooth while driving", {"L": False, "P1": False, "P2": False, "F": True},
     "Full licence holders may make hands-free calls without touching the phone; L, P1 and P2 drivers may not use a phone at all."),
    ("send a text message while stopped at a red light", {"L": False, "P1": False, "P2": False, "F": False},
     "No driver may text while driving, and being stopped in traffic still counts as driving."),
    ("drive without showing L or P plates", {"L": False, "P1": False, "P2": False, "F": True}, "Learner and provisional drivers must display their plates."),
    ("drive a high-performance sports car", {"L": None, "P1": False, "P2": False, "F": True}, "Provisional drivers are banned from prohibited high-performance vehicles."),
]


def lic_rule(R, lv):
    act, d, why = R.choice(LIC_RULE)
    k = R.choice(list(d))
    if d[k] is None:
        return None
    a, w = yn(R, d[k], "Yes", "No", ["Only on weekends", "Only with hazard lights on"])
    return item("You hold %s in NSW. May you %s?" % (LIC[k], act), a, w, why)


def timeline(R, lv):
    m = R.randrange(12)
    d = R.choice([1, 5, 10, 15, 20, 25])
    y = R.choice([2026, 2027])
    k = R.choice(["L", "P1", "P2"])
    add = {"L": 10, "P1": 12, "P2": 24}[k]
    what = {"L": "You are 17 and got your learner licence on %s %d, %d. When is the earliest you may take the P1 driving test (if your log book is complete)?",
            "P1": "You got your P1 licence on %s %d, %d and have had no suspensions. When is the earliest you may move to a P2 licence?",
            "P2": "You got your P2 licence on %s %d, %d and have had no suspensions. When is the earliest you may move to a full licence?"}[k]
    why = "Under 25: learner at least 10 months, P1 at least 12 months, P2 at least 24 months."
    alts = [x for x in (6, 10, 12, 18, 24, 36) if x != add]

    def plus(n_):
        mm = m + n_
        return "%s %d, %d" % (MONTHS[mm % 12], d, y + mm // 12)
    R.shuffle(alts)
    return item(what % (MONTHS[m], d, y), plus(add), [plus(x) for x in alts[:3]], why)


OFF = [("speeding by less than 10 km/h", 1), ("not wearing a seatbelt", 3), ("using a mobile phone illegally", 5), ("disobeying a stop sign", 3),
       ("not giving way to a pedestrian", 3), ("speeding by more than 10 km/h but not more than 20 km/h", 3), ("making an illegal U-turn", 2),
       ("speeding by more than 30 km/h but not more than 45 km/h", 5)]


def points(R, lv):
    k = R.choice(["L", "P1", "P2", "F"])
    lim = {"L": 4, "P1": 4, "P2": 7, "F": 13}[k]
    n_ = R.choice([1, 2])
    offs = R.sample(OFF, n_)
    have = R.choice([0, 1, 2, 3, 4, 6, 8, 10, 11])
    if k in ("L", "P1") and have > 2:
        have = R.choice([0, 1, 2])
    if k == "P2" and have > 5:
        have = R.choice([0, 2, 3, 4, 5])
    tot = have + sum(p for _, p in offs)
    sus = tot >= lim
    a = "Yes, the licence will be suspended" if sus else "No, but the points stay on the record"
    w = [x for x in ["Yes, the licence will be suspended", "No, but the points stay on the record", "No, points only count for full licences",
                     "Yes, but only if a police officer was present"] if x != a]
    offt = " and ".join("%s (%d point%s)" % (o, p, "" if p == 1 else "s") for o, p in offs)
    return item("You hold %s and already have %d demerit point%s. You are booked for %s. Will you reach the suspension limit?" % (LIC[k], have, "" if have == 1 else "s", offt),
                a, w, "%d + %d = %d points. The limit is %d for %s." % (have, sum(p for _, p in offs), tot, lim, LIC[k]))


NIGHT = [("10:30 pm", False), ("11:30 pm", True), ("1 am", True), ("4:45 am", True), ("5:15 am", False), ("9 pm", False), ("2 am", True)]
PAX = [("one friend aged 19", 1, False), ("two friends aged 18 and 19", 2, False), ("your 45-year-old father and your 17-year-old sister", 1, False),
       ("three friends aged 20, 22 and 23", 1, False), ("two friends aged 22 and 24", 0, False), ("your two cousins aged 15 and 16", 2, True)]


def p1_night(R, lv):
    t, night = R.choice(NIGHT)
    p, under21, fam = R.choice(PAX)
    age = R.choice([18, 19, 21, 23])
    bad = night and under21 > 1
    a = "No, that breaks the P1 passenger condition" if bad else "Yes, the passenger condition is met"
    w = [x for x in ["No, that breaks the P1 passenger condition", "Yes, the passenger condition is met", "Only if a passenger has a full licence", "Only on weekends"] if x != a]
    why = "P1 drivers under 25 may carry only one passenger under 21 between 11 pm and 5 am. "
    why += ("At %s this applies, and %d passengers are under 21." % (t, under21)) if night else ("At %s the condition does not apply." % t)
    return item("You are %d and hold a P1 licence. At %s you want to drive with %s. Is that allowed?" % (age, t, p), a, w, why)


def logbook(R, lv):
    have = R.choice(range(20, 121, 5))
    inst = R.choice([0, 2, 4, 6, 8, 10, 12])
    sdc = R.random() < 0.4
    credit = min(inst, 10) * 3 + max(0, inst - 10) + (20 if sdc else 0)
    tot = have + credit
    need = max(0, 120 - tot)
    w = sorted({x for x in (max(0, 120 - have), max(0, 120 - have - inst), need + 10, max(0, need - 10), need + 20) if x != need})
    R.shuffle(w)
    if len(w) < 3 or need < 2:
        return None
    lesson = ("%d hour%s of lessons with a driving instructor (each of the first 10 lesson hours counts as 3 hours)" % (inst, "" if inst == 1 else "s")) if inst else "no professional lessons"
    q = ("Your log book shows %d hours of supervised driving with your parents, plus %s%s. You need 120 hours. How many more hours do you need (ignoring the night-driving hours)?"
         % (have, lesson, ", and you completed the Safer Drivers Course (20 bonus hours)" if sdc else ""))
    return item(q, "%d hours" % need, ["%d hours" % x for x in w[:3]],
                "Supervised hours: %d. Lessons: %d. %sTotal: %d. Still needed: %d hours." % (have, min(inst, 10) * 3 + max(0, inst - 10), "Safer Drivers Course: 20. " if sdc else "", tot, need))


# ================================================================ alcohol, drugs, fatigue and distraction
ALC_QA = [
    ("What is the legal blood alcohol limit for a driver with a full car licence?", "Under 0.05", ["Under 0.08", "Zero", "Under 0.10"],
     "Full licence car drivers must have a BAC under 0.05. Learner and provisional drivers must have zero."),
    ("What is a standard drink?", "A drink containing 10 grams of alcohol", ["Any glass of beer", "A 750 mL bottle of wine", "One cup of any drink"],
     "Drinks have different alcohol amounts. A standard drink contains 10 grams of alcohol; labels show how many standard drinks are in a container."),
    ("About how long does the body take to get rid of the alcohol in one standard drink?", "About one hour", ["About 5 minutes", "About 15 minutes", "About one day"],
     "The liver breaks down roughly one standard drink an hour. Coffee, food, exercise or a cold shower do not speed it up."),
    ("Which of these will lower your blood alcohol level faster?", "Nothing; only time lowers it", ["Black coffee", "A cold shower", "Eating a big meal"],
     "Only time removes alcohol from your body."),
    ("What is random breath testing (RBT)?", "Police can stop any driver at any time to test for alcohol", ["Testing only after a crash", "A test you choose to take", "A test only for P drivers"],
     "Police may stop any driver for a breath test, anywhere and at any time."),
    ("Which drugs does mobile drug testing look for?", "Cannabis, ice (methamphetamine), speed, ecstasy and cocaine", ["Only alcohol", "Only cold medicine", "Only caffeine"],
     "Mobile drug testing checks for the presence of common illegal drugs."),
    ("What should you do before driving after taking a prescription medicine?", "Read the label and ask your doctor or pharmacist whether it affects driving",
     ["Drive more quickly to get home sooner", "Drink coffee to cancel it out", "Nothing; prescription medicines never affect driving"],
     "Some medicines cause drowsiness or slow reactions. Check before you drive."),
    ("How often should you take a break on a long drive?", "At least every two hours", ["Every six hours", "Only when you need fuel", "Once a day"],
     "Stop for a break of at least 15 minutes every two hours."),
    ("What is a microsleep?", "A short sleep of a few seconds that can happen while you are driving", ["A short nap in a rest area", "Sleeping in the car overnight", "Closing your eyes at a red light"],
     "During a microsleep you have no control of the car. Signs of fatigue mean you should stop and rest."),
    ("Which is a warning sign of fatigue?", "Yawning, sore eyes and drifting out of your lane", ["Feeling hungry", "Feeling cold", "Wanting to listen to music"],
     "If you notice these signs, pull over and rest. Only sleep cures fatigue."),
    ("When is the risk of a fatigue crash highest?", "Late at night and early in the morning, and in the mid-afternoon", ["Mid-morning", "Right after breakfast", "During peak-hour traffic"],
     "Your body clock makes you sleepy late at night, early in the morning and in the afternoon."),
    ("A full licence holder wants to use a mobile phone. Which is allowed?", "Making a call without touching the phone, using Bluetooth or a cradle",
     ["Reading a text message at a red light", "Holding the phone to the ear while driving slowly", "Typing a message in heavy traffic"],
     "Full licence holders may use a phone for calls or audio only if it is in a cradle or used without touching. Texting, email and video are never allowed."),
    ("Is it legal to smoke in a car with a child under 16 in it in NSW?", "No", ["Yes, if the window is open", "Yes, at night", "Yes, on country roads"],
     "Smoking in a car with a passenger under 16 is an offence."),
    ("What does alcohol do to your driving?", "It slows your reactions, affects judgement and makes you overconfident", ["It improves your concentration", "It makes your eyes sharper", "It has no effect below 0.05"],
     "Even small amounts of alcohol affect driving, which is why new drivers must have zero."),
]
ALC_TF = [
    "the BAC limit for full licence car drivers is under [0.05|0.08|0.02|0.10]",
    "learner and provisional drivers must have a BAC of [zero|under 0.05|under 0.02|under 0.08]",
    "a standard drink contains [10 grams|1 gram|50 grams|100 grams] of alcohol",
    "the body removes about one standard drink every [hour|10 minutes|day|week]",
    "[only time|black coffee|a cold shower|eating a meal] lowers your blood alcohol level",
    "on a long drive you should take a break at least every [two hours|six hours|ten hours|day]",
    "a microsleep can last [a few seconds|several hours|exactly one minute|all night]",
    "the only cure for fatigue is [sleep|loud music|an open window|caffeine]",
    "full licence holders may make phone calls only if [they do not hold the phone|they drive slowly|it is daytime|they are on a motorway]",
    "no driver may [send text messages|use the radio|use the air conditioner|use the indicators] while driving",
    "police may carry out random breath tests [at any time|only after a crash|only at night|only on weekends]",
    "mobile drug testing checks for drugs such as [cannabis and ice|caffeine|paracetamol|vitamins]",
    "some prescription medicines can cause [drowsiness|better reactions|faster healing while driving|sharper eyesight]",
    "smoking in a car with a passenger under [16|5|21|30] is an offence in NSW",
    "fatigue crashes are most likely late at night, early in the morning and in the [mid-afternoon|mid-morning|lunchtime rush|early evening peak]",
]

LICB = [("L", 0.0), ("P1", 0.0), ("P2", 0.0), ("F", 0.05)]


def bac(R, lv):
    k, lim = R.choice(LICB)
    v = R.choice([0.000, 0.005, 0.010, 0.015, 0.020, 0.030, 0.040, 0.045, 0.049, 0.050, 0.060, 0.080, 0.120])
    ok = v == 0 if lim == 0 else v < lim
    vs = "%.3f" % v
    a = "Yes, it is under the limit" if ok else "No, it is over the limit"
    w = [x for x in ["Yes, it is under the limit", "No, it is over the limit", "Yes, if you drive slowly", "Only if you drink water first"] if x != a]
    why = ("Learner and provisional drivers must have zero alcohol." if lim == 0 else "Full licence car drivers must be under 0.05.") + " A reading of %s is %s." % (vs, "legal" if ok else "over the limit")
    return item("You hold %s. A breath test shows a blood alcohol concentration of %s. May you legally drive?" % (LIC[k], vs), a, w, why)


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
                "About one hour per standard drink: %s + %d hour%s = %s. This is only a rough guide; for some people it takes longer, so if you are a learner or P driver, do not drink at all before driving."
                % (tt(st), n_, "" if n_ == 1 else "s", tt(gone)))


def microsleep(R, lv):
    v = R.choice([60, 72, 80, 90, 100, 108, 110])
    s = R.choice([2, 3, 4, 5])
    mps = v / 3.6
    d = int(round(mps * s))
    w = sorted({x for x in (int(round(mps)), d * 2, int(round(v * s / 10.0)), d + 25, max(5, d - 20)) if x != d})
    R.shuffle(w)
    return item("You have a %d-second microsleep while driving at %d km/h. About how far does the car travel with no one in control?" % (s, v),
                "About %d metres" % d, ["About %d metres" % x for x in w[:3]],
                "%d km/h ≈ %s m/s. %s × %d ≈ %d metres." % (v, ("%.1f" % mps).rstrip("0").rstrip("."), ("%.1f" % mps).rstrip("0").rstrip("."), s, d))


FAT = [("You keep yawning and your eyes feel heavy.", "Pull over somewhere safe and rest or sleep"),
       ("You have been driving for two hours.", "Stop for a break of at least 15 minutes"),
       ("You drifted onto the edge line and cannot remember the last few kilometres.", "Pull over somewhere safe and rest or sleep"),
       ("You start a long country trip after a full night's sleep.", "Plan breaks every two hours and share the driving if you can"),
       ("It is 2 am and you are tired, with 50 km to go.", "Pull over somewhere safe and rest or sleep"),
       ("A passenger has a full licence and is well rested.", "Share the driving and swap at your next break")]


def fatigue(R, lv):
    s, a = R.choice(FAT)
    w = near(R, [x[1] for x in FAT if x[1] != a] + ["Turn up the radio and open the window", "Drink an energy drink and keep going", "Drive faster to get there sooner"], a)
    return item("%s What should you do?" % s, a, w, "Opening a window, loud music or caffeine do not cure fatigue. Only rest and sleep do.")


PHONE = [("make a hands-free call through Bluetooth, without touching the phone", {"L": False, "P1": False, "P2": False, "F": True}),
         ("use the map on a phone mounted in a fixed cradle", {"L": False, "P1": False, "P2": False, "F": True}),
         ("read a text message while waiting at a red light", {"L": False, "P1": False, "P2": False, "F": False}),
         ("hold the phone to answer a call while driving", {"L": False, "P1": False, "P2": False, "F": False}),
         ("use the phone after parking legally with the engine off", {"L": True, "P1": True, "P2": True, "F": True}),
         ("play music through the car speakers with the phone in a cradle, without touching it", {"L": False, "P1": False, "P2": False, "F": True}),
         ("watch a video on the phone while stuck in a traffic jam", {"L": False, "P1": False, "P2": False, "F": False})]


def phone(R, lv):
    act, d = R.choice(PHONE)
    k = R.choice(list(d))
    a, w = yn(R, d[k], "Yes", "No", ["Only if the car is moving slowly", "Only on a quiet road"])
    return item("You hold %s in NSW. May you %s?" % (LIC[k], act), a, w,
                "L, P1 and P2 drivers must not use a phone at all while driving (including when stopped in traffic). Full licence holders may use a phone only in a cradle or without touching it, for calls, audio or navigation, never for texts, email or video.")


# ================================================================ hazards, weather and night driving
HAZ_QA = [
    ("When must you use your headlights?", "Between sunset and sunrise, and at any other time when there is not enough light to see clearly",
     ["Only after midnight", "Only on country roads", "Only when it is raining"], "Use headlights from sunset to sunrise, and in rain, fog or smoke when visibility is poor."),
    ("When must you dip your high-beam headlights?", "When you are within 200 metres of an oncoming vehicle or a vehicle you are following",
     ["Only when another driver flashes their lights", "Within 20 metres of another vehicle", "Never on country roads"],
     "High beam dazzles other drivers. Dip within 200 metres of oncoming vehicles and vehicles ahead of you."),
    ("When may you use front fog lights?", "Only in fog or other hazardous weather that reduces visibility", ["At any time at night", "In the city to be seen", "When parking"],
     "Fog lights can dazzle others, so use them only when visibility is reduced."),
    ("What is aquaplaning?", "Tyres riding on a layer of water so the car loses grip", ["Driving through a ford", "Washing the car", "Driving with flat tyres"],
     "Slow down in heavy rain. If you aquaplane, ease off the accelerator and keep the wheel straight; do not brake hard."),
    ("Your car starts to skid. What should you do?", "Ease off the accelerator and steer where you want the car to go", ["Brake as hard as you can", "Steer the opposite way to the skid", "Speed up"],
     "Stay calm, ease off and steer towards where you want to go. Brake gently or not at all."),
    ("A tyre blows out at speed. What should you do?", "Hold the steering wheel firmly, ease off the accelerator and slow down gradually",
     ["Brake hard at once", "Turn sharply onto the shoulder", "Speed up to keep control"], "Sudden braking or steering can make you lose control."),
    ("Your car has ABS brakes. How should you brake in an emergency?", "Press the brake hard and keep pressing; steer around the danger if needed",
     ["Pump the brake pedal quickly", "Brake gently and let go", "Pull the parking brake"], "ABS stops the wheels locking so you can still steer. Keep firm pressure."),
    ("You are driving into the setting sun and are dazzled. What should you do?", "Slow down, use your sun visor and keep a bigger gap",
     ["Close one eye", "Speed up to get past the glare", "Use high beam"], "Glare makes hazards hard to see. Slow down and increase your gap."),
    ("You are on a gravel road. What should you do?", "Slow down and avoid sudden braking or steering", ["Drive at the speed limit", "Follow closely so you can see the road", "Brake hard on curves"],
     "Gravel gives less grip and longer stopping distances."),
    ("How long can a road train be in parts of Australia?", "Up to about 53.5 metres", ["About 10 metres", "About 20 metres", "About 200 metres"],
     "Road trains are very long and heavy. Allow a long clear stretch of road before overtaking one."),
    ("What does hazard perception mean?", "Seeing and reacting early to dangers on the road", ["Reading the road rules", "Knowing your car's horsepower", "Looking only at the car in front"],
     "Scan far ahead and around you, check mirrors often and predict what others may do."),
    ("How should you scan the road ahead?", "Look well ahead, and check the sides and your mirrors every few seconds", ["Look only at the car in front", "Look at your speedometer most of the time", "Look at the road just in front of the bonnet"],
     "Scanning gives you time to see hazards early."),
    ("Bushfire smoke is crossing the road. What should you do?", "Slow down, turn on your headlights and be ready to stop", ["Drive through quickly", "Switch off your lights", "Stop in your lane with no lights"],
     "Smoke reduces visibility. Use headlights and slow down; listen to emergency warnings."),
]
HAZ_TF = [
    "you must dip your high beam within [200 metres|20 metres|1 kilometre|50 metres] of an oncoming vehicle",
    "you must dip your high beam within 200 metres of a vehicle you are [following|parked beside|overtaking from behind on a motorway|towing]",
    "front fog lights should be used only when [visibility is reduced by fog or bad weather|it is night|you are parked|you are in the city]",
    "aquaplaning happens when tyres ride on a layer of [water|sand|ice cream|gravel]",
    "in a skid you should [ease off and steer where you want to go|brake as hard as you can|speed up|steer the opposite way]",
    "after a tyre blowout you should [hold the wheel firmly and slow down gradually|brake hard at once|swerve onto the shoulder|accelerate]",
    "with ABS brakes in an emergency you should [press hard and keep pressing|pump the pedal|brake gently|use only the parking brake]",
    "on a gravel road you should [slow down and avoid sudden movements|drive at the limit|follow closely|brake hard on curves]",
    "headlights must be used between sunset and [sunrise|midnight|9 pm|dawn plus two hours]",
    "in heavy rain you should increase your following gap to at least [4 seconds|1 second|2 seconds|half a second]",
    "road trains can be up to about [53.5 metres|10 metres|20 metres|200 metres] long",
    "if a road is flooded you should [not drive into the water|drive through slowly|drive through quickly|follow a truck through]",
    "if you are dazzled by oncoming headlights, look towards the [left edge of the road|oncoming lights|centre line|rear-view mirror]",
    "animals such as kangaroos are most active at [dawn, dusk and night|midday|lunchtime|only in summer]",
]


def dip(R, lv):
    who = R.choice(["an oncoming car", "a car you are following", "an oncoming truck", "a motorcycle ahead of you in your lane"])
    d = R.choice([50, 100, 150, 180, 220, 300, 400, 600])
    must = d <= 200
    a = "Yes, dip to low beam now" if must else "Not yet; dip when it is within 200 metres"
    w = [x for x in ["Yes, dip to low beam now", "Not yet; dip when it is within 200 metres", "No, keep high beam on until it passes", "Turn all your lights off"] if x != a]
    return item("You are driving at night on high beam. %s is %d metres away. Must you dip your headlights?" % (cap(who), d), a, w,
                "Dip your high beam within 200 metres of an oncoming vehicle or a vehicle you are following.")


WX = [("Heavy rain makes it hard to see the road markings.", "Slow down, turn on your headlights and increase your following gap"),
      ("Thick fog lets you see only 50 metres ahead.", "Slow down, use low beam (and fog lights) and be ready to stop"),
      ("Water is flowing across a floodway in front of you.", "Do not drive in; wait or find another route"),
      ("Smoke from a bushfire is drifting across the road.", "Slow down, turn on your headlights and listen for warnings"),
      ("A kangaroo is standing beside the road at dusk.", "Slow down, cover the brake and be ready to stop"),
      ("Your car begins to aquaplane on a wet freeway.", "Ease off the accelerator, keep the wheel straight and do not brake hard"),
      ("You are dazzled by the headlights of an oncoming car.", "Slow down and look towards the left edge of the road"),
      ("Loose gravel covers a sharp curve ahead.", "Slow down before the curve and avoid sudden braking")]


def weather(R, lv):
    s, a = R.choice(WX)
    t = R.choice(["", " You are on a country road.", " It is night.", " You are on a busy highway."])
    w = near(R, [x[1] for x in WX if x[1] != a] + ["Speed up to get through quickly", "Turn on your hazard lights and keep driving at the limit"], a)
    return item("%s%s What should you do?" % (s, t), a, w, "Drive to the conditions: slow down, see and be seen, and leave more room to stop.")


def flood(R, lv):
    d = R.choice([10, 15, 20, 30, 40, 50, 60])
    flow = R.random() < 0.6
    a = "No, if it is flooded, forget it"
    w = ["Yes, if you drive slowly", "Yes, if the car in front made it", "Yes, if you drive fast to make a bow wave"]
    return item("The road ahead is covered by %swater about %d centimetres deep. Should you drive through?" % ("fast-flowing " if flow else "", d), a, w,
                "As little as 15 cm of flowing water can float a small car, and the road under the water may be washed away. Turn around and find another route.")


def overtake_rt(R, lv):
    L = R.choice([20, 26, 36.5, 53.5])
    v = R.choice([90, 100, 110])
    u = R.choice([80, 90])
    if u >= v:
        return None
    a = "It takes longer and needs much more clear road than passing a car"
    w = ["It is the same as passing a car", "It is quicker, because trucks are slower", "You can always pass a road train safely on a curve"]
    Ls = ("%.1f" % L).rstrip("0").rstrip(".")
    return item("A road train %s metres long is travelling at %d km/h on a two-lane highway with a %d km/h limit. What is true about overtaking it?" % (Ls, u, v), a, w,
                "You must not exceed the limit to pass, so you gain only %d km/h on the road train. Passing a %s-metre vehicle at that difference takes a long time and a very long clear stretch of road." % (v - u, Ls))


# ================================================================ seatbelts, children and crashes
CRASH_QA = [
    ("Who is responsible for making sure passengers under 16 wear a seatbelt or child restraint?", "The driver", ["The passenger", "The passenger's parents only", "No one"],
     "The driver can be fined and lose demerit points if a passenger under 16 is not properly restrained."),
    ("How must a baby under 6 months travel in a car?", "In an approved rearward-facing child restraint", ["On an adult's lap", "In a booster seat", "In a forward-facing seat with an adult seatbelt"],
     "Babies under 6 months must be in an approved rearward-facing restraint."),
    ("How must a child aged 4 to 7 travel?", "In a forward-facing child restraint with an inbuilt harness, or a booster seat with a properly fitted seatbelt",
     ["With an adult seatbelt only", "On a parent's lap", "In a rearward-facing baby capsule"], "Children aged 4 to 7 need a forward-facing restraint or a booster seat."),
    ("May a child under 4 sit in the front seat of a car with two or more rows of seats?", "No", ["Yes, in a booster seat", "Yes, if the airbag is on", "Yes, on short trips"],
     "Children under 4 must not travel in the front row of a vehicle with two or more rows."),
    ("You are involved in a crash where someone is injured. What must you do first?", "Stop, help the injured and call 000", ["Drive to the nearest police station", "Leave if it was not your fault", "Move all vehicles before calling anyone"],
     "Stop at once, give help, and call 000 if anyone is injured or killed."),
    ("After a crash, what details must you give to the other drivers involved?", "Your name and address, the vehicle owner's name and address, and the registration number",
     ["Only your phone number", "Your bank details", "Nothing if no one is hurt"], "Exchange details with the other drivers, and with the police if they attend."),
    ("What does DRSABCD stand for in first aid?", "Danger, Response, Send for help, Airway, Breathing, CPR, Defibrillation",
     ["Drive, Rest, Stop, Assist, Brake, Call, Drive", "Danger, Run, Shout, Assess, Bandage, Calm, Drive", "Doctor, Radio, Siren, Ambulance, Bed, Care, Discharge"],
     "DRSABCD is the first-aid action plan. Check for danger first, then response."),
    ("Your car breaks down on a busy road. What should you do?", "Move off the road if you can, switch on hazard lights and call for help",
     ["Stop in the lane and wait inside", "Walk along the road to find help", "Turn off all lights"], "Get the car and people out of the traffic if you can, and make the car easy to see."),
    ("What is the minimum legal tyre tread depth for a car?", "1.5 mm", ["0.5 mm", "5 mm", "10 mm"],
     "Tyres must have at least 1.5 mm of tread across the tread surface. Worn tyres grip poorly in the wet."),
    ("When must you use your hazard warning lights?", "When your vehicle is stopped and is a danger or obstruction to other traffic",
     ["When parking illegally for a short time", "When driving in rain", "When you are lost"], "Hazard lights warn others that your stopped vehicle is a hazard."),
    ("Must all passengers in a car wear a seatbelt?", "Yes, every person must wear a properly fastened seatbelt or child restraint", ["Only front-seat passengers", "Only children", "Only on highways"],
     "Everyone in the car must be restrained."),
    ("What insurance must every NSW registered vehicle have?", "Compulsory third party (CTP) insurance, known as a green slip", ["Comprehensive insurance", "Travel insurance", "No insurance"],
     "A green slip covers injuries to people in a crash. You need it to register the vehicle."),
]
CRASH_TF = [
    "the driver is responsible for passengers under [16|5|21|12] being properly restrained",
    "babies under 6 months must travel in a [rearward-facing child restraint|booster seat|forward-facing seat|lap belt]",
    "children aged 4 to 7 must use a forward-facing restraint or a [booster seat|baby capsule|lap belt only|nothing]",
    "children under [4|7|10|16] must not travel in the front row of a vehicle with two or more rows",
    "after a crash where someone is injured you should call [000|111|911|999]",
    "the D in DRSABCD stands for [Danger|Doctor|Drive|Distance]",
    "the minimum legal tyre tread depth for a car is [1.5 mm|0.5 mm|5 mm|10 mm]",
    "hazard warning lights should be used when your vehicle is [stopped and a hazard to traffic|driving in rain|lost|parked legally overnight]",
    "every person in a car must wear [a seatbelt or child restraint|a seatbelt only in the front|a helmet|nothing on short trips]",
    "after a crash you must give the other drivers your [name, address and registration number|bank details|phone password|licence card to keep]",
    "a green slip in NSW is [compulsory third party insurance|a parking fine|a learner permit|a speeding ticket]",
    "if your car breaks down, you should switch on your [hazard lights|high beam|fog lights|interior light]",
]

KIDS = [(3, "months"), (5, "months"), (8, "months"), (1, "year"), (2, "years"), (3, "years"), (4, "years"), (5, "years"), (6, "years"), (7, "years"), (8, "years"), (10, "years")]


def restraint(R, lv):
    n_, u = R.choice(KIDS)
    m = n_ if u == "months" else n_ * 12
    if m < 6:
        a = "An approved rearward-facing child restraint"
    elif m < 48:
        a = "An approved rearward-facing or forward-facing restraint with an inbuilt harness"
    elif m < 96:
        a = "A forward-facing restraint with an inbuilt harness, or a booster seat with a fitted seatbelt"
    else:
        a = "An adult seatbelt, or a booster seat if the child is too small for it"
    opts = ["An approved rearward-facing child restraint", "An approved rearward-facing or forward-facing restraint with an inbuilt harness",
            "A forward-facing restraint with an inbuilt harness, or a booster seat with a fitted seatbelt", "An adult seatbelt, or a booster seat if the child is too small for it",
            "On an adult's lap with the seatbelt around both"]
    w = [x for x in opts if x != a]
    R.shuffle(w)
    age = "%d %s" % (n_, u if n_ != 1 else u.rstrip("s"))
    return item("What must a child aged %s travel in?" % age, a, w[:3],
                "Under 6 months: rearward-facing. 6 months to under 4: rearward or forward-facing with a harness. 4 to under 7: forward-facing with a harness or a booster seat. From 7, a booster seat until the adult belt fits.")


def front_seat(R, lv):
    n_ = R.choice([2, 3, 4, 5, 6, 7, 9, 12])
    full = R.random() < 0.3
    if n_ < 4:
        ok, why = False, "Children under 4 must not sit in the front row of a vehicle with two or more rows."
    elif n_ < 7:
        ok = full
        why = "Children aged 4 to 7 may sit in the front row only if all the back seats are taken by children younger than 7."
    else:
        ok, why = True, "From age 7 a child may sit in the front row in a suitable restraint or seatbelt, though the back seat is safer."
    a, w = yn(R, ok, "Yes", "No", ["Only if the airbag is switched off", "Only on short trips"])
    back = "All the back seats are taken by younger children in child restraints." if full else "The back seat is empty."
    return item("Your car has two rows of seats. May a %d-year-old sit in the front passenger seat? %s" % (n_, back), a, w, why)


STEPS = ["Stop and turn on your hazard lights", "Check for danger and help anyone injured", "Call 000 if anyone is hurt", "Exchange details with the other drivers"]


def crash_order(R, lv):
    i = R.randrange(3)
    a = STEPS[i + 1]
    w = [x for x in STEPS + ["Drive away to find a phone", "Move the injured person straight away, even if not in danger"] if x != a and x != STEPS[i]]
    R.shuffle(w)
    return item("You are in a crash where someone may be hurt. You have done this: %s. What should you do next?" % STEPS[i].lower(), a, w[:3],
                "Stop and make the scene safe, check for danger and help the injured, call 000, then exchange details.")


def tread(R, lv):
    d = R.choice([0.5, 0.8, 1.0, 1.2, 1.5, 2.0, 3.0, 4.5, 6.0])
    ok = d >= 1.5
    ds = ("%.1f" % d).rstrip("0").rstrip(".")
    a = "Yes, it meets the minimum (but more tread is safer in the wet)" if ok else "No, it is below the 1.5 mm minimum"
    w = [x for x in ["Yes, it meets the minimum (but more tread is safer in the wet)", "No, it is below the 1.5 mm minimum",
                     "Yes, tread depth does not matter", "No, the minimum is 10 mm"] if x != a]
    return item("Your car's tyres have %s mm of tread left. Are they legal?" % ds, a, w, "The minimum tread depth for car tyres is 1.5 mm.")


DETAILS = [("No one is hurt and both drivers have swapped details.", False), ("A passenger in the other car has a broken arm.", True),
           ("The other driver smells of alcohol.", True), ("The other driver drove off without giving any details.", True),
           ("Your car scraped a parked car and you found its owner, who took your details.", False)]


def police(R, lv):
    s, call = R.choice(DETAILS)
    a = "Yes, call the police" if call else "No, police do not need to come in this case"
    w = [x for x in ["Yes, call the police", "No, police do not need to come in this case", "Only if it happened at night", "Only if your car is new"] if x != a]
    return item("You have had a crash. %s Should you call the police?" % s, a, w,
                "Call police (000 in an emergency) if anyone is injured or killed, if a driver does not stop or give details, or if a driver seems affected by alcohol or drugs.")



# ================================================================ more makers
ALC_TF += [
    "it is an offence to [refuse a breath test when police ask|drive with your headlights on|stop at a breath test site|wear a seatbelt at a breath test]",
    "drivers of heavy vehicles must have a BAC under [0.02|0.05|0.08|0.10]",
    "drivers of buses and taxis must have a BAC of [zero|under 0.05|under 0.08|under 0.10]",
    "the number of standard drinks in a container is shown on its [label|price tag|receipt|lid colour]",
    "a can of full-strength beer usually holds [more than one standard drink|exactly one-tenth of a standard drink|no alcohol|ten standard drinks]",
    "alcohol makes drivers [more likely to take risks|react faster|see better at night|stay more alert]",
    "you can be tested for drugs [anywhere, at any time|only at night|only after a crash|only on motorways]",
    "cannabis can [slow your reactions and affect judgement|make you a safer driver|help you stay awake|improve your eyesight]",
    "a fatigued driver can be as dangerous as a driver who has been [drinking alcohol|wearing a seatbelt|using the radio|driving slowly]",
    "turning up the music or opening a window does [not cure fatigue|cure fatigue|stop microsleeps|make you rested]",
    "the safest way to plan a night out with drinks is to [arrange another way home before you go|drive slowly home|drink coffee before driving|wait 10 minutes]",
    "you are still driving, for phone rules, when you are [stopped at traffic lights|parked out of traffic with the engine off|in a car park, out of the car|at home]",
    "a phone used for navigation by a full licence holder must be [in a commercially made cradle fixed to the car|held in your hand|on your lap|on the passenger seat]",
    "learner and P drivers may not use a phone even [hands-free or on loudspeaker|when parked out of traffic|when the car is switched off and parked|at home]",
]
HAZ_TF += [
    "a skid is more likely on [wet, icy or gravel roads|dry sealed roads|flat straight roads only|roads in daylight]",
    "you should slow down before a curve, not [while you are in it|after it|at the end of the road|on the straight]",
    "you should look well ahead and check your mirrors [every few seconds|once a trip|only when reversing|only at night]",
    "when you see brake lights ahead you should [check your mirrors and be ready to slow down|speed up to close the gap|change lanes without looking|use high beam]",
    "children playing near the road may [run onto the road without looking|always wait for cars|stay on the footpath|wave you through]",
    "a bus stopped at a bus stop may hide [pedestrians crossing in front of it|the speed limit|traffic lights|a parking space]",
    "a ball bouncing onto the road may be followed by [a child|a bus|a police car|a kangaroo]",
    "when driving on a country road, you should watch for [animals, gravel and tired drivers|parking signs|pedestrian crossings only|bus lanes]",
    "in thick fog you should use [low beam|high beam|parking lights only|no lights]",
    "on a hot day, the road surface after the first rain can be [very slippery|stickier than usual|safer than usual|unchanged]",
    "when overtaking a road train you need [a long clear stretch of road|only a short gap|to sound your horn first|to drive on the shoulder]",
    "if you drift onto the gravel shoulder you should [ease off and steer gently back|swerve sharply back|brake hard|speed up]",
    "you are more likely to be dazzled by low sun at [sunrise and sunset|midday|midnight|noon in winter]",
]
CRASH_TF += [
    "the lap part of a seatbelt should sit [low across the hips|across the stomach|around the neck|under the arms]",
    "the sash part of a seatbelt should cross the [middle of the shoulder|neck|upper arm|back]",
    "a seatbelt should never be [twisted|worn snugly|adjusted for height|fastened before driving]",
    "passengers aged 16 and over who do not wear a seatbelt can be fined [themselves|never|only if the driver agrees|only on motorways]",
    "the head restraint should be adjusted so the middle of it is about level with the [top of your ears|base of your neck|middle of your back|seat belt buckle]",
    "tyre pressures should be checked when the tyres are [cold|hot after a long drive|wet|flat]",
    "after a crash, you should turn off the engine of a damaged car to reduce the risk of [fire|rain damage|a flat battery|a parking fine]",
    "in first aid, the R in DRSABCD stands for [Response|Rest|Radio|Run]",
    "in first aid, the C in DRSABCD stands for [CPR|Call|Calm|Cover]",
    "a red warning light on the dashboard means you should [stop safely and check the problem|keep driving to your destination|ignore it if the car feels fine|turn up the radio]",
    "when a child restraint is fitted, it must be an [approved restraint that is correctly fitted|old second-hand seat with no label|adult seatbelt only|pillow]",
    "if you hit an unattended parked car, you must [leave your details and tell the owner or police|drive away|wait one hour then leave|only tell your insurer]",
]


def bac2(R, lv):
    who = R.choice([("a full licence and drive a car", 0.05, "under"), ("a full licence and drive a heavy truck", 0.02, "under"),
                    ("a full licence and drive a taxi", 0.0, "zero"), ("a full licence and drive a bus", 0.0, "zero"),
                    ("a learner licence", 0.0, "zero"), ("a P2 licence", 0.0, "zero")])
    v = R.choice([0.0, 0.005, 0.01, 0.015, 0.019, 0.02, 0.025, 0.03, 0.045, 0.049, 0.05, 0.055, 0.07, 0.09, 0.15])
    lim = who[1]
    ok = v == 0 if who[2] == "zero" else v < lim
    vs = "%.3f" % v
    a = "Yes, it is within the limit" if ok else "No, it is over the limit"
    w = [x for x in ["Yes, it is within the limit", "No, it is over the limit", "Yes, if you drive below 60 km/h", "Only if you eat something first"] if x != a]
    rule = {"under": "The limit for you is under %.2f." % lim, "zero": "Your limit is zero."}[who[2]]
    return item("You hold %s. Your blood alcohol concentration is %s. May you legally drive?" % (who[0], vs), a, w,
                rule + " Full licence car drivers: under 0.05; heavy vehicle drivers: under 0.02; bus, taxi, learner and P drivers: zero.")


DRINK = [("a 375 mL can of full-strength beer (4.8% alcohol)", 375, 4.8), ("a 375 mL can of mid-strength beer (3.5% alcohol)", 375, 3.5),
         ("a 375 mL can of light beer (2.7% alcohol)", 375, 2.7), ("a 285 mL glass of full-strength beer (4.8% alcohol)", 285, 4.8),
         ("a 150 mL glass of wine (13% alcohol)", 150, 13.0), ("a 100 mL glass of wine (13% alcohol)", 100, 13.0),
         ("a 30 mL nip of spirits (40% alcohol)", 30, 40.0), ("a 375 mL can of pre-mixed spirits (7% alcohol)", 375, 7.0),
         ("a 750 mL bottle of wine (13% alcohol)", 750, 13.0), ("a 425 mL schooner of full-strength beer (4.8% alcohol)", 425, 4.8)]


def std_drinks(R, lv):
    d, ml, pc = R.choice(DRINK)
    n_ = R.choice([1, 1, 2, 3])
    sd = ml / 1000.0 * pc * 0.789 * n_
    a = "About %.1f standard drinks" % sd
    w = []
    for f in (0.5, 2.0, 1.0 / (pc / 10.0) if pc > 5 else 1.6, 1.5, 0.7):
        x = "About %.1f standard drinks" % (sd * f)
        if x != a and x not in w and sd * f > 0.2:
            w.append(x)
    R.shuffle(w)
    if len(w) < 3:
        return None
    what = (d if n_ == 1 else "%d of %s" % (n_, d.replace("a ", "", 1).replace("an ", "", 1)))
    return item("About how many standard drinks are in %s?" % what, a, w[:3],
                "Standard drinks = litres × %% alcohol × 0.789 (the density of alcohol): %.3f × %s × 0.789%s ≈ %.1f." %
                (ml / 1000.0, ("%.1f" % pc).rstrip("0").rstrip("."), " × %d" % n_ if n_ > 1 else "", sd))


def microsleep2(R, lv):
    v = R.choice([50, 60, 70, 80, 90, 100, 110])
    s = R.choice([1, 2, 3, 4, 5, 6])
    mps = v / 3.6
    d = int(round(mps * s))
    w = sorted({x for x in (int(round(mps)), d * 2, int(round(v * s / 10.0)) if int(round(v * s / 10.0)) != d else d + 40, d + 25, max(5, d - 15)) if x != d})
    R.shuffle(w)
    return item("Driving at %d km/h, you have a microsleep lasting %d second%s. About how far does the car travel while you are asleep?" % (v, s, "" if s == 1 else "s"),
                "About %d metres" % d, ["About %d metres" % x for x in w[:3]],
                "Speed in m/s = km/h ÷ 3.6 = %s. Distance = %s × %d ≈ %d metres." % (("%.1f" % mps).rstrip("0").rstrip("."), ("%.1f" % mps).rstrip("0").rstrip("."), s, d))


PHONE2 = [("answer a call by tapping the phone, which is in a fixed cradle", {"L": False, "P1": False, "P2": False, "F": True}),
          ("type a destination into the navigation app while driving", {"L": False, "P1": False, "P2": False, "F": False}),
          ("scroll through social media while stopped in a queue of traffic", {"L": False, "P1": False, "P2": False, "F": False}),
          ("have a passenger send a text for you", {"L": True, "P1": True, "P2": True, "F": True}),
          ("use the phone after pulling over and parking out of traffic", {"L": True, "P1": True, "P2": True, "F": True}),
          ("take a video call with the phone in a cradle", {"L": False, "P1": False, "P2": False, "F": False}),
          ("rest the phone on your lap to read a map", {"L": False, "P1": False, "P2": False, "F": False})]


def phone2(R, lv):
    act, d = R.choice(PHONE2)
    k = R.choice(list(d))
    a, w = yn(R, d[k], "Yes", "No", ["Only if the car is moving slowly", "Only on a quiet road"])
    return item("You hold %s in NSW. May you %s?" % (LIC[k], act), a, w,
                "L, P1 and P2 drivers must not use a phone while driving, even hands-free. Full licence holders may only make calls, play audio or navigate with the phone in a fixed cradle or without touching it; texting, video and holding the phone are never allowed.")


DRUG = [("You took a cold medicine whose label says it may cause drowsiness.", "Do not drive until you know it does not affect you"),
        ("A friend offers you a lift after using cannabis at a party.", "Do not get in; find another way home"),
        ("Police signal you into a roadside drug test site.", "Pull in as directed and do the test"),
        ("Police ask you to take a breath test at a random breath testing site.", "Stop as directed and take the test"),
        ("You had three drinks at dinner and hold a full licence.", "Do not drive; take a taxi, rideshare or public transport"),
        ("You feel fine the morning after a big night of drinking.", "Remember you may still be over the limit; wait or use other transport"),
        ("Your doctor gives you a new strong painkiller.", "Ask the doctor or pharmacist whether you can drive safely"),
        ("You are on your P plates and had one small beer an hour ago.", "Do not drive; P drivers must have zero alcohol")]


def drug(R, lv):
    s, a = R.choice(DRUG)
    w = near(R, [x[1] for x in DRUG if x[1] != a] + ["Drink coffee and then drive", "Drive slowly with the windows open"], a)
    return item("%s What should you do?" % s, a, w, "Alcohol, illegal drugs and some medicines affect your driving. Police can test any driver at any time.")


TIMES = ["at 3 am", "at 2 pm", "at 10 am", "at midnight", "at 5 pm", "at 6 am"]


def fatigue2(R, lv):
    it = fatigue(R, lv)
    if " am " in it["q"] or " am and" in it["q"]:
        return None
    t = R.choice(TIMES)
    it["q"] = it["q"].replace("What should you do?", "It is now %s. What should you do?" % t[3:])
    return it


SUN = [(17, 20), (17, 45), (18, 5), (18, 30), (19, 10), (19, 50), (20, 5)]


def lights_on(R, lv):
    if R.random() < 0.5:
        h, m = R.choice(SUN)
        d = R.choice([-40, -20, -5, 10, 25, 45, 90])
        t = h * 60 + m + d
        need = d >= 0
        hh = lambda x: "%d:%02d pm" % ((x // 60) - 12, x % 60)
        q = "Sunset today is at %s. It is %s, the sky is clear and you can see well. Must your headlights be on?" % (hh(h * 60 + m), hh(t))
    else:
        h, m = R.choice([(5, 40), (6, 10), (6, 35), (7, 5)])
        d = R.choice([-50, -20, -5, 10, 30])
        t = h * 60 + m + d
        need = d < 0
        hh = lambda x: "%d:%02d am" % (x // 60, x % 60)
        q = "Sunrise today is at %s. It is %s. Must your headlights be on?" % (hh(h * 60 + m), hh(t))
    a = "Yes" if need else "No, unless visibility is poor"
    w = [x for x in ["Yes", "No, unless visibility is poor", "Only on high beam", "Only if you are on a motorway"] if x != a]
    return item(q, a, w, "Headlights must be on between sunset and sunrise, and at any time when there is not enough light to see clearly.")


HP = [("A ball bounces onto the road from between parked cars.", "Slow down and be ready to stop: a child may follow"),
      ("A bus has stopped at a bus stop on your side of the road.", "Slow down and watch for pedestrians stepping out in front of it"),
      ("Brake lights come on in several cars ahead of you.", "Check your mirrors, ease off and be ready to brake"),
      ("A parked car's driver door is starting to open.", "Slow down and move out a little if it is safe, or stop"),
      ("A car in a side street is edging forward towards your lane.", "Slow down, cover the brake and be ready to stop"),
      ("A cyclist ahead looks over their shoulder.", "Slow down; the cyclist may move out to turn or pass something"),
      ("A truck ahead is reversing into a driveway.", "Stop and wait until it has finished"),
      ("A pedestrian near a crossing is looking at their phone.", "Slow down and be ready to stop in case they step out"),
      ("An oncoming car is drifting over the centre line on a curve.", "Slow down and keep well to the left"),
      ("Children are walking home from school along the footpath.", "Slow down and watch for children running onto the road"),
      ("Traffic lights ahead have been green for a long time.", "Be ready to stop, because they may soon change"),
      ("A kangaroo is grazing beside the road at dusk.", "Slow down and be ready to stop without swerving")]


def hazard(R, lv):
    s, a = R.choice(HP)
    where = R.choice(["on a suburban street", "on a busy main road", "near a school", "on a country road", "in a shopping strip"])
    w = near(R, [x[1] for x in HP if x[1] != a] + ["Keep going at the same speed", "Sound your horn and speed up"], a)
    return item("You are driving %s. %s What is the safest action?" % (where, s), a, w,
                "Hazard perception means spotting what might happen next and acting early: slow down, make space and be ready to stop.")


SKID = [("The rear of the car slides to the left on a wet curve.", "Ease off the accelerator and steer gently where you want to go"),
        ("You brake hard and the ABS pedal starts to pulse.", "Keep firm pressure on the brake and steer around the danger"),
        ("A front tyre blows out on the highway.", "Hold the wheel firmly, ease off and slow down gradually"),
        ("Your left wheels drop off the sealed road onto gravel.", "Ease off, hold the wheel firmly and steer gently back when it is safe"),
        ("The car starts to aquaplane in heavy rain.", "Ease off the accelerator and keep the wheel straight; do not brake hard"),
        ("The bonnet suddenly flies up and blocks your view.", "Look through the gap or out of the side window, slow down and pull over")]


def skid(R, lv):
    s, a = R.choice(SKID)
    v = R.choice([60, 80, 100, 110])
    w = near(R, [x[1] for x in SKID if x[1] != a] + ["Brake as hard as you can and steer sharply", "Speed up to regain control"], a)
    return item("You are driving at about %d km/h. %s What should you do?" % (v, s), a, w,
                "Sudden braking or steering makes a loss of control worse. Stay calm, ease off and steer smoothly.")


def dip2(R, lv):
    it = dip(R, lv)
    where = R.choice(["on a dark country road", "on an unlit highway", "on a winding road in the hills"])
    it["q"] = it["q"].replace("You are driving at night on high beam.", "You are driving at night %s on high beam." % where)
    return it


AGES = [(2, "months"), (4, "months"), (5, "months"), (7, "months"), (10, "months"), (1, "year"), (18, "months"), (2, "years"), (3, "years"),
        (4, "years"), (5, "years"), (6, "years"), (7, "years"), (9, "years"), (11, "years")]


def restraint2(R, lv):
    n_, u = R.choice(AGES)
    m = n_ if u == "months" else n_ * 12
    opts = [("a rearward-facing child restraint", m < 48), ("a forward-facing child restraint with an inbuilt harness", 6 <= m < 96),
            ("a booster seat with a properly fitted adult seatbelt", m >= 48), ("an adult seatbelt shared with another passenger", False),
            ("an adult's lap, held tightly", False)]
    good = [o for o, ok in opts if ok]
    bad = [o for o, ok in opts if not ok]
    if not good or len(bad) < 3:
        return None
    a = R.choice(good)
    w = R.sample(bad, 3)
    age = "%d %s" % (n_, u if n_ != 1 else u.rstrip("s"))
    return item("Which of these may a child aged %s travel in?" % age, cap(a), [cap(x) for x in w],
                "Under 6 months: rearward-facing. 6 months to under 4: rearward or forward-facing with a harness. 4 to under 7: forward-facing with a harness or a booster seat. 7 and older: a booster seat or an adult seatbelt that fits.")


FAM = [("All the back seats are taken by younger children in child restraints.", True), ("The back seat is empty.", False),
       ("One back seat is free.", False), ("The back seats are taken by adults.", False), ("Your car has only one row of seats.", "onerow")]


def front2(R, lv):
    n_ = R.choice([1, 2, 3, 4, 5, 6, 7, 8, 10, 13])
    s, full = R.choice(FAM)
    if full == "onerow":
        ok, why = True, "In a vehicle with only one row of seats, a child may travel in the front in the right restraint for their age."
    elif n_ < 4:
        ok, why = False, "Children under 4 must not sit in the front row of a vehicle with two or more rows."
    elif n_ < 7:
        ok = full is True
        why = "Children aged 4 to 7 may sit in the front row only if all other seats are taken by children younger than 7."
    else:
        ok, why = True, "From age 7 a child may sit in the front row in a suitable restraint or seatbelt (the back seat is still safer)."
    a, w = yn(R, ok, "Yes, in the right restraint for their age", "No", ["Only if the airbag is switched off", "Only on short trips"])
    return item("May a %d-year-old travel in the front passenger seat? %s" % (n_, s), a, w, why)


def fined(R, lv):
    age = R.choice([3, 8, 12, 14, 15, 16, 17, 19, 35, 70])
    seat = R.choice(["in the back seat", "in the front passenger seat"])
    if age < 16:
        a, why = "The driver", "The driver is responsible for making sure passengers under 16 are restrained."
    else:
        a, why = "The passenger", "Passengers aged 16 and over are responsible for wearing their own seatbelt."
    w = [x for x in ["The driver", "The passenger", "The owner of the car only", "No one; seatbelts are optional in the back"] if x != a]
    return item("A %d-year-old passenger %s is not wearing a seatbelt. Who can be fined?" % (age, seat), a, w, why)


DRSABCD = ["Danger", "Response", "Send for help", "Airway", "Breathing", "CPR", "Defibrillation"]


def first_aid(R, lv):
    i = R.randrange(6)
    a = DRSABCD[i + 1]
    w = [x for x in DRSABCD if x not in (a, DRSABCD[i])]
    R.shuffle(w)
    if R.random() < 0.5:
        return item("In the DRSABCD first-aid plan, what comes straight after <b>%s</b>?" % DRSABCD[i], a, w[:3],
                    "The order is Danger, Response, Send for help, Airway, Breathing, CPR, Defibrillation.")
    L = "DRSABCD"[i + 1]
    return item("In the first-aid plan DRSABCD, what does the letter <b>%s</b> (letter %d) stand for?" % (L, i + 2), a, w[:3],
                "D = Danger, R = Response, S = Send for help, A = Airway, B = Breathing, C = CPR, D = Defibrillation.")


BREAK = [("Your car breaks down on a motorway with a wide shoulder.", "Pull onto the shoulder, put on hazard lights and get everyone out on the side away from traffic"),
         ("Your car stops in a traffic lane and will not restart.", "Turn on hazard lights, stay buckled in if it is unsafe to get out, and call for help"),
         ("You have a flat tyre on a busy road.", "Drive slowly to a safe place off the road before changing it"),
         ("Your car breaks down at night on a country road.", "Move off the road, use hazard lights and a warning triangle if you have one"),
         ("Smoke starts coming from under the bonnet.", "Pull over, turn off the engine and get everyone out and well away"),
         ("Your car stalls on a railway level crossing and a train is coming.", "Get everyone out and away from the tracks at once")]


def breakdown(R, lv):
    s, a = R.choice(BREAK)
    w = near(R, [x[1] for x in BREAK if x[1] != a] + ["Stay in the car with the engine running", "Stand behind the car to wave traffic past"], a)
    return item("%s What should you do?" % s, a, w, "Get the vehicle and people away from traffic, make the vehicle easy to see and call for help.")


BELT = [("The lap belt sits low across your hips.", True), ("The sash belt crosses the middle of your shoulder.", True),
        ("The belt is twisted.", False), ("The sash belt is under your arm.", False), ("The lap belt is across your stomach.", False),
        ("The sash belt rubs against your neck.", False), ("The belt is snug with no slack.", True), ("Two children share one seatbelt.", False)]


def belt(R, lv):
    s, ok = R.choice(BELT)
    a, w = yn(R, ok, "Yes, that is correct", "No, it should be fixed", ["It does not matter on short trips", "Only children need to worry about it"])
    return item("You check how a seatbelt is worn. %s Is that correct?" % s, a, w,
                "A seatbelt should be snug and not twisted, with the lap part low across the hips and the sash across the middle of the shoulder and chest. One person per belt.")


def police2(R, lv):
    it = police(R, lv)
    where = R.choice(["at an intersection", "in a car park", "on a highway", "on a quiet street"])
    it["q"] = it["q"].replace("You have had a crash.", "You have had a crash %s." % where)
    return it


CHECKS = [("before a long trip", "Check tyres, lights, wipers, oil and coolant"), ("when a red oil warning light comes on", "Stop safely and turn off the engine"),
          ("when your tyres look a little flat", "Check and adjust the pressure when the tyres are cold"),
          ("before driving a car you have not driven before", "Adjust the seat, head restraint and mirrors first"),
          ("when your windscreen is cracked across your view", "Have it repaired before driving"),
          ("when a brake light is not working", "Have it fixed before driving at night or in traffic")]


def checks(R, lv):
    s, a = R.choice(CHECKS)
    w = near(R, [x[1] for x in CHECKS if x[1] != a] + ["Ignore it until your next service", "Drive faster to get it home"], a)
    return item("What should you do %s?" % s, a, w, "A roadworthy car is safer: keep tyres, lights, brakes and windows in good order.")



def restraint_not(R, lv):
    n_, u = R.choice(AGES)
    m = n_ if u == "months" else n_ * 12
    opts = [("a rearward-facing child restraint", m < 48), ("a forward-facing child restraint with an inbuilt harness", 6 <= m < 96),
            ("a booster seat with a properly fitted adult seatbelt", m >= 48), ("an adult seatbelt that fits properly", m >= 84)]
    good = [o for o, ok in opts if ok]
    bad = [o for o, ok in opts if not ok] + ["an adult's lap, held tightly", "an adult seatbelt shared with another child"]
    if len(good) < 2:
        good += ["an approved restraint that suits the child's age and size"]
    if len(good) < 3:
        good += ["an approved restraint that is correctly fitted"]
    a = R.choice(bad)
    w = R.sample(good, 3)
    age = "%d %s" % (n_, u if n_ != 1 else u.rstrip("s"))
    return item("Which of these is NOT allowed for a child aged %s?" % age, cap(a), [cap(x) for x in w],
                "Children must always be in an approved restraint for their age: rearward-facing under 6 months, a harness from 6 months, a harness or booster from 4, and a booster or adult belt that fits from 7. Never on a lap or sharing a belt.")


KIDP = [(2, 5), (3, 6), (5, 9), (4, 8), (1, 6), (6, 10), (2, 8), (5, 5), (3, 12)]


def arrange(R, lv):
    a1, a2 = R.choice(KIDP)
    front = R.choice([a1, a2])
    back = a2 if front == a1 else a1
    ok = front >= 7 or (4 <= front < 7 and back < front and back < 7 and False)
    if front < 4:
        why = "Children under 4 must not sit in the front row of a car with two or more rows."
    elif front < 7:
        why = "A child aged 4 to 7 may sit in the front only if all the back seats are taken by younger children; here a back seat is free."
    else:
        why = "A child aged 7 or older may sit in the front in a suitable restraint or seatbelt."
    a, w = yn(R, ok, "Yes", "No", ["Only if the airbag is turned off", "Only on trips shorter than 10 km"])
    return item("Your five-seat car has two rows. You put your %d-year-old in the front passenger seat and your %d-year-old in the back (three back seats, the rest empty). Is that allowed?" % (front, back),
                a, w, why)


REQ = ["your name and address", "the name and address of the vehicle's owner", "the vehicle's registration number", "an explanation of how the crash happened, if asked by police"]
NOT = ["your bank account details", "your phone's passcode", "your date of birth and star sign", "your employer's name", "your licence card to keep", "your insurance policy password"]


def details_not(R, lv):
    a = R.choice(NOT)
    w = R.sample(REQ, 3)
    return item("After a crash, which of these do you NOT have to give the other driver?", cap(a), [cap(x) for x in w],
                "You must give your name and address, the owner's name and address and the registration number (and information to police if they ask).")


CTX = [" You are on a busy highway.", " It is night.", " It is raining.", " You are on a quiet country road.", ""]


def ctx(f):
    def g(R, lv):
        it = f(R, lv)
        if not it:
            return None
        c = R.choice(CTX)
        if c:
            it["q"] = it["q"].replace(" What should you do?", c + " What should you do?").replace(" Is that correct?", c + " Is that correct?").replace(" Should you use", c + " Should you use")
        return it
    return g



CRASH_TF += [
    "airbags are designed to work together with [seatbelts|open windows|loose luggage|a child held on a lap]",
    "a rearward-facing child restraint must not be placed in front of an [active airbag|open window|empty seat|armrest]",
    "loose objects in a car can [become dangerous in a crash|make the car safer|reduce stopping distance|protect passengers]",
    "after a crash you should [warn other traffic and switch on hazard lights|leave the cars in the lane with no lights|stand in the traffic lane|turn off all lights]",
    "do not move an injured person unless they are in [immediate danger|the back seat|a comfortable position|the shade]",
    "a child aged 7 or older should use a booster seat until the adult seatbelt [fits properly|is clean|is new|is twisted]",
    "when you hit an animal that is badly hurt, you should [not approach a large animal and call for help|try to pick it up|leave it in the lane|feed it]",
    "a tyre with a bulge or cut in the side wall [must be replaced|is safe if inflated|is legal on country roads|is fine for short trips]",
    "you should check your tyre pressures [at least once a month|only once a year|only when a tyre looks flat|only every ten years]",
    "warning triangles should be placed [well behind the broken-down vehicle|on the roof of the car|next to the driver's door|in front of the car only]",
    "if your car catches fire you should [get everyone out and stay well away|open the bonnet to look|keep driving to a service station|stay inside]",
    "the driver of a vehicle involved in a crash must [stop and give help if needed|drive to the police station first|only stop if they caused it|wait until the next day to report it]",
]
HAZ_TF += [
    "you should be able to stop [within the distance you can see to be clear|only after you see the hazard|within 1 metre|at any speed]",
    "at night your low beam lets you see only about [100 metres|1 kilometre|10 metres|500 metres] ahead",
    "in fog you should drive at a speed that lets you [stop within the distance you can see|keep up with other traffic|use cruise control|stay at the limit]",
    "cruise control should not be used on [wet or slippery roads|dry motorways|straight highways|sunny days]",
    "when a large truck passes you, its wind can [push your car sideways|pull you to a stop|turn off your lights|switch on your wipers]",
    "on an unsealed road, dust from other vehicles can [hide oncoming traffic|make the road safer|improve grip|stop animals crossing]",
    "a wet road after a long dry spell can be slippery because of [oil and rubber on the surface|cold air|sunlight|street lights]",
    "when your view is blocked by a hill crest, you should [slow down and keep left|overtake quickly|drive in the centre|use high beam in daylight]",
]


def see_stop(R, lv):
    see = R.choice([30, 40, 50, 60, 80, 100, 120, 150])
    v = R.choice([40, 50, 60, 70, 80, 90, 100])
    stop = {40: 26, 50: 35, 60: 45, 70: 56, 80: 69, 90: 83, 100: 98}[v]
    ok = stop <= see
    why_ = R.choice(["thick fog", "heavy rain", "darkness on low beam", "smoke"])
    a = "Yes" if ok else "No, slow down until you can stop within %d metres" % see
    w = [x for x in ["Yes", "No, slow down until you can stop within %d metres" % see, "Yes, if you use high beam", "No, you should speed up to get through"] if x != a]
    return item("Because of %s you can see only %d metres ahead. At %d km/h your car needs about %d metres to stop. Is your speed safe?" % (why_, see, v, stop), a, w,
                "You must always be able to stop within the distance you can see to be clear. %d metres to stop %s %d metres of view." % (stop, "fits within" if ok else "is more than", see))


def next_day(R, lv):
    n_ = R.choice([3, 4, 5, 6, 8, 10, 12])
    end = R.choice([21, 22, 23, 24, 25])
    at = R.choice([6, 7, 8, 9])
    el = at + 24 - end
    lic = R.choice(["a full licence", "a P2 licence", "a learner licence"])
    left = n_ - el
    if left > 0:
        a = "No, there may still be alcohol in your blood"
    elif lic != "a full licence":
        a = "It may be clear, but to be sure you should not drive until much later"
    else:
        a = "Probably, but if you feel unwell or unsure, do not drive"
    opts = ["No, there may still be alcohol in your blood", "It may be clear, but to be sure you should not drive until much later",
            "Probably, but if you feel unwell or unsure, do not drive", "Yes, sleep removes all alcohol", "Yes, a strong coffee will fix it"]
    w = [x for x in opts if x != a]
    R.shuffle(w)
    et = "%d %s" % ((end - 1) % 12 + 1, "pm" if end < 24 else "am")
    return item("You hold %s. You finished %d standard drinks at %s and want to drive at %d am the next morning. Is it safe to drive?" % (lic, n_, et, at), a, w[:3],
                "The body removes only about one standard drink an hour, and sleep does not speed it up. %d drinks need about %d hours; you have had %d." % (n_, n_, el))



HZL = [("Your car has broken down and is stopped in a traffic lane.", True), ("You are driving slowly in heavy rain.", False),
       ("You are parked legally in a parking bay to buy a coffee.", False), ("You have stopped at a crash scene on the shoulder of a highway.", True),
       ("You are double parked to drop off a friend.", False), ("You are being towed after a breakdown.", True), ("You are lost and driving slowly looking for a street.", False),
       ("Traffic ahead on the motorway has suddenly stopped and you are braking hard.", True)]


def hazard_lights(R, lv):
    s, ok = R.choice(HZL)
    a, w = yn(R, ok, "Yes", "No", ["Only at night", "Only on country roads"])
    return item("%s Should you use your hazard warning lights?" % s, a, w,
                "Use hazard lights when your vehicle is stopped and is a hazard or obstruction, when it is being towed, or to warn of a sudden stop ahead on a fast road. Do not use them as a parking excuse.")


UNITS = [
    U("licences-and-demerit-points", 1, "Learner and P Licences, Log Books and Demerit Points", "Licences and Demerit Points",
      "NSW Driver Knowledge Test (DKT) practice on the graduated licensing scheme: learner and P licence conditions, log book hours, plates, speed limits, passengers and demerit points, with answers.",
      "L and P1: 4 points. P2: 7. Full: 13", "Learner and P licence conditions, 120 log book hours, L and P plates, zero alcohol, phone bans, passenger rules and demerit point limits.",
      "The NSW graduated licensing scheme for car drivers",
      ["Learners (16+) need <b>120 hours</b> in the log book, including <b>20 at night</b>, and at least <b>10 months</b> on L plates if under 25.",
       "P1: red plates, <b>90 km/h</b>, <b>4 points</b>. P2: green plates, <b>100 km/h</b>, <b>7 points</b>. L, P1 and P2: <b>zero alcohol</b> and <b>no phone</b>.",
       "P1 drivers under 25: only <b>one passenger under 21</b> between 11 pm and 5 am."],
      [("You hold a P2 licence with 4 demerit points and are caught not wearing a seatbelt (3 points). What happens?",
        ["4 + 3 = 7 points", "The P2 limit is 7"], "The licence is suspended")],
      ["Thinking P2 drivers may drive at 110 km/h.", "Thinking hands-free calls are allowed on P plates.", "Forgetting the P1 passenger rule late at night."],
      [("What are the steps to a full licence in NSW?", "Pass the DKT for an L licence, log 120 hours, pass the Hazard Perception Test and driving test for P1, hold P1 for 12 months, then P2 for 24 months."),
       ("Do lessons with a driving instructor count in the log book?", "Yes. Each of the first 10 hours with a driving instructor counts as 3 hours, and the Safer Drivers Course adds 20 hours.")],
      dict(qa=LIC_QA, tf=LIC_TF, topic="licences and demerit points"),
      [(30, lic_rule), (16, timeline), (30, points), (24, p1_night), (16, logbook)]),
    U("alcohol-drugs-fatigue-and-distraction", 2, "Alcohol, Drugs, Fatigue and Mobile Phones", "Alcohol, Fatigue and Phones",
      "NSW Driver Knowledge Test (DKT) practice on alcohol limits, standard drinks, drug testing, medicines, fatigue and microsleeps, and mobile phone rules, with answers.",
      "New drivers: zero alcohol, no phone", "BAC limits, standard drinks, random breath and drug testing, medicines, fatigue and microsleeps, breaks, and mobile phone rules.",
      "Driving under the influence, fatigue and distraction",
      ["Full licence: BAC <b>under 0.05</b>. L, P1 and P2: <b>zero</b>. The body clears about <b>one standard drink an hour</b>, and only time helps.",
       "Take a break <b>every two hours</b>. Yawning, sore eyes and drifting mean <b>stop and rest</b>: only sleep cures fatigue.",
       "L, P1 and P2: <b>no phone at all</b>. Full licence: only in a cradle or without touching it, and <b>never for texts or video</b>."],
      [("You have a 3-second microsleep at 90 km/h (25 m/s). How far does the car go with no one in control?", ["25 m/s × 3 s"], "About 75 metres")],
      ["Thinking coffee or a shower sobers you up.", "Reading a text at a red light.", "Pushing on when tired to get home sooner."],
      [("Can I have one drink if I am on my P plates?", "No. L, P1 and P2 drivers must have a zero blood alcohol concentration."),
       ("Is it legal to use my phone for navigation?", "Only full licence holders, with the phone in a commercially made cradle fixed to the car, or used without touching it.")],
      dict(qa=ALC_QA, tf=ALC_TF, topic="alcohol, fatigue and distraction"),
      [(14, bac), (20, bac2), (12, drinks), (24, std_drinks), (8, microsleep), (16, microsleep2), (6, fatigue), (10, fatigue2), (12, phone), (14, phone2), (12, drug), (14, next_day)]),
    U("hazards-weather-and-night-driving", 3, "Hazards, Weather, Night Driving and Country Roads", "Hazards and Night Driving",
      "NSW Driver Knowledge Test (DKT) practice on hazard perception, headlights and high beam, fog, rain and floods, skids and blowouts, gravel, animals and road trains, with answers.",
      "Dip high beam within 200 metres", "Headlights and high beam, fog lights, rain and aquaplaning, floods, skids, blowouts and ABS, glare, gravel, animals and road trains.",
      "Recognising hazards and driving in poor conditions",
      ["Use headlights from <b>sunset to sunrise</b> and in poor visibility. Dip high beam within <b>200 m</b> of vehicles ahead or coming towards you.",
       "In rain, leave <b>4 seconds or more</b>. If a road is flooded, <b>forget it</b>: as little as 15 cm of flowing water can float a car.",
       "In a skid, <b>ease off and steer</b> where you want to go. With ABS, <b>press hard and hold</b>."],
      [("You are on high beam and an oncoming car is 150 metres away. What do you do?", ["The rule is 200 metres", "150 is less than 200"], "Dip to low beam now")],
      ["Keeping high beam on until the oncoming car is close.", "Driving into floodwater that looks shallow.", "Braking hard when aquaplaning."],
      [("When should I use hazard lights?", "When your stopped vehicle is a danger or obstruction to other traffic, for example after a breakdown."),
       ("What should I do if an animal runs onto the road?", "Brake firmly in a straight line. Swerving at speed can cause a rollover or a head-on crash.")],
      dict(qa=HAZ_QA, tf=HAZ_TF, topic="hazards and night driving"),
      [(12, dip), (16, dip2), (20, weather), (8, flood), (8, overtake_rt), (24, lights_on), (24, hazard), (12, skid), (20, see_stop)]),
    U("seatbelts-children-and-crashes", 4, "Seatbelts, Child Restraints, Crashes and Breakdowns", "Seatbelts and Crashes",
      "NSW Driver Knowledge Test (DKT) practice on seatbelts, child restraints by age, front-seat rules for children, what to do after a crash, first aid, breakdowns and tyres, with answers.",
      "Drivers answer for passengers under 16", "Seatbelts, child restraints from birth to age 7, children in the front seat, crash steps, calling police, DRSABCD, breakdowns, tyres and green slips.",
      "Restraining passengers and what to do after a crash or breakdown",
      ["The driver is responsible for passengers <b>under 16</b>. Under 6 months: <b>rearward-facing</b>. 4 to 7: forward-facing with a harness or a <b>booster seat</b>.",
       "Children <b>under 4</b> must not sit in the front row of a car with two or more rows.",
       "After a crash: stop, make it safe, help the injured, call <b>000</b>, and exchange details."],
      [("A 5-year-old is travelling in your car and the back seat is empty. Where and how should the child sit?",
        ["Aged 4 to 7: harness or booster seat", "The back seat is free"], "In the back seat, in a forward-facing restraint or booster seat")],
      ["Letting a child under 4 sit in the front.", "Leaving the scene of a crash before exchanging details.", "Driving on tyres with less than 1.5 mm of tread."],
      [("Who gets fined if a 14-year-old passenger is not wearing a seatbelt?", "The driver. Drivers are responsible for passengers under 16."),
       ("Do I have to call the police after every crash?", "No, but you must call them if anyone is hurt or killed, if a driver does not stop or exchange details, or if a driver seems affected by alcohol or drugs.")],
      dict(qa=CRASH_QA, tf=CRASH_TF, topic="seatbelts and crashes"),
      [(10, restraint), (20, restraint2), (8, front_seat), (20, front2), (16, fined), (6, crash_order), (8, tread), (6, police), (10, police2), (14, first_aid), (12, ctx(breakdown)), (10, ctx(belt)), (8, checks), (14, restraint_not), (12, arrange), (8, details_not), (10, hazard_lights)]),
]
