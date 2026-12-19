# -*- coding: utf-8 -*-
"""DMV permit test practice, part 1: road signs, signals and pavement markings (us_dmv.py road-signs)."""
import us_dmv as D
import us_dmv_signs as S
import us_dmv_signs_q as Q
from sci_common import item

REG = [k for k, v in S.SIGNS.items() if v["group"] == "reg"]
WARN = [k for k, v in S.SIGNS.items() if v["group"] == "warn"]
GUIDE = [k for k, v in S.SIGNS.items() if v["group"] == "guide"]
ALL = list(S.SIGNS)


def U(slug, sort, title, short, meta, kb, ks, std, think, ex, mist, faq, data, own):
    data = dict(data)
    data["own"] = own
    return dict(slug=slug, sort=sort, title=title, short=short, meta=meta, kb=kb, ks=ks, std=std,
                body=D.body(think, ex, mist), faq=faq, makers=D.makers_for(data))


# ---------------------------------------------------------------- regulatory signs
REG_QA = [
    ("Where should you stop at a stop sign when there is a white stop line?", "Behind the stop line",
     ["On top of the crosswalk", "Past the stop line, where you can see", "Anywhere within 100 feet of the sign"],
     "Stop behind the stop line. If there is no line, stop before the crosswalk; if there is no crosswalk, stop where you can see traffic before entering the intersection."),
    ("There is no stop line and no crosswalk at a stop sign. Where do you stop?", "At the point nearest the intersection where you can see traffic",
     ["In the middle of the intersection", "One car length past the sign", "Only if another vehicle is coming"],
     "Without a line or crosswalk, stop just before the intersection, at the point where you can see approaching traffic."),
    ("What does a stop sign with an ALL WAY plaque under it mean?", "Every direction at the intersection must stop",
     ["Only trucks must stop here", "You may skip the stop at night", "Only drivers turning left must stop"],
     "ALL WAY (or 4-WAY) means traffic from every direction has a stop sign. The first vehicle to stop goes first."),
    ("At a four-way stop, who goes first?", "The vehicle that stopped first",
     ["The largest vehicle", "The vehicle going fastest", "The vehicle turning left"],
     "At a four-way stop the first to come to a complete stop goes first. If two arrive together, the driver on the left yields to the driver on the right."),
    ("Two cars reach a four-way stop at the same time. Who should yield?", "The driver on the left yields to the driver on the right",
     ["The driver on the right yields to the driver on the left", "The driver going straight yields", "Both must wait for a pedestrian"],
     "When two vehicles stop at the same time, the one on the left yields to the one on the right."),
    ("What must you do at a yield sign when no one is coming?", "Slow down and go on without stopping",
     ["Always stop completely for three seconds", "Speed up to merge quickly", "Honk and go"],
     "You only need to stop at a yield sign if traffic or pedestrians are coming. Otherwise slow down, look, and continue."),
    ("You see a WRONG WAY sign facing you. What has happened?", "You are going against traffic on a one-way road or ramp",
     ["You are on the correct ramp", "The road ahead is closed for repairs", "You must take the next exit"],
     "DO NOT ENTER and WRONG WAY signs face drivers who are about to go the wrong way, often on freeway exit ramps."),
    ("Which color is used for STOP, YIELD, DO NOT ENTER and WRONG WAY signs?", "Red",
     ["Yellow", "Orange", "Blue"], "Red is used for stopping and for actions that are not allowed."),
    ("What is the shape of a stop sign?", "An octagon (eight sides)",
     ["A downward triangle", "A diamond", "A pentagon (five sides)"], "Only the stop sign has eight sides, so you can recognize it even from behind."),
    ("What is the shape of a yield sign?", "A downward-pointing triangle",
     ["An octagon", "A circle", "A pennant pointing right"], "The yield sign is the only downward-pointing triangle."),
    ("What color are most regulatory signs such as SPEED LIMIT and DO NOT PASS?", "Black letters on a white background",
     ["Black letters on a yellow background", "White letters on a green background", "Black letters on an orange background"],
     "Regulatory signs tell you the law. Most are white rectangles with black letters."),
    ("What does a red circle with a red slash on a sign mean?", "The action shown is not allowed",
     ["The action shown is recommended", "The action shown is allowed only at night", "The road ahead is closed"],
     "A red circle with a slash means NO: no left turn, no U-turn, no trucks, and so on."),
    ("A NO TURN ON RED sign is posted. The light is red and the road is clear. What do you do?", "Wait for the green light before turning",
     ["Stop, then turn right", "Turn right without stopping", "Turn left without stopping"],
     "Where a NO TURN ON RED sign is posted, you may not turn on red even after stopping."),
    ("Where may you turn right on a red light in most states?", "After a full stop, if no sign forbids it and the way is clear",
     ["Only when a police officer waves you on", "Never; you must always wait for green", "Without stopping, if you signal"],
     "In most states you may turn right on red after a complete stop and yielding, unless a sign says NO TURN ON RED."),
    ("What does a ONE WAY sign with an arrow tell you?", "Traffic moves only in the direction of the arrow",
     ["Two lanes merge ahead", "Only one car may cross at a time", "Turn around at the end of the road"],
     "On a one-way street all lanes go in the arrow’s direction."),
    ("What does a white rectangular sign reading SPEED LIMIT 55 mean?", "55 mph is the maximum legal speed in good conditions",
     ["55 mph is the minimum speed", "55 mph is required at all times", "55 mph is a speed suggested for trucks"],
     "The posted limit is the fastest you may go in ideal conditions. In bad weather you must go slower."),
    ("Can you be ticketed for driving at the speed limit?", "Yes, if conditions make that speed unsafe",
     ["No, the limit is always legal", "Only if you are under 18", "Only on Interstate highways"],
     "The basic speed law says never drive faster than is safe for conditions, even if you are under the posted limit."),
    ("What does a DO NOT PASS sign mean?", "Do not pass other vehicles from here on",
     ["Do not stop here", "Do not change lanes to the right", "Do not let anyone pass you"],
     "DO NOT PASS marks a section where passing is not allowed; a PASS WITH CARE sign marks the end of it."),
    ("What does a PASS WITH CARE sign mean?", "The no-passing zone has ended; pass only when it is safe",
     ["Passing is not allowed", "You must pass slow vehicles", "Only motorcycles may pass"],
     "PASS WITH CARE marks the end of a no-passing zone."),
    ("What does a KEEP RIGHT sign tell you?", "Keep to the right of the island or median ahead",
     ["Turn right at the next corner", "Use the right lane only on Sundays", "Right lane is closed ahead"],
     "KEEP RIGHT signs are placed at medians, islands and obstructions."),
    ("A sign over your lane shows a left arrow and the word ONLY. What does it mean?", "Vehicles in this lane must turn left",
     ["Vehicles in this lane may not turn left", "This lane ends ahead", "Left turns are allowed only at night"],
     "Lane-use signs and arrows tell you which way vehicles in that lane must go."),
    ("What does a sign with two curved arrows in opposite directions over a center lane mean?", "The center lane is a shared left-turn lane for both directions",
     ["The center lane is for passing", "The center lane is for buses only", "U-turns are required"],
     "A two-way left-turn lane may be used only to begin or finish a left turn, never for passing or travel."),
    ("What is a railroad crossbuck?", "A white X-shaped sign at a railroad crossing",
     ["A yellow round sign before a crossing", "An orange detour sign", "A green sign for train stations"],
     "The crossbuck marks the crossing itself. Treat it like a yield sign: look, listen, and stop if a train is coming."),
    ("What does a crossbuck with a plaque showing the number 2 mean?", "There is more than one track, so watch for a second train",
     ["Only two cars may cross at once", "The crossing is two miles ahead", "Trains pass twice a day"],
     "The number plaque tells you how many tracks there are. One train can hide another."),
    ("What does an HOV 2+ sign mean?", "The lane is for vehicles carrying at least two people",
     ["The lane is for vehicles with two axles", "Only two vehicles may use the lane", "Drive at 2 mph over the limit"],
     "High-occupancy vehicle (HOV) lanes are for buses, carpools and other vehicles with the posted number of people."),
    ("What does a white diamond painted in a lane mean?", "The lane is a special lane, such as an HOV or bus lane",
     ["The lane is closed", "A warning of a sharp curve", "A place to stop for pedestrians"],
     "White diamonds mark reserved lanes such as HOV lanes."),
    ("Which sign forbids parking?", "A P inside a red circle with a slash",
     ["A blue square with a white P", "A green sign with a P and an arrow", "A yellow diamond with a P"],
     "A red circle and slash over the letter P means no parking."),
    ("A DO NOT ENTER sign faces you at the end of a ramp. What should you do?", "Do not drive onto the ramp",
     ["Enter slowly with your hazard lights on", "Enter only if no cars are coming", "Honk and enter"],
     "DO NOT ENTER means you would be going the wrong way. Find another route."),
    ("What does a SLOWER TRAFFIC KEEP RIGHT sign mean?", "Drivers who are slower than the traffic around them must use the right lane",
     ["All traffic must stay in the right lane", "Trucks must use the left lane", "The right lane is for passing"],
     "On multi-lane roads, keep right unless you are passing. The left lane is for passing."),
    ("A white sign says RIGHT LANE MUST TURN RIGHT. You are in the right lane but want to go straight. What should you do?",
     "Move to another lane well before the intersection",
     ["Go straight from the right lane", "Stop and wait for a gap at the corner", "Turn right, then make a U-turn"],
     "Lane-use signs are regulatory. Plan ahead and change lanes early."),
    ("What does a sign showing a truck inside a red circle with a slash mean?", "Trucks are not allowed on this road",
     ["Truck stop ahead", "Trucks must use the right lane", "Watch for trucks entering"], "Red circle and slash: the vehicle shown is not allowed."),
    ("What does a sign with a walking person inside a red circle with a slash mean?", "Pedestrians may not cross here",
     ["Pedestrian crossing ahead", "Pedestrians have the right of way", "School crossing ahead"],
     "It forbids walking across at that spot. The yellow pedestrian sign (a diamond) warns of a crossing ahead."),
    ("What does the word STOP painted on the pavement before an intersection mean?", "A stop sign or signal is ahead",
     ["The road is closed ahead", "A no-passing zone begins", "Parking is not allowed"], "Pavement words repeat the message of a sign ahead."),
    ("What do you do at a stop sign where a crossing guard waves you through?", "Follow the guard’s directions",
     ["Ignore the guard and stop for three seconds", "Speed up to clear the crosswalk", "Turn around"],
     "Directions from a police officer, crossing guard or flagger come before signs and signals."),
    ("Which comes first when a police officer directs traffic at a working signal?", "The officer’s directions",
     ["The traffic light", "The stop sign", "The painted lane arrows"], "Always obey an officer directing traffic, even if the signal says something different."),
    ("You stop at a stop sign but bushes block your view. What should you do next?", "Creep forward slowly until you can see, then go when it is clear",
     ["Go at once because you already stopped", "Back up and use another road", "Honk and drive through quickly"],
     "After the full stop, edge forward carefully until you can see cross traffic."),
    ("What is a rolling stop?", "Slowing at a stop sign without stopping completely",
     ["Stopping before the stop line", "Stopping twice at one sign", "Stopping on a hill with the parking brake"],
     "A rolling stop is illegal. Your wheels must stop turning."),
    ("At a yield sign, who must you yield to?", "Vehicles and pedestrians on the road you are entering",
     ["Only vehicles on your left", "Only school buses", "No one, if you signal"], "Yield means let traffic and pedestrians on the cross road or in the crosswalk go first."),
    ("What does a MINIMUM SPEED 40 sign mean on a freeway?", "Do not drive below 40 mph when conditions are good",
     ["Do not drive above 40 mph", "Trucks must drive 40 mph", "40 mph is required in fog"], "Driving very slowly on a fast road can also be dangerous."),
]
REG_TF = [
    "a stop sign has [eight|six|five|four] sides",
    "a yield sign is a [downward-pointing triangle|diamond|pennant|circle]",
    "you must stop completely at a stop sign [even when no one is coming|only when another car is coming|only during the day|only if a pedestrian is waiting]",
    "at a yield sign you must stop [only if traffic or pedestrians are coming|every time, for three seconds|only at night|only if you are turning left]",
    "most regulatory signs are [white|yellow|orange|brown] with black letters",
    "a red circle with a slash means the action shown is [not allowed|recommended|allowed only at night|allowed only for trucks]",
    "where NO TURN ON RED is posted, you must wait for [the green light|a gap in traffic|a pedestrian to cross|a horn from behind] before turning",
    "in most states you may turn right on red [after a complete stop|without stopping|only with a green arrow|only after midnight] unless a sign forbids it",
    "the posted speed limit is the [highest|lowest|average|suggested] legal speed in good conditions",
    "a WRONG WAY sign means you are [driving against traffic|on a toll road|in a school zone|near a railroad]",
    "a DO NOT ENTER sign is [red and white|green and white|yellow and black|blue and white]",
    "a ONE WAY sign shows [the only direction traffic may go|that only one car may pass at a time|that one lane is closed|the way to the nearest exit]",
    "at a four-way stop, the vehicle that [stopped first|is largest|is fastest|is turning left] goes first",
    "when two cars stop together at a four-way stop, the driver on the left yields to the driver on the [right|left|road with more lanes|bigger vehicle]",
    "a railroad crossbuck should be treated like a [yield sign|speed limit sign|warning sign that may be ignored|guide sign]",
    "an HOV lane is for vehicles carrying [at least the posted number of people|heavy loads|only one person|hazardous materials]",
    "a two-way left-turn lane may be used [only to begin or finish a left turn|for passing slow traffic|as a travel lane|for parking]",
    "a police officer’s directions come [before|after|only after|instead of] traffic lights and signs",
    "a KEEP RIGHT sign is placed at [a median or traffic island|a railroad crossing|a school zone|a rest area]",
    "lane-use arrows on a sign are [rules you must follow|only suggestions|for trucks only|for night driving]",
    "a PASS WITH CARE sign marks [the end of a no-passing zone|the start of a no-passing zone|a school zone|a passing lane for trucks]",
    "when there is no stop line, you stop [before the crosswalk|in the crosswalk|after the crosswalk|in the intersection]",
    "on a multi-lane road, slower drivers should keep [right|left|in the center|on the shoulder]",
    "a MINIMUM SPEED sign gives the [lowest|highest|average|night] legal speed in good conditions",
    "a number plaque on a crossbuck tells you [how many tracks there are|the train speed|the train schedule|the distance to the station]",
    "a rolling stop at a stop sign is [illegal|legal at night|legal when no one is coming|legal for motorcycles]",
    "the only sign with eight sides is the [stop|yield|school|railroad] sign",
    "an ALL WAY plaque under a stop sign means [traffic from every direction must stop|only you must stop|trucks need not stop|stopping is optional]",
    "red is used on signs for [stopping and actions that are not allowed|work zones|school zones|services such as gas]",
    "a DO NOT PASS sign means passing is not allowed [from that point on|only at night|only for trucks|only on bridges]",
    "a sign with a truck in a red circle and slash means [trucks are not allowed|a truck stop is ahead|trucks must keep right|trucks may enter]",
    "a lane marked with a left arrow and ONLY is for vehicles that [turn left|go straight|turn right|park]",
    "the yield sign is the only sign shaped like a [downward-pointing triangle|diamond|octagon|pentagon]",
    "after stopping at a stop sign with a blocked view, you should [creep forward until you can see|go at once|back up|honk and go]",
    "a white sign reading RIGHT LANE MUST TURN RIGHT is a [regulatory|warning|guide|work zone] sign",
    "a speed limit sign does not allow you to drive at that speed when [conditions are poor|the road is dry|traffic is light|it is daytime]",
    "a red sign that says WRONG WAY is usually placed at [freeway exit ramps|school crossings|rest areas|parking lots]",
    "a DO NOT ENTER sign is a red circle with a [white horizontal bar|black X|yellow arrow|green dot]",
    "a sign showing a U-shaped arrow with a red circle and slash means [no U-turns|U-turn lane ahead|U-turns allowed|road curves back]",
    "the speed limit on a road with no posted sign is set by [state law|the driver|the car’s owner manual|the weather]",
]

# ---------------------------------------------------------------- warning signs
WARN_QA = [
    ("What do most warning signs look like?", "Yellow diamonds with black letters or symbols",
     ["White rectangles with black letters", "Red octagons with white letters", "Green rectangles with white letters"],
     "Warning signs are usually yellow diamonds. They warn you of a hazard or a change in the road ahead."),
    ("What should you usually do when you see a warning sign?", "Slow down and get ready to react to the hazard",
     ["Speed up to get past the hazard", "Stop and wait for a police officer", "Turn on your high beams"],
     "Warning signs give you time to slow down and prepare."),
    ("A curve sign has a yellow plaque reading 30 MPH. What is it?", "An advisory speed for the curve",
     ["The legal speed limit for the whole road", "The minimum speed in the curve", "The speed for trucks only"],
     "The advisory speed is the safe speed for the curve in good conditions. Slow down before you enter the curve."),
    ("When should you slow down for a curve?", "Before you enter the curve",
     ["In the middle of the curve", "After the curve ends", "Only if another car is coming"],
     "Brake before the curve, then keep a steady speed through it. Braking hard in a curve can make you skid."),
    ("What does a MERGE sign warn you about?", "Traffic from another lane will join your lane ahead",
     ["The road is closed ahead", "You must exit the freeway", "A railroad crossing is ahead"],
     "Be ready to adjust your speed so merging traffic can enter safely."),
    ("What is the difference between a MERGE sign and an ADDED LANE sign?", "With an added lane, the new lane continues beside you and no merge is needed",
     ["They mean the same thing", "An added lane means your lane ends", "An added lane means a toll lane starts"],
     "MERGE: two lanes become one. ADDED LANE: another lane joins and both lanes continue."),
    ("A sign shows two lines coming together on the right side. What does it mean?", "The right lane ends, so drivers in it must merge left",
     ["A new lane is added on the right", "The road becomes one-way", "A side road joins from the right"],
     "When your lane ends, signal and merge into the next lane when it is safe."),
    ("What does a DIVIDED HIGHWAY ENDS sign mean?", "The median ends and traffic will travel in both directions without a divider",
     ["A divided highway begins", "The road becomes one-way", "Two highways cross"],
     "Keep to the right; oncoming traffic is no longer separated from you."),
    ("What does a TWO-WAY TRAFFIC sign mean?", "You are leaving a one-way road and traffic now comes toward you",
     ["You may use both lanes in your direction", "Traffic must stop both ways", "Two lanes merge into one"],
     "Keep right and watch for oncoming vehicles."),
    ("What does the SIGNAL AHEAD sign warn you about?", "A traffic light that may be hard to see ahead",
     ["A railroad signal ahead", "A school crossing guard ahead", "A broken traffic light"],
     "Be ready to stop if the light is red."),
    ("What does a yellow sign with a stop sign symbol and an arrow mean?", "A stop sign is ahead",
     ["Stop now", "A stop sign was removed", "Stop only on weekends"], "STOP AHEAD gives you time to slow down for a stop sign you cannot yet see."),
    ("What does a round yellow sign with an X and two R’s mean?", "A railroad crossing is ahead",
     ["A rest area is ahead", "A road repair zone is ahead", "Right turns are not allowed"],
     "The round railroad advance warning sign is placed before a crossing. Slow down, look and listen."),
    ("What should you do when you see a SLIPPERY WHEN WET sign on a rainy day?", "Slow down and avoid sudden braking or turning",
     ["Speed up to get through quickly", "Stop on the shoulder until it dries", "Turn on your high beams"],
     "Increase your following distance and slow down; wet roads can make you skid."),
    ("What does a sign with a black truck on a slope mean?", "A steep downhill grade is ahead",
     ["Trucks are not allowed", "A truck stop is ahead", "A runaway truck ramp is closed"],
     "Check your brakes, slow down, and use a lower gear on long downgrades."),
    ("What does a LOW CLEARANCE 12′-6″ sign mean?", "The bridge or overpass ahead is 12 feet 6 inches high",
     ["The road is 12 feet 6 inches wide", "Stay 12 feet 6 inches behind trucks", "The speed limit is 12 mph"],
     "If your vehicle is taller than the posted height, find another route."),
    ("What does a NARROW BRIDGE sign mean?", "The bridge ahead is narrower than the road",
     ["The bridge is closed", "Only trucks may cross the bridge", "The bridge has a toll"],
     "Slow down and make sure there is room before you meet oncoming traffic on the bridge."),
    ("What does a pennant-shaped yellow sign on the left side of the road mean?", "The start of a no-passing zone",
     ["The end of a no-passing zone", "A school zone", "A merge area"], "The NO PASSING ZONE pennant is the only sign with that shape."),
    ("On which side of the road is the NO PASSING ZONE pennant placed?", "The left side",
     ["The right side", "Over the center of the road", "On the pavement"], "It is placed on the left so you see it where you would pull out to pass."),
    ("What does a crossroad sign (a plus sign) mean?", "Another road crosses the road ahead",
     ["A hospital is ahead", "The road ends ahead", "Four lanes merge"], "Watch for traffic entering from the left and right."),
    ("What does a T-intersection sign mean?", "The road ends ahead and you must turn left or right",
     ["Traffic must stop both ways", "A side road joins from the right", "A toll booth is ahead"], "Slow down and be ready to stop and turn."),
    ("What does a ROUNDABOUT AHEAD sign warn you about?", "A circular intersection where traffic moves counterclockwise",
     ["A U-turn area", "A traffic circle where you go clockwise", "A dead end"], "In a roundabout you drive counterclockwise and yield to traffic already in the circle."),
    ("What does a yellow DEAD END sign mean?", "The road does not go through",
     ["The road is closed for repairs", "There is a cemetery ahead", "The speed limit drops"], "A dead-end road has no exit; you will have to turn around."),
    ("What does a pedestrian crossing sign mean?", "People may be crossing the road ahead",
     ["Pedestrians may not cross here", "A school bus stop is ahead", "Sidewalk ends"], "Slow down and be ready to stop for pedestrians in the crosswalk."),
    ("Which color are school zone, pedestrian and bicycle warning signs?", "Fluorescent yellow-green",
     ["Orange", "Brown", "Blue"], "The bright yellow-green color is used for school, pedestrian and bicycle signs."),
    ("What does a WINDING ROAD sign mean?", "There are several curves ahead",
     ["The road ahead is slippery", "The road ahead narrows", "A detour is ahead"], "Slow down and stay in your lane through the series of curves."),
    ("What does a REVERSE CURVE sign mean?", "The road curves one way and then the other",
     ["The road ends", "You must turn around", "A lane is added"], "Slow down before the first curve."),
    ("What does a sharp turn sign (an arrow bent at a right angle) mean?", "The road makes a very sharp turn",
     ["Right turns are not allowed", "A one-way street begins", "A detour to the right"], "A sharp turn needs a much lower speed than a curve."),
    ("Why do warning signs use symbols instead of words?", "Symbols can be understood quickly from far away",
     ["Symbols are cheaper to print", "Words are not allowed on yellow signs", "Symbols are only for trucks"],
     "Symbols are read faster than words and by drivers who speak other languages."),
    ("What does a sign showing a deer mean?", "Deer often cross the road in this area",
     ["A zoo is ahead", "Hunting is allowed here", "Deer crossing is not allowed"], "Slow down, especially at dawn and dusk, and watch for animals."),
    ("You see a BUMP sign. What should you do?", "Slow down so you do not lose control",
     ["Speed up to get over it", "Stop and turn around", "Move into the oncoming lane"], "A bump or dip can upset your car at speed."),
    ("What does a SOFT SHOULDER sign warn you about?", "The edge of the road is soft dirt and you could get stuck",
     ["The road ahead is slippery", "A rest area is ahead", "The shoulder is for bicycles"], "Avoid driving onto the shoulder unless you must."),
    ("What does a sign with an arrow pointing up and an arrow pointing down mean?", "Two-way traffic ahead",
     ["Merge ahead", "Divided highway ahead", "One lane road"], "The arrows show traffic going in both directions."),
]
WARN_TF = [
    "most warning signs are [yellow diamonds|white rectangles|red octagons|blue squares]",
    "an advisory speed plaque gives [a safe speed for the curve|the new legal speed limit|the minimum speed|the speed for trucks only]",
    "you should slow down [before entering|in the middle of|after leaving|only at the end of] a curve",
    "a MERGE sign means [traffic will join your lane|your lane continues with a new lane beside it|the road ends|a detour begins]",
    "an ADDED LANE sign means [no merge is needed|your lane ends|traffic must stop|the road narrows]",
    "the NO PASSING ZONE sign is shaped like a [pennant|diamond|circle|octagon]",
    "the NO PASSING ZONE pennant is on the [left|right|center|top] side of the road",
    "the round yellow railroad sign warns that [a crossing is ahead|the tracks are here|a train station is near|trains are not running]",
    "in a roundabout in the United States you drive [counterclockwise|clockwise|in either direction|in the center lane only]",
    "in a roundabout you yield to traffic [already in the circle|entering behind you|on your right only|leaving the circle]",
    "a LOW CLEARANCE sign gives the [height|width|length|weight limit] of a bridge or overpass",
    "a SIGNAL AHEAD sign warns of [a traffic light|a railroad gate|a police checkpoint|a school bus stop] ahead",
    "a DIVIDED HIGHWAY ENDS sign means [oncoming traffic is no longer separated by a median|a median begins|the road becomes one-way|the highway ends at a stop]",
    "school, pedestrian and bicycle signs are [fluorescent yellow-green|orange|brown|blue]",
    "on a road with a SLIPPERY WHEN WET sign, you should avoid [sudden braking|using your wipers|low beams|signaling] in rain",
    "a truck on a slope warns of [a steep downgrade|a truck stop|no trucks|a weigh station]",
    "a T-intersection sign means [the road ends and you must turn|a side road joins|traffic must merge|a toll booth is ahead]",
    "a REVERSE CURVE sign shows the road curving [one way and then the other|in a full circle|only to the right|around a median]",
    "deer are most active at [dawn and dusk|noon|midnight only|any time but winter]",
    "a NARROW BRIDGE sign means the bridge is [narrower than the road|closed|for trucks only|a toll bridge]",
    "a yellow DEAD END sign means the road [does not go through|has a lower speed limit|ends at a freeway|is one-way]",
    "a TWO-WAY TRAFFIC sign means [oncoming vehicles share the road|both lanes go your way|a lane is closed|traffic must stop]",
    "a STOP AHEAD sign warns of [a stop sign you cannot yet see|a flagger|a railroad|a closed road]",
    "a crossroad warning sign looks like a [plus sign|letter T|letter Y|circle]",
    "a WINDING ROAD sign warns of [several curves|a single sharp turn|a hill|a bridge]",
    "warning signs warn of [a hazard or change ahead|a law you must obey|services nearby|parks nearby]",
    "a sharp turn sign shows an arrow bent at [a right angle|a gentle curve|a circle|a zigzag]",
    "a LANE ENDS sign means drivers in the ending lane must [merge into the next lane|stop|turn around|use the shoulder]",
    "a yellow sign with a bicycle means [bicyclists may be on or crossing the road|bicycles are not allowed|a bike shop is ahead|bike racing is allowed]",
    "a SOFT SHOULDER sign means the edge of the road is [soft and you could get stuck|a bike lane|for parking|for passing]",
    "a Y-intersection sign means the road [divides into two roads|ends|curves sharply|crosses a railroad]",
    "a side road sign shows another road joining from [the side|straight ahead|above|behind]",
    "an advisory speed is set for [good conditions|rain|snow|nighttime]",
    "when a curve sign has a 25 MPH plaque, you should be at that speed [before|halfway into|after|at the end of] the curve",
    "a sign with an arrow up and an arrow down means [two-way traffic|merge|divided highway|added lane]",
]

# ---------------------------------------------------------------- guide, school and work zone signs
GUIDE_QA = [
    ("What color are work zone signs?", "Orange", ["Yellow", "Blue", "Brown"], "Orange signs mark temporary work zones and construction."),
    ("Why should you slow down in a work zone?", "Workers, equipment and lane changes may be close to traffic",
     ["Work zones have smoother pavement", "Police never patrol work zones", "Work zone signs are only suggestions"],
     "Many work zone crashes are rear-end crashes. Slow down, keep extra space and watch for workers."),
    ("In many states, what happens to traffic fines in a work zone when workers are present?", "They are higher, often doubled",
     ["They are cancelled", "They are halved", "They only apply to trucks"], "Many states double fines in work zones when workers are present."),
    ("What should you do when a flagger holds up a STOP paddle?", "Stop and wait until the flagger lets you go",
     ["Slow down and keep going", "Go around the flagger", "Honk and wait"], "A flagger’s directions must be followed like a stop sign or signal."),
    ("What does a flagger’s SLOW paddle mean?", "Slow down and proceed carefully",
     ["Stop and wait", "Speed up and clear the area", "Turn around"], "SLOW means go ahead at a lower speed, watching for workers."),
    ("What does a DETOUR sign mean?", "The road is closed and you must follow an alternate route",
     ["The road is open only to trucks", "A rest area is ahead", "The speed limit is lower"], "Follow the detour signs until you are back on your route."),
    ("What does an END ROAD WORK sign mean?", "You have left the work zone",
     ["The road ends ahead", "Workers are starting ahead", "The detour begins"], "You may resume normal speed when it is safe and legal."),
    ("What do orange cones and barrels in a lane tell you?", "The lane is closed and you should move over",
     ["The lane is for buses only", "The lane is open to faster traffic", "The lane is for emergency stops"], "Follow the cones and merge early and smoothly."),
    ("What does a flashing arrow board in a work zone mean?", "A lane is closed ahead and you should move in the direction of the arrow",
     ["Speed up to pass the work zone", "Exit the highway now", "The road is closed in both directions"], "Merge early in the direction the arrow points."),
    ("What color are signs for motorist services such as gas, food and lodging?", "Blue", ["Green", "Brown", "Yellow"], "Blue signs show services."),
    ("What color are signs that give directions and distances?", "Green", ["Blue", "Brown", "White"], "Green guide signs show destinations, exits and distances."),
    ("What color are signs for parks and recreation areas?", "Brown", ["Green", "Blue", "Orange"], "Brown signs point to parks, campgrounds and historic sites."),
    ("What does a blue sign with a white H mean?", "A hospital is nearby", ["A hotel is nearby", "A heliport is ahead", "A highway begins"], "The H sign points the way to a hospital."),
    ("What do Interstate highways with odd numbers (like I-95) usually run?", "North and south", ["East and west", "In a circle around a city", "Only in one state"],
     "Odd-numbered Interstates run north–south; even-numbered ones run east–west."),
    ("What do Interstate highways with even numbers (like I-80) usually run?", "East and west", ["North and south", "Around a city", "Inside one city"],
     "Even-numbered Interstates run east–west."),
    ("A three-digit Interstate number that starts with an even digit, such as I-495, usually means what?", "A loop or beltway around a city",
     ["A spur that ends in the city", "A toll road", "A highway that leaves the state"], "An even first digit usually means a loop around a city; an odd first digit usually means a spur into it."),
    ("What are mile markers used for?", "To show your location along a highway",
     ["To show the speed limit", "To mark rest areas", "To show the distance to the next city"], "Mile markers help you tell 911 or a tow service exactly where you are."),
    ("What does the orange triangle with a red border on the back of a tractor mean?", "A slow-moving vehicle going 25 mph or less",
     ["An emergency vehicle", "A vehicle carrying explosives", "A school bus"], "Slow down early when you see the slow-moving vehicle emblem."),
    ("What does a fluorescent yellow-green pentagon sign with two children mean?", "A school zone or school crossing",
     ["A playground is closed", "Children may not cross", "A day care is for sale"], "The five-sided sign is used only for schools."),
    ("When must you obey a SCHOOL SPEED LIMIT 20 WHEN FLASHING sign?", "When the yellow lights are flashing",
     ["Only on weekends", "Only in the summer", "At all hours, every day"], "The lower limit applies while the beacons flash."),
    ("What should you do when a school crossing guard is in the road?", "Stop and wait until the guard and children are out of the road",
     ["Drive around the guard slowly", "Honk to make them hurry", "Keep going if the light is green"], "Always obey crossing guards."),
    ("What does a blue sign with a wheelchair symbol mean in a parking lot?", "The space is for people with a disability placard or plate",
     ["The space is for short-term parking", "The space is for electric cars", "The space is for delivery trucks"],
     "Parking there without a valid placard or plate can bring a large fine."),
    ("What does a green sign reading EXIT 24 tell you?", "The number of the next exit",
     ["The speed limit at the exit", "The miles to the end of the highway", "The number of lanes"], "Exit numbers in most states match the nearest mile marker."),
    ("What does a ONE LANE ROAD AHEAD sign mean?", "Traffic from both directions will share one lane",
     ["The road becomes one-way", "Only trucks may continue", "The road is closed"], "Follow the flagger or signal and wait for your turn."),
    ("What should you do when you see a BE PREPARED TO STOP sign?", "Slow down and be ready to stop for stopped traffic",
     ["Speed up to pass slow vehicles", "Pull onto the shoulder", "Turn on your hazard lights and keep your speed"], "Traffic may be stopped ahead in the work zone."),
    ("In a work zone with no workers present, should you still obey the posted work zone speed?", "Yes, unless signs say it applies only when workers are present",
     ["No, never", "Only if a police officer is there", "Only at night"], "Lane shifts, rough pavement and equipment can still make the work zone dangerous."),
    ("Who has the right of way on a road where workers are directing traffic?", "The flagger’s directions must be followed",
     ["The first car to arrive", "Vehicles going straight", "Larger vehicles"], "Flaggers control traffic through the work zone."),
    ("What do brown signs with a tent or picnic table mean?", "Recreation facilities such as camping or picnic areas",
     ["Truck parking", "Hotels", "Emergency shelters"], "Brown signs point to recreation."),
    ("What does a green sign reading Springfield 3 MILES tell you?", "Springfield is 3 miles ahead", ["The speed limit is 3 mph", "Exit 3 is closed", "Springfield is 3 exits behind"],
     "Destination signs show the direction and distance to cities."),
]
GUIDE_TF = [
    "work zone signs are [orange|brown|blue|green]",
    "in many states, fines are [doubled|halved|cancelled|unchanged] in work zones when workers are present",
    "you must obey a flagger’s STOP paddle [like a stop sign|only if a police officer is there|only at night|only if you are a truck]",
    "blue signs show [services such as gas and food|parks and campgrounds|directions to cities|work zones]",
    "brown signs point to [parks and recreation areas|hospitals|exits|detours]",
    "green signs show [directions and distances|road work|school zones|parking rules]",
    "odd-numbered Interstates usually run [north and south|east and west|in a loop|only inside one state]",
    "even-numbered Interstates usually run [east and west|north and south|in a loop|only inside one state]",
    "the slow-moving vehicle emblem is [an orange triangle with a red border|a yellow diamond|a red octagon|a blue square]",
    "a vehicle with the slow-moving vehicle emblem travels at [25 mph or less|45 mph or more|exactly 35 mph|any speed]",
    "the school sign has [five|eight|three|four] sides",
    "school speed limits often apply when [beacons are flashing or children are present|it is the weekend|school is closed for summer|it is after dark]",
    "you must obey a school crossing guard [at all times|only if a light is red|only in the morning|only if children are present]",
    "mile markers help you [report your location|find the speed limit|find a rest area|count exits]",
    "orange cones in a lane mean [the lane is closed|the lane is for passing|the lane is faster|the lane is for buses]",
    "when a lane closes ahead, you should merge [early and smoothly|at the last cone|onto the shoulder|without signaling]",
    "an END ROAD WORK sign means you are [leaving the work zone|entering the work zone|at a detour|on a closed road]",
    "a DETOUR sign sends you [on another route around a closed road|onto the shoulder|into the oncoming lane|to a rest area]",
    "accessible parking spaces need [a valid disability placard or plate|a short stay|a passenger|an electric car]",
    "in most states, exit numbers match [nearby mile markers|the number of exits from the border|the speed limit|the road’s age]",
    "a flagger’s SLOW paddle means [proceed carefully|stop|turn around|speed up]",
    "rear-end crashes are [common|impossible|rare because traffic is slow|only caused by trucks] in work zones",
    "a three-digit Interstate whose first digit is even usually [loops around a city|ends inside a city|is a toll road|crosses many states]",
    "a blue sign with a white H means [a hospital|a hotel|a heliport|a highway patrol office] is nearby",
    "a flashing arrow board in a work zone tells you to [move into another lane|speed up|stop|turn around]",
    "a BE PREPARED TO STOP sign means [traffic may be stopped ahead|you must stop at the sign|a stop sign is broken|the road ends]",
    "a ONE LANE ROAD AHEAD sign means traffic from both directions will [share one lane|use the shoulder|stop for an hour|merge right]",
    "a green destination sign shows [the direction and distance to a city|a park|a service area|a speed limit]",
    "in a work zone you should keep [more|less|the same|no] following distance than usual",
    "work zone speed limits [still apply when signs say so, even with no workers in sight|never apply at night|are only suggestions|apply to trucks only]",
    "the five-sided pentagon sign is used for [school zones and crossings|railroad crossings|work zones|parks]",
    "workers in a work zone usually wear [high-visibility vests|dark clothing|police uniforms|no special clothing]",
]

# ---------------------------------------------------------------- signals and markings
MARK_QA = [
    ("What do yellow center lines separate?", "Traffic moving in opposite directions",
     ["Traffic moving in the same direction", "The road from the shoulder", "Bicycles from cars"], "Yellow lines divide traffic going opposite ways; white lines divide lanes going the same way."),
    ("What do white lane lines separate?", "Lanes of traffic moving in the same direction",
     ["Traffic moving in opposite directions", "The left shoulder from the road", "Two-way left-turn lanes"], "White lines separate lanes going the same way and mark the right edge of the road."),
    ("What does a broken white line between lanes mean?", "You may change lanes when it is safe",
     ["You may not change lanes", "The lane ends ahead", "Passing is not allowed"], "Broken lines allow crossing; solid lines discourage or forbid it."),
    ("What does a solid white line between lanes mean?", "Lane changes are discouraged (or forbidden where posted)",
     ["You may pass freely", "Oncoming traffic is in the next lane", "The lane is for buses"], "Stay in your lane unless you must change for safety."),
    ("What does a double solid yellow line in the center of the road mean?", "No passing from either direction",
     ["Passing is allowed from both sides", "Passing is allowed only on the right", "The road is one-way"], "You may cross it only to turn left into a driveway or road, where allowed."),
    ("There is a solid yellow line on your side and a broken yellow line on the other side. May you pass?", "No, you may not pass",
     ["Yes, whenever the road is clear", "Yes, but only on hills", "Only if you honk first"], "The line nearest you decides. A solid line on your side means no passing for you."),
    ("There is a broken yellow line on your side and a solid yellow line on the other side. May you pass?", "Yes, when it is safe",
     ["No, never", "Only at night", "Only if the other car signals"], "The broken line on your side allows passing when it is safe; drivers on the other side may not pass."),
    ("What does a solid white line at the right edge of the road mark?", "The edge of the road (the shoulder)",
     ["A bike lane that cars may use", "A no-passing zone", "A parking space"], "Edge lines help you see the road at night and in bad weather."),
    ("What does a solid yellow line at the left edge of a divided highway mark?", "The left edge of the road",
     ["A passing lane", "A bus lane", "A merging area"], "On divided highways a yellow edge line is on your left and a white edge line on your right."),
    ("What does a center lane marked with solid yellow lines outside and broken yellow lines inside mean?", "It is a shared center left-turn lane",
     ["It is a passing lane for both directions", "It is a bus lane", "It is a no-stopping zone"], "Use it only to start or finish a left turn."),
    ("What does a wide white line across your lane at an intersection mean?", "It is a stop line; stop behind it when required",
     ["It is a crosswalk", "It marks a speed bump", "It marks the end of a lane"], "Stop behind the stop line at a stop sign or red light."),
    ("What do two parallel white lines (or white stripes) across a road at a corner usually mark?", "A crosswalk",
     ["A railroad crossing", "A school bus stop", "A parking area"], "Yield to pedestrians in crosswalks, marked or unmarked."),
    ("Is there a crosswalk at an intersection with no painted lines?", "Yes, most intersections have unmarked crosswalks",
     ["No, only painted crosswalks count", "Only near schools", "Only when a light is present"], "In most states every intersection has crosswalks, even when they are not painted."),
    ("What does RR painted on the pavement with an X mean?", "A railroad crossing is ahead",
     ["Right lane only", "Rest area ahead", "Road repair"], "The RR marking warns of a crossing ahead."),
    ("What does a steady red light mean?", "Stop and wait behind the stop line",
     ["Slow down and go with caution", "Stop only if traffic is coming", "Go if the intersection is clear"], "Stop completely. A right turn after stopping may be allowed unless a sign forbids it."),
    ("What does a flashing red light mean?", "Stop completely, then go when it is safe, as at a stop sign",
     ["Slow down and go with caution", "The light is about to turn green", "Stop and wait until it turns green"], "A flashing red light is treated like a stop sign."),
    ("What does a steady yellow light mean?", "The light is about to turn red; stop if you can do so safely",
     ["Speed up to beat the red light", "Go; the light has just turned green", "Stop and wait for one minute"], "Do not speed up. If you are too close to stop safely, continue carefully."),
    ("What does a flashing yellow light mean?", "Slow down and proceed with caution",
     ["Stop completely, then go", "The road is closed", "Speed up"], "Watch for cross traffic and pedestrians."),
    ("The light turns green, but cars are still in the intersection. What should you do?", "Wait until the intersection is clear before you go",
     ["Go at once because you have a green light", "Honk to make them move", "Drive around them on the shoulder"], "A green light does not take away the duty to yield to vehicles and pedestrians already in the intersection."),
    ("What does a green arrow mean?", "You may move in the direction of the arrow; the turn is protected",
     ["You must yield to oncoming traffic", "You may not turn", "Stop, then turn"], "Oncoming traffic has a red light during a green arrow."),
    ("What does a flashing yellow left arrow mean?", "You may turn left after yielding to oncoming traffic and pedestrians",
     ["You may turn left without yielding", "Left turns are not allowed", "Stop and wait for the green arrow"], "The turn is permitted but not protected."),
    ("What does a red arrow mean?", "You may not turn in the direction of the arrow until it changes",
     ["You may turn after stopping", "Slow down and turn", "The lane is closed"], "Wait until the arrow turns green."),
    ("A traffic light is dark because of a power outage. What should you do?", "Treat the intersection as a four-way stop",
     ["Go through without stopping", "Turn around", "Honk and continue"], "When signals are out, stop and take turns as at an all-way stop."),
    ("What does a red X over a lane on an overhead lane-control signal mean?", "You may not drive in that lane",
     ["The lane is for turning left", "The lane is open", "Slow down in that lane"], "A green arrow means the lane is open; a red X means it is closed."),
    ("What does a yellow X over a lane mean on a lane-control signal?", "Get ready to leave the lane; it will soon close",
     ["The lane is open to all traffic", "The lane is a shared turn lane", "Stop in the lane"], "Move out of the lane safely."),
    ("What does a pedestrian signal showing a steady raised hand mean?", "Pedestrians must not start crossing",
     ["Pedestrians may cross", "Drivers must stop", "The signal is broken"], "Drivers still must yield to pedestrians who are already crossing."),
    ("What does a flashing raised hand on a pedestrian signal mean?", "Pedestrians should not start crossing; those already crossing should finish",
     ["Pedestrians may start crossing", "Drivers may not turn", "The light will stay green"], "It is the countdown to the steady hand."),
    ("What does a pedestrian signal showing a walking person mean?", "Pedestrians may start crossing",
     ["Pedestrians must stop", "Only bicycles may cross", "Drivers have the right of way"], "Drivers turning across the crosswalk must yield to people walking."),
    ("What does a shark-teeth line (a row of white triangles) across a lane mean?", "Yield line: yield where the triangles point at you",
     ["Speed bumps ahead", "Bus stop", "No parking"], "Yield lines are often used at roundabouts and mid-block crossings."),
    ("What do arrows painted in a lane tell you?", "Which way vehicles in that lane must go",
     ["The direction to the nearest exit", "That the lane is closed", "Where to park"], "Lane arrows are rules; a left-arrow lane is for left turns."),
    ("What does a bicycle symbol painted in a lane with a solid white line mean?", "It is a bike lane; do not drive in it except to turn or park where allowed",
     ["Bicycles must ride in the center lane", "Cars may use it to pass", "It is a parking lane"], "Check the bike lane before you turn right."),
    ("What does a curb painted red usually mean?", "No stopping, standing or parking",
     ["Short-term parking", "Loading only", "Parking for people with disabilities"], "Curb colors differ between states; red almost always means no stopping."),
]
MARK_TF = [
    "yellow lines separate traffic going in [opposite directions|the same direction|parking lanes|bus lanes]",
    "white lines separate lanes going in [the same direction|opposite directions|a parking lot only|bike lanes only]",
    "a broken line means you may cross it [when it is safe|never|only at night|only to park]",
    "a double solid yellow line means no passing for [either direction|only one direction|trucks only|night only]",
    "when the solid yellow line is on your side, you [may not pass|may pass|must pass|must stop]",
    "a flashing red light means [stop, then go when it is safe|slow down without stopping|the road is closed|go faster]",
    "a flashing yellow light means [slow down and proceed with caution|stop and wait for green|the road is closed|speed up]",
    "a steady yellow light warns that the light will soon be [red|green|flashing|dark]",
    "a green arrow gives you [a protected turn|a turn only after yielding to oncoming traffic|a stop|no turn]",
    "a flashing yellow arrow means you may turn [only after yielding|with oncoming traffic stopped|without looking|only to the right]",
    "a dark traffic light should be treated as [an all-way stop|a green light|a yield sign|a flashing yellow]",
    "on a green light you must still yield to [vehicles and people already in the intersection|no one|only buses|only trucks]",
    "a red X on a lane-control signal means the lane is [closed|open|for turning|for buses]",
    "a green arrow pointing down on a lane-control signal means the lane is [open|closed|closing soon|for emergencies]",
    "most intersections have crosswalks [even without painted lines|only when painted|only near schools|only with signals]",
    "a stop line shows [where to stop|a speed bump|a parking space|a bike lane]",
    "a shared center left-turn lane may be used only to [turn left|pass|travel|park]",
    "a white edge line marks the [right edge of the road|center of the road|left edge of a divided highway|passing lane]",
    "on a divided highway the [yellow|white|orange|blue] edge line is on your left",
    "a walking-person signal lets pedestrians [start crossing|wait|run|turn]",
    "a flashing raised hand means pedestrians should [not start crossing|start crossing|stop in the middle|run]",
    "a white diamond painted in a lane marks [a special lane such as an HOV lane|a closed lane|a bike lane|a parking lane]",
    "a red curb usually means [no stopping or parking|loading only|short-term parking|disabled parking]",
    "a row of white triangles across a lane marks [a yield line|a parking area|a bike lane|a speed bump]",
    "you may cross a double yellow line to [turn left into a driveway|pass a slow car|avoid waiting|park on the left]",
    "lane arrows painted on the road show [which way vehicles in that lane must go|where to park|the nearest exit|the speed limit]",
    "a solid white line between lanes means lane changes are [discouraged|encouraged|required|only for trucks]",
    "the yellow line closest to you decides whether [you may pass|you may park|you may turn right|you may stop]",
    "when signals are dark, drivers should [stop and take turns|go without stopping|honk and go|follow the fastest car]",
    "a steady red arrow means you may not [turn in that direction|stop|go straight on green|use your lights]",
    "RR painted on the road warns of [a railroad crossing ahead|a rest area|a right lane|road repair]",
    "you may not drive in a bike lane except to [turn or park where allowed|pass|speed up|avoid traffic]",
]

MARK_TF += [
    "a steady red light means you must stop [behind the stop line|in the crosswalk|in the intersection|only if traffic is coming]",
    "if you are already in the intersection when the light turns yellow, you should [continue through carefully|stop in the intersection|back up|speed up a lot]",
    "speeding up to beat a yellow light is [dangerous and can be illegal|always legal|required|safe at night]",
    "a green light means [go if the way is clear|go without looking|stop|yield to cars behind you]",
    "when turning left on a steady green ball, you must yield to [oncoming traffic|traffic behind you|parked cars|no one]",
    "a protected left turn is shown by [a green arrow|a flashing red light|a steady green ball|a yellow X]",
    "the countdown numbers on a pedestrian signal show [seconds left to finish crossing|minutes until green|the speed limit|the lane number]",
    "a yellow X on a lane-control signal means [leave the lane soon|the lane is open|the lane is for buses|speed up]",
    "a white arrow pointing two ways on a lane-control signal marks a [shared center left-turn lane|closed lane|bus lane|bike lane]",
    "white stripes painted across a road at a corner usually mark [a crosswalk|a parking zone|a speed bump|a bus stop]",
    "a stop line is [white|yellow|orange|blue]",
    "yellow lines are always on the [left|right|top|outside] side of your lane when you drive the right way",
    "if you see a yellow line on your right side, you are driving [the wrong way|correctly|on a ramp|in a bike lane]",
    "a solid yellow line next to a broken one allows passing only for drivers on the [broken|solid|left|right] side",
    "transit and HOV lanes are often marked with [a white diamond|a yellow X|a red curb|an orange cone]",
    "a broken white line at the side of a lane can show [a lane that is about to end or exit|a no-passing zone|a crosswalk|a parking lane]",
    "dotted lines through an intersection guide you [through the turn|to a parking area|to the shoulder|to a bus stop]",
    "a blue curb or blue lines usually mark parking for [people with disabilities|buses|deliveries|police]",
    "a yellow curb usually marks a [loading zone|disabled parking spot|crosswalk|bike lane]",
    "a green curb usually means [limited-time parking|no parking at any time|fire lane|bus stop]",
    "a white curb usually means [stopping only long enough to pick up or drop off passengers|all-day parking|no stopping at any time|loading trucks only]",
    "an arrow made of yellow lights on the back of a truck tells you to [move into the lane the arrow points to|speed up|stop|turn around]",
]
MARK_QA += [
    ("You are approaching a green light that has been green for a long time. What should you expect?", "It may soon turn yellow, so be ready to stop",
     ["It will stay green for several more minutes", "It will turn red without a yellow light", "It will start flashing green"], "A stale green light may change soon. Look for a pedestrian countdown as a clue."),
    ("While you wait at a red light, an ambulance with flashing lights comes up behind you. What should you do?", "Pull to the right if you can do so safely, even if it means moving slightly",
     ["Stay in place no matter what", "Run the red light at full speed", "Turn off your engine"], "Help emergency vehicles get through, but never put others in danger."),
    ("A pedestrian is still in the crosswalk when your light turns green. What do you do?", "Wait for the pedestrian to finish crossing",
     ["Go because your light is green", "Honk so the pedestrian hurries", "Drive around the pedestrian"], "Pedestrians already in the crosswalk have the right of way."),
    ("What does a white line separating a bike lane from your lane become just before an intersection?", "A broken line, where you merge into the bike lane to turn right",
     ["A double line, so you may never cross", "A yellow line", "A row of triangles"], "In many states you enter the bike lane near the corner to turn right, after checking for bicyclists."),
    ("Can you stop in a crosswalk when traffic ahead backs up?", "No, stop before the crosswalk and keep it clear",
     ["Yes, if the light is green", "Yes, if no one is walking", "Only on weekends"], "Do not block crosswalks or intersections; wait until there is room on the other side."),
    ("Why should you not enter an intersection if you cannot get all the way through?", "You could block cross traffic when the light changes (gridlock)",
     ["Because the light will turn green faster", "Because the road may be slippery", "Because it uses more fuel"], "Wait behind the stop line until there is room for your car beyond the intersection."),
    ("What do flashing yellow lights on a sign above the road usually mean?", "Watch for a hazard, such as a school zone or a signal about to change",
     ["The road is closed", "Speed up", "Stop and wait"], "Flashing beacons draw attention to the sign they are on."),
    ("What is a pedestrian hybrid beacon (HAWK)?", "A signal at a crosswalk that is dark until a pedestrian pushes the button",
     ["A bird crossing warning", "A railroad signal", "A camera that tickets speeders"], "When its red lights turn on, you must stop; when they flash red, stop and go only if the crosswalk is clear."),
    ("At a ramp meter, a light shows green for one car at a time. What do you do?", "Wait at the line and go one car per green light",
     ["Drive past it if the freeway is clear", "Go with the car in front of you", "Stop on the freeway"], "Ramp meters space out cars entering the freeway."),
    ("What does a yellow line on your right side tell you?", "You are driving the wrong way",
     ["You are in the correct lane", "You are in a passing zone", "You are in a bike lane"], "Yellow lines are on your left. A yellow line on your right means you are against traffic."),
    ("What does a white arrow on the pavement that curves left mean in your lane?", "Your lane is for left turns",
     ["Your lane is for right turns", "Your lane is closing", "Make a U-turn ahead"], "Lane arrows are rules: follow the arrow in your lane."),
    ("Your lane has both a straight arrow and a right arrow. What may you do?", "Go straight or turn right",
     ["Only turn right", "Only go straight", "Turn left or right"], "A combined arrow lets you go in either direction shown."),
]
GUIDE_TF += [
    "a green sign with a white EXIT ONLY panel means the lane [will leave the highway|continues straight|is for trucks|is closed]",
    "if you miss your exit on a freeway you should [go on to the next exit|back up on the shoulder|make a U-turn|stop and wait]",
    "on the back of a farm tractor, a slow-moving vehicle emblem tells you to [slow down early|pass at once|honk|follow closely]",
    "a road work zone can begin [before you see any workers|only where cones start|only on weekdays|only at night]",
    "a temporary orange sign has [the same force|less force|no force|only advisory force] as a permanent sign",
    "when a flagger is present, the flagger’s directions [come before|come after|are equal to the posted speed for|replace only] the signs",
    "you should not change lanes [inside a work zone unless necessary|before a work zone|after a work zone|on any road]",
    "blue signs with a bed symbol show [lodging|a hospital|a rest area|a campground]",
    "school bus stop ahead signs are [yellow warning signs|orange work zone signs|brown signs|green guide signs]",
    "a sign showing children and a crosswalk line under them marks [the crosswalk itself|a playground|a day care|a bus stop]",
    "an exit number usually tells you [about how far the exit is from the state line|the exit’s speed limit|the number of lanes|the next city]",
    "a green sign with white letters and an arrow shows [the direction to a place|a law|a hazard|a work zone]",
    "a sign with a gas pump symbol is [blue|green|brown|orange]",
    "work zone flaggers may use [STOP and SLOW paddles|green flags only|only hand waves|no signals]",
    "a moving work zone is used for jobs like [line painting and mowing|bridge building|tunnel digging|repaving a whole city]",
]
GUIDE_QA += [
    ("You see a sign with a blue background and a bed symbol. What does it tell you?", "Lodging is available nearby",
     ["A hospital is nearby", "A rest area with beds", "A furniture store ahead"], "Blue service signs show gas, food, lodging and hospitals."),
    ("What does an EXIT ONLY panel on a green sign over your lane mean?", "Your lane will leave the highway at the exit",
     ["Your lane continues straight", "Exit is closed", "Only trucks may exit"], "If you do not want to exit, move to another lane early."),
    ("You are in a work zone and traffic is moving slowly. What is the biggest danger?", "Rear-end crashes from following too closely",
     ["Running out of gas", "Getting a flat tire from cones", "Hitting a deer"], "Keep extra space and watch the traffic ahead."),
    ("How should you pass a road crew truck with a flashing arrow board on the shoulder?", "Move over a lane if you can, or slow down",
     ["Speed up to pass quickly", "Honk and keep your speed", "Pass on the shoulder"], "Move-over laws in every state cover emergency vehicles, and many cover road crews and tow trucks too."),
    ("What does a sign showing a school bus and the words STOP AHEAD mean?", "A school bus stop is ahead",
     ["Buses may not stop here", "School is closed", "A school bus garage"], "Watch for stopped buses and children."),
    ("What does a sign with a picnic table symbol show?", "A picnic area", ["A restaurant", "A rest stop for trucks only", "A campground for RVs"],
     "Recreation symbols are on brown signs; service symbols on blue signs."),
    ("What do the words BEGIN WORK ZONE mean?", "You are entering an area where road work is being done",
     ["The road ends", "You may speed up", "Workers are on break"], "Slow down and pay full attention."),
    ("What should you do when you see an orange sign reading LEFT LANE CLOSED AHEAD?", "Merge right early when it is safe",
     ["Stay left until the last moment", "Stop in the left lane", "Use the shoulder to pass"], "Merging early and smoothly keeps traffic moving and safe."),
    ("You see a green sign: I-90 WEST, Chicago. What does it tell you?", "This road leads west toward Chicago on Interstate 90",
     ["Chicago is 90 miles west", "I-90 ends in Chicago", "Turn west in 90 feet"], "Route signs show the road number, direction and a destination."),
    ("What does a white rectangular sign with a black airplane symbol usually point to?", "An airport",
     ["A flying club", "An air show", "A no-fly zone"], "Guide signs also point to airports, train stations and other places."),
]
REG_TF += [
    "a stop sign with a 4-WAY plaque means [all four directions must stop|only four cars may stop|stop for four seconds|four lanes merge]",
    "at a stop sign you must yield to [pedestrians and cross traffic|no one after stopping|only buses|only trucks]",
    "a YIELD sign tells you to let [traffic on the other road|cars behind you|parked cars|your passengers] go first",
    "a NO LEFT TURN sign shows a left arrow with [a red circle and slash|a green circle|a yellow diamond|a blue square]",
    "a NO PARKING sign shows the letter P with [a red circle and slash|a green border|a blue background|a yellow diamond]",
    "the white crossbuck is placed [at the railroad crossing|a quarter mile before the crossing|at the train station|on the train]",
]
REG_QA += [
    ("A YIELD sign is posted where your ramp enters a freeway. What must you do?", "Adjust your speed to merge and yield to freeway traffic",
     ["Stop at the end of the ramp no matter what", "Speed up and force your way in", "Drive on the shoulder until there is a gap"],
     "Use the ramp to match traffic speed and find a gap. Freeway traffic has the right of way."),
    ("You are turning right on red after stopping. Who must you yield to?", "Pedestrians in the crosswalk and traffic with a green light",
     ["No one, because you stopped", "Only buses", "Only vehicles behind you"], "A right turn on red is allowed only when the way is clear."),
    ("May you turn left on red?", "In most states, only from a one-way street onto another one-way street, after stopping",
     ["Yes, from any street after stopping", "Never in any state", "Yes, without stopping"], "Rules differ by state; check your handbook. Many states allow it only from one-way onto one-way."),
    ("A DO NOT ENTER sign is posted at the end of a street you want to use. What does this usually mean?", "The street is one-way coming toward you",
     ["The street is closed for a party", "The street is private", "The street ends ahead"], "Find another way; you would be driving against traffic."),
    ("What should you do if you realize you are driving the wrong way on a freeway?", "Slow down, pull to the nearest shoulder, and stop safely",
     ["Speed up to reach the next exit", "Make a quick U-turn across the lanes", "Flash your lights and keep going"], "Get out of traffic as quickly and safely as you can."),
    ("What does a sign with an arrow and the word ONLY over the rightmost lane mean?", "That lane is for turning right only",
     ["That lane is for going straight", "That lane is for passing", "That lane is for buses"], "Lane-use control signs tell you what vehicles in each lane must do."),
]


# ---------------------------------------------------------------- special makers
def passing_line(R, lv):
    kind = R.choice(list(S.LINES))
    ok = S.can_pass(kind)
    a = "Yes, when the way ahead is clear" if ok else "No, passing is not allowed"
    w = ["No, passing is not allowed", "Yes, when the way ahead is clear", "Only if the truck signals you to pass", "Yes, but only on the right shoulder"]
    w = [x for x in w if x != a]
    rule = S.LINES[kind][0]
    return item(S.road_svg(kind) + "You are in the blue car behind a slow truck. The center has %s. May you pass on the left?" % rule, a, w,
                "Look at the yellow line closest to you. A broken line on your side allows passing when it is safe; a solid line on your side means no passing.")


def signal_q(R, lv):
    key, st, fl, nm, act = R.choice(S.SIGNALS)
    if R.random() < 0.6:
        w = [x[4] for x in S.SIGNALS if x[0] != key]
        w = D.near(R, w, act)
        return item(S.signal_svg(st, fl) + "The signal shows %s. What should you do?" % nm, act, w, act)
    w = [x[3] for x in S.SIGNALS if x[0] != key]
    R.shuffle(w)
    return item(S.signal_svg(st, fl) + "Which signal is this?", D.cap(nm), [D.cap(x) for x in w[:3]], "It is %s. %s" % (nm, act))


def ped_q(R, lv):
    key, nm, act = R.choice(S.PED)
    w = [x[2] for x in S.PED if x[0] != key] + ["Drivers may go through the crosswalk without slowing."]
    return item(S.ped_svg(key) + "A pedestrian signal shows %s. What does it mean?" % nm, act, w[:3], act)


ACT = {"wait": "Stop and wait until the light changes", "turn": "Stop completely, then turn when it is safe",
       "stopgo": "Stop completely, then go when it is safe", "go": "Go ahead, watching for anything in your way",
       "yield": "Yield to anyone in your way, then go when it is clear", "stopsafe": "Stop if you can do so safely",
       "slow": "Slow down and go with caution", "ped": "Wait for the pedestrian to finish crossing, then go"}
LIGHTS = {"a steady red light": "red", "a flashing red light": "fred", "a steady yellow light": "yel", "a flashing yellow light": "fyel",
          "a steady green light": "green", "a green left arrow": "garrow", "a flashing yellow left arrow": "fyarrow",
          "a red left arrow": "rarrow", "a dark signal (the power is out)": "dark"}
MOVES = {"go straight": "s", "turn right": "r", "turn left": "l"}
SITS = {"No one else is near.": "clear", "A pedestrian is crossing the street you want to enter.": "ped",
        "An oncoming car is about to go straight through.": "onc", "A car from the cross street is still in the intersection.": "stuck"}


def light_rule(L, m, s):
    if L in ("fred", "dark"):
        return "stopgo"
    if L == "red":
        return "turn" if m == "r" else "wait"
    if L == "yel":
        return "stopsafe"
    if L in ("garrow", "fyarrow", "rarrow") and m != "l":
        return None
    if L == "rarrow":
        return "wait"
    if s == "ped" and m in ("r", "l"):
        return "ped"
    if s == "stuck":
        return "yield"
    if L == "fyel":
        return "slow" if s == "clear" else "yield"
    if L == "fyarrow":
        return "yield" if s in ("onc", "ped") else "slow"
    if L == "garrow":
        return "go"
    if s == "onc" and m == "l":
        return "yield"
    return "go"


def signal_scene(R, lv):
    L = R.choice(list(LIGHTS))
    m = R.choice(list(MOVES))
    s = R.choice(list(SITS))
    k = light_rule(LIGHTS[L], MOVES[m], SITS[s])
    if not k:
        return None
    a = ACT[k]
    w = [v for x, v in ACT.items() if x != k]
    R.shuffle(w)
    why = {"stopgo": "A flashing red light or a dark signal works like a stop sign.", "wait": "You may not go on a steady red light or a red arrow.",
           "turn": "In most states you may turn right on red after a full stop unless a sign forbids it.",
           "stopsafe": "Yellow means red is coming; stop if you can do it safely, otherwise go through carefully.",
           "go": "You have the right of way, but still watch for anyone in your path.", "slow": "A flashing yellow light (or arrow with no one coming) means slow down and go with care.",
           "yield": "You must yield to oncoming traffic or anyone already in the intersection before you go.",
           "ped": "Pedestrians in the crosswalk you are turning across have the right of way."}[k]
    return item("You are at %s and want to %s. %s What should you do?" % (L, m, s), a, w[:3], why)


LANES = [("a broken white line", True, "Broken white lines separate lanes going the same way; you may change lanes when it is safe."),
         ("a solid white line", False, "A solid white line discourages lane changes; stay in your lane unless you must."),
         ("a double solid white line", False, "A double solid white line means lane changes are not allowed."),
         ("a solid white line next to a broken white line on your side", True, "The broken line on your side allows the change when it is safe."),
         ("a broken white line next to a solid white line on your side", False, "The solid line on your side means do not change lanes.")]


def lane_line(R, lv):
    txt, ok, why = R.choice(LANES)
    a = "Yes, when it is safe" if ok else "No, you should stay in your lane"
    w = ["Yes, when it is safe", "No, you should stay in your lane", "Only if you honk first", "Only after stopping"]
    return item("Two lanes going the same way are separated by %s. May you move into the other lane?" % txt, a, [x for x in w if x != a], why)


def yellow_turn(R, lv):
    kind = R.choice(list(S.LINES))
    act = R.choice(["pass a slow car", "turn left into a driveway"])
    if act == "turn left into a driveway":
        a = "Yes, when it is safe"
        why = "In most states you may cross yellow center lines (even solid ones) to turn left into a driveway or side road, but not to pass."
    else:
        a = "Yes, when it is safe" if S.can_pass(kind) else "No"
        why = "To pass, the yellow line on your side must be broken."
    w = ["Yes, when it is safe", "No", "Only at night", "Only if you are driving a motorcycle"]
    return item("The center of a two-lane road has %s. May you cross it to %s?" % (S.LINES[kind][0], act), a, [x for x in w if x != a], why)


ARROWS = {"a left arrow": "l", "a straight arrow": "s", "a right arrow": "r", "a straight-and-right arrow": "sr", "a straight-and-left arrow": "sl"}


def lane_arrow(R, lv):
    t = R.choice(list(ARROWS))
    m = R.choice(list(MOVES))
    ok = MOVES[m] in ARROWS[t]
    a = "Yes" if ok else "No, you must move to a lane that allows it"
    w = ["Yes", "No, you must move to a lane that allows it", "Only if no one is behind you", "Only if you signal first"]
    return item("The pavement in your lane shows %s at the intersection. You want to %s. May you do it from this lane?" % (t, m), a, [x for x in w if x != a],
                "Lane arrows are rules. Vehicles in the lane must go in a direction the arrow shows. Change lanes well before the intersection.")


REG_OWN = [(16, Q.meaning(REG)), (10, Q.action(REG)), (8, Q.name(REG)), (5, Q.group_of(ALL)), (12, Q.pick(REG, ALL, 6)),
           (4, Q.odd_kind(REG, ALL)), (8, Q.pair(REG)), (10, Q.speed), (6, Q.shape), (4, Q.color)]
WARN_OWN = [(16, Q.meaning(WARN)), (10, Q.action(WARN)), (8, Q.name(WARN)), (5, Q.group_of(ALL)), (12, Q.pick(WARN, ALL, 6)),
            (4, Q.odd_kind(WARN, ALL)), (8, Q.pair(WARN)), (6, Q.speed), (6, Q.shape), (4, Q.color)]
GUIDE_OWN = [(14, Q.meaning(GUIDE)), (9, Q.action(GUIDE)), (7, Q.name(GUIDE)), (5, Q.group_of(ALL)), (10, Q.pick(GUIDE, ALL, 8)),
             (5, Q.odd_kind(GUIDE, ALL)), (8, Q.pair(GUIDE, 8)), (4, Q.speed), (4, Q.shape), (6, Q.color)]
MARK_OWN = [(14, passing_line), (16, signal_q), (6, ped_q), (30, signal_scene), (8, lane_line), (10, yellow_turn), (6, lane_arrow)]

UNITS = [
    U("regulatory-signs", 1, "Regulatory Signs: Stop, Yield, Speed Limits and Turns", "Regulatory Signs",
      "DMV permit test practice on regulatory signs: stop, yield, do not enter, one way, speed limits, turn and lane rules, with 1000 questions and answers.",
      "Regulatory signs tell you the law", "Stop, yield, do not enter, wrong way, one way, speed limit, no turn, lane-use and railroad crossbuck signs.",
      "Regulatory signs: their shapes and colors, what each sign requires, and how to obey them",
      ["<b>Regulatory signs state the law.</b> Most are white rectangles with black letters. Red is used for STOP, YIELD, DO NOT ENTER and WRONG WAY.",
       "Learn the <b>shapes</b>: an octagon is always STOP, a downward triangle is always YIELD, and an X-shaped crossbuck marks a railroad crossing.",
       "A <b>red circle with a slash</b> means the action shown is not allowed. A <b>speed limit</b> is the highest legal speed in good conditions, not a target."],
      [("You stop at a four-way stop at the same time as a car on your right. Who goes first?", ["Both stopped at the same time", "The driver on the left yields to the driver on the right"], "The car on your right")],
      ["Rolling through a stop sign instead of stopping completely.", "Thinking you must always stop at a yield sign; stop only if traffic or pedestrians are coming.",
       "Turning on red where a NO TURN ON RED sign is posted."],
      [("What is the difference between a stop sign and a yield sign?", "At a stop sign you must always stop completely. At a yield sign you slow down and stop only if you must let traffic or pedestrians go first."),
       ("How many questions are on the DMV written test?", "It depends on the state. Most tests have between 20 and 50 multiple-choice questions, and you usually need about 80% correct to pass."),
       ("Are the signs the same in every state?", "Yes. All states follow the federal Manual on Uniform Traffic Control Devices (MUTCD), so shapes, colors and symbols are the same nationwide.")],
      dict(qa=REG_QA, tf=REG_TF, topic="regulatory signs"), REG_OWN),
    U("warning-signs", 2, "Warning Signs: Curves, Merges, Intersections and Hazards", "Warning Signs",
      "DMV permit test practice on warning signs: curves, merges, lane ends, intersections, railroad advance signs and other hazards, with 1000 questions and answers.",
      "Yellow diamonds warn of a hazard ahead", "Curve, merge, lane ends, divided highway, intersection, signal ahead, slippery road, hill and railroad warning signs.",
      "Warning signs: recognizing the symbols and adjusting speed and position for hazards ahead",
      ["<b>Warning signs are usually yellow diamonds.</b> They tell you what is ahead so you can slow down in time.",
       "Read the <b>symbol</b>: a curved arrow is a curve, two lines coming together is a merge or lane ending, a plus sign is a crossroad.",
       "A yellow <b>advisory speed plaque</b> under a curve sign gives a safe speed for the curve. Slow down <b>before</b> the curve, not in it."],
      [("A curve sign has a 25 MPH plaque and the speed limit is 45 mph. What speed is safe in the curve?", ["The plaque is the advisory speed for the curve"], "About 25 mph or less")],
      ["Mixing up MERGE (two lanes become one) and ADDED LANE (no merge needed).", "Braking hard in the middle of a curve instead of before it.",
       "Confusing the round railroad advance sign (crossing ahead) with the crossbuck (the crossing itself)."],
      [("Why are warning signs yellow?", "Yellow is easy to see and is reserved for warnings, so drivers know at once that something on the road ahead needs care."),
       ("Is an advisory speed the law?", "It is a warning, not the speed limit. But if you crash because you took a curve too fast, you can still be cited for driving too fast for conditions.")],
      dict(qa=WARN_QA, tf=WARN_TF, topic="warning signs"), WARN_OWN),
    U("guide-school-and-work-zone-signs", 3, "Guide, Service, School and Work Zone Signs", "Guide, School and Work Zone Signs",
      "DMV permit test practice on guide and service signs, route markers, school zone signs and orange work zone signs, with 1000 questions and answers.",
      "Orange means work zone, green means directions", "Route markers, exit and mile signs, blue service and brown recreation signs, school signs, flaggers and work zones.",
      "Guide, service, school zone and temporary work zone signs and devices",
      ["<b>Color tells you the job of a sign:</b> green for directions, blue for services, brown for recreation, orange for work zones, fluorescent yellow-green for schools and pedestrians.",
       "In a <b>work zone</b>, slow down, follow the flagger, merge early when a lane closes, and expect higher fines when workers are present.",
       "<b>Route numbers</b> give direction: odd-numbered Interstates run north–south, even-numbered ones east–west."],
      [("A flagger holds a SLOW paddle. What do you do?", ["SLOW means go ahead at a lower speed"], "Proceed slowly and watch for workers")],
      ["Thinking orange signs are suggestions; they carry the same force as other signs.", "Ignoring a work zone speed when no workers are visible.",
       "Mixing up blue (services) and brown (recreation) signs."],
      [("Why are work zone fines higher?", "Workers stand very close to traffic. Many states double fines when workers are present to make drivers slow down."),
       ("What should I do if I miss my exit?", "Go on to the next exit. Never back up or make a U-turn on a freeway.")],
      dict(qa=GUIDE_QA, tf=GUIDE_TF, topic="guide, school and work zone signs"), GUIDE_OWN),
    U("traffic-signals-and-pavement-markings", 4, "Traffic Signals and Pavement Markings", "Signals and Pavement Markings",
      "DMV permit test practice on traffic lights, arrows, pedestrian signals, lane-control signals and pavement markings, with 1000 questions and answers.",
      "Yellow lines split opposite traffic", "Steady and flashing lights, arrows, pedestrian signals, center lines, lane lines, crosswalks and stop lines.",
      "Traffic control signals and pavement markings: what each light and line requires",
      ["A <b>flashing red</b> light is a stop sign; a <b>flashing yellow</b> light means go with caution; a <b>steady yellow</b> warns that red is coming.",
       "<b>Yellow lines</b> separate traffic going opposite ways; <b>white lines</b> separate lanes going the same way.",
       "To decide whether you may pass, look at the yellow line <b>on your side</b>: broken means you may pass when it is safe, solid means no passing."],
      [("The center has a solid yellow line on your side and a broken line on the other. May you pass?", ["The line nearest you decides", "It is solid on your side"], "No")],
      ["Treating a flashing red light like a flashing yellow one.", "Speeding up on a yellow light.", "Going on a green light before the intersection is clear."],
      [("What should I do when a traffic light is out?", "Treat the intersection as an all-way stop: stop, then take turns."),
       ("Can I cross a double yellow line to turn left?", "In most states you may cross it to turn left into a driveway or side road when it is safe, but never to pass.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="signals and pavement markings"), MARK_OWN),
]
