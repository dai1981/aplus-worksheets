# -*- coding: utf-8 -*-
"""FRSC driver's licence test practice, part 2: right of way and junctions, speed and following distance,
overtaking, lanes and expressways, stopping, parking and turning (drv.py ng rules-of-the-road)."""
import ng_drv_signs as S
import ng_drv_q as Q
from ng_drv_d1 import U, ctx, pick3, GEN, WX, stop_dist
from sci_common import item
from us_dmv import cap


def num(x):
    return ("%.1f" % x).replace(".0", "") if isinstance(x, float) else str(x)


VEH = ["a car", "a danfo bus", "a keke (tricycle)", "an okada (motorcycle)", "a tanker", "a pickup", "a taxi", "a lorry-sized truck", "a BRT bus"]
VEH = [v for v in VEH if "lorry" not in v]


# ================================================================ right of way and junctions
J_QA = [
    ("On which side of the road do you drive in Nigeria?", "On the right-hand side", ["On the left-hand side", "In the middle", "On whichever side is clearer"],
     "Traffic in Nigeria keeps to the right. Overtaking is done on the left."),
    ("You want to turn left at a junction. Where should you position your car?", "Just to the right of the centre line of your road",
     ["At the far right edge of the road", "In the middle of the junction", "On the shoulder"],
     "To turn left, move close to the centre line in good time, signal and give way to oncoming traffic going straight on."),
    ("You turn left at a junction. Who must you give way to?", "Oncoming traffic going straight on or turning right",
     ["Nobody, because you signalled", "Only vehicles from your left", "Only pedestrians on your side"],
     "When you turn left across oncoming traffic, wait for a safe gap."),
    ("You hear the siren of an ambulance behind you. What should you do?", "Move to the right side of the road and let it pass, stopping if necessary",
     ["Speed up and stay in front of it", "Stop in the middle of the road", "Follow close behind it to get through traffic"],
     "Give way to ambulances, fire engines and police vehicles using sirens or flashing lights."),
    ("Who has the right of way at a zebra crossing?", "Pedestrians on the crossing", ["Vehicles coming from the right", "The bigger vehicle", "Whoever arrives first"],
     "Give way to pedestrians on a zebra crossing. Do not overtake near a crossing."),
    ("When you join a main road from a side road without signs, what should you do?", "Give way to traffic on the main road",
     ["Drive out because you were there first", "Hoot and drive out", "Expect the main road traffic to stop for you"],
     "Traffic on the main road goes first. Wait for a gap that is big enough."),
    ("What should you do at a junction controlled by a traffic warden?", "Follow the warden’s signals",
     ["Follow the traffic lights", "Follow the signs only", "Go if no warden looks at you"],
     "A traffic warden’s signals override lights and signs."),
    ("At a junction you want to go straight on, but traffic beyond the junction is not moving. What should you do?", "Wait before the junction until there is room beyond it",
     ["Drive into the junction and wait there", "Hoot until the traffic moves", "Drive onto the walkway to get past"],
     "Never block a junction. Enter it only when you can drive out the other side."),
    ("What should you check before turning right into a side road?", "Your mirror and the cyclists, motorcyclists and pedestrians on your right",
     ["Only the traffic in front", "Only your speedometer", "Nothing, because a right turn is always safe"],
     "Motorcycles and keke often pass on the right. Check the mirror and blind spot before you turn."),
    ("Who should give way where a narrow road on a hill allows only one vehicle?", "The vehicle going downhill",
     ["The vehicle going uphill", "The bigger vehicle", "Whoever hoots first"],
     "It is harder to start again uphill, so the vehicle going down should give way where there is room."),
]
J_TF = [
    "in Nigeria traffic keeps to the [right|left|middle|outside lane only]",
    "you overtake on the [left|right|shoulder|walkway]",
    "when you turn left you give way to [oncoming traffic going straight on|nobody|traffic behind you|parked cars]",
    "you must give way to ambulances and fire engines using [sirens or flashing lights|only their horn|only headlights|hazard lights only]",
    "at a junction without signs you give way to traffic on the [main road|side road|footpath|shoulder]",
    "you should not enter a junction unless [your exit is clear|the light is amber|you are hooting|you are turning left]",
    "on a narrow hill road the vehicle going [downhill|uphill|faster|slower] should give way",
    "a warden’s signals override [lights and signs|nothing|only road markings|only other wardens]",
    ("when you turn into a side road you must give way to pedestrians crossing it", "when you turn into a side road pedestrians must give way to you"),
    ("you must not overtake near a zebra crossing", "you may overtake near a zebra crossing if no one is on it"),
]
JUNC = [("You want to turn left. An oncoming {n} is going straight on.", "Wait and let it pass first"),
        ("You want to turn right into a side road. A pedestrian is crossing that road.", "Wait for the pedestrian to cross"),
        ("You come out of a side road onto a main road. {V} is approaching on the main road.", "Wait until it has passed"),
        ("You are on the main road. {V} is waiting to come out of a side road.", "Drive on carefully, because it must give way to you"),
        ("You want to go straight on. The traffic beyond the junction has stopped.", "Wait before the junction until there is room"),
        ("An ambulance with flashing lights comes up behind you at a junction.", "Pull over to the right safely and let it pass")]


def junction(R, lv):
    sit, a = R.choice(JUNC)
    v = R.choice(VEH)
    sit = sit.format(n=v.split(" ", 1)[1], V=cap(v))
    w = pick3(R, [x[1] for x in JUNC] + ["Hoot and go first", "Drive onto the shoulder to get past"], a)
    return item(sit + " What should you do?", a, w,
                "Give way to oncoming traffic when you turn left, to pedestrians in the road you turn into and to traffic on the main road. Never block a junction.")


def signal_dist(R, lv):
    v = R.choice([30, 40, 50, 60, 80, 100])
    t = R.choice([3, 4, 5, 6])
    d = round(v / 3.6 * t)
    a = "About %d metres" % d
    w = ["About %d metres" % x for x in sorted({round(v * t), round(v / 3.6), d * 2, max(5, d - 20), d + 30}) if x != d]
    R.shuffle(w)
    return item("You drive at %d km/h and signal %d seconds before you turn. About how far before the turn do you start signalling? (Metres per second = km/h ÷ 3.6.)"
                % (v, t), a, w[:3], "%d ÷ 3.6 ≈ %s m per second; × %d s ≈ %d m. Signal in good time so others can react." % (v, num(round(v / 3.6, 1)), t, d))


# ================================================================ speed and following distance
F_QA = [
    ("What is the two-second rule?", "Keep at least two seconds behind the vehicle in front in good conditions",
     ["Look in your mirror every two seconds", "Hoot every two seconds in traffic", "Stop for two seconds at every junction"],
     "Pick a fixed point; when the car in front passes it, you should not reach it within two seconds."),
    ("How should you change the gap in rain or harmattan haze?", "Make it at least twice as long",
     ["Keep the same gap", "Make it shorter so you can see the car in front", "Use your horn instead"],
     "On wet roads and in poor visibility you need more time and distance to stop."),
    ("What does stopping distance consist of?", "Thinking distance plus braking distance",
     ["Only braking distance", "Thinking distance minus braking distance", "Only the length of the car"],
     "First you react (thinking distance), then the car brakes (braking distance)."),
    ("If you double your speed, what happens to the braking distance?", "It becomes about four times as long",
     ["It stays the same", "It becomes twice as long", "It becomes half as long"],
     "Braking distance grows with the square of the speed."),
    ("What is the speed limit for commercial vehicles on an expressway?", "90 km/h", ["60 km/h", "100 km/h", "120 km/h"],
     "Commercial vehicles such as buses are limited to 90 km/h; tankers and trailers to 60 km/h."),
    ("Why is speeding dangerous even on an empty road?", "Your stopping distance grows and you cannot react to sudden hazards",
     ["It is only dangerous in towns", "Speeding is only a problem at night", "Your tyres grip better at high speed"],
     "Animals, potholes and broken-down vehicles can appear at any time."),
    ("What should you do when a vehicle follows you too closely?", "Keep a bigger gap in front and slow down gently to let it pass",
     ["Brake sharply to warn the driver", "Speed up to get away", "Wave the driver past into oncoming traffic"],
     "A bigger gap in front gives you time to brake gently, so the driver behind is less likely to hit you."),
    ("What should you do when you see a pothole ahead?", "Slow down early and steer round it only if it is safe",
     ["Swerve suddenly at full speed", "Brake hard on top of it", "Speed up to jump over it"],
     "Sudden swerves cause crashes. Check your mirror and slow down before you reach it."),
]
F_TF = [
    "in good conditions keep at least a [two|one|five|half]-second gap",
    "in rain or haze make your gap at least [twice as long|the same|half as long|one car length]",
    "stopping distance is thinking distance [plus|minus|times|divided by] braking distance",
    "when your speed doubles, the braking distance becomes about [four times|twice|three times|half] as long",
    "commercial vehicles are limited to [90|60|100|120] km/h on expressways",
    "private cars may drive at up to [100|80|120|130] km/h on expressways",
    "when you are tailgated you should [keep a bigger gap in front|brake sharply|speed up|wave the driver past]",
    ("speeding makes your stopping distance longer", "speeding makes your stopping distance shorter"),
    ("a speed limit is the highest speed, not a target", "you must always drive at the speed limit"),
]


def stopping(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80, 90, 100])
    react, brake = stop_dist(v)
    k = R.randrange(3)
    if k == 0:
        a = "About %d metres" % round(react)
        w = ["About %d metres" % x for x in sorted({round(brake), round(react + brake), v, round(react) * 2}) if x != round(react)]
        R.shuffle(w)
        return item("You drive at %d km/h. How far do you travel in one second of thinking time? (Speed ÷ 3.6.)" % v, a, w[:3],
                    "%d ÷ 3.6 ≈ %d m. That is your thinking distance for one second." % (v, round(react)))
    if k == 1:
        a = "About %d metres" % round(brake)
        w = ["About %d metres" % x for x in sorted({round(react), round(react + brake), round(brake * 2), max(3, round(brake / 2))}) if x != round(brake)]
        R.shuffle(w)
        return item("You drive at %d km/h on a dry road. Using (speed ÷ 10)² ÷ 2, about how long is your braking distance?" % v, a, w[:3],
                    "(%d ÷ 10)² ÷ 2 = %d m." % (v, round(brake)))
    a = "About %d metres" % round(react + brake)
    w = ["About %d metres" % x for x in sorted({round(react), round(brake), round(react + brake) + 20, round((react + brake) * 2)}) if x != round(react + brake)]
    R.shuffle(w)
    return item("You drive at %d km/h. Using thinking distance speed ÷ 3.6 and braking distance (speed ÷ 10)² ÷ 2, about how long is your stopping distance?" % v, a, w[:3],
                "%d ÷ 3.6 ≈ %d m and (%d ÷ 10)² ÷ 2 = %d m, so about %d m." % (v, round(react), v, round(brake), round(react + brake)))


def gap(R, lv):
    v = R.choice([40, 50, 60, 70, 80, 90, 100])
    wet = R.choice([False, False, True])
    t = 4 if wet else 2
    d = round(v / 3.6 * t)
    a = "About %d metres" % d
    w = ["About %d metres" % x for x in sorted({round(v / 3.6 * (2 if wet else 4)), round(v / 3.6), v, d + 25}) if x != d]
    R.shuffle(w)
    cond = R.choice(["It is raining heavily.", "There is thick harmattan haze."]) if wet else R.choice(["The road is dry.", "It is a clear day."])
    return item("You drive at %d km/h. %s About how far behind the vehicle in front should you be at least? (Use %d seconds.)" % (v, cond, t), a, w[:3],
                "%d ÷ 3.6 ≈ %s m per second; × %d s ≈ %d m. %s" % (v, num(round(v / 3.6, 1)), t, d,
                                                               "In bad weather double the two-second gap." if wet else "In good conditions keep at least two seconds."))


def limits(R, lv):
    rows = [("a private car", "built-up area", 50), ("a private car", "highway", 80), ("a private car", "expressway", 100),
            ("a motorcycle", "built-up area", 50), ("a motorcycle", "highway", 50), ("a commercial bus", "expressway", 90),
            ("a tanker", "expressway", 60), ("a trailer", "highway", 60), ("a commercial bus", "built-up area", 50)]
    v, where, lim = R.choice(rows)
    a = "%d km/h" % lim
    w = [x for x in ["%d km/h" % y for y in (30, 50, 60, 80, 90, 100, 120)] if x != a]
    R.shuffle(w)
    return item("You are driving %s on a %s. No other signs are in sight. What is the speed limit?" % (v, where), a, w[:3],
                "Built-up areas 50 km/h for all; private cars 80 km/h on highways and 100 km/h on expressways; buses 90 km/h; tankers and trailers 60 km/h; motorcycles 50 km/h.")


def time_saved(R, lv):
    d = R.choice([20, 30, 40, 60, 90, 120])
    v0, v1 = R.choice([(80, 100), (100, 120), (80, 110), (60, 80), (100, 130)])
    t0, t1 = d / v0 * 60, d / v1 * 60
    g = round(t0 - t1)
    if g < 2:
        return None
    a = "About %d minutes" % g
    w = ["About %d minutes" % x for x in sorted({g * 2, g + 10, max(2, g // 2), round(t1)}) if x != g]
    R.shuffle(w)
    return item("A journey is %d km. About how much time do you save by driving at %d km/h instead of %d km/h, if you can keep that speed all the way?" % (d, v1, v0),
                a, w[:3], "%d km at %d km/h takes %d min; at %d km/h it takes %d min. You save only about %d minutes but take a much bigger risk."
                % (d, v0, round(t0), v1, round(t1), g))


# ================================================================ overtaking, lanes and expressways
O_QA = [
    ("On which side should you normally overtake?", "On the left", ["On the right", "On the shoulder", "On whichever side has space"],
     "Traffic keeps to the right, so overtake on the left of the vehicle in front."),
    ("Where must you not overtake?", "On a bend, near the top of a hill, at a junction or near a zebra crossing",
     ["On a long straight road with a clear view", "On a dual carriageway in the left lane", "When the vehicle in front signals right and moves over"],
     "Do not overtake where you cannot see far enough ahead."),
    ("What must you check before overtaking?", "That the road ahead is clear, that no one is overtaking you, and that you can get back in safely",
     ["Only your speedometer", "Only that the vehicle in front is slow", "Only that you have hooted"],
     "Use the mirrors, check the blind spot, signal and be sure you have enough clear road."),
    ("What should you do when another vehicle overtakes you?", "Keep to your side and do not speed up",
     ["Speed up so it cannot pass", "Move to the centre of the road", "Brake sharply"],
     "Make it easy for the other driver to get back in safely."),
    ("May learner drivers use an expressway?", "No, learners must not drive on expressways",
     ["Yes, at any time", "Yes, at night only", "Yes, if they drive below 60 km/h"],
     "Learner drivers are not allowed on expressways."),
    ("How should you join an expressway?", "Build up your speed on the slip road and merge into a safe gap",
     ["Stop at the end of the slip road and wait", "Drive straight into the fast lane", "Reverse if you miss the gap"],
     "Match the speed of the traffic and merge smoothly."),
    ("Which lane should you normally use on a dual carriageway?", "The right-hand lane; the left lane is for overtaking",
     ["The left-hand lane all the time", "The middle of both lanes", "The shoulder"],
     "Keep right unless you are overtaking, then move back to the right lane."),
    ("Your car breaks down on an expressway. What should you do?", "Move onto the shoulder, switch on hazard lights and place the warning triangle far behind",
     ["Stop in your lane and wait in the car", "Walk across the expressway for help", "Push the car the wrong way to the last exit"],
     "Get off the carriageway, warn other drivers and wait in a safe place away from the traffic."),
    ("May you overtake a vehicle that is slowing down at a zebra crossing?", "No, it may be stopping for a pedestrian",
     ["Yes, if you hoot", "Yes, on the left", "Yes, if you are in a hurry"],
     "A pedestrian may be hidden in front of the vehicle."),
    ("What should you do when a slow tanker in front signals left?", "Stay back, because it may be about to turn or move out",
     ["Overtake quickly on the left", "Overtake on the right shoulder", "Hoot and push past"],
     "A signal shows what the driver will do. Wait until you know."),
]
O_TF = [
    "you normally overtake on the [left|right|shoulder|walkway]",
    "you must not overtake on [a bend|a long straight road|a dual carriageway|an empty road]",
    "learner drivers [must not|may|may at night|may below 60 km/h] drive on expressways",
    "on an expressway you must not [reverse|overtake on the left|use hazard lights in an emergency|use the slip road]",
    "on a dual carriageway keep to the [right|left|middle|shoulder] lane unless overtaking",
    "when you are being overtaken you should [not speed up|speed up|move to the centre|brake sharply]",
    "you join an expressway by building up speed on the [slip road|shoulder|median|walkway]",
    ("you should not overtake near the top of a hill", "you may overtake near the top of a hill if you hoot"),
    ("before overtaking you must check that you can get back in safely", "before overtaking you only need to hoot"),
]


def overtake_time(R, lv):
    lt = R.choice([20, 25, 30])
    vs = R.choice([(60, 80), (60, 90), (50, 80), (40, 60), (70, 90)])
    v0, v1 = vs
    gap_m = R.choice([20, 30, 40])
    dist = lt + 2 * gap_m + 5
    rel = (v1 - v0) / 3.6
    t = dist / rel
    a = "About %d seconds" % round(t)
    w = ["About %d seconds" % x for x in sorted({round(t / 2), round(t * 2), round(dist / (v1 / 3.6)), round(t) + 6}) if x != round(t)]
    if len(w) < 3:
        return None
    R.shuffle(w)
    return item("You want to overtake a %d-metre truck going at %d km/h. You drive at %d km/h and need %d m in front of and behind the truck. "
                "You must pass %d m in total relative to the truck. About how long does the overtaking take? (Difference in speed ÷ 3.6 = metres per second.)"
                % (lt, v0, v1, gap_m, dist), a, w[:3],
                "You gain (%d − %d) ÷ 3.6 ≈ %s m per second, so %d m takes about %d seconds. During that time you are on the wrong side of the road."
                % (v1, v0, num(round(rel, 1)), dist, round(t)))


OVS = [("The road ahead bends to the left.", "No"), ("You are near the top of a hill.", "No"), ("A danfo bus in front has stopped at a zebra crossing.", "No"),
       ("The road is straight and clear for a long way, and there is a broken centre line.", "Yes, if it is safe"),
       ("There is a solid centre line on your side.", "No"), ("You are approaching a junction.", "No"),
       ("The truck in front is signalling left.", "No, wait"), ("A car behind you has already started to overtake you.", "No, wait")]


def can_overtake(R, lv):
    sit, a = R.choice(OVS)
    w = [x for x in ["Yes, if it is safe", "No", "No, wait", "Yes, if you hoot first", "Only on the right shoulder"] if x != a]
    R.shuffle(w)
    return item("You are behind a slow vehicle. %s May you overtake now?" % sit, a, w[:3],
                "Overtake only on the left, where you can see far enough ahead, never on bends, near hilltops, junctions or crossings, and never across a solid line.")


def breakdown(R, lv):
    d = R.choice([30, 50, 70, 100])
    road = R.choice(["on the Lagos–Ibadan Expressway", "on the Abuja–Kaduna highway", "on a busy highway at night", "on the Benin–Ore road"])
    rows = [("Where should you place the warning triangle (C-caution sign)?", "Far enough behind the car for drivers to see it in time",
             ["Right behind the bumper", "On the roof of the car", "In front of the car"]),
            ("Where should your passengers wait?", "Off the road, away from the traffic", ["Inside the car", "Behind the car on the road", "In the next lane"]),
            ("What should you switch on?", "The hazard warning lights", ["The full beam headlights", "The radio", "Only the interior light"]),
            ("Where should you stop the car if you can?", "On the shoulder, as far from the traffic as possible", ["In your lane", "On a bend", "In the middle of the road"])]
    q, a, w = R.choice(rows)
    return item("Your car breaks down %s. %s" % (road, q), a, list(w),
                "Get the car off the carriageway, switch on the hazard lights, put the warning triangle well behind the car and keep everyone away from the traffic. "
                "On a fast road about %d m or more gives drivers time to react." % d)


# ================================================================ stopping, parking and turning
P_QA = [
    ("Where must you not park?", "On a zebra crossing, at a junction, on a bend or near the top of a hill",
     ["In a marked parking bay", "On a quiet side street where parking is allowed", "In a car park"],
     "Do not park where you block the view, the traffic or a crossing."),
    ("Why should you not park opposite another parked vehicle on a narrow road?", "The road may become too narrow for other vehicles to pass",
     ["It is only forbidden at night", "It makes your car easier to steal", "It is always allowed"],
     "Leave enough room for other traffic, including fire engines and ambulances."),
    ("What must you do before you open your car door on the road side?", "Check for cyclists, motorcycles and other traffic",
     ["Hoot to warn others", "Open it quickly", "Nothing, because you have stopped"],
     "Opening a door into traffic can kill a motorcyclist or cyclist."),
    ("What should you do when parking on a slope?", "Apply the handbrake firmly and leave the car in gear or in Park",
     ["Leave the car in neutral", "Only use the foot brake", "Leave the engine running"],
     "Turning the wheels towards the kerb also helps stop the car from rolling into the road."),
    ("Where must you not make a U-turn?", "On an expressway, on a bend, near a hilltop or where a sign forbids it",
     ["In a quiet street with a clear view", "In a large car park", "At a roundabout"],
     "Make a U-turn only where it is allowed and you can see traffic from both directions."),
    ("When should you reverse?", "Only for a short distance and when you can see it is safe",
     ["On an expressway when you miss an exit", "Into a main road from a side road", "Fast, to save time"],
     "Look all round before and while reversing. Never reverse on an expressway."),
    ("May you park on the walkway?", "No, the walkway is for pedestrians",
     ["Yes, if there is no space on the road", "Yes, at night", "Yes, for up to an hour"],
     "Parking on the walkway forces pedestrians into the road."),
    ("What must you do before driving off from the side of the road?", "Check your mirrors and blind spot and signal",
     ["Hoot and drive off", "Drive off quickly", "Only look in the mirror"],
     "Make sure no vehicle, motorcycle or pedestrian is coming before you pull out."),
]
P_TF = [
    "you must not park on [a zebra crossing|a marked parking bay|a quiet street where parking is allowed|a car park]",
    "before opening your door you must check for [cyclists and motorcycles|your phone|your fuel level|the radio]",
    "on a slope you should apply the [handbrake|horn|indicator|hazard lights]",
    "you must never [reverse|signal|look in your mirror|wear a seatbelt] on an expressway",
    "the walkway is for [pedestrians|parking|motorcycles|loading]",
    "before you pull out you should check your mirrors and [blind spot|fuel gauge|radio|tyres]",
    ("you should not park on a bend", "you may park on a bend if you switch on hazard lights"),
    ("a U-turn is not allowed on an expressway", "a U-turn is allowed on an expressway if it is empty"),
]
PARK = [("on a zebra crossing", "No"), ("on a bend", "No"), ("at a junction", "No"), ("near the top of a hill", "No"),
        ("on the walkway", "No"), ("in front of a fire station gate", "No"), ("at a bus stop", "No"),
        ("in a marked parking bay", "Yes"), ("on a straight, wide road where parking is allowed", "Yes"),
        ("in a car park at the market", "Yes"), ("on an expressway", "No"), ("opposite a car on a narrow road", "No")]


def park(R, lv):
    where, a = R.choice(PARK)
    w = [x for x in ["Yes", "No", "Only with hazard lights on", "Only for a few minutes"] if x != a]
    return item("You want to park %s. May you?" % where, a, w,
                "Do not park where you block a crossing, a junction, a bend, a hilltop, a walkway, a bus stop, a gate or an expressway.")


def uturn(R, lv):
    where, a = R.choice([("on an expressway", "No"), ("on a bend", "No"), ("near the top of a hill", "No"), ("where a no U-turn sign is", "No"),
                         ("in a quiet street with a clear view both ways", "Yes, if it is safe"), ("at a roundabout", "Yes, if it is safe"),
                         ("at a gap in the median with a sign that allows U-turns", "Yes, if it is safe")])
    w = [x for x in ["Yes, if it is safe", "No", "Only at night", "Only if you hoot"] if x != a]
    return item("You want to make a U-turn %s. May you?" % where, a, w,
                "Turn round only where it is allowed and where you can see far enough in both directions. Never on an expressway.")


def door(R, lv):
    who = R.choice(["an okada rider", "a cyclist", "a keke", "a hawker", "a child"])
    a = "Look in the mirror and over your shoulder, then open the door slowly"
    w = ["Open the door quickly to get out of the traffic", "Hoot and then open the door", "Ask your passenger to open their door instead"]
    return item("You have parked on a busy street. %s is coming up behind your car. What should you do before getting out?" % cap(who), a, w,
                "Always check before you open the door. A door opened suddenly can knock a rider or pedestrian into the road.")


UNITS = [
    U("right-of-way-and-junctions", 5, "Right of way at junctions, roundabouts and crossings", "Right of way",
      "FRSC driver’s licence test practice: keeping right, turning left across traffic, giving way at junctions, emergency vehicles, pedestrians and hill roads. 1000 questions.",
      "Keep right, give way when you turn", "Who goes first when you turn left, join a main road, meet an ambulance or a pedestrian, and why you must never block a junction.",
      "Right of way at junctions, roundabouts, crossings and for emergency vehicles",
      ["In Nigeria you <b>drive on the right</b> and overtake on the left.",
       "When you <b>turn left</b>, give way to oncoming traffic. When you <b>turn into a road</b>, give way to pedestrians crossing it.",
       "Give way to traffic on the <b>main road</b> and to <b>emergency vehicles</b>. Never block a junction."],
      [("You drive at 50 km/h and signal 5 seconds before turning. How far before the turn do you signal?", ["50 ÷ 3.6 ≈ 13.9 m per second", "× 5 ≈ 69 m"], "About 69 metres")],
      ["Turning left in front of oncoming traffic.", "Driving into a junction when the road beyond is blocked.", "Not checking for motorcycles on the right when turning right."],
      [("Who goes first at a junction without signs or lights?", "Traffic on the main road. If the roads are equal, slow down and be ready to give way; never assume others will stop."),
       ("What should I do when an ambulance comes?", "Move to the right side of the road safely and let it pass. Stop if you need to.")],
      dict(qa=J_QA, tf=J_TF, topic="right of way"),
      [(18, ctx(junction, GEN)), (14, ctx(signal_dist, WX)), (10, ctx(Q.meaning(["give-way", "stop", "roundabout", "zebra", "crossroads", "roundabout-ahead"], S.keys()), GEN)),
       (8, Q.pick(["give-way", "stop", "roundabout", "zebra"], S.keys()))]),
    U("speed-and-following-distance", 6, "Speed limits, stopping distance and the two-second rule", "Speed and distance",
      "FRSC driver’s licence test practice: speed limits for cars, buses, tankers and motorcycles, thinking and braking distance, the two-second rule and safe speed. 1000 questions.",
      "Two seconds, twice as long in rain", "How far you travel while thinking and braking, how big a gap you need and why driving faster saves so little time.",
      "Speed limits, stopping distance and following distance",
      ["<b>Stopping distance</b> = thinking distance + braking distance. Double the speed and the braking distance is about four times as long.",
       "Keep at least <b>two seconds</b> behind the vehicle in front, and at least <b>four seconds</b> in rain or harmattan haze.",
       "A speed limit is the <b>highest</b> speed allowed, not a target."],
      [("You drive at 80 km/h. How long is your stopping distance?", ["80 ÷ 3.6 ≈ 22 m", "(80 ÷ 10)² ÷ 2 = 32 m"], "About 54 metres")],
      ["Following too closely in heavy traffic.", "Keeping the same gap in rain.", "Thinking that a few km/h over the limit makes no difference."],
      [("How do I measure two seconds?", "When the vehicle in front passes a fixed point, count “one thousand and one, one thousand and two”. You should not reach the point before you finish."),
       ("Are the speed limits the same for every vehicle?", "No. Private cars may go faster on highways and expressways than buses, tankers, trailers and motorcycles.")],
      dict(qa=F_QA, tf=F_TF, topic="speed and following distance"),
      [(18, ctx(stopping, GEN)), (14, ctx(gap, GEN)), (12, ctx(limits, GEN)), (10, ctx(time_saved, GEN))]),
    U("overtaking-and-expressways", 7, "Overtaking, lanes and expressways", "Overtaking and expressways",
      "FRSC driver’s licence test practice: overtaking on the left, where overtaking is forbidden, joining and driving on expressways, lane use and breakdowns. 1000 questions.",
      "Overtake on the left, only when it is clear", "Where you must not overtake, how long overtaking takes, how to use expressway lanes and what to do when you break down.",
      "Overtaking, lane discipline and expressways",
      ["Overtake on the <b>left</b>, only where you can see far enough ahead and get back in safely.",
       "Never overtake on <b>bends</b>, near <b>hilltops</b>, at <b>junctions</b>, near <b>crossings</b> or across a <b>solid line</b>.",
       "On an <b>expressway</b>, keep right unless overtaking. Learners may not use it, and you must never reverse or turn round."],
      [("You pass a 20 m truck at 80 km/h while it does 60 km/h, covering 85 m relative to it. How long does it take?", ["(80 − 60) ÷ 3.6 ≈ 5.6 m per second", "85 ÷ 5.6 ≈ 15 s"], "About 15 seconds")],
      ["Overtaking on the right or on the shoulder.", "Speeding up while someone overtakes you.", "Stopping in a lane of the expressway after a breakdown."],
      [("Why does overtaking take so long?", "You only gain the difference in speed. At 20 km/h faster you gain about 5.6 m every second."),
       ("Can I use the left lane all the time on an expressway?", "No. The left lane is for overtaking; move back to the right lane when you have passed.")],
      dict(qa=O_QA, tf=O_TF, topic="overtaking and expressways"),
      [(16, ctx(can_overtake, GEN)), (14, ctx(overtake_time, GEN)), (14, ctx(breakdown, WX)), (8, ctx(Q.centre, GEN))]),
    U("parking-stopping-and-turning", 8, "Parking, stopping, U-turns and reversing", "Parking and turning",
      "FRSC driver’s licence test practice: where you must not park, opening doors safely, parking on slopes, U-turns, reversing and pulling out. 1000 questions.",
      "Park where you block no one", "Where parking is forbidden, how to open your door and leave a parked car safely, and where U-turns and reversing are not allowed.",
      "Stopping, parking, turning round and reversing",
      ["Do not park on a <b>crossing</b>, at a <b>junction</b>, on a <b>bend</b>, near a <b>hilltop</b>, on the <b>walkway</b> or at a <b>bus stop</b>.",
       "Before you <b>open the door</b> or <b>pull out</b>, check your mirrors and blind spot for motorcycles and cyclists.",
       "Make <b>U-turns</b> only where they are allowed; never reverse or turn round on an expressway."],
      [("May you park on a bend if you switch on hazard lights?", ["Hazard lights do not make a dangerous place safe"], "No")],
      ["Parking on the walkway.", "Opening the door without looking.", "Reversing on an expressway after missing an exit."],
      [("Can I stop at a bus stop to drop someone off?", "No. A bus stop is for buses; stop where it is allowed and safe."),
       ("What should I do if I miss my exit on an expressway?", "Drive on to the next exit. Never reverse or turn round.")],
      dict(qa=P_QA, tf=P_TF, topic="parking and turning"),
      [(18, ctx(park, GEN)), (14, ctx(uturn, GEN)), (12, ctx(door, GEN)), (10, ctx(Q.meaning(["no-parking", "no-stopping", "parking", "no-u-turn", "dead-end", "one-way"], S.keys()), GEN)),
       (8, ctx(Q.action(["no-parking", "no-stopping", "parking", "no-u-turn", "dead-end", "one-way"], S.keys()), GEN))]),
]
