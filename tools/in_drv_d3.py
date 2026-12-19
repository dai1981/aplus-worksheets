# -*- coding: utf-8 -*-
"""Indian learner's licence (LL) test practice, part 3: safe driving (drv.py in safe-driving)."""
import drv
from sci_common import item
from us_dmv import near, cap


def U(*a, **k):
    return drv.U("in", *a, **k)


def yn(R, ok, yes, no, extra):
    a = yes if ok else no
    w = [x for x in [yes, no] + extra if x != a]
    return a, w[:3]


VEH2 = ["motorcycle", "scooter", "moped"]
VEH4 = ["car", "jeep", "van", "SUV"]


# ================================================================ licences, documents and penalties
LIC_QA = [
    ("How long is a learner's licence valid?", "Six months", ["One month", "One year", "Five years"],
     "A learner's licence (LL) is valid for six months. You can take the driving test for your driving licence during that time."),
    ("How soon after getting a learner's licence may you apply for the driving licence test?", "After at least 30 days", ["The next day", "After at least one year", "After at least seven days"],
     "You must hold the learner's licence for at least 30 days before the driving test."),
    ("What is the minimum age for a licence to drive a car (light motor vehicle)?", "18 years", ["16 years", "21 years", "25 years"],
     "You must be 18 to get a licence for a car or a motorcycle with gears."),
    ("Who may get a licence to ride a gearless motorcycle of up to 50 cc at age 16?", "A person aged 16 with the consent of a parent or guardian", ["Anyone aged 14", "Only a person with a car licence", "Nobody under 21"],
     "At 16 you may get a licence for a motorcycle without gear (engine up to 50 cc) if your parent or guardian agrees."),
    ("What letter must a learner show on the vehicle?", "A red L on a white background, at the front and back", ["A white L on a red background on the roof", "A green P on the windscreen", "A yellow L on the side doors only"],
     "The L plate tells other road users that a learner is driving."),
    ("Who must sit beside a learner driving a car?", "A person holding a valid driving licence for that vehicle", ["Any adult passenger", "Nobody; learners may drive alone", "A traffic police officer"],
     "A learner must be accompanied by someone with a valid licence who can take control if needed."),
    ("May a learner riding a motorcycle carry a pillion passenger?", "No, except a licensed instructor", ["Yes, one adult", "Yes, up to two children", "Yes, if the trip is short"],
     "Learners must not carry passengers on a two-wheeler, except an instructor holding a licence."),
    ("Which documents should you carry while driving?", "Driving licence, registration certificate, insurance certificate and PUC certificate",
     ["Only your Aadhaar card", "Only the vehicle's purchase bill", "Your school or office identity card"],
     "Carry your licence, the RC, the insurance certificate and a valid Pollution Under Control (PUC) certificate, either on paper or in DigiLocker or mParivahan."),
    ("Are documents kept in DigiLocker or mParivahan accepted?", "Yes, they are accepted as valid", ["No, only paper documents are valid", "Only in Delhi", "Only for two-wheelers"],
     "Electronic documents in DigiLocker or mParivahan are accepted by traffic police and transport officers."),
    ("Which type of insurance is compulsory for every motor vehicle used on the road?", "Third-party insurance", ["Health insurance for the driver", "Insurance for the tyres only", "No insurance is compulsory"],
     "Third-party insurance pays for injury or damage you cause to others. Driving without it is an offence."),
    ("What does a PUC certificate show?", "That the vehicle's exhaust emissions are within the limits", ["That the vehicle has been washed", "That the driver passed the LL test", "That the road tax is paid"],
     "PUC stands for Pollution Under Control. Get the vehicle tested and keep the certificate valid."),
    ("What does RC stand for?", "Registration Certificate", ["Road Clearance", "Rider's Card", "Rental Contract"],
     "The RC proves that the vehicle is registered with the transport department."),
    ("Who is responsible if a person under 18 drives a vehicle and commits an offence?", "The guardian or the owner of the vehicle", ["Nobody, because the driver is a child", "Only the petrol pump that sold the fuel", "The traffic police officer"],
     "Under Section 199A, the guardian or owner is held guilty and can be fined ₹25,000, and the vehicle's registration can be cancelled for a year."),
    ("What can happen to a juvenile who commits a driving offence?", "They may not be given a licence until the age of 25", ["They get a licence at once", "Nothing at all", "They must take the LL test again next week"],
     "Section 199A also says the juvenile is not eligible for a learner's or driving licence until 25."),
    ("What is the fine for driving without a valid licence under the Motor Vehicles Act?", "Up to ₹5,000", ["₹50", "₹100", "No fine, only a warning"],
     "The 2019 amendment raised the fine to ₹5,000. Some states set different amounts, but driving without a licence is always an offence."),
    ("What does MCWG mean on a driving licence?", "Motorcycle with gear", ["Motor car with gear", "Minibus carrying goods", "Moped carrying goods"],
     "Licence classes include MCWOG (motorcycle without gear), MCWG (motorcycle with gear) and LMV (light motor vehicle)."),
    ("What does LMV mean on a driving licence?", "Light motor vehicle, such as a car or jeep", ["Large motor vehicle, such as a bus", "Local municipal vehicle", "Licensed motorcycle vehicle"],
     "An LMV licence covers cars, jeeps and similar light vehicles."),
    ("Where do you apply for a learner's licence online?", "On the Sarathi portal of the Parivahan website", ["On a social media page", "At a petrol pump", "At any bank branch"],
     "Most states use the Sarathi portal (parivahan.gov.in) for learner's licence applications and the online LL test."),
    ("Your licence is suspended. May you drive?", "No, not until the suspension ends", ["Yes, but only in your own city", "Yes, if you carry the RC", "Yes, on weekends"],
     "Driving while your licence is suspended or disqualified is a serious offence."),
]
LIC_TF = [
    "a learner's licence is valid for [six months|one month|one year|five years]",
    "you must hold a learner's licence for at least [30 days|one day|one year|seven days] before the driving test",
    "the minimum age for a car licence is [18|16|21|25] years",
    "at 16, with a guardian's consent, you may ride a gearless motorcycle of up to [50 cc|500 cc|150 cc|1000 cc]",
    "a learner must display the letter [L|P|N|D] at the front and back of the vehicle",
    "the L plate is a red letter on a [white|black|yellow|green] background",
    "a learner driving a car must have a person with a valid [driving licence|ration card|school ID|passport] beside them",
    "third-party insurance is [compulsory|optional|only for trucks|only for new cars]",
    "PUC stands for Pollution Under [Control|Check|Cover|Contract]",
    "RC stands for Registration [Certificate|Card|Code|Charge]",
    "documents in DigiLocker or mParivahan are [accepted|not accepted|accepted only at night|accepted only in Delhi]",
    "if a juvenile commits a driving offence, the [guardian or owner|petrol pump|insurance company|traffic police] is held guilty",
    "a juvenile who commits a driving offence may not get a licence until the age of [25|18|21|30]",
    "MCWOG on a licence means motorcycle [without gear|with gear|with goods|without goods]",
    "LMV on a licence means light motor [vehicle|van|vessel|vendor]",
    "learner's licences are applied for online on the [Sarathi|IRCTC|e-Courts|EPFO] portal",
    ("a learner may not carry a pillion passenger except a licensed instructor", "a learner may carry any adult as a pillion passenger"),
    ("the vehicle owner should keep the insurance certificate valid", "insurance is needed only after the first accident"),
    "a transport vehicle also needs a valid [fitness certificate|wedding card|school certificate|ration card]",
    "the licence class for a car or jeep is [LMV|MCWG|MCWOG|HGV only]",
    "the licence class for a motorcycle with gears is [MCWG|MCWOG|LMV|PSV]",
    "a taxi should have a [yellow|white|blue|red] number plate with black letters",
    "a private electric car has a green number plate with [white|yellow|red|blue] letters",
    "driving without third-party insurance can be fined up to [₹2,000|₹20|₹200|₹20 lakh] for a first offence",
    "driving without a licence can be fined up to [₹5,000|₹50|₹500|₹50 lakh]",
    "the guardian of a juvenile offender can be fined [₹25,000|₹250|₹2,500|₹25 lakh]",
    "the learner's licence test is taken [online in most states|only at a police station|only abroad|by post]",
    "to pass the LL test in most states you need about [60 percent|10 percent|100 percent|30 percent] correct",
    "a vehicle must be registered before it is used on a [public road|private farm|closed race track|garage]",
    "when you sell a vehicle, the ownership must be [transferred in the RC|kept in the seller's name|written on the bonnet|ignored]",
    ("a learner must not drive a car without a licensed person beside them", "a learner may drive a car alone on weekdays"),
    ("you may show your licence in DigiLocker instead of the paper copy", "a licence in DigiLocker is never accepted"),
]

AGES = [("a motorcycle without gear of up to 50 cc", 16), ("a motorcycle with gear", 18), ("a car", 18), ("a scooter of 110 cc", 18), ("a jeep", 18)]


def age(R, lv):
    v, mn = R.choice(AGES)
    a_ = R.choice([14, 15, 16, 17, 18, 19, 20])
    ok = a_ >= mn
    if ok and mn == 16 and a_ < 18:
        a, w = "Yes, with a parent's or guardian's consent", ["Yes, without anyone's consent", "No", "Only if a parent rides with them"]
    else:
        a, w = yn(R, ok, "Yes", "No", ["Only if a parent rides with them", "Only within their village"])
    return item("Is a person aged %d allowed to get a learner's licence for %s?" % (a_, v), a, w,
                "The minimum age is 16 for a gearless motorcycle of up to 50 cc (with a guardian's consent) and 18 for a motorcycle with gear or a car.")


def timeline(R, lv):
    d = R.choice([5, 10, 20, 25, 29, 30, 35, 45, 60, 90, 120, 150, 170, 179, 185, 200])
    if d < 30:
        a = "No, you must wait until at least 30 days have passed"
    elif d <= 180:
        a = "Yes, the learner's licence is valid and 30 days have passed"
    else:
        a = "No, the learner's licence has expired; you need a new one"
    opts = ["No, you must wait until at least 30 days have passed", "Yes, the learner's licence is valid and 30 days have passed",
            "No, the learner's licence has expired; you need a new one", "Yes, any time within five years"]
    w = [x for x in opts if x != a]
    return item("You got your learner's licence %d days ago. May you take the driving licence test now?" % d, a, w,
                "You must wait at least 30 days after the learner's licence, and take the test before it expires after six months (about 180 days).")


DOCS = [("Your PUC certificate expired last month.", "Get the vehicle tested and a new PUC certificate before driving"),
        ("Your insurance ended a week ago.", "Renew the insurance before you drive the vehicle again"),
        ("You left your paper licence at home but have it in DigiLocker.", "Show the licence in DigiLocker; it is accepted"),
        ("You bought a second-hand scooter.", "Get the registration transferred to your name"),
        ("You moved to another city in the same state.", "Get the address on your licence and RC updated"),
        ("You lost your driving licence.", "Report the loss and apply for a duplicate licence")]


def docs(R, lv):
    s, a = R.choice(DOCS)
    w = near(R, [x[1] for x in DOCS if x[1] != a] + ["Keep driving; documents are not checked", "Borrow a friend's licence for now"], a)
    return item("%s What should you do?" % s, a, w,
                "Keep your licence, RC, insurance and PUC certificate valid and with you (on paper or in DigiLocker or mParivahan).")


FINES = [("driving without a valid licence", "up to ₹5,000"), ("driving without third-party insurance (first offence)", "up to ₹2,000"),
         ("riding without a helmet", "₹1,000 and disqualification of the licence for three months"), ("driving without a seat belt", "₹1,000"),
         ("not giving way to an ambulance or fire service vehicle", "up to ₹10,000"),
         ("drunk driving (first offence)", "up to ₹10,000 and/or imprisonment of up to six months"),
         ("a juvenile driving offence (penalty on the guardian or owner)", "₹25,000 and up to three years' imprisonment")]


def fine(R, lv):
    o, f = R.choice(FINES)
    w = near(R, [x[1] for x in FINES if x[1] != f] + ["₹100 and a warning"], f)
    return item("Under the Motor Vehicles Act as amended in 2019, what is the penalty for %s?" % o, cap(f), [cap(x) for x in w],
                "The 2019 amendment greatly increased penalties. Some states have set different amounts, but these are the amounts in the Act.")


# ================================================================ two-wheelers, helmets and seat belts
TW_QA = [
    ("Who must wear a helmet on a motorcycle or scooter?", "The rider and the pillion passenger", ["Only the rider", "Only the pillion passenger", "Nobody inside a city"],
     "Both rider and pillion must wear a protective helmet (Section 129). Only Sikhs wearing a turban are exempt."),
    ("What kind of helmet should you wear?", "A BIS-certified (ISI-marked) helmet, with the strap fastened", ["Any cap or hat", "A cricket helmet", "A helmet hanging from the handlebar"],
     "A helmet protects you only if it meets the standard, fits well and is fastened."),
    ("How many pillion passengers may a motorcycle carry?", "One", ["Two", "Three, if they are children", "As many as can fit"],
     "A two-wheeler may carry only one person besides the rider. Triple riding is an offence."),
    ("What must a child aged between 9 months and 4 years wear on a two-wheeler?", "A crash helmet that fits, and a safety harness", ["Nothing, if held by an adult", "Only a cap", "Only a raincoat"],
     "Under the 2022 rules, children of 9 months to 4 years must wear a fitting crash helmet and be attached to the rider with a safety harness."),
    ("When carrying a child aged under 4 on a two-wheeler, what is the speed limit?", "40 km/h", ["60 km/h", "20 km/h", "80 km/h"],
     "The speed must not exceed 40 km/h when a child below 4 years is carried as a pillion."),
    ("Who must wear a seat belt in a car?", "The driver and all passengers, in front and back", ["Only the driver", "Only the front passenger", "Nobody inside a city"],
     "Seat belts save lives in every seat. Rear passengers must wear them too."),
    ("How should a child under 14 travel in a car?", "Secured by a seat belt or a child restraint (child seat) that suits their size", ["On an adult's lap", "Standing between the front seats", "In the boot"],
     "An unrestrained child can be thrown forward in a crash. A child seat or belt is required."),
    ("Why should a child not sit in front of an airbag?", "The airbag can injure a small child when it opens", ["The airbag makes the car slower", "Children make the airbag stop working", "There is no reason"],
     "Children are safest in the back seat, in a suitable child restraint."),
    ("What is a sari guard on a two-wheeler for?", "To stop clothes getting caught in the rear wheel", ["To hold shopping bags", "To protect the engine from rain", "To carry a child"],
     "Loose clothing caught in the wheel can cause a bad fall."),
    ("What should a rider do before riding at night?", "Wear light or reflective clothing and check the lights", ["Wear dark clothes so as not to dazzle drivers", "Remove the headlight to save power", "Ride without a helmet to see better"],
     "Make yourself easy to see."),
    ("Where should a two-wheeler rider ride in traffic?", "In the lane, keeping a safe distance, not weaving between vehicles", ["On the footpath to get ahead", "Between lanes at high speed", "On the right edge against the traffic"],
     "Weaving and zigzagging through traffic is dangerous and causes many crashes."),
    ("How should a pillion passenger sit?", "Facing forward, astride the seat, using the footrests", ["Sideways with both legs on one side", "Standing on the footrests", "Holding a child in one arm and a bag in the other"],
     "A pillion who sits properly and holds on helps the rider keep balance."),
    ("When should you replace a helmet?", "After it has taken a hard knock, or if it is cracked", ["Only when its colour fades", "Never", "Every week"],
     "A helmet that has absorbed one impact may not protect you in the next."),
    ("Why are rear-view mirrors important on a two-wheeler?", "They show traffic behind before you change lanes or turn", ["They help you comb your hair", "They are only for decoration", "They make the vehicle faster"],
     "Keep both mirrors fitted and adjusted, and still look over your shoulder before moving."),
]
TW_TF = [
    "on a two-wheeler, the rider and the [pillion passenger|vehicle owner at home|petrol pump attendant|traffic police] must wear helmets",
    "a two-wheeler may carry [one passenger|two passengers|three passengers|four passengers] besides the rider",
    "riding three people on a two-wheeler is [an offence|allowed|recommended|allowed for families]",
    "a helmet should be [BIS-certified and fastened|any cap|hung on the mirror|worn unfastened]",
    "a child of 9 months to 4 years on a two-wheeler must wear a crash helmet and a [safety harness|raincoat|cap|scarf]",
    "when carrying a child under 4 on a two-wheeler, the speed must not exceed [40 km/h|60 km/h|80 km/h|100 km/h]",
    "in a car, seat belts must be worn by the driver and [all passengers|front passengers only|the owner only|nobody else]",
    "children under 14 in a car must use a seat belt or a [child restraint|pillow|newspaper|lap belt shared with an adult]",
    "children are safest in the [back seat|front seat in front of an airbag|boot|driver's lap]",
    "a sari guard stops clothes getting caught in the [rear wheel|horn|mirror|headlight]",
    "a helmet that has taken a hard knock should be [replaced|kept for daily use|painted|washed only]",
    "at night a rider should wear [light or reflective clothing|dark clothing|no helmet|sunglasses]",
    "a pillion passenger should sit [astride and facing forward|sideways with legs dangling|standing|backwards]",
    ("weaving between vehicles on a two-wheeler is dangerous", "weaving between vehicles is the safest way to ride"),
    "riding without a helmet can lead to disqualification of the licence for [three months|one day|ten years|one hour]",
    "the helmet fine under the 2019 amendment is [₹1,000|₹10|₹100|₹1 lakh]",
    "Sikhs wearing a [turban|cap|scarf|hat] are exempt from wearing a helmet",
    "a helmet should fit [snugly|loosely|over a cap|only on the back of the head]",
    "a damaged or cracked helmet should be [replaced|glued|painted|kept as a spare]",
    "a child must never travel on an adult's [lap|back seat|child seat|booster] in a car",
    "a rear-facing baby seat must not be placed in front of an active [airbag|window|mirror|speaker]",
    "seat belts must be worn on [every trip|highways only|long trips only|weekends only]",
    "the seat belt fine under the 2019 amendment is [₹1,000|₹10|₹100|₹1 lakh]",
    "loads on a two-wheeler must not block the [mirrors|tyres|seat|number plate light only]",
    "on a two-wheeler both mirrors should be [fitted and adjusted|removed|folded in|covered]",
    "a pillion passenger should hold on to the [rider or the grab rail|mirror|handlebar|helmet strap]",
    ("children are safest in the back seat", "children are safest in the front seat in front of the airbag"),
    ("a fastened helmet can stay on in a crash", "an unfastened helmet protects just as well as a fastened one"),
]

HELMET = [("You are riding to a shop just two streets away.", True), ("Your pillion passenger is your 10-year-old son.", True),
          ("You are pushing it along the footpath with the engine off.", False), ("It is very hot and the ride is short.", True),
          ("Your helmet strap is broken, but the helmet is on your head.", True), ("You are a Sikh wearing a turban.", False),
          ("Your pillion passenger is an adult woman.", True), ("You are riding slowly in a village lane.", True)]


def helmet(R, lv):
    s, need = R.choice(HELMET)
    v = R.choice(VEH2)
    if "strap is broken" in s:
        a = "Yes, and it must be fastened, so repair or replace it"
        w = ["No, wearing it loose is enough", "No, helmets are optional for short rides", "Only if it rains"]
    else:
        a, w = yn(R, need, "Yes, a fastened BIS-certified helmet must be worn", "No helmet is required in this case", ["Only on highways", "Only at night"])
    return item("You are using a %s %s. %s Is a helmet needed?" % (v, R.choice(WHERE), s), a, w,
                "Riders and pillion passengers must wear a fastened, BIS-certified helmet on every trip, however short. Sikhs wearing turbans are exempt.")


PILLION = [(1, "an adult friend"), (2, "two adult friends"), (1, "your 15-year-old sister"), (2, "your wife and your 8-year-old son"),
           (1, "your 3-year-old child in a safety harness and helmet"), (3, "three schoolchildren")]


def pillion(R, lv):
    n, who = R.choice(PILLION)
    v = R.choice(VEH2)
    ok = n == 1
    a, w = yn(R, ok, "Yes", "No, a two-wheeler may carry only one person besides the rider", ["Yes, if you ride slowly", "Yes, inside the city only"])
    extra = " If the child is under 4, keep to 40 km/h." if "3-year-old" in who else ""
    return item("You ride a %s %s. May you carry %s on it?" % (v, R.choice(WHERE), who), a, w, "Only one pillion passenger is allowed. Carrying more is an offence and is unsafe." + extra)


CHILD = [(0.5, "a baby of 6 months"), (2, "a 2-year-old"), (3, "a 3-year-old"), (5, "a 5-year-old"), (10, "a 10-year-old")]


def child_tw(R, lv):
    ag, who = R.choice(CHILD)
    v = R.choice(VEH2)
    form = R.randrange(2)
    if form == 0:
        if ag < 0.75:
            a = "Do not carry the baby on a two-wheeler"
        elif ag < 4:
            a = "A fitting crash helmet and a safety harness, with speed up to 40 km/h"
        else:
            a = "A fastened, fitting helmet"
        w = near(R, ["Do not carry the baby on a two-wheeler", "A fitting crash helmet and a safety harness, with speed up to 40 km/h", "A fastened, fitting helmet",
                     "Nothing, if an adult holds the child", "A cap and a raincoat"], a, avoid=[a])
        return item("You want to take %s as a pillion on your %s. What does the child need?" % (who, v), a, w,
                    "Children from 9 months to 4 years need a crash helmet and a safety harness, and the speed must stay under 40 km/h. Older children need a helmet like any pillion.")
    sp = R.choice([30, 35, 40, 45, 50, 60])
    ok = sp <= 40 or ag >= 4
    if ag < 0.75:
        return None
    a, w = yn(R, ok, "Yes", "No, you must not go faster than 40 km/h", ["Yes, if the child is asleep", "Only on highways"])
    return item("You are carrying %s with a helmet and harness on your %s. May you ride at %d km/h?" % (who, v, sp), a, w,
                "When a child below 4 years is a pillion, the speed must not exceed 40 km/h.")


BELT = [("the driver", True), ("the front passenger", True), ("a rear passenger", True), ("a passenger in the middle rear seat", True),
        ("a passenger in a taxi's back seat", True), ("an adult in the back seat on a short trip", True)]


def belt(R, lv):
    who, ok = R.choice(BELT)
    road = R.choice(["on a city road", "on a highway", "on a short trip to the market", "on an expressway", "in slow traffic"])
    a, w = yn(R, ok, "Yes", "No", ["Only on highways", "Only at night"])
    return item("You are in a car %s. Must %s wear a seat belt?" % (road, who), a, w,
                "Everyone in a car must wear a seat belt, in front and back, on every trip. Children under 14 need a seat belt or a child restraint.")


SEAT = [("a 6-year-old child", "In the back seat, in a child seat or booster that fits"), ("a baby", "In a rear-facing baby seat in the back"),
        ("a 12-year-old child", "In the back seat, with a seat belt or booster that fits"), ("an adult passenger", "In any seat with a seat belt on")]


def seat(R, lv):
    who, a = R.choice(SEAT)
    w = near(R, [x[1] for x in SEAT if x[1] != a] + ["On an adult's lap in the front seat", "Standing between the front seats"], a)
    return item("Where and how should %s travel in a car?" % who, a, w,
                "Children are safest in the back seat in a restraint that suits their size. Never hold a child on your lap.")


# ================================================================ alcohol, drugs, fatigue and distraction
ALC_QA = [
    ("What is the legal limit of alcohol in the blood for drivers in India?", "30 mg of alcohol per 100 ml of blood", ["80 mg per 100 ml of blood", "300 mg per 100 ml of blood", "There is no limit"],
     "Section 185 of the Motor Vehicles Act sets the limit at 30 mg per 100 ml of blood, tested with a breath analyser."),
    ("What is the safest amount of alcohol to drink before driving?", "None at all", ["Two small drinks", "One large drink", "As much as you like if you eat food"],
     "Even small amounts slow your reactions and affect judgement."),
    ("How does alcohol affect a driver?", "It slows reactions and makes the driver over-confident", ["It makes the driver more alert", "It improves night vision", "It has no effect on good drivers"],
     "Alcohol reduces concentration, coordination and judgement of speed and distance."),
    ("What can remove alcohol from your blood quickly?", "Nothing; only time can", ["Strong coffee", "A cold shower", "Eating sweets"],
     "Your body removes alcohol slowly. Coffee or a shower does not make you sober."),
    ("What is the penalty for drunk driving (first offence) under the Motor Vehicles Act?", "Up to ₹10,000 and/or up to six months in prison", ["₹100 only", "A warning only", "Nothing if no one is hurt"],
     "Repeat offences carry up to ₹15,000 and/or two years in prison."),
    ("May you drive after taking a medicine that makes you drowsy?", "No, not until its effect has worn off", ["Yes, if you drive slowly", "Yes, on highways only", "Yes, if you open the window"],
     "Read medicine labels and ask a doctor. Drowsiness is as dangerous as alcohol."),
    ("What should you do if you feel sleepy while driving?", "Stop in a safe place and rest", ["Drive faster to reach home sooner", "Turn up the music and keep going", "Open the window and keep driving for hours"],
     "Only rest cures tiredness. Microsleeps of a few seconds can cause a crash."),
    ("How often should you take a break on a long drive?", "At least every two hours", ["Every eight hours", "Only when the fuel runs out", "Never, to save time"],
     "Plan short breaks to stay alert."),
    ("May you use a hand-held mobile phone while driving?", "No", ["Yes, for short calls", "Yes, at red lights only", "Yes, for messages only"],
     "Using a hand-held phone while driving counts as dangerous driving under Section 184."),
    ("What should you do if your phone rings while you are driving?", "Let it ring, or stop safely before answering", ["Answer quickly while steering with one hand", "Read the message at the next red light", "Hold the phone between ear and shoulder"],
     "No call is worth a crash."),
    ("Which of these distracts a driver?", "Eating, using a phone or adjusting the music while driving", ["Checking the mirrors", "Watching the road ahead", "Keeping both hands on the steering wheel"],
     "Anything that takes your eyes, hands or mind off driving is a distraction."),
    ("Another driver cuts in front of you rudely. What should you do?", "Stay calm, drop back and let it go", ["Chase the driver and teach a lesson", "Flash your lights and sound the horn continuously", "Block the driver at the next junction"],
     "Road rage leads to crashes and fights. Do not react."),
    ("What is a microsleep?", "A sleep of a few seconds that a tired driver may not notice", ["A short nap in a rest area", "A sleep of eight hours", "A feeling of hunger"],
     "At 80 km/h, a 4-second microsleep means about 90 metres with no one in control."),
    ("Is it an offence to drive under the influence of drugs?", "Yes", ["No, only alcohol is an offence", "Only on national highways", "Only at night"],
     "Section 185 covers drugs as well as alcohol."),
]
ALC_TF = [
    "the legal blood alcohol limit in India is [30 mg|80 mg|300 mg|500 mg] per 100 ml of blood",
    "the safest amount of alcohol before driving is [none|two drinks|one large drink|half a bottle]",
    "alcohol makes reactions [slower|faster|sharper|unchanged]",
    "only [time|coffee|a cold shower|sweets] removes alcohol from the blood",
    "on a long drive you should take a break at least every [two hours|eight hours|twelve hours|day]",
    "using a hand-held phone while driving is treated as [dangerous driving|safe driving|allowed|a minor habit]",
    "if you feel sleepy while driving you should [stop and rest|drive faster|turn up the music|open the window and continue]",
    "drowsy medicines can be as dangerous as [alcohol|fresh air|a seat belt|a helmet]",
    "a microsleep lasts a few [seconds|hours|days|weeks]",
    "driving under the influence of [drugs|tea|fruit juice|water] is an offence",
    "in road rage situations you should [stay calm and let it go|chase the other driver|block the other driver|sound the horn continuously]",
    "a breath analyser is used to test for [alcohol|tyre pressure|speed|engine oil]",
    ("only rest can cure tiredness", "coffee is enough to cure tiredness on a long drive"),
    ("distraction means taking your eyes, hands or mind off driving", "talking on a hand-held phone is not a distraction"),
    "drunk driving can be punished with up to [six months|six days|six years|sixty years] in prison for a first offence",
    "a repeat drunk-driving offence can be fined up to [₹15,000|₹150|₹1,500|₹15 lakh]",
    "the alcohol limit is set out in Section [185|85|18|1855] of the Motor Vehicles Act",
    "a microsleep at 80 km/h for 4 seconds means about [90 metres|9 metres|900 metres|9 kilometres] with no one in control",
    "after a party where you drank alcohol, the safest way home is a [taxi or a sober driver|strong coffee and your car|slow drive on back roads|drive with the windows open]",
    "you should set your route on the phone [before you start|while driving|at red lights|while overtaking]",
    "eating while driving is a [distraction|safety habit|legal requirement|good way to stay alert]",
    "smoking while driving takes away your [attention and one hand|tyre grip|engine power|headlights]",
    "if another driver is aggressive, you should [not react|chase them|shout back|brake suddenly in front of them]",
    "a tired driver may [drift out of the lane|see more clearly|react faster|drive more smoothly]",
    "fatigue is most dangerous in the [early morning hours|late morning|afternoon tea break|first ten minutes]",
    ("the safest choice is not to drink at all if you will drive", "one small drink never affects driving"),
    ("drowsy medicines can make driving dangerous", "all medicines are safe to take before driving"),
]


def bac(R, lv):
    r = R.choice([0, 10, 20, 25, 29, 30, 31, 35, 40, 50, 60, 80, 100, 150])
    over = r > 30
    a = ("Yes, it is above the legal limit of 30 mg" if over else "No, it is not above the 30 mg limit, but it is safest not to drink at all")
    opts = ["Yes, it is above the legal limit of 30 mg", "No, it is not above the 30 mg limit, but it is safest not to drink at all",
            "No, the limit is 80 mg", "Yes, any reading above 0 is over the limit"]
    w = [x for x in opts if x != a]
    if r == 0:
        w = [x for x in w if "any reading" not in x] + ["Yes, the machine is wrong"]
    return item("A breath test shows %d mg of alcohol per 100 ml of blood. Is the driver over the legal limit?" % r, a, w[:3],
                "The limit in Section 185 is 30 mg per 100 ml of blood. Above it, the driver commits an offence. Any alcohol makes driving less safe.")


PHONE = [("Your phone rings while you are driving on a highway.", "Let it ring, or stop safely before answering"),
         ("A message arrives while you are stopped at a red light.", "Leave it until you have parked safely"),
         ("You need to check the route on your phone.", "Stop in a safe place before checking it"),
         ("Your friend calls and says it is urgent.", "Stop safely before calling back"),
         ("You want to take a photo of a sunset while riding.", "Do not; stop safely first if you must"),
         ("Your phone falls under the seat while you are driving.", "Leave it until you have stopped safely")]


def phone(R, lv):
    s, a = R.choice(PHONE)
    v = R.choice(["car", "motorcycle", "scooter", "jeep", "bus", "truck"])
    w = near(R, [x[1] for x in PHONE if x[1] != a] + ["Answer quickly while steering with one hand", "Hold the phone between your ear and shoulder"], a)
    return item("You are driving a %s. %s What should you do?" % (v, s), a, w,
                "Do not hold or use a phone while driving. Even a few seconds of looking at a screen means driving blind.")


def tired(R, lv):
    h = R.choice([1, 2, 3, 4, 5, 6, 8])
    s = R.choice(["yawning and your eyes feel heavy", "feeling fine and alert", "drifting out of your lane", "missing road signs", "fresh after a good night's sleep"])
    sleepy = "fine" not in s and "fresh" not in s
    if sleepy:
        a = "Stop in a safe place and rest"
    elif h >= 2:
        a = "Take a short break soon, even if you feel fine"
    else:
        a = "Keep driving carefully and plan a break"
    opts = ["Stop in a safe place and rest", "Take a short break soon, even if you feel fine", "Keep driving carefully and plan a break",
            "Turn up the music and drive faster", "Open the window and drive on for hours"]
    w = [x for x in opts if x != a]
    R.shuffle(w)
    return item("You have been driving for %d hour%s and you are %s. What should you do?" % (h, "" if h == 1 else "s", s), a, w[:3],
                "Take a break at least every two hours on long drives. If you feel sleepy, stop and rest at once.")


DRINKS = [(1, 2), (2, 4), (3, 5), (4, 7), (5, 8), (6, 10)]


def hours(R, lv):
    n, h = R.choice(DRINKS)
    gone = R.choice([1, 2, 3, 4, 6, 8, 10, 12])
    ok = gone >= h + 2
    a, w = yn(R, ok, "Probably, but if in doubt do not drive", "No, there may still be alcohol in your blood", ["Yes, after a strong coffee", "Yes, after a cold shower"])
    return item("You drank %d drink%s at a party. %d hour%s later you want to drive home. Is it safe?" % (n, "" if n == 1 else "s", gone, "" if gone == 1 else "s"), a, w,
                "The body removes alcohol slowly, roughly one drink an hour or less. Coffee and showers do not help. The safest choice is not to drink if you will drive.")


# ================================================================ accidents, emergencies, weather and vehicle care
ACC_QA = [
    ("What must a driver involved in an accident causing injury do?", "Get medical help for the injured and inform the police", ["Drive away quickly", "Wait until the next day", "Only exchange phone numbers"],
     "Section 134: take reasonable steps to get medical attention for the injured and report to the police, in any case within 24 hours."),
    ("Within how many hours must an accident be reported to the police if no officer is present?", "24 hours", ["7 days", "1 month", "There is no time limit"],
     "Report to the nearest police station as soon as possible, and in any case within 24 hours."),
    ("Who is a Good Samaritan?", "A person who helps a road accident victim in good faith", ["A driver who causes an accident", "A traffic police officer", "An insurance agent"],
     "Section 134A protects Good Samaritans: they cannot be held liable, and they need not give their name."),
    ("Can a person who takes an injured person to hospital be forced to give their name?", "No, it is their choice", ["Yes, always", "Yes, and they must pay the bill", "Yes, and they must stay for a week"],
     "Good Samaritans are protected by law, so people should not be afraid to help."),
    ("What is India's single emergency number?", "112", ["100 only", "1033 only", "999"],
     "Dial 112 for emergency help. Many states also use 108 for ambulances, and 1033 is the NHAI highway helpline."),
    ("What is the golden hour?", "The first hour after an injury, when quick treatment saves the most lives", ["The hour before sunset", "A happy hour at a restaurant", "The last hour of a driving test"],
     "Getting an injured person to hospital quickly gives the best chance of survival."),
    ("Should you move an injured person from a crashed vehicle?", "Only if they are in danger, such as from fire", ["Always, as quickly as possible", "Never, even if the vehicle is on fire", "Only after taking a photo"],
     "Moving an injured person can worsen spine injuries. Move them only if staying is more dangerous."),
    ("What should you do first at an accident scene?", "Make the scene safe: stop, switch on hazard lights and warn traffic", ["Take videos for social media", "Pull the injured out at once", "Drive past without stopping"],
     "Protect yourself and others before helping, so that there is no second crash."),
    ("What should you do if water is flowing over a road after heavy rain?", "Do not drive through if you cannot see how deep or fast it is", ["Drive through quickly", "Follow the vehicle in front closely", "Switch off the engine in the water"],
     "Even shallow, fast water can sweep a vehicle away, and potholes may be hidden."),
    ("After driving through water, what should you do?", "Test your brakes gently to dry them", ["Drive fast to dry the engine", "Switch off the headlights", "Do nothing; brakes are not affected"],
     "Wet brakes work poorly until they dry."),
    ("What is aquaplaning?", "Tyres sliding on a layer of water and losing grip", ["Driving on a dry road", "Parking near a lake", "Washing the car"],
     "Slow down in heavy rain; worn tyres aquaplane more easily."),
    ("How often should you check tyre pressure?", "At least once a week or before a long journey", ["Once a year", "Only when a tyre is flat", "Never"],
     "Correct pressure gives better grip, braking and fuel use."),
    ("What should you do in thick fog?", "Slow down, use low beam and fog lamps, and keep a bigger gap", ["Use high beam", "Follow the tail lights of the vehicle ahead closely", "Drive at the speed limit"],
     "High beam reflects off fog and makes it harder to see."),
    ("What should you do if your vehicle catches fire?", "Stop, switch off the engine and get everyone out and away", ["Keep driving to a garage", "Open the bonnet wide", "Stay inside and wait"],
     "Fire spreads quickly. Get away and call for help."),
]
ACC_TF = [
    "an accident with injury must be reported to the police within [24 hours|7 days|1 month|1 year]",
    "a Good Samaritan who helps an accident victim [cannot be held liable|must pay the hospital bill|must give their name|must stay for a week]",
    "India's single emergency number is [112|999|911|000]",
    "the NHAI highway helpline number is [1033|1098|181|112 only]",
    "the golden hour is the first [hour|day|week|minute] after an injury",
    "an injured person should be moved only if they are in [danger|the front seat|pain|the shade]",
    "at an accident scene you should first [make the scene safe|take videos|pull everyone out|drive away]",
    "you should not drive through water if you cannot see its [depth|colour|temperature|name]",
    "after driving through water you should [test your brakes gently|drive fast|switch off the lights|pump the tyres]",
    "aquaplaning happens when tyres slide on a layer of [water|sand|leaves|ice only]",
    "tyre pressure should be checked at least once a [week|year|decade|lifetime]",
    "in thick fog you should use [low beam and fog lamps|high beam|no lights|hazard lights only while moving]",
    "if your vehicle catches fire you should [get everyone out and away|keep driving|stay inside|open the bonnet wide]",
    ("Section 134 says the driver must get medical help for the injured", "Section 134 says the driver may leave the scene if no police are present"),
    "the Good Samaritan law is Section [134A|185|129|199A] of the Motor Vehicles Act",
    "a Good Samaritan [need not give their name|must give their address|must pay for treatment|must stay at the hospital]",
    "you should not remove the helmet of an injured [motorcyclist|cyclist without a helmet|car passenger|pedestrian]",
    "heavy bleeding should be controlled by [pressing firmly on the wound|giving water|lifting the head|removing clothes]",
    "a person who is not breathing may need [CPR|a cold drink|a nap|a walk]",
    "a stalled vehicle on a railway crossing means you must get everyone [out and away|inside|on the tracks|to push]",
    "after a tyre burst you should hold the steering [firmly and slow down gradually|loosely and brake hard|with one hand|while swerving]",
    "the first rain after a long dry spell can make roads [slippery|sticky|dry|sandy]",
    "in a dust storm you should [slow down or pull off the road|speed up|switch off the lights|overtake trucks]",
    "worn tyres are more likely to [aquaplane|grip well|last longer|save fuel]",
    "wipers and washer fluid should be checked [before the monsoon|only in winter|never|once in ten years]",
    "the police number is 100 and the fire service number is [101|108|1033|1098]",
    ("you should never drive into water whose depth you cannot see", "it is safe to drive into any flooded underpass slowly"),
    ("brakes may work poorly after driving through water", "driving through water makes brakes stronger"),
]

STEPS = ["Stop and switch on the hazard lights", "Warn other traffic and make the scene safe", "Call 112 or an ambulance", "Give first aid if you are able",
         "Report to the police within 24 hours"]


def steps(R, lv):
    i = R.randrange(len(STEPS) - 1)
    a = STEPS[i + 1]
    w = [x for j, x in enumerate(STEPS) if j != i + 1]
    R.shuffle(w)
    return item("At an accident where someone is hurt, what should you do right after this step: “%s”?" % STEPS[i], a, w[:3],
                "Order: stop and switch on hazard lights, make the scene safe, call for help (112), give first aid if you can, and report to the police within 24 hours.")


AID = [("The injured person is not breathing.", "Call 112 and start CPR if you know how"), ("The person is bleeding heavily from the arm.", "Press firmly on the wound with a clean cloth"),
       ("A motorcyclist is lying on the road with a helmet on and is conscious.", "Do not remove the helmet; keep them still and wait for help"),
       ("The crashed car is leaking fuel and smoking.", "Help everyone get well away from the car"),
       ("The injured person is conscious and cold.", "Keep them warm and talk calmly to them"),
       ("A person is trapped but the car is not on fire.", "Do not pull them out; wait for rescue services")]


def aid(R, lv):
    s, a = R.choice(AID)
    w = near(R, [x[1] for x in AID if x[1] != a] + ["Give them water and food at once", "Leave them and drive to the police station"], a)
    return item("You stop to help at a road accident. %s What should you do?" % s, a, w,
                "Call 112, keep the injured still unless they are in danger, stop bleeding with firm pressure, and keep them warm and calm.")


WEATHER = [("Heavy monsoon rain is falling.", "Slow down, use low beam and keep a bigger gap"), ("A road ahead is flooded and you cannot see how deep it is.", "Turn back and find another route"),
           ("Thick fog covers the highway early in the morning.", "Slow down, use low beam and fog lamps"), ("A dust storm reduces visibility.", "Slow down and pull off the road if you cannot see"),
           ("The road is wet after the first rain of the season.", "Drive gently; oil on the road makes it slippery"),
           ("Strong side winds hit you on a bridge.", "Slow down and hold the steering firmly")]


def weather(R, lv):
    s, a = R.choice(WEATHER)
    v = R.choice(["car", "motorcycle", "scooter", "jeep", "van", "bus"])
    w = near(R, [x[1] for x in WEATHER if x[1] != a] + ["Speed up to get out of it quickly", "Use high beam and follow the vehicle ahead closely"], a)
    return item("You are driving a %s. %s What should you do?" % (v, s), a, w,
                "In bad weather, slow down, increase the gap, use the right lights and never drive into water of unknown depth.")


CHECKS = [("tyre pressure", "at least once a week"), ("engine oil level", "regularly, as the owner's manual says"), ("lights and indicators", "before every night drive"),
          ("brakes", "if they feel soft or pull to one side, at once"), ("wipers and washer fluid", "before the monsoon"), ("tyre tread", "regularly, and replace worn tyres")]


def check(R, lv):
    t, when = R.choice(CHECKS)
    w = near(R, [x[1] for x in CHECKS if x[1] != when] + ["only once in the vehicle's life", "never; garages do it"], when)
    return item("How often should you check your vehicle's %s?" % t, cap(when), [cap(x) for x in w],
                "A well-kept vehicle is safer. Check tyres, lights, brakes, oil and wipers regularly.")



# ================================================================ more makers
WHERE = ["on a city road", "on a national highway", "in a village", "at night", "in the rain", "near a market", "on a ghat road", "on an expressway"]


def ctx(f, lead="You are driving %s."):
    def g(R, lv):
        it = f(R, lv)
        if not it:
            return None
        it["q"] = (lead % R.choice(WHERE)) + " " + it["q"]
        return it
    return g


DOCFOR = [("RC (registration certificate)", "that the vehicle is registered with the transport department"),
          ("insurance certificate", "that injury or damage you cause to others is covered"),
          ("PUC certificate", "that the vehicle's exhaust emissions are within the limits"),
          ("driving licence", "that you are allowed to drive that class of vehicle"),
          ("learner's licence", "that you may drive while learning, under the conditions for learners"),
          ("fitness certificate", "that a transport vehicle is in a roadworthy condition")]


def docfor(R, lv):
    d, what = R.choice(DOCFOR)
    if R.random() < 0.5:
        w = near(R, [x[1] for x in DOCFOR if x[0] != d], what)
        return item("What does a vehicle's or driver's %s show?" % d, cap(what), [cap(x) for x in w], "The %s shows %s." % (d, what))
    w = [cap(x[0]) for x in DOCFOR if x[0] != d]
    R.shuffle(w)
    return item("Which document shows %s?" % what, cap(d), w[:3], "The %s shows %s." % (d, what))


CLASS = [("a gearless scooter", "MCWOG (motorcycle without gear)"), ("a motorcycle with gears", "MCWG (motorcycle with gear)"),
         ("a private car", "LMV (light motor vehicle)"), ("a jeep for personal use", "LMV (light motor vehicle)"),
         ("a taxi carrying paying passengers", "A licence that allows driving a transport vehicle"),
         ("a goods truck", "A licence that allows driving a transport vehicle"), ("an electric scooter that needs registration", "MCWOG (motorcycle without gear)")]


def lclass(R, lv):
    v, c = R.choice(CLASS)
    w = near(R, sorted({x[1] for x in CLASS if x[1] != c}) + ["No licence is needed"], c)
    return item("Which licence class do you need to drive %s?" % v, c, w,
                "Licence classes include MCWOG (no gears), MCWG (with gears), LMV (cars and jeeps) and transport vehicle licences for vehicles used for hire.")


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def expiry(R, lv):
    m = R.randrange(12)
    d = R.choice([3, 8, 12, 15, 20, 25])
    e = MONTHS[(m + 6) % 12]
    w = [MONTHS[(m + k) % 12] for k in (1, 3, 12 - 0) if MONTHS[(m + k) % 12] != e][:2] + [MONTHS[(m + 7) % 12]]
    w = [x for x in dict.fromkeys(w) if x != e]
    if len(w) < 3:
        w.append(MONTHS[(m + 5) % 12])
    return item("Your learner's licence was issued on %d %s. In which month does it expire?" % (d, MONTHS[m]), e, w[:3],
                "A learner's licence is valid for six months: %s + 6 months = %s." % (MONTHS[m], e))


def earliest(R, lv):
    m = R.randrange(12)
    d = R.choice([1, 2, 3, 5, 10])
    e = MONTHS[(m + 1) % 12]
    w = [MONTHS[m], MONTHS[(m + 6) % 12], MONTHS[(m + 3) % 12]]
    return item("Your learner's licence was issued on %d %s. From about which month may you first take the driving licence test?" % (d, MONTHS[m]), "%s (after 30 days)" % e,
                ["%s (the same month)" % w[0], "%s (after six months)" % w[1], "%s (after three months)" % w[2]],
                "You must wait at least 30 days after the learner's licence was issued, so from about %d %s." % (d, e))


def platejob(R, lv):
    import in_drv_signs as S
    jobs = [("a taxi that carries paying passengers", "yellow plate with black letters"), ("your family's private petrol car", "white plate with black letters"),
            ("a private electric scooter", "green plate with white letters"), ("an electric auto-rickshaw for hire", "green plate with yellow letters"),
            ("a car rented out to drive yourself", "black plate with yellow letters"), ("a goods truck", "yellow plate with black letters")]
    j, a = R.choice(jobs)
    w = near(R, sorted({x[1] for x in jobs if x[1] != a}) + ["blue plate with white letters"], a)
    return item("What colour number plate should %s have?" % j, cap(a), [cap(x) for x in w],
                "White: private. Yellow: commercial (for hire). Green: electric (white letters private, yellow letters commercial). Black with yellow: self-drive rental.")


def fine2(R, lv):
    o, f = R.choice(FINES)
    w = near(R, [x[0] for x in FINES if x[1] != f], o)
    return item("Under the Motor Vehicles Act as amended in 2019, which offence can be punished with %s?" % f, cap(o), [cap(x) for x in w],
                "The penalty for %s is %s. Some states have set different amounts." % (o, f))


TEACH = [("Your friend with a valid car licence sits beside you while you drive with your LL.", True),
         ("You drive alone to college with only your learner's licence.", False),
         ("Your 16-year-old cousin without a licence sits beside you as your guide.", False),
         ("A driving school instructor with a valid licence sits beside you in a dual-control car.", True),
         ("You drive with your LL but have removed the L plates because they look odd.", False),
         ("You ride your scooter with your LL and carry your younger brother as pillion.", False)]


def teach(R, lv):
    s, ok = R.choice(TEACH)
    a, w = yn(R, ok, "Yes, this is allowed", "No, this breaks the learner's licence rules", ["Only at night", "Only on highways"])
    return item("%s Is this allowed?" % s, a, w,
                "A learner must show L plates, must have a person with a valid licence beside them in a car, and must not carry a pillion on a two-wheeler except a licensed instructor.")


LOADS = [("a gas cylinder held on your lap as a pillion rides", False), ("a small bag in a fixed carrier box", True), ("long iron rods sticking out on both sides", False),
         ("a pile of boxes so high that it blocks your mirrors", False), ("a school bag on the pillion's back", True), ("a goat tied across the fuel tank", False)]


def load(R, lv):
    s, ok = R.choice(LOADS)
    v = R.choice(VEH2)
    a, w = yn(R, ok, "Yes, if it is secure", "No, it is unsafe", ["Yes, if you ride slowly", "Yes, inside the city"])
    return item("May you carry %s on your %s?" % (s, v), a, w,
                "Loads on two-wheelers must be small, secure and must not block your view, mirrors or control of the vehicle.")


HCHECK = [("It has the ISI mark and the chin strap is fastened.", True), ("It is a builder's hard hat.", False), ("It has a big crack in the shell after a fall.", False),
          ("It fits snugly and does not move when you shake your head.", True), ("It is two sizes too big and slips over your eyes.", False),
          ("The visor is scratched so badly you cannot see clearly at night.", False)]


def hcheck(R, lv):
    s, ok = R.choice(HCHECK)
    who = R.choice(["your own helmet", "your pillion's helmet", "a helmet you borrowed", "your child's helmet"])
    a, w = yn(R, ok, "Yes, it is safe to use", "No, use a safe helmet", ["Only for short rides", "Only in daylight"])
    return item("You check %s. %s Is it safe to use?" % (who, s), a, w,
                "A safe helmet is BIS-certified (ISI mark), fits snugly, is fastened, is not damaged and lets you see clearly.")


DISTR = ["eating a snack while driving", "using a hand-held phone", "setting the music system", "turning round to talk to children in the back",
         "reading a message on a smartwatch", "looking at an advertisement hoarding for a long time", "putting on make-up in the mirror", "smoking while driving"]
SAFE = ["checking the mirrors regularly", "keeping both hands on the steering", "looking well ahead", "keeping a safe gap", "stopping safely to take a call"]


def distr(R, lv):
    if R.random() < 0.5:
        a = R.choice(DISTR)
        w = R.sample(SAFE, 3)
        return item("Which of these is a dangerous distraction while driving?", cap(a), [cap(x) for x in w],
                    "Anything that takes your eyes, hands or mind off the road is a distraction: %s is one of them." % a)
    a = R.choice(SAFE)
    w = R.sample(DISTR, 3)
    return item("Which of these is a safe driving habit?", cap(a), [cap(x) for x in w], "%s is a safe habit. The others are distractions." % cap(a))


PARTY = [("Take a taxi or an auto-rickshaw home", True), ("Ask a friend who has not drunk any alcohol to drive", True), ("Stay the night and drive the next day when sober", True),
         ("Drive slowly on back roads to avoid the police", False), ("Drink a strong coffee and then drive", False), ("Drive with the windows open to stay alert", False)]


def party(R, lv):
    ok = [x[0] for x in PARTY if x[1]]
    bad = [x[0] for x in PARTY if not x[1]]
    if R.random() < 0.5:
        a = R.choice(ok)
        return item("You have drunk alcohol at a wedding party. What is a safe way to get home?", a, bad,
                    "Never drive after drinking. Use a taxi, a sober driver, or wait until the next day.")
    a = R.choice(bad)
    return item("You have drunk alcohol at a party. Which of these is NOT a safe choice?", a, R.sample(ok, 3),
                "Coffee, fresh air or slow driving do not make you sober. Only time removes alcohol.")


MEDS = [("The label says it may cause drowsiness.", "Do not drive until you know it does not affect you"),
        ("The doctor says not to drive for 24 hours.", "Do not drive for 24 hours"),
        ("The label says nothing about driving, but you feel dizzy.", "Do not drive while you feel dizzy"),
        ("You feel normal and the label says it does not affect driving.", "You may drive, but stop if you feel unwell")]


def meds(R, lv):
    s, a = R.choice(MEDS)
    m = R.choice(["a cough syrup", "an allergy tablet", "a pain killer", "a cold medicine", "a sleeping tablet"])
    w = near(R, [x[1] for x in MEDS if x[1] != a] + ["Drink tea to stay awake and drive", "Drive only on highways"], a)
    return item("You have taken %s. %s What should you do?" % (m, s), a, w, "Some medicines cause drowsiness. Read the label and follow the doctor's advice.")


RAGE = [("A driver behind you keeps sounding the horn.", "Stay calm and let the driver pass when it is safe"),
        ("Someone shouts at you after a small scrape.", "Stay calm, exchange details and do not argue"),
        ("A car cuts in front of you on the highway.", "Drop back to a safe gap and let it go"),
        ("A biker kicks your car in a traffic jam.", "Stay inside, note the number and report it to the police")]


def rage(R, lv):
    s, a = R.choice(RAGE)
    w = near(R, [x[1] for x in RAGE if x[1] != a] + ["Chase the driver to teach a lesson", "Get out and argue loudly"], a)
    return item("%s What should you do?" % s, a, w, "Never react angrily. Road rage leads to crashes and violence.")


NUM = [("an emergency where you need police, fire or ambulance", "112"), ("help on a national highway (NHAI helpline)", "1033"),
       ("an ambulance in many states", "108"), ("the fire service", "101"), ("the police", "100")]


def numbers(R, lv):
    what, n = R.choice(NUM)
    w = [x[1] for x in NUM if x[1] != n]
    R.shuffle(w)
    return item("Which number should you call for %s?" % what, n, w[:3],
                "112 is India's single emergency number. 108 is the ambulance number in many states, 1033 is the NHAI highway helpline, 100 is police and 101 is fire.")


FLOOD = [("The water covers only a thin layer of the road and you can see the road markings.", True),
         ("The water reaches the middle of the wheels of the car in front.", False), ("The water is flowing fast across a low bridge.", False),
         ("You cannot see the road surface at all in an underpass.", False), ("A police barrier closes the flooded road.", False)]


def flood(R, lv):
    s, ok = R.choice(FLOOD)
    v = R.choice(["car", "motorcycle", "scooter", "jeep", "van", "auto-rickshaw"])
    a, w = yn(R, ok, "Yes, slowly and steadily in low gear", "No, turn back and find another route", ["Yes, quickly to get through", "Yes, if you switch off the engine"])
    return item("You are driving a %s in the monsoon. %s Should you drive through?" % (v, s), a, w,
                "If you cannot see the depth, or the water is flowing or deep, do not drive in. Afterwards, test your brakes gently.")


EMG = [("Smoke comes from under the bonnet.", "Stop, switch off the engine and get everyone out and away"),
       ("A tyre bursts at speed.", "Hold the steering firmly and slow down gradually"),
       ("Your brakes suddenly feel soft.", "Pump the brake pedal, change down and use the handbrake gently"),
       ("Your vehicle stalls on a railway crossing.", "Get everyone out and away from the tracks at once"),
       ("The accelerator sticks.", "Shift to neutral, brake firmly and stop safely"),
       ("Your headlights fail at night.", "Slow down, switch on the hazard lights and stop safely off the road")]


def breakdown2(R, lv):
    s, a = R.choice(EMG)
    w = near(R, [x[1] for x in EMG if x[1] != a] + ["Brake as hard as you can and swerve", "Keep driving to the next town"], a)
    return item("%s What should you do?" % s, a, w, "Stay calm, keep control, get off the road safely and protect everyone from other traffic.")



def micro(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    t = R.choice([2, 3, 4, 5])
    m = int(round(v / 3.6))
    d = m * t
    form = R.randrange(2)
    what = "you have a microsleep of %d seconds" % t if form == 0 else "you look down at your phone for %d seconds" % t
    w = ["About %d metres" % x for x in sorted({m, d * 2, d + 12, v * t // 10, d - 7} - {d})]
    R.shuffle(w)
    return item("You are driving at %d km/h when %s. About how far does your vehicle travel with no one watching the road?" % (v, what), "About %d metres" % d, w[:3],
                "%d km/h ÷ 3.6 = %d metres per second. %d × %d = %d metres." % (v, m, m, t, d))


def over(R, lv):
    r = R.choice([35, 40, 45, 50, 55, 60, 70, 80, 90, 100, 120, 150])
    d = r - 30
    w = ["%d mg" % x for x in sorted({r, d + 10, 30, abs(d - 5) or 2, r + 30} - {d})]
    R.shuffle(w)
    return item("A driver's breath test shows %d mg of alcohol per 100 ml of blood. By how much is this over the legal limit?" % r, "%d mg" % d, w[:3],
                "The limit is 30 mg per 100 ml of blood. %d − 30 = %d mg over the limit." % (r, d))


def report_by(R, lv):
    h = R.randrange(1, 13)
    mi = R.choice([0, 15, 30, 45])
    ap = R.choice(["am", "pm"])
    day = R.choice(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    nxt = days[(days.index(day) + 1) % 7]
    tm = "%d:%02d %s" % (h, mi, ap)
    a = "By %s on %s" % (tm, nxt)
    w = ["By %s on %s" % (tm, day), "By %s on %s" % (tm, days[(days.index(day) + 3) % 7]), "By the end of the following week"]
    return item("You were involved in an accident in which someone was hurt, at %s on %s. No police officer was there. By when must you report it at the nearest police station at the latest?" % (tm, day),
                a, w[:3], "Report as soon as possible, and in any case within 24 hours: %s on %s." % (tm, nxt))


STOPD = {30: 14, 40: 22, 50: 31, 60: 41, 70: 53, 80: 66}


def fog(R, lv):
    see = R.choice([20, 30, 40, 50, 60, 80, 100])
    v = R.choice(list(STOPD))
    need = STOPD[v]
    ok = need <= see
    why_ = R.choice(["thick fog", "heavy rain", "a dust storm", "darkness on low beam", "smoke from burning fields"])
    a = "Yes" if ok else "No, slow down until you can stop within %d metres" % see
    w = [x for x in ["Yes", "No, slow down until you can stop within %d metres" % see, "Yes, if you use high beam", "No, speed up to get through it"] if x != a]
    return item("Because of %s you can see only %d metres ahead. At %d km/h you need about %d metres to stop. Is your speed safe?" % (why_, see, v, need), a, w,
                "Always drive so that you can stop within the distance you can see to be clear. %d metres to stop %s %d metres of view." % (need, "fits within" if ok else "is more than", see))


def years_left(R, lv):
    v, mn = R.choice([("a car", 18), ("a motorcycle with gear", 18), ("a gearless motorcycle of up to 50 cc", 16)])
    a_ = R.choice([12, 13, 14, 15, 16, 17])
    if a_ >= mn:
        return None
    d = mn - a_
    w = ["%d year%s" % (x, "" if x == 1 else "s") for x in sorted({d + 1, d + 2, max(1, d - 1), d + 4} - {d})]
    R.shuffle(w)
    return item("You are %d years old. In how many years can you first apply for a learner's licence for %s?" % (a_, v), "%d year%s" % (d, "" if d == 1 else "s"), w[:3],
                "The minimum age for %s is %d%s. %d − %d = %d." % (v, mn, " (with a guardian's consent)" if mn == 16 else "", mn, a_, d))


def veh(f, kind="all"):
    V = {"all": ["car", "motorcycle", "scooter", "jeep", "van", "SUV"], "two": VEH2}[kind]

    def g(R, lv):
        it = f(R, lv)
        if not it:
            return None
        it["q"] = "You drive a %s. %s" % (R.choice(V), it["q"])
        return it
    return g



def plate_ok(R, lv):
    import in_drv_signs as S
    jobs = [("a taxi that carries paying passengers", ("yellow", "black")), ("a family's private petrol car", ("white", "black")),
            ("a private electric scooter", ("green", "white")), ("an electric auto-rickshaw for hire", ("green", "yellow")),
            ("a self-drive rental car", ("black", "yellow")), ("a goods truck", ("yellow", "black"))]
    j, good = R.choice(jobs)
    bg, fg = R.choice([(x[0], x[1]) for x in S.PLATES])
    ok = (bg, fg) == good
    a, w = yn(R, ok, "Yes, it is the right plate", "No, it is the wrong colour of plate", ["Only in its home state", "Only at night"])
    return item(S.plate_svg(bg, fg) + "Is this the right number plate for %s?" % j, a, w,
                "White: private. Yellow: commercial (for hire). Green: electric (white letters private, yellow letters commercial). Black with yellow: self-drive rental. Blue: foreign embassy.")

UNITS = [
    U("licences-documents-and-penalties", 1, "Learner's Licence, Documents, Insurance and Penalties", "Licences and Documents",
      "Learner's licence (LL) test practice on the LL and driving licence rules in India: ages, the six-month LL, the L plate, documents (DL, RC, insurance, PUC), DigiLocker and penalties, with answers.",
      "LL: valid 6 months. Wait 30 days for the test", "Ages, the learner's licence and L plate, licence classes, RC, insurance and PUC, DigiLocker, juvenile offences and penalties.",
      "Licences, documents and penalties (Motor Vehicles Act, 1988, as amended in 2019)",
      ["You can get a <b>learner's licence</b> at <b>18</b> (or <b>16</b> for a gearless motorcycle up to 50 cc, with a guardian's consent). It is valid for <b>six months</b>; wait <b>30 days</b> before the driving test.",
       "Show a red <b>L</b> on white at the front and back. A licensed person must sit beside a learner in a car, and a learner on a two-wheeler may not carry a pillion.",
       "Carry your <b>DL, RC, insurance</b> and <b>PUC</b> certificate (paper or DigiLocker/mParivahan). Third-party insurance is <b>compulsory</b>."],
      [("You got your learner's licence 40 days ago. Can you take the driving test, and when does the LL expire?",
        ["Wait at least 30 days: done", "The LL is valid for six months"], "Yes; the LL expires six months after it was issued")],
      ["Thinking the learner's licence lets you drive alone.", "Driving with an expired PUC certificate or insurance.", "Letting a child under 18 ride a motorcycle."],
      [("What questions are on the LL test?", "The online LL test asks multiple-choice questions on traffic signs, rules of the road and safe driving. In most states you need about 60 percent to pass."),
       ("Is the LL test available in my language?", "Yes. Most states offer the online test in English, Hindi and the state's own language.")],
      dict(qa=LIC_QA, tf=LIC_TF, topic="licences and documents"),
      [(18, age), (16, timeline), (12, ctx(docs, "You drive mostly %s.")), (10, fine), (10, fine2), (12, docfor), (12, lclass), (10, expiry), (8, earliest), (10, ctx(platejob, "You are buying a vehicle %s.")), (14, ctx(teach, "You are learning to drive %s.")), (10, years_left), (14, plate_ok)]),
    U("two-wheelers-helmets-and-seat-belts", 2, "Two-Wheelers, Helmets, Pillion Riders, Seat Belts and Children", "Helmets and Seat Belts",
      "Learner's licence (LL) test practice on helmets for rider and pillion, one pillion only, children on two-wheelers, seat belts for all passengers and child restraints in cars, with answers.",
      "Helmets for rider and pillion. Belts in every seat", "BIS-certified helmets, one pillion only, children aged 9 months to 4 years, the 40 km/h limit, seat belts in front and back, child seats and airbags.",
      "Two-wheelers, helmets, seat belts and children",
      ["On a two-wheeler, the <b>rider and the pillion</b> must wear a fastened, <b>BIS-certified helmet</b>. Only <b>one pillion</b> is allowed.",
       "Children of <b>9 months to 4 years</b> need a crash helmet and a <b>safety harness</b>, and the speed must not exceed <b>40 km/h</b>.",
       "In a car, <b>everyone</b> wears a seat belt, in front and back. Children under 14 need a belt or a <b>child restraint</b>; never on a lap."],
      [("You want to take your 3-year-old daughter on your scooter. What do you need?",
        ["9 months to 4 years: helmet and harness", "Speed up to 40 km/h"], "A fitting crash helmet and a safety harness, and keep to 40 km/h")],
      ["Hanging the helmet on the mirror instead of wearing it.", "Carrying two pillion passengers.", "Letting rear passengers travel without seat belts."],
      [("Is a helmet needed for a short ride?", "Yes. Most crashes happen close to home, and the law applies to every ride."),
       ("What is the fine for riding without a helmet?", "Under the Motor Vehicles Act as amended in 2019, ₹1,000 and disqualification of the licence for three months. Some states set different amounts.")],
      dict(qa=TW_QA, tf=TW_TF, topic="helmets and seat belts"),
      [(18, helmet), (16, pillion), (18, child_tw), (14, belt), (10, ctx(seat, "You are going on a trip %s.")), (14, load), (16, hcheck)]),
    U("alcohol-drugs-fatigue-and-distraction", 3, "Alcohol, Drugs, Fatigue, Mobile Phones and Road Rage", "Alcohol, Fatigue and Phones",
      "Learner's licence (LL) test practice on the 30 mg alcohol limit, breath tests, drugs and medicines, fatigue and microsleeps, mobile phones and distraction, and road rage, with answers.",
      "Alcohol limit: 30 mg per 100 ml of blood", "The 30 mg limit, breath analysers, drugs and drowsy medicines, breaks every two hours, microsleeps, mobile phones, distractions and road rage.",
      "Alcohol, drugs, fatigue and distraction",
      ["The legal limit is <b>30 mg of alcohol per 100 ml of blood</b> (Section 185), but the safest amount is <b>none</b>. Only <b>time</b> removes alcohol.",
       "Take a break at least every <b>two hours</b>; if you feel sleepy, <b>stop and rest</b>. Do not drive after drowsy medicines.",
       "Do not hold or use a <b>mobile phone</b> while driving. Stay calm when others drive badly."],
      [("A breath test shows 45 mg of alcohol per 100 ml of blood. Is the driver over the limit?",
        ["The limit is 30 mg per 100 ml", "45 is more than 30"], "Yes, the driver is over the limit")],
      ["Believing coffee or a cold shower makes you sober.", "Reading messages at a red light.", "Driving on through sleepiness to reach home sooner."],
      [("What happens if I refuse a breath test?", "Police can take you for a medical test, and refusing can lead to a penalty. Never drink and drive."),
       ("Can I use my phone for navigation?", "Set the route before you start and keep the phone in a holder. Do not hold or type on it while driving.")],
      dict(qa=ALC_QA, tf=ALC_TF, topic="alcohol, fatigue and distraction"),
      [(18, bac), (16, phone), (16, veh(tired)), (12, hours), (14, distr), (12, party), (12, veh(meds)), (12, ctx(rage, "You are driving %s.")), (14, micro), (10, over)]),
    U("accidents-emergencies-and-bad-weather", 4, "Accidents, Good Samaritans, First Aid, Bad Weather and Vehicle Checks", "Accidents and Bad Weather",
      "Learner's licence (LL) test practice on duties after an accident, reporting within 24 hours, the Good Samaritan law, 112 and first aid, monsoon, fog and flooded roads, and vehicle checks, with answers.",
      "After a crash: help the injured, report in 24 hours", "Duties after an accident, Good Samaritans, 112 and 1033, the golden hour, first aid, monsoon rain, fog, flooded roads, fires and vehicle checks.",
      "Accidents, emergencies, bad weather and vehicle care",
      ["After an accident with injuries, get <b>medical help</b> for the injured and <b>report to the police within 24 hours</b> (Section 134). Call <b>112</b>.",
       "<b>Good Samaritans</b> who help victims are protected by law (Section 134A). Do not move the injured unless they are in danger.",
       "In rain and fog, <b>slow down</b> and keep a bigger gap. Never drive into water whose depth you cannot see. Check tyres <b>every week</b>."],
      [("You see a crash and an injured rider on the road. What do you do, in order?",
        ["Make the scene safe", "Call 112", "Give first aid if you can"], "Stop safely, warn traffic, call 112 and help without moving the rider unless in danger")],
      ["Driving away from an accident you were involved in.", "Pulling off an injured rider's helmet.", "Driving into a flooded underpass."],
      [("Will I get into trouble for taking an injured person to hospital?", "No. The Good Samaritan law protects you. You do not have to give your name, and hospitals must not detain you or demand payment."),
       ("What number should I call on a national highway?", "Call 112 for emergencies, or the NHAI helpline 1033 for help on national highways.")],
      dict(qa=ACC_QA, tf=ACC_TF, topic="accidents and emergencies"),
      [(14, steps), (18, ctx(aid, "You are driving %s.")), (18, weather), (12, veh(check)), (12, ctx(numbers, "You are travelling %s.")), (16, flood), (10, ctx(breakdown2, "You are driving %s.")), (16, fog), (6, report_by), (8, ctx(steps, "You come across a crash %s."))]),
]
