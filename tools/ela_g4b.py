# -*- coding: utf-8 -*-
"""US ELA Grade 4 – conventions (L.4.2) and vocabulary (L.4.4b, L.4.5)."""
from ela_common import item, item_cs, lesson, q, u, cap

# sentences with [proper nouns] and {common nouns that must stay lowercase}
CAPS = ["We visited the [Grand Canyon] with my {aunt}.", "My {uncle} works for the [Red Cross].", "[Dr. Patel] is our family {doctor}.",
        "We learned about the [Civil War] in {history} class.", "My grandma speaks [Spanish] and [English].", "The [Mississippi River] flows into the [Gulf of Mexico].",
        "Our {principal}, [Mrs. Ortiz], read a story to the {class}.", "We celebrate [Independence Day] in the {summer}.", "My {dad} drives a [Ford] {truck}.",
        "The [Rocky Mountains] are covered in snow in {winter}.", "[Mom] said we could go to the {park}.", "My {mom} said we could go to the {park}.",
        "We read a book about [Abraham Lincoln] for our {project}.", "The [Pacific Ocean] is the largest {ocean}.", "Our {class} visited the [Museum of Natural History].",
        "[Uncle Ray] took us fishing at [Lake Tahoe].", "The {president} lives in the [White House].", "[President Lincoln] gave a famous {speech}.",
        "My {cousin} moved to [Seattle, Washington].", "We watched the [Super Bowl] on {television}.", "[Thanksgiving] is on the fourth [Thursday] in [November].",
        "The [Statue of Liberty] stands in [New York Harbor].", "Our {team} won the [Little League] {championship}.", "We learned [French] from a {teacher} named [Ms. Dubois].",
        "The [Sahara Desert] is very hot and dry.", "My {sister} goes to [Lincoln Elementary School].", "The {store} on [Main Street] sells {bikes}.",
        "We drove across the [Golden Gate Bridge] in [San Francisco].", "The [Boy Scouts] planted {trees} in the {park}.", "Our {neighbor}, [Mr. Kim], has a garden full of {roses}.",
        "We flew over the [Atlantic Ocean] to visit [Ireland].", "My {friend} [Hana] plays the {violin}.", "The [Liberty Bell] is in [Philadelphia].",
        "Our {class} wrote letters to [Senator Lopez].", "[Grandpa Joe] grew up on a {farm} in [Iowa].", "We hiked in [Yellowstone National Park] last {summer}.",
        "My {teacher} reads [Harry's Big Day] to the {class} every {spring}.", "The [Nile River] is in [Africa].", "We ate {pizza} at [Tony's Pizza Place] on [Friday].",
        "My {aunt} teaches [Chinese] at a {college}.", "[Martin Luther King Jr. Day] is in [January].", "The [Hoover Dam] is on the [Colorado River].",
        "We bought {apples} at the [Riverside Farmers Market].", "[Captain Smith] steered the {ship} through the {storm}.", "Our {town} has a parade on [Memorial Day]."]


def u_capitalization4(U, P):
    R = U.R

    def parts(t):
        import re
        good = re.sub(r"[\[\]{}]", "", t)
        props = re.findall(r"\[([^\]]+)\]", t)
        comms = re.findall(r"\{([^}]+)\}", t)
        return good, props, comms

    def m_correct():
        t = R.choice(CAPS)
        good, props, comms = parts(t)
        bad = []
        for p in props:
            low = " ".join(w.lower() if w not in ("of",) else w for w in p.split())
            if low != p:
                bad.append(good.replace(p, low, 1))
        for c in comms:
            bad.append(good.replace(c, cap(c), 1))
        for p in props:
            ws = p.split()
            if len(ws) > 1:
                bad.append(good.replace(p, ws[0] + " " + " ".join(w.lower() for w in ws[1:]), 1))
        plain = [w for w in good.rstrip(".").split()[1:] if w.islower() and w.isalpha() and w not in comms and w not in ("a", "an", "the", "of", "and", "in", "on", "to", "for")]
        R.shuffle(plain)
        for w in plain[:2]:
            bad.append(good.replace(" " + w + " ", " " + cap(w) + " ", 1))
        bad = [b for b in dict.fromkeys(bad) if b != good]
        if len(bad) < 3:
            return None
        return item_cs("Which sentence uses capital letters correctly?", good, R.sample(bad, 3),
                       "Proper nouns get capital letters (%s). Common nouns do not (%s)." % (", ".join(props), ", ".join(comms) or "—"))

    def m_needs():
        t = R.choice(CAPS)
        good, props, comms = parts(t)
        if not props:
            return None
        p = R.choice(props)
        word = R.choice([w.strip(".,") for w in p.split() if w[0].isupper() and w.strip(".,").lower() not in ("of",)])
        lower = good
        for pp in props:
            lower = lower.replace(pp, pp.lower())
        lower = lower[0].lower() + lower[1:]
        ws = [w.strip(".,") for w in lower.split()]
        bad_set = {w.strip(".,").lower() for pp in props for w in pp.split()} | {ws[0]}
        cands = list(dict.fromkeys(w for w in ws if w.lower() not in bad_set and w.isalpha()))
        if len(cands) < 3:
            return None
        return item_cs("Which word (not the first word) should begin with a capital letter?<br>%s" % q(lower), word.lower(), R.sample(cands, 3),
                       "<b>%s</b> is part of the proper noun <b>%s</b>." % (word.lower(), p))

    def m_rule():
        rows = [("Mom", "when it is used as a name", "My mom is here."), ("Aunt", "when it comes before a name", "Aunt Rosa"),
                ("Doctor", "when it is a title before a name", "Doctor Lee"), ("English", "because it is the name of a language", ""),
                ("Monday", "because it is the name of a day", ""), ("Lake", "when it is part of a place name", "Lake Erie"),
                ("President", "when it is a title before a name", "President Lincoln"), ("Street", "when it is part of a street name", "Oak Street")]
        w, r, ex = R.choice(rows)
        opts = ["when it is used as a name", "when it comes before a name", "when it is a title before a name", "because it is the name of a language",
                "because it is the name of a day", "when it is part of a place name", "when it is part of a street name", "only at the end of a sentence"]
        if w in ("Doctor", "President"):
            opts = [o for o in opts if o != "when it comes before a name"]
        if w == "Aunt":
            opts = [o for o in opts if o != "when it is a title before a name"]
        return item("When should <b>%s</b> begin with a capital letter?" % w, r, R.sample([o for o in opts if o != r], 3),
                    "<b>%s</b> is capitalized %s%s." % (w, r, (" (" + ex + ")") if ex else ""))

    sets = U.sets([
        ("Find the missing capital", [(m_needs, 20)]),
        ("Which sentence is correct?", [(m_correct, 20)]),
        ("Names, titles and places", [(m_rule, 8), (m_correct, 6), (m_needs, 6)]),
        ("More proper nouns", [(m_needs, 10), (m_correct, 10)]),
        ("Mixed practice", [(m_correct, 10), (m_needs, 10)]),
    ])
    body = lesson(
        "<p><b>Proper nouns</b> name a specific person, place, thing or event and begin with a capital letter: <i>Grand Canyon, Red Cross, Spanish, the Civil War, Thanksgiving</i>.</p>"
        "<p><b>Common nouns</b> are general and stay lowercase: <i>canyon, doctor, language, summer</i>.</p>"
        "<ul><li>Titles before names: <i>Dr. Patel, President Lincoln, Aunt Rosa</i> (but <i>our doctor, the president, my aunt</i>).</li>"
        "<li>Family words used as names: <i>Mom said…</i> (but <i>my mom said…</i>).</li>"
        "<li>Seasons are not capitalized: <i>summer, winter</i>.</li></ul>",
        [("<i>we drove to lake tahoe with aunt kim.</i>", ["We starts the sentence.", "Lake Tahoe is a place name; Aunt Kim is a name with a title."], "We drove to Lake Tahoe with Aunt Kim."),
         ("<i>my mom</i> or <i>my Mom</i>?", ["After my, mom is a common noun."], "my mom")],
        ["Capitalizing seasons: <i>Summer</i> in the middle of a sentence.", "Capitalizing a title that is not before a name: <i>the President of our club</i>.",
         "Forgetting the second word of a place name: <i>Grand canyon</i>."])
    faq = [("Is 'mom' capitalized?", "Capitalize Mom when it is used as a name (Thanks, Mom!). Do not capitalize it after my, your or our (my mom)."),
           ("Are seasons capitalized?", "No: spring, summer, fall and winter are common nouns."),
           ("Are languages capitalized?", "Yes. English, Spanish and Chinese are proper nouns.")]
    return dict(code="L.4.2a", std="Use correct capitalization.", title="Capitalization Rules", short="Capitalization",
                meta="Free Grade 4 capitalization worksheets: proper nouns, titles, places, languages, holidays and family names. 100 questions with answers (Common Core L.4.2a).",
                kb="Proper nouns get capital letters", ks="Grand Canyon, Dr. Patel, Spanish, Thanksgiving. Common nouns and seasons stay lowercase.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ commas and quotation marks (grade 4)
def u_commas4(U, P):
    R = U.R
    from ela_g3a import CONJ
    from ela_g3b import SAYS, VERBS

    def m_compound():
        c = R.choice(["so", "but", "or", "and"])
        a, b = R.choice(CONJ[c])
        good = "%s, %s %s." % (a, c, b)
        return item("Where does the comma go in this compound sentence?", good, ["%s %s, %s." % (a, c, b), "%s %s %s." % (a, c, b), "%s, %s, %s." % (a, c, b)],
                    "Put a comma <b>before</b> the conjunction that joins two sentences.")

    def m_need():
        if R.random() < 0.5:
            c = R.choice(["so", "but", "and"])
            a, b = R.choice(CONJ[c])
            s_ = "%s %s %s." % (a, c, b)
            ans = "Yes, before “%s”" % c
            e = "It joins two complete sentences, so a comma goes before <b>%s</b>." % c
        else:
            rows = ["Maya and Leo walked to school.", "We ate popcorn and watched a movie.", "The dog barked and ran to the door.", "I like apples but not pears.",
                    "Grandma knitted a scarf and a hat.", "The kids laughed and played all day.", "Sam swept the floor and washed the dishes.", "You can have juice or milk."]
            s_ = R.choice(rows)
            c = [w for w in ("and", "but", "or") if " %s " % w in s_][0]
            ans = "No comma is needed"
            e = "The words after <b>%s</b> are not a complete sentence, so no comma is needed." % c
        return item("Does this sentence need a comma?<br>%s" % q(s_), ans, [x for x in ["Yes, before “and”", "Yes, before “but”", "Yes, before “so”", "No comma is needed", "Yes, after the first word"] if x != ans][:3],
                    e)

    def m_split():
        s_, p = R.choice(SAYS)
        n = P.next()[0]
        ws = s_.split()
        if len(ws) < 5 or p != ".":
            return None
        k = R.randint(2, len(ws) - 2)
        a, b = " ".join(ws[:k]), " ".join(ws[k:])
        good = "“%s,” said %s, “%s.”" % (a, n, b)
        bad = ["“%s” said %s, “%s.”" % (a, n, b), "“%s,” said %s “%s.”" % (a, n, b), "“%s,” said %s, “%s”." % (a, n, b)]
        return item("Which split quotation is punctuated correctly?", good, bad, "Use a comma inside the first part, a comma after the speaker, and the period inside the last quotation mark.")

    def m_dialogue():
        s_, p = R.choice(SAYS)
        n = P.next()[0]
        v = R.choice(VERBS[p])
        inner = "," if p == "." else p
        good = "“%s%s” %s %s." % (s_, inner, v, n)
        bad = ["“%s”%s %s %s." % (s_, inner, v, n), "“%s.” %s %s." % (s_, v, n) if p == "." else "“%s.” %s %s." % (s_, v, n), "%s%s “%s %s.”" % (s_, inner, v, n)]
        return item("Which sentence is punctuated correctly?", good, bad, "The comma, question mark or exclamation point goes inside the closing quotation mark.")

    def m_quote_text():
        rows = [("The sign said, “Keep off the grass.”", "The sign said, Keep off the grass."), ("The article says that “bees visit up to 5,000 flowers a day.”", "The article says that bees visit up to 5,000 flowers a day, quoted."),
                ("My teacher always says, “Practice makes progress.”", "My teacher always says, Practice makes progress."), ("The poster read, “Recycle today for a better tomorrow.”", "The poster read, Recycle today for a better tomorrow.")]
        g, b = R.choice(rows)
        return None

    sets = U.sets([
        ("Commas in compound sentences", [(m_compound, 20)]),
        ("Comma or no comma?", [(m_need, 20)]),
        ("Quotation marks in dialogue", [(m_dialogue, 20)]),
        ("Split quotations", [(m_split, 14), (m_dialogue, 6)]),
        ("Mixed practice", [(m_compound, 6), (m_need, 6), (m_dialogue, 4), (m_split, 4)]),
    ])
    body = lesson(
        "<p><b>Compound sentences</b>: use a comma before <i>and, but, or, so</i> when they join two complete sentences: <i>It rained, so we stayed in.</i> No comma when the second part is not a sentence: <i>We ate and played.</i></p>"
        "<p><b>Dialogue</b>: put the speaker's exact words in quotation marks. The comma, question mark or exclamation point goes <b>inside</b>:</p>"
        "<ul><li><i>“The bus is here!” shouted Leo.</i></li><li><i>Maya said, “Let's go.”</i></li><li>Split quotation: <i>“If we hurry,” said Ava, “we can catch it.”</i></li></ul>",
        [("<i>The movie was long but it was exciting.</i>", ["Both parts are sentences.", "Comma before but."], "The movie was long, but it was exciting."),
         ("<i>Grandma baked bread and muffins.</i>", ["‘muffins’ alone is not a sentence."], "No comma needed")],
        ["Adding a comma before every <i>and</i>, even between two words.", "Putting the comma after the closing quotation mark.",
         "Capitalizing the second half of a split quotation that continues the same sentence."])
    faq = [("When do you use a comma before and?", "When and joins two complete sentences: I finished my homework, and then I played outside."),
           ("How do you punctuate a split quotation?", "“When the bell rings,” said Ms. Lee, “line up by the door.” The second part starts with a lowercase letter because it continues the sentence."),
           ("Where do question marks go in quotations?", "Inside the quotation marks when the speaker asks the question: “Can I come?” asked Ella.")]
    return dict(code="L.4.2b, L.4.2c", std="Use commas and quotation marks to mark direct speech and quotations from a text. Use a comma before a coordinating conjunction in a compound sentence.",
                title="Commas and Quotation Marks", short="Commas and quotation marks",
                meta="Free Grade 4 punctuation worksheets: commas in compound sentences and quotation marks in dialogue and split quotations. 100 questions with answers (Common Core L.4.2b, L.4.2c).",
                kb="Commas join sentences; quotation marks hold speech", ks="It rained, so we stayed in. “If we hurry,” said Ava, “we can catch it.”",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ Greek and Latin roots
ROOTS = [("tele", "far", ["telephone", "telescope", "television", "telegraph"]), ("graph", "write", ["autograph", "paragraph", "photograph", "biography"]),
         ("photo", "light", ["photograph", "photosynthesis", "photocopy"]), ("auto", "self", ["autograph", "automatic", "autobiography"]),
         ("bio", "life", ["biology", "biography", "biome"]), ("geo", "earth", ["geography", "geology", "geode"]), ("micro", "small", ["microscope", "microphone", "microwave"]),
         ("scope", "see or look at", ["telescope", "microscope", "periscope"]), ("phon", "sound", ["telephone", "microphone", "symphony", "headphones"]),
         ("port", "carry", ["transport", "portable", "export", "import"]), ("spect", "look", ["inspect", "spectator", "spectacles"]),
         ("struct", "build", ["construct", "structure", "instruct"]), ("rupt", "break", ["erupt", "interrupt", "rupture"]),
         ("dict", "say", ["predict", "dictionary", "contradict"]), ("aqua", "water", ["aquarium", "aquatic", "aquamarine"]),
         ("terr", "land or earth", ["territory", "terrain", "terrarium"]), ("therm", "heat", ["thermometer", "thermos", "thermal"]),
         ("meter", "measure", ["thermometer", "speedometer", "kilometer"]), ("cycl", "circle or wheel", ["bicycle", "recycle", "cyclone", "tricycle"]),
         ("aud", "hear", ["audience", "audio", "auditorium", "audible"]), ("vis", "see", ["vision", "visible", "invisible", "visit"]),
         ("tract", "pull", ["tractor", "subtract", "attract"]), ("ject", "throw", ["eject", "project", "reject"]),
         ("bi", "two", ["bicycle", "biweekly", "binoculars"]), ("tri", "three", ["triangle", "tricycle", "tripod"]), ("ped", "foot", ["pedal", "pedestrian", "centipede"]),
         ("mot", "move", ["motor", "motion", "remote"]), ("script", "write", ["script", "manuscript", "describe"])]
WORDS = [("telescope", "an instrument for seeing far-away things", ["tele", "scope"]), ("microscope", "an instrument for seeing very small things", ["micro", "scope"]),
         ("autograph", "a person's name written by that person", ["auto", "graph"]), ("biography", "a written story of someone's life", ["bio", "graph"]),
         ("geography", "the study of the earth and its places", ["geo", "graph"]), ("telephone", "a device for hearing sound from far away", ["tele", "phon"]),
         ("microphone", "a device that makes small sounds louder", ["micro", "phon"]), ("thermometer", "a tool that measures heat", ["therm", "meter"]),
         ("portable", "able to be carried", ["port"]), ("transport", "to carry from one place to another", ["port"]), ("spectator", "a person who watches an event", ["spect"]),
         ("construct", "to build", ["struct"]), ("erupt", "to break out suddenly", ["rupt"]), ("predict", "to say what will happen before it happens", ["dict"]),
         ("aquarium", "a tank of water for fish", ["aqua"]), ("bicycle", "a vehicle with two wheels", ["bi", "cycl"]), ("tricycle", "a vehicle with three wheels", ["tri", "cycl"]),
         ("audience", "the people who listen to or watch a show", ["aud"]), ("invisible", "not able to be seen", ["vis"]), ("tractor", "a machine that pulls heavy loads", ["tract"]),
         ("pedestrian", "a person traveling on foot", ["ped"]), ("biology", "the study of living things", ["bio"]), ("geology", "the study of rocks and the earth", ["geo"]),
         ("television", "a device for seeing pictures sent from far away", ["tele", "vis"]), ("interrupt", "to break into a conversation", ["rupt"]),
         ("dictionary", "a book that tells what words mean and how to say them", ["dict"]), ("triangle", "a shape with three angles", ["tri"]),
         ("motor", "a machine that makes something move", ["mot"]), ("recycle", "to use again by putting back through a cycle", ["cycl"]),
         ("terrarium", "a glass container with soil for small plants or animals", ["terr"]), ("audible", "loud enough to be heard", ["aud"]),
         ("eject", "to throw or push out", ["ject"]), ("subtract", "to take away (pull from)", ["tract"])]


def u_roots(U, P):
    R = U.R
    RM = {r: m for r, m, ws in ROOTS}

    def m_root_mean():
        r, m, ws = R.choice(ROOTS)
        w = R.choice(ws)
        others = list(dict.fromkeys(x for x in RM.values() if x != m))
        return item("The words <i>%s</i> share the root <b>%s</b>. What does <b>%s</b> mean?" % (", ".join(ws), r, r), m, R.sample(others, 3),
                    "<b>%s</b> means “%s.”" % (r, m))

    def m_word_mean():
        w, m, rs = R.choice(WORDS)
        others = [x[1] for x in WORDS if x[0] != w]
        return item("Use the root%s %s to figure out the meaning. What does <b>%s</b> mean?" % ("s" if len(rs) > 1 else "", " and ".join("<b>%s</b> (%s)" % (r, RM[r]) for r in rs), w),
                    m, R.sample(others, 3), "%s → <b>%s</b>: %s." % (" + ".join(rs), w, m))

    def m_which_word():
        r, m, ws = R.choice(ROOTS)
        w = R.choice(ws)
        others = sorted(set(x for rr, mm, xs in ROOTS if mm != m and rr not in ("graph", "script") for x in xs if r not in x and x not in ws))
        return item("Which word has a root that means “%s”?" % m, w, R.sample(others, 3), "<b>%s</b> has the root <b>%s</b> (%s)." % (w, r, m))

    def m_find_root():
        r, m, ws = R.choice(ROOTS)
        w = R.choice(ws)
        others = [x for x in RM if x not in w and x != r]
        return item("Which root is in the word <b>%s</b>?" % w, r, R.sample(others, 3), "<b>%s</b> contains <b>%s</b>, which means “%s.”" % (w, r, m))

    sets = U.sets([
        ("What does the root mean?", [(m_root_mean, 20)]),
        ("Find the root", [(m_find_root, 20)]),
        ("Use roots to find meaning", [(m_word_mean, 20)]),
        ("Which word fits?", [(m_which_word, 20)]),
        ("Mixed practice", [(m_word_mean, 7), (m_root_mean, 7), (m_which_word, 6)]),
    ])
    body = lesson(
        "<p>Many English words are built from <b>Greek</b> and <b>Latin roots</b>. If you know the root, you can often figure out a new word.</p>"
        "<ul><li><b>tele</b> = far · <b>scope</b> = see · <b>graph</b> = write · <b>photo</b> = light · <b>auto</b> = self</li>"
        "<li><b>bio</b> = life · <b>geo</b> = earth · <b>micro</b> = small · <b>phon</b> = sound · <b>therm</b> = heat · <b>meter</b> = measure</li>"
        "<li><b>port</b> = carry · <b>spect</b> = look · <b>struct</b> = build · <b>rupt</b> = break · <b>dict</b> = say · <b>aud</b> = hear · <b>vis</b> = see</li></ul>",
        [("<b>telescope</b>", ["tele = far", "scope = see"], "a tool for seeing things far away"), ("<b>portable</b>", ["port = carry", "-able = can be"], "able to be carried")],
        ["Thinking every word with the same letters has the root: <i>support</i> has port, but <i>portrait</i> is not about carrying.",
         "Mixing up roots with similar meanings, like <i>vis</i> (see) and <i>spect</i> (look).", "Forgetting to check the meaning in the sentence."])
    faq = [("What is a Greek or Latin root?", "A word part that came from Greek or Latin. Roots like tele (far) and port (carry) appear in many English words."),
           ("Why learn roots in Grade 4?", "One root unlocks many words. If you know graph means write, you can figure out autograph, paragraph and biography."),
           ("What is the difference between a root and a base word?", "A base word can stand alone (play). Many Greek and Latin roots cannot stand alone (struct, spect).")]
    return dict(code="L.4.4b", std="Use common, grade-appropriate Greek and Latin affixes and roots as clues to the meaning of a word (e.g., telegraph, photograph, autograph).",
                title="Greek and Latin Roots", short="Greek and Latin roots",
                meta="Free Grade 4 Greek and Latin roots worksheets: tele, graph, photo, auto, bio, geo, port, spect, struct and more. 100 questions with answers (Common Core L.4.4b).",
                kb="Roots unlock the meaning of new words", ks="tele = far, scope = see, so a telescope helps you see far away.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ similes and metaphors
FIG = [("The baby's skin was as soft as silk.", "simile", "the baby's skin and silk", "The baby's skin was very soft."),
       ("Leo ran like a cheetah.", "simile", "Leo and a cheetah", "Leo ran very fast."),
       ("The snow was a white blanket over the town.", "metaphor", "the snow and a blanket", "The snow covered the whole town."),
       ("My brother is a couch potato.", "metaphor", "my brother and a couch potato", "My brother sits around a lot and does not move much."),
       ("The classroom was as quiet as a library.", "simile", "the classroom and a library", "The classroom was very quiet."),
       ("Her eyes sparkled like diamonds.", "simile", "her eyes and diamonds", "Her eyes were bright and shiny."),
       ("The stars were diamonds in the night sky.", "metaphor", "the stars and diamonds", "The stars were bright and sparkly."),
       ("Time is a thief.", "metaphor", "time and a thief", "Time passes and takes things away before we notice."),
       ("The water was as cold as ice.", "simile", "the water and ice", "The water was very cold."),
       ("Grandpa is as wise as an owl.", "simile", "Grandpa and an owl", "Grandpa knows a lot."),
       ("The thunder was a lion's roar.", "metaphor", "the thunder and a lion's roar", "The thunder was very loud."),
       ("Maya's voice was music to my ears.", "metaphor", "Maya's voice and music", "Maya's words made me happy to hear them."),
       ("The runners raced like the wind.", "simile", "the runners and the wind", "The runners were very fast."),
       ("Our team was a well-oiled machine.", "metaphor", "our team and a machine", "Our team worked together smoothly."),
       ("The pillow was as light as a feather.", "simile", "the pillow and a feather", "The pillow did not weigh much."),
       ("The sun was a golden coin in the sky.", "metaphor", "the sun and a coin", "The sun was round and golden."),
       ("The kitten was as playful as a puppy.", "simile", "the kitten and a puppy", "The kitten liked to play a lot."),
       ("Life is a roller coaster.", "metaphor", "life and a roller coaster", "Life has good times and hard times."),
       ("He was as hungry as a bear.", "simile", "him and a bear", "He was very hungry."),
       ("The road was a ribbon winding through the hills.", "metaphor", "the road and a ribbon", "The road was long, thin and curvy."),
       ("Her smile was as bright as the sun.", "simile", "her smile and the sun", "Her smile was big and happy."),
       ("The classroom was a zoo after the party.", "metaphor", "the classroom and a zoo", "The classroom was wild and noisy."),
       ("The tired dog slept like a log.", "simile", "the dog and a log", "The dog slept deeply without moving."),
       ("My mind is a sponge in science class.", "metaphor", "my mind and a sponge", "I learn and remember a lot in science class."),
       ("The lake was a mirror reflecting the mountains.", "metaphor", "the lake and a mirror", "The lake was calm and smooth."),
       ("The old car was as slow as a snail.", "simile", "the old car and a snail", "The old car was very slow."),
       ("The baby's cheeks were roses.", "metaphor", "the baby's cheeks and roses", "The baby's cheeks were pink."),
       ("The ballerina moved like a swan.", "simile", "the ballerina and a swan", "The ballerina moved gracefully."),
       ("The fog was a gray curtain.", "metaphor", "the fog and a curtain", "The fog was thick and hid things from view."),
       ("The new student was as shy as a mouse.", "simile", "the new student and a mouse", "The new student was very shy."),
       ("His words were a warm hug.", "metaphor", "his words and a hug", "His words made me feel comforted."),
       ("The field was as flat as a pancake.", "simile", "the field and a pancake", "The field was very flat."),
       ("The moon was a lantern in the sky.", "metaphor", "the moon and a lantern", "The moon gave off light."),
       ("Ella's backpack was as heavy as a rock.", "simile", "Ella's backpack and a rock", "Ella's backpack was very heavy.")]
PLAIN = ["The baby slept for two hours.", "Leo ran around the track.", "Snow covered the town overnight.", "My brother watched TV after school.",
         "The water in the lake was cold.", "The stars came out after sunset.", "Our team practiced on Monday.", "The road went through the hills.",
         "Ella carried a heavy backpack.", "The moon rose over the trees."]


def u_figurative4(U, P):
    R = U.R

    def m_kind():
        s_, k, comp, m = R.choice(FIG)
        return item("Is this sentence a simile or a metaphor?<br>%s" % q(s_), k, [x for x in ["simile", "metaphor", "literal sentence", "question"] if x != k],
                    "%s" % ("It compares using <b>like</b> or <b>as</b>, so it is a simile." if k == "simile" else "It says one thing <b>is</b> another, without like or as, so it is a metaphor."))

    def m_mean():
        s_, k, comp, m = R.choice(FIG)
        others = [x[3] for x in FIG if x[3] != m]
        return item("What does this %s mean?<br>%s" % (k, q(s_)), m, R.sample(others, 3), "It means: %s" % m)

    def m_compare():
        s_, k, comp, m = R.choice(FIG)
        others = [x[2] for x in FIG if x[2] != comp]
        return item("What two things are being compared?<br>%s" % q(s_), comp, R.sample(others, 3), "The %s compares %s." % (k, comp))

    def m_find(kind):
        def f():
            a = R.choice([x for x in FIG if x[1] == kind])
            other = R.choice([x for x in FIG if x[1] != kind])
            wr = [other[0]] + R.sample(PLAIN, 2)
            return item("Which sentence contains a <b>%s</b>?" % kind, a[0], wr, "<i>%s</i> is a %s." % (a[0], kind))
        return f

    sets = U.sets([
        ("Simile or metaphor?", [(m_kind, 20)]),
        ("Find the simile", [(m_find("simile"), 12), (m_find("metaphor"), 8)]),
        ("What is being compared?", [(m_compare, 20)]),
        ("What does it mean?", [(m_mean, 20)]),
        ("Mixed practice", [(m_kind, 6), (m_mean, 7), (m_compare, 7)]),
    ])
    body = lesson(
        "<p>Similes and metaphors <b>compare</b> two different things to help the reader picture something.</p>"
        "<ul><li>A <b>simile</b> uses <b>like</b> or <b>as</b>: <i>Leo ran like a cheetah. The water was as cold as ice.</i></li>"
        "<li>A <b>metaphor</b> says one thing <b>is</b> another: <i>The snow was a white blanket.</i></li></ul>"
        "<p>To find the meaning, ask: <i>What do the two things have in common?</i> A cheetah is fast, so Leo ran fast.</p>",
        [("<i>The lake was a mirror.</i>", ["No like or as → metaphor.", "A mirror is smooth and reflects things."], "The lake was calm and smooth."),
         ("<i>Grandpa is as wise as an owl.</i>", ["as … as → simile.", "Owls are thought of as wise."], "Grandpa knows a lot.")],
        ["Calling every sentence with <i>like</i> a simile: <i>I like pizza</i> is not a comparison.", "Taking a metaphor literally: the snow is not really a blanket.",
         "Forgetting that a metaphor can use <i>was</i> or <i>are</i>, not only <i>is</i>."])
    faq = [("What is the difference between a simile and a metaphor?", "A simile compares with like or as (as busy as a bee). A metaphor says one thing is another (my room is a pigsty)."),
           ("Why do writers use similes and metaphors?", "They make writing more vivid and help the reader see, hear or feel what is described."),
           ("Is 'I like dogs' a simile?", "No. Like means enjoy here, and nothing is being compared.")]
    return dict(code="L.4.5a", std="Explain the meaning of simple similes and metaphors (e.g., as pretty as a picture) in context.",
                title="Similes and Metaphors", short="Similes and metaphors",
                meta="Free Grade 4 similes and metaphors worksheets: tell them apart, find what is compared and explain the meaning. 100 questions with answers (Common Core L.4.5a).",
                kb="Similes and metaphors compare two things", ks="Simile: like or as (as cold as ice). Metaphor: one thing is another (the snow was a blanket).",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ idioms, adages and proverbs
ADAGES = [("The early bird catches the worm.", "People who start early have the best chance to succeed.", "Ava got to the book sale when it opened and found the best books."),
          ("Don't count your chickens before they hatch.", "Don't plan on something good until it really happens.", "Leo spent his prize money in his head before the contest was even over."),
          ("Actions speak louder than words.", "What you do shows more than what you say.", "Sam kept saying he would help, but his sister was the one who actually cleaned up."),
          ("Look before you leap.", "Think carefully before you act.", "Nora checked how deep the water was before she dove in."),
          ("Practice makes perfect.", "The more you practice, the better you get.", "Kai played the same piano song every day until he could play it without mistakes."),
          ("Two heads are better than one.", "Working together helps solve problems.", "Maya and Owen solved the hard puzzle together after neither could do it alone."),
          ("Don't judge a book by its cover.", "Don't decide about something just from how it looks.", "The old, plain restaurant served the best food in town."),
          ("Where there's a will, there's a way.", "If you want something enough, you will find a way to do it.", "Ella had no money for a bike, so she did chores all summer to earn one."),
          ("Better safe than sorry.", "It is wiser to be careful than to take a risk and regret it.", "Grandpa brought an umbrella even though the sky looked clear."),
          ("A penny saved is a penny earned.", "Saving money is as good as earning it.", "Luis put his allowance in a jar instead of spending it on candy."),
          ("Many hands make light work.", "A job is easier when many people help.", "The whole class helped, and the garden was planted in ten minutes."),
          ("Slow and steady wins the race.", "Working carefully and steadily is better than rushing.", "Ruby read a little every night and finished the long book before her friends."),
          ("The grass is always greener on the other side.", "Other people's situations often seem better than our own.", "Ben wished he had his cousin's room, and his cousin wished he had Ben's."),
          ("Honesty is the best policy.", "Telling the truth is always the best choice.", "Chloe told her mom she broke the vase, and her mom thanked her for being truthful."),
          ("Birds of a feather flock together.", "People who are alike often spend time together.", "All the kids who loved drawing sat together at lunch."),
          ("Every cloud has a silver lining.", "Something good can come from something bad.", "The game was rained out, but Ravi finally finished his model ship."),
          ("Don't put all your eggs in one basket.", "Don't depend on just one plan.", "Zoe applied to three summer camps instead of just one."),
          ("You can't have your cake and eat it too.", "You can't have both choices at the same time.", "Omar wanted to save his money and also buy the expensive game."),
          ("When in Rome, do as the Romans do.", "Follow the customs of the place you are visiting.", "At her friend's house, Mia took off her shoes like everyone else."),
          ("Curiosity killed the cat.", "Being too nosy can get you into trouble.", "Jack peeked into his sister's diary and got in big trouble."),
          ("The pen is mightier than the sword.", "Words and ideas can be more powerful than force.", "A letter from students convinced the town to build a new park."),
          ("Rome wasn't built in a day.", "Big things take time.", "Grace's huge puzzle took her the whole winter to finish."),
          ("Don't cry over spilled milk.", "Don't get upset about something that already happened and can't be changed.", "Leo dropped his ice cream, shrugged and laughed it off.")]
IDIOMS4 = [("Ella was on the fence about joining the team.", "Ella could not decide."), ("The test was a breeze.", "The test was very easy."),
           ("Mom was over the moon about the news.", "Mom was extremely happy."), ("Don't beat around the bush.", "Say what you mean directly."),
           ("Kai is in hot water with his coach.", "Kai is in trouble with his coach."), ("Let's play it by ear.", "Let's decide what to do as things happen."),
           ("The movie was so funny I was in stitches.", "I was laughing very hard."), ("Ravi got the ball rolling on the project.", "Ravi started the project."),
           ("Nora bit off more than she could chew.", "Nora took on more than she could handle."), ("That ship has sailed.", "That chance is gone."),
           ("We are back to square one.", "We have to start over from the beginning."), ("Owen was out of the loop.", "Owen did not know what was going on."),
           ("Sam was feeling down in the dumps.", "Sam was feeling sad."), ("It's not rocket science.", "It is not very hard."),
           ("The new bike was a steal.", "The new bike was very cheap for how good it was."), ("Zoe went the extra mile for her friend.", "Zoe did more than she had to."),
           ("Hit the hay; it's late.", "Go to bed."), ("I'm all thumbs today.", "I'm clumsy today."), ("Leo had a frog in his throat.", "Leo's voice was hoarse."),
           ("Grandma is as fit as a fiddle.", "Grandma is very healthy."),
           ("Stop pulling my leg!", "Stop joking with me!"), ("Leo was a fish out of water at the fancy party.", "Leo felt out of place at the fancy party."),
           ("My dad hit the roof when he saw the mess.", "My dad got very angry when he saw the mess."), ("Maya has a sweet tooth.", "Maya loves sweet foods."),
           ("We missed the boat on those concert tickets.", "We were too late to get those concert tickets."), ("Break the ice with a funny game.", "Help people feel relaxed and start talking."),
           ("Owen is the apple of his grandma's eye.", "Owen is someone his grandma loves very much."), ("Keep your chin up.", "Stay cheerful when things are hard."),
           ("The answer is on the tip of my tongue.", "I almost remember the answer."), ("Zoe has her head in the clouds.", "Zoe is daydreaming."),
           ("Don't let the cat out of the bag about the gift.", "Don't tell anyone the secret about the gift."), ("Ben was in the doghouse after breaking the lamp.", "Ben was in trouble after breaking the lamp."),
           ("Learning to skate was an uphill battle.", "Learning to skate was very hard."), ("Grandpa was down to earth.", "Grandpa was practical and easy to talk to."),
           ("Hold your tongue.", "Don't say anything."), ("We got cold feet and didn't jump.", "We got scared and changed our minds."),
           ("Chloe was walking on air after she won.", "Chloe was very happy after she won."), ("That idea rings a bell.", "That idea sounds familiar."),
           ("Let's bury the hatchet.", "Let's stop arguing and be friends again."), ("Jack spilled the beans.", "Jack told a secret.")]


def u_idioms4(U, P):
    R = U.R

    def m_adage():
        a, m, sc = R.choice(ADAGES)
        return item("What does this saying mean?<br>%s" % q(a), m, [x[1] for x in R.sample([y for y in ADAGES if y[0] != a], 3)], "<i>%s</i> means: %s" % (a, m))

    def m_scene():
        a, m, sc = R.choice(ADAGES)
        return item("Which saying fits this situation?<br>%s" % q(sc), a, [x[0] for x in R.sample([y for y in ADAGES if y[0] != a], 3)], "The situation shows that %s" % (m[0].lower() + m[1:]))

    def m_idiom():
        s_, m = R.choice(IDIOMS4)
        return item("What does the idiom mean?<br>%s" % q(s_), m, [x[1] for x in R.sample([y for y in IDIOMS4 if y[0] != s_], 3)], "It means: %s" % m)

    def m_kind():
        if R.random() < 0.5:
            a = R.choice(ADAGES)[0]
            ans = "an adage or proverb (a wise saying)"
        else:
            a = R.choice(IDIOMS4)[0]
            ans = "an idiom (an expression in a sentence)"
        return item("What kind of expression is in this sentence?<br>%s" % q(a), ans, [x for x in ["an adage or proverb (a wise saying)", "an idiom (an expression in a sentence)",
                    "a simile (a comparison with like or as)", "a literal sentence (it means exactly what it says)"] if x != ans],
                    "An adage or proverb gives advice or a truth about life. An idiom is a phrase whose meaning is different from its words.")

    sets = U.sets([
        ("What does the saying mean?", [(m_adage, 20)]),
        ("Which saying fits?", [(m_scene, 20)]),
        ("Idioms", [(m_idiom, 20)]),
        ("Idiom or proverb?", [(m_kind, 10), (m_idiom, 10)]),
        ("Mixed practice", [(m_adage, 3), (m_scene, 3), (m_idiom, 7), (m_kind, 7)]),
    ])
    body = lesson(
        "<p><b>Idioms</b> are phrases whose meaning is different from the words: <i>The test was a breeze</i> means it was easy.</p>"
        "<p><b>Adages</b> and <b>proverbs</b> are old, well-known sayings that give advice or tell a truth about life: <i>Look before you leap</i> means think before you act.</p>"
        "<p>To understand one, think about what the words picture and then what lesson or meaning it could have in real life.</p>",
        [("<i>Many hands make light work.</i>", ["Many hands = many helpers.", "Light work = easy work."], "A job is easier when many people help."),
         ("<i>Ella was on the fence.</i>", ["Sitting on a fence, you are on neither side."], "Ella could not decide.")],
        ["Taking the saying literally: <i>the early bird</i> is not about birds.", "Mixing up idioms and proverbs: proverbs usually give advice or a life lesson.",
         "Choosing a meaning that matches one word but not the whole saying."])
    faq = [("What is the difference between an idiom and a proverb?", "An idiom is an expression used inside a sentence (it's a piece of cake). A proverb is a complete saying with a lesson (practice makes perfect)."),
           ("What is an adage?", "An adage is a short, old saying that many people believe is true, like 'better safe than sorry.'"),
           ("How can I learn idioms?", "Read them in context, picture the literal meaning, then think about what the speaker really means.")]
    return dict(code="L.4.5b", std="Recognize and explain the meaning of common idioms, adages, and proverbs.", title="Idioms, Adages and Proverbs", short="Idioms and proverbs",
                meta="Free Grade 4 idioms, adages and proverbs worksheets: explain sayings like look before you leap and match them to real situations. 100 questions with answers (Common Core L.4.5b).",
                kb="Sayings carry a meaning beyond the words", ks="Look before you leap = think before you act. The test was a breeze = it was easy.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ synonyms and antonyms
SA = [("happy", "glad", "sad"), ("big", "large", "small"), ("fast", "quick", "slow"), ("begin", "start", "finish"), ("brave", "bold", "afraid"),
      ("difficult", "hard", "easy"), ("ancient", "old", "modern"), ("noisy", "loud", "quiet"), ("generous", "giving", "selfish"), ("rough", "bumpy", "smooth"),
      ("victory", "win", "defeat"), ("enormous", "huge", "tiny"), ("hide", "conceal", "show"), ("shout", "yell", "whisper"), ("cautious", "careful", "careless"),
      ("include", "add", "leave out"), ("arrive", "come", "leave"), ("accept", "take", "refuse"), ("shiny", "bright", "dull"), ("wealthy", "rich", "poor"),
      ("damp", "moist", "dry"), ("polite", "courteous", "rude"), ("frigid", "freezing", "hot"), ("gather", "collect", "scatter"), ("brief", "short", "long"),
      ("repair", "fix", "break"), ("tidy", "neat", "messy"), ("fragile", "delicate", "sturdy"), ("ascend", "climb", "descend"), ("permit", "allow", "forbid"),
      ("expand", "grow", "shrink"), ("timid", "shy", "outgoing"), ("vacant", "empty", "full"), ("swift", "rapid", "sluggish"), ("cheerful", "jolly", "gloomy"),
      ("most", "majority", "least"), ("assist", "help", "hinder"), ("weary", "tired", "energetic"), ("simple", "plain", "complex"), ("seldom", "rarely", "often")]
SA = [r for r in SA if r[0] != "most"]


def u_syn_ant(U, P):
    R = U.R

    def m_syn():
        w, s_, a = R.choice(SA)
        others = R.sample([x for r in SA if r[0] != w for x in (r[1], r[2])], 2)
        return item("Which word is a <b>synonym</b> for <b>%s</b>?" % w, s_, [a] + others, "A synonym means the same or almost the same: %s and %s." % (w, s_))

    def m_ant():
        w, s_, a = R.choice(SA)
        others = R.sample([x for r in SA if r[0] != w for x in (r[1], r[2])], 2)
        return item("Which word is an <b>antonym</b> for <b>%s</b>?" % w, a, [s_] + others, "An antonym means the opposite: %s and %s." % (w, a))

    def m_pair():
        w, s_, a = R.choice(SA)
        k = R.choice(["synonyms", "antonyms"])
        good = "%s – %s" % (w, s_ if k == "synonyms" else a)
        bad = []
        for r in R.sample([x for x in SA if x[0] != w], 3):
            bad.append("%s – %s" % (r[0], r[2] if k == "synonyms" else r[1]))
        return item("Which pair of words are <b>%s</b>?" % k, good, bad, "<b>%s</b> are %s." % (good, k))

    def m_sentence():
        w, s_, a = R.choice(SA)
        rows = {"happy": "The ____ puppy wagged its tail.", "big": "A ____ truck blocked the road.", "fast": "The ____ runner won the race.", "brave": "The ____ firefighter ran into the building.",
                "difficult": "The math test was ____.", "noisy": "The ____ crowd cheered.", "rough": "The bark of the tree felt ____.", "enormous": "An ____ whale swam by the boat.",
                "polite": "The ____ boy said thank you.", "tidy": "Her room was very ____.", "fragile": "Be careful with the ____ glass.", "vacant": "The ____ lot was full of weeds.",
                "cheerful": "The ____ song made everyone smile.", "weary": "The ____ hikers sat down to rest.", "shiny": "She found a ____ penny.", "wealthy": "The ____ man gave money to the library."}
        if w not in rows:
            return None
        sent = rows[w].replace("____", u(w)).replace("An " + u(w), "An " + u(w)).replace("A " + u(w), "A " + u(w))
        k = R.choice(["synonym", "antonym"])
        ans = s_ if k == "synonym" else a
        wr = [a if k == "synonym" else s_] + R.sample([x for r in SA if r[0] != w for x in (r[1], r[2])], 2)
        return item("Which word is %s <b>%s</b> for the underlined word?<br>%s" % ("a" if k == "synonym" else "an", k, q(sent)), ans, wr,
                    "<b>%s</b> %s <b>%s</b>." % (ans, "means about the same as" if k == "synonym" else "means the opposite of", w))

    sets = U.sets([
        ("Synonyms", [(m_syn, 20)]),
        ("Antonyms", [(m_ant, 20)]),
        ("Synonym or antonym pairs", [(m_pair, 20)]),
        ("Words in sentences", [(m_sentence, 14), (m_syn, 3), (m_ant, 3)]),
        ("Mixed practice", [(m_syn, 7), (m_ant, 7), (m_pair, 6)]),
    ])
    body = lesson(
        "<p><b>Synonyms</b> are words with the same or almost the same meaning: <i>big – large, fast – quick</i>.</p>"
        "<p><b>Antonyms</b> are words with opposite meanings: <i>big – small, arrive – leave</i>.</p>"
        "<p>Knowing synonyms helps you choose the best word and understand new words. Knowing antonyms helps you use context clues: <i>Unlike her shy brother, Ava is outgoing.</i></p>",
        [("A synonym for <b>repair</b>", ["repair means to fix."], "fix"), ("An antonym for <b>ancient</b>", ["ancient means very old.", "The opposite is new."], "modern")],
        ["Choosing an antonym when the question asks for a synonym.", "Choosing a related word that is not the same meaning (<i>dog</i> is not a synonym for <i>cat</i>).",
         "Forgetting that a word can have more than one meaning."])
    faq = [("What is a synonym?", "A word that means the same or nearly the same as another word, like happy and glad."),
           ("What is an antonym?", "A word that means the opposite of another word, like happy and sad."),
           ("Where can I find synonyms?", "A thesaurus lists synonyms and often antonyms for a word.")]
    return dict(code="L.4.5c", std="Demonstrate understanding of words by relating them to their opposites (antonyms) and to words with similar but not identical meanings (synonyms).",
                title="Synonyms and Antonyms", short="Synonyms and antonyms",
                meta="Free Grade 4 synonyms and antonyms worksheets: find words with the same and opposite meanings in sentences. 100 questions with answers (Common Core L.4.5c).",
                kb="Synonyms are alike, antonyms are opposites", ks="big – large (synonyms). big – small (antonyms).",
                body=body, faq=faq, sets=sets)


UNITS = [("capitalization", 8, u_capitalization4), ("commas-and-quotation-marks", 9, u_commas4), ("greek-and-latin-roots", 10, u_roots),
         ("similes-and-metaphors", 11, u_figurative4), ("idioms-adages-and-proverbs", 12, u_idioms4), ("synonyms-and-antonyms", 13, u_syn_ant)]
