# -*- coding: utf-8 -*-
"""LTO written exam practice (Philippines), part 3: licenses, road safety laws and safe driving (drv.py ph safe-driving)."""
import drv
from sci_common import item
from us_dmv import near, cap
from ph_drv_d2 import you, PLACES


def U(*a, **k):
    return drv.U("ph", *a, **k)


def yn(ok, yes="Yes", no="No", extra=()):
    a = yes if ok else no
    w = [x for x in [yes, no] + list(extra) if x != a]
    return a, w[:3]


# ================================================================ licenses, permits and documents
LIC_QA = [
    ("What is the minimum age for a student permit for Filipino citizens?", "16 years old", ["15 years old", "18 years old", "21 years old"],
     "Filipinos may apply for a student permit at 16. Foreigners must be at least 18."),
    ("What course must you finish before applying for a student permit?", "The 15-hour Theoretical Driving Course (TDC)", ["An 8-hour first aid course", "A 40-hour mechanic course", "No course is needed"],
     "The TDC is given by LTO Driver's Education Centers and accredited driving schools."),
    ("How long is a student permit valid?", "One year", ["One month", "Five years", "Ten years"],
     "A student permit is valid for one year. Learn to drive with a licensed driver during that time."),
    ("Who must be with a student permit holder who is driving?", "A person with a valid driver's license for that type of vehicle", ["Any adult passenger", "Nobody; permit holders may drive alone", "A traffic enforcer"],
     "A student driver must be accompanied by a licensed driver who can take over if needed."),
    ("What is the minimum age for a non-professional driver's license?", "17 years old", ["16 years old", "18 years old", "21 years old"],
     "You may apply at 17; applicants who are 17 need the consent of a parent or guardian."),
    ("How long must you hold a student permit before applying for a non-professional license?", "At least one month", ["At least one day", "At least five years", "At least one week"],
     "You may apply for a non-professional license one month to one year after your student permit was issued."),
    ("What course must you finish before applying for a non-professional license?", "A Practical Driving Course (PDC) of at least 8 hours", ["The TDC again", "A 2-hour online video", "No course is needed"],
     "The PDC is hands-on driving practice at an accredited driving school."),
    ("Which license allows you to drive for hire, such as a taxi or jeepney?", "A professional driver's license", ["A non-professional driver's license", "A student permit", "A conductor's license"],
     "Only professional license holders may drive vehicles for hire or be paid as drivers."),
    ("How long is a driver's license valid?", "Five years, or ten years for drivers with no traffic violations", ["One year only", "For life", "Two years"],
     "Under RA 10930, licenses are valid for five years, and drivers with a clean record may get one valid for ten years."),
    ("Which documents of the vehicle should you carry?", "The Official Receipt (OR) and Certificate of Registration (CR)", ["The car's purchase brochure", "The receipt for your last fuel", "Your school ID only"],
     "Carry your driver's license and the vehicle's OR/CR whenever you drive."),
    ("What is the fine for driving without a valid driver's license?", "₱3,000", ["₱50", "₱300", "No fine, only a warning"],
     "Driving without a valid license is a ₱3,000 violation under the LTO schedule of fines."),
    ("What is the fine for driving an unregistered vehicle?", "₱10,000", ["₱100", "₱500", "No fine if the vehicle is new"],
     "Every vehicle must be registered with the LTO and the registration must be renewed every year."),
    ("What happens if your license expires and you keep driving?", "You are driving without a valid license, which is a violation", ["Nothing, there is a 5-year grace period", "Only a warning is given", "Your license renews itself"],
     "Renew your license before it expires. Driving with an expired license is the same as driving without one."),
    ("What is the LTO's online system for license and registration transactions?", "The LTMS (Land Transportation Management System) portal", ["A social media page", "Any bank's website", "A gas station app"],
     "Many LTO transactions, including the TDC records and some renewals, go through the LTMS portal."),
    ("What does a restriction code on your license show?", "The kinds of vehicles you are allowed to drive", ["Your blood type", "Your home address", "The number of violations you have"],
     "Your license shows the vehicle categories you may drive. Driving a vehicle not covered by your license is a violation."),
    ("What insurance must every registered vehicle have?", "Compulsory Third Party Liability (CTPL) insurance", ["Health insurance for the driver", "Insurance for the tires only", "No insurance is needed"],
     "CTPL pays for death or injury to other people caused by your vehicle. It is needed for registration."),
]
LIC_TF = [
    "the minimum age for a student permit for Filipinos is [16|15|18|21]",
    "before a student permit you must finish the [15|5|8|40]-hour Theoretical Driving Course",
    "a student permit is valid for [one year|one month|five years|ten years]",
    "the minimum age for a non-professional license is [17|16|18|21]",
    "before a non-professional license you must finish a Practical Driving Course of at least [8|2|15|40] hours",
    "you may apply for a non-professional license at least [one month|one day|one week|five years] after getting your student permit",
    "a student driver must be accompanied by a [licensed driver|friend of any age|traffic enforcer|passenger of any age]",
    "only a [professional|non-professional|student|conductor's] license allows you to drive for hire",
    "a driver's license is valid for [five|one|two|three] years, or ten years with a clean record",
    "you should carry your license and the vehicle's [OR/CR|fuel receipt|brochure|car wash card]",
    "the fine for driving without a valid license is [₱3,000|₱50|₱300|₱100]",
    "the fine for driving an unregistered vehicle is [₱10,000|₱100|₱500|₱1,000]",
    "every vehicle must be registered with the [LTO|DPWH|MMDA|DepEd]",
    "the insurance needed to register a vehicle is [CTPL|health insurance|life insurance|tire insurance]",
    "applicants for a non-professional license who are 17 need the consent of a [parent or guardian|teacher|neighbor|barangay tanod]",
    ("a restriction code shows the kinds of vehicles you may drive", "a restriction code shows your blood type"),
    ("driving with an expired license is driving without a valid license", "an expired license stays valid for five more years"),
]

AGE_JOB = [(15, "get a student permit", False), (16, "get a student permit", True), (17, "get a non-professional license", True),
           (16, "get a non-professional license", False), (18, "get a student permit", True), (20, "get a non-professional license", True)]


def age(R, lv):
    a_, job, ok = R.choice(AGE_JOB)
    nm = R.choice(NAMES)
    ans, w = yn(ok, "Yes, if the other requirements are met", "No, the person is too young", ["Yes, with no course needed", "Only on weekends"])
    return item("%s is a Filipino citizen, %d years old. May %s %s?" % (nm, a_, nm, job), ans, w,
                "The minimum ages are 16 for a student permit and 17 for a non-professional driver's license.")


DOCS = [("Official Receipt (OR) and Certificate of Registration (CR)", "that the vehicle is registered with the LTO"),
        ("driver's license", "that you are allowed to drive that kind of vehicle"),
        ("student permit", "that you may drive while learning, with a licensed driver beside you"),
        ("TDC certificate", "that you finished the 15-hour Theoretical Driving Course"),
        ("PDC certificate", "that you finished the Practical Driving Course"),
        ("CTPL insurance policy", "that injury or death you cause to others is covered")]


def docfor(R, lv):
    d, why = R.choice(DOCS)
    if R.random() < 0.5:
        w = near(R, [x[1] for x in DOCS if x[0] != d], why)
        return item("What does the %s show?" % d, cap(why), [cap(x) for x in w], "The %s shows %s." % (d, why))
    w = near(R, [x[0] for x in DOCS if x[0] != d], d)
    return item("Which document shows %s?" % why, cap(d), [cap(x) for x in w], "The %s shows %s." % (d, why))


STEPS = [("finish the 15-hour TDC", 1), ("get a student permit", 2), ("practice with a licensed driver and finish the PDC", 3),
         ("pass the LTO written exam and the practical driving test", 4), ("receive a non-professional driver's license", 5)]


def order(R, lv):
    i = R.randrange(len(STEPS) - 1)
    a = STEPS[i + 1][0]
    w = [x[0] for x in STEPS if x[0] not in (a, STEPS[i][0])]
    R.shuffle(w)
    return item("A first-time applicant has just finished this step: %s. What comes next?" % STEPS[i][0], cap(a), [cap(x) for x in w[:3]],
                "The usual order: TDC, student permit, practice and PDC, LTO exams, then the non-professional license.")


def months(R, lv):
    m = R.choice([0, 1, 2, 3, 6, 9, 11, 13, 14])
    ok = 1 <= m <= 12
    if m == 0:
        txt = "two weeks ago"
    elif m > 12:
        txt = "%d months ago" % m
    else:
        txt = "%d month%s ago" % (m, "" if m == 1 else "s")
    a = "Yes, if the other requirements are met" if ok else ("No, it is too soon" if m == 0 else "No, the student permit has expired")
    w = [x for x in ["Yes, if the other requirements are met", "No, it is too soon", "No, the student permit has expired", "Yes, without any course"] if x != a]
    nm = R.choice(NAMES)
    return item("%s is 18 and lives in %s. %s's student permit was issued %s. May %s now apply for a non-professional license using it?" % (
        nm, R.choice(["Quezon City", "Cebu City", "Davao City", "Iloilo City", "Baguio", "Bacolod", "Pasig", "Lipa"]), nm, txt, nm), a, w,
                "You may apply one month to one year after the student permit was issued. After one year it has expired.")


def years_left(R, lv):
    y0 = R.choice([2022, 2023, 2024, 2025, 2026])
    ten = R.random() < 0.4
    exp = y0 + (10 if ten else 5)
    w = sorted({y0 + 1, y0 + 3, y0 + (5 if ten else 10), y0 + 2} - {exp})[:3]
    return item("Your driver's license was issued in %d with a validity of %s. In which year does it expire?" % (y0, "ten years" if ten else "five years"),
                str(exp), [str(x) for x in w], "%d + %d = %d. Renew it before it expires." % (y0, 10 if ten else 5, exp))


NAMES = ["Ana", "Paolo", "Joy", "Miguel", "Liza", "Carlo", "Bea", "Jun", "Rica", "Nico", "Marites", "Ramon", "Grace", "Dindo", "Aileen", "Jomar"]

NEEDLIC = [("drive a taxi for a taxi company", "A professional driver's license"), ("drive a jeepney on a franchised route", "A professional driver's license"),
           ("work as a paid company driver", "A professional driver's license"), ("drive the family car to work", "A non-professional driver's license"),
           ("drive your own motorcycle to school", "A non-professional driver's license"), ("learn to drive with a licensed parent in the car", "A student permit"),
           ("practice driving with a driving school instructor", "A student permit"), ("drive a delivery truck for a paying business", "A professional driver's license")]


def license_for(R, lv):
    job, a = R.choice(NEEDLIC)
    nm = R.choice(NAMES)
    w = [x for x in ["A professional driver's license", "A non-professional driver's license", "A student permit", "A conductor's license"] if x != a]
    city = R.choice(["Quezon City", "Cebu City", "Davao City", "Iloilo City", "Baguio", "Bacolod", "Cagayan de Oro", "Pasig", "Angeles", "Lipa", "Naga", "Tacloban"])
    return item("%s, who lives in %s, wants to %s. What does %s need?" % (nm, city, job, nm), a, w,
                "A student permit is for learning with a licensed driver. A non-professional license is for private vehicles. Only a professional license allows driving for pay or for hire.")


VIOL = [("driving without a valid driver's license", "₱3,000"), ("driving an unregistered vehicle", "₱10,000"),
        ("disregarding a traffic sign", "₱1,000"), ("not carrying the vehicle's Certificate of Registration and Official Receipt", "₱1,000"),
        ("texting while driving for the first time", "₱5,000"), ("not wearing a seat belt for the first time", "₱1,000"),
        ("riding a motorcycle without a standard helmet for the first time", "₱1,500")]


def fine(R, lv):
    v, a = R.choice(VIOL)
    nm = R.choice(NAMES)
    w = near(R, sorted({x[1] for x in VIOL if x[1] != a} | {"₱500", "₱20,000"}), a)
    return item("%s is caught %s %s. What is the fine for this violation?" % (nm, R.choice(PLACES), v), a, w,
                "LTO fines: ₱3,000 for no license, ₱10,000 for an unregistered vehicle, ₱1,000 for disregarding signs or not carrying the OR/CR, "
                "₱5,000 for a first distracted-driving offense, ₱1,000 for a first seat belt offense and ₱1,500 for a first helmet offense. Amounts can change, so check the latest list.")


CHECK = [("an LTO officer at a roadside checkpoint asks for your documents", "Your driver's license and the vehicle's OR/CR"),
         ("you are driving a friend's car and an enforcer asks for the registration", "The vehicle's OR/CR, together with your driver's license"),
         ("you are a student driver and an enforcer stops you", "Your student permit, and your licensed companion's driver's license"),
         ("you renew the vehicle's registration", "The old OR/CR and a valid CTPL insurance policy")]


def check(R, lv):
    s, a = R.choice(CHECK)
    w = near(R, [x[1] for x in CHECK if x[1] != a] + ["Only your barangay clearance", "Only your school ID"], a)
    return item("Suppose %s. What should you show?" % s, a, w,
                "Always carry your license and the vehicle's OR/CR. A student driver carries the student permit and drives with a licensed companion.")


# ================================================================ drunk, drugged and distracted driving
ALC_QA = [
    ("Which law punishes drunk and drugged driving?", "RA 10586, the Anti-Drunk and Drugged Driving Act of 2013", ["RA 10054, the Motorcycle Helmet Act", "RA 8750, the Seat Belts Use Act", "RA 4136 only"],
     "RA 10586 sets the alcohol limits, the tests and the penalties for driving under the influence of alcohol or drugs."),
    ("What is the blood alcohol limit for most private car drivers?", "0.05%", ["0.5%", "0.15%", "There is no limit"],
     "Drivers of most private cars must stay below a blood alcohol concentration (BAC) of 0.05%."),
    ("What is the blood alcohol limit for drivers of trucks, buses, motorcycles and public utility vehicles?", "0.00%, no alcohol at all", ["0.05%", "0.10%", "0.20%"],
     "These drivers must have no alcohol in their blood at all while driving."),
    ("How does an officer usually first check a driver suspected of drunk driving?", "With a field sobriety test, such as eye and balance tests", ["By asking the passengers", "By checking the car's radio", "By weighing the driver"],
     "If the driver fails the field sobriety test, a breath analyzer test follows."),
    ("What is the penalty for drunk driving that causes no injury?", "Three months in prison and a fine of ₱20,000 to ₱80,000", ["A warning only", "A ₱100 fine", "Community service for one day"],
     "RA 10586 sets heavy penalties, which rise if the drunk driving causes injury or death."),
    ("What happens to a non-professional license for a first drunk-driving conviction?", "It is confiscated and suspended for 12 months", ["Nothing happens to it", "It is suspended for one day", "It is upgraded to a professional license"],
     "A second conviction leads to the license being revoked permanently. A professional license is revoked on the first conviction."),
    ("Does coffee or a cold shower make you sober enough to drive?", "No, only time lowers the alcohol in your blood", ["Yes, coffee removes alcohol", "Yes, a cold shower works", "Yes, if you also eat"],
     "The body needs time to break down alcohol. Do not drive after drinking; use a designated driver or public transport."),
    ("Which law bans using a mobile phone while driving?", "RA 10913, the Anti-Distracted Driving Act", ["RA 10586, the Anti-Drunk and Drugged Driving Act", "RA 11229, the Child Safety in Motor Vehicles Act", "RA 10930"],
     "RA 10913 bans texting, calling, browsing and other uses of phones and gadgets while driving."),
    ("Does the distracted-driving ban apply while you wait at a red light?", "Yes, it also applies while temporarily stopped at a red light", ["No, only while moving", "No, only on expressways", "Only at night"],
     "You are still driving when you are stopped at a red light. Park in a safe place first if you need to use your phone."),
    ("When may you use a phone while driving?", "With a hands-free device that does not block your view, or to make an emergency call", ["Whenever traffic is slow", "When texting with one hand", "When watching a video on the dashboard"],
     "Hands-free calls are allowed if the device is not in your line of sight. Emergency calls are allowed."),
    ("What is the fine for a first violation of the Anti-Distracted Driving Act?", "₱5,000", ["₱500", "₱50", "No fine, only a warning"],
     "The fines are ₱5,000, ₱10,000, then ₱15,000 with a three-month license suspension, and ₱20,000 with revocation of the license."),
    ("Some cold or allergy medicines make you sleepy. What should you do?", "Read the label and do not drive if the medicine causes drowsiness", ["Drive faster to get home before it works", "Drink coffee and drive", "Drive with the windows open"],
     "Drugs and some medicines slow your reactions just like alcohol."),
    ("Which is the safest plan when you will drink at a party?", "Choose a designated driver who will not drink, or take a taxi", ["Drive home slowly on back roads", "Drink only beer", "Wait 15 minutes and drive"],
     "The only safe choice is not to drive after drinking."),
]
ALC_TF = [
    "the law against drunk and drugged driving is [RA 10586|RA 10054|RA 8750|RA 11229]",
    "the law against distracted driving is [RA 10913|RA 10586|RA 4136|RA 10666]",
    "the blood alcohol limit for most private car drivers is [0.05%|0.5%|0.15%|0.25%]",
    "drivers of buses, trucks and motorcycles must have a blood alcohol level of [0.00%|0.05%|0.10%|0.20%]",
    "a suspected drunk driver usually takes a field sobriety test first, then a [breath analyzer test|vision test|written exam|road test]",
    "a first drunk-driving conviction suspends a non-professional license for [12 months|1 week|1 day|10 years]",
    "the fine for a first distracted-driving violation is [₱5,000|₱500|₱50|₱100,000]",
    "the distracted-driving ban applies while you are stopped at a [red light|parking space|gas station pump|garage]",
    "an emergency call while driving is [allowed|banned|fined|a criminal case]",
    "only [time|coffee|a cold shower|food] lowers the alcohol in your blood",
    "a third distracted-driving violation also brings a license suspension of [three months|one day|one week|ten years]",
    ("a hands-free call is allowed if the device does not block your view", "a hands-free device may be placed in the middle of the windshield"),
    ("drugs and some medicines can slow your reactions like alcohol", "medicines bought without a prescription never affect driving"),
]

BAC = [("a private car", 0.05), ("an SUV for personal use", 0.05), ("a jeepney", 0.0), ("a bus", 0.0), ("a delivery truck", 0.0),
       ("a motorcycle", 0.0), ("a taxi", 0.0), ("a tricycle", 0.0)]


def bac(R, lv):
    v, lim = R.choice(BAC)
    x = R.choice([0.0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.08, 0.1])
    over = x > lim if lim == 0 else x >= lim
    a = "Yes, the driver is over the legal limit" if over else "No, the driver is under the legal limit"
    w = [y for y in ["Yes, the driver is over the legal limit", "No, the driver is under the legal limit", "Only if the driver also crashes",
                     "Only if the driver refuses the test"] if y != a]
    return item("At a checkpoint %s, a breath test shows a blood alcohol concentration of %.2f%% for the driver of %s. Is the driver over the limit?" % (R.choice(PLACES), x, v), a, w,
                "Under RA 10586 the limit is below 0.05%% for most private car drivers and 0.00%% for drivers of trucks, buses, motorcycles and public utility vehicles. "
                "This driver's limit is %s." % ("0.05%" if lim else "0.00%"))


PHONE = [("You are stopped at a red light and want to read a text message.", False),
         ("Your phone rings and it is connected to a hands-free earpiece.", True),
         ("You want to change the song on your phone while driving on EDSA.", False),
         ("You see a crash and want to call 911 for help.", True),
         ("You want to check a map app held in your hand.", False),
         ("You pull over and park in a safe place, then reply to a message.", True),
         ("You want to take a photo of the view while driving through the mountains.", False),
         ("Your phone is mounted in the middle of the windshield, blocking your view, for a video call.", False)]


def phone(R, lv):
    s, ok = R.choice(PHONE)
    a, w = yn(ok, "Yes, this is allowed", "No, this is distracted driving", ["Only if traffic is slow", "Only on weekends"])
    return item(you(R) + s + " Is this allowed under RA 10913?", a, w,
                "RA 10913 bans using a phone or gadget while driving or while stopped at a red light. Hands-free calls that do not block your view, "
                "emergency calls and use after parking safely are allowed.")


FINES = [(1, "₱5,000"), (2, "₱10,000"), (3, "₱15,000 and a three-month license suspension"), (4, "₱20,000 and revocation of the license")]


def phone_fine(R, lv):
    n_, a = R.choice(FINES)
    w = [x[1] for x in FINES if x[1] != a]
    return item("%s, a driver %s, is caught texting while driving for the %s time. What is the penalty under RA 10913?" % (R.choice(NAMES), R.choice(PLACES), ["first", "second", "third", "fourth"][n_ - 1]), a, w,
                "RA 10913 fines: ₱5,000 for the first, ₱10,000 for the second, ₱15,000 plus a three-month suspension for the third, "
                "and ₱20,000 plus revocation of the license for the fourth.")


# ================================================================ seat belts, helmets and child safety
BELT_QA = [
    ("Which law requires drivers and passengers to wear seat belts?", "RA 8750, the Seat Belts Use Act of 1999", ["RA 10054, the Motorcycle Helmet Act", "RA 10913", "RA 10586"],
     "The driver and passengers must wear seat belts while the vehicle is moving."),
    ("Who is fined when a front-seat passenger does not wear a seat belt?", "The driver", ["Only the passenger", "The car's manufacturer", "Nobody"],
     "The driver is responsible for making sure passengers buckle up."),
    ("Which law requires children to use a child car seat?", "RA 11229, the Child Safety in Motor Vehicles Act", ["RA 8750", "RA 10054", "RA 10666"],
     "Children 12 years old and below must use an appropriate child restraint system, unless they are at least 150 cm tall."),
    ("May a child aged 12 or below sit in the front seat?", "No, unless the child is at least 150 cm tall and uses the seat belt properly", ["Yes, any child may", "Yes, if an adult holds the child", "Yes, on short trips"],
     "RA 11229 keeps young children in the back seat, where they are safer in a crash."),
    ("May you leave a child alone inside a parked car?", "No, a child must never be left alone in a vehicle", ["Yes, for up to 15 minutes", "Yes, if the windows are open", "Yes, if the engine is running"],
     "A closed car heats up quickly and can kill a child. RA 11229 bans leaving children unattended in vehicles."),
    ("Which law requires motorcycle riders to wear helmets?", "RA 10054, the Motorcycle Helmet Act of 2009", ["RA 8750", "RA 11229", "RA 10913"],
     "Riders and back riders must wear standard protective helmets."),
    ("What kind of helmet must a motorcycle rider wear?", "A standard helmet with the ICC (Import Commodity Clearance) or PS mark", ["Any construction hard hat", "A bicycle helmet", "A cap with a visor"],
     "Helmets must meet the Philippine standard, shown by the ICC sticker or PS mark from the DTI."),
    ("When may a child ride as a back rider on a motorcycle?", "Only if the child can reach the footrests, wrap the arms around the rider's waist, and wears a proper helmet",
     ["Whenever an adult holds the child", "Only if the child sits in front of the rider", "Any time, if the ride is short"],
     "RA 10666, the Children's Safety on Motorcycles Act, sets these conditions, except in a medical emergency."),
    ("Where must a helmet be worn while riding?", "On the head, properly buckled", ["Hanging on the handlebar", "On the elbow", "Under the seat"],
     "An unbuckled helmet can come off in a crash. Fasten the chin strap."),
    ("What should you do with a helmet that has been in a crash?", "Replace it, even if it looks fine", ["Keep using it if there are no cracks", "Paint it", "Give it to a back rider"],
     "The protective foam inside may be damaged after one hard hit."),
    ("Why should you wear a seat belt even on a short trip?", "Most crashes happen at low speed close to home", ["Seat belts are only for long trips", "Short trips are never dangerous", "The law applies only on highways"],
     "A seat belt keeps you in your seat and protects you in any crash."),
    ("Where should the lap part of the seat belt sit?", "Low across the hips", ["Across the stomach", "Under the arm", "Behind the back"],
     "The shoulder belt goes across the chest and shoulder, and the lap belt low across the hips."),
]
BELT_TF = [
    "the seat belt law is [RA 8750|RA 10054|RA 10586|RA 10913]",
    "the motorcycle helmet law is [RA 10054|RA 8750|RA 11229|RA 10586]",
    "the child car seat law is [RA 11229|RA 10054|RA 8750|RA 4136]",
    "the law on children riding motorcycles is [RA 10666|RA 10930|RA 10913|RA 8750]",
    "children aged [12|15|8|18] and below must use a child restraint system unless they are at least 150 cm tall",
    "a child may sit in the front seat only if at least [150|100|120|180] cm tall",
    "the driver is fined when a [passenger|pedestrian|traffic enforcer|mechanic] does not wear a seat belt",
    "a standard motorcycle helmet has the [ICC sticker or PS mark|barangay seal|school logo|LTO plate number]",
    "a child back rider on a motorcycle must be able to reach the [footrests|handlebars|horn|mirrors]",
    "a child must never be left alone inside a [parked vehicle|school|house with adults|playground with a guardian]",
    "the lap belt should sit low across the [hips|stomach|chest|neck]",
    "a helmet that has been in a crash should be [replaced|painted|kept|given away]",
    ("a helmet must be buckled to protect you", "a helmet may be left unbuckled on short rides"),
    ("most crashes happen close to home", "seat belts are needed only on expressways"),
]


def child(R, lv):
    a_ = R.choice([2, 4, 6, 8, 10, 11, 12, 13, 15])
    h = R.choice([95, 110, 125, 140, 148, 150, 155, 160])
    if a_ > 12 or h >= 150:
        return _child_ok(R, a_, h)
    a = "In the back seat, in a proper child car seat or booster"
    w = ["In the front seat on an adult's lap", "In the front seat with the seat belt", "In the cargo area"]
    return item(you(R, ["car", "SUV", "van", "pickup"]) + "Your child is %d years old and %d cm tall. Where should the child ride?" % (a_, h), a, w,
                "Under RA 11229, children 12 and below who are shorter than 150 cm must ride in the back in a suitable child restraint system.")


def _child_ok(R, a_, h):
    a = "Wearing a seat belt properly, in the back seat or the front seat"
    w = ["On an adult's lap in the front seat", "In the cargo area", "Standing behind the front seats"]
    return item(you(R, ["car", "SUV", "van", "pickup"]) + "Your passenger is %d years old and %d cm tall. How may this passenger ride?" % (a_, h), a, w,
                "Children over 12, or at least 150 cm tall, may use the regular seat belt. The back seat is still the safest place.")


HELMET = [("The helmet is a construction hard hat.", False), ("The helmet has the ICC sticker and the strap is buckled.", True),
          ("The helmet has the ICC sticker but the strap is left open.", False), ("The back rider is not wearing a helmet.", False),
          ("Both the rider and the back rider wear buckled standard helmets.", True), ("The helmet hangs on the handlebar.", False),
          ("The rider wears a bicycle helmet.", False)]


def helmet(R, lv):
    s, ok = R.choice(HELMET)
    a, w = yn(ok, "Yes, this follows the law", "No, this breaks the helmet law", ["Only on short rides", "Only in the city"])
    return item("You are riding a motorcycle %s. %s Is this allowed under RA 10054?" % (R.choice(PLACES), s), a, w,
                "RA 10054 requires the rider and the back rider to wear standard protective helmets (with the ICC sticker or PS mark), properly buckled.")


KID = [("The child can reach the footrests and wrap the arms around your waist, and wears a proper helmet.", True),
       ("The child cannot reach the footrests.", False), ("The child wears a helmet but cannot wrap the arms around your waist.", False),
       ("The child sits in front of you, between your arms.", False), ("The child can reach the footrests but has no helmet.", False)]


def kid(R, lv):
    s, ok = R.choice(KID)
    a, w = yn(ok, "Yes, the conditions are met", "No, the child should not ride", ["Only if you ride slowly", "Only on a short trip"])
    return item("You want to take a child as a back rider on your motorcycle %s. %s May the child ride?" % (R.choice(PLACES), s), a, w,
                "RA 10666: a child may ride as a back rider only if the child can reach the footrests, wrap the arms around the rider's waist, "
                "and wears a standard helmet, except in a medical emergency.")


def belt(R, lv):
    who = R.choice(["your front-seat passenger", "your back-seat passenger", "your teenage son in the back", "an elderly passenger in front", "your friend in the front seat"])
    a = "Ask the passenger to buckle up before you drive"
    w = ["Drive slowly instead", "Let the passenger hold the belt across the chest", "Nothing, the trip is short"]
    return item(you(R, ["car", "SUV", "van", "pickup", "taxi"]) + "%s is not wearing a seat belt. What should you do?" % cap(who), a, w,
                "Under RA 8750 the driver and passengers must wear seat belts, and the driver is responsible for the passengers.")


# ================================================================ emergencies, weather and sharing the road
EM_QA = [
    ("What is the national emergency hotline in the Philippines?", "911", ["117", "000", "999"],
     "Call 911 for police, fire and medical emergencies anywhere in the country."),
    ("What should you set up behind your car when it breaks down on the road?", "An early warning device (EWD), a reflective triangle", ["A row of tree branches only", "Your spare tire in the lane", "Nothing; the hazard lights are enough"],
     "Every vehicle must carry an early warning device. Place it far enough behind the car so others can see it in time."),
    ("Where should you place the early warning device?", "On the road behind the vehicle, at least 4 meters away", ["On the roof of the car", "Inside the car on the dashboard", "Right against the back bumper"],
     "The EWD warns approaching drivers early. On fast roads and curves, place it farther back."),
    ("What must a driver do after a crash where someone is hurt?", "Stop, help the injured, call for help and report the crash",
     ["Drive away quickly to avoid trouble", "Move the injured person even if a neck injury is possible", "Wait until the next day to report"],
     "Drivers in a crash must stop, give help and report it to the nearest police. Do not move an injured person unless there is danger such as fire."),
    ("What should you do when water on the road is deeper than about half the height of your tires?", "Do not drive through; turn back or wait", ["Drive through fast to make a wave", "Follow the jeepney in front", "Drive through in neutral"],
     "Floodwater can stall your engine, hide holes and sweep a car away."),
    ("After driving through water, what should you do?", "Test your brakes gently to dry them", ["Speed up at once", "Turn off the engine", "Pump the accelerator"],
     "Wet brakes may not work well. Press them lightly while driving slowly until they work normally."),
    ("When must you turn on your headlights?", "From 30 minutes after sunset to 30 minutes before sunrise, and when it is hard to see", ["Only on expressways", "Only during typhoons", "Only when you overtake"],
     "Use headlights whenever visibility is poor, such as in heavy rain or fog."),
    ("What should you do with your headlights when a vehicle comes toward you at night?", "Switch to low beam (dim your lights)", ["Switch to high beam", "Turn off all lights", "Flash them several times"],
     "High beams blind oncoming drivers. Use low beam when meeting or following another vehicle."),
    ("What is hydroplaning?", "Tires riding on a layer of water instead of the road", ["The engine overheating", "A tire going flat", "The brakes locking in dry weather"],
     "It happens on wet roads at speed. Slow down in heavy rain and avoid puddles."),
    ("What should you do if you feel sleepy while driving?", "Stop in a safe place and rest", ["Open the window and keep going", "Drive faster to get home sooner", "Turn up the music"],
     "Drowsy driving is very dangerous. Take a break, or let someone else drive."),
    ("What should you do when you see a tricycle or bicycle ahead on a narrow road?", "Slow down and give it plenty of room when you pass", ["Sound the horn and pass closely", "Follow it closely", "Push it to the edge with your car"],
     "Tricycles, bicycles and pedicabs are slow and easy to hurt. Pass only with enough space."),
    ("Where must tricycles not drive?", "On national highways used by fast traffic", ["On barangay roads", "On municipal streets", "In subdivisions"],
     "Tricycles are generally not allowed on national highways because of their low speed."),
    ("What should you do when a jeepney stops in front of you to pick up passengers?", "Slow down, keep a safe distance and pass only when it is safe", ["Overtake on the shoulder", "Sound the horn continuously", "Squeeze through on its right"],
     "Passengers may get off and cross. Watch for them and pass carefully."),
    ("Who are vulnerable road users?", "Pedestrians, cyclists and motorcycle riders", ["Bus and truck drivers", "Traffic enforcers in cars", "People inside SUVs"],
     "They have little protection in a crash, so drivers must take extra care around them."),
]
EM_TF = [
    "the national emergency hotline is [911|117|000|999]",
    "a broken-down vehicle should have an [early warning device|empty bottle|extra mirror|open trunk] behind it",
    "the early warning device should be placed at least [4|1|50|100] meters away from the vehicle",
    "headlights must be on from 30 minutes after [sunset|sunrise|noon|midnight] to 30 minutes before sunrise",
    "when a vehicle comes toward you at night, use your [low beam|high beam|fog lights only|parking lights only]",
    "do not drive through floodwater deeper than about [half the height of your tires|your ankles|the road paint|a small puddle]",
    "after driving through water, gently test your [brakes|horn|radio|wipers]",
    "tires riding on a layer of water is called [hydroplaning|skidding on gravel|rolling|drifting]",
    "if you feel sleepy you should [stop and rest|drive faster|open the window and continue|turn up the music]",
    "tricycles are generally not allowed on [national highways|barangay roads|municipal streets|subdivision roads]",
    "a driver in a crash where someone is hurt must [stop and help|drive away|wait a day|hide the vehicle]",
    "pedestrians, cyclists and motorcycle riders are [vulnerable road users|professional drivers|traffic enforcers|public utility vehicles]",
    ("you should not move an injured person unless there is a danger such as fire", "you should always pull an injured person out of the car at once"),
    ("high beams can blind oncoming drivers", "high beams help oncoming drivers see better"),
]

EMS = [("Your car breaks down on a busy national road at night.", "Turn on the hazard lights, move off the road if you can, and set up the early warning device"),
       ("You see a crash and someone is badly hurt.", "Call 911, keep the area safe and help without moving the person unless there is danger"),
       ("The road ahead is flooded and you cannot see the bottom.", "Turn back or wait; do not drive into the water"),
       ("Your tire bursts on the expressway.", "Hold the steering wheel firmly, ease off the gas and slow down gently"),
       ("Your brakes feel weak after crossing a flooded street.", "Drive slowly and press the brakes lightly to dry them"),
       ("Heavy rain makes it hard to see the road.", "Slow down, turn on the low beams and keep a longer following distance"),
       ("A car coming toward you at night has its high beams on.", "Look toward the right edge of the road and slow down"),
       ("Your car starts to skid on a wet road.", "Ease off the gas and steer gently where you want to go"),
       ("You feel very sleepy on a long trip to Baguio.", "Stop in a safe place and rest before driving on"),
       ("Your engine temperature warning light comes on.", "Pull over safely and let the engine cool before checking it")]


def emergency(R, lv):
    s, a = R.choice(EMS)
    w = near(R, [x[1] for x in EMS if x[1] != a] + ["Keep going at the same speed", "Brake as hard as you can"], a)
    return item(you(R, ["car", "SUV", "van", "pickup", "jeepney", "taxi"]) + s + " What should you do?", a, w,
                "Stay calm, keep the vehicle under control, make yourself visible to other drivers, and call 911 when someone needs help.")


SHARE = [("A tricycle ahead is going slowly on a narrow road.", "Slow down and pass only with plenty of room"),
         ("A cyclist is riding at the edge of your lane.", "Give the cyclist plenty of space when you pass"),
         ("A jeepney stops ahead to let passengers off.", "Slow down and watch for passengers crossing"),
         ("A pedicab is coming out of a side street.", "Slow down and be ready to stop"),
         ("A carabao is crossing the road with a farmer.", "Stop and wait until the road is clear"),
         ("A motorcycle is filtering between lanes in slow traffic.", "Check your mirrors before changing lanes"),
         ("Children are playing near the road in a barangay.", "Slow down and be ready to stop"),
         ("A big truck ahead signals a right turn and swings left first.", "Stay back and do not pass it on the right")]


def share(R, lv):
    s, a = R.choice(SHARE)
    w = near(R, [x[1] for x in SHARE if x[1] != a] + ["Sound the horn and pass closely", "Speed up to get past quickly"], a)
    return item(you(R, ["car", "SUV", "van", "pickup", "jeepney"]) + s + " What should you do?", a, w,
                "Pedestrians, cyclists, tricycles and motorcycles are easy to hurt. Slow down, give them room and expect sudden moves.")


def ewd(R, lv):
    road = R.choice([("a city street at night", "at least 4 meters"), ("a curve on a mountain road", "well before the curve, so drivers see it in time"),
                     ("a fast national highway", "far enough back that fast drivers can slow down in time"), ("an expressway shoulder", "far enough back that fast drivers can slow down in time")])
    a = "Behind the vehicle, %s" % road[1]
    w = ["Right next to the back bumper", "On the roof of the vehicle", "In front of the vehicle only"]
    return item("Your vehicle has stopped because of a breakdown on %s. Where should you place the early warning device?" % road[0], a, w,
                "The early warning device must be placed at least 4 meters away and, on fast roads or curves, much farther, so drivers have time to slow down.")


PEN = [("RA 8750 (seat belts)", ["₱1,000", "₱2,000", "₱5,000 and a one-week license suspension"]),
       ("RA 10054 (motorcycle helmets)", ["₱1,500", "₱3,000", "₱5,000", "₱10,000 and confiscation of the license"]),
       ("RA 11229 (child car seats)", ["₱1,000", "₱2,000", "₱5,000 and a one-year license suspension"])]


def pen(R, lv):
    law, fs = R.choice(PEN)
    i = R.randrange(len(fs))
    a = fs[i]
    others = sorted({x for _, f in PEN for x in f if x != a})
    w = near(R, [x for x in fs if x != a] + others, a)
    nm = R.choice(NAMES)
    return item("%s is caught %s breaking %s for the %s time. What is the penalty?" % (nm, R.choice(PLACES), law, ["first", "second", "third", "fourth"][i]), a, w,
                "Seat belts: ₱1,000, ₱2,000, then ₱5,000 with a one-week suspension. Helmets: ₱1,500, ₱3,000, ₱5,000, then ₱10,000 with confiscation of the license. "
                "Child car seats: ₱1,000, ₱2,000, then ₱5,000 with a one-year suspension.")


def ewd2(R, lv):
    d = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 15, 20])
    road = R.choice(["a quiet street", "a provincial road", "a barangay road", "a city street"])
    ok = d >= 4
    a = "Yes, it is at least 4 meters away" if ok else "No, it is too close; move it farther back"
    w = [x for x in ["Yes, it is at least 4 meters away", "No, it is too close; move it farther back", "Yes, if the hazard lights are on", "No, it should be on the roof"] if x != a]
    return item("You are driving %s. Your vehicle breaks down on %s and you place the early warning device %d meters behind it. Is that far enough?" % (R.choice(["a car", "a jeepney", "a van", "a pickup", "a delivery truck", "a taxi"]), road, d), a, w,
                "Place the early warning device at least 4 meters away from the vehicle, and farther on fast roads or near curves.")


UNITS = [
    U("licenses-permits-and-documents", 1, "Student Permit, Driver's License and Vehicle Documents", "Licenses and Documents",
      "LTO written exam practice on the student permit (TDC), the non-professional and professional driver's license (PDC), license validity, OR/CR and fines in the Philippines, with answers.",
      "TDC, student permit, PDC, then the license", "Ages for permits and licenses, the TDC and PDC, license types and validity, OR/CR and CTPL, and fines for no license or registration.",
      "Driver's licensing, vehicle registration and documents",
      ["Student permit at <b>16</b> after the <b>15-hour TDC</b>; it is valid for <b>one year</b>, and you must drive with a licensed driver beside you.",
       "Non-professional license at <b>17</b>, at least <b>one month</b> after the student permit, after the <b>8-hour PDC</b> and the LTO exams. Only a <b>professional</b> license allows driving for hire.",
       "Licenses are valid for <b>5 years</b> (10 with a clean record). Carry your license and the vehicle's <b>OR/CR</b>."],
      [("Your student permit was issued two months ago. You are 17 and have finished the PDC. What can you do?",
        ["You may apply one month to one year after the permit", "17 is old enough for a non-professional license"], "Apply for the non-professional license and take the LTO exams")],
      ["Driving alone with only a student permit.", "Driving a taxi or jeepney for pay with a non-professional license.", "Letting your license expire and still driving."],
      [("What is the LTO written exam like?", "It is a computer-based multiple-choice exam on road signs, traffic rules and road safety laws. The passing score depends on the license, so check with the LTO."),
       ("Can foreigners get a Philippine license?", "Yes. Foreigners must be at least 18 and meet the residence and document rules. Some may use a valid foreign license for a limited time after arrival.")],
      dict(qa=LIC_QA, tf=LIC_TF, topic="licenses and documents"),
      [(14, age), (10, docfor), (4, order), (14, months), (8, years_left), (22, license_for), (22, fine), (4, check)]),
    U("drunk-drugged-and-distracted-driving", 2, "Drunk, Drugged and Distracted Driving (RA 10586 and RA 10913)", "Drunk and Distracted Driving",
      "LTO written exam practice on the Anti-Drunk and Drugged Driving Act (RA 10586) and the Anti-Distracted Driving Act (RA 10913) in the Philippines: BAC limits, tests, penalties and phone rules, with answers.",
      "0.05% for most cars; 0.00% for PUVs and motorcycles", "Blood alcohol limits, sobriety and breath tests, penalties, medicines and drugs, phones and gadgets, hands-free and emergency calls, and the fines.",
      "Drunk and drugged driving (RA 10586) and distracted driving (RA 10913)",
      ["Most private car drivers must stay below a BAC of <b>0.05%</b>. Drivers of <b>trucks, buses, motorcycles and public utility vehicles</b> must have <b>0.00%</b>.",
       "A suspected drunk driver takes a <b>field sobriety test</b>, then a <b>breath analyzer test</b>. Penalties include prison, fines of ₱20,000 to ₱80,000 and license suspension or revocation.",
       "RA 10913 bans using phones and gadgets while driving, <b>even at a red light</b>. Hands-free calls that do not block your view and emergency calls are allowed. First fine: <b>₱5,000</b>."],
      [("A jeepney driver's breath test shows 0.03%. Is the driver over the limit?",
        ["Public utility vehicle drivers have a 0.00% limit", "0.03% is above 0.00%"], "Yes, the driver is over the limit")],
      ["Thinking coffee or a cold shower makes you sober.", "Reading messages while waiting at a red light.", "Thinking the 0.05% limit applies to motorcycle riders."],
      [("Can I refuse a breath test?", "Refusing a breath test after failing the sobriety test is penalized: your license is confiscated and revoked. Never drink and drive."),
       ("Is using a phone as a map allowed?", "Yes, if it is mounted so it does not block your view and you set it before driving. Holding or typing on it while driving is not allowed.")],
      dict(qa=ALC_QA, tf=ALC_TF, topic="drunk and distracted driving"),
      [(26, bac), (24, phone), (12, phone_fine)]),
    U("seat-belts-helmets-and-child-safety", 3, "Seat Belts, Motorcycle Helmets and Child Safety", "Seat Belts, Helmets and Children",
      "LTO written exam practice on the Seat Belts Use Act (RA 8750), the Motorcycle Helmet Act (RA 10054), the Child Safety in Motor Vehicles Act (RA 11229) and children on motorcycles (RA 10666), with answers.",
      "Buckle up, wear a standard helmet, seat children right", "Seat belts, child car seats and the front-seat rule, children left in cars, standard helmets, children on motorcycles and the fines.",
      "Seat belts (RA 8750), helmets (RA 10054) and child safety (RA 11229 and RA 10666)",
      ["Drivers and passengers must wear <b>seat belts</b> (RA 8750). The <b>driver</b> is fined if a passenger does not buckle up.",
       "Children <b>12 and below</b> must use a <b>child car seat</b> and may not sit in front unless at least <b>150 cm</b> tall (RA 11229). Never leave a child alone in a car.",
       "Riders and back riders wear <b>standard helmets</b> with the <b>ICC sticker or PS mark</b>, buckled (RA 10054). A child back rider must reach the footrests, hold the rider's waist and wear a helmet (RA 10666)."],
      [("You are taking your 7-year-old daughter, 120 cm tall, to school by car. Where should she sit?",
        ["She is 12 or below and shorter than 150 cm", "RA 11229 requires a child restraint in the back"], "In the back seat, in a proper child car seat or booster")],
      ["Holding a child on your lap in the front seat.", "Wearing a helmet with the strap unbuckled.", "Leaving a sleeping child in a parked car for a quick errand."],
      [("Does the seat belt law apply to jeepneys and buses?", "Seat belts are required where the vehicle has them. Drivers of public utility vehicles must make sure seat belts are used where fitted."),
       ("Are helmets needed for back riders?", "Yes. RA 10054 applies to both the rider and the back rider.")],
      dict(qa=BELT_QA, tf=BELT_TF, topic="seat belts, helmets and child safety"),
      [(22, child), (18, helmet), (16, kid), (14, belt), (18, pen)]),
    U("emergencies-weather-and-sharing-the-road", 4, "Breakdowns, Crashes, Floods, Night Driving and Sharing the Road", "Emergencies and Sharing the Road",
      "LTO written exam practice on early warning devices, what to do after a crash, floods and heavy rain, night driving, and sharing the road with jeepneys, tricycles, cyclists and pedestrians, with answers.",
      "Be seen, slow down, and call 911 when needed", "Early warning devices, crashes and 911, floods, hydroplaning, high beams, drowsy driving, jeepneys, tricycles, cyclists and pedestrians.",
      "Emergencies, weather, night driving and sharing the road",
      ["When you break down, turn on the <b>hazard lights</b>, move off the road if you can, and set up the <b>early warning device</b> at least <b>4 meters</b> behind (farther on fast roads).",
       "Never drive into floodwater deeper than about <b>half your tire</b>. In heavy rain slow down, use <b>low beams</b> and keep a longer gap. Dim your lights for oncoming traffic.",
       "Give <b>pedestrians, cyclists, tricycles and motorcycles</b> plenty of room. After a crash, stop, help, call <b>911</b> and report it."],
      [("Your car breaks down at night on a national road. List what you do.",
        ["Turn on the hazard lights", "Move off the road if you can", "Place the early warning device far enough behind"], "Hazard lights, move aside, then set up the EWD and call for help")],
      ["Placing the early warning device right behind the bumper.", "Driving into floodwater to save time.", "Using high beams when another car is coming toward you."],
      [("Must every vehicle carry an early warning device?", "Yes. Every motor vehicle must carry a reflectorized early warning device to use when it stops on the road because of a breakdown."),
       ("What number do I call after a crash?", "Call 911 for police, fire and ambulance. You must also report the crash to the nearest police station.")],
      dict(qa=EM_QA, tf=EM_TF, topic="emergencies and sharing the road"),
      [(24, emergency), (20, share), (6, ewd), (12, ewd2)]),
]
