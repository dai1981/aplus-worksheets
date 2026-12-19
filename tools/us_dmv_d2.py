# -*- coding: utf-8 -*-
"""DMV permit test practice, part 2: rules of the road (us_dmv.py rules-of-the-road)."""
import us_dmv as D
from sci_common import item
from us_dmv_d1 import U


def pick3(R, opts, ans):
    w = [x for x in opts if x != ans]
    R.shuffle(w)
    return w[:3]


# ================================================================ right of way
WHO = ["You go first", "The other driver goes first", "You may both go at the same time", "The driver of the larger vehicle goes first", "The driver who honks first goes first"]
MV = ["go straight", "turn left", "turn right"]


def four_way(R, lv):
    rel = R.choice(["on your right", "on your left", "straight across from you"])
    order = R.choice(["first", "other", "same"])
    me, ot = R.choice(MV), R.choice(MV)
    if order == "first":
        a, why = WHO[0], "The vehicle that stops first goes first."
        when = "You stop first, and a moment later another car stops %s." % rel
    elif order == "other":
        a, why = WHO[1], "The vehicle that stops first goes first."
        when = "Another car stops %s, and a moment later you stop." % rel
    else:
        when = "You and a car %s stop at the same time." % rel
        if rel == "on your right":
            a, why = WHO[1], "When two vehicles stop at the same time, the driver on the left yields to the driver on the right."
        elif rel == "on your left":
            a, why = WHO[0], "When two vehicles stop at the same time, the driver on the left yields to the driver on the right, so the other driver yields to you."
        else:
            if me == "turn left" and ot != "turn left":
                a, why = WHO[1], "Drivers facing each other may go together, but a driver turning left yields to the oncoming driver."
            elif ot == "turn left" and me != "turn left":
                a, why = WHO[0], "Drivers facing each other may go together, but the driver turning left yields to you."
            else:
                a, why = WHO[2], "Drivers facing each other whose paths do not cross may go at the same time."
    q = "You are at a four-way stop and want to %s. %s The other driver wants to %s. Who should go first?" % (me, when, ot)
    return item(q, a, pick3(R, WHO, a), why)


def uncontrolled(R, lv):
    k = R.randrange(5)
    if k == 0:
        rel = R.choice(["on your right", "on your left"])
        a = WHO[1] if rel == "on your right" else WHO[0]
        return item("You reach an intersection with no signs or signals at the same time as a car %s. Who should go first?" % rel, a, pick3(R, WHO, a),
                    "At an uncontrolled intersection, yield to the vehicle on your right when you arrive at the same time.")
    if k == 1:
        a = "The car already in the intersection"
        return item("At an intersection with no signs, a car is already crossing when you arrive. Who has the right of way?", a,
                    ["You, because you are on the right", "Whoever is going faster", "Whoever is turning left"], "Yield to vehicles already in the intersection.")
    if k == 2:
        side = R.choice(["driveway", "alley", "parking lot", "private road"])
        a = "You must yield to traffic and pedestrians on the road"
        return item("You are pulling out of a %s onto a public road. Who has the right of way?" % side, a,
                    ["Traffic on the road must yield to you", "Whoever honks first", "You, if you signal"],
                    "Vehicles entering a road from a driveway, alley or parking lot yield to all traffic and pedestrians on the road and sidewalk.")
    if k == 3:
        a = "You must yield to traffic on the through road"
        return item("You reach a T-intersection without signs; your road ends at a through road. Who has the right of way?", a,
                    ["Traffic on the through road must yield to you", "The driver turning right", "The larger vehicle"],
                    "At a T-intersection the driver on the road that ends yields to traffic on the through road.")
    a = "Yield to traffic already in the roundabout"
    return item("You are entering a roundabout. What must you do?", a,
                ["Traffic in the roundabout must yield to you", "Stop in the circle to let others in", "Go clockwise around the center"],
                "Slow down, yield to vehicles already in the circle, and enter when there is a gap. Drive counterclockwise.")


LEFT = [("an oncoming car is going straight", "Yield and wait until it has passed", "Drivers turning left yield to oncoming traffic."),
        ("an oncoming car is turning right into the same street", "Yield and wait until it has passed", "Oncoming traffic, even if turning, has the right of way over your left turn."),
        ("a pedestrian is crossing the street you are turning into", "Wait for the pedestrian to finish crossing", "Pedestrians in the crosswalk have the right of way."),
        ("the oncoming lanes are clear and no one is walking", "Turn when you can do so safely", "With no one to yield to, you may complete the turn."),
        ("an oncoming car is far away and you have plenty of time", "Turn when you can do so safely", "Turn if the gap is big enough to finish the turn safely.")]
LEFT_A = ["Yield and wait until it has passed", "Wait for the pedestrian to finish crossing", "Turn when you can do so safely",
          "Turn quickly before it reaches you", "Honk and turn", "Stop in the middle of the oncoming lane"]


def left_turn(R, lv):
    sit, a, why = R.choice(LEFT)
    light = R.choice(["a steady green light", "a green light with no arrow"])
    return item("You want to turn left at %s, and %s. What should you do?" % (light, sit), a, pick3(R, LEFT_A, a), why)


EMERG = [("You hear a siren and see flashing lights behind you on a two-lane road.", "Pull to the right edge of the road and stop until it passes"),
         ("An ambulance with siren on comes toward you on a two-lane road.", "Pull to the right edge of the road and stop until it passes"),
         ("A fire truck with lights flashing comes up behind you while you are in an intersection.", "Drive through the intersection, then pull right and stop"),
         ("You are on a multi-lane freeway when a police car with siren on comes up behind you.", "Move to the right when it is safe and slow down or stop"),
         ("A police car with flashing lights is stopped on the shoulder ahead.", "Move over a lane if you can; if not, slow down"),
         ("A tow truck with flashing lights is stopped on the shoulder ahead.", "Move over a lane if you can; if not, slow down")]
EMERG_A = ["Pull to the right edge of the road and stop until it passes", "Drive through the intersection, then pull right and stop",
           "Move to the right when it is safe and slow down or stop", "Move over a lane if you can; if not, slow down",
           "Speed up to stay ahead of it", "Stop right where you are, even in the intersection", "Follow it closely to get through traffic"]


def emergency(R, lv):
    sit, a = R.choice(EMERG)
    return item(sit + " What should you do?", a, pick3(R, EMERG_A, a),
                "Emergency vehicles using sirens and lights have the right of way. Never stop in an intersection; clear it first. Move-over laws in every state require you to move over or slow down for stopped emergency vehicles, and many states include tow trucks and road crews.")


ROW_QA = [
    ("What does right of way mean?", "Who must yield and who may go first",
     ["The right lane of a road", "A road that belongs to the state", "Permission to drive faster"], "Right-of-way rules decide who goes first. The law says who must yield; it never gives anyone the right to cause a crash."),
    ("Another driver fails to yield to you when you have the right of way. What should you do?", "Let the other driver go to avoid a crash",
     ["Keep going because you have the right of way", "Speed up to block them", "Honk and keep going"], "Never insist on the right of way. Avoiding a crash comes first."),
    ("Who has the right of way at a marked or unmarked crosswalk?", "Pedestrians in the crosswalk",
     ["Drivers going straight", "Drivers turning right", "Whoever is bigger"], "Drivers must yield to pedestrians in crosswalks, marked or not."),
    ("A pedestrian with a white cane or a guide dog is crossing. What should you do?", "Stop and let the person cross, even if they are not in a crosswalk",
     ["Honk to warn them", "Drive slowly around them", "Go if your light is green"], "Blind pedestrians always have the right of way. Do not honk; it can confuse them."),
    ("When you turn right, who must you yield to?", "Pedestrians and bicyclists crossing your path",
     ["Only cars behind you", "No one, if you signal", "Only buses"], "Check the crosswalk and the bike lane before turning right."),
    ("You are turning left into a driveway across oncoming traffic. Who goes first?", "Oncoming traffic",
     ["You, because you signaled", "Whoever is closer", "You, if you are in the center lane"], "Drivers turning left yield to oncoming vehicles."),
    ("Who has the right of way when you are entering a freeway?", "Traffic already on the freeway",
     ["You, because you are merging", "Whoever is faster", "Trucks only"], "Adjust your speed on the ramp to fit into a gap."),
    ("A funeral procession with headlights on is passing through an intersection. What should you do?", "Let the whole procession pass, even if your light turns green",
     ["Join the procession", "Cut between two of its cars", "Honk to get through"], "In most states funeral processions have the right of way; do not cut into them."),
    ("A school bus ahead has stopped with red lights flashing on a two-lane road. What must you do?", "Stop and wait until the lights stop flashing",
     ["Pass slowly on the left", "Pass if no children are visible", "Honk and pass"], "Drivers in both directions stop for a school bus with flashing red lights on an undivided road."),
    ("You arrive at an intersection where a police officer is directing traffic against a green light. What do you do?", "Follow the officer’s signals",
     ["Follow the green light", "Turn around", "Wait for the light to turn red"], "An officer’s directions override signals."),
    ("Two cars are at a two-way stop: you have the stop sign and the cross street does not. Who goes first?", "Traffic on the cross street",
     ["You, after stopping", "Whoever arrived first", "The car on the right"], "After stopping, wait for a safe gap in cross traffic, which does not have to stop."),
    ("You are on a road that ends in a T, and a car is coming on the through road. What must you do?", "Yield to the car on the through road",
     ["Go first because you are on the right", "Honk and go", "Speed up to beat it"], "The through road has the right of way at a T-intersection."),
    ("When must you yield to a bus pulling away from a bus stop?", "In many states, when the bus signals to re-enter traffic",
     ["Never", "Only on weekends", "Only if it honks"], "Many states require drivers to yield to buses re-entering traffic from a stop."),
    ("Which way do you drive in a roundabout?", "Counterclockwise (to the right of the center island)",
     ["Clockwise", "Either way", "Straight through the center"], "In the United States you keep the center island on your left."),
    ("How do you leave a roundabout?", "Signal right and exit, watching for pedestrians",
     ["Stop in the circle and back out", "Cut across the center", "Signal left and exit"], "Use your right turn signal as you pass the exit before yours."),
    ("You are in a roundabout and an emergency vehicle approaches. What should you do?", "Leave at the next exit and pull over",
     ["Stop inside the roundabout", "Drive faster around the circle", "Back up to the entry"], "Do not stop in the circle; exit, then pull over."),
    ("What should you do before you go through an intersection on a green light?", "Look left, right and left again for anyone running the light",
     ["Speed up without looking", "Close your eyes for a moment", "Honk to warn others"], "Some crashes happen when other drivers run red lights."),
    ("Who must yield when a car is backing out of a parking space and a pedestrian is walking behind it?", "The driver must yield to the pedestrian",
     ["The pedestrian must yield", "No one", "Whoever is faster"], "Drivers backing up yield to everyone behind them."),
    ("When can you enter a crosswalk where children are crossing with a crossing guard?", "Only after the guard leaves the road and signals you to go",
     ["When the children reach the curb", "When the light is green", "Whenever there is a gap"], "Obey school crossing guards at all times."),
    ("You are turning left at a flashing yellow arrow, and a car is coming straight toward you. What do you do?", "Wait for it to pass",
     ["Turn quickly in front of it", "Honk and turn", "Stop in the middle of the road"], "A flashing yellow arrow means turn only after yielding."),
    ("Who has the right of way at an intersection where the traffic signals are not working?", "Treat it as an all-way stop: the first to stop goes first",
     ["Drivers on the larger road", "Drivers going straight", "Drivers turning right"], "A dark signal is treated like an all-way stop."),
    ("A pedestrian starts crossing against a DON’T WALK signal in front of you. What should you do?", "Stop and let the pedestrian cross",
     ["Keep going because the pedestrian is wrong", "Honk and keep going", "Drive around the pedestrian"], "You must still do everything you can to avoid hitting a pedestrian."),
    ("You are crossing a sidewalk to enter a driveway. What must you do?", "Yield to pedestrians on the sidewalk",
     ["Honk so pedestrians move", "Drive across quickly", "Stop only if a child is there"], "Pedestrians on the sidewalk have the right of way."),
]
ROW_TF = [
    "at a four-way stop the vehicle that [stopped first|is largest|is turning|is fastest] goes first",
    "when two vehicles stop at the same time, the driver on the left yields to the driver on the [right|left|road with more traffic|bigger vehicle]",
    "at an uncontrolled intersection you yield to a vehicle that arrives at the same time on your [right|left|behind you|road with fewer lanes]",
    "a driver turning left must yield to [oncoming traffic|traffic behind|parked cars|no one] going straight",
    "drivers leaving a driveway or parking lot must yield to [traffic on the road|no one|only trucks|only buses]",
    "at a T-intersection without signs, the driver on the road that ends yields to [traffic on the through road|no one|only pedestrians|the car behind]",
    "you must yield to pedestrians [in marked and unmarked crosswalks|only in painted crosswalks|only at signals|only at schools]",
    "a blind pedestrian is identified by a [white cane or guide dog|yellow umbrella|reflective vest|whistle]",
    "you should never [insist on|give up|think about|ask about] the right of way if it could cause a crash",
    "when you hear a siren behind you, you should pull to the [right|left|middle|nearest median] and stop",
    "you should not stop for an emergency vehicle [inside an intersection|on the right edge|after clearing the intersection|on a quiet street]",
    "move-over laws require you to move over or [slow down|honk|stop in your lane|flash your lights] for stopped emergency vehicles",
    "traffic entering a roundabout must yield to traffic [already in the circle|entering behind it|leaving the circle|parked nearby]",
    "in the United States, you go around a roundabout [counterclockwise|clockwise|either way|through the center]",
    "drivers entering a freeway must yield to [freeway traffic|cars on the ramp behind them|trucks only|no one]",
    "a funeral procession usually has the right of way [even when the light changes|only on weekends|never|only on highways]",
    "drivers must stop for a school bus with flashing red lights on [an undivided road in both directions|a divided highway in both directions|only on the same side|no road]",
    "a driver backing up must yield to [everyone behind the vehicle|no one|only cars|only bicycles]",
    "a vehicle already in an intersection should be allowed to [finish crossing|stop|back up|turn around]",
    "at a two-way stop, drivers with the stop sign yield to [cross traffic that does not stop|no one|only turning cars|only trucks]",
    "when you turn right you must yield to [pedestrians and bicyclists crossing your path|no one|only buses|only motorcycles]",
    "a dark traffic signal should be treated as [an all-way stop|a green light|a yield sign for the main road|a flashing yellow]",
    "you should look left, right and left again [before entering an intersection|only at night|only at stop signs|after crossing]",
    "a pedestrian crossing against the signal [must still be avoided by drivers|may be hit if you have a green light|loses all protection|must be honked at]",
    "drivers crossing a sidewalk must yield to [pedestrians|no one|only children|only joggers]",
    "you may not enter an intersection if [you cannot get all the way across|the light is green|traffic is light|it is daytime]",
    "the law says who must [yield|speed up|honk|park]; it does not give anyone the right to cause a crash",
    "a car turning left on a flashing yellow arrow must yield to [oncoming traffic and pedestrians|no one|traffic behind|parked cars]",
    "you must obey a school crossing guard’s signal [at all times|only at red lights|only in the morning|only if children are present]",
    "when leaving a roundabout you use your [right|left|hazard|no] turn signal",
    "you should leave a roundabout and then pull over when [an emergency vehicle approaches|you miss your exit|traffic is light|it is raining]",
    "a driver who misses an exit in a roundabout should [go around again|stop and back up|exit the wrong way|cut across the center]",
    "an officer directing traffic [overrides|has less force than|has the same force as only|cannot override] a traffic signal",
]

# ================================================================ turns and lane changes
HAND = [("left arm and hand stretched straight out", "Left turn"), ("left forearm and hand pointing up", "Right turn"),
        ("left forearm and hand pointing down", "Slow down or stop")]


def hand_sig(R, lv):
    pos, a = R.choice(HAND)
    if R.random() < 0.5:
        return item("A driver holds the %s out of the window. What does this hand signal mean?" % pos, a,
                    pick3(R, ["Left turn", "Right turn", "Slow down or stop", "Pass me now", "Change lanes"], a),
                    "Hand signals: arm straight out = left turn; forearm up = right turn; forearm down = slow down or stop.")
    w = [x[0] for x in HAND if x[1] != a] + ["right arm waving in a circle"]
    return item("Your turn signals do not work. Which hand signal shows a %s?" % a.lower(), "Hold your " + pos, ["Hold your " + x for x in w[:3]],
                "Hand signals: arm straight out = left turn; forearm up = right turn; forearm down = slow down or stop.")


def turn_lanes(R, lv):
    d = R.choice(["left", "right"])
    fr = R.choice(["two-way", "one-way"])
    to = R.choice(["two-way", "one-way"])
    if d == "right":
        start, end = "the right lane, close to the right curb", "the right lane of the new street"
    else:
        start = "the left lane, just right of the center line" if fr == "two-way" else "the far left lane"
        end = "the left lane, just right of the center line" if to == "two-way" else "the far left lane"
    ask = R.choice(["start", "end"])
    opts = ["the right lane, close to the right curb", "the left lane, just right of the center line", "the far left lane",
            "the right lane of the new street", "any lane you like", "the middle of the intersection"]
    a = start if ask == "start" else end
    q = ("You are turning %s from a %s street onto a %s street. Which lane should you %s?"
         % (d, fr, to, "turn from" if ask == "start" else "end in"))
    return item(q, a, pick3(R, opts, a),
                "Right turns: from the right lane into the right lane. Left turns: from the lane nearest the center line (or the far left lane of a one-way street) "
                "into the lane just right of the center line (or the far left lane of a one-way street). Do not swing wide.")


STEPS = ["Check your mirrors", "Turn on your turn signal", "Check your blind spot by looking over your shoulder",
         "Make sure there is a safe gap", "Steer smoothly into the new lane", "Turn off your signal"]


def lane_steps(R, lv):
    i = R.randrange(len(STEPS) - 1)
    a = STEPS[i + 1]
    w = [x for j, x in enumerate(STEPS) if j != i + 1 and j != i]
    R.shuffle(w)
    return item("When changing lanes, which step comes right after “%s”?" % STEPS[i].lower(), a, w[:3],
                "Order: " + ", ".join(s.lower() for s in STEPS) + ".")


DUAL = [("left", "the left one of the two turn lanes", "the left lane of the two lanes you turn into"),
        ("left", "the right one of the two turn lanes", "the right lane of the two lanes you turn into"),
        ("right", "the right one of the two turn lanes", "the right lane of the two lanes you turn into"),
        ("right", "the left one of the two turn lanes", "the left lane of the two lanes you turn into")]


def dual(R, lv):
    d, start, end = R.choice(DUAL)
    opts = ["the left lane of the two lanes you turn into", "the right lane of the two lanes you turn into", "whichever lane is empty", "the far lane across the road"]
    return item("Two lanes turn %s together at an intersection. You are in %s. Which lane should you end in?" % (d, start), end, [x for x in opts if x != end],
                "When two lanes turn together, stay in the matching lane: the left lane goes to the left lane, the right lane to the right lane. Never drift into the other lane during the turn.")


LOOK = [("move into the lane on your left", "Over your left shoulder"), ("move into the lane on your right", "Over your right shoulder"),
        ("back straight out of a driveway", "Over your right shoulder, through the rear window"), ("pull away from the curb on the right side of the street", "Over your left shoulder"),
        ("merge onto a freeway from a ramp on the right", "Over your left shoulder")]


def look(R, lv):
    act, a = R.choice(LOOK)
    opts = ["Over your left shoulder", "Over your right shoulder", "Over your right shoulder, through the rear window", "Only in the inside rearview mirror", "Only at the dashboard camera"]
    return item("Besides checking your mirrors, where should you look before you %s?" % act, a, pick3(R, opts, a),
                "Mirrors leave blind spots. Turn your head to look where your car will go; when backing, look through the rear window.")


def signal_ft(R, lv):
    k = R.randrange(3)
    if k == 0:
        return item("In most states, how far before a turn must you signal on city streets?", "At least 100 feet",
                    ["At least 10 feet", "At least 500 feet", "Only when you start turning"], "Most states require a signal at least 100 feet before the turn; check your handbook, as some require more on highways.")
    if k == 1:
        return item("About how long should your signal be on before you change lanes on a highway?", "At least 5 seconds",
                    ["1 second", "Only while you move over", "It is not needed on highways"], "Signal early so other drivers have time to react.")
    return item("Why should you signal before you turn or change lanes even when no one seems to be around?", "Someone you did not see may be there",
                ["It makes the car go faster", "It saves fuel", "It turns on your headlights"], "Signaling is a habit that protects people you have not noticed, such as bicyclists and pedestrians.")


TURN_QA = [
    ("What is a blind spot?", "An area around your car that you cannot see in your mirrors",
     ["A dark area at night", "A spot where the road has no lines", "The area in front of your hood"], "Turn your head and look over your shoulder before changing lanes."),
    ("How do you check your blind spot before changing lanes to the left?", "Look over your left shoulder",
     ["Look in the rearview mirror only", "Look at the right mirror", "Honk and move over"], "Mirrors do not show everything beside you."),
    ("Where should you be when you make a right turn?", "In the right lane, close to the right curb",
     ["In the left lane", "In the center turn lane", "On the shoulder"], "Stay close to the curb so no one can get between you and the curb."),
    ("When can you make a U-turn?", "Only where it is legal and you can see far enough in both directions",
     ["Anywhere if you signal", "On a curve or hill", "On a freeway when traffic is light"], "Never make a U-turn where signs forbid it, on curves, near hilltops, or on freeways."),
    ("Where are U-turns usually not allowed?", "On freeways, curves, hills and where a NO U-TURN sign is posted",
     ["In residential areas with good visibility", "At intersections with a green light", "On wide roads with no traffic"], "Make sure other drivers can see you from at least 200 feet in many states."),
    ("You are on a freeway and miss your exit. What should you do?", "Go on to the next exit",
     ["Back up on the shoulder", "Make a U-turn across the median", "Stop and wait for help"], "Never back up or turn around on a freeway."),
    ("What is the purpose of an acceleration lane on a freeway on-ramp?", "To let you reach the speed of freeway traffic before merging",
     ["To let you stop and wait", "To let you pass slow cars", "To let trucks park"], "Use the lane to match speed, signal, and merge into a gap."),
    ("When should you slow down to leave a freeway?", "In the deceleration lane, after you leave the main lanes",
     ["In the main lanes, well before the exit", "On the ramp only after stopping", "Never; keep freeway speed until the end of the ramp"], "Slowing in the main lanes can cause rear-end crashes."),
    ("What does a three-point turn let you do?", "Turn around on a narrow street",
     ["Park between two cars", "Pass a slow car", "Turn left at a light"], "Use it only where it is legal and there is little traffic."),
    ("When turning left, where should your wheels point while you wait for oncoming traffic?", "Straight ahead",
     ["Turned to the left", "Turned to the right", "It does not matter"], "If you are hit from behind with your wheels turned, you could be pushed into oncoming traffic."),
    ("Before turning right, what should you watch for on your right side?", "Bicyclists and pedestrians",
     ["Parked cars only", "Oncoming traffic", "Traffic lights for the cross street"], "A bicyclist can be next to you in your blind spot."),
    ("What should you do if you are in the wrong lane to make a turn?", "Go on to the next intersection and come back",
     ["Turn from the wrong lane", "Stop and wait for a gap", "Back up to the right lane"], "It is safer to go around than to turn from the wrong lane."),
    ("How many lanes should you change at one time?", "One lane at a time",
     ["Two lanes at once", "As many as you need", "Three lanes at most"], "Change one lane, then check and signal again."),
    ("When is it legal to drive on the shoulder to pass a car turning left?", "In most states, never, unless the shoulder is a marked lane",
     ["Whenever the car is turning left", "If you use your horn", "At night only"], "Passing on the shoulder is illegal in most states."),
    ("A car in the next lane is in your blind spot. What should you do before changing lanes?", "Wait until it passes or drop back",
     ["Change lanes quickly", "Honk and move over", "Speed up beside it"], "Never move over when a vehicle is beside you."),
    ("What should you do after you complete a turn?", "Make sure your turn signal is off",
     ["Turn on your hazard lights", "Honk", "Flash your headlights"], "A signal left on can confuse other drivers."),
    ("Where do you start a left turn from a one-way street?", "From the far left lane",
     ["From the far right lane", "From any lane", "From the center of the road"], "On a one-way street, the left lane is next to the left curb."),
    ("When you turn left onto a two-way street, which lane should you end in?", "The lane just to the right of the center line",
     ["The right lane", "The center turn lane", "The left lane of the oncoming traffic"], "Then change lanes if you need to, after signaling."),
    ("Can you cross a solid white line to change lanes?", "It is discouraged; do it only when necessary and safe",
     ["Yes, at any time", "Yes, but only on hills", "Only to pass on the right"], "Some solid white lines are rules: in many states you may not cross them at all near intersections."),
    ("What is the safest way to merge onto a busy freeway?", "Match the speed of traffic and merge into a gap",
     ["Stop at the end of the ramp and wait", "Merge slowly at 20 mph", "Merge onto the shoulder first"], "Merging at a much lower speed is dangerous for everyone."),
]
TURN_TF = [
    "in most states you must signal at least [100 feet|10 feet|1 mile|5 feet] before turning",
    "an arm stretched straight out means a [left turn|right turn|stop|U-turn]",
    "a forearm pointing up means a [right turn|left turn|stop|lane change]",
    "a forearm pointing down means [slow down or stop|turn left|turn right|pass me]",
    "you check your blind spot by [looking over your shoulder|using only the inside mirror|honking|flashing your lights]",
    "a right turn is made from [the right lane, close to the curb|the left lane|the center turn lane|any lane]",
    "a left turn from a one-way street is made from [the far left lane|the far right lane|the middle lane|the shoulder]",
    "when waiting to turn left, keep your wheels [straight|turned left|turned right|turned toward the curb]",
    "U-turns are never allowed on [freeways|wide city streets|empty roads|residential streets with good visibility]",
    "if you miss a freeway exit, you should [go on to the next exit|back up|make a U-turn|stop on the shoulder]",
    "an acceleration lane lets you [match freeway speed before merging|stop and wait|pass on the right|park]",
    "you should slow down to exit a freeway [in the deceleration lane|in the main lanes|before signaling|at the end of the ramp only]",
    "you should change [one lane|two lanes|three lanes|all lanes] at a time",
    "mirrors [do not show every vehicle beside you|show everything around you|are only for parking|are optional]",
    "you should turn off your signal [after the turn|before the turn|only at night|never]",
    "if you are in the wrong lane to turn, you should [go on and come back|turn anyway|stop and wait|back up]",
    "passing on the shoulder is [illegal in most states|always legal|legal at night|legal to the left]",
    "when you turn left onto a two-way street, you should end in [the lane just right of the center line|the right lane|the oncoming lane|the shoulder]",
    "a three-point turn is used to [turn around on a narrow street|park|pass|merge]",
    "merging onto a freeway at a much lower speed than traffic is [dangerous|safest|required|recommended]",
    "you should signal [before|after|only during|never during] a lane change",
    "a turn signal warns [drivers, bicyclists and pedestrians|only police|only trucks|no one]",
    "before turning right, check for [bicyclists and pedestrians on your right|oncoming cars only|parked cars only|nothing]",
    "making a wide right turn into the far lane is [wrong; turn into the nearest lane|correct|required|safest]",
    "a U-turn should be made only where other drivers can [see you from far enough away|not see you|hear you|pass you]",
    "on a freeway you should never [back up|signal|use your mirrors|keep right]",
    "you should look over your [shoulder|hood|dashboard|passenger] before you change lanes",
    "you should signal about [5 seconds|1 second|0 seconds|30 seconds] before changing lanes on a highway",
    "when turning right on a red light after stopping, you must yield to [pedestrians and cross traffic|no one|only buses|only bikes]",
    "a center left-turn lane may be entered [shortly before your turn|a mile before your turn|to pass|to park]",
]

# ================================================================ speed and following distance
def fts(v):
    return v * 5280 / 3600.0


def per_second(R, lv):
    v = R.choice(range(20, 80, 5))
    if R.random() < 0.5:
        a = int(round(fts(v)))
        w = sorted({v, int(round(a * 0.5)), int(round(a * 2)), a + 25} - {a})
        return item("About how many feet does a car travel in one second at %d mph?" % v, "About %d feet" % a, ["About %d feet" % x for x in w[:3]],
                    "Multiply the speed in mph by about 1.47: %d × 1.47 ≈ %d feet per second." % (v, a))
    t = R.choice([2, 3, 4, 5])
    a = int(round(fts(v) * t))
    w = sorted({int(round(fts(v))), int(round(a * 1.5)), int(round(v * t))} - {a})
    return item("About how far does a car travel in %d seconds at %d mph?" % (t, v), "About %d feet" % a, ["About %d feet" % x for x in w[:3]],
                "%d mph ≈ %d feet per second, so %d seconds ≈ %d feet." % (v, int(round(fts(v))), t, a))


def three_sec(R, lv):
    t = R.choice([1, 2, 3, 4, 5])
    cond = R.choice(["on a dry road in daylight", "in heavy rain", "on a dry road at night", "behind a motorcycle on a dry road"])
    need = 3 if cond in ("on a dry road in daylight", "behind a motorcycle on a dry road") else 4
    ok = t >= need
    a = "Yes, it is enough" if ok else "No, you should drop back"
    why = ("Keep at least 3 seconds behind the vehicle ahead in good conditions, and more in rain, at night, or in poor conditions."
           if need == 3 else "In poor conditions such as rain or darkness, increase your following distance to 4 seconds or more.")
    return item("You are driving %s. The car ahead passes a sign, and you reach the same sign %d second%s later. Is your following distance enough?"
                % (cond, t, "" if t == 1 else "s"), a, [x for x in ["Yes, it is enough", "No, you should drop back", "Only if you brake hard", "It does not matter at this speed"] if x != a], why)


def three_sec_ft(R, lv):
    v = R.choice(range(25, 75, 5))
    a = int(round(fts(v) * 3))
    w = sorted({int(round(fts(v))), int(round(fts(v) * 2)), int(round(a * 2))} - {a})
    return item("You keep a 3-second gap at %d mph. About how many feet is that?" % v, "About %d feet" % a, ["About %d feet" % x for x in w],
                "%d mph ≈ %d feet per second; 3 seconds ≈ %d feet." % (v, int(round(fts(v))), a))


def braking(R, lv):
    v1, d1 = R.choice([(20, 20), (30, 45), (25, 31)])
    k = R.choice([2, 3]) if v1 <= 25 else 2
    v2 = v1 * k
    a = d1 * k * k
    w = [x for x in sorted({d1 * k, d1 * k * k * 2, d1 * k + d1, d1 * (k * k - 1)}) if x != a][:3]
    return item("A car needs about %d feet to brake to a stop from %d mph. About how far does it need from %d mph on the same road?" % (d1, v1, v2),
                "About %d feet" % a, ["About %d feet" % x for x in w[:3]],
                "Braking distance grows with the square of the speed: %d times the speed needs about %d times the distance (%d × %d = %d)." % (k, k * k, d1, k * k, a))


def time_saved(R, lv):
    dist = R.choice([10, 12, 15, 20, 24, 30])
    v1 = R.choice([50, 55, 60])
    v2 = v1 + R.choice([5, 10])
    t1, t2 = dist / v1 * 60, dist / v2 * 60
    a = round(t1 - t2, 1)
    a_s = ("%g" % a)
    w = []
    for x in [round(a * 3, 1), round(a + 5, 1), round(a / 2, 1), round(a + 10, 1), round(a + 15, 1)]:
        if x != a and x not in w:
            w.append(x)
    w = w[:3]
    return item("You drive %d miles. About how many minutes do you save by driving %d mph instead of %d mph?" % (dist, v2, v1),
                "About %s minute%s" % (a_s, "" if a == 1 else "s"), ["About %g minute%s" % (x, "" if x == 1 else "s") for x in w],
                "At %d mph it takes %.1f minutes; at %d mph %.1f minutes. Speeding saves very little time but makes crashes far worse." % (v1, t1, v2, t2))


def reaction(R, lv):
    v = R.choice(range(20, 75, 5))
    a = int(round(fts(v) * 1.5))
    w = sorted({int(round(fts(v))), int(round(fts(v) * 3)), v} - {a})
    return item("It takes most drivers about 1.5 seconds to see a hazard and start braking. About how far does your car travel in that time at %d mph?" % v,
                "About %d feet" % a, ["About %d feet" % x for x in w[:3]], "%d mph ≈ %d feet per second × 1.5 ≈ %d feet before the brakes even start working." % (v, int(round(fts(v))), a))


SPEED_QA = [
    ("What does the basic speed law say?", "Never drive faster than is safe for the conditions",
     ["Always drive at the posted limit", "Drive as fast as the car ahead", "You may go 10 mph over the limit"], "Even under the limit, a speed can be illegal if it is unsafe for traffic, weather or visibility."),
    ("What is the safest speed to drive on a freeway?", "The speed of the traffic flow, within the speed limit",
     ["As slow as possible", "10 mph faster than traffic", "The minimum speed"], "Going much faster or slower than others causes conflicts."),
    ("How far ahead should you look while driving in the city?", "About 10 to 15 seconds ahead (about one block)",
     ["Only at the car right in front of you", "About 1 second ahead", "Only at your speedometer"], "Looking far ahead gives you time to react."),
    ("Why should you increase your following distance at night?", "You cannot see as far, so you need more time to react",
     ["Cars brake better at night", "Speed limits are higher at night", "Other drivers use high beams"], "Increase to 4 seconds or more when visibility is poor."),
    ("Why should you keep extra space behind a motorcycle?", "A motorcycle can stop much more quickly than a car",
     ["Motorcycles are always slow", "Motorcycles have no brake lights", "Motorcycles drive on the shoulder"], "Give motorcycles at least 4 seconds of following distance."),
    ("A driver is tailgating you. What is the best thing to do?", "Increase the space ahead of you or let the driver pass",
     ["Brake hard to scare the driver", "Speed up a lot", "Stop in the road"], "Extra space ahead gives you time to stop gently, protecting both of you."),
    ("What happens to your stopping distance when you double your speed?", "Your braking distance becomes about four times longer",
     ["It stays the same", "It doubles exactly", "It becomes half as long"], "Braking distance depends on the square of your speed."),
    ("What three things make up total stopping distance?", "Perception distance, reaction distance and braking distance",
     ["Speed, weight and color", "Tire size, engine size and gas", "Lane width, curb height and signs"], "Seeing the hazard, reacting and braking all take distance."),
    ("When should you drive slower than the posted speed limit?", "In heavy traffic, bad weather, darkness or in work zones",
     ["Only when a police car is near", "Never; the limit is required", "Only on Sundays"], "The posted limit is for good conditions only."),
    ("What is the speed limit in a typical school zone when children are present?", "Usually 15 to 25 mph, depending on the state",
     ["45 mph", "55 mph", "There is no special limit"], "Check your state handbook for its exact school zone speed."),
    ("In many states, what is the usual speed limit in a residential district if no sign is posted?", "25 mph",
     ["15 mph", "45 mph", "55 mph"], "Many states set 25 mph for residential and business districts; check your handbook."),
    ("Why is driving much slower than traffic dangerous?", "Other drivers must brake or change lanes suddenly to get around you",
     ["It wastes fuel", "It is never dangerous", "It makes your engine overheat"], "Keep up with traffic within the limit, and keep right if you are slower."),
    ("What is a safe following distance in good conditions?", "At least 3 seconds behind the vehicle ahead",
     ["1 second", "One car length", "Close enough to read the license plate"], "Count seconds from when the car ahead passes a fixed point until you reach it."),
    ("How do you measure a 3-second following distance?", "Count seconds from when the car ahead passes a fixed object until you reach it",
     ["Count car lengths", "Watch your speedometer", "Use the trip odometer"], "If you reach the object before you count to three, drop back."),
    ("Why does speeding make crashes worse?", "The force of a crash grows quickly as speed goes up",
     ["Fast cars are stronger", "Airbags work better at high speed", "It does not make crashes worse"], "Crash energy grows with the square of speed."),
    ("When should you keep a space cushion to the side of your car?", "Whenever possible, so you have room to escape",
     ["Only when parked", "Never; stay close to the next car", "Only at night"], "Avoid driving beside other vehicles for long, especially in their blind spots."),
    ("What should you do when a large truck is following you too closely?", "Keep a steady speed and move right to let it pass when it is safe",
     ["Slam on your brakes", "Speed up a lot", "Drive on the shoulder"], "Trucks need more room to stop; let them by."),
    ("How fast should you go on a road you do not know at night?", "Slowly enough to stop within the distance lit by your headlights",
     ["The speed limit at all times", "Faster than usual to get home", "As fast as the car ahead"], "Overdriving your headlights means you cannot stop in time for what you see."),
]
SPEED_TF = [
    "the basic speed law says never drive faster than is safe for [conditions|the car’s engine|other drivers’ speed|the time of day]",
    "in good conditions you should stay at least [3 seconds|1 second|1 car length|10 feet] behind the vehicle ahead",
    "you should [increase|decrease|keep the same|ignore] your following distance in rain or at night",
    "doubling your speed makes your braking distance about [four times|two times|half|the same] as long",
    "at 60 mph a car travels about [88|60|30|200] feet every second",
    "a driver needs about [1.5 seconds|0.1 seconds|10 seconds|5 minutes] to notice a hazard and start braking",
    "total stopping distance includes perception, reaction and [braking|parking|turning|signaling] distance",
    "the safest speed on a freeway is usually [the flow of traffic within the limit|well below the minimum|far above the limit|whatever you like]",
    "you should give a motorcycle [more|less|the same|no] following distance than a car",
    "if you are being tailgated, you should [increase the space ahead of you|brake hard|speed up|stop]",
    "driving 10 mph faster on a short trip saves [only a few minutes|hours|nothing at all|a lot of fuel]",
    "the force of a crash grows [quickly|slowly|not at all|only for trucks] as speed goes up",
    "many states set [25 mph|45 mph|55 mph|65 mph] as the limit in residential districts when no sign is posted",
    "school zone speed limits are usually between [15 and 25 mph|35 and 45 mph|45 and 55 mph|5 and 10 mph]",
    "a speed that is too slow for traffic can be [dangerous|always safe|required|encouraged]",
    "overdriving your headlights means you cannot [stop within the lit distance|see road signs|use high beams|turn on wipers]",
    "in the city you should look about [10 to 15 seconds|1 second|1 minute|half a second] ahead",
    "keeping a space cushion gives you [room to escape a hazard|a faster trip|better fuel use|a quieter ride]",
    "a posted speed limit is the maximum for [good|bad|snowy|foggy] conditions",
    "you should slow down [before|in the middle of|after|instead of braking in] a curve",
    "a heavy truck needs [more|less|the same|no] distance to stop than a car",
    "you should drop back when you reach the fixed object [before counting three seconds|after counting five seconds|at the same time as the car ahead|never]",
    "at the same speed, stopping on a wet road takes [longer|less distance|the same distance|no distance] than on a dry road",
    "driving faster than traffic leads to [more lane changes and conflicts|fewer crashes|less stress|shorter stopping distances]",
]

# ================================================================ passing and parking
HILL = {("uphill", True): ("Turn the wheels away from the curb (to the left)", "If the car rolls back, the back of the front tire rests against the curb."),
        ("downhill", True): ("Turn the wheels toward the curb (to the right)", "If the car rolls forward, the front of the tire rests against the curb."),
        ("uphill", False): ("Turn the wheels toward the edge of the road (to the right)", "With no curb, the car will roll off the road, not into traffic."),
        ("downhill", False): ("Turn the wheels toward the edge of the road (to the right)", "With no curb, the car will roll off the road, not into traffic.")}
HILL_A = ["Turn the wheels away from the curb (to the left)", "Turn the wheels toward the curb (to the right)",
          "Turn the wheels toward the edge of the road (to the right)", "Keep the wheels pointing straight ahead", "Turn the wheels toward the middle of the road"]


def hill_park(R, lv):
    way = R.choice(["uphill", "downhill"])
    curb = R.choice([True, False])
    a, why = HILL[(way, curb)]
    where = "next to a curb" if curb else "on a road with no curb"
    return item("You park %s, facing %s. Which way should you turn your front wheels?" % (where, way), a, pick3(R, HILL_A, a),
                why + " Always set the parking brake too.")


PARK_D = [("a fire hydrant", 15), ("a crosswalk at an intersection", 20), ("a stop sign or traffic signal", 30), ("the nearest rail of a railroad crossing", 50),
          ("a fire station driveway on the same side of the street", 20)]


def park_dist(R, lv):
    what, ft = R.choice(PARK_D)
    w = sorted({5, 10, 15, 20, 30, 50, 100} - {ft})
    R.shuffle(w)
    return item("In many states, how close to %s may you park?" % what, "No closer than %d feet" % ft, ["No closer than %d feet" % x for x in w[:3]],
                "In many states you may not park within %d feet of %s. Distances differ between states, so check your driver handbook." % (ft, what))


PASS_QA = [
    ("On which side should you normally pass another vehicle?", "On the left",
     ["On the right", "On either side", "On the shoulder"], "Pass on the left. Passing on the right is allowed only in special cases."),
    ("When may you pass on the right?", "When the vehicle ahead is turning left or on a road with two or more lanes in your direction",
     ["Whenever the shoulder is wide", "Whenever you are in a hurry", "Never"], "Never use the shoulder to pass."),
    ("How do you know it is safe to return to your lane after passing?", "When you can see both headlights of the passed vehicle in your rearview mirror",
     ["When you are next to its front bumper", "When the other driver honks", "After counting one second"], "Then signal and move back."),
    ("In many states, where are you not allowed to pass?", "Within 100 feet of an intersection, bridge, tunnel or railroad crossing",
     ["On any straight road", "On roads with broken yellow lines", "On roads with a speed limit over 45 mph"], "You need a clear view and space to pass."),
    ("What should you do when another vehicle is passing you?", "Keep right and do not speed up",
     ["Speed up so it cannot pass", "Move to the left", "Brake hard"], "Help the other driver pass safely."),
    ("Why is passing on a hill or curve dangerous?", "You cannot see oncoming traffic",
     ["The road is always wet there", "Your engine is weaker uphill", "It is not dangerous"], "Do not pass where your view is limited."),
    ("May you exceed the speed limit to pass another vehicle?", "No, the speed limit still applies",
     ["Yes, always", "Yes, if the other car is slow", "Yes, for up to one mile"], "If you cannot pass safely within the limit, do not pass."),
    ("How close to the curb should you park when parallel parking in most states?", "Within 12 inches (18 inches in some states)",
     ["Within 3 feet", "Within 5 feet", "Touching the curb"], "Check your state handbook for the exact distance."),
    ("What must you do when you park on any hill?", "Turn your wheels the correct way and set the parking brake",
     ["Leave the car in neutral", "Leave the engine running", "Turn on your hazard lights"], "The parking brake and wheel position keep the car from rolling into traffic."),
    ("Before you open your door to get out after parallel parking on a street, what should you do?", "Check for traffic and bicyclists behind you",
     ["Open it quickly", "Honk to warn others", "Turn on your high beams"], "Many states teach the “Dutch reach”: open the door with your far hand so you turn and look back."),
    ("Where should you never park?", "On a crosswalk, in an intersection or on railroad tracks",
     ["In a marked parking space", "On a residential street", "In a parking garage"], "Also never park on sidewalks, in front of driveways, or where signs or curbs forbid it."),
    ("What does double parking mean?", "Parking on the street side of a vehicle already parked at the curb",
     ["Parking in two spaces", "Parking two cars in one space", "Parking for two hours"], "Double parking is illegal and blocks traffic."),
    ("When you pull out from a parallel parking space, what must you do?", "Signal and yield to traffic",
     ["Pull out quickly before cars come", "Honk and pull out", "Back into traffic"], "Vehicles on the road have the right of way."),
    ("May you park in a bike lane?", "No, unless signs allow it",
     ["Yes, for up to an hour", "Yes, at night", "Yes, if your hazard lights are on"], "Parking in a bike lane forces bicyclists into traffic."),
    ("What should you do before backing out of a parking space?", "Look behind you and around the car, then back slowly",
     ["Use only the rearview mirror", "Back out quickly", "Honk and back out without looking"], "Small children and objects can be hidden behind the car."),
    ("When passing a bicyclist, how much room should you give in many states?", "At least 3 feet",
     ["At least 1 foot", "At least 6 inches", "No extra room"], "Many states require at least 3 feet; give more at higher speeds."),
    ("What should you do if you start to pass and an oncoming vehicle appears?", "Slow down and return to your lane behind the vehicle you were passing",
     ["Speed up a lot", "Drive onto the left shoulder", "Stop in the passing lane"], "If in doubt, do not pass."),
    ("How should you pass a large truck?", "Pass quickly and safely, and do not cut in front of it",
     ["Ride beside it for a while", "Pass on the right", "Pull in close in front of it"], "Wait until you see the whole front of the truck in your mirror before moving back."),
    ("May you park in front of a private driveway?", "No",
     ["Yes, if you stay in the car", "Yes, for 5 minutes", "Yes, at night"], "Blocking a driveway is illegal."),
    ("May you park on a sidewalk?", "No", ["Yes, if the street is full", "Yes, for 10 minutes", "Yes, with hazard lights on"], "Sidewalks are for pedestrians."),
]
PASS_TF = [
    "you should normally pass on the [left|right|shoulder|sidewalk]",
    "you may pass on the right when the vehicle ahead is [turning left|turning right|parking on the left|going uphill]",
    "it is safe to return after passing when you see both [headlights of the passed car in your rearview mirror|of its tail lights|of its side mirrors|of its wheels]",
    "in many states you may not pass within [100 feet|10 feet|1 mile|5 feet] of an intersection or railroad crossing",
    "when someone is passing you, you should [keep right and not speed up|speed up|move left|brake hard]",
    "you [may not|may|must|should always] exceed the speed limit to pass",
    "passing on a curve or hill is dangerous because [you cannot see oncoming traffic|tires lose air|engines are weaker|signs are smaller]",
    "parked uphill next to a curb, turn your wheels [away from the curb|toward the curb|straight|toward traffic]",
    "parked downhill next to a curb, turn your wheels [toward the curb|away from the curb|straight|toward traffic]",
    "on a hill with no curb, turn your wheels [toward the edge of the road|toward traffic|straight ahead|toward the center line]",
    "you should always set [the parking brake|the cruise control|the high beams|the wipers] when you park on a hill",
    "in many states you may not park within [15 feet|5 feet|50 feet|1 foot] of a fire hydrant",
    "in many states you may not park within [20 feet|2 feet|100 feet|50 feet] of a crosswalk at an intersection",
    "in many states you may not park within [30 feet|3 feet|300 feet|10 feet] of a stop sign or traffic signal",
    "in many states you may not park within [50 feet|5 feet|500 feet|10 feet] of a railroad crossing",
    "when parallel parked, your wheels should be within [12 inches|3 feet|5 feet|10 feet] of the curb in most states",
    "double parking is [illegal|legal for 10 minutes|legal at night|allowed for delivery cars]",
    "you must never park [on railroad tracks|in a marked space|in a garage|on a quiet street]",
    "before opening your door on the street side, check for [bicyclists and traffic|parking meters|pedestrians on the far sidewalk|road signs]",
    "when pulling out of a parking space, you must [yield to traffic|go first|honk|use hazard lights]",
    "many states require at least [3 feet|1 foot|6 inches|10 feet] of space when passing a bicyclist",
    "after passing a truck, wait until you see [its whole front in your mirror|its back bumper|its driver|its license plate] before moving back",
    "if an oncoming car appears while you pass, you should [return to your lane behind the car|speed up|use the shoulder|stop]",
    "passing several cars at once is [risky because it takes more time|always safe|required on highways|encouraged]",
    "parking in a bike lane is [not allowed unless signs permit it|always allowed|allowed at night|allowed with hazards on]",
    "you should not pass where [there is a solid yellow line on your side|the line on your side is broken|the road is straight and clear|you can see far ahead]",
]

ROW_TF += [
    "drivers must stop for a pedestrian who is [in the crosswalk on their half of the road|on the far sidewalk|waiting for a bus|walking on the shoulder ahead]",
    "you should not wave a pedestrian across if [other lanes of traffic may not stop|the pedestrian is in a crosswalk|it is daytime|you are stopped]",
    "you may not pass a car that is stopped at a crosswalk [to let a pedestrian cross|to read a sign|at a parking meter|on the shoulder]",
    "in a roundabout you should not [stop unless you must yield|signal when exiting|slow down|watch for pedestrians]",
    "bicyclists in a roundabout may [ride in the lane like a car|ride only on the center island|never enter|ride against traffic]",
    "drivers should yield to [trains at every railroad crossing|no one at crossings|cars behind them at crossings|trains only at night]",
    "a car on the road you are entering from an alley [has the right of way|must yield to you|must stop|must honk]",
    "when a light turns green, wait until [the intersection is clear|the car behind honks|three seconds pass|the yellow light shows]",
    "if two drivers are turning left from opposite directions, they usually [may turn at the same time|must take turns by size|must both wait|must use hand signals]",
    "a driver on a gravel road entering a paved road at a T usually [yields to paved road traffic|has the right of way|goes first|must honk]",
    "in most states, drivers must yield to a bus re-entering traffic when the bus [signals|stops|opens its doors|is empty]",
    "pedestrians using a guide dog should [never be honked at|be honked at to warn them|be passed quickly|be followed closely]",
    "drivers should expect children to [run into the street without looking|always look both ways|stay on the sidewalk|wait for drivers]",
    "a yield sign at a freeway on-ramp means you [merge only into a safe gap|have the right of way|must stop no matter what|may use the shoulder]",
    "you must yield to emergency vehicles using [sirens and flashing lights|only headlights|their horn|no warning]",
    "after an emergency vehicle passes, you should not follow it closer than [about 500 feet in many states|10 feet|1 car length|50 feet]",
    "at a four-way stop, you should go when it is your turn and [the intersection is clear|you count to ten|the car behind honks|the light turns green]",
    "an uncontrolled intersection has [no signs or signals|a stop sign|a traffic light|a yield sign]",
    "you should slow down and be ready to yield at [uncontrolled intersections|every driveway you pass|freeway exits only|parking garages]",
    "turning right on red is not allowed when [a NO TURN ON RED sign is posted|the road is clear|it is daytime|you stopped completely]",
]
ROW_QA += [
    ("A pedestrian is in the crosswalk on the far side of a two-lane road, walking toward your side. What should you do?", "Stop and wait until the pedestrian has crossed your lane",
     ["Drive through because the pedestrian is far away", "Honk so the pedestrian hurries", "Drive around behind the pedestrian"], "The pedestrian will soon reach your lane. Stop and wait."),
    ("A car ahead of you in the next lane is stopped at a crosswalk. What should you assume?", "A pedestrian may be crossing in front of it",
     ["The driver is lost", "The car has broken down", "The light is about to turn green"], "Never pass a vehicle stopped at a crosswalk."),
    ("You want to turn right, and a bicyclist is riding in the bike lane next to you. What should you do?", "Let the bicyclist pass, then turn behind them",
     ["Turn in front of the bicyclist", "Honk and turn", "Speed up and turn"], "Do not cut across the path of a bicyclist."),
    ("Who has the right of way when a train is approaching a crossing?", "The train, always",
     ["The car, if it is already moving", "Whoever is closer", "The car, if the gates are up"], "Trains cannot stop quickly. Always yield to trains."),
    ("A ball rolls into the street ahead of you. What should you expect?", "A child may run after it",
     ["Nothing; keep going", "A dog will bring it back", "The ball will stop by itself"], "Slow down and be ready to stop."),
    ("At an intersection with a yield sign for you and no sign for the cross street, a car on the cross street is coming. What do you do?", "Slow down or stop and let it go first",
     ["Go first because you are going straight", "Speed up to beat it", "Honk and go"], "The yield sign means you must let cross traffic go first."),
    ("You are waiting to turn left. The light turns yellow while you are in the intersection. What should you do?", "Complete your turn when oncoming traffic stops",
     ["Back up out of the intersection", "Stay in the intersection until the next green", "Turn quickly in front of oncoming cars"], "Drivers already in the intersection finish their turn safely when the way is clear."),
    ("You arrive at a four-way stop at the same time as three other cars. What is the best rule to follow?", "Yield to the car on your right and take turns",
     ["Go first if you are fastest", "Wait until all cars leave", "Honk to claim the turn"], "Take turns; when unsure, use eye contact and let the other driver go."),
]
TURN_TF += [
    "on a freeway entrance ramp you should [speed up to match traffic|stop at the end|drive at 20 mph|merge without looking]",
    "you should start signaling a lane change [before you move|while you move|after you move|only if a car is close]",
    "before turning, you should slow down [before entering the turn|in the middle of the turn|after the turn|never]",
    "making a turn from the wrong lane is [dangerous and illegal|allowed if you signal|allowed at night|required in heavy traffic]",
    "your vehicle’s blind spots are mostly [beside and behind you|in front of you|under your seat|on your hood]",
    "you should not drive in another vehicle’s [blind spot|lane|view|direction] for long",
    "when two lanes turn left together, you should [stay in your lane through the turn|swing into the other lane|stop in the middle|change lanes during the turn]",
    "to exit a freeway, you should move into the exit lane [well before the exit|at the last moment|after the exit|from the left lane]",
    "a U-turn in a business district is often allowed [only at intersections or where signs permit|anywhere|in the middle of a block|on curves]",
    "you should check your mirrors [every few seconds|once a trip|only when parking|only at night]",
    "you should not turn the steering wheel [before checking that the way is clear|after signaling|while driving straight|when stopped at a light]",
    "turning across a bike lane, you should [yield to bicyclists in it|speed up|honk|ignore it]",
    "a center turn lane must not be used for [passing or travel|left turns|starting a left turn from a driveway|finishing a left turn]",
    "when you leave a freeway, check your speedometer because [you may be going faster than you feel|the limit goes up|ramps have no limit|it resets]",
    "you should look [left, right and left again|only right|only straight ahead|only in the mirror] before turning at an intersection",
    "after you merge onto a freeway, you should [cancel your signal and match speed|keep your signal on|slow down|move to the left lane at once]",
]
TURN_QA += [
    ("You are driving in the left lane and want to exit on the right side of the freeway. What should you do?", "Change lanes to the right one at a time, well before the exit",
     ["Cut across all lanes at the exit", "Exit from the left lane", "Stop and wait for a gap"], "Plan ahead and move over early."),
    ("How should you drive through a curve?", "Slow down before the curve and keep a steady speed through it",
     ["Brake hard in the curve", "Speed up in the curve", "Drive in the center of the road"], "Braking in a curve can make your car skid."),
    ("When turning, which direction should you look?", "In the direction you want the car to go",
     ["At the curb", "At your hands", "At the car beside you"], "Your car tends to go where you look."),
    ("What is the hand-over-hand method used for?", "Turning the steering wheel during sharp turns",
     ["Shifting gears", "Holding a phone", "Signaling to other drivers"], "It gives smooth control during turns at low speed."),
    ("Where are your hands usually placed on the steering wheel?", "At about 9 and 3 o’clock, or 8 and 4",
     ["At 12 o’clock with one hand", "On the bottom of the wheel", "At 10 and 2 with thumbs inside"], "Lower hand positions are safer with airbags."),
    ("When can you back up on a freeway or its ramps?", "Never", ["When you miss your exit", "When traffic is light", "With hazard lights on"], "Go on to the next exit."),
    ("You are about to turn right, and a large truck in the lane to your left signals right too. What should you do?", "Stay back; the truck may swing wide and turn across your lane",
     ["Squeeze in beside the truck", "Honk and pass on the right", "Turn quickly before the truck"], "Large trucks need extra room and often swing left before a right turn."),
    ("What does it mean to “scan” while driving?", "Keep your eyes moving: ahead, to the sides and in your mirrors",
     ["Stare at the car ahead", "Look only at your speedometer", "Look only to the right"], "Scanning helps you see hazards early."),
]
SPEED_TF += [
    "it takes longer to stop a car when it is [heavily loaded|empty|clean|new]",
    "worn tires make your stopping distance [longer|shorter|the same|zero]",
    "at 30 mph a car travels about [44|30|10|100] feet per second",
    "you should make sure you can stop within [the distance you can see ahead|one car length|ten feet|any distance]",
    "your speed should be lower when [visibility is poor|the road is dry|traffic is light|it is sunny]",
    "a following distance of 1 second is [too short|ideal|required|best for highways]",
    "the 3-second rule is measured using [a fixed object such as a sign|car lengths|your odometer|the car’s horn]",
    "when a car cuts in front of you, you should [ease off the gas to rebuild space|speed up|honk and tailgate|brake hard]",
    "the faster you go, the [less|more|same amount of|better] time you have to react to hazards",
    "on a slippery road you should [slow down and increase following distance|use cruise control|follow closely|brake hard]",
    "driving too fast for conditions is a major cause of [crashes|good fuel use|short trips|safe driving]",
    "you should keep about [one car length|ten car lengths|no space|one inch] behind the car ahead when stopped in traffic",
    "when you are stopped behind a car, you should be able to see [its rear tires touching the road|only its roof|its driver|its front bumper]",
    "cruise control should not be used on [wet or icy roads|dry freeways|straight roads|sunny days]",
    "at 45 mph a car travels about [66|45|25|150] feet per second",
    "in heavy fog you should drive [slowly with low beams on|fast with high beams|with hazard lights only|without lights]",
]
SPEED_QA += [
    ("When you stop behind another car in traffic, how much space should you leave?", "Enough to see its rear tires touching the road",
     ["Almost touching its bumper", "Five car lengths", "No space"], "This lets you go around it if it stalls or if you are about to be hit from behind."),
    ("Why should you not use cruise control on slippery roads?", "The car may keep powering the wheels when you need to slow down, causing a skid",
     ["It uses too much gas", "It turns off your lights", "It is not allowed on any road"], "Control your speed yourself on wet, icy or snowy roads."),
    ("A car cuts into the space in front of you. What should you do?", "Ease off the gas and let the space grow again",
     ["Tailgate to teach a lesson", "Speed up and pass", "Brake as hard as you can"], "Rebuild your following distance calmly."),
    ("What happens to the time you have to react when you drive faster?", "It becomes shorter",
     ["It becomes longer", "It stays the same", "It doubles"], "At higher speed, hazards come up faster."),
    ("When should you use a 4-second (or longer) following distance?", "In rain, at night, behind motorcycles or large trucks, or when being tailgated",
     ["Only in parking lots", "Only on dry, sunny days", "Never; 1 second is enough"], "More distance gives you more time to react."),
    ("Which affects stopping distance?", "Speed, road surface, tires and brakes",
     ["The color of your car", "The radio volume", "The number of doors"], "Wet roads, worn tires and high speed all make stopping take longer."),
]
PASS_TF += [
    "before passing, check that [the oncoming lane is clear far enough ahead|the car ahead is fast|your radio is off|it is daytime]",
    "you should signal [before moving out to pass and before moving back|only when moving out|only when moving back|never]",
    "you should not pass a vehicle that is [stopped for a pedestrian at a crosswalk|driving slowly on a straight road|signaling right|on a freeway]",
    "you should not pass [near the top of a hill|on a straight road with a broken line|on a multi-lane freeway|when the road is clear]",
    "passing a school bus with flashing red lights is [illegal|legal when it is empty|legal on two-lane roads|legal at night]",
    "you may not park [in an intersection|in a parking lot|in your driveway|in a marked space]",
    "a curb painted red usually means [no stopping or parking|loading only|short-term parking|disabled parking]",
    "you should not park [on a bridge or in a tunnel|in a parking garage|at a meter|on a quiet street]",
    "when you park, you should [turn off the engine and take the key|leave the engine running|leave the windows open|leave the car in drive]",
    "when parking parallel, you should be [parallel to and near the curb|at an angle|in the travel lane|on the sidewalk]",
    "angle parking means parking [at a slant to the curb|along the curb|in a garage|on a hill]",
    "to leave an angled space, you should [back out slowly and watch for traffic|back out fast|pull straight across the street|honk and go]",
    "a vehicle parked on a highway shoulder at night should use [hazard lights|high beams|no lights|interior lights only]",
    "the safest place to stop in an emergency on a freeway is [as far off the road as possible|in the left lane|in the middle lane|on a curve]",
]
PASS_QA += [
    ("What should you check before you start to pass?", "That the oncoming lane is clear far enough ahead and no one is passing you",
     ["Only your speedometer", "Only the car ahead’s brake lights", "Nothing; just go"], "You need enough space to pass and return safely."),
    ("When should you signal while passing?", "Before you move out and again before you move back",
     ["Only when you move out", "Only when you move back", "Signals are not needed for passing"], "Signal each lane change."),
    ("Why should you not pass on a two-lane road just before an intersection?", "A car may turn into the road or pull out in front of you",
     ["The lines are always solid there", "Speed limits are lower", "It uses more fuel"], "Many states ban passing within 100 feet of an intersection."),
    ("What should you do after you park your car?", "Turn off the engine, set the parking brake, take the key and lock the doors",
     ["Leave the engine running", "Leave the key inside", "Leave the car in neutral"], "Never leave children or pets alone in a parked car."),
    ("Why should you never leave a child or pet alone in a parked car?", "The inside can get dangerously hot in minutes",
     ["It is only a problem at night", "It drains the battery", "It is legal if the window is down a little"], "Even on mild days, temperatures inside a car rise quickly."),
    ("When can you park in a space marked for people with disabilities?", "Only with a valid disability placard or plate",
     ["For up to 10 minutes", "If the lot is full", "At night"], "Fines are high, and the space may be needed by someone who cannot walk far."),
]

TURN_TF += [
    "before backing up you should look [over your right shoulder through the rear window|only in the side mirror|only at the dashboard|straight ahead]",
    "a rearview camera [does not replace looking around the car|shows everything|is required to back up|makes mirrors useless]",
    "when two lanes turn left together, the left lane should end in [the left lane of the new road|the right lane of the new road|any lane|the shoulder]",
    "when pulling away from the curb, you should check [over your left shoulder|only the right mirror|nothing|the curb]",
    "you should not stop on a freeway [except in an emergency|to let others merge|in a traffic jam|at a toll plaza]",
    "when traffic merges from a ramp, drivers on the freeway should [move over or adjust speed if it is safe|speed up to block|honk|stop]",
    "a zipper merge means drivers [use both lanes to the merge point and then take turns|merge early only|never take turns|use the shoulder]",
    "an exit ramp often has a [lower speed limit|higher speed limit|no speed limit|minimum speed of 70]",
    "on a curve, your car tends to keep going [straight|around the curve by itself|faster|backward]",
    "you should never turn your wheels while waiting to turn left because a rear-end crash could push you [into oncoming traffic|onto the sidewalk|backward|into a parking spot]",
    "when changing lanes, you should keep [the same speed or speed up slightly|slowing a lot|stopping first|your signal off]",
    "the safest way to turn around is to [drive around the block|make a U-turn on a curve|back up into traffic|turn on a hill]",
    "you should not make a U-turn [near the top of a hill|on a wide empty street where it is legal|at a legal intersection|with a clear view]",
    "a driver who swings wide before a right turn may [let others get into the space on the right|be safer|be required to|save time]",
    "a right turn on red is never allowed [when a pedestrian is in the crosswalk you are crossing|after a stop|from the right lane|on a clear day]",
]
TURN_QA += [
    ("What should you do if you realize you are about to miss your turn?", "Go on and turn at the next safe place",
     ["Stop suddenly and turn", "Back up to the corner", "Cut across other lanes"], "Sudden moves cause crashes."),
    ("You are driving on a four-lane road and want to turn left soon. When should you move into the left lane?", "Well before the turn, after checking and signaling",
     ["At the last second", "In the intersection", "After turning"], "Plan your lane early so you can turn smoothly."),
    ("What is a zipper merge?", "When a lane ends, drivers use both lanes up to the merge point and then take turns",
     ["Drivers merge as early as possible and never take turns", "Trucks merge first", "Cars merge onto the shoulder"], "Many states encourage zipper merging in heavy traffic."),
    ("How should you back up a car?", "Slowly, looking over your shoulder through the rear window",
     ["Quickly, using only the mirrors", "With your head facing forward", "With the door open"], "Back up only as far as you need and keep checking around the car."),
]

PASS_SIT = [
    ("the center line on your side is broken and you can see far ahead", True, "A broken line on your side and a clear view let you pass within the speed limit."),
    ("the center line on your side is solid", False, "A solid line on your side means no passing."),
    ("you are about 50 feet from an intersection", False, "Many states ban passing within 100 feet of an intersection."),
    ("you are approaching the top of a hill", False, "You cannot see oncoming traffic over a hill crest."),
    ("you are on a curve and cannot see around it", False, "Never pass where you cannot see far enough ahead."),
    ("you are about 80 feet from a railroad crossing", False, "Many states ban passing within 100 feet of a railroad crossing."),
    ("the car ahead is stopped at a crosswalk", False, "A pedestrian may be crossing in front of it. Never pass a car stopped at a crosswalk."),
    ("a school bus ahead has its red lights flashing", False, "You must stop for a school bus with flashing red lights."),
    ("you would have to go 15 mph over the speed limit to get by", False, "The speed limit still applies when you pass."),
    ("you are on a bridge with a solid center line", False, "Passing on bridges and in tunnels is usually not allowed, and the line is solid."),
    ("you are on a road with two lanes in your direction and the right lane is clear", True, "On a multi-lane road you may pass on the right when it is safe."),
    ("the car ahead is turning left and there is room on the right without using the shoulder", True, "You may pass on the right of a car turning left if you stay on the pavement."),
    ("you would need to drive on the right shoulder", False, "Passing on the shoulder is illegal in most states."),
    ("a NO PASSING ZONE pennant is on the left", False, "The pennant marks the start of a no-passing zone."),
    ("you are in fog and can see only a short way ahead", False, "Never pass when you cannot see oncoming traffic far enough away."),
    ("several cars are in a line and you cannot see past them", False, "Passing a line of cars takes a long time and a long clear view."),
]


def pass_ok(R, lv):
    sit, ok, why = R.choice(PASS_SIT)
    a = "Yes, if it is safe" if ok else "No"
    w = ["Yes, if it is safe", "No", "Yes, if you honk first", "Yes, if you use your hazard lights"]
    return item("You are behind a slow car on a two-lane road, and %s. May you pass?" % sit if "two lanes" not in sit and "turning left" not in sit
                else "You are behind a slow car, and %s. May you pass?" % sit, a, [x for x in w if x != a], why)


PARK_SIT = [
    ("in a crosswalk", False), ("on a sidewalk", False), ("inside an intersection", False), ("on railroad tracks", False), ("in front of a private driveway", False),
    ("next to another car that is parked at the curb (double parking)", False), ("on a bridge", False), ("in a tunnel", False), ("in a bike lane with no sign allowing it", False),
    ("10 feet from a fire hydrant", False), ("at a red curb", False), ("in a space for people with disabilities without a placard", False),
    ("in a marked space on a residential street with no signs forbidding it", True), ("at a meter that you have paid", True),
    ("along a curb 40 feet past a stop sign, with no other restrictions", True), ("on the shoulder of a freeway because you are tired", False),
    ("in a fire lane", False), ("in a bus stop", False), ("next to road work where it would block traffic", False),
]


def park_ok(R, lv):
    sit, ok = R.choice(PARK_SIT)
    a = "Yes" if ok else "No"
    w = ["Yes", "No", "Only for 5 minutes with hazard lights on", "Only at night"]
    return item("May you park %s?" % sit, a, [x for x in w if x != a],
                "Parking is allowed there." if ok else "You may not park there. Parking there blocks traffic, people or emergency vehicles, or is banned by law.")


NEED = [("on a dry road in daylight", "At least 3 seconds"), ("in heavy rain", "4 seconds or more"), ("at night on an unlit road", "4 seconds or more"),
        ("behind a motorcycle", "4 seconds or more"), ("behind a large truck that blocks your view", "4 seconds or more"),
        ("on a snowy road", "Much more than 4 seconds (8 to 10 seconds)"), ("on an icy road", "Much more than 4 seconds (8 to 10 seconds)"),
        ("while someone is tailgating you", "4 seconds or more")]


def need_gap(R, lv):
    cond, a = R.choice(NEED)
    opts = ["At least 3 seconds", "4 seconds or more", "Much more than 4 seconds (8 to 10 seconds)", "1 second", "Half a second"]
    return item("What following distance should you keep %s?" % cond, a, pick3(R, opts, a),
                "Use at least 3 seconds in good conditions. Add time in rain, darkness, behind motorcycles and trucks, or when tailgated, and much more on snow or ice.")

PASS_TF += [
    "you may cross a double yellow line to [turn left into a driveway|pass a slow truck|pass a bicyclist going fast|get ahead in traffic]",
    "passing a vehicle that is about to turn left is done on the [right, without using the shoulder|left|shoulder|sidewalk]",
    "you need [a long clear stretch|a short gap|no gap|only a broken white line] of road to pass on a two-lane road",
    "at 55 mph, passing a car can take [10 seconds or more|1 second|half a second|a few minutes]",
    "you should not pass a [line of several cars at once on a two-lane road|single slow car with a clear view|stopped car in a parking space|parked truck]",
    "if a driver behind you wants to pass, you should [stay in your lane and let them|block the lane|speed up|brake]",
    "on a two-lane road, a slow vehicle with five or more cars behind it must in many states [pull over where it is safe to let them pass|speed up|stop in the lane|turn on high beams]",
    "a passing lane on a two-lane highway is usually on the [left|right|shoulder|center line]",
    "you should be extra careful passing [bicyclists, motorcycles and horse-drawn vehicles|empty parking lots|road signs|parked cars on a side street]",
    "you should not cut back in [too soon after passing|after seeing both headlights|when the way is clear|after signaling]",
    "parking lights alone should [not be used while driving|be used instead of headlights|be used in fog|be used at night on highways]",
    "on a one-way street you may park on [either side unless signs forbid it|only the right side|only the left side|the center]",
    "when parked parallel on a street, your vehicle should face [the same way as traffic|against traffic|any way|across the street]",
    "parking in front of a fire station driveway is [not allowed|allowed for 5 minutes|allowed at night|allowed if you stay in the car]",
    "you should leave room when parking so other cars can [pull in and out|block you|park on top|pass on the sidewalk]",
    "a parking brake should be set [every time you park|only on hills|only in winter|never]",
    "leaving a car running and unattended is [illegal in many states|always legal|required in winter|safe]",
    "before opening the driver’s door you should look [back for bicyclists and cars|only ahead|at the curb|at your phone]",
    "the Dutch reach means opening your door with [your far hand|your near hand|your foot|the key fob]",
    "you may park in a loading zone [only while loading if signs allow|all day|overnight|whenever you like]",
    "parking within an intersection is [illegal|legal at night|legal for taxis|legal if no cars come]",
    "a vehicle that breaks down on a highway should be moved [as far off the road as possible|into the left lane|into the median strip of traffic|nowhere]",
    "when you are parked on the roadside at night, you should use [parking or hazard lights|high beams|no lights|fog lights only]",
    "before leaving a parking space, you should [signal and check traffic and your blind spot|pull out quickly|honk|wait for a police officer]",
]
SPEED_TF += [
    "speed limits on Interstates in many states are between [55 and 75 mph|25 and 35 mph|85 and 95 mph|15 and 25 mph]",
    "a car traveling 70 mph covers about [100|70|30|300] feet per second",
    "the space you need to stop at 60 mph on a dry road is roughly [the length of a football field or more|one car length|10 feet|the width of a lane]",
    "you should be able to stop [within the distance your headlights light up|within one foot|within any distance|only with ABS]",
    "most crashes involving speeding happen [on ordinary roads, not only freeways|only on freeways|only at night|only in rain]",
    "if traffic is moving faster than you in the left lane, you should [move right|speed up past the limit|stay left|brake]",
    "a driver should slow down when [entering a school zone|leaving a school zone|on an empty road|driving downhill only]",
    "a speed limit sign for trucks may be [lower than for cars|higher than for cars|the same always|not allowed]",
    "speeding in a work zone often brings [higher fines|no fines|a warning only|a reward]",
    "going downhill your car naturally [speeds up|slows down|stays at the same speed|stops]",
    "when going down a long hill, you should [use a lower gear|ride the brakes all the way|shift to neutral|turn off the engine]",
    "in a parking lot you should drive [slowly and watch for people|at the posted highway speed|fast to find a space|with high beams]",
    "a moving car's stopping distance at 20 mph is [much shorter than at 40 mph|the same as at 40 mph|longer than at 40 mph|zero]",
    "drivers who are tired should [stop and rest|drive faster to get home|open a window and keep going|use cruise control]",
    "the right lane of a freeway is usually used by [slower traffic and vehicles entering or exiting|passing traffic only|trucks only|emergency vehicles only]",
]


UNITS = [
    U("right-of-way-and-intersections", 1, "Right of Way: Intersections, Pedestrians and Emergency Vehicles", "Right of Way",
      "DMV permit test practice on right of way at four-way stops, uncontrolled intersections, left turns, roundabouts, pedestrians and emergency vehicles, with 1000 questions.",
      "Know who yields, but never insist", "Four-way stops, uncontrolled and T-intersections, left turns, driveways, roundabouts, pedestrians, school buses and emergency vehicles.",
      "Right-of-way rules at intersections and for pedestrians, school buses and emergency vehicles",
      ["The law says <b>who must yield</b>; it never gives anyone the right to cause a crash. If someone does not yield to you, let them go.",
       "At a <b>four-way stop</b> the first to stop goes first; if two stop together, the driver on the <b>left yields to the driver on the right</b>.",
       "A driver <b>turning left yields</b> to oncoming traffic. Drivers leaving a driveway, entering a freeway or a roundabout, or on a road that ends at a T yield to traffic already on the road."],
      [("You and a car straight across from you stop at a four-way stop at the same time. You turn left; the other car goes straight. Who goes first?",
        ["You stopped at the same time", "A driver turning left yields to oncoming traffic"], "The other driver")],
      ["Taking the right of way when the other driver is not yielding.", "Stopping inside an intersection for an emergency vehicle instead of clearing it first.",
       "Forgetting to yield to pedestrians when turning on a green light."],
      [("What should I do when an emergency vehicle comes up behind me?", "Pull to the right edge of the road and stop until it passes. If you are in an intersection, drive through it first."),
       ("Do pedestrians always have the right of way?", "Drivers must yield to pedestrians in marked and unmarked crosswalks, and must always try to avoid hitting a pedestrian, even one who is crossing illegally.")],
      dict(qa=ROW_QA, tf=ROW_TF, topic="right of way"),
      [(30, four_way), (16, uncontrolled), (10, left_turn), (8, emergency)]),
    U("turns-and-lane-changes", 2, "Turns, Lane Changes, U-Turns and Freeways", "Turns and Lane Changes",
      "DMV permit test practice on signaling, hand signals, turn lanes, lane changes, blind spots, U-turns and freeway entrances and exits, with 1000 questions.",
      "Mirror, signal, shoulder check, go", "Turn signals and hand signals, the correct lanes for turns, lane changes, blind spots, U-turns and merging onto and leaving freeways.",
      "Turning, signaling, lane changes, U-turns and freeway driving",
      ["Signal <b>at least 100 feet</b> before a turn in most states, and about 5 seconds before a lane change on a highway.",
       "Turn <b>right</b> from the right lane into the right lane. Turn <b>left</b> from the lane nearest the center line into the lane just right of the center line (on one-way streets, the far left lanes).",
       "Before any lane change: <b>mirrors, signal, look over your shoulder</b> for the blind spot, then move smoothly one lane at a time."],
      [("You turn left from a one-way street onto a two-way street. Which lane do you end in?", ["The new street is two-way", "Use the lane just right of the center line"], "The lane just right of the center line")],
      ["Making wide turns into the far lane.", "Changing lanes after checking only the mirrors.", "Backing up on a freeway after missing an exit."],
      [("What are the hand signals for turning?", "Left arm straight out for a left turn, forearm up for a right turn, and forearm down to slow down or stop."),
       ("Can I make a U-turn at a green light?", "Only where it is legal. Many intersections allow U-turns unless a sign forbids them, but rules differ by state and city.")],
      dict(qa=TURN_QA, tf=TURN_TF, topic="turns and lane changes"),
      [(10, hand_sig), (14, turn_lanes), (10, lane_steps), (5, signal_ft), (5, dual), (6, look)]),
    U("speed-and-following-distance", 3, "Speed Limits, Following Distance and Stopping", "Speed and Following Distance",
      "DMV permit test practice on the basic speed law, speed limits, the 3-second rule, stopping distance and space cushions, with 1000 questions and worked numbers.",
      "Stay 3 seconds back, more in bad weather", "The basic speed law, typical limits, the 3-second rule, feet per second, reaction and braking distance, and keeping a space cushion.",
      "Safe speed, speed limits, following distance and stopping distance",
      ["The <b>basic speed law</b>: never drive faster than is safe for conditions, even below the posted limit.",
       "Keep at least a <b>3-second gap</b> in good conditions and more in rain, at night, behind motorcycles, or when you are tailgated.",
       "A car travels about <b>1.47 feet per second for each mph</b> (88 feet per second at 60 mph). <b>Doubling speed makes braking distance about four times longer.</b>"],
      [("About how many feet does a car travel in one second at 50 mph?", ["50 × 1.47 ≈ 73"], "About 73 feet")],
      ["Treating the speed limit as a target in bad weather.", "Counting car lengths instead of seconds.", "Thinking twice the speed means twice the braking distance."],
      [("What is the 3-second rule?", "Pick a fixed object such as a sign. When the car ahead passes it, count “one thousand one, one thousand two, one thousand three.” If you reach the object first, you are too close."),
       ("Why does speeding save so little time?", "On a 20-mile trip, going 65 mph instead of 55 mph saves under 4 minutes, but stopping distance and crash force grow a lot.")],
      dict(qa=SPEED_QA, tf=SPEED_TF, topic="speed and following distance"),
      [(16, per_second), (12, three_sec), (8, three_sec_ft), (10, braking), (8, time_saved), (10, reaction), (6, need_gap)]),
    U("passing-and-parking", 4, "Passing Other Vehicles and Parking Rules", "Passing and Parking",
      "DMV permit test practice on safe passing, no-passing places, being passed, parallel and hill parking, and where parking is not allowed, with 1000 questions.",
      "Pass on the left; park with the brake set", "When and where to pass, returning to your lane, being passed, hill parking, parking distances and places you may never park.",
      "Passing other vehicles and parking rules",
      ["Pass on the <b>left</b>, within the speed limit, and only where you can see far enough. Return when you can see <b>both headlights</b> of the passed car in your rearview mirror.",
       "When parking on a hill, turn the wheels so the car would roll <b>away from traffic</b>: downhill or no curb, toward the edge; uphill with a curb, away from the curb. Always set the parking brake.",
       "In many states you may not park within <b>15 feet of a hydrant, 20 feet of a crosswalk, 30 feet of a stop sign or signal, or 50 feet of a railroad crossing</b>."],
      [("You park uphill next to a curb. Which way do you turn the wheels?", ["Uphill with a curb", "The tire should rest against the curb if the car rolls back"], "Away from the curb (to the left)")],
      ["Speeding up when someone is passing you.", "Turning the wheels toward the curb when parking uphill.", "Opening the door without checking for bicyclists."],
      [("Are parking distances the same in every state?", "No. Many states use 15 feet from a hydrant and 20 feet from a crosswalk, but some differ. Check your state driver handbook."),
       ("When can I pass on the right?", "When the vehicle ahead is turning left, or on a road with two or more lanes in your direction. Never use the shoulder.")],
      dict(qa=PASS_QA, tf=PASS_TF, topic="passing and parking"),
      [(10, hill_park), (8, park_dist), (14, pass_ok), (14, park_ok)]),
]
