# -*- coding: utf-8 -*-
"""US ELA Grade 8 – Language units (L.8.1, L.8.2, L.8.4, L.8.5). All sentences written for this site."""
import re
from ela_common import item, lesson, q, u, cap

PAS = "<span class='pas'>%s</span>"

# ------------------------------------------------------------ verbals (L.8.1a)
# [phrase|kind|function]  kind: g gerund, p participle, i infinitive. function: n noun, a adjective, v adverb
VB = ["[Swimming laps|g|n] keeps my grandmother strong.",
      "My brother enjoys [building model planes|g|n].",
      "[Reading graphic novels|g|n] is Ana’s favorite hobby.",
      "The class talked about [protecting the wetlands|g|n].",
      "Leo’s hobby is [collecting old coins|g|n].",
      "[Cooking dinner for six people|g|n] takes a lot of time.",
      "We were tired of [waiting in line|g|n].",
      "Maya practiced [juggling three oranges|g|n].",
      "[Learning sign language|g|n] helped Sam talk with his cousin.",
      "Nobody minded [cleaning up after the party|g|n].",
      "Her greatest talent is [telling funny stories|g|n].",
      "[Skateboarding down that hill|g|n] is dangerous.",
      "The coach thanked us for [cheering so loudly|g|n].",
      "I can’t imagine [living without music|g|n].",
      "[Planting trees|g|n] was the club’s first project.",
      "[Covered in mud|p|a], the puppy raced into the kitchen.",
      "The [broken|p|a] window let in a cold draft.",
      "[Smiling at the crowd|p|a], the singer stepped onto the stage.",
      "We hiked past a [rushing|p|a] waterfall.",
      "The students, [excited about the trip|p|a], could not sit still.",
      "[Exhausted from the long hike|p|a], Omar fell asleep on the bus.",
      "A [frightened|p|a] kitten hid under the porch.",
      "The bread, [baked this morning|p|a], was still warm.",
      "[Holding the map upside down|p|a], Dad insisted we were not lost.",
      "The [crying|p|a] baby finally fell asleep.",
      "[Hidden behind the bookcase|p|a], the old letter stayed secret for years.",
      "Grandpa fixed the [squeaking|p|a] door.",
      "[Laughing at the joke|p|a], Priya nearly dropped her tray.",
      "The [melted|p|a] snow turned the yard into mud.",
      "[Determined to finish first|p|a], Jordan ran even faster.",
      "[To become a pilot|i|n] is Rosa’s dream.",
      "Ben wants [to learn the guitar|i|n].",
      "Our plan is [to leave at sunrise|i|n].",
      "She has a lot of homework [to finish tonight|i|a].",
      "The museum is the best place [to see dinosaur bones|i|a].",
      "Ethan saved his money [to buy a new bike|i|v].",
      "We went to the library [to return our books|i|v].",
      "I need a pencil [to write with|i|a].",
      "The team practiced every day [to prepare for the finals|i|v].",
      "[To finish the puzzle|i|n] took us three hours.",
      "Kim was happy [to see her old friends|i|v].",
      "Mom decided [to paint the kitchen yellow|i|n].",
      "That is the movie [to watch this weekend|i|a].",
      "The scientists traveled to Alaska [to study glaciers|i|v].",
      "He tried [to fix the leaky faucet|i|n]."]
VB_KIND = {"g": "gerund", "p": "participle", "i": "infinitive"}
VB_FUNC = {"n": "as a noun", "a": "as an adjective", "v": "as an adverb"}
VB_E = {"g": "A <b>gerund</b> is an -ing verb used as a noun.", "p": "A <b>participle</b> is a verb form (often -ing or -ed) used as an adjective.",
        "i": "An <b>infinitive</b> is <i>to</i> + a verb. It can work as a noun, an adjective or an adverb."}


def vb_parse(s):
    m = re.search(r"\[([^|\]]+)\|(\w)\|(\w)\]", s)
    return m.group(1), m.group(2), m.group(3), s[:m.start()] + "%s" + s[m.end():]


def u_verbals(U, P):
    R = U.R

    def m_type():
        ph, k, f, fr = vb_parse(R.choice(VB))
        wr = [x for x in ("gerund", "participle", "infinitive") if x != VB_KIND[k]] + ["the main verb"]
        return item("What kind of verbal is the underlined phrase?<br>%s" % q(fr % u(ph)), VB_KIND[k], wr, VB_E[k])

    def m_func():
        ph, k, f, fr = vb_parse(R.choice(VB))
        wr = [x for x in VB_FUNC.values() if x != VB_FUNC[f]] + ["as the main verb"]
        why = {"n": "It names a thing or action, like a noun (it answers <i>what?</i>).", "a": "It describes a noun, like an adjective (it answers <i>which one?</i>).",
               "v": "It tells why or how, like an adverb."}[f]
        return item("How is the underlined verbal used in this sentence?<br>%s" % q(fr % u(ph)), VB_FUNC[f], wr, "This is a %s. %s" % (VB_KIND[k], why))

    def m_find():
        k = R.choice("gpi")
        s = R.choice([x for x in VB if "|%s|" % k in x])
        ph, k, f, fr = vb_parse(s)
        head = " ".join(ph.split()[:2 if k == "i" else 1])
        rest = re.sub(r"[^\w’ ]", " ", fr % ph).split()
        hw = head.lower().split()
        pool = [w for w in rest if len(w) > 2 and not w.endswith("ing") and w.lower() not in hw + ["the", "that", "this", "with", "from", "were", "could", "about", "and", "for", "her", "our", "his"]]
        if len(set(pool)) < 3:
            return None
        return item("Which word or words in this sentence form %s?<br>%s" % ({"g": "a <b>gerund</b>", "p": "a <b>participle</b>", "i": "an <b>infinitive</b>"}[k], q(fr % ph)), head, R.sample(sorted(set(pool)), 3), VB_E[k])

    def m_pick():
        k = R.choice("gpi")
        good = vb_parse(R.choice([x for x in VB if "|%s|" % k in x]))
        others = [vb_parse(x) for x in R.sample([x for x in VB if "|%s|" % k not in x], 3)]
        return item("Which sentence contains %s?" % {"g": "a <b>gerund</b>", "p": "a <b>participle</b>", "i": "an <b>infinitive</b>"}[k], good[3] % good[0], [o[3] % o[0] for o in others], VB_E[k])

    sets = U.sets([
        ("Gerund, participle or infinitive?", [(m_type, 20)]),
        ("Find the verbal", [(m_find, 20)]),
        ("How is the verbal used?", [(m_func, 20)]),
        ("Which sentence has it?", [(m_pick, 20)]),
        ("Mixed practice", [(m_type, 7), (m_func, 7), (m_find, 6)]),
    ])
    body = lesson(
        "<p>A <b>verbal</b> looks like a verb but does the job of another part of speech.</p>"
        "<ul><li><b>Gerund</b> (-ing) = noun: <i><u>Swimming</u> keeps me strong.</i></li>"
        "<li><b>Participle</b> (-ing or -ed) = adjective: <i>The <u>broken</u> window let in cold air.</i></li>"
        "<li><b>Infinitive</b> (to + verb) = noun, adjective or adverb: <i>Ben wants <u>to learn</u> guitar.</i></li></ul>"
        "<p>Ask what job the word does: Is it a thing (noun)? Does it describe a noun (adjective)? Does it tell why (adverb)?</p>",
        [("The crying baby fell asleep.", ["crying describes baby.", "A verb form used as an adjective is a participle."], "crying = participle"),
         ("She saved money to buy a bike.", ["to buy tells why she saved.", "It works as an adverb."], "to buy a bike = infinitive used as an adverb")],
        ["Calling every -ing word a gerund. If it describes a noun, it is a participle.", "Confusing the main verb (is swimming) with a verbal.",
         "Thinking an infinitive is always a noun."])
    faq = [("How can I tell a gerund from a participle?", "Both can end in -ing. A gerund is used as a noun (Running is fun). A participle describes a noun (the running water)."),
           ("Is was running a verbal?", "No. When an -ing word follows a helping verb like was, it is part of the main verb."),
           ("Why should I use verbals?", "Verbal phrases let you pack more detail into a sentence and vary how sentences begin.")]
    return dict(code="L.8.1a", std="Explain the function of verbals (gerunds, participles, infinitives) in general and their function in particular sentences.",
                title="Verbals: Gerunds, Participles and Infinitives", short="Verbals",
                meta="Free Grade 8 verbals worksheets: identify gerunds, participles and infinitives and explain how each is used in a sentence. 100 questions with answers (Common Core L.8.1a).",
                kb="Gerunds, participles and infinitives", ks="A verbal looks like a verb but works as a noun, an adjective or an adverb.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ active and passive voice (L.8.1b)
# (doer, past, past participle, receiver, receiver is plural, tail)
AV = [("the chef", "cooked", "cooked", "the soup", 0, ""), ("Maria", "wrote", "written", "the poem", 0, ""),
      ("the storm", "knocked", "knocked", "the trees", 1, " down"), ("our class", "planted", "planted", "the garden", 0, " last spring"),
      ("the dog", "chewed", "chewed", "my shoes", 1, ""), ("a famous architect", "designed", "designed", "the library", 0, ""),
      ("the principal", "announced", "announced", "the winners", 1, " this morning"), ("Leo", "broke", "broken", "the vase", 0, ""),
      ("the volunteers", "cleaned", "cleaned", "the beach", 0, " on Saturday"), ("the jury", "reached", "reached", "a verdict", 0, " after two days"),
      ("my aunt", "baked", "baked", "the cookies", 1, ""), ("the mayor", "opened", "opened", "the new bridge", 0, ""),
      ("the coach", "chose", "chosen", "the captains", 1, ""), ("a lightning strike", "started", "started", "the fire", 0, ""),
      ("the students", "painted", "painted", "the mural", 0, ""), ("the scientists", "discovered", "discovered", "a new species", 0, ""),
      ("Grandpa", "built", "built", "the treehouse", 0, " in one weekend"), ("the referee", "stopped", "stopped", "the game", 0, ""),
      ("the band", "played", "played", "the anthem", 0, ""), ("thousands of fans", "watched", "watched", "the final match", 0, ""),
      ("the museum", "returned", "returned", "the paintings", 1, " to their owners"), ("Ms. Ortiz", "graded", "graded", "the essays", 1, ""),
      ("the wind", "scattered", "scattered", "the leaves", 1, " across the yard"), ("the city", "repaired", "repaired", "the potholes", 1, ""),
      ("my sister", "drew", "drawn", "the map", 0, ""), ("the company", "recalled", "recalled", "the toys", 1, ""),
      ("the reporter", "interviewed", "interviewed", "the astronaut", 0, ""), ("the mechanic", "fixed", "fixed", "our car", 0, " quickly"),
      ("a hungry raccoon", "tipped", "tipped", "the trash cans", 1, " over"), ("the firefighters", "rescued", "rescued", "the hikers", 1, ""),
      ("Jamal", "sang", "sung", "the solo", 0, ""), ("the flood", "damaged", "damaged", "the bridges", 1, "")]
PRESENT = {"cooked": "cooks", "wrote": "writes", "planted": "plants", "chewed": "chews", "designed": "designs", "announced": "announces", "broke": "breaks",
           "cleaned": "cleans", "reached": "reaches", "baked": "bakes", "opened": "opens", "chose": "chooses", "started": "starts", "painted": "paints",
           "discovered": "discovers", "built": "builds", "stopped": "stops", "played": "plays", "watched": "watches", "returned": "returns",
           "graded": "grades", "scattered": "scatters", "repaired": "repairs", "drew": "draws", "recalled": "recalls", "interviewed": "interviews",
           "fixed": "fixes", "tipped": "tips", "rescued": "rescues", "sang": "sings", "damaged": "damages", "knocked": "knocks"}


def act(t):
    return "%s %s %s%s." % (cap(t[0]), t[1], t[3], t[5])


def pas(t, be=None):
    be = be or ("were" if t[4] else "was")
    return "%s %s %s%s by %s." % (cap(t[3]), be, t[2], t[5], t[0])


def u_voice(U, P):
    R = U.R

    def m_which():
        want = R.choice(["passive", "active"])
        ts = R.sample(AV, 4)
        f = pas if want == "passive" else act
        g = act if want == "passive" else pas
        return item("Which sentence is in the <b>%s voice</b>?" % want, f(ts[0]), [g(t) for t in ts[1:]],
                    "In the passive voice, the receiver of the action comes first, with a form of <i>be</i> + a past participle (was cooked, were chosen)."
                    if want == "passive" else "In the active voice, the doer of the action is the subject and comes first.")

    def m_topas():
        t = R.choice(AV)
        wrong_be = pas(t, "was" if t[4] else "were")
        flip = "%s %s %s%s by %s." % (cap(t[0]), "was", t[2], t[5], t[3])
        tense = pas(t, "are" if t[4] else "is")
        return item("Which sentence changes this one to the <b>passive voice</b> without changing its meaning?<br>%s" % q(act(t)), pas(t), [wrong_be, flip, tense],
                    "The receiver (%s) becomes the subject, <i>%s %s</i> keeps the past tense, and the doer moves to a <i>by</i> phrase." % (t[3], "were" if t[4] else "was", t[2]))

    def m_toact():
        t = R.choice(AV)
        flip = "%s %s %s%s." % (cap(t[3]), t[1], t[0], t[5])
        tense = "%s %s %s%s." % (cap(t[0]), PRESENT[t[1]], t[3], t[5])
        keep = "%s %s %s%s." % (cap(t[3]), "were" if t[4] else "was", t[2], t[5])
        return item("Which sentence changes this one to the <b>active voice</b>?<br>%s" % q(pas(t)), act(t), [flip, tense, keep],
                    "The doer (%s) becomes the subject and comes first. Keep the past tense: <i>%s</i>." % (t[0], t[1]))

    def m_doer():
        t = R.choice(AV)
        o = R.sample([x for x in AV if x != t], 2)
        return item("Who or what <b>performs the action</b> in this sentence?<br>%s" % q(pas(t)), t[0], [t[3], o[0][0], o[1][3]],
                    "In a passive sentence, the doer often appears after <i>by</i>: by %s." % t[0])

    sets = U.sets([
        ("Active or passive?", [(m_which, 20)]),
        ("Who does the action?", [(m_doer, 20)]),
        ("Change to the passive voice", [(m_topas, 20)]),
        ("Change to the active voice", [(m_toact, 20)]),
        ("Mixed practice", [(m_topas, 7), (m_toact, 7), (m_doer, 6)]),
    ])
    body = lesson(
        "<p>In the <b>active voice</b>, the subject does the action. In the <b>passive voice</b>, the subject receives the action.</p>"
        "<ul><li>Active: <i>The chef cooked the soup.</i></li>"
        "<li>Passive: <i>The soup was cooked by the chef.</i> (form of <b>be</b> + past participle)</li></ul>"
        "<p>Active voice is usually clearer and stronger. The passive voice is useful when the doer is unknown or less important: <i>My bike was stolen.</i></p>",
        [("The coach chose the captains.", ["Receiver: the captains (plural) → were.", "chose → chosen."], "The captains were chosen by the coach."),
         ("The vase was broken by Leo.", ["Doer: Leo.", "Put Leo first and use the past tense broke."], "Leo broke the vase.")],
        ["Using was with a plural subject (The cookies was baked).", "Using the past tense instead of the past participle (was wrote → was written).",
         "Switching who did what when changing the voice."])
    faq = [("Is the passive voice wrong?", "No. It is correct grammar, but too much of it makes writing wordy. Use it when the doer is unknown or not important."),
           ("How do I spot the passive voice?", "Look for a form of be (is, was, were, been) followed by a past participle, often with a by phrase."),
           ("Does every passive sentence have a by phrase?", "No. The window was broken is passive even though it does not say who broke it.")]
    return dict(code="L.8.1b", std="Form and use verbs in the active and passive voice.",
                title="Active and Passive Voice", short="Active and passive voice",
                meta="Free Grade 8 active and passive voice worksheets: identify the voice, find the doer and change sentences between active and passive. 100 questions with answers (Common Core L.8.1b).",
                kb="Who does the action?", ks="Active: the subject acts. Passive: the subject receives the action (was + past participle).",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ verb moods (L.8.1c)
MOODS = {"indicative": ["The museum opens at nine o’clock.", "Our team won the championship last year.", "Penguins cannot fly.", "My cousin lives in Denver.",
                        "The bus was late again this morning.", "Sunflowers turn toward the sun.", "We are reading a novel about the ocean.",
                        "The library has a new 3D printer.", "Water boils at 212 degrees Fahrenheit.", "Grandma visits us every summer.",
                        "The store closed early because of the snow.", "Owls hunt mostly at night."],
         "imperative": ["Close the door behind you.", "Please turn off your phones.", "Add two cups of flour to the bowl.", "Don’t touch the wet paint.",
                        "Take the second left after the park.", "Hand in your essays by Friday.", "Wear a helmet when you ride.", "Stir the soup slowly.",
                        "Listen carefully to the directions.", "Bring a jacket tonight.", "Put the books back on the shelf.", "Be kind to the new student."],
         "interrogative": ["Did you finish the science project?", "Where is the nearest bus stop?", "How many moons does Mars have?", "Why is the sky blue?",
                           "Can you help me carry these boxes?", "When does the concert start?", "Who borrowed my red pen?", "Have you ever seen a meteor shower?",
                           "Which trail leads to the lake?", "Is the cafeteria open today?", "What time does the movie end?", "Are you going to the game?"],
         "conditional": ["I would join the band if I had more time.", "We could win the game with a little more practice.",
                         "She might enjoy the play if she gave it a chance.", "With a map, we would have found the cave sooner.",
                         "He could fix the bike if he had the right tools.", "They would visit more often if they lived closer.",
                         "You might see a whale on the boat tour.", "I would have called, but my phone died.",
                         "The plants would grow faster with more sunlight.", "We might go camping if the weather clears.",
                         "Dad would cook dinner if he got home earlier.", "The team could have scored in the last minute."],
         "subjunctive": ["I wish I were taller.", "The doctor recommends that he rest for a week.", "If only it were Friday!",
                         "The coach insists that every player be on time.", "It is important that she bring her inhaler.",
                         "I wish my brother were here to see this.", "The rules require that each student wear a badge.",
                         "If I were the principal, I would add more recess.", "Our teacher asked that he read the chapter again.",
                         "It is essential that the form be signed by Friday.", "Mom suggested that Leo call his grandmother.",
                         "Long live the king!"]}
MOOD_E = {"indicative": "The <b>indicative</b> mood states a fact or an opinion.", "imperative": "The <b>imperative</b> mood gives a command or request.",
          "interrogative": "The <b>interrogative</b> mood asks a question.",
          "conditional": "The <b>conditional</b> mood shows what could, would or might happen.",
          "subjunctive": "The <b>subjunctive</b> mood shows a wish, a demand, a suggestion or something contrary to fact (I wish I were…, that he be…)."}
NAMES8 = ["Maya", "Leo", "Priya", "Marcus", "Elena", "Jordan", "Aiden", "Sofia"]
# (template, answer, wrongs) {s} = a singular subject
SUBJ = [("I wish {s} ___ here today.", "were", ["was", "is", "be"]),
        ("If {s} ___ the captain, the team would practice daily.", "were", ["was", "is", "be"]),
        ("If only {s} ___ more patient!", "were", ["was", "is", "being"]),
        ("The rules require that {s} ___ an ID badge.", "wear", ["wears", "wore", "wearing"]),
        ("Our coach insists that {s} ___ on time.", "be", ["is", "was", "being"]),
        ("It is important that {s} ___ water during the race.", "drink", ["drinks", "drank", "drinking"]),
        ("The doctor recommended that {s} ___ in bed for two days.", "stay", ["stays", "stayed", "staying"]),
        ("The teacher asked that {s} ___ quietly during the test.", "work", ["works", "worked", "working"]),
        ("It is essential that {s} ___ the form by Friday.", "submit", ["submits", "submitted", "submitting"]),
        ("The principal demands that {s} ___ the hallway clean.", "keep", ["keeps", "kept", "keeping"]),
        ("It is vital that {s} ___ informed about the change.", "be", ["is", "was", "are"]),
        ("I suggest that {s} ___ the directions twice.", "check", ["checks", "checked", "checking"]),
        ("The judge ordered that {s} ___ the fine.", "pay", ["pays", "paid", "paying"]),
        ("Mom prefers that {s} ___ home before dark.", "come", ["comes", "came", "coming"])]


def u_moods(U, P):
    R = U.R
    ML = list(MOODS)

    def m_id():
        k = R.choice(ML)
        s = R.choice(MOODS[k])
        return item("What is the mood of the verb in this sentence?<br>%s" % q(s), k, R.sample([x for x in ML if x != k], 3), MOOD_E[k])

    def m_pick():
        k = R.choice(ML)
        o = R.sample([x for x in ML if x != k], 3)
        return item("Which sentence is in the <b>%s</b> mood?" % k, R.choice(MOODS[k]), [R.choice(MOODS[x]) for x in o], MOOD_E[k])

    def m_subj():
        t, a, wr = R.choice(SUBJ)
        s = R.choice(NAMES8)
        return item("Choose the correct verb in the <b>subjunctive</b> mood.<br>%s" % q(t.format(s=s)), a, wr,
                    "The subjunctive uses <i>were</i> for wishes and things that are not true, and the base form (be, wear, stay) after demands and suggestions with <i>that</i>.")

    sets = U.sets([
        ("Name the mood", [(m_id, 20)]),
        ("Which sentence is it?", [(m_pick, 20)]),
        ("The subjunctive mood", [(m_subj, 20)]),
        ("More moods", [(m_id, 10), (m_pick, 10)]),
        ("Mixed practice", [(m_id, 7), (m_pick, 7), (m_subj, 6)]),
    ])
    body = lesson(
        "<p>The <b>mood</b> of a verb shows the speaker’s purpose.</p>"
        "<ul><li><b>Indicative</b>: states a fact. <i>The museum opens at nine.</i></li>"
        "<li><b>Imperative</b>: gives a command. <i>Close the door.</i></li>"
        "<li><b>Interrogative</b>: asks a question. <i>Did you finish?</i></li>"
        "<li><b>Conditional</b>: what would, could or might happen. <i>I would join if I had time.</i></li>"
        "<li><b>Subjunctive</b>: a wish, demand or unreal situation. <i>I wish I were taller. The coach insists that he be on time.</i></li></ul>",
        [("It is important that she bring her inhaler.", ["A demand with that.", "Use the base form bring, not brings."], "subjunctive"),
         ("We could win with more practice.", ["could shows a possibility."], "conditional")],
        ["Writing I wish I was instead of I wish I were in formal writing.", "Adding -s after that in demands: that he brings → that he bring.",
         "Calling every sentence with if conditional; If only it were Friday! is subjunctive."])
    faq = [("Why is it I wish I were and not I wish I was?", "Wishes describe something that is not true, so they use the subjunctive were for every subject."),
           ("What words often signal the subjunctive?", "wish, if only, and verbs like insist, require, recommend and suggest followed by that."),
           ("Is the imperative mood rude?", "Not always. Please hand in your essays is polite and still imperative.")]
    return dict(code="L.8.1c", std="Form and use verbs in the indicative, imperative, interrogative, conditional, and subjunctive mood.",
                title="Verb Moods: Indicative, Imperative, Conditional and Subjunctive", short="Verb moods",
                meta="Free Grade 8 verb mood worksheets: indicative, imperative, interrogative, conditional and subjunctive. Name the mood and use the subjunctive correctly. 100 questions with answers (Common Core L.8.1c).",
                kb="Fact, command, question, maybe or wish?", ks="The mood of a verb shows whether you state, command, ask, imagine a possibility or wish.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ shifts in voice and mood (L.8.1d)
SK = {"ap": "a shift from active to passive voice", "pa": "a shift from passive to active voice",
      "ii": "a shift from imperative to indicative mood", "si": "a shift from subjunctive to indicative mood"}
# (shifted sentence, corrected sentence, another wrong fix, kind)
SH = [("Our class planted the trees, and then the flowers were watered by us.", "Our class planted the trees, and then we watered the flowers.",
       "Our class planted the trees, and then the flowers watered us.", "ap"),
      ("Maya opened the box, and a strange note was found by her.", "Maya opened the box and found a strange note.",
       "Maya opened the box, and a strange note was finding her.", "ap"),
      ("The chef chopped the onions, and the garlic was crushed by him.", "The chef chopped the onions and crushed the garlic.",
       "The chef chopped the onions, and the garlic crushed him.", "ap"),
      ("Leo wrote the speech, and it was practiced by him all week.", "Leo wrote the speech and practiced it all week.",
       "Leo wrote the speech, and it practiced him all week.", "ap"),
      ("We pitched the tent, and then the campfire was built by us.", "We pitched the tent, and then we built the campfire.",
       "We pitched the tent, and then the campfire builds us.", "ap"),
      ("The students cleaned the park, and the trash bags were carried to the truck by them.", "The students cleaned the park and carried the trash bags to the truck.",
       "The students cleaned the park, and the truck was carrying them.", "ap"),
      ("Priya baked the bread, and the pies were decorated by her.", "Priya baked the bread and decorated the pies.",
       "Priya baked the bread, and the pies decorated by her.", "ap"),
      ("The firefighters reached the house, and the family was rescued by them.", "The firefighters reached the house and rescued the family.",
       "The firefighters reached the house, and they were rescued by the family.", "ap"),
      ("Dad fixed the sink, and the leaky faucet was replaced by him.", "Dad fixed the sink and replaced the leaky faucet.",
       "Dad fixed the sink, and him replaced the leaky faucet.", "ap"),
      ("I read the instructions, and then the model was assembled by me.", "I read the instructions, and then I assembled the model.",
       "I read the instructions, and then the model assembled me.", "ap"),
      ("The book was written by Ms. Lee, and she also drew the pictures.", "Ms. Lee wrote the book, and she also drew the pictures.",
       "The book was written by Ms. Lee, and the pictures also drew her.", "pa"),
      ("The game was won by our team, and we celebrated with pizza.", "Our team won the game, and we celebrated with pizza.",
       "The game was won by our team, and pizza celebrated with us.", "pa"),
      ("The mural was painted by the art club, and they unveiled it on Monday.", "The art club painted the mural and unveiled it on Monday.",
       "The mural was painted by the art club, and it unveiled them on Monday.", "pa"),
      ("The cake was baked by Grandma, and she frosted it with lemon icing.", "Grandma baked the cake and frosted it with lemon icing.",
       "The cake was baked by Grandma, and it frosted her with lemon icing.", "pa"),
      ("Open your notebooks, and you should copy the problem.", "Open your notebooks, and copy the problem.",
       "Open your notebooks, and you copied the problem.", "ii"),
      ("Preheat the oven, and then you will mix the flour and sugar.", "Preheat the oven, and then mix the flour and sugar.",
       "Preheat the oven, and then you mixed the flour and sugar.", "ii"),
      ("Turn left at the bank, and you need to go two blocks.", "Turn left at the bank, and go two blocks.",
       "Turn left at the bank, and you went two blocks.", "ii"),
      ("Read the poem twice, and you should underline the similes.", "Read the poem twice, and underline the similes.",
       "Read the poem twice, and you underlined the similes.", "ii"),
      ("Rinse the brushes, and then you can put them on the rack.", "Rinse the brushes, and then put them on the rack.",
       "Rinse the brushes, and then you put them on the rack yesterday.", "ii"),
      ("Wear a helmet, and you should also check your brakes.", "Wear a helmet, and also check your brakes.",
       "Wear a helmet, and you also checked your brakes.", "ii"),
      ("Fill the bottle with water, and you will add three drops of dye.", "Fill the bottle with water, and add three drops of dye.",
       "Fill the bottle with water, and you added three drops of dye.", "ii"),
      ("Sign your name at the top, and you must write the date under it.", "Sign your name at the top, and write the date under it.",
       "Sign your name at the top, and you wrote the date under it.", "ii"),
      ("Plant the seeds in rows, and you ought to water them every day.", "Plant the seeds in rows, and water them every day.",
       "Plant the seeds in rows, and you watered them every day.", "ii"),
      ("If I were the coach and I was in charge of practice, I would add more drills.", "If I were the coach and were in charge of practice, I would add more drills.",
       "If I am the coach and I was in charge of practice, I would add more drills.", "si"),
      ("I wish my sister were here and that she is able to see this.", "I wish my sister were here and that she could see this.",
       "I wish my sister was here and that she is able to see this.", "si"),
      ("If Leo were older and he was allowed to drive, he would take us to the beach.", "If Leo were older and were allowed to drive, he would take us to the beach.",
       "If Leo is older and he was allowed to drive, he would take us to the beach.", "si"),
      ("The coach insists that every player be on time and that each one brings water.", "The coach insists that every player be on time and that each one bring water.",
       "The coach insists that every player is on time and that each one brings water.", "si"),
      ("It is important that she rest and that she drinks plenty of fluids.", "It is important that she rest and that she drink plenty of fluids.",
       "It is important that she rests and that she drinks plenty of fluids.", "si")]


def u_shifts(U, P):
    R = U.R

    def m_find():
        t = R.choice(SH)
        o = R.sample([x for x in SH if x != t], 3)
        return item("Which sentence has an <b>inappropriate shift</b> in voice or mood?", t[0], [x[1] for x in o],
                    "This sentence has %s. The other sentences keep the same voice and mood." % SK[t[3]])

    def m_ok():
        t = R.choice(SH)
        o = R.sample([x for x in SH if x != t], 3)
        return item("Which sentence is written correctly, with <b>no shift</b> in voice or mood?", t[1], [x[0] for x in o],
                    "This sentence keeps one voice and one mood all the way through. The others switch partway.")

    def m_kind():
        t = R.choice(SH)
        return item("What kind of shift does this sentence have?<br>%s" % q(t[0]), SK[t[3]], [v for k, v in SK.items() if k != t[3]],
                    "Corrected: <i>%s</i>" % t[1])

    def m_fix():
        t = R.choice(SH)
        alt = t[0].replace(", and ", " and ", 1) if ", and " in t[0] else t[0].replace(" and ", ", and ", 1)
        return item("Which sentence best corrects the shift?<br>%s" % q(t[0]), t[1], [t[2], t[0], alt],
                    "Keep the same voice and mood all the way through: <i>%s</i>" % t[1])

    sets = U.sets([
        ("Find the shift", [(m_find, 20)]),
        ("What kind of shift?", [(m_kind, 20)]),
        ("Fix the shift", [(m_fix, 20)]),
        ("Which sentence is correct?", [(m_ok, 20)]),
        ("Mixed practice", [(m_find, 7), (m_ok, 7), (m_kind, 6)]),
    ])
    body = lesson(
        "<p>Keep the <b>voice</b> and the <b>mood</b> the same within a sentence unless there is a good reason to change.</p>"
        "<ul><li>Voice shift: <i>We pitched the tent, and the campfire was built by us.</i> → <i>We pitched the tent and built the campfire.</i></li>"
        "<li>Mood shift: <i>Open your books, and you should read page ten.</i> → <i>Open your books, and read page ten.</i></li>"
        "<li>Subjunctive shift: <i>If I were older and I was allowed…</i> → <i>If I were older and were allowed…</i></li></ul>",
        [("Read the poem twice, and you should underline the similes.", ["Read = imperative (command).", "you should underline = indicative (statement)."],
          "Read the poem twice, and underline the similes."),
         ("Maya opened the box, and a note was found by her.", ["opened = active.", "was found = passive."], "Maya opened the box and found a note.")],
        ["Fixing the voice but changing who did the action.", "Leaving was after if I were: keep the subjunctive were.",
         "Thinking any change of verb is a shift. A shift is a change in voice or mood, not just a new verb."])
    faq = [("Why are shifts a problem?", "They make readers stop and figure out who is doing what, so the sentence feels clumsy."),
           ("Is it ever fine to change voice?", "Yes, between separate sentences when you have a reason, such as the doer being unknown."),
           ("How do I fix a voice shift?", "Make the same person the subject of both verbs and use the active voice.")]
    return dict(code="L.8.1d", std="Recognize and correct inappropriate shifts in verb voice and mood.",
                title="Shifts in Verb Voice and Mood", short="Shifts in voice and mood",
                meta="Free Grade 8 worksheets on shifts in verb voice and mood: find, name and correct inappropriate shifts between active and passive voice and between moods. 100 questions with answers (Common Core L.8.1d).",
                kb="Keep the voice and mood steady", ks="Do not switch from active to passive or from a command to a statement in the middle of a sentence.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ commas, ellipses and dashes (L.8.2a, L.8.2b)
PURPOSE = {"break": "to show a sudden break or change in thought", "aside": "to set off extra information in the middle of a sentence",
           "hes": "to show a pause, hesitation or trailing off in speech", "omit": "to show that words were left out of a quotation"}
PURP = [("I was about to answer—wait, is that smoke?", "break"), ("We packed the car, checked the map—and then the tire went flat.", "break"),
        ("The answer is obvious—or is it?", "break"), ("I’ll meet you at six—no, make it seven.", "break"),
        ("The test was easy—at least I thought so.", "break"), ("She opened the door and saw—nothing at all.", "break"),
        ("He reached for the last slice—but it was gone.", "break"), ("We’ll leave right after lunch—unless it rains.", "break"),
        ("My grandfather—a pilot for thirty years—still loves airplanes.", "aside"), ("The tallest player—who is only in eighth grade—scored twenty points.", "aside"),
        ("Our dog—a very nervous beagle—hides during storms.", "aside"), ("The old mill—built in 1890—is now a museum.", "aside"),
        ("Three students—Ana, Ben and Kai—won awards.", "aside"), ("The recipe—which came from my aunt—uses fresh basil.", "aside"),
        ("The trail—steep, rocky and narrow—took two hours.", "aside"), ("Lake Ontario—one of the Great Lakes—borders Canada.", "aside"),
        ("“Well … I guess we could try again,” said Marcus.", "hes"), ("“I’m not sure … maybe it was a raccoon,” Elena whispered.", "hes"),
        ("“If only I had studied …” Jordan sighed.", "hes"), ("“Um … can I borrow a pencil?” asked Sofia.", "hes"),
        ("“The answer is … seventeen?” Leo guessed.", "hes"), ("“I wanted to tell you … never mind,” said Priya.", "hes"),
        ("“So … what happens now?” asked Aiden.", "hes"), ("“It was right here … I think,” Maya said, looking around.", "hes"),
        ("The article said, “The new park … will open next spring.”", "omit"), ("“We hold these truths to be self-evident, that all men are created equal …” is a famous line.", "omit"),
        ("The mayor said the plan would “save money … and protect the river.”", "omit"), ("According to the report, “Most students … read for fun every week.”", "omit"),
        ("The coach told reporters, “Our team … never gave up.”", "omit"), ("The scientist wrote that the ice “is melting … faster than expected.”", "omit"),
        ("The review called the film “bold … and unforgettable.”", "omit"), ("The guide explained that the cave “was discovered … by two hikers.”", "omit")]
DASH = [("My grandmother", "a pilot for thirty years", "still flies small planes"), ("The new student", "who just moved from Ohio", "joined the chess club"),
        ("Our neighbor’s dog", "a huge, friendly mastiff", "loves to dig holes"), ("The museum", "built more than a century ago", "needs a new roof"),
        ("My favorite snack", "apples with peanut butter", "is quick to make"), ("The final question", "the hardest one on the test", "was about fractions"),
        ("Coach Rivera", "who never raises her voice", "talked calmly to the team"), ("The bridge", "closed for repairs since June", "will reopen next week"),
        ("That old guitar", "a gift from my uncle", "still sounds great"), ("Mount Rainier", "the tallest peak in Washington", "is an active volcano"),
        ("The science fair", "always the busiest night of the year", "starts at six"), ("Our class pet", "a sleepy green iguana", "loves the heat lamp"),
        ("The storm", "the worst in twenty years", "knocked out power for days"), ("My best friend", "who hates spiders", "screamed at the cobweb"),
        ("The library", "my favorite place in town", "is open late on Fridays"), ("Her first novel", "written when she was sixteen", "became a bestseller"),
        ("The marathon runners", "tired but smiling", "crossed the finish line"), ("Our principal", "a former math teacher", "loves puzzles"),
        ("The Amazon River", "longer than four thousand miles", "flows into the Atlantic Ocean"), ("Those muffins", "still warm from the oven", "smell amazing"),
        ("The festival", "held every October", "draws huge crowds"), ("My little brother", "who is only six", "can name every planet"),
        ("The broken clock", "stuck at 3:15", "hangs in the hallway"), ("The two cousins", "born on the same day", "share a birthday party"),
        ("The quiet boy", "the best artist in our class", "drew the mural"), ("The parade", "delayed by rain", "finally began at noon")]
# (start, left out, end)
OMIT = [("The new park", ", which the city has planned for ten years,", " will open next spring."),
        ("Most students", " at Lincoln Middle School", " read for fun every week."),
        ("Our team", ", even when we were losing by ten points,", " never gave up."),
        ("The ice", " in the far northern regions", " is melting faster than expected."),
        ("The cave", ", hidden by thick vines,", " was discovered by two hikers."),
        ("The bakery", " on the corner of Main Street", " sells the best bread in town."),
        ("Volunteers", " from three different schools", " planted two hundred trees."),
        ("The bridge", ", which was built in 1932,", " carries thousands of cars each day."),
        ("The museum", ", after months of repairs,", " reopened on Saturday."),
        ("The rover", " that landed on Mars last year", " has sent back amazing photos."),
        ("Bees", ", along with butterflies and some birds,", " help flowers make seeds."),
        ("The concert", " in the city park", " raised money for the animal shelter."),
        ("The storm", ", which arrived late at night,", " knocked down hundreds of trees."),
        ("The author", " of the popular mystery series", " will visit our school in May."),
        ("Our town’s library", ", the oldest in the state,", " is getting a new roof."),
        ("The recipe", " that my grandmother brought from Mexico", " uses three kinds of peppers."),
        ("The marathon", ", despite the heavy rain,", " went on as planned."),
        ("The new law", ", passed after a long debate,", " protects the river from pollution."),
        ("The robot", " that our team built in only six weeks", " won first prize."),
        ("The old lighthouse", ", painted red and white,", " still guides ships at night."),
        ("The wildfire", " in the northern hills", " is now under control."),
        ("Students", " who read every day", " often score higher on tests."),
        ("The tiny frog", ", no bigger than a thumbnail,", " was found in the rainforest."),
        ("The festival", ", which began in 1975,", " celebrates local music."),
        ("The city council", ", after hearing from many residents,", " voted to build a skate park."),
        ("Sea otters", " along the Pacific coast", " use rocks to crack open shells.")]
CUT = ["I was just about to", "Wait, the bus is", "Don’t open that", "We should probably", "If you look under the", "The password is",
       "I think the answer might be", "Give me a second to", "My plan was to", "Before you say anything, I", "The last time I saw her she", "You won’t believe what",
       "Let me explain why I", "Hold on, I almost", "Maybe we could just", "I really wanted to", "Grandpa always said that", "The secret ingredient is",
       "I promise I will", "Whatever you do, don’t"]


def u_dashes(U, P):
    R = U.R

    def m_purp():
        s, k = R.choice(PURP)
        return item("Why does the writer use the dash or ellipsis in this sentence?<br>%s" % q(s), PURPOSE[k], [v for x, v in PURPOSE.items() if x != k],
                    {"break": "A dash can show a sudden break or change in thought.", "aside": "A pair of dashes sets off extra information, like a strong pair of commas.",
                     "hes": "An ellipsis (…) in speech shows a pause, hesitation or trailing off.",
                     "omit": "An ellipsis inside a quotation shows that some words were left out."}[k])

    def m_dash():
        a, b, c = R.choice(DASH)
        good = "%s—%s—%s." % (a, b, c)
        wr = ["%s—%s, %s." % (a, b, c), "%s, %s—%s." % (a, b, c), "%s %s—%s." % (a, b, c)]
        return item("Which sentence uses dashes correctly to set off the extra information?", good, wr,
                    "Dashes come in a pair around the extra information <i>%s</i>, just like commas would. Do not mix a dash with a comma." % b)

    def m_omit():
        a, b, c = R.choice(OMIT)
        full = a + b + c
        bb = b.strip(" ,")
        good = "“%s …%s”" % (a, c)
        wr = ["“%s%s”" % (a, c), "“%s—%s”" % (a, c.strip()), "“%s … %s%s”" % (a, bb, c)]
        return item("A student wants to quote this sentence but leave out the words <u>%s</u>. Which quotation is correct?<br>%s" % (bb, q(full)), good, wr,
                    "Put an ellipsis (…) where the words were left out. The quotation still makes sense and keeps the author’s meaning.")

    def m_cut():
        s = R.choice(CUT)
        n = R.choice(NAMES8)
        if R.random() < 0.5:
            return item("%s was <b>interrupted</b> by a loud crash in the middle of a sentence. Which line shows this best?" % n,
                        "“%s—”" % s, ["“%s …”" % s, "“%s,”" % s, "“%s.”" % s],
                        "A dash at the end of speech shows that the speaker was cut off suddenly.")
        return item("%s’s voice <b>trailed off</b> because %s was unsure how to finish. Which line shows this best?" % (n, "she" if n in ("Maya", "Priya", "Elena", "Sofia") else "he"),
                    "“%s …”" % s, ["“%s—”" % s, "“%s,”" % s, "“%s.”" % s],
                    "An ellipsis at the end of speech shows that the speaker trailed off.")

    sets = U.sets([
        ("Why use it?", [(m_purp, 20)]),
        ("Dashes around extra information", [(m_dash, 20)]),
        ("Ellipses in quotations", [(m_omit, 20)]),
        ("Interrupted or trailing off?", [(m_cut, 20)]),
        ("Mixed practice", [(m_purp, 7), (m_dash, 4), (m_omit, 4), (m_cut, 5)]),
    ])
    body = lesson(
        "<p>Commas, dashes and ellipses all show a <b>pause or break</b>, but each sends a different signal.</p>"
        "<ul><li><b>Comma</b>: a short, normal pause. <i>My aunt, a pilot, flew us home.</i></li>"
        "<li><b>Dash (—)</b>: a strong break or interruption. <i>I’ll meet you at six—no, seven.</i> A pair of dashes sets off extra information with emphasis.</li>"
        "<li><b>Ellipsis (…)</b>: hesitation or trailing off in speech, or words <b>left out</b> of a quotation. <i>“Our team … never gave up.”</i></li></ul>",
        [("“Well … I guess we could try,” said Marcus.", ["The dots show Marcus pausing to think."], "ellipsis for hesitation"),
         ("The old mill—built in 1890—is now a museum.", ["The dashes surround extra information."], "a pair of dashes")],
        ["Using one dash and one comma around the same extra information.", "Leaving words out of a quotation without an ellipsis.",
         "Using an ellipsis to change what the author meant."])
    faq = [("What is the difference between a hyphen and a dash?", "A hyphen (-) joins words like well-known. A dash (—) is longer and marks a break in a sentence."),
           ("How many dots are in an ellipsis?", "Three. If the omitted words come at the end of a sentence, a period may come too."),
           ("Can I leave anything out of a quotation?", "Only words that do not change the author’s meaning, and you must show the gap with an ellipsis.")]
    return dict(code="L.8.2a, L.8.2b", std="Use punctuation (comma, ellipsis, dash) to indicate a pause or break. Use an ellipsis to indicate an omission.",
                title="Commas, Ellipses and Dashes", short="Ellipses and dashes",
                meta="Free Grade 8 punctuation worksheets on dashes and ellipses: show a break or pause, set off extra information and mark words left out of a quotation. 100 questions with answers (Common Core L.8.2a, L.8.2b).",
                kb="Dash for a break, ellipsis for a pause", ks="A dash shows a sudden break or sets off extra information. An ellipsis shows hesitation or words left out.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ Greek and Latin roots (L.8.4b)
ROOTS8 = [("ced / cess", "Latin", "go or yield", [("precede", "to go before"), ("recede", "to move back"), ("secede", "to formally leave a group or nation")]),
          ("duc / duct", "Latin", "lead", [("conductor", "a person who leads an orchestra"), ("induct", "to bring someone into a group"), ("deduce", "to figure out by reasoning")]),
          ("mit / miss", "Latin", "send", [("transmit", "to send from one place to another"), ("emission", "something sent out into the air"), ("dismiss", "to send away")]),
          ("pel / puls", "Latin", "drive or push", [("repel", "to push away"), ("propel", "to drive forward"), ("impulse", "a sudden push to act")]),
          ("rupt", "Latin", "break", [("erupt", "to break out suddenly"), ("disrupt", "to break apart or interrupt"), ("bankrupt", "unable to pay debts")]),
          ("scrib / script", "Latin", "write", [("inscribe", "to write or carve on a surface"), ("transcript", "a written copy of what was said"), ("prescription", "a doctor’s written order for medicine")]),
          ("spec / spect", "Latin", "look", [("spectator", "a person who watches an event"), ("inspect", "to look at closely"), ("retrospect", "a look back at the past")]),
          ("tract", "Latin", "pull or drag", [("tractor", "a vehicle that pulls farm machines"), ("retract", "to pull back"), ("distract", "to pull attention away")]),
          ("vert / vers", "Latin", "turn", [("invert", "to turn upside down"), ("diverse", "turned in many directions; varied"), ("revert", "to turn back to an earlier state")]),
          ("sequ / secu", "Latin", "follow", [("sequel", "a story that follows another"), ("consequence", "a result that follows an action"), ("sequence", "an order in which things follow")]),
          ("fract / frag", "Latin", "break into pieces", [("fracture", "a crack or break in a bone"), ("fragment", "a small broken piece"), ("fragile", "easily broken")]),
          ("flect / flex", "Latin", "bend", [("reflect", "to bend back light or images"), ("flexible", "able to bend easily"), ("deflect", "to bend or turn aside")]),
          ("cur / curs", "Latin", "run", [("current", "a flow of water or electricity"), ("cursor", "the marker that runs across a screen"), ("excursion", "a short trip out")]),
          ("ten / tain", "Latin", "hold", [("retain", "to keep or hold on to"), ("tenant", "a person who holds or rents a home"), ("detain", "to hold back")]),
          ("struct", "Latin", "build", [("construct", "to build"), ("structure", "something that is built"), ("obstruct", "to block by putting something in the way")]),
          ("cracy / crat", "Greek", "rule or power", [("democracy", "rule by the people"), ("autocrat", "a ruler with total power"), ("bureaucracy", "a system run by many officials")]),
          ("onym", "Greek", "name", [("synonym", "a word with the same meaning"), ("anonymous", "without a known name"), ("pseudonym", "a false name an author uses")]),
          ("gen", "Greek", "birth or kind", [("genetics", "the study of traits passed on at birth"), ("generate", "to produce or bring into being"), ("genre", "a kind or type of art or writing")]),
          ("poly", "Greek", "many", [("polygon", "a shape with many sides"), ("polyglot", "a person who speaks many languages"), ("polytheism", "belief in many gods")]),
          ("pseudo", "Greek", "false", [("pseudoscience", "false science"), ("pseudopod", "a false foot on a cell such as an amoeba"), ("pseudonym", "a false name an author uses")]),
          ("hydr", "Greek", "water", [("dehydrated", "having lost too much water"), ("hydrant", "a pipe that supplies water for fires"), ("hydroelectric", "making electricity from moving water")]),
          ("therm", "Greek", "heat", [("thermostat", "a device that controls heat"), ("thermal", "having to do with heat"), ("thermos", "a bottle that keeps drinks hot or cold")]),
          ("astro / aster", "Greek", "star", [("astronomy", "the study of stars and space"), ("asterisk", "a star-shaped symbol"), ("astronaut", "a person who travels to the stars or space")]),
          ("dyna", "Greek", "power", [("dynamic", "full of energy and power"), ("dynamite", "a powerful explosive"), ("dynasty", "a family that holds power for a long time")])]
WD8 = [(w, d, r) for r in ROOTS8 for w, d in r[3] if not (r[0] == "pseudo" and w == "pseudonym")]


def u_roots8(U, P):
    R = U.R

    def m_mean():
        w, d, r = R.choice(WD8)
        wr = R.sample(sorted({x[2] for x in ROOTS8 if x[2] != r[2]}), 3)
        return item("The %s root <b>%s</b> in <i>%s</i> means:" % (r[1], r[0], w), r[2], wr, "<b>%s</b> means %s, as in %s." % (r[0], r[2], ", ".join(x[0] for x in r[3])))

    def m_def():
        w, d, r = R.choice(WD8)
        wr = [x[1] for x in R.sample([x for x in WD8 if x[2] != r and x[1] != d], 3)]
        return item("The root <b>%s</b> means “%s.” What does <b>%s</b> most likely mean?" % (r[0], r[2], w), d, wr, "<i>%s</i> means %s." % (w, d))

    def m_has():
        r = R.choice(ROOTS8)
        w = R.choice(r[3])[0]
        wr = [x[0] for x in R.sample([x for x in WD8 if x[2][2] != r[2] and x[0] not in [y[0] for y in r[3]]], 3)]
        return item("Which word has a root that means <b>%s</b>?" % r[2], w, wr, "<i>%s</i> contains <b>%s</b> (%s)." % (w, r[0], r[2]))

    def m_ctx():
        w, d, r = R.choice(WD8)
        o = R.sample([x for x in WD8 if x[2] != r and x[0] != w], 3)
        return item("Which word means <b>%s</b>?" % d, w, [x[0] for x in o], "The root <b>%s</b> (%s) is the clue." % (r[0], r[2]))

    sets = U.sets([
        ("What does the root mean?", [(m_mean, 20)]),
        ("Find the root", [(m_has, 20)]),
        ("Use the root to define the word", [(m_def, 20)]),
        ("Match the word to its meaning", [(m_ctx, 20)]),
        ("Mixed practice", [(m_mean, 6), (m_def, 7), (m_has, 7)]),
    ])
    body = lesson(
        "<p>Words from the same <b>Greek or Latin root</b> share part of their meaning. Grade 8 roots often come in families:</p>"
        "<ul><li><b>ced</b> = go: <i>precede</i> (go before), <i>recede</i> (go back), <i>secede</i> (go away from a group)</li>"
        "<li><b>rupt</b> = break: <i>erupt</i>, <i>disrupt</i>, <i>bankrupt</i></li>"
        "<li><b>onym</b> = name: <i>synonym</i>, <i>anonymous</i>, <i>pseudonym</i></li></ul>"
        "<p>Combine the root with the prefix: <i>pre-</i> = before, <i>re-</i> = back or again, <i>dis-</i> = apart, <i>in-</i> = in or not.</p>",
        [("recede", ["re = back", "ced = go"], "to move back"), ("anonymous", ["an = without", "onym = name"], "without a known name")],
        ["Mixing up precede (go before) and proceed (go forward).", "Ignoring the prefix, which often changes the direction of the meaning.",
         "Assuming any word that looks alike shares the root."])
    faq = [("What is the difference between precede and proceed?", "Both use the root ced/ceed (go). Pre- means before, so precede means to go before. Pro- means forward, so proceed means to go forward."),
           ("Why do some roots have two spellings?", "Latin verbs changed form, so mit and miss, or scrib and script, are the same root."),
           ("Where can I check a word’s root?", "A dictionary’s word history (etymology) shows where the word came from.")]
    return dict(code="L.8.4b", std="Use common, grade-appropriate Greek or Latin affixes and roots as clues to the meaning of a word (e.g., precede, recede, secede).",
                title="Greek and Latin Roots", short="Greek and Latin roots",
                meta="Free Grade 8 Greek and Latin roots worksheets: ced, duct, mit, rupt, spect, tract, onym, cracy and more. Use roots to figure out word meanings. 100 questions with answers (Common Core L.8.4b).",
                kb="precede, recede, secede: same root, new meanings", ks="ced = go, rupt = break, onym = name: the root plus the prefix tells you what a word means.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ verbal irony and puns (L.8.5a)
# (sentence, what the speaker really means, literal meaning)
IRONY = [("After waiting two hours at the clinic, Dad said, “Well, that was quick.”", "The wait was very long.", "The wait was short."),
         ("Looking at the pouring rain, Ana said, “What a perfect day for a picnic.”", "The weather is terrible for a picnic.", "The weather is ideal for a picnic."),
         ("When Leo dropped his tray, a classmate said, “Smooth move.”", "Leo was clumsy.", "Leo moved gracefully."),
         ("Staring at the huge pile of homework, Maya said, “I love weekends like this.”", "She dislikes having so much homework.", "She enjoys weekends full of homework."),
         ("The coach looked at the 0–10 score and said, “We have them right where we want them.”", "The team is badly losing.", "The team is in a good position."),
         ("“Oh, great, another flat tire,” Mom said.", "Mom is annoyed about the flat tire.", "Mom is happy about the flat tire."),
         ("After burning the toast, Kai announced, “Chef Kai strikes again.”", "Kai is joking that he is a poor cook.", "Kai is a skilled chef."),
         ("“Nice weather we’re having,” said the farmer during the drought.", "The weather is harmful to his crops.", "The weather is pleasant."),
         ("When the movie put everyone to sleep, Priya said, “Well, that was thrilling.”", "The movie was boring.", "The movie was exciting."),
         ("Seeing his muddy shoes on the white carpet, Grandma said, “Thanks for keeping things so clean.”", "Grandma is upset about the mess.", "Grandma is grateful for clean shoes."),
         ("“I just love getting up at five o’clock,” groaned Marcus.", "Marcus hates getting up early.", "Marcus enjoys getting up early."),
         ("Looking at the tiny slice of cake, Sofia said, “Wow, don’t make me too full.”", "The slice is far too small.", "The slice is very large."),
         ("When the bus broke down for the third time, the driver said, “This is my lucky day.”", "The driver is having a bad day.", "The driver is having a good day."),
         ("After the team lost every game, the newspaper called them “the unstoppable Tigers.”", "The team was easily beaten.", "The team could not be stopped."),
         ("“Thanks a lot,” Elena said when her brother spilled juice on her drawing.", "Elena is angry at her brother.", "Elena is thankful to her brother."),
         ("“Oh, wonderful,” said Ms. Park as the fire alarm interrupted the test again.", "Ms. Park is frustrated by the interruption.", "Ms. Park is delighted by the alarm."),
         ("The hiker, soaked and shivering, said, “This is the most relaxing vacation ever.”", "The trip is miserable.", "The trip is very relaxing."),
         ("When the printer jammed for the tenth time, Jordan said, “What amazing technology.”", "The printer is very unreliable.", "The printer is impressive."),
         ("“Way to go,” Aiden said when his friend kicked the ball into his own goal.", "His friend made a bad mistake.", "His friend played well."),
         ("Seeing the empty refrigerator, Dad said, “Looks like we’re having a feast tonight.”", "There is almost no food.", "There is plenty of food."),
         ("“Clearly you spent hours on this,” the teacher said, holding a one-sentence essay.", "The student put in very little effort.", "The student worked very hard."),
         ("When the power went out during the storm, Ben said, “Perfect timing.”", "The timing was terrible.", "The timing was excellent."),
         ("After waiting in the hot sun for an hour, Rosa said, “I’m having the time of my life.”", "Rosa is miserable.", "Rosa is having great fun."),
         ("“Oh, sure, I’d love to clean the bathroom,” said Kim.", "Kim does not want to clean the bathroom.", "Kim is eager to clean the bathroom."),
         ("When the soup was ice cold, Uncle Ray said, “Careful, it’s hot.”", "The soup is cold.", "The soup is hot."),
         ("Looking at his cracked phone screen, Omar said, “Best day ever.”", "Omar is upset about his phone.", "Omar is having a great day."),
         ("“What a surprise,” Mom said when her son forgot his lunch for the fifth time.", "Forgetting his lunch is not surprising at all.", "Mom is shocked."),
         ("“Don’t worry, I’m an expert,” said Lena as she fell off the skateboard.", "Lena is not good at skateboarding.", "Lena is an excellent skateboarder.")]
# (sentence, word, meaning 1, meaning 2)
PUNS = [("The math book looked sad because it had too many problems.", "problems", "math exercises", "troubles"),
        ("I used to be a banker, but I lost interest.", "interest", "money a bank pays", "curiosity or enthusiasm"),
        ("The bicycle couldn’t stand up by itself because it was two-tired.", "two-tired", "having two tires", "too tired"),
        ("Why did the scarecrow win an award? He was outstanding in his field.", "outstanding", "excellent", "standing out in a field"),
        ("A boiled egg in the morning is hard to beat.", "beat", "to do better than", "to whip with a fork or whisk"),
        ("The skeleton didn’t go to the dance because he had no body to go with.", "no body", "nobody", "no body"),
        ("I’m reading a book about gravity. It’s impossible to put down.", "put down", "stop reading", "set down against gravity"),
        ("The baker quit because he couldn’t make enough dough.", "dough", "bread mixture", "money"),
        ("The tree was nervous on its first day at school because it didn’t want to be stumped.", "stumped", "puzzled", "cut down to a stump"),
        ("Why are fish so smart? They live in schools.", "schools", "places of learning", "groups of fish"),
        ("The calendar’s days are numbered.", "numbered", "having numbers on them", "coming to an end"),
        ("When the clock was hungry, it went back four seconds.", "four seconds", "a short time", "for seconds (more food)"),
        ("The music teacher was arrested for fiddling with the accounts.", "fiddling", "playing a fiddle", "secretly changing records"),
        ("A pencil with no point is pointless.", "pointless", "without a sharp tip", "without a purpose"),
        ("The new restaurant on the moon has great food but no atmosphere.", "atmosphere", "the mood of a place", "the air around a planet"),
        ("The farmer’s corn jokes were a-maize-ing.", "a-maize-ing", "amazing", "about maize (corn)"),
        ("Time flies like an arrow; fruit flies like a banana.", "flies", "moves quickly", "small insects"),
        ("I couldn’t figure out how to fasten my seatbelt, and then it clicked.", "clicked", "made a clicking sound", "suddenly made sense"),
        ("The vacuum cleaner was fired because it was always sucking up to the boss.", "sucking up", "pulling in dirt", "flattering someone"),
        ("Old geography teachers never die; they just lose their latitude.", "latitude", "a map line", "freedom"),
        ("The tailor won the race because he knew a shortcut.", "shortcut", "a quicker route", "a short piece cut from cloth"),
        ("The broom was late because it overswept.", "overswept", "swept too much", "overslept"),
        ("I tried to catch fog yesterday, but I mist.", "mist", "light fog", "missed"),
        ("The astronaut couldn’t find room for lunch, so she ate it in space.", "space", "room", "outer space"),
        ("The cheese factory exploded, leaving nothing but de-brie.", "de-brie", "debris", "brie cheese"),
        ("The ocean said nothing to the shore; it just waved.", "waved", "moved its hand in greeting", "made waves"),
        ("The pharmacist was a great storyteller because she knew how to keep everyone in stitches.", "stitches", "sewn closures for wounds", "laughing hard"),
        ("The road was angry because it was crossed so often.", "crossed", "angered", "walked across")]
FIG8 = {"hyperbole": ["I’ve told you a million times to close the door.", "My backpack weighs a ton.", "I’m so hungry I could eat a horse.",
                      "We waited in that line forever.", "This homework will take me a hundred years.", "Her smile was a mile wide.",
                      "My feet are killing me after that hike.", "He has more shoes than a department store."],
        "personification": ["The wind whispered through the pines.", "The old car groaned up the hill.", "The sun smiled down on the beach.",
                            "My alarm clock yelled at me this morning.", "The leaves danced in the breeze.", "Thunder grumbled in the distance.",
                            "The waves crept up the sand.", "The stars winked at us all night."]}
FIG_E = {"verbal irony": "In <b>verbal irony</b>, a speaker says the opposite of what they mean.",
         "pun": "A <b>pun</b> is a joke that uses two meanings of a word, or two words that sound alike.",
         "hyperbole": "A <b>hyperbole</b> is an extreme exaggeration.", "personification": "<b>Personification</b> gives human actions to something that is not human."}


def u_irony_puns(U, P):
    R = U.R

    def m_id():
        k = R.choice(list(FIG_E))
        s = R.choice(IRONY)[0] if k == "verbal irony" else R.choice(PUNS)[0] if k == "pun" else R.choice(FIG8[k])
        return item("Which figure of speech is used here?<br>%s" % q(s), k, [x for x in FIG_E if x != k], FIG_E[k])

    def m_mean():
        t = R.choice(IRONY)
        o = R.sample([x for x in IRONY if x != t], 2)
        return item("This is verbal irony. What does the speaker <b>really</b> mean?<br>%s" % q(t[0]), t[1], [t[2], o[0][1], o[1][2]],
                    "The words say the opposite of the situation, so the real meaning is: %s" % t[1].lower())

    def m_word():
        s, w, a, b = R.choice(PUNS)
        rest = [x for x in re.sub(r"[^\w’ -]", " ", s.replace(w, " ")).split() if len(x) > 3 and x.lower() not in ("because", "couldn", "didn", "that", "with", "they", "just")]
        rest = sorted(set(rest))
        if len(rest) < 3:
            return None
        return item("Which word or phrase creates the pun?<br>%s" % q(s), w, R.sample(rest, 3), "<b>%s</b> can mean %s or %s." % (w, a, b))

    def m_two():
        t = R.choice(PUNS)
        s, w, a, b = t
        o = R.sample([x for x in PUNS if x != t], 2)
        good = "%s and %s" % (a, b)
        wr = ["%s and %s" % (a, o[0][3]), "%s and %s" % (o[1][2], b), "%s and %s" % (o[0][2], o[1][3])]
        return item("The pun plays on two meanings of <b>%s</b>. What are they?<br>%s" % (w, q(s)), good, wr, "<b>%s</b> can mean %s or %s." % (w, a, b))

    sets = U.sets([
        ("Name the figure of speech", [(m_id, 20)]),
        ("What does the speaker really mean?", [(m_mean, 20)]),
        ("Find the pun", [(m_word, 20)]),
        ("Two meanings", [(m_two, 20)]),
        ("Mixed practice", [(m_id, 7), (m_mean, 7), (m_two, 6)]),
    ])
    body = lesson(
        "<p><b>Verbal irony</b>: a speaker says the opposite of what they mean. Look at the situation: <i>“What a perfect day for a picnic,”</i> said in pouring rain, means the day is terrible.</p>"
        "<p>A <b>pun</b> is a play on words. It uses a word with two meanings, or two words that sound alike: <i>The math book was sad because it had too many problems.</i> (math problems and troubles)</p>"
        "<p>To find the meaning, compare the words with what is really happening.</p>",
        [("“Smooth move,” a classmate said when Leo dropped his tray.", ["The situation: Leo was clumsy.", "The words say the opposite."], "verbal irony: Leo was clumsy"),
         ("I lost interest in being a banker.", ["interest = money a bank pays", "interest = curiosity"], "a pun on interest")],
        ["Taking ironic words literally.", "Calling any joke a pun. A pun depends on a word with two meanings or sounds.",
         "Confusing verbal irony with hyperbole. Hyperbole exaggerates; irony says the opposite."])
    faq = [("Is sarcasm the same as verbal irony?", "Sarcasm is verbal irony used to mock or criticize. All sarcasm is ironic, but not all irony is sarcastic."),
           ("Why do writers use puns?", "Puns add humor and show clever thinking. They also make readers notice a word."),
           ("How can I tell irony from a mistake?", "Irony matches the situation in reverse on purpose. The speaker expects listeners to understand the real meaning.")]
    return dict(code="L.8.5a", std="Interpret figures of speech (e.g., verbal irony, puns) in context.",
                title="Verbal Irony and Puns", short="Verbal irony and puns",
                meta="Free Grade 8 figurative language worksheets on verbal irony and puns: find what a speaker really means and the two meanings in a pun. 100 questions with answers (Common Core L.8.5a).",
                kb="Say the opposite, or say two things at once", ks="Verbal irony says the opposite of what is meant. A pun uses two meanings of one word.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ shades of connotation (L.8.5c)
# (shared meaning, someone or something described, positive, neutral, negative)
CON = [("not giving up or changing your mind", "a hiker who refuses to quit", ["resolute", "persistent", "determined"], ["firm"], ["bullheaded", "pigheaded", "obstinate"]),
       ("having a small, narrow body", "a dancer", ["slender", "slim"], ["thin"], ["skinny", "scrawny", "bony"]),
       ("careful about spending money", "a shopper", ["thrifty", "frugal", "economical"], [], ["cheap", "stingy", "miserly"]),
       ("wanting to know things", "a student who asks many questions", ["curious", "inquisitive", "interested"], [], ["nosy", "prying", "snoopy"]),
       ("not new", "a wooden chair", ["antique", "vintage"], ["old"], ["decrepit", "run-down", "shabby"]),
       ("a smell", "the air in a bakery", ["aroma", "fragrance", "scent"], ["smell"], ["stench", "stink", "reek"]),
       ("not old in age", "a person’s behavior", ["youthful"], ["young"], ["childish", "immature"]),
       ("sure of yourself", "a team captain", ["confident", "self-assured", "poised"], [], ["arrogant", "cocky", "conceited"]),
       ("not worried or rushed", "a camper on a lazy afternoon", ["relaxed", "easygoing", "calm"], [], ["lazy", "sluggish"]),
       ("not like others", "an outfit", ["unique", "original"], ["unusual"], ["weird", "bizarre", "freakish"]),
       ("a building where people live", "the place a family lives", ["home"], ["house", "residence"], ["shack", "hovel"]),
       ("a number of people together", "people working together", ["team", "crew"], ["group"], ["mob", "gang"]),
       ("careful to avoid danger", "a new driver", ["careful", "cautious", "prudent"], [], ["timid", "cowardly", "fearful"]),
       ("speaking up strongly", "a student leader", ["assertive", "bold", "outspoken"], [], ["pushy", "bossy", "aggressive"]),
       ("known by many people", "a scientist", ["famous", "renowned", "celebrated"], ["well-known"], ["notorious", "infamous"]),
       ("quick to think of plans", "a detective", ["clever", "brilliant", "ingenious"], [], ["sly", "crafty", "sneaky"]),
       ("to ask for something", "a request for help", ["request"], ["ask"], ["demand", "beg"]),
       ("low in price", "a jacket", ["affordable", "inexpensive", "reasonable"], [], ["cheap", "flimsy"]),
       ("eating a lot", "a hungry athlete", ["hearty", "healthy"], [], ["greedy", "gluttonous"])]


def u_connotation8(U, P):
    R = U.R
    full = [c for c in CON if c[3]]

    def m_pos():
        c = R.choice(CON)
        good = R.choice(c[2])
        if len(c[3] + c[4]) < 3:
            return None
        wr = R.sample(c[3] + c[4], 3)
        return item("These words all mean <b>%s</b>. Which has the most <b>positive</b> connotation?" % c[0], good, wr,
                    "<b>%s</b> sounds approving; the other words sound neutral or critical, though all mean %s." % (good, c[0]))

    def m_neg():
        c = R.choice(CON)
        good = R.choice(c[4])
        wr = R.sample(c[2] + c[3], min(3, len(c[2] + c[3])))
        if len(wr) < 3:
            return None
        return item("These words all mean <b>%s</b>. Which has the most <b>negative</b> connotation?" % c[0], good, wr,
                    "<b>%s</b> sounds critical; the others sound neutral or approving." % good)

    def m_rank():
        c = R.choice(full)
        a, b, d = R.choice(c[4]), R.choice(c[3]), R.choice(c[2])
        good = "%s → %s → %s" % (a, b, d)
        wr = ["%s → %s → %s" % (d, b, a), "%s → %s → %s" % (b, a, d), "%s → %s → %s" % (a, d, b)]
        return item("Which list goes from the most <b>negative</b> to the most <b>positive</b> connotation?", good, wr,
                    "<b>%s</b> is negative, <b>%s</b> is neutral and <b>%s</b> is positive." % (a, b, d))

    def m_writer():
        c = R.choice(CON)
        if R.random() < 0.5:
            good = R.choice(c[2])
            wr = R.sample(c[4] + c[3], min(3, len(c[4] + c[3])))
            how = "admires"
        else:
            good = R.choice(c[4])
            wr = R.sample(c[2] + c[3], min(3, len(c[2] + c[3])))
            how = "disapproves of"
        if len(wr) < 3:
            return None
        return item("A writer who <b>%s</b> %s would most likely choose which word?" % (how, c[1]), good, wr,
                    "Writers choose words whose connotation matches their attitude. <b>%s</b> fits a writer who %s the subject." % (good, how))

    sets = U.sets([
        ("Most positive", [(m_pos, 20)]),
        ("Most negative", [(m_neg, 20)]),
        ("Negative to positive", [(m_rank, 20)]),
        ("The writer’s attitude", [(m_writer, 20)]),
        ("Mixed practice", [(m_pos, 7), (m_neg, 7), (m_writer, 6)]),
    ])
    body = lesson(
        "<p>Words can share a <b>denotation</b> (dictionary meaning) but differ in <b>connotation</b> (the feeling they carry).</p>"
        "<ul><li>Positive: <i>resolute, persistent</i></li><li>Neutral: <i>firm</i></li><li>Negative: <i>bullheaded, obstinate</i></li></ul>"
        "<p>All of these describe someone who does not give up, but <i>resolute</i> praises the person and <i>bullheaded</i> criticizes them. "
        "A writer’s word choice reveals the writer’s attitude.</p>",
        [("The reviewer called the actor’s performance “youthful” and the costume “childish.”", ["youthful = positive", "childish = negative"],
          "The reviewer liked the acting but not the costume."),
         ("aroma, smell, stench", ["aroma pleases", "smell is neutral", "stench disgusts"], "positive → neutral → negative")],
        ["Treating synonyms as if they always mean exactly the same thing.", "Choosing a negative word when you mean to compliment someone.",
         "Ignoring how a word choice shows the writer’s attitude."])
    faq = [("Can a word be neutral?", "Yes. Words like old, smell and group simply describe without praising or criticizing."),
           ("Why does connotation matter in persuasive writing?", "Persuasive writers pick words with strong connotations to push readers toward their view."),
           ("How do I check a word’s connotation?", "Ask how you would feel if someone used the word about you. A thesaurus entry and example sentences also help.")]
    return dict(code="L.8.5c", std="Distinguish among the connotations (associations) of words with similar denotations (definitions) (e.g., bullheaded, willful, firm, persistent, resolute).",
                title="Shades of Connotation", short="Shades of connotation",
                meta="Free Grade 8 connotation worksheets: compare words with similar meanings, rank them from negative to positive and connect word choice to a writer’s attitude. 100 questions with answers (Common Core L.8.5c).",
                kb="Resolute or bullheaded?", ks="Words with the same meaning can praise or criticize. Connotation shows the writer’s attitude.",
                body=body, faq=faq, sets=sets)


UNITS = [("verbals", 1, u_verbals), ("active-and-passive-voice", 2, u_voice), ("verb-moods", 3, u_moods),
         ("shifts-in-voice-and-mood", 4, u_shifts), ("ellipses-and-dashes", 5, u_dashes), ("greek-and-latin-roots", 6, u_roots8),
         ("verbal-irony-and-puns", 7, u_irony_puns), ("shades-of-connotation", 8, u_connotation8)]
