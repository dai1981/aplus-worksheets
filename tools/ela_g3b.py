# -*- coding: utf-8 -*-
"""US ELA Grade 3 – conventions (L.3.2) and vocabulary (L.3.4, L.3.5)."""
from ela_common import item, item_cs, lesson, q, u, cap, an
import ela_words as W

SMALL = {"a", "an", "the", "and", "but", "or", "for", "of", "in", "on", "at", "to", "with", "by", "from", "up", "as"}
TITLES = ["the secret of the old lighthouse", "a dragon in my backpack", "how to train a goldfish", "the day the river froze",
          "my summer on the farm", "under the big blue tent", "the boy who loved the moon", "tales from the forest",
          "a home for a hermit crab", "the mystery at maple school", "the girl and the giant kite", "lost in the corn maze",
          "a trip to the bottom of the sea", "the case of the missing cookies", "ten tips for a happy garden", "the fox and the clever crow",
          "when the lights went out", "a song for the stars", "the robot who learned to dance", "secrets of the rain forest",
          "my best friend is a turtle", "the race to the top of the hill", "a letter from the moon", "the night of the big storm",
          "pancakes for the whole town", "the cat with the purple hat", "a map to the hidden cave", "life in a busy anthill",
          "the bravest dog in the city", "stories from the old barn", "the kite that flew to the sea", "a day at the space museum",
          "the snail who wanted to fly", "a picnic on the moon", "the shoes that ran away", "my grandma is a pilot",
          "the treasure under the tree", "a visit to the bee farm", "how the zebra got its stripes", "the lion and the tiny mouse",
          "the secret life of a sock", "a whale of a tale", "the ghost of the green house", "camping with the bears",
          "the knight who was afraid of the dark", "my dog can talk", "the friendly monster next door", "ten little ducks in a row",
          "the hat that grew and grew", "a castle made of sand"]


def title_case(t):
    ws = t.split()
    return " ".join(w if (0 < i < len(ws) - 1 and w in SMALL) else cap(w) for i, w in enumerate(ws))


PROPER = [("my birthday is in july.", "july", "July"), ("we went to chicago last summer.", "chicago", "Chicago"),
          ("our class visited the museum on friday.", "friday", "Friday"), ("we eat turkey on thanksgiving.", "thanksgiving", "Thanksgiving"),
          ("my cousin lives in texas.", "texas", "Texas"), ("we swam in lake michigan.", "michigan", "Michigan"),
          ("school starts again in september.", "september", "September"), ("my teacher is ms. rivera.", "rivera", "Rivera"),
          ("the parade is on monday.", "monday", "Monday"), ("we watched fireworks on the fourth of july.", "july", "July"),
          ("my dog is named biscuit.", "biscuit", "Biscuit"), ("dad grew up in ohio.", "ohio", "Ohio"),
          ("we flew over the rocky mountains.", "rocky", "Rocky"), ("my pen pal lives in canada.", "canada", "Canada"),
          ("the library closes early on sunday.", "sunday", "Sunday"), ("grandma was born in mexico.", "mexico", "Mexico"),
          ("our team plays on saturday.", "saturday", "Saturday"), ("the snow came in january.", "january", "January"),
          ("we sailed on the hudson river.", "hudson", "Hudson"), ("my friend speaks spanish at home.", "spanish", "Spanish"),
          ("we carved pumpkins for halloween.", "halloween", "Halloween"),
          ("my uncle works in florida.", "florida", "Florida"), ("the book fair starts on tuesday.", "tuesday", "Tuesday"),
          ("our neighbor has a cat named pepper.", "pepper", "Pepper"), ("we drove across nevada in the summer.", "nevada", "Nevada"),
          ("the field trip is in april.", "april", "April"), ("my aunt teaches in boston.", "boston", "Boston"),
          ("we sang songs on valentine's day.", "valentine's", "Valentine's"), ("the art show is on thursday afternoon.", "thursday", "Thursday"),
          ("my friend leo has a red bike.", "leo", "Leo"), ("the ship sailed across the atlantic ocean.", "atlantic", "Atlantic"),
          ("we moved to oregon in the fall.", "oregon", "Oregon"), ("my class read about george washington.", "george", "George"),
          ("our pumpkin patch opens in october.", "october", "October")]


def u_capitalization(U, P):
    R = U.R

    def wrongs(t):
        ws = t.split()
        a = " ".join(cap(w) for w in ws)                                          # every word
        b = cap(t)                                                                  # only the first word
        big = [i for i, w in enumerate(ws) if 0 < i < len(ws) - 1 and w not in SMALL]
        c = title_case(t).split()
        if big:
            i = R.choice(big)
            c[i] = ws[i]
        c = " ".join(c)
        d = title_case(t)
        d = d[0].lower() + d[1:]
        out = [x for x in dict.fromkeys([a, b, c, d]) if x != title_case(t)]
        return out[:3] if len(out) >= 3 else None

    def m_title():
        t = R.choice(TITLES)
        w = wrongs(t)
        if not w:
            return None
        small = [x for x in t.split()[1:-1] if x in SMALL]
        return item_cs("Which book title is capitalized correctly?", title_case(t), w,
                    "Capitalize the first word, the last word and the important words%s." % (
                        "; short words like <i>%s</i> stay lowercase" % ", ".join(sorted(set(small))) if small else ""))

    def m_word():
        t = R.choice(TITLES)
        ws = t.split()
        inner = [w for w in ws[1:-1] if w in SMALL]
        big = [w for w in ws[1:-1] if w not in SMALL]
        if not inner or len(big) < 1:
            return None
        ans = R.choice(inner)
        others = list(dict.fromkeys(big + [ws[-1]]))
        if len(others) < 3:
            others = list(dict.fromkeys(others + [ws[0]]))
        if len(others) < 3:
            return None
        return item("In the title <i>%s</i>, which word should stay <b>lowercase</b>?" % t, ans, R.sample(others, 3),
                    "Short words like <b>%s</b> stay lowercase in the middle of a title." % ans)

    def m_proper():
        s, w, W2 = R.choice(PROPER)
        ws = [x.strip(".") for x in s.split()[1:]]
        others = [x for x in ws if x != w and x not in ("ms",)]
        if len(others) < 3:
            return None
        return item("Which word in the middle of this sentence needs a capital letter?<br>%s" % q(s), w, R.sample(others, 3),
                    "<b>%s</b> is a proper noun, so it is written <b>%s</b>." % (w, W2))

    def m_kind():
        rows = [("Wednesday", "a day of the week"), ("Thursday", "a day of the week"), ("August", "a month"), ("October", "a month"),
                ("Labor Day", "a holiday"), ("New Year's Day", "a holiday"), ("Denver", "a city"), ("Atlanta", "a city"),
                ("Oregon", "a state"), ("Maine", "a state"), ("Pacific Ocean", "a body of water"), ("Mississippi River", "a body of water")]
        w, k = R.choice(rows)
        opts = ["a day of the week", "a month", "a holiday", "a city", "a state", "a body of water"]
        return item("Why does <b>%s</b> begin with a capital letter? It is the name of…" % w, k, R.sample([o for o in opts if o != k], 3),
                    "Names of days, months, holidays, places and bodies of water are proper nouns. <b>%s</b> is %s." % (w, k))

    sets = U.sets([
        ("Capital letters for names", [(m_proper, 14), (m_kind, 6)]),
        ("Small words in titles", [(m_word, 20)]),
        ("Book titles", [(m_title, 20)]),
        ("More titles", [(m_title, 12), (m_word, 8)]),
        ("Mixed practice", [(m_proper, 8), (m_title, 8), (m_kind, 4)]),
    ])
    body = lesson(
        "<p>Use a <b>capital letter</b> for the first word of a sentence and for <b>proper nouns</b>: names of people, pets, places, days, months and holidays.</p>"
        "<p>In a <b>title</b> of a book, song or movie, capitalize:</p><ul><li>the first word and the last word,</li>"
        "<li>every important word (nouns, verbs, adjectives, adverbs, pronouns).</li></ul>"
        "<p>Short words like <i>a, an, the, and, but, or, of, in, on, at, to, for</i> stay lowercase in the middle of a title.</p>",
        [("Write the title correctly: <i>the fox and the clever crow</i>", ["First word: The.", "Small words in the middle: and, the.", "Important words: Fox, Clever, Crow."], "The Fox and the Clever Crow"),
         ("Which word needs a capital? <i>we visited aunt rosa in may.</i>", ["We starts the sentence.", "Aunt Rosa is a name, May is a month."], "We, Aunt, Rosa, May")],
        ["Capitalizing every word in a title, even <i>and</i> or <i>of</i>.", "Forgetting to capitalize the last word, even when it is short: <i>What Is It For</i>.",
         "Writing months and days with small letters: <i>monday, july</i>."])
    faq = [("Which words are capitalized in a title?", "The first and last words and all important words. Short articles, conjunctions and prepositions (a, the, and, of, in, to) stay lowercase in the middle."),
           ("Are seasons capitalized?", "No. Spring, summer, fall and winter are not proper nouns, so they are lowercase unless they start a sentence."),
           ("Is 'the' capitalized in a title?", "Only when it is the first or last word of the title.")]
    return dict(code="L.3.2a", std="Capitalize appropriate words in titles.", title="Capital Letters in Titles and Names", short="Capitalization",
                meta="Free Grade 3 capitalization worksheets: capitalize book titles, names, days, months, holidays and places. 100 questions with answers (Common Core L.3.2a).",
                kb="Capitalize the important words in a title", ks="First word, last word and important words get capitals. Small words like a, of, the stay lowercase in the middle.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ commas and quotation marks
PLACES = [("Austin", "Texas"), ("Denver", "Colorado"), ("Seattle", "Washington"), ("Boston", "Massachusetts"), ("Miami", "Florida"),
          ("Phoenix", "Arizona"), ("Portland", "Oregon"), ("Chicago", "Illinois"), ("Nashville", "Tennessee"), ("Omaha", "Nebraska"),
          ("Atlanta", "Georgia"), ("Detroit", "Michigan"), ("Tulsa", "Oklahoma"), ("Reno", "Nevada"), ("Albany", "New York"),
          ("Richmond", "Virginia"), ("Madison", "Wisconsin"), ("Boise", "Idaho"), ("Raleigh", "North Carolina"), ("Salem", "Oregon")]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
SAYS = [("Let's go to the park", "."), ("I found a shiny shell", "."), ("Can we have pizza for dinner", "?"), ("Watch out for the puddle", "!"),
        ("This is my favorite book", "."), ("Where did you put my shoes", "?"), ("We won the game", "!"), ("The cookies are ready", "."),
        ("Is it going to rain today", "?"), ("Look at that rainbow", "!"), ("I will help you carry the box", "."), ("What time is lunch", "?"),
        ("My tooth fell out", "!"), ("Please close the door", "."), ("Who wants to play tag", "?"), ("The bus is here", "!"),
        ("I like your drawing", "."), ("Why is the sky blue", "?"), ("Don't touch the hot pan", "!"), ("It is my turn to read", ".")]
VERBS = {".": ["said", "explained", "told us", "whispered"], "?": ["asked", "wondered"], "!": ["shouted", "yelled", "called"]}


def u_commas_quotes(U, P):
    R = U.R

    def m_city():
        c, s = R.choice(PLACES)
        good = "%s, %s" % (c, s)
        return item_cs("Which shows the city and state correctly?<br>%s" % q("My cousin lives in ____."), good,
                    ["%s %s" % (c, s), "%s, %s" % (c, s.lower()), "%s %s," % (c, s)], "Put a comma between the city and the state: <b>%s</b>." % good)

    def m_date():
        m = R.choice(MONTHS)
        d = R.randint(1, 28)
        y = R.randint(2019, 2027)
        good = "%s %d, %d" % (m, d, y)
        return item("Which date is written correctly?", good, ["%s, %d %d" % (m, d, y), "%s %d %d" % (m, d, y), "%s %d %d," % (m, d, y)],
                    "Put a comma between the day and the year: <b>%s</b>." % good)

    def m_address():
        c, s = R.choice(PLACES)
        n = R.randint(12, 980)
        st = R.choice(["Oak Street", "Maple Avenue", "Pine Road", "River Lane", "Elm Drive", "Lake Street"])
        good = "%d %s, %s, %s" % (n, st, c, s)
        return item("Which address is written correctly in a sentence?", "Send the card to %s." % good,
                    ["Send the card to %d %s %s %s." % (n, st, c, s), "Send the card to %d, %s %s, %s." % (n, st, c, s),
                     "Send the card to %d %s, %s %s." % (n, st, c, s)], "Use commas between the street, the city and the state.")

    def m_letter():
        g = R.choice(["Dear Grandma", "Dear Aunt Rosa", "Dear Mr. Lee", "Dear Coach Kim", "Dear Ms. Patel", "Dear Uncle Ray"])
        c = R.choice(["Your friend", "Love", "Sincerely", "Your grandson", "Thank you", "With love"])
        if R.random() < 0.5:
            return item("Which greeting for a letter is written correctly?", g + ",", [g, g.replace(" ", ", ", 1) + ",", g + "."],
                        "A friendly letter greeting ends with a comma: <b>%s,</b>" % g)
        return item_cs("Which closing for a letter is written correctly?", c + ",", [c, c + ".", c.lower() + ","],
                    "A closing starts with a capital letter and ends with a comma: <b>%s,</b>" % c)

    def m_quote_end():
        s, p = R.choice(SAYS)
        n = P.next()[0]
        v = R.choice(VERBS[p])
        inner = "," if p == "." else p
        good = "“%s%s” %s %s." % (s, inner, v, n)
        bad = ["“%s.” %s %s." % (s, v, n) if p == "." else "“%s,” %s %s." % (s, v, n), "“%s”%s %s %s." % (s, inner, v, n), "%s%s %s %s." % (s, inner, v, n)]
        return item("Which sentence uses quotation marks and punctuation correctly?", good, bad,
                    "The comma (or ? or !) goes <b>inside</b> the closing quotation mark: <i>%s</i>" % good)

    def m_quote_start():
        s, p = R.choice(SAYS)
        n = P.next()[0]
        v = R.choice(VERBS[p])
        good = "%s %s, “%s%s”" % (n, v, s, p)
        bad = ["%s %s “%s%s”" % (n, v, s, p), "%s %s, “%s”%s" % (n, v, s, p), "%s %s, %s%s" % (n, v, s, p)]
        return item("Which sentence is written correctly?", good, bad,
                    "Put a comma after <i>%s</i>, then the quotation marks around the exact words, with the end mark inside." % v)

    def m_which_words():
        s, p = R.choice(SAYS)
        n = P.next()[0]
        v = R.choice(VERBS[p])
        inner = "," if p == "." else p
        full = "“%s%s” %s %s." % (s, inner, v, n)
        return item("Which words go inside the quotation marks?<br>%s" % q(("%s%s %s %s." % (s, inner, v, n))), s + inner if p != "." else s,
                    ["%s %s" % (v, n), n, "%s%s %s" % (s, inner, v)], "Only the exact words someone says go inside quotation marks: <i>%s</i>" % full)

    sets = U.sets([
        ("Cities, states and dates", [(m_city, 10), (m_date, 10)]),
        ("Addresses and letters", [(m_address, 10), (m_letter, 10)]),
        ("Quotation marks: speaker last", [(m_quote_end, 20)]),
        ("Quotation marks: speaker first", [(m_quote_start, 14), (m_which_words, 6)]),
        ("Mixed practice", [(m_city, 4), (m_date, 4), (m_quote_end, 6), (m_quote_start, 6)]),
    ])
    body = lesson(
        "<p><b>Commas</b> go:</p><ul><li>between a city and a state: <i>Austin, Texas</i></li><li>between the day and the year: <i>May 4, 2026</i></li>"
        "<li>between the parts of an address: <i>12 Oak Street, Denver, Colorado</i></li><li>after the greeting and closing of a letter: <i>Dear Grandma,</i> … <i>Love,</i></li></ul>"
        "<p><b>Quotation marks</b> go around the exact words a person says. The comma, question mark or exclamation point goes <b>inside</b> the closing mark:</p>"
        "<ul><li><i>“The bus is here!” shouted Leo.</i></li><li><i>Maya said, “Let's go to the park.”</i></li></ul>",
        [("Add punctuation: <i>Can we go now asked Ava</i>", ["Ava's exact words: Can we go now", "It is a question, so ? goes inside."], "“Can we go now?” asked Ava."),
         ("Fix the date: <i>June 9 2026</i>", ["Comma between day and year."], "June 9, 2026")],
        ["Putting the comma outside the quotation marks: <i>“I'm hungry”, said Sam.</i>", "Forgetting the comma before a quote: <i>Mom said “Wake up.”</i>",
         "Putting quotation marks around words that were not said, like <i>said Sam</i>."])
    faq = [("Where does the comma go in dialogue?", "If the speaker comes after the words, the comma goes inside the closing quotation mark: “I'm ready,” said Omar. If the speaker comes first, put a comma after said: Omar said, “I'm ready.”"),
           ("Do you need a comma between a city and a state?", "Yes: Boston, Massachusetts. In a sentence, put another comma after the state too: We drove from Boston, Massachusetts, to Maine."),
           ("Why is there a comma in a date?", "The comma separates the day from the year: July 4, 2026.")]
    return dict(code="L.3.2b, L.3.2c", std="Use commas in addresses. Use commas and quotation marks in dialogue.", title="Commas and Quotation Marks", short="Commas and quotation marks",
                meta="Free Grade 3 punctuation worksheets: commas in addresses, dates and letters, and commas and quotation marks in dialogue. 100 questions with answers (Common Core L.3.2b, L.3.2c).",
                kb="Quotation marks hold the exact words", ks="“I'm ready,” said Omar. Commas also go in Austin, Texas and May 4, 2026.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ possessives
OWN = [("dog", "bone"), ("cat", "toy"), ("girl", "backpack"), ("boy", "skateboard"), ("teacher", "desk"), ("bird", "nest"),
       ("farmer", "tractor"), ("baby", "blanket"), ("player", "helmet"), ("king", "crown"), ("bunny", "carrot"), ("pilot", "hat"),
       ("student", "notebook"), ("horse", "saddle"), ("doctor", "bag"), ("baker", "apron"), ("puppy", "collar"), ("artist", "brush"),
       ("singer", "microphone"), ("rabbit", "burrow"), ("nurse", "badge"), ("camper", "tent"), ("fox", "den"), ("bus", "driver"),
       ("princess", "castle"), ("giraffe", "neck"), ("goat", "bell"), ("coach", "whistle"), ("bee", "hive"), ("pig", "pen"),
       ("lady", "purse"), ("firefighter", "boot"), ("cow", "barn"), ("duck", "pond"), ("chef", "knife"), ("monkey", "banana"),
       ("hen", "egg"), ("swimmer", "towel"), ("sheriff", "star"), ("mail carrier", "truck")]
IRR_OWN = [("children", "books"), ("men", "coats"), ("women", "team"), ("mice", "cheese"), ("geese", "pond"), ("people", "choice"),
           ("sheep", "wool"), ("deer", "tracks"), ("children", "playground"), ("men", "locker room"), ("women", "bikes"),
           ("mice", "nest"), ("geese", "feathers"), ("people", "park"), ("oxen", "yoke"), ("children", "coats")]


def u_possessives(U, P):
    R = U.R

    def m_one():
        o, t = R.choice(OWN)
        good = "the %s's %s" % (o, t)
        pl = W.plural(o)
        return item("Which phrase means <b>the %s that belongs to one %s</b>?" % (t, o), good, ["the %ss %s" % (o, t) if not o.endswith("y") else "the %ss %s" % (o, t), "the %s' %s" % (pl, t), "the %s %s's" % (o, t)],
                    "For one owner, add <b>'s</b>: <b>%s</b>." % good)

    def m_many():
        o, t = R.choice(OWN)
        pl = W.plural(o)
        good = "the %s' %s" % (pl, W.plural(t))
        return item("Which phrase means <b>the %s that belong to many %s</b>?" % (W.plural(t), pl), good,
                    ["the %s's %s" % (o, W.plural(t)), "the %s's %s" % (pl, W.plural(t)), "the %s %s" % (pl, W.plural(t))],
                    "For a plural that ends in s, add only an apostrophe: <b>%s</b>." % good)

    def m_irr():
        o, t = R.choice(IRR_OWN)
        good = "the %s's %s" % (o, t)
        return item("Which phrase is correct?", good, ["the %s' %s" % (o, t), "the %ss' %s" % (o, t), "the %ss %s" % (o, t)],
                    "<b>%s</b> is a plural that does not end in s, so add <b>'s</b>: <b>%s</b>." % (o, good))

    def m_sentence():
        n = P.next()
        nm = n[0]
        thing = R.choice(["bike", "jacket", "lunch box", "kite", "drawing", "puppy", "scooter", "umbrella"])
        good = "%s's %s is red." % (nm, thing)
        return item("Which sentence is correct?", good, ["%ss %s is red." % (nm, thing), "%s %s's is red." % (nm, thing), "%ss' %s is red." % (nm, thing)],
                    "Add <b>'s</b> to the owner's name: <b>%s's %s</b>." % (nm, thing))

    def m_plural_or_poss():
        o, t = R.choice(OWN)
        pl = W.plural(o)
        if R.random() < 0.5:
            s_ = "We looked at the %s's %s." % (o, t)
            ans, e = "It shows that something belongs to one %s." % o, "<b>%s's</b> shows ownership by one %s." % (o, o)
        else:
            s_ = "We saw three %s at the fair." % pl
            ans, e = "It means more than one %s." % o, "<b>%s</b> is just a plural. Nothing belongs to it here, so there is no apostrophe." % pl
        ch = ["It shows that something belongs to one %s." % o, "It means more than one %s." % o,
              "It shows that something belongs to many %s." % pl, "It is a short form of two words."]
        return item("What does the underlined word show?<br>%s" % q(s_.replace(o + "'s", u(o + "'s")).replace("three " + pl, "three " + u(pl))), ans,
                    [c for c in ch if c != ans], e)

    sets = U.sets([
        ("One owner", [(m_one, 12), (m_sentence, 8)]),
        ("Many owners", [(m_many, 20)]),
        ("Plurals like children and mice", [(m_irr, 10), (m_one, 5), (m_many, 5)]),
        ("Plural or possessive?", [(m_plural_or_poss, 20)]),
        ("Mixed practice", [(m_one, 5), (m_many, 6), (m_irr, 4), (m_sentence, 5)]),
    ])
    body = lesson(
        "<p>A <b>possessive noun</b> shows who or what owns something.</p>"
        "<ul><li>One owner: add <b>'s</b>. <i>the dog's bone, Maya's bike</i></li>"
        "<li>More than one owner, plural ends in s: add only <b>'</b>. <i>the dogs' bones, the girls' team</i></li>"
        "<li>Plural that does not end in s: add <b>'s</b>. <i>the children's books, the mice's cheese</i></li></ul>"
        "<p>A plain plural has <b>no apostrophe</b>: <i>I have three dogs.</i></p>",
        [("The toys belong to many babies. Write it.", ["Plural: babies (ends in s).", "Add only an apostrophe."], "the babies' toys"),
         ("The hats belong to the men.", ["men is plural but does not end in s.", "Add 's."], "the men's hats")],
        ["Adding an apostrophe to every plural: <i>I saw two dog's.</i>", "Putting the apostrophe in the wrong place: <i>the girls's team</i>.",
         "Writing <i>childrens'</i> instead of <i>children's</i>."])
    faq = [("How do you make a plural noun possessive?", "If the plural ends in s, add an apostrophe after the s (the birds' nests). If it does not end in s, add 's (the children's toys)."),
           ("What is the difference between dogs and dog's?", "Dogs means more than one dog. Dog's means something belongs to one dog."),
           ("Does a name ending in s get 's?", "Usually yes: James's hat. Some style guides allow just an apostrophe (James' hat).")]
    return dict(code="L.3.2d", std="Form and use possessives.", title="Possessive Nouns: 's and s'", short="Possessive nouns",
                meta="Free Grade 3 possessive nouns worksheets: the dog's bone, the dogs' bones and the children's toys. 100 questions with answers (Common Core L.3.2d).",
                kb="An apostrophe shows who owns something", ks="One owner: the dog's bone. Many owners: the dogs' bones. Children's, men's, mice's.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ spelling with suffixes
TRICKY = [("because", ["becuase", "becaus", "beacause"]), ("friend", ["freind", "frend", "friand"]), ("again", ["agian", "agen", "agin"]),
          ("people", ["peeple", "peopel", "poeple"]), ("which", ["wich", "whitch", "whihc"]), ("through", ["thru", "throgh", "throuh"]),
          ("beautiful", ["beatiful", "beautifull", "butiful"]), ("different", ["diffrent", "diferent", "differant"]),
          ("believe", ["beleive", "belive", "beleeve"]), ("favorite", ["favorit", "favrite", "faverite"]), ("together", ["togather", "togeather", "togehter"]),
          ("enough", ["enuff", "enogh", "enouf"]), ("question", ["questoin", "qestion", "quesion"]), ("answer", ["anser", "answar", "ansewr"]),
          ("special", ["speshal", "specail", "speacial"]), ("February", ["Febuary", "Febrary", "Februrary"]), ("Wednesday", ["Wensday", "Wednsday", "Wendesday"]),
          ("library", ["libary", "liberry", "librery"]), ("probably", ["probly", "probaly", "probabley"]), ("surprise", ["suprise", "surprize", "surprice"]),
          ("neighbor", ["nieghbor", "nayber", "neighber"]), ("whole", ["hole", "wholle", "whol"]), ("though", ["tho", "thogh", "thoug"]),
          ("thought", ["thougt", "thot", "thougth"]), ("caught", ["cought", "caugt", "cawt"]), ("would", ["wood", "wuold", "woud"]),
          ("busy", ["bizzy", "buisy", "bisy"]), ("guess", ["gess", "guss", "gues"]), ("laugh", ["laff", "lauph", "lagh"]),
          ("eight", ["eigt", "ate", "aight"]), ("tomorrow", ["tommorow", "tomorow", "tommorrow"]), ("until", ["untill", "untell", "intil"])]


def u_suffix_spelling(U, P):
    R = U.R

    def m_ing(pool, rule):
        def f():
            v = R.choice(pool)
            g = W.ing(v)
            if v in W.DOUBLE:
                wr = [v + "ing", v + v[-1] * 2 + "ing", v + "eing"]
            elif v in W.DROP_E:
                wr = [v + "ing", v[:-1] + v[-2] + "ing", v[:-1] + "eing" if False else v[:-1] + "ign"]
                wr = [v + "ing", v[:-1] + v[-2] + "ing", v + "eing"]
            elif v in W.Y_IED:
                wr = [v[:-1] + "iing", v[:-1] + "ing", v[:-1] + "ieing"]
            else:
                wr = [v + v[-1] + "ing", v + "eing", v[:-1] + "ing"]
            return item("Add <b>-ing</b> to <b>%s</b>." % v, g, [x for x in dict.fromkeys(wr) if x != g][:3], "%s: %s → <b>%s</b>." % (rule, v, g))
        return f

    def m_ed(pool, rule):
        def f():
            v = R.choice(pool)
            g = W.past(v)
            if v in W.DOUBLE:
                wr = [v + "ed", v + v[-1] * 2 + "ed", v + "d"]
            elif v in W.DROP_E:
                wr = [v + "ed", v[:-1] + v[-2] + "ed", v + "dd"]
            elif v in W.Y_IED:
                wr = [v + "ed", v[:-1] + "ed", v[:-1] + "eed"]
            else:
                wr = [v + v[-1] + "ed", v + "d", v + "t"]
            return item("Add <b>-ed</b> to <b>%s</b>." % v, g, [x for x in dict.fromkeys(wr) if x != g][:3], "%s: %s → <b>%s</b>." % (rule, v, g))
        return f

    def m_adj():
        a = R.choice(W.ADJ_DBL + W.ADJ_Y + W.ADJ_E)
        suf = R.choice(["er", "est"])
        c, s = W.comp(a)
        g = c if suf == "er" else s
        if a in W.ADJ_DBL:
            wr = [a + suf, a + a[-1] * 2 + suf, a + "e" + suf]
        elif a in W.ADJ_Y:
            wr = [a + suf, a[:-1] + suf, a[:-1] + "ie" + suf]
        else:
            wr = [a + suf, a[:-1] + "i" + suf, a[:-1] + a[-2] + suf]
        return item("Add <b>-%s</b> to <b>%s</b>." % (suf, a), g, [x for x in dict.fromkeys(wr) if x != g][:3], "%s → <b>%s</b>." % (a, g))

    def m_tricky():
        w, bad = R.choice(TRICKY)
        return item("Which word is spelled correctly?", w, bad, "The correct spelling is <b>%s</b>." % w)

    FR = {"hop": "The bunny is ____ across the yard.", "clap": "The crowd is ____ for the band.", "skip": "The girls are ____ down the path.",
          "jog": "Dad is ____ around the park.", "nod": "The teacher is ____ her head.", "wag": "The puppy is ____ its tail.",
          "hug": "Ava is ____ her grandma.", "shop": "We are ____ for new shoes.", "chat": "The girls are ____ on the phone.",
          "bake": "Grandma is ____ bread.", "dance": "We are ____ to the music.", "smile": "The baby is ____ at me.",
          "skate": "The kids are ____ on the ice.", "hike": "We are ____ up the mountain.", "wave": "Mom is ____ goodbye.",
          "chase": "The dog is ____ the ball.", "slide": "The kids are ____ down the hill.", "bounce": "Leo is ____ the ball.",
          "carry": "Leo is ____ a big box.", "cry": "The baby is ____ in the crib.", "hurry": "We are ____ to catch the bus.",
          "study": "My sister is ____ for her test.", "dry": "Dad is ____ the dishes.", "copy": "I am ____ the words into my notebook."}

    def m_sentence():
        v = R.choice(list(FR))
        g = W.ing(v)
        if v in W.DOUBLE:
            wr = [v + "ing", v + v[-1] * 2 + "ing", v + "eing"]
        elif v in W.DROP_E:
            wr = [v + "ing", v[:-1] + v[-2] + "ing", v + "eing"]
        else:
            wr = [v[:-1] + "iing", v[:-1] + "ing", v[:-1] + "ieing"]
        return item("Which word is spelled correctly in this sentence? (base word: <b>%s</b>)<br>%s" % (v, q(FR[v])), g, wr, "%s → <b>%s</b>." % (v, g))

    sets = U.sets([
        ("Double the last letter", [(m_ing(W.DOUBLE, "Short vowel + one consonant: double it"), 10), (m_ed(W.DOUBLE, "Short vowel + one consonant: double it"), 10)]),
        ("Drop the silent e", [(m_ing(W.DROP_E, "Drop the silent e before -ing"), 10), (m_ed(W.DROP_E, "Ends in e: just add -d"), 10)]),
        ("Change y to i", [(m_ed(W.Y_IED, "Consonant + y: change y to i before -ed"), 10), (m_ing(W.Y_IED, "Keep the y before -ing"), 10)]),
        ("Adding -er and -est", [(m_adj, 20)]),
        ("Tricky words", [(m_tricky, 12), (m_sentence, 8)]),
    ])
    body = lesson(
        "<p>When you add an ending (a <b>suffix</b>) to a base word, the spelling sometimes changes.</p>"
        "<ul><li><b>Double</b> the last consonant after a short vowel: hop → ho<b>pp</b>ing, big → bi<b>gg</b>er.</li>"
        "<li><b>Drop</b> the silent e before an ending that starts with a vowel: bake → baking, nice → nicer.</li>"
        "<li><b>Change y to i</b> after a consonant: cry → cried, happy → happier. But <b>keep</b> the y before -ing: crying.</li></ul>",
        [("Add -ing to <b>skip</b>.", ["Short i, one consonant at the end.", "Double the p."], "skipping"),
         ("Add -ed to <b>carry</b>.", ["Consonant before y.", "Change y to i, add -ed."], "carried")],
        ["<i>hoping</i> and <i>hopping</i> are different words: hope + ing = hoping, hop + ing = hopping.",
         "Writing <i>criing</i>: keep the y before -ing (crying).", "Writing <i>bakeing</i>: drop the e (baking)."])
    faq = [("When do you double the last letter?", "When a short word ends in one vowel and one consonant, double the consonant before -ing, -ed, -er or -est: run → running, sad → sadder."),
           ("Why does crying keep the y?", "If you changed y to i you would get two i's (criing), so the y stays before -ing."),
           ("What are high-frequency words?", "They are words that appear very often, like because, friend and people. Many are spelled in unusual ways, so it helps to practice them.")]
    return dict(code="L.3.2e, L.3.2f", std="Use conventional spelling for high-frequency and other studied words and for adding suffixes to base words. Use spelling patterns and generalizations in writing words.",
                title="Spelling Rules for Adding Suffixes", short="Spelling with suffixes",
                meta="Free Grade 3 spelling worksheets: double the consonant, drop the silent e, change y to i, and spell tricky high-frequency words. 100 questions with answers (Common Core L.3.2e).",
                kb="Endings can change the spelling", ks="hop → hopping, bake → baking, cry → cried (but crying).",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ prefixes and suffixes
def u_affixes(U, P):
    R = U.R
    PRE = W.PREFIX_WORDS
    PMEAN = {"un": "not", "re": "again", "dis": "not", "pre": "before", "mis": "wrongly", "non": "not", "over": "too much", "sub": "under", "in": "not"}

    def m_meaning():
        p, b = R.choice(PRE)
        w = p + b
        m = W.PREFIX_MEAN[w]
        others = [W.PREFIX_MEAN[x + y] for x, y in PRE if x + y != w and y != b]
        return item("What does <b>%s</b> mean?" % w, m, R.sample(others, 3), "<b>%s-</b> means “%s,” so <b>%s</b> means “%s.”" % (p, PMEAN[p], w, m))

    def m_pmean():
        p, b = R.choice(PRE)
        opts = ["not", "again", "before", "wrongly", "too much", "under"]
        a = PMEAN[p]
        return item("What does the prefix in <b>%s</b> mean?" % (p + b), a, R.sample([o for o in opts if o != a], 3),
                    "<b>%s-</b> means “%s.”" % (p, a))

    def m_build():
        p, b = R.choice(PRE)
        w = p + b
        others = [x + b for x in ["un", "re", "dis", "pre", "mis"] if x != p]
        return item("Which word means “%s”?" % W.PREFIX_MEAN[w], w, R.sample(others, 3), "<b>%s-</b> + %s = <b>%s</b>." % (p, b, w))

    def m_smeaning():
        b, s_ = R.choice(W.SUFFIX_WORDS)
        w = W.join_suffix(b, s_)
        m = W.SUFFIX_MEAN[w]
        others = [W.SUFFIX_MEAN[W.join_suffix(x, y)] for x, y in W.SUFFIX_WORDS if y != s_ or x != b]
        others = [o for o in others if not o.endswith(b) and o != m]
        return item("What does <b>%s</b> mean?" % w, m, R.sample(others, 3), "<b>-%s</b> means “%s.”" % (s_, W.SUFFIXES[s_]))

    def m_sbuild():
        b, s_ = R.choice([x for x in W.SUFFIX_WORDS if x[1] in ("ful", "less", "er", "ly")])
        w = W.join_suffix(b, s_)
        others = [W.join_suffix(b, x) for x in ["ful", "less", "ly", "er", "ness"] if x != s_]
        return item("Which word means “%s”?" % W.SUFFIX_MEAN[w], w, R.sample(others, 3), "%s + <b>-%s</b> = <b>%s</b>." % (b, s_, w))

    def m_sent():
        rows = [("The puppy was so ____ that it chewed every shoe.", "playful", ["playless", "replay", "player"]),
                ("Be ____ when you carry the eggs.", "careful", ["careless", "uncare", "carer"]),
                ("Please ____ the oven before you bake.", "preheat", ["misheat", "unheat", "heatful"]),
                ("I ____ the word, so I fixed it.", "misspelled", ["prespelled", "unspelled", "spellful"]),
                ("The firefighter was ____ in the smoke.", "fearless", ["fearful", "refear", "unfear"]),
                ("Can you ____ the story for your sister?", "retell", ["mistell", "untell", "teller"]),
                ("The magician made the coin ____.", "disappear", ["reappearful", "preappear", "misappear"]),
                ("It is ____ to cheat in a game.", "unfair", ["refair", "fairful", "prefair"]),
                ("The broken glass was ____ but it did not hurt.", "harmless", ["harmful", "reharm", "unharm"]),
                ("My jacket is ____, so mud is no problem.", "washable", ["washless", "rewashful", "miswash"]),
                ("The ____ played a song on the guitar.", "singer", ["singless", "resing", "singful"]),
                ("We had to ____ the tent after the wind knocked it down.", "rebuild", ["unbuild", "misbuild", "prebuild"]),
                ("Owen felt ____ after he lost the game.", "hopeless", ["hopeful", "rehope", "unhope"]),
                ("Mia was ____ for the birthday gift.", "thankful", ["thankless", "unthank", "rethank"])]
        s_, a, w = R.choice(rows)
        return item("Which word best completes the sentence?<br>%s" % q(s_), a, w, "<b>%s</b> makes sense here." % a)

    sets = U.sets([
        ("Prefixes un-, re-, dis-", [(m_pmean, 8), (m_meaning, 12)]),
        ("Prefixes pre-, mis- and more", [(m_build, 12), (m_meaning, 8)]),
        ("Suffixes -ful, -less, -ly", [(m_smeaning, 12), (m_sbuild, 8)]),
        ("Suffixes -er, -able, -ness", [(m_smeaning, 12), (m_sbuild, 8)]),
        ("Use the word", [(m_sent, 12), (m_meaning, 4), (m_smeaning, 4)]),
    ])
    body = lesson(
        "<p>A <b>prefix</b> is added to the beginning of a word. A <b>suffix</b> is added to the end. Each one changes the meaning.</p>"
        "<ul><li><b>un-, dis-, non-</b> = not (unhappy, dislike) · <b>re-</b> = again (reread) · <b>pre-</b> = before (preheat) · <b>mis-</b> = wrongly (misspell)</li>"
        "<li><b>-ful</b> = full of (helpful) · <b>-less</b> = without (fearless) · <b>-ly</b> = in a … way (slowly) · <b>-er</b> = a person who (teacher) · <b>-able</b> = can be (washable)</li></ul>"
        "<p>To find the meaning, take the word apart: <b>re + paint</b> = paint again.</p>",
        [("What does <b>careless</b> mean?", ["care + less", "-less means without."], "without care"),
         ("Which word means “to read wrongly”?", ["wrongly = mis-", "mis + read"], "misread")],
        ["Mixing up -ful and -less: <i>careful</i> (with care) is the opposite of <i>careless</i> (without care).",
         "Thinking every word that starts with re- has a prefix: <i>ready</i> is not re + ady.", "Mixing up pre- (before) and re- (again)."])
    faq = [("What is a prefix?", "A prefix is a word part added to the beginning of a base word. It changes the meaning: un + kind = unkind (not kind)."),
           ("What is a suffix?", "A suffix is a word part added to the end of a base word: help + ful = helpful (full of help)."),
           ("What are the most common prefixes?", "un-, re-, in- and dis- are the most common prefixes in English.")]
    return dict(code="L.3.4b", std="Determine the meaning of the new word formed when a known affix is added to a known word (e.g., agreeable/disagreeable, comfortable/uncomfortable, care/careless, heat/preheat).",
                title="Prefixes and Suffixes", short="Prefixes and suffixes",
                meta="Free Grade 3 prefixes and suffixes worksheets: un-, re-, dis-, pre-, mis-, -ful, -less, -ly, -er and -able. 100 questions with answers (Common Core L.3.4b).",
                kb="Word parts change the meaning", ks="re + read = read again. care + less = without care.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ root words
def u_root_words(U, P):
    R = U.R
    INFL = ["ed", "ing", "s"]

    def derived():
        k = R.randint(0, 2)
        if k == 0:
            p, b = R.choice([x for x in W.PREFIX_WORDS if x[1] in ("lock", "tie", "pack", "wrap", "read", "write", "fill", "build", "paint",
                                                                  "heat", "play", "use", "start", "visit", "like", "agree", "appear", "obey",
                                                                  "connect", "trust", "pay", "wash", "spell", "place", "count", "behave", "view")])
            suf = R.choice(INFL)
            if suf == "ed":
                tail = W.past(b)
                if tail in ("read", "wrote", "built", "paid"):
                    tail = b + "s"
            elif suf == "ing":
                tail = W.ing(b)
            else:
                tail = W.third(b)
            return p + tail, b, [p + b, tail, p]
        if k == 1:
            b, s_ = R.choice(W.SUFFIX_WORDS)
            w = W.join_suffix(b, s_)
            if s_ in ("ful", "less") and R.random() < 0.5:
                w2 = w + "ly"
                return w2, b, [w, s_ + "ly", b + "l"]
            sib = [W.join_suffix(b, y) for x, y in W.SUFFIX_WORDS if x == b and y != s_]
            return w, b, [s_, w, sib[0] if sib else W.third(b)]
        p, b = R.choice([x for x in W.PREFIX_WORDS if x[1] in ("happy", "kind", "safe", "fair", "lucky", "honest", "loyal", "even", "clear")])
        w = p + b + ("ness" if b not in ("honest", "loyal") else "ly")
        if b == "happy":
            w = p + "happiness"
        if b == "lucky":
            w = p + "luckily"
        root = {"happy": "happy", "lucky": "lucky"}.get(b, b)
        return w, root, [p + b, p, w[len(p):]]

    def m_root():
        w, r, wr = derived()
        wr = [x for x in dict.fromkeys(wr) if x != r and x != w]
        if len(wr) < 3:
            return None
        return item("What is the root word (base word) of <b>%s</b>?" % w, r, wr[:3], "Take off the prefix and the suffix: <b>%s</b> → <b>%s</b>." % (w, r))

    FAM = {"help": ["helpful", "helper", "helpless", "unhelpful"], "care": ["careful", "careless", "carefully", "uncaring"],
           "play": ["player", "replay", "playful", "playground"], "paint": ["painter", "repaint", "painting", "painted"],
           "kind": ["kindness", "unkind", "kindly", "kinder"], "read": ["reader", "reread", "readable", "misread"],
           "use": ["useful", "useless", "reuse", "user"], "teach": ["teacher", "reteach", "teaching", "taught"],
           "hope": ["hopeful", "hopeless", "hoping", "hopefully"], "fair": ["unfair", "fairly", "fairness", "fairer"],
           "agree": ["disagree", "agreement", "agreeable", "agreed"], "build": ["builder", "rebuild", "building", "built"],
           "color": ["colorful", "colorless", "recolor", "coloring"], "safe": ["unsafe", "safely", "safety", "safer"],
           "joy": ["joyful", "enjoy", "joyfully", "joyous"], "friend": ["friendly", "friendship", "unfriendly", "friendless"],
           "comfort": ["comfortable", "uncomfortable", "comforting", "discomfort"], "appear": ["disappear", "appearance", "reappear", "appeared"]}

    def m_family():
        r = R.choice(list(FAM))
        w1, w2 = R.sample(FAM[r], 2)
        others = [x for k, v in FAM.items() if k != r for x in v]
        return item("Which word has the same root as <b>%s</b>?" % w1, w2, R.sample(others, 3), "<b>%s</b> and <b>%s</b> both have the root <b>%s</b>." % (w1, w2, r))

    def m_odd():
        r = R.choice(list(FAM))
        three = R.sample(FAM[r], 3)
        other = R.choice([x for k, v in FAM.items() if k != r for x in v])
        return item("Which word does <b>not</b> have the same root as the others?", other, three,
                    "%s all come from <b>%s</b>. <b>%s</b> does not." % (", ".join(three), r, other))

    def m_use():
        r = R.choice(list(FAM))
        w = R.choice(FAM[r])
        others = [k for k in FAM if k != r]
        return item("<b>%s</b> is built on which root word?" % w, r, R.sample(others, 3), "<b>%s</b> comes from <b>%s</b>." % (w, r))

    sets = U.sets([
        ("Find the root word", [(m_root, 20)]),
        ("More root words", [(m_root, 12), (m_use, 8)]),
        ("Word families", [(m_family, 20)]),
        ("Which one does not belong?", [(m_odd, 20)]),
        ("Mixed practice", [(m_root, 8), (m_family, 6), (m_use, 6)]),
    ])
    body = lesson(
        "<p>The <b>root word</b> (or base word) is the main part of a word. Prefixes and suffixes are added to it.</p>"
        "<p>To find it, take off the parts at the beginning and the end: <b>un</b>-lock-<b>ed</b> → <b>lock</b>, care-<b>ful</b>-<b>ly</b> → <b>care</b>.</p>"
        "<p>Words with the same root are a <b>word family</b>. They share part of their meaning: help, helper, helpful, helpless.</p>"
        "<p>Watch for spelling changes: happ<b>i</b>ness comes from happy, and baker comes from bake.</p>",
        [("What is the root of <b>repainted</b>?", ["Take off re-.", "Take off -ed."], "paint"),
         ("Which word has the same root as <b>player</b>: replay, plate, plan?", ["player = play + er", "replay = re + play"], "replay")],
        ["Taking off letters that are part of the root: <i>ready</i> is not re + ady.", "Forgetting that the root's spelling can change: happiness → happy.",
         "Thinking words that look alike share a root: <i>plane</i> is not in the family of <i>plan</i>."])
    faq = [("What is a root word?", "A root word is the base of a longer word. In unhelpful, the root is help."),
           ("Why are root words useful?", "If you know the root, you can often figure out the meaning of a new word: re + build means build again."),
           ("Is a root word the same as a base word?", "In Grade 3 the words are used the same way. Later, students learn Greek and Latin roots that cannot stand alone, like port (carry) in transport.")]
    return dict(code="L.3.4c", std="Use a known root word as a clue to the meaning of an unknown word with the same root (e.g., company, companion).",
                title="Root Words and Word Families", short="Root words",
                meta="Free Grade 3 root words worksheets: find the base word in unlocked, carefully and helpers, and match word families. 100 questions with answers (Common Core L.3.4c).",
                kb="The root word is the heart of the word", ks="Take off prefixes and suffixes: un-lock-ed → lock. Word families share a root.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ context clues
# (sentence with the word in <u>, word, meaning, a tempting wrong meaning, a word that could replace it)
CTX = [("The desert was so <u>arid</u> that no grass could grow.", "arid", "very dry", "very cold", "dry"),
       ("After the long race, Leo was <u>famished</u> and ate three sandwiches.", "famished", "very hungry", "very fast", "starving"),
       ("The kitten was <u>timid</u> and hid under the bed when visitors came.", "timid", "shy and easily scared", "small and fluffy", "shy"),
       ("The <u>enormous</u> whale was longer than our school bus.", "enormous", "very large", "very loud", "huge"),
       ("Please <u>conceal</u> the gift so Mom does not see it.", "conceal", "hide", "open", "hide"),
       ("The room was so <u>cluttered</u> that I could not find my shoes under all the toys and clothes.", "cluttered", "messy and full of things", "dark and quiet", "messy"),
       ("Nora was <u>elated</u> when she won the spelling bee; she jumped and cheered.", "elated", "very happy", "very tired", "thrilled"),
       ("The path was <u>slick</u> with ice, so we walked carefully.", "slick", "slippery", "bumpy", "slippery"),
       ("The old bridge was <u>fragile</u>, so only one person could cross at a time.", "fragile", "easily broken", "very long", "delicate"),
       ("We heard a <u>faint</u> sound, so quiet that we almost missed it.", "faint", "weak and hard to notice", "very loud", "soft"),
       ("The team was <u>victorious</u> and carried home the trophy.", "victorious", "having won", "having lost", "winning"),
       ("The baby was <u>drowsy</u>, rubbing her eyes and yawning.", "drowsy", "sleepy", "hungry", "sleepy"),
       ("Sam was <u>reluctant</u> to jump in the cold lake, so he waited on the dock.", "reluctant", "not wanting to do something", "excited to do something", "unwilling"),
       ("The scientist will <u>examine</u> the rock closely with a magnifying glass.", "examine", "look at carefully", "throw away", "inspect"),
       ("The storm left the town <u>soggy</u>; every yard was full of puddles.", "soggy", "very wet", "very windy", "soaked"),
       ("Grandpa is <u>frugal</u>; he saves money and never buys things he does not need.", "frugal", "careful with money", "very rich", "thrifty"),
       ("The music was so <u>soothing</u> that the baby fell asleep.", "soothing", "calming", "exciting", "calming"),
       ("The fox was <u>sly</u> and tricked the crow into dropping its cheese.", "sly", "clever and tricky", "slow and lazy", "tricky"),
       ("Maya will <u>assist</u> the teacher by handing out the papers.", "assist", "help", "watch", "help"),
       ("The water in the pond was <u>murky</u>, so we could not see the fish.", "murky", "dark and cloudy", "clear and clean", "cloudy"),
       ("The puppy was so <u>exhausted</u> after playing all day that it slept for hours.", "exhausted", "very tired", "very playful", "worn out"),
       ("Our class will <u>construct</u> a model bridge out of craft sticks.", "construct", "build", "break", "build"),
       ("The <u>vast</u> ocean stretched as far as we could see.", "vast", "very wide and large", "very deep and dark", "huge"),
       ("Ben was <u>furious</u> when his brother broke his model plane; his face turned red.", "furious", "very angry", "very sad", "angry"),
       ("The <u>brief</u> rain shower lasted only two minutes.", "brief", "short", "heavy", "short"),
       ("The cookies were <u>scrumptious</u>, and everyone asked for more.", "scrumptious", "delicious", "burned", "tasty"),
       ("Ella <u>gazed</u> at the stars for a long time, not taking her eyes off them.", "gazed", "looked at for a long time", "looked away quickly", "stared"),
       ("The streets were <u>deserted</u>; there was no one in sight.", "deserted", "empty", "crowded", "empty"),
       ("The cheetah is <u>swift</u>; it can run faster than a car on a city street.", "swift", "fast", "spotted", "quick"),
       ("Owen made a <u>blunder</u> when he put salt in the cake instead of sugar.", "blunder", "a silly mistake", "a good idea", "mistake"),
       ("We must <u>depart</u> at seven o'clock, or we will miss the train.", "depart", "leave", "arrive", "leave"),
       ("The ancient castle was built more than eight hundred years ago.", "ancient", "very old", "very tall", "old"),
       ("The child was <u>curious</u> and asked questions about everything she saw.", "curious", "wanting to know or learn", "afraid of new things", "interested"),
       ("The <u>gigantic</u> pumpkin was too heavy for ten people to lift.", "gigantic", "extremely big", "very orange", "huge"),
       ("Luis was <u>courteous</u>; he held the door and said thank you.", "courteous", "polite", "rude", "polite"),
       ("The lemonade was so <u>sour</u> that Kai made a face and added sugar.", "sour", "having a sharp, tart taste", "very cold", "tart"),
       ("The hikers were <u>weary</u> after climbing all morning and needed to rest.", "weary", "tired", "lost", "tired"),
       ("The library is a <u>tranquil</u> place where people read quietly.", "tranquil", "calm and quiet", "busy and loud", "peaceful"),
       ("The magician seemed to <u>vanish</u> in a puff of smoke.", "vanish", "disappear", "dance", "disappear"),
       ("The paper was <u>crumpled</u> into a ball, so I smoothed it out.", "crumpled", "crushed into wrinkles", "torn in half", "wrinkled"),
       ("The kind girl <u>donated</u> her old books to the library for other kids to read.", "donated", "gave as a gift", "sold", "gave"),
       ("The fog was so <u>dense</u> that we could not see the house next door.", "dense", "thick", "thin", "thick"),
       ("Chloe was <u>anxious</u> about the test and could not sleep the night before.", "anxious", "worried", "bored", "nervous"),
       ("The clown wore <u>ridiculous</u> shoes that were three feet long.", "ridiculous", "silly and funny", "brand new", "silly"),
       ("The squirrel will <u>gather</u> nuts and store them for the winter.", "gather", "collect", "eat", "collect"),
       ("The tiny bug was barely <u>visible</u>; we needed a magnifying glass to see it.", "visible", "able to be seen", "able to fly", "seen"),
       ("Dad had to <u>repair</u> the fence after the storm knocked it down.", "repair", "fix", "paint", "fix"),
       ("The sunflower is <u>immense</u>, taller than the garage roof.", "immense", "very large", "very bright", "huge"),
       ("Ava was <u>generous</u> and shared her snack with everyone at the table.", "generous", "happy to give and share", "very hungry", "giving"),
       ("The rabbit was <u>cautious</u>; it looked all around before it left its hole.", "cautious", "careful", "brave", "careful")]
CTX += [("The parrot could <u>mimic</u> my voice and say “hello” just like me.", "mimic", "copy", "scare", "copy"),
        ("The lost puppy <u>trembled</u> in the rain, shaking from head to tail.", "trembled", "shook", "barked", "shook"),
        ("The <u>rapid</u> river carried our leaf boat away in seconds.", "rapid", "fast", "muddy", "fast"),
        ("Mom asked us to <u>tidy</u> our room by putting away every toy.", "tidy", "make neat", "make bigger", "clean"),
        ("The <u>startled</u> cat jumped straight up when the door slammed.", "startled", "suddenly surprised", "very sleepy", "surprised"),
        ("We had to <u>postpone</u> the picnic until next week because of the rain.", "postpone", "put off until later", "cancel forever", "delay"),
        ("The <u>fierce</u> wind tore branches off the trees.", "fierce", "strong and wild", "warm and gentle", "wild"),
        ("Grandma has a <u>vivid</u> memory of her first day of school; she remembers every detail.", "vivid", "clear and bright", "sad and gray", "clear"),
        ("The bread was <u>stale</u>, hard and dry because it was a week old.", "stale", "old and dry", "warm and fresh", "dry"),
        ("Kai <u>hesitated</u> at the edge of the pool before he finally jumped.", "hesitated", "paused because he was not sure", "jumped right away", "paused"),
        ("The book was so <u>dull</u> that I fell asleep after two pages.", "dull", "boring", "exciting", "boring"),
        ("The children were <u>eager</u> to open their presents and could hardly wait.", "eager", "excited and wanting to", "afraid to", "excited"),
        ("Our dog is very <u>loyal</u>; he follows me everywhere and waits for me after school.", "loyal", "faithful", "lazy", "faithful"),
        ("We <u>observed</u> the caterpillar every day and wrote what we saw in a journal.", "observed", "watched carefully", "touched gently", "watched"),
        ("The <u>steep</u> hill was so hard to climb that we stopped to rest three times.", "steep", "rising sharply", "flat and low", "sharp"),
        ("The kitten was <u>content</u>, purring softly in a warm patch of sun.", "content", "happy and satisfied", "hungry and upset", "satisfied"),
        ("The heavy rain caused the river to <u>overflow</u> and cover the road.", "overflow", "spill over the edges", "dry up", "flood"),
        ("Leo was <u>baffled</u> by the riddle and could not figure out the answer.", "baffled", "confused", "amused", "puzzled"),
        ("The bakery smelled <u>delightful</u>, like fresh bread and cinnamon.", "delightful", "very pleasant", "very strange", "lovely"),
        ("The bridge is <u>sturdy</u> enough to hold a heavy truck.", "sturdy", "strong", "narrow", "strong")]
CTX[31] = ("The <u>ancient</u> castle was built more than eight hundred years ago.", "ancient", "very old", "very tall", "old")


def u_context_clues(U, P):
    R = U.R
    meanings = [r[2] for r in CTX]
    syns = list(dict.fromkeys(r[4] for r in CTX))

    def m_mean():
        s_, w, m, trick, syn = R.choice(CTX)
        others = sorted(set(x for x in meanings if x not in (m, trick)))
        return item("Use context clues. What does <b>%s</b> mean?<br>%s" % (w, q(s_)), m, [trick] + R.sample(others, 2),
                    "The other words in the sentence show that <b>%s</b> means “%s.”" % (w, m))

    def m_syn():
        s_, w, m, trick, syn = R.choice(CTX)
        others = [x for x in syns if x != syn and x not in m]
        return item("Which word could replace <b>%s</b> in the sentence?<br>%s" % (w, q(s_)), syn, R.sample(others, 3),
                    "<b>%s</b> means “%s,” so <b>%s</b> fits." % (w, m, syn))

    sets = U.sets([
        ("Clues in the sentence", [(m_mean, 20)]),
        ("Find a word that fits", [(m_syn, 20)]),
        ("More clues", [(m_mean, 20)]),
        ("Same meaning", [(m_syn, 20)]),
        ("Mixed practice", [(m_mean, 10), (m_syn, 10)]),
    ])
    body = lesson(
        "<p>When you meet a word you do not know, read the words around it. They are <b>context clues</b>.</p>"
        "<ul><li><b>Definition</b>: the sentence tells what it means. <i>The room was cluttered, full of toys and clothes.</i></li>"
        "<li><b>Example</b>: the sentence shows it. <i>Luis was courteous; he held the door and said thank you.</i></li>"
        "<li><b>Cause and effect</b>: <i>The path was slick with ice, so we walked carefully.</i></li>"
        "<li><b>Opposite</b>: <i>The streets were deserted; there was no one in sight.</i></li></ul>"
        "<p>Then try your meaning in the sentence. Does it make sense?</p>",
        [("<i>The desert was so arid that no grass could grow.</i> What does arid mean?", ["Clue: no grass could grow.", "Plants cannot grow without water."], "very dry"),
         ("<i>The hikers were weary and needed to rest.</i>", ["Clue: needed to rest.", "People rest when they are tired."], "tired")],
        ["Guessing from how the word looks instead of reading the whole sentence.", "Picking a meaning that is true about the topic but does not fit the clue.",
         "Not checking: put your meaning in place of the word and read the sentence again."])
    faq = [("What are context clues?", "Context clues are hints in the words and sentences around an unknown word that help you figure out its meaning."),
           ("What kinds of context clues are there?", "Definitions, examples, synonyms, antonyms (opposites) and cause-and-effect clues."),
           ("What should I do if context clues are not enough?", "Look for a root word, prefix or suffix you know, or check a dictionary or glossary.")]
    return dict(code="L.3.4a", std="Use sentence-level context as a clue to the meaning of a word or phrase.", title="Context Clues", short="Context clues",
                meta="Free Grade 3 context clues worksheets: use the words around an unknown word to find its meaning. 100 practice questions with answers (Common Core L.3.4a).",
                kb="The words around a word give clues", ks="Read the whole sentence, find the clue, then test your meaning in the sentence.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ literal and nonliteral
LIT_WRONG = ["Real cats and dogs are falling from the sky.", "I want to eat a whole horse.", "That test was made of cake.",
             "Grandpa is standing under a rain cloud.", "Hold the reins of your horses.", "Mom has real eyes on the back of her head.",
             "Ella opened a bag and a cat jumped out.", "Please break your leg in the play.", "Ravi was sitting on a cloud.",
             "My little brother is a bird.", "Owen's heart is made of gold.", "Let's hit our books with our hands.",
             "Nora's feet were cold.", "The bike cost one arm and one leg.", "We are all sitting in one boat.",
             "Put your eye on your sister.", "Zoe is made of ears.", "Clocks have wings.", "The noise pushes me up the wall.",
             "Kai is a bee.", "The classroom had zoo animals in it.", "Ben dropped a bag of beans.", "Mia's skin turned blue.",
             "You hit a nail with a hammer.", "Sam's thumb is green.", "I will give you my hand to keep.",
             "The baby was a feather.", "Lily turned into a mouse.", "My feet are hurting someone.", "We cried tears because we were bored.",
             "Jack is pulling on your leg.", "Someone gave away the last piece of straw.", "Grace broke into pieces.",
             "The coach's hat flew off.", "Let's name the day.", "The car was made of ice.", "Chloe's room is a home for pigs.",
             "Eli swallowed butterflies.", "My blood turned into ice water.", "That idea came from outer space."]


def u_figurative(U, P):
    R = U.R
    ID = list(zip(W.IDIOMS, LIT_WRONG))
    means = [m for (s, m), l in ID]

    def m_mean():
        (s_, m), lw = R.choice(ID)
        others = [x for x in means if x != m]
        return item("What does this sentence really mean?<br>%s" % q(s_), m, [lw] + R.sample(others, 2),
                    "This is nonliteral language. The words do not mean exactly what they say: it means “%s”" % m)

    def m_nonlit():
        (s_, m), lw = R.choice(ID)
        return item("Which sentence uses <b>nonliteral</b> language?", s_, R.sample(W.LITERAL, 3),
                    "<i>%s</i> does not mean exactly what the words say. It means: %s" % (s_, m))

    def m_lit():
        l_ = R.choice(W.LITERAL)
        return item("Which sentence is <b>literal</b> (it means exactly what it says)?", l_, [s for (s, m), lw in R.sample(ID, 3)],
                    "<i>%s</i> means exactly what it says. The others are expressions." % l_)

    def m_which():
        (s_, m), lw = R.choice(ID)
        others = [s for (s, mm), l in ID if mm != m]
        return item("Which sentence means “%s”" % m, s_, R.sample(others, 3), "<i>%s</i> is an expression that means %s" % (s_, m[0].lower() + m[1:]))

    sets = U.sets([
        ("Literal or nonliteral?", [(m_nonlit, 12), (m_lit, 8)]),
        ("What does it really mean?", [(m_mean, 20)]),
        ("Find the expression", [(m_which, 20)]),
        ("More expressions", [(m_mean, 10), (m_which, 10)]),
        ("Mixed practice", [(m_nonlit, 6), (m_lit, 6), (m_mean, 4), (m_which, 4)]),
    ])
    body = lesson(
        "<p><b>Literal</b> language means exactly what the words say: <i>It is raining hard.</i></p>"
        "<p><b>Nonliteral</b> language uses words in a different way to make a picture in your mind: <i>It is raining cats and dogs.</i> No animals are falling. It means it is raining very hard.</p>"
        "<p>Ask: Could this really happen? If not, look for the meaning behind the words. Expressions like this are called <b>idioms</b>. Comparisons with <i>like</i> or <i>as</i> (<i>as busy as a bee</i>) are <b>similes</b>.</p>",
        [("<i>That test was a piece of cake.</i>", ["A test is not cake.", "Cake is easy to eat, so the test was easy."], "The test was very easy."),
         ("<i>I will give you a hand.</i>", ["Nobody gives away a hand.", "A hand can help you carry or do things."], "I will help you.")],
        ["Reading an idiom word for word and picturing the literal meaning.", "Thinking every unusual sentence is nonliteral: <i>The dog dug a hole</i> is literal.",
         "Mixing up the meaning with the words: <i>feeling blue</i> is about feelings, not colors."])
    faq = [("What is the difference between literal and nonliteral language?", "Literal language means exactly what it says. Nonliteral (figurative) language means something different from the exact words, like 'a piece of cake' meaning easy."),
           ("What is an idiom?", "An idiom is a group of words with a meaning you cannot get from the single words, like 'let the cat out of the bag' (tell a secret)."),
           ("Is a simile nonliteral?", "Yes. 'As light as a feather' does not mean the thing is a feather; it means it weighs very little.")]
    return dict(code="L.3.5a", std="Distinguish the literal and nonliteral meanings of words and phrases in context (e.g., take steps).",
                title="Literal and Nonliteral Language (Idioms)", short="Literal and nonliteral language",
                meta="Free Grade 3 literal and nonliteral language worksheets: idioms like a piece of cake and raining cats and dogs. 100 questions with answers (Common Core L.3.5a).",
                kb="Nonliteral words do not mean exactly what they say", ks="It is raining cats and dogs = it is raining very hard. Ask: could this really happen?",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ shades of meaning
SCALES = [("temperature", "coldest", "hottest", ["freezing", "cold", "cool", "warm", "hot", "scorching"]),
          ("size", "smallest", "biggest", ["microscopic", "tiny", "small", "big", "huge", "gigantic"]),
          ("speed", "slowest", "fastest", ["crawl", "stroll", "walk", "jog", "run", "sprint"]),
          ("sound", "quietest", "loudest", ["silent", "quiet", "loud", "deafening"]),
          ("wetness", "driest", "wettest", ["dry", "damp", "wet", "soaked"]),
          ("anger", "calmest", "angriest", ["calm", "annoyed", "angry", "furious"]),
          ("fear", "calmest", "most scared", ["calm", "nervous", "scared", "terrified"]),
          ("happiness", "saddest", "happiest", ["miserable", "sad", "glad", "thrilled"]),
          ("wind", "gentlest", "strongest", ["still", "breezy", "windy", "stormy"]),
          ("how good", "worst", "best", ["awful", "bad", "good", "great", "fantastic"]),
          ("how much you like it", "least", "most", ["hate", "dislike", "like", "love", "adore"]),
          ("how sure you are", "least sure", "most sure", ["wondered", "suspected", "believed", "knew"]),
          ("voice", "quietest", "loudest", ["whisper", "say", "shout", "scream"]),
          ("laughing", "smallest", "biggest", ["smile", "giggle", "laugh", "roar"]),
          ("tiredness", "least tired", "most tired", ["rested", "tired", "exhausted"])]
LADDER3 = [l for l in W.LADDERS]


def u_shades(U, P):
    R = U.R

    def m_end(top):
        def f():
            name, lo, hi, xs = R.choice(SCALES)
            if len(xs) < 4:
                return None
            idx = sorted(R.sample(range(len(xs)), 4))
            pick = [xs[i] for i in idx]
            ans = pick[-1] if top else pick[0]
            return item("These words are about %s. Which word shows the <b>%s</b>?" % (name, hi if top else lo), ans, [x for x in pick if x != ans],
                        "From %s to %s: %s." % (lo, hi, " → ".join(pick)))
        return f

    def m_order():
        name, lo, hi, xs = R.choice(SCALES)
        k = 3 if len(xs) == 3 else R.choice([3, 4])
        idx = sorted(R.sample(range(len(xs)), k))
        good = [xs[i] for i in idx]
        perms = set()
        while len(perms) < 3:
            p_ = good[:]
            R.shuffle(p_)
            if p_ != good:
                perms.add(", ".join(p_))
        return item("Put the words in order from <b>%s</b> to <b>%s</b>." % (lo, hi), ", ".join(good), sorted(perms), "The order is %s." % ", ".join(good))

    def m_ladder():
        lad = R.choice(LADDER3)
        good = ", ".join(lad)
        perms = set()
        while len(perms) < 3:
            p_ = lad[:]
            R.shuffle(p_)
            if p_ != lad:
                perms.add(", ".join(p_))
        return item("These words have similar meanings. Put them in order from the <b>weakest</b> to the <b>strongest</b>.", good, sorted(perms),
                    "%s is the weakest and %s is the strongest." % (lad[0], lad[-1]))

    def m_strong():
        lad = R.choice(LADDER3)
        other = R.sample([l for l in LADDER3 if l != lad], 3)
        return item("Which word is <b>stronger</b> than <b>%s</b>?" % lad[0], R.choice(lad[1:]), [R.choice(o) for o in other],
                    "<b>%s</b> → %s." % (lad[0], " → ".join(lad[1:])))

    def m_fit():
        rows = [("The soup was so ____ that it burned my tongue.", "scorching", ["cool", "warm", "chilly"]),
                ("The baby is sleeping, so please ____.", "whisper", ["shout", "scream", "yell"]),
                ("Kai was so ____ after the marathon that he fell asleep on the couch.", "exhausted", ["rested", "awake", "lively"]),
                ("The ant was ____ next to the elephant.", "tiny", ["huge", "gigantic", "enormous"]),
                ("My socks were ____ after I stepped in the deep puddle.", "soaked", ["dry", "damp", "dusty"]),
                ("Dad was ____ when the puppy chewed his new shoes.", "furious", ["calm", "pleased", "relaxed"]),
                ("I only ____ at the clock; I did not have time to read it carefully.", "glanced", ["stared", "gazed", "studied"]),
                ("The hungry dog ____ its dinner in five seconds.", "gobbled", ["nibbled", "tasted", "sniffed"]),
                ("We ____ along the beach, taking our time.", "strolled", ["sprinted", "raced", "dashed"]),
                ("The tea was too hot, so I took a tiny ____.", "sip", ["gulp", "chug", "swallow"]),
                ("Nora was ____ when she won first prize.", "thrilled", ["miserable", "bored", "upset"]),
                ("The crowd let out a ____ cheer when the team scored.", "deafening", ["silent", "quiet", "soft"]),
                ("It was only a light ____, so we did not need umbrellas.", "drizzle", ["downpour", "storm", "flood"]),
                ("The runner ____ the last few meters to win the race.", "sprinted", ["strolled", "crawled", "wandered"]),
                ("I ____ the answer for sure because I checked it twice.", "knew", ["wondered", "suspected", "guessed"]),
                ("The puppy ____ at the treat, taking very small bites.", "nibbled", ["gobbled", "gulped", "devoured"])]
        s_, a, w = R.choice(rows)
        return item("Which word fits the sentence best?<br>%s" % q(s_), a, w, "The clue in the sentence shows that <b>%s</b> is the best fit." % a)

    sets = U.sets([
        ("Strongest and weakest", [(m_end(True), 10), (m_end(False), 10)]),
        ("Put them in order", [(m_order, 20)]),
        ("Word ladders", [(m_ladder, 20)]),
        ("Choose the best word", [(m_fit, 14), (m_strong, 6)]),
        ("Mixed practice", [(m_end(True), 6), (m_order, 6), (m_ladder, 4), (m_strong, 4)]),
    ])
    body = lesson(
        "<p>Some words mean almost the same thing, but one is <b>stronger</b> than another. These are <b>shades of meaning</b>.</p>"
        "<ul><li>warm → hot → scorching</li><li>whisper → say → shout → scream</li><li>nibble → eat → gobble</li>"
        "<li>wondered → suspected → believed → knew (from not sure to sure)</li></ul>"
        "<p>Writers choose the word that fits best. <i>The soup was scorching</i> tells more than <i>The soup was hot</i>.</p>",
        [("Order from weakest to strongest: <i>stare, glance, look</i>", ["A glance is quick.", "A stare is long."], "glance, look, stare"),
         ("Which word fits? <i>The hungry dog ____ its food in five seconds.</i>", ["Five seconds: very fast.", "Strongest eating word."], "gobbled")],
        ["Thinking words with similar meanings are exactly the same.", "Reading an order backward: check which end the question asks for.",
         "Choosing a strong word when the sentence gives a gentle clue (a tiny sip, not a gulp)."])
    faq = [("What are shades of meaning?", "Shades of meaning are small differences between words that mean almost the same thing, like cool, cold and freezing."),
           ("Why do shades of meaning matter?", "They help writers choose the exact word and help readers understand how strong a feeling or action is."),
           ("How can I practice?", "Make a word ladder: write words with similar meanings from weakest to strongest, like glad, happy, thrilled.")]
    return dict(code="L.3.5c", std="Distinguish shades of meaning among related words that describe states of mind or degrees of certainty (e.g., knew, believed, suspected, heard, wondered).",
                title="Shades of Meaning", short="Shades of meaning",
                meta="Free Grade 3 shades of meaning worksheets: order words like warm, hot and scorching, and choose the best word. 100 questions with answers (Common Core L.3.5c).",
                kb="Some words are stronger than others", ks="warm → hot → scorching. whisper → say → shout. Pick the word that fits best.",
                body=body, faq=faq, sets=sets)


UNITS = [("capitalization", 9, u_capitalization), ("commas-and-quotation-marks", 10, u_commas_quotes), ("possessive-nouns", 11, u_possessives),
         ("spelling-with-suffixes", 12, u_suffix_spelling), ("prefixes-and-suffixes", 13, u_affixes), ("root-words", 14, u_root_words),
         ("context-clues", 15, u_context_clues), ("literal-and-nonliteral-language", 16, u_figurative), ("shades-of-meaning", 17, u_shades)]
