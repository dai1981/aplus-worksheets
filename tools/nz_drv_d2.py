# -*- coding: utf-8 -*-
"""New Zealand learner licence theory test practice, part 2: road rules (drv.py nz road-rules)."""
import drv
from sci_common import item
from us_dmv import near, cap
import nz_drv_q as Q
from au_drv_d2 import gap_calc, react_calc, double_speed, time_saved, stop_total, hill, hm


def U(*a, **k):
    return drv.U("nz", *a, **k)


# ================================================================ intersections and giving way
JUNC_QA = [
    ("At an intersection with no signs or lights, you are turning and another vehicle is not turning. Who gives way?", "You do: turning traffic gives way to traffic that is not turning",
     ["The other vehicle, because you signalled first", "Whoever arrives first goes first", "The vehicle on the left"],
     "Rule 1 of the give way rules: if you are turning, give way to all vehicles that are not turning."),
    ("You are turning right and an oncoming vehicle is turning left into the same road. Who gives way?", "You give way to the oncoming vehicle turning left",
     ["The oncoming vehicle gives way to you", "Whoever is faster goes first", "Both vehicles must stop"],
     "Rule 2: if you are turning right, give way to vehicles coming towards you that are turning left."),
    ("At a crossroads with no signs or lights, you and a car from your right are both going straight. Who gives way?", "You give way to the car on your right",
     ["The car on your right gives way to you", "The bigger vehicle goes first", "Whoever arrives first goes first"],
     "When two vehicles going straight cross paths at an uncontrolled intersection, give way to the one coming from your right."),
    ("At a T-intersection with no signs, who has priority?", "Vehicles on the road that continues (the top of the T)",
     ["Vehicles on the road that ends", "The vehicle that arrives first", "Vehicles turning left"],
     "Drivers on the terminating road (the stem of the T) must give way to all vehicles on the continuing road, including those turning into the terminating road."),
    ("When you turn into a side road, who should you watch for and give way to?", "Pedestrians crossing the road you are turning into",
     ["Only pedestrians in your lane", "No one, if your light is green", "Only cyclists"],
     "Turning drivers must give way to pedestrians crossing the road they are entering."),
    ("You are entering a roundabout. Who must you give way to?", "All vehicles that will cross your path from your right",
     ["Vehicles entering from your left", "Only trucks", "No one; vehicles on the roundabout must give way to you"],
     "At a roundabout, give way to all traffic coming from your right that will cross your path."),
    ("Which way does traffic go around a roundabout in New Zealand?", "Clockwise", ["Anticlockwise", "Either way", "The way the first car goes"],
     "New Zealanders drive on the left, so traffic travels clockwise around a roundabout."),
    ("You will take the first exit (turning left) at a roundabout. How should you signal?", "Signal left as you approach and until you leave",
     ["Signal right as you approach", "Give no signal", "Signal left only after you leave"],
     "To turn left at a roundabout, approach in the left lane (unless marked otherwise) and signal left."),
    ("You are going straight through a roundabout. How should you signal?", "No signal on the approach, then signal left as you pass the exit before yours",
     ["Signal right on the approach", "Signal left on the approach", "Use hazard lights while on the roundabout"],
     "Going straight, you do not signal on the approach. Signal left as you pass the exit before the one you will take."),
    ("You are turning right at a roundabout. How should you approach and signal?", "Approach in the right lane, signal right, then signal left as you pass the exit before yours",
     ["Approach in the left lane with no signal", "Signal left all the way around", "Signal right only after you enter"],
     "Signal right on the approach and on the roundabout, then signal left to show you are leaving."),
    ("For how long must you signal before you turn or change lanes?", "At least 3 seconds", ["At least 1 second", "No signal is needed", "At least 30 seconds"],
     "Signal for at least 3 seconds before you turn, change lanes or pull out, so others know what you plan to do."),
    ("You are driving out of a driveway onto a road. Who must you give way to?", "Pedestrians on the footpath and all vehicles on the road",
     ["Only vehicles coming from the left", "No one, if you go slowly", "Only buses"],
     "When entering a road from a driveway, car park or other place off the road, give way to pedestrians and to all vehicles on the road."),
    ("What must you be able to do before you make a U-turn?", "See far enough to turn safely, and give way to all vehicles and pedestrians",
     ["Only see a sign that says U-TURN", "Get permission from the car behind", "Turn on your hazard lights"],
     "Make a U-turn only where it is allowed, when you can see far enough to do it safely, giving way to everyone."),
    ("At a stop sign, after stopping, who do you give way to?", "All vehicles on the road you are entering or crossing",
     ["Only vehicles on your right", "Only vehicles turning", "No one once you have stopped"],
     "After stopping, you must give way to every vehicle on the other road before you go."),
    ("Two vehicles face the same kind of sign (both stop or both give way) at a crossroads. How do they decide who goes first?", "They use the normal give way rules",
     ["The vehicle that arrived first always goes first", "The vehicle on the left goes first", "The larger vehicle goes first"],
     "When both face the same control, the usual give way rules apply, such as turning traffic giving way to traffic that is not turning."),
    ("When may you enter an intersection?", "Only if there is room to drive through it without stopping in it",
     ["Whenever your light is green", "Whenever the car in front goes", "At any time if you signal"],
     "Do not enter an intersection if you would block it, even on a green light."),
]
JUNC_TF = [
    "at an intersection without signs or lights, if you are turning you must give way to [all vehicles that are not turning|nobody|only buses|vehicles behind you]",
    "if you are turning right, you must give way to oncoming vehicles that are turning [left|right|around|nowhere]",
    "when two vehicles going straight cross paths at an uncontrolled crossroads, you give way to the vehicle on your [right|left|behind you|nobody]",
    "at a T-intersection, drivers on the road that ends must give way to [all vehicles on the continuing road|nobody|only vehicles going straight|only trucks]",
    "drivers turning at an intersection must give way to [pedestrians crossing the road they enter|nobody|only children|only cyclists]",
    "at a roundabout you give way to traffic that will cross your path from your [right|left|behind you|nowhere]",
    "in New Zealand, traffic goes around a roundabout [clockwise|anticlockwise|either way|in the direction of the first car]",
    "when going straight through a roundabout, you signal [left as you pass the exit before yours|right on the approach|left on the approach|with hazard lights]",
    "to turn right at a roundabout, you approach in the [right lane, signalling right|left lane, signalling left|left lane with no signal|right lane with hazard lights]",
    "you must signal for at least [3 seconds|1 second|10 seconds|30 seconds] before you turn or change lanes",
    "when leaving a driveway you must give way to [pedestrians and all vehicles on the road|only vehicles on the left|nobody|only buses]",
    "when you make a U-turn you must give way to [all vehicles and pedestrians|only vehicles on your right|nobody|only buses]",
    "you must not enter an intersection if you [cannot drive through it without stopping in it|are turning left|have a green light|are in the left lane]",
    "after stopping at a stop sign, you must give way to [all vehicles on the road you are entering or crossing|nobody|only vehicles on your left|only trucks]",
]

POS = {"from your right": "R", "from your left": "L", "from the opposite direction": "O"}
MV = {"going straight": "S", "turning left": "LT", "turning right": "RT"}
WHY1 = "Rule 1: if you are turning, give way to all vehicles that are not turning."
WHY2 = "Rule 2: if you are turning right, give way to vehicles coming towards you that are turning left."
WHYR = "When two vehicles going straight cross paths, give way to the vehicle coming from your right."


def nz_who(p, m, o):
    """return (I give way?, reason) for the NZ give way rules at an uncontrolled crossroads, or None if unclear"""
    if p == "O":
        if m == "RT" and o == "S":
            return True, WHY1
        if m == "S" and o == "RT":
            return False, WHY1
        if m == "RT" and o == "LT":
            return True, WHY2
        if m == "LT" and o == "RT":
            return False, WHY2
        return None
    if m == "S" and o == "S":
        return (p == "R"), WHYR
    if m in ("LT", "RT") and o == "S" and (p == "R" or m == "RT"):
        return True, WHY1
    if m == "S" and o == "RT":
        return False, WHY1
    return None


def uncontrolled(R, lv):
    me = R.choice(list(MV))
    pos = R.choice(list(POS))
    oth = R.choice(list(MV))
    r = nz_who(POS[pos], MV[me], MV[oth])
    if not r:
        return None
    a = "I give way to the other car" if r[0] else "The other car gives way to me"
    w = [x for x in ["I give way to the other car", "The other car gives way to me", "Whoever is going faster goes first", "We both stop and wave each other on"] if x != a]
    return item("You are at a crossroads with no signs or traffic lights, %s. Another car is coming %s and is %s. Who must give way?" % (me, pos, oth), a, w, r[1])


def t_int(R, lv):
    on_top = R.random() < 0.5
    me = R.choice(["turn left", "turn right"]) if not on_top else R.choice(["go straight past the side road", "turn right into the side road"])
    oth = (R.choice(["coming from your right along the continuing road", "coming from your left along the continuing road",
                     "coming along the continuing road and turning into your road"]) if not on_top
           else R.choice(["waiting to come out of the side road", "about to turn out of the side road"]))
    if not on_top:
        a = "I give way to the other car"
        why = "At a T-intersection, drivers on the terminating road (the stem of the T) give way to all vehicles on the continuing road."
    elif me == "turn right into the side road" and R.random() < 0.5:
        oth = R.choice(["coming towards you on the continuing road, going straight", "coming towards you and turning left into the same side road"])
        a = "I give way to the other car"
        why = WHY1 if "straight" in oth else WHY2
    else:
        a = "The other car gives way to me"
        why = "You are on the continuing road; drivers coming out of the terminating road must give way to you."
    road = "the road that ends (the stem of the T)" if not on_top else "the continuing road (the top of the T)"
    w = [x for x in ["I give way to the other car", "The other car gives way to me", "The car on the left always goes first", "Whoever arrives first goes first"] if x != a]
    return item("At a T-intersection with no signs, you are on %s and want to %s. Another car is %s. Who must give way?" % (road, me, oth), a, w, why)


VEH = ["a car", "a ute", "a van", "a motorcycle", "a delivery truck", "a taxi", "a campervan", "a four-wheel drive"]


def _swap(it, v):
    noun = v.split(" ", 1)[1]
    it["q"] = it["q"].replace("Another car", cap(v))
    it["c"] = [x.replace("the other car", "the " + noun).replace("The other car", "The " + noun) for x in it["c"]]
    return it


def uncontrolled2(R, lv):
    it = uncontrolled(R, lv)
    return _swap(it, R.choice(VEH)) if it else None


def t_int2(R, lv):
    it = t_int(R, lv)
    return _swap(it, R.choice(VEH)) if it else None


SG = {"a STOP sign": "s", "a GIVE WAY sign": "g", "no sign": "n"}


def signed(R, lv):
    """crossroads where one or both roads have stop or give way signs"""
    mine, other = R.choice(list(SG)), R.choice(list(SG))
    pos = R.choice(list(POS))
    me, oth = R.choice(list(MV)), R.choice(list(MV))
    a_, b_ = SG[mine], SG[other]
    if a_ == b_ == "n":
        return None
    if POS[pos] == "O" and a_ != b_:
        return None
    if a_ != "n" and b_ == "n":
        a, why = "I give way to the other vehicle", "You face a sign and the other road does not, so you must give way to traffic on that road."
    elif b_ != "n" and a_ == "n":
        a, why = "The other vehicle gives way to me", "The other driver faces a sign and you do not, so they must give way to you."
    elif a_ == "s" and b_ == "g":
        a, why = "I give way to the other vehicle", "A driver at a stop sign gives way to a driver at a give way sign."
    elif a_ == "g" and b_ == "s":
        a, why = "The other vehicle gives way to me", "A driver at a stop sign must give way to a driver at a give way sign."
    else:
        r = nz_who(POS[pos], MV[me], MV[oth])
        if not r:
            return None
        a = "I give way to the other vehicle" if r[0] else "The other vehicle gives way to me"
        why = "Both face the same sign, so the normal give way rules apply. " + r[1]
    v = R.choice(VEH)
    w = [x for x in ["I give way to the other vehicle", "The other vehicle gives way to me", "The bigger vehicle goes first", "Whoever arrives first goes first"] if x != a]
    return item("You are at a crossroads facing %s, %s. %s is coming %s, facing %s, and is %s. Who must give way?" % (mine, me, cap(v), pos, other, oth), a, w,
                why + " (At a STOP sign you must also stop completely first.)")


EXITS = {"the first exit (turning left)": "Approach in the left lane, signalling left",
         "straight ahead": "Approach in either lane (unless marked), with no signal on the approach",
         "the exit three-quarters of the way around (turning right)": "Approach in the right lane, signalling right",
         "all the way around to go back the way you came (a U-turn)": "Approach in the right lane, signalling right"}


def roundabout(R, lv):
    ex = R.choice(list(EXITS))
    a = EXITS[ex]
    if R.random() < 0.55:
        w = near(R, [v for v in EXITS.values() if v != a] + ["Approach in the left lane, signalling right", "Approach in the right lane, signalling left"], a)
        return item("You are approaching a roundabout with two approach lanes and no lane arrows, and you will take %s. How should you approach?" % ex, a, w,
                    "Left turn: left lane, signal left. Straight: no signal on the approach. Right turn or U-turn: right lane, signal right. Then signal left as you pass the exit before yours.")
    a = "Signal left as you pass the exit before yours"
    w = ["Signal right until you have left", "Give no signal at all", "Turn on your hazard lights"]
    return item("You entered a roundabout to take %s. When should you signal left?" % ex, a, w,
                "Whatever your exit, signal left as you pass the exit before the one you will take, so others know you are leaving.")


ROUND_SIT = [("A car on the roundabout is coming from your right.", "Give way to the car coming from your right"),
             ("A car is waiting to enter from the road on your left.", "Enter if the way is clear; the car on your left must give way to you"),
             ("A cyclist is already riding around the roundabout from your right.", "Give way to the cyclist"),
             ("A pedestrian is crossing the road just before the roundabout.", "Stop and let the pedestrian cross"),
             ("The roundabout is empty.", "Enter when it is safe, signalling as needed"),
             ("A truck on the roundabout is using both lanes to get around.", "Wait until the truck has passed")]


def round_scene(R, lv):
    s, a = R.choice(ROUND_SIT)
    w = near(R, [x[1] for x in ROUND_SIT if x[1] != a] + ["Speed up to get onto the roundabout first", "Sound your horn and enter"], a)
    return item("You are about to enter a roundabout. %s What should you do?" % s, a, w,
                "Give way to all traffic (including cyclists) that will cross your path from the right. Long vehicles may need both lanes.")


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
                    "Left turn: signal left. Straight: no signal on the approach. Right turn or U-turn: signal right. Then signal left as you pass the exit before yours.")
    lane = {9: "The left lane", 12: "Either lane, unless markings show otherwise", 3: "The right lane", 6: "The right lane"}[ex]
    w = [x for x in ["The left lane", "Either lane, unless markings show otherwise", "The right lane", "The shoulder"] if x != lane]
    return item("A roundabout has two approach lanes and no lane arrows. You will leave at the %d o’clock exit, entering at 6 o’clock. Which approach lane should you use?" % ex, lane, w,
                "Without arrows: turn left from the left lane, turn right or U-turn from the right lane, and go straight from either lane.")


def signal_time(R, lv):
    v = R.choice([1, 2, 3, 4, 5, 6])
    ok = v >= 3
    a = "Yes" if ok else "No, at least 3 seconds is needed"
    w = [x for x in ["Yes", "No, at least 3 seconds is needed", "No, at least 10 seconds is needed", "No signal is needed at all"] if x != a]
    who = R.choice(["You are parked at the kerb and want to pull out into traffic.", "You want to change lanes on a multi-lane road.",
                    "You are about to turn left into a side street.", "You want to turn right into a driveway."])
    return item("%s You signal for %d second%s before you move. Is that enough?" % (who, v, "" if v == 1 else "s"), a, w,
                "Signal for at least 3 seconds before you turn, change lanes or pull out.")


LEAVE = [("You are driving out of a shopping centre car park onto the road.", "Give way to pedestrians on the footpath and to all vehicles on the road"),
         ("You are reversing out of your driveway.", "Give way to pedestrians on the footpath and to all vehicles on the road"),
         ("You are pulling out from a parking space at the kerb.", "Signal for at least 3 seconds and give way to all traffic"),
         ("You are coming out of a service lane onto a main road.", "Give way to pedestrians on the footpath and to all vehicles on the road"),
         ("You are turning left into a side street and a pedestrian is crossing it.", "Give way to the pedestrian"),
         ("You are turning into a service station across the footpath.", "Give way to pedestrians on the footpath")]


def leave(R, lv):
    s, a = R.choice(LEAVE)
    who = R.choice(["A man with a pram is walking along the footpath.", "A cyclist is riding along the road towards you.", "The road looks clear.",
                    "A car is coming along the road from your right.", "Two children are walking past on the footpath."])
    w = near(R, [x[1] for x in LEAVE if x[1] != a] + ["Go first, because you were there first", "Sound your horn and go"], a)
    return item("%s %s What is the rule?" % (s, who), a, w,
                "Drivers entering a road from a driveway, car park or other place off the road give way to pedestrians on the footpath and to all vehicles on the road.")


# ================================================================ speed and following distance
SPEED_QA = [
    ("How far behind the vehicle in front should you stay in good conditions?", "At least 2 seconds", ["At least 1 second", "At least 10 seconds", "About one car length"],
     "Use the 2-second rule: when the vehicle ahead passes a fixed point, you should not reach that point until at least 2 seconds later."),
    ("When should you use the 4-second rule instead of the 2-second rule?", "In bad weather, on wet or slippery roads, or when towing a trailer",
     ["Only on motorways", "Only in towns at 50 km/h", "Never; 2 seconds is always enough"],
     "In poor conditions, or with a trailer, you take longer to stop, so leave at least 4 seconds."),
    ("What is the speed limit for a car towing a trailer on the open road?", "90 km/h", ["100 km/h", "80 km/h", "110 km/h"],
     "Light vehicles towing a trailer must not go faster than 90 km/h, even where the limit is 100 km/h or more."),
    ("What happens to your stopping distance if you double your speed?", "It increases a lot more than double, because braking distance increases about four times",
     ["It stays the same", "It exactly doubles", "It halves"],
     "Reaction distance doubles, but braking distance increases about four times when speed doubles."),
    ("What is reaction distance?", "The distance you travel between seeing a hazard and starting to brake",
     ["The distance needed to stop once you brake", "The distance to the car in front", "The length of a skid mark"],
     "Total stopping distance = reaction distance + braking distance."),
    ("Is the speed limit a safe speed in all conditions?", "No; it is the maximum in good conditions, and you must drive slower when conditions are poor",
     ["Yes, you must always drive at the limit", "Yes, unless a police car is present", "No; you may go 10 km/h over in good weather"],
     "Adjust your speed for weather, traffic, road surface and visibility."),
    ("How fast may you pass a school bus that has stopped to let children on or off?", "No faster than 20 km/h, in either direction",
     ["The normal limit, if no children are seen", "No faster than 50 km/h", "You must stop until the bus leaves"],
     "Children may run out from behind the bus. Slow to 20 km/h when passing it, whichever way you are going."),
    ("Are learner and restricted drivers in New Zealand given a lower speed limit than other car drivers?", "No; they must obey the same speed limits as everyone else",
     ["Yes, they may not drive faster than 80 km/h", "Yes, they may not drive faster than 90 km/h", "Yes, they may not drive on roads signed over 50 km/h"],
     "New Zealand has no special speed limits for learner or restricted car drivers. Everyone must obey the posted limit and drive to the conditions."),
    ("What is the usual speed limit in a town or city with no speed limit signs?", "50 km/h", ["60 km/h", "40 km/h", "70 km/h"],
     "Unless signs show another limit, the urban limit is 50 km/h."),
    ("Why is speeding a major cause of crashes?", "You have less time to react, need further to stop and hit harder if you crash",
     ["It makes your tyres hotter", "It uses more fuel", "Speed cameras distract drivers"],
     "Higher speed means more reaction distance, more braking distance and much more crash energy."),
    ("What does the 2-second rule help you keep?", "A safe gap to the vehicle in front", ["A legal speed", "A safe distance from parked cars", "Enough fuel for the trip"],
     "Two seconds gives you time to react and stop if the vehicle ahead stops suddenly in good conditions."),
    ("A driver behind you is following too closely. What should you do?", "Increase your gap to the car in front, and let the tailgater pass when it is safe",
     ["Brake suddenly to warn them", "Speed up to get away from them", "Wave them past on a curve"],
     "A bigger gap in front gives you both more time to stop. When it is safe, move left and let them pass."),
    ("When must you drive slower than the posted speed limit?", "When conditions such as rain, fog, traffic or a poor road surface make the limit unsafe",
     ["Never; the limit is the speed you must drive", "Only when a police car is behind you", "Only near schools"],
     "The speed limit is the maximum. Choose a lower speed when conditions call for it."),
    ("Your speedometer shows 105 km/h on a 100 km/h road. Are you speeding?", "Yes; any speed over the limit is speeding",
     ["No; you are allowed 10 km/h over", "No, if the road is straight", "Only if a police officer sees you"],
     "The speed limit is a maximum, not a target. Even a few km/h over is speeding and can get you a fine."),
]
SPEED_TF = [
    "in good conditions you should keep at least a [2-second|1-second|half-second|10-second] gap to the vehicle in front",
    "in bad weather or on wet roads you should increase your following gap to at least [4 seconds|2 seconds|1 second|half a second]",
    "when towing a trailer you should keep a following gap of at least [4 seconds|2 seconds|1 second|10 seconds]",
    "a car towing a trailer must not go faster than [90 km/h|100 km/h|110 km/h|80 km/h] on the open road",
    "if you double your speed, your braking distance becomes about [four times as long|twice as long|the same|half as long]",
    "total stopping distance is reaction distance plus [braking distance|following distance|parking distance|lane width]",
    "the speed limit is the [maximum speed in good conditions|speed you must always drive|minimum speed|advised speed for trucks]",
    "when you pass a stationary school bus that is picking up or dropping off children, you must not go faster than [20 km/h|30 km/h|40 km/h|50 km/h]",
    "learner and restricted car drivers must obey [the same speed limits as other drivers|a 80 km/h maximum|a 90 km/h maximum|a 50 km/h maximum]",
    "the usual speed limit in a town or city with no signs is [50 km/h|60 km/h|40 km/h|70 km/h]",
    "the usual speed limit on an open road with no signs is [100 km/h|110 km/h|90 km/h|80 km/h]",
    "a higher speed means you [need further to stop|stop in a shorter distance|react faster|have more time to react]",
    "reaction distance is the distance travelled [before you start to brake|while braking|after stopping|while reversing]",
    "if a driver is tailgating you, you should [increase the gap to the car in front|brake suddenly|speed up|wave them past on a curve]",
]


def gap_count(R, lv):
    sec = R.choice([1, 2, 3, 4, 5])
    cond = R.choice([("on a dry, sunny day", 2), ("in heavy rain", 4), ("towing a trailer on a dry road", 4), ("on a dry suburban road", 2),
                     ("on a wet, slippery road", 4), ("on a dry motorway in light traffic", 2)])
    ok = sec >= cond[1]
    a = "Yes, the gap is big enough" if ok else "No, drop back to a bigger gap"
    w = [x for x in ["Yes, the gap is big enough", "No, drop back to a bigger gap", "Yes, but only if you cover the brake pedal", "No, you should pass at once"] if x != a]
    return item("You are driving %s. The car in front passes a power pole and you reach the same pole %d second%s later. Is your following distance safe?" % (cond[0], sec, "" if sec == 1 else "s"),
                a, w, "Use the 2-second rule in good conditions and the 4-second rule in bad weather, on wet roads or when towing. Here you need at least %d seconds." % cond[1])


ROADS2 = [("an expressway signed 110 km/h", 110), ("an open road with no speed sign", 100), ("a town street with no speed sign", 50),
          ("a road signed 80 km/h", 80), ("a road signed 70 km/h", 70), ("a road signed 60 km/h", 60), ("a state highway signed 100 km/h", 100),
          ("a road past a school while the school variable speed sign shows 30", 30), ("a road signed 40 km/h", 40),
          ("a 50 km/h road while you pass a school bus that has stopped to drop off children", 20)]
DRV = [("a learner driver with your supervisor", 999), ("a restricted licence holder", 999), ("a full licence holder", 999),
       ("a full licence holder towing a boat trailer", 90), ("a restricted licence holder towing a small trailer", 90)]


def max_speed(R, lv):
    who, cap_ = R.choice(DRV)
    road, lim = R.choice(ROADS2)
    a = min(cap_, lim)
    w = near(R, ["%d km/h" % x for x in sorted({lim, 90, 100, 110, 80, 60, 50, 30}) if x != a], "%d km/h" % a)
    why = "The limit there is %d km/h." % lim
    if cap_ < 999:
        why += " A light vehicle towing a trailer must not exceed 90 km/h, so the lower figure applies: %d km/h." % a
    else:
        why += " Learner and restricted drivers have no special speed limit in New Zealand."
    return item("You are %s, driving on %s. What is the highest speed you may drive?" % (who, road), "%d km/h" % a, w, why)


SPEED_SIT = [("heavy rain is falling and you can see only 100 metres ahead", "slow"), ("it is a clear, dry day on a straight road", "limit"),
             ("you pass a school bus that has stopped to drop off children", "20"), ("there is black ice on a shaded corner", "slow"),
             ("a kiwi crossing sign is shown and it is dark", "slow"), ("the road is covered in loose chip seal", "slow"),
             ("thick fog is lying in a valley", "slow"), ("you are behind a line of traffic moving at the limit on a clear day", "limit"),
             ("you are towing a trailer on an open road", "90"),
             ("strong crosswinds are blowing on an exposed bridge", "slow"), ("the sun is low and shining straight into your eyes", "slow"),
             ("you are driving at night on an unlit, winding road", "slow"), ("snow is starting to settle on the road", "slow"),
             ("traffic is light and the road is dry and straight in daylight", "limit"), ("there are cows being moved along the road ahead", "slow"),
             ("you are towing a caravan on a dry open road", "90"), ("children are getting off a stopped school bus on the other side of the road", "20")]


def speed_sit(R, lv):
    s, k = R.choice(SPEED_SIT)
    v = R.choice([60, 70, 80, 100]) if k not in ("90",) else R.choice([100, 110])
    ans = {"slow": "Slow down well below %d km/h, to a speed that suits the conditions" % v,
           "limit": "You may drive at up to %d km/h if it is safe" % v,
           "20": "Slow to no more than 20 km/h while you pass",
           "90": "Drive at no more than 90 km/h"}
    a = ans[k]
    w = near(R, [x for x in ans.values() if x != a] + ["Speed up to %d km/h to get past quickly" % (v + 10), "Stop in your lane until conditions are perfect"], a)
    return item("The speed limit is %d km/h and %s. What should you do?" % (v, s), a, w,
                "The speed limit is the maximum in good conditions. Slow down for poor conditions, to 20 km/h past a stopped school bus, and keep to 90 km/h when towing.")


# ================================================================ passing, lanes and sharing the road
PASS_QA = [
    ("On which side should you normally pass another vehicle?", "On the right", ["On the left", "On either side", "On the shoulder"],
     "Pass on the right. You may pass on the left only in some cases, such as when the vehicle ahead is turning right."),
    ("When may you pass on the left?", "When the vehicle in front is turning right and has signalled, or on a road with two or more lanes going your way",
     ["Whenever the left shoulder is empty", "Never", "Only on gravel roads"],
     "You may pass on the left of a vehicle turning right, or in a lane on a multi-lane or one-way road. Never use the shoulder to pass."),
    ("Another vehicle is passing you. What should you do?", "Keep left and do not speed up", ["Speed up so it cannot pass", "Move to the right", "Brake hard"],
     "Make it easy for the other driver: keep left and keep a steady speed, or slow a little."),
    ("May you exceed the speed limit to pass another vehicle?", "No, never", ["Yes, by up to 10 km/h", "Yes, if the road is clear", "Yes, on open roads"],
     "The speed limit applies even while you pass. If you cannot pass within the limit, do not pass."),
    ("When must you not pass?", "When you cannot see far enough ahead, such as near a curve, a hill or an intersection, or where there is a no-passing line on your side",
     ["On a straight road with a clear view", "In a passing lane", "On a multi-lane road with a clear lane"],
     "Pass only when you can see that the road ahead is clear for the whole move."),
    ("What is a slow vehicle bay for?", "For slower vehicles to pull into briefly so that faster traffic can pass",
     ["For parking overnight", "For passing on the left at speed", "For buses only"],
     "If you are driving slowly with traffic building up behind you, use the slow vehicle bay to let others pass, then rejoin safely."),
    ("You are driving slowly on a winding road and a queue of cars is behind you. What should you do?", "Pull over where it is safe and let them pass",
     ["Keep going; they must wait", "Speed up past the safe speed", "Brake so they drop back"],
     "Be courteous: use a slow vehicle bay or a safe place to pull over and let faster traffic pass."),
    ("Your lane is ending and lane lines are marked. What must you do to move across?", "Give way to vehicles in the lane you are moving into",
     ["Vehicles in the other lane must let you in", "Stop at the end of your lane", "Sound your horn and move across"],
     "When you change lanes, give way to vehicles already in the lane you move into."),
    ("An ambulance with flashing lights and a siren is behind you. What should you do?", "Move to the left and stop if needed, as soon as it is safe, to let it pass",
     ["Stop where you are, in the lane", "Speed up to stay ahead of it", "Ignore it if your light is green"],
     "You must give way to emergency vehicles using flashing lights or a siren. Pull over safely and let them pass."),
    ("How much room does the Road Code advise you to give a cyclist when you pass?", "At least 1.5 metres", ["At least 30 centimetres", "At least 50 centimetres", "No room is needed"],
     "Give cyclists plenty of room. The Road Code advises at least 1.5 metres, and more at higher speeds."),
    ("Why should you stay well back from a truck?", "So the truck driver can see you in their mirrors and you can see the road ahead",
     ["So you can use the truck's slipstream", "Trucks never brake", "To be ready to pass on a curve"],
     "If you cannot see the truck's mirrors, the driver cannot see you."),
    ("You are joining a motorway from an on-ramp. What should you do?", "Match the speed of motorway traffic and merge into a safe gap, giving way to vehicles already on the motorway",
     ["Stop at the end of the ramp and wait for an empty motorway", "Expect motorway traffic to let you in", "Drive along the shoulder until a gap appears"],
     "Use the ramp to build up speed, then merge smoothly into a gap. Traffic on the motorway has priority."),
    ("What should you do before changing lanes?", "Check mirrors and blind spots and signal for at least 3 seconds",
     ["Signal and move at the same time", "Just check the rear-view mirror", "Sound your horn"],
     "Mirror, signal, head check for blind spots, then move when there is a safe gap."),
    ("At the end of a passing lane, the lane you are in ends. What must you do?", "Give way to vehicles in the lane you are merging into",
     ["Speed up so you get ahead", "Stop at the end of the lane", "Expect the other driver to brake for you"],
     "Plan to finish passing before the lane ends. If you cannot, drop back and merge behind."),
]
PASS_TF = [
    "you should normally pass on the [right|left|shoulder|footpath]",
    "a driver being passed should [keep left and not speed up|speed up|move to the right|brake hard]",
    "you may not exceed the speed limit [even while passing|except when passing|on open roads|at night]",
    "slower drivers should use a slow vehicle bay to [let faster traffic pass|park overnight|pass on the left|turn around]",
    "when you change lanes, you must give way to vehicles [in the lane you move into|behind you in your lane|parked nearby|on the footpath]",
    "you must give way to emergency vehicles showing flashing lights or sounding a [siren|horn only|radio|bell]",
    "the Road Code advises leaving at least [1.5 metres|30 centimetres|50 centimetres|10 centimetres] when passing a cyclist",
    "if you cannot see a truck's mirrors, the truck driver [cannot see you|can see you clearly|will stop|will move left]",
    "when joining a motorway, you must give way to [vehicles already on the motorway|nobody|vehicles behind you on the ramp|parked cars]",
    "before changing lanes you should check your mirrors and [blind spots|tyres|fuel gauge|radio]",
    "you must not pass where there is a [solid yellow no-passing line on your side|broken white line on your side|passing lane|clear view far ahead]",
    "you may pass on the left of a vehicle that is [turning right and signalling|going straight on a two-lane road|turning left|parked on the right]",
    "you must never pass by driving on the [road shoulder|right lane of a multi-lane road|passing lane|broken white line on your side]",
    "at the end of a passing lane, drivers in the lane that ends must [give way to vehicles in the other lane|speed up|stop|use the shoulder]",
]

OVT = [("on a straight road with a broken white centre line and a clear view far ahead", True), ("on a curve where you cannot see oncoming traffic", False),
       ("just before the crest of a hill", False), ("where there is a solid yellow no-passing line on your side", False), ("at an intersection", False),
       ("in a marked passing lane", True), ("approaching a railway level crossing", False), ("near a pedestrian crossing where a car has stopped", False),
       ("on a multi-lane road where the right lane is clear", True), ("where you would have to go over the speed limit to get past", False),
       ("in fog, where you can see only 50 metres ahead", False), ("on a one-lane bridge", False),
       ("at the start of a long straight with a broken white centre line and no oncoming traffic", True), ("where the road is marked with yellow no-passing lines on both sides", False),
       ("when an oncoming car is close and you are not sure you have time", False), ("on a motorway, using the right-hand lane when it is clear", True),
       ("just before a narrow bridge", False), ("where the other vehicle is already doing the speed limit", False),
       ("in a passing lane that ends in 100 metres, with the vehicle you are passing still well ahead of you", False)]
WHAT = ["a slow car", "a tractor", "a logging truck", "a car towing a caravan", "a campervan", "a stock truck"]


WHEN = ["", " It is a fine afternoon.", " It is early morning.", " It is getting dark.", " The road is dry."]


def overtake(R, lv):
    where, ok = R.choice(OVT)
    wh = R.choice(WHAT)
    a = "Yes, if it is safe and within the speed limit" if ok else "No, wait until it is safe and legal"
    w = [x for x in ["Yes, if it is safe and within the speed limit", "No, wait until it is safe and legal", "Yes, if you sound your horn first",
                     "Yes, if you turn on your hazard lights"] if x != a]
    return item("You are behind %s %s.%s May you pass?" % (wh, where, R.choice(WHEN)), a, w,
                "Pass only where you can see the road ahead is clear, where the lines allow it, and without exceeding the speed limit. Never pass near crests, curves, intersections, level crossings, one-lane bridges or a car stopped at a pedestrian crossing.")


LEFT = [("The car in front is signalling right and waiting to turn right.", True, "You may pass on the left of a vehicle turning right, if it is safe."),
        ("The car in front is going straight on a two-lane road.", False, "On a road with one lane each way you pass on the right, not on the left."),
        ("You are in the left lane of a multi-lane road and the right lane is moving slower.", True, "On a road with two or more lanes going your way you may pass on the left, if it is safe."),
        ("The car in front is going straight and you could pass on the sealed shoulder.", False, "You must not use the shoulder to pass."),
        ("You are on a one-way street with two lanes and the car in the right lane is slower.", True, "On a one-way street with marked lanes you may pass on the left when it is safe."),
        ("A truck in front is turning left using part of the right lane.", False, "Do not pass a long vehicle on the side it is turning towards.")]


def pass_left(R, lv):
    s, ok, why = R.choice(LEFT)
    a = "Yes, if it is safe" if ok else "No"
    w = [x for x in ["Yes, if it is safe", "No", "Only if you sound your horn", "Only below 40 km/h"] if x != a]
    return item("%s%s May you pass it on the left?" % (s, R.choice(WHEN)), a, w, why)


MERGE = [("Your lane ends and lane lines are marked. A car is in the lane you are moving into, slightly behind you.", "Give way to the car in that lane"),
         ("Two lanes merge where a sign says MERGE LIKE A ZIP and traffic is heavy.", "Take turns with the other lane, one vehicle at a time"),
         ("You want to move from the left lane to the right lane. A car is already in the right lane beside you.", "Give way to the car in the right lane"),
         ("You are joining a motorway from an on-ramp.", "Give way to vehicles already on the motorway"),
         ("Your lane is closed ahead for road works and traffic is heavy.", "Use your lane up to the merge point, then merge in turn"),
         ("A passing lane is ending and you have not finished passing the truck.", "Drop back and merge behind the truck"),
         ("A car in the lane beside you signals that it wants to move into your lane.", "Ease off and let it in if it is safe"),
         ("You are on the motorway and a car is trying to merge from the on-ramp beside you.", "Keep a steady speed or move right if it is safe, to help it merge"),
         ("The right lane is ending at a sign that says LANES MERGE and you are in the left lane.", "Keep your speed steady and leave a gap for merging traffic")]


def merge(R, lv):
    s, a = R.choice(MERGE)
    w = near(R, [x[1] for x in MERGE if x[1] != a] + ["Speed up and push in", "Stop until the other lane is completely empty"], a)
    return item("%s%s What should you do?" % (s, R.choice(WHEN)), a, w,
                "When changing lanes or entering a lane with lines, give way to vehicles already in it. Where two lanes merge into one, take turns like the teeth of a zip.")


SPACE = [0.5, 0.8, 1.0, 1.2, 1.5, 2.0]


def cyclist_gap(R, lv):
    v = R.choice([50, 60, 80, 100])
    g = R.choice(SPACE)
    ok = g >= 1.5
    gs = ("%.1f" % g).rstrip("0").rstrip(".")
    a = "Yes, that is at least what the Road Code advises" if ok else "No, the Road Code advises at least 1.5 metres"
    w = [x for x in ["Yes, that is at least what the Road Code advises", "No, the Road Code advises at least 1.5 metres", "No, you must stay behind cyclists at all times",
                     "Yes, cyclists must keep out of your way"] if x != a]
    return item("You are passing a cyclist on a %d km/h road. You will leave a gap of %s metre%s. Is that enough?" % (v, gs, "" if g == 1 else "s"), a, w,
                "The Road Code advises giving cyclists at least 1.5 metres when you pass, and more at higher speeds. If you cannot, wait until it is safe.")


EMERG = [("An ambulance with flashing lights and a siren is coming up behind you.", "move"), ("A fire engine with lights and siren is approaching an intersection where your light is green.", "wait"),
         ("A police car is stopped on the shoulder with its red and blue lights flashing.", "slow"), ("A tow truck is working at a crash on the side of the road with its lights flashing.", "slow"),
         ("A police car is parked on the side of the road with no lights on.", "normal"), ("A school bus ahead has stopped and children are getting off.", "20")]


def emergency(R, lv):
    s, k = R.choice(EMERG)
    v = R.choice([50, 60, 80, 100])
    ans = {"move": "Move to the left and stop if needed to let it pass", "wait": "Stay where you are until it has gone through, even on green",
           "slow": "Slow down and give it plenty of room as you pass", "normal": "Drive at a safe speed within the %d km/h limit, ready to slow down" % v,
           "20": "Slow to 20 km/h while you pass"}
    a = ans[k]
    w = near(R, [x for x in ans.values() if x != a] + ["Speed up to get past quickly", "Follow closely behind it"], a)
    why = {"move": "You must give way to emergency vehicles using lights or a siren. Move left and stop if you need to, when it is safe.",
           "wait": "Give way to emergency vehicles with lights or a siren, even if your light is green.",
           "slow": "Workers and officers are close to traffic. Slow right down and move over if you can.",
           "normal": "No lights are on, but stay alert in case someone steps out.",
           "20": "Slow to 20 km/h when you pass a school bus that has stopped to pick up or drop off children."}[k]
    road = R.choice(["a state highway", "a suburban street", "a motorway", "a country road", "a busy town road"])
    return item("You are driving on %s with a %d km/h limit. %s What should you do?" % (road, v, s), a, w, why)


KEEP = [(110, 2), (100, 2), (80, 2), (60, 2), (100, 3), (50, 2)]


def keep_left(R, lv):
    v, n_ = R.choice(KEEP)
    sign = R.random() < 0.4
    doing, ex = R.choice([("cruising, with the left lane clear", False), ("passing a slower car", True), ("about to turn right at the next intersection", True),
                          ("cruising at the limit, with the left lane clear", False), ("about to take a right-hand exit", True)])
    a = "Yes" if ex else "No, move back to the left lane when it is safe"
    w = [x for x in ["Yes", "No, move back to the left lane when it is safe", "Only if you drive faster than the left lane", "Only at night"] if x != a]
    why = "On roads with two or more lanes going your way%s, keep left unless you are passing or about to turn right." % (" and a KEEP LEFT UNLESS PASSING sign" if sign else "")
    return item("You are on a %d km/h road with %d lanes in your direction%s. You are in the right lane, %s. May you stay in the right lane?" %
                (v, n_, " and a KEEP LEFT UNLESS PASSING sign" if sign else "", doing), a, w, why)


SHARE = [("A cyclist is riding in the middle of your lane on a narrow street.", "Stay behind until it is safe to pass with enough room"),
         ("You want to open your door after parking next to a cycle lane.", "Check your mirror and over your shoulder for cyclists first"),
         ("You are about to turn left across a cycle lane and a cyclist is coming up on your left.", "Give way to the cyclist, then turn"),
         ("A horse and rider are on the side of a country road ahead.", "Slow down, give plenty of room and do not sound your horn"),
         ("A truck ahead is turning left from the right-hand lane.", "Stay behind it until it has finished turning"),
         ("You are following a truck and cannot see its side mirrors.", "Drop back so the truck driver can see you"),
         ("A logging truck is coming towards you on a narrow, winding road.", "Slow down and keep as far left as is safe"),
         ("A pedestrian with a white cane is waiting to cross at the corner where you are turning.", "Stop and give way to the pedestrian"),
         ("A child chases a ball onto the road between parked cars.", "Brake and stop; children may not see you"),
         ("An elderly pedestrian is still crossing when your light turns green.", "Wait until they have finished crossing"),
         ("A person on an e-scooter is riding on the road ahead of you.", "Slow down and give them plenty of room as you pass"),
         ("A tractor is moving slowly on a rural road with a queue behind it.", "Stay patient and pass only when it is safe and legal"),
         ("A bus ahead has stopped at a bus stop and people are getting off.", "Pass slowly, watching for people stepping out in front of the bus"),
         ("A motorcyclist ahead is wobbling on a gravel patch.", "Drop back and give the rider plenty of room"),
         ("A group of runners is on the edge of a country road with no footpath.", "Slow down and move out to give them room when it is safe"),
         ("A cyclist ahead signals that they are moving out to turn right.", "Slow down and let the cyclist move across"),
         ("A truck is reversing into a driveway and its beeper is sounding.", "Stop and wait until the truck has finished"),
         ("A person in a mobility scooter is crossing the road slowly.", "Stop and wait until they have crossed"),
         ("A large campervan ahead keeps drifting to the left edge on a narrow road.", "Stay well back until you can pass safely"),
         ("An oncoming truck on a narrow gravel road throws up dust and stones.", "Slow down and keep left until it has passed")]


def share(R, lv):
    s, a = R.choice(SHARE)
    w = near(R, [x[1] for x in SHARE if x[1] != a] + ["Sound your horn and drive past", "Speed up to get past quickly"], a)
    when = R.choice(["", " It is raining.", " It is early morning.", " It is late afternoon."])
    return item("%s%s What should you do?" % (s, when), a, w,
                "Share the road: give cyclists, motorcyclists, riders and pedestrians room and time, and give heavy vehicles the space they need to turn and stop.")


# ================================================================ parking and stopping
PARK_QA = [
    ("How close may you park to an intersection where no broken yellow lines are marked?", "No closer than 6 metres", ["No closer than 1 metre", "No closer than 3 metres", "No closer than 20 metres"],
     "You must not park within 6 metres of an intersection, so drivers can see around the corner."),
    ("How close may you park to the approach side of a pedestrian crossing where no broken yellow lines are marked?", "No closer than 6 metres",
     ["No closer than 1 metre", "No closer than 3 metres", "No closer than 10 metres"],
     "Park at least 6 metres back from the approach side of a crossing, so drivers can see people about to cross."),
    ("What is the closest distance your vehicle may be parked to a vehicle entrance (driveway)?", "1 metre", ["Half a metre", "2 metres", "6 metres"],
     "Leave at least 1 metre so that vehicles can turn into and out of the entrance."),
    ("How close may you park to a fire hydrant, if no one stays with your car?", "No closer than 50 centimetres", ["You may park on top of it", "No closer than 5 centimetres", "No closer than 20 metres"],
     "You must not park within 50 cm of a fire hydrant, or over one, unless a licensed driver who can move the car stays with it."),
    ("When may you park over a fire hydrant?", "Only if a licensed driver who can move the vehicle stays with it", ["At night only", "For up to 5 minutes", "Never, even with someone in the car"],
     "Fire crews must be able to reach hydrants at once, so someone must be ready to move the car."),
    ("How close may you park to a bus stop that is marked only by a sign?", "No closer than 6 metres", ["No closer than 1 metre", "On the stop, for up to 2 minutes", "No closer than 50 metres"],
     "Leave at least 6 metres so the bus can pull in and out. Do not stop on a bus stop in a private car."),
    ("May you stop on a bus stop in a private car to drop someone off?", "No", ["Yes, for up to 2 minutes", "Yes, if no bus is in sight", "Yes, at night"],
     "Bus stops are for buses. Find a legal place to stop."),
    ("What do broken yellow lines along the kerb mean?", "No stopping or parking at any time", ["Parking for 5 minutes", "Parking for taxis only", "A cycle lane"],
     "You must not stop on broken yellow lines at any time."),
    ("On a two-way road, which side of the road must you park on?", "The left side, facing the same way as the traffic", ["Either side, facing any way", "The right side", "Only in the middle"],
     "Park on the left, parallel to the kerb. You may park on the right only on a one-way road."),
    ("When may you park on the right-hand side of the road?", "On a one-way road", ["At night", "When the left side is full", "Never"],
     "On a two-way road you must park on the left. On a one-way road you may park on either side."),
    ("What does a sign showing P60 mean?", "You may park for up to 60 minutes during the times shown", ["Parking costs $60", "Parking is not allowed for 60 metres", "The speed limit in the car park is 60 km/h"],
     "P with a number shows the time limit in minutes: P15 is 15 minutes, P60 is one hour, P120 is two hours."),
    ("When may you park in a loading zone?", "Only when you are loading or unloading goods, for the time allowed", ["At any time for up to an hour", "Only at night", "Never"],
     "Loading zones are for vehicles loading or unloading goods. Check the sign for who may use it and for how long."),
    ("Who may park in a mobility park (with the wheelchair symbol)?", "Only vehicles displaying a valid mobility parking permit", ["Anyone for up to 5 minutes", "Anyone with a passenger", "Only taxis"],
     "Mobility parks are only for vehicles that show a valid permit."),
    ("Why should you not double park beside another parked car?", "It is not allowed, because it blocks the road and puts others at risk", ["It is allowed for up to 5 minutes", "It is allowed if you stay in the car", "It is allowed at night"],
     "Double parking is against the rules. Find a proper park."),
    ("You park on a steep downhill road with a kerb. What does the Road Code suggest you do with your front wheels?", "Turn them towards the kerb", ["Turn them away from the kerb", "Keep them straight", "It does not matter"],
     "If the car rolls, it will roll into the kerb, not into traffic. Also use the handbrake and leave it in gear (or Park)."),
]
PARK_TF = [
    "you must not park within [6 metres|1 metre|3 metres|20 metres] of an intersection where no broken yellow lines are marked",
    "you must not park within [6 metres|1 metre|3 metres|10 metres] of the approach side of a pedestrian crossing",
    "you must not park within [1 metre|6 metres|3 metres|50 centimetres] of a vehicle entrance",
    "you must not park within [50 centimetres|1 metre|6 metres|20 metres] of a fire hydrant unless a licensed driver who can move the car stays with it",
    "you must not park within [6 metres|1 metre|20 metres|50 metres] of a bus stop marked only by a sign",
    "broken yellow lines at the kerb mean [no stopping at any time|parking for 5 minutes|taxi parking|a bus lane]",
    "on a two-way road you must park on the [left side, facing the direction of traffic|right side|either side|footpath]",
    "you may park on the right-hand side of the road only on a [one-way road|two-way road|motorway|country road]",
    "a P60 sign means you may park for up to [60 minutes|60 seconds|60 hours|6 minutes]",
    "a P15 sign means you may park for up to [15 minutes|15 hours|1.5 hours|5 minutes]",
    "a mobility park may be used only by vehicles displaying a [valid mobility parking permit|learner plate|taxi sign|tourist pass]",
    "loading zones are for vehicles [loading or unloading goods|parking all day|waiting for passengers|washing cars]",
    "you must not stop a private car on a [bus stop|quiet residential street|marked parking bay|wide grass verge without signs]",
    "when parking downhill next to a kerb, the Road Code suggests turning your front wheels [towards the kerb|away from the kerb|straight ahead|to the middle of the road]",
]

FEAT = [("an intersection (no broken yellow lines)", 6.0), ("the approach side of a pedestrian crossing (no broken yellow lines)", 6.0), ("a driveway (vehicle entrance)", 1.0),
        ("a fire hydrant, with nobody staying in the car", 0.5), ("a bus stop marked only by a sign", 6.0)]


def park_dist(R, lv):
    nm, d = R.choice(FEAT)
    if R.random() < 0.55:
        g = R.choice([0.3, 0.5, 0.8, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0])
        ok = g >= d
        gs = ("%.1f" % g).rstrip("0").rstrip(".")
        a = "Yes" if ok else "No, you are too close"
        w = [x for x in ["Yes", "No, you are too close", "Only for up to 5 minutes", "Only with your hazard lights on"] if x != a]
        ds = "50 centimetres" if d == 0.5 else "%d metre%s" % (d, "" if d == 1 else "s")
        return item("You want to park %s metre%s from %s. Is that allowed?" % (gs, "" if g == 1 else "s", nm), a, w,
                    "You must not park closer than %s to %s." % (ds, nm))
    ans = "50 centimetres" if d == 0.5 else "%d metre%s" % (d, "" if d == 1 else "s")
    w = [x for x in ["50 centimetres", "1 metre", "6 metres", "3 metres", "10 metres", "20 metres"] if x != ans]
    R.shuffle(w)
    return item("What is the closest you may park to %s?" % nm, ans, w[:3], "You must not park closer than %s to %s." % (ans, nm))


TP = [("P5", 5), ("P10", 10), ("P15", 15), ("P30", 30), ("P60", 60), ("P120", 120), ("P180", 180)]


def timed(R, lv):
    sg, mins = R.choice(TP)
    h = R.choice([8, 9, 10, 11, 12, 13, 14, 15, 16])
    m = R.choice([0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
    t = h * 60 + m
    a = hm(t + mins)
    w = list(dict.fromkeys(x for x in [hm(t + mins * 2), hm(t + 60) if mins != 60 else hm(t + 30), hm(t + mins // 2) if mins > 10 else hm(t + 15), hm(t + 10)] if x != a))
    if len(w) < 3:
        return None
    return item("A sign shows <b>%s</b>, and the time limit applies now. You park at %s. By when must you leave?" % (sg, hm(t)), a, w[:3],
                "%s means you may park for up to %d minutes. %s + %d minutes = %s." % (sg, mins, hm(t), mins, a))


STREET = [("on the footpath", False, "You must not park on a footpath."), ("on a flush median in the middle of the road", False, "You must not park on a flush median or a traffic island."),
          ("in a mobility park without a permit", False, "Mobility parks are only for vehicles displaying a valid mobility parking permit."),
          ("beside another car that is parked at the kerb (double parking)", False, "Double parking is not allowed."),
          ("parallel to the kerb on the left, facing the direction of traffic", True, "That follows the parking rules."),
          ("on a two-way road, on the right-hand side facing the oncoming traffic", False, "On a two-way road you must park on the left, facing the direction of traffic."),
          ("across your neighbour's driveway while you visit them", False, "You must not park in front of, or within 1 metre of, a vehicle entrance."),
          ("on broken yellow lines at the kerb", False, "Broken yellow lines mean no stopping at any time."),
          ("in a cycle lane", False, "You must not park in a cycle lane or other special vehicle lane."),
          ("in a marked parking bay, within the lines, during the time limit", True, "Park within the marked bay and keep to the time limit."),
          ("on a bus stop", False, "Bus stops are only for buses.")]


def street(R, lv):
    s, ok, why = R.choice(STREET)
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only for up to 2 minutes", "Only with your hazard lights on"] if x != a]
    when = R.choice(["at 3 pm on a weekday", "on a Saturday morning", "at night", "for five minutes"])
    return item("There are no signs nearby. May you park %s %s?" % (s, when), a, w, why)


SIGNS_T = [("P60 8am-6pm MON-FRI", "P", 60, 8, 18), ("P120 9am-5pm MON-FRI", "P", 120, 9, 17), ("P30 8am-6pm MON-FRI", "P", 30, 8, 18),
           ("P15 7am-7pm MON-FRI", "P", 15, 7, 19), ("CLEARWAY 7-9am MON-FRI", "C", 0, 7, 9), ("CLEARWAY 4-6pm MON-FRI", "C", 0, 16, 18)]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def sign_time(R, lv):
    sg, kind, mins, h0, h1 = R.choice(SIGNS_T)
    d = R.choice(DAYS)
    h = R.choice([7, 8, 9, 11, 13, 15, 16, 17, 19])
    stay = R.choice([10, 20, 45, 90, 150, 300])
    on = d not in ("Saturday", "Sunday") and h0 <= h < h1
    if kind == "C":
        if on:
            ok, why = False, "The clearway times include %s at %s, so you must not stop there at all." % (d, hm(h * 60))
        else:
            ok, why = True, "%s at %s is outside the clearway times, so you may park (as long as no other rule stops you)." % (d, hm(h * 60))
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
    U("intersections-and-giving-way", 1, "Intersections, Roundabouts and the Give Way Rules", "Intersections and Giving Way",
      "NZ Road Code theory test practice on the give way rules: turning traffic, right-turners and left-turners, T-intersections, stop and give way signs, roundabouts and driveways, with answers.",
      "Turning? Give way to traffic not turning", "Rule 1 and Rule 2, crossroads and T-intersections, stop and give way signs, roundabout signals, 3-second signals, driveways and U-turns.",
      "Give way rules at intersections, roundabouts and driveways",
      ["<b>Rule 1:</b> if you are turning, give way to all vehicles that are <b>not turning</b>. <b>Rule 2:</b> if you are turning right, give way to oncoming vehicles <b>turning left</b>.",
       "At a <b>T-intersection</b>, the road that ends gives way to all traffic on the continuing road. Going straight across paths: give way to the vehicle on your <b>right</b>.",
       "At a roundabout, give way to traffic from your <b>right</b>. Signal left as you pass the exit <b>before yours</b>. Always signal for at least <b>3 seconds</b>."],
      [("You are turning right at a crossroads with no signs. An oncoming car is turning left into the same road. Who goes first?",
        ["You are turning right", "The other car is turning left towards you", "Rule 2 applies"], "The oncoming car turning left goes first")],
      ["Thinking the first car to arrive goes first at an uncontrolled intersection.", "Signalling right when going straight through a roundabout.", "Turning without giving way to pedestrians."],
      [("What are the two main give way rules?", "Rule 1: if you are turning, give way to all vehicles that are not turning. Rule 2: if you are turning right, give way to vehicles coming towards you that are turning left."),
       ("When do I signal left at a roundabout?", "As you pass the exit before the one you want to take. If you are taking the first exit, signal left from the start.")],
      dict(qa=JUNC_QA, tf=JUNC_TF, topic="intersections and giving way"),
      [(14, uncontrolled), (24, uncontrolled2), (10, t_int), (18, t_int2), (40, signed), (12, roundabout), (14, round_clock), (8, round_scene), (6, signal_time), (12, leave), (16, Q.scene)]),
    U("speed-and-following-distance", 2, "Speed Limits, Stopping Distances and the 2-Second Rule", "Speed and Following Distance",
      "NZ Road Code theory test practice on speed limits, school buses, towing at 90 km/h, stopping distances and the 2-second and 4-second rules, with answers.",
      "Keep at least a 2-second gap", "Usual limits, school buses at 20 km/h, towing at 90 km/h, reaction and braking distance, and the 2-second and 4-second rules.",
      "Speed limits, stopping distances and safe following distances",
      ["The usual limits are <b>50 km/h</b> in towns and <b>100 km/h</b> on open roads. Towing a trailer: <b>90 km/h</b> maximum. Past a stopped school bus: <b>20 km/h</b>.",
       "Keep at least a <b>2-second gap</b> in good conditions and <b>4 seconds</b> in bad weather, on wet roads or when towing.",
       "Stopping distance = <b>reaction distance + braking distance</b>. Double the speed and braking distance becomes about <b>four times</b> as long."],
      [("You are towing a boat trailer on a state highway signed 100 km/h. How fast may you go?", ["Posted limit: 100 km/h", "Towing limit: 90 km/h", "The lower applies"], "90 km/h")],
      ["Keeping a 1-second gap in heavy traffic.", "Passing a stopped school bus at the normal speed.", "Towing a trailer at 100 km/h."],
      [("What is the 2-second rule?", "When the vehicle ahead passes a fixed point, you should not reach that point until at least two seconds later. In bad conditions use 4 seconds."),
       ("Do learner and restricted drivers have lower speed limits?", "No. In New Zealand they must obey the same speed limits as other car drivers, and always drive to the conditions.")],
      dict(qa=SPEED_QA, tf=SPEED_TF, topic="speed and following distance"),
      [(36, max_speed), (12, gap_calc), (12, react_calc), (10, double_speed), (6, time_saved), (14, gap_count), (12, Q.speed), (16, speed_sit), (16, stop_total)]),
    U("passing-lanes-and-sharing-the-road", 3, "Passing, Keeping Left, Merging and Sharing the Road", "Passing and Lanes",
      "NZ Road Code theory test practice on passing, slow vehicle bays, keeping left, merging and motorways, emergency vehicles, trucks and cyclists, with answers.",
      "Pass on the right, within the limit", "Passing rules, being passed, slow vehicle bays, keep left, zip merging, motorways, emergency vehicles, trucks and room for cyclists.",
      "Passing, lane use, merging and sharing the road with other vehicles",
      ["Pass on the <b>right</b>, only where you can see the road ahead is clear, and <b>never above the speed limit</b>. Never cross a solid yellow line on your side to pass.",
       "Keep left unless passing. If traffic builds up behind you, use a <b>slow vehicle bay</b>. Where two lanes merge, <b>take turns</b>.",
       "Give way to <b>emergency vehicles</b>. The Road Code advises leaving at least <b>1.5 m</b> when passing a cyclist."],
      [("You are passing a cyclist on an 80 km/h road. How much room should you leave?", ["The Road Code advises at least 1.5 m", "More at higher speeds"], "At least 1.5 metres")],
      ["Speeding up when someone passes you.", "Holding up a long queue instead of using a slow vehicle bay.", "Passing a cyclist with less than 1 metre to spare."],
      [("What should I do when an emergency vehicle comes up behind me?", "Move to the left and stop if needed, as soon as it is safe, so it can get past."),
       ("What is a zip merge?", "Where two lanes become one, drivers use both lanes up to the merge point and then take turns, one vehicle from each lane.")],
      dict(qa=PASS_QA, tf=PASS_TF, topic="passing and sharing the road"),
      [(20, cyclist_gap), (20, emergency), (26, keep_left), (26, overtake), (8, pass_left), (14, merge), (24, share)]),
    U("parking-and-stopping", 4, "Parking and Stopping Rules", "Parking and Stopping",
      "NZ Road Code theory test practice on parking rules: 6 metres from intersections, crossings and bus stops, 1 metre from driveways, fire hydrants, broken yellow lines, P60 signs and hill parking, with answers.",
      "6 m from corners and crossings, 1 m from driveways", "Distances from intersections, crossings, bus stops, driveways and hydrants, broken yellow lines, P signs, clearways, parallel and hill parking.",
      "Where and how you may stop and park",
      ["Do not park within <b>6 m</b> of an intersection, the approach side of a pedestrian crossing, or a bus stop marked only by a sign.",
       "Leave <b>1 m</b> from a driveway and <b>50 cm</b> from a fire hydrant. Broken yellow lines: <b>no stopping</b> at any time.",
       "<b>P60</b> = 60 minutes; <b>P15</b> = 15 minutes. On a two-way road, park on the <b>left</b>, facing the direction of traffic."],
      [("A sign shows P30. You park at 10:40 am. When must you leave?", ["P30 = 30 minutes", "10:40 + 30 minutes"], "11:10 am")],
      ["Parking right up to a pedestrian crossing.", "Parking across a neighbour's driveway.", "Parking facing against the traffic on a two-way road."],
      [("Can I stop on broken yellow lines to drop someone off?", "No. Broken yellow lines mean no stopping at any time."),
       ("What does P120 mean?", "You may park for up to 120 minutes (two hours) during the times shown on the sign.")],
      dict(qa=PARK_QA, tf=PARK_TF, topic="parking and stopping"),
      [(30, park_dist), (14, timed), (6, hill), (18, street), (24, sign_time)]),
]
