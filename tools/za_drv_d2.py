# -*- coding: utf-8 -*-
"""South African K53 learner's licence test practice, part 2: rules of the road (drv.py za rules-of-the-road)."""
import drv
from sci_common import item
from us_dmv import near, cap
from au_drv_d2 import gap_calc, react_calc, double_speed, time_saved, stop_total
from au_drv_d3 import see_stop
from za_drv_d1 import four_way
import za_drv_d1 as D1
import za_drv_q as Q


def U(*a, **k):
    return drv.U("za", *a, **k)


def yn(ok, yes="Yes", no="No", extra=("Only at night", "Only if you hoot first")):
    a = yes if ok else no
    return a, [x for x in [yes, no] + list(extra) if x != a][:3]


# ================================================================ right of way and intersections
ROW_QA = [
    ("At a traffic circle, who has right of way?", "Traffic already in the circle, coming from your right", ["Traffic entering from your left",
     "The largest vehicle", "The vehicle that hoots first"], "Yield to traffic approaching from your right in the circle, then enter when there is a gap."),
    ("In which direction does traffic move in a traffic circle?", "Clockwise", ["Anticlockwise", "Either way", "Straight across the middle"],
     "South Africa drives on the left, so traffic in a circle moves clockwise."),
    ("You want to turn right at an intersection. Who must you yield to?", "Oncoming traffic going straight or turning left, and pedestrians",
     ["No one, if you signalled first", "Only traffic behind you", "Only buses and trucks"], "When you turn right you cross the path of oncoming traffic, so you must yield to it."),
    ("What must you do when an ambulance with a siren and flashing lights comes up behind you?", "Move to the left and stop if necessary to let it pass",
     ["Speed up to stay ahead of it", "Stop in the middle of your lane", "Follow it closely to get through traffic"],
     "Yield right of way to emergency vehicles that are sounding a siren and showing flashing lights."),
    ("You are driving out of a driveway onto a public road. Who has right of way?", "Traffic and pedestrians on the public road and sidewalk",
     ["You, because you were there first", "Only pedestrians", "Whoever is faster"], "When you enter a road from a driveway or private road, you must yield to all traffic and pedestrians."),
    ("At an intersection controlled by a STOP sign, when may you go after stopping?", "When you can go without obstructing or endangering other traffic",
     ["Straight away, because you have stopped", "Only when a traffic officer waves you on", "After counting to ten"], "Stopping is not enough: you must also wait until it is safe."),
    ("You pull away from the side of the road where you were parked. What must you do?", "Signal, check your mirrors and blind spot, and yield to traffic",
     ["Pull out quickly so that traffic stops for you", "Hoot and pull out", "Pull out without signalling if the road is quiet"],
     "Moving off from a parked position, you must yield to traffic already on the road."),
    ("What does the most important rule of K53 defensive driving ask you to do?", "Keep looking all around, see hazards early and leave room to act",
     ["Always drive at the speed limit", "Keep up with the car in front", "Trust other drivers to obey the rules"], "Defensive driving means observing, predicting what others may do and keeping a safety margin."),
    ("Pedestrians are crossing the road you are turning into. What must you do?", "Yield to them", ["Hoot so that they hurry", "Drive around them", "Turn quickly before they reach your side"],
     "Pedestrians crossing the road you are turning into have right of way."),
    ("At a 4-way stop, which vehicle goes first?", "The vehicle that stopped first", ["The vehicle on the right", "The vehicle going straight", "The biggest vehicle"],
     "Vehicles go in the order in which they stopped."),
    ("A traffic officer at an intersection signals you to stop while the robot is green. What must you do?", "Stop and obey the officer",
     ["Obey the robot and go", "Hoot and go", "Turn left to avoid the officer"], "A traffic officer's signals override robots and road signs."),
    ("May you enter an intersection if the traffic ahead is queued and there is no room on the far side?", "No, wait until there is room",
     ["Yes, if your signal is green", "Yes, if you hoot", "Yes, but only to turn left"], "Do not block an intersection. Wait before it until you can get through."),
]
ROW_TF = [
    "at a traffic circle you yield to traffic coming from your [right|left|rear|front]",
    "traffic in a traffic circle moves [clockwise|anticlockwise|in any direction|straight across]",
    "when you turn right you must yield to [oncoming traffic|traffic behind you|parked vehicles|no one]",
    "you must yield to emergency vehicles that use a [siren and flashing lights|hooter only|hazard lights only|headlight flash]",
    "when leaving a driveway you must yield to [traffic and pedestrians on the road|no one|only buses|only trucks]",
    "at a 4-way stop, vehicles go in the order in which they [stopped|were registered|were made|are parked]",
    "a traffic officer's signals [override robots and road signs|apply only to trucks|are only advice|apply only at night]",
    "you must not enter an intersection unless there is [room for you on the far side|a car behind you|a pedestrian waiting|a bus in front]",
    "when moving off from a parked position you must [yield to traffic on the road|hoot first|switch on your hazard lights|drive in reverse]",
    "pedestrians crossing the road you are turning into [have right of way|must wait for you|must run|must use the shoulder]",
    "defensive driving means [seeing hazards early and leaving room to act|driving at the limit|following closely|trusting others completely]",
]

CIRCLE = [("A car is already in the circle, coming from your right.", "Wait and let it pass, then enter"),
          ("A car is in the circle on your left, moving away from you.", "Enter if there is no traffic coming from your right"),
          ("The circle is empty.", "Enter carefully, still checking to your right"),
          ("A truck in the circle is signalling to leave at your exit.", "Wait until it has left the circle, unless you are sure, then enter"),
          ("A cyclist is in the circle, coming from your right.", "Wait and let the cyclist pass, then enter")]


def circle(R, lv):
    s, a = R.choice(CIRCLE)
    m = R.choice(["turn left at the first exit", "go straight ahead", "turn right"])
    w = near(R, [x[1] for x in CIRCLE if x[1] != a] + ["Enter quickly before the other vehicle", "Stop in the circle and wave the others on"], a)
    c = R.choice(["", " It is raining.", " It is night.", " A YIELD sign is at your entry."])
    return item("You reach a traffic circle and want to %s.%s %s What should you do?" % (m, c, s), a, w,
                "At a traffic circle, traffic moves clockwise and you yield to traffic coming from your right.")


TURN = [("turn right", "An oncoming car is going straight through.", "Wait for the oncoming car, then turn"),
        ("turn right", "An oncoming car is turning left into the same road.", "Wait for the oncoming car, then turn"),
        ("turn right", "No oncoming traffic, but a pedestrian is crossing the road you want to enter.", "Wait for the pedestrian, then turn"),
        ("turn left", "A pedestrian is crossing the road you want to enter.", "Wait for the pedestrian, then turn"),
        ("turn left", "No pedestrians, and nothing is coming.", "Turn left, keeping close to the left"),
        ("go straight", "An oncoming car wants to turn right across your path.", "Go straight, watching that the oncoming car waits"),
        ("turn right", "No oncoming traffic and no pedestrians.", "Turn right, entering the left lane of the new road")]


def turning(R, lv):
    m, s, a = R.choice(TURN)
    c = R.choice(["The robot is green.", "There is no robot or sign.", "The robot is green and it is raining.", "The robot is green and it is night.", "A traffic officer has waved you on."])
    w = near(R, [x[2] for x in TURN if x[2] != a] + ["Hoot and turn quickly", "Turn into the right lane of the new road"], a)
    return item("You want to %s at an intersection. %s %s What should you do?" % (m, c, s), a, w,
                "Turning right, yield to oncoming traffic and pedestrians. Turning left, yield to pedestrians. Always turn into the correct (left) lane.")


EMERG = [("An ambulance with flashing lights and a siren comes up behind you on a two-lane road.", "Move as far left as is safe and stop if necessary"),
         ("A fire engine with its siren on is coming towards you at an intersection where your robot is green.", "Wait and let the fire engine through"),
         ("A police vehicle behind you flashes its lights and sounds a siren, and signals you to pull over.", "Pull over to the left safely and stop"),
         ("An ambulance with flashing lights is parked at a crash scene in your lane.", "Slow down and pass with great care when it is safe"),
         ("You hear a siren but cannot see where it is coming from.", "Slow down, look around and be ready to yield to the vehicle")]


def emergency(R, lv):
    s, a = R.choice(EMERG)
    w = near(R, [x[1] for x in EMERG if x[1] != a] + ["Speed up to keep ahead of it", "Follow it closely through the traffic"], a)
    c = R.choice(["", " You are on a city street.", " You are on a rural road.", " It is night."])
    return item("%s%s What should you do?" % (s, c), a, w, "Yield right of way to emergency vehicles using a siren and flashing lights, and never follow them through traffic.")


WHO_V = ["a bakkie", "a minibus taxi", "a truck", "a motorcycle", "a white car", "a bus", "a delivery van"]
FIRST = [("you are waiting at a STOP sign", "%s is driving along the main road, which has no sign", "them"),
         ("you are on the main road with no sign", "%s is waiting at a YIELD sign on the side road", "you"),
         ("you are turning right on a green signal", "%s is coming towards you, going straight on its green signal", "them"),
         ("you are already in a traffic circle", "%s is about to enter the circle on your left", "you"),
         ("you are about to enter a traffic circle", "%s is already in the circle, coming from your right", "them"),
         ("you are driving out of a driveway", "%s is driving along the road", "them"),
         ("you stopped first at a 4-way stop", "%s stopped after you", "you"),
         ("you stopped at a 4-way stop", "%s had already stopped before you arrived", "them"),
         ("you are going straight on a green signal", "%s is coming towards you and wants to turn right", "you"),
         ("you are pulling away from the side of the road", "%s is coming up behind you in your lane", "them")]


def who_first(R, lv):
    me, other, ans = R.choice(FIRST)
    v = R.choice(WHO_V)
    o = other % cap(v) if other.startswith("%s") else other % v
    a = "You go first" if ans == "you" else "%s goes first" % cap(v)
    w = [x for x in ["You go first", "%s goes first" % cap(v), "Whoever hoots first", "The faster vehicle"] if x != a]
    c = R.choice(["", " It is raining.", " It is night.", " There is no traffic officer."])
    return item("At an intersection, %s. %s.%s Who has right of way?" % (me, o, c), a, w,
                "A STOP or YIELD sign, a turn across oncoming traffic, entering a circle or a road from a driveway, or pulling away means you yield. "
                "At a 4-way stop the order of stopping decides.")


# ================================================================ speed and following distance
SPD_QA = [
    ("What is the general speed limit on a public road in an urban area?", "60 km/h", ["80 km/h", "40 km/h", "100 km/h"],
     "Unless a sign shows otherwise, the limit in urban areas is 60 km/h."),
    ("What is the general speed limit on a public road outside an urban area that is not a freeway?", "100 km/h", ["120 km/h", "80 km/h", "60 km/h"],
     "Outside urban areas the general limit is 100 km/h, unless a sign shows otherwise."),
    ("What is the general speed limit on a freeway?", "120 km/h", ["100 km/h", "140 km/h", "110 km/h"], "On a freeway the general limit is 120 km/h."),
    ("What is the speed limit for a goods vehicle with a GVM of more than 9 000 kg?", "80 km/h, even on a freeway", ["100 km/h", "120 km/h on freeways", "60 km/h"],
     "Goods vehicles with a gross vehicle mass over 9 000 kg may not drive faster than 80 km/h."),
    ("How much following distance should you keep behind the vehicle in front in good conditions?", "At least two seconds", ["At least half a second",
     "One car length at any speed", "Exactly 10 metres"], "Use the two-second rule: let at least two seconds pass between the car ahead and you passing the same point."),
    ("How should your following distance change in rain, mist or at night?", "Make it longer, for example four seconds or more", ["Keep it the same",
     "Make it shorter so that you can see the lights ahead", "Drive right behind another car to follow its tracks"],
     "When it is harder to see or stop, increase your following distance."),
    ("Is the speed limit a speed you must always drive at?", "No, it is the maximum in good conditions", ["Yes, you must keep to it exactly",
     "Yes, unless you are a learner", "No, it is the minimum speed"], "Drive slower whenever conditions are poor."),
    ("What happens to your braking distance if you double your speed?", "It becomes about four times as long", ["It stays the same",
     "It becomes about twice as long", "It becomes shorter"], "Braking distance grows with the square of your speed."),
    ("What is your total stopping distance made up of?", "Reaction distance plus braking distance", ["Only braking distance",
     "Your following distance", "The length of your car plus 10 metres"], "You travel some distance before you react, then more while you brake."),
    ("What should you do if the driver behind you is following too closely?", "Increase the gap in front of you and let them pass when safe",
     ["Brake sharply to warn them", "Speed up to get away", "Hoot and wave"], "A bigger gap in front gives you more time to slow down gently."),
    ("When may you drive slower than the speed limit?", "Whenever conditions or safety require it", ["Never; you must keep to the limit",
     "Only on freeways", "Only when a traffic officer tells you to"], "Driving too slowly can also be dangerous, but you must always suit your speed to the conditions."),
    ("You must be able to stop within what distance?", "The distance you can see to be clear ahead", ["The length of two cars", "50 metres at any speed",
     "The distance to the next robot"], "If you cannot see far, slow down until you can stop within that distance."),
]
SPD_TF = [
    "the general speed limit in an urban area is [60 km/h|80 km/h|40 km/h|100 km/h]",
    "the general speed limit outside an urban area (not a freeway) is [100 km/h|120 km/h|80 km/h|60 km/h]",
    "the general speed limit on a freeway is [120 km/h|100 km/h|140 km/h|110 km/h]",
    "a goods vehicle with a GVM over 9 000 kg may not drive faster than [80 km/h|100 km/h|120 km/h|60 km/h]",
    "in good conditions you should keep at least a [two-second|half-second|ten-second|one-car-length] following distance",
    "in rain or mist you should [increase|reduce|ignore|halve] your following distance",
    "when you double your speed, your braking distance becomes about [four times|twice|half|the same] as long",
    "total stopping distance is reaction distance plus [braking distance|following distance|the car's length|the road width]",
    "a speed limit is the [maximum speed in good conditions|speed you must always drive at|minimum speed|average speed]",
    "you should always be able to stop within [the distance you can see to be clear|two car lengths|50 metres|the next block]",
]

LIM = [("a car on a public road in an urban area with no speed sign", 60), ("a car on a rural public road with no speed sign (not a freeway)", 100),
       ("a car on a freeway with no speed sign", 120), ("a goods vehicle with a GVM of 12 000 kg on a freeway", 80),
       ("a goods vehicle with a GVM of 15 000 kg on a rural road", 80), ("a minibus taxi on a freeway with no speed sign", 120),
       ("a car on a road signed 80 km/h outside a town", 80), ("a car in a residential street signed 40 km/h", 40)]


def limit(R, lv):
    who, a = R.choice(LIM)
    w = [x for x in (40, 60, 80, 100, 120) if x != a]
    R.shuffle(w)
    return item("What is the speed limit for %s?" % who, "%d km/h" % a, ["%d km/h" % x for x in w[:3]],
                "General limits: 60 km/h in urban areas, 100 km/h outside urban areas and 120 km/h on freeways. "
                "Goods vehicles over 9 000 kg GVM: 80 km/h. A posted sign overrides the general limit.")


def two_sec(R, lv):
    t = R.choice([0.5, 1, 1.5, 2, 2.5, 3, 4, 5])
    cond = R.choice([("a dry, sunny day", 2), ("heavy rain", 4), ("thick mist", 4), ("a dry day", 2), ("night on an unlit road", 4), ("a gravel road", 4)])
    ok = t >= cond[1]
    tt = ("%.1f" % t).rstrip("0").rstrip(".")
    a = "Yes, the gap is long enough" if ok else "No, drop back to at least %d seconds" % cond[1]
    w = [x for x in ["Yes, the gap is long enough", "No, drop back to at least %d seconds" % cond[1], "Yes, if you keep your foot over the brake",
                     "No, you should overtake at once"] if x != a]
    return item("It is %s. The car in front passes a lamp post, and you pass the same post %s second%s later. Is your following distance safe?" % (cond[0], tt, "" if t == 1 else "s"),
                a, w, "Keep at least two seconds in good conditions and at least four seconds in rain, mist, at night or on gravel.")


# ================================================================ overtaking, lanes and freeways
OVT_QA = [
    ("On which side should you normally overtake another vehicle?", "On the right", ["On the left", "On either side", "On the shoulder"],
     "South Africa drives on the left, so you normally overtake on the right."),
    ("When may you overtake on the left?", "When the vehicle in front is turning right and there is room, or on a road with two or more lanes going your way",
     ["Whenever the vehicle in front is slow", "Never, under any circumstances", "Only on the shoulder"], "You may pass on the left only in these cases, and only when it is safe."),
    ("Where must you not overtake?", "Near the top of a hill, on a curve, or where a no-overtaking line is on your side", ["On a straight road with a broken line",
     "On a road with two lanes your way", "When you can see far ahead"], "Overtake only where you can see far enough ahead to finish safely."),
    ("What should you do when another vehicle is overtaking you?", "Keep left and do not speed up", ["Speed up so that it cannot pass", "Move to the right",
     "Brake hard"], "Make it easy and safe for the other vehicle to pass."),
    ("On a road with two lanes in your direction, which lane should you normally drive in?", "The left lane, except when overtaking", ["The right lane at all times",
     "Either lane, whichever is faster", "The middle of both lanes"], "Keep left; use the right lane to overtake and then move back."),
    ("How do you join a freeway?", "Use the acceleration lane to match the speed of traffic and merge when there is a gap",
     ["Stop at the end of the on-ramp and wait", "Drive straight into the right lane", "Reverse if you miss the gap"],
     "Build up speed in the acceleration lane, signal and merge smoothly."),
    ("You have missed your exit on a freeway. What should you do?", "Carry on to the next exit", ["Reverse back to the exit", "Make a U-turn across the median",
     "Stop on the shoulder and walk back"], "Reversing and U-turns on a freeway are prohibited and very dangerous."),
    ("May you overtake at a pedestrian crossing?", "No", ["Yes, if no pedestrians are on it", "Yes, on the left", "Only during the day"],
     "Never overtake near a pedestrian crossing, especially a vehicle that has stopped for pedestrians."),
    ("When you change lanes, what must you check?", "Your mirrors and blind spot, and signal in good time", ["Only your rear-view mirror",
     "Nothing, if you signal", "The speedometer"], "Look before you move: mirrors, signal, blind spot, then move."),
    ("Before overtaking, what must you be sure of?", "That the road ahead is clear far enough for you to pass and return safely", ["That you can reach the speed limit",
     "That the car in front is slower than 60 km/h", "That you hooted first"], "If in doubt, do not overtake."),
    ("What should you do when you want to leave a freeway?", "Move to the left lane early, signal and slow down in the deceleration lane",
     ["Slow down in the fast lane", "Brake hard on the freeway before the exit", "Cut across all lanes at the last moment"],
     "Plan your exit early and slow down only once you are in the deceleration lane."),
    ("May a learner driver overtake?", "Yes, when it is legal and safe, under the guidance of the accompanying driver", ["No, never", "Only on freeways", "Only at night"],
     "Learners follow the same road rules as other drivers."),
]
OVT_TF = [
    "you normally overtake on the [right|left|shoulder|sidewalk]",
    "you may overtake on the left when the vehicle in front is [turning right|turning left|parked|reversing]",
    "you must not overtake near the top of a [hill|freeway|straight road|parking area]",
    "when another vehicle overtakes you, you should [keep left and not speed up|speed up|move right|brake hard]",
    "on a road with two lanes your way, you should keep to the [left lane except when overtaking|right lane|middle|shoulder]",
    "on a freeway you must not [reverse or make a U-turn|use the left lane|overtake|use your indicators]",
    "to join a freeway you should match the speed of traffic in the [acceleration lane|deceleration lane|shoulder|median]",
    "if you miss your freeway exit you should [carry on to the next exit|reverse|make a U-turn|stop on the shoulder]",
    "before changing lanes you should check your mirrors and [blind spot|fuel gauge|radio|speedometer]",
    "you must not overtake near a [pedestrian crossing|wide straight road|broken centre line|freeway on-ramp with good visibility]",
]

OV_PLACE = [("on a long straight road with a broken centre line and no traffic coming", True),
            ("on a curve where you cannot see oncoming traffic", False), ("just before the top of a hill", False),
            ("where a continuous white line is on your side of the centre", False), ("at a pedestrian crossing", False),
            ("on a road with two lanes in your direction, passing in the right lane", True),
            ("in an intersection", False), ("where the No Overtaking sign was shown and has not ended", False),
            ("on a straight road with a broken centre line, but an oncoming truck is 150 metres away", False)]
OV_WHO = ["a slow truck", "a tractor", "a bakkie towing a trailer", "a minibus taxi driving slowly", "a car driving at 70 km/h"]


OV_CTX = ["", " It is a clear, dry day.", " It is raining.", " It is dusk.", " You are a learner, with your accompanying driver beside you."]


def overtake(R, lv):
    p, ok = R.choice(OV_PLACE)
    who = R.choice(OV_WHO)
    c = R.choice(OV_CTX)
    a, w = yn(ok, "Yes, if it is safe", "No", ("Yes, if you hoot first", "Yes, if you use the shoulder"))
    return item("You are behind %s %s.%s May you overtake?" % (who, p, c), a, w,
                "Overtake only on the right, where it is legal and you can see far enough ahead to pass and return safely. "
                "Never on curves, near hilltops, at pedestrian crossings or intersections, or across a continuous line on your side.")


LEFT = [("The car in front is signalling and waiting to turn right, and there is room on its left in the lane.", True),
        ("The car in front is driving slowly on a single-lane road.", False),
        ("On a road with three lanes your way, the right lane is moving slower than yours.", True),
        ("The car in front is turning left.", False),
        ("A slow bakkie is ahead, and the only space on its left is the shoulder.", False)]


def pass_left(R, lv):
    s, ok = R.choice(LEFT)
    a, w = yn(ok, "Yes, if it is safe", "No", ("Only if you hoot first", "Only at night"))
    c = R.choice(["", " It is daytime.", " It is raining."])
    return item("%s%s May you pass it on the left?" % (s, c), a, w,
                "You may pass on the left only when the vehicle ahead is turning right and there is room, or on a road with two or more lanes in your direction.")


FWY = [("You missed your exit.", "Carry on to the next exit"),
       ("Your car breaks down.", "Move as far left off the roadway as you can, switch on your hazard lights and place your warning triangle"),
       ("You are joining from the on-ramp.", "Use the acceleration lane to match the traffic speed, then merge"),
       ("You want to leave at the next exit.", "Move to the left lane early, signal and slow down in the deceleration lane"),
       ("You see a hitchhiker on the shoulder.", "Do not stop; pedestrians are not allowed on a freeway"),
       ("You are in the right lane and have finished overtaking.", "Move back to the left lane when it is safe")]


def freeway(R, lv):
    s, a = R.choice(FWY)
    w = near(R, [x[1] for x in FWY if x[1] != a] + ["Reverse along the shoulder", "Make a U-turn across the median"], a)
    c = R.choice(["", " It is night.", " Traffic is heavy.", " It is raining."])
    return item("You are on a freeway.%s %s What should you do?" % (c, s), a, w,
                "On a freeway, never reverse, make U-turns or stop except in an emergency. Keep left except when overtaking.")


def closing(R, lv):
    u = R.choice([60, 72, 80, 90, 100])
    v = R.choice([60, 72, 80, 90, 100])
    t = R.choice([6, 8, 10, 12])
    need = int(round((u + v) / 3.6 * t))
    d = R.choice([150, 200, 250, 300, 350, 400, 450, 500, 600, 700, 800])
    if abs(need - d) < 25:
        return None
    ok = d > need
    a = "Yes, there is enough room" if ok else "No, the oncoming car would reach you first"
    w = [x for x in ["Yes, there is enough room", "No, the oncoming car would reach you first", "Yes, if you hoot while passing", "Yes, if you flash your headlights"] if x != a]
    return item("You need about %d seconds to overtake a truck, driving at %d km/h. An oncoming car at %d km/h is %d metres away. Is it safe to start overtaking?" % (t, u, v, d),
                a, w, "You close the gap at %d + %d = %d km/h ≈ %s m/s. In %d seconds that is about %d metres, %s %d metres. If in doubt, do not overtake."
                % (u, v, u + v, ("%.1f" % ((u + v) / 3.6)).rstrip("0").rstrip("."), t, need, "less than" if ok else "more than", d))


LANE_STEP = ["Check your mirrors", "Signal your intention", "Check your blind spot", "Move smoothly into the other lane", "Cancel your signal"]


def lane_steps(R, lv):
    i = R.randrange(len(LANE_STEP) - 1)
    a = LANE_STEP[i + 1]
    w = [x for x in LANE_STEP if x not in (a, LANE_STEP[i])] + ["Brake firmly", "Hoot"]
    R.shuffle(w)
    c = R.choice(["on a freeway", "on a city road with two lanes your way", "before turning right from the right lane", "to pass a parked car"])
    return item("You want to change lanes %s. In the K53 order, what comes straight after “%s”?" % (c, LANE_STEP[i].lower()), a, w[:3],
                "The order is: mirrors, signal, blind spot, move, then cancel the signal.")


BEING = [("A car behind you signals right and starts to overtake.", "Keep left and keep a steady speed or slow down slightly"),
         ("A truck is overtaking you and an oncoming car appears.", "Slow down to help the truck get back in quickly"),
         ("A motorcyclist is overtaking you on a narrow road.", "Keep left and do not move towards the centre"),
         ("A minibus taxi behind you is trying to overtake on a curve.", "Keep left, slow down and be ready for it to cut in")]


def being(R, lv):
    s, a = R.choice(BEING)
    c = R.choice(["", " It is night.", " It is raining.", " You are on a rural road."])
    w = near(R, [x[1] for x in BEING if x[1] != a] + ["Speed up so that it cannot pass", "Move to the right to block it"], a)
    return item("%s%s What should you do?" % (s, c), a, w, "Never speed up while someone overtakes you. Keep left and make it easy for them to pass and return.")


# ================================================================ stopping, parking and towing
PARK_QA = [
    ("How close to an intersection may you park?", "Not within 5 metres of it", ["Not within 1 metre of it", "Not within 50 metres of it", "Right up to the corner"],
     "You may not park within 5 metres of an intersection, unless a sign allows it."),
    ("How close to a fire hydrant may you park?", "Not within 1.5 metres on either side of it", ["Not within 15 metres of it", "Right next to it", "Not within 5 metres of it"],
     "Keep 1.5 metres clear on either side of a fire hydrant so that the fire brigade can use it."),
    ("How close to a pedestrian crossing may you stop on the side from which you approach it?", "Not within 9 metres of it", ["Not within 1 metre of it",
     "Not within 50 metres of it", "Right up to it"], "Do not stop within 9 metres of the side from which you approach a marked pedestrian crossing."),
    ("Where may you not stop, near a tunnel or bridge?", "In the tunnel or on the bridge, or within 6 metres of it", ["Only in the tunnel", "Within 60 metres of it",
     "Nowhere; you may stop anywhere"], "You must not stop in a tunnel or on a bridge, or within 6 metres of either."),
    ("On which side of the road should you park?", "The left side, facing the direction of traffic", ["The right side, facing oncoming traffic",
     "Either side, facing any way", "In the middle of the road"], "Park on the left, in the direction of travel. Do not stop on the right facing oncoming traffic."),
    ("May you stop alongside another vehicle on a roadway less than 9 metres wide?", "No", ["Yes, for up to 5 minutes", "Yes, with hazard lights on", "Yes, at night only"],
     "On a roadway narrower than 9 metres you must not stop alongside or opposite another vehicle."),
    ("What is the maximum distance between a vehicle that is towing and the vehicle being towed?", "3.5 metres", ["1.5 metres", "5 metres", "10 metres"],
     "The two vehicles may not be more than 3.5 metres apart."),
    ("When must the tow rope be made clearly visible, for example with a red flag?", "When the gap between the vehicles is 1.8 metres or more",
     ["Only at night", "Only on freeways", "Never; it is not required"], "A long tow rope is hard to see, so it must be marked."),
    ("How far behind a broken-down vehicle should you place a warning triangle?", "At least 45 metres", ["At least 5 metres", "At least 450 metres", "Right next to the car"],
     "Place the triangle at least 45 metres behind the vehicle so that other drivers have time to react."),
    ("When may you use your hooter?", "Only when it is needed for safety, to warn other road users", ["To greet a friend", "To make pedestrians hurry",
     "Whenever you are annoyed"], "Unnecessary hooting is not allowed."),
    ("How should you reverse a vehicle?", "Only as far as necessary, and only when it is safe", ["As far as you like, if you hoot", "Quickly, to save time",
     "Only on freeways"], "Reverse slowly, look all around and only as far as needed."),
    ("Where may you not stop near a railway level crossing?", "Within the railway reserve at the level crossing", ["Within 1 metre of a station", "On any road near a railway",
     "Only on the tracks at night"], "Never stop in the railway reserve at a level crossing."),
]
PARK_TF = [
    "you may not park within [5 metres|1 metre|50 metres|15 metres] of an intersection",
    "you may not park within [1.5 metres|15 metres|5 metres|50 centimetres] on either side of a fire hydrant",
    "you may not stop within [9 metres|1 metre|90 metres|3 metres] of the side from which you approach a marked pedestrian crossing",
    "you may not stop in a tunnel or on a bridge, or within [6 metres|60 metres|1 metre|16 metres] of it",
    "when you park you should face [the direction of traffic|oncoming traffic|the sidewalk|any way you like]",
    "a towed vehicle may not be more than [3.5 metres|1.5 metres|5 metres|10 metres] behind the towing vehicle",
    "a tow rope must be made clearly visible when the gap is [1.8 metres or more|10 centimetres|20 metres|half a metre]",
    "a warning triangle should be placed at least [45 metres|5 metres|450 metres|1 metre] behind a broken-down vehicle",
    "you should use your hooter only [to warn others for safety|to greet friends|when you are angry|to hurry pedestrians]",
    "you should reverse [only as far as necessary|as far as you like|only on freeways|only at night]",
    "on a roadway less than 9 metres wide you must not stop [alongside or opposite another vehicle|on the left|near a shop|for a passenger]",
]

PLACES = [("an intersection", 5), ("a fire hydrant", 1.5), ("the approach side of a marked pedestrian crossing", 9), ("a bridge", 6), ("the entrance of a tunnel", 6)]


def park_dist(R, lv):
    pl, lim = R.choice(PLACES)
    d = R.choice([0.5, 1, 2, 3, 4, 5.5, 7, 8, 10, 12, 20])
    if abs(d - lim) < 0.4:
        return None
    ok = d > lim
    act = R.choice(["park", "stop for a minute"]) if lim in (9, 6) else "park"
    ds = ("%.1f" % d).rstrip("0").rstrip(".")
    ls = ("%.1f" % lim).rstrip("0").rstrip(".")
    a, w = yn(ok, "Yes", "No, it is too close", ("Only with hazard lights on", "Only for less than five minutes"))
    return item("You want to %s %s metres from %s. May you?" % (act, ds, pl), a, w,
                "The rule is not within %s metres of %s. %s metres is %s." % (ls, pl, ds, "far enough" if ok else "too close"))


def tow(R, lv):
    d = R.choice([0.8, 1.2, 1.5, 1.8, 2.2, 2.8, 3.2, 3.5, 4, 4.5, 5, 6])
    ds = ("%.1f" % d).rstrip("0").rstrip(".")
    if d > 3.5:
        a = "No, the vehicles may not be more than 3.5 metres apart"
    elif d >= 1.8:
        a = "Yes, but the tow rope must be made clearly visible, for example with a red flag"
    else:
        a = "Yes, the gap is within the limit"
    opts = ["No, the vehicles may not be more than 3.5 metres apart", "Yes, but the tow rope must be made clearly visible, for example with a red flag",
            "Yes, the gap is within the limit", "Yes, any distance is fine if you drive slowly"]
    return item("You are towing a broken-down car with a rope. The gap between the two vehicles is %s metres. Is that allowed?" % ds, a, [x for x in opts if x != a],
                "The gap may be at most 3.5 metres. If it is 1.8 metres or more, the rope must be made clearly visible.")


STOPW = [("on the right-hand side of the road, facing oncoming traffic", False), ("on a red line along the edge of the road", False),
         ("on the left side of the road, where there are no lines or signs", True), ("on a bridge", False),
         ("inside the railway reserve at a level crossing", False), ("on the left, 20 metres past an intersection, with no signs", True),
         ("opposite another parked car on a road 7 metres wide", False), ("on a yellow line along the kerb, just to let a passenger out", True),
         ("on a freeway, to answer a phone call", False)]


def stop_where(R, lv):
    s, ok = R.choice(STOPW)
    a, w = yn(ok, "Yes", "No", ("Only with hazard lights on", "Only for less than five minutes"))
    why_ = R.choice(["to drop off a friend", "to check a map", "to buy a newspaper", "to answer a phone call"])
    if "phone" in why_ and "freeway" in s:
        return None
    return item("May you stop your car %s %s?" % (s.replace(", to answer a phone call", "").replace(", just to let a passenger out", ""), why_ if "freeway" not in s and "yellow" not in s else ("briefly to let a passenger out" if "yellow" in s else "to answer a phone call")), a, w,
                "You may not stop facing oncoming traffic, on a red line, on a bridge or within 6 metres of one, in the railway reserve at a level crossing, "
                "opposite another vehicle on a road less than 9 metres wide, or on a freeway except in an emergency. A yellow line allows a brief stop.")


def triangle(R, lv):
    d = R.choice([5, 10, 20, 30, 40, 45, 50, 60, 80, 100])
    ok = d >= 45
    a, w = yn(ok, "Yes, it is far enough back", "No, it should be at least 45 metres back", ("Yes, any distance is fine", "No, it must be on the car's roof"))
    return item("Your car has broken down on a rural road. You place your warning triangle %d metres behind the car. Is that right?" % d, a, w,
                "Place the warning triangle at least 45 metres behind the vehicle, so that approaching drivers have time to see it and slow down.")


PT = [("1 hour", 60), ("30 minutes", 30), ("2 hours", 120), ("15 minutes", 15), ("90 minutes", 90)]


def park_time(R, lv):
    lab, mins = R.choice(PT)
    h, m = R.randrange(8, 16), R.choice([0, 5, 10, 20, 25, 35, 40, 50])
    t = h * 60 + m + mins
    a = "%02d:%02d" % (t // 60, t % 60)
    alt = [t - 15, t + 30, t + 60, t - 30]
    w = ["%02d:%02d" % (x // 60, x % 60) for x in alt if x != t and x > h * 60 + m]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item("A parking sign shows a time limit of <b>%s</b>. You park at %02d:%02d. By when must you leave?" % (lab, h, m), a, w[:3],
                "%02d:%02d + %s = %s." % (h, m, lab, a))


HOOT = [("A child on a bicycle is about to ride into the road without looking.", True), ("You want to greet a friend on the sidewalk.", False),
        ("The car in front has not moved off for two seconds after the robot turned green.", False), ("A pedestrian is about to step into your path from between parked cars.", True),
        ("You are angry with a driver who cut in front of you.", False), ("You are approaching a blind curve on a narrow mountain pass.", True),
        ("You want a pedestrian on a crossing to walk faster.", False)]


def hoot(R, lv):
    s, ok = R.choice(HOOT)
    a, w = yn(ok, "Yes, to warn of danger", "No", ("Only at night", "Only if you also flash your lights"))
    return item("%s Should you use your hooter?" % s, a, w, "Use the hooter only when it is needed to warn other road users for safety, never to greet, rush or show anger.")


REV = [("You drove past a parking bay by 5 metres on a quiet street.", "Reverse slowly and carefully, looking all around"),
       ("You missed a turning on a busy main road.", "Carry on and turn around safely further on"),
       ("You need to reverse out of a driveway onto a road with children playing nearby.", "Reverse very slowly, looking all around, and stop if anyone comes near"),
       ("You are on a freeway and missed your exit by 100 metres.", "Carry on to the next exit"),
       ("You want to reverse into a parking bay in a shopping centre.", "Check all around, reverse slowly and only as far as needed")]


def reverse(R, lv):
    s, a = R.choice(REV)
    w = near(R, [x[1] for x in REV if x[1] != a] + ["Reverse quickly while hooting", "Reverse along the shoulder"], a)
    return item("%s What should you do?" % s, a, w, "Reverse only when it is safe and only as far as necessary. Never reverse on a freeway.")


NPS = [("07:00-18:00 MON-FRI", 7, 18, 5), ("08:00-17:00 MON-SAT", 8, 17, 6), ("06:00-09:00 MON-FRI", 6, 9, 5), ("16:00-18:30 MON-FRI", 16, 18.5, 5)]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def no_park_time(R, lv):
    sg, a0, b0, nd = R.choice(NPS)
    d = R.randrange(7)
    h, m = R.randrange(6, 20), R.choice([0, 15, 30, 45])
    t = h + m / 60.0
    on = d < nd and a0 <= t < b0
    ans = "No, parking is prohibited at that time" if on else "Yes, the restriction does not apply then"
    w = [x for x in ["No, parking is prohibited at that time", "Yes, the restriction does not apply then", "Yes, for up to 15 minutes", "Only with hazard lights on"] if x != ans]
    return item("A Parking Prohibited sign has a plate showing <b>%s</b>. It is %s at %02d:%02d. May you park there?" % (sg, DAYS[d], h, m), ans, w,
                "The plate shows when the prohibition applies. Outside those days and times, you may park there if nothing else forbids it.")


UNITS = [
    U("right-of-way-and-intersections", 1, "Right of Way: Intersections, Traffic Circles and Emergency Vehicles", "Right of Way and Intersections",
      "K53 learner's licence test practice on right of way: 4-way stops, traffic circles, turning right, pedestrians, driveways and emergency vehicles, with answers.",
      "Yield to the right in a traffic circle", "4-way stops in order of stopping, traffic circles, turning right across oncoming traffic, pedestrians, driveways and emergency vehicles.",
      "Right of way at intersections, traffic circles and for emergency vehicles",
      ["At a <b>4-way stop</b>, go in the order in which vehicles stopped. In a <b>traffic circle</b>, traffic moves clockwise and you <b>yield to the right</b>.",
       "Turning <b>right</b>, yield to oncoming traffic and pedestrians. Turning <b>left</b>, yield to pedestrians. From a <b>driveway</b>, yield to everyone.",
       "Pull left and stop if needed for an <b>emergency vehicle</b> with a siren and flashing lights. A <b>traffic officer</b> overrides robots and signs."],
      [("You want to turn right. An oncoming car is going straight and a pedestrian is crossing the road you want to enter. What do you do?",
        ["Yield to the oncoming car", "Yield to the pedestrian"], "Wait, then turn when both are clear")],
      ["Thinking a green robot gives you right of way when turning right.", "Entering a traffic circle in front of traffic from the right.", "Following an ambulance through traffic."],
      [("Is there a rule that traffic from the right always goes first?", "No. Right of way depends on the signs, signals and situation. In a traffic circle you yield to traffic from the right."),
       ("What is the rules of the road section of the learner's test?", "It is 28 questions on rules such as right of way, speed, overtaking, stopping and parking. You usually need 22 correct.")],
      dict(qa=ROW_QA, tf=ROW_TF, topic="right of way"),
      [(40, circle), (40, turning), (20, emergency), (30, four_way), (14, Q.scene), (10, Q.ped_light), (60, who_first)]),
    U("speed-and-following-distance", 2, "Speed Limits, Following Distance and Stopping Distance", "Speed and Following Distance",
      "K53 learner's licence test practice on speed limits of 60, 100 and 120 km/h, the 80 km/h limit for heavy goods vehicles, the two-second rule and stopping distances, with answers.",
      "60 town, 100 open road, 120 freeway", "General limits of 60, 100 and 120 km/h, 80 km/h for goods vehicles over 9 000 kg, the two-second rule and stopping distances.",
      "Speed limits, following distance and stopping distance",
      ["General limits: <b>60 km/h</b> in urban areas, <b>100 km/h</b> outside urban areas and <b>120 km/h</b> on freeways. Goods vehicles over 9 000 kg GVM: <b>80 km/h</b>.",
       "Keep at least a <b>two-second</b> gap in good conditions and <b>four seconds or more</b> in rain, mist or at night.",
       "Stopping distance = <b>reaction distance + braking distance</b>. Double the speed means about <b>four times</b> the braking distance."],
      [("You are driving at 72 km/h. How far is a two-second gap?", ["72 km/h = 20 m/s", "20 × 2 = 40"], "About 40 metres")],
      ["Thinking the speed limit is a target speed.", "Using a two-second gap in heavy rain.", "Forgetting the 80 km/h limit for heavy goods vehicles."],
      [("How do I count two seconds?", "When the car ahead passes a fixed point such as a lamp post, say 'one thousand and one, one thousand and two'. If you reach the point before you finish, you are too close."),
       ("Why does speed make such a difference?", "Braking distance grows with the square of the speed, and a crash at higher speed releases far more energy.")],
      dict(qa=SPD_QA, tf=SPD_TF, topic="speed and following distance"),
      [(26, limit), (26, two_sec), (20, gap_calc), (18, react_calc), (14, double_speed), (10, time_saved), (18, stop_total), (18, see_stop), (24, Q.speed)]),
    U("overtaking-lanes-and-freeways", 3, "Overtaking, Lanes and Freeways", "Overtaking and Freeways",
      "K53 learner's licence test practice on overtaking on the right, when you may pass on the left, no-overtaking places, keeping left, changing lanes and freeway rules, with answers.",
      "Overtake on the right, only when it is safe", "Passing on the left, curves and hilltops, being overtaken, keeping left, changing lanes, joining and leaving freeways.",
      "Overtaking, lane use and freeways",
      ["Overtake on the <b>right</b>, only where you can see far enough ahead. Pass on the <b>left</b> only when the vehicle ahead is turning right or on a road with two or more lanes your way.",
       "Never overtake on <b>curves</b>, near <b>hilltops</b>, at <b>pedestrian crossings</b>, in intersections or across a <b>continuous line</b> on your side.",
       "On a <b>freeway</b>, keep left except to overtake. Never reverse, make U-turns or stop except in an emergency."],
      [("You missed your freeway exit. What do you do?", ["Reversing is prohibited", "U-turns are prohibited"], "Carry on to the next exit")],
      ["Speeding up when someone overtakes you.", "Overtaking just before the top of a hill.", "Reversing on a freeway after missing an exit."],
      [("May I drive in the right lane of a freeway?", "Only to overtake. Keep left the rest of the time."),
       ("What is a blind spot?", "An area beside and behind your vehicle that you cannot see in your mirrors. Glance over your shoulder before you change lanes or pull off.")],
      dict(qa=OVT_QA, tf=OVT_TF, topic="overtaking and freeways"),
      [(36, overtake), (20, pass_left), (24, freeway), (14, closing), (14, lane_steps), (14, being), (20, Q.centre), (24, Q.lane_pic)]),
    U("stopping-parking-and-towing", 4, "Stopping, Parking, Towing and Warning Triangles", "Stopping, Parking and Towing",
      "K53 learner's licence test practice on where you may not stop or park (5 m, 1.5 m, 9 m and 6 m rules), parking on the left, towing within 3.5 m, warning triangles at 45 m, hooting and reversing, with answers.",
      "5 m intersection, 1.5 m hydrant, 9 m crossing", "Parking near intersections, hydrants and crossings, bridges and tunnels, red and yellow lines, towing, warning triangles, hooting and reversing.",
      "Stopping, parking, towing and warning triangles",
      ["Do not park within <b>5 metres</b> of an intersection or <b>1.5 metres</b> of a fire hydrant. Do not stop within <b>9 metres</b> before a pedestrian crossing or <b>6 metres</b> of a bridge or tunnel.",
       "Park on the <b>left</b>, facing the direction of traffic. A <b>red line</b> means no stopping; a <b>yellow line</b> means no parking.",
       "Towing: no more than <b>3.5 metres</b> apart, and mark the rope from <b>1.8 metres</b>. Put the <b>warning triangle</b> at least <b>45 metres</b> behind a broken-down vehicle."],
      [("You park 4 metres from an intersection. Is that allowed?", ["The rule is 5 metres", "4 is less than 5"], "No, it is too close")],
      ["Parking right up to the corner of an intersection.", "Stopping on the right, facing oncoming traffic.", "Placing the warning triangle right behind the car."],
      [("What is the difference between stopping and parking?", "Stopping is a brief halt, for example to pick up or set down passengers. Parking is leaving the vehicle for longer."),
       ("Do I need a warning triangle?", "You should carry one and use it whenever your vehicle breaks down on the road, placing it at least 45 metres behind the vehicle.")],
      dict(qa=PARK_QA, tf=PARK_TF, topic="stopping, parking and towing"),
      [(36, park_dist), (24, tow), (24, stop_where), (14, triangle), (10, park_time), (18, hoot), (14, reverse), (18, D1.kerb), (14, D1.crossing_dist), (10, no_park_time)]),
]
