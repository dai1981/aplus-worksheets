# -*- coding: utf-8 -*-
"""UK English Year 6 – punctuation, vocabulary and spelling (English Appendix 1 and 2). All sentences written for this site."""
from uk_eng import item, lesson, q, cap

# ------------------------------------------------------------ colons, semi-colons and dashes
# two closely related main clauses
SEMI = [("It was pouring with rain", "the match was cancelled"), ("Freya loves maths", "her brother prefers art"), ("The shop was closed", "we went home"),
        ("The sun had set", "the stars began to appear"), ("Oliver practised every day", "he won the competition"), ("The cake looked perfect", "it tasted even better"),
        ("Some birds fly south in winter", "others stay all year"), ("The film was long", "nobody wanted it to end"), ("I knocked twice", "nobody answered"),
        ("The river was frozen", "the children skated across it"), ("Dad cooked the dinner", "Mum washed up"), ("The bus was late", "we missed the start of the play"),
        ("The kitten was tiny", "it had a very loud miaow"), ("The path was steep", "the view at the top was worth it"), ("Grace forgot her coat", "she was freezing by lunchtime"),
        ("The library was silent", "everyone was reading"), ("Our team scored first", "the visitors equalised just before half-time"), ("The museum opens at nine", "the café opens at ten"),
        ("Leo is the tallest in the class", "Kai is the fastest"), ("The wind howled all night", "nobody slept"), ("The test was difficult", "most of us finished it"),
        ("The garden was full of weeds", "Grandad spent all weekend pulling them up"), ("Ruby lost her ticket", "the guard let her through anyway"), ("The lights flickered", "then the room went dark")]
# colon: main clause + explanation or list
COLON_EX = [("I knew something was wrong", "the front door was wide open"), ("The reason was simple", "nobody had set an alarm"),
            ("She had one goal", "to finish the marathon"), ("The answer was obvious", "we needed more volunteers"),
            ("Harry was delighted", "he had won first prize"), ("There was only one problem", "the car would not start"),
            ("The plan worked perfectly", "the guards never noticed us"), ("We had a choice to make", "stay and wait, or go for help"),
            ("The garden was ruined", "the storm had flattened every plant"), ("I couldn’t believe my eyes", "a deer stood in our garden"),
            ("The message was clear", "the bridge was no longer safe"), ("Ella had a secret", "she had already read the last chapter"),
            ("The village was silent", "everyone had gone to the fair"), ("We learned one thing that day", "never trust a map drawn by Grandad"),
            ("Something was missing", "the cake had vanished from the table"), ("The coach gave us one instruction", "keep passing the ball"),
            ("The results were surprising", "the smallest plant had grown the most"), ("My dog has a strange habit", "he sleeps in the bath")]
LISTS = [("You will need three things", ["a pencil", "a ruler", "a rubber"]), ("We visited four countries", ["France", "Spain", "Italy", "Greece"]),
         ("The recipe needs these ingredients", ["flour", "butter", "sugar", "eggs"]), ("The zoo has some amazing animals", ["lions", "giraffes", "penguins"]),
         ("Pack the following items", ["a coat", "a packed lunch", "a water bottle"]), ("Three pupils won prizes", ["Amelia", "George", "Zara"]),
         ("The school offers these clubs", ["chess", "football", "choir", "coding"]), ("Bring these to the trip", ["wellies", "a hat", "a snack"]),
         ("The shop sells everything for pets", ["food", "toys", "beds", "leads"]), ("Our garden has three kinds of tree", ["an apple", "a pear", "a plum"])]
SEMI_LIST = [("On our tour we visited", ["Paris, the capital of France", "Rome, the capital of Italy", "Madrid, the capital of Spain"]),
             ("The finalists were", ["Amelia, who sang a ballad", "Theo, who juggled flaming torches", "Isla, who performed a magic trick"]),
             ("For the camp you will need", ["a sleeping bag, preferably warm", "a torch, with spare batteries", "a waterproof coat, in case of rain"]),
             ("The menu offered", ["soup, served with bread", "fish, served with chips", "apple crumble, served with custard"]),
             ("Our team included", ["Kai, the captain", "Ava, the goalkeeper", "Noah, the top scorer"]),
             ("At the museum we saw", ["a mummy, over three thousand years old", "a dinosaur skeleton, as long as a bus", "a gold crown, covered in jewels"]),
             ("The prizes went to", ["Jack, for best poem", "Poppy, for best painting", "Arjun, for best model"]),
             ("We stopped at", ["York, famous for its walls", "Durham, famous for its cathedral", "Edinburgh, famous for its castle"])]
MARK_WHY = {"semi": "to join two closely related main clauses", "colon_ex": "to introduce an explanation of the first clause",
            "colon_list": "to introduce a list", "semi_list": "to separate items in a list that already contain commas"}


def u_colons(U):
    R = U.R

    def m_semi():
        a, b = R.choice(SEMI)
        good = "%s; %s." % (a, b)
        aw = a.split()
        wrong = ["%s, %s." % (a, b), "%s; %s %s." % (" ".join(aw[:2]), " ".join(aw[2:]), b) if len(aw) > 2 else "%s; and %s." % (a, b),
                 "%s; %s %s." % (" ".join(aw[:1]), " ".join(aw[1:]), b)]
        return item("Which sentence uses a <b>semi-colon</b> correctly?", good, wrong,
                    "A semi-colon joins two main clauses that are closely related. Each side must make sense on its own.")

    def m_colon():
        a, b = R.choice(COLON_EX)
        good = "%s: %s." % (a, b)
        aw = a.split()
        wrong = ["%s: %s %s." % (" ".join(aw[:2]), " ".join(aw[2:]), b), "%s %s: %s." % (a, b.split()[0], " ".join(b.split()[1:])), "%s, %s." % (a, b)]
        return item("Which sentence uses a <b>colon</b> correctly?", good, wrong,
                    "A colon comes after a complete main clause and introduces an explanation.")

    def m_list():
        a, xs = R.choice(LISTS)
        lst = ", ".join(xs[:-1]) + " and " + xs[-1]
        verb = a.split()
        good = "%s: %s." % (a, lst)
        w1 = "%s, %s." % (a, lst)
        w2 = "%s: %s." % (" ".join(verb[:-2]), " ".join(verb[-2:]) + " " + lst)
        w3 = "%s %s: %s and %s." % (a, xs[0], ", ".join(xs[1:-1]) if len(xs) > 2 else xs[1], xs[-1]) if len(xs) > 2 else "%s; %s." % (a, lst)
        return item("Which sentence uses a colon correctly to introduce a <b>list</b>?", good, [w1, w2, w3],
                    "The words before the colon must be a complete main clause.")

    def m_slist():
        a, xs = R.choice(SEMI_LIST)
        good = "%s %s; %s; and %s." % (a, xs[0], xs[1], xs[2])
        return item("Which sentence uses <b>semi-colons</b> correctly in a list?", good,
                    ["%s %s, %s, and %s." % (a, xs[0], xs[1], xs[2]), "%s; %s, %s, and %s." % (a, xs[0], xs[1], xs[2]), "%s %s; %s, and; %s." % (a, xs[0], xs[1], xs[2])],
                    MARK_WHY["semi_list"].capitalize() + ": semi-colons make the list clear.")

    def m_why():
        k = R.choice(list(MARK_WHY))
        if k == "semi":
            a, b = R.choice(SEMI)
            s = "%s; %s." % (a, b)
        elif k == "colon_ex":
            a, b = R.choice(COLON_EX)
            s = "%s: %s." % (a, b)
        elif k == "colon_list":
            a, xs = R.choice(LISTS)
            s = "%s: %s and %s." % (a, ", ".join(xs[:-1]), xs[-1])
        else:
            a, xs = R.choice(SEMI_LIST)
            s = "%s %s; %s; and %s." % (a, xs[0], xs[1], xs[2])
        return item("Why is the colon or semi-colon used in this sentence?<br>%s" % q(s), MARK_WHY[k], [MARK_WHY[x] for x in MARK_WHY if x != k], "It is used %s." % MARK_WHY[k])

    def m_dash():
        a, b = R.choice(SEMI + COLON_EX)
        good = "%s – %s." % (a, b)
        aw = a.split()
        return item("Which sentence uses a <b>dash</b> correctly to join two clauses?", good,
                    ["%s – %s %s." % (" ".join(aw[:2]), " ".join(aw[2:]), b), "%s – %s –." % (a, b), "%s %s – %s." % (a, b.split()[0], " ".join(b.split()[1:]))],
                    "A single dash can join two main clauses in less formal writing, like a semi-colon or colon.")

    sets = U.sets([
        ("Semi-colons between clauses", [(m_semi, 20)]),
        ("Colons for explanations", [(m_colon, 10), (m_dash, 10)]),
        ("Colons before lists", [(m_list, 9), (m_slist, 7), (m_dash, 4)]),
        ("Why is it used?", [(m_why, 20)]),
        ("Mixed practice", [(m_why, 10), (m_dash, 6), (m_colon, 4)]),
    ])
    body = lesson(
        "<ul><li><b>Semi-colon (;)</b> joins two main clauses that are closely related: <i>The shop was closed; we went home.</i></li>"
        "<li><b>Colon (:)</b> comes after a complete main clause and introduces an explanation or a list: <i>I knew something was wrong: the door was wide open.</i></li>"
        "<li><b>Semi-colons in a list</b> separate items that already contain commas: <i>Paris, the capital of France; Rome, the capital of Italy; …</i></li>"
        "<li><b>Dash (–)</b> can join two main clauses in more informal writing.</li></ul>",
        [("It was pouring with rain, the match was cancelled.", ["Both parts are main clauses.", "A comma cannot join them (a comma splice)."], "It was pouring with rain; the match was cancelled."),
         ("You will need: a pencil, a ruler and a rubber.", ["You will need is not complete.", "Add words to make a main clause first."], "You will need three things: a pencil, a ruler and a rubber.")],
        ["Joining two main clauses with only a comma.", "Putting a colon after words that are not a complete clause (You will need:).",
         "Using a semi-colon before a word or phrase that cannot stand alone."])
    faq = [("When should I use a semi-colon instead of a full stop?", "When the two clauses are closely linked, such as a contrast or a cause and its result."),
           ("Does the word after a colon need a capital letter?", "No, unless it is a proper noun or the start of a quotation."),
           ("Is a dash the same as a hyphen?", "No. A dash (–) separates parts of a sentence; a hyphen (-) joins words such as well-known.")]
    return dict(area="P", std="Use semi-colons, colons or dashes to mark the boundary between independent clauses; use a colon to introduce a list and semi-colons within lists (English Appendix 2, Year 6).",
                title="Colons, Semi-colons and Dashes", short="Colons and semi-colons",
                meta="Free Year 6 punctuation worksheets on colons, semi-colons and dashes: join main clauses, introduce lists and explanations. 100 SPaG questions with answers.",
                kb="Semi-colon joins; colon introduces", ks="A semi-colon joins two related main clauses. A colon follows a main clause and introduces an explanation or a list.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ parenthesis
PAREN = [("My aunt", "a keen gardener", "grows enormous pumpkins"), ("Mr Patel", "our new headteacher", "plays the trumpet"),
         ("The castle", "built in 1250", "is open to visitors"), ("Our dog", "a lively spaniel", "loves the beach"),
         ("The Thames", "the longest river in England", "flows through London"), ("Ben Nevis", "the highest mountain in Britain", "is in Scotland"),
         ("My cousin", "who is only seven", "can already swim a length"), ("The cake", "still warm from the oven", "smelt delicious"),
         ("The new library", "which opened last month", "has a reading garden"), ("Isla", "the youngest in the team", "scored the winning goal"),
         ("The storm", "the worst for fifty years", "damaged hundreds of homes"), ("Grandad", "aged ninety-two", "still walks every day"),
         ("The Eden Project", "in Cornwall", "has two giant domes"), ("The fox", "its tail held high", "trotted across the road"),
         ("Our teacher", "Miss Green", "loves poetry"), ("The book", "my favourite of the series", "is about a dragon"),
         ("Jupiter", "the largest planet", "has dozens of moons"), ("The museum", "which is free to enter", "is very popular"),
         ("The puppy", "only eight weeks old", "slept all afternoon"), ("Shakespeare", "born in 1564", "wrote many famous plays"),
         ("The cheetah", "the fastest land animal", "can reach 70 miles per hour"), ("My best friend", "who lives next door", "is moving to Wales"),
         ("The orchestra", "nearly a hundred musicians", "played without a mistake"), ("Edinburgh", "the capital of Scotland", "has a famous castle")]
FRONT = [("After lunch", "we went to the park"), ("In the morning", "the birds sang loudly"), ("Without a word", "she left the room"),
         ("Before the race", "the runners stretched"), ("As quickly as possible", "Leo ran home"), ("Later that day", "the storm arrived"),
         ("Under the bridge", "a troll was waiting"), ("With a loud bang", "the balloon burst"), ("Every Saturday", "Grandma bakes bread"),
         ("Despite the rain", "the fair went ahead"), ("Nervously", "Mia opened the envelope"), ("At the end of the street", "there is a bakery"),
         ("During the night", "it snowed heavily"), ("Slowly and carefully", "the surgeon began"), ("Far in the distance", "a wolf howled"),
         ("On Monday morning", "the new pupils arrived"), ("Without warning", "the lights went out"), ("Just before midnight", "the clock stopped"),
         ("Beside the river", "a heron stood still"), ("All of a sudden", "the music stopped"), ("Once upon a time", "a giant lived on the hill"),
         ("At the top of the stairs", "a door creaked open"), ("Every summer", "we camp in Wales"), ("Without hesitating", "Ava dived into the pool")]
AMBIG = [("Let’s eat, Grandma!", "Let’s eat Grandma!", "telling Grandma it is time to eat"),
         ("I love cooking, my family and my dog.", "I love cooking my family and my dog.", "a list of three things I love"),
         ("Most of the time, travellers worry about their luggage.", "Most of the time travellers worry about their luggage.", "travellers worry most of the time"),
         ("After the match, we ate, Harry and Zara.", "After the match we ate Harry and Zara.", "speaking to Harry and Zara"),
         ("Stop, Jack!", "Stop Jack!", "telling Jack to stop"),
         ("We’re going to learn to cut, and paste, kids!", "We’re going to learn to cut and paste kids!", "speaking to the children"),
         ("Can we eat, Mum?", "Can we eat Mum?", "asking Mum if we can eat"),
         ("I’d like to thank my parents, Ava and the coach.", "I’d like to thank my parents Ava and the coach.", "thanking four or more people")]


def u_parenthesis(U):
    R = U.R

    def m_mark(kind):
        def m():
            a, p, b = R.choice(PAREN)
            o, c = {"commas": (", ", ", "), "brackets": (" (", ") "), "dashes": (" – ", " – ")}[kind]
            good = "%s%s%s%s%s." % (a, o, p, c, b)
            pw = p.split()
            wrong = ["%s%s%s %s%s." % (a, o, p, b, ""), "%s %s%s%s%s." % (a, pw[0], o, " ".join(pw[1:]), c + b) if len(pw) > 1 else "%s %s%s%s." % (a, p, c, b),
                     "%s%s%s %s%s%s." % (a, o, p, b.split()[0], c, " ".join(b.split()[1:]))]
            wrong[0] = "%s%s%s %s." % (a, o, p, b) if kind != "brackets" else "%s (%s %s." % (a, p, b)
            return item("Which sentence uses %s correctly for parenthesis?" % {"commas": "commas", "brackets": "brackets", "dashes": "dashes"}[kind], good, wrong,
                        "The extra information (%s) is marked off with a pair of %s." % (p, kind))
        m.__name__ = "m_" + kind
        return m

    def m_which():
        a, p, b = R.choice(PAREN)
        k = R.choice([(", ", ", "), (" (", ") "), (" – ", " – ")])
        s = "%s%s%s%s%s." % (a, k[0], p, k[1], b)
        o = R.sample([a, b, "%s %s" % (a, b.split()[0])], 3)
        return item("Which words are in <b>parenthesis</b>?<br>%s" % q(s), p, o, "Parenthesis is extra information. The sentence still makes sense without it: %s %s." % (a, b))

    def m_front():
        f, m_ = R.choice(FRONT)
        good = "%s, %s." % (f, m_)
        fw = f.split()
        wrong = ["%s %s." % (f, m_), "%s, %s %s." % (fw[0], " ".join(fw[1:]), m_) if len(fw) > 1 else "%s %s, %s." % (f, m_.split()[0], " ".join(m_.split()[1:])),
                 "%s %s, %s." % (f, m_.split()[0], " ".join(m_.split()[1:]))]
        if len(set(x.lower() for x in [good] + wrong)) < 4:
            return None
        return item("Which sentence uses a comma correctly after a <b>fronted adverbial</b>?", good, wrong, "Put a comma after a fronted adverbial: <i>%s,</i>" % f)

    def m_ambig():
        good, bad, mean = R.choice(AMBIG)
        o = R.sample([x[0] for x in AMBIG if x[0] != good], 2)
        return item("Which sentence means <b>%s</b>?" % mean, good, [bad] + o, "Commas change the meaning. %s" % good)

    sets = U.sets([
        ("Commas for parenthesis", [(m_mark("commas"), 20)]),
        ("Brackets and dashes", [(m_mark("brackets"), 10), (m_mark("dashes"), 10)]),
        ("Find the parenthesis", [(m_which, 20)]),
        ("Commas after fronted adverbials", [(m_front, 17), (m_ambig, 3)]),
        ("Commas that change the meaning", [(m_ambig, 3), (m_which, 5), (m_mark("brackets"), 6), (m_mark("dashes"), 6)]),
    ])
    body = lesson(
        "<p><b>Parenthesis</b> is a word or phrase added to a sentence as extra information. Mark it with a pair of:</p>"
        "<ul><li><b>commas:</b> <i>My aunt, a keen gardener, grows pumpkins.</i></li><li><b>brackets:</b> <i>My aunt (a keen gardener) grows pumpkins.</i></li>"
        "<li><b>dashes:</b> <i>My aunt – a keen gardener – grows pumpkins.</i></li></ul>"
        "<p>Test it: take the parenthesis out. The sentence should still make sense.</p>"
        "<p>Also use a comma after a <b>fronted adverbial</b> (<i>After lunch, we went out.</i>) and to make the meaning clear (<i>Let’s eat, Grandma!</i>).</p>",
        [("Ben Nevis the highest mountain in Britain is in Scotland.", ["Extra information: the highest mountain in Britain.", "Mark it on both sides."], "Ben Nevis, the highest mountain in Britain, is in Scotland."),
         ("Before the race the runners stretched.", ["Before the race is a fronted adverbial."], "Before the race, the runners stretched.")],
        ["Using only one comma, bracket or dash.", "Putting the commas in the wrong place, so the sentence no longer makes sense without the parenthesis.",
         "Forgetting the comma after a fronted adverbial."])
    faq = [("Which is best: commas, brackets or dashes?", "All are correct. Brackets and dashes make the extra information stand out more; commas are the most common."),
           ("What is a fronted adverbial?", "A word or phrase at the start of a sentence that tells when, where or how: Later that day, Without a word."),
           ("Can commas change meaning?", "Yes. Let’s eat, Grandma! is very different from Let’s eat Grandma!")]
    return dict(area="P", std="Use brackets, dashes or commas to indicate parenthesis; use commas to clarify meaning or avoid ambiguity; use commas after fronted adverbials (English Appendix 2).",
                title="Parenthesis and Commas", short="Parenthesis and commas",
                meta="Free Year 6 punctuation worksheets: commas, brackets and dashes for parenthesis, commas after fronted adverbials and commas that change meaning. 100 SPaG questions with answers.",
                kb="Extra information needs a pair", ks="Mark parenthesis with a pair of commas, brackets or dashes. Without it, the sentence must still make sense.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ apostrophes
OWN_S = [(o, t) for o in ["girl", "boy", "teacher", "baby", "farmer", "doctor", "king", "pupil", "nurse", "pilot", "chef", "artist"]
         for t in ["coat", "bag", "book", "hat", "scarf", "bike", "umbrella", "lunchbox"]]
OWN_PL = [(o, t) for o in ["girls", "boys", "teachers", "farmers", "doctors", "pupils", "players", "nurses", "pilots", "chefs", "artists", "visitors"]
          for t in ["coats", "bags", "books", "hats", "bikes", "umbrellas", "lunchboxes", "shoes"]]
OWN_IRR = [(o, t) for o in ["children", "women", "men", "people"] for t in ["coats", "bags", "books", "hats", "bikes", "umbrellas"]]
OWN_NAME = [("James", "bike"), ("Chris", "jacket"), ("Tess", "violin"), ("Amelia", "drawing"), ("Mr Jones", "car"), ("Theo", "shoes")]
CONTR = [("do not", "don’t"), ("can not", "can’t"), ("will not", "won’t"), ("they are", "they’re"), ("it is", "it’s"), ("I would", "I’d"),
         ("we have", "we’ve"), ("should not", "shouldn’t"), ("she will", "she’ll"), ("you are", "you’re"), ("who is", "who’s"), ("could have", "could’ve"),
         ("I am", "I’m"), ("they have", "they’ve"), ("he would", "he’d"), ("we are", "we’re"), ("does not", "doesn’t"), ("would not", "wouldn’t"),
         ("there is", "there’s"), ("let us", "let’s"), ("must not", "mustn’t"), ("I will", "I’ll"), ("have not", "haven’t"), ("is not", "isn’t")]
ITS = [("The dog wagged ___ tail.", "its", "it’s"), ("___ raining again.", "It’s", "Its"), ("The company changed ___ name.", "its", "it’s"),
       ("___ time to go home.", "It’s", "Its"), ("The tree lost ___ leaves.", "its", "it’s"), ("I think ___ going to snow.", "it’s", "its"),
       ("The bird fed ___ chicks.", "its", "it’s"), ("___ been a long day.", "It’s", "Its"), ("Every planet has ___ own orbit.", "its", "it’s"),
       ("___ the best film I have seen.", "It’s", "Its"), ("The school celebrated ___ birthday.", "its", "it’s"), ("Do you know if ___ ready?", "it’s", "its"),
       ("The snail carries ___ shell everywhere.", "its", "it’s"), ("___ too cold to swim today.", "It’s", "Its"), ("The team lost ___ first match.", "its", "it’s"),
       ("I think ___ your turn.", "it’s", "its")]
WHOSE = [("___ coat is this?", "Whose", "Who’s"), ("___ coming to the party?", "Who’s", "Whose"), ("___ turn is it next?", "Whose", "Who’s"),
         ("___ been eating my biscuits?", "Who’s", "Whose"), ("I know ___ idea it was.", "whose", "who’s"), ("Tell me ___ going first.", "who’s", "whose"),
         ("___ the new girl in Year 6?", "Who’s", "Whose"), ("The man ___ dog barked apologised.", "whose", "who’s"),
         ("___ left the gate open?", "Who’s", "Whose"), ("___ footprints are these?", "Whose", "Who’s"), ("Find out ___ bag this is.", "whose", "who’s"),
         ("Ask Ben ___ bringing the drinks.", "who’s", "whose")]


def u_apostrophes(U):
    R = U.R

    def m_single():
        o, t = R.choice(OWN_S + OWN_NAME)
        good = "the %s’s %s" % (o, t) if o[0].islower() else "%s’s %s" % (o, t)
        base = good.replace("’s", "")
        wrong = [base.replace(o, o + "s", 1), base.replace(o, o + "s’", 1), base.replace(o, o + "’", 1)]
        if o.endswith("s"):
            wrong[2] = base.replace(o, o + "s’s", 1)
        return item("Which is correct?<br>The %s belonging to %s" % (t, ("the " + o) if o[0].islower() else o), good, wrong,
                    "For one owner, add apostrophe + s: <i>%s</i>." % good)

    def m_plural():
        o, t = R.choice(OWN_PL)
        good = "the %s’ %s" % (o, t)
        stem = o[:-1]
        wrong = ["the %s’s %s" % (stem, t), "the %s’s %s" % (o, t), "the %s %s" % (o, t)]
        return item("Which is correct?<br>The %s belonging to the %s" % (t, o), good, wrong,
                    "For a plural ending in s, put the apostrophe after the s: <i>%s</i>." % good)

    def m_irr():
        o, t = R.choice(OWN_IRR)
        good = "the %s’s %s" % (o, t)
        wrong = ["the %s’ %s" % (o, t), "the %ss’ %s" % (o, t), "the %s %s" % (o, t)]
        return item("Which is correct?<br>The %s belonging to the %s" % (t, o), good, wrong,
                    "%s is a plural that does not end in s, so add apostrophe + s: <i>%s</i>." % (cap(o), good))

    def m_contr():
        full, c = R.choice(CONTR)
        bad = [c.replace("’", ""), c.replace("’", "", 1)[:-1] + "’" + c[-1] if len(c) > 3 else c + "’",
               full.split()[0] + "’" + full.split()[1][:1] if " " in full else c + "s"]
        bad = [b for b in dict.fromkeys(bad) if b.lower() != c.lower()]
        while len(bad) < 3:
            bad.append(c.replace("’", "'’", 1).replace("'", ""))
            bad = [b for b in dict.fromkeys(bad) if b.lower() != c.lower()]
            if len(bad) < 3:
                bad.append(full.replace(" ", "’"))
        return item("What is the contraction of <b>%s</b>?" % full, c, bad[:3], "The apostrophe shows where letters are missed out.")

    def m_its():
        s, a, b = R.choice(ITS + WHOSE)
        extra = {"its": ["its’", "it is"], "It’s": ["Its’", "It"], "it’s": ["its’", "it"], "Its": ["Its’", "It"],
                 "Whose": ["Whos", "Who"], "Who’s": ["Whos", "Who"], "whose": ["whos", "who"], "who’s": ["whos", "who"]}[a]
        wr = [b] + extra
        if a in ("its", "Its"):
            wr = [b, "its’" if a == "its" else "Its’", "it is’s" if a == "its" else "It is’s"]
        return item("Which word completes the sentence?<br>%s" % q(s), a, wr,
                    "<i>it’s</i> = it is or it has; <i>its</i> shows belonging. <i>who’s</i> = who is or who has; <i>whose</i> shows belonging.")

    def m_fix():
        o, t = R.choice(OWN_PL)
        good = "The %s’ %s was tidy." % (o, t) if not t.endswith("s") else "The %s’ %s were tidy." % (o, t)
        v = good.split()[-2]
        wrong = ["The %s %s %s tidy." % (o, t, v), "The %s’s %s %s tidy." % (o, t, v), "The %s %s’ %s tidy." % (o, t, v)]
        return item("Which sentence uses an apostrophe correctly?", good, wrong, "The %s belong to more than one %s, so the apostrophe goes after the s." % (t, o[:-1] if not o.endswith("ies") else o[:-3] + "y"))

    sets = U.sets([
        ("One owner", [(m_single, 20)]),
        ("More than one owner", [(m_plural, 14), (m_irr, 6)]),
        ("Contractions", [(m_contr, 20)]),
        ("It’s or its? Who’s or whose?", [(m_its, 20)]),
        ("Mixed practice", [(m_fix, 8), (m_plural, 6), (m_single, 6)]),
    ])
    body = lesson(
        "<p>Apostrophes have two jobs.</p>"
        "<ul><li><b>Missing letters (contraction):</b> <i>do not → don’t</i>, <i>it is → it’s</i>, <i>will not → won’t</i>.</li>"
        "<li><b>Possession:</b> one owner: <i>the girl’s coat</i>; plural ending in s: <i>the girls’ coats</i>; plural not ending in s: <i>the children’s playground</i>.</li></ul>"
        "<p><b>its</b> (belonging) and <b>whose</b> (belonging) never have an apostrophe. <b>it’s</b> = it is; <b>who’s</b> = who is.</p>",
        [("the stable belonging to the horses", ["horses is plural and ends in s.", "Apostrophe after the s."], "the horses’ stable"),
         ("The dog wagged (its / it’s) tail.", ["Can you say it is tail? No.", "So it shows belonging."], "its")],
        ["Adding an apostrophe to ordinary plurals: <i>apple’s for sale</i> should be <i>apples for sale</i>.", "Writing <i>it’s</i> for belonging.",
         "Putting the apostrophe before the s for a plural owner: <i>the girl’s coats</i> when there are many girls."])
    faq = [("Why is it its and not it’s for belonging?", "Possessive pronouns (his, hers, its, ours, theirs) never take an apostrophe."),
           ("What about names ending in s?", "Both James’s and James’ are seen, but James’s is the usual form for one owner."),
           ("Is won’t short for will not?", "Yes. It is an unusual contraction, but the apostrophe still marks missing letters.")]
    return dict(area="P", std="Use apostrophes to mark where letters are missing in spelling and to mark singular and plural possession (English Appendix 2).",
                title="Apostrophes", short="Apostrophes",
                meta="Free Year 6 apostrophe worksheets: contractions, singular and plural possession, it’s and its, who’s and whose. 100 SPaG questions with answers.",
                kb="Missing letters or belonging", ks="Use an apostrophe for missing letters (don’t) and for possession: the girl’s coat, the girls’ coats, the children’s toys.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ inverted commas
SPEECH = [("Can we go to the beach", "?", "asked", "Ava"), ("I’ve found the treasure", "!", "shouted", "Jack"), ("The bus is late again", ".", "sighed", "Mum"),
          ("Where did you put my keys", "?", "asked", "Dad"), ("Watch out for the ice", "!", "warned", "Grace"), ("I think it will rain later", ".", "said", "Grandma"),
          ("Who wants a biscuit", "?", "asked", "Mrs Khan"), ("We won the match", "!", "cried", "Harry"), ("Please close the door", ".", "said", "the teacher"),
          ("Is this your coat", "?", "asked", "Zara"), ("That was the best day ever", "!", "exclaimed", "Noah"), ("I don’t feel very well", ".", "whispered", "Evie"),
          ("How many pages have you read", "?", "asked", "Leo"), ("Run for it", "!", "yelled", "Oliver"), ("The museum opens at nine", ".", "explained", "the guide"),
          ("Have you seen my cat", "?", "asked", "Mr Brown"), ("This soup is delicious", "!", "said", "Poppy"), ("Let’s meet at the gate", ".", "suggested", "Arjun"),
          ("Why is the sky blue", "?", "wondered", "Isla"), ("Stop that noise", "!", "snapped", "Gran"), ("My tooth is wobbly", ".", "said", "Freya"),
          ("Are we nearly there", "?", "moaned", "Theo"), ("I can see land", "!", "called", "the sailor"), ("The answer is forty-two", ".", "said", "Kai"),
          ("Did anyone see the comet", "?", "asked", "Mrs Lee"), ("What a beautiful sunset", "!", "gasped", "Amelia"), ("I’ll be home by six", ".", "promised", "Dad"),
          ("May I borrow your ruler", "?", "asked", "George"), ("Look at that rainbow", "!", "cried", "Ruby"), ("The tide is coming in", ".", "warned", "the lifeguard"),
          ("Where are the scissors", "?", "asked", "Aisha"), ("Help me lift this", "!", "groaned", "Alfie"), ("I’ve already finished", ".", "said", "Maya"),
          ("When does the film start", "?", "asked", "Ethan"), ("We’re going to be late", "!", "panicked", "Olivia"), ("The kettle has boiled", ".", "called", "Grandad"),
          ("Can I have another go", "?", "begged", "Noah"), ("That’s not fair", "!", "complained", "Evie"), ("It’s my turn to choose", ".", "insisted", "Jack"),
          ("Is it time for lunch", "?", "asked", "Mohammed")]


def u_speech(U):
    R = U.R

    def after(t):
        w, p, v, sp = t
        mark = "," if p == "." else p
        return "“%s%s” %s %s." % (w, mark, v, sp)

    def before(t):
        w, p, v, sp = t
        return "%s %s, “%s%s”" % (cap(sp), v, w, p)

    def m_after():
        t = R.choice(SPEECH)
        w, p, v, sp = t
        good = after(t)
        mark = "," if p == "." else p
        wrong = ["“%s”%s %s %s." % (w, mark, v, sp), "“%s%s %s %s.”" % (w, mark, v, sp), "“%s%s” %s %s." % (w, "." if p != "." else "?", v, sp)]
        return item("Which sentence is punctuated correctly?", good, wrong,
                    "The punctuation at the end of the spoken words goes <b>inside</b> the inverted commas.")

    def m_before():
        t = R.choice(SPEECH)
        w, p, v, sp = t
        good = before(t)
        wrong = ["%s %s “%s%s”" % (cap(sp), v, w, p), "%s %s, “%s”%s" % (cap(sp), v, w, p), "%s %s, “%s%s”" % (cap(sp), v, w[0].lower() + w[1:], p)]
        if len({x.lower() for x in [good] + wrong}) < 4:
            wrong[2] = "%s %s, %s%s" % (cap(sp), v, w, p)
        return item("Which sentence is punctuated correctly?", good, wrong,
                    "When the reporting clause comes first, put a comma before the inverted commas and start the speech with a capital letter.")

    def m_words():
        t = R.choice(SPEECH)
        s = after(t) if R.random() < 0.5 else before(t)
        w = t[0]
        return item("Which words are actually spoken?<br>%s" % q(s), w, ["%s %s" % (t[2], t[3]), cap(t[3]), w.split()[0] + " " + t[2]],
                    "The spoken words are inside the inverted commas.")

    def m_mark():
        t = R.choice(SPEECH)
        w, p, v, sp = t
        gap = "“%s___” %s %s." % (w, v, sp)
        a = "," if p == "." else p
        o = [x for x in [",", "?", "!", "."] if x != a]
        return item("Which punctuation mark should go in the gap?<br>%s" % q(gap), a, o,
                    "A question ends with ?, an exclamation with !, and a statement followed by a reporting clause with a comma.")

    sets = U.sets([
        ("Speech first", [(m_after, 20)]),
        ("Reporting clause first", [(m_before, 20)]),
        ("Which words are spoken?", [(m_words, 20)]),
        ("Choose the punctuation", [(m_mark, 20)]),
        ("Mixed practice", [(m_after, 6), (m_before, 6), (m_mark, 4), (m_words, 4)]),
    ])
    body = lesson(
        "<p><b>Inverted commas</b> (speech marks) go around the words someone actually says.</p>"
        "<ul><li>Speech first: <i>“Can we go to the beach?” asked Ava.</i> The ? goes inside.</li>"
        "<li>A statement followed by a reporting clause ends with a comma, not a full stop: <i>“The bus is late,” sighed Mum.</i></li>"
        "<li>Reporting clause first: <i>Ava asked, “Can we go to the beach?”</i> Comma before the inverted commas; capital letter to start the speech.</li></ul>",
        [("“We won the match” cried Harry.", ["The speech is an exclamation.", "Put ! inside the inverted commas."], "“We won the match!” cried Harry."),
         ("Grandma said “I think it will rain.”", ["The reporting clause comes first.", "Add a comma before the speech."], "Grandma said, “I think it will rain.”")],
        ["Putting the punctuation outside the inverted commas.", "Using a full stop instead of a comma before the reporting clause.",
         "Starting the speech with a lower-case letter."])
    faq = [("Are inverted commas the same as speech marks?", "Yes. The National Curriculum calls them inverted commas."),
           ("Do I start a new line for a new speaker?", "Yes. Start a new paragraph each time a different person speaks."),
           ("Single or double inverted commas?", "Both are used in British books. Stay consistent in one piece of writing.")]
    return dict(area="P", std="Use inverted commas and other punctuation to indicate direct speech (English Appendix 2).",
                title="Inverted Commas and Direct Speech", short="Inverted commas",
                meta="Free Year 6 direct speech worksheets: punctuate speech with inverted commas, commas, question marks and exclamation marks. 100 SPaG questions with answers.",
                kb="Punctuation goes inside the inverted commas", ks="Put inverted commas round the spoken words, with the end punctuation inside and a comma before or after the reporting clause.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ hyphens, ellipsis and bullet points
HYPH = [("man-eating shark", "man eating shark", "a shark that eats people", "a man who is eating shark"),
        ("re-cover the chair", "recover the chair", "put a new cover on the chair", "get the chair back"),
        ("re-sign the contract", "resign the contract", "sign the contract again", "give up the job"),
        ("little-used car", "little used car", "a car that is not used much", "a small car that is second-hand"),
        ("extra-large shirts", "extra large shirts", "shirts that are very big", "more shirts that are large"),
        ("re-press the button", "repress the button", "press the button again", "hold back the button"),
        ("hot-water bottle", "hot water bottle", "a bottle for hot water", "a water bottle that is hot"),
        ("small-business owner", "small business owner", "the owner of a small business", "a business owner who is small"),
        ("twenty-odd people", "twenty odd people", "about twenty people", "twenty strange people"),
        ("re-form the team", "reform the team", "form the team again", "improve the team"),
        ("old-furniture shop", "old furniture shop", "a shop that sells old furniture", "a furniture shop that is old"),
        ("long-legged spiders", "long legged spiders", "spiders with long legs", "legged spiders that are long"),
        ("light-blue car", "light blue car", "a car that is pale blue", "a blue car that is not heavy"),
        ("fast-food restaurant", "fast food restaurant", "a restaurant selling quick meals", "a food restaurant that is quick"),
        ("cross-section", "cross section", "a view made by cutting through something", "a section that is angry"),
        ("big-cat sanctuary", "big cat sanctuary", "a sanctuary for lions and tigers", "a cat sanctuary that is big"),
        ("red-brick wall", "red brick wall", "a wall made of red bricks", "a brick wall painted red"),
        ("re-count the votes", "recount the votes", "count the votes again", "tell the story of the votes")]
COMP = [("well-known", "author"), ("ice-cold", "drink"), ("bad-tempered", "goose"), ("blue-eyed", "baby"), ("fast-moving", "river"),
        ("long-lasting", "battery"), ("good-looking", "horse"), ("one-way", "street"), ("brightly lit", "room"), ("part-time", "job"),
        ("old-fashioned", "clock"), ("left-handed", "player"), ("sugar-free", "sweets"), ("short-sighted", "owl"), ("world-famous", "scientist"),
        ("broken-hearted", "prince"), ("brand-new", "bike"), ("cold-blooded", "reptile"), ("record-breaking", "jump"), ("absent-minded", "professor"),
        ("happily married", "couple"), ("freshly baked", "bread"), ("carefully wrapped", "present"), ("time-saving", "gadget"), ("kind-hearted", "nurse")]
PREF_H = [("co-ordinate", "coordinate"), ("co-operate", "cooperate"), ("re-enter", "reenter"), ("pre-arrange", "prearrange"), ("re-elect", "reelect"),
          ("co-own", "coown"), ("de-ice", "deice"), ("re-educate", "reeducate"), ("re-examine", "reexamine"), ("pre-exist", "preexist"),
          ("co-author", "coauthor"), ("anti-inflammatory", "antiinflammatory")]
ELLIP = [("The door creaked open… and then silence.", "to build suspense"), ("I wonder what is in the box…", "to show the thought trails off"),
         ("Slowly… very slowly… the handle began to turn.", "to build suspense"), ("Well… I’m not sure that’s a good idea.", "to show hesitation"),
         ("Um… I think I left it at home.", "to show hesitation"), ("And then we heard footsteps…", "to build suspense"),
         ("Maybe tomorrow… or maybe never.", "to show the thought trails off"), ("Er… could you say that again?", "to show hesitation"),
         ("The torch flickered… flickered again… and died.", "to build suspense"), ("If only I had listened…", "to show the thought trails off"),
         ("I… I didn’t mean to break it.", "to show hesitation"), ("Something was moving in the shadows…", "to build suspense")]
BULLETS = [("Things to bring", ["a packed lunch", "a waterproof coat", "a water bottle"]), ("How to plant a seed", ["fill a pot with soil", "make a small hole", "drop in the seed"]),
           ("School rules", ["walk in the corridors", "be kind to others", "look after equipment"]), ("Our class jobs", ["water the plants", "feed the fish", "tidy the library"]),
           ("Safety at the pool", ["no running", "no diving in the shallow end", "listen to the lifeguard"]), ("Before you leave", ["switch off the lights", "close the windows", "lock the door"]),
           ("Ways to save water", ["turn off the tap", "take shorter showers", "fix dripping taps"]), ("Our trip timetable", ["meet at the gate", "board the coach", "arrive at the museum"]),
           ("How to make toast", ["slice the bread", "put it in the toaster", "spread the butter"]), ("Games at the fair", ["hook a duck", "the coconut shy", "the tombola"]),
           ("Things in my bag", ["a pencil case", "a reading book", "my lunch box"]), ("Pet care tips", ["give fresh water daily", "clean the cage weekly", "play every day"])]


def u_hyphens(U):
    R = U.R

    def m_mean():
        h, n, mh, mn = R.choice(HYPH)
        return item("What does <b>%s</b> mean?" % h, mh, [mn] + R.sample([x[2] for x in HYPH if x[0] != h], 2),
                    "The hyphen joins the words into one idea. Without it, <i>%s</i> would mean %s." % (n, mn))

    def m_which():
        h, n, mh, mn = R.choice(HYPH)
        return item("Which phrase means <b>%s</b>?" % mh, h, [n] + R.sample([x[0] for x in HYPH if x[0] != h], 2), "A hyphen can avoid ambiguity.")

    def m_comp():
        c, n = R.choice(COMP)
        if " " in c:
            return item("Which phrase is punctuated correctly?", "a %s %s" % (c, n), ["a %s %s" % (c.replace(" ", "-"), n), "a %s-%s" % (c, n), "a %s%s %s" % tuple(c.split() + [n])],
                        "Do not use a hyphen after an adverb ending in -ly.")
        art = "an" if c[0] in "aeiou" and not c.startswith("one") else "a"
        return item("Which phrase is punctuated correctly?", "%s %s %s" % (art, c, n), ["%s %s %s" % (art, c.replace("-", " "), n), "%s %s-%s" % (art, c, n), "%s %s %s" % (art, c.replace("-", ""), n)],
                    "Join words that describe a noun together with a hyphen: <i>%s</i>." % c)

    def m_pref():
        h, w = R.choice(PREF_H)
        return item("Which spelling uses a hyphen to separate two vowels?", h, [w, h.replace("-", " "), h.split("-")[0] + "-" + h.split("-")[1][:1] + "-" + h.split("-")[1][1:]],
                    "A hyphen can join a prefix ending in a vowel to a word beginning with a vowel: <i>%s</i>." % h)

    def m_ellip():
        s, why = R.choice(ELLIP)
        return item("Why is an <b>ellipsis</b> (…) used here?<br>%s" % q(s), why, [x for x in ["to build suspense", "to show hesitation", "to show the thought trails off", "to introduce a list"] if x != why],
                    "An ellipsis can show missing words, a pause, hesitation or suspense.")

    def m_bullet():
        h, xs = R.choice(BULLETS)
        if R.random() < 0.5:
            good = "%s:<br>• %s<br>• %s<br>• %s" % (h, xs[0], xs[1], xs[2])
        else:
            good = "%s:<br>• %s.<br>• %s.<br>• %s." % (h, cap(xs[0]), cap(xs[1]), cap(xs[2]))
        wr = ["%s:<br>• %s<br>• %s.<br>• %s" % (h, cap(xs[0]), xs[1], cap(xs[2])), "%s:<br>• %s.<br>• %s<br>• %s." % (h, xs[0], cap(xs[1]), xs[2]),
              "%s<br>• %s,<br>• %s.<br>• %s" % (h, cap(xs[0]), xs[1], xs[2])]
        return item("Which list of <b>bullet points</b> is punctuated consistently?", good, wr,
                    "Bullet points must be consistent: every item starts and ends in the same way.")

    def m_age():
        n = R.choice(["two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"])
        thing = R.choice(["girl", "boy", "horse", "car", "tree", "house", "dog", "bike"])
        art = "an" if n in ("eight", "eleven") else "a"
        good = "We have %s %s-year-old %s." % (art, n, thing)
        wr = ["We have %s %s year old %s." % (art, n, thing), "We have %s %s-years-old %s." % (art, n, thing), "We have %s %s year-old %s." % (art, n, thing)]
        return item("Which sentence uses hyphens correctly?", good, wr, "Words joined to describe a noun take hyphens: <i>%s-year-old %s</i>." % (n, thing))

    sets = U.sets([
        ("Hyphens that change meaning", [(m_mean, 12), (m_which, 8)]),
        ("Compound adjectives", [(m_comp, 14), (m_age, 6)]),
        ("Hyphens after prefixes", [(m_pref, 10), (m_age, 10)]),
        ("Ellipsis and bullet points", [(m_ellip, 10), (m_bullet, 10)]),
        ("Mixed practice", [(m_comp, 6), (m_age, 8), (m_mean, 4), (m_bullet, 2)]),
    ])
    body = lesson(
        "<ul><li>A <b>hyphen (-)</b> joins words to avoid ambiguity: a <i>man-eating shark</i> eats people; a <i>man eating shark</i> is a man having dinner.</li>"
        "<li>Hyphenate words that join to describe a noun: <i>a well-known author</i>, <i>a ten-year-old girl</i> (but not after -ly: <i>a brightly lit room</i>).</li>"
        "<li>A hyphen can separate a prefix from a word starting with the same vowel: <i>co-ordinate</i>, <i>re-enter</i>.</li>"
        "<li>An <b>ellipsis (…)</b> shows missing words, a pause, hesitation or suspense.</li>"
        "<li><b>Bullet points</b> must be punctuated consistently.</li></ul>",
        [("re-cover or recover the old sofa with new fabric?", ["recover means get back.", "re-cover means cover again."], "re-cover"),
         ("a ten year old girl", ["ten, year and old together describe the girl."], "a ten-year-old girl")],
        ["Hyphenating after -ly adverbs.", "Confusing a hyphen (-) with a dash (–).", "Mixing capital letters and full stops in a bulleted list."])
    faq = [("Why does the hyphen matter in re-sign?", "re-sign means sign again; resign means give up a job."),
           ("Is it co-ordinate or coordinate?", "Both are seen; the National Curriculum spelling list uses co-ordinate, with a hyphen between the two o’s."),
           ("How many dots are in an ellipsis?", "Three, written as one mark: …")]
    return dict(area="P", std="Use hyphens to avoid ambiguity; use ellipsis; punctuate bullet points consistently (English Appendix 1 and 2, Year 6).",
                title="Hyphens, Ellipsis and Bullet Points", short="Hyphens and ellipsis",
                meta="Free Year 6 punctuation worksheets on hyphens that change meaning, compound adjectives, ellipsis and bullet points. 100 SPaG questions with answers.",
                kb="A hyphen can change the meaning", ks="A man-eating shark is not a man eating shark. Hyphens join words into one idea; an ellipsis shows a pause.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ synonyms, antonyms and cohesion
SYN = [("enormous", "huge"), ("tiny", "minute"), ("brave", "courageous"), ("angry", "furious"), ("happy", "cheerful"), ("tired", "exhausted"),
       ("quick", "rapid"), ("difficult", "challenging"), ("ancient", "very old"), ("silent", "noiseless"), ("frightened", "terrified"), ("hungry", "starving"),
       ("clever", "intelligent"), ("dirty", "filthy"), ("strange", "peculiar"), ("rich", "wealthy"), ("shout", "bellow"), ("walk", "stroll"),
       ("look", "glance"), ("begin", "commence"), ("finish", "complete"), ("help", "assist"), ("damp", "moist"), ("famous", "well-known"),
       ("sad", "miserable"), ("calm", "peaceful"), ("brief", "short"), ("gigantic", "colossal"), ("unusual", "rare"), ("weak", "feeble"),
       ("shiny", "gleaming"), ("noisy", "deafening")]
ANT = [("generous", "mean"), ("ancient", "modern"), ("victory", "defeat"), ("arrive", "depart"), ("expand", "contract"), ("brave", "cowardly"),
       ("include", "exclude"), ("maximum", "minimum"), ("transparent", "opaque"), ("increase", "decrease"), ("rough", "smooth"), ("permanent", "temporary"),
       ("ascend", "descend"), ("innocent", "guilty"), ("visible", "invisible"), ("polite", "rude"), ("accept", "refuse"), ("shallow", "deep"),
       ("ancestor", "descendant"), ("export", "import"), ("frequent", "occasional"), ("hero", "villain"), ("loose", "tight"), ("plentiful", "scarce"),
       ("cautious", "reckless"), ("artificial", "natural"), ("expensive", "cheap"), ("success", "failure"), ("float", "sink"), ("praise", "criticise"),
       ("fertile", "barren"), ("vertical", "horizontal")]
SYN_S = [("The <u>enormous</u> whale swam past the boat.", "huge"), ("The mouse was <u>tiny</u>.", "minute"), ("The <u>brave</u> knight faced the dragon.", "courageous"),
         ("Dad was <u>angry</u> about the broken window.", "furious"), ("After the race, I was <u>tired</u>.", "exhausted"), ("It was a <u>difficult</u> puzzle.", "challenging"),
         ("The house was <u>silent</u>.", "noiseless"), ("The puppy was <u>frightened</u> of the thunder.", "terrified"), ("She is a <u>clever</u> scientist.", "intelligent"),
         ("What a <u>strange</u> noise!", "peculiar"), ("The <u>rich</u> merchant bought a ship.", "wealthy"), ("We will <u>begin</u> at nine.", "commence"),
         ("The film had a <u>sad</u> ending.", "miserable"), ("The lake was <u>calm</u> at dawn.", "peaceful"), ("He gave a <u>brief</u> speech.", "short"),
         ("The kitten gave a <u>weak</u> miaow.", "feeble"), ("Her new shoes were <u>shiny</u>.", "gleaming"), ("We heard a <u>noisy</u> crash.", "deafening")]
LINKS = [("The weather forecast was terrible.", "the sports day went ahead as planned.", "Despite this,", "contrast"),
         ("We planted fifty trees last spring.", "we built a pond for frogs.", "In addition,", "addition"),
         ("The river burst its banks.", "many homes were flooded.", "As a result,", "result"),
         ("First, we mixed the flour and butter.", "we added the eggs.", "Next,", "time"),
         ("Cats are independent animals.", "dogs need a lot of attention.", "On the other hand,", "contrast"),
         ("The castle was built in 1250.", "a new tower was added.", "Two hundred years later,", "time"),
         ("Plastic harms sea creatures.", "turtles can mistake bags for jellyfish.", "For example,", "example"),
         ("Recycling saves energy.", "it reduces the amount of rubbish in landfill.", "Furthermore,", "addition"),
         ("Many pupils forgot their kits.", "the match was cancelled.", "Consequently,", "result"),
         ("The hikers set off at dawn.", "they reached the summit.", "By midday,", "time"),
         ("Some people love the city.", "others prefer the countryside.", "However,", "contrast"),
         ("Bees pollinate many crops.", "apples and strawberries need bees.", "For instance,", "example"),
         ("We tested three paper planes.", "the blue plane flew furthest.", "In conclusion,", "summary"),
         ("Exercise keeps your heart healthy.", "it can improve your mood.", "Moreover,", "addition"),
         ("The bridge was unsafe.", "it was closed to traffic.", "Therefore,", "result"),
         ("The fox crept towards the henhouse.", "the farmer was fast asleep.", "Meanwhile,", "time"),
         ("Our survey asked many questions.", "most pupils want a longer lunch.", "Overall,", "summary"),
         ("Snakes can seem frightening.", "most snakes in Britain are harmless.", "In fact,", "contrast")]
LINK_E = {"contrast": "a contrast", "addition": "an extra point", "result": "a result", "time": "the order of time", "example": "an example", "summary": "a summary"}
COH = [("Leo kicked the ball. <u>He</u> scored a goal.", "Leo"), ("The museum has a new exhibit. <u>It</u> opens on Friday.", "the museum’s new exhibit"),
       ("Ava and Zara entered the contest. <u>They</u> both won prizes.", "Ava and Zara"), ("The old oak fell in the storm. <u>The tree</u> was three hundred years old.", "the old oak"),
       ("Our class grew sunflowers. <u>These</u> reached two metres tall.", "the sunflowers"), ("Mr Shah is our new caretaker. <u>He</u> fixed the gate.", "Mr Shah"),
       ("The puppy chewed a slipper. <u>The naughty animal</u> then hid under the bed.", "the puppy"), ("The children built a den. <u>It</u> kept them dry.", "the den"),
       ("Grandma sent a parcel. <u>Inside it</u> were three books.", "the parcel"), ("The volcano erupted. <u>This</u> forced thousands to leave.", "the eruption"),
       ("Freya found a kitten in the shed. <u>She</u> took it to the vet.", "Freya"), ("The kitten was very thin. The vet fed <u>it</u> some milk.", "the kitten"),
       ("Our school choir sang at the festival. <u>The singers</u> won a trophy.", "the school choir"), ("Harry lost his glasses. <u>They</u> were in the fridge.", "Harry’s glasses"),
       ("A storm hit the coast. <u>The gale</u> uprooted trees.", "the storm"), ("Mum and I baked bread. <u>We</u> sold it at the fair.", "Mum and I")]


def u_vocab(U):
    R = U.R

    def m_syn():
        w, sy = R.choice(SYN)
        o = R.sample([x[1] for x in SYN if x[0] != w], 3)
        return item("Which word is a <b>synonym</b> of <b>%s</b>?" % w, sy, o, "A synonym has the same or a similar meaning: %s and %s." % (w, sy))

    def m_ant():
        w, an = R.choice(ANT)
        o = R.sample([x[1] for x in ANT if x[0] != w], 3)
        return item("Which word is an <b>antonym</b> of <b>%s</b>?" % w, an, o, "An antonym has the opposite meaning: %s and %s." % (w, an))

    def m_syn_s():
        s, sy = R.choice(SYN_S)
        o = R.sample([x[1] for x in SYN if x[1] != sy], 3)
        return item("Which word could replace the underlined word without changing the meaning?<br>%s" % q(s), sy, o, "<i>%s</i> means the same." % sy)

    def m_link():
        a, b, l, k = R.choice(LINKS)
        o = [x[2] for x in R.sample([x for x in LINKS if x[3] != k], 3)]
        return item("Which adverbial best links these sentences?<br>%s" % q("%s ___ %s" % (a, b)), l, o, "<i>%s</i> shows %s." % (l, LINK_E[k]))

    def m_coh():
        s, r = R.choice(COH)
        o = R.sample([x[1] for x in COH if x[1] != r], 3)
        return item("What does the underlined word or phrase refer to?<br>%s" % q(s), r, o, "Pronouns and other phrases link back to something already mentioned; this makes writing cohesive.")

    sets = U.sets([
        ("Synonyms", [(m_syn, 12), (m_syn_s, 8)]),
        ("Antonyms", [(m_ant, 20)]),
        ("Linking adverbials", [(m_link, 15), (m_syn_s, 5)]),
        ("Cohesion: what does it refer to?", [(m_coh, 12), (m_syn, 8)]),
        ("Mixed practice", [(m_ant, 8), (m_syn, 8), (m_coh, 2), (m_syn_s, 2)]),
    ])
    body = lesson(
        "<ul><li>A <b>synonym</b> has the same or a similar meaning: <i>enormous – huge</i>.</li>"
        "<li>An <b>antonym</b> has the opposite meaning: <i>ascend – descend</i>.</li>"
        "<li><b>Cohesion</b> links ideas so writing flows. Use pronouns and other words to refer back (<i>Leo … He …</i>), "
        "and adverbials to link sentences and paragraphs: <i>However</i> (contrast), <i>Furthermore</i> (addition), <i>As a result</i> (result), <i>Meanwhile</i> (time).</li></ul>",
        [("The river burst its banks. ___ many homes were flooded.", ["The second sentence is a result of the first."], "As a result,"),
         ("Which word is an antonym of transparent?", ["transparent means see-through.", "The opposite is something you cannot see through."], "opaque")],
        ["Choosing a word that is only related, not the same in meaning, for a synonym.", "Using However to add a point instead of a contrast.",
         "Repeating the same noun again and again instead of using pronouns."])
    faq = [("Why use synonyms?", "They make writing more varied and precise, and help you avoid repeating words."),
           ("What is a linking adverbial?", "A word or phrase that links ideas between sentences or paragraphs: However, Consequently, Meanwhile."),
           ("What does cohesive mean?", "Cohesive writing holds together: each sentence clearly connects to the ones around it.")]
    return dict(area="V", std="Understand how words are related by meaning as synonyms and antonyms; use a wide range of devices to build cohesion within and across paragraphs (English Appendix 2, Year 6).",
                title="Synonyms, Antonyms and Cohesion", short="Synonyms and antonyms",
                meta="Free Year 6 vocabulary worksheets: synonyms, antonyms, linking adverbials and cohesion. 100 SPaG questions with answers.",
                kb="Same, opposite, and linked", ks="Synonyms mean the same, antonyms mean the opposite, and linking adverbials and pronouns make writing cohesive.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ suffixes (English Appendix 1, Years 5–6)
SUF = [("vicious", ["vitious", "visious", "vicous"], "cious"), ("precious", ["pretious", "presious", "precous"], "cious"),
       ("conscious", ["consious", "contious", "conscous"], "cious"), ("delicious", ["delitious", "delisious", "delicous"], "cious"),
       ("malicious", ["malitious", "malisious", "malicous"], "cious"), ("suspicious", ["suspitious", "suspisious", "suspicous"], "cious"),
       ("ambitious", ["ambicious", "ambisious", "ambitous"], "tious"), ("cautious", ["caucious", "causious", "cautous"], "tious"),
       ("fictitious", ["ficticious", "fictisious", "fictitous"], "tious"), ("infectious", ["infeccious", "infectous", "infecsious"], "tious"),
       ("nutritious", ["nutricious", "nutrisious", "nutritous"], "tious"), ("official", ["offitial", "offisial", "oficial"], "cial"),
       ("special", ["spetial", "spesial", "specail"], "cial"), ("artificial", ["artifitial", "artifisial", "artificail"], "cial"),
       ("partial", ["parcial", "parsial", "partail"], "tial"), ("confidential", ["confidencial", "confidensial", "confidentail"], "tial"),
       ("essential", ["essencial", "esential", "essentail"], "tial"), ("initial", ["inicial", "inisial", "initail"], "tial"),
       ("observant", ["observent", "obsirvant", "observint"], "ant"), ("hesitant", ["hesitent", "hesatant", "hesitint"], "ant"),
       ("tolerant", ["tolerent", "tollerant", "tolerint"], "ant"), ("innocent", ["innocant", "inocent", "innosent"], "ent"),
       ("frequent", ["frequant", "freqent", "frequint"], "ent"), ("independent", ["independant", "indipendent", "independint"], "ent"),
       ("assistance", ["assistence", "asistance", "assistanse"], "ance"), ("obedience", ["obediance", "obedeince", "obediense"], "ence"),
       ("existence", ["existance", "exsistence", "existense"], "ence"), ("adorable", ["adorible", "adoreable", "adorabel"], "able"),
       ("considerable", ["considerible", "considerabel", "consideruble"], "able"), ("dependable", ["dependible", "dependabel", "dependeble"], "able"),
       ("comfortable", ["comfortible", "comftable", "comfortabel"], "able"), ("reasonable", ["reasonible", "resonable", "reasonabel"], "able"),
       ("changeable", ["changable", "changeible", "chanjeable"], "able"), ("noticeable", ["noticable", "noticeible", "noticeabel"], "able"),
       ("possible", ["possable", "posible", "possibel"], "ible"), ("horrible", ["horrable", "horible", "horribel"], "ible"),
       ("terrible", ["terrable", "terible", "terribel"], "ible"), ("visible", ["visable", "visibel", "vissible"], "ible"),
       ("incredible", ["incredable", "incredibel", "incredeble"], "ible"), ("sensible", ["sensable", "sensibel", "sencible"], "ible"),
       ("referring", ["refering", "reffering", "referrring"], "fer"), ("preferred", ["prefered", "preffered", "preferrd"], "fer"),
       ("reference", ["referrence", "refference", "referance"], "fer"), ("transferred", ["transfered", "transferd", "tranferred"], "fer"),
       ("preference", ["preferrence", "prefference", "preferance"], "fer")]
END_SET = {"cious": ["cious", "tious", "sious", "shus"], "tious": ["tious", "cious", "sious", "shus"], "cial": ["cial", "tial", "sial", "shal"],
           "tial": ["tial", "cial", "sial", "shal"], "ant": ["ant", "ent", "int", "unt"], "ent": ["ent", "ant", "int", "unt"],
           "ance": ["ance", "ence", "ince", "anse"], "ence": ["ence", "ance", "ince", "ense"], "able": ["able", "ible", "eble", "abel"], "ible": ["ible", "able", "eble", "ibel"]}
SUF_E = {"cious": "If the root word ends in -ce, the ending is often -cious (vice → vicious).", "tious": "If the root word ends in -tion, the ending is often -tious (ambition → ambitious).",
         "cial": "-cial usually comes after a vowel (official, special).", "tial": "-tial usually comes after a consonant (partial, essential); initial is an exception.",
         "ant": "Use -ant (and -ance) when there is a related word with a clear a sound, such as observation.", "ent": "Use -ent (and -ence) after a soft c or g, or when a related word has a clear e sound.",
         "ance": "Use -ance when a related word has -ation or -ant (assist → assistant → assistance).", "ence": "Use -ence when a related word has -ent (obedient → obedience).",
         "able": "Use -able if there is a complete root word (adore → adorable, change → changeable).", "ible": "Use -ible if there is no complete root word (possible, terrible).",
         "fer": "Double the r when -fer is stressed and the suffix starts with a vowel (referring, preferred), but not in reference."}


def u_suffixes(U):
    R = U.R
    A = [x for x in SUF if x[2] in ("cious", "tious", "cial", "tial", "fer")]
    B = [x for x in SUF if x[2] in ("ant", "ent", "ance", "ence", "able", "ible")]

    def mk_spell(pool, nm):
        def m():
            w, wr, k = R.choice(pool)
            return item("Which word is spelt correctly?", w, wr, SUF_E[k])
        m.__name__ = nm
        return m

    def m_end():
        w, wr, k = R.choice([x for x in SUF if x[2] in END_SET])
        stem = w[:-len(k)]
        return item("Which ending completes the word?<br>%s" % q(stem + "___"), k, [x for x in END_SET[k] if x != k], SUF_E[k] + " The word is <i>%s</i>." % w)

    def m_wrong():
        w, wr, k = R.choice(SUF)
        bad = R.choice(wr)
        ok = R.sample([x[0] for x in SUF if x[0] != w], 3)
        return item("Which word is spelt <b>incorrectly</b>?", bad, ok, "The correct spelling is <i>%s</i>. %s" % (w, SUF_E[k]))

    sets = U.sets([
        ("-cious, -tious, -cial and -tial", [(mk_spell(A, "m_spell_a"), 20)]),
        ("-ant, -ent, -able and -ible", [(mk_spell(B, "m_spell_b"), 20)]),
        ("Choose the ending", [(m_end, 20)]),
        ("Spot the mistake", [(m_wrong, 20)]),
        ("Mixed practice", [(m_end, 10), (m_wrong, 10)]),
    ])
    body = lesson(
        "<ul><li><b>-cious or -tious:</b> vice → vicious; ambition → ambitious. (anxious is an exception.)</li>"
        "<li><b>-cial or -tial:</b> -cial after a vowel (official), -tial after a consonant (partial).</li>"
        "<li><b>-ant/-ance or -ent/-ence:</b> think of a related word: observation → observant; obedient → obedience.</li>"
        "<li><b>-able or -ible:</b> -able usually follows a whole word (adore → adorable); -ible usually does not (possible). Keep the e after soft c or g: noticeable, changeable.</li>"
        "<li><b>Words ending in -fer:</b> double the r if -fer is still stressed: referring, preferred, but reference.</li></ul>",
        [("deli___", ["The root is not delice or deliction.", "Most -shus words after i use -cious."], "delicious"),
         ("notic___", ["The root word notice ends in -ce.", "Keep the e so the c stays soft."], "noticeable")],
        ["Dropping the e in noticeable or changeable.", "Writing independant instead of independent.", "Forgetting to double the r in preferred and referring."])
    faq = [("Are there exceptions?", "Yes: anxious, initial and a few others. Learn these by heart."),
           ("Why keep the e in changeable?", "The e keeps the g soft (like j). Without it, the word would say chang-gable."),
           ("Are these words in the SATs?", "Yes. The KS2 spelling test often includes -cious, -tial, -ible and -able words.")]
    return dict(area="S", std="Spell words ending in -cious or -tious, -cial or -tial, -ant, -ance, -ancy, -ent, -ence, -ency, -able, -ible, -ably and -ibly, and add suffixes beginning with vowel letters to words ending in -fer (English Appendix 1, Years 5–6).",
                title="Suffixes: -cious, -tial, -ant, -ent, -able and -ible", short="Suffixes",
                meta="Free Year 6 spelling worksheets on suffixes: -cious and -tious, -cial and -tial, -ant and -ent, -able and -ible, and words ending in -fer. 100 questions with answers.",
                kb="Listen to the root word", ks="The root word often tells you the ending: vice → vicious, ambition → ambitious, adore → adorable.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ homophones and tricky spellings
HOMO = [("My teacher gave me some good ___, and I will ___ my brother to follow it.", "advice", "advise"),
        ("After football ___, I like to ___ my free kicks at home.", "practice", "practise"),
        ("We used a clever ___ that the engineers took a year to ___.", "device", "devise"),
        ("Reading ___ is ___ in the library on Fridays.", "aloud", "allowed"),
        ("The cold did not ___ the runners, but it had an ___ on the crowd.", "affect", "effect"),
        ("She held the horse’s ___ while the ___ party had their photos taken.", "bridle", "bridal"),
        ("I ate my ___ while watching a TV ___.", "cereal", "serial"),
        ("The chef paid me a ___: he said my sauce was the perfect ___ to his fish.", "compliment", "complement"),
        ("During the ___ from the mountain, there was ___ about which path to take.", "descent", "dissent"),
        ("After crossing the hot ___, we were given ice cream for ___.", "desert", "dessert"),
        ("Close the window to stop the ___ while I write my first ___.", "draught", "draft"),
        ("My ___ walked ___ than anyone else on the hike.", "father", "farther"),
        ("Nobody ___ who the mystery ___ would be.", "guessed", "guest"),
        ("We ___ the ___ of cows coming down the lane.", "heard", "herd"),
        ("The guide ___ us to a mine where ___ was once dug out.", "led", "lead"),
        ("In the ___, the whole village was in ___ for the old king.", "morning", "mourning"),
        ("We ___ the old mill and walked ___ the church.", "passed", "past"),
        ("A short speech will ___ the ceremony; then we will ___ to the hall.", "precede", "proceed"),
        ("Our ___ explained the ___ behind the new rule.", "principal", "principle"),
        ("The ___ warned that the merchants cared only about ___.", "prophet", "profit"),
        ("The bus was ___, so I wrote a note on hotel ___.", "stationary", "stationery"),
        ("Thieves tried to ___ the ___ girders from the building site.", "steal", "steel"),
        ("I don’t know ___ the ___ will be good for the picnic.", "whether", "weather"),
        ("I ___ all the invitations ___ the one on Sunday.", "accept", "except"),
        ("The tailor will ___ the dress before the bride walks up to the ___.", "alter", "altar"),
        ("We rowed to a tiny ___ while the ferry passengers queued in the ___.", "isle", "aisle")]
MEAN = {"advice": "a suggestion about what to do (noun)", "advise": "to suggest what someone should do (verb)", "practice": "a training session (noun)",
        "practise": "to do something again and again to improve (verb)", "device": "a machine or tool (noun)", "devise": "to plan or invent (verb)",
        "aloud": "out loud so others can hear", "allowed": "permitted", "affect": "to influence (verb)", "effect": "a result (noun)",
        "bridle": "straps put on a horse’s head", "bridal": "to do with a bride", "cereal": "a breakfast food made from grain", "serial": "a story told in parts",
        "compliment": "a remark that praises someone", "complement": "something that goes well with something else", "descent": "a way down",
        "dissent": "disagreement", "desert": "a very dry area of land", "dessert": "a sweet course at the end of a meal", "draught": "a current of cold air",
        "draft": "a first version of a piece of writing", "father": "a male parent", "farther": "a greater distance", "guessed": "made a guess (past tense)",
        "guest": "a visitor", "heard": "past tense of hear", "herd": "a group of cattle", "led": "past tense of lead (to guide)", "lead": "a soft grey metal",
        "morning": "the early part of the day", "mourning": "feeling sadness after a death", "passed": "went by (verb)", "past": "beyond; earlier times",
        "precede": "to come before", "proceed": "to go on", "principal": "the head of a school; main", "principle": "a basic rule or belief",
        "prophet": "a person who predicts the future", "profit": "money gained", "stationary": "not moving", "stationery": "paper, pens and envelopes",
        "steal": "to take without permission", "steel": "a strong metal", "whether": "if (introducing a choice)", "weather": "rain, sun, wind and so on",
        "accept": "to agree to receive", "except": "apart from", "alter": "to change", "altar": "a table used in a religious service",
        "isle": "a small island", "aisle": "a passage between rows of seats"}
TRICKY = [("accommodate", ["acommodate", "accomodate", "acomodate"]), ("achieve", ["acheive", "achive", "acheeve"]), ("aggressive", ["agressive", "aggresive", "agresive"]),
          ("amateur", ["amatuer", "amature", "ammateur"]), ("ancient", ["anceint", "anchient", "ancent"]), ("apparent", ["aparent", "apparant", "appearent"]),
          ("available", ["availible", "avalable", "avaliable"]), ("awkward", ["akward", "awkwerd", "aukward"]), ("bargain", ["bargin", "bargian", "bargane"]),
          ("bruise", ["bruse", "bruize", "brewse"]), ("cemetery", ["cemetary", "cemitery", "semetery"]), ("committee", ["commitee", "comittee", "committe"]),
          ("conscience", ["concience", "conscence", "consciense"]), ("controversy", ["controversey", "contraversy", "controvercy"]), ("curiosity", ["curiousity", "curiosaty", "curiocity"]),
          ("definite", ["definate", "definit", "deffinite"]), ("desperate", ["desparate", "desprate", "desperite"]), ("disastrous", ["disasterous", "disastrus", "dissastrous"]),
          ("embarrass", ["embarass", "embaras", "emberrass"]), ("environment", ["enviroment", "envirnment", "environmint"]), ("exaggerate", ["exagerate", "exaggarate", "exagerrate"]),
          ("excellent", ["excelent", "exellent", "excellant"]), ("explanation", ["explaination", "explenation", "explanaton"]), ("familiar", ["familar", "famillar", "familier"]),
          ("foreign", ["foriegn", "forein", "foregn"]), ("forty", ["fourty", "fortey", "forte"]), ("government", ["goverment", "governmant", "govenment"]),
          ("guarantee", ["garantee", "guarentee", "guaranty"]), ("harass", ["harrass", "haras", "harrasss"]), ("hindrance", ["hinderance", "hindrence", "hindranse"]),
          ("immediate", ["imediate", "immediat", "immeadiate"]), ("leisure", ["liesure", "leasure", "leisur"]), ("lightning", ["lightening", "litening", "lightnin"]),
          ("marvellous", ["marvelous", "marvellus", "marvelloss"]), ("mischievous", ["mischievious", "mischevous", "mischeivous"]), ("necessary", ["neccessary", "necesary", "neccesary"]),
          ("neighbour", ["nieghbour", "naybour", "neigbour"]), ("nuisance", ["nusance", "nuisence", "newsance"]), ("occupy", ["ocupy", "occuppy", "ocuppy"]),
          ("parliament", ["parlament", "parliment", "parlaiment"]), ("persuade", ["pursuade", "persaude", "perswade"]), ("privilege", ["privelege", "priviledge", "privilage"]),
          ("pronunciation", ["pronounciation", "pronunsiation", "prononciation"]), ("queue", ["que", "queu", "qeue"]), ("recommend", ["reccomend", "recomend", "reccommend"]),
          ("restaurant", ["restaraunt", "resturant", "restuarant"]), ("rhythm", ["rythm", "rhythem", "rhytm"]), ("secretary", ["secretery", "secratary", "secetary"]),
          ("sincere", ["sinceer", "sinsere", "sincear"]), ("soldier", ["soldeir", "solger", "soljer"]), ("stomach", ["stomache", "stomack", "stummach"]),
          ("sufficient", ["sufficent", "suficient", "sufficiant"]), ("temperature", ["temprature", "temperture", "temparature"]), ("thorough", ["thurough", "thorogh", "thourough"]),
          ("twelfth", ["twelth", "twelvth", "twelf"]), ("vegetable", ["vegtable", "vegatable", "vegetible"]), ("vehicle", ["vehical", "veicle", "vehicel"]),
          ("yacht", ["yatch", "yaht", "yot"])]
TR_E = "This word is on the Year 5–6 statutory spelling list. Learn the tricky part by heart."


def u_homophones(U):
    R = U.R
    WORDS = sorted(MEAN)

    def m_two():
        s, a1, a2 = R.choice(HOMO)
        c = [(a1, a2), (a2, a1), (a1, a1), (a2, a2)]
        t = ["%s … %s" % x for x in c]
        return item("Choose the words that complete the sentence correctly.<br>%s" % q(s), t[0], t[1:],
                    "<i>%s</i>: %s. <i>%s</i>: %s." % (a1, MEAN[a1], a2, MEAN[a2]))

    def m_mean():
        w = R.choice(WORDS)
        pair = [h for h in HOMO if w in (h[1], h[2])][0]
        partner = pair[2] if pair[1] == w else pair[1]
        o = R.sample([x for x in WORDS if x not in (w, partner)], 2)
        return item("Which word means <b>%s</b>?" % MEAN[w], w, [partner] + o, "<i>%s</i> means %s; <i>%s</i> means %s." % (w, MEAN[w], partner, MEAN[partner]))

    def m_tricky():
        w, wr = R.choice(TRICKY)
        return item("Which word is spelt correctly?", w, wr, TR_E)

    def m_wrong():
        w, wr = R.choice(TRICKY)
        bad = R.choice(wr)
        ok = R.sample([x[0] for x in TRICKY if x[0] != w], 3)
        return item("Which word is spelt <b>incorrectly</b>?", bad, ok, "The correct spelling is <i>%s</i>." % w)

    sets = U.sets([
        ("Homophones in sentences", [(m_two, 20)]),
        ("Which word means …?", [(m_mean, 20)]),
        ("Tricky words", [(m_tricky, 20)]),
        ("Spot the mistake", [(m_wrong, 20)]),
        ("Mixed practice", [(m_tricky, 10), (m_mean, 6), (m_wrong, 4)]),
    ])
    body = lesson(
        "<p><b>Homophones</b> sound the same but have different spellings and meanings. Check the meaning you need:</p>"
        "<ul><li><b>advice / practice / licence</b> are nouns; <b>advise / practise / license</b> are verbs.</li>"
        "<li><b>affect</b> is usually a verb; <b>effect</b> is usually a noun.</li>"
        "<li><b>stationary</b> = not moving (a for car); <b>stationery</b> = paper and pens (e for envelopes).</li></ul>"
        "<p>For tricky words, find the hard part and learn it: <i>accommodate</i> (double c, double m), <i>necessary</i> (one collar, two sleeves: one c, two s).</p>",
        [("After football ___, I ___ my free kicks.", ["The first gap needs a noun.", "The second needs a verb."], "practice … practise"),
         ("Which is right: definate or definite?", ["Think of finite inside it."], "definite")],
        ["Using practice as a verb in British English.", "Writing lightening (making lighter) for lightning (in a storm).", "Spelling neighbour the American way, without the u."])
    faq = [("Why are there two spellings of practice?", "In British English, practice is the noun and practise is the verb. Remember: advice (noun) and advise (verb) work the same way."),
           ("How can I learn tricky spellings?", "Look, say, cover, write, check; split long words into syllables; and find a memory trick."),
           ("Are these words tested?", "Yes. The Year 5–6 statutory spelling list words and homophones often appear in the KS2 spelling test.")]
    return dict(area="S", std="Distinguish between homophones and other words which are often confused; spell words from the Year 5 and 6 statutory word list (English Appendix 1).",
                title="Homophones and Tricky Spellings", short="Homophones",
                meta="Free Year 6 spelling worksheets: homophones like advice and advise, practice and practise, stationary and stationery, plus tricky words from the statutory list. 100 questions with answers.",
                kb="Same sound, different meaning", ks="Choose the spelling that matches the meaning: advice is a noun, advise is a verb. Learn the tricky part of hard words.",
                body=body, faq=faq, sets=sets)


UNITS = [("colons-semi-colons-and-dashes", 10, u_colons), ("parenthesis-and-commas", 11, u_parenthesis), ("apostrophes", 12, u_apostrophes),
         ("inverted-commas", 13, u_speech), ("hyphens-ellipsis-and-bullet-points", 14, u_hyphens), ("synonyms-antonyms-and-cohesion", 15, u_vocab),
         ("suffixes", 16, u_suffixes), ("homophones-and-tricky-spellings", 17, u_homophones)]
