# -*- coding: utf-8 -*-
"""Australian Driver Knowledge Test practice, part 2: road rules (drv.py au road-rules)."""
import drv
from sci_common import item
from us_dmv import near, cap
import au_drv_q as Q
from au_drv_d1 import school_time


def U(*a, **k):
    return drv.U("au", *a, **k)


def pick3(R, opts, a):
    w = [x for x in opts if x != a]
    R.shuffle(w)
    return w[:3]


# ================================================================ intersections and giving way
JUNC_QA = [
    ("At an intersection with no signs or signals, who must you give way to?", "Vehicles on your right, and oncoming vehicles if you are turning right",
     ["Vehicles on your left", "Only trucks and buses", "No one, if you arrive first"],
     "At an uncontrolled intersection (not a T-intersection), give way to vehicles approaching from your right. When turning right, also give way to oncoming vehicles going straight or turning left."),
    ("At a T-intersection with no signs, who has priority?", "Vehicles on the road that continues (the top of the T)",
     ["Vehicles on the road that ends", "The vehicle that arrives first", "Vehicles turning right"],
     "Drivers on the terminating road (the stem of the T) must give way to vehicles on the continuing road."),
    ("When you turn left or right at an intersection, who must you give way to?", "Pedestrians crossing the road you are turning into",
     ["Only pedestrians in your lane", "No one, if your light is green", "Only cyclists"],
     "Turning drivers must give way to pedestrians at or near the intersection who are crossing the road they are entering."),
    ("You are entering a roundabout. Who must you give way to?", "All vehicles already on the roundabout",
     ["Vehicles entering from your left", "Only trucks", "No one; vehicles on the roundabout must give way to you"],
     "Give way to every vehicle already in the roundabout, and to pedestrians if required."),
    ("Which way does traffic go around a roundabout in Australia?", "Clockwise (to the left)", ["Anticlockwise (to the right)", "Either way", "The way the first car goes"],
     "Australians drive on the left, so traffic travels clockwise around a roundabout."),
    ("You will leave a roundabout at the first exit (turning left). How should you signal?", "Signal left as you approach and while on the roundabout",
     ["Signal right as you approach", "Give no signal", "Signal left only after you leave"],
     "To turn left at a roundabout, approach in the left lane (unless marked otherwise) and signal left."),
    ("You are going straight through a roundabout. How should you signal?", "No signal on the approach, then signal left before you exit if practicable",
     ["Signal right on the approach", "Signal left on the approach", "Use hazard lights while on the roundabout"],
     "Going straight, you do not signal on the approach, but you signal left just before you leave, if it is practicable."),
    ("You are turning right at a roundabout (an exit more than halfway around). How should you approach?", "Approach from the right lane, signalling right, then signal left before you exit",
     ["Approach from the left lane with no signal", "Signal left all the way around", "Signal right only after you enter"],
     "Signal right on the approach and in the roundabout, and signal left before you exit if practicable."),
    ("How long must you signal before you pull out from the kerb or a parked position?", "At least 5 seconds", ["At least 1 second", "No signal is needed", "At least 30 seconds"],
     "Signal for at least 5 seconds before moving off from the side of the road, so others know what you plan to do."),
    ("You are driving out of a driveway onto a road. Who must you give way to?", "Pedestrians on the footpath and all vehicles on the road",
     ["Only vehicles coming from the left", "No one, if you go slowly", "Only buses"],
     "When entering a road from a driveway, car park or other place off the road, give way to pedestrians and to all vehicles on the road."),
    ("When may you make a U-turn at an intersection with traffic lights?", "Only where a U TURN PERMITTED sign is shown", ["At any time when the light is green", "Only at night", "Never"],
     "You must not make a U-turn at traffic lights unless a sign permits it."),
    ("What must you have before making a U-turn?", "A clear view of approaching traffic, and you must give way to all vehicles and pedestrians",
     ["Only a sign that says U-TURN", "Permission from the car behind", "Your hazard lights on"],
     "Make a U-turn only where it is allowed, when you can see far enough to do it safely, giving way to everyone."),
    ("What does a give way line (broken line across your lane) mean?", "Give way at the line; stop only if you need to", ["Always stop at the line", "You have priority", "Parking is allowed"],
     "The give way line shows where to give way. You stop only if there is traffic or a pedestrian to give way to."),
    ("At a stop sign, after stopping, who do you give way to?", "All vehicles on the road you are entering or crossing, and pedestrians",
     ["Only vehicles on your right", "Only vehicles turning", "No one once you have stopped"],
     "After stopping, you must give way to every vehicle and pedestrian with priority before you go."),
    ("You are turning right at an intersection and an oncoming car is turning left into the same road. Who gives way?", "You give way to the oncoming car",
     ["The oncoming car gives way to you", "Whoever is faster goes first", "Both cars must stop"],
     "A driver turning right gives way to oncoming vehicles going straight or turning left."),
    ("When may you enter an intersection?", "Only if there is room to drive through it without stopping in it",
     ["Whenever your light is green", "Whenever the car in front goes", "At any time if you signal"],
     "Do not enter an intersection if you would block it, even on a green light."),
    ("When must you give way to a bus?", "When it signals to pull out from a stop in a built-up area and shows a GIVE WAY TO BUSES sign",
     ["Never; buses must give way to cars", "Only on country roads", "Only when it sounds its horn"],
     "In built-up areas you must give way to a bus that is signalling to move off from a bus stop and displays a give way to buses sign."),
]
JUNC_TF = [
    "at an intersection with no signs or signals, you give way to vehicles on your [right|left|behind you|nobody]",
    "at a T-intersection, drivers on the road that ends must give way to drivers on the [continuing road|road that ends|footpath|bus lane]",
    "drivers turning at an intersection must give way to [pedestrians crossing the road they enter|nobody|only children|only cyclists]",
    "at a roundabout you give way to vehicles [already on the roundabout|entering on your left|behind you|parked nearby]",
    "in Australia, traffic goes around a roundabout [clockwise|anticlockwise|either way|in the direction of the first car]",
    "when going straight through a roundabout, you signal [left before you exit|right on the approach|left on the approach|with hazard lights]",
    "to turn right at a roundabout, you approach in the [right lane, signalling right|left lane, signalling left|left lane with no signal|right lane with hazard lights]",
    "you must signal for at least [5 seconds|1 second|10 seconds|30 seconds] before pulling out from the kerb",
    "when leaving a driveway you must give way to [pedestrians and all vehicles on the road|only vehicles on the left|nobody|only buses]",
    "you may make a U-turn at traffic lights only if [a U TURN PERMITTED sign is shown|the light is green|it is after midnight|no cars are behind you]",
    "a driver turning right must give way to oncoming vehicles [going straight or turning left|that are smaller|that are slower|only at night]",
    "you must not enter an intersection if you [cannot drive through it without stopping in it|are turning left|have a green light|are in the left lane]",
    "in a built-up area you must give way to a bus signalling to pull out from a [bus stop|car park|taxi rank|loading zone] when it shows a give way to buses sign",
    "after stopping at a stop sign, you must give way to [vehicles and pedestrians with priority|nobody|only vehicles on your left|only trucks]",
    "a broken line across your lane at an intersection is a [give way line|stop line|parking line|bus line]",
    "you must not make a U-turn across a [continuous dividing line|broken lane line|give way line|bicycle symbol]",
]

POS = {"from your right": "R", "from your left": "L", "from the opposite direction": "O"}
MV = {"going straight": "S", "turning left": "LT", "turning right": "RT"}


def uncontrolled(R, lv):
    """intersection with no signs or lights (not a T): who goes first?"""
    me = R.choice(list(MV))
    pos = R.choice(list(POS))
    oth = R.choice(list(MV))
    p, m, o = POS[pos], MV[me], MV[oth]
    if p == "R":
        if m == "LT" and o == "RT":
            return None
        a = "I give way to the other car"
        why = "At an intersection without signs or signals, give way to vehicles coming from your right."
    elif p == "L":
        if o == "LT":
            return None
        a = "The other car gives way to me"
        why = "The vehicle on the left must give way to you, because you are on its right."
        if m == "RT":
            return None
    else:
        if m == "RT" and o in ("S", "LT"):
            a, why = "I give way to the other car", "A driver turning right gives way to oncoming vehicles going straight or turning left."
        elif o == "RT" and m in ("S", "LT"):
            a, why = "The other car gives way to me", "The oncoming driver turning right must give way to you, because you are going straight or turning left."
        else:
            return None
    w = [x for x in ["I give way to the other car", "The other car gives way to me", "Whoever is going faster goes first", "We both stop and wave each other on"] if x != a]
    return item("You are at a crossroads with no signs or traffic lights, %s. Another car is coming %s and is %s. Who must give way?" % (me, pos, oth), a, w, why)


def t_int(R, lv):
    on_top = R.random() < 0.5
    me = R.choice(["turn left", "turn right"]) if not on_top else R.choice(["go straight past the side road", "turn right into the side road", "turn left into the side road"])
    oth = (R.choice(["coming from your right along the continuing road", "coming from your left along the continuing road"]) if not on_top
           else R.choice(["waiting to come out of the side road", "about to turn out of the side road"]))
    if not on_top:
        a = "I give way to the other car"
        why = "At a T-intersection, drivers on the terminating road (the stem of the T) give way to vehicles on the continuing road."
    elif me == "turn right into the side road" and R.random() < 0.5:
        oth = "coming towards you on the continuing road, going straight"
        a = "I give way to the other car"
        why = "You are turning right, so you give way to oncoming vehicles going straight on the continuing road."
    else:
        a = "The other car gives way to me"
        why = "You are on the continuing road; drivers coming out of the terminating road must give way to you."
    road = "the road that ends (the stem of the T)" if not on_top else "the continuing road (the top of the T)"
    w = [x for x in ["I give way to the other car", "The other car gives way to me", "The car on the left always goes first", "Whoever arrives first goes first"] if x != a]
    return item("At a T-intersection with no signs, you are on %s and want to %s. Another car is %s. Who must give way?" % (road, me, oth), a, w, why)


EXITS = {"the first exit (turning left)": ("left", "left", "Approach in the left lane, signalling left"),
         "straight ahead": ("none", "left", "Approach in either lane (unless marked), with no signal on the approach"),
         "the exit three-quarters of the way around (turning right)": ("right", "left", "Approach in the right lane, signalling right"),
         "all the way around to go back the way you came (a U-turn)": ("right", "left", "Approach in the right lane, signalling right")}


def roundabout(R, lv):
    ex = R.choice(list(EXITS))
    sig, out, a = EXITS[ex]
    if R.random() < 0.55:
        w = near(R, [v[2] for k, v in EXITS.items() if v[2] != a] + ["Approach in the left lane, signalling right", "Approach in the right lane, signalling left"], a)
        return item("You are approaching a single-lane-each-way roundabout with two approach lanes, and you will take %s. How should you approach?" % ex, a, w,
                    "Left turn: left lane, signal left. Straight: no signal on the approach. Right turn or U-turn: right lane, signal right. In every case, signal left before you exit if practicable.")
    a = "Signal left, if practicable"
    w = ["Signal right", "Give no signal", "Turn on your hazard lights"]
    return item("You entered a roundabout to take %s. What should you do just before you exit?" % ex, a, w,
                "Whatever your exit, signal left just before you leave the roundabout, if it is practicable, so others know you are leaving.")


ROUND_SIT = [("A car is already on the roundabout, coming from your right.", "Give way to the car on the roundabout"),
             ("A car is waiting to enter from the road on your left.", "Enter if the way is clear; the car on your left is not yet on the roundabout"),
             ("A cyclist is already riding around the roundabout.", "Give way to the cyclist on the roundabout"),
             ("A pedestrian is crossing the road just before the roundabout.", "Stop and let the pedestrian cross"),
             ("The roundabout is empty.", "Enter when it is safe, signalling as needed"),
             ("A truck on the roundabout is using both lanes to get around.", "Wait until the truck has passed")]


def round_scene(R, lv):
    s, a = R.choice(ROUND_SIT)
    w = near(R, [x[1] for x in ROUND_SIT if x[1] != a] + ["Speed up to get onto the roundabout first", "Sound your horn and enter"], a)
    return item("You are about to enter a roundabout. %s What should you do?" % s, a, w,
                "Give way to all vehicles (including bicycles) already on the roundabout, and to pedestrians crossing. Long vehicles may need both lanes.")


UT = [("at traffic lights with no sign", False, "You must not make a U-turn at traffic lights unless a U TURN PERMITTED sign is shown."),
      ("at traffic lights with a U TURN PERMITTED sign, when it is safe", True, "A U TURN PERMITTED sign allows it, giving way to all vehicles and pedestrians."),
      ("across a continuous white dividing line", False, "You must not cross a continuous dividing line to make a U-turn."),
      ("on a quiet street with a broken centre line, a clear view and no traffic", True, "U-turns are allowed where no sign or line forbids them, if you have a clear view and give way."),
      ("where a NO U-TURN sign is shown", False, "Obey the sign: no U-turns there."),
      ("just past the crest of a hill where you cannot see oncoming traffic", False, "You need a clear view of approaching traffic to make a U-turn safely."),
      ("on a one-way street", False, "A U-turn on a one-way street would put you against the traffic."),
      ("at an intersection without lights, with a clear view and no sign against it", True, "You may make a U-turn at an intersection without lights if it is safe and not prohibited.")]


def uturn(R, lv):
    w_, ok, why = R.choice(UT)
    a = "Yes, giving way to all vehicles and pedestrians" if ok else "No"
    w = [x for x in ["Yes, giving way to all vehicles and pedestrians", "No", "Only if you use your hazard lights", "Only between midnight and 6 am"] if x != a]
    return item("May you make a U-turn %s?" % w_, a, w, why)


def signal_time(R, lv):
    v = R.choice([2, 3, 4, 5, 6, 8, 10])
    ok = v >= 5
    a = "Yes" if ok else "No, at least 5 seconds is needed"
    w = [x for x in ["Yes", "No, at least 5 seconds is needed", "No, at least 30 seconds is needed", "No signal is needed at all"] if x != a]
    who = R.choice(["You are parked at the kerb and want to pull out into traffic.", "You are stopped on the side of a country road and want to move off.",
                    "You have finished parallel parking a delivery and want to drive off."])
    return item("%s You signal for %d seconds before moving. Is that enough?" % (who, v), a, w,
                "When moving off from the side of the road or a parked position, signal for at least 5 seconds.")


# ================================================================ speed and following distance
SPEED_QA = [
    ("What is the highest speed a learner (L) driver may drive in NSW?", "90 km/h", ["80 km/h", "100 km/h", "110 km/h"],
     "Learner drivers must not drive faster than 90 km/h, even where the speed limit is higher."),
    ("What is the highest speed a P1 (red P) driver may drive in NSW?", "90 km/h", ["100 km/h", "80 km/h", "110 km/h"],
     "P1 drivers are limited to 90 km/h, and must also obey lower posted limits."),
    ("What is the highest speed a P2 (green P) driver may drive in NSW?", "100 km/h", ["90 km/h", "110 km/h", "80 km/h"],
     "P2 drivers are limited to 100 km/h, even on roads signed 110 km/h."),
    ("How far behind the vehicle in front should you stay in good conditions?", "At least 3 seconds", ["At least 1 second", "At least 10 seconds", "About one car length"],
     "Pick a fixed point; when the car ahead passes it, count. You should not reach it in less than 3 seconds."),
    ("How should you change your following distance in rain, at night or on gravel?", "Increase it to at least 4 seconds", ["Keep it at 1 second", "Reduce it so you can see the car's lights", "It does not need to change"],
     "In poor conditions you need more time to see and stop, so leave a bigger gap."),
    ("What happens to your stopping distance if you double your speed?", "It increases a lot more than double, because braking distance increases about four times",
     ["It stays the same", "It exactly doubles", "It halves"],
     "Reaction distance doubles, but braking distance increases about four times when speed doubles."),
    ("What is reaction distance?", "The distance you travel between seeing a hazard and starting to brake",
     ["The distance needed to stop once you brake", "The distance to the car in front", "The length of a skid mark"],
     "Total stopping distance = reaction distance + braking distance."),
    ("Is the speed limit a safe speed in all conditions?", "No; it is the maximum in good conditions, and you must drive slower when conditions are poor",
     ["Yes, you must always drive at the limit", "Yes, unless a police car is present", "No; you may go 10 km/h over in good weather"],
     "Adjust your speed for weather, traffic, road surface and visibility."),
    ("What is the speed limit in a shared zone?", "10 km/h", ["20 km/h", "40 km/h", "50 km/h"], "Shared zones have a 10 km/h limit; pedestrians have priority."),
    ("You are driving past a school bus that has its 40 km/h lights flashing. How fast may you go?", "No more than 40 km/h",
     ["The normal limit, if no children are seen", "No more than 60 km/h", "You must stop until the bus leaves"],
     "When the lights on the back of a school bus are flashing, slow to 40 km/h when passing it in either direction, because children may be crossing."),
    ("When must you slow to 40 km/h when passing a stationary emergency vehicle in NSW?", "When it is showing flashing blue or red lights",
     ["Only if police tell you to", "Only at night", "Never; you may pass at the normal limit"],
     "Slow to 40 km/h when passing stationary emergency vehicles with flashing blue or red lights (and tow trucks and roadside assistance vehicles with flashing lights)."),
    ("What is the default speed limit on a road in a built-up area in NSW?", "50 km/h", ["60 km/h", "40 km/h", "70 km/h"],
     "Unless a sign shows another limit, the limit in a built-up area is 50 km/h."),
    ("Why is speeding a major cause of crashes?", "You have less time to react, need further to stop and hit harder if you crash",
     ["It makes your tyres hotter", "It uses more fuel", "Speed cameras distract drivers"],
     "Higher speed means more reaction distance, more braking distance and much more crash energy."),
    ("What does the three-second rule help you keep?", "A safe gap to the vehicle in front", ["A legal speed", "A safe distance from parked cars", "Enough fuel for the trip"],
     "Three seconds gives you time to react and stop if the vehicle ahead stops suddenly."),
    ("When must you drive slower than the posted speed limit?", "When conditions such as rain, fog, traffic or a poor road surface make the limit unsafe",
     ["Never; the limit is the speed you must drive", "Only when a police car is behind you", "Only in school zones"],
     "The speed limit is the maximum. Choose a lower speed when conditions call for it."),
]
SPEED_TF = [
    "learner drivers in NSW must not drive faster than [90 km/h|80 km/h|100 km/h|110 km/h]",
    "P1 drivers in NSW must not drive faster than [90 km/h|100 km/h|80 km/h|110 km/h]",
    "P2 drivers in NSW must not drive faster than [100 km/h|90 km/h|110 km/h|80 km/h]",
    "in good conditions you should keep at least a [3-second|1-second|half-second|10-second] gap to the vehicle in front",
    "in rain or at night you should increase your following gap to at least [4 seconds|2 seconds|1 second|half a second]",
    "if you double your speed, your braking distance becomes about [four times as long|twice as long|the same|half as long]",
    "total stopping distance is reaction distance plus [braking distance|following distance|parking distance|lane width]",
    "the speed limit is the [maximum speed in good conditions|speed you must always drive|minimum speed|advised speed for trucks]",
    "when the 40 km/h lights on a school bus are flashing, you must not pass it faster than [40 km/h|25 km/h|60 km/h|80 km/h]",
    "in NSW you must slow to 40 km/h when passing a stationary emergency vehicle with flashing [blue or red lights|green lights|white lights|headlights on]",
    "in a shared zone the speed limit is [10 km/h|20 km/h|30 km/h|40 km/h]",
    "the default speed limit in a built-up area in NSW is [50 km/h|60 km/h|40 km/h|70 km/h]",
    "the default speed limit outside built-up areas in NSW is [100 km/h|110 km/h|90 km/h|80 km/h]",
    "a higher speed means you [need further to stop|stop in a shorter distance|react faster|have more time to react]",
    "reaction distance is the distance travelled [before you start to brake|while braking|after stopping|while reversing]",
]


def gap_calc(R, lv):
    v = R.choice([36, 54, 60, 72, 90, 100, 108])
    s = R.choice([3, 4]) if R.random() < 0.7 else 2
    mps = v / 3.6
    d = int(round(mps * s))
    w = sorted({x for x in (int(round(mps)), int(round(mps * 2)) if s != 2 else int(round(mps * 3)), int(round(v * s / 10.0)), d + 20, int(round(v)) ) if x != d})
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item("You are driving at %d km/h (about %s metres per second). About how far behind the car in front is a %d-second gap?" % (v, ("%.1f" % mps).rstrip("0").rstrip("."), s),
                "About %d metres" % d, ["About %d metres" % x for x in w[:3]],
                "Distance = speed × time: %s m/s × %d s ≈ %d metres." % (("%.1f" % mps).rstrip("0").rstrip("."), s, d))


def react_calc(R, lv):
    v = R.choice([36, 50, 54, 60, 72, 80, 90, 100, 108])
    t = R.choice([1.0, 1.5, 2.0])
    mps = v / 3.6
    d = int(round(mps * t))
    if abs(mps * t - d) > 0.5:
        return None
    w = sorted({x for x in (int(round(mps)), int(round(mps * t * 2)), int(round(v * t)), d + 10, max(2, d - 8)) if x != d})
    R.shuffle(w)
    tt = ("%.1f" % t).rstrip("0").rstrip(".")
    return item("You are driving at %d km/h. Your reaction time is %s second%s. About how far do you travel before you even start to brake?" % (v, tt, "" if t == 1 else "s"),
                "About %d metres" % d, ["About %d metres" % x for x in w[:3]],
                "%d km/h ≈ %s m/s. %s m/s × %s s ≈ %d metres of reaction distance." % (v, ("%.1f" % mps).rstrip("0").rstrip("."), ("%.1f" % mps).rstrip("0").rstrip("."), tt, d))


def double_speed(R, lv):
    b = R.choice([8, 10, 12, 15, 20, 25])
    v1 = R.choice([30, 40, 50, 60])
    k = R.choice([2, 3])
    a = b * k * k
    w = sorted({x for x in (b * k, b + k * 10, b * k * k * 2, b * (k + 1)) if x != a})
    R.shuffle(w)
    return item("At %d km/h a car's braking distance is about %d metres. About what is its braking distance at %d km/h on the same road?" % (v1, b, v1 * k),
                "About %d metres" % a, ["About %d metres" % x for x in w[:3]],
                "Braking distance grows with the square of the speed: %d times the speed gives about %d times the braking distance (%d × %d = %d m)." % (k, k * k, b, k * k, a))


def time_saved(R, lv):
    dist = R.choice([10, 15, 20, 30])
    v1, v2 = R.choice([(100, 110), (60, 70), (90, 100), (50, 60)])
    t1, t2 = dist * 60.0 / v1, dist * 60.0 / v2
    sv = t1 - t2
    if abs(sv - round(sv)) > 0.05 or round(sv) < 1:
        return None
    sv = int(round(sv))
    w = sorted({x for x in (sv * 3, sv + 5, 10, 15, 2 * sv + 1) if x != sv})
    R.shuffle(w)
    return item("You drive %d km at %d km/h instead of %d km/h. About how many minutes do you save?" % (dist, v2, v1), "About %d minute%s" % (sv, "" if sv == 1 else "s"),
                ["About %d minutes" % x for x in w[:3]],
                "At %d km/h: %d km takes %s min; at %d km/h: %s min. The difference is only about %d minute%s, for a much higher crash risk." %
                (v1, dist, ("%.1f" % t1).rstrip("0").rstrip("."), v2, ("%.1f" % t2).rstrip("0").rstrip("."), sv, "" if sv == 1 else "s"))


LICS = [("a learner (L) driver", 90), ("a P1 driver", 90), ("a P2 driver", 100), ("a driver with a full (unrestricted) licence", 999)]
ROADS = [("a motorway signed 110 km/h", 110), ("a country highway with no speed sign, outside a built-up area", 100),
         ("a suburban street with street lights and no speed sign", 50), ("a road signed 80 km/h", 80), ("a road signed 60 km/h", 60),
         ("a highway signed 100 km/h", 100), ("a school zone during school zone times on a road signed 60 km/h", 40), ("a shared zone", 10)]


def max_speed(R, lv):
    lic, cap_ = R.choice(LICS)
    road, lim = R.choice(ROADS)
    a = min(cap_, lim)
    w = sorted({x for x in (lim, cap_ if cap_ < 999 else 110, 90, 100, 110, 60, 50, 40) if x != a})
    w = near(R, ["%d km/h" % x for x in w], "%d km/h" % a)
    why = "The posted or default limit is %d km/h." % lim
    if cap_ < 999:
        why += " %s may not drive faster than %d km/h." % (cap(lic), cap_)
    why += " The lower of the two applies: %d km/h." % a
    return item("You are %s, driving on %s. What is the highest speed you may drive?" % (lic, road), "%d km/h" % a, w, why)


def gap_count(R, lv):
    sec = R.choice([1, 2, 3, 4, 5])
    cond = R.choice([("on a dry, sunny day", 3), ("in heavy rain", 4), ("at night on a country road", 4), ("on a dry suburban road", 3), ("on a gravel road", 4)])
    ok = sec >= cond[1]
    a = "Yes, the gap is big enough" if ok else "No, drop back to a bigger gap"
    w = [x for x in ["Yes, the gap is big enough", "No, drop back to a bigger gap", "Yes, but only if you cover the brake pedal", "No, you should overtake at once"] if x != a]
    return item("You are driving %s. The car in front passes a power pole and you reach the same pole %d second%s later. Is your following distance safe?" % (cond[0], sec, "" if sec == 1 else "s"),
                a, w, "Keep at least 3 seconds in good conditions and at least 4 seconds in rain, at night or on gravel. Here you need at least %d seconds." % cond[1])


# ================================================================ overtaking, lanes and sharing the road
PASS_QA = [
    ("On which side should you normally overtake?", "On the right", ["On the left", "On either side", "On the shoulder"],
     "Overtake on the right. You may overtake on the left only in some cases, such as when the vehicle ahead is turning right."),
    ("When may you overtake on the left?", "When the vehicle in front is turning right or making a U-turn and has signalled, or on a multi-lane road when it is safe",
     ["Whenever the left lane is empty, even on the shoulder", "Never", "Only on gravel roads"],
     "You may pass on the left of a vehicle turning right or making a U-turn, or in a marked lane on a multi-lane road. Never use the shoulder to overtake."),
    ("Another vehicle is overtaking you. What should you do?", "Keep left and do not speed up", ["Speed up so it cannot pass", "Move to the right", "Brake hard"],
     "A driver being overtaken must not increase speed. Keep left and let the vehicle pass."),
    ("May you exceed the speed limit to overtake?", "No, never", ["Yes, by up to 10 km/h", "Yes, if the road is clear", "Yes, on country roads"],
     "The speed limit applies even while you overtake. If you cannot pass within the limit, do not pass."),
    ("When must you not overtake?", "When you cannot see far enough ahead, such as near a crest, a curve or an intersection",
     ["On a straight road with a clear view", "In an overtaking lane", "On a multi-lane road with a clear lane"],
     "Overtake only when you can see that the road ahead is clear for the whole move."),
    ("Two lanes merge into one and there are no lane lines. Who has priority?", "The vehicle that is ahead", ["The vehicle on the right", "The faster vehicle", "The larger vehicle"],
     "Where lane lines end and lanes merge, give way to any vehicle that is ahead of you."),
    ("Your lane is ending and there are lane lines. What must you do to move across?", "Give way to vehicles in the lane you are moving into",
     ["Vehicles in the other lane must let you in", "Stop at the end of your lane", "Sound your horn and move across"],
     "When you change lanes (including when your lane ends and lines are marked), give way to vehicles already in the lane you move into."),
    ("An ambulance with flashing lights and a siren is behind you. What should you do?", "Move out of its path as soon as it is safe, even if you must move onto the kerb side",
     ["Stop where you are, in the lane", "Speed up to stay ahead of it", "Ignore it if your light is green"],
     "You must give way to emergency vehicles. Move out of the way safely; you may cross lines or enter a bus lane if you need to."),
    ("How much room should you give a cyclist when passing in a 60 km/h zone?", "At least 1 metre", ["At least 30 centimetres", "At least 3 metres", "No minimum"],
     "Give at least 1 metre where the limit is 60 km/h or less, and at least 1.5 metres where it is higher."),
    ("How much room should you give a cyclist when passing on a 100 km/h road?", "At least 1.5 metres", ["At least 1 metre", "At least 50 centimetres", "At least 5 metres"],
     "Where the limit is over 60 km/h, leave at least 1.5 metres when passing a cyclist."),
    ("Why should you stay well back from a truck?", "So the truck driver can see you in their mirrors and you can see the road ahead",
     ["So you can use the truck's slipstream", "Trucks must stop quickly", "To be ready to overtake on a curve"],
     "If you cannot see the truck's mirrors, the driver cannot see you."),
    ("A long vehicle with a DO NOT OVERTAKE TURNING VEHICLE sign is turning left from the right lane. What should you do?", "Stay behind it until it has finished turning",
     ["Pass it on the left quickly", "Sound your horn", "Overtake on the right"],
     "Long vehicles may use more than one lane to turn. Do not overtake on the side they are turning towards."),
    ("You are in the right lane of a 100 km/h multi-lane road and not overtaking. What must you do?", "Move back into the left lane when it is safe",
     ["Stay in the right lane", "Slow down to 80 km/h", "Turn on your hazard lights"],
     "On roads with a limit over 80 km/h you must keep left unless you are overtaking, turning right or making a U-turn."),
    ("What should you do before changing lanes?", "Check mirrors and blind spots and signal for long enough to warn others",
     ["Signal and move at the same time", "Just check the rear-view mirror", "Sound your horn"],
     "Mirror, signal, head check for blind spots, then move when there is a safe gap."),
]
PASS_TF = [
    "you should normally overtake on the [right|left|shoulder|footpath]",
    "a driver being overtaken must not [speed up|keep left|keep a steady speed|stay in their lane]",
    "you may not exceed the speed limit [even while overtaking|except when overtaking|on country roads|at night]",
    "where lanes merge with no lane lines, you give way to the vehicle that is [ahead of you|behind you|faster|on your left]",
    "when you change lanes, you must give way to vehicles [in the lane you move into|behind you in your lane|parked nearby|on the footpath]",
    "you must give way to emergency vehicles showing flashing lights or sounding a [siren|horn only|radio|bell]",
    "when passing a cyclist where the limit is 60 km/h or less, leave at least [1 metre|30 centimetres|3 metres|5 metres]",
    "when passing a cyclist where the limit is over 60 km/h, leave at least [1.5 metres|1 metre|50 centimetres|5 metres]",
    "if you cannot see a truck's mirrors, the truck driver [cannot see you|can see you clearly|will stop|will move left]",
    "on a multi-lane road with a limit over 80 km/h, you must keep out of the right lane unless [overtaking, turning right or making a U-turn|it is raining|you are a P driver|you are towing]",
    "before changing lanes you should check your mirrors and [blind spots|tyres|fuel gauge|radio]",
    "you must not overtake near a [crest or curve where you cannot see ahead|long straight with a clear view|marked overtaking lane|multi-lane road with a free lane]",
    "you may overtake on the left of a vehicle that is [turning right and signalling|going straight at the limit|turning left|parked on the right]",
    "you must never overtake by driving on the [road shoulder|right lane of a multi-lane road|overtaking lane|broken line on your side]",
]

SPACE = [(50, 1.0), (60, 1.0), (40, 1.0), (70, 1.5), (80, 1.5), (90, 1.5), (100, 1.5), (110, 1.5)]


def cyclist_gap(R, lv):
    v, need = R.choice(SPACE)
    g = R.choice([0.5, 0.8, 1.0, 1.2, 1.5, 2.0])
    ok = g >= need
    gs = ("%.1f" % g).rstrip("0").rstrip(".")
    a = "Yes, the gap is enough" if ok else "No, you need at least %s metres" % ("%.1f" % need).rstrip("0").rstrip(".")
    w = [x for x in ["Yes, the gap is enough", "No, you need at least 1 metre", "No, you need at least 1.5 metres", "No, you need at least 3 metres"] if x != a]
    return item("You are passing a cyclist on a road with a %d km/h limit. You will leave a gap of %s metre%s. Is that enough?" % (v, gs, "" if g == 1 else "s"), a, w[:3],
                "Leave at least 1 metre where the limit is 60 km/h or less, and at least 1.5 metres where it is over 60 km/h.")


EMERG = [("A fire truck is parked on the side of the road with its red lights flashing.", "40"),
         ("A police car is stopped on the shoulder with its blue and red lights flashing.", "40"),
         ("A tow truck is stopped on the side of the road with its yellow lights flashing.", "40"),
         ("An ambulance with a siren is coming up behind you.", "move"),
         ("A school bus ahead has stopped and its 40 km/h lights are flashing.", "40"),
         ("A police car is parked on the side of the road with no lights on.", "normal")]


def emergency(R, lv):
    s, k = R.choice(EMERG)
    v = R.choice([60, 70, 80, 100, 110])
    ans = {"40": "Slow to 40 km/h while you pass", "move": "Move out of its path as soon as it is safe",
           "normal": "Drive at a safe speed within the %d km/h limit, ready to slow down" % v}
    a = ans[k]
    w = [x for x in ["Slow to 40 km/h while you pass", "Move out of its path as soon as it is safe", "Drive at a safe speed within the %d km/h limit, ready to slow down" % v,
                     "Speed up to get past quickly", "Stop in your lane until it leaves"] if x != a]
    R.shuffle(w)
    why = {"40": "In NSW you must slow to 40 km/h when passing a stationary emergency vehicle, tow truck or breakdown assistance vehicle with flashing lights, and a school bus with flashing 40 lights.",
           "move": "You must give way to emergency vehicles using lights and sirens; move out of the way when it is safe.",
           "normal": "The 40 km/h rule applies only when the vehicle is showing flashing lights, but stay alert."}[k]
    return item("You are driving on a %d km/h road. %s What should you do?" % (v, s), a, w[:3], why)


KEEP = [(110, 2, False, "over"), (100, 2, False, "over"), (90, 3, False, "over"), (80, 2, False, "not"), (60, 2, False, "not"), (70, 2, True, "over"), (60, 3, True, "over")]


def keep_left(R, lv):
    v, n_, sign, k = R.choice(KEEP)
    doing = R.choice([("cruising, with the left lane clear", "cruise"), ("overtaking a slower car", "pass"), ("about to turn right at the next intersection", "turn")])
    ok_right = doing[1] in ("pass", "turn") or k == "not"
    a = "Yes" if ok_right else "No, you must move back to the left lane"
    w = [x for x in ["Yes", "No, you must move back to the left lane", "Only if you drive faster than the left lane", "Only at night"] if x != a]
    why = ("On multi-lane roads with a limit over 80 km/h, or where a KEEP LEFT UNLESS OVERTAKING sign is shown, keep out of the right lane unless overtaking, turning right or making a U-turn."
           if k == "over" else "The keep left rule applies on roads with a limit over 80 km/h, or where a sign shows it; on this road it does not apply, but you should still keep left when you can.")
    return item("You are on a %d km/h road with %d lanes in your direction%s. You are in the right lane, %s. May you stay in the right lane?" %
                (v, n_, " and a KEEP LEFT UNLESS OVERTAKING sign" if sign else "", doing[0]), a, w, why)


# ================================================================ parking and stopping
PARK_QA = [
    ("How close may you stop to an intersection without traffic lights (unless signs allow it)?", "No closer than 10 metres", ["No closer than 1 metre", "No closer than 3 metres", "No closer than 50 metres"],
     "Do not stop within 10 metres of an intersection without lights, or 20 metres of one with lights, unless signs say otherwise."),
    ("How close may you stop to an intersection with traffic lights (unless signs allow it)?", "No closer than 20 metres", ["No closer than 10 metres", "No closer than 5 metres", "No closer than 100 metres"],
     "At an intersection with lights, you must not stop within 20 metres of the intersection unless a sign permits it."),
    ("Where must you not stop near a pedestrian crossing?", "Within 20 metres before it or 10 metres after it", ["Within 1 metre of it", "Only on the crossing itself", "Within 100 metres either side"],
     "Parked cars near a crossing hide pedestrians. Keep 20 metres clear before it and 10 metres after it."),
    ("How close may you park to a fire hydrant?", "No closer than 1 metre", ["Right next to it", "No closer than 10 metres", "No closer than 20 metres"],
     "Do not stop within 1 metre of a fire hydrant, so fire crews can reach it."),
    ("How close may you stop to a railway level crossing?", "No closer than 20 metres on either side", ["No closer than 3 metres", "No closer than 10 metres before it only", "Anywhere off the tracks"],
     "Do not stop within 20 metres before or after a level crossing."),
    ("When parallel parking, how much space should you leave from the vehicles in front and behind?", "At least 1 metre", ["At least 10 centimetres", "At least 3 metres", "No space is needed"],
     "Leave at least 1 metre so other drivers can get in and out."),
    ("How far must your parked car be from a continuous dividing line or median strip?", "At least 3 metres", ["At least 1 metre", "At least 10 metres", "There is no rule"],
     "Leave at least 3 metres between your car and a continuous dividing line or median so traffic can pass."),
    ("Which way must you face when parallel parking on a two-way road?", "In the direction of traffic, close to the left kerb", ["Against the traffic", "Either way", "Across the road"],
     "On a two-way road, park parallel and close to the left kerb, facing the direction of traffic."),
    ("What does a continuous yellow edge line along the kerb mean?", "No stopping at any time", ["Parking for 1 hour", "Loading zone", "Bus stop"],
     "A continuous yellow edge line means the same as a No Stopping sign."),
    ("What does a 2P sign mean?", "You may park for up to 2 hours", ["You may park for up to 2 minutes", "Only 2 people may get out", "Parking costs $2"],
     "The number before P is the time limit in hours. 1/4P means 15 minutes."),
    ("What does a 1/2P sign mean?", "You may park for up to 30 minutes", ["You may park for up to 2 hours", "Only half the car may be in the bay", "You may park for 12 minutes"],
     "1/2P is half an hour: 30 minutes."),
    ("You are parking facing downhill next to a kerb. Which way should you turn your front wheels?", "Towards the kerb", ["Away from the kerb", "Straight ahead", "It does not matter"],
     "Wheels turned towards the kerb mean the car will roll into the kerb, not into the road, if the brakes fail."),
    ("May you stop across a driveway?", "Only to drop off or pick up passengers, if you do not hold up anyone",
     ["Yes, for up to an hour", "Yes, if your hazard lights are on", "Never, not even for passengers"],
     "You must not stop across a driveway except to drop off or pick up passengers."),
    ("May you double park (stop beside a parked car on the road side)?", "No", ["Yes, for up to 2 minutes", "Yes, if you stay in the car", "Yes, at night"],
     "Double parking blocks traffic and is not allowed."),
    ("Before opening your car door on the road side, what should you check?", "That no cyclist, car or pedestrian is coming", ["That the radio is off", "That the parking ticket is valid", "That the windows are down"],
     "Opening a door into a cyclist's path is dangerous and an offence. Look in the mirror and over your shoulder first."),
    ("What must you do when you leave your car parked and walk away?", "Switch off the engine, apply the parking brake and take the key with you",
     ["Leave the engine running if you will be quick", "Leave the key in case of an emergency", "Leave it in neutral"],
     "Secure your car: engine off, parking brake on, key removed (and windows up and doors locked if you go more than 3 metres away)."),
]
PARK_TF = [
    "you must not stop within [10 metres|1 metre|3 metres|50 metres] of an intersection without traffic lights, unless signs allow it",
    "you must not stop within [20 metres|10 metres|5 metres|100 metres] of an intersection with traffic lights, unless signs allow it",
    "you must not stop within 20 metres before a pedestrian crossing or within [10 metres|1 metre|50 metres|100 metres] after it",
    "you must not stop within [1 metre|5 metres|10 metres|20 metres] of a fire hydrant",
    "you must not stop within [20 metres|3 metres|5 metres|50 metres] before or after a railway level crossing",
    "when parallel parking, leave at least [1 metre|10 centimetres|3 metres|5 metres] from the vehicles in front and behind",
    "leave at least [3 metres|1 metre|10 metres|30 centimetres] between your parked car and a continuous dividing line",
    "on a two-way road you must park facing the [direction of traffic|oncoming traffic|footpath|centre of the road]",
    "a continuous yellow edge line means [no stopping|loading zone|bus zone|1 hour parking]",
    "a 2P sign allows parking for up to [2 hours|2 minutes|20 minutes|12 hours]",
    "a 1/4P sign allows parking for up to [15 minutes|4 hours|25 minutes|1 hour]",
    "facing downhill next to a kerb, you should turn your front wheels [towards the kerb|away from the kerb|straight ahead|either way]",
    "double parking is [not allowed|allowed for 2 minutes|allowed at night|allowed if you stay in the car]",
    "you must not stop within 20 metres before a bus stop or within [10 metres|1 metre|30 metres|100 metres] after it, unless signs allow it",
    "before opening your door on the road side, check for [cyclists and traffic|parking signs|street names|petrol stations]",
    "you may stop across a driveway only to [drop off or pick up passengers|have lunch|make a phone call|wait for a friend]",
]

FEAT = [("an intersection with traffic lights", 20, None), ("an intersection without traffic lights", 10, None),
        ("a pedestrian crossing (before it)", 20, None), ("a pedestrian crossing (after it)", 10, None),
        ("a bus stop (before it)", 20, None), ("a bus stop (after it)", 10, None),
        ("a railway level crossing", 20, None), ("a fire hydrant", 1, None), ("a children's crossing (before it)", 20, None)]


def park_dist(R, lv):
    f, need, _ = R.choice(FEAT)
    d = R.choice([0.5, 2, 5, 8, 9, 12, 15, 18, 21, 25, 30])
    if need == 1:
        d = R.choice([0.3, 0.5, 0.8, 1.5, 2, 3])
    ok = d >= need
    ds = ("%.1f" % d).rstrip("0").rstrip(".")
    a = "Yes, unless a sign says otherwise" if ok else "No, it is too close"
    w = [x for x in ["Yes, unless a sign says otherwise", "No, it is too close", "Only for up to 2 minutes", "Only if you stay in the car"] if x != a]
    unit_ = "metre" if d == 1 else "metres"
    return item("There are no parking signs. You want to park %s %s from %s. May you?" % (ds, unit_, f), a, w,
                "You must not stop within %d metre%s of %s. %s %s is %s that." % (need, "" if need == 1 else "s", f, ds, unit_, "outside" if ok else "inside"))


TP = [("1/4P", 15), ("1/2P", 30), ("1P", 60), ("2P", 120), ("3P", 180), ("4P", 240)]


def hm(t):
    h, m = divmod(t, 60)
    return "%d:%02d %s" % ((h - 1) % 12 + 1, m, "am" if h < 12 else "pm")


def timed(R, lv):
    sign, mins = R.choice(TP)
    st = R.choice(range(8 * 60, 16 * 60, 5))
    end = st + mins
    w = sorted({x for x in (st + mins // 2, st + mins * 2, st + (mins if mins >= 60 else 60) + 30, st + 60 if mins != 60 else st + 120) if x != end})
    R.shuffle(w)
    return item("A sign says %s. You park at %s on a weekday during the times shown. By what time must you leave?" % (sign, hm(st)), hm(end), [hm(x) for x in w[:3]],
                "%s means you may park for up to %s. %s + %s = %s." % (sign, "%d minutes" % mins if mins < 60 else "%d hour%s" % (mins // 60, "" if mins == 60 else "s"),
                                                                hm(st), "%d minutes" % mins if mins < 60 else "%d hour%s" % (mins // 60, "" if mins == 60 else "s"), hm(end)))


SIGNACT = [("NO STOPPING", "drop off a passenger for 30 seconds", False, "No Stopping means you must not stop at all."),
           ("NO STOPPING", "wait in the car for a friend", False, "No Stopping means you must not stop at all."),
           ("NO PARKING", "drop off a passenger for 30 seconds", True, "Under No Parking you may stop for up to 2 minutes to drop off or pick up people or goods."),
           ("NO PARKING", "leave the car for 10 minutes to buy lunch", False, "Under No Parking you must stay within 3 metres of the car and may stop for only 2 minutes."),
           ("NO PARKING", "unload a box from the boot in one minute, staying next to the car", True, "That is allowed: under 2 minutes, staying within 3 metres."),
           ("CLEARWAY 6-10 am MON-FRI", "park at 8 am on a Tuesday", False, "Clearways must be kept clear during the times shown; you may be towed away."),
           ("CLEARWAY 6-10 am MON-FRI", "park at 11 am on a Tuesday", True, "Outside the clearway times, normal parking rules apply."),
           ("CLEARWAY 6-10 am MON-FRI", "park at 8 am on a Sunday", True, "The clearway applies Monday to Friday only."),
           ("BUS ZONE", "park your car for 5 minutes", False, "Only buses may stop in a bus zone (unless the sign shows other vehicles)."),
           ("TAXI ZONE", "drop off your friend for 30 seconds", False, "Only taxis may stop in a taxi zone."),
           ("2P", "park for 90 minutes", True, "2P allows up to 2 hours."),
           ("1P", "park for 90 minutes", False, "1P allows only 1 hour."),
           ("1/2P", "park for 20 minutes", True, "1/2P allows up to 30 minutes."),
           ("1/4P", "park for 20 minutes", False, "1/4P allows only 15 minutes.")]


def sign_act(R, lv):
    sg, act, ok, why = R.choice(SIGNACT)
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only with your hazard lights on", "Only if you leave a note on the windscreen"] if x != a]
    return item("A sign at the kerb says <b>%s</b>. May you %s?" % (sg, act), a, w, why)


HILL = [("facing downhill, next to a kerb", "Turn the front wheels towards the kerb"), ("facing uphill, next to a kerb", "Turn the front wheels away from the kerb"),
        ("facing downhill on a road with no kerb", "Turn the front wheels towards the side of the road"),
        ("facing uphill on a road with no kerb", "Turn the front wheels towards the side of the road")]


def hill(R, lv):
    s, a = R.choice(HILL)
    w = near(R, [x[1] for x in HILL if x[1] != a] + ["Keep the front wheels straight", "Turn the front wheels towards the middle of the road"], a)
    return item("You are parking on a steep hill, %s. How should you leave your front wheels?" % s, a, w,
                "Turn the wheels so that, if the car rolls, it goes into the kerb or off the road, not into traffic. Always apply the parking brake and leave the car in gear (or in park).")


# ================================================================ more scenes
VEH = ["a car", "a ute", "a van", "a motorcycle", "a delivery truck", "a cyclist", "a taxi", "a four-wheel drive"]


def uncontrolled2(R, lv):
    """same rules as uncontrolled(), with different kinds of other road users"""
    it = uncontrolled(R, lv)
    if not it:
        return None
    v = R.choice(VEH)
    it["q"] = it["q"].replace("Another car is coming", "%s is coming" % cap(v))
    it["c"] = [x.replace("the other car", "the " + v.split(" ", 1)[1]).replace("The other car", "The " + v.split(" ", 1)[1]) for x in it["c"]]
    return it


def t_int2(R, lv):
    it = t_int(R, lv)
    if not it:
        return None
    v = R.choice(VEH)
    it["q"] = it["q"].replace("Another car is", "%s is" % cap(v))
    it["c"] = [x.replace("the other car", "the " + v.split(" ", 1)[1]).replace("The other car", "The " + v.split(" ", 1)[1]) for x in it["c"]]
    return it


SG = {"a STOP sign": "s", "a GIVE WAY sign": "g", "no sign": "n"}


def signed(R, lv):
    """crossroads where one or both roads have stop or give way signs"""
    mine, other = R.choice(list(SG)), R.choice(list(SG))
    pos = R.choice(list(POS))
    me, oth = R.choice(list(MV)), R.choice(list(MV))
    a_, b_ = SG[mine], SG[other]
    if a_ == b_ == "n":
        return None
    p, m, o = POS[pos], MV[me], MV[oth]
    if p == "O" and a_ != b_:
        return None
    if a_ != "n" and b_ == "n":
        a, why = "I give way to the other vehicle", "You have a sign and the other road does not, so you must give way to traffic on that road."
    elif b_ != "n" and a_ == "n":
        a, why = "The other vehicle gives way to me", "The other driver faces a sign and you do not, so they must give way to you."
    else:
        if p == "R":
            a, why = "I give way to the other vehicle", "Both roads have the same kind of sign, so after stopping or slowing, the normal rule applies: give way to the vehicle on your right."
        elif p == "L":
            if m == "RT" or o == "LT":
                return None
            a, why = "The other vehicle gives way to me", "Both roads have the same kind of sign, so the normal rule applies: the vehicle on the left gives way to the one on its right (you)."
        else:
            if m == "RT" and o in ("S", "LT"):
                a, why = "I give way to the other vehicle", "You are turning right, so you give way to the oncoming vehicle going straight or turning left."
            elif o == "RT" and m in ("S", "LT"):
                a, why = "The other vehicle gives way to me", "The oncoming driver is turning right, so they give way to you."
            else:
                return None
    v = R.choice(VEH)
    w = [x for x in ["I give way to the other vehicle", "The other vehicle gives way to me", "The bigger vehicle goes first", "Whoever arrives first goes first"] if x != a]
    return item("You are at a crossroads facing %s, %s. %s is coming %s, facing %s, and is %s. Who must give way?" % (mine, me, cap(v), pos, other, oth), a, w,
                why + " (Remember that at a STOP sign you must also stop completely first.)")


CLOCK = {9: "turning left", 12: "going straight ahead", 3: "turning right", 6: "doing a U-turn"}


def round_clock(R, lv):
    ex = R.choice([9, 12, 3, 6])
    form = R.randrange(3)
    if form == 0:
        a = cap(CLOCK[ex])
        w = [cap(x) for k, x in CLOCK.items() if k != ex]
        return item("You enter a four-way roundabout from the bottom (6 o’clock position) and leave at the %d o’clock exit. What are you doing?" % ex, a, w,
                    "Traffic goes clockwise. From 6 o’clock: 9 o’clock is the first exit (left), 12 is straight ahead, 3 is a right turn and 6 is a U-turn.")
    sig = {9: "Signal left", 12: "Give no signal", 3: "Signal right", 6: "Signal right"}[ex]
    if form == 1:
        w = [x for x in ["Signal left", "Give no signal", "Signal right", "Use your hazard lights"] if x != sig]
        return item("You enter a four-way roundabout from the 6 o’clock position and will leave at the %d o’clock exit. How should you signal as you approach?" % ex, sig, w,
                    "Left turn: signal left. Straight: no signal on the approach. Right turn or U-turn: signal right. Then signal left before you exit, if practicable.")
    lane = {9: "The left lane", 12: "Either lane, unless markings show otherwise", 3: "The right lane", 6: "The right lane"}[ex]
    w = [x for x in ["The left lane", "Either lane, unless markings show otherwise", "The right lane", "The shoulder"] if x != lane]
    return item("A roundabout has two approach lanes and no lane arrows. You will leave at the %d o’clock exit, entering at 6 o’clock. Which approach lane should you use?" % ex, lane, w,
                "Without arrows: turn left from the left lane, turn right or U-turn from the right lane, and go straight from either lane.")


LEAVE = [("You are driving out of a shopping centre car park onto the road.", "Give way to pedestrians on the footpath and to all vehicles on the road"),
         ("You are reversing out of your driveway.", "Give way to pedestrians on the footpath and to all vehicles on the road"),
         ("You are pulling out from a parking space at the kerb.", "Signal for at least 5 seconds and give way to all traffic"),
         ("You are coming out of a lane (laneway) onto a main road.", "Give way to pedestrians on the footpath and to all vehicles on the road"),
         ("You are turning left into a side street and a pedestrian is crossing it.", "Give way to the pedestrian"),
         ("You are turning into a service station across the footpath.", "Give way to pedestrians on the footpath")]


def leave(R, lv):
    s, a = R.choice(LEAVE)
    who = R.choice(["A man with a pram is walking along the footpath.", "A cyclist is riding along the road towards you.", "The road looks clear.",
                    "A car is coming along the road from your right.", "Two children are walking past on the footpath."])
    if "Signal" not in a and "pedestrian is crossing" not in s and "service station" not in s:
        pass
    w = near(R, [x[1] for x in LEAVE if x[1] != a] + ["Go first, because you were there first", "Sound your horn and go"], a)
    return item("%s %s What is the rule?" % (s, who), a, w,
                "Drivers entering a road from a driveway, car park or other place off the road give way to pedestrians on the footpath and to all vehicles on the road.")


# --- speed
SPEED_SIT = [("heavy rain is falling and you can see only 100 metres ahead", "slow"), ("it is a clear, dry day on a straight road", "limit"),
             ("you pass a school bus with its 40 km/h lights flashing", "40"), ("you pass a stopped police car with flashing blue and red lights", "40"),
             ("a kangaroo warning sign is shown and it is dusk", "slow"), ("the road is covered in loose gravel", "slow"),
             ("thick bushfire smoke is drifting across the road", "slow"), ("you drive past a stopped roadside assistance van with flashing yellow lights", "40"),
             ("you are behind a line of traffic moving at the limit on a clear day", "limit")]


def speed_sit(R, lv):
    s, k = R.choice(SPEED_SIT)
    v = R.choice([60, 70, 80, 90, 100, 110])
    ans = {"slow": "Slow down well below %d km/h, to a speed that suits the conditions" % v,
           "limit": "You may drive at up to %d km/h if it is safe" % v,
           "40": "Slow to no more than 40 km/h while you pass"}
    a = ans[k]
    w = near(R, [x for x in ans.values() if x != a] + ["Speed up to %d km/h to get past quickly" % (v + 10), "Stop in your lane until conditions are perfect"], a)
    return item("The speed limit is %d km/h and %s. What should you do?" % (v, s), a, w,
                "The speed limit is the maximum in good conditions. Slow down for poor conditions, and to 40 km/h past school buses with flashing lights and stopped emergency or breakdown vehicles with flashing lights.")


def stop_total(R, lv):
    v = R.choice([40, 50, 60, 70, 80, 90, 100, 110])
    t = R.choice([1.0, 1.5, 2.0])
    b = R.choice([10, 12, 15, 20, 25, 30, 35, 40, 45, 50, 60, 70])
    r = v / 3.6 * t
    if abs(r - round(r)) > 0.3:
        return None
    r = int(round(r))
    tot = r + b
    w = sorted({x for x in (b, r, tot + r, tot * 2, tot - 5 if tot > 10 else tot + 7) if x != tot})
    R.shuffle(w)
    tt = ("%.1f" % t).rstrip("0").rstrip(".")
    return item("At %d km/h your reaction distance (in %s second%s) is about %d metres and your braking distance is about %d metres. What is your total stopping distance?" % (v, tt, "" if t == 1 else "s", r, b),
                "About %d metres" % tot, ["About %d metres" % x for x in w[:3]], "Total stopping distance = reaction distance + braking distance = %d + %d = %d metres." % (r, b, tot))


ROADS2 = [("a motorway signed 110 km/h", 110), ("a rural road with no speed sign, outside a built-up area", 100), ("a street in a built-up area with no speed sign", 50),
          ("a road signed 80 km/h", 80), ("a road signed 70 km/h", 70), ("a road signed 90 km/h", 90), ("a highway signed 100 km/h", 100),
          ("a road signed 60 km/h, in a school zone at 8:45 am on a school day", 40), ("a shared zone", 10), ("a road signed 40 km/h", 40),
          ("a road signed 60 km/h, in a school zone at 11 am on a school day", 60), ("a freeway signed 100 km/h", 100)]


def max_speed2(R, lv):
    lic, cap_ = R.choice(LICS)
    road, lim = R.choice(ROADS2)
    a = min(cap_, lim)
    w = near(R, ["%d km/h" % x for x in sorted({lim, 90, 100, 110, 60, 50, 40, 80}) if x != a], "%d km/h" % a)
    why = "The posted (or default) limit there is %d km/h." % lim
    if cap_ < 999:
        why += " %s may not exceed %d km/h." % (cap(lic), cap_)
    return item("You are %s on %s. What is the highest speed you may drive?" % (lic, road), "%d km/h" % a, w, why + " The lower of the two applies: %d km/h." % a)


# --- overtaking
OVT = [("on a straight road with a broken dividing line and a clear view far ahead", True), ("on a curve where you cannot see oncoming traffic", False),
       ("just before the crest of a hill", False), ("where there is a continuous dividing line on your side", False), ("at an intersection", False),
       ("in a marked overtaking lane on a highway", True), ("approaching a railway level crossing", False), ("near a pedestrian crossing where a car has stopped", False),
       ("on a multi-lane road where the right lane is clear", True), ("where you would have to go over the speed limit to get past", False),
       ("in fog, where you can see only 50 metres ahead", False), ("on a long straight with two broken dividing lines and no oncoming traffic", True)]
WHAT = ["a slow car", "a tractor", "a road train", "a car towing a caravan", "a cyclist", "a truck"]


def overtake(R, lv):
    where, ok = R.choice(OVT)
    wh = R.choice(WHAT)
    a = "Yes, if it is safe and within the speed limit" if ok else "No, wait until it is safe and legal"
    w = [x for x in ["Yes, if it is safe and within the speed limit", "No, wait until it is safe and legal", "Yes, if you sound your horn first",
                     "Yes, if you turn on your hazard lights"] if x != a]
    return item("You are behind %s %s. May you overtake?" % (wh, where), a, w,
                "Overtake only where you can see the road ahead is clear, where lines allow it, and without exceeding the speed limit. Never overtake near crests, curves, intersections, level crossings or a car stopped at a pedestrian crossing.")


LEFT = [("The car in front is signalling right and waiting to turn right.", True, "You may pass on the left of a vehicle turning right or making a U-turn, if it is safe."),
        ("The car in front is going straight on a single-lane road.", False, "On a single-lane road you overtake on the right, not on the left."),
        ("You are in the left lane of a multi-lane road and the right lane is moving slower.", True, "On a multi-lane road you may pass on the left in a marked lane, if it is safe."),
        ("The car in front is going straight and you could pass on the sealed shoulder.", False, "You must not use the shoulder to overtake."),
        ("The car in front is signalling right to make a U-turn.", True, "You may pass on the left of a vehicle making a U-turn, if it is safe."),
        ("A truck in front is turning left using part of the right lane.", False, "Do not pass a long vehicle on the side it is turning towards.")]


def pass_left(R, lv):
    s, ok, why = R.choice(LEFT)
    a = "Yes, if it is safe" if ok else "No"
    w = [x for x in ["Yes, if it is safe", "No", "Only if you sound your horn", "Only below 40 km/h"] if x != a]
    return item("%s May you pass it on the left?" % s, a, w, why)


MERGE = [("Your lane ends and lane lines are marked. A car is in the lane you are moving into, slightly behind you.", "Give way to the car in that lane"),
         ("Two lanes become one and there are no lane lines. A car in the other lane is slightly ahead of you.", "Give way to the car ahead of you"),
         ("Two lanes become one and there are no lane lines. You are slightly ahead of the car in the other lane.", "The other car gives way to you"),
         ("You want to move from the left lane to the right lane. A car is already in the right lane beside you.", "Give way to the car in the right lane"),
         ("You are joining a motorway from an entry ramp where the lanes merge with lane lines.", "Give way to vehicles already on the motorway"),
         ("Your lane is closed ahead for road works and traffic is heavy.", "Merge in turn, giving way to the vehicle ahead")]


def merge(R, lv):
    s, a = R.choice(MERGE)
    w = near(R, [x[1] for x in MERGE if x[1] != a] + ["Speed up and push in", "Stop until the other lane is completely empty"], a)
    return item("%s What should you do?" % s, a, w,
                "When changing lanes or entering a lane with lines, give way to vehicles already in it. Where lines end and lanes merge, give way to any vehicle that is ahead.")


BUS = [("You are on a 60 km/h road in a built-up area. A bus showing a GIVE WAY TO BUSES sign is signalling to pull out from a bus stop ahead.", "Give way and let the bus pull out"),
       ("A bus is stopped at a bus stop with passengers getting on, and is not signalling.", "Pass carefully, watching for pedestrians"),
       ("A school bus ahead has stopped and its 40 km/h lights are flashing. You are coming from the opposite direction.", "Slow to 40 km/h while you pass"),
       ("You are behind a bus that is turning right from a bus lane.", "Wait behind the bus until it has turned"),
       ("A bus signalling to pull out has no GIVE WAY TO BUSES sign, on a country road.", "Slow down and let it in if it is safe; be ready to stop")]


def bus(R, lv):
    s, a = R.choice(BUS)
    w = near(R, [x[1] for x in BUS if x[1] != a] + ["Speed up to pass before the bus moves", "Sound your horn"], a)
    return item("%s What should you do?" % s, a, w,
                "In built-up areas, give way to buses signalling to pull out when they display a give way to buses sign. Slow to 40 km/h past a school bus with flashing lights.")


# --- parking
STREET = [("on the footpath", False, "You must not park on a footpath or nature strip."), ("on a nature strip", False, "You must not park on a footpath or nature strip."),
          ("in a disability parking space without a permit", False, "Those spaces are only for vehicles displaying a valid mobility parking permit."),
          ("beside another car that is parked at the kerb (double parking)", False, "Double parking is not allowed."),
          ("parallel to the kerb, facing the direction of traffic, 1 metre from the car in front", True, "That follows the parallel parking rules."),
          ("on a two-way road, facing the oncoming traffic", False, "On a two-way road you must park facing the direction of traffic."),
          ("across your neighbour's driveway while you visit them", False, "You may stop across a driveway only to drop off or pick up passengers."),
          ("on the road side of a continuous yellow edge line", False, "A continuous yellow edge line means no stopping."),
          ("2 metres from a continuous dividing line, leaving a narrow gap for traffic", False, "You must leave at least 3 metres between your car and a continuous dividing line."),
          ("in a marked parking bay, within the lines, during the time limit", True, "Park within the marked bay and keep to the time limit.")]


def street(R, lv):
    s, ok, why = R.choice(STREET)
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only for up to 2 minutes", "Only with your hazard lights on"] if x != a]
    when = R.choice(["at 3 pm on a weekday", "on a Saturday morning", "at night", "for five minutes"])
    return item("There are no signs nearby. May you park %s %s?" % (s, when), a, w, why)



def keep_left2(R, lv):
    v = R.choice([50, 60, 70, 80, 90, 100, 110])
    n_ = R.choice([2, 3])
    sign = R.random() < 0.3
    doing, ex = R.choice([("cruising, with the left lane clear", False), ("overtaking a slower car", True), ("about to turn right at the next intersection", True),
                          ("about to make a U-turn where it is allowed", True), ("cruising at the limit, with the left lane clear", False),
                          ("driving past a car that is stopped in the left lane to turn left", True)])
    rule = v > 80 or sign
    ok = ex or not rule
    a = "Yes" if ok else "No, you must move back to the left lane"
    w = [x for x in ["Yes", "No, you must move back to the left lane", "Only if you drive faster than the left lane", "Only at night"] if x != a]
    why = ("The rule applies here (limit over 80 km/h%s). " % (", or a KEEP LEFT UNLESS OVERTAKING sign" if sign else "") if rule else
           "The keep left rule applies only where the limit is over 80 km/h or a KEEP LEFT UNLESS OVERTAKING sign is shown. ")
    why += "You may use the right lane to overtake, turn right, make a U-turn or pass a vehicle turning left; otherwise keep left." if rule else "Still, keep left when you can."
    return item("You are on a %d km/h road with %d lanes in your direction%s. You are in the right lane, %s. May you stay in the right lane?" %
                (v, n_, " and a KEEP LEFT UNLESS OVERTAKING sign" if sign else "", doing), a, w, why)


def emergency2(R, lv):
    it = emergency(R, lv)
    if not it:
        return None
    road = R.choice(["on a highway", "on a suburban arterial road", "on a motorway", "on a country road", "near a shopping centre"])
    it["q"] = it["q"].replace("road. ", "road, %s. " % road, 1)
    return it


SHARE = [("A cyclist is riding in the middle of your lane on a narrow street.", "Stay behind until it is safe to pass with enough room"),
         ("Two cyclists are riding side by side, less than 1.5 metres apart.", "Treat it as legal and pass only when you can give enough room"),
         ("You want to open your door after parking next to a bicycle lane.", "Check your mirror and over your shoulder for cyclists first"),
         ("A motorcycle is lane filtering slowly between stopped cars beside you.", "Keep your lane and do not move across to block it"),
         ("You are about to turn left across a bicycle lane and a cyclist is coming up on your left.", "Give way to the cyclist, then turn"),
         ("A horse and rider are on the side of a country road ahead.", "Slow down, give plenty of room and do not sound your horn"),
         ("A truck ahead is turning left from the right-hand lane.", "Stay behind it until it has finished turning"),
         ("You are following a truck and cannot see its side mirrors.", "Drop back so the truck driver can see you"),
         ("A road train is coming towards you on a narrow outback road.", "Slow down and move as far left as is safe"),
         ("A pedestrian with a white cane is waiting to cross at the corner where you are turning.", "Stop and give way to the pedestrian"),
         ("A child chases a ball onto the road between parked cars.", "Brake and stop; children may not see you"),
         ("An elderly pedestrian is still crossing when your light turns green.", "Wait until they have finished crossing")]


def share(R, lv):
    s, a = R.choice(SHARE)
    w = near(R, [x[1] for x in SHARE if x[1] != a] + ["Sound your horn and drive past", "Speed up to get past quickly"], a)
    when = R.choice(["", " It is raining.", " It is early morning.", " It is late afternoon."])
    return item("%s%s What should you do?" % (s, when), a, w,
                "Share the road: give cyclists, motorcyclists, riders and pedestrians room and time, and give heavy vehicles the space they need to turn and stop.")


def merge2(R, lv):
    it = merge(R, lv)
    v = R.choice(VEH[:5] + [VEH[6], VEH[7]])
    noun = v.split(" ", 1)[1]
    it["q"] = it["q"].replace("A car is", "%s is" % cap(v)).replace("a car in the other lane", "the " + noun + " in the other lane").replace("the car in the other lane", "the " + noun + " in the other lane")
    it["c"] = [x.replace("the car", "the " + noun).replace("The other car", "The " + noun) for x in it["c"]]
    return it



SIGNS_T = [("1P 8am-6pm MON-FRI", "P", 60, 8, 18, False), ("2P 8:30am-6pm MON-FRI 8:30am-12:30pm SAT", "P", 120, 8.5, 18, True),
           ("1/2P 9am-5pm MON-FRI", "P", 30, 9, 17, False), ("NO STOPPING 6-10am MON-FRI", "NS", 0, 6, 10, False),
           ("NO STOPPING 3-7pm MON-FRI", "NS", 0, 15, 19, False), ("4P 8am-6pm MON-FRI", "P", 240, 8, 18, False)]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def sign_time(R, lv):
    sg, kind, mins, h0, h1, sat = R.choice(SIGNS_T)
    d = R.choice(DAYS)
    h = R.choice([7, 8, 9, 11, 13, 15, 16, 17, 19])
    stay = R.choice([10, 20, 45, 90, 150, 300])
    wk = d not in ("Saturday", "Sunday")
    on = (wk and h0 <= h < h1) or (sat and d == "Saturday" and 8.5 <= h < 12.5)
    if kind == "NS":
        if on:
            ok, why = False, "The No Stopping times include %s at %s, so you must not stop there at all." % (d, hm(h * 60))
        else:
            ok, why = True, "%s at %s is outside the No Stopping times, so you may park (as long as no other rule stops you)." % (d, hm(h * 60))
    else:
        if not on:
            ok, why = True, "%s at %s is outside the times on the sign, so the time limit does not apply then." % (d, hm(h * 60))
        else:
            ok = stay <= mins
            why = "The time limit applies on %s at %s. You may park for up to %d minutes; you plan to stay %d minutes." % (d, hm(h * 60), mins, stay)
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only if you leave a note on the windscreen", "Only with your hazard lights on"] if x != a]
    return item("A sign says <b>%s</b>. It is %s at %s and you want to park for %d minutes. May you park there for that long?" % (sg, d, hm(h * 60), stay), a, w, why)


UNITS = [
    U("intersections-and-giving-way", 1, "Intersections, Roundabouts and Giving Way", "Intersections and Giving Way",
      "NSW Driver Knowledge Test (DKT) practice on give way rules: uncontrolled and T-intersections, roundabouts, turning, U-turns, pedestrians, driveways and buses, with answers.",
      "No signs? Give way to the right", "Give way to the right, T-intersections, roundabouts and signals, turning and pedestrians, U-turns, driveways, buses and 5-second signals.",
      "Give way rules at intersections, roundabouts and driveways",
      ["At an intersection with no signs or signals, <b>give way to vehicles on your right</b>. At a <b>T-intersection</b>, the road that ends gives way.",
       "Turning right, give way to <b>oncoming vehicles</b> going straight or turning left. Turning either way, give way to <b>pedestrians</b> crossing the road you enter.",
       "At a roundabout, give way to vehicles <b>already on it</b>, travel clockwise and <b>signal left before you exit</b> if practicable."],
      [("You will take the exit three-quarters of the way around a roundabout. How do you approach, and what do you do before you leave?",
        ["It is a right turn", "Right lane, signalling right", "Signal left before you exit"], "Right lane, signal right, then signal left before exiting")],
      ["Thinking the first car to arrive goes first at an uncontrolled intersection.", "Signalling right when going straight through a roundabout.", "Turning without giving way to pedestrians."],
      [("Who goes first at a T-intersection?", "Vehicles on the continuing road. Drivers on the road that ends give way to them, whether they turn left or right."),
       ("Do I have to signal when leaving a roundabout?", "Yes, signal left just before you exit, if it is practicable.")],
      dict(qa=JUNC_QA, tf=JUNC_TF, topic="intersections and giving way"),
      [(14, uncontrolled), (24, uncontrolled2), (10, t_int), (18, t_int2), (40, signed), (12, roundabout), (14, round_clock), (8, round_scene), (10, uturn), (6, signal_time), (12, leave), (16, Q.scene)]),
    U("speed-and-following-distance", 2, "Speed Limits, Stopping Distances and the 3-Second Rule", "Speed and Following Distance",
      "NSW Driver Knowledge Test (DKT) practice on speed limits for L and P drivers, school zones, school buses, emergency vehicles, stopping distances and the three-second rule, with answers.",
      "Keep at least a 3-second gap", "L and P speed limits, school zones and buses, slowing for emergency vehicles, reaction and braking distance, and the 3-second gap.",
      "Speed limits, stopping distances and safe following distances",
      ["L and P1 drivers: <b>90 km/h</b> maximum. P2: <b>100 km/h</b>. The lower of your licence limit and the posted limit applies.",
       "Keep at least a <b>3-second gap</b> in good conditions and <b>4 seconds or more</b> in rain, at night or on gravel.",
       "Stopping distance = <b>reaction distance + braking distance</b>. Double the speed and braking distance becomes about <b>four times</b> as long."],
      [("You hold a P2 licence and drive on a motorway signed 110 km/h. How fast may you go?", ["P2 limit: 100 km/h", "Posted limit: 110 km/h", "The lower applies"], "100 km/h")],
      ["Thinking a P2 driver may drive at 110 km/h.", "Keeping a 1-second gap in heavy traffic.", "Forgetting to slow to 40 km/h past a school bus with flashing lights."],
      [("What is the three-second rule?", "When the vehicle ahead passes a fixed point, you should not reach that point until at least three seconds later."),
       ("Why do L and P drivers have lower speed limits?", "New drivers have a much higher crash risk. Lower limits give them more time to react while they build experience.")],
      dict(qa=SPEED_QA, tf=SPEED_TF, topic="speed and following distance"),
      [(16, max_speed), (20, max_speed2), (12, gap_calc), (12, react_calc), (10, double_speed), (6, time_saved), (14, gap_count), (8, school_time), (12, Q.speed), (16, speed_sit), (16, stop_total)]),
    U("overtaking-lanes-and-sharing-the-road", 3, "Overtaking, Keeping Left, Merging and Sharing the Road", "Overtaking and Lanes",
      "NSW Driver Knowledge Test (DKT) practice on overtaking, keeping left, merging, emergency vehicles, school buses, trucks and passing cyclists, with answers.",
      "Overtake on the right, within the limit", "Overtaking rules, being overtaken, keep left unless overtaking, merging, emergency vehicles, trucks, and room for cyclists.",
      "Overtaking, lane use, merging and sharing the road with other vehicles",
      ["Overtake on the <b>right</b>, only where you can see the road ahead is clear, and <b>never above the speed limit</b>.",
       "On roads over <b>80 km/h</b> with two or more lanes, <b>keep left unless overtaking</b>. Where lanes merge with no lines, give way to the vehicle <b>ahead</b>.",
       "Pass cyclists with at least <b>1 m</b> (60 km/h or less) or <b>1.5 m</b> (over 60 km/h). Slow to <b>40 km/h</b> past stopped emergency vehicles with flashing lights."],
      [("You are passing a cyclist on an 80 km/h road. How much room must you leave?", ["The limit is over 60 km/h", "So the gap must be at least 1.5 m"], "At least 1.5 metres")],
      ["Speeding up when someone overtakes you.", "Cruising in the right lane of a 110 km/h motorway.", "Passing a cyclist with less than 1 metre to spare."],
      [("Can I cross a continuous line to pass a cyclist?", "Only if the line is not on your side; otherwise wait. You may cross any line to avoid an obstruction, by the shortest route, when it is safe."),
       ("What should I do when an emergency vehicle comes up behind me?", "Move out of its way as soon as it is safe. You may need to move left, stop on the kerb side, or go through a red light only if directed.")],
      dict(qa=PASS_QA, tf=PASS_TF, topic="overtaking and sharing the road"),
      [(20, cyclist_gap), (10, emergency), (16, emergency2), (8, keep_left), (24, keep_left2), (24, overtake), (8, pass_left), (6, merge), (8, merge2), (8, bus), (20, share)]),
    U("parking-and-stopping", 4, "Parking and Stopping Rules", "Parking and Stopping",
      "NSW Driver Knowledge Test (DKT) practice on parking rules: distances from intersections, crossings, bus stops and hydrants, No Stopping and No Parking, timed parking and hill parking, with answers.",
      "10 m without lights, 20 m with lights", "Distances from intersections, crossings, bus stops, level crossings and hydrants, parking signs, timed parking, parallel and hill parking.",
      "Where and how you may stop and park",
      ["Do not stop within <b>10 m</b> of an intersection without lights or <b>20 m</b> of one with lights. Crossings and bus stops: <b>20 m before, 10 m after</b>.",
       "Hydrant: <b>1 m</b>. Level crossing: <b>20 m</b> either side. Leave <b>1 m</b> from other cars and <b>3 m</b> from a continuous dividing line.",
       "<b>2P</b> = 2 hours; <b>1/4P</b> = 15 minutes. <b>No Stopping</b>: never stop. <b>No Parking</b>: up to 2 minutes for passengers or goods."],
      [("A sign says 1/2P. You park at 10:40 am. When must you leave?", ["1/2P = 30 minutes", "10:40 + 30 minutes"], "11:10 am")],
      ["Parking right up to a pedestrian crossing.", "Leaving the car under a No Parking sign to go into a shop.", "Parking facing against the traffic."],
      [("Are parking rules the same in every state?", "The distances come from the Australian Road Rules and are the same in most states, but always follow the signs where you are."),
       ("What does 1/4P mean?", "A quarter of an hour: you may park for up to 15 minutes during the times shown.")],
      dict(qa=PARK_QA, tf=PARK_TF, topic="parking and stopping"),
      [(30, park_dist), (14, timed), (12, sign_act), (6, hill), (14, street), (24, sign_time)]),
]
