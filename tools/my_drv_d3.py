# -*- coding: utf-8 -*-
"""Malaysia KPP theory test practice, part 3: licences and KEJARA points, alcohol and distractions, seat belts, lights, weather and accidents (drv.py my safe-driving)."""
import drv
from sci_common import item
from my_drv_d1 import ctx
from my_drv_d2 import GEN, pick3, qa_ctx

GEN3 = [x for x in GEN if "rain" not in x and "night" not in x]
GENL = [x for x in GEN3 if "probation" not in x and "hired" not in x and "passengers" not in x]


def U(*a, **k):
    return drv.U("my", *a, **k)


def yn(R, ok, q, why, extra=("Only at night", "Only with an instructor's permission")):
    a = "Yes" if ok else "No"
    return item(q, a, ["No" if ok else "Yes"] + list(extra), why)


# ================================================================ licences and demerit points
LIC_QA = [
    ("How old must you be to get a Class D licence for a car?", "At least 17 years old", ["At least 16 years old", "At least 18 years old", "At least 21 years old"],
     "The minimum age for a car (Class D or DA) licence is 17."),
    ("Which licence do you get after passing the theory test (Bahagian 1)?", "A learner driver's licence (LDL)", ["A probationary licence (PDL)", "A competent driving licence (CDL)", "A vocational licence (GDL)"],
     "Passing the computerised theory test gives you a learner driver's licence (LDL), so you can start practical training."),
    ("Which licence do you get after passing the practical tests (Bahagian 2 and 3)?", "A probationary driving licence (PDL)", ["A learner driver's licence (LDL)", "A vocational licence (PSV)", "A conductor's licence"],
     "After the circuit and road tests, JPJ issues a probationary driving licence (PDL)."),
    ("How long is a probationary driving licence (PDL) valid?", "Two years", ["One year", "Six months", "Five years"],
     "A PDL is valid for two years. Then you can get a competent driving licence (CDL) if you have no KEJARA problems."),
    ("Which licence do you get after the probation period?", "A competent driving licence (CDL)", ["A learner driver's licence (LDL)", "A second probationary licence", "A vocational licence (PSV)"],
     "After two years on a PDL, you can apply for a competent driving licence (CDL)."),
    ("What plate must a driver with a probationary licence display?", "A P plate", ["An L plate", "No plate", "A red triangle"],
     "P-licence holders must display a P plate on the front and the back of the vehicle."),
    ("What plate must a learner driver display?", "An L plate", ["A P plate", "A green plate", "No plate"], "Learner drivers display L plates while training."),
    ("Where must you learn to drive a car?", "At a driving institute approved by JPJ", ["With any friend on the road", "Alone, after the theory test", "Only on expressways"],
     "Learners train with an instructor of a JPJ-approved driving institute (institut memandu)."),
    ("What is KEJARA?", "The demerit points system for traffic offences", ["A road tax payment", "A type of driving licence", "A car insurance plan"],
     "KEJARA (Sistem Pemberian Mata Demerit Kesalahan Jalan Raya) gives demerit points for traffic offences."),
    ("What happens to a probationary licence (PDL) that reaches 20 demerit points?", "It is revoked", ["It is suspended for one week", "Nothing; points apply only to CDL holders", "The driver pays a small fee and keeps it"],
     "A P licence is revoked when the KEJARA points reach 20. There is no step of suspension first."),
    ("What happens to a competent licence (CDL) that reaches 20 demerit points?", "It is suspended", ["It is cancelled for life", "Nothing happens", "It changes into a P licence"],
     "CDL holders are suspended at 20 points; repeated suspensions lead to longer bans and finally revocation."),
    ("What is the computerised theory test of the KPP?", "A 50-question test on traffic rules, signs and safe driving", ["A test of driving on a circuit", "An eye test only", "A car inspection"],
     "The theory test (Bahagian 1) has 50 multiple-choice questions; the car pass mark is 42."),
    ("How many correct answers do you need to pass the car theory test?", "42 out of 50", ["40 out of 50", "35 out of 50", "50 out of 50"], "The pass mark for the car theory test is 42 out of 50."),
    ("What must you have before driving a car on the road?", "A valid licence, valid road tax and valid insurance", ["Only a valid licence", "Only road tax", "Only insurance"],
     "Your licence, the road tax (LKM) and the insurance of the vehicle must all be valid."),
    ("What is the Bahagian 2 of the driving test?", "The circuit test (ujian litar)", ["The road test", "The theory test", "The eye test"],
     "Bahagian 2 is the circuit test: parking, the slope and the three-point turn. Bahagian 3 is the road test."),
]
LIC_TF = [
    "you must be at least [17|16|18|21] years old for a Class D car licence",
    "after passing the theory test you get a [learner driver's licence (LDL)|probationary licence (PDL)|competent licence (CDL)|vocational licence]",
    "after passing the practical tests you get a [probationary licence (PDL)|learner driver's licence|competent licence for life|vocational licence]",
    "a probationary licence (PDL) is valid for [two years|one year|six months|five years]",
    "after the probation period you can get a [competent driving licence (CDL)|second PDL|new LDL|conductor's licence]",
    "a driver with a probationary licence displays a [P plate|L plate|red plate|no plate]",
    "a learner driver displays an [L plate|P plate|E plate|R plate]",
    "learners train at a [driving institute approved by JPJ|petrol station|car park only|shopping centre]",
    "the demerit points system in Malaysia is called [KEJARA|AES|MySikap|LKM]",
    "a probationary licence is revoked at [20|10|15|30] KEJARA demerit points",
    "a competent licence (CDL) is suspended at [20|10|15|40] KEJARA demerit points",
    "the car theory test has [50|40|30|100] questions",
    "to pass the car theory test you need [42|40|35|50] correct answers",
    "Bahagian 2 of the driving test is the [circuit test|road test|theory test|eye test]",
    "before driving, your licence, road tax and [insurance|parking coupons|toll card|phone] must be valid",
]

def points(R, lv):
    tot = R.choice([4, 6, 8, 10, 12, 14, 15, 16, 25, 26, 28, 30, 32, 35])
    prob = R.random() < 0.5
    who = "a driver with a probationary licence (P)" if prob else "a driver with a competent licence (CDL)"
    out = tot >= 20
    a = ("The licence is revoked" if prob else "The licence is suspended") if out else "The licence is kept, but the points are recorded"
    w = [x for x in ["The licence is revoked", "The licence is suspended", "The licence is kept, but the points are recorded", "Nothing happens; points apply only to taxis"] if x != a]
    return item("Suppose %s has %d KEJARA demerit points. What happens?" % (who, tot), a, w,
                "A P licence is revoked when it reaches 20 KEJARA points; a CDL is suspended at 20 points.")


def pts_sum(R, lv):
    a, b = R.sample(range(2, 16), 2)
    tot = a + b
    ws = pick3(R, [str(x) for x in (tot + 2, tot - 2, tot + 4, max(a, b), tot * 2)], str(tot))
    if not ws:
        return None
    return item("Suppose a driver gets %d demerit points for one offence and %d for another. How many points is that in total?" % (a, b), str(tot), ws,
                "%d + %d = %d points. At 20 points a P licence is revoked and a CDL is suspended." % (a, b, tot))


STEPS = ["attend the KPP01 theory course", "pass the computerised theory test", "get a learner driver's licence (LDL)", "pass the circuit and road tests",
         "drive with a probationary licence (P) for two years", "get a competent driving licence (CDL)"]


def steps(R, lv):
    i = R.randrange(len(STEPS) - 1)
    a = STEPS[i + 1]
    w = [x for x in STEPS if x != a and x != STEPS[i]]
    R.shuffle(w)
    return item("You want a car driving licence in Malaysia. What comes straight after you %s?" % STEPS[i], a[0].upper() + a[1:], [x[0].upper() + x[1:] for x in w[:3]],
                "The order is: KPP01 course, theory test, LDL, circuit and road tests, two years on a P licence, then a CDL.")


# ================================================================ alcohol, drugs and distractions
ALC_QA = [
    ("What is the legal limit of alcohol in the breath for drivers in Malaysia?", "22 micrograms of alcohol in 100 millilitres of breath",
     ["35 micrograms in 100 millilitres", "50 micrograms in 100 millilitres", "There is no breath limit"],
     "Since October 2020 the limits are 22 micrograms per 100 ml of breath, 50 mg per 100 ml of blood and 67 mg per 100 ml of urine."),
    ("What is the legal limit of alcohol in the blood for drivers in Malaysia?", "50 milligrams of alcohol in 100 millilitres of blood",
     ["80 milligrams in 100 millilitres", "22 milligrams in 100 millilitres", "100 milligrams in 100 millilitres"], "The blood limit is 50 mg in 100 ml."),
    ("May you refuse a breath test when a police officer asks you to take one?", "No; refusing is an offence", ["Yes, if you have not drunk much", "Yes, at night", "Yes, if you are on a P licence"],
     "Refusing a breath, blood or urine test is an offence with heavy penalties."),
    ("What is the safest choice if you plan to drink alcohol?", "Do not drive; take public transport or a taxi", ["Drink coffee and then drive", "Drive slowly", "Wait 10 minutes"],
     "Only time removes alcohol from your body. The safest choice is not to drive at all."),
    ("How does alcohol affect your driving?", "It slows your reactions and makes you take more risks", ["It improves your concentration", "It has no effect in small amounts", "It makes you see better at night"],
     "Even a little alcohol affects judgement, coordination and reaction time."),
    ("Your doctor gives you medicine that causes drowsiness. What should you do?", "Do not drive until it is safe", ["Drive with the windows open", "Drive only on expressways", "Drink coffee and drive"],
     "Many medicines cause drowsiness. Read the label and ask your doctor."),
    ("May you hold a mobile phone to make a call while driving?", "No", ["Yes, if the call is short", "Yes, at a red light", "Yes, on an expressway"],
     "Holding and using a mobile phone while driving is an offence that carries KEJARA demerit points."),
    ("You feel very sleepy while driving. What should you do?", "Stop in a safe place and rest", ["Turn up the radio", "Drive faster to get home", "Open the window and keep going"],
     "Tiredness causes many accidents. Plan breaks on long drives."),
    ("Your phone rings while you are driving. What should you do?", "Let it ring, or stop in a safe place before you answer", ["Answer it quickly", "Text back at the next red light", "Hold it on your lap"],
     "Do not hold or use the phone while the vehicle is moving."),
    ("Which of these is a distraction while driving?", "Setting the GPS while the car is moving", ["Checking your mirrors", "Looking well ahead", "Keeping both hands on the wheel"],
     "Set the GPS before you move off."),
    ("Why is drink driving so dangerous?", "It makes you more likely to crash and hurt yourself or others", ["It only makes driving slower", "It is only a problem at night", "It only affects new drivers"],
     "Drink driving is a serious offence with heavy fines, jail and disqualification."),
]
ALC_TF = [
    "the breath alcohol limit is [22|35|50|80] micrograms per 100 ml",
    "the blood alcohol limit is [50|80|22|100] milligrams per 100 ml",
    "refusing a breath test when a police officer asks is [an offence|allowed at night|allowed for P drivers|a free choice]",
    "the only thing that removes alcohol from the body is [time|coffee|cold water|fresh air]",
    "holding a mobile phone while driving is [an offence|allowed at red lights|allowed on expressways|allowed for short calls]",
    "if you feel very sleepy while driving you should [stop in a safe place and rest|drive faster|turn up the radio|open the window and keep going]",
    "the GPS should be set [before you move off|while driving|at the next junction|by looking down often]",
    "medicine that causes drowsiness [can make driving unsafe|has no effect|improves driving|matters only at night]",
    "drink driving can lead to [jail and disqualification|a warning only|free classes|nothing]",
    "the safest choice after drinking alcohol is [not to drive|to drive slowly|to drink coffee|to wait ten minutes]",
]

DRINKS = ["one can of beer", "two glasses of wine", "a few cocktails at a party", "one glass of whisky", "two cans of beer at dinner"]
DIST = [("eating nasi lemak", "Distraction: finish eating before you drive"), ("reading a text message", "Distraction: do not use the phone while driving"),
        ("adjusting the GPS", "Distraction: set it before you move off"), ("turning to talk to a child in the back seat", "Distraction: stop safely first"),
        ("putting on make-up at a red light", "Distraction: you must be ready to move when the light changes"),
        ("watching a video on the phone holder", "Distraction: never watch videos while driving")]


def drink(R, lv):
    d = R.choice(DRINKS)
    when = R.choice(["half an hour later", "an hour later", "after drinking a strong coffee", "after a short walk", "right away"])
    a = R.choice(["No; take a taxi or public transport instead", "No; do not drive after drinking"])
    w = ["Yes, if you drive slowly", "Yes, if you feel fine", "Yes, if you drink water first"]
    return item("You have had %s. You want to drive home %s. Should you?" % (d, when), a, w,
                "Alcohol stays in your body for hours and only time removes it. Coffee, water or fresh air do not help.")


def breath(R, lv):
    if R.random() < 0.5:
        v = R.choice([10, 15, 18, 21, 23, 25, 30, 35, 40, 48])
        over = v > 22
        q = "A driver's breath test shows %d micrograms of alcohol in 100 ml of breath. Is the driver over the legal limit?" % v
        why = "The breath limit is 22 micrograms per 100 ml."
    else:
        v = R.choice([30, 40, 45, 49, 52, 60, 70, 80, 95, 120])
        over = v > 50
        q = "A driver's blood test shows %d milligrams of alcohol in 100 ml of blood. Is the driver over the legal limit?" % v
        why = "The blood limit is 50 milligrams per 100 ml."
    a = "Yes" if over else "No, but alcohol still affects driving"
    w = [x for x in ["Yes", "No, but alcohol still affects driving", "Only if the driver has a P licence", "Only at night"] if x != a]
    return item(q, a, w, why + " Any alcohol makes driving less safe.")


TIRED = ["after a 12-hour night shift", "after only four hours of sleep", "at 3 am after a long party", "after a long drive back from Johor Bahru", "after taking cough medicine that causes drowsiness",
         "after a heavy lunch on a hot afternoon"]


def tired(R, lv):
    t = R.choice(TIRED)
    a = "Rest first, or let someone else drive or take a taxi"
    w = ["Drive with the windows open and the radio loud", "Drink coffee and drive faster to get home quickly", "Drive on the road shoulder so you can stop quickly"]
    return item("You need to drive home %s and you feel very sleepy. What should you do?" % t, a, w, "Tiredness slows reactions like alcohol does. Rest, or find another way home.")


def distract(R, lv):
    act, a = R.choice(DIST)
    w = [x for x in ["Fine, as long as you are careful", "Fine at low speed", "Fine on an empty road", "Fine if a passenger watches the road"]]
    R.shuffle(w)
    return item("Another driver is %s while driving. Is this safe?" % act, "No. " + a, w[:3], "Anything that takes your eyes, hands or mind off driving is a distraction.")


# ================================================================ seat belts and passengers
BELT_QA = [
    ("Who must wear a seat belt in a car?", "The driver and every passenger, in the front and the back", ["Only the driver", "Only front-seat passengers", "Only children"],
     "Everyone in the car must wear a seat belt or use a suitable child restraint."),
    ("Children below what height must use an approved child restraint or booster seat?", "135 cm", ["120 cm", "150 cm", "100 cm"],
     "Since 2020, children shorter than 135 cm must use an approved child restraint system (CRS) in private cars."),
    ("Who is responsible for making sure child passengers are properly restrained?", "The driver", ["The child", "The front-seat passenger", "Nobody"],
     "The driver must make sure children use proper restraints."),
    ("Where is the safest place for a rear-facing baby seat?", "In the back seat", ["In the front seat in front of an airbag", "On a passenger's lap", "In the boot"],
     "Never put a rear-facing baby seat in front of an active airbag."),
    ("May a passenger hold a baby on their lap instead of using a child seat?", "No", ["Yes, on short trips", "Yes, in the back seat", "Yes, at low speed"],
     "In a crash a baby cannot be held. Use an approved child restraint."),
    ("Why should you wear a seat belt even on a short trip?", "Most crashes happen close to home and at low speeds", ["It is only needed on expressways", "It is only for passengers", "It saves fuel"],
     "A seat belt reduces injuries in a crash at any speed."),
    ("How should the lap part of a seat belt be worn?", "Low across the hips", ["Across the stomach", "Behind the back", "Under one arm"],
     "The lap belt goes low across the hips and the shoulder belt across the chest."),
    ("Where should the head restraint be adjusted?", "So that its centre is about level with the top of your ears", ["As low as possible", "Behind your neck", "Removed for comfort"],
     "A correctly adjusted head restraint helps prevent neck injury."),
]
BELT_TF = [
    "seat belts must be worn by [everyone in the car|only the driver|only front passengers|only children]",
    "children below [135 cm|150 cm|100 cm|120 cm] must use an approved child restraint",
    "the [driver|child|front passenger|car owner at home] is responsible for restraining child passengers",
    "a rear-facing baby seat must never be placed in front of an active [airbag|window|speaker|mirror]",
    "holding a baby on your lap in a moving car is [unsafe and not allowed|safe at low speed|allowed in the back|allowed on short trips]",
    "the lap belt should be worn [low across the hips|across the stomach|behind the back|under the arm]",
    "most crashes happen [close to home|on long trips only|only on expressways|only at night]",
    "the centre of the head restraint should be level with the top of your [ears|shoulders|chin|knees]",
]

PASS = [("a 6-year-old child who is 1.15 m tall", False), ("a 10-year-old child who is 1.40 m tall", True), ("a 4-year-old child who is 1.05 m tall", False),
        ("an adult passenger in the back seat", True), ("a 9-year-old child who is 1.30 m tall", False), ("a 12-year-old child who is 1.50 m tall", True)]


def belt(R, lv):
    age = R.randrange(3, 13)
    h = R.choice([x / 100 for x in range(95, 161, 5) if x != 135])
    who, ok = "%s %d-year-old child who is %.2f m tall" % ("an" if age in (8, 11) else "a", age, h), h > 1.35
    if R.random() < 0.15:
        who, ok = R.choice(PASS)
    seat = R.choice(["front", "back"])
    a = "Yes, the adult seat belt is enough" if ok else "No, they need an approved child restraint"
    w = [x for x in ["Yes, the adult seat belt is enough", "No, they need an approved child restraint", "Yes, and no belt is needed on short trips",
                     "Only if an adult holds them on their lap"] if x != a]
    return item("You are driving with %s in the %s seat. May they use only the adult seat belt?" % (who, seat), a, w,
                "Children shorter than 135 cm must use an approved child restraint. Taller passengers wear the seat belt.")


SEATS = [("a rear-facing baby seat", "the front passenger seat with an active airbag", False, "Never put a rear-facing baby seat in front of an active airbag."),
         ("a rear-facing baby seat", "the back seat", True, "The back seat is the safest place for a baby seat."),
         ("a forward-facing child seat", "the back seat", True, "The back seat is the safest place for children."),
         ("a booster seat", "the back seat", True, "A booster seat in the back is a good choice for a child below 135 cm.")]
KIDS = ["your baby niece", "a friend's baby", "your 1-year-old son", "your 2-year-old daughter", "your newborn grandson", "a friend’s newborn son"]


def seat(R, lv):
    t, where, ok, why = R.choice(SEATS)
    k = R.choice(KIDS)
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only on short trips", "Only if the child is asleep"] if x != a]
    return item("You are taking %s in %s. May you fit it in %s?" % (k, t, where), a, w, why)


# ================================================================ lights, weather and accidents
LIGHT_QA = [
    ("When must you switch on your headlights?", "From dusk to dawn, and whenever visibility is poor", ["Only after midnight", "Only on expressways", "Only when it is raining heavily"],
     "Use headlights from dusk to dawn (about 7 pm to 7 am), and in rain, haze or tunnels when visibility is poor."),
    ("When should you use your hazard warning lights?", "When your vehicle has broken down or is causing an obstruction", ["When you park illegally for a short time", "When driving in rain", "When you want to go straight at a junction"],
     "Hazard lights warn others that your vehicle is stopped and a hazard. Do not use them as an excuse to park."),
    ("When should you dip your headlights from high beam?", "When meeting oncoming traffic or following another vehicle", ["Never at night", "Only in tunnels", "Only on expressways"],
     "High beam dazzles other drivers. Dip it in good time."),
    ("What should you do in heavy rain?", "Slow down, switch on headlights and leave a bigger gap", ["Switch on hazard lights and drive at the limit", "Follow the car in front closely", "Brake hard to dry the brakes"],
     "Visibility and grip are poor in heavy rain."),
    ("You come to a flooded road. What should you do?", "Do not drive through if you cannot tell how deep it is; find another way", ["Drive through quickly", "Follow a lorry through", "Switch off the engine in the water"],
     "Flash floods can be deeper than they look and can stop your engine."),
    ("You are the first to arrive at a crash where someone is injured. What should you do?", "Make the area safe, call 999 and help the injured if you can",
     ["Drive away so you are not involved", "Move the injured person at once", "Take photos and leave"],
     "Switch on hazard lights, warn other traffic, call 999, and give first aid if you can."),
    ("Which number do you call for an ambulance, the fire brigade or the police in Malaysia?", "999", ["911", "1800", "119"], "999 is the emergency number in Malaysia for police, ambulance and fire."),
    ("From a mobile phone, which other number also connects you to the emergency services?", "112", ["911", "119", "1500"], "From a mobile phone you can dial 999 or 112."),
    ("You are involved in an accident. Within how long must you make a police report?", "Within 24 hours", ["Within 7 days", "Within 1 month", "Only if someone is hurt"],
     "Make a police report within 24 hours, even when only vehicles are damaged."),
    ("Your brakes become less effective after driving through deep water. What should you do?", "Drive slowly and press the brakes gently to dry them", ["Brake hard at high speed", "Ignore it", "Switch off the engine"],
     "Gentle braking at low speed dries the brakes."),
    ("When must you not use your horn?", "To show annoyance or to hurry other drivers", ["To warn someone of danger", "When a child is about to step out", "When a vehicle reverses towards you"],
     "Use the horn only to warn others of your presence."),
    ("What should you do when dazzled by the headlights of an oncoming car at night?", "Slow down and look towards the left edge of the road", ["Switch on high beam to dazzle back", "Close your eyes briefly", "Speed up to pass"],
     "Look to the left edge and slow down until you can see clearly again."),
]
LIGHT_TF = [
    "you must switch on headlights from [dusk to dawn|midnight to 5 am|11 pm to 3 am|noon to 2 pm]",
    "hazard warning lights are for when your vehicle [has broken down or is an obstruction|is parked illegally|is going straight|is in a hurry]",
    "you should dip your headlights when [meeting oncoming traffic|driving in a tunnel only|parking|overtaking]",
    "in heavy rain you should [slow down and leave a bigger gap|switch on hazard lights and keep your speed|follow closely|brake hard]",
    "if you cannot tell how deep a flooded road is you should [not drive through it|drive through quickly|follow a lorry|switch off the engine]",
    "999 is the emergency number for [police, ambulance and fire|the police only|taxis|road tax]",
    "from a mobile phone you can also dial [112|911|1800|119] for emergencies",
    "after an accident you must make a police report within [24 hours|7 days|1 month|1 year]",
    "after driving through deep water you should [brake gently at low speed|brake hard|ignore the brakes|switch off the engine]",
    "when dazzled by oncoming lights you should look towards the [left edge of the road|oncoming lights|right lane|sky]",
    "the horn should be used only to [warn others of danger|show annoyance|greet friends|hurry pedestrians]",
    "in haze with poor visibility you should switch on your [headlights|hazard lights while moving|interior light|high beam into traffic]",
]

TIMES = [(6, 30, True), (7, 30, False), (12, 0, False), (18, 30, False), (19, 15, True), (22, 0, True), (2, 0, True), (17, 0, False)]


WX = [(" and the weather is clear", False), (" and raining heavily", True), (" and there is thick haze", True), (" and you are driving into a tunnel", True),
      (" and the sky is bright", False), (" and visibility is good", False)]


def headl(R, lv):
    h, m = R.randrange(0, 24), R.choice([0, 10, 20, 30, 40, 50])
    need = h >= 19 or h < 7
    wtxt, wet = R.choice(WX)
    if need and not wet and "bright" in wtxt:
        wtxt = " and the street lights are on"
    ok = need or wet
    a = "Yes" if ok else "No, not unless visibility is poor"
    w = [x for x in ["Yes", "No, not unless visibility is poor", "Only on expressways", "Only high beam"] if x != a]
    t = "%d.%02d %s" % (h if h <= 12 else h - 12, m, "am" if h < 12 else "pm")
    return item("It is %s%s. Must you switch on your headlights?" % (t, wtxt), a, w,
                "Headlights must be on from dusk to dawn (about 7 pm to 7 am) and whenever visibility is poor, for example in heavy rain or haze.")


CRASH = [("A car has crashed into a lamp post and the driver is bleeding.", "Call 999 and give first aid if you can"),
         ("Two cars have collided; nobody is hurt but they block a lane.", "Exchange particulars, move the cars safely out of the way and make a police report within 24 hours"),
         ("A motorcyclist has fallen and is lying on the road.", "Warn other traffic, call 999 and do not remove the rider's helmet unless necessary"),
         ("Someone has hit your parked car and driven off.", "Note the number plate if you can and make a police report"),
         ("A car is on fire after a crash.", "Keep people away from the car and call 999"),
         ("You knock down a pedestrian at a crossing.", "Stop, call 999, help the pedestrian and make a police report")]


LUSE = [("You have broken down on the road shoulder of an expressway.", "Hazard warning lights"), ("You are driving at night on a dark road with no traffic ahead.", "High beam"),
        ("You are driving at night and a car is coming towards you.", "Dipped headlights (low beam)"), ("You are driving in heavy rain in the afternoon.", "Dipped headlights (low beam)"),
        ("You are driving through a road tunnel.", "Dipped headlights (low beam)"), ("You are following another car closely at night in the city.", "Dipped headlights (low beam)"),
        ("Your car has stopped in a lane after a crash.", "Hazard warning lights"), ("You are driving on an unlit country road at night with nothing ahead.", "High beam")]
LOPTS = ["Hazard warning lights", "High beam", "Dipped headlights (low beam)", "No lights at all", "Interior light only"]


def lights_use(R, lv):
    q, a = R.choice(LUSE)
    w = [x for x in LOPTS if x != a]
    R.shuffle(w)
    return item(q + " Which lights should you use?", a, w[:3], "High beam only when nothing is ahead; dip for other traffic; hazard lights only when stopped as a hazard.")


EMER = [("someone is badly hurt", "Call 999 (or 112 from a mobile)"), ("a car is on fire", "Call 999 (or 112 from a mobile)"),
        ("a driver who caused a crash is driving away", "Note the number plate and report it to the police"),
        ("a person has collapsed and is not breathing", "Call 999 and start CPR if you are trained"),
        ("you see a drunk driver weaving across lanes", "Call 999 when it is safe and give the number plate"),
        ("only your bumper was scratched and nobody is hurt", "Exchange particulars and make a police report within 24 hours")]
EOPTS = list(dict.fromkeys([x[1] for x in EMER])) + ["Drive away so you are not involved", "Wait until the next day before doing anything"]


def emer(R, lv):
    sit, a = R.choice(EMER)
    w = [x for x in EOPTS if x != a]
    R.shuffle(w)
    return item("At a road accident, %s. What should you do first?" % sit, a, w[:3], "999 (or 112 from a mobile) reaches police, ambulance and fire. Make a police report within 24 hours.")


def crash(R, lv):
    q, a = R.choice(CRASH)
    w = [x[1] for x in CRASH if x[1] != a]
    R.shuffle(w)
    return item(q + " What should you do?", a, w[:3], a + ".")


UNITS = [
    U("licences-and-demerit-points", 1, "Driving Licences, Probation and KEJARA Demerit Points", "Licences and Demerit Points",
      "KPP theory test practice on getting a driving licence in Malaysia: KPP01, theory test, LDL, PDL and CDL, L and P plates, and KEJARA demerit points.",
      "Theory test, LDL, PDL, then CDL", "Age rules, the KPP steps, the LDL, the two-year P licence, the CDL, L and P plates, and the KEJARA demerit points.",
      "Driving licences, probation and the KEJARA demerit points system",
      ["The order: <b>KPP01</b> course, <b>theory test</b>, <b>LDL</b>, circuit and road tests, <b>two years on a P licence</b>, then a <b>CDL</b>.",
       "<b>KEJARA</b>: a P licence is <b>revoked</b> at 20 points; a CDL is <b>suspended</b> at 20 points.",
       "Your licence, <b>road tax</b> and <b>insurance</b> must all be valid."],
      [("A driver with a P licence reaches 20 KEJARA points. What happens?", ["P licences are not suspended first", "20 points is the limit"], "The licence is revoked")],
      ["Thinking the P licence lasts one year.", "Thinking a P licence is only suspended at 20 points.", "Driving on the road with an LDL but without an L plate."],
      [("What is the KPP theory test?", "The computerised test (Bahagian 1) on traffic rules, signs and safe driving. The car test has 50 questions and the pass mark is 42."),
       ("What is KEJARA?", "The demerit points system for traffic offences. A P licence is revoked at 20 points and a CDL is suspended at 20 points.")],
      dict(qa=LIC_QA, tf=LIC_TF, topic="licences and demerit points"),
      [(16, ctx(points, GENL)), (14, ctx(pts_sum, GENL)), (12, ctx(steps, GENL)), (14, ctx(qa_ctx(LIC_QA), GENL))]),
    U("alcohol-drugs-and-distractions", 2, "Alcohol, Drugs, Fatigue and Mobile Phones", "Alcohol, Drugs and Distractions",
      "KPP theory test practice on the Malaysian drink driving limits, drugs and medicine, fatigue and mobile phones while driving, with 1000 questions and answers.",
      "If you drink, do not drive", "Breath and blood alcohol limits, breath tests, the effects of alcohol and drugs, fatigue, mobile phones and other distractions.",
      "Alcohol, drugs, fatigue and distractions",
      ["Limits since 2020: <b>22 µg per 100 ml of breath</b> or <b>50 mg per 100 ml of blood</b>. The safest choice is not to drink at all.",
       "Refusing a <b>breath test</b> is an offence. Holding a <b>mobile phone</b> while driving is an offence.",
       "If you feel <b>sleepy</b>, stop in a safe place (an R&R area) and rest."],
      [("You had two beers an hour ago and feel fine. Can you drive?", ["Alcohol stays in the body for hours", "Feeling fine does not mean you are safe"], "No; take a taxi or e-hailing car")],
      ["Using the old limits (35 µg and 80 mg).", "Believing coffee or water sobers you up.", "Answering the phone at a red light."],
      [("What are the alcohol limits?", "22 micrograms per 100 ml of breath, 50 milligrams per 100 ml of blood or 67 milligrams per 100 ml of urine."),
       ("May I use a phone holder?", "You may use a phone fixed in a holder for navigation without holding it, but do not touch or watch it while the vehicle is moving.")],
      dict(qa=ALC_QA, tf=ALC_TF, topic="alcohol and distractions"),
      [(20, ctx(drink, GEN)), (20, ctx(distract, GEN)), (14, ctx(qa_ctx(ALC_QA), GEN)), (16, ctx(breath, GEN)), (12, ctx(tired, GEN3))]),
    U("seat-belts-and-child-safety", 3, "Seat Belts, Child Restraints (CRS) and Passengers", "Seat Belts and Child Safety",
      "KPP theory test practice on seat belts in front and back, child restraint systems for children below 135 cm, baby seats and airbags, with 1000 questions.",
      "Everyone belts up; under 135 cm uses a CRS", "Seat belts in front and back, child restraint systems below 135 cm, baby seats and airbags, head restraints and the driver's duty.",
      "Seat belts, child restraints and passenger safety",
      ["<b>Everyone</b> in the car, front and back, must wear a seat belt.",
       "Since 2020, children <b>below 135 cm</b> must use an approved <b>child restraint system (CRS)</b>.",
       "Never put a <b>rear-facing baby seat</b> in front of an active airbag."],
      [("Your 8-year-old is 125 cm tall. What must they use?", ["The limit is 135 cm", "125 cm is below it"], "An approved child restraint or booster seat")],
      ["Holding a baby on your lap.", "Letting back-seat passengers ride without belts.", "Putting a baby seat in front of an airbag."],
      [("Do back-seat passengers need belts?", "Yes. Everyone in the car must wear a seat belt or use a child restraint."),
       ("Who is responsible if a child is not restrained?", "The driver must make sure children are properly restrained.")],
      dict(qa=BELT_QA, tf=BELT_TF, topic="seat belts and child safety"),
      [(30, ctx(belt, GEN)), (14, ctx(qa_ctx(BELT_QA), GEN)), (14, ctx(seat, GEN))]),
    U("lights-weather-and-accidents", 4, "Headlights, Rain, Haze, Floods and What to Do After an Accident", "Lights, Weather and Accidents",
      "KPP theory test practice on headlights, hazard lights, heavy rain, haze and flash floods, and what to do at an accident (999, 112 and the police report), with 1000 questions.",
      "Headlights on from dusk to dawn", "Headlights and high beam, hazard lights, heavy rain, haze and flash floods, the horn, and what to do at an accident.",
      "Lights, driving in bad weather and accidents",
      ["Headlights on from <b>dusk to dawn</b> and whenever visibility is poor (rain, haze, tunnels).",
       "Never drive into a <b>flooded road</b> if you cannot tell how deep it is.",
       "At an accident: make it safe, call <b>999</b> (or 112 from a mobile), and make a <b>police report within 24 hours</b>."],
      [("It is 6.30 am and still dark. Do you need headlights?", ["Headlights are needed from dusk to dawn"], "Yes")],
      ["Driving with hazard lights on in rain.", "Driving through a deep flood.", "Leaving the scene of an accident."],
      [("Which number do I call after a crash?", "999, or 112 from a mobile phone, for police, ambulance and fire."),
       ("Can I use hazard lights when it rains?", "Use headlights, not hazard lights, while moving. Hazard lights are for a stopped vehicle that is a hazard.")],
      dict(qa=LIGHT_QA, tf=LIGHT_TF, topic="lights, weather and accidents"),
      [(18, ctx(headl, GEN3)), (18, ctx(crash, GEN3)), (14, ctx(qa_ctx(LIGHT_QA), GEN)), (10, ctx(emer, GEN3))]),
]
