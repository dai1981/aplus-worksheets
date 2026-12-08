# -*- coding: utf-8 -*-
"""UK English Year 6 – grammar (National Curriculum English Appendix 2, KS2 grammar, punctuation and spelling). All sentences written for this site."""
import re
from uk_eng import item, lesson, q, cap

CLASSES = ["noun", "verb", "adjective", "adverb", "pronoun", "preposition", "determiner", "conjunction"]
CL_E = {"noun": "A <b>noun</b> names a person, place, thing or idea.", "verb": "A <b>verb</b> shows an action or a state of being.",
        "adjective": "An <b>adjective</b> describes a noun.", "adverb": "An <b>adverb</b> tells how, when, where or how often, or changes the strength of an adjective.",
        "pronoun": "A <b>pronoun</b> stands in place of a noun.", "preposition": "A <b>preposition</b> shows position, direction or time before a noun or pronoun.",
        "determiner": "A <b>determiner</b> comes before a noun and tells which one or how many (the, a, this, my, some, every).",
        "conjunction": "A <b>conjunction</b> joins words or clauses (and, but, because, although, when, if)."}
TAB = {"n": "noun", "v": "verb", "adj": "adjective", "adv": "adverb", "pro": "pronoun", "prep": "preposition", "det": "determiner", "conj": "conjunction"}
WC = ["[The|det] [fox|n] crept [silently|adv] [through|prep] the garden.", "[She|pro] [painted|v] a [bright|adj] mural on the wall.",
      "We stayed indoors [because|conj] the [storm|n] was [fierce|adj].", "[Those|det] apples [taste|v] [sour|adj].",
      "[Yesterday|adv], Oliver [found|v] [a|det] fossil [on|prep] the beach.", "The [children|n] laughed [loudly|adv] at the clown.",
      "[Although|conj] it was late, [they|pro] [kept|v] reading.", "Grandma keeps [her|det] keys [under|prep] the [doormat|n].",
      "[Every|det] [pupil|n] [needs|v] a [sharp|adj] pencil.", "Freya [rarely|adv] eats [breakfast|n] [before|prep] eight.",
      "[If|conj] you hurry, [we|pro] can [catch|v] the bus.", "The [ancient|adj] castle stood [above|prep] the [village|n].",
      "Harry [carefully|adv] [wrapped|v] the [present|n] for [his|det] sister.", "[Some|det] people [enjoy|v] [spicy|adj] food.",
      "The kitten hid [behind|prep] the sofa [until|conj] [it|pro] felt [safe|adj].", "Isla [sings|v] [beautifully|adv] [in|prep] the choir.",
      "[This|det] [puzzle|n] is [extremely|adv] [difficult|adj].", "[Our|det] [teacher|n] [explained|v] the [rules|n] again.",
      "Jack wanted to win, [but|conj] [he|pro] [tripped|v] [near|prep] the finish.", "The [cheerful|adj] [baker|n] [handed|v] [us|pro] warm rolls.",
      "Ruby [often|adv] walks [to|prep] school [with|prep] [her|det] brother.", "[When|conj] the bell rang, [everyone|pro] [rushed|v] outside.",
      "[An|det] [owl|n] hooted [somewhere|adv] in the [dark|adj] wood.", "The [river|n] [flooded|v] [after|prep] the heavy rain.",
      "[Several|det] [boats|n] [drifted|v] [slowly|adv] [across|prep] the lake.", "Poppy felt [nervous|adj], [so|conj] [she|pro] [took|v] a deep breath.",
      "The [enormous|adj] [whale|n] [surfaced|v] [beside|prep] our boat.", "[They|pro] [will|v] [visit|v] [their|det] cousins [soon|adv].",
      "The [museum|n] closes [early|adv] on Sundays.", "[Which|det] [coat|n] [belongs|v] [to|prep] [you|pro]?",
      "The [delicious|adj] [smell|n] of bread [filled|v] [the|det] kitchen.", "Arjun [quietly|adv] [opened|v] the door [and|conj] [peeped|v] inside.",
      "[Both|det] [teams|n] [played|v] [well|adv].", "[I|pro] [lost|v] [my|det] [glove|n] [during|prep] the match.",
      "The path was [muddy|adj] [after|prep] the [storm|n].", "Ava [whispered|v] [softly|adv] [so|conj] that nobody would hear.",
      "[No|det] [visitors|n] were allowed [inside|adv].", "Noah [hid|v] the [treasure|n] [beneath|prep] [an|det] [old|adj] oak.",
      "[Unless|conj] [we|pro] [leave|v] now, we will miss the start.", "The [film|n] was [rather|adv] [long|adj]."]
# words that change class: (word, sentence, class)
SAME = [("light", "Please switch on the [light].", "noun"), ("light", "The box was [light] enough to carry.", "adjective"), ("light", "We will [light] the candles.", "verb"),
        ("fast", "The cheetah is a [fast] runner.", "adjective"), ("fast", "Kai ran [fast].", "adverb"),
        ("before", "Wash your hands [before] lunch.", "preposition"), ("before", "Wash your hands [before] you eat.", "conjunction"),
        ("after", "We played football [after] school.", "preposition"), ("after", "We played football [after] the rain stopped.", "conjunction"),
        ("hard", "The test was [hard].", "adjective"), ("hard", "She worked [hard] all day.", "adverb"),
        ("play", "We watched a [play] at the theatre.", "noun"), ("play", "The children [play] in the park.", "verb"),
        ("this", "[This] book is mine.", "determiner"), ("this", "Can you hold [this] for me?", "pronoun"),
        ("that", "[That] dog is friendly.", "determiner"), ("that", "I can’t believe [that]!", "pronoun"),
        ("since", "We have lived here [since] 2019.", "preposition"), ("since", "We stayed inside [since] it was raining.", "conjunction"),
        ("watch", "Grandad gave me a [watch].", "noun"), ("watch", "Let’s [watch] the fireworks.", "verb"),
        ("early", "We caught the [early] train.", "adjective"), ("early", "The train arrived [early].", "adverb"),
        ("until", "The shop is open [until] six.", "preposition"), ("until", "Wait here [until] I come back.", "conjunction"),
        ("some", "[Some] pupils walk to school.", "determiner"), ("some", "I made cakes; would you like [some]?", "pronoun"),
        ("round", "We sat at a [round] table.", "adjective"), ("round", "The wheels went [round] and round.", "adverb"),
        ("well", "The water came from a [well].", "noun"), ("well", "Mia sings [well].", "adverb"),
        ("paint", "We need more blue [paint].", "noun"), ("paint", "Let’s [paint] the fence.", "verb")]


def parse(s):
    toks = re.findall(r"\[([^|\]]+)\|([a-z]+)\]", s)
    plain = re.sub(r"\[([^|\]]+)\|[a-z]+\]", r"\1", s)
    return plain, toks


def underline(s, word, n=0):
    """underline the n-th marked word"""
    i = [0]

    def rep(m):
        out = "<u>%s</u>" % m.group(1) if i[0] == n else m.group(1)
        i[0] += 1
        return out
    return re.sub(r"\[([^|\]]+)\|[a-z]+\]", rep, s)


def u_word_classes(U):
    R = U.R

    def m_class():
        s = R.choice(WC)
        plain, toks = parse(s)
        k = R.randrange(len(toks))
        w, t = toks[k]
        c = TAB[t]
        return item("What is the word class of the underlined word?<br>%s" % q(underline(s, w, k)), c, R.sample([x for x in CLASSES if x != c], 3), CL_E[c])

    def m_find(cl):
        def m():
            s = R.choice([x for x in WC if any(TAB[t] == cl for _, t in parse(x)[1])])
            plain, toks = parse(s)
            right = [w for w, t in toks if TAB[t] == cl]
            other = [w for w, t in toks if TAB[t] != cl and w.lower() not in [r.lower() for r in right]]
            other = list(dict.fromkeys(other))
            if len(other) < 3:
                return None
            return item("Which word in this sentence is %s %s?<br>%s" % ("an" if cl[0] in "aeiou" else "a", cl, q(plain)), R.choice(right), R.sample(other, 3), CL_E[cl])
        m.__name__ = "m_find_" + cl
        return m

    def m_same():
        w, s, c = R.choice(SAME)
        sh = s.replace("[%s]" % w, "<u>%s</u>" % w).replace("[%s]" % cap(w), "<u>%s</u>" % cap(w))
        return item("What is the word class of <b>%s</b> in this sentence?<br>%s" % (w, q(sh)), c, R.sample([x for x in CLASSES if x != c], 3), CL_E[c])

    sets = U.sets([
        ("Name the word class", [(m_class, 20)]),
        ("Find the noun, verb, adjective or adverb", [(m_find("noun"), 5), (m_find("verb"), 5), (m_find("adjective"), 5), (m_find("adverb"), 5)]),
        ("Find the pronoun, preposition, determiner or conjunction", [(m_find("pronoun"), 5), (m_find("preposition"), 6), (m_find("determiner"), 6), (m_find("conjunction"), 3)]),
        ("Same word, different class", [(m_same, 20)]),
        ("Mixed practice", [(m_class, 20)]),
    ])
    body = lesson(
        "<p>Every word belongs to a <b>word class</b>. The job the word does <b>in the sentence</b> decides its class.</p><ul>"
        + "".join("<li>%s</li>" % CL_E[c] for c in CLASSES) + "</ul>",
        [("We played [after] the rain stopped.".replace("[", "<u>").replace("]", "</u>"), ["after is followed by a whole clause (the rain stopped).", "So it joins two clauses."], "conjunction"),
         ("We played <u>after</u> lunch.", ["after is followed by a noun (lunch)."], "preposition")],
        ["Deciding the class from the word alone; check the job it does in the sentence.", "Mixing up determiners (my coat) and pronouns (it is mine).",
         "Thinking every word ending in -ly is an adverb: friendly and lovely are adjectives."])
    faq = [("What is a determiner?", "A word before a noun that shows which one or how many: the, a, an, this, those, my, some, every, two."),
           ("Can a word belong to more than one class?", "Yes. Light can be a noun, a verb or an adjective. Look at how it is used."),
           ("Are these questions like the SATs?", "Yes. The KS2 grammar, punctuation and spelling test often asks for the word class of an underlined word.")]
    return dict(area="G", std="Use and understand the grammatical terminology for word classes: noun, verb, adjective, adverb, pronoun, preposition, determiner and conjunction (English Appendix 2).",
                title="Word Classes", short="Word classes",
                meta="Free Year 6 word class worksheets: nouns, verbs, adjectives, adverbs, pronouns, prepositions, determiners and conjunctions, with words that change class. 100 SPaG questions with answers.",
                kb="The job in the sentence decides the class", ks="Nouns name, verbs act, adjectives describe nouns and adverbs describe verbs. Check how the word is used.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ subject and object
# (subject, verb, object, extra)
SO = [("The dog", "chased", "the postman", " down the street"), ("Amelia", "kicked", "the ball", " into the net"), ("My grandad", "grows", "tomatoes", " in his greenhouse"),
      ("The storm", "damaged", "the old barn", " last night"), ("Oliver", "wrote", "a letter", " to the council"), ("The chef", "chopped", "the onions", " very quickly"),
      ("A huge wave", "soaked", "the fishermen", " on the pier"), ("Our class", "planted", "an oak tree", " in the playground"), ("The robin", "built", "a nest", " in the hedge"),
      ("Zara", "fed", "the ducks", " at the pond"), ("The firefighters", "rescued", "a kitten", " from the roof"), ("Leo", "borrowed", "my ruler", " during maths"),
      ("The museum", "displays", "dinosaur bones", " in the main hall"), ("My sister", "baked", "a cake", " for the fair"), ("The wind", "blew", "the leaves", " across the yard"),
      ("Evie", "won", "the race", " on sports day"), ("The farmer", "milked", "the cows", " at dawn"), ("The builders", "repaired", "the bridge", " in a week"),
      ("George", "painted", "the fence", " on Saturday"), ("A spider", "caught", "a fly", " in its web"), ("The goalkeeper", "saved", "the penalty", " in the last minute"),
      ("Mum", "found", "my trainers", " under the bed"), ("The teacher", "marked", "our tests", " after school"), ("The snow", "covered", "the hills", " overnight"),
      ("The puppy", "chewed", "my slipper", " in the hall"), ("Theo", "climbed", "the tallest tree", " in the park"), ("The orchestra", "played", "a lively tune", " at the concert"),
      ("The headteacher", "praised", "the choir", " in assembly"), ("Grace", "solved", "the puzzle", " in two minutes"), ("The cat", "knocked", "a vase", " off the shelf"),
      ("Aisha", "photographed", "a heron", " by the river"), ("The volunteers", "collected", "litter", " from the beach"), ("The scientist", "tested", "the water", " every morning"),
      ("Ethan", "dropped", "his lunchbox", " on the stairs"), ("The bees", "visited", "the lavender", " all afternoon"), ("My uncle", "drives", "a red van", " for work")]
RO_E = {"subject": "The <b>subject</b> is who or what does the action of the verb.", "object": "The <b>object</b> is who or what the action is done to.",
        "verb": "The <b>verb</b> is the action.", "adverbial": "An <b>adverbial</b> adds where, when or how."}


def u_subject_object(U):
    R = U.R

    def sent(t):
        return "%s %s %s%s." % t

    def m_subj():
        t = R.choice(SO)
        return item("What is the <b>subject</b> of this sentence?<br>%s" % q(sent(t)), t[0], [t[2], t[1], t[3].strip()], RO_E["subject"])

    def m_obj():
        t = R.choice(SO)
        return item("What is the <b>object</b> of this sentence?<br>%s" % q(sent(t)), t[2], [t[0].lower() if t[0][0].islower() else t[0], t[1], t[3].strip()], RO_E["object"])

    def m_role():
        t = R.choice(SO)
        k = R.choice([0, 2])
        parts = list(t)
        parts[k] = "<u>%s</u>" % parts[k]
        c = "subject" if k == 0 else "object"
        return item("Is the underlined part the subject or the object?<br>%s" % q("%s %s %s%s." % tuple(parts)), c, [x for x in RO_E if x != c], RO_E[c])

    def m_swap():
        t = R.choice(SO)
        o = cap(t[2])
        s = t[0][0].lower() + t[0][1:] if t[0].split()[0] in ("The", "A", "Our", "My") else t[0]
        good = "%s %s %s%s." % (cap(t[0]), t[1], t[2], t[3])
        wr = ["%s %s %s%s." % (o, t[1], s, t[3]), "%s %s %s%s." % (cap(t[0]), t[2], t[1], t[3]), "%s %s %s%s." % (cap(t[2]), s, t[1], t[3])]
        return item("Which sentence has <b>%s</b> as the subject and <b>%s</b> as the object?" % (t[0].lower() if t[0].split()[0] in ("The", "A", "Our", "My") else t[0], t[2]),
                    good, wr, "The subject comes before the verb; the object usually comes after it.")

    sets = U.sets([
        ("Find the subject", [(m_subj, 20)]),
        ("Find the object", [(m_obj, 20)]),
        ("Subject or object?", [(m_role, 20)]),
        ("Build the sentence", [(m_swap, 20)]),
        ("Mixed practice", [(m_subj, 5), (m_obj, 5), (m_role, 10)]),
    ])
    body = lesson(
        "<p>In a sentence, the <b>subject</b> does the action and the <b>object</b> has the action done to it.</p>"
        "<p><i>The dog (subject) chased (verb) the postman (object).</i></p>"
        "<ul><li>Ask <b>who or what did it?</b> to find the subject.</li><li>Ask <b>who or what did it happen to?</b> to find the object.</li></ul>",
        [("Amelia kicked the ball into the net.", ["Who kicked? Amelia.", "What was kicked? the ball."], "subject: Amelia; object: the ball"),
         ("The firefighters rescued a kitten from the roof.", ["Who rescued? the firefighters.", "Who was rescued? a kitten."], "object: a kitten")],
        ["Thinking the subject is always the first word: in <i>Last night, the storm damaged the barn</i>, the subject is the storm.",
         "Choosing an adverbial (in the park) as the object.", "Picking only one word when the subject is a whole noun phrase (the old barn)."])
    faq = [("Does every sentence have an object?", "No. In <i>The baby slept</i> there is no object."),
           ("Can the subject be more than one word?", "Yes. It is often a noun phrase: <i>A huge wave</i>, <i>The old man with the stick</i>."),
           ("Why does this matter?", "Knowing subject and object helps you understand the passive voice and use pronouns like I and me correctly.")]
    return dict(area="G", std="Use and understand the grammatical terminology subject and object (English Appendix 2, Year 6).",
                title="Subject and Object", short="Subject and object",
                meta="Free Year 6 subject and object worksheets: find who does the action and who it is done to. 100 SPaG questions with answers.",
                kb="Who did it, and to whom?", ks="The subject does the action of the verb; the object has the action done to it.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ active and passive
# (agent, past verb, past participle, receiver, plural receiver?)
AP = [("the cat", "chased", "chased", "the mouse", 0), ("the wind", "broke", "broken", "the window", 0), ("Oliver", "wrote", "written", "the poem", 0),
      ("the chef", "cooked", "cooked", "the meal", 0), ("the dog", "ate", "eaten", "the sausages", 1), ("a bee", "stung", "stung", "Freya", 0),
      ("the police", "arrested", "arrested", "the thief", 0), ("the children", "planted", "planted", "the seeds", 1), ("the storm", "flattened", "flattened", "the fence", 0),
      ("the class", "made", "made", "the posters", 1), ("the goalkeeper", "caught", "caught", "the ball", 0), ("Mum", "washed", "washed", "the dishes", 1),
      ("the vet", "examined", "examined", "the puppy", 0), ("a famous author", "signed", "signed", "the books", 1), ("the mayor", "opened", "opened", "the new library", 0),
      ("the waves", "destroyed", "destroyed", "the sandcastle", 0), ("our team", "won", "won", "the trophy", 0), ("the builders", "built", "built", "the houses", 1),
      ("the gardener", "watered", "watered", "the roses", 1), ("the referee", "blew", "blown", "the whistle", 0), ("a lorry", "hit", "hit", "the lamp post", 0),
      ("the judges", "chose", "chosen", "the winners", 1), ("the pupils", "painted", "painted", "the mural", 0), ("the fox", "stole", "stolen", "the eggs", 1),
      ("Grandma", "knitted", "knitted", "the scarf", 0), ("the scientists", "discovered", "discovered", "a new species", 0), ("the farmer", "sold", "sold", "the lambs", 1),
      ("the teacher", "marked", "marked", "the books", 1), ("the flood", "damaged", "damaged", "the road", 0), ("Harry", "drew", "drawn", "the map", 0)]
AP_E = {"passive": "In the <b>passive voice</b>, the receiver of the action becomes the subject: <i>was/were + past participle</i>, often with <i>by …</i>.",
        "active": "In the <b>active voice</b>, the subject does the action."}


def u_passive(U):
    R = U.R

    def forms(t):
        a, v, pp, r, pl = t
        be = "were" if pl else "was"
        return {"active": "%s %s %s." % (cap(a), v, r), "passive": "%s %s %s by %s." % (cap(r), be, pp, a),
                "passive_noagent": "%s %s %s." % (cap(r), be, pp),
                "swap": "%s %s %s." % (cap(r), v, a), "wrongbe": "%s %s %s by %s." % (cap(a), "were" if not pl else "was", pp, r)}

    def m_which():
        t = R.choice(AP)
        f = forms(t)
        o = [forms(x) for x in R.sample([x for x in AP if x != t], 3)]
        return item("Which sentence is written in the <b>passive voice</b>?", f["passive"], [o[0]["active"], o[1]["active"], f["active"]], AP_E["passive"])

    def m_conv():
        t = R.choice(AP)
        f = forms(t)
        return item("Which choice rewrites this sentence in the <b>passive voice</b>?<br>%s" % q(f["active"]), f["passive"], [f["swap"], f["wrongbe"], f["active"].replace(t[1], "was " + t[1] if not t[4] else "were " + t[1], 1)],
                    "The receiver (%s) moves to the front, then <i>%s %s</i>, then <i>by %s</i>." % (t[3], "were" if t[4] else "was", t[2], t[0]))

    def m_back():
        t = R.choice(AP)
        f = forms(t)
        return item("Which choice rewrites this sentence in the <b>active voice</b>?<br>%s" % q(f["passive"]), f["active"], [f["swap"], f["passive_noagent"], f["wrongbe"]],
                    AP_E["active"])

    def m_agent():
        t = R.choice(AP)
        f = forms(t)
        return item("In this passive sentence, who or what did the action?<br>%s" % q(f["passive"]), t[0], [t[3], t[2], "nobody"], "The doer comes after <i>by</i>: %s." % t[0])

    def m_voice():
        t = R.choice(AP)
        f = forms(t)
        k = R.choice(["active", "passive", "passive_noagent"])
        c = "passive" if k.startswith("passive") else "active"
        return item("Is this sentence active or passive?<br>%s" % q(f[k]), "%s voice" % c, ["%s voice" % ("active" if c == "passive" else "passive"), "a command", "a question"], AP_E[c])

    sets = U.sets([
        ("Active or passive?", [(m_voice, 20)]),
        ("Find the passive sentence", [(m_which, 20)]),
        ("Change active to passive", [(m_conv, 20)]),
        ("Change passive to active", [(m_back, 10), (m_agent, 10)]),
        ("Mixed practice", [(m_back, 10), (m_voice, 10)]),
    ])
    body = lesson(
        "<p>In the <b>active voice</b>, the subject does the action: <i>The wind broke the window.</i></p>"
        "<p>In the <b>passive voice</b>, the subject has the action done to it: <i>The window was broken by the wind.</i></p>"
        "<ul><li>Passive = <b>was</b> or <b>were</b> + <b>past participle</b> (broken, written, chosen).</li>"
        "<li>The doer can follow <b>by</b>, or be left out: <i>The window was broken.</i></li>"
        "<li>Use the passive when the doer is unknown or less important, or to sound formal.</li></ul>",
        [("The dog ate the sausages.", ["Receiver: the sausages (plural) → were.", "Past participle of ate: eaten."], "The sausages were eaten by the dog."),
         ("The trophy was won by our team.", ["Doer after by: our team.", "Put the doer first."], "Our team won the trophy.")],
        ["Using the past tense instead of the past participle: <i>was wrote</i> should be <i>was written</i>.", "Using was with a plural subject: <i>The books was signed</i>.",
         "Swapping the people round so the meaning changes."])
    faq = [("Why use the passive voice?", "When we do not know who did something (My bike was stolen), when the doer does not matter, or in formal writing such as reports."),
           ("Does a passive sentence always have by?", "No. <i>The road was damaged</i> is passive without saying who or what did it."),
           ("How do I spot the passive in the SATs?", "Look for was or were followed by a past participle.")]
    return dict(area="G", std="Use passive verbs to affect the presentation of information in a sentence (English Appendix 2, Year 6).",
                title="Active and Passive Voice", short="Active and passive voice",
                meta="Free Year 6 active and passive voice worksheets: spot the passive, change active to passive and back, and find the doer. 100 SPaG questions with answers.",
                kb="Was or were + past participle", ks="Active: the wind broke the window. Passive: the window was broken by the wind.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ subjunctive and formal language
SUBJ = [("If I ___ you, I would apologise.", "were", ["was", "am", "be"]), ("If she ___ taller, she could reach the shelf.", "were", ["was", "is", "be"]),
        ("If he ___ here, he would know what to do.", "were", ["was", "is", "been"]), ("I wish it ___ the holidays already.", "were", ["was", "is", "be"]),
        ("If I ___ the headteacher, I would build a pool.", "were", ["was", "am", "be"]), ("If the weather ___ warmer, we would swim.", "were", ["was", "is", "been"]),
        ("The headteacher insists that every pupil ___ a coat.", "wear", ["wears", "wore", "wearing"]), ("It is vital that she ___ on time.", "be", ["is", "was", "being"]),
        ("The doctor recommends that he ___ more water.", "drink", ["drinks", "drank", "drinking"]), ("I suggest that the meeting ___ postponed.", "be", ["is", "was", "being"]),
        ("It is essential that every visitor ___ in at reception.", "sign", ["signs", "signed", "signing"]), ("The rules require that each player ___ a helmet.", "wear", ["wears", "wore", "wearing"]),
        ("We ask that the bus ___ at the main gate.", "stop", ["stops", "stopped", "stopping"]), ("The coach demanded that the team ___ early.", "arrive", ["arrives", "arrived", "arriving"]),
        ("It is important that she ___ the form today.", "complete", ["completes", "completed", "completing"]), ("They propose that the park ___ open later.", "stay", ["stays", "stayed", "staying"]),
        ("If it ___ possible, we would help.", "were", ["was", "is", "be"]), ("If I ___ rich, I would travel the world.", "were", ["was", "am", "been"]),
        ("If the river ___ any deeper, the bridge would flood.", "were", ["was", "is", "been"]), ("If our dog ___ able to talk, it would ask for biscuits.", "were", ["was", "is", "be"]),
        ("The judge asked that the witness ___ silent.", "remain", ["remains", "remained", "remaining"]), ("It is crucial that the door ___ locked at night.", "be", ["is", "was", "being"]),
        ("Mum insists that my brother ___ his room every Saturday.", "tidy", ["tidies", "tidied", "tidying"]), ("The council recommends that residents ___ water.", "save", ["saves", "saved", "saving"]),
        ("If I ___ able to fly, I would visit Scotland every weekend.", "were", ["was", "am", "be"]), ("The captain requested that the crew ___ on deck.", "stay", ["stays", "stayed", "staying"])]
FORMAL = [("find out", "discover"), ("ask for", "request"), ("get", "receive"), ("kids", "children"), ("lots of", "many"), ("a bit", "slightly"),
          ("go up", "increase"), ("help", "assist"), ("about", "approximately"), ("start", "commence"), ("end", "conclude"), ("buy", "purchase"),
          ("need", "require"), ("tell", "inform"), ("check", "verify"), ("give back", "return"), ("put off", "postpone"), ("come in", "enter"),
          ("go down", "decrease"), ("try", "attempt"), ("show", "demonstrate"), ("enough", "sufficient"), ("sorry", "apologies"), ("go", "depart"),
          ("make sure", "ensure"), ("look at", "examine"), ("set up", "establish"), ("keep", "retain"), ("think about", "consider"), ("answer", "respond"),
          ("look for", "seek"), ("put in", "insert"), ("get in touch with", "contact"), ("find", "locate"), ("let", "permit"), ("hand in", "submit"),
          ("speed up", "accelerate"), ("leave out", "omit"), ("cut down", "reduce"), ("talk about", "discuss")]
FORMAL_S = [("We need to ___ who left the gate open.", "find out", "discover"), ("You can ___ a new library card at the desk.", "ask for", "request"),
            ("You will ___ a letter next week.", "get", "receive"), ("All ___ must wear a hat on the trip.", "kids", "children"), ("There were ___ complaints about the noise.", "lots of", "many"),
            ("The price has risen ___.", "a bit", "slightly"), ("Ticket prices will ___ in May.", "go up", "increase"), ("Staff will ___ visitors with heavy bags.", "help", "assist"),
            ("The journey takes ___ two hours.", "about", "approximately"), ("The concert will ___ at seven o’clock.", "start", "commence"), ("The meeting will ___ at noon.", "end", "conclude"),
            ("You may ___ tickets online.", "buy", "purchase"), ("All pupils ___ a packed lunch.", "need", "require"), ("Please ___ the office if your child is ill.", "tell", "inform"),
            ("Please ___ your details before signing.", "check", "verify"), ("Please ___ your books by Friday.", "give back", "return"), ("The match has been ___ until next week.", "put off", "postponed"),
            ("Visitors may ___ through the main door.", "come in", "enter"), ("The number of accidents has ___.", "gone down", "decreased"), ("The class will ___ to break the record.", "try", "attempt"),
            ("The scientist will ___ how the machine works.", "show", "demonstrate"), ("There is not ___ time to finish.", "enough", "sufficient"), ("The train will ___ from platform two.", "go", "depart"),
            ("Please ___ that all windows are closed.", "make sure", "ensure"), ("The doctor will ___ your arm.", "look at", "examine"), ("The council will ___ a new youth club.", "set up", "establish"),
            ("Please ___ your receipt.", "keep", "retain"), ("We will ___ your application carefully.", "think about", "consider"),
            ("The police will ___ the missing bike.", "look for", "seek"), ("Please ___ your card into the machine.", "put in", "insert"),
            ("Please ___ the school office if you have questions.", "get in touch with", "contact"), ("Use the map to ___ the exit.", "find", "locate"),
            ("The rules do not ___ running in the corridors.", "let", "permit"), ("Please ___ your form by Monday.", "hand in", "submit"),
            ("The driver began to ___ on the empty road.", "speed up", "accelerate"), ("Do not ___ any of the questions.", "leave out", "omit"),
            ("We must ___ the amount of plastic we use.", "cut down", "reduce"), ("The council will ___ the plans at the meeting.", "talk about", "discuss")]
FORM_SENT = [("I would be grateful if you could reply by Friday.", "Can you get back to me by Friday?", "Reply by Friday, OK?", "Gimme an answer by Friday."),
             ("The school will be closed on Monday owing to the snow.", "School’s shut Monday cos of the snow.", "No school Monday – snow!", "We’re not open Monday, the snow’s mad."),
             ("Visitors are requested to report to reception.", "Visitors, go to the desk first, yeah?", "Pop into reception when you get here.", "Hey visitors, check in at the front."),
             ("We regret to inform you that the trip has been cancelled.", "Sorry, the trip’s off.", "Bad news: no trip!", "The trip isn’t happening, sorry about that."),
             ("Should you require assistance, please ask a member of staff.", "If you need help, just ask someone.", "Stuck? Grab a teacher.", "Need a hand? Shout!"),
             ("Mobile phones must be switched off during the performance.", "Turn your phones off, please.", "No phones in the show, OK?", "Phones off, guys!"),
             ("Parents are invited to attend the celebration assembly.", "Mums and dads, come to assembly!", "Come along to assembly if you fancy it.", "Parents can pop in to assembly."),
             ("The library will remain open until seven o’clock.", "The library’s open till seven.", "Library open till 7!", "You can stay in the library till seven."),
             ("Please ensure that your child brings a waterproof coat.", "Make sure your kid brings a coat.", "Don’t forget coats, OK?", "Kids need coats, yeah."),
             ("Refreshments will be provided at the interval.", "There’ll be snacks at half-time.", "Free food at the break!", "We’ve got drinks and stuff at half-time."),
             ("The results will be announced shortly.", "We’ll tell you the results in a bit.", "Results coming soon!", "Hang on, results in a sec."),
             ("Entry to the building is not permitted after six o’clock.", "You can’t get in after six.", "No going in after six!", "Don’t come in after six, please."),
             ("The swimming pool is temporarily closed for repairs.", "The pool’s shut for a bit.", "Pool closed – sorry!", "No swimming for now, it’s broken."),
             ("All pupils are required to wear a helmet when cycling.", "Wear a helmet on your bike, OK?", "Helmets on, everyone!", "You’ve gotta wear a helmet."),
             ("We would like to thank everyone who attended.", "Thanks loads for coming!", "Cheers for turning up.", "Great that you lot came!"),
             ("Lost property may be collected from the office.", "Lost stuff is in the office.", "Lost something? It’s in the office!", "Grab your lost things from the office."),
             ("Please refrain from feeding the animals.", "Don’t feed the animals, yeah?", "No food for the animals!", "Please don’t give the animals snacks."),
             ("The concert has been postponed until further notice.", "The concert’s off for now.", "No concert yet – sorry!", "They’ve put the concert off for a bit.")]


def u_formal(U):
    R = U.R

    def m_subj():
        s, a, wr = R.choice(SUBJ)
        return item("Which word completes the sentence in the <b>subjunctive form</b>?<br>%s" % q(s), a, wr,
                    "The subjunctive uses <i>were</i> for imaginary situations and the base form of the verb after words like insist, suggest and essential.")

    def m_formal():
        s, inf, f = R.choice(FORMAL_S)
        o = R.sample([x[1] for x in FORMAL if x[1] != f and x[1] != f.rstrip("d")], 2)
        return item("Which formal word means the same as the underlined words?<br>%s" % q(s.replace("___", "<u>%s</u>" % inf)), f, [inf] + o,
                    "<i>%s</i> is the formal word for <i>%s</i>." % (f, inf))

    def m_word():
        inf, f = R.choice(FORMAL)
        o = R.sample([x[1] for x in FORMAL if x[1] != f], 2)
        return item("Which word is a more formal way to say <b>%s</b>?" % inf, f, o + [R.choice([x[0] for x in FORMAL if x[0] != inf])],
                    "<i>%s</i> is formal; <i>%s</i> is informal." % (f, inf))

    def m_sent():
        t = R.choice(FORM_SENT)
        return item("Which sentence is the most <b>formal</b>?", t[0], list(t[1:]), "Formal writing avoids contractions, slang and chatty words; it often uses the passive and longer words.")

    sets = U.sets([
        ("The subjunctive: were", [(m_subj, 18), (m_sent, 2)]),
        ("Formal or informal sentence?", [(m_sent, 8), (m_word, 12)]),
        ("Choose the formal word", [(m_formal, 20)]),
        ("Formal vocabulary", [(m_word, 14), (m_sent, 6)]),
        ("Mixed practice", [(m_subj, 6), (m_formal, 10), (m_word, 4)]),
    ])
    body = lesson(
        "<p><b>Formal writing</b> is used in letters to the council, reports and official notices. It avoids contractions and slang and uses precise words: "
        "<i>request</i> instead of <i>ask for</i>, <i>purchase</i> instead of <i>buy</i>.</p>"
        "<p>The <b>subjunctive</b> is a formal verb form:</p><ul><li><i>If I <b>were</b> you, …</i> (not <i>was</i>) for imaginary situations.</li>"
        "<li><i>The headteacher insists that every pupil <b>wear</b> a coat.</i> (not <i>wears</i>) after insist, suggest, demand, recommend, essential, vital.</li></ul>",
        [("If I ___ the captain, I would choose Ava.", ["It is imaginary: I am not the captain.", "Use the subjunctive were."], "were"),
         ("You can buy tickets online.", ["buy is informal.", "The formal word is purchase."], "You may purchase tickets online.")],
        ["Writing <i>If I was you</i> in formal writing.", "Adding -s after insist that or suggest that: <i>that he wears</i> should be <i>that he wear</i>.",
         "Mixing formal and chatty language in the same letter."])
    faq = [("Is If I was you wrong?", "It is common in speech, but formal writing and the KS2 test expect <i>If I were you</i>."),
           ("When should I write formally?", "In letters to people you do not know, official notices, reports, speeches and applications."),
           ("Are contractions formal?", "No. Write <i>do not</i> rather than <i>don’t</i> in formal writing.")]
    return dict(area="V", std="Recognise vocabulary and structures that are appropriate for formal speech and writing, including subjunctive forms (English Appendix 2, Year 6).",
                title="The Subjunctive and Formal Language", short="Formal language and the subjunctive",
                meta="Free Year 6 worksheets on the subjunctive (If I were you) and formal vocabulary: choose formal words and sentences. 100 SPaG questions with answers.",
                kb="If I were you … formally speaking", ks="Formal writing avoids contractions and slang. The subjunctive uses were for imaginary situations: If I were you.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ relative clauses
# (sentence with [clause], relative pronoun, noun described, wrong pronouns)
REL = [("The girl [who lives next door] plays the violin.", "who", "the girl", ["which", "where", "whose"]),
       ("The cake [which Gran baked] was delicious.", "which", "the cake", ["who", "where", "whose"]),
       ("This is the house [where I was born].", "where", "the house", ["who", "whose", "when"]),
       ("The boy [whose bike was stolen] reported it to the police.", "whose", "the boy", ["who", "which", "where"]),
       ("I remember the day [when we moved to Leeds].", "when", "the day", ["who", "whose", "where"]),
       ("The dog [that barked all night] belongs to Mr Ahmed.", "that", "the dog", ["who", "whose", "where"]),
       ("My uncle, [who is a pilot], has flown to Japan.", "who", "my uncle", ["which", "where", "whose"]),
       ("The park, [which has a lake], is full of geese.", "which", "the park", ["who", "whose", "when"]),
       ("Paris, [where my aunt works], is a beautiful city.", "where", "Paris", ["who", "which", "whose"]),
       ("The author [whose book we read] visited our school.", "whose", "the author", ["who", "which", "where"]),
       ("Summer is the season [when the days are longest].", "when", "the season", ["who", "whose", "where"]),
       ("The painting [that hangs in the hall] is very old.", "that", "the painting", ["who", "whose", "when"]),
       ("The teacher [who runs the chess club] is very patient.", "who", "the teacher", ["which", "where", "whose"]),
       ("We visited the castle [which stands on the hill].", "which", "the castle", ["who", "whose", "when"]),
       ("This is the café [where we always have lunch].", "where", "the café", ["who", "whose", "which"]),
       ("The woman [whose dog won the prize] was delighted.", "whose", "the woman", ["who", "which", "where"]),
       ("Do you remember the night [when the power went off]?", "when", "the night", ["who", "whose", "where"]),
       ("The shoes [that I bought] are too small.", "that", "the shoes", ["who", "whose", "where"]),
       ("My best friend, [who loves football], is moving away.", "who", "my best friend", ["which", "where", "whose"]),
       ("The river, [which flooded last year], is calm today.", "which", "the river", ["who", "whose", "when"]),
       ("The beach [where we found the shells] was empty.", "where", "the beach", ["who", "whose", "which"]),
       ("The scientist [whose experiment failed] tried again.", "whose", "the scientist", ["who", "which", "where"]),
       ("That was the moment [when I knew we would win].", "when", "the moment", ["who", "whose", "where"]),
       ("The parcel [that arrived today] is for you.", "that", "the parcel", ["who", "whose", "where"]),
       ("The children [who sang in the choir] received medals.", "who", "the children", ["which", "where", "whose"]),
       ("Our car, [which is very old], broke down again.", "which", "our car", ["who", "whose", "when"]),
       ("The town [where my grandparents live] has a market.", "where", "the town", ["who", "whose", "which"]),
       ("The pupil [whose essay won] read it aloud.", "whose", "the pupil", ["who", "which", "where"]),
       ("I love the time [when the leaves turn red].", "when", "the time", ["who", "whose", "where"]),
       ("The robot [that we built] can climb stairs.", "that", "the robot", ["who", "whose", "where"]),
       ("The baker, [who starts work at four], makes fresh bread.", "who", "the baker", ["which", "where", "whose"]),
       ("The bridge, [which was built in 1850], is still used.", "which", "the bridge", ["who", "whose", "when"]),
       ("The farm [where we stayed] had three goats.", "where", "the farm", ["who", "whose", "which"]),
       ("The man [whose car was blocked] called for help.", "whose", "the man", ["who", "which", "where"]),
       ("Winter is the time [when owls are easiest to hear].", "when", "the time", ["who", "whose", "where"]),
       ("The game [that we played] had no rules.", "that", "the game", ["who", "whose", "where"])]


def u_relative(U):
    R = U.R

    def parts(t):
        s = t[0]
        clause = re.search(r"\[(.+?)\]", s).group(1)
        plain = s.replace("[", "").replace("]", "")
        return plain, clause

    def chunks(plain, clause):
        rest = plain.replace(clause, "|").rstrip(".?")
        bits = [b.strip(" ,") for b in rest.split("|") if b.strip(" ,")]
        return bits

    def m_find():
        t = R.choice(REL)
        plain, clause = parts(t)
        main = re.sub(r"\s+", " ", plain.replace(clause, "").replace(" ,", "").replace(",,", ",")).strip().rstrip(".?").replace(" ,", "").strip(" ,")
        main = main.replace(", ", " ") if main.count(",") == 1 else main
        cand = [main, clause.split(" ", 1)[1], t[2]]
        return item("Which words are the <b>relative clause</b>?<br>%s" % q(plain), clause, cand,
                    "A relative clause begins with a relative pronoun (%s) and adds information about a noun." % t[1])

    def m_pron():
        t = R.choice(REL)
        plain, clause = parts(t)
        gap = plain.replace(clause, "___ " + clause.split(" ", 1)[1], 1)
        return item("Which relative pronoun completes the sentence?<br>%s" % q(gap), t[1], t[3],
                    "<i>who</i> for people, <i>which</i> for things, <i>whose</i> for belonging, <i>where</i> for places, <i>when</i> for times.")

    def m_noun():
        t = R.choice(REL)
        plain, clause = parts(t)
        nouns = sorted({x[2] for x in REL if x[2] != t[2] and x[2].lower() not in plain.lower()})
        return item("Which noun does the relative clause describe?<br>%s" % q(plain.replace(clause, "<u>%s</u>" % clause)), t[2], R.sample(nouns, 3),
                    "The relative clause comes right after the noun it describes: %s." % t[2])

    def m_comma():
        t = R.choice([x for x in REL if ", [" in x[0]])
        plain, clause = parts(t)
        wrong1 = plain.replace(", " + clause + ",", " " + clause, 1)
        wrong2 = plain.replace(", " + clause + ",", ", " + clause, 1)
        wrong3 = plain.replace(", " + clause + ",", " " + clause + ",", 1)
        return item("Which sentence is punctuated correctly?", plain, [wrong1, wrong2, wrong3],
                    "This relative clause adds extra information, so it has a comma before and after it.")

    sets = U.sets([
        ("Find the relative clause", [(m_find, 20)]),
        ("Choose the relative pronoun", [(m_pron, 20)]),
        ("Which noun is described?", [(m_noun, 20)]),
        ("Commas with relative clauses", [(m_comma, 8), (m_pron, 12)]),
        ("Mixed practice", [(m_find, 10), (m_noun, 10)]),
    ])
    body = lesson(
        "<p>A <b>relative clause</b> adds information about a noun. It begins with a <b>relative pronoun</b>:</p>"
        "<ul><li><b>who</b> for people, <b>which</b> for things, <b>that</b> for people or things</li><li><b>whose</b> for belonging</li>"
        "<li><b>where</b> for places, <b>when</b> for times</li></ul>"
        "<p>If the clause adds extra information, put commas around it: <i>My uncle, who is a pilot, has flown to Japan.</i></p>",
        [("The boy ___ bike was stolen reported it.", ["The bike belongs to the boy.", "Use whose for belonging."], "whose"),
         ("The house where I was born", ["The clause tells us about the house (a place)."], "where I was born")],
        ["Using which for a person: <i>the teacher which</i> should be <i>the teacher who</i>.", "Choosing a whole sentence instead of just the clause.",
         "Putting only one comma around an extra-information clause."])
    faq = [("Is that a relative pronoun?", "Yes, when it introduces a relative clause: <i>The dog that barked all night</i>."),
           ("Can the relative pronoun be left out?", "Sometimes: <i>The cake (that) Gran baked</i>. The KS2 test calls this an omitted relative pronoun."),
           ("Why use relative clauses?", "They pack more information into a sentence and make writing more varied.")]
    return dict(area="G", std="Use relative clauses beginning with who, which, where, when, whose, that or with an implied relative pronoun (English Appendix 2, Year 5–6).",
                title="Relative Clauses", short="Relative clauses",
                meta="Free Year 6 relative clause worksheets: find the clause, choose who, which, whose, where or when, and punctuate with commas. 100 SPaG questions with answers.",
                kb="Who, which, whose, where, when, that", ks="A relative clause adds information about a noun. Put commas around it when the information is extra.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ main and subordinate clauses
SUB = [("We stayed indoors", "because it was raining", "because"), ("The crowd cheered", "when the goal went in", "when"),
       ("I will help you", "if you ask politely", "if"), ("She kept running", "although her legs ached", "although"),
       ("We waited by the gate", "until the bus arrived", "until"), ("Wash your hands", "before you eat", "before"),
       ("The dog barked", "while we were eating", "while"), ("He felt better", "after he had slept", "after"),
       ("We can go to the park", "as long as it stays dry", "as long as"), ("Mia smiled", "as she opened the letter", "as"),
       ("You can’t watch TV", "unless you finish your homework", "unless"), ("The lights went out", "as soon as the storm began", "as soon as"),
       ("Grandad tells stories", "whenever we visit", "whenever"), ("We sat in the shade", "since it was so hot", "since"),
       ("Harry practised every day", "so that he could join the band", "so that"), ("The baby cried", "until she was fed", "until"),
       ("I brought an umbrella", "in case it rained", "in case"), ("We cheered", "even though our team lost", "even though"),
       ("The bell rang", "just as I finished my answer", "just as"), ("Ruby read her book", "while her brother slept", "while"),
       ("The plants grew tall", "because we watered them", "because"), ("You will get wet", "if you forget your coat", "if"),
       ("The fox ran off", "when it heard the dog", "when"), ("We left early", "although the party was fun", "although"),
       ("I can’t concentrate", "when it is noisy", "when"), ("The match was cancelled", "because the pitch was flooded", "because"),
       ("Stay inside", "until the rain stops", "until"), ("We had a picnic", "after we climbed the hill", "after"),
       ("Kai laughed", "whenever the clown fell over", "whenever"), ("Leo was tired", "since he had stayed up late", "since")]
CL2_E = {"main": "A <b>main clause</b> makes sense on its own.", "sub": "A <b>subordinate clause</b> begins with a subordinating conjunction and does not make sense on its own."}


def u_clauses(U):
    R = U.R

    def build(t, front):
        m, s, c = t
        return "%s, %s." % (cap(s), m[0].lower() + m[1:] if not m.startswith(("I ", "Harry", "Mia", "Grandad", "Ruby", "Kai", "Leo")) else m) if front else "%s %s." % (m, s)

    def m_sub():
        t = R.choice(SUB)
        front = R.random() < 0.4
        s = build(t, front)
        main = t[0] if not front else (t[0][0].lower() + t[0][1:] if not t[0].startswith(("I ", "Harry", "Mia", "Grandad", "Ruby", "Kai", "Leo")) else t[0])
        sub = t[1] if not front else cap(t[1])
        o = R.choice([x for x in SUB if x != t])
        return item("Which part is the <b>subordinate clause</b>?<br>%s" % q(s), sub, [main, o[1], t[2]], CL2_E["sub"])

    def m_main():
        t = R.choice(SUB)
        s = build(t, False)
        o = R.choice([x for x in SUB if x != t])
        return item("Which part is the <b>main clause</b>?<br>%s" % q(s), t[0], [t[1], t[2], o[0]], CL2_E["main"])

    def m_conj():
        t = R.choice(SUB)
        s = build(t, R.random() < 0.5)
        words = sorted({w.lower() for w in re.sub(r"[.,]", "", s).split() if w.lower() not in t[2].split() and w.lower() not in ("i", "a")})
        return item("Which is the <b>subordinating conjunction</b> in this sentence?<br>%s" % q(s), t[2], R.sample(words, 3),
                    "<i>%s</i> begins the subordinate clause." % t[2])

    def m_comma():
        t = R.choice(SUB)
        good = build(t, True)
        bad = good.replace(",", "", 1)
        parts = good.split(", ", 1)
        wrong2 = parts[0].replace(" ", ", ", 1) + " " + parts[1]
        wrong3 = good.replace(",", "", 1).rstrip(".") + ",."
        return item("Which sentence is punctuated correctly?", good, [bad, wrong2, wrong3 if wrong3 != good else bad + " "],
                    "When the subordinate clause comes first, put a comma after it.")

    sets = U.sets([
        ("Find the main clause", [(m_main, 20)]),
        ("Find the subordinate clause", [(m_sub, 20)]),
        ("Find the subordinating conjunction", [(m_conj, 20)]),
        ("Commas after a subordinate clause", [(m_comma, 20)]),
        ("Mixed practice", [(m_main, 6), (m_sub, 7), (m_conj, 7)]),
    ])
    body = lesson(
        "<p>A <b>main clause</b> makes sense on its own: <i>We stayed indoors.</i></p>"
        "<p>A <b>subordinate clause</b> adds information but does not make sense alone: <i>because it was raining</i>. "
        "It starts with a <b>subordinating conjunction</b> such as because, when, if, although, until, while, since, unless.</p>"
        "<p>When the subordinate clause comes first, use a comma: <i>Because it was raining, we stayed indoors.</i></p>",
        [("She kept running although her legs ached.", ["She kept running makes sense alone.", "although her legs ached does not."], "subordinate clause: although her legs ached"),
         ("When the goal went in the crowd cheered.", ["The subordinate clause comes first."], "When the goal went in, the crowd cheered.")],
        ["Forgetting the comma after a fronted subordinate clause.", "Choosing the conjunction alone when asked for the whole clause.",
         "Thinking and, but and or start subordinate clauses; they are co-ordinating conjunctions."])
    faq = [("What is the difference between co-ordinating and subordinating conjunctions?", "Co-ordinating conjunctions (and, but, or, so) join two main clauses. Subordinating conjunctions (because, when, if) begin a subordinate clause."),
           ("Can a subordinate clause go in the middle?", "Yes: <i>The match, because the pitch was flooded, was cancelled.</i>"),
           ("Is a subordinate clause a sentence?", "No. On its own it is incomplete, so it must be joined to a main clause.")]
    return dict(area="G", std="Use subordinate clauses and subordinating conjunctions to express time, place and cause; understand main clause and subordinate clause (English Appendix 2).",
                title="Main and Subordinate Clauses", short="Main and subordinate clauses",
                meta="Free Year 6 clause worksheets: find main clauses, subordinate clauses and subordinating conjunctions, and use commas correctly. 100 SPaG questions with answers.",
                kb="Main clause stands alone; subordinate cannot", ks="A subordinate clause begins with a conjunction like because or although. Put a comma after it when it comes first.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ perfect and progressive tenses
VERBS = [("finish", "finished", "finished", "finishing", "her homework"), ("eat", "ate", "eaten", "eating", "lunch"), ("write", "wrote", "written", "writing", "a story"),
         ("see", "saw", "seen", "seeing", "the film"), ("build", "built", "built", "building", "a den"), ("read", "read", "read", "reading", "the book"),
         ("visit", "visited", "visited", "visiting", "the museum"), ("break", "broke", "broken", "breaking", "the record"), ("clean", "cleaned", "cleaned", "cleaning", "the kitchen"),
         ("draw", "drew", "drawn", "drawing", "a map"), ("take", "took", "taken", "taking", "photos"), ("make", "made", "made", "making", "a model"),
         ("plant", "planted", "planted", "planting", "the seeds"), ("give", "gave", "given", "giving", "a speech"), ("choose", "chose", "chosen", "choosing", "a team"),
         ("bake", "baked", "baked", "baking", "bread"), ("sing", "sang", "sung", "singing", "a song"), ("forget", "forgot", "forgotten", "forgetting", "the password"),
         ("feed", "fed", "fed", "feeding", "the ducks"), ("paint", "painted", "painted", "painting", "the shed")]
SUBJS = [("I", "1s"), ("you", "2"), ("she", "3s"), ("he", "3s"), ("we", "pl"), ("they", "pl"), ("Freya", "3s"), ("the twins", "pl")]
TENSES = ["present perfect", "past perfect", "present progressive", "past progressive"]
TN_E = {"present perfect": "The <b>present perfect</b> uses <i>has/have</i> + past participle.", "past perfect": "The <b>past perfect</b> uses <i>had</i> + past participle.",
        "present progressive": "The <b>present progressive</b> uses <i>am/is/are</i> + -ing.", "past progressive": "The <b>past progressive</b> uses <i>was/were</i> + -ing.",
        "simple past": "The <b>simple past</b> is one word: <i>finished, ate</i>."}


def vf(tense, sub, v):
    p = sub[1]
    if tense == "present perfect":
        return ("has " if p == "3s" else "have ") + v[2]
    if tense == "past perfect":
        return "had " + v[2]
    if tense == "present progressive":
        return {"1s": "am ", "3s": "is "}.get(p, "are ") + v[3]
    if tense == "past progressive":
        return ("was " if p in ("1s", "3s") else "were ") + v[3]
    return v[1]


def u_tenses(U):
    R = U.R

    def m_name():
        v = R.choice(VERBS)
        s = R.choice(SUBJS)
        t = R.choice(TENSES)
        sent = "%s %s %s." % (cap(s[0]), vf(t, s, v), v[4])
        return item("Which tense is the verb in this sentence?<br>%s" % q(sent), t, [x for x in TENSES if x != t], TN_E[t])

    def m_form():
        v = R.choice(VERBS)
        s = R.choice(SUBJS)
        t = R.choice(TENSES)
        a = vf(t, s, v)
        cand = [vf(x, s, v) for x in TENSES + ["simple past"] if x != t]
        if t.endswith("perfect"):
            cand.append(("has " if s[1] != "3s" else "have ") + v[2])
            cand.append(("has " if s[1] == "3s" else "have ") + v[1]) if v[1] != v[2] else None
        else:
            cand.append({"1s": "is ", "3s": "are "}.get(s[1], "is ") + v[3])
        cand = [c for c in dict.fromkeys(cand) if c != a]
        return item("Complete the sentence in the <b>%s</b>.<br>%s" % (t, q("%s ___ %s. (%s)" % (cap(s[0]), v[4], v[0]))), a, R.sample(cand, 3), TN_E[t])

    def m_pp():
        v = R.choice([x for x in VERBS if x[1] != x[2]])
        s = R.choice(SUBJS)
        a = vf("present perfect", s, v)
        return item("Which sentence uses the present perfect correctly?", "%s %s %s." % (cap(s[0]), a, v[4]),
                    ["%s %s %s." % (cap(s[0]), a.split()[0] + " " + v[1], v[4]), "%s %s %s." % (cap(s[0]), ("have " if s[1] == "3s" else "has ") + v[2], v[4]),
                     "%s %s %s." % (cap(s[0]), a.split()[0] + " " + v[3], v[4])], TN_E["present perfect"])

    sets = U.sets([
        ("Name the tense", [(m_name, 20)]),
        ("Present and past perfect", [(m_pp, 20)]),
        ("Choose the correct form", [(m_form, 20)]),
        ("Progressive forms", [(m_form, 10), (m_name, 10)]),
        ("Mixed practice", [(m_name, 10), (m_form, 10)]),
    ])
    body = lesson(
        "<ul><li><b>Present perfect:</b> has/have + past participle. <i>She has finished her homework.</i> (an action with a link to now)</li>"
        "<li><b>Past perfect:</b> had + past participle. <i>They had eaten before we arrived.</i> (earlier in the past)</li>"
        "<li><b>Present progressive:</b> am/is/are + -ing. <i>We are building a den.</i> (happening now)</li>"
        "<li><b>Past progressive:</b> was/were + -ing. <i>I was reading when the phone rang.</i> (in progress in the past)</li></ul>",
        [("The twins ___ the shed. (paint, present perfect)", ["The twins is plural → have.", "Past participle: painted."], "have painted"),
         ("Freya ___ a story. (write, past progressive)", ["Freya is singular → was.", "-ing form: writing."], "was writing")],
        ["Using the simple past after has: <i>has wrote</i> should be <i>has written</i>.", "Using was with we or they: <i>we was playing</i>.",
         "Confusing has (present perfect) with had (past perfect)."])
    faq = [("What is a past participle?", "The form used after has, have or had: finished, eaten, written, seen."),
           ("When do I use the past perfect?", "For an action that happened before another past action: <i>The film had started when we arrived.</i>"),
           ("Is progressive the same as continuous?", "Yes. The National Curriculum uses the word progressive.")]
    return dict(area="G", std="Use the present perfect and past perfect forms of verbs and the progressive form of verbs in the present and past tense (English Appendix 2).",
                title="Perfect and Progressive Tenses", short="Perfect and progressive tenses",
                meta="Free Year 6 verb tense worksheets: present perfect, past perfect, present progressive and past progressive. 100 SPaG questions with answers.",
                kb="Has/had + participle; am/was + -ing", ks="Perfect: has, have or had + past participle. Progressive: am, is, are, was or were + -ing.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ modal verbs and adverbs of possibility
MOD_BASE = ["rain later", "be late for school", "win the match", "snow tonight", "finish the project today", "visit Gran on Sunday",
            "need a coat", "find the key", "pass the test", "go to the beach", "see a shooting star", "get a new puppy",
            "miss the bus", "join the choir", "lose the game", "arrive by noon", "need more chairs", "be home soon"]
MOD_SUBJ = ["We", "Our team", "Amelia", "They"]
WEATHER = ("rain later", "snow tonight")


def subj_for(R, b, pool=None):
    return "It" if b in WEATHER else R.choice(pool or MOD_SUBJ)
CERT = [("will", 4), ("must", 4), ("should", 3), ("may", 2), ("might", 1), ("could", 1)]
MODALS = ["will", "would", "can", "could", "may", "might", "must", "shall", "should", "ought to"]
ADV_POSS = ["perhaps", "surely", "certainly", "probably", "possibly", "definitely", "maybe", "obviously", "clearly"]
NOT_MOD = ["quickly", "always", "yesterday", "carefully", "often", "loudly", "soon", "nearly"]


def u_modals(U):
    R = U.R

    def m_find():
        b = R.choice(MOD_BASE)
        sj = subj_for(R, b)
        m = R.choice(["might", "could", "should", "must", "will", "may", "can", "would"])
        s = "%s %s %s." % (sj, m, b)
        words = [w for w in s.rstrip(".").split() if w != m and w.lower() != "the"]
        return item("Which word is the <b>modal verb</b>?<br>%s" % q(s), m, R.sample(words, 3), "Modal verbs (can, could, may, might, must, shall, should, will, would) show possibility or necessity.")

    def m_most():
        b = R.choice(MOD_BASE)
        sj = subj_for(R, b, ["We", "They", "Amelia"])
        top = "will"
        rest = R.sample(["might", "could", "may"], 3)
        return item("Which sentence shows the <b>most certainty</b>?", "%s %s %s." % (sj, top, b), ["%s %s %s." % (sj, x, b) for x in rest],
                    "<i>%s</i> shows certainty; might, could and may show possibility." % top)

    def m_least():
        b = R.choice(MOD_BASE)
        sj = subj_for(R, b, ["We", "They", "Ethan"])
        low = R.choice(["might", "could"])
        rest = ["will", "should", "will definitely"]
        return item("Which sentence shows the <b>least certainty</b>?", "%s %s %s." % (sj, low, b), ["%s %s %s." % (sj, x, b) for x in rest],
                    "<i>%s</i> shows that something is only possible." % low)

    def m_adv():
        a = R.choice(ADV_POSS)
        b = R.choice(MOD_BASE)
        sj = subj_for(R, b, ["we", "they"]).lower() if b not in WEATHER else "it"
        s = "%s %s will %s." % (cap(a), sj, b) if a in ("perhaps", "maybe", "surely", "obviously", "clearly") else "%s will %s %s." % (cap(sj), a, b)
        words = [w.strip(".,").lower() for w in s.split() if w.strip(".,").lower() not in (a, "will", "the")]
        return item("Which word is an <b>adverb of possibility</b>?<br>%s" % q(s), a, R.sample(words, 3), "Adverbs like perhaps, probably and certainly show how likely something is.")

    def m_which():
        a = R.choice(ADV_POSS)
        return item("Which word is an adverb that shows <b>possibility</b>?", a, R.sample(NOT_MOD, 3), "Adverbs of possibility show how sure we are: perhaps, probably, certainly, definitely.")

    sets = U.sets([
        ("Find the modal verb", [(m_find, 20)]),
        ("Most and least certain", [(m_most, 10), (m_least, 10)]),
        ("Adverbs of possibility", [(m_adv, 12), (m_which, 8)]),
        ("How sure is it?", [(m_most, 10), (m_least, 10)]),
        ("Mixed practice", [(m_find, 10), (m_adv, 10)]),
    ])
    body = lesson(
        "<p><b>Modal verbs</b> go before another verb to show how likely or necessary something is: <i>can, could, may, might, must, shall, should, will, would</i>.</p>"
        "<ul><li>Certain: <i>It <b>will</b> rain.</i> <i>We <b>must</b> leave.</i></li><li>Likely: <i>It <b>should</b> rain.</i></li>"
        "<li>Possible: <i>It <b>may</b>, <b>might</b> or <b>could</b> rain.</i></li></ul>"
        "<p><b>Adverbs of possibility</b> do a similar job: <i>perhaps, maybe, possibly, probably, certainly, definitely, surely</i>.</p>",
        [("Our team might win the match.", ["might shows possibility, not certainty."], "modal verb: might"),
         ("Perhaps we will go to the beach.", ["Perhaps shows that it is not certain."], "adverb of possibility: perhaps")],
        ["Thinking a modal verb changes form: never <i>she cans</i> or <i>he musts</i>.", "Choosing the main verb (rain) instead of the modal (might).",
         "Mixing up will (certain) and might (possible)."])
    faq = [("Is ought to a modal verb?", "Yes. It works like should: <i>You ought to rest.</i>"),
           ("What is the difference between may and might?", "Both show possibility; might usually sounds a little less certain."),
           ("Why use modals in writing?", "They make arguments sound careful (This could help) or confident (This will help).")]
    return dict(area="G", std="Indicate degrees of possibility using adverbs (perhaps, surely) or modal verbs (might, should, will, must) (English Appendix 2, Year 5).",
                title="Modal Verbs and Adverbs of Possibility", short="Modal verbs",
                meta="Free Year 6 modal verb worksheets: find modal verbs, compare certainty with will, might and could, and use adverbs of possibility. 100 SPaG questions with answers.",
                kb="Will, must, should, may, might, could", ks="Modal verbs and adverbs like perhaps show how likely something is: will is certain, might is only possible.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ Standard English
STD = [("We ___ at the park yesterday.", "were", ["was", "been", "is"]), ("They ___ really tired after the match.", "were", ["was", "is", "been"]),
       ("I ___ my homework last night.", "did", ["done", "doed", "does"]), ("She ___ the film twice.", "has seen", ["seen", "has saw", "have seen"]),
       ("We ___ the whole thing.", "saw", ["seen", "seed", "sawn"]), ("___ books on the table are mine.", "Those", ["Them", "That", "This"]),
       ("He ___ like peas.", "doesn’t", ["don’t", "do not", "not"]), ("I haven’t got ___ money.", "any", ["no", "none", "nothing"]),
       ("There ___ nobody in the classroom.", "was", ["were", "weren’t", "wasn’t"]), ("You ___ have told me!", "should", ["should of", "shall of", "shouldn’t of"]),
       ("We ___ have won if we had practised.", "could", ["could of", "can of", "couldn’t of"]), ("Ava and ___ went to the shop.", "I", ["me", "myself", "us"]),
       ("Can you lend ___ a pencil?", "me", ["I", "my", "myself"]), ("She sings really ___.", "well", ["good", "goodly", "nice"]),
       ("The cakes ___ eaten in five minutes.", "were", ["was", "is", "been"]), ("I ___ to school every day.", "walk", ["walks", "walking", "is walking"]),
       ("They ___ going to the cinema.", "are", ["is", "was", "be"]), ("He ___ his coat at school.", "left", ["leaved", "leaft", "has leaved"]),
       ("We ___ a lot of fun at the party.", "had", ["haved", "has", "having"]), ("The dog ___ its bone in the garden.", "has buried", ["have buried", "has bury", "buried it has"]),
       ("I ___ nothing wrong.", "did", ["done", "didn’t", "doing"]), ("She ___ the race easily.", "won", ["winned", "wins it", "has win"]),
       ("___ is my coat.", "That", ["Them", "Those", "These"]), ("We ___ ready to leave.", "were", ["was", "is", "been"]),
       ("Who ___ the window?", "broke", ["broken", "breaked", "brokened"]), ("You ___ be quiet in the library.", "must", ["must of", "musted", "musting"]),
       ("They ___ their lunch already.", "have eaten", ["have ate", "has eaten", "eaten"]), ("I ___ a good mark on the test.", "got", ["gotted", "getted", "gots"]),
       ("My brother ___ to football training.", "goes", ["go", "going", "goed"]), ("There ___ three cakes left.", "are", ["is", "was", "be"]),
       ("You ___ playing brilliantly.", "were", ["was", "is", "be"]), ("The players ___ their medals proudly.", "wore", ["weared", "worn", "wears"]),
       ("We ___ for the bus for ages.", "waited", ["waiting", "waits", "has waited"]), ("Grandma ___ us a story.", "told", ["telled", "tolded", "tell"]),
       ("They ___ seen a fox before.", "had never", ["had never not", "never hadn’t", "hadn’t never"]), ("I didn’t say ___.", "anything", ["nothing", "none", "no"]),
       ("The boys ___ in the garden.", "were playing", ["was playing", "is playing", "be playing"]), ("Look at ___ birds on the roof!", "those", ["them", "that", "this"]),
       ("She ___ her bike to school.", "rode", ["rided", "ridden", "rides it"]), ("We ___ our coats on the hooks.", "hung", ["hanged up", "hunged", "hang it"]),
       ("He ___ the ball over the fence.", "threw", ["throwed", "thrown", "threwed"]), ("The class ___ to the museum last week.", "went", ["gone", "goed", "wented"]),
       ("They ___ me a card.", "sent", ["sended", "sents", "sending"]), ("Ruby ___ the answer before anyone else.", "knew", ["knowed", "known", "knewed"]),
       ("You and ___ are in the same team.", "I", ["me", "myself", "mine"]), ("The teacher gave Leo and ___ a sticker.", "me", ["I", "myself", "mine"]),
       ("We ___ been to Wales twice.", "have", ["has", "having", "of"]), ("They ___ any homework tonight.", "haven’t got", ["haven’t got no", "ain’t got", "hasn’t got"]),
       ("___ trainers are too small for me.", "These", ["Them", "This", "That"]), ("The bus ___ late again.", "was", ["were", "be", "been"]),
       ("I ___ my lunch at twelve.", "ate", ["eated", "eaten", "eat it"]), ("She ___ her keys at home.", "forgot", ["forgotted", "forgetted", "forgotten it"])]
STD_FULL = [("We were late for school.", ["We was late for school.", "We is late for school.", "We been late for school."]),
            ("I did my best.", ["I done my best.", "I does my best.", "I doed my best."]),
            ("Those shoes are muddy.", ["Them shoes are muddy.", "That shoes are muddy.", "This shoes are muddy."]),
            ("He doesn’t know the answer.", ["He don’t know the answer.", "He don’t knows the answer.", "He not know the answer."]),
            ("I haven’t seen anybody.", ["I haven’t seen nobody.", "I ain’t seen nobody.", "I seen nobody."]),
            ("You should have asked.", ["You should of asked.", "You should have ask.", "You should of ask."]),
            ("They were playing outside.", ["They was playing outside.", "They is playing outside.", "They be playing outside."]),
            ("She has written a letter.", ["She has wrote a letter.", "She have written a letter.", "She written a letter."]),
            ("We saw a fox in the garden.", ["We seen a fox in the garden.", "We seed a fox in the garden.", "We sawed a fox in the garden."]),
            ("Mia and I went swimming.", ["Me and Mia went swimming.", "Mia and me went swimming.", "Myself and Mia went swimming."]),
            ("There isn’t any milk.", ["There isn’t no milk.", "There ain’t no milk.", "There isn’t none milk."]),
            ("Could you pass me the salt?", ["Could you pass I the salt?", "Could you pass myself the salt?", "Could you pass my the salt?"]),
            ("He played really well.", ["He played really good.", "He played real good.", "He played really goodly."]),
            ("We have finished our work.", ["We has finished our work.", "We have finish our work.", "We finished our work have."]),
            ("I was sitting on the bench.", ["I was sat on the bench.", "I were sitting on the bench.", "I was sitted on the bench."]),
            ("She came home late.", ["She come home late.", "She comed home late.", "She coming home late."]),
            ("The children were laughing.", ["The children was laughing.", "The childrens were laughing.", "The children is laughing."]),
            ("Nobody knew the answer.", ["Nobody didn’t know the answer.", "Nobody knowed the answer.", "Nobody knew nothing."]),
            ("I was standing at the door.", ["I was stood at the door.", "I were standing at the door.", "I was standed at the door."]),
            ("Give me those pencils, please.", ["Give me them pencils, please.", "Give I those pencils, please.", "Give me that pencils, please."]),
            ("He has never been to London.", ["He ain’t never been to London.", "He has never went to London.", "He have never been to London."]),
            ("We could have walked there.", ["We could of walked there.", "We could have walk there.", "We could of walk there."]),
            ("They did not do anything.", ["They did not do nothing.", "They done nothing.", "They didn’t do nothing."]),
            ("The dog was barking all night.", ["The dog were barking all night.", "The dog was barkin all night.", "The dog be barking all night."]),
            ("She drew a beautiful picture.", ["She drawed a beautiful picture.", "She drawn a beautiful picture.", "She draw a beautiful picture yesterday."]),
            ("My friends and I are going.", ["Me and my friends is going.", "My friends and me are going.", "My friends and I is going."]),
            ("I am not going anywhere.", ["I ain’t going nowhere.", "I am not going nowhere.", "I’m not going nowhere."]),
            ("They have broken the vase.", ["They have broke the vase.", "They has broken the vase.", "They broken the vase."]),
            ("We were singing in the choir.", ["We was singing in the choir.", "We were sang in the choir.", "We is singing in the choir."]),
            ("He gave the book to me.", ["He give the book to me yesterday.", "He gived the book to me.", "He gave the book to I."])]
STD_E = "Standard English is the form of English used in formal speech and writing, with verbs that agree with their subjects and no double negatives."


def u_standard(U):
    R = U.R

    def m_fill():
        s, a, wr = R.choice(STD)
        return item("Which word or words complete the sentence in <b>Standard English</b>?<br>%s" % q(s), a, wr, STD_E)

    def m_full():
        g, wr = R.choice(STD_FULL)
        return item("Which sentence is written in <b>Standard English</b>?", g, wr, STD_E)

    def m_ff():
        s, a, wr = R.choice(STD)
        f = lambda w: cap(s.replace("___", w))
        return item("Which sentence is written in <b>Standard English</b>?", f(a), [f(w) for w in wr], STD_E)

    sets = U.sets([
        ("Choose the Standard English word", [(m_fill, 20)]),
        ("Which sentence is Standard English?", [(m_full, 20)]),
        ("Verbs and agreement", [(m_ff, 20)]),
        ("More practice", [(m_fill, 12), (m_ff, 8)]),
        ("Mixed practice", [(m_full, 6), (m_fill, 8), (m_ff, 6)]),
    ])
    body = lesson(
        "<p><b>Standard English</b> is the English used in formal speech and writing. Local ways of speaking are fine in conversation, but formal writing and the KS2 test expect Standard English.</p>"
        "<ul><li>Make the verb agree: <i>we <b>were</b></i>, not <i>we was</i>; <i>he <b>doesn’t</b></i>, not <i>he don’t</i>.</li>"
        "<li>Use the right past form: <i>I <b>did</b></i>, <i>I <b>saw</b></i>, <i>she <b>has written</b></i>.</li>"
        "<li>Use <i><b>those</b> books</i>, not <i>them books</i>.</li>"
        "<li>Write <i>should <b>have</b></i>, not <i>should of</i>.</li>"
        "<li>Avoid double negatives: <i>I haven’t got <b>any</b></i>, not <i>I haven’t got none</i>.</li></ul>",
        [("We was late.", ["We is plural.", "The past of be with we is were."], "We were late."),
         ("I seen it.", ["seen needs has or have.", "On its own, use the past tense saw."], "I saw it.")],
        ["Writing <i>could of</i> because it sounds like <i>could’ve</i>.", "Using <i>I was sat</i> instead of <i>I was sitting</i>.",
         "Using <i>me</i> in the subject: <i>Me and Mia went</i> should be <i>Mia and I went</i>."])
    faq = [("Is non-standard English wrong?", "It is not wrong in everyday talk, but Standard English is expected in formal writing and exams."),
           ("Why is could of a mistake?", "The spoken form could’ve sounds like could of, but the words are could have."),
           ("What is a double negative?", "Two negatives in one clause, such as I didn’t do nothing. In Standard English, use one: I didn’t do anything.")]
    return dict(area="G", std="Recognise and use Standard English forms for verb inflections instead of local spoken forms (English Appendix 2).",
                title="Standard English", short="Standard English",
                meta="Free Year 6 Standard English worksheets: we were, I did, those books, should have and no double negatives. 100 SPaG questions with answers.",
                kb="We were, I did, should have", ks="Standard English uses verbs that agree (we were), correct past forms (I saw), those not them, and no double negatives.",
                body=body, faq=faq, sets=sets)


UNITS = [("word-classes", 1, u_word_classes), ("subject-and-object", 2, u_subject_object), ("active-and-passive-voice", 3, u_passive),
         ("the-subjunctive-and-formal-language", 4, u_formal), ("relative-clauses", 5, u_relative), ("main-and-subordinate-clauses", 6, u_clauses),
         ("perfect-and-progressive-tenses", 7, u_tenses), ("modal-verbs-and-adverbs-of-possibility", 8, u_modals), ("standard-english", 9, u_standard)]
