# -*- coding: utf-8 -*-
"""UK English Year 4 – grammar and punctuation (English Appendix 2, Year 4). All sentences written for this site."""
from uk_eng import item, lesson, q, cap


def ul(s, w):
    return s.replace(w, "<u>%s</u>" % w, 1)


# ------------------------------------------------------------ determiners and pronouns
# sentences with exactly one determiner (marked) and no other determiner
DET = [("I borrowed [those] comics from Kai.", "comics Kai borrowed"), ("[Every] pupil brought a packed lunch.", "pupil brought packed lunch"),
       ("We planted [some] sunflowers yesterday.", "planted sunflowers yesterday"), ("Mum found [two] kittens in the shed.", "found kittens shed"),
       ("[My] grandad grows huge leeks.", "grandad grows huge leeks"), ("Pass me [that] spoon, please.", "Pass spoon please"),
       ("[These] apples taste sour.", "apples taste sour"), ("Ellie ate [an] orange at break time.", "Ellie orange break"),
       ("[Our] class won the spelling bee.", "class spelling won"), ("Have you got [any] glue?", "Have glue got"),
       ("[Their] tent blew away in the storm.", "tent blew away storm"), ("I can see [a] heron by the river.", "see heron river"),
       ("[Many] people queued for tickets.", "people queued tickets"), ("[His] bike has a flat tyre.", "bike flat tyre"),
       ("[This] puzzle is very tricky.", "puzzle very tricky"), ("Jamie has [three] goldfish at home.", "Jamie goldfish home"),
       ("[Each] team gets a trophy.", "team gets trophy"), ("We need [more] paint for the mural.", "need paint mural"),
       ("[Her] scarf is bright purple.", "scarf bright purple"), ("[Several] ducks waddled across the path.", "ducks waddled across path"),
       ("Grandma knitted [your] jumper.", "Grandma knitted jumper"), ("[No] dogs are allowed on the beach.", "dogs allowed beach"),
       ("[Both] doors were locked.", "doors were locked"), ("Toby lost [his] watch on Saturday.", "Toby lost watch Saturday"),
       ("[The] castle stands on a hill.", "castle stands hill"), ("[Few] pupils knew the answer.", "pupils knew answer"),
       ("I would like [another] biscuit.", "like biscuit would"), ("[Which] coat is yours?", "coat yours is"),
       ("[Its] wings were shiny and green.", "wings shiny green"), ("[Whose] umbrella is dripping?", "umbrella dripping is"),
       ("Freddie spilt [a] glass of milk.", "Freddie spilt glass milk"), ("[Five] swans swam past.", "swans swam past")]
# (word: a or an) — tricky ones included
A_WORDS = ["unicorn", "uniform", "useful map", "one-way street", "kite", "parrot", "horse", "banana", "yacht", "European city", "huge cake", "university"]
AN_WORDS = ["hour", "honest answer", "orange", "igloo", "elephant", "umbrella", "envelope", "owl", "egg", "insect", "eel", "arrow"]
# (owner phrase, possessive pronoun, wrongs)
POSS = [("me", "mine", ["my", "me", "mines"]), ("you", "yours", ["your", "you’re", "your’s"]), ("Tom", "his", ["he", "him", "he’s"]),
        ("Ava", "hers", ["her", "her’s", "she"]), ("us", "ours", ["our", "our’s", "us"]), ("the twins", "theirs", ["their", "there’s", "their’s"])]
THINGS = ["blue pencil case", "red scooter", "football", "umbrella", "packed lunch", "library book", "skipping rope", "kite", "lunchbox", "torch",
          "recorder", "paintbrush", "water bottle", "sticker book", "bobble hat"]
# determiner or pronoun?
DP = [("[This] is my favourite song.", "pronoun"), ("[This] song is my favourite.", "determiner"), ("[That] was a great goal!", "pronoun"),
      ("[That] goal was great!", "determiner"), ("Can I have [these]?", "pronoun"), ("Can I have [these] crayons?", "determiner"),
      ("[Those] are my wellies.", "pronoun"), ("[Those] wellies are mine.", "determiner"), ("I gave [her] a card.", "pronoun"),
      ("I read [her] card.", "determiner"), ("Mum helped [him] with the jigsaw.", "pronoun"), ("[His] jigsaw has 500 pieces.", "determiner"),
      ("[Some] of the cakes were burnt.", "pronoun"), ("[Some] cakes were burnt.", "determiner"), ("[Many] of the birds flew south.", "pronoun"),
      ("[Many] birds flew south.", "determiner"), ("[Each] of the boxes was heavy.", "pronoun"), ("[Each] box was heavy.", "determiner"),
      ("[All] of us cheered.", "pronoun"), ("[All] pupils cheered.", "determiner"), ("[We] visited the farm.", "pronoun"),
      ("[Our] trip was fun.", "determiner"), ("[They] painted a mural.", "pronoun"), ("[Their] mural is colourful.", "determiner"),
      ("Have you seen [it]?", "pronoun"), ("[Its] tail is fluffy.", "determiner"), ("[Neither] of the paths was safe.", "pronoun"),
      ("[Neither] path was safe.", "determiner"), ("[Mine] is the green one.", "pronoun"), ("[My] coat is the green one.", "determiner")]
# pronoun to replace underlined words: (sentence, words, pronoun, wrongs)
REPL = [("Sam and I went to the park.", "Sam and I", "We", ["Us", "They", "Them"]), ("The teacher thanked Mia and Leo.", "Mia and Leo", "them", ["they", "their", "us"]),
        ("My sister loves rock pools.", "My sister", "She", ["Her", "Hers", "They"]), ("Dad drove Ben to football.", "Ben", "him", ["he", "his", "them"]),
        ("The children sang a song.", "The children", "They", ["Them", "Their", "It"]), ("Please give the parcel to Mrs Shah.", "Mrs Shah", "her", ["she", "hers", "them"]),
        ("The puppy chewed my slipper.", "my slipper", "it", ["them", "its", "her"]), ("Ollie and I built a den.", "Ollie and I", "We", ["Us", "Our", "They"]),
        ("The coach called Priya and me.", "Priya and me", "us", ["we", "our", "them"]), ("Grandpa fixed the gate.", "Grandpa", "He", ["Him", "His", "It"]),
        ("We watched the fireworks.", "the fireworks", "them", ["it", "they", "their"]), ("The bees buzzed round the hive.", "The bees", "They", ["Them", "It", "Their"]),
        ("Aunt Rosa phoned Dad.", "Aunt Rosa", "She", ["Her", "He", "Hers"]), ("Ruby hugged her brother.", "her brother", "him", ["he", "his", "them"]),
        ("The robot tidied the room.", "The robot", "It", ["He", "Its", "Them"]), ("Lily showed the map to Josh and Amir.", "Josh and Amir", "them", ["they", "us", "him"]),
        ("My friends and I made pancakes.", "My friends and I", "We", ["Us", "They", "Our"]), ("The farmer milked the cows.", "the cows", "them", ["they", "it", "him"]),
        ("Mr Okafor marked the tests.", "Mr Okafor", "He", ["Him", "She", "His"]), ("The waves knocked over Ella.", "Ella", "her", ["she", "hers", "it"])]


def u_det_pron(U):
    R = U.R
    DS = []
    for s, other in DET:
        d = s[s.index("[") + 1:s.index("]")]
        DS.append((s.replace("[", "<u>").replace("]", "</u>"), s.replace("[", "").replace("]", ""), d, other.split()))

    def m_det():
        s, plain, d, other = R.choice(DS)
        return item("Which of these words is a <b>determiner</b>?<br>%s" % q(plain), d, R.sample(other, 3),
                    "<i>%s</i> is a determiner. It comes before a noun and tells us which one or how many." % d)

    def art(w, an):
        return ("an " if an else "a ") + w

    def m_aan():
        a = R.choice(A_WORDS)
        b = R.choice(AN_WORDS)
        if R.random() < 0.5:
            x, y, gx, gy = a, b, False, True
        else:
            x, y, gx, gy = b, a, True, False
        good = "In the box there was %s and %s." % (art(x, gx), art(y, gy))
        wr = ["In the box there was %s and %s." % (art(x, not gx), art(y, gy)), "In the box there was %s and %s." % (art(x, gx), art(y, not gy)),
              "In the box there was %s and %s." % (art(x, not gx), art(y, not gy))]
        return item("Which sentence uses <b>a</b> and <b>an</b> correctly?", good, wr,
                    "Use <i>an</i> before a vowel sound (an hour, an owl) and <i>a</i> before a consonant sound (a unicorn, a yacht).")

    def m_poss():
        o, p, wr = R.choice(POSS)
        t = R.choice(THINGS)
        return item("Which word completes the sentence?<br>%s" % q("That %s belongs to %s. It is ___." % (t, o)), p, wr,
                    "<i>%s</i> is a possessive pronoun. It stands on its own and never has an apostrophe." % p)

    def m_class():
        s, k = R.choice(DP)
        w = s[s.index("[") + 1:s.index("]")]
        s2 = s.replace("[", "<u>").replace("]", "</u>")
        e = ("Here <i>%s</i> comes before a noun, so it is a determiner." % w) if k == "determiner" else ("Here <i>%s</i> stands in place of a noun, so it is a pronoun." % w)
        return item("Is the underlined word a determiner or a pronoun?<br>%s" % q(s2), k, [x for x in ["determiner", "pronoun", "noun", "adverb"] if x != k], e)

    def m_repl():
        s, w, p, wr = R.choice(REPL)
        return item("Which pronoun could replace the underlined words?<br>%s" % q(ul(s, w)), p, wr,
                    "<i>%s</i> can replace <i>%s</i>: %s" % (p, w, cap(s.replace(w, p, 1)) if s.startswith(w) else s.replace(w, p, 1)))

    sets = U.sets([
        ("Find the determiner", [(m_det, 20)]),
        ("a or an?", [(m_aan, 20)]),
        ("Possessive pronouns", [(m_poss, 20)]),
        ("Determiner or pronoun?", [(m_class, 20)]),
        ("Choose the pronoun", [(m_repl, 12), (m_det, 4), (m_poss, 4)]),
    ])
    body = lesson(
        "<p>A <b>determiner</b> comes before a noun and tells us which one or how many: <i>the, a, an, this, those, my, their, some, every, three</i>.</p>"
        "<p>A <b>pronoun</b> stands in place of a noun: <i>he, she, it, we, they, him, her, them</i>.</p>"
        "<p>A <b>possessive pronoun</b> shows who owns something and stands on its own: <i>mine, yours, his, hers, ours, theirs</i>.</p>"
        "<p>Some words can be both. <i>This</i> song (determiner) – <i>This</i> is my song (pronoun).</p>",
        [("Those wellies are mine.", ["Those comes before the noun wellies.", "mine stands on its own."], "Those = determiner, mine = possessive pronoun"),
         ("___ owl hooted. (a / an)", ["owl begins with a vowel sound."], "An owl hooted.")],
        ["Writing her’s or their’s – possessive pronouns never have an apostrophe.", "Writing a hour – hour begins with a vowel sound, so it is an hour.",
         "Thinking this is always a determiner – if no noun follows, it is a pronoun."])
    faq = [("Is ‘my’ a pronoun or a determiner?", "In the national curriculum, <i>my, your, his, her, our, their</i> before a noun are possessive determiners."),
           ("Why is it ‘a unicorn’ but ‘an umbrella’?", "Unicorn starts with a ‘y’ sound, which is a consonant sound. Umbrella starts with a vowel sound."),
           ("Do numbers count as determiners?", "Yes. In <i>three goats</i>, <i>three</i> is a determiner.")]
    return dict(area="G", std="Use determiners and pronouns correctly, including a or an and possessive pronouns (English Appendix 2, Year 4).",
                title="Determiners and Pronouns", short="Determiners and pronouns",
                meta="Free Year 4 determiners and pronouns worksheets: a or an, possessive pronouns and determiner or pronoun. 100 SPaG questions with answers.",
                kb="Determiners point to a noun", ks="A determiner comes before a noun (those wellies). A pronoun stands in place of a noun (those are mine).",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ expanded noun phrases
# (det, adjectives, noun modifier or "", head noun, preposition phrase)
NP = [("the", ["tall"], "oak", "tree", "in the park"), ("a", ["rusty"], "garden", "gate", "with a broken latch"), ("the", ["fluffy"], "", "kitten", "under the table"),
      ("an", ["old"], "leather", "boot", "by the back door"), ("the", ["noisy"], "school", "bus", "at the corner"), ("a", ["tiny"], "", "mouse", "with pink ears"),
      ("the", ["huge"], "stone", "castle", "on the hill"), ("a", ["shiny"], "", "coin", "in my pocket"), ("the", ["grumpy"], "", "giant", "with a long beard"),
      ("a", ["cosy"], "", "cabin", "beside the lake"), ("the", ["muddy"], "football", "boots", "near the radiator"), ("a", ["bright"], "", "lantern", "on the windowsill"),
      ("the", ["sleepy"], "", "dragon", "inside the cave"), ("a", ["delicious"], "birthday", "cake", "with ten candles"), ("the", ["busy"], "", "market", "in the town square"),
      ("a", ["frightened"], "", "rabbit", "behind the hedge"), ("the", ["ancient"], "", "map", "in the dusty attic"), ("an", ["empty"], "glass", "jar", "on the shelf"),
      ("the", ["clever"], "", "fox", "with a bushy tail"), ("a", ["cold"], "winter", "morning", "in December"), ("the", ["smelly"], "", "socks", "under my bed"),
      ("a", ["brave"], "", "knight", "on a white horse"), ("the", ["sparkling"], "", "river", "through the valley"), ("an", ["enormous"], "", "spider", "in the bath"),
      ("the", ["crooked"], "", "chimney", "on the cottage roof"), ("a", ["friendly"], "farm", "dog", "from the village"), ("the", ["bumpy"], "country", "lane", "to the village"),
      ("a", ["new"], "", "bike", "with a basket"), ("the", ["quiet"], "", "girl", "in the front row"), ("a", ["sticky"], "jam", "sandwich", "for my lunch"),
      ("the", ["gloomy"], "", "forest", "beyond the bridge"), ("a", ["striped"], "beach", "towel", "on the sand"), ("the", ["wobbly"], "", "tooth", "at the front"),
      ("the", ["golden"], "", "leaves", "on the path"), ("a", ["red"], "brick", "wall", "around the garden"), ("the", ["hungry"], "", "seagulls", "above the harbour")]
NOT_NP = ["ran across the field", "very quickly indeed", "under the old bridge", "the dog barked loudly", "jumped over the fence", "after lunch", "slowly and carefully",
          "because it was raining", "was very hungry", "in the morning", "sang beautifully", "she laughed", "beside the lake", "when the bell rang"]


def phrase(t):
    d, adj, mod, h, pp = t
    return " ".join([d] + adj + ([mod] if mod else []) + [h, pp])


def u_noun_phrases(U):
    R = U.R
    WITHMOD = [t for t in NP if t[2]]

    def m_best():
        t = R.choice(NP)
        return item("Which of these is an <b>expanded noun phrase</b>?", phrase(t), R.sample(NOT_NP, 3),
                    "<i>%s</i> is built around the noun <i>%s</i>, with words added before and after it." % (phrase(t), t[3]))

    def m_head():
        t = R.choice(NP)
        wr = [t[1][0], t[4].split()[-1]] + ([t[2]] if t[2] else [t[4].split()[0]])
        return item("Which word is the <b>main noun</b> in this noun phrase?<br>%s" % q(phrase(t)), t[3], wr,
                    "Everything in the phrase tells us more about the <i>%s</i>." % t[3])

    def m_adj():
        t = R.choice(NP)
        wr = [t[0], t[3], t[4].split()[0]]
        return item("Which word is an <b>adjective</b> in this noun phrase?<br>%s" % q(phrase(t)), t[1][0], wr,
                    "<i>%s</i> is an adjective. It describes the %s." % (t[1][0], t[3]))

    def m_mod():
        t = R.choice(WITHMOD)
        wr = [t[0], t[1][0], t[3]]
        return item("Which word is a <b>noun used to describe</b> the main noun?<br>%s" % q(phrase(t)), t[2], wr,
                    "<i>%s</i> is usually a noun, but here it tells us what kind of %s it is." % (t[2], t[3]))

    def m_prep():
        t = R.choice(NP)
        pw = t[4].split()
        wr = [" ".join([t[0]] + t[1]), " ".join(pw[1:]), "%s %s" % (t[3], pw[0])]
        return item("Which words are the <b>preposition phrase</b> in this noun phrase?<br>%s" % q(phrase(t)), t[4], wr,
                    "<i>%s</i> begins with the preposition <i>%s</i> and tells us more about the %s." % (t[4], pw[0], t[3]))

    sets = U.sets([
        ("Spot the expanded noun phrase", [(m_best, 20)]),
        ("Find the main noun", [(m_head, 20)]),
        ("Adjectives and noun modifiers", [(m_adj, 12), (m_mod, 8)]),
        ("Preposition phrases", [(m_prep, 20)]),
        ("Mixed practice", [(m_head, 6), (m_prep, 6), (m_adj, 6), (m_mod, 2)]),
    ])
    body = lesson(
        "<p>A <b>noun phrase</b> is a group of words built around a noun. You can <b>expand</b> it to give more detail.</p>"
        "<ul><li>add an <b>adjective</b>: <i>the <b>tall</b> tree</i></li><li>add a <b>noun</b> that describes it: <i>the tall <b>oak</b> tree</i></li>"
        "<li>add a <b>preposition phrase</b>: <i>the tall oak tree <b>in the park</b></i></li></ul>"
        "<p>The main noun (here <i>tree</i>) is the word the whole phrase is about.</p>",
        [("a gate → expand it", ["Add an adjective: rusty.", "Add a noun: garden.", "Add a preposition phrase: with a broken latch."], "a rusty garden gate with a broken latch"),
         ("the muddy football boots near the radiator", ["Ask: what is the phrase about?"], "main noun: boots")],
        ["Choosing the last word as the main noun – in ‘the map in the attic’ the main noun is map.",
         "Thinking a phrase with a verb (ran across the field) is a noun phrase.", "Missing that a noun such as ‘oak’ can describe another noun."])
    faq = [("What is an expanded noun phrase?", "A noun with extra words that describe it, such as adjectives, nouns and preposition phrases."),
           ("Is ‘in the park’ a noun phrase?", "On its own it is a preposition phrase. It can be part of a longer noun phrase: the tree in the park."),
           ("Why use expanded noun phrases?", "They give the reader a clear picture in fewer words.")]
    return dict(area="G", std="Expand noun phrases by adding adjectives, nouns and preposition phrases (English Appendix 2, Year 4).",
                title="Expanded Noun Phrases", short="Expanded noun phrases",
                meta="Free Year 4 expanded noun phrase worksheets: find the main noun, adjectives, noun modifiers and preposition phrases. 100 SPaG questions with answers.",
                kb="Build detail around one noun", ks="Add an adjective, a noun or a preposition phrase: the tall oak tree in the park. The main noun is tree.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ fronted adverbials and commas
# (fronted adverbial, type, main clause (mid-sentence form))
FA4 = [("Before breakfast", "when", "Mia fed the chickens"), ("Later that day", "when", "the rain finally stopped"), ("Last summer", "when", "we camped in Wales"),
       ("In a flash", "how", "the cat leapt onto the wall"), ("With great care", "how", "Noah carried the eggs"), ("As quietly as possible", "how", "we tiptoed upstairs"),
       ("Without warning", "how", "the lights went out"), ("Under the bridge", "where", "a troll was waiting"), ("At the bottom of the garden", "where", "Grandad keeps his bees"),
       ("Across the road", "where", "a new café has opened"), ("Deep in the forest", "where", "an owl hooted"), ("Every Tuesday", "how often", "Leo goes swimming"),
       ("Once a year", "how often", "the fair comes to town"), ("Twice a week", "how often", "we have PE"), ("Now and then", "how often", "Mum bakes bread"),
       ("After the match", "when", "the players shook hands"), ("On Saturday morning", "when", "Ruby visited her cousins"), ("At midnight", "when", "the clock struck twelve"),
       ("In the library", "where", "everyone spoke in whispers"), ("On the top shelf", "where", "Dad hides the biscuits"), ("Behind the curtain", "where", "the actors waited nervously"),
       ("With a loud crash", "how", "the shelf collapsed"), ("In silence", "how", "the class read their books"), ("As fast as lightning", "how", "the hare sprinted away"),
       ("Every morning", "how often", "the postman whistles"), ("Most weekends", "how often", "we walk the dog by the canal"), ("Every so often", "how often", "a train rattles past"),
       ("During the night", "when", "snow covered the village"), ("At the end of the lesson", "when", "Miss Kaur read us a story"), ("Beside the pond", "where", "a heron stood still"),
       ("Near the harbour", "where", "fishermen mended their nets"), ("Without a sound", "how", "the fox slipped away")]
FA_E4 = "A fronted adverbial comes at the start of a sentence. Put a comma straight after it."


def u_fronted4(U):
    R = U.R

    def full(t):
        return "%s, %s." % (t[0], t[2])

    def m_comma():
        a, k, c = R.choice(FA4)
        aw, cw = a.split(), c.split()
        wr = ["%s %s." % (a, c), "%s, %s %s." % (aw[0], " ".join(aw[1:]), c), "%s %s, %s." % (a, cw[0], " ".join(cw[1:]))]
        return item("Which sentence has the comma in the right place?", full((a, k, c)), wr, FA_E4)

    def m_find():
        a, k, c = R.choice(FA4)
        aw, cw = a.split(), c.split()
        wr = [c, aw[0], " ".join(cw[-2:])]
        if len({x.lower() for x in wr + [a]}) < 4:
            return None
        return item("Which words are the <b>fronted adverbial</b>?<br>%s" % q(full((a, k, c))), a, wr,
                    "<i>%s</i> comes before the main clause and tells us %s." % (a, k))

    def m_type():
        a, k, c = R.choice(FA4)
        opts = ["when", "where", "how", "how often"]
        return item("What does the fronted adverbial tell us?<br>%s" % q(full((a, k, c))), "It tells us %s." % k,
                    ["It tells us %s." % o for o in opts if o != k], "<i>%s</i> answers the question <i>%s?</i>" % (a, cap(k)))

    def m_move():
        a, k, c = R.choice(FA4)
        cw = c.split()
        start = "%s %s." % (cap(c), a[0].lower() + a[1:])
        good = full((a, k, c))
        wr = ["%s %s." % (a, c), "%s %s, %s." % (a, cw[0], " ".join(cw[1:])),
              "%s, %s." % (cap(c), a[0].lower() + a[1:])]
        if len({x.lower() for x in wr + [good]}) < 4:
            return None
        return item("Move the adverbial to the front. Which sentence is correct?<br>%s" % q(start), good, wr, FA_E4)

    sets = U.sets([
        ("Put in the comma", [(m_comma, 20)]),
        ("Find the fronted adverbial", [(m_find, 20)]),
        ("When, where, how or how often?", [(m_type, 20)]),
        ("Move it to the front", [(m_move, 20)]),
        ("Mixed practice", [(m_comma, 5), (m_find, 5), (m_type, 5), (m_move, 5)]),
    ])
    body = lesson(
        "<p>An <b>adverbial</b> is a word or group of words that tells us <b>when</b>, <b>where</b>, <b>how</b> or <b>how often</b> something happens.</p>"
        "<p>When the adverbial comes at the start of the sentence it is called a <b>fronted adverbial</b>. Put a <b>comma</b> after it.</p>"
        "<ul><li><i>Before breakfast, Mia fed the chickens.</i> (when)</li><li><i>Under the bridge, a troll was waiting.</i> (where)</li>"
        "<li><i>With great care, Noah carried the eggs.</i> (how)</li></ul>",
        [("We have PE twice a week.", ["Move ‘twice a week’ to the front.", "Add a comma after it."], "Twice a week, we have PE."),
         ("Deep in the forest an owl hooted.", ["The adverbial is ‘Deep in the forest’."], "Deep in the forest, an owl hooted.")],
        ["Forgetting the comma after the fronted adverbial.", "Putting the comma in the middle of the adverbial.", "Starting the main clause with a capital letter after the comma."])
    faq = [("Is a fronted adverbial always more than one word?", "No. <i>Suddenly,</i> and <i>Yesterday,</i> are one-word fronted adverbials."),
           ("Why do we need the comma?", "It shows the reader where the adverbial ends and the main clause begins."),
           ("Can the adverbial go at the end instead?", "Yes. At the end of the sentence you usually do not need a comma.")]
    return dict(area="P", std="Use fronted adverbials and put a comma after them (English Appendix 2, Year 4).",
                title="Fronted Adverbials and Commas", short="Fronted adverbials",
                meta="Free Year 4 fronted adverbial worksheets: comma after a fronted adverbial, when, where, how and how often. 100 SPaG questions with answers.",
                kb="Fronted adverbial, then a comma", ks="An adverbial at the start of a sentence tells when, where, how or how often. Put a comma after it.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ Standard English verb forms
# (sentence with ___, standard, [local spoken forms – first is one word used for m_fix])
STD4 = [("We ___ late for the bus this morning.", "were", ["was", "is", "be"]), ("I ___ my homework before tea last night.", "did", ["done", "do", "doed"]),
        ("They ___ a shooting star last night.", "saw", ["seen", "see", "seed"]), ("My cousins ___ round last Sunday.", "came", ["come", "comed", "coming"]),
        ("She ___ to the dentist yesterday.", "went", ["gone", "goed", "go"]), ("Have you ___ your thank-you letters?", "written", ["wrote", "writed", "write"]),
        ("You ___ really kind to help me.", "were", ["was", "is", "been"]), ("I have ___ my lunch already.", "eaten", ["ate", "eated", "eat"]),
        ("He ___ his knee in the playground yesterday.", "hurt", ["hurted", "hurten", "hurting"]), ("We have ___ this film before.", "seen", ["saw", "see", "seed"]),
        ("The twins ___ the race on sports day last year.", "won", ["winned", "win", "wins"]), ("I ___ my water bottle at school yesterday.", "left", ["leaved", "leave", "lefted"]),
        ("Last night Dad ___ us a story.", "read", ["readed", "readen", "reading"]), ("Who ___ the window?", "broke", ["breaked", "broken", "brokened"]),
        ("The bell has ___.", "rung", ["rang", "ringed", "ring"]), ("I ___ my best at the audition.", "did", ["done", "doed", "does"]),
        ("They ___ playing football all afternoon.", "were", ["was", "is", "be"]), ("Our team has ___ every match.", "lost", ["losed", "lose", "loosed"]),
        ("We ___ singing carols in the hall.", "were", ["was", "is", "been"]), ("Mum has ___ to work.", "gone", ["went", "goed", "go"]),
        ("I ___ the answer to that question.", "knew", ["knowed", "know’d", "knowing"]), ("She has ___ a new swimming badge.", "got", ["gotted", "getted", "get"]),
        ("They ___ the bus home yesterday.", "caught", ["catched", "catch", "caughted"]), ("I ___ Grandma a card last week.", "sent", ["sended", "send", "sents"]),
        ("We ___ sandcastles all morning yesterday.", "built", ["builded", "build", "builted"]), ("The cat has ___ all its food.", "eaten", ["ate", "eated", "eats"]),
        ("Ben ___ a picture of a dragon.", "drew", ["drawed", "drawn", "draw"]), ("The pond has ___ over.", "frozen", ["froze", "freezed", "frozed"]),
        ("I ___ in the school choir last year.", "sang", ["sung", "singed", "sing"]), ("You should ___ asked first.", "have", ["of", "off", "had"]),
        ("We could ___ walked to school.", "have", ["of", "off", "had"]), ("I haven’t got ___ sweets left.", "any", ["no", "none", "nothing"]),
        ("There isn’t ___ milk in the fridge.", "any", ["no", "none", "nothing"]), ("Can I borrow ___ crayons?", "those", ["them", "they", "this"]),
        ("Look at ___ clouds!", "those", ["them", "they", "this"]), ("I ___ my coat on the bus yesterday.", "forgot", ["forgotted", "forget", "forgetted"]),
        ("He ___ the ball over the fence.", "threw", ["throwed", "thrown", "throw"]), ("We ___ to the museum on Friday.", "went", ["gone", "goed", "wented"]),
        ("They ___ very excited about the trip.", "were", ["was", "is", "be"]), ("I have ___ my bike to school.", "ridden", ["rode", "rided", "ride"]),
        ("She ___ her homework neatly.", "did", ["done", "doed", "dun"]), ("The children have ___ their lunch.", "eaten", ["ate", "eated", "eat"]),
        ("Yesterday we ___ all the way home.", "ran", ["run", "runned", "runs"]), ("Has anyone ___ my rubber?", "seen", ["saw", "see", "seed"])]
STD_E4 = "Standard English is used in formal writing. The verb must agree with its subject and use the correct past form."


def u_standard4(U):
    R = U.R

    def m_fill():
        s, g, wr = R.choice(STD4)
        return item("Which word makes this sentence Standard English?<br>%s" % q(s), g, wr, STD_E4 + " The correct word is <i>%s</i>." % g)

    def m_which():
        s, g, wr = R.choice(STD4)
        return item("Which sentence is written in <b>Standard English</b>?", s.replace("___", g), [s.replace("___", w) for w in wr],
                    STD_E4 + " The correct word is <i>%s</i>." % g)

    def m_fix():
        s, g, wr = R.choice(STD4)
        bad = wr[0]
        sent = s.replace("___", bad)
        words = [w.strip(".,?!") for w in sent.split()]
        seen, other = set(), []
        for w in words:
            if len(w) >= 3 and w.lower() != bad.lower() and w.lower() not in seen:
                seen.add(w.lower())
                other.append(w)
        if len(other) < 3:
            return None
        return item("Which word is <b>not</b> Standard English?<br>%s" % q(sent), bad, R.sample(other, 3),
                    "<i>%s</i> is a spoken form. In Standard English it should be <i>%s</i>." % (bad, g))

    sets = U.sets([
        ("Choose the correct word", [(m_fill, 20)]),
        ("Which sentence is Standard English?", [(m_which, 20)]),
        ("Spot the non-standard word", [(m_fix, 20)]),
        ("More practice", [(m_fill, 7), (m_which, 7), (m_fix, 6)]),
        ("Mixed practice", [(m_fill, 7), (m_which, 7), (m_fix, 6)]),
    ])
    body = lesson(
        "<p><b>Standard English</b> is the form of English used in formal writing and speech. In conversation, people sometimes use local forms, "
        "but in your writing use the standard form.</p>"
        "<ul><li><i>we were</i> (not we was) – <i>I did</i> (not I done) – <i>I saw</i> (not I seen)</li>"
        "<li><i>I have eaten</i> (not I have ate) – <i>should have</i> (not should of)</li>"
        "<li><i>those books</i> (not them books) – <i>I haven’t got any</i> (not I haven’t got no)</li></ul>",
        [("We was tired after the walk.", ["The subject we needs were."], "We were tired after the walk."),
         ("I seen a fox in the garden.", ["Without have, use the past tense saw."], "I saw a fox in the garden.")],
        ["Using done or seen without have: I done it → I did it.", "Writing should of instead of should have.", "Using two negatives: I haven’t got no pens."])
    faq = [("Is non-standard English wrong?", "It is fine in some conversations, but formal writing and tests expect Standard English."),
           ("When do I use ‘seen’ and when ‘saw’?", "Use <i>saw</i> on its own (I saw). Use <i>seen</i> after have, has or had (I have seen)."),
           ("Why is ‘should of’ wrong?", "It sounds like <i>should’ve</i>, which is short for <i>should have</i>.")]
    return dict(area="G", std="Use Standard English forms for verb inflections instead of local spoken forms, such as we were and I did (English Appendix 2, Year 4).",
                title="Standard English: We Were, I Did, I Saw", short="Standard English verbs",
                meta="Free Year 4 Standard English worksheets: we were not we was, I did not I done, should have not should of. 100 SPaG questions with answers.",
                kb="We were, I did, I saw", ks="In formal writing use Standard English: we were (not we was), I did (not I done), I have seen (not I have saw).",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ plural and possessive -s
# (singular, plural, thing, -ing verb)
OWN4 = [("dog", "dogs", "bowl", "barking"), ("horse", "horses", "saddle", "galloping"), ("player", "players", "boots", "running"),
        ("singer", "singers", "microphone", "singing"), ("bird", "birds", "nest", "singing"), ("baby", "babies", "blanket", "crying"),
        ("fox", "foxes", "den", "hiding"), ("cat", "cats", "basket", "purring"), ("pony", "ponies", "mane", "eating"), ("child", "children", "coat", "laughing"),
        ("man", "men", "hat", "waiting"), ("woman", "women", "bag", "shouting"), ("mouse", "mice", "tail", "squeaking"), ("goose", "geese", "feathers", "honking"),
        ("princess", "princesses", "crown", "dancing"), ("monkey", "monkeys", "banana", "climbing"), ("fairy", "fairies", "wand", "flying"),
        ("tiger", "tigers", "stripes", "sleeping"), ("witch", "witches", "broomstick", "cackling"), ("puppy", "puppies", "lead", "yapping"),
        ("cow", "cows", "bell", "mooing"), ("teacher", "teachers", "desk", "smiling"), ("rabbit", "rabbits", "hutch", "hopping"), ("actor", "actors", "costume", "bowing")]


def ps(s):
    return s + "’s"


def tpl(t):
    if t.endswith("s"):
        return t
    return t + "es" if t.endswith(("ch", "sh", "x")) else t + "s"


def pp(p):
    return p + "’" if p.endswith("s") else p + "’s"


def u_plural_possessive(U):
    R = U.R
    TY = ["plural", "singular possession", "plural possession", "contraction (short form)"]
    TY_E = {"plural": "It means more than one, and nothing belongs to it, so it has no apostrophe.",
            "singular possession": "Something belongs to one owner, so the apostrophe goes before the s.",
            "plural possession": "Something belongs to more than one owner. Plurals ending in s just add an apostrophe; other plurals add ’s.",
            "contraction (short form)": "Here ’s is short for <i>is</i>."}

    def m_type():
        s, p, t, ing = R.choice(OWN4)
        k = R.choice(TY)
        if k == "plural":
            sent = "Look at all the <u>%s</u>!" % p
        elif k == "singular possession":
            sent = "Look at the <u>%s</u> %s." % (ps(s), t)
        elif k == "plural possession":
            sent = "Look at the <u>%s</u> %s." % (pp(p), tpl(t))
        else:
            sent = "Look! The <u>%s</u> %s." % (ps(s), ing)
        return item("What does the underlined word show?<br>%s" % q(sent), k, [x for x in TY if x != k], TY_E[k])

    def forms(s, p):
        c = [ps(s), pp(p), p, s + "’", p + "’s" if p.endswith("s") else p + "s’"]
        return list(dict.fromkeys(c))

    def m_choose():
        s, p, t, ing = R.choice(OWN4)
        one = R.random() < 0.5
        ans = ps(s) if one else pp(p)
        wr = [x for x in forms(s, p) if x != ans]
        R.shuffle(wr)
        tt = t if one else tpl(t)
        vb = "belong" if tt.endswith("s") else "belongs"
        ctx = "the %s that %s to one %s" % (tt, vb, s) if one else "the %s that %s to the %s" % (tt, vb, p)
        return item("Which word completes this?<br>%s" % q("%s = the ___ %s" % (ctx, tt)), ans, wr[:3], TY_E["singular possession" if one else "plural possession"])

    def m_sent():
        s, p, t, ing = R.choice(OWN4)
        n = R.choice(["Three", "Some", "Lots of"])
        bad = [ps(s), p + "’", p + "’s"] if p.endswith("s") else [p + "s", p + "’s", p + "s’"]
        bad = [b for b in bad if b != p]
        bad = list(dict.fromkeys(bad))
        if len(bad) < 3:
            return None
        verb = "were " + ing
        return item("Which sentence is punctuated correctly?", "%s %s %s." % (n, p, verb), ["%s %s %s." % (n, b, verb) for b in bad[:3]],
                    "<i>%s</i> is a plural. Nothing belongs to it, so it does not need an apostrophe." % p)

    sets = U.sets([
        ("Plural or possessive?", [(m_type, 20)]),
        ("One owner or more?", [(m_choose, 20)]),
        ("Plurals without apostrophes", [(m_sent, 15), (m_type, 5)]),
        ("More practice", [(m_choose, 10), (m_type, 10)]),
        ("Mixed practice", [(m_type, 7), (m_choose, 7), (m_sent, 6)]),
    ])
    body = lesson(
        "<p>An <b>-s</b> at the end of a word can mean different things.</p>"
        "<ul><li><b>Plural</b> (more than one): <i>the dogs</i> – no apostrophe.</li>"
        "<li><b>Singular possession</b> (one owner): <i>the dog’s bowl</i> – apostrophe before the s.</li>"
        "<li><b>Plural possession</b> (more than one owner): <i>the dogs’ bowls</i> – apostrophe after the s.</li></ul>"
        "<p>If the plural does not end in s, add <b>’s</b>: <i>the children’s coats</i>, <i>the mice’s tails</i>.</p>",
        [("the bell that belongs to the cows", ["cows is a plural ending in s.", "Add an apostrophe after the s."], "the cows’ bell"),
         ("the coats that belong to the children", ["children does not end in s.", "Add ’s."], "the children’s coats")],
        ["Putting an apostrophe in a plural: three dog’s were barking.", "Writing childrens’ instead of children’s.", "Writing dog’s for more than one dog."])
    faq = [("How do I know if I need an apostrophe?", "Ask: does something belong to it? If not, it is just a plural and needs no apostrophe."),
           ("Where does the apostrophe go for more than one owner?", "After the s: the girls’ names. If the plural has no s, add ’s: the women’s bags."),
           ("What about ‘the dog’s barking’?", "Here ’s is short for <i>is</i>. It is a contraction, not possession.")]
    return dict(area="P", std="Know the difference between plural and possessive -s and use apostrophes for plural possession (English Appendix 2, Year 4).",
                title="Plural and Possessive -s", short="Plural and possessive -s",
                meta="Free Year 4 apostrophe worksheets: plural or possessive -s, the girl’s and the girls’, children’s. 100 SPaG questions with answers.",
                kb="dogs, dog’s, dogs’", ks="Plurals have no apostrophe (the dogs). One owner: the dog’s bowl. More than one owner: the dogs’ bowls.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ direct speech
# (speaker, verb, spoken words, end mark)
SP4 = [("the conductor", "shouted", "Sit down", "!"), ("my brother", "asked", "Where is the remote", "?"), ("the teacher", "said", "Line up by the door", "."),
       ("the lifeguard", "yelled", "Get out of the water", "!"), ("Grandma", "asked", "Would you like some soup", "?"), ("the pilot", "announced", "We will land in ten minutes", "."),
       ("the shopkeeper", "said", "That will be two pounds", "."), ("my sister", "cried", "I’ve found the treasure", "!"), ("the doctor", "asked", "How are you feeling today", "?"),
       ("the referee", "shouted", "That was a foul", "!"), ("the librarian", "whispered", "Please return your books by Friday", "."), ("Dad", "asked", "Who left the tap running", "?"),
       ("the guide", "explained", "This castle is eight hundred years old", "."), ("the baker", "asked", "Do you want white or brown bread", "?"), ("the giant", "roared", "Who is in my house", "?"),
       ("the farmer", "called", "Close the gate behind you", "."), ("the coach", "yelled", "Run faster", "!"), ("my friend", "said", "I will meet you at the park", "."),
       ("the queen", "declared", "Let the feast begin", "!"), ("the bus driver", "asked", "Where are you going", "?"), ("the zookeeper", "warned", "Do not feed the penguins", "."),
       ("Mum", "said", "Your dinner is on the table", "."), ("the captain", "shouted", "Land ahead", "!"), ("the nurse", "asked", "Can you roll up your sleeve", "?"),
       ("the wizard", "muttered", "This spell never works", "."), ("my cousin", "asked", "Have you seen my phone", "?"), ("the firefighter", "shouted", "Everybody out", "!"),
       ("the waiter", "asked", "Are you ready to order", "?"), ("the scientist", "explained", "Plants need light to grow", "."), ("the clown", "laughed", "That was a great trick", "!"),
       ("the policeman", "said", "Please stay behind the line", "."), ("the dragon", "growled", "Leave my gold alone", "!"), ("the vet", "asked", "How old is your rabbit", "?"),
       ("Grandad", "said", "I used to walk five miles to school", "."), ("the head teacher", "announced", "School will close early today", "."), ("the explorer", "gasped", "Look at the size of that footprint", "!")]
SP_E = "Spoken words go inside inverted commas, with the punctuation of the speech inside them too."


def u_speech4(U):
    R = U.R

    def first(t):
        sp, v, w, e = t
        return "%s %s, “%s%s”" % (cap(sp), v, w, e)

    def second(t):
        sp, v, w, e = t
        return "“%s%s” %s %s." % (w, "," if e == "." else e, sp, v)

    def m_a():
        t = R.choice(SP4)
        sp, v, w, e = t
        wr = ["%s %s “%s%s”" % (cap(sp), v, w, e), "%s %s, “%s”%s" % (cap(sp), v, w, e), "“%s %s, %s%s”" % (cap(sp), v, w, e)]
        return item("Which sentence is punctuated correctly?", first(t), wr,
                    "Put a comma after <i>%s %s</i>, then the spoken words and %s inside the inverted commas." % (sp, v, "the end mark"))

    def m_b():
        t = R.choice(SP4)
        sp, v, w, e = t
        mid = "," if e == "." else e
        wr = ["“%s%s” %s %s." % (w, "." if e == "." else ",", sp, v), "“%s”%s %s %s." % (w, mid, sp, v), "“%s%s %s %s.”" % (w, mid, sp, v)]
        e2 = "Inside the inverted commas use a comma instead of a full stop, because the sentence carries on." if e == "." else \
             "Keep the %s inside the inverted commas. The sentence carries on with a small letter." % ("question mark" if e == "?" else "exclamation mark")
        return item("Which sentence is punctuated correctly?", second(t), wr, e2)

    def m_spoken():
        t = R.choice(SP4)
        sp, v, w, e = t
        s = first(t) if R.random() < 0.5 else second(t)
        ws = w.split()
        wr = ["%s %s" % (sp, v), "%s %s" % (v, ws[0]), " ".join(ws[:-1]) if len(ws) > 1 else "%s %s" % (sp, w)]
        if len({x.lower() for x in wr + [w]}) < 4:
            return None
        return item("Which words are actually <b>spoken</b>?<br>%s" % q(s), w, wr, SP_E)

    MARK = {".": "full stop", "!": "exclamation mark", "?": "question mark", ",": "comma"}

    def m_end():
        sp, v, w, e = R.choice(SP4)
        s = "%s %s, “%s___”" % (cap(sp), v, w)
        wr = [".", ",", ":"] if e == "?" else ["?", ",", ":"]
        return item("Which punctuation mark goes in the gap?<br>%s" % q(s), e, wr,
                    "The speech is %s, so it ends with %s %s inside the inverted commas." %
                    ({"?": "a question", "!": "an exclamation", ".": "a statement or a command"}[e], "an" if e == "!" else "a", MARK[e]))

    def m_gap():
        sp, v, w, e = R.choice([t for t in SP4 if t[3] != "!"])
        s = "“%s___” %s %s." % (w, sp, v)
        a = "," if e == "." else e
        wr = [".", "?", ":"] if e == "." else [",", ".", ":"]
        return item("Which punctuation mark goes in the gap?<br>%s" % q(s), a, wr,
                    "The sentence carries on after the speech, so a full stop becomes a comma. A question mark stays inside the inverted commas.")

    sets = U.sets([
        ("Reporting clause first", [(m_a, 20)]),
        ("Spoken words first", [(m_b, 20)]),
        ("Which words are spoken?", [(m_spoken, 20)]),
        ("Fill the gap", [(m_end, 10), (m_gap, 10)]),
        ("Mixed practice", [(m_a, 5), (m_b, 5), (m_spoken, 5), (m_end, 5)]),
    ])
    body = lesson(
        "<p><b>Direct speech</b> shows the exact words someone says. Put the spoken words inside <b>inverted commas</b>.</p>"
        "<ul><li>Reporting clause first: put a <b>comma</b> after it. <i>The conductor shouted, “Sit down!”</i></li>"
        "<li>Spoken words first: the punctuation stays inside. Use a comma instead of a full stop. <i>“Line up by the door,” the teacher said.</i></li>"
        "<li>Question marks and exclamation marks stay as they are: <i>“Where is the remote?” my brother asked.</i></li></ul>",
        [("The farmer called close the gate behind you.", ["Comma after called.", "Capital letter to start the speech.", "Full stop inside the inverted commas."],
          "The farmer called, “Close the gate behind you.”"),
         ("“Run faster” the coach yelled.", ["The speech is an exclamation."], "“Run faster!” the coach yelled.")],
        ["Putting the end mark outside the inverted commas.", "Forgetting the comma after the reporting clause.", "Using a full stop when the sentence carries on: “Hello.” she said."])
    faq = [("What is a reporting clause?", "The part that tells us who spoke and how, such as <i>the teacher said</i>."),
           ("Does the speech start with a capital letter?", "Yes, the first spoken word starts with a capital letter, even in the middle of the sentence."),
           ("Are they called speech marks?", "Yes. The national curriculum calls them inverted commas.")]
    return dict(area="P", std="Use inverted commas and other punctuation to show direct speech, including a comma after the reporting clause (English Appendix 2, Year 4).",
                title="Inverted Commas and Direct Speech", short="Direct speech",
                meta="Free Year 4 direct speech worksheets: inverted commas, comma after the reporting clause and end punctuation inside. 100 SPaG questions with answers.",
                kb="Punctuation inside the inverted commas", ks="The conductor shouted, “Sit down!” – comma after the reporting clause, and the end mark inside the inverted commas.",
                body=body, faq=faq, sets=sets)


UNITS = [("determiners-and-pronouns", 1, u_det_pron), ("expanded-noun-phrases", 2, u_noun_phrases), ("fronted-adverbials-and-commas", 3, u_fronted4),
         ("standard-english-verb-forms", 4, u_standard4), ("plural-and-possessive-s", 5, u_plural_possessive), ("direct-speech", 6, u_speech4)]
