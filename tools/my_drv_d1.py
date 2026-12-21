# -*- coding: utf-8 -*-
"""Malaysian KPP (JPJ) theory test practice, part 1: road signs, traffic lights and road markings (drv.py my road-signs)."""
import drv
import my_drv_signs as S
import my_drv_q as Q
from sci_common import item
from us_dmv import near

ORDER, WARN, INFO = S.keys("order"), S.keys("warn"), S.keys("info")
ALL = list(S.SIGNS)
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def U(*a, **k):
    return drv.U("my", *a, **k)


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


GEN = ["", "You are driving a car in Malaysia.", "You are driving with a learner driving licence (LDL) and an instructor.", "You are driving a rented car.",
       "You are driving in Kuala Lumpur city centre.", "You are driving in a housing area (taman).", "You are driving at night.", "You are driving on a federal road in Pahang."]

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
    ("What is the national speed limit on expressways when no other limit is shown?", "110 km/h", ["90 km/h", "120 km/h", "100 km/h"],
     "Under the National Speed Limit Order, expressways have a limit of 110 km/h unless signs show a lower limit."),
    ("What is the national speed limit on federal and state roads when no other limit is shown?", "90 km/h", ["110 km/h", "60 km/h", "80 km/h"],
     "Federal and state roads outside towns have a national speed limit of 90 km/h unless signs show otherwise."),
    ("What is the national speed limit on roads in towns and municipal areas when no other limit is shown?", "60 km/h", ["90 km/h", "40 km/h", "80 km/h"],
     "In town and municipal areas the national speed limit is 60 km/h; many roads have lower limits shown on signs."),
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
    "the national speed limit on expressways is [110 km/h|90 km/h|120 km/h|100 km/h]",
    "the national speed limit on federal and state roads is [90 km/h|110 km/h|60 km/h|70 km/h]",
    "the national speed limit in town and municipal areas is [60 km/h|90 km/h|40 km/h|80 km/h]",
    "a number inside a red ring is the [maximum speed|minimum speed|advised speed|distance in metres]",
    "a red ring tells you what you [must not do|must do|may do at night|should do on expressways]",
    "a blue circle tells you what you [must do|must not do|may ignore|should do only at night]",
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

ROADS = [("an expressway with no lower limit shown", 110), ("a federal road outside town with no speed sign", 90), ("a town road with no speed sign", 60),
         ("an expressway where the sign shows 90", 90), ("a road where the sign shows 70", 70), ("a road near a school where the sign shows 30", 30),
         ("a state road where the sign shows 80", 80), ("a road where the sign shows 50", 50), ("a winding road in the hills where the sign shows 60", 60)]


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


TYPES = [("an expressway (lebuh raya)", 110), ("a federal road outside town", 90), ("a state road outside town", 90), ("a road in a town or municipal area", 60)]


def road_type(R, lv):
    road, lim = R.choice(TYPES)
    w = [x for x in [110, 90, 60, 80, 70, 120, 50] if x != lim]
    R.shuffle(w)
    return item("You are driving on %s and no speed limit sign is shown. What is the national speed limit?" % road, "%d km/h" % lim, ["%d km/h" % x for x in w[:3]],
                "National speed limits: expressways 110 km/h, federal and state roads 90 km/h, town and municipal areas 60 km/h, unless signs show a lower limit.")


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
    ("What do most warning signs in Malaysia look like?", "A yellow diamond with a black symbol", ["A blue circle with a white arrow", "A green rectangle with white letters", "A red octagon with white letters"],
     "Warning signs are yellow diamonds with black symbols. They warn you about a hazard ahead."),
    ("What should you do when you see a warning sign?", "Slow down and be ready for the hazard it shows", ["Speed up to get past the hazard", "Stop and wait", "Ignore it if you cannot see the hazard yet"],
     "Warning signs give you time to slow down before you reach the hazard."),
    ("A warning sign shows a road with two children. What should you do?", "Slow down and look out for children crossing", ["Sound your horn to warn the children", "Speed up past the school", "Stop until all children have gone home"],
     "This sign warns of children near a school. Be ready to stop."),
    ("A warning sign shows traffic lights. What does it mean?", "There are traffic lights ahead", ["The traffic lights are not working", "There is a level crossing ahead", "You must stop now"],
     "Be ready to stop when the lights ahead change."),
    ("A warning sign shows a car with wavy tyre marks. What does it mean?", "Slippery road", ["Road works ahead", "Uneven road", "Bend ahead"],
     "The road may be slippery, especially after rain. Slow down and avoid harsh braking."),
    ("A warning sign shows a steep downhill slope. What should you do?", "Slow down and use a lower gear", ["Switch off the engine", "Speed up before the slope", "Use the handbrake while driving down"],
     "A lower gear helps you control your speed on a steep slope."),
    ("A warning sign shows a person digging. What does it mean?", "Road works ahead", ["Pedestrians in the road", "Children crossing", "Farm workers ahead"],
     "Slow down, keep to the lower speed limit and watch for workers and machines."),
    ("What does a warning sign with arrows going round in a circle mean?", "Roundabout ahead", ["U-turn allowed ahead", "Traffic flows in a loop for buses", "One-way street ahead"],
     "Slow down and be ready to give way to traffic from your right at the roundabout."),
    ("You see a warning sign for a pedestrian crossing ahead. What should you do?", "Slow down and be ready to stop for people crossing",
     ["Sound your horn so people stay on the pavement", "Overtake before the crossing", "Speed up to pass before anyone crosses"],
     "At a zebra crossing you must give way to pedestrians who are crossing."),
    ("A warning sign shows a cow. What does it mean?", "Animals may be on the road ahead", ["A farm shop is ahead", "Cattle market on Sundays", "No animals allowed on the road"],
     "Slow down and be ready to stop. Animals can walk into the road at any time, especially in rural areas."),
    ("A warning sign shows a bridge narrower than the road. What should you do?", "Slow down and make sure the bridge is clear before you cross",
     ["Speed up to cross before an oncoming car", "Sound your horn and drive on", "Overtake the car in front on the bridge"],
     "If a vehicle is already crossing from the other side, wait until it has crossed."),
    ("Do you have to stop at every warning sign?", "No, but you must slow down and be ready to react", ["Yes, always", "Only on expressways", "Only at night"],
     "Warning signs do not order you to stop, but you must drive at a speed that lets you deal with the hazard."),
]
WARN_TF = [
    "warning signs are [yellow diamonds|blue circles|green rectangles|red octagons]",
    "a warning sign with two children means [children may be crossing ahead|a playground is closed|a school bus stop|no pedestrians]",
    "a warning sign with arrows in a circle means [a roundabout ahead|a one-way loop|U-turns allowed|road works]",
    "a warning sign showing a car with wavy tyre marks means the road may be [slippery|uneven|narrow|steep]",
    "a warning sign with a person digging means [road works ahead|pedestrians in the road|children crossing|a farm ahead]",
    "before a steep downhill slope you should use a [lower gear|higher gear|neutral gear|parking brake]",
    "a warning sign with traffic lights means there are [traffic lights ahead|no lights working|police directing traffic|a level crossing]",
    "a warning sign showing the road getting narrower means the road [narrows ahead|ends ahead|is one-way|is closed]",
    "a warning sign with a bend to the right means you should [slow down before the bend|speed up into the bend|overtake on the bend|sound your horn]",
    "a warning sign with a T shape means the road ends at a [T-junction|roundabout|car park|bridge]",
    "a warning sign with a cow means [animals may be on the road|a farm shop ahead|a market|no animals allowed]",
    "warning signs give you time to [slow down before the hazard|stop at once|change lanes quickly|sound your horn]",
    "a warning sign with a walking person means [pedestrians may be on the road ahead|a footpath ahead|a bus stop|no pedestrians]",
    "at a narrow bridge you should [make sure it is clear before you cross|speed up to cross first|overtake on it|stop on it]",
    "near a slippery road sign you should avoid [harsh braking and steering|using your wipers|low gears|keeping left]",
    "a roundabout warning sign tells you to be ready to give way to traffic from your [right|left|behind|opposite side]",
    "children near a school may [run out suddenly|always wait at the kerb|cross only at lights|never cross]",
    "a warning sign with two arrows pointing up and down means [two-way traffic ahead|a one-way street|a dual carriageway|no overtaking]",
    "a warning sign is mainly [yellow and diamond-shaped|blue and round|green and rectangular|brown and square]",
    "a railway level crossing warning sign means you should [slow down, look and listen for trains|speed up over the rails|stop on the rails|sound your horn only]",
]


WCTX = ["", "You are driving along a quiet kampung road in Kedah.", "You are driving through a housing area in Petaling Jaya.", "You are driving on a wet afternoon.",
        "You are driving near a school in Ipoh.", "You are driving at night.", "You are driving up the winding road to Cameron Highlands.", "You are driving a rented car."]

HAZ = [("children", "Children are walking along the footpath near the school gate.", "Slow down and be ready to stop if a child steps out",
        ["Sound your horn to keep them on the footpath", "Speed up to pass the school quickly", "Overtake the car in front before the school"]),
       ("animals", "A few cows are standing at the edge of the road.", "Slow down and be ready to stop if one walks into the road",
        ["Sound your horn loudly and keep your speed", "Speed up to pass before they move", "Flash your headlights to chase them away"]),
       ("slippery-road", "It has just started to rain after a long dry spell.", "Slow down and leave a bigger gap, as oil makes the road very slippery",
        ["Brake hard to test the brakes", "Keep your speed, as rain cleans the road", "Switch on your hazard lights and keep going"]),
       ("road-works", "A worker with a flag stands next to a lane closed with cones.", "Slow down, follow the worker's signals and keep to the lower limit",
        ["Drive in the coned-off lane to save time", "Sound your horn and keep your speed", "Stop and wait for the road works to end"]),
       ("narrow-bridge", "A lorry is already crossing the narrow bridge towards you.", "Wait before the bridge until the lorry has crossed",
        ["Drive onto the bridge at the same time", "Sound your horn so the lorry reverses", "Speed up to cross first"]),
       ("two-way", "The dual carriageway ends and the road becomes two-way.", "Keep left and expect vehicles coming towards you",
        ["Keep using the right lane to overtake", "Drive in the middle of the road", "Switch on your hazard lights and speed up"]),
       ("pedestrian-crossing", "Someone is waiting at the kerb to cross the road ahead.", "Slow down and be ready to stop to let them cross",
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
    ("What colour are expressway direction signs in Malaysia?", "Green", ["Blue", "Brown", "Yellow"],
     "Expressway direction signs are green with white letters."),
    ("What colour are direction signs on roads that are not expressways?", "Blue", ["Green", "Brown", "Red"],
     "Direction signs on roads other than expressways are blue."),
    ("What colour are signs to tourist attractions?", "Brown", ["Green", "Blue", "Yellow"], "Brown signs show the way to tourist places."),
    ("What is a lebuh raya?", "An expressway", ["A housing area", "A one-way street", "A road for motorcycles only"],
     "Lebuh raya is the Malay word for expressway. Expressway signs are green."),
    ("How do you pay the toll at most toll plazas in Malaysia?", "Electronically, with a Touch 'n Go card, SmartTAG or RFID",
     ["In cash to the officer at every booth", "At the end of the year with your road tax", "With a coin in a machine at each exit"],
     "Most toll plazas are cashless. Make sure your card or account has enough balance before you set off."),
    ("Your Touch 'n Go card does not have enough balance at a toll plaza. What should you do?", "Follow the signs to reload or pay, without reversing on the road",
     ["Reverse out of the lane", "Drive through without paying", "Stop and leave the car to find a reload machine"],
     "Never reverse at a toll plaza. Check your balance before the trip so you do not hold up others."),
    ("What does a blue rectangle with a white arrow pointing straight up mean?", "One-way street", ["Ahead only", "Expressway starts here", "Hospital ahead"],
     "A rectangular sign gives information: traffic in this road moves only one way."),
    ("What does a blue rectangle with a white P mean?", "Parking place", ["No parking", "Police station", "Petrol station"], "A white P on blue shows where you may park."),
    ("What does a sign with a white H on blue mean?", "A hospital is ahead", ["A hotel is ahead", "A helicopter landing area", "A highway starts here"],
     "Drive quietly near hospitals and watch for ambulances."),
]
INFO_TF = [
    "expressway direction signs in Malaysia are [green|blue|brown|yellow]",
    "direction signs on roads other than expressways are [blue|green|brown|red]",
    "signs to tourist attractions are [brown|green|blue|red]",
    "lebuh raya means [expressway|housing area|one-way street|toll plaza]",
    "most toll plazas are paid [electronically|in cash only|with the road tax|at the end of the month]",
    "at a toll plaza you must never [reverse|slow down|choose a lane|use your card]",
    "rectangular signs usually give [information|orders|warnings|prohibitions]",
    "a white P on a blue rectangle shows a [parking place|police station|petrol station|private road]",
    ("check your Touch 'n Go balance before a long trip", "cash is accepted at every toll booth on the expressways"),
]

TOLL = [("Your card balance is too low at the toll plaza", "Follow the signs to the reload or help lane without reversing"),
        ("You are in the wrong lane for your payment method at the toll plaza", "Carry on carefully and follow the instructions, without reversing"),
        ("You see a toll plaza sign 2 km ahead", "Choose the lane for your payment method early"),
        ("Traffic is queuing at the toll plaza", "Slow down early and keep a safe gap"),
        ("You missed your exit just before the toll plaza", "Carry on to the next exit"),
        ("You drop your card on the floor at the toll booth", "Stop the engine, pick it up safely and pay")]


def toll(R, lv):
    sit, a = R.choice(TOLL)
    w = [x[1] for x in TOLL if x[1] != a] + ["Reverse to another lane", "Drive through the barrier", "Stop on the road shoulder and walk back"]
    R.shuffle(w)
    return item(S.one("toll") + "%s. What should you do?" % sit, a, w[:3], "At toll plazas: choose your lane early, keep your card ready and never reverse or stop in a lane to argue.")


# ================================================================ lights and markings
MARK_QA = [
    ("What is the order of traffic lights in Malaysia?", "Green, amber, red, then green again", ["Red, red and amber, green, amber", "Green, red, amber", "Red, amber, green, amber"],
     "Malaysian traffic lights change from green to amber to red, then back to green."),
    ("The lights turn amber as you approach. What should you do?", "Stop at the stop line unless you are so close that stopping would be unsafe",
     ["Speed up to beat the red light", "Stop in the middle of the junction", "Sound your horn and go"],
     "Amber means stop. Go on only if you are too close to stop safely."),
    ("What does a flashing green man at a pedestrian crossing tell pedestrians?", "Do not start to cross; finish crossing if already on the road",
     ["Start crossing now", "Run across", "Cars must stop for the next minute"],
     "When the green man flashes, the lights will soon change for traffic."),
    ("What do double yellow lines along the side of the road mean?", "No stopping or parking at any time",
     ["No parking only at night", "Parking for buses only", "Parking for 15 minutes"],
     "Double yellow lines along the edge mean you must not stop or park there."),
    ("What does a single yellow line along the side of the road mean?", "No parking",
     ["No stopping at any time", "Parking for motorcycles only", "A bus lane"],
     "You must not park on a single yellow line, though you may stop briefly to drop off a passenger if nothing else forbids it."),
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
    "Malaysian traffic lights change from green to [amber|red and amber|red|flashing green]",
    "there is [no red-and-amber phase|a red-and-amber phase|a flashing amber phase|a white phase] in the Malaysian traffic light sequence",
    "an amber light means [stop unless it is unsafe to do so|speed up|go if clear|reverse]",
    "double yellow lines along the side of the road mean no [stopping or parking|parking at night only|overtaking only|horn]",
    "a single yellow line along the side of the road means [no parking|no stopping at any time|a bus lane|a cycle lane]",
    "you must not enter a yellow box junction unless your [exit is clear|lights are on|horn works|passengers agree]",
    "double continuous white lines in the centre of the road [must not be crossed|may be crossed when clear|may be crossed at night|are for parking]",
    "at a zebra crossing you must give way to [pedestrians on the crossing|vehicles behind you|buses only|nobody]",
    "a green right-turn arrow means you may [turn right if the way is clear|turn left|go straight on|U-turn]",
    "you may wait inside a yellow box when you are turning [right and blocked only by oncoming traffic|left|straight on|round]",
]


def parking_scene(R, lv):
    mark = R.choice(["double yellow lines", "a single yellow line", "a broken white edge line", "a white parking bay with a paid parking sign"])
    act, brief = R.choice([("park for 20 minutes", False), ("leave your car while you buy teh tarik", False), ("park for an hour", False),
                           ("stop for a moment to let a passenger get out", True)])
    if mark == "double yellow lines":
        ok = False
    elif mark == "a single yellow line":
        ok = brief
    else:
        ok = True
    a = "Yes, if no other rule forbids it" if ok else "No"
    w = [x for x in ["Yes, if no other rule forbids it", "No", "Yes, with hazard lights on", "Only if you stay in the car"] if x != a]
    return item("The side of the road has %s. May you %s there?" % (mark, act), a, w,
                "Double yellow lines: no stopping or parking. Single yellow line: no parking, but a brief stop to drop off a passenger is allowed if nothing else forbids it. In a paid bay, pay as shown.")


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


# ================================================================ extra makers (information and lights)
TOWNS = ["Ipoh", "Seremban", "Melaka", "Johor Bahru", "Kuantan", "Butterworth", "Alor Setar", "Kuala Terengganu", "Kota Bharu", "Taiping", "Muar", "Klang"]


def tng(R, lv):
    bal = R.choice([10, 15, 20, 25, 30, 40, 50])
    fee = R.choice([2.10, 3.50, 4.20, 5.80, 6.40, 7.10, 8.90, 11.20])
    k = R.choice([1, 2, 3])
    if k == 1:
        left = bal - fee
        a = "RM%.2f" % left
        w = ["RM%.2f" % x for x in (bal + fee, left - 1, left + 1, bal - 2 * fee) if abs(x - left) > 0.001 and x > 0]
        q = "Your Touch 'n Go card has RM%d. You pay a toll of RM%.2f. What is the balance after the toll?" % (bal, fee)
        why = "RM%d − RM%.2f = RM%.2f." % (bal, fee, left)
    elif k == 2:
        n = int(bal // fee)
        a = str(n)
        w = [str(x) for x in (n + 1, n - 1, n + 2) if x > 0]
        q = "Your Touch 'n Go card has RM%d. Each toll on your trip costs RM%.2f. How many tolls can you pay before you must reload?" % (bal, fee)
        why = "RM%d ÷ RM%.2f = %.1f, so %d tolls. Check the balance before a long trip." % (bal, fee, bal / fee, n)
    else:
        need = fee * 2
        ok = bal >= need
        a = "Yes" if ok else "No, reload the card first"
        w = [x for x in ["Yes", "No, reload the card first", "Yes, the plaza gives credit", "Only if you pay cash at the booth"] if x != a]
        bal = R.choice([3, 5, 8, 12, 20])
        ok = bal >= need
        a = "Yes" if ok else "No, reload the card first"
        w = [x for x in ["Yes", "No, reload the card first", "Yes, the plaza gives credit", "Only if you pay cash at the booth"] if x != a]
        q = "Your card has RM%d. You will pass two toll plazas that cost RM%.2f each. Is the balance enough?" % (bal, fee)
        why = "You need RM%.2f for two tolls." % need
    if len(w) < 3:
        return None
    return item(q, a, w[:3], why)


def eta(R, lv):
    t = R.choice(TOWNS)
    d = R.choice([30, 45, 60, 90, 120, 150, 180])
    v = R.choice([60, 90])
    mins = d * 60 // v
    if mins * v != d * 60:
        return None
    def f(m):
        return "%d minutes" % m if m < 60 else ("%d hour" % (m // 60) + ("s" if m >= 120 else "") + ("" if m % 60 == 0 else " %d minutes" % (m % 60)))
    a = f(mins)
    w = [f(x) for x in {mins + 15, mins - 15, mins * 2, mins + 30} if x > 0 and x != mins]
    R.shuffle(w)
    return item("A sign shows %s %d km. If you keep a steady %d km/h, about how long will it take to get there?" % (t, d, v), a, w[:3],
                "Time = distance ÷ speed: %d ÷ %d = %s." % (d, v, a))


SIGNCOL = [("green", "an expressway"), ("blue", "a federal or state road"), ("brown", "a tourist attraction"), ("yellow", "a warning of danger ahead"),
           ("orange", "road works"), ("red and white", "an order or prohibition")]


def sign_colour(R, lv):
    t = R.choice(TOWNS)
    col, a = R.choice(SIGNCOL)
    w = [x[1] for x in SIGNCOL if x[1] != a]
    R.shuffle(w)
    what = {"green": "a direction sign to %s" % t, "blue": "a direction sign to %s" % t, "brown": "a sign to a waterfall near %s" % t}.get(col, "a sign near %s" % t)
    return item("You see %s with a mainly %s background. What does the colour usually tell you?" % (what, col), a[0].upper() + a[1:], [x[0].upper() + x[1:] for x in w[:3]],
                "Green: expressways. Blue: other main roads. Brown: tourist places. Yellow diamond: warnings. Orange: road works. Red circle: orders.")


LSTATE = [("red", "Stop and wait behind the stop line"), ("amber", "Stop at the line unless it is unsafe to stop"),
          ("green", "Go if the way is clear"), ("a green right-turn arrow and a red light", "Turn right if the way is clear; others wait"),
          ("not working", "Treat it as an uncontrolled junction and go slowly")]
LWHO = ["You are first in the queue", "You are driving a lorry", "You are about to turn left", "You are going straight ahead", "You are driving behind a bus"]


def light_act(R, lv):
    st, a = R.choice(LSTATE)
    if "arrow" in st and "turn left" in (w0 := R.choice(LWHO)):
        return None
    who = R.choice(LWHO)
    if "arrow" in st:
        who = "You want to turn right"
    w = [x[1] for x in LSTATE if x[1] != a]
    R.shuffle(w)
    return item("%s and the traffic light is %s. What should you do?" % (who, st), a, w[:3], "Green: go if clear. Amber: stop if you safely can. Red: stop. A green arrow: go that way only.")


LINES = [("a broken white line", True, True), ("a double continuous white line", False, False), ("a continuous white line", False, False),
         ("a broken line next to a continuous line on your side", False, False), ("a continuous line next to a broken line on your side", True, True)]
LACTS = [("overtake a slow lorry", 1), ("turn right into a petrol station", 2), ("cross the line to pass a parked van", 1)]


def line_rule(R, lv):
    ln, ov, tr = R.choice(LINES)
    act, kind = R.choice(LACTS)
    ok = ov if kind == 1 else tr
    a = "Yes, if it is safe" if ok else "No"
    w = [x for x in ["Yes, if it is safe", "No", "Only at night", "Only if you sound your horn"] if x != a]
    return item("The centre of the road has %s. May you %s?" % (ln, act), a, w,
                "You may cross a broken line when it is safe. Do not cross a continuous line on your side of the road.")


UNITS = [
    U("regulatory-signs", 1, "Regulatory Signs: BERHENTI, BERI LALUAN, Speed Limits and Prohibitions", "Regulatory Signs",
      "KPP theory test practice on regulatory signs: BERHENTI (STOP) and BERI LALUAN (GIVE WAY), red-ring prohibitory signs, blue mandatory signs and national speed limits, with 1000 questions and answers.",
      "Red ring: must not. Blue circle: must.", "STOP and GIVE WAY, no entry, no stopping and no parking, turn bans, mandatory blue signs and the national speed limits.",
      "Regulatory signs (prohibitory and mandatory), national speed limits and police signals",
      ["<b>Red rings</b> show what you must not do. <b>Blue circles</b> show what you must do.",
       "<b>BERHENTI</b> (STOP) is an octagon; <b>BERI LALUAN</b> (GIVE WAY) is an upside-down triangle.",
       "National speed limits: <b>110 km/h</b> on expressways, <b>90 km/h</b> on federal and state roads, <b>60 km/h</b> in towns, unless signs show a lower limit."],
      [("You are at 68 km/h where the sign shows 60. Are you within the limit?", ["A red ring with 60 means a maximum of 60 km/h", "68 is 8 km/h over"], "No, you are 8 km/h over the limit")],
      ["Rolling through a BERHENTI sign when the road looks empty.", "Mixing up no parking (one line) and no stopping (a cross).", "Driving at 110 km/h on a federal road because the road is clear."],
      [("Do I always have to stop at a BERI LALUAN sign?", "No. You must give way to traffic on the major road, but you may go on without stopping if it is clear."),
       ("What is the speed limit if there is no sign?", "The national speed limit: 110 km/h on expressways, 90 km/h on federal and state roads and 60 km/h in towns and municipal areas.")],
      dict(qa=ORDER_QA, tf=ORDER_TF, topic="regulatory signs"),
      [(14, Q.meaning(ORDER)), (10, Q.action(ORDER)), (8, Q.name(ORDER)), (12, Q.pick(ORDER, ALL)), (6, Q.group_of(ALL)), (6, Q.pair(ORDER)),
       (5, Q.shape), (14, ctx(allowed, GEN)), (20, ctx(speed_scene, GEN)), (12, ctx(road_type, GEN))]),
    U("warning-signs", 2, "Warning Signs: Junctions, Bends, Slopes, Animals and Road Works", "Warning Signs",
      "KPP theory test practice on warning signs: junctions, bends, slopes, slippery roads, children, animals, narrow bridges, railway crossings and road works, with 1000 questions and answers.",
      "Yellow diamonds warn you of a hazard ahead", "Junction and bend warnings, slopes, slippery roads, children, animals, narrow bridges, railway crossings and road works.",
      "Warning signs and the hazards they show",
      ["<b>Yellow diamonds with black symbols warn</b> you of a hazard ahead, so you can slow down in good time.",
       "On junction signs, the <b>thicker line</b> shows the road with priority.",
       "Near schools, housing areas and kampung roads, watch for <b>children and animals</b> on the road."],
      [("A warning sign shows a steep downhill slope. What should you do?", ["It warns of a steep descent", "A lower gear helps control your speed"], "Slow down and use a lower gear")],
      ["Ignoring a warning sign because the hazard is not yet in sight.", "Sounding the horn at pedestrians instead of slowing down.", "Driving onto a narrow bridge while a lorry is crossing towards you."],
      [("Are warning signs orders?", "Most warning signs do not order you to stop, but you must slow down and be ready to deal with the hazard."),
       ("Why are warning signs yellow diamonds?", "The bright yellow and the diamond shape make them easy to see from far away, so you have time to slow down.")],
      dict(qa=WARN_QA, tf=WARN_TF, topic="warning signs"),
      [(16, ctx(Q.meaning(WARN), WCTX)), (12, ctx(Q.action(WARN), WCTX)), (8, ctx(Q.name(WARN), WCTX)), (12, Q.pick(WARN, ALL)), (8, Q.odd_kind(WARN, ALL)), (6, Q.pair(WARN)),
       (5, Q.group_of(ALL)), (14, ctx(hazard, GEN))]),
    U("information-signs-and-toll-plazas", 3, "Information Signs, Direction Signs and Toll Plazas", "Information Signs and Tolls",
      "KPP theory test practice on information and direction signs, expressway signs, tourist signs and toll plazas with Touch 'n Go, SmartTAG and RFID, with 1000 questions and answers.",
      "Green: expressway. Blue: other roads.", "Direction sign colours, information signs such as parking and hospital, and how to use a toll plaza safely.",
      "Information and direction signs and toll plazas",
      ["<b>Rectangles inform.</b> Green signs are for expressways, blue for other roads, brown for tourist places.",
       "Most toll plazas are <b>cashless</b>: pay with a Touch 'n Go card, SmartTAG or RFID, and check your balance before the trip.",
       "Choose your toll lane early and <b>never reverse</b> at a toll plaza."],
      [("You see a green sign with E1 and Ipoh. What kind of road is it?", ["Green direction signs are for expressways"], "An expressway")],
      ["Reversing at a toll plaza after choosing the wrong lane.", "Starting a long trip without checking the card balance.", "Thinking a blue direction sign is for an expressway."],
      [("Can I pay cash at a toll plaza?", "Most toll plazas on the expressways are cashless. Use a Touch 'n Go card, SmartTAG or RFID."),
       ("What does a brown sign mean?", "It shows the way to a tourist attraction, such as a park, museum or historic place.")],
      dict(qa=INFO_QA, tf=INFO_TF, topic="information signs and toll plazas"),
      [(12, Q.name(INFO)), (12, Q.meaning(INFO)), (12, Q.pick(INFO, ALL)), (10, Q.odd_kind(INFO, ALL)), (8, Q.shape), (8, Q.action(INFO)),
       (22, ctx(toll, GEN)), (10, ctx(road_type, GEN)), (20, ctx(tng, GEN)), (14, ctx(eta, GEN)), (14, ctx(sign_colour, GEN))]),
    U("traffic-lights-and-road-markings", 4, "Traffic Lights, Road Markings and Yellow Lines", "Traffic Lights and Road Markings",
      "KPP theory test practice on traffic lights, green arrows, yellow box junctions, centre lines, yellow lines and pedestrian crossings, with 1000 questions.",
      "Green, amber, red, then green", "The light sequence, green arrows, yellow boxes, white centre lines, yellow lines and pedestrian crossings.",
      "Traffic lights, road markings and parking lines",
      ["Lights: <b>green, amber, red</b>, then green. There is no red-and-amber phase.",
       "<b>Single yellow line</b>: no parking. <b>Double yellow lines</b>: no stopping or parking at any time.",
       "Do not enter a <b>yellow box</b> unless your exit is clear, and never cross <b>double continuous white lines</b> to overtake."],
      [("May you stop on double yellow lines to buy a drink?", ["Double yellow lines mean no stopping or parking"], "No")],
      ["Entering a yellow box before the exit is clear.", "Stopping on double yellow lines to drop off a passenger.", "Speeding up when the light turns amber."],
      [("May I stop on a single yellow line to drop off a passenger?", "A brief stop to let a passenger out is allowed if nothing else forbids it. Parking is not."),
       ("Is there a red-and-amber light in Malaysia?", "No. The sequence is green, amber, red, then green again.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="traffic lights and road markings"),
      [(14, Q.lights), (6, Q.sequence), (10, Q.centre), (24, ctx(parking_scene, GEN)), (16, ctx(light_scene, GEN)), (12, ctx(box_scene, GEN)), (22, ctx(light_act, GEN)), (22, ctx(line_rule, GEN))]),
]
