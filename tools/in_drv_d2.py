# -*- coding: utf-8 -*-
"""Indian learner's licence (LL) test practice, part 2: rules of the road (drv.py in rules-of-the-road)."""
import drv
from sci_common import item
from us_dmv import near, cap
import au_drv_d2 as AU
import in_drv_q as Q

SUB = ["horn-prohibited", "sound-horn", "no-parking", "no-stopping", "parking", "hospital", "bus-stop"]

AU.VEH = ["a car", "a jeep", "a van", "a motorcycle", "a goods truck", "a cyclist", "a taxi", "an auto-rickshaw", "a bus", "a scooter"]


def U(*a, **k):
    return drv.U("in", *a, **k)


def yn(R, ok, yes, no, extra):
    a = yes if ok else no
    w = [x for x in [yes, no] + extra if x != a]
    return a, w[:3]


VEH = ["truck", "bus", "tractor", "car", "tempo", "bullock cart", "auto-rickshaw", "cyclist", "road roller", "motorcycle"]


# ================================================================ keeping left, overtaking and lanes
LANE_QA = [
    ("On which side of the road must you drive in India?", "On the left side", ["On the right side", "In the centre of the road", "On whichever side is less crowded"],
     "India drives on the left. Keep to the left so that faster traffic can pass on your right."),
    ("From which side should you normally overtake?", "From the right side", ["From the left side", "From whichever side has more space", "From the footpath side"],
     "Overtake on the right of the vehicle in front. Overtaking on the left is allowed only in special cases."),
    ("When may you overtake a vehicle on its left?", "When its driver has signalled a right turn and moved to the centre of the road",
     ["Whenever the left side is wider", "When you are in a hurry", "Whenever the vehicle in front is slow"],
     "If the vehicle ahead is turning right and has moved towards the centre, you may pass it on the left with care."),
    ("When is overtaking prohibited?", "When the road ahead is not clearly visible", ["When the road ahead is straight and clear", "On a wide highway with a broken centre line", "When the vehicle ahead signals you to pass and the road is clear"],
     "Never overtake near a bend, a hill top, a junction, a pedestrian crossing, or anywhere you cannot see far enough ahead."),
    ("What should you do when another vehicle is overtaking you?", "Keep to the left and do not increase your speed", ["Speed up so it cannot pass", "Move to the centre of the road", "Sound the horn continuously"],
     "Help the overtaking vehicle get past safely: keep left and do not speed up."),
    ("May you overtake a vehicle that is itself overtaking another vehicle?", "No, wait until it has finished", ["Yes, if you are faster", "Yes, on the left side", "Yes, if you sound the horn"],
     "Overtaking two vehicles at once leaves you on the wrong side of the road for too long."),
    ("May you overtake near a pedestrian crossing?", "No", ["Yes, if no one is crossing", "Yes, on the left side", "Yes, at night"],
     "A stopped vehicle can hide a pedestrian on the crossing."),
    ("Before changing lanes, what should you do?", "Check the mirrors and blind spot, and give an indicator signal",
     ["Sound the horn and move at once", "Slow down suddenly and then move", "Move first and signal afterwards"],
     "Mirror, signal, then move only when the lane is clear."),
    ("What should a slow vehicle do on a two-lane road?", "Keep as far to the left as is safe so others can pass", ["Drive in the centre to stop others from passing", "Drive on the footpath", "Stop every few minutes"],
     "Slow vehicles such as tractors and carts should keep to the left."),
    ("On a narrow hill road, which vehicle should give way when two vehicles cannot pass?", "The vehicle going downhill gives way to the vehicle going uphill",
     ["The vehicle going uphill gives way to the vehicle going downhill", "The smaller vehicle always gives way", "The vehicle that sounds its horn first goes first"],
     "A vehicle going uphill finds it harder to stop and start again, so the vehicle coming down gives way."),
    ("May you drive in reverse on a one-way road?", "No", ["Yes, for up to 100 metres", "Yes, if the road is empty", "Yes, at night only"],
     "Reversing on a one-way road puts you against the flow of traffic."),
    ("How should you drive on a one-way road?", "Only in the direction the traffic is allowed to go", ["In either direction if the road is empty", "Against the traffic for short distances", "Only in the centre lane"],
     "Driving against the flow on a one-way road is very dangerous and is an offence."),
    ("When may you make a U-turn?", "Where it is not prohibited and you can see clearly that it is safe", ["On any busy road, if you signal", "Where a U-Turn Prohibited sign is shown, if the road is empty", "On a bend or a hill top"],
     "Do not make a U-turn where it is prohibited, on a busy road, or where you cannot see oncoming traffic."),
    ("How should you position your vehicle before turning right?", "Move towards the centre of the road, after signalling", ["Keep to the far left", "Move onto the footpath", "Stop in the left lane and turn sharply"],
     "Signal right, move near the centre of the road (on your side), and give way to oncoming traffic before you turn."),
    ("How should you position your vehicle before turning left?", "Keep to the left side of the road, after signalling", ["Move to the centre of the road", "Move to the right lane", "Stop on the zebra crossing"],
     "Keep left both on the road you are leaving and on the road you are entering."),
    ("May you drive on the footpath to get past a traffic jam?", "No, never", ["Yes, if no one is walking", "Yes, on a two-wheeler", "Yes, for a short distance"],
     "Footpaths are only for pedestrians."),
    ("May a motor vehicle use a cycle track?", "No, cycle tracks are only for cyclists", ["Yes, if it is empty", "Yes, two-wheelers only", "Yes, during the day"],
     "Stay off cycle tracks; they keep cyclists safe."),
    ("You want to overtake a vehicle. What must you check first?", "That the road ahead is clear and you can get back safely", ["That your horn works", "That the vehicle ahead is slower than 20 km/h", "That your headlights are on"],
     "Overtake only when you can see a long, clear stretch of road and can return to your side without cutting in."),
]
LANE_TF = [
    "in India vehicles drive on the [left|right|centre|footpath] side of the road",
    "you should normally overtake from the [right|left|footpath|shoulder] side",
    "when you are being overtaken, you should [not increase your speed|speed up|move to the centre|brake suddenly]",
    "overtaking is prohibited when the road ahead is [not clearly visible|wide and straight|empty|marked with a broken line]",
    "on a narrow hill road, the vehicle going [downhill|uphill|faster|smaller] gives way",
    "driving in reverse on a one-way road is [not allowed|allowed|recommended|required]",
    "before changing lanes you should check the [mirrors and blind spot|horn|fuel level|speedometer only]",
    "before turning right you should move towards the [centre of the road|left kerb|footpath|shoulder]",
    "before turning left you should keep to the [left side|centre|right lane|footpath]",
    "a slow vehicle should keep as far to the [left|right|centre|middle] as is safe",
    "overtaking near a [bend or hill top|straight empty road|wide highway|broken centre line] is dangerous and prohibited",
    "footpaths are meant for [pedestrians|two-wheelers|parked cars|auto-rickshaws]",
    "cycle tracks are meant for [cyclists|motorcycles|cars|buses]",
    "you may overtake on the left when the vehicle ahead has signalled a [right turn|left turn|stop|U-turn] and moved to the centre",
    "you must not overtake a vehicle that is itself [overtaking|parked|turning left into a gate|waiting at a light]",
    ("a U-turn is not allowed where a U-Turn Prohibited sign is shown", "a U-turn is always allowed if you signal first"),
    ("you should give an indicator signal before changing lanes", "you need to signal only after you have changed lanes"),
]

OVT = [("on a straight road with a broken white centre line and a long clear view", True), ("on a bend where you cannot see oncoming traffic", False),
       ("just before the top of a hill", False), ("where there is a continuous yellow centre line", False), ("at a road junction", False),
       ("near a zebra crossing where a car has stopped", False), ("approaching a railway level crossing", False), ("on a narrow bridge", False),
       ("on a wide divided highway where the right lane is clear", True), ("in thick fog, where you can see only 30 metres ahead", False),
       ("where an Overtaking Prohibited sign is shown", False), ("after a Restriction Ends sign, on a clear straight road", True),
       ("while it is itself overtaking a bullock cart", False), ("near a school where children are crossing", False), ("at a toll plaza", False),
       ("on a long straight with a broken white line and no oncoming traffic in sight", True), ("on a ghat road just before a blind bend", False),
       ("in the dark on an unlit road where you cannot see oncoming vehicles clearly", False)]


def overtake(R, lv):
    where, ok = R.choice(OVT)
    v = R.choice(VEH)
    a = "Yes, from the right, if it is safe" if ok else "No, wait until it is safe and allowed"
    w = [x for x in ["Yes, from the right, if it is safe", "No, wait until it is safe and allowed", "Yes, from the left, where there is more space",
                     "Yes, if you sound the horn and flash your lights"] if x != a]
    return item("You are behind a slow %s %s. May you overtake?" % (v, where), a, w,
                "Overtake only from the right, where you can see the road ahead is clear and no sign or line forbids it. Never overtake near bends, hill tops, "
                "junctions, pedestrian crossings, level crossings or bridges.")


LEFT = [("has signalled a right turn and moved to the centre of the road", True), ("is driving slowly in the centre of the road with no signal", False),
        ("is stopped at a red light", False), ("is moving slowly in the right part of a single lane", False),
        ("is waiting in the centre of the road with its right indicator on, to turn into a lane", True)]


def pass_left(R, lv):
    s, ok = R.choice(LEFT)
    v = R.choice(["truck", "bus", "car", "tempo", "jeep"])
    a, w = yn(R, ok, "Yes, with care", "No", ["Only if you sound the horn", "Only on a motorcycle"])
    return item("The %s in front of you %s. May you pass it on its left?" % (v, s), a, w,
                "You may pass on the left only when the driver ahead has signalled a right turn and moved towards the centre of the road to turn.")


HILL = [("You are going downhill on a narrow ghat road. A loaded truck is coming uphill and there is no room to pass.", "Stop at a wide place and let the truck come up"),
        ("You are driving uphill on a narrow ghat road. A bus is coming down and there is no room to pass.", "Keep going carefully; the bus coming down should give way to you"),
        ("You are going downhill on a long ghat road and your brakes are getting hot.", "Use a lower gear and stop in a safe place to let the brakes cool"),
        ("You are driving up a steep hill road behind a slow lorry.", "Stay well behind it in a low gear until it is safe to overtake"),
        ("You are on a hill road and must stop on the slope.", "Use the handbrake and leave the vehicle in gear, turning the wheels towards the side of the road"),
        ("You come to a blind hairpin bend on a hill road.", "Slow down, keep left and sound the horn")]


def hill(R, lv):
    s, a = R.choice(HILL)
    w = near(R, [x[1] for x in HILL if x[1] != a] + ["Switch off the engine and coast down in neutral", "Speed up to get past the narrow part first"], a)
    return item("%s What should you do?" % s, a, w,
                "On hill roads the vehicle going downhill gives way to the vehicle going uphill. Use low gears, never coast in neutral, and warn traffic at blind bends.")


UTURN = [("on a busy main road with heavy traffic", False), ("where a U-Turn Prohibited sign is shown", False), ("on a bend where you cannot see far ahead", False),
         ("at a gap in the median where U-turns are allowed, with a clear view", True), ("on a quiet road with a clear view and no sign against it", True),
         ("on a one-way road", False), ("just below the top of a hill", False), ("at a junction where a traffic police officer allows it", True),
         ("across a continuous yellow centre line", False), ("on a flyover", False), ("in the middle of a crowded market road", False)]


def uturn(R, lv):
    w_, ok = R.choice(UTURN)
    v = R.choice(["car", "motorcycle", "scooter", "jeep"])
    a, w = yn(R, ok, "Yes, when it is safe", "No", ["Only if you use the hazard lights", "Only at night"])
    return item("You are on a %s. May you make a U-turn %s?" % (v, w_), a, w,
                "Make a U-turn only where it is allowed, where you have a clear view of traffic from both sides, and never on busy roads, bends or hill tops.")


# ================================================================ junctions, roundabouts and right of way
JUNC_QA = [
    ("At a junction with no signs, signals or police, to whom must you give way?", "To traffic approaching from your right", ["To traffic approaching from your left", "To no one if you arrive first", "Only to buses"],
     "The rule in India: give way to all traffic approaching the junction from your right, unless you are on a main road."),
    ("You are joining a main road from a side road. Who has priority?", "Vehicles already on the main road", ["You, because you were waiting", "Vehicles turning right into the side road", "Whoever is bigger"],
     "Traffic on a main road has priority over vehicles coming out of a side road."),
    ("What should you do when you approach a junction?", "Slow down and make sure it is safe before entering", ["Speed up to cross quickly", "Sound the horn and go straight through", "Switch on the hazard lights"],
     "Slow down near junctions, bends and crossings, and enter only when it is safe."),
    ("At a roundabout, which traffic has priority?", "Traffic already on the roundabout, coming from your right", ["Traffic entering from your left", "The vehicle that sounds its horn first", "Two-wheelers"],
     "Give way to vehicles already going round the roundabout."),
    ("Which way do vehicles go round a roundabout in India?", "Clockwise", ["Anticlockwise", "Either way", "Whichever way is shorter"],
     "Because India drives on the left, traffic goes clockwise round a roundabout."),
    ("An ambulance with its siren on is behind you. What should you do?", "Move to the left and give it free passage", ["Speed up and keep ahead of it", "Stop suddenly in your lane", "Follow it closely to get through the traffic"],
     "You must give way to ambulances and fire service vehicles. Not doing so is an offence under the Motor Vehicles Act."),
    ("Which vehicles must always be given free passage?", "Ambulances and fire service vehicles", ["Taxis and buses", "Trucks and tractors", "Government cars without sirens"],
     "Give way to emergency vehicles on duty with sirens or flashing lights."),
    ("What does the Motor Vehicles Act say a driver must do at an unguarded railway crossing?", "Stop, and have someone walk to the crossing to check that no train is coming",
     ["Sound the horn and cross quickly", "Cross at full speed without stopping", "Wait for the railway staff to open the gates"],
     "Section 131 says the driver must stop, and the conductor, cleaner or another person must walk up to the crossing and make sure no train is approaching."),
    ("When turning at a junction, whom must you give way to?", "Pedestrians crossing the road you are turning into", ["No one, if your light is green", "Only other cars", "Only traffic police"],
     "Pedestrians crossing the road you enter have priority over turning vehicles."),
    ("You are at a junction and the traffic ahead is jammed. What should you do?", "Wait before the junction until there is room on the other side",
     ["Move into the junction and wait there", "Sound the horn until the traffic moves", "Drive onto the footpath to get round"],
     "Do not enter a junction if you cannot leave it; you would block the cross traffic."),
    ("What should you do at a STOP sign at a junction?", "Stop completely and go only when the road is clear", ["Slow down and keep going", "Sound the horn and drive through", "Stop only if a vehicle is coming"],
     "STOP means a full stop, every time."),
    ("You hear a fire engine siren but cannot see it. What should you do?", "Look around, slow down and be ready to give way", ["Ignore it until it is right behind you", "Speed up to clear the junction", "Stop in the middle of the junction"],
     "Find where the emergency vehicle is coming from and move out of its way safely."),
    ("When you come out of a gate, lane or petrol pump onto a road, whom must you give way to?", "Pedestrians on the footpath and vehicles on the road",
     ["No one, because you are moving slowly", "Only to buses", "Only to vehicles coming from the left"],
     "Vehicles entering a road from a gate or premises must give way to everyone already on the road and footpath."),
    ("A school bus has stopped to let children off. What should you do?", "Slow down and watch for children crossing", ["Sound the horn and pass quickly", "Overtake it on the left", "Speed up before the children get off"],
     "Children may run across the road from behind a bus."),
    ("A procession or a group of people is walking on the road. What should you do?", "Slow down and pass with care, or wait", ["Sound the horn continuously", "Drive through at normal speed", "Overtake them on the footpath"],
     "Be patient with pedestrians on the road, especially in villages and at festivals."),
]
JUNC_TF = [
    "at a junction with no signs or signals you give way to traffic from your [right|left|rear|front]",
    "vehicles on a [main road|side road|footpath|cycle track] have priority over vehicles coming out of a side road",
    "traffic goes round a roundabout in India in a [clockwise|anticlockwise|straight|zigzag] direction",
    "at a roundabout you give way to traffic already on it, coming from your [right|left|rear|front]",
    "ambulances and [fire service vehicles|taxis|buses|trucks] must always be given free passage",
    "when an ambulance with a siren comes behind you, you should move to the [left|right|centre|footpath]",
    "not giving way to an emergency vehicle is an [offence|act of courtesy only|accepted habit|option]",
    "at an unguarded railway crossing, someone should [walk up and check for trains|sound the horn and cross|switch off the lights|wait for gates]",
    "turning vehicles must give way to [pedestrians crossing the road they enter|parked cars|nobody|trucks only]",
    "you should not enter a junction if you cannot [leave it on the other side|see the traffic light|hear the horn|find parking]",
    "near a stopped school bus you should watch for [children crossing|loose gravel|falling rocks|railway gates]",
    "vehicles coming out of a gate or petrol pump must give way to [traffic on the road|no one|parked vehicles|traffic lights]",
    "you should slow down when approaching a [junction|straight empty road|wide flyover|clear highway]",
    ("a roundabout gives priority to vehicles already going round it", "a roundabout gives priority to vehicles entering from the left"),
    ("you must stop completely at a STOP sign even when the road looks empty", "you may roll through a STOP sign if the road looks empty"),
]

EMERG = [("An ambulance with its siren on is behind you on a two-lane road.", "Move to the left and slow down or stop to let it pass"),
         ("A fire engine with its siren on is coming towards a junction where your light is green.", "Give way and let the fire engine go through first"),
         ("An ambulance with its siren on is behind you, and you are waiting at a red light.", "Move to the left only if you can do it safely, without causing danger"),
         ("An ambulance has passed you with its siren on.", "Do not follow it closely to get through the traffic"),
         ("You hear a siren but cannot tell where it is coming from.", "Slow down, look around and be ready to give way"),
         ("An ambulance with flashing lights is stopped on the road at a crash.", "Slow down and pass carefully, leaving room for the crew")]


def emergency(R, lv):
    s, a = R.choice(EMERG)
    v = R.choice(["car", "motorcycle", "auto-rickshaw", "scooter", "van", "jeep"])
    w = near(R, [x[1] for x in EMERG if x[1] != a] + ["Speed up to stay in front of it", "Stop in your lane exactly where you are", "Sound the horn to warn the ambulance"], a)
    return item("You are driving a %s. %s What should you do?" % (v, s), a, w,
                "Give free passage to ambulances and fire service vehicles, but do it safely. Do not follow an emergency vehicle closely.")


RAILQ = [("a bus", "the conductor"), ("a truck", "the cleaner"), ("a car", "a passenger (or the driver, if alone, after stopping)"),
         ("a school van", "the attendant"), ("a tractor", "a helper"), ("a jeep", "a passenger")]


def rail131(R, lv):
    v, who = R.choice(RAILQ)
    form = R.randrange(2)
    if form == 0:
        a = "Stop, and have %s walk up and check that no train is coming" % who
        w = ["Cross quickly while sounding the horn", "Cross slowly without stopping", "Wait until a gate is built"]
        return item("You are driving %s and come to an unguarded railway level crossing. What does the law say you must do?" % v, cap(a), w,
                    "Section 131 of the Motor Vehicles Act: stop the vehicle and have the conductor, cleaner, attendant or another person walk up to the crossing "
                    "and make sure no train is approaching from either side.")
    st = R.choice([("The gate is closed.", "Stop and wait until the gate is fully open"), ("The gate is open and no train is near.", "Cross in a low gear without stopping on the tracks"),
                   ("A train has passed and the gate is still closed.", "Wait; another train may be coming"), ("The gate keeper signals you to stop.", "Stop and follow the gate keeper's signal")])
    w = near(R, ["Stop and wait until the gate is fully open", "Cross in a low gear without stopping on the tracks", "Wait; another train may be coming",
                 "Stop and follow the gate keeper's signal", "Drive around the gate", "Change gear on the tracks"], st[1], avoid=[st[1]])
    return item("You are driving %s at a guarded railway crossing. %s What should you do?" % (v, st[0]), st[1], w,
                "Never try to beat a train or go round a closed gate. Cross without stopping or changing gear on the tracks.")


EXIT = [("coming out of a petrol pump onto the road", "Give way to pedestrians on the footpath and to all traffic on the road"),
        ("reversing out of a gate onto a street", "Give way to pedestrians on the footpath and to all traffic on the road"),
        ("pulling out from the side of the road after parking", "Check mirrors, signal right and wait for a safe gap"),
        ("joining a main road from a side road", "Give way to traffic on the main road"),
        ("turning into a side road where a pedestrian is crossing", "Give way to the pedestrian")]


def exits(R, lv):
    s, a = R.choice(EXIT)
    who = R.choice(["A woman is walking along the footpath.", "A cyclist is coming along the road.", "The road looks clear.", "A bus is coming from your right.",
                    "Two children are walking past.", "An auto-rickshaw is coming from your left."])
    w = near(R, [x[1] for x in EXIT if x[1] != a] + ["Go first, because you were there first", "Sound the horn and go"], a)
    return item("You are %s. %s What is the rule?" % (s, who), a, w,
                "Vehicles entering a road from a gate, petrol pump or parking place give way to pedestrians and to all traffic already on the road.")


# ================================================================ speed, following distance and braking
SPEED_QA = [
    ("Who sets the speed limits on roads in India?", "The central and state governments, shown by signs", ["Each driver, according to the vehicle", "The vehicle manufacturer", "The insurance company"],
     "Speed limits are notified by the government for each type of road and vehicle, and shown on signs."),
    ("What is a speed limit?", "The highest speed allowed in good conditions", ["The speed you must always drive at", "The lowest speed allowed", "The average speed of traffic"],
     "Drive slower than the limit when the road, weather or traffic make it unsafe."),
    ("When should you drive slower than the speed limit?", "In rain, fog, heavy traffic, at night and near schools", ["Only when police are present", "Only on national highways", "Never; the limit is the right speed"],
     "Adjust your speed to the conditions so you can always stop in time."),
    ("What is a safe following distance?", "A gap that lets you stop safely if the vehicle in front stops suddenly", ["One metre from the vehicle in front", "Close enough to read the number plate of the vehicle two places ahead", "As close as possible to stop others cutting in"],
     "Keep a gap of at least 3 seconds in good conditions, and more in rain, at night or on a bad road."),
    ("How should your following distance change in rain?", "It should be larger", ["It should be smaller", "It should stay the same", "It does not matter"],
     "Wet roads need a longer distance to stop."),
    ("What happens to your stopping distance when your speed doubles?", "The braking distance becomes about four times as long", ["It stays the same", "It becomes half as long", "It becomes about twice as long"],
     "Braking distance grows with the square of the speed."),
    ("What is the total stopping distance?", "Reaction distance plus braking distance", ["Only the braking distance", "Only the reaction distance", "The distance to the next junction"],
     "You keep moving while you react, and then while you brake."),
    ("What is reaction distance?", "The distance you travel before you start to brake", ["The distance you travel while braking", "The distance after you stop", "The distance to the vehicle in front"],
     "At 60 km/h you travel about 17 metres every second, even before you press the brake."),
    ("What should you do at a speed breaker?", "Slow down before it and cross it gently", ["Speed up to jump over it", "Swerve round it onto the footpath", "Brake hard on top of it"],
     "Speed breakers are there to slow traffic, often near schools, junctions and villages."),
    ("Why is over-speeding dangerous?", "You have less time to react and need further to stop", ["It makes the brakes work better", "It saves fuel", "It helps you see hazards earlier"],
     "Speed is a major cause of road crashes in India."),
    ("Near a school, hospital or market you should", "Drive slowly and watch for people", ["Drive at the highest speed allowed", "Sound the horn continuously", "Overtake buses quickly"],
     "Many people walk and cross the road in these places."),
    ("What should you do when your wheels skid on a wet road?", "Ease off the accelerator and steer gently, avoiding harsh braking", ["Brake as hard as you can", "Steer sharply the other way", "Accelerate to get out of the skid"],
     "Smooth control helps the tyres grip again."),
]
SPEED_TF = [
    "a speed limit is the [highest|lowest|average|exact] speed allowed",
    "in rain your following distance should be [larger|smaller|the same|zero]",
    "total stopping distance is reaction distance plus [braking distance|following distance|road width|engine size]",
    "doubling your speed makes braking distance about [four times|twice|half|the same] as long",
    "reaction distance is the distance travelled [before you start to brake|while braking|after stopping|while reversing]",
    "near schools and hospitals you should drive [slowly|at the limit|with the horn on|in the centre]",
    "you should cross a speed breaker [slowly|at full speed|on the footpath|in neutral]",
    "speed limits are shown in [km/h|metres|minutes|kg]",
    "you should keep a following gap of at least [3 seconds|1 metre|half a second|10 centimetres] in good conditions",
    "over-speeding gives you [less|more|the same|unlimited] time to react",
    "on a wet road you should avoid [harsh braking|gentle steering|lower speeds|keeping a gap]",
    ("you should slow down when you cannot see far ahead", "you may drive at the speed limit in thick fog"),
]


def gap_count(R, lv):
    sec = R.choice([1, 2, 3, 4, 5])
    cond = R.choice([("on a dry, clear day", 3), ("in heavy rain", 4), ("at night on a highway", 4), ("on a dry city road", 3), ("on a broken, dusty road", 4),
                     ("behind a truck on a dry highway", 4)])
    ok = sec >= cond[1]
    a = "Yes, the gap is big enough" if ok else "No, drop back to a bigger gap"
    w = [x for x in ["Yes, the gap is big enough", "No, drop back to a bigger gap", "Yes, if you cover the brake pedal", "No, you should overtake at once"] if x != a]
    return item("You are driving %s. The vehicle in front passes a lamp post and you reach the same post %d second%s later. Is your following distance safe?" % (cond[0], sec, "" if sec == 1 else "s"),
                a, w, "Keep at least 3 seconds in good conditions, and at least 4 seconds in rain, at night, on a bad road or behind a large vehicle. Here you need %d seconds." % cond[1])


SPEED_SIT = [("heavy monsoon rain is falling and you can see only 50 metres ahead", "slow"), ("it is a clear, dry day on an empty straight highway", "limit"),
             ("you are passing a village where children are playing near the road", "slow"), ("thick fog covers the road in the early morning", "slow"),
             ("cattle are standing on both sides of the road", "slow"), ("the road is broken and full of potholes", "slow"),
             ("you are passing a busy weekly market", "slow"), ("traffic is moving smoothly at the limit on a clear day", "limit")]


def speed_sit(R, lv):
    s, k = R.choice(SPEED_SIT)
    v = R.choice([40, 50, 60, 70, 80, 100])
    a = ("Slow down well below %d km/h, to a speed that suits the conditions" % v) if k == "slow" else ("You may drive at up to %d km/h if it is safe" % v)
    w = near(R, ["Slow down well below %d km/h, to a speed that suits the conditions" % v, "You may drive at up to %d km/h if it is safe" % v,
                 "Speed up to %d km/h to get past quickly" % (v + 20), "Stop in the middle of the road until conditions improve", "Keep exactly %d km/h at all times" % v], a, avoid=[a])
    return item("The speed limit is %d km/h and %s. What should you do?" % (v, s), a, w,
                "The speed limit is the highest speed for good conditions. Slow down whenever the road, weather or people around make it unsafe.")


# ================================================================ parking, horn and lights
PARK_QA = [
    ("Where is parking prohibited?", "Near a road junction, a bend or the top of a hill", ["In a marked parking place", "On a quiet side road with no signs", "In a petrol pump's parking bay"],
     "Parked vehicles near junctions, bends and hill tops block the view and force others into danger."),
    ("May you park on a footpath?", "No", ["Yes, if the road is busy", "Yes, two-wheelers only", "Yes, for less than ten minutes"],
     "Footpaths are for pedestrians. Parking there forces them into the road."),
    ("May you park in front of a hospital entrance?", "No", ["Yes, if you switch on hazard lights", "Yes, at night", "Yes, if a patient is with you for an hour"],
     "Ambulances and patients need the entrance clear at all times."),
    ("May you park opposite another parked vehicle on a narrow road?", "No, it would narrow the road for traffic", ["Yes, always", "Yes, if your vehicle is small", "Yes, at night"],
     "Two parked vehicles facing each other can leave too little room for traffic to pass."),
    ("When you park on the road at night, what should you do?", "Switch on the parking lights", ["Switch on the high beam", "Switch off every light", "Leave the engine running"],
     "Parking lights help other drivers see your vehicle in the dark."),
    ("How should you park on a road?", "On the left side, parallel to the edge, where it is allowed", ["On the right side facing the traffic", "In the middle of the road", "Across the footpath"],
     "Park only where it is allowed, close to the left edge and in line with the road."),
    ("What should you do before leaving a parked vehicle?", "Apply the handbrake, switch off the engine and lock it", ["Leave the engine running to keep it cool", "Leave the key in it for safety", "Leave it in neutral without the handbrake"],
     "A parked vehicle must not roll away or be easy to steal."),
    ("When parking facing downhill next to a kerb, which way should the front wheels point?", "Towards the kerb", ["Away from the kerb", "Straight ahead", "It does not matter"],
     "If the vehicle rolls, the kerb will stop it."),
    ("When should you use the horn?", "Only to warn others of danger", ["To greet friends", "To ask slow traffic to move", "Continuously in heavy traffic"],
     "Use the horn only when needed, briefly, to warn of danger."),
    ("Are multi-tone horns or pressure horns allowed on vehicles?", "No, they are not allowed", ["Yes, on all vehicles", "Yes, only on two-wheelers", "Yes, only at night"],
     "Only a horn that gives a single, steady sound is allowed. Loud and musical horns cause noise pollution."),
    ("When must you dip (lower) your headlights at night?", "When a vehicle comes towards you or you follow close behind another vehicle",
     ["Only in rain", "Never on highways", "Only when the police ask you to"],
     "High beam dazzles other drivers. Use low beam when meeting or following other vehicles, and on lit city roads."),
    ("When are fog lamps useful?", "In fog, mist or heavy rain when you cannot see far", ["On every clear night", "In bright sunshine", "When parking in a garage"],
     "Fog lamps light the road close in front, below the fog."),
    ("What should you do if your vehicle breaks down on the road?", "Move it to the side if you can and switch on the hazard lights", ["Leave it where it is without lights", "Push it into the middle of the road", "Switch on the high beam only"],
     "Warn other traffic, and use a reflective warning triangle behind the vehicle if you have one."),
    ("What should you do if the headlights of an oncoming vehicle dazzle you?", "Slow down and look towards the left edge of the road", ["Look straight into the lights", "Switch on your high beam to dazzle them back", "Close your eyes for a second"],
     "Looking to the left edge helps you keep your line until the vehicle has passed."),
]
PARK_QA += [
    ("What do hazard warning lights tell other road users?", "That your vehicle is stopped and is a hazard, or has broken down", ["That you are going straight at a junction", "That you are parked legally", "That you want to overtake"],
     "Use hazard lights when your stopped vehicle is a danger to others. Do not use them as an excuse to park where you should not."),
    ("Where is it safe to stop if your vehicle breaks down on a highway?", "On the shoulder, as far from traffic as possible", ["In the fast lane", "On a bend where it is shaded", "In the middle of the road"],
     "Get off the traffic lanes if you can, warn others and keep everyone away from the traffic."),
    ("Why should you not park near a bus stop?", "Buses cannot reach the stop and passengers must walk into the road", ["Bus drivers may take your vehicle", "It makes the bus late", "It is allowed only at night"],
     "Keep bus stops clear for buses and passengers."),
]
PARK_TF = [
    "parking is prohibited [near a junction|in a marked parking place|in a mall's parking area|in a paid parking area]",
    "you must not park on a [footpath|marked parking place|paid parking area|mall's parking area]",
    "you must not park [in front of a hospital entrance|in a marked parking bay|in your own garage|in a mall's parking area]",
    "when parked on the road at night you should switch on the [parking lights|high beam|fog lamps only|interior light only]",
    "you should park on the [left|right|middle|footpath] side of the road",
    "parking facing downhill, turn the front wheels [towards the kerb|away from the kerb|straight|upwards]",
    "the horn should be used only to [warn of danger|greet friends|hurry traffic|celebrate]",
    "multi-tone and pressure horns are [not allowed|allowed|required|recommended]",
    "you must dip your headlights when a vehicle is [coming towards you|parked|far away|behind you at a long distance]",
    "fog lamps are useful when [you cannot see far in fog|the sun is bright|you are parked|the road is dry and clear]",
    "if your vehicle breaks down on the road you should switch on the [hazard lights|high beam|horn|wipers]",
    "if you are dazzled by oncoming headlights you should look towards the [left edge of the road|oncoming lights|sky|right side]",
    "before leaving a parked vehicle you should apply the [handbrake|horn|indicator|fog lamps]",
    ("you should not park opposite another parked vehicle on a narrow road", "you should always park opposite another parked vehicle"),
    "hazard warning lights should be used when your stopped vehicle is a [danger to others|legal parking place|faster vehicle|new vehicle]",
    "a broken-down vehicle on a highway should be moved to the [shoulder|fast lane|centre line|median gap]",
    "you should not stop a private vehicle at a [bus stop|marked parking place|petrol pump bay|garage]",
    "when overtaking at night you may warn the vehicle ahead by [flashing your headlights briefly|switching off your lights|using the hazard lights|sounding a pressure horn]",
]

PARKS = [("on a footpath", False), ("at a bus stop", False), ("in front of a hospital entrance", False), ("near a road junction", False),
         ("on a bend", False), ("on a bridge", False), ("near the top of a hill", False), ("on a zebra crossing", False), ("near a traffic light", False),
         ("in front of someone's gate", False), ("in a marked parking place", True), ("on a wide road where there are no restrictions, on the left side", True),
         ("on the main carriageway of a highway", False), ("next to another vehicle parked on the road (double parking)", False),
         ("in front of a fire hydrant", False), ("in the parking area of a mall", True), ("on the right side of the road, facing oncoming traffic", False),
         ("on a flyover", False), ("on a cycle track", False), ("near a school gate", False), ("across the entrance of a petrol pump", False),
         ("at a taxi stand", False), ("in a paid parking area, after buying a ticket", True), ("in a residential lane where no sign forbids it, without blocking any gate", True),
         ("near a railway level crossing", False), ("in your own garage", True)]


def park(R, lv):
    where, ok = R.choice(PARKS)
    v = R.choice(["car", "motorcycle", "scooter", "jeep", "van"])
    a, w = yn(R, ok, "Yes", "No", ["Only for less than an hour", "Only if you stay in the vehicle", "Only at night"])
    return item("May you park your %s %s?" % (v, where), a, w,
                "Do not park where your vehicle blocks the view, the footpath, a bus stop, a crossing, an entrance or the flow of traffic. Park only in allowed places.")


BEAM = [("You are on a dark highway with no other vehicles near.", "High beam"), ("A vehicle is coming towards you at night.", "Low (dipped) beam"),
        ("You are following close behind another vehicle at night.", "Low (dipped) beam"), ("You are driving on a well-lit city road at night.", "Low (dipped) beam"),
        ("Thick fog covers the road.", "Low beam with fog lamps"), ("You are parked at the side of a dark road.", "Parking lights"),
        ("You have broken down on the road at night.", "Hazard warning lights"), ("It is a bright sunny afternoon on an empty road.", "No headlights are needed")]


def beam(R, lv):
    s, a = R.choice(BEAM)
    w = near(R, [x[1] for x in BEAM if x[1] != a], a)
    return item("%s Which lights should you use?" % s, a, w,
                "Use high beam only on dark roads with no one in front of you. Dip to low beam for oncoming traffic, when following, and on lit roads. Use fog lamps in fog.")


HORN = [("Near a hospital, a car stops suddenly in front of you.", False), ("A child is about to run into the road in front of you.", True),
        ("You are waiting at a red light and the traffic ahead is not moving.", False), ("You are coming to a blind hairpin bend on a hill road.", True),
        ("You want to greet a friend on the footpath.", False), ("A cyclist ahead has not seen you and is moving into your path.", True),
        ("Pedestrians are crossing slowly at a zebra crossing in front of you.", False), ("You are in a silence zone near a school.", False)]


def horn(R, lv):
    s, ok = R.choice(HORN)
    a, w = yn(R, ok, "Yes, briefly, to warn of danger", "No", ["Yes, continuously until the way is clear", "Only if your vehicle has a pressure horn"])
    return item("%s Should you sound the horn?" % s, a, w,
                "Use the horn only to warn of danger, briefly. Never use it in silence zones (except to avoid an accident), to hurry traffic or pedestrians, or to greet people.")



# ---------- more lane makers ----------
BEING = [("A car behind you signals that it wants to overtake.", "Keep to the left and do not speed up"),
         ("A bus is overtaking you on a narrow road.", "Keep to the left and slow down slightly if needed"),
         ("A motorcycle is overtaking you and an oncoming truck appears.", "Slow down to help the motorcycle get back in quickly"),
         ("The driver behind keeps flashing the headlights to pass you on a clear road.", "Keep to the left and let it pass when it is safe")]
BWHO = ["car", "motorcycle", "scooter", "jeep", "van", "auto-rickshaw"]


def being(R, lv):
    s, a = R.choice(BEING)
    v = R.choice(BWHO)
    w = near(R, [x[1] for x in BEING if x[1] != a] + ["Speed up so that it cannot pass", "Move to the centre of the road to block it",
                                                    "Brake hard to make it go past quickly"], a)
    return item("You are driving a %s. %s What should you do?" % (v, s), a, w, "When you are being overtaken, keep left and do not increase your speed.")


CHANGE = [("check your mirrors", 1), ("give an indicator signal", 2), ("check your blind spot over your shoulder", 3), ("move smoothly into the new lane", 4)]


def lane_change(R, lv):
    form = R.randrange(2)
    road = R.choice(["on a city road", "on a four-lane highway", "on an expressway", "before a flyover", "near a junction"])
    if form == 0:
        k = R.randrange(4)
        a = cap(CHANGE[k][0])
        w = [cap(x[0]) for i, x in enumerate(CHANGE) if i != k]
        R.shuffle(w)
        return item("You want to change lanes %s. What should you do as step %d?" % (road, k + 1), a, w,
                    "The safe order is: check your mirrors, give a signal, check your blind spot, then move smoothly.")
    a = "Mirrors, signal, blind spot, then move"
    w = ["Signal, move, then check the mirrors", "Move, then signal, then check the blind spot", "Sound the horn, then move without signalling"]
    return item("You want to change lanes %s. In what order should you do things?" % road, a, w,
                "Check your mirrors, give a signal in good time, look over your shoulder for the blind spot, and move only when the lane is clear.")


ONEWAY = [("reverse a short way to reach a parking space you just passed", False), ("drive along it in the direction of the traffic", True),
          ("drive against the traffic for 20 metres to reach your gate", False), ("turn left into it from a road where the One Way arrow points left", True),
          ("make a U-turn in it", False), ("stop at the left side where parking is allowed", True)]


def oneway(R, lv):
    s, ok = R.choice(ONEWAY)
    v = R.choice(["car", "motorcycle", "scooter", "jeep"])
    a, w = yn(R, ok, "Yes", "No", ["Only at night", "Only if the road is empty"])
    return item("You are driving a %s on a one-way road. May you %s?" % (v, s), a, w,
                "On a one-way road drive only in the direction allowed. Do not reverse, make a U-turn or drive against the traffic.")


TURN = [("turn right at a junction", "Signal right and move towards the centre of the road on your side"),
        ("turn left at a junction", "Signal left and keep to the left side of the road"),
        ("turn right into a narrow lane", "Signal right, move towards the centre and give way to oncoming traffic"),
        ("turn left into a gate", "Signal left, keep left and give way to pedestrians on the footpath"),
        ("go straight through a junction", "Keep in your lane without signalling a turn")]


def turn_pos(R, lv):
    s, a = R.choice(TURN)
    v = R.choice(["car", "motorcycle", "scooter", "jeep", "van"])
    w = near(R, [x[1] for x in TURN if x[1] != a] + ["Move to the far right lane and turn sharply", "Turn from the centre without any signal"], a)
    return item("You are driving a %s and want to %s. How should you position yourself?" % (v, s), a, w,
                "Turning left: keep left. Turning right: move towards the centre of the road. Signal in good time and give way to pedestrians and oncoming traffic.")


def hill2(R, lv):
    it = hill(R, lv)
    v = R.choice(["car", "jeep", "motorcycle", "tempo", "van"])
    it["q"] = "You are driving a %s. %s" % (v, it["q"])
    return it


# ---------- more speed makers ----------
def mps(R, lv):
    v = R.choice([18, 36, 54, 72, 90, 108])
    m = int(round(v / 3.6))
    t = R.choice([1, 2, 3, 4, 5])
    if R.random() < 0.5:
        a = "%d metres" % m
        w = ["%d metres" % x for x in sorted({v, m * 2, m + 10, v // 2} - {m})][:3]
        return item("About how many metres does a vehicle travel in one second at %d km/h?" % v, a, w,
                    "Divide km/h by 3.6 to get metres per second: %d ÷ 3.6 = %d metres each second." % (v, m))
    d = m * t
    a = "%d metres" % d
    w = ["%d metres" % x for x in sorted({m, d * 2, d + 15, v * t, d + 7} - {d})]
    R.shuffle(w)
    w = w[:3]
    return item("You look at your phone for %d second%s while driving at %d km/h. About how far does your vehicle travel without you watching the road?" % (t, "" if t == 1 else "s", v), a, w,
                "%d km/h ÷ 3.6 = %d m/s. %d m/s × %d s = %d metres." % (v, m, m, t, d))


WET = [("dry", 1), ("wet", 2)]


def wet(R, lv):
    b = R.choice([10, 12, 15, 18, 20, 24, 30, 35, 40])
    a_ = b * 2
    w = ["%d metres" % x for x in sorted({b, b + 5, b * 4, b // 2} - {a_})][:3]
    return item("Your braking distance on a dry road is about %d metres. On a wet road it can be about twice as long. About how long could it be in the rain?" % b,
                "%d metres" % a_, w, "Twice %d metres is about %d metres. Keep a bigger gap and slow down in the rain." % (b, a_))


def speed_sit2(R, lv):
    it = speed_sit(R, lv)
    v = R.choice(["car", "motorcycle", "scooter", "jeep", "bus", "truck", "van"])
    it["q"] = "You are driving a %s. %s" % (v, it["q"])
    return it


# ---------- more parking, horn and lights ----------
HILLPARK = [("downhill", "a kerb", "Turn the front wheels towards the kerb"), ("uphill", "a kerb", "Turn the front wheels away from the kerb"),
            ("downhill", "no kerb", "Turn the front wheels towards the edge of the road"), ("uphill", "no kerb", "Turn the front wheels towards the edge of the road")]


def hillpark(R, lv):
    d, k, a = R.choice(HILLPARK)
    v = R.choice(["car", "jeep", "van", "tempo"])
    w = near(R, [x[2] for x in HILLPARK if x[2] != a] + ["Keep the front wheels pointing straight ahead", "Leave the vehicle in neutral without the handbrake"], a)
    return item("You park a %s facing %s on a hill road with %s. Which way should the front wheels point?" % (v, d, k), a, w,
                "Turn the wheels so that, if the vehicle rolls, it goes towards the side of the road, not into traffic. Also apply the handbrake and leave it in gear.")


PSIGN = {"no-parking": {"drop": True, "park": False, "wait": False}, "no-stopping": {"drop": False, "park": False, "wait": False},
         "parking": {"drop": True, "park": True, "wait": True}, "bus-stop": {"drop": False, "park": False, "wait": False}}
PWANT = {"drop": "stop for half a minute to let a passenger get out", "park": "leave your vehicle there while you shop for an hour",
         "wait": "wait there for twenty minutes with the engine off"}
PWANT2 = {"drop": ["pick up a friend who is waiting at the edge of the road", "drop off a parcel at a shop door, staying next to your vehicle"],
          "park": ["leave your vehicle there overnight", "leave your vehicle there while you watch a film"],
          "wait": ["stop there to make a long phone call", "wait there for a friend who will come in half an hour"]}


def park_sign(R, lv):
    import in_drv_signs as S
    k = R.choice(list(PSIGN))
    wnt = R.choice(list(PWANT))
    ok = PSIGN[k][wnt]
    v = R.choice(["car", "motorcycle", "auto-rickshaw", "taxi", "van", "jeep"])
    a, w = yn(R, ok, "Yes", "No", ["Only if you switch on the hazard lights", "Only at night"])
    want = R.choice([PWANT[wnt]] + PWANT2[wnt])
    return item(S.one(k) + "You are driving a %s and see this sign. May you %s?" % (v, want), a, w,
                "No Parking: you may stop briefly to pick up or drop off, but must not leave the vehicle parked. No Stopping or Standing: do not stop at all. "
                "A blue P sign marks a place where parking is allowed. Do not stop or park private vehicles at a bus stop.")


BEAM2 = ["car", "motorcycle", "jeep", "bus", "truck", "scooter"]


def beam2(R, lv):
    it = beam(R, lv)
    it["q"] = "You are driving a %s. %s" % (R.choice(BEAM2), it["q"])
    return it


HORN2 = [("An old man walking on the road edge has not noticed you coming close behind him.", True), ("You are stuck in a traffic jam in a market.", False),
         ("You are passing a hospital and a patient is being carried across the road.", False), ("A dog is about to run across the road in front of you on a highway.", True),
         ("You want the bus in front to move faster.", False), ("You are leaving home early in the morning and want your friend to come out.", False),
         ("A vehicle reversing out of a gate has not seen you.", True), ("The light has just turned green and the car in front has not moved yet.", False)]


def horn2(R, lv):
    s, ok = R.choice(HORN + HORN2)
    v = R.choice(["car", "motorcycle", "scooter", "jeep", "van", "bus"])
    a, w = yn(R, ok, "Yes, briefly, to warn of danger", "No", ["Yes, continuously until the way is clear", "Only if your vehicle has a pressure horn"])
    return item("You are driving a %s. %s Should you sound the horn?" % (v, s), a, w,
                "Use the horn only to warn of danger, briefly. Never to hurry traffic, call people or in silence zones (except to avoid an accident).")


BREAK = [("Your car breaks down in the left lane of a highway at night.", "Switch on the hazard lights and place a warning triangle well behind"),
         ("Your motorcycle has a flat tyre on a busy road.", "Push it to the side of the road, away from traffic"),
         ("Your car stalls on a railway level crossing.", "Get everyone out and away from the tracks at once"),
         ("Your engine overheats while driving.", "Stop safely, switch off the engine and let it cool"),
         ("A tyre bursts while you are driving.", "Hold the steering firmly and slow down gradually"),
         ("Your brakes fail on a slope.", "Change to a lower gear and use the handbrake gradually")]


def breakdown(R, lv):
    s, a = R.choice(BREAK)
    s = R.choice(["", "It is raining. ", "It is night. ", "You are on a busy city road. ", "You are on a quiet village road. "]) + s
    w = near(R, [x[1] for x in BREAK if x[1] != a] + ["Brake as hard as you can at once", "Leave the vehicle where it is and walk away"], a)
    return item("%s What should you do?" % s, a, w,
                "Stay calm, protect yourself and others, and warn other traffic. Never stay on a level crossing with a stalled vehicle.")


NIGHT = [("An oncoming vehicle keeps its high beam on and dazzles you.", "Slow down and look towards the left edge of the road"),
         ("You want to overtake on a dark highway.", "Flash your headlights briefly to warn the vehicle ahead, then overtake when safe"),
         ("Your headlights are dirty and the road looks dim.", "Stop safely and clean the headlights"),
         ("You come up behind a slow truck at night.", "Dip to low beam and keep a safe distance"),
         ("Thick fog comes down on a highway at night.", "Slow down, use low beam and fog lamps, and keep a bigger gap"),
         ("One of your headlights stops working at night.", "Drive slowly to a safe place and get it repaired before driving on"),
         ("You park on an unlit road at night.", "Switch on the parking lights"),
         ("A cyclist with no light is riding ahead of you at night.", "Slow down and give the cyclist plenty of room")]


def night(R, lv):
    s, a = R.choice(NIGHT)
    v = R.choice(["car", "jeep", "motorcycle", "van", "scooter"])
    w = near(R, [x[1] for x in NIGHT if x[1] != a] + ["Switch on your high beam to dazzle them back", "Drive in the centre of the road with no lights"], a)
    return item("You are driving a %s. %s What should you do?" % (v, s), a, w,
                "At night, see and be seen: keep lights clean and working, dip for others, slow down when you cannot see well, and use parking lights when parked.")

UNITS = [
    U("keeping-left-overtaking-and-lanes", 1, "Keeping Left, Overtaking, Lanes, U-Turns and Hill Roads", "Keeping Left and Overtaking",
      "Learner's licence (LL) test practice on keeping left, overtaking on the right, when overtaking is prohibited, lanes, U-turns, one-way roads and hill roads in India, with answers.",
      "Keep left. Overtake only on the right", "Keeping left, overtaking rules, being overtaken, changing lanes, turning positions, U-turns, one-way roads and giving way on hill roads.",
      "Keeping left, overtaking, lanes and hill roads (Motor Vehicles (Driving) Regulations, 2017)",
      ["Drive on the <b>left</b>. Overtake on the <b>right</b>, and on the left only when the vehicle ahead has signalled a <b>right turn</b> and moved to the centre.",
       "Never overtake near <b>bends, hill tops, junctions, pedestrian crossings</b> or where you cannot see far ahead. When being overtaken, keep left and <b>do not speed up</b>.",
       "On a narrow hill road, the vehicle going <b>downhill</b> gives way to the vehicle going <b>uphill</b>. Never reverse on a one-way road."],
      [("On a narrow ghat road you are driving down. A loaded bus is coming up and there is no room to pass. Who gives way?",
        ["Downhill gives way to uphill", "You are going downhill"], "You do: stop at a wide place and let the bus come up")],
      ["Overtaking on the left in heavy traffic.", "Speeding up when someone is overtaking you.", "Making a U-turn on a busy road or near a bend."],
      [("Why is overtaking from the left dangerous?", "Drivers do not expect it. The driver ahead may move left or a pedestrian may step out, and you will be hidden in their blind spot."),
       ("Why does the uphill vehicle have priority on hill roads?", "A vehicle going uphill is harder to stop and start again on the slope, and it may roll back. The downhill vehicle can stop more easily.")],
      dict(qa=LANE_QA, tf=LANE_TF, topic="keeping left and overtaking"),
      [(24, overtake), (12, pass_left), (10, hill2), (16, uturn), (14, AU.Q.lane_pic), (6, AU.Q.lane_arrow), (12, being), (10, lane_change), (12, oneway), (12, turn_pos)]),
    U("junctions-roundabouts-and-right-of-way", 2, "Junctions, Roundabouts, Emergency Vehicles and Right of Way", "Junctions and Right of Way",
      "Learner's licence (LL) test practice on giving way at junctions and roundabouts, main roads, ambulances and fire service vehicles, pedestrians and unguarded railway crossings in India, with answers.",
      "No signs or lights: give way to the right", "Uncontrolled junctions, main roads, STOP and GIVE WAY, roundabouts, ambulances and fire service vehicles, pedestrians and railway crossings.",
      "Junctions, roundabouts and right of way",
      ["At a junction with no signs or signals, give way to traffic from your <b>right</b>. Coming out of a side road, give way to traffic on the <b>main road</b>.",
       "Roundabouts: go <b>clockwise</b> and give way to traffic already on it. Always give <b>free passage</b> to ambulances and fire service vehicles.",
       "At an <b>unguarded railway crossing</b>, stop and have someone walk up to check that no train is coming (Section 131)."],
      [("At a crossroads with no signs or lights, you are going straight. A motorcycle comes from your right, also going straight. Who goes first?",
        ["Give way to traffic from your right"], "The motorcycle: you give way to it")],
      ["Thinking the bigger vehicle always has priority.", "Following an ambulance closely to get through traffic.", "Entering a junction when the far side is jammed."],
      [("What is the fine for not giving way to an ambulance?", "Under the Motor Vehicles Act as amended in 2019, not giving way to an emergency vehicle can be fined up to ₹10,000. Some states may set different amounts."),
       ("Who has priority at a T-junction?", "Traffic on the road that continues (usually the main road) has priority. If you are coming out of the road that ends, give way.")],
      dict(qa=JUNC_QA, tf=JUNC_TF, topic="junctions and right of way"),
      [(24, AU.uncontrolled2), (18, AU.signed), (12, AU.round_clock), (10, AU.round_scene), (14, emergency), (12, rail131), (10, exits)]),
    U("speed-following-distance-and-braking", 3, "Speed Limits, Following Distance and Stopping Distance", "Speed and Following Distance",
      "Learner's licence (LL) test practice on speed limits, driving for the conditions, the 3-second gap, reaction and braking distances and stopping distance calculations, with answers.",
      "Keep at least a 3-second gap", "Speed limits, slowing for rain, fog, schools and markets, the 3-second gap, reaction and braking distance, stopping distance and speed breakers.",
      "Speed, following distance and stopping distance",
      ["A speed limit is the <b>highest</b> speed for good conditions. Slow down in rain, fog, at night and near schools, hospitals and markets.",
       "Keep at least a <b>3-second gap</b>, and more in rain, at night or behind a large vehicle.",
       "Stopping distance = <b>reaction distance + braking distance</b>. Twice the speed needs about <b>four times</b> the braking distance."],
      [("At 60 km/h your reaction distance is about 17 m and your braking distance about 24 m. What is your stopping distance?",
        ["Stopping distance = reaction + braking", "17 + 24"], "About 41 metres")],
      ["Driving at the speed limit in heavy rain or fog.", "Following too closely behind trucks and buses.", "Thinking that braking distance only doubles when speed doubles."],
      [("What are the speed limits for cars in India?", "Limits are notified by the central and state governments for each type of road and vehicle, and shown on signs. Always follow the signs, and drive slower when conditions are poor."),
       ("How do I measure a 3-second gap?", "When the vehicle in front passes a fixed point such as a lamp post, count “one thousand and one, one thousand and two, one thousand and three”. If you reach the point before you finish, drop back.")],
      dict(qa=SPEED_QA, tf=SPEED_TF, topic="speed and following distance"),
      [(24, gap_count), (22, speed_sit2), (14, AU.gap_calc), (14, AU.react_calc), (12, AU.double_speed), (6, AU.time_saved), (16, AU.stop_total), (16, mps), (10, wet)]),
    U("parking-horn-and-lights", 4, "Parking, Using the Horn and Using Your Lights", "Parking, Horn and Lights",
      "Learner's licence (LL) test practice on where parking is prohibited, parking at night and on hills, when to use the horn, silence zones, headlights, fog lamps and breakdowns, with answers.",
      "Horn only to warn of danger", "Where not to park, parking lights, parking on hills, the horn, silence zones, pressure horns, high and low beam, fog lamps and breakdowns.",
      "Parking, horn and lights",
      ["Do not park near <b>junctions, bends, hill tops, bridges, bus stops, crossings</b>, on a <b>footpath</b> or in front of a <b>hospital entrance</b>. At night, use <b>parking lights</b>.",
       "Use the <b>horn</b> only to warn of danger. Never in a <b>silence zone</b>; multi-tone and pressure horns are not allowed.",
       "Use <b>low beam</b> when meeting or following other vehicles and on lit roads; high beam only on dark, empty roads."],
      [("At night a truck comes towards you on a dark highway where you were using high beam. What do you do?",
        ["High beam dazzles oncoming drivers", "Switch to low beam"], "Dip to low beam until the truck has passed")],
      ["Parking on the footpath or at a bus stop.", "Sounding the horn to hurry traffic at a red light.", "Keeping the high beam on for oncoming vehicles."],
      [("Is honking in a silence zone an offence?", "Yes. Using the horn in a silence zone, or using a multi-tone or pressure horn, is an offence and can be fined."),
       ("What should I do if my vehicle breaks down at night?", "Move it off the road if you can, switch on the hazard lights, place a reflective warning triangle well behind it if you have one, and keep everyone away from traffic.")],
      dict(qa=PARK_QA, tf=PARK_TF, topic="parking, horn and lights"),
      [(30, park), (16, beam2), (18, horn2), (14, hillpark), (22, park_sign), (12, breakdown), (16, night), (12, Q.pick(SUB, Q.S.keys(), 12)), (8, Q.meaning(SUB, Q.S.keys())), (8, Q.pair(SUB, 10))]),
]
