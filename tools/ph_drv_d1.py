# -*- coding: utf-8 -*-
"""LTO written exam practice (Philippines), part 1: road signs, guide signs, plates, traffic lights, pavement markings and hand signals (drv.py ph road-signs)."""
import drv
import ph_drv_signs as S
import ph_drv_q as Q
from sci_common import item
from us_dmv import near, cap

REG, WARN, INFO = S.keys("reg"), S.keys("warn"), S.keys("info")
ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("ph", *a, **k)


# ================================================================ regulatory signs
REG_QA = [
    ("What must you do at a STOP sign?", "Stop completely at the stop line and go only when the way is clear",
     ["Slow down and go on if no vehicle is in sight", "Sound the horn and drive straight through", "Stop only if a traffic enforcer is there"],
     "A STOP sign means a full stop, even if the road looks empty. Then give way and go only when it is safe."),
    ("What must you do at a GIVE WAY sign?", "Slow down and let traffic on the main road go first, stopping if needed",
     ["Always stop for ten seconds, even if the road is empty", "Speed up so that you join before the traffic arrives", "Sound the horn so the main road traffic stops"],
     "A GIVE WAY sign means vehicles on the road you are entering have the right of way. Stop only if you need to."),
    ("What shape is the STOP sign?", "A red eight-sided octagon", ["A triangle pointing down", "A white disc with a red border", "A yellow diamond"],
     "The STOP sign is the only eight-sided sign, so you can recognize it even from behind or in poor light."),
    ("What shape is the GIVE WAY sign?", "A triangle pointing down with a red border", ["A red eight-sided octagon", "A yellow diamond", "A green rectangle"],
     "The GIVE WAY sign is an upside-down triangle. In Filipino it may also say MAGBIGAY-DAAN."),
    ("What does a white disc with a red border and a red bar across a symbol mean?", "The action or vehicle shown is not allowed",
     ["The action shown is compulsory", "A hazard of that kind is ahead", "A service of that kind is nearby"],
     "A red bar across the symbol forbids what is shown, for example a left turn, a U-turn or overtaking."),
    ("What does a number inside a white disc with a red border mean?", "The maximum speed allowed in km/h",
     ["The minimum speed allowed in km/h", "The distance to the next town in km", "The number of lanes ahead"],
     "A number in a red-bordered disc is a speed limit in kilometers per hour."),
    ("What does the No Entry sign look like?", "A red disc with a white horizontal bar", ["A white disc with a red bar across a car", "A yellow diamond with a black arrow", "A green rectangle with a white arrow"],
     "No Entry signs face traffic that would be going the wrong way, for example into a one-way street."),
    ("What does the No Blowing of Horn sign mean?", "You must not sound your horn in that area",
     ["You must sound your horn before the curve", "Horns are allowed only at night", "Only motorcycles may use the horn"],
     "No-horn areas are usually near hospitals, schools and churches."),
    ("What does the No Parking sign still allow?", "Stopping briefly to load or unload, without leaving the vehicle parked",
     ["Parking for up to one hour", "Parking if you turn on your hazard lights", "Parking only for motorcycles"],
     "No Parking forbids leaving your vehicle parked. A NO STOPPING ANYTIME sign forbids even a short stop."),
    ("What does a NO STOPPING ANYTIME sign mean?", "You must not stop there at any time, even to drop off a passenger",
     ["You may stop for up to five minutes", "You may stop only at night", "You must stop and wait for a signal"],
     "Stopping there would block traffic. Drive on and find a legal place to stop."),
    ("What does a NO LOADING AND UNLOADING sign mean?", "Vehicles must not stop there to let passengers or goods on or off",
     ["Only buses may load there", "Loading is allowed only on weekends", "You must stop there to check your cargo"],
     "Public utility vehicles must use the official loading and unloading zones."),
    ("What does the No Overtaking sign show?", "Two cars side by side, one red, in a red-bordered disc with a bar",
     ["Two cars facing each other in a blue disc", "A car with an arrow in a yellow diamond", "A truck in a green rectangle"],
     "Do not overtake moving vehicles until the no-overtaking zone ends."),
    ("What does the Keep Right sign tell you?", "Pass the island or obstruction on its right side",
     ["Turn right at the next intersection", "Park on the right side of the road", "The road ahead is closed on the left"],
     "The arrow shows which side of the island to pass. We drive on the right in the Philippines."),
    ("What does a LEFT TURNER MUST GIVE WAY sign mean?", "Drivers turning left must let oncoming traffic go first",
     ["Drivers going straight must stop for left-turning cars", "Left turns are not allowed", "Only jeepneys may turn left"],
     "When you turn left across oncoming traffic, wait for a safe gap first."),
    ("A height limit sign shows 4.0 m. Your truck is 4.3 m high. What should you do?", "Take another route; your truck is too tall",
     ["Drive under slowly with the hazard lights on", "Let some air out of the tires and go on", "Go on, since the limit is only a guide"],
     "Do not go past a height limit if your vehicle is taller than shown; you could hit the bridge or structure."),
    ("What does a load limit sign showing 10t mean?", "Vehicles weighing more than 10 tons must not go on",
     ["Vehicles must carry at least 10 tons", "Only 10 vehicles may cross at a time", "Trucks must slow to 10 km/h"],
     "Load limits protect weak bridges and roads from heavy vehicles."),
    ("What does a DO NOT BLOCK INTERSECTION sign mean?", "Do not stop inside the intersection or box; wait until there is room to get through",
     ["You may stop in the box if the light is green", "Only buses may stop in the box", "You must stop in the box and wait"],
     "If you stop in the intersection, you block traffic going the other way when the light changes."),
    ("Who may tell you to go against a traffic light or sign?", "A traffic enforcer or police officer directing traffic",
     ["Any passenger in your car", "The driver of a bus behind you", "Anyone standing on the sidewalk"],
     "Directions given by an authorized traffic enforcer come before traffic lights and signs."),
    ("What is the fine for disregarding a traffic sign under the LTO schedule of fines?", "₱1,000",
     ["₱50", "₱100", "No fine, only a warning"],
     "Disregarding traffic signs is a violation with a ₱1,000 fine under the joint LTO schedule of fines. Some cities add their own penalties."),
    ("What does a TURN RIGHT ANYTIME WITH CARE sign allow?", "A right turn even on a red light, giving way to pedestrians and traffic",
     ["A right turn only on a green arrow", "A U-turn at any time", "Driving through on red if the road is empty"],
     "The sign allows a careful right turn on red. You must still give way to pedestrians and vehicles."),
]
REG_TF = [
    "a STOP sign has [eight|six|five|four] sides",
    "the GIVE WAY sign is a triangle pointing [down|up|left|right] with a red border",
    "regulatory signs are mostly white discs with a [red|blue|green|yellow] border",
    "a red bar across a symbol means the action shown is [not allowed|compulsory|recommended|ahead]",
    "the number in a speed limit sign is in [kilometers per hour|meters per second|kilometers|meters per minute]",
    "at a STOP sign you must [stop completely|slow down|sound the horn|flash your lights]",
    "the No Entry sign is a red disc with a white [horizontal bar|vertical bar|cross|arrow]",
    "the GIVE WAY sign may also show the Filipino words [MAGBIGAY-DAAN|BAWAL PUMARADA|HINTO|DAHAN-DAHAN]",
    "horns are not allowed near [hospitals|gas stations|markets|bus terminals] where a no-horn sign is posted",
    "a NO STOPPING ANYTIME sign forbids even a [short stop|long trip|right turn|lane change]",
    "the Keep Right sign means you pass the island on its [right|left|top|far] side",
    "a height limit sign shows the greatest [height|width|weight|speed] allowed",
    "a load limit sign shows the greatest [weight|height|width|speed] allowed",
    "a LEFT TURNER MUST GIVE WAY sign means left-turning drivers give way to [oncoming traffic|parked cars|pedestrians only|nobody]",
    "orders given by a traffic enforcer come [before|after|below|only after] traffic lights and signs",
    "you must obey a regulatory sign [at all times|only at night|only when enforcers are present|only on national highways]",
    "ignoring a regulatory sign is a [traffic violation|good habit|personal choice|safety tip]",
    "BAWAL PUMARADA means [No Parking|No Entry|Give Way|One Way]",
    ("a speed limit is the highest speed for good conditions", "a speed limit is the speed you must always drive at"),
    ("a No Overtaking sign means you must stay behind moving vehicles", "a No Overtaking sign means you may overtake on the shoulder"),
    ("a One Way sign means traffic moves only in the direction of the arrow", "a One Way sign means you may drive either way if the road is empty"),
]


# ================================================================ warning signs
WARN_QA = [
    ("What shape and color are most warning signs in the Philippines?", "A yellow diamond with a black symbol", ["A white disc with a red border", "A blue square", "A green rectangle"],
     "Warning signs tell you about a hazard ahead. Most are yellow diamonds."),
    ("What should you do when you see a warning sign?", "Slow down and be ready for the hazard shown",
     ["Speed up to pass the hazard quickly", "Stop and wait for a traffic enforcer", "Sound the horn continuously"],
     "Warning signs give you time to prepare: reduce speed and watch for the hazard."),
    ("What does the Winding Road sign warn you about?", "A series of curves is ahead", ["The road widens ahead", "A steep climb is ahead", "There is a toll plaza ahead"],
     "On a winding road, slow down and keep to your lane; do not overtake where you cannot see far ahead."),
    ("What does the Steep Descent sign warn you about?", "A steep downhill slope is ahead", ["A steep uphill climb is ahead", "Loose stones are on the road", "The road ends ahead"],
     "Going downhill, use a lower gear so the engine helps to hold the vehicle back, instead of riding the brakes."),
    ("Why should you use a lower gear on a long steep descent?", "So the engine helps to slow the vehicle and the brakes do not overheat",
     ["So you can go faster than the traffic", "So you save fuel by switching off the engine", "So the horn works better"],
     "Constant braking on a long descent can overheat the brakes and make them fail."),
    ("What does the Railway Crossing Ahead sign warn you about?", "Railroad tracks cross the road ahead", ["A train station with parking is ahead", "A bridge over a river is ahead", "Two roads cross at a right angle ahead"],
     "Slow down, look and listen both ways, and stop if a train is coming."),
    ("What does the Flood-Prone Area sign warn you about?", "The road may be under water after heavy rain",
     ["A swimming pool is nearby", "A river cruise station is nearby", "The road is closed every day"],
     "Do not drive into floodwater when you cannot see how deep or fast it is."),
    ("What does the Landslide-Prone Area sign warn you about?", "Rocks and soil may slide onto the road", ["A quarry sells sand nearby", "The road is made of gravel", "A mountain resort is ahead"],
     "Drive carefully, watch for fallen rocks, and do not stop under the slope, especially during and after heavy rain."),
    ("What does the Slippery When Wet sign warn you about?", "The road may be slippery, especially in the rain", ["The road is closed to cars", "A steep climb is ahead", "Loose rocks may fall"],
     "On a slippery road, slow down and avoid sudden braking, accelerating or steering."),
    ("What does the Men Working sign warn you about?", "Road work is going on ahead", ["A factory is nearby", "A school is nearby", "A market is nearby"],
     "Slow down, give workers room and follow any flagman or detour."),
    ("What does the School Zone sign tell you?", "Children may be crossing near a school ahead", ["A school bus stop is ahead", "Only school buses may use the road", "You must sound your horn"],
     "Slow down and watch for children, who may run into the road without looking."),
    ("What does the Animal Crossing sign warn you about?", "Farm animals such as carabao may be on the road", ["A livestock market is ahead", "Animals are not allowed on the road", "A zoo is ahead"],
     "Slow down and be ready to stop. Animals can move suddenly."),
    ("What does the Road Hump sign warn you about?", "A speed bump or hump is ahead", ["A dip in the road ahead", "A narrow bridge ahead", "A railway crossing ahead"],
     "Slow down before the hump to keep control and avoid damage."),
    ("What does the Narrow Bridge sign warn you about?", "The bridge ahead is narrower than the road", ["The road widens after the bridge", "The bridge is closed", "Only motorcycles may cross"],
     "Slow down and cross only when you are sure no vehicle is coming from the other side."),
    ("What does the Roundabout Ahead sign tell you?", "A roundabout is ahead, where traffic moves counterclockwise", ["A U-turn slot is ahead", "Two lanes merge into one", "The road ends ahead"],
     "We drive on the right, so traffic goes counterclockwise around a roundabout. Give way to vehicles already in it."),
    ("What does the T-Junction sign warn you about?", "The road ends ahead and you must turn left or right", ["A side road joins from the right", "The road divides into two branches", "A tunnel is ahead"],
     "Slow down and be ready to give way or stop at the end of the road."),
    ("What does the Merging Traffic sign warn you about?", "Traffic from another lane or road will join yours", ["Your lane is closed for repairs", "A one-way road starts", "Two roads cross ahead"],
     "Watch for merging vehicles and adjust your speed so they can join safely."),
    ("What does the Traffic Lights Ahead sign tell you?", "There are traffic lights ahead", ["A traffic enforcer checkpoint is ahead", "The lights ahead are broken", "Vehicles must stop here"],
     "Be ready to stop when you reach the lights."),
    ("What does the Two-Way Traffic sign warn you about?", "Traffic ahead moves in both directions on the same road", ["The road becomes one-way ahead", "Two lanes merge into one", "A bridge is ahead"],
     "Keep right; vehicles will come toward you without a divider."),
]
WARN_TF = [
    "most warning signs are [yellow diamonds|white discs|blue squares|green rectangles]",
    "a warning sign tells you about a [hazard ahead|rule you must obey|service nearby|place name]",
    "when you see a warning sign you should [slow down and be ready|speed up|stop at once|sound the horn continuously]",
    "on a steep descent you should use a [lower gear|higher gear|neutral gear|reverse gear]",
    "going downhill in neutral is [dangerous|safe|recommended|required]",
    "a Landslide-Prone Area sign warns that rocks may fall from [the hillside|vehicles|bridges|trees]",
    "a Flood-Prone Area sign warns that the road may be [under water|closed for a parade|newly paved|a toll road]",
    "the Men Working sign warns of [road work|a factory|a market|a school]",
    "near a School Zone sign you should watch for [children|carabao|trains|rocks]",
    "a Road Hump sign warns of a [speed bump|steep climb|narrow bridge|sharp curve]",
    "in the Philippines, traffic goes around a roundabout [counterclockwise|clockwise|in a zigzag|straight across]",
    "at a roundabout you give way to vehicles [already in it|waiting to enter|parked nearby|behind you]",
    "the Narrow Bridge sign means the bridge is narrower than the [road|river|sidewalk|vehicle]",
    "the Animal Crossing sign warns that animals may be [on the road|for sale nearby|kept in a zoo|not allowed]",
    "the Railway Crossing Ahead sign is a yellow diamond with [an X|a train station|a bridge|a gate]",
    "on a winding road you should not [overtake where you cannot see far ahead|keep to your lane|slow down|watch for oncoming traffic]",
    ("a T-Junction sign means the road ends and you must turn", "a T-Junction sign means a side road joins and the road goes on"),
    ("a Merging Traffic sign means vehicles will join your lane ahead", "a Merging Traffic sign means your lane will split into two"),
]


# ================================================================ guide signs and plates
INFO_QA = [
    ("What color are direction signs that show towns and distances?", "Green", ["Red", "Yellow", "Orange"],
     "Green guide signs show directions and distances to places."),
    ("What color are signs for services such as a hospital, gas station or parking?", "Blue", ["Red", "Yellow", "Green"],
     "Blue service signs show facilities you may need on the road."),
    ("What does a blue sign with a white H show?", "A hospital is nearby", ["A hotel is nearby", "A helipad is nearby", "A highway starts here"],
     "Hospital signs help you find medical help. Avoid using your horn near a hospital."),
    ("What does a blue sign with a white P show?", "A place where you may park", ["A place where parking is not allowed", "A police station", "A gas station"],
     "The P sign marks a parking area. A No Parking sign has a red border and a red bar across the P."),
    ("What does a LOADING AND UNLOADING ZONE sign show?", "A place where vehicles may stop briefly to pick up or drop off passengers",
     ["A place where jeepneys may park overnight", "A place where trucks must weigh their cargo", "A place where stopping is never allowed"],
     "Public utility vehicles should pick up and drop off passengers only in loading and unloading zones."),
    ("Where is Kilometer Zero, the point from which distances on Luzon's national roads are measured?", "At Rizal Park in Manila", ["At Baguio City Hall", "At the Cebu Provincial Capitol", "At Davao International Airport"],
     "Kilometer posts along national roads in Luzon count the distance from Kilometer Zero in Rizal Park, Manila."),
    ("What does a kilometer post along a national road show?", "The distance along the road in kilometers", ["The speed limit for trucks", "The height of the road above sea level", "The number of lanes ahead"],
     "Kilometer posts help you know where you are and tell emergency services your location."),
    ("What color is the license plate of a private vehicle?", "White with black characters", ["Yellow with black characters", "White with red characters", "Green with yellow characters"],
     "Private vehicles have white plates with black characters."),
    ("What color is the license plate of a public utility vehicle such as a jeepney or taxi?", "Yellow with black characters", ["White with black characters", "White with red characters", "Blue with white characters"],
     "Vehicles for hire have yellow plates."),
    ("What color are the characters on the plate of a government vehicle?", "Red", ["Black", "Yellow", "Green"],
     "Government vehicles have white plates with red characters."),
    ("What does the Expressway Entrance sign tell you?", "You are about to enter an expressway, where special rules apply",
     ["The road ahead is closed", "Tricycles may use the road", "You may stop anywhere on the road"],
     "On expressways there are minimum and maximum speed limits, and slow vehicles such as tricycles and bicycles are not allowed."),
    ("Why should you read guide signs early?", "So you can choose your lane in good time", ["So you can stop on the road to read them", "So you can overtake near the exit", "So you can turn suddenly at the last moment"],
     "Reading signs early lets you change lanes smoothly instead of braking or turning suddenly."),
    ("What does a blue sign with a fuel pump show?", "A gas station is nearby", ["Fuel is not available on this road", "An LPG store is nearby", "A car repair shop is nearby"],
     "Use it to plan fuel stops on long trips."),
    ("What does a blue sign with a bed show?", "A hotel or place to stay is nearby", ["A furniture store is nearby", "A hospital ward is nearby", "Sleeping in vehicles is not allowed"],
     "Lodging signs help you find a place to rest on a long trip."),
]
INFO_TF = [
    "green guide signs show [directions and distances|warnings|speed limits|parking rules]",
    "blue signs show [services such as hospitals and gas stations|hazards ahead|places where you must stop|school zones]",
    "the Hospital sign shows a white [H|P|cross|bed] on blue",
    "the Parking sign shows a white [P|H|cup|bed] on blue",
    "a private vehicle has a [white|yellow|green|blue] plate with black characters",
    "a public utility vehicle has a [yellow|white|green|blue] plate",
    "a government vehicle has a white plate with [red|black|yellow|green] characters",
    "Kilometer Zero for Luzon's national roads is at [Rizal Park in Manila|Baguio City Hall|Mactan in Cebu|Davao City Hall]",
    "kilometer posts show distances in [kilometers|meters|minutes|hours]",
    "jeepneys should load and unload passengers only in [loading and unloading zones|the middle of intersections|no-stopping areas|pedestrian lanes]",
    "on expressways, [tricycles|buses|cars|vans] are not allowed",
    ("guide signs give information and directions", "guide signs give orders that you must obey"),
    ("you should read direction signs early so you can choose your lane in time", "you should stop on the road to read direction signs"),
]


def info_mix(R, lv):
    k = R.choice(INFO)
    others = [x for x in ALL if S.SIGNS[x]["group"] != "info"]
    order = [k] + R.sample(others, 3)
    R.shuffle(order)
    letter = "ABCD"[order.index(k)]
    it = item("Which of these signs gives information, not an order or a warning?%s" % S.board(order), letter, [x for x in "ABCD" if x != letter],
              "Sign %s (%s) is a guide or information sign. Red-bordered signs give orders and yellow diamonds warn of hazards." % (letter, S.SIGNS[k]["name"]))
    it["key"] = ",".join(order)
    return it


# ================================================================ lights, markings and hand signals
MARK_QA = [
    ("What does a steady yellow light mean?", "Stop before the stop line unless you are too close to stop safely",
     ["Speed up to cross before the light turns red", "Go ahead, because yellow means the same as green", "Stop in the middle of the intersection"],
     "Yellow warns that the light is about to turn red."),
    ("What does a flashing yellow light mean?", "Slow down and go ahead with caution", ["Stop and wait for green", "Go ahead at full speed", "The lights are about to turn green"],
     "A flashing yellow light is used at quieter times. Go carefully and give way as at an intersection without signals."),
    ("What does a flashing red light mean?", "Stop completely, then go when it is safe, as at a STOP sign", ["Slow down and go ahead without stopping", "Wait until the light turns green", "Turn right only"],
     "Treat a flashing red light like a STOP sign."),
    ("May you turn right on a steady red light?", "Yes, after stopping, if it is safe and no sign or red arrow forbids it",
     ["Yes, at every intersection without slowing down", "Yes, if you sound the horn first", "Never, even with a TURN RIGHT ANYTIME sign"],
     "A right turn on red needs a stop first and a clear way, and it is not allowed where a NO RIGHT TURN ON RED sign or a red arrow is shown."),
    ("Where must you stop at a red light?", "Behind the stop line", ["On the pedestrian lane", "In the middle of the intersection", "Anywhere near the light"],
     "Stopping on the pedestrian lane blocks people who are crossing."),
    ("What are the white stripes painted across the road for pedestrians called?", "A pedestrian lane (zebra crossing)", ["A bike lane", "A stop line", "A give-way line"],
     "At a pedestrian lane, people crossing have the right of way. Slow down and stop for them."),
    ("What must you do when pedestrians are waiting to cross at a pedestrian lane?", "Stop and let them cross", ["Sound the horn and drive on", "Speed up to pass before they step out", "Flash your lights and go"],
     "Give way to pedestrians at a pedestrian lane."),
    ("May you overtake near a pedestrian lane?", "No, a stopped vehicle may hide a pedestrian", ["Yes, if no pedestrian is on it", "Yes, on the shoulder", "Yes, if you sound the horn"],
     "A vehicle stopped at the crossing may hide a person stepping out in front of it."),
    ("What does a solid yellow line in the middle of the road mean?", "You must not cross it to overtake", ["You may overtake when it is safe", "The road is one-way", "You may park on the line"],
     "A solid yellow center line means no overtaking."),
    ("What does a broken white line in the middle of the road mean?", "You may cross it to overtake when it is safe", ["You must never cross it", "The road ends ahead", "Only buses may cross it"],
     "A broken white center line allows overtaking when the road ahead is clear."),
    ("What does a yellow box painted at an intersection mean?", "Do not stop inside the box; enter only when you can get through", ["You may park inside it", "Only taxis may wait inside it", "Stop inside it when the light is red"],
     "A yellow box keeps the intersection clear so cross traffic can move."),
    ("What does an arrow painted in your lane show?", "The direction you must take from that lane", ["The direction of the next town", "The way to the nearest gas station", "The direction of the wind"],
     "Get into the lane with the right arrow well before the intersection."),
    ("What do diagonal stripes painted on the road mean?", "Do not drive or park on that area", ["Parking is allowed there", "Overtaking is allowed there", "Pedestrians must cross there"],
     "Hatched markings separate traffic or protect an island. Keep off them."),
    ("Which arm does a driver use for hand signals in the Philippines?", "The left arm, out of the driver's window", ["The right arm, out of the passenger window", "Either arm, raised above the roof", "Both arms together"],
     "Vehicles have the steering wheel on the left, so the driver signals with the left arm."),
    ("What is the hand signal for a left turn?", "Left arm stretched out horizontally", ["Left arm stretched upward", "Left arm stretched downward", "Left arm moved in a circle"],
     "RA 4136 sets the hand signals: horizontal for a left turn, upward for a right turn, downward to stop or slow down."),
    ("What is the hand signal for a right turn?", "Left arm stretched upward", ["Left arm stretched out horizontally", "Left arm stretched downward", "Right arm out of the passenger window"],
     "Bend the left arm upward out of the window to show you will turn right."),
    ("What is the hand signal for stopping or slowing down?", "Left arm stretched downward", ["Left arm stretched upward", "Left arm stretched out horizontally", "Left arm waved backward and forward"],
     "Hold your left arm out and down to show you are stopping or slowing."),
    ("When should you use hand signals?", "When your signal lights are not working, or to add to them", ["Only at night", "Instead of the brakes", "Only on expressways"],
     "Hand signals must be clear and given in good time."),
]
MARK_TF = [
    "a steady yellow light means the light is about to turn [red|green|off|flashing]",
    "a flashing red light should be treated like a [STOP sign|green light|speed limit|no-horn sign]",
    "a flashing yellow light means go ahead with [caution|full speed|your hazard lights on|no signal]",
    "a right turn on red is allowed only after you [stop and check that it is safe|sound the horn|flash your lights|speed up]",
    "a NO RIGHT TURN ON RED sign means you must wait for the [green light|traffic enforcer|next bus|yellow light]",
    "at a red light you must stop behind the [stop line|pedestrian lane|next vehicle's bumper|center of the intersection]",
    "at a pedestrian lane, the right of way belongs to [pedestrians|cars|buses|motorcycles]",
    "a solid yellow center line means [no overtaking|overtaking allowed|parking allowed|bus lane]",
    "a broken white center line may be crossed to [overtake when it is safe|park|make a U-turn anywhere|stop]",
    "a yellow box at an intersection must be kept [clear|full|painted|closed]",
    "the hand signal for a left turn is the left arm stretched [horizontally|upward|downward|in a circle]",
    "the hand signal for a right turn is the left arm stretched [upward|horizontally|downward|backward]",
    "the hand signal for stopping or slowing down is the left arm stretched [downward|upward|horizontally|forward]",
    "drivers in the Philippines give hand signals with the [left|right|both|either] arm",
    "the hand signals are set out in [RA 4136, the Land Transportation and Traffic Code|the Civil Code|the Labor Code|the Tax Code]",
    "you should get into the correct lane for a turn [well before the intersection|in the intersection|after the turn|at the last moment]",
    ("a green arrow lets you go only in the direction of the arrow", "a green arrow lets you go in any direction"),
    ("you must not stop on a pedestrian lane in traffic", "you may stop on a pedestrian lane when traffic is slow"),
]


# ---------- picture and scene makers ----------
WHERE = {"curve-right": "a mountain road", "curve-left": "a mountain road", "sharp-turn": "a mountain road", "winding": "a zigzag road in the mountains",
         "steep-descent": "a road going down from a mountain pass", "road-narrows": "a road that gets narrower", "narrow-bridge": "a road leading to a small bridge",
         "slippery": "a road that gets slippery in the rain", "pedestrian-crossing": "a busy town road with a pedestrian lane",
         "school-zone": "a road near a school", "men-working": "a road under repair", "cattle": "a rural road near rice fields",
         "landslide": "a road cut along a hillside", "flood": "a low road near a river", "hump": "a road through a subdivision",
         "railway-ahead": "a road crossing railroad tracks", "roundabout": "an intersection with a circular island",
         "signal-ahead": "a road coming to traffic lights", "bicycle": "a road with many cyclists"}


def where_seen(R, lv):
    k = R.choice(list(WHERE))
    a = WHERE[k]
    w = near(R, sorted({v for x, v in WHERE.items() if v != a}), a)
    if R.random() < 0.5:
        return item(S.one(k) + "Where are you most likely to see this sign?", "On " + a, ["On " + x for x in w],
                    "The “%s” sign warns that %s. You will usually see it on %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"], a))
    cands = [x for x in WHERE if WHERE[x] != a]
    order = [k] + R.sample(cands, 3)
    R.shuffle(order)
    letter = "ABCD"[order.index(k)]
    it = item("You are driving on %s. Which sign are you most likely to see?%s" % (a, S.board(order)), letter, [x for x in "ABCD" if x != letter],
              "Sign %s is the “%s” sign: %s." % (letter, S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))
    it["key"] = ",".join(order)
    return it


RAIL = [("The barrier is down and the bell is ringing.", "wait"), ("The barrier is starting to come down.", "wait"),
        ("The barrier is up and no train is in sight.", "cross"), ("A train has just passed, but the barrier is still down.", "wait"),
        ("There is no barrier and no train can be seen or heard.", "check"), ("You can hear a train horn but cannot see the train.", "wait"),
        ("A train is coming from the left, far away.", "wait"), ("Tall grass near the tracks blocks your view.", "check"),
        ("The traffic on the other side of the tracks is not moving.", "room")]
RA = {"wait": "Stop and wait until it is completely safe to cross", "cross": "Cross carefully without stopping on the tracks",
      "check": "Stop, look and listen both ways, and cross only when no train is coming",
      "room": "Wait before the tracks until there is room for your whole vehicle on the other side"}


def rail(R, lv):
    sit, ans = R.choice(RAIL)
    veh = R.choice(["car", "motorcycle", "jeepney", "van", "pickup", "school service van"])
    a = RA[ans]
    w = near(R, [v for x, v in RA.items() if x != ans] + ["Speed up to cross before the train comes", "Drive around the barrier if the train is far away",
                                                        "Sound the horn and cross at once"], a)
    return item(S.one("railway-ahead") + "You are driving a %s and see this sign. At the crossing: %s What should you do?" % (veh, sit), a, w,
                "Trains cannot stop quickly. Never cross when a barrier is down or coming down, look and listen before crossing, "
                "and never stop on the tracks.")


STOPD = {30: 14, 40: 22, 50: 31, 60: 41, 70: 53, 80: 66}


def yellow(R, lv):
    v = R.choice(list(STOPD))
    d = R.choice([5, 8, 10, 15, 20, 25, 30, 40, 50, 60, 70, 80])
    need = STOPD[v]
    ok = d >= need
    a = "Stop before the stop line" if ok else "Go through carefully, as you cannot stop safely"
    w = [x for x in ["Stop before the stop line", "Go through carefully, as you cannot stop safely", "Speed up to beat the red light",
                     "Brake hard even if you stop in the intersection"] if x != a]
    return item("You are driving at %d km/h and the light turns yellow when you are %d meters from the stop line. You need about %d meters to stop. What should you do?" % (v, d, need),
                a, w, "Yellow means stop, unless you are so close that you cannot stop safely. %d meters %s the %d meters you need." % (d, "is enough for" if ok else "is less than", need))


POLICE = [("raises a hand to stop you", "stop"), ("waves you on to go ahead", "go")]
LSTATE = ["a steady green light", "a steady red light", "a steady yellow light", "a flashing yellow light", "traffic lights that are not working"]


def enforcer(R, lv):
    g, k = R.choice(POLICE)
    L = R.choice(LSTATE)
    m = R.choice(["go straight", "turn right", "turn left"])
    who = R.choice(["A traffic enforcer", "A police officer", "A city traffic aide"])
    a = "Stop and wait, as the enforcer directs" if k == "stop" else "Go ahead carefully, as the enforcer directs"
    w = [x for x in ["Stop and wait, as the enforcer directs", "Go ahead carefully, as the enforcer directs", "Follow the lights, not the enforcer",
                     "Sound the horn and ask the enforcer what to do"] if x != a]
    return item("You want to %s at an intersection with %s. %s %s. What should you do?" % (m, L, who, g), a, w,
                "Directions from an authorized traffic enforcer come before traffic lights and signs.")


PED = [("A woman is walking across the pedestrian lane in front of you.", "stop"), ("Two children are waiting at the edge of the pedestrian lane.", "stop"),
       ("No one is on or near the pedestrian lane.", "go"), ("A jeepney in the next lane has stopped before the pedestrian lane.", "behind"),
       ("Traffic is jammed and you would have to stop on the pedestrian lane.", "wait"), ("An old man has just stepped onto the pedestrian lane.", "stop"),
       ("A student is running toward the pedestrian lane.", "stop")]
PA = {"stop": "Stop and wait until the crossing is clear", "go": "Go on carefully, watching for anyone stepping out",
      "behind": "Slow down and stop too; do not overtake it", "wait": "Wait behind the pedestrian lane until there is room"}


def ped(R, lv):
    s, k = R.choice(PED)
    a = PA[k]
    w = near(R, [v for x, v in PA.items() if x != k] + ["Sound the horn and drive on", "Flash your lights so they wait"], a)
    veh = R.choice(["a car", "a jeepney", "a van", "a motorcycle", "a pickup", "an SUV", "a taxi", "a school service van"])
    return item("You are driving %s and coming to a pedestrian lane. %s What should you do?" % (veh, s), a, w,
                "Pedestrians on or waiting at a pedestrian lane have the right of way. Do not overtake near the crossing, and do not stop on it.")


BOX = [("The light is green, but cars are stopped just past the yellow box.", "wait"), ("The light is green and the road past the box is clear.", "go"),
       ("The light turns yellow as you reach the yellow box, and you can stop safely.", "stop"),
       ("A traffic enforcer waves you through the yellow box.", "follow"), ("The light is red and the box is empty.", "stop")]
BA = {"wait": "Wait before the box until there is room to get through", "go": "Go through the box without stopping in it",
      "stop": "Stop before the box and the stop line", "follow": "Go through as the enforcer directs"}


def box(R, lv):
    s, k = R.choice(BOX)
    veh = R.choice(["car", "jeepney", "van", "motorcycle", "pickup", "family car", "taxi", "delivery truck"])
    a = BA[k]
    w = near(R, [v for x, v in BA.items() if x != k] + ["Stop inside the box and wait for the cars to move", "Sound the horn so the cars in front move"], a)
    return item("You are driving a %s toward an intersection with a yellow box painted on it. %s What should you do?" % (veh, s), a, w,
                "Enter a yellow box only when you can drive all the way through it. Stopping inside it blocks the cross traffic.")


ARR = {"a left arrow": "l", "a straight arrow": "s", "a right arrow": "r", "a straight-and-right arrow": "sr", "a straight-and-left arrow": "sl"}


def lane_arrow(R, lv):
    t = R.choice(list(ARR))
    m = R.choice(["go straight", "turn right", "turn left"])
    veh = R.choice(["car", "jeepney", "van", "motorcycle", "bus", "taxi"])
    ok = {"go straight": "s", "turn right": "r", "turn left": "l"}[m] in ARR[t]
    a = "Yes" if ok else "No, you must move to a lane that allows it"
    w = ["Yes", "No, you must move to a lane that allows it", "Only if no one is behind you", "Only if you sound your horn first"]
    return item("You are driving a %s. The road in your lane shows %s before the intersection. You want to %s. May you do it from this lane?" % (veh, t, m), a, [x for x in w if x != a],
                "Lane arrows must be obeyed. Change lanes well before the intersection if your lane does not allow your direction.")


UNITS = [
    U("regulatory-signs", 1, "Regulatory Signs: STOP, GIVE WAY, Prohibitions and Speed Limits", "Regulatory Signs",
      "LTO written exam practice on regulatory road signs in the Philippines: STOP, GIVE WAY, No Entry, no turns, No Overtaking, no-horn, parking and loading signs and speed limits, with answers.",
      "Red-bordered signs give orders you must obey", "STOP and GIVE WAY, No Entry, no turns and U-turns, No Overtaking, no-horn zones, parking and loading signs, speed, height and load limits.",
      "Regulatory signs: rules you must obey",
      ["Regulatory signs are mostly <b>white discs with a red border</b>. A <b>red bar</b> across the symbol means the action is <b>not allowed</b>. A number inside is a <b>speed limit</b>.",
       "<b>STOP</b> is a red octagon: stop completely. <b>GIVE WAY</b> (MAGBIGAY-DAAN) is a triangle pointing down: let traffic on the main road go first.",
       "<b>No Parking</b> allows a quick stop to load or unload. <b>NO STOPPING ANYTIME</b> forbids even a short stop."],
      [("You see a red-bordered disc with a horn and a red bar near a hospital. What should you do?",
        ["A red bar forbids the action shown", "The action shown is sounding the horn"], "Do not use the horn")],
      ["Rolling through a STOP sign without stopping.", "Stopping to drop off a passenger under a NO STOPPING ANYTIME sign.", "Thinking a speed limit is the speed you must always drive."],
      [("How many questions are on the LTO written exam?", "The computer-based exam has multiple-choice questions on road signs, traffic rules and safe driving. The number of items and the passing score depend on the license you apply for, so check with your LTO office."),
       ("Do I have to learn every road sign?", "Yes. The exam shows pictures of regulatory, warning and guide signs, and the Theoretical Driving Course covers them too.")],
      dict(qa=REG_QA, tf=REG_TF, topic="regulatory signs"),
      [(18, Q.meaning(REG)), (12, Q.action(REG)), (10, Q.name(REG)), (5, Q.group_of(ALL)), (14, Q.pick(REG, ALL, 6)),
       (5, Q.odd_kind(REG, ALL)), (10, Q.pair(REG)), (14, Q.speed), (8, Q.shape), (6, enforcer)]),
    U("warning-signs", 2, "Warning Signs: Curves, Crossings, Floods and Other Hazards", "Warning Signs",
      "LTO written exam practice on warning signs in the Philippines: curves and winding roads, steep descents, railway crossings, school zones, flood-prone and landslide-prone areas, with answers.",
      "Yellow diamonds warn of a hazard ahead", "Curves and winding roads, intersections and roundabouts, steep descents, railway crossings, school zones, road work, floods, landslides and animals.",
      "Warning signs: hazards ahead",
      ["Warning signs are <b>yellow diamonds</b> with black symbols. When you see one, <b>slow down</b> and be ready for the hazard.",
       "<b>Flood-prone</b> and <b>landslide-prone</b> signs matter most in the rainy season. Never drive into water when you cannot see how deep or fast it is.",
       "On a <b>steep descent</b>, use a <b>lower gear</b>. At a <b>railway crossing</b>, look and listen, and never stop on the tracks."],
      [("You see a yellow diamond with an X on a road toward the tracks. What is ahead and what will you do?",
        ["An X on a yellow diamond warns of a railway crossing", "Slow down, look and listen both ways"], "A railway crossing: check for trains and cross only when it is clear")],
      ["Coasting downhill in neutral instead of using a low gear.", "Driving into floodwater to save time.", "Ignoring warning signs because they are not orders."],
      [("Are warning signs the law?", "They warn of a hazard rather than giving an order, but if you ignore the warning and drive recklessly you can still be penalized."),
       ("Why are flood signs so important in the Philippines?", "During typhoons and the rainy season roads flood quickly. Water can hide holes and wash a car away, so turn back if you are not sure.")],
      dict(qa=WARN_QA, tf=WARN_TF, topic="warning signs"),
      [(18, Q.meaning(WARN)), (12, Q.action(WARN)), (10, Q.name(WARN)), (5, Q.group_of(ALL)), (14, Q.pick(WARN, ALL, 6)),
       (5, Q.odd_kind(WARN, ALL)), (10, Q.pair(WARN)), (8, Q.shape), (16, where_seen), (14, rail)]),
    U("guide-signs-and-license-plates", 3, "Guide Signs, Kilometer Posts and License Plates", "Guide Signs and Plates",
      "LTO written exam practice on guide and information signs in the Philippines: green direction signs, blue service signs, loading zones, kilometer posts and license plate colors, with answers.",
      "Green shows directions; blue shows services", "Green direction signs and distances, blue signs for hospitals, gas stations and parking, loading zones, kilometer posts and plate colors.",
      "Guide and information signs, kilometer posts and license plates",
      ["<b>Green</b> guide signs show directions and distances. <b>Blue</b> signs show services such as a <b>hospital</b>, <b>gas station</b> or <b>parking</b>.",
       "On Luzon's national roads, kilometer posts count the distance from <b>Kilometer Zero at Rizal Park, Manila</b>. They help you tell emergency services where you are.",
       "Plates: <b>white with black</b> characters for private vehicles, <b>yellow</b> for vehicles for hire, <b>white with red</b> characters for government vehicles."],
      [("A taxi has a yellow plate. A city hall pickup has a white plate with red characters. What does each show?",
        ["Yellow plate: vehicle for hire", "Red characters: government vehicle"], "The taxi is a public utility vehicle; the pickup is a government vehicle")],
      ["Mixing up green direction signs and blue service signs.", "Stopping on the road to read a direction sign.", "Picking up passengers outside a loading and unloading zone."],
      [("Why do I need to know plate colors?", "Plate colors show how a vehicle may be used. Only vehicles with yellow plates and a franchise may carry paying passengers."),
       ("What is Kilometer Zero?", "It is the point at Rizal Park in Manila from which distances on national roads in Luzon are measured. Kilometer posts show the distance from it.")],
      dict(qa=INFO_QA, tf=INFO_TF, topic="guide signs and license plates"),
      [(14, Q.meaning(INFO)), (9, Q.action(INFO)), (8, Q.name(INFO)), (4, Q.group_of(ALL)), (10, Q.pick(INFO, ALL, 8)),
       (6, Q.pair(INFO, 8)), (6, Q.shape), (22, Q.distance), (10, Q.need), (18, Q.plate), (14, Q.km_post), (6, info_mix)]),
    U("traffic-lights-markings-and-hand-signals", 4, "Traffic Lights, Pavement Markings and Hand Signals", "Lights, Markings and Hand Signals",
      "LTO written exam practice on traffic lights, right turn on red, pedestrian lanes, center lines, yellow boxes, lane arrows and the driver's hand signals in the Philippines, with answers.",
      "Red means stop; turn right only after stopping", "Red, yellow and green lights, flashing lights, right turn on red, pedestrian lanes, center lines, yellow boxes, lane arrows and hand signals.",
      "Traffic lights, pavement markings and hand signals",
      ["<b>Red</b>: stop behind the stop line. <b>Yellow</b>: stop unless you are too close. <b>Flashing red</b>: treat it as a STOP sign. Turn right on red only <b>after stopping</b>, and never where a sign or red arrow forbids it.",
       "Do not cross a <b>solid yellow</b> center line to overtake. A <b>broken white</b> line may be crossed when it is safe. Keep the <b>yellow box</b> clear.",
       "Hand signals use the <b>left arm</b>: out <b>horizontally</b> to turn left, <b>upward</b> to turn right, <b>downward</b> to stop or slow down."],
      [("Your light is green and you want to turn left. An oncoming jeepney is going straight and a pedestrian is crossing the road you will enter. What do you do?",
        ["Give way to the oncoming jeepney", "Give way to the pedestrian", "Turn when both are clear"], "Wait, then turn when the jeepney and the pedestrian have passed")],
      ["Turning right on red without stopping first, or where a NO RIGHT TURN ON RED sign is posted.", "Stopping on the pedestrian lane or inside the yellow box.",
       "Signaling a right turn with the arm out horizontally (that means a left turn)."],
      [("Is right turn on red always allowed in the Philippines?", "No. You must stop first and turn only when it is safe, and you may not turn where a sign says NO RIGHT TURN ON RED or a red arrow is shown."),
       ("Are hand signals still asked in the exam?", "Yes. You should know them in case your signal lights fail. They are set out in RA 4136, Section 44.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="traffic lights, pavement markings and hand signals"),
      [(12, Q.signal_q), (40, Q.scene), (10, Q.centre), (6, Q.lane_line), (3, Q.light_next), (14, Q.hand), (12, ped),
       (16, yellow), (14, enforcer), (24, Q.lane_pic), (10, box), (12, lane_arrow)]),
]
