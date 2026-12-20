# -*- coding: utf-8 -*-
"""Irish Driver Theory Test practice, part 3: learner permits and penalty points, alcohol and distraction, hazards, seatbelts and collisions (drv.py ie safe-driving)."""
import drv
from sci_common import item
from us_dmv import near, cap
from au_drv_d3 import microsleep, microsleep2, skid, see_stop, belt, checks, yn


def U(*a, **k):
    return drv.U("ie", *a, **k)


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


# ================================================================ learner permits, novices and penalty points
LIC_QA = [
    ("What must you pass before you can apply for your first learner permit?", "The Driver Theory Test", ["The practical driving test", "An eyesight test at a Garda station", "Nothing; you can apply at once"],
     "You must pass the Driver Theory Test before you apply for your first learner permit."),
    ("What is the minimum age for a car (category B) learner permit?", "17", ["16", "18", "21"], "You must be at least 17 to hold a learner permit for a car."),
    ("Who may accompany a learner driver in a car?", "A person who has held a full licence for cars for at least two years", ["Anyone over 17", "Any person with a learner permit", "Any person with a novice licence"],
     "The accompanying driver must hold a full licence in the same category and have held it for more than two years."),
    ("What must a learner driver display on the car?", "L-plates on the front and rear", ["N-plates on the front only", "Nothing, if accompanied", "A sign in the back window only"],
     "Learner drivers must display L-plates front and rear at all times when driving."),
    ("Where may a learner permit holder not drive?", "On motorways", ["On national roads", "In towns", "On regional roads"], "Learner drivers are not allowed on motorways."),
    ("How many Essential Driver Training (EDT) lessons must a first-time car learner complete before the driving test?", "12", ["6", "10", "20"],
     "First-time car learners must complete 12 EDT lessons with an Approved Driving Instructor (ADI)."),
    ("How long must you hold your first learner permit before you can take the driving test?", "At least six months", ["At least one month", "At least two years", "At least one year"],
     "The six-month rule: you must hold your first learner permit for at least six months and finish your EDT before taking the test."),
    ("What is a novice driver?", "A driver in the first two years after getting a first full licence", ["Any driver under 25", "A learner on a second permit", "A driver with penalty points"],
     "For two years after you get your first full licence, you are a novice driver."),
    ("What must a novice driver display?", "N-plates on the front and rear", ["L-plates", "A green L-plate", "Nothing"],
     "Novice drivers must display N-plates front and rear for two years."),
    ("How many penalty points lead to a six-month driving ban for a fully licensed driver?", "12 points within three years", ["6 points within one year", "20 points within five years", "10 points within two years"],
     "A fully licensed driver who builds up 12 penalty points within three years is disqualified for six months."),
    ("How many penalty points lead to a six-month ban for a learner or novice driver?", "7 points", ["12 points", "3 points", "10 points"],
     "Learner and novice drivers are disqualified for six months at 7 penalty points."),
    ("How long do penalty points stay on your record?", "Three years", ["One year", "Five years", "For life"], "Penalty points stay on your licence record for three years."),
    ("What can happen if a learner drives unaccompanied?", "The Gardaí can seize the car, and the owner who allowed it can also be prosecuted",
     ["Nothing, if the learner has passed the theory test", "Only a warning letter", "The learner gets an extra lesson"],
     "Under the 'Clancy Amendment', a car driven by an unaccompanied learner can be seized, and the owner can be prosecuted."),
    ("May a learner driver tow a trailer?", "No", ["Yes, if it is small", "Yes, on regional roads", "Yes, with L-plates on the trailer"],
     "A learner permit for a car does not allow you to tow a trailer."),
    ("What happens from 1 November 2026 if you want a third or fourth learner permit?", "You must have taken a driving test within the previous two years",
     ["You must take the theory test again first", "Nothing changes; you can renew freely", "You must pay double the fee"],
     "From 1 November 2026, a third or fourth learner permit is issued only if you sat a driving test in the previous two years. After seven years as a learner you must start again."),
    ("Which car must you have before you drive on a public road?", "A car that is taxed, insured and has a valid NCT certificate if it needs one",
     ["Any car you can start", "A car with a full tank", "A car that is less than ten years old"],
     "It is against the law to drive without insurance. Cars also need motor tax and, when old enough, a National Car Test (NCT) certificate."),
    ("When does a car first need an NCT?", "When it is four years old", ["When it is one year old", "When it is ten years old", "Never, if it passes a service"],
     "Cars need their first NCT at four years old, then every two years until ten years old, and every year after that."),
    ("Which document must a learner carry when driving?", "Their learner permit", ["Their birth certificate", "Their passport", "Their school ID"], "You must carry your learner permit and show it to a Garda if asked."),
]
LIC_TF = [
    "you must pass the [Driver Theory Test|practical driving test|eyesight test only|first aid course] before you apply for your first learner permit",
    "the minimum age for a car learner permit is [17|16|18|21]",
    "an accompanying driver must have held a full licence for at least [two years|six months|ten years|one year]",
    "learner drivers must display [L-plates|N-plates|R-plates|no plates] on the front and rear",
    "learner permit holders must not drive on [motorways|national roads|regional roads|roads in towns]",
    "first-time car learners must complete [12|6|20|4] EDT lessons",
    "you must hold your first learner permit for at least [six months|one month|one year|two years] before the driving test",
    "novice drivers must display N-plates for [two years|six months|one year|five years]",
    "a fully licensed driver is disqualified at [12|7|6|20] penalty points within three years",
    "learner and novice drivers are disqualified at [7|12|3|10] penalty points",
    "penalty points stay on your record for [three years|one year|five years|ten years]",
    "a car driven by an unaccompanied learner can be [seized by the Gardaí|parked for free|driven on motorways|used as a taxi]",
    "a learner permit for a car [does not allow you to tow a trailer|allows any trailer|allows a trailer at night only|allows a caravan]",
    "a car first needs an NCT when it is [four years old|one year old|ten years old|six months old]",
    "it is against the law to drive a car without [insurance|a sunroof|air conditioning|a sat nav]",
]


STAGE = [("a learner permit", "L"), ("a novice licence", "N"), ("a full licence held for five years", "F")]
SIT = [("drive alone to work", {"L": False, "N": True, "F": True}),
       ("drive on a motorway", {"L": False, "N": True, "F": True}),
       ("accompany a learner driver", {"L": False, "N": False, "F": True}),
       ("tow a small trailer", {"L": False, "N": True, "F": True}),
       ("drive a car without displaying L- or N-plates", {"L": False, "N": False, "F": True}),
       ("drive on a national road with a qualified accompanying driver", {"L": True, "N": True, "F": True})]


def lic_rule(R, lv):
    nm, k = R.choice(STAGE)
    act, ok = R.choice(SIT)
    a, w = yn(R, ok[k], "Yes", "No", ["Only at night", "Only with a passenger over 25"])
    why = {"L": "A learner must be accompanied by a qualified driver, display L-plates, stay off motorways and not tow a trailer.",
           "N": "A novice may drive alone and on motorways, but must display N-plates for two years and cannot accompany a learner.",
           "F": "An experienced full licence holder may do this, and may accompany a learner after holding the licence for more than two years."}[k]
    return item("You hold %s. May you %s?" % (nm, act), a, w, why)


OFF = [("speeding", 3), ("holding a mobile phone while driving", 3), ("not wearing a seatbelt", 3), ("not having a child properly restrained", 3),
       ("speeding at 20 km/h over the limit", 3), ("driving on a motorway hard shoulder without reason", 1)]
DRV_T = [("a learner driver", 7), ("a novice driver", 7), ("a fully licensed driver with four years' experience", 12), ("a fully licensed driver with ten years' experience", 12)]


def points(R, lv):
    who, lim = R.choice(DRV_T)
    have = R.choice([0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11])
    off, p = R.choice(OFF[:5])
    if have >= lim:
        return None
    tot = have + p
    ban = tot >= lim
    a = "Yes, a six-month disqualification" if ban else "No, but the points stay for three years"
    w = [x for x in ["Yes, a six-month disqualification", "No, but the points stay for three years", "Yes, a one-month disqualification", "No, points do not apply to this offence"] if x != a]
    return item("You are %s with %d penalty point%s. You pay a fixed charge for %s, which adds 3 points. Will you be disqualified?" % (who, have, "" if have == 1 else "s", off), a, w,
                "%d + 3 = %d points. The limit for %s is %d points within three years, which brings a six-month ban." % (have, tot, "learners and novices" if lim == 7 else "fully licensed drivers", lim))


WHO = ["your mother", "your father", "your aunt", "your uncle", "your older sister", "your older brother", "a family friend", "your grandmother", "your neighbour", "your cousin"]


def accompany(R, lv):
    who = R.choice(WHO)
    yrs = R.choice([0.5, 1, 1.5, 2.5, 3, 5, 10, 20])
    kind = R.choice(["a full car licence", "a full car licence", "a learner permit", "a full motorcycle licence only"])
    ok = kind == "a full car licence" and yrs > 2
    ys = ("%.1f" % yrs).rstrip("0").rstrip(".")
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only on regional roads", "Only if an instructor is also in the car"] if x != a]
    why = "The accompanying driver must hold a full licence for the same category (cars) and must have held it for more than two years."
    return item("%s has held %s for %s year%s. May %s accompany you while you drive on your car learner permit?" % (cap(who), kind, ys, "" if yrs == 1 else "s", who), a, w, why)


def six_month(R, lv):
    m = R.randrange(12)
    y = R.choice([2026, 2027])
    em = (m + 6) % 12
    ey = y + (1 if m + 6 >= 12 else 0)
    a = "%s %d" % (MONTHS[em], ey)
    w = ["%s %d" % (MONTHS[(m + k) % 12], y + (1 if m + k >= 12 else 0)) for k in (3, 12, 1)]
    if len(set(w + [a])) < 4:
        return None
    return item("You got your first car learner permit in %s %d and you have finished all 12 EDT lessons. What is the earliest month you can take the driving test?" % (MONTHS[m], y),
                a, w, "You must hold your first learner permit for at least six months: %s %d + 6 months = %s." % (MONTHS[m], y, a))


def n_plate(R, lv):
    m = R.randrange(12)
    y = R.choice([2025, 2026, 2027])
    a = "Until %s %d" % (MONTHS[m], y + 2)
    w = ["Until %s %d" % (MONTHS[m], y + k) for k in (1, 3)] + ["Until %s %d" % (MONTHS[(m + 6) % 12], y + (1 if m + 6 >= 12 else 0))]
    return item("You got your first full driving licence in %s %d. Until when must you display N-plates?" % (MONTHS[m], y), a, w,
                "Novice drivers must display N-plates for two years from when the first full licence is issued.")


def nct(R, lv):
    age = R.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16])
    if age < 4:
        a = "It does not need an NCT yet; the first test is at four years old"
    elif age < 10:
        a = "Every two years"
    else:
        a = "Every year"
    w = [x for x in ["It does not need an NCT yet; the first test is at four years old", "Every two years", "Every year", "Only when you sell it"] if x != a]
    return item("Your car is %d year%s old. How often does it need an NCT (National Car Test)?" % (age, "" if age == 1 else "s"), a, w,
                "Cars need their first NCT at four years old, then every two years until ten years old, then every year.")


SPEEDING = [(5, 3), (10, 3), (15, 3), (20, 3), (25, 3)]


def ban_count(R, lv):
    who, lim = R.choice(DRV_T)
    n_ = R.choice([1, 2, 3, 4])
    have = R.choice([0, 1, 2, 3])
    tot = have + 3 * n_
    ban = tot >= lim
    a = "Yes" if ban else "No"
    w = [x for x in ["Yes", "No", "Only if the offences were on the same day", "Only if the offences were on motorways"] if x != a]
    return item("You are %s with %d penalty point%s. Within the next two years you get %d more speeding fixed charges (3 points each). Will you reach the disqualification limit?" %
                (who, have, "" if have == 1 else "s", n_), a, w,
                "%d + 3 × %d = %d points. The limit is %d points for %s." % (have, n_, tot, lim, "learners and novices" if lim == 7 else "fully licensed drivers"))


# ================================================================ alcohol, drugs, fatigue and distraction
ALC_QA = [
    ("What is the drink driving limit for a fully licensed (non-professional) driver?", "50 mg of alcohol per 100 ml of blood", ["80 mg per 100 ml", "20 mg per 100 ml", "100 mg per 100 ml"],
     "Most drivers must be under 50 mg of alcohol per 100 ml of blood."),
    ("What is the drink driving limit for learner, novice and professional drivers?", "20 mg of alcohol per 100 ml of blood", ["50 mg per 100 ml", "80 mg per 100 ml", "Zero, by law"],
     "Specified drivers (learner, novice and professional) have a lower limit of 20 mg per 100 ml of blood, which in practice means do not drink at all before driving."),
    ("What is the safest amount of alcohol to drink before driving?", "None", ["Two drinks", "One pint", "As much as you like if you eat food"],
     "Even small amounts of alcohol slow your reactions. Never drink and drive."),
    ("How can you get alcohol out of your body faster?", "You cannot; only time removes it", ["Drink strong coffee", "Take a cold shower", "Eat a big meal"],
     "Coffee, cold showers and food do not speed it up. Your liver removes alcohol slowly."),
    ("You drank a lot last night. Is it safe to drive first thing this morning?", "Not necessarily; you may still be over the limit", ["Yes, after any sleep", "Yes, if you feel fine", "Yes, if you drink water"],
     "Alcohol can stay in your blood well into the next morning. Wait or use other transport."),
    ("Which drugs can the Gardaí test for at the roadside?", "Drugs such as cannabis, cocaine, opiates and benzodiazepines", ["Only alcohol", "Only illegal drugs sold abroad", "No drugs at all"],
     "Gardaí can carry out roadside oral fluid tests for drugs. Driving while impaired by drugs is an offence."),
    ("How can you tell if a medicine may affect your driving?", "Read the label and ask your doctor or pharmacist", ["You cannot; all medicines are safe", "Only by driving to see", "Only if it is a liquid"],
     "Some medicines cause drowsiness or slow reactions. Check before you drive."),
    ("What should you do if you feel sleepy while driving?", "Stop in a safe place, drink a caffeine drink and take a 15-minute nap", ["Open the window and keep going", "Turn up the radio", "Drive faster to get home sooner"],
     "The RSA advises: stop, sip a caffeine drink, then sleep for about 15 minutes. Fresh air and music do not cure tiredness."),
    ("How often should you take a break on a long journey?", "At least every two hours", ["Every six hours", "Only when you need fuel", "Never on a motorway"],
     "Take a break of at least 15 minutes every two hours."),
    ("May you hold a mobile phone while driving?", "No, it is an offence even when stopped in traffic", ["Yes, if you drive slowly", "Yes, at red lights", "Yes, on quiet roads"],
     "Holding a mobile phone while driving brings penalty points and a fine."),
    ("Is it safe to use a hands-free phone while driving?", "It is legal, but it still distracts you; it is safer not to use it", ["Yes, it is completely safe", "No, it is always illegal", "Only at night"],
     "Even hands-free calls take your mind off driving. Keep calls short or let them go to voicemail."),
    ("What is a microsleep?", "A short sleep of a few seconds that you may not notice", ["A short nap at a service area", "Sleeping in the back seat", "A long sleep at night"],
     "During a microsleep the car keeps moving with no one in control."),
    ("Which times of day are most risky for driver tiredness?", "The early hours of the morning and mid-afternoon", ["Mid-morning", "Early evening", "Late morning"],
     "The body clock makes you sleepiest between about 2 am and 6 am and in the mid-afternoon."),
    ("What is the best way to get home after a night out drinking?", "Plan ahead: a taxi, public transport or a driver who has not drunk", ["Drive slowly on back roads", "Drink coffee, then drive", "Wait 30 minutes, then drive"],
     "Decide before you go out how you will get home without driving."),
]
ALC_TF = [
    "the drink driving limit for most fully licensed drivers is [50 mg|80 mg|20 mg|100 mg] of alcohol per 100 ml of blood",
    "the drink driving limit for learner, novice and professional drivers is [20 mg|50 mg|80 mg|100 mg] of alcohol per 100 ml of blood",
    "the safest amount of alcohol to drink before driving is [none|one pint|two drinks|half a bottle of wine]",
    "only [time|coffee|a cold shower|food] removes alcohol from your body",
    "Gardaí can carry out roadside tests for [alcohol and drugs|alcohol only|drugs only|neither]",
    "if you feel sleepy while driving you should [stop and take a short nap|open the window|turn up the radio|drive faster]",
    "the RSA advises a nap of about [15 minutes|2 minutes|3 hours|1 minute] when you feel tired",
    "on a long journey you should take a break at least every [two hours|six hours|ten hours|day]",
    "it is an offence to [hold a mobile phone while driving|use a hands-free kit|have a phone in the car|switch your phone off]",
    "holding a mobile phone is an offence even when you are [stopped in traffic|parked with the engine off|out of the car|a passenger]",
    "tiredness is most risky between about [2 am and 6 am|9 am and 11 am|6 pm and 8 pm|10 am and noon]",
    "during a microsleep your car [keeps moving with no one in control|stops by itself|slows down to 30 km/h|switches on its hazard lights]",
]


def bac3(R, lv):
    who = R.choice([("a learner driver", 20), ("a novice driver", 20), ("a taxi driver", 20), ("a fully licensed driver", 50), ("a fully licensed driver aged 50", 50),
                    ("a bus driver", 20), ("a fully licensed driver with ten years' experience", 50)])
    v = R.choice([0, 10, 15, 19, 20, 25, 30, 40, 49, 50, 55, 60, 80, 120])
    lim = who[1]
    ok = v < lim
    a = "Yes, it is under the limit" if ok else "No, it is at or over the limit"
    w = [x for x in ["Yes, it is under the limit", "No, it is at or over the limit", "Yes, if you drive slowly", "Only if you drink water first"] if x != a]
    return item("You are %s. A test shows %d mg of alcohol per 100 ml of blood. Are you under the legal limit?" % (who[0], v), a, w,
                "The limit is %d mg per 100 ml for %s. %s The only safe choice is not to drink and drive." % (lim, "learner, novice and professional drivers" if lim == 20 else "most fully licensed drivers",
                                                                                                          "%d is %s." % (v, "under it" if ok else "at or over it")))


def glance(R, lv):
    v = R.choice([30, 50, 60, 80, 100, 120])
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
    trip = R.choice([3, 4, 5, 6])
    t = h * 60 + mi + 120

    def f(x):
        hh, mm = divmod(x % 1440, 60)
        return "%02d.%02d" % (hh, mm)
    a = "By about %s" % f(t)
    w = ["By about %s" % f(t + d) for d in (60, 120, 240)]
    return item("You set off at %s on a %d-hour drive. Following the advice to take a break every two hours, by about when should you take your first break?" % (f(h * 60 + mi), trip),
                a, w, "Take a break of at least 15 minutes every two hours: %s + 2 hours = %s." % (f(h * 60 + mi), f(t)))


DRINK = [("a pint of beer (568 ml, 4.3% alcohol)", 568, 4.3), ("a pint of cider (568 ml, 4.5% alcohol)", 568, 4.5), ("a 330 ml bottle of beer (5% alcohol)", 330, 5.0),
         ("a 500 ml can of beer (5% alcohol)", 500, 5.0), ("a 150 ml glass of wine (12.5% alcohol)", 150, 12.5), ("a 35.5 ml measure of spirits (40% alcohol)", 35.5, 40.0),
         ("a 750 ml bottle of wine (12.5% alcohol)", 750, 12.5), ("a 275 ml bottle of alcopop (5% alcohol)", 275, 5.0)]


def std_drinks(R, lv):
    d, ml, pc = R.choice(DRINK)
    n_ = R.choice([1, 1, 2, 3])
    g = ml * pc / 100.0 * 0.789 * n_
    sd = g / 10.0
    a = "About %.1f standard drinks" % sd
    w = []
    for f in (0.5, 2.0, 1.6, 1.5, 0.7):
        x = "About %.1f standard drinks" % (sd * f)
        if x != a and x not in w and sd * f > 0.2:
            w.append(x)
    R.shuffle(w)
    if len(w) < 3:
        return None
    what = d if n_ == 1 else "%d of %s" % (n_, d.replace("a ", "", 1))
    return item("In Ireland a standard drink contains 10 grams of pure alcohol. About how many standard drinks are in %s?" % what, a, w[:3],
                "Grams of alcohol = millilitres × %% alcohol ÷ 100 × 0.789: %s × %s%% × 0.789%s ≈ %.0f g, which is about %.1f standard drinks." %
                (("%.1f" % ml).rstrip("0").rstrip("."), ("%.1f" % pc).rstrip("0").rstrip("."), " × %d" % n_ if n_ > 1 else "", g, sd))


def drinks(R, lv):
    n_ = R.choice([1, 2, 3, 4, 5, 6])
    st = R.choice([18, 19, 20, 21, 22, 23])
    gone = st + n_
    w = sorted({x for x in (st + 1, gone + 2, st + n_ * 2, gone - 1) if x != gone and x > st})
    R.shuffle(w)
    if len(w) < 3:
        return None

    def tt(h):
        return "%02d.00" % (h % 24)
    return item("You finish drinking %d standard drink%s at %s. Using the rule of thumb that the body removes about one standard drink an hour, about when would the alcohol be gone?"
                % (n_, "" if n_ == 1 else "s", tt(st)), "Around %s, at the earliest" % tt(gone), ["Around %s, at the earliest" % tt(x) for x in w[:3]],
                "About one hour per standard drink: %s + %d hour%s = %s. This is only a rough guide; for some people it takes longer."
                % (tt(st), n_, "" if n_ == 1 else "s", tt(gone)))


FAT = [("You keep yawning and your eyes feel heavy.", "Stop in a safe place and take a 15-minute nap"),
       ("You have been driving for two hours.", "Stop for a break of at least 15 minutes"),
       ("You drifted towards the edge of the road and cannot remember the last few kilometres.", "Stop in a safe place and take a 15-minute nap"),
       ("You start a long trip after a full night's sleep.", "Plan breaks every two hours and share the driving if you can"),
       ("It is 3 am and you are tired, with 50 km to go.", "Stop in a safe place and take a 15-minute nap"),
       ("A passenger with a full licence is well rested.", "Share the driving and swap at your next break")]


def fatigue(R, lv):
    s, a = R.choice(FAT)
    w = near(R, [x[1] for x in FAT if x[1] != a] + ["Turn up the radio and open the window", "Drink an energy drink and keep going", "Drive faster to get there sooner"], a)
    where = R.choice(["", " You are on a long motorway trip.", " You are driving home from a late shift.", " You are on a quiet regional road."])
    return item("%s%s What should you do?" % (s, where), a, w, "Opening a window, loud music or caffeine alone do not cure fatigue. Only rest and sleep do.")


PHONE = [("make a hands-free call through Bluetooth, with the phone in a mount", True),
         ("read a text message while waiting at a red light", False),
         ("hold the phone to answer a call while driving", False),
         ("use the phone after parking legally with the engine off", True),
         ("type a new address into the map app while driving", False),
         ("scroll through social media while stopped in a traffic queue", False),
         ("have a passenger send a text for you", True),
         ("watch a video on the phone while stuck in a traffic jam", False),
         ("hold the phone in your hand to read a map", False)]


def phone(R, lv):
    act, ok = R.choice(PHONE)
    nm = R.choice(["a learner permit (with your accompanying driver)", "a novice licence", "a full licence"])
    a, w = yn(R, ok, "Yes", "No", ["Only if the car is moving slowly", "Only on a quiet road"])
    return item("You hold %s. May you %s?" % (nm, act), a, w,
                "You must not hold a mobile phone while driving, even when stopped in traffic. Hands-free use is legal but still distracting; texting and browsing while driving are offences.")


DRUG = [("You took a cold medicine whose label says it may cause drowsiness.", "Do not drive until you know it does not affect you"),
        ("A friend offers you a lift after using cannabis at a party.", "Do not get in; find another way home"),
        ("A Garda signals you to stop at a checkpoint.", "Stop as directed and take any test asked for"),
        ("You are a novice driver and had one small beer an hour ago.", "Do not drive; as a novice your limit is very low and no alcohol is safest"),
        ("You had three drinks at dinner and hold a full licence.", "Do not drive; take a taxi, a bus or get a sober driver"),
        ("You feel fine the morning after a big night of drinking.", "Remember you may still be over the limit; wait or use other transport"),
        ("Your doctor gives you a new strong painkiller.", "Ask the doctor or pharmacist whether you can drive safely"),
        ("Your group is going to a party and someone must drive home.", "Choose a designated driver who will not drink at all")]


def drug(R, lv):
    s, a = R.choice(DRUG)
    w = near(R, [x[1] for x in DRUG if x[1] != a] + ["Drink coffee and then drive", "Drive slowly with the windows open"], a)
    return item("%s What should you do?" % s, a, w, "Alcohol, drugs and some medicines affect your driving. Plan a safe way home before you go out.")


# ================================================================ hazards, weather and night driving
HAZ_QA = [
    ("When should you use dipped headlights?", "At night, in poor daylight and whenever visibility is reduced, such as in rain or fog",
     ["Only after midnight", "Only on motorways", "Only when it snows"], "Use dipped headlights so you can see and be seen whenever light or visibility is poor."),
    ("When must you dip your full beam headlights?", "When meeting oncoming traffic and when following another vehicle",
     ["Only when the other driver flashes you", "Only in towns", "Never; full beam is always safer"], "Dip your lights so you do not dazzle other road users."),
    ("When may you use front and rear fog lights?", "Only when visibility is seriously reduced, such as in thick fog or falling snow",
     ["At any time at night", "In light rain", "When you park"], "Fog lights can dazzle others. Switch them off when visibility improves."),
    ("What is aquaplaning?", "When the tyres ride on a film of water and lose grip on the road", ["When the car is washed", "When you drive through a ford", "When the windscreen fogs up"],
     "Slow down in heavy rain. If you aquaplane, ease off the accelerator and keep the wheel straight."),
    ("What is black ice?", "A thin, clear layer of ice that is hard to see, often on shaded roads and bridges in cold weather",
     ["Ice painted black for warning", "Hail on the road", "Oil on the road"], "Be careful on cold mornings, especially in shaded places, on bridges and on high ground."),
    ("In icy conditions, how much longer can your stopping distance be?", "Up to ten times longer than on a dry road", ["About the same", "Half as long", "Twice as short"],
     "On ice you need far more room. Slow down, use gentle controls and leave a much bigger gap."),
    ("What should you do if you are dazzled by oncoming headlights?", "Slow down and look towards the left edge of the road", ["Switch on full beam to dazzle them back", "Close your eyes for a moment", "Speed up"],
     "Looking at the left edge helps you keep your lane until your eyes recover."),
    ("Why should you take extra care on rural roads at night?", "Pedestrians, cyclists and animals may be hard to see, and there may be no footpaths or street lights",
     ["Rural roads have no speed limits at night", "There is never any traffic", "Headlights do not work on rural roads"], "Slow down and use full beam when you can, dipping it for others."),
    ("Which side of a rural road should pedestrians walk on when there is no footpath?", "The right-hand side, facing oncoming traffic", ["The left-hand side, with their back to traffic", "The middle of the road", "Either side"],
     "Walking on the right lets pedestrians see traffic coming towards them. Expect to meet them on your side of the road."),
    ("What is the safest way to deal with an animal suddenly on the road at speed?", "Brake firmly in a straight line and do not swerve", ["Swerve sharply", "Speed up", "Steer onto the verge"],
     "Swerving can make you lose control or hit oncoming traffic."),
    ("When might a road be most slippery?", "When it first starts raining after a long dry spell", ["After a week of steady rain", "On a hot dry day", "At midday in summer"],
     "Oil and rubber on the road mix with the first rain and make a slippery film."),
    ("What does hazard perception mean?", "Seeing what might happen ahead and acting early", ["Using hazard lights", "Avoiding all main roads", "Driving only in daylight"],
     "Scan ahead, check mirrors and be ready to slow down before a hazard becomes a collision."),
    ("What should you do with your speed in fog?", "Slow down so you can stop within the distance you can see", ["Keep up with the car ahead by following its lights", "Speed up to get out of the fog", "Use full beam to see further"],
     "In fog, slow down, use dipped headlights and fog lights, and leave a big gap."),
]
HAZ_TF = [
    "you should use dipped headlights [whenever light or visibility is poor|only after midnight|only on motorways|only when parked]",
    "you should dip your full beam when [meeting or following other traffic|driving on empty roads|parked|it is daylight]",
    "fog lights should be used only when visibility is [seriously reduced|good|slightly reduced at dusk|perfect]",
    "black ice is most likely on [shaded roads and bridges on cold mornings|sunny straights at midday|car parks in summer|wet sand]",
    "on ice your stopping distance can be up to [ten times|half|the same|twice as short] as on a dry road",
    "if you are dazzled by oncoming lights, look towards the [left edge of the road|oncoming lights|centre line|sky]",
    "the road is often most slippery when it [first rains after a dry spell|has rained for days|is dry and hot|is freshly swept]",
    "if you aquaplane you should [ease off the accelerator and keep the wheel straight|brake hard|steer sharply|speed up]",
    "you should be able to stop [within the distance you can see to be clear|only after you see a hazard|within 1 metre|at any speed]",
    "on a rural road with no footpath, pedestrians should walk on the [right-hand side, facing traffic|left-hand side|middle of the road|verge with their back to traffic]",
    "in fog you should [slow down and leave a bigger gap|follow the lights of the car ahead closely|use full beam|speed up]",
    "when you see brake lights ahead you should [check your mirrors and be ready to slow down|speed up to close the gap|change lanes without looking|use full beam]",
]

HP = [("A ball bounces onto the road from between parked cars.", "Slow down and be ready to stop: a child may follow"),
      ("A bus has stopped at a bus stop on your side of the road.", "Slow down and watch for pedestrians stepping out in front of it"),
      ("Brake lights come on in several cars ahead of you.", "Check your mirrors, ease off and be ready to brake"),
      ("A parked car's driver door is starting to open.", "Slow down and move out a little if it is safe, or stop"),
      ("A car in a side road is edging forward towards your lane.", "Slow down, cover the brake and be ready to stop"),
      ("A cyclist ahead looks over their shoulder.", "Slow down; the cyclist may move out to turn or pass something"),
      ("A pedestrian near a crossing is looking at their phone.", "Slow down and be ready to stop in case they step out"),
      ("An oncoming car is drifting over the centre line on a bend.", "Slow down and keep well to the left"),
      ("Children are walking home from school along the footpath.", "Slow down and watch for children running onto the road"),
      ("Traffic lights ahead have been green for a long time.", "Be ready to stop, because they may soon change"),
      ("Sheep are standing near an unfenced road edge.", "Slow down and be ready to stop without swerving"),
      ("A tractor ahead is about to turn into a field gate.", "Slow down and give it room to turn")]


def hazard(R, lv):
    s, a = R.choice(HP)
    where = R.choice(["in a housing estate", "on a busy main road", "near a school", "on a country road", "in a town centre"])
    w = near(R, [x[1] for x in HP if x[1] != a] + ["Keep going at the same speed", "Sound your horn and speed up"], a)
    return item("You are driving %s. %s What is the safest action?" % (where, s), a, w,
                "Hazard perception means spotting what might happen next and acting early: slow down, make space and be ready to stop.")


WX = [("Heavy rain makes it hard to see the road markings.", "Slow down, use dipped headlights and at least double your following gap"),
      ("Thick fog lets you see only 50 metres ahead.", "Slow down, use dipped headlights and fog lights, and be ready to stop"),
      ("Water is flowing across the road in front of you.", "Do not drive in; wait or find another route"),
      ("Snow is falling and starting to settle on the road.", "Slow down, use gentle controls and leave a much bigger gap"),
      ("A frosty morning has left the shaded bends shiny.", "Slow down and avoid sudden braking or steering, as there may be black ice"),
      ("Your car begins to aquaplane on a wet dual carriageway.", "Ease off the accelerator, keep the wheel straight and do not brake hard"),
      ("You are dazzled by the headlights of an oncoming car.", "Slow down and look towards the left edge of the road"),
      ("Loose chippings cover a sharp bend ahead.", "Slow down before the bend and avoid sudden braking"),
      ("Strong gusts of wind are hitting the car on an open bridge.", "Slow down and hold the wheel firmly")]


def weather(R, lv):
    s, a = R.choice(WX)
    t = R.choice(["", " You are on a country road.", " It is night.", " You are on a busy national road."])
    w = near(R, [x[1] for x in WX if x[1] != a] + ["Speed up to get through quickly", "Switch on your hazard lights and keep driving at the limit"], a)
    return item("%s%s What should you do?" % (s, t), a, w, "Drive to the conditions: slow down, see and be seen, and leave more room to stop.")


DIPS = [("An oncoming car comes round the bend ahead.", True), ("You are following a car at a short distance on an unlit road.", True),
        ("The road ahead is empty and unlit.", False), ("A cyclist is riding towards you on the other side of the road.", True),
        ("You are overtaking a car and are now alongside it.", True), ("You are on an empty country road with no traffic in sight.", False),
        ("A pedestrian is walking towards you on your side of the road.", True), ("You are driving in a well-lit town centre.", True)]


def dip(R, lv):
    s, must = R.choice(DIPS)
    when = R.choice(["at night", "late at night", "just after dark"])
    a = "Use dipped headlights" if must else "You may use full beam, ready to dip it"
    w = [x for x in ["Use dipped headlights", "You may use full beam, ready to dip it", "Switch off all your lights", "Use only your fog lights"] if x != a]
    return item("You are driving %s. %s Which headlights should you use?" % (when, s), a, w,
                "Dip your headlights when meeting or following other road users, and on lit roads. Full beam helps on empty, unlit roads, but dip it in good time.")


def flood(R, lv):
    d = R.choice([10, 15, 20, 30, 40, 50, 60])
    flow = R.random() < 0.6
    a = "No, turn around and find another route"
    w = ["Yes, if you drive slowly", "Yes, if the car in front made it", "Yes, if you drive fast to make a bow wave"]
    return item("The road ahead is covered by %swater about %d centimetres deep. Should you drive through?" % ("fast-flowing " if flow else "", d), a, w,
                "Even shallow flowing water can sweep a car away, and the road under the water may be damaged. Turn around and find another route.")


def walkers(R, lv):
    who = R.choice(["a person walking a dog", "two walkers in dark clothes", "a jogger wearing a high-visibility vest", "a group of children walking home", "a person pushing a buggy"])
    side = R.choice(["on your side of the road, coming towards you", "on the other side of the road", "on your side of the road, walking away from you"])
    a = "Slow down and give them plenty of room, dipping your headlights if they are coming towards you"
    w = near(R, [x for x in ["Sound your horn and keep your speed", "Flash your full beam so they move onto the verge", "Speed up to pass them quickly",
                              "Slow down and give them plenty of room, dipping your headlights if they are coming towards you"] if x != a], a)
    return item("On a narrow rural road with no footpath at night, you see %s %s. What should you do?" % (who, side), a, w,
                "Pedestrians on rural roads should walk facing traffic, so you may meet them on your side. Slow down, give them room and do not dazzle them.")


FOGL = [("Thick fog: you can see about 40 metres ahead.", True), ("Light drizzle at night on a lit street.", False), ("Heavy falling snow makes it hard to see 50 metres.", True),
        ("A clear night on an unlit country road.", False), ("The fog has lifted and you can now see 300 metres.", False), ("Dense fog on a motorway, visibility about 60 metres.", True),
        ("Light mist at dawn, visibility about 400 metres.", False), ("Spray from trucks in light rain on a dual carriageway in daylight.", False)]


def fog_lights(R, lv):
    s, ok = R.choice(FOGL)
    a, w = yn(R, ok, "Yes, switch on fog lights", "No, use dipped headlights only", ["Use full beam instead", "Switch on hazard lights and keep your speed"])
    where = R.choice(["on a national road", "on a motorway", "on a country road", "in a town", "on a dual carriageway"])
    return item("You are driving %s. %s Should you use your fog lights?" % (where, s), a, w,
                "Fog lights are only for seriously reduced visibility (roughly under 100 metres). At other times they dazzle other drivers, so switch them off.")


SURF = [("a dry road", 1, "dry"), ("a wet road", 2, "wet"), ("an icy road", 10, "icy")]


def ice_stop(R, lv):
    d = R.choice(list(range(20, 100, 3)))
    nm, k, ad = R.choice(SURF[1:])
    ans = d * k
    w = sorted({x for x in (d, d * 2, d * 4, d * 10, d + 10, d * 3) if x != ans})
    R.shuffle(w)
    return item("On a dry road your car needs about %d metres to stop. Using the rule of thumb in the Rules of the Road, about how far might it need on %s?" % (d, nm),
                "About %d metres" % ans, ["About %d metres" % x for x in w[:3]],
                "Stopping distances can double on a wet road and be up to ten times longer on ice: %d × %d = %d metres." % (d, k, ans))


def gap_secs(R, lv):
    v = R.choice([50, 60, 80, 100, 120])
    wet = R.random() < 0.6
    veh = R.choice(["the car", "the truck", "the van", "the bus", "the motorcycle", "the tractor"])
    s = 4 if wet else 2
    mps = v / 3.6
    d = int(round(mps * s))
    w = sorted({x for x in (int(round(mps * 2)) if wet else int(round(mps * 4)), int(round(mps)), d + 30, v) if x != d})
    R.shuffle(w)
    return item("You are driving at %d km/h on a %s road. Using the %s-second rule, about how big a gap should you leave behind %s in front?" % (v, "wet" if wet else "dry", "four" if wet else "two", veh),
                "About %d metres" % d, ["About %d metres" % x for x in w[:3]],
                "%d km/h ≈ %.1f m/s. On a %s road leave at least %d seconds: %.1f × %d ≈ %d metres." % (v, mps, "wet" if wet else "dry", s, mps, s, d))


ANIM = [("A deer runs out from the trees in front of you.", "Brake firmly in a straight line without swerving"),
        ("A flock of sheep is being moved along the road by a farmer.", "Stop or drive very slowly, do not sound your horn and follow the farmer's signals"),
        ("A horse and rider are on the road ahead.", "Slow down, pass wide and slowly, and do not rev the engine or sound the horn"),
        ("Cattle are crossing the road from a farm gate.", "Stop and wait until they have crossed"),
        ("A dog is running loose near the edge of the road.", "Slow down and be ready to stop"),
        ("You see a warning sign for deer on a road through a forest at dusk.", "Slow down and watch the verges for animals")]


def animals(R, lv):
    s, a = R.choice(ANIM)
    where = R.choice(["on a narrow rural road", "on a regional road", "on a local road in the hills", "near a farm"])
    w = near(R, [x[1] for x in ANIM if x[1] != a] + ["Sound your horn to move them on", "Speed up to pass them quickly"], a)
    return item("You are driving %s. %s What should you do?" % (where, s), a, w, "Animals are unpredictable. Slow down, give them room, avoid noise and never swerve sharply.")


# ================================================================ seatbelts, children and collisions
CRASH_QA = [
    ("Who is responsible for making sure passengers under 17 wear a seatbelt or child restraint?", "The driver", ["The passengers themselves", "Their parents only", "Nobody"],
     "The driver is legally responsible for passengers under 17. Passengers aged 17 and over are responsible for themselves."),
    ("Which children must use a child restraint (such as a child seat or booster)?", "Children under 150 cm tall or under 36 kg",
     ["Only children under 3 years old", "Only children in the front seat", "Children under 120 cm only"],
     "Children under 150 cm in height or 36 kg in weight must use a suitable child restraint."),
    ("Where must you never put a rearward-facing child seat?", "In front of an active passenger airbag", ["In the back seat", "Behind the driver", "In a car with ISOFIX"],
     "If the airbag inflates, it can seriously injure or kill a baby in a rearward-facing seat."),
    ("Which numbers can you call in Ireland for the emergency services?", "112 or 999", ["111 or 100", "000", "100 or 101"], "Call 112 or 999 for Gardaí, ambulance or fire."),
    ("What must you do if you are involved in a collision?", "Stop, keep the vehicle there, help anyone injured and give your details", ["Drive away if your car still works", "Only stop if you caused it", "Wait until the next day to report it"],
     "Every driver in a collision must stop, give help and exchange details. If someone is injured, Gardaí must be told."),
    ("After a collision in which no one is hurt, the other vehicle's owner is not there. What should you do?", "Report it to the Gardaí as soon as possible", ["Drive away", "Leave a note with no name", "Wait until the owner returns, however long it takes"],
     "If you cannot give your details to the owner, report the collision to the Gardaí."),
    ("What is the minimum legal tread depth for car tyres in Ireland?", "1.6 mm", ["0.5 mm", "3 mm", "1 mm"], "Car tyres must have at least 1.6 mm of tread across the main tread."),
    ("What is the NCT?", "The National Car Test, a safety check for cars four years old and over", ["A licence to drive", "A type of car insurance", "A parking permit"],
     "Cars need a valid NCT certificate from four years old to be driven on the road."),
    ("Where should the lap part of a seatbelt sit?", "Low across the hips", ["Across the stomach", "Around the chest", "Under the arms"], "A low lap belt holds you by the strong hip bones in a collision."),
    ("Your car breaks down on a motorway. What should you do?", "Pull onto the hard shoulder, switch on hazard lights and get everyone out on the left, behind the barrier",
     ["Stay in your lane and wait inside", "Stand behind the car to wave traffic past", "Walk across the motorway to get help"],
     "Get yourself and your passengers away from traffic and call for help."),
    ("Your car stalls on a level crossing and a train is coming. What should you do?", "Get everyone out and away from the tracks at once", ["Try to restart the car", "Stay inside with seatbelts on", "Push the car off the tracks"],
     "A train cannot stop in time. Get out and move well away, then call for help."),
    ("When should you use your hazard warning lights?", "When your stopped vehicle is a danger to other traffic, or briefly on a motorway to warn of a hazard ahead",
     ["Whenever you double park", "When driving in light rain", "When you are lost"], "Hazard lights warn others. Do not use them as an excuse to park illegally."),
    ("At a collision, should you move an injured person?", "Not unless they are in immediate danger, such as from fire", ["Yes, always into a car", "Yes, sit them upright", "Yes, carry them to the footpath"],
     "Moving an injured person can make injuries worse. Keep them warm and still until help arrives."),
    ("What should you do first when you come upon a collision?", "Park safely, switch on hazard lights and make the scene safe", ["Drive past quickly", "Stand in the traffic lane to stop cars", "Move all the vehicles"],
     "Make sure you do not cause another collision. Then check the injured and call 112 or 999."),
]
CRASH_TF = [
    "the driver is responsible for passengers under [17|7|18|12] wearing seatbelts or child restraints",
    "children under 150 cm or under [36 kg|20 kg|50 kg|10 kg] must use a child restraint",
    "a rearward-facing child seat must never be placed in front of an [active airbag|open window|empty seat|armrest]",
    "in Ireland the emergency numbers are 112 and [999|100|000|111]",
    "the minimum legal tread depth for car tyres is [1.6 mm|0.5 mm|3 mm|10 mm]",
    "cars need an NCT from when they are [four years old|one year old|ten years old|new]",
    "the lap part of a seatbelt should sit [low across the hips|across the stomach|around the neck|under the arms]",
    "a seatbelt should never be [twisted|worn snugly|adjusted for height|fastened before driving]",
    "if your car stalls on a level crossing with a train coming, you should [get everyone out and away|try to restart it|stay inside|wave at the train]",
    "after a collision you should [warn other traffic and switch on hazard lights|leave the cars in the lane with no lights|stand in the traffic lane|turn off all lights]",
    "do not move an injured person unless they are in [immediate danger|the back seat|a comfortable position|the shade]",
    "a tyre with a bulge or cut in the side wall [must be replaced|is safe if inflated|is legal on country roads|is fine for short trips]",
    "if you hit a parked car and cannot find the owner, you must [report it to the Gardaí|drive away|leave an unsigned note|wait one hour then leave]",
]


def restraint(R, lv):
    h = R.choice([95, 105, 115, 125, 135, 140, 145, 149, 150, 155, 160, 170])
    kg = R.choice([15, 20, 25, 30, 34, 35, 36, 38, 40, 45, 55])
    if (h >= 150) != (kg >= 36):
        if R.random() < 0.6:
            return None
    need = h < 150 or kg < 36
    a = "A suitable child restraint, such as a child seat or booster" if need else "A properly fitted adult seatbelt"
    w = [x for x in ["A suitable child restraint, such as a child seat or booster", "A properly fitted adult seatbelt", "An adult's lap, held tightly", "No restraint on short trips"] if x != a]
    return item("A child passenger is %d cm tall and weighs %d kg. What must the child use?" % (h, kg), a, w,
                "Children under 150 cm or under 36 kg must use a suitable child restraint. %s" % ("This child is under one of the limits." if need else "This child is over both limits."))


def responsible(R, lv):
    who = R.choice(["your friend", "your cousin", "a neighbour", "your classmate", "your workmate", "your grandmother", "your brother", "your sister"])
    age = R.randint(3, 80)
    a = "The driver" if age < 17 else "The passenger"
    w = [x for x in ["The driver", "The passenger", "The car owner", "Nobody, if the trip is short"] if x != a]
    return item("%s, aged %d, is travelling in your car without a seatbelt. Who is legally responsible?" % (cap(who), age), a, w,
                "Drivers are responsible for passengers under 17. Passengers aged 17 and over are responsible for wearing their own seatbelt.")


STEPS = ["Park safely and switch on your hazard lights", "Make the scene safe and warn other traffic", "Call 112 or 999 if anyone is hurt", "Exchange details with the other drivers"]


def crash_order(R, lv):
    i = R.randrange(3)
    a = STEPS[i + 1]
    w = [x for x in STEPS if x not in (a, STEPS[i])] + ["Drive to the nearest town"]
    R.shuffle(w)
    return item("You have been in a collision. You have just done this: <b>%s</b>. What should you do next?" % STEPS[i], a, w[:3],
                "Make the scene safe, help the injured, call 112 or 999 if anyone is hurt, then exchange details.")


DETAILS = [("No one is hurt and both drivers have swapped details.", False), ("A passenger in the other car has a broken arm.", True),
           ("The other driver smells of alcohol.", True), ("The other driver drove off without giving any details.", True),
           ("Your car scraped a parked car and you found its owner, who took your details.", False), ("The collision has left a car blocking a busy road.", True),
           ("You scraped a parked car and cannot find its owner.", True)]


def gardai(R, lv):
    s, call = R.choice(DETAILS)
    where = R.choice(["at a junction", "in a car park", "on a national road", "on a quiet street"])
    a = "Yes, contact the Gardaí" if call else "No, the Gardaí do not need to come in this case"
    w = [x for x in ["Yes, contact the Gardaí", "No, the Gardaí do not need to come in this case", "Only if it happened at night", "Only if your car is new"] if x != a]
    return item("You have had a collision %s. %s Should you contact the Gardaí?" % (where, s), a, w,
                "Contact the Gardaí if anyone is injured, if a driver leaves without giving details, if a driver seems impaired, if the road is blocked or if you cannot find the owner of property you damaged.")


BREAK = [("Your car breaks down on a motorway.", "Pull onto the hard shoulder, switch on hazard lights and get everyone out on the left, behind the barrier"),
         ("Your car stops in a traffic lane and will not restart.", "Switch on hazard lights, get out only if it is safe, and call for help"),
         ("You have a flat tyre on a busy road.", "Drive slowly to a safe place off the road before changing it"),
         ("Your car breaks down at night on a country road.", "Move off the road if you can, use hazard lights and a warning triangle if it is safe"),
         ("Smoke starts coming from under the bonnet.", "Pull over, switch off the engine and get everyone out and well away"),
         ("Your car stalls on a level crossing and a train is coming.", "Get everyone out and away from the tracks at once")]


def breakdown(R, lv):
    s, a = R.choice(BREAK)
    t = R.choice(["", " It is raining.", " It is night.", " You have two passengers."])
    w = near(R, [x[1] for x in BREAK if x[1] != a] + ["Stay in the car with the engine running", "Stand behind the car to wave traffic past"], a)
    return item("%s%s What should you do?" % (s, t), a, w, "Get the vehicle and people away from traffic, make the vehicle easy to see and call for help.")


HZL = [("Your car has broken down and is stopped in a traffic lane.", True), ("You are driving slowly in heavy rain.", False),
       ("You are parked legally in a parking bay to buy a coffee.", False), ("You have stopped at a collision scene on the hard shoulder.", True),
       ("You are double parked to drop off a friend.", False), ("You are lost and driving slowly looking for a street.", False),
       ("Traffic ahead on the motorway has suddenly stopped and you are braking hard.", True)]


def hazard_lights(R, lv):
    s, ok = R.choice(HZL)
    a, w = yn(R, ok, "Yes", "No", ["Only at night", "Only on country roads"])
    return item("%s Should you use your hazard warning lights?" % s, a, w,
                "Use hazard lights when your stopped vehicle is a hazard or obstruction, or briefly on a motorway or dual carriageway to warn of a hazard ahead.")


def tread2(R, lv):
    d = R.choice([x / 10.0 for x in range(4, 61)])
    if abs(d - 1.6) < 0.05:
        d = 1.6
    ok = d >= 1.6
    where = R.choice(["front left", "front right", "rear left", "rear right"])
    a = "Yes, it is at or above the 1.6 mm minimum" if ok else "No, it is below the 1.6 mm minimum"
    w = [x for x in ["Yes, it is at or above the 1.6 mm minimum", "No, it is below the 1.6 mm minimum", "Yes, tread depth does not matter", "No, the minimum is 5 mm"] if x != a]
    return item("You measure %.1f mm of tread on your %s tyre. Is the tyre legal?" % (d, where), a, w,
                "The legal minimum tread depth for car tyres is 1.6 mm. %.1f mm is %s." % (d, "legal" if ok else "too little"))


REL = ["your nephew", "your niece", "your son", "your daughter", "a neighbour's child", "your friend's son", "your friend's daughter", "your little brother", "your little sister", "your cousin"]


def restraint2(R, lv):
    who = R.choice(REL)
    age = R.choice([2, 4, 6, 8, 9, 10, 11, 12, 13])
    h = {2: 88, 4: 103, 6: 115, 8: 128, 9: 133, 10: 139, 11: 145, 12: R.choice([148, 152]), 13: R.choice([152, 158])}[age]
    kg = {2: 12, 4: 16, 6: 21, 8: 26, 9: 29, 10: 32, 11: 36, 12: R.choice([38, 41]), 13: R.choice([40, 46])}[age]
    need = h < 150 or kg < 36
    a = "A suitable child restraint, such as a booster seat" if need else "A properly fitted adult seatbelt"
    w = [x for x in ["A suitable child restraint, such as a booster seat", "A properly fitted adult seatbelt", "No restraint, if sitting in the back", "An adult's lap, held tightly"] if x != a]
    return item("You are driving %s, who is %d years old, %d cm tall and %d kg. What must the child use?" % (who, age, h, kg), a, w,
                "The rule depends on height and weight, not age: under 150 cm or under 36 kg means a child restraint. As the driver, you are responsible for passengers under 17.")


UNITS = [
    U("learner-permits-and-penalty-points", 1, "Learner Permits, Novice Drivers and Penalty Points", "Learner Permits and Penalty Points",
      "Irish Driver Theory Test practice on the learner permit, accompanying drivers, L- and N-plates, EDT and the six-month rule, penalty points, motor tax, insurance and the NCT, with answers.",
      "Learners: L-plates, accompanied, no motorways", "Theory test, learner permit at 17, accompanying drivers, 12 EDT lessons, the six-month rule, N-plates, 7 and 12 penalty points, the NCT.",
      "Learner permits, novice drivers, penalty points and a legal car",
      ["Learners must display <b>L-plates</b>, be <b>accompanied</b> by someone with a full licence held for over two years, stay off <b>motorways</b> and not tow a trailer.",
       "Complete <b>12 EDT lessons</b> and hold your first permit for <b>six months</b> before the test. After passing, display <b>N-plates for two years</b>.",
       "A six-month ban comes at <b>12 penalty points</b> in three years, or <b>7 points</b> for learners and novices."],
      [("You are a novice driver with 4 penalty points and get 3 more for speeding. What happens?", ["4 + 3 = 7 points", "The limit for novices is 7"], "You are disqualified for six months")],
      ["Driving alone on a learner permit.", "Thinking N-plates are needed for only one year.", "Thinking the penalty point limit is 12 for novices too."],
      [("How many questions are on the Irish Driver Theory Test?", "The car (BW) test has 40 multiple-choice questions in 45 minutes, and you need 35 correct to pass."),
       ("What changed for learner permits on 1 November 2026?", "A third or fourth learner permit is issued only if you took a driving test in the previous two years, and after seven years as a learner you must start again.")],
      dict(qa=LIC_QA, tf=LIC_TF, topic="learner permits and penalty points"),
      [(24, lic_rule), (20, points), (22, accompany), (14, six_month), (12, n_plate), (16, nct), (14, ban_count)]),
    U("alcohol-drugs-fatigue-and-distraction", 2, "Alcohol, Drugs, Fatigue and Mobile Phones", "Alcohol, Fatigue and Phones",
      "Irish Driver Theory Test practice on drink driving limits (50 and 20 mg), standard drinks, drugs and medicines, fatigue and microsleeps, and mobile phones, with answers.",
      "Never drink and drive", "Limits of 50 mg and 20 mg per 100 ml, standard drinks, the morning after, drug testing, stop-sip-sleep, microsleeps and hand-held phones.",
      "Alcohol, drugs, fatigue and distraction",
      ["Limits: <b>50 mg</b> per 100 ml of blood for most drivers, <b>20 mg</b> for learner, novice and professional drivers. The only safe amount is <b>none</b>.",
       "Only <b>time</b> removes alcohol. Gardaí can test for alcohol and drugs at the roadside.",
       "Tired? <b>Stop, sip a caffeine drink and sleep 15 minutes</b>. Take a break every <b>two hours</b>. Never hold a mobile phone while driving."],
      [("You are a novice driver and a test shows 25 mg per 100 ml. Are you under the limit?", ["Novice limit: 20 mg", "25 is more than 20"], "No, you are over the limit")],
      ["Thinking coffee or a cold shower sobers you up.", "Driving the morning after heavy drinking.", "Reading a text at a red light."],
      [("What is a standard drink in Ireland?", "A drink containing 10 grams of pure alcohol, such as a half pint of beer, a small glass of wine or a pub measure of spirits."),
       ("Can I use my phone at traffic lights?", "No. Holding a phone while driving is an offence even when you are stopped in traffic.")],
      dict(qa=ALC_QA, tf=ALC_TF, topic="alcohol, fatigue and phones"),
      [(14, bac3), (12, drinks), (20, std_drinks), (6, microsleep), (14, microsleep2), (22, glance), (20, breaks), (12, fatigue), (20, phone), (12, drug)]),
    U("hazards-weather-and-night-driving", 3, "Hazards, Weather, Night Driving and Rural Roads", "Hazards and Night Driving",
      "Irish Driver Theory Test practice on hazard perception, rain, fog, ice and flooding, headlights and fog lights, dazzle, pedestrians on rural roads at night and skids, with answers.",
      "Stop within the distance you can see is clear", "Dipped and full beam, fog lights, black ice, aquaplaning, flooding, dazzle, pedestrians on rural roads at night and skids.",
      "Hazards, bad weather and night driving",
      ["Use <b>dipped headlights</b> whenever light or visibility is poor. Dip <b>full beam</b> when meeting or following others. Fog lights only in <b>seriously reduced visibility</b>.",
       "On ice, stopping distance can be <b>ten times</b> longer. If you aquaplane, <b>ease off</b> and keep the wheel straight. Do not drive into <b>flowing water</b>.",
       "At night on rural roads, expect <b>pedestrians walking towards you</b> on your side. Always be able to stop within the distance you can see is clear."],
      [("You can see 40 metres ahead in fog. At 60 km/h your car needs about 45 metres to stop. Is your speed safe?", ["45 m to stop", "Only 40 m visible", "45 m is more than 40 m"], "No; slow down")],
      ["Using full beam in fog.", "Following the rear lights of the car in front closely in fog.", "Braking hard on black ice."],
      [("When should I use fog lights?", "Only when visibility is seriously reduced, such as in thick fog or falling snow. Switch them off when visibility improves."),
       ("Why is the first rain after a dry spell so dangerous?", "Oil and rubber on the road mix with water and make a slippery film.")],
      dict(qa=HAZ_QA, tf=HAZ_TF, topic="hazards and night driving"),
      [(12, weather), (6, flood), (20, dip), (26, hazard), (10, skid), (20, see_stop), (14, walkers), (14, fog_lights), (22, ice_stop), (26, gap_secs), (14, animals)]),
    U("seatbelts-children-and-collisions", 4, "Seatbelts, Child Restraints, Collisions and Breakdowns", "Seatbelts and Collisions",
      "Irish Driver Theory Test practice on seatbelts and the driver's responsibility for passengers under 17, child restraints for children under 150 cm or 36 kg, collisions, breakdowns, tyres and the NCT, with answers.",
      "Under 150 cm or 36 kg: use a child restraint", "Seatbelts, passengers under 17, child seats and boosters, airbags, 112 and 999, collisions and the Gardaí, breakdowns, 1.6 mm tread.",
      "Seatbelts, child safety, collisions and breakdowns",
      ["Everyone must wear a seatbelt. The <b>driver</b> is responsible for passengers <b>under 17</b>.",
       "Children <b>under 150 cm or 36 kg</b> must use a suitable child restraint. Never put a rearward-facing seat in front of an <b>active airbag</b>.",
       "After a collision: make the scene safe, help the injured, call <b>112 or 999</b>, exchange details and contact the Gardaí when required. Tyres need at least <b>1.6 mm</b> of tread."],
      [("A 10-year-old passenger is 139 cm tall and weighs 32 kg. What must they use?", ["Under 150 cm", "Under 36 kg"], "A child restraint, such as a booster seat")],
      ["Letting a child under 150 cm use only an adult belt.", "Putting a baby seat in front of an active airbag.", "Driving away after hitting a parked car without reporting it."],
      [("Who is responsible for children wearing seatbelts?", "The driver is responsible for all passengers under 17."),
       ("What number do I call after a collision with injuries?", "Call 112 or 999 for the emergency services.")],
      dict(qa=CRASH_QA, tf=CRASH_TF, topic="seatbelts and collisions"),
      [(8, restraint), (22, restraint2), (20, responsible), (8, crash_order), (14, gardai), (12, breakdown), (8, belt), (8, checks), (10, hazard_lights), (20, tread2)]),
]
