# -*- coding: utf-8 -*-
"""FRSC driver's licence test practice, part 1: warning signs, regulatory and mandatory signs, give way, stop and speed limits,
traffic lights, traffic wardens and road markings (drv.py ng road-signs)."""
import drv
import ng_drv_signs as S
import ng_drv_q as Q
from sci_common import item
from us_dmv import near, cap

W_, R_, M_, I_ = S.keys("W"), S.keys("R"), S.keys("M"), S.keys("I")
ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("ng", *a, **k)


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


def pick3(R, ws, a):
    w = [x for x in dict.fromkeys(ws) if x != a]
    R.shuffle(w)
    return w[:3] if len(w) >= 3 else None


GEN = ["", "You are driving a private car.", "You are driving through Ikeja in Lagos.", "You are driving in Abuja on a weekday morning.",
       "You are driving your younger brother to school.", "You are driving a friend’s car.", "You are driving with your driving instructor.",
       "You are driving from Ibadan to Oyo.", "You are driving home from church on a Sunday.", "You are driving to the market in Enugu.",
       "You are driving in Kano on a busy afternoon.", "You are driving to work in Port Harcourt."]
WX = ["", "It is dark.", "It is raining heavily.", "There is thick harmattan haze.", "It is early in the morning.", "The sun is low in front of you.", "It is dusk."]


def stop_dist(v):
    return v / 3.6, (v / 10) ** 2 / 2


# ================================================================ warning signs
W_QA = [
    ("What shape are most warning signs in Nigeria?", "A triangle with a red border, pointing up",
     ["A circle with a red border", "A blue circle", "A triangle pointing down"],
     "Warning signs are triangles with a red border. A triangle pointing down is the GIVE WAY sign."),
    ("What does a warning sign ask you to do?", "Be extra careful and adjust your speed to the danger",
     ["Always stop at the sign", "Hoot your horn", "Switch on your hazard lights"],
     "A warning sign does not forbid anything, but it tells you a danger is coming. Slow down if you need to."),
    ("A plate under a warning sign says “200 m”. What does it mean?", "The danger starts in about 200 metres",
     ["The danger is 200 metres long", "You may drive 200 metres more", "Keep 200 metres from the car in front"],
     "A plate with a distance tells you how far it is to the danger."),
    ("You see cattle being herded across the road ahead. What should you do?", "Slow down or stop and wait until the road is clear",
     ["Hoot loudly so that the cattle run away", "Drive through the herd quickly", "Flash your lights and keep going"],
     "Animals can panic and run in any direction. Slow down, do not hoot and wait patiently."),
    ("Why should you not hoot at animals on the road?", "They may panic and run into your path",
     ["It is only forbidden at night", "Animals cannot hear a horn", "Hooting is only allowed on expressways"],
     "Loud noise can frighten animals. They may run into the road or into your car."),
    ("What should you watch for near a school during school hours?", "Children who may run into the road",
     ["Only buses and trucks", "Nothing, children cross only at night", "Only cyclists"],
     "Children can run out suddenly. Drive slowly near schools and be ready to stop."),
    ("What is the danger at a sign showing a steep hill going down?", "Your brakes can overheat if you only use the foot brake",
     ["Your engine will stop", "You must stop at the top", "Overtaking is always allowed there"],
     "On a long steep hill, use a lower gear so that the engine helps you to brake."),
    ("What should you do at a level crossing without gates?", "Slow down, look both ways and listen for trains before crossing",
     ["Cross quickly without slowing down", "Stop on the rails to look", "Hoot and cross at once"],
     "There are no gates to warn you. Make sure no train is coming before you cross."),
    ("Where must you never stop at a railway level crossing?", "On the rails",
     ["Before the stop line", "After you have crossed", "At the side of the road before the crossing"],
     "Never stop on the rails. Cross only when there is room for your car on the other side."),
    ("What does the road works sign warn you about?", "Workers and machines may be on the road ahead",
     ["The road is closed for good", "There is a police checkpoint", "You may drive faster"],
     "Slow down at road works, follow the signs and the workers and look out for people on the road."),
    ("Why is a road slippery after the first rain following a dry spell?", "Oil and dust on the road mix with the water",
     ["The road is always dry after rain", "Rain makes tyres grip better", "Only the edge of the road is slippery"],
     "After a long dry spell, dust and oil make the first rain very slippery. Drive gently and keep a longer gap."),
    ("What does the “other danger” sign with an exclamation mark mean?", "A danger that has no sign of its own",
     ["A police checkpoint", "A parking place", "The end of all restrictions"],
     "A plate under the sign often says what the danger is."),
]
W_TF = [
    "warning signs are triangles with a [red|blue|green|yellow] border",
    "a warning sign asks you to [be extra careful|always stop|hoot|switch on your hazard lights]",
    "a plate under a warning sign with a distance tells you [how far it is to the danger|how long the danger is|your speed limit|the next town]",
    "when animals are on the road you should [slow down and not hoot|hoot loudly|drive faster|flash your lights and keep going]",
    "on a long steep hill going down you should use [a lower gear|neutral|a higher gear|only the foot brake]",
    "at a railway level crossing you must never stop [on the rails|before the stop line|after the crossing|at the side of the road]",
    "the first rain after a dry spell makes the road [slippery|safer|rougher|drier]",
    "near a school you should expect [children running into the road|no pedestrians|only trucks|empty roads]",
    ("a warning sign tells you of a danger ahead", "a warning sign always means you must stop"),
    ("at a narrowing road you should watch for oncoming vehicles", "at a narrowing road you always have the right of way"),
]
HAZ = [("danger", "A danger that has no sign of its own"), ("children", "Children near a school or playground"), ("cattle", "Cattle or other animals on the road"),
       ("slippery", "A slippery road"), ("roadworks", "Road works"), ("pedestrians", "A pedestrian crossing"), ("cyclists", "Cyclists"),
       ("ungated-crossing", "A level crossing without gates"), ("gated-crossing", "A level crossing with gates"), ("steep-hill", "A steep hill going down"),
       ("road-narrows", "A road that gets narrower on both sides"), ("bumpy", "An uneven road"), ("hump", "A speed bump"), ("signals-ahead", "Traffic lights"),
       ("bend", "A bend to the right"), ("double-bend", "A double bend, first to the left"), ("crossroads", "A crossroads"), ("roundabout-ahead", "A roundabout")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "What does this sign warn you about?", a, w, "This is %s: %s." % (Q.nm(k), S.SIGNS[k]["meaning"]))


def a_dist(R, lv):
    k = R.choice(W_)
    z = R.choice([50, 100, 150, 200, 250, 300, 400, 500, 800])
    if R.random() < 0.6:
        opts = ["In about %d metres" % x for x in (50, 100, 150, 200, 250, 300, 400, 500, 800) if x != z]
        R.shuffle(opts)
        return item(S.one(k) + "Under this sign there is a plate saying “%d m”. Where does the danger start?" % z, "In about %d metres" % z,
                    opts[:3], "A plate with a distance tells you how far it is to the danger: about %d metres." % z)
    km = R.choice([1, 2, 3, 4, 5])
    a = "Along a stretch of about %d km" % km
    w = ["In about %d km" % km, "Only for the first %d metres" % (km * 100), "Along a stretch of about %d km" % (km + 2)]
    return item(S.one(k) + "Under this sign there is a plate saying “%d km” with arrows pointing up and down. What does it mean?" % km, a, w,
                "Arrows on the plate mean the danger goes on along the whole stretch: here about %d km." % km)


def animal(R, lv):
    v = R.choice([40, 50, 60, 70, 80])
    react, brake = stop_dist(v)
    s = round(react + brake)
    a = "About %d metres" % s
    w = ["About %d metres" % x for x in sorted({round(react), round(brake), s * 2, s + 20, max(5, s - 20)}) if x != s]
    R.shuffle(w)
    what = R.choice(["a herd of cattle", "a goat", "a group of sheep", "a cow"])
    return item(S.one("cattle") + "You pass this sign at %d km/h and suddenly see %s on the road. About how long is your stopping distance? "
                "Take the thinking distance as speed ÷ 3.6 and the braking distance as (speed ÷ 10)² ÷ 2." % (v, what), a, w[:3],
                "Thinking distance: %d ÷ 3.6 ≈ %d m. Braking distance: (%d ÷ 10)² ÷ 2 = %d m. In total about %d m." % (v, round(react), v, round(brake), s))


RAIL = [("At the level crossing the red lights are flashing and a bell is ringing.", "Stop before the crossing and wait until the lights go off"),
        ("At the level crossing the barriers are starting to come down.", "Stop before the crossing and do not drive onto it"),
        ("At a crossing without gates you see a train some distance away.", "Stop and let the train pass"),
        ("After the crossing the traffic is queuing and there is no room for your car beyond the rails.", "Wait before the crossing until there is room"),
        ("Your car stalls on the rails and the bell starts ringing.", "Get everyone out and away from the rails at once and call for help"),
        ("A train has just passed a crossing with two tracks, but the red lights are still flashing.", "Wait, because another train may come on the other track")]


def rail(R, lv):
    sit, a = R.choice(RAIL)
    w = pick3(R, [x[1] for x in RAIL] + ["Drive across quickly before the train arrives", "Drive round the barriers"], a)
    return item("%s What should you do?" % sit, a, w,
                "Flashing red lights and lowering barriers mean you must not drive onto the crossing. Never stop on the rails, "
                "so cross only when there is room for your car on the other side.")


# ================================================================ regulatory and mandatory signs
R_QA = [
    ("What does a circular sign with a red border mean?", "Something is forbidden, for example no entry or a speed limit",
     ["A warning of danger", "Directions to a town", "An order to go in a certain direction"],
     "Circles with a red border are prohibitory signs. Blue circles are mandatory signs."),
    ("What does a blue circular sign mean?", "Something you must do, for example go in the direction of the arrow",
     ["Something you must not do", "A warning", "A parking place"],
     "Blue circles tell you what you must do. They are mandatory signs."),
    ("May you stop to drop off a passenger where there is a no parking sign?", "Yes, a brief stop to pick up or set down is allowed",
     ["No, you may not stop at all", "Yes, but you may wait for up to an hour", "Yes, if you switch on your hazard lights for half an hour"],
     "A no parking sign forbids parking. A brief stop to pick up or set down passengers is allowed."),
    ("May you drop off a passenger where there is a no stopping sign?", "No, you may not stop there at all",
     ["Yes, if it is quick", "Yes, if you switch on your hazard lights", "Yes, if you stay in the car"],
     "At a no stopping sign you must not stop, not even for a moment."),
    ("What does the no entry sign mean?", "You must not drive into the road from this direction",
     ["You must not park here", "The road is closed to pedestrians", "You must stop here"],
     "The red sign with a white bar means you must not drive in from your side, usually because it is a one-way road."),
    ("Which way does traffic go round a roundabout in Nigeria?", "Anticlockwise, keeping the central island on your left",
     ["Clockwise, keeping the island on your right", "Either way, whichever is shorter", "Always in the outside lane only"],
     "Traffic in Nigeria keeps to the right, so traffic goes round a roundabout anticlockwise."),
    ("Who usually has the right of way at a roundabout?", "Traffic already on the roundabout, coming from your left",
     ["Traffic entering the roundabout", "The biggest vehicle", "Whoever hoots first"],
     "Give way to traffic already on the roundabout. Enter only when there is a safe gap."),
    ("When should you signal right at a roundabout?", "Just before you leave it at your exit",
     ["All the time you are on the roundabout", "Never at a roundabout", "Only when you enter"],
     "Signal right before you leave, so that drivers waiting to enter can see what you are doing."),
    ("How long does a speed limit sign apply?", "Until another speed limit sign or the end of the limit",
     ["Only for 500 metres", "Until the next junction, even without a sign", "Until the end of the day"],
     "A speed limit applies until a new sign shows another limit or the end of the limit."),
    ("May you make a U-turn at a “no U-turn” sign?", "No, you must not turn round at that place",
     ["Yes, if no one is coming", "Yes, but only at night", "Yes, if you switch on your hazard lights"],
     "The sign forbids U-turns at that place. Find somewhere else where it is allowed and safe."),
    ("What does a blue circle with a white arrow pointing down to the right mean?", "Pass on the right of the sign",
     ["Turn right", "The road slopes down", "Do not overtake on the right"],
     "This is the keep right sign: pass to the right of the sign or obstacle."),
    ("What does the no overtaking sign mean?", "You must not overtake other motor vehicles until the restriction ends",
     ["You may overtake only on the right", "You may overtake only slow trucks", "You must keep two car lengths behind"],
     "Stay behind the vehicle in front until the restriction ends."),
]
R_TF = [
    "circular signs with a red border are [prohibitory signs|mandatory signs|warning signs|informatory signs]",
    "blue circular signs are [mandatory signs|prohibitory signs|warning signs|give way signs]",
    "where there is a no parking sign you may [stop briefly to pick up or set down|park for an hour|park all night|not stop at all]",
    "where there is a no stopping sign you may [not stop at all|park briefly|load for an hour|set down passengers]",
    "the no entry sign means you must not drive in [from your direction|on a bicycle in both directions|at night|with a trailer]",
    "you signal [right|left|both ways|nothing] just before you leave a roundabout",
    "traffic in Nigeria goes round a roundabout [anticlockwise|clockwise|either way|in the outside lane only]",
    "at a roundabout you give way to traffic [already on the roundabout|entering after you|from the exit on your right|parked nearby]",
    "a speed limit applies until [a new sign or the end of the limit|the next junction without a sign|500 metres after the sign|the end of the day]",
    "the no U-turn sign means you must not [turn round there|turn left|park|overtake]",
    ("a speed limit sign shows the highest speed allowed", "a speed limit sign shows the lowest speed allowed"),
    ("where there is a no parking sign you may set down a passenger", "where there is a no parking sign you may not set down a passenger"),
]


def speed_scene(R, lv):
    lim = R.choice([30, 40, 50, 60, 80, 100])
    over = R.choice([4, 7, 9, 12, 14, 17, 21, 24, 28, 33, 38])
    v = lim + over
    k = R.randrange(3)
    if k == 0:
        a = "%d km/h" % over
        w = ["%d km/h" % x for x in sorted({max(1, over - 3), over + 3, over + 7, max(1, over - 6), over + 10}) if x != over]
        R.shuffle(w)
        return item(S.one("speed-%d" % lim) + "You pass this sign at %d km/h. How many km/h over the limit are you?" % v, a, w[:3], "%d − %d = %d km/h." % (v, lim, over))
    if k == 1:
        d = R.choice([5, 10, 15, 20, 30])
        t0, t1 = d / lim * 60, d / v * 60
        gain = round(t0 - t1, 1)
        if gain < 0.5:
            return None
        f = lambda x: ("%.1f" % x).replace(".0", "") + (" minute" if x == 1 else " minutes")
        a = f(gain)
        w = list(dict.fromkeys(f(x) for x in (gain * 2, gain + 3, max(0.5, round(gain / 2, 1)), round(t1, 1)) if abs(x - gain) > 0.2))
        if len(w) < 3:
            return None
        return item(S.one("speed-%d" % lim) + "You have to drive %d km. How much time do you save if you drive at %d km/h instead of %d km/h?" % (d, v, lim),
                    a, w[:3], "At %d km/h it takes %s; at %d km/h it takes %s. You save only %s, but your stopping distance becomes much longer."
                    % (lim, f(round(t0, 1)), v, f(round(t1, 1)), a))
    react0, brake0 = stop_dist(lim)
    react1, brake1 = stop_dist(v)
    a = "About %d metres" % round(react1 + brake1)
    w = ["About %d metres" % x for x in sorted({round(react0 + brake0), round(brake1), round(react1 + brake1) + 25, round(react1)}) if x != round(react1 + brake1)]
    R.shuffle(w)
    return item(S.one("speed-%d" % lim) + "You pass this sign at %d km/h. How long is your stopping distance? Take the thinking distance as speed ÷ 3.6 "
                "and the braking distance as (speed ÷ 10)² ÷ 2." % v, a, w[:3],
                "Thinking distance %d ÷ 3.6 ≈ %d m and braking distance (%d ÷ 10)² ÷ 2 = %d m, so about %d m. At %d km/h it would have been about %d m."
                % (v, round(react1), v, round(brake1), round(react1 + brake1), lim, round(react0 + brake0)))


WANT = [("let a passenger get out", True), ("hand your passenger a bag from the boot", True), ("go shopping for an hour", False),
        ("wait ten minutes for a friend who is not ready", False), ("leave the car there overnight", False),
        ("let your grandmother get in", True), ("quickly drop off a parcel at the gate", True), ("go into the bank to withdraw money", False)]


def halt_scene(R, lv):
    key = R.choice(["no-parking", "no-stopping"])
    want, quick = R.choice(WANT)
    if key == "no-stopping":
        a, why = "No", "At a no stopping sign you may not stop at all, not even briefly."
    elif quick:
        a, why = "Yes", "That is a brief stop to pick up or set down. It is allowed where only parking is forbidden."
    else:
        a, why = "No", "Then you leave the car standing for a longer time. That is parking, and parking is forbidden here."
    w = {"Yes": ["No", "Only with your hazard lights on", "Only after 6 p.m."],
         "No": ["Yes", "Only with your hazard lights on", "Only after 6 p.m."]}[a]
    return item(S.one(key) + "This sign is here. You want to %s. May you do it?" % want, a, w, why)


ROUND = [("you are taking the first exit", "Signal right as you enter, and keep signalling until you leave"),
         ("you are taking the third exit", "Signal right just before you leave at the third exit"),
         ("you are going all the way round to turn back", "Drive round anticlockwise and signal right just before you leave"),
         ("you have just passed the exit before yours", "Signal right to show you are leaving at the next exit")]
ROUND_W = ["Signal left until you have left the roundabout", "Switch on your hazard lights", "Signal left just before you leave"]


def roundabout(R, lv):
    if R.random() < 0.5:
        sit, a = R.choice(ROUND)
        w = pick3(R, [x[1] for x in ROUND if x[1] != a] + ROUND_W, a)
        return item(S.one("roundabout") + "This sign is in front of you, and %s. How should you use your indicator?" % sit, a, w,
                    "The most important thing is to signal right just before you leave, so drivers waiting to enter can see what you are doing.")
    who = R.choice(["a bus", "a tanker", "a motorcycle", "a car", "a keke (tricycle)", "a danfo bus"])
    if R.random() < 0.5:
        a = "%s, because it is already on the roundabout" % cap(who)
        w = ["You, because you are coming from the right", "Whoever is going faster", "You, because you hooted first"]
        return item(S.one("roundabout") + "You want to enter the roundabout. %s is already on it, coming from your left. Who goes first?" % cap(who), a, w,
                    "Give way to traffic already on the roundabout. Enter only when there is a safe gap.")
    a = "You, because you are already on the roundabout"
    w = ["%s, because it is bigger" % cap(who), "%s, because it is entering from the right" % cap(who), "Whoever hoots first"]
    return item(S.one("roundabout") + "You are on the roundabout. %s wants to enter from a road ahead of you. Who goes first?" % cap(who), a, w,
                "Traffic already on the roundabout goes first. Still watch out: not every driver gives way.")


TURN = [("no-left", "You wanted to turn left at the next junction.", "Go straight on or turn right, then find a safe way round"),
        ("no-right", "You wanted to turn right at the next junction.", "Go straight on or turn left, then find a safe way round"),
        ("no-u-turn", "You realise you have passed your turning.", "Drive on and turn round later where it is allowed and safe"),
        ("no-entry", "Your friend’s house is down this road.", "Do not drive in, because it is a one-way road coming towards you"),
        ("one-way", "You want to drive down this road against the arrow.", "Do not drive against the arrow; find another route"),
        ("ahead-only", "You wanted to turn left here.", "Go straight on, because you must not turn here"),
        ("no-vehicles", "You want to take a shortcut along this road.", "Do not drive in; find another route")]


def turn_scene(R, lv):
    k, sit, a = R.choice(TURN)
    w = pick3(R, [x[2] for x in TURN if x[0] != k] + ["Turn anyway, because there is no traffic", "Hoot and go ahead carefully"], a)
    return item(S.one(k) + "%s You see this sign. What should you do?" % sit, a, w, "At %s: %s." % (Q.nm(k), S.SIGNS[k]["meaning"]))


# ================================================================ give way, stop and speed limits
G_QA = [
    ("What is the speed limit for a private car in a built-up area?", "50 km/h", ["30 km/h", "60 km/h", "80 km/h"],
     "In the Nigeria Highway Code the limit for private cars in built-up areas is 50 km/h, unless signs show a lower limit."),
    ("What is the speed limit for a private car on a highway?", "80 km/h", ["60 km/h", "100 km/h", "120 km/h"],
     "On highways the limit for private cars is 80 km/h, unless signs show something else."),
    ("What is the speed limit for a private car on an expressway?", "100 km/h", ["80 km/h", "120 km/h", "130 km/h"],
     "Private cars may drive at up to 100 km/h on an expressway. Commercial vehicles have lower limits."),
    ("What is the speed limit for a motorcycle in a built-up area and on a highway?", "50 km/h", ["30 km/h", "80 km/h", "100 km/h"],
     "Motorcycles are limited to 50 km/h in built-up areas and on highways."),
    ("Which vehicles have the lowest speed limit on an expressway?", "Tankers and trailers", ["Private cars", "Buses", "Motorcycles with a passenger"],
     "Tankers and trailers have a limit of 60 km/h because they are heavy and need a long distance to stop."),
    ("What does the GIVE WAY sign (a triangle pointing down) mean?", "Let traffic on the road you are entering go first",
     ["You always have the right of way", "A dangerous bend is coming", "You must always stop completely"],
     "At a give way sign you must let the other traffic go first. You stop only if you need to."),
    ("What is the difference between a STOP sign and a GIVE WAY sign?", "At STOP you must always stop; at GIVE WAY only when it is necessary",
     ["There is no difference", "At GIVE WAY you must always stop", "At STOP you only need to slow down"],
     "At a STOP sign you must always stop at the stop line, even if the road is clear."),
    ("Where should you stop at a STOP sign if there is no stop line?", "Where you can see clearly along the road you are entering",
     ["In the middle of the junction", "Right at the sign, even if you cannot see", "You need not stop without a stop line"],
     "Without a stop line, stop where you have a clear view of the road you are joining."),
    ("What must you do at a zebra crossing when a pedestrian is waiting to cross?", "Slow down and stop to let the pedestrian cross",
     ["Hoot so that the pedestrian waits", "Drive on, because you have the right of way", "Flash your lights and keep going"],
     "Give way to pedestrians who are on or waiting at a zebra crossing."),
    ("What does the “no through road” sign mean?", "The road is a dead end for vehicles",
     ["The road is closed for repairs", "Only buses may use the road", "You must turn right"],
     "Drive in only if you need to go there or want to turn round."),
    ("Must you obey a lower speed limit sign even if the general limit is higher?", "Yes, a sign always overrides the general limit",
     ["No, the general limit is always allowed", "Only at night", "Only for commercial vehicles"],
     "Signs show the limit for that stretch of road. Obey the lower sign."),
    ("Must you always drive at the speed limit when the road is clear?", "No, it is the highest speed allowed, not a target",
     ["Yes, you must keep to it exactly", "Yes, on expressways", "Only during the day"],
     "Drive slower when rain, haze, darkness or traffic make it unsafe."),
]
G_TF = [
    "the speed limit for private cars in a built-up area is [50|30|60|80] km/h",
    "the speed limit for private cars on a highway is [80|60|100|120] km/h",
    "the speed limit for private cars on an expressway is [100|80|120|130] km/h",
    "motorcycles are limited to [50|30|80|100] km/h in built-up areas",
    "tankers and trailers have a limit of [60|40|90|100] km/h",
    "at a STOP sign you must [always stop|only slow down|hoot|signal right]",
    "at a GIVE WAY sign you need to stop only [when it is necessary|at every junction|at night|at red lights]",
    "the GIVE WAY sign is a triangle pointing [down|up|left|right]",
    "at a zebra crossing you must give way to [pedestrians|faster cars|motorcycles only|nobody]",
    "a lower speed limit sign [overrides the general limit|applies only at night|is only advice|applies only to trucks]",
    ("a speed limit is the highest speed allowed, not a target", "you must always drive exactly at the speed limit"),
    ("you may not turn round on an expressway", "you may turn round on an expressway if it is empty"),
]


def zone_speed(R, lv):
    rows = [("in a built-up area in a private car", "50 km/h"), ("on a highway in a private car", "80 km/h"), ("on an expressway in a private car", "100 km/h"),
            ("on a motorcycle in a built-up area", "50 km/h"), ("on a motorcycle on a highway", "50 km/h"),
            ("in a tanker on an expressway", "60 km/h"), ("in a private car past a 30 km/h sign at a school", "30 km/h"),
            ("in a private car past a 40 km/h sign at road works on the expressway", "40 km/h")]
    where, a = R.choice(rows)
    w = [x for x in ["30 km/h", "40 km/h", "50 km/h", "60 km/h", "80 km/h", "100 km/h", "120 km/h"] if x != a]
    R.shuffle(w)
    extra = R.choice(["", " The road is clear.", " It is a sunny afternoon.", " Other drivers are going faster."])
    return item("You are driving %s.%s What is the highest speed allowed?" % (where, extra), a, w[:3],
                "Private cars: 50 km/h in built-up areas, 80 km/h on highways, 100 km/h on expressways. Motorcycles: 50 km/h. Tankers and trailers: 60 km/h. "
                "A sign with a lower limit always applies.")


def sign_speed(R, lv):
    lim = R.choice([30, 40, 50, 60, 80, 100])
    extra = R.choice(["", " You see no other speed limit signs.", " It is night and the road is empty.", " The weather is good."])
    a = "%d km/h" % lim
    w = [x for x in ["%d km/h" % y for y in (30, 40, 50, 60, 80, 100, 120)] if x != a]
    R.shuffle(w)
    return item(S.one("speed-%d" % lim) + "You have just passed this sign.%s What is the highest speed allowed?" % extra, a, w[:3],
                "This is %s: %s." % (Q.nm("speed-%d" % lim), S.SIGNS["speed-%d" % lim]["meaning"]))


PRIO = [("give-way", "From the left a cyclist is coming along the road you are joining.", "Give way to the cyclist"),
        ("give-way", "The road you are joining is completely clear.", "Drive on without stopping"),
        ("give-way", "From the right a danfo bus is coming along the main road.", "Give way to the bus"),
        ("stop", "The road you are joining is completely clear.", "Stop at the stop line and then drive on"),
        ("stop", "From the right a car is coming on the main road.", "Stop at the stop line and give way"),
        ("stop", "A motorcycle is coming from the left on the main road.", "Stop at the stop line and give way to the motorcycle"),
        ("zebra", "A woman with a child is waiting at the crossing.", "Stop and let them cross"),
        ("zebra", "No one is near the crossing.", "Drive on carefully")]


def priority(R, lv):
    k, sit, a = R.choice(PRIO)
    w = pick3(R, [x[2] for x in PRIO] + ["Hoot and drive on", "Always wait until the junction is empty in both directions"], a)
    return item(S.one(k) + "You come to this sign. %s What should you do?" % sit, a, w, "At %s: %s. %s." % (Q.nm(k), S.SIGNS[k]["meaning"], a))


def expressway(R, lv):
    rows = [("turn round", "No"), ("reverse back to an exit you missed", "No"), ("stop on the shoulder to rest", "No"),
            ("practise driving with a learner’s permit", "No"), ("walk across", "No"),
            ("stop on the shoulder because the engine has failed", "Yes, if you cannot leave the road"),
            ("pick up a passenger waiting at the roadside", "No"), ("join from a slip road after checking for a gap", "Yes")]
    act, a = R.choice(rows)
    w = [x for x in ["Yes", "No", "Yes, if you cannot leave the road", "Only at night", "Only with your hazard lights on", "Only if it is quick"] if x != a]
    R.shuffle(w)
    return item("You are on an expressway. May you %s?" % act, a, w[:3],
                "On an expressway you must not turn round, reverse, stop (except in an emergency) or pick up passengers. Learners and pedestrians must not use it.")


# ================================================================ traffic lights, wardens and road markings
L_QA = [
    ("What does an amber traffic light mean?", "Stop, unless you are so close that you cannot stop safely",
     ["Speed up to get through", "Go if the road is clear", "The light will soon turn green"],
     "Amber means stop, unless stopping suddenly would be dangerous."),
    ("What does a flashing amber light mean?", "Go on with great care and give way as the signs and rules require",
     ["You always have the right of way", "You must stop", "The light will turn green at once"],
     "At a flashing amber light, slow down and be ready to give way."),
    ("You turn right on a green light. Pedestrians are crossing the road you are turning into. What should you do?", "Give way to the pedestrians",
     ["Go first because you have green", "Hoot at them", "Turn quickly in front of them"],
     "When you turn, give way to pedestrians crossing the road you are turning into."),
    ("A traffic warden raises one arm straight up. What does it mean?", "Stop, for all traffic approaching",
     ["Go if the road is clear", "Turn right", "Speed up"],
     "One arm raised straight up means stop for all traffic approaching the warden."),
    ("Which comes first: a traffic warden’s signal or the traffic light?", "The warden’s signal",
     ["The traffic light", "The road signs", "The road markings"],
     "Signals from traffic wardens and police override traffic lights, signs and markings."),
    ("What is a solid line in the middle of the road?", "A line you must not cross or straddle",
     ["A broken line you may cross", "A line only for trucks", "A parking line"],
     "Do not cross a solid centre line, for example to overtake."),
    ("What does a warning line (long dashes, short gaps) mean?", "You may cross it only when you can see it is safe",
     ["You must never cross it", "A railway is coming", "You are on a main road"],
     "A warning line warns you of a hazard such as a bend or a junction. Cross it only if you can see the road is clear."),
    ("What must you not do in a yellow box junction?", "Enter it unless your exit is clear",
     ["Turn left from it", "Drive through it on green", "Use your indicator in it"],
     "Do not enter the box unless you can drive straight out of it, so that you do not block the junction."),
    ("What does a white line across the road at a STOP sign show?", "Where you must stop",
     ["That you may go if the road is clear", "That you only need to signal", "That it applies only at night"],
     "The stop line shows where to stop at a STOP sign or a red light."),
    ("What should you do when the traffic lights are not working?", "Treat the junction with great care and give way as needed",
     ["Drive through fast, because no one controls the junction", "Always go first if you are on the bigger road", "Hoot and go"],
     "When the lights fail, slow down, look carefully and be ready to give way. Follow any warden or police officer."),
    ("When two lines run side by side in the middle of the road, which one applies to you?", "The line nearer to you",
     ["The broken line, always", "The solid line, always", "Neither of them"],
     "If the line nearer to you is broken, you may cross when it is safe. If it is solid, you must not cross."),
    ("What does a red light mean?", "Stop behind the stop line and wait",
     ["Go carefully if the road is clear", "Slow down and go", "Turn left only"],
     "Wait behind the stop line until the light turns green."),
]
L_TF = [
    "at an amber light you must stop [if you can do so safely|in the middle of the junction|never|only at night]",
    "at a flashing amber light you must [go on with great care|always stop|always have the right of way|turn back]",
    "a traffic warden’s signal comes before [traffic lights and signs|nothing|only road markings|only the Highway Code]",
    "a warden’s arm raised straight up means [stop|go|turn right|speed up]",
    "you must not cross a [solid|broken|warning|dotted] centre line",
    "a warning line has [long dashes and short gaps|short dashes and long gaps|no gaps|only dots]",
    "you must not enter a yellow box junction unless [your exit is clear|the light is red|you are turning left|it is night]",
    "at a red light you must stop [behind the stop line|in the junction|on the zebra crossing|anywhere you like]",
    "when you turn at a green light you must give way to [pedestrians crossing|no one|cars behind you|parked cars]",
    "when traffic lights fail you should [slow down and be ready to give way|drive through fast|always go first|hoot and go]",
    ("when two lines run side by side, the line nearer to you applies", "when two lines run side by side, the broken line always applies"),
    ("a stop line shows where you must stop", "a stop line means you must always stop for three seconds even at green"),
]
WARDEN = [("raises one arm straight up", "Stop", "One arm raised straight up means stop for all traffic approaching."),
          ("holds one arm out to the side, facing you", "Stop", "Traffic facing the warden’s front or back must stop."),
          ("holds one arm out to the side, with his side towards you", "Go if the road is clear", "Traffic from the side may go."),
          ("beckons you on with his hand", "Go carefully in the direction he shows", "A beckoning hand means you may move on."),
          ("shows you a STOP paddle at road works", "Stop", "Always obey a warden or road worker with a STOP sign.")]


def warden(R, lv):
    pose, a, why = R.choice(WARDEN)
    lamp = R.choice(["", " The traffic light shows green.", " The traffic light shows red.", " There is a STOP sign on your road.", " You are on the main road."])
    w = pick3(R, ["Stop", "Go if the road is clear", "Follow the traffic light", "Go carefully in the direction he shows", "Hoot and go"], a)
    return item("A traffic warden is directing traffic at a junction. The warden %s.%s What should you do?" % (pose, lamp), a, w,
                "A warden’s signals override traffic lights and signs. %s" % why)


def amber_scene(R, lv):
    v = R.choice([30, 40, 50, 60, 70])
    d = R.choice([5, 10, 15, 20, 30, 40, 50, 60, 70])
    react, brake = stop_dist(v)
    stop = react + brake
    if abs(d - stop) < 4:
        return None
    can = d > stop
    a = "Stop, because I can stop safely" if can else "Go on, because I cannot stop safely"
    w = ["Stop, because I can stop safely", "Go on, because I cannot stop safely", "Speed up hard to get across", "Stop in the middle of the junction"]
    w = [x for x in w if x != a]
    return item("You are driving at %d km/h. The light turns amber when you are %d metres from the stop line. Your stopping distance is about %d metres. What should you do?"
                % (v, d, round(stop)), a, w,
                ("Your stopping distance (%d m) is shorter than the distance to the line (%d m). If you can stop safely, you must stop at amber." if can else
                 "Your stopping distance (%d m) is longer than the distance to the line (%d m). You cannot stop safely, so go on carefully.") % (round(stop), d))


ORDER = [("A traffic warden waves you on although the light is red", "Go, because the warden’s signal comes before the light"),
         ("The light is green, but a GIVE WAY sign stands at your road", "Follow the light, because traffic lights come before signs"),
         ("A road worker shows you a STOP paddle while the light is green", "Stop, because the worker’s signal comes before the light"),
         ("The light shows red and there is no traffic at all", "Wait for green, because a red light must always be obeyed"),
         ("A police officer signals you to pull over to the side", "Pull over safely where the officer shows")]


def order(R, lv):
    sit, a = R.choice(ORDER)
    w = pick3(R, [x[1] for x in ORDER] + ["Go, because I am on the bigger road", "Always wait for the warden to leave"], a)
    return item("%s. What should you do?" % sit, a, w,
                "The order is: signals from police and wardens, then traffic lights, then signs, then road markings and the general rules.")


def box(R, lv):
    sit, a = R.choice([("The light is green, but the road beyond the yellow box is blocked by queuing cars.", "Wait before the box until your exit is clear"),
                       ("The light is green and the road beyond the yellow box is clear.", "Drive through the box"),
                       ("You want to turn right, oncoming traffic is stopping you, and your exit road is clear.", "Wait in the box until it is safe to turn"),
                       ("The queue ahead stops just after the box, and your car would end up inside it.", "Wait before the box until your exit is clear")])
    w = pick3(R, ["Wait before the box until your exit is clear", "Drive through the box", "Wait in the box until it is safe to turn",
                  "Drive into the box so no one cuts in", "Hoot until the queue moves"], a)
    return item(sit + " What should you do?", a, w,
                "Do not enter a yellow box unless your exit is clear. You may wait in it only when you are turning and only oncoming traffic stops you.")


UNITS = [
    U("warning-signs", 1, "Warning signs: bends, junctions, level crossings and animals", "Warning signs",
      "FRSC driver’s licence test practice: warning signs for bends, junctions, slippery roads, children, animals, road works and level crossings. 1000 questions with answers.",
      "Red triangle: take extra care", "What plates under signs mean, how to react to animals on the road and how to cross a railway level crossing safely.",
      "Warning signs, plates under signs and the right reaction to danger",
      ["<b>Warning signs</b> are triangles with a red border. They do not forbid anything, but they ask you to <b>take extra care</b>.",
       "A <b>plate</b> with a distance tells you how far it is to the danger. Arrows on the plate show how long the stretch is.",
       "At a <b>level crossing</b>, stop when lights flash or barriers come down. Never stop on the rails."],
      [("You pass the cattle sign at 60 km/h. About how long is your stopping distance?",
        ["Thinking distance: 60 ÷ 3.6 ≈ 17 m", "Braking distance: (60 ÷ 10)² ÷ 2 = 18 m"], "About 35 metres")],
      ["Ignoring a sign because you cannot see the danger yet.", "Hooting at animals instead of slowing down.", "Driving onto a level crossing when there is no room beyond the rails."],
      [("Must I stop at a warning sign?", "No. A warning sign asks for extra care and, if needed, a lower speed."),
       ("Why is there a cattle sign at that place?", "Because herders often cross the road there with their animals. Slow down and be patient.")],
      dict(qa=W_QA, tf=W_TF, topic="warning signs"),
      [(14, ctx(Q.meaning(W_), GEN)), (10, ctx(Q.action(W_), GEN)), (8, ctx(Q.name(W_), GEN)), (12, Q.pick(W_, ALL)), (8, Q.odd_kind(W_, ALL)),
       (6, Q.pair(W_)), (8, ctx(hazard, WX)), (12, ctx(a_dist, GEN)), (10, ctx(animal, WX)), (12, ctx(rail, GEN))]),
    U("regulatory-and-mandatory-signs", 2, "Regulatory and mandatory signs: no entry, parking and roundabouts", "Regulatory signs",
      "FRSC driver’s licence test practice: speed limit, no entry, no parking and no stopping, no overtaking, turning bans, one-way roads and roundabouts. 1000 questions.",
      "Red ring forbids, blue circle orders", "Stopping or parking, what turning bans mean, how to drive round a roundabout and why speeding costs so much stopping distance.",
      "Prohibitory and mandatory signs, stopping and parking, roundabouts and speeding",
      ["<b>Circles with a red border</b> forbid something; <b>blue circles</b> tell you what you must do.",
       "At <b>no parking</b> you may stop briefly to pick up or set down; at <b>no stopping</b> you may not stop at all.",
       "Traffic goes round a <b>roundabout</b> anticlockwise. Give way to traffic already on it and signal right before you leave."],
      [("You drive at 58 km/h where the limit is 40 km/h. How long is your stopping distance?", ["58 ÷ 3.6 ≈ 16 m", "(58 ÷ 10)² ÷ 2 ≈ 17 m"], "About 33 metres, against about 19 metres at 40 km/h")],
      ["Stopping to drop someone off where there is a no stopping sign.", "Driving into a one-way road against the arrow.", "Signalling left when you leave a roundabout."],
      [("Who goes first at a roundabout?", "Traffic already on the roundabout, coming from your left. Enter only when there is a safe gap."),
       ("What happens if I am caught speeding?", "You can be fined and get penalty points on your licence. Speeding also makes your stopping distance much longer.")],
      dict(qa=R_QA, tf=R_TF, topic="regulatory and mandatory signs"),
      [(12, ctx(Q.meaning(R_ + M_), GEN)), (10, ctx(Q.action(R_ + M_), GEN)), (6, Q.name(R_ + M_)), (10, Q.pick(R_ + M_, ALL)), (5, Q.odd_kind(R_ + M_, ALL)),
       (5, Q.pair(R_ + M_)), (4, Q.group_of(ALL)), (4, Q.shape), (18, ctx(speed_scene, GEN)), (12, ctx(halt_scene, GEN)), (10, ctx(roundabout, GEN)),
       (12, ctx(turn_scene, GEN))]),
    U("give-way-stop-and-speed-limits", 3, "Give way, stop, zebra crossings and speed limits", "Give way and speed limits",
      "FRSC driver’s licence test practice: GIVE WAY and STOP signs, zebra crossings, one-way roads and the speed limits for cars, motorcycles and tankers. 1000 questions.",
      "50, 80 and 100 km/h for private cars", "Give way and stop at junctions, the speed limits on each type of road and what you must never do on an expressway.",
      "Give way and stop signs, informatory signs and speed limits",
      ["At <b>GIVE WAY</b> you let other traffic go first; at <b>STOP</b> you always stop at the line.",
       "Private cars: <b>50 km/h</b> in built-up areas, <b>80 km/h</b> on highways and <b>100 km/h</b> on expressways, unless signs show a lower limit.",
       "On an <b>expressway</b> you must not turn round, reverse or stop except in an emergency. Learners may not use it."],
      [("You are on a highway in a private car and see no speed signs. What is the limit?", ["Private cars on highways: 80 km/h"], "80 km/h")],
      ["Thinking the general limit on highways is 100 km/h.", "Rolling through a STOP sign because the road looks clear.", "Driving on an expressway with a learner’s permit."],
      [("Does a 50 km/h limit apply at night too?", "Yes. The limit does not change at night, and in the dark you may need to drive slower."),
       ("Are trucks allowed to go as fast as cars?", "No. Tankers and trailers are limited to 60 km/h, and commercial vehicles to 90 km/h on expressways.")],
      dict(qa=G_QA, tf=G_TF, topic="give way and speed limits"),
      [(10, ctx(Q.meaning(I_ + ["give-way", "stop"]), GEN)), (8, ctx(Q.action(I_ + ["give-way", "stop"]), GEN)), (6, Q.name(I_ + ["give-way", "stop"], ALL)),
       (10, Q.pick(I_ + ["give-way", "stop"], ALL)), (5, Q.odd_kind(I_, ALL)), (5, Q.shape), (14, ctx(zone_speed, GEN)), (10, ctx(sign_speed, GEN)),
       (14, ctx(expressway, GEN)), (18, ctx(priority, GEN))]),
    U("traffic-lights-wardens-and-road-markings", 4, "Traffic lights, traffic wardens and road markings", "Lights and markings",
      "FRSC driver’s licence test practice: red, amber and green lights, flashing amber, signals from traffic wardens, the order of precedence, centre lines and yellow box junctions. 1000 questions.",
      "Amber means stop if you safely can", "Amber and flashing amber, warden signals, which rule comes first, solid and broken lines and yellow boxes.",
      "Traffic lights, signals from wardens and police, and road markings",
      ["At <b>amber</b> you stop, unless you are so close that you cannot stop safely. At <b>flashing amber</b> go on with great care.",
       "The <b>order</b> is: wardens and police, then traffic lights, then signs, then road markings.",
       "Do not cross a <b>solid</b> centre line. Do not enter a <b>yellow box</b> unless your exit is clear."],
      [("The light is green, but a warden raises one arm straight up. What should you do?", ["A warden’s signal comes before the light", "One arm straight up means stop"], "Stop")],
      ["Speeding up at amber when you could stop safely.", "Crossing a solid line to overtake.", "Entering a yellow box when the road beyond it is blocked."],
      [("May I drive through on amber?", "Only if you are so close to the line that you cannot stop safely."),
       ("Who do I follow: the warden or the traffic light?", "The warden. Signals from wardens and police come before traffic lights and signs.")],
      dict(qa=L_QA, tf=L_TF, topic="lights and markings", w_roman=3, w_count=2),
      [(10, ctx(Q.line_name, GEN)), (12, ctx(Q.lights, GEN)), (14, ctx(Q.centre, GEN)),
       (16, ctx(warden, GEN)), (14, ctx(amber_scene, GEN)), (10, ctx(box, GEN)), (10, ctx(order, GEN))]),
]
