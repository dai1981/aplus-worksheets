# -*- coding: utf-8 -*-
"""Singapore Basic Theory Test practice, part 3: licences and demerit points, alcohol and distractions, seat belts, lights, weather and accidents (drv.py sg safe-driving)."""
import drv
from sci_common import item
from sg_drv_d1 import ctx
from sg_drv_d2 import GEN, pick3, qa_ctx

GEN3 = [x for x in GEN if "rain" not in x and "night" not in x]
GENL = [x for x in GEN3 if "probation" not in x and "hired" not in x]


def U(*a, **k):
    return drv.U("sg", *a, **k)


def yn(R, ok, q, why, extra=("Only at night", "Only with an instructor's permission")):
    a = "Yes" if ok else "No"
    return item(q, a, ["No" if ok else "Yes"] + list(extra), why)


# ================================================================ licences and demerit points
LIC_QA = [
    ("How old must you be to hold a Class 3 driving licence for a car?", "At least 18 years old", ["At least 16 years old", "At least 17 years old", "At least 21 years old"],
     "You must be at least 18 to get a car driving licence in Singapore."),
    ("Which test must you pass before you can apply for a provisional driving licence (PDL)?", "The Basic Theory Test (BTT)", ["The Final Theory Test (FTT)", "The practical driving test", "No test is needed"],
     "Pass the BTT first. Then you can get a PDL and start practical lessons."),
    ("Which test must you pass after the BTT and before the practical driving test for a car?", "The Final Theory Test (FTT)", ["The Riding Theory Test", "A medical test only", "No other test"],
     "For Class 3 or 3A, the order is BTT, then FTT, then the practical driving test."),
    ("How many questions are in the Basic Theory Test?", "50", ["40", "30", "100"], "The BTT has 50 multiple-choice questions in 50 minutes."),
    ("How many correct answers do you need to pass the BTT?", "45 out of 50", ["40 out of 50", "35 out of 50", "50 out of 50"], "The pass mark is 90%: 45 correct answers out of 50."),
    ("How long is a new driver on probation after getting a licence?", "One year", ["Six months", "Two years", "Three years"], "New drivers are on probation for 12 months and must display a P plate."),
    ("What plate must a new driver display during the probation period?", "A P plate", ["An L plate", "No plate", "A red triangle"], "The P (probationary) plate tells others that the driver is new."),
    ("What plate must a learner driver display?", "An L plate", ["A P plate", "A green plate", "No plate"], "Learner drivers display L plates while having lessons."),
    ("Who may accompany a learner driver on the road?", "A qualified driving instructor", ["Any friend with a licence", "Any passenger over 18", "Nobody; learners drive alone"],
     "Learners must be accompanied by a qualified instructor (from a driving school or a private instructor)."),
    ("From 1 January 2027, how many demerit points during probation lead to the licence being revoked?", "12 or more", ["13 or more", "24 or more", "18 or more"],
     "The revocation threshold for probationary drivers is lowered from 13 to 12 points from 1 January 2027."),
    ("From 1 January 2027, a driver who is not on probation is suspended after how many demerit points within 24 months?", "18 or more", ["24 or more", "12 or more", "30 or more"],
     "From 1 January 2027 the first suspension comes at 18 points within 24 months instead of 24."),
    ("How many demerit points does using a mobile phone while driving carry?", "12", ["4", "6", "24"], "Using a mobile communication device while driving carries 12 points and a fine, or prosecution in court."),
    ("How many demerit points does failing to obey a red traffic light carry?", "12", ["6", "4", "24"], "Beating a red light carries 12 demerit points."),
    ("What happens to a probationary driver whose licence is revoked?", "They must take and pass the theory and practical tests again", ["They pay a fine and keep driving", "They need only a new photo", "They lose 4 points"],
     "A revoked licence is invalid; the driver must start again with the tests."),
    ("Some offences committed in a school zone or silver zone carry what extra penalty?", "Two extra demerit points", ["A free warning", "Ten extra points", "Nothing extra"],
     "Specified offences that endanger pedestrians in school zones, silver zones and pedestrian crossings carry 2 extra points."),
    ("What must a driver be able to read with glasses if needed?", "A number plate from 25 metres", ["A road sign from 5 metres", "A book at arm's length", "Nothing; eyesight is not tested"],
     "Applicants must read a series of 6 letters and figures at 25 metres and tell red, amber and green apart."),
]
LIC_TF = [
    "you must be at least [18|16|17|21] years old for a Class 3 car licence",
    "you must pass the [Basic Theory Test|Final Theory Test|practical test|eye test only] before applying for a provisional driving licence",
    "for a car licence, the order of tests is BTT, then [FTT|the practical test|the BTT again|a medical test], then the practical test",
    "the BTT has [50|40|30|100] questions",
    "to pass the BTT you need [45|40|35|50] correct answers",
    "the probation period for new drivers lasts [one year|six months|two years|three years]",
    "a new driver on probation displays a [P plate|L plate|red plate|no plate]",
    "a learner driver displays an [L plate|P plate|E plate|R plate]",
    "a learner driver must be accompanied by a [qualified driving instructor|friend with a licence|family member over 18|passenger]",
    "from 1 January 2027 a probationary licence is revoked at [12|13|18|24] demerit points",
    "from 1 January 2027 a non-probationary driver is suspended at [18|24|12|30] demerit points within 24 months",
    "using a mobile phone while driving carries [12|4|6|24] demerit points",
    "failing to obey a red light carries [12|6|4|8] demerit points",
    "specified offences in school zones and silver zones carry [two|five|ten|no] extra demerit points",
    "applicants must be able to read a number plate at [25|10|50|5] metres",
    "a driver whose probationary licence is revoked must pass the [theory and practical tests again|eye test only|BTT only|nothing]",
]

PTS = [("using a mobile phone while driving", 12), ("beating a red light", 12), ("speeding by 15 km/h", 6), ("speeding by 25 km/h", 8), ("speeding by 35 km/h", 12),
       ("speeding by 45 km/h", 18), ("speeding by 55 km/h", 24)]


def points(R, lv):
    off = R.sample(PTS, 2) if R.random() < 0.5 else [R.choice(PTS)]
    tot = sum(p for _, p in off)
    prob = R.random() < 0.5
    lim = 12 if prob else 18
    who = "a new driver on probation" if prob else "a driver who is not on probation"
    names = " and ".join(o for o, _ in off)
    out = tot >= lim
    a = ("The licence is revoked" if prob else "The licence is suspended") if out else "The licence is kept, but the points are recorded"
    w = [x for x in ["The licence is revoked", "The licence is suspended", "The licence is kept, but the points are recorded", "Nothing happens; points apply only to taxis"] if x != a]
    return item("In 2027, %s gets demerit points for %s within the same year. What happens?" % (who, names), a, w,
                "Total: %d points. From 1 January 2027 a probationary licence is revoked at 12 points; others are suspended at 18 points within 24 months." % tot)


def pts_sum(R, lv):
    off = R.sample(PTS, 2)
    tot = sum(p for _, p in off)
    ws = pick3(R, [str(x) for x in (tot + 4, tot - 4, tot + 6, max(off[0][1], off[1][1]), tot * 2)], str(tot))
    if not ws:
        return None
    return item("A driver is caught %s and then %s. How many demerit points is that in total?" % (off[0][0], off[1][0]), str(tot), ws,
                "%s = %d points; %s = %d points; total %d." % (off[0][0].capitalize(), off[0][1], off[1][0], off[1][1], tot))


STEPS = ["pass the Basic Theory Test (BTT)", "get a provisional driving licence (PDL)", "pass the Final Theory Test (FTT)", "pass the practical driving test", "drive on probation for one year"]


def steps(R, lv):
    i = R.randrange(len(STEPS) - 1)
    a = STEPS[i + 1]
    w = [x for x in STEPS if x != a and x != STEPS[i]]
    R.shuffle(w)
    return item("You want a car driving licence in Singapore. What comes straight after you %s?" % STEPS[i], a[0].upper() + a[1:], [x[0].upper() + x[1:] for x in w[:3]],
                "The order is: BTT, provisional driving licence, FTT, practical driving test, then one year on probation with a P plate.")


# ================================================================ alcohol, drugs and distractions
ALC_QA = [
    ("What is the legal limit of alcohol in the breath for drivers in Singapore?", "35 micrograms of alcohol in 100 millilitres of breath",
     ["80 micrograms in 100 millilitres", "50 micrograms in 100 millilitres", "There is no breath limit"],
     "The limits are 35 micrograms per 100 ml of breath or 80 milligrams per 100 ml of blood."),
    ("What is the legal limit of alcohol in the blood for drivers in Singapore?", "80 milligrams of alcohol in 100 millilitres of blood",
     ["35 milligrams in 100 millilitres", "50 milligrams in 100 millilitres", "0 milligrams for everyone"], "The blood limit is 80 mg in 100 ml."),
    ("What is the safest choice if you plan to drink alcohol?", "Do not drive; take public transport or a taxi", ["Drink coffee and then drive", "Drive slowly", "Wait 10 minutes"],
     "Only time removes alcohol from your body. The safest choice is not to drive at all."),
    ("How does alcohol affect your driving?", "It slows your reactions and makes you take more risks", ["It improves your concentration", "It has no effect in small amounts", "It makes you see better at night"],
     "Even a little alcohol affects judgement, coordination and reaction time."),
    ("Your doctor gives you medicine that causes drowsiness. What should you do?", "Do not drive until it is safe", ["Drive with the windows open", "Drive only on expressways", "Drink coffee and drive"],
     "Many medicines cause drowsiness. Read the label and ask your doctor."),
    ("May you hold a mobile phone to make a call while driving?", "No", ["Yes, if the call is short", "Yes, at a red light", "Yes, on an expressway"],
     "Holding and using a mobile phone while driving is an offence with 12 demerit points."),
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
    "the breath alcohol limit is [35|80|50|20] micrograms in 100 millilitres of breath",
    "the blood alcohol limit is [80|35|50|100] milligrams in 100 millilitres of blood",
    "only [time|coffee|cold water|fresh air] removes alcohol from your body",
    "alcohol makes your reactions [slower|faster|more accurate|unchanged]",
    "holding a mobile phone while driving is [an offence|allowed at red lights|allowed for short calls|allowed on expressways]",
    "if you feel sleepy while driving you should [stop in a safe place and rest|drive faster|turn up the radio|open the window and continue]",
    "you should set your GPS [before you move off|while driving|at a junction|on the expressway]",
    "medicine that causes drowsiness [can make driving unsafe|has no effect|improves driving|matters only at night]",
    "drink driving can lead to [jail and disqualification|a warning only|free classes|nothing]",
    "the safest choice after drinking alcohol is [not to drive|to drive slowly|to drink coffee|to wait ten minutes]",
]

DRINKS = ["one can of beer", "two glasses of wine", "a few cocktails at a party", "one glass of whisky", "two cans of beer at dinner"]
DIST = [("eating a burger", "Distraction: finish eating before you drive"), ("reading a text message", "Distraction: do not use the phone while driving"),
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
        v = R.choice([20, 28, 33, 35, 36, 40, 45, 52, 60])
        over = v > 35
        q = "A driver's breath test shows %d micrograms of alcohol in 100 ml of breath. Is the driver over the legal limit?" % v
        why = "The breath limit is 35 micrograms per 100 ml."
    else:
        v = R.choice([50, 65, 78, 80, 85, 95, 110, 130])
        over = v > 80
        q = "A driver's blood test shows %d milligrams of alcohol in 100 ml of blood. Is the driver over the legal limit?" % v
        why = "The blood limit is 80 milligrams per 100 ml."
    a = "Yes" if over else "No, but alcohol still affects driving"
    w = [x for x in ["Yes", "No, but alcohol still affects driving", "Only if the driver is on probation", "Only at night"] if x != a]
    return item(q, a, w, why + " Any alcohol makes driving less safe.")


TIRED = ["after a 12-hour night shift", "after only four hours of sleep", "at 3 am after a long party", "after a long drive back from Malaysia", "after taking cough medicine that causes drowsiness",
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
    ("Children below what height must use an approved child restraint or booster seat?", "1.35 metres", ["1.20 metres", "1.50 metres", "1.00 metre"],
     "Children shorter than 1.35 m must use a suitable approved child restraint."),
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
    "children below [1.35 metres|1.50 metres|1.00 metre|1.20 metres] must use an approved child restraint",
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
                "Children shorter than 1.35 m must use an approved child restraint. Taller passengers wear the seat belt.")


SEATS = [("a rear-facing baby seat", "the front passenger seat with an active airbag", False, "Never put a rear-facing baby seat in front of an active airbag."),
         ("a rear-facing baby seat", "the back seat", True, "The back seat is the safest place for a baby seat."),
         ("a forward-facing child seat", "the back seat", True, "The back seat is the safest place for children."),
         ("a booster seat", "the back seat", True, "A booster seat in the back is a good choice for a child below 1.35 m.")]
KIDS = ["your baby niece", "a friend's baby", "your 1-year-old son", "your 2-year-old daughter", "your newborn grandson", "a friend’s newborn son"]


def seat(R, lv):
    t, where, ok, why = R.choice(SEATS)
    k = R.choice(KIDS)
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only on short trips", "Only if the child is asleep"] if x != a]
    return item("You are taking %s in %s. May you fit it in %s?" % (k, t, where), a, w, why)


# ================================================================ lights, weather and accidents
LIGHT_QA = [
    ("When must you switch on your headlights?", "From 7 pm to 7 am, and whenever visibility is poor", ["Only after midnight", "Only on expressways", "Only when it is raining heavily"],
     "Use headlights between 7 pm and 7 am, and in rain, haze or in tunnels when visibility is poor."),
    ("When should you use your hazard warning lights?", "When your vehicle has broken down or is causing an obstruction", ["When you park illegally for a short time", "When driving in rain", "When you want to go straight at a junction"],
     "Hazard lights warn others that your vehicle is stopped and a hazard. Do not use them as an excuse to park."),
    ("When should you dip your headlights from high beam?", "When meeting oncoming traffic or following another vehicle", ["Never at night", "Only in tunnels", "Only on expressways"],
     "High beam dazzles other drivers. Dip it in good time."),
    ("What should you do in heavy rain?", "Slow down, switch on headlights and leave a bigger gap", ["Switch on hazard lights and drive at the limit", "Follow the car in front closely", "Brake hard to dry the brakes"],
     "Visibility and grip are poor in heavy rain."),
    ("You come to a flooded road. What should you do?", "Do not drive through if you cannot tell how deep it is; find another way", ["Drive through quickly", "Follow a lorry through", "Switch off the engine in the water"],
     "Flash floods can be deeper than they look and can stop your engine."),
    ("You are the first to arrive at a crash where someone is injured. What should you do?", "Make the area safe, call 995 for an ambulance and help the injured if you can",
     ["Drive away so you are not involved", "Move the injured person at once", "Take photos and leave"],
     "Switch on hazard lights, warn other traffic, call 995 (ambulance) or 999 (police), and give first aid if you can."),
    ("Which number do you call for an ambulance or the fire service in Singapore?", "995", ["999", "911", "112"], "995 is for the Singapore Civil Defence Force (ambulance and fire); 999 is for the police."),
    ("Which number do you call for the police in Singapore?", "999", ["995", "911", "1800"], "999 is the police emergency number."),
    ("You are involved in an accident with damage only. What must you do?", "Stop, exchange particulars with the other driver and report to your insurer within 24 hours",
     ["Drive away if nobody is hurt", "Argue about who was wrong", "Move the cars before checking for injuries"],
     "You must stop and exchange particulars. Report the accident to your insurer within 24 hours."),
    ("Your brakes become less effective after driving through deep water. What should you do?", "Drive slowly and press the brakes gently to dry them", ["Brake hard at high speed", "Ignore it", "Switch off the engine"],
     "Gentle braking at low speed dries the brakes."),
    ("When must you not use your horn?", "To show annoyance or to hurry other drivers", ["To warn someone of danger", "When a child is about to step out", "When a vehicle reverses towards you"],
     "Use the horn only to warn others of your presence."),
    ("What should you do when dazzled by the headlights of an oncoming car at night?", "Slow down and look towards the left edge of the road", ["Switch on high beam to dazzle back", "Close your eyes briefly", "Speed up to pass"],
     "Look to the left edge and slow down until you can see clearly again."),
]
LIGHT_TF = [
    "you must switch on headlights from [7 pm to 7 am|9 pm to 5 am|midnight to 6 am|6 pm to 6 am only in rain]",
    "hazard warning lights are for when your vehicle [has broken down or is an obstruction|is parked illegally|is going straight|is in a hurry]",
    "you should dip your headlights when [meeting oncoming traffic|driving in a tunnel only|parking|overtaking]",
    "in heavy rain you should [slow down and leave a bigger gap|switch on hazard lights and keep your speed|follow closely|brake hard]",
    "if you cannot tell how deep a flooded road is you should [not drive through it|drive through quickly|follow a lorry|switch off the engine]",
    "995 is the emergency number for [ambulance and fire|the police|taxis|road tax]",
    "999 is the emergency number for [the police|ambulance only|the fire service only|breakdowns]",
    "after a damage-only accident you report to your insurer within [24 hours|7 days|1 month|1 hour]",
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
                "Headlights must be on from 7 pm to 7 am and whenever visibility is poor, for example in heavy rain or haze.")


CRASH = [("A car has crashed into a lamp post and the driver is bleeding.", "Call 995 and give first aid if you can"),
         ("Two cars have collided; nobody is hurt but they block a lane.", "Exchange particulars and move the cars safely out of the way, then report to the insurer"),
         ("A motorcyclist has fallen and is lying on the road.", "Warn other traffic, call 995 and do not remove the rider's helmet unless necessary"),
         ("Someone has hit your parked car and driven off.", "Note the number plate if you can and make a police report"),
         ("A car is on fire after a crash.", "Keep people away from the car and call 995"),
         ("You knock down a pedestrian at a crossing.", "Stop, call 995 for an ambulance, help the pedestrian and call 999 for the police")]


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


EMER = [("someone is badly hurt", "995"), ("a car is on fire", "995"), ("a driver who caused a crash is driving away", "999"), ("a person has collapsed and is not breathing", "995"),
        ("you see a drunk driver weaving across lanes", "999"), ("a crash has left glass and oil on the road and a car blocking a lane", "999"), ("a child is trapped in a car after a crash", "995")]


def emer(R, lv):
    sit, a = R.choice(EMER)
    w = [x for x in ["995", "999", "911", "112", "1800"] if x != a]
    R.shuffle(w)
    return item("At a road accident, %s. Which number should you call first?" % sit, a, w[:3], "995: ambulance and fire (SCDF). 999: police.")


def crash(R, lv):
    q, a = R.choice(CRASH)
    w = [x[1] for x in CRASH if x[1] != a]
    R.shuffle(w)
    return item(q + " What should you do?", a, w[:3], a + ".")


UNITS = [
    U("licences-and-demerit-points", 1, "Driving Licences, Probation and Demerit Points (DIPS)", "Licences and Demerit Points",
      "Singapore BTT practice on getting a driving licence: BTT, PDL, FTT and practical test, probation and P plates, and demerit points under DIPS from 2027.",
      "BTT, PDL, FTT, practical test, then probation", "Age and eyesight rules, the order of tests, L and P plates, probation, and demerit points and the 2027 thresholds.",
      "Driving licences, probation and the Driver Improvement Points System (DIPS)",
      ["The order: <b>BTT</b>, provisional driving licence, <b>FTT</b>, practical test, then <b>one year on probation</b> with a P plate.",
       "From <b>1 January 2027</b>: probationary licence revoked at <b>12 points</b>; others suspended at <b>18 points</b> within 24 months.",
       "A mobile phone or a red light costs <b>12 points</b>."],
      [("A new driver on probation gets 12 points for beating a red light in 2027. What happens?", ["12 points is the 2027 revocation threshold"], "The licence is revoked")],
      ["Thinking the P plate period is two years.", "Using the old 24-point threshold after 2026.", "Driving with a learner without a qualified instructor."],
      [("What is the BTT?", "The Basic Theory Test on traffic rules, signs and signals. It has 50 questions and you need 45 correct to pass."),
       ("What changes in 2027?", "From 1 January 2027 the first suspension comes at 18 points within 24 months, and probationary licences are revoked at 12 points.")],
      dict(qa=LIC_QA, tf=LIC_TF, topic="licences and demerit points"),
      [(16, ctx(points, GENL)), (14, ctx(pts_sum, GENL)), (12, ctx(steps, GENL)), (14, ctx(qa_ctx(LIC_QA), GENL))]),
    U("alcohol-drugs-and-distractions", 2, "Alcohol, Drugs, Fatigue and Mobile Phones", "Alcohol, Drugs and Distractions",
      "Singapore BTT practice on drink driving limits, drugs and medicine, fatigue and mobile phones while driving, with 1000 questions and answers.",
      "If you drink, do not drive", "Breath and blood alcohol limits, the effects of alcohol and drugs, fatigue, mobile phones and other distractions.",
      "Alcohol, drugs, fatigue and distractions",
      ["Limits: <b>35 µg per 100 ml of breath</b> or <b>80 mg per 100 ml of blood</b>. The safest choice is not to drink at all.",
       "Holding a <b>mobile phone</b> while driving carries <b>12 demerit points</b>.",
       "If you feel <b>sleepy</b>, stop in a safe place and rest."],
      [("You had two beers an hour ago and feel fine. Can you drive?", ["Alcohol stays in the body for hours", "Feeling fine does not mean you are safe"], "No; take a taxi or public transport")],
      ["Believing coffee or water sobers you up.", "Answering the phone at a red light.", "Driving on when very tired."],
      [("What are the alcohol limits?", "35 micrograms per 100 ml of breath or 80 milligrams per 100 ml of blood."),
       ("May I use a phone holder?", "You may use a phone fixed in a holder for navigation without holding it, but do not touch or watch it while the vehicle is moving.")],
      dict(qa=ALC_QA, tf=ALC_TF, topic="alcohol and distractions"),
      [(20, ctx(drink, GEN)), (20, ctx(distract, GEN)), (14, ctx(qa_ctx(ALC_QA), GEN)), (16, ctx(breath, GEN)), (12, ctx(tired, GEN3))]),
    U("seat-belts-and-child-safety", 3, "Seat Belts, Child Restraints and Passengers", "Seat Belts and Child Safety",
      "Singapore BTT practice on seat belts for every passenger, child restraints for children below 1.35 m, baby seats and airbags, with 1000 questions.",
      "Everyone belts up; under 1.35 m uses a child seat", "Seat belts in front and back, child restraints below 1.35 m, baby seats and airbags, head restraints and the driver's duty.",
      "Seat belts, child restraints and passenger safety",
      ["<b>Everyone</b> in the car, front and back, must wear a seat belt.",
       "Children <b>below 1.35 m</b> must use an approved child restraint or booster seat.",
       "Never put a <b>rear-facing baby seat</b> in front of an active airbag."],
      [("Your 8-year-old is 1.25 m tall. What must they use?", ["The limit is 1.35 m", "1.25 m is below it"], "An approved child restraint or booster seat")],
      ["Holding a baby on your lap.", "Letting back-seat passengers ride without belts.", "Putting a baby seat in front of an airbag."],
      [("Do back-seat passengers need belts?", "Yes. Everyone in the car must wear a seat belt or use a child restraint."),
       ("Who gets the fine if a child is not restrained?", "The driver is responsible for making sure children are properly restrained.")],
      dict(qa=BELT_QA, tf=BELT_TF, topic="seat belts and child safety"),
      [(30, ctx(belt, GEN)), (14, ctx(qa_ctx(BELT_QA), GEN)), (14, ctx(seat, GEN))]),
    U("lights-weather-and-accidents", 4, "Headlights, Rain, Floods and What to Do After an Accident", "Lights, Weather and Accidents",
      "Singapore BTT practice on headlights from 7 pm to 7 am, hazard lights, rain, haze and floods, and what to do at an accident (995 and 999), with 1000 questions.",
      "Headlights on from 7 pm to 7 am", "Headlights and high beam, hazard lights, heavy rain, haze and flash floods, the horn, and what to do at an accident.",
      "Lights, driving in bad weather and accidents",
      ["Headlights on from <b>7 pm to 7 am</b> and whenever visibility is poor.",
       "Never drive into a <b>flooded road</b> if you cannot tell how deep it is.",
       "At an accident: make it safe, call <b>995</b> for an ambulance or <b>999</b> for the police, and report to your insurer within <b>24 hours</b>."],
      [("It is 6.30 am and still dark. Do you need headlights?", ["Headlights are needed from 7 pm to 7 am"], "Yes")],
      ["Driving with hazard lights on in rain.", "Driving through a deep flood.", "Leaving the scene of an accident."],
      [("Which number do I call after a crash?", "995 for an ambulance or fire, 999 for the police."),
       ("Can I use hazard lights when it rains?", "Use headlights, not hazard lights, while moving. Hazard lights are for a stopped vehicle that is a hazard.")],
      dict(qa=LIGHT_QA, tf=LIGHT_TF, topic="lights, weather and accidents"),
      [(18, ctx(headl, GEN3)), (18, ctx(crash, GEN3)), (14, ctx(qa_ctx(LIGHT_QA), GEN))]),
]
