# -*- coding: utf-8 -*-
"""KS2 SATs Grammar, Punctuation and Spelling, part 1: grammar and punctuation (Paper 1 style questions).
New SATs-style question kinds are mixed with the question makers of the UK English Year 2-6 units and the 11+ English units."""
import re
from sci_common import lesson
from uk_11p_en import mcq, NAMES, cap
from uk_11p_ma import TIER
from uk_sats_harvest import harvest, gmakers, safe
import uk_11p_en as E1


def H(mod, fn, w, keep=None, avoid=None, lo=0.0, hi=1.0):
    """the makers of a UK English unit, sharing weight w, used only between levels lo and hi"""
    ms = harvest(mod, fn, keep, avoid)
    out = []
    for m in ms:
        def g(R, lv, m=m):
            if not lo <= lv <= hi:
                return None
            return m(R, lv)
        out.append((float(w) / len(ms), g))
    return out


def P11(unit_fn, names, w, keep=None, avoid=None):
    ms = gmakers(unit_fn)
    return [(float(w) / len(names), safe(ms[n], keep, avoid)) for n in names]


def U(maker, w=1):
    return [(w, maker)]


def run(G, *groups):
    mk = []
    for g in groups:
        mk += g
    return G.sets(mk)


def q(s):
    return "<br><i>%s</i>" % s


# ============================================================ sentence types
ST = {"statement": ["The train leaves at six o'clock", "Our class is going to the museum on Friday", "The puppy has chewed my slipper", "It rained all afternoon",
                    "Mum has baked a lemon cake", "The library closes at five", "Jack finished his homework early", "The river was frozen solid",
                    "Owls hunt at night", "My sister plays the violin", "The bus was late again this morning", "Penguins cannot fly",
                    "We planted sunflowers in the school garden", "The museum has a real dinosaur skeleton", "Grandad grew up by the sea", "The shop opens at nine on Saturdays", "My cousin lives near the beach", "The baby fell asleep in the car", "Our teacher has a pet tortoise", "The kettle has just boiled", "Bees make honey from nectar", "The match was cancelled because of the rain", "I left my umbrella on the bus", "The moon was bright last night", "Dad fixed the broken gate", "The swimming pool is closed for repairs", "Our street has twelve houses", "The cat is sleeping on the windowsill", "Ella scored two goals in the match", "The bread is still warm from the oven", "Most frogs lay their eggs in water", "We visited a castle during the holidays", "The clock in the hall is five minutes fast", "My shoes are covered in mud", "The leaves turn orange in autumn", "Tom read three books last week", "The concert starts at seven", "Grandma knitted me a scarf", "The playground was empty after school", "Snails move very slowly"],
      "question": ["Where did you leave your coat", "Have you finished your homework", "When does the train leave", "Who ate the last biscuit",
                   "Can you help me carry this box", "Is it raining outside", "Why are you late", "What time does the film start",
                   "Would you like some more juice", "How many legs does a spider have", "Did anyone see where the ball went", "Which coat is yours",
                   "Shall we walk to the park", "Whose bag is this", "Are the swimming lessons cancelled", "Where are my glasses", "Has the postman been yet", "How far is it to the beach", "Who left the gate open", "Could you pass the salt", "Is the shop still open", "Why is the sky blue", "When is your birthday", "Would you like to come to my party", "How much does this book cost", "Did you feed the fish this morning", "Which way is the station", "Shall I turn on the light", "Whose turn is it to tidy up", "Are you coming to the match", "What is the capital of Wales", "Have you ever seen a shooting star", "Can penguins swim underwater", "Who is your best friend", "Where does the river begin", "Do you know the answer", "How old is your little brother", "Why did the bus stop", "Is this your pencil case", "When will the paint be dry"],
      "command": ["Close the door quietly", "Put your books away", "Wash your hands before lunch", "Turn left at the end of the road",
                  "Stir the mixture slowly", "Please sit down", "Write your name at the top of the page", "Don't touch the hot oven",
                  "Hand in your homework by Friday", "Line up by the door", "Take a deep breath", "Fold the paper in half",
                  "Remember to bring your swimming kit", "Switch off the lights when you leave", "Pass me the scissors, please", "Tidy your bedroom before tea", "Open your books at page ten", "Wait for the green light", "Add two eggs to the bowl", "Please hang up your coat", "Don't forget your packed lunch", "Water the plants every morning", "Keep to the left on the stairs", "Read the question carefully", "Underline the title with a ruler", "Put the milk back in the fridge", "Listen to the instructions", "Brush your teeth twice a day", "Don't feed the ducks bread", "Check your answers at the end", "Sharpen your pencil, please", "Hold the ladder steady", "Cut along the dotted line", "Mix the flour and the butter", "Shut the gate behind you", "Choose a partner", "Don't shout in the library", "Count to ten slowly", "Bring a coat tomorrow", "Wipe your feet on the mat"],
      "exclamation": ["What a brilliant idea that was", "How beautiful the garden looks", "What a mess you have made", "How fast that cheetah runs",
                      "What an amazing goal she scored", "How kind you are", "What a lovely surprise this is", "How cold it is today",
                      "What a long journey we had", "How tall you have grown", "What a huge wave that was", "How loudly the crowd cheered",
                      "What a delicious smell that is", "How quickly the time went", "What a strange noise it made", "What a clever dog you are", "How bright the stars are tonight", "What a terrible storm that was", "How happy she looks", "What a funny joke that is", "How quietly you crept in", "What a fantastic show we saw", "How heavy this box is", "What a tiny kitten it is", "How lucky we were", "What a noisy class this is", "How warm the sea feels", "What a big mistake I made", "How well you have painted that", "What a wonderful view it is", "How slowly the queue is moving", "What a brave thing you did", "How dark it has become", "What a busy day we have had", "How proud your parents must be", "What a lot of homework we have", "How delicious this soup tastes", "What a fast runner he is", "How strange that sounds", "What an exciting match it was"]}
END = {"statement": ".", "question": "?", "command": ".", "exclamation": "!"}
ST_E = {"statement": "A <b>statement</b> tells you something and ends with a full stop.",
        "question": "A <b>question</b> asks something and ends with a question mark.",
        "command": "A <b>command</b> tells someone to do something. It usually starts with an imperative verb (or 'Please' or 'Don't').",
        "exclamation": "In the SATs, an <b>exclamation</b> starts with 'What' or 'How', contains a verb and ends with an exclamation mark."}
TYPES = list(ST)


def st_new(R, lv):
    k = R.choice(TIER(lv, ("name", "which", "end"), ("name", "which", "end", "trick"), ("which", "trick", "name", "end", "change")))
    if k == "name":
        t = R.choice(TYPES)
        s = R.choice(ST[t])
        end = END[t] if t != "command" else R.choice((".", "!"))
        return mcq("What type of sentence is this?%s" % q(s + end), t, [x for x in TYPES if x != t], ST_E[t])
    if k == "which":
        t = R.choice(TYPES)
        ss = {x: R.choice(ST[x]) + END[x] for x in TYPES}
        it = mcq("Which sentence is %s?" % ("an exclamation" if t == "exclamation" else "a " + t), ss[t], [ss[x] for x in TYPES if x != t], ST_E[t])
        if it:
            it["key"] = "|".join(sorted(ss.values()))
        return it
    if k == "end":
        t = R.choice(("statement", "question", "exclamation"))
        s = R.choice(ST[t])
        return mcq("Which punctuation mark should complete this sentence?%s" % q(s + " ____"), {"statement": "full stop", "question": "question mark", "exclamation": "exclamation mark"}[t],
                   [x for x in ("full stop", "question mark", "exclamation mark", "comma") if x != {"statement": "full stop", "question": "question mark", "exclamation": "exclamation mark"}[t]],
                   ST_E[t])
    if k == "trick":
        pairs = [("What a great day we had!", "exclamation", "It starts with 'What', has a verb and ends with !"),
                 ("What did you have for lunch?", "question", "It starts with 'What' but asks something, so it is a question."),
                 ("How did you get here?", "question", "It starts with 'How' but asks something."),
                 ("How lucky we were!", "exclamation", "It starts with 'How', has a verb and ends with !"),
                 ("Please could you open the window?", "question", "It asks something and ends with a question mark."),
                 ("Please open the window.", "command", "It tells someone to do something."),
                 ("Don't run in the corridor!", "command", "It tells someone what (not) to do, so it is a command even with an exclamation mark."),
                 ("Stop!", "command", "Stop is an imperative verb: it is a command."),
                 ("I wonder what time it is.", "statement", "It tells us something (what the speaker is wondering), so it is a statement."),
                 ("You will be home by six, won't you?", "question", "The question tag 'won't you?' turns it into a question."),
                 ("Help me lift this, will you?", "command", "It tells someone to do something; the tag does not change that."),
                 ("It was such a surprise!", "statement", "It does not start with What or How, so in the SATs it is a statement with an exclamation mark.")]
        s, t, why = R.choice(pairs)
        n = R.choice(NAMES)
        s2 = s
        return mcq("What type of sentence is this?%s" % q(s2), t, [x for x in TYPES if x != t], why + " " + ST_E[t])
    if k == "change":
        s = R.choice(ST["statement"][:8])
        good = {"The train leaves at six o'clock": "When does the train leave?", "Our class is going to the museum on Friday": "Is our class going to the museum on Friday?",
                "The puppy has chewed my slipper": "Has the puppy chewed my slipper?", "It rained all afternoon": "Did it rain all afternoon?",
                "Mum has baked a lemon cake": "Has Mum baked a lemon cake?", "The library closes at five": "Does the library close at five?",
                "Jack finished his homework early": "Did Jack finish his homework early?", "The river was frozen solid": "Was the river frozen solid?"}[s]
        return mcq("Which of these turns the statement into a question?%s" % q(s + "."), good,
                   [s + "?", s + "!", "Tell me " + s[0].lower() + s[1:] + "."],
                   "A question needs a question word or a change of word order, and a question mark: <b>%s</b>" % good)
    return None


# ============================================================ clauses
SUB = [("We stayed indoors", "because", "it was raining"), ("Lily kept running", "although", "her legs ached"), ("The dog barked", "when", "the doorbell rang"),
       ("You can play outside", "if", "you finish your homework"), ("We waited at the bus stop", "until", "the bus arrived"), ("Sam was hungry", "because", "he had missed lunch"),
       ("Dad sang in the kitchen", "while", "he cooked dinner"), ("The match will be cancelled", "unless", "the rain stops"), ("We went for a walk", "after", "we had eaten"),
       ("Brush your teeth", "before", "you go to bed"), ("The class cheered", "when", "the winner was announced"), ("I wore a coat", "because", "the wind was icy"),
       ("Priya practised every day", "so that", "she could join the band"), ("The baby slept", "while", "the storm raged outside"), ("We can't leave", "until", "everyone is ready"),
       ("Grandma waved", "as", "the train pulled away"), ("Max laughed", "although", "the joke was not funny"), ("The plants grew tall", "since", "it had been a warm summer"),
       ("The library was quiet", "because", "everyone was reading"), ("We sheltered under a tree", "when", "the hailstones started"),
       ("You will not catch the bus", "unless", "you hurry"), ("Ella smiled", "as soon as", "she saw her cousin"), ("The ice cream melted", "before", "we could eat it"),
       ("The farmer was worried", "because", "the river was rising"), ("Oscar read his book", "while", "he waited for the dentist"), ("We will go to the beach", "if", "it is sunny")]
REL = [("The girl", "who won the race", "is my cousin"), ("The book", "which I borrowed", "was fascinating"), ("The house", "where my grandad grew up", "has been knocked down"),
       ("The boy", "whose bike was stolen", "went to the police station"), ("The cake", "that Mum baked", "was delicious"), ("Our teacher", "who loves astronomy", "showed us the moon"),
       ("The park", "where we play football", "is closing for repairs"), ("The dog", "which was barking", "belongs to our neighbour"),
       ("The pupils", "who sang in the choir", "won a prize"), ("The film", "that we watched", "was too long"), ("My aunt", "whose garden is huge", "grows pumpkins"),
       ("The museum", "which opened last year", "has a planetarium"), ("The man", "who fixed our roof", "was very friendly"), ("The village", "where the castle stands", "is very old"),
       ("The jumper", "that Grandma knitted", "is too big"), ("The fox", "which lives in our garden", "has three cubs")]


def u_(s):
    return "<u>%s</u>" % s


def cl_new(R, lv):
    k = R.choice(TIER(lv, ("conj", "sub", "main"), ("conj", "sub", "main", "rel", "relp"), ("sub", "main", "rel", "relp", "front", "which")))
    if k in ("conj", "sub", "main", "front"):
        m, c, s = R.choice(SUB)
        front = R.random() < 0.4 and m[0].isupper()
        if front:
            sent = "%s %s, %s%s." % (cap(c), s, m[0].lower() + m[1:] if not m.startswith(("I ", "Grandma", "Dad", "Lily", "Sam", "Priya", "Max", "Ella", "Oscar")) else m, "")
        else:
            sent = "%s %s %s." % (m, c, s)
        if k == "conj":
            others = [w for w in re.findall(r"[A-Za-z']+", sent) if w.lower() != c.split()[0] and len(w) > 2][:6]
            R.shuffle(others)
            return mcq("Which word is the subordinating conjunction in this sentence?%s" % q(sent), c.split()[0] if " " not in c else c, others,
                       "<b>%s</b> introduces the subordinate clause '%s %s'." % (c, c, s))
        if k == "sub":
            return mcq("Which part of this sentence is the subordinate clause?%s" % q(sent), "%s %s" % (c, s), [m, s, m + " " + c],
                       "A subordinate clause starts with a subordinating conjunction and does not make sense on its own: <b>%s %s</b>." % (c, s))
        if k == "main":
            return mcq("Which part of this sentence is the main clause?%s" % q(sent), m[0].lower() + m[1:] if front and not m.startswith(("I ", "Grandma", "Dad", "Lily", "Sam", "Priya", "Max", "Ella", "Oscar")) else m,
                       ["%s %s" % (c, s), s, c], "The main clause makes sense on its own: <b>%s</b>." % m)
        sentf = "%s %s, %s." % (cap(c), s, m[0].lower() + m[1:] if not m.startswith(("I ", "Grandma", "Dad", "Lily", "Sam", "Priya", "Max", "Ella", "Oscar")) else m)
        nocomma = sentf.replace(",", "", 1)
        bad2 = "%s, %s %s." % (cap(c), s, m[0].lower() + m[1:] if not m.startswith(("I ", "Grandma", "Dad", "Lily", "Sam", "Priya", "Max", "Ella", "Oscar")) else m)
        bad3 = "%s %s %s, %s." % (cap(c), s.split()[0], " ".join(s.split()[1:]), m[0].lower() + m[1:]) if len(s.split()) > 1 else nocomma
        bad3 = "%s, %s, %s." % (cap(c), s, m[0].lower() + m[1:] if not m.startswith(("I ", "Grandma", "Dad", "Lily", "Sam", "Priya", "Max", "Ella", "Oscar")) else m)
        return mcq("Which sentence is punctuated correctly?", sentf, [nocomma, bad2, bad3],
                   "When the subordinate clause comes first, put a comma after it: <b>%s</b>" % sentf)
    if k in ("rel", "relp"):
        a, r, b = R.choice(REL)
        sent = "%s %s %s." % (a, r, b)
        if k == "rel":
            return mcq("Which part of this sentence is the relative clause?%s" % q(sent), r, [a + " " + r.split()[0], b, a],
                       "A relative clause adds information about a noun and starts with a relative pronoun: <b>%s</b>." % r)
        rp = r.split()[0]
        wr = [x for x in ("who", "which", "where", "whose", "that", "when") if x != rp]
        R.shuffle(wr)
        blank = "%s ____ %s %s." % (a, " ".join(r.split()[1:]), b)
        return mcq("Which relative pronoun completes this sentence?%s" % q(blank), rp, wr,
                   "<b>%s</b> is right here: who for people, which for things, where for places, whose for belonging (that can be used for people or things)." % rp)
    if k == "which":
        m, c, s = R.choice(SUB)
        a, r, b = R.choice(REL)
        m2, c2, s2 = R.choice(SUB)
        good = "%s %s %s." % (m, c, s)
        other = [a + " " + b + ".", "%s and %s." % (m2, s2), "%s, but %s." % (R.choice(SUB)[0], R.choice(SUB)[2])]
        it = mcq("Which sentence contains a subordinate clause?", good, other,
                 "'<b>%s %s</b>' is a subordinate clause: it starts with a subordinating conjunction. 'And' and 'but' join two main clauses." % (c, s))
        if it:
            it["key"] = "|".join(sorted(other))
        return it
    return None


# ============================================================ formality
FORMAL = [("get", "receive", "You will ____ a letter next week."), ("ask for", "request", "Visitors may ____ a map at the desk."),
          ("find out", "discover", "Scientists hope to ____ why the bees are disappearing."), ("help", "assist", "Staff will ____ any visitors who need directions."),
          ("buy", "purchase", "Tickets can be ____d at the entrance."), ("need", "require", "All pupils will ____ a packed lunch."),
          ("try", "attempt", "Please do not ____ to climb the fence."), ("start", "commence", "The ceremony will ____ at ten o'clock."),
          ("tell", "inform", "Please ____ the office if you are going to be absent."), ("end", "conclude", "The concert will ____ with a song from the choir."),
          ("enough", "sufficient", "There is not ____ space for everyone."), ("about", "approximately", "The journey takes ____ two hours."),
          ("check", "verify", "Please ____ your details before you sign."), ("put off", "postpone", "We have had to ____ the trip."),
          ("show", "demonstrate", "The experiment will ____ how plants take in water."), ("go up", "increase", "Prices are expected to ____ next year."),
          ("think about", "consider", "Please ____ the questions carefully."), ("give", "provide", "The school will ____ the equipment."),
          ("look into", "investigate", "The council will ____ the complaint."), ("let", "permit", "We cannot ____ dogs on the beach in summer.")]
CASUAL = [("kids", "children"), ("loads of", "a large number of"), ("really good", "excellent"), ("a bit", "slightly"), ("gonna", "going to"), ("nope", "no")]


def form_new(R, lv):
    k = R.choice(TIER(lv, ("word", "pair"), ("word", "pair", "sent", "subj"), ("word", "sent", "subj", "tag")))
    if k == "word":
        inf, frm, s = R.choice(FORMAL)
        others = [x[1] for x in FORMAL if x[1] != frm]
        R.shuffle(others)
        # the gap takes the formal word; the informal word and two unrelated formal words are wrong
        sent = s.replace("____d", "____ed") if False else s
        ans = frm
        wr = [inf] + others[:3]
        it = mcq("Which word or words would make this sentence more formal?%s" % q(sent), ans, wr,
                 "<b>%s</b> is the formal way of saying '%s'." % (frm, inf))
        if it and "____d" in s:
            it["q"] = it["q"].replace("____d", "____")
            it["c"] = [x + ("d" if x.endswith("e") else "ed") if x == frm else x for x in it["c"]]
            return None
        return it
    if k == "pair":
        inf, frm, s = R.choice(FORMAL)
        others = [x[1] for x in FORMAL if x[1] != frm]
        R.shuffle(others)
        return mcq("Which word is a more formal way of saying <b>%s</b>?" % inf, frm, others[:3], "<b>%s</b> means the same as '%s' but is more formal." % (frm, inf))
    if k == "sent":
        n = R.choice(NAMES)
        opts = [("We would be grateful if you could reply by Friday.", True), ("Can you get back to us by Friday?", False),
                ("Let us know by Friday, OK?", False), ("Reply by Friday, yeah?", False)]
        if R.random() < 0.5:
            opts = [("Visitors are requested not to feed the animals.", True), ("Don't feed the animals, guys!", False),
                    ("Please don't give the animals any of your food, OK?", False), ("No feeding the animals, thanks!", False)]
        good = [o for o, f in opts if f][0]
        return mcq("Which sentence is the most formal?", good, [o for o, f in opts if not f],
                   "Formal writing avoids contractions (don't), chatty words (OK, guys, yeah) and uses polite, impersonal phrases: <b>%s</b>" % good)
    if k == "subj":
        s, a, wr = R.choice([("If I ____ you, I would apologise.", "were", ["was", "am", "be"]),
                             ("The head teacher insists that every pupil ____ a hat on sunny days.", "wear", ["wears", "wore", "wearing"]),
                             ("It is essential that the gate ____ closed at all times.", "be", ["is", "was", "being"]),
                             ("If she ____ taller, she could reach the shelf.", "were", ["was", "is", "be"]),
                             ("The doctor recommended that he ____ in bed for two days.", "stay", ["stays", "stayed", "staying"]),
                             ("I demand that he ____ the money at once.", "return", ["returns", "returned", "returning"]),
                             ("If it ____ not for the rain, we would have won.", "were", ["was", "is", "be"])])
        return mcq("Which verb completes this sentence in the subjunctive form?%s" % q(s), a, wr,
                   "The subjunctive is used in formal writing for wishes, conditions that are not true, and demands: <b>%s</b>." % a)
    if k == "tag":
        a, b = R.choice(CASUAL)
        return mcq("Which word or phrase is a more formal way of writing <b>%s</b>?" % a, b, [x[0] for x in CASUAL if x[0] != a][:3],
                   "'%s' is informal. In formal writing, use <b>%s</b>." % (a, b))
    return None


# ============================================================ colons, semi-colons, dashes, hyphens
COLON = [("We need three things for the recipe", ["flour", "eggs", "sugar"]), ("Pack the following items", ["a torch", "a map", "a water bottle"]),
         ("The zoo has some rare animals", ["snow leopards", "red pandas", "tapirs"]), ("Our class visited three countries", ["France", "Spain", "Italy"]),
         ("Bring these to the swimming gala", ["a towel", "goggles", "a swimming hat"]), ("There are four seasons", ["spring", "summer", "autumn", "winter"]),
         ("The garden was full of birds", ["robins", "sparrows", "blue tits"]), ("You will need some tools", ["a hammer", "nails", "a saw"]),
         ("Three pupils were chosen", ["Amy", "Omar", "Ruby"]), ("The shop sold everything for a picnic", ["sandwiches", "crisps", "lemonade"]),
         ("Grandad grows several vegetables", ["carrots", "beans", "potatoes"]), ("The museum has three floors", ["the dinosaur hall", "the space gallery", "the café"]),
         ("Our team needs new kit", ["shirts", "shorts", "socks"]), ("These animals live in the rainforest", ["jaguars", "toucans", "tree frogs"]),
         ("The recipe uses three fruits", ["apples", "pears", "plums"]), ("We visited three castles", ["Conwy", "Caernarfon", "Harlech"]),
         ("The kit contains everything you need", ["a tent", "two sleeping bags", "a stove"]), ("Please bring the following", ["a pencil", "a ruler", "a rubber"]),
         ("The band played three songs", ["a ballad", "a rock song", "a lullaby"]), ("Our school has four houses", ["Oak", "Ash", "Beech", "Willow"])]
SEMI = [("It was pouring with rain", "the match was cancelled"), ("Lily loves reading", "her brother prefers football"), ("The sun had set", "the sky was turning pink"),
        ("We missed the bus", "we had to walk to school"), ("Cats can see in the dark", "they have special eyes"), ("The test was difficult", "everyone did their best"),
        ("The shop was closed", "we went to the market instead"), ("Some animals hibernate", "others migrate"), ("I was exhausted", "I went straight to bed"),
        ("The bridge was icy", "the cars drove slowly"), ("Owls hunt at night", "hawks hunt during the day"), ("The film was long", "nobody got bored"),
        ("The alarm rang", "everyone left the building calmly"), ("Mia practised every day", "she became a brilliant pianist"),
        ("The cake smelled delicious", "we could not wait to eat it"), ("The path was steep", "we stopped to rest halfway"),
        ("Some people love winter", "others prefer the summer"), ("The river had burst its banks", "the fields were flooded"),
        ("The shop sold out of bread", "we bought rolls instead"), ("My brother is tall", "my sister is even taller"),
        ("It was a hot day", "the beach was crowded"), ("The lights went out", "the children screamed")]
HYPH = [("man-eating shark", "a shark that eats people", "a man eating shark", "a man who is eating some shark"),
        ("little-used path", "a path that is not used much", "little used path", "a small used path"),
        ("re-cover the chair", "put a new cover on the chair", "recover the chair", "get the chair back"),
        ("re-sign the contract", "sign the contract again", "resign", "leave a job"),
        ("fast-moving river", "a river that moves fast", "fast moving river", "a river that is fast and moving"),
        ("well-known author", "an author many people know", "well known author", "an author who is well and known"),
        ("ten-year-old boys", "boys who are ten years old", "ten year old boys", "ten boys who are a year old"),
        ("hard-working pupil", "a pupil who works hard", "hard working pupil", "a pupil who finds working hard"),
        ("old-fashioned clothes", "clothes in an old style", "old fashioned clothes", "old clothes that are fashioned")]


EXPL = ["There was only one problem: we had forgotten the tickets.", "The match was cancelled: the pitch was flooded.", "I couldn't sleep: the dog barked all night.",
        "Mum was delighted: she had won first prize.", "We had to turn back: the bridge was closed.", "The plants died: nobody had watered them.",
        "The room fell silent: the head teacher had arrived.", "Sam was soaked: he had forgotten his umbrella.", "The shop was empty: everyone was at the parade.",
        "Our picnic was ruined: ants had found the sandwiches.", "The bus was late: there had been an accident.", "Grace was proud: she had finished the marathon.",
        "The cake tasted strange: Dad had used salt instead of sugar.", "We left early: a storm was coming.", "The library was closed: it was a bank holiday."]


def lst(xs):
    return ", ".join(xs[:-1]) + " and " + xs[-1]


def col_new(R, lv):
    k = R.choice(TIER(lv, ("colon", "semi", "which"), ("colon", "semi", "which", "hyph", "dash", "pdash", "why"), ("colon", "semi", "which", "hyph", "dash", "mark", "pdash", "why")))
    if k == "why":
        if R.random() < 0.5:
            intro, xs = R.choice(COLON)
            s_ = "%s: %s." % (intro, lst(xs))
            ans = "to introduce a list"
        else:
            s_ = R.choice(EXPL)
            ans = "to introduce an explanation"
        return mcq("Why is a colon used in this sentence?%s" % q(s_), ans,
                   [x for x in ("to introduce a list", "to introduce an explanation", "to show possession", "to separate items in a list", "to mark direct speech") if x != ans],
                   "Here the colon is used <b>%s</b>. The words before it make a complete clause." % ans)
    if k == "pdash":
        a, r, b = R.choice(REL)
        good = "%s – %s – %s." % (a, r, b)
        w = r.split()
        b1 = "%s %s – %s – %s." % (a, w[0], " ".join(w[1:]), b)
        b2 = "%s – %s %s." % (a, r, b)
        b3 = "– %s %s – %s." % (a, r, b)
        return mcq("Which sentence uses dashes correctly to show parenthesis?", good, [b1, b2, b3],
                   "The extra information (<b>%s</b>) goes between a pair of dashes; the sentence still makes sense without it." % r)
    if k == "colon":
        intro, xs = R.choice(COLON)
        xs = list(xs)
        R.shuffle(xs)
        good = "%s: %s." % (intro, lst(xs))
        w = intro.split()
        b1 = "%s: %s %s." % (" ".join(w[:2]), " ".join(w[2:]), lst(xs))
        b2 = "%s %s: %s." % (intro, xs[0], lst(xs[1:]) if len(xs) > 2 else xs[1])
        b3 = "%s %s." % (intro, lst(xs))
        return mcq("Which sentence uses a colon correctly?", good, [b1, b2, b3],
                   "A colon introduces a list. The part before it must be a complete clause: <b>%s</b>" % good)
    if k == "semi":
        a, b = R.choice(SEMI)
        good = "%s; %s." % (a, b)
        w = a.split()
        b1 = "%s; %s %s." % (" ".join(w[:2]), " ".join(w[2:]), b)
        bw = b.split()
        b2 = "%s %s; %s." % (a, bw[0], " ".join(bw[1:]))
        b3 = "%s, %s." % (a, b)
        return mcq("Which sentence uses a semi-colon correctly?", good, [b1, b2, b3],
                   "A semi-colon joins two closely related main clauses; each side must make sense on its own: <b>%s</b>" % good)
    if k == "which":
        if R.random() < 0.5:
            intro, xs = R.choice(COLON)
            s = "%s ____ %s." % (intro, lst(xs))
            return mcq("Which punctuation mark should go in the gap?%s" % q(s), "a colon", ["a semi-colon", "a hyphen", "a question mark"],
                       "The words before the gap are a complete clause introducing a list, so use <b>a colon</b>.")
        a, b = R.choice(SEMI)
        s = "%s ____ %s." % (a, b)
        return mcq("Which punctuation mark could go in the gap to join these two main clauses?%s" % q(s), "a semi-colon", ["a comma", "a hyphen", "an apostrophe"],
                   "Two main clauses can be joined with <b>a semi-colon</b> (a comma on its own is not strong enough).")
    if k == "hyph":
        good, mean, bad, badmean = R.choice(HYPH)
        if R.random() < 0.5:
            return mcq("What does <b>%s</b> mean?" % good, mean, [badmean, "something that is " + bad.split()[-1] + " and " + bad.split()[0], "the opposite of " + mean],
                       "The hyphen joins the words into one idea: <b>%s</b> means %s." % (good, mean))
        return mcq("Which phrase needs a hyphen to mean <b>%s</b>?" % mean, good, [bad, good.replace("-", " - "), good.split("-")[0] + "-" + good.split("-")[1].replace(" ", "-")],
                   "<b>%s</b>: the hyphen shows that the words go together, so the meaning is clear." % good)
    if k == "dash":
        a, b = R.choice(SEMI)
        good = "%s – %s." % (a, b)
        return mcq("Which punctuation mark is being used to separate the two main clauses?%s" % q(good), "a dash", ["a hyphen", "a comma", "a colon"],
                   "The longer line with a space each side is <b>a dash</b>. A dash can separate two main clauses, like a semi-colon. A hyphen is shorter and joins words.")
    if k == "mark":
        good, mean, bad, badmean = R.choice(HYPH)
        return mcq("Which punctuation mark is used in <b>%s</b>?" % good, "a hyphen", ["a dash", "a colon", "a semi-colon"],
                   "The short mark that joins words together is <b>a hyphen</b>.")
    return None


# ============================================================ inverted commas (new kinds)
SPEECH = [("Where are my trainers", "?"), ("I can't find my coat", "."), ("Watch out for the puddle", "!"), ("Can I have a biscuit", "?"), ("The bus is late again", "."),
          ("What a fantastic goal", "!"), ("Have you seen my dog", "?"), ("We are going to the beach tomorrow", "."), ("Hurry up or we'll miss the train", "!"),
          ("Is it time for lunch yet", "?"), ("I have finished my painting", "."), ("Who left the gate open", "?"), ("Stop that noise at once", "!"),
          ("My tooth fell out at breakfast", "."), ("Why is the sky blue", "?"), ("I love strawberry ice cream", ".")]
VERBS = {"?": ["asked", "wondered"], ".": ["said", "explained", "replied", "whispered"], "!": ["shouted", "cried", "yelled"]}


REPORT = [("I am tired", "{he} was tired"), ("I like football", "{he} liked football"), ("I can swim", "{he} could swim"),
          ("I will help", "{he} would help"), ("I have lost my key", "{he} had lost {his} key"), ("I am going to the park", "{he} was going to the park"),
          ("We are late", "they were late"), ("I want a drink", "{he} wanted a drink"), ("I saw a fox", "{he} had seen a fox"),
          ("I don't know the answer", "{he} didn't know the answer"), ("I will be ten tomorrow", "{he} would be ten the next day"),
          ("I live near the school", "{he} lived near the school"), ("I am reading a book", "{he} was reading a book")]


def ic_more(R, lv):
    from uk_sats_var import he as _he
    n, m = R.sample(NAMES, 2)
    k = R.choice(("who", "reported", "direct", "count"))
    if k == "who":
        s, e = R.choice(SPEECH)
        v = R.choice(VERBS[e])
        sent = "“%s%s” %s %s, looking at %s." % (s, "," if e == "." else e, v, n, m)
        return mcq("Who is speaking in this sentence?%s" % q(sent), n, [m, "%s and %s" % (n, m), "nobody: it is reported speech"],
                   "The reporting clause tells us who spoke: '%s %s'. <b>%s</b> is speaking." % (v, n, n))
    d, r = R.choice(REPORT)
    h = _he(n)
    rr = r.format(he=h, his="her" if h == "she" else "his")
    if k == "reported":
        good = "%s said that %s." % (n, rr)
        bad = ["%s said that “%s.”" % (n, d), "%s said, “%s.”" % (n, d), "%s said that %s." % (n, d[0].lower() + d[1:] if d.startswith("I ") is False else d)]
        if bad[2] == good:
            return None
        return mcq("Which sentence is <b>reported speech</b>?", good, bad,
                   "Reported speech has no inverted commas and changes the words (I → %s, present → past): <b>%s</b>" % (h, good))
    if k == "direct":
        good = "%s said, “%s.”" % (n, d)
        bad = ["%s said that %s." % (n, rr), "%s said “%s”." % (n, d), "%s said, %s." % (n, d)]
        return mcq("Which sentence is <b>direct speech</b> punctuated correctly?", good, bad,
                   "Direct speech uses the exact words inside inverted commas, with a comma after the reporting clause: <b>%s</b>" % good)
    s, e = R.choice(SPEECH)
    v = R.choice(VERBS[e])
    sent = "“%s%s” %s %s." % (s, "," if e == "." else e, v, n)
    c = len(s.split())
    return mcq("How many words are actually spoken in this sentence?%s" % q(sent), str(c), [str(c + 2), str(c + 1), str(c - 1)],
               "Count only the words inside the inverted commas: <b>%d</b>." % c)


def ic_new(R, lv):
    k = R.choice(TIER(lv, ("after", "before"), ("after", "before", "split"), ("after", "before", "split", "which")))
    s, e = R.choice(SPEECH)
    n = R.choice(NAMES)
    v = R.choice(VERBS[e])
    if k == "after":
        good = "“%s%s” %s %s." % (s, "," if e == "." else e, v, n)
        b1 = "“%s%s %s %s.”" % (s, "," if e == "." else e, v, n)
        b2 = "“%s”%s %s %s." % (s, "," if e == "." else e, v, n)
        b3 = "%s%s %s %s." % (s, "," if e == "." else e, v, n)
        return mcq("Which sentence is punctuated correctly?", good, [b1, b2, b3],
                   "The spoken words and their punctuation go inside the inverted commas. A statement ends with a comma before '%s'. <b>%s</b>" % (v, good))
    if k == "before":
        good = "%s %s, “%s%s”" % (n, v, s, e)
        b1 = "%s %s “%s%s”" % (n, v, s, e)
        b2 = "%s %s, “%s”%s" % (n, v, s, e)
        b3 = "%s %s, %s%s" % (n, v, s, e)
        return mcq("Which sentence is punctuated correctly?", good, [b1, b2, b3],
                   "Put a comma after the reporting clause, then open the inverted commas. The end punctuation goes inside: <b>%s</b>" % good)
    if k == "split":
        w = s.split()
        if len(w) < 5:
            return None
        cut = len(w) // 2
        a, b = " ".join(w[:cut]), " ".join(w[cut:])
        good = "“%s,” %s %s, “%s%s”" % (a, v, n, b, e)
        b1 = "“%s,” %s %s, “%s%s”" % (a, v, n, b[0].upper() + b[1:], e)
        b2 = "“%s” %s %s “%s%s”" % (a, v, n, b, e)
        b3 = "“%s, %s %s, %s%s”" % (a, v, n, b, e)
        return mcq("Which sentence is punctuated correctly?", good, [b1, b2, b3],
                   "When speech is split, close the inverted commas before the reporting clause and open them again after it. The second part does not need a capital letter: <b>%s</b>" % good)
    if k == "which":
        good = "“%s%s” %s %s." % (s, "," if e == "." else e, v, n)
        w = s.split()
        return mcq("In this sentence, which words are the exact words spoken?%s" % q(good), s, ["%s %s %s" % (s, v, n), " ".join(w[1:]) + " " + v, "%s %s %s" % (" ".join(w[:-2]), v, n)],
                   "The words inside the inverted commas are the spoken words: <b>%s</b>." % s)
    return None


# ============================================================ phrases and adverbials
FRONT = ["After lunch", "Later that day", "Without warning", "As quickly as possible", "Every morning", "Before the match", "In the distance",
         "Just before midnight", "Once a week", "Very carefully", "Under the old bridge", "On Saturday", "Silently", "Despite the rain", "At the end of the day"]
MAINC = ["we packed our bags", "the children ran outside", "a fox crept across the garden", "Grandad told us a story", "the bell began to ring",
         "everyone cheered", "the team gathered on the pitch", "we heard a strange noise", "the cat climbed onto the roof", "Mum checked the tickets",
         "the boat drifted towards the shore", "the class lined up", "a storm swept across the hills", "the shop owner opened the doors"]
PREP = [("The cat slept", "under the kitchen table"), ("We had a picnic", "beside the river"), ("Ella hid the present", "behind the sofa"),
        ("The plane flew", "above the clouds"), ("A spider was hiding", "inside my shoe"), ("We walked", "through the dark forest"),
        ("The children played", "after school"), ("Dad parked", "opposite the library"), ("The ball rolled", "down the steep hill"),
        ("Leo waited", "outside the dentist's"), ("The owl perched", "on a branch"), ("We swam", "across the lake")]
NOUNP = [("the tall oak tree by the gate", "tree"), ("a shiny red bike with a bell", "bike"), ("my best friend from school", "friend"),
         ("an enormous plate of spaghetti", "plate"), ("the old man with a walking stick", "man"), ("a tiny kitten in a basket", "kitten"),
         ("the dusty books on the top shelf", "books"), ("a cold glass of lemonade", "glass")]


def ph_new(R, lv):
    k = R.choice(TIER(lv, ("which", "comma"), ("which", "comma", "prep", "head"), ("which", "comma", "prep", "head", "advb")))
    if k in ("which", "comma"):
        f, m = R.choice(FRONT), R.choice(MAINC)
        good = "%s, %s." % (f, m)
        if k == "comma":
            fw = f.split()
            mw = m.split()
            b1 = "%s %s." % (f, m)
            b2 = "%s, %s %s." % (fw[0], " ".join(fw[1:]), m) if len(fw) > 1 else "%s %s, %s." % (f, mw[0], " ".join(mw[1:]))
            b3 = "%s %s, %s." % (f, mw[0], " ".join(mw[1:]))
            return mcq("Which sentence uses a comma correctly after a fronted adverbial?", good, [b1, b2, b3],
                       "'%s' is a fronted adverbial, so it is followed by a comma: <b>%s</b>" % (f, good))
        m2, f2 = R.choice(MAINC), R.choice(FRONT)
        other = ["%s %s." % (cap(m2), f2[0].lower() + f2[1:]), "%s and %s." % (cap(R.choice(MAINC)), R.choice(MAINC)), cap(R.choice(MAINC)) + "."]
        it = mcq("Which sentence starts with a fronted adverbial?", good, other, "<b>%s</b> tells us when, where or how and comes at the front of the sentence." % f)
        if it:
            it["key"] = "|".join(sorted(other))
        return it
    if k == "prep":
        a, p = R.choice(PREP)
        sent = "%s %s." % (a, p)
        w = a.split()
        return mcq("Which words in this sentence are a prepositional phrase?%s" % q(sent), p, [a, " ".join(w[-2:]), p.split()[0]],
                   "A prepositional phrase starts with a preposition: <b>%s</b>." % p)
    if k == "head":
        np_, h = R.choice(NOUNP)
        ws = [w for w in np_.split() if w != h and w not in ("the", "a", "an", "my", "of", "with", "in", "on", "by", "from")]
        R.shuffle(ws)
        return mcq("What is the main noun in the noun phrase <b>%s</b>?" % np_, h, ws[:3] if len(ws) >= 3 else ws + ["the"],
                   "The whole phrase is built around the noun <b>%s</b>; the other words tell us more about it." % h)
    if k == "advb":
        f = R.choice(FRONT)
        kind = {"After lunch": "when", "Later that day": "when", "Without warning": "how", "As quickly as possible": "how", "Every morning": "how often",
                "Before the match": "when", "In the distance": "where", "Just before midnight": "when", "Once a week": "how often", "Very carefully": "how",
                "Under the old bridge": "where", "On Saturday": "when", "Silently": "how", "Despite the rain": "despite what", "At the end of the day": "when"}[f]
        if kind == "despite what":
            return None
        return mcq("What does the fronted adverbial <b>%s</b> tell us?" % f, kind, [x for x in ("when", "where", "how", "how often") if x != kind],
                   "<b>%s</b> tells us %s the action happened." % (f, kind))
    return None


CONTR = [("do not", "don't"), ("can not", "can't"), ("will not", "won't"), ("I am", "I'm"), ("they are", "they're"), ("we have", "we've"), ("she is", "she's"),
         ("it is", "it's"), ("should not", "shouldn't"), ("could have", "could've"), ("you will", "you'll"), ("he would", "he'd"), ("we are", "we're"),
         ("does not", "doesn't"), ("did not", "didn't"), ("I have", "I've"), ("they had", "they'd"), ("were not", "weren't"), ("would not", "wouldn't"), ("let us", "let's")]


def ap_new(R, lv):
    k = R.choice(TIER(lv, ("contr", "plural"), ("contr", "plural", "poss"), ("contr", "plural", "poss")))
    if k == "contr":
        full, c = R.choice(CONTR)
        i = c.index("'")
        bad1 = c.replace("'", "")
        bad2 = c[:i - 1] + "'" + c[i - 1] + c[i + 1:] if i > 1 else c + "'"
        bad3 = c[:i] + c[i + 1:i + 2] + "'" + c[i + 2:] if i + 2 <= len(c) else c.replace("'", "") + "'"
        return mcq("Which is the correct contraction of <b>%s</b>?" % full, c, [bad1, bad2, bad3],
                   "The apostrophe goes where the missing letters were: %s → <b>%s</b>." % (full, c), cs=True)
    if k == "plural":
        things = R.choice([("apples", "£1 a bag"), ("tomatoes", "50p each"), ("bananas", "30p each"), ("cakes", "£2 each"), ("books", "half price"), ("plants", "£3 each"),
                           ("pears", "40p each"), ("eggs", "£1.50 a box"), ("melons", "£1 each"), ("mugs", "£4 each")])
        good = "%s for sale: %s." % (cap(things[0]), things[1])
        bad = ["%s for sale: %s." % (cap(things[0][:-1]) + "'s", things[1]), "%s for sale: %s." % (cap(things[0]) + "'", things[1]),
               "%s for sale: %s." % (cap(things[0][:-1]) + "'" + things[0][-1], things[1])]
        return mcq("Which sign is punctuated correctly?", good, bad,
                   "Plurals do not need an apostrophe: <b>%s</b>. An apostrophe is only for missing letters or possession." % things[0])
    if k == "poss":
        n1, n2 = R.sample(NAMES, 2)
        item = R.choice(("bike", "coat", "lunchbox", "pencil case", "football", "scarf"))
        good = "%s's %s is next to %s's." % (n1, item, n2)
        bad = ["%ss %s is next to %ss." % (n1, item, n2), "%s's %s is next to %ss." % (n1, item, n2), "%s' %s is next to %s's." % (n1, item, n2) if not n1.endswith("s") else "%s %s is next to %s's." % (n1, item, n2)]
        return mcq("Which sentence uses apostrophes correctly?", good, bad, "Each name needs 's to show possession: <b>%s</b>" % good, cs=True)
    return None


# ============================================================ units
EN = "uk_eng_y%s"


def u_word_classes(G):
    sets = run(G, H("uk_eng_y6a", "u_word_classes", 3), H("uk_eng_y4a", "u_det_pron", 2), P11(E1.word_classes, ["which", "what", "dual"], 4),
               H("uk_eng_y2", "u_nouns2", 1, hi=0.4))
    return dict(short="Word Classes", title="KS2 SATs GPS: Word Classes",
                meta="KS2 SATs grammar practice: 1000 questions on nouns, verbs, adjectives, adverbs, pronouns, prepositions, determiners and conjunctions, with explanations.",
                kb="The job in the sentence decides the class",
                ks="Check how the word is used. The same word can be a noun, verb or adjective in different sentences.",
                std="Recognise and name word classes: nouns, verbs, adjectives, adverbs, pronouns, possessive pronouns, prepositions, determiners and conjunctions",
                body=lesson("<p>Every word in a sentence has a word class. Ask what job it is doing: a <b>noun</b> names, a <b>verb</b> is an action or state, an <b>adjective</b> describes a noun, "
                            "an <b>adverb</b> describes a verb (how, when, where), a <b>pronoun</b> replaces a noun, a <b>preposition</b> shows position or time, "
                            "a <b>determiner</b> comes before a noun (the, a, my, some) and a <b>conjunction</b> joins clauses.</p>",
                            [("We played <u>after</u> lunch.", ["after is followed by a noun."], "preposition"), ("We played <u>after</u> the rain stopped.", ["after is followed by a clause."], "conjunction")],
                            ["Deciding the class from the word alone.", "Mixing up determiners (my coat) and pronouns (it is mine).", "Thinking every -ly word is an adverb (friendly is an adjective)."]),
                faq=[("What is a determiner?", "A word before a noun showing which one or how many: the, a, an, this, my, some, every, two."),
                     ("Can a word belong to more than one class?", "Yes. 'Light' can be a noun, a verb or an adjective."),
                     ("How are word classes tested?", "Usually by underlining a word and asking for its class, or asking you to find a word of a class.")],
                sets=sets)


def u_sentence_types(G):
    sets = run(G, U(st_new, 6), H("uk_eng_y2", "u_sentence_types", 1, hi=0.5),
               H("uk_eng_y1", "u_q_ex", 1, hi=0.3))
    return dict(short="Sentence Types", title="KS2 SATs GPS: Statements, Questions, Commands and Exclamations",
                meta="KS2 SATs grammar practice: 1000 questions on the four sentence types – statements, questions, commands and exclamations – and how to punctuate them.",
                kb="Statement, question, command, exclamation",
                ks="Commands start with an imperative verb. In the SATs, exclamations start with What or How and contain a verb.",
                std="Identify and use sentences with different forms: statement, question, command and exclamation",
                body=lesson("<p>A <b>statement</b> tells (.). A <b>question</b> asks (?). A <b>command</b> tells someone to do something, usually starting with an imperative verb (Close the door.). "
                            "In the SATs an <b>exclamation</b> starts with <b>What</b> or <b>How</b>, contains a verb and ends with ! (What a mess you have made!).</p>",
                            [("How tall you have grown!", ["Starts with How, has a verb, ends with !"], "exclamation"),
                             ("How did you get here?", ["It asks something."], "question")],
                            ["Calling any sentence with ! an exclamation.", "Thinking every sentence starting with What or How is a question.", "Missing that 'Please sit down.' is a command."]),
                faq=[("Is 'Don't run!' an exclamation?", "No. It is a command, even though it ends with an exclamation mark."),
                     ("Does a question always start with a question word?", "No. 'Are you ready?' starts with a verb."),
                     ("What is an imperative verb?", "The bossy form of a verb used in commands: sit, stop, take, mix.")],
                sets=sets)


def u_clauses(G):
    sets = run(G, U(cl_new, 5), H("uk_eng_y6a", "u_clauses", 2), H("uk_eng_y6a", "u_relative", 1.5), H("uk_eng_y5a", "u_relative5", 1.5),
               H("uk_eng_y3a", "u_conjunctions3", 1, hi=0.5), P11(E1.grammar, ["conj"], 1))
    return dict(short="Clauses and Conjunctions", title="KS2 SATs GPS: Clauses, Conjunctions and Relative Clauses",
                meta="KS2 SATs grammar practice: 1000 questions on main and subordinate clauses, subordinating and coordinating conjunctions, relative clauses and relative pronouns.",
                kb="Main clause stands alone; subordinate does not",
                ks="A subordinate clause starts with a word such as because, when or although. A relative clause starts with who, which, where, whose or that.",
                std="Use and identify main and subordinate clauses, subordinating and coordinating conjunctions, relative clauses and relative pronouns",
                body=lesson("<p>A <b>main clause</b> makes sense on its own. A <b>subordinate clause</b> begins with a subordinating conjunction (because, when, if, although, until, while) "
                            "and does not make sense on its own. A <b>relative clause</b> adds information about a noun and begins with a relative pronoun (who, which, where, whose, that).</p>"
                            "<p>If the subordinate clause comes first, put a comma after it.</p>",
                            [("We stayed indoors because it was raining.", ["'because it was raining' cannot stand alone."], "subordinate clause: because it was raining"),
                             ("The girl who won the race is my cousin.", ["'who won the race' tells us which girl."], "relative clause: who won the race")],
                            ["Underlining only part of the clause.", "Thinking 'and' and 'but' start subordinate clauses (they join main clauses).", "Forgetting the comma after a fronted subordinate clause."]),
                faq=[("What is the difference between a phrase and a clause?", "A clause has a verb; a phrase does not."),
                     ("Can 'that' be a relative pronoun?", "Yes: 'the cake that Mum baked'."),
                     ("Which conjunctions are coordinating?", "for, and, nor, but, or, yet, so (FANBOYS).")],
                sets=sets)


def u_phrases(G):
    sets = run(G, U(ph_new, 4), H("uk_eng_y4a", "u_noun_phrases", 2), H("uk_eng_y4a", "u_fronted4", 2), H("uk_eng_y5a", "u_fronted", 2), H("uk_eng_y6a", "u_subject_object", 2),
               H("uk_eng_y3a", "u_adv_prep", 1.5), H("uk_eng_y2", "u_noun_phrases2", 1, hi=0.4), P11(E1.punctuation, ["front"], 1.5))
    return dict(short="Phrases, Adverbials, Subject and Object", title="KS2 SATs GPS: Noun Phrases, Adverbials, Subject and Object",
                meta="KS2 SATs grammar practice: 1000 questions on expanded noun phrases, fronted adverbials, prepositional phrases and the subject and object of a sentence.",
                kb="Who does it, what to, where and when",
                ks="The subject does the verb; the object has it done to it. A fronted adverbial comes first and is followed by a comma.",
                std="Use and identify noun phrases, adverbials and fronted adverbials, prepositional phrases, and the subject and object of a sentence",
                body=lesson("<p>A <b>noun phrase</b> is a group of words built around a noun (the tall oak tree by the gate). An <b>adverbial</b> tells how, when or where; "
                            "a <b>fronted adverbial</b> comes at the start of a sentence and is followed by a comma. The <b>subject</b> does the action; the <b>object</b> has it done to it.</p>",
                            [("After lunch, we went outside.", ["'After lunch' tells when and comes first."], "fronted adverbial"),
                             ("The dog chased the postman.", ["The dog did the chasing."], "subject: the dog; object: the postman")],
                            ["Forgetting the comma after a fronted adverbial.", "Mixing up the subject and the object in a passive sentence.", "Thinking a noun phrase must contain an adjective."]),
                faq=[("Is 'very quickly' an adverbial?", "Yes: a phrase that works like an adverb is an adverbial."),
                     ("What is a prepositional phrase?", "A phrase starting with a preposition: under the bridge, after school."),
                     ("Does every sentence have an object?", "No. 'The baby slept.' has no object.")],
                sets=sets)


def u_tenses(G):
    sets = run(G, H("uk_eng_y6a", "u_tenses", 4), H("uk_eng_y3a", "u_present_perfect", 2), H("uk_eng_y2", "u_tense2", 1, hi=0.4), H("uk_eng_y4a", "u_standard4", 1.5),
               P11(E1.grammar, ["irr", "tense"], 2))
    return dict(short="Verb Tenses", title="KS2 SATs GPS: Verb Tenses (Simple, Progressive and Perfect)",
                meta="KS2 SATs grammar practice: 1000 questions on the simple past and present, progressive forms, the present perfect and past perfect, and irregular verbs.",
                kb="Simple, progressive or perfect?",
                ks="Progressive: be + -ing (was playing). Perfect: have/has/had + past participle (has eaten, had left).",
                std="Use and identify verb forms: simple past and present, past and present progressive, present perfect and past perfect, and consistent tense",
                body=lesson("<p><b>Progressive</b> forms use a form of <i>be</i> + -ing: I am reading, they were running. <b>Perfect</b> forms use <i>have</i>, <i>has</i> or <i>had</i> + the past participle: "
                            "she has finished, we had left. The present perfect links the past to now; the past perfect shows something happened before another past event.</p>",
                            [("By the time we arrived, the film ____ (start).", ["It happened before another past event."], "had started"),
                             ("Look! It ____ (snow).", ["It is happening now."], "is snowing")],
                            ["Using the simple past (I have went) instead of the participle (I have gone).", "Mixing tenses in one sentence.", "Confusing was/were with have/had."]),
                faq=[("What is a past participle?", "The form used after have/has/had: eaten, gone, written, played."),
                     ("When do I use the present perfect?", "For something in the past that still matters now: I have lost my key (so I can't get in)."),
                     ("What is the past perfect?", "had + past participle, for an earlier past: She had left before I arrived.")],
                sets=sets)


def u_passive(G):
    sets = run(G, H("uk_eng_y6a", "u_passive", 4), H("uk_eng_y6a", "u_modals", 3), H("uk_eng_y5a", "u_modals5", 2), U(form_new, 1))
    return dict(short="Passive Voice and Modal Verbs", title="KS2 SATs GPS: Active and Passive Voice and Modal Verbs",
                meta="KS2 SATs grammar practice: 1000 questions on active and passive voice, modal verbs and adverbs of possibility, and the subjunctive form.",
                kb="Passive: the object comes first",
                ks="Passive = be + past participle (the window was broken by Tom). Modal verbs show how likely something is: will, must, might, could.",
                std="Use and identify the passive voice and modal verbs, including the subjunctive form in formal writing",
                body=lesson("<p>In the <b>active</b> voice the subject does the action (Tom broke the window). In the <b>passive</b> the thing affected becomes the subject (The window was broken by Tom). "
                            "<b>Modal verbs</b> (can, could, may, might, will, would, shall, should, must) show possibility, ability or obligation.</p>",
                            [("The cake was eaten by the dog.", ["was + past participle; the doer comes after 'by'."], "passive"),
                             ("Which shows the most certainty: might, could, will?", ["will is certain."], "will")],
                            ["Thinking any past-tense sentence is passive.", "Forgetting that the passive can leave out 'by …'.", "Mixing up might (possible) and must (certain or necessary)."]),
                faq=[("Why use the passive?", "When the doer is unknown or less important: 'The window has been broken.'"),
                     ("Is 'will' a modal verb?", "Yes. It shows certainty about the future."),
                     ("What is the subjunctive?", "A formal verb form: 'If I were you…', 'I insist that he leave.'")],
                sets=sets)


def u_formality(G):
    sets = run(G, U(form_new, 5), H("uk_eng_y6a", "u_standard", 2), H("uk_eng_y6a", "u_formal", 2), H("uk_eng_y4a", "u_standard4", 1.5),
               P11(E1.grammar, ["std", "agree"], 2))
    return dict(short="Standard English and Formality", title="KS2 SATs GPS: Standard English, Formal Language and the Subjunctive",
                meta="KS2 SATs grammar practice: 1000 questions on Standard English, subject–verb agreement, formal and informal vocabulary, and the subjunctive.",
                kb="Standard English: we were, I did, those books",
                ks="Avoid local forms such as 'we was' or 'I done'. Formal writing uses words like request, purchase and assist, and the subjunctive (If I were…).",
                std="Use Standard English forms of verbs and pronouns, and recognise vocabulary and structures for formal speech and writing, including the subjunctive",
                body=lesson("<p><b>Standard English</b> is the form used in writing and formal speech: <i>we were</i> (not we was), <i>I did</i> (not I done), <i>those books</i> (not them books). "
                            "<b>Formal</b> writing uses words such as request, purchase, require, and the subjunctive: <i>If I were you</i>; <i>I insist that he be on time</i>.</p>",
                            [("We ____ late. (was/were)", ["We is plural."], "were"), ("Which is more formal: buy or purchase?", ["purchase is used in formal writing."], "purchase")],
                            ["Using 'should of' instead of 'should have'.", "Using 'was' with plural subjects.", "Thinking long words are always more formal."]),
                faq=[("Is Standard English the same as formal English?", "Not quite. Informal chat can still be Standard English; formal writing is always Standard English."),
                     ("What is a question tag?", "A short question at the end ('isn't it?'). It is informal."),
                     ("Why 'If I were', not 'If I was'?", "In formal writing the subjunctive 'were' is used for things that are not true.")],
                sets=sets)


def u_commas(G):
    sets = run(G, H("uk_eng_y5b", "u_commas", 2.5), H("uk_eng_y6b", "u_parenthesis", 2.5), H("uk_eng_y5a", "u_parenthesis5", 2), H("uk_eng_y2", "u_commas2", 1, hi=0.4),
               P11(E1.punctuation, ["caps", "lists", "endp", "front"], 3))
    return dict(short="Capital Letters, Full Stops and Commas", title="KS2 SATs GPS: Capital Letters, Full Stops, Commas and Brackets",
                meta="KS2 SATs punctuation practice: 1000 questions on capital letters, full stops, commas in lists, after fronted adverbials and to clarify meaning, and parenthesis.",
                kb="Commas separate; brackets add extra",
                ks="Use commas in lists, after fronted adverbials and to avoid ambiguity. Brackets, dashes or commas can add extra information (parenthesis).",
                std="Use capital letters, full stops, commas for lists and after fronted adverbials, commas to clarify meaning, and brackets, dashes or commas for parenthesis",
                body=lesson("<p>Use a <b>comma</b> between items in a list, after a fronted adverbial (After lunch, we…) and to make meaning clear (Let's eat, Grandma!). "
                            "<b>Parenthesis</b> is extra information added with brackets, dashes or a pair of commas: My aunt (who lives in Wales) is visiting.</p>",
                            [("Let's eat Grandma! / Let's eat, Grandma!", ["The comma shows Grandma is being spoken to."], "Let's eat, Grandma!"),
                             ("My brother (who is ten) plays chess.", ["The brackets add extra information."], "parenthesis")],
                            ["Using a comma to join two main clauses (a comma splice).", "Putting a comma before 'and' in a short list.", "Using only one comma for parenthesis."]),
                faq=[("What is parenthesis?", "A word or phrase added to a sentence as extra information, marked off by brackets, dashes or commas."),
                     ("Do I need a comma before 'and' in a list?", "Usually not in the KS2 tests: apples, pears and plums."),
                     ("Can a sentence make sense without the parenthesis?", "Yes: that is a good test.")],
                sets=sets)


def u_apostrophes(G):
    sets = run(G, U(ap_new, 2), H("uk_eng_y6b", "u_apostrophes", 4), H("uk_eng_y4a", "u_plural_possessive", 2), H("uk_eng_y2", "u_apostrophes2", 1, hi=0.4),
               P11(E1.punctuation, ["poss", "contr", "its", "apos_plural"], 4))
    return dict(short="Apostrophes", title="KS2 SATs GPS: Apostrophes for Contraction and Possession",
                meta="KS2 SATs punctuation practice: 1000 questions on apostrophes for missing letters and for possession, singular and plural, its and it's.",
                kb="Missing letters or belonging",
                ks="Contractions: do not → don't. Possession: one dog's bowl, two dogs' bowls, the children's toys. 'Its' (belonging) has no apostrophe.",
                std="Use apostrophes to mark contracted forms and singular and plural possession",
                body=lesson("<p>An apostrophe shows <b>missing letters</b> (can't, we'll, it's) or <b>possession</b>. For one owner add <b>'s</b> (the girl's coat). For plural owners ending in s add only <b>'</b> "
                            "(the girls' coats). For plurals not ending in s add <b>'s</b> (the children's toys).</p>",
                            [("the bikes of the two boys", ["boys is plural and ends in s."], "the boys' bikes"), ("it is raining", ["'it is' contracts to it's."], "It's raining.")],
                            ["Using an apostrophe for plurals (apple's for sale).", "Writing it's for 'belonging to it'.", "Putting the apostrophe in the wrong place in plurals."]),
                faq=[("Its or it's?", "it's = it is / it has. its = belonging to it."),
                     ("What about names ending in s?", "Both James's and James' are accepted, but James's is more common in tests."),
                     ("Does 'won't' follow the rule?", "It is unusual: will not → won't.")],
                sets=sets)


def u_speech(G):
    sets = run(G, U(ic_new, 4), U(ic_more, 3), H("uk_eng_y6b", "u_speech", 2), H("uk_eng_y4a", "u_speech4", 2), H("uk_eng_y3a", "u_inverted_commas3", 1, hi=0.5),
               P11(E1.punctuation, ["speech"], 2))
    return dict(short="Inverted Commas", title="KS2 SATs GPS: Inverted Commas and Direct Speech",
                meta="KS2 SATs punctuation practice: 1000 questions on punctuating direct speech with inverted commas, reporting clauses and split speech.",
                kb="Spoken words and their punctuation go inside",
                ks="Open the inverted commas, write the words with their punctuation, close them, then the reporting clause. Start each new speaker on a new line.",
                std="Use inverted commas and other punctuation to indicate direct speech",
                body=lesson("<p>In direct speech, the exact spoken words go inside <b>inverted commas</b>, together with their own punctuation: “Can I come?” asked Sam. "
                            "If the reporting clause comes first, put a comma before the inverted commas: Sam asked, “Can I come?”</p>",
                            [("Sam said I'm hungry", ["Put the spoken words and the comma inside."], "“I'm hungry,” said Sam."),
                             ("“Hurry up,” said Mum, “or we'll be late.”", ["Split speech: the second part has no capital."], "correct")],
                            ["Putting the comma or question mark outside the inverted commas.", "Using a capital letter after split speech.", "Forgetting the comma after 'said' when the reporting clause comes first."]),
                faq=[("Are inverted commas the same as speech marks?", "Yes. The tests call them inverted commas."),
                     ("Do I use single or double inverted commas?", "Either, as long as you are consistent."),
                     ("What is a reporting clause?", "The part that tells who is speaking: said Mum, asked Sam.")],
                sets=sets)


def u_colons(G):
    sets = run(G, U(col_new, 5), H("uk_eng_y6b", "u_colons", 2.5), H("uk_eng_y6b", "u_hyphens", 2), H("uk_eng_y5a", "u_parenthesis5", 1), H("uk_eng_y6b", "u_parenthesis", 1))
    return dict(short="Colons, Semi-colons, Dashes and Hyphens", title="KS2 SATs GPS: Colons, Semi-colons, Dashes and Hyphens",
                meta="KS2 SATs punctuation practice: 1000 questions on colons before lists, semi-colons and dashes between clauses, hyphens to avoid ambiguity, and bullet points.",
                kb="Colon: list follows. Semi-colon: two clauses",
                ks="A colon comes after a complete clause to introduce a list. A semi-colon or dash joins two related main clauses. A hyphen joins words.",
                std="Use colons to introduce a list, semi-colons, colons or dashes to mark the boundary between independent clauses, and hyphens to avoid ambiguity",
                body=lesson("<p>A <b>colon</b> introduces a list or an explanation, after a complete clause. A <b>semi-colon</b> joins two closely related main clauses. "
                            "A <b>dash</b> can also separate clauses or add extra information. A <b>hyphen</b> joins words to make meaning clear: a man-eating shark.</p>",
                            [("Pack the following items: a torch, a map and a drink.", ["The part before the colon is a complete clause."], "correct colon"),
                             ("It was raining; we stayed in.", ["Both sides are main clauses."], "correct semi-colon")],
                            ["Putting a colon in the middle of a clause (We need: eggs…).", "Using a semi-colon where one side is not a main clause.", "Mixing up dashes (longer, with spaces) and hyphens."]),
                faq=[("Can a colon go before a single item?", "Yes, if it explains: 'There was one problem: the rain.'"),
                     ("When do I use semi-colons in lists?", "When the items are long phrases that already contain commas."),
                     ("What is the difference between a hyphen and a dash?", "A hyphen (-) joins words. A dash (–) separates parts of a sentence.")],
                sets=sets)


UNITS = [("word-classes", 1, u_word_classes, "Grammar"),
         ("sentence-types", 2, u_sentence_types, "Grammar"),
         ("clauses-and-conjunctions", 3, u_clauses, "Grammar"),
         ("phrases-adverbials-subject-and-object", 4, u_phrases, "Grammar"),
         ("verb-tenses", 5, u_tenses, "Grammar"),
         ("passive-voice-and-modal-verbs", 6, u_passive, "Grammar"),
         ("standard-english-and-formality", 7, u_formality, "Grammar"),
         ("capital-letters-full-stops-and-commas", 8, u_commas, "Punctuation"),
         ("apostrophes", 9, u_apostrophes, "Punctuation"),
         ("inverted-commas", 10, u_speech, "Punctuation"),
         ("colons-semi-colons-dashes-and-hyphens", 11, u_colons, "Punctuation")]
