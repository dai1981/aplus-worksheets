# -*- coding: utf-8 -*-
"""DMV permit test practice, part 3: safe driving (us_dmv.py safe-driving)."""
import us_dmv as D
from sci_common import item
from us_dmv_d1 import U
from us_dmv_d2 import pick3, fts

# ================================================================ sharing the road
BUS = [("a two-lane road", "behind the bus", True), ("a two-lane road", "coming toward the bus", True),
       ("a four-lane road with no median", "behind the bus", True), ("a four-lane road with no median", "coming toward the bus", True),
       ("a divided highway with a raised median", "behind the bus", True), ("a divided highway with a raised median", "coming toward the bus on the other side of the median", False),
       ("a road with a center turn lane", "behind the bus", True)]


def school_bus(R, lv):
    road, where, stop = R.choice(BUS)
    if R.random() < 0.25:
        st = R.choice(["flashing yellow lights", "flashing red lights and its stop arm out"])
        if st.startswith("flashing yellow"):
            a = "Slow down and get ready to stop"
            return item("A school bus ahead on %s turns on its %s. What should you do?" % (road, st), a,
                        pick3(R, [a, "Stop and stay stopped until the red lights stop flashing", "Speed up and pass before it stops", "Honk to warn the children"], a),
                        "Flashing yellow lights mean the bus is about to stop. Flashing red lights and the stop arm mean you must stop.")
    a = "Stop and stay stopped until the red lights stop flashing" if stop else "You do not have to stop, but slow down and watch for children"
    w = ["Stop and stay stopped until the red lights stop flashing", "You do not have to stop, but slow down and watch for children",
         "Pass slowly if no children are in sight", "Stop, then go when the children are on the sidewalk"]
    return item("You are on %s, %s, when it stops with its red lights flashing and stop arm out. What must you do?" % (road, where), a,
                [x for x in w if x != a][:3],
                "On most roads, drivers going both ways must stop for a school bus with flashing red lights. In most states, drivers on the other side of a divided highway with a median need not stop. Check your state handbook.")


TRUCK = [("very close behind it", False, "Trucks have a large blind spot right behind them, and the driver cannot use a rearview mirror."),
         ("right beside the cab on the right side", False, "The right side of a truck has a long blind spot."),
         ("just in front of the bumper after cutting in", False, "The driver sits high and cannot see a car close in front."),
         ("beside the trailer on the left, halfway back", False, "There is a blind spot along the left side too, behind the cab."),
         ("far enough behind that you can see both of its side mirrors", True, "If you can see the truck’s mirrors, the driver can usually see you."),
         ("in the next lane far ahead, where you can see the whole truck in your mirror", True, "Leave plenty of room in front of trucks.")]


def truck_zone(R, lv):
    pos, ok, why = R.choice(TRUCK)
    a = "Probably yes" if ok else "Probably not; you are in a no-zone (blind spot)"
    w = ["Probably yes", "Probably not; you are in a no-zone (blind spot)", "Always, because trucks have big mirrors", "Only if your headlights are on"]
    return item("You are driving %s a large truck. Can the truck driver see you?" % pos, a, [x for x in w if x != a], why + " If you can’t see the truck driver in the mirror, the driver can’t see you.")


SHARE_QA = [
    ("How much space should you give when passing a bicyclist in many states?", "At least 3 feet", ["At least 1 foot", "6 inches", "No extra space"], "Many states require at least 3 feet; give more when you can."),
    ("Why should you not drive beside a motorcycle in the same lane?", "Motorcycles are entitled to the full width of a lane",
     ["Motorcycles are not allowed in lanes", "It saves the motorcyclist fuel", "It is required on freeways"], "Never share a lane with a motorcycle."),
    ("Why are motorcycles hard to see?", "They are small and can hide in blind spots or behind other vehicles",
     ["They are always painted dark", "They never use headlights", "They only ride at night"], "Look twice for motorcycles, especially before turning left or changing lanes."),
    ("What should you do when a truck is making a wide right turn?", "Stay back and do not pull up beside it on the right",
     ["Pass it on the right", "Honk and squeeze by", "Follow very close"], "Trucks swing left before turning right; a car on the right can be crushed."),
    ("What are the no-zones?", "The blind spots around large trucks and buses",
     ["Lanes where trucks may not drive", "Areas with no speed limit", "Parking spots for trucks"], "Avoid lingering in a truck’s no-zones."),
    ("If you cannot see a truck driver in the truck’s side mirror, what is true?", "The truck driver cannot see you",
     ["The truck driver can see you clearly", "The truck is about to stop", "You are at a safe distance"], "Move out of the blind spot."),
    ("Who must you watch for when you open your car door on the street side?", "Bicyclists and cars coming from behind",
     ["Only pedestrians on the sidewalk", "Only buses", "No one"], "Opening a door into a bicyclist’s path can cause a serious crash."),
    ("What should you do when you see a horse-drawn vehicle on the road?", "Slow down, pass with plenty of room and do not honk",
     ["Honk to warn the driver", "Pass very close and fast", "Flash your high beams"], "Loud noises can frighten horses."),
    ("How should you treat a vehicle displaying a slow-moving vehicle emblem?", "Slow down early; it goes 25 mph or less",
     ["Pass it at once, even on a curve", "Tailgate to push it", "Honk until it pulls over"], "Farm equipment and horse-drawn buggies may move very slowly."),
    ("What should you do when you see a pedestrian waiting at a crosswalk with no signal?", "Stop and let the pedestrian cross",
     ["Speed up so you pass first", "Honk to say you are coming", "Wave them back"], "Drivers yield to pedestrians at crosswalks."),
    ("When must you stop for a train?", "When lights flash, gates are down, a flagger signals, or a train is close",
     ["Only when the gates are down", "Never if you can make it across", "Only at night"], "Trains cannot stop quickly. Never race a train."),
    ("How far from the nearest rail must you stop at a crossing when a train is coming?", "Between 15 and 50 feet",
     ["Right on the tracks", "Within 5 feet", "At least 500 feet"], "Stopping at least 15 feet away keeps you clear of the train."),
    ("Your car stalls on railroad tracks and a train is coming. What should you do?", "Get everyone out and move away from the tracks toward the train, at an angle",
     ["Stay in the car and try to restart it", "Run along the tracks away from the train", "Push the car off the tracks"], "Debris flies forward in the train’s direction, so go toward the train and away from the tracks. Then call the number on the blue sign."),
    ("What is the blue sign at many railroad crossings for?", "It gives a phone number and crossing number to report a problem",
     ["It shows the train schedule", "It marks a rest area", "It is a speed limit for trains"], "Call it if your car is stuck or the signals are not working."),
    ("Why do some vehicles such as buses and trucks carrying hazardous materials stop at all railroad crossings?", "The law requires them to stop and check for trains",
     ["Their brakes need cooling", "They are lost", "To let cars pass"], "Expect them to stop and be ready to slow down."),
    ("How should you drive near a person on a bicycle in your lane at night?", "Slow down and give extra room; look for their light and reflectors",
     ["Use your high beams to blind them", "Pass as close as possible", "Honk repeatedly"], "Bicyclists are hard to see at night."),
    ("What should you do when a motorcyclist is following you?", "Keep a steady speed and do not brake suddenly without reason",
     ["Slow down suddenly to make them pass", "Move to block them", "Speed up a lot"], "Help everyone keep a safe gap."),
    ("When can a bicyclist leave the bike lane?", "To pass, avoid hazards, turn left, or when the lane is not safe",
     ["Never", "Only on weekends", "Only when a car honks"], "Expect bicyclists to move into the traffic lane in those situations."),
    ("You see an animal in the road ahead. What should you usually do?", "Slow down and brake firmly but stay in your lane",
     ["Swerve hard into the oncoming lane", "Speed up and hit it", "Close your eyes"], "Swerving can cause a worse crash than hitting a small animal."),
    ("Who should you watch for in a neighborhood with parked cars?", "Children who may run out between the cars",
     ["Only other cars", "Only trucks", "Only bicyclists on sidewalks"], "Drive slowly and be ready to stop."),
    ("What does a pedestrian need you to do at night?", "Slow down and watch carefully, because pedestrians are hard to see",
     ["Use high beams in town", "Honk at every corner", "Speed up through crosswalks"], "Dark clothing makes pedestrians nearly invisible."),
    ("What should you do when following a bus that stops often?", "Keep extra distance and be ready to stop",
     ["Pass it on the right", "Tailgate it", "Honk at every stop"], "Buses stop frequently and people may walk around them."),
    ("A truck is backing into a loading dock and blocking the road. What should you do?", "Wait; never pass behind a backing truck",
     ["Drive behind it quickly", "Honk to make it stop", "Go around on the sidewalk"], "The driver may not see you behind the truck."),
    ("When can you drive in a lane next to a motorcyclist?", "In the next lane, but never in the same lane",
     ["In the same lane if you are careful", "Only if the motorcyclist waves", "Never on any road"], "Each motorcycle needs a full lane."),
]
SHARE_TF = [
    "many states require at least [3 feet|1 foot|6 inches|10 inches] when passing a bicyclist",
    "a motorcycle is entitled to [the full width of a lane|half of a lane|the shoulder only|no lane]",
    "you should keep [at least 4 seconds|1 second|half a second|1 car length] of following distance behind a motorcycle",
    "drivers often fail to see motorcycles when [turning left|parked|stopped at home|washing the car]",
    "large trucks need [more|less|the same|no] space to stop than cars",
    "if you cannot see a truck driver in the mirror, the driver [cannot see you|can see you|is asleep|is braking]",
    "trucks often swing [left|right|backward|nowhere] before making a right turn",
    "the area right behind a truck is a [blind spot|safe place to follow closely|passing lane|resting area]",
    "after passing a truck, do not move back until you can see [the whole front of the truck in your mirror|its back wheels|the driver’s face|its license plate]",
    "you must stop for a school bus with [flashing red lights|flashing yellow lights only|its headlights on|its doors closed]",
    "flashing yellow lights on a school bus mean it is [about to stop|leaving|broken|empty]",
    "on a divided highway with a median, drivers on the opposite side usually [do not have to stop for a school bus|must always stop|must speed up|must honk]",
    "you may go again after a school bus stops when [the red lights stop flashing and the arm folds|the children are on the bus|it is quiet|you count to five]",
    "at a railroad crossing you must stop between [15 and 50 feet|1 and 5 feet|100 and 200 feet|0 and 10 feet] from the nearest rail",
    "a train [cannot stop quickly|can stop in a few feet|always stops for cars|always honks for each car]",
    "never stop your car [on railroad tracks|before a stop line|on a side street|in a parking space]",
    "if your car stalls on the tracks with a train coming, you should [get out and move away toward the train|stay inside|try to push it off|run along the rails]",
    "the blue sign at a railroad crossing gives [a number to call about problems|the train schedule|the speed limit|the distance to a station]",
    "a slow-moving vehicle emblem means the vehicle moves at [25 mph or less|55 mph or more|exactly 40 mph|any speed]",
    "near horses you should [slow down and not honk|honk to warn the rider|speed past|flash your lights]",
    "pedestrians wearing dark clothing at night are [hard to see|easy to see|always in crosswalks|required to carry lights]",
    "children playing near the road [may run into the street suddenly|always look first|never cross|stay on the curb]",
    "bicyclists may leave the bike lane to [avoid hazards or turn left|race cars|ride on the sidewalk only|block traffic]",
    "opening your door into a bicyclist’s path is called [dooring|lane splitting|tailgating|drafting]",
    "you should look for motorcycles [twice before turning or changing lanes|only on weekends|only in summer|never]",
    "a bus or truck carrying hazardous materials must [stop at railroad crossings|never stop at crossings|use the left lane|drive at night only]",
    "when a truck is backing up, you should [wait and not pass behind it|pass behind it quickly|honk|follow it]",
    "wind from a passing truck can [push your car sideways|pull your car forward only|lift your car|have no effect]",
    "motorcyclists may move within their lane to [avoid road hazards and be seen|annoy drivers|park|turn on lights]",
    "you should never [share a lane with a motorcycle|pass a motorcycle in another lane|follow a motorcycle at 4 seconds|look for motorcycles]",
    "in a work zone or crowded area, watch for [workers and pedestrians|only other cars|only trucks|nothing special]",
    "a deer crossing the road may be [followed by more deer|alone always|easy to see at night|harmless to cars]",
    "drivers should expect pedestrians [in parking lots and near schools|only in crosswalks|only in cities|only during the day]",
    "a person using a wheelchair in a crosswalk [has the right of way|must wait for cars|should use the road|must hurry]",
    "a bicycle is legally [a vehicle with the same rights and duties as other road users|a toy|a pedestrian|not allowed on roads]",
    "trucks going downhill may [speed up|slow down a lot|stop suddenly always|turn around]",
    "a bus with flashing hazard lights and a stopped sign [may be letting passengers off|is out of service|is broken|is racing]",
    "if a truck driver signals that you may pass, you should still [check for yourself that it is safe|pass without looking|thank them by honking|stop]",
]

# ================================================================ alcohol, drugs and distraction
DRINK = [("a 12-ounce can of regular beer", "beer"), ("a 5-ounce glass of wine", "wine"), ("a 1.5-ounce shot of 80-proof liquor", "liquor")]


NONSTD = ["A 24-ounce can of regular beer", "A 15-ounce glass of wine", "A 6-ounce glass of 80-proof liquor (four shots)", "A 2-ounce glass of regular beer",
          "A 40-ounce bottle of malt liquor", "A 1-ounce sip of wine"]


def clock(h):
    if h < 12:
        return "%d p.m." % h
    if h == 12:
        return "midnight"
    return "%d a.m." % (h - 12)


def drinks(R, lv):
    k = R.randrange(4)
    if k == 0:
        a, b = R.sample(DRINK, 2)
        w = R.sample(NONSTD, 3)
        return item("Which has about the same amount of alcohol as %s?" % a[0], D.cap(b[0]), w,
                    "A standard drink is 12 oz of regular beer, 5 oz of wine or 1.5 oz of 80-proof liquor. Each has about the same amount of alcohol.")
    if k == 1:
        n = R.randint(2, 6)
        a = "About %d hours" % n
        w = ["About %d minutes" % (n * 10), "About %d hours" % (n * 3), "It goes away at once with coffee"]
        return item("A person drinks %d standard drinks. About how long does it take the body to remove the alcohol?" % n, a, w,
                    "The liver removes about one standard drink per hour. Coffee, cold showers and fresh air do not speed this up.")
    if k == 2:
        n = R.randint(2, 5)
        last = R.choice([8, 9, 10, 11])
        a = "At about %s or later" % clock(last + n)
        w = ["Right away", "After one cup of coffee", "About 30 minutes later"]
        return item("Someone finishes %d standard drinks at %d p.m. When will most of the alcohol be gone from the body?" % (n, last), a, w,
                    "About one standard drink per hour leaves the body: %d drinks ≈ %d hours. Only time sobers you up." % (n, n))
    q = R.choice(["Which is the only thing that sobers a person up?", "What lowers blood alcohol concentration?"])
    return item(q, "Time", ["Black coffee", "A cold shower", "Exercise"], "The liver needs time; nothing else lowers BAC.")


BAC = [("an adult driver aged 21 or older", "0.08%"), ("a commercial driver operating a commercial vehicle", "0.04%"),
       ("a driver under 21", "Any measurable amount; most states use 0.02% or less (zero tolerance)")]


def bac(R, lv):
    who, a = R.choice(BAC)
    opts = ["0.08%", "0.04%", "Any measurable amount; most states use 0.02% or less (zero tolerance)", "0.15%", "0.10%"]
    return item("In most states, at what blood alcohol concentration (BAC) is %s considered legally impaired?" % who, a, pick3(R, opts, a),
                "In most states the limit is 0.08% for adults (Utah uses 0.05%), 0.04% for commercial drivers, and zero tolerance (0.00%–0.02%) for drivers under 21. Impairment begins well below 0.08%.")


def text_dist(R, lv):
    v = R.choice(range(25, 75, 5))
    t = R.choice([2, 3, 5])
    a = int(round(fts(v) * t))
    w = [x for x in sorted({int(round(fts(v))), int(round(a / 2)), int(round(a * 3)), v * t}) if x != a][:3]
    return item("You look down at a text for %d seconds while driving %d mph. About how far does your car travel without you watching the road?" % (t, v),
                "About %d feet" % a, ["About %d feet" % x for x in w],
                "%d mph ≈ %d feet per second, so %d seconds ≈ %d feet. At 55 mph, 5 seconds is about the length of a football field." % (v, int(round(fts(v))), t, a))


ALC_QA = [
    ("What does alcohol affect first?", "Judgment and self-control", ["Hearing", "Muscle strength", "Hair growth"],
     "Alcohol affects judgment first, so drinkers often feel they can drive when they cannot."),
    ("What is implied consent?", "By driving, you agree to be tested for alcohol or drugs if lawfully asked",
     ["You must agree to a search of your phone", "Your passengers agree to be tested", "You may refuse any test without penalty"],
     "Refusing a test usually leads to an automatic license suspension."),
    ("What usually happens if you refuse a chemical test for alcohol?", "Your license is suspended",
     ["Nothing happens", "You get a warning", "You get a new test date"], "Under implied consent laws, refusal brings its own penalty."),
    ("Which drugs can make driving unsafe?", "Some prescription and over-the-counter medicines as well as illegal drugs",
     ["Only illegal drugs", "Only alcohol", "None if a doctor prescribed them"], "Read labels for warnings about drowsiness and driving."),
    ("Is it legal to drive after using marijuana in a state where it is legal?", "No, driving while impaired by marijuana is illegal everywhere",
     ["Yes, if it was bought legally", "Yes, after one hour", "Yes, if you are over 21"], "Marijuana slows reaction time and affects judgment."),
    ("What is an open container law?", "It is illegal to have an open alcohol container in the passenger area of a vehicle",
     ["Containers must be kept open to show they are empty", "Only drivers may hold open containers", "It applies only to glass bottles"], "Keep alcohol sealed and in the trunk."),
    ("What does a standard drink contain?", "About the same amount of alcohol, whether beer, wine or liquor",
     ["Less alcohol in beer than in liquor", "More alcohol in wine than in beer", "No alcohol in light beer"], "12 oz beer = 5 oz wine = 1.5 oz liquor."),
    ("What is the safest choice if you have been drinking?", "Do not drive; use a designated driver, a taxi or a ride-share",
     ["Drive slowly with the windows down", "Drink coffee and drive", "Drive only on back roads"], "Plan your ride before you drink."),
    ("Why is mixing alcohol with medicine dangerous?", "The effects can combine and become much stronger",
     ["Medicine cancels out alcohol", "It makes you more alert", "It has no effect"], "Many medicines increase the effect of alcohol."),
    ("What is the leading type of distraction for drivers?", "Using a cell phone, especially texting",
     ["Looking at road signs", "Checking mirrors", "Listening to directions from a passenger"], "Texting takes your eyes, hands and mind off driving."),
    ("What are the three types of distraction?", "Visual, manual and cognitive", ["Loud, fast and slow", "Day, night and dusk", "Front, side and back"],
     "Eyes off the road, hands off the wheel and mind off driving. Texting does all three."),
    ("What should you do if you must make a phone call while driving?", "Pull over to a safe place and stop first",
     ["Hold the phone in your lap", "Text instead of calling", "Drive with your knee"], "Many states ban hand-held phone use, and all ban texting for new drivers."),
    ("What are signs of drowsy driving?", "Yawning, drifting from your lane and missing exits",
     ["Feeling hungry", "Driving under the speed limit", "Using your turn signal"], "If you notice them, pull over and rest."),
    ("What is the best cure for drowsy driving?", "Sleep", ["Opening the window", "Loud music", "Chewing gum"], "Only sleep restores alertness. A short nap can help."),
    ("What is road rage?", "Aggressive or violent behavior by an angry driver",
     ["A traffic jam", "A rough road surface", "A race on a closed track"], "Do not respond to aggressive drivers; let them go and avoid eye contact."),
    ("An aggressive driver is tailgating and flashing lights at you. What should you do?", "Move over and let the driver pass, and avoid eye contact",
     ["Brake hard", "Make gestures back", "Speed up and block the lane"], "Do not engage. If you feel threatened, call 911 when it is safe."),
    ("When should you set your GPS or music?", "Before you start driving", ["While driving on the freeway", "At every red light", "While turning"],
     "Adjust controls before you go, or ask a passenger."),
    ("How does alcohol affect vision?", "It reduces your ability to judge distance and see clearly",
     ["It improves night vision", "It has no effect on vision", "It makes colors brighter"], "Alcohol slows the eyes’ ability to adjust to glare."),
    ("What penalties can a DUI conviction bring?", "Fines, license suspension, jail and higher insurance costs",
     ["A small warning only", "A free driving class", "Nothing for a first offense"], "Many states also require an ignition interlock device."),
    ("What is an ignition interlock device?", "A breath tester that keeps the car from starting if alcohol is detected",
     ["A special car key", "A seat belt alarm", "A speed limiter"], "Courts often order it after a DUI."),
]
ALC_TF = [
    "for drivers 21 and older, the legal BAC limit in most states is [0.08%|0.15%|0.20%|0.01%]",
    "drivers under 21 face [zero tolerance for alcohol|the same 0.08% limit|no limit|a 0.10% limit]",
    "commercial drivers are limited to a BAC of [0.04%|0.08%|0.10%|0.20%] while driving commercial vehicles",
    "the only thing that lowers your BAC is [time|coffee|a cold shower|exercise]",
    "the body removes about [one standard drink per hour|five drinks per hour|one drink per day|one drink per minute]",
    "a 12-ounce beer has about the same alcohol as [5 ounces of wine|12 ounces of wine|a whole bottle of wine|half a glass of wine]",
    "alcohol first affects your [judgment|hearing|muscles|skin]",
    "implied consent means you agree to [chemical tests for alcohol or drugs|searches of your phone|pay for road repairs|carry passengers]",
    "refusing a chemical test usually leads to [license suspension|no penalty|a warning|a free ride home]",
    "an open container of alcohol in the passenger area is [illegal in most states|legal if you are a passenger|legal if it is beer|legal at night]",
    "some cold medicines can [make you drowsy and unsafe to drive|make you a better driver|cancel alcohol|improve vision]",
    "driving while impaired by marijuana is [illegal|legal where marijuana is legal|legal after one hour|legal for adults]",
    "texting while driving takes your [eyes, hands and mind off driving|only your hands|only your mind|nothing]",
    "the three types of distraction are visual, manual and [cognitive|musical|audio only|chemical]",
    "a hands-free phone call [still distracts your mind|is completely safe|is required|improves attention]",
    "the best cure for drowsiness is [sleep|loud music|cold air|coffee]",
    "drowsy driving can be as dangerous as [drunk driving|driving with the radio on|driving in daylight|driving slowly]",
    "you should deal with an aggressive driver by [letting them pass and avoiding eye contact|racing them|braking hard|gesturing]",
    "you should set your GPS [before you start driving|while merging|while turning|while texting]",
    "a DUI conviction can bring [fines, jail and license suspension|a warning only|nothing|a reward]",
    "an ignition interlock device stops a car from starting when [it detects alcohol on the driver’s breath|the seat belt is off|the fuel is low|it is raining]",
    "impairment from alcohol begins [well below the legal limit|only above 0.08%|only after five drinks|only at night]",
    "a person’s BAC depends on body weight, how fast they drink and [how much they drink|the color of the drink|the weather|their car]",
    "eating food before drinking [slows how fast alcohol is absorbed but does not prevent impairment|prevents impairment|has no effect|makes drinking safe]",
    "many states ban all phone use for [new or young drivers|passengers|police officers|bus riders]",
    "texting while driving is illegal for all drivers in [almost every state|no state|only one state|half of the states only]",
    "eating, grooming and reaching for things while driving are [distractions|safe habits|required|harmless at low speed]",
    "talking with passengers can be distracting, especially for [new teen drivers|bus drivers|police|truck drivers]",
    "if you feel sleepy while driving, you should [pull over at a safe place and rest|drive faster|turn up the music|roll down the window and continue]",
    "rumble strips on the edge of the road warn you that [you are drifting off the road|a train is coming|you are speeding|the road ends]",
    "a person who has been drinking is [often a poor judge of their own impairment|always aware of it|safe after coffee|safe after a nap of 5 minutes]",
    "drugs plus alcohol can [multiply each other's effects|cancel each other out|make driving safe|have no effect]",
]

# ================================================================ night, weather and emergencies
EMG = [("Your car starts to skid on a slippery road.", "Ease off the gas and steer where you want the front of the car to go"),
       ("A front tire blows out at highway speed.", "Hold the wheel firmly, ease off the gas and slow down gradually"),
       ("Your brakes suddenly fail.", "Pump the brake pedal, shift to a lower gear and use the parking brake gently"),
       ("Your accelerator pedal sticks.", "Shift to neutral, brake, and steer to a safe place"),
       ("Your car starts to hydroplane on a wet road.", "Ease off the gas and keep the wheel straight; do not brake hard"),
       ("Your right wheels drift off the pavement onto a soft shoulder.", "Ease off the gas, keep a firm grip and steer back on when it is safe"),
       ("Your headlights suddenly go out at night.", "Try the dimmer and other light switches, then pull off the road safely"),
       ("Your car stalls on railroad tracks and a train is coming.", "Get everyone out and move away from the tracks toward the train"),
       ("Your car catches fire.", "Pull over, turn off the engine, get everyone out and call 911"),
       ("Your car runs into deep water and starts to sink.", "Unbuckle and get out through a window as quickly as you can"),
       ("An oncoming car drifts into your lane.", "Slow down, sound your horn and steer to the right"),
       ("Your hood flies up and blocks your view.", "Look through the gap under the hood or out the side window and slow down"),
       ("Your car breaks down on a freeway.", "Pull as far off the road as you can and turn on your hazard lights")]


def emerg(R, lv):
    sit, a = R.choice(EMG)
    w = [x[1] for x in EMG if x[1] != a]
    w = D.near(R, w, a)
    return item(sit + " What should you do?", a, w, a + ".")


def beams(R, lv):
    k = R.randrange(3)
    if k == 0:
        d = R.choice([200, 300, 400, 450, 600, 800, 1000])
        dim = d <= 500
        a = "Switch to low beams" if dim else "You may keep your high beams on for now"
        w = ["Switch to low beams", "You may keep your high beams on for now", "Turn off all your lights", "Flash your high beams at the car"]
        return item("You are using high beams on a dark road. An oncoming car is about %d feet away. What should you do?" % d, a, [x for x in w if x != a],
                    "In most states, dim your high beams within 500 feet of an oncoming vehicle.")
    if k == 1:
        d = R.choice([150, 200, 250, 350, 500, 700])
        dim = d <= 300
        a = "Switch to low beams" if dim else "You may keep your high beams on for now"
        w = ["Switch to low beams", "You may keep your high beams on for now", "Turn off all your lights", "Turn on your hazard lights"]
        return item("You are using high beams and catch up to a car ahead. It is about %d feet in front of you. What should you do?" % d, a, [x for x in w if x != a],
                    "In most states, dim your high beams within 300 feet of a vehicle you are following.")
    sit = R.choice(["in fog", "in heavy rain", "in snow"])
    return item("Which headlights should you use %s?" % sit, "Low beams", ["High beams", "Parking lights only", "No lights"],
                "High beams reflect off fog, rain and snow and make it harder to see.")


NIGHT_QA = [
    ("When must you turn on your headlights in most states?", "From sunset to sunrise and whenever you cannot see clearly about 500 to 1,000 feet ahead",
     ["Only after midnight", "Only on freeways", "Only in snow"], "Many states also require headlights when your wipers are on."),
    ("An oncoming driver has high beams on. What should you do?", "Look toward the right edge of your lane",
     ["Stare at the headlights", "Turn on your high beams too", "Close your eyes briefly"], "Looking at the right edge keeps you on course without being blinded."),
    ("What does overdriving your headlights mean?", "Driving so fast that you cannot stop within the distance your headlights light up",
     ["Using high beams in the city", "Leaving headlights on after parking", "Driving with one headlight"], "Slow down at night so you can stop for what you see."),
    ("What should you do when driving in fog?", "Slow down, use low beams and fog lights if you have them",
     ["Use high beams", "Speed up to get out of the fog", "Drive with only parking lights"], "If the fog is too thick, pull off the road and wait."),
    ("What is hydroplaning?", "When your tires ride on a layer of water and lose contact with the road",
     ["When your car floats in a lake", "When your engine gets wet", "When your windshield fogs up"], "Slow down in rain; worn tires make hydroplaning more likely."),
    ("When is a road most slippery in the rain?", "In the first few minutes, when water mixes with oil on the road",
     ["After several hours of rain", "Only at night", "Only when it is very hot"], "Drive extra carefully when rain begins."),
    ("Which part of the road freezes first?", "Bridges and overpasses", ["Tunnels", "Roads near buildings", "Uphill sections in the sun"],
     "Bridges lose heat from above and below, so they ice up first."),
    ("What is black ice?", "A thin, clear layer of ice that is hard to see", ["Ice that is black in color", "Snow mixed with dirt", "Ice only on gravel roads"],
     "Be careful when temperatures are near freezing, especially on bridges and in shady areas."),
    ("How should you brake on ice with anti-lock brakes (ABS)?", "Press firmly and keep steady pressure; do not pump",
     ["Pump the brakes quickly", "Do not brake at all", "Pull the parking brake"], "ABS pumps for you. Without ABS, brake gently and pump if the wheels lock."),
    ("What should you do if you are in a skid?", "Ease off the gas and steer where you want the front of the car to go",
     ["Brake hard and hold the wheel straight", "Steer the opposite way", "Speed up"], "Avoid sudden moves."),
    ("What should you do before driving in snow?", "Clear all snow and ice from windows, lights, mirrors and the roof",
     ["Clear only a small hole in the windshield", "Clear only the driver’s window", "Nothing; the snow will blow off"], "You need to see and be seen; snow from the roof can blind drivers behind you."),
    ("How much water can make a car float?", "About 1 foot (12 inches) of moving water", ["About 6 feet", "About 3 feet", "Any amount over 1 inch"],
     "Just 6 inches can make you lose control. Turn around, don’t drown."),
    ("What should you do if you come to a flooded road?", "Turn around and find another route", ["Drive through quickly", "Drive through slowly", "Follow a truck through"],
     "You cannot tell how deep the water is or whether the road is washed out."),
    ("What should you do in a strong crosswind?", "Slow down and keep a firm grip on the wheel", ["Speed up to get through", "Drive on the shoulder", "Use cruise control"],
     "Wind gusts can push your car, especially near trucks and on bridges."),
    ("When should you use your hazard lights?", "When your car is stopped on or beside the road because of a problem or emergency",
     ["When driving in the rain", "When parking illegally", "When you are lost"], "Some states allow hazards in fog; check your handbook."),
    ("What should you do if your car breaks down?", "Pull as far off the road as possible, turn on hazards and stay safe",
     ["Stop in the travel lane", "Walk along the freeway", "Leave the car in the lane"], "On a freeway, stay buckled in the car if it is safe, or move away from traffic."),
    ("Why should you check the weather before a long winter trip?", "So you can plan, delay the trip or carry supplies",
     ["Because police require it", "To change your speed limit", "It is not needed"], "Carry a blanket, water, a flashlight and a scraper."),
    ("What should you do if you are stuck in a snowstorm in your car?", "Stay with the car, keep the exhaust pipe clear and run the engine only a few minutes each hour",
     ["Walk to find help", "Run the engine all the time with windows shut", "Sleep with the engine running"], "A blocked exhaust can fill the car with carbon monoxide."),
    ("When the sun is low and in your eyes, what should you do?", "Use your sun visor, slow down and increase following distance",
     ["Speed up", "Close one eye", "Follow closer"], "Glare makes it hard to see signals and pedestrians."),
    ("What should you do when you see a crash ahead?", "Slow down and be ready to stop or change lanes; do not stop to look",
     ["Stop to watch", "Speed up to pass", "Take photos while driving"], "Rubbernecking causes more crashes."),
    ("What should you do if your windshield fogs up?", "Turn on the defroster and air conditioning, or open a window",
     ["Wipe it with your hand while driving", "Turn on high beams", "Ignore it"], "Clear the glass before you drive."),
    ("What is the danger of driving through a large puddle?", "Your brakes can get wet and work poorly",
     ["It improves traction", "It cleans the tires", "There is no danger"], "After a puddle, test your brakes gently to dry them."),
]
NIGHT_TF = [
    "in most states you must dim your high beams within [500 feet|50 feet|5 feet|5,000 feet] of an oncoming vehicle",
    "in most states you must dim your high beams within [300 feet|30 feet|3,000 feet|3 feet] of a vehicle ahead",
    "when an oncoming driver’s lights blind you, look toward the [right edge of your lane|headlights|center line|sky]",
    "in fog you should use [low beams|high beams|parking lights only|no lights]",
    "overdriving your headlights means you [cannot stop within the lit distance|use high beams|have broken lights|drive under the limit]",
    "hydroplaning happens when tires [ride on a layer of water|get too hot|go flat|lock in snow]",
    "roads are most slippery [when rain first starts|after hours of rain|in dry weather|at noon]",
    "bridges and overpasses freeze [before|after|at the same time as|never compared to] other road surfaces",
    "black ice is [thin and hard to see|easy to see|only on gravel|only in daylight]",
    "with anti-lock brakes you should [press firmly and hold|pump quickly|not brake|use only the parking brake]",
    "in a skid you should steer [where you want the front of the car to go|the opposite way|hard left always|nowhere]",
    "about [12 inches|3 feet|6 feet|1 inch] of moving water can carry away most cars",
    "just [6 inches|6 feet|3 feet|10 feet] of water can make you lose control of a car",
    "you should [turn around|drive through|wait inside|follow trucks] when you come to a flooded road",
    "after a tire blowout you should [hold the wheel firmly and slow gradually|brake hard|swerve|speed up]",
    "if your brakes fail, you should [pump the pedal and shift to a lower gear|turn off the engine at once|jump out|speed up]",
    "if your accelerator sticks, you should [shift to neutral and brake|turn off the key while steering hard|pull the hood|open the door]",
    "if your wheels drift onto the shoulder, you should [ease off the gas and steer back when it is safe|jerk the wheel back at once|brake hard|speed up]",
    "if your car breaks down, turn on your [hazard lights|high beams|fog lights|interior lights]",
    "a car stuck in snow should run its engine only [a few minutes at a time with the exhaust clear|all night|with windows shut|never]",
    "carbon monoxide is dangerous because it [cannot be seen or smelled|smells strong|is purple|only harms engines]",
    "wet brakes can be dried by [pressing them lightly while driving slowly|speeding|driving through more water|turning the wheel]",
    "you should not use cruise control [in rain, snow or on ice|on dry freeways|on long trips|in daylight]",
    "when the sun is in your eyes, you should [slow down and use the visor|speed up|look at the sun|follow closer]",
    "rubbernecking at a crash [can cause more crashes|helps traffic|is required|is safe]",
    "before driving in snow, clear [all windows, lights, mirrors and the roof|only the windshield|nothing|only the rear window]",
    "on a windy day, the biggest danger is [gusts pushing your car|hot engines|flat tires|loud noise]",
    "when an oncoming car drifts into your lane, steer to the [right|left|center|oncoming lane]",
    "if a car is sinking in water, you should [unbuckle and get out quickly|wait until it fills|call a friend first|honk]",
    "night driving is harder because you [cannot see as far|drive faster|have less traffic|can see more color]",
    "headlights are often required whenever your [wipers are on|radio is on|windows are open|doors are locked]",
    "high beams should be used on [dark roads with no other cars close by|city streets with lights|foggy roads|snowy nights]",
    "in heavy rain you should [slow down and keep more distance|use high beams|speed up|follow closely]",
    "worn tires make hydroplaning [more likely|less likely|impossible|unchanged]",
    "a flashlight, blanket and water are good to keep in your car for [winter emergencies|parking|passing|fuel savings]",
]

# ================================================================ licenses, insurance and crashes
SEAT = [("a 1-year-old child", "A rear-facing car seat in the back seat"), ("a 3-year-old child who has outgrown the rear-facing seat", "A forward-facing car seat with a harness in the back seat"),
        ("a 6-year-old child who is about 4 feet tall", "A booster seat in the back seat"), ("a 10-year-old who is 4 feet 10 inches tall", "A seat belt that fits, in the back seat"),
        ("a 16-year-old passenger", "A seat belt")]


def child_seat(R, lv):
    who, a = R.choice(SEAT)
    opts = [x[1] for x in SEAT] + ["No restraint if the trip is short", "The front seat on an adult’s lap"]
    return item("What is the right way to restrain %s?" % who, a, pick3(R, opts, a),
                "Keep children rear-facing as long as the seat allows, then forward-facing with a harness, then a booster until the belt fits (about 4 feet 9 inches). Children under 13 should ride in the back seat. Rules differ by state.")


CRASH = ["Stop your car at or near the scene, out of traffic if possible", "Check for injuries and call 911 if anyone is hurt",
         "Warn other traffic with hazard lights or flares", "Exchange names, licenses, insurance and vehicle information",
         "Report the crash to the police or DMV if your state requires it"]


def crash_steps(R, lv):
    i = R.randrange(len(CRASH) - 1)
    a = CRASH[i + 1]
    w = [x for j, x in enumerate(CRASH) if j not in (i, i + 1)] + ["Leave the scene if no one is badly hurt"]
    R.shuffle(w)
    return item("After a crash, what should you do after this step: “%s”?" % CRASH[i].lower(), a, w[:3],
                "The usual order: " + "; ".join(c.lower() for c in CRASH) + ". Never leave the scene of a crash in which someone is hurt or property is damaged.")


INS = [("Liability insurance", "pays for injuries and damage you cause to other people"), ("Collision insurance", "pays to repair your own car after a crash"),
       ("Comprehensive insurance", "pays for theft, fire, hail and other damage not caused by a crash"),
       ("Uninsured motorist coverage", "protects you when the at-fault driver has no insurance"),
       ("Medical payments or personal injury protection", "pays medical bills for you and your passengers")]


def insurance(R, lv):
    nm, does = R.choice(INS)
    if R.random() < 0.5:
        w = [x[1] for x in INS if x[0] != nm]
        R.shuffle(w)
        return item("What does %s do?" % nm.lower(), D.cap(does), [D.cap(x) for x in w[:3]], "%s %s." % (nm, does))
    w = [x[0] for x in INS if x[0] != nm]
    R.shuffle(w)
    return item("Which kind of car insurance %s?" % does, nm, w[:3], "%s %s. Almost every state requires liability insurance." % (nm, does))


LIC_QA = [
    ("What is a graduated driver licensing (GDL) program?", "A system that gives new drivers more privileges in stages as they gain experience",
     ["A license for college graduates", "A license that never expires", "A test only for older drivers"], "Most states use a learner’s permit, then a provisional (intermediate) license, then a full license."),
    ("What does a learner’s permit usually allow?", "Driving only with a licensed adult supervisor in the car",
     ["Driving alone anywhere", "Driving alone only at night", "Carrying any number of teen passengers alone"], "The supervising driver must usually be 21 or older; check your state rules."),
    ("Which documents should you carry when driving?", "Your driver’s license, the vehicle registration and proof of insurance",
     ["Only your passport", "Only your birth certificate", "Only the car’s title"], "Police may ask to see them at any stop."),
    ("Who must wear a seat belt?", "The driver and all passengers", ["Only the driver", "Only front-seat passengers", "Only children"],
     "Seat belts are the best protection in a crash; most states require everyone to buckle up."),
    ("Where is the safest place for children under 13 to ride?", "In the back seat", ["In the front seat", "On a passenger’s lap", "In the cargo area"],
     "Front airbags can seriously injure young children."),
    ("How should a lap and shoulder belt fit?", "The lap belt low across the hips and the shoulder belt across the chest and shoulder",
     ["The lap belt across the stomach", "The shoulder belt behind the back", "The shoulder belt under the arm"], "A poorly fitted belt can cause injuries."),
    ("How far should you sit from the steering wheel airbag?", "At least 10 inches", ["About 1 inch", "About 3 feet", "It does not matter"],
     "Sitting too close can cause injury when the airbag inflates."),
    ("What must you do if you hit a parked car and cannot find the owner?", "Leave a note with your name and contact information and report it if required",
     ["Drive away", "Wait one minute then leave", "Call a friend"], "Leaving without notifying is a hit-and-run."),
    ("What is a point system?", "Points are added to your driving record for violations, and too many points can lead to suspension",
     ["A reward program for safe drivers", "A way to pay tolls", "A list of parking spaces"], "Each state sets its own point values and limits."),
    ("What happens if you drive without insurance in most states?", "You can be fined and lose your license or registration",
     ["Nothing", "You get a free policy", "Only a warning"], "Almost every state requires liability insurance or proof of financial responsibility."),
    ("When must you tell the DMV about a change of address?", "Within the time your state sets, often 10 to 30 days",
     ["Only when your license expires", "Never", "Only if you move to a new state"], "Check your state’s rule."),
    ("When you move to a new state, what should you do?", "Get a license from the new state within the time it allows",
     ["Keep your old license forever", "Drive without a license", "Use your old license only at night"], "Most states give new residents a short period, often 30 to 90 days."),
    ("What must you do when a police officer signals you to pull over?", "Signal, pull over safely to the right, stop and keep your hands visible",
     ["Speed up to find a better place", "Get out and walk to the police car", "Stop in the travel lane at once"], "Stay in the car unless the officer asks you to get out."),
    ("What should you do if you are involved in a crash with an injury?", "Stop, call 911 and help as you safely can",
     ["Leave if it was not your fault", "Move the injured person at once", "Wait until the next day to report it"], "Do not move injured people unless they are in danger, such as from fire."),
    ("Why should you move your car out of traffic after a minor crash if it can be driven?", "To prevent another crash",
     ["To hide the damage", "Because police require it in every state", "To save fuel"], "Many states have move-over or move-it laws for minor crashes with no injuries."),
    ("What information should you exchange after a crash?", "Names, addresses, license numbers, insurance and vehicle information",
     ["Only phone numbers", "Social Security numbers", "Bank account numbers"], "Also note the location, time and witnesses."),
    ("What is required for a vehicle to be driven on public roads?", "Valid registration and plates, insurance and working safety equipment",
     ["Only a full tank of gas", "A car wash", "Tinted windows"], "Many states also require safety or emissions inspections."),
    ("When do you need to renew your driver’s license?", "Before it expires, on the schedule your state sets",
     ["Never", "Every month", "Only after a crash"], "Driving with an expired license is illegal."),
    ("What is the main purpose of the written permit test?", "To check that you know the traffic laws, signs and safe driving rules",
     ["To check your typing speed", "To test your car’s condition", "To test your math skills"], "Most tests use multiple-choice questions from the state driver handbook."),
    ("Which is a sign that a vehicle needs service?", "The brake pedal goes down too far or the car pulls to one side when braking",
     ["The radio is loud", "The seats are cold", "The windows are clean"], "Get brakes checked right away."),
    ("How often should you check your tire pressure?", "At least once a month and before long trips",
     ["Once a year", "Only when a tire is flat", "Never"], "Correct pressure improves handling, braking and fuel use."),
    ("What is the minimum tread depth commonly used for tires?", "2/32 of an inch", ["1/2 inch", "1 inch", "No tread needed"],
     "Many states use 2/32 inch. Worn tires are dangerous in rain and snow."),
]
LIC_TF = [
    "most states use [a graduated licensing system for new drivers|one test for life|no permit|a license only for adults over 25]",
    "a learner’s permit holder must usually drive with [a licensed adult supervisor|no one|a friend of the same age|a pet]",
    "you should carry your license, registration and [proof of insurance|birth certificate|passport|tax return] when driving",
    "seat belts must be worn by [the driver and passengers|the driver only|front passengers only|children only]",
    "children under 13 should ride in [the back seat|the front seat|a lap|the cargo area]",
    "a rear-facing car seat should never be placed [in front of an active airbag|in the back seat|in the middle seat|behind the driver]",
    "a booster seat is used until the seat belt fits, usually at about [4 feet 9 inches tall|3 feet tall|6 feet tall|2 feet tall]",
    "you should sit at least [10 inches|1 inch|3 feet|6 feet] from the steering wheel airbag",
    "the lap belt should be [low across the hips|across the stomach|behind you|across the neck]",
    "leaving the scene of a crash with injury is [a serious crime|allowed if you are late|allowed if not your fault|legal at night]",
    "after hitting a parked car, you must [leave a note or find the owner|drive away|wait one minute|call your friend]",
    "liability insurance pays for [damage and injuries you cause others|your own car repairs|theft of your car|your tires]",
    "collision insurance pays for [your own car after a crash|other people’s injuries|theft|hail damage]",
    "comprehensive insurance covers [theft, fire and hail|crashes with other cars|medical bills only|fines]",
    "driving without required insurance can lead to [fines and loss of license|nothing|a reward|a warning only]",
    "points on your driving record are added for [traffic violations|safe driving|paying fees|renewing on time]",
    "when a police officer stops you, keep your hands [visible|in your pockets|under the seat|in the glove box]",
    "after a minor crash with no injuries, many states want you to [move the cars out of traffic|leave them in the lane|drive away|wait for a tow in the lane]",
    "you should not move an injured person unless [they are in immediate danger|they ask you|it is cold|you are a relative]",
    "after a crash you should exchange [names, insurance and vehicle information|bank details|Social Security numbers|car keys]",
    "you must report a change of address to the DMV within [the time your state sets|ten years|one hour|never]",
    "new residents must get a license from their new state within [a set period, often 30 to 90 days|ten years|one week always|no limit]",
    "driving with an expired license is [illegal|legal for 6 months|legal on weekends|legal for adults]",
    "tire pressure should be checked [monthly and before long trips|once a year|never|only when flat]",
    "a car that pulls to one side when braking [needs its brakes checked|is normal|needs more fuel|needs new seats]",
    "many states use [2/32 inch|1/2 inch|1 inch|zero] as the minimum safe tire tread depth",
    "your license can be suspended for [refusing a chemical test or too many points|paying a fee|renewing early|a dirty car]",
    "most permit tests require about [80%|30%|50%|100%] correct answers to pass",
    "a provisional license for teens often limits [night driving and teen passengers|highway use only|radio use|left turns]",
    "the person who supervises a learner must usually be at least [21 years old|16 years old|12 years old|60 years old]",
    "a vehicle’s registration must be [kept current|renewed once in a lifetime|kept only at home|shown only at the border]",
    "uninsured motorist coverage helps when [the at-fault driver has no insurance|you hit a deer|your car is stolen|your tire is flat]",
]

TRAIN = [("the red lights at the crossing are flashing", "Stop and wait until the lights stop and the way is clear"),
         ("the gates are down and no train is in sight", "Stop and wait until the gates go up and the lights stop"),
         ("a train has just passed but the lights are still flashing", "Stay stopped; another train may be coming"),
         ("there are no lights or gates, and you can see a train coming", "Stop and let the train pass"),
         ("traffic ahead is stopped and there is no room for your car past the tracks", "Wait before the tracks until there is room on the other side"),
         ("the gates are going up and the lights have stopped", "Look both ways, then cross carefully"),
         ("a flagger at the crossing signals you to stop", "Stop and wait for the flagger’s signal")]


def train(R, lv):
    sit, a = R.choice(TRAIN)
    w = [x[1] for x in TRAIN if x[1] != a] + ["Drive around the gates if no train is close", "Speed up to cross before the train"]
    w = D.near(R, w, a)
    return item("You are approaching a railroad crossing, and %s. What should you do?" % sit, a, w,
                "Never drive around lowered gates, never stop on the tracks, and expect a second train after the first one passes.")


PED = [("A pedestrian is walking in the crosswalk you are about to turn across.", "Stop and wait until the pedestrian has passed your lane"),
       ("A child runs into the street after a ball.", "Brake and stop as quickly and safely as you can"),
       ("A person using a white cane steps off the curb.", "Stop and wait; do not honk"),
       ("A pedestrian is walking on the shoulder of a rural road at night.", "Slow down and move over to give plenty of room"),
       ("A group of children is standing near a school crosswalk.", "Slow down and be ready to stop"),
       ("A jogger with headphones is running along the edge of the road.", "Slow down and give extra room; they may not hear you")]


def ped(R, lv):
    sit, a = R.choice(PED)
    w = [x[1] for x in PED if x[1] != a] + ["Honk so they get out of the way", "Keep your speed; they must watch for you"]
    w = D.near(R, w, a)
    return item(sit + " What should you do?", a, w, "Pedestrians, especially children and people with disabilities, need extra care. Be ready to stop.")


SHARE_TF += [
    "a bicyclist riding at night must usually use [a white front light and a red rear reflector or light|no lights|only a bell|a green light]",
    "bicyclists ride [with traffic, in the same direction|against traffic|only on sidewalks|only in the center lane]",
    "when turning right across a bike lane, you should [merge into it near the corner after checking for bicyclists|cut across from the left lane|speed up|honk]",
    "lane splitting by motorcycles is [allowed only in a few states|allowed everywhere|required on freeways|banned for police]",
    "motorcycles may appear [farther away and slower than they really are|larger than they are|louder than trucks|always brighter]",
    "the turn signal of a motorcycle [may not shut off by itself|always shuts off|is never used|flashes red]",
    "a truck making a right turn may need [two lanes|half a lane|no extra space|the sidewalk]",
    "it takes a heavy truck [longer|less time|the same time|no time] to speed up than a car",
    "a car cutting in front of a truck and then braking can cause a [rear-end crash|faster trip|safer road|truck to speed up]",
    "you should pass a truck [on the left and quickly|on the right|slowly beside the cab|on the shoulder]",
    "the safest place near a large truck is [well away from its blind spots|right behind it|beside its cab|close in front]",
    "a school bus stop arm is a red [stop sign that swings out from the bus|flag on the roof|light on the back|sign painted on the door]",
    "children getting off a school bus may [cross in front of the bus|always stay on the curb|never cross|only cross behind the bus]",
    "a train can take [a mile or more|50 feet|one car length|10 feet] to stop",
    "a train can look [slower and farther away than it is|faster than it is|smaller than a car|quiet]",
    "you should never [drive around lowered crossing gates|stop at a red crossing light|look both ways at a crossing|cross when the gates are up and lights are off]",
    "at a crossing with more than one track, watch for [a second train|only one train|no trains after the first|buses only]",
    "you should not shift gears [while crossing railroad tracks|before a crossing|after a crossing|in a parking lot]",
    "farm equipment on a road may [take up more than one lane|always use the shoulder|go faster than cars|never turn]",
    "an animal-drawn vehicle should be passed [slowly with plenty of room|quickly and close|with a honk|on the right]",
    "if a deer is in the road, you should [brake firmly and stay in your lane|swerve into another lane|speed up|turn off your lights]",
    "pedestrians who are deaf or hard of hearing [may not hear your car|always see you|need you to honk|use white canes]",
    "a car stopped in the lane next to you at a crosswalk may be [stopped for a pedestrian you cannot see|broken down|lost|parked]",
    "when you see a bicyclist ahead, you should [slow down and pass only with enough room|honk and pass close|follow very close|drive in the bike lane]",
    "a moped or scooter may go [much slower than traffic|faster than cars|only on freeways|only at night]",
    "transit buses often have [the right of way when pulling out from a stop in many states|no rights on the road|to wait for all cars|to use the left lane]",
    "you should give extra space to [emergency vehicles, trucks and motorcycles|parked cars only|cars that drive slowly|police cars only]",
]
SHARE_QA += [
    ("What should you do when you see a bicyclist using a hand signal with the left arm straight out?", "Expect the bicyclist to turn or move left",
     ["Expect the bicyclist to stop", "Expect the bicyclist to turn right", "Pass on the left at once"], "Bicyclists use the same hand signals as drivers."),
    ("How can you tell a motorcyclist may be about to change lanes?", "They check over their shoulder or move toward one side of the lane",
     ["Their headlight turns off", "They honk", "They slow to a stop"], "Watch for these clues and give them space."),
    ("When can a truck driver see you best?", "When you can see the driver’s face in the truck’s side mirror",
     ["When you are right behind the trailer", "When you are beside the cab", "When you are close in front"], "Stay where the driver can see you."),
    ("Why should you not stop in the white space between a stopped school bus and the curb area?", "Children may be crossing in front of the bus",
     ["It is reserved for teachers", "Buses use it to turn", "It is only for bicycles"], "Stay well back from a stopped school bus."),
]

DISTRACT = [("texting", "Visual, manual and cognitive"), ("eating a sandwich", "Manual (and often visual)"), ("talking on a hands-free phone", "Cognitive"),
            ("looking at a crash on the side of the road", "Visual"), ("reaching for something on the floor", "Visual and manual"),
            ("daydreaming", "Cognitive"), ("adjusting the GPS", "Visual, manual and cognitive"), ("arguing with a passenger", "Cognitive")]


def distract(R, lv):
    act, a = R.choice(DISTRACT)
    opts = ["Visual, manual and cognitive", "Manual (and often visual)", "Cognitive", "Visual", "Visual and manual", "Not a distraction"]
    return item("Which kind of distraction is %s while driving?" % act, a, pick3(R, opts, a),
                "Visual takes your eyes off the road, manual takes your hands off the wheel, and cognitive takes your mind off driving.")


ALC_TF += [
    "alcohol is a [depressant that slows the brain|stimulant that speeds reactions|vitamin|harmless drink]",
    "a person who has been drinking may feel [more confident than they should|less confident|more careful|more alert]",
    "a designated driver should drink [no alcohol at all|only beer|two drinks|as much as others]",
    "light beer has [about the same or slightly less alcohol than regular beer|no alcohol|twice the alcohol|no effect on BAC]",
    "a person's BAC can keep rising [after they stop drinking|only while they drink|never|after coffee]",
    "women and smaller people often reach a higher BAC [with the same number of drinks|only with liquor|never|only after food]",
    "being stopped for DUI can happen even when your BAC is [below 0.08% if you are impaired|0.00%|always over the limit|unknown]",
    "carrying an open container of alcohol in the passenger area is [illegal in most states|legal for passengers|legal in the trunk only if open|legal at night]",
    "prescription drugs [can impair driving and their labels may warn you|never affect driving|are always safe|cancel alcohol]",
    "you should never drive after taking a medicine labeled [may cause drowsiness|take with food|keep refrigerated|shake well]",
    "looking away from the road for just 2 seconds [doubles the risk of a crash|has no effect|is safe at low speed|is legal]",
    "glancing at a text at 55 mph for 5 seconds covers about [the length of a football field|one car length|ten feet|a mile]",
    "a phone should be [put away or set to driving mode|held in your hand|in your lap|on the dashboard for texting]",
    "drivers should not drive when [angry, upset or very tired|calm|rested|alert]",
    "if you feel drowsy, a short nap of [about 15 to 20 minutes|two seconds|five hours always|one minute] can help",
    "the most dangerous times for drowsy driving are [late at night and in the mid-afternoon|morning rush hour only|noon only|never]",
    "aggressive driving includes [speeding, tailgating and running red lights|signaling early|keeping right|stopping at stop signs]",
    "if an aggressive driver follows you, drive to [a police station or busy public place|your home|a quiet road|a dead end]",
    "pets loose in the car can [distract the driver|improve safety|help with navigation|keep you awake safely]",
    "a driver who uses a phone is more likely to miss [signs, signals and hazards|nothing|only music|only phone calls]",
    "hands-free phones are [still distracting|completely safe|required for teens|better than paying attention]",
    "many states ban all phone use by drivers [under 18|over 65|with passengers|in rural areas only]",
    "the penalties for a second DUI are usually [more severe than the first|the same as the first|lighter|none]",
]
ALC_QA += [
    ("Which kind of distraction is texting?", "Visual, manual and cognitive", ["Only visual", "Only manual", "None"], "Texting takes your eyes, hands and mind off driving."),
    ("What should a driver do with a phone before starting the car?", "Put it away or turn on a do-not-disturb-while-driving mode",
     ["Hold it for quick replies", "Put it on the lap", "Keep it on the seat for texting at lights"], "Remove the temptation before you drive."),
    ("A friend who has been drinking wants to drive home. What should you do?", "Offer a ride, call a taxi or ride-share, or ask them to stay",
     ["Let them drive slowly", "Give them coffee and let them go", "Follow them in your car"], "Friends don’t let friends drive drunk."),
    ("How can you tell you are too tired to drive?", "You keep yawning, your eyes close, or you drift out of your lane",
     ["You feel thirsty", "You want to listen to music", "You see road signs clearly"], "Stop at a safe place and rest."),
]
EMG += [("Your engine overheats and steam comes from the hood.", "Pull off the road, turn off the engine and let it cool before opening the hood"),
        ("A warning light for oil pressure comes on while you drive.", "Pull over safely and stop the engine as soon as you can"),
        ("You start to fall asleep at the wheel.", "Pull off the road at a safe place and rest")]
WEATHER = [("heavy fog that makes it hard to see the lines", "Slow down, use low beams and pull off the road if it gets too thick"),
           ("the first few minutes of rain on a hot day", "Slow down; the road is extra slippery from oil"),
           ("a bridge on a cold morning near freezing", "Slow down and avoid sudden braking or steering; it may be icy"),
           ("a road covered with water from a flash flood", "Turn around and find another route"),
           ("strong gusty wind on an open highway", "Slow down and keep a firm grip on the wheel"),
           ("snow covering the road", "Slow down, increase following distance to 8–10 seconds and brake gently"),
           ("sun glare low in the sky ahead of you", "Use your visor, slow down and increase following distance"),
           ("a dust storm that suddenly cuts visibility to near zero", "Pull off the road as far as possible, turn off your lights and keep your foot off the brake")]


def weather(R, lv):
    cond, a = R.choice(WEATHER)
    w = [x[1] for x in WEATHER if x[1] != a]
    w = D.near(R, w, a)
    return item("What is the safest way to deal with %s?" % cond, a, w, a + ".")


NIGHT_TF += [
    "in a dust storm with no visibility, you should [pull off the road and turn off your lights|keep driving with high beams|stop in the lane|follow tail lights closely]",
    "when you are blinded by glare, you should [slow down|speed up|close your eyes|turn on high beams]",
    "at dusk, you should [turn on your headlights|wait until dark to use headlights|use parking lights only|use high beams in town]",
    "driving with dirty headlights [reduces how far you can see|has no effect|makes lights brighter|saves the battery]",
    "your eyes need [a few minutes|an hour|no time|ten seconds] to adjust to darkness after bright light",
    "a car's defroster helps when [windows fog up|tires are low|the engine is cold|the radio is off]",
    "when driving on snow, you should start, stop and turn [gently|quickly|while braking hard|with jerky movements]",
    "if you must stop on snow without ABS, you should [brake gently and pump if the wheels lock|slam the brakes|use only the parking brake|shift to neutral and coast]",
    "tire chains or snow tires may be [required in some areas in winter|banned everywhere|needed only in summer|used only on trucks]",
    "after driving through deep water, you should [test your brakes gently|speed up|ignore the brakes|turn off the engine]",
    "an overheated engine should cool before [you open the radiator cap|you drive another mile at full speed|you call for help|you turn on hazards]",
    "if your car has a flat tire, pull [as far off the road as possible before changing it|over in the left lane|into a curve|onto the tracks]",
    "a reflective triangle or flares should be placed [behind your stopped car to warn traffic|in front only|inside the car|on the roof]",
    "if you are fleeing a fire in your car, you should [get everyone out and stay far away|open the hood|stay inside|pour water on the engine]",
    "the best way to avoid most emergencies is to [keep your car well maintained and drive at a safe speed|drive faster|use high beams|never check your tires]",
]
NIGHT_QA += [
    ("What should you do if you see a car stopped on the shoulder with hazard lights on?", "Slow down and move over a lane if you can",
     ["Speed up past it", "Stop beside it in the lane", "Honk as you pass"], "Many states’ move-over laws cover any stopped vehicle with flashing lights."),
    ("Why is it harder to judge distance at night?", "You can see less of the road and fewer clues around you",
     ["Cars are smaller at night", "The road is longer at night", "It is not harder"], "Drive slower and keep more space."),
    ("What is the first thing to do when your car starts to skid on ice?", "Take your foot off the gas",
     ["Brake as hard as you can", "Turn the wheel sharply", "Shift into reverse"], "Then steer where you want the car to go."),
]

POLICE = ["Turn on your signal and pull over to the right as soon as it is safe", "Stop, turn off the engine and turn on the interior light at night",
          "Keep your hands on the steering wheel where the officer can see them", "Wait for the officer’s instructions before reaching for documents",
          "Hand over your license, registration and proof of insurance when asked"]


def police(R, lv):
    i = R.randrange(len(POLICE) - 1)
    a = POLICE[i + 1]
    w = [x for j, x in enumerate(POLICE) if j not in (i, i + 1)] + ["Get out of the car and walk to the officer"]
    R.shuffle(w)
    return item("A police officer signals you to pull over. What should you do after this step: “%s”?" % POLICE[i].lower(), a, w[:3],
                "Usual steps: " + "; ".join(x.lower() for x in POLICE) + ".")


LIC_TF += [
    "an airbag works best together with [a seat belt|no seat belt|a pillow|a child on your lap]",
    "a child in a rear-facing seat should ride in [the back seat|the front seat with the airbag on|the trunk|a lap]",
    "a seat belt [keeps you in the safest position during a crash|is only needed on freeways|is optional for short trips|causes most injuries]",
    "being thrown from a vehicle in a crash [greatly increases the chance of death|is safer than staying in|never happens|is rare without seat belts]",
    "a passenger who does not buckle up can [injure others in the car during a crash|never hurt anyone|protect the driver|lower insurance costs]",
    "a head restraint should be adjusted so it is [behind the middle of your head|at your neck|above your head|removed]",
    "you should keep a list of [emergency contacts and insurance information in your car|your passwords on the dash|nothing|your bank PIN]",
    "your insurance company should be told about a crash [promptly|never|only if you are hurt|after a year]",
    "a learner’s permit is usually [needed before you can take the road test|issued after the road test|not needed|a full license]",
    "you may need to pass a [vision test|swimming test|math test|typing test] to get a license",
    "the knowledge test is usually based on [the state driver handbook|a novel|a car manual|a map]",
    "if you fail the written test, you can usually [take it again after a waiting period|never try again|pay to pass|skip it]",
    "a suspended license means [you may not drive for a period of time|you may drive only at night|nothing|you get a new license]",
    "the owner of a vehicle must keep [registration current and insurance in force|the original sales receipt only|the car washed|a full tank]",
    "if you sell your car, you should [tell the DMV and sign over the title as your state requires|keep the plates on it always|do nothing|throw away the title]",
    "when stopped by police at night, turn on [your interior light|your high beams|your radio|your hazard lights only]",
]
LIC_QA += [
    ("Why should a head restraint be adjusted correctly?", "It helps prevent neck injuries (whiplash) in a rear-end crash",
     ["It makes the seat softer", "It is only for passengers", "It improves the radio"], "The middle of the restraint should be level with the middle of your head."),
    ("What tests do you usually take to get your first driver’s license?", "A vision test, a written knowledge test and a road skills test",
     ["Only a road test", "Only a written test", "A swimming test"], "Most states require all three, plus a learner’s permit period for new drivers."),
    ("What does a license suspension mean?", "You may not drive for a set period of time",
     ["You may drive only on weekends", "You must pay a small fee only", "You get extra points"], "Driving while suspended brings serious penalties."),
]

ALC_TF += [
    "a person with a BAC of 0.08% is about [four times or more|half as|exactly as|one tenth as] likely to crash as a sober driver",
    "even one drink can [slow reaction time and affect judgment|improve driving|make you more alert|have no effect at all]",
    "you can be charged with DUI for being impaired by [alcohol, illegal drugs or some legal medicines|only beer|only liquor|only illegal drugs]",
    "police may check impairment with [field sobriety tests and breath, blood or urine tests|a hearing test|a vision chart only|a typing test]",
    "a breath test measures the alcohol [in your breath to estimate BAC|in your car|in your stomach only|in your drink]",
    "under 21, having any alcohol in your blood while driving can [cost you your license|be ignored|earn a warning only|be legal with a parent]",
    "buying alcohol for someone under 21 is [illegal|legal for parents everywhere|legal at parties|legal if they do not drive]",
    "a cold shower and fresh air [do not lower BAC|lower BAC quickly|make driving safe|cancel alcohol]",
    "mixing energy drinks with alcohol [can make you feel less drunk than you are|cancels the alcohol|lowers BAC|makes driving safe]",
    "the effects of marijuana include [slower reaction time and trouble judging distance|better focus|faster reactions|sharper vision]",
    "stimulants can make a driver [overconfident and then very tired|perfectly safe|sleepy at once|unable to see color]",
    "a driver should check with a doctor or pharmacist about [whether a medicine affects driving|the speed limit|car insurance|road signs]",
    "you can be distracted by [an emotional conversation even with both hands on the wheel|nothing if your hands are on the wheel|only phones|only music]",
    "reading a map while driving is [a dangerous distraction|safe on freeways|required|legal for teens]",
    "putting on makeup while driving is [a distraction that can cause a crash|safe at red lights while moving|required|harmless]",
    "smart watches and in-car screens [can also distract you|never distract|are safer than paying attention|are always required]",
    "drowsy drivers may have [microsleeps lasting a few seconds|faster reactions|better judgment|sharper eyes]",
    "driving through the night after a full day awake is [very dangerous|safe with coffee|required for long trips|safer than daytime]",
    "on long trips, you should take a break about every [2 hours or 100 miles|20 minutes|8 hours|500 miles]",
    "one of the best ways to stay calm in traffic is to [allow extra time for the trip|drive faster|tailgate slow drivers|honk often]",
]
NIGHT_TF += [
    "brake lights and turn signals should be [checked often to be sure they work|checked once a lifetime|turned off at night|covered in winter]",
    "a dirty windshield makes glare [worse|better|disappear|unchanged]",
    "headlights let you see about [350 feet with low beams and about 500 feet with high beams|10 feet|1 mile|unlimited distance]",
    "when you leave a lighted area, your eyes [need time to adjust to the dark|adjust instantly|see better|stop working]",
    "if you have trouble seeing at night, you should [drive less at night and see an eye doctor|drive faster|use high beams in the city|wear sunglasses]",
    "in heavy rain, you should turn on [your headlights|your high beams|your hazard lights while driving fast|no lights]",
    "wipers should be [replaced when they streak or skip|left until they fall off|used only in snow|turned off in rain]",
    "during a thunderstorm, the safest place is usually [inside your car with the windows closed|under a tree|outside your car|on a bridge]",
    "a tornado warning while driving means you should [seek a sturdy shelter right away|drive toward the storm|park under an overpass|keep driving fast]",
    "on ice, a car needs [several times more distance|less distance|the same distance|no distance] to stop than on dry pavement",
    "shady spots on a road in winter may be [icy even when the rest of the road is dry|warmer than sunny spots|always dry|safer than bridges]",
    "the parking brake can help slow the car when [the main brakes fail|you want to go faster|you are parked on flat ground|you change lanes]",
    "a car's horn should be used [to warn others of danger|to show anger|at every intersection|near hospitals at night]",
    "if your car begins to roll back on a hill, you should [press the brake firmly|shift to neutral|open the door|turn off the engine]",
    "in a crash that cannot be avoided, it is usually better to [hit something soft or moving the same way than something solid|hit head-on|speed up|close your eyes]",
    "the safest way to change a tire is [far off the road with the parking brake set|in a travel lane|on a curve|on a hill with no brake]",
    "an emergency kit should include [a flashlight, first aid kit and water|a spare radio|extra seat covers|a parking ticket]",
    "if smoke comes from under the hood, you should [pull over, turn off the engine and get out|open the hood at once|keep driving|turn up the heat]",
    "when visibility is very poor, using [low beams helps others see you|no lights saves the battery|high beams helps most|hazards while moving fast is required]",
    "you should check that your [lights, tires, wipers and brakes work before a trip|radio works before a trip|seats are warm|windows are open]",
]
LIC_TF += [
    "teen drivers with a provisional license often may not drive [late at night without an adult|in daylight|to school|with a parent]",
    "a teen with a provisional license is often limited in [the number of young passengers|the color of the car|the radio station|the route to school]",
    "a learner must usually hold a permit for [several months before the road test|one day|ten years|no time]",
    "many states require new drivers to log [supervised driving hours|text messages|fuel costs|radio time]",
    "adult new drivers in many states [still need to pass the written and road tests|need no tests|only need a vision test|get a license by mail]",
    "your driver's license is [proof that you may drive the class of vehicle it shows|a passport|a car title|an insurance card]",
    "to drive a motorcycle, you usually need [a special endorsement or license|no license|only a car permit|a bicycle license]",
    "to drive a large truck or bus, you need [a commercial driver’s license (CDL)|a regular license|no license|a motorcycle license]",
    "your vehicle registration shows [that the car is registered with the state|who insured it|its speed limit|its color only]",
    "proof of insurance must be [carried in the car or shown electronically where allowed|kept only at home|shown only at the DMV|carried only on trips]",
    "letting an unlicensed person drive your car is [against the law|allowed for family|allowed on weekends|allowed if they are careful]",
    "a crash must be reported to police or the DMV when [there are injuries or damage above your state’s limit|no one is hurt and damage is tiny in every state|only if a pedestrian is involved|never]",
    "if you witness a crash, you should [stop only if safe and call 911 if needed|block the road|leave quickly|take photos while driving]",
    "taking photos of the scene after a crash [can help with insurance claims|is illegal|wastes time always|is required by every state]",
    "you should admit fault at a crash scene [only after thinking; let police and insurers decide|always at once|to avoid tickets|never talk at all]",
    "child safety seats should be installed [following the seat and vehicle manuals|any way that fits|in the front with airbags on|without the belt]",
    "a seat belt should never be worn [with the shoulder strap behind your back|low on the hips|snugly|over the collarbone]",
    "pregnant passengers should wear [the lap belt below the belly and the shoulder belt across the chest|no seat belt|the belt across the belly|only the shoulder belt]",
    "a license may be cancelled if you [gave false information to get it|renewed it early|changed cars|moved within the state and told the DMV]",
    "points stay on your driving record for [a period set by your state|one day|forever in every state|only until you pay]",
]


UNITS = [
    U("sharing-the-road", 1, "Sharing the Road: Pedestrians, Bikes, Motorcycles, Trucks and Trains", "Sharing the Road",
      "DMV permit test practice on sharing the road with pedestrians, bicyclists, motorcycles, large trucks, school buses and trains, with 1000 questions and answers.",
      "If you can’t see the driver, they can’t see you", "Pedestrians, bicyclists, motorcycles, truck no-zones, school buses, slow-moving vehicles, animals and railroad crossings.",
      "Sharing the road with pedestrians, bicyclists, motorcycles, large vehicles, school buses and trains",
      ["Pedestrians and bicyclists have no protection. Give bicyclists <b>at least 3 feet</b> (many states), never share a lane with a <b>motorcycle</b>, and look twice before turning.",
       "Large trucks have big <b>blind spots (no-zones)</b>: close behind, beside the cab, and close in front. If you can’t see the driver in the mirror, the driver can’t see you.",
       "Stop for a <b>school bus</b> with flashing red lights. At <b>railroad crossings</b>, stop 15 to 50 feet from the nearest rail when a train is coming; trains cannot stop quickly."],
      [("You are behind a school bus on a two-lane road. It stops and its red lights flash. What do you do?", ["Red lights and stop arm mean stop", "Wait until the lights stop flashing"], "Stop and wait")],
      ["Following too closely behind a motorcycle or truck.", "Passing a stopped school bus with red lights flashing.", "Trying to beat a train to the crossing."],
      [("Do I have to stop for a school bus on the other side of a divided highway?", "In most states, no, if a median separates you. On undivided roads, traffic in both directions must stop. Check your state handbook."),
       ("How much room should I give a bicyclist?", "Many states require at least 3 feet when passing. Slow down and give more room at higher speeds.")],
      dict(qa=SHARE_QA, tf=SHARE_TF, topic="sharing the road"), [(14, school_bus), (12, truck_zone), (10, train), (8, ped)]),
    U("alcohol-drugs-and-distraction", 2, "Alcohol, Drugs, Distracted and Drowsy Driving", "Alcohol, Drugs and Distraction",
      "DMV permit test practice on BAC limits, standard drinks, implied consent, drugs, texting, distracted and drowsy driving and road rage, with 1000 questions.",
      "Only time sobers you up", "BAC limits, standard drinks, implied consent, drugs and medicine, phones and texting, drowsy driving and aggressive drivers.",
      "Impaired driving: alcohol, drugs, distraction and fatigue",
      ["In most states the BAC limit is <b>0.08%</b> for drivers 21 and older, <b>0.04%</b> for commercial drivers, and <b>zero tolerance</b> for drivers under 21. Impairment begins long before 0.08%.",
       "A <b>standard drink</b> (12 oz beer, 5 oz wine, 1.5 oz liquor) takes about <b>one hour</b> to leave the body. Coffee and cold showers do not help.",
       "Distraction is <b>visual, manual and cognitive</b>. Texting does all three: at 55 mph, 5 seconds of reading covers about the length of a football field."],
      [("A driver finishes 3 standard drinks at 10 p.m. When will most of the alcohol be gone?", ["About one drink per hour", "3 drinks ≈ 3 hours"], "At about 1 a.m. or later")],
      ["Thinking coffee or a cold shower sobers you up.", "Thinking beer is safer than liquor.", "Using a hands-free phone and thinking it is not distracting."],
      [("What is implied consent?", "By driving, you agree to chemical testing for alcohol or drugs if you are lawfully arrested. Refusing usually means an automatic license suspension."),
       ("Is it legal to talk on the phone while driving?", "It depends on the state. Texting is banned for all drivers in almost every state, many states ban hand-held phones, and many ban all phone use by new drivers.")],
      dict(qa=ALC_QA, tf=ALC_TF, topic="impaired and distracted driving"), [(14, drinks), (10, bac), (12, text_dist), (10, distract)]),
    U("night-weather-and-emergencies", 3, "Night Driving, Bad Weather and Emergencies", "Night, Weather and Emergencies",
      "DMV permit test practice on headlights and high beams, fog, rain, hydroplaning, ice, floods, skids, blowouts, brake failure and breakdowns, with 1000 questions.",
      "Slow down when you can’t see or grip", "Headlights and high beams, glare, fog, rain and hydroplaning, snow and ice, floods, skids, tire blowouts, brake failure and breakdowns.",
      "Driving at night, in bad weather and in emergencies",
      ["Use headlights from sunset to sunrise and in bad weather. <b>Dim high beams within 500 feet</b> of oncoming cars and <b>300 feet</b> of cars you follow. Use <b>low beams in fog</b>.",
       "Roads are slickest when rain begins; <b>bridges freeze first</b>. Slow down and avoid sudden moves. <b>Turn around, don’t drown</b>: a foot of moving water can float a car.",
       "In a skid, ease off the gas and steer where you want to go. After a blowout, hold the wheel and slow gradually. If brakes fail, pump them, downshift and use the parking brake gently."],
      [("An oncoming car is 400 feet away and your high beams are on. What do you do?", ["Dim within 500 feet of oncoming traffic", "400 is less than 500"], "Switch to low beams")],
      ["Using high beams in fog.", "Braking hard when hydroplaning.", "Driving through moving water."],
      [("What should I do if my car starts to hydroplane?", "Ease off the gas, keep the wheel straight and do not brake hard until the tires grip again."),
       ("Should I pump anti-lock brakes?", "No. Press firmly and hold; the ABS pumps for you. Pump only if your car does not have ABS and the wheels lock.")],
      dict(qa=NIGHT_QA, tf=NIGHT_TF, topic="night, weather and emergency driving"), [(16, emerg), (14, beams), (10, weather)]),
    U("licenses-insurance-and-crashes", 4, "Licenses, Seat Belts, Insurance and Crashes", "Licenses, Insurance and Crashes",
      "DMV permit test practice on learner’s permits and graduated licenses, seat belts and child seats, insurance, being stopped by police and what to do after a crash, with 1000 questions.",
      "Buckle up, carry proof, stop after a crash", "Graduated licensing, documents to carry, seat belts, child seats and airbags, insurance types, points, police stops and crash steps.",
      "Licensing, occupant protection, insurance and responsibilities after a crash",
      ["Most states license new drivers in stages: a <b>learner’s permit</b> (with a licensed adult), a <b>provisional license</b> with limits, then a full license.",
       "Everyone buckles up. Children under 13 ride in the <b>back seat</b>; use rear-facing seats, then forward-facing seats, then <b>booster seats</b> until the belt fits.",
       "After a crash: stop, check for injuries and call 911, warn traffic, exchange information and report it if your state requires. Never leave the scene."],
      [("What restraint does a 6-year-old who is about 4 feet tall need?", ["Too big for a harness seat", "Too small for an adult belt (fits at about 4 feet 9 inches)"], "A booster seat in the back seat")],
      ["Letting a child ride in front of an active airbag.", "Leaving the scene after hitting a parked car.", "Driving without proof of insurance."],
      [("What is on the DMV written test?", "Road signs, traffic laws, safe driving practices and your state’s rules on licensing, alcohol and insurance. Study your state’s driver handbook as well as general rules."),
       ("Is liability insurance required?", "Almost every state requires liability insurance or proof that you can pay for damage you cause. Check your state’s minimums.")],
      dict(qa=LIC_QA, tf=LIC_TF, topic="licenses, insurance and crashes"), [(10, child_seat), (12, crash_steps), (12, insurance), (8, police)]),
]
