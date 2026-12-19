# -*- coding: utf-8 -*-
"""Canadian knowledge test practice, part 3: safe driving (drv.py ca-on|ca-bc safe-driving)."""
import drv
from sci_common import item
from us_dmv import near, cap
from ca_drv_p import P, fmt, rows


def yn(R, ok, yes, no, extra):
    a = yes if ok else no
    w = [no if ok else yes] + extra
    return a, w[:3]


# ================================================================ licensing and points
LIC_QA_ON = [
    ("How many questions are on the Ontario G1 knowledge test?", "40: 20 on road signs and 20 on rules of the road",
     ["20: all of them on road signs", "50: 25 on signs and 25 on rules", "100: all of them on rules of the road"], "You need at least 16 correct answers in each of the two parts."),
    ("How long must you hold a G1 licence before taking the G2 road test?", "At least 12 months, or 8 months with an approved driver education course",
     ["At least 3 months, with or without any course", "At least 24 months in every case", "There is no waiting time at all"], "An approved beginner driver education course can shorten the G1 period to 8 months."),
    ("Who must sit beside a G1 driver?", "A fully licensed driver with at least four years of driving experience",
     ["Any adult over 18, licensed or not", "Any G2 driver with one year of experience", "No one, after six months"], "The accompanying driver must also have a blood alcohol level under 0.05."),
    ("When may a G1 driver not drive?", "Between midnight and 5 a.m.", ["Between 9 p.m. and 6 a.m.", "On weekends", "In the rain"],
     "G1 drivers may not drive between midnight and 5 a.m."),
    ("What blood alcohol level must a G1 or G2 driver have?", "Zero", ["Less than 0.05", "Less than 0.08", "Less than 0.10"], "Novice drivers must not have any alcohol in their blood."),
    ("Until what age must every driver in Ontario have a zero blood alcohol level?", "21 and under", ["18 and under", "16 and under", "25 and under"],
     "Drivers 21 and under must have zero blood alcohol, whatever their licence class."),
    ("How long do demerit points stay on your Ontario driving record?", "Two years from the date of the offence", ["Six months", "Ten years", "For life"],
     "Points stay on your record for two years from the date of the offence."),
    ("A novice driver reaches 9 demerit points. What happens?", "The licence is suspended for 60 days", ["A warning letter only", "Nothing until 15 points", "A $50 fine"],
     "Novice drivers get a warning letter at 2 points, may be called to an interview at 6, and lose their licence for 60 days at 9."),
    ("A fully licensed driver reaches 15 demerit points. What happens?", "The licence is suspended for 30 days", ["A warning letter only", "Nothing happens", "A 60-day suspension"],
     "Fully licensed drivers get a warning letter at 6 points, may have an interview at 9, and lose their licence for 30 days at 15."),
    ("Which drivers may a G2 driver aged 19 or under carry between midnight and 5 a.m. in the first six months?", "Only one passenger aged 19 or under",
     ["Up to three passengers aged 19 or under", "Any number of friends", "No passengers at all"], "The limit does not apply if a fully licensed driver with four years' experience is in the front seat, or if the passengers are immediate family."),
    ("Which roads may a G1 driver not use without a licensed driving instructor?", "400-series highways and high-speed expressways",
     ["Any road with traffic lights", "Any road in a city", "Any road with a 60 km/h limit"], "Examples of high-speed expressways include the QEW, the Don Valley Parkway and the Gardiner Expressway."),
    ("What must you carry when you drive?", "Your driver’s licence, the vehicle permit and proof of insurance",
     ["Only your licence", "Only your insurance card", "Your passport"], "Show them to a police officer when asked."),
]
LIC_QA_BC = [
    ("How many questions are on the ICBC knowledge test?", "50, and you need at least 40 correct", ["40, and you need at least 32 correct", "25, and you need all of them correct", "100, and you need at least 50 correct"],
     "The test covers road signs and the rules of the road. You must also pass a vision screening."),
    ("How long must you be a learner (L) before taking the Class 7 road test?", "At least 12 months", ["At least 3 months", "At least 24 months", "At least 6 weeks"],
     "Learners must hold their licence for at least 12 months before the Class 7 road test."),
    ("Who may supervise a learner driver in B.C.?", "A person 25 or older with a valid Class 1 to 5 licence, seated beside you",
     ["Any licensed driver 19 or older, in any seat", "Any adult over 21, licensed or not", "A novice driver with an N sign"], "The supervisor must sit in the front passenger seat."),
    ("How many passengers may a learner (L) driver carry?", "Two, including the supervisor", ["One, not including the supervisor", "Four, including the supervisor", "Any number"],
     "Learners may carry the supervisor and one other passenger."),
    ("When may a learner (L) driver not drive?", "Between midnight and 5 a.m.", ["Between 9 p.m. and 6 a.m.", "On weekends", "On highways only"], "Learners may not drive between midnight and 5 a.m."),
    ("What must learner and novice drivers display on their vehicle?", "An L or N sign on the back", ["A yellow flag on the antenna", "Nothing", "A sticker on the windshield"],
     "Display the L sign as a learner and the N sign as a novice."),
    ("How many passengers may a novice (N) driver carry, unless the supervisor or family rules apply?", "One passenger", ["Two passengers", "Three passengers", "No passengers"],
     "N drivers may carry only one passenger unless a supervisor 25 or older is present or the passengers are immediate family."),
    ("How long is the novice (N) stage in B.C.?", "At least 24 months", ["At least 6 months", "At least 12 months", "At least 5 years"],
     "You must drive for at least 24 months without a driving prohibition before taking the Class 5 road test."),
    ("May learner and novice drivers use a phone in hands-free mode while driving?", "No, they may not use any electronic device",
     ["Yes, if it is mounted", "Yes, for calls only", "Yes, on highways only"], "L and N drivers may not use electronic devices at all while driving, except to call 911 after pulling over safely."),
    ("What blood alcohol level must L and N drivers have?", "Zero", ["Less than 0.05", "Less than 0.08", "Less than 0.10"], "Learner and novice drivers must have no alcohol or drugs in their body."),
    ("What must you carry when you drive in B.C.?", "Your driver’s licence and the vehicle's insurance documents", ["Only your licence", "Only your passport", "A letter from your parents"],
     "Show them to a police officer when asked."),
    ("What can happen to drivers who collect penalty points in B.C.?", "They pay Driver Penalty Point premiums to ICBC and may be prohibited from driving",
     ["Nothing, points have no effect", "They get a refund on their insurance", "They must retake the vision test only"], "Points from tickets can lead to premiums and driving prohibitions."),
]
LIC_QA = [
    ("Why does a graduated licensing system exist?", "To let new drivers gain experience in lower-risk conditions first",
     ["To make licences cost more", "To keep new drivers off the road for years", "To test only older drivers"], "New drivers have the highest crash risk, so they learn step by step."),
    ("What must you do if you change your address?", "Tell the licensing office within the time set by law", ["Nothing", "Wait until your licence expires", "Tell only your insurance company"],
     "Keep your address up to date so that you receive notices."),
    ("May you drive a vehicle without insurance?", "No, every vehicle on the road must be insured", ["Yes, for short trips", "Yes, if the owner says so", "Yes, at night"],
     "Driving without insurance brings heavy fines and loss of your licence."),
    ("May you lend your licence to a friend?", "No, never", ["Yes, if they have passed the test", "Yes, for one day", "Yes, if they are your relative"],
     "Lending or using someone else's licence is an offence."),
]
LIC_TF_ON = [
    "the G1 knowledge test has [40|20|50|100] multiple-choice questions",
    "on the G1 test you need at least [16|10|20|12] correct answers in each part",
    "a G1 driver must hold the licence for at least [12 months, or 8 with an approved course|3 months|24 months|1 month] before the G2 road test",
    "the person beside a G1 driver must have at least [four|one|two|ten] years of driving experience",
    "the accompanying driver must have a blood alcohol level under [0.05|0.08|0.10|0.20]",
    "G1 drivers may not drive between [midnight and 5 a.m.|9 p.m. and 6 a.m.|6 p.m. and midnight|noon and 3 p.m.]",
    "G1 drivers may not drive on [400-series highways|city streets|roads with lights|gravel roads] unless with a driving instructor",
    "drivers aged [21 and under|18 and under|25 and under|16 and under] must have zero blood alcohol in Ontario",
    "demerit points stay on an Ontario driving record for [two years|six months|ten years|life]",
    "a novice driver with [9|2|5|15] demerit points has the licence suspended for 60 days",
    "a fully licensed driver with [15|9|6|30] demerit points has the licence suspended for 30 days",
    "a novice driver gets a warning letter at [2|9|15|20] demerit points",
    "G1 and G2 drivers must have a blood alcohol level of [zero|less than 0.05|less than 0.08|less than 0.10]",
    "a G2 driver must hold the licence for at least [12 months|1 month|5 years|3 months] before the full G road test",
    "in the G1 stage, the only other person in the front seat must be [the accompanying driver|a friend under 19|any passenger|a child]",
]
LIC_TF_BC = [
    "the ICBC knowledge test has [50|40|20|100] questions",
    "to pass the ICBC knowledge test you need at least [40|30|25|45] correct answers",
    "a learner must hold the L licence for at least [12 months|3 months|24 months|6 weeks] before the Class 7 road test",
    "a supervisor for a learner must be at least [25|19|21|30] years old",
    "a learner may carry [two passengers including the supervisor|four passengers|no passengers|any number of passengers]",
    "learner drivers may not drive between [midnight and 5 a.m.|9 p.m. and 6 a.m.|6 p.m. and midnight|noon and 3 p.m.]",
    "learner and novice drivers must display [an L or N sign|a yellow flag|a parking permit|nothing]",
    "a novice driver may carry [one passenger|two passengers|four passengers|no passengers] unless the supervisor or family rule applies",
    "the novice stage lasts at least [24 months|6 months|12 months|5 years]",
    "learner and novice drivers may [not use electronic devices at all|use hands-free phones|text at red lights|use mounted phones for calls]",
    "learner and novice drivers must have [no alcohol or drugs|less than 0.05 alcohol|less than 0.08 alcohol|any amount below the limit]",
    "the last step of B.C.'s graduated licensing program is the [Class 5 road test|knowledge test|vision test|learner test]",
]
LIC_TF = [
    "every vehicle driven on the road must be [insured|new|painted|washed]",
    "you must not lend your [driver's licence|sunglasses|road map|umbrella] to anyone",
    "graduated licensing lets new drivers gain experience in [lower-risk conditions|any condition at once|only on highways|only at night]",
    "you must show your licence when asked by [a police officer|any driver|a store clerk|a passenger]",
    "new drivers have a [higher|lower|equal|zero] crash risk than experienced drivers",
]


def gls_on(R, lv):
    stage = R.choice(["G1", "G2 (aged 18)"])
    if stage == "G1":
        sits = [("at 1 a.m. with a fully licensed parent beside you", False, "G1 drivers may not drive between midnight and 5 a.m."),
                ("at 4 p.m. with a fully licensed parent (30 years' experience) beside you", True, "That meets the G1 conditions."),
                ("at 10 a.m. alone", False, "A G1 driver must always have an accompanying driver with four years' experience."),
                ("on Highway 401 with your fully licensed aunt beside you", False, "G1 drivers may not use 400-series highways unless the accompanying driver is a driving instructor."),
                ("at 7 p.m. with a friend who got a full G licence two years ago", False, "The accompanying driver must have at least four years of experience."),
                ("at 2 p.m. with your father, who has 20 years' experience and has had two beers (BAC 0.06)", False, "The accompanying driver must have a blood alcohol level under 0.05."),
                ("at 6 p.m. after drinking one beer, with your fully licensed mother beside you", False, "G1 drivers must have zero blood alcohol."),
                ("at 3 p.m. on a 401 on-ramp with a licensed driving instructor in a dual-control car", True, "A G1 driver may use 400-series highways with a licensed driving instructor.")]
    else:
        sits = [("at 1 a.m. alone", True, "G2 drivers may drive at any time; passenger limits apply only to drivers 19 and under."),
                ("at 2 a.m. in your first six months, with two friends aged 17 in the car", False, "Between midnight and 5 a.m. in the first six months, a G2 driver aged 19 or under may carry only one passenger aged 19 or under."),
                ("at 3 p.m. on Highway 401 alone", True, "G2 drivers may drive on all roads."),
                ("after one glass of wine", False, "G2 drivers must have zero blood alcohol."),
                ("at 1 a.m. in your first six months with your two younger brothers in the car", True, "The passenger limit does not apply to immediate family members."),
                ("at noon with four friends and four working seat belts for them", True, "The daytime passenger limit is the number of working seat belts.")]
    s, ok, why = R.choice(sits)
    a, w = yn(R, ok, "Yes, this is allowed", "No, this breaks a licence condition", ["Only if you drive under 50 km/h", "Only with your hazard lights on"])
    return item("You have an Ontario %s licence. May you drive %s?" % (stage, s), a, w, why)


def gls_bc(R, lv):
    stage = R.choice(["learner (L)", "novice (N)"])
    if stage.startswith("learner"):
        sits = [("at 1 a.m. with your 40-year-old fully licensed mother beside you", False, "Learners may not drive between midnight and 5 a.m."),
                ("at 4 p.m. with your 22-year-old fully licensed brother beside you", False, "The supervisor must be 25 or older."),
                ("at 4 p.m. with your 45-year-old fully licensed father beside you and one friend in the back", True, "That meets the L conditions."),
                ("at 5 p.m. with your 30-year-old supervisor and three friends in the back", False, "Learners may carry only two passengers, including the supervisor."),
                ("at 2 p.m. alone", False, "Learners must always have a qualified supervisor beside them."),
                ("using a phone in hands-free mode, with your supervisor beside you", False, "Learners may not use any electronic device while driving."),
                ("without your L sign displayed, with your supervisor beside you", False, "Learners must display the L sign."),
                ("after one beer, with your supervisor beside you", False, "Learners must have no alcohol in their body.")]
    else:
        sits = [("at 1 a.m. alone", True, "There is no night-time limit for novice drivers."),
                ("with two friends aged 18 in the car and no supervisor", False, "Novice drivers may carry only one passenger unless a supervisor 25 or older is present or the passengers are immediate family."),
                ("with your two younger sisters in the car", True, "The passenger limit does not apply to immediate family."),
                ("using a phone mounted on the dash for directions", False, "Novice drivers may not use any electronic device while driving."),
                ("on a highway at 3 p.m. with your N sign displayed", True, "Novice drivers may drive on any road."),
                ("after one glass of wine", False, "Novice drivers must have no alcohol in their body."),
                ("with three friends and a 30-year-old fully licensed supervisor beside you", True, "With a supervisor 25 or older present, the one-passenger limit does not apply.")]
    s, ok, why = R.choice(sits)
    a, w = yn(R, ok, "Yes, this is allowed", "No, this breaks a licence condition", ["Only if you drive under 50 km/h", "Only with your hazard lights on"])
    return item("You have a B.C. %s licence. May you drive %s?" % (stage, s), a, w, why)


def points_on(R, lv):
    nov = R.random() < 0.5
    pts = R.choice([2, 3, 4, 6, 7, 9, 10, 12, 15]) if nov else R.choice([3, 6, 7, 9, 12, 15, 16])
    if nov:
        a = "A 60-day licence suspension" if pts >= 9 else "A possible interview with the ministry" if pts >= 6 else "A warning letter"
        why = "Novice drivers: warning letter at 2 points, possible interview at 6, 60-day suspension at 9."
    else:
        a = "A 30-day licence suspension" if pts >= 15 else "A possible interview with the ministry" if pts >= 9 else "A warning letter" if pts >= 6 else "Nothing yet, but the points stay for two years"
        why = "Fully licensed drivers: warning letter at 6 points, possible interview at 9, 30-day suspension at 15."
    opts = ["A warning letter", "A possible interview with the ministry", "A 60-day licence suspension", "A 30-day licence suspension", "Nothing yet, but the points stay for two years"]
    w = [x for x in opts if x != a]
    R.shuffle(w)
    return item("An Ontario %s driver has %d demerit points. What is most likely to happen?" % ("novice (G1 or G2)" if nov else "fully licensed (class G)", pts), a, w[:3], why)


# ================================================================ alcohol, drugs and distraction
IMP_QA = [
    ("What is the Criminal Code blood alcohol limit for drivers in Canada?", "80 milligrams of alcohol in 100 millilitres of blood (0.08)",
     ["50 milligrams of alcohol in 100 millilitres of blood (0.05)", "100 milligrams of alcohol in 100 millilitres of blood (0.10)", "There is no limit for adults"],
     "Driving with a blood alcohol concentration of 80 mg or more is a criminal offence."),
    ("What is the only thing that lowers your blood alcohol level?", "Time", ["Coffee", "A cold shower", "Fresh air"], "Your body needs time to remove alcohol; coffee or showers do not help."),
    ("How does alcohol affect driving?", "It slows your reactions and harms judgment, vision and coordination",
     ["It sharpens your reactions slightly", "It only makes you sleepy the next day", "It has no effect below the legal limit"], "Even small amounts affect your driving."),
    ("Is driving while impaired by cannabis or other drugs an offence?", "Yes, drug-impaired driving is a criminal offence", ["No, only alcohol counts", "Only for new drivers", "Only at night"],
     "Police can test for drugs and charge drivers who are impaired by them."),
    ("Can prescription or over-the-counter medicine affect your driving?", "Yes, some can make you drowsy or impaired", ["No, never", "Only if it is illegal", "Only in winter"],
     "Read the label and ask a pharmacist whether it is safe to drive."),
    ("What happens if you refuse a police request for a breath sample?", "You face penalties as serious as impaired driving", ["Nothing", "A small fine", "A warning only"],
     "Refusing a lawful demand is a criminal offence."),
    ("When is it legal to hold a phone while driving?", "Only to call 911 in an emergency when it is not safe to pull over, or when you are parked out of traffic",
     ["Whenever you are stopped at a red light", "Whenever traffic is moving slowly", "Whenever you need to send a short text"],
     "Holding a phone or other device while driving is illegal, even at a red light."),
    ("What is the safest thing to do if you feel very tired while driving?", "Pull off the road to a safe place and rest",
     ["Open the window and keep going", "Drink coffee and drive faster", "Turn up the radio"], "Fresh air and music do not cure fatigue."),
    ("What is the best way to get home after drinking?", "Use a designated driver, a taxi, transit or stay the night",
     ["Drive slowly with the windows open", "Drink coffee first and then drive", "Drive only on back roads"], "Plan ahead so you never drive impaired."),
    ("How long can a small amount of cannabis affect your driving?", "For several hours, and the effects are hard to judge yourself",
     ["Only a few minutes", "Only the next day", "It never affects driving"], "Do not drive after using cannabis."),
]
IMP_QA_ON = [
    ("In Ontario, what happens the first time a fully licensed driver is caught with a blood alcohol level between 0.05 and 0.08?",
     "An immediate 3-day licence suspension and a penalty", ["A 90-day suspension", "Nothing, it is under 0.08", "A warning only"],
     "This is the warn range. Penalties increase for a second and third time."),
    ("What are the penalties for a fully licensed Ontario driver convicted of using a hand-held phone for the first time?", "A fine of $615 to $1,000, 3 demerit points and a 3-day suspension",
     ["A $50 fine only", "A warning letter only", "A 1-year suspension"], "Penalties increase for a second and third conviction. Novice drivers face licence suspensions instead of demerit points."),
]
IMP_QA_BC = [
    ("In B.C., what happens the first time a driver blows in the warn range (0.05 to 0.08)?", "An immediate 3-day driving prohibition", ["A 90-day prohibition", "Nothing", "A warning only"],
     "Immediate roadside prohibitions get longer for repeat warn-range results. A fail (0.08 or more) brings a 90-day prohibition."),
    ("What is the fine for using a hand-held electronic device while driving in B.C.?", "$368 and 4 penalty points", ["$50 and no points", "$1,000 and 1 point", "A warning only"],
     "Penalty points also add Driver Penalty Point premiums to pay to ICBC."),
]
IMP_TF = [
    "the Criminal Code limit for blood alcohol is [80 mg in 100 mL of blood|50 mg in 100 mL of blood|100 mg in 100 mL of blood|20 mg in 100 mL of blood]",
    "the only thing that lowers your blood alcohol level is [time|coffee|a cold shower|fresh air]",
    "alcohol [slows your reactions|speeds up your reactions|improves your vision|has no effect below 0.08]",
    "driving while impaired by [cannabis or other drugs|caffeine|water|sugar] is a criminal offence",
    "some medicines can make you [drowsy|more alert|faster|a better driver]",
    "refusing a lawful demand for a breath sample is [a criminal offence|allowed|a minor ticket|a warning]",
    "holding a phone while driving is illegal even when you are [stopped at a red light|parked out of traffic|outside the car|at home]",
    "if you feel very tired while driving you should [pull off the road and rest|open the window and keep going|drive faster|turn up the radio]",
    "a designated driver is someone who [does not drink and drives the others home|drinks only a little|drives only on highways|drives only at night]",
    "eating, grooming and reading while driving are forms of [distracted driving|defensive driving|safe driving|economy driving]",
    "you should set your GPS route [before you start driving|while merging|at a green light|while turning]",
    "fatigue can affect your driving as much as [alcohol|music|sunglasses|air conditioning]",
    "the effects of cannabis on driving can last [for several hours|only a few minutes|until the next week|not at all]",
    "you may hold a phone to call 911 in an emergency when [it is not safe to pull over|you are late|traffic is slow|you are on a highway]",
]
IMP_TF_ON = [
    "in Ontario, a fully licensed driver with a blood alcohol level of 0.05 to 0.08 the first time gets [a 3-day suspension|a 90-day suspension|no penalty|a warning letter only]",
    "Ontario drivers [21 and under|18 and under|25 and under|16 and under] must have zero blood alcohol",
    "a fully licensed Ontario driver convicted of using a hand-held phone the first time gets [3 demerit points|no demerit points|6 demerit points|1 demerit point]",
    "a first conviction for distracted driving in Ontario brings a fine of [$615 to $1,000|$50 to $100|$10,000|$5]",
]
IMP_TF_BC = [
    "in B.C., a first warn-range result (0.05 to 0.08) brings an immediate [3-day prohibition|90-day prohibition|warning only|1-year prohibition]",
    "in B.C., a fail result (0.08 or more) brings an immediate [90-day prohibition|3-day prohibition|warning|fine only]",
    "the fine for using a hand-held device while driving in B.C. is [$368|$50|$1,000|$100]",
    "using a hand-held device while driving in B.C. adds [4 penalty points|1 penalty point|10 penalty points|no points]",
    "L and N drivers in B.C. may not use [any electronic device|their mirrors|their seat belts|their wipers] while driving",
]


def bac(P):
    def f(R, lv):
        b = R.choice([x / 100.0 for x in range(0, 19)])
        if P["id"] == "on":
            who = R.choice(["a fully licensed 35-year-old driver", "a G2 driver aged 24", "a fully licensed 20-year-old driver", "a fully licensed 50-year-old driver",
                            "a fully licensed 22-year-old driver", "a G1 driver aged 30", "a fully licensed 19-year-old driver"])
            zero = "G1" in who or "G2" in who or "20-year-old" in who or "19-year-old" in who
        else:
            who = R.choice(["a fully licensed 35-year-old driver", "a novice (N) driver", "a learner (L) driver", "a fully licensed 50-year-old driver",
                            "a fully licensed 23-year-old driver", "a novice (N) driver aged 30"])
            zero = "novice" in who or "learner" in who
        if b >= 0.08:
            a = "Over the Criminal Code limit: a criminal offence"
        elif zero and b > 0:
            a = "Breaks the zero alcohol rule for this driver"
        elif b >= 0.05:
            a = "In the warn range: an immediate roadside penalty"
        else:
            a = "Below the provincial limits for this driver"
        opts = ["Over the Criminal Code limit: a criminal offence", "Breaks the zero alcohol rule for this driver", "In the warn range: an immediate roadside penalty",
                "Below the provincial limits for this driver"]
        w = [x for x in opts if x != a]
        why = ("0.08 or more is over the Criminal Code limit. 0.05 to 0.08 is the warn range with roadside penalties. "
               + ("Drivers 21 and under and novice drivers must have zero alcohol." if P["id"] == "on" else "Learner and novice drivers must have zero alcohol."))
        return item("In %s, %s has a blood alcohol level of %s. Which is true?" % (P["prov"], who, ("%.2f" % b) if b else "0.00"), a, w, why + " The safest choice is never to drink and drive.")
    return f


ACTS = [("holding a phone to read a text", "moving"), ("holding a phone to read a text", "stopped at a red light"),
        ("tapping once on a phone mounted to the dash to answer a call", "moving"), ("talking hands-free through the car's speakers", "moving"),
        ("typing an address into a GPS held in your hand", "stopped in traffic"), ("using a phone after parking in a lot, out of traffic", "parked"),
        ("calling 911 to report a crash, with no safe place to pull over", "moving"), ("holding a phone to take a photo", "stopped at a red light")]


def phone(P):
    def f(R, lv):
        act, state = R.choice(ACTS)
        new = R.random() < 0.4
        who = ("a G1 or G2 driver" if P["id"] == "on" else "an L or N driver") if new else "a fully licensed driver"
        if state == "parked":
            ok = True
            why = "The rules apply while you are driving, including when stopped in traffic, but not when you are safely parked out of traffic."
        elif "911" in act:
            ok = True
            why = "You may call 911 in an emergency if it is not safe to pull over."
        elif act.startswith("holding") or act.startswith("typing"):
            ok = False
            why = "Holding or using a hand-held device while driving is illegal, even when stopped at a light or in traffic."
        else:
            if new and P["id"] == "bc":
                ok = False
                why = "In B.C., L and N drivers may not use any electronic device, even hands-free."
            else:
                ok = True
                why = "Hands-free use, with one touch on a mounted device, is allowed for fully licensed drivers, but it is still distracting."
                if new:
                    why = "In Ontario, novice drivers may use hands-free devices with one touch, like other drivers, but it is still distracting."
        a, w = yn(R, ok, "Yes, it is allowed", "No, it is illegal", ["Only on weekends", "Only below 30 km/h"])
        return item("In %s, %s is %s while %s. Is this allowed?" % (P["prov"], who, act, state), a, w, why)
    return f


# ================================================================ winter, night and bad weather
WX_QA = [
    ("What should you do if your rear wheels skid to the right?", "Ease off the gas and steer gently to the right, where you want to go",
     ["Brake hard and steer to the left", "Speed up and steer to the left", "Let go of the steering wheel"], "Look and steer where you want the front of the car to go; avoid hard braking."),
    ("How should you brake on ice in a car with anti-lock brakes (ABS)?", "Press firmly and keep steady pressure; do not pump", ["Pump the brake quickly", "Brake only with the parking brake", "Do not brake at all"],
     "With ABS, keep firm, steady pressure and steer. Without ABS, use threshold braking."),
    ("What is black ice?", "A thin, clear layer of ice that looks like wet pavement", ["Ice mixed with dirt and gravel", "Ice found only on lakes", "Snow that has turned black"],
     "Black ice often forms on bridges, overpasses and shaded areas. Slow down when the temperature is near freezing."),
    ("Where does ice often form first?", "On bridges, overpasses and in shaded areas", ["On sunny straight roads", "In tunnels", "In parking garages"],
     "Bridges and overpasses lose heat from above and below, so they freeze first."),
    ("What should you do before driving in winter?", "Clear all snow and ice from the windows, lights, mirrors, hood and roof",
     ["Clear only a small hole in the windshield", "Clear only the driver's window", "Clear nothing; the heater will melt it"], "You must be able to see in every direction, and snow from your roof can blind others."),
    ("What causes hydroplaning?", "Water building up between the tires and the road", ["Driving too slowly in rain", "Using winter tires in summer", "Low beams at night"],
     "If you hydroplane, ease off the gas, keep the wheel straight and do not brake hard."),
    ("Which lights should you use in fog?", "Low beams, and fog lights if you have them", ["High beams", "Parking lights only", "Hazard lights while moving"],
     "High beams reflect off the fog and make it harder to see."),
    ("A snowplow is clearing the road ahead. What should you do?", "Stay well back and do not pass it", ["Pass it quickly on the right", "Follow very closely", "Sound your horn"],
     "Snowplows throw snow and may stop or turn suddenly; the road ahead of them is not cleared."),
    ("What should you keep in your car for winter driving?", "A winter survival kit: scraper, shovel, blanket, sand or kitty litter, booster cables and a flashlight",
     ["Only a phone charger", "Only sunglasses", "Nothing"], "If you get stuck, stay with your vehicle and keep the exhaust pipe clear of snow."),
    ("You are stuck in snow. What is safest?", "Stay with the vehicle, keep the exhaust pipe clear and run the engine only briefly",
     ["Walk away to find help in the storm", "Run the engine all the time with windows shut", "Sleep with the engine on and the exhaust buried"], "Carbon monoxide can build up if the exhaust is blocked."),
    ("What does ‘overdriving your headlights’ mean?", "Driving too fast to stop within the distance lit by your headlights",
     ["Using high beams in the city", "Leaving your lights on", "Using fog lights in clear weather"], "Slow down at night so you can stop in time."),
    ("Where should you look when an oncoming car's lights are too bright?", "Towards the right edge of your lane", ["Straight into the lights", "At your speedometer", "At the centre line only"],
     "Looking right helps you avoid being blinded while staying in your lane."),
]
WX_QA_ON = [
    ("When must you use your headlights in Ontario?", "From one-half hour before sunset to one-half hour after sunrise, and when you cannot see 150 m ahead",
     ["Only after midnight", "Only in the rain", "From sunset to sunrise only"], "You must also use them when visibility is poor."),
    ("When must you dim your high beams in Ontario?", "Within 150 m of an oncoming vehicle and within 60 m of a vehicle you are following",
     ["Within 50 m of an oncoming vehicle only", "Only in cities", "Within 300 m of any vehicle"], "Bright lights can blind other drivers."),
    ("Are winter tires required by law in Ontario?", "No, but they are strongly recommended and insurers must offer a discount", ["Yes, from October to April", "Yes, all year", "Yes, only in Toronto"],
     "Winter tires grip much better below about 7 °C."),
]
WX_QA_BC = [
    ("When must you use your headlights in B.C.?", "From one-half hour after sunset to one-half hour before sunrise, and when you cannot see 150 m ahead",
     ["Only after midnight", "Only in the rain", "From noon to sunset"], "Turn them on whenever visibility is poor."),
    ("When are winter tires or chains required on most B.C. highways?", "From October 1 to March 31, where signs are posted", ["All year", "Only in January", "Never"],
     "On some routes the rule runs until April 30. Winter tires have the mountain-snowflake or M+S symbol and at least 3.5 mm of tread."),
    ("What tread depth must winter tires have on B.C. highways where they are required?", "At least 3.5 mm", ["At least 1 mm", "At least 10 mm", "Any depth"],
     "They must also have the mountain-snowflake or M+S symbol."),
]
WX_TF = [
    "if your rear wheels skid, you should steer [in the direction you want to go|the opposite way|hard to the left|nowhere]",
    "with anti-lock brakes you should [press firmly and keep steady pressure|pump the brake|brake with the parking brake|not brake at all]",
    "black ice looks like [wet pavement|white snow|grey gravel|a puddle of oil]",
    "ice often forms first on [bridges and overpasses|sunny straight roads|tunnels|parking garages]",
    "before driving in winter you must clear snow from the windows, lights and [roof|tires only|antenna only|exhaust only]",
    "hydroplaning happens when [water builds up between the tires and the road|tires are too warm|you drive too slowly|you use low beams]",
    "in fog you should use [low beams|high beams|parking lights only|no lights]",
    "you should not pass a [snowplow that is clearing the road|parked car|bicycle at a light|bus in a lot]",
    "if you are stuck in snow, keep the [exhaust pipe clear|windows sealed with the engine running|trunk open|doors open]",
    "at night you should drive so that you can stop within the distance [lit by your headlights|of one car|you can hear|you remember]",
    "when an oncoming car's lights are too bright, look towards the [right edge of your lane|lights|centre line|sky]",
    "winter tires grip better than all-season tires when the temperature is below about [7 °C|20 °C|30 °C|−30 °C only]",
    "on a slippery road you should brake, steer and accelerate [gently|sharply|at the same time|only at speed]",
    "if your wheels start to spin on ice, you should [ease off the gas|press the gas harder|brake hard|turn the wheel quickly]",
    "a winter survival kit should include a [blanket and a flashlight|swimsuit|beach umbrella|cooler of ice]",
    "you must use headlights whenever you cannot see clearly [150 m|15 m|500 m|1 km] ahead",
]
WX_TF_ON = ["in Ontario you must dim your high beams within [150 m|50 m|300 m|1 km] of an oncoming vehicle",
            "in Ontario you must dim your high beams within [60 m|10 m|300 m|1 km] of a vehicle you are following",
            "in Ontario headlights are required from one-half hour [before sunset|after sunset|before noon|after noon]",
            "winter tires in Ontario are [recommended but not required by law|required from October to April|required all year|not allowed]"]
WX_TF_BC = ["in B.C. headlights are required from one-half hour [after sunset|before sunset|before noon|after noon]",
            "on most B.C. highways where signs are posted, winter tires are required from [October 1 to March 31|June 1 to August 31|January only|all year]",
            "winter tires on B.C. highways must have at least [3.5 mm|1 mm|10 mm|0.5 mm] of tread"]


def lights_time(P):
    def f(R, lv):
        ss = R.choice([16 * 60 + 40, 16 * 60 + 55, 17 * 60 + 5, 17 * 60 + 35, 18 * 60 + 20, 19 * 60 + 30, 20 * 60 + 15, 20 * 60 + 50, 21 * 60 + 10])
        d = R.choice([-55, -50, -40, -35, -25, -20, -15, -5, 5, 15, 20, 25, 35, 40, 55])
        t = ss + d
        need = d >= -30 if P["id"] == "on" else d >= 30

        def hm(m):
            h, mm = divmod(m, 60)
            return "%d:%02d p.m." % (h - 12 if h > 12 else h, mm)
        a = "Yes, the law requires them now" if need else "Not yet by law, but they help others see you"
        w = [x for x in ["Yes, the law requires them now", "Not yet by law, but they help others see you", "No, headlights are only for after midnight",
                         "Only if it is raining"] if x != a]
        rule = "from one-half hour before sunset" if P["id"] == "on" else "from one-half hour after sunset"
        return item("In %s the sun sets at %s today. It is now %s and the sky is clear. Are you required to have your headlights on?" % (P["prov"], hm(ss), hm(t)), a, w,
                    "In %s headlights are required %s, and whenever you cannot see clearly 150 m ahead." % (P["prov"], rule))
    return f


def dim(P):
    def f(R, lv):
        who = R.choice(["an oncoming car", "a car you are following"]) if P["id"] == "on" else "an oncoming car"
        d = R.choice([30, 40, 50, 60, 75, 90, 100, 120, 140, 150, 160, 200, 250, 300, 400, 500])
        need = d <= (150 if who == "an oncoming car" else 60)
        a, w = yn(R, need, "Yes, switch to low beams now", "No, not yet", ["Only if the other driver flashes you", "Only in the city"])
        rule = "within 150 m of an oncoming vehicle" + (" and within 60 m of a vehicle you are following" if P["id"] == "on" else "")
        return item("You are driving at night with high beams on. %s is %d m away. Must you dim your lights?" % (cap(who), d), a, w,
                    "Dim your high beams %s." % rule)
    return f


SKID = [("your rear wheels slide to the right", "Ease off the gas and steer gently to the right"),
        ("your rear wheels slide to the left", "Ease off the gas and steer gently to the left"),
        ("your car hydroplanes on a wet road", "Ease off the gas and keep the wheel straight"),
        ("your wheels spin as you try to start on ice", "Ease off the gas and start gently"),
        ("you must stop quickly on ice in a car with ABS", "Press the brake firmly and steadily, and steer"),
        ("your front wheels slide straight on in a turn", "Ease off the gas and let the tires grip again")]


def skid(R, lv):
    s, a = R.choice(SKID)
    w = near(R, [x[1] for x in SKID if x[1] != a] + ["Brake hard and hold the wheel still", "Speed up to regain control"], a)
    return item("On a slippery road, %s. What should you do?" % s, a, w, "Stay calm, ease off the gas and steer where you want to go. Avoid hard braking unless you have ABS.")


# ================================================================ sharing the road, collisions and safety
SHARE_QA = [
    ("How should you pass a motorcycle?", "As you would a car, giving it a full lane", ["By sharing its lane", "Very closely, as it is narrow", "Only on the right"],
     "Motorcycles are entitled to the whole lane."),
    ("Why should you look twice for motorcycles?", "They are small and easy to miss, and their speed is hard to judge", ["They are always slow", "They have no lights", "They must stop at every corner"],
     "Many crashes happen when drivers turn left in front of a motorcycle."),
    ("What should you do if a ball rolls onto the road ahead?", "Slow down and expect a child to follow it", ["Swerve around it at speed", "Sound your horn and keep going", "Speed up"],
     "Children may run out without looking."),
    ("What should you do first at a collision with injuries?", "Stop, turn on hazard lights, call 911 and help if you can do so safely",
     ["Drive away and report it later", "Move the injured people at once", "Argue about who was at fault"], "Do not move injured people unless they are in danger, for example from fire."),
    ("What information should you exchange after a collision?", "Names, addresses, licence and insurance details, and plate numbers",
     ["Only phone numbers", "Only the colour of the cars", "Nothing; leave quickly"], "Also note witnesses, the time and the place."),
    ("Who is responsible for making sure passengers under 16 wear seat belts?", "The driver", ["The passengers' parents only", "The passengers themselves", "No one"],
     "Drivers can be fined if a passenger under 16 is not buckled up."),
    ("Where is the safest place for children under 13 to ride?", "In the back seat", ["In the front seat", "In the cargo area", "On an adult's lap"],
     "Air bags in the front seat can hurt children."),
    ("A pedestrian is waiting at a crosswalk with a white cane. What should you do?", "Stop and let the person cross", ["Sound your horn to tell them to cross", "Drive past slowly", "Wave them across from a distance"],
     "Always yield to people who are blind or partially sighted."),
    ("What does the ‘dooring’ danger mean for cyclists?", "A cyclist can be hit by a car door opened in their path", ["Cyclists opening doors of shops", "Doors on buses", "Garage doors"],
     "Check for cyclists before opening your door."),
    ("How should you drive near a horse and rider?", "Slow down, give them plenty of room and do not sound your horn", ["Sound your horn to warn them", "Pass quickly and closely", "Flash your high beams"],
     "Horses can be frightened by noise and may move suddenly."),
    ("What should you do if your car's accelerator sticks?", "Shift to neutral, brake, steer to a safe place and turn off the engine when stopped",
     ["Turn off the engine at once while moving fast", "Pump the accelerator", "Open the door"], "Turning off the engine while moving may lock the steering."),
    ("What should you do if a tire blows out?", "Hold the wheel firmly, ease off the gas and slow down gradually", ["Brake hard at once", "Speed up", "Turn sharply to the shoulder"],
     "Keep control; brake gently only when the car is under control."),
]
SHARE_QA_ON = [
    ("When must you report a collision to the police in Ontario?", "When anyone is injured, or the total damage is more than $2,000",
     ["Only if someone is killed", "Only if damage is more than $10,000", "Never"], "Report it at once, or to a collision reporting centre when told to."),
    ("Until when must an Ontario child use a booster seat, unless they reach a limit first?", "Until 8 years old, 36 kg or 145 cm tall",
     ["Until 5 years old", "Until 12 years old", "Until 10 kg"], "A booster raises the child so the adult seat belt fits properly."),
    ("How should an infant under 9 kg ride in Ontario?", "In a rear-facing car seat", ["In a forward-facing seat", "On an adult's lap", "In a booster seat"],
     "Rear-facing seats protect a baby's head, neck and back."),
]
SHARE_QA_BC = [
    ("Until when must a B.C. child use a booster seat?", "Until 9 years old or 145 cm tall", ["Until 5 years old", "Until 12 years old", "Until 20 kg"],
     "A booster raises the child so the adult seat belt fits properly."),
    ("How must a baby ride in B.C.?", "Rear-facing until at least 1 year old and 9 kg", ["Forward-facing from birth", "On an adult's lap", "In a booster seat"],
     "Rear-facing seats protect a baby's head, neck and back."),
    ("After a crash in B.C., whom do you report the claim to?", "ICBC", ["The city hall", "The car dealer", "No one"],
     "Call police if anyone is hurt, and report the crash to ICBC as soon as you can."),
]
SHARE_TF = [
    "a motorcycle is entitled to [a full lane|half a lane|the shoulder|no lane]",
    "many motorcycle crashes happen when drivers [turn left in front of them|follow too far behind|use low beams|signal early]",
    "when a ball rolls onto the road you should expect [a child to follow it|nothing|a dog only|traffic to speed up]",
    "after a collision with injuries you should call [911|your friend first|the car dealer|no one]",
    "you should not move injured people unless they are in [danger, such as from fire|the car|a hurry|pain]",
    "after a collision you exchange names, addresses, licence and [insurance details|phone passwords|bank cards|home keys]",
    "the driver is responsible for seat belts for passengers under [16|12|18|21]",
    "children under 13 are safest in the [back seat|front seat|cargo area|driver's lap]",
    "before opening a car door on the street, you should check for [cyclists|parked trucks far away|street lights|signs]",
    "near a horse and rider you should not [sound your horn|slow down|give room|be patient]",
    "if your accelerator sticks you should shift to [neutral|park|reverse|a higher gear]",
    "if a tire blows out you should [hold the wheel firmly and slow down gradually|brake hard at once|speed up|turn sharply]",
    "pedestrians who are blind or partially sighted may use [a white cane or a guide dog|a red flag|a whistle|a helmet]",
    "seat belts must be worn [by the driver and every passenger|only on highways|only by the driver|only by children]",
    "air bags work best when you also [wear a seat belt|sit close to the wheel|recline the seat|hold the wheel at the top]",
]
SHARE_TF_ON = ["in Ontario you must report a collision to police when the total damage is more than [$2,000|$200|$20,000|$500]",
               "an Ontario child must use a booster seat until 8 years old, 36 kg or [145 cm tall|100 cm tall|180 cm tall|120 cm tall]",
               "in Ontario a baby under [9 kg|20 kg|3 kg|30 kg] must ride in a rear-facing seat"]
SHARE_TF_BC = ["a B.C. child must use a booster seat until 9 years old or [145 cm tall|100 cm tall|180 cm tall|120 cm tall]",
               "in B.C. a baby must ride rear-facing until at least 1 year old and [9 kg|20 kg|3 kg|30 kg]",
               "after a crash in B.C. you report the claim to [ICBC|the city|the dealer|the school board]"]


def seat(P):
    def f(R, lv):
        age = R.choice([0.5, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        if age < 1:
            kg, cm = R.choice([5, 6, 7, 8]), 65
        elif age <= 2:
            kg, cm = R.choice([9, 10, 11, 12, 13]), R.choice([80, 85, 90])
        elif age <= 4:
            kg, cm = R.choice([14, 15, 16, 17, 19, 20]), R.choice([95, 100, 105])
        else:
            kg, cm = R.choice([20, 22, 24, 26, 28, 30, 33]), R.choice([110, 115, 120, 125, 130, 135, 140, 146, 150])
        if P["id"] == "on":
            if kg < 9:
                a = "A rear-facing car seat"
            elif kg < 18:
                a = "A forward-facing car seat with a harness"
            elif age < 8 and kg < 36 and cm < 145:
                a = "A booster seat"
            else:
                a = "The adult seat belt"
            rule = "Ontario: rear-facing under 9 kg, forward-facing with a harness from 9 to 18 kg, then a booster until 8 years, 36 kg or 145 cm."
        else:
            if age < 1 or kg < 9:
                a = "A rear-facing car seat"
            elif kg < 18:
                a = "A forward-facing car seat with a harness"
            elif age < 9 and cm < 145:
                a = "A booster seat"
            else:
                a = "The adult seat belt"
            rule = "B.C.: rear-facing until at least 1 year and 9 kg, forward-facing with a harness to at least 18 kg, then a booster until 9 years or 145 cm."
        w = [x for x in ["A rear-facing car seat", "A forward-facing car seat with a harness", "A booster seat", "The adult seat belt"] if x != a]
        ag = "%d months" % int(age * 12) if age < 1 else "%d year%s" % (age, "" if age == 1 else "s")
        return item("In %s, a child is %s old, weighs %d kg and is %d cm tall. What is the minimum the child must use in the back seat?" % (P["prov"], ag, kg, cm), a, w,
                    rule + " Keep children in each stage as long as the seat's limits allow.")
    return f


def crash(P):
    def f(R, lv):
        dmg = R.choice([300, 800, 1500, 1900, 2100, 2500, 4000, 9000])
        hurt = R.random() < 0.3
        if P["id"] == "on":
            must = hurt or dmg > 2000
            a, w = yn(R, must, "Yes, report it to the police", "No, but exchange information", ["Only if the other driver insists", "Only if it happened at night"])
            return item("In Ontario two cars collide. %s The total damage is about $%s. Must you report it to the police?" % (
                "One passenger has a sore neck." if hurt else "No one is hurt.", "{:,}".format(dmg)), a, w,
                "In Ontario, report a collision to the police if anyone is injured or the total damage is more than $2,000.")
        a = "Call police, and report the crash to ICBC" if hurt else "Exchange information, and report the crash to ICBC"
        w = [x for x in ["Call police, and report the crash to ICBC", "Exchange information, and report the crash to ICBC", "Drive away if the damage is small",
                         "Wait for the other driver to call you next week"] if x != a]
        return item("In B.C. two cars collide. %s The damage is about $%s. What should you do?" % (
            "One passenger has a sore neck." if hurt else "No one is hurt.", "{:,}".format(dmg)), a, w[:3],
            "Call police if anyone is hurt. Exchange information with the other driver, and report the crash to ICBC.")
    return f


ROAD_USERS = [("a cyclist ahead on a narrow road", "Wait behind until you can pass with enough space"),
              ("a motorcycle in your lane ahead", "Keep a full following distance and give it the whole lane"),
              ("a child chasing a ball near parked cars", "Slow down and be ready to stop"),
              ("a pedestrian with a white cane at the corner", "Stop and let the person cross"),
              ("a horse and rider on the shoulder", "Slow down, give plenty of room and do not sound your horn"),
              ("a large truck signalling a right turn and swinging left", "Stay back and do not pass on the right"),
              ("a person in a wheelchair crossing slowly", "Wait until the person has finished crossing"),
              ("a farm tractor with a slow-moving vehicle sign", "Slow down early and pass only when it is safe and legal")]


def users(R, lv):
    s, a = R.choice(ROAD_USERS)
    w = near(R, [x[1] for x in ROAD_USERS if x[1] != a] + ["Sound your horn and drive past", "Speed up to get past quickly"], a)
    return item("You see %s. What should you do?" % s, a, w, "Give vulnerable road users time and space. %s." % a)


def units(cc):
    p = P[cc]
    U = lambda *a, **k: drv.U(cc, *a, **k)
    test = p["test"]
    on = p["id"] == "on"
    return [
        U("graduated-licensing-and-demerit-points" if on else "graduated-licensing-and-penalty-points", 1,
          "Graduated Licensing, G1 and G2 Rules and Demerit Points" if on else "Graduated Licensing, L and N Rules and Penalty Points",
          "Licensing and Demerit Points" if on else "Licensing and Penalty Points",
          ("G1 practice test on Ontario graduated licensing: the G1 and G2 conditions, the accompanying driver, zero blood alcohol, demerit points and suspensions."
           if on else "ICBC practice test on B.C. graduated licensing: learner (L) and novice (N) rules, supervisors, passengers, zero alcohol, devices and penalty points."),
          "G1, then G2, then a full G licence" if on else "Learner (L), then novice (N), then Class 5",
          ("G1 and G2 conditions, the accompanying driver, night and highway limits, zero blood alcohol, the G1 test and demerit points."
           if on else "Learner and novice conditions, supervisors, passengers, night limits, L and N signs, zero alcohol, devices and penalty points."),
          "Graduated licensing, licence conditions and driver records",
          (["<b>G1</b>: an accompanying driver with <b>four years' experience</b>, zero alcohol, no driving <b>midnight–5 a.m.</b>, no 400-series highways.",
            "<b>G2</b>: zero alcohol; drivers 19 and under have passenger limits from midnight to 5 a.m.",
            "Demerit points stay for <b>two years</b>. Novice: letter at 2, interview at 6, <b>60-day suspension at 9</b>. Full: letter at 6, interview at 9, 30-day suspension at 15."]
           if on else
           ["<b>Learner (L)</b>: a supervisor <b>25 or older</b> beside you, at most <b>two passengers</b> including the supervisor, no driving <b>midnight–5 a.m.</b>, L sign.",
            "<b>Novice (N)</b>: <b>one passenger</b> unless a supervisor or immediate family, N sign, at least <b>24 months</b>.",
            "L and N drivers: <b>zero alcohol</b> and <b>no electronic devices</b>, even hands-free."]),
          ([("You have a G1 licence. Your 20-year-old cousin has had a full G licence for two years. May she be your accompanying driver?",
             ["She needs four years of experience"], "No")] if on else
           [("You are a learner. Your 24-year-old brother has a full licence. May he supervise you?", ["The supervisor must be 25 or older"], "No")]),
          (["Thinking any adult can be the accompanying driver.", "Driving after one drink as a novice.", "Forgetting the midnight to 5 a.m. limit."] if on else
           ["Using a hands-free phone as an L or N driver.", "Carrying too many passengers.", "Driving without the L or N sign."]),
          ([("How do I get a G1 licence?", "You must be at least 16, pass a vision test and the G1 knowledge test of 40 questions."),
            ("Do demerit points go away?", "Yes. They stay on your record for two years from the date of the offence.")] if on else
           [("How do I get a learner's licence in B.C.?", "You must be at least 16, pass a vision screening and the knowledge test (50 questions, 40 correct)."),
            ("How long does it take to get a full licence in B.C.?", "At least 12 months as a learner and at least 24 months as a novice, then the Class 5 road test.")]),
          dict(qa=rows(cc, ("both", LIC_QA), ("on", LIC_QA_ON), ("bc", LIC_QA_BC)), tf=rows(cc, ("both", LIC_TF), ("on", LIC_TF_ON), ("bc", LIC_TF_BC)),
               topic="graduated licensing"),
          ([(20, gls_on), (50, g1_scene), (24, points_on), (40, tickets), (40, timeline(p))] if on else [(20, gls_bc), (70, l_scene), (50, n_scene), (40, timeline(p))])),
        U("impaired-and-distracted-driving", 2, "Impaired, Distracted and Drowsy Driving", "Impaired and Distracted Driving",
          "%s practice on alcohol and drug limits, warn-range penalties, cannabis, medicine, phones and hand-held devices, and fatigue." % test,
          "Novice drivers: zero alcohol", "The 0.08 Criminal Code limit, the warn range, zero alcohol for new drivers, cannabis, medicine, hand-held devices and fatigue.",
          "Impaired driving, distracted driving and fatigue",
          fmt(cc, ["0.08 (80 mg in 100 mL of blood) or more is a <b>criminal offence</b>; 0.05 to 0.08 is the <b>warn range</b> with roadside penalties.",
                   "{stage1} and {stage2} drivers must have <b>zero alcohol</b>. Only <b>time</b> lowers your blood alcohol level.",
                   "Holding a phone while driving is illegal, <b>even at a red light</b>. Pull off the road to rest when tired."]),
          [("A fully licensed driver has a blood alcohol level of 0.06. Is this a criminal offence?", ["0.06 is below 0.08", "But it is in the warn range"],
            "No, but it brings an immediate roadside penalty")],
          ["Thinking coffee sobers you up.", "Using a phone at a red light.", "Driving after using cannabis because you feel fine."],
          fmt(cc, [("Is it legal to use a GPS while driving?", "Fully licensed drivers may use a device that is mounted, with one touch. Set your route before you start."),
                   ("What is the warn range?", "A blood alcohol level from 0.05 to 0.08. It brings immediate roadside penalties, which grow for repeat results.")]),
          dict(qa=rows(cc, ("both", IMP_QA), ("on", IMP_QA_ON), ("bc", IMP_QA_BC)), tf=rows(cc, ("both", IMP_TF), ("on", IMP_TF_ON), ("bc", IMP_TF_BC)),
               topic="impaired and distracted driving"),
          [(40, bac(p)), (16, phone(p)), (40, phone2(p)), (30, thc(p)), (12, warn(p)), (20, breaks)]),
        U("winter-night-and-bad-weather", 3, "Winter, Night and Bad-Weather Driving", "Winter and Night Driving",
          "%s practice on headlights and high beams, black ice, skids, ABS braking, fog, hydroplaning, snowplows, winter tires and winter survival kits." % test,
          "Steer where you want to go in a skid", fmt(cc, "When headlights are required, dimming high beams, black ice, skids and ABS, fog, hydroplaning, snowplows, winter tires and survival kits."),
          "Driving at night and in poor weather and road conditions",
          fmt(cc, ["Headlights are required <b>{lights_on}</b>, and whenever you cannot see clearly <b>150 m</b> ahead.",
                   "In a skid, <b>ease off the gas and steer where you want to go</b>. With ABS, keep firm, steady pressure on the brake.",
                   "Black ice looks like wet pavement and forms first on <b>bridges and overpasses</b>. Never pass a working snowplow."]),
          [("Your rear wheels skid to the left on ice. Which way do you steer?", ["Steer where you want the front to go"], "Gently to the left")],
          ["Braking hard in a skid.", "Using high beams in fog.", "Clearing only a small hole in a frosty windshield."],
          fmt(cc, [("When must I turn on my headlights in {prov}?", "They are required {lights_on}, and any time you cannot see clearly 150 m ahead."),
                   ("Do I need winter tires?", "In Ontario they are not required but are strongly recommended." if on else
                    "On most B.C. highways with posted signs, winter tires or chains are required from October 1 to March 31.")]),
          dict(qa=rows(cc, ("both", WX_QA), ("on", WX_QA_ON), ("bc", WX_QA_BC)), tf=rows(cc, ("both", WX_TF), ("on", WX_TF_ON), ("bc", WX_TF_BC)),
               topic="winter and night driving"),
          [(30, lights_time(p)), (24, dim(p)), (16, skid), (24, visibility), (20, tires_bc(p)), (30, ice), (30, sunrise(p))]),
        U("sharing-the-road-and-emergencies", 4, "Sharing the Road, Collisions and Child Car Seats", "Sharing the Road and Emergencies",
          "%s practice on cyclists, motorcycles, pedestrians and horses, collisions and reporting, seat belts, child car seats and vehicle emergencies." % test,
          "Driver is responsible for passengers under 16", "Cyclists, motorcycles, pedestrians, horses, what to do after a collision, seat belts, child car seats and vehicle emergencies.",
          "Sharing the road, collisions, occupant safety and emergencies",
          fmt(cc, ["Give motorcycles a <b>full lane</b> and cyclists {cyclist} of space when passing. Check for cyclists before opening your door.",
                   "At a crash: stop, hazard lights, <b>call 911</b> if anyone is hurt, and do not move injured people unless they are in danger.",
                   "Children under 13 ride in the <b>back seat</b>; the driver is responsible for seat belts for passengers <b>under 16</b>."]),
          ([("A 6-year-old weighs 22 kg and is 118 cm tall. What must the child use in Ontario?", ["Under 8 years, 36 kg and 145 cm"], "A booster seat")] if on else
           [("An 8-year-old is 130 cm tall. What must the child use in B.C.?", ["Under 9 years and under 145 cm"], "A booster seat")]),
          ["Passing a motorcycle in the same lane.", "Moving an injured person who is not in danger.", "Moving a child out of a booster seat too early."],
          fmt(cc, [("When does my child stop using a booster seat?", "In Ontario at 8 years old, 36 kg or 145 cm, whichever comes first." if on else
                    "In B.C. at 9 years old or when the child is 145 cm tall."),
                   ("What should I do after a minor crash?", "Move to a safe place if you can, exchange information with the other driver, and report it as the law requires.")]),
          dict(qa=rows(cc, ("both", SHARE_QA), ("on", SHARE_QA_ON), ("bc", SHARE_QA_BC)), tf=rows(cc, ("both", SHARE_TF), ("on", SHARE_TF_ON), ("bc", SHARE_TF_BC)),
               topic="sharing the road and emergencies"),
          [(30, seat(p)), (24, crash(p)), (16, users)]),
    ]


# ================================================================ more facts and scenes
LIC_TF += [
    "you must be at least [16|14|18|21] years old to apply for a learner's licence",
    "before the knowledge test you must also pass a [vision test|road test|written essay|medical exam by a surgeon]",
    "a licence can be suspended for not paying [court-ordered fines|parking at home|a library fine|a gym fee]",
    "if your licence is suspended you must [not drive at all|drive only in daylight|drive only to work|drive only with a friend]",
    "driving while your licence is suspended can lead to [your vehicle being impounded|a small warning|nothing|a free course]",
    "you should keep your licence [with you whenever you drive|at home in a drawer|in the glove box of another car|with your parents]",
    "a vehicle must have valid [insurance and registration|tinted windows|winter tires all year|a sunroof]",
    "if you move to a new address you must [tell the licensing office within the time set by law|wait until your licence expires|tell no one|tell only your friends]",
    "insurance protects you if you [cause injury or damage in a collision|get a parking ticket|lose your keys|run out of fuel]",
    "a new driver's crash risk is highest in the [first months of driving alone|first years of retirement|tenth year of driving|years after age 60]",
    "graduated licensing places limits on new drivers such as [zero alcohol|higher speed limits|no seat belts|free parking]",
    "you can be asked to show proof of insurance by [a police officer|any passenger|a parking attendant only|a store clerk]",
]
LIC_TF_ON += [
    "a G2 driver aged 19 or under may carry only [one passenger aged 19 or under|three passengers aged 19 or under|no passengers|any number of passengers] between midnight and 5 a.m. in the first six months",
    "after six months, a G2 driver aged 19 or under may carry up to [three|one|six|ten] passengers aged 19 or under between midnight and 5 a.m.",
    "the G2 passenger limits do not apply when the passengers are [immediate family|friends from school|teammates|classmates]",
    "a G1 driver may carry no more passengers than there are [working seat belts|doors|windows|mirrors]",
    "an approved beginner driver education course can shorten the G1 stage to [8 months|1 month|2 years|3 weeks]",
    "Ontario demerit points are counted from the date of the [offence|licence test|birth|insurance renewal]",
    "a fully licensed driver gets a warning letter at [6|2|15|20] demerit points",
    "speeding 50 km/h or more over the limit in Ontario brings [6|1|2|10] demerit points",
    "failing to stop for a stopped school bus in Ontario brings [6|1|2|3] demerit points",
    "failing to remain at the scene of a collision in Ontario brings [7|1|2|3] demerit points",
    "a G1 driver may not use high-speed expressways such as [the QEW and the Don Valley Parkway|any street in Ottawa|any road with lights|county roads]",
    "a fully licensed driver may be called to an interview at [9|3|15|20] demerit points",
]
LIC_TF_BC += [
    "learners may not use [any electronic device, even hands-free|their mirrors|their wipers|their seat belts]",
    "learners need a supervisor who holds a valid [Class 1 to 5 licence|learner's licence|novice licence|motorcycle licence only]",
    "a novice driver may carry more than one passenger when a supervisor [25 or older|19 or older|16 or older|of any age] is present",
    "the N sign must be displayed on the [back of the vehicle|front bumper only|roof|driver's door]",
    "to move from N to a full licence you must drive at least [24 months|6 months|12 months|5 years] without a driving prohibition",
    "Driver Penalty Point premiums are paid to [ICBC|the city|the school board|the RCMP]",
    "the learner's supervisor must sit [in the front passenger seat|in the back seat|in another car|anywhere]",
    "you can take the ICBC knowledge test from the age of [16|14|18|21]",
    "the Class 7 road test is taken at the end of the [learner stage|novice stage|full licence stage|motorcycle stage]",
]

ON_TIMES = [("at 1:30 a.m.", True), ("at 4:30 a.m.", True), ("at 11:30 p.m.", False), ("at 7 a.m.", False), ("at 3 p.m.", False), ("at 9 p.m.", False)]
ON_COMP = [("with no one else in the car", "alone"), ("with a fully licensed parent who has driven for 25 years", "ok"),
           ("with a friend who got a full G licence two years ago", "short"), ("with a licensed driving instructor", "inst")]
ON_ROAD = [("on a city street", False), ("on Highway 401", True), ("on the QEW", True), ("on a county road", False)]


def g1_scene(R, lv):
    t, night = R.choice(ON_TIMES)
    c, ck = R.choice(ON_COMP)
    r, hwy = R.choice(ON_ROAD)
    drink = R.random() < 0.15
    bad = []
    if ck == "alone":
        bad.append("A G1 driver must always have a qualified accompanying driver beside them.")
    if ck == "short":
        bad.append("The accompanying driver needs at least four years of driving experience.")
    if night:
        bad.append("G1 drivers may not drive between midnight and 5 a.m.")
    if hwy and ck != "inst":
        bad.append("G1 drivers may use 400-series highways and high-speed expressways only with a driving instructor.")
    if drink:
        bad.append("G1 drivers must have zero blood alcohol.")
    if len(bad) > 1:
        return None
    a = "Yes, this is allowed" if not bad else "No, this breaks a G1 condition"
    w = [x for x in ["Yes, this is allowed", "No, this breaks a G1 condition", "Only if you drive below 50 km/h", "Only with your hazard lights on"] if x != a]
    why = bad[0] if bad else "Every G1 condition is met: a qualified accompanying driver, allowed hours, allowed roads and zero alcohol."
    return item("You have an Ontario G1 licence. May you drive %s %s %s%s?" % (t, r, c, " after one beer" if drink else ""), a, w, why)


BC_SUP = [("with no supervisor", "none"), ("with your 22-year-old fully licensed sister beside you", "young"),
          ("with your 45-year-old fully licensed father beside you", "ok"), ("with your 30-year-old uncle, who holds an N licence, beside you", "nlic")]
BC_PAS = [("and no other passengers", 0), ("and one friend in the back", 1), ("and two friends in the back", 2), ("and three friends in the back", 3)]
BC_T = [("at 1 a.m.", True), ("at 4 a.m.", True), ("at 11 p.m.", False), ("at 7 a.m.", False), ("at 2 p.m.", False)]


def l_scene(R, lv):
    t, night = R.choice(BC_T)
    s, sk = R.choice(BC_SUP)
    p_, n_ = R.choice(BC_PAS)
    sign = R.random() < 0.85
    bad = []
    if sk == "none":
        bad.append("A learner must always have a qualified supervisor beside them.")
    if sk == "young":
        bad.append("The supervisor must be 25 or older.")
    if sk == "nlic":
        bad.append("The supervisor must hold a full Class 1 to 5 licence.")
    if night:
        bad.append("Learners may not drive between midnight and 5 a.m.")
    if n_ + (0 if sk == "none" else 1) > 2:
        bad.append("A learner may carry only two passengers, including the supervisor.")
    if not sign:
        bad.append("A learner must display the L sign.")
    if len(bad) > 1:
        return None
    a = "Yes, this is allowed" if not bad else "No, this breaks a learner condition"
    w = [x for x in ["Yes, this is allowed", "No, this breaks a learner condition", "Only if you drive below 50 km/h", "Only with your hazard lights on"] if x != a]
    why = bad[0] if bad else "Every learner condition is met: a qualified supervisor, allowed hours, two passengers at most and the L sign."
    return item("You have a B.C. learner (L) licence. May you drive %s %s %s%s?" % (t, s, p_, "" if sign else ", without your L sign"), a, w, why)


OFF = [("driving 20 km/h over the limit", 3), ("driving 35 km/h over the limit", 4), ("driving 55 km/h over the limit", 6),
       ("failing to stop for a school bus with red lights flashing", 6), ("careless driving", 6), ("running a red light", 3),
       ("following too closely", 4), ("failing to yield the right-of-way", 3), ("not wearing a seat belt", 2), ("going the wrong way on a one-way street", 3)]


def tickets(R, lv):
    (o1, p1), (o2, p2) = R.sample(OFF, 2)
    tot = p1 + p2
    nov = R.random() < 0.5
    if nov:
        a = "A 60-day licence suspension" if tot >= 9 else "A possible interview" if tot >= 6 else "A warning letter"
        why = "Novice drivers: warning letter at 2 points, possible interview at 6, 60-day suspension at 9."
    else:
        a = "A possible interview" if tot >= 9 else "A warning letter" if tot >= 6 else "No action yet"
        why = "Fully licensed drivers: warning letter at 6 points, possible interview at 9, 30-day suspension at 15."
    opts = ["A warning letter", "A possible interview", "A 60-day licence suspension", "A 30-day licence suspension", "No action yet"]
    w = [x for x in opts if x != a]
    R.shuffle(w)
    return item("An Ontario %s driver is convicted of %s (%d points) and %s (%d points). What is most likely to happen?" % (
        "novice (G2)" if nov else "fully licensed", o1, p1, o2, p2), a, w[:3], "%d + %d = %d points. %s" % (p1, p2, tot, why))


IMP_TF += [
    "a cold shower or coffee [does not lower your blood alcohol level|sobers you up quickly|lowers your blood alcohol level by half|cures fatigue]",
    "mixing alcohol and cannabis makes impairment [worse|better|disappear|no different]",
    "police may demand a breath sample from [any driver they lawfully stop|only drivers who crashed|only new drivers|only drivers at night]",
    "a driver who has been drinking may feel fine but still have [slower reactions|faster reactions|better judgment|sharper vision]",
    "a phone call, even hands-free, [takes your attention off driving|makes you a better driver|has no effect|is safer than talking to a passenger]",
    "one way to avoid using your phone while driving is to [switch it to do-not-disturb mode|keep it in your hand|put it on your lap|turn up the ringer]",
    "you should stop for a break on a long trip about every [two hours|ten hours|ten minutes|five hours]",
    "microsleeps are short moments of sleep that can happen when you are [very tired|well rested|parked|walking]",
    "drowsy driving is most likely [late at night and in the mid-afternoon|right after a good sleep|only in summer|only on short trips]",
    "texting while driving takes your eyes, hands and [mind|music|ears|seat belt] off driving",
    "if a passenger is distracting you, you should [ask them to stop or pull over safely|turn around to talk|close your eyes|speed up]",
    "a driver who has used cannabis should [not drive until the effects are fully gone|drive slowly|drive only on back roads|drive with the windows open]",
    "drivers with a blood THC level of 2 nanograms or more per millilitre can be charged with [a Criminal Code offence|a parking offence|nothing|a seat belt offence]",
    "an ignition interlock device stops a car from starting if it detects [alcohol on the driver's breath|low fuel|cold weather|a flat tire]",
]
IMP_TF_ON += ["in Ontario, young and novice drivers must not have any [alcohol or cannabis|water|coffee|medicine prescribed for allergies] in their system"]
IMP_TF_BC += ["in B.C., a driver who refuses to give a breath sample gets [a 90-day prohibition|a warning|a 3-day prohibition|no penalty]"]

ACTS2 = ["holding a phone to read a text", "tapping once on a phone mounted to the dash to answer a call", "talking hands-free through the car's speakers",
         "typing an address into a GPS held in your hand", "holding a phone to take a photo", "scrolling a music list on a phone held in your hand",
         "calling 911 to report a crash, with no safe place to pull over", "holding a phone to check a map", "watching a video on a phone held in your hand"]
STATES = ["driving on a highway", "stopped at a red light", "stopped in slow traffic", "parked in a lot, out of traffic", "driving on a city street",
          "waiting at a stop sign", "pulled over and parked on the shoulder, out of traffic"]


def phone2(P):
    def f(R, lv):
        act = R.choice(ACTS2)
        st = R.choice(STATES)
        new = R.random() < 0.45
        who = ("a G2 driver" if P["id"] == "on" else "an N driver") if new else "a fully licensed driver"
        if "parked" in st:
            ok, why = True, "The device rules apply while you are driving, including when stopped in traffic, but not when parked out of traffic."
        elif "911" in act:
            ok, why = True, "You may call 911 in an emergency if it is not safe to pull over."
        elif any(x in act for x in ("holding", "held", "typing", "scrolling")):
            ok, why = False, "Holding or using a hand-held device is illegal while driving, even when stopped at a light or in traffic."
        elif new and P["id"] == "bc":
            ok, why = False, "In B.C., L and N drivers may not use any electronic device, even hands-free or mounted."
        else:
            ok, why = True, "Hands-free use, with one touch on a mounted device, is allowed, but it still distracts you."
        a, w = yn(R, ok, "Yes, it is allowed", "No, it is illegal", ["Only on weekends", "Only below 30 km/h"])
        return item("In %s, %s is %s while %s. Is this allowed?" % (P["prov"], who, act, st), a, w, why)
    return f


def thc(P):
    def f(R, lv):
        v = R.choice([0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7, 8, 10])
        new = R.random() < 0.45
        who = ("a G2 driver" if P["id"] == "on" else "an N driver") if new else "a fully licensed 40-year-old driver"
        if v >= 5:
            a = "A Criminal Code offence (5 ng or more)"
        elif v >= 2:
            a = "A Criminal Code offence (2 to 5 ng)"
        elif new and v > 0:
            a = "Breaks the zero-tolerance rule for this driver"
        else:
            a = "Below the Criminal Code drug limits"
        opts = ["A Criminal Code offence (5 ng or more)", "A Criminal Code offence (2 to 5 ng)", "Breaks the zero-tolerance rule for this driver", "Below the Criminal Code drug limits"]
        w = [x for x in opts if x != a]
        vs = ("%g" % v)
        return item("In %s, %s has %s nanograms of THC per millilitre of blood. Which is true?" % (P["prov"], who, vs), a, w,
                    "THC limits: 2 to 5 ng/mL is a lower Criminal Code offence, 5 ng/mL or more a more serious one. %s Never drive after using cannabis." %
                    ("Young and novice drivers in Ontario must have none at all." if P["id"] == "on" else "Learner and novice drivers in B.C. must have none at all."))
    return f


WX_TF += [
    "in winter, leave [more|less|the same|no] following distance",
    "when the temperature is near freezing, watch for ice on [bridges, overpasses and shaded spots|sunny hills only|tunnels only|parking lots only]",
    "if you start to skid, do not [brake hard|look where you want to go|ease off the gas|stay calm]",
    "in a whiteout you should [slow down, turn on your low beams and pull off safely if you must stop|speed up to get through|stop in your lane|use high beams]",
    "snow on your roof can [fly off and blind drivers behind you|keep your car warm|make your car faster|reduce glare]",
    "wet leaves on the road can be [as slippery as ice|dry and safe|good for braking|only a problem in spring]",
    "headlights must also be used when it is [hard to see 150 m ahead|sunny|noon|the road is dry]",
    "when you come out of a dark tunnel into bright sun, you should [slow down until your eyes adjust|speed up|close your eyes|turn off your lights]",
    "in heavy rain your tires can lose contact with the road, which is called [hydroplaning|drafting|coasting|overdriving]",
    "on a long downhill grade in winter you should use a [lower gear|higher gear|neutral gear|cruise control]",
    "you should not use cruise control on [wet, icy or snowy roads|dry highways|sunny days|long trips]",
    "if your car goes into deep water, you should [get out quickly through a window or door|wait for it to float|turn on the radio|call your insurer first]",
    "at night, your eyes take time to recover after being [dazzled by bright lights|in the dark|asleep|outdoors]",
    "a dirty windshield makes glare at night [worse|better|disappear|no different]",
]

SIGHT = [("thick fog", "at noon"), ("heavy snow", "at 2 p.m."), ("heavy rain", "at 10 a.m."), ("blowing snow", "at 3 p.m."), ("smoke from a forest fire", "at 1 p.m.")]


def visibility(R, lv):
    w_, t = R.choice(SIGHT)
    d = R.choice([30, 60, 90, 120, 140, 160, 200, 300])
    need = d < 150
    a, w = yn(R, need, "Yes, headlights are required now", "Not by law, but they help others see you", ["Only after sunset", "Only on highways"])
    return item("It is %s and there is %s. You can see clearly only %d m ahead. Must you turn on your headlights?" % (t, w_, d), a, w,
                "Headlights are required whenever you cannot see clearly 150 m ahead, day or night. Use low beams in fog, rain and snow.")


def tires_bc(P):
    def f(R, lv):
        if P["id"] != "bc":
            d = R.choice(["in December", "in February", "in July", "in October"])
            return item("You drive on Ontario highways %s. Does Ontario law require winter tires?" % d, "No, but they are strongly recommended",
                        ["Yes, from October to April", "Yes, all year", "Yes, only in Toronto"],
                        "Ontario does not require winter tires, but they grip much better in cold weather and insurers must offer a discount.")
        m = R.choice(["September 20", "October 5", "November 15", "January 10", "March 20", "April 15", "May 10", "July 1"])
        hw = R.choice(["a mountain highway with a winter tire sign", "a highway with a winter tire sign", "a city street with no sign"])
        inside = m in ("October 5", "November 15", "January 10", "March 20")
        req = inside and "sign" in hw and "no sign" not in hw
        a, w = yn(R, req, "Yes, winter tires or chains are required", "No, not by this rule", ["Only at night", "Only for trucks"])
        return item("On %s you drive on %s in B.C. Are winter tires required?" % (m, hw), a, w,
                    "On most B.C. highways with posted signs, winter tires (or chains) are required from October 1 to March 31; on some routes until April 30.")
    return f


SHARE_TF += [
    "when passing a cyclist you should leave [{cyclist}|any space at all|half a metre|as little space as possible]",
    "you should not sound your horn [near horses|to warn of danger|to avoid a crash|when someone may not see you]",
    "a cyclist riding near the curb may need to move out to avoid [potholes, drains or car doors|traffic lights|stop signs|the centre line]",
    "a pedestrian has the right-of-way in a [crosswalk|parking lot drive aisle at all times|highway lane|tunnel]",
    "older pedestrians and children may need [more time to cross|less time to cross|no time to cross|you to sound your horn]",
    "when a motorcycle signals a turn, wait until it [starts to turn|signals twice|stops|speeds up], since signals may not turn off",
    "if your brakes fail you should pump the brake pedal, use the [parking brake gently|horn|high beams|reverse gear]",
    "if your engine stalls while moving, your [steering and brakes become harder to use|car stops at once|horn stops working|lights turn off]",
    "if your hood flies up while driving, you should [look through the gap or out the side window and pull over|brake hard at once|speed up|close your eyes]",
    "after a collision, if no one is hurt and the cars can be moved, you should [move them out of traffic if it is safe|leave them where they are blocking traffic|drive away|argue about fault]",
    "a booster seat helps the adult seat belt [fit properly across the shoulder and hips|look nicer|stay loose|stay behind the child]",
    "a child in a rear-facing seat must never be placed in front of [an active air bag|a window|a cup holder|a door]",
]


def units_extra():
    return None


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def timeline(P):
    def f(R, lv):
        m = R.randrange(12)
        d = R.choice([1, 5, 10, 15, 20, 25])
        y = R.choice([2025, 2026, 2027])
        if P["id"] == "on":
            k = R.choice(["g1", "g1c", "g2"])
            add = {"g1": 12, "g1c": 8, "g2": 12}[k]
            what = {"g1": "You got your G1 licence on %s %d, %d, and did not take a driver education course. When is the earliest you may take the G2 road test?",
                    "g1c": "You got your G1 licence on %s %d, %d, and completed an approved driver education course. When is the earliest you may take the G2 road test?",
                    "g2": "You got your G2 licence on %s %d, %d. When is the earliest you may take the full G road test?"}[k]
            why = "G1 lasts at least 12 months (8 with an approved course); G2 lasts at least 12 months."
            alts = [x for x in (12, 8, 24, 6, 18) if x != add]
        else:
            k = R.choice(["l", "n"])
            add = {"l": 12, "n": 24}[k]
            what = {"l": "You got your learner (L) licence on %s %d, %d. When is the earliest you may take the Class 7 road test?",
                    "n": "You got your novice (N) licence on %s %d, %d and have had no driving prohibitions. When is the earliest you may take the Class 5 road test?"}[k]
            why = "The learner stage lasts at least 12 months and the novice stage at least 24 months."
            alts = [x for x in (12, 24, 6, 18, 36) if x != add]

        def plus(n_):
            mm = m + n_
            return "%s %d, %d" % (MONTHS[mm % 12], d, y + mm // 12)
        R.shuffle(alts)
        return item(what % (MONTHS[m], d, y), plus(add), [plus(x) for x in alts[:3]], why)
    return f


NROLE = [("with one friend in the car", 1, False), ("with two friends in the car", 2, False), ("with your parents and your brother in the car", 3, True),
         ("with three friends and a 28-year-old fully licensed supervisor beside you", 4, "sup"), ("with no passengers", 0, False),
         ("with two friends and a 21-year-old fully licensed friend beside you", 3, False)]


def n_scene(R, lv):
    s, n_, fam = R.choice(NROLE)
    sign = R.random() < 0.85
    dev = R.choice(["", "", " while using a hands-free phone", " while following directions on a mounted phone"])
    t = R.choice(["at 2 p.m.", "at 11 p.m.", "at 1 a.m.", "at 6 a.m."])
    bad = []
    if n_ > 1 and not fam:
        bad.append("A novice may carry only one passenger unless a supervisor 25 or older is present or the passengers are immediate family.")
    if not sign:
        bad.append("A novice must display the N sign.")
    if dev:
        bad.append("Novice drivers may not use any electronic device, even hands-free or mounted.")
    if len(bad) > 1:
        return None
    a = "Yes, this is allowed" if not bad else "No, this breaks a novice condition"
    w = [x for x in ["Yes, this is allowed", "No, this breaks a novice condition", "Only if you drive below 50 km/h", "Only with your hazard lights on"] if x != a]
    why = bad[0] if bad else "Every novice condition is met. Novice drivers have no night-time limit."
    return item("You have a B.C. novice (N) licence. May you drive %s %s%s%s?" % (t, s, dev, "" if sign else ", without your N sign"), a, w, why)


def warn(P):
    def f(R, lv):
        n_ = R.choice([1, 2, 3])
        b = R.choice([0.05, 0.06, 0.07])
        a = {1: "3 days", 2: "7 days", 3: "30 days"}[n_]
        w = [x for x in ["3 days", "7 days", "30 days", "90 days"] if x != a]
        nth = {1: "first", 2: "second", 3: "third"}[n_]
        if P["id"] == "on":
            return item("A fully licensed Ontario driver is caught with a blood alcohol level of %.2f for the %s time within five years. How long is the roadside licence suspension?" % (b, nth),
                        a, w, "In the warn range (0.05 to 0.08) the roadside suspension is 3 days the first time, 7 days the second and 30 days the third, with other penalties.")
        return item("A fully licensed B.C. driver gets a warn result (%.2f) for the %s time within five years. How long is the immediate roadside prohibition?" % (b, nth),
                    a, w, "Warn-range prohibitions are 3 days the first time, 7 days the second and 30 days the third. A fail (0.08 or more) brings 90 days.")
    return f


def breaks(R, lv):
    h = R.choice([0.5, 1, 1.5, 2, 2.5, 3, 4])
    tired = R.random() < 0.35
    need = h >= 2 or tired
    a, w = yn(R, need, "Yes, stop for a break now", "No, but plan a break within the next hour or so", ["Only if the radio stops working", "Only after dark"])
    hs_ = ("%g hour%s" % (h, "" if h == 1 else "s")).replace("0.5 hours", "30 minutes")
    return item("You have been driving for %s without a stop%s. Should you take a break?" % (hs_, ", and you keep yawning" if tired else ""), a, w,
                "Take a break about every two hours on long trips, and stop at once if you feel tired: yawning, heavy eyes and drifting are warning signs.")


IMP_TF += [
    "if a friend has been drinking you should [stop them from driving|let them drive slowly|give them coffee and keys|follow them home]",
    "your blood alcohol level can still be high the [next morning|same minute only|week after|moment you stop drinking only]",
    "the same number of drinks can affect people [differently|exactly the same|not at all|only in the evening]",
    "eating food [does not stop you from becoming impaired|prevents impairment completely|lowers your blood alcohol at once|makes alcohol harmless]",
    "if you are taking a new medicine you should ask a [pharmacist or doctor whether you can drive|friend|mechanic|police officer at a roadside]",
    "a hand-held device includes [phones, tablets, GPS units and game devices|only phones|only laptops|only radios]",
    "you should pull over safely before you [read or send a message|check your mirrors|signal|use your wipers]",
    "looking at a phone for two seconds at 50 km/h means you travel about [28 metres without looking|2 metres|200 metres|0 metres]",
]
WX_TF += [
    "on ice, braking distance can be up to about [ten times|half|the same as|twice as short as] the distance on dry pavement",
    "in fog, use your [low beams|high beams|parking lights only|hazard lights while moving]",
    "keeping your gas tank at least half full in winter can help if you get [stuck or stranded|a parking ticket|a flat tire|lost in a city]",
    "before a long winter trip, check the [road and weather reports|tide tables|sunscreen supply|parking rules]",
    "windshield washer fluid for winter should be rated for [freezing temperatures|summer only|warm water|cleaning floors]",
    "your headlights should be [clean and clear of snow|covered with tape|dimmed all day|turned off in snow]",
    "sun glare is worst near [sunrise and sunset|noon|midnight|cloudy days]",
    "you should not drive through [moving or deep water|light rain|a puddle on a dry day|a car wash]",
]


def ice(R, lv):
    d = R.choice([10, 12, 14, 15, 16, 18, 20, 22, 24, 25, 28, 30, 35, 40, 45])
    k = R.choice([2, 3, 4, 10])
    surf = {2: "a wet road", 3: "packed snow", 4: "a slushy road", 10: "glare ice"}[k]
    a = d * k
    w = sorted({x for x in (d + k, d * 2 if k != 2 else d * 4, d * 5, a + d) if x != a})[:3]
    return item("Your car needs about %d m to brake to a stop on dry pavement. If the braking distance on %s is about %d times as long, how far would you need?" % (d, surf, k),
                "About %d m" % a, ["About %d m" % x for x in w], "%d × %d = %d m. Slippery roads need far more room, so slow down and leave a bigger gap." % (d, k, a))


def sunrise(P):
    def f(R, lv):
        sr = R.choice([5 * 60 + 40, 6 * 60 + 10, 6 * 60 + 45, 7 * 60 + 20, 7 * 60 + 35, 7 * 60 + 50, 8 * 60 + 5, 8 * 60 + 15])
        d = R.choice([-50, -45, -35, -25, -20, -15, -5, 10, 20, 25, 35, 40, 50])
        t = sr + d
        need = d <= 30 if P["id"] == "on" else d <= -30

        def hm(m):
            h, mm = divmod(m, 60)
            return "%d:%02d a.m." % (h, mm)
        a = "Yes, the law requires them now" if need else "Not by law, but they help others see you"
        w = [x for x in ["Yes, the law requires them now", "Not by law, but they help others see you", "No, headlights are only for after midnight", "Only if it is raining"] if x != a]
        rule = "until one-half hour after sunrise" if P["id"] == "on" else "until one-half hour before sunrise"
        return item("In %s the sun rises at %s today. It is now %s and the sky is clear. Are you required to have your headlights on?" % (P["prov"], hm(sr), hm(t)), a, w,
                    "In %s headlights are required %s, and whenever you cannot see clearly 150 m ahead." % (P["prov"], rule))
    return f
