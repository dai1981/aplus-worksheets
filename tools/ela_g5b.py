# -*- coding: utf-8 -*-
"""US ELA Grade 5 – vocabulary (L.5.4b, L.5.5) and reading (RL.5.1, RI.5.1, RL.5.2, RI.5.2). All texts are written for this site."""
from ela_common import item, lesson, q

PAS = "<span class='pas'>%s</span>"

# ------------------------------------------------------------ Greek and Latin affixes and roots
ROOTS5 = [("chron", "time", ["chronological", "chronicle", "synchronize"]), ("logy", "study of", ["biology", "zoology", "geology"]),
          ("anti", "against", ["antibiotic", "antifreeze", "antiseptic"]), ("inter", "between", ["international", "interrupt", "intersection"]),
          ("trans", "across", ["transport", "transfer", "transatlantic"]), ("super", "above or more than", ["supersonic", "superhero", "supervise"]),
          ("semi", "half", ["semicircle", "semifinal", "semicolon"]), ("multi", "many", ["multiply", "multicolored", "multimedia"]),
          ("mono", "one", ["monorail", "monologue", "monotone"]), ("poly", "many", ["polygon", "polyester"]), ("hydr", "water", ["hydrant", "hydrate", "dehydrated"]),
          ("astro", "star", ["astronaut", "astronomy", "asteroid"]), ("cred", "believe", ["incredible", "credit", "credible"]), ("duct", "lead", ["conductor", "aqueduct", "deduct"]),
          ("fract", "break", ["fraction", "fracture", "fragile"]), ("manu", "hand", ["manual", "manuscript", "manufacture"]), ("mem", "remember", ["memory", "memorize", "memorial"]),
          ("pend", "hang", ["pendant", "pendulum", "suspend"]), ("ject", "throw", ["projector", "eject", "inject"]), ("vid", "see", ["video", "evidence", "provide"]),
          ("sol", "sun", ["solar", "solstice", "parasol"]), ("cent", "hundred", ["century", "centimeter", "percent"]), ("photo", "light", ["photosynthesis", "photograph", "photon"]),
          ("dent", "tooth", ["dentist", "dental", "denture"]), ("spir", "breathe", ["inspire", "respiration", "expire"])]
WORDS5 = [("chronological", "arranged in time order", ["chron"]), ("biology", "the study of living things", ["bio", "logy"]), ("zoology", "the study of animals", ["logy"]),
          ("antibiotic", "a medicine that fights germs", ["anti"]), ("international", "between nations", ["inter"]), ("intersection", "a place where roads cross between each other", ["inter"]),
          ("transport", "to carry across from one place to another", ["trans"]), ("transatlantic", "crossing the Atlantic Ocean", ["trans"]),
          ("supersonic", "faster than the speed of sound", ["super"]), ("semicircle", "half of a circle", ["semi"]), ("semifinal", "the round of a contest just before the final", ["semi"]),
          ("multicolored", "having many colors", ["multi"]), ("monorail", "a train that runs on one rail", ["mono"]), ("polygon", "a flat shape with many sides", ["poly"]),
          ("hydrant", "a pipe that supplies water for fighting fires", ["hydr"]), ("dehydrated", "having lost too much water", ["hydr"]),
          ("astronaut", "a person who travels to the stars and space", ["astro"]), ("astronomy", "the study of stars and planets", ["astro"]),
          ("incredible", "hard to believe", ["cred"]), ("conductor", "a person who leads an orchestra", ["duct"]), ("fraction", "a part broken from a whole", ["fract"]),
          ("fracture", "a break in a bone", ["fract"]), ("manual", "done by hand", ["manu"]), ("memorize", "to learn so you remember", ["mem"]),
          ("pendulum", "a weight that hangs and swings", ["pend"]), ("projector", "a machine that throws an image onto a screen", ["ject"]),
          ("evidence", "something you can see that shows what is true", ["vid"]), ("solar", "having to do with the sun", ["sol"]),
          ("century", "one hundred years", ["cent"]), ("dentist", "a doctor who takes care of teeth", ["dent"]), ("respiration", "the act of breathing", ["spir"]),
          ("photosynthesis", "how plants use light to make food", ["photo"]), ("percent", "out of one hundred", ["cent"]), ("monologue", "a long speech by one person", ["mono"])]
SUFFIX5 = [("-ology", "the study of", "geology"), ("-ist", "a person who does or studies something", "artist"), ("-ible / -able", "able to be", "visible"),
           ("-tion", "the act or result of", "invention"), ("-ous", "full of", "dangerous"), ("-ment", "the act or result of", "movement"),
           ("-ward", "in the direction of", "backward"), ("-hood", "the state of being", "childhood")]


def u_roots5(U, P):
    R = U.R
    RM = {r: m for r, m, ws in ROOTS5}
    RM["bio"] = "life"

    def m_root_mean():
        r, m, ws = R.choice(ROOTS5)
        others = list(dict.fromkeys(x for x in RM.values() if x != m))
        if m == "many":
            others = [o for o in others if o != "many"]
        return item("The words <i>%s</i> share the root <b>%s</b>. What does it mean?" % (", ".join(ws), r), m, R.sample(others, 3), "<b>%s</b> means “%s.”" % (r, m))

    def m_word_mean():
        w, m, rs = R.choice(WORDS5)
        others = [x[1] for x in WORDS5 if x[0] != w]
        return item("Use the root%s %s. What does <b>%s</b> mean?" % ("s" if len(rs) > 1 else "", " and ".join("<b>%s</b> (%s)" % (r, RM[r]) for r in rs), w), m,
                    R.sample(others, 3), "%s → <b>%s</b>: %s." % (" + ".join(rs), w, m))

    def m_which_word():
        r, m, ws = R.choice(ROOTS5)
        w = R.choice(ws)
        others = sorted(set(x for rr, mm, xs in ROOTS5 if mm != m for x in xs if x not in ws))
        return item("Which word has a root that means “%s”?" % m, w, R.sample(others, 3), "<b>%s</b> has the root <b>%s</b> (%s)." % (w, r, m))

    def m_suffix():
        s_, m, ex = R.choice(SUFFIX5)
        others = list(dict.fromkeys(x[1] for x in SUFFIX5 if x[1] != m))
        return item("What does the suffix <b>%s</b> mean, as in <i>%s</i>?" % (s_, ex), m, R.sample(others, 3), "<b>%s</b> means “%s.”" % (s_, m))

    sets = U.sets([
        ("What does the root mean?", [(m_root_mean, 20)]),
        ("Use roots to find meaning", [(m_word_mean, 20)]),
        ("Which word fits?", [(m_which_word, 20)]),
        ("Suffixes", [(m_suffix, 8), (m_word_mean, 12)]),
        ("Mixed practice", [(m_root_mean, 5), (m_which_word, 10), (m_suffix, 5)]),
    ])
    body = lesson(
        "<p>Greek and Latin <b>roots</b> and <b>affixes</b> give clues to the meanings of long words.</p>"
        "<ul><li><b>chron</b> = time · <b>logy</b> = study of · <b>astro</b> = star · <b>hydr</b> = water · <b>sol</b> = sun · <b>cent</b> = hundred</li>"
        "<li><b>anti</b> = against · <b>inter</b> = between · <b>trans</b> = across · <b>semi</b> = half · <b>multi</b>, <b>poly</b> = many · <b>mono</b> = one</li>"
        "<li><b>cred</b> = believe · <b>duct</b> = lead · <b>fract</b> = break · <b>manu</b> = hand · <b>mem</b> = remember · <b>pend</b> = hang</li></ul>"
        "<p>Break the word into parts, think about each meaning, then check the meaning in the sentence.</p>",
        [("<b>astronomy</b>", ["astro = star", "-nomy here means the study or laws of"], "the study of stars and planets"),
         ("<b>incredible</b>", ["in- = not", "cred = believe", "-ible = able to be"], "not able to be believed; hard to believe")],
        ["Guessing from one part only: <i>transport</i> is not just “across.”", "Thinking every word that contains the letters has the root (<i>centipede</i> has cent, but <i>center</i> does not).",
         "Forgetting the prefix changes the meaning: credible vs. incredible."])
    faq = [("Why learn Greek and Latin roots?", "Many science and math words come from Greek and Latin. Knowing a root like hydr (water) helps you understand hydrant, dehydrated and hydroelectric."),
           ("What is an affix?", "A prefix or a suffix: a word part added to the beginning or end of a root or base word."),
           ("What does -ology mean?", "The study of: biology (life), geology (earth), zoology (animals).")]
    return dict(code="L.5.4b", std="Use common, grade-appropriate Greek and Latin affixes and roots as clues to the meaning of a word (e.g., photograph, photosynthesis).",
                title="Greek and Latin Roots and Affixes", short="Greek and Latin roots",
                meta="Free Grade 5 Greek and Latin roots worksheets: chron, logy, astro, hydr, trans, inter, semi, cred, duct and more. 100 questions with answers (Common Core L.5.4b).",
                kb="Roots and affixes unlock long words", ks="astro = star, nomy = study: astronomy. semi = half: semicircle.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ figurative language
FIG5 = {"simile": ["The lake was as smooth as glass.", "Her laugh was like a bubbling brook.", "He ran like a rocket off the starting line.",
                   "The kitten was as light as a cotton ball.", "The night was as dark as ink.", "The crowd buzzed like a hive of bees.",
                   "My hands were as cold as icicles.", "The old door groaned like a tired giant.", "Her voice was as sweet as honey.",
                   "The hallway was as quiet as a tomb.", "The waves crashed like cymbals.", "The puppy's fur felt like velvet."],
        "metaphor": ["The classroom was a beehive of activity.", "My little brother is a tornado when he plays.", "The full moon was a silver coin.",
                     "Her words were daggers.", "The stars were scattered diamonds.", "The road was a gray snake through the hills.",
                     "Grandpa's garden is a jungle.", "The test was a mountain I had to climb.", "Laughter is music for the soul.",
                     "The baby's smile was sunshine on a rainy day.", "The traffic was a parking lot.", "The library is a treasure chest of stories."],
        "personification": ["The wind whispered through the trees.", "The old car coughed and wheezed up the hill.", "The sun smiled down on the picnic.",
                            "The leaves danced in the breeze.", "My alarm clock screamed at six o'clock.", "The flowers nodded their heads in the rain.",
                            "The waves reached out and grabbed the sand.", "Thunder grumbled in the distance.", "The stars winked at us from the sky.",
                            "The angry storm attacked the town.", "The kettle sang on the stove.", "Opportunity knocked on her door."],
        "hyperbole": ["I'm so hungry I could eat a whole elephant.", "This backpack weighs a ton.", "I've told you a million times to clean your room.",
                      "The line at the store was a mile long.", "My feet are killing me after that hike.", "I waited forever for the bus.",
                      "She has enough shoes to fill a stadium.", "He is as old as the hills.", "I laughed so hard I nearly died.",
                      "The homework took a hundred years to finish.", "My brother snores louder than a freight train.", "It's so hot you could fry an egg on the sidewalk."],
        "onomatopoeia": ["The bacon sizzled in the pan.", "Buzz! A bee flew past my ear.", "The door slammed with a loud bang.", "The cow said moo.",
                         "Drip, drip, drip went the leaky faucet.", "The balloon popped.", "We heard the crunch of snow under our boots.", "The clock went tick-tock.",
                         "Splash! The frog jumped into the pond.", "The dog woofed at the mail carrier.", "Thunder boomed over the hills.", "The bubbles fizzed in my glass."],
        "alliteration": ["Silly Sally sells seashells.", "Big brown bears bounce on blue balls.", "Peter picked a pile of purple plums.",
                         "The wild wind whipped and whistled.", "Five fluffy foxes frolicked in the field.", "Tiny Tina tiptoed to the table.",
                         "Mighty Max made marvelous muffins.", "Ten tired turtles took a trip.", "Crunchy carrots come in colorful crates.",
                         "Lucky Lily loves lemon lollipops.", "Daring dogs dig deep ditches.", "Busy bees buzz by the blooming bushes."]}
DEF = {"simile": "compares two things using like or as", "metaphor": "says one thing is another without like or as",
       "personification": "gives human actions or feelings to something that is not human", "hyperbole": "exaggerates a lot for effect",
       "onomatopoeia": "uses a word that sounds like the noise it names", "alliteration": "repeats the same first sound in nearby words"}
HYP_MEAN = [("This backpack weighs a ton.", "The backpack is very heavy."), ("I've told you a million times to clean your room.", "I have told you many times."),
            ("The line at the store was a mile long.", "The line was very long."), ("I waited forever for the bus.", "I waited a long time for the bus."),
            ("It's so hot you could fry an egg on the sidewalk.", "It is extremely hot."), ("My brother snores louder than a freight train.", "My brother snores very loudly."),
            ("I'm so hungry I could eat a whole elephant.", "I am very hungry."), ("The homework took a hundred years to finish.", "The homework took a long time."),
            ("The wind whispered through the trees.", "The wind made a soft sound in the trees."), ("The sun smiled down on the picnic.", "The sun was shining brightly on the picnic."),
            ("The old car coughed and wheezed up the hill.", "The old car struggled and made noises going up the hill."), ("Thunder grumbled in the distance.", "Thunder made a low, rumbling sound far away."),
            ("The kettle sang on the stove.", "The kettle whistled as the water boiled."), ("The angry storm attacked the town.", "The storm hit the town with great force.")]


def u_figurative5(U, P):
    R = U.R
    KS = list(FIG5)

    def m_kind():
        k = R.choice(KS)
        s_ = R.choice(FIG5[k])
        return item("What kind of figurative language is in this sentence?<br>%s" % q(s_), k, R.sample([x for x in KS if x != k], 3), "It is %s: it %s." % (k, DEF[k]))

    def m_find():
        k = R.choice(KS)
        s_ = R.choice(FIG5[k])
        wr = [R.choice(FIG5[x]) for x in R.sample([y for y in KS if y != k], 3)]
        return item("Which sentence uses <b>%s</b>?" % k, s_, wr, "<i>%s</i> %s." % (s_, DEF[k]))

    def m_def():
        k = R.choice(KS)
        return item("Which kind of figurative language %s?" % DEF[k], k, R.sample([x for x in KS if x != k], 3), "That is %s." % k)

    def m_mean():
        s_, m = R.choice(HYP_MEAN)
        return item("What does this sentence really mean?<br>%s" % q(s_), m, [x[1] for x in R.sample([y for y in HYP_MEAN if y[0] != s_], 3)], "It means: %s" % m)

    sets = U.sets([
        ("Simile, metaphor or personification?", [(m_kind, 14), (m_def, 6)]),
        ("Hyperbole, onomatopoeia and alliteration", [(m_find, 20)]),
        ("What does it mean?", [(m_mean, 14), (m_kind, 6)]),
        ("Name the figure of speech", [(m_kind, 20)]),
        ("Mixed practice", [(m_find, 10), (m_kind, 10)]),
    ])
    body = lesson(
        "<p><b>Figurative language</b> uses words in creative ways to make writing vivid.</p>"
        "<ul><li><b>Simile</b>: compares with like or as (<i>as smooth as glass</i>).</li><li><b>Metaphor</b>: says one thing is another (<i>my brother is a tornado</i>).</li>"
        "<li><b>Personification</b>: gives human qualities to things (<i>the wind whispered</i>).</li><li><b>Hyperbole</b>: a huge exaggeration (<i>this bag weighs a ton</i>).</li>"
        "<li><b>Onomatopoeia</b>: a word that sounds like its noise (<i>sizzle, buzz, bang</i>).</li><li><b>Alliteration</b>: the same first sound repeated (<i>five fluffy foxes</i>).</li></ul>",
        [("<i>The leaves danced in the breeze.</i>", ["Leaves cannot really dance.", "A human action given to leaves."], "personification"),
         ("<i>I've told you a million times.</i>", ["Nobody has said it a million times."], "hyperbole")],
        ["Mixing up metaphor and personification: personification gives a human action, a metaphor says one thing is another.",
         "Calling any big number hyperbole: <i>The stadium holds 50,000 people</i> may be true.", "Thinking alliteration needs the same letter; it needs the same sound."])
    faq = [("What is personification?", "Giving human actions or feelings to animals, objects or ideas, like 'The sun smiled.'"),
           ("What is hyperbole?", "An extreme exaggeration that is not meant to be taken literally, like 'I'm so tired I could sleep for a year.'"),
           ("What is onomatopoeia?", "A word that imitates a sound, such as buzz, sizzle, crash or meow.")]
    return dict(code="L.5.5a", std="Interpret figurative language, including similes and metaphors, in context.", title="Figurative Language", short="Figurative language",
                meta="Free Grade 5 figurative language worksheets: similes, metaphors, personification, hyperbole, onomatopoeia and alliteration. 100 questions with answers (Common Core L.5.5a).",
                kb="Figurative language paints pictures with words", ks="Simile, metaphor, personification, hyperbole, onomatopoeia, alliteration.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ homographs
HOMO = [("bat", "A bat flew out of the cave at dusk.", "a flying animal", "a stick for hitting a ball"), ("bat", "Leo swung the bat and hit a home run.", "a stick for hitting a ball", "a flying animal"),
        ("bark", "The dog's bark woke the baby.", "the sound a dog makes", "the outer covering of a tree"), ("bark", "The bark of the birch tree is white.", "the outer covering of a tree", "the sound a dog makes"),
        ("bow", "She tied a red bow on the gift.", "a knot with loops", "to bend forward at the waist"), ("bow", "The actors bow at the end of the play.", "to bend forward at the waist", "a knot with loops"),
        ("close", "Please close the window.", "to shut", "near"), ("close", "Our house is close to the school.", "near", "to shut"),
        ("desert", "Cactuses grow in the hot desert.", "a dry, sandy region", "to leave someone alone"), ("desert", "A good friend will not desert you.", "to leave someone alone", "a dry, sandy region"),
        ("lead", "The pencil's lead broke.", "the gray center of a pencil", "to guide or go first"), ("lead", "Ava will lead the parade.", "to guide or go first", "the gray center of a pencil"),
        ("live", "We watched a live concert.", "happening right now, not recorded", "to have your home somewhere"), ("live", "Penguins live in cold places.", "to have your home somewhere", "happening right now, not recorded"),
        ("minute", "Wait a minute, please.", "sixty seconds", "very tiny"), ("minute", "The scientist saw a minute bug through the microscope.", "very tiny", "sixty seconds"),
        ("present", "I wrapped a present for my sister.", "a gift", "to show or give formally"), ("present", "Our group will present the project tomorrow.", "to show or give formally", "a gift"),
        ("record", "She set a new record in the race.", "the best result ever", "to save sound or video"), ("record", "Let's record the bird's song.", "to save sound or video", "the best result ever"),
        ("tear", "A tear rolled down his cheek.", "a drop of water from the eye", "to rip"), ("tear", "Don't tear the paper.", "to rip", "a drop of water from the eye"),
        ("wind", "The wind blew the leaves away.", "moving air", "to turn or twist"), ("wind", "Wind the string around the kite spool.", "to turn or twist", "moving air"),
        ("wound", "The nurse cleaned the wound on his knee.", "an injury", "turned or twisted"), ("wound", "The path wound through the forest.", "turned or twisted", "an injury"),
        ("object", "Find an object that is round.", "a thing", "to disagree"), ("object", "Many people object to the new rule.", "to disagree", "a thing"),
        ("row", "We sat in the front row.", "a line of seats or things", "to move a boat with oars"), ("row", "We had to row across the lake.", "to move a boat with oars", "a line of seats or things"),
        ("bass", "Dad caught a bass at the lake.", "a kind of fish", "a low musical sound or instrument"), ("bass", "My uncle plays the bass in a band.", "a low musical sound or instrument", "a kind of fish"),
        ("park", "We had a picnic in the park.", "an outdoor area with grass and trees", "to stop and leave a car"), ("park", "Mom will park the car near the store.", "to stop and leave a car", "an outdoor area with grass and trees"),
        ("spring", "Flowers bloom in the spring.", "the season after winter", "a coiled piece of metal"), ("spring", "The toy pops up with a spring.", "a coiled piece of metal", "the season after winter"),
        ("trunk", "The elephant lifted its trunk.", "an elephant's long nose", "the storage space of a car"), ("trunk", "Put the bags in the trunk.", "the storage space of a car", "an elephant's long nose"),
        ("bank", "We sat on the bank of the river.", "the land beside a river", "a place to keep money"), ("bank", "Grandma put her money in the bank.", "a place to keep money", "the land beside a river"),
        ("fair", "The rules are fair to everyone.", "equal and right", "an event with rides and games"), ("fair", "We won a prize at the county fair.", "an event with rides and games", "equal and right")]


def u_homographs(U, P):
    R = U.R
    allm = sorted(set(x[2] for x in HOMO))

    def m_mean():
        w, s_, m, other = R.choice(HOMO)
        wr = [other] + R.sample([x for x in allm if x not in (m, other)], 2)
        return item("What does <b>%s</b> mean in this sentence?<br>%s" % (w, q(s_.replace(w, "<u>%s</u>" % w, 1) if w in s_ else s_.replace(w.capitalize(), "<u>%s</u>" % w.capitalize(), 1))), m, wr,
                    "Here <b>%s</b> means “%s.” It can also mean “%s.”" % (w, m, other))

    def m_which():
        w, s_, m, other = R.choice(HOMO)
        twin = [x for x in HOMO if x[0] == w and x[1] != s_][0][1]
        wr = [twin] + [x[1] for x in R.sample([y for y in HOMO if y[0] != w], 2)]
        return item("In which sentence does <b>%s</b> mean “%s”?" % (w, m), s_, wr, "In <i>%s</i>, %s means %s." % (s_, w, m))

    def m_two():
        w, s_, m, other = R.choice(HOMO)
        good = "“%s” and “%s”" % (m, other) if m < other else "“%s” and “%s”" % (other, m)
        bad = []
        for x in R.sample([y for y in HOMO if y[0] != w], 6):
            t = "“%s” and “%s”" % (x[2], x[3]) if x[2] < x[3] else "“%s” and “%s”" % (x[3], x[2])
            if t not in bad:
                bad.append(t)
        return item("The word <b>%s</b> is a homograph. Which two meanings can it have?" % w, good, bad[:3], "<b>%s</b> can mean %s." % (w, good))

    sets = U.sets([
        ("What does it mean here?", [(m_mean, 20)]),
        ("Find the sentence", [(m_which, 20)]),
        ("Two meanings", [(m_two, 14), (m_mean, 6)]),
        ("More homographs", [(m_mean, 10), (m_which, 10)]),
        ("Mixed practice", [(m_which, 6), (m_mean, 6), (m_two, 8)]),
    ])
    body = lesson(
        "<p><b>Homographs</b> are words that are spelled the same but have different meanings. Some are also said differently.</p>"
        "<ul><li><i>The dog's <b>bark</b></i> / <i>the tree's <b>bark</b></i></li><li><i>a <b>tear</b> (TEER) on her cheek</i> / <i><b>tear</b> (TAIR) the paper</i></li>"
        "<li><i>a <b>minute</b> (MIN-it) of time</i> / <i>a <b>minute</b> (my-NOOT) bug</i></li></ul>"
        "<p>Use the other words in the sentence (context clues) to decide which meaning fits.</p>",
        [("<i>We sat on the bank of the river.</i>", ["river is the clue."], "the land beside a river"), ("<i>Wind the string around the spool.</i>", ["You turn string around something."], "to turn or twist")],
        ["Choosing the most common meaning without reading the sentence.", "Mixing up homographs and homophones: homophones sound the same but are spelled differently (their/there).",
         "Forgetting that the pronunciation can change with the meaning."])
    faq = [("What is a homograph?", "A word spelled the same as another word but with a different meaning, like bat (animal) and bat (for baseball)."),
           ("How are homographs different from homophones?", "Homographs have the same spelling. Homophones have the same sound but different spellings, like to, too and two."),
           ("How do you know which meaning is right?", "Read the whole sentence and use context clues.")]
    return dict(code="L.5.5c", std="Use the relationship between particular words (e.g., synonyms, antonyms, homographs) to better understand each of the words.",
                title="Homographs: Same Spelling, Different Meanings", short="Homographs",
                meta="Free Grade 5 homographs worksheets: bark, bat, bow, tear, wind, lead and more in context. 100 questions with answers (Common Core L.5.5c).",
                kb="Homographs look the same but mean different things", ks="A dog's bark / a tree's bark. Use context clues to choose the meaning.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ inferences
PLACE = {"a library": ["Shelves of books lined the walls.", "A sign said “Quiet, please.”", "Ella checked out three books.", "People whispered at the long tables.", "A woman stamped the due date inside a book."],
         "a beach": ["Waves crashed on the sand.", "Seagulls squawked overhead.", "Leo built a sandcastle.", "The air smelled like salt.", "People sat under colorful umbrellas."],
         "an airport": ["People rolled suitcases toward the gates.", "A voice announced that boarding would begin soon.", "Planes roared on the runway.", "We showed our tickets.", "Travelers waited in a security line."],
         "a dentist's office": ["The chair leaned back under a bright light.", "Someone handed me a new toothbrush.", "I heard a soft buzzing drill.", "Posters of smiling teeth hung on the walls.", "I was told to rinse and spit."],
         "a farm": ["A rooster crowed at sunrise.", "Cows mooed in the barn.", "A tractor rumbled across the field.", "Chickens pecked at grain.", "We collected eggs in a basket."],
         "a movie theater": ["The lights dimmed.", "Everyone held buckets of popcorn.", "The giant screen lit up.", "People whispered, “Shh!”", "We found our seats in row G."],
         "a grocery store": ["Carts squeaked down the aisles.", "Mom weighed the apples on a scale.", "A worker stacked cans on a shelf.", "We waited in the checkout line.", "The freezer section felt cold."],
         "a hospital": ["Nurses walked quickly down the halls.", "A doctor checked the patient's chart.", "Machines beeped softly.", "Visitors carried flowers and balloons.", "A patient rested in a bed with rails."],
         "a zoo": ["A lion yawned behind the glass.", "Kids pressed their faces to the penguin tank.", "A map showed where the monkeys lived.", "A keeper tossed fish to the seals.", "We bought tickets at the front gate."],
         "a campsite": ["We set up a tent.", "Sparks rose from the campfire.", "Marshmallows toasted on sticks.", "Owls hooted in the dark woods.", "We zipped our sleeping bags."],
         "a bakery": ["The smell of fresh bread filled the air.", "Cupcakes sat in a glass case.", "A baker pulled a tray from the oven.", "Flour dusted the counter.", "We chose two cinnamon rolls."],
         "a swimming pool": ["Kids splashed in the shallow end.", "The lifeguard blew a whistle.", "The air smelled like chlorine.", "Swimmers raced in lanes.", "Wet footprints covered the deck."]}
SEASON = {"winter": ["Snow covered the yard.", "We wore thick coats and mittens.", "Icicles hung from the roof.", "We drank hot cocoa by the fire.", "Kids built a snowman."],
          "summer": ["The sun was blazing hot.", "We ran through the sprinkler.", "School was out for vacation.", "Ice cream melted down my hand.", "Fireflies blinked in the evening."],
          "fall": ["Orange and red leaves crunched under our feet.", "We picked pumpkins at the farm.", "The air turned cool and crisp.", "We raked the leaves into a big pile.", "Geese flew south in a V."],
          "spring": ["Tulips pushed up through the soil.", "Baby birds chirped in a new nest.", "Rain showers came and went.", "The trees grew new green leaves.", "Lambs were born on the farm."]}
JOBS = {"a firefighter": ["She slid down the pole when the alarm rang.", "She put on a helmet and heavy boots.", "She sprayed water from a long hose.", "She climbed a tall ladder to a window."],
        "a chef": ["He chopped onions with a sharp knife.", "He tasted the soup and added salt.", "He wore a tall white hat.", "He plated the food for the customers."],
        "a pilot": ["She checked the instruments in the cockpit.", "She talked to the control tower.", "She told the passengers to fasten their seat belts.", "She steered the plane down the runway."],
        "a veterinarian": ["He listened to the dog's heartbeat.", "He gave the cat a shot.", "He checked a rabbit's teeth.", "He wrapped a bandage around a puppy's paw."],
        "a mail carrier": ["She carried a heavy bag of letters.", "She walked from house to house.", "She put packages on porches.", "She sorted envelopes by street."],
        "a teacher": ["He wrote the lesson on the board.", "He graded spelling tests.", "He read a story to the class.", "He helped a student with long division."],
        "a farmer": ["She milked the cows at dawn.", "She drove a tractor across the field.", "She planted rows of corn.", "She fed the pigs and chickens."],
        "a dentist": ["He looked at the patient's teeth with a tiny mirror.", "He cleaned a cavity.", "He told the patient to floss every day.", "He took X-rays of the teeth."]}
GEN = [("Maya came inside with a wet umbrella and muddy boots.", "It was raining outside.", ["It was a sunny day.", "Maya had been swimming.", "Maya just woke up."]),
       ("Leo's stomach growled, and he kept looking at the clock until lunch.", "Leo was hungry.", ["Leo was sleepy.", "Leo was angry.", "Leo was late for school."]),
       ("The kitchen smelled smoky, and the smoke alarm was beeping.", "Something was burning in the kitchen.", ["Someone was baking a perfect cake.", "The house was being cleaned.", "The family was asleep."]),
       ("Ella hugged the trophy and smiled for the camera.", "Ella won a contest.", ["Ella lost the game.", "Ella bought a trophy at the store.", "Ella was nervous."]),
       ("The ground was covered in branches, and the power was out.", "There had been a big storm.", ["It was a calm, sunny day.", "Someone planted new trees.", "It was the middle of summer vacation."]),
       ("Kai yawned, rubbed his eyes and put on his pajamas.", "Kai was getting ready for bed.", ["Kai was going to school.", "Kai was eating breakfast.", "Kai was excited for a party."]),
       ("The audience stood up and clapped for five minutes.", "The audience loved the show.", ["The show was boring.", "The audience was leaving early.", "The show had not started yet."]),
       ("Nora's dog wagged its tail and ran to the door with its leash in its mouth.", "The dog wanted to go for a walk.", ["The dog was afraid.", "The dog was hungry for dinner.", "The dog was sick."]),
       ("Owen studied every night and checked his answers twice.", "Owen cares about doing well in school.", ["Owen does not like school.", "Owen is a careless worker.", "Owen never does homework."]),
       ("The girls packed sunscreen, towels and a beach ball.", "The girls were going to the beach.", ["The girls were going skiing.", "The girls were going to school.", "The girls were going to the library."]),
       ("When Sam saw his report card, he pumped his fist and shouted, “Yes!”", "Sam got good grades.", ["Sam got bad grades.", "Sam lost his report card.", "Sam was confused."]),
       ("Grandma's hands were covered in flour, and the oven timer was ticking.", "Grandma was baking.", ["Grandma was gardening.", "Grandma was painting.", "Grandma was sleeping."]),
       ("The streets were empty, and all the stores had their lights off.", "It was very late at night.", ["It was a busy afternoon.", "There was a parade.", "It was lunchtime."]),
       ("Chloe kept glancing at the door, tapping her foot and checking her phone.", "Chloe was waiting for someone.", ["Chloe was asleep.", "Chloe was relaxed and bored.", "Chloe was cooking."]),
       ("The plant's leaves were brown and droopy, and the soil was cracked.", "The plant had not been watered.", ["The plant had too much water.", "The plant was brand new.", "The plant was growing fast."]),
       ("Ruby's knees were scraped, and her bike lay on its side.", "Ruby fell off her bike.", ["Ruby won a bike race.", "Ruby bought a new bike.", "Ruby was riding the bus."]),
       ("Everyone wore costumes and carried bags of candy from door to door.", "It was Halloween.", ["It was Thanksgiving.", "It was the first day of school.", "It was a snow day."]),
       ("The baby bird opened its beak wide and chirped loudly when its mother landed.", "The baby bird was hungry.", ["The baby bird was scared of its mother.", "The baby bird was learning to fly.", "The baby bird was asleep."])]


NEAR = [{"a beach", "a swimming pool"}, {"a hospital", "a dentist's office"}, {"a farm", "a zoo"}, {"a bakery", "a grocery store"}]


def far(key):
    return [k for k in PLACE if k != key and not any(key in g and k in g for g in NEAR)]


def u_inferences(U, P):
    R = U.R

    def pick(d, k):
        key = R.choice(list(d))
        clues = R.sample(d[key], 2)
        return key, clues

    def m_place():
        key, cl = pick(PLACE, "place")
        return item("Read the clues. Where are the people most likely?<br>%s" % PAS % " ".join(cl), key, R.sample(far(key), 3),
                    "The clues (%s) point to %s." % ("; ".join(c.rstrip(".") for c in cl), key))

    def m_season():
        key, cl = pick(SEASON, "season")
        return item("Read the clues. What season is it most likely?<br>%s" % PAS % " ".join(cl), key, [k for k in SEASON if k != key],
                    "These clues describe %s." % key)

    def m_job():
        key, cl = pick(JOBS, "job")
        return item("Read the clues. What is this person's job?<br>%s" % PAS % " ".join(cl), key, R.sample([k for k in JOBS if k != key], 3),
                    "The actions are what %s does." % key)

    def m_gen():
        t, a, w = R.choice(GEN)
        return item("Read the sentence. What can you infer?<br>%s" % q(t), a, w, "The clues in the sentence support this inference: %s" % a)

    def m_support():
        key, cl = pick(PLACE, "place")
        other = R.sample(far(key), 3)
        wr = [R.choice(PLACE[o]) for o in other]
        return item("Which clue best supports the inference that the story takes place at <b>%s</b>?" % key.split(" ", 1)[1], cl[0], wr,
                    "<i>%s</i> is a detail you would find at %s." % (cl[0], key))

    sets = U.sets([
        ("Where are they?", [(m_place, 20)]),
        ("What season is it? Who is it?", [(m_season, 10), (m_job, 10)]),
        ("What can you infer?", [(m_gen, 18), (m_place, 2)]),
        ("Find the supporting clue", [(m_support, 20)]),
        ("Mixed practice", [(m_job, 8), (m_place, 6), (m_season, 6)]),
    ])
    body = lesson(
        "<p>An <b>inference</b> is a smart guess based on <b>clues in the text</b> plus <b>what you already know</b>.</p>"
        "<p><b>Text clues + what I know = inference</b></p>"
        "<p><i>Maya came in with a wet umbrella and muddy boots.</i> The text does not say it rained, but wet umbrellas and mud are clues, so you can infer that it was raining.</p>"
        "<p>When you answer, <b>quote accurately</b>: point to the exact words that support your inference.</p>",
        [("<i>Sparks rose from the fire. We zipped our sleeping bags.</i> Where are they?", ["Clues: fire, sleeping bags.", "Those are found when camping."], "a campsite"),
         ("<i>Leo's stomach growled as he watched the clock until lunch.</i>", ["Clue: stomach growled.", "I know that happens when I'm hungry."], "Leo was hungry.")],
        ["Guessing without a clue from the text.", "Choosing something that might be true but has no support.", "Reading only one clue instead of all of them."])
    faq = [("What is an inference?", "A conclusion you reach by combining clues from the text with what you already know."),
           ("How is an inference different from a guess?", "An inference is supported by evidence in the text. A guess may have no evidence."),
           ("What does 'quote accurately' mean?", "Use the author's exact words when you explain what the text says or what you inferred.")]
    return dict(code="RL.5.1, RI.5.1", std="Quote accurately from a text when explaining what the text says explicitly and when drawing inferences from the text.",
                title="Making Inferences", short="Making inferences",
                meta="Free Grade 5 inference worksheets: use text clues to infer the setting, the season, a character's job and what happened. 100 questions with answers (Common Core RL.5.1).",
                kb="Text clues + what you know = inference", ks="The text does not say it directly. Find the clues, add what you know, and check that the text supports it.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ summarizing
SUMS = [("Zoe wanted a puppy, but her parents said she needed to show she was responsible.", ["She fed the neighbor's cat every day for a month.", "Her parents saw how careful she was and adopted a puppy from the shelter."],
         ["Zoe's favorite color is green.", "The neighbor's cat was orange.", "The shelter was on Oak Street."], "Zoe proved she was responsible by caring for a neighbor's cat, so her parents let her adopt a puppy."),
        ("Honeybees live together in hives.", ["Worker bees collect nectar and pollen from flowers.", "They turn the nectar into honey that feeds the hive in winter."],
         ["Some people are afraid of bees.", "Bees have five eyes.", "A bee's wings beat very fast."], "Honeybees work together in hives, collecting nectar and making honey to feed the hive in winter."),
        ("Leo's team was losing by ten points at halftime.", ["The coach told them to pass more and play as a team.", "In the second half they worked together and won by two points."],
         ["The gym was very hot.", "Leo's shoes were new.", "The other team wore red jerseys."], "Leo's team was behind at halftime, but by passing and working together they came back to win."),
        ("The Great Wall of China is one of the longest structures ever built.", ["It was built over many centuries to protect China from invaders.", "Today it is a famous place that millions of tourists visit."],
         ["Some parts of the wall are steep.", "There are gift shops nearby.", "Many photos of it are online."], "The Great Wall of China is a huge, very old wall built for protection that is now visited by millions of people."),
        ("A small town's library was too old and crowded.", ["The children held bake sales and car washes to raise money.", "After two years, the town opened a new library with a kids' reading room."],
         ["The old library had a blue door.", "The cookies at the bake sale were chocolate chip.", "One car wash day was very cold."], "Kids in a small town raised money for two years to help build a new library."),
        ("Monarch butterflies make an amazing journey each fall.", ["They fly thousands of miles from Canada and the United States to Mexico.", "In spring, their great-grandchildren fly back north."],
         ["Monarchs are orange and black.", "Some people plant flowers in their yards.", "Butterflies taste with their feet."], "Each fall, monarch butterflies fly thousands of miles to Mexico, and later generations return north in spring."),
        ("Ravi was nervous about his first piano recital.", ["He practiced every day for weeks.", "At the recital, he played the song without a mistake and felt proud."],
         ["The piano was black and shiny.", "His sister wore a yellow dress.", "There were cookies after the show."], "Ravi was nervous about his recital, but after weeks of practice he played perfectly and felt proud."),
        ("Volcanoes form where melted rock pushes up through Earth's crust.", ["When pressure builds, the volcano can erupt and send out lava and ash.", "Over time, cooled lava can build mountains and even islands."],
         ["Volcano is a fun word to say.", "Some volcanoes have funny names.", "Lava glows orange."], "Volcanoes form where melted rock pushes up, and their eruptions can build new mountains and islands."),
        ("Grace found an injured bird in her backyard.", ["She gently put it in a box and took it to a wildlife center.", "A few weeks later, the bird was healthy and was set free."],
         ["Grace's backyard has a swing.", "The box once held her shoes.", "It was a Tuesday."], "Grace rescued an injured bird and took it to a wildlife center, where it healed and was released."),
        ("Plants make their own food through photosynthesis.", ["They use sunlight, water and carbon dioxide.", "They make sugar for energy and give off oxygen that animals breathe."],
         ["Some plants have pretty flowers.", "Cactuses have spines.", "Many people keep plants in their kitchens."], "Plants use sunlight, water and carbon dioxide to make food and give off the oxygen animals need."),
        ("Owen and his brother always argued about whose turn it was to do chores.", ["Their mom made a chart with a schedule for each week.", "With the chart, the arguing stopped and the chores got done."],
         ["Owen's brother is two years older.", "The chart was on the fridge.", "They have a gray cat."], "Owen and his brother stopped arguing about chores after their mom made a weekly chore chart."),
        ("Recycling turns used materials into new products.", ["Paper, plastic, glass and metal can be collected and processed.", "Recycling saves resources and keeps trash out of landfills."],
         ["Recycling bins are often blue.", "Some cans are made of aluminum.", "Trucks pick up bins early in the morning."], "Recycling processes used paper, plastic, glass and metal into new products, saving resources and reducing trash."),
        ("Mia's class planted a garden in an empty lot.", ["They pulled weeds, built raised beds and planted vegetables.", "By fall, they harvested enough food to share with a local food bank."],
         ["Mia wore a sun hat.", "One student found a worm.", "The lot was next to a bakery."], "Mia's class turned an empty lot into a garden and shared their harvest with a food bank."),
        ("The Wright brothers made the first powered airplane flight in 1903.", ["They had built and tested gliders for years.", "Their flight lasted only twelve seconds, but it changed travel forever."],
         ["The brothers also fixed bicycles.", "The weather that day was windy.", "Many people watch planes at airports today."], "After years of testing, the Wright brothers made the first powered airplane flight in 1903, which changed travel."),
        ("Kai lost his library book and was worried.", ["He looked under his bed, in his backpack and in the car.", "He finally found it in the freezer, where his little sister had hidden it."],
         ["Kai's bed has blue sheets.", "The car was dirty.", "The freezer had ice cream in it."], "Kai searched everywhere for his lost library book and finally found it in the freezer, where his sister had hidden it."),
        ("Sea turtles face many dangers.", ["Plastic in the ocean and loss of nesting beaches harm them.", "People help by cleaning beaches and protecting nests."],
         ["Some sea turtles are green.", "Turtles have shells.", "Beaches can be crowded in summer."], "Sea turtles are threatened by plastic and lost nesting beaches, but people help by cleaning beaches and protecting nests."),
        ("Ella was the new girl at school and did not know anyone.", ["At recess, a girl named Hana asked her to join a game of tag.", "By the end of the week, Ella and Hana were best friends."],
         ["Ella's backpack was purple.", "Recess was at 10:30.", "The school had a big slide."], "Ella was new and lonely until Hana invited her to play, and they quickly became best friends."),
        ("Earthquakes happen when large pieces of Earth's crust move suddenly.", ["The movement sends out waves that shake the ground.", "Strong earthquakes can damage buildings and roads."],
         ["Earthquake is a compound word.", "Some people sleep through small earthquakes.", "Maps can be colorful."], "Earthquakes happen when pieces of Earth's crust move suddenly, shaking the ground and sometimes causing damage.")]


def u_summarizing(U, P):
    R = U.R

    def text(s):
        intro, key, minor, summ = s
        sents = [intro] + key[:]
        for m in minor:
            sents.insert(R.randint(1, len(sents)), m)
        return " ".join(sents)

    def m_best():
        s = R.choice(SUMS)
        t = text(s)
        others = [x[3] for x in R.sample([y for y in SUMS if y != s], 2)]
        return item("Read the passage. Which is the best summary?<br>" + PAS % t, s[3], [R.choice(s[2])] + others,
                    "A summary tells the most important ideas in a few words. The other choices are a small detail or about a different passage.")

    def m_minor():
        s = R.choice(SUMS)
        t = text(s)
        m = R.choice(s[2])
        return item("Read the passage. Which detail is <b>not</b> important enough to include in a summary?<br>" + PAS % t, m, [s[0]] + s[1],
                    "<i>%s</i> is a small detail that does not help explain the main events or ideas." % m)

    def m_key():
        s = R.choice(SUMS)
        t = text(s)
        k = R.choice(s[1])
        return item("Read the passage. Which detail is important enough to include in a summary?<br>" + PAS % t, k, s[2],
                    "<i>%s</i> is a key event or idea." % k)

    def m_bad():
        s = R.choice(SUMS)
        t = text(s)
        good = "It tells only the most important ideas, in the writer's own words."
        ch = ["It includes every detail from the passage.", "It adds the reader's opinion about the passage.", "It copies the passage word for word."]
        return item("Read the passage and the summary. Why is this a good summary?<br>%s<br>Summary: %s" % (PAS % t, q(s[3])), good, ch,
                    "A good summary is short, includes the key ideas and leaves out small details and opinions.")

    sets = U.sets([
        ("Choose the best summary", [(m_best, 18)]),
        ("Important or not?", [(m_minor, 10), (m_key, 10)]),
        ("Key details", [(m_key, 12), (m_best, 8)]),
        ("Small details to leave out", [(m_minor, 14), (m_bad, 6)]),
        ("Mixed practice", [(m_best, 4), (m_key, 6), (m_minor, 6), (m_bad, 4)]),
    ])
    body = lesson(
        "<p>A <b>summary</b> retells the most important ideas of a text in your own words. It is much shorter than the text.</p>"
        "<ul><li>For a <b>story</b>: who the main character is, the problem, the key events and how it ends.</li>"
        "<li>For <b>nonfiction</b>: the main idea and the key details that support it.</li>"
        "<li>Leave out small details, examples and your own opinions.</li></ul>",
        [("A story: Kai searches his bed, backpack and car for his library book and finds it in the freezer.", ["Problem: lost book.", "End: found in the freezer."], "Kai searched everywhere for his lost book and found it in the freezer."),
         ("Is <i>The bins are blue</i> needed in a summary about recycling?", ["It does not explain what recycling is or why it matters."], "No")],
        ["Retelling every detail.", "Adding opinions (<i>This was a great story</i>).", "Copying sentences from the text instead of using your own words."])
    faq = [("What should a summary include?", "The main idea or main events and the most important details, in your own words."),
           ("How long should a summary be?", "Much shorter than the text: often one to three sentences for a short passage."),
           ("What is the difference between a summary and a theme?", "A summary tells what happens. A theme tells the lesson the story teaches.")]
    return dict(code="RL.5.2, RI.5.2", std="Summarize the text. Determine two or more main ideas of a text and explain how they are supported by key details; summarize the text.",
                title="Summarizing Stories and Nonfiction", short="Summarizing",
                meta="Free Grade 5 summarizing worksheets: choose the best summary and decide which details are important. 100 questions with answers (Common Core RL.5.2, RI.5.2).",
                kb="A summary keeps only the most important ideas", ks="Tell the key events or main ideas in your own words. Leave out small details and opinions.",
                body=body, faq=faq, sets=sets)


UNITS = [("greek-and-latin-roots", 8, u_roots5), ("figurative-language", 9, u_figurative5), ("homographs", 10, u_homographs),
         ("making-inferences", 11, u_inferences), ("summarizing", 12, u_summarizing)]
