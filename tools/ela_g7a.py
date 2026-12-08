# -*- coding: utf-8 -*-
"""US ELA Grade 7 – Language units (L.7.1, L.7.2, L.7.3, L.7.4, L.7.5). All sentences written for this site."""
import re
from ela_common import item, lesson, q, u, cap
from ela_g5b import FIG5

PAS = "<span class='pas'>%s</span>"

# ------------------------------------------------------------ phrases and clauses (L.7.1a)
PC = ["[After the game ended|adv], [the players shook hands|ind] [with their opponents|prep].",
      "The girl [who won the spelling bee|adj] lives [on our street|prep].",
      "[Hoping for snow|part], [we checked the weather report twice|ind].",
      "Mr. Lee, [a retired pilot|appos], tells great stories [about his flights|prep].",
      "[To win the race|inf], [Maya trained every morning|ind].",
      "I know [that the answer is wrong|noun].",
      "[Because the bus was late|adv], [we missed the opening act|ind].",
      "The book [that you lent me|adj] is [about a lost dog|prep].",
      "[Covered in mud|part], [the dog ran into the kitchen|ind].",
      "[Whoever finishes first|noun] can choose the music.",
      "Jupiter, [the largest planet|appos], has dozens of moons.",
      "We went to the store [to buy some milk|inf].",
      "[The storm knocked down trees|ind] [across the county|prep] [while we slept|adv].",
      "[When the alarm rang|adv], [everyone walked calmly outside|ind].",
      "The scientist [who discovered the fossil|adj] spoke [at our school|prep].",
      "[Laughing loudly|part], [the children chased the bubbles|ind].",
      "My cousin, [an amazing cook|appos], made tamales [for the party|prep].",
      "[What she said|noun] surprised everyone.",
      "[To learn a new language|inf] takes patience.",
      "[Although it was raining|adv], [the parade went on|ind].",
      "The bike [that I wanted|adj] cost too much.",
      "[Leo practiced the trumpet|ind] [until his lips hurt|adv].",
      "[Under the old bridge|prep], [a family of ducks made a nest|ind].",
      "[Exhausted from the hike|part], [we fell asleep early|ind].",
      "Our principal, [Dr. Rivera|appos], greeted us [at the door|prep].",
      "I wonder [why the sky looks pink tonight|noun].",
      "[She saved her money|ind] [to buy a new skateboard|inf].",
      "The house [where my grandmother grew up|adj] is now a museum.",
      "[If you finish early|adv], [you may read a book|ind].",
      "[During the long winter|prep], [the bears hibernated|ind].",
      "[Holding the trophy high|part], [the captain smiled for the cameras|ind].",
      "The team [whose bus broke down|adj] arrived [after halftime|prep].",
      "[Since the library closed early|adv], [we studied at home|ind].",
      "My goal is [to read twenty books this year|inf].",
      "Everyone agreed [that the movie was too long|noun].",
      "[The puppy hid|ind] [under the bed|prep] [during the thunderstorm|prep].",
      "Ms. Kim, [our science teacher|appos], keeps a lizard [in the classroom|prep].",
      "[Startled by the noise|part], [the deer leaped over the fence|ind].",
      "[Before the concert began|adv], [the musicians tuned their instruments|ind].",
      "The answer [that Sam gave|adj] was correct.",
      "Our dog, [a shaggy old collie|appos], sleeps [by the fireplace|prep].",
      "[Grandpa told us|ind] [how he built the cabin|noun]."]
SEG = re.compile(r"\[([^\]|]+)\|(\w+)\]")
PHRASE = {"prep": "prepositional phrase", "appos": "appositive phrase", "part": "participial phrase", "inf": "infinitive phrase"}
CLAUSE = {"adj": "adjective clause (describes a noun)", "adv": "adverb clause (tells when, why or under what condition)",
          "noun": "noun clause (works like a noun)", "ind": "independent clause (can stand alone)"}
PC_SEGS = [(s, t, lab) for s in PC for t, lab in SEG.findall(s)]


def pc_plain(s):
    return SEG.sub(lambda m: m.group(1), s)


def pc_under(s, t):
    return SEG.sub(lambda m: u(m.group(1)) if m.group(1) == t else m.group(1), s)


def pc_kind(lab):
    return "a phrase" if lab in PHRASE else ("an independent clause" if lab == "ind" else "a dependent clause")


def u_phrases_clauses(U, P):
    R = U.R
    PC_EX = {"a phrase": "It has no subject and verb working together, so it is a phrase.",
             "an independent clause": "It has a subject and a verb and can stand alone as a sentence.",
             "a dependent clause": "It has a subject and a verb, but it begins with a word like because, when, who or that, so it cannot stand alone."}

    def m_pc():
        s, t, lab = R.choice(PC_SEGS)
        k = pc_kind(lab)
        return item("Is the underlined group of words a phrase or a clause?<br>%s" % q(pc_under(s, t)), k,
                    [x for x in ("a phrase", "an independent clause", "a dependent clause", "a compound sentence") if x != k], PC_EX[k])

    def m_kind():
        s, t, lab = R.choice([x for x in PC_SEGS if x[2] in PHRASE])
        e = {"prep": "It begins with a preposition (%s) and ends with a noun." % t.split()[0],
             "appos": "It renames the noun right before it.", "part": "It begins with a verb form ending in -ing or -ed and describes the subject.",
             "inf": "It begins with <b>to</b> + a verb."}[lab]
        return item("What kind of phrase is underlined?<br>%s" % q(pc_under(s, t)), PHRASE[lab], [v for k, v in PHRASE.items() if k != lab], e)

    def m_func():
        s, t, lab = R.choice([x for x in PC_SEGS if x[2] in CLAUSE])
        e = {"adj": "It begins with who, whose, which, that or where and tells more about a noun.",
             "adv": "It begins with a word like because, when, although or if and tells when, why or under what condition.",
             "noun": "The whole clause works like a noun: it is the subject or the object of the verb.",
             "ind": "It has a subject and a verb and could be a sentence on its own."}[lab]
        return item("What job does the underlined clause do?<br>%s" % q(pc_under(s, t)), CLAUSE[lab], [v for k, v in CLAUSE.items() if k != lab], e)

    def m_which():
        want = R.choice(["a phrase", "an independent clause", "a dependent clause"])
        good = R.choice([x for x in PC_SEGS if pc_kind(x[2]) == want])
        others = [x for x in ("a phrase", "an independent clause", "a dependent clause") if x != want]
        bad = [R.choice([x for x in PC_SEGS if pc_kind(x[2]) == o])[1] for o in others]
        bad.append(R.choice([x for x in PC_SEGS if pc_kind(x[2]) == R.choice(others)])[1])
        if len({good[1].lower()} | {b.lower() for b in bad}) < 4:
            return None
        return item("Which group of words is <b>%s</b>?" % want, good[1], bad, PC_EX[want])

    sets = U.sets([
        ("Phrase or clause?", [(m_pc, 20)]),
        ("Find the phrase or clause", [(m_which, 20)]),
        ("Kinds of phrases", [(m_kind, 20)]),
        ("What does the clause do?", [(m_func, 20)]),
        ("Mixed practice", [(m_pc, 6), (m_kind, 7), (m_func, 7)]),
    ])
    body = lesson(
        "<p>A <b>phrase</b> is a group of words <b>without</b> a subject and verb working together: <i>under the bridge</i>, <i>to win the race</i>.</p>"
        "<p>A <b>clause</b> has a subject and a verb. An <b>independent clause</b> can stand alone. A <b>dependent clause</b> cannot; it starts with a word like "
        "<i>because, when, although, who, which, that</i>.</p>"
        "<ul><li>Phrases: prepositional (<i>in the gym</i>), appositive (<i>Mr. Lee, a retired pilot</i>), participial (<i>Covered in mud</i>), infinitive (<i>to buy milk</i>).</li>"
        "<li>Dependent clauses: adjective (<i>who won the bee</i>), adverb (<i>because the bus was late</i>), noun (<i>what she said</i>).</li></ul>",
        [("Because the bus was late, we missed the opening act.", ["Because the bus was late has a subject (bus) and verb (was) but cannot stand alone.",
                                                                   "We missed the opening act can stand alone."], "dependent clause + independent clause"),
         ("Covered in mud, the dog ran into the kitchen.", ["Covered in mud has no subject.", "It describes the dog."], "participial phrase")],
        ["Calling every group of words a clause. Look for a subject and verb working together.", "Thinking a dependent clause is a sentence because it is long.",
         "Mixing up to + verb (infinitive phrase) with to + noun (prepositional phrase): to buy milk vs. to the store."])
    faq = [("How can I tell a phrase from a clause?", "Look for a subject doing a verb. If the group has both, it is a clause; if not, it is a phrase."),
           ("Can a dependent clause be a sentence by itself?", "No. Because the bus was late leaves the reader waiting for the rest of the idea."),
           ("What is a noun clause?", "A clause that does the job of a noun, such as the subject or object: What she said surprised everyone.")]
    return dict(code="L.7.1a", std="Explain the function of phrases and clauses in general and their function in specific sentences.",
                title="Phrases and Clauses", short="Phrases and clauses",
                meta="Free Grade 7 phrases and clauses worksheets: phrase or clause, independent and dependent clauses, kinds of phrases and what clauses do. 100 questions with answers (Common Core L.7.1a).",
                kb="Clause = subject + verb; phrase = no subject-verb pair", ks="Tell phrases from clauses and explain the job each one does in a sentence.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ simple, compound, complex, compound-complex (L.7.1b)
ST = [("When the storm hit", "During the storm", "the lights went out", "so", "we lit candles"),
      ("Because the river flooded", "After the heavy rain", "the bridge closed", "and", "drivers took the long way"),
      ("Although the trail was steep", "On the steep trail", "we reached the top", "but", "my legs were sore"),
      ("After the bell rang", "After the bell", "students rushed outside", "and", "the hallway went quiet"),
      ("While Dad cooked dinner", "Before dinner", "I set the table", "and", "my sister fed the dog"),
      ("If it rains tomorrow", "In bad weather", "the game will move inside", "or", "the coach will cancel it"),
      ("Before the concert began", "Before the concert", "the musicians tuned their instruments", "and", "the lights dimmed"),
      ("Because she practiced daily", "With daily practice", "Ana made the team", "and", "her coach was proud"),
      ("Although the movie was long", "Despite its length", "we enjoyed the movie", "but", "my little brother fell asleep"),
      ("When the mail carrier arrived", "At the sound of the doorbell", "the puppy barked loudly", "so", "we brought it inside"),
      ("Until the paint dried", "For two hours", "we waited on the porch", "and", "Grandpa told stories"),
      ("As the sun set", "At sunset", "the sky turned orange", "and", "the birds grew quiet"),
      ("Because the test was the next day", "On Sunday night", "Leo studied his notes", "but", "he still felt nervous"),
      ("Once the snow stopped", "After the snowstorm", "the kids built a fort", "and", "their parents shoveled the driveway"),
      ("Since the bus was late", "On Monday morning", "we missed the first class", "so", "the teacher gave us a pass"),
      ("When the timer beeped", "In the kitchen", "Mia took out the cookies", "but", "they were burned"),
      ("After the team lost", "After the loss", "the players were quiet", "but", "the coach praised their effort"),
      ("If you finish early", "With extra time", "you can read a book", "or", "you can help a classmate"),
      ("Because the power was out", "During the blackout", "we played board games", "and", "Mom told funny stories"),
      ("While we were camping", "On our camping trip", "a raccoon stole our snacks", "so", "we locked the food in the car"),
      ("When the library reopened", "After the remodel", "more students visited", "and", "the librarian started a book club"),
      ("Since the field was muddy", "After the downpour", "the game was postponed", "so", "we practiced in the gym"),
      ("Although the water was cold", "In the cold water", "the swimmers kept going", "and", "all of them finished the race"),
      ("Before the guests arrived", "Before the party", "we cleaned the house", "and", "Grandma baked a pie")]
TYPES = ["simple", "compound", "complex", "compound-complex"]
TYPE_E = {"simple": "It has one independent clause (a phrase does not count as a clause).",
          "compound": "It has two independent clauses joined by a comma and a conjunction, and no dependent clause.",
          "complex": "It has one independent clause and one dependent clause.",
          "compound-complex": "It has two independent clauses and at least one dependent clause."}


def lo(s):
    return s if s.split()[0] in ("I",) else s[0].lower() + s[1:]


def st_make(t, kind, v=0):
    dep, ph, a, c, b = t
    if kind == "simple":
        return ("%s, %s." % (ph, a)) if v else cap(a) + "."
    if kind == "compound":
        return "%s, %s %s." % (cap(a), c, b)
    if kind == "complex":
        return ("%s %s." % (cap(a), lo(dep))) if v else "%s, %s." % (dep, a)
    return "%s, %s, %s %s." % (dep, a, c, b)


def u_sentence_types(U, P):
    R = U.R

    def m_id():
        t = R.choice(ST)
        k = R.choice(TYPES)
        s_ = st_make(t, k, R.randint(0, 1))
        return item("What kind of sentence is this?<br>%s" % q(s_), k, [x for x in TYPES if x != k], TYPE_E[k])

    def m_pick():
        t = R.choice(ST)
        k = R.choice(TYPES)
        ss = {x: st_make(t, x, R.randint(0, 1)) for x in TYPES}
        return item("Which sentence is <b>%s</b>?" % k, ss[k], [ss[x] for x in TYPES if x != k], TYPE_E[k])

    def m_count():
        t = R.choice(ST)
        k = R.choice(TYPES)
        s_ = st_make(t, k, R.randint(0, 1))
        what = R.choice(["independent", "dependent"])
        n = {"simple": (1, 0), "compound": (2, 0), "complex": (1, 1), "compound-complex": (2, 1)}[k][0 if what == "independent" else 1]
        return item("How many <b>%s</b> clauses are in this sentence?<br>%s" % (what, q(s_)), str(n), [x for x in ("0", "1", "2", "3") if x != str(n)],
                    "This is a %s sentence. %s" % (k, TYPE_E[k]))

    def m_combine():
        t = R.choice([x for x in ST if not x[0].startswith("If")])
        dep, ph, a, c, b = t
        base = dep.split(" ", 1)[1]
        good = st_make(t, "compound-complex")
        wr = ["%s, %s, %s." % (dep, a, b), "%s. %s, %s %s." % (dep, cap(a), c, b), "%s %s %s %s." % (dep, a, c, b)]
        return item("Which sentence correctly combines these ideas into one compound-complex sentence?<br>%s" % q("%s. %s. %s." % (cap(base), cap(a), cap(b))),
                    good, wr, "Put the dependent clause first with a comma, then join the two independent clauses with a comma and <b>%s</b>. "
                              "The other choices are a comma splice, a fragment, or have no commas." % c)

    sets = U.sets([
        ("Simple or compound?", [(m_id, 20)]),
        ("Count the clauses", [(m_count, 20)]),
        ("Which sentence is it?", [(m_pick, 20)]),
        ("Build a compound-complex sentence", [(m_combine, 20)]),
        ("Mixed practice", [(m_id, 7), (m_pick, 7), (m_count, 6)]),
    ])
    body = lesson(
        "<p>Count the <b>independent</b> clauses (can stand alone) and the <b>dependent</b> clauses (start with because, when, although, if…).</p>"
        "<ul><li><b>Simple</b>: 1 independent. <i>During the storm, the lights went out.</i></li>"
        "<li><b>Compound</b>: 2 independent. <i>The lights went out, so we lit candles.</i></li>"
        "<li><b>Complex</b>: 1 independent + 1 dependent. <i>When the storm hit, the lights went out.</i></li>"
        "<li><b>Compound-complex</b>: 2 independent + 1 or more dependent. <i>When the storm hit, the lights went out, so we lit candles.</i></li></ul>",
        [("Although the trail was steep, we reached the top, but my legs were sore.",
          ["Dependent: Although the trail was steep.", "Independent: we reached the top / my legs were sore."], "compound-complex"),
         ("On the steep trail, we reached the top.", ["On the steep trail is a phrase, not a clause.", "One independent clause."], "simple")],
        ["Counting a phrase like During the storm as a clause.", "Calling a sentence compound when the second part starts with because.",
         "Joining two independent clauses with only a comma."])
    faq = [("Is a long sentence always complex?", "No. A long sentence with many phrases can still be simple if it has only one clause."),
           ("Why use different sentence types?", "Mixing types makes writing smoother and shows how ideas relate: cause, contrast, time."),
           ("Where do the commas go in a compound-complex sentence?", "After an opening dependent clause, and before the conjunction that joins the two independent clauses.")]
    return dict(code="L.7.1b", std="Choose among simple, compound, complex, and compound-complex sentences to signal differing relationships among ideas.",
                title="Simple, Compound, Complex and Compound-Complex Sentences", short="Compound-complex sentences",
                meta="Free Grade 7 sentence structure worksheets: identify simple, compound, complex and compound-complex sentences, count clauses and combine ideas. 100 questions with answers (Common Core L.7.1b).",
                kb="Count the independent and dependent clauses", ks="Simple, compound, complex or compound-complex: the clauses tell you which.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ misplaced and dangling modifiers (L.7.1c)
MOD = [("Walking to school, I saw a rainbow.", "I saw a rainbow.", ("Walking to school, a rainbow appeared in the sky.", "d"), ("I saw a rainbow walking to school.", "m")),
       ("After finishing my homework, I watched a movie.", "I watched a movie.", ("After finishing my homework, the movie started.", "d"), ("After finishing my homework, the movie was watched.", "d")),
       ("The boy in a red hat fed the ducks.", "The boy fed the ducks.", ("The boy fed the ducks in a red hat.", "m"), ("The boy fed the ducks wearing a red hat.", "m")),
       ("Dad bought a used bike with a flat tire from our neighbor.", "Dad bought a used bike.", ("Dad bought a used bike from our neighbor with a flat tire.", "m"),
        ("With a flat tire, Dad bought a used bike from our neighbor.", "m")),
       ("Jumping into the pool, Leo splashed water everywhere.", "Leo splashed water everywhere.", ("Jumping into the pool, water splashed everywhere.", "d"),
        ("Water splashed everywhere jumping into the pool.", "d")),
       ("While I was cooking dinner, the smoke alarm went off.", "The smoke alarm went off.", ("While cooking dinner, the smoke alarm went off.", "d"),
        ("Cooking dinner, the smoke alarm went off.", "d")),
       ("The girl in the blue coat walked her dog.", "The girl walked her dog.", ("The girl walked her dog in the blue coat.", "m"), ("In the blue coat, the dog was walked by the girl.", "m")),
       ("At the age of five, I learned to ride a bike.", "I learned to ride a bike.", ("At the age of five, my dad taught me to ride a bike.", "d"),
        ("At the age of five, the bike was easy to ride.", "d")),
       ("Hungry after practice, the players ate three pizzas.", "The players ate three pizzas.", ("Hungry after practice, three pizzas were eaten by the players.", "d"),
        ("The players ate three pizzas hungry after practice.", "m")),
       ("Looking out the window, Maya watched the snow fall.", "Maya watched the snow fall.", ("Looking out the window, the snow fell softly.", "d"),
        ("Looking out the window, the snow was beautiful.", "d")),
       ("The man photographed the birds with long beaks.", "The man photographed the birds.", ("The man with long beaks photographed the birds.", "m"),
        ("With long beaks, the man photographed the birds.", "m")),
       ("In the newspaper, I read about the bear that escaped from the zoo.", "I read about the bear.", ("I read about the bear that escaped from the zoo in the newspaper.", "m"),
        ("I read about the bear in the newspaper that escaped from the zoo.", "m")),
       ("Excited about the trip, we packed our bags the night before.", "We packed our bags.", ("Excited about the trip, our bags were packed the night before.", "d"),
        ("Excited about the trip, the bags sat by the door.", "d")),
       ("Running for the bus, Sam dropped his phone.", "Sam dropped his phone.", ("Running for the bus, Sam’s phone fell out of his pocket.", "d"),
        ("Running for the bus, the phone fell on the sidewalk.", "d")),
       ("The teacher found a backpack full of books in the gym.", "The teacher found a backpack.", ("The teacher full of books found a backpack in the gym.", "m"),
        ("Full of books, the teacher found a backpack in the gym.", "m")),
       ("To win the contest, you must write an original poem.", "You must write a poem.", ("To win the contest, an original poem must be written.", "d"),
        ("To win the contest, original poems are required.", "d")),
       ("Barking loudly, the dog chased the squirrel up a tree.", "The dog chased the squirrel.", ("The dog chased the squirrel up a tree barking loudly.", "m"),
        ("Barking loudly, the squirrel ran up a tree.", "d")),
       ("Sitting on the porch, we watched the fireflies glow.", "We watched the fireflies glow.", ("Sitting on the porch, the fireflies glowed in the yard.", "d"),
        ("We watched the fireflies sitting on the porch glow.", "m")),
       ("Leo returned the library book with a torn cover.", "Leo returned the library book.", ("Leo, with a torn cover, returned the library book.", "m"),
        ("With a torn cover, Leo returned the library book.", "m")),
       ("Tired from the game, Mia went straight to bed.", "Mia went to bed.", ("Tired from the game, the bed looked inviting.", "d"), ("Tired from the game, bedtime came early.", "d")),
       ("My aunt served spaghetti in paper bowls to the guests.", "My aunt served spaghetti.", ("My aunt served spaghetti to the guests in paper bowls.", "m"),
        ("My aunt in paper bowls served spaghetti to the guests.", "m")),
       ("Having lost the map, the hikers asked a ranger for directions.", "The hikers asked for directions.", ("Having lost the map, a ranger gave the hikers directions.", "d"),
        ("Having lost the map, the directions came from a ranger.", "d")),
       ("Painted bright red, the barn stood out against the snow.", "The barn stood out.", ("The barn stood out against the snow painted bright red.", "m"),
        ("Painted bright red, the snow made the barn stand out.", "m")),
       ("Using a microscope, the scientist studied the cells.", "The scientist studied the cells.", ("Using a microscope, the cells were studied.", "d"),
        ("Using a microscope, the cells looked huge.", "d")),
       ("Mr. Chen gave the spotted puppy a treat.", "Mr. Chen gave the puppy a treat.", ("Spotted, Mr. Chen gave the puppy a treat.", "m"),
        ("Mr. Chen, spotted, gave the puppy a treat.", "m")),
       ("Reading the recipe carefully, Dad baked bread.", "Dad baked bread.", ("Reading the recipe carefully, the bread came out perfect.", "d"),
        ("Reading the recipe carefully, the bread was baked.", "d")),
       ("Ms. Park found a wallet stuffed with cash on the sidewalk.", "Ms. Park found a wallet.", ("Ms. Park, stuffed with cash, found a wallet on the sidewalk.", "m"),
        ("Stuffed with cash, Ms. Park found a wallet on the sidewalk.", "m")),
       ("While we were swimming, a storm rolled in.", "A storm rolled in.", ("While swimming, a storm rolled in.", "d"), ("Swimming in the lake, a storm rolled in.", "d"))]
MOD_K = {"d": "a dangling modifier", "m": "a misplaced modifier", "c": "no modifier error"}
MOD_E = {"d": "The person doing the action is missing, so the modifier seems to describe the wrong thing.",
         "m": "The modifier is next to the wrong word, so it seems to describe the wrong thing.",
         "c": "The modifier sits right next to the word it describes."}
LIM = [[("Only Leo saw the comet.", "No one but Leo saw the comet."), ("Leo saw only the comet.", "The comet was the one thing Leo saw.")],
       [("Kai spent nearly all of his money.", "Kai still has a little money left."), ("Kai nearly spent all of his money.", "Kai thought about spending his money but did not.")],
       [("We almost lost every game.", "We came close to losing every game, but we did not."), ("We lost almost every game.", "We won very few games.")],
       [("Only Sam ate two cookies.", "Sam was the one person who ate two cookies."), ("Sam ate only two cookies.", "Sam ate no more than two cookies.")],
       [("The coach almost cheered for every player.", "The coach came close to cheering but did not."), ("The coach cheered for almost every player.", "The coach cheered for most of the players.")],
       [("Only our class visited the museum.", "No other class visited the museum."), ("Our class visited only the museum.", "The museum was the one place our class visited.")],
       [("Only Mia ate the vegetables.", "Nobody but Mia ate the vegetables."), ("Mia ate only the vegetables.", "Mia ate nothing but the vegetables.")],
       [("Just Ava sang the song.", "Ava was the only person who sang the song."), ("Ava sang just the song.", "The song was the only thing Ava sang.")]]


def u_modifiers(U, P):
    R = U.R
    ALLS = [(x[0], "c") for x in MOD] + [w for x in MOD for w in x[2:]]

    def m_problem():
        s_, k = R.choice(ALLS)
        return item("What is the problem with this sentence?<br>%s" % q(s_), MOD_K[k], [v for kk, v in MOD_K.items() if kk != k] + ["a comma splice"], MOD_E[k])

    def m_fix():
        t = R.choice(MOD)
        i = R.randint(2, 3)
        bad, k = t[i]
        other = t[5 - i][0]
        return item("Which revision fixes the error and keeps all the information?<br>%s" % q(bad), t[0], [other, t[1], "No change is needed."],
                    "%s The fix puts the modifier next to what it describes: <i>%s</i> (The short choice drops information.)" % (MOD_E[k], t[0]))

    def m_best():
        t = R.choice(MOD)
        o = R.choice([x for x in MOD if x != t])
        return item("Which sentence is written correctly?", t[0], [t[2][0], t[3][0], R.choice(o[2:])[0]], MOD_E["c"])

    def m_lim():
        g = R.choice(LIM)
        s_, m = R.choice(g)
        other = [x[1] for x in g if x[0] != s_]
        rest = [R.choice(x)[1] for x in R.sample([x for x in LIM if x != g], 2)]
        return item("What does this sentence mean?<br>%s" % q(s_), m, other + rest,
                    "Words like only, almost, nearly and just describe the word right after them. Moving them changes the meaning.")

    def m_lim2():
        g = R.choice(LIM)
        s_, m = R.choice(g)
        other = [x[0] for x in g if x[0] != s_]
        rest = [R.choice(x)[0] for x in R.sample([x for x in LIM if x != g], 2)]
        return item("Which sentence means this?<br>%s" % q(m), s_, other + rest, "Put the limiting word right before the word it describes.")

    sets = U.sets([
        ("Spot the problem", [(m_problem, 20)]),
        ("Which sentence is correct?", [(m_best, 20)]),
        ("Fix the modifier", [(m_fix, 20)]),
        ("Only, almost, nearly, just", [(m_lim, 10), (m_lim2, 10)]),
        ("Mixed practice", [(m_problem, 8), (m_fix, 6), (m_best, 6)]),
    ])
    body = lesson(
        "<p>A <b>modifier</b> is a word or phrase that describes something. Put it <b>right next to</b> the word it describes.</p>"
        "<ul><li><b>Misplaced modifier</b>: it is next to the wrong word. <i>The boy fed the ducks in a red hat.</i> (The ducks are not wearing the hat.)</li>"
        "<li><b>Dangling modifier</b>: the word it should describe is missing. <i>Walking to school, a rainbow appeared.</i> (Who was walking?)</li></ul>"
        "<p>Check: after an opening phrase and comma, the next words should name <b>who</b> did the action.</p>",
        [("Hungry after practice, three pizzas were eaten.", ["Who was hungry? Not the pizzas.", "Name the players right after the comma."],
          "Hungry after practice, the players ate three pizzas."),
         ("Kai nearly spent all of his money.", ["Nearly describes spent, so he almost spent it.", "Move nearly next to all."], "Kai spent nearly all of his money.")],
        ["Starting a sentence with an -ing phrase and then naming the wrong thing.", "Leaving the doer out by using a passive verb: the movie was watched.",
         "Fixing the error by deleting the information instead of moving it."])
    faq = [("What is the difference between misplaced and dangling?", "A misplaced modifier describes a word that is in the sentence but in the wrong spot. A dangling modifier has nothing to describe."),
           ("How do I fix a dangling modifier?", "Add the person or thing doing the action right after the modifier, or turn the phrase into a clause: While I was cooking…"),
           ("Why does the position of only matter?", "Only describes the word next to it. Only Leo saw the comet and Leo saw only the comet mean different things.")]
    return dict(code="L.7.1c", std="Place phrases and clauses within a sentence, recognizing and correcting misplaced and dangling modifiers.",
                title="Misplaced and Dangling Modifiers", short="Misplaced and dangling modifiers",
                meta="Free Grade 7 misplaced and dangling modifier worksheets: find the error, choose the correct sentence and fix it, plus only, almost and nearly. 100 questions with answers (Common Core L.7.1c).",
                kb="Put a modifier next to the word it describes", ks="Misplaced modifiers sit by the wrong word. Dangling modifiers have nothing to describe.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ coordinate adjectives (L.7.2a)
COORD = [("cold", "rainy", "We stayed in on the {} afternoon."), ("bright", "cheerful", "The {} kitchen smelled like cinnamon."),
         ("loud", "angry", "The {} crowd booed the referee."), ("warm", "friendly", "Our {} neighbors brought us a pie."),
         ("long", "boring", "We sat through the {} speech."), ("tall", "sturdy", "The {} oak survived the storm."),
         ("smart", "funny", "Mia wrote a {} story about her cat."), ("dark", "dusty", "We explored the {} attic."),
         ("sweet", "juicy", "She picked the {} peaches."), ("soft", "fluffy", "The {} blanket kept me warm."),
         ("brave", "loyal", "The {} dog guarded the farm."), ("quiet", "peaceful", "We hiked to a {} meadow."),
         ("cheap", "flimsy", "The {} umbrella broke in the wind."), ("bumpy", "narrow", "We drove down the {} road."),
         ("hot", "humid", "The {} weather made us tired."), ("clever", "kind", "The {} librarian found the book for me."),
         ("noisy", "crowded", "The {} cafeteria made it hard to talk."), ("calm", "patient", "Our {} coach never yelled."),
         ("shiny", "smooth", "He polished the {} stone."), ("cozy", "warm", "We read in the {} cabin."),
         ("thick", "creamy", "Dad made a {} soup."), ("strange", "spooky", "We heard a {} noise in the hall."),
         ("fast", "powerful", "The {} engine roared."), ("happy", "excited", "The {} fans cheered.")]
CUMUL = [("big", "red", "The {} barn stood on the hill."), ("old", "wooden", "We crossed the {} bridge."), ("three", "small", "The {} kittens slept in a basket."),
         ("little", "brown", "A {} rabbit hopped across the yard."), ("beautiful", "Italian", "We visited a {} village."), ("new", "blue", "Leo wore his {} sneakers."),
         ("delicious", "chocolate", "She baked a {} cake."), ("tall", "glass", "He drank from a {} bottle."), ("first", "big", "It was our {} snowstorm of the year."),
         ("large", "round", "We sat at a {} table."), ("young", "black", "The {} horse ran across the field."), ("tiny", "silver", "She found a {} key."),
         ("famous", "French", "We tasted a {} cheese."), ("heavy", "winter", "Put on your {} coat."), ("bright", "yellow", "A {} kite floated in the sky."),
         ("long", "cotton", "She wore a {} dress."), ("small", "plastic", "The toy came in a {} box."), ("several", "old", "We found {} coins in the garden."),
         ("old", "stone", "They climbed the {} tower."), ("cute", "baby", "The {} goat followed us."), ("huge", "metal", "A {} gate blocked the road."),
         ("two", "funny", "We watched {} movies."), ("lovely", "green", "We had a picnic in a {} park."), ("shiny", "red", "Dad washed his {} truck."),
         ("fluffy", "white", "A {} cloud drifted past."), ("old", "leather", "Grandpa sat in his {} chair."), ("five", "hungry", "We fed {} ducks at the pond."),
         ("small", "round", "She ate a {} cracker."), ("long", "wooden", "We sat on a {} bench."), ("bright", "orange", "He wore a {} vest.")]


def fill(fr, a1, a2, k):
    ph = {"c": "%s, %s" % (a1, a2), "n": "%s %s" % (a1, a2), "after": "%s %s," % (a1, a2), "both": "%s, %s," % (a1, a2)}[k]
    return cap(fr.format(ph))


def u_coordinate(U, P):
    R = U.R
    YES_E = "These are <b>coordinate</b> adjectives: they describe the noun equally. You could put <i>and</i> between them or switch their order, so use a comma."
    NO_E = "These are <b>cumulative</b> adjectives: they build on each other in a set order. You cannot put <i>and</i> between them or switch them, so do not use a comma."

    def m_coord():
        a1, a2, fr = R.choice(COORD)
        if R.random() < 0.5:
            a1, a2 = a2, a1
        return item("Which sentence is punctuated correctly?", fill(fr, a1, a2, "c"), [fill(fr, a1, a2, k) for k in ("n", "after", "both")], YES_E)

    def m_cumul():
        a1, a2, fr = R.choice(CUMUL)
        return item("Which sentence is punctuated correctly?", fill(fr, a1, a2, "n"), [fill(fr, a1, a2, k) for k in ("c", "after", "both")], NO_E)

    def m_need():
        a1, a2, fr = R.choice(COORD)
        others = R.sample(CUMUL, 3)
        return item("In which sentence should a comma go between the two adjectives?", fill(fr, a1, a2, "n"), [fill(o[2], o[0], o[1], "n") for o in others],
                    "<i>%s and %s</i> sounds right, so they are coordinate adjectives: <i>%s</i>" % (a1, a2, fill(fr, a1, a2, "c")))

    def m_extra():
        a1, a2, fr = R.choice(CUMUL)
        others = R.sample(COORD, 3)
        return item("Which sentence has a comma that does <b>not</b> belong?", fill(fr, a1, a2, "c"), [fill(o[2], o[0], o[1], "c") for o in others],
                    "<i>%s and %s</i> does not sound right, so these are cumulative adjectives and need no comma." % (a1, a2))

    def m_test():
        if R.random() < 0.5:
            a1, a2, fr = R.choice(COORD)
            good = "Yes, so put a comma between them."
        else:
            a1, a2, fr = R.choice(CUMUL)
            good = "No, so do not use a comma."
        noun = re.sub(r"[^\w]", "", fr.split("{}")[1].split()[0])
        return item("Does <i>%s and %s %s</i> sound natural? What does that tell you?" % (a1, a2, noun), good,
                    [x for x in ("Yes, so put a comma between them.", "No, so do not use a comma.", "Yes, so do not use a comma.", "No, so put a comma between them.") if x != good],
                    YES_E if good.startswith("Yes") else NO_E)

    sets = U.sets([
        ("Coordinate adjectives need commas", [(m_coord, 20)]),
        ("Cumulative adjectives: no comma", [(m_cumul, 20)]),
        ("The and test", [(m_test, 20)]),
        ("Where does a comma go?", [(m_need, 20)]),
        ("Mixed practice", [(m_extra, 8), (m_coord, 6), (m_cumul, 6)]),
    ])
    body = lesson(
        "<p><b>Coordinate adjectives</b> describe a noun in equal, separate ways. Separate them with a comma: <i>a long, boring speech</i>.</p>"
        "<p><b>Cumulative adjectives</b> build on each other in a fixed order (number, opinion, size, age, color, origin, material). No comma: <i>an old wooden bridge</i>.</p>"
        "<p>Two tests: <b>1.</b> Can you put <i>and</i> between them? <b>2.</b> Can you switch their order? If yes, use a comma.</p>",
        [("a long boring speech", ["a long and boring speech sounds fine.", "a boring, long speech also works."], "a long, boring speech"),
         ("an old wooden bridge", ["an old and wooden bridge sounds odd.", "a wooden old bridge sounds wrong."], "an old wooden bridge (no comma)")],
        ["Putting a comma after the last adjective: a long, boring, speech.", "Adding a comma between every pair of adjectives.",
         "Forgetting the comma between two opinion words like warm, friendly."])
    faq = [("What are coordinate adjectives?", "Adjectives that each describe the noun on their own, like cold and rainy. They take a comma."),
           ("Why is there no comma in big red barn?", "Size and color adjectives follow a set order and are cumulative. Big and red barn does not sound natural."),
           ("Does a comma ever go before the noun?", "No. Never put a comma between the last adjective and the noun.")]
    return dict(code="L.7.2a", std="Use a comma to separate coordinate adjectives (e.g., It was a fascinating, enjoyable movie but not He wore an old[,] green shirt).",
                title="Commas with Coordinate Adjectives", short="Coordinate adjectives",
                meta="Free Grade 7 coordinate adjectives worksheets: when to use a comma between adjectives, the and test, and cumulative adjectives. 100 questions with answers (Common Core L.7.2a).",
                kb="Can you add and between them? Then use a comma.", ks="A long, boring speech takes a comma. An old wooden bridge does not.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ concise language (L.7.3a)
WORDY = [("We are not able to help you {}.", "at this point in time", "now"), ("The game was canceled {} it was raining.", "due to the fact that", "because"),
         ("Ella stayed home {} she had a cold.", "for the reason that", "because"), ("Leo saved his money {} buy a guitar.", "in order to", "to"),
         ("{} student needs a permission slip.", "each and every", "every"), ("{} it storms, practice will be canceled.", "in the event that", "if"),
         ("Our class is studying volcanoes {}.", "at the present time", "now"), ("{} it was cold, we went swimming.", "in spite of the fact that", "although"),
         ("This robot {} climb stairs.", "has the ability to", "can"), ("Mia {} speak three languages.", "is able to", "can"),
         ("{} people came to the fair.", "a large number of", "many"), ("Dad read the paper {} I made breakfast.", "during the time that", "while"),
         ("Brush your teeth {}.", "on a daily basis", "daily"), ("We will move to a new house {}.", "in the near future", "soon"),
         ("I have a question {} the homework.", "with regard to", "about"), ("Our school is {} the library.", "in close proximity to", "near"),
         ("Wash your hands {} eating.", "prior to", "before"), ("We went for ice cream {} the game.", "subsequent to", "after"),
         ("The club will {} about the trip on Friday.", "make a decision", "decide"), ("Please {} my idea.", "give consideration to", "consider"),
         ("The scientists {} that the water was safe.", "came to the conclusion", "concluded"), ("Stay inside {} the storm passes.", "until such time as", "until"),
         ("{} students signed up for chess.", "a small number of", "a few"), ("{} keep your seat belt fastened.", "at all times", "always"),
         ("I will {} to finish the puzzle.", "make an attempt", "try"), ("The garden {} water.", "is in need of", "needs")]
REDUND = [("The store gave us a free gift.", "free"), ("We studied the past history of our town.", "past"), ("The end result was a tie.", "end"),
          ("Please repeat that again.", "again"), ("The puppy returned back to its bed.", "back"), ("The party was an unexpected surprise.", "unexpected"),
          ("The reporter checked the true facts.", "true"), ("Let’s join together to clean the park.", "together"), ("Write a brief summary of the chapter.", "brief"),
          ("The final outcome surprised everyone.", "final"), ("The race first began at noon.", "first"), ("Stir and mix together the flour and sugar.", "together"),
          ("The coach taught us the basic fundamentals of soccer.", "basic"), ("The sum total of our money was ten dollars.", "sum"),
          ("We need to plan ahead for the trip.", "ahead"), ("The bus leaves at 7 a.m. in the morning.", "morning"),
          ("The new innovation saved the company money.", "new"), ("Our past experience helped us win.", "past"),
          ("The tiny little kitten mewed.", "tiny"), ("The square box was full of toys.", "square"),
          ("Each individual student got a book.", "individual"), ("The two twins look alike.", "two"),
          ("We drove in a circle around the round track.", "round"), ("I personally think the plan is good.", "personally")]
PREC = [("The hungry dog <u>ate</u> its dinner in seconds.", "gobbled", ["nibbled", "had", "got"]),
        ("The tired runner <u>walked</u> slowly to the finish line.", "trudged", ["skipped", "went", "dashed"]),
        ("The baby <u>made a noise</u> because she was hungry.", "wailed", ["whispered", "giggled", "did"]),
        ("The <u>nice</u> volunteer gave away all her free time to help.", "generous", ["selfish", "okay", "fine"]),
        ("The movie was <u>bad</u>; the plot made no sense at all.", "confusing", ["thrilling", "okay", "neat"]),
        ("The <u>big</u> whale was longer than a school bus.", "enormous", ["tiny", "nice", "pretty"]),
        ("Sam <u>looked</u> at the stars through the telescope for hours.", "gazed", ["glanced", "got", "went"]),
        ("The wind <u>moved</u> the leaves all over the yard.", "scattered", ["froze", "did", "had"]),
        ("The <u>good</u> pie had a flaky crust and sweet apples.", "delicious", ["burnt", "okay", "fine"]),
        ("The <u>scared</u> kitten hid under the porch and shook.", "terrified", ["calm", "bored", "sleepy"]),
        ("Mom <u>said quietly</u> so the baby would not wake up.", "whispered", ["shouted", "told", "went"]),
        ("The <u>very cold</u> wind froze our fingers.", "icy", ["mild", "warm", "nice"]),
        ("We <u>went fast</u> down the hill on our sleds.", "zoomed", ["crept", "strolled", "stopped"]),
        ("The crowd <u>talked loudly</u> after the surprising goal.", "roared", ["murmured", "napped", "sat"]),
        ("Ana was <u>very happy</u> when she won first prize.", "thrilled", ["gloomy", "fine", "sleepy"]),
        ("The puppy <u>ate slowly in small bites</u>.", "nibbled", ["gulped", "devoured", "had"]),
        ("The <u>very small</u> ant carried a crumb.", "tiny", ["giant", "huge", "nice"]),
        ("He <u>walked proudly</u> onto the stage to get his award.", "strutted", ["tiptoed", "stumbled", "went"]),
        ("The pond was <u>very still</u> on the windless morning.", "motionless", ["choppy", "foamy", "wild"]),
        ("The old bridge <u>made a sound</u> under the heavy truck.", "creaked", ["sang", "giggled", "did"]),
        ("The lost hikers were <u>very tired</u> after two days in the woods.", "exhausted", ["rested", "lively", "okay"]),
        ("Rain <u>came down hard</u> on the tin roof all night.", "pounded", ["drizzled", "sprinkled", "was"]),
        ("The <u>bad</u> smell from the trash made us hold our noses.", "foul", ["fresh", "sweet", "okay"]),
        ("The kitten <u>went quietly</u> toward the sleeping dog.", "crept", ["stomped", "charged", "was"])]
LOWER = ("The", "Our", "This", "Each", "Every", "A", "Many", "Please", "Brush", "Wash", "Stay", "Always", "We", "It", "In", "If", "Although")


def low1(s):
    w = s.split()[0]
    return s if w in ("I", "Leo", "Mia", "Ella", "Dad", "Mom", "Ana") else s[0].lower() + s[1:]


def art(s):
    s = re.sub(r"\ban ([^aeiouAEIOU<])", r"a \1", s)
    return re.sub(r"\ba ([aeiouAEIOU])", r"an \1", s)


def u_concise(U, P):
    R = U.R

    def wordy(t):
        return cap(t[0].format(t[1]))

    def tight(t):
        return cap(t[0].format(t[2]))

    def m_replace():
        t = R.choice(WORDY)
        s_ = t[0].format(u(cap(t[1]) if t[0].startswith("{}") else t[1]))
        wr = R.sample(sorted({x[2] for x in WORDY if x[2] != t[2]}), 3)
        return item("Which word or words could replace the underlined wordy phrase?<br>%s" % q(s_), t[2], wr,
                    "<i>%s</i> says the same thing in fewer words: <i>%s</i>" % (t[2], tight(t)))

    def m_say():
        t = R.choice(WORDY)
        wr = R.sample(sorted({x[2] for x in WORDY if x[2] != t[2]}), 3)
        return item("Which is the most concise way to say <i>%s</i>?" % t[1], t[2], wr, "Example: %s" % tight(t))

    def m_best():
        t = R.choice(WORDY)
        good = tight(t)
        wr = [wordy(t), "Basically, %s" % low1(good), "In my own personal opinion, %s" % low1(good)]
        return item("Which sentence is the most concise?", good, wr, "It says the idea without extra words like <i>%s</i>, <i>basically</i> or <i>in my own personal opinion</i>." % t[1])

    def m_red():
        s_, w = R.choice(REDUND)
        stop = {"the", "and", "that", "was", "our", "for", "its", "let’s", "a.m.", "of", "us", "we", "to", "at", "in", "a", "an", "i", "got", "look"}
        words = [x.strip(".,") for x in s_.split() if len(x.strip(".,")) > 2 and x.strip(".,").lower() not in stop and x.strip(".,").lower() != w]
        words = sorted(set(words))
        if len(words) < 3:
            return None
        return item("Which word repeats an idea and could be removed?<br>%s" % q(s_), w, R.sample(words, 3),
                    "<i>%s</i> repeats what another word already says. Without it: <i>%s</i>" % (w, cap(art(re.sub(r"\s+", " ", re.sub(r"\b%s\b ?" % w, "", s_, 1)).replace(" .", ".")))))

    def m_red2():
        s_, w = R.choice(REDUND)
        good = cap(art(re.sub(r"\s+", " ", re.sub(r"\b%s\b ?" % w, "", s_, 1)).replace(" .", ".")))
        wr = [s_, "Basically, %s" % low1(s_), "%s, if you know what I mean." % s_[:-1]]
        return item("Which revision removes the repeated idea?<br>%s" % q(s_), good, wr, "The word <i>%s</i> was not needed." % w)

    def m_prec():
        s_, a, wr = R.choice(PREC)
        return item("Which word is the most precise replacement for the underlined words?<br>%s" % q(s_), a, wr,
                    "<i>%s</i> shows exactly how it happened and fits the details in the sentence." % a)

    sets = U.sets([
        ("Cut the wordy phrase", [(m_replace, 20)]),
        ("Say it in fewer words", [(m_say, 10), (m_best, 10)]),
        ("Remove repeated ideas", [(m_red, 10), (m_red2, 10)]),
        ("Choose a precise word", [(m_prec, 20)]),
        ("Mixed practice", [(m_best, 8), (m_red2, 6), (m_red, 6)]),
    ])
    body = lesson(
        "<p>Good writing is <b>concise</b> (no extra words) and <b>precise</b> (exact words).</p>"
        "<ul><li>Replace wordy phrases: <i>due to the fact that</i> → <i>because</i>; <i>in order to</i> → <i>to</i>.</li>"
        "<li>Cut <b>redundant</b> words that repeat an idea: <i>free gift</i> → <i>gift</i>; <i>repeat again</i> → <i>repeat</i>.</li>"
        "<li>Choose a precise verb or adjective: <i>ate quickly</i> → <i>gobbled</i>; <i>very cold</i> → <i>icy</i>.</li></ul>",
        [("The game was canceled due to the fact that it was raining.", ["due to the fact that = because"], "The game was canceled because it was raining."),
         ("The end result was a tie.", ["A result is always at the end."], "The result was a tie.")],
        ["Making a sentence shorter by cutting important information.", "Adding fillers like basically or really.",
         "Choosing a fancy word that does not fit the meaning (nibbled for eating in seconds)."])
    faq = [("What is wordiness?", "Using more words than you need, like at this point in time instead of now."),
           ("What is a redundancy?", "Words that repeat the same idea, like free gift or past history."),
           ("Is shorter always better?", "Only when the meaning stays the same. Keep every detail the reader needs.")]
    return dict(code="L.7.3a", std="Choose language that expresses ideas precisely and concisely, recognizing and eliminating wordiness and redundancy.",
                title="Concise and Precise Language", short="Concise language",
                meta="Free Grade 7 concise writing worksheets: cut wordy phrases, remove redundancy and choose precise words. 100 questions with answers (Common Core L.7.3a).",
                kb="Say it once, say it exactly", ks="Cut wordy phrases and repeated ideas, and choose the most precise word.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ Greek and Latin roots (L.7.4b)
ROOTS7 = [("bell", "Latin", "war", [("belligerent", "eager to fight"), ("rebellion", "an armed fight against a ruler"), ("antebellum", "before a war")]),
          ("cred", "Latin", "believe", [("credible", "believable"), ("incredulous", "not able to believe something"), ("credentials", "papers that show you can be trusted")]),
          ("ject", "Latin", "throw", [("eject", "to throw out"), ("projectile", "an object thrown forward"), ("interject", "to throw a remark into a conversation")]),
          ("mort", "Latin", "death", [("mortal", "certain to die someday"), ("immortal", "never dying"), ("mortality", "the number of deaths")]),
          ("luc / lum", "Latin", "light", [("lucid", "clear and easy to understand"), ("illuminate", "to light up"), ("translucent", "letting some light through")]),
          ("ped", "Latin", "foot", [("pedestrian", "a person traveling on foot"), ("pedal", "a lever pushed with the foot"), ("pedestal", "a base that a statue stands on")]),
          ("aqua", "Latin", "water", [("aquatic", "living in water"), ("aquarium", "a tank for keeping fish"), ("aqueduct", "a channel that carries water")]),
          ("jud", "Latin", "judge", [("judicial", "having to do with courts and judges"), ("prejudice", "an opinion formed before knowing the facts"), ("judgment", "the ability to make good decisions")]),
          ("fid", "Latin", "faith or trust", [("confide", "to tell a secret to someone you trust"), ("fidelity", "loyalty"), ("confidant", "a person you trust with secrets")]),
          ("vor", "Latin", "eat", [("carnivore", "an animal that eats meat"), ("herbivore", "an animal that eats plants"), ("voracious", "very hungry or eager")]),
          ("ver", "Latin", "truth", [("verify", "to prove something is true"), ("verdict", "a jury’s decision"), ("veracity", "truthfulness")]),
          ("loqu / loc", "Latin", "speak", [("eloquent", "speaking well and powerfully"), ("loquacious", "very talkative"), ("elocution", "the skill of clear speaking")]),
          ("path", "Greek", "feeling or suffering", [("sympathy", "sharing someone’s sorrow"), ("empathy", "understanding how someone else feels"), ("apathy", "a lack of feeling or interest")]),
          ("phil", "Greek", "love", [("philosophy", "the love and study of wisdom"), ("philanthropist", "a person who gives money to help others"), ("bibliophile", "a person who loves books")]),
          ("dem", "Greek", "people", [("democracy", "government by the people"), ("epidemic", "a disease that spreads among many people"), ("demographic", "about the makeup of a population")]),
          ("phob", "Greek", "fear", [("claustrophobia", "a fear of small spaces"), ("arachnophobia", "a fear of spiders"), ("phobic", "having a strong fear")]),
          ("morph", "Greek", "shape", [("metamorphosis", "a complete change of shape"), ("amorphous", "having no clear shape"), ("morph", "to change shape")]),
          ("temp", "Latin", "time", [("temporary", "lasting a short time"), ("contemporary", "living or happening at the same time"), ("tempo", "the speed of music")]),
          ("greg", "Latin", "group or flock", [("congregate", "to gather in a group"), ("gregarious", "liking to be with others"), ("segregate", "to separate from the group")]),
          ("voc", "Latin", "voice or call", [("vocal", "using the voice"), ("advocate", "to speak in support of something"), ("vociferous", "loud and forceful")]),
          ("ambul", "Latin", "walk", [("ambulance", "a vehicle that moves sick people"), ("amble", "to walk slowly"), ("ambulatory", "able to walk")]),
          ("cide", "Latin", "kill", [("pesticide", "a chemical that kills pests"), ("insecticide", "a chemical that kills insects"), ("herbicide", "a chemical that kills weeds")]),
          ("terr", "Latin", "earth or land", [("terrain", "the shape of the land"), ("territory", "an area of land"), ("terrestrial", "living on land")]),
          ("chron", "Greek", "time", [("chronic", "lasting a long time"), ("chronicle", "a record of events in time order"), ("anachronism", "something placed in the wrong time")])]
WD7 = [(w, d, r) for r in ROOTS7 for w, d in r[3]]


def u_roots7(U, P):
    R = U.R

    def m_mean():
        w, d, r = R.choice(WD7)
        wr = R.sample(sorted({x[2] for x in ROOTS7 if x[2] != r[2] and not set(x[2].split(" or ")) & set(r[2].split(" or "))}), 3)
        return item("The %s root <b>%s</b> in <i>%s</i> means:" % (r[1], r[0], w), r[2], wr, "<b>%s</b> means %s, as in %s." % (r[0], r[2], ", ".join(x[0] for x in r[3])))

    def m_def():
        w, d, r = R.choice(WD7)
        wr = [x[1] for x in R.sample([x for x in WD7 if x[2] != r], 3)]
        return item("The root <b>%s</b> means “%s.” What does <b>%s</b> most likely mean?" % (r[0], r[2], w), d, wr, "<i>%s</i> means %s." % (w, d))

    def m_has():
        r = R.choice(ROOTS7)
        w = R.choice(r[3])[0]
        wr = [x[0] for x in R.sample([x for x in WD7 if x[2][2] != r[2] and x[2] != r], 3)]
        return item("Which word has a root that means <b>%s</b>?" % r[2], w, wr, "<i>%s</i> contains <b>%s</b> (%s)." % (w, r[0], r[2]))

    def m_ctx():
        w, d, r = R.choice(WD7)
        o = R.sample([x for x in WD7 if x[2] != r], 3)
        return item("Which word means <b>%s</b>?" % d, w, [x[0] for x in o], "The root <b>%s</b> (%s) is the clue." % (r[0], r[2]))

    sets = U.sets([
        ("What does the root mean?", [(m_mean, 20)]),
        ("Find the root", [(m_has, 20)]),
        ("Use the root to define the word", [(m_def, 20)]),
        ("Match the word to its meaning", [(m_ctx, 20)]),
        ("Mixed practice", [(m_mean, 6), (m_def, 7), (m_has, 7)]),
    ])
    body = lesson(
        "<p>Many English words are built from <b>Greek and Latin roots</b>. If you know the root, you can often figure out a new word.</p>"
        "<ul><li><b>bell</b> = war → <i>belligerent</i> (eager to fight)</li><li><b>cred</b> = believe → <i>incredulous</i> (not believing)</li>"
        "<li><b>path</b> = feeling → <i>empathy</i> (understanding others’ feelings)</li></ul>"
        "<p>Look at the root, then the prefix or suffix: <i>in-</i> = not, <i>-ous</i> = full of, <i>-ize</i> = to make.</p>",
        [("incredulous", ["in = not", "cred = believe", "-ous = full of"], "not able to believe something"),
         ("pedestrian", ["ped = foot"], "a person traveling on foot")],
        ["Guessing from a word that only looks similar (pedal and pedagogy have different roots).", "Forgetting the prefix: credible and incredible are opposites.",
         "Using the root alone without checking the sentence for context."])
    faq = [("Why learn roots?", "One root unlocks many words. Knowing cred helps with credible, credit, credentials and incredulous."),
           ("What is the difference between a root and a prefix?", "A root carries the main meaning. A prefix comes before it and changes the meaning: in + cred."),
           ("Do roots always give the exact meaning?", "They give a strong clue. Check the sentence and a dictionary to be sure.")]
    return dict(code="L.7.4b", std="Use common, grade-appropriate Greek or Latin affixes and roots as clues to the meaning of a word (e.g., belligerent, bellicose, rebel).",
                title="Greek and Latin Roots", short="Greek and Latin roots",
                meta="Free Grade 7 Greek and Latin roots worksheets: bell, cred, ject, path, phil, voc and more. Use roots to figure out word meanings. 100 questions with answers (Common Core L.7.4b).",
                kb="Know the root, unlock the word", ks="bell = war, cred = believe, path = feeling: roots are clues to the meanings of new words.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ allusions (L.7.5a)
MYTH, BIB, FAB, NOV = "Greek or Roman mythology", "the Bible", "a fable, fairy tale or legend", "a novel, play or story"
ALLU = [("Achilles’ heel", "Spelling is my Achilles’ heel; I ace every other part of the test.", "a weak spot", MYTH),
        ("Pandora’s box", "Asking about the class trip opened a Pandora’s box of complaints.", "a source of many unexpected problems", MYTH),
        ("the Midas touch", "Our coach has the Midas touch; every team she leads wins.", "the ability to make anything successful", MYTH),
        ("Herculean", "Cleaning the garage after ten years was a Herculean task.", "needing great strength or effort", MYTH),
        ("Trojan horse", "The free game was a Trojan horse that hid a computer virus.", "a trick that hides danger inside something welcome", MYTH),
        ("odyssey", "Our trip home through three snowstorms was a real odyssey.", "a long, adventurous journey", MYTH),
        ("mentor", "Mr. Ortiz became my mentor when I joined the robotics team.", "a wise, trusted guide", MYTH),
        ("nemesis", "The tall goalie from Lincoln Middle School is my soccer nemesis.", "a rival who is very hard to beat", MYTH),
        ("siren song", "The siren song of the video game kept Leo up past midnight.", "a tempting call that leads to trouble", MYTH),
        ("played Cupid", "Grandma played Cupid and introduced my parents.", "helped two people fall in love", MYTH),
        ("David and Goliath", "Our tiny school against the state champions was a David and Goliath match.", "a small underdog against a much bigger opponent", BIB),
        ("Good Samaritan", "A Good Samaritan returned my lost wallet with every dollar inside.", "a stranger who helps someone in need", BIB),
        ("the patience of Job", "Teaching my brother to tie his shoes took the patience of Job.", "great patience through hard times", BIB),
        ("forbidden fruit", "The cookie jar on the top shelf was forbidden fruit.", "something tempting that you are not allowed to have", BIB),
        ("the writing on the wall", "When the third player quit, the coach saw the writing on the wall.", "a clear sign that something bad will happen", BIB),
        ("turn the other cheek", "When Sam teased her, Maya chose to turn the other cheek.", "to not fight back when someone is unkind", BIB),
        ("cried wolf", "Leo had cried wolf so often that no one believed his excuse.", "gave false alarms until no one believed him", FAB),
        ("sour grapes", "When Ana said she never wanted the part anyway, it was sour grapes.", "pretending not to want what you could not get", FAB),
        ("the tortoise and the hare", "Ella’s steady studying beat my last-minute cramming, just like the tortoise and the hare.", "slow, steady effort wins", FAB),
        ("Cinderella story", "The last-place team’s championship run was a Cinderella story.", "an unexpected rise from failure to success", FAB),
        ("Pied Piper", "The ice cream truck was a Pied Piper, with every kid on the block following it.", "someone others follow eagerly", FAB),
        ("Goldilocks", "We wanted a Goldilocks tent: not too big and not too small.", "just the right amount", FAB),
        ("ugly duckling", "The scruffy puppy was an ugly duckling that grew into a beautiful dog.", "a plain one who grows into something beautiful", FAB),
        ("Robin Hood", "The club played Robin Hood, collecting extra supplies and giving them to classes in need.", "taking from those who have plenty to help those in need", FAB),
        ("the goose that laid the golden eggs", "Raising ticket prices too high would kill the goose that laid the golden eggs.", "a steady source of success ruined by greed", FAB),
        ("Scrooge", "Don’t be a Scrooge; share your popcorn.", "a stingy, selfish person", NOV),
        ("Jekyll and Hyde", "Our cat is Jekyll and Hyde: sweet in the morning and wild at night.", "having two very different sides", NOV),
        ("Peter Pan", "My uncle is a Peter Pan who still builds forts in the backyard.", "a person who does not want to grow up", NOV),
        ("Pinocchio", "If you tell that story again, your nose will grow like Pinocchio’s.", "telling a lie", NOV),
        ("Sherlock", "Nice work, Sherlock; you found my keys in the fridge.", "a clever detective", NOV),
        ("Rip Van Winkle", "After a month at camp with no phone, I felt like Rip Van Winkle.", "someone who has missed many changes", NOV)]
FIG_TYPES = ["simile", "metaphor", "personification", "hyperbole"]


def u_allusions(U, P):
    R = U.R
    AE = "An <b>allusion</b> is a short reference to a well-known story, myth, book or historical event. The reader must know the story to get the meaning."

    def m_mean():
        a, s_, m, src = R.choice(ALLU)
        wr = [x[2] for x in R.sample([x for x in ALLU if x[0] != a], 3)]
        return item("What does the allusion <b>%s</b> mean in this sentence?<br>%s" % (a, q(s_)), m, wr, "%s Here, <b>%s</b> means %s." % (AE, a, m))

    def m_src():
        a, s_, m, src = R.choice(ALLU)
        return item("Where does the allusion in this sentence come from?<br>%s" % q(s_), src, [x for x in (MYTH, BIB, FAB, NOV) if x != src],
                    "<b>%s</b> comes from %s." % (a, src))

    def m_fill():
        a, s_, m, src = R.choice(ALLU)
        if a not in s_:
            return None
        blank = s_.replace(a, "____", 1)
        wr = [x[0] for x in R.sample([x for x in ALLU if x[0] != a and x[0].lower().startswith("the") == a.lower().startswith("the")], 3)]
        return item("Which allusion best completes the sentence?<br>%s" % q(blank), a, wr, "<b>%s</b> means %s, which fits the sentence." % (a, m))

    def m_which():
        a, s_, m, src = R.choice(ALLU)
        ks = R.sample(FIG_TYPES, 3)
        wr = [R.choice(FIG5[k]) for k in ks]
        return item("Which sentence contains an <b>allusion</b>?", s_, wr, "%s This sentence refers to <b>%s</b>." % (AE, a))

    def m_fig():
        if R.random() < 0.4:
            a, s_, m, src = R.choice(ALLU)
            k = "allusion"
        else:
            k = R.choice(FIG_TYPES)
            s_ = R.choice(FIG5[k])
        opts = ["allusion"] + FIG_TYPES
        wr = R.sample([x for x in opts if x != k], 3)
        e = AE if k == "allusion" else "It is a %s: it %s." % (k, {"simile": "compares two things using like or as", "metaphor": "says one thing is another",
                                                                    "personification": "gives human actions to something that is not human",
                                                                    "hyperbole": "exaggerates a lot for effect"}[k])
        return item("Which figure of speech is used in this sentence?<br>%s" % q(s_), k, wr, e)

    sets = U.sets([
        ("What does the allusion mean?", [(m_mean, 20)]),
        ("Where does it come from?", [(m_src, 20)]),
        ("Complete with an allusion", [(m_fill, 20)]),
        ("Allusion or other figure of speech?", [(m_which, 10), (m_fig, 10)]),
        ("Mixed practice", [(m_mean, 7), (m_src, 6), (m_fig, 7)]),
    ])
    body = lesson(
        "<p>An <b>allusion</b> is a quick reference to a famous story, myth, book or event. It packs a big idea into a few words.</p>"
        "<ul><li><b>Mythology</b>: <i>Achilles’ heel</i> = a weak spot (the hero could only be hurt in his heel).</li>"
        "<li><b>The Bible</b>: <i>David and Goliath</i> = a small underdog against a giant.</li>"
        "<li><b>Fables and fairy tales</b>: <i>sour grapes</i> = pretending not to want what you could not get.</li>"
        "<li><b>Novels</b>: <i>Scrooge</i> = a stingy person.</li></ul>",
        [("Spelling is my Achilles’ heel.", ["Achilles could only be hurt in his heel.", "So the speaker’s weak spot is spelling."], "Spelling is my weak spot."),
         ("Our trip home was a real odyssey.", ["Odysseus took ten years to get home.", "The trip was long and full of trouble."], "a long, adventurous journey")],
        ["Taking the allusion literally (no one actually has a Trojan horse).", "Confusing an allusion with a simile: an allusion points to a known story.",
         "Ignoring the rest of the sentence, which usually explains the meaning."])
    faq = [("Why do writers use allusions?", "An allusion brings a whole story to the reader’s mind in a few words, which makes writing rich and quick."),
           ("What if I do not know the story?", "Use context clues in the sentence, then look up the name to learn the story behind it."),
           ("Is every name an allusion?", "No. A name is an allusion only when it refers to a well-known story to make a point.")]
    return dict(code="L.7.5a", std="Interpret figures of speech (e.g., literary, biblical, and mythological allusions) in context.",
                title="Allusions", short="Allusions",
                meta="Free Grade 7 allusion worksheets: interpret allusions from mythology, the Bible, fables and famous novels, and tell them apart from other figures of speech. 100 questions with answers (Common Core L.7.5a).",
                kb="An allusion points to a story everyone knows", ks="Achilles’ heel, a Good Samaritan, sour grapes: allusions borrow meaning from famous stories.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ spelling (L.7.2b)
SP = [("accommodate", ["acommodate", "accomodate"]), ("necessary", ["neccessary", "necesary"]), ("separate", ["seperate", "separete"]),
      ("definitely", ["definately", "definitly"]), ("embarrass", ["embarass", "embarras"]), ("occurrence", ["occurence", "ocurrence"]),
      ("rhythm", ["rhythym", "rythm"]), ("conscience", ["concience", "conscence"]), ("conscious", ["concious", "consious"]),
      ("government", ["goverment", "govermant"]), ("environment", ["enviroment", "envirnment"]), ("February", ["Febuary", "Februery"]),
      ("library", ["libary", "liberry"]), ("achieve", ["acheive", "achive"]), ("believe", ["beleive", "belive"]), ("receive", ["recieve", "receeve"]),
      ("weird", ["wierd", "weerd"]), ("beginning", ["begining", "beggining"]), ("calendar", ["calender", "calandar"]), ("cemetery", ["cemetary", "cematery"]),
      ("committee", ["comittee", "commitee"]), ("disappear", ["dissapear", "disapear"]), ("exaggerate", ["exagerate", "exaggarate"]),
      ("familiar", ["familar", "familliar"]), ("foreign", ["foriegn", "foregn"]), ("guarantee", ["garantee", "guarentee"]),
      ("immediately", ["immediatly", "imediately"]), ("independent", ["independant", "indepandent"]), ("knowledge", ["knowlege", "knowladge"]),
      ("maintenance", ["maintainance", "maintenence"]), ("misspell", ["mispell", "misspel"]), ("noticeable", ["noticable", "noticeble"]),
      ("occasion", ["occassion", "ocasion"]), ("parallel", ["paralell", "parrallel"]), ("privilege", ["privelege", "priviledge"]),
      ("pronunciation", ["pronounciation", "pronunceation"]), ("recommend", ["reccomend", "recomend"]), ("restaurant", ["restaraunt", "resturant"]),
      ("schedule", ["schedual", "shedule"]), ("sincerely", ["sincerly", "sincerley"]), ("surprise", ["suprise", "surprize"]),
      ("tomorrow", ["tommorow", "tomorow"]), ("truly", ["truely", "truley"]), ("until", ["untill", "untile"]), ("vacuum", ["vaccum", "vacume"]),
      ("Wednesday", ["Wensday", "Wednsday"]), ("argument", ["arguement", "argumant"]), ("license", ["lisense", "lisence"]),
      ("column", ["colum", "collumn"]), ("muscle", ["mussle", "muscel"]), ("neighbor", ["nieghbor", "neihbor"]), ("probably", ["probly", "probabley"])]
SP_TIP = {"believe": "i before e except after c", "achieve": "i before e except after c", "receive": "e before i after c", "weird": "weird breaks the i-before-e rule",
          "foreign": "foreign breaks the i-before-e rule", "neighbor": "ei says “ay” as in neighbor and weigh"}


def mutate(w, R):
    for _ in range(30):
        i = R.randint(1, len(w) - 2)
        k = R.randint(0, 2)
        if k == 0:
            x = w[:i] + w[i + 1] + w[i] + w[i + 2:]
        elif k == 1:
            x = w[:i] + w[i + 1:]
        else:
            x = w[:i] + w[i] + w[i:]
        if x != w and x.lower() != w.lower():
            return x
    return w + "e"


def u_spelling7(U, P):
    R = U.R

    def m_right():
        w, bads = R.choice(SP)
        third = mutate(w, R)
        if third in bads:
            return None
        return item(R.choice(["Which word is spelled correctly?", "Which spelling is correct?"]), w, bads + [third],
                    "The correct spelling is <b>%s</b>. %s" % (w, cap(SP_TIP[w]) + "." if w in SP_TIP else "Say it slowly and look at each part."))

    def m_wrong():
        w, bads = R.choice(SP)
        b = R.choice(bads)
        others = [x[0] for x in R.sample([x for x in SP if x[0] != w], 3)]
        return item("Which word is spelled <b>incorrectly</b>?", b, others, "<b>%s</b> should be spelled <b>%s</b>." % (b, w))

    def m_fix():
        w, bads = R.choice(SP)
        b = R.choice(bads)
        third = mutate(w, R)
        wr = [x for x in bads if x != b] + [third, b]
        if third in bads or len({x.lower() for x in wr + [w]}) < 4:
            return None
        wr = [x for x in wr if x != b][:2] + [b]
        return item("The word <b>%s</b> is misspelled. Which is the correct spelling?" % b, w, wr, "The correct spelling is <b>%s</b>." % w)

    sets = U.sets([
        ("Which spelling is correct? (1)", [(m_right, 20)]),
        ("Find the misspelled word", [(m_wrong, 20)]),
        ("Fix the misspelling", [(m_fix, 20)]),
        ("Which spelling is correct? (2)", [(m_right, 20)]),
        ("Mixed practice", [(m_wrong, 10), (m_fix, 10)]),
    ])
    body = lesson(
        "<p>Some words are tricky because of <b>silent letters</b>, <b>double letters</b> or <b>vowels that sound alike</b>. Learn their parts:</p>"
        "<ul><li>Double letters: <i>a<b>cc</b>o<b>mm</b>odate</i>, <i>e<b>mb</b>a<b>rr</b>a<b>ss</b></i>, <i>comm<b>itt</b>ee</i>.</li>"
        "<li>Hidden vowels: <i>sep<b>a</b>rate</i> (there is “a rat” in separate), <i>defin<b>ite</b>ly</i> (finite).</li>"
        "<li>ie or ei: <i>believe, achieve</i>, but <i>receive</i> after c, and the rule breakers <i>weird, foreign</i>.</li></ul>",
        [("seperate or separate?", ["Remember: there is a rat in separate."], "separate"),
         ("definately or definitely?", ["The base word is finite."], "definitely")],
        ["Spelling by sound alone: Wensday for Wednesday.", "Dropping a double letter: begining, comittee.", "Adding a letter that is not there: untill, truely."])
    faq = [("How can I remember hard spellings?", "Break the word into parts, find a memory trick (a rat in separate), and write it a few times."),
           ("Is spell-check enough?", "Not always. It may miss a real word used wrongly, so proofread too."),
           ("Why are some English words spelled strangely?", "Many come from other languages or old pronunciations, so the letters do not match today’s sounds.")]
    return dict(code="L.7.2b", std="Spell correctly.", title="Commonly Misspelled Words", short="Commonly misspelled words",
                meta="Free Grade 7 spelling worksheets: commonly misspelled words like separate, necessary, definitely and accommodate. 100 questions with answers (Common Core L.7.2b).",
                kb="Separate has a rat in it", ks="Watch for double letters, hidden vowels and ie/ei in words that are often misspelled.",
                body=body, faq=faq, sets=sets)


UNITS = [("phrases-and-clauses", 1, u_phrases_clauses), ("simple-compound-and-complex-sentences", 2, u_sentence_types),
         ("misplaced-and-dangling-modifiers", 3, u_modifiers), ("coordinate-adjectives", 4, u_coordinate),
         ("commonly-misspelled-words", 5, u_spelling7), ("concise-language", 6, u_concise),
         ("greek-and-latin-roots", 7, u_roots7), ("allusions", 8, u_allusions)]
