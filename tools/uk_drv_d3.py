# -*- coding: utf-8 -*-
"""UK theory test practice, part 3: safe driving (drv.py uk safe-driving)."""
import drv
from sci_common import item
from us_dmv import near, cap


def U(*a, **k):
    return drv.U("uk", *a, **k)


def pick3(R, opts, ans):
    w = [x for x in opts if x != ans]
    R.shuffle(w)
    return w[:3]


def yesno(ok, extra):
    a = "Yes" if ok else "No"
    return a, ["No" if ok else "Yes"] + extra


# ================================================================ alertness and attitude
ALERT_QA = [
    ("What is the penalty for using a hand-held mobile phone while driving?", "6 penalty points and a £200 fine",
     ["3 penalty points and a £100 fine", "A warning only", "12 penalty points and a £50 fine"], "It applies even when you are stopped at traffic lights or queuing in traffic."),
    ("When may you use a hand-held mobile phone while driving?", "Only to call 999 or 112 in a genuine emergency when it is unsafe or impractical to stop",
     ["When stopped at traffic lights", "When queuing in traffic", "When driving slowly"], "You may also use a phone held in your hand when safely parked, or for a contactless payment while stationary at a payment point."),
    ("Is it safe to use a hands-free phone while driving?", "It is legal but still distracting; you can be prosecuted if you are not in control",
     ["Yes, it is completely safe", "No, it is always illegal", "Only on motorways"], "The safest choice is to switch it off or let calls go to voicemail."),
    ("How often should you take a break on a long journey?", "At least every two hours, for at least 15 minutes", ["Every five hours", "Only when you need fuel", "Every 30 minutes for an hour"],
     "Plan your journey with regular rest breaks."),
    ("You feel sleepy while driving. What should you do?", "Stop somewhere safe, drink caffeine and have a short nap",
     ["Turn up the radio and keep going", "Open the window and drive faster", "Stop on the hard shoulder of the motorway"], "Fresh air or music will not cure tiredness for long."),
    ("When are drivers most likely to feel sleepy?", "In the early hours of the morning and the mid-afternoon", ["Only after midnight", "Only at lunchtime", "Only in summer"],
     "Avoid driving between midnight and 6 am if you can, and after a large meal."),
    ("What is the legal alcohol limit for drivers in England and Wales?", "80 milligrams of alcohol in 100 millilitres of blood",
     ["50 milligrams in 100 millilitres of blood", "20 milligrams in 100 millilitres of blood", "100 milligrams in 100 millilitres of blood"],
     "The breath limit is 35 micrograms in 100 millilitres of breath. In Scotland the limits are lower: 50 mg in blood and 22 micrograms in breath."),
    ("What is the safest amount of alcohol to drink before driving?", "None at all", ["One pint of beer", "Two glasses of wine", "Any amount, if you eat as well"],
     "Even a small amount slows your reactions and affects your judgement."),
    ("How does alcohol affect your driving?", "It slows your reactions and makes you overconfident", ["It improves your concentration", "It sharpens your vision", "It has no effect if you feel fine"],
     "Alcohol also affects coordination and judgement of speed and distance."),
    ("You drank a lot of alcohol last night. What should you remember this morning?", "You may still be over the limit", ["Coffee will make you sober", "A cold shower makes you safe", "Sleep removes all alcohol"],
     "It takes time for alcohol to leave your body; nothing speeds it up."),
    ("Your doctor gives you new medicine. What should you do before driving?", "Check whether it may affect your driving", ["Drive as normal", "Take a double dose", "Drink coffee with it"],
     "Some medicines cause drowsiness. It is an offence to drive with certain drugs above specified limits, even if you feel fine."),
    ("Another driver makes a mistake. What should you do?", "Stay calm and do not react", ["Sound your horn and flash your lights", "Follow them closely", "Overtake and brake in front of them"],
     "Everyone makes mistakes. Do not let your feelings affect your driving."),
    ("What does flashing your headlights mean in The Highway Code?", "Only to let other road users know you are there", ["You are letting them go first", "You are angry", "They should speed up"],
     "Do not flash your headlights to give priority or to show annoyance; others may misunderstand."),
    ("Someone flashes their headlights at you to let you out of a junction. What should you do?", "Make sure it is safe and that the signal was meant for you before you go",
     ["Pull out at once", "Flash your lights back and go", "Sound your horn and go"], "A flash of headlights only means “I am here”."),
    ("A driver behind is tailgating you. What should you do?", "Gradually slow down to increase the gap in front of you",
     ["Brake sharply to warn them", "Speed up", "Wave them past"], "A bigger gap ahead gives you more time to slow down gently."),
    ("When may you sound your horn?", "To warn other road users that you are there", ["To show you are annoyed", "To greet a friend", "To tell someone to hurry"],
     "Never use it aggressively, while stationary (unless a moving vehicle is a danger) or in a built-up area between 11.30 pm and 7 am."),
    ("You are driving and your passenger is talking a lot. What should you do?", "Concentrate on the road and ask them to wait if you need to", ["Turn round to face them", "Speed up to finish the journey", "Turn the music up"],
     "Anything that takes your attention off the road is a distraction."),
    ("What is the danger of eating or drinking while driving?", "It takes your attention and hands away from driving", ["None, if it is cold food", "It makes you too awake", "It is only dangerous on motorways"],
     "Stop somewhere safe to eat or drink."),
    ("You are running late for an appointment. What should you do?", "Accept that you will be late and drive safely", ["Speed to make up time", "Drive closer to the car in front", "Use the hard shoulder"],
     "Plan your journey and allow extra time."),
    ("You see an emergency vehicle with blue lights behind you. What should you do?", "Help it pass safely without breaking the law", ["Speed up to stay ahead", "Brake hard where you are", "Go through a red light"],
     "Look for a safe place to let it through."),
    ("Within how many years of passing your test can your licence be revoked if you get 6 or more penalty points?", "2 years", ["1 year", "5 years", "10 years"],
     "Under the New Drivers Act, 6 or more points within 2 years of passing means you must reapply for a provisional licence and pass both tests again."),
    ("What does a green flashing beacon on a car mean?", "It is a doctor on an emergency call", ["It is a police car", "It is a slow vehicle", "It is a learner driver"],
     "Give way to it if you can do so safely."),
]
ALERT_TF = [
    "using a hand-held phone while driving can give you [6 penalty points and a £200 fine|3 points and a £100 fine|a warning only|1 point]",
    "you may use a hand-held phone while driving to [call 999 or 112 in an emergency when it is unsafe to stop|send a short text|check a map at traffic lights|answer a call in a queue]",
    "on a long journey you should take a break at least every [two hours|five hours|30 minutes|four hours]",
    "a rest break should last at least [15 minutes|5 minutes|2 minutes|1 hour]",
    "if you feel sleepy you should [stop safely, drink caffeine and have a short nap|open the window|turn up the radio|drive faster]",
    "the drink-drive limit in England and Wales is [80 milligrams in 100 millilitres of blood|50 milligrams|20 milligrams|100 milligrams]",
    "the drink-drive limit in Scotland is [50 milligrams in 100 millilitres of blood|80 milligrams|20 milligrams|100 milligrams]",
    "the breath alcohol limit in England and Wales is [35 micrograms in 100 millilitres of breath|22 micrograms|50 micrograms|80 micrograms]",
    "the breath alcohol limit in Scotland is [22 micrograms in 100 millilitres of breath|35 micrograms|50 micrograms|80 micrograms]",
    "the safest amount of alcohol to drink before driving is [none|one unit|one pint|two glasses]",
    "alcohol makes drivers [slower to react and overconfident|more alert|better at judging speed|calmer and safer]",
    "after a heavy night of drinking you [may still be over the limit the next morning|will always be sober after sleep|can sober up with coffee|can drive after a shower]",
    "before taking new medicine and driving you should [check whether it affects driving|take more|drink coffee with it|ignore the label]",
    "flashing your headlights should only be used to [let others know you are there|give way|show you are angry|thank others]",
    "if someone flashes their lights to let you out you should [make sure it is safe first|go at once|flash back|sound your horn]",
    "when someone tailgates you, you should [gradually increase the gap in front of you|brake sharply|speed up|wave them past]",
    "you must not use your horn in a built-up area between [11.30 pm and 7 am|7 am and 11.30 pm|6 pm and 6 am|midnight and noon]",
    "a green flashing beacon on a vehicle means [a doctor on an emergency call|a police car|a slow vehicle|a learner]",
    "a new driver who gets 6 penalty points within 2 years of passing will [have their licence revoked|get a warning|pay a fine only|lose 1 point]",
    "drivers are most likely to feel sleepy [in the early morning and mid-afternoon|at breakfast time only|in the evening rush hour|on short trips]",
    "if another driver makes a mistake you should [stay calm|chase them|sound your horn for a long time|flash your lights]",
    "a hands-free phone is [legal but still distracting|completely safe|always illegal|only for passengers]",
    "if you are running late you should [accept it and drive safely|speed|use the hard shoulder|tailgate]",
]


def breath(R, lv):
    where = R.choice([("England", 35), ("Wales", 35), ("Scotland", 22)])
    reading = R.choice(range(10, 60, 2))
    over = reading > where[1]
    a = "Yes, the limit there is %d micrograms" % where[1] if over else "No, the limit there is %d micrograms" % where[1]
    other = 22 if where[1] == 35 else 35
    w = ["Yes, the limit there is %d micrograms" % other if reading > other else "No, the limit there is %d micrograms" % other,
         "No, there is no limit for breath", "Yes, any alcohol at all is over the limit"]
    if w[0] == a:
        w[0] = "No, the limit there is 50 micrograms"
    return item("A driver in %s gives a breath test reading of %d micrograms of alcohol in 100 millilitres of breath. Is the driver over the legal limit?" % (where[0], reading), a, w,
                "Breath limits: 35 micrograms in England and Wales, 22 micrograms in Scotland. The only safe amount to drink before driving is none.")


def breaks(R, lv):
    hrs = R.choice([1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6])
    stops = R.choice([0, 1, 2, 3])
    need = int(-(-hrs // 2)) - 1 if hrs > 2 else 0
    ok = stops >= need
    a, w = yesno(ok, ["Only if you drink coffee", "Only if you drive at night"])
    return item("Your journey will take %g hours of driving. You plan %d stop%s of at least 15 minutes, evenly spaced. Is this enough rest?" % (hrs, stops, "" if stops == 1 else "s"), a, w,
                "Take a break of at least 15 minutes at least every two hours. A %g-hour drive needs at least %d break%s." % (hrs, need, "" if need == 1 else "s"))


def points(R, lv):
    yrs = R.choice([0.5, 1, 1.5, 2.5, 3, 5])
    pts = R.choice([3, 4, 6, 7, 9])
    rev = yrs < 2 and pts >= 6
    a = "Yes, the licence will be revoked" if rev else "No, the licence will not be revoked for this"
    w = ["No, the licence will not be revoked for this", "Yes, the licence will be revoked", "Only if the driver is over 25", "Only if the points are for speeding"]
    w = [x for x in w if x != a]
    ago = ("%d months" % int(round(yrs * 12))) if yrs < 2 else ("%g years" % yrs)
    return item("A driver passed their test %s ago and now has %d penalty points. Will the licence be revoked under the New Drivers Act?" % (ago, pts), a, w,
                "New drivers who reach 6 or more points within 2 years of passing lose their licence and must pass the theory and practical tests again. "
                "Any driver who reaches 12 points within 3 years can be disqualified.")


PHONE = [("hold your phone to make a call while queuing in traffic", False), ("call 999 in an emergency when it is unsafe to stop", True),
         ("hold your phone to check a text at a red light", False), ("use a phone held in your hand when you are safely parked with the engine off", True),
         ("hold your phone to change the music while driving slowly", False), ("use a sat nav fixed in a holder, setting it before you set off", True),
         ("hold your phone to take a photo of a crash as you drive past", False), ("make a contactless payment with your phone at a drive-through, while stationary", True),
         ("hold your phone to film the view while driving", False), ("pull over safely, stop the engine and then send a text", True)]


def phone(R, lv):
    s, ok = R.choice(PHONE)
    a = "Yes, this is allowed" if ok else "No, this is against the law"
    w = ["No, this is against the law", "Yes, this is allowed", "Only if you are driving under 20 mph", "Only on quiet roads"]
    w = [x for x in w if x != a]
    return item("Are you allowed to %s?" % s, a, w, "It is illegal to hold and use a phone while driving, even when stopped at lights or in a queue, except to call 999 or 112 in an emergency when it is unsafe or impractical to stop.")


# ================================================================ hazards and vulnerable road users
HAZ_QA = [
    ("What does the 2022 hierarchy of road users mean?", "Those who can cause the most harm have the greatest responsibility to reduce danger to others",
     ["Cars always have priority", "Pedestrians must always give way to vehicles", "Lorries have priority on all roads"], "Drivers of large vehicles and cars have more responsibility than cyclists and pedestrians."),
    ("A ball bounces into the road ahead. What should you expect?", "A child may run out after it", ["Nothing; carry on", "A dog will chase it", "Road works ahead"],
     "Slow down and be ready to stop."),
    ("An ice-cream van is parked ahead. Why should you slow down?", "Children may run into the road", ["The van may pull out quickly", "It is the law to stop", "The road may be icy"],
     "Children may be excited and not look for traffic."),
    ("You see a bus stopped at a bus stop ahead. What should you look out for?", "Pedestrians crossing in front of the bus", ["Passengers on the roof", "The bus reversing", "Cyclists on the pavement"],
     "People getting off may step out without looking."),
    ("A cyclist ahead looks over their right shoulder. What may they be about to do?", "Pull out or turn right", ["Stop suddenly", "Get off the bike", "Turn left into a driveway"],
     "Give them plenty of room."),
    ("An elderly person is crossing slowly. What should you do?", "Be patient and give them plenty of time", ["Sound your horn", "Edge forward to hurry them", "Drive round them"],
     "Older people may have poor sight or hearing and may misjudge your speed."),
    ("A pedestrian has a white cane with a red band. What does this mean?", "They are deaf and blind", ["They are blind only", "They are deaf only", "They are a crossing patrol"],
     "A white cane shows the person is blind or partially sighted; a red band means they are also deaf."),
    ("You are following a cyclist on a windy day. What should you expect?", "They may be blown off course", ["They will ride faster", "They will stop", "They will move onto the pavement"],
     "Leave them more room than usual."),
    ("Why should you look carefully for motorcyclists at junctions?", "They are small and easy to miss", ["They always go slowly", "They must give way to you", "They never use lights"],
     "Take extra care and look twice. Think bike!"),
    ("A horse rider ahead raises a hand to signal you to slow down. What should you do?", "Slow down and be ready to stop", ["Sound your horn", "Overtake quickly", "Rev your engine"],
     "Horses can be easily frightened; pass wide and slow when it is safe."),
    ("You see a powered wheelchair or mobility scooter on the road. What should you remember?", "It is slow, with a top speed of 8 mph", ["It can go 30 mph", "It must give way to you", "It is not allowed on roads"],
     "Class 3 invalid carriages may be used on the road with a top speed of 8 mph."),
    ("What does a school crossing patrol mean when they hold up their STOP sign?", "You must stop", ["You should slow down", "Children may cross later", "You may drive round them"],
     "Watch for school crossing patrols near schools."),
    ("Children are walking along a pavement near a school. What should you do?", "Drive slowly and be ready to stop", ["Sound your horn", "Speed up to pass the school", "Flash your lights"],
     "Children may run out suddenly."),
    ("Learner drivers ahead stall at a junction. What should you do?", "Be patient and wait", ["Sound your horn", "Overtake at the junction", "Flash your lights"],
     "Learners may make mistakes; give them time."),
    ("What should you do when you are approaching a bend?", "Slow down before the bend", ["Speed up into the bend", "Brake hard in the bend", "Change gear in the middle of the bend"],
     "Slow down before you reach it, so you can stop within the distance you can see."),
    ("A vehicle in front has its right indicator on but it has not slowed. What should you do?", "Be careful: the signal may have been left on by mistake", ["Overtake on the right", "Sound your horn", "Assume it will turn"],
     "Wait to see what the driver does."),
    ("What should you do if a pedestrian steps out while you are driving at speed?", "Brake firmly and steer to avoid them if it is safe", ["Sound your horn and keep going", "Swerve onto the pavement", "Flash your lights"],
     "Driving at a speed suitable for the road gives you time to react."),
    ("Why should you take care near a stationary bus that is about to move off?", "It may pull out, and pedestrians may cross behind or in front of it", ["It will reverse", "It will turn off its engine", "It has priority on all roads"],
     "Give way to buses signalling to move off when it is safe."),
    ("You are driving past parked cars. What hazard should you look for?", "Doors opening and people stepping out between the cars", ["Cars reversing at high speed", "Animals on the roofs", "Potholes only"],
     "Leave a door’s width if you can, and slow down."),
    ("A motorcyclist is filtering through slow traffic. What should you do?", "Check your mirrors and leave room before changing lanes", ["Move over to block them", "Open your door", "Sound your horn"],
     "Filtering is legal; watch for motorcyclists between lanes."),
    ("When should you be extra careful of cyclists?", "At junctions and roundabouts, and when they are passing parked cars", ["Only at night", "Only on motorways", "Only in summer"],
     "Cyclists may move out to avoid hazards you cannot see."),
    ("What should you do when you see a sign for animals in the road?", "Slow down and be ready to stop", ["Sound your horn", "Speed up", "Switch on full beam"],
     "Farm animals, horses and deer can move into the road without warning."),
]
HAZ_TF = [
    "under the 2022 hierarchy of road users, those who can cause the most harm have [the greatest responsibility|the most priority|no special duty|less responsibility]",
    "a white cane with a red band means the person is [deaf and blind|blind only|deaf only|a guide]",
    "a class 3 mobility scooter has a top speed of [8 mph|4 mph|20 mph|15 mph]",
    "when a ball bounces into the road you should expect [a child to follow it|a dog|nothing|road works]",
    "near a stopped bus you should look out for [pedestrians crossing|passengers on the roof|the bus reversing|horses]",
    "a cyclist who looks over their right shoulder may be about to [move out or turn right|stop|get off|turn left]",
    "on a windy day cyclists and motorcyclists may [be blown off course|ride faster|stop suddenly|use the pavement]",
    "motorcyclists are hard to see because they are [small|always fast|always in groups|never lit]",
    "you should give elderly pedestrians [plenty of time|a warning with your horn|a wave across|a flash of your lights]",
    "when a school crossing patrol holds up a STOP sign you [must stop|should slow down|may go round|should sound your horn]",
    "when a learner driver stalls ahead you should [be patient|sound your horn|overtake|flash your lights]",
    "when passing parked cars you should look out for [opening doors and people stepping out|potholes only|parking wardens only|speed cameras]",
    "filtering by motorcyclists through slow traffic is [legal|always illegal|only for police|only on motorways]",
    "you should slow down [before a bend|in the middle of a bend|after a bend|only on wet bends]",
    "an ice-cream van parked by the road means you should look for [children|ice|road works|buses]",
    "a vehicle signalling right but not slowing may [have left its signal on by mistake|be about to stop|have broken brakes|want you to overtake]",
    "you should be extra careful of cyclists [at junctions and roundabouts|only at night|only in summer|only on motorways]",
    "at night, pedestrians wearing dark clothes are [hard to see|easy to see|not allowed out|always on pavements]",
    "you should not overtake [a school crossing patrol|a parked car|a stopped bus with no one around|a slow tractor with a clear view]",
    "children may run out because they [cannot judge speed and distance well|always look both ways|never play near roads|walk slowly]",
]

CLUES = [("a ball bouncing into the road", "a child running out after it"), ("an ice-cream van parked ahead", "children crossing near the van"),
         ("a bus stopped at a bus stop", "people crossing in front of the bus"), ("a cyclist looking over their right shoulder", "the cyclist moving out or turning right"),
         ("brake lights coming on several cars ahead", "the traffic in front slowing or stopping"), ("a car with someone sitting in it, parked with its engine running", "the car pulling out or a door opening"),
         ("a horse rider with a nervous horse", "the horse moving suddenly"), ("smoke drifting across the road from a field", "poor visibility ahead"),
         ("a school crossing patrol on the pavement", "the patrol stepping out to stop traffic"), ("a delivery van stopped on a bend", "oncoming traffic as you pass the van"),
         ("a pedestrian waiting at the kerb of a side road you are turning into", "the pedestrian stepping out to cross"), ("leaves and mud on a country road", "a slippery surface"),
         ("a junction hidden by a hedge", "a vehicle pulling out"), ("a lorry indicating left at a junction while it moves right", "the lorry swinging out before turning left"),
         ("a group of children at a bus stop", "a child running into the road"), ("a driver ahead looking at a map", "the driver stopping or turning without warning"),
         ("a car stopped at a zebra crossing on the other side of the road", "a pedestrian stepping out from in front of it"),
         ("an elderly pedestrian waiting at a kerb", "the pedestrian crossing slowly"), ("a car door opening ahead", "the door swinging into your path"),
         ("a learner driver approaching a roundabout", "the learner stopping suddenly"), ("a motorcyclist moving between lanes of slow traffic", "the motorcyclist passing close to your car"),
         ("puddles of water on a rural road at night", "spray and a slippery surface"), ("a sign showing a school ahead", "children crossing"),
         ("a bus driver signalling right at a bus stop", "the bus pulling out"), ("a lorry slowing on a narrow road ahead", "the lorry stopping or turning"),
         ("brown leaves on a bend in autumn", "a slippery surface on the bend"), ("a farm gate open beside the road", "animals or a tractor coming out"),
         ("an emergency vehicle’s flashing lights in your mirror", "the need to let it pass"), ("a cyclist riding near the kerb on a windy day", "the cyclist being blown into your path"),
         ("people waiting at a tram stop", "pedestrians crossing to reach the tram"), ("a parked car with its reversing lights on", "the car reversing out"),
         ("a horse rider’s horse turning its head and ears", "the horse being startled"), ("a long queue at traffic lights ahead", "vehicles stopping suddenly")]


def clue(R, lv):
    c, h = R.choice(CLUES)
    if R.random() < 0.6:
        w = near(R, [x[1] for x in CLUES if x[1] != h], h)
        return item("You see %s. What hazard should you be ready for?" % c, cap(h), [cap(x) for x in w],
                    "Looking for clues like %s helps you spot a developing hazard early and slow down." % c)
    w = near(R, [x[0] for x in CLUES if x[0] != c], c)
    return item("Which clue suggests you should be ready for %s?" % h, cap(c), [cap(x) for x in w], "%s can lead to %s." % (cap(c), h))


VUL = [("a cyclist", "Leave at least 1.5 metres when overtaking at up to 30 mph"), ("a horse rider", "Slow to 10 mph or less and pass at least 2 metres away"),
       ("an elderly pedestrian crossing slowly", "Wait patiently until they have finished crossing"), ("a person with a guide dog at the kerb", "Be ready to stop and let them cross"),
       ("a child on the pavement near a school", "Slow down and be ready to stop"), ("a learner driver who has stalled", "Be patient and give them time"),
       ("a mobility scooter on the road", "Slow down and overtake only when it is safe"), ("a motorcyclist filtering past you", "Check your mirrors and do not move across their path"),
       ("a pedestrian walking in the road where there is no pavement", "Pass slowly, leaving at least 2 metres"), ("a group of cyclists riding two abreast", "Wait until you can overtake safely, leaving plenty of room")]


def vulnerable(R, lv):
    who, a = R.choice(VUL)
    w = near(R, [x[1] for x in VUL if x[1] != a], a)
    return item("You are driving and come up behind %s. What should you do?" % who, a, w,
                "Vulnerable road users need extra care: give them time and room, and do not hurry them.")


# ================================================================ vehicle safety, loading and handling
VEH_QA = [
    ("What is the minimum legal tread depth for car tyres?", "1.6 mm across the central three-quarters of the tread, all the way round",
     ["1 mm anywhere on the tyre", "3 mm in the centre only", "0.5 mm across the whole tyre"], "Each tyre must have at least 1.6 mm of tread across the central three-quarters of its width, around the entire circumference."),
    ("When should you check your tyre pressures?", "When the tyres are cold", ["After a long journey", "Only at your MOT", "When the tyres are hot"],
     "Check them at least once a week and before a long journey."),
    ("What can under-inflated tyres cause?", "Poor handling, more fuel used and faster wear", ["Better grip", "Less fuel used", "Shorter stopping distances"],
     "Keep tyres at the pressures in your handbook, and adjust them for heavy loads."),
    ("Your car pulls to one side when you brake. What is the likely cause?", "A fault with the brakes or tyres", ["The car is overloaded at the back", "The engine needs oil", "The headlights are dirty"],
     "Have it checked as soon as possible."),
    ("A warning light for the oil pressure comes on while driving. What should you do?", "Stop as soon as it is safe and check the oil level", ["Keep driving to your destination", "Drive faster", "Turn on the air conditioning"],
     "Driving with low oil pressure can badly damage the engine."),
    ("What does an ABS warning light staying on mean?", "There may be a fault with the anti-lock braking system", ["Your brakes are perfect", "You need more fuel", "Your lights are on"],
     "The normal brakes should still work, but have the system checked."),
    ("How do anti-lock brakes help in an emergency?", "They let you keep steering while braking hard", ["They stop you skidding on ice completely", "They make the car stop in half the distance", "They work without you pressing the pedal"],
     "Keep firm pressure on the pedal; ABS does not replace safe driving."),
    ("What is the main cause of skidding?", "The driver", ["The weather", "The tyres", "Other vehicles"], "Skids are caused by harsh braking, steering or acceleration for the conditions."),
    ("How should you load a roof rack?", "Securely, keeping the load as light as possible", ["With the heaviest items on top", "Loosely so it can move", "As high as possible"],
     "A heavy roof load makes the car less stable; reduce speed and allow for side winds."),
    ("A caravan starts to snake from side to side. What should you do?", "Ease off the accelerator slowly", ["Brake hard", "Steer sharply", "Accelerate to straighten it"],
     "Slow down gently until the snaking stops."),
    ("How should you load a caravan?", "With heavy items low down and over the axle", ["With heavy items at the back", "With heavy items in the roof lockers", "With everything at the front"],
     "Correct noseweight and loading reduce the risk of snaking."),
    ("Who is responsible for making sure children under 14 wear seat belts or child restraints?", "The driver", ["The child", "The parents only", "The other passengers"],
     "Passengers aged 14 or over are responsible for wearing their own seat belts."),
    ("Up to what age or height must children usually use a child car seat?", "Until they are 12 years old or 135 cm tall, whichever comes first",
     ["Until they are 5 years old", "Until they are 10 years old or 120 cm", "Until they are 16 years old"], "There are a few exceptions, for example in taxis or for unexpected necessary journeys."),
    ("Where must you never fit a rear-facing baby seat?", "In a seat with an active front airbag", ["In the back seat", "Behind the driver", "In a car with ABS"],
     "An airbag inflating against a rear-facing seat can seriously injure a baby."),
    ("How can you save fuel when driving?", "Plan ahead, accelerate gently and avoid harsh braking", ["Drive in low gears", "Carry extra weight", "Leave the roof rack on"],
     "Eco-safe driving also reduces emissions and wear."),
    ("Why should you remove an empty roof rack?", "It increases drag and fuel use", ["It is against the law", "It damages the tyres", "It makes the car lower"],
     "Removing unused roof boxes and racks saves fuel."),
    ("What should you do if your headlights do not work properly?", "Have them repaired; you must keep your lights clean and working", ["Use full beam instead", "Drive only in the daytime with them broken", "Use fog lights instead"],
     "All lights must work and be clean, and you must use them when required."),
    ("What does a catalytic converter do?", "It reduces harmful gases in the exhaust", ["It improves engine power", "It saves tyre wear", "It makes the engine quieter only"],
     "Do not let your engine run for long periods when stationary."),
    ("When should you use the air conditioning sparingly?", "When you want to save fuel", ["When it is hot", "When you are tired", "When you are on a motorway"],
     "Air conditioning uses extra fuel."),
    ("You are towing a caravan. What should you fit if your mirrors do not give a clear view behind?", "Extended side mirrors", ["A rear camera only", "A larger rear-view mirror", "Nothing"],
     "You must have a clear view behind when towing."),
    ("What does a brake warning light on the dashboard mean when the handbrake is off?", "There may be a fault in the braking system", ["The brakes are new", "The engine is cold", "The car is being serviced"],
     "Stop and get help if the brakes do not feel right."),
    ("What does excessive play in the steering suggest?", "A steering fault that should be checked", ["The tyres are over-inflated", "The car is low on fuel", "The engine is too hot"],
     "Have it inspected by a qualified mechanic."),
]
VEH_TF = [
    "the minimum legal tread depth for car tyres is [1.6 mm|1 mm|3 mm|2.5 mm]",
    "the tread depth must be at least 1.6 mm across the [central three-quarters of the tyre|outer edges only|centre strip only|whole width at one point]",
    "you should check tyre pressures when the tyres are [cold|hot|wet|new]",
    "under-inflated tyres make the car [use more fuel and handle worse|use less fuel|stop sooner|corner better]",
    "if the oil pressure warning light comes on you should [stop when safe and check the oil|keep driving|drive faster|ignore it]",
    "anti-lock brakes let you [keep steering while braking hard|stop in half the distance|brake without pressing the pedal|drive faster on ice]",
    "the main cause of skidding is [the driver|the weather|the tyres|other drivers]",
    "if a caravan snakes you should [ease off the accelerator slowly|brake hard|steer sharply|accelerate]",
    "heavy items in a caravan should be [low down and over the axle|at the back|in the roof lockers|on the roof]",
    "the driver is responsible for seat belts for passengers aged [under 14|under 18|under 21|over 14]",
    "children must use a child seat until they are [12 years old or 135 cm tall|5 years old|10 years old|150 cm tall]",
    "you must never fit a rear-facing baby seat [in a seat with an active front airbag|in the back|behind the driver|in a car with ABS]",
    "to save fuel you should [accelerate gently and plan ahead|drive in low gears|carry extra weight|leave the roof rack on]",
    "an empty roof rack [increases drag and fuel use|saves fuel|improves handling|is illegal]",
    "a catalytic converter [reduces harmful exhaust gases|increases power|saves tyres|cools the engine]",
    "a heavy load on a roof rack makes a car [less stable|more stable|faster|quieter]",
    "when carrying a heavy load you may need to [increase tyre pressures|lower tyre pressures|remove the spare wheel|turn off the lights]",
    "when towing you must have [a clear view behind|a passenger in the caravan|your hazard lights on|a sign saying “towing”]",
    "if your car pulls to one side when braking, there may be a fault with the [brakes or tyres|radio|lights|wipers]",
    "excessive play in the steering suggests a [steering fault|good service|new car|full tank]",
    "with ABS you should [keep firm pressure on the brake pedal|pump the brakes|let go of the wheel|use the handbrake]",
    "using the air conditioning [uses extra fuel|saves fuel|improves braking|charges the battery]",
]


def tread(R, lv):
    depth = R.choice([0.8, 1.0, 1.2, 1.4, 1.5, 1.6, 1.7, 1.8, 2.0, 2.5, 3.0, 4.0])
    part = R.choice(["across the central three-quarters of the tread, all the way round", "in the centre, but only 1.0 mm on part of the central section",
                     "across the central three-quarters, but with a bald patch in one place"])
    if part.startswith("across the central three-quarters of the tread"):
        ok = depth >= 1.6
        q = "Your tyre has %.1f mm of tread %s. Is it legal?" % (depth, part)
    else:
        ok = False
        q = "Your tyre has %.1f mm of tread %s. Is it legal?" % (depth, part)
    a = "Yes, it is at least 1.6 mm where it must be" if ok else "No, it must have at least 1.6 mm across the central three-quarters all the way round"
    w = ["No, it must have at least 1.6 mm across the central three-quarters all the way round", "Yes, it is at least 1.6 mm where it must be",
         "Yes, the legal minimum is 1 mm", "No, the legal minimum is 3 mm"]
    w = [x for x in w if x != a]
    return item(q, a, w, "The legal minimum for car tyres is 1.6 mm across the central three-quarters of the tread, around the entire circumference. Many experts recommend replacing tyres at 3 mm.")


def child(R, lv):
    age = R.choice([1, 3, 5, 7, 9, 10, 11, 12, 13, 14, 15])
    h = R.choice([100, 115, 125, 130, 134, 136, 140, 150, 160])
    if age <= 3:
        h = R.choice([70, 80, 90, 100])
    seat = age < 12 and h < 135
    resp = "the driver" if age < 14 else "the passenger"
    k = R.randrange(2)
    if k == 0:
        a = "A child car seat (child restraint) suitable for their weight or height" if seat else "An adult seat belt"
        w = ["An adult seat belt", "A child car seat (child restraint) suitable for their weight or height", "No restraint on short journeys", "A lap belt only"]
        w = [x for x in w if x != a]
        return item("A passenger is %d years old and %d cm tall, travelling in a car with child seats available. What should they use?" % (age, h), a, w,
                    "Children must normally use a suitable child restraint until they are 12 years old or 135 cm tall, whichever comes first.")
    a = cap(resp)
    w = [x for x in ["The driver", "The passenger", "The owner of the car", "The parents only"] if x != a]
    return item("A %d-year-old passenger is not wearing a seat belt. Who is legally responsible?" % age, a, w,
                "The driver is responsible for passengers under 14. Passengers aged 14 or over are responsible for themselves.")


LIGHTS = [("the oil pressure warning light", "Stop as soon as it is safe and check the oil"), ("the battery charging warning light", "The battery is not charging; have it checked soon"),
          ("the brake system warning light, with the handbrake off", "There may be a brake fault; stop and get help"),
          ("the ABS warning light", "The anti-lock system may have a fault; normal brakes still work, so have it checked"),
          ("the tyre pressure warning light", "Check your tyre pressures as soon as you can"), ("the engine temperature warning light", "The engine may be overheating; stop safely and let it cool"),
          ("the airbag warning light", "The airbag system may not work; have it checked"), ("the low fuel warning light", "Fill up with fuel soon")]


def dash(R, lv):
    nm, a = R.choice(LIGHTS)
    w = near(R, [x[1] for x in LIGHTS if x[1] != a], a)
    return item("While driving, %s comes on. What does it tell you?" % nm, a, w, "Learn what each warning light means from the vehicle handbook.")


ECO = [("accelerating gently and changing up gears early", True), ("planning ahead so you brake less", True), ("removing an unused roof box", True),
       ("keeping tyres at the right pressure", True), ("switching off the engine in a long stationary queue, where it is safe", True),
       ("carrying heavy items you do not need in the boot", False), ("driving in a low gear at high revs", False), ("using the air conditioning all the time", False),
       ("braking hard and accelerating hard", False), ("driving with under-inflated tyres", False), ("leaving the engine running while you wait", False), ("driving at 70 mph instead of 60 mph", False)]


def eco(R, lv):
    s, good = R.choice(ECO)
    a = "It saves fuel" if good else "It wastes fuel"
    w = ["It wastes fuel" if good else "It saves fuel", "It makes no difference to fuel use", "It only affects diesel cars"]
    return item("Which describes the effect on fuel use of %s?" % s, a, w, "Eco-safe driving means smooth, planned driving that saves fuel and reduces emissions.")


# ================================================================ documents, incidents and emergencies
DOC_QA = [
    ("How old must most cars be before they need their first MOT test in Great Britain?", "3 years old", ["1 year old", "5 years old", "10 years old"],
     "After that the car needs an MOT every year. In Northern Ireland the first MOT is at 4 years."),
    ("What is the minimum insurance you need to drive on public roads?", "Third party insurance", ["Fully comprehensive", "Fire and theft only", "None, if you drive carefully"],
     "Third party covers injury or damage you cause to others. It does not cover your own car."),
    ("Which document shows who is the registered keeper of a vehicle?", "The vehicle registration certificate (V5C)", ["The MOT certificate", "The insurance certificate", "The driving licence"],
     "Tell DVLA if you change your address or sell the vehicle."),
    ("The police ask you to produce your documents and you do not have them with you. How long do you have?", "7 days", ["24 hours", "14 days", "1 month"],
     "Take them to a police station of your choice within 7 days."),
    ("Who must you tell when you change your address?", "DVLA", ["Your MP", "The local council only", "Your MOT garage"], "You must update your driving licence and vehicle registration certificate."),
    ("What must a learner driver display on the car in England, Scotland and Wales?", "L plates on the front and back", ["P plates", "No plates", "R plates"],
     "In Wales learners may use D plates instead. New drivers may choose to use green P plates."),
    ("Who can supervise a learner car driver?", "Someone aged at least 21 who has held a full licence for that type of vehicle for 3 years", ["Anyone with a full licence", "Anyone over 18", "Any other learner"],
     "The supervisor must be fit to drive and must not be over the drink-drive limit."),
    ("What is a SORN?", "A Statutory Off Road Notification for a vehicle kept off public roads", ["A type of insurance", "A parking permit", "A road tax disc"],
     "A vehicle with a SORN must not be driven or parked on a public road."),
    ("You are involved in a collision and injure someone. What must you do?", "Stop and give your details; if you do not, report it to the police as soon as possible and within 24 hours",
     ["Drive away and phone your insurer later", "Report it within 7 days", "Only report it if the police are there"],
     "If anyone is injured you must also produce your insurance certificate."),
    ("You arrive first at a crash where someone is injured. What should you do first?", "Make sure you are safe and warn other traffic", ["Move the injured person immediately", "Give them a drink", "Take photos"],
     "Switch on hazard lights, call the emergency services and do not move injured people unless they are in further danger."),
    ("An injured motorcyclist is lying in the road. What should you NOT do unless it is essential?", "Remove their helmet", ["Keep them warm", "Talk to them calmly", "Call the emergency services"],
     "Removing a helmet can cause serious injury."),
    ("What does DR ABC stand for in first aid?", "Danger, Response, Airway, Breathing, Circulation", ["Drive, Reverse, Accelerate, Brake, Clutch", "Doctor, Rest, Ambulance, Bandage, Care", "Danger, Rescue, Assist, Bring, Call"],
     "Check for danger first, then whether the person responds, then their airway and breathing."),
    ("How should you treat a burn at the scene of a crash?", "Cool it with clean, cool water for at least 10 minutes", ["Burst any blisters", "Put butter on it", "Remove anything stuck to it"],
     "Do not remove anything sticking to the burn."),
    ("How should you give chest compressions to an adult who is not breathing?", "Press down 5 to 6 cm, at a rate of 100 to 120 a minute", ["Press 1 cm, 30 times a minute", "Press 10 cm, 200 times a minute", "Press gently once every 10 seconds"],
     "Give 30 compressions then 2 rescue breaths if you are trained and willing."),
    ("Someone at a crash is bleeding heavily from an arm. What should you do?", "Press firmly on the wound with something clean", ["Give them water", "Raise their legs only", "Leave it to stop on its own"],
     "If nothing is broken, raising the limb can also help."),
    ("Where should you place a warning triangle on an ordinary road after a breakdown?", "At least 45 metres behind your vehicle", ["5 metres behind", "On the roof", "In front of the vehicle"],
     "Do not use a warning triangle on a motorway."),
    ("Your vehicle catches fire. What should you do?", "Get everyone out quickly and call the fire service", ["Open the bonnet to look", "Try to put it out with water", "Stay in the car"],
     "Do not try to tackle a fire yourself if there is any risk; keep well away."),
    ("You break down in a tunnel. What should you do?", "Switch on hazard lights, switch off the engine and call for help from an emergency point",
     ["Walk out through the tunnel in the traffic lane", "Stay in the car with the engine running", "Reverse out of the tunnel"],
     "If your car is on fire and you can drive it, drive it out; if not, get out and go to an emergency exit."),
    ("A vehicle with a hazard warning plate is involved in a crash. What should you do?", "Keep well away and give the emergency services the information on the plate",
     ["Try to read what it carries by getting close", "Move the vehicle", "Wait inside the vehicle"], "Dangerous goods can be harmful."),
    ("When may you use hazard warning lights while moving?", "On a motorway or unrestricted dual carriageway to warn others of a hazard ahead",
     ["When you are lost", "When parking on double yellow lines", "To thank another driver"], "Use them only briefly while moving, and when stationary to warn that you are causing a temporary obstruction."),
    ("How long is a driving licence photocard normally valid for?", "10 years", ["1 year", "5 years", "Life"], "You must renew the photo every 10 years."),
    ("At what age must drivers renew their licence every 3 years?", "70", ["60", "65", "80"], "From 70 you must renew your licence every 3 years."),
]
DOC_TF = [
    "most cars need their first MOT in Great Britain when they are [3 years old|1 year old|5 years old|10 years old]",
    "the minimum insurance needed to drive on public roads is [third party|fully comprehensive|fire and theft|none]",
    "the vehicle registration certificate is called the [V5C|MOT|SORN|D1]",
    "if the police ask for your documents you have [7 days|24 hours|14 days|1 month] to produce them",
    "you must tell [DVLA|your MP|the council only|your garage] when you change your address",
    "a supervisor for a learner must be at least [21|18|25|30] years old",
    "a supervisor for a learner must have held a full licence for [3 years|1 year|5 years|10 years]",
    "a vehicle with a SORN must not be [driven or parked on a public road|kept in a garage|sold|insured]",
    "if you do not exchange details after a collision you must report it to the police within [24 hours|7 days|48 hours|1 week]",
    "at the scene of a crash you should first [make sure you are safe and warn traffic|move the injured|take photos|give drinks]",
    "you should not remove a motorcyclist’s helmet [unless it is essential|after 5 minutes|if they ask|at night]",
    "DR ABC stands for Danger, Response, Airway, Breathing and [Circulation|Calm|Care|Call]",
    "a burn should be cooled with clean cool water for at least [10 minutes|1 minute|30 seconds|1 hour]",
    "chest compressions on an adult should be [5 to 6 cm deep|1 cm deep|10 cm deep|2 cm deep]",
    "chest compressions should be given at a rate of [100 to 120 a minute|30 a minute|200 a minute|60 a minute]",
    "on an ordinary road a warning triangle should be at least [45 metres|5 metres|100 metres|10 metres] behind your vehicle",
    "you should not use a warning triangle [on a motorway|on a country road|at night|in a town]",
    "if your car catches fire you should [get everyone out and call the fire service|open the bonnet|stay inside|drive faster]",
    "if you break down in a tunnel you should [switch on hazard lights and switch off the engine|reverse out|walk out in the lane|keep the engine running]",
    "you may use hazard lights while moving on a motorway to [warn of a hazard ahead|say thank you|show you are lost|park on yellow lines]",
    "a photocard driving licence must be renewed every [10 years|5 years|1 year|20 years]",
    "drivers aged 70 and over must renew their licence every [3 years|year|5 years|10 years]",
    "in Wales learner drivers may display [D plates|P plates|R plates|N plates] instead of L plates",
    "third party insurance covers [damage and injury you cause to others|damage to your own car|theft of your car|your own injuries]",
]


def mot(R, lv):
    age = R.choice([1, 2, 2.5, 3, 3.5, 4, 5, 7, 10])
    need = age >= 3
    a = "Yes, it needs a valid MOT certificate" if need else "No, it is not yet old enough to need one"
    w = ["No, it is not yet old enough to need one", "Yes, it needs a valid MOT certificate", "Only if it has had a crash", "Only if you drive on motorways"]
    w = [x for x in w if x != a]
    return item("Your car is %g year%s old and is used on the roads in England. Does it need an MOT?" % (age, "" if age == 1 else "s"), a, w,
                "In Great Britain most cars need their first MOT when they are 3 years old and then every year.")


INC = [("no one is hurt and you swap names, addresses and insurance details with the other driver", "You do not need to report it to the police"),
       ("someone is injured and you show your insurance certificate at the scene", "You must still report it if anyone asks for details you could not give"),
       ("you hit a parked car and cannot find the owner", "Report it to the police as soon as possible and within 24 hours"),
       ("you hit a dog and its owner is not there", "Report it to the police as soon as possible and within 24 hours"),
       ("someone is injured and you could not show your insurance certificate", "Report it to the police and produce your insurance within 7 days"),
       ("you damage a wall beside the road and the owner is not there", "Report it to the police as soon as possible and within 24 hours")]


def incident(R, lv):
    s, a = R.choice(INC)
    w = near(R, list(dict.fromkeys(x[1] for x in INC if x[1] != a)) + ["Drive on; minor crashes need no action", "Report it only to your insurer within a month"], a)
    return item("You are involved in a collision on a road: %s. What is the rule?" % s, a, w,
                "Stop, and give your name, address and registration to anyone with reasonable grounds. If you cannot, report it to the police as soon as possible and within 24 hours.")


SUPER = [(18, 1), (20, 3), (21, 2), (21, 3), (22, 5), (25, 10), (30, 1), (35, 3), (40, 20), (19, 2), (24, 2), (21, 4)]


def supervisor(R, lv):
    age, yrs = R.choice(SUPER)
    ok = age >= 21 and yrs >= 3
    a = "Yes" if ok else "No"
    w = ["No" if ok else "Yes", "Only on motorways", "Only in daylight"]
    return item("Your friend is %d years old and has held a full car licence for %d year%s. May they supervise you as a learner driver?" % (age, yrs, "" if yrs == 1 else "s"), a, w,
                "A supervisor must be at least 21 and have held a full licence for that type of vehicle for at least 3 years.")


FIRST = [("check for danger to yourself and others", 0), ("check whether the person responds", 1), ("check their airway is open", 2),
         ("check that they are breathing normally", 3), ("check for heavy bleeding and circulation", 4)]


def drabc(R, lv):
    i = R.randrange(4)
    a = cap(FIRST[i + 1][0])
    w = [cap(x[0]) for j, x in enumerate(FIRST) if j != i + 1]
    R.shuffle(w)
    return item("At a crash scene you have just done this: “%s”. Following DR ABC, what comes next?" % FIRST[i][0], a, w[:3],
                "DR ABC: Danger, Response, Airway, Breathing, Circulation.")


# ---------------------------------------------------------------- more scenario makers
def blood(R, lv):
    where = R.choice([("England", 80), ("Wales", 80), ("Scotland", 50)])
    v = R.choice(range(20, 125, 5))
    over = v > where[1]
    a = "Yes, the limit there is %d milligrams" % where[1] if over else "No, the limit there is %d milligrams" % where[1]
    other = 50 if where[1] == 80 else 80
    w = ["Yes, the limit there is %d milligrams" % other if v > other else "No, the limit there is %d milligrams" % other,
         "No, there is no blood limit, only a breath limit", "Yes, any alcohol at all is over the limit"]
    return item("A driver in %s has %d milligrams of alcohol in 100 millilitres of blood. Is the driver over the legal limit?" % (where[0], v), a, w,
                "Blood limits: 80 mg per 100 ml in England, Wales and Northern Ireland; 50 mg in Scotland. Even below the limit, alcohol affects your driving.")


def drink_react(R, lv):
    v = R.choice(range(20, 75, 5))
    t0 = R.choice([0.7, 0.8, 1.0])
    t1 = round(t0 + R.choice([0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0]), 1)
    mps = int(round(v * 0.447))
    extra = int(round(mps * (t1 - t0)))
    if extra < 2:
        return None
    a = "About %d metres further" % extra
    cand = [int(round(mps * x)) for x in (t1, t0, (t1 - t0) * 2, (t1 - t0) / 2.0)]
    w = []
    for x in cand:
        if x != extra and x > 0 and "About %d metres further" % x not in w:
            w.append("About %d metres further" % x)
    if len(w) < 3:
        return None
    cause = R.choice(["drinking alcohol", "taking a drug that causes drowsiness", "being very tired", "using a hands-free phone"])
    return item("At %d mph a car travels about %d metres each second. %s slows a driver’s reaction time from %g to %g seconds. How much further does the car travel before the driver starts to brake?" % (
        v, mps, cap(cause), t0, t1), a, w[:3], "(%g − %g) × %d ≈ %d metres further, before braking even begins." % (t1, t0, mps, extra))


def points2(R, lv):
    yrs = R.choice([0.25, 0.5, 1, 1.5, 1.75, 2.5, 3, 4, 6, 10])
    pts = R.choice([3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13])
    if pts >= 12:
        a = "The driver can be disqualified for reaching 12 points"
    elif yrs < 2 and pts >= 6:
        a = "The licence is revoked and both tests must be passed again"
    else:
        a = "No ban or revocation for points alone yet"
    w = [x for x in ["The driver can be disqualified for reaching 12 points", "The licence is revoked and both tests must be passed again",
                     "No ban or revocation for points alone yet", "The points are removed after a warning letter"] if x != a]
    ago = ("%d months" % int(round(yrs * 12))) if yrs < 2 else ("%g years" % yrs)
    return item("A driver passed their test %s ago and now has %d penalty points from the last 3 years. What happens?" % (ago, pts), a, w,
                "New drivers who get 6 or more points within 2 years of passing have their licence revoked. Any driver who gets 12 or more points within 3 years can be disqualified.")


def breaks2(R, lv):
    hrs = R.choice([x / 4.0 for x in range(5, 33)])
    stops = R.choice([0, 1, 2, 3, 4])
    need = 0 if hrs <= 2 else int(-(-hrs // 2)) - 1
    ok = stops >= need
    a = "Yes" if ok else "No, you need at least %d" % need
    w = ["Yes", "No, you need at least %d" % (need + 1), "No, you need at least %d" % max(need - 1, 1), "No, you need at least %d" % (need + 2)]
    w = [x for x in dict.fromkeys(w) if x != a][:3]
    if len(w) < 3:
        return None
    return item("A drive will take %g hours. You plan %d evenly spaced rest break%s of 15 minutes. Is that enough?" % (hrs, stops, "" if stops == 1 else "s"), a, w,
                "Take a break of at least 15 minutes at least every two hours, so %g hours of driving needs at least %d break%s." % (hrs, need, "" if need == 1 else "s"))


SD = {20: 12, 30: 23, 40: 36, 50: 53, 60: 73, 70: 96}


def can_stop(R, lv):
    v = R.choice(list(SD))
    road = R.choice([("dry", 1), ("wet", 2)])
    need = SD[v] * road[1]
    d = R.choice(range(10, 200, 5))
    what = R.choice(["a child runs out from behind a parked van", "a cyclist falls off in front of you", "you see stopped traffic around a bend",
                     "a dog runs into the road", "a car pulls out of a hidden driveway", "a pedestrian steps out without looking"])
    ok = need <= d
    a = "Yes, about %d metres is needed" % need if ok else "No, about %d metres is needed" % need
    w = []
    for x in (SD[v], SD[v] * 2, need // 2, need + 20):
        if x != need:
            w.append(("Yes, about %d metres is needed" % x) if x <= d else ("No, about %d metres is needed" % x))
    w = [x for x in dict.fromkeys(w) if x != a][:3]
    if len(w) < 3:
        return None
    return item("You are driving at %d mph on a %s road when %s, %d metres ahead. Using the typical stopping distances, could you stop in time?" % (v, road[0], what, d), a, w,
                "The typical stopping distance at %d mph is %d metres on a dry road and at least double on a wet road. Slow down where hazards may appear." % (v, SD[v]))


def tread2(R, lv):
    d = R.choice([x / 10.0 for x in range(5, 51)])
    ok = d >= 1.6
    a = "Yes, it is legal" if ok else "No, it is below the legal minimum"
    w = ["No, it is below the legal minimum", "Yes, it is legal", "Yes, but only for driving in summer", "No, the minimum is 3 mm"]
    w = [x for x in w if x != a]
    vehicle = R.choice(["your car", "your passenger car", "your small van based on a car"])
    return item("The tread on a tyre of %s is %.1f mm deep across the central three-quarters, all the way round. Is it legal?" % (vehicle, d), a, w,
                "The legal minimum for car tyres is 1.6 mm across the central three-quarters of the tread, around the entire circumference.")


def towing(R, lv):
    tr = R.choice(range(500, 4100, 250))
    cap_ = R.choice([1200, 1500, 1800, 2000, 2500, 3000, 3500])
    ok = tr <= 3500 and tr <= cap_
    if ok:
        a = "Yes, as long as the car can legally tow it"
        why = "With a car (category B) licence you can tow a trailer up to 3,500 kg maximum authorised mass, within your car’s own towing limit."
    elif tr > 3500:
        a = "No, it is over 3,500 kg"
        why = "A car licence lets you tow trailers up to 3,500 kg maximum authorised mass; heavier trailers need a different licence."
    else:
        a = "No, it is over the car’s towing limit"
        why = "The trailer must not be heavier than the towing limit for your car, shown in the handbook or on its plate."
    w = [x for x in ["Yes, as long as the car can legally tow it", "No, it is over 3,500 kg", "No, it is over the car’s towing limit", "No, car licences cannot tow anything"] if x != a]
    return item("You have a full car licence. Your car’s towing limit is %s kg and the trailer’s maximum authorised mass is %s kg. May you tow it?" % ("{:,}".format(cap_), "{:,}".format(tr)), a, w, why)


def mot2(R, lv):
    age = R.choice([0.5, 1, 1.5, 2, 2.5, 2.75, 3, 3.25, 3.5, 4, 4.5, 5, 6, 8, 12])
    where = R.choice(["England", "Scotland", "Wales", "Northern Ireland"])
    first = 4 if where == "Northern Ireland" else 3
    need = age >= first
    a = "Yes, it needs a valid MOT certificate" if need else "No, it is not yet old enough to need one"
    w = ["No, it is not yet old enough to need one", "Yes, it needs a valid MOT certificate", "Only if it has had a crash", "Only if it is used on motorways"]
    w = [x for x in w if x != a]
    return item("Your car is %g year%s old and is used in %s. Does it need an MOT?" % (age, "" if age == 1 else "s", where), a, w,
                "Cars need their first MOT at 3 years old in England, Scotland and Wales, and at 4 years old in Northern Ireland, then every year.")


def supervisor2(R, lv):
    age = R.choice(range(18, 76))
    yrs = R.choice([0, 1, 2, 3, 4, 5, 8, 10, 20, 30])
    if yrs > age - 17:
        return None
    ok = age >= 21 and yrs >= 3
    a = "Yes" if ok else ("No, they must be at least 21" if age < 21 else "No, they must have held a full licence for 3 years")
    w = [x for x in ["Yes", "No, they must be at least 21", "No, they must have held a full licence for 3 years", "No, they must be at least 25"] if x != a]
    return item("Someone aged %d has held a full car licence for %d year%s. May they supervise a learner car driver?" % (age, yrs, "" if yrs == 1 else "s"), a, w,
                "A supervisor must be at least 21 and must have held a full licence for that type of vehicle for at least 3 years.")


def renew(R, lv):
    age = R.choice(range(60, 90))
    yrs = R.choice([1, 2, 3, 4, 5, 8, 9, 10, 11])
    if age >= 70:
        need = yrs >= 3
        why = "From age 70 you must renew your licence every 3 years."
    else:
        need = yrs >= 10
        why = "Before 70, the photocard must be renewed every 10 years."
    a = "Yes, it is due for renewal" if need else "No, not yet"
    w = ["No, not yet", "Yes, it is due for renewal", "Only if you have had points", "Only if you drive on motorways"]
    w = [x for x in w if x != a]
    return item("A driver is %d years old. Their licence was last renewed %d year%s ago. Is it due for renewal?" % (age, yrs, "" if yrs == 1 else "s"), a, w, why)


def triangle(R, lv):
    road = R.choice(["a country road", "a road in town", "a dual carriageway", "a motorway"])
    m = R.choice([5, 10, 15, 20, 30, 40, 45, 50, 60, 80])
    if road == "a motorway":
        a = "Do not use a warning triangle on a motorway"
    else:
        a = "Yes" if m >= 45 else "No, it should be at least 45 metres behind"
    w = [x for x in ["Yes", "No, it should be at least 45 metres behind", "Do not use a warning triangle on a motorway", "No, it should be on the roof of the car"] if x != a]
    return item("You break down on %s and place a warning triangle %d metres behind your car. Is this right?" % (road, m), a, w,
                "Put a warning triangle at least 45 metres behind a broken-down vehicle on the same side of the road, but never use one on a motorway.")


INS = [("third party only", {"you damage another car": True, "your car is stolen": False, "your car catches fire": False, "you damage your own car in a crash": False}),
       ("third party, fire and theft", {"you damage another car": True, "your car is stolen": True, "your car catches fire": True, "you damage your own car in a crash": False}),
       ("comprehensive", {"you damage another car": True, "your car is stolen": True, "your car catches fire": True, "you damage your own car in a crash": True})]


def insurance(R, lv):
    pol, cov = R.choice(INS)
    ev = R.choice(list(cov))
    a = "Yes, it covers this" if cov[ev] else "No, it does not cover this"
    w = ["No, it does not cover this", "Yes, it covers this", "Only if the police are called", "Only if it happens at night"]
    w = [x for x in w if x != a]
    return item("You have %s insurance and %s. Does your policy cover this?" % (pol, ev), a, w,
                "Third party covers damage and injury you cause to others; fire and theft adds your car being stolen or burnt; comprehensive also covers damage to your own car.")


def cpr(R, lv):
    k = R.randrange(2)
    if k == 0:
        r = R.choice([40, 60, 80, 90, 100, 110, 120, 130, 150, 180])
        ok = 100 <= r <= 120
        a = "Yes, it is between 100 and 120 a minute" if ok else ("No, it is too slow" if r < 100 else "No, it is too fast")
        w = [x for x in ["Yes, it is between 100 and 120 a minute", "No, it is too slow", "No, it is too fast", "No, you should press once every 10 seconds"] if x != a]
        return item("You give chest compressions to an adult at %d compressions a minute. Is this the right rate?" % r, a, w,
                    "Press down 5 to 6 cm in the centre of the chest at a rate of 100 to 120 a minute.")
    d = R.choice([1, 2, 3, 4, 5, 5.5, 6, 7, 8, 10])
    ok = 5 <= d <= 6
    a = "Yes, it is 5 to 6 cm" if ok else ("No, it is too shallow" if d < 5 else "No, it is too deep")
    w = [x for x in ["Yes, it is 5 to 6 cm", "No, it is too shallow", "No, it is too deep", "No, you should not press at all"] if x != a]
    return item("You press the chest of an adult casualty down %g cm with each compression. Is this right?" % d, a, w,
                "For an adult, press down 5 to 6 cm. Use one hand for a small child.")


def sight(R, lv):
    v = R.choice(list(SD))
    road = R.choice([("dry", 1), ("wet", 2)])
    need = SD[v] * road[1]
    d = R.choice(range(15, 200, 5))
    where = R.choice(["around a sharp bend", "over the brow of a hill", "along a narrow lane with high hedges", "into a dark unlit road with dipped headlights"])
    ok = need <= d
    a = "Yes, you could stop within the distance you can see" if ok else "No, you should slow down so you can stop within the distance you can see"
    w = ["No, you should slow down so you can stop within the distance you can see", "Yes, you could stop within the distance you can see",
         "Yes, if you sound your horn", "Yes, if you keep to the middle of the road"]
    w = [x for x in w if x != a]
    return item("You can see %d metres ahead %s. You are driving at %d mph on a %s road. Is your speed safe?" % (d, where, v, road[0]), a, w,
                "You should always be able to stop well within the distance you can see to be clear. At %d mph the typical stopping distance is about %d metres on a %s road." % (v, need, road[0]))


def roof(R, lv):
    lim = R.choice([50, 60, 70, 75, 80, 90, 100])
    box = R.choice([10, 12, 15, 18, 20])
    load = R.choice(range(20, 100, 5))
    tot = box + load
    ok = tot <= lim
    a = "Yes, the total is %d kg" % tot if ok else "No, the total is %d kg" % tot
    w = ["Yes, the total is %d kg" % load if load <= lim else "No, the total is %d kg" % load,
         ("Yes, the total is %d kg" % (tot + 10)) if tot + 10 <= lim else ("No, the total is %d kg" % (tot + 10)),
         ("Yes, the total is %d kg" % (tot - 5)) if tot - 5 <= lim else ("No, the total is %d kg" % (tot - 5))]
    w = [x for x in dict.fromkeys(w) if x != a]
    if len(w) < 3:
        w.append("Yes, roof loads have no limit")
    return item("Your car’s maximum roof load is %d kg. Your roof box weighs %d kg and you put %d kg of luggage in it. Are you within the limit?" % (lim, box, load), a, w[:3],
                "The roof load limit includes the rack or box itself: %d + %d = %d kg. Heavy roof loads make the car less stable, so drive more gently." % (box, load, tot))


def nose(R, lv):
    lim = R.choice([50, 60, 75, 80, 90, 100])
    m = R.choice(range(30, 130, 5))
    ok = m <= lim
    a = "Yes, it is within the car’s limit" if ok else "No, it is above the car’s limit"
    w = ["No, it is above the car’s limit", "Yes, it is within the car’s limit", "Yes, noseweight does not matter", "No, it must be zero"]
    w = [x for x in w if x != a]
    return item("Your car’s maximum noseweight (the downward weight on the tow ball) is %d kg. The caravan’s noseweight is %d kg. Is it acceptable?" % (lim, m), a, w,
                "Keep the noseweight within the car’s and the tow bar’s limits. Too little or too much can make the outfit unstable.")


UNITS = [
    U("alertness-and-attitude", 1, "Alertness and Attitude: Phones, Tiredness, Alcohol and Drugs", "Alertness and Attitude",
      "Driving theory test practice on concentration, mobile phones, tiredness, alcohol and drug limits, attitude to other road users and penalty points for new drivers.",
      "No phone in your hand, ever", "Mobile phones and distractions, rest breaks, the drink-drive limits, medicines and drugs, using the horn and headlights, and penalty points.",
      "Alertness, attitude, distractions, alcohol, drugs and penalty points",
      ["It is illegal to <b>hold a phone</b> while driving, even when stopped in traffic: <b>6 points and £200</b>. New drivers lose their licence at 6 points within 2 years.",
       "Take a break of at least <b>15 minutes every two hours</b>. If you feel sleepy, stop, have caffeine and a short nap.",
       "Drink-drive limit: <b>35 micrograms</b> per 100 ml of breath in England and Wales, <b>22</b> in Scotland. The only safe amount is <b>none</b>."],
      [("A driver passed their test 18 months ago and gets 6 points for using a phone. What happens?", ["6 or more points within 2 years of passing", "New Drivers Act"], "The licence is revoked")],
      ["Thinking it is fine to use a phone at red lights or in queues.", "Trying to cure tiredness with fresh air or loud music.", "Flashing headlights to give way to others."],
      [("Can I use my phone as a sat nav?", "Yes, if it is in a holder and you do not hold or touch it while driving. Set your route before you set off."),
       ("How long does alcohol take to leave the body?", "It depends on the person and the amount; there is no quick way to sober up. You may still be over the limit the morning after.")],
      dict(qa=ALERT_QA, tf=ALERT_TF, topic="alertness and attitude"),
      [(16, breath), (16, blood), (14, breaks2), (18, points2), (10, phone), (20, drink_react)]),
    U("hazard-awareness-and-vulnerable-road-users", 2, "Hazard Awareness and Vulnerable Road Users", "Hazards and Vulnerable Road Users",
      "Driving theory test practice on spotting hazards and on pedestrians, children, older people, cyclists, motorcyclists and horse riders under the 2022 Highway Code.",
      "Spot the clue, then slow down", "Clues to developing hazards, the hierarchy of road users, children, older and disabled people, cyclists, motorcyclists and horses.",
      "Hazard awareness and care for vulnerable road users",
      ["Look for <b>clues</b>: a ball in the road, a bus at a stop, a cyclist looking back. Each one warns you of a hazard that may develop.",
       "Under the <b>hierarchy of road users</b>, those who can cause the greatest harm have the greatest responsibility.",
       "Pass cyclists with at least <b>1.5 m</b>, horses with at least <b>2 m</b> at 10 mph or less. A white cane with a red band means <b>deaf and blind</b>."],
      [("You see a ball bounce into the road from behind parked cars. What is the developing hazard?", ["Children play with balls", "A child may run after it"], "A child running into the road")],
      ["Hurrying elderly pedestrians.", "Not looking twice for motorcyclists at junctions.", "Sounding the horn at horses."],
      [("What is the hazard perception test?", "It is the second part of the theory test: you watch video clips and click when you see a developing hazard. These questions train the same skill of spotting clues."),
       ("How much room should I give cyclists?", "At least 1.5 metres at speeds up to 30 mph, and more at higher speeds.")],
      dict(qa=HAZ_QA, tf=HAZ_TF, topic="hazards and vulnerable road users"),
      [(20, clue), (12, vulnerable), (18, can_stop), (14, sight)]),
    U("vehicle-safety-loading-and-handling", 3, "Vehicle Safety, Loading, Towing and Eco-Driving", "Vehicle Safety and Loading",
      "Driving theory test practice on tyres, brakes, warning lights, seat belts and child seats, loading, towing caravans and saving fuel, with 1000 questions.",
      "1.6 mm tread, children to 12 or 135 cm", "Tyre tread and pressures, brakes and ABS, warning lights, seat belts and child seats, roof racks, caravans and eco-safe driving.",
      "Vehicle safety, loading, towing and eco-safe driving",
      ["Tyres need at least <b>1.6 mm</b> of tread across the central three-quarters, all the way round. Check pressures when the tyres are <b>cold</b>.",
       "The <b>driver</b> is responsible for passengers <b>under 14</b>. Children use a child seat until <b>12 years old or 135 cm</b>, whichever comes first.",
       "Load a caravan with heavy items <b>low and over the axle</b>. If it snakes, <b>ease off the accelerator</b> slowly."],
      [("A child is 11 years old and 138 cm tall. Do they need a child seat?", ["Child seats until 12 years or 135 cm", "Whichever comes first"], "No, they have reached 135 cm")],
      ["Checking tyre pressures straight after a long drive.", "Braking hard when a caravan snakes.", "Fitting a rear-facing baby seat in front of an active airbag."],
      [("Is 1.6 mm tread really safe?", "It is the legal minimum. Stopping distances in the wet grow as tread wears, so many people replace tyres at about 3 mm."),
       ("Who is responsible if an adult passenger does not wear a seat belt?", "Passengers aged 14 and over are responsible for themselves and can be fined.")],
      dict(qa=VEH_QA, tf=VEH_TF, topic="vehicle safety and loading"),
      [(10, tread), (14, tread2), (20, child), (10, dash), (10, eco), (18, towing), (16, roof), (14, nose)]),
    U("documents-incidents-and-emergencies", 4, "Documents, Incidents, First Aid and Emergencies", "Documents and Incidents",
      "Driving theory test practice on licences, MOT, insurance and the V5C, learner rules, reporting collisions, first aid, breakdowns, fires and tunnels.",
      "Stop, give details, report within 24 hours", "MOT and insurance, the V5C and SORN, learner rules, what to do after a collision, DR ABC first aid, breakdowns, fires and tunnels.",
      "Documents and rules for drivers, and what to do in incidents and emergencies",
      ["Most cars need an <b>MOT at 3 years</b> and every year after. You need at least <b>third party</b> insurance.",
       "After a collision, <b>stop and give your details</b>. If you cannot, report it to the police <b>within 24 hours</b>.",
       "First aid: <b>DR ABC</b>. Do not move casualties or remove a motorcyclist’s helmet unless it is essential. Cool burns for <b>at least 10 minutes</b>."],
      [("Your friend is 22 and has held a full licence for 2 years. Can they supervise you?", ["Supervisors must be 21 or over", "and have held a full licence for 3 years"], "No, they need 3 years")],
      ["Thinking a supervisor only needs to be 18.", "Placing a warning triangle on a motorway.", "Removing an injured motorcyclist’s helmet."],
      [("Do I need to carry my documents when I drive?", "No, but if the police ask, you must produce them at a police station within 7 days."),
       ("What happens if I drive without insurance?", "It is a serious offence: you can get 6 to 8 penalty points, an unlimited fine and be disqualified, and the vehicle can be seized.")],
      dict(qa=DOC_QA, tf=DOC_TF, topic="documents and incidents"),
      [(14, mot2), (10, incident), (12, supervisor2), (8, drabc), (10, renew), (12, triangle), (8, insurance), (8, cpr)]),
]
