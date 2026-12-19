# -*- coding: utf-8 -*-
"""LTO written exam practice (Philippines), part 2: rules of the road from RA 4136 (drv.py ph rules-of-the-road)."""
import drv
from sci_common import item
from us_dmv import near, cap
import ph_drv_q as Q
import ph_drv_d1 as D1


def U(*a, **k):
    return drv.U("ph", *a, **k)


VEH = ["car", "SUV", "pickup", "van", "jeepney", "taxi", "motorcycle"]


PLACES = ["in Quezon City", "in Cebu City", "in Davao City", "on a provincial road in Iloilo", "in a town in Pampanga", "on a national road in Batangas",
          "in Baguio", "on a rural road in Bohol", "in Cagayan de Oro", "in Makati", "on a coastal road in La Union", "in Bacolod"]


def an(w):
    return ("an " if w[0] in "aeiouAEIOU" or w.startswith(("SUV", "X-ray")) else "a ") + w


def you(R, kinds=VEH):
    return "You are driving %s %s. " % (an(R.choice(kinds)), R.choice(PLACES))


# ================================================================ right of way
ROW_QA = [
    ("Two vehicles reach an intersection without signs or signals at about the same time. Who must give way?", "The driver on the left gives way to the vehicle on the right",
     ["The driver on the right gives way to the vehicle on the left", "The smaller vehicle always gives way", "The driver who sounds the horn first goes first"],
     "Under RA 4136, Section 42, when two vehicles enter an intersection at about the same time, the driver on the left yields to the vehicle on the right."),
    ("You are turning left at an intersection. An oncoming car is going straight. Who has the right of way?", "The oncoming car going straight",
     ["You, because you signaled first", "You, because left turns always have priority", "Whoever has the bigger vehicle"],
     "A driver turning left must give way to vehicles coming from the opposite direction that are in or close to the intersection."),
    ("You are coming out of a private driveway onto a highway. Whom must you give way to?", "All vehicles approaching on the highway",
     ["Only vehicles coming from your left", "Nobody, if you signal", "Only buses and trucks"],
     "A vehicle entering a highway from a private road or driveway must yield to all vehicles on the highway."),
    ("A vehicle is already inside the intersection when you arrive. What should you do?", "Let it finish crossing before you enter",
     ["Enter at the same time, since you are on the right", "Sound your horn so it hurries", "Flash your lights and go"],
     "A vehicle already in the intersection has the right of way over one that has not yet entered."),
    ("An ambulance with its siren on comes up behind you. What should you do?", "Move to the right edge of the road and stop if needed until it passes",
     ["Speed up so you stay ahead of it", "Stop at once in the middle of your lane", "Follow closely behind it to get through traffic"],
     "Give way to police, fire and ambulance vehicles using sirens. Move right and stop if needed, without blocking intersections."),
    ("What must you do at an intersection with a through highway or a STOP sign?", "Stop, then go only when the way is clear",
     ["Slow down and drive through if you are in a hurry", "Sound your horn and go", "Go first if you are on the right"],
     "Before entering a through highway or a STOP intersection, you must come to a full stop and give way."),
    ("Who has the right of way at a pedestrian lane without traffic lights?", "Pedestrians on or about to step onto the lane", ["Vehicles, because they are faster", "Whoever arrives first", "Only children and older people"],
     "Drivers must give way to pedestrians crossing at a pedestrian lane."),
    ("At a roundabout, who has the right of way?", "Vehicles already in the roundabout", ["Vehicles entering the roundabout", "The largest vehicle", "Vehicles coming from the left"],
     "Slow down, give way to vehicles already circling, and enter when there is a safe gap."),
    ("What does having the right of way mean?", "Others should let you go first, but you must still avoid a crash", ["You may go without looking", "You may speed up", "You never have to stop"],
     "Right of way is given by others. If someone does not give it, let them go; avoiding a crash is more important."),
    ("You are on a road that ends at a T-intersection. What should you do?", "Give way to traffic on the through road before turning", ["Go first, because you arrived first", "Turn without slowing down", "Sound the horn and turn"],
     "Traffic on the road that continues has priority over traffic coming from the road that ends."),
    ("A funeral procession is passing through an intersection. What should you do?", "Wait and let the procession pass", ["Cut through the line of cars", "Sound your horn to make them hurry", "Overtake the procession at the intersection"],
     "Be patient and courteous with processions; do not cut into the line."),
    ("A school bus or school service has stopped to let children off. What should you do?", "Slow down and be ready to stop, as children may cross",
     ["Speed up to pass it quickly", "Sound your horn to warn the children", "Overtake it on the right shoulder"],
     "Children getting off a vehicle may run across the road without looking."),
]
ROW_TF = [
    "when two vehicles reach an intersection without signs at the same time, the vehicle coming from the [right|left|rear|opposite side] goes first",
    "a driver turning left yields to vehicles coming from the [opposite direction|rear|right side only|left side only]",
    "a vehicle coming out of a driveway yields to vehicles [on the highway|parked nearby|behind it|on the sidewalk]",
    "a vehicle already inside the intersection has the [right of way|duty to stop|duty to reverse|duty to sound the horn]",
    "drivers must give way to ambulances, fire trucks and police vehicles using [sirens|hazard lights only|headlights only|their horns only]",
    "when an emergency vehicle comes, you should move to the [right|left|center|nearest intersection]",
    "pedestrians on a pedestrian lane have the [right of way|duty to wait|duty to run|lowest priority]",
    "at a roundabout, give way to vehicles [already in it|waiting to enter|behind you|parked nearby]",
    "before entering a through highway you must [stop|speed up|sound your horn|flash your lights]",
    "the right-of-way rules are in Section 42 of [RA 4136|RA 10054|RA 8750|RA 10913]",
    "near a stopped school service you should watch for [children crossing|cattle|falling rocks|trains]",
    ("right of way is given by others, not taken", "right of way means you may go without looking"),
    ("you must not block an intersection when traffic ahead is stopped", "you may stop in the middle of an intersection to wait for a gap"),
]

ROW_SIT = [
    ("You reach an intersection with no signs at the same time as a tricycle coming from your right.", "Give way to the tricycle on your right"),
    ("You reach an intersection with no signs at the same time as a car coming from your left.", "Go first, as the car on your left should give way"),
    ("You want to turn left, and an oncoming jeepney is close to the intersection.", "Wait for the jeepney to pass, then turn"),
    ("You are leaving a gas station driveway, and a bus is coming along the highway.", "Wait for the bus to pass, then enter the highway"),
    ("A fire truck with its siren on is coming toward the intersection you are entering.", "Stop before the intersection and let the fire truck through"),
    ("A car is already crossing the intersection from the street on your right.", "Let it finish crossing, then go"),
    ("Two children are stepping onto the pedestrian lane ahead.", "Stop and let the children cross"),
    ("You are about to enter a roundabout and a car is already circling toward you.", "Give way to the car in the roundabout, then enter"),
    ("A police car behind you has its siren and lights on.", "Move to the right and stop if needed to let it pass"),
    ("Your road ends at a T-intersection with a busy national road.", "Give way to traffic on the national road, then turn"),
    ("You come out of a mall parking exit onto the main road, and a jeepney is coming.", "Wait for the jeepney to pass, then enter the road"),
    ("You want to turn left, and an oncoming motorcycle is just entering the intersection.", "Wait for the motorcycle to pass, then turn"),
    ("You reach an intersection with no signs at the same time as a jeepney coming from your left.", "Go first, as the jeepney on your left should give way"),
    ("An ambulance with its siren on is behind you at a red light.", "Move aside carefully if you can, without going through on red unless an enforcer directs you"),
    ("A traffic enforcer at a busy intersection signals you to stop, although your light is green.", "Stop, as the enforcer directs"),
    ("A funeral procession is crossing the intersection in front of you.", "Wait until the whole procession has passed"),
    ("A school service van has stopped on the other side of the road and children are getting off.", "Slow down and be ready to stop for children crossing"),
    ("You reach a STOP sign, and the cross road looks empty.", "Stop completely, look both ways, then go when it is clear"),
    ("You reach a GIVE WAY sign, and a car on the main road is close.", "Slow down or stop and let the car pass"),
    ("A blind person with a white cane is waiting at the corner you want to turn into.", "Stop and let the person cross"),
]


def row_sit(R, lv):
    s, a = R.choice(ROW_SIT)
    w = near(R, [x[1] for x in ROW_SIT if x[1] != a] + ["Sound the horn and go first", "Speed up to cross before the other vehicle"], a)
    return item(you(R) + s + " What should you do?", a, w,
                "Give way as RA 4136 requires: to the vehicle on your right at the same time, to oncoming traffic when turning left, "
                "to highway traffic when leaving a driveway, and to emergency vehicles and pedestrians.")


def who_first(R, lv):
    a_ = R.choice(["car", "tricycle", "jeepney", "motorcycle", "van", "pickup"])
    b_ = R.choice([x for x in ["car", "tricycle", "jeepney", "motorcycle", "van", "pickup"] if x != a_])
    if R.random() < 0.5:
        return item("At an intersection without signs, a %s comes from the left and a %s from the right at the same time. Which should go first?" % (a_, b_),
                    "The %s from the right" % b_, ["The %s from the left" % a_, "Whichever is bigger", "Whichever sounds its horn first"],
                    "When two vehicles arrive at about the same time, the driver on the left yields to the vehicle on the right.")
    return item("A %s is turning left at an intersection. An oncoming %s is going straight through. Which should go first?" % (a_, b_),
                "The oncoming %s going straight" % b_, ["The %s turning left" % a_, "Whichever is bigger", "Whichever arrived second"],
                "A driver turning left must give way to oncoming vehicles in or close to the intersection.")


# ================================================================ speed and following distance
SPEED_QA = [
    ("Under RA 4136, what is the speed limit for cars on open country roads with no blind corners and few houses?", "80 km/h",
     ["50 km/h", "100 km/h", "120 km/h"], "RA 4136, Section 35 sets 80 km/h for passenger cars and motorcycles on open country roads, and 50 km/h for trucks and buses."),
    ("Under RA 4136, what is the speed limit for trucks and buses on open country roads?", "50 km/h", ["80 km/h", "30 km/h", "100 km/h"],
     "Trucks and buses are limited to 50 km/h on open country roads."),
    ("What is the speed limit for cars on through streets or boulevards that are clear of traffic?", "40 km/h", ["20 km/h", "60 km/h", "80 km/h"],
     "Cars may go up to 40 km/h on designated through streets or boulevards clear of traffic; trucks and buses up to 30 km/h."),
    ("What is the speed limit on city and municipal streets with light traffic?", "30 km/h", ["40 km/h", "50 km/h", "60 km/h"],
     "On city and municipal streets with light traffic that are not through streets, the limit is 30 km/h for all vehicles."),
    ("What is the speed limit on crowded streets, in school zones and at blind corners?", "20 km/h", ["30 km/h", "40 km/h", "10 km/h"],
     "Through crowded streets, near blind corners, past school zones and past stationary vehicles, the limit is 20 km/h."),
    ("What is the usual maximum speed for cars on expressways?", "100 km/h", ["80 km/h", "120 km/h", "60 km/h"],
     "Expressway rules usually allow cars up to 100 km/h, with lower limits for trucks and buses. Always follow the posted signs."),
    ("What is the usual minimum speed on expressways?", "60 km/h", ["20 km/h", "40 km/h", "80 km/h"],
     "Driving too slowly on an expressway is dangerous. The usual minimum is 60 km/h unless traffic or signs require slower."),
    ("How much distance should you keep from the vehicle in front in good conditions?", "At least a three-second gap",
     ["About one car length at any speed", "Half a second", "As close as possible so others cannot cut in"],
     "Pick a fixed object; when the vehicle ahead passes it, count three seconds. Keep more in rain or at night."),
    ("What should you do with your following distance in heavy rain?", "Make it longer, at least double", ["Make it shorter so you can see the tail lights", "Keep it the same", "Follow a truck closely"],
     "Wet roads need longer stopping distances, and you see less in heavy rain."),
    ("What is the safest speed?", "A speed that lets you stop safely within the distance you can see clear ahead",
     ["Always the posted maximum", "The speed of the fastest car around you", "Whatever speed gets you there on time"],
     "The speed limit is the most you may drive in good conditions. Slow down for rain, curves, traffic and poor light."),
    ("What does stopping distance include?", "The distance you travel while reacting plus the distance you need to brake",
     ["Only the braking distance", "Only the reaction distance", "Only the length of your car"],
     "Stopping distance = reaction distance + braking distance. Both grow as your speed rises."),
    ("What happens to your braking distance when your speed doubles?", "It becomes about four times longer", ["It stays the same", "It doubles exactly", "It becomes half as long"],
     "Braking distance grows with the square of your speed."),
    ("What should you do if you are being tailgated?", "Keep a steady speed and let the driver pass when it is safe",
     ["Brake suddenly to teach the driver a lesson", "Speed up to get away", "Stop on the road"],
     "Increase the gap in front of you so you have room to slow gradually, and let the tailgater pass."),
]
SPEED_TF = [
    "the speed limit for cars on open country roads under RA 4136 is [80|60|100|120] km/h",
    "the speed limit for trucks and buses on open country roads under RA 4136 is [50|80|30|100] km/h",
    "the speed limit for cars on clear through streets and boulevards is [40|20|60|80] km/h",
    "the speed limit on city and municipal streets with light traffic is [30|40|50|60] km/h",
    "the speed limit in crowded streets and school zones is [20|30|40|10] km/h",
    "the usual maximum speed for cars on expressways is [100|80|120|60] km/h",
    "the usual minimum speed on expressways is [60|20|40|80] km/h",
    "the speed limits in RA 4136 are found in Section [35|42|44|47]",
    "a safe following distance in good conditions is at least [three seconds|half a second|one car length|one meter]",
    "in heavy rain you should make your following distance [longer|shorter|zero|the same]",
    "when your speed doubles, your braking distance becomes about [four times|twice|half|the same]",
    "stopping distance is reaction distance plus [braking distance|car length|lane width|tire size]",
    ("the posted limit is the most you may drive in good conditions", "the posted limit is the speed you must always drive at"),
    ("passing a stationary vehicle calls for a slower speed", "passing a stationary vehicle calls for a faster speed"),
]

ROADS = [("an open country road with no blind corners and few houses", 80, 50), ("a clear through street or boulevard", 40, 30),
         ("a city street with light traffic", 30, 30), ("a crowded street in a market area", 20, 20), ("a road past a school zone", 20, 20),
         ("a road near a blind corner", 20, 20)]


def limit(R, lv):
    road, car, truck = R.choice(ROADS)
    big = R.random() < 0.4
    v = truck if big else car
    who = R.choice(["truck", "bus"]) if big else R.choice(["car", "motorcycle", "SUV", "van"])
    w = [x for x in sorted({20, 30, 40, 50, 60, 80, 100} - {v})]
    w = sorted(w, key=lambda x: abs(x - v))[:3]
    return item("Under RA 4136, what is the maximum speed for a %s on %s, if no other limit is posted?" % (who, road), "%d km/h" % v, ["%d km/h" % x for x in w],
                "RA 4136, Section 35: open country roads 80 km/h (trucks and buses 50), clear through streets 40 (30), city streets with light traffic 30, "
                "crowded streets, school zones and blind corners 20.")


def gap(R, lv):
    sec = R.choice([1, 2, 3, 4, 5])
    cond = R.choice([("in good weather", 3), ("in heavy rain", 6), ("at night on an unlit road", 6), ("behind a large truck", 4)])
    ok = sec >= cond[1]
    a = "Yes, the gap is long enough" if ok else "No, you should drop back"
    w = [x for x in ["Yes, the gap is long enough", "No, you should drop back", "Yes, but only if you sound your horn", "No, you should overtake at once"] if x != a]
    return item(you(R) + "You are %s. The vehicle ahead passes a post, and you reach the same post %d second%s later. Is your following distance safe?" % (cond[0], sec, "" if sec == 1 else "s"),
                a, w, "Keep at least three seconds in good conditions, and more in rain, at night or behind large vehicles that block your view.")


def over(R, lv):
    v = R.choice([20, 30, 40, 60, 80, 100])
    o = R.choice([5, 10, 15, 20, 30])
    w = sorted({o + 5, o + 10, o + 20, v} - {o})[:3]
    return item("The limit is %d km/h and your speedometer shows %d km/h. How far over the limit are you?" % (v, v + o), "%d km/h" % o, ["%d km/h" % x for x in w],
                "%d − %d = %d km/h. Over-speeding is a traffic violation." % (v + o, v, o))


COND = ["heavy rain is falling", "the road is flooded at the edges", "thick fog covers the mountain road", "it is night and the road has no lights",
        "children are walking home from school", "carabao are grazing beside the road", "the road is wet after a storm", "you are driving into a sharp curve"]


def slower(R, lv):
    v = R.choice([30, 40, 60, 80, 100])
    c = R.choice(COND)
    return item(you(R) + "The posted limit is %d km/h and %s. What speed should you drive?" % (v, c), "Slower than %d km/h, at a speed that suits the conditions" % v,
                ["Exactly %d km/h, the posted limit" % v, "A little over %d km/h to get through quickly" % v, "As slow as 5 km/h with the hazard lights on"],
                "The posted limit is for good conditions. Slow down whenever you cannot see far or the road is slippery.")


# ================================================================ overtaking, lanes and expressways
PASS_QA = [
    ("On which side should you normally overtake another vehicle?", "On the left", ["On the right", "On the shoulder", "On either side"],
     "RA 4136 says overtaking is done on the left. Keep right when you are not overtaking."),
    ("When may you overtake on the right?", "When the vehicle ahead is turning left, or on a road with two or more lanes in your direction",
     ["Whenever the left lane is busy", "On any two-lane road", "Never, even on a multilane road"],
     "Section 40 allows overtaking on the right only in these cases, and only when it is safe."),
    ("What should you do when another vehicle is overtaking you?", "Keep to the right and do not speed up",
     ["Speed up to stop it from passing", "Move to the left to block it", "Brake hard to let it pass quickly"],
     "The driver being overtaken must give way to the right and must not increase speed until the other vehicle has passed."),
    ("Where must you not overtake?", "On a curve or near the crest of a hill where you cannot see ahead",
     ["On a straight road with a broken white center line", "On a road with two lanes in your direction", "On an expressway in the left lane"],
     "Do not overtake where your view is blocked, at intersections, at railway crossings or near men-working signs."),
    ("May you overtake at an intersection?", "No, unless a traffic enforcer directs you to", ["Yes, if you are in a hurry", "Yes, on the right shoulder", "Yes, if you sound your horn"],
     "Vehicles may turn across your path at an intersection, so overtaking there is not allowed."),
    ("May you overtake at a railway crossing?", "No, never", ["Yes, if no train is in sight", "Yes, on the left", "Yes, at night only"],
     "Overtaking at a railway grade crossing is not allowed."),
    ("Before overtaking, what must you check?", "That the road ahead is clear for a long enough distance, and your mirrors and blind spot",
     ["Only that your horn works", "Only the vehicle behind you", "Only the speed limit sign"],
     "You need enough clear road to pass and return to your lane safely without forcing oncoming vehicles to swerve."),
    ("Which lane should you normally use on a multilane road?", "The right lane, using the left lane to overtake", ["The left lane at all times", "The center line", "The shoulder"],
     "Keep right, except to overtake. Slower vehicles should use the right lanes."),
    ("Which vehicles are not allowed on expressways?", "Tricycles, bicycles and motorcycles below the allowed engine size", ["Buses", "Private cars", "Delivery vans"],
     "Expressway rules ban slow vehicles. Motorcycles are allowed only if their engine size meets the rule for that expressway."),
    ("What should you do if you miss your exit on an expressway?", "Go on to the next exit", ["Reverse along the shoulder", "Make a U-turn across the median", "Stop and wait on the shoulder"],
     "Reversing or making a U-turn on an expressway is extremely dangerous and is not allowed."),
    ("What is the road shoulder of an expressway for?", "Emergencies only, such as a breakdown", ["Overtaking slow cars", "Picking up passengers", "Waiting for traffic to clear"],
     "Do not drive, overtake or stop on the shoulder except in an emergency."),
    ("How should you join an expressway from an entrance ramp?", "Speed up on the ramp, signal, and merge into a safe gap", ["Stop at the end of the ramp", "Drive onto the shoulder first", "Merge slowly without signaling"],
     "Use the ramp to reach a speed close to the traffic, then merge smoothly into a gap."),
    ("When may you change lanes?", "After signaling and checking mirrors and blind spots, when it is safe", ["Whenever you want, without signaling", "Only on curves", "Only at intersections"],
     "Lane changes must be signaled early and made only when there is room."),
]
PASS_TF = [
    "you should normally overtake on the [left|right|shoulder|sidewalk]",
    "a driver being overtaken must not [increase speed|keep right|stay in lane|use mirrors]",
    "a driver being overtaken should give way to the [right|left|front|shoulder]",
    "you may overtake on the right when the vehicle ahead is [turning left|turning right|a bus|going straight]",
    "overtaking is not allowed near the crest of a [hill|river|park|plaza]",
    "overtaking is not allowed at a [railway crossing|straight road with broken white lines|multilane road|expressway]",
    "on a multilane road, keep [right|left|in the center|on the shoulder] except to overtake",
    "on an expressway, [tricycles|private cars|buses|vans] are not allowed",
    "the shoulder of an expressway is for [emergencies only|overtaking|loading passengers|slow driving]",
    "if you miss your expressway exit, you should go on to the [next exit|shoulder|median|toll booth]",
    "before changing lanes you should check your mirrors and [blind spot|radio|horn|fuel gauge]",
    "the overtaking rules are in Sections 39 to 41 of [RA 4136|RA 10586|RA 11229|RA 10054]",
    ("you must finish overtaking without forcing oncoming vehicles to swerve", "you may overtake if oncoming vehicles can swerve onto the shoulder"),
    ("reversing on an expressway is not allowed", "reversing on an expressway is allowed if you missed your exit"),
]

PASS_SIT = [("on a straight road with a broken white center line and no oncoming traffic", True),
            ("on a curve where you cannot see oncoming traffic", False), ("near the top of a hill", False),
            ("with a solid yellow line on your side", False), ("at an intersection", False), ("at a railway crossing", False),
            ("between two MEN WORKING signs", False), ("on a long straight road with a passing lane in your direction", True),
            ("just before a pedestrian lane where a car has stopped", False), ("on a bridge with a NO OVERTAKING sign", False)]


def ctx(f):
    def g(R, lv):
        it = f(R, lv)
        if not it:
            return None
        it["q"] = "This happens %s. " % R.choice(PLACES) + it["q"]
        return it
    return g


def can_pass(R, lv):
    w_, ok = R.choice(PASS_SIT)
    slow = R.choice(["a slow farm truck", "a tricycle", "a loaded jeepney", "a slow bus", "a delivery truck", "a kuliglig (hand tractor)"])
    a = "Yes, if it is safe and you can see far enough ahead" if ok else "No, wait until it is safe and legal to overtake"
    w = [x for x in ["Yes, if it is safe and you can see far enough ahead", "No, wait until it is safe and legal to overtake",
                     "Yes, as long as you sound your horn first", "Yes, because slow vehicles must always be overtaken"] if x != a]
    return item(you(R, ["car", "SUV", "van", "pickup"]) + "You are behind %s %s. May you overtake?" % (slow, w_), a, w,
                "Overtake only where you can see far enough ahead and the law allows it: not on curves or hilltops, at intersections or railway crossings, "
                "across a solid yellow line, or near pedestrian lanes.")


EXP = [("You have missed your exit.", "Drive on to the next exit"), ("Your car has a flat tire.", "Move onto the shoulder, turn on the hazard lights and set up your early warning device"),
       ("You want to overtake a slow truck.", "Use the left lane, then return to the right"), ("Traffic is light and you are not overtaking.", "Keep to the right lanes"),
       ("You feel very sleepy.", "Leave at the next exit or rest area and take a break"),
       ("A friend on a tricycle wants to follow you.", "Tell them tricycles are not allowed on the expressway"),
       ("You are joining from the entrance ramp.", "Speed up on the ramp and merge into a safe gap"),
       ("Traffic in your lane has stopped because of a crash ahead.", "Slow down early, turn on the hazard lights and keep a gap")]


def expressway(R, lv):
    s, a = R.choice(EXP)
    w = near(R, [x[1] for x in EXP if x[1] != a] + ["Reverse along the shoulder", "Make a U-turn through the median"], a)
    xw = R.choice(["NLEX", "SLEX", "the Skyway", "TPLEX", "CALAX", "the STAR Tollway", "CAVITEX", "SCTEX", "the Cebu-Cordova Link Expressway"])
    return item("You are driving %s on %s. %s What should you do?" % (an(R.choice(["car", "SUV", "van", "pickup"])), xw, s), a, w,
                "Expressways are for fast traffic: no stopping except in emergencies, no reversing or U-turns, keep right except to overtake.")


def being_passed(R, lv):
    v = R.choice(["A bus", "A car", "A motorcycle", "An SUV", "A van"])
    x = R.choice(["is overtaking you on a two-lane road", "has started to pass you and an oncoming truck appears", "signals and starts to overtake you on a straight road"])
    a = "Keep right and do not speed up"
    w = ["Speed up so it cannot pass", "Move left to block it", "Brake hard in front of it"]
    return item(you(R, ["car", "jeepney", "van", "pickup"]) + "%s %s. What should you do?" % (v, x), a, w,
                "When you are being overtaken, give way to the right and do not increase your speed until the other vehicle has passed.")


# ================================================================ turning and parking
PARK_QA = [
    ("How should you make a right turn?", "Keep as close as practicable to the right edge of the road", ["Swing wide into the left lane first", "Turn from the center lane", "Turn from the lane nearest the median"],
     "Section 45: approach and make a right turn close to the right-hand curb or edge."),
    ("From which lane should you make a left turn on a two-way road?", "The lane nearest the center line", ["The right lane", "The shoulder", "Any lane, if you signal"],
     "Move into the lane nearest the center line, then turn when the way is clear."),
    ("When should you signal before turning or changing lanes?", "Well before the turn, so others know what you will do", ["Only as you start turning", "After the turn", "Only if a traffic enforcer is watching"],
     "Signal early with your lights or hand, and keep signaling until you start the turn."),
    ("Where may you make a U-turn?", "Only where it is allowed and safe, such as at a U-turn slot", ["Anywhere you want if you signal", "On a curve or near a hilltop", "Across a solid yellow line"],
     "Never make a U-turn where a sign forbids it, on curves, near hilltops or where you cannot see far."),
    ("How far from a fire hydrant must you park?", "At least 4 meters", ["At least 1 meter", "At least 50 meters", "You may park right next to it"],
     "Section 47 forbids parking within 4 meters of a fire hydrant, so firefighters can reach it."),
    ("How far from an intersection must you park?", "At least 6 meters", ["At least 1 meter", "At least 20 meters", "You may park at the corner"],
     "Do not park within 6 meters of an intersection; parked cars there block the view of turning drivers."),
    ("How far from the driveway entrance of a fire station must you park?", "At least 4 meters", ["At least 1 meter", "At least 40 meters", "You may park in front of it"],
     "Fire trucks must be able to leave at any time."),
    ("Which of these is a place where parking is not allowed?", "On a pedestrian lane", ["In a marked parking slot", "In your own garage", "In a mall parking area"],
     "Section 47 forbids parking in an intersection, on a crosswalk, on a sidewalk and in front of a private driveway."),
    ("What is double parking?", "Parking on the road side of a vehicle already stopped or parked at the curb", ["Parking in two slots at a mall", "Parking for two hours", "Parking with two wheels on the sidewalk"],
     "Double parking blocks a lane and is not allowed."),
    ("Before you leave your parked car, what should you do?", "Stop the engine, set the parking brake and take the key", ["Leave the engine running for a quick errand", "Leave the car in neutral", "Leave the key in the ignition"],
     "An unattended vehicle must be secured so it cannot roll or be driven away."),
    ("You park facing downhill next to a curb. Which way should you turn the front wheels?", "Toward the curb", ["Away from the curb", "Straight ahead", "It does not matter"],
     "If the brakes fail, the wheels will roll into the curb instead of into traffic."),
    ("When you open a car door on the road side, what should you check first?", "That no vehicle, motorcycle or bicycle is coming", ["Nothing, if you are quick", "Only the vehicle in front", "Only for pedestrians on the sidewalk"],
     "Opening a door into a rider is a common cause of crashes. Look in the mirror and over your shoulder."),
    ("Where should a jeepney stop to pick up passengers?", "Only at a loading and unloading zone, close to the curb", ["In the middle of the intersection", "On a pedestrian lane", "In the left lane"],
     "Stopping anywhere for passengers blocks traffic and puts people at risk."),
]
PARK_TF = [
    "a right turn should be made as close as practicable to the right [edge of the road|center line|median|shoulder of the other side]",
    "a left turn should be made from the lane nearest the [center line|right curb|shoulder|sidewalk]",
    "you must not park within [4|1|10|20] meters of a fire hydrant",
    "you must not park within [6|2|1|30] meters of an intersection",
    "you must not park within 4 meters of the driveway entrance of a [fire station|bakery|school|church]",
    "parking on the road side of another stopped vehicle is called [double parking|parallel parking|angle parking|reverse parking]",
    "parking on a [sidewalk|marked parking slot|garage|mall parking area] is not allowed",
    "when parking downhill next to a curb, turn your front wheels [toward the curb|away from the curb|straight|either way]",
    "before leaving your car you should set the [parking brake|hazard lights only|radio|air conditioner]",
    "U-turns are not allowed on [curves|U-turn slots|wide straight roads with a U-turn sign|turnarounds]",
    "the parking rules in RA 4136 are found in Section [47|35|42|44]",
    "you should signal [well before|after|only during|instead of] a turn",
    ("you must not park in front of a private driveway", "you may park in front of a private driveway for a short time"),
    ("public utility vehicles should load passengers only at loading zones", "public utility vehicles may load passengers anywhere if they are quick"),
]

SPOTS = [("right next to a fire hydrant", False), ("5 meters from a fire hydrant", True), ("3 meters from a fire hydrant", False),
         ("at the corner of an intersection", False), ("8 meters from an intersection", True), ("4 meters from an intersection", False),
         ("on a pedestrian lane", False), ("on the sidewalk", False), ("in front of a neighbor's driveway", False),
         ("in a marked parking slot", True), ("next to a car already parked at the curb, on its road side", False),
         ("in front of a fire station's driveway", False), ("under a NO PARKING sign", False), ("on a bridge", False)]


DIST = [("a fire hydrant", 4), ("the driveway entrance of a fire station", 4), ("an intersection", 6)]


def park_dist(R, lv):
    what, need = R.choice(DIST)
    d = R.choice([1, 2, 3, 4, 5, 6, 7, 8, 10, 12])
    ok = d >= need
    a = "Yes, you are far enough away" if ok else "No, you are too close"
    w = [x for x in ["Yes, you are far enough away", "No, you are too close", "Yes, if you stay in the car", "Only for ten minutes"] if x != a]
    return item(you(R, ["car", "SUV", "van", "pickup", "motorcycle"]) + "You want to park %d meters from %s. Is it allowed?" % (d, what), a, w,
                "Section 47 of RA 4136: do not park within 4 meters of a fire hydrant or a fire station driveway, or within 6 meters of an intersection.")


def park(R, lv):
    s, ok = R.choice(SPOTS)
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only for ten minutes", "Only with the hazard lights on"] if x != a]
    return item(you(R, ["car", "SUV", "van", "pickup"]) + "May you park %s?" % s, a, w,
                "Section 47 of RA 4136: do not park in an intersection, on a crosswalk or sidewalk, within 6 meters of an intersection, within 4 meters of a fire hydrant "
                "or a fire station driveway, in front of a private driveway, or on the road side of another parked vehicle.")


TURN = [("turn right at an intersection", "Signal early and turn close to the right edge of the road"),
        ("turn left on a two-way road", "Signal early, move to the lane nearest the center line, and turn when oncoming traffic is clear"),
        ("make a U-turn on a road with a U-turn slot ahead", "Signal, go to the U-turn slot, and turn when the way is clear"),
        ("turn right where a bicycle lane runs along the curb", "Check for cyclists, let them go first, then turn"),
        ("turn left from a one-way street", "Signal and turn from the lane nearest the left side of the one-way street"),
        ("turn into a side street where people are crossing", "Give way to the pedestrians, then turn")]


def turn(R, lv):
    s, a = R.choice(TURN)
    w = near(R, [x[1] for x in TURN if x[1] != a] + ["Turn from any lane without signaling", "Swing wide into the opposite lane first"], a)
    return item(you(R) + "You want to %s. What should you do?" % s, a, w,
                "Signal well before turning, turn right close to the right edge, turn left from the lane nearest the center (or the left side of a one-way street), "
                "and give way to pedestrians and cyclists.")


def hill(R, lv):
    d = R.choice(["downhill", "uphill"])
    c = R.choice(["with a curb", "with no curb"])
    if d == "downhill":
        a = "Toward the curb" if c == "with a curb" else "Toward the edge of the road"
    else:
        a = "Away from the curb" if c == "with a curb" else "Toward the edge of the road"
    w = [x for x in ["Toward the curb", "Away from the curb", "Toward the edge of the road", "Straight ahead"] if x != a]
    return item(you(R, ["car", "SUV", "van", "pickup"]) + "You park %s on a street %s. Which way should you turn your front wheels?" % (d, c), a, w,
                "Turn the wheels so that if the car rolls, it goes into the curb or off the road, not into traffic. Also set the parking brake.")


UNITS = [
    U("right-of-way-and-intersections", 1, "Right of Way: Intersections, Emergency Vehicles and Pedestrians", "Right of Way",
      "LTO written exam practice on right of way under RA 4136 in the Philippines: intersections, vehicles from the right, left turns, driveways, emergency vehicles and pedestrian lanes, with answers.",
      "At the same time, the driver on the left gives way", "Vehicles from the right, left turns across traffic, driveways, through highways, roundabouts, emergency vehicles, pedestrians and processions.",
      "Right of way at intersections (RA 4136, Sections 42 and 43)",
      ["When two vehicles reach an intersection at about the same time, the driver on the <b>left</b> gives way to the vehicle on the <b>right</b>.",
       "A driver turning <b>left</b> gives way to oncoming traffic. A vehicle leaving a <b>driveway</b> gives way to all traffic on the highway.",
       "Give way to <b>emergency vehicles</b> with sirens (move right) and to <b>pedestrians</b> at pedestrian lanes."],
      [("You and a tricycle from your right reach an intersection without signs at the same time. Who goes first?",
        ["At the same time, the driver on the left yields", "You are on the tricycle's left"], "The tricycle goes first")],
      ["Thinking the bigger vehicle always has the right of way.", "Turning left in front of an oncoming vehicle.", "Pulling out of a driveway without waiting for highway traffic."],
      [("Where are the right-of-way rules?", "They are in Section 42 of RA 4136, the Land Transportation and Traffic Code, and Section 43 covers through highways and stop intersections."),
       ("What if the other driver does not give way?", "Let them go. Right of way is given, not taken, and avoiding a crash comes first.")],
      dict(qa=ROW_QA, tf=ROW_TF, topic="right of way"),
      [(36, row_sit), (24, ctx(who_first)), (30, Q.scene), (10, Q.meaning(["stop", "give-way", "left-turner-give-way", "stop-ahead", "roundabout", "t-junction", "side-road", "crossroad"])), (12, D1.ped)]),
    U("speed-limits-and-following-distance", 2, "Speed Limits, Safe Speed and Following Distance", "Speed and Following Distance",
      "LTO written exam practice on speed limits in the Philippines (RA 4136, Section 35 and expressways), safe speed for conditions, stopping distance and the three-second rule, with answers.",
      "80, 40, 30, 20: know the RA 4136 speed limits", "Open country roads, through streets, city streets, crowded streets and school zones, expressways, safe speed and following distance.",
      "Speed limits (RA 4136, Section 35) and safe following distance",
      ["RA 4136 limits for cars: <b>80 km/h</b> on open country roads, <b>40</b> on clear through streets, <b>30</b> on city streets with light traffic, <b>20</b> in crowded streets and school zones. Trucks and buses: 50 and 30 on the first two.",
       "On expressways cars usually may go up to <b>100 km/h</b>, with a minimum of <b>60 km/h</b>. Always follow the posted signs.",
       "Keep at least a <b>three-second</b> gap, and more in rain or at night. Braking distance grows about <b>four times</b> when speed doubles."],
      [("You drive a car on a crowded market street with no posted limit. What is the limit?",
        ["Crowded streets fall in the slowest group of Section 35", "That limit is 20 km/h for all vehicles"], "20 km/h")],
      ["Driving at the posted limit in heavy rain.", "Following a truck closely to keep others from cutting in.", "Forgetting the lower limits for trucks and buses."],
      [("Do cities set their own speed limits?", "Yes. Local governments may post lower limits on their roads. The posted sign always applies."),
       ("Is it legal to drive slowly in the left lane?", "Slow vehicles should keep right. On expressways, driving below the minimum speed is also a violation.")],
      dict(qa=SPEED_QA, tf=SPEED_TF, topic="speed limits"),
      [(30, limit), (20, gap), (16, over), (22, slower), (14, Q.speed)]),
    U("overtaking-lanes-and-expressways", 3, "Overtaking, Lane Use and Expressways", "Overtaking and Expressways",
      "LTO written exam practice on overtaking and lane use under RA 4136 in the Philippines: overtaking on the left, when you may pass on the right, no-overtaking places, and expressway rules, with answers.",
      "Overtake on the left; keep right otherwise", "Overtaking on the left, passing on the right, curves, hills, intersections and railway crossings, being overtaken, lane changes and expressway rules.",
      "Overtaking and lane use (RA 4136, Sections 39 to 41) and expressway rules",
      ["Overtake on the <b>left</b>. You may pass on the right only when the vehicle ahead is turning left, or where there are two or more lanes in your direction.",
       "Do not overtake on <b>curves</b>, near <b>hilltops</b>, at <b>intersections</b> or <b>railway crossings</b>, or across a solid yellow line. When you are being overtaken, keep right and <b>do not speed up</b>.",
       "On <b>expressways</b>, keep right except to overtake, never reverse or make U-turns, and use the shoulder only in emergencies. Tricycles and bicycles are not allowed."],
      [("A jeepney ahead has signaled and stopped to turn left. The right side of the road is wide and clear. May you go past on its right?",
        ["Passing on the right is allowed when the vehicle ahead is turning left", "The road must be wide enough and clear"], "Yes, carefully")],
      ["Overtaking on a curve or near the top of a hill.", "Speeding up when someone is overtaking you.", "Reversing on the expressway shoulder after missing an exit."],
      [("Can motorcycles use expressways?", "Only motorcycles that meet the engine size set for that expressway may enter. Small motorcycles, tricycles and bicycles are not allowed."),
       ("What is a passing lane?", "An extra lane on some uphill or long roads where slower vehicles keep right so others can overtake safely.")],
      dict(qa=PASS_QA, tf=PASS_TF, topic="overtaking and lane use"),
      [(34, can_pass), (24, expressway), (12, being_passed), (14, Q.centre), (10, Q.lane_line), (12, Q.lane_pic)]),
    U("turning-and-parking", 4, "Turning, U-Turns and Parking Rules", "Turning and Parking",
      "LTO written exam practice on turning and parking under RA 4136 in the Philippines: right and left turns, U-turns, no-parking places, fire hydrant and intersection distances, and parking on hills, with answers.",
      "Hydrant 4 m, intersection 6 m: keep clear", "Right and left turns, signaling, U-turns, no-parking places, distances from hydrants and intersections, double parking and parking on hills.",
      "Turning (RA 4136, Section 45) and parking (Section 47)",
      ["Turn <b>right</b> close to the right edge of the road. Turn <b>left</b> from the lane nearest the center line. Signal <b>well before</b> you turn.",
       "Do not park within <b>4 meters</b> of a fire hydrant or a fire station driveway, within <b>6 meters</b> of an intersection, on a pedestrian lane or sidewalk, or in front of a driveway.",
       "No <b>double parking</b>. When you leave the car, stop the engine, set the <b>parking brake</b> and turn the wheels toward the curb on a downhill slope."],
      [("You want to park 3 meters from a fire hydrant on a quiet street. Is it allowed?",
        ["The rule is at least 4 meters from a hydrant", "3 meters is less than 4 meters"], "No, park farther away")],
      ["Swinging wide into another lane before a right turn.", "Parking near a corner where you block the view of turning drivers.", "Double parking for a quick errand."],
      [("Can I be towed for illegal parking?", "Yes. Many cities tow or clamp illegally parked vehicles in addition to the fine."),
       ("Are the parking distances the same everywhere?", "RA 4136 sets the minimum distances nationwide. Cities may post stricter rules, such as no parking on whole streets.")],
      dict(qa=PARK_QA, tf=PARK_TF, topic="turning and parking"),
      [(30, park), (24, park_dist), (18, turn), (16, hill), (10, Q.meaning(["no-parking", "no-stopping", "no-loading", "loading-zone", "parking", "no-u-turn", "no-left-turn", "no-right-turn"]))]),
]
