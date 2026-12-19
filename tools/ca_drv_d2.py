# -*- coding: utf-8 -*-
"""Canadian knowledge test practice, part 2: rules of the road (drv.py ca-on|ca-bc rules-of-the-road)."""
import drv
from sci_common import item
from us_dmv import near, cap
from ca_drv_p import P, fmt, rows


def pick3(R, opts, ans):
    w = [x for x in opts if x != ans]
    R.shuffle(w)
    return w[:3]


# ================================================================ right-of-way and intersections
ROW_QA = [
    ("Two vehicles arrive at an uncontrolled intersection at the same time. Who goes first?", "The vehicle on the right",
     ["The vehicle on the left", "The larger vehicle", "The faster vehicle"], "At an uncontrolled intersection, yield to the vehicle that arrives first; if you arrive at the same time, yield to the vehicle on your right."),
    ("At an all-way stop, who goes first?", "The first vehicle to come to a complete stop",
     ["The vehicle going straight", "The largest vehicle", "The vehicle on the left"], "Vehicles go in the order they stopped. If two stop at the same time, the one on the left yields to the one on the right."),
    ("You are turning left at a green light. An oncoming car is going straight. Who has the right-of-way?", "The oncoming car going straight",
     ["You, because you are turning", "Whoever sounds their horn first", "Neither; both must stop"], "Left-turning drivers must yield to oncoming traffic and to pedestrians."),
    ("You are entering a road from a private driveway or lane. Whom must you yield to?", "All traffic on the road and pedestrians on the sidewalk",
     ["Only traffic coming from the left", "Only trucks and buses", "No one, if you signal"], "Stop before the sidewalk, yield to pedestrians, then yield to traffic on the road."),
    ("Who has the right-of-way when you meet a pedestrian with a white cane or a guide dog?", "The pedestrian, always",
     ["You, if your light is green", "You, if the pedestrian is not in a crosswalk", "Whoever moves first"], "Always yield to people who are blind or partially sighted."),
    ("What does having the right-of-way mean?", "Others must yield to you, but you must still avoid a collision",
     ["You may drive without watching for others", "You may go faster than the limit", "Others must stop for at least five seconds"],
     "The law says who must yield. It never gives anyone the right to cause a collision."),
    ("Which way does traffic move in a roundabout?", "Counterclockwise", ["Clockwise", "Either way", "Straight through the centre"],
     "Enter to the right and travel counterclockwise around the central island."),
    ("Who has the right-of-way in a roundabout?", "Traffic already in the roundabout", ["Traffic entering the roundabout", "The largest vehicle", "Traffic from the right"],
     "Yield to traffic already in the roundabout, then enter when there is a safe gap."),
    ("A large truck is turning in a roundabout. What should you do?", "Stay back and give it room; do not drive beside it",
     ["Pass it on the inside", "Sound your horn so it hurries", "Drive beside it to save time"], "Large vehicles may need more than one lane in a roundabout."),
    ("You hear a siren behind you at an intersection with a green light. What should you do?", "Clear the intersection, then pull to the right and stop",
     ["Stop at once in the middle of the intersection", "Speed up to stay ahead of it", "Pull to the left and stop"], "Do not block the intersection; move to the right edge and stop until the emergency vehicle has passed."),
    ("A funeral procession with headlights on is passing through an intersection. What should you do?", "Yield and let it pass", ["Join the end of it", "Drive between the vehicles", "Sound your horn"],
     "Do not cut into or drive through a funeral procession."),
    ("You are at a T-intersection on the road that ends. Whom must you yield to?", "Traffic on the through road", ["No one, if you signal", "Only traffic from the left", "Only pedestrians"],
     "At a T-intersection without signs, traffic on the through road has the right-of-way."),
    ("When must you yield to pedestrians at an intersection?", "When they are crossing in a crosswalk or on a walk signal", ["Only when they wave to you", "Only at night", "Never, if you have a green light"],
     "Yield to pedestrians crossing at an intersection, including when you are turning."),
    ("A school crossing guard holds up a STOP sign. What must you do?", "Stop and wait until everyone has crossed",
     ["Slow down and drive around them", "Stop only if children are in your lane", "Sound your horn and go"], "Obey school crossing guards. Wait until the guard and the children have cleared the road."),
]
ROW_QA_ON = [
    ("At a school crossing in Ontario, when may you go after the crossing guard stops traffic?", "When the guard and all the children are completely off the road",
     ["When the children have left your lane", "As soon as the guard turns away", "After five seconds"],
     "In Ontario you must wait until the crossing guard and all the children have completely crossed the road."),
    ("At a pedestrian crossover in Ontario, when may you go after stopping for a pedestrian?", "When the pedestrian has completely crossed the road",
     ["When the pedestrian has left your half of the road", "When the pedestrian waves you on", "As soon as the pedestrian is past your car"],
     "Drivers must stop and wait until pedestrians have completely crossed the road at crossovers and school crossings."),
]
ROW_QA_BC = [
    ("In B.C., which crosswalks do pedestrians have the right-of-way in?", "Marked crosswalks and unmarked crosswalks at intersections",
     ["Only crosswalks with painted lines", "Only crosswalks with traffic lights", "Only crosswalks near schools"],
     "In B.C., a crosswalk exists at an intersection even if it is not painted. Yield to pedestrians crossing there."),
]
ROW_TF = [
    "at an uncontrolled intersection, if two vehicles arrive at the same time, the driver on the left yields to the driver on the [right|left|front|rear]",
    "at an all-way stop, vehicles go in the order they [came to a complete stop|were made|are sized|signalled]",
    "a driver turning left must yield to [oncoming traffic and pedestrians|no one|only buses|only trucks]",
    "when entering a road from a driveway you must yield to [traffic on the road and pedestrians|only trucks|traffic on the left only|no one]",
    "you must always yield to a pedestrian who uses [a white cane or a guide dog|a bicycle|a cellphone|a stroller only at night]",
    "having the right-of-way means you still must [do everything you can to avoid a collision|drive faster|sound your horn|flash your lights]",
    "traffic in a roundabout moves [counterclockwise|clockwise|in either direction|straight through the centre]",
    "in a roundabout, the right-of-way belongs to [traffic already in the roundabout|traffic entering|the largest vehicle|traffic from the right]",
    "when an emergency vehicle with siren and lights comes from behind, you should [pull to the right and stop|pull to the left and stop|speed up|stop in the intersection]",
    "you must not [stop in the middle of an intersection|yield to a funeral|slow down in a school zone|signal before turning]",
    "at a T-intersection without signs, the right-of-way belongs to traffic on the [through road|road that ends|left only|right only]",
    "when a school crossing guard holds up a STOP sign you must [stop and wait|slow down and go around|sound your horn|flash your headlights]",
    "you should not cut into a [funeral procession|parking lot|passing lane|green light]",
    "when your light turns green you must yield to [vehicles and people still in the intersection|no one|trucks only|cyclists only]",
    "you should not enter an intersection if traffic ahead would leave you [stopped in the intersection|behind the stop line|in your lane|beside the curb]",
    "a yield sign means you must let traffic with the right-of-way [go first|wait for you|pass on the right|turn left]",
    "when turning right, you must yield to [pedestrians crossing the road you enter|pedestrians across the street|parked cars|traffic behind you]",
    "if you are not sure whether another driver will yield, you should [let them go first|speed up|sound your horn|flash your high beams]",
]
ROW_TF_ON = ["at an Ontario school crossing you must wait until the guard and children are [completely off the road|out of your lane|on the centre line|past your bumper]",
             "at a pedestrian crossover you must wait until the pedestrian [has completely crossed the road|is out of your lane|waves at you|is near the curb]"]
ROW_TF_BC = ["in B.C., an unmarked crosswalk at an intersection [is still a crosswalk|is not a crosswalk|is only for cyclists|exists only at night]"]

DIRS = ["north", "east", "south", "west"]


def four_way(R, lv):
    a, b = R.sample(range(4), 2)
    first = R.random() < 0.5
    if first:
        q = ("At an all-way stop, you stop first while coming from the %s. A second car stops a moment later, coming from the %s. Who goes first?"
             % (DIRS[a], DIRS[b]))
        return item(q, "You do, because you stopped first", ["The other car", "Whoever is going straight", "Whoever has the bigger car"],
                    "At an all-way stop, the first vehicle to stop goes first.")
    # same time, other car on your right?
    right = (a - 1) % 4   # heading: coming from north = driving south; right of you is west -> index rule
    on_right = b == right
    opp = b == (a + 2) % 4
    if opp:
        return item("At an all-way stop, you and a car coming from the opposite direction stop at the same time. You both want to go straight. Who goes first?",
                    "You may both go, since your paths do not cross", ["Only you", "Only the other car", "Neither may go"],
                    "Cars going straight from opposite directions do not cross paths, so both may go when it is safe.")
    ans = "The other car, because it is on your right" if on_right else "You, because the other car is on your left"
    w = ["You, because the other car is on your left", "The other car, because it is on your right", "Whoever is driving faster", "Whoever sounds their horn"]
    q = ("At an all-way stop, you stop while coming from the %s and another car stops at the same time coming from the %s. Who goes first?" % (DIRS[a], DIRS[b]))
    return item(q, ans, [x for x in w if x != ans][:3],
                "If two vehicles stop at the same time, the driver on the left yields to the driver on the right. "
                "Coming from the %s, the road on your right comes from the %s." % (DIRS[a], DIRS[right]))


SITS = [("you are turning left on a green light and an oncoming car is going straight", "The oncoming car"),
        ("you are going straight on a green light and an oncoming car is waiting to turn left", "You"),
        ("you are pulling out of a parking lot and a car is coming along the street", "The car on the street"),
        ("you are entering a roundabout and a car is already circling inside it", "The car in the roundabout"),
        ("you are on a road that ends at a T-intersection and a car is coming along the through road", "The car on the through road"),
        ("you are turning right on a green light and a pedestrian is crossing the road you are entering", "The pedestrian"),
        ("you reach an uncontrolled intersection at the same time as a car on your right", "The car on your right"),
        ("you reach an uncontrolled intersection at the same time as a car on your left", "You"),
        ("you are at a yield sign and a car is coming on the cross road", "The car on the cross road"),
        ("you are turning right across a bicycle lane and a cyclist is riding straight in it", "The cyclist"),
        ("you are on a green light and an ambulance with siren and lights is coming toward the intersection", "The ambulance"),
        ("you reach an all-way stop one second after a car on your left has stopped", "The car on your left"),
        ("you are leaving a stop sign and a car is coming on the through road with no stop sign", "The car on the through road"),
        ("you are merging from an on-ramp and a car is in the right lane of the highway beside you", "The car on the highway")]


def who_first(R, lv):
    s, a = R.choice(SITS)
    opts = ["You", "The other driver", "The oncoming car", "The car on the street", "The car in the roundabout", "The car on the through road", "The pedestrian",
            "The car on your right", "The car on your left", "The cyclist", "The ambulance", "The car on the cross road", "The car on the highway"]
    w = [x for x in opts if x not in (a, "You")]
    R.shuffle(w)
    if a != "You":
        w = ["You"] + w
    return item("Who has the right-of-way? %s." % cap(s), a, w[:3], "The driver who must yield waits until the way is clear. %s has the right-of-way here." % a)


EXIT = {1: "the first exit (a right turn)", 2: "the second exit (straight ahead)", 3: "the third exit (a left turn)", 4: "the fourth exit (a U-turn)"}


def roundabout(R, lv):
    e = R.choice([1, 2, 3, 4])
    form = R.randrange(3)
    if form == 0:
        a = "Signal right as you pass the exit before yours" if e > 1 else "Signal right as you enter and use the exit"
        w = ["Signal left the whole way round", "Do not signal at all", "Signal right as you pass the exit before yours", "Signal right as you enter and use the exit",
             "Signal left as you leave the roundabout"]
        return item("You will leave a four-exit roundabout by %s. When should you signal right?" % EXIT[e], a, pick3(R, w, a),
                    "Signal right to show that you are leaving the roundabout, just after you pass the exit before yours.")
    if form == 1:
        a = "Yield to traffic already in it, then enter to the right"
        w = ["Enter quickly before traffic inside reaches you", "Stop inside the roundabout to let others in", "Enter to the left and drive clockwise",
             "Yield to traffic already in it, then enter to the right"]
        return item("You come to a roundabout and want to take %s. How do you enter?" % EXIT[e], a, pick3(R, w, a),
                    "Slow down, yield to traffic already in the roundabout and to pedestrians, then enter to the right and drive counterclockwise.")
    a = "Exit at the next exit, then turn around safely" if e < 4 else "Keep going around until you reach it again"
    w = ["Stop inside the roundabout and reverse", "Exit at the next exit, then turn around safely", "Keep going around until you reach it again",
         "Cut across the centre island"]
    if e == 4:
        return item("In a roundabout you want %s but a truck blocks your view of the exit sign. What is safest?" % EXIT[e], a, pick3(R, w, a),
                    "Never stop or reverse in a roundabout; you can go round again.")
    return item("You miss %s in a roundabout. What should you do?" % EXIT[e], "Keep going around until you reach it again",
                pick3(R, w, "Keep going around until you reach it again"), "Never stop or reverse in a roundabout; you can go round again.")


# ================================================================ speed and following distance
SPEED_QA = [
    ("What is the safe following distance in good conditions in {prov}?", "At least {gap} behind the vehicle ahead",
     ["At least one car length", "At least ten seconds", "At least 1 metre for every 10 km/h"], "Count the seconds after the vehicle ahead passes a fixed point. Leave more room in bad weather."),
    ("How do you check a two-second following distance?", "Count seconds after the vehicle ahead passes a fixed point",
     ["Count the cars between you and the vehicle ahead", "Measure the gap with your mirrors", "Watch the speedometer"],
     "When the vehicle ahead passes a post or sign, count ‘one-thousand-and-one, one-thousand-and-two’. If you reach the point first, drop back."),
    ("When should you increase your following distance?", "In rain, snow, fog, at night, and behind motorcycles or large trucks",
     ["Only on highways in summer", "Only when the vehicle behind you is close", "Never, two seconds is always enough"],
     "Bad weather, poor visibility and some vehicles need more space."),
    ("Someone is following you too closely. What should you do?", "Slow down a little and let them pass, or move over safely",
     ["Brake hard to warn them", "Speed up to keep ahead", "Stop on the road"], "Give yourself more space ahead and let the tailgater pass."),
    ("What does the posted speed limit mean?", "The highest speed allowed in good conditions",
     ["The speed you must always drive", "The speed for trucks only", "The lowest speed allowed"], "Drive slower when the road, weather or traffic is poor."),
    ("Can you be charged for driving at the speed limit?", "Yes, if the speed is unsafe for the conditions",
     ["No, never", "Only on highways", "Only at night"], "You must drive at a speed that is safe for the conditions."),
    ("Is driving very slowly always safe?", "No, driving much slower than traffic can be dangerous", ["Yes, always", "Only on highways", "Only in snow"],
     "Very slow driving can cause others to pass unsafely. Keep up with traffic within the limit, or move right."),
    ("What happens to the distance you need to stop as your speed increases?", "It grows much faster than the speed does",
     ["It stays the same", "It grows only a little", "It gets shorter"], "Braking distance grows with the square of speed: double the speed needs about four times the braking distance."),
    ("What is ‘overdriving your headlights’?", "Driving so fast that you cannot stop within the distance your lights show",
     ["Using your high beams in the city", "Leaving your lights on after parking", "Driving with only parking lights"], "At night, slow down so you can stop within the lit distance."),
    ("Your following distance should be measured in", "Seconds, so it grows with your speed", ["Car lengths, whatever your speed", "Metres, always 10", "Minutes"],
     "A time gap automatically gives more distance at higher speeds."),
]
SPEED_QA_ON = [
    ("In Ontario, what counts as stunt driving on a road with a limit under 80 km/h?", "Driving 40 km/h or more over the limit",
     ["Driving 10 km/h or more over the limit", "Driving 20 km/h or more over the limit", "Driving 60 km/h or more over the limit"],
     "Stunt driving includes 40 km/h or more over where the limit is under 80 km/h, 50 km/h or more over where it is 80 or more, and 150 km/h or more anywhere."),
    ("What are the immediate roadside penalties for stunt driving in Ontario?", "A 30-day licence suspension and a 14-day vehicle impoundment",
     ["A warning letter and no other penalty", "A 3-day suspension and a small fine", "A 7-day suspension only"],
     "Stunt driving brings a 30-day roadside licence suspension and 14-day impoundment, and on conviction large fines and longer suspensions."),
]
SPEED_QA_BC = [
    ("In B.C., what can happen if you drive more than 40 km/h over the speed limit?", "Your vehicle can be impounded on the spot",
     ["You only get a warning", "Only your passengers are fined", "Nothing, if no one is hurt"],
     "Excessive speeding (more than 40 km/h over the limit) can lead to vehicle impoundment, a fine and penalty points."),
    ("What following distance does B.C. recommend on highways at higher speeds?", "At least three seconds",
     ["At least one second", "At least half a second", "At least ten seconds"], "Leave at least two seconds in the city and three seconds on highways, and more in poor conditions."),
]
SPEED_TF = [
    "a good following distance in normal conditions is at least [{gap}|one second|half a second|one car length]",
    "you should [increase|reduce|keep the same|ignore] your following distance in rain, snow or fog",
    "you should leave more space behind [motorcycles and large trucks|parked cars|bicycles on the sidewalk|pedestrians]",
    "the posted speed limit is the highest speed allowed in [good conditions|any weather|school zones only|the left lane only]",
    "you can be charged for driving [too fast for the conditions|at the limit in good conditions|in the right lane|with your lights on]",
    "driving much [slower|faster|closer|further right] than other traffic can also be dangerous",
    "when you double your speed, your braking distance is about [four times longer|the same|twice as short|half as long]",
    "at night you should be able to stop within the distance [lit by your headlights|of one car length|you can hear|of the car ahead]",
    "following distance is best measured in [seconds|car lengths|minutes|metres only]",
    "if someone is tailgating you, you should [let them pass|brake hard|speed up|stop suddenly]",
    "unless signs show otherwise, the limit is {city} km/h in [cities, towns and villages|all highways|school zones only|parking lots]",
    "unless signs show otherwise, the limit is {rural} km/h [outside cities, towns and villages|in school zones|in all cities|in parking lots]",
    "when you go downhill, gravity makes your vehicle [speed up|slow down|turn|stop]",
    "you need a longer distance to stop on [wet or icy roads|dry roads|new pavement|sunny days]",
]
SPEED_TF_ON = ["in Ontario, driving 50 km/h or more over a limit of 80 km/h or more is [stunt driving|allowed in an emergency|a warning only|a parking offence]",
               "in Ontario, driving at [150 km/h or more|100 km/h|110 km/h|120 km/h] anywhere counts as stunt driving",
               "stunt driving in Ontario brings an immediate licence suspension of [30 days|3 days|1 day|7 days]"]
SPEED_TF_BC = ["in B.C., driving more than [40 km/h|10 km/h|20 km/h|5 km/h] over the limit can get your vehicle impounded",
               "B.C. recommends a following distance of at least [three seconds|one second|half a second|six seconds] on highways"]


def gap_check(P):
    def f(R, lv):
        need = 3 if (P["id"] == "bc" and R.random() < 0.5) else 2
        where = "on a highway at 100 km/h" if need == 3 else "on a dry city street"
        if P["id"] == "on":
            where = R.choice(["on a dry city street", "on a dry highway"])
            need = 2
        bad = R.random() < 0.3
        cond = R.choice(["in heavy rain", "on a snowy road", "at night", "behind a motorcycle", "behind a large truck"]) if bad else ""
        c = R.choice([1, 2, 3, 4])
        enough = c >= need and not (bad and c <= need)
        a = "Yes, the gap is enough" if enough else "No, you should drop back"
        w = ["Yes, the gap is enough", "No, you should drop back", "No, you should pass the vehicle at once", "Yes, and you could even move closer"]
        txt = "%s%s" % (where, (" " + cond) if cond else "")
        return item("You are driving %s. The car ahead passes a sign and you reach it %d second%s later. Is your following distance enough?" % (txt, c, "" if c == 1 else "s"),
                    a, [x for x in w if x != a][:3],
                    "Leave at least %s in good conditions%s, and more %s." % ("two seconds" if need == 2 else "three seconds on highways",
                                                                                "" if P["id"] == "on" else " (two in the city, three on highways in B.C.)",
                                                                                "in rain, snow, at night and behind motorcycles or trucks"))
    return f


def metres(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    s = R.choice([2, 3, 4])
    a = v * s * 10 // 36
    w = sorted({x for x in (v * s // 10 * 10, a // 2, a * 2, a + 20) if x != a})[:3]
    return item("At %d km/h you travel %d metres every second. About how many metres is a %d-second gap at this speed?" % (v, v * 10 // 36, s), "%d m" % a,
                ["%d m" % x for x in w], "%d m a second × %d seconds = %d m. That is why the gap is measured in seconds: it grows with speed." % (v * 10 // 36, s, a))


def over(P):
    def f(R, lv):
        lim = R.choice([40, 50, 60, 70, 80, 90, 100])
        sp = lim + R.choice([10, 20, 30, 40, 45, 50, 55, 60])
        if P["id"] == "on":
            stunt = (lim < 80 and sp - lim >= 40) or (lim >= 80 and sp - lim >= 50) or sp >= 150
            a = "Yes, it is stunt driving" if stunt else "No, but it is speeding"
            w = ["Yes, it is stunt driving", "No, but it is speeding", "No, it is legal on a highway", "Only if a police officer sees it"]
            return item("In Ontario, is driving %d km/h where the limit is %d km/h stunt driving?" % (sp, lim), a, [x for x in w if x != a][:3],
                        "You would be %d km/h over. Stunt driving is 40+ over where the limit is under 80, 50+ over where it is 80 or more, or 150 km/h or more." % (sp - lim))
        ex = sp - lim > 40
        a = "Yes, it is more than 40 km/h over" if ex else "No, but it is still speeding"
        w = ["Yes, it is more than 40 km/h over", "No, but it is still speeding", "No, it is legal on a highway", "Only if it is at night"]
        return item("In B.C., could driving %d km/h where the limit is %d km/h lead to your vehicle being impounded for excessive speeding?" % (sp, lim), a,
                    [x for x in w if x != a][:3], "You would be %d km/h over. Excessive speeding means more than 40 km/h over the limit." % (sp - lim))
    return f


def default_speed(P):
    if P["id"] == "on":
        places = [("a residential street in a town, with no speed sign", "50 km/h"), ("a rural two-lane road outside any town, with no speed sign", "80 km/h"),
                  ("a city street, with no speed sign", "50 km/h"), ("a country road between villages, with no speed sign", "80 km/h")]
    else:
        places = [("a residential street in a city, with no speed sign", "50 km/h"), ("a highway outside a city, with no speed sign", "80 km/h"),
                  ("a school zone at 10 a.m. on a school day, with no times on the sign", "30 km/h"), ("a playground zone at 7 p.m. in June (before dusk)", "30 km/h"),
                  ("a school zone at 8 p.m. on a school day, with no times on the sign", "the normal limit for the road"),
                  ("a town street, with no speed sign", "50 km/h")]

    def f(R, lv):
        p, a = R.choice(places)
        w = [x for x in ["30 km/h", "40 km/h", "50 km/h", "60 km/h", "80 km/h", "100 km/h", "the normal limit for the road"] if x != a]
        R.shuffle(w)
        return item("In %s, what is the speed limit on %s?" % (P["prov"], p), cap(a), [cap(x) for x in w[:3]],
                    fmt(P["cc"], "With no sign, the limit is {city} km/h in cities, towns and villages and {rural} km/h elsewhere.")
                    + (" B.C. school zones are 30 km/h from 8 a.m. to 5 p.m. on school days, and playground zones 30 km/h from dawn to dusk every day." if P["id"] == "bc" else ""))
    return f


# ================================================================ passing, highways, emergency vehicles and buses
HWY_QA = [
    ("How do you merge onto a highway from an on-ramp?", "Use the acceleration lane to match the speed of traffic, signal and merge into a safe gap",
     ["Stop at the end of the ramp and wait for a very large gap", "Drive slowly down the ramp and force your way in at a low speed", "Merge onto the shoulder and drive there until traffic clears"],
     "Signal early, check your mirrors and blind spot, and adjust your speed to fit into a gap."),
    ("You miss your exit on a highway. What should you do?", "Go on to the next exit", ["Back up on the shoulder", "Make a U-turn through the median", "Stop and wait for a gap"],
     "Never reverse or turn around on a highway."),
    ("When is it legal to pass on the right?", "When the vehicle ahead is turning left and there is room, or on a road with two or more lanes your way",
     ["Never in Canada, under any circumstances", "Whenever the vehicle ahead is going slower", "Whenever the shoulder is wide and paved"],
     "You may pass on the right only where there is a lane for it. Never use the shoulder to pass."),
    ("When must you not pass another vehicle?", "Near the top of a hill, on a curve, or within 30 m of a crosswalk or railway crossing",
     ["Whenever the road has a broken yellow line", "On any straight road with good visibility", "Only at night and in the rain"],
     "Pass only where you can see far enough ahead to do it safely."),
    ("What should you do when another driver is passing you?", "Keep to the right and do not speed up", ["Speed up to stop them", "Move to the left", "Brake hard"],
     "Help the other driver pass safely; never speed up."),
    ("What must you do when a school bus ahead stops with its upper red lights flashing?", "Stop, and wait until the lights stop flashing and the bus moves",
     ["Slow down and pass carefully on the left", "Stop only if children are visible", "Sound your horn and go around it"],
     "Children may cross the road. Do not move until the bus moves or the driver signals that it is safe."),
    ("Must oncoming traffic stop for a school bus with flashing red lights?", "Yes, unless the road has a median separating the directions",
     ["No, only traffic behind the bus", "Only on highways", "Only when the bus has a stop arm out"], "On roads without a median, traffic in both directions must stop."),
    ("What do flashing amber (yellow) lights on a school bus mean?", "The bus is about to stop; slow down and prepare to stop",
     ["The bus is turning", "You may pass quickly", "The bus has broken down"], "Amber lights warn that the bus is getting ready to stop."),
    ("You see an emergency vehicle stopped on the shoulder with its lights flashing. What should you do?", "Slow down and move over a lane if you can do it safely",
     ["Speed up to pass it quickly", "Stop beside it", "Keep your speed and stay in your lane"], "Give emergency and roadside workers room."),
    ("How should you leave a highway?", "Signal, move into the exit lane early, and slow down in the deceleration lane",
     ["Slow down in the through lane before the exit", "Cross several lanes at the last moment", "Stop on the highway and then turn"], "Slow down only after you are in the exit lane."),
    ("Who may use a reserved high-occupancy vehicle (HOV) lane?", "Vehicles carrying at least the number of people shown, and others listed on the sign",
     ["Any vehicle that is driving faster than traffic", "Only trucks and buses at all times", "Any driver who is late for an appointment"],
     "The sign shows how many people a vehicle must carry and the times the rule applies."),
    ("Why should you stay out of a large truck’s blind spots?", "The driver may not see you and could move into your lane",
     ["Trucks are always slower than cars", "Trucks cannot change lanes", "Trucks have no mirrors"], "If you cannot see the driver in the truck's mirrors, the driver cannot see you."),
    ("What should you do before changing lanes?", "Check mirrors, signal, and look over your shoulder at the blind spot",
     ["Signal only, then move over", "Check the rear-view mirror only", "Sound your horn and move"], "Shoulder checks find vehicles your mirrors cannot show."),
]
HWY_QA_ON = [
    ("In Ontario, how far behind a school bus with flashing red lights must you stop when coming from behind?", "At least 20 metres",
     ["At least 2 metres", "At least 5 metres", "At least 50 metres"], "Stop at least 20 m behind the bus and wait until the lights stop flashing."),
    ("A streetcar stops to let passengers on and off, and there is no safety island. What must you do in Ontario?", "Stop at least 2 metres behind the rear doors",
     ["Pass it on the left", "Pass it on the right slowly", "Stop beside the front doors"], "Wait until the passengers are safely on the sidewalk and the doors close."),
    ("Under Ontario's move-over law, what must you do for a tow truck stopped with amber lights flashing?", "Slow down and move over a lane if it is safe",
     ["Nothing, the law is only for police", "Stop behind it", "Sound your horn"], "The law covers emergency vehicles, tow trucks and road service vehicles stopped with lights flashing."),
    ("Which highways may G1 drivers not drive on without a driving instructor?", "400-series highways and high-speed expressways such as the QEW",
     ["Any road with a speed limit of 60 km/h", "Any road in a city or town", "Any road with traffic lights"],
     "G1 drivers may not use 400-series highways or high-speed expressways unless the accompanying driver is a licensed driving instructor."),
]
HWY_QA_BC = [
    ("Under B.C.'s slow down, move over law, how fast may you pass a stopped vehicle with flashing lights where the limit is 80 km/h or more?", "70 km/h",
     ["40 km/h", "80 km/h", "50 km/h"], "Where the limit is 80 km/h or more, slow to 70 km/h; where it is under 80, slow to 40 km/h, and move over if safe."),
    ("Under B.C.'s slow down, move over law, how fast may you pass a stopped vehicle with flashing lights where the limit is under 80 km/h?", "40 km/h",
     ["70 km/h", "60 km/h", "20 km/h"], "Slow to 40 km/h where the limit is under 80 km/h, and move over if it is safe."),
]
HWY_TF = [
    "when merging onto a highway you should match the [speed of traffic|speed limit of the ramp|speed of the slowest car|speed of trucks]",
    "if you miss your exit on a highway you should [go on to the next exit|back up on the shoulder|make a U-turn|stop and wait]",
    "you must never pass on the [shoulder|left|left lane|passing lane]",
    "you should not pass near the top of a hill or on a [curve|straight road|four-lane road|passing lane]",
    "when someone is passing you, you should [not speed up|speed up|move left|brake hard]",
    "when a school bus has its upper red lights flashing, traffic behind it must [stop|slow down and pass|sound the horn|change lanes]",
    "on a road with no median, oncoming traffic must [stop|slow down only|keep going|pass on the right] for a school bus with flashing red lights",
    "flashing amber lights on a school bus mean the bus is [about to stop|turning|broken down|leaving]",
    "when you see an emergency vehicle stopped with lights flashing you should [slow down and move over if safe|speed up|stop beside it|sound your horn]",
    "slow down for a highway exit only after you are in the [exit (deceleration) lane|left lane|centre lane|shoulder]",
    "if you cannot see a truck driver in the truck's mirrors, the driver [cannot see you|can see you|is not driving|is turning]",
    "before changing lanes you should check your mirrors, signal and [look over your shoulder|sound your horn|brake firmly|flash your lights]",
    "a reserved lane sign shows who may use the lane and [when the rule applies|how fast to drive|where to park|which exit to take]",
    "you must not pass within 30 m of a [crosswalk or railway crossing|parked car|gas station|bus shelter]",
    "on a highway with two or more lanes your way, slower traffic should use the [right lane|left lane|shoulder|centre line]",
]
HWY_TF_ON = ["in Ontario, when following a school bus with flashing red lights you must stop at least [20 metres|2 metres|5 metres|50 metres] behind it",
             "in Ontario, you must stop at least [2 metres|20 metres|10 metres|50 centimetres] behind the rear doors of a stopped streetcar",
             "Ontario's move-over law also covers [tow trucks with amber lights|parked cars|delivery vans|taxis]",
             "G1 drivers may not drive on [400-series highways|any city street|roads with lights|gravel roads] unless with a driving instructor"]
HWY_TF_BC = ["in B.C., you must slow to [70 km/h|40 km/h|50 km/h|90 km/h] when passing a stopped vehicle with flashing lights where the limit is 80 km/h or more",
             "in B.C., you must slow to [40 km/h|70 km/h|60 km/h|20 km/h] when passing a stopped vehicle with flashing lights where the limit is under 80 km/h"]


ROADS = [("a two-lane road with no median", True), ("a four-lane road with no median", True), ("a divided highway with a raised median", False),
         ("a road with a centre turning lane and no median", True)]


def bus(P):
    def f(R, lv):
        road, both = R.choice(ROADS)
        side = R.choice(["behind the bus", "coming toward the bus from the other direction"])
        stop = side == "behind the bus" or both
        a = "Yes, stop and wait until the lights stop flashing" if stop else "No, but slow down and watch for children"
        w = ["Yes, stop and wait until the lights stop flashing", "No, but slow down and watch for children", "No, keep your speed",
             "Yes, but you may go after five seconds"]
        return item("A school bus is stopped with its upper red lights flashing on %s. You are %s. Must you stop?" % (road, side), a, [x for x in w if x != a][:3],
                    "Traffic behind the bus must always stop%s. Oncoming traffic must also stop unless a median separates the directions." %
                    (", at least 20 m back" if P["id"] == "on" else ""))
    return f


def moveover(P):
    def f(R, lv):
        who = R.choice(["a police car", "an ambulance", "a fire truck", "a tow truck", "a highway maintenance truck"])
        if P["id"] == "bc":
            lim = R.choice([50, 60, 70, 80, 90, 100, 110])
            a = 70 if lim >= 80 else 40
            if a >= lim:
                return None
            w = sorted({x for x in (lim, a + 10, 40 if a == 70 else 70, a - 10) if x != a and x > 0})[:3]
            return item("In B.C., %s is stopped on the shoulder with its lights flashing. The limit is %d km/h. What is the highest speed at which you may pass it?" % (who, lim),
                        "%d km/h" % a, ["%d km/h" % x for x in w],
                        "Slow down, move over: 70 km/h where the limit is 80 or more, 40 km/h where it is under 80. Move over a lane if it is safe.")
        a = "Slow down and move into the next lane if it is safe"
        w = ["Keep your speed and stay in your lane", "Stop in your lane until it leaves", "Speed up to get past quickly"]
        return item("On a two-lane-each-way highway in Ontario, %s is stopped on the right shoulder with its lights flashing. What must you do?" % who, a, w,
                    "Ontario's move-over law applies to emergency vehicles, tow trucks and road service vehicles stopped with lights flashing.")
    return f


NOPASS = ["near the top of a hill", "on a curve where you cannot see ahead", "within 30 m of a railway crossing", "within 30 m of a crosswalk",
          "where there is a solid yellow line on your side", "when a vehicle ahead has stopped for a pedestrian", "in a school zone with children present"]
OKPASS = ["on a straight road with a broken yellow line and no oncoming traffic", "on a multi-lane highway using the left lane",
          "where a passing lane has been added on your side", "on a one-way street with two lanes, in the other lane"]


def pass_ok(R, lv):
    if R.random() < 0.5:
        s = R.choice(NOPASS)
        a = "No"
    else:
        s = R.choice(OKPASS)
        a = "Yes, if it is safe"
    w = [x for x in ["Yes, if it is safe", "No", "Only if you sound your horn", "Only if the other driver waves you on"] if x != a]
    return item("You want to pass a slow vehicle %s. May you pass?" % s, a, w,
                "Pass only where it is legal and you can see far enough ahead to finish safely.")


# ================================================================ turns, signals and parking
PARK_QA = [
    ("How do you signal a left turn by hand?", "Stretch your left arm straight out of the window", ["Point your left arm down", "Bend your left arm up at the elbow", "Wave your left arm in circles"],
     "Left arm straight out means left turn; bent up means right turn; bent down means slowing or stopping."),
    ("How do you signal a right turn by hand?", "Bend your left arm up at the elbow", ["Stretch your left arm straight out", "Point your left arm down", "Wave your right arm"],
     "Drivers signal with the left arm: bent upward for a right turn."),
    ("How do you signal that you are slowing down or stopping by hand?", "Bend your left arm down at the elbow", ["Stretch your left arm straight out", "Bend your left arm up", "Point your left arm forward"],
     "Left arm bent down means slowing or stopping."),
    ("When turning left from a two-way street onto a two-way street, where should you end up?", "In the lane just right of the centre line",
     ["In the far right lane", "In the left lane facing traffic", "On the shoulder"], "Turn from the lane nearest the centre into the lane nearest the centre."),
    ("When turning right, which lane should you turn into?", "The right lane", ["Any lane", "The left lane", "The centre lane"], "Stay close to the right curb and turn into the right lane."),
    ("Where must you never make a U-turn?", "On a curve, near the top of a hill, on a bridge or near a railway crossing",
     ["On any quiet residential street at all", "At any intersection with traffic lights", "Anywhere with a broken yellow centre line"],
     "Make a U-turn only where it is legal and you can see far in both directions."),
    ("You are parking uphill next to a curb. Which way do you turn your front wheels?", "Away from the curb (to the left)",
     ["Towards the curb (to the right)", "Straight ahead", "It does not matter"], "If the car rolls back, the back of the front tire will stop against the curb."),
    ("You are parking downhill next to a curb. Which way do you turn your front wheels?", "Towards the curb (to the right)",
     ["Away from the curb (to the left)", "Straight ahead", "It does not matter"], "If the car rolls, the front tire will hit the curb."),
    ("You are parking uphill with no curb. Which way do you turn your front wheels?", "Towards the edge of the road (to the right)",
     ["Towards the centre of the road", "Straight ahead", "It does not matter"], "If the car rolls back, it will roll off the road, not into traffic."),
    ("What must you do before opening your door on the traffic side?", "Check for cyclists and traffic, using the far hand to open it",
     ["Open it quickly to get out fast", "Sound the horn first", "Turn on your high beams"], "Use your right hand to open the driver's door so you turn and look back."),
    ("Where must you not park?", "On a crosswalk, on a sidewalk, or in front of a driveway", ["In a marked parking space", "In a parking lot", "On your own driveway"],
     "Parking there blocks people and other vehicles."),
    ("How far from a fire hydrant must you park in {prov}?", "At least {hydrant} metres", ["At least 1 metre", "At least 10 metres", "At least 20 metres"],
     "Firefighters need room to reach and connect to the hydrant."),
    ("What should you do before backing up?", "Check all around the vehicle and look over your shoulder in the direction you are going",
     ["Rely only on the backup camera", "Rely only on the rear-view mirror", "Sound your horn and go"], "Cameras and mirrors help, but look back as well."),
    ("When should you signal a turn or lane change?", "Well before you turn or change lanes, after checking traffic", ["Only after you start to turn", "Only when other cars are close", "Never on empty roads"],
     "Signal early enough for others to see it, and cancel it afterwards."),
]
PARK_QA_ON = [
    ("When may you not make a U-turn in Ontario, even where it is otherwise allowed?", "When you cannot see 150 m in both directions",
     ["When no other cars are near", "When it is daytime", "When you have signalled"], "Never make a U-turn on a curve, hill, bridge or near a railway crossing, or where you cannot see far enough."),
]
PARK_QA_BC = [
    ("In B.C., how close may you park to the nearest rail of a railway crossing?", "No closer than 15 metres", ["No closer than 1 metre", "No closer than 5 metres", "No closer than 30 metres"],
     "B.C. does not allow parking within 15 m of the nearest rail of a railway crossing."),
    ("In B.C., how far must you park from the approach side of a crosswalk?", "At least 6 metres", ["At least 1 metre", "At least 3 metres", "At least 20 metres"],
     "Parking too close blocks drivers' view of pedestrians."),
]
PARK_TF = [
    "a hand signal with your left arm straight out means a [left turn|right turn|stop|slowing]",
    "a hand signal with your left arm bent up means a [right turn|left turn|stop|slowing]",
    "a hand signal with your left arm bent down means you are [slowing or stopping|turning right|turning left|reversing]",
    "when turning right you should turn into the [right lane|left lane|centre lane|shoulder]",
    "you must never make a U-turn on a [curve|wide straight road|quiet street with a clear view|parking lot exit]",
    "when parking uphill next to a curb, turn your wheels [away from the curb|towards the curb|straight ahead|any way]",
    "when parking downhill next to a curb, turn your wheels [towards the curb|away from the curb|straight ahead|any way]",
    "when parking uphill with no curb, turn your wheels [towards the edge of the road|towards the centre|straight ahead|any way]",
    "you must not park [on a crosswalk|in a marked parking space|in a parking lot|on your own driveway]",
    "you must park at least [{hydrant} metres|1 metre|10 metres|20 metres] from a fire hydrant",
    "before opening your door into traffic you should check for [cyclists|pedestrians on the far sidewalk|parked cars ahead|traffic lights]",
    "before backing up you should look [over your shoulder in the direction you are going|only at the camera|only in the mirror|only ahead]",
    "you should signal a turn [well before you turn|after you start to turn|only at night|only if cars are close]",
    "after a turn or lane change you should [cancel your signal|keep it on|turn on your hazard lights|flash your lights]",
    "when you park, you must set the [parking brake|high beams|hazard lights|horn]",
]
PARK_TF_ON = ["in Ontario you must not make a U-turn unless you can see at least [150 metres|15 metres|50 metres|500 metres] in both directions"]
PARK_TF_BC = ["in B.C. you must not park within [15 metres|5 metres|1 metre|50 metres] of the nearest rail of a railway crossing",
              "in B.C. you must not park within [6 metres|1 metre|3 metres|20 metres] of the approach side of a crosswalk"]


def hill(R, lv):
    d = R.choice(["uphill", "downhill"])
    c = R.choice(["next to a curb", "on a road with no curb"])
    if d == "uphill" and c == "next to a curb":
        a = "Away from the curb (to the left)"
    else:
        a = "Towards the curb or edge (to the right)"
    w = ["Away from the curb (to the left)", "Towards the curb or edge (to the right)", "Straight ahead", "It does not matter, if the brake is on"]
    return item("You are parking %s %s. Which way should you turn your front wheels?" % (d, c), a, [x for x in w if x != a][:3],
                "Turn the wheels so that if the car rolls, it rolls into the curb or off the road, not into traffic. Only uphill against a curb do you turn away from it.")


HAND = [("left arm straight out", "Left turn"), ("left arm bent up at the elbow", "Right turn"), ("left arm bent down at the elbow", "Slowing or stopping")]


def hand(R, lv):
    s, a = R.choice(HAND)
    who = R.choice(["The driver ahead", "A cyclist ahead", "The driver of an old truck ahead"])
    w = [x for x in ["Left turn", "Right turn", "Slowing or stopping", "Asking you to pass"] if x != a]
    if who.startswith("A cyclist") and a == "Right turn":
        e = "A cyclist may signal a right turn with the left arm bent up or the right arm straight out."
    else:
        e = "Hand signals: left arm out = left turn, bent up = right turn, bent down = slowing or stopping."
    return item("%s holds the %s. What does it mean?" % (who, s), a, w, e)


PLACES_NO = ["on a crosswalk", "on a sidewalk", "in front of a driveway", "on a bridge", "in an intersection", "beside another parked car (double parking)",
             "in an accessible space without a permit", "next to a fire hydrant"]
PLACES_OK = ["in a marked parking space with no time limit", "in a parking lot", "on your own driveway", "on a residential street where signs allow parking"]


def park_ok(R, lv):
    if R.random() < 0.55:
        s, a = R.choice(PLACES_NO), "No"
    else:
        s, a = R.choice(PLACES_OK), "Yes"
    w = [x for x in ["Yes", "No", "Only for five minutes", "Only if your hazard lights are on"] if x != a]
    return item("May you park %s?" % s, a, w, "Never park where you would block people, vehicles or emergency equipment.")


def hydrant(P):
    def f(R, lv):
        d = R.choice([1, 2, 3, 4, 5, 6, 8])
        ok = d >= P["hydrant"]
        a = "Yes" if ok else "No, it is too close"
        w = [x for x in ["Yes", "No, it is too close", "Only on weekends", "Only if you stay in the car"] if x != a]
        return item("In %s, you want to park %d metre%s from a fire hydrant. Is this allowed?" % (P["prov"], d, "" if d == 1 else "s"), a, w,
                    "You must park at least %d metres from a fire hydrant in %s." % (P["hydrant"], P["prov"]))
    return f


def units(cc):
    p = P[cc]
    U = lambda *a, **k: drv.U(cc, *a, **k)
    test = p["test"]
    return [
        U("right-of-way-and-intersections", 1, "Right-of-Way, Intersections and Roundabouts", "Right-of-Way",
          "%s practice on the right-of-way: all-way stops, uncontrolled intersections, left turns, roundabouts, pedestrians, crossing guards and emergency vehicles." % test,
          "Same time? Yield to the vehicle on the right", "All-way stops, uncontrolled intersections, left turns, roundabouts, pedestrians, crossing guards and emergency vehicles.",
          "Right-of-way rules at intersections, roundabouts and crossings",
          fmt(cc, ["At an <b>all-way stop</b>, the first to stop goes first. If two stop at once, the driver on the <b>left yields to the right</b>.",
                   "Turning <b>left</b>, yield to oncoming traffic and pedestrians. In a <b>roundabout</b>, yield to traffic already in it and drive counterclockwise.",
                   "For an emergency vehicle with siren and lights, <b>clear the intersection, then pull right and stop</b>."]),
          [("You and a car on your left stop at an all-way stop at the same moment. Who goes first?", ["Same time: left yields to right", "You are on its right"], "You go first")],
          ["Thinking a larger vehicle has the right-of-way.", "Entering a roundabout without yielding to traffic in it.", "Stopping in the intersection for an ambulance."],
          fmt(cc, [("Does having the right-of-way mean I can just go?", "No. You must still do all you can to avoid a collision, even if the other driver is wrong."),
                   ("Which way do I go in a roundabout?", "Counterclockwise, to the right of the central island. Signal right before your exit.")]),
          dict(qa=rows(cc, ("both", ROW_QA), ("on", ROW_QA_ON), ("bc", ROW_QA_BC)), tf=rows(cc, ("both", ROW_TF), ("on", ROW_TF_ON), ("bc", ROW_TF_BC)),
               topic="the right-of-way"),
          [(20, four_way), (22, who_first), (20, roundabout), (80, rowscene)]),
        U("speed-and-following-distance", 2, "Speed Limits, Following Distance and Stopping", "Speed and Following Distance",
          "%s practice on speed limits, default limits, school and playground zones, the two-second rule, stopping distance and excessive speeding penalties." % test,
          fmt(cc, "Keep at least {gap} behind"), fmt(cc, "Default limits ({city} and {rural} km/h), safe speed for the conditions, the following-distance rule, stopping distance and penalties for excessive speed."),
          "Speed limits, safe speed and following distance",
          fmt(cc, ["With no sign: <b>{city} km/h</b> in cities, towns and villages, <b>{rural} km/h</b> elsewhere. The limit is for good conditions only.",
                   "Keep at least <b>{gap}</b> behind the vehicle ahead (count from a fixed point), and more in rain, snow, fog or at night.",
                   "Double the speed and braking distance grows about <b>four times</b>."]),
          [("At 90 km/h you travel about 25 m every second. How far is a two-second gap?", ["25 m × 2"], "About 50 m")],
          ["Thinking the posted limit is safe in any weather.", "Measuring the gap in car lengths instead of seconds.", "Braking hard to warn a tailgater."],
          fmt(cc, [("Why use seconds for following distance?", "A time gap grows with your speed, so you always have about the same time to react."),
                   ("What is the speed limit with no signs in {prov}?", "{city} km/h in cities, towns and villages, and {rural} km/h on other roads.")]),
          dict(qa=rows(cc, ("both", SPEED_QA), ("on", SPEED_QA_ON), ("bc", SPEED_QA_BC)), tf=rows(cc, ("both", SPEED_TF), ("on", SPEED_TF_ON), ("bc", SPEED_TF_BC)),
               topic="speed and following distance"),
          [(40, gap_scene(p)), (14, metres), (30, over(p)), (12, default_speed(p)), (16, reaction), (16, braking)]),
        U("passing-highways-and-school-buses", 3, "Passing, Highways, Emergency Vehicles and School Buses", "Passing and Highways",
          "%s practice on passing, merging and leaving highways, lane changes, truck blind spots, school buses, emergency vehicles and the move-over law." % test,
          "Red lights on a school bus: stop", "Passing rules, merging onto and leaving highways, blind spots, reserved lanes, school buses, emergency vehicles and moving over.",
          "Passing, lane changes, highway driving, school buses and emergency vehicles",
          fmt(cc, ["Pass only where it is legal and you can see far ahead; <b>never on the shoulder</b>, on a curve or near a hilltop.",
                   "A <b>school bus with flashing red lights</b>: traffic behind must stop, and oncoming traffic too unless a median divides the road.",
                   "For a stopped emergency or tow vehicle with lights flashing, <b>slow down and move over</b> if it is safe."]),
          [("A school bus with flashing red lights is stopped on the other side of a divided highway with a median. Must you stop?",
            ["You are oncoming", "A median separates the directions"], "No, but slow down and watch")],
          ["Passing on the shoulder.", "Speeding up when someone passes you.", "Changing lanes without a shoulder check."],
          fmt(cc, [("When may I pass on the right?", "Only where there is a lane for it, such as when the vehicle ahead is turning left or on a road with two or more lanes your way."),
                   ("What does the move-over law ask me to do?", "Slow down and move over a lane, if safe, for emergency and roadside vehicles stopped with lights flashing.")]),
          dict(qa=rows(cc, ("both", HWY_QA), ("on", HWY_QA_ON), ("bc", HWY_QA_BC)), tf=rows(cc, ("both", HWY_TF), ("on", HWY_TF_ON), ("bc", HWY_TF_BC)),
               topic="passing and highway driving"),
          [(10, bus(p)), (16, moveover(p)), (10, pass_ok), (14, ems), (10, truck), (18, cyclist(p)), (56, pass_scene), (24, bus_scene(p))]),
        U("turns-signals-and-parking", 4, "Turns, Hand Signals, U-Turns and Parking", "Turns and Parking",
          "%s practice on turning lanes, hand signals, U-turns, backing up, hill parking, where you may not park and distances from hydrants and crossings." % test,
          "Uphill with a curb: wheels away", fmt(cc, "Left and right turns, hand signals, U-turns, backing up, hill parking, places you may not park and the {hydrant} m hydrant rule."),
          "Turning, signalling, backing and parking",
          fmt(cc, ["Hand signals with the left arm: <b>straight out = left</b>, <b>bent up = right</b>, <b>bent down = slowing or stopping</b>.",
                   "Hill parking: wheels <b>towards</b> the curb or edge, except <b>uphill against a curb</b>, when you turn them <b>away</b>.",
                   "Park at least <b>{hydrant} m</b> from a fire hydrant; never on a crosswalk, sidewalk or in front of a driveway."]),
          [("You park downhill next to a curb. Which way do the wheels go?", ["If the car rolls, the tire should hit the curb"], "Towards the curb")],
          ["Turning the wheels the wrong way on a hill.", "Making a U-turn on a curve or hill.", "Opening the door without checking for cyclists."],
          fmt(cc, [("Do I need to learn hand signals?", "Yes. They are on the test, and you may need them if your signal lights fail."),
                   ("How far from a fire hydrant may I park in {prov}?", "At least {hydrant} metres.")]),
          dict(qa=rows(cc, ("both", PARK_QA), ("on", PARK_QA_ON), ("bc", PARK_QA_BC)), tf=rows(cc, ("both", PARK_TF), ("on", PARK_TF_ON), ("bc", PARK_TF_BC)),
               topic="turning and parking"),
          [(14, hill), (14, hand), (20, park_ok), (10, hydrant(p)), (14, turn_lane), (18, park_dist(p)), (18, uturn(p)), (34, parking_sign)]),
    ]


# ================================================================ more facts and scenes (added to the units below)
ROW_TF += [
    "at an all-way stop, a driver turning left yields to an oncoming driver who is going [straight|nowhere|onto the shoulder|into a parking lot]",
    "at a stop sign with a crosswalk but no stop line, you stop before the [crosswalk|middle of the intersection|far curb|next corner]",
    "after stopping at a stop sign you must still yield to [traffic on the through road and pedestrians|no one|parked cars|traffic behind you]",
    "drivers on a road with a stop sign must yield to drivers on the road [without one|with a stop sign|behind them|ahead of them]",
    "a vehicle already in the intersection has the right-of-way over one that is [about to enter|already through|parked|in a driveway]",
    "a vehicle merging from an on-ramp must yield to [traffic already on the highway|traffic on the ramp behind it|no one|parked cars]",
    "you must yield to a transit bus that is signalling to [pull out from a bus stop|turn left far ahead|park for the night|stop for fuel]",
    "cyclists riding on the road have [the same rights and duties as drivers|no rights at intersections|to ride on the sidewalk|to yield to every car]",
    "you should never stop inside a roundabout except to [avoid a collision|look at the map|let a passenger out|change your mind]",
    "if an emergency vehicle approaches while you are in a roundabout, you should [leave at your exit and then pull over|stop at once inside it|go round again|reverse to the entrance]",
    "you should not drive beside a [large truck|bicycle parked on a rack|stopped car in a driveway|traffic island] in a roundabout",
    "the yield signs at the entrances to a roundabout mean you yield to traffic in it and to [pedestrians in the crosswalk|parked cars|cyclists on the sidewalk|traffic leaving the next town]",
    "when a police officer directs traffic, you follow the officer even if [the traffic light shows something else|you are late|it is raining|no one is behind you]",
    "you must yield to people using wheelchairs or other mobility devices [in a crosswalk|only at night|only in parking lots|only on the sidewalk]",
    "before turning across a crosswalk it helps to [make eye contact with the pedestrian|sound your horn|flash your high beams|speed up]",
    "a green light lets you go, but you must still [yield to anyone in your path|go at the speed limit|sound your horn|keep your signal on]",
    "when the cross street has a flashing yellow light and you have a flashing red light, the right-of-way belongs to [the cross traffic|you|whoever is faster|the larger vehicle]",
    "the driver who must yield should [wait until the way is clear|go first and wave|sound the horn|flash the headlights]",
    "you should not wave other drivers or pedestrians through, because [it may lead them into danger|it is rude|it is illegal in every case|it wastes fuel]",
]
ROW_QA += [
    ("You have a flashing red light and the cross street has a flashing yellow light. Who has the right-of-way?", "Traffic on the cross street",
     ["You, because you stopped first", "Whoever is going straight", "The larger vehicle"], "A flashing red light means stop and yield; the cross street only has to slow down."),
    ("A transit bus is signalling to pull out from a bus stop just ahead of you. What should you do?", "Slow down and let it pull out",
     ["Speed up to pass it before it moves", "Sound your horn so it waits", "Pass it on the right"], "Drivers must yield to a bus re-entering traffic from a stop where the law applies, and it is always the safe choice."),
    ("You are about to enter an intersection on a green light, and a car from the cross street is still crossing. What should you do?", "Wait until it clears the intersection",
     ["Go at once since your light is green", "Sound your horn to hurry it", "Drive around it"], "A vehicle already in the intersection has the right-of-way."),
    ("You are driving in a roundabout and hear a siren behind you. What should you do?", "Continue to your exit, leave the roundabout and then pull over",
     ["Stop right away inside the roundabout", "Drive onto the central island", "Reverse to the entrance"], "Do not stop in the roundabout; leave it, then pull over and stop."),
    ("Why should you not wave pedestrians across the road?", "Another driver may not stop, and the pedestrian could be hit",
     ["It is the pedestrian's job to wave first", "It makes you late", "Waving is not allowed in Canada"], "Let pedestrians decide when it is safe; do not lead them into danger."),
]

CTRL = {"an all-way stop": "allway", "an intersection with no signs or signals": "none",
        "an intersection where you have a stop sign and the cross street does not": "youstop",
        "an intersection where the cross street has a stop sign and you do not": "otherstop",
        "an intersection where you have a yield sign": "youyield"}
POS = {"on your right": "right", "on your left": "left", "coming from the opposite direction": "opp"}
MOV = {"go straight": "s", "turn left": "l", "turn right": "r"}
ARR = {"You arrive first.": "you", "The other car arrives first.": "other", "You both arrive at the same time.": "same"}
ANSW = {"you": "You go first", "other": "The other car goes first", "both": "You may both go, as your paths do not cross"}


def rowscene(R, lv):
    c = R.choice(list(CTRL))
    p = R.choice(list(POS))
    m = R.choice(list(MOV))
    om = R.choice(list(MOV))
    arr = R.choice(list(ARR))
    k, pk, mk, ok, ak = CTRL[c], POS[p], MOV[m], MOV[om], ARR[arr]
    if k in ("youstop", "otherstop", "youyield") and ak != "same":
        return None
    if k == "youstop" or k == "youyield":
        a, why = "other", "The driver with the stop or yield sign must let traffic on the other road go first."
    elif k == "otherstop":
        a, why = "you", "The driver with the stop sign must let traffic on the other road go first."
    elif ak != "same":
        a, why = ak, "When drivers arrive at different times, the first to arrive (and stop, at an all-way stop) goes first."
    elif pk == "opp":
        if mk == "l" and ok in ("s", "r"):
            a, why = "other", "Facing each other, the driver turning left yields to the driver going straight or turning right."
        elif ok == "l" and mk in ("s", "r"):
            a, why = "you", "Facing each other, the driver turning left yields to the driver going straight or turning right."
        elif mk == "l" and ok == "l":
            return None
        else:
            a, why = "both", "Facing each other, drivers going straight or turning right do not cross paths and may go together, carefully."
    else:
        a = "other" if pk == "right" else "you"
        why = "When two drivers arrive at the same time, the driver on the left yields to the driver on the right."
    w = [v for x, v in ANSW.items() if x != a] + ["Whoever is driving the larger vehicle"]
    return item("You are at %s. Another car is %s. You want to %s, and the other driver wants to %s. %s Who has the right-of-way?" % (c, p, m, om, arr),
                ANSW[a], w[:3], why)


SPEED_TF += [
    "the time it takes to see a hazard and start braking is called [reaction time|braking time|stopping time|following time]",
    "total stopping distance is reaction distance plus [braking distance|following distance|parking distance|passing distance]",
    "on a wet road your braking distance is [longer|shorter|the same|zero]",
    "on ice your braking distance can be [many times longer than on a dry road|shorter than on a dry road|the same as on a dry road|half as long]",
    "if you are tired or distracted, your reaction time is [longer|shorter|the same|zero]",
    "a vehicle with a heavy load needs [more|less|the same|no] distance to stop",
    "you should slow down [before a curve|in the middle of a curve|after a curve|only on straight roads]",
    "in fog you should drive slowly enough to stop within the distance you [can see|can hear|have driven|plan to drive]",
    "the two-second rule starts counting when the vehicle ahead passes a [fixed point such as a sign|moving car|cloud|radio tower far away]",
    "when stopped behind another vehicle you should be able to see its [rear tires touching the road|front bumper|driver's face|roof only]",
    "a speed that is too slow for traffic can cause others to [pass unsafely|drive more safely|stop at once|use their horns less]",
    "you should drive at a speed that lets you [stop within the distance you can see|keep up with the fastest car|use the least fuel at any cost|reach the limit at once]",
    "you should look ahead about [12 to 15 seconds|1 second|3 seconds|1 minute] in city driving to spot hazards early",
    "speeding [increases both your stopping distance and the force of a crash|only affects your fuel use|only matters on highways|reduces your stopping distance]",
    "when a sign shows a lower speed for a curve, the advised speed is for [good conditions|snowy conditions only|trucks only|nighttime only]",
    "if a vehicle cuts in front of you, you should [slow down to rebuild your gap|speed up|sound your horn and stay close|brake hard and stop]",
    "in heavy traffic you should [keep a steady speed and a safe gap|tailgate to keep others out|change lanes often|stop and start sharply]",
    "your following distance behind a motorcycle should be [greater|smaller|the same as for a car only at night|one car length]",
    "you should leave extra room behind vehicles that must stop at railway crossings, such as [school buses and fuel trucks|taxis|motorcycles|pickup trucks]",
    "your braking distance at 100 km/h is about [four times|twice|the same as|half] your braking distance at 50 km/h",
]
SPEED_QA += [
    ("What is reaction distance?", "The distance you travel between seeing a hazard and starting to brake",
     ["The distance from the car ahead", "The distance needed to stop on ice only", "The distance to the next intersection"], "At highway speeds you can travel 25 metres or more before you even touch the brake."),
    ("Which vehicles should you expect to stop at every railway crossing?", "School buses and vehicles carrying dangerous goods",
     ["Taxis and police cars", "Motorcycles", "Pickup trucks"], "Leave extra space behind them."),
    ("A car cuts into the space in front of you on the highway. What should you do?", "Ease off the accelerator to rebuild a safe gap",
     ["Speed up and follow closely", "Brake as hard as you can", "Flash your high beams at the driver"], "Drop back until you have your safe following distance again."),
    ("How far ahead should you look while driving in the city?", "About 12 to 15 seconds ahead", ["About one second ahead", "Only at the car in front", "Only at your speedometer"],
     "Looking well ahead gives you time to see hazards and react smoothly."),
]


def reaction(R, lv):
    v = R.choice([36, 54, 72, 90, 108, 126])
    t = R.choice([1.5, 2, 2.5, 3])
    a = v / 3.6 * t
    a = int(round(a))
    ms = int(v / 3.6)
    w = sorted({x for x in (int(round(a / 2)), a * 2, a + 10, ms, a + 5) if x != a and x > 0})[:3]
    ts = ("%g" % t).replace(".0", "")
    return item("At %d km/h you travel %d metres each second. A tired driver takes %s seconds to react to a hazard. How far does the car travel before braking starts?" % (v, ms, ts),
                "About %d m" % a, ["About %d m" % x for x in w], "%d m a second × %s seconds ≈ %d m. Being tired or distracted makes this distance longer." % (ms, ts, a))


def braking(R, lv):
    b = R.choice([30, 40, 50, 60])
    d = R.choice([6, 8, 10, 12, 14])
    k = R.choice([2, 3]) if b <= 40 else 2
    a = d * k * k
    w = sorted({x for x in (d * k, d + k, d * k * 3 if k == 2 else d * 6, a + d) if x != a})[:3]
    return item("A car needs about %d m to brake to a stop from %d km/h on a dry road. About how far would it need from %d km/h?" % (d, b, b * k),
                "About %d m" % a, ["About %d m" % x for x in w],
                "Braking distance grows with the square of speed: %d times the speed needs about %d times the distance (%d × %d = %d m)." % (k, k * k, d, k * k, a))


def gap_scene(P):
    wheres = ["on a dry city street", "on a dry highway", "on a quiet country road", "in light traffic on a dry day"]
    conds = ["in heavy rain", "on a snowy road", "at night", "behind a motorcycle", "behind a large truck", "in fog", "on an icy road", "while towing a trailer"]

    def f(R, lv):
        where = R.choice(wheres)
        bad = R.random() < 0.45
        cond = R.choice(conds) if bad else ""
        hwy = "highway" in where
        need = 3 if (P["id"] == "bc" and hwy) else 2
        c = R.choice([1, 2, 3, 4, 5])
        enough = c > need if bad else c >= need
        a = "Yes, the gap is enough" if enough else "No, you should drop back"
        w = ["Yes, the gap is enough", "No, you should drop back", "No, you should pass the vehicle at once", "Yes, and you could even move closer"]
        txt = where + ((" " + cond) if cond else "")
        return item("You are driving %s. The vehicle ahead passes a sign and you reach the sign %d second%s later. Is your following distance enough?" % (txt, c, "" if c == 1 else "s"),
                    a, [x for x in w if x != a][:3],
                    "Leave at least %s in good conditions%s, and more in rain, snow, fog, at night, when towing, or behind motorcycles and large trucks." %
                    ("two seconds", "" if P["id"] == "on" else " (three on highways in B.C.)"))
    return f


HWY_TF += [
    "when merging onto a highway you should signal and [look over your shoulder for a gap|stop at the end of the ramp|drive onto the shoulder|use your horn]",
    "on a highway you should keep a [steady speed and a safe gap|close gap to save fuel|speed well over the limit|stop-and-go pace]",
    "you should not stop on a highway [except in an emergency|to read a map|to make a phone call|to let a passenger out]",
    "if your vehicle breaks down on a highway you should [pull onto the shoulder and turn on your hazard lights|stop in your lane|walk across the lanes for help|reverse to the last exit]",
    "a truck making a wide right turn may [swing left first, so stay back|never need extra room|always stop first|turn from the left lane only]",
    "large trucks need [more distance to stop than cars|less distance to stop than cars|the same distance as bicycles|no extra room]",
    "the blind spots around a large truck are [beside the cab, beside the trailer and close behind it|only in front|only far behind|nowhere]",
    "after passing a truck you should return to your lane only when [you can see the whole front of the truck in your mirror|you are one car length ahead|the truck flashes its lights|you have counted to one]",
    "when you are passed by a large vehicle in wind or rain, you should [keep a firm grip and keep right|brake hard|speed up|move into the left lane]",
    "you should never pass a vehicle that has stopped [for a pedestrian at a crosswalk|in a parking lot|at a gas pump|in a driveway]",
    "before passing you must be able to see that the way ahead is [clear far enough to pass safely|empty for one car length|busy with trucks|wet]",
    "when passing a cyclist you must leave [{cyclist}|any space at all|half a metre|no space if you are quick]",
    "an on-ramp acceleration lane is used to [reach the speed of highway traffic|stop and wait|park|turn around]",
    "if you must slow down suddenly on a highway, your [hazard lights|high beams|horn|wipers] can warn drivers behind you",
    "an emergency vehicle with flashing lights and a siren coming towards you on an undivided road means you should [pull to the right and stop|keep going at the limit|stop in your lane in the middle|speed up]",
    "you must not follow a fire truck that is answering an alarm [too closely|at a safe distance|in another lane|from a parking lot]",
    "on a two-lane road, a passing lane added on your side lets [slower traffic keep right while others pass|everyone stop|traffic go both ways in it|parking]",
    "if a school bus has stopped and its red lights are flashing, you may go again when [the lights stop flashing or the bus moves|you have waited five seconds|the children reach the curb|no children are visible]",
]
HWY_QA += [
    ("Your car breaks down on a highway. What should you do first?", "Pull onto the shoulder as far as you can and turn on your hazard lights",
     ["Stop in your lane and walk to the next exit", "Stay in your lane and raise the hood", "Reverse along the shoulder to the last exit"],
     "Get off the travel lanes, use your hazard lights and stay in a safe place while you call for help."),
    ("A large truck ahead of you signals right but swings left first. What is it doing?", "Making a wide right turn; stay back and do not pass on the right",
     ["Changing its mind and turning left", "Letting you pass on the right", "Stopping for a breakdown"], "Large vehicles swing wide to turn. Do not squeeze between them and the curb."),
    ("When is it safe to move back into the lane after passing a truck?", "When you can see the whole front of the truck in your rear-view mirror",
     ["As soon as you pass its front bumper", "After you are one car length ahead", "When the truck flashes its lights"], "Leave plenty of room, because trucks need a long distance to stop."),
    ("How much space must you leave when passing a cyclist in {prov}?", "{cyclist}", ["Any space, if you are quick", "Half a metre", "No space if the cyclist waves you on"],
     "Give cyclists room, and slow down when you pass."),
]

EMS = {"You are driving on a two-lane road and an ambulance with lights and siren is coming from behind.": "Pull to the right edge of the road and stop",
       "You are stopped at a red light and a fire truck with lights and siren is coming from behind.": "Stay stopped unless you can move right safely without entering the intersection",
       "You are in the left lane of a multi-lane road and a police car with lights and siren is coming from behind.": "Signal, move to the right when it is safe, and stop",
       "You are on a divided highway and an ambulance with lights and siren is on the other side of the median.": "Keep going, but stay alert",
       "You are driving through a green light and a fire truck with siren is coming from behind.": "Clear the intersection, then pull to the right and stop",
       "A police car with lights flashing is stopped on the shoulder ahead of you.": "Slow down and move over a lane if it is safe",
       "An ambulance with its siren on is coming towards you on an undivided two-lane road.": "Pull to the right edge of the road and stop",
       "An emergency vehicle has just passed you and you want to pull back into traffic.": "Check it is safe, then go on, keeping well back from it"}


def ems(R, lv):
    s = R.choice(list(EMS))
    a = EMS[s]
    w = near(R, [x for x in set(EMS.values()) if x != a] + ["Speed up to stay ahead of it", "Stop right where you are, even in the intersection"], a)
    return item("%s What should you do?" % s, a, w,
                "Move to the right and stop for emergency vehicles using lights and a siren, without stopping in an intersection. On a divided highway, traffic on the other side does not have to stop.")


TRUCK = [("close behind the trailer", False), ("right beside the cab, on the right side", False), ("beside the middle of the trailer", False),
         ("directly in front of the cab, very close", False), ("far enough behind to see both of the truck's side mirrors", True),
         ("well ahead, where you can see the whole truck in your rear-view mirror", True)]


def truck(R, lv):
    s, ok = R.choice(TRUCK)
    a = "Probably, if you can see the driver in the mirror" if ok else "Probably not; you are in a blind spot"
    w = [x for x in ["Probably, if you can see the driver in the mirror", "Probably not; you are in a blind spot", "Always, because trucks have cameras",
                     "Only if you flash your headlights"] if x != a]
    return item("You are driving %s of a large truck. Can the truck driver see you?" % s, a, w,
                "Large trucks have big blind spots beside the cab, along the trailer, close behind and just in front. If you cannot see the driver in the truck's mirror, the driver cannot see you.")


def cyclist(P):
    def f(R, lv):
        lim = R.choice([30, 40, 50, 60, 70, 80])
        d = R.choice([0.5, 0.8, 1.0, 1.2, 1.5, 2.0])
        if P["id"] == "bc":
            need = 1.0 if lim <= 50 else 1.5
            rule = "In B.C., leave at least 1 m when the limit is 50 km/h or less, and 1.5 m when it is higher."
        else:
            need = 1.0
            rule = "In Ontario, leave at least 1 metre between your vehicle and a cyclist when passing, where practical."
        ok = d >= need
        a = "Yes, that is enough space" if ok else "No, you must leave more space"
        w = [x for x in ["Yes, that is enough space", "No, you must leave more space", "Yes, cyclists must move over for you", "Only if you sound your horn first"] if x != a]
        ds = ("%g" % d).replace(".", ".")
        return item("In %s you want to pass a cyclist on a road with a %d km/h limit, leaving %s metre%s of space. Is that enough?" % (P["prov"], lim, ds, "" if d == 1 else "s"),
                    a, w, rule + " If you cannot, wait until you can.")
    return f


LINEP = {"a broken yellow line on your side": True, "a solid yellow line on your side": False, "two solid yellow lines": False,
         "a broken yellow line, with a passing lane sign on your side": True}
LOCP = {"on a long straight stretch with a clear view and no oncoming traffic": None,
        "as you come near the top of a hill": "You cannot see oncoming traffic beyond the top of a hill.",
        "on a curve where you cannot see far ahead": "You cannot see far enough ahead on a curve.",
        "within 30 m of a railway crossing": "Passing within 30 m of a railway crossing is not allowed.",
        "within 30 m of a pedestrian crosswalk": "Passing within 30 m of a crosswalk is not allowed.",
        "while an oncoming car is close": "There is not enough clear space to pass and return safely.",
        "in thick fog": "You cannot see far enough ahead to pass safely."}
AHEAD = ["a farm tractor with a slow-moving vehicle sign", "a slow delivery truck", "a car going 20 km/h under the limit", "a cyclist riding near the edge of the road"]


def pass_scene(R, lv):
    ln = R.choice(list(LINEP))
    loc = R.choice(list(LOCP))
    ah = R.choice(AHEAD)
    ok = LINEP[ln] and LOCP[loc] is None
    if ok:
        a, why = "Yes, if it is safe", "The line on your side is broken and you can see far enough ahead, so you may pass when it is safe."
    elif not LINEP[ln]:
        a, why = "No", "A solid yellow line on your side means you must not cross it to pass."
    else:
        a, why = "No", LOCP[loc]
    if "cyclist" in ah and not ok and not LINEP[ln]:
        why += " Wait behind the cyclist until it is safe and legal to pass with enough space."
    w = [x for x in ["Yes, if it is safe", "No", "Only if you sound your horn first", "Only if the driver ahead waves you on"] if x != a]
    return item("You are behind %s on a two-lane road. The centre has %s, and you are %s. May you pass?" % (ah, ln, loc), a, w, why)


BUSROAD = {"a two-lane road": True, "a four-lane road without a median": True, "a divided highway with a raised median": False,
           "a road with a centre left-turn lane and no median": True}
BUSDIR = {"behind the bus": "back", "coming towards the bus from the other direction": "front"}
BUSL = {"its upper amber lights are flashing": "amber", "its upper red lights are flashing and its stop arm is out": "red",
        "its red lights have stopped flashing and it is starting to move": "off"}


def bus_scene(P):
    def f(R, lv):
        road = R.choice(list(BUSROAD))
        d = R.choice(list(BUSDIR))
        l_ = R.choice(list(BUSL))
        k = BUSL[l_]
        must = BUSDIR[d] == "back" or BUSROAD[road]
        if k == "amber":
            a = "Slow down and be ready to stop" if must else "Go on carefully, watching for children"
        elif k == "red":
            a = "Stop and wait until the lights stop flashing" if must else "Go on carefully, watching for children"
        else:
            a = "Go on carefully, watching for children"
        w = [x for x in ["Slow down and be ready to stop", "Stop and wait until the lights stop flashing", "Go on carefully, watching for children",
                         "Pass the bus quickly before it stops"] if x != a]
        return item("A school bus on %s, and you are %s. %s What should you do?" % (road, d, cap(l_) + "."), a, w,
                    "Amber lights: the bus is about to stop. Red lights: stop%s. Oncoming traffic must also stop unless a median separates the road." %
                    (" at least 20 m behind it if you are following" if P["id"] == "on" else ""))
    return f


HWY_TF += [
    "you may pass on the right only where there is [a lane for it|a wide shoulder|a sidewalk|a ditch]",
    "if the vehicle ahead is turning left you may pass on the right if there is room [without using the shoulder|on the shoulder|on the sidewalk|in a parking lane]",
    "you must not pass within 30 m of a [railway crossing|gas station|bus shelter|parking lot]",
    "you must not pass near the top of a hill because [you cannot see oncoming traffic|it uses more fuel|trucks are slower there|it is always icy]",
    "you should not pass in fog because [you cannot see far enough ahead|your lights may fail|it is always illegal on highways|the road is narrower]",
    "after passing, signal and return to your lane when you can see the [vehicle you passed in your rear-view mirror|vehicle's driver|next sign|centre line]",
    "a vehicle with a slow-moving vehicle sign may be passed only when it is [safe and legal|in a school zone|on a curve|near a hilltop]",
    "the flashing amber lights on a school bus warn that it will [soon stop|turn right|speed up|leave the road]",
    "when a school bus turns off its flashing red lights and starts to move, you may [go on carefully|pass it at once on the right|sound your horn|drive past quickly]",
]


PARK_TF += [
    "when turning left from a one-way street, start from the [left lane|right lane|centre lane|curb lane on the right]",
    "when turning left onto a one-way street, finish in the [left lane|right lane|centre lane|shoulder]",
    "when turning left from a two-way street, start just to the right of the [centre line|right curb|shoulder|sidewalk]",
    "you should not swing [wide|left|right|forward] before making a right turn",
    "a three-point turn should be made only where [the road is quiet and you can see far both ways|traffic is heavy|there is a hill|there is a curve]",
    "when backing up, you should go [slowly|quickly|in a high gear|without looking]",
    "a backup camera [helps, but you must still look around|replaces looking back|makes shoulder checks useless|works only at night]",
    "when you leave a parked spot on the right side of the road, signal [left and check your blind spot|right and go|nothing and go|with your horn]",
    "you must not park within an intersection or [on a crosswalk|in a parking lot|on a driveway you own|in a marked space]",
    "you must not park where you would [block a driveway or a lane of traffic|be in a marked space|be close to the curb|be under a street light]",
    "double parking means parking [beside another parked vehicle on the road side|in two spaces in a lot|in your own driveway|on a hill]",
    "you must not park on a bridge or [in a tunnel|in a parking garage|in a driveway|at home]",
    "an accessible parking space may be used only with [a valid permit displayed|your hazard lights on|a passenger in the car|a short stop]",
    "before you get out of a parked car on the street side you should [check for cyclists and traffic|open the door quickly|sound the horn|turn on the high beams]",
    "the Dutch reach means opening the driver's door with your [right hand, so you turn and look back|left hand|elbow|knee]",
    "a cyclist may signal a right turn with the [right arm straight out|left arm straight out|left arm down|right arm down]",
    "you should cancel your signal after you [finish the turn or lane change|start the engine|stop at a light|park]",
    "you should signal before you [pull away from the curb|stop at a red light in your lane|speed up|turn on your lights]",
]
PARK_QA += [
    ("You want to turn left from a one-way street onto another one-way street. Which lanes should you use?", "Start in the left lane and finish in the left lane",
     ["Start in the right lane and finish in the right lane", "Start in the left lane and finish in the right lane", "Start in the centre lane and finish anywhere"],
     "On one-way streets, turn left from the leftmost lane into the leftmost lane."),
    ("What is the safest way to open the driver's door when parked on the street?", "Use your right hand, so you turn and look back for cyclists",
     ["Push it open quickly with your left hand", "Open it a little and wait for a horn", "Open it only after dark"], "This is often called the Dutch reach."),
    ("You are leaving a parking spot at the curb. What should you do?", "Signal, check your mirrors and blind spot, and pull out when there is a safe gap",
     ["Pull out quickly before traffic arrives", "Sound your horn and pull out", "Back out into the lane"], "Yield to traffic and cyclists already on the road."),
]

TURNS = [("a two-way street", "a two-way street", "left", "Start just right of the centre line and end just right of the centre line"),
         ("a two-way street", "a two-way street", "right", "Start close to the right curb and end in the right lane"),
         ("a one-way street", "a one-way street", "left", "Start in the left lane and end in the left lane"),
         ("a one-way street", "a two-way street", "left", "Start in the left lane and end just right of the centre line"),
         ("a two-way street", "a one-way street", "left", "Start just right of the centre line and end in the left lane"),
         ("a one-way street", "a one-way street", "right", "Start in the right lane and end in the right lane"),
         ("a multi-lane two-way street", "a multi-lane two-way street", "left", "Start in the left lane next to the centre line and end in the lane just right of the centre line")]


def turn_lane(R, lv):
    a_, b_, d, ans = R.choice(TURNS)
    w = near(R, [x[3] for x in TURNS if x[3] != ans], ans)
    return item("You are turning %s from %s onto %s. Which lanes should you use?" % (d, a_, b_), ans, w,
                "Turn from the lane closest to the direction you are turning, into the matching lane, without swinging wide.")


def park_dist(P):
    if P["id"] == "bc":
        items = [("a fire hydrant", 5), ("the approach side of a crosswalk", 6), ("the nearest rail of a railway crossing", 15)]
    else:
        items = [("a fire hydrant", 3)]

    def f(R, lv):
        what, need = R.choice(items)
        d = R.choice(sorted({1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20}))
        ok = d >= need
        a = "Yes" if ok else "No, it is too close"
        w = [x for x in ["Yes", "No, it is too close", "Only if you stay in the car", "Only for ten minutes"] if x != a]
        return item("In %s you want to park %d metre%s from %s. Is this allowed?" % (P["prov"], d, "" if d == 1 else "s", what), a, w,
                    "You must park at least %d metres from %s." % (need, what))
    return f


UTURN = {"on a curve": False, "near the top of a hill": False, "on a bridge": False, "near a railway crossing": False,
         "where a NO U-TURN sign is posted": False, "on a quiet straight street where you can see far in both directions and no sign forbids it": True,
         "in a tunnel": False}


def uturn(P):
    def f(R, lv):
        if P["id"] == "on" and R.random() < 0.4:
            d = R.choice([50, 80, 100, 120, 150, 200, 250])
            ok = d >= 150
            a = "Yes, if no sign forbids it" if ok else "No, you cannot see far enough"
            w = [x for x in ["Yes, if no sign forbids it", "No, you cannot see far enough", "Only at night", "Only if you sound your horn"] if x != a]
            return item("In Ontario you want to make a U-turn on a straight road where you can see %d m in both directions. May you?" % d, a, w,
                        "In Ontario you must be able to see at least 150 m in both directions to make a U-turn.")
        s = R.choice(list(UTURN))
        ok = UTURN[s]
        a = "Yes, if it is safe" if ok else "No"
        w = [x for x in ["Yes, if it is safe", "No", "Only if you use your hazard lights", "Only if no one is behind you"] if x != a]
        return item("May you make a U-turn %s?" % s, a, w, "Never turn around where other drivers cannot see you in time or where a sign forbids it.")
    return f


# ---------- reading parking signs ----------
DAYS = {"MON–FRI": [0, 1, 2, 3, 4], "MON–SAT": [0, 1, 2, 3, 4, 5], "SAT–SUN": [5, 6]}
DLONG = {"MON–FRI": "Monday to Friday", "MON–SAT": "Monday to Saturday", "SAT–SUN": "on Saturday and Sunday"}
DNAME = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def hm(h):
    hh = int(h)
    mm = int(round((h - hh) * 60))
    ap = "a.m." if hh < 12 else "p.m."
    h12 = hh % 12 or 12
    return "%d:%02d %s" % (h12, mm, ap)


def hs(h):
    return ("%d %s" % (h % 12 or 12, "a.m." if h < 12 else "p.m.")).replace(" ", "\u00a0")


def psign(kind, t1, t2, dk, mx=None):
    import ca_drv_signs as S
    if kind == "no":
        top = S.circ(50, 26, 19, "none", S.RED, 4) + S.T(50, 35, "P", 24) + S.path("M37 13L63 39", S.RED, 4)
    else:
        top = S.circ(50, 26, 19, "none", S.GRN, 4) + S.T(50, 35, "P", 24, S.GRN)
    g = S.rect(18, 2, 64, 96, S.WHT, "#555", 1, 4) + S.rect(21, 5, 58, 90, "none", S.BLK, 1.8, 3) + top
    if mx:
        g += S.T(50, 59, "%d HOUR" % mx if mx == 1 else "%d HOURS" % mx, 8.5)
    g += S.T(50, 72, "%s–%s" % (hs(t1).replace("\u00a0", " "), hs(t2).replace("\u00a0", " ")), 7.2) + S.T(50, 86, dk, 9)
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='150' role='img' aria-label='parking sign'>%s</svg></div>" % g


def parking_sign(R, lv):
    kind = R.choice(["no", "yes"])
    dk = R.choice(list(DAYS))
    t1 = R.choice([7, 8, 9, 15, 16])
    t2 = t1 + R.choice([2, 3]) if kind == "no" else t1 + R.choice([8, 9, 10]) if t1 < 12 else t1 + 3
    mx = R.choice([1, 2, 3]) if kind == "yes" else None
    day = R.randrange(7)
    dur = R.choice([0.5, 1, 2, 3, 4])
    inside = R.random() < 0.6
    if inside:
        start = R.choice([t1 + x / 4.0 for x in range(0, int((t2 - t1) * 4))])
    else:
        start = R.choice([t1 - dur - 1, t2 + 0.25, t2 + 1])
    if start < 6 or start + dur > 22:
        return None
    end = start + dur
    on_day = day in DAYS[dk]
    overlap = on_day and start < t2 and end > t1
    if kind == "no":
        ok = not overlap
        why = "No parking from %s to %s, %s. %s" % (hm(t1), hm(t2), DLONG[dk],
                                                                  "Your stay falls inside those times." if overlap else "Your stay is outside those times, so the sign does not apply.")
    else:
        if overlap and not (start >= t1 and end <= t2):
            return None
        ok = (not overlap) or dur <= mx
        why = "From %s to %s, %s, you may park for up to %d hour%s. %s" % (hm(t1), hm(t2), DLONG[dk], mx, "" if mx == 1 else "s",
                                                                          ("Your stay fits the limit." if ok else "Your stay is longer than the limit.") if overlap else
                                                                          "Your stay is outside those times, so the time limit does not apply.")
    ds = {0.5: "30 minutes", 1: "1 hour", 2: "2 hours", 3: "3 hours", 4: "4 hours"}[dur]
    a = "Yes" if ok else "No"
    w = ["No" if ok else "Yes", "Only if you leave your hazard lights on", "Only if you stay in the vehicle"]
    it = item(psign(kind, t1, t2, dk, mx) + "It is %s on a %s. You want to park here for %s. May you?" % (hm(start), DNAME[day], ds), a, w, why)
    it["key"] = "%s %s %d %d %s" % (kind, dk, t1, t2, mx)
    return it


ROW_TF += [
    "when a traffic light is not working, you treat the intersection as [an all-way stop|a green light|a yield sign for the cross street|a one-way street]",
    "at an intersection, you must yield to a pedestrian who has started crossing [even if your light turns green|only on a walk signal|only in a school zone|only at night]",
    "you should look [left, ahead and right|only left|only ahead|only in your mirror] before entering an intersection",
    "a stop sign with a small sign saying ALL-WAY means [every direction must stop|only you must stop|only trucks must stop|the cross street may go]",
    "a driver turning right on a red light must yield to [pedestrians and traffic with a green light|no one|only trucks|only cyclists on sidewalks]",
    "when an intersection is blocked by traffic, you should wait [behind the stop line or crosswalk|in the middle of the intersection|on the crosswalk|beside the curb on the far side]",
    "a driver must yield to a cyclist who is [riding straight through in a bicycle lane|on the sidewalk far away|parked on a rack|walking a bike in a store]",
]
SPEED_TF += [
    "in a school zone you should slow down and watch for [children who may run into the road|deer|trucks|snowplows]",
    "the speed limit in a school zone applies at the times shown on the [sign|school calendar|radio|police report]",
    "a sudden stop at high speed puts you at risk of being [hit from behind|stopped by police for parking|given a parking ticket|charged with loitering]",
    "you should check your speedometer often, especially after [leaving a highway|parking|starting the car|turning on the radio]",
    "after driving fast on a highway, a normal speed can [feel slower than it is|feel faster than it is|feel the same|make you sleepy]",
    "when a sign shows a lower limit for a construction zone, you must [obey it while the sign applies|ignore it if no one is working|drive at the normal limit|stop]",
    "driving at the same speed as the traffic around you, within the limit, is usually [safer than driving much faster or slower|illegal|only for trucks|only for winter]",
    "on a gravel road you should drive [slower than on pavement|faster than on pavement|at the same speed as on pavement|only at night]",
]
HWY_TF += [
    "on a multi-lane highway you should use the left lane mainly [for passing|for cruising at any speed|for slow vehicles|for stopping]",
    "you should not drive alongside another vehicle in its [blind spot|lane|mirror view|front view]",
    "when two lanes merge into one, drivers should take turns, in a [zipper merge|race to the front|stop-and-wait order|single file from the right only]",
    "if a vehicle is passing you on a two-lane road and an oncoming car appears, you should [slow down to help it get back in|speed up|move left|flash your high beams]",
    "highway exits are usually on the [right|left|centre|shoulder]",
    "when you leave a highway, check the speed sign on the ramp because ramps often have a [lower advised speed|higher speed limit|no speed limit|minimum speed]",
    "at night on a highway you should dim your high beams when [an oncoming vehicle comes near|you pass a sign|you are alone|you see a rest area]",
    "a solid line between a highway lane and the on-ramp means [do not change lanes across it|merge now|stop|park]",
]
