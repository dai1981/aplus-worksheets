# -*- coding: utf-8 -*-
"""SAT Reading and Writing: Standard English Conventions (boundaries; form, structure, and sense), Expression of Ideas (transitions)
and Craft and Structure (words in context). Short texts are built from the sentence banks below; every question has one correct answer."""
from sci_common import lesson
from us_sat_h import TIER, mcq, pick

SEC, EXP, CRAFT = "Standard English Conventions", "Expression of Ideas", "Craft and Structure"
Q_SEC = "Which choice completes the text so that it conforms to the conventions of Standard English?"
BL = "______"

FIRST = ["Ana", "Ben", "Carmen", "Darius", "Elena", "Farah", "Gabriel", "Hana", "Ibrahim", "Jada", "Kenji", "Lucia", "Malik", "Nadia", "Omar", "Priya", "Quentin",
         "Rosa", "Samir", "Tessa", "Uma", "Victor", "Wen", "Ximena", "Yusuf", "Zara", "Aiden", "Bianca", "Chen", "Dina", "Emeka", "Fiona", "Hiro", "Isabel", "Jonah",
         "Keisha", "Leo", "Mei", "Nikhil", "Olga"]
LAST = ["Alvarez", "Baker", "Chowdhury", "Delgado", "Edwards", "Fischer", "Garcia", "Hassan", "Ito", "Johnson", "Kowalski", "Lee", "Mensah", "Nakamura", "Okafor",
        "Patel", "Quinn", "Reyes", "Silva", "Tanaka", "Underwood", "Vargas", "Wong", "Yilmaz", "Zhang", "Adeyemi", "Brooks", "Castillo", "Dubois", "Ellis",
        "Ferreira", "Gupta", "Haddad", "Ivanova", "Jensen", "Kim", "Larsen", "Moreno", "Novak", "Ortiz"]
ROLE = ["biologist", "historian", "chemist", "economist", "geologist", "linguist", "astronomer", "engineer", "sociologist", "ecologist", "archaeologist",
        "botanist", "physicist", "anthropologist", "marine scientist", "art historian", "psychologist", "climate scientist"]


def person(R):
    return "%s %s" % (pick(R, FIRST), pick(R, LAST))


def surname(n):
    return n.split()[-1]


# ------------------------------------------------------------ clause banks (independent clause pairs)
# (first clause, second clause starting with a lowercase word). Each pair reads well joined by a semicolon or a period.
PAIRS = [
    ("the river had flooded the lower fields", "farmers moved their cattle to higher ground"),
    ("the museum's new wing opened in March", "more than ten thousand people visited in the first week"),
    ("the experiment was repeated three times", "each trial produced nearly the same result"),
    ("the old bridge could no longer carry heavy trucks", "the city built a wider one just upstream"),
    ("the bees visited the purple flowers most often", "the white flowers received far fewer visits"),
    ("the novel was first published in a magazine", "it appeared as a book two years later"),
    ("the volcano had been quiet for centuries", "scientists still monitored it closely"),
    ("the team mapped every tree in the plot", "they then measured how much each one grew"),
    ("the composer wrote the piece for a small choir", "it is now often performed by full orchestras"),
    ("the coral reef lost much of its color during the heat wave", "parts of it recovered within a year"),
    ("the factory switched to solar power", "its energy costs dropped sharply"),
    ("the ancient road connected two trading cities", "merchants used it for more than five hundred years"),
    ("the students recorded bird songs at dawn", "they later sorted the recordings by species"),
    ("the glacier has retreated about a mile since 1950", "a lake now fills the valley it once covered"),
    ("the painter mixed her own pigments", "her colors are unusually bright"),
    ("the library digitized its oldest maps", "researchers anywhere can now study them online"),
    ("the drought lasted three summers", "the reservoir fell to its lowest level in decades"),
    ("the robot was designed to explore caves", "it can squeeze through gaps only a few inches wide"),
    ("the language has no written form", "elders pass it on through songs and stories"),
    ("the telescope collected light for twelve hours", "the faint galaxy finally became visible"),
    ("the farmers planted beans between the rows of corn", "the beans added nitrogen to the soil"),
    ("the poet rarely gave interviews", "little is known about how she wrote"),
    ("the octopus opened the jar in under a minute", "the researchers were surprised by its speed"),
    ("the town relied on fishing for centuries", "tourism is now its largest industry"),
    ("the architect used local stone for the walls", "the building blends into the hillside"),
    ("the survey reached more than two thousand households", "its results are widely cited"),
    ("the seeds can survive for decades in dry soil", "they sprout only after heavy rain"),
    ("the film was shot in a single day", "the actors rehearsed for a month beforehand"),
    ("the new vaccine was tested on thousands of volunteers", "no serious side effects were found"),
    ("the island has no native land mammals", "birds fill many of the roles that mammals play elsewhere"),
    ("the market sold spices from across the region", "it became a meeting place for traders"),
    ("the engineers added sensors to the dam", "they can now detect small cracks early"),
    ("the tortoises were tagged with tiny trackers", "their daily routes could be followed for months"),
    ("the playwright based the story on her grandmother's life", "many details in it are true"),
    ("the bacteria survived in boiling water", "scientists study them to learn how proteins stay stable"),
    ("the sculpture was carved from a single block of marble", "it took the artist six years to finish"),
    ("the city planted thousands of trees", "summer temperatures in some neighborhoods fell"),
    ("the letters were written in a private code", "historians needed years to read them"),
    ("the wolves returned to the park in 1995", "the number of elk began to fall"),
    ("the chef grows most of her own vegetables", "the menu changes with the seasons"),
]
LISTS = [("The expedition carried three essential tools", ["a compass", "a satellite phone", "a water filter"]),
         ("The recipe calls for only four ingredients", ["flour", "water", "salt", "yeast"]),
         ("The study compared three kinds of soil", ["sand", "clay", "loam"]),
         ("The festival featured performers from three countries", ["Brazil", "Ghana", "Japan"]),
         ("The exhibit focused on two of the artist's favorite subjects", ["harbors", "city markets"]),
         ("The garden was designed to attract three kinds of pollinators", ["bees", "butterflies", "hummingbirds"]),
         ("The report identified two main causes of the delay", ["bad weather", "a shortage of parts"]),
         ("The course covers three periods of history", ["the Renaissance", "the Enlightenment", "the Industrial Revolution"]),
         ("The team tested the drone in three conditions", ["heavy rain", "strong wind", "extreme cold"]),
         ("The cookbook is organized around four seasons", ["spring", "summer", "fall", "winter"]),
         ("The researchers measured two features of each leaf", ["its length", "its thickness"]),
         ("The town is known for three local crafts", ["weaving", "pottery", "woodcarving"]),
         ("The app reminds users to do two things each day", ["drink water", "stretch"]),
         ("The museum's collection includes three kinds of instruments", ["drums", "flutes", "harps"])]
APPOS = [("a geologist at Columbia University", "mapped the floor of the Atlantic Ocean"),
         ("a botanist from Kenya", "identified a new species of orchid"),
         ("an engineer at a small startup", "designed a cheaper water pump"),
         ("a historian of medieval trade", "traced the routes of silk merchants"),
         ("a marine biologist based in Hawaii", "studies how corals respond to warm water"),
         ("a linguist who works with Indigenous communities", "recorded the last fluent speakers of the language"),
         ("an astronomer at a mountaintop observatory", "discovered a comet in 2019"),
         ("a chemist known for her work on batteries", "developed a safer electrolyte"),
         ("a sociologist at a public university", "surveyed workers in three cities"),
         ("an archaeologist who specializes in pottery", "dated the site to about 3000 BCE"),
         ("an ecologist studying urban wildlife", "tracked foxes across the city"),
         ("a poet and translator", "published a collection in two languages")]
SUBJ_PHRASE = [("The results of the survey", "suggest", "that most residents support the plan"),
               ("The paintings in the east gallery", "show", "scenes of daily life in the 1800s"),
               ("Data collected by the weather balloons", "indicate", "a sudden drop in humidity"),
               ("The bones found at the site", "belong", "to a species of small horse"),
               ("Several studies of the river", "have shown", "that its water is getting warmer"),
               ("The tools used by the early farmers", "were made", "mostly of stone and bone"),
               ("A recording of the speech", "was found", "in a box of old radio tapes"),
               ("The leaves of the plant", "contain", "a bitter chemical that keeps insects away"),
               ("Researchers at the university", "found", "that the bacteria can survive without oxygen"),
               ("The author's first novel", "tells", "the story of a family of sailors")]


def cap(s):
    return s[0].upper() + s[1:]


def bound(R, lv):
    k = pick(R, TIER(lv, ("semi", "colon_list", "nopunct"), ("semi", "appos", "colon_list", "nopunct", "period"), ("appos", "dash", "semi", "colon_list", "intro"),
                     ("dash", "appos", "semi", "intro", "period", "colon_list")))
    if k in ("semi", "period"):
        a, b = R.choice(PAIRS)
        w = b.split(" ", 1)
        last = a.rsplit(" ", 1)
        name = person(R)
        lead = R.choice(("According to %s, " % name, "As %s notes, " % name, "In %s's report, " % name, ""))
        sent = (lead + a) if lead else cap(a)
        head, tail = sent.rsplit(" ", 1)
        if k == "semi":
            ans = "%s; %s" % (tail, w[0])
            wr = ["%s, %s" % (tail, w[0]), "%s %s" % (tail, w[0]), "%s: and %s" % (tail, w[0])]
            why = "Both parts are complete sentences, so they need a semicolon (or a period). A comma alone makes a comma splice, and no punctuation makes a run-on."
        else:
            ans = "%s. %s" % (tail, cap(w[0]))
            wr = ["%s, %s" % (tail, w[0]), "%s %s" % (tail, w[0]), "%s and %s" % (tail, w[0])]
            why = "Both parts are complete sentences, so they must be separated by a period (or a semicolon). A comma alone makes a comma splice."
        q = "%s %s %s.<br><br>%s" % (head, BL, w[1], Q_SEC)
        return mcq(q, ans, wr, "%s The answer is <b>%s</b>." % (why, ans))
    if k == "colon_list":
        lead, items = R.choice(LISTS)
        if len(items) == 2:
            lst = "%s and %s" % tuple(items)
        else:
            lst = ", ".join(items[:-1]) + ", and " + items[-1]
        head, tail = lead.rsplit(" ", 1)
        first = lst.split(" ", 1)
        ans = "%s: %s" % (tail, first[0])
        wr = ["%s; %s" % (tail, first[0]), "%s, %s" % (tail, first[0]), "%s %s" % (tail, first[0])]
        q = "%s %s %s.<br><br>%s" % (head, BL, first[1], Q_SEC)
        return mcq(q, ans, wr, "The first part is a complete sentence that introduces a list, so a colon is correct: <b>%s</b>. A semicolon must join two complete sentences, and a comma or nothing runs the list into the sentence." % ans)
    if k == "nopunct":
        subj, verb, rest = R.choice(SUBJ_PHRASE)
        head, tail = subj.rsplit(" ", 1)
        intro = R.choice(("", "According to %s, " % person(R), "In a recent article, "))
        s0 = (intro + head[0].lower() + head[1:]) if intro else head
        ans = "%s %s" % (tail, verb.split()[0])
        wr = ["%s, %s" % (tail, verb.split()[0]), "%s; %s" % (tail, verb.split()[0]), "%s: %s" % (tail, verb.split()[0])]
        rest_v = (verb.split(" ", 1)[1] + " " if " " in verb else "") + rest
        q = "%s %s %s.<br><br>%s" % (s0, BL, rest_v, Q_SEC)
        return mcq(q, ans, wr, "No punctuation belongs between a subject (%s) and its verb (%s). The answer is <b>%s</b>." % (subj[0].lower() + subj[1:], verb, ans))
    if k in ("appos", "dash"):
        desc, pred = R.choice(APPOS)
        name = person(R)
        pv = pred.split(" ", 1)
        last = desc.rsplit(" ", 1)
        if k == "appos":
            ans = "%s, %s" % (last[1], pv[0])
            wr = ["%s %s" % (last[1], pv[0]), "%s; %s" % (last[1], pv[0]), "%s—%s" % (last[1], pv[0])]
            q = "%s, %s %s %s.<br><br>%s" % (name, last[0], BL, pv[1], Q_SEC)
            why = "The description %s is extra information set off by a comma before it, so it must be closed with a matching comma" % (desc,)
        else:
            ans = "%s—%s" % (last[1], pv[0])
            wr = ["%s, %s" % (last[1], pv[0]), "%s %s" % (last[1], pv[0]), "%s; %s" % (last[1], pv[0])]
            q = "%s—%s %s %s.<br><br>%s" % (name, last[0], BL, pv[1], Q_SEC)
            why = "The description %s is set off by a dash before it, so it must be closed with a matching dash" % (desc,)
        return mcq(q, ans, wr, "%s: <b>%s</b>." % (why, ans))
    # intro: introductory phrase then comma
    a, b = R.choice(PAIRS)
    yr = R.randint(1890, 2020)
    intro = R.choice(("In %d" % yr, "After years of debate", "Despite the cost", "For the first time", "By the end of the decade", "Over the next century"))
    words = a.split(" ", 1)
    ans = "%s, %s" % (intro.rsplit(" ", 1)[1], words[0])
    head = intro.rsplit(" ", 1)[0]
    wr = ["%s; %s" % (intro.rsplit(" ", 1)[1], words[0]), "%s: %s" % (intro.rsplit(" ", 1)[1], words[0]), "%s, and %s" % (intro.rsplit(" ", 1)[1], words[0])]
    q = "%s %s %s, and %s.<br><br>%s" % (head, BL, words[1], b, Q_SEC)
    return mcq(q, ans, wr, "An introductory phrase is followed by a comma, not a semicolon or colon: <b>%s</b>." % ans)


def boundaries(G):
    sets = G.sets([(1, bound)])
    body = lesson(
        "<p>Boundaries questions ask how to punctuate where one part of a sentence meets another. First decide whether each side is a <b>complete sentence</b> (an independent clause).</p>"
        "<ul><li>Two complete sentences: use a period or a semicolon (or a comma <b>plus</b> and, but, so). A comma alone is a comma splice.</li>"
        "<li>A complete sentence that introduces a list or explanation: use a colon.</li>"
        "<li>Extra information (an appositive) is set off with a matching pair: two commas or two dashes.</li>"
        "<li>No punctuation between a subject and its verb, or between a verb and its object.</li></ul>",
        [("The drought lasted three summers___ the reservoir fell.", ["Both sides are complete sentences."], "summers; the"),
         ("Marie Tharp, a geologist at Columbia___ mapped the ocean floor.", ["Close the appositive with a comma."], "Columbia, mapped"),
         ("The results of the survey___ suggest …", ["Subject and verb stay together."], "survey suggest")],
        ["Joining two complete sentences with only a comma.",
         "Opening extra information with a dash and closing it with a comma.",
         "Putting a comma between a long subject and its verb."])
    return dict(short="Boundaries", title="SAT Reading and Writing: Boundaries (Punctuation)",
                meta="SAT Reading and Writing practice: 1000 Boundaries questions on semicolons, colons, commas, dashes, comma splices and run-ons, with every answer explained.",
                kb="Is each side a complete sentence?",
                ks="Two complete sentences: period or semicolon. A list after a complete sentence: colon. Extra information: matching commas or dashes.",
                std="Edit text to conform to the conventions of Standard English sentence structure and punctuation (linking clauses, supplements, and items in a series)",
                body=body, sets=sets,
                faq=[("What is the most common Boundaries question?", "Joining two complete sentences. A semicolon or a period works; a comma alone does not."),
                     ("When do I use a colon on the SAT?", "After a complete sentence that introduces a list, an example or an explanation."),
                     ("Can a dash and a comma be used as a pair?", "No. Extra information is set off by two commas or two dashes, not one of each.")])


# ============================================================ form, structure, and sense
AGREE = [("The collection of rare maps", "s", "on display in the library's main hall"),
         ("The reports from each field station", "p", "sent to the central office every week"),
         ("A set of instructions for the new machines", "s", "printed on the inside of the lid"),
         ("The trees along the northern edge of the forest", "p", "taller than those in the south"),
         ("The number of students in the program", "s", "higher than it was last year"),
         ("The bones of the ancient whale", "p", "kept in a climate-controlled room"),
         ("Each of the three paintings", "s", "signed by the artist"),
         ("The effects of the new policy", "p", "still being studied"),
         ("The list of approved projects", "s", "posted on the city's website"),
         ("The leaves on the oldest branch", "p", "smaller than the others"),
         ("One of the earliest printing presses", "s", "housed in the museum"),
         ("The members of the jury", "p", "seated in two rows"),
         ("The song, along with its two companion pieces,", "s", "part of the album's first side"),
         ("The scientists who studied the comet", "p", "surprised by its brightness")]
OWNERS = [("museum", "redesigned", "website"), ("company", "reported", "profits"), ("team", "published", "findings"), ("committee", "released", "report"),
          ("city council", "approved", "budget"), ("river", "overflowed", "banks"), ("species", "expanded", "range"), ("orchestra", "announced", "season"),
          ("university", "renovated", "library"), ("tree", "spread", "roots"), ("bakery", "doubled", "prices"), ("newspaper", "changed", "name")]
OWNERS_P = [("researchers", "shared", "data"), ("volunteers", "donated", "time"), ("farmers", "harvested", "crops"), ("birds", "built", "nests"),
            ("students", "presented", "projects"), ("engineers", "tested", "designs"), ("bees", "abandoned", "hives"), ("musicians", "recorded", "songs")]
PAST = [("In %d, %s", "published", "publishes", "will publish", "has published", "a study of migrating birds"),
        ("In %d, %s", "founded", "founds", "will found", "has founded", "a school for young musicians"),
        ("In %d, %s", "discovered", "discovers", "will discover", "has discovered", "a rare mineral in the cave"),
        ("In %d, %s", "designed", "designs", "will design", "has designed", "a bridge made of bamboo"),
        ("In %d, %s", "wrote", "writes", "will write", "has written", "a book about the history of salt"),
        ("In %d, %s", "began", "begins", "will begin", "has begun", "recording the songs of whales"),
        ("In %d, %s", "built", "builds", "will build", "has built", "the first wind tunnel at the college")]
DANGLE = [("Having studied the fossils for years", "the paleontologist finally identified them",
           ["the fossils were finally identified by the paleontologist", "years of study finally led to the fossils' identification", "the identification of the fossils was finally made"]),
          ("After reading hundreds of letters", "the historian concluded that the war had been unpopular",
           ["the war seemed unpopular to the historian", "the historian's conclusion was that the war had been unpopular", "hundreds of letters showed the historian that the war had been unpopular"]),
          ("Hoping to reduce traffic", "the city added a new bus line",
           ["a new bus line was added by the city", "the city's new bus line was added", "new buses were added to the city's routes"]),
          ("Tested in freezing conditions", "the new battery still held most of its charge",
           ["engineers found that the new battery still held most of its charge", "the engineers' results showed that the battery held most of its charge", "freezing conditions did not drain the new battery"]),
          ("Known for her bright colors", "the painter often worked outdoors",
           ["the painter's work was often done outdoors", "her paintings were often made outdoors", "working outdoors was common for the painter"]),
          ("Built in the 1600s", "the house still has its original beams",
           ["the owners have kept the house's original beams", "the house's original beams are still in place", "its original beams can still be seen in the house"]),
          ("Using a powerful telescope", "the astronomer spotted a distant galaxy",
           ["a distant galaxy was spotted by the astronomer", "the astronomer's telescope revealed a distant galaxy", "a distant galaxy became visible to the astronomer"]),
          ("Surprised by the results", "the researchers repeated the experiment",
           ["the experiment was repeated by the researchers", "the researchers' experiment was repeated", "a second experiment was run by the researchers"]),
          ("Written in a private code", "the letters took historians years to read",
           ["historians needed years to read the letters", "it took years for historians to read the letters", "the historians' work on the letters took years"]),
          ("Raised by her grandmother on a farm", "the novelist often writes about rural life",
           ["rural life is often the subject of the novelist's books", "the novelist's books often describe rural life", "many of the novelist's stories are about rural life"]),
          ("Exhausted after the long climb", "the hikers rested at the top of the hill",
           ["the top of the hill was where the hikers rested", "a rest at the top of the hill was needed by the hikers", "the hikers' rest came at the top of the hill"]),
          ("Designed to explore caves", "the robot can squeeze through narrow gaps",
           ["engineers gave the robot the ability to squeeze through narrow gaps", "narrow gaps are no problem for the robot", "the robot's small body can squeeze through narrow gaps"])]


def form(R, lv):
    k = pick(R, TIER(lv, ("agree", "its", "tense"), ("agree", "pron", "tense", "poss", "its"), ("agree", "pron", "poss", "dangle", "tense"), ("dangle", "poss", "agree", "pron", "tense")))
    if k == "agree":
        subj, num, rest = R.choice(AGREE)
        when = R.choice(("today", "currently", "now"))
        ans = "is" if num == "s" else "are"
        wr = ["are" if num == "s" else "is", "were" if num == "s" else "was", "have been" if num == "s" else "has been"]
        q = "%s %s %s %s.<br><br>%s" % (subj, BL, when, rest, Q_SEC) if "still" not in rest else "%s %s %s.<br><br>%s" % (subj, BL, rest, Q_SEC)
        core = {"The collection of rare maps": "collection", "The reports from each field station": "reports", "A set of instructions for the new machines": "set",
                "The trees along the northern edge of the forest": "trees", "The number of students in the program": "number", "The bones of the ancient whale": "bones",
                "Each of the three paintings": "each", "The effects of the new policy": "effects", "The list of approved projects": "list", "The leaves on the oldest branch": "leaves",
                "One of the earliest printing presses": "one", "The members of the jury": "members", "The song, along with its two companion pieces,": "song",
                "The scientists who studied the comet": "scientists"}[subj]
        return mcq(q, ans, wr, "The subject is <i>%s</i>, which is %s. Ignore the words between the subject and the verb. The sentence is in the present, so the answer is <b>%s</b>." % (
            core, "singular" if num == "s" else "plural", ans))
    if k == "its":
        own, verb, thing = R.choice(OWNERS)
        when = R.choice(("last year", "in 2019", "this spring", "after a long debate", "for the first time"))
        q = "The %s %s %s %s %s.<br><br>%s" % (own, verb, BL, thing, when, Q_SEC)
        return mcq(q, "its", ["it's", "their", "its'"], "The pronoun refers to the %s (singular) and shows ownership, so use <b>its</b>. It's means it is, and its' is never correct." % own)
    if k == "pron":
        if R.random() < 0.5:
            own, verb, thing = R.choice(OWNERS)
            sing = True
        else:
            own, verb, thing = R.choice(OWNERS_P)
            sing = False
        name = person(R)
        q = "According to %s, the %s %s %s %s %s.<br><br>%s" % (name, own, verb, BL, thing, R.choice(("last year", "in 2019", "this spring", "during the summer")), Q_SEC)
        if sing:
            return mcq(q, "its", ["their", "they're", "it's"], "The antecedent is <i>the %s</i>, which is singular, so the possessive pronoun is <b>its</b>." % own)
        return mcq(q, "their", ["its", "they're", "there"], "The antecedent is <i>the %s</i>, which is plural, so the possessive pronoun is <b>their</b>." % own)
    if k == "tense":
        frame, past, pres, fut, perf, obj = R.choice(PAST)
        yr = R.randint(1850, 1999)
        name = person(R)
        q = "%s %s %s. The work is still discussed today.<br><br>%s" % (frame % (yr, name), BL, obj, Q_SEC)
        return mcq(q, past, [pres, fut, perf], "The sentence describes a finished action at a specific past time (in %d), so the simple past <b>%s</b> is correct." % (yr, past))
    if k == "poss":
        n = R.choice(("two", "three", "four", "several"))
        role = R.choice(ROLE)
        thing = R.choice(("findings", "notes", "proposal", "data", "conclusions", "methods"))
        plural = role + "s"
        if R.random() < 0.5:
            q = "%s %s %s were published in the same journal.<br><br>%s" % ("Several" if n == "several" else "The " + n, BL, thing, Q_SEC)
            return mcq(q, plural + "'", [role + "'s", plural, plural + "'s"], "Several %s own the %s, so use the plural possessive: <b>%s'</b>." % (plural, thing, plural))
        name = person(R)
        q = "The %s %s %s were challenged by later studies.<br><br>%s" % (role, BL if False else name + BL, thing, Q_SEC)
        q = "%s, %s %s, presented a theory in %d. The %s %s were challenged by later studies.<br><br>%s" % (
            name, "an" if role[0] in "aeiou" else "a", role, R.randint(1960, 2015), BL, thing, Q_SEC)
        return mcq(q, role + "'s", [plural + "'", role + "s", role + "s'"], "One %s owns the %s, so use the singular possessive: <b>%s's</b>." % (role, thing, role))
    intro, ans, wr = R.choice(DANGLE)
    subj = ans.split(" ")[0] + " " + ans.split(" ")[1]
    who_ = R.choice(("", "According to the article, ", "As the report explains, "))
    q = "%s%s, %s.<br><br>%s" % (who_, intro[0].lower() + intro[1:] if who_ else intro, BL, Q_SEC)
    return mcq(q, ans, wr, "The opening phrase (%s) must describe the noun that comes right after the comma. Only <i>%s</i> can do that, so the answer is <b>%s</b>." % (
        intro.lower(), subj, ans))


def form_sense(G):
    sets = G.sets([(1, form)])
    body = lesson(
        "<p>Form, Structure, and Sense questions test <b>agreement</b> and <b>verb forms</b>. Find the true subject (skip the phrases between it and the verb) and match the verb to it. "
        "Match a pronoun to the noun it replaces: one museum → its, two museums → their.</p>"
        "<ul><li>Possessives: one scientist's notes, two scientists' notes. <i>Its</i> shows ownership; <i>it's</i> means it is.</li>"
        "<li>Tense: a finished action at a stated past time takes the simple past.</li>"
        "<li>A modifier at the start of a sentence must describe the noun that comes right after the comma.</li></ul>",
        [("The collection of rare maps ___ on display.", ["subject: collection (singular)"], "is"),
         ("The three researchers ___ findings", ["plural owners"], "researchers'"),
         ("Having studied the fossils, ___", ["Who studied them?"], "the paleontologist identified them")],
        ["Matching the verb to the nearest noun (maps) instead of the subject (collection).",
         "Using their for a single company or team.",
         "Leaving a dangling modifier: the opening phrase describes the wrong noun."])
    return dict(short="Form, Structure, and Sense", title="SAT Reading and Writing: Form, Structure, and Sense",
                meta="SAT Reading and Writing practice: 1000 questions on subject-verb agreement, pronouns, possessives, verb tense and dangling modifiers, with explanations.",
                kb="Find the true subject, then match the verb",
                ks="Skip the phrases between subject and verb. Singular nouns take its; plural nouns take their. Opening modifiers describe the next noun.",
                std="Edit text to conform to the conventions of Standard English usage (subject-verb and pronoun-antecedent agreement, plurals and possessives, verb forms, modifiers)",
                body=body, sets=sets,
                faq=[("How do I find the subject when there is a long phrase?", "Cross out prepositional phrases such as 'of rare maps'. The noun that is left is the subject."),
                     ("Is a team or company singular?", "Yes, on the SAT a team, company or committee is singular and takes its."),
                     ("What is a dangling modifier?", "An opening phrase that does not describe the noun right after the comma, such as 'Having studied the fossils, the fossils were…'.")])


# ============================================================ transitions
# (first sentence, second sentence (lowercase start), relation). Relations: contrast, result, addition, example, sequence, similarity, emphasis
TR = {"contrast": ["However", "Nevertheless", "Still", "Even so", "By contrast", "On the other hand"],
      "result": ["Therefore", "As a result", "Consequently", "Thus", "For this reason"],
      "addition": ["Moreover", "Furthermore", "In addition", "Additionally", "Also"],
      "example": ["For example", "For instance"],
      "sequence": ["Later", "Afterward", "Then", "Finally", "Next"],
      "similarity": ["Similarly", "Likewise", "In the same way"]}
TPAIRS = [
    ("The bridge was built to last fifty years.", "it is still in use more than a century later", "contrast"),
    ("The town's only factory closed in 1990.", "many young people moved to the city to find work", "result"),
    ("Honeybees pollinate many crops.", "they produce honey and wax that people use", "addition"),
    ("Some birds use tools to find food.", "New Caledonian crows shape twigs into hooks to pull insects from logs", "example"),
    ("The team first collected soil samples from twelve sites.", "they tested each sample for bacteria", "sequence"),
    ("Desert plants store water in thick stems.", "some desert animals store water in their bodies", "similarity"),
    ("The novel received poor reviews when it appeared.", "it is now taught in schools across the country", "contrast"),
    ("The river carries large amounts of mud.", "its water looks brown for most of the year", "result"),
    ("The museum offers free tours on weekends.", "it runs art classes for children after school", "addition"),
    ("Many common words come from other languages.", "the word 'ketchup' probably comes from a Chinese word for fish sauce", "example"),
    ("The architect sketched dozens of designs by hand.", "she built small models of her three favorites", "sequence"),
    ("Octopuses can change color to hide from predators.", "cuttlefish change their skin patterns to blend into the sea floor", "similarity"),
    ("The experiment seemed simple on paper.", "it took the team three years to complete", "contrast"),
    ("The island has very little fresh water.", "residents collect rain in large tanks", "result"),
    ("The new train line is faster than driving.", "it produces far less pollution than cars", "addition"),
    ("Some plants respond to touch.", "the leaves of the sensitive plant fold up within seconds when brushed", "example"),
    ("The composer wrote the melody in one night.", "he spent two months writing parts for the orchestra", "sequence"),
    ("Wolves hunt in groups to catch large prey.", "lions work together to bring down animals bigger than themselves", "similarity"),
    ("Scientists expected the comet to fade quickly.", "it remained bright for several weeks", "contrast"),
    ("The recipe uses no eggs or milk.", "people with many kinds of food allergies can eat it", "result"),
    ("The festival features music from twenty countries.", "it offers food from many of those countries", "addition"),
    ("Ancient cities often grew up near rivers.", "Cairo developed along the Nile", "example"),
    ("The students first read the poem aloud.", "they wrote short responses to its final line", "sequence"),
    ("Coral reefs protect coastlines from storm waves.", "mangrove forests shield the shore from strong surges", "similarity"),
    ("Electric cars cost more to buy than gas cars.", "they are often cheaper to run over many years", "contrast"),
    ("The software was updated to fix a security flaw.", "users were asked to restart their devices", "result"),
    ("The new park reduces flooding in the area.", "it gives residents a place to exercise", "addition"),
    ("Some animals sleep for very short periods.", "giraffes may sleep less than two hours a day", "example"),
    ("The volunteers cleaned the beach in the morning.", "they sorted the trash they had collected", "sequence"),
    ("Trees in a forest share nutrients through fungi in the soil.", "some grasses pass nutrients to their neighbors through their roots", "similarity"),
    ("The painting looks finished.", "X-ray images show that the artist painted over an earlier scene", "contrast"),
    ("The bacteria cannot survive in salty water.", "they are never found in the ocean", "result"),
    ("The library lends laptops to students.", "it offers free printing during exam weeks", "addition"),
    ("Many inventions came from accidents.", "the microwave oven was invented after a melted candy bar was found near a radar machine", "example"),
    ("The engineers tested the robot on flat ground.", "they sent it up a rocky slope", "sequence"),
    ("Bats find insects by listening to echoes.", "dolphins use echoes to locate fish in murky water", "similarity"),
    ("The tomatoes were planted later than usual.", "they produced more fruit than in any other year", "contrast"),
    ("The road was closed for repairs all summer.", "drivers had to take a much longer route", "result"),
    ("The app tracks how much water you drink.", "it reminds you to stand up every hour", "addition"),
    ("Several languages have words for which English has no exact match.", "the Portuguese word 'saudade' describes a deep longing for something absent", "example")]


def trans(R, lv):
    s1, s2, rel = R.choice(TPAIRS)
    name = R.choice(FIRST)
    ans = R.choice(TR[rel])
    clash = {"addition": ("similarity",), "similarity": ("addition",), "result": ("sequence",), "sequence": ("result",), "example": ("addition",)}
    others = [r for r in TR if r != rel and r not in clash.get(rel, ())]
    R.shuffle(others)
    wr = [R.choice(TR[o]) for o in others[:3]]
    intro = R.choice(("", "%s, a student, wrote the following in a report. " % name, "The following text is from %s's science notebook. " % name,
                      "%s included these sentences in a presentation. " % name))
    q = "%s%s %s, %s.<br><br>Which choice completes the text with the most logical transition?" % (intro, s1, BL, s2)
    expl = {"contrast": "The second sentence goes against what the first one leads you to expect, so a contrast word fits",
            "result": "The second sentence is a consequence of the first, so a cause-and-effect word fits",
            "addition": "The second sentence adds another point of the same kind, so an addition word fits",
            "example": "The second sentence gives a specific example of the general statement in the first, so an example word fits",
            "sequence": "The second sentence describes the next step in time, so a sequence word fits",
            "similarity": "The second sentence describes something comparable to the first, so a similarity word fits"}[rel]
    return mcq(q, ans, wr, "%s: <b>%s</b>." % (expl, ans))


def transitions(G):
    sets = G.sets([(1, trans)])
    body = lesson(
        "<p>Read the sentence before and after the blank and name the relationship <b>before</b> you look at the choices:</p>"
        "<ul><li>Contrast (however, nevertheless, still) — the second idea goes against the first.</li>"
        "<li>Result (therefore, as a result, consequently) — the second idea is caused by the first.</li>"
        "<li>Addition (moreover, furthermore, in addition) — another point of the same kind.</li>"
        "<li>Example (for example, for instance) — a specific case of a general statement.</li>"
        "<li>Sequence (then, later, finally) and similarity (similarly, likewise).</li></ul>",
        [("The bridge was built to last fifty years. ___, it is still in use a century later.", ["unexpected"], "However"),
         ("The road was closed all summer. ___, drivers took a longer route.", ["consequence"], "As a result"),
         ("Some birds use tools. ___, crows shape twigs into hooks.", ["specific case"], "For example")],
        ["Choosing a word because it sounds formal rather than because it fits the logic.",
         "Using a result word when the second sentence is only another fact (addition).",
         "Using an example word when the second sentence is about something new and comparable (similarity)."])
    return dict(short="Transitions", title="SAT Reading and Writing: Transitions",
                meta="SAT Reading and Writing practice: 1000 Transitions questions on contrast, result, addition, example, sequence and similarity words, with every answer explained.",
                kb="Name the relationship before you look at the choices",
                ks="Contrast: however. Result: therefore. Addition: moreover. Example: for example. Sequence: then. Similarity: likewise.",
                std="Determine the most effective transition word or phrase to logically connect information and ideas in a text",
                body=body, sets=sets,
                faq=[("How many transition questions are on the SAT?", "Usually several in each Reading and Writing module. They are some of the quickest points to earn."),
                     ("What if two choices mean the same thing?", "Then neither is the answer, because only one choice can be correct. Look for the one with a different meaning."),
                     ("Is however always about contrast?", "Yes. However signals that the next idea differs from what came before.")])


# ============================================================ words in context
# (sentence with {b} for the blank, answer, [three wrong words], short reason)
WIC = [
    ("Although the first results seemed promising, the team remained {b}, insisting that the experiment be repeated before any claims were made.", "cautious", ["reckless", "indifferent", "triumphant"], "they insisted on repeating the experiment"),
    ("The historian's account is notably {b}: it presents the views of the workers, the factory owners and the government in equal detail.", "balanced", ["biased", "brief", "confusing"], "it gives equal detail to every side"),
    ("Because the bacteria can survive both extreme heat and extreme cold, researchers describe them as remarkably {b}.", "resilient", ["fragile", "rare", "harmful"], "they survive extreme conditions"),
    ("The new evidence {b} the earlier theory, showing that the river had changed course far later than scientists had thought.", "undermined", ["confirmed", "inspired", "ignored"], "the new evidence shows the theory was wrong"),
    ("The author's style is famously {b}; she rarely uses ten words when three will do.", "concise", ["wordy", "playful", "ornate"], "she uses few words"),
    ("The mayor's plan was met with {b} reactions: some residents praised it, while others called it a waste of money.", "mixed", ["unanimous", "delayed", "silent"], "some praised it and others criticized it"),
    ("Early telescopes could not {b} the two stars, which appeared as a single point of light.", "distinguish", ["illuminate", "measure", "admire"], "the stars looked like one point"),
    ("The engineer proposed a {b} solution: instead of replacing the whole bridge, the city could reinforce its weakest beams.", "practical", ["theoretical", "dramatic", "costly"], "it is a sensible, workable fix"),
    ("Researchers found that the plant's bitter taste {b} insects from eating its leaves.", "deters", ["attracts", "invites", "feeds"], "the bitter taste keeps insects away"),
    ("The poet's early work is {b}, full of references to her childhood on the coast.", "autobiographical", ["fictional", "scientific", "anonymous"], "it is based on her own life"),
    ("Critics praised the film's {b} portrayal of the town, noting that even small details matched historical records.", "accurate", ["exaggerated", "vague", "humorous"], "the details matched historical records"),
    ("Because the data came from only twelve participants, the researchers called their conclusions {b}.", "tentative", ["definitive", "obvious", "outdated"], "a small sample makes conclusions uncertain"),
    ("The museum's director hopes the exhibit will {b} interest in the region's forgotten artists.", "revive", ["discourage", "conceal", "measure"], "she wants interest to return"),
    ("The economist argued that the policy's benefits were {b}, lasting only a few months before prices rose again.", "temporary", ["permanent", "enormous", "invisible"], "the benefits lasted only a few months"),
    ("The chemist's notebooks are so {b} that later scientists could repeat every one of her experiments exactly.", "meticulous", ["careless", "secret", "brief"], "they are detailed enough to repeat every experiment"),
    ("Unlike his outgoing brother, the composer was {b} and rarely spoke at public events.", "reserved", ["talkative", "famous", "generous"], "he rarely spoke in public"),
    ("The ancient city was {b} for centuries until farmers found pottery while plowing a field in 1898.", "forgotten", ["celebrated", "rebuilt", "crowded"], "it was unknown until it was found"),
    ("Scientists {b} that the comet would return in 2061, based on the length of its orbit.", "predicted", ["regretted", "denied", "observed"], "they forecast a future event"),
    ("The new material is lightweight yet {b}, able to support many times its own weight.", "durable", ["flimsy", "transparent", "flexible"], "it supports heavy loads"),
    ("The report's findings were {b} by two independent studies that reached the same conclusion.", "corroborated", ["contradicted", "delayed", "simplified"], "other studies reached the same conclusion"),
    ("The festival was {b} after heavy rain flooded the park, and it was held the following weekend instead.", "postponed", ["canceled", "extended", "advertised"], "it was moved to a later date"),
    ("The scientist's claim was {b}: she admitted that she had no direct evidence for it.", "speculative", ["proven", "modest", "popular"], "she had no direct evidence"),
    ("Visitors are often surprised by how {b} the cave is; its main chamber is larger than a football field.", "vast", ["narrow", "damp", "ancient"], "the chamber is very large"),
    ("The diplomat's {b} remarks calmed both sides and allowed the talks to continue.", "tactful", ["hostile", "careless", "lengthy"], "the remarks calmed both sides"),
    ("Because the fossil record from that period is {b}, paleontologists know little about the animals that lived then.", "sparse", ["abundant", "accurate", "colorful"], "they know little because there are few fossils"),
    ("The coach's strategy was {b}; few teams had ever tried playing with only two defenders.", "unconventional", ["traditional", "unsuccessful", "simple"], "few teams had ever tried it"),
    ("The town's population has remained {b} for decades, rising or falling by only a few dozen people.", "stable", ["volatile", "young", "mysterious"], "it barely changed"),
    ("The author {b} the importance of sleep, arguing that it matters as much as diet and exercise.", "emphasizes", ["dismisses", "questions", "hides"], "she stresses that it matters"),
    ("The fabric is {b} to water, so the jacket stays dry even in heavy rain.", "resistant", ["vulnerable", "similar", "attracted"], "water does not get through"),
    ("Her argument was so {b} that even her strongest critics agreed with her conclusions.", "compelling", ["weak", "rambling", "familiar"], "it convinced even her critics"),
    ("The sculptor worked with {b} patience, sometimes spending a full day on a single fold of cloth.", "remarkable", ["little", "sudden", "nervous"], "a full day on one detail shows great patience"),
    ("The study's design was {b}: the volunteers were all students from the same small college.", "limited", ["flawless", "expensive", "innovative"], "the volunteers were all very similar"),
    ("Archaeologists were able to {b} the age of the boat by testing the wood of its hull.", "determine", ["disguise", "exaggerate", "ignore"], "they found out its age"),
    ("The candidate's speech was {b}, repeating the same three points again and again.", "repetitive", ["original", "brief", "humorous"], "it repeated the same points"),
    ("The orchid is {b} to a single valley in the mountains and grows nowhere else on Earth.", "native", ["foreign", "harmful", "unknown"], "it grows only in that valley"),
    ("The results were {b}: half of the trials supported the hypothesis and half did not.", "inconclusive", ["decisive", "falsified", "predictable"], "they did not settle the question"),
    ("The novel's ending is deliberately {b}, leaving readers to decide what happened to the main character.", "ambiguous", ["predictable", "joyful", "rushed"], "readers must decide for themselves"),
    ("The city {b} its old warehouses into apartments, keeping the brick walls and wooden beams.", "converted", ["demolished", "inspected", "abandoned"], "it changed their use but kept the structure"),
    ("The economist's forecast proved {b}; inflation fell almost exactly as much as she had predicted.", "accurate", ["mistaken", "pessimistic", "vague"], "it matched what happened"),
    ("Some scholars {b} the poem to a different author, pointing to its unusual vocabulary.", "attribute", ["dedicate", "translate", "compare"], "they say someone else wrote it")]


def wic(R, lv):
    s, ans, wr, why = R.choice(WIC)
    lead = R.choice(("", "", "The following text is from a magazine article. ",
                         "%s wrote the following in a class essay. " % R.choice(FIRST)))
    q = "%s%s<br><br>Which choice completes the text with the most logical and precise word or phrase?" % (lead, s.replace("{b}", BL))
    return mcq(q, ans, wr, "The context tells you the word: %s. So <b>%s</b> is the most logical and precise choice." % (why, ans))


def words_in_context(G):
    sets = G.sets([(1, wic)])
    body = lesson(
        "<p>Cover the choices and read the whole text. Find the <b>clue</b> (often after a colon, a semicolon or words such as <i>because</i>, <i>although</i>, <i>unlike</i>) "
        "and predict a word of your own. Then pick the choice closest to your prediction.</p>"
        "<p>Watch the direction of the clue: a contrast word (although, unlike) means the blank goes against the other part of the sentence.</p>",
        [("Although the results seemed promising, the team remained ___, insisting the test be repeated.", ["contrast + repeating the test"], "cautious"),
         ("Her style is ___; she never uses ten words when three will do.", ["the clue after the semicolon"], "concise"),
         ("Unlike his outgoing brother, he was ___.", ["opposite of outgoing"], "reserved")],
        ["Choosing a word that is related to the topic but does not fit the clue.",
         "Ignoring a contrast word such as although or unlike.",
         "Picking the most impressive-sounding word."])
    return dict(short="Words in Context", title="SAT Reading and Writing: Words in Context",
                meta="SAT Reading and Writing practice: 1000 Words in Context questions on choosing the most logical and precise word from clues in the text, with explanations.",
                kb="Find the clue and predict the word first",
                ks="Read the whole text, find the clue after a colon or a contrast word, predict your own word, then choose the closest match.",
                std="Determine the meaning of high-utility academic words and phrases in context and choose the most precise word for the text",
                body=body, sets=sets,
                faq=[("Do I need to memorize hard vocabulary for the SAT?", "It helps, but most questions can be answered from clues in the text. Words like cautious, tentative and compelling are typical."),
                     ("What is the best strategy?", "Predict the word before reading the choices, then eliminate words that go the wrong direction."),
                     ("Why are two choices close in meaning?", "Look for the one that matches the clue most precisely, for example postponed (moved later) versus canceled.")])


TPAIRS += [
    ("The desert receives almost no rain.", "a surprising number of plants bloom there every spring", "contrast"),
    ("The company lowered the price of its tablets.", "sales nearly doubled within a year", "result"),
    ("The vaccine is cheap to produce.", "it does not need to be kept cold during shipping", "addition"),
    ("Some trees live for thousands of years.", "a bristlecone pine in California is more than 4,800 years old", "example"),
    ("The chef first roasted the peppers over an open flame.", "she peeled them and cut them into thin strips", "sequence"),
    ("Salmon return to the river where they hatched to lay their eggs.", "sea turtles return to the beach where they hatched to nest", "similarity"),
    ("The city's population grew rapidly after 1950.", "its public transportation system barely changed for decades", "contrast"),
    ("The glue dries in seconds.", "workers must place each piece carefully on the first try", "result"),
    ("The new law requires helmets for all cyclists.", "it sets a lower speed limit on bike paths", "addition"),
    ("Many artists have painted the same scene more than once.", "Claude Monet painted the cathedral at Rouen dozens of times in different light", "example"),
    ("The researchers trained the dogs to recognize the scent.", "they tested whether the dogs could find it in crowded rooms", "sequence"),
    ("Ants leave chemical trails that guide other ants to food.", "termites use chemical signals to organize their work", "similarity"),
    ("The theory explained most of the observations.", "it could not account for the planet's unusual orbit", "contrast"),
    ("The lake froze solid during the cold snap.", "the ferry stopped running until spring", "result"),
    ("The tablet's screen is bright enough to read outdoors.", "its battery lasts for two full days", "addition"),
    ("Some languages use tone to change the meaning of a word.", "in Mandarin, the syllable 'ma' can mean 'mother' or 'horse' depending on its tone", "example"),
    ("The students built a small model of the dam.", "they poured water into it to see where it leaked", "sequence"),
    ("Mountain goats have flexible hooves that grip rocky ledges.", "geckos have toe pads that let them cling to smooth walls", "similarity"),
    ("The medicine works well for most patients.", "a small number of patients show no improvement at all", "contrast"),
    ("The old stadium had too few seats for the growing crowds.", "the city decided to build a larger one", "result"),
    ("The textbook includes practice questions after each chapter.", "it provides online videos that explain the hardest topics", "addition"),
    ("Many common medicines come from plants.", "aspirin was first made from a chemical found in willow bark", "example"),
    ("The crew repaired the roof in early May.", "they painted the outside walls", "sequence"),
    ("The heart pumps blood through the body.", "a pump at the water plant pushes water through the city's pipes", "similarity"),
    ("The festival was planned for an outdoor stage.", "heavy rain forced the organizers to move it into a gym", "contrast"),
    ("The battery stores energy from the solar panels during the day.", "the house has power even after sunset", "result"),
    ("The film won awards for its music.", "critics praised its costumes and set design", "addition"),
    ("Several planets have rings.", "Saturn's rings are made mostly of ice and stretch for thousands of miles", "example"),
    ("The scientist first sealed the samples in glass tubes.", "she placed the tubes in a freezer at −80°C", "sequence"),
    ("Chameleons change color partly to communicate with each other.", "some squid flash patterns across their skin to signal to rivals", "similarity"),
    ("The book is only one hundred pages long.", "it took the author twelve years to write", "contrast"),
    ("The river's water is unusually warm in winter.", "manatees gather there when the ocean cools", "result"),
    ("The new library is open seven days a week.", "it stays open until midnight during exams", "addition"),
    ("Some foods were once considered luxuries.", "pineapples were so rare in eighteenth-century England that people rented them to display at parties", "example"),
    ("The team placed cameras along the trail.", "they reviewed thousands of photos to count the animals that passed", "sequence"),
    ("Penguins huddle together to stay warm in winter.", "emperor penguins take turns standing on the colder outside of the group", "example"),
    ("The street was quiet during the day.", "it filled with food stalls and music every evening", "contrast"),
    ("The paint contained lead.", "it was banned for use in homes", "result"),
    ("Walking improves heart health.", "it can reduce stress and improve sleep", "addition"),
    ("Some words change meaning over time.", "'nice' once meant 'foolish' in English", "example"),
    ("The students first chose a local river to study.", "they measured its temperature at five points", "sequence"),
    ("Rain forests store huge amounts of carbon.", "peat bogs hold more carbon than all of the world's forests combined", "addition"),
    ("The vaccine was developed in less than a year.", "it was tested on more than 40,000 volunteers before approval", "contrast"),
    ("The bakery uses flour from a nearby mill.", "its bread costs less to make than bread from bigger bakeries", "result"),
    ("The museum's oldest map shows the coastline in great detail.", "a second map from the same year shows the inland rivers just as carefully", "similarity"),
    ("Many insects can see ultraviolet light.", "bees can see patterns on flowers that are invisible to people", "example"),
    ("The team spent months designing the satellite.", "they launched it from a site in French Guiana", "sequence"),
    ("Musicians practice scales to build skill.", "athletes repeat simple drills to improve their technique", "similarity"),
    ("The plant needs very little water.", "it is popular in dry regions", "result"),
    ("The museum is free to visit.", "most of its visitors live within ten miles", "contrast"),
    ("The town hosts a large music festival each July.", "it holds a smaller folk festival every October", "addition"),
    ("Many birds migrate at night.", "warblers often fly thousands of miles in the dark", "example"),
    ("The volunteers planted the seedlings in April.", "they returned in June to measure their growth", "sequence"),
    ("Elephants mourn members of their herd that have died.", "some whales stay near dead group members for days", "similarity"),
    ("The machine was designed to save time.", "workers found that it often slowed them down", "contrast"),
    ("The soil on the hillside is thin and rocky.", "few crops grow there", "result"),
    ("The new bus line serves the hospital.", "it stops at both of the city's high schools", "addition"),
    ("Some inventions are older than people think.", "the first vending machine was described almost two thousand years ago", "example"),
    ("The class first interviewed older residents about the town's history.", "they turned the interviews into a short film", "sequence"),
    ("Spiders spin silk that is stronger than steel of the same weight.", "some caterpillars produce silk tough enough to be woven into cloth", "similarity")]

WIC += [
    ("The documentary is {b}: it shows the river from its source in the mountains to its mouth at the sea.", "comprehensive", ["partial", "silent", "humorous"], "it covers the whole river"),
    ("The architect's design was {b} by the city's history, using the same red brick as the old factories nearby.", "informed", ["threatened", "replaced", "ignored"], "the history shaped the design"),
    ("The sudden drop in temperature was {b}; forecasters had warned of it for days.", "anticipated", ["unexpected", "dangerous", "brief"], "forecasters had warned of it"),
    ("The young violinist's skill was {b}, and audiences found it hard to believe she was only twelve.", "extraordinary", ["ordinary", "uneven", "modest"], "audiences could hardly believe it"),
    ("The scientist {b} her earlier claim after new data showed that it was wrong.", "retracted", ["repeated", "published", "defended"], "she took it back"),
    ("The town's water supply is {b} on a single aging pipeline, which worries local officials.", "dependent", ["independent", "focused", "built"], "it relies on one pipeline"),
    ("The museum's guidelines are {b}: visitors may not touch, photograph or sketch the paintings.", "strict", ["flexible", "unclear", "generous"], "many actions are not allowed"),
    ("The two theories are {b}; if one is true, the other must be false.", "incompatible", ["identical", "popular", "complex"], "they cannot both be true"),
    ("The heavy rain {b} the farmers' efforts to harvest the wheat on time.", "hindered", ["helped", "celebrated", "measured"], "the rain made the harvest harder"),
    ("The author's {b} descriptions let readers almost smell the bakery and hear the busy street.", "vivid", ["dull", "brief", "inaccurate"], "the descriptions bring scenes to life"),
    ("Few people had heard of the singer before the festival, but her performance there made her {b}.", "renowned", ["obscure", "nervous", "wealthy"], "after the festival many people knew her"),
    ("The company's profits have been {b}, rising one year and falling sharply the next.", "erratic", ["steady", "modest", "record"], "they rise and fall unpredictably"),
    ("Because the instructions were so {b}, many students completed the wrong assignment.", "unclear", ["detailed", "short", "official"], "students misunderstood them"),
    ("The team's victory was {b}; they had not lost a single game all season.", "unsurprising", ["shocking", "narrow", "disputed"], "they had won every game"),
    ("The biologist is {b} that the frogs will recover, since their numbers have risen for three straight years.", "optimistic", ["doubtful", "unaware", "angry"], "the numbers keep rising"),
    ("The museum plans to {b} its collection by adding works from African and South American artists.", "diversify", ["reduce", "duplicate", "hide"], "it will add a wider range of works"),
    ("Researchers {b} the error to a faulty sensor that recorded temperatures five degrees too high.", "traced", ["added", "reported", "lent"], "they found where the error came from"),
    ("The chef's menu is {b}, combining Korean spices with traditional Mexican dishes.", "inventive", ["traditional", "limited", "bland"], "it creates new combinations"),
    ("Without regular repairs, the old stone wall will continue to {b}.", "deteriorate", ["improve", "expand", "shine"], "it gets worse without repairs"),
    ("The witness's account was {b}, matching the security video in every detail.", "reliable", ["doubtful", "emotional", "lengthy"], "it matched the video"),
    ("The novel was {b} in its time: several cities banned it from their libraries.", "controversial", ["popular", "forgotten", "expensive"], "it was banned in several places"),
    ("Because the mountain road is so {b}, buses travel it only in good weather.", "treacherous", ["scenic", "crowded", "straight"], "it is dangerous"),
    ("The new rules are meant to {b} the amount of plastic sent to landfills.", "curb", ["boost", "examine", "record"], "they aim to reduce it"),
    ("The painter's late works are more {b} than her early ones, using only a few lines and colors.", "minimal", ["crowded", "realistic", "famous"], "they use only a few lines and colors"),
    ("Some critics found the speech {b}, arguing that it promised much but explained little.", "superficial", ["profound", "honest", "technical"], "it lacked depth"),
    ("The hikers had to {b} their trip when a storm moved in, turning back after only an hour.", "abandon", ["extend", "plan", "photograph"], "they stopped and turned back"),
    ("The engineer's {b} calculations showed that the beam could hold twice the expected load.", "precise", ["rough", "outdated", "secret"], "the calculations gave an exact result"),
    ("The festival has become an {b} part of the town's identity, celebrated every year since 1923.", "integral", ["optional", "recent", "minor"], "it is central to the town"),
    ("The fox's thick coat is well {b} to the long, cold winters of the Arctic.", "suited", ["opposed", "unknown", "exposed"], "it fits the cold climate"),
    ("Early reviews of the play were {b}, but audiences loved it and it ran for three years.", "harsh", ["glowing", "late", "brief"], "the reviews contrast with the audiences' love"),
    ("The scientist's hypothesis was {b} by every test, so it is now widely accepted.", "supported", ["refuted", "ignored", "changed"], "every test agreed with it"),
    ("The country's economy is heavily {b} on tourism, which provides one job in four.", "reliant", ["unfocused", "based", "taxed"], "it depends on tourism"),
    ("The students' questions were so {b} that the speaker stayed an extra hour to answer them.", "thoughtful", ["rude", "simple", "repetitive"], "the speaker valued them"),
    ("The ruins are {b} to reach; the only path is a steep trail with no handrails.", "difficult", ["easy", "free", "pleasant"], "the only path is steep"),
    ("The violinist {b} the audience with a piece she had written that very morning.", "surprised", ["bored", "warned", "taught"], "the piece was new and unexpected"),
    ("The report's tone is {b}, stating facts without praising or blaming anyone.", "neutral", ["angry", "enthusiastic", "sarcastic"], "it neither praises nor blames"),
    ("The tiny island has a {b} number of bird species for its size, more than many large countries.", "disproportionate", ["predictable", "declining", "small"], "the number is very large for its size"),
    ("The software update was meant to {b} the app, but it introduced new errors.", "streamline", ["complicate", "delete", "advertise"], "the goal was to make it run more smoothly"),
    ("The athlete's comeback was {b}: a year after a serious injury, she won the national title.", "remarkable", ["predictable", "brief", "disappointing"], "it was an unusual achievement"),
    ("The new evidence is {b} to the case, since it shows exactly where the suspect was that night.", "crucial", ["irrelevant", "minor", "harmful"], "it shows exactly what happened"),
    ("The theory is {b}, but it has not yet been tested with real data.", "plausible", ["proven", "absurd", "ancient"], "it is reasonable but untested"),
    ("The rare flower is so {b} that it lasts only a single day before wilting.", "fleeting", ["durable", "common", "fragrant"], "it lasts a very short time"),
    ("The economist's warning was {b}: within a year, the housing market had collapsed just as she predicted.", "prescient", ["mistaken", "vague", "delayed"], "she predicted the future correctly"),
    ("Because the river {b} its course several times, old maps of the valley no longer match the land.", "altered", ["kept", "named", "crossed"], "the course changed"),
    ("The candidate gave a {b} answer, refusing to say whether she supported the plan.", "noncommittal", ["direct", "angry", "detailed"], "she did not take a side"),
    ("The researchers {b} data from three earlier studies to reach a larger sample.", "combined", ["deleted", "hid", "doubted"], "they put the data together"),
    ("The artist was {b}, producing more than two thousand paintings during her career.", "prolific", ["lazy", "obscure", "cautious"], "she made a huge number of works"),
    ("The mayor called the budget cuts {b}, saying the city had no other way to pay its debts.", "unavoidable", ["unnecessary", "small", "popular"], "there was no other way"),
    ("The plan was {b}, so the council voted to give it a trial run before deciding.", "promising", ["hopeless", "finished", "illegal"], "it seemed good enough to try"),
    ("The cave paintings are remarkably {b}, with colors that look almost as bright as when they were made.", "well preserved", ["badly damaged", "recently painted", "hard to find"], "the colors are still bright"),
    ("The data {b} a link between sleep and memory, though more work is needed to prove that one causes the other.", "suggest", ["prove", "deny", "hide"], "a link is shown but not proven"),
    ("The book's argument is {b}: each chapter builds carefully on the one before.", "methodical", ["random", "emotional", "brief"], "it proceeds step by step"),
    ("The bridge's designer had to {b} beauty and strength, adding steel cables without blocking the view.", "balance", ["ignore", "copy", "sell"], "she had to weigh two goals"),
    ("The ship's crew remained {b} during the storm, calmly following every safety procedure.", "composed", ["panicked", "asleep", "absent"], "they stayed calm"),
    ("Scientists consider the species {b}; fewer than fifty individuals remain in the wild.", "endangered", ["abundant", "invasive", "domestic"], "very few remain"),
    ("The teacher's feedback was {b}, pointing out exactly which sentences needed work.", "specific", ["general", "harsh", "late"], "it pointed to exact sentences"),
    ("The once-busy port became {b} after the railroad bypassed the town.", "neglected", ["crowded", "famous", "expanded"], "people stopped using it"),
    ("The results {b} the team's hypothesis, so they had to rethink their model.", "contradicted", ["confirmed", "explained", "improved"], "they had to rethink it"),
    ("The jacket is {b} enough to fold into a pocket, yet warm enough for winter.", "compact", ["bulky", "heavy", "costly"], "it folds into a pocket"),
    ("The scholar's translation is {b} to the original poem, keeping its rhythm as well as its meaning.", "faithful", ["unrelated", "superior", "hostile"], "it stays true to the original")]


from us_sat_rw_bank2 import TPAIRS2, WIC2   # 2026-12-14: more sentences, fewer repeats
TPAIRS += TPAIRS2
WIC += WIC2

UNITS = [("words-in-context", 5, words_in_context, CRAFT, "Words in Context"),
         ("transitions", 9, transitions, EXP, "Transitions"),
         ("boundaries", 10, boundaries, SEC, "Boundaries"),
         ("form-structure-and-sense", 11, form_sense, SEC, "Form, Structure, and Sense")]
