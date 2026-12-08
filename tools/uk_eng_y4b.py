# -*- coding: utf-8 -*-
"""UK English Year 4 – cohesion and spelling (English Appendix 2, Year 4; Appendix 1, Years 3–4). All sentences written for this site."""
from uk_eng import item, lesson, q, cap

# ------------------------------------------------------------ pronouns and nouns for cohesion
# (first sentence, repeated words, second sentence with {X} at the start, pronoun, other noun phrase in the first sentence)
COH = [("Grandad bought a new bike.", "The bike", "{X} has a shiny bell.", "It", "Grandad"),
       ("Amira found a hedgehog in the garden.", "The hedgehog", "{X} was curled up in a ball.", "It", "Amira"),
       ("The twins entered the talent show.", "The twins", "{X} sang a funny song.", "They", "the talent show"),
       ("Mr Hughes opened the window.", "Mr Hughes", "{X} wanted some fresh air.", "He", "the window"),
       ("My aunt runs a bakery.", "My aunt", "{X} gets up at four o’clock every morning.", "She", "a bakery"),
       ("Dad planted some tomato seeds.", "The seeds", "{X} sprouted after a week.", "They", "Dad"),
       ("Zara wrote a letter to the council.", "Zara", "{X} asked for a new zebra crossing.", "She", "the council"),
       ("The storm damaged the old barn.", "The barn", "{X} lost half of its roof.", "It", "the storm"),
       ("Our class adopted a donkey.", "The donkey", "{X} lives at a farm in Devon.", "It", "our class"),
       ("The firefighters rescued a kitten.", "The firefighters", "{X} used a long ladder.", "They", "a kitten"),
       ("Harry dropped his ice cream.", "Harry", "{X} looked very sad.", "He", "his ice cream"),
       ("The volcano erupted last night.", "The volcano", "{X} sent ash high into the sky.", "It", "last night"),
       ("Gran sent me a parcel.", "Gran", "{X} had wrapped it in bright paper.", "She", "a parcel"),
       ("The explorers reached the cave.", "The explorers", "{X} lit their torches.", "They", "the cave"),
       ("My brother broke his arm.", "My brother", "{X} has to wear a cast for six weeks.", "He", "his arm"),
       ("Mum bought a new sofa.", "The sofa", "{X} is too big for the living room.", "It", "Mum"),
       ("The swans built a nest by the lake.", "The swans", "{X} took turns to sit on the eggs.", "They", "a nest"),
       ("Miss Patel read us a poem.", "Miss Patel", "{X} made the whole class laugh.", "She", "a poem"),
       ("Leo’s grandparents live in Scotland.", "Leo’s grandparents", "{X} keep sheep on a small farm.", "They", "Scotland"),
       ("The bridge was built in 1890.", "The bridge", "{X} is made of iron and stone.", "It", "1890"),
       ("Uncle Dev drives a taxi.", "Uncle Dev", "{X} knows every street in the city.", "He", "a taxi"),
       ("The children made a time capsule.", "The time capsule", "{X} will be opened in fifty years.", "It", "the children"),
       ("A robin landed on the fence.", "The robin", "{X} puffed up its red feathers.", "It", "the fence"),
       ("The astronauts returned to Earth.", "The astronauts", "{X} had spent six months in space.", "They", "Earth"),
       ("Olivia baked some muffins.", "The muffins", "{X} smelt of blueberries.", "They", "Olivia"),
       ("The queen visited our town.", "The queen", "{X} opened the new hospital.", "She", "our town"),
       ("My dad coaches a football team.", "My dad", "{X} trains them every Thursday.", "He", "a football team"),
       ("The penguins waddled to the water.", "The penguins", "{X} dived in one after another.", "They", "the water"),
       ("Sophie lost her library book.", "Sophie", "{X} searched everywhere for it.", "She", "her library book"),
       ("The old clock stopped at noon.", "The clock", "{X} had not been wound for days.", "It", "noon"),
       ("The farmer sold his pumpkins at the market.", "The pumpkins", "{X} were enormous.", "They", "the farmer"),
       ("Ethan joined the drama club.", "Ethan", "{X} wants to be an actor one day.", "He", "the drama club"),
       ("Our neighbours have a new puppy.", "Our neighbours", "{X} take it for walks three times a day.", "They", "a new puppy"),
       ("The bus broke down on the motorway.", "The bus", "{X} had to be towed to a garage.", "It", "the motorway"),
       ("My mum is a paramedic.", "My mum", "{X} helps people in emergencies.", "She", "a paramedic"),
       ("The scientists studied the glacier.", "The scientists", "{X} measured how fast it was melting.", "They", "the glacier")]
SUBJ = ["He", "She", "It", "They"]


def low(rep):
    return rep[0].lower() + rep[1:] if rep.split()[0] in ("The", "My", "Our", "A") else rep
# who or what does the pronoun refer to? (text with <u>pronoun</u>, answer, wrongs)
REF = [("Mia lent Tom her ruler because <u>he</u> had lost his.", "Tom", ["Mia", "the ruler", "Tom’s ruler"]),
       ("The dog chased the ball until <u>it</u> rolled into the pond.", "the ball", ["the dog", "the pond", "the dog’s lead"]),
       ("Jack told his sister that <u>she</u> had won the prize.", "his sister", ["Jack", "the prize", "Jack’s mum"]),
       ("The girls helped the old man because <u>he</u> could not carry his shopping.", "the old man", ["the girls", "the shopping", "his son"]),
       ("When the teacher saw the pupils, <u>they</u> stopped talking.", "the pupils", ["the teacher", "the teachers", "the parents"]),
       ("Ali gave the hamster some seeds, and <u>it</u> ate them all.", "the hamster", ["Ali", "the seeds", "the cage"]),
       ("Grandma knitted a scarf for Ben, but <u>he</u> lost it on the bus.", "Ben", ["Grandma", "the scarf", "the bus"]),
       ("The cat watched the birds until <u>they</u> flew away.", "the birds", ["the cat", "the cats", "the trees"]),
       ("Freya phoned her dad because <u>she</u> needed a lift home.", "Freya", ["her dad", "her mum", "the lift"]),
       ("The boys found a map, and <u>it</u> showed a hidden cave.", "the map", ["the boys", "the cave", "the treasure"]),
       ("Noah thanked the nurse because <u>she</u> had been so kind.", "the nurse", ["Noah", "Noah’s mum", "the doctor"]),
       ("The children fed the goats, and <u>they</u> nibbled their fingers.", "the goats", ["the children", "the farmers", "the fingers"]),
       ("Ruby asked her grandad if <u>he</u> remembered the war.", "her grandad", ["Ruby", "the war", "Ruby’s dad"]),
       ("The wind blew the kite into a tree, where <u>it</u> got stuck.", "the kite", ["the wind", "the tree", "the string"]),
       ("Max showed his drawing to Lily, and <u>she</u> said it was brilliant.", "Lily", ["Max", "the drawing", "Max’s teacher"]),
       ("The ducks swam towards the children because <u>they</u> had bread.", "the children", ["the ducks", "the swans", "the bread"]),
       ("Dad fixed the tap, so <u>it</u> stopped dripping.", "the tap", ["Dad", "the sink", "the water pipe"]),
       ("The knight bowed to the queen, and <u>she</u> smiled.", "the queen", ["the knight", "the princess", "the king"]),
       ("Aisha’s parents bought her a violin, and <u>they</u> paid for lessons too.", "Aisha’s parents", ["Aisha", "the violins", "the teachers"]),
       ("The mouse ran past the owl, but <u>it</u> did not notice.", "the owl", ["the mouse", "the farmer", "the barn"]),
       ("Oscar invited Sam to tea because <u>he</u> wanted to show him his new game.", "Oscar", ["Sam", "the game", "Oscar’s dad"]),
       ("The scouts put up the tents before <u>they</u> lit the fire.", "the scouts", ["the tents", "the leaders", "the campers next door"]),
       ("Ella’s mum gave her a torch so <u>she</u> could read in bed.", "Ella", ["Ella’s mum", "the torch", "Ella’s sister"]),
       ("The baby dropped the rattle, and <u>it</u> rolled under the cot.", "the rattle", ["the baby", "the cot", "the blanket"]),
       ("Jacob gave his gran a hug because <u>she</u> looked lonely.", "his gran", ["Jacob", "Jacob’s mum", "the hug"]),
       ("The frogs jumped into the pond when <u>they</u> heard us coming.", "the frogs", ["us", "the fish", "the pond"]),
       ("Hannah lent her bike to Theo because <u>his</u> had a puncture.", "Theo", ["Hannah", "the bike", "the puncture"]),
       ("The pilot spoke to the passengers, and <u>they</u> fastened their seatbelts.", "the passengers", ["the pilot", "the crew", "the seatbelts"])]


def u_cohesion(U):
    R = U.R

    def pair(t, x):
        s1, rep, s2, p, other = t
        return "%s %s" % (s1, s2.replace("{X}", x))

    def m_pron():
        t = R.choice(COH)
        s1, rep, s2, p, other = t
        text = "%s %s" % (s1, s2.replace("{X}", "<u>%s</u>" % rep))
        return item("Which pronoun could replace the underlined words?<br>%s" % q(text), p, [x for x in SUBJ if x != p],
                    "<i>%s</i> refers back to <i>%s</i>, so the noun does not need to be repeated." % (p, low(rep)))

    def m_best():
        t = R.choice(COH)
        s1, rep, s2, p, other = t
        good = pair(t, p)
        wrong_p = [x for x in SUBJ if x != p]
        wr = [pair(t, rep)] + [pair(t, x) for x in R.sample(wrong_p, 2)]
        if len({x.lower() for x in wr + [good]}) < 4:
            return None
        return item("Which pair of sentences avoids repetition <b>and</b> is clear?", good, wr,
                    "Use a pronoun that matches the noun: <i>%s</i> for <i>%s</i>." % (p, low(rep)))

    def m_ref():
        t = R.choice(COH)
        s1, rep, s2, p, other = t
        ans = low(rep)
        others = [x[4] for x in COH if x is not t and x[4][0].islower() and x[4] != other]
        wr = [other] + R.sample(others, 2)
        if len({x.lower() for x in wr + [ans]}) < 4:
            return None
        return item("Who or what does <b>%s</b> refer to?<br>%s" % (p, q(pair(t, "<u>%s</u>" % p))), ans, wr,
                    "<i>%s</i> refers back to <i>%s</i> in the first sentence." % (p, ans))

    def m_ambig():
        text, a, wr = R.choice(REF)
        return item("Who or what does the underlined pronoun refer to?<br>%s" % q(text), a, wr,
                    "Read the whole sentence and ask what makes sense. Here it means <i>%s</i>." % a)

    sets = U.sets([
        ("Replace with a pronoun", [(m_pron, 20)]),
        ("Avoid repetition", [(m_best, 20)]),
        ("What does it refer to?", [(m_ref, 20)]),
        ("Who is it?", [(m_ambig, 16), (m_ref, 4)]),
        ("Mixed practice", [(m_pron, 6), (m_best, 6), (m_ref, 2), (m_ambig, 6)]),
    ])
    body = lesson(
        "<p>Good writing is <b>cohesive</b>: the sentences link together. One way to do this is to use a <b>pronoun</b> instead of repeating a noun.</p>"
        "<p><i>Grandad bought a new bike. <b>It</b> has a shiny bell.</i> (It = the bike)</p>"
        "<p>But be careful: the reader must know who or what the pronoun means. If it could mean two things, use the <b>noun</b> again.</p>"
        "<p><i>Ben and Sam had a race. Ben won.</i> (not <i>He won</i>, which could be either boy)</p>",
        [("Zara wrote a letter. Zara asked for a new crossing.", ["Zara is repeated.", "Zara is a girl, so use She."], "Zara wrote a letter. She asked for a new crossing."),
         ("The storm damaged the barn. ___ lost half its roof.", ["The barn lost its roof, not the storm."], "The barn (or It)")],
        ["Repeating the same noun in every sentence.", "Choosing a pronoun that does not match: the seeds … It sprouted.",
         "Using a pronoun when it could mean two different people."])
    faq = [("What does cohesion mean?", "It means the sentences and paragraphs link together so the writing flows."),
           ("Should I always replace a noun with a pronoun?", "No. Use the noun again if the pronoun could be confusing."),
           ("Which pronoun do I use for a group?", "Use <i>they</i> for more than one person or thing.")]
    return dict(area="G", std="Choose pronouns or nouns within and across sentences to aid cohesion and avoid repetition (English Appendix 2, Year 4).",
                title="Pronouns and Nouns for Cohesion", short="Cohesion with pronouns",
                meta="Free Year 4 cohesion worksheets: replace repeated nouns with pronouns and work out what a pronoun refers to. 100 SPaG questions with answers.",
                kb="Pronouns link sentences", ks="Use a pronoun to avoid repeating a noun (Grandad bought a bike. It has a bell.), but use the noun if it could be unclear.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ prefixes
# negative prefixes: (prefix, root, word, sentence with ___)
NEG = [("in", "correct", "incorrect", "One of your answers is ___."), ("in", "visible", "invisible", "The wizard’s cloak made him ___."),
       ("in", "complete", "incomplete", "The jigsaw was ___ because a piece was missing."), ("in", "active", "inactive", "The volcano has been ___ for centuries."),
       ("in", "edible", "inedible", "Some wild berries are ___."), ("in", "expensive", "inexpensive", "We found an ___ hotel by the sea."),
       ("in", "secure", "insecure", "The old fence felt ___."), ("in", "direct", "indirect", "We took an ___ route to avoid the traffic."), ("in", "accurate", "inaccurate", "The old map was ___."),
       ("in", "dependent", "independent", "Cats are very ___ animals."), ("in", "formal", "informal", "The party was ___, so we wore jeans."),
       ("il", "legal", "illegal", "It is ___ to drop litter."), ("il", "legible", "illegible", "His handwriting was so messy it was ___."),
       ("il", "logical", "illogical", "It is ___ to wear wellies on a sunny beach."), ("il", "literate", "illiterate", "Long ago, many people were ___ because there were no schools."),
       ("im", "possible", "impossible", "It is ___ to lick your own elbow."), ("im", "patient", "impatient", "The ___ driver kept beeping his horn."),
       ("im", "polite", "impolite", "It is ___ to talk with your mouth full."), ("im", "perfect", "imperfect", "The vase was ___, so it was cheaper."),
       ("im", "mature", "immature", "Pulling faces at the teacher is ___."), ("im", "mobile", "immobile", "The beetle lay ___ on its back."),
       ("im", "practical", "impractical", "High heels are ___ for a mountain walk."), ("im", "pure", "impure", "The water from the ditch was ___."),
       ("ir", "regular", "irregular", "Some verbs, like go and went, are ___."), ("ir", "responsible", "irresponsible", "Leaving the gate open was ___."),
       ("ir", "relevant", "irrelevant", "The fact about penguins was ___ to our project on deserts."), ("ir", "replaceable", "irreplaceable", "Grandma’s ring is ___."),
       ("ir", "resistible", "irresistible", "The smell of fresh bread was ___."), ("ir", "reversible", "irreversible", "Cooking an egg is ___."),
       ("un", "known", "unknown", "The author of the poem is ___."), ("un", "fair", "unfair", "It is ___ to change the rules halfway through.")]
NEGP = ["in", "il", "im", "ir", "un"]
# other prefixes: (prefix, root, word, sentence)
OTH = [("sub", "marine", "submarine", "The ___ dived deep under the sea."), ("sub", "heading", "subheading", "Each section of the report has a ___."),
       ("sub", "way", "subway", "We walked through the ___ under the road."), ("sub", "divide", "subdivide", "The farmer will ___ the field into four plots."),
       ("sub", "merge", "submerge", "Hippos can ___ themselves in the river."), ("inter", "national", "international", "The airport has ___ flights to Spain and India."),
       ("inter", "act", "interact", "In the museum you can ___ with the exhibits."), ("inter", "city", "intercity", "We caught the ___ train to Manchester."),
       ("inter", "change", "interchange", "You can ___ the batteries in these two toys."), ("super", "market", "supermarket", "Mum does the shopping at the ___."),
       ("super", "star", "superstar", "The singer became a ___ overnight."), ("super", "hero", "superhero", "My favourite ___ can fly."),
       ("super", "sonic", "supersonic", "Concorde was a ___ plane."), ("anti", "septic", "antiseptic", "The nurse put ___ cream on the cut."),
       ("anti", "clockwise", "anticlockwise", "Turn the lid ___ to open the jar."), ("anti", "social", "antisocial", "Shouting late at night is ___."),
       ("anti", "freeze", "antifreeze", "Dad put ___ in the car before winter."), ("auto", "graph", "autograph", "The footballer signed my ___."),
       ("auto", "pilot", "autopilot", "The plane flew on ___ over the ocean."), ("auto", "biography", "autobiography", "The explorer wrote an ___ about her life."),
       ("re", "fill", "refill", "Please ___ the water jug."), ("re", "tell", "retell", "Can you ___ the story in your own words?"),
       ("re", "paint", "repaint", "We will ___ the shed this summer."), ("re", "visit", "revisit", "I would love to ___ the castle.")]
MEAN = {"sub": "under or below", "inter": "between or among", "super": "above or more than", "anti": "against or opposite",
        "auto": "self or own", "re": "again or back", "in": "not", "il": "not", "im": "not", "ir": "not", "un": "not"}
PRE_E = {"il": "Use <b>il-</b> before words that begin with l.", "im": "Use <b>im-</b> before most words that begin with m or p.",
         "ir": "Use <b>ir-</b> before words that begin with r.", "in": "<b>in-</b> means not.", "un": "<b>un-</b> means not."}


def u_prefixes(U):
    R = U.R
    ALL = NEG + OTH

    def m_neg():
        p, r, w, s = R.choice(NEG)
        return item("Which prefix makes the opposite of <b>%s</b>?" % r, "%s-" % p, R.sample(["%s-" % x for x in NEGP if x != p], 3),
                    PRE_E[p] + " The word is <i>%s</i>." % w)

    def m_spell():
        p, r, w, s = R.choice([x for x in NEG if x[0] != "un"])
        wr = ["un" + r, "im" + r, "inn" + r] if p == "in" else ["i" + r, "in" + r, "un" + r]
        wr = [x for x in dict.fromkeys(wr) if x != w]
        return item("Which word is spelt correctly?", w, wr[:3],
                    PRE_E[p] + " Keep all the letters of the root word: %s + %s = <b>%s</b>." % (p, r, w))

    def m_mean():
        p, r, w, s = R.choice(ALL)
        m = MEAN[p]
        wr = R.sample(sorted({v for v in MEAN.values() if v != m}), 3)
        return item("What does the prefix <b>%s-</b> mean in <b>%s</b>?" % (p, w), m, wr, "<b>%s-</b> means ‘%s’: %s." % (p, m, w))

    def m_fill():
        p, r, w, s = R.choice(ALL)
        same = [x[2] for x in ALL if x[2] != w]
        wr = R.sample(same, 3)
        return item("Which word completes the sentence?<br>%s" % q(s), w, wr, "%s- + %s = <i>%s</i>." % (p, r, w))

    sets = U.sets([
        ("in-, il-, im- or ir-?", [(m_neg, 20)]),
        ("Spell it correctly", [(m_spell, 20)]),
        ("What does the prefix mean?", [(m_mean, 20)]),
        ("Complete the sentence", [(m_fill, 20)]),
        ("Mixed practice", [(m_neg, 2), (m_spell, 2), (m_mean, 8), (m_fill, 8)]),
    ])
    body = lesson(
        "<p>A <b>prefix</b> is added to the start of a root word to change its meaning. The spelling of the root word does not change.</p>"
        "<ul><li><b>in-, il-, im-, ir-</b> mean <i>not</i>: incorrect, illegal, impossible, irregular</li>"
        "<li><b>sub-</b> = under (submarine), <b>inter-</b> = between (international), <b>super-</b> = above (supermarket)</li>"
        "<li><b>anti-</b> = against (antiseptic), <b>auto-</b> = self (autograph), <b>re-</b> = again (refill)</li></ul>"
        "<p>Use <b>il-</b> before l, <b>ir-</b> before r and <b>im-</b> before m or p. That is why illegal and irregular have double letters.</p>",
        [("not + regular", ["regular begins with r, so use ir-.", "Keep both letters: ir + regular."], "irregular"),
         ("What does super- mean in superstar?", ["A superstar is more than an ordinary star."], "above or more than")],
        ["Writing ilegal or iregular – the prefix adds a letter, so the word has a double letter.", "Using un- or in- when the word needs im-: impolite, not unpolite.",
         "Dropping a letter from the root word."])
    faq = [("Why does illegal have two l’s?", "The prefix il- ends in l and the root word legal begins with l."),
           ("How do I know whether to use in-, il-, im- or ir-?", "Look at the first letter of the root: l → il-, r → ir-, m or p → im-, most others → in-."),
           ("Does a prefix change the spelling of the root word?", "No. Just add it to the front: re + fill = refill.")]
    return dict(area="S", std="Use the prefixes in-, il-, im-, ir-, sub-, inter-, super-, anti-, auto- and re- (English Appendix 1, Years 3–4).",
                title="Prefixes: in-, il-, im-, ir-, sub-, inter-, super-, anti-, auto-", short="Prefixes",
                meta="Free Year 4 prefix worksheets: in-, il-, im-, ir- (not), sub-, inter-, super-, anti- and auto-. 100 spelling questions with answers.",
                kb="Prefix + root word", ks="A prefix changes the meaning but not the spelling of the root word: il + legal = illegal, ir + regular = irregular.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ suffixes
# words ending in /shun/: (stem, ending)
SHUN = [("musi", "cian"), ("electri", "cian"), ("magi", "cian"), ("politi", "cian"), ("mathemati", "cian"), ("techni", "cian"), ("opti", "cian"),
        ("beauti", "cian"), ("invent", "ion"), ("inject", "ion"), ("act", "ion"), ("hesita", "tion"), ("comple", "tion"), ("educa", "tion"),
        ("informa", "tion"), ("celebra", "tion"), ("direc", "tion"), ("addi", "tion"), ("divi", "sion"), ("inva", "sion"), ("confu", "sion"),
        ("deci", "sion"), ("colli", "sion"), ("televi", "sion"), ("explo", "sion"), ("revi", "sion"), ("conclu", "sion"), ("expre", "ssion"),
        ("discu", "ssion"), ("confe", "ssion"), ("permi", "ssion"), ("admi", "ssion"), ("impre", "ssion"), ("proce", "ssion"), ("succe", "ssion"),
        ("posse", "ssion"), ("sta", "tion"), ("frac", "tion")]
SHUN = [(s[:-1], "tion") if e == "ion" else (s, e) for s, e in SHUN]
ENDS = ["tion", "sion", "ssion", "cian"]
END_E = {"cian": "<b>-cian</b> is used for people’s jobs when the root word ends in c: music → musician.",
         "tion": "<b>-tion</b> is the most common ending. It is often used when the root word ends in t or te: invent → invention.",
         "sion": "<b>-sion</b> is used when the root word ends in d or se: divide → division, confuse → confusion.",
         "ssion": "<b>-ssion</b> is used when the root word ends in ss or mit: express → expression, permit → permission."}
# adding -ly: (base, word, wrongs)
LY = [("sad", "sadly", ["sadley", "saddly", "sadily"]), ("complete", "completely", ["completly", "completley", "completeley"]),
      ("usual", "usually", ["usualy", "usally", "usualley"]), ("final", "finally", ["finaly", "finnaly", "finalley"]),
      ("happy", "happily", ["happyly", "happly", "happilly"]), ("angry", "angrily", ["angryly", "angrilly", "angerly"]),
      ("easy", "easily", ["easyly", "easly", "easilly"]), ("lucky", "luckily", ["luckyly", "luckly", "luckilly"]),
      ("gentle", "gently", ["gentlely", "gentley", "gentily"]), ("simple", "simply", ["simplely", "simpley", "simpily"]),
      ("humble", "humbly", ["humblely", "humbley", "humbily"]), ("noble", "nobly", ["noblely", "nobley", "nobily"]),
      ("basic", "basically", ["basicly", "basicaly", "basiclly"]), ("frantic", "frantically", ["franticly", "franticaly", "frantickly"]),
      ("dramatic", "dramatically", ["dramaticly", "dramaticaly", "dramatickly"]), ("comic", "comically", ["comicly", "comicaly", "comiclly"]),
      ("careful", "carefully", ["carefuly", "carefullly", "carfully"]), ("brave", "bravely", ["bravly", "braveley", "bravley"]),
      ("polite", "politely", ["politly", "politley", "poliitely"]), ("wise", "wisely", ["wisly", "wiseley", "wisley"]),
      ("lazy", "lazily", ["lazyly", "lazly", "lazilly"]), ("busy", "busily", ["busyly", "busly", "busilly"]),
      ("noisy", "noisily", ["noisyly", "noisly", "noisilly"]), ("terrible", "terribly", ["terriblely", "terribley", "terribily"]),
      ("probable", "probably", ["probablely", "probabley", "probaly"]), ("magic", "magically", ["magicly", "magicaly", "magickly"]),
      ("quiet", "quietly", ["quietley", "quitely", "quiettly"]), ("bright", "brightly", ["brightley", "britely", "brigthly"]),
      ("heavy", "heavily", ["heavyly", "heavly", "heavilly"]), ("tragic", "tragically", ["tragicly", "tragicaly", "tragickly"])]
LY_RULE = {"y": "If the root ends in a consonant + y, change y to i before -ly: happy → happily.",
           "le": "If the root ends in -le, change -le to -ly: gentle → gently.",
           "ic": "If the root ends in -ic, add -ally: basic → basically.",
           "": "Usually just add -ly to the root word: sad → sadly, complete → completely."}
# -ous words: (word, wrongs, root or "")
OUS = [("poisonous", ["poisonus", "poisenous", "poisonouse"]), ("dangerous", ["dangerus", "dangrous", "dangerouse"]),
       ("mountainous", ["mountinous", "mountainus", "mountanous"]), ("famous", ["fameous", "famus", "famouse"]),
       ("various", ["varius", "varyous", "variouse"]), ("tremendous", ["tremendus", "tremendious", "tremenduous"]),
       ("enormous", ["enormus", "enormouse", "enourmous"]), ("jealous", ["jelous", "jealus", "jellous"]),
       ("humorous", ["humourous", "humorus", "humerous"]), ("glamorous", ["glamourous", "glamorus", "glamerous"]),
       ("vigorous", ["vigourous", "vigorus", "vigerous"]), ("courageous", ["couragous", "courageus", "curageous"]),
       ("outrageous", ["outragous", "outrageus", "outrageouse"]), ("serious", ["serius", "sereous", "seriouse"]),
       ("obvious", ["obvius", "obveous", "obviouse"]), ("curious", ["curius", "cureous", "curiouse"]),
       ("hideous", ["hidious", "hideus", "hidius"]), ("spontaneous", ["spontanious", "spontaneus", "spontanous"]),
       ("courteous", ["courtious", "courteus", "curteous"]), ("nervous", ["nervus", "nervouse", "nerveous"]),
       ("joyous", ["joyus", "joyeous", "joyouse"]), ("mysterious", ["mysterius", "misterious", "mysteryous"]),
       ("furious", ["furius", "fureous", "furyous"]), ("victorious", ["victorius", "victoryous", "victoreous"]),
       ("generous", ["generus", "generouse", "jenerous"]), ("ridiculous", ["ridiculus", "rediculous", "ridiculouse"]),
       ("disastrous", ["disasterous", "disastrus", "disastrouse"]), ("adventurous", ["adventureous", "adventurus", "adventerous"]),
       ("previous", ["previus", "preveous", "previouse"]), ("anxious", ["anxius", "ancious", "anxiouse"])]
# -ation: (root, word, wrongs)
ATION = [("inform", "information", ["informtion", "informasion", "informaton"]), ("adore", "adoration", ["adoreation", "adortion", "adorasion"]),
         ("sense", "sensation", ["senseation", "sensasion", "sensetion"]), ("prepare", "preparation", ["prepareation", "preparetion", "prepration"]),
         ("admire", "admiration", ["admireation", "admirasion", "admiretion"]), ("explore", "exploration", ["exploreation", "exploretion", "explorasion"]),
         ("imagine", "imagination", ["imagineation", "imaginetion", "imagenation"]), ("relax", "relaxation", ["relaxtion", "relaxasion", "relaxetion"]),
         ("invite", "invitation", ["inviteation", "invitetion", "invitasion"]), ("observe", "observation", ["observeation", "observetion", "observasion"]),
         ("examine", "examination", ["examineation", "examinetion", "examenation"]), ("combine", "combination", ["combineation", "combinetion", "combinasion"]),
         ("transport", "transportation", ["transportion", "transportasion", "transportetion"]), ("present", "presentation", ["presention", "presentasion", "presentetion"]),
         ("declare", "declaration", ["declareation", "declaretion", "declarasion"]), ("alter", "alteration", ["altertion", "alterasion", "alteretion"]),
         ("starve", "starvation", ["starveation", "starvetion", "starvasion"]), ("expect", "expectation", ["expection", "expectasion", "expectetion"]),
         ("compute", "computation", ["computeation", "computetion", "computasion"]), ("cancel", "cancellation", ["cancelation", "cancelltion", "cancellasion"]),
         ("found", "foundation", ["foundtion", "foundasion", "foundetion"]), ("tempt", "temptation", ["temption", "temptasion", "temptetion"])]


def ly_rule(b):
    if b.endswith("ic"):
        return "ic"
    if b.endswith("le") and b not in ("whole",):
        return "le"
    if b.endswith("y") and b[-2] not in "aeiou":
        return "y"
    return ""


def u_suffixes4(U):
    R = U.R

    def m_end():
        s, e = R.choice(SHUN)
        return item("Which ending completes the word?<br><b>%s___</b>" % s, "-" + e, ["-" + x for x in ENDS if x != e],
                    "The word is <b>%s%s</b>. %s" % (s, e, END_E[e]))

    def m_ly():
        b, w, wr = R.choice(LY)
        return item("Add <b>-ly</b> to <b>%s</b>. Which spelling is correct?" % b, w, wr, LY_RULE[ly_rule(b)])

    def m_ous():
        w, wr = R.choice(OUS)
        return item("Which word is spelt correctly?", w, wr, "Learn the <b>-ous</b> ending: <i>%s</i>. Some words keep an e or an i before -ous (courageous, serious)." % w)

    def m_ation():
        r, w, wr = R.choice(ATION)
        e = "If the root ends in e, drop the e before adding -ation." if r.endswith("e") else "Add -ation to the root word."
        return item("Add <b>-ation</b> to <b>%s</b>. Which spelling is correct?" % r, w, wr, e + " %s → %s." % (r, w))

    sets = U.sets([
        ("-tion, -sion, -ssion or -cian?", [(m_end, 20)]),
        ("Adding -ly", [(m_ly, 20)]),
        ("Words ending in -ous", [(m_ous, 20)]),
        ("Adding -ation", [(m_ation, 12), (m_end, 8)]),
        ("Mixed practice", [(m_ly, 6), (m_ous, 6), (m_ation, 4), (m_end, 4)]),
    ])
    body = lesson(
        "<p>A <b>suffix</b> is added to the end of a word. Sometimes the root word changes a little.</p>"
        "<ul><li><b>-ly</b>: sad → sadly; happy → happ<b>i</b>ly; gentle → gent<b>ly</b>; basic → basic<b>ally</b></li>"
        "<li><b>-ation</b>: inform → information; prepare → prepar<b>ation</b> (drop the e)</li>"
        "<li><b>-ous</b>: poison → poisonous; courage → courage<b>ous</b>; fury → fur<b>i</b>ous</li>"
        "<li>The ‘shun’ sound: <b>-tion</b> (invention), <b>-sion</b> (division), <b>-ssion</b> (permission), <b>-cian</b> (musician)</li></ul>",
        [("gentle + ly", ["The root ends in -le.", "Change -le to -ly."], "gently"),
         ("magic → a person who does magic", ["The root ends in c and it is a job.", "Use -cian."], "magician")],
        ["Writing happyly instead of happily.", "Writing basicly instead of basically.", "Using -tion for a job: musition instead of musician."])
    faq = [("How do I know when to use -cian?", "Use -cian for a person’s job when the root word ends in c: music → musician, electric → electrician."),
           ("Why is it ‘courageous’ and not ‘couragous’?", "The e keeps the g soft, so the word sounds like courage."),
           ("Is ‘publicly’ an exception?", "Yes. Publicly is the main word ending in -ic that just adds -ly.")]
    return dict(area="S", std="Add the suffixes -ation, -ly and -ous, and spell endings that sound like ‘shun’: -tion, -sion, -ssion, -cian (English Appendix 1, Years 3–4).",
                title="Suffixes: -ly, -ous, -ation and the ‘Shun’ Endings", short="Suffixes",
                meta="Free Year 4 suffix worksheets: adding -ly, -ous and -ation, and choosing -tion, -sion, -ssion or -cian. 100 spelling questions with answers.",
                kb="Check the root before adding a suffix", ks="happy → happily, gentle → gently, basic → basically, prepare → preparation, music → musician.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ homophones
# groups of (word, meaning, sentence with ___)
HOM = [[("affect", "to change or influence something", "Too much sugar can ___ your teeth."), ("effect", "a result", "The medicine had a good ___.")],
       [("brake", "to slow down or stop", "Remember to ___ before the corner."), ("break", "to smash or damage", "Be careful not to ___ the vase.")],
       [("fair", "just and right", "It is not ___ if you cheat."), ("fare", "money paid for a journey", "The bus ___ is two pounds.")],
       [("grate", "to shred food into small pieces", "Please ___ the cheese for the pizza."), ("great", "very good or very big", "We had a ___ time at the beach.")],
       [("groan", "a low sound of pain or unhappiness", "Everyone let out a ___ when it started to rain."), ("grown", "got bigger", "You have ___ so tall!")],
       [("here", "in this place", "Come over ___ and sit down."), ("hear", "to take in sounds with your ears", "Can you ___ the birds singing?")],
       [("heel", "the back part of your foot", "My new shoes rub my ___."), ("heal", "to get better", "The cut on my knee will soon ___.")],
       [("knot", "a twist tied in string or rope", "Tie a ___ in the end of the rope."), ("not", "a word that makes something negative", "I am ___ hungry yet.")],
       [("mail", "letters and parcels", "The postman delivered the ___."), ("male", "a boy or man, or a boy animal", "A ___ lion has a big mane.")],
       [("main", "most important", "The ___ road was blocked."), ("mane", "long hair on a horse’s or lion’s neck", "The pony’s ___ blew in the wind.")],
       [("meat", "food from animals", "Vegetarians do not eat ___."), ("meet", "to come together with someone", "Let’s ___ at the park at two.")],
       [("medal", "a metal disc given as a prize", "She won a gold ___ for swimming."), ("meddle", "to interfere in something", "Please don’t ___ with my science experiment.")],
       [("missed", "failed to catch or hit", "We ___ the train by one minute."), ("mist", "thin cloud near the ground", "A thick ___ covered the hills.")],
       [("peace", "calm and quiet; no war", "The two countries made ___."), ("piece", "a part of something", "Can I have a ___ of cake?")],
       [("plain", "simple, with no pattern", "I chose a ___ white T-shirt."), ("plane", "an aircraft", "The ___ took off on time.")],
       [("rain", "water falling from clouds", "The ___ soaked our tent."), ("rein", "a strap used to guide a horse", "Hold the ___ in your left hand."),
        ("reign", "the time a king or queen rules", "Queen Victoria’s ___ lasted 63 years.")],
       [("scene", "a part of a play or film", "The final ___ of the play was very sad."), ("seen", "looked at", "Have you ___ my glasses?")],
       [("whose", "belonging to which person", "___ coat is on the floor?"), ("who’s", "short for who is or who has", "___ coming to the party?")],
       [("berry", "a small round fruit", "Each ___ on the bush was ripe."), ("bury", "to put something under the ground", "Dogs like to ___ their bones.")],
       [("ball", "a round object for games", "Kick the ___ into the net."), ("bawl", "to cry loudly", "The baby began to ___ when she woke up.")],
       [("knight", "a soldier who served a king long ago", "The ___ rode into battle."), ("night", "the time when it is dark", "Owls hunt at ___.")],
       [("week", "seven days", "We go swimming once a ___."), ("weak", "not strong", "After the flu, Dad felt ___.")]]
HW = [w for g in HOM for w in g]


def u_homophones4(U):
    R = U.R

    def grp(w):
        return [g for g in HOM if any(x[0] == w for x in g)][0]

    def wrongs(w, g):
        wr = [x[0] for x in g if x[0] != w]
        others = [x[0] for x in HW if x[0] not in wr and x[0] != w]
        return wr + R.sample(others, 3 - len(wr))

    def m_fill():
        g = R.choice(HOM)
        w, m, s = R.choice(g)
        e = "; ".join("<i>%s</i> means %s" % (x[0], x[1]) for x in g)
        wr = wrongs(w, g)
        if s.startswith("___"):
            w, wr = cap(w), [cap(x) for x in wr]
        return item("Which word completes the sentence?<br>%s" % q(s), w, wr, cap(e) + ".")

    def m_mean():
        g = R.choice(HOM)
        w, m, s = R.choice(g)
        return item("Which word means <b>%s</b>?" % m, w, wrongs(w, g), "<i>%s</i> means %s." % (w, m))

    def m_sent():
        g = R.choice(HOM)
        w, m, s = R.choice(g)
        good = s.replace("___", w)
        other_s = [x[2] for x in g if x[0] != w] + [x[2] for x in R.sample(HW, 6) if x[0] != w and x not in g]
        wr = []
        for o in other_s:
            t = o.replace("___", w)
            if t != good and t not in wr:
                wr.append(t)
        wr = [cap(x) for x in wr[:3]]
        return item("Which sentence uses <b>%s</b> correctly?" % w, cap(good), wr, "<i>%s</i> means %s." % (w, m))

    sets = U.sets([
        ("Complete the sentence", [(m_fill, 20)]),
        ("What does it mean?", [(m_mean, 20)]),
        ("Which sentence is correct?", [(m_sent, 20)]),
        ("More practice", [(m_fill, 10), (m_mean, 10)]),
        ("Mixed practice", [(m_sent, 10), (m_fill, 5), (m_mean, 5)]),
    ])
    body = lesson(
        "<p><b>Homophones</b> are words that sound the same but have different spellings and meanings.</p>"
        "<ul><li><i>break</i> (smash) – <i>brake</i> (slow down)</li><li><i>peace</i> (calm) – <i>piece</i> (a part)</li>"
        "<li><i>rain</i> (weather) – <i>rein</i> (for a horse) – <i>reign</i> (a king or queen’s rule)</li>"
        "<li><i>whose</i> (belonging to whom) – <i>who’s</i> (who is)</li></ul>"
        "<p>Read the whole sentence and think about the meaning before you choose.</p>",
        [("Can I have a ___ of pie? (peace / piece)", ["We want a part of the pie.", "A piece of pie: think ‘a piece of pie’."], "piece"),
         ("___ coming to the cinema? (Whose / Who’s)", ["Try ‘Who is coming?’ – it makes sense."], "Who’s")],
        ["Mixing up whose and who’s – if you can say ‘who is’, use who’s.", "Writing brake when you mean break.", "Using here when you mean hear (hear has ‘ear’ in it)."])
    faq = [("What is a homophone?", "A word that sounds the same as another word but is spelt differently and means something else."),
           ("Is there a trick for here and hear?", "You <b>hear</b> with your <b>ear</b>."),
           ("How do I remember piece?", "Think: a <b>pie</b>ce of <b>pie</b>.")]
    return dict(area="S", std="Spell homophones and near-homophones correctly, such as brake/break, peace/piece and whose/who’s (English Appendix 1, Years 3–4).",
                title="Homophones: break or brake, peace or piece", short="Homophones",
                meta="Free Year 4 homophone worksheets: brake/break, peace/piece, rain/rein/reign, whose/who’s and more. 100 spelling questions with answers.",
                kb="Same sound, different meaning", ks="Homophones sound alike but mean different things: a piece of cake, peace and quiet. Read the whole sentence first.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ spelling patterns
# (word, pattern, wrongs, meaning)
PAT = [("chef", "ch-sh", ["shef", "cheff", "shefe"], "a cook in charge of a kitchen"), ("machine", "ch-sh", ["masheen", "machene", "mashine"], "a piece of equipment with moving parts"),
       ("brochure", "ch-sh", ["broshure", "brocure", "broshur"], "a booklet with information or adverts"), ("chalet", "ch-sh", ["shalay", "chalay", "shalet"], "a wooden holiday hut"),
       ("parachute", "ch-sh", ["parashute", "parachoot", "parrashoot"], "used to fall slowly from an aircraft"), ("moustache", "ch-sh", ["moustash", "mustashe", "moustasch"], "hair above the top lip"),
       ("scheme", "ch-k", ["skeme", "sceme", "skheme"], "a plan"), ("chorus", "ch-k", ["corus", "korus", "chorous"], "a part of a song that is repeated"),
       ("chemist", "ch-k", ["kemist", "chemmist", "cemist"], "a person or shop that sells medicine"), ("echo", "ch-k", ["eko", "ecco", "echoe"], "a sound that bounces back"),
       ("character", "ch-k", ["caracter", "charactor", "karacter"], "a person in a story"), ("school", "ch-k", ["skool", "scool", "shcool"], "a place where children learn"),
       ("chaos", "ch-k", ["kayos", "chayos", "caos"], "complete confusion"), ("anchor", "ch-k", ["anker", "ancor", "anchore"], "a heavy hook that holds a ship in place"),
       ("league", "gue", ["leage", "leegue", "leag"], "a group of teams that play each other"), ("tongue", "gue", ["tounge", "tung", "tonge"], "the part of your mouth you taste with"),
       ("vague", "gue", ["vayg", "vage", "vaige"], "not clear"), ("rogue", "gue", ["roge", "roag", "rogeu"], "a dishonest person"),
       ("antique", "que", ["anteek", "antike", "antiqe"], "very old and valuable"), ("unique", "que", ["uneek", "unike", "uniqe"], "the only one of its kind"),
       ("cheque", "que", ["chek", "cheke", "chequ"], "a written order to pay money"), ("plaque", "que", ["plak", "plake", "plaq"], "a metal sign on a wall"),
       ("science", "sc", ["sience", "scince", "syence"], "the study of the natural world"), ("scene", "sc", ["sene", "scen", "seene"], "a part of a play"),
       ("fascinate", "sc", ["fasinate", "facinate", "fassinate"], "to interest very much"), ("crescent", "sc", ["cresent", "cressent", "crecsent"], "a curved shape like a new moon"),
       ("discipline", "sc", ["disipline", "dicipline", "discapline"], "training that teaches you to follow rules"), ("ascend", "sc", ["asend", "acend", "assend"], "to go up"),
       ("myth", "y", ["mith", "mythe", "mytth"], "an old story about gods or heroes"), ("gym", "y", ["jim", "gim", "jym"], "a hall for exercise"),
       ("pyramid", "y", ["piramid", "pyrimid", "pyramed"], "a shape with a square base and triangle sides"), ("mystery", "y", ["mistery", "mystry", "mysterey"], "something that is hard to explain"),
       ("cymbal", "y", ["simbal", "cimbal", "cymbel"], "a round metal instrument you crash"), ("lyric", "y", ["liric", "lyrick", "lirick"], "the words of a song"),
       ("young", "ou", ["yung", "yong", "youngue"], "not old"), ("touch", "ou", ["tuch", "tutch", "touche"], "to feel with your hand"),
       ("double", "ou", ["duble", "dubble", "doubel"], "twice as much"), ("trouble", "ou", ["truble", "trubble", "troubel"], "problems or difficulty"),
       ("country", "ou", ["cuntry", "countrey", "contry"], "a nation such as France or Wales"), ("cousin", "ou", ["cuzin", "cusin", "cousen"], "your aunt or uncle’s child"),
       ("obey", "ey", ["obay", "obeigh", "obei"], "to do what you are told"), ("they", "ey", ["thay", "theigh", "thei"], "a pronoun for a group"),
       ("grey", "ey", ["grai", "greigh", "grei"], "a colour between black and white"), ("prey", "ey", ["prai", "preigh", "praye"], "an animal hunted by another"),
       ("survey", "ey", ["survay", "surveigh", "survei"], "a set of questions to find out what people think"), ("sleigh", "eigh", ["sleygh", "sliegh", "slaigh"], "a sledge pulled by animals")]
PAT_N = {"ch-sh": "ch that sounds like sh (chef)", "ch-k": "ch that sounds like k (scheme)", "gue": "-gue at the end (league)", "que": "-que at the end (antique)",
         "sc": "sc that sounds like s (science)", "y": "y that sounds like i (myth)", "ou": "ou that sounds like u (young)", "ey": "ey or eigh that sounds like ay (they)",
         "eigh": "ey or eigh that sounds like ay (they)"}


def u_patterns(U):
    R = U.R

    def m_spell():
        w, p, wr, m = R.choice(PAT)
        return item("Which spelling is correct? <i>(%s)</i>" % m, w, wr, "<b>%s</b> has %s." % (w, PAT_N[p]))

    def m_same():
        w, p, wr, m = R.choice(PAT)
        key = PAT_N[p]
        same = [x[0] for x in PAT if PAT_N[x[1]] == key and x[0] != w]
        diff = [x for x in PAT if PAT_N[x[1]] != key]
        a = R.choice(same)
        o = []
        seen = set()
        for x in R.sample(diff, len(diff)):
            if PAT_N[x[1]] not in seen:
                seen.add(PAT_N[x[1]])
                o.append(x[0])
            if len(o) == 3:
                break
        return item("Which word has the same spelling pattern as <b>%s</b>?" % w, a, o, "<b>%s</b> and <b>%s</b> both have %s." % (w, a, key))

    def m_def():
        w, p, wr, m = R.choice(PAT)
        o = R.sample([x[0] for x in PAT if x[0] != w], 3)
        return item("Which word means <b>%s</b>?" % m, w, o, "<b>%s</b> means %s." % (w, m))

    sets = U.sets([
        ("Choose the correct spelling", [(m_spell, 20)]),
        ("Same spelling pattern", [(m_same, 20)]),
        ("Word meanings", [(m_def, 20)]),
        ("More practice", [(m_spell, 10), (m_def, 10)]),
        ("Mixed practice", [(m_same, 10), (m_spell, 5), (m_def, 5)]),
    ])
    body = lesson(
        "<p>Some sounds can be spelt in unusual ways. Learn these patterns:</p>"
        "<ul><li><b>ch</b> sounding like sh: chef, machine, brochure</li><li><b>ch</b> sounding like k: scheme, chorus, echo, character</li>"
        "<li><b>-gue</b> and <b>-que</b> at the end: league, tongue, antique, unique</li><li><b>sc</b> sounding like s: science, crescent, fascinate</li>"
        "<li><b>y</b> sounding like i: myth, gym, pyramid</li><li><b>ou</b> sounding like u: young, touch, double</li>"
        "<li><b>ey</b> or <b>eigh</b> sounding like ay: they, obey, grey, sleigh</li></ul>",
        [("the study of the natural world: s_ience", ["The s sound is spelt sc."], "science"),
         ("the part of your mouth you taste with", ["It ends in -gue."], "tongue")],
        ["Writing shef for chef or skeme for scheme.", "Writing tounge instead of tongue.", "Writing mith or jim – these words use y for the i sound."])
    faq = [("Why do some words have ch for a k sound?", "Many of them came into English from Greek, such as chorus, echo and character."),
           ("Why does chef have ch for a sh sound?", "Words like chef, machine and brochure came from French."),
           ("How can I learn these words?", "Group words with the same pattern and practise them together.")]
    return dict(area="S", std="Spell words with unusual patterns: ch (chef, scheme), -gue and -que, sc, y for i, ou for u, and ey or eigh (English Appendix 1, Years 3–4).",
                title="Spelling Patterns: ch, -gue, -que, sc, y and ou", short="Spelling patterns",
                meta="Free Year 4 spelling pattern worksheets: chef, scheme, league, antique, science, myth, young and they. 100 spelling questions with answers.",
                kb="Unusual letters for common sounds", ks="ch can sound like sh (chef) or k (scheme); sc can sound like s (science); y like i (myth); ou like u (young).",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ Year 3 and 4 statutory word list
# (word, wrongs, sentence with ___)
WL4 = [("accident", ["acident", "accidant", "axident"], "Spilling the paint was an ___."), ("actually", ["actualy", "acshually", "actully"], "I thought it was Monday, but it was ___ Tuesday."),
       ("address", ["adress", "addres", "adresss"], "Write your ___ on the envelope."), ("appear", ["apear", "appere", "apper"], "Stars ___ when it gets dark."),
       ("arrive", ["arive", "arrieve", "arrve"], "The train will ___ at six o’clock."), ("believe", ["beleive", "belive", "beleave"], "I ___ you can do it!"),
       ("bicycle", ["bicycel", "bycicle", "bisycle"], "Wear a helmet when you ride your ___."), ("breathe", ["breath", "breeth", "brethe"], "Fish ___ through their gills."),
       ("build", ["biuld", "bild", "buld"], "Let’s ___ a den in the woods."), ("business", ["buisness", "bisness", "busness"], "Mum runs a small ___."),
       ("calendar", ["calender", "calandar", "callendar"], "Write the date on the ___."), ("caught", ["cought", "cort", "caugt"], "The goalkeeper ___ the ball."),
       ("century", ["centry", "sentury", "centery"], "A ___ is one hundred years."), ("certain", ["certin", "sertain", "certan"], "Are you ___ the door is locked?"),
       ("circle", ["circel", "sircle", "cirkle"], "Draw a ___ with a compass."), ("consider", ["concider", "considder", "consiter"], "Please ___ my idea."),
       ("continue", ["contineu", "continu", "contenue"], "We will ___ the story tomorrow."), ("decide", ["deside", "decied", "dicide"], "I can’t ___ which ice cream to choose."),
       ("describe", ["discribe", "descibe", "describ"], "Can you ___ the monster?"), ("different", ["diffrent", "differant", "difrent"], "Twins can have ___ hobbies."),
       ("difficult", ["dificult", "difficalt", "dificcult"], "The last question was very ___."), ("early", ["erly", "earley", "urly"], "We got up ___ to watch the sunrise."),
       ("eighth", ["eigth", "eightth", "eith"], "My birthday is on the ___ of May."), ("enough", ["enuff", "enouf", "enugh"], "Have you had ___ to eat?"),
       ("exercise", ["excercise", "exersize", "exercize"], "Swimming is good ___."), ("experiment", ["expirement", "experament", "experimant"], "We did an ___ with magnets."),
       ("favourite", ["favorit", "favourit", "favrite"], "Pizza is my ___ food."), ("February", ["Febuary", "Febrary", "Februery"], "___ is the shortest month."),
       ("fruit", ["frute", "froot", "fruite"], "An apple is a ___."), ("grammar", ["grammer", "gramar", "grammur"], "We learn about ___ in English."),
       ("guide", ["gide", "giude", "gyde"], "The ___ showed us round the museum."), ("height", ["hight", "heighth", "hieght"], "Measure the ___ of the plant."),
       ("history", ["histery", "histry", "historey"], "In ___ we are learning about the Romans."), ("imagine", ["imagin", "emagine", "imajine"], "___ you could fly!"),
       ("important", ["importent", "inportant", "importint"], "It is ___ to wash your hands."), ("interest", ["intrest", "interist", "intirest"], "Space is my biggest ___."),
       ("library", ["libary", "liberry", "libery"], "I borrowed a book from the ___."), ("medicine", ["medecine", "medisine", "medcine"], "Take your ___ after breakfast."),
       ("minute", ["minit", "minnute", "minite"], "Wait a ___, please!"), ("naughty", ["norty", "nauty", "naughtey"], "The ___ puppy chewed my shoe."),
       ("occasion", ["ocasion", "occassion", "ocassion"], "A wedding is a special ___."), ("often", ["offen", "oftan", "ofen"], "We ___ walk to school."),
       ("opposite", ["oposite", "opposit", "opossite"], "Hot is the ___ of cold."), ("ordinary", ["ordinery", "ordnary", "ordinairy"], "It was just an ___ day."),
       ("particular", ["perticular", "particuler", "partikular"], "Is there a ___ book you want?"), ("peculiar", ["peculier", "pecular", "puculiar"], "The soup had a ___ smell."),
       ("perhaps", ["prehaps", "perhapps", "perhap"], "___ it will be sunny tomorrow."), ("popular", ["populer", "poppular", "popullar"], "Football is a ___ sport."),
       ("potatoes", ["potatos", "potatoe", "potatose"], "We had mashed ___ for tea."), ("promise", ["promice", "promis", "promiss"], "I ___ to tidy my room."),
       ("purpose", ["purpus", "perpose", "purpase"], "What is the ___ of this button?"), ("quarter", ["quater", "quarta", "qwarter"], "It is a ___ past three."),
       ("question", ["queston", "questin", "qwestion"], "Put up your hand if you have a ___."), ("remember", ["rember", "remmember", "rimember"], "___ to bring your PE kit."),
       ("sentence", ["sentance", "sentense", "sentnce"], "Start every ___ with a capital letter."), ("separate", ["seperate", "seprate", "separete"], "Keep the eggs ___ from the flour."),
       ("strength", ["strenth", "strengh", "strengthe"], "Lifting weights builds ___."), ("surprise", ["suprise", "surprize", "serprise"], "We planned a ___ party for Dad."),
       ("therefore", ["therefor", "therfore", "thairfore"], "It was raining; ___ we stayed in."), ("thought", ["thougt", "thort", "thaught"], "I ___ the film was brilliant."),
       ("weight", ["wieght", "waight", "weigth"], "What is the ___ of the parcel?"), ("women", ["wimmin", "womans", "wemen"], "Three ___ ran the marathon together.")]


def u_word_list4(U):
    R = U.R

    def m_spell():
        w, wr, s = R.choice(WL4)
        if s.startswith("___"):
            w, wr = cap(w), [cap(x) for x in wr]
        return item("Which spelling completes the sentence?<br>%s" % q(s), w, wr, "<b>%s</b> is on the Year 3 and 4 word list. Learn its tricky part." % w)

    def m_odd():
        w, wr, s = R.choice(WL4)
        bad = R.choice(wr)
        o = R.sample([x[0] for x in WL4 if x[0] != w], 3)
        return item("Which word is spelt <b>incorrectly</b>?", bad, o, "<i>%s</i> should be spelt <b>%s</b>." % (bad, w))

    def m_find():
        w, wr, s = R.choice(WL4)
        bad = R.choice(wr)
        if s.startswith("___"):
            bad = cap(bad)
        sent = s.replace("___", bad)
        words = [x.strip(".,!?;’") for x in sent.split()]
        seen, o = set(), []
        for x in words:
            if len(x) >= 3 and x.lower() != bad.lower() and x.lower() not in seen and "’" not in x:
                seen.add(x.lower())
                o.append(x)
        if len(o) < 3:
            return None
        return item("Which word in this sentence is spelt incorrectly?<br>%s" % q(sent), bad, R.sample(o, 3), "It should be <b>%s</b>." % w)

    sets = U.sets([
        ("Choose the spelling", [(m_spell, 20)]),
        ("Spot the mistake", [(m_odd, 20)]),
        ("Find the misspelt word", [(m_find, 20)]),
        ("More practice", [(m_spell, 15), (m_odd, 5)]),
        ("Mixed practice", [(m_spell, 8), (m_odd, 6), (m_find, 6)]),
    ])
    body = lesson(
        "<p>The <b>Year 3 and 4 word list</b> has 100 words that pupils should learn to spell. Many of them have a tricky part that does not sound the way it is spelt.</p>"
        "<ul><li><b>February</b> – remember the first r</li><li><b>separate</b> – there is ‘a rat’ in separate</li>"
        "<li><b>library</b> – two r’s: li-br-ary</li><li><b>believe</b> – never believe a lie</li><li><b>height</b> and <b>weight</b> both have eigh</li></ul>"
        "<p>Look, say, cover, write, check: say the word slowly, find the tricky part and practise it.</p>",
        [("The ___ is the shortest month. (Febuary / February)", ["Say it slowly: Feb-ru-ar-y."], "February"),
         ("Keep them ___. (seperate / separate)", ["There is ‘a rat’ in separate."], "separate")],
        ["Writing libary instead of library.", "Writing suprise instead of surprise.", "Writing breath when you mean the verb breathe."])
    faq = [("How many words are on the Year 3 and 4 list?", "There are 100 statutory words in English Appendix 1."),
           ("What is the best way to learn them?", "Practise a few at a time. Find the tricky part and make up a memory trick."),
           ("Do I need to know them by the end of Year 4?", "Yes. Pupils are expected to spell them by the end of Year 4.")]
    return dict(area="S", std="Spell words from the Year 3 and 4 statutory word list (English Appendix 1).",
                title="Year 3 and 4 Statutory Spelling Words", short="Year 3 and 4 word list",
                meta="Free Year 4 spelling worksheets for the Year 3 and 4 statutory word list: library, February, separate, believe and more. 100 questions with answers.",
                kb="Find the tricky part of each word", ks="Many list words are not spelt the way they sound: February, library, separate, surprise, believe.",
                body=body, faq=faq, sets=sets)


UNITS = [("pronouns-and-nouns-for-cohesion", 7, u_cohesion), ("prefixes", 8, u_prefixes), ("suffixes", 9, u_suffixes4),
         ("homophones", 10, u_homophones4), ("spelling-patterns", 11, u_patterns), ("year-3-and-4-word-list", 12, u_word_list4)]
