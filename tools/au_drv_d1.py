# -*- coding: utf-8 -*-
"""Australian Driver Knowledge Test practice, part 1: road signs, traffic lights and road markings (drv.py au road-signs)."""
import drv
import au_drv_signs as S
import au_drv_q as Q
from sci_common import item
from us_dmv import near

REG, WARN = S.keys("reg"), S.keys("warn")
INFO = S.keys("temp") + S.keys("info")
ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("au", *a, **k)


# ================================================================ regulatory signs
REG_QA = [
    ("Where must you stop at a stop sign?", "At the stop line, or if there is none, as close as you can to the intersection",
     ["Just past the sign, where you can see the cross traffic", "Anywhere in the intersection, as long as you stop", "Only where other traffic is coming"],
     "Stop completely at the stop line. If there is no line, stop as near as you can to the intersection, then give way before you go."),
    ("What must you do at a stop sign when no other traffic is in sight?", "Come to a complete stop, then go when it is safe",
     ["Slow down and roll through, since no one is coming", "Sound your horn and keep going", "Stop only if it is night"],
     "A stop sign always means a complete stop, even if the road looks empty."),
    ("What must you do at a give way sign?", "Slow down, stop if you need to, and give way to vehicles and pedestrians on the road you are entering",
     ["Always stop for at least three seconds, even if the road is empty", "Speed up so that the traffic behind you does not slow down", "Sound your horn and drive into the intersection"],
     "A give way sign means you must let traffic on the other road, and pedestrians crossing, go first. You stop only if you need to."),
    ("What does a red ring around a number mean?", "The number is the speed limit in kilometres per hour",
     ["The number is the distance to the next town", "The number is the advised speed for a curve", "The number is the minimum speed"],
     "A speed limit sign shows the maximum legal speed. Drive slower when conditions are poor."),
    ("If there is no speed limit sign, what is the limit in a built-up area in NSW?", "50 km/h",
     ["60 km/h", "40 km/h", "70 km/h"], "The default limit in built-up areas (with street lights or buildings next to the road) is 50 km/h."),
    ("If there is no speed limit sign, what is the limit on a road outside a built-up area in NSW?", "100 km/h",
     ["110 km/h", "80 km/h", "90 km/h"], "Unless signs show otherwise, the limit outside built-up areas in NSW is 100 km/h."),
    ("What is the speed limit in a NSW school zone during school zone times?", "40 km/h",
     ["30 km/h", "50 km/h", "25 km/h"], "School zones have a 40 km/h limit during the times shown on the sign, on school days."),
    ("When do most NSW school zones apply?", "From 8 am to 9:30 am and from 2:30 pm to 4 pm on school days",
     ["From 7 am to 7 pm every day of the year", "Only when children can be seen near the road", "From 8 am to 4 pm on weekdays, including holidays"],
     "Most NSW school zones operate 8–9:30 am and 2:30–4 pm on gazetted school days. Some have different times shown on the sign."),
    ("What is the speed limit in a shared zone?", "10 km/h", ["20 km/h", "30 km/h", "40 km/h"],
     "Shared zones are used by pedestrians and vehicles together. The limit is 10 km/h and you must give way to pedestrians."),
    ("You see a No Stopping sign. May you stop there for one minute to let a passenger out?", "No, you must not stop there at all",
     ["Yes, for up to 2 minutes", "Yes, if you put your hazard lights on", "Yes, if you stay in the car"],
     "No Stopping means you must not stop for any reason, unless traffic or an emergency makes you stop."),
    ("What does a No Parking sign allow you to do?", "Stop for up to 2 minutes to drop off or pick up people or goods, staying within 3 metres of the car",
     ["Park for up to one hour if you display a ticket", "Leave the car for 10 minutes to buy something", "Nothing at all; you must not stop for any reason"],
     "Under No Parking you may stop briefly (up to 2 minutes) to drop off or pick up passengers or goods, and you must stay within 3 metres of your vehicle."),
    ("What does a Clearway sign mean?", "You must not stop or park in that lane during the times shown",
     ["You may park for 2 minutes during the times shown", "The lane is clear of road works", "Only trucks may use the lane"],
     "Clearways keep busy roads moving at peak times. Vehicles stopped in a clearway may be towed away."),
    ("When may you drive in a bus lane with your car?", "For up to 100 metres to enter or leave the road, or to turn",
     ["At any time if the lane is empty", "Only on weekends", "Never, for any reason"],
     "You may use a bus lane for up to 100 metres if you need to, to enter or leave the road or to turn. Check the times on the sign."),
    ("A sign shows a T2 transit lane. Who may use it during the times shown?", "Vehicles with at least two people in them, plus buses, motorcycles and bicycles",
     ["Only buses and taxis", "Only vehicles with three or more people", "Any vehicle at any time"],
     "A T2 lane is for vehicles carrying at least two people (including the driver). A T3 lane needs at least three."),
    ("On which roads must you keep left unless you are overtaking?", "Multi-lane roads with a speed limit over 80 km/h, or where a Keep Left Unless Overtaking sign is shown",
     ["Every road, including single-lane streets", "Only in school zones", "Only roads with a 50 km/h limit"],
     "On roads with more than one lane each way and a limit over 80 km/h (or where signed) you must keep out of the right lane unless overtaking, turning right or making a U-turn."),
    ("What does a red circle with a white horizontal bar mean?", "No entry", ["One way", "No parking", "Road closed for repairs"],
     "No Entry signs face traffic that would be going the wrong way, for example into a one-way street."),
    ("What must you do at a railway crossing with a crossbuck sign but no lights or gates?", "Slow down, look and listen both ways, and give way to any train",
     ["Speed up to get across the tracks quickly", "Stop only if you hear a horn", "Drive across without looking, since there are no lights"],
     "At a crossing without lights, slow down and be ready to stop. Trains always have priority."),
    ("At a railway crossing, the red lights are flashing but you cannot see a train. What should you do?", "Stop and wait until the lights stop flashing",
     ["Cross carefully, since no train is visible", "Drive around the boom gates", "Stop, then go if the train is far away"],
     "Flashing red lights at a level crossing mean stop. Do not go until the lights stop and the gates are fully up."),
    ("A long truck has a sign on its back that says DO NOT OVERTAKE TURNING VEHICLE. What does it mean?",
     "The truck may use more than one lane to turn, so you must not overtake it while it is turning",
     ["The truck is carrying dangerous goods", "You must never overtake that truck on any road", "The truck is not allowed to turn"],
     "Long vehicles may need extra room to turn. Do not pass them on the side they are turning towards while they are turning."),
    ("At a red light, a sign says LEFT TURN ON RED PERMITTED AFTER STOPPING. What may you do?", "Stop, then turn left when it is safe, giving way to pedestrians and vehicles",
     ["Turn left without stopping", "Turn left or right on red", "Turn left only when the light is yellow"],
     "Where this sign is shown, you may turn left on a red light after stopping and giving way to all pedestrians and vehicles."),
    ("What is a hook turn?", "A right turn made from the far left lane, used mainly in central Melbourne",
     ["A U-turn made at a roundabout", "A left turn made from the right lane", "A turn made only by buses"],
     "At signed intersections, mainly in Melbourne, you turn right from the left lane: move forward, wait, and turn when the lights on the road you enter go green."),
    ("Who may direct you to drive against a red light or a sign?", "A police officer or other authorised person directing traffic",
     ["Any pedestrian on the corner", "A bus driver waiting behind you", "Any driver who flashes their headlights"],
     "Directions from police and authorised people (such as traffic controllers) override signs and lights."),
    ("What must you do at a sign showing a give way triangle with roundabout arrows?", "Give way to all vehicles already on the roundabout",
     ["Give way only to vehicles entering on your left", "Stop for at least three seconds", "Speed up to get onto the roundabout first"],
     "When you enter a roundabout you must give way to every vehicle already on it."),
    ("What does a sign with a black arrow on a white background and the words ONE WAY mean?", "Traffic on the road moves only in the direction of the arrow",
     ["You must turn in the direction of the arrow at the next corner", "There is only one lane ahead", "You are on the wrong road"],
     "On a one-way road all traffic goes in the same direction. Do not drive against the arrow."),
]
REG_TF = [
    "the stop sign has [eight|six|five|four] sides",
    "the give way sign is a red-bordered triangle that points [down|up|left|right]",
    "at a stop sign you must come to a [complete stop|rolling stop|stop only if traffic is coming|stop only at night]",
    "unless a sign shows otherwise, the speed limit in a built-up area in NSW is [50 km/h|60 km/h|40 km/h|70 km/h]",
    "unless a sign shows otherwise, the speed limit outside built-up areas in NSW is [100 km/h|110 km/h|90 km/h|80 km/h]",
    "the speed limit in a NSW school zone during school zone times is [40 km/h|25 km/h|50 km/h|30 km/h]",
    "a shared zone has a speed limit of [10 km/h|20 km/h|30 km/h|40 km/h]",
    "in a shared zone, drivers must give way to [pedestrians|only children|nobody|only cyclists]",
    "under a No Stopping sign you must not stop [at all, not even to drop off a passenger|for more than 2 minutes|for more than 5 minutes|after 6 pm]",
    "under a No Parking sign you may stop for up to [2 minutes|10 minutes|30 minutes|1 hour] to drop off or pick up people or goods",
    "under a No Parking sign you must stay within [3 metres|10 metres|30 metres|100 metres] of your vehicle",
    "you may drive in a bus lane for up to [100 metres|10 metres|500 metres|1 kilometre] to enter or leave the road",
    "a T2 transit lane may be used by vehicles carrying at least [two|three|four|five] people",
    "a T3 transit lane may be used by vehicles carrying at least [three|two|four|five] people",
    "a red circle with a red line across a symbol means the action is [not allowed|allowed|advised|ahead]",
    "a red ring around a number shows the [maximum speed|minimum speed|advised speed for a curve|distance to the next town]",
    "a red circle with a white horizontal bar means [no entry|no parking|one way|road closed]",
    "the Keep Left Unless Overtaking rule applies on multi-lane roads where the speed limit is over [80 km/h|60 km/h|50 km/h|100 km/h]",
    "you may turn left on a red light only where a sign says [left turn on red permitted after stopping|keep left|no stopping|one way]",
    "hook turns are used mainly in [Melbourne|Sydney|Perth|Darwin]",
    "at a roundabout you must give way to vehicles [already on the roundabout|entering from your left|behind you|parked nearby]",
    "at a railway crossing with flashing red lights you must [stop and wait until the lights stop flashing|slow down and cross quickly|stop only if you see a train|sound your horn and cross]",
    "a Clearway sign means you must not [stop|turn left|overtake|use your headlights] in that lane during the times shown",
    "a Do Not Overtake Turning Vehicle sign is fitted to [long vehicles|motorcycles|police cars|taxis]",
    "a One Way sign shows that traffic moves in [one direction only|both directions|the left lane only|the right lane only]",
    "directions from a police officer [override|do not change|are less important than|must be checked against] traffic signs and lights",
    "when a sign says LEFT LANE MUST TURN LEFT, vehicles in the left lane must [turn left|go straight|turn right|stop]",
    "the school zone limit applies only on [school days|weekends|public holidays|every day of the year]",
    "a vehicle stopped in a clearway during clearway times may be [towed away|left there until the evening|parked for 2 minutes|left with hazard lights on]",
]


def school_time(R, lv):
    """does the school zone limit apply now? (NSW standard times)"""
    days = [("Monday", True), ("Tuesday", True), ("Wednesday", True), ("Thursday", True), ("Friday", True), ("Saturday", False), ("Sunday", False)]
    d, sd = R.choice(days)
    h = R.choice([7, 8, 9, 10, 12, 14, 15, 16, 17])
    m = R.choice([0, 15, 20, 45, 50]) if h not in (9, 14) else R.choice([0, 10, 20, 40, 50])
    hol = sd and R.random() < 0.15
    t = h * 60 + m
    on = sd and not hol and (480 <= t < 570 or 870 <= t < 960)
    hh = "%d:%02d %s" % (h if h <= 12 else h - 12, m, "am" if h < 12 else "pm")
    when = "%s%s" % (d, " in the school holidays" if hol else "")
    a = "40 km/h" if on else "The normal speed limit for the road"
    w = ["40 km/h", "The normal speed limit for the road", "25 km/h", "30 km/h"]
    w = [x for x in w if x != a]
    why = ("School zones in NSW usually apply 8–9:30 am and 2:30–4 pm on school days. " +
           ("%s at %s is inside those times, so the limit is 40 km/h." % (d, hh) if on else
            "%s at %s is outside the school zone times, so the normal limit for the road applies." % (when, hh)))
    return item(S.one("school-zone", 120) + "It is %s at %s. You drive past this sign. What is the speed limit?" % (when, hh), a, w, why)


# ================================================================ warning signs
WARN_QA = [
    ("What does a yellow diamond-shaped sign usually mean?", "There is a hazard or change in the road ahead",
     ["You must stop ahead", "There is a service such as fuel ahead", "The speed limit changes ahead"],
     "Warning signs are yellow diamonds. They tell you to slow down and look out for the hazard shown."),
    ("A curve sign has a yellow plate showing 45 km/h. The speed limit is 80 km/h. How fast should you take the curve in good conditions?", "About 45 km/h",
     ["80 km/h", "About 60 km/h", "About 25 km/h"], "The advisory speed plate shows the safe speed for the curve in good conditions. Slow down before you reach it."),
    ("When are kangaroos and other animals most active near roads?", "At dawn, at dusk and at night", ["Only at midday", "Only in winter", "Only on weekends"],
     "Native animals are hard to see in low light. Slow down in areas with animal warning signs, especially at dawn, dusk and night."),
    ("An animal runs onto the road in front of you at speed. What is usually safest?", "Brake firmly in a straight line and do not swerve",
     ["Swerve sharply into the other lane", "Speed up to get past before it moves", "Swerve onto the gravel shoulder"],
     "Swerving at speed can make you roll over or crash into oncoming traffic. Brake firmly and keep the car straight."),
    ("What does a FLOODWAY sign warn you about?", "The road may be covered by water after rain", ["There is a swimming pool nearby", "The road is closed in winter", "There is a bridge over a river"],
     "Floodways cross creeks and low ground. If water is over the road, do not drive in: it may be deeper and faster than it looks."),
    ("A floodway has water over the road and the depth indicator shows 0.3 m. What should you do?", "Do not drive through; wait or find another route",
     ["Drive through quickly to avoid stalling", "Drive through slowly in a low gear", "Follow the car in front through the water"],
     "As little as 15 cm of flowing water can float a small car. If it is flooded, forget it."),
    ("What should you do when you see a Form One Lane sign?", "Merge smoothly; the vehicle that is ahead has priority",
     ["Speed up so you are ahead when the lanes join", "Stop until the other lane is empty", "Use the shoulder to keep going"],
     "Where two lanes become one with no lane lines, you give way to any vehicle that is ahead of you (zip merging)."),
    ("What does the yellow and black hazard marker tell you?", "There is an obstruction at the edge of the road; pass on the side the stripes slope down to",
     ["The road ends ahead", "You must stop and turn back", "There is a school nearby"],
     "Hazard markers show obstructions such as bridge rails or the end of a road. The stripes slope down towards the side you pass on."),
    ("What does a Steep Descent sign mean?", "A steep downhill slope is ahead; use a lower gear to control your speed",
     ["A steep uphill slope is ahead", "Trucks are not allowed", "The road surface is rough"],
     "On a steep downhill, use a lower gear so the engine helps slow the car and your brakes do not overheat."),
    ("What does a sign with black chevrons on a yellow background show?", "The road turns sharply in the direction of the chevrons",
     ["You may overtake on the side of the chevrons", "There is a roundabout ahead", "The road is closed"],
     "Chevron alignment markers guide you around sharp curves. Slow down before the curve."),
    ("What does a Divided Road Ends sign mean?", "The median ends and oncoming traffic will soon be on the same road as you",
     ["A median strip starts ahead", "The road is closed ahead", "You must turn left"],
     "Where a divided road ends, oncoming vehicles will be on the other side of a line, not a median. Keep left."),
    ("What does a DIP sign warn you about?", "A dip in the road that may hide vehicles or water", ["A steep hill climb", "A bump made for speed control", "A sharp left curve"],
     "Slow down at a dip: you may not see vehicles or water in it until you are close."),
    ("What does a Children Crossing sign show?", "Children may be crossing near a school or playground ahead",
     ["A school bus stop is ahead", "Only children may use the road", "A park is closed"], "Slow down and watch for children, who may run onto the road."),
    ("What does a Low Clearance sign with 3.8 m mean?", "The bridge or structure ahead is only 3.8 metres high",
     ["The road is 3.8 metres wide", "The next town is 3.8 km away", "The speed limit is 38 km/h"],
     "If your vehicle (with any load) is taller than the height shown, do not go under the structure."),
    ("What does a Road Narrows sign mean?", "The road ahead gets narrower; slow down and keep well to the left",
     ["The road ahead gets wider", "Trucks must turn off", "Two lanes become three"], "Slow down and keep left so you can pass oncoming traffic safely."),
    ("What does a Railway Level Crossing Ahead sign mean?", "A railway crossing is ahead; slow down and be ready to stop",
     ["A railway station is ahead", "The road goes under a railway bridge", "Trains must give way to you"],
     "Slow down, look and listen. Trains cannot stop quickly and always have priority."),
    ("What does a Slippery When Wet sign mean?", "The road can be slippery in wet weather", ["The road has just been washed", "The road is closed in rain", "There is water over the road now"],
     "Slow down when it is wet and avoid sudden braking or steering."),
    ("What does a Two-Way Traffic sign mean?", "Traffic ahead moves in both directions on the same road", ["The road ahead is one way", "Two lanes merge ahead", "You may overtake ahead"],
     "It often appears where a one-way road or divided road ends. Keep left."),
    ("Why should you slow down at a crest?", "You cannot see what is on the other side", ["It saves fuel", "It is always a school zone", "Overtaking is easier there"],
     "At the top of a hill (a crest) you cannot see oncoming traffic or hazards. Do not overtake near a crest."),
    ("What does a Stock sign (showing a cow) warn you about?", "Cattle or other farm animals may be on the road", ["A farm market is ahead", "Trucks carrying animals turn ahead", "The road is unsealed"],
     "Slow down and be ready to stop. Animals may move suddenly."),
]
WARN_TF = [
    "warning signs are usually [yellow diamonds|red circles|blue rectangles|green rectangles]",
    "an advisory speed plate under a curve sign shows the [safe speed for the curve in good conditions|maximum speed for trucks only|minimum speed on the road|distance to the curve]",
    "kangaroos are most active near roads at [dawn, dusk and night|midday|lunchtime|only in winter]",
    "if an animal runs in front of you at speed, it is usually safest to [brake firmly and not swerve|swerve sharply|speed up|turn off your headlights]",
    "if a floodway is covered by water, you should [not drive through|drive through quickly|follow other cars through|drive through in neutral]",
    "as little as [15 cm|1 metre|2 metres|5 metres] of flowing water can float a small car",
    "where two lanes merge with no lane lines, you must give way to the vehicle that is [ahead of you|behind you|larger than you|on your right only]",
    "the stripes on a hazard marker slope down towards the side you should [pass on|stop on|park on|turn towards]",
    "on a steep descent you should use a [lower gear|higher gear|neutral gear|reverse gear]",
    "chevron markers show that the road [turns sharply|is closed|is one way|has a bus stop]",
    "a Low Clearance sign shows the [height of the structure ahead|width of the road|speed limit|distance to the next town]",
    "a Divided Road Ends sign means oncoming traffic will soon be [on the same road without a median|on a separate road|stopped|in a bus lane]",
    "a DIP sign warns that a dip may hide [vehicles or water|a school|a speed camera|a petrol station]",
    "you should not overtake near a [crest|straight stretch with a clear view|rest area|wide road]",
    "a Children Crossing sign warns that [children may be crossing ahead|only children may cross|the school is closed|a school bus is parked]",
    "a Form One Lane sign means [two lanes become one|one lane becomes two|a lane is for buses|the road ends]",
    "a Slippery When Wet sign means you should [slow down in wet weather|speed up to get through|use high beam|stop on the shoulder]",
    "a Stock sign warns that [cattle or other farm animals|kangaroos only|horses and riders only|trucks] may be on the road",
    "at a Railway Level Crossing Ahead sign you should [slow down and be ready to stop|speed up to cross quickly|sound your horn and keep going|change lanes]",
    "a Road Narrows sign means you should slow down and keep well to the [left|right|middle|shoulder]",
]

# ================================================================ roadwork and information
TEMP_QA = [
    ("A traffic controller holds up a STOP bat. What must you do?", "Stop and wait until the bat is turned to SLOW",
     ["Slow down and drive past carefully", "Stop, then go if no machines are moving", "Sound your horn so the controller moves"],
     "Traffic controllers' directions must be obeyed. STOP means stop and wait; SLOW means go ahead slowly."),
    ("What does a roadwork speed limit sign mean when no workers can be seen?", "You must still keep to the roadwork limit until the sign that ends it",
     ["You may drive at the normal limit if no one is working", "It is only advice", "It applies only to trucks"],
     "Roadwork speed limits apply whenever they are displayed. There may be loose gravel, holes or hidden workers."),
    ("What does a PREPARE TO STOP sign mean?", "A traffic controller or temporary lights ahead may stop you", ["You must stop at the sign", "A stop sign has been removed", "The road ends ahead"],
     "Slow down and be ready to stop for the traffic controller or the temporary signals."),
    ("What does an END ROADWORK sign mean?", "The road works are finished and the normal limits apply again", ["A new road work zone starts", "The road is closed", "You must turn around"],
     "After the END ROADWORK sign, return to the normal speed limit when it is safe."),
    ("Why should you slow down on a road with fresh loose gravel?", "Stones can be thrown up and the car can slide more easily",
     ["Gravel makes the road stickier", "It helps the gravel settle", "Gravel roads have no speed limit"],
     "Loose gravel reduces grip and stones can damage windscreens. Slow down and keep well back from the car in front."),
    ("What colour are signs that show tourist attractions?", "Brown", ["Blue", "Green", "Yellow"], "Brown signs with white writing show places of interest such as lookouts, wineries and parks."),
    ("What colour are signs that show services such as fuel, a hospital or a rest area?", "Blue", ["Brown", "Yellow", "Red"],
     "Blue service signs help you find fuel, food, hospitals, rest areas and other services."),
    ("What do green direction signs show?", "Directions and distances, mainly on country roads and freeways", ["Tourist attractions only", "Roadwork ahead", "School zones"],
     "Green signs show route numbers, places and distances in kilometres."),
    ("What do the letters on a route marker such as M1, A32 or B52 tell you?", "The type of route: M for motorway, A for major routes, B for other through routes",
     ["The speed limit on the road", "Which lane to use", "The number of lanes"],
     "Route markers help you follow a route. The letter shows how important the route is."),
    ("What does a No Through Road sign mean?", "The road is a dead end for vehicles", ["The road is one way", "Trucks may not use the road", "The road is closed for works"],
     "You can enter, but you will have to turn around to come back out."),
    ("Who may park in a parking space marked with the wheelchair symbol?", "Only drivers displaying a valid mobility parking permit",
     ["Anyone for up to 5 minutes", "Anyone with a passenger", "Only taxis"],
     "Spaces for people with disability are only for vehicles that show a valid mobility parking permit."),
    ("When should you use a rest area?", "When you feel tired, and at least every two hours on a long drive",
     ["Only when your fuel tank is empty", "Only at night", "Never on a motorway"],
     "Fatigue is a major cause of crashes. Stop and rest at least every two hours."),
    ("What should you do when you see a DETOUR sign?", "Follow the detour signs until you return to your route",
     ["Drive around the barriers on the closed road", "Stop and wait for the road to open", "Use any side street you like"],
     "A detour takes traffic around a closed road. Follow the signs back to your route."),
    ("A lane is closed ahead for road works. When should you move into the open lane?", "Early and smoothly, when it is safe",
     ["At the very last moment", "Only when a worker waves at you", "Never; drive along the closed lane"],
     "Move over in good time. If traffic is heavy, merge in turn with other drivers."),
]
TEMP_TF = [
    "when a traffic controller shows a STOP bat you must [stop and wait|slow down and pass|turn around|sound your horn]",
    "a roadwork speed limit must be obeyed [whenever it is displayed|only when workers are visible|only during the day|only by trucks]",
    "brown signs show [tourist attractions|services such as fuel|roadwork|warnings]",
    "blue signs show [services such as fuel and hospitals|tourist attractions|warnings|speed limits]",
    "green direction signs show [directions and distances|roadwork|school zones|parking rules]",
    "on a route marker, the letter M stands for [motorway|main street|metro bus|minimum speed]",
    "a No Through Road sign means the road is [a dead end for vehicles|one way|for buses only|closed for works]",
    "you should stop and rest at least every [two hours|six hours|ten hours|day] on a long drive",
    "an END ROADWORK sign means the [normal limits apply again|road works are starting|road is closed|detour begins]",
    "a PREPARE TO STOP sign warns that [you may be stopped ahead|you must stop at the sign|a school is ahead|the road ends]",
    "loose gravel on the road means you should [slow down and keep well back|speed up to get through|drive close behind the car ahead|brake hard]",
    "a parking space with the wheelchair symbol is only for vehicles that display a [valid mobility parking permit|P plate|taxi sign|tourist pass]",
    "at a lane closure you should move into the open lane [early and smoothly|at the last moment|only when told|by driving on the shoulder]",
    "distances on Australian road signs are shown in [kilometres|metres only|minutes|hours]",
]

# ================================================================ lights and road markings
MARK_QA = [
    ("What must you do at a steady red traffic light?", "Stop at the stop line and wait for green",
     ["Stop, then turn left if the way is clear", "Slow down and go if no one is coming", "Stop, then go after three seconds"],
     "In Australia you may not turn left on red unless a sign permits it. Wait behind the stop line."),
    ("What does a steady yellow traffic light mean?", "Stop if you can do so safely; the light is about to turn red",
     ["Speed up to get through before it turns red", "Go if no one is coming", "Stop only if a police car is there"],
     "Yellow means stop, unless you are so close that you cannot stop safely."),
    ("What does a flashing yellow traffic light mean?", "Go through with caution and give way as at an intersection without signals",
     ["Stop and wait for a green light", "You have priority over all other traffic", "The lights are being repaired; stop until they work"],
     "Flashing yellow lights mean the normal give way rules apply. Give way to vehicles on your right."),
    ("The traffic lights at an intersection are not working. What should you do?", "Treat it like an intersection without signals and give way to vehicles on your right",
     ["Drive through, since no light tells you to stop", "Stop and wait until the lights work again", "Give way only to trucks"],
     "If the lights are out and there are no signs, give way as at an uncontrolled intersection: to vehicles on your right."),
    ("You are turning right at a green light (no arrow). Who must you give way to?", "Oncoming vehicles going straight or turning left, and pedestrians crossing the road you enter",
     ["No one, because the light is green", "Only vehicles behind you", "Only buses"],
     "A green light without an arrow does not stop oncoming traffic. Wait for a safe gap."),
    ("What does a red right arrow mean when the main light is green?", "You must not turn right, but you may go straight or turn left",
     ["You may turn right if the way is clear", "Everyone must stop", "Only buses may go"],
     "A red arrow controls only the direction it points. Wait for the arrow to go off or turn green."),
    ("What does a white B light at traffic lights mean?", "Only buses may go", ["All vehicles may turn", "Bicycles must stop", "The lights are broken"],
     "A white B signal lets buses move ahead of other traffic. Other vehicles must obey their own light."),
    ("Who must obey a bicycle-shaped traffic light?", "Bicycle riders", ["All drivers", "Pedestrians", "Buses only"],
     "Bicycle lights control riders. Drivers obey the ordinary lights."),
    ("What does a flashing red standing figure at a pedestrian crossing light mean for pedestrians?", "Do not start to cross; finish crossing if you have already started",
     ["Start crossing quickly", "Cross only if no cars are near", "Wait in the middle of the road"],
     "Drivers turning must still give way to pedestrians who are already crossing."),
    ("At a pedestrian (zebra) crossing, a person is about to step onto the crossing. What must you do?", "Slow down and stop, giving way to the pedestrian",
     ["Sound your horn and drive through", "Drive through before they step out", "Stop only if they are in your lane"],
     "You must give way to any pedestrian on a pedestrian crossing, and be ready to stop for people about to use it."),
    ("What must you do at a children's crossing (with red and white CHILDREN CROSSING flags) when a child is on the crossing?",
     "Stop and stay stopped until there are no pedestrians on the crossing",
     ["Slow down and drive around the child", "Stop, then go when the child passes your lane", "Sound your horn to warn the child"],
     "At a children's crossing you must stop and wait until the crossing is completely clear of pedestrians."),
    ("May you overtake a vehicle that has stopped to let people use a pedestrian crossing?", "No, you must not overtake it",
     ["Yes, if you drive slowly", "Yes, if you sound your horn", "Yes, if no one is in your lane"],
     "A pedestrian may be hidden in front of the stopped vehicle. Stop behind it."),
    ("What does a single continuous white line in the middle of the road mean?", "You must not cross it to overtake",
     ["You may cross it to overtake when it is safe", "It marks a bicycle lane", "It is a parking line"],
     "You may cross a continuous dividing line only to enter or leave the road by the shortest route, or to avoid an obstruction."),
    ("Two lines are in the middle of the road: a broken line on your side and a continuous line on the far side. May you cross to overtake?",
     "Yes, if it is safe", ["No, never", "Only if the other driver agrees", "Only at night"],
     "Look at the line nearer to you. A broken line on your side means you may overtake when it is safe."),
    ("What is a painted island used for?", "To separate traffic; you may drive on it for up to 50 metres to enter a turning lane, unless it is surrounded by a continuous line",
     ["Parking for short stops", "Overtaking slow vehicles", "Waiting for passengers"],
     "Painted islands guide traffic. You may use one briefly to enter a turning lane only if it is not surrounded by a continuous line."),
    ("What does a KEEP CLEAR marking on the road mean?", "Do not stop on the marked area, even in a traffic queue",
     ["Do not drive over it at all", "Parking is free there", "A bus stop is there"],
     "Keep the area clear so that vehicles can come out of a side road or driveway."),
    ("May you drive in a bicycle lane?", "Only for up to 50 metres to enter or leave the road, or to turn, giving way to bicycles",
     ["Yes, at any time if it is empty", "Only on weekends", "Only to overtake slow cars"],
     "Bicycle lanes are for bicycles. You may use one for a short distance (up to 50 metres) to turn or enter a road, giving way to riders."),
    ("What colour are the reflectors on guide posts on the left side of the road?", "Red", ["White", "Blue", "Green"],
     "Guide posts have red reflectors on the left side of the road and white reflectors on the right, so you can see the road edge at night."),
    ("What does a continuous white line across your lane at an intersection mean?", "It is a stop line: stop behind it when you must stop",
     ["It is a give way line for pedestrians only", "It marks a bus stop", "It shows where to park"],
     "When a stop sign or a red light tells you to stop, stop behind the stop line."),
    ("What does a broken white line across your lane at an intersection mean?", "It is a give way line: give way at that line",
     ["You must stop at it every time", "You must not cross it", "It marks a parking space"],
     "A broken line across the lane, often with a give way sign, shows where to give way."),
]
MARK_TF = [
    "in Australia you may turn left on a red light only where [a sign permits it|no one is coming|it is after dark|you have stopped for three seconds]",
    "a steady yellow light means you should stop [if you can do so safely|only if a police car is near|never|always, even if you would skid]",
    "a flashing yellow light means [go with caution and give way as normal|stop and wait for green|you have priority|the road is closed]",
    "if traffic lights are not working and there are no signs, you give way to vehicles on your [right|left|behind you|nobody]",
    "when you turn right at a green light with no arrow, you must give way to [oncoming traffic going straight or turning left|nobody|vehicles behind you|parked cars]",
    "a red right arrow means you must not [turn right|go straight|turn left|stop]",
    "a white B traffic light is for [buses|bicycles|boats|bridges]",
    "the order of Australian traffic lights is green, yellow, then [red|green|flashing yellow|red and yellow]",
    "a flashing red standing figure tells pedestrians [not to start crossing|to start crossing|to cross quickly|to wait in the middle]",
    "at a children's crossing you must stay stopped until [no pedestrians are on the crossing|the child passes your lane|the flags are lowered|a car behind you sounds its horn]",
    "you must not overtake a vehicle that has stopped at a [pedestrian crossing|bus stop with no one there|car park entrance|petrol station]",
    "you may cross a continuous dividing line to [enter or leave the road by the shortest route|overtake a slow truck|pass a cyclist at speed|save time]",
    "a broken dividing line on your side means you may overtake [when it is safe|at any time|never|only on weekends]",
    "you may drive on a painted island for up to [50 metres|5 metres|200 metres|1 kilometre] to enter a turning lane",
    "you must not drive on a painted island that is [surrounded by a continuous line|painted white|near a school|on a highway]",
    "you must not stop your vehicle on a [KEEP CLEAR marking|side street with no markings|driveway of your own home|wide shoulder of a country road]",
    "you may drive in a bicycle lane for up to [50 metres|100 metres|10 metres|500 metres] to enter or leave the road",
    "guide posts on the left side of the road have [red|white|blue|green] reflectors",
    "guide posts on the right side of the road have [white|red|blue|yellow] reflectors",
    "a continuous white line across your lane at an intersection is a [stop line|give way line|parking line|bus line]",
    "a broken white line across your lane at an intersection is a [give way line|stop line|bicycle line|parking line]",
    "lane arrows on the road show the [directions vehicles in that lane must go|speed limit for the lane|lane for buses|place to park]",
    "you must give way to a pedestrian who is [on a pedestrian crossing|on the footpath far from the road|in a shop|waiting for a bus]",
]


def guide_post(R, lv):
    side = R.choice(["left", "right"])
    if R.random() < 0.5:
        a = "Red" if side == "left" else "White"
        w = [x for x in ["Red", "White", "Blue", "Yellow"] if x != a]
        return item("You are driving at night on a country road. What colour are the reflectors on the guide posts on the %s side of the road?" % side, a, w,
                    "Guide posts have red reflectors on the left side and white reflectors on the right side, so you can tell where the road edge is.")
    col = R.choice(["red", "white"])
    a = "On the left side of the road" if col == "red" else "On the right side of the road"
    w = [x for x in ["On the left side of the road", "On the right side of the road", "On the median strip only", "Only at railway crossings"] if x != a]
    return item("At night you see a line of guide posts with %s reflectors. Where are they?" % col, a, w,
                "Red reflectors are on the left side of the road and white ones on the right.")


LANES_USE = [("bicycle lane", 50, "a bicycle lane", "You may drive in a bicycle lane for up to 50 metres to enter or leave the road, or to turn, giving way to riders."),
             ("bus lane", 100, "a bus lane during its hours", "You may drive in a bus lane (during its hours) for up to 100 metres to enter or leave the road, or to turn."),
             ("transit lane", 100, "a T2 transit lane with only you in the car", "With too few people for a transit lane, you may use it for up to 100 metres to enter or leave the road, or to turn."),
             ("painted island", 50, "a painted island that is not surrounded by a continuous line",
              "You may drive on a painted island (not surrounded by a continuous line) for up to 50 metres to enter a turning lane.")]
WHY_USE = ["turn left into a side street", "turn into a driveway", "reach a left-turn lane", "turn left into a car park", "reach a right-turn lane"]


def lane_use(R, lv):
    nm, lim, txt, why = R.choice(LANES_USE)
    goal = R.choice(WHY_USE)
    if nm == "painted island" and "left" in goal and "lane" not in goal:
        return None
    if nm != "painted island" and goal == "reach a right-turn lane":
        return None
    d = R.choice([10, 20, 30, 40, 45, 50, 60, 70, 80, 90, 100, 120, 150, 200])
    ok = d <= lim
    form = R.randrange(2)
    if form == 0:
        a = "Yes, if it is safe" if ok else "No, it is too far"
        w = [x for x in ["Yes, if it is safe", "No, it is too far", "Yes, as far as you like if it is empty", "Only with your hazard lights on"] if x != a]
        return item("You want to %s, which is %d metres ahead. May you drive in %s to get there?" % (goal, d, txt), a, w,
                    why + " %d metres is %s the limit." % (d, "within" if ok else "more than"))
    a = "%d metres" % lim
    w = ["%d metres" % x for x in (10, 20, 50, 100, 200, 500) if x != lim][:5]
    R.shuffle(w)
    return item("What is the furthest you may drive in %s to %s?" % (txt, goal), a, w[:3], why)


CROSS = [
    ("a pedestrian crossing (zebra stripes)", "A woman is walking across the crossing, on the far half of the road.", "stop",
     "You must give way to any pedestrian on a pedestrian crossing, even on the far side of the road."),
    ("a pedestrian crossing (zebra stripes)", "A man is standing on the footpath next to the crossing, looking at his phone, facing away from the road.", "slow",
     "No one is on the crossing, but people near it may step out. Slow down and be ready to stop."),
    ("a pedestrian crossing (zebra stripes)", "A car in the lane next to you has stopped at the crossing.", "stopbehind",
     "You must not overtake or pass a vehicle that has stopped at a pedestrian crossing; a pedestrian may be hidden in front of it."),
    ("a pedestrian crossing (zebra stripes)", "Traffic is banked up and you would have to stop on the crossing.", "wait",
     "Do not enter a crossing if you would have to stop on it. Wait before the crossing until there is room."),
    ("a children's crossing with the red and white flags displayed", "A child has just left the far kerb and the crossing is now empty.", "go",
     "At a children's crossing you stay stopped while any pedestrian is on it. Once it is completely clear, you may go."),
    ("a children's crossing with the red and white flags displayed", "A child is on the crossing, on the far side of the road.", "stop",
     "At a children's crossing you must stop and stay stopped until there are no pedestrians on the crossing."),
    ("a children's crossing with the red and white flags displayed", "A school crossing supervisor is holding up a STOP sign.", "stop",
     "Obey the school crossing supervisor's STOP sign and wait until the crossing is clear."),
    ("a children's crossing with no flags displayed (outside school times)", "A man is about to step onto the crossing.", "stop",
     "When the flags are not out, treat it like other crossings: give way to anyone on it or about to step onto it."),
    ("pedestrian lights showing green for you", "An elderly man is still crossing the road you are turning into.", "stop",
     "When you turn, give way to pedestrians crossing the road you are entering, even if your light is green."),
    ("a shared zone", "Children are playing on the road ahead.", "stop",
     "In a shared zone, drive at no more than 10 km/h and give way to pedestrians."),
]
CANS = {"stop": "Stop and give way until the pedestrians are off the crossing", "slow": "Slow down and be ready to stop",
        "stopbehind": "Stop behind the car; do not pass it", "wait": "Wait before the crossing until there is room",
        "go": "Go on carefully, since the crossing is clear"}


def crossing(R, lv):
    where, sit, k, why = R.choice(CROSS)
    a = CANS[k]
    w = [v for x, v in CANS.items() if x != k] + ["Sound your horn and drive through"]
    w = near(R, w, a)
    return item("You are coming to %s. %s What should you do?" % (where, sit), a, w, why)


DIV = [("a single broken white line", True), ("a single continuous white line", False), ("two continuous white lines", False),
       ("two lines: continuous on your side, broken on the far side", False), ("two lines: broken on your side, continuous on the far side", True)]
DO = [("overtake a slow car", "pass"), ("turn right into a driveway", "enter"), ("go around a broken-down truck blocking your lane", "avoid"),
      ("make a U-turn", "uturn"), ("overtake a tractor going 25 km/h", "pass")]


def dividing(R, lv):
    line, br = R.choice(DIV)
    act, k = R.choice(DO)
    if k == "pass":
        ok, why = br, "You may cross a dividing line to overtake only when the line nearer to you is broken, and it is safe."
    elif k in ("enter", "avoid"):
        ok, why = True, "You may cross any dividing line by the shortest route to enter or leave the road, or to avoid an obstruction, when it is safe."
    else:
        ok, why = br, "You must not make a U-turn across a continuous dividing line, or across a continuous line on your side."
    a = "Yes, if it is safe" if ok else "No"
    w = [x for x in ["Yes, if it is safe", "No", "Only if you sound your horn first", "Only at night when the road is empty"] if x != a]
    return item("The middle of the road is marked with %s. May you cross it to %s?" % (line, act), a, w, why)


UNITS = [
    U("regulatory-signs", 1, "Regulatory Signs: Stop, Give Way, Speed and Lane Signs", "Regulatory Signs",
      "NSW Driver Knowledge Test (DKT) practice on regulatory signs: stop and give way, speed limits, school zones, No Stopping and No Parking, bus and transit lanes, with answers.",
      "Red ring: speed limit. Red slash: not allowed", "Stop and give way, 50 and 100 km/h defaults, 40 km/h school zones, shared zones, No Stopping, No Parking, clearways, bus and transit lanes.",
      "Regulatory signs: signs that give road rules you must obey",
      ["Stop at the <b>stop line</b> (or as near as you can to the intersection) and give way. At a <b>give way</b> sign, stop only if you need to.",
       "A <b>red ring</b> shows the speed limit. With no sign it is <b>50 km/h</b> in built-up areas and <b>100 km/h</b> elsewhere in NSW. School zones are <b>40 km/h</b>.",
       "<b>No Stopping</b>: do not stop at all. <b>No Parking</b>: stop up to <b>2 minutes</b> to drop off or pick up, staying within <b>3 m</b>."],
      [("It is Tuesday at 3 pm during school term. You drive into a school zone on a road with a 60 km/h limit. How fast may you go?",
        ["School zones apply 8–9:30 am and 2:30–4 pm", "3 pm is inside the afternoon time"], "40 km/h")],
      ["Rolling through a stop sign without a complete stop.", "Stopping under a No Stopping sign to drop someone off.", "Forgetting the school zone limit on school days."],
      [("How many questions are on the NSW Driver Knowledge Test?", "The DKT has 45 questions: 15 general knowledge (you need at least 12 correct) and 30 road safety (you need at least 29 correct)."),
       ("Are the road rules the same in every state?", "Most are the same, because every state uses the Australian Road Rules, but some details (such as school zone times and P-plate conditions) differ.")],
      dict(qa=REG_QA, tf=REG_TF, topic="regulatory signs"),
      [(16, Q.meaning(REG)), (10, Q.action(REG)), (8, Q.name(REG)), (5, Q.group_of(ALL)), (12, Q.pick(REG, ALL, 6)),
       (4, Q.odd_kind(REG, ALL)), (8, Q.pair(REG)), (14, Q.speed), (8, Q.shape), (7, school_time)]),
    U("warning-signs", 2, "Warning Signs: Curves, Animals, Floodways and Hazards", "Warning Signs",
      "NSW Driver Knowledge Test (DKT) practice on warning signs: curves and advisory speeds, kangaroos and stock, floodways, dips, merging, hazard markers and railway crossings, with answers.",
      "Yellow diamonds warn of hazards ahead", "Curves and advisory speeds, chevrons, kangaroos, wombats and stock, floodways and dips, Form One Lane, hazard markers and level crossings.",
      "Warning signs: hazards and changes in the road ahead",
      ["Warning signs are <b>yellow diamonds</b>. A yellow plate under a curve sign gives the <b>advised safe speed</b> in good conditions.",
       "Watch for animals at <b>dawn, dusk and night</b>. If one runs out, <b>brake firmly and do not swerve</b>.",
       "If a floodway is under water, <b>do not drive through</b>. Where two lanes form one, give way to the vehicle <b>ahead</b> of you."],
      [("A curve sign has a 45 km/h plate under it. The limit is 80 km/h and it is raining. How fast should you take the curve?",
        ["The plate shows the safe speed in good conditions", "Rain makes the road slippery"], "Slower than 45 km/h")],
      ["Taking a curve faster than the advisory speed.", "Swerving sharply to miss an animal.", "Driving into floodwater because it looks shallow."],
      [("Are advisory speed signs the law?", "They are advice, not a limit, but if you go faster and crash you can still be charged with driving dangerously."),
       ("What should I do if I hit a kangaroo?", "Stop safely, turn on your hazard lights, check for injuries and call 000 if anyone is hurt. Do not approach a large injured animal; a wildlife rescue group can help.")],
      dict(qa=WARN_QA, tf=WARN_TF, topic="warning signs"),
      [(16, Q.meaning(WARN)), (10, Q.action(WARN)), (8, Q.name(WARN)), (5, Q.group_of(ALL)), (12, Q.pick(WARN, ALL, 6)),
       (4, Q.odd_kind(WARN, ALL)), (8, Q.pair(WARN)), (8, Q.shape)]),
    U("roadwork-and-guide-signs", 3, "Roadwork, Direction and Service Signs", "Roadwork and Guide Signs",
      "NSW Driver Knowledge Test (DKT) practice on roadwork signs, traffic controllers, detours, green direction signs, blue service signs, brown tourist signs and route markers, with answers.",
      "Obey roadwork limits whenever they are shown", "Roadwork speed limits, STOP and SLOW bats, Prepare to Stop, lane closures and detours, direction, service and tourist signs, route markers.",
      "Temporary roadwork signs and guide and information signs",
      ["Obey <b>traffic controllers</b>: STOP means stop and wait, SLOW means go ahead carefully. Roadwork limits apply <b>whenever they are displayed</b>.",
       "<b>Green</b> signs give directions and distances, <b>blue</b> signs show services, <b>brown</b> signs show tourist attractions.",
       "Route markers: <b>M</b> = motorway, <b>A</b> = major route, <b>B</b> = other through route."],
      [("A traffic controller shows STOP and then turns the bat to SLOW. A roadwork limit of 40 km/h is shown. What do you do?",
        ["STOP: stop and wait", "SLOW: go ahead carefully", "Keep to 40 km/h"], "Stop, then drive through slowly at no more than 40 km/h")],
      ["Speeding up in road works because no workers are visible.", "Waiting until the last moment to merge at a lane closure.", "Mixing up blue service signs and brown tourist signs."],
      [("Why are there roadwork limits when no one is working?", "The road may still have loose gravel, holes, narrow lanes or barriers close to the traffic."),
       ("Where do I find rest areas on a long drive?", "Look for blue rest area signs, and plan to stop at least every two hours.")],
      dict(qa=TEMP_QA, tf=TEMP_TF, topic="roadwork and guide signs"),
      [(14, Q.meaning(INFO)), (9, Q.action(INFO)), (7, Q.name(INFO)), (5, Q.group_of(ALL)), (10, Q.pick(INFO, ALL, 8)),
       (5, Q.odd_kind(INFO, ALL)), (8, Q.pair(INFO, 8)), (6, Q.shape), (28, Q.distance), (6, Q.need), (10, Q.work)]),
    U("traffic-lights-and-road-markings", 4, "Traffic Lights, Pedestrian Crossings and Road Markings", "Traffic Lights and Road Markings",
      "NSW Driver Knowledge Test (DKT) practice on traffic lights and arrows, flashing yellow lights, pedestrian and children's crossings, dividing lines, painted islands and bicycle lanes, with answers.",
      "No left turn on red unless a sign allows it", "Lights and arrows, B lights, lights that are out, pedestrian and children's crossings, dividing lines, lane arrows and bicycle lanes.",
      "Traffic lights, pedestrian crossings and road markings",
      ["In Australia you may <b>not turn left on red</b> unless a sign allows it. Turning right on green, give way to <b>oncoming traffic</b>.",
       "Flashing yellow, or lights that are out: give way as at an intersection without signals, usually to vehicles on your <b>right</b>.",
       "Do not cross a <b>continuous line on your side</b> to overtake. You may use a bicycle lane or painted island for up to <b>50 m</b> to turn."],
      [("Your light is green and you want to turn right. An oncoming car is going straight and a pedestrian is crossing the road you want to enter. What do you do?",
        ["Give way to the oncoming car", "Give way to the pedestrian", "Turn when both are clear"], "Wait, then turn when the car and the pedestrian have passed")],
      ["Turning left on red where no sign allows it.", "Speeding up on a yellow light.", "Overtaking a car that has stopped at a pedestrian crossing."],
      [("Can I turn left on a red light in Australia?", "Only where a sign says LEFT TURN ON RED PERMITTED AFTER STOPPING. You must stop first and give way to pedestrians and vehicles."),
       ("What do I do if the traffic lights are out?", "Treat the intersection as if there were no signals: give way to vehicles on your right, and when turning, to pedestrians and oncoming traffic.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="traffic lights and road markings"),
      [(16, Q.signal_q), (40, Q.scene), (14, Q.ped_light), (12, Q.centre), (8, Q.lane_line), (6, Q.lane_arrow), (40, Q.lane_pic), (4, Q.light_next), (8, guide_post), (36, lane_use), (14, crossing), (20, dividing)]),
]
