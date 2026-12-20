# -*- coding: utf-8 -*-
"""Irish Driver Theory Test practice, part 2: junctions, speed, overtaking and motorways, parking (drv.py ie rules-of-the-road)."""
import drv
from sci_common import item
from us_dmv import near, cap
import ie_drv_q as Q
from au_drv_d2 import gap_calc, react_calc, double_speed, time_saved, stop_total


def U(*a, **k):
    return drv.U("ie", *a, **k)


def hm(t):
    h, m = divmod(t, 60)
    return "%02d.%02d" % (h % 24, m)


DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


# ================================================================ junctions and roundabouts
JUNC_QA = [
    ("At a junction of roads of equal importance with no signs or markings, who has right of way?", "Traffic approaching from your right",
     ["Traffic approaching from your left", "Whoever arrives first", "The larger vehicle"],
     "Where neither road is a major road, yield to traffic coming from your right."),
    ("You are on a road that ends at a T-junction with no signs. Who must you yield to?", "All traffic and pedestrians on the road you are joining",
     ["Only traffic from your right", "Only traffic from your left", "Nobody, if you got there first"],
     "If your road ends at the junction, you must yield to traffic and pedestrians on the other road."),
    ("You are turning right at a junction. Who must you yield to?", "Oncoming traffic going straight ahead or turning left, and pedestrians crossing",
     ["Nobody, once you have signalled", "Only traffic behind you", "Only buses"],
     "When turning right, wait for a safe gap in oncoming traffic and yield to pedestrians crossing the road you are entering."),
    ("Two cars facing each other both want to turn right at a crossroads. How does the RSA suggest they turn?", "Offside to offside, passing behind each other",
     ["Nearside to nearside, passing in front of each other", "Both should wait for a Garda", "The car on the left goes first"],
     "Turning offside to offside (driver's side to driver's side) gives both drivers a better view of oncoming traffic, unless road markings show otherwise."),
    ("What must you do when moving off from a parked position?", "Yield to other traffic and pedestrians", ["Expect traffic to let you out", "Sound your horn and pull out", "Move off quickly to join the flow"],
     "When starting from a stationary position, a driver must yield to other traffic and pedestrians."),
    ("Which way does traffic go around a roundabout in Ireland?", "Clockwise, keeping the central island on your right", ["Anticlockwise", "Either way", "Straight across the middle"],
     "Ireland drives on the left, so you turn left onto a roundabout and go around clockwise."),
    ("Who has priority at a roundabout?", "Traffic already on the roundabout, coming from your right", ["Traffic entering from your left", "Whoever arrives first", "Trucks and buses"],
     "Treat a roundabout as a junction and yield to traffic coming from your right."),
    ("You will take the first exit at a roundabout (turning left). How should you approach?", "In the left lane, signalling left",
     ["In the right lane, signalling right", "In either lane with no signal", "In the left lane, signalling right"],
     "For the first exit, approach in the left lane, signal left, and keep left on the roundabout."),
    ("You are going straight ahead at a roundabout with two approach lanes and no markings. How should you approach?", "In the left lane, with no signal on the approach",
     ["In the right lane, signalling right", "In the left lane, signalling right", "In any lane, signalling left"],
     "Going straight: approach in the left lane unless markings show otherwise, do not signal on the approach, and signal left after you pass the exit before yours."),
    ("You will take an exit beyond 12 o'clock (turning right) at a roundabout. How should you approach?", "In the right lane, signalling right",
     ["In the left lane, signalling left", "In the left lane, with no signal", "In the right lane, with no signal"],
     "Turning right: approach in the right lane and signal right, then signal left after you pass the exit before yours."),
    ("When should you signal left to leave a roundabout?", "After you pass the exit before the one you want", ["As you enter the roundabout", "Only if traffic is behind you", "You never signal left on a roundabout"],
     "Signal left after passing the exit before yours so that others know you are leaving."),
    ("What does a broken white line across the road at a junction mean?", "Yield line: yield to traffic on the major road", ["Stop line: you must always stop", "You may not turn here", "It is a cycle lane"],
     "A yield line shows where to wait if you must yield. A continuous stop line means you must stop."),
    ("You want to turn left into a side road. A pedestrian has started to cross it. What must you do?", "Yield to the pedestrian", ["Sound your horn so they hurry", "Turn first, because you have right of way", "Drive around them"],
     "A driver must yield to a pedestrian who has started to cross at a junction."),
    ("Another vehicle has already started to turn across the junction in front of you. What should you do?", "Yield to it, because it has already started to turn",
     ["Drive on, because you are on the major road", "Sound your horn to make it stop", "Speed up to get past first"],
     "You must yield to a vehicle that has already started to turn or cross at a junction."),
    ("What should you check before turning left at a junction?", "Your mirror and the blind spot on your left for cyclists", ["Only the rear-view mirror", "Only your speedometer", "Nothing, if you have signalled"],
     "Cyclists may be coming up on your left. Check your left mirror and blind spot before turning."),
    ("What is a mini-roundabout?", "A small roundabout with a painted or slightly raised central circle, where you still yield to traffic from your right",
     ["A junction with no rules", "A parking area", "A traffic island for pedestrians only"],
     "Treat a mini-roundabout like a roundabout. Large vehicles may have to drive over the central marking."),
]
JUNC_TF = [
    "at a junction of roads of equal importance you must yield to traffic coming from your [right|left|behind|nowhere]",
    "if your road ends at a junction, you must yield to [traffic and pedestrians on the other road|only traffic from the right|nobody|only buses]",
    "when turning right, you must yield to [oncoming traffic|traffic behind you|parked vehicles|nobody]",
    "when two cars facing each other both turn right, the RSA suggests turning [offside to offside|nearside to nearside|one at a time, larger car first|only on green]",
    "when moving off from a parked position you must yield to [other traffic and pedestrians|nobody|only buses|only cyclists]",
    "traffic goes around an Irish roundabout [clockwise|anticlockwise|either way|straight across]",
    "at a roundabout you must yield to traffic coming from your [right|left|behind|front]",
    "to take the first exit at a roundabout you should approach in the [left lane, signalling left|right lane, signalling right|left lane, signalling right|middle of the road]",
    "to turn right at a roundabout you should approach in the [right lane, signalling right|left lane, signalling left|left lane with no signal|hard shoulder]",
    "you should signal left to leave a roundabout after you pass the [exit before yours|first exit|central island|yield line]",
    "a broken white line across the road at a junction is a [yield line|stop line|cycle lane|parking line]",
    "you must yield to a pedestrian who has [started to cross at a junction|not yet reached the kerb|crossed to the other side|got into a car]",
    "you must yield to a vehicle that has [already started to turn or cross at the junction|stopped at the kerb|parked in a bay|signalled for a long time]",
    "before turning left you should check for [cyclists on your left|the fuel gauge|radio stations|passengers' seatbelts only]",
]

POS = {"from your right": "R", "from your left": "L", "from the opposite direction": "O"}
MV = {"going straight": "S", "turning left": "LT", "turning right": "RT"}
WHYR = "At a junction of roads of equal importance, yield to traffic coming from your right."
WHYT = "When you turn right, you must yield to oncoming traffic going straight ahead or turning left."


def ie_who(p, m, o):
    """(I yield?, reason) at a crossroads of equal importance with no signs, or None if the paths do not conflict"""
    if p == "O":
        if m == "RT" and o in ("S", "LT"):
            return True, WHYT
        if m in ("S", "LT") and o == "RT":
            return False, WHYT.replace("you must", "the other driver must").replace("When you", "When the other driver")
        return None
    if p == "R":
        return True, WHYR
    return False, "The other vehicle is coming from your left, so you are on its right. " + WHYR.replace("yield to traffic coming from your right", "it must yield to you")


def uncontrolled(R, lv):
    me = R.choice(list(MV))
    pos = R.choice(list(POS))
    oth = R.choice(list(MV))
    r = ie_who(POS[pos], MV[me], MV[oth])
    if not r:
        return None
    a = "I yield to the other car" if r[0] else "The other car yields to me"
    w = [x for x in ["I yield to the other car", "The other car yields to me", "Whoever is going faster goes first", "We both stop and wave each other on"] if x != a]
    return item("You are at a crossroads of two roads of equal importance with no signs or road markings, %s. Another car is coming %s and is %s. Who must yield?" % (me, pos, oth),
                a, w, r[1])


def t_int(R, lv):
    on_top = R.random() < 0.5
    me = R.choice(["turn left", "turn right"]) if not on_top else R.choice(["go straight past the side road", "turn right into the side road"])
    oth = (R.choice(["coming from your right along the main road", "coming from your left along the main road",
                     "coming along the main road and turning into your road"]) if not on_top
           else R.choice(["waiting to come out of the side road", "about to turn out of the side road"]))
    if not on_top:
        a = "I yield to the other car"
        why = "At a T-junction, a driver on the road that ends must yield to all traffic and pedestrians on the road that continues."
    elif me == "turn right into the side road" and R.random() < 0.5:
        oth = R.choice(["coming towards you on the main road, going straight", "coming towards you and turning left into the same side road"])
        a = "I yield to the other car"
        why = WHYT
    else:
        a = "The other car yields to me"
        why = "You are on the road that continues; drivers coming out of the road that ends must yield to you."
    road = "the road that ends (the stem of the T)" if not on_top else "the road that continues (the top of the T)"
    w = [x for x in ["I yield to the other car", "The other car yields to me", "The car on the left always goes first", "Whoever arrives first goes first"] if x != a]
    return item("At a T-junction with no signs, you are on %s and want to %s. Another car is %s. Who must yield?" % (road, me, oth), a, w, why)


VEH = ["a car", "a van", "a jeep", "a motorcycle", "a delivery truck", "a taxi", "a tractor", "a camper van"]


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


SG = {"a STOP sign": "s", "a YIELD sign": "g"}


def signed(R, lv):
    """crossroads where only one road has a STOP or YIELD sign"""
    sg = R.choice(list(SG))
    mine = R.random() < 0.5
    pos = R.choice(["from your right", "from your left"])
    me, oth = R.choice(list(MV)), R.choice(list(MV))
    v = R.choice(VEH)
    if mine:
        a, why = "I yield to the other vehicle", "You face %s, so your road is the minor road. Yield to all traffic on the major road, whichever side it comes from." % sg
        q = "You are at a crossroads facing %s, %s. %s is coming %s on the other road, which has no sign, and is %s. Who must yield?" % (sg, me, cap(v), pos, oth)
    else:
        a, why = "The other vehicle yields to me", "The other driver faces %s, so they are on the minor road and must yield to you." % sg
        q = "You are at a crossroads on the road with no sign, %s. %s is coming %s and faces %s. It is %s. Who must yield?" % (me, cap(v), pos, sg, oth)
    w = [x for x in ["I yield to the other vehicle", "The other vehicle yields to me", "The bigger vehicle goes first", "Whoever arrives first goes first"] if x != a]
    return item(q, a, w, why + (" At a STOP sign the driver must also stop completely first." if "STOP" in sg else ""))


EXITS = {"the first exit (turning left)": "Approach in the left lane, signalling left",
         "straight ahead": "Approach in the left lane, with no signal on the approach",
         "an exit past 12 o'clock (turning right)": "Approach in the right lane, signalling right",
         "all the way around to go back the way you came": "Approach in the right lane, signalling right"}


def roundabout(R, lv):
    ex = R.choice(list(EXITS))
    a = EXITS[ex]
    if R.random() < 0.55:
        w = near(R, [v for v in EXITS.values() if v != a] + ["Approach in the left lane, signalling right", "Approach in the right lane, signalling left"], a)
        return item("You are approaching a roundabout with two approach lanes and no lane markings, and you will take %s. How should you approach?" % ex, a, w,
                    "Left: left lane, signal left. Straight: left lane, no signal on the approach. Right or full circle: right lane, signal right. "
                    "Then signal left after you pass the exit before yours.")
    a = "Signal left after you pass the exit before yours"
    w = ["Signal right until you have left", "Give no signal at all", "Turn on your hazard warning lights"]
    return item("You entered a roundabout to take %s. When should you signal left?" % ex, a, w,
                "Whatever your exit, signal left after you pass the exit before the one you will take, so others know you are leaving.")


ROUND_SIT = [("A car on the roundabout is coming from your right.", "Yield to the car coming from your right"),
             ("A car is waiting to enter from the road on your left.", "Enter if the way is clear; the car on your left must yield to you"),
             ("A cyclist is already riding around the roundabout from your right.", "Yield to the cyclist"),
             ("A pedestrian is crossing the road just before the roundabout.", "Stop and let the pedestrian cross"),
             ("The roundabout is empty.", "Enter when it is safe, signalling as needed"),
             ("A long truck on the roundabout is using both lanes to get around.", "Wait until the truck has passed")]


def round_scene(R, lv):
    s, a = R.choice(ROUND_SIT)
    w = near(R, [x[1] for x in ROUND_SIT if x[1] != a] + ["Speed up to get onto the roundabout first", "Sound your horn and enter"], a)
    return item("You are about to enter a roundabout. %s What should you do?" % s, a, w,
                "Yield to all traffic, including cyclists, coming from your right. Long vehicles may need more than one lane.")


CLOCK = {9: "turning left", 12: "going straight ahead", 3: "turning right", 6: "going all the way around (a U-turn)"}


def round_clock(R, lv):
    ex = R.choice([9, 12, 3, 6])
    form = R.randrange(3)
    if form == 0:
        a = cap(CLOCK[ex])
        w = [cap(x) for k, x in CLOCK.items() if k != ex]
        return item("You enter a four-way roundabout from the bottom (6 o'clock position) and leave at the %d o'clock exit. What are you doing?" % ex, a, w,
                    "Traffic goes clockwise. From 6 o'clock: 9 o'clock is the first exit (left), 12 is straight ahead, 3 is a right turn and 6 is a U-turn.")
    sig = {9: "Signal left", 12: "Give no signal", 3: "Signal right", 6: "Signal right"}[ex]
    if form == 1:
        w = [x for x in ["Signal left", "Give no signal", "Signal right", "Use your hazard warning lights"] if x != sig]
        return item("You enter a four-way roundabout from the 6 o'clock position and will leave at the %d o'clock exit. How should you signal as you approach?" % ex, sig, w,
                    "Left: signal left. Straight: no signal on the approach. Right or U-turn: signal right. Then signal left after you pass the exit before yours.")
    lane = {9: "The left lane", 12: "The left lane", 3: "The right lane", 6: "The right lane"}[ex]
    w = [x for x in ["The left lane", "The right lane", "Either lane, whichever is shorter", "The lane with the least traffic"] if x != lane][:3]
    return item("A roundabout has two approach lanes and no lane markings. You enter at 6 o'clock and will leave at the %d o'clock exit. Which approach lane should you use?" % ex,
                lane, w, "Without markings: turn left or go straight from the left lane, and turn right or go all the way around from the right lane.")


LEAVE = [("You are driving out of a shopping centre car park onto the road.", "Yield to pedestrians on the footpath and to all traffic on the road"),
         ("You are reversing out of your driveway.", "Yield to pedestrians on the footpath and to all traffic on the road"),
         ("You are pulling out from a parking space at the kerb.", "Check your mirrors and blind spot, signal, and yield to all traffic"),
         ("You are coming out of a farm entrance onto a regional road.", "Yield to pedestrians and to all traffic on the road"),
         ("You are turning left into a side road and a pedestrian has started to cross it.", "Yield to the pedestrian"),
         ("You are turning into a filling station across the footpath.", "Yield to pedestrians on the footpath")]


def leave(R, lv):
    s, a = R.choice(LEAVE)
    who = R.choice(["A man with a buggy is walking along the footpath.", "A cyclist is riding along the road towards you.", "The road looks clear.",
                    "A car is coming along the road from your right.", "Two children are walking past on the footpath."])
    w = near(R, [x[1] for x in LEAVE if x[1] != a] + ["Go first, because you were there first", "Sound your horn and go"], a)
    return item("%s %s What is the rule?" % (s, who), a, w,
                "When you move off or come out of a driveway, car park or entrance, you must yield to pedestrians and to traffic already on the road.")


def turn_right_pair(R, lv):
    other = R.choice(["is also waiting to turn right", "is going straight ahead", "is turning left into the same road as you", "has stopped to let a pedestrian cross"])
    form = R.random()
    if "also waiting" in other:
        a = "Turn offside to offside, passing behind the other car, unless markings show otherwise"
    elif "straight" in other or "turning left" in other:
        a = "Yield to the oncoming car, then turn"
    else:
        a = "Wait; turn only when the pedestrian has crossed and the way is clear"
    w = near(R, [x for x in ["Turn offside to offside, passing behind the other car, unless markings show otherwise", "Yield to the oncoming car, then turn",
                             "Wait; turn only when the pedestrian has crossed and the way is clear", "Turn first, because you signalled first",
                             "Turn nearside to nearside, cutting in front of the other car"] if x != a], a)
    return item("You are waiting to turn right at a crossroads. A car coming towards you %s. What should you do?" % other, a, w,
                "When you turn right, oncoming traffic going straight or turning left has priority, and you must yield to pedestrians. "
                "If both of you are turning right, the RSA advises turning offside to offside.")


# ================================================================ speed and following distance
SPEED_QA = [
    ("How far behind the vehicle in front should you stay in good conditions?", "At least 2 seconds", ["At least 1 second", "At least 10 seconds", "About one car length"],
     "Use the two-second rule: when the vehicle ahead passes a fixed point, you should not reach that point until at least two seconds later."),
    ("How should you change the two-second rule on a wet road?", "At least double it, to four seconds or more", ["Halve it", "Keep it the same", "Add half a second"],
     "On wet roads you need much more distance to stop, so leave at least four seconds."),
    ("What is the maximum speed for a car towing a trailer or caravan?", "80 km/h", ["100 km/h", "120 km/h", "60 km/h"],
     "A car towing a trailer must not exceed 80 km/h, even on roads with a higher limit."),
    ("What happens to your stopping distance if you double your speed?", "It increases a lot more than double, because braking distance increases about four times",
     ["It stays the same", "It exactly doubles", "It halves"],
     "Reaction distance doubles, but braking distance increases about four times when speed doubles."),
    ("What is reaction distance?", "The distance you travel between seeing a hazard and starting to brake",
     ["The distance needed to stop once you brake", "The distance to the car in front", "The length of a skid mark"],
     "Total stopping distance = reaction distance + braking distance."),
    ("Is the speed limit a safe speed in all conditions?", "No; it is the maximum in good conditions, and you must drive slower when conditions are poor",
     ["Yes, you must always drive at the limit", "Yes, unless a Garda is present", "No; you may go 10 km/h over in good weather"],
     "The speed limit is a maximum, not a target. Adjust your speed for weather, traffic, road surface and visibility."),
    ("What is the default speed limit on a motorway?", "120 km/h", ["100 km/h", "80 km/h", "130 km/h"], "Unless a lower limit is signed, it is 120 km/h on motorways."),
    ("What is the default speed limit on a national primary road?", "100 km/h", ["120 km/h", "80 km/h", "60 km/h"], "National primary roads have a default limit of 100 km/h unless signs show otherwise."),
    ("What is the default speed limit on a regional road?", "80 km/h", ["100 km/h", "60 km/h", "50 km/h"], "Regional roads have a default limit of 80 km/h."),
    ("What is the default speed limit on a rural local road?", "60 km/h", ["80 km/h", "50 km/h", "100 km/h"], "Since 7 February 2025 the default limit on rural local roads is 60 km/h."),
    ("Do learner and novice drivers in Ireland have lower speed limits than other car drivers?", "No; they must obey the same speed limits, but learners may not use motorways",
     ["Yes, they may not drive faster than 80 km/h", "Yes, they may not drive faster than 100 km/h", "Yes, they may not drive on roads signed over 50 km/h"],
     "There is no special speed limit for learner or novice car drivers, but learner permit holders must not drive on motorways."),
    ("Why is speeding a major cause of crashes?", "You have less time to react, need further to stop and hit harder if you crash",
     ["It makes your tyres hotter", "It uses more fuel", "Speed cameras distract drivers"],
     "Higher speed means more reaction distance, more braking distance and much more crash energy."),
    ("A driver behind you is following too closely. What should you do?", "Increase your gap to the vehicle in front, and let them pass when it is safe",
     ["Brake suddenly to warn them", "Speed up to get away from them", "Wave them past on a bend"],
     "A bigger gap in front gives you both more time to stop. When it is safe, let them pass."),
    ("Your speedometer shows 105 km/h on a 100 km/h road. Are you speeding?", "Yes; any speed over the limit is speeding",
     ["No; you are allowed 10 km/h over", "No, if the road is straight", "Only if a Garda sees you"],
     "The speed limit is a maximum. Even a few km/h over is speeding and can bring penalty points and a fine."),
    ("On a narrow road, what speed rule should you follow?", "Drive at a speed that lets you stop within the distance you can see to be clear",
     ["Drive at the speed limit", "Drive as fast as the car in front", "Drive in the middle of the road so you can see further"],
     "On narrow and bendy roads, be able to stop well within the distance you can see to be clear on your own side of the road."),
    ("How can you check your following distance in fog or heavy rain?", "Use a fixed point and leave a gap of at least four seconds",
     ["Follow the rear lights of the car in front closely", "Stay one car length back", "Use full beam to see further"],
     "In poor visibility, do not follow another car's lights closely. Leave a much bigger gap."),
]
SPEED_TF = [
    "in good conditions you should keep at least a [2-second|1-second|half-second|10-second] gap to the vehicle in front",
    "on a wet road you should increase your following gap to at least [4 seconds|2 seconds|1 second|half a second]",
    "a car towing a trailer must not go faster than [80 km/h|100 km/h|120 km/h|60 km/h]",
    "if you double your speed, your braking distance becomes about [four times as long|twice as long|the same|half as long]",
    "total stopping distance is reaction distance plus [braking distance|following distance|parking distance|lane width]",
    "the speed limit is the [maximum speed in good conditions|speed you must always drive|minimum speed|advised speed for trucks]",
    "learner and novice car drivers must obey [the same speed limits as other drivers|an 80 km/h maximum|a 100 km/h maximum|a 50 km/h maximum]",
    "the default speed limit on a national primary road is [100 km/h|120 km/h|80 km/h|60 km/h]",
    "the default speed limit on a regional road is [80 km/h|100 km/h|60 km/h|50 km/h]",
    "the default speed limit on a motorway is [120 km/h|100 km/h|130 km/h|80 km/h]",
    "a higher speed means you [need further to stop|stop in a shorter distance|react faster|have more time to react]",
    "reaction distance is the distance travelled [before you start to brake|while braking|after stopping|while reversing]",
    "if a driver is tailgating you, you should [increase the gap to the vehicle in front|brake suddenly|speed up|wave them past on a bend]",
    "on a narrow road you should be able to stop within the distance you can [see to be clear|hear traffic|guess|see the next town]",
]


def gap_count(R, lv):
    sec = R.choice([1, 2, 3, 4, 5])
    cond = R.choice([("on a dry, sunny day", 2), ("in heavy rain", 4), ("towing a trailer on a dry road", 4), ("on a dry national road", 2),
                     ("on a wet, slippery road", 4), ("on a dry motorway in light traffic", 2), ("in fog", 4), ("on a dry regional road in daylight", 2)])
    ok = sec >= cond[1]
    a = "Yes, the gap is big enough" if ok else "No, drop back to a bigger gap"
    w = [x for x in ["Yes, the gap is big enough", "No, drop back to a bigger gap", "Yes, but only if you cover the brake pedal", "No, you should overtake at once"] if x != a]
    obj = R.choice(["a lamp post", "a road sign", "a gateway", "a bridge"])
    return item("You are driving %s. The car in front passes %s and you reach it %d second%s later. Is your following distance safe?" % (cond[0], obj, sec, "" if sec == 1 else "s"),
                a, w, "Use the two-second rule in good conditions and at least four seconds in bad weather, on wet roads or when towing. Here you need at least %d seconds." % cond[1])


ROADS2 = [("a motorway with no lower limit signed", 120), ("a national primary road with no lower limit signed", 100), ("a regional road with no lower limit signed", 80),
          ("a rural local road with the rural speed limit sign", 60), ("a road signed 50 km/h", 50), ("a road signed 30 km/h", 30), ("a road signed 100 km/h", 100),
          ("a road signed 80 km/h", 80), ("a road signed 60 km/h", 60), ("a road signed 120 km/h", 120)]
DRV = [("a novice driver", 999), ("a full licence holder", 999), ("a learner driver with an accompanying driver", 999),
       ("a full licence holder towing a caravan", 80), ("a novice driver towing a small trailer", 80)]


def max_speed(R, lv):
    who, cap_ = R.choice(DRV)
    road, lim = R.choice(ROADS2)
    if "learner" in who and "motorway" in road:
        return item("You are %s and want to drive on %s. What is the rule?" % (who, road), "Learner permit holders must not drive on motorways",
                    ["You may drive at up to 120 km/h", "You may drive at up to 80 km/h", "You may drive on it if you display L-plates"],
                    "Learner permit holders are not allowed on motorways, even with an accompanying driver.")
    a = min(cap_, lim)
    w = near(R, ["%d km/h" % x for x in sorted({lim, 120, 100, 80, 60, 50, 30}) if x != a], "%d km/h" % a)
    why = "The limit there is %d km/h." % lim
    if cap_ < 999:
        why += " A car towing a trailer must not exceed 80 km/h, so the lower figure applies: %d km/h." % a
    else:
        why += " Learner and novice drivers have no special speed limit in Ireland."
    return item("You are %s, driving on %s. What is the highest speed you may drive?" % (who, road), "%d km/h" % a, w, why)


SPEED_SIT = [("heavy rain is falling and you can see only 100 metres ahead", "slow"), ("it is a clear, dry day on a straight road", "limit"),
             ("there is black ice on a shaded bend", "slow"), ("deer warning signs are shown and it is dusk", "slow"),
             ("the road is covered in loose chippings", "slow"), ("thick fog is lying in a valley", "slow"),
             ("you are behind a line of traffic moving at the limit on a clear day", "limit"), ("you are towing a caravan on a dry national road", "80"),
             ("strong crosswinds are blowing on an exposed bridge", "slow"), ("the sun is low and shining straight into your eyes", "slow"),
             ("you are driving at night on an unlit, winding road", "slow"), ("snow is starting to settle on the road", "slow"),
             ("traffic is light and the road is dry and straight in daylight", "limit"), ("cattle are being moved along the road ahead", "slow"),
             ("you are towing a horsebox on a dry, straight road", "80"), ("children are walking home from school along a road with no footpath", "slow")]


def speed_sit(R, lv):
    s, k = R.choice(SPEED_SIT)
    v = R.choice([60, 80, 100]) if k != "80" else R.choice([100, 120])
    ans = {"slow": "Slow down well below %d km/h, to a speed that suits the conditions" % v,
           "limit": "You may drive at up to %d km/h if it is safe" % v,
           "80": "Drive at no more than 80 km/h"}
    a = ans[k]
    w = near(R, [x for x in ans.values() if x != a] + ["Speed up to %d km/h to get past quickly" % (v + 10), "Stop in your lane until conditions are perfect"], a)
    return item("The speed limit is %d km/h and %s. What should you do?" % (v, s), a, w,
                "The speed limit is the maximum in good conditions. Slow down for poor conditions, and keep to 80 km/h or less when towing.")


# ================================================================ overtaking, motorways and sharing the road
PASS_QA = [
    ("On which side should you normally overtake?", "On the right", ["On the left", "On either side", "On the hard shoulder"],
     "Overtake on the right. You may pass on the left only in some cases, such as when the vehicle ahead is turning right."),
    ("When may you overtake on the left?", "When the vehicle in front has signalled and moved out to turn right, or when traffic is moving in lanes and the right lane is slower",
     ["Whenever the hard shoulder is empty", "Never", "Only on regional roads"],
     "You may pass on the left of a vehicle turning right, or when traffic in lanes is moving slowly. Never use the hard shoulder or a bus lane to pass."),
    ("Another vehicle is overtaking you. What should you do?", "Keep left and do not speed up", ["Speed up so it cannot pass", "Move to the right", "Brake hard"],
     "Make it easy for the other driver: keep left and keep a steady speed, or slow down a little."),
    ("May you exceed the speed limit to overtake?", "No, never", ["Yes, by up to 10 km/h", "Yes, if the road is clear", "Yes, on national roads"],
     "The speed limit applies while you overtake. If you cannot overtake within the limit, do not overtake."),
    ("Where must you not overtake?", "Near a bend, the crest of a hill, a junction, a pedestrian crossing or where a continuous white line is on your side",
     ["On a straight road with a clear view", "In a climbing lane", "On a dual carriageway with a clear lane"],
     "Overtake only when you can see that the road ahead is clear for the whole manoeuvre."),
    ("Which lane should you use on a motorway?", "The left lane, unless you are overtaking", ["The right lane, because it is faster", "Any lane you like", "The middle lane always"],
     "Keep left on motorways and dual carriageways. Use the lanes to the right only to overtake, then move back left."),
    ("Who must not use a motorway?", "Learner permit holders, pedestrians, cyclists and some slow vehicles", ["Novice drivers", "Drivers of cars over ten years old", "Drivers with passengers"],
     "Learners, pedestrians, cyclists, horse riders and vehicles that cannot keep up a safe speed are not allowed on motorways."),
    ("You are joining a motorway from a slip road. What should you do?", "Build up your speed and merge into a safe gap, yielding to traffic already on the motorway",
     ["Stop at the end of the slip road and wait for an empty motorway", "Expect motorway traffic to let you in", "Drive along the hard shoulder until a gap appears"],
     "Use the slip road to match the speed of motorway traffic, then merge smoothly. Traffic on the motorway has priority."),
    ("What is the hard shoulder on a motorway for?", "Emergencies only, such as a breakdown", ["Overtaking slow traffic", "A rest stop", "Driving in heavy traffic"],
     "Never drive or stop on the motorway hard shoulder except in an emergency."),
    ("Your car breaks down on a motorway. What should you do?", "Move onto the hard shoulder, switch on hazard lights, get out on the left and wait behind the barrier",
     ["Stay in the car with your seatbelt on", "Try to repair it in the traffic lane", "Walk along the motorway to find help"],
     "Get as far left as possible, leave the car by the left-hand doors and wait well away from traffic. Call for help."),
    ("Which of these must you never do on a motorway?", "Reverse, make a U-turn or cross the central reservation", ["Use the left lane", "Overtake on the right", "Use the slip road to leave"],
     "Reversing, U-turns and crossing the central reservation are all forbidden on motorways."),
    ("An ambulance with flashing blue lights and a siren is behind you. What should you do?", "Pull in to the left and stop if needed, when it is safe, to let it pass",
     ["Stop where you are, in the lane", "Speed up to stay ahead of it", "Ignore it if your light is green"],
     "You must let emergency vehicles pass. Pull in to the left safely, without mounting kerbs at speed or going through red lights."),
    ("How much room does the RSA advise you to give a cyclist when you overtake on a road with a speed limit of 50 km/h or less?", "At least 1 metre",
     ["At least 30 centimetres", "At least 50 centimetres", "No room is needed"],
     "Give at least 1 metre on roads up to 50 km/h and at least 1.5 metres on roads over 50 km/h."),
    ("How much room does the RSA advise you to give a cyclist when you overtake on a road with a limit over 50 km/h?", "At least 1.5 metres",
     ["At least 1 metre", "At least 50 centimetres", "At least 3 metres"], "Give at least 1.5 metres on roads with a limit above 50 km/h."),
    ("Why should you stay well back from a truck?", "So the truck driver can see you in their mirrors and you can see the road ahead",
     ["So you can use the truck's slipstream", "Trucks never brake", "To be ready to overtake on a bend"],
     "If you cannot see the truck's mirrors, the driver cannot see you."),
    ("On some national roads, when may you move briefly onto the hard shoulder?", "To let faster traffic overtake, if it is safe and no one is using the hard shoulder",
     ["To overtake a slow vehicle on the left", "To drive at a lower speed for a long distance", "Never, under any circumstances"],
     "On some national roads you may pull in briefly to let faster traffic pass, if it is safe. Watch for cyclists and pedestrians. Never do this on a motorway."),
    ("What should you do before changing lanes?", "Check mirrors and blind spots, then signal in good time", ["Signal and move at the same time", "Just check the rear-view mirror", "Sound your horn"],
     "Mirror, signal, check your blind spot, then move when there is a safe gap."),
]
PASS_TF = [
    "you should normally overtake on the [right|left|hard shoulder|footpath]",
    "a driver being overtaken should [keep left and not speed up|speed up|move to the right|brake hard]",
    "you may not exceed the speed limit [even while overtaking|except when overtaking|on national roads|at night]",
    "on a motorway you should drive in the [left lane unless overtaking|right lane|middle lane always|hard shoulder]",
    "learner permit holders must not drive on [motorways|regional roads|national roads|roads in towns]",
    "when joining a motorway you must yield to [traffic already on the motorway|nobody|vehicles behind you on the slip road|parked cars]",
    "the motorway hard shoulder is for [emergencies only|overtaking|resting|slow driving]",
    "on a motorway you must never [reverse or make a U-turn|use the left lane|leave by a slip road|overtake on the right]",
    "if you break down on a motorway you should leave the car by the [left-hand doors|right-hand doors|boot|sunroof]",
    "the RSA advises leaving at least [1 metre|30 centimetres|10 centimetres|3 metres] when overtaking a cyclist on a road with a limit of 50 km/h or less",
    "the RSA advises leaving at least [1.5 metres|50 centimetres|1 metre|30 centimetres] when overtaking a cyclist on a road with a limit over 50 km/h",
    "if you cannot see a truck's mirrors, the truck driver [cannot see you|can see you clearly|will stop|will move left]",
    "you may overtake on the left of a vehicle that is [turning right and signalling|going straight on a two-lane road|turning left|parked on the right]",
    "you must let emergency vehicles pass by [pulling in to the left when it is safe|stopping in the lane|speeding up|driving through a red light]",
]

OVT = [("on a straight road with a broken white centre line and a clear view far ahead", True), ("on a bend where you cannot see oncoming traffic", False),
       ("just before the crest of a hill", False), ("where there is a continuous white line on your side", False), ("at a junction", False),
       ("in a climbing lane", True), ("approaching a level crossing", False), ("near a pedestrian crossing where a car has stopped", False),
       ("on a dual carriageway where the right lane is clear", True), ("where you would have to exceed the speed limit to get past", False),
       ("in fog, where you can see only 50 metres ahead", False), ("where the road narrows", False),
       ("at the start of a long straight with a broken white line on your side and no oncoming traffic", True), ("where there are double continuous white lines", False),
       ("when an oncoming car is close and you are not sure you have time", False), ("on a motorway, using the lane to your right when it is clear", True),
       ("just before a narrow bridge", False), ("where the other vehicle is already doing the speed limit", False),
       ("where hatched markings with a continuous border are in the middle of the road", False)]
WHAT = ["a slow car", "a tractor", "a truck", "a car towing a caravan", "a camper van", "a cattle truck"]
WHEN = ["", " It is a fine afternoon.", " It is early morning.", " It is getting dark.", " The road is dry."]


def overtake(R, lv):
    where, ok = R.choice(OVT)
    wh = R.choice(WHAT)
    a = "Yes, if it is safe and within the speed limit" if ok else "No, wait until it is safe and legal"
    w = [x for x in ["Yes, if it is safe and within the speed limit", "No, wait until it is safe and legal", "Yes, if you sound your horn first",
                     "Yes, if you switch on your hazard lights"] if x != a]
    return item("You are behind %s %s.%s May you overtake?" % (wh, where, R.choice(WHEN)), a, w,
                "Overtake only where you can see the road ahead is clear, where the lines allow it, and without exceeding the speed limit. Never overtake near bends, crests, junctions, level crossings or pedestrian crossings.")


LEFT = [("The car in front is signalling right and waiting to turn right.", True, "You may overtake on the left of a vehicle turning right, if it is safe."),
        ("The car in front is going straight on a road with one lane each way.", False, "On a road with one lane each way you overtake on the right, not on the left."),
        ("You are in the left lane of a dual carriageway in slow, queuing traffic, and the right lane is moving more slowly.", True,
         "When traffic is moving in queues in lanes, you may move faster in the left lane than in the right."),
        ("The car in front is going straight and you could pass it on the hard shoulder.", False, "You must not use the hard shoulder to overtake."),
        ("The car in front is going straight and you could pass it in the bus lane during its hours.", False, "You must not use a bus lane during its hours to overtake."),
        ("A truck in front is turning left using part of the right lane.", False, "Do not pass a long vehicle on the side it is turning towards.")]


def pass_left(R, lv):
    s, ok, why = R.choice(LEFT)
    a = "Yes, if it is safe" if ok else "No"
    w = [x for x in ["Yes, if it is safe", "No", "Only if you sound your horn", "Only below 40 km/h"] if x != a]
    return item("%s%s May you pass it on the left?" % (s, R.choice(WHEN)), a, w, why)


MERGE = [("Your lane ends and lane lines are marked. A car is in the lane you are moving into, slightly behind you.", "Yield to the car in that lane"),
         ("Two lanes merge into one and traffic is heavy.", "Take turns with the other lane, one vehicle at a time"),
         ("You want to move from the left lane to the right lane. A car is already in the right lane beside you.", "Yield to the car in the right lane"),
         ("You are joining a motorway from a slip road.", "Yield to traffic already on the motorway"),
         ("Your lane is closed ahead for roadworks and traffic is heavy.", "Use your lane up to the merge point, then merge in turn"),
         ("A climbing lane is ending and you have not finished overtaking the truck.", "Drop back and merge behind the truck"),
         ("A car in the lane beside you signals that it wants to move into your lane.", "Ease off and let it in if it is safe"),
         ("You are on the motorway and a car is joining from the slip road beside you.", "Keep a steady speed or move right if it is safe, to help it merge")]


def merge(R, lv):
    s, a = R.choice(MERGE)
    w = near(R, [x[1] for x in MERGE if x[1] != a] + ["Speed up and push in", "Stop until the other lane is completely empty"], a)
    return item("%s%s What should you do?" % (s, R.choice(WHEN)), a, w,
                "When you change lanes, yield to vehicles already in the lane. Where two lanes become one, merge in turn.")


SPACE = [0.5, 0.8, 1.0, 1.2, 1.5, 2.0]


def cyclist_gap(R, lv):
    v = R.choice([30, 50, 60, 80, 100])
    g = R.choice(SPACE)
    need = 1.0 if v <= 50 else 1.5
    ok = g >= need
    gs = ("%.1f" % g).rstrip("0").rstrip(".")
    ns = "1 metre" if need == 1.0 else "1.5 metres"
    a = "Yes, that meets the RSA advice" if ok else "No, the RSA advises at least %s here" % ns
    w = [x for x in ["Yes, that meets the RSA advice", "No, the RSA advises at least %s here" % ns, "No, you must never overtake a cyclist",
                     "Yes, cyclists must keep out of your way"] if x != a]
    return item("You are overtaking a cyclist on a road with a %d km/h speed limit. You will leave a gap of %s metre%s. Is that enough?" % (v, gs, "" if g == 1 else "s"), a, w,
                "The RSA advises at least 1 metre when overtaking a cyclist on roads with a limit up to 50 km/h, and at least 1.5 metres above 50 km/h. If you cannot, wait.")


EMERG = [("An ambulance with flashing blue lights and a siren is coming up behind you.", "move"),
         ("A fire engine with blue lights and siren is approaching a junction where your light is green.", "wait"),
         ("A Garda car is stopped on the hard shoulder with its blue lights flashing.", "slow"),
         ("A recovery truck is working at a crash at the side of the road with amber lights flashing.", "slow"),
         ("A Garda car is parked at the side of the road with no lights on.", "normal")]


def emergency(R, lv):
    s, k = R.choice(EMERG)
    v = R.choice([50, 60, 80, 100, 120])
    ans = {"move": "Pull in to the left and stop if needed to let it pass", "wait": "Stay where you are until it has gone through, even on green",
           "slow": "Slow down and give it plenty of room as you pass", "normal": "Drive at a safe speed within the %d km/h limit, ready to slow down" % v}
    a = ans[k]
    w = near(R, [x for x in ans.values() if x != a] + ["Speed up to get past quickly", "Follow closely behind it"], a)
    why = {"move": "Let emergency vehicles pass. Pull in to the left when it is safe, without breaking other rules such as going through a red light.",
           "wait": "Do not move into the path of an emergency vehicle using blue lights or a siren, even if your light is green.",
           "slow": "People are working close to traffic. Slow right down and move over if you can.",
           "normal": "No lights are on, but stay alert in case someone steps out."}[k]
    road = R.choice(["a national road", "a residential street", "a motorway", "a regional road", "a busy town road"])
    if road == "a motorway" and v < 80:
        return None
    return item("You are driving on %s with a %d km/h limit. %s What should you do?" % (road, v, s), a, w, why)


KEEP = [(120, 2), (120, 3), (100, 2), (80, 2), (100, 3)]


def keep_left(R, lv):
    v, n_ = R.choice(KEEP)
    kind = "a motorway" if v == 120 else "a dual carriageway"
    doing, ex = R.choice([("cruising, with the left lane clear", False), ("overtaking a slower car", True), ("about to turn right at the next junction", True),
                          ("cruising at the limit, with the left lane clear", False), ("overtaking a line of trucks", True)])
    if kind == "a motorway" and "turn right" in doing:
        return None
    a = "Yes" if ex else "No, move back to the left lane when it is safe"
    w = [x for x in ["Yes", "No, move back to the left lane when it is safe", "Only if you drive faster than the left lane", "Only at night"] if x != a]
    return item("You are on %s with %d lanes in your direction and a %d km/h limit. You are in the right lane, %s. May you stay in the right lane?" % (kind, n_, v, doing), a, w,
                "Keep left. Use the lanes to the right only to overtake or to turn right, then move back to the left when it is safe.")


SHARE = [("A cyclist is riding in the middle of your lane on a narrow street.", "Stay behind until it is safe to overtake with enough room"),
         ("You want to open your door after parking next to a cycle lane.", "Check your mirror and over your shoulder for cyclists first"),
         ("You are about to turn left across a cycle lane and a cyclist is coming up on your left.", "Yield to the cyclist, then turn"),
         ("A horse and rider are on the side of a country road ahead.", "Slow down, give plenty of room and do not sound your horn"),
         ("A truck ahead is turning left from the right-hand lane.", "Stay behind it until it has finished turning"),
         ("You are following a truck and cannot see its side mirrors.", "Drop back so the truck driver can see you"),
         ("A tractor with a wide trailer is coming towards you on a narrow road.", "Slow down and keep as far left as is safe, stopping if needed"),
         ("A pedestrian with a white cane is waiting to cross at the corner where you are turning.", "Stop and yield to the pedestrian"),
         ("A child chases a ball onto the road between parked cars.", "Brake and stop; children may not see you"),
         ("An elderly pedestrian is still crossing when your light turns green.", "Wait until they have finished crossing"),
         ("A person on an e-scooter is riding on the road ahead of you.", "Slow down and give them plenty of room as you overtake"),
         ("A tractor is moving slowly on a rural road with a queue behind it.", "Stay patient and overtake only when it is safe and legal"),
         ("A bus ahead has stopped at a bus stop and people are getting off.", "Pass slowly, watching for people stepping out in front of the bus"),
         ("A motorcyclist ahead is wobbling on a patch of loose chippings.", "Drop back and give the rider plenty of room"),
         ("A group of walkers is on the edge of a country road with no footpath.", "Slow down and move out to give them room when it is safe"),
         ("A cyclist ahead signals that they are moving out to turn right.", "Slow down and let the cyclist move across"),
         ("A truck is reversing into a yard and its warning beeper is sounding.", "Stop and wait until the truck has finished"),
         ("A person in a mobility scooter is crossing the road slowly.", "Stop and wait until they have crossed"),
         ("A Luas tram is approaching the junction you want to cross.", "Yield to the tram and do not stop on the tracks")]


def share(R, lv):
    s, a = R.choice(SHARE)
    w = near(R, [x[1] for x in SHARE if x[1] != a] + ["Sound your horn and drive past", "Speed up to get past quickly"], a)
    when = R.choice(["", " It is raining.", " It is early morning.", " It is late afternoon."])
    return item("%s%s What should you do?" % (s, when), a, w,
                "Share the road: give cyclists, motorcyclists, horse riders and pedestrians room and time, and give large vehicles the space they need to turn and stop.")


# ================================================================ parking and stopping
PARK_QA = [
    ("How close may you park to a road junction, unless parking spaces are marked?", "No closer than 5 metres", ["No closer than 1 metre", "No closer than 15 metres", "No closer than 50 metres"],
     "You must not park within 5 metres of a junction, so drivers can see around the corner."),
    ("Where must you not park near a pedestrian crossing?", "Within 15 metres before it or 5 metres after it", ["Within 1 metre of it", "Within 50 metres of it", "Only on the crossing itself"],
     "Keep the area around crossings clear so drivers can see people about to cross. Never park on the zig-zag lines."),
    ("Where must you not park near traffic lights?", "Within 15 metres before them or 5 metres after them", ["Within 1 metre of them", "Within 100 metres of them", "Only under them"],
     "The same distances apply as at pedestrian crossings: 15 metres before and 5 metres after."),
    ("What do double yellow lines along the kerb mean?", "No parking at any time", ["Parking for 5 minutes", "Parking for taxis only", "A cycle lane"],
     "Do not park on double yellow lines at any time."),
    ("What does a single yellow line along the kerb mean?", "No parking during the times shown on a nearby plate", ["No parking at any time", "Parking for buses only", "A loading bay"],
     "Check the plate for the times when the restriction applies."),
    ("At night, which way should your car face when parked on a two-way road?", "The same way as traffic on that side of the road (parked on the left)", ["Either way", "Against the traffic", "Across the road"],
     "Park on the left, facing the direction of travel, so your rear reflectors face oncoming traffic."),
    ("May you park on a footpath or cycle track?", "No", ["Yes, for up to 10 minutes", "Yes, at night", "Yes, if half the car is on the road"],
     "Parking on a footpath, cycle track or grass margin is not allowed; it forces pedestrians and cyclists onto the road."),
    ("May you park in a bus stop or taxi rank?", "No", ["Yes, for up to 2 minutes", "Yes, if no bus is in sight", "Yes, at night"],
     "Bus stops and taxi ranks must be kept clear for buses and taxis."),
    ("Who may park in a disabled parking bay?", "Only vehicles displaying a valid disabled parking permit", ["Anyone for up to 5 minutes", "Anyone with a passenger", "Only taxis"],
     "Disabled parking bays are only for vehicles with a valid permit."),
    ("Why should you not double park beside another parked car?", "It blocks the road and puts other road users at risk", ["It is allowed for up to 5 minutes", "It is allowed if you stay in the car", "It is allowed at night"],
     "Find a proper parking place instead."),
    ("You park on a steep downhill road with a kerb. What should you do with the front wheels?", "Turn them towards the kerb", ["Turn them away from the kerb", "Keep them straight", "It does not matter"],
     "If the car rolls, it will roll into the kerb, not into traffic. Also apply the handbrake and leave it in gear."),
    ("Where must you not stop or park on a motorway?", "Anywhere, including the hard shoulder, except in an emergency", ["Only in the left lane", "Only on bridges", "Only at night"],
     "You must not stop on a motorway except in an emergency or when told to by a Garda or signs."),
    ("Before opening your car door at the kerb, what should you check?", "That no cyclist, pedestrian or vehicle is coming", ["Only the fuel gauge", "Only the radio", "Nothing"],
     "Look in your mirror and over your shoulder before opening a door, to avoid hitting a cyclist."),
    ("Where must you not park, to keep an entrance clear?", "In front of an entrance to a property, such as a driveway", ["In a marked parking bay", "Beside a park", "Opposite a shop"],
     "Do not block entrances. Vehicles must be able to get in and out."),
    ("What does a clearway sign mean?", "No stopping or parking during the times shown", ["Free parking", "Parking for 2 hours", "A rest area"],
     "Keep clearways completely clear during their hours, except when stopped in traffic."),
]
PARK_TF = [
    "you must not park within [5 metres|1 metre|15 metres|50 metres] of a road junction, unless parking spaces are marked",
    "you must not park within [15 metres|5 metres|1 metre|50 metres] before a pedestrian crossing",
    "you must not park within [5 metres|15 metres|1 metre|50 metres] after a pedestrian crossing",
    "you must not park within [15 metres|5 metres|2 metres|50 metres] before traffic lights",
    "double yellow lines at the kerb mean [no parking at any time|parking for 5 minutes|taxi parking|a bus lane]",
    "a single yellow line means no parking [during the times on the plate|at any time|on Sundays only|for trucks only]",
    "at night on a two-way road you should park on the [left, facing the direction of traffic|right, facing oncoming traffic|footpath|middle of the road]",
    "you must not park on a [footpath or cycle track|marked parking bay|quiet residential road|pay and display space]",
    "a disabled parking bay may be used only by vehicles displaying a [valid disabled parking permit|learner plate|taxi sign|tourist pass]",
    "you must not stop on a motorway hard shoulder except [in an emergency|to make a phone call|to rest|to read a map]",
    "when parking downhill next to a kerb you should turn your front wheels [towards the kerb|away from the kerb|straight ahead|to the middle of the road]",
    "before opening your car door you should check for [cyclists and other road users|the fuel level|radio stations|nothing]",
    "you must not park in a [bus stop or taxi rank|marked parking bay|car park|driveway of your own home]",
]

FEAT = [("a road junction (no parking spaces marked)", 5.0, 5.0), ("a pedestrian crossing, on the approach side", 15.0, 15.0),
        ("a pedestrian crossing, on the far side (after it)", 5.0, 5.0), ("traffic lights, on the approach side", 15.0, 15.0),
        ("traffic lights, on the far side (after them)", 5.0, 5.0)]


def park_dist(R, lv):
    nm, d, _ = R.choice(FEAT)
    if R.random() < 0.55:
        g = R.choice([1.0, 2.0, 3.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 20.0, 25.0])
        ok = g >= d
        a = "Yes" if ok else "No, you are too close"
        w = [x for x in ["Yes", "No, you are too close", "Only for up to 5 minutes", "Only with your hazard lights on"] if x != a]
        return item("You want to park %d metre%s from %s. Is that allowed?" % (g, "" if g == 1 else "s", nm), a, w,
                    "You must not park within %d metres of %s." % (d, nm))
    ans = "%d metres" % d
    w = [x for x in ["1 metre", "5 metres", "15 metres", "10 metres", "20 metres", "50 metres"] if x != ans]
    R.shuffle(w)
    return item("What is the closest you may park to %s?" % nm, ans, w[:3], "You must not park within %d metres of %s." % (d, nm))


TP = [("MAX STAY 30 MINS", 30), ("MAX STAY 1 HR", 60), ("MAX STAY 2 HRS", 120), ("MAX STAY 3 HRS", 180), ("MAX STAY 15 MINS", 15)]


def timed(R, lv):
    sg, mins = R.choice(TP)
    h = R.choice([8, 9, 10, 11, 12, 13, 14, 15, 16])
    m = R.choice([0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
    t = h * 60 + m
    a = hm(t + mins)
    w = list(dict.fromkeys(x for x in [hm(t + mins * 2), hm(t + 60) if mins != 60 else hm(t + 30), hm(t + mins // 2) if mins > 10 else hm(t + 15), hm(t + 10)] if x != a))
    if len(w) < 3:
        return None
    return item("A parking sign says <b>%s</b>, and the restriction applies now. You park at %s. By when must you leave?" % (sg, hm(t)), a, w[:3],
                "You may stay for up to %d minutes. %s + %d minutes = %s." % (mins, hm(t), mins, a))


STREET = [("on the footpath", False, "You must not park on a footpath."), ("on a cycle track", False, "You must not park on a cycle track or in a mandatory cycle lane."),
          ("in a disabled parking bay without a permit", False, "Disabled bays are only for vehicles displaying a valid permit."),
          ("beside another car that is parked at the kerb (double parking)", False, "Double parking is not allowed."),
          ("parallel to the kerb on the left, facing the direction of traffic", True, "That follows the parking rules."),
          ("on a two-way road, on the right-hand side facing the oncoming traffic, at night", False, "At night on a two-way road, park on the left, facing the direction of traffic."),
          ("across your neighbour's driveway while you visit them", False, "You must not block an entrance to a property."),
          ("on double yellow lines at the kerb", False, "Double yellow lines mean no parking at any time."),
          ("in a marked parking bay, within the lines, during the time allowed", True, "Park within the marked bay and keep to the time allowed."),
          ("on a bus stop", False, "Bus stops are only for buses."),
          ("on the zig-zag lines beside a pedestrian crossing", False, "You must never park on zig-zag lines."),
          ("on a grass margin beside the road", False, "Parking on a grass margin is not allowed.")]


def street(R, lv):
    s, ok, why = R.choice(STREET)
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only for up to 2 minutes", "Only with your hazard lights on"] if x != a]
    when = R.choice(["at 15.00 on a weekday", "on a Saturday morning", "late in the evening", "for five minutes"])
    return item("There are no other signs nearby. May you park %s %s?" % (s, when), a, w, why)


SIGNS_T = [("DISC PARKING 08.00-18.30 MON-SAT, MAX STAY 2 HRS", "P", 120, 8, 18.5, 6), ("PAY AND DISPLAY 09.00-17.00 MON-FRI, MAX STAY 3 HRS", "P", 180, 9, 17, 5),
           ("MAX STAY 1 HR 08.00-19.00 MON-SAT", "P", 60, 8, 19, 6), ("CLEARWAY 07.00-10.00 MON-FRI", "C", 0, 7, 10, 5), ("CLEARWAY 16.00-19.00 MON-FRI", "C", 0, 16, 19, 5)]


def sign_time(R, lv):
    sg, kind, mins, h0, h1, nd = R.choice(SIGNS_T)
    di = R.randrange(7)
    d = DAYS[di]
    h = R.choice([7, 8, 9, 11, 13, 15, 16, 17, 19, 20])
    stay = R.choice([10, 20, 45, 90, 150, 240])
    on = di < nd and h0 <= h < h1
    if kind == "C":
        if on:
            ok, why = False, "The clearway hours include %s at %s, so you must not stop there at all." % (d, hm(h * 60))
        else:
            ok, why = True, "%s at %s is outside the clearway hours, so you may park (if no other rule stops you)." % (d, hm(h * 60))
    else:
        if not on:
            ok, why = True, "%s at %s is outside the times on the sign, so the time limit does not apply." % (d, hm(h * 60))
        else:
            ok = stay <= mins
            why = "The limit applies on %s at %s. You may stay up to %d minutes; you plan to stay %d minutes." % (d, hm(h * 60), mins, stay)
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only if you leave a note on the windscreen", "Only with your hazard lights on"] if x != a]
    return item("A sign says <b>%s</b>. It is %s at %s and you want to park for %d minutes. May you park there for that long?" % (sg, d, hm(h * 60), stay), a, w, why)


HILL = [("facing downhill, next to a kerb", "Turn the front wheels towards the kerb"), ("facing uphill, next to a kerb", "Turn the front wheels away from the kerb"),
        ("facing downhill on a road with no kerb", "Turn the front wheels towards the side of the road"),
        ("facing uphill on a road with no kerb", "Turn the front wheels towards the side of the road")]


def hill(R, lv):
    s, a = R.choice(HILL)
    w = near(R, [x[1] for x in HILL if x[1] != a] + ["Keep the front wheels straight", "Turn the front wheels towards the middle of the road"], a)
    return item("You are parking on a steep hill, %s. How should you leave your front wheels?" % s, a, w,
                "Turn the wheels so that, if the car rolls, it goes into the kerb or off the road, not into traffic. Always apply the handbrake and leave the car in gear.")


UNITS = [
    U("junctions-and-roundabouts", 1, "Junctions, Roundabouts and Right of Way", "Junctions and Roundabouts",
      "Irish Driver Theory Test practice on right of way: roads of equal importance, T-junctions, Stop and Yield signs, turning right, roundabout lanes and signals and moving off, with answers.",
      "Equal roads: yield to traffic from the right", "Roads of equal importance, T-junctions, Stop and Yield signs, turning right offside to offside, roundabout lanes and signals, moving off.",
      "Right of way at junctions, roundabouts and entrances",
      ["If your road <b>ends</b> at a junction, yield to all traffic on the other road. At roads of <b>equal importance</b>, yield to traffic from your <b>right</b>.",
       "Turning <b>right</b>: yield to oncoming traffic going straight or turning left. Two right-turners facing each other turn <b>offside to offside</b>.",
       "At a roundabout, yield to traffic from your <b>right</b> and go clockwise. Left or straight: <b>left lane</b>. Right: <b>right lane</b>, signal right. Signal left after the exit before yours."],
      [("You are turning right at a crossroads. An oncoming car is turning left into the same road. Who goes first?",
        ["You are turning right", "Turning right, you yield to oncoming traffic"], "The oncoming car turning left goes first")],
      ["Thinking the first car to arrive goes first.", "Signalling right when going straight on at a roundabout.", "Pulling out of a parking space without checking the blind spot."],
      [("Who has right of way at a junction with no signs?", "If your road ends at the junction, yield to traffic on the other road. If both roads continue, yield to traffic coming from your right."),
       ("Which lane do I use to go straight on at a roundabout?", "Use the left lane, unless road markings show otherwise. Do not signal on the approach, and signal left after you pass the exit before yours.")],
      dict(qa=JUNC_QA, tf=JUNC_TF, topic="junctions and roundabouts"),
      [(14, uncontrolled), (24, uncontrolled2), (10, t_int), (18, t_int2), (30, signed), (12, roundabout), (14, round_clock), (8, round_scene), (12, leave), (12, turn_right_pair), (16, Q.scene)]),
    U("speed-limits-and-stopping-distances", 2, "Speed Limits, Stopping Distances and the Two-Second Rule", "Speed and Stopping Distances",
      "Irish Driver Theory Test practice on speed limits by road type, towing at 80 km/h, stopping distances and the two-second rule, with answers.",
      "Keep at least a two-second gap", "120 motorway, 100 national, 80 regional, 60 rural local, towing at 80 km/h, reaction and braking distance, two-second and four-second gaps.",
      "Speed limits, stopping distances and safe following distances",
      ["Default limits: <b>120 km/h</b> motorways, <b>100 km/h</b> national roads, <b>80 km/h</b> regional roads, <b>60 km/h</b> rural local roads. Towing: <b>80 km/h</b> maximum.",
       "Keep at least a <b>two-second gap</b> in good conditions and <b>four seconds</b> or more on wet roads.",
       "Stopping distance = <b>reaction distance + braking distance</b>. Double the speed and the braking distance becomes about <b>four times</b> as long."],
      [("You are towing a caravan on a national road signed 100 km/h. How fast may you go?", ["Posted limit: 100 km/h", "Towing limit: 80 km/h", "The lower applies"], "80 km/h")],
      ["Keeping a one-second gap in heavy traffic.", "Driving at the limit in fog or rain.", "Towing a trailer at 100 km/h."],
      [("What is the two-second rule?", "When the vehicle ahead passes a fixed point, you should not reach that point until at least two seconds later. Double it on wet roads."),
       ("Do learner and novice drivers have lower speed limits?", "No. They must obey the same speed limits as other car drivers, but learner permit holders may not drive on motorways.")],
      dict(qa=SPEED_QA, tf=SPEED_TF, topic="speed and stopping distances"),
      [(36, max_speed), (12, gap_calc), (12, react_calc), (10, double_speed), (6, time_saved), (14, gap_count), (12, Q.speed), (16, speed_sit), (16, stop_total)]),
    U("overtaking-motorways-and-sharing-the-road", 3, "Overtaking, Motorways and Sharing the Road", "Overtaking and Motorways",
      "Irish Driver Theory Test practice on overtaking, keeping left, merging, joining and using motorways, breakdowns, emergency vehicles, trucks and room for cyclists, with answers.",
      "Overtake on the right, within the limit", "Overtaking rules, keeping left, merging in turn, slip roads and hard shoulders, breakdowns, emergency vehicles, trucks and cyclists.",
      "Overtaking, lane use, motorways and sharing the road",
      ["Overtake on the <b>right</b>, only where you can see the road ahead is clear, and <b>never above the speed limit</b>. Never cross a continuous white line on your side.",
       "On motorways keep to the <b>left lane</b> unless overtaking. <b>Learners</b> must not use motorways. The hard shoulder is for <b>emergencies</b> only.",
       "Let <b>emergency vehicles</b> pass. Give cyclists at least <b>1 m</b> (up to 50 km/h) or <b>1.5 m</b> (over 50 km/h)."],
      [("You are overtaking a cyclist on an 80 km/h road. How much room should you leave?", ["The limit is over 50 km/h", "The RSA advises 1.5 m above 50 km/h"], "At least 1.5 metres")],
      ["Speeding up when someone is overtaking you.", "Staying in the right lane of a motorway with the left lane clear.", "Using the motorway hard shoulder to get past a queue."],
      [("What should I do when an emergency vehicle comes up behind me?", "Pull in to the left and stop if needed, when it is safe, so it can get past."),
       ("What should I do if my car breaks down on a motorway?", "Pull onto the hard shoulder, switch on hazard warning lights, get out by the left-hand doors and wait behind the barrier, then call for help.")],
      dict(qa=PASS_QA, tf=PASS_TF, topic="overtaking and motorways"),
      [(20, cyclist_gap), (20, emergency), (24, keep_left), (26, overtake), (8, pass_left), (14, merge), (24, share)]),
    U("parking-and-stopping", 4, "Parking and Stopping Rules", "Parking and Stopping",
      "Irish Driver Theory Test practice on parking rules: 5 metres from junctions, 15 metres before and 5 metres after crossings and lights, yellow lines, clearways, disc parking and hill parking, with answers.",
      "5 m from junctions, 15 m before crossings", "Distances from junctions, crossings and lights, single and double yellow lines, footpaths and cycle tracks, clearways, disc parking and hills.",
      "Where and how you may stop and park",
      ["Do not park within <b>5 m</b> of a junction, or within <b>15 m before</b> or <b>5 m after</b> a pedestrian crossing or traffic lights.",
       "<b>Double yellow lines</b>: no parking at any time. <b>Single yellow line</b>: no parking during the times on the plate.",
       "Never park on footpaths, cycle tracks, zig-zag lines, bus stops or a motorway hard shoulder. At night, park on the <b>left</b> facing the traffic flow."],
      [("A sign says MAX STAY 2 HRS. You park at 10.40. When must you leave?", ["2 hours = 120 minutes", "10.40 + 2 hours"], "By 12.40")],
      ["Parking right up to a pedestrian crossing.", "Parking across a neighbour's driveway.", "Parking on the footpath to keep the road clear."],
      [("Can I stop on double yellow lines to drop someone off?", "Double yellow lines mean no parking at any time. Find a safe, legal place to set down passengers."),
       ("What does disc parking mean?", "You must display a valid parking disc or pay for parking during the times shown, and keep to the maximum stay.")],
      dict(qa=PARK_QA, tf=PARK_TF, topic="parking and stopping"),
      [(30, park_dist), (14, timed), (6, hill), (18, street), (24, sign_time)]),
]
