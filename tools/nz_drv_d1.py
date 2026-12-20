# -*- coding: utf-8 -*-
"""New Zealand learner licence theory test practice, part 1: road signs, traffic lights and road markings (drv.py nz road-signs)."""
import drv
import nz_drv_signs as S
import nz_drv_q as Q
from sci_common import item
from us_dmv import near

REG, WARN = S.keys("reg"), S.keys("warn")
INFO = S.keys("temp") + S.keys("info")
ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("nz", *a, **k)


# ================================================================ regulatory signs
REG_QA = [
    ("Where must you stop at a stop sign?", "At the limit line, or if there is none, where you can see traffic on the road you are entering",
     ["Just past the sign, in the middle of the intersection", "Anywhere near the sign, as long as you slow down", "Only where other traffic is coming"],
     "Stop completely behind the limit line. If there is no line, stop where you can see clearly, then give way to all traffic before you go."),
    ("What must you do at a stop sign when no other traffic is in sight?", "Come to a complete stop, then go when it is safe",
     ["Slow down and roll through, since no one is coming", "Sound your horn and keep going", "Stop only if it is dark"],
     "A stop sign always means a complete stop, even if the road looks empty."),
    ("What must you do at a give way sign?", "Slow down, stop if you need to, and give way to all traffic on the road you are entering or crossing",
     ["Always stop for at least three seconds, even if the road is empty", "Speed up so that traffic behind you does not slow down", "Sound your horn and drive into the intersection"],
     "A give way sign means you must let traffic on the other road go first. You stop only if you need to."),
    ("What does a red ring around a number mean?", "The number is the speed limit in kilometres per hour",
     ["The number is the distance to the next town", "The number is the advised speed for a curve", "The number is the minimum speed"],
     "A speed limit sign shows the maximum legal speed. Drive slower when conditions are poor."),
    ("If there is no speed limit sign, what is the usual limit in a town or city?", "50 km/h",
     ["60 km/h", "40 km/h", "70 km/h"], "In urban areas the usual limit is 50 km/h unless signs show something else."),
    ("If there is no speed limit sign, what is the usual limit on an open road?", "100 km/h",
     ["110 km/h", "80 km/h", "90 km/h"], "On open roads the usual limit is 100 km/h. Some expressways are signed 110 km/h, and many roads have lower posted limits."),
    ("What is the speed limit when you pass a school bus that has stopped to let children on or off?", "20 km/h, in either direction",
     ["30 km/h, only if you are behind the bus", "40 km/h, in either direction", "50 km/h, the normal town limit"],
     "Children may run out from behind the bus. Slow to 20 km/h when passing a stationary school bus, whichever way you are going."),
    ("What does a school variable speed limit sign mean when it is lit or flashing?", "The lower limit shown on the sign applies, usually 30 km/h in towns",
     ["The limit applies only to school buses", "You must stop until the children have crossed", "It is advice only, so you may keep to the normal limit"],
     "Variable speed limit signs outside schools show a lower limit before and after school. When the sign is lit, the lower limit is the law."),
    ("What does a Clearway sign mean?", "You must not stop or park in that lane during the times shown",
     ["You may park for 2 minutes during the times shown", "The lane is clear of road works", "Only trucks may use the lane"],
     "Clearways keep busy roads moving at peak times. Vehicles stopped in a clearway may be towed away."),
    ("When may you drive in a bus lane with your car during its hours?", "For up to 50 metres to turn into or out of a side road or driveway",
     ["At any time if the lane is empty", "Only on weekends", "Never, for any reason"],
     "You may use a bus lane for up to 50 metres to turn into or out of a side road, driveway or other entrance. Check the times on the sign."),
    ("A sign shows a T2 lane. Who may use it during the times shown?", "Vehicles with at least two people in them, plus the other vehicles shown on the sign",
     ["Only buses and taxis", "Only vehicles with three or more people", "Any vehicle at any time"],
     "A T2 lane is for vehicles carrying at least two people, including the driver. A T3 lane needs at least three."),
    ("What does a Keep Left Unless Passing sign mean?", "Drive in the left lane, and use the right lane only to pass",
     ["Drive in the right lane unless you are turning left", "Passing is not allowed on this road", "You must keep left of the median island only"],
     "On roads with two or more lanes going your way, keep left so that faster traffic can pass on the right."),
    ("What does a red circle with a white horizontal bar mean?", "No entry", ["One way", "No parking", "Road closed for repairs"],
     "No Entry signs face traffic that would be going the wrong way, for example into a one-way street."),
    ("What must you do at a railway level crossing that has a give way sign but no lights?", "Slow down, look and listen both ways, and give way to any train",
     ["Speed up to get across the tracks quickly", "Stop only if you hear a horn", "Drive across without looking, since there are no lights"],
     "At a crossing without lights, slow down and be ready to stop. Trains always have priority."),
    ("At a railway crossing, the red lights are flashing and the bells are ringing, but you cannot see a train. What should you do?", "Stop and wait until the lights and bells stop",
     ["Cross carefully, since no train is visible", "Drive around the barrier arms", "Stop, then go if the train is far away"],
     "Flashing red lights at a level crossing mean stop. Do not go until the lights stop flashing and any barrier arms are fully up."),
    ("A one-lane bridge sign has a red circle with a small red arrow and a large black arrow. What does it mean?", "You must give way to vehicles coming the other way",
     ["You have priority over oncoming vehicles", "Only one vehicle may be on the road at a time", "The bridge is closed to trucks"],
     "The red circle sign tells you to give way. Wait until oncoming vehicles have crossed before you drive onto the bridge."),
    ("A one-lane bridge sign is a blue rectangle with a large white arrow pointing up. What does it mean?", "You have priority, but must still be ready to stop",
     ["You must give way to oncoming vehicles", "The bridge is for buses only", "You must sound your horn before crossing"],
     "The blue sign gives you priority over oncoming vehicles. If one is already on the bridge, let it finish crossing."),
    ("Who may direct you to drive against a red light or a sign?", "A police officer or other authorised person directing traffic",
     ["Any pedestrian on the corner", "A bus driver waiting behind you", "Any driver who flashes their headlights"],
     "Directions from police and authorised people override signs and lights."),
    ("Who must you give way to when you enter a roundabout?", "All vehicles that will cross your path from your right",
     ["Only vehicles entering on your left", "Nobody, if you got there first", "Only buses and trucks"],
     "At a roundabout, give way to all traffic coming from your right, including vehicles already on the roundabout."),
    ("What does a sign with a black arrow on a white background and the words ONE WAY mean?", "Traffic on the road moves only in the direction of the arrow",
     ["You must turn in the direction of the arrow at the next corner", "There is only one lane ahead", "You are on the wrong road"],
     "On a one-way road all traffic goes in the same direction. Do not drive against the arrow."),
    ("Where must you not make a U-turn?", "Where a No U-Turn sign is shown, or where you cannot see far enough to do it safely",
     ["Anywhere in a town or city", "On any road with a speed limit above 50 km/h", "Only near schools"],
     "You may make a U-turn only where it is allowed and safe, and you must give way to all other traffic while you do it."),
    ("Who must you give way to when you make a U-turn?", "All other traffic, from any direction",
     ["Only vehicles coming from your right", "Only pedestrians", "Nobody, if you signal first"],
     "During a U-turn you must give way to everyone else on the road."),
]
REG_TF = [
    "the stop sign has [eight|six|five|four] sides",
    "the give way sign is a red-bordered triangle that points [down|up|left|right]",
    "at a stop sign you must come to a [complete stop|rolling stop|stop only if traffic is coming|stop only at night]",
    "unless a sign shows otherwise, the usual speed limit in a town or city is [50 km/h|60 km/h|40 km/h|70 km/h]",
    "unless a sign shows otherwise, the usual speed limit on an open road is [100 km/h|110 km/h|90 km/h|80 km/h]",
    "when you pass a stationary school bus that is picking up or dropping off children, you must not go faster than [20 km/h|30 km/h|40 km/h|50 km/h]",
    "the 20 km/h rule for a stationary school bus applies to traffic going [in both directions|only in the same direction as the bus|only towards the bus|only on open roads]",
    "a school variable speed limit applies when the sign is [lit or flashing|turned off|covered|on weekends]",
    "you may drive in a bus lane during its hours for up to [50 metres|5 metres|500 metres|1 kilometre] to turn into or out of a side road",
    "a T2 lane may be used by vehicles carrying at least [two|three|four|five] people",
    "a T3 lane may be used by vehicles carrying at least [three|two|four|five] people",
    "a red circle with a red line across a symbol means the action is [not allowed|allowed|advised|ahead]",
    "a red ring around a number shows the [maximum speed|minimum speed|advised speed for a curve|distance to the next town]",
    "a red circle with a white horizontal bar means [no entry|no parking|one way|road closed]",
    "on a road with a Keep Left Unless Passing sign, you should use the right lane only to [pass|park|stop for a rest|travel slowly]",
    "at a roundabout you must give way to traffic coming from your [right|left|behind you|nowhere]",
    "at a railway crossing with flashing red lights you must [stop and wait until the lights stop flashing|slow down and cross quickly|stop only if you see a train|sound your horn and cross]",
    "a Clearway sign means you must not [stop|turn left|pass|use your headlights] in that lane during the times shown",
    "a One Way sign shows that traffic moves in [one direction only|both directions|the left lane only|the right lane only]",
    "directions from a police officer [override|do not change|are less important than|must be checked against] traffic signs and lights",
    "when a sign says LEFT LANE MUST TURN LEFT, vehicles in the left lane must [turn left|go straight|turn right|stop]",
    "a vehicle stopped in a clearway during clearway times may be [towed away|left there until the evening|parked for 2 minutes|left with hazard lights on]",
    "at a one-lane bridge, a red circle sign with a red arrow and a black arrow means you must [give way to oncoming vehicles|go first|stop for one minute|sound your horn]",
    "at a one-lane bridge, a blue sign with a large white arrow means you [have priority over oncoming vehicles|must give way to oncoming vehicles|must stop|may not cross]",
    "when you make a U-turn you must give way to [all other traffic|only traffic on your right|only pedestrians|nobody]",
    "you must not make a U-turn where a [No U-Turn sign is shown|give way sign is shown|bus stop is shown|speed limit sign is shown]",
]


def school_time(R, lv):
    """is the school variable speed limit sign on?"""
    state = R.choice([("lit and the 30 is flashing", True), ("turned off (blank)", False), ("lit up", True), ("blank because it is the middle of the night", False),
                      ("showing 30 with flashing lights", True), ("not lit on a Sunday afternoon", False)])
    limit = R.choice([50, 60])
    on = state[1]
    a = "30 km/h" if on else "%d km/h, the normal limit for the road" % limit
    w = [x for x in ["30 km/h", "%d km/h, the normal limit for the road" % limit, "20 km/h", "40 km/h"] if x != a]
    why = ("A school variable speed limit applies only when the sign is active. " +
           ("The sign is %s, so the limit is 30 km/h." % state[0] if on else "The sign is %s, so the normal limit of %d km/h applies." % (state[0], limit)))
    return item(S.one("school-zone", 120) + "You drive on a %d km/h road past a school. This sign is %s. What is the speed limit?" % (limit, state[0]), a, w, why)


def bus_pass(R, lv):
    sit = R.choice([("A school bus has stopped on your side of the road and children are getting off.", True),
                    ("A school bus has stopped on the other side of the road to let children off.", True),
                    ("A school bus is driving towards you and has not stopped.", False),
                    ("A school bus is parked at the depot behind a fence, with no children near it.", False)])
    lim = R.choice([50, 80, 100])
    a = "20 km/h" if sit[1] else "The normal speed limit, with care"
    w = [x for x in ["20 km/h", "The normal speed limit, with care", "40 km/h", "30 km/h"] if x != a]
    return item("You are on a %d km/h road. %s How fast may you go as you pass it?" % (lim, sit[0]), a, w,
                "Slow to 20 km/h when you pass a school bus that has stopped to pick up or drop off children, in either direction. "
                "The rule does not apply to a moving bus or one parked away from the road, but always watch for children.")


def one_lane(R, lv):
    k = R.choice(["one-lane-give-way", "one-lane-priority"])
    sit = R.choice(["An oncoming car is just about to drive onto the bridge.", "An oncoming truck is already halfway across the bridge.",
                    "No vehicles are coming the other way.", "An oncoming car is still 300 metres from the other end."])
    give = k == "one-lane-give-way"
    if "halfway" in sit:
        a = "Wait until the truck has crossed"
    elif "No vehicles" in sit:
        a = "Cross carefully"
    elif give:
        a = "Wait until the oncoming car has crossed"
    else:
        a = "Cross carefully, since you have priority"
    w = near(R, [x for x in ["Wait until the truck has crossed", "Cross carefully", "Wait until the oncoming car has crossed",
                             "Cross carefully, since you have priority", "Flash your lights and drive on", "Stop on the bridge to let it pass"] if x != a], a)
    why = ("This sign means you must give way to oncoming vehicles. " if give else "This sign gives you priority over oncoming vehicles. ") + \
          "Whatever the sign, never drive onto the bridge while another vehicle is already on it."
    return item(S.one(k, 120) + "You are coming to a one-lane bridge with this sign. %s What should you do?" % sit, a, w, why)


# ================================================================ warning signs
WARN_QA = [
    ("What does a yellow diamond-shaped sign usually mean?", "There is a hazard or change in the road ahead",
     ["You must stop ahead", "There is a service such as fuel ahead", "The speed limit changes ahead"],
     "Permanent warning signs are yellow diamonds. They tell you to slow down and look out for the hazard shown."),
    ("A curve sign has a yellow plate showing 45 km/h. The speed limit is 100 km/h. How fast should you take the curve in good conditions?", "About 45 km/h",
     ["100 km/h", "About 70 km/h", "About 25 km/h"], "The advisory speed plate shows the safe speed for the curve in good conditions. Slow down before you reach it."),
    ("What does a Kiwi Crossing sign mean?", "Kiwi may cross the road in this area, especially at night", ["A kiwi sanctuary has a car park ahead", "Only native birds may use the road", "The road is closed at night"],
     "Kiwi are hard to see at night. Slow down in kiwi areas and watch the road edges."),
    ("An animal runs onto the road in front of you at speed. What is usually safest?", "Brake firmly in a straight line and do not swerve",
     ["Swerve sharply into the other lane", "Speed up to get past before it moves", "Swerve onto the gravel shoulder"],
     "Swerving at speed can make you lose control or crash into oncoming traffic. Brake firmly and keep the car straight."),
    ("What does a Road Subject to Flooding sign warn you about?", "The road may be covered by water after heavy rain",
     ["There is a swimming pool nearby", "The road is closed in winter", "There is a bridge over a river"],
     "If water is over the road, do not drive in unless you are sure it is shallow and slow: it may be deeper and faster than it looks."),
    ("Water is flowing over the road ahead and you cannot see how deep it is. What should you do?", "Do not drive through; wait or find another route",
     ["Drive through quickly to avoid stalling", "Drive through slowly in a low gear", "Follow the car in front through the water"],
     "Even shallow flowing water can push a car off the road. If you cannot tell how deep it is, do not drive in."),
    ("What should you do when two lanes become one and the lane lines end?", "Merge in turn, letting one vehicle in at a time (zip merge)",
     ["Speed up so you are ahead when the lanes join", "Stop until the other lane is empty", "Use the shoulder to keep going"],
     "Where lanes merge, drivers take turns, like the teeth of a zip. Use both lanes until the merge point, then let one vehicle in at a time."),
    ("What does the yellow and black hazard marker tell you?", "There is an obstruction at the edge of the road; pass on the side the stripes slope down to",
     ["The road ends ahead", "You must stop and turn back", "There is a school nearby"],
     "Hazard markers show obstructions such as bridge rails. The stripes slope down towards the side you pass on."),
    ("What does a Steep Descent sign mean?", "A steep downhill slope is ahead; use a lower gear to control your speed",
     ["A steep uphill slope is ahead", "Trucks are not allowed", "The road surface is rough"],
     "On a steep downhill, use a lower gear so the engine helps slow the car and your brakes do not overheat."),
    ("What does a sign with black chevrons on a yellow background show?", "The road turns sharply in the direction of the chevrons",
     ["You may pass on the side of the chevrons", "There is a roundabout ahead", "The road is closed"],
     "Chevron boards guide you around sharp curves. Slow down before the curve."),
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
    ("What does a Two-Way Traffic sign mean?", "Traffic ahead moves in both directions on the same road", ["The road ahead is one way", "Two lanes merge ahead", "You may pass ahead"],
     "It often appears where a one-way road or divided road ends. Keep left."),
    ("Why should you slow down at the crest of a hill?", "You cannot see what is on the other side", ["It saves fuel", "It is always a school zone", "Passing is easier there"],
     "At the top of a hill you cannot see oncoming traffic or hazards. Do not pass near a crest."),
    ("What does a Stock sign (showing a cow) warn you about?", "Cattle or other farm animals may be on the road", ["A farm market is ahead", "Trucks carrying animals turn ahead", "The road is unsealed"],
     "Slow down and be ready to stop. Animals may move suddenly."),
    ("A farmer is moving a herd of cows along the road towards you. What should you do?", "Slow down or stop, and let the animals move around you",
     ["Sound your horn so they move faster", "Drive through the herd at a steady speed", "Flash your lights to scare them off the road"],
     "Stop or move very slowly and follow the farmer's signals. Noise and lights can make animals panic."),
]
WARN_TF = [
    "permanent warning signs are usually [yellow diamonds|red circles|blue rectangles|green rectangles]",
    "an advisory speed plate under a curve sign shows the [safe speed for the curve in good conditions|maximum speed for trucks only|minimum speed on the road|distance to the curve]",
    "kiwi are most likely to be on roads [at night|at midday|only in summer|only on weekends]",
    "if an animal runs in front of you at speed, it is usually safest to [brake firmly and not swerve|swerve sharply|speed up|turn off your headlights]",
    "if water is flowing over the road and you cannot tell how deep it is, you should [not drive through|drive through quickly|follow other cars through|drive through in neutral]",
    "where two lanes merge, drivers should [take turns, one vehicle at a time|race to get in front|stop and wait for an empty lane|use the shoulder]",
    "the stripes on a hazard marker slope down towards the side you should [pass on|stop on|park on|turn towards]",
    "on a steep descent you should use a [lower gear|higher gear|neutral gear|reverse gear]",
    "chevron boards show that the road [turns sharply|is closed|is one way|has a bus stop]",
    "a Low Clearance sign shows the [height of the structure ahead|width of the road|speed limit|distance to the next town]",
    "a Divided Road Ends sign means oncoming traffic will soon be [on the same road without a median|on a separate road|stopped|in a bus lane]",
    "a DIP sign warns that a dip may hide [vehicles or water|a school|a speed camera|a petrol station]",
    "you should not pass near the [crest of a hill|middle of a long straight with a clear view|start of a passing lane|end of a slow vehicle bay]",
    "a Children Crossing sign warns that [children may be crossing ahead|only children may cross|the school is closed|a school bus is parked]",
    "a Slippery When Wet sign means you should [slow down in wet weather|speed up to get through|use high beam|stop on the shoulder]",
    "a Stock sign warns that [cattle or other farm animals|kiwi only|horses and riders only|trucks] may be on the road",
    "when a herd of cows is on the road you should [slow down or stop and let them pass|sound your horn|drive through quickly|flash your lights]",
    "at a Railway Level Crossing Ahead sign you should [slow down and be ready to stop|speed up to cross quickly|sound your horn and keep going|change lanes]",
    "a Road Narrows sign means you should slow down and keep well to the [left|right|middle|shoulder]",
    "a Road Subject to Flooding sign warns that [water may cover the road after heavy rain|the road is always closed in winter|a swimming pool is near|a dam is ahead]",
]

# ================================================================ road works and information
TEMP_QA = [
    ("A worker holds up a STOP/GO paddle showing STOP. What must you do?", "Stop and wait until the paddle is turned to GO",
     ["Slow down and drive past carefully", "Stop, then go if no machines are moving", "Sound your horn so the worker moves"],
     "You must obey a worker directing traffic. STOP means stop and wait; GO means go ahead slowly."),
    ("What does a temporary speed limit at road works mean when no workers can be seen?", "You must still keep to the temporary limit until the sign that ends it",
     ["You may drive at the normal limit if no one is working", "It is only advice", "It applies only to trucks"],
     "Temporary speed limits apply whenever they are displayed. There may be loose chip seal, holes or hidden workers."),
    ("What colour are temporary road works signs?", "Orange", ["Blue", "Green", "Brown"],
     "Orange signs warn of temporary road works. Slow down and follow the temporary limits and directions."),
    ("What does a PREPARE TO STOP sign mean?", "A worker or temporary lights ahead may stop you", ["You must stop at the sign", "A stop sign has been removed", "The road ends ahead"],
     "Slow down and be ready to stop for the STOP/GO paddle or the temporary lights."),
    ("What does an END ROAD WORKS sign mean?", "The road works are finished and the normal limits apply again", ["A new road work zone starts", "The road is closed", "You must turn around"],
     "After the END ROAD WORKS sign, return to the normal speed limit when it is safe."),
    ("Why should you slow down on a road with fresh loose chip seal?", "Stones can be thrown up and the car can slide more easily",
     ["Chip seal makes the road stickier", "It helps the stones settle faster if you speed up", "Chip seal roads have no speed limit"],
     "Loose stones reduce grip and can break windscreens. Slow down and keep well back from the car in front."),
    ("What colour are signs that show tourist attractions?", "Brown", ["Blue", "Green", "Yellow"], "Brown signs with white writing show places of interest such as parks, walking tracks and wineries."),
    ("What colour are signs that show services such as fuel, a hospital or a rest area?", "Blue", ["Brown", "Yellow", "Red"],
     "Blue service signs help you find fuel, food, hospitals, rest areas and other services."),
    ("What does a red shield with a number on it show?", "The number of the state highway you are on", ["The speed limit on the road", "Which lane to use", "The number of lanes ahead"],
     "State highway markers help you follow a route, for example State Highway 1."),
    ("What does a No Through Road sign mean?", "The road is a dead end for vehicles", ["The road is one way", "Trucks may not use the road", "The road is closed for works"],
     "You can enter, but you will have to turn around to come back out."),
    ("Who may park in a parking space marked with the wheelchair symbol?", "Only drivers displaying a valid mobility parking permit",
     ["Anyone for up to 5 minutes", "Anyone with a passenger", "Only taxis"],
     "Mobility parks are only for vehicles that show a valid mobility parking permit."),
    ("When should you take a break on a long drive?", "When you feel tired, and at least every two hours",
     ["Only when your fuel tank is empty", "Only at night", "Never on a motorway"],
     "Fatigue causes many crashes. Stop and rest at least every two hours."),
    ("What should you do when you see a DETOUR sign?", "Follow the detour signs until you return to your route",
     ["Drive around the barriers on the closed road", "Stop and wait for the road to open", "Use any side street you like"],
     "A detour takes traffic around a closed road. Follow the signs back to your route."),
    ("A lane is closed ahead for road works. When should you move into the open lane?", "In good time and smoothly, merging in turn if traffic is heavy",
     ["At the very last moment, at full speed", "Only when a worker waves at you", "Never; drive along the closed lane"],
     "Signal and move over smoothly. If traffic is heavy, merge in turn with other drivers."),
]
TEMP_TF = [
    "when a worker shows a STOP/GO paddle turned to STOP you must [stop and wait|slow down and pass|turn around|sound your horn]",
    "a temporary speed limit at road works must be obeyed [whenever it is displayed|only when workers are visible|only during the day|only by trucks]",
    "temporary road works signs are [orange|blue|green|brown]",
    "brown signs show [tourist attractions|services such as fuel|road works|warnings]",
    "blue signs show [services such as fuel and hospitals|tourist attractions|warnings|speed limits]",
    "a red shield with a number shows the [state highway you are on|speed limit|distance to the next town|number of lanes]",
    "a No Through Road sign means the road is [a dead end for vehicles|one way|for buses only|closed for works]",
    "you should stop and rest at least every [two hours|six hours|ten hours|day] on a long drive",
    "an END ROAD WORKS sign means the [normal limits apply again|road works are starting|road is closed|detour begins]",
    "a PREPARE TO STOP sign warns that [you may be stopped ahead|you must stop at the sign|a school is ahead|the road ends]",
    "loose chip seal on the road means you should [slow down and keep well back|speed up to get through|drive close behind the car ahead|brake hard]",
    "a parking space with the wheelchair symbol is only for vehicles that display a [valid mobility parking permit|learner plate|taxi sign|tourist pass]",
    "distances on New Zealand road signs are shown in [kilometres|metres only|minutes|hours]",
]

# ================================================================ lights and road markings
MARK_QA = [
    ("What must you do at a steady red traffic light?", "Stop behind the limit line and wait for green",
     ["Stop, then turn left if the way is clear", "Slow down and go if no one is coming", "Stop, then go after three seconds"],
     "In New Zealand you must never turn left on a red light. Wait behind the limit line."),
    ("What does a steady yellow traffic light mean?", "Stop, unless you are so close that you cannot stop safely",
     ["Speed up to get through before it turns red", "Go if no one is coming", "Stop only if a police car is there"],
     "Yellow means red is about to come on. Stop if you can do so safely."),
    ("The traffic lights at an intersection are not working. What should you do?", "Treat it as an uncontrolled intersection and use the give way rules",
     ["Drive through, since no light tells you to stop", "Stop and wait until the lights work again", "Give way only to trucks"],
     "If the lights are out, give way as you would at an intersection without signals."),
    ("You are turning right at a green light (no arrow). Who must you give way to?", "Oncoming vehicles going straight or turning left, and pedestrians crossing the road you enter",
     ["No one, because the light is green", "Only vehicles behind you", "Only buses"],
     "Turning traffic gives way to traffic that is not turning, and right-turners give way to oncoming left-turners."),
    ("What does a red right arrow mean when the main light is green?", "You must not turn right, but you may go straight or turn left",
     ["You may turn right if the way is clear", "Everyone must stop", "Only buses may go"],
     "A red arrow controls only the direction it points. Wait for the arrow to go off or turn green."),
    ("What does a white B light at traffic lights mean?", "Only buses may go", ["All vehicles may turn", "Bicycles must stop", "The lights are broken"],
     "A white B signal lets buses move ahead of other traffic. Other vehicles must obey their own light."),
    ("Who must obey a bicycle-shaped traffic light?", "Cyclists", ["All drivers", "Pedestrians", "Buses only"],
     "Cycle signals control riders. Drivers obey the ordinary lights."),
    ("What does a flashing red figure at pedestrian lights mean for pedestrians?", "Do not start to cross; finish crossing if you have already started",
     ["Start crossing quickly", "Cross only if no cars are near", "Wait in the middle of the road"],
     "Drivers turning must still give way to pedestrians who are already crossing."),
    ("At a pedestrian crossing (zebra stripes with orange lights on poles), a person is on the crossing on the far side of the road. What must you do?",
     "Stop and give way to the pedestrian", ["Drive through, since they are not in your lane", "Sound your horn and keep going", "Speed up to pass before they reach your side"],
     "You must give way to any pedestrian on a pedestrian crossing, unless it is divided by a raised traffic island and they are on the other half."),
    ("A pedestrian crossing is divided by a raised traffic island. A pedestrian is on the other half of the road. What must you do?", "You may go carefully, because they are on the other side of the island",
     ["Stop until they reach the far footpath", "Sound your horn to warn them", "Stop until they reach the island and then go"],
     "Where a crossing is split by a raised traffic island, each half is treated as a separate crossing. Give way to pedestrians on your half."),
    ("Children from a school patrol hold out STOP signs at a school crossing. What must you do?", "Stop and stay stopped until the signs are taken in",
     ["Slow down and drive around the children", "Stop, then go when the children pass your lane", "Sound your horn to hurry them"],
     "School patrol STOP signs are legal stop signs. Stay stopped until the patrol pulls the signs back in."),
    ("Should you pass a vehicle that has stopped at a pedestrian crossing?", "No, stop behind it; a pedestrian may be hidden in front of it",
     ["Yes, if you drive slowly", "Yes, if you sound your horn", "Yes, if no one is in your lane"],
     "The driver has probably stopped for a pedestrian you cannot see. Stop behind them."),
    ("What does a solid yellow line on your side of the centre line mean?", "It is a no-passing line: you must not cross it or drive to the right of it",
     ["You may pass when it is safe", "It marks a cycle lane", "It is a parking line"],
     "No-passing lines are used where you cannot see far enough to pass safely, such as near curves and hills."),
    ("The centre line is broken white and there is a solid yellow line only on the other side. May you pass?", "Yes, if it is safe and you can see far enough",
     ["No, never", "Only if the other driver agrees", "Only at night"],
     "Look at the line on your side. With only the broken white line on your side you may pass when it is safe."),
    ("What is a flush median (an area of white diagonal stripes in the middle of the road) used for?", "Turning right into or out of a side road or driveway, travelling no more than 50 metres in it",
     ["Passing slow vehicles", "Parking for short stops", "Driving along as an extra lane"],
     "You may use a flush median to turn right and to wait for a gap, but you must not drive along it for more than 50 metres or use it to pass."),
    ("What do broken yellow lines along the edge of the road mean?", "No stopping at any time",
     ["Parking for up to 5 minutes", "Parking for mobility permit holders only", "A cycle lane"],
     "Broken yellow lines at the kerb mean you must not stop or park there at any time."),
    ("What is a limit line?", "A solid white line across your lane where you stop at a stop sign or a red light",
     ["A line that shows the speed limit", "A line at the edge of a parking space", "A line that ends a passing lane"],
     "When a sign or light tells you to stop, stop behind the limit line."),
    ("What do arrows painted in your lane at an intersection mean?", "Vehicles in that lane must go in a direction shown by the arrow",
     ["They are only a suggestion", "They show the speed limit", "They mark a bus stop"],
     "Lane arrows must be obeyed. Move into the right lane for your direction well before the intersection."),
    ("What does a KEEP CLEAR marking on the road mean?", "Do not stop on the marked area, even in a traffic queue",
     ["Do not drive over it at all", "Parking is free there", "A bus stop is there"],
     "Keep the area clear so that vehicles can come out of a side road, driveway or fire station."),
]
MARK_TF = [
    "in New Zealand you may turn left on a red light [never|when no one is coming|after dark|after stopping for three seconds]",
    "a steady yellow light means you should stop [unless you cannot stop safely|only if a police car is near|never|always, even if you would skid]",
    "if traffic lights are not working, you should treat the intersection as [uncontrolled and use the give way rules|a motorway|a pedestrian crossing|a car park]",
    "when you turn right at a green light with no arrow, you must give way to [oncoming traffic going straight or turning left|nobody|vehicles behind you|parked cars]",
    "a red right arrow means you must not [turn right|go straight|turn left|stop]",
    "a white B traffic light is for [buses|bicycles|boats|bridges]",
    "a flashing red figure tells pedestrians [not to start crossing|to start crossing|to cross quickly|to wait in the middle]",
    "school patrol STOP signs mean drivers must [stop until the signs are taken in|slow down only|stop for 3 seconds|sound their horn]",
    "on a pedestrian crossing divided by a raised island, you must give way to pedestrians [on your half of the crossing|anywhere on the road|only on the footpath|only at night]",
    "a pedestrian crossing has orange lights on poles at each end and [white stripes on the road|a red line on the road|no markings at all|a yellow box on the road]",
    "a solid yellow line on your side of the centre line means you must not [cross it to pass|turn left|use your lights|slow down]",
    "with only a broken white centre line on your side you may pass [when it is safe|at any time|never|only on weekends]",
    "you must not travel more than [50 metres|5 metres|200 metres|1 kilometre] along a flush median",
    "you may use a flush median to [turn right into or out of a side road|pass slow vehicles|park|drive as an extra lane]",
    "broken yellow lines at the edge of the road mean [no stopping at any time|parking for 5 minutes|a cycle lane|a bus lane]",
    "you must not stop your vehicle on a [KEEP CLEAR marking|side street with no markings|driveway of your own home|wide shoulder of a country road]",
    "a solid white line across your lane at a stop sign or traffic light is a [limit line|centre line|edge line|lane line]",
    "lane arrows on the road show the [directions vehicles in that lane must go|speed limit for the lane|lane for buses|place to park]",
    "you must give way to a pedestrian who is [on a pedestrian crossing|on the footpath far from the road|in a shop|waiting for a bus]",
    "the order of New Zealand traffic lights is green, yellow, then [red|green|flashing yellow|red and yellow]",
]

LANES_USE = [("bus lane", 50, "a bus lane during its hours", "You may drive in a bus lane during its hours for up to 50 metres to turn into or out of a side road or driveway."),
             ("transit lane", 50, "a T2 lane with only you in the car", "With too few people for a T2 lane, you may use it for up to 50 metres to turn into or out of a side road or driveway."),
             ("flush median", 50, "a flush median",
              "You may use a flush median to turn right and to wait to merge, but must not drive more than 50 metres along it.")]
WHY_USE = ["turn left into a side street", "turn into a driveway", "turn left into a car park", "turn right into a driveway", "turn right into a side street"]


def lane_use(R, lv):
    nm, lim, txt, why = R.choice(LANES_USE)
    goal = R.choice(WHY_USE)
    if nm == "flush median" and "left" in goal:
        return None
    if nm != "flush median" and "right" in goal:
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
    w = ["%d metres" % x for x in (10, 20, 100, 200, 500)]
    R.shuffle(w)
    return item("What is the furthest you may drive in %s to %s?" % (txt, goal), a, w[:3], why)


CROSS = [
    ("a pedestrian crossing (zebra stripes)", "A woman is walking across the crossing, on the far half of the road.", "stop",
     "You must give way to any pedestrian on a pedestrian crossing that is not divided by a raised traffic island."),
    ("a pedestrian crossing (zebra stripes)", "A man is standing on the footpath next to the crossing, looking at his phone, facing away from the road.", "slow",
     "No one is on the crossing, but people near it may step out. Slow down and be ready to stop."),
    ("a pedestrian crossing (zebra stripes)", "A car in the lane next to you has stopped at the crossing.", "stopbehind",
     "Do not pass a vehicle that has stopped at a pedestrian crossing; a pedestrian may be hidden in front of it."),
    ("a pedestrian crossing (zebra stripes)", "Traffic is banked up and you would have to stop on the crossing.", "wait",
     "Do not drive onto a crossing if you would have to stop on it. Wait before the crossing until there is room."),
    ("a school crossing point", "A school patrol is holding out STOP signs and the children have just reached the far footpath.", "patrol",
     "School patrol STOP signs mean stop. Stay stopped until the patrol takes the signs back in, even if the crossing looks clear."),
    ("a school crossing point", "The school patrol has taken its STOP signs back in and no one is on the crossing.", "go",
     "Once the signs are withdrawn and the crossing is clear, you may go on carefully."),
    ("a pedestrian crossing divided by a raised traffic island", "A man is walking on the far half, on the other side of the island.", "go",
     "On a crossing split by a raised island, each half is a separate crossing. Give way to people on your half."),
    ("a pedestrian crossing divided by a raised traffic island", "A girl is stepping off the island onto your half of the crossing.", "stop",
     "She is on your half of the crossing, so you must give way to her."),
    ("pedestrian lights showing green for you", "An elderly man is still crossing the road you are turning into.", "stop",
     "When you turn, give way to pedestrians crossing the road you are entering, even if your light is green."),
]
CANS = {"stop": "Stop and give way until the pedestrian is clear", "slow": "Slow down and be ready to stop",
        "stopbehind": "Stop behind the car; do not pass it", "wait": "Wait before the crossing until there is room",
        "go": "Go on carefully, since no one is on your half", "patrol": "Stay stopped until the STOP signs are taken in"}


def crossing(R, lv):
    where, sit, k, why = R.choice(CROSS)
    a = CANS[k]
    if k == "go" and "taken its STOP signs" in sit:
        a = "Go on carefully, since the crossing is clear"
    w = [v for x, v in CANS.items() if v != a and not (k == "go" and x == "go")] + ["Sound your horn and drive through"]
    w = near(R, w, a)
    return item("You are coming to %s. %s What should you do?" % (where, sit), a, w, why)


UNITS = [
    U("regulatory-signs", 1, "Regulatory Signs: Stop, Give Way, Speed and One-Lane Bridges", "Regulatory Signs",
      "NZ learner licence theory test practice on regulatory signs: stop and give way, speed limits, school speed signs and school buses, one-lane bridges, bus and T2 lanes, with answers.",
      "Red ring: speed limit. Red slash: not allowed", "Stop and give way, 50 and 100 km/h, school speed signs, 20 km/h past school buses, one-lane bridges, clearways, bus and T2 lanes.",
      "Regulatory signs: signs that give road rules you must obey",
      ["Stop behind the <b>limit line</b> and give way to all traffic. At a <b>give way</b> sign, stop only if you need to.",
       "A <b>red ring</b> shows the speed limit. The usual limit is <b>50 km/h</b> in towns and <b>100 km/h</b> on open roads. Pass a stopped school bus at <b>20 km/h</b>.",
       "At a one-lane bridge, a <b>red circle</b> means give way to oncoming vehicles; a <b>blue sign</b> means you have priority."],
      [("A school speed sign is flashing 30 outside a school on a 50 km/h road. How fast may you go?",
        ["The sign is active", "The lower limit applies while it is lit"], "30 km/h")],
      ["Rolling through a stop sign without a complete stop.", "Passing a stopped school bus at the normal speed.", "Driving onto a one-lane bridge while an oncoming car is on it."],
      [("How many questions are on the NZ learner licence theory test?", "The test has 35 multiple-choice questions taken from the Road Code, and you need 32 correct to pass."),
       ("Which book do the questions come from?", "The official New Zealand Road Code from NZ Transport Agency Waka Kotahi. Questions here follow its rules for car drivers.")],
      dict(qa=REG_QA, tf=REG_TF, topic="regulatory signs"),
      [(16, Q.meaning(REG)), (10, Q.action(REG)), (8, Q.name(REG)), (5, Q.group_of(ALL)), (12, Q.pick(REG, ALL, 6)),
       (4, Q.odd_kind(REG, ALL)), (8, Q.pair(REG)), (14, Q.speed), (8, Q.shape), (7, school_time), (7, bus_pass), (8, one_lane)]),
    U("warning-signs", 2, "Warning Signs: Curves, Kiwi, Stock, Floods and Hazards", "Warning Signs",
      "NZ learner licence theory test practice on warning signs: curves and advisory speeds, kiwi and stock, flooding, dips, merging, hazard markers and railway crossings, with answers.",
      "Yellow diamonds warn of hazards ahead", "Curves and advisory speeds, chevrons, kiwi and stock, flooding, dips, zip merging, hazard markers and level crossings.",
      "Warning signs: hazards and changes in the road ahead",
      ["Permanent warning signs are <b>yellow diamonds</b>. A yellow plate under a curve sign gives the <b>advised safe speed</b> in good conditions.",
       "Watch for kiwi and other animals at <b>night</b>, and for stock on rural roads. If an animal runs out, <b>brake firmly and do not swerve</b>.",
       "If water covers the road and you cannot tell how deep it is, <b>do not drive through</b>. Where two lanes merge, <b>take turns</b>."],
      [("A curve sign has a 45 km/h plate under it. The limit is 100 km/h and it is raining. How fast should you take the curve?",
        ["The plate shows the safe speed in good conditions", "Rain makes the road slippery"], "Slower than 45 km/h")],
      ["Taking a curve faster than the advisory speed.", "Swerving sharply to miss an animal.", "Driving into floodwater because it looks shallow."],
      [("Are advisory speed signs the law?", "They are advice, not a limit, but if you go faster and crash you can still be charged with careless or dangerous driving."),
       ("What should I do if I hit an animal on the road?", "Stop safely, turn on your hazard lights, check for injuries and call 111 if anyone is hurt or the road is blocked.")],
      dict(qa=WARN_QA, tf=WARN_TF, topic="warning signs"),
      [(16, Q.meaning(WARN)), (10, Q.action(WARN)), (8, Q.name(WARN)), (5, Q.group_of(ALL)), (12, Q.pick(WARN, ALL, 6)),
       (4, Q.odd_kind(WARN, ALL)), (8, Q.pair(WARN)), (8, Q.shape)]),
    U("road-works-and-guide-signs", 3, "Road Works, Direction and Service Signs", "Road Works and Guide Signs",
      "NZ learner licence theory test practice on road works signs, STOP/GO paddles, temporary speed limits, detours, direction, service and tourist signs and state highway markers, with answers.",
      "Obey temporary limits whenever they are shown", "Temporary speed limits, STOP/GO paddles, Prepare to Stop, lane closures and detours, direction, service and tourist signs.",
      "Temporary road works signs and guide and information signs",
      ["Obey a worker's <b>STOP/GO paddle</b>: STOP means stop and wait, GO means go ahead carefully. Temporary limits apply <b>whenever they are displayed</b>.",
       "<b>Orange</b> signs show road works, <b>blue</b> signs show services, <b>brown</b> signs show tourist attractions.",
       "A <b>red shield</b> with a number shows the state highway you are on."],
      [("A worker shows STOP and then turns the paddle to GO. A temporary limit of 30 km/h is shown. What do you do?",
        ["STOP: stop and wait", "GO: go ahead carefully", "Keep to 30 km/h"], "Stop, then drive through slowly at no more than 30 km/h")],
      ["Speeding up in road works because no workers are visible.", "Waiting until the last moment to merge at a lane closure.", "Mixing up blue service signs and brown tourist signs."],
      [("Why are there temporary limits when no one is working?", "The road may still have loose chip seal, holes, narrow lanes or barriers close to the traffic."),
       ("Where can I stop for a rest on a long drive?", "Look for blue rest area signs, and plan to stop at least every two hours.")],
      dict(qa=TEMP_QA, tf=TEMP_TF, topic="road works and guide signs"),
      [(14, Q.meaning(INFO)), (9, Q.action(INFO)), (7, Q.name(INFO)), (5, Q.group_of(ALL)), (10, Q.pick(INFO, ALL, 8)),
       (5, Q.odd_kind(INFO, ALL)), (8, Q.pair(INFO, 8)), (6, Q.shape), (28, Q.distance), (6, Q.need), (10, Q.work)]),
    U("traffic-lights-and-road-markings", 4, "Traffic Lights, Pedestrian Crossings and Road Markings", "Traffic Lights and Road Markings",
      "NZ learner licence theory test practice on traffic lights and arrows, lights that are out, pedestrian crossings and school patrols, no-passing lines, flush medians and yellow lines, with answers.",
      "Never turn left on a red light in NZ", "Lights and arrows, B lights, lights that are out, pedestrian crossings, school patrols, no-passing lines, flush medians and lane arrows.",
      "Traffic lights, pedestrian crossings and road markings",
      ["In New Zealand you must <b>never turn left on red</b>. Turning right on green, give way to <b>oncoming traffic</b> going straight or turning left.",
       "If the lights are out, treat it as an <b>uncontrolled intersection</b> and use the give way rules.",
       "Do not cross a <b>solid yellow line on your side</b> to pass. Do not drive more than <b>50 m</b> along a flush median. Broken yellow lines: <b>no stopping</b>."],
      [("Your light is green and you want to turn right. An oncoming car is going straight and a pedestrian is crossing the road you want to enter. What do you do?",
        ["Give way to the oncoming car", "Give way to the pedestrian", "Turn when both are clear"], "Wait, then turn when the car and the pedestrian have passed")],
      ["Turning left on a red light.", "Speeding up on a yellow light.", "Passing over a solid yellow line on your side."],
      [("Can I turn left on a red light in New Zealand?", "No. You must wait for a green light or a green left arrow, and then give way to pedestrians."),
       ("What do I do if the traffic lights are out?", "Treat the intersection as uncontrolled: turning traffic gives way to traffic that is not turning, and right-turners give way to oncoming left-turners.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="traffic lights and road markings"),
      [(16, Q.signal_q), (40, Q.scene), (14, Q.ped_light), (16, Q.centre), (6, Q.lane_arrow), (40, Q.lane_pic), (4, Q.light_next), (36, lane_use), (16, crossing)]),
]
