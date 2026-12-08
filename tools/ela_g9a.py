# -*- coding: utf-8 -*-
"""US ELA Grades 9–10 – Language units (L.9-10.1, L.9-10.2, L.9-10.4, L.9-10.5). All sentences written for this site."""
import re
from ela_common import item, lesson, q, u, cap
from ela_g8a import FIG8

# ------------------------------------------------------------ parallel structure (L.9-10.1a)
# (parallel sentence, not parallel, another non-parallel version)
PAR = [("Maya likes hiking, swimming and biking.", "Maya likes hiking, swimming and to bike.", "Maya likes to hike, swimming and biking."),
       ("The coach told us to stretch, to hydrate and to rest.", "The coach told us to stretch, to hydrate and that we should rest.", "The coach told us stretching, to hydrate and to rest."),
       ("The essay was clear, concise and persuasive.", "The essay was clear, concise and it persuaded readers.", "The essay was clear, with concision and persuasive."),
       ("We could take the bus, ride our bikes or walk.", "We could take the bus, ride our bikes or walking.", "We could take the bus, our bikes or we could walk."),
       ("She studied the map, packed her bag and left before dawn.", "She studied the map, packed her bag and was leaving before dawn.", "She studied the map, packing her bag and left before dawn."),
       ("The new library is bright, spacious and quiet.", "The new library is bright, spacious and has quiet.", "The new library is bright, has space and quiet."),
       ("To win the debate, you must research, practice and listen.", "To win the debate, you must research, practice and listening.", "To win the debate, you must research, practicing and listen."),
       ("He wanted not only to finish the race but also to beat his record.", "He wanted not only to finish the race but also beating his record.", "He wanted not only finishing the race but also to beat his record."),
       ("The volunteers cleaned the beach, planted dune grass and counted birds.", "The volunteers cleaned the beach, planted dune grass and were counting birds.", "The volunteers cleaned the beach, planting dune grass and counted birds."),
       ("Good leaders listen carefully, speak honestly and act fairly.", "Good leaders listen carefully, speak honestly and are fair in their actions.", "Good leaders listen carefully, honest speech and act fairly."),
       ("I enjoy reading mysteries more than watching movies.", "I enjoy reading mysteries more than to watch movies.", "I enjoy to read mysteries more than watching movies."),
       ("The recipe calls for flour, sugar and two eggs.", "The recipe calls for flour, sugar and you need two eggs.", "The recipe calls for flour, adding sugar and two eggs."),
       ("Either we leave now or we miss the opening.", "Either we leave now or missing the opening.", "Either leaving now or we miss the opening."),
       ("The museum guide was friendly, knowledgeable and patient.", "The museum guide was friendly, knowledgeable and had patience.", "The museum guide was friendly, had knowledge and patient."),
       ("Our goals are to raise money, to recruit members and to plan events.", "Our goals are to raise money, to recruit members and planning events.", "Our goals are raising money, to recruit members and to plan events."),
       ("Lena both writes the songs and plays the guitar.", "Lena both writes the songs and is playing the guitar.", "Lena both writing the songs and plays the guitar."),
       ("The storm knocked down trees, flooded streets and cut the power.", "The storm knocked down trees, flooded streets and the power was cut.", "The storm knocked down trees, flooding streets and cut the power."),
       ("Kai is talented, hardworking and kind.", "Kai is talented, hardworking and a kind person to everyone.", "Kai is talented, works hard and kind."),
       ("The job requires typing quickly, answering phones and greeting visitors.", "The job requires typing quickly, answering phones and to greet visitors.", "The job requires quick typing, answering phones and to greet visitors."),
       ("Neither the teacher nor the students expected the fire drill.", "Neither the teacher nor were the students expecting the fire drill.", "Neither the teacher expected nor the students the fire drill."),
       ("We spent the summer swimming in the lake, reading on the porch and sleeping late.", "We spent the summer swimming in the lake, reading on the porch and we slept late.", "We spent the summer swimming in the lake, to read on the porch and sleeping late."),
       ("The senator spoke with passion, with humor and with honesty.", "The senator spoke with passion, with humor and honestly.", "The senator spoke passionately, with humor and with honesty."),
       ("It is better to try and fail than to never try at all.", "It is better to try and fail than never trying at all.", "It is better trying and failing than to never try at all."),
       ("The athletes ran, jumped and threw in the trials.", "The athletes ran, jumped and were throwing in the trials.", "The athletes ran, jumping and threw in the trials."),
       ("Learning a language takes time, effort and patience.", "Learning a language takes time, effort and being patient.", "Learning a language takes time, trying hard and patience."),
       ("The report was well researched, clearly organized and carefully edited.", "The report was well researched, clearly organized and the editing was careful.", "The report was well researched, organized clearly and carefully edited."),
       ("You can pay with cash, by card or through the app.", "You can pay with cash, by card or using the app.", "You can pay cash, by card or through the app."),
       ("The plan is simple: save money, buy the tools and build the shed.", "The plan is simple: save money, buy the tools and building the shed.", "The plan is simple: saving money, buy the tools and build the shed."),
       ("Our town needs safer roads, cleaner parks and better schools.", "Our town needs safer roads, cleaner parks and schools that are better.", "Our town needs safer roads, parks that are cleaner and better schools."),
       ("She would rather paint than draw.", "She would rather paint than drawing.", "She would rather painting than draw."),
       ("The dog barked at the mail carrier, chased the cat and dug up the garden.", "The dog barked at the mail carrier, chased the cat and was digging up the garden.", "The dog barked at the mail carrier, chasing the cat and dug up the garden.")]
# (sentence with ___, answer, wrongs)
PFILL = [("Our science club meets to share ideas, to plan projects and ___.", "to test inventions", ["testing inventions", "we test inventions", "for testing inventions"]),
         ("The trail was steep, narrow and ___.", "rocky", ["full of rocks", "it had rocks", "rocks were everywhere"]),
         ("Grandma loves gardening, baking and ___.", "knitting", ["to knit", "she knits", "knit"]),
         ("The speech was moving, memorable and ___.", "inspiring", ["it inspired us", "an inspiration", "to inspire"]),
         ("Before the trip, we checked the tires, filled the tank and ___.", "packed the snacks", ["packing the snacks", "the snacks were packed", "to pack the snacks"]),
         ("The puppy is playful, curious and ___.", "loyal", ["full of loyalty", "it is loyal", "showing loyalty"]),
         ("My goals this year are to read more, to sleep more and ___.", "to worry less", ["worrying less", "I will worry less", "less worry"]),
         ("The chef chops the onions, stirs the sauce and ___.", "tastes the soup", ["tasting the soup", "the soup is tasted", "to taste the soup"]),
         ("Successful students manage their time, ask questions and ___.", "review their notes", ["reviewing their notes", "their notes are reviewed", "to review their notes"]),
         ("The mountains were tall, rugged and ___.", "snowy", ["covered with snow, too", "the snow was everywhere", "had snow"]),
         ("At camp we learned how to build a fire, how to read a compass and ___.", "how to tie knots", ["tying knots", "we tied knots", "knots"]),
         ("The movie was long, slow and ___.", "confusing", ["it confused me", "a confusion", "to confuse"]),
         ("Jordan enjoys running, lifting weights and ___.", "swimming", ["to swim", "he swims", "a swim"]),
         ("The city promised to fix the roads, to build a park and ___.", "to hire more teachers", ["hiring more teachers", "more teachers would be hired", "the hiring of teachers"]),
         ("The kitten was tiny, fluffy and ___.", "adorable", ["it was adorable", "an adorable one", "adoring"]),
         ("Ms. Park asked us to read quietly, to take notes and ___.", "to write a summary", ["writing a summary", "that we write a summary", "a summary"]),
         ("The festival had live music, food trucks and ___.", "fireworks", ["there were fireworks", "to watch fireworks", "we saw fireworks"]),
         ("During the storm, the wind howled, the rain poured and ___.", "the lights flickered", ["flickering lights", "the lights flickering", "to flicker the lights"]),
         ("Firefighters must be strong, brave and ___.", "calm", ["stay calm", "have calmness", "calming"]),
         ("The robot can walk, talk and ___.", "dance", ["dancing", "to dance", "it dances"]),
         ("Good soil is dark, crumbly and ___.", "moist", ["has moisture", "it is moist", "moisture"]),
         ("Our trip included visiting museums, tasting local food and ___.", "hiking in the hills", ["to hike in the hills", "we hiked in the hills", "a hike in the hills"]),
         ("The detective was clever, patient and ___.", "observant", ["observed everything", "an observer", "observing"]),
         ("She plans to study biology, to travel abroad and ___.", "to become a doctor", ["becoming a doctor", "a doctor", "she will become a doctor"])]


def u_parallel(U, P):
    R = U.R

    def m_pick():
        t = R.choice(PAR)
        o = R.sample([x for x in PAR if x != t], 3)
        return item("Which sentence uses <b>parallel structure</b> correctly?", t[0], [R.choice(x[1:]) for x in o],
                    "Every item in the series has the same grammatical form.")

    def m_not():
        t = R.choice(PAR)
        o = R.sample([x for x in PAR if x != t], 3)
        return item("Which sentence is <b>not</b> parallel?", R.choice(t[1:]), [x[0] for x in o],
                    "Correct version: <i>%s</i>" % t[0])

    def m_fix():
        t = R.choice(PAR)
        bad = R.choice(t[1:])
        other = [x for x in t[1:] if x != bad][0]
        mid = bad[:-1] + ", too." if not bad.endswith("?") else bad
        return item("Which choice corrects the faulty parallelism?<br>%s" % q(bad), t[0], [other, mid, bad.replace(" and ", " and also ", 1)],
                    "Match the forms in the series: <i>%s</i>" % t[0])

    def m_fill():
        s, a, wr = R.choice(PFILL)
        return item("Choose the words that keep the sentence parallel.<br>%s" % q(s), a, wr, "<i>%s</i> matches the form of the other items." % a)

    sets = U.sets([
        ("Which sentence is parallel?", [(m_pick, 20)]),
        ("Complete the series", [(m_fill, 20)]),
        ("Spot the faulty parallelism", [(m_not, 20)]),
        ("Fix the sentence", [(m_fix, 20)]),
        ("Mixed practice", [(m_pick, 7), (m_not, 7), (m_fix, 6)]),
    ])
    body = lesson(
        "<p><b>Parallel structure</b> means using the same grammatical form for items that do the same job in a sentence.</p>"
        "<ul><li>Words: <i>clear, concise and persuasive</i></li>"
        "<li>-ing forms: <i>hiking, swimming and biking</i></li>"
        "<li>Infinitives: <i>to stretch, to hydrate and to rest</i></li>"
        "<li>Verb phrases: <i>cleaned the beach, planted grass and counted birds</i></li>"
        "<li>Pairs: <i>not only … but also</i>, <i>either … or</i>, <i>both … and</i> need the same form after each part.</li></ul>",
        [("She likes hiking, swimming and to bike.", ["hiking and swimming are -ing forms.", "to bike is an infinitive."], "She likes hiking, swimming and biking."),
         ("He wanted not only to finish but also beating his record.", ["to finish vs. beating"], "He wanted not only to finish but also to beat his record.")],
        ["Ending a list with a whole clause (and it persuaded readers).", "Mixing -ing forms with infinitives.",
         "Placing correlative conjunctions before different kinds of words."])
    faq = [("Why does parallel structure matter?", "It makes sentences easier to read and gives them rhythm. Speakers often use it to make ideas memorable."),
           ("Do comparisons need parallel structure?", "Yes. Compare like with like: reading mysteries more than watching movies."),
           ("Can a list mix adjectives and nouns?", "Not if the items do the same job. Use all adjectives (bright, spacious and quiet) or all nouns.")]
    return dict(code="L.9-10.1a", std="Use parallel structure.",
                title="Parallel Structure", short="Parallel structure",
                meta="Free Grades 9–10 parallel structure worksheets: choose parallel sentences, complete a series, find faulty parallelism and fix it. 100 questions with answers (Common Core L.9-10.1a).",
                kb="Same job, same form", ks="Items in a series or pair should share the same grammatical form: hiking, swimming and biking.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ phrases (L.9-10.1b)
PH = ["The cat slept [on the warm windowsill|prep].", "[After the long winter|prep], the river flooded.", "The house [at the end of the street|prep] is empty.",
      "We walked [through the dark forest|prep] for hours.", "The letter [from my grandmother|prep] arrived today.", "Ana sat quietly [beside the fire|prep].",
      "The team practiced [during the thunderstorm|prep].",
      "[Waving her ticket|part], Rosa ran toward the train.", "The boy [standing by the door|part] is my cousin.", "[Tired of waiting|part], we left the line.",
      "The bridge, [damaged by the flood|part], was closed.", "[Grinning widely|part], the winner raised the trophy.", "Leaves [blown by the wind|part] covered the porch.",
      "The scientist, [puzzled by the results|part], repeated the test.",
      "[Restoring old cars|ger] is my uncle’s passion.", "Malik is good at [solving puzzles|ger].", "[Walking to school|ger] saves us money.",
      "My favorite activity is [painting landscapes|ger].", "She improved by [practicing every day|ger].", "[Writing poetry|ger] helps Lena relax.",
      "They talked about [moving to Chicago|ger].",
      "Sam hopes [to become an engineer|inf].", "We stopped [to watch the sunset|inf].", "[To learn Spanish|inf] is my goal this year.",
      "She has a promise [to keep|inf].", "The children ran outside [to see the snow|inf].", "He forgot [to lock the door|inf].",
      "The best way [to prepare for the test|inf] is to sleep well.",
      "My neighbor, [a retired firefighter|appos], fixed our fence.", "Mars, [the fourth planet from the sun|appos], has two moons.",
      "Our coach, [Ms. Rivera|appos], announced the lineup.", "The novel [Frankenstein|appos] was written by Mary Shelley.",
      "Kenji, [the best swimmer on the team|appos], won three medals.", "We visited Austin, [the capital of Texas|appos].",
      "The dog, [a shaggy old collie|appos], slept by the door.",
      "[Her hands shaking|abs], she opened the envelope.", "[The game over|abs], the fans poured onto the field.",
      "The runners crossed the line, [their faces red|abs].", "[The rain having stopped|abs], we went for a walk.",
      "He stood on the stage, [his voice trembling|abs].", "[Weather permitting|abs], the picnic will start at noon.",
      "The ship sailed into the storm, [its sails torn|abs]."]
PH_K = {"prep": "prepositional", "part": "participial", "ger": "gerund", "inf": "infinitive", "appos": "appositive", "abs": "absolute"}
PH_E = {"prep": "A <b>prepositional phrase</b> begins with a preposition (on, after, through) and ends with a noun.",
        "part": "A <b>participial phrase</b> begins with a participle (-ing or -ed) and describes a noun.",
        "ger": "A <b>gerund phrase</b> begins with an -ing verb and works as a noun.",
        "inf": "An <b>infinitive phrase</b> begins with to + a verb.",
        "appos": "An <b>appositive phrase</b> renames the noun right before it.",
        "abs": "An <b>absolute phrase</b> is a noun plus a participle (Her hands shaking). It describes the whole sentence."}
# dependent clauses: noun, relative (adjective), adverbial
CL = ["I know [that you studied hard|noun].", "[What she said|noun] surprised everyone.", "Nobody knows [where the treasure is hidden|noun].",
      "[Whoever finishes first|noun] can pick the music.", "The question is [whether we can afford it|noun].", "She explained [how the machine works|noun].",
      "We wondered [why the store was closed|noun].", "[That the plan failed|noun] was no surprise.", "Give the ticket to [whoever asks for it|noun].",
      "The coach decided [that we would practice twice|noun].", "I can’t remember [when the movie starts|noun].", "[How he escaped|noun] remains a mystery.",
      "The student [who won the contest|rel] is my sister.", "The book [that you lent me|rel] was fascinating.", "We stayed at a hotel [that had a rooftop pool|rel].",
      "My aunt, [who lives in Denver|rel], is visiting.", "The town [where I grew up|rel] has one stoplight.", "The day [when we met|rel] was rainy.",
      "This is the song [that made her famous|rel].", "The scientist [whose discovery changed medicine|rel] gave a talk.",
      "Students [who finish early|rel] may read quietly.", "The bike, [which was brand new|rel], was stolen.", "I found the keys [that you lost|rel].",
      "The painter [whom we met at the museum|rel] sent us a card.",
      "[Because the roads were icy|adv], school was canceled.", "We waited inside [until the storm passed|adv].", "[Although she was nervous|adv], Lena gave a great speech.",
      "[If you practice daily|adv], you will improve.", "He smiled [when he saw the results|adv].", "[Since the bus was late|adv], we walked.",
      "The crowd cheered [as the team took the field|adv].", "[While Dad cooked dinner|adv], I set the table.", "She trained hard [so that she could make the team|adv].",
      "[Before the concert began|adv], the band tuned their instruments.", "We will leave [after the rain stops|adv].", "[Unless we hurry|adv], we will miss the train."]
CL_K = {"noun": "noun clause", "rel": "relative (adjective) clause", "adv": "adverbial clause"}
CL_E = {"noun": "A <b>noun clause</b> does the job of a noun: subject, object or complement. It often begins with that, what, whether, how or whoever.",
        "rel": "A <b>relative clause</b> describes a noun. It begins with who, whom, whose, which, that, where or when.",
        "adv": "An <b>adverbial clause</b> tells when, why, how or under what condition. It begins with because, although, if, when, until and similar words."}


def mk_parse(s):
    m = re.search(r"\[([^|\]]+)\|(\w+)\]", s)
    return m.group(1), m.group(2), s[:m.start()] + "%s" + s[m.end():]


def u_phrases(U, P):
    R = U.R
    keys = list(PH_K)

    def m_type():
        ph, k, fr = mk_parse(R.choice(PH))
        return item("What kind of phrase is underlined?<br>%s" % q(fr % u(ph)), PH_K[k] + " phrase", [PH_K[x] + " phrase" for x in R.sample([x for x in keys if x != k], 3)], PH_E[k])

    def m_pick():
        k = R.choice(keys)
        good = mk_parse(R.choice([x for x in PH if "|%s]" % k in x]))
        o = [mk_parse(x) for x in R.sample([x for x in PH if "|%s]" % k not in x], 3)]
        return item("Which sentence contains %s <b>%s phrase</b>?" % ("an" if PH_K[k][0] in "aeiou" else "a", PH_K[k]), good[2] % good[0], [x[2] % x[0] for x in o], PH_E[k])

    def m_pc():
        if R.random() < 0.55:
            ph, k, fr = mk_parse(R.choice(PH))
            a, why = "a phrase", "It has no subject-verb pair, so it is a phrase."
        else:
            ph, k, fr = mk_parse(R.choice(CL))
            a, why = "a dependent clause", "It has a subject and a verb but cannot stand alone."
        wr = [x for x in ("a phrase", "a dependent clause", "an independent clause", "a complete sentence") if x != a]
        return item("Is the underlined group of words a phrase or a clause?<br>%s" % q(fr % u(ph)), a, wr, why)

    sets = U.sets([
        ("Name the phrase", [(m_type, 20)]),
        ("Which sentence has it?", [(m_pick, 20)]),
        ("Phrase or clause?", [(m_pc, 20)]),
        ("More phrases", [(m_type, 10), (m_pick, 10)]),
        ("Mixed practice", [(m_type, 7), (m_pick, 7), (m_pc, 6)]),
    ])
    body = lesson(
        "<p>A <b>phrase</b> is a group of words without a subject-verb pair. Different phrases add different kinds of meaning.</p>"
        "<ul><li><b>Prepositional</b>: <i>on the warm windowsill</i></li><li><b>Participial</b>: <i>Waving her ticket, Rosa ran.</i></li>"
        "<li><b>Gerund</b>: <i>Restoring old cars is his passion.</i></li><li><b>Infinitive</b>: <i>Sam hopes to become an engineer.</i></li>"
        "<li><b>Appositive</b>: <i>My neighbor, a retired firefighter, …</i></li>"
        "<li><b>Absolute</b>: noun + participle that modifies the whole sentence: <i>Her hands shaking, she opened the envelope.</i></li></ul>",
        [("The game over, the fans poured onto the field.", ["game = noun, over = modifier", "It describes the whole situation."], "absolute phrase"),
         ("Waving her ticket, Rosa ran.", ["Starts with an -ing word.", "Describes Rosa."], "participial phrase")],
        ["Confusing a gerund phrase (a noun) with a participial phrase (a describer).", "Calling an absolute phrase a sentence fragment.",
         "Mistaking a dependent clause for a phrase; a clause has a subject and a verb."])
    faq = [("What makes an absolute phrase different?", "It has its own noun (Her hands shaking) and describes the whole sentence, not one word."),
           ("Why use different phrases?", "They let you add detail, vary sentence openings and show how ideas connect without writing more sentences."),
           ("Is to the store an infinitive?", "No. When to is followed by a noun, it is a preposition, so to the store is a prepositional phrase.")]
    return dict(code="L.9-10.1b", std="Use various types of phrases (noun, verb, adjectival, adverbial, participial, prepositional, absolute) and clauses (independent, dependent; noun, relative, adverbial) to convey specific meanings and add variety and interest to writing or presentations.",
                title="Types of Phrases, Including Absolute Phrases", short="Types of phrases",
                meta="Free Grades 9–10 phrase worksheets: prepositional, participial, gerund, infinitive, appositive and absolute phrases, and phrase vs. clause. 100 questions with answers (Common Core L.9-10.1b).",
                kb="Six kinds of phrases", ks="Prepositional, participial, gerund, infinitive, appositive and absolute phrases each add a different kind of detail.",
                body=body, faq=faq, sets=sets)


def u_clauses(U, P):
    R = U.R
    keys = list(CL_K)

    def m_type():
        ph, k, fr = mk_parse(R.choice(CL))
        return item("What kind of dependent clause is underlined?<br>%s" % q(fr % u(ph)), CL_K[k], [CL_K[x] for x in keys if x != k] + ["independent clause"], CL_E[k])

    def m_pick():
        k = R.choice(keys)
        good = mk_parse(R.choice([x for x in CL if "|%s]" % k in x]))
        o = [mk_parse(x) for x in R.sample([x for x in CL if "|%s]" % k not in x], 3)]
        return item("Which sentence contains %s <b>%s</b>?" % ("an" if CL_K[k][0] in "aeiou" else "a", CL_K[k]), good[2] % good[0], [x[2] % x[0] for x in o], CL_E[k])

    def m_word():
        ph, k, fr = mk_parse(R.choice(CL))
        first = "so that" if ph.startswith("so that") else ph.split()[0]
        rest = sorted({w.lower(): w for w in re.sub(r"[^\w’ ]", " ", (fr % ph)).split() if w.lower() not in first.lower().split() and len(w) > 2 and w.lower() not in ("the", "and")}.values())
        if len(rest) < 3:
            return None
        return item("Which word introduces the dependent clause?<br>%s" % q(fr % ph), first, R.sample(rest, 3),
                    "<i>%s</i> begins the %s <i>%s</i>." % (first, CL_K[k], ph))

    def m_job():
        ph, k, fr = mk_parse(R.choice([x for x in CL if "|noun]" not in x]))
        a = "It describes a noun." if k == "rel" else "It tells when, why, how or under what condition."
        wr = ["It describes a noun.", "It tells when, why, how or under what condition.", "It is the subject of the sentence.", "It can stand alone as a sentence."]
        return item("What job does the underlined clause do?<br>%s" % q(fr % u(ph)), a, [x for x in wr if x != a], CL_E[k])

    sets = U.sets([
        ("Name the clause", [(m_type, 20)]),
        ("Which sentence has it?", [(m_pick, 20)]),
        ("Find the introducing word", [(m_word, 20)]),
        ("What does the clause do?", [(m_job, 20)]),
        ("Mixed practice", [(m_type, 7), (m_pick, 7), (m_word, 6)]),
    ])
    body = lesson(
        "<p>A <b>dependent clause</b> has a subject and a verb but cannot stand alone. There are three kinds:</p>"
        "<ul><li><b>Noun clause</b> (works as a noun): <i>I know <u>that you studied hard</u>.</i></li>"
        "<li><b>Relative (adjective) clause</b> (describes a noun): <i>The book <u>that you lent me</u> was fascinating.</i></li>"
        "<li><b>Adverbial clause</b> (when, why, how, if): <i><u>Because the roads were icy</u>, school was canceled.</i></li></ul>"
        "<p>Test it: if you can replace the clause with <i>something</i>, it is a noun clause. If it follows a noun and tells which one, it is a relative clause.</p>",
        [("Nobody knows where the treasure is hidden.", ["Replace with something: Nobody knows something."], "noun clause"),
         ("The town where I grew up has one stoplight.", ["where I grew up tells which town."], "relative clause")],
        ["Assuming every clause that begins with that is a relative clause; I know that you studied is a noun clause.",
         "Assuming where always starts an adverbial clause; the town where I grew up is a relative clause.", "Forgetting the comma after an opening adverbial clause."])
    faq = [("How can that start two kinds of clauses?", "After a noun (the book that you lent me) it starts a relative clause. After a verb (I know that…) it starts a noun clause."),
           ("Where does the comma go?", "Put a comma after an adverbial clause that opens a sentence: Because the roads were icy, school was canceled."),
           ("Why vary clauses?", "Clauses show relationships such as cause, contrast and time, which makes writing more precise.")]
    return dict(code="L.9-10.1b", std="Use various types of phrases (noun, verb, adjectival, adverbial, participial, prepositional, absolute) and clauses (independent, dependent; noun, relative, adverbial) to convey specific meanings and add variety and interest to writing or presentations.",
                title="Noun, Relative and Adverbial Clauses", short="Noun, relative and adverbial clauses",
                meta="Free Grades 9–10 clause worksheets: identify noun clauses, relative clauses and adverbial clauses, find the introducing word and explain each clause’s job. 100 questions with answers (Common Core L.9-10.1b).",
                kb="Noun, relative or adverbial?", ks="Dependent clauses work as nouns, describe nouns or tell when, why and how.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ semicolons and conjunctive adverbs (L.9-10.2a)
CONJ = {"contrast": ["however", "nevertheless", "on the other hand"], "result": ["therefore", "consequently", "as a result"],
        "addition": ["moreover", "furthermore", "in addition"], "time": ["meanwhile", "afterward", "then"]}
# (clause 1, clause 2, relation)
SEMI = [("The storm knocked out the power", "we read by candlelight", "result"), ("Maya studied for hours", "she still found the test difficult", "contrast"),
        ("The trail was closed for repairs", "we hiked along the river instead", "result"), ("Our team lost the first game", "we won the next five", "contrast"),
        ("The museum offers free tours", "it hosts weekend workshops", "addition"), ("The bus broke down", "we were late for the concert", "result"),
        ("The recipe looked simple", "it took three hours to make", "contrast"), ("Solar panels lower energy bills", "they reduce pollution", "addition"),
        ("The bakery sold out of bread by noon", "the owner decided to bake more each morning", "result"),
        ("The chef prepared the sauce", "her assistant chopped the vegetables", "time"), ("We finished the project early", "we had time to rehearse", "result"),
        ("The novel is long", "it is never boring", "contrast"), ("The new law protects the river", "it creates jobs in the park", "addition"),
        ("Leo practiced the piano every day", "he won the competition", "result"), ("The band played until midnight", "the crowd danced in the rain", "time"),
        ("The price of the tickets rose", "fewer people came to the games", "result"), ("The team has great players", "it lacks a strong coach", "contrast"),
        ("The city planted hundreds of trees", "it built three new bike paths", "addition"), ("The guests arrived early", "we were still decorating", "time"),
        ("The river flooded the road", "drivers had to take a long detour", "result"), ("Kai is shy in class", "he is a confident actor on stage", "contrast"),
        ("Regular exercise strengthens the heart", "it improves sleep", "addition"), ("We cleaned the garage", "we donated the old toys", "time"),
        ("The printer was out of ink", "we could not print the posters", "result"), ("The hike was exhausting", "the view from the top was worth it", "contrast"),
        ("The school added a robotics club", "it opened a new art studio", "addition"), ("The firefighters fought the blaze", "police directed traffic away", "time"),
        ("The plants received no sunlight", "they turned yellow and wilted", "result"), ("The test was difficult", "most students passed", "contrast"),
        ("The library extended its hours", "it added a quiet study room", "addition")]
REL_E = {"contrast": "shows a contrast", "result": "shows a result", "addition": "adds a related idea", "time": "shows what happened at the same time or next"}


def joined(a, adv, b):
    return "%s; %s, %s." % (a, adv, b)


def u_semicolons(U, P):
    R = U.R

    def m_punc():
        a, b, r = R.choice(SEMI)
        adv = R.choice(CONJ[r])
        good = joined(a, adv, b)
        wr = ["%s, %s, %s." % (a, adv, b), "%s; %s %s." % (a, adv, b), "%s %s; %s." % (a, adv, b)]
        return item("Which sentence is punctuated correctly?", good, wr,
                    "Use a semicolon before the conjunctive adverb and a comma after it: <i>; %s,</i>" % adv)

    def m_adv():
        a, b, r = R.choice(SEMI)
        good = R.choice(CONJ[r])
        wr = [R.choice(CONJ[x]) for x in R.sample([x for x in CONJ if x != r], 3)]
        return item("Choose the conjunctive adverb that best fits.<br>%s" % q("%s; ___, %s." % (a, b)), good, wr,
                    "The second clause %s, so <i>%s</i> fits." % (REL_E[r], good))

    def m_semi():
        a, b, r = R.choice(SEMI)
        w = a.split(" ", 2)
        good = "%s; %s." % (a, b)
        wr = ["%s, %s." % (a, b), "%s %s." % (a, b), "%s %s; %s, %s." % (w[0], w[1], w[2], b) if len(w) == 3 else None]
        if None in wr:
            return None
        return item("Which sentence correctly joins two independent clauses?", good, wr,
                    "A semicolon can join two complete, closely related sentences. A comma alone makes a comma splice.")

    def m_rel():
        a, b, r = R.choice(SEMI)
        adv = R.choice(CONJ[r])
        good = "It %s." % REL_E[r]
        wr = ["It %s." % REL_E[x] for x in CONJ if x != r]
        return item("In this sentence, what does the conjunctive adverb do?<br>%s" % q(joined(a, adv, b)), good, wr,
                    "<i>%s</i> %s." % (adv, REL_E[r]))

    sets = U.sets([
        ("Semicolons between clauses", [(m_semi, 20)]),
        ("Punctuate the conjunctive adverb", [(m_punc, 20)]),
        ("Choose the conjunctive adverb", [(m_adv, 20)]),
        ("What does it show?", [(m_rel, 20)]),
        ("Mixed practice", [(m_punc, 7), (m_adv, 7), (m_semi, 6)]),
    ])
    body = lesson(
        "<p>A <b>semicolon</b> joins two independent clauses that are closely related.</p>"
        "<ul><li><i>The storm knocked out the power; we read by candlelight.</i></li>"
        "<li>With a <b>conjunctive adverb</b>: semicolon before, comma after. <i>…the power; therefore, we read by candlelight.</i></li></ul>"
        "<p>Conjunctive adverbs show the relationship: contrast (<i>however, nevertheless</i>), result (<i>therefore, consequently</i>), "
        "addition (<i>moreover, furthermore</i>), time (<i>meanwhile, afterward</i>).</p>",
        [("The test was difficult, however, most students passed.", ["Two independent clauses joined by a comma = comma splice."],
          "The test was difficult; however, most students passed."),
         ("Leo practiced daily; ___, he won.", ["The win is the result of practice."], "therefore")],
        ["Using a comma before however between two clauses (comma splice).", "Forgetting the comma after the conjunctive adverb.",
         "Using a semicolon before a dependent clause or a fragment."])
    faq = [("Is however always used with a semicolon?", "Only when it joins two independent clauses. Inside one clause, use commas: The test, however, was easy."),
           ("Can I use a semicolon instead of a period?", "Yes, when the two sentences are closely related and of equal weight."),
           ("What is the difference between a conjunctive adverb and a conjunction?", "Conjunctions (and, but, so) need only a comma. Conjunctive adverbs (however, therefore) need a semicolon or a period before them.")]
    return dict(code="L.9-10.2a", std="Use a semicolon (and perhaps a conjunctive adverb) to link two or more closely related independent clauses.",
                title="Semicolons and Conjunctive Adverbs", short="Semicolons and conjunctive adverbs",
                meta="Free Grades 9–10 semicolon worksheets: join independent clauses, punctuate conjunctive adverbs such as however and therefore, and choose the right transition. 100 questions with answers (Common Core L.9-10.2a).",
                kb="; however,", ks="Join two independent clauses with a semicolon. Before a conjunctive adverb, use a semicolon; after it, a comma.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ colons (L.9-10.2b)
# (complete introduction, verb-only introduction, items)
COLL = [("Pack three things for the hike", "For the hike, pack", ["a flashlight", "water", "a map"]),
        ("The recipe needs four ingredients", "The recipe needs", ["flour", "sugar", "butter", "eggs"]),
        ("Our club has three goals", "Our club’s goals are", ["raise money", "recruit members", "plan a trip"]),
        ("The museum has works by three famous painters", "The museum has works by", ["Monet", "Kahlo", "O’Keeffe"]),
        ("Bring the following supplies", "Bring", ["a calculator", "two pencils", "graph paper"]),
        ("The garden grows several vegetables", "The garden grows", ["tomatoes", "peppers", "squash"]),
        ("The trip includes stops in three cities", "The trip includes stops in", ["Boston", "Philadelphia", "Baltimore"]),
        ("Mammals share three traits", "Mammals have", ["hair", "warm blood", "milk for their young"]),
        ("The team needs these players", "The team needs", ["a goalie", "two defenders", "a striker"]),
        ("The store sells only three flavors", "The store sells", ["vanilla", "chocolate", "mint"]),
        ("The class studied three ancient civilizations", "The class studied", ["Egypt", "Greece", "Rome"]),
        ("The survey asked about three habits", "The survey asked about", ["sleep", "exercise", "screen time"]),
        ("Plants need four things to grow", "Plants need", ["light", "water", "air", "nutrients"]),
        ("The festival offers three kinds of music", "The festival offers", ["jazz", "blues", "folk"]),
        ("The coach stressed three skills", "The coach stressed", ["passing", "defense", "teamwork"]),
        ("The kit contains several tools", "The kit contains", ["a hammer", "pliers", "a screwdriver"]),
        ("The report covers three topics", "The report covers", ["costs", "risks", "benefits"]),
        ("Our band has three members", "Our band includes", ["Ana", "Leo", "Priya"]),
        ("The menu lists three specials", "The menu lists", ["soup", "salad", "pasta"]),
        ("The planets closest to the sun are these", "The planets closest to the sun are", ["Mercury", "Venus", "Earth"]),
        ("The camp teaches three water sports", "The camp teaches", ["kayaking", "sailing", "rowing"]),
        ("The bill must pass three steps", "The bill must pass", ["the House", "the Senate", "the president"]),
        ("The flag has three colors", "The flag has", ["red", "white", "blue"]),
        ("Every essay needs three parts", "Every essay needs", ["an introduction", "a body", "a conclusion"])]
CPURP = {"list": "to introduce a list", "quote": "to introduce a quotation", "explain": "to introduce an explanation or example",
         "title": "to separate a title from a subtitle"}
CPS = [("The sign gave one clear warning: “Do not feed the bears.”", "quote"), ("The poet ends with a famous line: “Hope is the thing with feathers.”", "quote"),
       ("The coach repeated her favorite rule: “Hustle on every play.”", "quote"), ("My grandmother always gave the same advice: “Measure twice, cut once.”", "quote"),
       ("The headline said it all: “Town Wins State Title.”", "quote"), ("The principal ended with a challenge: “Leave this school better than you found it.”", "quote"),
       ("The note on the fridge was short: “Back by six.”", "quote"), ("The scientist summed up the results: “The water is safe to drink.”", "quote"),
       ("We had one problem: the car would not start.", "explain"), ("There was only one way to finish on time: work through lunch.", "explain"),
       ("The reason was simple: nobody had read the instructions.", "explain"), ("Lena had a single goal: win the state title.", "explain"),
       ("The plan had one flaw: it cost too much.", "explain"), ("The answer was obvious: the dog had eaten the cake.", "explain"),
       ("I learned an important lesson: always back up your files.", "explain"), ("The town faced a hard choice: build the dam or protect the valley.", "explain"),
       ("Bring three items: a pencil, a calculator and a ruler.", "list"), ("The club needs volunteers for two jobs: setup and cleanup.", "list"),
       ("She speaks three languages: English, Spanish and Korean.", "list"), ("The kit includes the following: bandages, tape and gloves.", "list"),
       ("We saw four animals: a moose, an eagle, a fox and a bear.", "list"), ("The course covers three periods: ancient, medieval and modern.", "list"),
       ("Our garden has two problems: weeds and rabbits.", "list"), ("The test covers these units: fractions, decimals and percents.", "list"),
       ("Rivers of Light: A History of the Mississippi", "title"), ("Saving the Bees: What You Can Do", "title"), ("Mars Ahead: The Next Fifty Years of Space Travel", "title"),
       ("Kitchen Science: Experiments You Can Eat", "title"), ("Lost Cities: Secrets of the Ancient World", "title"), ("Code Breakers: How Math Won the War", "title"),
       ("Wild Weather: Storms That Changed History", "title"), ("The Deep: Life at the Bottom of the Sea", "title"),
       ("The mayor closed with a promise: “We will finish the bridge by spring.”", "quote"), ("The ending surprised everyone: the butler was innocent.", "explain"),
       ("The shelter needs three items: towels, dog food and leashes.", "list"), ("Garden Detectives: Solving the Mystery of the Missing Bees", "title")]
# (sentence with ___, colon or semicolon)
CS = [("I have one goal for this season ___ win the championship.", "colon"), ("It rained all morning ___ the game was postponed.", "semicolon"),
      ("Pack the essentials ___ water, snacks and sunscreen.", "colon"), ("Lena loves science ___ her brother prefers history.", "semicolon"),
      ("The answer was clear ___ we needed more volunteers.", "colon"), ("The museum was crowded ___ we left after an hour.", "semicolon"),
      ("She had one weakness ___ chocolate.", "colon"), ("Our team scored early ___ the other team never caught up.", "semicolon"),
      ("The lesson was simple ___ practice beats talent.", "colon"), ("The power went out ___ we finished dinner by flashlight.", "semicolon"),
      ("We visited three states ___ Ohio, Indiana and Illinois.", "colon"), ("The test was long ___ nobody finished early.", "semicolon"),
      ("The forecast called for one thing ___ snow.", "colon"), ("The kitten hid under the bed ___ the dog sniffed at the door.", "semicolon"),
      ("Remember the rule ___ no phones at the table.", "colon"), ("Some students walked ___ others rode their bikes.", "semicolon"),
      ("The store sold only two flavors ___ vanilla and chocolate.", "colon"), ("The river rose quickly ___ the town opened the shelters.", "semicolon"),
      ("He made a promise ___ he would never be late again.", "colon"), ("I finished my homework ___ then I called my friend.", "semicolon"),
      ("The trip had one problem ___ the cost.", "colon"), ("The concert was sold out ___ we watched it online.", "semicolon"),
      ("Three cities hosted the games ___ Paris, Lyon and Nice.", "colon"), ("The coach was proud ___ the team had improved all season.", "semicolon"),
      ("Our teacher gave us a warning ___ the quiz is tomorrow.", "colon"), ("Some birds migrate south ___ others stay all winter.", "semicolon"),
      ("The class voted for one trip ___ the science museum.", "colon"), ("The game went into overtime ___ fans stayed until midnight.", "semicolon"),
      ("Dad had one rule for the road trip ___ no complaining.", "colon"), ("The lake froze early ___ the skaters were thrilled.", "semicolon")]


def u_colons(U, P):
    R = U.R

    def items_str(its):
        its = its[:]
        R.shuffle(its)
        return ", ".join(its[:-1]) + " and " + its[-1]

    def m_list():
        a, v, its = R.choice(COLL)
        s = items_str(its)
        good = "%s: %s." % (a, s)
        first, rest = s.split(", ", 1)
        wr = ["%s: %s." % (v, s), "%s, %s: %s." % (a, first, rest), "%s %s." % (a, s)]
        return item("Which sentence uses a colon correctly to introduce a list?", good, wr,
                    "A colon follows a complete sentence (<i>%s</i>). Do not put a colon right after a verb or a preposition." % a)

    def m_use():
        s, k = R.choice(CPS)
        return item("Why is the colon used here?<br>%s" % q(s), CPURP[k], [v for x, v in CPURP.items() if x != k],
                    {"list": "The words after the colon are a list.", "quote": "The words after the colon are a quotation.",
                     "explain": "The words after the colon explain or give an example of what came before.",
                     "title": "In titles, a colon separates the main title from the subtitle."}[k])

    def m_cs():
        s, k = R.choice(CS)
        wr = ["semicolon" if k == "colon" else "colon", "comma", "no punctuation"]
        return item("Which punctuation mark belongs in the blank?<br>%s" % q(s), k, wr,
                    "A colon introduces a list or an explanation. A semicolon joins two complete sentences of equal weight.")

    sets = U.sets([
        ("Colons before lists", [(m_list, 20)]),
        ("Why is the colon used?", [(m_use, 20)]),
        ("Colon or semicolon?", [(m_cs, 20)]),
        ("More practice", [(m_list, 14), (m_use, 6)]),
        ("Mixed practice", [(m_list, 7), (m_use, 6), (m_cs, 7)]),
    ])
    body = lesson(
        "<p>A <b>colon</b> introduces something after a complete sentence: a list, a quotation or an explanation.</p>"
        "<ul><li>List: <i>Pack three things: a flashlight, water and a map.</i></li>"
        "<li>Quotation: <i>The sign gave one clear warning: “Do not feed the bears.”</i></li>"
        "<li>Explanation: <i>We had one problem: the car would not start.</i></li></ul>"
        "<p>The words <b>before</b> the colon must be a complete sentence. Do not write <i>The recipe needs: flour…</i></p>",
        [("The recipe needs: flour, sugar and eggs.", ["The recipe needs is not complete.", "Remove the colon or add four ingredients."],
          "The recipe needs four ingredients: flour, sugar and eggs."),
         ("It rained all morning ___ the game was postponed.", ["Two complete sentences, no list."], "semicolon")],
        ["Putting a colon right after a verb or preposition (needs:, such as:).", "Using a colon where a semicolon joins two equal sentences.",
         "Capitalizing the word after a colon when it is not a full sentence or a proper noun."])
    faq = [("Should I capitalize after a colon?", "In most US styles, capitalize only if a complete sentence or a quotation follows. Lists start lowercase."),
           ("Can I use a colon after such as?", "No. Such as already introduces the list: We grow vegetables such as beans and peas."),
           ("Where else are colons used?", "In times (3:15), ratios (2:1), titles with subtitles and after the greeting in a business letter.")]
    return dict(code="L.9-10.2b", std="Use a colon to introduce a list or quotation.",
                title="Colons: Lists, Quotations and Explanations", short="Colons",
                meta="Free Grades 9–10 colon worksheets: use colons before lists, quotations and explanations, and choose between a colon and a semicolon. 100 questions with answers (Common Core L.9-10.2b).",
                kb="A complete sentence, then a colon", ks="A colon follows a complete sentence and introduces a list, a quotation or an explanation.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ word forms and affixes (L.9-10.4b)
# (verb, noun, adjective, adverb, verb frame, noun frame, adjective frame)
WF = [("analyze", "analysis", "analytical", "analytically", "Scientists ___ the data before drawing conclusions.", "The report included a careful ___ of the survey results.", "Her ___ mind helped her solve the puzzle quickly."),
      ("create", "creation", "creative", "creatively", "The students will ___ a mural for the library.", "The robot was the ___ of three engineers.", "Writing poems is a ___ way to express feelings."),
      ("decide", "decision", "decisive", "decisively", "We must ___ which trail to take before dark.", "Choosing a college is a big ___.", "The goalie made a ___ save in the final seconds."),
      ("persuade", "persuasion", "persuasive", "persuasively", "Can you ___ your parents to let you go?", "The art of ___ is useful in debate.", "She wrote a ___ essay about recycling."),
      ("compete", "competition", "competitive", "competitively", "Twelve schools will ___ in the robotics contest.", "The ___ for the lead role was fierce.", "Tennis is a very ___ sport at our school."),
      ("destroy", "destruction", "destructive", "destructively", "Termites can ___ a wooden house.", "The tornado left a path of ___.", "The flood was the most ___ in decades."),
      ("innovate", "innovation", "innovative", "innovatively", "Companies must ___ to stay ahead.", "The smartphone was a major ___.", "The team found an ___ way to recycle plastic."),
      ("hesitate", "hesitation", "hesitant", "hesitantly", "Don’t ___ to ask for help.", "After a short ___, she jumped into the pool.", "He was ___ to speak in front of the class."),
      ("tolerate", "tolerance", "tolerant", "tolerantly", "Cacti can ___ long periods without rain.", "The club promotes ___ and respect.", "A good leader is ___ of different opinions."),
      ("differ", "difference", "different", "differently", "Our opinions ___ on this issue.", "Can you spot the ___ between the two pictures?", "Each snowflake has a ___ shape."),
      ("rely", "reliance", "reliable", "reliably", "You can ___ on Kai to be on time.", "Our ___ on cars causes traffic jams.", "We need a ___ source for the report."),
      ("admire", "admiration", "admirable", "admirably", "Many students ___ the new coach.", "The crowd watched with ___.", "Her honesty is truly ___."),
      ("sympathize", "sympathy", "sympathetic", "sympathetically", "I ___ with anyone who has lost a pet.", "We sent a card to show our ___.", "The nurse was ___ and kind."),
      ("justify", "justification", "justifiable", "justifiably", "Can you ___ spending so much money?", "There was no ___ for the delay.", "Her anger was ___ after the unfair call."),
      ("apply", "application", "applicable", "applicably", "Seniors should ___ to college early.", "She filled out a job ___.", "The rule is not ___ to younger players."),
      ("defend", "defense", "defensive", "defensively", "The team must ___ its title this year.", "The lawyer prepared a strong ___.", "He became ___ when we questioned his plan."),
      ("imagine", "imagination", "imaginative", "imaginatively", "Try to ___ life without electricity.", "The story shows great ___.", "The ___ set design amazed the audience."),
      ("respond", "response", "responsive", "responsively", "Please ___ to the invitation by Friday.", "The teacher’s ___ was quick and helpful.", "The company is ___ to customer complaints."),
      ("protect", "protection", "protective", "protectively", "Sunscreen helps ___ your skin.", "The park offers ___ for endangered birds.", "Wear ___ goggles in the lab."),
      ("observe", "observation", "observant", "observantly", "Astronomers ___ the stars through telescopes.", "Her ___ led to an important discovery.", "An ___ student noticed the mistake."),
      ("originate", "origin", "original", "originally", "Many words ___ from Latin.", "The ___ of the river is high in the mountains.", "The museum displays the ___ painting."),
      ("act", "action", "active", "actively", "We must ___ quickly to save the wetlands.", "The city took ___ to reduce pollution.", "Grandpa stays ___ by walking every day.")]
POS = {1: "noun", 2: "adjective"}


def u_word_forms(U, P):
    R = U.R

    def m_form():
        t = R.choice(WF)
        k = R.choice([0, 1, 2])
        frame = t[4 + k]
        wr = [t[i] for i in range(4) if i != k]
        return item("Which form of the word completes the sentence?<br>%s" % q(frame), t[k], wr,
                    "The blank needs %s, so use <b>%s</b>." % (["a verb", "a noun", "an adjective"][k], t[k]))

    def m_pos():
        t = R.choice(WF)
        k = R.choice([0, 1, 2])
        s = t[4 + k].replace("___", u(t[k]))
        a = ["verb", "noun", "adjective"][k]
        return item("What part of speech is the underlined word?<br>%s" % q(s), a, [x for x in ("verb", "noun", "adjective", "adverb") if x != a],
                    "<i>%s</i> is the %s form; the family also includes %s." % (t[k], a, ", ".join(t[i] for i in range(4) if i != k)))

    def m_which():
        t = R.choice(WF)
        k = R.choice([1, 2, 3])
        name = {1: "noun", 2: "adjective", 3: "adverb"}[k]
        wr = [t[i] for i in range(4) if i != k]
        return item("Which word is the <b>%s</b> form of <i>%s</i>?" % (name, t[0]), t[k], wr,
                    "The %s form is <b>%s</b>." % (name, t[k]))

    sets = U.sets([
        ("Choose the right form", [(m_form, 20)]),
        ("Name the part of speech", [(m_pos, 20)]),
        ("Noun, adjective or adverb form?", [(m_which, 20)]),
        ("More practice", [(m_form, 10), (m_which, 10)]),
        ("Mixed practice", [(m_form, 7), (m_pos, 7), (m_which, 6)]),
    ])
    body = lesson(
        "<p>Many words belong to <b>families</b>. A suffix changes the part of speech without changing the core meaning.</p>"
        "<ul><li>Noun suffixes: <i>-tion, -sion, -sis, -ance, -ence, -ment, -cy</i> (analysis, decision, tolerance, advocacy)</li>"
        "<li>Adjective suffixes: <i>-ive, -ical, -ant, -ent, -able, -ous</i> (analytical, decisive, reliable)</li>"
        "<li>Adverbs usually add <i>-ly</i> to the adjective (decisively).</li></ul>"
        "<p>Look at the blank: after <i>a</i> or <i>the</i> you usually need a noun; before a noun, an adjective; after <i>to</i> or a subject, a verb.</p>",
        [("The report included a careful ___ of the results.", ["After a careful you need a noun."], "analysis"),
         ("She wrote a ___ essay.", ["Before the noun essay you need an adjective."], "persuasive")],
        ["Using a verb where a noun is needed (a careful analyze).", "Using an adverb to describe a noun (a decisively save).",
         "Thinking words with the same root always share a part of speech."])
    faq = [("How do I know which suffix to use?", "Check a dictionary entry; it lists the related forms. Over time, patterns like -tion and -ive become familiar."),
           ("Why does this matter for reading?", "Recognizing a family (analyze, analysis, analytical) lets you understand new words quickly."),
           ("Do all verbs have an adjective form?", "Not always, and some forms change meaning slightly, so check the context.")]
    return dict(code="L.9-10.4b", std="Identify and correctly use patterns of word changes that indicate different meanings or parts of speech (e.g., analyze, analysis, analytical; advocate, advocacy).",
                title="Word Forms: Suffixes and Parts of Speech", short="Word forms and suffixes",
                meta="Free Grades 9–10 word form worksheets: analyze, analysis, analytical. Choose the verb, noun, adjective or adverb form and name parts of speech. 100 questions with answers (Common Core L.9-10.4b).",
                kb="analyze, analysis, analytical", ks="Suffixes change a word’s part of speech. Choose the form the sentence needs.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ euphemism and oxymoron (L.9-10.5a)
# (sentence, euphemism, plain meaning)
EUPH = [("After a long illness, Grandpa passed away last spring.", "passed away", "died"), ("The company had to let go of two hundred workers.", "let go of", "fire"),
        ("The store sells pre-owned cars.", "pre-owned", "used"), ("My uncle is between jobs right now.", "between jobs", "unemployed"),
        ("The ad says the jeans are for full-figured customers.", "full-figured", "overweight"), ("The comedian is a little vertically challenged.", "vertically challenged", "short"),
        ("Excuse me, where is the restroom?", "restroom", "toilet"), ("The army reported some collateral damage.", "collateral damage", "civilian deaths or destruction"),
        ("Our family dog was put to sleep after he became very ill.", "put to sleep", "killed painlessly"), ("The politician was economical with the truth.", "economical with the truth", "lying"),
        ("My grandparents now live in a senior living community.", "senior living community", "home for old people"),
        ("The candy bar was a bit past its prime.", "past its prime", "old and stale"), ("The teacher said Leo’s essay needs improvement.", "needs improvement", "is poor"),
        ("The airline said our flight would experience a slight delay.", "slight delay", "long wait"), ("The city is building correctional facilities.", "correctional facilities", "prisons"),
        ("The company is going through downsizing.", "downsizing", "laying off workers"), ("The report described the family as economically disadvantaged.", "economically disadvantaged", "poor"),
        ("The mayor called the budget cuts a revenue enhancement.", "revenue enhancement", "tax increase"), ("Our hamster has gone to a better place.", "gone to a better place", "died"),
        ("The movie star said she was tired and emotional.", "tired and emotional", "drunk"), ("The report described the soldiers as having been neutralized.", "neutralized", "killed"),
        ("The landlord said the apartment is cozy.", "cozy", "very small"), ("The salesperson called the old camera a vintage model.", "vintage", "outdated"),
        ("The principal said there would be a few adjustments to the schedule.", "a few adjustments", "big changes"),
        ("The doctor said I might feel some discomfort.", "some discomfort", "pain"), ("The team suffered a temporary setback.", "temporary setback", "loss"),
        ("The government announced a period of negative growth.", "negative growth", "economic decline")]
# (sentence, oxymoron, what it describes)
OXY = [("After the bad news, there was a deafening silence.", "deafening silence", "a silence so complete it seemed loud"),
       ("The two players are friendly enemies.", "friendly enemies", "rivals who like each other"),
       ("The plan was a bittersweet victory for the team.", "bittersweet victory", "a win that also brought sadness"),
       ("The store sells jumbo shrimp.", "jumbo shrimp", "unusually large shrimp"), ("The magician’s act was a little organized chaos.", "organized chaos", "confusion that still works"),
       ("Act naturally when the camera starts rolling.", "act naturally", "behave as if you are not performing"),
       ("Her answer was clearly confused.", "clearly confused", "obviously mixed up"), ("We found the original copies of Grandma’s recipes.", "original copies", "the first versions of something"),
       ("He gave a small crowd a big welcome.", "small crowd", "only a few people gathered"), ("The hero felt a sweet sorrow when he said goodbye.", "sweet sorrow", "sadness mixed with joy"),
       ("At the crowded concert, the two friends felt alone together.", "alone together", "isolated even while in company"), ("The old house had a cheerful gloom.", "cheerful gloom", "darkness that still felt pleasant"),
       ("The candidate gave a definite maybe.", "definite maybe", "an answer that is not really an answer"), ("The opening act was a minor miracle.", "minor miracle", "an amazing event that seemed small"),
       ("The fans let out a quiet roar.", "quiet roar", "a low, strong sound"), ("The chef served a hot ice cream dessert.", "hot ice cream", "a warm and cold dish together"),
       ("She wore a pretty ugly sweater to the party.", "pretty ugly", "quite unattractive"), ("The plan sounded like a wise fool’s idea.", "wise fool", "someone foolish who is also wise"),
       ("After the marathon, the runners looked like the living dead.", "living dead", "exhausted but still moving"), ("It was an open secret that the coach was retiring.", "open secret", "something supposedly secret that everyone knows"),
       ("The poem describes a cold fire burning in the speaker’s heart.", "cold fire", "a strong feeling without warmth"),
       ("Our science teacher gave us a seriously funny lecture.", "seriously funny", "very amusing"), ("The rescue was a terrible beauty to watch.", "terrible beauty", "something awful and beautiful at once"),
       ("We drove through the city in a slow rush.", "slow rush", "hurrying while barely moving"), ("The orchestra played with silent music in the pauses.", "silent music", "pauses that feel like part of a song"),
       ("The test was awfully good.", "awfully good", "extremely good"), ("After an hour of debate, the friends decided to agree to disagree.", "agree to disagree", "accepting different opinions")]
NOT_OXY = ["warm sunshine", "loud thunder", "sad farewell", "tiny ant", "bright light", "quiet library", "fast car", "cold ice", "happy birthday",
           "dark night", "heavy rock", "gentle breeze", "strong coffee", "sweet candy", "deep ocean", "old castle", "busy street", "soft pillow"]
FIG_E9 = {"euphemism": "A <b>euphemism</b> is a mild or polite word used in place of a harsh or unpleasant one.",
          "oxymoron": "An <b>oxymoron</b> puts two opposite words side by side.",
          "hyperbole": "A <b>hyperbole</b> is an extreme exaggeration.", "personification": "<b>Personification</b> gives human actions to something that is not human."}


def u_euph_oxy(U, P):
    R = U.R
    OXY_OK = [t for t in OXY if t[1] in t[0]]

    def m_id():
        k = R.choice(list(FIG_E9))
        s = R.choice(EUPH)[0] if k == "euphemism" else R.choice(OXY_OK)[0] if k == "oxymoron" else R.choice(FIG8[k])
        return item("Which figure of speech is used here?<br>%s" % q(s), k, [x for x in FIG_E9 if x != k], FIG_E9[k])

    def m_eu():
        t = R.choice([x for x in EUPH if x[1] in x[0]])
        o = R.sample(sorted({x[2] for x in EUPH if x[2] != t[2]}), 3)
        return item("What does the euphemism <b>%s</b> really mean?<br>%s" % (t[1], q(t[0])), t[2], o,
                    "<i>%s</i> is a gentler way to say <i>%s</i>." % (t[1], t[2]))

    def m_oxy():
        t = R.choice(OXY_OK)
        return item("Which phrase is an <b>oxymoron</b>?", t[1], R.sample(NOT_OXY, 3),
                    "<i>%s</i> combines two words with opposite meanings." % t[1])

    def m_om():
        t = R.choice(OXY_OK)
        o = R.sample([x for x in OXY_OK if x != t], 3)
        return item("What does the oxymoron <b>%s</b> describe?<br>%s" % (t[1], q(t[0])), t[2], [x[2] for x in o],
                    "The opposite words together describe %s." % t[2])

    sets = U.sets([
        ("Name the figure of speech", [(m_id, 20)]),
        ("What does the euphemism mean?", [(m_eu, 20)]),
        ("Find the oxymoron", [(m_oxy, 20)]),
        ("What does the oxymoron describe?", [(m_om, 20)]),
        ("Mixed practice", [(m_id, 10), (m_eu, 5), (m_om, 5)]),
    ])
    body = lesson(
        "<p>A <b>euphemism</b> replaces a harsh word with a softer one: <i>passed away</i> for died, <i>let go</i> for fired. "
        "Writers use euphemisms to be polite, and sometimes to hide an unpleasant truth (<i>collateral damage</i>).</p>"
        "<p>An <b>oxymoron</b> joins two opposite words: <i>deafening silence</i>, <i>bittersweet victory</i>. "
        "It creates a striking image or shows a mixed feeling.</p>",
        [("The company had to let go of two hundred workers.", ["let go of = a gentle way to say fire"], "euphemism for fire"),
         ("There was a deafening silence.", ["deafening (very loud) + silence (no sound)"], "oxymoron for a silence that feels heavy")],
        ["Calling any polite word a euphemism; it must replace something unpleasant.", "Calling any two adjectives an oxymoron; the words must contradict each other.",
         "Missing that a euphemism can hide the truth from readers."])
    faq = [("Why do governments and companies use euphemisms?", "To make bad news sound milder. Careful readers notice and translate them."),
           ("Is an oxymoron a mistake?", "No. It is deliberate, used to show a complex idea or feeling."),
           ("How is an oxymoron different from a paradox?", "An oxymoron is two words; a paradox is a whole statement that seems to contradict itself but may be true.")]
    return dict(code="L.9-10.5a", std="Interpret figures of speech (e.g., euphemism, oxymoron) in context and analyze their role in the text.",
                title="Euphemism and Oxymoron", short="Euphemism and oxymoron",
                meta="Free Grades 9–10 figurative language worksheets on euphemism and oxymoron: find what a euphemism really means and what an oxymoron describes. 100 questions with answers (Common Core L.9-10.5a).",
                kb="Soften it, or join opposites", ks="A euphemism softens a harsh truth. An oxymoron joins opposite words to show a mixed idea.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ nuances in word meaning (L.9-10.5b)
# group: [(word, meaning, sentence with ___)]
NU = {"look": [("glanced", "looked quickly", "She ___ at the clock, then went back to her test."), ("stared", "looked for a long time without moving the eyes", "The toddler ___ at the stranger and would not look away."),
               ("peeked", "looked secretly or through a small opening", "Leo ___ through the keyhole to see the surprise."), ("gazed", "looked long in wonder or admiration", "We ___ at the stars for hours."),
               ("glared", "looked angrily", "The referee ___ at the player who had shoved him.")],
      "walk": [("strolled", "walked slowly and calmly for pleasure", "The couple ___ along the beach at sunset."), ("marched", "walked with firm, regular steps", "The band ___ down Main Street in the parade."),
               ("tiptoed", "walked quietly on the toes", "I ___ past my sleeping brother."), ("staggered", "walked unsteadily, almost falling", "The exhausted runner ___ across the finish line."),
               ("trudged", "walked slowly and heavily, as if tired", "The hikers ___ through the deep snow.")],
      "say": [("whispered", "spoke very softly", "She ___ the answer so the teacher would not hear."), ("shouted", "spoke very loudly", "The coach ___ instructions over the roar of the crowd."),
              ("muttered", "spoke in a low, unhappy voice", "He ___ under his breath about the extra homework."), ("stammered", "spoke with pauses and repeated sounds from nervousness", "Nervous, Kai ___ his name to the judges."),
              ("pleaded", "asked desperately", "The boy ___ with his parents to let him keep the puppy.")],
      "eat": [("nibbled", "ate in small bites", "The mouse ___ the corner of the cracker."), ("devoured", "ate quickly and hungrily", "After practice, the team ___ three pizzas."),
              ("savored", "ate slowly to enjoy every taste", "Grandma ___ each bite of the homemade pie."), ("munched", "ate with loud chewing", "The kids ___ popcorn during the movie.")],
      "laugh": [("giggled", "laughed lightly and nervously", "The children ___ at the puppy’s wobbly steps."), ("chuckled", "laughed quietly", "Dad ___ softly at the comic strip."),
                ("roared", "laughed very loudly", "The audience ___ at the comedian’s best joke."), ("smirked", "smiled in a smug or mocking way", "The bully ___ when the teacher blamed someone else.")],
      "cry": [("sobbed", "cried loudly with gasps", "The lost child ___ until her mother found her."), ("whimpered", "made soft, weak crying sounds", "The injured puppy ___ in the corner."),
              ("wept", "cried, often quietly and deeply", "The audience ___ at the end of the sad film."), ("wailed", "cried with a long, loud, high sound", "The baby ___ all night with an earache.")],
      "take": [("grabbed", "took suddenly and roughly", "He ___ his coat and ran out the door."), ("snatched", "took quickly, often without permission", "A seagull ___ the sandwich from my hand."),
               ("borrowed", "took with permission to return later", "I ___ my sister’s bike for the afternoon."), ("seized", "took by force or authority", "Police ___ the stolen goods.")],
      "throw": [("tossed", "threw lightly or casually", "She ___ her keys onto the table."), ("hurled", "threw with great force", "The angry giant ___ a boulder at the castle."),
                ("lobbed", "threw in a high, slow arc", "The player ___ the ball over the defender’s head."), ("flung", "threw wildly or carelessly", "He ___ his backpack into the corner and ran outside.")],
      "run": [("jogged", "ran at a slow, steady pace", "Dad ___ around the park every morning."), ("sprinted", "ran as fast as possible for a short distance", "Maya ___ the last fifty meters to win."),
              ("scurried", "ran with quick, short steps", "The mice ___ under the floorboards."), ("fled", "ran away from danger", "The deer ___ when they heard the gunshot.")],
      "smell": [("aroma", "a pleasant smell, often of food", "The ___ of fresh bread filled the bakery."), ("stench", "a very bad smell", "The ___ from the garbage truck made us hold our noses."),
                ("scent", "a light smell, often natural", "The dog followed the rabbit’s ___ through the woods."), ("fragrance", "a sweet smell, as of flowers or perfume", "The ___ of the roses drifted through the window.")],
      "big": [("enormous", "extremely large", "The blue whale is an ___ animal."), ("spacious", "having plenty of room", "The new classroom is bright and ___."),
              ("bulky", "large and awkward to carry", "The ___ box would not fit through the door."), ("towering", "very tall", "The ___ skyscraper cast a long shadow.")]}
NU_ALL = [(g, w, m, s) for g, ws in NU.items() for w, m, s in ws]


def u_nuances(U, P):
    R = U.R

    def m_ctx():
        g, w, m, s = R.choice(NU_ALL)
        o = R.sample([x for x in NU[g] if x[0] != w], 3)
        return item("Which word fits the sentence <b>best</b>?<br>%s" % q(s), w, [x[0] for x in o], "<i>%s</i> means %s." % (w, m))

    def m_def():
        g, w, m, s = R.choice(NU_ALL)
        o = R.sample([x for x in NU[g] if x[0] != w], 3)
        return item("Which word means <b>%s</b>?" % m, w, [x[0] for x in o], "All four words are related, but only <i>%s</i> means %s." % (w, m))

    def m_mean():
        g, w, m, s = R.choice(NU_ALL)
        o = R.sample([x for x in NU[g] if x[0] != w], 3)
        return item("In this sentence, what does <b>%s</b> suggest?<br>%s" % (w, q(s.replace("___", u(w)))), m, [x[1] for x in o],
                    "<i>%s</i> means %s, which is more specific than a general word." % (w, m))

    sets = U.sets([
        ("The best word for the sentence", [(m_ctx, 20)]),
        ("Which word means…?", [(m_def, 20)]),
        ("What does the word suggest?", [(m_mean, 20)]),
        ("More practice", [(m_ctx, 10), (m_def, 10)]),
        ("Mixed practice", [(m_ctx, 7), (m_def, 6), (m_mean, 7)]),
    ])
    body = lesson(
        "<p>Words with similar <b>denotations</b> (dictionary meanings) often have different <b>nuances</b>: they show how, how much or with what feeling.</p>"
        "<ul><li><i>glanced</i> (quickly), <i>stared</i> (a long time), <i>glared</i> (angrily), <i>gazed</i> (in wonder)</li>"
        "<li><i>strolled</i> (relaxed), <i>marched</i> (firm), <i>trudged</i> (tired), <i>tiptoed</i> (quietly)</li></ul>"
        "<p>Choose the word whose nuance matches the details in the sentence.</p>",
        [("The exhausted runner ___ across the finish line.", ["exhausted = almost falling"], "staggered"),
         ("We ___ at the stars for hours.", ["for hours + wonder"], "gazed")],
        ["Choosing a word only because it means roughly the same thing.", "Ignoring clue words like exhausted, angrily or for hours.",
         "Using a word with the wrong feeling, such as stench for a pleasant smell."])
    faq = [("Why not just use simple words like walked or looked?", "Precise words paint a clearer picture and show feeling without extra description."),
           ("How do I learn nuances?", "Notice how authors use a word, check example sentences in a dictionary and compare similar words."),
           ("Is nuance the same as connotation?", "They overlap. Connotation is the positive or negative feeling; nuance includes manner and degree too.")]
    return dict(code="L.9-10.5b", std="Analyze nuances in the meaning of words with similar denotations.",
                title="Nuances in Word Meaning", short="Nuances in word meaning",
                meta="Free Grades 9–10 vocabulary worksheets on nuance: glanced, stared, glared; strolled, trudged, staggered. Choose the precise word for each sentence. 100 questions with answers (Common Core L.9-10.5b).",
                kb="Glanced, stared or glared?", ks="Words with similar meanings differ in manner, degree and feeling. Pick the word that matches the details.",
                body=body, faq=faq, sets=sets)


UNITS = [("parallel-structure", 1, u_parallel), ("types-of-phrases", 2, u_phrases), ("noun-relative-and-adverbial-clauses", 3, u_clauses),
         ("semicolons-and-conjunctive-adverbs", 4, u_semicolons), ("colons", 5, u_colons), ("word-forms-and-suffixes", 6, u_word_forms),
         ("euphemism-and-oxymoron", 7, u_euph_oxy), ("nuances-in-word-meaning", 8, u_nuances)]
