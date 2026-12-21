# -*- coding: utf-8 -*-
"""FRSC driver's licence test practice, part 3: licences and documents, alcohol, phones and fatigue,
night, rain and harmattan, seatbelts, children and crashes (drv.py ng safe-driving)."""
from ng_drv_d1 import U, ctx, pick3, GEN, WX, stop_dist
from ng_drv_d2 import num
from sci_common import item
from us_dmv import cap

PEOPLE = ["Chidi", "Amaka", "Tunde", "Halima", "Emeka", "Ngozi", "Musa", "Funmi", "Bola", "Aisha", "Ifeanyi", "Zainab"]


# ================================================================ licences, permits and documents
L_QA = [
    ("What must a learner driver display on the vehicle?", "An “L” sign on the front and back", ["A red flag on the roof", "Hazard lights at all times", "A sign saying “New driver”"],
     "The L sign warns other road users that the driver is still learning."),
    ("Who must sit beside a learner driver?", "A person who holds a valid driver’s licence for that class of vehicle",
     ["Any adult passenger", "Another learner", "Nobody, if the learner drives slowly"],
     "A learner may only drive with a licensed driver beside them."),
    ("What is the minimum age for a private car (Class B) driver’s licence?", "18 years", ["16 years", "17 years", "21 years"],
     "You must be at least 18 to get a driver’s licence for a private car."),
    ("What must you usually complete before you can apply for a driver’s licence?", "Training at an approved driving school",
     ["A first aid course only", "A year of driving without a permit", "Nothing at all"],
     "New drivers must learn at an accredited driving school and pass the tests."),
    ("For how long is a Nigerian driver’s licence usually issued?", "For 3 or 5 years", ["For 1 year only", "For life", "For 10 years"],
     "You choose a 3-year or 5-year licence and must renew it before it expires."),
    ("Which of these documents should you carry when you drive?", "Driver’s licence, vehicle licence, roadworthiness certificate and insurance certificate",
     ["Only your national ID card", "Only the receipt for the car", "Your school certificate"],
     "Officers may ask to see these documents at any time."),
    ("Which insurance is the minimum required by law for a vehicle?", "Third-party insurance", ["Comprehensive insurance", "Life insurance", "No insurance is required"],
     "Third-party insurance pays for injury or damage you cause to other people."),
    ("Which safety items should every car carry?", "A fire extinguisher, a C-caution sign (warning triangle), a spare tyre, a jack and a first aid box",
     ["Only a spare tyre", "A radio and a phone charger", "A loud horn only"],
     "These items are checked by officers and help you in an emergency."),
    ("What happens if you collect too many penalty points?", "Your licence can be suspended or withdrawn",
     ["Nothing, points only show on paper", "You get a bigger licence", "You must buy a new car"],
     "Offences add points to your record. Too many points lead to suspension or withdrawal of the licence."),
    ("May you drive with an expired driver’s licence?", "No, you must renew it before it expires",
     ["Yes, for up to a year", "Yes, if you drive slowly", "Yes, inside your own state"],
     "Driving with an expired licence is an offence."),
]
L_TF = [
    "a learner driver must display an [L|P|N|red] sign",
    "a learner must drive with a [licensed driver|any adult|another learner|traffic warden] beside them",
    "the minimum age for a private car licence is [18|16|17|21] years",
    "a driver’s licence is usually issued for [3 or 5|1 or 2|10|20] years",
    "the minimum insurance required by law is [third-party|comprehensive|life|travel] insurance",
    "a car should carry a fire extinguisher and a [C-caution sign|loud horn|flag|second radio]",
    "too many penalty points can lead to [suspension of the licence|a free new licence|a lower insurance fee|nothing]",
    ("you must renew your licence before it expires", "you may drive for a year with an expired licence"),
    ("learners must not drive on expressways", "learners may drive on expressways if they have an L sign"),
]
DOC = [("A road safety officer asks for proof that the car is fit to be on the road.", "The roadworthiness certificate"),
       ("An officer asks for proof that the car is registered and its licence is paid.", "The vehicle licence"),
       ("An officer asks for proof that injuries or damage you cause to others are covered.", "The insurance certificate"),
       ("An officer asks for proof that you may drive this class of vehicle.", "The driver’s licence"),
       ("You want to learn to drive on public roads before you have a licence.", "A learner’s permit"),
       ("You want to show that you completed training before applying for a licence.", "The driving school certificate")]


def document(R, lv):
    sit, a = R.choice(DOC)
    w = pick3(R, [x[1] for x in DOC], a)
    return item(sit + " Which document is needed?", a, w,
                "Carry your driver’s licence, the vehicle licence, the roadworthiness certificate and the insurance certificate when you drive.")


def expiry(R, lv):
    y0 = R.choice([2020, 2021, 2022, 2023, 2024, 2025, 2026])
    yrs = R.choice([3, 5])
    m = R.choice(["January", "March", "May", "July", "September", "November"])
    a = "In %s %d" % (m, y0 + yrs)
    w = ["In %s %d" % (m, y0 + x) for x in (1, 3, 5, 10) if x != yrs][:3]
    p = R.choice(PEOPLE)
    return item("%s got a %d-year driver’s licence in %s %d. When does it expire?" % (p, yrs, m, y0), a, w,
                "%d + %d = %d. Renew the licence before it expires." % (y0, yrs, y0 + yrs))


EQUIP = [("A fire extinguisher", True), ("A C-caution sign (warning triangle)", True), ("A spare tyre", True), ("A jack and wheel spanner", True),
         ("A first aid box", True), ("A seatbelt for each seat used", True), ("A second steering wheel", False), ("A siren", False),
         ("A flashing blue light", False), ("Tinted windows", False), ("A spare engine", False)]


def equipment(R, lv):
    if R.random() < 0.5:
        a = R.choice([x[0] for x in EQUIP if x[1]])
        w = R.sample([x[0] for x in EQUIP if not x[1]], 3)
        return item("Which of these should every private car carry?", a, w,
                    "A fire extinguisher, a C-caution sign, a spare tyre, a jack and a first aid box should be in every car. Sirens and flashing lights are for emergency vehicles.")
    a = R.choice([x[0] for x in EQUIP if not x[1]])
    w = R.sample([x[0] for x in EQUIP if x[1]], 3)
    return item("Which of these is NOT one of the items a private car should carry?", a, w,
                "Sirens and flashing lights are only for emergency vehicles; tinted windows need a permit. The other items should be in every car.")


ALC = [("You drank three bottles of beer at a wedding and feel fine.", "Do not drive; take a taxi or let a sober driver take you"),
       ("A friend offers you strong coffee so you can drive home after drinking.", "Refuse to drive, because coffee does not remove alcohol"),
       ("Your phone rings while you are driving on a busy road.", "Let it ring and call back when you have stopped safely"),
       ("You start to yawn and your eyes feel heavy on the Lagos–Ibadan Expressway.", "Stop in a safe place and rest"),
       ("Your pharmacist says your cough medicine may make you drowsy.", "Do not drive until you know it does not affect you"),
       ("A passenger offers to hold the phone so you can read a message.", "Ask the passenger to read it out or wait until you stop"),
       ("You have been driving for two hours without a break.", "Take a short break in a safe place")]


def alc_scene(R, lv):
    sit, a = R.choice(ALC)
    w = pick3(R, [x[1] for x in ALC] + ["Open the window and keep driving", "Drive slower and keep going"], a)
    return item(sit + " What should you do?", a, w, a + ".")


LEARN = [("A learner wants to practise on the expressway.", "No, learners must not drive on expressways"),
         ("A learner wants to drive alone to the shop.", "No, a licensed driver must sit beside the learner"),
         ("A learner has no L sign on the car.", "No, the L sign must be shown front and back"),
         ("A learner drives with a licensed driver beside her and L signs on the car.", "Yes, this is allowed"),
         ("A 17-year-old wants a private car licence.", "No, the minimum age is 18 years"),
         ("Your licence expired last month.", "No, renew it before you drive")]


def learner(R, lv):
    sit, a = R.choice(LEARN)
    w = pick3(R, [x[1] for x in LEARN] + ["Yes, if they drive slowly", "Yes, at night only"], a)
    return item(sit + " Is this allowed?", a, w, "Learners need an L sign, a licensed driver beside them and must keep off expressways. The minimum age is 18, and the licence must be valid.")


# ================================================================ alcohol, drugs, phone and fatigue
A_QA = [
    ("What is the legal blood alcohol limit for drivers in Nigeria?", "0.05 g per 100 ml of blood", ["0.5 g per 100 ml of blood", "0.08 g per 100 ml of blood", "There is no limit"],
     "The limit is 0.05 g per 100 ml of blood (0.05%). The safest choice is not to drink at all if you will drive."),
    ("What does alcohol do to a driver?", "It slows reactions and makes the driver overconfident",
     ["It makes reactions faster", "It improves night vision", "It only affects old drivers"],
     "Even a small amount of alcohol makes you react later and take more risks."),
    ("What sobers you up after drinking?", "Only time", ["Strong coffee", "A cold shower", "Driving with the windows open"],
     "The body needs time to remove alcohol. Coffee and cold water do not help."),
    ("May you use a hand-held phone while driving?", "No, it is an offence", ["Yes, if you drive slowly", "Yes, in traffic jams", "Yes, to send short messages"],
     "Using a phone takes your eyes, hands and mind off the road."),
    ("What should you do if you must make a phone call during a journey?", "Stop in a safe place before you use the phone",
     ["Hold the phone between your shoulder and ear", "Use it only at red lights", "Text instead of calling"],
     "Find a safe place to stop, then make the call."),
    ("How often should you take a break on a long journey?", "About every two hours", ["Every eight hours", "Only when you feel sleepy", "Never, to arrive sooner"],
     "Regular breaks keep you alert. Stop at once if you feel sleepy."),
    ("What should you do if you feel sleepy while driving?", "Stop in a safe place and rest", ["Open the window and drive faster", "Turn up the radio", "Drink alcohol to stay awake"],
     "Opening the window or playing music does not stop you from falling asleep. Only rest helps."),
    ("Which medicines can make driving dangerous?", "Medicines that cause drowsiness, such as some cough and allergy medicines",
     ["Only medicines bought in other countries", "No medicine affects driving", "Only vitamins"],
     "Read the label or ask a pharmacist before you drive."),
    ("What do Indian hemp and other drugs do to drivers?", "They slow reactions and distort judgement, and driving under them is an offence",
     ["They help you concentrate", "They only affect you at night", "They are allowed in small amounts"],
     "Never drive after taking drugs."),
]
A_TF = [
    "the legal blood alcohol limit for drivers is [0.05|0.5|0.08|0.8] g per 100 ml of blood",
    "after drinking, only [time|coffee|a cold shower|food] sobers you up",
    "alcohol makes your reactions [slower|faster|unchanged|perfect]",
    "using a hand-held phone while driving is [an offence|allowed in traffic|allowed below 30 km/h|allowed for texts]",
    "on a long journey take a break about every [two|eight|six|twelve] hours",
    "if you feel sleepy you should [stop and rest|open the window and drive on|drive faster|turn up the radio]",
    "medicines that cause [drowsiness|no side effects|vitamins|nothing] can make driving dangerous",
    ("you should not drive after taking drugs", "drugs in small amounts make driving safer"),
    ("texting while driving is dangerous", "texting while driving is safe at low speed"),
]


def blind_dist(R, lv):
    v = R.choice([40, 50, 60, 80, 100])
    t = R.choice([2, 3, 4, 5])
    d = round(v / 3.6 * t)
    a = "About %d metres" % d
    w = ["About %d metres" % x for x in sorted({round(v * t), round(v / 3.6), d * 2, max(5, d - 25)}) if x != d]
    R.shuffle(w)
    what = R.choice(["read a text message", "look down at your phone", "look for something on the floor", "read a message on WhatsApp"])
    return item("You drive at %d km/h and %s for %d seconds. About how far does the car travel while you are not looking at the road?" % (v, what, t), a, w[:3],
                "%d ÷ 3.6 ≈ %s m per second; × %d s ≈ %d m, driven blind." % (v, num(round(v / 3.6, 1)), t, d))


def breaks(R, lv):
    h = R.choice([4, 5, 6, 7, 8, 9])
    b = h // 2 if h % 2 == 0 else h // 2
    if h % 2 == 0:
        b -= 1
    b = max(1, -(-h // 2) - 1)
    a = "At least %d" % b
    w = ["At least %d" % x for x in sorted({b + 1, b + 2, max(0, b - 1), h}) if x != b][:3]
    route = R.choice(["Lagos to Abuja", "Kano to Port Harcourt", "Enugu to Lagos", "Abuja to Calabar", "Ibadan to Jos"])
    return item("You drive from %s, a journey of about %d hours. If you take a break about every two hours, how many breaks should you plan at least?" % (route, h), a, w,
                "%d hours split into stretches of at most two hours gives %d stretches, so %d breaks." % (h, -(-h // 2), b))


def hours_after(R, lv):
    c = R.choice([0.08, 0.1, 0.12, 0.15])
    rate = 0.015
    t = (c - 0.05) / rate
    hh = lambda x: "About 1 hour" if x == 1 else "About %d hours" % x
    a = hh(round(t))
    w = [hh(x) for x in sorted({round(t) + 2, round(t) + 4, max(1, round(t) - 1), round(c / rate)}) if x != round(t) and x >= 1][:3]
    if len(w) < 3:
        return None
    return item("After a party a driver’s blood alcohol is %s g per 100 ml. The body removes about 0.015 g per 100 ml each hour. "
                "About how long must the driver wait before the level is below the legal limit of 0.05?" % num(c), a, w,
                "(%s − 0.05) ÷ 0.015 ≈ %d hours. Even then, it is safest not to drive at all after drinking." % (num(c), round(t)))


# ================================================================ night, rain and harmattan
N_QA = [
    ("When must you switch on your headlights?", "From sunset to sunrise and when visibility is poor, for example in rain or harmattan haze",
     ["Only after midnight", "Only on expressways", "Only when the road has no streetlights"],
     "Lights help you see and help others see you."),
    ("When must you dip your headlights at night?", "When a vehicle is coming towards you or when you are following another vehicle",
     ["Never at night", "Only in towns", "Only when it rains"],
     "Full beam dazzles other drivers. Dip it so they are not blinded."),
    ("What should you do when you are dazzled by oncoming headlights?", "Slow down and look towards the left edge of your lane",
     ["Flash your full beam back", "Close your eyes for a moment", "Speed up to pass quickly"],
     "Looking away from the glare helps you keep to your lane."),
    ("How should you drive in thick harmattan haze?", "Slow down, use dipped headlights and keep a much longer gap",
     ["Use full beam so you can see further", "Drive faster to get out of the haze", "Follow the tail lights of the car in front closely"],
     "Full beam reflects off the haze. Dipped lights and a longer gap are safer."),
    ("What is aquaplaning?", "When a layer of water lifts the tyres off the road so that steering and braking stop working",
     ["When the car is washed", "When the engine gets too much water", "When you drive through a river on purpose"],
     "If it happens, ease off the accelerator, hold the steering straight and do not brake hard."),
    ("What should you do before driving through a flooded road?", "Check the depth; if you are not sure, do not drive through",
     ["Drive through fast to make a bow wave", "Follow the vehicle in front closely", "Switch off the engine and roll through"],
     "Even shallow, fast-flowing water can sweep a car away. Turn round and find another route."),
    ("What is the minimum legal tread depth of a tyre?", "1.6 mm", ["0.5 mm", "3 mm", "5 mm"],
     "Below 1.6 mm a tyre grips poorly, especially on wet roads."),
    ("Why should you not use a tyre that is very old even if the tread looks fine?", "The rubber hardens and cracks and the tyre can burst",
     ["Old tyres grip better", "There is no problem with old tyres", "Old tyres use less fuel"],
     "Check the manufacturing date on the sidewall. Many experts advise replacing tyres about 4 years after manufacture in hot climates."),
    ("What should you do after driving through deep water?", "Test your brakes gently at low speed",
     ["Brake hard at high speed", "Do nothing", "Pour water on the brakes"],
     "Wet brakes work poorly. Pressing gently a few times dries them."),
]
N_TF = [
    "headlights must be on from [sunset to sunrise|midnight to 4 a.m.|noon to sunset|only in towns]",
    "you must dip your headlights when [a vehicle comes towards you|the road is empty|you are alone|it is daytime]",
    "in harmattan haze use [dipped headlights|full beam|no lights|only hazard lights while moving]",
    "the minimum legal tread depth is [1.6|0.5|3|5] mm",
    "when dazzled you should look towards the [left edge of your lane|oncoming lights|sky|mirror]",
    "if you are not sure how deep a flood is you should [not drive through|drive through fast|follow another car|switch off the engine]",
    "after driving through water you should [test your brakes gently|brake hard|speed up|do nothing]",
    ("full beam dazzles other drivers", "full beam never affects other drivers"),
    ("in rain you need a longer stopping distance", "in rain your stopping distance becomes shorter"),
]


def tyre_date(R, lv):
    wk = R.randint(1, 52)
    yy = R.randint(18, 25)
    if R.random() < 0.5:
        a = "Week %d of 20%02d" % (wk, yy)
        w = ["Week %d of 20%02d" % (yy, wk) if wk <= 30 else "Week %d of 20%02d" % (wk, yy + 1),
             "Day %d of 20%02d" % (wk, yy), "Week %d of 20%02d" % (wk, yy - 1)]
        if len(set(w + [a])) < 4:
            return None
        return item("The DOT code on a tyre ends in <b>%02d%02d</b>. When was the tyre made?" % (wk, yy), a, w,
                    "The last four digits show the week and the year: week %d of 20%02d." % (wk, yy))
    now = 2026
    age = now - (2000 + yy)
    a = "About %d years" % age
    w = ["About %d years" % x for x in sorted({age + 1, age + 2, max(0, age - 1), wk % 10 + 1}) if x != age][:3]
    return item("In 2026 you check a tyre whose DOT code ends in <b>%02d%02d</b>. About how old is it?" % (wk, yy), a, w,
                "The last two digits give the year: 20%02d. In 2026 it is about %d years old.%s"
                % (yy, age, " Many experts advise replacing tyres about 4 years after manufacture in hot climates." if age >= 4 else ""))


def tread(R, lv):
    d = R.choice([0.8, 1.0, 1.2, 1.4, 1.8, 2.0, 2.5, 3.0, 4.0, 5.0])
    ok = d >= 1.6
    a = "Yes, it is above 1.6 mm" if ok else "No, it is below 1.6 mm"
    w = ["Yes, it is above 1.6 mm", "No, it is below 1.6 mm", "Yes, any tread is enough", "No, tyres must have at least 5 mm"]
    w = [x for x in w if x != a]
    return item("A tyre has %s mm of tread left. Is it legal?" % num(d), a, w, "The minimum legal tread depth is 1.6 mm. %s" % ("" if ok else "Replace the tyre."))


def lights_time(R, lv):
    sh, sm = R.choice([6, 7]), R.choice([5, 12, 18, 24, 31, 37, 44, 52])
    rh, rm = 6, R.choice([2, 9, 15, 22, 28, 36, 41])
    t = lambda h, m, ap: "%d:%02d %s" % (h, m, ap)
    sset, rise = t(sh, sm, "p.m."), t(rh, rm, "a.m.")
    k = R.randrange(4)
    cand = [("%d:%02d p.m." % (sh, max(0, sm - 20)), False), ("%d:%02d p.m." % (sh + 1, sm), True), ("%d:%02d a.m." % (rh, rm + 10 if rm < 49 else rm), False),
            ("%d:%02d a.m." % (rh, max(0, rm - 15)), True), ("11:30 p.m.", True), ("12:15 p.m.", False), ("%d:%02d p.m." % (sh - 1, sm), False)]
    on = [c for c, b in cand if b]
    off = [c for c, b in cand if not b]
    if k < 2:
        a = R.choice(on)
        w = R.sample(off, 3)
        q = "Which of these times must your headlights be on?"
    else:
        a = R.choice(off)
        w = R.sample(on, 3) if len(on) >= 3 else None
        q = "At which of these times are headlights not required on a clear day?"
    if not w:
        return None
    return item("The sun sets at %s today and rises at %s tomorrow. %s" % (sset, rise, q), a, w,
                "Headlights must be on from sunset (%s) to sunrise (%s), and also in rain or haze." % (sset, rise))


def night_scene(R, lv):
    rows = [("A car comes towards you at night and you have full beam on.", "Dip your headlights"),
            ("You are dazzled by a truck’s headlights.", "Slow down and look towards the left edge of your lane"),
            ("There is thick harmattan haze in the morning.", "Use dipped headlights and keep a longer gap"),
            ("Heavy rain starts and the road floods ahead. You cannot see how deep it is.", "Turn back and find another route"),
            ("Your car starts to aquaplane on a wet road.", "Ease off the accelerator and hold the steering straight"),
            ("You come round a bend at night and see a broken-down truck without lights.", "Slow down and pass with great care when the road is clear"),
            ("Herders are moving cattle across the road at dusk.", "Slow down, stop if needed and do not hoot")]
    sit, a = R.choice(rows)
    w = pick3(R, [x[1] for x in rows] + ["Switch on full beam", "Speed up to get through quickly", "Hoot and drive on"], a)
    return item(sit + " What should you do?", a, w, a + ".")


def wet_stop(R, lv):
    v = R.choice([40, 50, 60, 80, 100])
    react, brake = stop_dist(v)
    a = "About %d metres" % round(react + 2 * brake)
    w = ["About %d metres" % x for x in sorted({round(react + brake), round(2 * (react + brake)), round(react + 2 * brake) + 30, round(brake * 2)}) if x != round(react + 2 * brake)]
    if len(w) < 3:
        return None
    R.shuffle(w)
    return item("On a dry road at %d km/h your thinking distance is about %d m and your braking distance about %d m. On a wet road the braking distance is about twice as long. "
                "About how long is the stopping distance on the wet road?" % (v, round(react), round(brake)), a, w[:3],
                "%d + 2 × %d ≈ %d m. Only the braking part doubles." % (round(react), round(brake), round(react + 2 * brake)))


# ================================================================ seatbelts, children and crashes
C_QA = [
    ("Who must wear a seatbelt in a car?", "The driver and every passenger", ["Only the driver", "Only the driver and front passenger", "Only on expressways"],
     "Seatbelts save lives in every seat, front and back."),
    ("Where should children under 12 sit?", "In the back seat, with a suitable child seat or seatbelt",
     ["On the front passenger’s lap", "In the front seat", "Anywhere, if the car is slow"],
     "The back seat is safer for children. Never hold a child on your lap."),
    ("Why must you never hold a child on your lap in a moving car?", "In a crash you cannot hold the child and it may be thrown forward",
     ["It is only forbidden at night", "Children dislike it", "It is safe at low speed"],
     "Even at low speed, the force of a crash is far too strong to hold a child."),
    ("Which number can you call in an emergency anywhere in Nigeria?", "112", ["119", "199", "000"],
     "112 is the national emergency number. The FRSC emergency line is 122."),
    ("What should you do first at the scene of a crash?", "Make the scene safe: stop, switch on hazard lights and warn other traffic",
     ["Move all injured people at once", "Leave before the police come", "Take photos for social media"],
     "Protect yourself and the injured from other traffic before you help."),
    ("When should you move an injured person?", "Only if they are in immediate danger, such as from fire",
     ["Always, to get them into your car", "Never, even if the car is burning", "Only if they ask"],
     "Moving an injured person can make spinal injuries worse."),
    ("What must you do if you are involved in a crash in which someone is injured?", "Stop, help, call for help and report it to the police",
     ["Drive away quickly", "Wait for the next day to report", "Only report it if your car is damaged"],
     "Never leave the scene of a crash in which someone was injured."),
    ("What does the C-caution sign do at a crash or breakdown?", "It warns approaching drivers that there is a hazard ahead",
     ["It tells drivers to speed up", "It shows a parking place", "It is only used in towns"],
     "Place it well behind the vehicle so drivers have time to slow down."),
    ("A person at a crash is bleeding heavily from the arm. What should you do?", "Press firmly on the wound with a clean cloth",
     ["Give them something to drink", "Leave them alone", "Wash the wound with petrol"],
     "Firm pressure slows bleeding. Call for help."),
    ("Why should a motorcycle rider and passenger wear a crash helmet?", "It protects the head, which is the most common serious injury",
     ["It is only for the rider", "It keeps the sun off", "It is only needed on expressways"],
     "Both the rider and the passenger must wear a fastened helmet."),
]
C_TF = [
    "the driver and [every passenger|only the front passenger|only children|nobody] must wear a seatbelt",
    "children under 12 should sit in the [back seat|front seat|driver’s lap|boot]",
    "the national emergency number is [112|119|199|000]",
    "the FRSC emergency number is [122|112|199|221]",
    "at a crash scene you should first [make the scene safe|move all the injured|drive away|take photos]",
    "you should move an injured person only if they are in [immediate danger|pain|the sun|a hurry]",
    "to stop heavy bleeding you should [press firmly on the wound|give the person water|leave the wound open|wash the wound with petrol]",
    "on a motorcycle [the rider and the passenger|only the rider|only the passenger|nobody] must wear a helmet",
    ("you must not leave the scene of a crash where someone is injured", "you may leave a crash scene if your car still works"),
    ("a child must never be held on a lap in a moving car", "a child may sit on a lap at low speed"),
]


def crash_step(R, lv):
    steps = ["Stop safely and switch on your hazard lights", "Place the C-caution sign well behind the crash",
             "Call 112 or the FRSC on 122", "Help the injured without moving them unless they are in danger"]
    i = R.randrange(3)
    a = steps[i + 1]
    w = [x for x in steps if x != a] + ["Leave the scene before the police come"]
    w = [x for x in w if x != steps[i]]
    R.shuffle(w)
    return item("At the scene of a crash, you have just done this: “%s”. What is the next step?" % steps[i], a, w[:3],
                "The usual order is: " + "; ".join(steps) + ".")


def belt(R, lv):
    who = R.choice(["your 8-year-old niece", "your grandmother in the back seat", "a colleague in the back seat", "your 10-year-old son", "a passenger in the middle rear seat"])
    child = "year-old" in who
    rows = ["Make sure %s wears a seatbelt" % who, "Let %s sit without a belt because the trip is short" % who,
            "Let %s sit on the front passenger’s lap" % who if child else "Let %s sit on the driver’s lap" % who,
            "Ask %s to hold on to the seat in front" % who]
    a = rows[0]
    w = rows[1:]
    if child:
        a = "Seat %s in the back with a suitable child seat or seatbelt" % who
    return item("You are driving to Lekki with %s. What should you do?" % who, a, w,
                "Every passenger must be belted, and children under 12 should sit in the back.")


def cpr(R, lv):
    rows = [("How many chest compressions do you give before two rescue breaths in adult CPR?", "30", ["15", "5", "50"]),
            ("How fast should chest compressions be in CPR?", "100 to 120 per minute", ["20 to 30 per minute", "60 per minute", "200 per minute"]),
            ("How deep should chest compressions be for an adult?", "About 5 to 6 cm", ["About 1 cm", "About 10 cm", "As deep as possible"]),
            ("An injured person is unconscious but breathing. How should you place them?", "On their side in the recovery position",
             ["Sitting up", "Face down", "Standing"])]
    q, a, w = R.choice(rows)
    return item(q, a, w, "In adult CPR give 30 chest compressions about 5–6 cm deep at 100–120 per minute, then 2 rescue breaths. An unconscious person who is breathing goes in the recovery position.")


CRASH = [("A car has crashed into a pole and smoke is coming from the engine. The driver is trapped and conscious.", "Call 112, keep people back and help the driver out only if the fire spreads"),
         ("A passenger is lying on the road after a crash and is not moving, but is breathing.", "Keep traffic away, do not move them unless in danger and call 112"),
         ("An okada rider has fallen and is still wearing his helmet. He is conscious and his neck hurts.", "Leave the helmet on and keep him still until help comes"),
         ("A person is bleeding heavily from a leg wound.", "Press firmly on the wound with a clean cloth"),
         ("An injured person is unconscious but breathing normally.", "Place them on their side in the recovery position"),
         ("An injured person is not breathing.", "Call 112 and start CPR"),
         ("Two cars have had a small bump at a junction and nobody is hurt.", "Move the cars out of the way if possible and exchange details"),
         ("A tanker has overturned and fuel is leaking onto the road.", "Keep well away, stop others from coming near and call for help"),
         ("You come round a bend and find a crash that has just happened.", "Slow down, stop safely and warn traffic with hazard lights and the C-caution sign"),
         ("A crowd is gathering on the road to look at a crash.", "Help keep people off the road and away from the traffic")]


def crash_scene(R, lv):
    sit, a = R.choice(CRASH)
    w = pick3(R, [x[1] for x in CRASH] + ["Drive past quickly without stopping", "Give the injured person something to drink", "Move the injured person into your car at once"], a)
    return item(sit + " What should you do?", a, w,
                "Keep yourself and others safe, call 112 or the FRSC on 122, do not move injured people unless they are in danger, press on heavy bleeding and use the recovery position for an unconscious person who is breathing.")


SEAT = [("a 6-year-old child", "In the back seat in a child seat or booster seat"), ("a baby", "In the back seat in a rear-facing baby seat"),
        ("an 11-year-old child", "In the back seat with a seatbelt or booster seat"), ("a 9-year-old child", "In the back seat with a seatbelt or booster seat"),
        ("a 3-year-old child", "In the back seat in a child seat"), ("an adult passenger", "In any seat, wearing a seatbelt")]


def seat(R, lv):
    who, a = R.choice(SEAT)
    w = pick3(R, [x[1] for x in SEAT] + ["On the front passenger’s lap", "In the front seat without a belt", "In the back seat without a belt because it is a short trip"], a)
    return item("You are taking %s on a trip. Where and how should they sit?" % who, a, w,
                "Children under 12 sit in the back with a suitable child seat or seatbelt. Every passenger must be belted.")


RIDE = [("An okada rider wants to carry two passengers.", "Refuse, because only one passenger may ride with the rider"),
        ("An okada passenger says the trip is short, so no helmet is needed.", "Insist that both rider and passenger wear fastened helmets"),
        ("The helmet strap is undone.", "Fasten the strap before riding"),
        ("A child of 8 wants to ride on the back of a motorcycle.", "Do not carry the child; it is not safe"),
        ("The rider wants to ride on the expressway shoulder against the traffic.", "Ride only in the direction of traffic, never against it")]


def ride(R, lv):
    sit, a = R.choice(RIDE)
    w = pick3(R, [x[1] for x in RIDE] + ["Ride slowly, then it is fine", "Hoot more often instead"], a)
    return item(sit + " What is right?", a, w, "Rider and passenger must both wear fastened helmets, carry only one passenger and always ride with the traffic.")


def child_year(R, lv):
    y = R.randint(2008, 2024)
    age = 2026 - y
    p = R.choice(PEOPLE)
    m = R.choice(["January", "April", "June", "August", "October", "December"])
    if age < 12:
        a = "In the back seat, because %s is under 12" % ("he" if p in ("Chidi", "Tunde", "Emeka", "Musa", "Bola", "Ifeanyi") else "she")
    else:
        a = "In any seat with a seatbelt, because the child is 12 or older"
    pro = "he" if p in ("Chidi", "Tunde", "Emeka", "Musa", "Bola", "Ifeanyi") else "she"
    opts = ["In the back seat, because %s is under 12" % pro, "In any seat with a seatbelt, because the child is 12 or older",
            "On an adult’s lap in the front", "In the front seat without a belt"]
    w = [x for x in opts if x != a]
    return item("In %s 2026 you drive %s, who was born in %s %d. Where should %s sit?" % (m, p, m, y, pro), a, w,
                "%s is %d years old. Children under 12 sit in the back; everyone wears a seatbelt." % (p, age))


def cpr_count(R, lv):
    rate = R.choice([100, 105, 110, 115, 120])
    mins = R.choice([1, 2, 3, 4, 5])
    n = rate * mins
    a = "About %s" % format(n, ",")
    w = ["About %s" % format(x, ",") for x in sorted({rate, n * 2, n + 100, max(30, n - 100), 30 * mins, n + 50}) if x != n]
    R.shuffle(w)
    w = w[:3]
    return item("You give chest compressions at %d per minute. About how many compressions do you give in %d minute%s, without counting pauses for breaths?" % (rate, mins, "" if mins == 1 else "s"),
                a, w, "%d × %d = %s. The right speed is 100 to 120 compressions per minute." % (rate, mins, format(n, ",")))


UNITS = [
    U("licences-permits-and-documents", 9, "Licences, learner’s permits, documents and safety equipment", "Licences and documents",
      "FRSC driver’s licence test practice: learner’s permit and L sign, minimum age, driving school, licence validity, vehicle documents, insurance and required equipment. 1000 questions.",
      "Carry four documents, five safety items", "What learners must do, which documents to carry, what insurance is required and which safety items every car needs.",
      "Learner’s permits, driver’s licences, vehicle documents and equipment",
      ["A <b>learner</b> must display an L sign, drive with a licensed driver beside them and stay off expressways.",
       "Carry your <b>driver’s licence</b>, the <b>vehicle licence</b>, the <b>roadworthiness certificate</b> and the <b>insurance certificate</b>.",
       "Every car should carry a <b>fire extinguisher</b>, a <b>C-caution sign</b>, a <b>spare tyre</b>, a <b>jack</b> and a <b>first aid box</b>."],
      [("Halima got a 5-year licence in March 2023. When does it expire?", ["2023 + 5 = 2028"], "In March 2028")],
      ["Driving with an expired licence.", "Forgetting the fire extinguisher or C-caution sign.", "Letting a learner drive alone or on an expressway."],
      [("Can I drive with just my national ID?", "No. You need a valid driver’s licence, and the vehicle documents must be in the car."),
       ("Is comprehensive insurance required?", "No. Third-party insurance is the minimum required by law, but comprehensive insurance gives more protection.")],
      dict(qa=L_QA, tf=L_TF, topic="licences and documents"),
      [(18, ctx(document, GEN)), (14, expiry), (14, ctx(equipment, GEN)), (12, ctx(learner, GEN))]),
    U("alcohol-drugs-phone-and-fatigue", 10, "Alcohol, drugs, phones and tiredness", "Alcohol, phones and fatigue",
      "FRSC driver’s licence test practice: the blood alcohol limit, how alcohol and drugs affect driving, phone use, distraction, tiredness and breaks on long journeys. 1000 questions.",
      "Do not drink, phone or drive tired", "The alcohol limit and why only time sobers you up, how far you drive blind when you look at a phone and how often to take breaks.",
      "Alcohol, drugs, medicines, phones and fatigue",
      ["The legal limit is <b>0.05 g per 100 ml of blood</b>, but the safest limit is none. Only <b>time</b> sobers you up.",
       "Using a <b>hand-held phone</b> while driving is an offence. Looking away for two seconds at 60 km/h means driving about 33 m blind.",
       "On long journeys take a <b>break about every two hours</b>, and stop at once if you feel sleepy."],
      [("You read a text for 3 seconds at 80 km/h. How far do you drive blind?", ["80 ÷ 3.6 ≈ 22.2 m per second", "× 3 ≈ 67 m"], "About 67 metres")],
      ["Thinking coffee makes you fit to drive after drinking.", "Texting at low speed in traffic.", "Driving on when you feel sleepy."],
      [("Is one bottle of beer safe before driving?", "Alcohol affects people differently. The only safe choice is not to drink if you will drive."),
       ("Can I use my phone in a traffic jam?", "No. Stop in a safe place before you use your phone.")],
      dict(qa=A_QA, tf=A_TF, topic="alcohol, phones and fatigue"),
      [(18, ctx(blind_dist, GEN)), (12, breaks), (12, hours_after), (14, ctx(alc_scene, GEN))]),
    U("night-rain-and-harmattan", 11, "Night driving, rain, floods, harmattan haze and tyres", "Night, rain and harmattan",
      "FRSC driver’s licence test practice: headlights and dipping, dazzle, rain and aquaplaning, floods, harmattan haze, tread depth and tyre age. 1000 questions.",
      "Dip, slow down and keep a longer gap", "When to use and dip your headlights, how to drive in rain, floods and haze, and how to check tyre tread and tyre age.",
      "Driving at night and in rain, floods and harmattan haze; tyres",
      ["Use <b>headlights</b> from sunset to sunrise and in poor visibility; <b>dip</b> them for oncoming and followed vehicles.",
       "In <b>harmattan haze</b> use dipped lights, slow down and keep a much longer gap. Never drive into a flood of unknown depth.",
       "Tyres need at least <b>1.6 mm</b> of tread. The DOT code shows the week and year the tyre was made."],
      [("A tyre’s DOT code ends in 3221. When was it made?", ["Last four digits: week 32, year 21"], "Week 32 of 2021")],
      ["Using full beam in haze.", "Driving through floodwater to save time.", "Using an old cracked tyre because the tread looks deep."],
      [("Why is full beam bad in haze?", "The light reflects off the dust and dazzles you. Dipped lights shine lower and work better."),
       ("How do I read a tyre’s age?", "Look for the DOT code on the sidewall. The last four digits are the week and year of manufacture.")],
      dict(qa=N_QA, tf=N_TF, topic="night, rain and harmattan"),
      [(8, tyre_date), (10, ctx(tread, GEN)), (22, ctx(night_scene, GEN)), (14, ctx(wet_stop, WX)), (8, lights_time)]),
    U("seatbelts-children-and-crashes", 12, "Seatbelts, children, helmets and what to do after a crash", "Seatbelts and crashes",
      "FRSC driver’s licence test practice: seatbelts in every seat, children under 12, helmets, the emergency numbers 112 and 122, first aid and crash reporting. 1000 questions.",
      "Belt everyone, call 112 or 122", "Who must wear a seatbelt, where children sit, the steps at a crash scene, basic first aid and when to report a crash.",
      "Seatbelts, children, helmets, first aid and crashes",
      ["The <b>driver and every passenger</b> must wear a seatbelt. Children under 12 sit in the <b>back</b>.",
       "At a crash: make the scene safe, warn traffic with the C-caution sign, call <b>112</b> or the FRSC on <b>122</b>, then help the injured.",
       "Do not move injured people unless they are in danger. Report a crash with injuries to the police."],
      [("What comes after switching on your hazard lights at a crash?", ["Order: stop safely, warn traffic, call for help, help the injured"], "Place the C-caution sign well behind the crash")],
      ["Leaving rear passengers unbelted.", "Holding a child on your lap.", "Moving an injured person who is not in danger."],
      [("Do back-seat passengers need seatbelts?", "Yes. In a crash an unbelted rear passenger can kill the person in front."),
       ("What number do I call?", "112 for any emergency. The FRSC emergency line is 122.")],
      dict(qa=C_QA, tf=C_TF, topic="seatbelts and crashes"),
      [(10, crash_step), (10, ctx(belt, GEN)), (8, cpr), (20, ctx(crash_scene, GEN)), (14, ctx(seat, GEN)), (12, ctx(ride, GEN)), (16, child_year), (14, cpr_count)]),
]
