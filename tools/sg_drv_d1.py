# -*- coding: utf-8 -*-
"""Singapore Basic Theory Test practice, part 1: road signs, traffic lights and road markings (drv.py sg road-signs)."""
import drv
import sg_drv_signs as S
import sg_drv_q as Q
from sci_common import item
from us_dmv import near

ORDER, WARN, INFO = S.keys("order"), S.keys("warn"), S.keys("info")
ALL = list(S.SIGNS)
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def U(*a, **k):
    return drv.U("sg", *a, **k)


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


GEN = ["", "You are driving a car in Singapore.", "You are driving with a provisional licence and an instructor.", "You are driving a hired car.",
       "You are driving in the city centre.", "You are driving in a housing estate.", "You are driving at night."]

GENT = [x for x in GEN if "night" not in x]


def hm(h, m):
    ap = "am" if h < 12 else "pm"
    hh = h if h <= 12 else h - 12
    return "%d.%02d %s" % (hh, m, ap)


# ================================================================ regulatory signs
ORDER_QA = [
    ("What must you do at a STOP sign?", "Stop completely at the stop line and move off only when it is safe",
     ["Slow down and keep going if the road looks clear", "Stop only when other traffic is coming", "Sound your horn and drive on slowly"],
     "A STOP sign means a complete stop at the white stop line every time, even if the road looks empty."),
    ("What must you do at a GIVE WAY sign?", "Slow down and give way to traffic on the major road, stopping if you need to",
     ["Always stop for at least five seconds, even if the road is clear", "Speed up to join the traffic quickly", "Sound your horn and drive out"],
     "At a GIVE WAY sign you let traffic on the major road go first. You stop only if you need to."),
    ("What shape is a STOP sign?", "An octagon (eight sides)", ["A triangle pointing down", "A circle with a red ring", "A rectangle"],
     "The octagon is used only for STOP, so you can recognise it even from the back."),
    ("What shape is a GIVE WAY sign?", "A triangle pointing downwards", ["An octagon", "A triangle pointing upwards", "A blue circle"],
     "The GIVE WAY sign is an upside-down triangle with a red border."),
    ("What does a sign with a red ring usually tell you?", "What you must not do", ["What you must do", "A hazard ahead", "The way to a place"],
     "Red rings are prohibitory: they show what is not allowed, such as no entry or a speed limit."),
    ("What does a blue circular sign usually tell you?", "What you must do", ["What you must not do", "A hazard ahead", "Where you may park"],
     "Blue circles are mandatory signs, such as ahead only, turn left or keep left."),
    ("In general, what is the speed limit on Singapore roads when no other limit is shown?", "50 km/h", ["60 km/h", "70 km/h", "40 km/h"],
     "Unless a sign shows a different limit, the speed limit on roads in Singapore is 50 km/h."),
    ("What does a red ring around the number 70 mean?", "The maximum speed is 70 km/h", ["The minimum speed is 70 km/h", "The advised speed for a bend is 70 km/h", "The next exit is 70 metres away"],
     "A number in a red ring is the maximum speed in km/h. Drive slower when the conditions need it."),
    ("What does a red circle with a white horizontal bar mean?", "No entry", ["One-way street", "No parking", "Road closed for repairs"],
     "No entry signs face traffic that would be going the wrong way, for example into a one-way street."),
    ("What does a blue circle with a red diagonal line and a red border mean?", "No parking", ["No stopping at any time", "No entry", "End of the speed limit"],
     "The no parking sign has one red diagonal line. A red cross on blue means no stopping."),
    ("What does a blue circle with a red cross and a red border mean?", "No stopping", ["No parking only", "No entry", "Crossroads ahead"],
     "No stopping means you must not stop at all, not even to pick up or drop off a passenger."),
    ("Who may give you directions that override traffic lights and signs?", "A police officer directing traffic", ["Any pedestrian at the corner", "A taxi driver behind you", "A passenger in your car"],
     "Signals from a police officer controlling traffic override signs and traffic lights."),
    ("What does the keep left sign (a blue circle with a white arrow pointing down to the left) mean?", "Pass on the left of the island or obstruction",
     ["Turn left at the next junction", "The left lane is closed ahead", "The road bends to the left"],
     "The keep left sign tells you to pass on the left side of a traffic island or obstruction."),
    ("What does a blue circle with a white bus on it mean?", "Only buses may use this lane or road", ["A bus stop is ahead", "Give way to buses", "Bus lane hours have ended"],
     "A blue mandatory sign with a bus shows a road or lane for buses only."),
    ("When may you sound your horn where a no horn sign is shown?", "Only to warn other road users of danger", ["To greet a friend", "Whenever traffic is slow", "Only at night"],
     "Use the horn only to warn others of your presence when there is danger."),
    ("Who must you give way to at a road junction without signs, lines or traffic lights?", "Traffic coming from your right",
     ["Traffic coming from your left", "Only larger vehicles", "Nobody, if you arrive first"],
     "At an uncontrolled junction, give way to traffic coming from your right."),
    ("At a roundabout, who must you give way to?", "Traffic coming from your right, already on the roundabout",
     ["Traffic entering from your left", "Nobody, if you were there first", "Only buses"],
     "Give way to traffic from your right and go round the roundabout in a clockwise direction."),
    ("A police officer raises one arm straight up. What does it mean?", "Stop for traffic approaching from the front",
     ["Speed up and go through quickly", "Turn left only", "Pull over to the kerb"],
     "An arm raised vertically means stop for vehicles coming from the front."),
]
ORDER_TF = [
    "a STOP sign has [eight|six|five|four] sides",
    "the GIVE WAY sign is a triangle that points [down|up|left|right]",
    "at a STOP sign you must come to a [complete stop|rolling stop|stop only if traffic is coming|stop only at night]",
    "unless a sign shows otherwise, the speed limit on Singapore roads is [50 km/h|60 km/h|70 km/h|40 km/h]",
    "a number inside a red ring is the [maximum speed|minimum speed|advised speed|distance in metres]",
    "a red ring tells you what you [must not do|must do|may do at night|should do on expressways]",
    "a blue circle tells you what you [must do|must not do|may ignore|should do only in school zones]",
    "a red circle with a white horizontal bar means [no entry|no parking|one-way street|road closed]",
    "a red cross on a blue background means [no stopping|no parking only|no entry|crossroads]",
    "one red diagonal line on a blue background means [no parking|no stopping|no entry|end of a restriction]",
    "at a junction without signs or lights you give way to traffic coming from your [right|left|behind|opposite side]",
    "at a roundabout you go round in a [clockwise|anticlockwise|straight|reversing] direction",
    "signals from a police officer controlling traffic [override|do not change|are less important than|must be checked against] traffic lights",
    "the keep left sign tells you to pass on the [left|right|top|nearer] side of the island",
    "a STOP sign means you must stop at the [stop line|next corner|end of the road|bus stop]",
    "a no horn sign means you may sound the horn only to [warn of danger|greet others|hurry slow traffic|signal a turn]",
    "a blue sign with a white bus shows a lane or road for [buses only|cars only|lorries only|taxis only]",
    "a police officer with one arm raised straight up means [stop for traffic from the front|go faster|turn left|reverse]",
]

ROADS = [("a road with no speed limit sign", 50), ("a road where the sign shows 60", 60), ("an expressway where the sign shows 90", 90),
         ("an expressway where the sign shows 80", 80), ("a road where the sign shows 70", 70), ("a school zone where the sign shows 40", 40),
         ("a silver zone where the sign shows 40", 40), ("a silver zone where the sign shows 30", 30)]


def speed_scene(R, lv):
    road, lim = R.choice(ROADS)
    v = lim + R.choice([-10, -5, 0, 5, 10, 15, 20, 25])
    ok = v <= lim
    a = "Yes, you are within the limit" if ok else "No, you are %d km/h over the limit" % (v - lim)
    w = ["Yes, you are within the limit", "No, you are %d km/h over the limit" % abs(v - lim + 10), "No, you are %d km/h over the limit" % (abs(v - lim) + 5),
         "Yes, as long as the road is dry", "No, you are 10 km/h over the limit"]
    w = [x for x in dict.fromkeys(w) if x != a][:3]
    if len(w) < 3:
        return None
    return item("You are driving at %d km/h on %s. Are you keeping to the speed limit?" % (v, road), a, w,
                "The limit there is %d km/h. %s" % (lim, "You may still need to go slower when it rains or traffic is heavy." if ok else "Slow down at once."))


SPEED_PTS = [(20, 6), (30, 8), (40, 12), (50, 18), (60, 24)]


def speed_points(R, lv):
    lim = R.choice([40, 50, 60, 70, 80, 90])
    over = R.choice([5, 8, 12, 15, 18, 22, 25, 28, 33, 37, 42, 46, 55, 58])
    pts = next(p for top, p in SPEED_PTS if over <= top)
    w = [x for x in [4, 6, 8, 12, 18, 24] if x != pts]
    R.shuffle(w)
    return item("A car driver is caught at %d km/h where the limit is %d km/h. How many demerit points does this speeding offence carry?" % (lim + over, lim),
                "%d points" % pts, ["%d points" % x for x in w[:3]],
                "The driver is %d km/h over. Since 2025: up to 20 km/h over = 6 points, 21–30 = 8, 31–40 = 12, 41–50 = 18, 51–60 = 24 (with court action above 40 km/h over)." % over)


def allowed(R, lv):
    k = R.choice(["no-left-turn", "no-right-turn", "no-u-turn", "no-overtaking", "no-entry", "ahead-only", "turn-left", "no-stopping", "no-parking"])
    acts = {"no-left-turn": ("turn left", False), "no-right-turn": ("turn right", False), "no-u-turn": ("make a U-turn", False),
            "no-overtaking": ("overtake a slow van", False), "no-entry": ("drive into the road", False), "ahead-only": ("turn right", False),
            "turn-left": ("go straight on", False), "no-stopping": ("stop briefly to drop off a passenger", False), "no-parking": ("park for an hour", False)}
    act, ok = acts[k]
    if R.random() < 0.4:
        alt = {"no-left-turn": "turn right", "no-right-turn": "turn left", "no-u-turn": "go straight on", "no-overtaking": "follow the van",
               "no-entry": "drive past the road", "ahead-only": "go straight on", "turn-left": "turn left", "no-stopping": "drive on without stopping",
               "no-parking": "stop briefly to drop off a passenger"}
        act, ok = alt[k], True
    a = "Yes" if ok else "No"
    return item(S.one(k) + "You see this sign. May you %s here?" % act, a, ["No" if ok else "Yes", "Only at night", "Only if no police officer is around"],
                "This is the “%s” sign: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))


# ================================================================ warning signs
WARN_QA = [
    ("What shape are most warning signs in Singapore?", "A triangle with a red border", ["A blue circle", "A green rectangle", "A red octagon"],
     "Warning signs are red-bordered triangles. They warn you about a hazard ahead."),
    ("What should you do when you see a warning sign?", "Slow down and be ready for the hazard it shows", ["Speed up to get past the hazard", "Stop and wait", "Ignore it if you cannot see the hazard yet"],
     "Warning signs give you time to slow down before you reach the hazard."),
    ("A warning sign shows a road with two children. What should you do?", "Slow down and look out for children crossing", ["Sound your horn to warn the children", "Speed up past the school", "Stop until all children have gone home"],
     "This sign warns of children near a school. Be ready to stop."),
    ("A warning sign shows traffic lights. What does it mean?", "There are traffic lights ahead", ["The traffic lights are not working", "There is a level crossing ahead", "You must stop now"],
     "Be ready to stop when the lights ahead change."),
    ("A warning sign shows a car with wavy tyre marks. What does it mean?", "Slippery road", ["Road works ahead", "Uneven road", "Bend ahead"],
     "The road may be slippery, especially after rain. Slow down and avoid harsh braking."),
    ("A warning sign shows a steep slope marked 10%. What should you do?", "Slow down and use a lower gear", ["Switch off the engine", "Speed up before the slope", "Use the handbrake while driving down"],
     "A lower gear helps you control your speed on a steep slope."),
    ("A warning sign shows a person digging. What does it mean?", "Road works ahead", ["Pedestrians in the road", "Children crossing", "Farm workers ahead"],
     "Slow down, keep to the lower speed limit and watch for workers and machines."),
    ("What does a warning sign with three arrows in a circle mean?", "Roundabout ahead", ["Mini-roundabout here", "U-turn allowed", "Traffic flows in a loop"],
     "Slow down and be ready to give way to traffic from your right at the roundabout."),
    ("You see a warning sign for a pedestrian crossing ahead. What should you do?", "Slow down and be ready to stop for people crossing",
     ["Sound your horn so people stay on the pavement", "Overtake before the crossing", "Speed up to pass before anyone crosses"],
     "At a zebra crossing you must give way to pedestrians who are crossing."),
    ("A warning sign shows two lanes becoming one. What should you do?", "Move into the open lane early and merge carefully",
     ["Stay in the closing lane and push in at the end", "Stop until the lane opens", "Sound your horn to keep others out"],
     "Merge early and smoothly. Give way where the road markings tell you to."),
    ("What does a warning sign with an elderly person and a walking stick mean?", "Elderly pedestrians may be crossing ahead",
     ["A hospital is ahead", "A pedestrian-only street", "Children are crossing"],
     "Elderly people may cross slowly. Slow down and give them plenty of time."),
    ("Do you have to stop at every warning sign?", "No, but you must slow down and be ready to react", ["Yes, always", "Only on expressways", "Only at night"],
     "Warning signs do not order you to stop, but you must drive at a speed that lets you deal with the hazard."),
]
WARN_TF = [
    "warning signs are [triangles with a red border|blue circles|green rectangles|red octagons]",
    "a warning sign with two children means [children may be crossing ahead|a playground is closed|a school bus stop|no pedestrians]",
    "a warning sign with three arrows in a circle means [a roundabout ahead|a one-way loop|U-turns allowed|road works]",
    "a warning sign showing a car with wavy tyre marks means the road may be [slippery|uneven|narrow|steep]",
    "a warning sign with a person digging means [road works ahead|pedestrians in the road|children crossing|a farm ahead]",
    "before a steep downhill slope you should use a [lower gear|higher gear|neutral gear|parking brake]",
    "a warning sign with traffic lights means there are [traffic lights ahead|no lights working|police directing traffic|a level crossing]",
    "a warning sign showing the road getting narrower on both sides means the road [narrows ahead|ends ahead|is one-way|is closed]",
    "a warning sign with a bend to the right means you should [slow down before the bend|speed up into the bend|overtake on the bend|sound your horn]",
    "a warning sign with a T shape means the road ends at a [T-junction|roundabout|car park|bridge]",
    "a warning sign with an elderly person means [elderly pedestrians may be crossing|a hospital ahead|a bus stop|no pedestrians]",
    "warning signs give you time to [slow down before the hazard|stop at once|change lanes quickly|sound your horn]",
    "a warning sign with a person on stripes means [a pedestrian crossing ahead|a footpath ahead|a bus stop|no pedestrians]",
    "when a lane is closed ahead you should [move into the open lane early|stay in it until the end|stop in it|use the road shoulder]",
    "near a slippery road sign you should avoid [harsh braking and steering|using your wipers|low gears|keeping left]",
    "a warning sign with three arrows in a circle tells you to be ready to give way to traffic from your [right|left|behind|opposite side]",
    "children near a school may [run out suddenly|always wait at the kerb|use the bus lane|ignore traffic lights]",
    "on a steep uphill slope you may need a [lower gear|higher gear|neutral gear|reverse gear]",
    "a warning sign is mainly [red-bordered and triangular|blue and round|green and rectangular|brown and square]",
    "a merging traffic sign means vehicles will [join your road ahead|leave your road|stop ahead|turn round ahead]",
]


WCTX = ["", "You are driving along a quiet road in Mandai.", "You are driving through a housing estate in Tampines.", "You are driving on a wet afternoon.",
        "You are driving near a school in Bishan.", "You are driving at night.", "You are driving along a winding road in Bukit Timah.", "You are driving a hired car."]

HAZ = [("children", "Children are walking along the footpath near the school gate.", "Slow down and be ready to stop if a child steps out",
        ["Sound your horn to keep them on the footpath", "Speed up to pass the school quickly", "Overtake the car in front before the school"]),
       ("elderly", "An elderly man is halfway across the road with a walking stick.", "Wait patiently until he has crossed",
        ["Sound your horn to hurry him", "Drive round behind him", "Flash your headlights so he moves faster"]),
       ("slippery-road", "It has just started to rain after a long dry spell.", "Slow down and leave a bigger gap, as oil makes the road very slippery",
        ["Brake hard to test the brakes", "Keep your speed, as rain cleans the road", "Switch on your hazard lights and keep going"]),
       ("road-works", "A worker with a flag stands next to a lane closed with cones.", "Slow down, follow the worker's signals and keep to the lower limit",
        ["Drive in the coned-off lane to save time", "Sound your horn and keep your speed", "Stop and wait for the road works to end"]),
       ("lane-closed", "The right lane ends 200 metres ahead and traffic is heavy.", "Move to the open lane early and merge in turn",
        ["Stay in the closing lane and push in at the end", "Stop in the closing lane", "Drive on the road shoulder"]),
       ("merge", "A car from the slip road on your left is joining the road.", "Keep a steady speed and let it merge safely",
        ["Speed up to block it", "Sound your horn at it", "Brake hard in front of it"]),
       ("pedestrian-crossing", "Someone is waiting at the kerb of the zebra crossing ahead.", "Slow down and be ready to stop to let them cross",
        ["Speed up to pass before they step out", "Sound your horn", "Overtake the car slowing in front"]),
       ("steep-hill-down", "The road ahead goes steeply downhill.", "Choose a lower gear before the slope and control your speed",
        ["Put the gear in neutral to save fuel", "Keep the brakes on all the way down", "Speed up before the slope"]),
       ("traffic-signals", "The lights ahead are hidden by a bend.", "Slow down so you can stop if the lights are red",
        ["Keep your speed until you see the lights", "Sound your horn on the bend", "Change lanes to see better"]),
       ("roundabout-ahead", "Traffic is already going round the roundabout ahead.", "Slow down and give way to traffic from your right",
        ["Drive straight in, as you are on the main road", "Give way to traffic on your left", "Sound your horn and enter"])]


def hazard(R, lv):
    k, sit, a, w = R.choice(HAZ)
    return item(S.one(k) + "You pass this sign. %s What should you do?" % sit, a, list(w), "The “%s” sign warns that %s. %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"], a))


# ================================================================ information signs
INFO_QA = [
    ("What colour are expressway direction signs in Singapore?", "Green", ["Blue", "Brown", "Yellow"],
     "Expressway direction signs are green with white letters."),
    ("What colour are direction signs on major roads that are not expressways?", "Blue", ["Green", "Brown", "Red"],
     "Direction signs on roads other than expressways are blue."),
    ("What colour are signs to tourist attractions?", "Brown", ["Green", "Blue", "Yellow"], "Brown signs show the way to tourist places."),
    ("What does ERP stand for?", "Electronic Road Pricing", ["Expressway Route Planning", "Emergency Response Point", "Electronic Road Parking"],
     "ERP gantries charge vehicles that use busy roads at busy times."),
    ("How is an ERP charge paid?", "It is deducted automatically through the vehicle's on-board unit as you pass under a gantry in operation",
     ["You pay cash to an officer at the gantry", "You must stop at a booth before the gantry", "It is added to your road tax at the end of the year"],
     "The on-board unit deducts the charge from your card or linked account when you pass under an active gantry."),
    ("What is the normal speed limit in a school zone?", "40 km/h", ["30 km/h", "50 km/h", "20 km/h"],
     "School zones have a lower speed limit of 40 km/h and extra features such as red road surfaces."),
    ("What are silver zones?", "Areas with lower speed limits and features that help elderly pedestrians cross safely",
     ["Parking areas for senior citizens only", "Expressway lanes for slow vehicles", "Zones where cars may not enter"],
     "Silver zones have speed limits of 30 or 40 km/h and features such as narrower roads and centre refuge islands."),
    ("When does a normal bus lane operate?", "7.30 am to 9.30 am and 5 pm to 8 pm, Monday to Friday", ["7.30 am to 11 pm, Monday to Saturday", "All day, every day", "Only on Sundays"],
     "Normal bus lanes are marked with a continuous yellow line. They do not operate on Saturdays, Sundays or public holidays."),
    ("When does a full-day bus lane operate?", "7.30 am to 11 pm, Monday to Saturday", ["7.30 am to 9.30 am only", "All day on Sundays", "Only in the evening"],
     "Full-day bus lanes have a red line as well as a yellow line. They do not operate on Sundays and public holidays."),
    ("When may a car use a bus lane during its operating hours?", "Only to turn left into a side road or entrance",
     ["To overtake slow traffic", "When no bus is in sight", "To park for a short time"],
     "During its hours you may enter a bus lane only to turn left."),
    ("What does a blue rectangle with a white arrow pointing straight up mean?", "One-way street", ["Ahead only", "Expressway starts here", "Hospital ahead"],
     "A rectangular sign gives information: traffic in this road moves only one way."),
    ("What does a blue rectangle with a white P mean?", "Parking place", ["No parking", "Police station", "Petrol station"], "A white P on blue shows where you may park."),
]
INFO_TF = [
    "expressway direction signs in Singapore are [green|blue|brown|yellow]",
    "direction signs on roads other than expressways are [blue|green|brown|red]",
    "signs to tourist attractions are [brown|green|blue|red]",
    "ERP stands for [Electronic Road Pricing|Expressway Route Planning|Electronic Road Parking|Emergency Road Patrol]",
    "the ERP charge is deducted through the vehicle's [on-board unit|horn|speedometer|number plate]",
    "the speed limit in a school zone is usually [40 km/h|50 km/h|30 km/h|60 km/h]",
    "silver zones help [elderly pedestrians|cyclists|bus drivers|lorry drivers] to cross safely",
    "a normal bus lane operates on [weekdays only|Saturdays only|every day|Sundays and public holidays]",
    "a full-day bus lane operates from 7.30 am to [11 pm|8 pm|9.30 am|midnight]",
    "a full-day bus lane is marked with a [red line as well as a yellow line|white zigzag line|double white line|green line]",
    "a normal bus lane is marked with a continuous [yellow|white|red|green] line",
    "during bus lane hours you may enter a bus lane only to [turn left|overtake|park|wait for a passenger]",
    "rectangular signs usually give [information|orders|warnings|prohibitions]",
    "bus lanes do not operate on [Sundays and public holidays|Mondays|Fridays|weekday mornings]",
]

LANES = [("a normal bus lane (continuous yellow line)", "normal"), ("a full-day bus lane (red and yellow lines)", "full")]


def bus_on(kind, d, h, m):
    t = h * 60 + m
    if kind == "normal":
        return d < 5 and (450 <= t < 570 or 1020 <= t < 1200)
    return d < 6 and 450 <= t < 1380


def bus_lane(R, lv):
    nm, kind = R.choice(LANES)
    d = R.randrange(7)
    h, m = R.randrange(6, 23), R.choice([0, 15, 30, 45])
    ph = d < 5 and R.random() < 0.08
    on = (not ph) and bus_on(kind, d, h, m)
    goal = R.choice(["drive along it to get past a queue", "use it for 200 metres to save time", "drive in it to the next junction"])
    a = "No, not during its operating hours" if on else "Yes, the bus lane is not in operation now"
    w = [x for x in ["No, not during its operating hours", "Yes, the bus lane is not in operation now", "Yes, if no bus is in sight", "Only with hazard lights on"] if x != a]
    day = DAYS[d] + (" (a public holiday)" if ph else "")
    why = ("Normal bus lanes operate 7.30–9.30 am and 5–8 pm on weekdays; full-day bus lanes operate 7.30 am–11 pm Monday to Saturday. "
           "Neither operates on Sundays or public holidays.")
    return item("It is %s at %s. You come to %s and want to %s. May you?" % (day, hm(h, m), nm, goal), a, w, why)


def zone(R, lv):
    z = R.choice(["school-zone", "silver-zone"])
    v = R.choice([35, 40, 45, 50, 55])
    lim = 40
    ok = v <= lim
    a = "Yes" if ok else "No, slow down to 40 km/h or less"
    w = [x for x in ["Yes", "No, slow down to 40 km/h or less", "Yes, if no one is crossing", "No, stop at once"] if x != a]
    return item(S.one(z) + "You pass this sign at %d km/h. Is your speed allowed?" % v, a, w,
                "The sign shows a speed limit of 40 km/h. Some offences in school and silver zones carry two extra demerit points.")


def erp(R, lv):
    q, a, w, e = R.choice([
        ("You drive under an ERP gantry while it is in operation. What happens?", "The charge is deducted automatically", ["You must stop and pay", "Nothing, cars are free", "You get demerit points"],
         "ERP charges are deducted automatically by the on-board unit."),
        ("Why does Singapore use ERP?", "To manage traffic jams on busy roads at busy times", ["To collect parking fees", "To check speeding", "To count pedestrians"],
         "ERP charges vary with time and place so that drivers can choose other routes or times."),
        ("Your on-board unit has no valid payment card or account. What happens at an active ERP gantry?", "You may get a fine for not paying the charge",
         ["You pass for free", "The gantry stops your car", "Your licence is revoked at once"],
         "Without a valid card or account the charge cannot be deducted, and an administrative fee or fine may follow."),
        ("ERP charges are usually higher at what time?", "During peak traffic hours", ["Late at night", "On Sundays only", "When it rains"],
         "Rates change with the traffic: they are higher when the roads are busiest."),
    ])
    return item(q, a, w, e)


# ================================================================ lights and markings
MARK_QA = [
    ("What is the order of traffic lights in Singapore?", "Green, amber, red, then green again", ["Red, red and amber, green, amber", "Green, red, amber", "Red, amber, green, amber"],
     "Singapore lights change from green to amber to red, then back to green."),
    ("The lights turn amber as you approach. What should you do?", "Stop at the stop line unless you are so close that stopping would be unsafe",
     ["Speed up to beat the red light", "Stop in the middle of the junction", "Sound your horn and go"],
     "Amber means stop. Go on only if you are too close to stop safely."),
    ("What does a flashing green man at a pedestrian crossing tell pedestrians?", "Do not start to cross; finish crossing if already on the road",
     ["Start crossing now", "Run across", "Cars must stop for the next minute"],
     "When the green man flashes, the lights will soon change for traffic."),
    ("What do double yellow lines along the side of the road mean?", "No parking at any time, except for immediate pick-up and drop-off",
     ["No parking from 7 am to 7 pm", "Parking for buses only", "No stopping on Sundays"],
     "Double yellow lines mean no parking at all times."),
    ("What does a single continuous yellow line along the side of the road mean?", "No parking from 7 am to 7 pm, except on Sundays and public holidays",
     ["No parking at any time", "No stopping at any time", "Parking for motorcycles only"],
     "Outside those hours, and on Sundays and public holidays, you may park there if no other rule forbids it."),
    ("What does a single yellow zigzag line along the side of the road mean?", "No parking at any time, and the offence carries demerit points",
     ["Parking allowed for 10 minutes", "No parking only at night", "Bus lane ahead"],
     "Yellow zigzag lines also cover the footpath next to the road."),
    ("What do double yellow zigzag lines along the side of the road mean?", "No stopping or parking at any time",
     ["Parking for taxis only", "No parking at night only", "Overtaking allowed"],
     "You may stop there only if traffic conditions stop you. The offence carries demerit points."),
    ("What do white zigzag lines before a zebra crossing mean?", "No parking, stopping or overtaking on the zigzag lines",
     ["Slow down only at night", "Pedestrians must not cross here", "Parking for 5 minutes"],
     "Keep the area around a zebra crossing clear so drivers and pedestrians can see each other."),
    ("What does a yellow box junction mean?", "Do not enter it unless your exit is clear", ["Stop inside the box and wait", "You may park in the box", "Buses only"],
     "You may wait in the box only when turning right and you are blocked only by oncoming traffic."),
    ("May you cross double continuous white lines in the centre of the road to overtake?", "No", ["Yes, if the road is clear", "Yes, at night", "Only on expressways"],
     "Double continuous white lines must not be crossed or straddled."),
    ("What does a continuous white line or double white lines in the centre of the road mean for parking?", "No parking on either side of the road at any time",
     ["Parking allowed on the left only", "Parking allowed on Sundays", "Parking for taxis"],
     "Do not park on either side of a road with a continuous white line or double white lines."),
    ("At a zebra crossing, who has priority?", "Pedestrians who are on the crossing", ["Vehicles that reach the crossing first", "Buses", "Cyclists only"],
     "Give way to pedestrians who are on a zebra crossing."),
]
MARK_TF = [
    "Singapore traffic lights change from green to [amber|red and amber|red|flashing green]",
    "there is [no red-and-amber phase|a red-and-amber phase|a flashing amber phase|a white phase] in the Singapore traffic light sequence",
    "an amber light means [stop unless it is unsafe to do so|speed up|go if clear|reverse]",
    "double yellow lines along the side of the road mean no parking [at any time|from 7 am to 7 pm|on Sundays only|at night only]",
    "a single yellow line means no parking from 7 am to [7 pm|11 pm|9.30 am|midnight] except on Sundays and public holidays",
    "parking on a single yellow zigzag line carries [demerit points|no penalty|a warning only|free parking for 5 minutes]",
    "double yellow zigzag lines mean no [stopping or parking|overtaking only|horn|U-turns only] at any time",
    "white zigzag lines are painted before a [zebra crossing|bus stop|car park|petrol station]",
    "you must not enter a yellow box junction unless your [exit is clear|lights are on|horn works|passengers agree]",
    "double continuous white lines in the centre of the road [must not be crossed|may be crossed when clear|may be crossed at night|are for parking]",
    "at a zebra crossing you must give way to [pedestrians on the crossing|vehicles behind you|buses only|nobody]",
    "a green right-turn arrow means you may [turn right if the way is clear|turn left|go straight on|U-turn]",
    "you may wait inside a yellow box when you are turning [right and blocked only by oncoming traffic|left|straight on|round]",
]


def parking_scene(R, lv):
    mark = R.choice(["double yellow lines", "a single continuous yellow line", "a single yellow zigzag line", "double yellow zigzag lines", "white zigzag lines"])
    d = R.randrange(7)
    h, m = R.randrange(6, 23), R.choice([0, 15, 30, 45])
    act = R.choice(["park for 20 minutes", "leave your car while you buy a drink", "park for an hour"])
    if mark == "a single continuous yellow line":
        ok = d == 6 or not (7 <= h < 19)
    else:
        ok = False
    a = "Yes, if no other rule forbids it" if ok else "No"
    w = [x for x in ["Yes, if no other rule forbids it", "No", "Yes, with hazard lights on", "Only if you stay in the car"] if x != a]
    return item("It is %s at %s. The side of the road has %s. May you %s there?" % (DAYS[d], hm(h, m), mark, act), a, w,
                "Single yellow line: no parking 7 am–7 pm except Sundays and public holidays. Double yellow lines, yellow zigzag lines and white zigzag lines: no parking at any time.")


LIGHT_SCENES = [
    ("The lights are red. A police officer at the junction waves you on.", "Follow the police officer's signal and go carefully", ["Wait for green", "Reverse", "Sound your horn and wait"],
     "A police officer's signal overrides the traffic lights."),
    ("The lights have just turned green, but a pedestrian is still crossing in front of you.", "Wait until the pedestrian has crossed", ["Sound your horn at the pedestrian", "Drive round the pedestrian", "Go, because you have the green light"],
     "Green means go only if the way is clear. Give way to people still crossing."),
    ("The lights turn amber when you are only a few metres from the stop line at 50 km/h.", "Go on carefully, as stopping suddenly could be unsafe",
     ["Brake as hard as you can in the junction", "Reverse back behind the line", "Stop in the middle of the junction"],
     "Amber means stop, unless you are so close that stopping would be unsafe."),
    ("The traffic lights are not working at all.", "Treat it as an uncontrolled junction, go slowly and give way to traffic from the right",
     ["Drive through at normal speed", "Turn back", "Stop and wait for the lights to work again"],
     "If the lights fail, proceed with great care as at an uncontrolled junction."),
    ("You want to turn right. The main light is red but a green right-turn arrow is showing.", "Turn right if the way is clear",
     ["Wait for the main green light", "Go straight on", "Turn left instead"], "The green arrow lets you go in its direction even though the main light is red."),
    ("You want to turn right at a green light without an arrow. Oncoming traffic is still coming.", "Wait at the junction and give way to oncoming traffic",
     ["Turn right quickly before the traffic arrives", "Sound your horn so they stop", "Drive into the oncoming lane"],
     "When turning right without a green arrow, give way to oncoming traffic going straight ahead."),
]


def light_scene(R, lv):
    q, a, w, e = R.choice(LIGHT_SCENES)
    return item(q + " What should you do?", a, w, e)


def box_scene(R, lv):
    turn = R.choice(["straight on", "left", "right"])
    blocked = R.choice(["by queuing traffic beyond the junction", "only by oncoming traffic"])
    ok = turn == "right" and blocked.startswith("only")
    a = "Yes, you may wait in the box" if ok else "No, wait before the box"
    w = [x for x in ["Yes, you may wait in the box", "No, wait before the box", "Yes, if you switch on hazard lights", "Only if a bus is behind you"] if x != a]
    return item("You want to go %s at a yellow box junction. Your way is blocked %s. May you enter the box and wait?" % (turn, blocked), a, w,
                "Do not enter a yellow box unless your exit is clear. The only exception is turning right when only oncoming traffic stops you.")


UNITS = [
    U("regulatory-signs", 1, "Regulatory Signs: STOP, GIVE WAY, Speed Limits and Prohibitions", "Regulatory Signs",
      "Singapore BTT practice on regulatory signs: STOP and GIVE WAY, red-ring prohibitory signs, blue mandatory signs and speed limits, with 1000 questions and answers.",
      "Red ring: must not. Blue circle: must.", "STOP and GIVE WAY, no entry, no stopping and no parking, turn bans, mandatory blue signs, speed limits and speeding points.",
      "Regulatory signs (prohibitory and mandatory), speed limits and police signals",
      ["<b>Red rings</b> show what you must not do. <b>Blue circles</b> show what you must do.",
       "<b>STOP</b> is an octagon; <b>GIVE WAY</b> is an upside-down triangle.",
       "The speed limit on Singapore roads is <b>50 km/h</b> unless a sign shows another limit."],
      [("You are at 68 km/h where the sign shows 60. Are you within the limit?", ["A red ring with 60 means a maximum of 60 km/h", "68 is 8 km/h over"], "No, you are 8 km/h over the limit")],
      ["Rolling through a STOP sign when the road looks empty.", "Mixing up no parking (one line) and no stopping (a cross).", "Thinking a blue circle with a number is a maximum limit."],
      [("Do I always have to stop at a GIVE WAY sign?", "No. You must give way to traffic on the major road, but you may go on without stopping if it is clear."),
       ("What is the speed limit if there is no sign?", "50 km/h on Singapore roads. Expressways and some major roads have higher limits shown on signs.")],
      dict(qa=ORDER_QA, tf=ORDER_TF, topic="regulatory signs"),
      [(14, Q.meaning(ORDER)), (10, Q.action(ORDER)), (8, Q.name(ORDER)), (12, Q.pick(ORDER, ALL)), (6, Q.group_of(ALL)), (6, Q.pair(ORDER)),
       (5, Q.shape), (14, ctx(allowed, GEN)), (20, ctx(speed_scene, GEN)), (12, ctx(speed_points, GEN))]),
    U("warning-signs", 2, "Warning Signs: Junctions, Bends, Slopes, Crossings and Road Works", "Warning Signs",
      "Singapore BTT practice on warning signs: junctions, bends, slopes, slippery roads, children, elderly pedestrians, crossings and road works, with 1000 questions and answers.",
      "Triangles warn you of a hazard ahead", "Junction and bend warnings, slopes, slippery roads, children and elderly pedestrians, crossings, merging traffic and road works.",
      "Warning signs and the hazards they show",
      ["<b>Triangles with a red border warn</b> you of a hazard ahead, so you can slow down in good time.",
       "On junction signs, the <b>thicker line</b> shows the road with priority.",
       "Near schools and in housing estates, watch for <b>children and elderly people</b> crossing."],
      [("A triangle shows a slope marked 10% going down. What should you do?", ["It warns of a steep descent", "A lower gear helps control your speed"], "Slow down and use a lower gear")],
      ["Ignoring a warning sign because the hazard is not yet in sight.", "Sounding the horn at pedestrians instead of slowing down.", "Merging at the last moment when a lane closes."],
      [("Are warning signs orders?", "Most warning signs do not order you to stop, but you must slow down and be ready to deal with the hazard."),
       ("What is the difference between children and elderly pedestrian signs?", "Both warn of people crossing. Children may run out suddenly; elderly people may cross slowly.")],
      dict(qa=WARN_QA, tf=WARN_TF, topic="warning signs"),
      [(16, ctx(Q.meaning(WARN), WCTX)), (12, ctx(Q.action(WARN), WCTX)), (8, ctx(Q.name(WARN), WCTX)), (12, Q.pick(WARN, ALL)), (8, Q.odd_kind(WARN, ALL)), (6, Q.pair(WARN)),
       (5, Q.group_of(ALL)), (14, ctx(hazard, GEN))]),
    U("information-signs-erp-and-bus-lanes", 3, "Information Signs, ERP, School Zones, Silver Zones and Bus Lanes", "Information Signs, ERP and Bus Lanes",
      "Singapore BTT practice on information and direction signs, ERP gantries, school zones, silver zones and bus lane hours, with 1000 questions and answers.",
      "Green: expressway. Blue: other roads.", "Direction sign colours, ERP charges, school and silver zones at 40 km/h, and the hours of normal and full-day bus lanes.",
      "Information and direction signs, ERP, school zones, silver zones and bus lanes",
      ["<b>Rectangles inform.</b> Green signs are for expressways, blue for other roads, brown for tourist places.",
       "<b>Normal bus lanes</b>: 7.30–9.30 am and 5–8 pm, Monday to Friday. <b>Full-day bus lanes</b> (red line too): 7.30 am–11 pm, Monday to Saturday.",
       "<b>School zones</b> and <b>silver zones</b> have lower speed limits, usually 40 km/h."],
      [("It is Saturday at 6 pm. May you drive in a normal bus lane?", ["Normal bus lanes operate on weekdays only"], "Yes, it is not in operation on Saturdays")],
      ["Driving in a full-day bus lane on a Saturday.", "Thinking ERP must be paid at a booth.", "Keeping to 50 km/h in a school zone."],
      [("Can I drive in a bus lane on Sunday?", "Yes. Neither normal nor full-day bus lanes operate on Sundays and public holidays."),
       ("What is a silver zone?", "An area with a lower speed limit (30 or 40 km/h) and road features that help elderly pedestrians cross safely.")],
      dict(qa=INFO_QA, tf=INFO_TF, topic="information signs and bus lanes"),
      [(10, Q.name(INFO)), (10, Q.meaning(INFO)), (10, Q.pick(INFO, ALL)), (8, Q.odd_kind(INFO, ALL)), (6, Q.shape), (6, Q.action(INFO)),
       (26, ctx(bus_lane, GENT)), (12, ctx(zone, GEN)), (10, ctx(erp, GEN))]),
    U("traffic-lights-and-road-markings", 4, "Traffic Lights, Road Markings, Yellow Lines and Zigzags", "Traffic Lights and Road Markings",
      "Singapore BTT practice on traffic lights, green arrows, yellow box junctions, centre lines, yellow lines, zigzag lines and pedestrian crossings, with 1000 questions.",
      "Green, amber, red, then green", "The light sequence, green arrows, yellow boxes, white centre lines, yellow lines and zigzags, and pedestrian crossings.",
      "Traffic lights, road markings and parking lines",
      ["Lights: <b>green, amber, red</b>, then green. There is no red-and-amber phase.",
       "<b>Single yellow line</b>: no parking 7 am–7 pm except Sundays and public holidays. <b>Double yellow lines</b>: no parking at any time.",
       "<b>Zigzag lines</b> mean no parking at any time; double yellow zigzags mean no stopping either, and they carry demerit points."],
      [("It is Sunday at 11 am. May you park on a single yellow line?", ["The restriction is 7 am–7 pm", "It does not apply on Sundays"], "Yes, if no other rule forbids it")],
      ["Entering a yellow box before the exit is clear.", "Parking on a single yellow line on a Saturday afternoon.", "Overtaking on the zigzag lines before a zebra crossing."],
      [("May I stop on double yellow lines to drop off a passenger?", "Yes, immediate pick-up and drop-off is allowed. Parking is not."),
       ("Is there a red-and-amber light in Singapore?", "No. The sequence is green, amber, red, then green again.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="traffic lights and road markings"),
      [(14, Q.lights), (6, Q.sequence), (10, Q.centre), (24, ctx(parking_scene, GENT)), (16, ctx(light_scene, GEN)), (12, ctx(box_scene, GEN))]),
]
