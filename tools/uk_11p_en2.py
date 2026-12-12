# -*- coding: utf-8 -*-
"""11+ English (2): homophones and confused words, prefixes and suffixes, figurative language (1000 questions each)."""
from sci_common import lesson
import uk_11p_lex as L
from uk_11p_en import mcq, NAMES, he, his, cap

# ============================================================ 1. homophones and confused words
# word: (meaning, [sentence frames with ____])
HOM = [
    {"there": ("a place", ["Put the box over ____ by the door.", "Is ____ any milk left?", "{N} has never been ____ before."]),
     "their": ("belonging to them", ["The twins left ____ coats on the bus.", "The players cheered for ____ coach.", "The birds fed ____ chicks."]),
     "they're": ("they are", ["____ going to the beach on Saturday.", "Ask the boys if ____ hungry.", "I think ____ lost."])},
    {"to": ("towards, or part of a verb", ["{N} walked ____ the shop.", "We want ____ win the cup.", "Give the letter ____ Grandma."]),
     "too": ("as well, or more than enough", ["This soup is ____ hot to eat.", "Can I come ____?", "{N} ate ____ many sweets."]),
     "two": ("the number 2", ["{N} has ____ older sisters.", "The film lasted ____ hours.", "I bought ____ tickets."])},
    {"your": ("belonging to you", ["Is this ____ pencil case?", "Don't forget ____ swimming kit.", "Wash ____ hands before tea."]),
     "you're": ("you are", ["____ the fastest runner in the class.", "Tell me when ____ ready.", "I hope ____ feeling better."])},
    {"where": ("which place", ["____ did you put my keys?", "This is the house ____ {N} lives.", "Nobody knew ____ the cat had gone."]),
     "were": ("past of are", ["We ____ late for school.", "The shops ____ closed on Sunday.", "You ____ right about the weather."]),
     "wear": ("to have clothes on", ["You must ____ a helmet on your bike.", "What will {N} ____ to the party?", "I ____ my school jumper every day."])},
    {"hear": ("to listen", ["Can you ____ the birds singing?", "Speak up – I can't ____ you.", "{N} could ____ thunder far away."]),
     "here": ("this place", ["Come over ____ and sit down.", "{N} has lived ____ for six years.", "Your shoes are ____ by the door."])},
    {"knew": ("past of know", ["{N} ____ the answer straight away.", "I ____ it would rain today.", "Nobody ____ where the key was."]),
     "new": ("not old", ["{N} has a ____ pair of trainers.", "We moved to a ____ school.", "Is that a ____ book?"])},
    {"right": ("correct, or the opposite of left", ["Turn ____ at the post office.", "You got every answer ____!", "{N} writes with {his} ____ hand."]),
     "write": ("to put words on paper", ["Please ____ your name at the top.", "{N} likes to ____ stories.", "I will ____ a letter to my pen pal."])},
    {"which": ("what one", ["____ coat is yours?", "I can't decide ____ cake to choose.", "The book, ____ was old, fell apart."]),
     "witch": ("a woman with magic powers in stories", ["The ____ flew away on her broomstick.", "In the story, a ____ lived in the forest.", "{N} dressed up as a ____ for the party."])},
    {"weather": ("rain, sun, wind and so on", ["The ____ was sunny all week.", "We checked the ____ before the walk.", "Bad ____ stopped the match."]),
     "whether": ("if", ["I don't know ____ {N} is coming.", "Ask ____ we can stay up late.", "We will go ____ it rains or not."])},
    {"piece": ("a part of something", ["Can I have a ____ of cake?", "{N} found the last ____ of the jigsaw.", "Write it on a ____ of paper."]),
     "peace": ("quiet and calm, or no war", ["The two countries signed a ____ treaty.", "I just want some ____ and quiet.", "The garden was full of ____."])},
    {"threw": ("past of throw", ["{N} ____ the ball to the dog.", "Someone ____ a stone into the pond.", "The baby ____ her toy on the floor."]),
     "through": ("in one side and out of the other", ["We walked ____ the dark woods.", "The train went ____ a tunnel.", "{N} looked ____ the window."])},
    {"allowed": ("let someone do something", ["We are not ____ to run in the corridor.", "{N} was ____ to stay up late.", "Dogs are not ____ in the shop."]),
     "aloud": ("out loud", ["{N} read the poem ____ to the class.", "Please don't think ____!", "She laughed ____ at the joke."])},
    {"accept": ("to take or agree to", ["Please ____ this small gift.", "{N} would not ____ the prize.", "Do you ____ cards in this shop?"]),
     "except": ("apart from", ["Everyone came ____ {N}.", "The shop is open every day ____ Monday.", "I like all fruit ____ bananas."])},
    {"affect": ("a verb: to change something", ["Will the rain ____ the match?", "Lack of sleep can ____ your mood.", "The noise did not ____ {N}."]),
     "effect": ("a noun: a result", ["The medicine had a good ____.", "What ____ did the storm have?", "The film used amazing special ____s."])},
    {"practice": ("a noun: training", ["Football ____ is on Tuesday.", "{N} needs more piano ____.", "We have choir ____ after school."]),
     "practise": ("a verb: to train", ["You must ____ your spellings.", "{N} likes to ____ the violin every day.", "Let's ____ our lines for the play."])},
    {"advice": ("a noun: a suggestion", ["Can you give me some ____?", "{N} followed the doctor's ____.", "My best ____ is to start early."]),
     "advise": ("a verb: to suggest", ["I would ____ you to bring a coat.", "The coach will ____ us what to do.", "Doctors ____ people to eat fruit."])},
    {"lose": ("to not have something any more", ["Don't ____ your ticket!", "Did our team ____ the match?", "{N} always seems to ____ {his} gloves."]),
     "loose": ("not tight", ["My tooth is ____!", "The dog got ____ and ran off.", "{N} wore a ____ T-shirt."])},
    {"quiet": ("making little noise", ["Please be ____ in the library.", "The house was very ____ at night.", "{N} is a ____ boy." if False else "{N} spoke in a ____ voice."]),
     "quite": ("fairly, or completely", ["The test was ____ easy.", "I'm not ____ ready yet.", "{N} was ____ tired after the walk."])},
    {"then": ("next, or at that time", ["We had tea and ____ watched a film.", "If you're cold, ____ put a coat on.", "Back ____, there were no phones."]),
     "than": ("used to compare", ["{N} is taller ____ me.", "A whale is bigger ____ a shark.", "I'd rather walk ____ take the bus."])},
    {"past": ("gone by, or beyond", ["We walked ____ the old church.", "It is ten ____ four.", "In the ____, people used candles."]),
     "passed": ("past of pass", ["{N} ____ the ball to {his} friend.", "We ____ the test!", "A car ____ us on the hill."])},
    {"bored": ("not interested", ["{N} was ____ on the long journey.", "I get ____ when it rains.", "The ____ children wanted to go out."]),
     "board": ("a flat piece of wood, or to get on", ["Write the date on the ____.", "We will ____ the plane at six.", "{N} nailed the ____ to the fence."])},
    {"break": ("to smash, or a rest", ["Be careful not to ____ the glass.", "We play football at ____.", "Let's take a short ____."]),
     "brake": ("something that stops a vehicle", ["Press the ____ to stop the bike.", "The driver slammed on the ____.", "{N}'s bike needs a new ____."])},
    {"flour": ("powder used for baking", ["We need ____ to make bread.", "{N} spilled ____ all over the floor.", "Mix the ____ and sugar together."]),
     "flower": ("part of a plant", ["A daisy is a small ____.", "{N} picked a ____ for Mum.", "The ____ opened in the sun."])},
    {"great": ("very good, or very big", ["That was a ____ film!", "A ____ crowd watched the match.", "{N} had a ____ time at camp."]),
     "grate": ("to shred food, or a fireplace frame", ["Can you ____ the cheese?", "{N} helped to ____ the carrots.", "Coal glowed in the ____."])},
    {"meat": ("food from animals", ["Vegetarians do not eat ____.", "The butcher sells ____.", "Cook the ____ until it is brown."]),
     "meet": ("to come together", ["Let's ____ at the park.", "{N} will ____ {his} cousins tomorrow.", "Nice to ____ you!"])},
    {"plane": ("an aircraft", ["The ____ landed safely.", "{N} flew to Spain on a ____.", "We watched the ____ take off."]),
     "plain": ("simple, or a flat area", ["I like ____ crisps best.", "{N} wore a ____ white shirt.", "Bison roamed across the ____."])},
    {"sail": ("to travel on water", ["We will ____ across the lake.", "The boat had a red ____.", "{N} learned to ____ last summer."]),
     "sale": ("selling things", ["The house is for ____.", "Shoes are half price in the ____.", "{N} bought a coat in the ____."])},
    {"stair": ("one step", ["{N} sat on the bottom ____.", "One ____ creaks loudly.", "Mind the top ____!"]),
     "stare": ("to look hard", ["It is rude to ____.", "Why do you ____ at me like that?", "{N} began to ____ at the strange light."])},
    {"tail": ("the end part of an animal", ["The dog wagged its ____.", "A peacock has a colourful ____.", "{N} drew a cat with a long ____."]),
     "tale": ("a story", ["Grandad told us a ____ about pirates.", "It is an old fairy ____.", "{N} wrote a ____ about a dragon."])},
    {"waste": ("to use badly, or rubbish", ["Don't ____ water.", "Put the ____ in the bin.", "{N} hates to ____ food."]),
     "waist": ("the middle of the body", ["The belt was tight around {his} ____.", "The water came up to my ____.", "Tie the apron round your ____."])},
    {"weak": ("not strong", ["The kitten was small and ____.", "{N} felt ____ after being ill.", "The tea was too ____."]),
     "week": ("seven days", ["We go swimming once a ____.", "{N} is on holiday next ____.", "I will see you next ____."])},
    {"whole": ("all of something", ["{N} ate the ____ pizza.", "The ____ class went on the trip.", "It rained the ____ day."]),
     "hole": ("a gap or space", ["There is a ____ in my sock.", "The dog dug a deep ____.", "{N} fell into a ____ in the road."])},
    {"wood": ("material from trees", ["The table is made of ____.", "We collected ____ for the fire.", "{N} carved a bird from ____."]),
     "would": ("used with other verbs", ["____ you like a drink?", "{N} said {he} ____ help.", "I ____ love to visit Paris."])},
    {"steal": ("to take without asking", ["It is wrong to ____.", "The fox tried to ____ the eggs.", "Who would ____ a bike?"]),
     "steel": ("a strong metal", ["The bridge is made of ____.", "{N} has a ____ water bottle.", "Knives are often made of ____."])},
    {"son": ("a male child", ["The farmer's ____ fed the pigs.", "The king had one ____.", "Their ____ is called {N}." if False else "Mrs Shah has a ____ and a daughter."]),
     "sun": ("the star we orbit", ["The ____ set behind the hills.", "Don't look straight at the ____.", "{N} sat in the ____ all afternoon."])},
    {"sea": ("a large area of salt water", ["We swam in the ____.", "The ____ was rough and grey.", "{N} saw seals in the ____."]),
     "see": ("to use your eyes", ["Can you ____ the moon?", "{N} went to ____ a film.", "I can't ____ without my glasses."])},
    {"by": ("next to, or done by", ["Sit ____ the window.", "This poem was written ____ {N}.", "We went ____ train."]),
     "buy": ("to pay for", ["I want to ____ a new book.", "{N} saved up to ____ a bike.", "Where did you ____ those shoes?"]),
     "bye": ("goodbye", ["{N} waved and said ____.", "Say ____ to Grandma!", "'____ for now!' called Dad."])},
    {"heard": ("past of hear", ["{N} ____ a strange noise.", "Have you ____ the news?", "We ____ the band from the car park."]),
     "herd": ("a group of cows or other animals", ["A ____ of cows blocked the lane.", "The ____ of elephants walked to the river.", "{N} counted a ____ of goats."])},
    {"night": ("when it is dark", ["Owls hunt at ____.", "{N} read a book every ____.", "The ____ sky was full of stars."]),
     "knight": ("a soldier in armour", ["The ____ rode a white horse.", "{N} dressed up as a ____.", "A brave ____ guarded the castle."])},
    {"pour": ("to make liquid flow", ["____ the milk into the jug.", "{N} helped to ____ the juice.", "Rain began to ____ down."]),
     "poor": ("having little money", ["The family was very ____.", "Charities help ____ people.", "The ____ dog was soaking wet."])},
    {"wait": ("to stay until something happens", ["Please ____ for the bus here.", "{N} could not ____ for the party.", "We had to ____ in a long queue."]),
     "weight": ("how heavy something is", ["What is the ____ of this parcel?", "The ____ of the bag hurt {his} arm." if False else "The bag's ____ was ten kilograms.", "{N} checked the ____ of the flour."])},
    {"male": ("a boy or man, or a he-animal", ["The ____ lion has a mane.", "A ____ duck is called a drake.", "Is your kitten ____ or female?"]),
     "mail": ("letters and parcels", ["The ____ arrives at nine.", "{N} checked the ____ for a postcard.", "Did you get any ____ today?"])},
]
HOM = [{w: (m, [f for f in fs if f]) for w, (m, fs) in g.items()} for g in HOM]
ALLW = [(w, g) for g in HOM for w in g]


def fill(f, n):
    s = f.replace("{N}", n).replace("{he}", he(n)).replace("{his}", his(n))
    return s


def homophones(G):
    def gap(R, lv):
        g = R.choice(HOM)
        w = R.choice(sorted(g))
        f = R.choice(g[w][1])
        n = R.choice(NAMES)
        s = fill(f, n)
        first = s.startswith("____")
        others = [x for x in sorted(g) if x != w]
        pool = [x for x, _ in ALLW if x not in g]
        R.shuffle(pool)
        wr = others + pool
        A = (lambda x: cap(x)) if first else (lambda x: x)
        return mcq("Which word fills the gap? %s" % s.replace("____", "<b>____</b>"), A(w), [A(x) for x in wr],
                   "<b>%s</b> means %s. %s" % (w, g[w][0], " ".join("<b>%s</b> means %s." % (x, g[x][0]) for x in others)))

    def which(R, lv):
        """Which sentence uses the word correctly? (one right, three where its partner belongs)"""
        g = R.choice([h for h in HOM if len(h) >= 2])
        w = R.choice(sorted(g))
        n = R.choice(NAMES)
        good = fill(R.choice(g[w][1]), n)
        good = good.replace("____", cap(w) if good.startswith("____") else w)
        bad = []
        for x in sorted(g):
            if x == w:
                continue
            for f in g[x][1]:
                s = fill(f, n)
                bad.append(s.replace("____", cap(w) if s.startswith("____") else w))
        R.shuffle(bad)
        return mcq("Which sentence uses <b>%s</b> correctly?" % w, good, bad,
                   "<b>%s</b> means %s, so it fits: <b>%s</b> In the other sentences you need %s." % (
                       w, g[w][0], good, " or ".join("<b>%s</b>" % x for x in sorted(g) if x != w)))

    def mean(R, lv):
        g = R.choice(HOM)
        w = R.choice(sorted(g))
        others = [x for x in sorted(g) if x != w]
        pool = [x for x, _ in ALLW if x not in g]
        R.shuffle(pool)
        return mcq("Which word means <b>%s</b>?" % g[w][0], w, others + pool,
                   "<b>%s</b> means %s. " % (w, g[w][0]) + " ".join("<b>%s</b> means %s." % (x, g[x][0]) for x in others))

    def spot(R, lv):
        """Which word in the sentence is wrong? (a homophone used in the wrong place)"""
        g = R.choice([h for h in HOM if len(h) >= 2])
        w = R.choice(sorted(g))
        f = R.choice(g[w][1])
        x = R.choice([y for y in sorted(g) if y != w])
        n = R.choice(NAMES)
        s = fill(f, n)
        first = s.startswith("____")
        shown = s.replace("____", cap(x) if first else x)
        words = [t.strip(".,?!'") for t in shown.split()]
        cand = [t for t in words if t.lower() != x.lower() and len(t) > 2 and t not in NAMES]
        R.shuffle(cand)
        return mcq("One word in this sentence is the wrong word. Which one? <i>%s</i>" % shown, cap(x) if first else x, cand,
                   "<b>%s</b> means %s. Here you need <b>%s</b> (%s)." % (x, g[x][0], w, g[w][0]))

    sets = G.sets([(4, gap), (3, which), (1, mean), (3, spot)])
    body = lesson(
        "<p><b>Homophones</b> sound the same but have different spellings and meanings: there, their and they're. "
        "Some other words are easily confused because they look or sound alike: affect and effect, lose and loose, then and than.</p>"
        "<p>Read the whole sentence and ask what the word must mean there. A quick test helps: for <b>they're</b>, <b>you're</b> and <b>it's</b>, "
        "try saying the two full words (they are, you are, it is).</p>",
        [("The children put ____ bags away. (there, their, they're)", ["The bags belong to the children.", "Belonging to them is their."], "their"),
         ("You must ____ your spellings. (practice, practise)", ["Here it is something you do – a verb.", "In British English the verb is practise."], "practise")],
        ["Writing there for belonging to them (their).",
         "Using then when you are comparing (taller than).",
         "Mixing up affect (a verb) and effect (a noun)."])
    return dict(short="Homophones", title="11+ English Homophones and Commonly Confused Words",
                meta="11+ English homophones practice: 1000 questions on there, their, they're, to, too, two, affect and effect, practice and practise and more, with answers.",
                kb="Same sound, different spelling and meaning",
                ks="Read the whole sentence, decide what the word must mean, then choose the spelling that carries that meaning.",
                std="Distinguish homophones and other words that are often confused, and use them correctly in sentences",
                body=body, sets=sets,
                faq=[("What is a homophone?", "Words that sound the same but are spelt differently and mean different things, such as knight and night."),
                     ("How do I remember practice and practise?", "In British English, practice (with c) is the noun and practise (with s) is the verb – like advice and advise."),
                     ("Affect or effect?", "Affect is usually a verb (the rain will affect the game). Effect is usually a noun (the rain had an effect).")])


# ============================================================ 2. prefixes and suffixes
NEG = {"un": "happy kind lucky fair safe tidy usual friendly healthy known likely real wise well fit even true willing comfortable common certain clear aware natural pleasant popular sure able believable important equal fortunate kind afraid lock tie".split(),
       "dis": "agree appear honest like obey order connect continue loyal trust approve satisfied appoint advantage comfort cover respect organised similar courage".split(),
       "im": "possible polite patient perfect mature mobile practical proper balance mortal measurable".split(),
       "in": "correct complete visible accurate active capable secure dependent direct formal convenient expensive credible edible finite flexible sane".split(),
       "il": "legal logical literate legible".split(),
       "ir": "regular responsible relevant resistible replaceable rational".split(),
       "mis": "behave lead spell understand place judge print take count".split()}
NEG = {p: [w for w in ws if L.valid(p + w)] for p, ws in NEG.items()}
PREF_MEAN = [("sub", "under", ["submarine", "subway", "submerge", "subheading"]), ("tele", "far away", ["telephone", "telescope", "television"]),
             ("auto", "self", ["autograph", "autobiography", "automatic"]), ("bi", "two", ["bicycle", "biplane", "binoculars"]),
             ("tri", "three", ["tricycle", "triangle", "tripod", "triplets"]), ("micro", "very small", ["microscope", "microchip", "microphone"]),
             ("super", "above or more than", ["superstar", "supermarket", "superhuman"]), ("inter", "between", ["international", "interact", "interval"]),
             ("anti", "against", ["antiseptic", "anticlockwise", "antifreeze"]), ("pre", "before", ["preview", "prehistoric", "prepare", "predict"]),
             ("re", "again", ["rebuild", "reappear", "rewrite", "replay"]), ("trans", "across", ["transport", "transatlantic", "transfer"]),
             ("circum", "around", ["circumference", "circumnavigate"]), ("semi", "half", ["semicircle", "semifinal", "semi-detached"]),
             ("multi", "many", ["multicoloured", "multiply", "multistorey"]), ("mono", "one", ["monorail", "monologue", "monopoly"]),
             ("ex", "out", ["exit", "export", "explode", "exclude"]), ("over", "too much", ["overeat", "overflow", "overcook"]),
             ("non", "not", ["nonsense", "non-stop", "non-fiction"]), ("post", "after", ["postpone", "postscript"])]
# family: base -> {class: word}
FAM = """kind:adjective|kindness:noun|kindly:adverb
happy:adjective|happiness:noun|happily:adverb
sad:adjective|sadness:noun|sadly:adverb
dark:adjective|darkness:noun|darkly:adverb
brave:adjective|bravery:noun|bravely:adverb
honest:adjective|honesty:noun|honestly:adverb
angry:adjective|anger:noun|angrily:adverb
proud:adjective|pride:noun|proudly:adverb
wise:adjective|wisdom:noun|wisely:adverb
strong:adjective|strength:noun|strongly:adverb
long:adjective|length:noun
deep:adjective|depth:noun|deeply:adverb
free:adjective|freedom:noun|freely:adverb
curious:adjective|curiosity:noun|curiously:adverb
generous:adjective|generosity:noun|generously:adverb
patient:adjective|patience:noun|patiently:adverb
silent:adjective|silence:noun|silently:adverb
important:adjective|importance:noun|importantly:adverb
able:adjective|ability:noun|ably:adverb
true:adjective|truth:noun|truly:adverb
enjoy:verb|enjoyment:noun|enjoyable:adjective
move:verb|movement:noun|movable:adjective
agree:verb|agreement:noun|agreeable:adjective
argue:verb|argument:noun
develop:verb|development:noun
pay:verb|payment:noun
decide:verb|decision:noun|decisive:adjective
explain:verb|explanation:noun
invent:verb|invention:noun|inventive:adjective
describe:verb|description:noun|descriptive:adjective
create:verb|creation:noun|creative:adjective
act:verb|action:noun|active:adjective
attract:verb|attraction:noun|attractive:adjective
destroy:verb|destruction:noun|destructive:adjective
inform:verb|information:noun|informative:adjective
admire:verb|admiration:noun|admirable:adjective
imagine:verb|imagination:noun|imaginative:adjective
believe:verb|belief:noun|believable:adjective
choose:verb|choice:noun
know:verb|knowledge:noun
grow:verb|growth:noun
fail:verb|failure:noun
please:verb|pleasure:noun|pleasant:adjective
succeed:verb|success:noun|successful:adjective
danger:noun|dangerous:adjective|endanger:verb
fame:noun|famous:adjective
poison:noun|poisonous:adjective|poison:verb
mystery:noun|mysterious:adjective
beauty:noun|beautiful:adjective|beautify:verb
hope:noun|hopeful:adjective|hopefully:adverb
care:noun|careful:adjective|carefully:adverb
help:verb|helpful:adjective|helpfully:adverb
colour:noun|colourful:adjective
power:noun|powerful:adjective|powerfully:adverb
peace:noun|peaceful:adjective|peacefully:adverb
nation:noun|national:adjective
music:noun|musical:adjective|musician:noun
magic:noun|magical:adjective|magician:noun
science:noun|scientific:adjective|scientist:noun
friend:noun|friendly:adjective|friendship:noun
child:noun|childish:adjective|childhood:noun
fool:noun|foolish:adjective|foolishly:adverb
sun:noun|sunny:adjective
rain:noun|rainy:adjective
luck:noun|lucky:adjective|luckily:adverb
sleep:verb|sleepy:adjective|sleepily:adverb
short:adjective|shorten:verb|shortly:adverb
wide:adjective|widen:verb|width:noun|widely:adverb
weak:adjective|weaken:verb|weakness:noun|weakly:adverb
soft:adjective|soften:verb|softness:noun|softly:adverb
simple:adjective|simplify:verb|simplicity:noun|simply:adverb
real:adjective|realise:verb|reality:noun|really:adverb
special:adjective|specialise:verb|speciality:noun|specially:adverb
apology:noun|apologise:verb
memory:noun|memorise:verb
energy:noun|energetic:adjective|energise:verb""".split("\n")
FAMS = [dict((x.split(":")[1], x.split(":")[0]) for x in l.split("|")) | {"_base": l.split("|")[0].split(":")[0]} for l in FAM]
CL_NAME = {"noun": "a noun", "verb": "a verb", "adjective": "an adjective", "adverb": "an adverb"}


def add_suffix(w, s):
    """the correct spelling of w + s (simple rules plus exceptions)"""
    EXC = {("argue", "ment"): "argument", ("true", "ly"): "truly", ("whole", "ly"): "wholly", ("full", "ly"): "fully",
           ("begin", "ing"): "beginning", ("forget", "ing"): "forgetting", ("prefer", "ed"): "preferred", ("travel", "ing"): "travelling",
           ("travel", "ed"): "travelled", ("cancel", "ed"): "cancelled", ("label", "ed"): "labelled", ("visit", "ing"): "visiting",
           ("garden", "er"): "gardener", ("happy", "ness"): "happiness", ("lazy", "ness"): "laziness", ("shy", "ness"): "shyness",
           ("dry", "ness"): "dryness", ("enjoy", "ed"): "enjoyed", ("play", "ful"): "playful", ("beauty", "ful"): "beautiful",
           ("pity", "ful"): "pitiful", ("plenty", "ful"): "plentiful", ("fame", "ous"): "famous", ("nerve", "ous"): "nervous",
           ("courage", "ous"): "courageous", ("humour", "ous"): "humorous", ("mountain", "ous"): "mountainous", ("outrage", "ous"): "outrageous", ("adore", "able"): "adorable", ("change", "able"): "changeable",
           ("notice", "able"): "noticeable", ("rely", "able"): "reliable", ("gentle", "ly"): "gently", ("simple", "ly"): "simply",
           ("basic", "ly"): "basically", ("frantic", "ly"): "frantically", ("open", "ing"): "opening", ("happen", "ed"): "happened"}
    if (w, s) in EXC:
        return EXC[(w, s)]
    v = "aeiou"
    if s[0] in v or s == "y":
        if w.endswith("e") and not w.endswith("ee"):
            return w[:-1] + s
        if w.endswith("y") and w[-2] not in v and s != "ing":
            return w[:-1] + "i" + s
        if len(w) >= 3 and w[-1] not in v + "wxy" and w[-2] in v and w[-3] not in v and len([c for c in w if c in v]) == 1:
            return w + w[-1] + s
        return w + s
    if w.endswith("y") and w[-2] not in v:
        return w[:-1] + "i" + s
    return w + s


SUF_BASES = {"ing": "run swim hop shop stop win begin forget make bake ride write smile hope carry cry play enjoy dig sit travel visit open shine dance chase skip clap".split(),
             "ed": "hop stop clap drop plan carry cry try hurry marry hope smile bake chase enjoy play travel prefer cancel label beg grab rob jog wrap happen".split(),
             "er": "big hot thin sad fat wet happy easy funny busy early lazy heavy brave wise nice late fit dim mad".split(),
             "est": "big hot thin sad wet happy easy funny busy early lazy heavy brave wise nice late fit dim".split(),
             "ful": "hope care help play thank beauty pity plenty fear colour pain power wonder cheer".split(),
             "less": "hope care help fear pain power home use end harm spot pity penny".split(),
             "ness": "happy lazy kind sad dark ill fit shy empty silly tidy lonely dry".split(),
             "ly": "happy lucky easy angry sad brave gentle simple quick slow quiet basic frantic true whole careful".split(),
             "ment": "enjoy pay move agree argue amaze excite manage replace measure".split(),
             "able": "enjoy rely adore change notice comfort break wash value believe".split(),
             "ous": "fame danger poison mountain nerve courage humour adventure".split()}
SUF_HINT = {"ing": "doing", "ed": "past", "er": "more", "est": "most", "ful": "full of", "less": "without", "ness": "a noun",
            "ly": "an adverb", "ment": "a noun", "able": "able to be", "ous": "full of"}


ALT = {"ful": ["full", "fal"], "less": ["les", "lass"], "ness": ["nes", "niss"], "ly": ["ley", "lie"], "ment": ["mant", "mint"],
       "able": ["ible", "abel"], "ous": ["us", "ious"], "er": ["ar", "or"], "est": ["ist", "ast"], "ing": ["eing", "in"], "ed": ["d", "t"]}


def wrong_suffix(w, s, good):
    stem = good[:-len(s)] if good.endswith(s) else w
    out = [w + s, w + w[-1] + s, stem + stem[-1] + s if stem[-1] not in "aeiouy" else w + s]
    if w.endswith("e"):
        out += [w[:-1] + s, w + s]
    if w.endswith("y"):
        out += [w + s, w[:-1] + "i" + s, w[:-1] + "ie" + s]
    for alt in ALT.get(s, []):
        out += [stem + alt, w + alt]
    return [x for x in dict.fromkeys(out) if x != good and not L.valid(x) and len(x) > len(w)]


def prefixes_and_suffixes(G):
    allneg = [(p, w) for p, ws in NEG.items() for w in ws]

    def neg(R, lv):
        p, w = R.choice(allneg)
        if R.random() < 0.5:
            wr = [x for x in ("un", "dis", "im", "in", "il", "ir", "mis") if x != p and not L.valid(x + w)]
            R.shuffle(wr)
            return mcq("Which prefix makes the opposite of <b>%s</b>?" % w, p, wr, "<b>%s</b> + <b>%s</b> = <b>%s</b>. "
                       "Remember: il- comes before l, ir- before r, and im- usually before m and p." % (p, w, p + w))
        good = p + w
        wr = [x + w for x in ("un", "dis", "im", "in", "il", "ir", "mis") if x != p and not L.valid(x + w)]
        R.shuffle(wr)
        it = mcq("Which word means the opposite of <b>%s</b>?" % w if p != "mis" else "Which word means <b>%s wrongly</b>?" % w, good, wr,
                 "The correct word is <b>%s</b> (%s + %s)." % (good, p, w))
        if it:
            it["key"] = "w"
        return it

    def meaning(R, lv):
        p, m, ex = R.choice(PREF_MEAN)
        w = R.choice(ex)
        wr = [x[1] for x in PREF_MEAN if x[0] != p]
        R.shuffle(wr)
        return mcq("The prefix <b>%s</b> in <b>%s</b> means…" % (p, w), m, wr,
                   "<b>%s-</b> means <b>%s</b>. Other examples: %s." % (p, m, ", ".join(x for x in ex if x != w)))

    def suffix(R, lv):
        s = R.choice(sorted(SUF_BASES))
        w = R.choice(SUF_BASES[s])
        good = add_suffix(w, s)
        if not L.valid(good):
            return None
        wr = wrong_suffix(w, s, good)
        R.shuffle(wr)
        rule = ""
        if good.startswith(w[:-1]) and w.endswith("e") and not good.startswith(w):
            rule = "Drop the final e before a suffix that starts with a vowel."
        elif w.endswith("y") and "i" + s in good:
            rule = "Change y to i before adding the suffix."
        elif len(good) > len(w) + len(s):
            rule = "Double the last consonant after a single short vowel."
        else:
            rule = "Just add the suffix."
        return mcq("Add <b>-%s</b> to <b>%s</b>. Which spelling is correct?" % (s, w), good, wr, "<b>%s</b> + <b>-%s</b> = <b>%s</b>. %s" % (w, s, good, rule))

    def wclass(R, lv):
        fam = R.choice(FAMS)
        base = fam["_base"]
        cls = [c for c in ("noun", "verb", "adjective", "adverb") if c in fam and fam[c] != base]
        if not cls:
            return None
        c = R.choice(cls)
        good = fam[c]
        wr = [fam[x] for x in ("noun", "verb", "adjective", "adverb") if x in fam and x != c and fam[x] != good]
        # made-up wrong forms
        for s in ("ness", "ment", "ful", "ly", "ion"):
            x = base + s
            if not L.valid(x) and x != good:
                wr.append(x)
        wr = list(dict.fromkeys(w for w in wr if w != good))
        if len(wr) < 3:
            return None
        R.shuffle(wr)
        real = [w for w in wr if L.valid(w)]
        wr = real + [w for w in wr if w not in real]
        return mcq("Which word is %s made from <b>%s</b>?" % (CL_NAME[c], base), good, wr,
                   "<b>%s</b> is %s. " % (good, CL_NAME[c]) + " ".join("<b>%s</b> is %s." % (fam[x], CL_NAME[x]) for x in ("noun", "verb", "adjective", "adverb") if x in fam and fam[x] != good))

    def root(R, lv):
        """Which word does not belong to the same word family?"""
        fam = R.choice([f for f in FAMS if len(set(f.values())) >= 3])
        mem = sorted({v for k, v in fam.items()})
        mem = R.sample(mem, 3)
        other = R.choice([f for f in FAMS if f is not fam])
        odd = R.choice(sorted({v for k, v in other.items()}))
        if any(odd[:3] == m[:3] for m in mem):
            return None
        return mcq("Which word is <b>not</b> in the same word family as the others? %s" % ", ".join(sorted(mem + [odd])), odd, mem,
                   "%s all come from <b>%s</b>. <b>%s</b> comes from a different root word." % (", ".join(mem), fam["_base"], odd))

    sets = G.sets([(3, neg), (2, meaning), (4, suffix), (3, wclass), (1, root)])
    body = lesson(
        "<p>A <b>prefix</b> goes at the start of a word and changes its meaning: un + happy = unhappy, re + build = rebuild. "
        "A <b>suffix</b> goes at the end and often changes the word class: kind (adjective) → kindness (noun) → kindly (adverb).</p>"
        "<p>Spelling rules for suffixes: drop the final <b>e</b> before a vowel (make → making), change <b>y</b> to <b>i</b> (happy → happiness), "
        "and double the last consonant after a short vowel (run → running).</p>",
        [("Which prefix makes the opposite of 'responsible'?", ["Words starting with r usually take ir-."], "irresponsible"),
         ("Add -ful to 'beauty'.", ["The word ends in consonant + y, so change y to i.", "-ful has only one l."], "beautiful")],
        ["Writing -full instead of -ful (hopefull).",
         "Forgetting to double the consonant (runing) or doubling it when you shouldn't (hopping is from hop; hoping is from hope).",
         "Using un- where another prefix is needed (unpossible → impossible)."])
    return dict(short="Prefixes and Suffixes", title="11+ English Prefixes, Suffixes and Word Families",
                meta="11+ English prefixes and suffixes practice: 1000 questions on un-, dis-, im-, il-, ir-, prefix meanings, suffix spelling rules and word families, with answers.",
                kb="Prefixes change meaning, suffixes change the word class",
                ks="Know what common prefixes mean, which prefix makes an opposite, and the spelling rules for adding suffixes.",
                std="Use prefixes and suffixes to make and spell new words, and recognise word families and how suffixes change word class",
                body=body, sets=sets,
                faq=[("When do I use il-, im- and ir-?", "Usually il- before l (illegal), ir- before r (irregular) and im- before m or p (immature, impossible)."),
                     ("Why is it 'hopping' but 'hoping'?", "Hop has a short vowel, so double the p. Hope ends in e, so drop the e: hoping."),
                     ("Does -ful have one l or two?", "As a suffix it always has one l: careful, hopeful, beautiful.")])


# ============================================================ 3. figurative language
SIM = [("cold", "ice", "The water|Her hands|The wind|The classroom"), ("quiet", "a mouse", "The baby|The kitten|The classroom|My grandad"),
       ("busy", "a bee", "My grandad|The baker|Mum|The shop"), ("light", "a feather", "The pillow|The kitten|The box"),
       ("strong", "an ox", "My grandad|The farmer|The runner"), ("brave", "a lion", "The firefighter|The runner|My sister"),
       ("white", "snow", "The sheets|The cat|Her dress"), ("black", "coal", "The night|The cat|His hair"), ("slow", "a snail", "The old bus|The queue|My grandad"),
       ("fast", "lightning", "The runner|The horse|The train"), ("sly", "a fox", "The thief|The cat"), ("proud", "a peacock", "The winner|My brother"),
       ("hard", "rock", "The bread|The ground|The cake"), ("soft", "velvet", "The kitten|The pillow|The grass"), ("bright", "the sun", "The torch|Her smile|The lamp"),
       ("flat", "a pancake", "The road|The field|The tyre"), ("sweet", "honey", "The cake|His voice|The baby"), ("tall", "a giraffe", "My uncle|The tree|The tower"),
       ("dry", "a bone", "The desert|The ground|The bread"), ("smooth", "silk", "The pebble|Her hair|The water"), ("wise", "an owl", "My grandad|The teacher|The old king"),
       ("happy", "a lark", "The baby|My sister|The farmer"), ("red", "a beetroot", "His face|Her cheeks"), ("good", "gold", "The baby|The puppy"),
       ("clear", "crystal", "The water|The sky"), ("old", "the hills", "The castle|My grandad"), ("cool", "a cucumber", "The goalkeeper|My sister")]
SUBJ = ["The kitten", "My grandad", "The old house", "The water", "Her hands", "The night", "The baby", "The pillow", "The road", "His voice",
        "The classroom", "The desert", "The cake", "The runner", "The snow"]
LIKE = [("ran", "like the wind"), ("slept", "like a log"), ("fought", "like a tiger"), ("swam", "like a fish"), ("ate", "like a horse"),
        ("sang", "like a bird"), ("shone", "like diamonds"), ("roared", "like thunder"), ("spread", "like wildfire"), ("froze", "like a statue"),
        ("glittered", "like stars"), ("crept", "like a cat")]
LIKE_S = ["The children", "The fire", "The news", "Ben", "Mia", "The waves", "The lake", "The car", "Our team", "The puppy", "Her eyes", "The thief"]
LIKE_OK = {"ran": "The children|Ben|Mia|The car|The puppy|The thief", "slept": "The children|Ben|Mia|The puppy", "fought": "Our team|Ben|Mia|The puppy",
           "swam": "The children|Ben|Mia", "ate": "Ben|Mia|My brother", "sang": "The children|Ben|Mia", "shone": "Her eyes|The lake",
           "roared": "The fire|The waves|The car", "spread": "The fire|The news", "froze": "The children|Ben|Mia|The thief",
           "glittered": "Her eyes|The lake|The waves", "crept": "The thief|Ben|Mia"}
MET = [("The classroom", "was a zoo", "it was noisy and wild"), ("My brother", "is a couch potato", "he is lazy and watches TV"),
       ("The stars", "were diamonds in the sky", "they sparkled"), ("Her heart", "was a block of ice", "she was cold and unkind"),
       ("The road", "was a ribbon of moonlight", "it was long, thin and pale"), ("Life", "is a rollercoaster", "it has ups and downs"),
       ("The snow", "was a white blanket", "it covered everything"), ("The test", "was a breeze", "it was easy"),
       ("My teacher", "is a walking dictionary", "she knows lots of words"), ("The sea", "was a hungry monster", "it was wild and dangerous"),
       ("The football pitch", "was a swamp", "it was very wet and muddy"), ("Grandma", "is a night owl", "she stays up late"),
       ("The bedroom", "was a pigsty", "it was very messy"), ("Time", "is a thief", "it takes things away"), ("The moon", "was a silver coin", "it was round and shiny"),
       ("Dad", "was a bear with a sore head", "he was grumpy"), ("The fog", "was a grey curtain", "you could not see through it"),
       ("Our garden", "is a jungle", "it is overgrown")]
PERS = [("The wind", "whispered through the trees"), ("The old door", "groaned"), ("The sun", "smiled down on us"), ("The thunder", "grumbled in the distance"),
        ("The leaves", "danced in the breeze"), ("The kettle", "screamed"), ("The waves", "crashed angrily against the rocks"), ("The flowers", "nodded their heads"),
        ("The moon", "peeped out from behind a cloud"), ("The rain", "drummed its fingers on the roof"), ("Time", "crawled by"),
        ("The car engine", "coughed and spluttered"), ("The fire", "licked the logs"), ("My alarm clock", "yelled at me"), ("The stars", "winked"),
        ("The river", "sang as it flowed"), ("The house", "slept peacefully"), ("The ice cream", "begged to be eaten")]
ALLIT = {"s": "seven silly snakes slid slowly south", "b": "big brown bears bounced on blue beds", "p": "Peter picked purple plums in Paris",
         "c": "cheeky cats climbed crooked chimneys", "f": "five friendly frogs found fresh figs", "d": "dozy dogs dug deep ditches daily",
         "m": "many mice made marvellous muffins", "t": "ten tiny turtles tiptoed together", "w": "wild wolves wandered wearily west",
         "g": "giant green goats gobbled grapes", "h": "happy hippos hopped home", "l": "lazy lions lay lazily on logs", "r": "red robots raced round rocks"}
ONOMA = ["buzz", "hiss", "crash", "bang", "sizzle", "splash", "pop", "whoosh", "crunch", "drip", "thud", "tick-tock", "squelch", "boom", "clang",
         "rustle", "crackle", "slurp", "plop", "creak", "murmur", "zoom", "tinkle", "ding-dong", "snap", "fizz", "clatter", "giggle"]
ONO_S = [("The bees", "buzz", "around the flowers"), ("The bacon began to", "sizzle", "in the pan"), ("The snake gave a long", "hiss", "."),
         ("The plates fell with a loud", "crash", "."), ("The balloon went", "pop", "!"), ("{N} landed in the puddle with a", "splash", "."),
         ("The rocket went", "whoosh", "into the sky"), ("Leaves", "crunch", "under our boots"), ("Water began to", "drip", "from the tap"),
         ("The book fell to the floor with a", "thud", "."), ("The clock went", "tick-tock", "all night"), ("Our boots", "squelch", "in the mud"),
         ("Fireworks went", "boom", "overhead"), ("The gate shut with a", "clang", "."), ("The fire began to", "crackle", "."),
         ("{N} drank {his} milkshake with a loud", "slurp", "."), ("The frog jumped into the pond with a", "plop", "."), ("The stairs", "creak", "at night"),
         ("The lemonade began to", "fizz", "."), ("The pans fell with a", "clatter", ".")]
IDIOM = [("raining cats and dogs", "raining very heavily"), ("a piece of cake", "very easy"), ("let the cat out of the bag", "told a secret"),
         ("under the weather", "feeling ill"), ("over the moon", "very happy"), ("break the ice", "start a conversation in an awkward situation"),
         ("cost an arm and a leg", "very expensive"), ("hit the nail on the head", "said exactly the right thing"), ("in hot water", "in trouble"),
         ("pull someone's leg", "joke or tease"), ("once in a blue moon", "very rarely"), ("on cloud nine", "extremely happy"),
         ("bite off more than you can chew", "try to do too much"), ("cold feet", "nervous about doing something"),
         ("the ball is in your court", "it is your turn to decide"), ("spill the beans", "reveal a secret"), ("hit the sack", "go to bed"),
         ("a blessing in disguise", "something good that seemed bad at first"), ("barking up the wrong tree", "looking in the wrong place"),
         ("keep your chin up", "stay cheerful"), ("all ears", "listening carefully"), ("see eye to eye", "agree"), ("butterflies in your stomach", "feeling nervous"),
         ("in the same boat", "in the same difficult situation"), ("a drop in the ocean", "a very small amount compared with what is needed"),
         ("by the skin of your teeth", "only just"), ("get the ball rolling", "start something"), ("the last straw", "the final problem that makes you give up"),
         ("when pigs fly", "never"), ("a fish out of water", "uncomfortable in a new place"), ("bury the hatchet", "make peace"),
         ("let sleeping dogs lie", "leave a problem alone"), ("go the extra mile", "make an extra effort"), ("caught red-handed", "caught doing something wrong"),
         ("off the top of your head", "without checking"), ("cut corners", "do something badly to save time"), ("face the music", "accept the consequences"),
         ("hold your horses", "wait a moment"), ("a storm in a teacup", "a lot of fuss about something small"), ("time flies", "time passes quickly")]
TECH = ["simile", "metaphor", "personification", "alliteration", "onomatopoeia"]
TDESC = {"simile": "compares two things using <b>like</b> or <b>as</b>", "metaphor": "says something <b>is</b> something else",
         "personification": "gives human actions or feelings to something that is not human",
         "alliteration": "repeats the same first sound in words close together", "onomatopoeia": "is a word that sounds like the noise it describes"}


def _ex(R, t):
    """(sentence, technique)"""
    if t == "simile":
        if R.random() < 0.5:
            a, b, ss = R.choice(SIM)
            sj = R.choice(ss.split("|"))
            return "%s %s as %s as %s." % (sj, "were" if sj in ("Her hands", "The sheets") else "was", a, b), t
        v, p = R.choice(LIKE)
        return "%s %s %s." % (R.choice(LIKE_OK[v].split("|")), v, p), t
    if t == "metaphor":
        s, m, _ = R.choice(MET)
        return "%s %s." % (s, m), t
    if t == "personification":
        s, p = R.choice(PERS)
        return "%s %s." % (s, p), t
    if t == "alliteration":
        return cap(ALLIT[R.choice(sorted(ALLIT))]) + ".", t
    s, w, rest = R.choice(ONO_S)
    n = R.choice(NAMES)
    out = ("%s %s%s" % (s, w, "" if rest in (".", "!") else " ") + (rest if rest in (".", "!") else rest + ".")).replace("{N}", n).replace("{his}", his(n))
    return out, t


def figurative_language(G):
    def name(R, lv):
        t = R.choice(TECH)
        s, _ = _ex(R, t)
        wr = [x for x in TECH if x != t] + ["rhyme"]
        R.shuffle(wr)
        return mcq("Which technique is used in this sentence? <i>%s</i>" % s, t, wr,
                   "This is <b>%s</b>: it %s." % (t, TDESC[t]))

    def find(R, lv):
        ts = R.sample(TECH, 4)
        t = ts[0]
        good = _ex(R, t)[0]
        wr = [_ex(R, x)[0] for x in ts[1:]]
        it = mcq("Which sentence contains <b>%s</b>?" % ("a " + t if t in ("simile", "metaphor") else t), good, wr,
                 "<b>%s</b> %s: %s" % (cap(t), TDESC[t], good))
        if it:
            it["key"] = " ".join(sorted(wr))
        return it

    def idiom(R, lv):
        i, m = R.choice(IDIOM)
        wr = [x[1] for x in IDIOM if x[0] != i]
        R.shuffle(wr)
        return mcq("What does the idiom <b>%s</b> mean?" % i, m, wr, "<b>%s</b> is an idiom: the words do not mean exactly what they say. It means <b>%s</b>." % (cap(i), m))

    def idiom_back(R, lv):
        i, m = R.choice(IDIOM)
        wr = [x[0] for x in IDIOM if x[0] != i]
        R.shuffle(wr)
        it = mcq("Which idiom means <b>%s</b>?" % m, i, wr, "<b>%s</b> means %s." % (cap(i), m))
        if it:
            it["key"] = "b"
        return it

    def metaphor_mean(R, lv):
        s, m, why = R.choice(MET)
        wr = [x[2] for x in MET if x[2] != why]
        R.shuffle(wr)
        return mcq("<i>%s %s.</i> What does this metaphor suggest?" % (s, m), why, wr,
                   "A metaphor says one thing is another to show what it is like. Here it means <b>%s</b>." % why)

    def complete(R, lv):
        a, b, _ = R.choice(SIM)
        wr = [x[1] for x in SIM if x[0] != a]
        R.shuffle(wr)
        return mcq("Complete the simile: <b>as %s as …</b>" % a, b, wr, "The usual simile is <b>as %s as %s</b>." % (a, b))

    def ono(R, lv):
        w = R.choice(ONOMA)
        wr = R.sample(["quiet", "gentle", "bright", "cold", "happy", "slowly", "green", "tall", "soft", "heavy", "sleepy", "round", "empty"], 5)
        return mcq("Which word is an example of <b>onomatopoeia</b>?", w, wr, "<b>%s</b> sounds like the noise it describes." % w)

    sets = G.sets([(4, name), (3, find), (3, idiom), (1, idiom_back), (2, metaphor_mean), (1, complete), (1, ono)])
    body = lesson(
        "<p>Writers use <b>figurative language</b> to create pictures in the reader's mind.</p>"
        "<ul>" + "".join("<li>A <b>%s</b> %s.</li>" % (t, TDESC[t]) if t in ("simile", "metaphor") else "<li><b>%s</b> %s.</li>" % (cap(t), TDESC[t]) for t in TECH) +
        "<li>An <b>idiom</b> is a phrase whose meaning is different from its words: <i>it's raining cats and dogs</i>.</li></ul>",
        [("The moon was a silver coin.", ["It says the moon IS a coin – no like or as."], "metaphor"),
         ("The wind whispered through the trees.", ["Wind cannot really whisper; that is a human action."], "personification")],
        ["Calling a metaphor a simile – a simile must use like or as.",
         "Thinking any sentence with 'like' is a simile (I like apples is not a comparison).",
         "Taking an idiom literally."])
    return dict(short="Figurative Language", title="11+ English Figurative Language: Similes, Metaphors and Idioms",
                meta="11+ English figurative language practice: 1000 questions on similes, metaphors, personification, alliteration, onomatopoeia and idioms, with answers.",
                kb="Like or as means simile; is means metaphor",
                ks="Name the technique, then ask what picture the writer wants to create and what it tells you.",
                std="Identify and explain similes, metaphors, personification, alliteration, onomatopoeia and idioms",
                body=body, sets=sets,
                faq=[("What is the difference between a simile and a metaphor?", "A simile compares using like or as (as brave as a lion). A metaphor says one thing is another (he is a lion)."),
                     ("What is personification?", "Giving human actions or feelings to things that are not human: the wind howled."),
                     ("Why do writers use these techniques?", "To help the reader picture a scene, feel an emotion or notice a sound.")])


UNITS = [("homophones", 7, homophones), ("prefixes-and-suffixes", 8, prefixes_and_suffixes), ("figurative-language", 9, figurative_language)]
