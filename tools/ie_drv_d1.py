# -*- coding: utf-8 -*-
"""Irish Driver Theory Test practice, part 1: road signs, traffic lights and road markings (drv.py ie road-signs)."""
import drv
import ie_drv_signs as S
import ie_drv_q as Q
from sci_common import item
from us_dmv import near

REG, WARN = S.keys("reg"), S.keys("warn")
INFO = S.keys("temp") + S.keys("info")
ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("ie", *a, **k)


# ================================================================ regulatory signs
REG_QA = [
    ("Where must you stop at a STOP sign?", "At the stop line, or if there is none, where you can see traffic on the major road",
     ["Just past the sign, in the middle of the junction", "Anywhere near the sign, as long as you slow down", "Only where other traffic is coming"],
     "Stop completely at the stop line. Then yield to traffic and pedestrians on the major road before you move off."),
    ("What must you do at a STOP sign when no other traffic is in sight?", "Come to a complete stop, then go when it is safe",
     ["Slow down and roll through, since no one is coming", "Sound your horn and keep going", "Stop only if it is dark"],
     "A STOP sign always means a complete stop, even if the road looks empty."),
    ("What must you do at a Yield (Géill Slí) sign?", "Slow down, stop if you need to, and yield to traffic on the major road",
     ["Always stop for at least three seconds, even if the road is empty", "Speed up so that traffic behind you does not slow down", "Sound your horn and drive out"],
     "A Yield sign means you must let traffic on the major road go first. You stop only if you need to."),
    ("What is written on an Irish Yield sign?", "YIELD and GÉILL SLÍ", ["STOP and STAD", "HALT and GÉILL", "SLOW and MALL"],
     "Yield signs in Ireland are bilingual: YIELD in English and GÉILL SLÍ in Irish."),
    ("What does a red ring around a number mean?", "The number is the speed limit in kilometres per hour",
     ["The number is the distance to the next town", "The number is the advised speed for a bend", "The number is the minimum speed"],
     "A speed limit sign shows the maximum legal speed. Drive slower when conditions are poor."),
    ("What does a white disc with five black diagonal lines mean?", "The default speed limit for that type of road applies",
     ["There is no speed limit on this road", "The road ahead is closed", "You must stop ahead"],
     "This is the rural speed limit sign. On rural local roads the default limit has been 60 km/h since 7 February 2025."),
    ("What is the default speed limit on a rural local road where you see the rural speed limit sign?", "60 km/h",
     ["80 km/h", "50 km/h", "100 km/h"], "The default limit on rural local roads was cut from 80 km/h to 60 km/h on 7 February 2025."),
    ("What is the default speed limit on a motorway?", "120 km/h", ["100 km/h", "130 km/h", "110 km/h"],
     "Unless signs show a lower limit, the motorway limit is 120 km/h."),
    ("What is the default speed limit on a regional road?", "80 km/h", ["60 km/h", "100 km/h", "50 km/h"],
     "Regional roads (with R numbers) have a default limit of 80 km/h unless signs show otherwise."),
    ("What do regulatory signs with a blue disc and a white symbol show?", "An instruction you must follow, such as keep left or turn left",
     ["A warning of a hazard ahead", "A motorway service area", "A tourist attraction"],
     "Blue discs give mandatory instructions. Red rings show limits and things that are not allowed."),
    ("What does a blue disc with a white arrow pointing down to the left mean?", "Keep left of the island or obstruction",
     ["Turn left at the next junction", "The road bends to the left", "Left lane closed ahead"],
     "The keep left sign tells you to pass on the left of a traffic island or other obstruction."),
    ("What does a red circle with a white horizontal bar mean?", "No entry", ["One-way street", "No parking", "Road closed for repairs"],
     "No Entry signs face traffic that would be going the wrong way, for example into a one-way street."),
    ("What does a red ring with a red diagonal line across a symbol mean?", "The action shown is not allowed",
     ["The action shown is advised", "The action shown is allowed only at night", "The road ahead is closed"],
     "A red ring and slash show a prohibition, such as no left turn, no right turn or no U-turn."),
    ("Who may use a with-flow bus lane during the times shown on the sign?", "Buses, taxis and cyclists",
     ["Any car with two or more people in it", "Any vehicle, if the lane is empty", "Only buses"],
     "During its hours a bus lane is reserved for buses, taxis and cyclists. Outside the hours shown, other traffic may use it."),
    ("When may you drive a car into a bus lane during its hours of operation?", "Only to cross it to turn into or out of a side road or entrance",
     ["Whenever the lane is empty", "To pass slow traffic on the left", "To drop off a passenger at the kerb"],
     "You may cross a bus lane during its hours only to get into or out of a side road, driveway or entrance."),
    ("What does a clearway sign mean during the times shown?", "You must not stop or park on the road, except in a traffic queue",
     ["You may stop for up to 5 minutes", "The road is clear of roadworks", "Only trucks may stop"],
     "Clearways keep busy roads moving at peak times. Do not stop at all during the times shown."),
    ("A school warden holds up a STOP sign. What must you do?", "Stop, and stay stopped until the warden lowers the sign",
     ["Slow down and drive around the children", "Stop, then go when the children pass your car", "Sound your horn to hurry them"],
     "A school warden's STOP sign has the same force as a STOP sign. Stay stopped until the warden lowers it."),
    ("At a level crossing, the red lights are flashing and the alarm is sounding, but you cannot see a train. What should you do?",
     "Stop and wait until the lights stop flashing", ["Cross carefully, since no train is visible", "Drive around the barrier", "Stop, then go if the train is far away"],
     "Flashing red lights at a level crossing mean stop. Another train may be coming even after one has passed."),
    ("Who may direct you to drive against a red light or a sign?", "A Garda or an authorised person directing traffic",
     ["Any pedestrian on the corner", "A bus driver waiting behind you", "Any driver who flashes their headlights"],
     "Directions from a Garda override signs and lights."),
    ("Who must you yield to when you enter a roundabout?", "Traffic coming from your right, already on the roundabout",
     ["Only vehicles entering on your left", "Nobody, if you got there first", "Only buses and trucks"],
     "At a roundabout, yield to traffic coming from your right and go around clockwise."),
    ("What does a sign with a white arrow on a blue rectangle (a one-way street sign) mean?", "Traffic on the road moves only in the direction of the arrow",
     ["You must turn in the direction of the arrow at the next corner", "There is only one lane ahead", "You are on the wrong road"],
     "On a one-way street all traffic goes in the same direction. Do not drive against the arrow."),
    ("Who must you yield to when you make a U-turn?", "All other traffic and pedestrians", ["Only vehicles coming from your right", "Only pedestrians", "Nobody, if you signal first"],
     "During a U-turn you must yield to everyone else on the road, and you must not do it where a No U-Turn sign is shown."),
    ("What does a mini-roundabout sign (a blue disc with three white arrows going clockwise) mean?", "Yield to traffic from your right and go around the central marking",
     ["Drive straight over the central marking", "Stop and wait for a green light", "Only buses may turn here"],
     "Treat a mini-roundabout like any roundabout: yield to traffic from your right and do not drive over the centre if you can avoid it."),
]
REG_TF = [
    "the STOP sign has [eight|six|five|four] sides",
    "the Yield sign is a red-bordered triangle that points [down|up|left|right]",
    "the Irish words on a Yield sign are [Géill Slí|Stad|Mall|Fan]",
    "at a STOP sign you must come to a [complete stop|rolling stop|stop only if traffic is coming|stop only at night]",
    "the default speed limit on a motorway is [120 km/h|100 km/h|130 km/h|110 km/h]",
    "the default speed limit on a regional road is [80 km/h|60 km/h|100 km/h|50 km/h]",
    "since 7 February 2025 the default speed limit on rural local roads is [60 km/h|80 km/h|50 km/h|100 km/h]",
    "the rural speed limit sign is a white disc with [five black diagonal lines|a red number|a blue arrow|a black cross]",
    "a red ring around a number shows the [maximum speed|minimum speed|advised speed for a bend|distance to the next town]",
    "a red ring with a red line across a symbol means the action is [not allowed|allowed|advised|ahead]",
    "a blue disc with a white symbol shows an instruction you [must follow|may ignore at night|should follow only in towns|follow only if you are a bus driver]",
    "a red circle with a white horizontal bar means [no entry|no parking|one-way street|road closed]",
    "during its hours, a with-flow bus lane may be used by buses, taxis and [cyclists|trucks|any car with a passenger|learner drivers]",
    "during its hours you may drive a car into a bus lane only to [cross it to turn into or out of a side road|pass slow traffic|park|wait for a passenger]",
    "a clearway sign means you must not [stop|turn left|overtake|use your headlights] during the times shown",
    "at a roundabout you must yield to traffic coming from your [right|left|behind you|nowhere]",
    "at a level crossing with flashing red lights you must [stop and wait until the lights stop flashing|slow down and cross quickly|stop only if you see a train|sound your horn and cross]",
    "directions from a Garda [override|do not change|are less important than|must be checked against] traffic signs and lights",
    "a school warden's STOP sign means you must [stop until the sign is lowered|slow down only|stop for three seconds|sound your horn]",
    "when you make a U-turn you must yield to [all other traffic|only traffic on your right|only pedestrians|nobody]",
    "the keep left sign is a [blue disc with a white arrow|red ring with a black arrow|yellow diamond|green rectangle]",
    "at a mini-roundabout you must yield to traffic coming from your [right|left|opposite direction|nowhere]",
]

BUS_SIGNS = [("07.00-10.00 MON-FRI", 7, 10, 5), ("07.00-19.00 MON-SAT", 7, 19, 6), ("16.00-19.00 MON-FRI", 16, 19, 5),
             ("07.00-10.00 16.00-19.00 MON-FRI", (7, 16), (10, 19), 5)]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def _in(h, m, a, b):
    t = h * 60 + m
    if isinstance(a, tuple):
        return any(x * 60 <= t < y * 60 for x, y in zip(a, b))
    return a * 60 <= t < b * 60


def bus_lane(R, lv):
    sg, a, b, nd = R.choice(BUS_SIGNS)
    d = R.randrange(7)
    h, m = R.randrange(6, 21), R.choice([0, 15, 30, 45])
    on = d < nd and _in(h, m, a, b)
    goal = R.choice(["drive along it for 500 metres to get past a queue", "drive along it to the next junction", "use it for a short way to save time"])
    ans = "No, not during its hours" if on else "Yes, because the bus lane is not in operation"
    w = [x for x in ["No, not during its hours", "Yes, because the bus lane is not in operation", "Yes, if no bus is in sight", "Only with hazard lights on"] if x != ans]
    why = ("The plate shows %s. On a %s at %02d.%02d the lane is %s." % (sg, DAYS[d], h, m, "in operation, so only buses, taxis and cyclists may use it" if on else
                                                                          "not in operation, so other traffic may use it"))
    return item("A bus lane sign shows <b>%s</b>. It is %s at %02d.%02d and you want to %s in your car. May you?" % (sg, DAYS[d], h, m, goal), ans, w, why)


def clearway(R, lv):
    sg, a, b, nd = R.choice([("07.00-10.00 16.00-19.00 MON-SAT", (7, 16), (10, 19), 6), ("07.00-10.00 MON-FRI", 7, 10, 5), ("16.00-19.00 MON-FRI", 16, 19, 5)])
    d = R.randrange(7)
    h, m = R.randrange(6, 21), R.choice([0, 20, 40])
    on = d < nd and _in(h, m, a, b)
    act = R.choice(["stop for two minutes to let a passenger out", "park to buy a newspaper", "stop to make a phone call"])
    ans = "No, you must not stop" if on else "Yes, the clearway is not in operation"
    w = [x for x in ["No, you must not stop", "Yes, the clearway is not in operation", "Yes, for up to 5 minutes", "Only with hazard lights on"] if x != ans]
    return item(S.one("clearway", 100) + "This clearway sign has a plate showing <b>%s</b>. It is %s at %02d.%02d. May you %s here?" % (sg, DAYS[d], h, m, act),
                ans, w, "During clearway hours you must not stop at all except in a traffic queue. Outside those hours the normal parking rules apply.")


def rural(R, lv):
    road = R.choice(["a narrow rural local road with grass in the middle", "a rural local road between farms", "a winding local road (boreen)"])
    form = R.randrange(3)
    if form == 0:
        return item(S.one("rural-limit", 110) + "You pass this sign on %s. What is the speed limit?" % road, "60 km/h",
                    ["80 km/h", "50 km/h", "100 km/h"], "This rural speed limit sign means the default limit applies. On rural local roads it has been 60 km/h since 7 February 2025.")
    if form == 1:
        return item(S.one("rural-limit", 110) + "You pass this sign on %s, which has sharp bends and no centre line. How fast should you drive?" % road,
                    "At a speed that lets you stop within the distance you can see to be clear, often well below 60 km/h",
                    ["At 60 km/h, because that is the limit", "At 80 km/h, the old limit for local roads", "As fast as you feel comfortable, because there is no limit"],
                    "The limit is a maximum. On narrow, bendy roads you must be able to stop within the distance you can see to be clear, especially at bends.")
    return item(S.one("rural-limit", 110) + "What does this sign tell you?", "The default speed limit for the type of road you are on applies",
                ["There is no speed limit on this road", "The national speed limit of 120 km/h applies", "You are leaving a built-up area and may speed up to 100 km/h"],
                "It is the rural speed limit sign. It does not show a number because the default limit depends on the type of road: 60 km/h on rural local roads.")


def warden(R, lv):
    sit = R.choice([("The warden is holding the STOP sign up and the children have just reached the far footpath.", "stay"),
                    ("The warden has lowered the sign and walked back to the footpath.", "go"),
                    ("The warden is standing on the footpath with the sign down, talking to a parent.", "go"),
                    ("The warden has stepped onto the road and raised the STOP sign.", "stop")])
    ans = {"stay": "Stay stopped until the warden lowers the sign", "go": "Go on carefully, watching for children",
           "stop": "Stop and wait until the warden lowers the sign"}[sit[1]]
    w = near(R, [x for x in ["Stay stopped until the warden lowers the sign", "Go on carefully, watching for children",
                              "Stop and wait until the warden lowers the sign", "Drive slowly around the warden", "Sound your horn and keep going"] if x != ans], ans)
    return item(S.one("school-warden", 100) + "You are approaching a school crossing. %s What should you do?" % sit[0], ans, w,
                "A school warden's STOP sign must be obeyed like a STOP sign. Once the sign is lowered, go on carefully: children may still be near the road.")


# ================================================================ warning signs
WARN_QA = [
    ("What does a yellow diamond-shaped sign usually mean?", "There is a hazard or change in the road ahead",
     ["You must stop ahead", "There is a service such as fuel ahead", "The speed limit changes ahead"],
     "Warning signs in Ireland are yellow diamonds with a black border. They tell you to slow down and look out for the hazard shown."),
    ("When are deer most likely to be on the road?", "At dawn and dusk", ["At midday", "Only in summer", "Only on motorways"],
     "Deer move most at dawn and dusk, and often in groups: if one crosses, others may follow."),
    ("An animal runs onto the road in front of you at speed. What is usually safest?", "Brake firmly in a straight line and do not swerve",
     ["Swerve sharply into the other lane", "Speed up to get past before it moves", "Swerve onto the grass verge"],
     "Swerving at speed can make you lose control or hit oncoming traffic. Brake firmly and keep the car straight."),
    ("What does a Road Liable to Flooding sign warn you about?", "The road may be covered by water after heavy rain",
     ["There is a swimming pool nearby", "The road is closed in winter", "There is a bridge over a river"],
     "If water is over the road, do not drive in unless you are sure it is shallow: it may be deeper and faster than it looks."),
    ("After driving through deep water, what should you do?", "Test your brakes gently, because wet brakes work less well",
     ["Drive fast to dry the engine", "Switch off the engine at once", "Pump the accelerator several times"],
     "Wet brakes may not work well. Drive slowly and press the brake gently a few times to dry them."),
    ("What does a sign showing a car falling off an edge into water warn you about?", "An unprotected quay, canal or river beside the road",
     ["A car wash ahead", "A ferry crossing", "A road liable to flooding"], "There is no barrier between the road and the water. Slow down and keep away from the edge."),
    ("What should you do where two lanes become one and the lane lines end?", "Merge in turn, letting one vehicle in at a time",
     ["Speed up so you are ahead when the lanes join", "Stop until the other lane is empty", "Use the hard shoulder to keep going"],
     "Where lanes merge, drivers should take turns. Use both lanes until the merge point, then let one vehicle in at a time."),
    ("What does a Steep Descent sign mean?", "A steep downhill slope is ahead; use a lower gear to control your speed",
     ["A steep uphill slope is ahead", "Trucks are not allowed", "The road surface is rough"],
     "On a steep downhill, use a lower gear so the engine helps slow the car and your brakes do not overheat."),
    ("What does a Dual Carriageway Ends sign mean?", "The central reservation ends and oncoming traffic will soon be on the same road as you",
     ["A dual carriageway starts ahead", "The road is closed ahead", "You must turn left"],
     "Where a dual carriageway ends, oncoming vehicles will be on the other side of a line, not a barrier. Keep left."),
    ("What does a Low Bridge sign showing 4.0 m mean?", "The bridge ahead is only 4.0 metres high",
     ["The road is 4.0 metres wide", "The next town is 4 km away", "The speed limit is 40 km/h"],
     "If your vehicle, with any load, is taller than the height shown, do not go under the bridge."),
    ("What does a Road Narrows sign mean?", "The road ahead gets narrower; slow down and keep well to the left",
     ["The road ahead gets wider", "Trucks must turn off", "Two lanes become three"], "Slow down and keep left so you can pass oncoming traffic safely."),
    ("What does a Level Crossing Ahead sign mean?", "A railway crossing is ahead; slow down and be ready to stop",
     ["A railway station is ahead", "The road goes under a railway bridge", "Trains must yield to you"],
     "Slow down, look and listen. Trains cannot stop quickly and always have priority."),
    ("What does a Slippery Road sign mean?", "The road can be slippery, especially when wet", ["The road has just been washed", "The road is closed in rain", "There is ice on the road now"],
     "Slow down when it is wet or icy and avoid sudden braking or steering."),
    ("What does a Two-Way Traffic sign mean?", "Traffic ahead moves in both directions on the same road", ["The road ahead is one way", "Two lanes merge ahead", "You may overtake ahead"],
     "It often appears where a one-way street or dual carriageway ends. Keep left."),
    ("Why should you slow down at the crest of a hill?", "You cannot see what is on the other side", ["It saves fuel", "It is always a school zone", "Overtaking is easier there"],
     "At the top of a hill you cannot see oncoming traffic or hazards. Never overtake near a crest."),
    ("A farmer is moving a herd of cattle along the road towards you. What should you do?", "Slow down or stop, and let the animals move past you",
     ["Sound your horn so they move faster", "Drive through the herd at a steady speed", "Flash your lights to scare them off the road"],
     "Stop or move very slowly and follow the farmer's signals. Noise and lights can make animals panic."),
    ("What does a School Children Ahead sign mean?", "Children may be on or near the road near a school",
     ["A school bus stop is ahead", "Only children may use the road", "A playground is closed"], "Slow down and watch for children, who may run onto the road."),
    ("What does a Ramps on Road sign warn you about?", "Speed ramps on the road ahead", ["A ramp onto a motorway", "A steep hill", "A ferry ramp"],
     "Slow down so you cross the ramps smoothly and keep control."),
    ("What does a Crosswinds sign warn you about?", "Strong winds may blow across the road", ["A wind farm is ahead", "The road is closed in storms", "Trucks may not stop"],
     "Strong side winds can push your car, especially on bridges and open roads. Slow down and hold the wheel firmly."),
    ("What does a Merging Traffic sign show?", "Traffic from another road joins your road ahead", ["Your lane ends ahead", "Two roads cross ahead", "You must turn off ahead"],
     "Watch for vehicles joining and help them merge safely."),
    ("What does a T-Junction sign warn you about?", "The road ends ahead and you must turn left or right", ["A crossroads ahead", "A side road on the left", "A roundabout ahead"],
     "Slow down and be ready to stop or yield at the end of the road."),
]
WARN_TF = [
    "warning signs in Ireland are usually [yellow diamonds|red circles|blue discs|green rectangles]",
    "deer are most likely to be on the road [at dawn and dusk|at midday|only in summer|only on motorways]",
    "if an animal runs in front of you at speed, it is usually safest to [brake firmly and not swerve|swerve sharply|speed up|turn off your headlights]",
    "if water is flowing over the road and you cannot tell how deep it is, you should [not drive through|drive through quickly|follow other cars through|drive through in neutral]",
    "after driving through deep water you should [test your brakes gently|drive fast to dry the engine|switch off the engine|pump the accelerator]",
    "where two lanes merge, drivers should [take turns, one vehicle at a time|race to get in front|stop and wait for an empty lane|use the hard shoulder]",
    "on a steep descent you should use a [lower gear|higher gear|neutral gear|reverse gear]",
    "a Low Bridge sign shows the [height of the bridge ahead|width of the road|speed limit|distance to the next town]",
    "a Dual Carriageway Ends sign means oncoming traffic will soon be [on the same road without a central reservation|on a separate road|stopped|in a bus lane]",
    "an Unprotected Quay sign warns that the road runs beside [open water with no barrier|a car wash|a ferry terminal|a railway]",
    "you should never overtake near the [crest of a hill|middle of a long straight with a clear view|start of a climbing lane|end of a roundabout exit]",
    "a School Children Ahead sign warns that [children may be on or near the road|only children may cross|the school is closed|a school bus is parked]",
    "a Slippery Road sign means you should [slow down and avoid sudden braking|speed up to get through|use full beam|stop on the hard shoulder]",
    "when a herd of cattle is on the road you should [slow down or stop and let them pass|sound your horn|drive through quickly|flash your lights]",
    "at a Level Crossing Ahead sign you should [slow down and be ready to stop|speed up to cross quickly|sound your horn and keep going|change lanes]",
    "a Road Narrows sign means you should slow down and keep well to the [left|right|middle|hard shoulder]",
    "a Crosswinds sign warns of [strong winds across the road|a wind farm|a closed bridge|a tunnel]",
    "a Ramps on Road sign warns of [speed ramps ahead|a motorway slip road|a steep hill|a ferry ramp]",
]

VEHS = [("your car", 1.5), ("your car with a roof box", 1.9), ("your car with bicycles on a roof rack", 2.2), ("a high-top van", 2.8),
        ("a camper van", 3.2), ("a horsebox", 3.4), ("a box van", 3.6), ("a double-deck bus", 4.4), ("a truck carrying hay bales", 4.6),
        ("a tractor with a loaded trailer", 4.1), ("a minibus", 2.6), ("a jeep towing a high caravan", 3.0)]


def low_bridge(R, lv):
    h = R.choice([2.7, 3.0, 3.2, 3.4, 3.6, 3.8, 4.0, 4.3, 4.5])
    v, vh = R.choice(VEHS)
    if abs(vh - h) < 0.15:
        return None
    ok = vh < h
    a = "Yes, it is lower than the bridge" if ok else "No, find another route"
    w = [x for x in ["Yes, it is lower than the bridge", "No, find another route", "Yes, if you drive slowly in the middle", "Only if no traffic is coming"] if x != a]
    svg = S.one("low-bridge", 100).replace("4.0 m", "%.1f m" % h)
    return item(svg + "A Low Bridge sign shows %.1f m. You are driving %s, which is %.1f m high. Should you drive under the bridge?" % (h, v, vh), a, w,
                "Compare the height of your vehicle, including any load, with the height on the sign: %.1f m %s %.1f m." % (vh, "is less than" if ok else "is not less than", h))


PLATES = [("Series of Dangerous Bends", "series-of-bends"), ("Slippery Road", "slippery"), ("Road Narrows", "road-narrows"), ("Ramps on Road", "ramps"),
          ("Cattle and Farm Animals", "cattle"), ("Deer or Wild Animals", "deer")]


def plate_time(R, lv):
    nm, k = R.choice(PLATES)
    km = R.choice([1, 2, 3, 4, 5, 6])
    v = R.choice([30, 40, 50, 60])
    t = km * 60 / v
    if t != int(t):
        return None
    t = int(t)
    w = sorted({x for x in (t * 2, max(1, t // 2), t + 3, km, v // 10) if x != t and x > 0})[:3]
    if len(w) < 3:
        return None
    return item(S.one(k, 100) + "This %s sign has a plate below it saying <b>for %d km</b>. If you drive at %d km/h, about how many minutes will you be in this stretch?" % (nm, km, v),
                "%d minute%s" % (t, "" if t == 1 else "s"), ["%d minute%s" % (x, "" if x == 1 else "s") for x in w],
                "At %d km/h you cover %d km in 60 minutes, so %d km takes %d × 60 ÷ %d = %d minutes. Stay alert for the hazard the whole way." % (v, v, km, km, v, t))


DAWN = [("at dawn on a forest road", True), ("at dusk near a woodland", True), ("at midday on a busy street in town", False),
        ("just after sunset in a deer area", True), ("at 6 am in autumn near a national park", True), ("at noon on a motorway with fencing", False)]


def deer_when(R, lv):
    when, risk = R.choice(DAWN)
    one_ = R.choice(["A deer has just run across the road in front of you.", "You see a deer at the side of the road.", "You see a Deer sign."])
    a = "Slow down, because more deer may follow" if risk or "just run" in one_ else "Stay alert, but deer are less likely here"
    if "just run" in one_:
        a = "Slow down, because more deer may follow"
    w = near(R, [x for x in ["Slow down, because more deer may follow", "Stay alert, but deer are less likely here", "Speed up to get past the area quickly",
                              "Flash your headlights and sound your horn continuously", "Swerve onto the verge to avoid the area"] if x != a], a)
    return item("You are driving %s. %s What should you do?" % (when, one_), a, w,
                "Deer are most active at dawn and dusk and often move in groups. If one crosses, slow down: others may follow.")


# ================================================================ roadworks and information
TEMP_QA = [
    ("A flagman holds up a STOP / GO sign showing STOP. What must you do?", "Stop and wait until the sign is turned to GO",
     ["Slow down and drive past carefully", "Stop, then go if no machines are moving", "Sound your horn so the worker moves"],
     "You must obey a flagman directing traffic. STOP means stop and wait; GO means go ahead slowly."),
    ("What does a temporary speed limit at roadworks mean when no workers can be seen?", "You must still keep to it until the end of the roadworks",
     ["You may drive at the normal limit if no one is working", "It is only advice", "It applies only to trucks"],
     "Temporary speed limits apply whenever they are displayed. There may be loose chippings, holes or hidden workers."),
    ("What colour are temporary roadworks signs?", "Orange", ["Blue", "Green", "Brown"],
     "Orange signs warn of temporary roadworks. Slow down and follow the temporary limits and directions."),
    ("What does a DIVERSION sign mean?", "The road ahead is closed and you must follow another route", ["The road is narrower ahead", "There is a car park ahead", "The motorway starts ahead"],
     "Follow the diversion signs until you are back on your route."),
    ("Why should you slow down on a road with loose chippings?", "Stones can be thrown up and the car can skid more easily",
     ["Chippings make the road stickier", "It helps the stones settle faster if you speed up", "Roads with chippings have no speed limit"],
     "Loose stones reduce grip and can break windscreens. Slow down and keep well back from the vehicle in front."),
    ("What colour are signs that show directions on motorways?", "Blue", ["Green", "White", "Brown"],
     "Motorway signs have white writing on a blue background."),
    ("What colour are direction signs on national roads?", "Green, with route numbers in a yellow box", ["Blue, with white route numbers", "White, with black writing", "Brown, with white writing"],
     "National roads (N roads) have green signs. The route number is shown in yellow."),
    ("What colour are direction signs on regional and local roads?", "White, with black writing", ["Green, with yellow numbers", "Blue, with white writing", "Brown, with white writing"],
     "Regional (R) and local roads have white signs with black writing."),
    ("What colour are signs that show tourist attractions?", "Brown", ["Blue", "Green", "Yellow"],
     "Brown signs with white writing show places of interest such as heritage sites and scenic routes."),
    ("What does the letter at the start of a route number, such as N or R, tell you?", "The type of road: M motorway, N national, R regional, L local",
     ["The county the road is in", "The speed limit on the road", "The number of lanes"],
     "Route numbers start with M for motorways, N for national roads, R for regional roads and L for local roads."),
    ("Who must not drive on a motorway?", "Learner permit holders", ["Drivers with a full licence held for less than five years", "Drivers of electric cars", "Drivers towing a light trailer"],
     "Learner drivers, pedestrians, cyclists and some slow vehicles are not allowed on motorways."),
    ("What does a Cul-de-Sac sign mean?", "The road is a dead end for vehicles", ["The road is one way", "Trucks may not use the road", "The road is closed for works"],
     "You can enter, but you will have to turn around to come back out."),
    ("Who may park in a disabled parking bay?", "Only drivers displaying a valid disabled parking permit",
     ["Anyone for up to 5 minutes", "Anyone with a passenger", "Only taxis"], "Disabled parking bays are only for vehicles that show a valid permit."),
    ("On a long journey, how often should you take a break?", "At least every two hours, and whenever you feel tired",
     ["Only when your fuel tank is empty", "Only at night", "Every six hours"], "Driver fatigue causes many crashes. Take a break at least every two hours."),
    ("A lane is closed ahead for roadworks. When should you move into the open lane?", "In good time and smoothly, merging in turn if traffic is heavy",
     ["At the very last moment, at full speed", "Only when a worker waves at you", "Never; drive along the closed lane"],
     "Signal and move over smoothly. If traffic is heavy, merge in turn with other drivers."),
    ("What should you do at temporary traffic lights at roadworks?", "Obey them exactly like ordinary traffic lights",
     ["Treat them as advice only", "Go through on red if nothing is coming", "Sound your horn and drive through"],
     "Temporary lights control one-way traffic past the works. Stop on red even if the road looks clear."),
]
TEMP_TF = [
    "when a flagman shows a STOP / GO sign turned to STOP you must [stop and wait|slow down and pass|turn around|sound your horn]",
    "a temporary speed limit at roadworks must be obeyed [whenever it is displayed|only when workers are visible|only during the day|only by trucks]",
    "temporary roadworks signs are [orange|blue|green|brown]",
    "motorway direction signs are [blue|green|white|brown]",
    "national road direction signs are [green|blue|white|brown]",
    "regional and local road direction signs are [white|green|blue|brown]",
    "brown signs show [tourist attractions|motorway exits|roadworks|warnings]",
    "a route number starting with R is a [regional road|ring road|railway road|restricted road]",
    "a route number starting with N is a [national road|new road|narrow road|northern road]",
    "learner permit holders must not drive on [motorways|regional roads|national roads|roads in towns]",
    "a Cul-de-Sac sign means the road is [a dead end for vehicles|one way|for buses only|closed for works]",
    "on a long drive you should take a break at least every [two hours|six hours|ten hours|day]",
    "loose chippings on the road mean you should [slow down and keep well back|speed up to get through|drive close behind the car ahead|brake hard]",
    "a disabled parking bay is only for vehicles that display a [valid disabled parking permit|learner plate|taxi sign|tourist pass]",
    "distances on Irish road signs are shown in [kilometres|metres only|minutes|hours]",
    "a DIVERSION sign means you must [follow another route|stop|reverse|use the hard shoulder]",
]

# ================================================================ lights and road markings
MARK_QA = [
    ("What must you do at a steady red traffic light?", "Stop behind the stop line and wait for green",
     ["Stop, then turn left if the way is clear", "Slow down and go if no one is coming", "Stop, then go after three seconds"],
     "In Ireland you must not turn on a red light unless a green filter arrow shows your direction."),
    ("What does a steady amber traffic light mean?", "Stop, unless you are so close that stopping might cause a collision",
     ["Speed up to get through before it turns red", "Go if no one is coming", "Stop only if a Garda is there"],
     "Amber means the same as red, except when you are so close to the stop line that stopping could cause a collision."),
    ("What comes after the green light at ordinary Irish traffic lights?", "Amber", ["Red and amber together", "Flashing green", "Red"],
     "The sequence is green, amber, red, then green again."),
    ("The main light is red but a green filter arrow pointing left is lit. What may you do?", "Turn left, if the way is clear",
     ["Go straight ahead", "Turn right", "Nothing, until the main light turns green"],
     "A green filter arrow lets traffic go in the direction of the arrow even while the main light is red."),
    ("The traffic lights at a junction are not working. What should you do?", "Treat it as an unmarked junction and go with great care",
     ["Drive through, since no light tells you to stop", "Stop and wait until the lights work again", "Yield only to trucks"],
     "If the lights are out, slow down, look all around and proceed with great care."),
    ("You are turning right at a green light. Who must you yield to?", "Oncoming traffic going straight or turning left, and pedestrians crossing the road you enter",
     ["No one, because the light is green", "Only vehicles behind you", "Only buses"],
     "When turning right you must yield to oncoming traffic and to pedestrians."),
    ("What does a flashing amber light at a pelican crossing mean?", "Yield to anyone on the crossing, then go if it is clear",
     ["Stop and wait for a green light", "Speed up before the light turns red", "The crossing is closed"],
     "During the flashing amber, pedestrians still on the crossing have priority. If it is clear, you may go on carefully."),
    ("What marks a zebra crossing?", "Black and white stripes on the road and flashing amber beacons on poles",
     ["Red stripes and a stop sign", "Yellow zig-zags only", "A green man light"],
     "A zebra crossing has black and white stripes and flashing amber beacons. Yield to pedestrians who have stepped onto it."),
    ("A pedestrian has stepped onto a zebra crossing in front of you. What must you do?", "Stop and let the pedestrian cross",
     ["Drive through, since they are not in your lane yet", "Sound your horn and keep going", "Speed up to pass before they reach your side"],
     "You must yield to pedestrians on a zebra crossing."),
    ("What is a toucan crossing?", "A signal-controlled crossing that pedestrians and cyclists can use together",
     ["A crossing only for horses", "A crossing for buses", "A crossing with no lights"],
     "At toucan crossings, cyclists may ride across with pedestrians when the green signal shows."),
    ("Should you overtake a vehicle that has stopped at a pedestrian crossing?", "No, stop behind it; a pedestrian may be hidden in front of it",
     ["Yes, if you drive slowly", "Yes, if you sound your horn", "Yes, if no one is in your lane"],
     "You must not overtake on the approach to a pedestrian crossing. The other driver has probably stopped for someone you cannot see."),
    ("What do zig-zag white lines on each side of a pedestrian crossing mean?", "No parking and no overtaking in that area",
     ["Parking for 10 minutes", "A cycle lane", "A bus stop"], "Zig-zag lines keep the crossing area clear so that drivers and pedestrians can see each other."),
    ("What does a single continuous white line along the centre of the road mean?", "You must not cross or straddle it",
     ["You may cross it to overtake when it is safe", "It marks a cycle lane", "It is a parking line"],
     "A continuous white centre line means do not cross it, except in an emergency or to get into or out of a side road or premises."),
    ("Double white lines have a broken line on your side and a continuous line on the other side. May you overtake?", "Yes, if it is safe and you can finish before the continuous line",
     ["No, never", "Only if the other driver agrees", "Only at night"],
     "You may cross double white lines from the broken-line side when it is safe, as long as you can complete the overtaking before a continuous line on your side."),
    ("What does a yellow box junction (criss-cross yellow lines) mean?", "Do not enter it unless your exit is clear",
     ["You may stop in it if traffic is queued", "It is a parking area", "Only buses may cross it"],
     "Do not enter a yellow box unless you can drive out of it without stopping. You may wait in it to turn right if only oncoming traffic or right-turning vehicles block you."),
    ("What does a single yellow line along the edge of the road mean?", "No parking during the times shown on a nearby plate",
     ["No parking at any time", "A bus lane", "A cycle track"],
     "A single yellow line restricts parking during the hours on the plate. Double yellow lines mean no parking at any time."),
    ("What do double yellow lines along the edge of the road mean?", "No parking at any time", ["Parking for up to one hour", "No parking during the day only", "A loading bay"],
     "Do not park on double yellow lines at any time."),
    ("What does a continuous yellow line marking the edge of a national road show?", "The edge of the carriageway, often with a hard shoulder beyond it",
     ["A no-overtaking line", "A bus lane", "A parking area"], "The yellow edge line separates the driving lane from the hard shoulder."),
    ("What is a stop line?", "A continuous white line across the road where you must stop at a STOP sign or a red light",
     ["A broken line where you may pass", "A line marking a cycle lane", "A line where you park"],
     "When a sign or light tells you to stop, stop behind the stop line."),
    ("What does a broken white line across the road at a junction (with a Yield sign) mean?", "It is a yield line: yield to traffic on the major road",
     ["You must always stop", "It is a parking line", "You may not turn"], "Yield lines show where to wait if you must yield to traffic on the major road."),
    ("What do hatched markings with a continuous border mean?", "You must not drive on them except in an emergency",
     ["You may use them to overtake", "You may park on them", "They mark a bus stop"],
     "Hatched areas with a continuous white border must not be entered except in an emergency. With a broken border, avoid them unless it is safe and necessary."),
    ("What does a cycle lane with a continuous white line mean during its hours?", "Motor vehicles must not enter or park in it",
     ["Cars may use it if it is empty", "It is a bus lane", "Cars may park in it for 10 minutes"],
     "A continuous line shows a mandatory cycle lane. Do not drive or park in it during its hours."),
]
MARK_TF = [
    "in Ireland you may turn left on a red light [only when a green filter arrow shows left|whenever no one is coming|after dark|after stopping for three seconds]",
    "a steady amber light means you must stop [unless you are so close that stopping might cause a collision|only if a Garda is near|never|only at night]",
    "the order of Irish traffic lights at a junction is green, amber, then [red|green|flashing amber|red and amber]",
    "at a pelican crossing, the light shown to drivers after red is a [flashing amber light|steady green light|red and amber light|green arrow]",
    "if traffic lights are not working, you should [proceed with great care as at an unmarked junction|drive through at normal speed|stop and wait until they work|sound your horn]",
    "when you turn right at a green light, you must yield to [oncoming traffic|nobody|vehicles behind you|parked cars]",
    "a zebra crossing has black and white stripes and [flashing amber beacons|red lights|a stop sign|green arrows]",
    "a toucan crossing is used by pedestrians and [cyclists|horses|buses|trams]",
    "zig-zag lines at a pedestrian crossing mean [no parking and no overtaking|parking for 5 minutes|a cycle lane|a bus stop]",
    "a single continuous white centre line means you must not [cross or straddle it|use your headlights|slow down|turn left]",
    "you may cross double white lines from the side with the [broken line|continuous line|yellow line|zig-zag line]",
    "you must not enter a yellow box junction unless [your exit is clear|you are turning left|it is after dark|you sound your horn]",
    "double yellow lines at the edge of the road mean [no parking at any time|parking for one hour|a loading bay|a cycle lane]",
    "a single yellow line means no parking [during the times shown on a plate|at any time|on Sundays only|for trucks only]",
    "a continuous white line across your lane at a STOP sign or red light is a [stop line|yield line|centre line|edge line]",
    "a broken white line across the road at a Yield sign is a [yield line|stop line|lane line|centre line]",
    "hatched markings with a continuous border must not be entered except [in an emergency|to overtake|to park|to turn left]",
    "a cycle lane with a continuous white line must not be entered by [motor vehicles during its hours|cyclists|pedestrians crossing|buses at night]",
    "you must yield to a pedestrian who has stepped onto a [zebra crossing|footpath far from the road|shop doorway|bus]",
]


STOPD = {30: 15, 40: 22, 50: 31, 60: 40, 70: 52, 80: 65, 90: 80, 100: 96}


def amber(R, lv):
    v = R.choice(list(STOPD))
    sd = STOPD[v]
    d = R.choice([x for x in (5, 8, 10, 15, 20, 25, 30, 40, 50, 60, 70, 80, 100, 120) if abs(x - sd) >= 4])
    ok_stop = d > sd
    a = "Stop at the stop line" if ok_stop else "Go on with care, because you cannot stop safely before the line"
    w = [x for x in ["Stop at the stop line", "Go on with care, because you cannot stop safely before the line", "Speed up to beat the red light",
                     "Brake hard and stop past the line in the junction"] if x != a]
    return item(S.light_svg([None, "on", None]) + "You are driving at %d km/h and the light turns amber when you are %d metres from the stop line. "
                "Assume your stopping distance at this speed is about %d metres. What should you do?" % (v, d, sd), a, w,
                "Amber means stop, unless you are so close that stopping might cause a collision. Here you %s (%d m %s %d m)."
                % ("can stop in time" if ok_stop else "cannot stop in time", d, "is more than" if ok_stop else "is not more than", sd))


YL = [("08.00-18.30 MON-SAT", 8, 18.5, 6), ("07.00-19.00 MON-FRI", 7, 19, 5), ("09.00-17.00 MON-SAT", 9, 17, 6), ("08.00-20.00 MON-SUN", 8, 20, 7)]


def yellow_line(R, lv):
    sg, a, b, nd = R.choice(YL)
    d = R.randrange(7)
    h, m = R.randrange(6, 22), R.choice([0, 15, 30, 45])
    t = h + m / 60.0
    on = d < nd and a <= t < b
    ans = "No, not during those times" if on else "Yes, the restriction does not apply now"
    w = [x for x in ["No, not during those times", "Yes, the restriction does not apply now", "Yes, for up to 10 minutes", "Only with hazard lights on"] if x != ans]
    return item("There is a single yellow line at the kerb and a plate showing <b>%s</b>. It is %s at %02d.%02d. May you park there?" % (sg, DAYS[d], h, m), ans, w,
                "A single yellow line means no parking during the times on the plate. Double yellow lines would mean no parking at any time.")


FILTER = [("left", "turn left"), ("right", "turn right")]


def filter_q(R, lv):
    arrow, _ = R.choice(FILTER)
    want = R.choice(["turn left", "turn right", "go straight ahead"])
    who = R.choice(["No one is in your way.", "The road you want is clear.", "Nothing is coming."])
    ok = want == "turn " + arrow
    a = "Yes, in the direction of the arrow" if ok else "No, wait for the main light to turn green"
    w = [x for x in ["Yes, in the direction of the arrow", "No, wait for the main light to turn green", "Yes, any direction is allowed", "Only after sounding your horn"] if x != a]
    return item(S.light_svg(["on", None, arrow]) + "The main light is red and a green filter arrow pointing %s is lit. You want to %s. %s May you go?" % (arrow, want, who),
                a, w, "A green filter arrow allows traffic to go only in the direction of the arrow, even while the main light is red.")


BOX = [("Your exit on the far side is clear and you are going straight.", True, "You may cross because you can drive out of the box without stopping."),
       ("Traffic is queued on the far side and you would have to stop in the box.", False, "Do not enter: you would block the junction for cross traffic."),
       ("You want to turn right, your exit road is clear, and only oncoming traffic is stopping you from turning.", True,
        "You may enter and wait in the box to turn right when only oncoming traffic blocks your turn."),
       ("You want to turn left, but the side road is blocked by a queue of cars.", False, "Wait outside the box until your exit is clear."),
       ("The lights are green, but there is room for only half your car beyond the box.", False, "You must be able to clear the box completely; wait until there is room."),
       ("You want to turn right, and a car ahead of you in the box is also waiting to turn right because of oncoming traffic; your exit is clear.", True,
        "You may wait in the box to turn right when you are held up only by oncoming traffic or other vehicles waiting to turn right.")]


def box(R, lv):
    sit, ok, why = R.choice(BOX)
    a = "Yes, you may enter the box" if ok else "No, wait before the box"
    w = [x for x in ["Yes, you may enter the box", "No, wait before the box", "Yes, if you sound your horn", "Only if a bus is behind you"] if x != a]
    return item("You are at a yellow box junction. %s May you drive into the box?" % sit, a, w, why)


CROSS = [
    ("a zebra crossing", "A woman has stepped onto the crossing from the far footpath.", "stop",
     "You must yield to pedestrians who have stepped onto a zebra crossing."),
    ("a zebra crossing", "A man is standing on the footpath next to the crossing, looking at his phone, facing away from the road.", "slow",
     "No one is on the crossing, but people near it may step out. Slow down and be ready to stop."),
    ("a zebra crossing", "A car in the lane next to you has stopped at the crossing.", "stopbehind",
     "Do not overtake a vehicle that has stopped at a pedestrian crossing; a pedestrian may be hidden in front of it."),
    ("a zebra crossing", "Traffic is queued and you would have to stop on the crossing.", "wait",
     "Do not drive onto a crossing if you would have to stop on it. Wait before the crossing until there is room."),
    ("a pelican crossing showing flashing amber to drivers", "An elderly man is still crossing in front of you.", "stop",
     "During the flashing amber, yield to anyone still on the crossing."),
    ("a pelican crossing showing flashing amber to drivers", "The crossing is completely clear.", "go",
     "During the flashing amber you may go on if no one is on the crossing."),
    ("a pelican crossing showing a steady red light to drivers", "No one seems to be on the crossing.", "waitred",
     "A steady red light means stop, even if the crossing looks clear."),
    ("a junction where your light is green", "A girl is crossing the road you are turning into.", "stop",
     "When you turn, yield to pedestrians crossing the road you are entering, even if your light is green."),
]
CANS = {"stop": "Stop and let the pedestrian cross", "slow": "Slow down and be ready to stop",
        "stopbehind": "Stop behind the car; do not overtake it", "wait": "Wait before the crossing until there is room",
        "go": "Go on carefully, since the crossing is clear", "waitred": "Stop and wait for the lights to change"}


def crossing(R, lv):
    where, sit, k, why = R.choice(CROSS)
    a = CANS[k]
    w = [v for x, v in CANS.items() if v != a] + ["Sound your horn and drive through"]
    w = near(R, w, a)
    return item("You are coming to %s. %s What should you do?" % (where, sit), a, w, why)


LANE_SIT = [("a with-flow bus lane during its hours, marked with a continuous white line", "drive along it to pass a queue", False,
             "During its hours only buses, taxis and cyclists may use the bus lane."),
            ("a with-flow bus lane during its hours, marked with a broken white line", "cross it to turn left into a side road", True,
             "You may cross a bus lane where the line is broken to get into or out of a side road or entrance."),
            ("a bus lane outside the hours shown on its sign", "drive along it", True, "Outside its hours a with-flow bus lane may be used by other traffic."),
            ("a cycle lane marked with a continuous white line, during its hours", "park in it for two minutes", False,
             "You must not drive or park in a mandatory cycle lane during its hours."),
            ("a cycle lane marked with a broken white line", "cross it to turn into a driveway", True,
             "You may cross an advisory cycle lane, with a broken line, when it is safe, yielding to cyclists."),
            ("hatched markings with a continuous white border in the middle of the road", "drive over them to overtake", False,
             "Do not enter hatched markings with a continuous border except in an emergency."),
            ("a hard shoulder on a motorway", "drive along it to get past a traffic jam", False,
             "On a motorway the hard shoulder is for emergencies only."),
            ("a hard shoulder on a national road", "move into it briefly to let a faster vehicle overtake, when it is safe and clear of cyclists and pedestrians", True,
             "On some national roads you may use the hard shoulder briefly to let faster traffic pass, if it is safe and no one is using it. This is never allowed on a motorway."),
            ("double yellow lines at the kerb", "park there for five minutes", False, "Double yellow lines mean no parking at any time."),
            ("a single yellow line with a plate showing 08.00-18.30 MON-SAT, on a Sunday afternoon", "park there", True,
             "The restriction applies only during the times on the plate, so you may park there on a Sunday.")]


def lane_use(R, lv):
    where, act, ok, why = R.choice(LANE_SIT)
    a = "Yes, if it is safe" if ok else "No"
    w = [x for x in ["Yes, if it is safe", "No", "Only with your hazard lights on", "Only if you are in a hurry"] if x != a]
    return item("The road has %s. May you %s?" % (where, act), a, w, why)


UNITS = [
    U("regulatory-signs", 1, "Regulatory Signs: Stop, Yield, Speed Limits and Bus Lanes", "Regulatory Signs",
      "Irish Driver Theory Test practice on regulatory signs: Stop and Yield (Géill Slí), speed limits and the rural speed limit sign, blue mandatory signs, bus lanes, clearways and school wardens, with answers.",
      "Red ring: limit or ban. Blue disc: must do", "Stop and Yield, 120/100/80/60 km/h, the rural speed limit sign, keep left and mini-roundabouts, bus lanes, clearways and school wardens.",
      "Regulatory signs: signs that give road rules you must obey",
      ["Stop at the <b>stop line</b> and yield to traffic on the major road. At a <b>Yield (Géill Slí)</b> sign, stop only if you need to.",
       "A <b>red ring</b> shows a limit or ban; a <b>blue disc</b> gives an instruction you must follow. Default limits: <b>120</b> motorway, <b>100</b> national, <b>80</b> regional, <b>60 km/h</b> rural local roads.",
       "During its hours a <b>bus lane</b> is for buses, taxis and cyclists. Cross it only to turn into or out of a side road."],
      [("You pass the rural speed limit sign on a narrow local road. What is the limit?",
        ["The sign means the default limit applies", "Rural local roads: 60 km/h since February 2025"], "60 km/h")],
      ["Rolling through a STOP sign without a complete stop.", "Thinking the rural speed limit sign means there is no limit.", "Driving along a bus lane during its hours."],
      [("How many questions are on the Irish Driver Theory Test?", "The car (BW) test has 40 multiple-choice questions in 45 minutes, and you need 35 correct to pass."),
       ("Which book do the questions come from?", "The Rules of the Road from the Road Safety Authority (RSA). Questions here follow its rules for car drivers.")],
      dict(qa=REG_QA, tf=REG_TF, topic="regulatory signs"),
      [(16, Q.meaning(REG)), (10, Q.action(REG)), (8, Q.name(REG)), (5, Q.group_of(ALL)), (12, Q.pick(REG, ALL, 6)),
       (4, Q.odd_kind(REG, ALL)), (8, Q.pair(REG)), (14, Q.speed), (8, Q.shape), (14, bus_lane), (10, clearway), (8, rural), (6, warden)]),
    U("warning-signs", 2, "Warning Signs: Bends, Junctions, Animals, Floods and Hazards", "Warning Signs",
      "Irish Driver Theory Test practice on warning signs: dangerous bends and junctions, deer and cattle, flooding and unprotected quays, steep descents, low bridges, level crossings and merging, with answers.",
      "Yellow diamonds warn of hazards ahead", "Bends and junctions, deer at dawn and dusk, cattle and sheep, flooding, unprotected quays, steep descents, low bridges, level crossings and merging.",
      "Warning signs: hazards and changes in the road ahead",
      ["Warning signs are <b>yellow diamonds</b>. Slow down and be ready for the hazard shown.",
       "Watch for deer at <b>dawn and dusk</b>, and for cattle and sheep on rural roads. If an animal runs out, <b>brake firmly and do not swerve</b>.",
       "If water covers the road and you cannot tell how deep it is, <b>do not drive through</b>. Afterwards, <b>test your brakes</b>."],
      [("You see a Series of Dangerous Bends sign on a wet rural road. What should you do?",
        ["Bends ahead: slow down before them", "Wet road: you need more distance to stop"], "Slow down before the first bend and keep left")],
      ["Braking hard in the middle of a bend instead of before it.", "Swerving sharply to miss an animal.", "Driving into floodwater because it looks shallow."],
      [("What should I do if I hit an animal on the road?", "Stop safely, switch on your hazard warning lights, check for injuries and call 112 or 999 if anyone is hurt or the road is blocked."),
       ("Why do some warning signs have a plate underneath?", "The plate adds detail, such as a distance or the length of road the hazard covers.")],
      dict(qa=WARN_QA, tf=WARN_TF, topic="warning signs"),
      [(16, Q.meaning(WARN)), (10, Q.action(WARN)), (8, Q.name(WARN)), (5, Q.group_of(ALL)), (12, Q.pick(WARN, ALL, 6)),
       (4, Q.odd_kind(WARN, ALL)), (8, Q.pair(WARN)), (8, Q.shape), (24, low_bridge), (14, plate_time), (8, deer_when)]),
    U("roadworks-and-information-signs", 3, "Roadworks, Direction and Information Signs", "Roadworks and Information Signs",
      "Irish Driver Theory Test practice on roadworks signs, flagmen and temporary lights, diversions, motorway, national, regional and tourist signs, route numbers and distances, with answers.",
      "Obey temporary limits whenever they are shown", "Temporary speed limits, STOP / GO signs, temporary lights, lane closures and diversions, blue, green, white and brown signs, M, N, R and L routes.",
      "Temporary roadworks signs and direction and information signs",
      ["Obey a flagman's <b>STOP / GO</b> sign and temporary lights. Temporary speed limits apply <b>whenever they are displayed</b>.",
       "<b>Blue</b> = motorways, <b>green</b> = national roads, <b>white</b> = regional and local roads, <b>brown</b> = tourist attractions, <b>orange</b> = roadworks.",
       "Route numbers: <b>M</b> motorway, <b>N</b> national, <b>R</b> regional, <b>L</b> local. Distances are in <b>kilometres</b>."],
      [("A green sign shows Galway 48 km. You drive at a steady 96 km/h. How long will it take?",
        ["96 km/h = 96 km in 60 minutes", "48 km is half of 96 km"], "About 30 minutes")],
      ["Speeding up in roadworks because no workers are visible.", "Waiting until the last moment to merge at a lane closure.", "Mixing up blue motorway signs and green national road signs."],
      [("Why are there temporary limits when no one is working?", "The road may still have loose chippings, holes, narrow lanes or barriers close to the traffic."),
       ("Can learner drivers use motorways?", "No. Learner permit holders must not drive on motorways.")],
      dict(qa=TEMP_QA, tf=TEMP_TF, topic="roadworks and information signs"),
      [(14, Q.meaning(INFO)), (9, Q.action(INFO)), (7, Q.name(INFO)), (5, Q.group_of(ALL)), (10, Q.pick(INFO, ALL, 8)),
       (5, Q.odd_kind(INFO, ALL)), (8, Q.pair(INFO, 8)), (6, Q.shape), (28, Q.distance), (8, Q.need), (12, Q.work)]),
    U("traffic-lights-and-road-markings", 4, "Traffic Lights, Pedestrian Crossings and Road Markings", "Traffic Lights and Road Markings",
      "Irish Driver Theory Test practice on traffic lights and filter arrows, lights that are out, zebra, pelican and toucan crossings, white centre lines, yellow box junctions, yellow lines and bus and cycle lanes, with answers.",
      "No turning on red without a green filter arrow", "Lights and filter arrows, flashing amber at pelican crossings, zebra crossings, white centre lines, yellow box junctions and yellow lines.",
      "Traffic lights, pedestrian crossings and road markings",
      ["Irish lights go <b>green, amber, red</b>. Do not turn on red unless a <b>green filter arrow</b> shows your direction. Turning right on green, <b>yield to oncoming traffic</b>.",
       "At a pelican crossing, <b>flashing amber</b> means yield to anyone on the crossing. At a zebra crossing, yield to pedestrians who have stepped onto it.",
       "Do not cross a <b>continuous white line</b> on your side. Do not enter a <b>yellow box</b> unless your exit is clear. Double yellow lines: <b>no parking at any time</b>."],
      [("Your light is green and you want to turn right. An oncoming car is going straight and a pedestrian is crossing the road you want to enter. What do you do?",
        ["Yield to the oncoming car", "Yield to the pedestrian", "Turn when both are clear"], "Wait, then turn when the car and the pedestrian have passed")],
      ["Turning left on a red light.", "Speeding up on an amber light.", "Stopping in a yellow box junction in a queue."],
      [("Can I turn left on a red light in Ireland?", "No. You may turn only when a green light or a green filter arrow for your direction shows, and then yield to pedestrians."),
       ("What should I do if the traffic lights are out?", "Slow down, treat the junction as unmarked and proceed with great care, yielding to traffic as you would at a junction without signs.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="traffic lights and road markings"),
      [(16, Q.signal_q), (40, Q.scene), (14, Q.ped_light), (16, Q.centre), (6, Q.lane_arrow), (40, Q.lane_pic), (6, Q.light_next), (16, box), (24, lane_use), (16, crossing), (24, amber), (12, yellow_line), (10, filter_q)]),
]
