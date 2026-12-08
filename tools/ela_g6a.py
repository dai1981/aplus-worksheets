# -*- coding: utf-8 -*-
"""US ELA Grade 6 – Language units (L.6.1, L.6.2, L.6.3, L.6.4, L.6.5). All sentences written for this site."""
from ela_common import item, item_cs, lesson, q, u, cap

PAS = "<span class='pas'>%s</span>"

# ------------------------------------------------------------ pronoun case (L.6.1a)
SUBJ = {"I": "me", "he": "him", "she": "her", "we": "us", "they": "them"}
OBJ = {v: k for k, v in SUBJ.items()}
S_FR = ["%s and ____ built the model volcano for the science fair.", "%s and ____ were the last ones to leave the gym.",
        "%s and ____ will present the report on Friday.", "%s and ____ found a lost wallet on the bus.", "%s and ____ won the spelling bee as a team.",
        "%s and ____ are going to the museum after school.", "%s and ____ painted the mural in the hallway."]
O_FR = ["The coach gave %s and ____ new jerseys.", "Ms. Ortiz asked %s and ____ to hand out the papers.", "Grandma made muffins for %s and ____.",
        "The dog followed %s and ____ all the way home.", "The principal thanked %s and ____ for their help.", "Keep this secret between %s and ____.",
        "The new student sat next to %s and ____ at lunch."]
POSS = [("The blue backpack is ____.", "mine", ["me", "my", "I"]), ("Is this jacket ____ or Leo’s?", "yours", ["you", "your", "you’re"]),
        ("The dog wagged ____ tail.", "its", ["it’s", "it", "its’"]), ("That idea was ____, not mine.", "hers", ["her", "her’s", "she"]),
        ("The twins said the bikes were ____.", "theirs", ["their", "them", "they’re"]), ("The victory was ____ after a long season.", "ours", ["our", "us", "we"]),
        ("____ coat is on the floor?", "Whose", ["Who’s", "Who", "Whom"]), ("____ going to the game tonight?", "Who’s", ["Whose", "Whom", "Who"]),
        ("Mia lost ____ library card.", "her", ["hers", "she", "her’s"]), ("The team lifted ____ trophy.", "its", ["it’s", "their’s", "it"]),
        ("____ bringing the snacks?", "Who’s", ["Whose", "Whom", "Who’re"]), ("The fault was ____, so he apologized.", "his", ["him", "his’", "he"]),
        ("Those muddy boots are ____.", "theirs", ["their’s", "there", "them"]), ("The final decision is ____ to make, Dad.", "yours", ["your", "your’s", "you"]),
        ("____ phone keeps ringing?", "Whose", ["Who’s", "Who", "Whom"])]
CMP = [("Sara is taller than ____.", "I", ["me", "myself", "mine"], "taller than I (am)"), ("Nobody runs faster than ____.", "he", ["him", "himself", "his"], "faster than he (does)"),
       ("My brother reads more than ____.", "I", ["me", "myself", "mine"], "more than I (do)"), ("They finished sooner than ____.", "we", ["us", "ourselves", "our"], "sooner than we (did)"),
       ("Ana is as funny as ____.", "she", ["her", "herself", "hers"], "as funny as she (is)"), ("Our team practiced harder than ____.", "they", ["them", "themselves", "their"], "harder than they (did)")]


def u_pronoun_case(U, P):
    R = U.R

    def m_subj():
        p = R.choice(sorted(SUBJ))
        s_ = R.choice(S_FR) % P.next()[0]
        wr = [SUBJ[p], R.choice([x for x in SUBJ.values() if x != SUBJ[p]]), "myself" if p != "I" else "mine"]
        return item("Which pronoun completes the sentence?<br>%s" % q(s_), p, wr,
                    "The pronoun is part of the <b>subject</b>, so use the subject form <b>%s</b>. Test it alone without the other name." % p)

    def m_obj():
        p = R.choice(sorted(OBJ))
        fr = R.choice(O_FR)
        n = P.next()[0]
        s_ = fr % n
        return item("Which pronoun completes the sentence?<br>%s" % q(s_), p, [OBJ[p], R.choice([x for x in OBJ.values() if x != OBJ[p]]), "myself" if p != "me" else "mine"],
                    "The pronoun comes after a verb or a preposition, so use the object form <b>%s</b>. Take out the other name and test it." % p)

    def m_which():
        n = P.next()[0]
        if R.random() < 0.5:
            fr = R.choice(S_FR)
            good = (fr % n).replace("____", "I")
            bad = [(fr % n).replace("____", "me"), (fr % n).replace("%s and ____" % n, "Me and %s" % n), (fr % n).replace("____", "myself")]
            e = "Use <b>I</b> in the subject, and put yourself last: <i>%s and I</i>." % n
        else:
            fr = R.choice(O_FR)
            good = (fr % n).replace("____", "me")
            bad = [(fr % n).replace("____", "I"), (fr % n).replace("____", "myself"), (fr % n).replace("%s and ____" % n, "I and %s" % n)]
            e = "After a verb or preposition, use <b>me</b>: <i>%s and me</i>." % n
        return item("Which sentence uses pronouns correctly?", good, bad, e)

    def m_poss():
        s_, a, wr = R.choice(POSS)
        return item("Which word completes the sentence?<br>%s" % q(s_), a, wr,
                    "<b>%s</b> is correct. Possessive pronouns (its, hers, yours, theirs, whose) never use an apostrophe; <i>it’s</i> and <i>who’s</i> mean <i>it is</i> and <i>who is</i>." % a)

    def m_cmp():
        s_, a, wr, why = R.choice(CMP)
        return item("Which pronoun is correct in formal writing?<br>%s" % q(s_), a, wr, "Finish the comparison: <i>%s</i>." % why)

    sets = U.sets([
        ("Subject pronouns", [(m_subj, 20)]),
        ("Object pronouns", [(m_obj, 20)]),
        ("Which sentence is correct?", [(m_which, 20)]),
        ("Possessive pronouns", [(m_poss, 14), (m_cmp, 6)]),
        ("Mixed practice", [(m_subj, 7), (m_obj, 7), (m_which, 6)]),
    ])
    body = lesson(
        "<p>Pronouns change form depending on their job in the sentence. This is called <b>case</b>.</p>"
        "<ul><li><b>Subject</b> case (does the action): I, he, she, we, they, who</li>"
        "<li><b>Object</b> case (receives the action or follows a preposition): me, him, her, us, them, whom</li>"
        "<li><b>Possessive</b> case (shows ownership): my/mine, his, her/hers, its, our/ours, their/theirs, whose</li></ul>"
        "<p><b>Test:</b> remove the other person. <i>Liam and (I/me) went.</i> → <i>I went.</i> So: <i>Liam and I went.</i></p>",
        [("The coach gave Ava and (I / me) the ball.", ["Remove Ava: The coach gave me the ball."], "me"),
         ("(Him / He) and Rosa won.", ["Remove Rosa: He won."], "He")],
        ["Using I after a preposition: between you and I. It should be between you and me.", "Writing it’s or who’s for possession. Use its and whose.",
         "Using myself instead of I or me: Ben and myself went."])
    faq = [("When do I use I and when do I use me?", "Use I as a subject (who does the action) and me as an object (after a verb or a preposition). Remove the other name to test."),
           ("Is it “between you and I” or “between you and me”?", "Between you and me. Between is a preposition, so it takes the object form."),
           ("Do possessive pronouns have apostrophes?", "No. Its, hers, yours, ours, theirs and whose never have apostrophes.")]
    return dict(code="L.6.1a", std="Ensure that pronouns are in the proper case (subjective, objective, possessive).", title="Pronoun Case: I or Me?", short="Pronoun case",
                meta="Free Grade 6 pronoun case worksheets: subject, object and possessive pronouns, I or me, its or it’s. 100 questions with answers (Common Core L.6.1a).",
                kb="Subject I, object me, possessive mine", ks="Use the subject form when the pronoun does the action and the object form after a verb or preposition.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ intensive pronouns (L.6.1b)
INT = {"I": "myself", "you": "yourself", "he": "himself", "she": "herself", "it": "itself", "we": "ourselves", "they": "themselves"}
INT_ACT = ["baked the cake", "fixed the broken fence", "wrote the whole play", "built the treehouse", "painted the mural", "planned the trip",
           "sewed the costume", "repaired the bike chain", "designed the poster", "cooked the whole dinner"]
REFL_ACT = ["taught ____ to juggle", "made ____ a sandwich", "hurt ____ on the trampoline", "reminded ____ to bring a pencil",
            "bought ____ a new notebook", "introduced ____ to the new neighbor", "challenged ____ to read twenty books", "pushed ____ to finish the race"]


def u_intensive(U, P):
    R = U.R

    def subj():
        k = R.randint(0, 3)
        if k == 0:
            n, he, _ = P.next()
            return n, "herself" if he == "she" else "himself"
        if k == 1:
            return "I", "myself"
        if k == 2:
            return "We", "ourselves"
        return R.choice(["The students", "My parents", "The twins", "The players"]), "themselves"

    def m_kind():
        s, r = subj()
        if R.random() < 0.5:
            act = R.choice(INT_ACT)
            sent_ = R.choice(["%s %s %s." % (s, r, act), "%s %s %s." % (s, act, r)])
            ans = "intensive (it adds emphasis)"
            e = "If you remove <b>%s</b>, the sentence still makes sense. It only adds emphasis, so it is intensive." % r
        else:
            act = R.choice(REFL_ACT).replace("____", r)
            sent_ = "%s %s." % (s, act)
            ans = "reflexive (the action goes back to the subject)"
            e = "<b>%s</b> receives the action, and the sentence needs it, so it is reflexive." % r
        return item("Is the pronoun <b>%s</b> intensive or reflexive?<br>%s" % (r, q(sent_)), ans,
                    [x for x in ("intensive (it adds emphasis)", "reflexive (the action goes back to the subject)") if x != ans] + ["possessive", "a subject pronoun"], e)

    def m_fill():
        s, r = subj()
        act = R.choice(INT_ACT)
        bad = {"himself": ["hisself", "themself", "herself"], "herself": ["himself", "itself", "hisself"], "myself": ["meself", "himself", "ourself"],
               "ourselves": ["ourself", "ourselfs", "themselves"], "themselves": ["theirselves", "themself", "himself"]}[r]
        return item("Which intensive pronoun completes the sentence?<br>%s" % q("%s ____ %s." % (s, act)), r, bad, "<b>%s</b> matches <b>%s</b> and adds emphasis." % (r, s))

    def m_misuse():
        n = P.next()[0]
        frames = [("%s and ____ went to the library." % n, "I", "myself"), ("Please send the forms to ____.", "me", "myself"),
                  ("The coach picked %s and ____ as captains." % n, "me", "myself"), ("____ and %s made the poster." % n, "I", "Myself"),
                  ("Call Dad or ____ if you need a ride.", "me", "myself")]
        s_, a, bad = R.choice(frames)
        wr = [bad, "yourself" if a == "me" else "Me", "mine" if a == "me" else "Mine"]
        return item_cs("Which word is correct?<br>%s" % q(s_), a, wr,
                       "Do not use <i>myself</i> in place of I or me. A -self pronoun needs a subject (I) earlier in the sentence to point back to.")

    def m_remove():
        s, r = subj()
        act = R.choice(INT_ACT)
        full = "%s %s %s." % (s, r, act)
        good = "%s %s." % (s, act)
        wr = ["%s %s." % (r.capitalize(), act), "%s %s %s." % (s, act, r[:-4] if r.endswith("self") else r), "%s %s." % (s, r)]
        return item("Remove the intensive pronoun. Which sentence is left?<br>%s" % q(full), good, wr,
                    "An intensive pronoun can be removed and the sentence still makes sense: <i>%s</i>" % good)

    sets = U.sets([
        ("Intensive or reflexive?", [(m_kind, 20)]),
        ("Complete the sentence", [(m_fill, 20)]),
        ("Remove the emphasis", [(m_remove, 20)]),
        ("Myself or me?", [(m_misuse, 10), (m_fill, 10)]),
        ("Mixed practice", [(m_kind, 10), (m_remove, 5), (m_misuse, 5)]),
    ])
    body = lesson(
        "<p>Pronouns ending in <b>-self</b> or <b>-selves</b> have two uses.</p>"
        "<ul><li><b>Reflexive</b>: the action goes back to the subject, and the sentence needs it. <i>Mia taught <b>herself</b> to juggle.</i></li>"
        "<li><b>Intensive</b>: it only adds emphasis. You can remove it. <i>Mia <b>herself</b> baked the cake.</i> → <i>Mia baked the cake.</i></li></ul>",
        [("The players themselves cleaned the field.", ["Remove themselves: The players cleaned the field.", "Still makes sense."], "intensive"),
         ("Leo hurt himself.", ["Remove himself: Leo hurt. (incomplete)"], "reflexive")],
        ["Using myself instead of I or me: Send it to myself.", "Writing hisself or theirselves."])
    faq = [("What is an intensive pronoun?", "A -self pronoun that emphasizes a noun or pronoun: I myself saw it. It can be removed."),
           ("How is it different from a reflexive pronoun?", "A reflexive pronoun is needed in the sentence because the action goes back to the subject."),
           ("Can I say “Myself and Sam went”?", "No. Use Sam and I went.")]
    return dict(code="L.6.1b", std="Use intensive pronouns (e.g., myself, ourselves).", title="Intensive Pronouns", short="Intensive pronouns",
                meta="Free Grade 6 intensive pronoun worksheets: intensive vs. reflexive pronouns, and myself or me. 100 questions with answers (Common Core L.6.1b).",
                kb="She herself baked the cake", ks="An intensive pronoun adds emphasis and can be removed. A reflexive pronoun is needed.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ pronoun shifts and vague pronouns (L.6.1c, d)
SHIFT = [("When a student forgets homework, ____ should tell the teacher.", "he or she", ["it", "you", "we"], "number",
          "A student is singular, so formal writing uses he or she (many style guides now also accept they)."),
         ("If you practice every day, ____ will improve quickly.", "you", ["one", "they", "we"], "person", "The sentence starts with you, so keep you."),
         ("Each of the girls brought ____ own lunch.", "her", ["their", "your", "our"], "number", "Each is singular, and the girls are female, so use her."),
         ("Every boy on the team signed ____ name.", "his", ["their", "your", "our"], "number", "Every boy is singular, so use his."),
         ("When we visited the zoo, ____ saw a baby giraffe.", "we", ["you", "they", "one"], "person", "Keep the same person: we … we."),
         ("If a person wants to learn, ____ should ask questions.", "he or she", ["you", "we", "they all"], "person", "Stay in the third person: a person … he or she."),
         ("The dogs wagged ____ tails.", "their", ["its", "his", "your"], "number", "Dogs is plural, so use their."),
         ("Neither Maya nor Sofia finished ____ project.", "her", ["their", "your", "its"], "number", "With neither … nor and two singular nouns, use the singular her."),
         ("Students should bring ____ calculators.", "their", ["his", "your", "its"], "number", "Students is plural, so use their."),
         ("The club held ____ first meeting on Monday.", "its", ["their", "it’s", "his"], "number", "The club is one group, so use its."),
         ("I love hiking because ____ can see so far from the top.", "I", ["you", "they", "one"], "person", "The sentence is about I, so keep I."),
         ("Everyone on the girls’ team brought ____ water bottle.", "her", ["their", "your", "our"], "number", "Everyone is singular, and the team is girls, so use her."),
         ("When people recycle, ____ help the planet.", "they", ["you", "we", "he"], "person", "People is third person plural, so use they."),
         ("The flock of geese changed ____ direction.", "its", ["their", "it’s", "his"], "number", "The flock is one group acting together, so use its."),
         ("My sister and I packed ____ bags.", "our", ["their", "my", "your"], "number", "My sister and I equals we, so use our."),
         ("If students study hard, ____ will do well.", "they", ["you", "we", "he"], "person", "Keep the third person: students … they."),
         ("One of the boys forgot ____ jacket.", "his", ["their", "your", "our"], "number", "One is singular, and the group is boys, so use his."),
         ("When I ride my bike, ____ always wear a helmet.", "I", ["you", "we", "they"], "person", "The sentence is about I, so keep I."),
         ("Each tree dropped ____ leaves in the fall.", "its", ["their", "it’s", "his"], "number", "Each tree is singular, so use its."),
         ("The players thanked ____ coach.", "their", ["his", "its", "your"], "number", "Players is plural, so use their."),
         ("If a driver is tired, ____ should pull over.", "he or she", ["you", "we", "they all"], "person", "Stay in the third person: a driver … he or she."),
         ("Our class planted a garden, and ____ watered it every day.", "we", ["you", "they", "one"], "person", "Our class means we, so keep we."),
         ("Both of the girls finished ____ essays early.", "their", ["her", "his", "its"], "number", "Both is plural, so use their."),
         ("Somebody on the boys’ team left ____ cleats in the gym.", "his", ["their", "your", "our"], "number", "Somebody is singular, and the team is boys, so use his.")]
VAGUE = [("Mia told Ava that she won the prize.", "It is not clear who won: Mia or Ava.", "Mia told Ava, “You won the prize.”"),
         ("When Leo put the book on the shelf, it fell.", "It could mean the book or the shelf.", "When Leo put the book on the shelf, the book fell."),
         ("Dad told Sam that his bike had a flat tire.", "His could mean Dad’s or Sam’s.", "Dad told Sam, “Your bike has a flat tire.”"),
         ("They say it will snow tomorrow.", "They does not name anyone.", "The weather forecast says it will snow tomorrow."),
         ("The cat chased the mouse until it was tired.", "It could mean the cat or the mouse.", "The cat chased the mouse until the cat was tired."),
         ("Nora called Kim after she got home.", "She could mean Nora or Kim.", "After Nora got home, she called Kim."),
         ("The teacher talked with the principal about her plan.", "Her could mean the teacher’s or the principal’s.", "The teacher talked with the principal about the teacher’s plan."),
         ("I took the lid off the jar and washed it.", "It could mean the lid or the jar.", "I took the lid off the jar and washed the jar."),
         ("Ben gave Omar his notebook.", "His could mean Ben’s or Omar’s.", "Ben gave Omar Ben’s own notebook."),
         ("At the store, they told us the sale was over.", "They does not name anyone.", "At the store, the cashier told us the sale was over."),
         ("When the car hit the pole, it was badly damaged.", "It could mean the car or the pole.", "When the car hit the pole, the car was badly damaged."),
         ("Grandma told Mom that her garden needed water.", "Her could mean Grandma’s or Mom’s.", "Grandma told Mom, “My garden needs water.”"),
         ("The bird dropped the worm because it was too heavy.", "It could mean the bird or the worm.", "The bird dropped the worm because the worm was too heavy."),
         ("In the article, it says sharks are older than trees.", "It does not name anyone.", "The article says sharks are older than trees."),
         ("Jada asked Rosa if she could borrow a pencil.", "She could mean Jada or Rosa.", "Jada asked Rosa, “Can I borrow a pencil?”"),
         ("Put the plate on the table and clean it.", "It could mean the plate or the table.", "Put the plate on the table and clean the table."),
         ("When Max met Leo, he was nervous.", "He could mean Max or Leo.", "Max was nervous when he met Leo."),
         ("The dog barked at the mail carrier until she left.", "She could mean the dog or the mail carrier.", "The dog barked at the mail carrier until the mail carrier left."),
         ("On the news, they said the road was closed.", "They does not name anyone.", "The news reporter said the road was closed."),
         ("Emma took the cake out of the box and threw it away.", "It could mean the cake or the box.", "Emma took the cake out of the box and threw the box away."),
         ("Coach Diaz told Sam that he needed to practice more.", "He could mean Coach Diaz or Sam.", "Coach Diaz told Sam, “You need to practice more.”"),
         ("The squirrel took the nut from the bird’s feeder and ate it.", "It could mean the nut or the feeder.", "The squirrel took the nut from the bird’s feeder and ate the nut."),
         ("Ava and Lily talked about her new puppy.", "Her could mean Ava’s or Lily’s.", "Ava and Lily talked about Lily’s new puppy."),
         ("When the glass hit the plate, it broke.", "It could mean the glass or the plate.", "When the glass hit the plate, the glass broke.")]


def u_shifts(U, P):
    R = U.R

    def m_shift():
        s_, a, wr, kind, e = R.choice(SHIFT)
        return item("Which pronoun keeps the sentence consistent?<br>%s" % q(s_), a, wr, e)

    def m_kind():
        s_, a, wr, kind, e = R.choice(SHIFT)
        bad = s_.replace("____", wr[0])
        ans = "a shift in number (singular / plural)" if kind == "number" else "a shift in person (I / you / he)"
        return item("What is wrong with the pronoun in this sentence?<br>%s" % q(bad), ans,
                    [x for x in ("a shift in number (singular / plural)", "a shift in person (I / you / he)") if x != ans] + ["a spelling mistake", "nothing is wrong"],
                    "%s The fix: <i>%s</i>" % (e, s_.replace("____", a)))

    def m_vague():
        s_, why, fix = R.choice(VAGUE)
        wr = sorted({x[1] for x in VAGUE if x[1] != why})
        wr = R.sample(wr, 3)
        return item("Why is the pronoun in this sentence unclear?<br>%s" % q(s_), why, wr, "A pronoun must clearly point to one noun. %s" % why)

    def m_fix():
        s_, why, fix = R.choice(VAGUE)
        o = R.sample([x for x in VAGUE if x[0] != s_], 2)
        wr = [s_, o[0][0], o[1][0]]
        return item("Which sentence fixes the unclear pronoun?<br>%s" % q(s_), fix, wr, "%s The fixed sentence names the noun." % why)

    def m_clear():
        k = R.randint(0, 1)
        if k == 0:
            s_, why, fix = R.choice(VAGUE)
            good = fix
            wr = [x[0] for x in R.sample([x for x in VAGUE if x[0] != s_], 3)]
            return item("Which sentence is the <b>clearest</b>?", good, wr, "In the other sentences, a pronoun could mean two different things.")
        s_, a, wr, kind, e = R.choice(SHIFT)
        return item("Which sentence is written correctly?", s_.replace("____", a), [s_.replace("____", x) for x in wr], e)

    sets = U.sets([
        ("Keep pronouns consistent", [(m_shift, 12), (m_kind, 8)]),
        ("Number or person?", [(m_kind, 12), (m_shift, 8)]),
        ("Unclear pronouns", [(m_vague, 14), (m_fix, 6)]),
        ("Fix the sentence", [(m_fix, 14), (m_clear, 6)]),
        ("Mixed practice", [(m_clear, 12), (m_vague, 8)]),
    ])
    body = lesson(
        "<p>Pronouns must agree with the nouns they replace (their <b>antecedents</b>).</p>"
        "<ul><li><b>Number</b>: singular with singular, plural with plural. <i>Each girl brought <b>her</b> lunch.</i></li>"
        "<li><b>Person</b>: do not switch from <i>we</i> or <i>a person</i> to <i>you</i>. <i>When we visited, <b>we</b> saw …</i></li>"
        "<li><b>Clear</b>: a pronoun must point to one noun only. <i>Mia told Ava that she won</i> is unclear: who won?</li></ul>",
        [("Every boy signed ____ name.", ["Every boy is singular."], "his"),
         ("When Leo put the book on the shelf, it fell.", ["It could be the book or the shelf.", "Name the noun."], "…the book fell.")],
        ["Switching to you in the middle of a sentence about we or a person.", "Using it or they without a clear noun.", "Using their with each, every or everyone in formal tests."])
    faq = [("What is a pronoun shift?", "A change in number (singular/plural) or person (I/you/he) that does not match the antecedent."),
           ("What is a vague pronoun?", "A pronoun that could refer to more than one noun, or to no noun at all, like “they say …”."),
           ("How do I fix a vague pronoun?", "Replace the pronoun with the noun it means, or reword the sentence.")]
    return dict(code="L.6.1c, L.6.1d", std="Recognize and correct inappropriate shifts in pronoun number and person. Recognize and correct vague pronouns (i.e., ones with unclear or ambiguous antecedents).",
                title="Pronoun Shifts and Vague Pronouns", short="Pronoun shifts",
                meta="Free Grade 6 worksheets on pronoun shifts in number and person and on vague pronouns with unclear antecedents. 100 questions with answers (Common Core L.6.1c, L.6.1d).",
                kb="Each girl brought her lunch", ks="A pronoun must match its noun in number and person and point to only one noun.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ commas, parentheses and dashes (L.6.2a)
NONR = [("My aunt", "a nurse in Denver", "is visiting us this weekend"), ("Mount Everest", "the tallest mountain on Earth", "is in the Himalayas"),
        ("Our dog", "a shaggy old terrier", "sleeps all day"), ("The museum", "which opened last year", "has a dinosaur room"),
        ("Mr. Patel", "our science teacher", "keeps a snake in class"), ("The Nile", "the longest river in Africa", "flows north"),
        ("My sister", "who loves soccer", "practices every morning"), ("The library", "a brick building on Main Street", "is closed on Sundays"),
        ("Jupiter", "the largest planet", "has dozens of moons"), ("Grandpa’s truck", "a rusty red pickup", "still runs well"),
        ("The play", "which lasted two hours", "ended with a song"), ("Coach Kim", "a former Olympic swimmer", "runs our practices"),
        ("Our town", "a small place by the lake", "has one stoplight"), ("The cheetah", "the fastest land animal", "can sprint about 70 miles per hour"),
        ("My best friend", "who just moved here", "lives on my street"), ("The bake sale", "which raised $300", "was a success"), ("Our principal", "a tall woman with a loud laugh", "greets us every morning"),
        ("The Amazon", "the largest rainforest on Earth", "is home to millions of species"), ("My cousin", "who is a great cook", "made dinner for us"),
        ("The bus", "which was twenty minutes late", "finally pulled up"), ("Sir Isaac Newton", "a famous scientist", "studied gravity"),
        ("The park", "my favorite place to read", "has a duck pond"), ("Saturn", "the planet with bright rings", "is very far away"),
        ("Our neighbor", "an artist who paints murals", "lent us her ladder"), ("The tornado", "which formed very quickly", "damaged three barns"),
        ("Dr. Lee", "the town’s only vet", "saved our cat"), ("The Pacific Ocean", "the deepest ocean", "covers about a third of Earth"),
        ("My grandmother", "who grew up on a farm", "taught me to plant tomatoes"), ("The concert", "which sold out in an hour", "starts at seven"),
        ("Pluto", "a dwarf planet", "orbits beyond Neptune"), ("The new gym", "a huge room with bright lights", "opened last week"),
        ("Our class pet", "a hamster named Peanut", "escaped twice this year")]


def u_nonrestrictive(U, P):
    R = U.R

    def m_commas():
        a, b, c = R.choice(NONR)
        good = "%s, %s, %s." % (a, b, c)
        wr = ["%s %s %s." % (a, b, c), "%s, %s %s." % (a, b, c), "%s %s, %s." % (a, b, c)]
        return item_cs("Which sentence uses commas correctly?", good, wr, "Put commas on <b>both</b> sides of the extra information: <i>, %s,</i>" % b)

    def m_paren():
        a, b, c = R.choice(NONR)
        good = "%s (%s) %s." % (a, b, c)
        wr = ["%s (%s %s." % (a, b, c), "%s %s) %s." % (a, b, c), "%s (%s), %s." % (a, b, c)]
        return item_cs("Which sentence uses parentheses correctly?", good, wr, "Parentheses go around the extra information, like a quiet side comment.")

    def m_dash():
        a, b, c = R.choice(NONR)
        good = "%s—%s—%s." % (a, b, c)
        wr = ["%s—%s %s." % (a, b, c), "%s %s—%s." % (a, b, c), "%s-%s %s." % (a, b, c)]
        return item_cs("Which sentence uses dashes correctly?", good, wr, "Dashes go on both sides of the extra information to make it stand out.")

    def m_extra():
        a, b, c = R.choice(NONR)
        full = "%s, %s, %s." % (a, b, c)
        wr = [a, c, R.choice([x[1] for x in NONR if x[1] != b])]
        return item("Which part is the <b>extra information</b> (the part you could remove)?<br>%s" % q(full), b, wr,
                    "Remove it and the sentence still works: <i>%s %s.</i>" % (a, c))

    def m_which_mark():
        k = R.randint(0, 2)
        ans = ["commas", "parentheses", "dashes"][k]
        purpose = ["to set off extra information in a normal way", "to add a quiet side comment the reader could skip",
                   "to add extra information with strong emphasis"][k]
        return item("Which marks would a writer most likely use %s?" % purpose, ans, [x for x in ("commas", "parentheses", "dashes", "quotation marks") if x != ans],
                    "Commas are neutral, parentheses make information quieter, and dashes make it louder.")

    sets = U.sets([
        ("Commas around extra information", [(m_commas, 14), (m_extra, 6)]),
        ("Parentheses", [(m_paren, 18), (m_which_mark, 2)]),
        ("Dashes", [(m_dash, 19), (m_which_mark, 1)]),
        ("Find the extra information", [(m_extra, 20)]),
        ("Mixed practice", [(m_commas, 7), (m_paren, 7), (m_dash, 6)]),
    ])
    body = lesson(
        "<p>A <b>nonrestrictive element</b> is extra information. The sentence still makes sense without it.</p>"
        "<ul><li><b>Commas</b> (neutral): <i>Our dog, a shaggy old terrier, sleeps all day.</i></li>"
        "<li><b>Parentheses</b> (a quiet side comment): <i>Our dog (a shaggy old terrier) sleeps all day.</i></li>"
        "<li><b>Dashes</b> (strong emphasis): <i>Our dog—a shaggy old terrier—sleeps all day.</i></li></ul>"
        "<p>Always use a mark on <b>both</b> sides of the extra information.</p>",
        [("Jupiter the largest planet has dozens of moons.", ["Extra information: the largest planet.", "Commas on both sides."], "Jupiter, the largest planet, has dozens of moons."),
         ("Which mark adds the most emphasis?", ["Dashes stand out."], "dashes")],
        ["Putting a comma on only one side of the extra information.", "Using a short hyphen (-) instead of a dash (—).",
         "Setting off information that the sentence needs."])
    faq = [("What is a nonrestrictive element?", "Extra information that can be removed without changing the main meaning of the sentence."),
           ("When should I use dashes instead of commas?", "Use dashes when you want the extra information to stand out."),
           ("Is a dash the same as a hyphen?", "No. A hyphen (-) joins words like well-known. A dash (—) is longer and sets off information.")]
    return dict(code="L.6.2a", std="Use punctuation (commas, parentheses, dashes) to set off nonrestrictive/parenthetical elements.",
                title="Commas, Parentheses and Dashes", short="Commas, parentheses and dashes",
                meta="Free Grade 6 punctuation worksheets: commas, parentheses and dashes around extra information. 100 questions with answers (Common Core L.6.2a).",
                kb="Our dog—a terrier—sleeps all day", ks="Set off extra information with commas, parentheses or dashes on both sides.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ Greek and Latin affixes and roots (L.6.4b)
AFF = [("bene", "good or well", ["benefit", "benevolent", "beneficial"]), ("mal", "bad", ["malfunction", "malnourished", "malicious"]),
       ("circum", "around", ["circumference", "circumnavigate", "circumstance"]), ("contra", "against", ["contradict", "contrast", "contrary"]),
       ("omni", "all", ["omnivore", "omnipresent", "omniscient"]), ("syn / sym", "together", ["synchronize", "symphony", "sympathy"]),
       ("homo", "same", ["homophone", "homogeneous", "homonym"]), ("hetero", "different", ["heterogeneous", "heteronym"]),
       ("hyper", "over or too much", ["hyperactive", "hyperlink", "hypersensitive"]), ("hypo", "under", ["hypothermia", "hypodermic"]),
       ("vor", "eat", ["herbivore", "carnivore", "voracious"]), ("phob", "fear", ["phobia", "claustrophobia", "arachnophobia"]),
       ("path", "feeling", ["sympathy", "empathy", "apathy"]), ("sci", "know", ["science", "conscious", "omniscient"]),
       ("ver", "truth", ["verify", "verdict", "veracity"]), ("mort", "death", ["mortal", "immortal", "mortality"]),
       ("nov", "new", ["novel", "novice", "innovate"]), ("equ", "equal", ["equation", "equator", "equivalent"]),
       ("magn", "great or large", ["magnify", "magnificent", "magnitude"]), ("cap", "head", ["captain", "capital", "decapitate"]),
       ("corp", "body", ["corpse", "corporation", "incorporate"]), ("dent", "tooth", ["dentist", "dental", "indent"]),
       ("fort", "strong", ["fortress", "fortify", "comfort"]), ("jud", "judge", ["judicial", "prejudice", "judgment"]),
       ("liber", "free", ["liberty", "liberate", "liberal"]), ("luc / lum", "light", ["lucid", "luminous", "illuminate"]),
       ("mar", "sea", ["marine", "maritime", "submarine"]), ("sol", "sun", ["solar", "solstice", "parasol"]),
       ("vac", "empty", ["vacant", "vacuum", "evacuate"]), ("viv / vit", "life", ["vivid", "vital", "vitamin", "survive"])]
DEF6 = [("benefit", "something that is good for you"), ("malfunction", "to work badly or fail"), ("circumference", "the distance around a circle"),
        ("contradict", "to say the opposite of"), ("omnivore", "an animal that eats all kinds of food"), ("synchronize", "to make things happen at the same time"),
        ("homophone", "a word that sounds the same as another word"), ("hyperactive", "too active"), ("hypothermia", "a body temperature that is too low"),
        ("carnivore", "an animal that eats meat"), ("claustrophobia", "a fear of small, closed spaces"), ("empathy", "the ability to share someone’s feelings"),
        ("verify", "to show that something is true"), ("immortal", "never dying"), ("novice", "a beginner who is new to something"),
        ("equator", "an imaginary line that divides Earth into equal halves"), ("magnify", "to make something look larger"), ("fortify", "to make something stronger"),
        ("liberate", "to set free"), ("luminous", "giving off light"), ("maritime", "having to do with the sea"), ("solar", "having to do with the sun"),
        ("vacant", "empty"), ("vital", "necessary for life"), ("dental", "having to do with teeth"), ("capital", "the head city of a state or country"),
        ("herbivore", "an animal that eats plants"), ("verdict", "a decision about what is true in a trial"), ("evacuate", "to empty a place by moving people out"),
        ("illuminate", "to light up")]
ROOT_OF = {"benefit": "bene", "malfunction": "mal", "circumference": "circum", "contradict": "contra", "omnivore": "omni", "synchronize": "syn / sym",
           "homophone": "homo", "hyperactive": "hyper", "hypothermia": "hypo", "carnivore": "vor", "claustrophobia": "phob", "empathy": "path",
           "verify": "ver", "immortal": "mort", "novice": "nov", "equator": "equ", "magnify": "magn", "fortify": "fort", "liberate": "liber",
           "luminous": "luc / lum", "maritime": "mar", "solar": "sol", "vacant": "vac", "vital": "viv / vit", "dental": "dent", "capital": "cap",
           "herbivore": "vor", "verdict": "ver", "evacuate": "vac", "illuminate": "luc / lum"}
AFF_D = {a: (m, ws) for a, m, ws in AFF}
CTX6 = [("The <b>malnourished</b> puppy needed food and a vet’s care.", "malnourished", "poorly fed"),
        ("The <b>vacant</b> lot had no buildings and no people.", "vacant", "empty"), ("The firefly’s <b>luminous</b> tail glowed in the dark.", "luminous", "glowing with light"),
        ("She showed <b>empathy</b> by listening and feeling sad with her friend.", "empathy", "sharing another person’s feelings"),
        ("The ship sailed <b>circumnavigating</b> the globe, all the way around.", "circumnavigating", "sailing all the way around"),
        ("The <b>novice</b> skater fell often because she had just started.", "novice", "a beginner"),
        ("The witness could <b>verify</b> the story because he saw it happen.", "verify", "prove true"),
        ("Vitamins are <b>vital</b> for good health.", "vital", "necessary"), ("The <b>magnificent</b> castle was huge and grand.", "magnificent", "great and impressive"),
        ("Bears are <b>omnivores</b>; they eat berries, fish and insects.", "omnivores", "animals that eat all kinds of food"),
        ("The workers began to <b>fortify</b> the wall with steel.", "fortify", "make stronger"), ("Solar panels turn sunlight into electricity.", "solar", "from the sun")]


def u_affixes(U, P):
    R = U.R
    keys = [a for a, m, ws in AFF]

    def m_mean():
        a = R.choice(keys)
        m = AFF_D[a][0]
        wr = R.sample([AFF_D[x][0] for x in keys if AFF_D[x][0] != m], 3)
        return item("What does the Greek or Latin root <b>%s</b> mean?" % a, m, wr, "<b>%s</b> means %s, as in %s." % (a, m, ", ".join(AFF_D[a][1])))

    def m_word():
        a = R.choice(keys)
        w = R.choice(AFF_D[a][1])
        wr = [R.choice(AFF_D[x][1]) for x in R.sample([x for x in keys if x != a and not any(w2 == w for w2 in AFF_D[x][1])], 3)]
        return item("Which word contains the root <b>%s</b> (%s)?" % (a, AFF_D[a][0]), w, wr, "<b>%s</b> contains <b>%s</b>." % (w, a))

    def m_def():
        w, d = R.choice(DEF6)
        r = ROOT_OF[w]
        wr = R.sample([x[1] for x in DEF6 if x[1] != d and ROOT_OF[x[0]] != r], 3)
        return item("Use the root to find the meaning of <b>%s</b>." % w, d, wr, "<b>%s</b> contains <b>%s</b> (%s): %s." % (w, r, AFF_D[r][0], d))

    def m_root():
        w, d = R.choice(DEF6)
        r = ROOT_OF[w]
        wr = R.sample([x for x in keys if x != r], 3)
        return item("Which root helps you understand <b>%s</b> (%s)?" % (w, d), r, wr, "<b>%s</b> means %s." % (r, AFF_D[r][0]))

    def m_ctx():
        s_, w, m = R.choice(CTX6)
        wr = R.sample([x[2] for x in CTX6 if x[2] != m], 3)
        return item("Use the root and the context. What does <b>%s</b> mean?<br>%s" % (w, q(s_)), m, wr, "The root and the clues show that <b>%s</b> means “%s.”" % (w, m))

    sets = U.sets([
        ("What does the root mean?", [(m_mean, 20)]),
        ("Find the word with the root", [(m_word, 20)]),
        ("Which root is it?", [(m_root, 20)]),
        ("Use the root to find the meaning", [(m_def, 20)]),
        ("Roots in context", [(m_ctx, 12), (m_mean, 8)]),
    ])
    body = lesson(
        "<p>Many English words are built from <b>Greek and Latin</b> parts. If you know the part, you can figure out the word.</p>"
        "<ul><li><b>bene</b> = good: benefit</li><li><b>mal</b> = bad: malfunction</li><li><b>circum</b> = around: circumference</li>"
        "<li><b>omni</b> = all, <b>vor</b> = eat: omnivore</li><li><b>vac</b> = empty: vacant, evacuate</li><li><b>luc / lum</b> = light: luminous</li></ul>",
        [("What does hypothermia mean?", ["hypo = under", "therm = heat", "a body temperature under normal"], "a body temperature that is too low"),
         ("Which root is in verdict?", ["ver = truth", "dict = say"], "ver")],
        ["Finding a root by accident: the mar in market does not mean sea.", "Ignoring the context. Always check the meaning in the sentence."])
    faq = [("Why learn Greek and Latin roots?", "One root can unlock many words. Knowing vor (eat) helps with herbivore, carnivore and omnivore."),
           ("What is an affix?", "A word part added to a root: a prefix at the start or a suffix at the end."),
           ("Does every word with these letters use the root?", "No. Check the meaning: the cap in capture means take, not head.")]
    return dict(code="L.6.4b", std="Use common, grade-appropriate Greek or Latin affixes and roots as clues to the meaning of a word (e.g., audience, auditory, audible).",
                title="Greek and Latin Affixes and Roots", short="Greek and Latin affixes",
                meta="Free Grade 6 Greek and Latin roots worksheets: bene, mal, circum, omni, vor, vac, luc and more. 100 questions with answers (Common Core L.6.4b).",
                kb="omni (all) + vor (eat) = omnivore", ks="Greek and Latin roots are clues to the meaning of many English words.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ personification and figurative language (L.6.5a, RL.6.4)
FIG = {"personification": ["The wind whispered secrets through the trees.", "The old car coughed and groaned up the hill.", "The sun smiled down on the picnic.",
                           "My alarm clock screamed at six o’clock.", "The leaves danced across the parking lot.", "The stars winked at us from the dark sky.",
                           "The waves reached for our sandcastle.", "The hungry fire swallowed the logs.", "The thunder grumbled in the distance.", "The flowers nodded in the breeze.",
                           "The moon peeked out from behind a cloud.", "The kettle sang on the stove.", "The old oak tree waved its branches at us.",
                           "The rain tapped on the window.", "The traffic light blinked at the empty street.", "The candle shivered in the draft.",
                           "The river rushed to meet the sea.", "Snow blanketed the town.", "The door groaned as it opened.", "The bus sighed at the stop."],
       "simile": ["The lake was as smooth as glass.", "He ran like a rocket down the field.", "Her voice was as soft as a feather.", "The puppy was as playful as a kitten.",
                  "The snow sparkled like diamonds.", "The test was as easy as pie.", "The room was as cold as a freezer.", "She swam like a dolphin.",
                  "His hands were as rough as sandpaper.", "The crowd roared like a lion."],
       "metaphor": ["The classroom was a zoo after the fire drill.", "Time is a thief.", "My little brother is a tornado.", "The road was a ribbon across the hills.",
                    "Her smile was sunshine on a rainy day.", "The library is a treasure chest.", "The moon was a silver coin.", "His words were daggers.",
                    "The field was a sea of green.", "The city is a jungle."],
       "hyperbole": ["I have a million things to do.", "This backpack weighs a ton.", "I told you a thousand times.", "I could sleep for a year.",
                     "The line was a mile long.", "I am so hungry I could eat a horse.", "We waited forever for the bus.", "My feet are killing me.",
                     "His voice could wake the dead.", "This is the best day in the history of the world."],
       "alliteration": ["Seven silly snakes slid south.", "Big bears bounced on blue balloons.", "Pretty purple petals popped open.", "Daring dogs dug deep ditches.",
                        "Fred found four fat frogs.", "Tiny turtles took the train.", "Wild winds whipped the window.", "Greedy geese gobbled green grapes."],
       "onomatopoeia": ["The bacon sizzled in the pan.", "Buzz! The bee flew by my ear.", "The door slammed with a bang.", "The rain went drip, drip, drip.",
                        "The cow mooed in the barn.", "Crash! The plates hit the floor.", "The snake hissed at the mouse.", "The clock went tick-tock all night."]}
PERS_DO = [("wind", "whispered", "made a soft sound"), ("car", "coughed", "made a rough noise"), ("sun", "smiled", "shone brightly"),
           ("alarm clock", "screamed", "rang loudly"), ("leaves", "danced", "moved and swirled"), ("stars", "winked", "twinkled"),
           ("waves", "reached for", "moved toward"), ("fire", "swallowed", "burned up"), ("thunder", "grumbled", "rumbled"), ("flowers", "nodded", "moved up and down"),
           ("moon", "peeked", "appeared partly"), ("kettle", "sang", "whistled"), ("tree", "waved", "swayed"), ("rain", "tapped", "hit lightly"),
           ("traffic light", "blinked", "flashed on and off"), ("candle", "shivered", "flickered"), ("river", "rushed", "flowed fast"),
           ("snow", "blanketed", "covered everything"), ("door", "groaned", "creaked loudly"), ("bus", "sighed", "let out air")]


def u_figurative(U, P):
    R = U.R
    kinds = sorted(FIG)

    def m_kind():
        k = R.choice(kinds)
        s_ = R.choice(FIG[k])
        return item("Which kind of figurative language is used?<br>%s" % q(s_), k, R.sample([x for x in kinds if x != k], 3), FIGE[k])

    def m_pers():
        s_ = R.choice(FIG["personification"])
        wr = [R.choice(FIG[k]) for k in R.sample([x for x in kinds if x != "personification"], 3)]
        return item("Which sentence uses <b>personification</b>?", s_, wr, "Personification gives human actions or feelings to something that is not human: <i>%s</i>" % s_)

    def m_human():
        thing, verb, lit = R.choice(PERS_DO)
        s_ = [x for x in FIG["personification"] if verb in x][0]
        wr = R.sample([x[2] for x in PERS_DO if x[2] != lit], 3)
        return item("In <i>%s</i>, what does <b>%s</b> really describe?" % (s_, verb), lit, wr,
                    "The %s cannot really do this like a person. The writer means it %s." % (thing, lit))

    def m_which():
        k = R.choice(kinds)
        s_ = R.choice(FIG[k])
        wr = [R.choice(FIG[x]) for x in R.sample([x for x in kinds if x != k], 3)]
        return item("Which sentence is an example of <b>%s</b>?" % k, s_, wr, FIGE[k])

    sets = U.sets([
        ("Personification", [(m_pers, 10), (m_human, 10)]),
        ("Name the figure of speech", [(m_kind, 20)]),
        ("Find the example", [(m_which, 20)]),
        ("What does it really mean?", [(m_human, 10), (m_kind, 10)]),
        ("Mixed practice", [(m_kind, 8), (m_which, 8), (m_pers, 4)]),
    ])
    body = lesson(
        "<p><b>Figurative language</b> says something in a creative way that is not meant literally.</p>"
        "<ul><li><b>Personification</b>: a thing acts like a person. <i>The wind whispered.</i></li><li><b>Simile</b>: compares with like or as. <i>as smooth as glass</i></li>"
        "<li><b>Metaphor</b>: says one thing is another. <i>Time is a thief.</i></li><li><b>Hyperbole</b>: a huge exaggeration. <i>a million things to do</i></li>"
        "<li><b>Alliteration</b>: the same first sound. <i>seven silly snakes</i></li><li><b>Onomatopoeia</b>: a sound word. <i>sizzle, buzz</i></li></ul>",
        [("The old car coughed up the hill.", ["A car cannot cough.", "It is given a human action."], "personification"),
         ("The line was a mile long.", ["Not really a mile.", "A big exaggeration."], "hyperbole")],
        ["Calling every comparison a metaphor. If it uses like or as, it is a simile.", "Missing personification because the verb seems normal: the leaves danced."])
    faq = [("What is personification?", "Giving human actions or feelings to animals, objects or ideas: The sun smiled."),
           ("What is the difference between a simile and a metaphor?", "A simile uses like or as. A metaphor says one thing is another."),
           ("Why do writers use figurative language?", "To create pictures in the reader’s mind and show feelings in a vivid way.")]
    return dict(code="L.6.5a, RL.6.4", std="Interpret figures of speech (e.g., personification) in context. Determine the meaning of words and phrases as they are used in a text, including figurative and connotative meanings.",
                title="Personification and Figurative Language", short="Figurative language",
                meta="Free Grade 6 figurative language worksheets: personification, similes, metaphors, hyperbole, alliteration and onomatopoeia. 100 questions with answers (Common Core L.6.5a).",
                kb="The wind whispered through the trees", ks="Personification gives human actions to things. Similes, metaphors and hyperbole compare and exaggerate.",
                body=body, faq=faq, sets=sets)


FIGE = {"personification": "It gives a human action or feeling to something that is not human.", "simile": "It compares two things using like or as.",
        "metaphor": "It says one thing is another thing, without like or as.", "hyperbole": "It is a huge exaggeration that is not meant literally.",
        "alliteration": "Several words start with the same sound.", "onomatopoeia": "It uses a word that sounds like the noise it names."}


# ------------------------------------------------------------ word relationships and analogies (L.6.5b)
REL = {"cause and effect": [("rain", "puddle"), ("heat", "melting"), ("exercise", "sweat"), ("practice", "improvement"), ("germ", "illness"),
                            ("spark", "fire"), ("joke", "laughter"), ("earthquake", "damage"), ("study", "learning"), ("drought", "thirst")],
       "part to whole": [("page", "book"), ("wheel", "bicycle"), ("petal", "flower"), ("finger", "hand"), ("player", "team"), ("chapter", "novel"),
                         ("brick", "wall"), ("key", "keyboard"), ("room", "house"), ("branch", "tree")],
       "item to category": [("oak", "tree"), ("robin", "bird"), ("violin", "instrument"), ("carrot", "vegetable"), ("hammer", "tool"), ("soccer", "sport"),
                            ("ruby", "gem"), ("salmon", "fish"), ("Mars", "planet"), ("sofa", "furniture")],
       "synonyms": [("happy", "glad"), ("huge", "enormous"), ("quick", "rapid"), ("begin", "start"), ("brave", "bold"), ("tired", "weary"),
                    ("smart", "clever"), ("angry", "furious"), ("quiet", "silent"), ("easy", "simple")],
       "antonyms": [("hot", "cold"), ("ancient", "modern"), ("generous", "selfish"), ("victory", "defeat"), ("rough", "smooth"), ("brave", "cowardly"),
                    ("noisy", "silent"), ("accept", "refuse"), ("expand", "shrink"), ("arrive", "depart")],
       "tool to worker": [("scalpel", "surgeon"), ("brush", "painter"), ("hammer", "carpenter"), ("stethoscope", "doctor"), ("wrench", "plumber"),
                          ("oven", "baker"), ("baton", "conductor"), ("camera", "photographer"), ("whistle", "referee"), ("microscope", "scientist")]}


def u_analogies(U, P):
    R = U.R
    rels = sorted(REL)

    def m_rel():
        r = R.choice(rels)
        a, b = R.choice(REL[r])
        return item("What is the relationship between <b>%s</b> and <b>%s</b>?" % (a, b), r, R.sample([x for x in rels if x != r], 3),
                    "<b>%s</b> and <b>%s</b>: %s." % (a, b, r))

    def m_analogy():
        r = R.choice(rels)
        (a, b), (c, d) = R.sample(REL[r], 2)
        others = [R.choice(REL[x])[1] for x in R.sample([x for x in rels if x != r], 3)]
        wr = [x for x in others if x not in (d, c)][:3]
        if len(set(wr)) < 3:
            return None
        return item("Complete the analogy.<br><b>%s : %s :: %s : ____</b>" % (a, b, c), d, wr,
                    "The relationship is <b>%s</b>. %s is to %s as %s is to <b>%s</b>." % (r, a, b, c, d))

    def m_pair():
        r = R.choice(rels)
        a, b = R.choice(REL[r])
        c, d = R.choice([x for x in REL[r] if x != (a, b)])
        wr = []
        for x in R.sample([x for x in rels if x != r], 3):
            e, f = R.choice(REL[x])
            wr.append("%s : %s" % (e, f))
        return item("Which pair has the <b>same relationship</b> as <b>%s : %s</b>?" % (a, b), "%s : %s" % (c, d), wr,
                    "Both pairs show %s." % r)

    def m_bridge():
        r = R.choice(["cause and effect", "part to whole", "item to category", "tool to worker"])
        a, b = R.choice(REL[r])
        s_ = {"cause and effect": "%s can cause %s", "part to whole": "%s is part of %s", "item to category": "%s is a kind of %s",
              "tool to worker": "%s is used by a %s"}[r]
        good = s_ % (cap(a), "a " + b if r == "part to whole" else b)
        wr = [s_ % (cap(b), a)] + [{"cause and effect": "%s is the opposite of %s", "part to whole": "%s means the same as %s",
                                     "item to category": "%s is bigger than %s", "tool to worker": "%s is made of %s"}[r] % (cap(a), b),
                                    "%s and %s mean the same thing" % (cap(a), b)]
        return item("Which sentence best shows how <b>%s</b> and <b>%s</b> are related?" % (a, b), good, wr, "Say the relationship as a sentence: <i>%s</i>." % good)

    sets = U.sets([
        ("Name the relationship", [(m_rel, 20)]),
        ("Say it as a sentence", [(m_bridge, 20)]),
        ("Same relationship", [(m_pair, 20)]),
        ("Complete the analogy", [(m_analogy, 20)]),
        ("Mixed practice", [(m_analogy, 8), (m_rel, 6), (m_pair, 6)]),
    ])
    body = lesson(
        "<p>Words can be related in different ways.</p>"
        "<ul><li><b>Cause and effect</b>: rain → puddle</li><li><b>Part to whole</b>: page → book</li><li><b>Item to category</b>: robin → bird</li>"
        "<li><b>Synonyms</b> and <b>antonyms</b>: huge / enormous, hot / cold</li><li><b>Tool to worker</b>: brush → painter</li></ul>"
        "<p>An <b>analogy</b> uses the same relationship twice: <i>page : book :: petal : flower</i> (a page is part of a book, a petal is part of a flower).</p>",
        [("wheel : bicycle :: room : ____", ["A wheel is part of a bicycle.", "A room is part of a house."], "house"),
         ("spark : fire", ["A spark can cause a fire."], "cause and effect")],
        ["Reversing the order: book : page is not the same as page : book.", "Picking a word that is related but in a different way."])
    faq = [("How do I solve an analogy?", "Make a sentence about the first pair (A page is part of a book). Then use the same sentence for the second pair."),
           ("What does the symbol :: mean?", "It means “is like” or “as.” page : book :: petal : flower is read “page is to book as petal is to flower.”"),
           ("What kinds of relationships are there?", "Cause and effect, part to whole, item to category, synonyms, antonyms and more.")]
    return dict(code="L.6.5b", std="Use the relationship between particular words (e.g., cause/effect, part/whole, item/category) to better understand each of the words.",
                title="Word Relationships and Analogies", short="Analogies",
                meta="Free Grade 6 analogy worksheets: cause and effect, part to whole, item to category, synonyms and antonyms. 100 questions with answers (Common Core L.6.5b).",
                kb="page : book :: petal : flower", ks="Find the relationship in the first pair, then use the same relationship in the second pair.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ connotation and denotation (L.6.5c)
# (neutral, positive, negative, denotation)
CON = [("thin", "slender", "scrawny", "having little weight"), ("curious", "inquisitive", "nosy", "wanting to know"),
       ("careful with money", "thrifty", "stingy", "spending little money"), ("confident", "self-assured", "arrogant", "sure of oneself"),
       ("determined", "persistent", "stubborn", "not giving up"), ("talkative", "chatty", "mouthy", "talking a lot"),
       ("old", "antique", "worn-out", "made long ago"), ("young", "youthful", "childish", "not old"), ("smell", "aroma", "stench", "an odor"),
       ("house", "home", "shack", "a building where people live"), ("relaxed", "laid-back", "lazy", "not working hard"),
       ("unusual", "unique", "weird", "not common"), ("energetic", "lively", "hyper", "full of energy"), ("firm", "strong-willed", "pushy", "not changing one’s mind"),
       ("eat quickly", "dig in", "gobble", "eat fast"), ("crowd", "audience", "mob", "a large group of people"), ("inexpensive", "affordable", "cheap", "low in price"),
       ("serious", "focused", "grim", "not joking"), ("loud", "booming", "shrill", "having a lot of sound"), ("cautious", "careful", "timid", "avoiding risk")]


def u_connotation(U, P):
    R = U.R

    def m_pos():
        n, p, g, d = R.choice(CON)
        others = R.sample([x[2] for x in CON if x[2] != g], 2)
        return item("Which word has the most <b>positive</b> connotation?", p, [g] + others, "<b>%s</b> sounds positive; <b>%s</b> sounds negative, though both mean %s." % (p, g, d))

    def m_neg():
        n, p, g, d = R.choice(CON)
        others = R.sample([x[1] for x in CON if x[1] != p], 2)
        return item("Which word has the most <b>negative</b> connotation?", g, [p] + others, "<b>%s</b> has a negative feeling; <b>%s</b> has a positive one." % (g, p))

    def m_feel():
        n, p, g, d = R.choice(CON)
        k = R.randint(0, 2)
        w = [p, g, n][k]
        ans = ["positive", "negative", "neutral"][k]
        return item("Is the connotation of <b>%s</b> positive, negative or neutral?" % w, ans, [x for x in ("positive", "negative", "neutral", "no meaning") if x != ans],
                    "Compare: %s (positive), %s (neutral), %s (negative)." % (p, n, g))

    def m_den():
        n, p, g, d = R.choice(CON)
        wr = R.sample([x[3] for x in CON if x[3] != d], 3)
        return item("<b>%s</b>, <b>%s</b> and <b>%s</b> share the same <b>denotation</b> (dictionary meaning). What is it?" % (p, n, g), d, wr,
                    "All three mean %s, but they have different feelings (connotations)." % d)

    def m_sent():
        n, p, g, d = R.choice(CON)
        if R.random() < 0.5:
            s_ = "An ad wants buyers to like a product. Which word would the writer choose: <b>%s</b> or <b>%s</b>?" % (g, p)
            return item(s_, p, [g, n, R.choice([x[2] for x in CON if x[2] != g])], "To make readers feel good, a writer uses the positive word <b>%s</b>." % p)
        s_ = "A writer wants a character to seem unpleasant. Which word fits best: <b>%s</b> or <b>%s</b>?" % (p, g)
        return item(s_, g, [p, n, R.choice([x[1] for x in CON if x[1] != p])], "To make the character seem unpleasant, the writer uses the negative word <b>%s</b>." % g)

    sets = U.sets([
        ("Positive words", [(m_pos, 20)]),
        ("Negative words", [(m_neg, 20)]),
        ("Positive, negative or neutral?", [(m_feel, 20)]),
        ("Denotation", [(m_den, 20)]),
        ("A writer’s choice", [(m_sent, 20)]),
    ])
    body = lesson(
        "<p><b>Denotation</b> is a word’s dictionary meaning. <b>Connotation</b> is the feeling the word gives.</p>"
        "<p><i>Slender, thin</i> and <i>scrawny</i> all mean having little weight (the same denotation), but:</p>"
        "<ul><li><b>slender</b> sounds positive</li><li><b>thin</b> is neutral</li><li><b>scrawny</b> sounds negative</li></ul>"
        "<p>Writers choose words with connotations that fit what they want readers to feel.</p>",
        [("aroma or stench?", ["Both are smells.", "Aroma is pleasant; stench is unpleasant."], "aroma is positive"),
         ("thrifty or stingy?", ["Both mean careful with money.", "Stingy sounds selfish."], "stingy is negative")],
        ["Thinking words with the same meaning always feel the same.", "Mixing up connotation (feeling) with denotation (meaning)."])
    faq = [("What is connotation?", "The positive, negative or neutral feeling a word gives beyond its dictionary meaning."),
           ("What is denotation?", "The exact dictionary meaning of a word."),
           ("Why does connotation matter?", "The same idea can sound kind or rude depending on the word. Choosing well changes how readers feel.")]
    return dict(code="L.6.5c", std="Distinguish among the connotations (associations) of words with similar denotations (definitions) (e.g., stingy, scrimping, economical, unwasteful, thrifty).",
                title="Connotation and Denotation", short="Connotation and denotation",
                meta="Free Grade 6 connotation and denotation worksheets: positive, negative and neutral words like slender, thin and scrawny. 100 questions with answers (Common Core L.6.5c).",
                kb="slender (+) · thin · scrawny (−)", ks="Words with the same meaning can have positive, neutral or negative feelings.",
                body=body, faq=faq, sets=sets)


UNITS = [("pronoun-case", 1, u_pronoun_case), ("intensive-pronouns", 2, u_intensive), ("pronoun-shifts-and-vague-pronouns", 3, u_shifts),
         ("commas-parentheses-and-dashes", 4, u_nonrestrictive), ("greek-and-latin-affixes", 5, u_affixes),
         ("personification-and-figurative-language", 6, u_figurative), ("word-relationships-and-analogies", 7, u_analogies),
         ("connotation-and-denotation", 8, u_connotation)]
