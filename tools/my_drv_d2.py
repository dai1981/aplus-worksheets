# -*- coding: utf-8 -*-
"""Malaysian KPP (JPJ) theory test practice, part 2: junctions, speed, lanes and expressways, parking (drv.py my rules-of-the-road)."""
import drv
from sci_common import item
import my_drv_d1 as D1
from my_drv_d1 import ctx, hm, DAYS


def U(*a, **k):
    return drv.U("my", *a, **k)


GEN = ["", "You are driving a car in Malaysia.", "You are a new driver with a probationary licence (P).", "You are driving with two passengers.",
       "You are driving a rented car.", "You are driving at night.", "You are driving in heavy traffic.", "It is raining lightly."]


GENT = [x for x in GEN if "night" not in x and "rain" not in x]


def pick3(R, ws, a):
    w = [x for x in dict.fromkeys(ws) if x != a]
    R.shuffle(w)
    return w[:3] if len(w) >= 3 else None


# ================================================================ junctions
JUNC_QA = [
    ("At a junction with no signs, lines or lights, who has priority?", "Traffic coming from your right", ["Traffic coming from your left", "The bigger vehicle", "Whoever sounds the horn first"],
     "At an uncontrolled junction, give way to traffic coming from your right."),
    ("Where may you make a U-turn?", "Only at a U-turn point where it is not prohibited, giving way to all other traffic", ["Anywhere the road is wide enough", "On any expressway", "Across double continuous white lines"],
     "Make a U-turn only at a proper U-turn point or opening where no sign prohibits it, and only when it is safe."),
    ("You are turning right at a junction controlled by red, amber and green right-turn arrows. The arrow is red. What must you do?", "Stop behind the stop line and wait for the green arrow",
     ["Turn right when there is a gap in oncoming traffic", "Turn right slowly", "Go straight on instead and U-turn"],
     "At a junction with right-turn arrows you may turn right only when the green arrow shows."),
    ("The light is red, but a sign says you may turn left at any time with caution. What must you do?", "Turn left carefully, giving way to pedestrians and other traffic",
     ["Turn left at full speed because you have priority", "Wait for the green light anyway", "Sound your horn and turn"],
     "The sign lets you turn left during the red light, but you must still give way to pedestrians and to traffic already on the road."),
    ("You are turning left into a side road. A pedestrian is crossing it. What should you do?", "Give way to the pedestrian", ["Sound your horn and turn", "Turn quickly behind them", "Flash your lights to hurry them"],
     "When turning, give way to pedestrians crossing the road you are turning into."),
    ("A bus at a bus stop signals to move out. What should you do?", "Slow down and let the bus move out safely if you can",
     ["Speed up to pass it first", "Sound your horn", "Overtake it on the right at once"],
     "Give buses moving out of a stop room to rejoin the traffic, and watch for passengers walking round the bus."),
    ("An ambulance with its siren on is coming up behind you. What should you do?", "Move aside safely and let it pass", ["Speed up to stay ahead", "Stop in the middle of the lane", "Follow it closely to get through traffic"],
     "Give way to emergency vehicles with sirens or flashing lights, without endangering other road users."),
    ("At a roundabout, which way do you go round?", "Clockwise, keeping the island on your right", ["Anticlockwise", "Whichever way is shorter", "Straight across the island"],
     "In Malaysia you drive on the left, so you go round a roundabout clockwise."),
    ("When you take the first exit at a roundabout, which lane should you usually use?", "The left lane, signalling left", ["The right lane, signalling right", "Any lane, without signalling", "The centre of the island"],
     "For the first exit, approach in the left lane, signal left and keep left."),
    ("When must you signal at a junction?", "In good time before you turn or change lanes", ["Only after you have started to turn", "Only when other cars are close", "Never at roundabouts"],
     "Signal early so that other road users know what you intend to do."),
    ("You are waiting to turn right on a green light without an arrow. Oncoming cars are going straight. What should you do?", "Wait in the junction and give way to oncoming traffic",
     ["Turn quickly before they arrive", "Flash your headlights and turn", "Turn from the left lane"],
     "Traffic going straight has priority over traffic turning right across it."),
    ("What must you do at a junction with a GIVE WAY sign and broken white lines?", "Give way to traffic on the major road, stopping at the lines if needed",
     ["Stop for at least five seconds every time", "Drive out, as you have priority", "Sound your horn and enter"],
     "Broken white lines across your lane show where to stop if you need to give way."),
]
JUNC_TF = [
    "at an uncontrolled junction you give way to traffic coming from your [right|left|behind|opposite side]",
    "U-turns are allowed only at [U-turn points where they are not prohibited|any wide road|places with no police|any traffic light]",
    "at a junction with right-turn arrows you may turn right only on a [green arrow|red arrow|amber arrow|flashing amber]",
    "with a left-turn-at-any-time sign you must still give way to [pedestrians and other traffic|nobody|only buses|only lorries]",
    "when turning into a side road you must give way to [pedestrians crossing it|cars behind you|parked cars|nobody]",
    "near a bus that has stopped you should watch for [passengers walking round it|parking spaces|toll plazas|road works]",
    "you go round a roundabout in a [clockwise|anticlockwise|straight|zigzag] direction",
    "traffic going straight ahead has priority over traffic [turning right across it|already stopped|parked|on the footpath]",
    "you should signal [in good time before you turn|after you turn|only at night|only on expressways]",
    "when you make a U-turn you must give way to [all other traffic|nobody|only buses|only pedestrians]",
    "emergency vehicles with sirens should be [allowed to pass safely|blocked|followed closely|raced]",
    "for the first exit at a roundabout you normally use the [left lane|right lane|centre of the island|road shoulder]",
]

JX = [("an uncontrolled junction", "a car coming from your right", "Give way to the car from your right", ["Go first, as you are on the left", "Sound your horn and go", "Flash your lights and go"]),
      ("an uncontrolled junction", "a car coming from your left", "Go if it is safe; the car from your left should give way to you",
       ["Always stop and wait for the car on the left", "Reverse to make room", "Wait until the road is empty for one minute"]),
      ("a roundabout", "a car already on the roundabout coming from your right", "Give way to it", ["Enter in front of it", "Sound your horn", "Speed up to merge"]),
      ("a junction with a GIVE WAY sign", "a lorry on the major road", "Let the lorry pass first", ["Pull out in front of it", "Wait for it to signal you on", "Sound your horn"]),
      ("a junction where you are turning right on a green light without an arrow", "an oncoming car going straight", "Wait and let the oncoming car go first",
       ["Turn before it reaches you", "Flash your headlights to stop it", "Turn into its lane"]),
      ("a side road you are turning left into", "a pedestrian crossing that side road", "Wait for the pedestrian to finish crossing",
       ["Turn round behind them", "Sound your horn", "Turn quickly before they reach the middle"]),
      ("a bus stop", "a bus signalling to move out", "Let the bus move out safely",
       ["Overtake the bus quickly", "Sound your horn at the bus", "Stop beside the bus"])]


def junction(R, lv):
    where, who, a, w = R.choice(JX)
    return item("You come to %s. There is %s. What should you do?" % (where, who), a, list(w),
                "At %s: %s." % (where, a.lower()))


VEH = ["a car", "a taxi", "a van", "a lorry", "a motorcycle", "a bus", "an e-hailing car"]


def qa_ctx(qa):
    def f(R, lv):
        q, a, w, e = R.choice(qa)
        return item(q, a, list(w), e)
    return f


def junction2(R, lv):
    k = R.randrange(6)
    v = R.choice(VEH)
    if k == 0:
        sign = R.random() < 0.5
        a = "Yes, giving way to all other traffic" if sign else "No, a no U-turn sign is shown"
        w = [x for x in ["Yes, giving way to all other traffic", "No, a no U-turn sign is shown", "Yes, if %s behind you agrees" % v, "Only at night"] if x != a]
        return item("You come to a U-turn opening. %s. %s is behind you. May you make the U-turn?" % ("No sign prohibits U-turns there" if sign else "A no U-turn sign is shown", v.capitalize()),
                    a, w, "Make a U-turn only where it is not prohibited, and give way to all other traffic.")
    if k == 1:
        st = R.choice(["red", "amber", "green", "off, with only a plain green light"])
        if st == "green":
            a = "Turn right if the way is clear"
        elif st.startswith("off"):
            a = "Turn right only when there is a safe gap in oncoming traffic"
        else:
            a = "Stop behind the stop line and wait"
        w = [x for x in ["Turn right if the way is clear", "Turn right only when there is a safe gap in oncoming traffic", "Stop behind the stop line and wait",
                         "Turn right quickly before %s arrives" % v] if x != a]
        return item("You want to turn right. The right-turn arrow is %s. %s is coming from the opposite direction. What should you do?" % (st, v.capitalize()), a, w,
                    "Red or amber arrow: stop and wait. Green arrow: turn if clear. No arrow on a plain green: give way to oncoming traffic.")
    if k == 2:
        sign = R.random() < 0.6
        ped = R.random() < 0.5
        if not sign:
            a = "Wait for the green light"
        elif ped:
            a = "Wait until the pedestrians have crossed, then turn left carefully"
        else:
            a = "Turn left carefully, giving way to any traffic"
        w = [x for x in ["Wait for the green light", "Wait until the pedestrians have crossed, then turn left carefully", "Turn left carefully, giving way to any traffic",
                         "Turn left quickly, because the sign gives you priority"] if x != a]
        return item("The light is red and you want to turn left. %s %s What should you do?" % (
            "A sign says you may turn left at any time with caution." if sign else "There is no sign allowing a left turn on red.",
            "Pedestrians are crossing the road you are turning into." if ped else "The road you are turning into is clear."), a, w,
            "You may turn left on red only where a sign allows a left turn at any time with caution, and you must still give way to pedestrians and traffic.")
    if k == 3:
        ex = R.choice([("the first exit", "Approach in the left lane and signal left"), ("the exit straight ahead", "Approach in the left lane (or as marked) and signal left after the exit before yours"),
                       ("an exit to the right", "Approach in the right lane, signal right, then signal left after the exit before yours")])
        a = ex[1]
        w = [x for x in ["Approach in the left lane and signal left", "Approach in the left lane (or as marked) and signal left after the exit before yours",
                         "Approach in the right lane, signal right, then signal left after the exit before yours", "Use any lane and do not signal"] if x != a]
        return item("You are driving %s and want to take %s at a roundabout. What should you do?" % (R.choice(["a car", "a van", "a taxi"]), ex[0]), a, w,
                    "At roundabouts follow lane markings. For the first exit keep left; for exits to the right use the right lane, then signal left before you leave.")
    if k == 4:
        e = R.choice(["an ambulance", "a fire engine", "a police car"])
        where = R.choice(["behind you on a two-lane road", "at a junction where your light is green", "behind you while you wait at a red light"])
        a = "Give way safely so that it can pass" if "red" not in where else "Stay where you are unless you can move aside safely without crossing the red light dangerously"
        w = [x for x in ["Give way safely so that it can pass", "Stay where you are unless you can move aside safely without crossing the red light dangerously",
                         "Speed up to stay ahead of it", "Follow close behind it"] if x != a]
        return item("%s with its siren on is coming %s. What should you do?" % (e.capitalize(), where), a, w, "Give way to emergency vehicles, but do not cause danger to others.")
    who = R.choice(VEH)
    side = R.choice(["right", "left"])
    a = "Give way to it" if side == "right" else "Go if it is safe; it should give way to you"
    w = [x for x in ["Give way to it", "Go if it is safe; it should give way to you", "Sound your horn and go", "Wait until the road is empty for one minute"] if x != a]
    return item("At a junction with no signs, lines or traffic lights, %s comes from your %s at the same time as you. What should you do?" % (who, side), a, w,
                "At an uncontrolled junction, give way to traffic coming from your right.")


# ================================================================ speed and distance
SPEED_QA = [
    ("What is the national speed limit on expressways in Malaysia?", "110 km/h", ["90 km/h", "120 km/h", "100 km/h"],
     "Expressways have a national speed limit of 110 km/h; some sections have lower limits shown on signs."),
    ("What is the national speed limit on federal and state roads outside towns?", "90 km/h", ["110 km/h", "60 km/h", "80 km/h"],
     "Federal and state roads have a national limit of 90 km/h unless signs show a lower limit."),
    ("What is the national speed limit in town and municipal areas?", "60 km/h", ["90 km/h", "50 km/h", "40 km/h"],
     "In towns the national limit is 60 km/h, and many roads have lower limits shown on signs."),
    ("What is the two-second rule?", "Keep at least two seconds' gap behind the vehicle in front", ["Look at your mirrors every two seconds", "Brake for two seconds before a bend", "Signal for two seconds before turning"],
     "Pick a fixed point; you should not reach it until two seconds after the vehicle in front passes it."),
    ("How should you change your following gap in heavy rain?", "At least double it", ["Halve it", "Keep it the same", "Close up so you can see the car's lights"],
     "Wet roads at least double your stopping distance, so leave at least four seconds."),
    ("What is thinking distance?", "The distance you travel between seeing a hazard and starting to brake", ["The distance you need to brake to a stop", "The gap to the car in front", "The distance to the next junction"],
     "Stopping distance = thinking distance + braking distance."),
    ("If you double your speed, what happens to your braking distance?", "It becomes about four times longer", ["It doubles", "It stays the same", "It halves"],
     "Braking distance grows with the square of the speed."),
    ("When must you drive slower than the speed limit?", "When conditions such as rain, darkness or heavy traffic make the limit unsafe",
     ["Never; you should always drive at the limit", "Only on expressways", "Only when a police car is behind you"],
     "A speed limit is a maximum, not a target."),
    ("Who may set a speed limit lower than the national speed limit on a road?", "The authorities, with speed limit signs", ["Any driver who thinks the road is dangerous", "The owner of the nearest shop", "Nobody; the national limit always applies"],
     "Speed limit signs show lower limits on some roads, near schools and on dangerous sections. The sign always applies."),
    ("Why is driving too close to the vehicle in front dangerous?", "You may not be able to stop in time if it brakes suddenly", ["It wastes fuel only", "It is allowed if you are in a hurry", "It makes the other driver go faster"],
     "Tailgating is a common cause of rear-end collisions."),
    ("What should you do when a vehicle behind you is following too closely?", "Increase the gap in front of you so you can brake gently", ["Brake sharply to warn the driver", "Speed up a lot", "Switch on your hazard lights and stop"],
     "A bigger gap in front gives you time to slow down gently, which protects you from the driver behind."),
]
SPEED_TF = [
    "the national speed limit on expressways is [110 km/h|90 km/h|120 km/h|100 km/h]",
    "the national speed limit on federal and state roads is [90 km/h|110 km/h|60 km/h|70 km/h]",
    "the national speed limit in town and municipal areas is [60 km/h|90 km/h|40 km/h|80 km/h]",
    "the two-second rule is about keeping a safe [following gap|signal time|mirror check|parking distance]",
    "in heavy rain you should at least [double|halve|keep|remove] your following gap",
    "stopping distance is thinking distance plus [braking distance|following gap|road width|car length]",
    "doubling your speed makes the braking distance about [four times|two times|the same|half] as long",
    "a speed limit is a [maximum|minimum|target|suggestion]",
    "a speed limit sign lower than the national limit [always applies|applies only at night|is only advice|applies only to lorries]",
    "if a driver behind follows too closely you should [increase the gap in front|brake sharply|speed up a lot|stop at once]",
    "tiredness, alcohol and drugs make your thinking distance [longer|shorter|the same|zero]",
]


def gap(R, lv):
    v = R.choice([36, 54, 60, 72, 80, 90])
    sec = R.choice([2, 2, 4])
    d = round(v / 3.6 * sec)
    w = [round(v / 3.6), round(v / 3.6 * sec * 2), round(v / 3.6 * 3), round(v / 3.6 * sec * 0.5), v * sec]
    ws = pick3(R, ["%d m" % x for x in w], "%d m" % d)
    if not ws:
        return None
    cond = "on a dry road with the two-second rule" if sec == 2 else "in the rain with a four-second gap"
    return item("You are driving at %d km/h %s. About how far behind the vehicle in front should you be?" % (v, cond), "%d m" % d, ws,
                "%d km/h is about %.1f m each second, so %d seconds is about %d m." % (v, v / 3.6, sec, d))


def think_dist(R, lv):
    v = R.choice([36, 54, 72, 90])
    t = R.choice([0.5, 1, 1.5, 2])
    d = round(v / 3.6 * t)
    ws = pick3(R, ["%d m" % x for x in (round(v / 3.6), round(v * t), round(v / 3.6 * t * 2), round(v / 3.6 * t / 2), d + 5)], "%d m" % d)
    if not ws:
        return None
    who = "a tired driver" if t >= 1.5 else "an alert driver"
    return item("%s takes %s seconds to react to a hazard while driving at %d km/h. About how far does the car travel before the brakes are pressed?" % (who.capitalize(), ("%g" % t), v),
                "%d m" % d, ws, "%d km/h is %.0f m per second; %g × %.0f ≈ %d m. Tiredness makes the reaction time longer." % (v, v / 3.6, t, v / 3.6, d))


def brake_mult(R, lv):
    a, b = R.choice([(30, 60), (40, 80), (45, 90), (25, 50), (30, 90), (20, 60)])
    k = (b / a) ** 2
    ans = "About %d times" % k
    ws = pick3(R, ["About %d times" % x for x in (b // a, k * 2, k + 1, 2)], ans)
    if not ws:
        return None
    return item("You increase your speed from %d km/h to %d km/h. About how many times longer is your braking distance?" % (a, b), ans, ws,
                "Braking distance grows with the square of the speed: (%d ÷ %d)² = %d." % (b, a, k))


def stop_sum(R, lv):
    t, b = R.choice([(9, 14), (12, 24), (15, 38), (18, 55), (21, 75), (25, 96), (10, 18), (14, 30)])
    a = "%d m" % (t + b)
    ws = pick3(R, ["%d m" % x for x in (b, t, b - t, t * 2 + b, t + b + 10)], a)
    if not ws:
        return None
    return item("Your thinking distance is about %d m and your braking distance is about %d m. What is your total stopping distance?" % (t, b), a, ws,
                "Stopping distance = thinking distance + braking distance = %d + %d = %d m." % (t, b, t + b))


COND = [("in heavy rain", "Slow down well below the limit and leave at least a four-second gap"), ("at night on an unlit road", "Slow down so that you can stop within the distance you can see"),
        ("on a road near a school as children leave", "Slow down and be ready to stop for children"), ("in heavy traffic in the city centre", "Keep a steady speed and a safe gap, and do not tailgate"),
        ("on a wet road after a long dry spell", "Slow down and avoid harsh braking, as the road is very slippery"), ("in thick haze with poor visibility", "Slow down, switch on your headlights and leave a bigger gap")]


def cond(R, lv):
    c, a = R.choice(COND)
    lim = R.choice([50, 60, 70, 90])
    w = [x for x in ["Keep exactly to the %d km/h limit, as it is allowed" % lim, "Speed up to get through quickly", "Switch on hazard lights and keep your speed",
                     "Follow the vehicle in front closely to see better"]]
    R.shuffle(w)
    w = w[:3]
    return item("The speed limit is %d km/h and you are driving %s. What should you do?" % (lim, c), a, w, "A speed limit is a maximum. %s." % a)


# ================================================================ lanes, overtaking, expressways
LANE_QA = [
    ("On a road with two or more lanes in your direction, which lane should you normally use?", "The left lane, unless you are overtaking or turning right",
     ["The right lane, because it is faster", "Any lane you like", "The centre of the road"], "Keep left. Use the right lane to overtake or turn right, then move back."),
    ("On which side should you usually overtake?", "On the right", ["On the left", "On either side", "On the road shoulder"],
     "Overtake on the right. You may pass on the left only in a few cases, for example when the vehicle in front is turning right."),
    ("What is road hogging?", "Staying in the right lane and holding up traffic when you are not overtaking", ["Parking across two spaces", "Driving in a bus lane", "Driving too slowly in a car park"],
     "Road hogging is an offence. Move back to the left after overtaking."),
    ("When may you drive on the road shoulder of an expressway?", "Only in an emergency or breakdown", ["When traffic is slow", "To overtake on the left", "To take a phone call"],
     "Driving on the shoulder is an offence and blocks the way for emergency vehicles."),
    ("Your car breaks down on an expressway. What should you do first?", "Move to the road shoulder if you can and switch on your hazard lights",
     ["Stop in your lane and try to repair it", "Walk across the expressway for help", "Reverse to the last exit"],
     "Get off the carriageway, switch on hazard lights, place a warning triangle well behind the car and wait in a safe place."),
    ("Which of these is not allowed on an expressway?", "Reversing or making a U-turn", ["Using the right lane to overtake", "Using your indicators", "Driving at 80 km/h where the limit is 90"],
     "Never reverse, make a U-turn or stop on the carriageway of an expressway."),
    ("When you join an expressway from a slip road, what should you do?", "Use the acceleration lane to match your speed and merge into a safe gap",
     ["Stop at the end of the slip road", "Drive straight into the left lane", "Sound your horn and merge"], "Build up speed in the acceleration lane and merge without forcing others to brake."),
    ("You have missed your exit on an expressway. What should you do?", "Go on to the next exit", ["Stop and reverse to the exit", "Make a U-turn across the divider", "Cross the road shoulder to the exit"],
     "Never reverse or turn back on an expressway; take the next exit."),
    ("What should you do when you drive into a road tunnel?", "Switch on your headlights and keep a safe distance", ["Switch off your headlights", "Stop to let your eyes adjust", "Overtake as many vehicles as possible"],
     "Use headlights in tunnels, keep your distance and do not change lanes across continuous lines."),
    ("Why should you check your blind spot before changing lanes?", "Your mirrors may not show a vehicle close beside you", ["To see the road signs", "Because mirrors are not allowed", "To look at your passengers"],
     "A quick look over your shoulder shows vehicles hidden in your blind spot."),
    ("Who can help you if your vehicle breaks down on an expressway?", "The expressway's patrol team, called through its emergency hotline", ["Any passing driver who stops in the lane", "The toll plaza cashier", "Nobody; you must push it off yourself"],
     "Expressway operators run patrol teams and emergency hotlines that are shown on signs along the expressway. For injuries, call 999."),
    ("When may you overtake on the left?", "When the vehicle in front is signalling and turning right", ["Whenever the left lane is clear", "When you are late", "On the road shoulder"],
     "In general overtake on the right. Passing on the left is allowed when the vehicle in front is turning right and there is room."),
]
LANE_TF = [
    "you should normally drive in the [left|right|centre|bus] lane",
    "you should normally overtake on the [right|left|road shoulder|footpath]",
    "staying in the right lane when not overtaking is called [road hogging|tailgating|lane splitting|merging]",
    "the road shoulder of an expressway is for [emergencies and breakdowns|overtaking|slow traffic|parking]",
    "on an expressway you must never [reverse or make a U-turn|use your indicators|keep left|overtake on the right]",
    "if you miss your exit on an expressway you should [take the next exit|reverse|U-turn|stop]",
    "when joining an expressway you should use the [acceleration lane|road shoulder|right lane|bus lane] to build up speed",
    "in a road tunnel you should switch on your [headlights|hazard lights|fog lights only|interior light]",
    "before changing lanes you should check your mirrors and your [blind spot|speedometer|fuel gauge|radio]",
    "the hotline number for help on an expressway is shown [on signs along the expressway|only on the toll receipt|on your driving licence|nowhere]",
    "you may pass on the left when the vehicle in front is [turning right|slow|a bus|a taxi]",
    "after overtaking you should [move back to the left|stay in the right lane|brake hard|switch on hazard lights]",
]

LX = [("You are on an expressway and the car in front is driving slowly in the left lane.", "Check mirrors, signal and overtake on the right when safe",
       ["Overtake on the road shoulder", "Flash your lights and tailgate it", "Overtake on the left lane edge"]),
      ("You have finished overtaking a lorry on the expressway.", "Signal and move back to the left lane when safe", ["Stay in the right lane", "Brake in front of the lorry", "Cut in quickly"]),
      ("Traffic on the expressway has stopped because of an accident ahead.", "Stay in your lane and keep the road shoulder clear for emergency vehicles",
       ["Drive along the road shoulder", "Reverse to the last exit", "Get out and walk to look"]),
      ("You are about to enter the SMART Tunnel in Kuala Lumpur.", "Switch on your headlights and keep a safe gap", ["Switch off your headlights", "Speed up to get through quickly", "Stop at the entrance"]),
      ("A car in the right lane wants to move into your lane and is signalling.", "Ease off and let it in safely", ["Speed up to close the gap", "Sound your horn", "Brake hard"]),
      ("You feel very sleepy on a long expressway drive.", "Leave at the next exit and rest", ["Stop on the road shoulder to sleep", "Open the window and keep going", "Drive faster to get home sooner"]),
      ("Your car has a flat tyre on the expressway.", "Move onto the road shoulder, switch on hazard lights and get help", ["Change the tyre in your lane", "Keep driving at speed", "Stop in the right lane"]),
      ("You see a slow-moving vehicle ahead that is signalling to turn right.", "Pass on its left if there is room and it is safe", ["Overtake on the right", "Sound your horn", "Push it with your car"])]


def lanes(R, lv):
    q, a, w = R.choice(LX)
    return item(q + " What should you do?", a, list(w), a + ".")


EXP = ["the North–South Expressway (E1)", "the North–South Expressway (E2)", "the ELITE (E6)", "the LDP", "the NPE", "the MEX", "the DUKE", "the SKVE", "the East Coast Expressway (E8)", "the KESAS"]
ACTS = [("stop on the road shoulder to answer a phone call", False, "The shoulder is only for emergencies and breakdowns."),
        ("reverse a short way to the exit you missed", False, "Never reverse on an expressway."),
        ("make a U-turn through a gap in the divider", False, "U-turns are not allowed on expressways."),
        ("stop on the shoulder because the engine has failed", True, "A breakdown is an emergency; use hazard lights and stay safe."),
        ("overtake a slow lorry using the right lane", True, "Overtake on the right when it is safe, then move back to the left."),
        ("drive along the shoulder to get past a jam", False, "Driving on the shoulder is an offence and blocks emergency vehicles."),
        ("stop in the left lane to let a passenger out", False, "Do not stop on the carriageway of an expressway."),
        ("keep driving in the right lane although you are not overtaking", False, "That is road hogging. Move back to the left."),
        ("leave at the next exit because you feel sleepy", True, "Taking a break when tired is the right thing to do."),
        ("switch on your headlights in the tunnel", True, "Use headlights in road tunnels.")]


def exway(R, lv):
    e = R.choice(EXP)
    act, ok, why = R.choice(ACTS)
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only at night", "Only if no police car is around"] if x != a]
    return item("On the %s, may you %s?" % (e, act), a, w, why)


INTENT = [("turn right at the next junction", "the right lane"), ("turn left at the next junction", "the left lane"), ("go straight on and keep a steady speed", "the left lane"),
          ("overtake a slow vehicle", "the lane to the right of it, then back to the left"), ("leave the expressway at the next exit on the left", "the left lane, moving across early")]


def lanes2(R, lv):
    i, a = R.choice(INTENT)
    n = R.choice([2, 3, 4])
    w = [x for x in ["the right lane", "the left lane", "the lane to the right of it, then back to the left", "the left lane, moving across early", "any lane, changing at the last moment",
                     "the road shoulder"] if x != a]
    R.shuffle(w)
    return item("You are on a road with %d lanes in your direction and want to %s. Which lane should you use?" % (n, i), a[0].upper() + a[1:], [x[0].upper() + x[1:] for x in w[:3]],
                "Keep left normally, use the right lane to turn right or overtake, and get into the correct lane early.")


# ================================================================ parking
PARK_QA = [
    ("Where must you not park?", "Near a junction, at a bus stop or in front of a fire hydrant", ["In a marked parking bay", "In a shopping centre car park", "In a paid parking bay with the charge paid"],
     "Parking near a junction blocks the view of other road users; at a bus stop it blocks buses; at a hydrant it blocks the fire brigade."),
    ("May you park beside another vehicle that is parked at the kerb (double parking)?", "No", ["Yes, for up to 10 minutes", "Yes, with hazard lights on", "Yes, at night"],
     "Double parking blocks traffic and is not allowed."),
    ("What must you do before leaving your parked car?", "Apply the handbrake, switch off the engine and lock the car", ["Leave the engine running", "Leave the keys inside", "Leave the windows open"],
     "Never leave a car unattended with the engine running."),
    ("Before opening your door on the road side, what should you do?", "Check for motorcyclists and traffic behind", ["Open it quickly", "Sound your horn", "Signal right"],
     "Look in your mirror and over your shoulder before opening the door; motorcycles often pass close to parked cars."),
    ("Where must you not park?", "On a pedestrian crossing or close to it", ["In a marked parking bay", "In a car park", "On a road with no lines and no signs"],
     "Never park on or near a crossing where you block the view of pedestrians."),
    ("May you park on a grass verge or the footpath?", "No", ["Yes, if the road is narrow", "Yes, for a short time", "Yes, on Sundays"], "Parking on a grass verge or footpath blocks pedestrians and is an offence."),
    ("What should you do when parking on a downhill slope next to a kerb?", "Turn your front wheels towards the kerb and apply the handbrake",
     ["Turn the wheels away from the kerb", "Leave the car in neutral", "Leave the wheels straight with no handbrake"],
     "If the car rolls, the wheel will stop against the kerb."),
    ("May you stop on double yellow lines to drop off a passenger?", "No, you must not stop there", ["Yes, for up to 15 minutes", "Yes, to buy a drink", "Yes, with hazard lights on"],
     "Double yellow lines mean no stopping or parking at any time."),
    ("Where may you park in a town?", "In a marked parking bay, paying any charge shown", ["Anywhere with hazard lights on", "On a single yellow line for an hour", "At a bus stop at night"],
     "Use marked bays and pay with the local council's parking coupon or app where a charge applies."),
    ("May you park in a bay for disabled people if you do not have the permit?", "No", ["Yes, for 10 minutes", "Yes, if the car park is full", "Yes, at night"],
     "Bays for disabled people are only for vehicles carrying a person with the permit."),
]
PARK_TF = [
    "you must not park in front of [a fire hydrant|a marked parking bay|a paid parking bay|a car park]",
    "double parking beside a parked vehicle is [not allowed|allowed for 10 minutes|allowed at night|allowed with hazard lights]",
    "before leaving your car you should switch off the engine and [apply the handbrake|leave the keys in|open the windows|leave the lights on]",
    "before opening your door you should check for [motorcyclists and traffic behind|pedestrians on the far side|road signs|your fuel level]",
    "parking on a grass verge is [an offence|allowed at night|allowed on Sundays|allowed for taxis]",
    "parking on a pedestrian crossing is [not allowed|allowed for 5 minutes|allowed at night|allowed on weekends]",
    "when parking downhill next to a kerb you turn the front wheels [towards the kerb|away from the kerb|straight|to the right]",
    "on double yellow lines you [must not stop or park|may park for an hour|may stop to buy a drink|may park at night]",
    "bays for disabled people may be used only by vehicles [with the permit|that stop for 10 minutes|at night|with hazard lights on]",
]

PLACES = [("in a marked parking bay with the parking charge paid", True, "Marked bays are for parking, as long as you pay any charge."),
          ("right in front of a fire hydrant", False, "Keep fire hydrants clear for the fire brigade."),
          ("beside a car already parked at the kerb", False, "Double parking is not allowed."),
          ("on a grass verge", False, "Parking on a grass verge is an offence."),
          ("on a road with double continuous white lines in the centre", False, "You must not park beside double continuous white lines."),
          ("at a bus stop", False, "Do not park at a bus stop; buses need it."),
          ("on double yellow lines", False, "Double yellow lines mean no stopping or parking."),
          ("right at the corner of a junction", False, "Parking near a junction blocks the view of other road users."),
          ("in a bay for disabled people without a permit", False, "Those bays are only for vehicles with the permit."),
          ("in a shopping centre car park", True, "Car parks are for parking; follow their rules and charges."),
          ("on a pedestrian crossing", False, "Never park on a crossing."),
          ("on a road with no lines and no signs, well away from junctions", True, "You may park there if no rule forbids it and you do not block anyone.")]


def park_dist(R, lv):
    where, ok, why = R.choice(PLACES)
    a = "Yes, if no other rule forbids it" if ok else "No"
    w = [x for x in ["Yes, if no other rule forbids it", "No", "Only for 15 minutes", "Only with hazard lights on"] if x != a]
    return item("You want to park %s. May you?" % where, a, w, why)


def park_scene(R, lv):
    where, ok, why = R.choice(PLACES)
    act = R.choice(["park for 20 minutes", "leave your car while you buy nasi lemak", "park for an hour", "leave your car while you pray at the mosque"])
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only for 10 minutes", "Only on weekends"] if x != a]
    return item("You stop %s and want to %s. May you?" % (where, act), a, w, why)


UNITS = [
    U("junctions-and-giving-way", 1, "Junctions, Roundabouts and Giving Way: U-Turns, Arrows and Buses", "Junctions and Giving Way",
      "KPP theory test practice on junctions, roundabouts, right-turn arrows, left turns at any time with caution, U-turns and giving way to pedestrians and emergency vehicles, with 1000 questions.",
      "No signs or lights: give way to the right", "Uncontrolled junctions, roundabouts, right-turn arrows, left turns on red where a sign allows, U-turns and giving way to pedestrians and ambulances.",
      "Rules for junctions, roundabouts, turning and giving way",
      ["At a junction with no signs or lights, <b>give way to traffic from your right</b>.",
       "Make a <b>U-turn</b> only at a U-turn point where it is not prohibited.",
       "With right-turn arrows, turn right <b>only on the green arrow</b>. On a plain green light, give way to oncoming traffic."],
      [("You reach an uncontrolled junction at the same time as a car on your right. Who goes first?", ["Give way to traffic from the right"], "The car on your right")],
      ["Making a U-turn where a no U-turn sign is shown.", "Turning right across oncoming traffic on a plain green light.", "Turning left on red without a sign that allows it."],
      [("Can I turn left on a red light?", "Only where a sign says you may turn left at any time with caution, and you must still give way to pedestrians and other traffic."),
       ("Who goes first at a roundabout?", "Traffic already on the roundabout coming from your right.")],
      dict(qa=JUNC_QA, tf=JUNC_TF, topic="junctions and giving way"),
      [(16, ctx(junction, GEN)), (40, ctx(junction2, GEN)), (14, ctx(qa_ctx(JUNC_QA), GEN))]),
    U("speed-and-following-distance", 2, "Speed Limits, Following Distance and Stopping Distance", "Speed and Following Distance",
      "KPP theory test practice on the national speed limits, the two-second rule and thinking and braking distances, with 1000 questions and answers.",
      "Keep at least a two-second gap", "National speed limits on expressways, federal roads and towns, the two-second rule and stopping distances.",
      "Speed limits, safe following distance and stopping distance",
      ["National limits: <b>110 km/h</b> on expressways, <b>90 km/h</b> on federal and state roads, <b>60 km/h</b> in towns.",
       "Keep a <b>two-second gap</b> on a dry road and at least <b>four seconds</b> in the rain.",
       "Stopping distance = thinking distance + braking distance. <b>Double the speed, four times the braking distance.</b>"],
      [("At 72 km/h, how many metres is a two-second gap?", ["72 km/h = 20 m per second", "2 × 20 = 40"], "About 40 m")],
      ["Treating the speed limit as a target in the rain.", "Keeping the same gap on a wet road.", "Thinking braking distance doubles when the speed doubles."],
      [("How do I measure two seconds?", "When the car in front passes a fixed point, say “only a fool breaks the two-second rule”. You should not reach the point before you finish."),
       ("Does a lower speed limit sign replace the national limit?", "Yes. Where a sign shows a lower limit, that limit applies on that stretch of road.")],
      dict(qa=SPEED_QA, tf=SPEED_TF, topic="speed and following distance"),
      [(16, ctx(gap, GEN)), (14, ctx(think_dist, GEN)), (12, ctx(brake_mult, GEN)), (14, ctx(D1.speed_scene, GEN)), (12, ctx(D1.road_type, GEN)),
       (10, ctx(stop_sum, GEN)), (14, ctx(qa_ctx(SPEED_QA), GEN)), (10, ctx(cond, [x for x in GEN if "rain" not in x and "night" not in x and "traffic" not in x]))]),
    U("lanes-overtaking-and-expressways", 3, "Lanes, Overtaking, Expressways and Tunnels", "Lanes, Overtaking and Expressways",
      "KPP theory test practice on keeping left, overtaking, road hogging, joining and leaving expressways, breakdowns and road tunnels, with 1000 questions.",
      "Keep left; overtake on the right", "Lane discipline, overtaking, road hogging, slip roads, the road shoulder, breakdowns and driving in tunnels.",
      "Lane discipline, overtaking and driving on expressways and in tunnels",
      ["<b>Keep left</b>. Use the right lane to overtake, then move back.",
       "On an expressway, <b>never stop, reverse or make a U-turn</b> on the carriageway. Use the shoulder only in an emergency.",
       "In tunnels, switch on your <b>headlights</b> and keep your distance."],
      [("You missed your exit on the North–South Expressway. What do you do?", ["You must not reverse or turn back on an expressway"], "Go on to the next exit")],
      ["Staying in the right lane after overtaking.", "Using the road shoulder in a jam.", "Reversing to a missed exit."],
      [("May I overtake on the left?", "Normally no. You may pass on the left when the vehicle in front is turning right and there is enough room."),
       ("Who do I call if I break down on an expressway?", "Call the expressway operator's emergency hotline shown on the signs along the road. If anyone is hurt, call 999.")],
      dict(qa=LANE_QA, tf=LANE_TF, topic="lanes, overtaking and expressways"),
      [(16, ctx(lanes, GEN)), (30, ctx(lanes2, GEN)), (14, ctx(qa_ctx(LANE_QA), GEN)), (14, ctx(exway, GEN))]),
    U("parking-and-stopping", 4, "Parking and Stopping: Junctions, Bus Stops, Hydrants and Lines", "Parking and Stopping",
      "KPP theory test practice on parking and stopping rules: junctions, bus stops, fire hydrants, double parking, yellow lines, slopes and bays for disabled people.",
      "Park only where you block no one", "Where you must not park, double parking, grass verges, crossings, lines that ban parking and stopping, and leaving the car safely.",
      "Rules for parking and stopping",
      ["Do not park <b>near a junction</b>, <b>at a bus stop</b>, in front of a <b>fire hydrant</b> or on a <b>pedestrian crossing</b>.",
       "<b>Double parking</b> and parking on <b>grass verges</b> are not allowed. <b>Double yellow lines</b>: no stopping or parking.",
       "Before opening your door, <b>check for motorcyclists</b> and traffic behind."],
      [("You want to leave your car beside a car already parked at the kerb. Is that allowed?", ["That is double parking", "It blocks a traffic lane"], "No")],
      ["Double parking for a few minutes outside a shop.", "Leaving the engine running while you go into a shop.", "Opening the door without checking for motorcyclists."],
      [("Can I stop at a bus stop to drop someone off?", "No. Bus stops are for buses; find a safe place where stopping is allowed."),
       ("Which way do I turn the wheels when parking on a slope?", "Downhill next to a kerb: towards the kerb. Always apply the handbrake.")],
      dict(qa=PARK_QA, tf=PARK_TF, topic="parking and stopping"),
      [(20, ctx(park_dist, GEN)), (20, ctx(park_scene, GENT)), (14, ctx(qa_ctx(PARK_QA), GEN)), (10, ctx(D1.parking_scene, GENT))]),
]
