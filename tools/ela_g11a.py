# -*- coding: utf-8 -*-
"""US ELA Grades 11–12 – Language units (L.11-12.1, L.11-12.2, L.11-12.3, L.11-12.4, L.11-12.5, L.11-12.6). All sentences written for this site."""
from ela_common import item, lesson, q, an
from ela_g9a import OXY

NUMW = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"]
TENS = {2: "twenty", 3: "thirty", 4: "forty", 5: "fifty", 6: "sixty", 7: "seventy", 8: "eighty", 9: "ninety"}

# ------------------------------------------------------------ hyphenation (L.11-12.2a)
# compound modifier before a noun: (compound, noun)
CM = [("well-known", "author"), ("long-term", "plan"), ("high-quality", "paint"), ("part-time", "job"), ("last-minute", "change"),
      ("up-to-date", "map"), ("full-length", "film"), ("open-ended", "question"), ("state-of-the-art", "lab"),
      ("old-fashioned", "recipe"), ("one-way", "street"), ("low-income", "family"), ("short-term", "loan"), ("first-class", "ticket"),
      ("fast-moving", "storm"), ("well-designed", "website"), ("ice-cold", "lemonade"), ("left-handed", "pitcher"),
      ("middle-aged", "teacher"), ("record-breaking", "heat"), ("time-consuming", "task"), ("user-friendly", "app"), ("world-famous", "chef"),
      ("decision-making", "process"), ("sugar-free", "gum"), ("long-distance", "runner"), ("open-minded", "judge"), ("deep-sea", "diver"),
      ("full-time", "coach"), ("high-speed", "train"), ("two-story", "house"), ("well-written", "essay")]
# -ly adverb + participle: no hyphen
LY = [("carefully", "planned", "trip"), ("highly", "trained", "pilot"), ("newly", "elected", "mayor"), ("beautifully", "painted", "mural"),
      ("poorly", "lit", "hallway"), ("freshly", "baked", "bread"), ("widely", "read", "column"), ("badly", "damaged", "roof"),
      ("recently", "opened", "museum"), ("deeply", "moving", "speech"), ("brightly", "colored", "kite"), ("closely", "watched", "race"),
      ("fully", "charged", "battery"), ("rapidly", "growing", "city"), ("finely", "chopped", "onion"), ("clearly", "written", "rule"),
      ("happily", "married", "couple"), ("barely", "visible", "trail"), ("perfectly", "cooked", "steak"), ("heavily", "armed", "guard")]
UNITS_N = [("hour", "delay"), ("page", "report"), ("mile", "hike"), ("minute", "speech"), ("day", "trip"), ("week", "vacation"),
           ("dollar", "bill"), ("year", "contract"), ("pound", "bag"), ("foot", "fence"), ("story", "building"), ("inch", "screen")]
AGE_N = ["girl", "boy", "dog", "car", "house", "tree", "laptop", "bike"]
PREF = [("ex-", "coach", "ex-coach"), ("ex-", "mayor", "ex-mayor"), ("self-", "confident", "self-confident"), ("self-", "control", "self-control"),
        ("self-", "esteem", "self-esteem"), ("all-", "inclusive", "all-inclusive"), ("all-", "star", "all-star"), ("mid-", "July", "mid-July"),
        ("mid-", "October", "mid-October"), ("pre-", "1900", "pre-1900"), ("post-", "Civil War", "post-Civil War"), ("anti-", "American", "anti-American"),
        ("non-", "English", "non-English"), ("pro-", "Canadian", "pro-Canadian"),
        ("self-", "aware", "self-aware"), ("ex-", "president", "ex-president"), ("all-", "time", "all-time")]
SUSP = [("first- and second-place teams", "first and second-place teams", "first-and-second-place teams", "first, and second-place teams"),
        ("short- and long-term goals", "short and long-term goals", "short-and-long-term goals", "short-, and long-term goals"),
        ("two- and three-bedroom apartments", "two and three-bedroom apartments", "two-and-three-bedroom apartments", "two-, and three-bedroom apartments"),
        ("full- and part-time workers", "full and part-time workers", "full-and-part-time workers", "full-, and part-time workers"),
        ("low- and high-income households", "low and high-income households", "low-and-high-income households", "low-, and high-income households"),
        ("ten- and twenty-dollar bills", "ten and twenty-dollar bills", "ten-and-twenty-dollar bills", "ten-, and twenty-dollar bills"),
        ("small- and medium-sized businesses", "small and medium-sized businesses", "small-and-medium-sized businesses", "small-, and medium-sized businesses"),
        ("left- and right-handed players", "left and right-handed players", "left-and-right-handed players", "left-, and right-handed players"),
        ("pre- and post-test scores", "pre and post-test scores", "pre-and-post-test scores", "pre-, and post-test scores"),
        ("one- and two-way streets", "one and two-way streets", "one-and-two-way streets", "one-, and two-way streets"),
        ("third- and fourth-grade teachers", "third and fourth-grade teachers", "third-and-fourth-grade teachers", "third-, and fourth-grade teachers"),
        ("ninth- and tenth-grade students", "ninth and tenth-grade students", "ninth-and-tenth-grade students", "ninth-, and tenth-grade students")]
HY_RULE = {"cm": "Hyphenate a compound modifier that comes before a noun.",
           "ly": "Do not hyphenate an -ly adverb and the word it modifies.",
           "num": "Hyphenate a number and a unit used together before a noun.",
           "word": "Hyphenate compound numbers from twenty-one to ninety-nine.",
           "pref": "Use a hyphen after self-, ex- and all-, and before a capital letter or a number."}


def num_word(n):
    return NUMW[n] if n < 13 else TENS[n // 10] + ("-" + NUMW[n % 10] if n % 10 else "")


def u_hyphen(U, P):
    R = U.R

    def m_cm():
        c, n = R.choice(CM)
        return item("Which phrase is hyphenated correctly?", "%s %s" % (an(c), n),
                    ["%s %s %s" % (an(c).split()[0], c.replace("-", " "), n), "%s %s-%s" % (an(c).split()[0], c, n),
                     "%s %s %s" % (an(c).split()[0], c.replace("-", ""), n)],
                    "<i>%s</i> works as one adjective before the noun, so it takes a hyphen." % c)

    def m_ly():
        a, p, n = R.choice(LY)
        art = an(a).split()[0]
        return item("Which phrase is punctuated correctly?", "%s %s %s %s" % (art, a, p, n),
                    ["%s %s-%s %s" % (art, a, p, n), "%s %s-%s-%s" % (art, a, p, n), "%s %s%s %s" % (art, a, p, n)],
                    "An adverb ending in -ly already modifies the next word, so no hyphen is needed.")

    def m_num():
        k = R.randint(2, 12)
        un, n = R.choice(UNITS_N)
        w = num_word(k)
        pl = "feet" if un == "foot" else "inches" if un == "inch" else "stories" if un == "story" else un + "s"
        return item("Which phrase is correct?", "%s %s-%s %s" % (an(w), w, un, n),
                    ["%s %s-%s %s" % (an(w), w, pl, n), "%s %s %s %s" % (an(w), w, un, n), "%s %s %s-%s" % (an(w), w, pl, n)],
                    "Before a noun, the number and unit are joined by a hyphen, and the unit stays singular: <i>%s-%s %s</i>." % (w, un, n))

    def m_age():
        k = R.randint(2, 12)
        n = R.choice(AGE_N)
        w = num_word(k)
        good = R.choice(["The %s is %s years old." % (n, w), "We have %s %s-year-old %s." % (an(w), w, n)])
        if good.startswith("The"):
            wr = ["The %s is %s-years-old." % (n, w), "The %s is %s-year-old." % (n, w), "The %s is %s year-old." % (n, w)]
        else:
            wr = ["We have %s %s year old %s." % (an(w), w, n), "We have %s %s-years-old %s." % (an(w), w, n), "We have %s %s year-old %s." % (an(w), w, n)]
        return item("Which sentence is correct?", good, wr,
                    "Hyphenate the age only when it comes before a noun (<i>a %s-year-old %s</i>); after the verb, write <i>%s years old</i>." % (w, n, w))

    def m_words():
        k = R.choice([x for x in range(21, 100) if x % 10])
        w = num_word(k)
        return item("How is <b>%d</b> written in words?" % k, w, [w.replace("-", " "), w.replace("-", ""), w.replace("-", "-and-")],
                    "Compound numbers from twenty-one to ninety-nine take a hyphen.")

    def m_pref():
        p, b, w = R.choice(PREF)
        bare = p.rstrip("-")
        return item("Which form is correct?", w, [bare + b, bare + " " + b, bare + " -" + b],
                    HY_RULE["pref"])

    def m_susp():
        t = R.choice(SUSP)
        return item("Which phrase uses a suspended hyphen correctly?", t[0], list(t[1:]),
                    "When two compounds share the same second word, keep the hyphen on the first one and leave a space: <i>%s</i>." % t[0])

    def m_rule():
        k = R.choice(list(HY_RULE))
        if k == "cm":
            c, n = R.choice(CM)
            s = "%s %s" % (an(c), n)
        elif k == "ly":
            a, p, n = R.choice(LY)
            s = "%s %s %s" % (an(a), p, n)
        elif k == "num":
            un, n = R.choice(UNITS_N)
            w = num_word(R.randint(2, 12))
            s = "%s %s-%s %s" % (an(w), w, un, n)
        elif k == "word":
            s = num_word(R.choice([x for x in range(21, 100) if x % 10]))
        else:
            s = R.choice(PREF)[2]
        return item("Which rule explains the punctuation of <b>%s</b>?" % s, HY_RULE[k], R.sample([HY_RULE[x] for x in HY_RULE if x != k], 3),
                    HY_RULE[k])

    sets = U.sets([
        ("Compound modifiers before a noun", [(m_cm, 20)]),
        ("Adverbs ending in -ly", [(m_ly, 12), (m_cm, 8)]),
        ("Numbers, units and ages", [(m_num, 8), (m_age, 6), (m_words, 6)]),
        ("Prefixes and suspended hyphens", [(m_pref, 12), (m_susp, 8)]),
        ("Which rule applies?", [(m_rule, 20)]),
    ])
    body = lesson(
        "<p>Hyphens join words that work together as one idea. Follow these conventions:</p>"
        "<ul><li><b>Compound modifier before a noun:</b> <i>a well-known author, a long-term plan</i>.</li>"
        "<li><b>No hyphen after -ly adverbs:</b> <i>a carefully planned trip</i>.</li>"
        "<li><b>Number + unit before a noun:</b> <i>a three-hour delay</i> (singular unit); but <i>she is ten years old</i>.</li>"
        "<li><b>Compound numbers:</b> <i>twenty-one</i> to <i>ninety-nine</i>.</li>"
        "<li><b>Prefixes:</b> <i>self-</i>, <i>ex-</i>, <i>all-</i>, and any prefix before a capital or a number: <i>mid-July, pre-1900</i>.</li>"
        "<li><b>Suspended hyphens:</b> <i>short- and long-term goals</i>.</li></ul>",
        [("We hired a well known contractor.", ["well known comes before the noun contractor.", "It acts as one adjective."], "a well-known contractor"),
         ("a five-hours drive", ["Before a noun, the unit stays singular."], "a five-hour drive")],
        ["Adding a hyphen after an -ly adverb (a highly-trained pilot).", "Making the unit plural before a noun (a ten-pages report).",
         "Hyphenating ages after the verb (He is six-years-old)."])
    faq = [("Do I hyphenate a compound modifier after the noun?", "Usually not: <i>a well-known author</i> but <i>the author is well known</i>. Check a dictionary, because some compounds are always hyphenated."),
           ("Why no hyphen after -ly words?", "The -ly ending already shows that the adverb modifies the next word, so the hyphen adds nothing."),
           ("Where can I check a hyphen?", "Use a current dictionary or a style guide such as the one your teacher or publication follows.")]
    return dict(code="L.11-12.2a", std="Observe hyphenation conventions.",
                title="Hyphenation Conventions", short="Hyphenation",
                meta="Free Grades 11–12 hyphenation worksheets: compound modifiers, -ly adverbs, numbers and ages, prefixes and suspended hyphens. 100 questions with answers (Common Core L.11-12.2a).",
                kb="Hyphens join words that act as one", ks="Hyphenate a compound modifier before a noun (a long-term plan), but not after an -ly adverb (a carefully planned trip).",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ contested usage (L.11-12.1a, 1b)
# (sentence with ___, answer, wrongs, explanation)
FILL = [("To ___ should I address the letter?", "whom", ["who", "whose", "who’s"], "Whom is the object of the preposition to."),
        ("The student ___ won the essay contest is my cousin.", "who", ["whom", "whose", "who’s"], "Who is the subject of the verb won."),
        ("She is the candidate ___ most voters trust.", "whom", ["who", "whose", "who’s"], "Whom is the object of trust (voters trust her)."),
        ("Give the extra ticket to ___ needs it most.", "whoever", ["whomever", "whom", "who’s"], "Whoever is the subject of needs, even after to."),
        ("The author ___ book we read will visit in May.", "whose", ["who’s", "who", "whom"], "Whose shows possession (her book)."),
        ("We will hire ___ the committee recommends.", "whomever", ["whoever", "who", "who’s"], "Whomever is the object of recommends (the committee recommends him)."),
        ("___ did you invite to the meeting?", "Whom", ["Who’s", "Whose", "Whoever"], "Whom is the object of invite (you invited her)."),
        ("Jordan and ___ will present first.", "I", ["me", "myself", "mine"], "I is part of the subject."),
        ("The coach gave Ana and ___ a ride home.", "me", ["I", "myself", "mine"], "Me is an object (gave me a ride)."),
        ("Please send the forms to Ms. Ruiz or ___.", "me", ["I", "myself", "mine"], "Me is the object of the preposition to."),
        ("Between you and ___, the plan needs work.", "me", ["I", "myself", "mine"], "Me is the object of the preposition between."),
        ("My brother and ___ built the bookshelf.", "I", ["me", "myself", "mine"], "I is part of the subject."),
        ("The award was shared by Kai and ___.", "her", ["she", "herself", "hers"], "Her is the object of the preposition by."),
        ("___ and her sister run the bakery.", "She", ["Her", "Herself", "Hers"], "She is part of the subject."),
        ("The class has ___ students than last year.", "fewer", ["less", "lesser", "least"], "Students can be counted, so use fewer."),
        ("This recipe uses ___ sugar than the old one.", "less", ["fewer", "lesser", "few"], "Sugar is not counted one by one, so use less."),
        ("We saw ___ birds this spring because of the drought.", "fewer", ["less", "lesser", "least"], "Birds can be counted, so use fewer."),
        ("The new engine burns ___ fuel.", "less", ["fewer", "lesser", "few"], "Fuel is a mass noun, so use less."),
        ("There were ___ than ten mistakes on the test.", "fewer", ["less", "lesser", "least"], "Mistakes can be counted, so use fewer."),
        ("The river divides Ohio and Kentucky; it runs ___ the two states.", "between", ["among", "amid", "beneath"], "Use between for two things."),
        ("The final match is ___ the Hawks and the Lions.", "between", ["among", "amid", "along"], "Use between for two named things."),
        ("Rumors spread quickly ___ the members of the large club.", "among", ["between", "beside", "beneath"], "Use among for a group."),
        ("Every afternoon the dog ___ in the sun.", "lies", ["lays", "laid", "layed"], "Lie (recline) takes no object; present tense: lies."),
        ("Yesterday I ___ down for a short nap.", "lay", ["laid", "lied", "layed"], "The past tense of lie (recline) is lay."),
        ("Please ___ the books on the table.", "lay", ["lie", "lain", "lied"], "Lay (put) takes an object: lay the books."),
        ("She ___ her phone on the desk and left.", "laid", ["lay", "lied", "layed"], "The past tense of lay (put) is laid."),
        ("The letter had ___ unopened for weeks.", "lain", ["laid", "layed", "lied"], "The past participle of lie (recline) is lain."),
        ("The old bike, ___ had a flat tire, sat in the garage.", "which", ["that", "who", "what"], "Use which, with commas, for a nonessential clause."),
        ("My grandmother, ___ grew up in Texas, loves spicy food.", "who", ["which", "that", "whom"], "Use who for a person, with commas for a nonessential clause."),
        ("Each of the players ___ a new jersey.", "has", ["have", "are having", "were having"], "Each is singular, so the verb is has."),
        ("Neither the teacher nor the students ___ ready for the fire drill.", "were", ["was", "is being", "has been"], "With neither … nor, the verb agrees with the nearer subject (students)."),
        ("Either the students or the teacher ___ the attendance sheet.", "signs", ["sign", "are signing", "have signed"], "The verb agrees with the nearer subject (teacher)."),
        ("The team ___ celebrating its first title.", "is", ["are", "were", "have been"], "In American usage, a collective noun acting as one unit takes a singular verb."),
        ("One of the windows ___ broken.", "is", ["are", "were", "have been"], "The subject is one, which is singular."),
        ("The quality of the photos ___ excellent.", "is", ["are", "were", "have been"], "The subject is quality, not photos."),
        ("If I ___ the mayor, I would build more parks.", "were", ["was", "am", "be"], "Formal writing uses were for a condition contrary to fact."),
        ("The medicine had a strong ___ on her cough.", "effect", ["affect", "affects", "effected"], "Effect is the noun (a result)."),
        ("___ time for the bus to arrive.", "It’s", ["Its", "Its’", "It is’"], "It’s means it is."),
        ("The company changed ___ logo last year.", "its", ["it’s", "its’", "it is"], "Its shows possession."),
        ("We need to ___ the risks before we decide.", "weigh", ["way", "whey", "weight"], "Weigh means to consider carefully."),
        ("She felt ___ after the long hike.", "bad", ["badly", "worse off", "baddest"], "After a linking verb like felt, use the adjective bad."),
        ("The choir sang ___ at the concert.", "well", ["good", "better off", "goodly"], "Well is the adverb that describes how they sang."),
        ("I could ___ believe the news.", "hardly", ["not hardly", "hard", "hardest"], "Hardly is already negative; not hardly is a double negative."),
        ("Try ___ finish the essay tonight.", "to", ["and", "too", "two"], "In formal writing, use try to rather than try and.")]
USAGE = [("Subjects and verbs agree in number.", "rule"), ("Use whom as an object in formal writing.", "rule"),
         ("Use fewer with plural count nouns, such as fewer cars.", "rule"), ("Lie means to recline; lay means to put something down.", "rule"),
         ("Set off a nonessential clause with commas.", "rule"), ("Use I as a subject and me as an object.", "rule"),
         ("It’s means it is; its shows possession.", "rule"), ("Avoid double negatives such as can’t hardly in formal writing.", "rule"),
         ("Use an apostrophe to show possession: the dog’s bowl.", "rule"), ("Capitalize the first word of a sentence.", "rule"),
         ("Never end a sentence with a preposition.", "myth"), ("Never split an infinitive, as in to boldly go.", "myth"),
         ("Never begin a sentence with And or But.", "myth"), ("Never use the passive voice.", "myth"),
         ("Never begin a sentence with because.", "myth"), ("Every paragraph must have exactly five sentences.", "myth"),
         ("Never use the word I in any essay.", "myth"), ("A sentence cannot begin with however.", "myth"),
         ("Data should always take a plural verb, as in the data are.", "contested"), ("They may refer to one person whose gender is unknown.", "contested"),
         ("Which may begin an essential clause, as in the car which I bought.", "contested"), ("Hopefully may mean it is hoped, as in Hopefully, it will rain.", "contested"),
         ("Literally may be used just for emphasis.", "contested"), ("None should take a singular verb, as in none of them is ready.", "contested"),
         ("A comma should come before and in a list (the serial comma).", "contested"), ("Impact may be used as a verb meaning to affect.", "contested"),
         ("Taller than me is acceptable in place of taller than I.", "contested"), ("Decimate may mean to destroy a large part of something.", "contested"),
         ("Who may replace whom in informal writing.", "contested"), ("Media may take a singular verb.", "contested"),
         ("Over may be used to mean more than, as in over fifty people.", "contested"), ("Since may mean because.", "contested")]
USAGE_L = {"rule": "a firm convention of formal written English", "myth": "a myth; careful writers break it",
           "contested": "contested; style guides disagree", "speech": "a rule of spoken English only"}
USAGE_E = {"rule": "Style guides and careful writers agree on this convention in formal writing.",
           "myth": "This is a classroom myth, not a real rule. Respected writers do it all the time.",
           "contested": "Usage experts disagree here, and the convention has been changing. Check your style guide and know your audience."}
CHANGE = [("nice", "foolish or ignorant", "pleasant"), ("awful", "full of awe, inspiring wonder", "very bad"), ("silly", "blessed or happy", "foolish"),
          ("decimate", "to kill one in every ten", "to destroy a large part of"), ("text", "only a noun meaning written words", "also a verb: to send a message by phone"),
          ("google", "only a company name", "also a verb: to search online"), ("meat", "any food", "the flesh of animals"),
          ("girl", "any young person", "a young female"), ("broadcast", "to scatter seeds by hand", "to send out by radio or television"),
          ("cell", "a small room", "also a mobile phone"), ("cloud", "only a mass of water vapor", "also online storage"),
          ("tweet", "only a bird’s chirp", "also a short online post"), ("friend", "only a noun", "also a verb: to add someone online"),
          ("mouse", "only an animal", "also a computer device"), ("spam", "only a canned meat", "also unwanted email")]


def u_usage(U, P):
    R = U.R

    def m_fill():
        s, a, wr, e = R.choice(FILL)
        return item("Choose the word that follows formal written conventions.<br>%s" % q(s), a, wr, e)

    def full(s, w):
        t = s.replace("___", w)
        return t[0].upper() + t[1:]

    def m_best():
        s, a, wr, e = R.choice(FILL)
        return item("Which sentence follows the conventions of formal written English?", full(s, a), [full(s, w) for w in wr], e)

    def m_conv():
        st, k = R.choice(USAGE)
        return item("How would a usage expert describe this guideline?<br>%s" % q(st), USAGE_L[k], [USAGE_L[x] for x in USAGE_L if x != k], USAGE_E[k])

    def m_change():
        w, old, new = R.choice(CHANGE)
        o = R.sample([x for x in CHANGE if x[0] != w], 3)
        return item("Usage changes over time. Which word once meant <b>%s</b> but now means <b>%s</b>?" % (old, new), w, [x[0] for x in o],
                    "<i>%s</i> once meant %s; today it means %s." % (w, old, new))

    sets = U.sets([
        ("Choose the correct word", [(m_fill, 20)]),
        ("Which sentence is correct?", [(m_best, 20)]),
        ("Rule, myth or contested?", [(m_conv, 20)]),
        ("More tricky choices", [(m_fill, 10), (m_best, 10)]),
        ("Usage changes over time", [(m_change, 10), (m_conv, 10)]),
    ])
    body = lesson(
        "<p>Usage is a set of <b>conventions</b>: agreements about how careful writers use words. Conventions can change over time, and some are <b>contested</b>.</p>"
        "<ul><li><b>Firm conventions:</b> subject-verb agreement, who for subjects and whom for objects, fewer with count nouns, its vs. it’s.</li>"
        "<li><b>Myths:</b> never end with a preposition, never split an infinitive, never start with And.</li>"
        "<li><b>Contested:</b> singular they, data is, hopefully, the serial comma. Check a current dictionary or style guide, and think about your audience.</li></ul>",
        [("The award was given to Kai and I.", ["to is a preposition.", "A preposition needs an object pronoun."], "to Kai and me"),
         ("Who did you call?", ["You is the subject; who is the object of call.", "Formal writing uses whom; many speakers say who."], "Whom did you call? (formal)")],
        ["Treating a classroom myth as a rule and making a sentence awkward to avoid it.", "Using whom as a subject: whomever needs it should be whoever needs it.",
         "Using less with count nouns: less mistakes should be fewer mistakes."])
    faq = [("Who decides what is correct?", "No single authority. Dictionaries, style guides and the practice of careful writers set the conventions, and they change over time."),
           ("What should I do when usage is contested?", "Consult a current dictionary or the style guide your school or publication uses, and be consistent."),
           ("Is informal usage wrong?", "Not in conversation. Formal writing simply follows stricter conventions, so choose the level that fits your audience.")]
    return dict(code="L.11-12.1a, L.11-12.1b", std="Apply the understanding that usage is a matter of convention, can change over time, and is sometimes contested. Resolve issues of complex or contested usage, consulting references (e.g., Merriam-Webster’s Dictionary of English Usage, Garner’s Modern American Usage) as needed.",
                title="Contested Usage and Conventions", short="Contested usage",
                meta="Free Grades 11–12 usage worksheets: who and whom, fewer and less, lie and lay, agreement, myths and contested usage. 100 questions with answers (Common Core L.11-12.1).",
                kb="Usage is convention, and it changes", ks="Follow the firm conventions of formal writing, ignore the myths, and check a reference when usage is contested.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ commonly confused words (L.11-12.2b)
# group: (w1, meaning1, sentence1, w2, meaning2, sentence2, two-blank sentence (first blank w1, second w2) or None)
CONF = [("affect", "to influence (verb)", "The new schedule will ___ every student.", "effect", "a result (noun)", "The medicine had no ___ on her cough.",
         "The cold did not ___ the runners, but it had an ___ on the crowd."),
        ("imply", "to suggest without saying directly", "Are you trying to ___ that I cheated?", "infer", "to conclude from evidence", "From her smile, I ___ that she passed.",
         "The speaker did not ___ any blame, but the audience tried to ___ it anyway."),
        ("complement", "something that completes or goes well with", "The red scarf is a perfect ___ to her coat.", "compliment", "a remark of praise", "He blushed at the ___ on his speech.",
         "The sauce is a fine ___ to the fish, and the chef earned a ___ for it."),
        ("principal", "the head of a school; main", "The ___ announced a snow day.", "principle", "a basic truth or rule", "Honesty is a ___ she never breaks.",
         "Our ___ explained the main ___ behind the new rule."),
        ("elicit", "to draw out a response", "The question was meant to ___ a reaction.", "illicit", "illegal or forbidden", "Police found ___ goods in the van.",
         "The detective tried to ___ a confession about the ___ trade."),
        ("discreet", "careful not to cause embarrassment", "Please be ___ about the surprise party.", "discrete", "separate and distinct", "The project has three ___ stages.",
         "A ___ assistant kept each ___ file in its own folder."),
        ("eminent", "famous and respected", "An ___ scientist gave the lecture.", "imminent", "about to happen", "Dark clouds warned of an ___ storm.",
         "The ___ judge said a decision was ___."),
        ("flaunt", "to show off", "He likes to ___ his new car.", "flout", "to openly disobey a rule", "Drivers who ___ the speed limit get tickets.",
         "Some celebrities ___ their wealth and ___ the rules."),
        ("disinterested", "fair, not taking sides", "A referee must be ___.", "uninterested", "not interested; bored", "The ___ students stared out the window.",
         "We need a ___ judge, not an ___ one who falls asleep."),
        ("adverse", "harmful or unfavorable", "The drug has few ___ effects.", "averse", "strongly opposed", "My cat is ___ to baths.",
         "Because of the ___ weather, even hikers who are not ___ to rain stayed home."),
        ("stationary", "not moving", "The truck remained ___ in traffic.", "stationery", "writing paper and envelopes", "She wrote the letter on blue ___.",
         "The bus was ___, so I wrote a note on hotel ___."),
        ("censor", "to remove objectionable material", "The network tried to ___ the documentary.", "censure", "to criticize formally", "The senate voted to ___ the senator.",
         "Officials who ___ the press may face a vote to ___ them."),
        ("appraise", "to judge the value of", "An expert will ___ the painting.", "apprise", "to inform", "Please ___ me of any changes.",
         "The jeweler will ___ the ring and ___ us of its value."),
        ("allusion", "an indirect reference", "The poem makes an ___ to a Greek myth.", "illusion", "a false impression", "The mirror creates the ___ of more space.",
         "The magician’s act made an ___ to Houdini and created a stunning ___."),
        ("eligible", "qualified or allowed", "Seniors are ___ for the scholarship.", "illegible", "impossible to read", "His handwriting was ___.",
         "She was ___ for the prize, but her name on the form was ___."),
        ("precede", "to come before", "A short speech will ___ the ceremony.", "proceed", "to go forward", "After the delay, the parade will ___.",
         "Let the safety check ___ the launch; then we can ___."),
        ("ensure", "to make certain", "Double-check the address to ___ the package arrives.", "insure", "to protect with insurance", "They chose to ___ the house against floods.",
         "To ___ we are covered, we will ___ the car before the trip."),
        ("emigrate", "to leave one’s country", "Her grandparents chose to ___ from Ireland.", "immigrate", "to move into a new country", "Many families ___ to Canada each year.",
         "People who ___ from one nation ___ to another."),
        ("council", "a group that makes decisions", "The city ___ meets on Tuesdays.", "counsel", "advice; to advise", "She sought legal ___ before signing.",
         "The ___ asked an expert to ___ them on the budget."),
        ("cite", "to quote as evidence", "Be sure to ___ your sources.", "site", "a location", "The ___ of the new stadium is downtown.",
         "In your report, ___ the article that describes the building ___."),
        ("lose", "to misplace or fail to win", "Don’t ___ your ticket.", "loose", "not tight", "The ___ screw fell out.",
         "If you ___ that bolt, the shelf will feel ___."),
        ("accept", "to receive or agree to", "Will you ___ the offer?", "except", "but; other than", "Everyone came ___ Leo.",
         "I ___ every invitation ___ ones on school nights."),
        ("farther", "a greater physical distance", "The lake is ___ than it looks.", "further", "to a greater degree; more", "Let’s discuss this ___ tomorrow.",
         "We walked ___ than planned, and we will talk about the route ___ later."),
        ("continual", "happening often, with breaks", "The ___ interruptions slowed the meeting.", "continuous", "without stopping", "The river makes a ___ sound.",
         "Despite ___ complaints about the noise, the ___ hum of the generator never stopped."),
        ("ambiguous", "having more than one meaning", "The ___ sign confused drivers.", "ambivalent", "having mixed feelings", "She felt ___ about moving away.",
         "The ___ message left him ___ about the offer.")]


def u_confused(U, P):
    R = U.R
    SENTS = [(c[0], c[3], c[2]) for c in CONF] + [(c[3], c[0], c[5]) for c in CONF]
    WORDS = [(c[0], c[1]) for c in CONF] + [(c[3], c[4]) for c in CONF]

    def m_two():
        c = R.choice(CONF)
        w1, w2, s = c[0], c[3], c[6]
        combos = [(w1, w2), (w2, w1), (w1, w1), (w2, w2)]
        txt = ["%s … %s" % x for x in combos]
        return item("Choose the words that complete the sentence correctly.<br>%s" % q(s), txt[0], txt[1:],
                    "<i>%s</i> means %s; <i>%s</i> means %s." % (w1, c[1], w2, c[4]))

    def m_sent():
        w, other, s = R.choice(SENTS)
        o = R.sample([x for x in SENTS if x[0] != w and x[1] != w], 3)
        return item("Which sentence uses the word in <b>bold</b> correctly?", s.replace("___", "<b>%s</b>" % w),
                    [x[2].replace("___", "<b>%s</b>" % x[1]) for x in o], "<i>%s</i> is the right word here." % w)

    def m_mean():
        w, m = R.choice(WORDS)
        o = R.sample([x for x in WORDS if x[0] != w], 3)
        return item("What does <b>%s</b> mean?" % w, m, [x[1] for x in o], "<i>%s</i>: %s." % (w, m))

    def m_word():
        w, m = R.choice(WORDS)
        partner = [c[3] if c[0] == w else c[0] for c in CONF if w in (c[0], c[3])][0]
        o = R.sample([x[0] for x in WORDS if x[0] not in (w, partner)], 2)
        return item("Which word means <b>%s</b>?" % m, w, [partner] + o, "<i>%s</i> means %s; <i>%s</i> is often confused with it." % (w, m, partner))

    sets = U.sets([
        ("Two blanks, two words", [(m_two, 20)]),
        ("What does it mean?", [(m_mean, 20)]),
        ("Which sentence is correct?", [(m_sent, 20)]),
        ("Which word fits the meaning?", [(m_word, 20)]),
        ("Mixed practice", [(m_two, 4), (m_sent, 16)]),
    ])
    body = lesson(
        "<p>Many errors come from words that sound or look alike. Learn the meaning of each word in a pair, then test the sentence.</p>"
        "<ul><li><b>affect</b> (verb, influence) vs. <b>effect</b> (noun, result)</li>"
        "<li><b>imply</b> (the speaker suggests) vs. <b>infer</b> (the listener concludes)</li>"
        "<li><b>principal</b> (main; head of a school) vs. <b>principle</b> (a rule or belief)</li>"
        "<li><b>disinterested</b> (fair) vs. <b>uninterested</b> (bored)</li></ul>",
        [("The speech implied / inferred that taxes would rise.", ["The speech is doing the suggesting.", "A speaker or text implies; a reader infers."], "implied"),
         ("Her words had a strong affect / effect on me.", ["After a strong we need a noun.", "The noun meaning result is effect."], "effect")],
        ["Using infer when the speaker is the one suggesting.", "Using disinterested to mean bored.", "Writing principle for the head of a school."])
    faq = [("How can I remember affect and effect?", "In most sentences, affect is the Action (verb) and effect is the End result (noun)."),
           ("Is it ever wrong to check a dictionary?", "No. Careful writers check pairs like these often, especially in formal writing."),
           ("Does spell check catch these errors?", "Usually not, because both words are spelled correctly. Only you can tell which meaning you need.")]
    return dict(code="L.11-12.2b", std="Spell correctly.",
                title="Commonly Confused Words", short="Commonly confused words",
                meta="Free Grades 11–12 worksheets on commonly confused words: affect and effect, imply and infer, principal and principle, discreet and discrete and more. 100 questions with answers (Common Core L.11-12.2b).",
                kb="Know the meaning, then choose the word", ks="Words like affect and effect or imply and infer sound alike but mean different things. Test the meaning in the sentence.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ sentence variety (L.11-12.3a)
SV = {"periodic": ["Through the smoke, past the shouting crowd and over the broken fence, the firefighter carried the child to safety.",
                   "After years of failed tests, borrowed money and sleepless nights, the inventor finally saw the engine start.",
                   "If you want to change the world, if you want to be remembered, if you want to matter, start by listening.",
                   "Without a map, without water and without any idea where the trail led, the two hikers kept walking.",
                   "Hidden beneath the floorboards, wrapped in oilcloth, the missing letters waited for a hundred years.",
                   "Despite the rain, the delays and the broken scoreboard, the home team won.",
                   "Of all the gifts she received that year, the one she kept longest was a handwritten note.",
                   "When the last guest had gone and the candles had burned down, Grandpa finally told the story.",
                   "Across the frozen lake, under a sky full of stars, a single violin began to play.",
                   "Tired, hungry and covered in mud, the soldiers reached the village at dawn.",
                   "After the votes were counted twice, the judges had met and the cameras had left, the mayor finally conceded.",
                   "Through every argument, every loss and every move across the country, the friendship survived.",
                   "Beyond the mountains, past the last paved road, stood the school where she would teach for forty years.",
                   "Slowly, carefully, almost without breathing, the surgeon closed the wound."],
      "loose": ["The firefighter carried the child to safety, through the smoke, past the shouting crowd and over the broken fence.",
                "The inventor finally saw the engine start, after years of failed tests and sleepless nights.",
                "We drove all night, the radio low, the windows down, the road empty ahead of us.",
                "She opened the box, pulling back the tissue paper, finding a silver watch, reading the engraving twice.",
                "The storm reached the coast at noon, bending the palms, flooding the streets and knocking out the power.",
                "He laughed, a deep, rolling laugh that filled the kitchen and made the dog bark.",
                "The town woke slowly, shops raising their shutters, bakers pulling bread from ovens, buses grinding up the hill.",
                "The crowd fell silent as the runner limped toward the line, her ankle swollen, her face pale, her eyes fixed ahead.",
                "I remember that summer clearly, the heat, the cicadas, the long afternoons at the pool.",
                "The ship sank in minutes, its lights flickering, its passengers scrambling for the lifeboats.",
                "The old man walked to the bench, leaning on his cane, stopping twice to rest, smiling at the pigeons.",
                "The orchestra began, softly at first, then louder, until the whole hall seemed to shake.",
                "She studied all weekend, rereading her notes, testing herself with flash cards, sleeping only a few hours.",
                "The fire spread quickly, jumping the highway, racing up the canyon, lighting the night sky orange."],
      "balanced": ["We came to the meeting as rivals; we left it as partners.", "Some people dream of success; others wake up and work for it.",
                   "The rich man feared losing his money; the poor man feared losing his home.", "To err is human; to forgive is rare.",
                   "In victory we were humble; in defeat we were proud.", "What we say matters less than what we do.",
                   "The summer was long and lazy; the winter was short and cruel.", "Her mother taught her to speak; her father taught her to listen.",
                   "The first half belonged to the visitors; the second half belonged to us.", "Easy to start, hard to finish.",
                   "The city never sleeps; the village never wakes.", "A good teacher explains; a great teacher inspires.",
                   "The young want to change the world; the old want the world to stop changing.", "We remember the speeches; we forget the speakers."],
      "inverted": ["Down the hill rolled the runaway cart.", "Never had the town seen such a storm.", "Into the dark cave crept the curious boy.",
                   "Gone were the days of easy victories.", "Rarely does a rookie win the title.", "Over the bridge thundered the train.",
                   "Little did she know that her life was about to change.", "Beside the river stood an ancient oak.",
                   "Not once did he complain about the pain.", "Here comes the parade.", "Only then did we understand the warning.",
                   "On the table lay a single red envelope.", "Seldom have I heard such a moving speech.", "Out of the fog appeared a lighthouse."]}
SV_E = {"periodic": "A <b>periodic sentence</b> holds the main clause until the end, after the details.",
        "loose": "A <b>loose (cumulative) sentence</b> states the main clause first, then adds details.",
        "balanced": "A <b>balanced sentence</b> sets two parts of equal length and structure side by side.",
        "inverted": "An <b>inverted sentence</b> reverses the usual subject–verb order."}
SV_EFF = {"periodic": "It builds suspense by delaying the main point until the end.",
          "loose": "It sounds natural and adds details as if the writer is observing them.",
          "balanced": "It compares or contrasts two ideas of equal weight.",
          "inverted": "It emphasizes the part moved to the front and sounds dramatic."}
# (subject, predicate, modifiers) -> loose, periodic, medial versions
CUM = [("the old fisherman", "pulled the net into the boat", "sweating in the noon sun, his arms aching"),
       ("the exhausted climber", "reached the summit", "gasping for air, her fingers numb"),
       ("the young pianist", "walked onto the stage", "clutching her music, her hands trembling"),
       ("the detective", "studied the empty room", "frowning at the open window, his notebook ready"),
       ("my grandmother", "taught us the old recipe", "humming softly, flour on her hands"),
       ("the lost dog", "limped toward the farmhouse", "soaked by the rain, its tail low"),
       ("the senator", "faced the reporters", "smiling calmly, her notes folded in her pocket"),
       ("the new student", "entered the cafeteria", "scanning the tables, his tray held tightly"),
       ("the firefighters", "stood outside the ruined house", "covered in soot, their helmets in their hands"),
       ("the farmer", "watched the storm approach", "leaning on the fence, his hat pulled low"),
       ("the marathon runner", "crossed the finish line", "arms raised, tears on her cheeks"),
       ("the guide", "led us into the cave", "holding the lantern high, warning us about the steps"),
       ("the tired nurse", "finished her shift", "rubbing her eyes, checking each chart one last time"),
       ("the small boat", "drifted toward the shore", "rocking on the waves, its sail torn"),
       ("the professor", "began the lecture", "adjusting his glasses, a stack of papers under his arm"),
       ("the toddler", "stared at the snow", "pressing her nose to the glass, her breath fogging the window"),
       ("the orchestra conductor", "raised his baton", "silent for a moment, eyes closed"),
       ("the reporter", "rushed into the newsroom", "waving her notebook, shouting for the editor")]


def u_syntax(U, P):
    R = U.R
    ALL = [(k, s) for k, v in SV.items() for s in v]
    KEYS = list(SV)

    def vers(t):
        s, p, m = t
        return {"loose": "%s %s, %s." % (s[0].upper() + s[1:], p, m), "periodic": "%s, %s %s." % (m[0].upper() + m[1:], s, p),
                "medial": "%s, %s, %s." % (s[0].upper() + s[1:], m, p), "split": "%s %s. %s." % (s[0].upper() + s[1:], p, m[0].upper() + m[1:])}

    def m_id():
        k, s = R.choice(ALL)
        return item("What kind of sentence is this?<br>%s" % q(s), k, [x for x in KEYS if x != k], SV_E[k])

    def m_eff():
        k, s = R.choice(ALL)
        return item("What effect does the structure of this sentence create?<br>%s" % q(s), SV_EFF[k], [SV_EFF[x] for x in KEYS if x != k], SV_E[k])

    def m_per():
        v = vers(R.choice(CUM))
        return item("Which version is a <b>periodic</b> sentence (main clause at the end)?", v["periodic"], [v["loose"], v["medial"], v["split"]],
                    "The details come first, and the main clause waits until the end.")

    def m_loose():
        v = vers(R.choice(CUM))
        return item("Which version is a <b>loose</b> (cumulative) sentence?", v["loose"], [v["periodic"], v["medial"], v["split"]],
                    "The main clause comes first, and the details are added after it.")

    def m_pick(k):
        def m():
            s = R.choice(SV[k])
            o = [R.choice(SV[x]) for x in KEYS if x != k]
            return item("Which sentence is %s?" % ("an inverted sentence" if k == "inverted" else "a balanced sentence"), s, o, SV_E[k])
        m.__name__ = "m_" + k
        return m

    sets = U.sets([
        ("Name the sentence type", [(m_id, 20)]),
        ("Loose or periodic?", [(m_per, 10), (m_loose, 10)]),
        ("What is the effect?", [(m_eff, 20)]),
        ("Balanced and inverted sentences", [(m_pick("balanced"), 10), (m_pick("inverted"), 10)]),
        ("Mixed practice", [(m_id, 10), (m_eff, 10)]),
    ])
    body = lesson(
        "<p>Varying the shape of your sentences controls emphasis and rhythm.</p>"
        "<ul><li><b>Loose (cumulative):</b> main clause first, details after. <i>We drove all night, the radio low, the windows down.</i></li>"
        "<li><b>Periodic:</b> details first, main clause last. <i>Despite the rain and the delays, the home team won.</i></li>"
        "<li><b>Balanced:</b> two parallel halves. <i>We came as rivals; we left as partners.</i></li>"
        "<li><b>Inverted:</b> verb before subject. <i>Down the hill rolled the cart.</i></li></ul>",
        [("Tired, hungry and covered in mud, the soldiers reached the village.", ["The details come first.", "The main clause (the soldiers reached the village) is last."], "periodic"),
         ("Never had the town seen such a storm.", ["The helping verb had comes before the subject the town."], "inverted")],
        ["Calling any long sentence periodic; check where the main clause is.", "Using only one sentence type, which makes writing monotonous.",
         "Inverting sentences so often that the writing sounds unnatural."])
    faq = [("Which type is best?", "None. Mix them: a short sentence after long ones, or a periodic sentence at a key moment, creates emphasis."),
           ("Is a loose sentence a run-on?", "No. A loose sentence is correctly punctuated; it adds modifying phrases after a complete main clause."),
           ("Where can I learn more about sentence craft?", "Style references and close study of strong writers show how syntax creates effects.")]
    return dict(code="L.11-12.3a", std="Vary syntax for effect, consulting references (e.g., Tufte’s Artful Sentences) for guidance as needed; apply an understanding of syntax to the study of complex texts when reading.",
                title="Sentence Variety and Syntax", short="Sentence variety",
                meta="Free Grades 11–12 syntax worksheets: loose, periodic, balanced and inverted sentences and their effects. 100 questions with answers (Common Core L.11-12.3a).",
                kb="The shape of a sentence makes meaning", ks="Loose sentences add details after the main clause; periodic sentences save it for last. Balance and inversion add emphasis.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ hyperbole, paradox, understatement (L.11-12.5a)
HYPER = [("I have told you a million times to close the door.", "I have told you many times."), ("This backpack weighs a ton.", "The backpack is very heavy."),
         ("I’m so hungry I could eat a horse.", "I am very hungry."), ("The line for the ride was a mile long.", "The line was very long."),
         ("She has a closet bigger than my whole house.", "Her closet is very large."), ("We waited an eternity for the bus.", "We waited a long time."),
         ("His smile could light up the whole city.", "His smile is very bright and cheerful."), ("That joke is older than the hills.", "The joke is very old."),
         ("My feet are killing me.", "My feet hurt a lot."), ("The teacher gave us a mountain of homework.", "The teacher gave us a lot of homework."),
         ("I’ve heard that song a thousand times.", "I have heard the song very often."), ("The baby screamed loud enough to wake the dead.", "The baby screamed very loudly."),
         ("It was so cold that my breath froze in midair.", "It was extremely cold."), ("He runs faster than the wind.", "He runs very fast."),
         ("This essay will take forever to finish.", "The essay will take a long time."), ("I could sleep for a year.", "I am very tired."),
         ("The suitcase was crammed with everything she owned.", "The suitcase was very full."), ("Everybody in the world was at that concert.", "The concert was very crowded."),
         ("The movie was so boring I aged ten years.", "The movie was very boring."), ("Her laugh could be heard in the next county.", "Her laugh was very loud."),
         ("I’ve told him a hundred times to stop.", "I have told him often."), ("These shoes cost a fortune.", "The shoes were very expensive.")]
PARADOX = [("The more you learn, the more you realize how little you know.", "Learning shows us how much we still do not know."),
           ("To be truly free, you must accept some rules.", "Freedom depends on order and limits."),
           ("Less is more.", "Simplicity can be more effective than excess."),
           ("I must be cruel to be kind.", "A painful action can be done for someone’s good."),
           ("Sometimes you have to lose to win.", "A short-term loss can lead to a greater success."),
           ("The only constant is change.", "Change is the one thing that never stops."),
           ("Nobody goes to that restaurant anymore; it’s too crowded.", "The restaurant is so popular that people avoid it."),
           ("The quieter you become, the more you hear.", "Silence makes us notice more."),
           ("You have to spend money to make money.", "Investment is needed before profit."),
           ("Slow down to go faster.", "Careful work prevents costly mistakes."),
           ("The best way to keep a friend is to give her freedom.", "Holding on too tightly can push someone away."),
           ("He was a wise fool.", "He seemed foolish but understood important truths."),
           ("Failure is the key to success.", "We learn from failures, which leads to success."),
           ("The only rule is that there are no rules.", "There are no fixed rules, so freedom itself is the guide."),
           ("I am nobody, and that makes me free.", "Having no fame means having no expectations to meet."),
           ("We have to destroy the old bridge to save the river.", "Removing the bridge will protect the river."),
           ("The harder I work, the luckier I get.", "Effort creates what looks like luck."),
           ("Saying no can be the most generous answer.", "Refusing can sometimes help someone more than agreeing."),
           ("The cure was worse than the disease.", "The solution caused more harm than the original problem."),
           ("In order to be heard, she whispered.", "Speaking softly made people lean in and listen."),
           ("Deep down, he is very shallow.", "His inner self has little depth, despite appearances."),
           ("This is the beginning of the end.", "This moment starts the final stage.")]
UNDER = [("After the hurricane flattened the town, the mayor said, “We’ve had a bit of wind.”", "The storm was extremely destructive."),
         ("The surgeon, after a twelve-hour operation, said, “That was a little tiring.”", "The operation was exhausting."),
         ("“It’s not the worst idea I’ve ever heard,” she said about the brilliant plan.", "She thinks the plan is very good."),
         ("Winning the lottery was “a nice surprise,” he admitted.", "Winning the lottery was life-changing."),
         ("The scientist called the discovery of a new planet “mildly interesting.”", "The discovery was very important."),
         ("Climbing Everest without oxygen is “a bit of a challenge,” the guide joked.", "Climbing Everest without oxygen is extremely hard."),
         ("After the team lost 50–0, the coach said, “We have some things to work on.”", "The team played terribly."),
         ("She described her broken leg as “a minor inconvenience.”", "Her injury was serious."),
         ("The desert at noon was “a little warm,” the hikers agreed.", "The desert was extremely hot."),
         ("“He’s not unfamiliar with hard work,” her father said of the champion.", "The champion works extremely hard."),
         ("The flooded basement was “slightly damp.”", "The basement was badly flooded."),
         ("Losing her job, her car and her apartment in one week was “not ideal.”", "It was a terrible week."),
         ("The billionaire said he was “doing okay” financially.", "He is extremely rich."),
         ("The volcano’s eruption was “something of an event,” the reporter said.", "The eruption was a huge disaster."),
         ("“I’ve had better days,” said the man whose house had just burned down.", "It was a devastating day."),
         ("The judge said the fraud was “not entirely honest.”", "The fraud was seriously dishonest."),
         ("The Olympic champion said the race was “pretty good.”", "The race was outstanding."),
         ("After the blizzard buried the cars, Dad said, “Looks like a little snow.”", "There was a huge amount of snow."),
         ("Her twenty-hour flight was “a long-ish trip.”", "The trip was very long."),
         ("The chef described his award-winning soup as “edible.”", "The soup was excellent."),
         ("“That wasn’t terrible,” the critic said of the masterpiece.", "The work was excellent."),
         ("“A small setback,” the company said after its factory burned down.", "The loss was enormous.")]
FIG11 = {"hyperbole": "<b>Hyperbole</b> is extreme exaggeration for emphasis or humor.",
         "paradox": "A <b>paradox</b> is a statement that seems to contradict itself but reveals a truth.",
         "understatement": "<b>Understatement</b> makes something seem much smaller or less important than it is.",
         "oxymoron": "An <b>oxymoron</b> joins two opposite words, such as <i>deafening silence</i>."}


def u_figures(U, P):
    R = U.R
    OX = [t[0] for t in OXY if t[1] in t[0]]
    SRC = {"hyperbole": [x[0] for x in HYPER], "paradox": [x[0] for x in PARADOX], "understatement": [x[0] for x in UNDER], "oxymoron": OX}

    def m_id():
        k = R.choice(["hyperbole", "paradox", "understatement", "hyperbole", "paradox", "understatement", "oxymoron"])
        s = R.choice(SRC[k])
        return item("Which figure of speech is used?<br>%s" % q(s), k, [x for x in FIG11 if x != k], FIG11[k])

    def mk(data, name, ask):
        def m():
            s, mean = R.choice(data)
            o = R.sample([x[1] for x in data if x[1] != mean], 3)
            return item("%s<br>%s" % (ask, q(s)), mean, o, "%s The real meaning: <i>%s</i>" % (FIG11[name], mean))
        m.__name__ = "m_" + name
        return m

    sets = U.sets([
        ("Name the figure of speech", [(m_id, 20)]),
        ("What does the paradox reveal?", [(mk(PARADOX, "paradox", "What truth does this paradox express?"), 20)]),
        ("What does the understatement really mean?", [(mk(UNDER, "understatement", "What does this understatement really mean?"), 20)]),
        ("What does the hyperbole really mean?", [(mk(HYPER, "hyperbole", "What does this hyperbole really mean?"), 20)]),
        ("Mixed practice", [(m_id, 20)]),
    ])
    body = lesson(
        "<p>Figures of speech say one thing and mean another. Ask what the literal words say, then what the writer really means.</p>"
        "<ul><li><b>Hyperbole:</b> exaggeration. <i>This backpack weighs a ton.</i></li>"
        "<li><b>Understatement:</b> saying less. <i>We’ve had a bit of wind</i> (after a hurricane).</li>"
        "<li><b>Paradox:</b> a seeming contradiction that is true. <i>The more you learn, the more you realize how little you know.</i></li>"
        "<li><b>Oxymoron:</b> two opposite words. <i>a deafening silence</i></li></ul>",
        [("The quieter you become, the more you hear.", ["Becoming quieter seems to mean hearing less.", "But silence lets us notice more."], "paradox"),
         ("“I’ve had better days,” said the man whose house had burned down.", ["The words make the disaster sound small."], "understatement")],
        ["Confusing paradox (a whole statement) with oxymoron (two words).", "Reading understatement literally and missing the humor or irony.",
         "Thinking hyperbole is a lie; it is an obvious exaggeration, not meant to deceive."])
    faq = [("Why use understatement?", "It can create dry humor, show modesty, or make a disaster feel even more serious by contrast."),
           ("What is the role of paradox in literature?", "A paradox makes readers stop and think, often pointing to a deeper truth about life."),
           ("Is hyperbole acceptable in formal essays?", "Sparingly. In argument, exaggeration can weaken credibility.")]
    return dict(code="L.11-12.5a", std="Interpret figures of speech (e.g., hyperbole, paradox) in context and analyze their role in the text.",
                title="Hyperbole, Paradox and Understatement", short="Hyperbole and paradox",
                meta="Free Grades 11–12 figurative language worksheets: identify hyperbole, paradox, understatement and oxymoron and explain what they really mean. 100 questions with answers (Common Core L.11-12.5a).",
                kb="Say more, say less, or seem to contradict", ks="Hyperbole exaggerates, understatement says less, and a paradox seems to contradict itself but reveals a truth.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ Latin and foreign phrases (L.11-12.4c)
# (phrase, language, meaning, sentence with ___)
FOR = [("ad hoc", "Latin", "formed for one specific purpose", "The principal formed an ___ committee to plan the reunion."),
       ("bona fide", "Latin", "genuine; real", "The museum confirmed it was a ___ Van Gogh."),
       ("de facto", "Latin", "existing in fact, though not officially", "With no official leader, Maya became the ___ captain."),
       ("per capita", "Latin", "for each person", "The town spends more on parks ___ than any city in the state."),
       ("status quo", "Latin", "the existing state of affairs", "Many voters wanted change, but the council preferred the ___."),
       ("vice versa", "Latin", "the other way around", "Cats chase mice, not ___."),
       ("quid pro quo", "Latin", "a favor given in return for something", "The senator denied any ___ with the donor."),
       ("carpe diem", "Latin", "seize the day", "Her motto was ___, so she signed up for every adventure."),
       ("pro bono", "Latin", "done for free, for the public good", "The lawyer took the case ___."),
       ("alma mater", "Latin", "the school one graduated from", "He donated a library to his ___."),
       ("ad nauseam", "Latin", "to a sickening or tiresome degree", "He repeated the same story ___."),
       ("magnum opus", "Latin", "a person’s greatest work", "Many critics call the novel her ___."),
       ("persona non grata", "Latin", "an unwelcome person", "After the scandal, he was ___ at the club."),
       ("verbatim", "Latin", "in exactly the same words", "The reporter quoted the statement ___."),
       ("mea culpa", "Latin", "an admission of fault", "The CEO’s public ___ calmed angry customers."),
       ("ad infinitum", "Latin", "endlessly; forever", "The list of complaints could go on ___."),
       ("in absentia", "Latin", "while absent", "Because she was abroad, she received her diploma ___."),
       ("caveat emptor", "Latin", "let the buyer beware", "At a garage sale, the rule is ___."),
       ("faux pas", "French", "an embarrassing social mistake", "Wearing white to the wedding was a serious ___."),
       ("déjà vu", "French", "the feeling of having experienced something before", "Walking into the old school gave him a strong sense of ___."),
       ("raison d’être", "French", "the most important reason for existing", "Music was her ___."),
       ("avant-garde", "French", "new and experimental, especially in art", "The gallery shows ___ sculpture."),
       ("coup d’état", "French", "a sudden, illegal seizure of government", "The general led a ___ against the president."),
       ("laissez-faire", "French", "a policy of letting things take their own course", "The manager’s ___ style let workers set their own hours."),
       ("carte blanche", "French", "complete freedom to act", "The director gave the designer ___ with the costumes."),
       ("rendezvous", "French", "a meeting at an agreed time and place", "The spies arranged a ___ at the train station."),
       ("tête-à-tête", "French", "a private conversation between two people", "The two leaders had a brief ___ before the summit."),
       ("bon voyage", "French", "have a good trip", "We waved and shouted ___ as the ship left."),
       ("zeitgeist", "German", "the spirit of a time", "The song captured the ___ of the 1960s."),
       ("wanderlust", "German", "a strong desire to travel", "Her ___ took her to thirty countries."),
       ("schadenfreude", "German", "pleasure at someone else’s misfortune", "He felt a twinge of ___ when his rival tripped."),
       ("doppelgänger", "German", "a person who looks exactly like another", "I met my ___ at the airport; we even wore the same jacket."),
       ("angst", "German", "a feeling of deep anxiety", "The novel captures teenage ___."),
       ("aficionado", "Spanish", "an enthusiastic fan or expert", "As a jazz ___, he owns hundreds of records."),
       ("siesta", "Spanish", "an afternoon rest or nap", "The shops close for a ___ after lunch."),
       ("bravado", "Spanish", "a show of boldness to impress others", "His ___ disappeared when the real test began.")]
LANGS = ["Latin", "French", "German", "Spanish"]
FOR_KIND = {"vice versa": "adv", "per capita": "adv", "pro bono": "adv", "verbatim": "adv", "ad nauseam": "adv", "ad infinitum": "adv", "in absentia": "adv",
            "ad hoc": "adj", "bona fide": "adj", "de facto": "adj", "avant-garde": "adj", "laissez-faire": "adj"}


def u_foreign(U, P):
    R = U.R

    def m_mean():
        p, l, m, s = R.choice(FOR)
        o = R.sample([x[2] for x in FOR if x[0] != p], 3)
        return item("What does <b>%s</b> mean?" % p, m, o, "<i>%s</i> (%s): %s." % (p, l, m))

    def m_fill():
        p, l, m, s = R.choice(FOR)
        k = FOR_KIND.get(p, "noun")
        o = R.sample([x[0] for x in FOR if (FOR_KIND.get(x[0], "noun") == "noun") != (k == "noun")], 3)
        return item("Which phrase completes the sentence?<br>%s" % q(s), p, o, "<i>%s</i> means %s." % (p, m))

    def m_word():
        p, l, m, s = R.choice(FOR)
        o = R.sample([x[0] for x in FOR if x[0] != p], 3)
        return item("Which phrase means <b>%s</b>?" % m, p, o, "<i>%s</i> (%s): %s." % (p, l, m))

    def m_lang():
        p, l, m, s = R.choice(FOR)
        return item("From which language does <b>%s</b> come into English?" % p, l, [x for x in LANGS if x != l],
                    "<i>%s</i> comes from %s and means %s." % (p, l, m))

    sets = U.sets([
        ("What does it mean?", [(m_mean, 20)]),
        ("Complete the sentence", [(m_fill, 20)]),
        ("Which phrase fits the meaning?", [(m_word, 20)]),
        ("Where does it come from?", [(m_lang, 20)]),
        ("Mixed practice", [(m_mean, 7), (m_fill, 7), (m_word, 6)]),
    ])
    body = lesson(
        "<p>English borrows many phrases from Latin, French, German and Spanish. A good dictionary gives each phrase’s <b>meaning</b>, <b>pronunciation</b> and <b>etymology</b> (origin).</p>"
        "<ul><li>Latin: <i>status quo, de facto, bona fide, per capita</i></li>"
        "<li>French: <i>faux pas, déjà vu, carte blanche, avant-garde</i></li>"
        "<li>German: <i>zeitgeist, wanderlust, schadenfreude</i></li>"
        "<li>Spanish: <i>aficionado, siesta, bravado</i></li></ul>",
        [("With no official leader, Maya became the ___ captain.", ["She is captain in fact, not officially.", "In fact but not officially = de facto."], "de facto"),
         ("Where does wanderlust come from?", ["wandern means to hike in German; Lust means desire."], "German")],
        ["Mixing up de facto (in fact) and ad hoc (for one purpose).", "Using vice versa when the reverse does not make sense.",
         "Guessing the meaning from sound alone instead of checking a dictionary."])
    faq = [("Should foreign phrases be italicized?", "Phrases that are fully part of English (status quo, rendezvous) are usually not; less familiar ones often are. Check your style guide."),
           ("How do I find a phrase’s origin?", "Look at the etymology section of a dictionary entry, often in brackets near the definition."),
           ("Do these phrases make writing better?", "Only when they are precise and your reader knows them. Plain English is often clearer.")]
    return dict(code="L.11-12.4c", std="Consult general and specialized reference materials (e.g., dictionaries, glossaries, thesauruses), both print and digital, to find the pronunciation of a word or determine or clarify its precise meaning, its part of speech, its etymology, or its standard usage.",
                title="Latin and Foreign Phrases in English", short="Foreign phrases",
                meta="Free Grades 11–12 vocabulary worksheets on Latin, French, German and Spanish phrases used in English: meanings, context and etymology. 100 questions with answers (Common Core L.11-12.4c).",
                kb="Borrowed words, precise meanings", ks="Phrases like status quo, faux pas and zeitgeist came from other languages. A dictionary gives their meaning and etymology.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ academic vocabulary (L.11-12.6)
# (word, part of speech, meaning, sentence with ___)
ACAD = [("ambiguous", "adj", "open to more than one interpretation", "The ending of the film was ___, so viewers argued about it."),
        ("arbitrary", "adj", "based on chance or whim, not reason", "The rule seemed ___ because nobody could explain it."),
        ("coherent", "adj", "logical and well organized", "Her argument was clear and ___."),
        ("comprehensive", "adj", "including nearly everything", "The study offers a ___ review of the research."),
        ("credible", "adj", "believable; trustworthy", "A ___ witness had no reason to lie."),
        ("empirical", "adj", "based on observation or experiment", "The claim needs ___ evidence, not just opinion."),
        ("explicit", "adj", "stated clearly and directly", "The instructions were ___: no phones during the test."),
        ("implicit", "adj", "suggested but not stated directly", "There was an ___ threat in his polite words."),
        ("inherent", "adj", "existing as a natural, permanent part", "Every investment carries ___ risk."),
        ("objective", "adj", "based on facts, not feelings", "A judge must remain ___."),
        ("subjective", "adj", "based on personal feelings or opinions", "Taste in music is highly ___."),
        ("pragmatic", "adj", "practical rather than idealistic", "She took a ___ approach and fixed the simplest problem first."),
        ("redundant", "adj", "unnecessary because it repeats something", "Cut the ___ sentence that repeats your thesis."),
        ("tentative", "adj", "not certain or final", "We made ___ plans to meet on Friday."),
        ("viable", "adj", "able to work successfully", "Solar power is a ___ option for the school."),
        ("feasible", "adj", "possible to do", "Is it ___ to finish the bridge by June?"),
        ("prevalent", "adj", "widespread; common", "Smartphone use is ___ among teenagers."),
        ("unprecedented", "adj", "never done or known before", "The city faced ___ flooding."),
        ("quantitative", "adj", "measured in numbers", "The survey produced ___ data such as percentages."),
        ("qualitative", "adj", "describing qualities rather than numbers", "Interviews gave us ___ data about how people felt."),
        ("concede", "verb", "to admit that something is true", "The candidate had to ___ that her opponent made a fair point."),
        ("contradict", "verb", "to say the opposite of", "The new evidence seems to ___ the official report."),
        ("deduce", "verb", "to reach a conclusion by reasoning", "From the muddy boots, the detective could ___ that he had been outside."),
        ("mitigate", "verb", "to make less severe", "Planting trees can ___ the effects of heat in cities."),
        ("refute", "verb", "to prove wrong", "The scientist used new data to ___ the old theory."),
        ("scrutinize", "verb", "to examine very closely", "Editors ___ every fact before printing."),
        ("substantiate", "verb", "to support with evidence", "You must ___ your claim with sources."),
        ("synthesize", "verb", "to combine ideas into a whole", "A good essay will ___ information from several sources."),
        ("undermine", "verb", "to weaken gradually", "Constant rumors can ___ trust in a team."),
        ("validate", "verb", "to confirm or prove to be true", "The second experiment helped ___ the results."),
        ("delineate", "verb", "to describe or mark precisely", "The contract will ___ each person’s duties."),
        ("advocate", "verb", "to publicly support", "Students ___ for longer library hours."),
        ("consensus", "noun", "general agreement", "After a long debate, the group reached a ___."),
        ("discrepancy", "noun", "a difference between things that should match", "The auditor noticed a ___ between the two reports."),
        ("anomaly", "noun", "something unusual that does not fit a pattern", "A snowstorm in May was an ___."),
        ("catalyst", "noun", "something that causes change", "The speech was a ___ for the protest movement."),
        ("criterion", "noun", "a standard used for judging", "Originality is one ___ for the contest."),
        ("hypothesis", "noun", "a proposed explanation to be tested", "The experiment tested her ___ that plants grow faster with music."),
        ("paradigm", "noun", "a model or typical pattern of thinking", "The invention caused a ___ shift in how people communicate."),
        ("rationale", "noun", "the reasons behind a decision", "The school explained its ___ for the new schedule."),
        ("nuance", "noun", "a subtle difference in meaning or feeling", "Translators must capture every ___ of the poem."),
        ("premise", "noun", "an idea on which an argument is based", "The argument fails because its ___ is false."),
        ("implication", "noun", "a likely consequence or hidden meaning", "Consider the ___ of the new law for small businesses."),
        ("bias", "noun", "an unfair preference for one side", "The article showed a clear ___ toward one candidate.")]


def u_academic(U, P):
    R = U.R

    def m_mean():
        w, p, m, s = R.choice(ACAD)
        o = R.sample([x[2] for x in ACAD if x[0] != w and x[1] == p], 3)
        return item("What does <b>%s</b> mean?" % w, m, o, "<i>%s</i> (%s): %s." % (w, p, m))

    def m_word():
        w, p, m, s = R.choice(ACAD)
        o = R.sample([x[0] for x in ACAD if x[0] != w and x[1] == p], 3)
        return item("Which word means <b>%s</b>?" % m, w, o, "<i>%s</i> means %s." % (w, m))

    def m_fill():
        w, p, m, s = R.choice(ACAD)
        o = R.sample([x[0] for x in ACAD if x[1] != p], 3)
        return item("Which word best completes the sentence?<br>%s" % q(s), w, o, "<i>%s</i> means %s." % (w, m))

    def m_use():
        w, p, m, s = R.choice(ACAD)
        other = [x for x in ACAD if (x[1] == "verb") != (p == "verb")]
        o = R.sample(other, 3)
        bw = "<b>%s</b>" % w
        return item("Which sentence uses <b>%s</b> correctly?" % w, s.replace("___", bw), [x[3].replace("___", bw) for x in o],
                    "<i>%s</i> (%s) means %s." % (w, p, m))

    sets = U.sets([
        ("What does it mean?", [(m_mean, 20)]),
        ("Which word fits the meaning?", [(m_word, 20)]),
        ("Complete the sentence", [(m_fill, 20)]),
        ("Use the word correctly", [(m_use, 20)]),
        ("Mixed practice", [(m_mean, 7), (m_fill, 7), (m_use, 6)]),
    ])
    body = lesson(
        "<p><b>Academic vocabulary</b> appears across subjects: in science reports, history essays and news analysis. Knowing these words helps you read complex texts and write precisely.</p>"
        "<ul><li>Words for evidence: <i>empirical, credible, substantiate, validate</i></li>"
        "<li>Words for argument: <i>concede, refute, premise, rationale</i></li>"
        "<li>Words for meaning: <i>explicit, implicit, ambiguous, nuance</i></li></ul>",
        [("The claim needs ___ evidence, not just opinion.", ["The contrast is with opinion.", "Evidence from observation or experiment = empirical."], "empirical"),
         ("The candidate had to ___ that her opponent made a fair point.", ["She admits something is true."], "concede")],
        ["Confusing explicit (stated) with implicit (suggested).", "Using refute to mean simply disagree; refute means prove wrong.",
         "Mixing up the singular criterion and the plural criteria."])
    faq = [("How can I learn academic words faster?", "Notice them in your reading, use them in your own writing, and group them by use: evidence words, argument words and so on."),
           ("Is it better to use a big word or a simple one?", "Use the most precise word. Academic words are useful when they say exactly what you mean."),
           ("What is the plural of criterion?", "Criteria. One criterion, two criteria.")]
    return dict(code="L.11-12.6", std="Acquire and use accurately general academic and domain-specific words and phrases, sufficient for reading, writing, speaking, and listening at the college and career readiness level; demonstrate independence in gathering vocabulary knowledge when considering a word or phrase important to comprehension or expression.",
                title="Academic Vocabulary", short="Academic vocabulary",
                meta="Free Grades 11–12 academic vocabulary worksheets: meanings and correct use of words like empirical, concede, refute, ambiguous and mitigate. 100 questions with answers (Common Core L.11-12.6).",
                kb="Precise words for college and careers", ks="Words like empirical, refute and implicit appear in every subject. Know the meaning and use each one precisely.",
                body=body, faq=faq, sets=sets)


UNITS = [("hyphenation", 1, u_hyphen), ("contested-usage", 2, u_usage), ("commonly-confused-words", 3, u_confused),
         ("sentence-variety-and-syntax", 4, u_syntax), ("hyperbole-paradox-and-understatement", 5, u_figures),
         ("latin-and-foreign-phrases", 6, u_foreign), ("academic-vocabulary", 7, u_academic)]
