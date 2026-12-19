# -*- coding: utf-8 -*-
"""UK theory test practice, part 1: road and traffic signs, road markings and traffic lights (drv.py uk road-and-traffic-signs)."""
import drv
import uk_drv_signs as S
import uk_drv_q as Q
from sci_common import item
from us_dmv import near, dot, cap

ORDER = [k for k, v in S.SIGNS.items() if v["group"] == "order"]
WARN = [k for k, v in S.SIGNS.items() if v["group"] == "warn"]
INFO = [k for k, v in S.SIGNS.items() if v["group"] == "info"]
ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("uk", *a, **k)


def pick3(R, opts, ans):
    w = [x for x in opts if x != ans]
    R.shuffle(w)
    return w[:3]


# ================================================================ signs giving orders
ORDER_QA = [
    ("Where must you stop at a STOP sign?", "At the solid white line across the road",
     ["Just past the sign, where you can see", "At the broken white lines", "Only if other traffic is coming"],
     "At a STOP sign you must stop at the solid white line, even if the road looks clear, and then give way to traffic on the major road."),
    ("What must you do at a GIVE WAY sign when the major road is clear?", "Go on without stopping, after looking carefully",
     ["Always stop completely for three seconds", "Sound your horn and go", "Wait until a vehicle comes past"],
     "At a GIVE WAY sign you need not stop if you can see the major road is clear; give way to any traffic on it."),
    ("Why is the STOP sign shaped differently from all other signs?", "So it can be recognised even when its face is covered with snow or dirt",
     ["Because it is only used at night", "Because it is cheaper to make", "So it can only be seen by lorry drivers"],
     "The STOP sign is the only octagon and the GIVE WAY sign the only upside-down triangle, so drivers recognise them by shape alone."),
    ("What does a sign with a red circle usually tell you?", "What you must not do",
     ["What you must do", "What is ahead on the road", "Where you can park"], "Signs with red circles are mostly prohibitive: they tell you what is not allowed."),
    ("What does a blue circular sign usually tell you?", "What you must do",
     ["What you must not do", "That there is a hazard ahead", "That a tourist attraction is near"], "Blue circles without a red border mostly give a positive instruction."),
    ("What does a plate below a sign do?", "It qualifies the sign, for example with times or exceptions",
     ["It cancels the sign", "It applies only to cyclists", "It has no legal meaning"], "Plates below signs qualify their message, for example “Mon–Fri 8 am–6 pm” or “Except for access”."),
    ("A sign says “Except for access”. When may you drive in?", "Only to reach a property, business or parking place on that road",
     ["At any time to avoid queues", "Only on a motorcycle", "Only if you are a learner driver"], "“Except for access” lets you in only if you need to get to somewhere on that road."),
    ("What does a clearway sign mean?", "No stopping on the main carriageway, not even to pick up or set down passengers",
     ["No parking on the pavement", "No overtaking for the next mile", "The road is clear of road works"],
     "On a clearway you must not stop on the main carriageway during the times shown (at any time if no times are shown)."),
    ("What does a no waiting sign (blue with a red ring and one red diagonal) mean?", "You must not wait or park during the times shown",
     ["You must not stop for any reason at any time", "You must not drive faster than 30 mph", "You must give way to buses"],
     "No waiting usually lets you stop briefly to load or unload or to let passengers in or out, unless a plate forbids it."),
    ("What does a plain red ring with nothing inside mean?", "No vehicles, except bicycles being pushed",
     ["National speed limit applies", "Parking allowed", "End of all restrictions"], "This sign closes the road to all vehicles; you may push a bicycle."),
    ("What does a red circle with a white horizontal bar mean?", "No entry for vehicular traffic",
     ["No parking", "End of a one-way street", "No stopping at any time"], "No entry signs usually face traffic that would be going the wrong way along a one-way street."),
    ("What is the national speed limit for a car on a single carriageway road?", "60 mph",
     ["50 mph", "70 mph", "40 mph"], "For cars and motorcycles the national limit is 60 mph on single carriageways and 70 mph on dual carriageways and motorways."),
    ("What is the national speed limit for a car on a dual carriageway?", "70 mph",
     ["60 mph", "50 mph", "80 mph"], "A car may go at up to 70 mph on dual carriageways and motorways, unless signs show a lower limit."),
    ("What is the speed limit for a car towing a caravan on a motorway?", "60 mph",
     ["70 mph", "50 mph", "40 mph"], "Cars towing caravans or trailers: 50 mph on single carriageways and 60 mph on dual carriageways and motorways. They may not use the right-hand lane of a motorway with three or more lanes."),
    ("What does a blue circle with a white number 30 mean?", "Minimum speed 30 mph",
     ["Maximum speed 30 mph", "Advised speed 30 mph", "30 mph in fog only"], "A red ring with a number is a maximum; a blue circle with a number is a minimum speed, except where it is unsafe to go that fast."),
    ("What does a sign with two cars, one black and one red, inside a red ring mean?", "No overtaking",
     ["Two-way traffic", "Car park ahead", "Queues likely"], "You must not overtake moving vehicles until the restriction ends."),
    ("You see a blue sign with three white arrows in a circle. What should you do?", "Give way to traffic from your right and go round clockwise",
     ["Give way to traffic from your left", "Go round anticlockwise", "Stop and wait for a green light"], "This is a mini-roundabout sign. Treat it like a roundabout."),
    ("Who may lawfully direct you to stop?", "Police officers, traffic officers, DVSA officers and school crossing patrols",
     ["Any pedestrian", "Bus drivers", "Shop owners"], "You must obey signals given by the police and other authorised officers, and school crossing patrols."),
    ("A school crossing patrol shows a STOP sign. What must you do?", "Stop and wait until the patrol has moved out of the road",
     ["Slow down and drive round them", "Sound your horn", "Flash your headlights to thank them and go"], "You must stop when a school crossing patrol shows a STOP sign."),
    ("What does a white circle with a black diagonal band mean?", "The national speed limit applies",
     ["No vehicles", "End of a clearway", "End of the motorway"], "The national speed limit depends on the type of road and the vehicle."),
    ("What do smaller speed limit signs along a road (repeater signs) do?", "Remind you of the speed limit",
     ["Show a new, lower limit", "Show an advised speed only", "Apply only to lorries"], "Repeater signs remind you of the limit; they do not change it."),
    ("What does a ZONE sign with 20 in a red ring mean?", "You are entering a 20 mph zone",
     ["The road has 20 parking spaces", "There are road works for 20 miles", "There is a 20 tonne weight limit"],
     "In a 20 mph zone the limit applies to every road until you see an END sign."),
    ("A sign shows a bicycle in a red ring. What does it mean?", "No cycling",
     ["Cycle route ahead", "Cycles only", "Cycle parking"], "A red ring means not allowed. A cycle on a blue circle means a route for cycles only."),
    ("A sign shows a bicycle on a blue circle. What does it mean?", "Route for pedal cycles only",
     ["No cycling", "Cycle hire", "Cyclists dismount"], "Blue circles give positive orders: this route is only for pedal cycles."),
    ("What does a bus lane sign with times on it tell you?", "Only buses (and any others shown) may use the lane during those times",
     ["The lane is for buses at all times", "The lane is for parking at those times", "Buses must drive at those times only"],
     "Outside the times shown you may use the bus lane, unless signs or markings say otherwise."),
    ("You are driving at night on a road with street lights and no speed limit signs in England. What is the limit?", "30 mph",
     ["40 mph", "60 mph", "20 mph"], "In England a road with street lights usually has a 30 mph limit unless signs show otherwise. In Wales most of these roads are 20 mph."),
    ("What does a blue circle with a white arrow pointing down to the left mean?", "Keep left",
     ["Turn left ahead", "No left turn", "Left lane closing"], "Keep left signs are often on traffic islands: pass on the left of them."),
    ("What does a red ring around a U-shaped arrow with a red diagonal bar mean?", "No U-turns",
     ["U-turns allowed", "Turn round at the end of the road", "Two-way traffic"], "You must not turn round in the road here."),
    ("A sign says “No goods vehicles over 7.5 t” in a red ring. Does it stop you driving a car through?", "No, it applies to goods vehicles heavier than 7.5 tonnes",
     ["Yes, all vehicles are banned", "Yes, from 7.5 pm", "Only if you are towing"], "Weight limit signs apply only to the vehicles shown."),
    ("Which sign is the only one with eight sides?", "STOP", ["GIVE WAY", "No entry", "National speed limit"],
     "Only the STOP sign is an octagon."),
]
ORDER_TF = [
    "a red circle on a sign usually means something is [not allowed|compulsory|recommended|just ahead]",
    "a blue circle with no red ring usually gives [a positive instruction|a warning|directions|parking information]",
    "at a STOP sign you must [stop completely at the solid white line|slow down but need not stop if the road is clear|stop only if traffic is coming|sound your horn]",
    "at a GIVE WAY sign you must [give way to traffic on the major road|always stop completely|stop only at night|give way to traffic behind you]",
    "the STOP sign is the only sign shaped like [an octagon|a triangle|a circle|a square]",
    "the GIVE WAY sign is shaped like [an upside-down triangle|an octagon|a circle|a diamond]",
    "a plain red ring with nothing inside means [no vehicles except bicycles being pushed|no pedestrians|no stopping|national speed limit]",
    "a red circle with a white bar across it means [no entry for vehicular traffic|no stopping|no waiting|end of motorway]",
    "a white circle with a black diagonal band means the [national speed limit applies|road is closed|minimum speed ends|clearway ends]",
    "on a single carriageway the national speed limit for a car is [60 mph|50 mph|70 mph|40 mph]",
    "on a dual carriageway the national speed limit for a car is [70 mph|60 mph|50 mph|80 mph]",
    "on a motorway the national speed limit for a car is [70 mph|60 mph|80 mph|65 mph]",
    "a car towing a caravan on a single carriageway may go at up to [50 mph|60 mph|40 mph|70 mph]",
    "a car towing a caravan on a dual carriageway may go at up to [60 mph|70 mph|50 mph|40 mph]",
    "in England, roads with street lights usually have a speed limit of [30 mph|20 mph|40 mph|50 mph] unless signs show otherwise",
    "a blue circular sign with the number 30 means [a minimum speed of 30 mph|a maximum speed of 30 mph|30 mph advised in rain|30 mph on the next bend]",
    "a clearway sign means you must not [stop on the main carriageway|turn left|overtake|use your horn]",
    "a no waiting sign has [a blue background with a red ring and one red diagonal|a red background with a white bar|a white background with a black diagonal|a blue background with a white arrow]",
    "a no stopping sign has [a blue background with a red ring and a red cross|a red ring with nothing inside|a white circle with a black band|a red triangle]",
    "a plate below a sign [qualifies its message, for example with times|has no legal meaning|cancels the sign|applies only to lorries]",
    "a blue circle with a white arrow pointing down to the left means [keep left|turn left ahead|no left turn|left lane closed]",
    "a blue circle with three white arrows going round means [mini-roundabout|turn back|one-way system|no U-turns]",
    "at a mini-roundabout you give way to traffic from your [right|left|rear|front]",
    "a red ring around two cars, one red and one black, means [no overtaking|two-way traffic|car park|queues likely]",
    "signs giving orders are mostly [circular|triangular|rectangular|diamond-shaped]",
    "warning signs are mostly [triangular|circular|rectangular|octagonal]",
    "signs giving information are mostly [rectangular|circular|triangular|octagonal]",
    "when a school crossing patrol shows a STOP sign you must [stop|slow down and go round the patrol|sound your horn|flash your headlights]",
    "repeater signs for a speed limit are [smaller signs that remind you of the limit|signs that end the limit|only for lorries|advice only]",
    "a sign with the word ZONE and 20 shows [the start of a 20 mph zone|20 parking places|road works for 20 miles|a 20 tonne limit]",
    "outside the times shown on a bus lane sign you [may use the bus lane|must never use it|may use it only to overtake|may park in it all day]",
    "a bicycle on a blue circle means [a route for pedal cycles only|no cycling|cycle hire|cyclists must dismount]",
    "a bicycle in a red ring means [no cycling|cycle route ahead|cycles only|cycle parking]",
    "a person in a red ring means [no pedestrians|pedestrian crossing|pedestrians only|school ahead]",
    "the words EXCEPT FOR ACCESS let you drive in [only to reach somewhere on that road|to avoid traffic jams|at any time|only on Sundays]",
]


def nsl(R, lv):
    roads = [("a single carriageway road", 60, 50), ("a dual carriageway", 70, 60), ("a motorway", 70, 60)]
    road, car_l, tow = R.choice(roads)
    towing = R.random() < 0.4
    a = tow if towing else car_l
    who = "a car towing a caravan" if towing else "a car"
    w = [str(x) + " mph" for x in (30, 40, 50, 60, 70) if x != a]
    R.shuffle(w)
    q = S.one("national-speed-limit") + "You pass this sign on %s. What is the highest speed you may drive in %s?" % (road, who)
    return item(q, "%d mph" % a, w[:3],
                "The national limit for cars is 60 mph on single carriageways and 70 mph on dual carriageways and motorways. "
                "Cars towing caravans or trailers: 50 mph on single carriageways and 60 mph on dual carriageways and motorways.")


def speed_ring(R, lv):
    v = R.choice([20, 30, 40, 50, 60])
    if R.random() < 0.5:
        g = S.ring(S.T(50, 63, str(v), 36))
        a = "The maximum speed is %d mph." % v
        w = ["The minimum speed is %d mph." % v, "%d mph is advised only in bad weather." % v, "The road is %d miles long." % v]
        note = "A number in a red ring is a maximum speed limit. Drive slower when conditions call for it."
    else:
        v = R.choice([20, 30, 40])
        g = S.blue(S.T(50, 63, str(v), 36, S.WHT))
        a = "You must not drive slower than %d mph unless it is unsafe." % v
        w = ["You must not drive faster than %d mph." % v, "%d mph is the speed for lorries only." % v, "The next junction is %d yards away." % v]
        note = "A number on a blue circle is a minimum speed."
    svg = "<div class='qfig'><svg viewBox='0 0 100 100' width='140' role='img' aria-label='road sign'>%s</svg></div>" % g
    return item(svg + "What does this sign mean?", a, w, note)


# ================================================================ warning signs
WARN_QA = [
    ("What shape are most warning signs?", "Triangular", ["Circular", "Rectangular", "Octagonal"],
     "Warning signs are mostly red-bordered triangles; they tell you about a hazard ahead."),
    ("What should you do when you see a warning sign?", "Slow down if needed and look for the hazard it shows",
     ["Speed up to pass the hazard quickly", "Stop at the sign every time", "Ignore it unless you see the hazard"], "Warning signs give you time to react to a hazard ahead."),
    ("You see a sign for a level crossing without a barrier or gate. What does it show?", "A steam locomotive",
     ["A gate", "A modern train", "A tram"], "The locomotive symbol warns of a level crossing without barriers; the gate symbol warns of one with barriers or gates."),
    ("At a level crossing the amber light comes on, followed by flashing red lights. What must you do?", "Stop and wait behind the white line",
     ["Speed up and cross before the barriers come down", "Zigzag round the half barriers", "Cross if you cannot see a train"],
     "Amber then flashing red lights mean a train is coming. You must stop."),
    ("A train has passed a level crossing but the red lights keep flashing. What should you do?", "Keep waiting; another train may be coming",
     ["Cross now that the train has gone", "Drive round the barriers", "Sound your horn and go"], "If the lights keep flashing, another train is coming. Wait until they go out and the barriers rise."),
    ("You break down on a level crossing. What should you do first?", "Get everyone out of the vehicle and clear of the crossing",
     ["Try to restart the engine again and again", "Push the car across with passengers inside", "Wait in the car for help"],
     "Get everyone out and away, then use the railway telephone to tell the signal operator. Move the vehicle only if there is time."),
    ("What does a triangle with a snowflake mean?", "Risk of ice", ["Snow chains must be used", "Ski area ahead", "Air conditioning available"],
     "Slow down and drive gently; ice is likely in cold weather, especially in shaded places and on bridges."),
    ("What does a warning sign with a hump-shaped line mean?", "Hump bridge", ["Speed hump", "Uneven road", "Steep hill"],
     "A hump-back bridge can hide oncoming vehicles; slow down."),
    ("What does a triangle with a black slope and “10%” mean?", "A steep hill", ["A 10% chance of rain", "A 10 mph speed limit", "A toll road"],
     "A gradient of 10% means the road rises or falls 1 metre for every 10 metres. Use a lower gear."),
    ("What should you do before going down a steep hill?", "Select a lower gear to help control your speed",
     ["Put the car in neutral", "Turn off the engine", "Ride the brakes all the way down"], "A lower gear uses engine braking and stops your brakes from overheating."),
    ("What does a triangle with two children in it warn you about?", "Children going to or from school",
     ["A playground ahead", "A school bus stop", "A children’s hospital"], "Drive slowly and watch for children crossing near the school."),
    ("What does a triangle with a person walking warn you about?", "Pedestrians in the road ahead, often where there is no pavement",
     ["A zebra crossing only", "A pedestrian zone where cars are banned", "A school crossing patrol"], "Slow down and give people walking plenty of room."),
    ("What does a triangle with an exclamation mark mean?", "Other danger; a plate below says what it is",
     ["A dangerous junction", "Speed camera", "Police checkpoint"], "Read the plate under it, for example “Hidden dip” or “Accident”."),
    ("What does a triangle showing a traffic light warn you about?", "Traffic signals ahead", ["A pedestrian crossing", "Road works", "A level crossing"],
     "Be ready to stop at the lights."),
    ("What does a triangle showing a car with skid marks mean?", "Slippery road", ["Car wash", "Uneven road", "Race track"],
     "Slow down and avoid harsh braking, steering and acceleration."),
    ("What does a road narrows sign tell you?", "The road ahead becomes narrower", ["The road ahead is closed", "There is a bridge with a weight limit", "Lanes merge into a motorway"],
     "Watch for oncoming traffic and let it through if there is not room for both."),
    ("What does a triangle with a crossroads symbol mean?", "Crossroads ahead", ["Hospital ahead", "First aid post", "Railway crossing"],
     "Slow down and watch for traffic from both sides. The thicker line shows the road with priority."),
    ("On a junction warning sign, what does a thicker line show?", "The road that has priority", ["The road that is closed", "The road with a lower limit", "The road for lorries only"],
     "The priority through route is shown by the broader line."),
    ("What does a triangle with a gate symbol warn you of?", "A level crossing with a barrier or gate",
     ["A field gate across the road", "A cattle grid", "A toll booth"], "Look out for warning lights and barriers."),
    ("What should you do when you see a sign for wild animals (a deer)?", "Slow down and watch for animals running into the road",
     ["Sound your horn to scare them away", "Use full beam in daylight", "Speed up to pass the area"], "Deer often cross in groups, especially at dawn and dusk."),
    ("What does a triangle showing a cow warn you about?", "Farm animals likely in the road", ["A farm shop", "A market", "Wild animals"],
     "Drive slowly and give animals plenty of room. Do not sound your horn or rev your engine."),
    ("What does a triangle showing a horse and rider warn you about?", "Accompanied horses or ponies likely in the road", ["Riding school entrance", "Horse racing", "A horse-drawn bus"],
     "Slow down to no more than 10 mph and pass at least 2 metres away when you see a horse."),
    ("What does a sign showing a car falling off a quay mean?", "Quayside or river bank", ["Car ferry", "Flooded road", "Road closed"],
     "The road ends at water ahead; take great care, especially in the dark."),
    ("What does a triangle with a road and the words “Traffic queues likely” warn you about?", "Queues may form ahead, so be ready to stop",
     ["You must join a queue", "Toll booths ahead", "Parking ahead"], "Slow down and keep your distance."),
    ("What should you do when you see a “Road works” sign?", "Slow down, obey any temporary limits and watch for workers",
     ["Speed up to get past the works", "Change lanes at the last moment", "Drive on the hard shoulder"], "Temporary limits at road works are mandatory."),
    ("What does a sign with a picture of falling rocks mean?", "Falling or fallen rocks", ["Quarry entrance", "Gravel for sale", "Landslide cleared"],
     "Watch for rocks in the road and take care, especially after heavy rain."),
    ("Where are you most likely to find a sign for a side wind?", "On exposed roads such as bridges and high open roads", ["In tunnels", "In town centres", "In car parks"],
     "Strong side winds can push high-sided vehicles, cyclists and motorcyclists off course."),
    ("What does a triangle showing an aeroplane warn you about?", "Low-flying aircraft or sudden aircraft noise", ["Airport car parks", "Air show", "Helicopter landing pad"],
     "The noise can startle you; keep calm and keep control."),
]
WARN_TF = [
    "warning signs are mostly [triangular|circular|rectangular|octagonal]",
    "a triangle with a snowflake means [risk of ice|snow chains must be used|ski area|cold drinks]",
    "a triangle with a steam locomotive warns of [a level crossing without barrier or gate|a railway museum|a station car park|a tram route]",
    "a triangle with a gate symbol warns of [a level crossing with a barrier or gate|a cattle grid|a farm entrance|a toll]",
    "at a level crossing, flashing red lights mean [you must stop|you may go with care|the crossing is broken|slow down only]",
    "if the red lights keep flashing after a train has passed you should [keep waiting|cross at once|drive round the barrier|sound your horn]",
    "a gradient of 10% means the road rises or falls 1 metre for every [10 metres|100 metres|1 metre|1 kilometre]",
    "before going down a steep hill you should [select a lower gear|select neutral|switch off the engine|brake hard all the way]",
    "a triangle with an exclamation mark means [other danger, shown on a plate below|end of all restrictions|police checkpoint|speed camera]",
    "on a junction warning sign the thicker line shows the [road with priority|road that is closed|road for buses|road with a lower limit]",
    "a triangle showing a horse and rider warns of [horses or ponies in the road|a riding school car park|a race course|horse boxes]",
    "when passing a horse you should drive at no more than [10 mph|20 mph|30 mph|5 mph]",
    "you should leave at least [2 metres|1 metre|half a metre|50 centimetres] when passing a horse",
    "a triangle showing two children warns of [children going to or from school|a playground|a toy shop|a nursery car park]",
    "a triangle showing a car with skid marks means [slippery road|car wash|uneven road|race track]",
    "a hump bridge sign shows [a hump-shaped line|two humps|a person on a bridge|a boat]",
    "a road narrows sign warns that [the road ahead gets narrower|the road ahead is closed|you must turn round|lanes are added]",
    "a triangle with a traffic light warns of [traffic signals ahead|a pedestrian crossing|road works|a railway]",
    "a sign showing a car falling into water warns of a [quayside or river bank|car ferry|flooded road|swimming pool]",
    "on an exposed bridge you should watch out for [strong side winds|ice cream vans|falling trees only|speed bumps]",
    "when you see a triangle for wild animals you should [slow down and watch for animals|use your horn|speed up|use full beam in daylight]",
    "deer are most likely to cross roads around [dawn and dusk|midday|midnight only|lunchtime]",
    "when passing farm animals you should [drive slowly and not sound your horn|rev your engine|sound your horn|flash your lights]",
    "temporary speed limits at road works are [mandatory|only advised|only for lorries|only at night]",
    "a triangle showing a car on a slope of 10% warns of [a steep hill|a speed limit|a toll|rain]",
    "you break down on a level crossing; first you should [get everyone out and clear of the crossing|try to restart the engine|phone a friend|wait in the car]",
    "after getting everyone out at a broken-down level crossing you should [use the railway telephone|push the car with the engine running|wait for a train|flag down a bus]",
    "a sign with an aeroplane warns of [low-flying aircraft or sudden noise|an airport car park|an air show|a helicopter pad]",
    "a falling rocks sign means [rocks may be in the road|a quarry is ahead|gravel is for sale|a landslide has been cleared]",
    "the uneven road sign shows [a wavy line|a slope|a bridge|two cars]",
]


def light_hint(R, lv):
    """which warning sign would you expect before this hazard?"""
    pairs = [("a set of traffic lights", "traffic-signals"), ("a level crossing with barriers", "level-crossing-barrier"),
             ("a level crossing with no barriers", "level-crossing-no-barrier"), ("a roundabout", "roundabout-ahead"),
             ("a hump-back bridge", "hump-bridge"), ("a T-junction", "t-junction"), ("a road that gets narrower", "road-narrows"),
             ("an icy stretch of road", "ice"), ("a steep downhill gradient", "steep-hill-down"), ("a school", "children"),
             ("a cycle route crossing", "cycle-route"), ("road works", "road-works"), ("a bumpy road surface", "uneven-road"),
             ("a road that bends to the right", "bend-right"), ("crossroads", "crossroads")]
    h, k = R.choice(pairs)
    order = [k] + R.sample([x for x in WARN if x != k], 3)
    R.shuffle(order)
    letter = "ABCD"[order.index(k)]
    it = item("Which sign warns you of %s ahead?%s" % (h, S.board(order)), letter, [x for x in "ABCD" if x != letter],
              "Sign %s is “%s”." % (letter, S.SIGNS[k]["name"]))
    it["key"] = ",".join(order)
    return it


# ================================================================ direction and information signs
INFO_QA = [
    ("What colour are direction signs on motorways?", "Blue", ["Green", "Brown", "White"], "Motorway signs have a blue background."),
    ("What colour are direction signs on primary routes?", "Green, with route numbers in yellow", ["Blue", "Brown", "White with a black border"],
     "Primary routes (main A roads) have green signs with yellow route numbers."),
    ("What colour are signs on non-primary and local routes?", "White with a black border", ["Green", "Blue", "Brown"],
     "Non-primary and local roads have white signs with black borders."),
    ("What does a brown direction sign show?", "The way to a tourist attraction", ["A motorway", "A hospital", "Road works"],
     "Brown signs point to tourist attractions such as castles, parks and museums."),
    ("What does a yellow sign with black lettering usually show?", "A temporary route, for example a diversion or road works", ["A motorway exit", "A tourist attraction", "A school"],
     "Temporary signs are yellow with black lettering."),
    ("On a motorway sign, what does a number on a black background show?", "The junction number", ["The speed limit", "The distance in miles", "The number of lanes"],
     "Junction numbers are shown in a black box. They help you plan your exit."),
    ("What do countdown markers on the approach to a motorway exit show?", "The distance to the exit: each bar is about 100 yards",
     ["The number of lanes ahead", "The speed you should drop to", "The distance to the next service area"],
     "Three bars mean about 300 yards to the exit, two bars 200 yards and one bar 100 yards."),
    ("What does a blue rectangular sign with a white upward arrow mean?", "One-way traffic", ["Ahead only", "Motorway ahead", "Keep straight on for the hospital"],
     "A blue rectangle with an arrow shows a one-way street. A blue circle with an arrow is an order (ahead only)."),
    ("What does a blue sign with a white “T” and a red bar mean?", "No through road", ["T-junction ahead", "Tram stop", "Toll road"],
     "There is no way out at the other end for vehicles."),
    ("What does a blue sign with a large white P mean?", "Parking place", ["Police station", "Petrol station", "Pedestrian zone"], "Keep to any time limits shown."),
    ("What does a blue sign with a large white H mean?", "Hospital ahead", ["Hotel", "Heliport", "Hump bridge"], "Hospital signs help you find emergency care."),
    ("What does a blue square sign with a motorway symbol under a bridge mean?", "Start of motorway regulations", ["Motorway services", "Tunnel ahead", "End of motorway"],
     "From this sign, motorway rules apply, including the national speed limit unless signs show otherwise."),
    ("What does the motorway symbol with a red diagonal bar mean?", "End of motorway regulations", ["Motorway closed", "No entry for learners", "Motorway services closed"],
     "Be ready for a lower speed limit and different rules ahead."),
    ("On a motorway, what does a red cross on a sign above a lane mean?", "Do not drive in that lane", ["The lane is for buses", "Speed camera", "First aid post"],
     "A red X shows a closed lane, often because of an incident or a broken-down vehicle. Driving in it is an offence."),
    ("What are variable message signs used for?", "To give up-to-date information about delays, incidents and weather",
     ["To advertise services", "To show the time", "To show the temperature only"], "Read them early and follow any instructions."),
    ("What do signs with black diversion symbols such as a square or triangle on a yellow patch show?", "A diversion route to follow",
     ["A tourist route", "A cycle route", "A route for lorries only"], "Follow the same symbol until you rejoin your route."),
    ("On a motorway, how often are marker posts placed?", "About every 100 metres", ["Every mile", "Every 10 metres", "Every kilometre"],
     "Marker posts on the hard shoulder edge show the direction to the nearest emergency telephone."),
    ("What does an arrow on a motorway marker post show?", "The direction of the nearest emergency telephone", ["The next exit", "The direction of traffic", "The nearest services"],
     "Walk along the hard shoulder side, behind the barrier, in the direction of the arrow."),
    ("What does a blue sign with a white arrow and a smaller red arrow mean?", "You have priority over vehicles coming towards you",
     ["You must give way to oncoming vehicles", "No overtaking", "One-way traffic ends"], "The large white arrow is your direction. A red circle with arrows means the opposite: give way to oncoming traffic."),
    ("On a direction sign, what are distances usually shown in?", "Miles", ["Kilometres", "Metres", "Minutes"], "UK road signs show distances in miles and yards."),
    ("On a motorway sign, what does “The NORTH” mean?", "The motorway leads towards the north of the country", ["The road ends in the north of the town", "Only northbound lorries may use it", "Turn north at the next junction"],
     "Motorway signs often show general directions as well as places."),
    ("What does a sign with an advisory speed on a lane above a motorway mean?", "It is a speed limit you must keep to while it shows",
     ["It is advice only", "It applies only to the hard shoulder", "It applies only to lorries"], "Speed limits shown in a red ring on gantries are mandatory."),
    ("Where would you find green signs with white and yellow text?", "On primary routes", ["On motorways", "On local roads", "At tourist sites"],
     "A blue panel on a green sign means a motorway can be reached from that route."),
    ("What does a sign showing a bed or knife and fork on a blue background show?", "Services such as lodging or food", ["A camp site only", "Road works", "A picnic area only"],
     "Service signs show facilities ahead."),
    ("What is a lane gain or lane drop shown on a motorway direction sign?", "Whether a lane is added or ends at the junction",
     ["The speed in each lane", "Lanes for heavy lorries", "Toll lanes"], "Move to the right lane early if your lane leaves the motorway."),
]
INFO_TF = [
    "motorway direction signs have a [blue|green|brown|yellow] background",
    "primary route direction signs have a [green|blue|white|brown] background",
    "non-primary and local route signs are [white with a black border|green|blue|brown]",
    "brown signs show the way to [tourist attractions|motorways|hospitals|road works]",
    "temporary signs for diversions and road works are [yellow with black writing|brown with white writing|blue with white writing|red with white writing]",
    "on a motorway sign the junction number is shown on [a black background|a red background|a brown background|a green background]",
    "each bar on a countdown marker is about [100 yards|10 yards|1 mile|1 kilometre]",
    "three bars on a countdown marker mean the exit is about [300 yards|3 miles|30 yards|3 kilometres] away",
    "a blue rectangle with a white upward arrow means [one-way traffic|ahead only|end of motorway|hospital]",
    "a blue circle with a white upward arrow means [ahead only|one-way traffic|motorway ahead|minimum speed]",
    "a blue sign with a white T and a red bar means [no through road|T-junction|tram stop|toll road]",
    "a red cross shown above a motorway lane means [do not drive in that lane|the lane is for buses|speed camera|first aid post]",
    "marker posts on a motorway are about [100 metres|1 mile|10 metres|1 kilometre] apart",
    "an arrow on a motorway marker post points to the [nearest emergency telephone|next exit|nearest services|next bridge]",
    "distances on UK road signs are shown in [miles|kilometres|minutes|metres]",
    "a speed limit shown in a red ring above a motorway lane is [mandatory|advice only|for lorries only|for the hard shoulder only]",
    "variable message signs give [up-to-date information about traffic and weather|adverts|the time only|the temperature only]",
    "a blue panel on a green direction sign shows [a route to a motorway|a tourist attraction|a local road|a toll road]",
    "a blue sign with a large white P means [parking|police|petrol|pedestrians]",
    "a blue sign with a large white H means [hospital|hotel|heliport|hump bridge]",
    "the motorway symbol with a red bar across it means [end of motorway regulations|motorway closed|no learners|services closed]",
    "a blue sign with a big white arrow and a small red arrow means you [have priority over oncoming vehicles|must give way to oncoming vehicles|may not overtake|are on a one-way road]",
    "diversion routes can be shown by [black symbols such as a square or triangle|green arrows|brown flags|red numbers]",
]


def colour_route(R, lv):
    k = R.choice(["motorway-direction", "primary-route", "local-route", "tourist", "one-way-street", "no-through-road", "parking", "hospital", "countdown",
                  "start-motorway", "end-motorway"])
    a = cap(S.SIGNS[k]["meaning"])
    w = near(R, [cap(S.SIGNS[x]["meaning"]) for x in INFO if x != k], a)
    return item(S.one(k) + "What does this sign tell you?", dot(a), [dot(x) for x in w], "This is the “%s” sign: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))


def countdown(R, lv):
    bars = R.choice([1, 2, 3])
    a = "About %d yards" % (100 * bars)
    w = ["About %d yards" % (100 * x) for x in (1, 2, 3, 4) if x != bars] + ["About %d mile%s" % (bars, "" if bars == 1 else "s")]
    R.shuffle(w)
    return item("On a motorway you pass a countdown marker with %d bar%s. About how far away is the exit?" % (bars, "" if bars == 1 else "s"), a, w[:3],
                "Each bar on a countdown marker stands for about 100 yards, so %d bar%s means about %d yards." % (bars, "" if bars == 1 else "s", 100 * bars))


# ================================================================ road markings, lights and crossings
MARK_QA = [
    ("What does a double solid white line along the middle of the road mean?", "You must not cross or straddle it, with a few exceptions",
     ["You may overtake if the road is clear", "It is only advice", "It marks a bus lane"],
     "You may cross it to turn into a side road or property, to pass a stationary vehicle, or to overtake a cyclist, horse or road maintenance vehicle going at 10 mph or less."),
    ("What does a long white line with short gaps (a hazard warning line) mean?", "There is a hazard ahead; do not cross unless you can see the road is clear well ahead",
     ["You must never cross it", "It marks a cycle lane", "It shows the edge of the road"], "Hazard lines are longer than ordinary lane lines and warn of junctions or bends."),
    ("What do double yellow lines along the edge of the road mean?", "No waiting at any time", ["No waiting during the times shown on a plate", "No stopping for buses", "Parking for permit holders"],
     "You may usually stop briefly to load or unload or to let passengers in or out, unless there are also loading restrictions."),
    ("What does a single yellow line along the edge of the road mean?", "No waiting during the times shown on nearby plates", ["No waiting at any time", "No stopping at any time", "Parking for disabled drivers only"],
     "Check the plate for the times. Outside them you may park, unless other rules apply."),
    ("What do yellow marks on the kerb (kerb blips) show?", "Loading restrictions", ["The edge of a bus lane", "Places for disabled parking", "Speed bumps ahead"],
     "One mark means no loading at the times shown; two marks mean no loading at any time."),
    ("What do double red lines along the edge of the road mean?", "No stopping at any time on a red route", ["Parking for buses only", "No overtaking", "Taxi rank"],
     "Red routes keep traffic moving: you must not stop, even to load or set down passengers, except in marked bays."),
    ("What do white zigzag lines at a pedestrian crossing mean?", "No parking and no overtaking the leading vehicle near the crossing",
     ["You may park for up to 5 minutes", "Only buses may stop here", "Pedestrians must cross on the zigzags"], "You must not park on them or overtake the moving vehicle nearest the crossing."),
    ("What does a yellow box junction (criss-cross lines) mean?", "Do not enter unless your exit is clear",
     ["Do not stop for any reason", "Only buses may enter", "Give way to traffic from the left"],
     "You may wait in the box when turning right if you are only stopped by oncoming traffic or by other vehicles waiting to turn right."),
    ("What does an advanced stop line with a cycle symbol let cyclists do?", "Wait in front of other traffic at the lights",
     ["Ride through red lights", "Park their cycles", "Use the pavement"], "Drivers must stop at the first white line and not enter the cyclists’ box when the lights are red."),
    ("What colour are reflective studs between the left edge of the road and the hard shoulder?", "Red", ["White", "Amber", "Green"],
     "Red studs mark the left edge; amber mark the central reservation; white mark lanes; green mark slip roads and lay-bys."),
    ("What colour are reflective studs next to the central reservation of a motorway?", "Amber", ["Red", "White", "Green"],
     "Amber studs are between the right-hand lane and the central reservation."),
    ("What colour are reflective studs at motorway slip roads and lay-bys?", "Green", ["Red", "Amber", "Blue"],
     "Green studs mark where you can leave or join the main carriageway, at slip roads and lay-bys."),
    ("What colour are reflective studs between motorway lanes?", "White", ["Red", "Amber", "Green"], "White studs separate the lanes."),
    ("At traffic lights, what does red and amber together mean?", "Stop; do not go until green shows", ["Go if the road is clear", "Get ready to go and start moving", "Prepare to stop"],
     "Red and amber together come before green. You must not go until green shows."),
    ("At traffic lights, what does amber on its own mean?", "Stop at the stop line, unless you are so close that stopping might cause a collision",
     ["Speed up to get through", "Go if no one is waiting", "Get ready to go"], "Amber comes after green and before red."),
    ("What does a green filter arrow mean?", "You may go in the direction of the arrow, even if other lights show red",
     ["You must turn in that direction", "Wait until the arrow goes out", "Only buses may go"], "Only go in the direction of the arrow, and only if the way is clear."),
    ("At a pelican crossing, what does a flashing amber light mean?", "Give way to pedestrians on the crossing; go if it is clear",
     ["Stop and wait for green", "Speed up before it turns red", "Pedestrians must stop crossing"], "Flashing amber is only found at pelican crossings."),
    ("At a zebra crossing, when must you give way?", "When a pedestrian has moved onto the crossing", ["Only when the lights are red", "Only to children", "Only if they wave you down"],
     "Look out for people waiting to cross and be ready to stop. You must give way once they have stepped onto it."),
    ("Which crossing is used by cyclists and pedestrians together?", "A toucan crossing", ["A pelican crossing", "A zebra crossing", "A pegasus crossing"],
     "“Two can” cross: pedestrians and cyclists."),
    ("Which crossing has extra-high push buttons for horse riders?", "A pegasus (equestrian) crossing", ["A toucan crossing", "A puffin crossing", "A zebra crossing"],
     "Pegasus crossings have high controls for riders on horseback."),
    ("How does a puffin crossing differ from a pelican crossing?", "Sensors keep the red light on while people are crossing, and there is no flashing amber",
     ["It has flashing amber lights", "It has no lights at all", "It is only for horses"], "Puffin crossings use the normal light sequence controlled by sensors."),
    ("What are the flashing amber globes at a zebra crossing called?", "Belisha beacons", ["Pelican lights", "Toucan lamps", "Hazard beacons"],
     "Zebra crossings have black and white stripes and flashing amber Belisha beacons."),
    ("Why must you not wait on a crossing in a queue of traffic?", "It blocks people who want to cross", ["It is bad for the brakes", "It makes the lights change", "It wastes fuel"],
     "Keep crossings clear in queues."),
    ("You see flashing red lights at a fire station or a swing bridge. What must you do?", "Stop", ["Slow down and go on", "Flash your lights", "Sound your horn"],
     "Alternately flashing red lights mean you must stop: at level crossings, lifting bridges, airfields and fire stations."),
    ("What does a solid white line across the road at a junction mean?", "You must stop (a STOP sign line)", ["Give way", "Bus stop", "Speed hump ahead"],
     "A solid line goes with a STOP sign. Broken double lines mean give way."),
    ("What do two broken white lines across the road at a junction mean?", "Give way to traffic on the major road", ["You must stop", "Pedestrian crossing", "Cycle lane ends"],
     "You need not stop if the road is clear."),
    ("What does a lane marked with a solid white line and a cycle symbol mean?", "A cycle lane you must not drive or park in during its hours",
     ["A lane you may use if it is clear", "A bus stop", "A lane for motorcycles"], "If the line is broken, do not drive or park in it unless you cannot avoid it."),
    ("What does “KEEP CLEAR” written on the road mean?", "Do not stop in the marked area", ["You may park there briefly", "Buses only", "Give way to traffic"],
     "It keeps entrances, such as for fire stations or side roads, open."),
]
MARK_TF = [
    "double solid white lines in the centre of the road mean you [must not cross or straddle them, with a few exceptions|may cross if it is clear|must stop|may park on them]",
    "you may cross a solid white line to overtake a cyclist, horse or road maintenance vehicle going at [10 mph or less|20 mph or less|30 mph or less|any speed]",
    "a long white line with short gaps in the centre of the road is a [hazard warning line|lane line|bus lane line|cycle lane line]",
    "double yellow lines mean [no waiting at any time|no waiting at the times shown|no stopping for buses|permit parking]",
    "a single yellow line means [no waiting during the times shown on a plate|no waiting at any time|no stopping at any time|disabled parking]",
    "two yellow marks on the kerb mean [no loading at any time|no loading at the times shown|loading allowed|bus stop]",
    "double red lines mean [no stopping at any time|no waiting at the times shown|bus lane|taxi rank]",
    "zigzag lines at a pedestrian crossing mean [no parking and no overtaking the leading vehicle|parking for 5 minutes|bus stop|cycle lane]",
    "you must not enter a yellow box junction unless [your exit is clear|the lights are green|you are turning left|there is a bus behind you]",
    "red reflective studs mark the [left edge of the carriageway|central reservation|lanes|slip roads]",
    "amber reflective studs mark the [central reservation side|left edge|lanes|lay-bys]",
    "green reflective studs mark [slip roads and lay-bys|the central reservation|the left edge|lanes]",
    "white reflective studs mark [the lanes|the left edge|slip roads|the central reservation]",
    "red and amber together at traffic lights mean [stop and do not go until green shows|go if clear|prepare to stop|filter left]",
    "amber on its own means [stop unless stopping might cause a collision|go faster|get ready to go|turn left only]",
    "a flashing amber light at a pelican crossing means [give way to pedestrians on the crossing|stop and wait|speed up|pedestrians must stop]",
    "a crossing used by both cyclists and pedestrians is a [toucan crossing|pelican crossing|zebra crossing|pegasus crossing]",
    "a crossing with high buttons for horse riders is a [pegasus crossing|toucan crossing|puffin crossing|zebra crossing]",
    "a puffin crossing has [no flashing amber phase|a flashing amber phase|no lights|only beacons]",
    "the flashing amber globes at a zebra crossing are called [Belisha beacons|pelican lights|toucan lamps|hazard beacons]",
    "at a zebra crossing you must give way once a pedestrian [has moved onto the crossing|waves at you|has crossed|is on the pavement]",
    "alternately flashing red lights mean you must [stop|slow down|go with care|sound your horn]",
    "a solid white line across a junction goes with a [STOP sign|GIVE WAY sign|bus stop|cycle lane]",
    "two broken white lines across a junction mean [give way|stop|bus lane ends|cycle lane]",
    "at an advanced stop line, drivers must stop at [the first white line|the second white line|the cyclists’ box|the kerb]",
    "a green filter arrow means you may go [in the direction of the arrow if the way is clear|straight on only|in any direction|only after red]",
    "KEEP CLEAR written on the road means [do not stop in the marked area|park briefly|buses only|give way]",
    "the sequence of UK traffic lights is red, [red and amber|amber|flashing amber|green] then green",
]


def studs(R, lv):
    cs = [("red", "the left edge of the carriageway"), ("amber", "the edge next to the central reservation"),
          ("white", "the lines between lanes"), ("green", "the edge at slip roads and lay-bys")]
    c, w_ = R.choice(cs)
    if R.random() < 0.5:
        w = [x[1] for x in cs if x[0] != c]
        R.shuffle(w)
        return item("On a motorway at night, what do %s reflective studs mark?" % c, cap(w_), [cap(x) for x in w], "Red: left edge. Amber: central reservation. White: lane lines. Green: slip roads and lay-bys.")
    w = [cap(x[0]) for x in cs if x[0] != c]
    return item("What colour are the reflective studs that mark %s of a motorway?" % w_, cap(c), w, "Red: left edge. Amber: central reservation. White: lane lines. Green: slip roads and lay-bys.")


CROSS = [("zebra", "black and white stripes with flashing amber beacons", "give way when someone has moved onto the crossing"),
         ("pelican", "lights controlled by pedestrians, with a flashing amber phase", "on flashing amber, give way to anyone still crossing"),
         ("puffin", "lights with sensors that watch people crossing, and no flashing amber", "wait while red shows; it stays red until people have crossed"),
         ("toucan", "lights for cyclists and pedestrians together", "expect cyclists as well as pedestrians to cross"),
         ("pegasus", "lights with high push buttons for horse riders", "expect horses and riders to cross")]


def crossing(R, lv):
    nm, look, rule = R.choice(CROSS)
    k = R.randrange(3)
    if k == 0:
        w = [x[0] + " crossing" for x in CROSS if x[0] != nm]
        R.shuffle(w)
        return item("Which crossing has %s?" % look, cap(nm) + " crossing", [cap(x) for x in w[:3]], "A %s crossing has %s." % (nm, look))
    if k == 1:
        w = [x[1] for x in CROSS if x[0] != nm]
        R.shuffle(w)
        return item("What is special about a %s crossing?" % nm, cap(look), [cap(x) for x in w[:3]], "A %s crossing has %s." % (nm, look))
    w = [x[2] for x in CROSS if x[0] != nm]
    R.shuffle(w)
    return item("You are approaching a %s crossing. What should you remember?" % nm, cap(rule), [cap(x) for x in w[:3]], "At a %s crossing: %s." % (nm, rule))


# ---------- scenario makers (big pools) ----------
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def _hm(h):
    return "%d %s" % (h % 12 or 12, "am" if h < 12 else "pm")


def parking_scene(R, lv):
    line = R.choice(["double yellow lines", "a single yellow line", "a single yellow line", "double red lines", "a single red line"])
    d0, d1 = R.choice([(0, 4), (0, 5), (0, 6)])
    h0, h1 = R.choice([(8, 18), (7, 19), (8, 17), (9, 17)])
    day = R.randrange(7)
    hour = R.choice(range(6, 23))
    act = R.choice(["park for an hour", "stop briefly to let a passenger get out"])
    plate = "%s–%s %s–%s" % (DAYS[d0][:3], DAYS[d1][:3], _hm(h0), _hm(h1))
    inside = d0 <= day <= d1 and h0 <= hour < h1
    when = "It is %s at %s." % (DAYS[day], _hm(hour))
    timed = line.startswith("a single")
    if line == "double yellow lines":
        ok = act.startswith("stop")
        why = "Double yellow lines mean no waiting at any time, but you may usually stop briefly to set down or pick up passengers."
    elif line == "double red lines":
        ok = False
        why = "Double red lines mean no stopping at any time, not even to set down passengers."
    elif line == "a single red line":
        ok = not inside
        why = "A single red line means no stopping during the times shown on the plate (%s)." % plate
    else:
        ok = act.startswith("stop") or not inside
        why = "A single yellow line means no waiting during the times shown on the plate (%s); you may usually stop briefly for passengers." % plate
    a = "Yes" if ok else "No"
    q = "The kerb has %s%s. %s You want to %s. Is this allowed?" % (line, " and a plate reading “%s”" % plate if timed else "", when, act)
    w = ["No", "Only with hazard lights on", "Only if you stay in the car"] if ok else ["Yes", "Only with hazard lights on", "Only if you stay in the car"]
    return item(q, a, w, why + (" " if timed else "") + ("The time is inside those hours." if timed and inside else ("The time is outside those hours." if timed else "")))


def light_scene(R, lv):
    states = [("red", "red"), ("red and amber", "ra"), ("green", "green"), ("amber on its own, and you are still far from the stop line", "amber_far"),
              ("amber on its own, and you are so close that braking hard might cause a crash", "amber_close"),
              ("red with a green filter arrow pointing left", "filter")]
    nm, k = R.choice(states)
    mv = R.choice(["go straight on", "turn left", "turn right"])
    sit = R.choice(["The road ahead is clear.", "A pedestrian is still crossing the road you want to enter.", "Traffic is queuing beyond the junction and there is no room for you."])
    acts = {"wait": "Stop at the stop line and wait", "go": "Go, checking the way is clear", "ped": "Wait for the pedestrian, then go",
            "room": "Wait at the stop line until there is room beyond the junction", "stopsafe": "Stop at the stop line", "through": "Go on carefully, as stopping would be unsafe"}
    if k in ("red", "ra"):
        r = "wait"
    elif k == "amber_far":
        r = "stopsafe"
    elif k == "amber_close":
        r = "through"
    elif k == "filter" and mv != "turn left":
        r = "wait"
    else:
        r = "go"
        if "pedestrian" in sit and mv != "go straight on":
            r = "ped"
        if "queuing" in sit:
            r = "room"
    a = acts[r]
    clash = {"wait": {"stopsafe", "room"}, "stopsafe": {"wait", "room"}, "room": {"wait", "stopsafe"}, "ped": set(), "go": set(), "through": set()}[r]
    w = [v for x, v in acts.items() if x != r and x not in clash]
    R.shuffle(w)
    why = {"wait": "You must not go on red or red and amber (a filter arrow lets you go only in its direction).",
           "stopsafe": "Amber means stop, unless you are so close that stopping might cause a collision.",
           "through": "If you are so close that stopping might cause a collision, you may go on with care.",
           "go": "Green means go if the way is clear.", "ped": "Give way to pedestrians crossing a road you are turning into.",
           "room": "Do not go forward unless there is room for you to clear the junction."}[r]
    return item("The traffic lights show %s. You want to %s. %s What should you do?" % (nm, mv, sit), a, w[:3], why)


def box_scene(R, lv):
    mv = R.choice(["go straight on", "turn left", "turn right"])
    ex = R.choice(["clear", "blocked by queuing traffic", "clear, but oncoming traffic is stopping you turning"])
    if mv == "turn right" and ex.startswith("clear, but"):
        a, why = "Enter and wait in the box", "You may wait in a box junction when you want to turn right and are only stopped by oncoming traffic."
    elif ex.startswith("blocked"):
        a, why = "Wait before the box until your exit is clear", "You must not enter the box unless your exit road or lane is clear."
    elif ex.startswith("clear, but"):
        return None
    else:
        a, why = "Drive through the box", "Your exit is clear, so you may enter the box."
    w = [x for x in ["Enter and wait in the box", "Wait before the box until your exit is clear", "Drive through the box", "Sound your horn and enter"] if x != a]
    return item("You reach a yellow box junction and want to %s. Your exit is %s. What should you do?" % (mv, ex), a, w, why)


PLACES = [("the M5 towards Exeter", "Blue"), ("the M1 towards the North", "Blue"), ("the M62 towards Leeds", "Blue"), ("the M25 towards Heathrow", "Blue"),
          ("the A30 towards Penzance", "Green"), ("the A1 towards Newcastle", "Green"), ("the A303 towards Stonehenge", "Green"), ("the A9 towards Inverness", "Green"),
          ("the B3227 towards a small village", "White"), ("the town centre on a local road", "White"), ("a nearby village on a B road", "White"),
          ("a castle open to visitors", "Brown"), ("a country park", "Brown"), ("a museum", "Brown"), ("a zoo", "Brown"), ("a historic house", "Brown"),
          ("a diversion around a closed road", "Yellow"), ("a temporary route around road works", "Yellow")]


def sign_colour(R, lv):
    p, c = R.choice(PLACES)
    w = [x for x in ["Blue", "Green", "White", "Brown", "Yellow"] if x != c]
    R.shuffle(w)
    expl = {"Blue": "motorways", "Green": "primary routes (most A roads)", "White": "non-primary and local routes",
            "Brown": "tourist attractions", "Yellow": "temporary routes"}[c]
    return item("What background colour would you expect on a direction sign to %s?" % p, c, w[:3], "%s backgrounds are used for %s." % (c, expl))


def gantry(R, lv):
    sit = [("a red X above your lane", "Move out of that lane safely and do not drive in it", "A red X means the lane is closed; driving in it is an offence."),
           ("a red ring with 50 in it above your lane", "Keep to 50 mph or less", "A speed limit in a red ring on a gantry is mandatory."),
           ("a white arrow pointing diagonally left above your lane", "Move into the lane on your left", "The lane ahead is closing; move to the left when it is safe."),
           ("flashing amber lights and the words QUEUE AHEAD", "Slow down and be ready to stop", "Flashing amber lights warn of a hazard ahead such as queues or fog."),
           ("a speed limit shown with no red ring, just the number in white", "Treat it as an advised speed and slow down", "Without a red ring the speed is advisory; slow down for the hazard."),
           ("flashing red lights above your lane", "Stop and do not go beyond the signal", "Red lights flashing above your lane mean you must not go on in that lane."),
           ("the message HARD SHOULDER FOR EMERGENCY USE ONLY", "Use the hard shoulder only in an emergency", "Except where signs open it as a running lane, the hard shoulder is for emergencies."),
           ("a blank gantry with no signals", "Follow the normal motorway rules and limits", "When nothing is shown, the normal rules and speed limits apply.")]
    s, a, e = R.choice(sit)
    w = near(R, [x[1] for x in sit if x[1] != a], a)
    return item("On a motorway you see %s. What should you do?" % s, a, w, e)


MWAYS = [1, 2, 3, 4, 5, 6, 11, 18, 20, 23, 25, 27, 40, 42, 50, 54, 56, 60, 61, 62, 65, 69, 74, 77, 80, 90, 180]
TOWNS = ["Millbrook", "Hatton", "Redford", "Oakley", "Brampton", "Kingsmere", "Ashcombe", "Stanwell", "Northam", "Westwood", "Bramley", "Fairford",
         "Elmstead", "Thornbury", "Hollins", "Marston", "Lindale", "Coldharbour", "Whitmore", "Sandford", "Holbrook", "Easton", "Langley", "Burwell"]


def sign_colour2(R, lv):
    k = R.randrange(4)
    if k == 0:
        p, c = "the M%d towards %s" % (R.choice(MWAYS), R.choice(TOWNS)), "Blue"
    elif k == 1:
        p, c = "the A%d towards %s" % (R.randrange(1, 700), R.choice(TOWNS)), "Green"
    elif k == 2:
        p, c = "the B%d towards a village" % R.randrange(1000, 9999), "White"
    else:
        p, c = R.choice(["a castle", "a nature reserve", "a theme park", "a cathedral", "a garden centre open to tourists", "a steam railway", "a beach car park", "an abbey"]), "Brown"
    w = [x for x in ["Blue", "Green", "White", "Brown", "Yellow"] if x != c]
    R.shuffle(w)
    expl = {"Blue": "motorways", "Green": "primary routes (most A roads)", "White": "non-primary and local routes", "Brown": "tourist attractions"}[c]
    return item("What background colour would you expect on a direction sign to %s?" % p, c, w[:3], "%s backgrounds are used for %s. (Some A roads are not primary routes and have white signs.)" % (c, expl))


def route_read(R, lv):
    blue = R.random() < 0.5
    t = R.sample(TOWNS, 3)
    d = sorted(R.sample(range(2, 60), 3))
    road = ("M%d" % R.choice(MWAYS)) if blue else ("A%d" % R.randrange(1, 700))
    j = R.randrange(2, 40)
    bg, txt = (S.BLU, S.WHT) if blue else (S.GRN, S.WHT)
    g = S.rect(2, 2, 196, 100, bg, "#555", 1, 5) + S.rect(5, 5, 190, 94, "none", S.WHT, 2, 4)
    g += S.T(40, 28, road, 16, S.YEL if not blue else S.WHT)
    if blue:
        g += S.rect(80, 12, 34, 20, S.BLK, r=2) + S.T(97, 27, str(j), 13, S.WHT)
    for i in range(3):
        g += "<text x='22' y='%d' font-size='13' fill='%s' font-family='Arial,Helvetica,sans-serif' font-weight='bold'>%s</text>" % (54 + 18 * i, txt, t[i])
        g += "<text x='178' y='%d' font-size='13' fill='%s' text-anchor='end' font-family='Arial,Helvetica,sans-serif' font-weight='bold'>%d</text>" % (54 + 18 * i, txt, d[i])
    svg = "<div class='qfig'><svg viewBox='0 0 200 104' width='260' role='img' aria-label='route confirmation sign' data-pf='lg'>%s</svg></div>" % g
    k = R.randrange(3 if blue else 2)
    if k == 0:
        i = R.randrange(3)
        a = "%d miles" % d[i]
        w = ["%d miles" % x for x in d if x != d[i]] + ["%d kilometres" % d[i]]
        return item(svg + "Using this sign, how far is it to %s?" % t[i], a, w, "Distances on UK direction signs are in miles. %s is %d miles away." % (t[i], d[i]))
    if k == 1:
        a = "Blue" if blue else "Green"
        w = [x for x in ["Blue", "Green", "White", "Brown"] if x != a]
        return item(svg + "What kind of road are you on?", "A motorway" if blue else "A primary route",
                    ["A primary route", "A local road", "A tourist route"] if blue else ["A motorway", "A local road", "A tourist route"],
                    "%s signs are used on %s." % (a, "motorways" if blue else "primary routes"))
    a = "Junction %d" % j
    w = []
    for x in (j - 1, j + 1, d[0], d[1], j + 2, j + 3):
        if x > 0 and x != j and "Junction %d" % x not in w:
            w.append("Junction %d" % x)
    w = w[:3]
    return item(svg + "Which junction number does this motorway sign show?", a, w, "Junction numbers on motorway signs are shown on a black background.")


RULE = {
    "no-left-turn": {"turn left": False, "turn right": True, "go straight ahead": True},
    "no-right-turn": {"turn right": False, "turn left": True, "go straight ahead": True},
    "no-u-turn": {"make a U-turn": False, "turn left": True, "go straight ahead": True},
    "ahead-only": {"turn left": False, "turn right": False, "make a U-turn": False, "go straight ahead": True},
    "turn-left": {"turn right": False, "go straight ahead": False, "make a U-turn": False, "turn left": True},
    "no-entry": {"drive into the road": False, "ride a bicycle into the road": False},
    "no-vehicles": {"drive into the road": False, "push a bicycle along the road on foot": True},
    "cycles-only": {"drive along the route": False, "ride a bicycle along the route": True},
    "no-overtaking": {"overtake a slow van": False, "follow a slow van at a safe distance": True},
    "no-stopping": {"park for ten minutes": False, "stop briefly to let a passenger out": False},
    "no-waiting": {"park for ten minutes": False, "stop briefly to let a passenger out": True},
    "speed-30": {"drive at 25 mph": True, "drive at 35 mph": False, "drive at 30 mph": True},
    "minimum-speed": {"drive at 20 mph when the road is clear": False, "drive at 35 mph when the road is clear": True},
}


def allowed(R, lv):
    k = R.choice(list(RULE))
    want = R.choice(list(RULE[k]))
    ok = RULE[k][want]
    a = "Yes" if ok else "No"
    w = ["No", "Only at night", "Only if you sound your horn"] if ok else ["Yes", "Only at night", "Only if you sound your horn"]
    return item(S.one(k) + "You see this sign where you want to %s. Are you allowed to?" % want, a, w,
                "This is the “%s” sign: %s. %s" % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"], "So you may %s if it is safe." % want if ok else "So you must not %s here." % want))


def speed_scene(R, lv):
    road = R.choice([("a single carriageway road just after a national speed limit sign", 60, 50), ("a dual carriageway just after a national speed limit sign", 70, 60),
                     ("a motorway with no other limits shown", 70, 60), ("a road in an English town with street lights and no limit signs", 30, 30),
                     ("a road just after a 40 mph sign", 40, 40), ("a road inside a 20 mph zone", 20, 20), ("a road just after a 50 mph sign", 50, 50)])
    desc, car_l, tow_l = road
    veh = R.choice(["a car", "a motorcycle", "a car towing a caravan"])
    lim = tow_l if veh == "a car towing a caravan" else car_l
    v = R.choice([x for x in range(lim - 15, lim + 16, 5) if x > 10])
    ok = v <= lim
    a = "Yes, the limit is %d mph" % lim if ok else "No, the limit is %d mph" % lim
    others = {lim - 10, lim + 10, car_l, tow_l, lim - 20, lim + 20} - {lim}
    w = []
    for x in sorted(others, key=lambda x: R.random()):
        if x > 0:
            w.append(("Yes, the limit is %d mph" % x) if v <= x else ("No, the limit is %d mph" % x))
    w = [x for x in dict.fromkeys(w) if x != a][:3]
    if len(w) < 3:
        return None
    return item("You are driving %s at %d mph on %s. Are you within the speed limit?" % (veh, v, desc), a, w,
                "The limit here for %s is %d mph. National limits for cars and motorcycles: 60 mph on single carriageways and 70 mph on dual carriageways and motorways; "
                "cars towing caravans or trailers: 50 mph and 60 mph. A limit is a maximum, not a target." % (veh, lim))


UNITS = [
    U("signs-giving-orders", 1, "Signs Giving Orders: Circles, STOP, GIVE WAY and Speed Limits", "Signs Giving Orders",
      "Driving theory test practice on UK signs that give orders: red rings, blue circles, STOP and GIVE WAY, speed limits and plates, with 1000 questions and answers.",
      "Red ring: must not. Blue circle: must.", "STOP and GIVE WAY, no entry, no waiting and clearways, turn and overtaking bans, blue mandatory signs and the national speed limits.",
      "Signs giving orders, speed limit signs and the national speed limits for cars",
      ["<b>Circles give orders</b>: a <b>red ring</b> tells you what you must not do; a <b>blue circle</b> tells you what you must do.",
       "<b>STOP</b> (octagon) and <b>GIVE WAY</b> (upside-down triangle) have unique shapes so you know them even when the face is covered.",
       "The <b>national speed limit</b> for a car is 60 mph on single carriageways and 70 mph on dual carriageways and motorways."],
      [("A sign shows the number 40 on a blue circle. What does it mean?", ["A blue circle gives a positive order", "A number on it is a minimum speed"], "Minimum speed 40 mph")],
      ["Treating a blue circle with a number as a maximum limit.", "Rolling through a STOP sign when the road looks clear.", "Thinking “national speed limit” means 70 mph on every road."],
      [("Do I always have to stop at a GIVE WAY sign?", "No. You must give way to traffic on the major road, but if it is clear you may go on without stopping."),
       ("What is the speed limit when I see the national speed limit sign?", "For a car: 60 mph on a single carriageway, 70 mph on a dual carriageway or motorway. It is lower for cars towing caravans and for many large vehicles.")],
      dict(qa=ORDER_QA, tf=ORDER_TF, topic="signs giving orders"),
      [(14, Q.meaning(ORDER)), (10, Q.action(ORDER)), (8, Q.name(ORDER)), (12, Q.pick(ORDER, ALL)), (6, Q.group_of(ALL)), (6, Q.pair(ORDER)),
       (8, nsl), (8, speed_ring), (5, Q.shape), (14, allowed), (20, speed_scene)]),
    U("warning-signs", 2, "Warning Signs: Junctions, Bends, Hills, Level Crossings and More", "Warning Signs",
      "Driving theory test practice on UK warning signs: junctions, bends, hills, level crossings, animals, ice and road works, with 1000 questions and answers.",
      "Triangles warn you of a hazard ahead", "Junction and bend warnings, hills, level crossings, slippery roads and ice, children, animals, road works and other dangers.",
      "Warning signs and the hazards they show, including level crossings",
      ["<b>Triangles warn</b>: they tell you about a hazard ahead so you can slow down in good time.",
       "On junction signs, the <b>thicker line</b> shows the road with priority.",
       "At a <b>level crossing</b>, amber then <b>flashing red lights</b> mean stop. If the lights keep flashing after a train passes, another train is coming."],
      [("A triangle shows a steep slope with 10%. What should you do?", ["It warns of a steep hill", "A lower gear helps control speed"], "Slow down and select a lower gear")],
      ["Crossing a level crossing because the first train has passed while the lights still flash.", "Sounding the horn at horses or farm animals.",
       "Ignoring a warning sign because the hazard cannot yet be seen."],
      [("Are warning signs a law?", "Most warning signs do not give an order, but you must react safely to the hazard. Speed limits at road works and red lights at crossings are mandatory."),
       ("What is the difference between the gate and the train symbols?", "A gate means a level crossing with barriers or gates; a steam locomotive means one without.")],
      dict(qa=WARN_QA, tf=WARN_TF, topic="warning signs"),
      [(16, Q.meaning(WARN)), (10, Q.action(WARN)), (8, Q.name(WARN)), (12, Q.pick(WARN, ALL)), (8, Q.odd_kind(WARN, ALL)), (6, Q.pair(WARN)), (10, light_hint)]),
    U("direction-and-information-signs", 3, "Direction and Information Signs: Motorways, Primary Routes and More", "Direction and Information Signs",
      "Driving theory test practice on UK direction and information signs: blue motorway, green primary and brown tourist signs, countdown markers and gantries, with 1000 questions.",
      "Blue motorway, green primary, white local", "Direction sign colours, junction numbers, countdown markers, one-way and no through road signs, gantry signals, diversions and marker posts.",
      "Direction signs, information signs and motorway signals",
      ["<b>Rectangles inform.</b> Blue = motorway, green with yellow numbers = primary route, white with a black border = local, brown = tourist, yellow = temporary.",
       "<b>Countdown markers</b> before a motorway exit: each bar is about <b>100 yards</b>.",
       "A <b>red X</b> over a lane means do not use it; a speed limit in a red ring on a gantry is <b>mandatory</b>."],
      [("You see two bars on a countdown marker. How far is the exit?", ["Each bar is about 100 yards"], "About 200 yards")],
      ["Mixing up the blue circle (an order) with the blue rectangle (information).", "Driving in a lane under a red X.", "Thinking signs give distances in kilometres."],
      [("Why are some signs blue and others green?", "Blue signs are for motorways; green signs are for primary routes (main A roads). A blue panel on a green sign shows the route to a motorway."),
       ("What does the arrow on a motorway marker post mean?", "It points to the nearest emergency telephone, which you reach by walking along behind the barrier.")],
      dict(qa=INFO_QA, tf=INFO_TF, topic="direction and information signs"),
      [(14, colour_route), (10, Q.name(INFO)), (12, Q.pick(INFO, ALL)), (8, Q.odd_kind(INFO, ALL)), (8, Q.shape), (6, countdown), (6, Q.action(INFO)), (8, sign_colour), (12, sign_colour2), (12, gantry), (20, route_read)]),
    U("road-markings-and-traffic-lights", 4, "Road Markings, Traffic Lights and Pedestrian Crossings", "Road Markings and Traffic Lights",
      "Driving theory test practice on UK road markings, yellow and red lines, box junctions, reflective studs, traffic lights and zebra, pelican, puffin and toucan crossings.",
      "Solid line on your side: do not cross", "Centre lines, yellow and red lines, box junctions, reflective studs, the traffic light sequence and every kind of pedestrian crossing.",
      "Road markings, traffic lights and pedestrian crossings",
      ["Along the road: <b>the more paint, the greater the warning</b>. A solid white line on your side means do not cross or straddle it.",
       "Traffic lights: <b>red, red and amber, green, amber, red</b>. Red and amber means stop; do not go until green.",
       "<b>Zebra</b>: give way when someone has stepped on. <b>Pelican</b>: flashing amber. <b>Puffin</b>: sensors. <b>Toucan</b>: cyclists too. <b>Pegasus</b>: horses."],
      [("The lights show amber on its own and you are just reaching the stop line. What do you do?", ["Amber means stop", "Unless stopping might cause a collision"], "Stop, unless you are so close that stopping might cause a collision")],
      ["Moving off on red and amber.", "Entering a box junction before the exit is clear.", "Overtaking the leading vehicle on the zigzag lines."],
      [("May I park on a single yellow line?", "Only outside the times shown on the nearby plate, and where no other restrictions apply."),
       ("What do the colours of reflective studs mean?", "Red: left edge. Amber: central reservation. White: between lanes. Green: slip roads and lay-bys.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="road markings and traffic lights"),
      [(14, Q.lights), (6, Q.sequence), (12, Q.centre), (8, studs), (12, crossing), (16, parking_scene), (18, light_scene), (8, box_scene)]),
]
