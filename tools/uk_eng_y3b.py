# -*- coding: utf-8 -*-
"""UK English Year 3 – paragraphs and spelling (English Appendix 2, Year 3; Appendix 1, Years 3–4). All sentences written for this site."""
from uk_eng import item, lesson, q, cap

# ------------------------------------------------------------ paragraphs, headings and subheadings
# (title, {subheading: [3 sentences]})
TXT = [("All About Hedgehogs", {
    "What they eat": ["Hedgehogs eat beetles, worms and slugs.", "They hunt for their food at night.", "Gardeners like them because they eat pests."],
    "Where they live": ["Hedgehogs live in gardens, hedges and parks.", "They make nests out of dry leaves.", "Some sleep under sheds or log piles."],
    "Staying safe": ["When a hedgehog is scared, it rolls into a ball.", "Its sharp spines protect it from foxes.", "It stays still until the danger has gone."],
    "Winter sleep": ["In winter, hedgehogs hibernate.", "Their hearts beat very slowly while they sleep.", "They wake up again in spring."]}),
       ("How to Grow a Sunflower", {
    "What you need": ["You will need a sunflower seed and a pot.", "You also need some compost and water.", "A sunny windowsill is the best place."],
    "Planting the seed": ["Fill the pot with compost.", "Push the seed into the soil about two centimetres deep.", "Water it gently."],
    "Looking after it": ["Water your plant every two days.", "Turn the pot so the stem grows straight.", "Tie the stem to a cane when it gets tall."],
    "Moving it outside": ["When the plant is tall, move it into the garden.", "Choose a sunny spot near a wall.", "Dig a hole and plant it carefully."]}),
       ("Our Trip to the Seaside", {
    "The journey": ["We left school at eight o’clock on a coach.", "The drive took two hours.", "We sang songs all the way there."],
    "On the beach": ["First, we built a huge sandcastle.", "Then we paddled in the sea.", "Some of us found crabs in the rock pools."],
    "Lunchtime": ["We ate our packed lunches on the sand.", "A seagull tried to steal Ben’s sandwich.", "Afterwards, we each had an ice cream."],
    "Going home": ["We were all tired on the way back.", "Some children fell asleep on the coach.", "We got back to school at four o’clock."]}),
       ("The Romans in Britain", {
    "Arriving": ["The Romans invaded Britain nearly two thousand years ago.", "Their army was strong and well trained.", "They soon took control of much of the land."],
    "Roads": ["The Romans built long, straight roads.", "Their roads helped soldiers travel quickly.", "Some of our roads still follow the Roman routes."],
    "Towns": ["The Romans built towns with markets and bathhouses.", "Many towns had walls around them.", "London began as a Roman town."],
    "Daily life": ["Rich Romans lived in big houses called villas.", "Children played games with dice and marbles.", "People went to the baths to wash and chat."]}),
       ("Looking After Your Teeth", {
    "Brushing": ["Brush your teeth twice a day.", "Brush for two minutes each time.", "Use a small amount of toothpaste."],
    "Food and drink": ["Sugary drinks can damage your teeth.", "Try to eat sweets only at mealtimes.", "Water and milk are good for your teeth."],
    "Visiting the dentist": ["Visit the dentist every six months.", "The dentist checks your teeth for holes.", "They can show you how to brush properly."],
    "Baby teeth": ["Children have twenty baby teeth.", "Baby teeth start to fall out at about six years old.", "Adult teeth grow in their place."]}),
       ("Volcanoes", {
    "What is a volcano?": ["A volcano is an opening in the Earth’s crust.", "Hot melted rock comes up from deep underground.", "Many volcanoes are shaped like mountains."],
    "Eruptions": ["When a volcano erupts, lava pours out.", "Ash and smoke shoot high into the sky.", "Some eruptions can be heard far away."],
    "Famous volcanoes": ["Mount Vesuvius is a volcano in Italy.", "It destroyed the town of Pompeii long ago.", "Mount Etna is one of the most active volcanoes."],
    "Living near volcanoes": ["Some people live close to volcanoes.", "The soil there is very good for farming.", "Scientists watch volcanoes to warn people of danger."]}),
       ("Making a Paper Plane", {
    "Getting ready": ["Find a rectangle of paper.", "Clear a space on the table.", "Make sure your hands are clean and dry."],
    "Folding the nose": ["Fold the paper in half and open it again.", "Fold the top corners into the middle line.", "Press the folds down firmly."],
    "Making the wings": ["Fold the plane in half along the middle line.", "Fold each side down to make a wing.", "Check that both wings are the same size."],
    "Flying it": ["Hold the plane underneath, near the front.", "Throw it gently forwards.", "Try different throws to see which flies furthest."]}),
       ("The Water Cycle", {
    "Evaporation": ["The sun warms water in seas and lakes.", "The water turns into a gas called water vapour.", "The water vapour rises into the air."],
    "Condensation": ["High up, the air is colder.", "The water vapour cools and turns back into tiny drops.", "The drops join together to make clouds."],
    "Rain and snow": ["When the drops get heavy, they fall as rain.", "If it is very cold, they fall as snow or hail.", "This is called precipitation."],
    "Back to the sea": ["Rainwater runs into streams and rivers.", "The rivers carry the water back to the sea.", "Then the cycle starts all over again."]})]
ALL_SUB = [(ti, h, s) for ti, d in TXT for h, ss in d.items() for s in ss]


def u_paragraphs(U):
    R = U.R

    def m_sub():
        ti, d = R.choice(TXT)
        h = R.choice(list(d))
        ix = sorted(R.sample(range(3), 2))
        para = " ".join(d[h][k] for k in ix)
        return item("This paragraph comes from <b>%s</b>. Which subheading fits it best?<br>%s" % (ti, q(para)), h, [x for x in d if x != h],
                    "The paragraph is all about one idea: <i>%s</i>." % h.lower().rstrip("?"))

    def m_belong():
        ti, d = R.choice(TXT)
        h = R.choice(list(d))
        a = R.choice(d[h])
        o = [R.choice(d[x]) for x in d if x != h]
        return item("Which sentence belongs in the paragraph called <b>%s</b>?" % h, a, o,
                    "Each paragraph should be about one idea. This sentence is about %s." % h.lower().rstrip("?"))

    def m_heading():
        ti, d = R.choice(TXT)
        subs = "; ".join(d)
        o = R.sample([x[0] for x in TXT if x[0] != ti], 3)
        return item("These are the subheadings in a text: <i>%s</i>. Which is the best <b>heading</b> for the whole text?" % subs, ti, o,
                    "The heading tells you what the whole text is about. The subheadings split it into parts.")

    def m_new():
        ti, d = R.choice(TXT)
        hs = list(d)
        i = R.randrange(len(hs) - 1)
        a, b = d[hs[i]], d[hs[i + 1]]
        a2 = list(a)
        b2 = [b[k] for k in sorted(R.sample(range(3), 2))]
        text = a2 + b2
        lab = ["(1)", "(2)", "(3)", "(4)", "(5)"]
        shown = " ".join("%s %s" % (lab[k], s) for k, s in enumerate(text))
        return item("Which sentence should start a <b>new paragraph</b>?<br>%s" % q(shown), "sentence 4", ["sentence 2", "sentence 3", "sentence 5"],
                    "Sentence 4 moves on to a new idea (%s), so it should start a new paragraph." % hs[i + 1].lower().rstrip("?"))

    sets = U.sets([
        ("Choose the subheading", [(m_sub, 20)]),
        ("Which sentence belongs?", [(m_belong, 20)]),
        ("Start a new paragraph", [(m_new, 20)]),
        ("Headings and subheadings", [(m_heading, 6), (m_sub, 14)]),
        ("Mixed practice", [(m_belong, 7), (m_new, 7), (m_heading, 2), (m_sub, 4)]),
    ])
    body = lesson(
        "<p>A <b>paragraph</b> is a group of sentences about one idea. Start a new paragraph when you move on to a new idea, a new time or a new place.</p>"
        "<p>In information texts, a <b>heading</b> tells you what the whole text is about. <b>Subheadings</b> tell you what each part is about.</p>"
        "<p><i>Heading:</i> All About Hedgehogs<br><i>Subheadings:</i> What they eat – Where they live – Staying safe – Winter sleep</p>",
        [("Hedgehogs eat beetles. They hunt at night.", ["Both sentences are about food."], "Subheading: What they eat"),
         ("Brush twice a day. Visit the dentist every six months.", ["The second sentence is a new idea."], "Start a new paragraph at ‘Visit the dentist…’")],
        ["Writing everything in one long paragraph.", "Mixing two different ideas in the same paragraph.", "Choosing a subheading that only fits one sentence."])
    faq = [("When should I start a new paragraph?", "When you move to a new idea, a new time, a new place or a new speaker."),
           ("What is the difference between a heading and a subheading?", "A heading is for the whole text. Subheadings are for each section."),
           ("Do stories have subheadings?", "Usually not. Subheadings are mostly used in information texts and instructions.")]
    return dict(area="G", std="Use paragraphs to group related material, and headings and subheadings to aid presentation (English Appendix 2, Year 3).",
                title="Paragraphs, Headings and Subheadings", short="Paragraphs and headings",
                meta="Free Year 3 paragraph worksheets: group sentences by idea, choose subheadings and start a new paragraph. 100 questions with answers.",
                kb="One paragraph, one idea", ks="Group sentences about the same idea into a paragraph. Use a heading for the whole text and subheadings for each part.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ prefixes un-, dis-, mis-, re-
P3 = [("un", "lucky", "unlucky", "I was ___ and lost the game."), ("un", "tidy", "untidy", "My bedroom is very ___."), ("un", "well", "unwell", "Sam stayed at home because he was ___."),
      ("un", "pack", "unpack", "Please ___ your suitcase."), ("un", "lock", "unlock", "Use the key to ___ the door."), ("un", "zip", "unzip", "___ your coat before you take it off."),
      ("un", "safe", "unsafe", "The old bridge is ___."), ("un", "fold", "unfold", "Carefully ___ the map."), ("un", "button", "unbutton", "Can you ___ your shirt?"),
      ("un", "true", "untrue", "That story is completely ___."), ("un", "even", "uneven", "The path was bumpy and ___."), ("un", "wrap", "unwrap", "I can’t wait to ___ my present!"),
      ("dis", "honest", "dishonest", "It is ___ to copy someone’s work."), ("dis", "loyal", "disloyal", "The ___ knight joined the enemy."), ("dis", "trust", "distrust", "The mice ___ the cat."),
      ("dis", "allow", "disallow", "The referee had to ___ the goal."), ("dis", "comfort", "discomfort", "The tight shoes caused ___."), ("dis", "order", "disorder", "The room was in ___ after the party."),
      ("dis", "arm", "disarm", "The hero managed to ___ the robber."), ("dis", "please", "displease", "Bad manners will ___ the queen."), ("dis", "infect", "disinfect", "Use soap to ___ the table."),
      ("mis", "read", "misread", "I ___ the question and got it wrong."), ("mis", "count", "miscount", "Did you ___ the sweets?"), ("mis", "lay", "mislay", "Grandad often seems to ___ his glasses."),
      ("mis", "print", "misprint", "There is a ___ on page ten."), ("mis", "use", "misuse", "Do not ___ the fire alarm."), ("mis", "fortune", "misfortune", "Losing the race was a ___."),
      ("mis", "trust", "mistrust", "Some animals ___ humans."), ("re", "play", "replay", "Let’s ___ the video."), ("re", "read", "reread", "Please ___ your story to check it."),
      ("re", "wind", "rewind", "Can you ___ the song?"), ("re", "take", "retake", "We had to ___ the class photo."), ("re", "do", "redo", "I had to ___ my homework."),
      ("re", "use", "reuse", "We ___ old jars for paint."), ("re", "open", "reopen", "The shop will ___ on Monday."), ("re", "join", "rejoin", "After the injury, Leo will ___ the team."),
      ("un", "plug", "unplug", "Please ___ the toaster after use."), ("un", "load", "unload", "Help me ___ the shopping from the car."),
      ("un", "equal", "unequal", "The two teams were ___ in size."), ("un", "seen", "unseen", "The fox crept past the hens ___."),
      ("dis", "prove", "disprove", "The scientist tried to ___ the idea."), ("mis", "match", "mismatch", "My socks are a ___ today."),
      ("mis", "label", "mislabel", "Be careful not to ___ the jars."), ("re", "charge", "recharge", "I need to ___ my tablet."),
      ("re", "plant", "replant", "We will ___ the seedlings in bigger pots."), ("re", "name", "rename", "Let’s ___ the file."),
      ("re", "make", "remake", "The studio will ___ the old film."), ("re", "fuel", "refuel", "The plane stopped to ___.")]
REALW = {x[2] for x in P3} | {"relay", "repack", "relock", "mistake", "undo", "unwind", "rewrap", "reprint", "recount", "discount", "recover", "rearm",
                               "refold", "unread", "reinfect", "rebutton", "misplay", "misfire", "disjoin", "reorder", "unarm", "retrust", "unopen", "misjoin",
                               "reload", "discharge", "misname", "rematch", "relabel", "reprove", "replug", "unmake", "unname", "disequal", "reequal"}
P3_M = {"un": "not or the opposite of", "dis": "not or the opposite of", "mis": "wrongly or badly", "re": "again or back"}
P3_C = ["not or the opposite of", "wrongly or badly", "again or back", "under or below"]


def u_prefixes3(U):
    R = U.R
    PRE = ["un", "dis", "mis", "re"]

    SAFE = [x for x in P3 if not any(pp + x[1] in REALW for pp in ["un", "dis", "mis", "re"] if pp != x[0])]

    def m_fill():
        p, r, w, s = R.choice(P3)
        wr = [x + r for x in PRE if x != p and x + r not in REALW]
        if len(wr) < 3:
            wr.append(p + r[0] + r)
        if len(wr) < 3:
            wr.append(p[:-1] + r)
        wr = wr[:3]
        if s.startswith("___"):
            w, wr = cap(w), [cap(x) for x in wr]
        return item("Which word completes the sentence?<br>%s" % q(s), w, wr, "%s- + %s = <b>%s</b>. %s- means %s." % (p, r, w.lower(), p, P3_M[p]))

    def m_which():
        p, r, w, s = R.choice(SAFE)
        return item("Which prefix can you add to <b>%s</b> to make a real word?" % r, "%s-" % p, ["%s-" % x for x in PRE if x != p],
                    "The word is <b>%s</b>." % w)

    def m_mean():
        p, r, w, s = R.choice(P3)
        m = P3_M[p]
        return item("What does the prefix <b>%s-</b> mean in <b>%s</b>?" % (p, w), m, [x for x in P3_C if x != m], "<b>%s</b> means %s %s." % (w, m.split(" or ")[0], r))

    GRP = {"un": "not", "dis": "not", "mis": "wrongly", "re": "again"}

    def m_odd():
        p, r, w, s = R.choice(P3)
        g = GRP[p]
        o = R.sample([x[2] for x in P3 if GRP[x[0]] != g], 3)
        return item("Which word has a prefix that means <b>%s</b>?" % g, w, o, "<b>%s-</b> means %s: <i>%s</i>." % (p, P3_M[p], w))

    sets = U.sets([
        ("Complete the sentence", [(m_fill, 20)]),
        ("Which prefix?", [(m_which, 10), (m_odd, 10)]),
        ("What does the prefix mean?", [(m_mean, 20)]),
        ("Find the meaning", [(m_odd, 20)]),
        ("Mixed practice", [(m_fill, 8), (m_mean, 8), (m_odd, 4)]),
    ])
    body = lesson(
        "<p>A <b>prefix</b> is a group of letters added to the <b>start</b> of a word. It changes the meaning, but the spelling of the root word stays the same.</p>"
        "<ul><li><b>un-</b> and <b>dis-</b> mean <i>not</i> or <i>the opposite of</i>: unlucky, untidy, dishonest, disloyal</li>"
        "<li><b>mis-</b> means <i>wrongly</i> or <i>badly</i>: misread, miscount</li><li><b>re-</b> means <i>again</i> or <i>back</i>: replay, reread</li></ul>",
        [("not + lucky", ["Add un- to the front."], "unlucky"), ("read again", ["re- means again."], "reread")],
        ["Writing disonest instead of dishonest – keep every letter of the root word.", "Using dis- when the word needs un-: unhappy, not dishappy.",
         "Mixing up mis- (wrongly) and dis- (not)."])
    faq = [("Do I change the root word when I add a prefix?", "No. Just add the prefix to the front: un + zip = unzip."),
           ("How do I know whether to use un- or dis-?", "There is no simple rule. Say the word aloud and check which one is a real word."),
           ("Why does misspell have two s’s?", "The prefix mis- ends in s and the root word spell starts with s.")]
    return dict(area="S", std="Use the prefixes un-, dis-, mis- and re- (English Appendix 1, Years 3–4).",
                title="Prefixes: un-, dis-, mis- and re-", short="Prefixes un-, dis-, mis-, re-",
                meta="Free Year 3 prefix worksheets: un- and dis- (not), mis- (wrongly) and re- (again). 100 spelling questions with answers.",
                kb="Prefixes change the meaning", ks="un- and dis- mean not (unlucky, dishonest), mis- means wrongly (misread) and re- means again (replay).",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ suffixes on longer words
# (base, suffix, correct, wrong, stressed last syllable?)
SX = [("forget", "ing", "forgetting", "forgeting", True), ("begin", "ing", "beginning", "begining", True), ("begin", "er", "beginner", "beginer", True),
      ("forbid", "en", "forbidden", "forbiden", True), ("admit", "ed", "admitted", "admited", True), ("regret", "ed", "regretted", "regreted", True),
      ("upset", "ing", "upsetting", "upseting", True), ("permit", "ed", "permitted", "permited", True), ("commit", "ed", "committed", "commited", True),
      ("forget", "en", "forgotten", "forgoten", True), ("prefer", "ing", "preferring", "prefering", True), ("occur", "ing", "occurring", "occuring", True),
      ("submit", "ed", "submitted", "submited", True), ("omit", "ed", "omitted", "omited", True), ("garden", "ing", "gardening", "gardenning", False),
      ("garden", "er", "gardener", "gardenner", False), ("limit", "ed", "limited", "limitted", False), ("visit", "ed", "visited", "visitted", False),
      ("visit", "or", "visitor", "visittor", False), ("open", "ing", "opening", "openning", False), ("happen", "ed", "happened", "happenned", False),
      ("listen", "er", "listener", "listenner", False), ("offer", "ed", "offered", "offerred", False), ("enter", "ing", "entering", "enterring", False),
      ("answer", "ed", "answered", "answerred", False), ("orbit", "ing", "orbiting", "orbitting", False), ("target", "ed", "targeted", "targetted", False),
      ("button", "ed", "buttoned", "buttonned", False), ("whisper", "ing", "whispering", "whisperring", False), ("deliver", "ed", "delivered", "deliverred", False)]


def u_suffix_longer(U):
    R = U.R

    def stress(b):
        return "for-GET" if b == "forget" else b

    ALT = {"ing": "eing", "ed": "id", "er": "ar", "en": "on", "or": "er"}

    def m_spell():
        b, s, c, w, st = R.choice(SX)
        if c == "forgotten":
            wr = ["forgoten", "forgotton", "forgoton"]
        else:
            n = len(s)
            wr = [w, c[:-n] + ALT[s], w[:-n] + ALT[s]]
        wr = [x for x in dict.fromkeys(wr) if x != c]
        e = ("The last syllable of <i>%s</i> is stressed and ends in one vowel + one consonant, so double the last letter." % b) if st else \
            ("The last syllable of <i>%s</i> is not stressed, so do not double the last letter." % b)
        return item("Add <b>-%s</b> to <b>%s</b>. Which spelling is correct?" % (s, b), c, wr, e)

    def m_rule():
        b, s, c, w, st = R.choice([x for x in SX if x[0] != "forget" or x[1] != "en"])
        A = "Yes – the last syllable is stressed: %s" % (c if st else w)
        B = "No – the last syllable is not stressed: %s" % (w if st else c)
        Cw = "Yes – the last syllable is not stressed: %s" % (c if st else w)
        D = "No – the last syllable is stressed: %s" % (w if st else c)
        good = A if st else B
        return item("Do you double the last letter when you add <b>-%s</b> to <b>%s</b>?" % (s, b), good, [x for x in (A, B, Cw, D) if x != good],
                    "Say the word: is the last part said more strongly? %s" % ("Yes, so double the last letter." if st else "No, so just add the ending."))

    def m_find():
        t = R.choice(SX)
        o = R.sample([x for x in SX if x[0] != t[0]], 3)
        return item("Which word is spelt correctly?", t[2], [x[3] for x in o], "<b>%s</b> is correct." % t[2])

    def m_wrong():
        t = R.choice(SX)
        o = R.sample([x for x in SX if x[0] != t[0]], 3)
        return item("Which word is spelt <b>incorrectly</b>?", t[3], [x[2] for x in o], "It should be <b>%s</b>." % t[2])

    sets = U.sets([
        ("Add the ending", [(m_spell, 20)]),
        ("Double or not?", [(m_rule, 20)]),
        ("Which is correct?", [(m_find, 20)]),
        ("Spot the mistake", [(m_wrong, 20)]),
        ("Mixed practice", [(m_spell, 5), (m_rule, 5), (m_find, 5), (m_wrong, 5)]),
    ])
    body = lesson(
        "<p>When you add an ending that starts with a vowel (<b>-ing, -ed, -er, -en</b>) to a word with more than one syllable, check the <b>last syllable</b>.</p>"
        "<ul><li>If the last syllable is <b>stressed</b> (said strongly) and ends in one vowel + one consonant, <b>double</b> the last letter: "
        "for<b>get</b> → forgetting, be<b>gin</b> → beginner, ad<b>mit</b> → admitted.</li>"
        "<li>If the last syllable is <b>not stressed</b>, just add the ending: <b>gar</b>den → gardening, <b>lim</b>it → limited, <b>vis</b>it → visited.</li></ul>",
        [("begin + ing", ["Say it: be-GIN. The last syllable is stressed.", "Double the n."], "beginning"),
         ("visit + ed", ["Say it: VIS-it. The last syllable is not stressed.", "Just add -ed."], "visited")],
        ["Writing begining or forgeting – the last syllable is stressed, so double it.", "Writing visitted or gardenning – these do not double.",
         "Forgetting to say the word aloud to hear where the stress is."])
    faq = [("What does stressed mean?", "The syllable you say most strongly. In be-GIN, the stress is on gin."),
           ("Why is it gardening and not gardenning?", "In GAR-den the stress is on the first syllable, so the n is not doubled."),
           ("Does this work with -ly or -ment?", "No. Those endings start with a consonant, so you never double: forgetful, enjoyment.")]
    return dict(area="S", std="Add suffixes beginning with vowel letters to words of more than one syllable, such as forgetting, beginning, gardening and limited (English Appendix 1, Years 3–4).",
                title="Adding -ing, -ed and -er to Longer Words", short="Suffixes on longer words",
                meta="Free Year 3 spelling worksheets: forgetting, beginning, admitted (double) and gardening, limited, visited (no double). 100 questions with answers.",
                kb="Stressed last syllable? Double it", ks="for-GET → forgetting, be-GIN → beginning; but GAR-den → gardening, LIM-it → limited.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ -sure and -ture
ST = [("mea", "sure", "to find out how long or big something is"), ("trea", "sure", "gold, jewels and other valuable things"), ("plea", "sure", "a feeling of happiness"),
      ("enclo", "sure", "a fenced area for animals"), ("clo", "sure", "when a road or shop is shut"), ("expo", "sure", "being left out in the cold or sun"),
      ("crea", "ture", "a living animal"), ("furni", "ture", "tables, chairs and beds"), ("pic", "ture", "a drawing, painting or photo"),
      ("na", "ture", "plants, animals and the world around us"), ("adven", "ture", "an exciting journey or experience"), ("mix", "ture", "things stirred together"),
      ("cap", "ture", "to catch something"), ("fu", "ture", "the time that has not happened yet"), ("sculp", "ture", "a statue carved from stone or wood"),
      ("punc", "ture", "a small hole in a tyre"), ("vul", "ture", "a large bird that eats dead animals"), ("tex", "ture", "how something feels when you touch it"),
      ("struc", "ture", "something that has been built"), ("cul", "ture", "the customs and arts of a group of people"), ("mois", "ture", "a small amount of water or wetness"),
      ("depar", "ture", "the act of leaving"), ("frac", "ture", "a crack or break in a bone"), ("lec", "ture", "a long talk to teach people something"),
      ("pas", "ture", "a field where cows and sheep graze"), ("fea", "ture", "an important part of something"),
      ("lei", "sure", "free time for doing what you enjoy"), ("compo", "sure", "staying calm"), ("ges", "ture", "a movement of your hand that shows meaning"),
      ("pos", "ture", "the way you sit or stand")]
ST_W = {w + e: (w, e) for w, e, m in ST}


def u_sure_ture(U):
    R = U.R

    def m_end():
        s, e, m = R.choice(ST)
        return item("Which ending completes the word?<br><b>%s___</b> <i>(%s)</i>" % (s, m), "-" + e, [x for x in ["-sure", "-ture", "-cher", "-zure"] if x != "-" + e],
                    "<b>%s%s</b>. %s" % (s, e, "-sure sounds like ‘zhuh’ (measure)." if e == "sure" else "-ture sounds like ‘chuh’ (picture)."))

    def m_spell():
        s, e, m = R.choice(ST)
        w = s + e
        wr = [s + "cher", s + "chure", s + ("ture" if e == "sure" else "sure")] if e == "ture" else [s + "zure", s + "sher", s + "ture"]
        wr = [x for x in wr if x != w and x not in ST_W]
        if len(wr) < 3:
            wr.append(s + e[:-1])
        return item("Which word is spelt correctly? <i>(%s)</i>" % m, w, wr[:3], "Learn the ending: <b>%s</b>." % w)

    def m_def():
        s, e, m = R.choice(ST)
        o = R.sample([x[0] + x[1] for x in ST if x[0] != s], 3)
        return item("Which word means <b>%s</b>?" % m, s + e, o, "<b>%s%s</b> means %s." % (s, e, m))

    def m_same():
        s, e, m = R.choice(ST)
        a = R.choice([x for x in ST if x[1] == e and x[0] != s])
        o = R.sample([x for x in ST if x[1] != e], 3)
        return item("Which word has the same ending as <b>%s%s</b>?" % (s, e), a[0] + a[1], [x[0] + x[1] for x in o], "Both end in <b>-%s</b>." % e)

    sets = U.sets([
        ("-sure or -ture?", [(m_end, 20)]),
        ("Choose the spelling", [(m_spell, 20)]),
        ("Word meanings", [(m_def, 20)]),
        ("Same ending", [(m_same, 20)]),
        ("Mixed practice", [(m_same, 10), (m_end, 4), (m_spell, 3), (m_def, 3)]),
    ])
    body = lesson(
        "<p>Some words end with a sound like ‘zhuh’ or ‘chuh’.</p>"
        "<ul><li><b>-sure</b> sounds like ‘zhuh’: measure, treasure, pleasure, enclosure</li>"
        "<li><b>-ture</b> sounds like ‘chuh’: picture, creature, furniture, adventure, nature</li></ul>"
        "<p>Do not write -cher or -zure at the end of these words.</p>",
        [("a drawing or photo: pic___", ["It sounds like ‘chuh’."], "picture"), ("gold and jewels: trea___", ["It sounds like ‘zhuh’."], "treasure")],
        ["Writing picher or creacher instead of picture and creature.", "Writing meazure instead of measure.", "Mixing up -sure and -ture."])
    faq = [("Are there words ending in -cher?", "Yes, but they are usually people or things built from a root word: teacher, catcher, richer."),
           ("How do I remember -sure words?", "There are only a few common ones: measure, treasure, pleasure, enclosure. Learn them as a group."),
           ("Is ‘future’ a -ture word?", "Yes: fu + ture = future.")]
    return dict(area="S", std="Spell words with endings sounding like /ʒə/ (-sure) and /tʃə/ (-ture), such as measure, treasure, creature and furniture (English Appendix 1, Years 3–4).",
                title="Word Endings: -sure and -ture", short="-sure and -ture",
                meta="Free Year 3 spelling worksheets: -sure (measure, treasure) and -ture (picture, creature, adventure). 100 questions with answers.",
                kb="-sure says zhuh, -ture says chuh", ks="measure, treasure, pleasure end in -sure; picture, creature, furniture and adventure end in -ture.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ Year 3 and 4 word list (more words)
WL3 = [("accidentally", ["accidently", "acidentally", "accidentaly"], "I ___ knocked over the vase."), ("actual", ["actuall", "acshual", "acual"], "What is the ___ size of a blue whale?"),
       ("answer", ["anser", "ansur", "answere"], "Write your ___ on the line."), ("breath", ["breth", "breathe", "brath"], "Take a deep ___ before you dive."),
       ("busy", ["bizzy", "buisy", "bisy"], "The shop is very ___ on Saturdays."), ("centre", ["senter", "centr", "centar"], "Put the vase in the ___ of the table."),
       ("complete", ["compleat", "complet", "compleet"], "The puzzle is ___ now."), ("disappear", ["dissappear", "disapear", "disappere"], "Watch the coin ___!"),
       ("earth", ["erth", "eath", "urth"], "Worms live in the ___."), ("eight", ["eigt", "ate", "aight"], "A spider has ___ legs."),
       ("experience", ["expirience", "experiance", "experence"], "Visiting the castle was a great ___."), ("extreme", ["extream", "exstreme", "extrem"], "Polar bears live in ___ cold."),
       ("forward", ["foward", "forwerd", "fourward"], "Take one step ___."), ("group", ["groop", "grupe", "grope"], "Work in a ___ of four."),
       ("heard", ["herd", "hurd", "hered"], "Have you ___ the news?"), ("heart", ["hart", "haert", "heartt"], "Your ___ pumps blood around your body."),
       ("increase", ["increace", "encrease", "incres"], "Prices ___ every year."), ("learn", ["lern", "laern", "lurn"], "I want to ___ to play the piano."),
       ("length", ["lenth", "lengh", "lenght"], "Measure the ___ of the table."), ("material", ["materiel", "matirial", "materal"], "Wool is a soft ___."),
       ("mention", ["mension", "mencion", "menshun"], "Did she ___ the party?"), ("natural", ["nacheral", "naturel", "natral"], "A river is a ___ feature."),
       ("notice", ["notise", "notis", "notiss"], "Did you ___ the rainbow?"), ("occasionally", ["ocasionally", "occasionaly", "occassionally"], "We ___ eat out on Fridays."),
       ("position", ["posision", "possition", "posetion"], "Get into ___ for the race."), ("possession", ["posession", "possesion", "posesion"], "This old watch is my most precious ___."),
       ("pressure", ["presure", "pressur", "preshure"], "Check the ___ in your bike tyres."), ("recent", ["resent", "recint", "reecent"], "This is a ___ photo of my cat."),
       ("regular", ["reguler", "regulr", "reggular"], "Exercise is important on a ___ basis."), ("reign", ["rein", "raign", "reighn"], "The king’s ___ lasted forty years."),
       ("special", ["speshal", "specail", "spesial"], "Today is a ___ day."), ("straight", ["strait", "straigt", "strate"], "Draw a ___ line with a ruler."),
       ("strange", ["strainge", "strang", "straing"], "We heard a ___ noise in the night."), ("suppose", ["supose", "suppoze", "sappose"], "I ___ you are right."),
       ("although", ["allthough", "althogh", "althow"], "We went out ___ it was raining."), ("through", ["threw", "thru", "throgh"], "The train went ___ the tunnel."),
       ("woman", ["wuman", "womman", "womun"], "A ___ was walking her dog."), ("famous", ["fameous", "famus", "faimous"], "The ___ singer waved to the crowd."),
       ("possible", ["possable", "posible", "possibel"], "Is it ___ to swim across the lake?"), ("probably", ["probly", "probaly", "probabley"], "It will ___ rain later."),
       ("guard", ["gard", "gaurd", "guarde"], "A soldier stood ___ at the gate."), ("island", ["iland", "ighland", "islend"], "We sailed to a small ___."),
       ("knowledge", ["nowledge", "knowlege", "knowlidge"], "Quiz shows test your general ___."), ("various", ["varius", "verious", "varyous"], "The shop sells ___ kinds of bread."),
       ("arrive", ["arive", "arrieve", "arrve"], "When will the parcel ___?"), ("build", ["bild", "biuld", "buld"], "Birds ___ nests in spring.")]


REAL = {"ate", "herd", "breathe", "threw", "rein"}


def u_word_list3(U):
    R = U.R

    def m_spell():
        w, wr, s = R.choice(WL3)
        return item("Which spelling completes the sentence?<br>%s" % q(s), w, wr, "<b>%s</b> is on the Year 3 and 4 word list. Learn its tricky part." % w)

    def m_odd():
        w, wr, s = R.choice(WL3)
        bad = R.choice([x for x in wr if x not in REAL])
        o = R.sample([x[0] for x in WL3 if x[0] != w], 3)
        return item("Which word is spelt <b>incorrectly</b>?", bad, o, "<i>%s</i> should be spelt <b>%s</b>." % (bad, w))

    def m_find():
        w, wr, s = R.choice(WL3)
        bad = R.choice([x for x in wr if x not in REAL])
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
        ("More practice", [(m_spell, 10), (m_odd, 10)]),
        ("Mixed practice", [(m_spell, 6), (m_odd, 7), (m_find, 7)]),
    ])
    body = lesson(
        "<p>These words are from the <b>Year 3 and 4 statutory word list</b>. Each one has a tricky part.</p>"
        "<ul><li><b>heart</b> has <i>ear</i> in it, but <b>heard</b> is about hearing</li><li><b>straight</b> has <i>aigh</i></li>"
        "<li><b>breath</b> is a noun; <b>breathe</b> (with an e) is the verb</li><li><b>disappear</b> has one s and two p’s</li>"
        "<li><b>possession</b> has two sets of double s</li></ul>"
        "<p>Use look, say, cover, write, check to practise a few words each day.</p>",
        [("The train went ___ the tunnel. (threw / through)", ["threw is the past of throw."], "through"),
         ("Draw a ___ line. (strait / straight)", ["A line with no bends is straight."], "straight")],
        ["Writing dissappear with two s’s.", "Writing hart instead of heart.", "Writing accidently instead of accidentally."])
    faq = [("Why do these words matter?", "They are words pupils use often in their writing, so it helps to know them by heart."),
           ("How many should I learn at once?", "Try five a week, and keep checking the old ones."),
           ("What is a good trick for disappear?", "It is dis + appear. Appear already has two p’s.")]
    return dict(area="S", std="Spell words from the Year 3 and 4 statutory word list (English Appendix 1).",
                title="Year 3 Spelling Words from the Year 3 and 4 List", short="Year 3 spelling words",
                meta="Free Year 3 spelling worksheets for the Year 3 and 4 word list: heart, straight, disappear, possession and more. 100 questions with answers.",
                kb="Learn the tricky part of each word", ks="heart, heard, straight, breath, disappear and possession all have a part that is easy to get wrong.",
                body=body, faq=faq, sets=sets)


UNITS = [("paragraphs-headings-and-subheadings", 7, u_paragraphs), ("prefixes-un-dis-mis-and-re", 8, u_prefixes3), ("adding-suffixes-to-longer-words", 9, u_suffix_longer),
         ("sure-and-ture-endings", 10, u_sure_ture), ("year-3-spelling-words", 11, u_word_list3)]
