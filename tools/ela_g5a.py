# -*- coding: utf-8 -*-
"""US ELA Grade 5 – grammar and punctuation (L.5.1, L.5.2)."""
from ela_common import item, lesson, q, u, cap
import ela_words as W

# ------------------------------------------------------------ conjunctions, prepositions, interjections
SENTS = [("<u>Wow</u>, that is a huge pumpkin!", "Wow", "interjection"), ("<u>Oops</u>, I spilled the juice.", "Oops", "interjection"),
         ("<u>Hooray</u>! We won the game!", "Hooray", "interjection"), ("<u>Ouch</u>! I stubbed my toe.", "Ouch", "interjection"),
         ("<u>Yikes</u>, there is a spider on the wall!", "Yikes", "interjection"), ("<u>Hey</u>, wait for me!", "Hey", "interjection"),
         ("<u>Oh no</u>, I forgot my homework!", "Oh no", "interjection"), ("<u>Whew</u>, that test was hard.", "Whew", "interjection"),
         ("<u>Shh</u>, the baby is sleeping.", "Shh", "interjection"), ("<u>Uh-oh</u>, the dog got out.", "Uh-oh", "interjection"),
         ("We stayed inside <u>because</u> it was raining.", "because", "conjunction"), ("I like apples, <u>but</u> my brother likes pears.", "but", "conjunction"),
         ("You can have soup <u>or</u> salad.", "or", "conjunction"), ("Mia sang, <u>and</u> Leo played the piano.", "and", "conjunction"),
         ("<u>Although</u> it was cold, we went swimming.", "Although", "conjunction"), ("We will leave <u>when</u> the bell rings.", "when", "conjunction"),
         ("Wash your hands <u>before</u> you eat.", "before", "conjunction"), ("I was tired, <u>so</u> I went to bed.", "so", "conjunction"),
         ("<u>If</u> it snows, school will close.", "If", "conjunction"), ("She smiled <u>while</u> she read the letter.", "while", "conjunction"),
         ("The cat slept <u>under</u> the porch.", "under", "preposition"), ("We walked <u>across</u> the bridge.", "across", "preposition"),
         ("The book is <u>on</u> the shelf.", "on", "preposition"), ("Leo hid <u>behind</u> the curtain.", "behind", "preposition"),
         ("We ate lunch <u>after</u> the game.", "after", "preposition"), ("The bird flew <u>over</u> the house.", "over", "preposition"),
         ("I got a letter <u>from</u> my aunt.", "from", "preposition"), ("The ball rolled <u>into</u> the street.", "into", "preposition"),
         ("Grandma lives <u>near</u> the lake.", "near", "preposition"), ("We talked <u>during</u> the movie.", "during", "preposition"),
         ("She went to the store <u>with</u> her dad.", "with", "preposition"), ("The keys are <u>inside</u> my backpack.", "inside", "preposition"),
         ("<u>Aha</u>! I found the missing piece.", "Aha", "interjection"), ("<u>Ugh</u>, it's raining again.", "Ugh", "interjection"), ("<u>Bravo</u>! What a great show!", "Bravo", "interjection"),
         ("<u>Eek</u>! A mouse!", "Eek", "interjection"), ("<u>Phew</u>, we made it on time.", "Phew", "interjection"),
         ("We waited <u>until</u> the rain stopped.", "until", "conjunction"), ("She laughed <u>because</u> the joke was funny.", "because", "conjunction"),
         ("<u>Unless</u> you hurry, you will miss the bus.", "Unless", "conjunction"), ("He was tired, <u>yet</u> he kept going.", "yet", "conjunction"),
         ("The squirrel ran <u>up</u> the tree.", "up", "preposition"), ("We camped <u>beside</u> the river.", "beside", "preposition"),
         ("The plane flew <u>above</u> the clouds.", "above", "preposition"), ("Put the cups <u>between</u> the plates.", "between", "preposition")]
FN = {"interjection": "shows strong feeling or a sudden reaction", "conjunction": "joins words, phrases or clauses",
      "preposition": "shows how a noun relates to another word, often where or when"}


def u_cpi(U, P):
    R = U.R

    def m_kind(kinds):
        def f():
            s_, w, k = R.choice([x for x in SENTS if x[2] in kinds])
            return item("What part of speech is the underlined word?<br>%s" % q(s_), k, [x for x in ["interjection", "conjunction", "preposition", "adverb"] if x != k],
                        "<b>%s</b> is %s %s: it %s." % (w, "an" if k[0] in "aeiou" else "a", k, FN[k]))
        return f

    def m_job():
        s_, w, k = R.choice(SENTS)
        return item("What job does the underlined word do?<br>%s" % q(s_), "It " + FN[k] + ".", ["It " + FN[x] + "." for x in FN if x != k] + ["It names a person, place or thing."],
                    "<b>%s</b> is %s %s." % (w, "an" if k[0] in "aeiou" else "a", k))

    def m_find(k):
        def f():
            a = R.choice([x for x in SENTS if x[2] == k])
            wr = R.sample(sorted(set(x[1] for x in SENTS if x[2] != k)), 3)
            return item("Which word is %s <b>%s</b>?" % ("an" if k[0] in "aeiou" else "a", k), a[1], wr, "<b>%s</b> %s." % (a[1], FN[k]))
        return f

    def m_choose():
        rows = [("____! I finally finished the puzzle.", "Hooray", ["Under", "Because", "Across"], "interjection"),
                ("I wanted to play outside, ____ it was raining.", "but", ["ouch", "under", "wow"], "conjunction"),
                ("The cat jumped ____ the fence.", "over", ["oops", "but", "because"], "preposition"),
                ("____! That pan is hot!", "Ouch", ["During", "Although", "Into"], "interjection"),
                ("We can walk ____ we can take the bus.", "or", ["wow", "under", "near"], "conjunction"),
                ("The dog sleeps ____ my bed.", "under", ["hooray", "so", "if"], "preposition"),
                ("Let's go home ____ it gets dark.", "before", ["yikes", "whew", "hey"], "conjunction"),
                ("I received a postcard ____ Grandma.", "from", ["oops", "or", "because"], "preposition"),
                ("____, that was close!", "Whew", ["Across", "Unless", "Into"], "interjection"),
                ("Ava was tired, ____ she kept running.", "yet", ["ouch", "inside", "near"], "conjunction")]
        s_, a, w, k = R.choice(rows)
        return item("Which word completes the sentence?<br>%s" % q(s_), a, w, "The sentence needs %s %s: <b>%s</b>." % ("an" if k[0] in "aeiou" else "a", k, a))

    sets = U.sets([
        ("Interjections", [(m_kind(["interjection"]), 8), (m_find("interjection"), 8), (m_choose, 4)]),
        ("Conjunctions", [(m_kind(["conjunction"]), 8), (m_find("conjunction"), 8), (m_choose, 4)]),
        ("Prepositions", [(m_kind(["preposition"]), 8), (m_find("preposition"), 8), (m_choose, 2), (m_job, 2)]),
        ("What job does it do?", [(m_job, 20)]),
        ("Mixed practice", [(m_kind(list(FN)), 12), (m_choose, 4), (m_job, 4)]),
    ])
    body = lesson(
        "<ul><li>A <b>conjunction</b> joins words, phrases or clauses: <i>and, but, or, so, because, although, when, if</i>.</li>"
        "<li>A <b>preposition</b> shows how a noun relates to the rest of the sentence, often where or when: <i>under, across, after, during, with, from</i>.</li>"
        "<li>An <b>interjection</b> shows strong feeling or surprise. It is often followed by an exclamation point or a comma: <i>Wow! Oops, Ouch!</i></li></ul>"
        "<p>Some words can be different parts of speech. <i>We left <b>after</b> lunch</i> (preposition). <i>We left <b>after</b> we ate</i> (conjunction: a clause follows).</p>",
        [("<i>Yikes, a spider!</i>", ["Yikes shows a sudden feeling."], "interjection"), ("<i>The cat hid under the porch.</i>", ["under shows where the cat hid."], "preposition")],
        ["Thinking <i>after</i> and <i>before</i> are always prepositions: if a clause with a verb follows, they are conjunctions.", "Forgetting the comma or exclamation point after an interjection.",
         "Calling <i>because</i> a preposition."])
    faq = [("What is an interjection?", "A word or short phrase that shows feeling, like wow, oops, hooray or ouch."),
           ("How are conjunctions and prepositions different?", "A conjunction joins words or clauses. A preposition begins a phrase that ends with a noun: under the bed."),
           ("Can a word be both a preposition and a conjunction?", "Yes. Words like after, before, since and until can be either, depending on what follows them.")]
    return dict(code="L.5.1a", std="Explain the function of conjunctions, prepositions, and interjections in general and their function in particular sentences.",
                title="Conjunctions, Prepositions and Interjections", short="Conjunctions, prepositions, interjections",
                meta="Free Grade 5 worksheets on conjunctions, prepositions and interjections: find them and explain their jobs in sentences. 100 questions with answers (Common Core L.5.1a).",
                kb="Conjunctions join; interjections exclaim", ks="and, but, because (conjunctions). under, after (prepositions). Wow! Oops! (interjections).",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ perfect tenses
PP = {"run": "run", "swim": "swum", "sing": "sung", "ring": "rung", "drink": "drunk", "eat": "eaten", "see": "seen", "go": "gone", "come": "come",
      "give": "given", "take": "taken", "write": "written", "ride": "ridden", "drive": "driven", "break": "broken", "speak": "spoken", "wake": "woken",
      "freeze": "frozen", "choose": "chosen", "fly": "flown", "grow": "grown", "throw": "thrown", "know": "known", "draw": "drawn", "blow": "blown",
      "fall": "fallen", "forget": "forgotten", "begin": "begun", "wear": "worn", "tear": "torn", "hide": "hidden", "bite": "bitten", "shake": "shaken", "read": "read"}


def pp(v):
    return PP.get(v, W.past(v))


def u_perfect(U, P):
    R = U.R
    SUBJ = [("I", "have", True), ("she", "has", False), ("we", "have", True), ("my brother", "has", False), ("the students", "have", True), ("Grandpa", "has", False),
            ("they", "have", True), ("our class", "has", False)]
    CUE = {"present": ["three times this week", "twice this month", "many times", "since last summer"],
           "past": ["By the time the bell rang", "By the time we arrived", "By noon yesterday", "By the time Mom got home"],
           "future": ["By next Friday", "By the time you get home", "By the end of the year", "By tomorrow night"]}

    def forms(s, v):
        return {"present": "%s %s" % (s[1], pp(v)), "past": "had %s" % pp(v), "future": "will have %s" % pp(v), "now": v if s[2] else W.third(v)}

    def m_fill(t):
        def f():
            s = R.choice(SUBJ)
            v, rest = R.choice(W.ACTS)
            fo = forms(s, v)
            cue = R.choice(CUE[t])
            if t == "present":
                if cue == "since last summer" and v in W.ONCE:
                    return None
                sent = "%s ____ %s %s." % (cap(s[0]), rest, cue)
            else:
                sent = "%s, %s ____ %s." % (cue, s[0], rest)
            wr = [fo[x] for x in ("present", "past", "future", "now") if x != t][:3]
            return item("Which verb completes the sentence?<br>%s" % q(sent), fo[t], wr,
                        "<b>%s</b> calls for the %s perfect: <b>%s</b>." % (cue, t, fo[t]))
        return f

    def m_name():
        s = R.choice(SUBJ)
        v, rest = R.choice(W.ACTS)
        t = R.choice(["present", "past", "future"])
        fo = forms(s, v)
        a = t + " perfect"
        return item("What is the tense of the underlined verb?<br>%s" % q(cap("%s %s %s." % (s[0], u(fo[t]), rest))), a,
                    [x for x in ["present perfect", "past perfect", "future perfect", "simple past"] if x != a], "<b>%s</b> is the %s." % (fo[t], a))

    def m_part():
        v, p_ = R.choice(list(PP.items()))
        if v == "read":
            return None
        wr = [x for x in dict.fromkeys([W.past(v), v + ("d" if v.endswith("e") else "ed"), W.ing(v), v]) if x != p_][:3]
        return item("Which form completes the sentence? <i>I have ____ (%s).</i>" % v, p_, wr, "With <i>have</i>, use the past participle: <b>%s</b>." % p_)

    sets = U.sets([
        ("Present perfect", [(m_fill("present"), 14), (m_part, 6)]),
        ("Past perfect", [(m_fill("past"), 20)]),
        ("Future perfect", [(m_fill("future"), 20)]),
        ("Past participles", [(m_part, 10), (m_name, 10)]),
        ("Mixed practice", [(m_name, 8), (m_fill("present"), 4), (m_fill("past"), 4), (m_fill("future"), 4)]),
    ])
    body = lesson(
        "<p>The <b>perfect tenses</b> use a form of <i>have</i> + the <b>past participle</b> (walked, eaten, written).</p>"
        "<ul><li><b>Present perfect</b> (has/have + participle): an action that happened at an unknown time or is still connected to now. <i>I have read this book twice.</i></li>"
        "<li><b>Past perfect</b> (had + participle): an action that was finished before another past action. <i>She had left before we arrived.</i></li>"
        "<li><b>Future perfect</b> (will have + participle): an action that will be finished before a future time. <i>By Friday, we will have finished.</i></li></ul>",
        [("By the time we got there, the movie ____ (start).", ["The movie started before we got there.", "past perfect: had + started"], "had started"),
         ("By June, I ____ (save) fifty dollars.", ["Finished before a future time.", "will have + saved"], "will have saved")],
        ["Using the simple past after have: <i>I have went</i> should be <i>I have gone</i>.", "Using <i>have</i> with he, she or it: use <i>has</i>.",
         "Using the past perfect when there is no earlier past action."])
    faq = [("What are the perfect verb tenses?", "Present perfect (have walked), past perfect (had walked) and future perfect (will have walked)."),
           ("What is a past participle?", "The verb form used with have: walked, eaten, gone, written. Regular verbs end in -ed; irregular verbs must be learned."),
           ("When do you use the past perfect?", "To show that one past action happened before another: I had eaten lunch before the game started.")]
    return dict(code="L.5.1b, L.5.1c", std="Form and use the perfect (e.g., I had walked; I have walked; I will have walked) verb tenses. Use verb tense to convey various times, sequences, states, and conditions.",
                title="Perfect Verb Tenses", short="Perfect tenses",
                meta="Free Grade 5 perfect verb tense worksheets: present perfect, past perfect and future perfect with past participles. 100 questions with answers (Common Core L.5.1b).",
                kb="Perfect tenses use have + past participle", ks="I have walked. I had walked. I will have walked.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ verb tense shifts
def u_shifts(U, P):
    R = U.R
    PAIRS = [(("walk", "to the park"), ("feed", "the ducks")), (("open", "the box"), ("find", "a puppy inside")), (("climb", "the hill"), ("see", "the whole town")),
             (("bake", "a cake"), ("share", "it with the neighbors")), (("hear", "a noise"), ("run", "to the window")), (("pack", "a bag"), ("catch", "the bus")),
             (("plant", "the seeds"), ("water", "them carefully")), (("finish", "the race"), ("drink", "a bottle of water")), (("read", "the letter"), ("smile", "at the news")),
             (("wake", "up early"), ("make", "pancakes")), (("lose", "a tooth"), ("put", "it under the pillow")), (("open", "the door"), ("let", "the cat in")),
             (("build", "a snowman"), ("give", "it a carrot nose")), (("fly", "a kite"), ("watch", "it soar")), (("write", "a story"), ("draw", "pictures for it"))]
    W.IRR.setdefault("hear", "heard")
    W.IRR.setdefault("put", "put")
    W.IRR.setdefault("let", "let")
    W.IRR.setdefault("smile", "smiled")

    def past(v):
        return W.past(v)

    def m_fix():
        (v1, r1), (v2, r2) = R.choice(PAIRS)
        n = P.next()[0]
        if v2 in ("put", "let", "read") or v1 == "read":
            return None
        bad = "%s %s %s and %s %s." % (n, past(v1), r1, W.third(v2), r2)
        good = "%s %s %s and %s %s." % (n, past(v1), r1, past(v2), r2)
        wr = ["%s %s %s and %s %s." % (n, W.third(v1), r1, past(v2), r2) if False else "%s %s %s and will %s %s." % (n, past(v1), r1, v2, r2),
              bad, "%s %s %s and %s %s." % (n, past(v1), r1, W.ing(v2), r2)]
        return item("This sentence shifts tense by mistake. Which version keeps the tense the same?<br>%s" % q(bad), good, [wr[0], wr[2], "%s %s %s and is %s %s." % (n, past(v1), r1, W.ing(v2), r2)],
                    "Both actions happened in the past, so both verbs should be past tense: <b>%s</b> and <b>%s</b>." % (past(v1), past(v2)))

    def m_find():
        (v1, r1), (v2, r2) = R.choice(PAIRS)
        n = P.next()[0]
        if v2 in ("put", "let", "read") or v1 == "read":
            return None
        k = R.randint(0, 1)
        if k == 0:
            s_ = "%s %s %s and %s %s." % (n, past(v1), r1, W.third(v2), r2)
            wrong = W.third(v2)
        else:
            s_ = "%s %s %s and %s %s." % (n, W.third(v1), r1, past(v2), r2)
            wrong = W.past(v2)
        others = [x for x in s_.rstrip(".").split() if x not in (wrong, "and", "the", "a", n) and x.isalpha()]
        if len(set(others)) < 3:
            return None
        return item("Which word shifts the tense in a way that does not fit?<br>%s" % q(s_), wrong, R.sample(sorted(set(others)), 3),
                    "The other verb sets the time. <b>%s</b> does not match it." % wrong)

    def m_correct():
        (v1, r1), (v2, r2) = R.choice(PAIRS)
        n = P.next()[0]
        if v2 in ("put", "let", "read") or v1 == "read":
            return None
        t = R.choice(["Yesterday", "Every morning", "Tomorrow"])
        if t == "Yesterday":
            good = "%s, %s %s %s and %s %s." % (t, n, past(v1), r1, past(v2), r2)
            bad = ["%s, %s %s %s and %s %s." % (t, n, past(v1), r1, W.third(v2), r2), "%s, %s %s %s and will %s %s." % (t, n, past(v1), r1, v2, r2),
                   "%s, %s %s %s and %s %s." % (t, n, W.third(v1), r1, past(v2), r2)]
        elif t == "Every morning":
            if v1 in W.ONCE or v2 in W.ONCE:
                return None
            good = "%s, %s %s %s and %s %s." % (t, n, W.third(v1), r1, W.third(v2), r2)
            bad = ["%s, %s %s %s and %s %s." % (t, n, W.third(v1), r1, past(v2), r2), "%s, %s %s %s and will %s %s." % (t, n, W.third(v1), r1, v2, r2),
                   "%s, %s %s %s and %s %s." % (t, n, past(v1), r1, W.third(v2), r2)]
        else:
            good = "%s, %s will %s %s and %s %s." % (t, n, v1, r1, v2, r2)
            bad = ["%s, %s will %s %s and %s %s." % (t, n, v1, r1, past(v2), r2), "%s, %s %s %s and will %s %s." % (t, n, past(v1), r1, v2, r2),
                   "%s, %s will %s %s and %s %s." % (t, n, v1, r1, W.third(v2), r2)]
        return item("Which sentence keeps the verb tense consistent?", good, bad, "With <i>%s</i>, both verbs need the same tense." % t.lower())

    def m_ok():
        rows = [("I lived in Texas when I was little, but now I live in Ohio.", "Yes, the time really changes from past to now."),
                ("Yesterday we went to the zoo, and we see a lion.", "No, both actions happened yesterday."),
                ("She is reading the book that she bought last week.", "Yes, the buying happened before the reading."),
                ("Tomorrow I will visit Grandma, and we baked cookies.", "No, both actions happen tomorrow."),
                ("He was tired because he had run five miles.", "Yes, the running happened before he was tired."),
                ("Last summer we camped by the lake and swim every day.", "No, both actions happened last summer."),
                ("The dinosaurs lived long ago, but we still study their bones today.", "Yes, the time really changes from past to now."),
                ("When the bell rang, the students line up.", "No, both actions happened at the same past time."),
                ("I know that she will win the race tomorrow.", "Yes, knowing is now and winning is in the future."),
                ("Leo opened the gift and finds a new watch.", "No, both actions happened in the past.")]
        s_, a = R.choice(rows)
        ch = ["Yes, the time really changes from past to now.", "Yes, the buying happened before the reading.", "Yes, the running happened before he was tired.",
              "Yes, knowing is now and winning is in the future.", "No, both actions happened yesterday.", "No, both actions happen tomorrow.",
              "No, both actions happened last summer.", "No, both actions happened at the same past time.", "No, both actions happened in the past."]
        if a.startswith("Yes"):
            wr = R.sample([c for c in ch if c.startswith("No")], 2) + [R.choice([c for c in ch if c.startswith("Yes") and c != a])]
        else:
            wr = R.sample([c for c in ch if c.startswith("Yes")], 2) + [R.choice([c for c in ch if c.startswith("No") and c != a])]
        return item("Is the change in verb tense correct in this sentence?<br>%s" % q(s_), a, wr, "A tense shift is fine only when the time really changes.")

    sets = U.sets([
        ("Find the shift", [(m_find, 20)]),
        ("Fix the sentence", [(m_fix, 20)]),
        ("Keep the tense the same", [(m_correct, 20)]),
        ("When is a shift correct?", [(m_ok, 10), (m_correct, 10)]),
        ("Mixed practice", [(m_find, 7), (m_fix, 7), (m_correct, 6)]),
    ])
    body = lesson(
        "<p>Keep verbs in the <b>same tense</b> when the actions happen at the same time.</p>"
        "<p>Wrong: <i>Yesterday we went to the zoo and see a lion.</i> Right: <i>Yesterday we went to the zoo and saw a lion.</i></p>"
        "<p>Change the tense <b>only when the time really changes</b>: <i>I lived in Texas, but now I live in Ohio.</i></p>",
        [("<i>Leo opened the gift and finds a watch.</i>", ["opened is past.", "finds should match → found."], "Leo opened the gift and found a watch."),
         ("<i>Tomorrow I will bake and we ate cookies.</i>", ["Tomorrow → future for both."], "Tomorrow I will bake, and we will eat cookies.")],
        ["Switching to the present tense in the middle of a story told in the past.", "Changing tense with no new time words.",
         "Thinking every change of tense is a mistake: past + now can be correct."])
    faq = [("What is an inappropriate shift in verb tense?", "Changing tense when the actions happen at the same time, like 'She ran to the door and opens it.'"),
           ("When can verb tense change in a sentence?", "When the time changes: I lived in Texas (past), but now I live in Ohio (present)."),
           ("Why do tense shifts matter?", "They confuse the reader about when things happen.")]
    return dict(code="L.5.1d", std="Recognize and correct inappropriate shifts in verb tense.", title="Shifts in Verb Tense", short="Verb tense shifts",
                meta="Free Grade 5 verb tense shift worksheets: find and fix sentences that switch tense by mistake. 100 questions with answers (Common Core L.5.1d).",
                kb="Keep verbs in the same time", ks="Yesterday we went to the zoo and saw a lion. Change tense only when the time changes.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ correlative conjunctions
CORR = [("either", "or"), ("neither", "nor"), ("both", "and"), ("not only", "but also"), ("whether", "or")]
CS = [("You can have ____ pizza ____ pasta for dinner.", ("either", "or")), ("____ Maya ____ Leo forgot their homework; they both remembered it.", ("Neither", "nor")),
      ("____ the dog ____ the cat love to nap in the sun.", ("Both", "and")), ("Sam is ____ a great singer ____ a talented dancer.", ("not only", "but also")),
      ("I can't decide ____ to read ____ to watch a movie.", ("whether", "or")), ("We will go to the beach ____ on Saturday ____ on Sunday.", ("either", "or")),
      ("____ the bus ____ the train was on time this morning; both were late.", ("Neither", "nor")), ("____ apples ____ bananas are good snacks.", ("Both", "and")),
      ("The park has ____ a playground ____ a splash pad.", ("not only", "but also")), ("Ask your teacher ____ the test is today ____ tomorrow.", ("whether", "or")),
      ("____ Grandma ____ Grandpa will pick us up.", ("Either", "or")), ("My little brother eats ____ peas ____ carrots; he hates vegetables.", ("neither", "nor")),
      ("____ my sister ____ I play the violin.", ("Both", "and")), ("The storm brought ____ rain ____ hail.", ("not only", "but also")),
      ("We'll play outside ____ it is sunny ____ cloudy.", ("whether", "or")), ("You may choose ____ the red shirt ____ the blue one.", ("either", "or")),
      ("____ the teacher ____ the students knew the fire drill was coming.", ("Neither", "nor")), ("The museum has ____ dinosaurs ____ space rockets.", ("both", "and")),
      ("Ella ____ finished her chores ____ helped her brother with his.", ("not only", "but also")), ("I don't know ____ to laugh ____ to cry.", ("whether", "or")),
      ("We can paint the fence ____ blue ____ green.", ("either", "or")), ("____ the lamp ____ the flashlight worked during the storm.", ("Neither", "nor")),
      ("____ my mom ____ my dad came to the concert.", ("Both", "and")), ("Owls can ____ see in the dark ____ turn their heads very far.", ("not only", "but also")),
      ("Tell me ____ you want juice ____ water.", ("whether", "or")), ("You may bring ____ a sandwich ____ a salad.", ("either", "or")),
      ("The puppy would ____ sit ____ stay, no matter what we said.", ("neither", "nor")), ("The trip was ____ fun ____ educational.", ("both", "and")),
      ("Kai ____ won the race ____ broke the school record.", ("not only", "but also")), ("We will hike ____ it is hot ____ cold.", ("whether", "or")),
      ("____ we leave now, ____ we will be late.", ("Either", "or")), ("The soup was ____ hot ____ salty enough; it needed work.", ("neither", "nor")),
      ("____ the teachers ____ the students enjoyed the field trip.", ("Both", "and")), ("Bees ____ make honey ____ help flowers grow.", ("not only", "but also")),
      ("I'm not sure ____ the store is open ____ closed.", ("whether", "or")), ("You can ____ walk ____ ride your bike to school.", ("either", "or")),
      ("____ Ravi ____ his sister likes spicy food.", ("Neither", "nor")), ("She plays ____ soccer ____ basketball.", ("both", "and")),
      ("The new library is ____ bigger ____ brighter than the old one.", ("not only", "but also")), ("Ask Dad ____ we should take an umbrella ____ not.", ("whether", "or")),
      ("We'll eat dinner ____ at home ____ at Grandma's.", ("either", "or")), ("____ the map ____ the compass helped us find the trail.", ("Neither", "nor")),
      ("____ lions ____ tigers are big cats.", ("Both", "and")), ("The storm ____ knocked down trees ____ flooded the streets.", ("not only", "but also")),
      ("We didn't know ____ to turn left ____ right.", ("whether", "or"))]


def u_correlative(U, P):
    R = U.R

    def m_pair():
        s_, (a, b) = R.choice(CS)
        ans = "%s … %s" % (a.lower(), b)
        wr = ["%s … %s" % (x, y) for x, y in CORR if (x, y) != (a.lower(), b)]
        wr = [w for w in wr if not (a.lower() == "either" and w.startswith("whether"))]
        return item("Which pair of conjunctions completes the sentence?<br>%s" % q(s_), ans, R.sample(wr, 3), "<b>%s</b> work as a pair here." % ans)

    def m_match():
        a, b = R.choice(CORR)
        wr = [y for x, y in CORR if y != b] + ["then", "so"]
        wr = list(dict.fromkeys(wr))
        return item("Which word goes with <b>%s</b> in a correlative pair?" % a, b, R.sample(wr, 3), "The pair is <b>%s … %s</b>." % (a, b))

    def m_correct():
        s_, (a, b) = R.choice(CS)
        good = s_.replace("____", a, 1).replace("____", b, 1)
        bads = []
        for x, y in [("neither", "or"), ("either", "nor"), ("both", "or"), ("not only", "and"), ("both", "nor")]:
            if (x, y) == (a.lower(), b):
                continue
            ax = cap(x) if a[0].isupper() else x
            bads.append(s_.replace("____", ax, 1).replace("____", y, 1))
        return item("Which sentence uses correlative conjunctions correctly?", good, R.sample(bads, 3), "<b>%s … %s</b> is a correct pair." % (a.lower(), b))

    def m_meaning():
        rows = [("Neither Ava nor Ben came to the party.", "Ava did not come and Ben did not come."),
                ("Either Ava or Ben will bring the snacks.", "One of them will bring the snacks."),
                ("Both Ava and Ben came to the party.", "Ava came and Ben came."),
                ("Ava not only sings but also dances.", "Ava sings, and she dances too."),
                ("Neither the red shoes nor the blue shoes fit.", "None of those shoes fit."),
                ("Either the cat or the dog knocked over the vase.", "One of the two pets knocked it over."),
                ("Both the cat and the dog are sleeping.", "The two pets are sleeping."),
                ("Leo not only cleaned his room but also washed the dishes.", "Leo did two jobs: he cleaned and washed.")]
        s_, m = R.choice(rows)
        others = [x[1] for x in rows if x[1] != m]
        return item("What does this sentence mean?<br>%s" % q(s_), m, R.sample(others, 3), "It means: %s" % m)

    sets = U.sets([
        ("Choose the pair", [(m_pair, 20)]),
        ("Matching pairs", [(m_match, 5), (m_pair, 15)]),
        ("Which sentence is correct?", [(m_correct, 20)]),
        ("What does it mean?", [(m_meaning, 8), (m_correct, 12)]),
        ("Mixed practice", [(m_pair, 5), (m_correct, 8), (m_match, 4), (m_meaning, 3)]),
    ])
    body = lesson(
        "<p><b>Correlative conjunctions</b> work in pairs to join two equal ideas:</p>"
        "<ul><li><b>either … or</b>: one choice or the other (<i>either pizza or pasta</i>)</li><li><b>neither … nor</b>: not one and not the other (<i>neither Ava nor Ben</i>)</li>"
        "<li><b>both … and</b>: the two together (<i>both the cat and the dog</i>)</li><li><b>not only … but also</b>: one thing and another, too</li>"
        "<li><b>whether … or</b>: two possibilities (<i>whether it rains or shines</i>)</li></ul>",
        [("____ the bus ____ the train was late; both were on time.", ["Not one and not the other."], "Neither … nor"),
         ("Sam is ____ funny ____ kind.", ["Two good things together."], "not only … but also (or both … and)")],
        ["Mixing pairs: <i>neither … or</i>, <i>either … nor</i>.", "Using <i>both … or</i> instead of <i>both … and</i>.", "Leaving out <i>also</i> after <i>not only … but</i>."])
    faq = [("What are correlative conjunctions?", "Pairs of conjunctions that work together: either/or, neither/nor, both/and, not only/but also, whether/or."),
           ("Is it 'neither … or' or 'neither … nor'?", "Neither goes with nor; either goes with or."),
           ("Do correlative conjunctions need commas?", "Usually not when they join two words or phrases: both apples and pears.")]
    return dict(code="L.5.1e", std="Use correlative conjunctions (e.g., either/or, neither/nor).", title="Correlative Conjunctions", short="Correlative conjunctions",
                meta="Free Grade 5 correlative conjunctions worksheets: either/or, neither/nor, both/and, not only/but also and whether/or. 100 questions with answers (Common Core L.5.1e).",
                kb="Some conjunctions come in pairs", ks="either … or, neither … nor, both … and, not only … but also, whether … or.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ commas
SERIES = [["apples", "bananas", "grapes"], ["pencils", "erasers", "rulers"], ["the zoo", "the museum", "the park"], ["red", "white", "blue"],
          ["swimming", "hiking", "biking"], ["Maya", "Leo", "Ava"], ["a hat", "a scarf", "mittens"], ["Texas", "Ohio", "Maine"], ["milk", "eggs", "flour", "sugar"],
          ["dogs", "cats", "rabbits"], ["math", "science", "art"], ["lions", "tigers", "bears"], ["a tent", "a flashlight", "sleeping bags"], ["the bus", "the train", "a boat"],
          ["sang", "danced", "laughed"], ["washed the dishes", "swept the floor", "took out the trash"], ["Monday", "Wednesday", "Friday"], ["a pen", "a notebook", "a calculator"]]
FRAMES = {"noun": ["We bought %s at the store.", "Please bring %s to class.", "My favorite things are %s.", "I saw %s on our trip."],
          "verb": ["At the party we %s.", "After dinner, Dad %s."]}
INTRO = [("Yes", "Yes, I would like some juice."), ("No", "No, thank you."), ("Well", "Well, I think we should go."), ("After lunch", "After lunch, we went outside."),
         ("In the morning", "In the morning, the birds sing loudly."), ("When the bell rang", "When the bell rang, everyone ran outside."), ("Finally", "Finally, the rain stopped."),
         ("However", "However, the store was closed."), ("Because it was late", "Because it was late, we took a taxi."), ("Before the game", "Before the game, the team stretched."),
         ("Suddenly", "Suddenly, the lights went out."), ("Luckily", "Luckily, nobody was hurt."), ("At the end of the day", "At the end of the day, we were tired."),
         ("If it rains", "If it rains, we will stay inside."), ("During the storm", "During the storm, the power went out."), ("First", "First, preheat the oven."),
         ("Oh", "Oh, I forgot my keys."), ("Next", "Next, mix the flour and the sugar."), ("Later that night", "Later that night, we heard an owl."),
         ("Since the bus was late", "Since the bus was late, we missed the first bell."), ("After the movie ended", "After the movie ended, we walked home."),
         ("On Saturday morning", "On Saturday morning, Grandpa made pancakes."), ("Surprisingly", "Surprisingly, the cat liked the bath."),
         ("Although it was cold", "Although it was cold, we swam in the lake."), ("To my surprise", "To my surprise, the box was empty."),
         ("While we were eating", "While we were eating, the phone rang."), ("Unfortunately", "Unfortunately, the game was canceled."),
         ("In the end", "In the end, our team won by one point."), ("As soon as the sun rose", "As soon as the sun rose, the birds began to sing."),
         ("By the way", "By the way, your shoe is untied."), ("Every summer", "Every summer, we visit the beach."), ("Once upon a time", "Once upon a time, a fox lived in the woods."),
         ("Without a word", "Without a word, the cat walked away."), ("Meanwhile", "Meanwhile, Dad was setting the table."), ("Near the old barn", "Near the old barn, we found a nest."),
         ("Last", "Last, put the cookies on a plate.")]
ADDRESS = [("Maya", "Maya, please close the door.", "Please close the door, Maya."), ("Leo", "Leo, are you ready?", "Are you ready, Leo?"),
           ("Mom", "Mom, can I have a snack?", "Can I have a snack, Mom?"), ("Mr. Lee", "Mr. Lee, I finished my work.", "I finished my work, Mr. Lee."),
           ("Grandpa", "Grandpa, tell us a story.", "Tell us a story, Grandpa."), ("Ava", "Ava, look at that rainbow!", "Look at that rainbow, Ava!"),
           ("Coach", "Coach, can I play now?", "Can I play now, Coach?"), ("class", "Class, open your books.", "Open your books, class."),
           ("Dad", "Dad, where are my shoes?", "Where are my shoes, Dad?"), ("Ms. Rivera", "Ms. Rivera, may I sharpen my pencil?", "May I sharpen my pencil, Ms. Rivera?"),
           ("Sam", "Sam, pass me the ball.", "Pass me the ball, Sam."), ("Grandma", "Grandma, thank you for the sweater.", "Thank you for the sweater, Grandma."),
           ("Dr. Kim", "Dr. Kim, will it hurt?", "Will it hurt, Dr. Kim?"), ("Ella", "Ella, your painting is amazing!", "Your painting is amazing, Ella!")]
TAGS = ["It's a beautiful day, isn't it?", "You like pizza, don't you?", "We're going to the park, aren't we?", "She can swim, can't she?", "That was fun, wasn't it?",
        "They finished the project, didn't they?", "You remembered your lunch, didn't you?", "The test is tomorrow, isn't it?", "He's your brother, isn't he?",
        "We won the game, didn't we?", "It's going to rain, isn't it?", "You can come to my party, can't you?", "This is your backpack, isn't it?",
        "The movie starts at seven, doesn't it?", "We have enough snacks, don't we?", "She plays the piano, doesn't she?", "You aren't scared, are you?",
        "The bus hasn't come yet, has it?", "They live near the park, don't they?", "That puppy is cute, isn't it?"]


def series(xs, oxford=True):
    if len(xs) == 2:
        return " and ".join(xs)
    return ", ".join(xs[:-1]) + (", and " if oxford else " and ") + xs[-1]


def u_commas_series(U, P):
    R = U.R

    def m_series():
        xs = R.choice(SERIES)
        kind = "verb" if xs[0].endswith("ed") or xs[0] in ("sang", "washed the dishes") else "noun"
        fr = R.choice(FRAMES[kind])
        good = fr % series(xs)
        bad = [fr % (" ".join(xs[:-1]) + " and " + xs[-1]), fr % (", ".join(xs[:-1]) + " and, " + xs[-1]), fr % (", ".join(xs))]
        return item("Which sentence uses commas in a series correctly?", good, bad, "Put a comma after each item in a list of three or more, before <i>and</i>.")

    def m_intro():
        w, s_ = R.choice(INTRO)
        rest = s_[len(w) + 2:]
        bad = ["%s %s" % (w, rest), "%s %s, %s" % (w, rest.split(" ", 1)[0], rest.split(" ", 1)[1]) if " " in rest else None, "%s, %s" % (w.split(" ")[0], " ".join(w.split(" ")[1:] + [rest])) if " " in w else "%s; %s" % (w, rest)]
        bad = [b for b in bad if b and b != s_]
        if len(bad) < 3:
            bad.append("%s %s," % (w, rest.rstrip(".?!")))
        return item("Which sentence uses a comma after the introductory part correctly?", s_, bad[:3],
                    "Put a comma after an introductory word or phrase: <b>%s,</b>" % w)

    def m_where():
        w, s_ = R.choice(INTRO)
        rest = s_[len(w) + 2:]
        nocomma = "%s %s" % (w, rest)
        ws = nocomma.rstrip(".?!").split()
        k = len(w.split())
        if ws.count(ws[k - 1]) > 1:
            return None
        ans = "after “%s”" % ws[k - 1]
        wr = list(dict.fromkeys("after “%s”" % x for i, x in enumerate(ws[:-1]) if i != k - 1 and x != ws[k - 1]))
        if len(wr) < 3:
            return None
        return item("Where should the comma go?<br>%s" % q(nocomma), ans, R.sample(wr, 3), "The introductory part is <b>%s</b>, so the comma goes after it." % w)

    sets = U.sets([
        ("Commas in a series", [(m_series, 20)]),
        ("Introductory words", [(m_intro, 20)]),
        ("Introductory phrases and clauses", [(m_where, 20)]),
        ("Lists and introductions", [(m_series, 14), (m_where, 6)]),
        ("Mixed practice", [(m_series, 6), (m_intro, 10), (m_where, 4)]),
    ])
    body = lesson(
        "<p><b>Commas in a series</b>: use commas to separate three or more items in a list. Put the last comma before <i>and</i> or <i>or</i>: <i>apples, bananas, and grapes</i>.</p>"
        "<p><b>Introductory elements</b>: put a comma after a word, phrase or clause that comes before the main part of the sentence:</p>"
        "<ul><li>Words: <i>Yes, Well, However, Finally,</i></li><li>Phrases: <i>After lunch, In the morning,</i></li><li>Clauses: <i>When the bell rang, If it rains,</i></li></ul>",
        [("<i>We need milk eggs and flour.</i>", ["Three items.", "Commas after milk and eggs."], "We need milk, eggs, and flour."),
         ("<i>After the game we ate pizza.</i>", ["After the game is introductory."], "After the game, we ate pizza.")],
        ["Putting a comma after <i>and</i> instead of before it.", "Forgetting the comma after a long introductory clause.",
         "Putting commas between only two items: <i>apples, and bananas</i>."])
    faq = [("Do you need a comma before 'and' in a list?", "The comma before and (the serial or Oxford comma) is common in school writing and makes lists clear. Some styles leave it out, but be consistent."),
           ("What is an introductory element?", "A word, phrase or clause at the start of a sentence that comes before the main clause: However, After lunch, When it rained."),
           ("Do short introductory phrases need a comma?", "A comma is always correct and often helps. Very short phrases can sometimes skip it, but Grade 5 writers are taught to use it.")]
    return dict(code="L.5.2a, L.5.2b", std="Use punctuation to separate items in a series. Use a comma to separate an introductory element from the rest of the sentence.",
                title="Commas in a Series and After Introductions", short="Commas in a series",
                meta="Free Grade 5 comma worksheets: commas in a series and after introductory words, phrases and clauses. 100 questions with answers (Common Core L.5.2a, L.5.2b).",
                kb="Commas separate lists and introductions", ks="We need milk, eggs, and flour. After lunch, we went outside.",
                body=body, faq=faq, sets=sets)


def u_commas_address(U, P):
    R = U.R

    def m_addr():
        n, a, b = R.choice(ADDRESS)
        s_ = R.choice([a, b])
        bad = [s_.replace(", ", " ", 1), s_.replace(n + ",", n) if s_.startswith(n) else s_.replace(", " + n, " " + n), s_.replace(", ", "; ", 1)]
        bad = [x for x in dict.fromkeys(bad) if x != s_]
        if len(bad) < 3:
            bad.append(s_.replace(",", "") + ",")
        return item("Which sentence uses a comma correctly with a name?", s_, bad[:3], "Use a comma to set off the name of the person you are talking to (<b>%s</b>)." % n)

    def m_yesno():
        w = R.choice(["Yes", "No"])
        rest = R.choice(["I finished my homework.", "thank you.", "I have not seen it.", "we can go now.", "the store is open.", "you may leave early.",
                         "I would like more soup.", "it is not raining.", "I packed my lunch.", "that is my coat.", "the library is closed today.", "we are not late.",
                         "I can help you.", "I don't want any dessert.", "the answer is correct.", "I have a pencil you can borrow."])
        if w == "No" and rest == "we can go now.":
            return None
        good = "%s, %s" % (w, rest)
        bad = ["%s %s" % (w, rest), "%s; %s" % (w, rest), "%s %s" % (w + ",", rest.replace(" ", ", ", 1))]
        return item("Which sentence is punctuated correctly?", good, bad, "Put a comma after <b>yes</b> or <b>no</b> at the start of a sentence.")

    def m_tag():
        s_ = R.choice(TAGS)
        main, tag = s_.split(", ")
        bad = ["%s %s" % (main, tag), "%s, %s" % (main, tag.rstrip("?") + "."), "%s %s," % (main, tag.rstrip("?")) + "?"]
        return item("Which sentence with a tag question is punctuated correctly?", s_, bad, "Use a comma before a tag question and end with a question mark.")

    def m_why():
        k = R.randint(0, 2)
        if k == 0:
            n, a, b = R.choice(ADDRESS)
            s_ = R.choice([a, b])
            ans = "to set off the name of the person being spoken to"
        elif k == 1:
            s_ = "%s, %s" % (R.choice(["Yes", "No"]), R.choice(["I finished my homework.", "thank you.", "the store is open."]))
            ans = "to set off yes or no"
        else:
            s_ = R.choice(TAGS)
            ans = "to set off a tag question"
        ch = ["to set off the name of the person being spoken to", "to set off yes or no", "to set off a tag question", "to separate items in a series"]
        return item("Why is the comma used in this sentence?<br>%s" % q(s_), ans, [c for c in ch if c != ans], "The comma is used %s." % ans)

    sets = U.sets([
        ("Names (direct address)", [(m_addr, 16), (m_why, 4)]),
        ("Yes and no", [(m_yesno, 16), (m_why, 4)]),
        ("Tag questions", [(m_tag, 10), (m_why, 10)]),
        ("Why the comma?", [(m_why, 12), (m_addr, 8)]),
        ("Mixed practice", [(m_addr, 6), (m_yesno, 6), (m_tag, 8)]),
    ])
    body = lesson(
        "<p>Use a comma to set off:</p><ul><li><b>yes</b> and <b>no</b>: <i>Yes, I can come.</i></li>"
        "<li>a <b>tag question</b> at the end: <i>It's cold today, isn't it?</i></li>"
        "<li>the <b>name of the person you are talking to</b> (direct address): <i>Maya, please close the door.</i> <i>Thank you, Grandpa.</i></li></ul>"
        "<p>Commas change meaning: <i>Let's eat, Grandma!</i> (talking to Grandma) is very different from <i>Let's eat Grandma!</i></p>",
        [("<i>Can I have a snack Mom?</i>", ["You are talking to Mom.", "Comma before her name."], "Can I have a snack, Mom?"),
         ("<i>You like pizza don't you?</i>", ["don't you? is a tag question."], "You like pizza, don't you?")],
        ["Forgetting the comma before a name at the end of a sentence.", "Leaving out the comma after yes or no.", "Using a period at the end of a tag question."])
    faq = [("What is direct address?", "Speaking directly to someone by name: Leo, come here. The name is set off with a comma."),
           ("What is a tag question?", "A short question added to the end of a statement, like isn't it? or didn't you? It follows a comma."),
           ("Why are commas with names important?", "They show who is being spoken to and prevent confusion: Let's eat, Grandma!")]
    return dict(code="L.5.2c", std="Use a comma to set off the words yes and no (e.g., Yes, thank you), to set off a tag question from the rest of the sentence (e.g., It's true, isn't it?), and to indicate direct address (e.g., Is that you, Steve?).",
                title="Commas with Yes, No, Tag Questions and Names", short="Commas with names",
                meta="Free Grade 5 comma worksheets: commas after yes and no, before tag questions and in direct address. 100 questions with answers (Common Core L.5.2c).",
                kb="Commas set off yes, no, names and tag questions", ks="Yes, I can. Maya, come here. It's cold, isn't it?",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ titles
TITLED = [("book", "The Secret Garden of Maple Street", "italics"), ("book", "Journey to the Ice Cave", "italics"), ("movie", "The Robot Who Learned to Dance", "italics"),
          ("magazine", "Young Explorers", "italics"), ("newspaper", "The Riverside Times", "italics"), ("TV show", "Science Detectives", "italics"),
          ("album", "Songs for a Rainy Day", "italics"), ("play", "The Lost Crown", "italics"), ("movie", "Ocean Rescue", "italics"), ("book", "Ten Days on Mars", "italics"),
          ("song", "Sunshine on the Porch", "quotes"), ("poem", "The Lonely Lighthouse", "quotes"), ("short story", "The Missing Mitten", "quotes"),
          ("chapter", "A Storm at Sea", "quotes"), ("article", "How Bees Make Honey", "quotes"), ("TV episode", "The Case of the Wobbly Bridge", "quotes"),
          ("song", "Run with the Wind", "quotes"), ("poem", "Snow on the Hill", "quotes"), ("article", "Five Tips for a Better Garden", "quotes"), ("short story", "The Talking Tree", "quotes"),
          ("book", "The Last Dragon of Willow Creek", "italics"), ("movie", "Penguins on Parade", "italics"), ("magazine", "Kids Discover Science", "italics"),
          ("newspaper", "The Lakeside Herald", "italics"), ("TV show", "Backyard Builders", "italics"), ("album", "Music for the Road", "italics"), ("play", "A Night at the Castle", "italics"),
          ("book", "The Mystery of the Silver Key", "italics"), ("movie", "The Giant Garden", "italics"), ("magazine", "Animal World", "italics"), ("book", "Rivers of the World", "italics"),
          ("song", "Home by the Sea", "quotes"), ("poem", "The Owl at Midnight", "quotes"), ("short story", "A Gift for Grandpa", "quotes"), ("chapter", "The Secret Door", "quotes"),
          ("article", "Why the Sky Is Blue", "quotes"), ("TV episode", "The Great Bake-Off", "quotes"), ("song", "Paper Boats", "quotes"), ("poem", "City Rain", "quotes"),
          ("chapter", "Lost in the Fog", "quotes"), ("article", "Saving the Sea Turtles", "quotes"), ("short story", "The Brave Little Boat", "quotes"), ("TV episode", "Missing in the Museum", "quotes")]


def u_titles(U, P):
    R = U.R

    def show(t, k):
        return ("<i>%s</i>" % t) if k == "italics" else "“%s”" % t

    def m_which():
        kind, t, k = R.choice(TITLED)
        good = "We read %s in class." % show(t, k)
        other = "quotes" if k == "italics" else "italics"
        bad = ["We read %s in class." % show(t, other), "We read %s in class." % t, "We read <i>“%s”</i> in class." % t]
        return item("Which sentence shows the title of the %s correctly?" % kind, good, bad,
                    "Titles of %s go in %s." % ("long works like books, movies and magazines" if k == "italics" else "short works like songs, poems and articles", "italics (or underlined when handwritten)" if k == "italics" else "quotation marks"))

    def m_rule():
        kind, t, k = R.choice(TITLED)
        a = "italics (or underlining)" if k == "italics" else "quotation marks"
        return item("How should you show the title of a <b>%s</b>?" % kind, a, [x for x in ["italics (or underlining)", "quotation marks", "all capital letters", "parentheses"] if x != a],
                    "A %s is a %s work, so use %s." % (kind, "long" if k == "italics" else "short", a))

    def m_both():
        a = R.choice([x for x in TITLED if x[2] == "italics"])
        b = R.choice([x for x in TITLED if x[2] == "quotes" and x[0] in ("chapter", "poem", "short story", "article", "song")])
        if b[0] == "chapter":
            good = "My favorite chapter in %s is %s." % (show(a[1], "italics"), show(b[1], "quotes"))
            bad = ["My favorite chapter in %s is %s." % (show(a[1], "quotes"), show(b[1], "italics")), "My favorite chapter in %s is %s." % (show(a[1], "quotes"), show(b[1], "quotes")),
                   "My favorite chapter in %s is %s." % (show(a[1], "italics"), show(b[1], "italics"))]
        else:
            good = "The %s %s appeared in %s." % (b[0], show(b[1], "quotes"), show(a[1], "italics"))
            bad = ["The %s %s appeared in %s." % (b[0], show(b[1], "italics"), show(a[1], "quotes")), "The %s %s appeared in %s." % (b[0], show(b[1], "quotes"), show(a[1], "quotes")),
                   "The %s %s appeared in %s." % (b[0], show(b[1], "italics"), show(a[1], "italics"))]
        return item("Which sentence shows both titles correctly?", good, bad, "Long works (the %s) use italics; short works (the %s) use quotation marks." % (a[0], b[0]))

    def m_long():
        kind, t, k = R.choice(TITLED)
        a = "a long work (italics)" if k == "italics" else "a short work (quotation marks)"
        return item("Is a <b>%s</b> a long work or a short work?" % kind, a, [x for x in ["a long work (italics)", "a short work (quotation marks)", "not a title", "a proper noun that needs no marks"] if x != a],
                    "A %s is %s." % (kind, a))

    sets = U.sets([
        ("Italics or quotation marks?", [(m_rule, 10), (m_long, 10)]),
        ("Titles of long works", [(m_which, 20)]),
        ("Titles of short works", [(m_which, 20)]),
        ("Two titles in one sentence", [(m_both, 20)]),
        ("Mixed practice", [(m_which, 6), (m_both, 8), (m_rule, 6)]),
    ])
    body = lesson(
        "<p>Show titles so readers know they are names of works.</p>"
        "<ul><li><b>Italics</b> (or <u>underlining</u> when handwritten) for <b>long works</b>: books, movies, magazines, newspapers, TV shows, albums, plays.</li>"
        "<li><b>Quotation marks</b> for <b>short works</b> or parts of long works: songs, poems, short stories, articles, chapters, TV episodes.</li></ul>"
        "<p>Tip: if it could be <b>inside</b> another work (a chapter in a book, a song on an album), use quotation marks.</p>",
        [("A song called Sunshine on the Porch", ["A song is short."], "“Sunshine on the Porch”"), ("A book called Ten Days on Mars", ["A book is long."], "<i>Ten Days on Mars</i>")],
        ["Putting a book title in quotation marks.", "Using both italics and quotation marks.", "Forgetting to capitalize the important words in the title."])
    faq = [("When do you underline a title?", "When writing by hand, underline titles that would be in italics when typed: books, movies, magazines."),
           ("Do song titles go in italics?", "No. Songs are short works, so they go in quotation marks. Albums go in italics."),
           ("How do I show the title of a chapter?", "Use quotation marks for the chapter and italics for the book: “A Storm at Sea” in Journey to the Ice Cave.")]
    return dict(code="L.5.2d", std="Use underlining, quotation marks, or italics to indicate titles of works.", title="Punctuating Titles: Italics and Quotation Marks",
                short="Punctuating titles", meta="Free Grade 5 worksheets on punctuating titles: italics or underlining for books and movies, quotation marks for songs, poems and articles. 100 questions with answers (Common Core L.5.2d).",
                kb="Long works in italics, short works in quotes", ks="Books, movies, magazines: italics. Songs, poems, articles, chapters: quotation marks.",
                body=body, faq=faq, sets=sets)


UNITS = [("conjunctions-prepositions-and-interjections", 1, u_cpi), ("perfect-verb-tenses", 2, u_perfect), ("verb-tense-shifts", 3, u_shifts),
         ("correlative-conjunctions", 4, u_correlative), ("commas-in-a-series-and-after-introductions", 5, u_commas_series),
         ("commas-with-yes-no-tag-questions-and-names", 6, u_commas_address), ("punctuating-titles", 7, u_titles)]
