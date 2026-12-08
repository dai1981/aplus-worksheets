# -*- coding: utf-8 -*-
"""US ELA Grade 4 – grammar and usage (L.4.1)."""
from ela_common import item, lesson, q, u, cap
import ela_words as W

# ------------------------------------------------------------ relative pronouns and adverbs
REL = {
    "who": ["The girl ____ won the race is my cousin.", "The man ____ fixed our sink was very kind.", "Students ____ finish early may read quietly.",
            "I have a friend ____ speaks three languages.", "The pilot ____ flew the plane waved to us.", "The author ____ wrote this book lives in Ohio.",
            "Kids ____ wear helmets are safer on bikes.", "The coach ____ trained our team was proud of us.", "The baker ____ made this cake used fresh berries.",
            "The firefighter ____ saved the cat got a medal."],
    "whose": ["The boy ____ bike was stolen called the police.", "I met a woman ____ dog can do tricks.", "The student ____ poem won the prize read it aloud.",
              "The family ____ house burned down got help from neighbors.", "That is the girl ____ brother is in my class.", "The artist ____ paintings we saw is coming to visit.",
              "The team ____ bus broke down arrived late.", "The farmer ____ cows got loose ran after them.", "A tree ____ leaves turn red is a maple.",
              "The neighbor ____ cat sleeps on our porch is moving away."],
    "which": ["Our car, ____ is ten years old, still runs well.", "The Grand Canyon, ____ is in Arizona, is very deep.", "My bike, ____ I got for my birthday, is blue.",
              "The museum, ____ opens at nine, has dinosaur bones.", "Mars, ____ is called the Red Planet, is smaller than Earth.", "The pizza, ____ was still hot, smelled amazing.",
              "This book, ____ my teacher lent me, is about whales.", "The bridge, ____ was built in 1937, is painted orange.", "Our school, ____ has two floors, is near the park.",
              "The lake, ____ freezes every winter, is great for skating."],
    "whom": ["To ____ did you give the letter?", "The doctor ____ we visited was very gentle.", "With ____ did you go to the movies?",
             "The girl ____ I sat next to was friendly.", "The singer ____ everyone wanted to meet arrived late.", "For ____ is this present?",
             "The coach, ____ the players love, retired this year.", "The boy ____ we invited could not come."],
    "where": ["This is the park ____ we had our picnic.", "The town ____ my grandma grew up is very small.", "I found the box ____ I keep my baseball cards.",
              "The beach ____ we found the shells was quiet.", "Do you know a place ____ we can buy fresh bread?", "That is the house ____ I was born.",
              "The library is a place ____ you can borrow books.", "We visited the farm ____ the pumpkins grow.", "This is the pond ____ the frogs lay their eggs.",
              "The cave ____ the bats sleep is very dark."],
    "when": ["I remember the day ____ we got our puppy.", "Summer is the season ____ we go camping.", "Do you remember the time ____ it snowed in April?",
             "Morning is the time ____ the birds sing the loudest.", "That was the year ____ my sister was born.", "Saturday is the day ____ we clean the house.",
             "I miss the days ____ we lived near the beach.", "Night is the time ____ owls hunt.", "The moment ____ the bell rang, everyone cheered.",
             "Winter is the season ____ bears sleep the most."],
    "why": ["That is the reason ____ we left early.", "Nobody knows the reason ____ the dog barked all night.", "Can you tell me the reason ____ you were late?",
            "The storm is the reason ____ the game was canceled.", "I understand the reason ____ she was upset.", "Rain is the reason ____ the grass is so green.",
            "The teacher explained the reason ____ the sky looks blue.", "Practice is the reason ____ Leo plays so well."],
}
REL_WRONG = {"who": ["which", "whose", "where"], "whose": ["who", "which", "when"], "which": ["who", "whose", "where"], "whom": ["whose", "which", "where"],
             "where": ["when", "who", "whose"], "when": ["where", "whose", "who"], "why": ["where", "whose", "who"]}
REL_WHY = {"who": "refers to a person and is the subject of the clause", "whose": "shows that something belongs to someone",
           "which": "refers to a thing or an animal (here with commas)", "whom": "refers to a person and receives the action",
           "where": "refers to a place", "when": "refers to a time", "why": "refers to a reason"}


def u_relative(U, P):
    R = U.R

    def m_fill(words):
        def f():
            w = R.choice(words)
            s_ = R.choice(REL[w])
            return item("Which word completes the sentence?<br>%s" % q(s_), w, REL_WRONG[w], "<b>%s</b> %s." % (w, REL_WHY[w]))
        return f

    def m_find():
        w = R.choice(list(REL))
        s_ = R.choice(REL[w]).replace("____", w)
        others = list(dict.fromkeys(x.lower() for x in s_.replace(",", "").rstrip(".?").split() if x.lower() not in (w, "the", "a", "an", "is", "was", "to", "of", "i") and x.isalpha()))
        if len(others) < 3:
            return None
        kind = "relative adverb" if w in ("where", "when", "why") else "relative pronoun"
        return item("Which word in this sentence is a <b>%s</b>?<br>%s" % (kind, q(s_)), w, R.sample(others, 3),
                    "<b>%s</b> is a %s: it %s." % (w, kind, REL_WHY[w]))

    def m_kind():
        w = R.choice(list(REL))
        a = "relative adverb" if w in ("where", "when", "why") else "relative pronoun"
        return item("<b>%s</b> is a…" % w, a, [x for x in ["relative pronoun", "relative adverb", "conjunction", "preposition"] if x != a],
                    "who, whose, whom, which and that are relative pronouns; where, when and why are relative adverbs.")

    sets = U.sets([
        ("Who, whose and whom", [(m_fill(["who", "whose", "whom"]), 20)]),
        ("Which and who", [(m_fill(["which", "who"]), 14), (m_kind, 6)]),
        ("Where, when and why", [(m_fill(["where", "when", "why"]), 20)]),
        ("Find the relative word", [(m_find, 20)]),
        ("Mixed practice", [(m_fill(list(REL)), 16), (m_find, 4)]),
    ])
    body = lesson(
        "<p>A <b>relative pronoun</b> or <b>relative adverb</b> starts a clause that tells more about a noun.</p>"
        "<ul><li><b>who</b>: a person doing the action (<i>the girl who won</i>)</li><li><b>whom</b>: a person receiving the action (<i>the doctor whom we visited</i>)</li>"
        "<li><b>whose</b>: ownership (<i>the boy whose bike was stolen</i>)</li><li><b>which</b>, <b>that</b>: things and animals (<i>my bike, which is blue</i>)</li>"
        "<li><b>where</b> (place), <b>when</b> (time), <b>why</b> (reason): <i>the park where we ate, the day when it snowed, the reason why we left</i></li></ul>",
        [("The boy ____ dog barked said sorry.", ["The dog belongs to the boy.", "Ownership → whose."], "whose"),
         ("I remember the day ____ we moved.", ["The day is a time.", "Time → when."], "when")],
        ["Using <i>which</i> for people: <i>the teacher which helped me</i> should be <i>who</i>.", "Mixing up <i>whose</i> (ownership) and <i>who's</i> (who is).",
         "Using <i>where</i> for something that is not a place: <i>a book where the hero wins</i> is better as <i>a book in which</i>."])
    faq = [("What are the relative pronouns?", "who, whom, whose, which and that."), ("What are relative adverbs?", "where, when and why. They connect a clause about a place, a time or a reason."),
           ("When do you use whom?", "Use whom when the person receives the action: The girl whom I called. A quick test: if you could answer with him or her, use whom.")]
    return dict(code="L.4.1a", std="Use relative pronouns (who, whose, whom, which, that) and relative adverbs (where, when, why).",
                title="Relative Pronouns and Relative Adverbs", short="Relative pronouns",
                meta="Free Grade 4 relative pronouns worksheets: who, whose, whom, which, that, and the relative adverbs where, when and why. 100 questions with answers (Common Core L.4.1a).",
                kb="Relative words connect extra information", ks="who (person), whose (owner), which (thing), where (place), when (time), why (reason).",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ progressive tenses
PROG_SUBJ = [("I", "am", "was", "I"), ("my brother", "is", "was", "he"), ("we", "are", "were", "we"), ("the kids", "are", "were", "they"),
             ("Grandma", "is", "was", "she"), ("you", "are", "were", "you"), ("they", "are", "were", "they"), ("our teacher", "is", "was", "she")]
CUES = {"present": ["Right now", "At this moment", "Look!"], "past": ["When the phone rang", "At eight o'clock last night", "When the storm started"],
        "future": ["At this time tomorrow", "When you arrive tomorrow", "Next Saturday at noon"]}


def u_progressive(U, P):
    R = U.R

    def forms(s, v):
        name, now, then, pr = s
        g = W.ing(v)
        return {"present": "%s %s" % (now, g), "past": "%s %s" % (then, g), "future": "will be %s" % g, "simple": W.past(v)}

    def m_fill(t):
        def f():
            s = R.choice(PROG_SUBJ)
            v, rest = R.choice(W.ACTS)
            fo = forms(s, v)
            cue = R.choice(CUES[t])
            sent = ("%s, %s ____ %s." % (cue, s[0], rest)) if cue != "Look!" else ("Look! %s ____ %s." % (cap(s[0]), rest))
            wr = [fo[x] for x in ("present", "past", "future", "simple") if x != t][:3]
            return item("Which verb completes the sentence?<br>%s" % q(sent), fo[t], wr,
                        "<b>%s</b> tells %s, so use the %s progressive: <b>%s</b>." % (cue, {"present": "what is happening now", "past": "what was happening at a time in the past", "future": "what will be happening at a time in the future"}[t], t, fo[t]))
        return f

    def m_name():
        s = R.choice(PROG_SUBJ)
        v, rest = R.choice(W.ACTS)
        t = R.choice(["present", "past", "future"])
        fo = forms(s, v)
        a = t + " progressive"
        return item("What is the tense of the underlined verb?<br>%s" % q(cap("%s %s %s." % (s[0], u(fo[t]), rest))), a,
                    [x for x in ["present progressive", "past progressive", "future progressive", "simple past"] if x != a],
                    "<b>%s</b> is the %s." % (fo[t], a))

    def m_helper():
        s = R.choice(PROG_SUBJ)
        v, rest = R.choice(W.ACTS)
        t = R.choice(["present", "past"])
        h = s[1] if t == "present" else s[2]
        wr = [x for x in (["am", "is", "are"] if t == "present" else ["was", "were"]) + ["be", "been"] if x != h]
        cue = R.choice(CUES[t]) if t == "past" else "Right now"
        return item("Which helping verb completes the sentence?<br>%s" % q("%s, %s ____ %s %s." % (cue, s[0], W.ing(v), rest)), h, R.sample(wr, 3),
                    "<b>%s</b> goes with <b>%s</b>." % (s[0], h))

    sets = U.sets([
        ("Present progressive", [(m_fill("present"), 14), (m_helper, 6)]),
        ("Past progressive", [(m_fill("past"), 20)]),
        ("Future progressive", [(m_fill("future"), 20)]),
        ("Name the tense", [(m_name, 20)]),
        ("Mixed practice", [(m_fill("present"), 5), (m_fill("past"), 5), (m_fill("future"), 5), (m_helper, 5)]),
    ])
    body = lesson(
        "<p>The <b>progressive</b> tenses show an action that is (or was, or will be) <b>going on</b>. They use a form of <i>be</i> + a verb ending in <b>-ing</b>.</p>"
        "<ul><li><b>Present progressive</b>: am / is / are + -ing. <i>I am reading now.</i></li>"
        "<li><b>Past progressive</b>: was / were + -ing. <i>We were eating when the phone rang.</i></li>"
        "<li><b>Future progressive</b>: will be + -ing. <i>At noon tomorrow, she will be flying to Texas.</i></li></ul>",
        [("When the storm started, we ____ (play) soccer.", ["The action was going on at a time in the past.", "we → were"], "were playing"),
         ("At this time tomorrow, I ____ (ride) the train.", ["Future, in progress.", "will be + -ing"], "will be riding")],
        ["Leaving out the helping verb: <i>I reading.</i>", "Using <i>was</i> with <i>we, you, they</i>: <i>They was playing</i> should be <i>were</i>.",
         "Spelling the -ing form: run → running, ride → riding."])
    faq = [("What is a progressive verb tense?", "It shows an action in progress. It uses be + a verb ending in -ing: is running, was running, will be running."),
           ("What is the difference between 'I ate' and 'I was eating'?", "I ate tells a finished action. I was eating tells an action that was going on at a certain time, often when something else happened."),
           ("How do you form the future progressive?", "Use will be + the -ing verb: will be swimming.")]
    return dict(code="L.4.1b", std="Form and use the progressive (e.g., I was walking; I am walking; I will be walking) verb tenses.",
                title="Progressive Verb Tenses", short="Progressive tenses",
                meta="Free Grade 4 progressive verb tense worksheets: present, past and future progressive (am walking, was walking, will be walking). 100 questions with answers (Common Core L.4.1b).",
                kb="Progressive tenses show actions in progress", ks="I am walking. I was walking. I will be walking. Use a form of be + -ing.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ modal auxiliaries
MOD = [("Leo can swim across the lake.", "can", "ability"), ("Maya can speak two languages.", "can", "ability"), ("My little sister can tie her shoes now.", "can", "ability"),
       ("Owls can see well in the dark.", "can", "ability"), ("Cheetahs can run very fast.", "can", "ability"), ("Grandpa can fix almost anything.", "can", "ability"),
       ("You may leave the table when you finish.", "may", "permission"), ("Students may use a calculator on this test.", "may", "permission"),
       ("May I borrow your pencil?", "may", "permission"), ("You may take one cookie.", "may", "permission"), ("Visitors may take photos in the museum.", "may", "permission"),
       ("You must wear a helmet when you ride.", "must", "necessity"), ("Drivers must stop at a red light.", "must", "necessity"), ("We must be quiet in the library.", "must", "necessity"),
       ("Plants must have water to live.", "must", "necessity"), ("You must turn in the form by Friday.", "must", "necessity"), ("Everyone must leave during a fire drill.", "must", "necessity"),
       ("It might rain this afternoon.", "might", "possibility"), ("We may go to the beach if it is sunny.", "may", "possibility"), ("The bus might be late because of the snow.", "might", "possibility"),
       ("Our team might win the game tonight.", "might", "possibility"), ("The package may arrive tomorrow.", "may", "possibility"), ("Kai might come to the party.", "might", "possibility"),
       ("You should drink water after exercise.", "should", "advice"), ("You should wear a coat today.", "should", "advice"), ("We should leave early to beat the traffic.", "should", "advice"),
       ("You should study for the spelling test.", "should", "advice"), ("Nora should get some rest.", "should", "advice"), ("You should brush your teeth twice a day.", "should", "advice"),
       ("Could you open the door, please?", "could", "a polite request"), ("Would you pass the salt, please?", "would", "a polite request"),
       ("Could you help me carry this box?", "could", "a polite request"), ("Would you like some lemonade?", "would", "a polite offer"),
       ("Bats can find insects in the dark.", "can", "ability"), ("Ravi can play the drums.", "can", "ability"), ("A kangaroo can jump very far.", "can", "ability"),
       ("Some parrots can copy human words.", "can", "ability"), ("You may sit anywhere you like.", "may", "permission"), ("May we go outside for recess?", "may", "permission"),
       ("You may bring one friend to the party.", "may", "permission"), ("Guests may swim in the pool until eight.", "may", "permission"),
       ("Hikers must stay on the trail.", "must", "necessity"), ("You must have a ticket to ride the train.", "must", "necessity"),
       ("All dogs in the park must be on a leash.", "must", "necessity"), ("Swimmers must shower before entering the pool.", "must", "necessity"),
       ("The road might be icy in the morning.", "might", "possibility"), ("Grandma might visit us next week.", "might", "possibility"),
       ("Those berries might be poisonous.", "might", "possibility"), ("The show may be sold out.", "may", "possibility"),
       ("You should wear sunscreen at the beach.", "should", "advice"), ("We should ask for directions.", "should", "advice"),
       ("You should practice a little every day.", "should", "advice"), ("Leo should apologize to his sister.", "should", "advice"),
       ("Could you speak a little louder, please?", "could", "a polite request"), ("Would you hold my books for a minute?", "would", "a polite request")]
MEANINGS = ["ability", "permission", "necessity", "possibility", "advice", "a polite request"]


def u_modals(U, P):
    R = U.R

    def m_mean():
        s_, m, k = R.choice(MOD)
        if k == "a polite offer":
            return None
        return item("What does the modal <b>%s</b> show in this sentence?<br>%s" % (m, q(s_.replace(m, u(m), 1).replace(cap(m), u(cap(m)), 1))), k,
                    R.sample([x for x in MEANINGS if x != k], 3), "Here <b>%s</b> shows %s." % (m, k))

    def m_which():
        k = R.choice(["ability", "permission", "necessity", "possibility", "advice"])
        a = R.choice([r for r in MOD if r[2] == k])[0]
        wr = [R.choice([r for r in MOD if r[2] == x])[0] for x in R.sample([y for y in ["ability", "permission", "necessity", "possibility", "advice"] if y != k], 3)]
        return item("Which sentence shows <b>%s</b>?" % k, a, wr, "<i>%s</i> shows %s." % (a, k))

    def m_fit():
        rows = [("The sign says that you ____ not feed the animals.", "must", ["might", "can", "would"], "A rule: must."),
                ("Look at those dark clouds. It ____ storm tonight.", "might", ["must", "can", "should"], "Possibility: might."),
                ("My puppy is only eight weeks old, but he ____ already sit.", "can", ["must", "should", "may"], "Ability: can."),
                ("You look tired. You ____ go to bed early.", "should", ["can", "might", "would"], "Advice: should."),
                ("Mom said we ____ watch one show after dinner.", "may", ["must", "should", "would"], "Permission: may."),
                ("All passengers ____ wear seat belts.", "must", ["might", "can", "could"], "A rule: must."),
                ("____ you please close the window?", "Could", ["Must", "Should", "Might"], "A polite request: could."),
                ("Penguins cannot fly, but they ____ swim very fast.", "can", ["must", "may", "should"], "Ability: can."),
                ("I am not sure, but the store ____ be closed today.", "might", ["must", "can", "should"], "Possibility: might."),
                ("You ____ always look both ways before crossing the street.", "should", ["might", "can", "may"], "Advice: should."),
                ("Students ____ check out three books at a time.", "may", ["must", "should", "would"], "Permission: may."),
                ("I ____ finish my homework before I can play.", "must", ["might", "may", "could"], "Necessity: must."),
                ("Bring an umbrella. It ____ rain later.", "might", ["must", "can", "would"], "Possibility: might."),
                ("A hummingbird ____ fly backward.", "can", ["must", "should", "may"], "Ability: can."),
                ("You ____ not run near the pool.", "must", ["might", "can", "would"], "A rule: must."),
                ("Your tooth hurts? You ____ see a dentist.", "should", ["can", "might", "would"], "Advice: should."),
                ("____ I use the bathroom, please?", "May", ["Must", "Should", "Might"], "Asking for permission: may."),
                ("The sky is clear, but it ____ get cloudy tonight.", "might", ["must", "can", "should"], "Possibility: might."),
                ("My baby brother ____ walk now.", "can", ["must", "should", "may"], "Ability: can."),
                ("Visitors ____ sign in at the front desk.", "must", ["might", "can", "could"], "A rule: must.")]
        s_, a, w, e = R.choice(rows)
        return item("Which modal best completes the sentence?<br>%s" % q(s_), a, w, e)

    sets = U.sets([
        ("Can, may and must", [(m_mean, 20)]),
        ("Which sentence shows…?", [(m_which, 20)]),
        ("Choose the modal", [(m_fit, 12), (m_mean, 8)]),
        ("More modals", [(m_which, 10), (m_mean, 10)]),
        ("Mixed practice", [(m_fit, 6), (m_mean, 7), (m_which, 7)]),
    ])
    body = lesson(
        "<p><b>Modal auxiliaries</b> are helping verbs that change the meaning of the main verb.</p>"
        "<ul><li><b>can</b>: ability (<i>I can swim</i>)</li><li><b>may</b>: permission (<i>You may go</i>) or possibility (<i>It may rain</i>)</li>"
        "<li><b>must</b>: necessity or a rule (<i>You must stop</i>)</li><li><b>might</b>: possibility (<i>We might win</i>)</li>"
        "<li><b>should</b>: advice (<i>You should rest</i>)</li><li><b>could, would</b>: polite requests (<i>Could you help me?</i>)</li></ul>"
        "<p>After a modal, use the plain verb: <i>can swim</i>, not <i>can swims</i>.</p>",
        [("<i>You must wear a helmet.</i>", ["Is it a choice? No, it is a rule."], "necessity"),
         ("<i>It might snow tonight.</i>", ["We are not sure.", "might = possibility"], "possibility")],
        ["Adding -s or -ing after a modal: <i>She can swims.</i>", "Confusing may (permission) with can (ability) in formal requests: <i>May I go?</i>",
         "Using must when the sentence only gives advice."])
    faq = [("What are modal auxiliaries?", "Helping verbs like can, could, may, might, must, should and would. They show ability, permission, necessity, possibility or advice."),
           ("What is the difference between can and may?", "Can shows ability (I can whistle). May shows permission (You may go) or possibility (It may rain)."),
           ("Do modals change with the subject?", "No. Modals never add -s: he can, she must, it might.")]
    return dict(code="L.4.1c", std="Use modal auxiliaries (e.g., can, may, must) to convey various conditions.", title="Modal Auxiliaries: Can, May, Must and More",
                short="Modal auxiliaries", meta="Free Grade 4 modal auxiliary worksheets: can, may, must, might, should and could for ability, permission, necessity and advice. 100 questions with answers (Common Core L.4.1c).",
                kb="Modals change what a verb means", ks="can = ability, may = permission, must = necessity, might = possibility, should = advice.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ order of adjectives
ADJ_CAT = [("opinion", ["beautiful", "lovely", "ugly", "delicious", "comfortable", "strange", "friendly", "wonderful"]),
           ("size", ["big", "small", "tiny", "huge", "tall", "little", "long"]),
           ("age", ["old", "new", "antique", "ancient", "modern"]),
           ("shape", ["round", "square", "flat", "thin", "oval"]),
           ("color", ["red", "blue", "green", "black", "white", "yellow", "brown", "purple"]),
           ("origin", ["Mexican", "Japanese", "Italian", "French", "African", "American"]),
           ("material", ["wooden", "metal", "plastic", "cotton", "glass", "woolen", "leather"]),
           ("purpose", ["sleeping", "running", "baking", "fishing", "swimming", "rocking"])]
NOUN_FOR = {"purpose": [("bag", "sleeping"), ("shoes", "running"), ("pan", "baking"), ("boat", "fishing"), ("pool", "swimming"), ("chair", "rocking")]}
NOUNS_ADJ = ["box", "table", "vase", "hat", "kite", "bowl", "ball", "scarf", "basket", "mirror", "plate", "rug", "lamp", "bottle", "blanket"]


def u_adj_order(U, P):
    R = U.R
    CATS = [c for c, _ in ADJ_CAT]

    def pick(k):
        cs = sorted(R.sample(range(len(ADJ_CAT) - 1), k))
        ws = [R.choice(ADJ_CAT[i][1]) for i in cs]
        if any(c == "origin" for c in [ADJ_CAT[i][0] for i in cs]) and any(c == "material" for c in [ADJ_CAT[i][0] for i in cs]) and R.random() < 0.5:
            return None
        return cs, ws

    def m_order(k):
        def f():
            r = pick(k)
            if not r:
                return None
            cs, ws = r
            n = R.choice(NOUNS_ADJ)
            if R.random() < 0.3 and not any(ADJ_CAT[i][0] in ("material", "origin", "shape") for i in cs):
                n2, pur = R.choice(NOUN_FOR["purpose"])
                ws = ws + [pur]
                cs = cs + [len(ADJ_CAT) - 1]
                n = n2
            good = "a %s %s" % (" ".join(ws), n)
            perms = set()
            for _ in range(40):
                p_ = ws[:]
                R.shuffle(p_)
                s_ = "a %s %s" % (" ".join(p_), n)
                if s_ != good:
                    perms.add(s_)
                if len(perms) >= 3:
                    break
            if len(perms) < 3:
                return None
            good = good.replace("a ", "an " if ws[0][0] in "aeiou" else "a ", 1) if good.startswith("a ") else good
            perms = sorted(p.replace("a ", "an " if p.split()[1][0] in "aeiou" else "a ", 1) for p in perms)
            return item("Which phrase has the adjectives in the correct order?", good, perms,
                        "The order is %s: <b>%s</b>." % (" → ".join(ADJ_CAT[i][0] for i in cs), good))
        return f

    def m_cat():
        c, ws = R.choice(ADJ_CAT)
        w = R.choice(ws)
        return item("What kind of adjective is <b>%s</b>?" % w, c, R.sample([x for x in CATS if x != c], 3), "<b>%s</b> tells %s." % (w, {"opinion": "what someone thinks", "size": "how big", "age": "how old",
                    "shape": "what shape", "color": "what color", "origin": "where it comes from", "material": "what it is made of", "purpose": "what it is used for"}[c]))

    def m_first():
        r = pick(2)
        if not r:
            return None
        cs, ws = r
        n = R.choice(NOUNS_ADJ)
        other = R.sample([w for i, (c, l) in enumerate(ADJ_CAT) if i not in cs for w in l], 2)
        return item("Which adjective should come <b>first</b> before the noun <b>%s</b>: <i>%s</i> or <i>%s</i>?" % (n, ws[1], ws[0]), ws[0], [ws[1]] + other,
                    "%s (%s) comes before %s (%s)." % (ws[0], ADJ_CAT[cs[0]][0], ws[1], ADJ_CAT[cs[1]][0]))

    sets = U.sets([
        ("Kinds of adjectives", [(m_cat, 20)]),
        ("Two adjectives", [(m_order(2), 14), (m_first, 6)]),
        ("Three adjectives", [(m_order(3), 20)]),
        ("Four adjectives", [(m_order(4), 20)]),
        ("Mixed practice", [(m_order(2), 6), (m_order(3), 8), (m_cat, 6)]),
    ])
    body = lesson(
        "<p>When you use more than one adjective before a noun, English puts them in a usual order:</p>"
        "<p><b>opinion → size → age → shape → color → origin → material → purpose</b> → noun</p>"
        "<p><i>a lovely little old round red Italian glass baking dish</i> (you would rarely use so many!)</p>"
        "<p>Short version to remember: <b>O-S-A-S-C-O-M-P</b>.</p>",
        [("big / red / a / ball", ["size before color"], "a big red ball"), ("wooden / beautiful / old / box", ["opinion → age → material"], "a beautiful old wooden box")],
        ["Putting color before size: <i>a red big ball</i>.", "Putting material before color: <i>a wooden brown table</i>.", "Putting opinion words last: <i>a small beautiful dog</i>."])
    faq = [("What is the order of adjectives?", "Opinion, size, age, shape, color, origin, material, purpose, then the noun: a lovely small old round blue French glass vase."),
           ("Do I need commas between these adjectives?", "Usually not, because they are different kinds. Use commas between adjectives of the same kind: a long, boring movie."),
           ("Why does adjective order matter?", "Native speakers notice when the order is wrong. 'A red big car' sounds odd; 'a big red car' sounds right.")]
    return dict(code="L.4.1d", std="Order adjectives within sentences according to conventional patterns (e.g., a small red bag rather than a red small bag).",
                title="Order of Adjectives", short="Order of adjectives",
                meta="Free Grade 4 order of adjectives worksheets: opinion, size, age, shape, color, origin, material and purpose. 100 questions with answers (Common Core L.4.1d).",
                kb="Adjectives go in a set order", ks="Opinion, size, age, shape, color, origin, material, purpose: a lovely small old red wooden box.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ prepositional phrases
PHR = [("under the bed", "where"), ("behind the barn", "where"), ("across the street", "where"), ("on the top shelf", "where"), ("near the window", "where"),
       ("in the garden", "where"), ("inside the tent", "where"), ("by the river", "where"), ("at the library", "where"), ("beside the fireplace", "where"),
       ("after lunch", "when"), ("before dinner", "when"), ("during the storm", "when"), ("in the morning", "when"), ("at noon", "when"), ("until bedtime", "when"),
       ("on Saturday", "when"), ("since breakfast", "when"), ("after school", "when"), ("before sunrise", "when"),
       ("with a smile", "how"), ("in a hurry", "how"), ("without a sound", "how"), ("with great care", "how"), ("in a whisper", "how"), ("with a loud laugh", "how"),
       ("by bus", "how"), ("with both hands", "how")]
PREPS = ["under", "behind", "across", "on", "near", "in", "inside", "by", "at", "beside", "after", "before", "during", "until", "since", "with", "without"]
VERBS_INTR = ["waited", "read", "sat", "rested", "played", "worked", "practiced", "sang", "drew pictures", "talked"]


def u_prepositions(U, P):
    R = U.R

    def sent():
        n = P.next()[0]
        ph, k = R.choice(PHR)
        v = R.choice(VERBS_INTR)
        if ph in ("by bus",):
            v = R.choice(["traveled", "went to school", "came home"])
        return n, v, ph, k

    def m_phrase():
        n, v, ph, k = sent()
        s_ = "%s %s %s." % (n, v, ph)
        wr = [n + " " + v, v, ph.split()[0]]
        return item("What is the prepositional phrase in this sentence?<br>%s" % q(s_), ph, wr, "<b>%s</b> starts with the preposition <b>%s</b> and ends with a noun." % (ph, ph.split()[0]))

    def m_prep():
        n, v, ph, k = sent()
        s_ = "%s %s %s." % (n, v, ph)
        p_ = ph.split()[0]
        wr = [w for w in (s_.rstrip(".").split()) if w != p_ and w not in ("the", "a")]
        return item("Which word in this sentence is a preposition?<br>%s" % q(s_), p_, R.sample(sorted(set(wr)), 3) if len(set(wr)) >= 3 else None,
                    "<b>%s</b> is a preposition. It begins the phrase <i>%s</i>." % (p_, ph))

    def m_tells():
        n, v, ph, k = sent()
        s_ = "%s %s %s." % (n, v, u(ph))
        return item("What does the underlined prepositional phrase tell?<br>%s" % q(s_), k, [x for x in ["where", "when", "how", "who"] if x != k],
                    "<b>%s</b> tells %s." % (ph, k))

    def m_fill():
        rows = [("The cat is hiding ____ the couch.", "under", ["after", "during", "until"]), ("We ate popcorn ____ the movie.", "during", ["under", "behind", "across"]),
                ("Please put your boots ____ the door.", "by", ["during", "until", "since"]), ("The kids swam ____ the lake.", "across", ["until", "during", "since"]),
                ("I have been awake ____ six o'clock.", "since", ["under", "behind", "across"]), ("We stayed at the park ____ dark.", "until", ["under", "behind", "beside"]),
                ("Wash your hands ____ you eat.", "before", ["under", "beside", "across"]), ("The keys are ____ the drawer.", "in", ["during", "until", "since"]),
                ("Owen ran ____ the finish line.", "across", ["since", "during", "until"]), ("The bird sat ____ the branch.", "on", ["during", "until", "since"]),
                ("We had pizza ____ the game.", "after", ["under", "beside", "behind"]), ("The ball rolled ____ the fence.", "under", ["during", "since", "until"]),
                ("We sat ____ the fire and told stories.", "beside", ["during", "since", "until"]), ("The plane flew ____ the clouds.", "above", ["since", "during", "until"]),
                ("No talking ____ the test.", "during", ["under", "beside", "across"]), ("Ava hid ____ the curtain.", "behind", ["during", "until", "since"]),
                ("The library is closed ____ Monday.", "until", ["under", "behind", "beside"]), ("We walked ____ the dark tunnel.", "through", ["since", "until", "during"])]
        s_, a, w = R.choice(rows)
        return item("Which preposition best completes the sentence?<br>%s" % q(s_), a, w, "<b>%s</b> makes sense here." % a)

    sets = U.sets([
        ("Find the preposition", [(m_prep, 20)]),
        ("Find the prepositional phrase", [(m_phrase, 20)]),
        ("Where, when or how?", [(m_tells, 20)]),
        ("Choose the preposition", [(m_fill, 12), (m_tells, 8)]),
        ("Mixed practice", [(m_phrase, 7), (m_prep, 7), (m_tells, 6)]),
    ])
    body = lesson(
        "<p>A <b>preposition</b> shows how a noun is related to another word: <i>under, behind, across, after, during, with</i>.</p>"
        "<p>A <b>prepositional phrase</b> starts with a preposition and ends with a noun or pronoun: <i>under the bed, after lunch, with a smile</i>.</p>"
        "<p>Prepositional phrases often tell <b>where</b> (in the garden), <b>when</b> (after school) or <b>how</b> (in a hurry).</p>",
        [("<i>Ava read under the tree.</i> Find the phrase.", ["Preposition: under", "It ends with the noun tree."], "under the tree"),
         ("<i>We left before sunrise.</i> What does the phrase tell?", ["before sunrise is a time."], "when")],
        ["Stopping the phrase too early: the phrase is <i>on the top shelf</i>, not just <i>on the top</i>.", "Thinking every small word is a preposition: <i>the</i> and <i>and</i> are not.",
         "Using <i>since</i> or <i>until</i> for places."])
    faq = [("What is a prepositional phrase?", "A group of words that begins with a preposition and ends with a noun or pronoun, like across the street."),
           ("What are common prepositions?", "about, above, across, after, at, before, behind, below, beside, by, during, for, from, in, inside, near, of, on, over, since, through, to, under, until, with, without."),
           ("Can a sentence have more than one prepositional phrase?", "Yes: The cat slept on the rug by the fire.")]
    return dict(code="L.4.1e", std="Form and use prepositional phrases.", title="Prepositions and Prepositional Phrases", short="Prepositional phrases",
                meta="Free Grade 4 prepositional phrase worksheets: find prepositions and phrases and tell whether they show where, when or how. 100 questions with answers (Common Core L.4.1e).",
                kb="A prepositional phrase adds where, when or how", ks="It starts with a preposition and ends with a noun: under the bed, after lunch, with a smile.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ fragments and run-ons
FRAG = ["Because the bus was late.", "The tall man with the red hat.", "Running down the hallway.", "After we finished our homework.", "When the bell rang.",
        "Under the old wooden bridge.", "A puppy with floppy ears.", "Since it was raining.", "Jumped over the puddle.", "If you want to come.",
        "The best day of the summer.", "Ate all of the cookies.", "While Dad was cooking dinner.", "Laughing at the funny movie.", "Before the sun came up.",
        "My friend from next door.", "Although the test was hard.", "Carried the heavy box upstairs.", "Into the dark cave.", "Until the storm passed."]


def u_fragments(U, P):
    R = U.R
    from ela_g3a import CONJ

    def complete():
        v, rest = R.choice(W.ACTS)
        n = P.next()[0]
        return "%s %s %s." % (n, W.past(v), rest)

    def runon():
        c = R.choice(["so", "but", "because", "and"])
        a, b = R.choice(CONJ[c])
        k = R.randint(0, 1)
        return (a + " " + b + ".") if k == 0 else (a + ", " + b + ".")

    def m_complete():
        return item("Which is a <b>complete sentence</b>?", complete(), R.sample(FRAG, 2) + [runon()],
                    "A complete sentence has a subject and a verb and shows a complete thought.")

    def m_frag():
        f_ = R.choice(FRAG)
        return item("Which is a <b>sentence fragment</b>?", f_, [complete(), complete(), complete()],
                    "<i>%s</i> is missing a subject, a verb or a complete thought." % f_)

    def m_runon():
        r = runon()
        return item("Which is a <b>run-on sentence</b>?", r, [complete(), complete(), R.choice(FRAG)],
                    "<i>%s</i> joins two sentences without the right punctuation or conjunction." % r)

    def m_fix():
        c = R.choice(["so", "but", "and"])
        a, b = R.choice(CONJ[c])
        bad = a + " " + b + "."
        good = "%s, %s %s." % (a, c, b)
        wr = ["%s, %s." % (a, b), "%s %s, %s." % (a, c, b), "%s, %s, %s." % (a, c, b)]
        return item("Which correctly fixes this run-on sentence?<br>%s" % q(bad), good, wr,
                    "Add a comma and a conjunction: <i>%s</i>" % good)

    def m_missing():
        f_ = R.choice(FRAG)
        first = f_.split()[0]
        if first in ("Because", "After", "When", "Since", "If", "While", "Although", "Before", "Until"):
            a = "a complete thought (it needs another part)"
        elif first in ("The", "A", "My", "Under", "Into"):
            a = "a verb"
        else:
            a = "a subject"
        ch = ["a subject", "a verb", "a complete thought (it needs another part)", "nothing; it is complete"]
        return item("What is missing from this fragment?<br>%s" % q(f_), a, [x for x in ch if x != a],
                    {"a subject": "It does not say <b>who</b> did the action.", "a verb": "It has no action word.",
                     "a complete thought (it needs another part)": "It begins with a word like <i>because</i> or <i>when</i>, so it needs another part to finish the idea."}[a])

    sets = U.sets([
        ("Complete sentences", [(m_complete, 20)]),
        ("Fragments", [(m_frag, 10), (m_missing, 10)]),
        ("Run-on sentences", [(m_runon, 20)]),
        ("Fix the run-on", [(m_fix, 20)]),
        ("Mixed practice", [(m_complete, 6), (m_frag, 5), (m_runon, 5), (m_missing, 4)]),
    ])
    body = lesson(
        "<p>A <b>complete sentence</b> has a <b>subject</b> (who or what) and a <b>verb</b> (the action), and it tells a complete thought.</p>"
        "<ul><li>A <b>fragment</b> is missing a part: <i>Jumped over the puddle.</i> (who?) <i>Because the bus was late.</i> (what happened?)</li>"
        "<li>A <b>run-on</b> joins two sentences without the right punctuation: <i>It rained we stayed inside.</i></li></ul>"
        "<p>Fix a run-on with a period, or with a comma and a conjunction: <i>It rained, so we stayed inside.</i></p>",
        [("<i>The puppy with floppy ears.</i>", ["Subject: the puppy.", "What did it do? There is no verb."], "fragment (add a verb: The puppy with floppy ears barked.)"),
         ("Fix: <i>Sam was tired he went to bed.</i>", ["Two sentences.", "Add a comma and so."], "Sam was tired, so he went to bed.")],
        ["Thinking a long group of words is always a sentence.", "Fixing a run-on with only a comma: that is still a run-on (a comma splice).",
         "Thinking a sentence starting with <i>because</i> is always wrong. It just needs a second part."])
    faq = [("What is a sentence fragment?", "A group of words that is missing a subject, a verb or a complete thought, like 'After the game.'"),
           ("What is a run-on sentence?", "Two or more sentences joined without correct punctuation or a conjunction."),
           ("What is a comma splice?", "Two sentences joined with only a comma: 'I was hungry, I ate a sandwich.' Add a conjunction or use a period.")]
    return dict(code="L.4.1f", std="Produce complete sentences, recognizing and correcting inappropriate fragments and run-ons.",
                title="Fragments and Run-On Sentences", short="Fragments and run-ons",
                meta="Free Grade 4 sentence fragments and run-ons worksheets: tell complete sentences from fragments and fix run-ons. 100 questions with answers (Common Core L.4.1f).",
                kb="A sentence needs a subject, a verb and a whole idea", ks="Fragments are missing a part. Run-ons join two sentences without the right punctuation.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ commonly confused words
CONF = [(["to", "too", "two"], [("I want ____ go to the zoo.", "to"), ("We walked ____ the store.", "to"), ("This soup is ____ hot.", "too"), ("Can I come ____?", "too"),
                                ("I have ____ brothers.", "two"), ("We waited ____ hours for the bus.", "two"), ("Give the book ____ Ava.", "to"), ("The box is ____ heavy to lift.", "too"),
                                ("My sister wants a puppy, ____.", "too"), ("We need ____ eggs for the cake.", "two"), ("Let's walk ____ the park.", "to"), ("It is ____ cold to swim.", "too"),
                                ("The ____ girls are twins.", "two"), ("I gave a card ____ my teacher.", "to")]),
        (["there", "their", "they're"], [("Put the box over ____.", "there"), ("The twins forgot ____ lunches.", "their"), ("____ going to the beach today.", "They're"),
                                         ("Is ____ any milk left?", "there"), ("The kids rode ____ bikes.", "their"), ("I hope ____ not late.", "they're"),
                                         ("____ are three cats in the yard.", "There"), ("____ dog is very friendly.", "Their"),
                                         ("The players cleaned ____ cleats.", "their"), ("Look over ____ by the tree.", "there"), ("I think ____ lost.", "they're"),
                                         ("____ coming over after lunch.", "They're"), ("My cousins love ____ new house.", "their"), ("We parked ____ last time.", "there")]),
        (["your", "you're"], [("Is this ____ backpack?", "your"), ("____ my best friend.", "You're"), ("Don't forget ____ coat.", "your"), ("I think ____ right.", "you're"),
                              ("Wash ____ hands before dinner.", "your"), ("____ going to love this book.", "You're"),
                              ("Thank you for ____ help.", "your"), ("If ____ hungry, eat an apple.", "you're"), ("Is that ____ dog?", "your"), ("I know ____ trying hard.", "you're")]),
        (["its", "it's"], [("The dog wagged ____ tail.", "its"), ("____ raining outside.", "It's"), ("The tree lost ____ leaves.", "its"), ("I think ____ time to go.", "it's"),
                           ("The bird built ____ nest.", "its"), ("____ a beautiful day.", "It's"),
                           ("The cat licked ____ paw.", "its"), ("____ been a long week.", "It's"), ("The team won ____ last game.", "its"), ("I hope ____ sunny tomorrow.", "it's")]),
        (["than", "then"], [("A whale is bigger ____ a shark.", "than"), ("First we ate, and ____ we played.", "then"), ("I like apples more ____ pears.", "than"),
                            ("Finish your homework, ____ you can watch TV.", "then"), ("Leo is taller ____ his dad.", "than"), ("We swam, and ____ we dried off.", "then")]),
        (["hear", "here"], [("Did you ____ the thunder?", "hear"), ("Come over ____.", "here"), ("I can't ____ you.", "hear"), ("Put the bag ____.", "here")]),
        (["know", "no"], [("I ____ the answer.", "know"), ("There is ____ more cake.", "no"), ("Do you ____ my cousin?", "know"), ("____, thank you.", "No")]),
        (["whose", "who's"], [("____ jacket is this?", "Whose"), ("____ coming to the party?", "Who's"), ("I know ____ turn it is.", "whose"), ("____ ready for recess?", "Who's")]),
        (["lose", "loose"], [("Don't ____ your keys.", "lose"), ("My tooth is ____.", "loose"), ("I hope we don't ____ the game.", "lose"), ("The dog got ____ from its leash.", "loose")]),
        (["weather", "whether"], [("The ____ is sunny today.", "weather"), ("I don't know ____ to go or stay.", "whether"), ("We checked the ____ report.", "weather"), ("Ask Mom ____ we can go.", "whether")]),
        (["accept", "except"], [("Please ____ this gift.", "accept"), ("Everyone came ____ Sam.", "except"), ("I ____ your apology.", "accept"), ("I like all fruit ____ bananas.", "except")]),
        (["our", "are"], [("This is ____ house.", "our"), ("We ____ going home.", "are"), ("____ dog loves the snow.", "Our"), ("The apples ____ ripe.", "are")])]


def u_confused(U, P):
    R = U.R

    def m_fill(groups):
        def f():
            ws, rows = R.choice(groups)
            s_, a = R.choice(rows)
            pool = [w if a[0].islower() else cap(w) for w in ws if w.lower() != a.lower()]
            extra = [x for g, r in CONF if g != ws for x in g]
            while len(pool) < 3:
                x = R.choice(extra)
                x = x if a[0].islower() else cap(x)
                if x not in pool and x.lower() != a.lower():
                    pool.append(x)
            return item("Which word completes the sentence?<br>%s" % q(s_), a, pool[:3], "<b>%s</b> is correct here." % a)
        return f

    def m_correct():
        ws, rows = R.choice(CONF)
        s_, a = R.choice(rows)
        good = s_.replace("____", a)
        bad = [s_.replace("____", w if a[0].islower() else cap(w)) for w in ws if w.lower() != a.lower()]
        others = [r for r in rows if r[0] != s_]
        while len(bad) < 3 and others:
            s2, a2 = others.pop(R.randrange(len(others)))
            w2 = [w for w in ws if w.lower() != a2.lower()][0]
            bad.append(s2.replace("____", w2 if a2[0].islower() else cap(w2)))
        return item("Which sentence is correct?", good, bad[:3], "<b>%s</b> is the right word in this sentence." % a)

    g1 = [c for c in CONF if c[0][0] in ("to", "there", "your", "its")]
    g2 = [c for c in CONF if c[0][0] not in ("to", "there", "your", "its")]
    sets = U.sets([
        ("To, too, two and there, their, they're", [(m_fill([CONF[0], CONF[1]]), 20)]),
        ("Your, you're and its, it's", [(m_fill([CONF[2], CONF[3]]), 16), (m_correct, 4)]),
        ("Than, then and more", [(m_fill(g2), 20)]),
        ("Which sentence is correct?", [(m_correct, 20)]),
        ("Mixed practice", [(m_fill(g1), 8), (m_fill(g2), 8), (m_correct, 4)]),
    ])
    body = lesson(
        "<p>Some words sound alike or look alike but mean different things.</p>"
        "<ul><li><b>to</b> (toward) · <b>too</b> (also, or more than enough) · <b>two</b> (2)</li>"
        "<li><b>there</b> (a place) · <b>their</b> (belongs to them) · <b>they're</b> (they are)</li>"
        "<li><b>your</b> (belongs to you) · <b>you're</b> (you are) · <b>its</b> (belongs to it) · <b>it's</b> (it is)</li>"
        "<li><b>than</b> (comparing) · <b>then</b> (next, at that time) · <b>lose</b> (not win) · <b>loose</b> (not tight)</li></ul>"
        "<p>Test a contraction by saying the two words: <i>They're going</i> = <i>They are going</i>. If it makes sense, use the apostrophe.</p>",
        [("____ dog is barking. (their / they're)", ["They are dog? No.", "The dog belongs to them."], "Their"),
         ("This puzzle is harder ____ that one.", ["Comparing two puzzles."], "than")],
        ["Writing <i>it's</i> for ownership: <i>The dog wagged it's tail</i> should be <i>its</i>.", "Using <i>then</i> to compare: <i>bigger then</i> should be <i>bigger than</i>.",
         "Using <i>to</i> for too much: <i>to hot</i> should be <i>too hot</i>."])
    faq = [("How do I remember there, their and they're?", "There has 'here' in it (a place). Their has 'heir' (someone who owns). They're is short for they are."),
           ("When do I use its or it's?", "It's always means it is or it has. Its shows ownership, like his or her (no apostrophe)."),
           ("What is the difference between lose and loose?", "Lose means to not win or to misplace. Loose means not tight.")]
    return dict(code="L.4.1g", std="Correctly use frequently confused words (e.g., to, too, two; there, their).", title="Commonly Confused Words", short="Confused words",
                meta="Free Grade 4 commonly confused words worksheets: to, too, two; there, their, they're; your, you're; its, it's; than, then. 100 questions with answers (Common Core L.4.1g).",
                kb="Sound-alike words have different meanings", ks="there (place), their (owns), they're (they are). its (owns), it's (it is).",
                body=body, faq=faq, sets=sets)


UNITS = [("relative-pronouns-and-adverbs", 1, u_relative), ("progressive-verb-tenses", 2, u_progressive), ("modal-auxiliaries", 3, u_modals),
         ("order-of-adjectives", 4, u_adj_order), ("prepositional-phrases", 5, u_prepositions), ("fragments-and-run-ons", 6, u_fragments),
         ("commonly-confused-words", 7, u_confused)]
