# -*- coding: utf-8 -*-
"""UK English Year 5 – grammar and punctuation (English Appendix 2, Year 5). All sentences written for this site."""
from uk_eng import item, lesson, q, cap

# ------------------------------------------------------------ verbs made with suffixes
# (root, verb, suffix, sentence with ___)
VSUF = [("pollen", "pollinate", "ate", "Bees help to ___ the flowers."), ("origin", "originate", "ate", "Many board games ___ in ancient Egypt."),
        ("hyphen", "hyphenate", "ate", "Remember to ___ words like well-known."), ("motive", "motivate", "ate", "A good coach knows how to ___ the team."),
        ("valid", "validate", "ate", "The scientist ran the test again to ___ her results."), ("regular", "regulate", "ate", "A thermostat helps to ___ the temperature."),
        ("vaccine", "vaccinate", "ate", "The nurse will ___ the children against flu."), ("active", "activate", "ate", "Press the red button to ___ the alarm."),
        ("orchestra", "orchestrate", "ate", "The teacher had to ___ the whole school play."), ("captive", "captivate", "ate", "The magician’s tricks will ___ the audience."),
        ("medicine", "medicate", "ate", "The vet had to ___ the sick horse."), ("alien", "alienate", "ate", "Rude comments can ___ your friends."),
        ("apology", "apologise", "ise", "I want to ___ for being late."), ("critic", "criticise", "ise", "It is easy to ___ other people’s work."),
        ("real", "realise", "ise", "Did you ___ how late it was?"), ("memory", "memorise", "ise", "Try to ___ your seven times table."),
        ("summary", "summarise", "ise", "Can you ___ the story in three sentences?"), ("symbol", "symbolise", "ise", "Doves often ___ peace."),
        ("colony", "colonise", "ise", "Plants quickly ___ bare ground."), ("standard", "standardise", "ise", "The factory will ___ the size of every box."),
        ("energy", "energise", "ise", "A good breakfast can ___ you for the day."), ("sympathy", "sympathise", "ise", "I ___ with anyone who has lost a pet."),
        ("final", "finalise", "ise", "We need to ___ the plans for the trip."), ("modern", "modernise", "ise", "The council plans to ___ the old library."),
        ("legal", "legalise", "ise", "Parliament may ___ the new kind of scooter."), ("organ", "organise", "ise", "Who will ___ the cake sale?"),
        ("class", "classify", "ify", "Scientists ___ animals into groups."), ("solid", "solidify", "ify", "Melted chocolate will ___ in the fridge."),
        ("pure", "purify", "ify", "A filter can ___ the water."), ("note", "notify", "ify", "Please ___ the office if you are ill."),
        ("just", "justify", "ify", "Can you ___ your answer with evidence?"), ("intense", "intensify", "ify", "The storm is expected to ___ tonight."),
        ("simple", "simplify", "ify", "Try to ___ the fraction."), ("glory", "glorify", "ify", "War films should not ___ violence."),
        ("beauty", "beautify", "ify", "Volunteers planted flowers to ___ the town."), ("terror", "terrify", "ify", "Loud thunder can ___ young puppies."),
        ("electric", "electrify", "ify", "The singer’s performance will ___ the crowd."), ("horror", "horrify", "ify", "The ending of the film will ___ you."),
        ("wide", "widen", "en", "The council will ___ the road."), ("short", "shorten", "en", "Please ___ your story to one page."),
        ("sharp", "sharpen", "en", "I need to ___ my pencil."), ("dark", "darken", "en", "The sky began to ___ before the storm."),
        ("length", "lengthen", "en", "The tailor will ___ the trousers."), ("threat", "threaten", "en", "Rising seas ___ many coastal towns."),
        ("deep", "deepen", "en", "The workers will ___ the pond."), ("bright", "brighten", "en", "Yellow paint will ___ the room."),
        ("soft", "soften", "en", "Leave the butter out to ___ it."), ("fright", "frighten", "en", "Don’t ___ the birds away!"),
        ("loose", "loosen", "en", "You may need to ___ your belt after dinner."), ("strength", "strengthen", "en", "Exercise will ___ your muscles."),
        ("flat", "flatten", "en", "Use a rolling pin to ___ the dough.")]
SUFS = ["ate", "ise", "ify", "en"]
SUF_E = {"ate": "-ate turns some nouns and adjectives into verbs: pollen → pollinate.", "ise": "-ise turns many nouns and adjectives into verbs: apology → apologise.",
         "ify": "-ify means ‘make’: pure → purify (make pure).", "en": "-en means ‘make’ or ‘become’: wide → widen (make wider)."}


def naive(root, suf):
    r = root
    if suf in ("ate", "ise", "ify") and r[-1] in "ey":
        r = r[:-1]
    return r + suf


def u_verb_suffixes(U):
    R = U.R
    ALLV = {x[1] for x in VSUF}

    def m_suf():
        r, v, s, t = R.choice(VSUF)
        return item("Which suffix turns <b>%s</b> into a verb?" % r, "-" + s, ["-" + x for x in SUFS if x != s], SUF_E[s] + " The verb is <i>%s</i>." % v)

    def m_spell():
        r, v, s, t = R.choice(VSUF)
        wr = [naive(r, x) for x in SUFS if x != s]
        wr = [w for w in wr if w not in ALLV and w != v]
        if len(wr) < 3:
            return None
        return item("Which verb is made correctly from <b>%s</b>?" % r, v, wr, SUF_E[s])

    def m_fill():
        r, v, s, t = R.choice(VSUF)
        o = R.sample([x[1] for x in VSUF if x[1] != v], 3)
        return item("Which verb completes the sentence?<br>%s" % q(t), v, o, "<i>%s</i> is made from <i>%s</i>." % (v, r))

    def m_root():
        r, v, s, t = R.choice(VSUF)
        o = R.sample([x[0] for x in VSUF if x[0] != r], 3)
        return item("Which word is the verb <b>%s</b> made from?" % v, r, o, "%s + -%s = %s." % (r, s, v))

    sets = U.sets([
        ("Which suffix makes the verb?", [(m_suf, 20)]),
        ("Make the verb", [(m_spell, 20)]),
        ("Complete the sentence", [(m_fill, 20)]),
        ("Find the root word", [(m_root, 20)]),
        ("Mixed practice", [(m_suf, 7), (m_fill, 7), (m_root, 6)]),
    ])
    body = lesson(
        "<p>Adding a suffix can turn a noun or an adjective into a <b>verb</b>.</p>"
        "<ul><li><b>-ate:</b> pollen → pollinate, active → activate</li><li><b>-ise:</b> apology → apologise, real → realise</li>"
        "<li><b>-ify:</b> pure → purify, class → classify</li><li><b>-en:</b> wide → widen, sharp → sharpen</li></ul>"
        "<p>Watch the spelling: a final <i>e</i> or <i>y</i> is often dropped or changed (apology → apologise, beauty → beautify).</p>",
        [("pure → ___ (make pure)", ["-ify means make.", "Drop the e: pur + ify."], "purify"),
         ("Please ___ your pencil. (sharp)", ["We need a verb meaning make sharp."], "sharpen")],
        ["Keeping the y: apologyise should be apologise.", "Adding the wrong suffix: shortify should be shorten.",
         "Using the American -ize; British spelling usually uses -ise."])
    faq = [("Is it -ise or -ize?", "Both are seen, but British English usually uses -ise: apologise, realise, organise."),
           ("What does -ify mean?", "It means make or become: simplify means make simple."),
           ("Why learn these suffixes?", "They help you spell new verbs and work out their meanings.")]
    return dict(area="V", std="Convert nouns or adjectives into verbs using suffixes: -ate, -ise, -ify (English Appendix 2, Year 5).",
                title="Making Verbs with -ate, -ise, -ify and -en", short="Verbs with suffixes",
                meta="Free Year 5 worksheets on making verbs with the suffixes -ate, -ise, -ify and -en: pollinate, apologise, purify, widen. 100 SPaG questions with answers.",
                kb="Add a suffix to make a verb", ks="Suffixes like -ate, -ise, -ify and -en turn nouns and adjectives into verbs: pure → purify, wide → widen.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ verb prefixes
# (prefix, base, word, meaning, sentence)
VPRE = [("dis", "appear", "disappear", "to vanish", "The rabbit seemed to ___ into the hat."), ("dis", "agree", "disagree", "to have a different opinion", "I ___ with you about the film."),
        ("dis", "obey", "disobey", "to refuse to follow rules", "Pupils who ___ the rules lose golden time."), ("dis", "like", "dislike", "to not like", "Many cats ___ water."),
        ("dis", "connect", "disconnect", "to unplug or break a link", "Please ___ the charger when the battery is full."), ("dis", "qualify", "disqualify", "to stop someone taking part because of a rule", "The judges may ___ any runner who cheats."),
        ("dis", "approve", "disapprove", "to think something is wrong", "My parents ___ of late nights."),
        ("de", "frost", "defrost", "to remove ice from", "We need to ___ the freezer."), ("de", "code", "decode", "to work out a coded message", "Can you ___ the secret message?"),
        ("de", "activate", "deactivate", "to switch off", "Type the password to ___ the alarm."), ("de", "hydrate", "dehydrate", "to lose water", "Runners can ___ quickly on hot days."),
        ("de", "compose", "decompose", "to rot", "Leaves ___ and make the soil rich."), ("de", "rail", "derail", "to make a train come off the track", "A fallen tree could ___ the train."),
        ("de", "value", "devalue", "to reduce the value of", "Damage to the box may ___ the toy."),
        ("mis", "behave", "misbehave", "to behave badly", "The puppy tends to ___ when it is bored."), ("mis", "lead", "mislead", "to give the wrong idea", "Adverts should not ___ customers."),
        ("mis", "place", "misplace", "to put something where you cannot find it", "Grandad often ___s his glasses."), ("mis", "spell", "misspell", "to spell wrongly", "It is easy to ___ necessary."),
        ("mis", "understand", "misunderstand", "to understand wrongly", "Read carefully so you don’t ___ the question."), ("mis", "hear", "mishear", "to hear wrongly", "On a crackly phone line, it is easy to ___ a name."),
        ("mis", "judge", "misjudge", "to judge wrongly", "The goalkeeper may ___ the bounce of the ball."),
        ("over", "flow", "overflow", "to spill over the top", "Turn off the tap before the bath begins to ___."), ("over", "sleep", "oversleep", "to sleep too long", "Set an alarm so you don’t ___."),
        ("over", "heat", "overheat", "to get too hot", "The engine might ___ on the steep hill."), ("over", "cook", "overcook", "to cook too long", "Don’t ___ the pasta."),
        ("over", "charge", "overcharge", "to ask for too much money", "Check the bill in case they ___ you."), ("over", "take", "overtake", "to pass a slower vehicle", "The car tried to ___ the tractor."),
        ("over", "load", "overload", "to put too much in or on", "Don’t ___ the washing machine."),
        ("re", "build", "rebuild", "to build again", "The village will ___ the bridge."), ("re", "appear", "reappear", "to appear again", "The sun will ___ after the rain."),
        ("re", "decorate", "redecorate", "to decorate again", "We plan to ___ the classroom."), ("re", "cycle", "recycle", "to use again in a new way", "We ___ paper and plastic."),
        ("re", "heat", "reheat", "to heat again", "You can ___ the soup in a pan."), ("re", "write", "rewrite", "to write again", "Please ___ your story neatly."),
        ("re", "consider", "reconsider", "to think about again", "Please ___ your decision.")]
PRE_E = {"dis": "dis- means not or the opposite of.", "de": "de- means remove or reverse.", "mis": "mis- means wrongly.",
         "over": "over- means too much.", "re": "re- means again."}


def u_verb_prefixes(U):
    R = U.R
    P5 = list(PRE_E)

    def m_pre():
        p, b, w, m, s = R.choice(VPRE)
        return item("Which prefix makes a verb meaning <b>%s</b>?<br>%s" % (m, q("___" + b)), p + "-", [x + "-" for x in R.sample([x for x in P5 if x != p], 3)],
                    PRE_E[p] + " The verb is <i>%s</i>." % w)

    def m_mean():
        p, b, w, m, s = R.choice(VPRE)
        o = R.sample([x[3] for x in VPRE if x[2] != w], 3)
        return item("What does <b>%s</b> mean?" % w, m, o, PRE_E[p])

    def m_fill():
        p, b, w, m, s = R.choice(VPRE)
        o = R.sample([x[2] for x in VPRE if x[0] != p], 3)
        return item("Which verb completes the sentence?<br>%s" % q(s), w, o, "<i>%s</i> means %s." % (w, m))

    def m_pmean():
        p, b, w, m, s = R.choice(VPRE)
        return item("What does the prefix <b>%s-</b> mean in <b>%s</b>?" % (p, w), PRE_E[p].split(" means ")[1].rstrip("."),
                    [PRE_E[x].split(" means ")[1].rstrip(".") for x in R.sample([x for x in P5 if x != p], 3)], PRE_E[p])

    sets = U.sets([
        ("Choose the prefix", [(m_pre, 20)]),
        ("What does the verb mean?", [(m_mean, 20)]),
        ("Complete the sentence", [(m_fill, 20)]),
        ("What does the prefix mean?", [(m_pmean, 20)]),
        ("Mixed practice", [(m_pre, 7), (m_mean, 7), (m_fill, 6)]),
    ])
    body = lesson(
        "<p>A <b>prefix</b> goes at the start of a verb and changes its meaning.</p>"
        "<ul><li><b>dis-</b> (not, opposite): disagree, disappear</li><li><b>de-</b> (remove, reverse): defrost, decode</li>"
        "<li><b>mis-</b> (wrongly): misspell, mislead</li><li><b>over-</b> (too much): oversleep, overflow</li><li><b>re-</b> (again): rebuild, rewrite</li></ul>"
        "<p>The spelling of the root word does not change: <i>mis + spell = misspell</i> (double s).</p>",
        [("to spell wrongly", ["wrongly → mis-.", "mis + spell keeps both s’s."], "misspell"),
         ("Remove the ice from the freezer.", ["remove → de-."], "defrost")],
        ["Dropping a letter: mispell should be misspell.", "Mixing up dis- (not) and mis- (wrongly).", "Using re- when the action is not done again."])
    faq = [("Do prefixes change the spelling of the root?", "No. Just add the prefix: dis + satisfied = dissatisfied, mis + spell = misspell."),
           ("Are all prefixes negative?", "No. re- means again and over- means too much."),
           ("How can prefixes help with new words?", "If you know the prefix and the root, you can often work out the meaning: reheat = heat again.")]
    return dict(area="V", std="Use verb prefixes: dis-, de-, mis-, over- and re- (English Appendix 2, Year 5).",
                title="Verb Prefixes: dis-, de-, mis-, over- and re-", short="Verb prefixes",
                meta="Free Year 5 worksheets on verb prefixes dis-, de-, mis-, over- and re-: meanings, spelling and use in sentences. 100 SPaG questions with answers.",
                kb="Prefixes change the meaning", ks="dis- means not, de- means remove, mis- means wrongly, over- means too much and re- means again.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ relative clauses (Year 5 data)
REL5 = [("The man [who sells ice cream] parks by the beach.", "who", "the man", ["which", "where", "whose"]),
        ("The book [which I borrowed] is about volcanoes.", "which", "the book", ["who", "where", "whose"]),
        ("This is the park [where we play football].", "where", "the park", ["who", "whose", "which"]),
        ("The girl [whose coat is red] is my cousin.", "whose", "the girl", ["who", "which", "where"]),
        ("I remember the summer [when it snowed in June].", "when", "the summer", ["who", "whose", "where"]),
        ("The phone [that rang in class] was the teacher’s.", "that", "the phone", ["who", "whose", "where"]),
        ("Our neighbour, [who keeps chickens], gave us eggs.", "who", "our neighbour", ["which", "where", "whose"]),
        ("The lake, [which freezes in winter], is popular with ducks.", "which", "the lake", ["who", "whose", "when"]),
        ("Cardiff, [where my uncle lives], has a big stadium.", "where", "Cardiff", ["who", "which", "whose"]),
        ("The farmer [whose sheep escaped] chased them up the hill.", "whose", "the farmer", ["who", "which", "where"]),
        ("Friday is the day [when we have swimming].", "when", "the day", ["who", "whose", "where"]),
        ("The bus [that goes to town] is always full.", "that", "the bus", ["who", "whose", "where"]),
        ("The nurse [who helped me] was very kind.", "who", "the nurse", ["which", "where", "whose"]),
        ("We climbed the tower [which overlooks the harbour].", "which", "the tower", ["who", "whose", "when"]),
        ("That is the shop [where I bought my trainers].", "where", "the shop", ["who", "whose", "which"]),
        ("The boy [whose kite got stuck] climbed the tree.", "whose", "the boy", ["who", "which", "where"]),
        ("Do you remember the time [when the fire alarm rang]?", "when", "the time", ["who", "whose", "where"]),
        ("The cake [that we baked] was lopsided.", "that", "the cake", ["who", "whose", "where"]),
        ("My grandma, [who is eighty], still swims every week.", "who", "my grandma", ["which", "where", "whose"]),
        ("The museum, [which has a dinosaur], is in London.", "which", "the museum", ["who", "whose", "when"]),
        ("The cave [where the bats sleep] is very dark.", "where", "the cave", ["who", "whose", "which"]),
        ("The singer [whose voice was hoarse] cancelled the show.", "whose", "the singer", ["who", "which", "where"]),
        ("Spring is the season [when lambs are born].", "when", "the season", ["who", "whose", "where"]),
        ("The bridge [that crosses the river] is very old.", "that", "the bridge", ["who", "whose", "where"]),
        ("The pupils [who won the quiz] got a trophy.", "who", "the pupils", ["which", "where", "whose"]),
        ("My bike, [which has a bell], is blue.", "which", "my bike", ["who", "whose", "when"]),
        ("The beach [where we had a picnic] was sandy.", "where", "the beach", ["who", "whose", "which"]),
        ("The author [whose books I love] is coming to our school.", "whose", "the author", ["who", "which", "where"]),
        ("Midnight is the moment [when the fireworks start].", "when", "the moment", ["who", "whose", "where"]),
        ("The puzzle [that Kai solved] had a thousand pieces.", "that", "the puzzle", ["who", "whose", "where"])]
OMIT = [("The cake Gran baked was delicious.", "The cake that Gran baked was delicious."), ("The film we watched was scary.", "The film that we watched was scary."),
        ("The book I borrowed is overdue.", "The book which I borrowed is overdue."), ("The coat she wore was too big.", "The coat that she wore was too big."),
        ("The song they sang was beautiful.", "The song that they sang was beautiful."), ("The puppy we chose is very playful.", "The puppy that we chose is very playful."),
        ("The picture Freya painted won a prize.", "The picture that Freya painted won a prize."), ("The game we played had no rules.", "The game that we played had no rules."),
        ("The letter you sent arrived today.", "The letter that you sent arrived today."), ("The castle we visited had a moat.", "The castle that we visited had a moat."),
        ("The shoes I bought are too tight.", "The shoes that I bought are too tight."), ("The poem Leo wrote made us laugh.", "The poem that Leo wrote made us laugh.")]
PLAIN = ["The dog chased the ball across the field.", "We went to the beach on Saturday.", "My brother plays the drums.", "The train arrived on time.",
         "Mia read three books last week.", "The wind blew the leaves away.", "Our class planted a tree.", "Dad cooked pasta for dinner.",
         "The baby slept all afternoon.", "The rain stopped at noon.", "Grandad fixed the broken gate.", "The swans swam across the lake."]


def u_relative5(U):
    R = U.R
    import re

    def parts(t):
        clause = re.search(r"\[(.+?)\]", t[0]).group(1)
        return t[0].replace("[", "").replace("]", ""), clause

    def m_find():
        t = R.choice(REL5)
        plain, clause = parts(t)
        main = re.sub(r"\s+", " ", plain.replace(clause, "")).replace(" ,", "").replace(",,", ",").strip().rstrip(".?").strip(" ,")
        main = main.replace(", ", " ") if main.count(",") == 1 else main
        return item("Which words are the <b>relative clause</b>?<br>%s" % q(plain), clause, [main, clause.split(" ", 1)[1], t[2]],
                    "A relative clause starts with a relative pronoun (%s) and tells us more about a noun." % t[1])

    def m_pron():
        t = R.choice(REL5)
        plain, clause = parts(t)
        return item("Which relative pronoun completes the sentence?<br>%s" % q(plain.replace(clause, "___ " + clause.split(" ", 1)[1], 1)), t[1], t[3],
                    "<i>who</i> for people, <i>which</i> for things, <i>whose</i> for belonging, <i>where</i> for places, <i>when</i> for times.")

    def m_noun():
        t = R.choice(REL5)
        plain, clause = parts(t)
        nouns = sorted({x[2] for x in REL5 if x[2] != t[2] and x[2].lower() not in plain.lower()})
        return item("Which noun does the relative clause tell us about?<br>%s" % q(plain.replace(clause, "<u>%s</u>" % clause)), t[2], R.sample(nouns, 3),
                    "The relative clause comes straight after the noun it describes.")

    def m_omit():
        a, full = R.choice(OMIT)
        o = R.sample(PLAIN, 2)
        return item("In which sentence has the relative pronoun been left out?", a, [full] + o,
                    "The relative pronoun can be left out when it is the object: <i>%s</i> = <i>%s</i>" % (a, full))

    def m_has():
        t = R.choice(REL5)
        plain, clause = parts(t)
        return item("Which sentence contains a <b>relative clause</b>?", plain, R.sample(PLAIN, 3), "The relative clause is <i>%s</i>." % clause)

    sets = U.sets([
        ("Which sentence has a relative clause?", [(m_has, 20)]),
        ("Choose the relative pronoun", [(m_pron, 20)]),
        ("Find the relative clause", [(m_find, 20)]),
        ("Which noun is described?", [(m_noun, 14), (m_omit, 6)]),
        ("Mixed practice", [(m_pron, 6), (m_find, 6), (m_noun, 5), (m_omit, 3)]),
    ])
    body = lesson(
        "<p>A <b>relative clause</b> tells us more about a noun. It starts with a <b>relative pronoun</b>: "
        "<i>who</i> (people), <i>which</i> (things), <i>that</i> (people or things), <i>whose</i> (belonging), <i>where</i> (places), <i>when</i> (times).</p>"
        "<p><i>The man <b>who sells ice cream</b> parks by the beach.</i></p>"
        "<p>Sometimes the relative pronoun is left out: <i>The cake (that) Gran baked was delicious.</i></p>",
        [("The girl ___ coat is red is my cousin.", ["The coat belongs to the girl.", "Belonging → whose."], "whose"),
         ("This is the park where we play football.", ["where begins the clause.", "It tells us about the park."], "where we play football")],
        ["Using which for people.", "Choosing the main clause instead of the relative clause.", "Forgetting that that can also be a relative pronoun."])
    faq = [("What is a relative pronoun?", "A word that begins a relative clause: who, which, that, whose, where, when."),
           ("Can I leave out the relative pronoun?", "Sometimes, when it is the object of the clause: The film (that) we watched was scary."),
           ("Where does a relative clause go?", "Straight after the noun it describes.")]
    return dict(area="G", std="Use relative clauses beginning with who, which, where, when, whose, that, or an omitted relative pronoun (English Appendix 2, Year 5).",
                title="Relative Clauses and Relative Pronouns", short="Relative clauses",
                meta="Free Year 5 relative clause worksheets: spot relative clauses, choose who, which, whose, where, when or that, and find omitted relative pronouns. 100 SPaG questions with answers.",
                kb="More about a noun", ks="A relative clause starts with who, which, that, whose, where or when and tells us more about a noun.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ modal verbs (Year 5 data)
M5_BASE = [("We", "go to the cinema tonight"), ("Our team", "win the cup"), ("I", "finish my model today"), ("They", "visit the zoo next week"),
           ("Grace", "join the swimming club"), ("We", "need our coats"), ("The class", "plant sunflowers"), ("You", "find your keys in the car"),
           ("Theo", "be the new captain"), ("Mum", "bake a cake for the fair"), ("I", "learn to play the guitar"), ("The shop", "close early"),
           ("We", "see the northern lights"), ("Freya", "come to the party"), ("The match", "be cancelled"), ("Dad", "buy a new car")]
WEATH5 = ["rain this afternoon", "be sunny tomorrow", "snow at the weekend", "be windy later"]
MOD5 = ["can", "could", "may", "might", "must", "shall", "should", "will", "would"]
CERT5 = {"will": 3, "must": 3, "should": 2, "may": 1, "might": 1, "could": 1}
ADV5 = [("perhaps", 1), ("maybe", 1), ("possibly", 1), ("probably", 2), ("surely", 3), ("certainly", 3), ("definitely", 3), ("clearly", 3)]


def u_modals5(U):
    R = U.R

    def base():
        if R.random() < 0.2:
            return "It", R.choice(WEATH5)
        return R.choice(M5_BASE)

    def m_find():
        sj, b = base()
        m = R.choice(MOD5)
        s = "%s %s %s." % (sj, m, b)
        words = sorted({w.strip(".").lower() for w in s.split() if w.strip(".").lower() not in (m, "the", "a")})
        return item("Which word is the <b>modal verb</b>?<br>%s" % q(s), m, R.sample(words, 3), "A modal verb goes before another verb to show how likely or necessary something is.")

    def m_most():
        sj, b = base()
        o = R.sample(["might", "could", "may"], 3)
        return item("Which sentence shows that something is <b>certain</b>?", "%s will %s." % (sj, b), ["%s %s %s." % (sj, x, b) for x in o],
                    "<i>will</i> shows certainty; might, could and may show possibility.")

    def m_poss():
        sj, b = base()
        low = R.choice(["might", "could", "may"])
        return item("Which sentence shows that something is only <b>possible</b>?", "%s %s %s." % (sj, low, b), ["%s %s %s." % (sj, x, b) for x in ("will", "must", "will definitely")],
                    "<i>%s</i> shows that something may or may not happen." % low)

    def m_adv():
        a, k = R.choice(ADV5)
        sj, b = base()
        s = "%s, %s will %s." % (cap(a), sj.lower() if sj not in ("I", "Grace", "Theo", "Mum", "Freya", "Dad") else sj, b)
        o = sorted({w.strip(".,").lower() for w in s.split() if w.strip(".,").lower() not in (a, "will", "the", "a")})
        return item("Which word is an <b>adverb of possibility</b>?<br>%s" % q(s), a, R.sample(o, 3), "Adverbs like perhaps, probably and definitely show how sure we are.")

    def m_rank():
        a, k = R.choice([x for x in ADV5 if x[1] == 3])
        o = [x[0] for x in R.sample([x for x in ADV5 if x[1] < 3], 3)]
        return item("Which adverb shows the <b>most certainty</b>?", a, o, "<i>%s</i> shows that we are sure." % a)

    sets = U.sets([
        ("Find the modal verb", [(m_find, 20)]),
        ("Certain or possible?", [(m_most, 10), (m_poss, 10)]),
        ("Adverbs of possibility", [(m_adv, 17), (m_rank, 3)]),
        ("How likely is it?", [(m_most, 8), (m_poss, 12)]),
        ("Mixed practice", [(m_find, 10), (m_adv, 10)]),
    ])
    body = lesson(
        "<p><b>Modal verbs</b> go before another verb: <i>can, could, may, might, must, shall, should, will, would</i>. They show how likely or necessary something is.</p>"
        "<ul><li>certain: <i>We <b>will</b> win.</i></li><li>likely: <i>We <b>should</b> win.</i></li><li>possible: <i>We <b>might</b> win.</i></li></ul>"
        "<p><b>Adverbs of possibility</b> do the same job: <i>perhaps, maybe, possibly, probably, surely, certainly, definitely</i>.</p>",
        [("Our team might win the cup.", ["might goes before the verb win.", "It shows possibility."], "might"),
         ("Perhaps it will rain this afternoon.", ["Perhaps shows we are not sure."], "perhaps")],
        ["Choosing the main verb instead of the modal verb.", "Adding -s to a modal verb (she cans).", "Thinking might shows certainty."])
    faq = [("Do modal verbs change with the subject?", "No: I can, she can, they can."),
           ("What is the difference between will and might?", "Will is certain; might is only possible."),
           ("Is probably more certain than perhaps?", "Yes. Probably means likely; perhaps means possibly.")]
    return dict(area="G", std="Indicate degrees of possibility using adverbs (perhaps, surely) or modal verbs (might, should, will, must) (English Appendix 2, Year 5).",
                title="Modal Verbs and Possibility", short="Modal verbs",
                meta="Free Year 5 modal verb worksheets: find modal verbs, compare will, should, might and could, and use adverbs of possibility. 100 SPaG questions with answers.",
                kb="How likely is it?", ks="Modal verbs like will, should and might, and adverbs like perhaps and definitely, show how likely something is.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ fronted adverbials
FA = [("Yesterday", "time", "we visited the castle"), ("Early in the morning", "time", "the birds began to sing"), ("After school", "time", "Leo went to football practice"),
      ("Last summer", "time", "we camped in Cornwall"), ("At midnight", "time", "the clock struck twelve"), ("Before breakfast", "time", "Mum goes for a run"),
      ("Soon", "time", "the guests will arrive"), ("During the storm", "time", "the lights flickered"), ("Later that day", "time", "we found the missing cat"),
      ("In the garden", "place", "a robin was singing"), ("Under the bridge", "place", "a troll was waiting"), ("Behind the door", "place", "the children were hiding"),
      ("Across the road", "place", "there is a bakery"), ("Deep in the forest", "place", "an owl hooted"), ("At the bottom of the sea", "place", "the wreck lay hidden"),
      ("Inside the box", "place", "there was a tiny key"), ("On top of the hill", "place", "we saw an old windmill"), ("Near the river", "place", "we spotted a kingfisher"),
      ("Slowly", "manner", "the tortoise crossed the path"), ("Without a sound", "manner", "the cat crept closer"), ("With great care", "manner", "Isla carried the eggs"),
      ("Carefully", "manner", "the vet bandaged the paw"), ("As fast as he could", "manner", "Jack ran to the gate"), ("Quietly", "manner", "we tiptoed past the baby"),
      ("Bravely", "manner", "the firefighter climbed the ladder"), ("In a loud voice", "manner", "the teacher called the register"), ("Nervously", "manner", "Amelia stepped onto the stage"),
      ("Every Friday", "frequency", "we have a spelling test"), ("Twice a week", "frequency", "Grandma visits us"), ("Sometimes", "frequency", "the bus is late"),
      ("Once a year", "frequency", "the fair comes to town"), ("Often", "frequency", "the cat sleeps on my bed"), ("Every morning", "frequency", "Dad makes porridge"),
      ("Now and then", "frequency", "we hear a train in the distance"), ("Every so often", "frequency", "a heron lands by the pond"), ("Each winter", "frequency", "the pond freezes over")]
FA_Q = {"time": "when", "place": "where", "manner": "how", "frequency": "how often"}
FA_E = "A fronted adverbial comes at the start of the sentence and tells when, where, how or how often. Put a comma after it."


def u_fronted(U):
    R = U.R

    def m_kind():
        a, k, m = R.choice(FA)
        return item("What does the fronted adverbial tell us?<br>%s" % q("<u>%s</u>, %s." % (a, m)), FA_Q[k], [FA_Q[x] for x in FA_Q if x != k], FA_E)

    def m_comma():
        a, k, m = R.choice(FA)
        good = "%s, %s." % (a, m)
        w = [("%s %s." % (a, m))]
        aw = a.split()
        mw = m.split()
        w.append("%s %s, %s." % (a, mw[0], " ".join(mw[1:])))
        w.append("%s, %s %s." % (aw[0], " ".join(aw[1:]), m) if len(aw) > 1 else "%s %s %s, %s." % (a, mw[0], mw[1], " ".join(mw[2:])))
        if len({x.lower() for x in [good] + w}) < 4:
            return None
        return item("Which sentence uses a comma correctly?", good, w, FA_E)

    def m_find():
        a, k, m = R.choice(FA)
        mw = m.split()
        o = [m, " ".join(mw[:2]), "%s %s" % (a, mw[0])]
        if len({x.lower() for x in [a] + o}) < 4:
            return None
        return item("Which words are the <b>fronted adverbial</b>?<br>%s" % q("%s, %s." % (a, m)), a, o, FA_E)

    def m_pick():
        k = R.choice(list(FA_Q))
        a, kk, m = R.choice([x for x in FA if x[1] == k])
        o = [R.choice([x for x in FA if x[1] == j])[0] for j in FA_Q if j != k]
        return item("Which fronted adverbial tells us <b>%s</b>?" % FA_Q[k], a, o, FA_E)

    sets = U.sets([
        ("When, where, how or how often?", [(m_kind, 20)]),
        ("Find the fronted adverbial", [(m_find, 20)]),
        ("Commas after fronted adverbials", [(m_comma, 20)]),
        ("Choose the adverbial", [(m_pick, 20)]),
        ("Mixed practice", [(m_kind, 8), (m_pick, 6), (m_find, 6)]),
    ])
    body = lesson(
        "<p>An <b>adverbial</b> tells us <b>when</b>, <b>where</b>, <b>how</b> or <b>how often</b> something happens. "
        "When it comes at the start of a sentence, it is a <b>fronted adverbial</b> and is followed by a comma.</p>"
        "<ul><li>Time: <i>Yesterday, we visited the castle.</i></li><li>Place: <i>Under the bridge, a troll was waiting.</i></li>"
        "<li>Manner: <i>Without a sound, the cat crept closer.</i></li><li>Frequency: <i>Every Friday, we have a spelling test.</i></li></ul>",
        [("Deep in the forest an owl hooted.", ["Deep in the forest tells where.", "Add a comma after it."], "Deep in the forest, an owl hooted."),
         ("Twice a week, Grandma visits us.", ["Twice a week tells how often."], "frequency (how often)")],
        ["Forgetting the comma after the fronted adverbial.", "Putting the comma in the middle of the adverbial.", "Thinking an adverbial must be one word."])
    faq = [("Can an adverbial be more than one word?", "Yes. It can be a word (Slowly), a phrase (Under the bridge) or a clause (When the bell rang)."),
           ("Why use fronted adverbials?", "They vary how sentences begin and link events in time and place."),
           ("Is the comma always needed?", "In the KS2 test, yes: put a comma after a fronted adverbial.")]
    return dict(area="G", std="Use adverbials of time, place, number and manner, including fronted adverbials followed by a comma (English Appendix 2, Years 4–5).",
                title="Fronted Adverbials", short="Fronted adverbials",
                meta="Free Year 5 fronted adverbial worksheets: when, where, how and how often, finding adverbials and using commas. 100 SPaG questions with answers.",
                kb="When, where, how, how often – then a comma", ks="A fronted adverbial starts the sentence and tells when, where, how or how often. Put a comma after it.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ brackets, dashes and commas (Year 5 data)
PAREN5 = [("Mrs Ali", "our music teacher", "plays the violin"), ("The Shard", "a very tall building", "is in London"), ("Our cat", "a fluffy ginger tom", "sleeps all day"),
          ("My brother", "who is twelve", "loves skateboarding"), ("Stonehenge", "over four thousand years old", "is in Wiltshire"), ("The puppy", "only six weeks old", "was tiny"),
          ("Loch Ness", "a deep Scottish lake", "is famous for its monster"), ("Grandpa", "a retired baker", "makes amazing bread"), ("The pizza", "still hot from the oven", "smelt wonderful"),
          ("Our school", "which opened in 1902", "has a clock tower"), ("Kai", "the fastest runner in the class", "won the race"), ("The Severn", "the longest river in Britain", "starts in Wales"),
          ("My aunt", "a vet", "looks after horses"), ("The storm", "which started at midnight", "lasted for hours"), ("The parrot", "a noisy bird", "can say hello"),
          ("Snowdon", "the highest mountain in Wales", "is popular with climbers"), ("The new girl", "who comes from Leeds", "sits next to me"), ("The cake", "a chocolate sponge", "was gone in minutes"),
          ("Our teacher", "Mr Okafor", "loves maths"), ("The film", "my favourite of all time", "is on TV tonight"), ("Pluto", "a dwarf planet", "is very cold"),
          ("The library", "which is next to the park", "is open on Sundays"), ("My best friend", "who has two sisters", "is coming to tea"), ("The hedgehog", "a nocturnal animal", "sleeps in the day")]


def u_parenthesis5(U):
    R = U.R
    MARKS = {"commas": (", ", ", "), "brackets": (" (", ") "), "dashes": (" – ", " – ")}

    def mk(kind):
        def m():
            a, p, b = R.choice(PAREN5)
            o, c = MARKS[kind]
            good = "%s%s%s%s%s." % (a, o, p, c, b)
            bw = b.split()
            wrong = ["%s%s%s %s." % (a, o, p, b) if kind != "brackets" else "%s (%s %s." % (a, p, b),
                     "%s%s%s %s%s%s." % (a, o, p, bw[0], c, " ".join(bw[1:])),
                     "%s %s%s%s." % (a, p, c, b)]
            if len({x.lower() for x in [good] + wrong}) < 4:
                return None
            return item("Which sentence uses %s correctly to add extra information?" % kind, good, wrong,
                        "The extra information (%s) needs a pair of %s." % (p, kind))
        m.__name__ = "m_" + kind
        return m

    def m_which():
        a, p, b = R.choice(PAREN5)
        o, c = MARKS[R.choice(list(MARKS))]
        s = "%s%s%s%s%s." % (a, o, p, c, b)
        return item("Which words are the <b>parenthesis</b> (extra information)?<br>%s" % q(s), p, [a, b, "%s %s" % (a, b.split()[0])],
                    "Take out the parenthesis and the sentence still makes sense: %s %s." % (a, b))

    def m_without():
        a, p, b = R.choice(PAREN5)
        o, c = MARKS[R.choice(list(MARKS))]
        s = "%s%s%s%s%s." % (a, o, p, c, b)
        return item("Which sentence still makes sense if the parenthesis is removed?<br>%s" % q(s), "%s %s." % (a, b),
                    ["%s %s." % (a, p), "%s %s." % (cap(p), b), "%s." % cap(p)], "The main sentence is complete without the extra information.")

    sets = U.sets([
        ("Brackets", [(mk("brackets"), 20)]),
        ("Dashes", [(mk("dashes"), 20)]),
        ("Commas", [(mk("commas"), 20)]),
        ("Find the parenthesis", [(m_which, 14), (m_without, 6)]),
        ("Mixed practice", [(m_without, 10), (m_which, 10)]),
    ])
    body = lesson(
        "<p><b>Parenthesis</b> is extra information added to a sentence. It goes between a pair of <b>brackets</b>, <b>dashes</b> or <b>commas</b>.</p>"
        "<ul><li><i>Mrs Ali (our music teacher) plays the violin.</i></li><li><i>Mrs Ali – our music teacher – plays the violin.</i></li>"
        "<li><i>Mrs Ali, our music teacher, plays the violin.</i></li></ul>"
        "<p>Check: remove the parenthesis. The sentence should still make sense: <i>Mrs Ali plays the violin.</i></p>",
        [("Pluto a dwarf planet is very cold.", ["Extra information: a dwarf planet.", "Put marks on both sides."], "Pluto, a dwarf planet, is very cold."),
         ("Our cat – a fluffy ginger tom – sleeps all day.", ["Remove the part between the dashes."], "Our cat sleeps all day.")],
        ["Using only one bracket, dash or comma.", "Putting the second mark in the wrong place.", "Mixing a bracket with a dash."])
    faq = [("What does parenthesis mean?", "Extra information added inside a sentence, marked off by brackets, dashes or commas."),
           ("Can I mix brackets and dashes?", "No. Use a matching pair: two brackets, two dashes or two commas."),
           ("Is the full stop inside the brackets?", "Only if the whole sentence is in brackets. Usually the full stop comes at the end of the main sentence.")]
    return dict(area="P", std="Use brackets, dashes or commas to indicate parenthesis (English Appendix 2, Year 5).",
                title="Brackets, Dashes and Commas for Parenthesis", short="Parenthesis",
                meta="Free Year 5 parenthesis worksheets: add extra information with brackets, dashes and commas. 100 SPaG questions with answers.",
                kb="Extra information goes in a pair", ks="Put extra information between a pair of brackets, dashes or commas. The sentence must still make sense without it.",
                body=body, faq=faq, sets=sets)


UNITS = [("verbs-with-suffixes", 1, u_verb_suffixes), ("verb-prefixes", 2, u_verb_prefixes), ("relative-clauses", 3, u_relative5),
         ("modal-verbs-and-possibility", 4, u_modals5), ("fronted-adverbials", 5, u_fronted), ("brackets-dashes-and-commas", 6, u_parenthesis5)]
