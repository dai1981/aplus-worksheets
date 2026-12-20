# -*- coding: utf-8 -*-
"""South African K53 learner's licence test practice, part 1: road signs, robots and road markings (drv.py za road-signs)."""
import drv
import za_drv_signs as S
import za_drv_q as Q
from sci_common import item
from us_dmv import near, cap

REG, WARN = S.keys("reg"), S.keys("warn")
INFO = S.keys("temp") + S.keys("info")
ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("za", *a, **k)


ORD = ["first", "second", "third", "fourth"]

# ================================================================ regulatory signs
REG_QA = [
    ("Where must you stop at a STOP sign?", "At the stop line, or if there is none, before you enter the intersection",
     ["Just past the sign, in the middle of the intersection", "Anywhere near the sign, as long as you slow down", "Only where other traffic is coming"],
     "Stop completely at the stop line. Then go only when it is safe and you do not obstruct traffic that has right of way."),
    ("What must you do at a STOP sign when no other traffic is in sight?", "Come to a complete stop, then go when it is safe",
     ["Slow down and roll through, since no one is coming", "Sound your hooter and keep going", "Stop only if it is dark"],
     "A STOP sign always means a complete stop, even if the road looks empty."),
    ("What must you do at a YIELD sign?", "Slow down, stop if you need to, and yield to traffic on the road you are entering",
     ["Always stop for at least five seconds, even if the road is empty", "Speed up so that traffic behind you does not slow down", "Flash your headlights and drive out"],
     "A yield sign means other traffic goes first. You stop only if you need to."),
    ("At a 4-way stop, who may go first?", "The vehicle that stopped first", ["The biggest vehicle", "The vehicle turning left", "The vehicle on the busiest road"],
     "At a 4-way stop, every vehicle must stop, and vehicles go in the order in which they stopped."),
    ("What does a red ring with a number inside it mean?", "The maximum speed allowed", ["The minimum speed allowed", "The distance to the next town", "The number of the route"],
     "A red ring with a number is a speed limit sign. It is the highest legal speed in good conditions."),
    ("What does a red ring with a red diagonal line across a symbol mean?", "The action shown is prohibited", ["The action shown is compulsory",
     "The action shown is recommended", "The road ahead is closed for repairs"], "A red slash over a symbol is a prohibition sign: you must not do what the symbol shows."),
    ("What does a red ring with a black arrow and no slash tell you?", "It is a command: you must go the way the arrow shows",
     ["It warns of a sharp curve", "It shows the way to a tourist attraction", "It is only a suggestion for slow vehicles"],
     "Command signs tell you what you must do, such as keep left, turn left or proceed straight only."),
    ("What does a red disc with a white horizontal bar mean?", "No entry for vehicles from this direction", ["One-way road ahead", "Road closed for roadworks only at night", "Parking for buses only"],
     "The No Entry sign is placed at the end of a one-way road. Driving in would take you against the traffic."),
    ("What does the No Overtaking sign (two cars in a red ring) mean?", "You must not overtake other motor vehicles", ["You may overtake only on the left",
     "You may overtake only slow-moving trucks", "You must keep at least two cars' length behind"], "Stay behind the vehicle in front until the restriction ends."),
    ("You see a Parking Prohibited sign (a P with a red slash). What may you still do there?", "Stop briefly to pick up or set down passengers",
     ["Park for up to 30 minutes", "Park if you leave your hazard lights on", "Park at night only"],
     "Parking is not allowed, but you may stop briefly to pick up or set down passengers or goods."),
    ("What does a reserved lane sign with a bus symbol and times mean?", "During the times shown, the lane is only for the vehicles shown",
     ["Buses must not use the lane during the times shown", "The lane is a parking area for buses", "Cars may use it if they drive slowly"],
     "A reservation sign reserves a lane or parking place for certain vehicles. Outside the times shown, other traffic may use the lane."),
    ("What does a regulatory sign with a yellow background mean?", "It is a temporary sign, and it must be obeyed like a permanent one",
     ["It is only advice, so you may ignore it", "It applies only to heavy vehicles", "It applies only at night"],
     "Temporary signs have a yellow background. They are used at roadworks and other changes, and they carry the same force as permanent signs."),
    ("Who may override the instructions of a road sign or robot?", "A traffic officer directing traffic", ["Any pedestrian", "The driver of a minibus taxi", "The driver in front of you"],
     "You must obey a traffic officer's directions, even when they differ from a sign or robot."),
    ("What does the Yield to Pedestrians sign mean?", "Slow down and let pedestrians cross first", ["Pedestrians must wait for all cars to pass",
     "Pedestrians are not allowed on this road", "Hoot so that pedestrians move out of the way"], "Pedestrians have priority where this sign is shown."),
    ("What does a sign showing a truck in a red ring with a red slash mean?", "Goods vehicles must not use this road", ["Trucks only",
     "Truck stop ahead", "Trucks must use the left lane"], "It is a prohibition sign. Trucks must take another route."),
    ("You pass a speed limit sign showing 60 on a road outside an urban area. What is the limit?", "60 km/h", ["100 km/h", "80 km/h", "120 km/h"],
     "A posted speed limit sign overrides the general limit for the type of road."),
]
REG_TF = [
    "at a STOP sign you must [come to a complete stop|slow down and roll through|stop only if traffic is coming|hoot and keep going]",
    "a stop sign is [an eight-sided red sign|a red-bordered triangle pointing down|a red ring with a number|a yellow triangle]",
    "a yield sign is [a red-bordered triangle pointing down|a red octagon|a blue disc|a red-bordered triangle pointing up]",
    "at a 4-way stop, vehicles go in the order in which they [stopped|were made|were registered|are parked]",
    "a red ring with a red slash means the action shown is [prohibited|compulsory|recommended|ahead]",
    "a red ring with a black arrow and no slash is a [command|warning|tourism|information] sign",
    "a red ring with a number shows the [maximum speed allowed|minimum speed allowed|distance to the next town|route number]",
    "a sign with a yellow background is a [temporary|tourism|freeway|local] sign",
    "temporary signs must be obeyed [just like permanent signs|only during the day|only by trucks|only if a traffic officer is present]",
    "a Parking Prohibited sign still lets you [stop briefly to pick up or set down passengers|park for 30 minutes|park with hazard lights on|park at night]",
    "you must obey the directions of a [traffic officer|minibus taxi driver|passenger|pedestrian] even if a robot shows something else",
    "the No Entry sign is a [red disc with a white bar|blue disc with a white arrow|yellow diamond|green rectangle]",
    "a Keep Left sign tells you to pass on the [left|right|middle|shoulder] of the island",
    "the No Overtaking sign means you must not [overtake other motor vehicles|turn left|park|stop]",
    "outside its hours, a reserved bus and minibus taxi lane [may be used by other traffic|is closed to all traffic|is only for trucks|is a parking area]",
]

BUS = [("06:00-09:00 MON-FRI", 6, 9, 5), ("06:00-09:00 16:00-19:00 MON-FRI", (6, 16), (9, 19), 5), ("15:00-19:00 MON-FRI", 15, 19, 5),
       ("06:00-19:00 MON-SAT", 6, 19, 6)]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def _in(h, m, a, b):
    t = h * 60 + m
    if isinstance(a, tuple):
        return any(x * 60 <= t < y * 60 for x, y in zip(a, b))
    return a * 60 <= t < b * 60


def bus_lane(R, lv):
    sg, a, b, nd = R.choice(BUS)
    d = R.randrange(7)
    h, m = R.randrange(5, 21), R.choice([0, 15, 30, 45])
    on = d < nd and _in(h, m, a, b)
    goal = R.choice(["drive along it for 500 metres to pass a queue", "drive along it to the next intersection", "use it for a short way to save time"])
    ans = "No, not during its hours" if on else "Yes, because the reserved lane is not in operation"
    w = [x for x in ["No, not during its hours", "Yes, because the reserved lane is not in operation", "Yes, if no bus is in sight", "Only with hazard lights on"] if x != ans]
    why = "The sign shows %s. On a %s at %02d:%02d the lane is %s." % (sg, DAYS[d], h, m, "reserved, so only buses and minibus taxis may use it" if on
                                                                      else "not reserved, so other traffic may use it")
    return item("A reserved lane sign for buses and minibus taxis shows <b>%s</b>. It is %s at %02d:%02d and you want to %s in your car. May you?" % (sg, DAYS[d], h, m, goal),
                ans, w, why)


WHO4 = ["a bakkie", "a minibus taxi", "a truck", "a motorcycle", "a white car", "a bus", "a cyclist"]


def four_way(R, lv):
    k = R.choice([2, 3, 4])
    you = R.randrange(k)
    others = R.sample(WHO4, k - 1)
    order = others[:]
    order.insert(you, "you")
    side = R.sample(["on your left", "on your right", "opposite you"], min(3, k - 1))
    desc = []
    j = 0
    for i, v in enumerate(order):
        if v == "you":
            continue
        desc.append("%s %s stopped %s" % (cap(v), side[j], ORD[i]))
        j += 1
    R.shuffle(desc)
    a = cap(ORD[you])
    w = [cap(x) for x in ORD[:k] if x != ORD[you]] + ["Whenever a gap appears, whatever the order", "Only after flashing your headlights"]
    return item("You stop at a 4-way stop. %s. You were the %s to stop. When may you go?" % (". ".join(desc), ORD[you]), a, w[:3],
                "At a 4-way stop, vehicles go in the order in which they stopped. You stopped %s, so you go %s, when it is safe." % (ORD[you], ORD[you]))


STOPQ = [("You stop at a STOP sign. A car on the road you want to enter is still 300 metres away at 60 km/h.", "Go, because it is safe and you will not obstruct the car"),
         ("You stop at a STOP sign. A pedestrian is crossing the road in front of you.", "Wait until the pedestrian has crossed, then go when safe"),
         ("You stop at a STOP sign, but a parked truck blocks your view of the cross road.", "Edge forward slowly until you can see, then go when safe"),
         ("You reach a STOP sign with no stop line painted on the road.", "Stop before you enter the intersection, where you can see"),
         ("You approach a YIELD sign and a car is coming close on the road you want to enter.", "Slow down and stop if needed, and let the car pass first"),
         ("You approach a YIELD sign and the road you want to enter is completely clear.", "Slow down, check and go without stopping")]


def stop_yield(R, lv):
    s, a = R.choice(STOPQ)
    w = near(R, [x[1] for x in STOPQ if x[1] != a] + ["Hoot and drive out quickly", "Roll through without stopping"], a)
    return item("%s What should you do?" % s, a, w,
                "At a STOP sign you must always stop first. At a YIELD sign you stop only if you need to. In both cases, traffic and pedestrians with right of way go first.")


# ================================================================ warning signs
WARN_QA = [
    ("What shape and colour are most permanent warning signs in South Africa?", "A white triangle with a red border, pointing up",
     ["A yellow diamond with a black border", "A blue circle with a white symbol", "A red octagon"],
     "Warning signs are red-bordered triangles pointing up, with a black symbol showing the hazard."),
    ("What should you do when you see a warning sign?", "Slow down and be ready for the hazard shown", ["Speed up to pass the hazard quickly",
     "Stop at once and wait", "Ignore it unless other traffic is present"], "Warning signs tell you about a hazard ahead so that you have time to slow down."),
    ("When should you slow down for a curve?", "Before you enter the curve", ["In the middle of the curve", "At the end of the curve", "Only if the road is wet"],
     "Brake on the straight before the curve. Braking hard in the curve can make the vehicle skid."),
    ("When are wild animals such as kudu most likely to cross the road?", "At dawn, dusk and at night", ["At midday", "Only in winter", "Only on weekends"],
     "Kudu and other wild animals move most at dawn, dusk and at night. Slow down and watch the verges."),
    ("What should you do at a railway crossing ahead sign?", "Slow down, look and listen, and be ready to stop for a train",
     ["Speed up so that you are not caught on the tracks", "Stop on the tracks to look both ways", "Hoot and cross without looking"],
     "Trains cannot stop quickly. Never stop on the tracks; cross only when you can get all the way over."),
    ("What does the Steep Descent sign warn you about?", "A steep downhill slope ahead", ["A steep uphill slope", "A sharp curve", "Loose gravel"],
     "Use a lower gear to help control your speed downhill instead of riding the brakes."),
    ("What does the Road Narrows sign warn you about?", "The road ahead gets narrower", ["The road ahead is closed", "A one-way road starts", "A bridge for one vehicle at a time"],
     "Slow down and keep well to the left."),
    ("What does the Traffic Circle Ahead sign tell you?", "A traffic circle is ahead, where you must be ready to yield to traffic from the right",
     ["Traffic ahead must turn around", "A roundabout for buses only", "You must stop at the circle in every case"],
     "At a traffic circle, traffic moves clockwise and you yield to traffic coming from your right."),
    ("What does the End of Dual Roadway sign warn you about?", "Soon there will be no median between you and oncoming traffic",
     ["A freeway starts ahead", "You may now overtake anywhere", "The road becomes one-way"], "Keep left: oncoming traffic will soon be on the same roadway."),
    ("What does the Children Ahead sign warn you about?", "Children may be on or near the road, for example near a school",
     ["A playground where parking is free", "A road closed to children", "A children's hospital ahead"], "Slow down and watch for children who may run into the road."),
    ("What does the Slippery Road sign warn you about?", "The road can be slippery, especially when wet", ["The road is closed in rain", "Loose animals ahead", "A steep descent"],
     "Slow down and avoid sudden braking or steering."),
    ("What does the Merging Traffic sign warn you about?", "Traffic from another road joins your road ahead", ["Your lane ends and you must stop",
     "A traffic circle is ahead", "A freeway ends"], "Watch for vehicles joining and let them in safely."),
    ("You see a Cattle Ahead sign on a rural road. What should you do?", "Slow down and be ready to stop for animals", ["Hoot loudly and keep your speed",
     "Speed up to pass the farm quickly", "Switch on your hazard lights and drive on"], "Animals can step onto the road without warning."),
    ("You see a Speed Humps Ahead sign. What should you do?", "Slow down to cross the humps smoothly", ["Speed up to clear the humps", "Drive around the humps on the sidewalk",
     "Stop before each hump"], "Speed humps are there to slow traffic, often near schools and homes."),
    ("You see a Two-Way Traffic Ahead sign. What does it tell you?", "Vehicles will come towards you on the same roadway", ["The road splits into two",
     "You may drive on either side", "Two lanes go your way"], "Keep left; oncoming traffic will be on the same roadway."),
]
WARN_TF = [
    "permanent warning signs are white triangles with a [red|blue|green|yellow] border",
    "warning signs tell you about a [hazard ahead|road you must not use|tourist attraction|parking area]",
    "you should slow down for a curve [before entering it|in the middle of it|after leaving it|only if it is wet]",
    "wild animals such as kudu are most active at [dawn, dusk and at night|midday|lunchtime|only in summer]",
    "at a railway crossing you must never [stop on the tracks|look both ways|listen for trains|slow down]",
    "on a steep descent you should use a [lower gear|higher gear|neutral gear|reverse gear] to control your speed",
    "at a traffic circle you yield to traffic coming from your [right|left|rear|front]",
    "traffic at a traffic circle moves [clockwise|anticlockwise|in any direction|straight across]",
    "the End of Dual Roadway sign means oncoming traffic will soon be on the [same roadway|freeway|shoulder|sidewalk]",
    "a Road Narrows sign tells you to slow down and keep to the [left|right|middle|shoulder]",
    "a Speed Humps Ahead sign tells you to [slow down|speed up|stop|change lanes]",
    "a Slippery Road sign tells you to avoid [sudden braking or steering|using your lights|keeping left|slowing down]",
]

PLATED = [("Curve to the Left", "bend-left"), ("Railway Crossing Ahead", "level-crossing"), ("Speed Humps Ahead", "speed-humps"),
          ("Children Ahead", "children"), ("Wild Animals Ahead", "wild-animals"), ("Road Narrows", "road-narrows"), ("Traffic Circle Ahead", "traffic-circle")]


def plate_time(R, lv):
    nm, k = R.choice(PLATED)
    d = R.choice([100, 150, 200, 250, 300, 400, 500])
    v = R.choice([36, 54, 60, 72, 90])
    mps = v / 3.6
    t = d / mps
    if abs(t - round(t)) > 0.05:
        return None
    t = int(round(t))
    w = sorted({x for x in (t * 2, max(2, t // 2), d // 10, t + 7) if x != t and x > 1})
    if len(w) < 3:
        return None
    R.shuffle(w)
    return item(S.one(k, 100) + "This sign has a plate showing <b>%d m</b>. You are driving at %d km/h. About how many seconds until you reach the hazard?" % (d, v),
                "About %d seconds" % t, ["About %d seconds" % x for x in w[:3]],
                "%d km/h = %s m/s. %d ÷ %s ≈ %d seconds. That is how much time you have to slow down." % (v, ("%.1f" % mps).rstrip("0").rstrip("."), d,
                                                                                                    ("%.1f" % mps).rstrip("0").rstrip("."), t))


WHEN = [("at dusk on a rural road through bushveld", True), ("at dawn near a game farm", True), ("at night on an unlit country road", True),
        ("at midday on a busy city street", False), ("at lunchtime in a shopping area", False), ("in the early evening, just after sunset, near a nature reserve", True)]


def animal_when(R, lv):
    s, risk = R.choice(WHEN)
    a = "High: slow down and watch the verges" if risk else "Low, but still watch for animals near the sign"
    w = [x for x in ["High: slow down and watch the verges", "Low, but still watch for animals near the sign", "None, because animals avoid roads", "Only if it is raining"] if x != a]
    return item(S.one("wild-animals", 100) + "You pass this sign %s. How high is the risk of a kudu or other animal on the road?" % s, a, w,
                "Wild animals are most active at dawn, dusk and at night. A kudu can weigh over 250 kg; hitting one at speed can be fatal.")


TRAIN = [("The red lights at the crossing are flashing and the boom is coming down.", "Stop before the stop line and wait"),
         ("There are no lights or booms. You hear a train whistle nearby.", "Stop before the tracks and wait until the train has passed"),
         ("The traffic ahead of you has stopped and there is no room for your car on the other side of the tracks.", "Wait before the tracks until there is room"),
         ("The booms are up, no lights are flashing and you can see no train in either direction.", "Look and listen, then cross without stopping on the tracks"),
         ("Your car stalls on the tracks and a train is coming.", "Get everyone out and away from the tracks at once")]


def train(R, lv):
    s, a = R.choice(TRAIN)
    w = near(R, [x[1] for x in TRAIN if x[1] != a] + ["Drive around the booms quickly", "Stop on the tracks to get a better view"], a)
    return item(S.one("level-crossing", 100) + "You reach a railway crossing. %s What should you do?" % s, a, w,
                "Trains cannot stop quickly. Never drive around booms, never stop on the tracks, and cross only when you can get all the way over.")


WSCENE = [("children", "It is 07:30 on a school day and children are walking along the road.", "Slow right down and be ready to stop"),
          ("children", "It is a weekday afternoon and a ball rolls into the road ahead.", "Brake and expect a child to follow the ball"),
          ("cattle", "A herd of cattle is standing on the road around a bend.", "Slow down, stop if needed and wait for the animals to move"),
          ("cattle", "A herder is moving goats across the road ahead.", "Slow down, stop if needed and wait for the animals to move"),
          ("wild-animals", "A kudu is standing next to the road in your headlights.", "Slow down a lot and be ready to stop; more animals may follow"),
          ("slippery", "It has just started to rain after a long dry spell.", "Slow down and avoid sudden braking or steering"),
          ("steep-descent", "Your car is starting to pick up speed on the long downhill.", "Change to a lower gear and brake gently"),
          ("road-narrows", "A truck is coming towards you on the narrow part ahead.", "Slow down and keep well to the left"),
          ("traffic-circle", "A car is already in the traffic circle, coming from your right.", "Yield to the car and enter when it is clear"),
          ("speed-humps", "You are driving at 60 km/h.", "Slow down before the humps"),
          ("pedestrian-crossing", "A pedestrian is waiting at the edge of the crossing ahead.", "Slow down and be ready to stop for the pedestrian"),
          ("cyclists", "A cyclist is riding near the left edge of the road ahead.", "Slow down and pass only when there is plenty of room"),
          ("merge", "A car is joining from the slip road on your left.", "Adjust your speed so that the car can merge safely"),
          ("dual-ends", "You are in the right-hand lane of the dual roadway.", "Move back to the left lane before the dual roadway ends"),
          ("level-crossing", "The red lights at the crossing start to flash.", "Stop before the crossing and wait"),
          ("stop-ahead", "The sign is near the top of a hill.", "Slow down early so that you can stop at the stop line")]
WCTX = ["", " It is night.", " It is raining.", " You are on a rural road.", " You are driving at 80 km/h."]


def warn_scene(R, lv):
    k, s, a = R.choice(WSCENE)
    c = R.choice(WCTX)
    w = near(R, [x[2] for x in WSCENE if x[2] != a] + ["Hoot and keep your speed", "Speed up to pass the hazard quickly"], a)
    return item(S.one(k, 100) + "You pass this sign. %s%s What should you do?" % (s, c), a, w,
                "The “%s” sign means %s. %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"], a))


STOPD = {40: 26, 50: 35, 60: 45, 70: 56, 80: 69, 90: 83, 100: 98, 120: 135}


def hazard_stop(R, lv):
    k = R.choice(["level-crossing", "t-junction", "stop-ahead", "traffic-circle", "pedestrian-crossing", "children", "cattle"])
    v = R.choice(list(STOPD))
    d = R.choice([30, 40, 50, 60, 80, 100, 120, 150])
    st = STOPD[v]
    ok = st <= d
    a = "Yes" if ok else "No, I should already have slowed down"
    w = [x for x in ["Yes", "No, I should already have slowed down", "Yes, if I swerve onto the shoulder", "It makes no difference"] if x != a]
    return item(S.one(k, 100) + "You see this sign when the hazard is about %d metres away. At %d km/h your car needs about %d metres to stop. Can you stop in time?" % (d, v, st),
                a, w, "%d metres to stop %s %d metres. Slow down as soon as you see a warning sign, so that you can stop if you need to." % (st, "fits within" if ok else "is more than", d))


# ================================================================ temporary, guidance and information signs
TEMP_QA = [
    ("What does a yellow background on a road sign mean?", "It is a temporary sign, used for roadworks or changed conditions",
     ["It is a tourism sign", "It is a freeway sign", "It is only advice and may be ignored"], "Temporary signs have a yellow background and must be obeyed like permanent signs."),
    ("A flagman shows you the STOP side of a STOP/GO sign. What must you do?", "Stop and wait until the sign is turned to GO",
     ["Drive slowly past the flagman", "Hoot and keep going", "Pass on the shoulder"], "The STOP/GO sign controls one-way traffic through roadworks."),
    ("When does a temporary speed limit at roadworks apply?", "Whenever the sign is displayed, even if no workers are visible",
     ["Only when workers are on the road", "Only during the day", "Only for trucks"], "There may still be holes, loose stones, barriers or narrow lanes."),
    ("What does a DETOUR sign mean?", "The road ahead is closed and you must follow another route", ["A shortcut is available", "A toll road starts", "You may drive on the shoulder"],
     "Follow the detour signs until you are back on your route."),
    ("What colour are freeway direction signs in South Africa?", "Blue", ["Green", "Brown", "Yellow"], "Freeway direction signs are blue. Other main routes use green signs."),
    ("What colour are direction signs on main routes that are not freeways?", "Green", ["Blue", "Brown", "Yellow"], "Green signs show directions on main routes that are not freeways."),
    ("What colour are tourism signs?", "Brown", ["Green", "Blue", "Red"], "Brown signs show the way to tourist attractions such as game reserves and wine routes."),
    ("What does a route number starting with N mean?", "It is a national route", ["It is a northern route", "It is a toll route only", "It is a new road"],
     "N routes are national routes, R routes are regional routes and M routes are metropolitan routes in cities."),
    ("What does a route number starting with M mean?", "It is a metropolitan route in a city", ["It is a motorcycle route", "It is a main freeway", "It is a mountain pass"],
     "M routes are metropolitan routes. N routes are national and R routes are regional."),
    ("Who must not use a freeway?", "Pedestrians, cyclists and animal-drawn vehicles", ["Minibus taxis", "Trucks", "Cars towing trailers"],
     "Freeways are for motor vehicles. Pedestrians, pedal cyclists, animal-drawn vehicles and small motorcycles of 50 cm³ or less must not use them."),
    ("What is the general speed limit on a freeway?", "120 km/h", ["100 km/h", "140 km/h", "80 km/h"], "The general limit on freeways is 120 km/h, unless a sign shows a lower limit."),
    ("When may you stop on a freeway?", "Only in an emergency, such as a breakdown", ["To pick up a hitchhiker", "To take a photograph", "To check a map"],
     "Stopping on a freeway is dangerous and is allowed only in an emergency. Move as far off the roadway as you can."),
    ("What does a Toll Plaza Ahead sign tell you?", "You will soon have to pay a toll", ["A border post is ahead", "A weighbridge for cars is ahead", "The freeway ends"],
     "Slow down and choose the right lane for how you will pay."),
    ("What does the Freeway Ends sign mean?", "Freeway rules no longer apply ahead", ["You must stop", "The speed limit rises", "Only trucks may continue"],
     "After the freeway ends, watch for pedestrians, cyclists, junctions and slower traffic."),
]
TEMP_TF = [
    "temporary signs have a [yellow|brown|blue|green] background",
    "freeway direction signs are [blue|green|brown|yellow]",
    "direction signs on main routes that are not freeways are [green|blue|brown|red]",
    "tourism direction signs are [brown|blue|green|yellow]",
    "local direction signs are white with a [blue|red|brown|yellow] border",
    "route numbers starting with N are [national|northern|new|night] routes",
    "route numbers starting with R are [regional|rural|reserved|railway] routes",
    "route numbers starting with M are [metropolitan|motorcycle|mountain|main] routes",
    "the general speed limit on a freeway is [120 km/h|100 km/h|140 km/h|80 km/h]",
    "pedestrians and cyclists [must not use|may use|may cross|may walk along] a freeway",
    "you may stop on a freeway only in [an emergency|daylight|light traffic|a queue of more than ten cars]",
    "a temporary speed limit at roadworks applies [whenever the sign is displayed|only when workers are present|only during the day|only to trucks]",
    "at roadworks you must obey [the flagman's STOP/GO sign|other drivers' hand signals|the fastest vehicle|your satnav only]",
]

FREEWAY = [("a pedestrian", False), ("a cyclist on a pedal cycle", False), ("a horse-drawn cart", False), ("a motorcycle with a 50 cm³ engine", False),
           ("a hitchhiker", False), ("a car towing a caravan", True), ("a minibus taxi", True), ("a light delivery van", True), ("a motorcycle with a 600 cm³ engine", True),
           ("a truck", True)]


def freeway_who(R, lv):
    who, ok = R.choice(FREEWAY)
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only at night", "Only in the left lane at less than 40 km/h"] if x != a]
    return item(S.one("freeway-begins", 110) + "You pass this sign. May %s use the road beyond it?" % who, a, w,
                "Freeways are only for motor vehicles that can keep up with fast traffic. Pedestrians (including hitchhikers), pedal cyclists, animal-drawn vehicles "
                "and motorcycles of 50 cm³ or less must not use them.")


ROUTE = [("N", "a national route"), ("R", "a regional route"), ("M", "a metropolitan route in a city")]


def route_letter(R, lv):
    L, m = R.choice(ROUTE)
    num = R.choice({"N": [1, 2, 3, 4, 7, 12, 14], "R": [21, 61, 102, 300, 511, 555], "M": [1, 3, 5, 7, 14, 41]}[L])
    w = [cap(x[1]) for x in ROUTE if x[0] != L] + ["A toll road", "A road for trucks only"]
    R.shuffle(w)
    return item("A direction sign shows the route number <b>%s%d</b>. What kind of route is it?" % (L, num), cap(m), w[:3],
                "In South Africa, N = national routes, R = regional routes and M = metropolitan routes in cities.")


# ================================================================ robots and road markings
MARK_QA = [
    ("What must you do when a robot shows a flashing red signal?", "Stop, then go as you would at a 4-way stop", ["Go without stopping, with care",
     "Wait until it turns green", "Hoot and drive through"], "A flashing red signal works like a 4-way stop, and you must also yield to pedestrians."),
    ("What should you do at an intersection where the robot is out of order?", "Treat it as a 4-way stop", ["Go straight through without slowing",
     "Wait until a traffic officer arrives", "Follow the car in front without stopping"], "When a robot is not working, stop and go in turn, as at a 4-way stop."),
    ("What does a flashing yellow signal mean?", "Slow down and proceed with caution, yielding to others", ["Stop and wait", "Speed up to clear the intersection",
     "The robot is about to turn green"], "A flashing yellow signal is a warning. Proceed carefully and yield to pedestrians and other traffic."),
    ("May you turn left on a steady red signal in South Africa?", "No, unless a green arrow allows it", ["Yes, after stopping", "Yes, if no one is coming",
     "Yes, at night only"], "There is no turning on red in South Africa. You may turn only when a green signal or a green arrow for your direction shows."),
    ("What does a continuous white line across your lane at a robot or STOP sign show?", "Where you must stop", ["Where you may overtake", "Where you may park",
     "The start of a bus lane"], "Stop behind the stop line. A broken line across the lane is a yield line."),
    ("What does a continuous white line along the centre of the road on your side mean?", "You must not cross it, for example to overtake",
     ["You may cross it to overtake if it is safe", "It marks the edge of the road", "It shows a lane for buses"], "It is a no-overtaking line. Do not cross or straddle it."),
    ("What does a red line along the edge of the roadway mean?", "You must not stop there", ["You must not park there, but you may stop", "It marks a bus lane",
     "It is a loading zone"], "A red line is a no-stopping line. A yellow line along the kerb is a no-parking line."),
    ("What does a yellow line along the kerb mean?", "You must not park there, but you may stop briefly", ["You must not stop there at all",
     "Parking for buses only", "You may park for up to one hour"], "A yellow line at the kerb is a no-parking line. A red line means no stopping."),
    ("When may you drive on the shoulder of a road to let a faster vehicle pass?", "During the day, on a road with one lane in each direction, when you can see at least 150 metres ahead",
     ["At any time, to avoid traffic queues", "At night, so that others can see you", "On a freeway, whenever you like"],
     "The shoulder may be used only in daylight, on a road with one lane each way, with clear visibility of at least 150 metres, and only if it is safe."),
    ("What do white diagonal stripes enclosed by a continuous line (a painted island) mean?", "Do not drive on the area", ["You may park on the area",
     "Overtaking is allowed there", "Buses must stop there"], "A painted island guides traffic and keeps it apart. Drive around it."),
    ("What does a broken white line across your lane at an intersection mean?", "Yield line: be ready to yield", ["You must always stop", "Start of a parking bay",
     "Pedestrians must stop"], "A broken line across the lane is used with a yield sign. Yield to other traffic before you enter."),
    ("Who must yield at a pedestrian crossing without a robot?", "Drivers must yield to pedestrians on the crossing", ["Pedestrians must wait for all vehicles",
     "Only buses must stop", "No one; first to arrive goes"], "Yield to pedestrians on the crossing on your half of the road, or so close on the other half that they would be in danger."),
    ("Where may you not stop on the approach to a pedestrian crossing?", "Within 9 metres of the crossing", ["Within 1 metre of the crossing", "Within 50 metres of the crossing",
     "Anywhere in the same street"], "You must not stop within 9 metres of the side from which you approach a marked pedestrian crossing."),
    ("When turning right at a green signal, who must you yield to?", "Oncoming traffic going straight or turning left, and pedestrians", ["No one, because you have a green signal",
     "Only buses", "Only cyclists"], "A green signal does not give you right of way over oncoming traffic when you turn right."),
]
MARK_TF = [
    "a flashing red signal means you must [stop and then go as at a 4-way stop|go without stopping|wait for a traffic officer|hoot and go]",
    "a robot that is out of order should be treated as a [4-way stop|green signal|yield sign|freeway]",
    "a flashing yellow signal means [proceed with caution|stop and wait|speed up|turn left only]",
    "in South Africa you may not turn on a steady red signal unless [a green arrow allows it|no one is coming|it is night|you hoot first]",
    "a continuous white line on your side of the centre line means you must not [cross it|slow down|use your lights|keep left]",
    "a red line along the edge of the roadway means [no stopping|no parking only|bus stop|loading zone]",
    "a yellow line along the kerb means [no parking|no stopping|free parking|taxi rank]",
    "you may drive on the shoulder only [during daylight|at night|in fog|in heavy rain] to let faster traffic pass",
    "to use the shoulder you must be able to see at least [150 metres|15 metres|50 metres|500 metres] ahead",
    "a painted island means [do not drive on it|you may park on it|overtaking is allowed|buses stop there]",
    "a broken white line across your lane at an intersection is a [yield line|stop line|parking line|bus line]",
    "you must not stop within [9 metres|1 metre|30 metres|90 metres] of the side from which you approach a pedestrian crossing",
    "when turning right at a green signal you must yield to [oncoming traffic going straight|traffic behind you|parked cars|no one]",
    "the order of an ordinary robot is green, then [yellow|red and yellow|flashing green|flashing red], then red",
]

SHOULDER = [("It is 14:00, the road has one lane in each direction, and you can see 400 metres ahead.", True),
            ("It is 21:00 and dark, the road has one lane in each direction, and a faster car is behind you.", False),
            ("It is 10:00, but you are on a freeway with three lanes in each direction.", False),
            ("It is 16:00, the road has one lane in each direction, but a curve limits your view to 80 metres.", False),
            ("It is 08:30, the road has one lane in each direction, and a pedestrian is walking on the shoulder ahead.", False),
            ("It is 11:00, the road has one lane in each direction, you can see far ahead and the shoulder is clear.", True)]


def shoulder(R, lv):
    s, ok = R.choice(SHOULDER)
    a = "Yes, briefly, if it is safe" if ok else "No, stay in your lane"
    w = [x for x in ["Yes, briefly, if it is safe", "No, stay in your lane", "Yes, but only with your hazard lights on", "Only if you hoot first"] if x != a]
    return item("A faster vehicle wants to overtake you. %s May you move onto the shoulder (beyond the yellow line) to let it pass?" % s, a, w,
                "You may use the shoulder only between sunrise and sunset, on a road with one lane in each direction, when you can see at least 150 metres ahead "
                "and it is safe. Never on a freeway or where pedestrians or cyclists are on the shoulder.")


KERB = [("a red line", "stop to let a passenger out", False), ("a red line", "park for 10 minutes", False), ("a yellow line", "stop to let a passenger out", True),
        ("a yellow line", "park for 10 minutes", False), ("no line, and no sign", "park for 10 minutes", True), ("a red line", "stop because the car ahead has stopped in traffic", True)]


def kerb(R, lv):
    ln, act, ok = R.choice(KERB)
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only at night", "Only with your hazard lights on"] if x != a]
    return item("The edge of the road next to you is marked with %s. May you %s here?" % (ln, act), a, w,
                "A red line means no stopping. A yellow line means no parking, but you may stop briefly to pick up or set down passengers. "
                "Stopping because of traffic is always allowed.")


OFFICER = [("A traffic officer at a green robot raises a hand towards you.", "Stop and follow the officer's signal"),
           ("A traffic officer waves you on while the robot shows red.", "Go on carefully, as the officer directs"),
           ("A traffic officer at the scene of a crash points you onto the shoulder.", "Follow the officer's directions slowly and carefully"),
           ("A scholar patrol member holds up a STOP sign at a crossing near a school.", "Stop and wait until the sign is lowered")]


def officer(R, lv):
    s, a = R.choice(OFFICER)
    w = near(R, [x[1] for x in OFFICER if x[1] != a] + ["Obey the robot, not the officer", "Hoot and drive around"], a)
    return item("%s What should you do?" % s, a, w, "A traffic officer's directions override robots and signs. A scholar patrol's STOP sign must be obeyed.")


def yellow_go(R, lv):
    v = R.choice([40, 50, 60, 70, 80])
    st = STOPD[v]
    d = R.choice([10, 15, 20, 25, 30, 40, 50, 60, 70, 80, 90])
    ok = st <= d
    a = "Stop at the stop line" if ok else "Go on carefully, because you cannot stop safely"
    w = [x for x in ["Stop at the stop line", "Go on carefully, because you cannot stop safely", "Speed up to beat the red signal", "Stop in the middle of the intersection"] if x != a]
    return item(S.light_svg([None, "on", None]) + "The robot turns yellow when you are %d metres from the stop line, driving at %d km/h. Your car needs about %d metres to stop. What should you do?" % (d, v, st),
                a, w, "Yellow means stop, unless you are so close that you cannot stop safely. %d metres to stop %s %d metres." % (st, "fits within" if ok else "is more than", d))


def crossing_dist(R, lv):
    d = R.choice([2, 4, 5, 6, 8, 10, 12, 15, 20, 25])
    ok = d > 9
    act = R.choice(["stop to let a passenger out", "stop to pick up a friend", "stop to drop off a parcel"])
    a = "Yes" if ok else "No, it is too close to the crossing"
    w = [x for x in ["Yes", "No, it is too close to the crossing", "Only with hazard lights on", "Only for less than five minutes"] if x != a]
    return item("You want to %s on the side of the road, %d metres before a marked pedestrian crossing. May you stop there?" % (act, d), a, w,
                "You must not stop within 9 metres of the side from which you approach a marked pedestrian crossing. %d metres is %s." % (d, "far enough" if ok else "less than 9 metres"))


PCROSS = [("A pedestrian has stepped onto the crossing on your half of the road.", "Stop and let the pedestrian cross"),
          ("A pedestrian is on the far half of a wide road, walking away from your lane.", "Slow down and pass carefully once your half is clear"),
          ("A pedestrian is walking quickly from the far side and will soon be in front of you.", "Stop and let the pedestrian cross"),
          ("A car in the lane next to you has stopped before the crossing.", "Slow down and be ready to stop: a pedestrian may be crossing in front of it"),
          ("No one is on or near the crossing.", "Go on, watching for anyone about to step out")]


def ped_cross(R, lv):
    s, a = R.choice(PCROSS)
    c = R.choice(["", " It is raining.", " It is dark.", " You are driving at 50 km/h."])
    w = near(R, [x[1] for x in PCROSS if x[1] != a] + ["Hoot so that the pedestrian stops", "Overtake the stopped car"], a)
    return item("You are approaching a pedestrian crossing with no robot. %s%s What should you do?" % (s, c), a, w,
                "Yield to pedestrians on the crossing on your half of the road, or so close on the other half that they would be in danger. "
                "Never overtake a vehicle that has stopped at a crossing.")


def robot_order(R, lv):
    it = four_way(R, lv)
    k = R.choice(["The robot at the intersection is out of order, with no lights showing.", "The robot shows a flashing red signal in every direction."])
    it["q"] = it["q"].replace("You stop at a 4-way stop.", k)
    it["e"] = "Treat the intersection as a 4-way stop. " + it["e"]
    return it


UNITS = [
    U("regulatory-signs", 1, "Regulatory Signs: Stop, Yield, 4-Way Stops and Speed Limits", "Regulatory Signs",
      "K53 learner's licence test practice on regulatory signs: stop, yield and 4-way stops, command signs such as keep left, prohibition signs, speed limits and reserved lanes, with answers.",
      "Red ring: command or limit. Red slash: prohibited", "Stop, yield and 4-way stops, command signs, prohibition signs, speed limits, reserved lanes and temporary yellow signs.",
      "Regulatory signs: signs that give road rules you must obey",
      ["Stop at the <b>stop line</b> at a STOP sign, even if the road is empty. At a <b>YIELD</b> sign, stop only if you need to.",
       "At a <b>4-way stop</b>, vehicles go in the order in which they stopped. A <b>red slash</b> means prohibited; a red ring with a <b>black arrow</b> is a command.",
       "General limits: <b>60 km/h</b> in urban areas, <b>100 km/h</b> outside urban areas and <b>120 km/h</b> on freeways. Yellow signs are temporary but must still be obeyed."],
      [("At a 4-way stop, a bakkie stopped first, you stopped second and a taxi stopped third. When do you go?", ["Order of stopping decides", "The bakkie goes first"], "Second, after the bakkie")],
      ["Rolling through a STOP sign without a complete stop.", "Thinking the vehicle on the right always goes first at a 4-way stop.", "Ignoring a yellow temporary sign."],
      [("How many questions are on the learner's licence test?", "For a light motor vehicle (Code B, often called Code 8), the test usually has 64 questions: 28 on rules of the road, 28 on road signs and 8 on vehicle controls. You must pass each section."),
       ("Which book do the questions follow?", "The K53 learner's licence material, based on the National Road Traffic Act and its regulations and the road signs manual used in South Africa.")],
      dict(qa=REG_QA, tf=REG_TF, topic="regulatory signs"),
      [(16, Q.meaning(REG)), (10, Q.action(REG)), (8, Q.name(REG)), (5, Q.group_of(ALL)), (12, Q.pick(REG, ALL, 6)),
       (4, Q.odd_kind(REG, ALL)), (8, Q.pair(REG)), (16, Q.speed), (8, Q.shape), (16, bus_lane), (16, four_way), (12, stop_yield)]),
    U("warning-signs", 2, "Warning Signs: Curves, Intersections, Animals and Railway Crossings", "Warning Signs",
      "K53 learner's licence test practice on warning signs: curves and intersections, traffic circles, kudu and cattle, railway crossings, speed humps, steep descents and slippery roads, with answers.",
      "Red-bordered triangles warn of hazards ahead", "Curves and intersections, traffic circles, wild animals at dawn and dusk, cattle, railway crossings, speed humps and steep descents.",
      "Warning signs: hazards and changes in the road ahead",
      ["Warning signs are <b>white triangles with a red border</b>. Slow down and be ready for the hazard shown.",
       "Watch for <b>kudu and other wild animals</b> at dawn, dusk and night. At a traffic circle, <b>yield to traffic from the right</b>.",
       "At a <b>railway crossing</b>, never drive around booms or stop on the tracks. Use a <b>lower gear</b> on a steep descent."],
      [("A Speed Humps Ahead sign has a plate showing 150 m. You are driving at 54 km/h. How long until you reach the humps?", ["54 km/h = 15 m/s", "150 ÷ 15 = 10"], "About 10 seconds")],
      ["Braking hard in the middle of a curve instead of before it.", "Thinking wild animals only cross at night.", "Stopping on the railway tracks in a queue."],
      [("What should I do if I hit an animal?", "Stop safely, switch on your hazard lights, check for injuries and call for help if anyone is hurt or the road is blocked. Do not go near a large injured animal."),
       ("Why do some warning signs have a plate underneath?", "The plate adds detail, such as the distance to the hazard or the length of road it covers.")],
      dict(qa=WARN_QA, tf=WARN_TF, topic="warning signs"),
      [(16, Q.meaning(WARN)), (10, Q.action(WARN)), (8, Q.name(WARN)), (5, Q.group_of(ALL)), (12, Q.pick(WARN, ALL, 6)),
       (4, Q.odd_kind(WARN, ALL)), (8, Q.pair(WARN)), (8, Q.shape), (24, plate_time), (12, animal_when), (14, train), (40, warn_scene), (30, hazard_stop)]),
    U("temporary-and-guidance-signs", 3, "Temporary, Guidance and Freeway Signs", "Temporary and Guidance Signs",
      "K53 learner's licence test practice on temporary yellow signs, STOP/GO flagmen and detours, freeway rules, blue, green, brown and local direction signs, N, R and M routes and distances, with answers.",
      "Yellow signs are temporary but still the law", "Temporary speed limits, STOP/GO and detours, freeway rules, blue, green and brown signs, N, R and M routes and distances in kilometres.",
      "Temporary signs, guidance signs and freeways",
      ["Signs with a <b>yellow background</b> are temporary. Obey them, the <b>STOP/GO</b> flagman and temporary robots at roadworks.",
       "<b>Blue</b> = freeways, <b>green</b> = other main routes, <b>white with a blue border</b> = local directions, <b>brown</b> = tourism.",
       "<b>N</b> = national, <b>R</b> = regional, <b>M</b> = metropolitan routes. Pedestrians, cyclists and animal-drawn vehicles must not use a <b>freeway</b>."],
      [("A green sign shows Kimberley 48 km. You drive at a steady 96 km/h. How long will it take?", ["96 km/h = 96 km in 60 minutes", "48 km is half of 96 km"], "About 30 minutes")],
      ["Speeding up at roadworks because no workers are visible.", "Mixing up blue freeway signs and green main route signs.", "Stopping on a freeway shoulder to make a call."],
      [("Why are there temporary limits when no one is working?", "The road may still have holes, loose stones, narrow lanes or barriers close to the traffic."),
       ("May I pick up a hitchhiker on a freeway?", "No. Pedestrians may not be on a freeway, and you may stop on a freeway only in an emergency.")],
      dict(qa=TEMP_QA, tf=TEMP_TF, topic="temporary and guidance signs"),
      [(14, Q.meaning(INFO)), (9, Q.action(INFO)), (7, Q.name(INFO)), (5, Q.group_of(ALL)), (10, Q.pick(INFO, ALL, 8)),
       (5, Q.odd_kind(INFO, ALL)), (8, Q.pair(INFO, 8)), (6, Q.shape), (28, Q.distance), (8, Q.need), (12, Q.work), (14, freeway_who), (8, route_letter)]),
    U("robots-and-road-markings", 4, "Robots (Traffic Signals) and Road Markings", "Robots and Road Markings",
      "K53 learner's licence test practice on robots, flashing red and yellow signals, robots that are out of order, green arrows, pedestrian crossings, no-overtaking lines, red and yellow edge lines and the shoulder, with answers.",
      "A robot that is out of order is a 4-way stop", "Red, yellow and green, flashing signals, green arrows, pedestrian crossings, no-overtaking lines, red and yellow lines and using the shoulder.",
      "Robots (traffic signals) and road markings",
      ["Robots go <b>green, yellow, red</b>. Do not turn on red unless a <b>green arrow</b> allows it. A <b>flashing red</b> signal or a robot that is <b>out of order</b> works like a <b>4-way stop</b>.",
       "Do not cross a <b>continuous white line</b> on your side. A <b>red line</b> at the edge means no stopping; a <b>yellow line</b> at the kerb means no parking.",
       "You may use the <b>shoulder</b> only in daylight, on a road with one lane each way and at least <b>150 metres</b> of clear view."],
      [("The robot is out of order. A taxi stopped first, then you, then a truck. When do you go?", ["Out of order = 4-way stop", "Taxi first, you second"], "Second, after the taxi")],
      ["Turning left on a steady red signal.", "Going straight through a robot that is out of order.", "Using the shoulder at night."],
      [("What is a robot?", "In South Africa a traffic signal (traffic light) is called a robot."),
       ("Can I turn left on red in South Africa?", "No. You may turn only when a green signal or a green arrow for your direction shows, and you must yield to pedestrians.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="robots and road markings"),
      [(16, Q.signal_q), (40, Q.scene), (14, Q.ped_light), (16, Q.centre), (6, Q.lane_arrow), (36, Q.lane_pic), (6, Q.light_next),
       (16, shoulder), (14, kerb), (10, officer), (30, yellow_go), (16, crossing_dist), (20, ped_cross), (10, robot_order)]),
]
