# -*- coding: utf-8 -*-
"""Indian learner's licence (LL) test practice, part 1: road signs, number plates, milestones, traffic lights, road markings and hand signals (drv.py in road-signs)."""
import drv
import in_drv_signs as S
import in_drv_q as Q
from sci_common import item
from us_dmv import near, cap
import au_drv_q as AU

MAND, CAUT, INFO = S.keys("mand") + S.keys("comp"), S.keys("caut"), S.keys("info")
ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("in", *a, **k)


def yn(R, ok, extra):
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No"] + extra if x != a]
    return a, w[:3]


# ================================================================ mandatory signs
MAND_QA = [
    ("What must you do at a STOP sign?", "Stop completely at the stop line and go only when the road is clear",
     ["Slow down and go on if no vehicle is in sight", "Sound the horn and drive straight through", "Stop only if a traffic policeman is there"],
     "A STOP sign means a full stop, even if the road looks empty. Then give way and go only when it is safe."),
    ("What must you do at a GIVE WAY sign?", "Slow down and let traffic on the main road go first, stopping if needed",
     ["Always stop for ten seconds, even if the road is empty", "Speed up so that you join before the traffic arrives", "Sound the horn so the main road traffic stops"],
     "A give way sign means vehicles on the road you are joining have priority. Stop only if you need to."),
    ("What shape is the STOP sign?", "An eight-sided red octagon", ["A red-bordered triangle pointing down", "A blue disc with a white bar", "A red ring with a number inside"],
     "The STOP sign is the only eight-sided sign, so you can recognise it even from behind or in poor light."),
    ("What shape is the GIVE WAY sign?", "A red-bordered triangle pointing down", ["An eight-sided red octagon", "A red-bordered triangle pointing up", "A blue rectangle"],
     "The give way sign is an upside-down triangle. A triangle pointing up is a cautionary (warning) sign."),
    ("Mandatory signs are mostly which shape?", "Circular", ["Triangular", "Rectangular", "Diamond-shaped"],
     "Mandatory (regulatory) signs are circles, except STOP (octagon) and GIVE WAY (triangle pointing down)."),
    ("What does a red ring with a red slash across a symbol mean?", "The action or vehicle shown is prohibited",
     ["The action shown is compulsory", "A hazard of that kind is ahead", "A facility of that kind is nearby"],
     "A red ring with a slash forbids what is shown, for example a right turn, a U-turn or the horn."),
    ("What does a blue disc with a white arrow mean?", "You must go in the direction of the arrow",
     ["You must not go in the direction of the arrow", "The road in the direction of the arrow is closed", "A hospital is in the direction of the arrow"],
     "Blue circles are compulsory signs: they tell you what you must do."),
    ("What does a red ring with a number such as 40 inside mean?", "The maximum speed allowed is 40 km/h",
     ["The minimum speed allowed is 40 km/h", "The next town is 40 km away", "Only 40 vehicles may park there"],
     "A number in a red ring is a speed limit in kilometres per hour."),
    ("What does the Horn Prohibited sign mean?", "You must not sound your horn in that area",
     ["You must sound your horn before the bend", "Horns are allowed only at night", "Only two-wheelers may use the horn"],
     "Horns are prohibited in silence zones, such as near hospitals, schools and courts."),
    ("Near which places are silence zones usually found?", "Hospitals, schools and courts",
     ["Petrol pumps, markets and bus stands", "Bridges, flyovers and toll plazas", "Railway crossings and hairpin bends"],
     "Silence zones protect patients, students and court work from noise. Do not use the horn there."),
    ("What does the No Parking sign allow?", "You may stop briefly to pick up or drop off, but you must not park",
     ["You may park for up to one hour", "You must not stop for any reason", "Only two-wheelers may park"],
     "No Parking forbids leaving your vehicle parked. No Stopping or Standing (a red cross) forbids even a short stop."),
    ("What does the No Stopping or Standing sign mean?", "You must not stop your vehicle there, even for a short time",
     ["You may stop for up to five minutes", "You may stop only to pick up passengers", "You must stop and wait for a signal"],
     "No Stopping or Standing is a blue disc with a red ring and a red cross. Do not stop at all."),
    ("What does the Overtaking Prohibited sign show?", "Two cars side by side, one red, inside a red ring",
     ["Two cars facing each other inside a blue disc", "A car with an arrow inside a red triangle", "A truck inside a blue rectangle"],
     "Do not overtake moving vehicles until a Restriction Ends sign or the end of the zone."),
    ("What does the Restriction Ends sign look like?", "A white disc with a black diagonal band",
     ["A blue disc with a red cross", "A red ring with a white bar", "A yellow triangle with an exclamation mark"],
     "It cancels the restrictions shown by earlier signs, such as no overtaking or a lower speed limit."),
    ("What does the Compulsory Keep Left sign tell you?", "Pass the island or obstruction on its left side",
     ["Turn left at the next junction", "Park on the left side of the road", "The road ahead is closed on the right"],
     "The white arrow points down to the left: keep to the left of the island."),
    ("What does the Compulsory Sound Horn sign tell you?", "Sound your horn here, usually before a blind bend",
     ["Do not use your horn in this area", "A horn repair shop is nearby", "Stop and let the vehicle behind overtake"],
     "On hill roads, a blue disc with a horn tells you to warn traffic you cannot see around the bend."),
    ("What does the No Entry sign look like?", "A red disc with a white horizontal bar", ["A red ring with a black arrow", "A blue disc with a white arrow", "A white disc with a black band"],
     "No Entry signs face traffic that would be going the wrong way, for example into a one-way street."),
    ("You see a Height Limit sign showing 3.5 m. Your truck is 3.8 m high. What should you do?", "Take another route; your truck is too tall",
     ["Drive under slowly with the hazard lights on", "Let some air out of the tyres and go on", "Go on, since the limit is only a guide"],
     "Do not go past a height limit if your vehicle is taller than shown; you could hit the bridge or structure."),
    ("You see a Width Limit sign showing 2 m. Your vehicle is 2.4 m wide. May you go on?", "No, your vehicle is too wide",
     ["Yes, if you drive very slowly", "Yes, if you sound the horn", "Yes, but only at night"],
     "Vehicles wider than the width shown must not go on."),
    ("What does a Load Limit sign showing 5 t mean?", "Vehicles weighing more than 5 tonnes must not go on",
     ["Vehicles must carry at least 5 tonnes", "Only 5 vehicles may cross at a time", "Trucks must slow to 5 km/h"],
     "Load limits protect weak bridges and roads from heavy vehicles."),
    ("What does the Compulsory Cycle Track sign mean?", "The track is for bicycles only, and cyclists must use it",
     ["Cycles are prohibited on this road", "Cyclists may cross the road ahead", "A bicycle shop is nearby"],
     "A blue disc with a white bicycle is a compulsory sign. Do not drive a motor vehicle on a cycle track."),
    ("Who may tell you to go against a red light or a sign?", "A traffic police officer directing traffic",
     ["Any passenger in your car", "The driver of a bus behind you", "Anyone standing on the footpath"],
     "Directions given by a traffic police officer come before traffic lights and signs."),
]
MAND_TF = [
    "a STOP sign has [eight|six|five|four] sides",
    "the GIVE WAY sign is a red-bordered triangle pointing [down|up|left|right]",
    "most mandatory signs are [circular|triangular|square|diamond-shaped]",
    "a red ring with a red slash means the action shown is [prohibited|compulsory|recommended|ahead]",
    "a blue disc with a white symbol shows something you [must do|must not do|may find nearby|should avoid]",
    "the number in a speed limit sign is in [kilometres per hour|metres per second|kilometres|metres per minute]",
    "at a STOP sign you must [stop completely|slow down|sound the horn|flash your lights]",
    "the No Entry sign is a red disc with a white [horizontal bar|vertical bar|cross|arrow]",
    "the No Stopping or Standing sign has a red [cross|slash|bar|number] on a blue disc",
    "the No Parking sign has a single red [slash|cross|bar|ring] on a blue disc",
    "the Restriction Ends sign is a white disc with a black [diagonal band|red cross|arrow|number]",
    "horns are prohibited near [hospitals|petrol pumps|markets|bus stands]",
    "a Compulsory Sound Horn sign is often placed before a [blind bend on a hill road|hospital|school|court]",
    "the Compulsory Keep Left sign means you pass the island on its [left|right|top|far] side",
    "a Width Limit sign shows the greatest [width|height|weight|speed] allowed",
    "a Height Limit sign shows the greatest [height|width|weight|length] allowed",
    "a Load Limit sign shows the greatest [weight|height|width|speed] allowed",
    "a Compulsory Cycle Track is for [bicycles only|all vehicles|buses only|parked cars]",
    "orders given by a traffic police officer come [before|after|below|only after] traffic lights and signs",
    "you must obey a mandatory sign [at all times|only at night|only when police are present|only on highways]",
    "ignoring a mandatory sign is an [offence|accepted habit|option|advice]",
    ("an Overtaking Prohibited sign means you must stay behind moving vehicles", "an Overtaking Prohibited sign means you may overtake on the left"),
    ("a speed limit is the highest speed for good conditions", "a speed limit is the speed you must always drive at"),
]


# ================================================================ cautionary signs
CAUT_QA = [
    ("What shape are cautionary (warning) signs in India?", "A red-bordered triangle pointing up", ["A red ring", "A blue disc", "A blue rectangle"],
     "Cautionary signs warn of a hazard ahead. They are triangles with a red border and a black symbol on white."),
    ("What should you do when you see a cautionary sign?", "Slow down and be ready for the hazard shown",
     ["Speed up to pass the hazard quickly", "Stop and wait for a police officer", "Sound the horn continuously"],
     "Cautionary signs give you time to prepare: reduce speed and watch for the hazard."),
    ("What does the Hair Pin Bend sign warn you about?", "The road turns back very sharply", ["The road widens ahead", "A steep climb is ahead", "There is a toll plaza ahead"],
     "On a hairpin bend, slow down a lot, keep to the left and sound the horn if you cannot see around it."),
    ("What does the Steep Descent sign warn you about?", "A steep downhill slope is ahead", ["A steep uphill climb is ahead", "Loose stones are on the road", "The road ends ahead"],
     "Going downhill, use a lower gear so the engine helps to hold the vehicle back, instead of riding the brakes."),
    ("Why should you use a lower gear on a steep descent?", "So the engine helps to slow the vehicle and the brakes do not overheat",
     ["So you can go faster than the traffic", "So you save fuel by switching off the engine", "So the horn works better"],
     "Constant braking on a long descent can overheat the brakes and make them fail."),
    ("What does the Unguarded Railway Crossing sign show?", "A railway engine, warning of a crossing with no gates",
     ["A gate, warning of a crossing with gates", "A bus, warning of a bus stop", "A train on a bridge above the road"],
     "An unguarded crossing has no gates or barriers. Stop, look and listen in both directions before crossing."),
    ("What does the Guarded Railway Crossing sign show?", "A gate, warning of a crossing with gates or barriers",
     ["A railway engine, warning of a crossing with no gates", "A bridge, warning of a narrow bridge", "A fence, warning of a closed road"],
     "At a guarded crossing, stop when the gates are closed or closing, and wait until they are fully open."),
    ("What does the Falling Rocks sign warn you about?", "Rocks may fall onto the road from the hillside",
     ["Stones are thrown up by vehicles ahead", "A quarry is selling stones nearby", "The road is made of loose gravel"],
     "Drive carefully, watch the road ahead for fallen rocks and do not stop under the slope."),
    ("What does the Loose Gravel sign warn you about?", "Loose stones on the road that can reduce grip and be thrown up",
     ["Rocks may fall from the hillside", "The road is wet and slippery", "Road work is going on ahead"],
     "On loose gravel, slow down, avoid sharp braking and keep well back from the vehicle in front."),
    ("What does the Slippery Road sign warn you about?", "The road surface may be slippery", ["The road is closed to cars", "A steep climb is ahead", "Loose stones may fall"],
     "On a slippery road, slow down and avoid sudden braking, accelerating or steering."),
    ("What does the Men at Work sign warn you about?", "Road work is going on ahead", ["A factory is nearby", "A school is nearby", "A market is nearby"],
     "Slow down, give workers room and follow any flagman or diversion."),
    ("What does the School Ahead sign tell you?", "Children may be crossing near a school ahead", ["A school bus stop is ahead", "Only school buses may use the road", "Horns must be sounded"],
     "Slow down and watch for children, who may run into the road without looking."),
    ("What does the Cattle sign warn you about?", "Cattle may be on or crossing the road", ["A dairy is nearby", "Cattle are not allowed on the road", "A cattle market is ahead"],
     "Slow down and be ready to stop. Animals can move suddenly."),
    ("What does the Dangerous Dip sign warn you about?", "A dip in the road that may hide vehicles or water", ["A hump or speed breaker ahead", "A steep climb ahead", "A narrow bridge ahead"],
     "Slow down; you may not see what is in the dip, and it may be flooded."),
    ("What does the Hump or Rough Road sign warn you about?", "A speed breaker or uneven surface ahead", ["A dip in the road ahead", "A narrow bridge ahead", "A railway crossing ahead"],
     "Slow down before the hump to keep control and avoid damage."),
    ("What does the Narrow Bridge sign warn you about?", "The bridge ahead is narrower than the road", ["The road widens after the bridge", "The bridge is closed", "Only two-wheelers may cross"],
     "Slow down and cross only when you are sure no vehicle is coming from the other side."),
    ("What does the Gap in Median sign warn you about?", "Vehicles may cross or turn through a gap in the divider", ["The divider ends and the road becomes one way", "A footbridge is ahead", "The road is closed for repairs"],
     "Slow down near a median gap and watch for vehicles turning or crossing."),
    ("What does the Barrier Ahead sign warn you about?", "A barrier across the road, such as a check post or toll", ["A railway gate that never closes", "A wall at the end of the road", "A fence along the footpath"],
     "Slow down and be ready to stop at the barrier."),
    ("What does the Roundabout sign show?", "Arrows going round in a circle, clockwise", ["Arrows going round anticlockwise", "A cross with four arrows", "A U-turn arrow"],
     "India drives on the left, so traffic goes clockwise round a roundabout. Give way to traffic already on it."),
    ("What does the Y-Intersection sign warn you about?", "The road ahead divides into two branches", ["A side road joins from the left", "The road ends ahead", "Two lanes merge into one"],
     "Slow down and choose your branch in good time."),
    ("What does the Staggered Intersection sign warn you about?", "Side roads join first from one side and then from the other", ["Two roads cross at one point", "The road ends at a T-junction", "A roundabout is ahead"],
     "Watch for vehicles from both side roads, which are a short distance apart."),
    ("What does the Traffic Signal Ahead sign tell you?", "There are traffic lights ahead", ["A traffic police check post is ahead", "The lights ahead are not working", "Vehicles must stop here"],
     "Be ready to stop when you reach the lights."),
    ("What does the Pedestrian Crossing sign warn you about?", "A pedestrian crossing (zebra crossing) is ahead", ["A footbridge is ahead", "Pedestrians are not allowed on the road", "A bus stop is ahead"],
     "Slow down and be ready to stop for people on the crossing."),
    ("What does the Road Widens Ahead sign tell you?", "The road ahead becomes wider", ["The road ahead becomes narrower", "The road is closed ahead", "A bridge is ahead"],
     "Keep to your lane; vehicles may move across when the road widens."),
]
CAUT_TF = [
    "cautionary signs are [triangles with a red border|circles with a red border|blue rectangles|blue discs]",
    "a cautionary sign tells you about a [hazard ahead|rule you must obey|facility nearby|place name]",
    "when you see a cautionary sign you should [slow down and be ready|speed up|stop at once|sound the horn continuously]",
    "an unguarded railway crossing has no [gates or barriers|railway line|trains|signs]",
    "the Unguarded Railway Crossing sign shows [a railway engine|a gate|a bridge|a fence]",
    "the Guarded Railway Crossing sign shows [a gate|a railway engine|a bus|a bridge]",
    "on a steep descent you should use a [lower gear|higher gear|neutral gear|reverse gear]",
    "going downhill in neutral is [dangerous|safe|recommended|required]",
    "on a hairpin bend you should [slow down and keep left|keep to the centre|overtake quickly|switch off the engine]",
    "the Falling Rocks sign warns of rocks falling from [the hillside|vehicles|bridges|trees]",
    "the Loose Gravel sign warns of stones that can be [thrown up by tyres|falling from hills|sold nearby|painted on the road]",
    "the Men at Work sign warns of [road work|a factory|a market|a school]",
    "near a School Ahead sign you should watch for [children|cattle|trains|rocks]",
    "a Dangerous Dip sign warns that the dip may hide [vehicles or water|a railway line|a toll booth|a petrol pump]",
    "a Hump sign warns of a [speed breaker or rough road|steep climb|narrow bridge|sharp bend]",
    "traffic goes round a roundabout in India in a [clockwise|anticlockwise|zigzag|straight] direction",
    "at a roundabout you give way to traffic already on the roundabout, coming from your [right|left|rear|front]",
    "the Gap in Median sign warns that vehicles may [cross or turn through the divider|park on the divider|stop for tea|overtake on the left]",
    "the Narrow Bridge sign means the bridge is narrower than the [road|river|footpath|vehicle]",
    "the Cattle sign warns that animals may be [on or crossing the road|for sale nearby|kept away by a fence|prohibited]",
    ("a Steep Ascent sign warns of an uphill climb ahead", "a Steep Ascent sign warns of a downhill slope ahead"),
    ("a Y-Intersection sign shows the road dividing into two branches", "a Y-Intersection sign shows two roads crossing at right angles"),
]


# ================================================================ informatory signs, plates and milestones
INFO_QA = [
    ("What colour are most informatory signs in India?", "Blue", ["Red", "Yellow", "Orange"],
     "Informatory signs about facilities, like a hospital, petrol pump or parking, have a blue background."),
    ("What colour are direction signs on national highways and expressways?", "Green", ["Blue", "Red", "Brown"],
     "Direction signs on national highways and expressways are green; on other roads they are usually blue."),
    ("What does a blue sign with a white H show?", "A hospital is nearby", ["A hotel is nearby", "A helipad is nearby", "A highway starts here"],
     "Hospital signs help you find medical help. Avoid using your horn near a hospital."),
    ("What does a blue sign with a white P show?", "A place where you may park", ["A place where parking is prohibited", "A police station", "A petrol pump"],
     "The P sign marks a parking place. No Parking is a blue disc with a red ring and slash."),
    ("What does the Petrol Pump sign show?", "A fuel station is nearby", ["Fuel is not available on this road", "A gas cylinder shop is nearby", "A vehicle repair shop is nearby"],
     "Use it to plan stops for fuel on long journeys."),
    ("What does the Eating Place sign show?", "A restaurant or dhaba is nearby", ["Eating while driving is prohibited", "A vegetable market is nearby", "A kitchen shop is nearby"],
     "A fork and knife on blue means a place to have a meal."),
    ("What does the Light Refreshment sign show?", "Tea, coffee or snacks are available nearby", ["A cold storage is nearby", "A tea estate is nearby", "Drinking water is not available"],
     "A cup on a blue sign shows a place for a short break."),
    ("What does the Resting Place sign show?", "A place where you can stop and rest", ["A hospital ward", "A furniture shop", "A place where sleeping in the vehicle is prohibited"],
     "Use resting places to take breaks when you feel tired on long drives."),
    ("What does the First Aid Post sign show?", "A place where first aid is available", ["A blood bank", "A Red Cross office that is closed", "A pharmacy only"],
     "A red cross on white inside a blue rectangle shows a first aid post."),
    ("What does the No Through Road sign show?", "The road is closed at the far end", ["The road is one way", "Only buses may go through", "The road is closed for repairs today"],
     "Do not drive in unless you plan to turn back, or your destination is on that road."),
    ("What does a white number plate with black letters show?", "A private (non-transport) vehicle", ["A taxi or other commercial vehicle", "A vehicle of a foreign embassy", "A self-drive rental vehicle"],
     "White plates with black letters are for private vehicles used by their owners."),
    ("What does a yellow number plate with black letters show?", "A commercial (transport) vehicle, such as a taxi or truck", ["A private car", "An electric private car", "A vehicle of a foreign embassy"],
     "Yellow plates are for vehicles that carry passengers or goods for hire."),
    ("What does a green number plate with white letters show?", "A private electric vehicle", ["A commercial diesel truck", "An army vehicle", "A vehicle used by a forest officer"],
     "Green plates are for battery-electric vehicles: white letters for private use, yellow letters for commercial use."),
    ("What does a black number plate with yellow letters show?", "A self-drive rental vehicle", ["A government vehicle", "A private electric car", "A school bus"],
     "Black plates with yellow letters are used for vehicles rented out to be driven by the customer."),
    ("What does a blue number plate with white letters show?", "A vehicle of a foreign embassy or consulate", ["A police vehicle", "A private car from another state", "An ambulance"],
     "Blue plates with white letters are for vehicles used by foreign diplomats."),
    ("A milestone has a yellow top. What kind of road are you on?", "A National Highway", ["A State Highway", "A village road", "An expressway under construction"],
     "Yellow-topped milestones mark National Highways."),
    ("A milestone has a green top. What kind of road are you on?", "A State Highway", ["A National Highway", "A village road", "A city ring road"],
     "Green-topped milestones mark State Highways."),
    ("A milestone has an orange top. What kind of road are you on?", "A village road", ["A National Highway", "A State Highway", "An expressway"],
     "Orange-topped milestones are used on village roads, such as those built under the rural roads programme."),
    ("What does a milestone show besides the type of road?", "The name of a place and the distance to it in km", ["The speed limit and the toll charge", "The height of the road above sea level", "The number of lanes ahead"],
     "Milestones show distances to towns, so you can follow your progress."),
    ("Where should you not park near a bus stop sign?", "In the bus bay or where buses stop", ["Anywhere on the same road", "Only on the far side of the road", "Only on Sundays"],
     "Parking at a bus stop blocks buses and puts passengers in danger."),
]
INFO_TF = [
    "most informatory signs in India have a [blue|red|yellow|black] background",
    "direction signs on national highways have a [green|blue|brown|red] background",
    "the Hospital sign shows a white [H|P|cross|bed] on blue",
    "the Parking sign shows a white [P|H|cup|bed] on blue",
    "the First Aid Post sign shows a red [cross|H|circle|bar] on white",
    "a white number plate with black letters is for a [private|commercial|diplomatic|rental] vehicle",
    "a yellow number plate with black letters is for a [commercial|private|diplomatic|rental] vehicle",
    "a green number plate is for a [battery-electric|diesel|army|police] vehicle",
    "a black number plate with yellow letters is for a [self-drive rental|private|diplomatic|government] vehicle",
    "a blue number plate with white letters is for a vehicle of a [foreign embassy or consulate|police station|state transport bus|hospital]",
    "a milestone with a yellow top is on a [National Highway|State Highway|village road|city street]",
    "a milestone with a green top is on a [State Highway|National Highway|village road|private road]",
    "a milestone with an orange top is on a [village road|National Highway|State Highway|expressway]",
    "milestones show distances in [kilometres|metres|minutes|hours]",
    "the Eating Place sign shows a [fork and knife|cup|bed|petrol pump]",
    "the Light Refreshment sign shows a [cup|fork and knife|bed|bus]",
    "the No Through Road sign means the road is closed at the [far end|near end|weekends|night]",
    ("informatory signs give information and directions", "informatory signs give orders that you must obey"),
    ("a green plate with yellow letters is a commercial electric vehicle", "a green plate with yellow letters is a private petrol car"),
]


def info_mix(R, lv):
    k = R.choice(INFO)
    others = [x for x in ALL if S.SIGNS[x]["group"] != "info"]
    order = [k] + R.sample(others, 3)
    R.shuffle(order)
    letter = "ABCD"[order.index(k)]
    it = item("Which of these signs gives information, not an order or a warning?%s" % S.board(order), letter, [x for x in "ABCD" if x != letter],
              "Sign %s (%s) is an informatory sign. Circles give orders and triangles warn of hazards." % (letter, S.SIGNS[k]["name"]))
    it["key"] = ",".join(order)
    return it


# ================================================================ lights, markings and hand signals
MARK_QA = [
    ("What does a steady amber light mean?", "Stop before the stop line unless you are too close to stop safely",
     ["Speed up to cross before the light turns red", "Go ahead, because amber means the same as green", "Stop in the middle of the junction"],
     "Amber warns that the light is about to turn red."),
    ("What does a flashing amber light mean?", "Slow down and go ahead with caution", ["Stop and wait for green", "Go ahead at full speed", "The lights are about to turn green"],
     "A flashing amber light is used at quieter times. Give way as at a junction without signals."),
    ("What does a flashing red light mean?", "Stop completely, then go when it is safe, as at a STOP sign", ["Slow down and go ahead without stopping", "Wait until the light turns green", "Turn left only"],
     "Treat a flashing red light like a STOP sign."),
    ("May you turn left on a red light in India?", "Only where a FREE LEFT sign or a green left arrow allows it",
     ["Yes, at every junction, after slowing down", "Yes, if you sound the horn first", "Never, even with a green left arrow"],
     "Without a FREE LEFT sign or a green arrow, a red light means stop for all directions."),
    ("Where must you stop at a red light?", "Behind the stop line", ["On the zebra crossing", "In the middle of the junction", "Anywhere near the light"],
     "Stopping on the zebra crossing blocks pedestrians. Stop behind the stop line."),
    ("What is the white striped crossing for pedestrians called?", "A zebra crossing", ["A tiger crossing", "A stop line", "A give way line"],
     "At a zebra crossing, pedestrians have priority. Slow down and stop for people on it."),
    ("What must you do when pedestrians are waiting to cross at a zebra crossing?", "Stop and let them cross", ["Sound the horn and drive on", "Speed up to pass before they step out", "Flash your lights and go"],
     "Give way to pedestrians at a zebra crossing."),
    ("May you overtake near a zebra crossing?", "No, overtaking near a pedestrian crossing is prohibited", ["Yes, if no pedestrian is on it", "Yes, on the left side", "Yes, if you sound the horn"],
     "A vehicle stopped at the crossing may hide a pedestrian."),
    ("What does a continuous yellow line in the centre of the road mean?", "You must not cross it to overtake", ["You may overtake when it is safe", "The road is one way", "You may park on the line"],
     "A continuous yellow centre line means no overtaking and no crossing."),
    ("What does a broken white line in the centre of the road mean?", "You may cross it to overtake when it is safe", ["You must never cross it", "The road ends ahead", "Only buses may cross it"],
     "A broken centre line allows overtaking when the road ahead is clear."),
    ("What are lane lines painted as broken white lines for?", "To divide the road into lanes that you may change between with care", ["To show where you may park", "To show a pedestrian crossing", "To show a toll lane"],
     "Change lanes only after checking mirrors and giving an indicator signal."),
    ("What does an arrow painted in your lane show?", "The direction you must take from that lane", ["The direction of the next town", "The way to the nearest petrol pump", "The direction of the wind"],
     "Get into the lane with the right arrow well before the junction."),
    ("What do diagonal stripes painted on the road (hatched area) mean?", "Do not drive or park on that area", ["Parking is allowed there", "Overtaking is allowed there", "Pedestrians must cross there"],
     "Hatched markings separate traffic or guard an island. Keep off them."),
    ("What is the hand signal for slowing down?", "Right arm out, palm down, moved up and down", ["Right arm raised straight up", "Right arm out level, palm forward", "Right arm rotated anticlockwise"],
     "These are the driver's hand signals in the Motor Vehicles (Driving) Regulations."),
    ("What is the hand signal for stopping?", "Right forearm raised vertically outside the vehicle", ["Right arm out, palm down, moved up and down", "Right arm rotated anticlockwise", "Right arm swung backward and forward"],
     "Raise your right forearm upright to show you are about to stop."),
    ("What is the hand signal for turning right?", "Right arm stretched out level, palm facing forward", ["Right arm rotated anticlockwise", "Right forearm raised vertically", "Right arm moved up and down"],
     "Hold your right arm out straight to show you will turn or move right."),
    ("What is the hand signal for turning left?", "Right arm stretched out and rotated anticlockwise", ["Right arm stretched out level and kept still", "Left arm raised out of the window", "Right arm moved up and down"],
     "In a right-hand-drive vehicle you signal a left turn with your right arm, rotating it anticlockwise."),
    ("What is the hand signal that lets the vehicle behind overtake you?", "Right arm below shoulder level, swung backward and forward", ["Right forearm raised vertically", "Right arm rotated anticlockwise", "Right arm out level, palm forward"],
     "The semi-circular backward and forward movement tells the driver behind it is safe to overtake."),
    ("When should you use hand signals?", "When your indicators are not working, or to add to them in heavy traffic", ["Only at night", "Instead of the brakes", "Only on national highways"],
     "Hand signals must be clear and given in good time."),
]
MARK_TF = [
    "a steady amber light means the light is about to turn [red|green|off|flashing]",
    "a flashing red light should be treated like a [STOP sign|green light|speed limit|horn sign]",
    "a flashing amber light means go ahead with [caution|full speed|your hazard lights on|no indicator]",
    "you may turn left on a red light only where a [FREE LEFT sign|horn sign|bus stop|hospital sign] or green arrow allows it",
    "at a red light you must stop behind the [stop line|zebra crossing|next vehicle's bonnet|junction centre]",
    "at a zebra crossing, priority belongs to [pedestrians|cars|buses|two-wheelers]",
    "a continuous yellow centre line means [no overtaking|overtaking allowed|parking allowed|bus lane]",
    "a broken white centre line may be crossed to [overtake when it is safe|park|make a U-turn anywhere|stop]",
    "hatched (diagonal striped) areas on the road must [not be driven on|be used for parking|be used for overtaking|be used by pedestrians]",
    "the hand signal for stopping is the right forearm raised [vertically|horizontally|behind the head|down by the door]",
    "the hand signal for turning left is the right arm rotated [anticlockwise|clockwise|up and down|backward]",
    "the hand signal for slowing down is the right arm moved [up and down|in a circle|backward and forward|upward only]",
    "the hand signal for turning right is the right arm held out [level|upright|downward|behind]",
    "the hand signal allowing overtaking is the right arm swung [backward and forward|up and down|in circles|over the roof]",
    "directions given by a traffic police officer must be obeyed [even if the lights show something else|only at night|only if you agree|only on highways]",
    "you should get into the correct lane for a turn [well before the junction|in the junction|after the turn|at the last moment]",
    ("a green arrow lets you go only in the direction of the arrow", "a green arrow lets you go in any direction"),
    ("you must not stop on a zebra crossing in traffic", "you may stop on a zebra crossing when traffic is slow"),
]


def hand(R, lv):
    sig = [("slow down", "right arm out, palm down, moved up and down"), ("stop", "right forearm raised vertically outside the vehicle"),
           ("turn right or move to the right", "right arm stretched out level, palm facing forward"),
           ("turn left or move to the left", "right arm stretched out and rotated anticlockwise"),
           ("let the vehicle behind overtake", "right arm below shoulder level, swung backward and forward")]
    act, how = R.choice(sig)
    if R.random() < 0.5:
        w = [cap(x[1]) for x in sig if x[0] != act]
        R.shuffle(w)
        return item("You want to %s, but your indicators are not working. What hand signal should you give?" % act, cap(how), w[:3],
                    "To %s: %s." % (act, how))
    w = [cap(x[0]) for x in sig if x[0] != act]
    R.shuffle(w)
    return item("The driver in front of you holds the %s. What does the driver mean to do?" % how, cap(act), w[:3],
                "That hand signal means the driver will %s." % act)


ZEBRA = [("A woman is walking across the zebra crossing in front of you.", "stop"), ("Two children are waiting at the edge of the zebra crossing.", "stop"),
         ("No one is on or near the zebra crossing.", "go"), ("A car in the next lane has stopped before the zebra crossing.", "behind"),
         ("Traffic is jammed and you would have to stop on the zebra crossing.", "wait"),
         ("An old man has just stepped onto the zebra crossing.", "stop")]
ZA = {"stop": "Stop and let the pedestrians cross", "go": "Go on carefully, watching for anyone stepping out",
      "behind": "Slow down and stop too; do not overtake it", "wait": "Wait behind the crossing until there is room"}


def zebra(R, lv):
    s, k = R.choice(ZEBRA)
    a = ZA[k]
    w = near(R, [v for x, v in ZA.items() if x != k] + ["Sound the horn and drive on", "Flash your lights so they wait"], a)
    return item("You are coming to a zebra crossing. %s What should you do?" % s, a, w,
                "Pedestrians on or waiting at a zebra crossing have priority. Do not overtake near the crossing, and do not stop on it.")



# ---------- cautionary: where and when ----------
WHERE = {"right-curve": "a winding road", "left-curve": "a winding road", "hairpin": "a ghat (mountain) road", "reverse-bend": "a winding road",
         "steep-ascent": "a ghat (mountain) road", "steep-descent": "a ghat (mountain) road", "narrow-road": "a road that gets narrower",
         "narrow-bridge": "a road leading to a small bridge", "slippery": "a road that gets slippery when wet", "loose-gravel": "a newly repaired road",
         "cycle-crossing": "a place where a cycle track crosses the road", "pedestrian-crossing": "a busy town road with a zebra crossing",
         "school-ahead": "a road near a school", "men-at-work": "a road under repair", "cattle": "a rural road near villages and fields",
         "falling-rocks": "a road cut along a hillside", "dangerous-dip": "a road that dips into a stream bed", "hump": "a road with a speed breaker",
         "barrier-ahead": "a road with a toll plaza or check post", "guarded-crossing": "a road crossing a railway line with gates",
         "unguarded-crossing": "a road crossing a railway line without gates", "roundabout": "a junction with a circular island",
         "signal-ahead": "a road coming to traffic lights", "gap-in-median": "a divided highway with an opening in the divider"}


def where_seen(R, lv):
    k = R.choice(list(WHERE))
    a = WHERE[k]
    w = near(R, sorted({v for x, v in WHERE.items() if v != a}), a)
    if R.random() < 0.5:
        return item(S.one(k) + "Where are you most likely to see this sign?", "On " + a, ["On " + x for x in w],
                    "The “%s” sign warns that %s. You will usually see it on %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"], a))
    cands = [x for x in WHERE if WHERE[x] != a and S.SIGNS[x]["group"] == "caut"]
    order = [k] + R.sample(cands, 3)
    R.shuffle(order)
    letter = "ABCD"[order.index(k)]
    it = item("You are driving on %s. Which sign are you most likely to see?%s" % (a, S.board(order)), letter, [x for x in "ABCD" if x != letter],
              "Sign %s is the “%s” sign: %s." % (letter, S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))
    it["key"] = ",".join(order)
    return it


RAIL = [("guarded-crossing", "The gates are closed and the bell is ringing.", "wait"),
        ("guarded-crossing", "The gates are starting to come down.", "wait"),
        ("guarded-crossing", "The gates are fully open and no train is in sight.", "cross"),
        ("guarded-crossing", "A train has just passed, but the gates are still closed.", "wait"),
        ("unguarded-crossing", "No train can be seen or heard.", "check"),
        ("unguarded-crossing", "You can hear a train horn but cannot see the train.", "wait"),
        ("unguarded-crossing", "A train is coming from the left, far away.", "wait"),
        ("unguarded-crossing", "Bushes near the track block your view.", "check")]
RA = {"wait": "Stop and wait until it is completely safe to cross", "cross": "Cross carefully in low gear without stopping on the tracks",
      "check": "Stop, look and listen both ways, and cross only when no train is coming"}


def rail(R, lv):
    k, sit, ans = R.choice(RAIL)
    veh = R.choice(["car", "motorcycle", "tractor", "school van", "jeep", "scooter"])
    a = RA[ans]
    w = near(R, [v for x, v in RA.items() if x != ans] + ["Speed up to cross before the train comes", "Drive around the gates if the train is far away",
                                                        "Sound the horn and cross at once", "Change gear while crossing the tracks"], a)
    return item(S.one(k) + "You are driving a %s and see this sign. At the crossing: %s What should you do?" % (veh, sit), a, w,
                "Trains cannot stop quickly. Never cross when gates are closed or closing, and at an unguarded crossing stop, look and listen before crossing. "
                "Do not change gear or stop on the tracks.")


# ---------- lights: amber decisions, police, pedestrians ----------
STOPD = {30: 14, 40: 22, 50: 31, 60: 41, 70: 53}


def amber(R, lv):
    v = R.choice(list(STOPD))
    d = R.choice([5, 8, 10, 15, 20, 25, 30, 40, 50, 60, 70])
    need = STOPD[v]
    ok = d >= need
    a = "Stop before the stop line" if ok else "Go through carefully, as you cannot stop safely"
    w = [x for x in ["Stop before the stop line", "Go through carefully, as you cannot stop safely", "Speed up to beat the red light",
                     "Brake hard even if you stop in the junction"] if x != a]
    return item("You are riding at %d km/h and the light turns amber when you are %d metres from the stop line. You need about %d metres to stop. What should you do?" % (v, d, need),
                a, w, "Amber means stop, unless you are so close that you cannot stop safely. %d metres %s the %d metres you need." % (d, "is enough for" if ok else "is less than", need))


POLICE = [("raises a hand to stop you", "stop"), ("waves you on to go ahead", "go")]
LSTATE = ["a steady green light", "a steady red light", "a steady amber light", "a flashing amber light", "traffic lights that are not working"]


def police(R, lv):
    g, k = R.choice(POLICE)
    L = R.choice(LSTATE)
    m = R.choice(["go straight", "turn right", "turn left"])
    a = "Stop and wait, as the officer directs" if k == "stop" else "Go ahead carefully, as the officer directs"
    w = [x for x in ["Stop and wait, as the officer directs", "Go ahead carefully, as the officer directs", "Follow the lights, not the officer",
                     "Sound the horn and ask the officer what to do"] if x != a]
    return item("You want to %s at a junction with %s. A traffic police officer %s. What should you do?" % (m, L, g), a, w,
                "Directions from a traffic police officer come before traffic lights and signs.")


PEDL = [("a steady green walking figure", True), ("a flashing green walking figure", True), ("a steady red standing figure", False)]
WHO = ["An old woman", "A man pushing a cart", "A schoolgirl", "A mother with a child", "A blind man with a white cane", "A delivery boy"]


def ped(R, lv):
    sgn, walk = R.choice(PEDL)
    who = R.choice(WHO)
    pos = R.choice([("is halfway across the road you want to turn into", True), ("is waiting on the footpath", False), ("has just stepped onto the road", True)])
    m = R.choice(["turn left", "turn right"])
    if pos[1] or sgn.startswith("a steady green"):
        a = "Give way to the pedestrian, then turn"
    else:
        a = "Turn carefully, watching the pedestrian"
    w = near(R, [x for x in ["Give way to the pedestrian, then turn", "Turn carefully, watching the pedestrian", "Sound the horn so the pedestrian waits",
                             "Turn quickly before the pedestrian moves", "Wave the pedestrian back to the footpath"] if x != a], a)
    return item("Your light is green and you want to %s. The pedestrian signal shows %s. %s %s. What should you do?" % (m, sgn, who, pos[0]), a, w,
                "Anyone already on the road has priority over turning vehicles. Never use the horn to hurry pedestrians.")


AHEAD = [("is giving the hand signal for slowing down", "Slow down and keep a safe distance"),
         ("raises the right forearm vertically", "Be ready to stop behind it"),
         ("holds the right arm out level", "Do not overtake on the right; let it turn right"),
         ("rotates the right arm anticlockwise", "Let it move or turn to the left"),
         ("swings the right arm backward and forward", "Overtake only if the road ahead is clear")]


def hand2(R, lv):
    s_, a = R.choice(AHEAD)
    veh = R.choice(["truck", "bus", "tractor", "car", "tempo", "auto-rickshaw"])
    w = near(R, [x[1] for x in AHEAD if x[1] != a] + ["Sound the horn and overtake at once", "Flash your headlights and keep close"], a)
    return item("The driver of the %s in front of you %s. What should you do?" % (veh, s_), a, w,
                "Read hand signals early and react calmly. A signal to overtake is only an invitation: check that the road ahead is clear yourself.")


ZW = ["near a school", "near a hospital", "at a busy junction", "on a market road", "near a bus stand", "on a quiet road"]


def zebra2(R, lv):
    it = zebra(R, lv)
    w = R.choice(ZW)
    it["q"] = it["q"].replace("You are coming to a zebra crossing.", "You are coming to a zebra crossing %s." % w)
    return it


def centre2(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    veh = R.choice(["a slow tractor", "a bullock cart", "a loaded truck", "a bus", "a cyclist", "a slow auto-rickshaw", "a car towing another car", "a road roller"])
    a = "Yes, if the road ahead is clear and it is safe" if ok else "No, stay behind until overtaking is allowed"
    w = [x for x in ["Yes, if the road ahead is clear and it is safe", "No, stay behind until overtaking is allowed",
                     "Yes, if you sound the horn first", "Yes, by passing on the left side"] if x != a]
    return item(S.centre_svg(k) + "You are behind %s. The middle of the road has %s. May you overtake?" % (veh, S.CENTRE[k][0]), a, w,
                "A continuous yellow line on your side means no overtaking. A broken white line on your side allows it when it is safe. "
                "Always overtake on the right.")

UNITS = [
    U("mandatory-signs", 1, "Mandatory Signs: Stop, Give Way, Prohibitory and Compulsory Signs", "Mandatory Signs",
      "Learner's licence (LL) test practice on mandatory road signs in India: STOP, GIVE WAY, No Entry, turn and U-turn prohibited, horn prohibited, speed limits and compulsory blue signs, with answers.",
      "Red ring: prohibited. Blue disc: compulsory", "STOP and GIVE WAY, No Entry, turns prohibited, no overtaking, horn prohibited, No Parking, speed, width and height limits, compulsory signs.",
      "Mandatory (regulatory) signs: orders you must obey",
      ["Mandatory signs are <b>circles</b>, except <b>STOP</b> (an octagon) and <b>GIVE WAY</b> (a triangle pointing down).",
       "A <b>red ring</b> forbids what is shown; with a <b>red slash</b> it forbids that action. A <b>blue disc</b> tells you what you <b>must</b> do.",
       "<b>No Parking</b> (one red slash on blue): do not park. <b>No Stopping or Standing</b> (a red cross on blue): do not stop at all."],
      [("You see a red ring with a horn crossed out near a hospital. What should you do?",
        ["A red ring with a slash prohibits the action shown", "The action shown is sounding the horn"], "Do not use the horn")],
      ["Rolling through a STOP sign without stopping.", "Mixing up the blue compulsory signs with the red prohibitory signs.", "Stopping under a No Stopping or Standing sign to drop someone off."],
      [("How many questions are on the learner's licence test?", "In most states the online LL test has 15 or 20 multiple-choice questions on road signs and rules, and you need about 60 percent to pass. Check your state transport department for the exact format."),
       ("Do I have to learn every road sign?", "Yes. The LL test shows pictures of signs, and you must know the mandatory, cautionary and informatory signs in the Motor Vehicles Act.")],
      dict(qa=MAND_QA, tf=MAND_TF, topic="mandatory signs"),
      [(18, Q.meaning(MAND)), (12, Q.action(MAND)), (10, Q.name(MAND)), (5, Q.group_of(ALL)), (14, Q.pick(MAND, ALL, 6)),
       (5, Q.odd_kind(MAND, ALL)), (10, Q.pair(MAND)), (14, Q.speed), (8, Q.shape)]),
    U("cautionary-signs", 2, "Cautionary Signs: Curves, Crossings, Hills and Other Hazards", "Cautionary Signs",
      "Learner's licence (LL) test practice on cautionary road signs in India: curves and hairpin bends, steep ascent and descent, railway crossings, school, cattle, falling rocks and junctions, with answers.",
      "Red triangles warn of a hazard ahead", "Curves and hairpin bends, steep hills, narrow roads and bridges, guarded and unguarded railway crossings, schools, cattle, rocks, dips and junctions.",
      "Cautionary (warning) signs: hazards ahead",
      ["Cautionary signs are <b>triangles with a red border</b> pointing up. When you see one, <b>slow down</b> and be ready for the hazard.",
       "An <b>engine</b> warns of an <b>unguarded</b> railway crossing (no gates); a <b>gate</b> warns of a <b>guarded</b> one.",
       "On a <b>steep descent</b>, use a <b>lower gear</b>. On a <b>hairpin bend</b>, slow down, keep left and sound the horn if you cannot see around it."],
      [("You see a red triangle with a railway engine. What kind of crossing is ahead and what will you do?",
        ["An engine means no gates or barriers", "Stop, look and listen both ways"], "An unguarded crossing: stop and check for trains before crossing")],
      ["Confusing the guarded (gate) and unguarded (engine) railway crossing signs.", "Coasting downhill in neutral instead of using a low gear.", "Ignoring cautionary signs because they are not orders."],
      [("Are cautionary signs the law?", "They warn you of a hazard rather than giving an order, but if you ignore the warning and drive carelessly you can still be punished."),
       ("Why are railway crossings so dangerous?", "A train cannot stop quickly or swerve. At an unguarded crossing you must make sure no train is coming before you cross.")],
      dict(qa=CAUT_QA, tf=CAUT_TF, topic="cautionary signs"),
      [(18, Q.meaning(CAUT)), (12, Q.action(CAUT)), (10, Q.name(CAUT)), (5, Q.group_of(ALL)), (14, Q.pick(CAUT, ALL, 6)),
       (5, Q.odd_kind(CAUT, ALL)), (10, Q.pair(CAUT)), (8, Q.shape), (16, where_seen), (14, rail)]),
    U("informatory-signs-plates-and-milestones", 3, "Informatory Signs, Number Plates and Milestones", "Informatory Signs and Plates",
      "Learner's licence (LL) test practice on informatory signs in India, direction signs, number plate colours (white, yellow, green, black, blue) and milestone colours, with answers.",
      "Blue rectangles give information", "Hospital, first aid, petrol pump, eating place, parking and bus stop signs, green and blue direction signs, number plate colours and milestones.",
      "Informatory signs, direction signs, number plates and milestones",
      ["Informatory signs are <b>blue rectangles</b>: hospital, first aid, petrol pump, eating place, parking. Highway direction signs are <b>green</b>.",
       "Number plates: <b>white</b> private, <b>yellow</b> commercial, <b>green</b> electric, <b>black</b> self-drive rental, <b>blue</b> foreign embassy.",
       "Milestones: <b>yellow</b> top National Highway, <b>green</b> State Highway, <b>orange</b> village road."],
      [("A taxi has a yellow plate. Your friend's electric car has a green plate with white letters. What does each show?",
        ["Yellow plate: vehicle used for hire", "Green plate: electric; white letters: private use"], "The taxi is a commercial vehicle; the car is a private electric vehicle")],
      ["Mixing up the green highway direction signs and the blue facility signs.", "Thinking a green plate means a government vehicle.", "Parking in a bus bay because the bus stop sign is only informatory."],
      [("Why do electric vehicles have green number plates?", "Green plates make battery-electric vehicles easy to recognise, and some places give them benefits such as parking or permit exemptions."),
       ("What is a BH-series number plate?", "The Bharat (BH) series is an optional registration for people who move between states for work, so they do not need to re-register their vehicle when they move.")],
      dict(qa=INFO_QA, tf=INFO_TF, topic="informatory signs, number plates and milestones"),
      [(14, Q.meaning(INFO)), (9, Q.action(INFO)), (8, Q.name(INFO)), (4, Q.group_of(ALL)), (10, Q.pick(INFO, ALL, 8)),
       (6, Q.pair(INFO, 8)), (6, Q.shape), (22, Q.distance), (10, Q.need), (24, Q.plate), (20, Q.stone), (6, info_mix)]),
    U("traffic-lights-markings-and-hand-signals", 4, "Traffic Lights, Road Markings and Hand Signals", "Lights, Markings and Hand Signals",
      "Learner's licence (LL) test practice on traffic lights, FREE LEFT, zebra crossings, centre lines and lane markings, and the driver's hand signals in India, with answers.",
      "Red means stop, unless FREE LEFT is signed", "Red, amber and green lights, flashing lights, FREE LEFT, stop lines and zebra crossings, centre and lane lines, lane arrows, and hand signals.",
      "Traffic lights, road markings and hand signals",
      ["<b>Red</b>: stop behind the stop line. <b>Amber</b>: stop unless you are too close. <b>Flashing red</b>: treat it as a STOP sign. Turn left on red only with a <b>FREE LEFT</b> sign or green arrow.",
       "Do not cross a <b>continuous yellow</b> centre line. A <b>broken white</b> line may be crossed to overtake when it is safe. Give way to pedestrians at a <b>zebra crossing</b>.",
       "Hand signals use the <b>right arm</b>: up and down to slow, forearm up to stop, out level to turn right, rotated <b>anticlockwise</b> to turn left."],
      [("Your light is green and you want to turn right. An oncoming car is going straight and a pedestrian is crossing the road you will enter. What do you do?",
        ["Give way to the oncoming car", "Give way to the pedestrian", "Turn when both are clear"], "Wait, then turn when the car and the pedestrian have passed")],
      ["Turning left on red where there is no FREE LEFT sign.", "Stopping on the zebra crossing at a red light.", "Using the left arm out of the window to signal a left turn."],
      [("What does FREE LEFT mean?", "Where a FREE LEFT sign is shown, vehicles may turn left even when the main signal is red, but they must still give way to pedestrians and traffic."),
       ("Are hand signals still part of the test?", "Yes. You should know them in case your indicators fail, and the LL test often asks what each hand signal means.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="traffic lights, road markings and hand signals"),
      [(12, Q.signal_q), (40, Q.scene), (8, Q.centre), (14, centre2), (6, Q.lane_line), (3, Q.light_next), (12, hand), (12, hand2), (10, zebra2),
       (16, amber), (14, police), (14, ped), (24, AU.lane_pic), (8, AU.lane_arrow)]),
]
