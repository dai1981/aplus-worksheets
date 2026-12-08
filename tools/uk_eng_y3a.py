# -*- coding: utf-8 -*-
"""UK English Year 3 – grammar and punctuation (English Appendix 2, Year 3). All sentences written for this site."""
from uk_eng import item, lesson, q, cap

VOWELS = "aeiou"
CONS = "bcdfghjklmnpqrstvwxyz"

# ------------------------------------------------------------ a or an
# (noun, takes an?, sentence with ___ before the noun)
AN3 = [("apple", True, "I ate ___ apple at lunch."), ("octopus", True, "We saw ___ octopus at the aquarium."), ("ant", True, "There is ___ ant on my sandwich."),
       ("insect", True, "A ladybird is ___ insect."), ("ice lolly", True, "Can I have ___ ice lolly?"), ("eagle", True, "___ eagle flew over the mountain."),
       ("oven", True, "Grandma baked the bread in ___ oven."), ("onion", True, "Dad chopped ___ onion for the soup."), ("idea", True, "I have ___ idea!"),
       ("alien", True, "The film was about ___ alien."), ("ostrich", True, "___ ostrich can run very fast."), ("astronaut", True, "My aunt wants to be ___ astronaut."),
       ("hour", True, "The journey took ___ hour."), ("easy question", True, "That was ___ easy question."), ("orange sock", True, "I can only find ___ orange sock."),
       ("garden", False, "We have ___ garden with a pond."), ("dinosaur", False, "The museum has ___ dinosaur skeleton."), ("pencil", False, "May I borrow ___ pencil?"),
       ("kangaroo", False, "___ kangaroo carries its baby in a pouch."), ("tortoise", False, "My cousin has ___ tortoise called Speedy."), ("castle", False, "The king lived in ___ castle."),
       ("volcano", False, "___ volcano can erupt without warning."), ("rocket", False, "We made ___ rocket out of a bottle."), ("unicorn", False, "The story was about ___ unicorn."),
       ("uniform", False, "I wear ___ uniform to school."), ("lemon", False, "Squeeze ___ lemon over the pancakes."), ("bus", False, "We waited for ___ bus."),
       ("ugly duckling", True, "The story is about ___ ugly duckling."), ("empty box", True, "Put the toys in ___ empty box."), ("big box", False, "Put the toys in ___ big box.")]


def art(t):
    return ("an " if t[1] else "a ") + t[0]


def bad(t):
    return ("a " if t[1] else "an ") + t[0]


def u_a_or_an(U):
    R = U.R

    def m_vowel():
        v = R.choice(VOWELS)
        return item("Which letter is a <b>vowel</b>?", v, R.sample(CONS, 3), "The vowel letters are a, e, i, o and u. All the other letters are consonants.")

    def m_cons():
        c = R.choice(CONS)
        return item("Which letter is a <b>consonant</b>?", c, R.sample(VOWELS, 3), "The vowel letters are a, e, i, o and u. All the other letters are consonants.")

    def m_vword():
        t = R.choice([x for x in AN3 if x[0][0] in VOWELS])
        o = R.sample(sorted({x[0] for x in AN3 if x[0][0] not in VOWELS}), 3)
        return item("Which word begins with a <b>vowel</b> letter?", t[0], o, "<i>%s</i> begins with the vowel <b>%s</b>." % (t[0], t[0][0]))

    def m_one():
        t = R.choice(AN3)
        o = R.sample([x for x in AN3 if x[0] != t[0]], 3)
        return item("Which one is correct?", art(t), [bad(x) for x in o],
                    "<i>%s</i> starts with a %s sound, so we write <b>%s</b>." % (t[0], "vowel" if t[1] else "consonant", art(t)))

    def m_wrong():
        t = R.choice(AN3)
        o = R.sample([x for x in AN3 if x[0] != t[0]], 3)
        return item("Which one is <b>wrong</b>?", bad(t), [art(x) for x in o],
                    "It should be <b>%s</b>, because <i>%s</i> starts with a %s sound." % (art(t), t[0], "vowel" if t[1] else "consonant"))

    def m_fill():
        t = R.choice(AN3)
        a = "an" if t[1] else "a"
        s = t[2]
        opts = ["a", "an", "two", "these"]
        if s.startswith("___"):
            a, opts = cap(a), [cap(x) for x in opts]
        return item("Which word goes in the gap?<br>%s" % q(s), a, [x for x in opts if x != a],
                    "Use <b>an</b> before a vowel sound and <b>a</b> before a consonant sound. <i>Two</i> and <i>these</i> need a plural noun.")

    sets = U.sets([
        ("Vowels and consonants", [(m_vowel, 4), (m_cons, 8), (m_vword, 8)]),
        ("Which one is correct?", [(m_one, 20)]),
        ("Which one is wrong?", [(m_wrong, 20)]),
        ("Fill the gap", [(m_fill, 20)]),
        ("Mixed practice", [(m_one, 6), (m_wrong, 6), (m_fill, 6), (m_vword, 2)]),
    ])
    body = lesson(
        "<p>The <b>vowel</b> letters are <b>a, e, i, o, u</b>. All the other letters are <b>consonants</b>.</p>"
        "<p>Use <b>an</b> before a word that starts with a vowel sound: <i>an apple, an octopus</i>.</p>"
        "<p>Use <b>a</b> before a word that starts with a consonant sound: <i>a garden, a pencil</i>.</p>"
        "<p>Listen to the sound, not just the letter: <i>an hour</i> (the h is silent), <i>a unicorn</i> (it starts with a ‘y’ sound).</p>",
        [("___ eagle", ["eagle starts with the vowel e."], "an eagle"), ("___ empty box / ___ big box", ["Look at the word straight after the gap."], "an empty box / a big box")],
        ["Writing a apple or a octopus.", "Writing an unicorn – unicorn starts with a ‘y’ sound.", "Looking at the noun instead of the word straight after a or an."])
    faq = [("Which letters are vowels?", "a, e, i, o and u. The other 21 letters are consonants."),
           ("Why is it ‘an hour’?", "The h in hour is silent, so the word starts with a vowel sound."),
           ("Do I look at the noun or the next word?", "Look at the word straight after a or an: an old car, a red apple.")]
    return dict(area="G", std="Use the forms a or an according to whether the next word begins with a consonant or a vowel (English Appendix 2, Year 3).",
                title="A or An? Vowels and Consonants", short="A or an",
                meta="Free Year 3 a or an worksheets: vowels and consonants, an apple, a garden, an hour and a unicorn. 100 grammar questions with answers.",
                kb="an before a vowel sound", ks="Use an before a vowel sound (an apple, an hour) and a before a consonant sound (a garden, a unicorn).",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ word families
FAM = [("help", ["helpful", "helper", "helpless", "unhelpful"]), ("solve", ["solution", "solver", "dissolve"]), ("child", ["children", "childhood", "childish"]),
       ("teach", ["teacher", "teaching", "taught"]), ("play", ["player", "playful", "playground", "replay"]), ("friend", ["friendly", "friendship", "unfriendly"]),
       ("happy", ["unhappy", "happiness", "happily"]), ("act", ["action", "actor", "active", "react"]), ("sign", ["signal", "signature", "design"]),
       ("care", ["careful", "careless", "carer"]), ("use", ["useful", "useless", "user", "reuse"]), ("kind", ["kindness", "unkind", "kindly"]),
       ("paint", ["painter", "painting", "repaint"]), ("dark", ["darkness", "darken", "darkest"]), ("snow", ["snowman", "snowflake", "snowy"]),
       ("rain", ["rainbow", "raining", "rainy"]), ("build", ["builder", "building", "rebuild"]), ("bake", ["baker", "bakery", "baking"]),
       ("farm", ["farmer", "farmhouse", "farmyard"]), ("move", ["movement", "remove", "moving"]), ("fear", ["fearless", "fearful", "fearsome"]),
       ("fly", ["flight", "flying", "flier"]), ("sing", ["singer", "song", "singing"]), ("swim", ["swimmer", "swimming", "swimsuit"]),
       ("cover", ["discover", "uncover", "covering"]), ("agree", ["agreement", "disagree", "agreeable"]), ("health", ["healthy", "unhealthy", "healthily"])]
ROOTS = [f[0] for f in FAM]


def u_word_families(U):
    R = U.R

    def others(root, n):
        pool = [w for r, ms in FAM if r != root for w in ms if root not in w]
        return R.sample(pool, n)

    def m_fam():
        r, ms = R.choice(FAM)
        a = R.choice(ms)
        return item("Which word belongs to the same word family as <b>%s</b>?" % r, a, others(r, 3),
                    "<i>%s</i> comes from the root word <i>%s</i>. Words in a family share a root and are linked in meaning." % (a, r))

    def m_odd():
        r, ms = R.choice(FAM)
        good = R.sample(ms, 3)
        o = others(r, 1)[0]
        return item("Which word is <b>not</b> in the <b>%s</b> word family?" % r, o, good,
                    "<i>%s</i> does not come from <i>%s</i>." % (o, r))

    def m_root():
        r, ms = R.choice(FAM)
        w = R.choice(ms)
        o = R.sample([x for x in ROOTS if x != r and x not in w], 3)
        return item("Which root word is <b>%s</b> made from?" % w, r, o, "<i>%s</i> is in the <i>%s</i> word family." % (w, r))

    sets = U.sets([
        ("Find a family member", [(m_fam, 20)]),
        ("Which word does not belong?", [(m_odd, 20)]),
        ("Find the root word", [(m_root, 20)]),
        ("More practice", [(m_fam, 10), (m_root, 10)]),
        ("Mixed practice", [(m_odd, 7), (m_fam, 7), (m_root, 6)]),
    ])
    body = lesson(
        "<p>A <b>word family</b> is a group of words that come from the same <b>root word</b>. The words are linked in meaning.</p>"
        "<ul><li><b>help</b>: helpful, helper, helpless, unhelpful</li><li><b>solve</b>: solution, solver, dissolve</li>"
        "<li><b>child</b>: children, childhood, childish</li></ul>"
        "<p>Knowing the root word helps you spell and understand new words.</p>",
        [("Which word is in the teach family: teacher or tease?", ["teacher means a person who teaches."], "teacher"),
         ("What is the root word of painting?", ["Take off the ending -ing."], "paint")],
        ["Thinking any word with the same letters is in the family: ‘carpet’ is not in the ‘car’ family.",
         "Forgetting that some family words change their spelling: child → children, sing → song.", "Mixing up the root word and the suffix."])
    faq = [("What is a root word?", "The main part of a word that other words are built from, such as <i>help</i> in <i>helpful</i>."),
           ("Can a word family member look different?", "Yes. <i>Taught</i> is in the <i>teach</i> family and <i>song</i> is in the <i>sing</i> family."),
           ("How do word families help with spelling?", "If you can spell the root word, you can often spell the rest of the family.")]
    return dict(area="V", std="Know word families based on common words, showing how words are related in form and meaning (English Appendix 2, Year 3).",
                title="Word Families and Root Words", short="Word families",
                meta="Free Year 3 word family worksheets: help, helpful, helper; solve, solution, dissolve; find the root word. 100 questions with answers.",
                kb="Word families share a root", ks="helpful, helper and unhelpful all come from help. Find the root word to understand a new word.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ conjunctions for time, place and cause
# (first part, conjunction, second part, type, wrongs)
CJ = [("We washed our hands", "before", "we ate lunch", "time", ["because", "so", "where"]),
      ("Mia read her book", "while", "she waited for the bus", "time", ["so", "because", "where"]),
      ("The plants died", "because", "nobody watered them", "cause", ["before", "while", "where"]),
      ("It was raining", "so", "we stayed inside", "result", ["while", "before", "where"]),
      ("Tom put on his coat", "because", "it was freezing", "cause", ["so", "where", "until"]),
      ("We played in the garden", "until", "it got dark", "time", ["because", "so", "where"]),
      ("I brushed my teeth", "after", "I had breakfast", "time", ["so", "where", "because"]),
      ("The dog barked", "when", "the doorbell rang", "time", ["so", "where", "although"]),
      ("We went to the park", "where", "the swings are", "place", ["so", "because", "until"]),
      ("Leo was tired", "so", "he went to bed early", "result", ["before", "where", "until"]),
      ("The road was closed", "because", "a tree had fallen", "cause", ["so", "where", "while"]),
      ("Sit down", "when", "the music stops", "time", ["so", "because", "where"]),
      ("Put your coat", "where", "you can find it", "place", ["because", "so", "until"]),
      ("Grandad hummed", "while", "he washed the dishes", "time", ["because", "so", "where"]),
      ("Amy saved her money", "so", "she could buy a kite", "result", ["where", "until", "while"]),
      ("We wore sun hats", "because", "it was very hot", "cause", ["so", "until", "where"]),
      ("The cat hid", "when", "the fireworks started", "time", ["so", "where", "although"]),
      ("Wait here", "until", "I come back", "time", ["so", "because", "where"]),
      ("The ice cream melted", "because", "we left it in the sun", "cause", ["so", "until", "where"]),
      ("I forgot my lunch", "so", "Mum brought it to school", "result", ["until", "where", "before"]),
      ("The birds flew away", "when", "the cat came out", "time", ["so", "where", "although"]),
      ("We planted the seeds", "where", "they would get lots of sun", "place", ["because", "until", "so"]),
      ("Check the road", "before", "you cross", "time", ["so", "because", "where"]),
      ("The baby slept", "while", "the storm raged outside", "time", ["so", "because", "where"]),
      ("Sam was late", "because", "he missed the bus", "cause", ["so", "where", "until"]),
      ("The lights went out", "so", "we lit some candles", "result", ["until", "where", "while"]),
      ("We had a picnic", "after", "we climbed the hill", "time", ["so", "where", "because"]),
      ("The fox lives", "where", "the woods meet the field", "place", ["because", "so", "until"]),
      ("Ella laughed", "when", "the clown fell over", "time", ["so", "where", "although"]),
      ("The shop was busy", "because", "there was a sale", "cause", ["so", "where", "until"]),
      ("Our team practised hard", "so", "we would win the cup", "result", ["where", "until", "while"]),
      ("Keep stirring", "until", "the sauce is thick", "time", ["because", "so", "where"])]
CJ_T = {"time": "when it happens (time)", "cause": "why it happens (cause)", "result": "what happens as a result", "place": "where it happens (place)"}


def u_conjunctions3(U):
    R = U.R

    def full(t):
        return "%s %s %s." % t[:3]

    def m_fill():
        t = R.choice(CJ)
        return item("Which conjunction best completes the sentence?<br>%s" % q("%s ___ %s." % (t[0], t[2])), t[1], t[4],
                    "<i>%s</i> tells us %s." % (t[1], CJ_T[t[3]]))

    def m_find():
        t = R.choice(CJ)
        words = [w.strip(".,") for w in full(t).split()]
        seen, o = set(), []
        for w in words:
            if len(w) >= 3 and w.lower() != t[1] and w.lower() not in seen:
                seen.add(w.lower())
                o.append(w)
        if len(o) < 3:
            return None
        return item("Which word is the <b>conjunction</b>?<br>%s" % q(full(t)), t[1], R.sample(o, 3),
                    "<i>%s</i> is a conjunction. It joins the two parts of the sentence." % t[1])

    def m_type():
        t = R.choice(CJ)
        return item("In this sentence, what does <b>%s</b> tell us?<br>%s" % (t[1], q(full(t))), CJ_T[t[3]], [v for k, v in CJ_T.items() if k != t[3]],
                    "<i>%s</i> tells us %s." % (t[1], CJ_T[t[3]]))

    NAMES = {"Mia", "Tom", "Leo", "Amy", "Grandad", "Sam", "Ella", "I"}

    def lw(c):
        f = c.split()[0]
        return c if f in NAMES else c[0].lower() + c[1:]

    def m_front():
        t = R.choice([x for x in CJ if x[1] in ("before", "after", "when", "while", "because")])
        good = "%s %s, %s." % (cap(t[1]), t[2], lw(t[0]))
        b = "%s %s, %s." % (cap(t[1]), lw(t[0]), t[2])
        wr = [good.replace(",", ""), b, "%s %s. %s." % (cap(t[1]), t[2], t[0])]
        if len({x.lower() for x in wr + [good]}) < 4:
            return None
        return item("The conjunction can come first. Which sentence is correct?<br>%s" % q(full(t)), good, wr,
                    "Move the whole part that starts with the conjunction to the front and put a comma after it.")

    sets = U.sets([
        ("Choose the conjunction", [(m_fill, 20)]),
        ("Find the conjunction", [(m_find, 20)]),
        ("Time, cause, result or place?", [(m_type, 20)]),
        ("Start with the conjunction", [(m_front, 12), (m_fill, 8)]),
        ("Mixed practice", [(m_fill, 4), (m_find, 6), (m_type, 6), (m_front, 4)]),
    ])
    body = lesson(
        "<p>A <b>conjunction</b> joins two parts of a sentence. It can tell us:</p>"
        "<ul><li><b>when</b> something happens: <i>when, before, after, while, until</i></li>"
        "<li><b>why</b> something happens: <i>because</i></li><li><b>what happens as a result</b>: <i>so</i></li>"
        "<li><b>where</b> something happens: <i>where</i></li></ul>"
        "<p>The part that starts with the conjunction is a <b>subordinate clause</b>. It can come first: <i>Before we ate lunch, we washed our hands.</i></p>",
        [("The plants died ___ nobody watered them.", ["The second part gives the reason."], "because"),
         ("It was raining ___ we stayed inside.", ["The second part is the result."], "so")],
        ["Mixing up because and so: because gives the reason, so gives the result.", "Forgetting the comma when the sentence starts with the conjunction.",
         "Using a conjunction that does not make sense with the time order."])
    faq = [("What is the difference between because and so?", "<i>Because</i> tells you why. <i>So</i> tells you what happened next as a result."),
           ("Can I start a sentence with because?", "Yes, if the sentence has both parts: <i>Because it was hot, we went swimming.</i>"),
           ("Is ‘and’ a conjunction?", "Yes, but conjunctions like when, because and so give more information about time and cause.")]
    return dict(area="G", std="Express time, place and cause using conjunctions such as when, before, after, while, so and because (English Appendix 2, Year 3).",
                title="Conjunctions for Time, Place and Cause", short="Conjunctions",
                meta="Free Year 3 conjunction worksheets: when, before, after, while, until, because, so and where. 100 grammar questions with answers.",
                kb="Conjunctions show when, why and where", ks="when, before, after, while (time); because (cause); so (result); where (place). They join two parts of a sentence.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ adverbs and prepositions for time and cause
# (text with [word|class])
AP3 = [("[After] lunch, we played tag.", "preposition"), ("[After] we had lunch, we played tag.", "conjunction"), ("We had lunch. [Afterwards], we played tag.", "adverb"),
       ("[Before] the film, we bought popcorn.", "preposition"), ("[Before] the film started, we bought popcorn.", "conjunction"), ("I bought popcorn. [Then] the film started.", "adverb"),
       ("We stayed inside [because of] the rain.", "preposition"), ("We stayed inside [because] it was raining.", "conjunction"), ("It was raining. [Therefore], we stayed inside.", "adverb"),
       ("Nobody spoke [during] the test.", "preposition"), ("Nobody spoke [while] the test was on.", "conjunction"), ("Finish your drink. [Soon] we will leave.", "adverb"),
       ("We went swimming [in] the summer holidays.", "preposition"), ("[Next], add the flour.", "adverb"), ("[Finally], put the cake in the oven.", "adverb"),
       ("The shop is closed [until] Monday.", "preposition"), ("Wait [until] the bell rings.", "conjunction"), ("[First], open the box.", "adverb"),
       ("[Since] breakfast, I have read two chapters.", "preposition"), ("[When] the bell rang, we lined up.", "conjunction"), ("Kai yawned. [Later], he fell asleep.", "adverb"),
       ("The match was cancelled [because of] the snow.", "preposition"), ("[At] midnight, the clock chimed.", "preposition"), ("[Meanwhile], the dog ate the cake.", "adverb"),
       ("We will go to the beach [on] Saturday.", "preposition"), ("[Suddenly], the lights went out.", "adverb"), ("The bird sang [as] the sun rose.", "conjunction"),
       ("I fell asleep [during] the journey.", "preposition"), ("[Yesterday], we visited the zoo.", "adverb"), ("We left early [so] we would not miss the train.", "conjunction"),
       ("[In] the morning, the birds sing.", "preposition"), ("[Then] Goldilocks tried the porridge.", "adverb"), ("The baby cried [because] she was hungry.", "conjunction"),
       ("We built a snowman [after] school.", "preposition"), ("We built a snowman [after] the snow stopped.", "conjunction"), ("The cake is in the oven. [Now] we wait.", "adverb"),
       ("Nobody went out [because of] the fog.", "preposition"), ("[Before] bedtime, I read a story.", "preposition"), ("[Before] I go to bed, I read a story.", "conjunction"),
       ("The roads were icy. [Therefore], the buses were late.", "adverb"), ("[During] the night, it snowed.", "preposition"), ("I will phone you [when] I get home.", "conjunction"),
       ("[Soon] the bus arrived.", "adverb"), ("We watched a film [on] Friday night.", "preposition"), ("[While] Dad cooked, we laid the table.", "conjunction")]
# (sentence with ___, answer, wrongs)
APF = [("Mix the eggs and sugar. ___, add the flour.", "Next", ["Because", "During", "Until"]), ("We stayed indoors ___ the storm.", "during", ["then", "so", "next"]),
       ("The trip was cancelled ___ the snow.", "because of", ["because", "then", "so"]), ("I tidied my room. ___ I went out to play.", "Then", ["During", "Because of", "Until"]),
       ("It was my birthday. ___, we had a party.", "Therefore", ["During", "Until", "Because of"]), ("We have PE ___ the afternoon.", "in", ["then", "next", "so"]),
       ("Put on your boots. ___, open the door.", "Next", ["During", "Because of", "Since"]), ("The game stopped ___ the rain.", "because of", ["because", "so", "then"]),
       ("Wash your hands ___ dinner.", "before", ["then", "next", "therefore"]), ("Hurry up! The bus will be here ___.", "soon", ["during", "because of", "since"]),
       ("We went home ___ the show.", "after", ["then", "therefore", "next"]), ("Nobody talked ___ the assembly.", "during", ["then", "so", "therefore"]),
       ("___, Goldilocks fell asleep in the little bed.", "Finally", ["During", "Because of", "Until"]), ("We have lived here ___ 2019.", "since", ["then", "soon", "therefore"]),
       ("The river flooded. ___, the bridge was closed.", "Therefore", ["During", "Until", "Because of"]), ("The owl sleeps ___ the day.", "during", ["then", "so", "next"]),
       ("I was late ___ the traffic.", "because of", ["because", "then", "therefore"]), ("Read the question. ___, write your answer.", "Then", ["During", "Because of", "Until"]),
       ("We go to the seaside ___ August.", "in", ["then", "soon", "therefore"]), ("Wait here ___ lunchtime.", "until", ["then", "therefore", "next"]),
       ("We could not see the stars ___ the clouds.", "because of", ["because", "then", "next"]), ("Peel the potatoes. ___, chop them into cubes.", "Next", ["During", "Because of", "Since"]),
       ("The cat slept ___ the thunderstorm.", "through", ["then", "next", "therefore"]), ("It snowed all night. ___, school was closed.", "Therefore", ["During", "Because of", "Until"]),
       ("We will have a picnic ___ the summer.", "in", ["then", "next", "soon"]), ("Cars must stop ___ the red light.", "at", ["then", "therefore", "next"]),
       ("___, put the lid on the box.", "Finally", ["During", "Because of", "Until"]), ("Go to bed now. You can play again ___.", "tomorrow", ["during", "because of", "until"]),
       ("The match was stopped ___ the storm.", "because of", ["because", "so", "next"]), ("Owls hunt ___ the night.", "during", ["then", "next", "therefore"]),
       ("Fill the kettle. ___, switch it on.", "Then", ["During", "Because of", "Until"]), ("The library is shut ___ Tuesday.", "until", ["then", "next", "therefore"]),
       ("Ice cream melts ___ the heat.", "in", ["then", "next", "therefore"]), ("We ran inside ___ the hailstones.", "because of", ["because", "then", "next"]),
       ("Read the instructions ___ you start.", "before", ["then", "next", "therefore"]), ("The film starts ___ seven o’clock.", "at", ["then", "soon", "therefore"]),
       ("Don’t talk ___ the test.", "during", ["then", "so", "next"]), ("We played outside ___ tea.", "after", ["then", "therefore", "next"]),
       ("I lost my ticket. ___, I could not get on the train.", "Therefore", ["During", "Until", "Because of"]), ("Shh! The baby will be asleep ___.", "soon", ["during", "because of", "since"])]
APM = [("first", "at the start of a list of steps"), ("next", "after that"), ("finally", "at the very end"), ("therefore", "as a result"),
       ("soon", "in a short time"), ("meanwhile", "at the same time"), ("afterwards", "later, after something else"), ("suddenly", "very quickly and without warning"),
       ("yesterday", "on the day before today"), ("tomorrow", "on the day after today"), ("now", "at this moment"), ("then", "after that, or at that time")]


def u_adv_prep(U):
    R = U.R
    CL = ["adverb", "preposition", "conjunction", "noun"]

    def m_class():
        s, k = R.choice(AP3)
        w = s[s.index("[") + 1:s.index("]")]
        s2 = s.replace("[", "<u>").replace("]", "</u>")
        e = {"adverb": "An <b>adverb</b> can stand on its own at the start of a sentence to show time or cause.",
             "preposition": "A <b>preposition</b> is followed by a noun or noun phrase: %s." % s[s.index("]") + 2:].split(",")[0].split(".")[0],
             "conjunction": "A <b>conjunction</b> is followed by a whole clause with its own verb."}[k]
        return item("Is the underlined word an adverb, a preposition or a conjunction?<br>%s" % q(s2), k, [x for x in CL if x != k], e)

    def m_fill():
        s, a, wr = R.choice(APF)
        return item("Which word or words best complete the sentence?<br>%s" % q(s), a, wr, "<i>%s</i> makes sense here. It shows time or cause." % a)

    def m_mean():
        w, m = R.choice(APM)
        o = R.sample([x[0] for x in APM if x[0] != w], 3)
        return item("Which adverb means <b>%s</b>?" % m, w, o, "<i>%s</i> means %s." % (w, m))

    def m_kind():
        k = R.choice(["adverb", "preposition", "conjunction"])
        clean = lambda x: x.replace("[", "").replace("]", "")
        g = R.choice([x for x in AP3 if x[1] == k])
        o = R.sample([x for x in AP3 if x[1] != k], 3)
        return item("Which sentence uses %s <b>%s</b> to show time or cause?" % ("an" if k == "adverb" else "a", k), clean(g[0]), [clean(x[0]) for x in o],
                    "In this sentence, <i>%s</i> is %s %s." % (g[0][g[0].index("[") + 1:g[0].index("]")], "an" if k == "adverb" else "a", k))

    sets = U.sets([
        ("Adverb, preposition or conjunction?", [(m_class, 20)]),
        ("Fill the gap", [(m_fill, 20)]),
        ("Adverbs of time and cause", [(m_mean, 8), (m_kind, 12)]),
        ("More practice", [(m_kind, 12), (m_class, 8)]),
        ("Mixed practice", [(m_fill, 8), (m_kind, 8), (m_class, 4)]),
    ])
    body = lesson(
        "<p>You can show <b>time</b> and <b>cause</b> with different kinds of words.</p>"
        "<ul><li><b>Adverbs</b>: <i>then, next, soon, first, finally, therefore</i> – <i>Next, add the flour.</i></li>"
        "<li><b>Prepositions</b> (followed by a noun): <i>before, after, during, in, because of</i> – <i>during the storm</i></li>"
        "<li><b>Conjunctions</b> (followed by a clause): <i>when, before, after, because</i> – <i>after we had lunch</i></li></ul>"
        "<p>Some words, like <i>after</i>, can be a preposition or a conjunction. Look at what comes next.</p>",
        [("After lunch, we played.", ["After is followed by the noun lunch."], "preposition"),
         ("After we had lunch, we played.", ["After is followed by a clause with the verb had."], "conjunction")],
        ["Writing because the rain instead of because of the rain.", "Thinking after is always a conjunction.", "Forgetting the comma after Next, Then or Finally at the start."])
    faq = [("What is the difference between because and because of?", "<i>Because</i> is followed by a clause (because it rained). <i>Because of</i> is followed by a noun (because of the rain)."),
           ("Is ‘then’ a conjunction?", "No. In Year 3, <i>then</i> is an adverb of time: <i>I ate. Then I played.</i>"),
           ("Why are these words useful?", "They help you write instructions and stories in the right order.")]
    return dict(area="G", std="Express time and cause using adverbs such as then, next, soon and therefore, and prepositions such as before, after, during, in and because of (English Appendix 2, Year 3).",
                title="Adverbs and Prepositions for Time and Cause", short="Adverbs and prepositions",
                meta="Free Year 3 worksheets on adverbs and prepositions for time and cause: then, next, soon, therefore, during, because of. 100 questions with answers.",
                kb="then, next, during, because of", ks="Adverbs (then, next, soon, therefore) and prepositions (before, during, because of) show when and why.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ present perfect
# (base, past, past participle, -s form, -ing form, rest)
PV = [("go", "went", "gone", "goes", "going", "to the shops"), ("eat", "ate", "eaten", "eats", "eating", "all the grapes"),
      ("write", "wrote", "written", "writes", "writing", "a letter to Gran"), ("finish", "finished", "finished", "finishes", "finishing", "the jigsaw"),
      ("paint", "painted", "painted", "paints", "painting", "a picture of a fox"), ("drink", "drank", "drunk", "drinks", "drinking", "a glass of milk"),
      ("make", "made", "made", "makes", "making", "a paper boat"), ("build", "built", "built", "builds", "building", "a tower of bricks"),
      ("swim", "swam", "swum", "swims", "swimming", "across the pool"), ("take", "took", "taken", "takes", "taking", "a photo of the sunset"),
      ("draw", "drew", "drawn", "draws", "drawing", "a map of the island"), ("bake", "baked", "baked", "bakes", "baking", "some scones"),
      ("sing", "sang", "sung", "sings", "singing", "a song for Grandad"), ("plant", "planted", "planted", "plants", "planting", "some sunflower seeds"),
      ("wash", "washed", "washed", "washes", "washing", "the car"), ("ride", "rode", "ridden", "rides", "riding", "a camel"),
      ("throw", "threw", "thrown", "throws", "throwing", "the ball over the fence"), ("tidy", "tidied", "tidied", "tidies", "tidying", "the bedroom")]
PS = [("I", "have", "am", False), ("you", "have", "are", False), ("we", "have", "are", False), ("they", "have", "are", False), ("she", "has", "is", True),
      ("he", "has", "is", True), ("Ruby", "has", "is", True), ("the children", "have", "are", False), ("my dad", "has", "is", True), ("Oscar and Priya", "have", "are", False)]
PT = ["present perfect", "simple past", "simple present", "present progressive"]
PT_E = {"present perfect": "The <b>present perfect</b> uses <i>has</i> or <i>have</i> + the past form of the verb: <i>has gone</i>.",
        "simple past": "The <b>simple past</b> is one verb in the past: <i>went</i>.",
        "simple present": "The <b>simple present</b> tells us what happens now or every day: <i>goes</i>.",
        "present progressive": "The <b>present progressive</b> uses <i>am, is</i> or <i>are</i> + -ing: <i>is going</i>."}


def form(t, s, v):
    if t == "present perfect":
        return "%s %s" % (s[1], v[2])
    if t == "simple past":
        return v[1]
    if t == "simple present":
        return v[3] if s[3] else v[0]
    return "%s %s" % (s[2], v[4])


def u_present_perfect(U):
    R = U.R

    def sent(t, s, v):
        return "%s %s %s." % (cap(s[0]), form(t, s, v), v[5])

    def m_form():
        v, s = R.choice(PV), R.choice(PS)
        good = form("present perfect", s, v)
        other = "have" if s[1] == "has" else "has"
        cand = ["%s %s" % (other, v[2]), "%s %s" % (s[1], v[0]), "%s %s" % (s[1], v[4]), "%s %s" % (s[2], v[4])]
        if v[1] != v[2]:
            cand.append("%s %s" % (s[1], v[1]))
        cand = [c for c in dict.fromkeys(cand) if c != good]
        return item("Complete the sentence in the <b>present perfect</b>.<br>%s" % q("%s ___ %s. (%s)" % (cap(s[0]), v[5], v[0])), good, R.sample(cand, 3), PT_E["present perfect"])

    def m_which():
        v, s = R.choice(PV), R.choice(PS)
        return item("Which sentence is in the <b>present perfect</b>?", sent("present perfect", s, v), [sent(t, s, v) for t in PT[1:]], PT_E["present perfect"])

    def m_name():
        v, s = R.choice(PV), R.choice(PS)
        t = R.choice(PT)
        return item("Which tense is this sentence in?<br>%s" % q(sent(t, s, v)), t, [x for x in PT if x != t], PT_E[t])

    def m_aux():
        v, s = R.choice(PV), R.choice(PS)
        return item("Which word completes the sentence?<br>%s" % q("%s ___ %s %s." % (cap(s[0]), v[2], v[5])), s[1],
                    ["have" if s[1] == "has" else "has", s[2], "had been"],
                    "Use <i>has</i> with he, she, it or one person. Use <i>have</i> with I, you, we, they or more than one.")

    sets = U.sets([
        ("Make the present perfect", [(m_form, 20)]),
        ("has or have?", [(m_aux, 20)]),
        ("Which sentence?", [(m_which, 20)]),
        ("Name the tense", [(m_name, 20)]),
        ("Mixed practice", [(m_form, 5), (m_aux, 5), (m_which, 5), (m_name, 5)]),
    ])
    body = lesson(
        "<p>The <b>present perfect</b> uses <b>has</b> or <b>have</b> + a past form of the verb. It tells us about something that happened in the past "
        "but still matters now.</p>"
        "<ul><li><i>He <b>has gone</b> out to play.</i> (He is still out.)</li><li><i>He <b>went</b> out to play.</i> (simple past – a finished time)</li></ul>"
        "<p>Use <b>has</b> with he, she, it or one person. Use <b>have</b> with I, you, we and they.</p>"
        "<p>Some verbs change: go → <b>gone</b>, eat → <b>eaten</b>, write → <b>written</b>.</p>",
        [("Ruby ___ (eat) all the grapes.", ["Ruby is one person, so use has.", "The past form of eat after has is eaten."], "Ruby has eaten all the grapes."),
         ("They ___ (finish) the jigsaw.", ["They uses have."], "They have finished the jigsaw.")],
        ["Writing has went instead of has gone.", "Using has with they or we.", "Writing has eat – the verb must change: has eaten."])
    faq = [("When do I use the present perfect?", "When something happened in the past and still matters now: <i>I have lost my key</i> (I still cannot find it)."),
           ("Can I use it with ‘yesterday’?", "No. With a finished time like yesterday, use the simple past: <i>I went yesterday.</i>"),
           ("Why is it gone and not went?", "After has or have, use the past participle: gone, eaten, written.")]
    return dict(area="G", std="Use the present perfect form of verbs instead of the simple past, such as he has gone out to play (English Appendix 2, Year 3).",
                title="The Present Perfect: Has Gone, Have Eaten", short="Present perfect",
                meta="Free Year 3 present perfect worksheets: has or have, has gone not has went, and present perfect or simple past. 100 grammar questions with answers.",
                kb="has or have + past form", ks="He has gone out to play. Use has with one person and have with I, you, we and they. Gone, eaten and written change.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ introducing inverted commas
# (speaker, verb, words with end mark, reported version)
SP3 = [("Amy", "said", "I like strawberries.", "Amy said that she liked strawberries."), ("Ben", "asked", "Can I play?", "Ben asked if he could play."),
       ("Mum", "said", "It is time for bed.", "Mum said that it was time for bed."), ("Kai", "shouted", "Watch out!", "Kai shouted a warning."),
       ("the teacher", "said", "Open your books.", "The teacher told us to open our books."), ("Lily", "asked", "Where is my hat?", "Lily asked where her hat was."),
       ("Grandad", "said", "I love gardening.", "Grandad said that he loved gardening."), ("the girl", "cried", "My balloon has popped!", "The girl cried that her balloon had popped."),
       ("Dad", "asked", "Who wants pancakes?", "Dad asked who wanted pancakes."), ("Zac", "said", "My dog is called Pip.", "Zac said that his dog was called Pip."),
       ("the man", "said", "The museum opens at ten.", "The man said that the museum opened at ten."), ("Isla", "whispered", "I have a secret.", "Isla whispered that she had a secret."),
       ("the bear", "growled", "Who has been eating my porridge?", "The bear growled about his porridge."), ("Noah", "asked", "Is it raining?", "Noah asked if it was raining."),
       ("Gran", "said", "Your cake is ready.", "Gran said that our cake was ready."), ("Maya", "shouted", "I won!", "Maya shouted that she had won."),
       ("the pirate", "said", "The treasure is buried here.", "The pirate said that the treasure was buried there."), ("Leo", "asked", "May I have a drink?", "Leo asked for a drink."),
       ("the robot", "said", "I am ready to help.", "The robot said that it was ready to help."), ("Freya", "said", "I can swim a length.", "Freya said that she could swim a length."),
       ("the wolf", "shouted", "Let me in!", "The wolf shouted at the pigs to let him in."), ("Omar", "asked", "What time is it?", "Omar asked what time it was."),
       ("Aunt Jo", "said", "We are going to the beach.", "Aunt Jo said that we were going to the beach."), ("the troll", "roared", "Who is crossing my bridge?", "The troll roared at the goats."),
       ("Evie", "said", "I have lost a tooth.", "Evie said that she had lost a tooth."), ("Jack", "asked", "Can we go to the park?", "Jack asked if we could go to the park."),
       ("the lifeguard", "shouted", "Stay between the flags!", "The lifeguard told everyone to stay between the flags."), ("Rosa", "said", "My favourite colour is blue.", "Rosa said that her favourite colour was blue.")]


def u_inverted_commas3(U):
    R = U.R

    def good(t):
        return "%s %s, “%s”" % (cap(t[0]), t[1], t[2])

    def m_where():
        t = R.choice(SP3)
        sp, v, w = cap(t[0]), t[1], t[2]
        wr = ["“%s %s, %s”" % (sp, v, w), "%s “%s,” %s" % (sp, v, w), "%s %s, %s”" % (sp, v, w)]
        return item("Which sentence has the inverted commas in the right place?", good(t), wr,
                    "Only the words that are spoken go inside the inverted commas: “%s”" % w)

    def m_spoken():
        t = R.choice(SP3)
        w = t[2]
        core = w[:-1]
        ws = core.split()
        wr = ["%s %s" % (t[0], t[1]), "%s %s" % (t[1], ws[0]), " ".join(ws[:-1]) if len(ws) > 2 else "%s %s %s" % (t[0], t[1], ws[0])]
        if len({x.lower() for x in wr + [core]}) < 4:
            return None
        return item("Which words are spoken?<br>%s" % q(good(t)), core, wr, "The spoken words are inside the inverted commas.")

    def m_direct():
        t = R.choice(SP3)
        o = R.sample([x for x in SP3 if x is not t], 3)
        return item("Which sentence shows the <b>exact words</b> someone said (direct speech)?", good(t), [x[3] for x in o],
                    "Direct speech uses inverted commas around the exact words. The other sentences only tell us about what was said.")

    def m_who():
        t = R.choice(SP3)
        o = R.sample(sorted({x[0] for x in SP3 if x[0] != t[0]}), 3)
        s = "“%s” %s %s." % (t[2][:-1] + ("," if t[2].endswith(".") else t[2][-1]), t[0], t[1])
        return item("Who is speaking?<br>%s" % q(s), t[0], o, "The words outside the inverted commas tell us who is speaking: <i>%s %s</i>." % (t[0], t[1]))

    sets = U.sets([
        ("Where do the inverted commas go?", [(m_where, 20)]),
        ("Which words are spoken?", [(m_spoken, 20)]),
        ("Direct speech or not?", [(m_direct, 20)]),
        ("Who is speaking?", [(m_who, 20)]),
        ("Mixed practice", [(m_where, 5), (m_spoken, 5), (m_direct, 5), (m_who, 5)]),
    ])
    body = lesson(
        "<p><b>Inverted commas</b> (also called speech marks) go around the <b>exact words</b> someone says.</p>"
        "<p><i>Amy said, “I like strawberries.”</i></p>"
        "<ul><li>The opening inverted commas <b>“</b> go before the first spoken word.</li><li>The closing inverted commas <b>”</b> go after the last spoken word and its punctuation.</li>"
        "<li>The words that tell us who spoke (<i>Amy said</i>) stay outside.</li></ul>",
        [("Ben asked, Can I play?", ["The spoken words are Can I play?"], "Ben asked, “Can I play?”"),
         ("Who is speaking? “Watch out!” Kai shouted.", ["Look outside the inverted commas."], "Kai")],
        ["Putting the inverted commas around Amy said as well.", "Forgetting the closing inverted commas.", "Using inverted commas when you only tell what someone said: Amy said that she liked strawberries."])
    faq = [("Are inverted commas the same as speech marks?", "Yes. The national curriculum calls them inverted commas."),
           ("Does the question mark go inside?", "Yes. Punctuation that belongs to the speech goes inside the inverted commas."),
           ("Do I need inverted commas with ‘said that’?", "No. <i>Amy said that she liked strawberries</i> is reported speech, so no inverted commas.")]
    return dict(area="P", std="Use inverted commas to punctuate direct speech (English Appendix 2, Year 3).",
                title="Introducing Inverted Commas", short="Inverted commas",
                meta="Free Year 3 inverted commas worksheets: put speech marks around the spoken words and spot direct speech. 100 punctuation questions with answers.",
                kb="Inverted commas go round spoken words", ks="Amy said, “I like strawberries.” Only the exact spoken words go inside the inverted commas.",
                body=body, faq=faq, sets=sets)


UNITS = [("a-or-an", 1, u_a_or_an), ("word-families", 2, u_word_families), ("conjunctions-for-time-place-and-cause", 3, u_conjunctions3),
         ("adverbs-and-prepositions-for-time-and-cause", 4, u_adv_prep), ("present-perfect", 5, u_present_perfect), ("inverted-commas", 6, u_inverted_commas3)]
