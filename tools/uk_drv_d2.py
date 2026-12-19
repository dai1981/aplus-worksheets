# -*- coding: utf-8 -*-
"""UK theory test practice, part 2: rules of the road (drv.py uk rules-of-the-road)."""
import drv
import uk_drv_d1 as D1
from sci_common import item
from us_dmv import near, cap


def U(*a, **k):
    return drv.U("uk", *a, **k)


def pick3(R, opts, ans):
    w = [x for x in opts if x != ans]
    R.shuffle(w)
    return w[:3]


# ================================================================ junctions and roundabouts
JUNC_QA = [
    ("At a junction, who should you give way to when you are turning into a side road?", "Pedestrians crossing or waiting to cross that road",
     ["No one, because you have priority", "Only children", "Only pedestrians at a zebra crossing"],
     "Since 2022 The Highway Code says you should give way to pedestrians crossing or waiting to cross a road you are turning into or out of."),
    ("What is the safe routine before changing speed or direction?", "Mirrors, signal, manoeuvre", ["Signal, mirrors, manoeuvre", "Manoeuvre, signal, mirrors", "Brake, signal, steer"],
     "Check your mirrors, signal if it helps others, then make the manoeuvre (MSM)."),
    ("You are turning right from a main road into a side road. Where should you position your car?", "Just left of the middle of the road",
     ["Close to the left kerb", "On the right-hand side of the road", "In the middle of the side road"], "Positioning just left of centre lets traffic pass on your left."),
    ("At a roundabout, who normally has priority?", "Traffic coming from your right", ["Traffic coming from your left", "The largest vehicle", "The vehicle signalling"],
     "Give way to traffic on your right unless signs or markings say otherwise."),
    ("You want to take the first exit at a roundabout (turning left). What should you normally do?", "Signal left on the approach and use the left-hand lane",
     ["Signal right and use the right-hand lane", "Use any lane with no signal", "Signal left only as you leave"], "Keep to the left on the roundabout and keep signalling left."),
    ("You want to turn right at a roundabout. What should you normally do on the approach?", "Signal right and use the right-hand lane",
     ["Signal left and use the left-hand lane", "Give no signal and use the left lane", "Signal right and use the left lane"],
     "Keep to the right on the roundabout until you need to change lanes, then signal left after passing the exit before the one you want."),
    ("You are going straight ahead at a roundabout. When should you signal left?", "After you pass the exit just before the one you want",
     ["On the approach", "As you enter the roundabout", "You should not signal at all"], "Do not signal on the approach when going ahead; signal left after the exit before yours."),
    ("You reach crossroads with no signs or road markings. Who has priority?", "No one has priority", ["Traffic from the right", "The road that looks wider", "The vehicle going fastest"],
     "At unmarked crossroads no one has priority. Look carefully and proceed with great care."),
    ("You are waiting to turn right at a junction and an oncoming car is also turning right. How should you normally pass?", "Offside to offside (keeping the other car on your right)",
     ["Nearside to nearside", "Wait until it has gone, even if the road is clear", "Flash your lights so it waits"],
     "Passing offside to offside gives both drivers a clear view of oncoming traffic, unless the layout or markings make this impossible."),
    ("You are emerging from a junction and your view is blocked by parked cars. What should you do?", "Creep forward slowly until you can see clearly",
     ["Pull out quickly before anything comes", "Sound your horn and go", "Wait for someone to wave you out"], "Edge forward, looking all the time, until you can see."),
    ("Before turning left from a main road, what should you check for?", "Cyclists and motorcyclists coming up on your left",
     ["Traffic on your right only", "Buses on the other side of the road", "Your fuel level"], "Do not cut across cyclists going ahead. Check your left mirror and blind spot."),
    ("You turn left into a side road and a pedestrian is crossing it. What must you do?", "Give way to the pedestrian", ["Sound your horn", "Drive round them", "Flash your lights to hurry them"],
     "Pedestrians already crossing have priority, and you should give way to people waiting to cross too."),
    ("At a junction the traffic lights are green, but the road beyond is blocked. What should you do?", "Wait behind the stop line until there is room",
     ["Move into the junction anyway", "Sound your horn", "Drive on the pavement"], "Do not enter a junction unless you can get clear of it."),
    ("Why should you not wave pedestrians across the road?", "Another driver may not have seen them", ["It is too polite", "It wastes time", "It is only for police"],
     "Let people cross in their own time; a signal from you may lead them into danger."),
    ("When should you look right, left and right again?", "Before emerging from a junction", ["Only when turning left", "Only at night", "Only at roundabouts"],
     "Keep looking until you are sure it is safe. Watch especially for cyclists and motorcyclists."),
    ("A large lorry is on a roundabout ahead of you. What should you remember?", "It may need to take a different course and use more than one lane",
     ["It will always stay in the left lane", "It has to give way to you", "It cannot turn right"], "Long vehicles may straddle lanes; give them plenty of room."),
    ("A cyclist on a roundabout is in the left lane but signalling right. Why?", "Cyclists may stay in the left lane when going right",
     ["The cyclist has made a mistake", "The cyclist is leaving at the first exit", "The cyclist wants you to overtake"], "Give cyclists and horse riders plenty of room on roundabouts."),
    ("You want to turn right onto a dual carriageway with a narrow central reservation. What should you do?", "Wait until the road is clear in both directions",
     ["Wait in the gap in the central reservation", "Turn right on the left lane", "Signal left and go"], "If your vehicle would stick out into the carriageway, do not wait in the gap."),
    ("What does a green traffic light mean at a junction?", "You may go if the way is clear", ["You must go immediately", "You have priority over everyone", "Pedestrians must stop"],
     "Green means go if the way is clear. Give way to pedestrians crossing and watch for vehicles still in the junction."),
    ("You are in a one-way street and want to turn right. Which lane should you use?", "The right-hand lane", ["The left-hand lane", "Any lane", "The bus lane"],
     "In one-way streets, choose the lane for your direction as early as you can."),
    ("An emergency vehicle with flashing blue lights comes up behind you at a red light. What should you do?", "Stay where you are unless you can move safely and legally",
     ["Drive through the red light", "Mount the pavement", "Brake hard and stop in the middle"], "Help it pass, but do not break the law or put others in danger."),
    ("A bus is signalling to pull out from a stop ahead of you in a town. What should you do?", "Give way to it if it is safe to do so",
     ["Speed up to pass it", "Sound your horn", "Flash your headlights at it"], "Giving way to buses leaving stops helps traffic flow."),
    ("Why is it wrong to reverse from a side road into a main road?", "It is dangerous because you cannot see well and main-road traffic does not expect it",
     ["It wears out the clutch", "It is only allowed at night", "It uses more fuel"], "Reverse from a main road into a side road if you must, never the other way."),
    ("What is the danger of a vehicle waiting in a box junction to turn right?", "None, if it is only stopped by oncoming traffic", ["It always blocks the junction", "It is always illegal", "It makes the lights stay red"],
     "You may wait in a box junction to turn right if your exit is clear and you are only stopped by oncoming traffic."),
    ("At a T-junction with no signs or markings, who has priority?", "Traffic on the road that continues (the through road)", ["Traffic coming out of the side road", "The vehicle on your left", "Whoever arrives first"],
     "Traffic on the major road normally has priority over vehicles coming out of a side road."),
]
JUNC_TF = [
    "at a roundabout you normally give way to traffic from your [right|left|rear|front]",
    "you go round a UK roundabout in a [clockwise|anticlockwise|straight|zigzag] direction",
    "to turn left at a roundabout you normally signal [left on the approach|right on the approach|nothing at all|left only as you leave]",
    "to turn right at a roundabout you normally approach in the [right-hand lane|left-hand lane|middle of two lanes|bus lane]",
    "when going straight ahead at a roundabout you do not usually signal [on the approach|as you leave|at all|after the exit before yours]",
    "you should give way to pedestrians [crossing or waiting to cross a road you are turning into|only on zebra crossings|only if they wave|only at night]",
    "at unmarked crossroads [no one has priority|traffic from the right has priority|the wider road has priority|the faster car has priority]",
    "two cars turning right from opposite directions normally pass [offside to offside|nearside to nearside|bumper to bumper|in a single file]",
    "the routine before changing speed or direction is [mirrors, signal, manoeuvre|signal, manoeuvre, mirrors|brake, signal, steer|horn, signal, go]",
    "when turning right from a main road you should position [just left of the middle of the road|close to the left kerb|on the right of the road|in the bus lane]",
    "before turning left you should check for [cyclists and motorcyclists on your left|traffic on your right only|buses ahead|pedestrians behind]",
    "a long vehicle on a roundabout may [use more than one lane|have to give way to you|not turn right|not use the roundabout]",
    "a cyclist going right at a roundabout may stay in the [left lane|right lane|middle lane|bus lane]",
    "you should not enter a junction unless [you can get clear of it|the lights are amber|you sound your horn|you are turning left]",
    "you should never reverse [from a side road into a main road|into a parking bay|out of a garage|for a short distance]",
    "when a bus signals to leave a stop in a built-up area you should [give way if it is safe|speed up|sound your horn|flash your lights]",
    "when an emergency vehicle approaches you should [help it pass without breaking the law|drive through red lights|stop on a bend|mount the pavement]",
    "when emerging you should look right, left and right again, and especially [think bike|use full beam|sound your horn|speed up]",
    "if parked cars block your view when emerging you should [creep forward slowly|pull out quickly|close your eyes|sound your horn]",
    "on a dual carriageway with a narrow central reservation, if your car will stick out you should [wait until both sides are clear|wait in the gap|turn left first|reverse]",
    "you should not wave pedestrians across because [another driver may not have seen them|it is rude|it takes time|it is illegal]",
    "a green light means [go if the way is clear|you have absolute priority|you must go|pedestrians must stop]",
]

EXITS = {"left": (9, "Signal left on the approach and use the left-hand lane", "keep signalling left and keep to the left lane"),
         "ahead": (12, "Give no signal on the approach and use the left-hand lane", "signal left after you pass the exit just before yours"),
         "right": (3, "Signal right on the approach and use the right-hand lane", "keep to the right, then signal left after you pass the exit just before yours")}
APPROACH = ["Signal left on the approach and use the left-hand lane", "Give no signal on the approach and use the left-hand lane",
            "Signal right on the approach and use the right-hand lane", "Signal right on the approach and use the left-hand lane",
            "Signal left on the approach and use the right-hand lane"]


def roundabout(R, lv):
    clocks = sorted(R.sample([8, 9, 10, 12, 2, 3, 4], R.randrange(3, 6)), key=lambda c: (c - 7) % 12)
    if clocks[0] not in (8, 9, 10):
        return None
    want = R.choice(clocks)
    num = clocks.index(want) + 1
    kind = "left" if num == 1 else ("right" if want in (2, 3, 4) else "ahead")
    lst = ", ".join("%d o’clock" % c for c in clocks)
    q = "A roundabout has exits at %s. You join it from 6 o’clock and want the exit at %d o’clock (exit number %d). " % (lst, want, num)
    if R.random() < 0.6:
        a = EXITS[kind][1]
        return item(q + "How should you approach?", a, pick3(R, APPROACH, a),
                    "Unless signs or markings show otherwise: first exit (left) – signal left, left lane; an exit in between (going ahead) – no signal, left lane; an exit to the right – signal right, right lane.")
    if kind == "left":
        return None
    a = "After you pass exit %d" % (num - 1)
    w = ["As you join the roundabout", "Before you reach the roundabout", "After you have left the roundabout"]
    if num > 2:
        w[2] = "After you pass exit %d" % (num - 2)
    return item(q + "When should you start to signal left?", a, w, "Signal left after you pass the exit just before the one you want.")


def give_way(R, lv):
    sits = [("You turn left into a side road. A pedestrian is waiting at the corner to cross it.", "Give way and let them cross", True),
            ("You turn right into a side road. People are already crossing the side road.", "Give way and let them cross", True),
            ("You are on a main road going straight ahead. A pedestrian is waiting to cross a side road on your left.", "Carry on, but watch carefully", False),
            ("You come out of a side road onto a main road. People are crossing the side road in front of you.", "Give way and let them cross", True),
            ("You are turning left and a cyclist is riding straight ahead in a cycle lane on your left.", "Give way and let the cyclist go first", True),
            ("You are turning into a side road and a horse rider is going straight ahead on your left.", "Give way and let the horse rider go first", True),
            ("You are driving straight ahead and a cyclist is waiting in the side road on your left.", "Carry on, but watch carefully", False)]
    s, a, _ = R.choice(sits)
    w = [x for x in ["Give way and let them cross", "Carry on, but watch carefully", "Sound your horn and go", "Wave them across",
                     "Give way and let the cyclist go first", "Give way and let the horse rider go first"] if x != a]
    R.shuffle(w)
    w = [x for x in w if not (a.startswith("Give way") and x.startswith("Give way"))][:3]
    return item(s + " What should you do?", a, w,
                "The Highway Code (2022) asks drivers to give way to pedestrians crossing or waiting to cross a road they are turning into or out of, and not to cut across cyclists or horse riders going ahead.")


# ================================================================ speed and stopping distances
SD = {20: (6, 6, 12, 3), 30: (9, 14, 23, 6), 40: (12, 24, 36, 9), 50: (15, 38, 53, 13), 60: (18, 55, 73, 18), 70: (21, 75, 96, 24)}
SPEED_QA = [
    ("What is the typical overall stopping distance for a car at 30 mph on a dry road?", "23 metres (75 feet)", ["12 metres (40 feet)", "36 metres (118 feet)", "53 metres (175 feet)"],
     "Thinking distance 9 m plus braking distance 14 m = 23 m, about six car lengths."),
    ("What is the typical overall stopping distance at 70 mph on a dry road?", "96 metres (315 feet)", ["73 metres (240 feet)", "53 metres (175 feet)", "120 metres (394 feet)"],
     "Thinking distance 21 m plus braking distance 75 m = 96 m, about 24 car lengths."),
    ("How much longer can stopping distances be on wet roads?", "At least double", ["About the same", "Half as long", "Ten times longer"],
     "Allow at least double the gap on wet roads."),
    ("How much longer can stopping distances be on icy roads?", "Up to ten times longer", ["Twice as long", "The same", "Half as long"],
     "On ice your tyres have very little grip. Go slowly and gently."),
    ("What is the two-second rule?", "Keep at least a two-second gap behind the vehicle in front on fast roads in good conditions",
     ["Look in your mirrors every two seconds", "Brake for two seconds before a bend", "Signal for two seconds before moving off"],
     "Count from when the vehicle in front passes a fixed point: “Only a fool breaks the two-second rule.”"),
    ("What gap should you leave in wet weather?", "At least four seconds", ["Two seconds", "One second", "Ten seconds"], "Double the two-second gap on wet roads."),
    ("Which of these does NOT increase your stopping distance?", "Driving more slowly", ["Wet roads", "Worn tyres", "Tiredness"],
     "Speed, road conditions, tyres, brakes, load and your reactions all affect stopping distance."),
    ("What happens to braking distance when you double your speed?", "It becomes about four times longer", ["It doubles", "It stays the same", "It halves"],
     "Braking distance grows with the square of the speed."),
    ("What is thinking distance?", "The distance travelled between seeing a hazard and starting to brake", ["The distance it takes to stop once braking", "The gap to the car in front", "The distance you can see ahead"],
     "Tiredness, alcohol, drugs and distractions increase thinking distance."),
    ("Your steering suddenly feels light on a wet road. What is happening?", "Your tyres are losing grip on the water (aquaplaning)",
     ["Your power steering has failed", "Your tyres are over-inflated", "Your brakes are too hot"], "Ease off the accelerator and slow down gradually; do not brake hard."),
    ("How can you tell you are driving on ice?", "Your tyres make hardly any noise and the steering feels light",
     ["The engine gets louder", "The steering feels heavy", "The car pulls to the left"], "On ice, slow down gently, use the highest gear you can and avoid harsh actions."),
    ("When driving in snow, which gear should you try to use?", "The highest gear you can", ["The lowest gear you can", "Neutral", "Reverse"],
     "A high gear helps you avoid wheelspin. Move off in second gear if your car allows."),
    ("The rear of your car skids to the right. What should you do?", "Steer to the right to recover", ["Steer to the left", "Brake hard", "Accelerate hard"],
     "Steer in the direction of the skid and avoid harsh braking or acceleration."),
    ("What should you do after driving through a flood?", "Test your brakes", ["Drive fast to dry the brakes", "Turn off the engine", "Check your oil"],
     "Drive slowly in a low gear through the water, then test your brakes gently."),
    ("When must you use your headlights?", "When visibility is seriously reduced, generally to less than 100 metres",
     ["Only between midnight and dawn", "Only on motorways", "Only when it rains"], "Use dipped headlights in poor visibility day or night; fog lights may be used when visibility is below 100 metres."),
    ("When should you switch off your fog lights?", "When visibility improves", ["Never; leave them on all night", "Only when you park", "When you reach a motorway"],
     "Fog lights can dazzle others and hide your brake lights when visibility is good."),
    ("What is coasting?", "Driving with the clutch pressed down or in neutral", ["Driving along the coast", "Driving with the handbrake on", "Driving in a high gear"],
     "Coasting reduces your control, especially downhill."),
    ("You are following a large vehicle. Why should you stay well back?", "To see past it and to be seen by its driver", ["To save fuel", "To avoid its exhaust", "Because it is the law to stay 50 metres back"],
     "If you cannot see its mirrors, the driver cannot see you."),
    ("What is the typical thinking distance at 50 mph?", "15 metres", ["9 metres", "38 metres", "24 metres"], "Thinking distance is about 0.3 metres for every mph."),
    ("Another vehicle pulls into the gap you have left in front of you. What should you do?", "Drop back to open the gap again",
     ["Close up to stop others cutting in", "Flash your headlights", "Overtake it at once"], "Keep a safe gap even if others take it."),
    ("Which road surface gives the longest stopping distance?", "Ice", ["Dry tarmac", "Wet tarmac", "Concrete"], "Stopping on ice can take ten times as far as on a dry road."),
    ("What should you do when a tailgater follows you closely?", "Increase the gap in front of you", ["Brake sharply to warn them", "Speed up", "Wave them past"],
     "A bigger gap ahead lets you slow down more gradually if you need to."),
]
SPEED_TF = [
    "the overall stopping distance at 30 mph on a dry road is about [23 metres|12 metres|36 metres|53 metres]",
    "the overall stopping distance at 40 mph on a dry road is about [36 metres|23 metres|53 metres|73 metres]",
    "the overall stopping distance at 50 mph on a dry road is about [53 metres|36 metres|73 metres|96 metres]",
    "the overall stopping distance at 60 mph on a dry road is about [73 metres|53 metres|96 metres|36 metres]",
    "the overall stopping distance at 70 mph on a dry road is about [96 metres|73 metres|53 metres|120 metres]",
    "the overall stopping distance at 20 mph on a dry road is about [12 metres|6 metres|23 metres|36 metres]",
    "stopping distances on wet roads can be [at least double|the same|half as long|ten times longer]",
    "stopping distances on icy roads can be up to [ten times longer|twice as long|three times longer|the same]",
    "in good conditions on fast roads you should leave at least a [two-second|one-second|five-second|ten-second] gap",
    "on wet roads you should leave at least a [four-second|two-second|one-second|three-second] gap",
    "doubling your speed makes braking distance about [four times longer|twice as long|the same|half as long]",
    "thinking distance is the distance travelled [before you start to brake|while you are braking|after you stop|while you signal]",
    "when your steering feels light in heavy rain you should [ease off the accelerator|brake hard|steer sharply|speed up]",
    "if the rear of your car skids to the right you should steer to the [right|left|centre|kerb]",
    "after driving through a flood you should [test your brakes|drive fast|check your tyre pressure|switch off the engine]",
    "you may use front or rear fog lights when visibility is less than about [100 metres|500 metres|1 kilometre|10 metres]",
    "coasting means driving [with the clutch down or in neutral|in top gear|with the handbrake on|downhill in first gear]",
    "in snow you should use the [highest gear you can|lowest gear you can|neutral position|reverse gear]",
    "if someone pulls into the gap in front of you, you should [drop back|close up|flash your lights|sound your horn]",
    "tiredness and alcohol make your thinking distance [longer|shorter|the same|zero]",
    "on ice, your tyres make [hardly any noise|more noise|a squealing noise|a clicking noise]",
    "when a tailgater is close behind you, you should [increase your gap to the vehicle ahead|brake sharply|speed up|move onto the hard shoulder]",
    "if you cannot see a large vehicle’s mirrors, [its driver cannot see you|you are at a safe distance|it is about to stop|you may overtake]",
]


def stopping(R, lv):
    v = R.choice(list(SD))
    th, br, tot, cl = SD[v]
    k = R.randrange(4)
    others = [SD[x] for x in SD if x != v]
    if k == 0:
        a = "%d metres" % tot
        w = near(R, ["%d metres" % o[2] for o in others] + ["%d metres" % (tot * 2)], a)
        return item("What is the typical overall stopping distance for a car at %d mph on a dry road?" % v, a, w,
                    "Thinking distance %d m + braking distance %d m = %d m (about %d car lengths)." % (th, br, tot, cl))
    if k == 1:
        a = "%d metres" % th
        w = near(R, ["%d metres" % o[0] for o in others] + ["%d metres" % br], a)
        return item("What is the typical thinking distance at %d mph?" % v, a, w, "Thinking distance is about 0.3 m per mph: %d m at %d mph." % (th, v))
    if k == 2:
        a = "%d metres" % br
        w = near(R, ["%d metres" % o[1] for o in others] + ["%d metres" % th], a)
        return item("What is the typical braking distance at %d mph on a dry road?" % v, a, w, "At %d mph braking distance is about %d m; with thinking distance %d m the total is %d m." % (v, br, th, tot))
    a = "About %d car lengths" % cl
    w = near(R, ["About %d car lengths" % o[3] for o in others], a)
    return item("About how many car lengths is the overall stopping distance at %d mph on a dry road?" % v, a, w,
                "%d m is about %d car lengths (using 4 m per car)." % (tot, cl))


def conditions(R, lv):
    v = R.choice([20, 30, 40, 50, 60, 70])
    tot = SD[v][2]
    road = R.choice([("wet", 2, "at least double"), ("icy", 10, "up to ten times longer")])
    nm, f, txt = road
    a = "About %d metres or more" % (tot * f) if f == 2 else "Up to about %d metres" % (tot * f)
    w = ["About %d metres" % tot, "About %d metres" % (tot // 2), ("Up to about %d metres" % (tot * 10)) if f == 2 else "About %d metres or more" % (tot * 2)]
    return item("On a dry road a car needs about %d metres to stop from %d mph. About how far might it need on a %s road?" % (tot, v, nm), a, w,
                "Stopping distances are %s on %s roads." % (txt, nm))


def gap(R, lv):
    v = R.choice([30, 40, 50, 60, 70])
    ms = v * 0.447
    sec = R.choice([(2, "dry"), (4, "wet")])
    s, cond = sec
    d = int(round(ms * s))
    a = "About %d metres" % d
    w = ["About %d metres" % int(round(ms * x)) for x in (1, 8, 3) if int(round(ms * x)) != d][:3]
    return item("At %d mph a car travels about %d metres every second. On a %s road you keep a %d-second gap. About how big is that gap?" % (v, int(round(ms)), cond, s), a, w,
                "%d seconds × about %d metres per second ≈ %d metres. Leave at least 2 seconds on dry roads and 4 on wet roads." % (s, int(round(ms)), d))


# ================================================================ motorways
MOTOR_QA = [
    ("Which of these may NOT use a motorway?", "A learner motorcyclist", ["A car with a full licence holder", "A coach", "A lorry"],
     "Pedestrians, cyclists, horse riders, learner motorcyclists, motorcycles under 50 cc and some slow vehicles are not allowed."),
    ("When can a learner car driver drive on a motorway in Great Britain?", "With an approved driving instructor in a car with dual controls",
     ["With any full licence holder", "Never, under any circumstances", "Only at night"], "Since 2018 learner drivers may have motorway lessons with an approved driving instructor in a dual-controlled car."),
    ("How should you join a motorway from a slip road?", "Use the slip road to match the speed of traffic and give way to traffic already on the motorway",
     ["Stop at the end of the slip road and wait", "Drive straight into the right-hand lane", "Expect traffic to move over for you"],
     "Join where there is a safe gap; do not cross solid white lines that separate lanes."),
    ("Which lane should you normally drive in on a motorway?", "The left-hand lane", ["The middle lane", "The right-hand lane", "The hard shoulder"],
     "Keep left unless you are overtaking, then return to the left when it is safe."),
    ("When may you overtake on the left on a motorway?", "When traffic in the right-hand lanes is moving more slowly in queues",
     ["Whenever the left lane is clear", "Never, under any circumstances", "When the car in front is going below 70 mph"],
     "You must not move to the left to overtake, but in congested traffic you may keep up with your lane even if it passes vehicles on your right."),
    ("What is the hard shoulder for?", "Emergencies only, unless signs open it as a running lane", ["Overtaking slow traffic", "Resting when you are tired", "Making phone calls"],
     "On some smart motorways the hard shoulder is opened as a lane; when it is not, use it only in an emergency."),
    ("You break down on a motorway with a hard shoulder. Where should you wait?", "Away from the carriageway, behind the safety barrier if possible",
     ["In the car with your seat belt on", "At the back of your car", "On the hard shoulder next to the traffic"],
     "Leave by the left-hand door, take passengers with you, and keep animals in the car unless it is an emergency."),
    ("How do you find the nearest emergency telephone on a motorway?", "Follow the arrow on the marker posts", ["Walk across the carriageway", "Wait for a passing car", "Walk the opposite way to traffic"],
     "Emergency telephones are free and connect directly to the motorway control centre."),
    ("What should you do if you miss your exit on a motorway?", "Go on to the next exit", ["Reverse along the hard shoulder", "Make a U-turn", "Stop and wait for a gap"],
     "You must not reverse, cross the central reservation or drive against the traffic."),
    ("What does a red X above a lane on a smart motorway mean?", "The lane is closed; do not drive in it", ["Slow down to 40 mph", "The lane is for buses", "Speed camera ahead"],
     "Move out of the lane safely. Driving in a lane under a red X is an offence."),
    ("On a smart motorway with no hard shoulder, where should you stop in an emergency?", "In an emergency area if you can reach one", ["In the left lane", "On the central reservation", "On a slip road"],
     "Emergency areas are marked with blue signs and an orange SOS telephone. If you cannot reach one, move as far left as you can and switch on your hazard lights."),
    ("What is the speed limit for a car towing a trailer on a motorway?", "60 mph", ["70 mph", "50 mph", "40 mph"],
     "Cars towing caravans or trailers may also not use the right-hand lane of a motorway with three or more lanes, unless lanes are closed."),
    ("Which vehicles may not use the right-hand lane of a motorway with three or more lanes?", "Vehicles towing trailers and goods vehicles over 7.5 tonnes",
     ["Motorcycles", "Cars with passengers", "Coaches under 12 metres long"], "These vehicles may only use the right-hand lane when lanes ahead are closed."),
    ("You feel tired on a motorway. What should you do?", "Leave at the next exit or service area and rest",
     ["Stop on the hard shoulder for a sleep", "Open the window and drive faster", "Drive in the middle lane"], "You may not stop on the hard shoulder to rest."),
    ("Something falls from your car onto a motorway. What should you do?", "Stop on the hard shoulder and use an emergency telephone", ["Run onto the carriageway to get it", "Stop in the lane", "Reverse to collect it"],
     "Never try to recover anything from the carriageway yourself."),
    ("What are the white lines with chevrons between the slip road and the motorway for?", "To separate traffic; you must not enter them when they have a solid border",
     ["Parking", "Overtaking", "Emergency vehicles only"], "Do not cross them to join or leave."),
    ("A traffic officer waves you down on a motorway. What must you do?", "Obey their signals", ["Ignore them; only police can stop you", "Flash your lights", "Drive round them"],
     "National Highways traffic officers can stop and direct traffic on motorways and some A roads."),
    ("How should you rejoin a motorway from the hard shoulder?", "Build up speed on the hard shoulder and move out into a safe gap",
     ["Pull straight out into the left lane", "Reverse to the last slip road", "Wait for a lorry to let you in"], "Watch out for other vehicles stopped on the hard shoulder."),
    ("Why should you look well ahead on a motorway?", "Traffic moves fast and you need time to react to hazards", ["To read adverts", "To save fuel", "To find the services"],
     "Look well ahead and check your mirrors often."),
    ("In a motorway contraflow system, what should you expect?", "Narrow lanes and a lower speed limit", ["Wider lanes", "No speed limit", "Traffic going the same way on both sides"],
     "Keep a safe gap and do not change lanes unless signs tell you to."),
    ("On a motorway, where should you look for signs telling you about lane closures and limits?", "On overhead gantries and at the roadside", ["Only on the road surface", "Only on the radio", "Only at service areas"],
     "Signs on gantries apply to the lanes below them."),
]
MOTOR_TF = [
    "on a motorway you should normally drive in the [left-hand lane|middle lane|right-hand lane|hard shoulder]",
    "learner car drivers may drive on a motorway only with [an approved driving instructor in a dual-controlled car|any adult|a friend aged 21|nobody]",
    "learner motorcyclists are [not allowed on motorways|allowed on motorways|allowed in the left lane|allowed at night]",
    "when you join a motorway you must give way to [traffic already on the motorway|traffic on the slip road|lorries only|no one]",
    "if you miss your exit on a motorway you should [go on to the next exit|reverse on the hard shoulder|make a U-turn|stop and wait]",
    "the hard shoulder is for [emergencies only, unless signs open it as a lane|overtaking|resting|making phone calls]",
    "if you break down on the hard shoulder you should leave the car by the [left-hand door|right-hand door|boot|sunroof]",
    "the arrow on a motorway marker post points to the [nearest emergency telephone|next exit|services|police station]",
    "a red X above a motorway lane means [the lane is closed|reduce speed to 50 mph|bus lane|speed camera]",
    "on a smart motorway, an emergency area has [a blue sign with an orange SOS telephone|a red sign|a brown sign|a yellow sign]",
    "a car towing a trailer on a motorway may go at up to [60 mph|70 mph|50 mph|40 mph]",
    "a car towing a trailer may not use the [right-hand lane of a motorway with three or more lanes|left-hand lane|slip roads|services]",
    "if you feel tired on a motorway you should [leave at the next exit or services|stop on the hard shoulder|speed up|open the window]",
    "if something falls from your car on a motorway you should [use an emergency telephone|fetch it yourself|reverse to it|stop in the lane]",
    "you may overtake on the left on a motorway when [traffic in the right-hand lanes is moving more slowly in queues|the left lane is empty|you are late|it is dark]",
    "to rejoin a motorway from the hard shoulder you should [build up speed on the hard shoulder first|pull straight out|reverse|wait for a gap of one second]",
    "traffic officers on motorways [can stop and direct traffic|have no powers|only deal with litter|only work at night]",
    "in a motorway contraflow you should expect [narrow lanes and lower speed limits|no speed limit|wider lanes|only one-way traffic]",
    "you must not [reverse or make U-turns|use the left lane|overtake on the right|use dipped headlights] on a motorway",
    "after overtaking on a motorway you should [return to the left lane when it is safe|stay in the right lane|use the hard shoulder|slow down at once]",
    "goods vehicles over 7.5 tonnes have a motorway limit of [60 mph|70 mph|50 mph|56 mph]",
]


def who_motorway(R, lv):
    ok = ["a car driver with a full licence", "a coach", "a lorry", "a car towing a caravan", "a learner car driver with an approved instructor in a dual-controlled car",
          "a motorcyclist with a full licence on a 125 cc bike", "a van driver"]
    no = ["a cyclist", "a horse rider", "a pedestrian", "a learner motorcyclist", "a rider of a 49 cc moped", "a learner car driver with a parent",
          "a powered wheelchair user", "a slow farm tractor"]
    if R.random() < 0.5:
        a = R.choice(no)
        w = R.sample(ok, 3)
        return item("Which of these is NOT allowed on a motorway?", cap(a), [cap(x) for x in w],
                    "Not allowed: pedestrians, cyclists, horse riders, learner motorcyclists, motorcycles under 50 cc, powered wheelchairs, slow vehicles and learner car drivers without an approved instructor in a dual-controlled car.")
    a = R.choice(ok)
    w = R.sample(no, 3)
    return item("Which of these is allowed to use a motorway?", cap(a), [cap(x) for x in w],
                "Learner car drivers may only use motorways with an approved driving instructor in a car with dual controls.")


def lane_mway(R, lv):
    veh = R.choice([("a car", True), ("a car towing a caravan", False), ("a lorry over 7.5 tonnes", False), ("a motorcycle", True), ("a car towing a trailer", False), ("a coach 11 metres long", True)])
    lanes = R.choice([2, 3, 4])
    v, may = veh
    if lanes == 2:
        may = True
    a = "Yes, to overtake, then move back left" if may else "No, not while all lanes are open"
    w = ["No, not while all lanes are open", "Yes, to overtake, then move back left", "Yes, and it may stay there", "Only at night"]
    w = [x for x in w if x != a]
    return item("You are driving %s on a motorway with %d lanes in each direction. May you use the right-hand lane?" % (v, lanes), a, w,
                "On motorways with three or more lanes, vehicles towing trailers, goods vehicles over 7.5 tonnes and some large vehicles may not use the right-hand lane unless lanes are closed. "
                "Everyone should keep left unless overtaking.")


BREAK = ["Move onto the hard shoulder or into an emergency area and switch on hazard lights", "Leave the car by the left-hand door with your passengers",
         "Wait behind the safety barrier, away from the traffic", "Call for help using an emergency telephone or your mobile phone"]


def breakdown(R, lv):
    i = R.randrange(1, 4)
    a = BREAK[i]
    w = [BREAK[j] for j in range(4) if j != i]
    return item("Your car breaks down on a motorway with a hard shoulder. You have already done this: “%s”. Which step comes next?" % BREAK[i - 1], a, w,
                "Pull onto the hard shoulder with hazard lights on, get out on the left side, wait behind the barrier and call for help.")


# ================================================================ overtaking, lanes and parking
PASS_QA = [
    ("Before overtaking, what should you ask yourself first?", "Is it necessary and is it safe?", ["Can I go faster than the speed limit?", "Will the other driver let me?", "Is anyone watching?"],
     "Only overtake when you can see far enough ahead and there is time to finish without causing others to slow down or swerve."),
    ("On which side should you normally overtake?", "The right", ["The left", "Either side", "The side with more room"],
     "Overtake on the right, except when the vehicle ahead is signalling right and there is room, in queues where the right lane is slower, or in one-way streets."),
    ("When may you overtake on the left?", "When the vehicle in front is signalling to turn right and there is room",
     ["Whenever the left side is clear", "When you are late", "When the vehicle in front is going slower than the limit"], "Watch for cyclists and pedestrians on the left."),
    ("How much room should you leave when overtaking a cyclist at up to 30 mph?", "At least 1.5 metres", ["At least 50 centimetres", "At least 1 metre", "At least 5 metres"],
     "Leave at least 1.5 m at speeds up to 30 mph, and more at higher speeds."),
    ("How should you pass a horse and rider?", "At no more than 10 mph, leaving at least 2 metres", ["Quickly, to get past them", "At 20 mph, leaving 1 metre", "Sounding your horn to warn them"],
     "Pass wide and slow, and do not rev your engine."),
    ("How much room should you leave when passing a pedestrian walking in the road?", "At least 2 metres, passing at low speed", ["At least 50 centimetres", "At least 1 metre", "No room is needed"],
     "Allow at least 2 metres and drive slowly."),
    ("Where should you NOT overtake?", "On the approach to a junction or a bend", ["On a straight road with a clear view", "On a dual carriageway", "On a motorway"],
     "Do not overtake near junctions, bends, hill crests, pedestrian crossings, school crossing patrols or where the road narrows."),
    ("Someone is overtaking you. What should you do?", "Keep a steady speed and slow down if needed to let them in", ["Speed up so they cannot pass", "Move towards the centre of the road", "Brake sharply"],
     "Never make it harder for someone to overtake."),
    ("You want to overtake a long lorry. What should you do?", "Hang back to get a clear view, then make sure you have plenty of room to pass",
     ["Drive close behind it before pulling out", "Pull out as close to it as possible", "Flash your headlights so it moves over"], "Long vehicles take longer to pass."),
    ("How close may you park to a junction?", "Not within 10 metres, unless in a marked parking space", ["Not within 2 metres", "As close as you like", "Not within 100 metres"],
     "Parking near a junction blocks the view of other drivers."),
    ("When you park on a downhill slope next to a kerb, how should you leave your car?", "Parking brake on, reverse gear selected and wheels turned towards the kerb",
     ["Parking brake on, first gear and wheels turned away from the kerb", "In neutral with wheels straight", "With the engine running"],
     "Downhill: reverse gear and wheels towards the kerb. Uphill: a forward gear and wheels away from the kerb. Automatic cars: “park”."),
    ("When you park on an uphill slope next to a kerb, how should you leave your car?", "Parking brake on, a forward gear selected and wheels turned away from the kerb",
     ["Parking brake on, reverse gear and wheels towards the kerb", "In neutral with wheels straight", "With the engine running"],
     "If the car moves, the wheels will roll into the kerb."),
    ("At night, which way must your car face when parked on a road?", "In the direction of the traffic flow, unless in a recognised parking space",
     ["Either way", "Against the traffic", "Towards the nearest junction"], "Your rear reflectors then face approaching traffic."),
    ("When must you use parking lights at night?", "When parked on a road with a speed limit over 30 mph", ["Always when parked anywhere", "Only in car parks", "Never"],
     "On roads with a limit of 30 mph or less you may park without lights if you follow the rules about junctions and the direction you face."),
    ("How should you open your car door when parked on a road?", "Use the hand on the far side of the door so you turn and look behind (the Dutch Reach)",
     ["Push it open quickly", "Open it while still moving", "Open it without looking"], "Check for cyclists, motorcyclists and pedestrians before opening the door."),
    ("Where must you not park in London, and should not park elsewhere unless signs allow it?", "On the pavement", ["In a marked bay", "In a car park", "On a driveway with permission"],
     "Parking on the pavement can block wheelchair users, pushchairs and people with sight loss."),
    ("Where should you never park?", "On a pedestrian crossing or its zigzag lines", ["In a marked bay", "On your own drive", "In a car park"],
     "Also never on a bend, near a school entrance, at a bus stop, on a cycle lane during its hours, or where emergency vehicles need access."),
    ("Before reversing, what should you do?", "Look all round, including the blind spots", ["Check only your rear-view mirror", "Sound your horn", "Switch on your hazard lights"],
     "Reverse slowly and no further than you need to; get help if you cannot see."),
    ("What should you do when you leave your car parked?", "Switch off the engine and headlights, and apply the parking brake", ["Leave the engine running to keep warm", "Leave the keys in", "Leave it in neutral without the brake"],
     "You must not leave a vehicle with the engine running on a public road."),
    ("Which lane should you use on a dual carriageway with two lanes?", "The left-hand lane, unless overtaking or turning right", ["The right-hand lane", "Either lane", "The lane with less traffic"],
     "Keep to the left and use the right lane to overtake or turn right."),
    ("When should you not use your horn in a built-up area?", "Between 11.30 pm and 7 am", ["Between 7 am and 11.30 pm", "Only on Sundays", "Never; it is always allowed"],
     "You also must not use it while stationary unless a moving vehicle poses a danger."),
    ("What should you do if a vehicle with flashing amber beacons is ahead of you?", "Slow down; it is a slow-moving vehicle", ["Overtake at once", "Stop behind it", "Flash your headlights"],
     "Amber beacons are used by slow vehicles, such as road gritters and breakdown recovery trucks."),
]
PASS_TF = [
    "you should normally overtake on the [right|left|either side|side with more room]",
    "you may overtake on the left when the vehicle in front is [signalling to turn right and there is room|going slowly|a bus|a taxi]",
    "when overtaking a cyclist at up to 30 mph you should leave at least [1.5 metres|50 centimetres|1 metre|3 metres]",
    "you should pass horses at no more than [10 mph|20 mph|30 mph|5 mph]",
    "you should leave at least [2 metres|1 metre|50 centimetres|5 metres] when passing a horse",
    "you should not overtake [near a junction or on a bend|on a straight clear road|on a motorway|on a dual carriageway]",
    "when someone overtakes you, you should [keep a steady speed or slow down|speed up|move to the centre|brake sharply]",
    "you must not park within [10 metres|2 metres|50 metres|100 metres] of a junction, except in a marked space",
    "on a downhill slope you should turn your wheels [towards the kerb|away from the kerb|straight ahead|either way]",
    "on an uphill slope you should turn your wheels [away from the kerb|towards the kerb|straight ahead|either way]",
    "when parked at night on a road your car should face [in the direction of the traffic|against the traffic|towards a junction|either way]",
    "you must use parking lights at night on roads with a speed limit [over 30 mph|of 30 mph or less|of 20 mph|of any kind]",
    "the Dutch Reach means opening your door with [the hand on the far side|your right hand only|your foot|your elbow]",
    "you must not park on the pavement [in London|anywhere in the country|on Sundays only|in car parks]",
    "before reversing you should [look all round|check only the mirror|sound your horn|switch on hazard lights]",
    "when you leave your car you must not leave [the engine running|the doors locked|the handbrake on|the lights off]",
    "you must not use your horn in a built-up area between [11.30 pm and 7 am|7 am and 11.30 pm|midnight and noon|6 pm and 6 am]",
    "flashing amber beacons on a vehicle mean it is [slow-moving|an emergency vehicle|a doctor on call|a police car]",
    "on a two-lane dual carriageway you should normally use the [left-hand lane|right-hand lane|either lane|hard shoulder]",
    "you should not park [opposite or within 10 metres of a junction|in a marked bay|on your own drive|in a car park]",
    "you should never reverse [further than necessary|slowly|with care|while looking round]",
]

PLACES_NO = ["on a bend", "on the brow of a hill", "near a school entrance", "at a bus stop", "on zigzag lines at a pedestrian crossing",
             "within 10 metres of a junction", "opposite a traffic island", "on a dropped kerb", "in front of a fire station entrance",
             "on a level crossing", "in a cycle lane during its hours", "where you would block a driveway", "on double red lines"]
PLACES_OK = ["in a marked parking bay with no time limit", "in a car park", "on your own driveway", "on a single yellow line outside the times shown",
             "on a quiet residential road with no restrictions, well away from junctions"]


def park_ok(R, lv):
    if R.random() < 0.55:
        a = R.choice(PLACES_NO)
        w = R.sample(PLACES_OK, 3)
        return item("Where should you NOT park?", cap(a), [cap(x) for x in w], "You should not park %s. It can block the view or access of others." % a)
    a = R.choice(PLACES_OK)
    w = R.sample(PLACES_NO, 3)
    return item("Which is the most suitable place to park?", cap(a), [cap(x) for x in w], "The other places are not allowed or not safe.")


def hill_park(R, lv):
    d = R.choice(["uphill", "downhill"])
    kerb = R.random() < 0.8
    gearbox = R.choice(["manual", "automatic"])
    if gearbox == "automatic":
        a = "Parking brake on, selector in “park”, wheels turned %s the kerb" % ("away from" if d == "uphill" else "towards")
    else:
        a = "Parking brake on, %s, wheels turned %s the kerb" % ("a forward gear" if d == "uphill" else "reverse gear", "away from" if d == "uphill" else "towards")
    if not kerb:
        return None
    w = ["Parking brake on, %s, wheels turned %s the kerb" % (g, t) for g in ("a forward gear", "reverse gear", "neutral") for t in ("away from", "towards")]
    w += ["Parking brake on, selector in “park”, wheels turned %s the kerb" % t for t in ("away from", "towards")]
    w = [x for x in w if x != a]
    R.shuffle(w)
    return item("You park your %s car facing %s next to a kerb. How should you leave it?" % (gearbox, d), a, w[:3],
                "Uphill: forward gear and wheels away from the kerb. Downhill: reverse gear and wheels towards the kerb. With an automatic, select “park”. Always apply the parking brake firmly.")


def pass_room(R, lv):
    who = [("a cyclist", "At least 1.5 metres", "at speeds up to 30 mph, and more at higher speeds"),
           ("a motorcyclist", "At least 1.5 metres", "at speeds up to 30 mph, and more at higher speeds"),
           ("a horse and rider", "At least 2 metres, at no more than 10 mph", "and do not rev your engine or sound your horn"),
           ("a horse-drawn carriage", "At least 2 metres, at no more than 10 mph", "and be ready to stop"),
           ("a pedestrian walking in the road", "At least 2 metres, at low speed", "and wait behind if there is not enough room")]
    w_, a, e = R.choice(who)
    ws = ["At least 1.5 metres", "At least 2 metres, at no more than 10 mph", "At least 2 metres, at low speed", "At least 50 centimetres", "At least 1 metre at any speed"]
    ws = [x for x in ws if x != a]
    R.shuffle(ws)
    return item("You are overtaking %s on a road with a 30 mph limit. How much room should you leave?" % w_, a, ws[:3],
                "The Highway Code (2022): %s %s." % (a.lower(), e))


NOOVER = ["on the approach to a bend", "near the top of a hill", "at a pedestrian crossing", "where the road narrows", "near a school crossing patrol",
          "where there are double white lines with a solid line on your side", "on the approach to a junction", "when a vehicle ahead is slowing for a crossing",
          "in a queue of traffic approaching a junction", "when you would have to cross into a bus lane in its hours"]
OKOVER = ["on a straight road with a long clear view and no junctions", "on a dual carriageway with a clear right-hand lane",
          "where a broken white line is on your side and you can see far ahead", "on a motorway when the lane to your right is clear"]


def overtake_ok(R, lv):
    if R.random() < 0.6:
        a = R.choice(NOOVER)
        w = R.sample(OKOVER, 3)
        return item("In which of these places should you NOT overtake?", cap(a), [cap(x) for x in w],
                    "Do not overtake where you cannot see far enough ahead, near junctions, crossings and narrowing roads, or where a solid white line is on your side.")
    a = R.choice(OKOVER)
    w = R.sample(NOOVER, 3)
    return item("Which of these is the safest place to overtake?", cap(a), [cap(x) for x in w], "Overtake only where you can see far enough ahead to do it safely.")


def ms(v):
    return v * 0.447


def distract(R, lv):
    v = R.choice(range(20, 75, 5))
    t = R.choice([1, 2, 3, 4, 5])
    what = R.choice(["glance at a text message", "look at the sat nav", "turn round to speak to a passenger", "change the radio station", "look at an advert by the road"])
    d = int(round(ms(v) * t))
    a = "About %d metres" % d
    cand = [int(round(ms(v) * x)) for x in (t + 1, t + 2, max(1, t - 1), t * 3) if x != t] + [int(round(ms(v)))]
    w = []
    for x in cand:
        if x != d and "About %d metres" % x not in w:
            w.append("About %d metres" % x)
    if len(w) < 3:
        return None
    return item("At %d mph a car travels about %d metres every second. You %s for %d second%s. About how far do you travel without looking at the road?" % (
        v, int(round(ms(v))), what, t, "" if t == 1 else "s"), a, w[:3],
        "%d × %d ≈ %d metres, a long way to travel without seeing the road. Keep your eyes on the road and do not use a hand-held phone." % (t, int(round(ms(v))), d))


def gap_check(R, lv):
    sec = R.choice([0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6])
    road = R.choice([("dry", 2), ("wet", 4), ("icy", 20)])
    v = R.choice(range(30, 75, 5))
    ok = sec >= road[1]
    need = {"dry": "at least two seconds", "wet": "at least four seconds", "icy": "far more than on a dry road (up to ten times the distance)"}[road[0]]
    a = "Yes, it is enough" if ok else "No, you should drop back"
    w = ["No, you should drop back", "Yes, it is enough", "Yes, but only in daylight", "No, you should overtake"]
    w = [x for x in w if x != a]
    secs = ("%g second" % sec) + ("" if sec == 1 else "s")
    return item("You are driving at %d mph on a %s road. The car in front passes a lamp post and you reach it %s later. Is your gap big enough?" % (v, road[0], secs), a, w,
                "On a %s road you need %s." % (road[0], need))


def fog(R, lv):
    vis = R.choice([20, 30, 40, 50, 60, 70, 80, 90, 150, 200, 250, 300, 400, 500])
    k = R.randrange(2)
    if k == 0:
        ok = vis < 100
        a = "Yes, visibility is below 100 metres" if ok else "No, visibility is not seriously reduced enough"
        w = ["No, visibility is not seriously reduced enough", "Yes, visibility is below 100 metres", "Only if you are on a motorway", "Only if it is raining as well"]
        w = [x for x in w if x != a]
        return item("Fog lets you see about %d metres ahead. May you switch on your fog lights?" % vis, a, w,
                    "Use fog lights when visibility is seriously reduced, generally to less than 100 metres, and switch them off when it improves.")
    v = R.choice([30, 40, 50, 60, 70])
    stop = {30: 23, 40: 36, 50: 53, 60: 73, 70: 96}[v]
    ok = stop <= vis
    a = "Yes, you could stop within the distance you can see" if ok else "No, you could not stop within the distance you can see"
    w = ["No, you could not stop within the distance you can see", "Yes, you could stop within the distance you can see", "Yes, if you use full beam", "Yes, if you keep close to the car in front"]
    w = [x for x in w if x != a]
    return item("In fog you can see %d metres ahead. Your dry-road stopping distance at %d mph is about %d metres. Is %d mph a safe speed?" % (vis, v, stop, v), a, w,
                "You should always be able to stop within the distance you can see to be clear. In fog the road may also be wet, making stopping distances longer.")


def think_dist(R, lv):
    v = R.choice(range(20, 75, 5))
    t = R.choice([0.7, 1.0, 1.5, 2.0, 2.5])
    d = int(round(ms(v) * t))
    a = "About %d metres" % d
    cand = [int(round(ms(v) * x)) for x in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0) if x != t]
    w = []
    for x in cand:
        if x != d and "About %d metres" % x not in w:
            w.append("About %d metres" % x)
    R.shuffle(w)
    why = R.choice(["you are tired", "you are distracted", "you have taken a cold medicine that makes you drowsy", "you are alert"])
    return item("At %d mph a car travels about %d metres every second. Because %s, your reaction time is %g seconds. About how far do you travel before you start to brake?" % (
        v, int(round(ms(v))), why, t), a, w[:3], "%g × %d ≈ %d metres. Tiredness, alcohol, drugs and distractions make reaction time and thinking distance longer." % (t, int(round(ms(v))), d))


# ---------- motorways ----------
def mway_speed(R, lv):
    veh = R.choice([("a car", 70), ("a car towing a caravan", 60), ("a motorcycle", 70), ("a lorry over 7.5 tonnes", 60), ("a car towing a trailer", 60)])
    v_, lim = veh
    gantry = R.choice([None, None, 60, 50, 40])
    eff = min(lim, gantry) if gantry else lim
    sp = R.choice([x for x in range(eff - 15, eff + 16, 5) if x > 20])
    ok = sp <= eff
    a = "Yes, the limit for you here is %d mph" % eff if ok else "No, the limit for you here is %d mph" % eff
    w = []
    for x in sorted({eff - 10, eff + 10, eff + 20, 70, 60, 50, 80} - {eff}, key=lambda x: R.random()):
        w.append(("Yes, the limit for you here is %d mph" % x) if sp <= x else ("No, the limit for you here is %d mph" % x))
    w = [x for x in dict.fromkeys(w) if x != a][:3]
    if len(w) < 3:
        return None
    g = " Gantry signs show %d mph in a red ring." % gantry if gantry else " No variable limit is shown."
    return item("You are driving %s at %d mph on a motorway.%s Are you within the limit?" % (v_, sp, g), a, w,
                "Motorway limits: 70 mph for cars and motorcycles, 60 mph for vehicles towing trailers and for goods vehicles over 7.5 tonnes. A limit in a red ring on a gantry is mandatory and lower limits always apply.")


SHOULDER = [("your car has a puncture", True), ("you feel tired and want a short sleep", False), ("you want to make a phone call", False),
            ("your engine warning light comes on and the engine loses power", True), ("you want to check your route on a map", False),
            ("a child in the car needs the toilet", False), ("the police signal you to stop there", True), ("a passenger suddenly becomes seriously ill", True),
            ("you want to let a dog out for a walk", False), ("smoke is coming from under the bonnet", True), ("you have missed your exit", False),
            ("a traffic officer directs you onto it", True)]


def shoulder(R, lv):
    s, ok = R.choice(SHOULDER)
    a = "Yes, this is an emergency or you have been told to" if ok else "No, leave at the next exit or services instead"
    w = ["No, leave at the next exit or services instead", "Yes, this is an emergency or you have been told to", "Yes, for up to 15 minutes", "Only at night"]
    w = [x for x in w if x != a]
    return item("You are on a motorway and %s. Should you stop on the hard shoulder?" % s, a, w,
                "The hard shoulder is only for emergencies, or when the police, traffic officers or signs tell you to stop.")


# ---------- overtaking and parking ----------
def park_dist(R, lv):
    m = R.choice([2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 15, 18, 20, 25, 30])
    bay = R.random() < 0.2
    ok = m >= 10 or bay
    a = "Yes" if ok else "No"
    where = "in a marked parking bay %d metres from a junction" % m if bay else "%d metres from a junction, with no parking bay" % m
    return item("You want to park %s. Is this allowed?" % where, a, ["No" if ok else "Yes", "Only at night", "Only with hazard lights on"],
                "You must not park opposite or within 10 metres of a junction, except in an authorised parking space.")


def night_park(R, lv):
    lim = R.choice([20, 30, 40, 50, 60])
    face = R.choice(["facing the same way as the traffic on your side", "facing against the traffic on your side"])
    near_j = R.choice([5, 8, 15, 20, 30])
    need = lim > 30 or face.startswith("facing against") or near_j < 10
    a = "Yes, you need parking lights" if need else "No, you may park without lights"
    w = ["No, you may park without lights", "Yes, you need parking lights", "Only full headlights will do", "Only hazard lights are needed"]
    w = [x for x in w if x != a]
    return item("At night you park on a road with a %d mph limit, %s, %d metres from a junction. Do you need parking lights?" % (lim, face, near_j), a, w,
                "Parking lights are needed on roads with a limit over 30 mph. On 30 mph roads or slower you may park without lights if you face the direction of traffic and are at least 10 metres from a junction.")


def pass_speed(R, lv):
    who = R.choice(["a cyclist", "a motorcyclist"])
    v = R.choice([20, 25, 30, 40, 50, 60])
    if v <= 30:
        a = "At least 1.5 metres"
    else:
        a = "More than 1.5 metres"
    w = [x for x in ["At least 1.5 metres", "More than 1.5 metres", "At least 50 centimetres", "At least 1 metre", "No set amount"] if x != a]
    R.shuffle(w)
    return item("You are about to overtake %s at %d mph. How much room should you leave?" % (who, v), a, w[:3],
                "Leave at least 1.5 metres at speeds up to 30 mph, and give them more space when overtaking at higher speeds.")


LANES_SIT = [("you are cruising and the left-hand lane is clear", "keep"), ("you are overtaking a slower vehicle", "over"),
             ("you have just finished overtaking and there is a safe gap on your left", "back"), ("signs show the two left-hand lanes are closed ahead", "closed")]
VEH = [("a car", True), ("a car towing a caravan", False), ("a lorry over 7.5 tonnes", False), ("a motorcycle", True), ("a car towing a trailer", False),
       ("a coach 11 metres long", True), ("a van", True), ("a motorhome", True)]


def lane_scene(R, lv):
    v, big_ok = R.choice(VEH)
    lanes = R.choice([2, 3, 4])
    sit, k = R.choice(LANES_SIT)
    if k == "keep":
        a = "The left-hand lane"
    elif k == "back":
        a = "Move back to the lane on your left"
    elif k == "closed":
        a = "Move into the open lane on the right in good time, even if it is the right-hand lane"
    else:
        a = "Overtake in the lane to the right, then move back" if (big_ok or lanes == 2) else "Overtake using the middle lane, not the right-hand lane"
    opts = ["The left-hand lane", "Move back to the lane on your left", "Move into the open lane on the right in good time, even if it is the right-hand lane",
            "Overtake in the lane to the right, then move back", "Overtake using the middle lane, not the right-hand lane", "Stay in the right-hand lane",
            "Use the hard shoulder", "Stay in whichever lane you like"]
    w = [x for x in opts if x != a]
    R.shuffle(w)
    if k == "over" and lanes == 2:
        w = [x for x in w if "middle lane" not in x]
    return item("You are driving %s on a motorway with %d lanes in each direction and %s. What should you do?" % (v, lanes, sit), a, w[:3],
                "Keep left unless overtaking, and move back when it is safe. On motorways with three or more lanes, vehicles towing trailers and goods vehicles over 7.5 tonnes "
                "must not use the right-hand lane unless lanes ahead are closed.")


def mway_gap(R, lv):
    v = R.choice([50, 55, 60, 65, 70])
    road = R.choice([("dry", 2), ("wet", 4)])
    gap_m = R.choice(range(10, 130, 5))
    sec = gap_m / ms(v)
    ok = sec >= road[1]
    a = "Yes, it is at least %d seconds" % road[1] if ok else "No, it is less than %d seconds" % road[1]
    w = ["No, it is less than %d seconds" % road[1], "Yes, it is at least %d seconds" % road[1], "Yes, any gap over 10 metres is enough", "No, you should stay 1 mile back"]
    w = [x for x in w if x != a]
    ahead = R.choice(["a car", "a lorry", "a coach", "a van"])
    return item("On a %s motorway you follow %s at %d mph (about %d metres per second), leaving a gap of %d metres. Is the gap big enough?" % (road[0], ahead, v, int(round(ms(v))), gap_m), a, w,
                "%d ÷ %d ≈ %.1f seconds. You need at least %d seconds on a %s road." % (gap_m, int(round(ms(v))), sec, road[1], road[0]))


SMART = [("on a smart motorway with no hard shoulder, and an emergency area is half a mile ahead", "Drive on to the emergency area if you can do so safely"),
         ("on a smart motorway with no hard shoulder, and the car will not move any further", "Switch on hazard lights and call 999 if you cannot get out safely"),
         ("on a motorway with a hard shoulder", "Move onto the hard shoulder and switch on hazard lights"),
         ("on a smart motorway with no hard shoulder, and the next exit is just ahead", "Leave at the exit if you can do so safely"),
         ("on a slip road leaving the motorway", "Pull over as far left as you can and switch on hazard lights")]


def smart(R, lv):
    prob = R.choice(["a puncture", "a warning light and loss of power", "smoke from the engine", "a strange noise and loss of power"])
    where, a = R.choice(SMART)
    w = [x[1] for x in SMART if x[1] != a] + ["Stop in the lane and walk to a phone", "Stay in the car with hazard lights off"]
    R.shuffle(w)
    return item("Your car develops %s while you are %s. What should you do?" % (prob, where), a, w[:3],
                "Try to get off the carriageway: an exit, an emergency area or the hard shoulder. If you stop in a live lane, keep your seat belt on and hazard lights on, and call 999.")


JS = ["a STOP sign and a solid white line", "a GIVE WAY sign and broken white lines", "broken white lines and no sign", "no signs or markings at a crossroads"]
JST = [("The main road is completely clear.", "clear"), ("A car is approaching on the main road from your right.", "car"),
       ("A cyclist is approaching on the main road from your left.", "bike"), ("A pedestrian is crossing the road you are coming out of.", "ped"),
       ("A car is coming towards you from the road opposite.", "opp")]
JA = {"stop_go": "Stop at the line, then go when you have checked it is clear", "go": "Go on without stopping, after looking carefully",
      "wait": "Wait until it has passed, then go when it is safe", "ped": "Wait for the pedestrian to finish crossing",
      "care": "Proceed with great care; no one has priority", "stop_wait": "Stop at the line and wait until it has passed"}


def junction_scene(R, lv):
    sign = R.choice(JS)
    st, k = R.choice(JST)
    if k == "opp" and not sign.startswith("no signs"):
        return None
    if k == "ped":
        r = "ped"
    elif sign.startswith("no signs"):
        r = "care"
    elif sign.startswith("a STOP"):
        r = "stop_go" if k == "clear" else "stop_wait"
    else:
        r = "go" if k == "clear" else "wait"
    a = JA[r]
    clash = {"stop_go": {"go"}, "go": {"stop_go"}, "wait": {"stop_wait"}, "stop_wait": {"wait"}, "ped": set(), "care": set()}[r]
    w = [v for x, v in JA.items() if x != r and x not in clash]
    R.shuffle(w)
    return item("You are waiting to come out of a side road at a junction with %s. %s What should you do?" % (sign, st), a, w[:3],
                "At a STOP sign you must always stop at the line. At GIVE WAY lines you need not stop if the road is clear. "
                "At unmarked crossroads no one has priority. Give way to pedestrians crossing the road you are leaving or entering.")


LANE_KIND = {"left only": {"left"}, "left and ahead": {"left", "ahead"}, "ahead only": {"ahead"}, "ahead and right": {"ahead", "right"}, "right only": {"right"}}
ORDERED = ["left only", "left and ahead", "ahead only", "ahead and right", "right only"]


def lane_arrows(R, lv):
    n = R.choice([2, 3, 4])
    idx = sorted(R.sample(range(5), n))
    lanes = [ORDERED[i] for i in idx]
    if lanes[0] not in ("left only", "left and ahead") or lanes[-1] not in ("ahead and right", "right only", "ahead only"):
        return None
    want = R.choice(["left", "ahead", "right"])
    ok = [i + 1 for i, l in enumerate(lanes) if want in LANE_KIND[l]]
    if not ok:
        return None
    names = ["lane %d" % i for i in ok]
    a = cap(" or ".join(names))
    opts = []
    for i in range(1, n + 1):
        opts.append(cap("lane %d" % i))
    import itertools
    for k in (2, 3):
        for c in itertools.combinations(range(1, n + 1), k):
            opts.append(cap(" or ".join("lane %d" % i for i in c)))
    w = [x for x in dict.fromkeys(opts) if x != a]
    R.shuffle(w)
    w.sort(key=lambda x: abs(x.count(" or ") - a.count(" or ")))
    if len(w) < 3:
        return None
    desc = "; ".join("lane %d: %s" % (i + 1, l) for i, l in enumerate(lanes))
    go = {"left": "turn left", "ahead": "go straight ahead", "right": "turn right"}[want]
    return item("You approach a junction with %d lanes. The arrows on the road show, from the left: %s. You want to %s. Which lane should you use?" % (n, desc, go), a, w[:3],
                "Get into the lane whose arrow shows your direction in good time. Lane 1 is the lane on the far left.")


UNITS = [
    U("junctions-and-roundabouts", 1, "Junctions, Roundabouts and Giving Way", "Junctions and Roundabouts",
      "Driving theory test practice on UK junctions and roundabouts: who gives way, lanes and signals at roundabouts, turning right, emerging and the 2022 Highway Code rules.",
      "Give way to the right at roundabouts", "Mirrors, signal, manoeuvre, turning left and right, emerging, roundabout lanes and signals, unmarked crossroads and giving way to people.",
      "Junctions, roundabouts and right of way, including the hierarchy of road users",
      ["Use <b>mirrors, signal, manoeuvre</b>. When turning, give way to <b>pedestrians crossing or waiting to cross</b> the road you turn into, and do not cut across cyclists.",
       "At a roundabout <b>give way to traffic from the right</b>. Left: signal left, left lane. Ahead: no signal, left lane. Right: signal right, right lane.",
       "Signal <b>left after passing the exit before yours</b>. At unmarked crossroads <b>no one</b> has priority."],
      [("You take the third exit, at 3 o’clock, on a roundabout. How do you approach and when do you signal left?",
        ["It is a right turn", "Approach in the right lane, signalling right", "Signal left after passing exit 2"], "Right lane, signal right, then signal left after exit 2")],
      ["Signalling left on the approach when going straight ahead.", "Cutting across a cyclist when turning left.", "Assuming you have priority at unmarked crossroads."],
      [("What changed in The Highway Code in 2022?", "It added a hierarchy of road users: those who can do the most harm have the greatest responsibility. Drivers should give way to people crossing or waiting to cross at junctions."),
       ("Do I always use the left lane to go straight on at a roundabout?", "Normally yes, unless road markings or signs show a different lane.")],
      dict(qa=JUNC_QA, tf=JUNC_TF, topic="junctions and roundabouts"),
      [(14, roundabout), (12, give_way), (10, junction_scene), (18, lane_arrows)]),
    U("speed-limits-and-stopping-distances", 2, "Speed, Stopping Distances and Safety Margins", "Stopping Distances",
      "Driving theory test practice on UK stopping distances, thinking and braking distance, the two-second rule, wet and icy roads, skids, fog and aquaplaning.",
      "Two seconds dry, four wet, ten times on ice", "Typical stopping distances from 20 to 70 mph, the two-second rule, wet and icy roads, skids, aquaplaning, fog lights and coasting.",
      "Safety margins: stopping distances, separation distances and driving in bad weather",
      ["Typical overall stopping distances: <b>20 mph 12 m, 30 mph 23 m, 40 mph 36 m, 50 mph 53 m, 60 mph 73 m, 70 mph 96 m</b>.",
       "Keep a <b>two-second gap</b> on dry roads, at least <b>four seconds</b> on wet roads; on ice stopping can take <b>ten times</b> as far.",
       "Overall stopping distance = <b>thinking distance + braking distance</b>. Doubling speed makes braking distance about four times longer."],
      [("About how far does a car travel in a two-second gap at 60 mph (about 27 metres per second)?", ["2 × 27"], "About 54 metres")],
      ["Thinking stopping distance doubles when speed doubles (braking distance goes up four times).", "Keeping a two-second gap on wet roads.", "Braking hard when the steering goes light in heavy rain."],
      [("How do I remember the stopping distances?", "Learn the thinking distance (0.3 m per mph) and the totals: 12, 23, 36, 53, 73, 96 metres for 20 to 70 mph."),
       ("When should I use fog lights?", "When visibility is seriously reduced, generally below 100 metres. Switch them off when it improves.")],
      dict(qa=SPEED_QA, tf=SPEED_TF, topic="stopping distances and safety margins"),
      [(16, stopping), (10, conditions), (12, gap), (16, distract), (16, gap_check), (14, fog), (16, think_dist)]),
    U("motorway-rules", 3, "Motorway Rules: Joining, Lanes, Breakdowns and Smart Motorways", "Motorway Rules",
      "Driving theory test practice on UK motorway rules: who may use them, joining, lane discipline, the hard shoulder, smart motorways, breakdowns and signals.",
      "Keep left unless overtaking", "Who may use motorways, joining from slip roads, lane use, overtaking, the hard shoulder, smart motorways, breakdowns and emergency telephones.",
      "Motorway rules, lane discipline and what to do in a breakdown",
      ["<b>Keep left</b> unless overtaking. Overtake on the right, then move back. Never reverse, make a U-turn or cross the central reservation.",
       "The <b>hard shoulder is for emergencies</b>. On smart motorways use an <b>emergency area</b> (blue sign, orange SOS phone); a <b>red X</b> closes a lane.",
       "Learner drivers may use motorways only with an <b>approved driving instructor</b> in a dual-controlled car."],
      [("You break down on a motorway with a hard shoulder. Where do your passengers wait?", ["Leave by the left-hand door", "Keep away from moving traffic"], "Behind the safety barrier, away from the carriageway")],
      ["Staying in the middle lane when the left lane is clear.", "Reversing on the hard shoulder after missing an exit.", "Waiting inside the car on the hard shoulder."],
      [("Can learner drivers go on a motorway?", "In Great Britain, learner car drivers may have motorway lessons with an approved driving instructor in a car with dual controls. Learner motorcyclists may not."),
       ("What should I do on a smart motorway with no hard shoulder if I break down?", "Get to an emergency area if you can. If not, move as far left as possible, switch on hazard lights and call 999 if you are in a live lane.")],
      dict(qa=MOTOR_QA, tf=MOTOR_TF, topic="motorways"),
      [(14, who_motorway), (10, lane_mway), (8, breakdown), (24, mway_speed), (12, shoulder), (22, lane_scene), (12, D1.gantry), (24, mway_gap), (12, smart)]),
    U("overtaking-lanes-and-parking", 4, "Overtaking, Lanes, Reversing and Parking", "Overtaking and Parking",
      "Driving theory test practice on overtaking safely, passing cyclists and horses, lane use, reversing, parking rules, hill parking and parking at night.",
      "Overtake only when you can see it is safe", "When and where to overtake, room for cyclists, horses and pedestrians, being overtaken, lanes, reversing and where and how to park.",
      "Overtaking, lane discipline, reversing and parking",
      ["Overtake on the <b>right</b>, only where you can see far enough ahead; never near junctions, bends, hill crests or crossings.",
       "Leave at least <b>1.5 m</b> when passing cyclists at up to 30 mph and at least <b>2 m</b> (at 10 mph or less) for horses and pedestrians.",
       "Do not park within <b>10 m of a junction</b>. Downhill: reverse gear, wheels <b>towards</b> the kerb. Uphill: forward gear, wheels <b>away</b> from the kerb."],
      [("You are passing a horse and rider. How fast and how close?", ["Slow to 10 mph or less", "Leave at least 2 metres"], "10 mph or less, at least 2 metres away")],
      ["Speeding up when being overtaken.", "Squeezing past cyclists with less than 1.5 m.", "Parking on the pavement or near junctions."],
      [("When can I overtake on the left?", "When the vehicle in front is signalling right and there is room, in slow queues where the right lane is slower, or in one-way streets."),
       ("Do I need lights when parked at night?", "Yes on roads with a limit over 30 mph. On roads of 30 mph or less you may park without lights if you face the direction of traffic and are at least 10 m from a junction.")],
      dict(qa=PASS_QA, tf=PASS_TF, topic="overtaking and parking"),
      [(14, park_ok), (12, hill_park), (12, pass_room), (14, overtake_ok), (12, park_dist), (18, night_park), (8, pass_speed), (24, D1.parking_scene)]),
]
