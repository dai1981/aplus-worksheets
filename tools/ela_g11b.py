# -*- coding: utf-8 -*-
"""US ELA Grades 11–12 – Reading and Writing units (RL.11-12.6, RI.11-12.6, W.11-12.1, W.11-12.8). All passages written for this site."""
from ela_common import item, lesson, q
from ela_g11a import UNDER

PAS = "<span class='pas'>%s</span>"

# ------------------------------------------------------------ satire (RL.11-12.6)
# (passage, what it literally says, what it really means, target)
SAT = [("The school board is proud to announce that, thanks to budget cuts, students will now enjoy the freedom of learning without textbooks, heat or teachers.",
        "Students will enjoy more freedom.", "The budget cuts are harming students badly.", "school budget cuts"),
       ("Our new phone is thinner than ever. In fact, it is so thin that it no longer has room for a battery, a camera or a screen.",
        "The phone is impressively thin.", "Companies chase thinness even when it makes products worse.", "tech companies’ obsession with thin devices"),
       ("To save time, the city has decided to skip fixing potholes and simply rename the street Pothole Avenue.",
        "The city found a clever way to save time.", "The city avoids real work and covers problems with empty gestures.", "lazy local government"),
       ("Experts recommend that teenagers get nine hours of sleep, which can easily be achieved by starting school at 7 a.m. and assigning four hours of homework.",
        "Teenagers can easily get nine hours of sleep.", "School schedules make healthy sleep impossible for teenagers.", "school schedules"),
       ("The airline is happy to introduce its new Comfort Plus seat: a regular seat, now available for an extra hundred dollars.",
        "The airline has a new, more comfortable seat.", "Airlines charge extra for things that should be standard.", "airline fees"),
       ("Studies show that reading the terms and conditions takes nine hours, so the company has kindly made the Accept button bigger.",
        "The company is being kind to users.", "Companies make it easy to agree without understanding.", "online terms of service"),
       ("Local man bravely posts a photo of his salad, changing the world one hashtag at a time.",
        "The man is doing something brave and important.", "Posting online is not real action.", "empty social media activism"),
       ("Congratulations! You have been selected to pay for a free vacation.",
        "You have won a free vacation.", "The offer is a scam disguised as a prize.", "deceptive advertising"),
       ("The mall has solved the problem of crowded parking lots by building a second mall in the parking lot.",
        "The mall has solved its parking problem.", "Developers make problems worse while claiming to solve them.", "careless development"),
       ("In a bold move to fight climate change, the company printed its new environmental policy on two thousand glossy brochures.",
        "The company is fighting climate change boldly.", "The company’s green talk is not matched by green action.", "corporate greenwashing"),
       ("Parents everywhere agree that children should spend more time outdoors, as long as it does not interfere with screen time.",
        "Parents want children outdoors.", "Adults say they value outdoor play but do not act on it.", "hypocrisy about children’s screen time"),
       ("The committee met for six hours to decide that future meetings should be shorter.",
        "The committee made a sensible decision.", "Bureaucracy wastes the time it claims to save.", "inefficient committees"),
       ("Our TV network is committed to serious journalism, which is why tonight’s top story is a dog that looks like a celebrity.",
        "The network is committed to serious journalism.", "The network prefers entertainment over real news.", "shallow news coverage"),
       ("Good news for shoppers: the price of the cereal stays the same, and the box now contains thirty percent more air.",
        "Shoppers are getting good news.", "Companies quietly give customers less for the same price.", "shrinking product sizes"),
       ("The fitness app congratulates you on walking 10,000 steps, most of them between your couch and the refrigerator.",
        "You achieved a fitness goal.", "Numbers can make us feel healthy without real change.", "fitness tracking culture"),
       ("To encourage creativity, the art class now requires all students to paint the same bowl of fruit in exactly the same way.",
        "The class encourages creativity.", "Strict rules can kill the creativity they claim to support.", "rigid schooling"),
       ("The candidate promised to lower taxes, raise spending, balance the budget and make every day a Saturday.",
        "The candidate has many good promises.", "Politicians make impossible promises to win votes.", "unrealistic campaign promises"),
       ("The library has gone fully digital. Unfortunately, the Wi-Fi password is printed in a book that is no longer available.",
        "The library has modernized successfully.", "Rushed modernization can create absurd new problems.", "poorly planned technology changes"),
       ("Our company values work-life balance, so we will now send work emails only between midnight and 6 a.m.",
        "The company values work-life balance.", "The company says it respects free time but invades it.", "workplace culture"),
       ("The superhero movie was a daring artistic risk: it was the same as the last eleven, with a new villain.",
        "The movie took a daring risk.", "Studios repeat safe formulas instead of taking real risks.", "formulaic blockbuster films"),
       ("The water park is proud to be eco-friendly: its new slide uses only one million gallons a day.",
        "The water park is eco-friendly.", "Calling a wasteful thing eco-friendly is absurd.", "false environmental claims"),
       ("This weekend only, the store is offering a huge discount on everything, now priced at what it cost last month.",
        "The store is giving a huge discount.", "The sale is a trick; prices were raised first.", "fake sales")]
SARC = [("You missed the bus again? Well, that’s just perfect.", "The speaker is annoyed."),
        ("Oh, great, another pop quiz. I was hoping for one of those.", "The speaker is unhappy about the quiz."),
        ("Nice of you to show up, only forty minutes late.", "The speaker is upset that the person is late."),
        ("Wow, you cleaned your room? It only took you three months.", "The speaker thinks it took far too long."),
        ("Thanks a lot for telling everyone my secret.", "The speaker is angry about the secret being shared."),
        ("I just love waiting on hold for an hour.", "The speaker hates waiting on hold."),
        ("What a beautiful day for a picnic,” she said as the hail began.", "The weather is terrible for a picnic."),
        ("Brilliant idea to leave the umbrella at home.", "Leaving the umbrella was a bad idea."),
        ("Sure, I’d love to rewrite the whole essay tonight.", "The speaker does not want to rewrite the essay."),
        ("You’re a real genius for locking the keys in the car.", "The speaker thinks the action was foolish."),
        ("Oh, perfect, the printer is jammed again.", "The speaker is frustrated with the printer."),
        ("Clearly the best time to mow the lawn is 6 a.m. on a Sunday.", "Mowing so early is inconsiderate."),
        ("That went well,” he said after the cake fell on the floor.", "The event went badly."),
        ("I’m so glad the Wi-Fi went down right before the deadline.", "The speaker is upset about the timing."),
        ("Great job reading the instructions,” the coach said as the tent collapsed.", "The person did not read the instructions."),
        ("Because nothing says fun like a three-hour traffic jam.", "The traffic jam is miserable.")]
SITU = ["The fire station burned down.", "The marriage counselor filed for divorce.", "The spelling bee champion misspelled her own name on the trophy form.",
        "A police officer’s car was stolen from the police station parking lot.", "The anti-littering sign was found lying in the gutter.",
        "The weather reporter got caught in a storm she had not predicted.", "The lifeguard had to be rescued from the pool.",
        "The time-management workshop started an hour late.", "The man who invented a famous diet gained fifty pounds.",
        "The safety inspector tripped over a loose cable during the inspection.", "The quietest student won the debate tournament.",
        "The locksmith locked himself out of his own shop.", "The tech company’s help line was down because of a computer glitch.",
        "The ‘Keep Off the Grass’ sign was planted in the middle of the lawn."]
PARODY = ["A poem in the solemn style of an epic, describing the heroic struggle to find matching socks on a school morning.",
          "A fake nature documentary that narrates a teenager’s bedroom as if it were a dangerous jungle.",
          "A mock movie trailer, with deep-voiced narration, for a story about doing laundry.",
          "A fake infomercial selling a ‘revolutionary’ product that turns out to be a pencil.",
          "A song that copies the tune of a famous love ballad but is about a cheeseburger.",
          "A spy-thriller style story in which the secret mission is returning a library book on time.",
          "A fake textbook chapter that explains, in very serious academic language, how to make toast.",
          "A mock award speech, full of tears and thanks, for finishing a crossword puzzle.",
          "A fairy tale rewritten in the dry language of a corporate business report.",
          "A news report in breaking-news style about a cat knocking a cup off a table.",
          "A fake travel guide that describes a high school cafeteria as an exotic destination.",
          "A dramatic sports commentary describing two grandparents racing for the last parking spot."]
DEV_E = {"satire": "<b>Satire</b> uses humor, irony or exaggeration to criticize a person, group or practice.",
         "sarcasm": "<b>Sarcasm</b> says the opposite of what the speaker means, usually to mock or show annoyance.",
         "situational irony": "<b>Situational irony</b> is when the outcome is the opposite of what we would expect.",
         "parody": "A <b>parody</b> imitates the style of a work or genre for comic effect.",
         "understatement": "<b>Understatement</b> makes something seem much smaller than it is."}


def u_satire(U, P):
    R = U.R

    def m_meant():
        t = R.choice(SAT)
        o = R.sample([x[2] for x in SAT if x != t], 2)
        return item("What does the writer really mean?<br>%s" % PAS % t[0], t[2], [t[1]] + o,
                    "The literal words say “%s” but the writer means: %s" % (t[1], t[2]))

    def m_target():
        t = R.choice(SAT)
        o = R.sample([x[3] for x in SAT if x != t], 3)
        return item("What is the target of this satire?<br>%s" % PAS % t[0], t[3], o, "The writer is mocking %s." % t[3])

    def m_literal():
        t = R.choice(SAT)
        o = R.sample([x[1] for x in SAT if x != t], 2)
        return item("Which choice states only what the text <b>literally</b> says, not what it means?<br>%s" % PAS % t[0], t[1], [t[2]] + o,
                    "Literally: “%s” The real point is different: %s" % (t[1], t[2]))

    def m_dev():
        k = R.choice(["satire", "sarcasm", "situational irony", "parody", "understatement"])
        s = {"satire": lambda: R.choice(SAT)[0], "sarcasm": lambda: R.choice(SARC)[0], "situational irony": lambda: R.choice(SITU),
             "parody": lambda: R.choice(PARODY), "understatement": lambda: R.choice(UNDER)[0]}[k]()
        if k == "sarcasm":
            s = "“" + s + ("" if "”" in s else "”")
        o = R.sample([x for x in DEV_E if x != k], 3)
        return item("Which device does this example use?<br>%s" % PAS % s, k, o, DEV_E[k])

    def m_sarc():
        s, m = R.choice(SARC)
        o = R.sample([x[1] for x in SARC if x[1] != m], 2)
        lit = "The speaker is " + R.choice(["pleased.", "grateful.", "impressed.", "delighted."])
        return item("What does the speaker really mean?<br>%s" % q("“" + s + ("" if "”" in s else "”")), m, [lit] + o, DEV_E["sarcasm"])

    sets = U.sets([
        ("What does the writer really mean?", [(m_meant, 20)]),
        ("What is being satirized?", [(m_target, 20)]),
        ("Stated or meant?", [(m_literal, 20)]),
        ("Name the device", [(m_dev, 20)]),
        ("Sarcasm and irony", [(m_sarc, 12), (m_dev, 8)]),
    ])
    body = lesson(
        "<p>In satire, irony and sarcasm, what a text <b>says</b> is not what it <b>means</b>. Read for the gap between the two.</p>"
        "<ul><li>Ask: Would a sensible person really believe this? If not, the writer may be joking or criticizing.</li>"
        "<li>Look for exaggeration, false praise or a ridiculous solution.</li>"
        "<li>Name the <b>target</b>: the person, group or practice being criticized.</li></ul>",
        [("To save time, the city will rename the street Pothole Avenue instead of fixing it.", ["Literally: a clever time-saver.", "Really: the city avoids real work."], "satire of lazy government"),
         ("“Oh, great, another pop quiz.”", ["The words praise the quiz.", "The tone shows the speaker is unhappy."], "sarcasm")],
        ["Taking satire literally and missing the criticism.", "Confusing sarcasm (a speaker’s mocking words) with situational irony (an unexpected outcome).",
         "Naming the topic instead of the target: the topic is phones; the target is the industry’s obsession with thinness."])
    faq = [("Why do writers use satire instead of direct criticism?", "Humor gets readers’ attention and can make a criticism more memorable and harder to dismiss."),
           ("How is parody different from satire?", "Parody imitates a style for comic effect. It becomes satire when the imitation is used to criticize something."),
           ("Can satire be misunderstood?", "Yes. Readers who take it literally may believe the opposite of what the writer means.")]
    return dict(code="RL.11-12.6", std="Analyze a case in which grasping a point of view requires distinguishing what is directly stated in a text from what is really meant (e.g., satire, sarcasm, irony, or understatement).",
                title="Satire, Sarcasm and Irony", short="Satire and irony",
                meta="Free Grades 11–12 reading worksheets on satire, sarcasm, parody and irony: tell what a text says from what it really means and find the target. 100 questions with answers (Common Core RL.11-12.6).",
                kb="What it says is not what it means", ks="Satire, sarcasm and irony say one thing and mean another. Find the gap and name the target of the criticism.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ advanced rhetorical devices (RI.11-12.6)
RD = {"chiasmus": ["We do not live to eat; we eat to live.", "Work to learn, and learn to work.", "Don’t let the town change you; change the town.",
                   "She lost her money but kept her pride; others keep their money and lose their pride.", "Fail at first to succeed at last, or succeed at first and fail at last.",
                   "Never let a fear of losing keep you from losing your fear.", "We shape our tools, and then our tools shape us.",
                   "Do not ask whether the team needs you; ask whether you need the team.", "The coach believes in the players because the players believe in the coach.",
                   "Seek knowledge to serve others, and serve others to seek knowledge.", "When the going is hard, the hard keep going."],
      "asyndeton": ["We came, we listened, we decided.", "She studied, practiced, rehearsed, performed.", "Wind, rain, hail, darkness, nothing stopped the rescue crew.",
                    "He was tired, hungry, cold, alone.", "Read widely, think deeply, write clearly.", "Bricks, beams, glass, steel: the tower rose in a year.",
                    "The crowd shouted, pushed, waved, sang.", "Plan carefully, start early, finish strong.", "They lost their homes, their jobs, their hope.",
                    "Lighter, quicker, cheaper.", "Doctors, nurses, drivers, cooks worked through the night."],
      "polysyndeton": ["We ran and laughed and shouted and sang until dawn.", "The storm brought wind and rain and hail and fear.",
                       "She was smart and funny and kind and brave.", "He packed his books and his maps and his compass and his hope.",
                       "The kitchen held bread and cheese and fruit and honey.", "They waited and waited and waited and finally gave up.",
                       "We will need courage and patience and luck.", "The road climbed and twisted and climbed again.",
                       "The child asked why and why and why again.", "The old house creaked and groaned and sighed in the wind.",
                       "He fixed the roof and the fence and the gate and the barn."],
      "epistrophe": ["When the town needed help, we answered. When the river flooded, we answered. When the fire came, we answered.",
                     "This is a school of the students, by the students, for the students.", "She trained for the race. She ate for the race. She slept for the race.",
                     "We cannot ignore the facts. We cannot hide from the facts. We must face the facts.", "Where there is doubt, ask questions; where there is fear, ask questions.",
                     "He gave his time to the city, his money to the city, his life to the city.", "The coach believed in us when we lost, when we tied, when we won.",
                     "In the morning, we work. In the afternoon, we work. At night, we work.", "Our parents fought for this park; our grandparents fought for this park.",
                     "Speak with care. Listen with care. Act with care.", "If you love the game, practice. If you want to win, practice."],
      "hypophora": ["Why should we protect the wetlands? Because they protect us from floods.", "What makes a great leader? The courage to listen.",
                    "How did the small team win? It trusted each other.", "What is the cost of doing nothing? Higher bills next year.",
                    "Why do students lose sleep? Homework, phones and early bells.", "Who benefits from the new law? Families who rent.",
                    "Where will the money come from? A small fee on new buildings.", "Is the plan perfect? No, but it is a start.",
                    "When should we act? Today, before prices rise.", "What did the experiment prove? That plants need more than light.",
                    "Why read old novels? Because people have not changed."]}
RD_E = {"chiasmus": "<b>Chiasmus</b> repeats ideas in reverse order (A–B, B–A): we live to eat / we eat to live.",
        "asyndeton": "<b>Asyndeton</b> leaves out conjunctions between items: we came, we listened, we decided.",
        "polysyndeton": "<b>Polysyndeton</b> repeats conjunctions: wind and rain and hail.",
        "epistrophe": "<b>Epistrophe</b> repeats the same words at the end of several clauses.",
        "hypophora": "<b>Hypophora</b> asks a question and then answers it."}
RD_EFF = {"chiasmus": "The reversed order makes the idea memorable and shows a sharp contrast.",
          "asyndeton": "Leaving out the conjunctions creates speed and urgency.",
          "polysyndeton": "Repeating and slows the pace and makes the list feel overwhelming or abundant.",
          "epistrophe": "Repeating the ending hammers home one key idea.",
          "hypophora": "Asking and answering a question guides the audience’s thinking."}
PURP = [("A mayor speaking after a flood: “We lost roads, we lost homes, we lost neighbors. We did not lose our will.”", "to inspire the town to rebuild",
         ["to blame the weather service", "to describe the history of the town", "to announce a tax increase"]),
        ("A scientist writing to the public: “Why does the ice matter? Because when it melts, the sea rises, and the coast moves inland.”", "to explain why melting ice is a threat",
         ["to sell a product", "to entertain readers with a story", "to praise other scientists"]),
        ("A principal at graduation: “You came here as strangers; you leave as a family.”", "to celebrate how the class has grown together",
         ["to warn about college costs", "to criticize the students", "to explain school rules"]),
        ("A coach before a final: “Run and fight and dig and never stop.”", "to motivate the team to keep pushing",
         ["to explain the rules of the game", "to calm the team down", "to criticize the referee"]),
        ("An activist: “Clean air is not a luxury for the few; it is a right for the many.”", "to argue that clean air belongs to everyone",
         ["to describe the weather", "to sell air purifiers", "to praise wealthy people"]),
        ("A columnist: “Do we need another parking garage? No. We need buses that run on time.”", "to persuade readers to support better buses",
         ["to describe a new garage", "to apologize for traffic", "to explain how garages are built"]),
        ("A senator: “We will not be silent; we will not be still; we will not be moved.”", "to show firm determination",
         ["to admit defeat", "to change the subject", "to make a joke"]),
        ("A historian: “The town built the railroad, and then the railroad built the town.”", "to show how the railroad and the town shaped each other",
         ["to list the names of workers", "to criticize railroads", "to describe a train schedule"]),
        ("An ad for a charity: “A blanket, a meal, a bed. That is all it takes.”", "to show that small gifts make a big difference",
         ["to sell blankets", "to describe a hotel", "to complain about prices"]),
        ("A doctor’s op-ed: “Sleep is not wasted time; wasted time is lost sleep.”", "to persuade readers that sleep is valuable",
         ["to describe a dream", "to sell a mattress", "to explain a medical study in detail"]),
        ("A student council speech: “Who will fix our broken water fountains? We will.”", "to rally students to take responsibility",
         ["to blame the janitors", "to explain plumbing", "to cancel an event"]),
        ("A nature writer: “The forest gave us shade and water and wood and wonder.”", "to show how much the forest gives people",
         ["to describe how to cut trees", "to warn about wildfires", "to sell lumber"])]


def u_rhetoric(U, P):
    R = U.R
    ALL = [(k, s) for k, v in RD.items() for s in v]
    KEYS = list(RD)

    def m_id():
        k, s = R.choice(ALL)
        return item("Which rhetorical device is used?<br>%s" % q(s), k, R.sample([x for x in KEYS if x != k], 3), RD_E[k])

    def m_eff():
        k, s = R.choice(ALL)
        return item("What is the main effect of the device in this sentence?<br>%s" % q(s), RD_EFF[k], R.sample([RD_EFF[x] for x in KEYS if x != k], 3), RD_E[k])

    def m_pick():
        k = R.choice(KEYS)
        s = R.choice(RD[k])
        o = [R.choice(RD[x]) for x in R.sample([x for x in KEYS if x != k], 3)]
        return item("Which sentence uses <b>%s</b>?" % k, s, o, RD_E[k])

    def m_purp():
        s, a, wr = R.choice(PURP)
        return item("What is the speaker’s main purpose?<br>%s" % PAS % s, a, wr, "The style supports the purpose: %s." % a)

    sets = U.sets([
        ("Name the device", [(m_id, 20)]),
        ("Find the example", [(m_pick, 20)]),
        ("What is the effect?", [(m_eff, 20)]),
        ("Style and purpose", [(m_purp, 10), (m_id, 10)]),
        ("Mixed practice", [(m_eff, 10), (m_pick, 10)]),
    ])
    body = lesson(
        "<p>Powerful speakers and writers shape <b>how</b> they say things to make readers feel and remember. Name the device, then ask what it does.</p>"
        "<ul><li><b>Chiasmus:</b> A–B, B–A. <i>We shape our tools, and then our tools shape us.</i></li>"
        "<li><b>Asyndeton:</b> no conjunctions. <i>We came, we listened, we decided.</i></li>"
        "<li><b>Polysyndeton:</b> many conjunctions. <i>wind and rain and hail and fear</i></li>"
        "<li><b>Epistrophe:</b> the same ending. <i>… we answered. … we answered.</i></li>"
        "<li><b>Hypophora:</b> ask, then answer. <i>Why protect the wetlands? Because they protect us.</i></li></ul>",
        [("Read widely, think deeply, write clearly.", ["There is no and before the last item.", "The pace is quick and punchy."], "asyndeton"),
         ("We do not live to eat; we eat to live.", ["live … eat, then eat … live.", "The order is reversed."], "chiasmus")],
        ["Confusing epistrophe (same ending) with anaphora (same beginning).", "Calling any question a rhetorical question; hypophora answers its own question.",
         "Naming the device but not explaining its effect on the audience."])
    faq = [("Why analyze devices at all?", "Because style is part of the argument. A device can make a point urgent, memorable or emotional."),
           ("Is chiasmus the same as antithesis?", "Not quite. Antithesis contrasts ideas in parallel form; chiasmus reverses the order of repeated words or ideas."),
           ("Can one sentence use several devices?", "Yes. Many famous lines combine parallelism, repetition and contrast.")]
    return dict(code="RI.11-12.6", std="Determine an author’s point of view or purpose in a text in which the rhetoric is particularly effective, analyzing how style and content contribute to the power, persuasiveness, or beauty of the text.",
                title="Advanced Rhetorical Devices", short="Rhetorical devices",
                meta="Free Grades 11–12 rhetoric worksheets: chiasmus, asyndeton, polysyndeton, epistrophe and hypophora, their effects and the author’s purpose. 100 questions with answers (Common Core RI.11-12.6).",
                kb="Style is part of the argument", ks="Chiasmus, asyndeton, polysyndeton, epistrophe and hypophora shape how an idea sounds and how readers remember it.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ narrative point of view and unreliable narrators (RL.11-12.6)
# scene: (action past tense, place, thought with {obj}, outward behavior with {pos}, other person, other's hidden thought)
SCENE = [("waited", "at the bus stop in the rain", "wondered whether Dad had forgotten {obj}", "checked {pos} phone twice and sighed", "Dad", "was stuck in traffic, rehearsing an apology"),
         ("stood", "at the edge of the diving board", "felt {pos} stomach drop", "looked down at the water and did not move", "the coach", "was secretly worried about the cold water"),
         ("opened", "the letter from the university", "hoped for good news", "unfolded the page slowly", "Grandma", "had already guessed the answer from the thin envelope"),
         ("walked", "into the new school", "feared that no one would talk to {obj}", "held {pos} schedule tightly", "the girl by the lockers", "was planning to say hello"),
         ("sat", "in the dentist’s office", "tried not to think about the drill", "tapped {pos} foot on the floor", "the dentist", "was running late and felt guilty"),
         ("climbed", "the last hill of the race", "could think only of the finish line", "pumped {pos} arms and kept running", "the runner behind", "was about to quit"),
         ("cooked", "dinner for the family", "wanted the meal to be perfect", "tasted the sauce and added salt", "the guests", "were too nervous to be hungry"),
         ("stepped", "onto the stage", "forgot the first line of the speech", "smiled and cleared {pos} throat", "the principal", "thought the pause was planned"),
         ("searched", "the attic for the old photo", "remembered the summer at the lake", "lifted box after box", "Mom", "had hidden the photo to frame it"),
         ("waited", "outside the principal’s office", "replayed the argument in {pos} mind", "stared at the clock", "the principal", "had already decided to give a warning"),
         ("drove", "through the storm", "regretted leaving so late", "gripped the wheel with both hands", "the passenger", "was pretending to be asleep"),
         ("held", "the injured bird", "worried that it would not survive", "wrapped it in a towel", "the vet", "knew the wing would heal"),
         ("knocked", "on the neighbor’s door", "rehearsed what to say about the broken window", "stepped back and waited", "the neighbor", "had seen the whole thing and was not angry"),
         ("listened", "to the job interview questions", "felt sure that the answers were wrong", "nodded and took notes", "the interviewer", "had already chosen to hire the candidate")]
NAMES_F = ["Maya", "Elena", "Priya", "Grace", "Lucia", "Nora", "Imani", "Sofia"]
NAMES_M = ["Daniel", "Omar", "Leo", "Marcus", "Kenji", "Andre", "Sam", "Diego"]
POV_E = {"first person": "A <b>first-person</b> narrator is a character who tells the story using I.",
         "second person": "A <b>second-person</b> narrator speaks to the reader as you.",
         "third person limited": "A <b>third-person limited</b> narrator uses he or she and shares the thoughts of only one character.",
         "third person omniscient": "A <b>third-person omniscient</b> narrator knows the thoughts of several characters.",
         "third person objective": "A <b>third-person objective</b> narrator reports only actions and words, like a camera, with no thoughts."}
POV_Q = [("Which point of view lets readers know the thoughts of several characters?", "third person omniscient"),
         ("Which point of view reports only what can be seen and heard, like a camera?", "third person objective"),
         ("Which point of view uses I and shows events through one character’s eyes?", "first person"),
         ("Which point of view addresses the reader as you?", "second person"),
         ("Which point of view uses he or she but shares only one character’s thoughts?", "third person limited"),
         ("Which point of view makes an unreliable narrator most likely?", "first person"),
         ("Which point of view lets a narrator reveal something no single character knows?", "third person omniscient"),
         ("Which point of view leaves readers to infer feelings from actions alone?", "third person objective"),
         ("Which point of view is common in choose-your-own-adventure books?", "second person"),
         ("Which point of view creates suspense by limiting readers to one outside character’s knowledge?", "third person limited"),
         ("Which point of view shares the narrator’s blind spots most directly, because the narrator is a character?", "first person"),
         ("Which point of view can move freely between the minds of characters in different places?", "third person omniscient"),
         ("Which point of view reads like a security camera’s record of events?", "third person objective"),
         ("Which point of view makes the reader feel like the main character?", "second person")]
# unreliable narrators: (sentences, index of the clue, reason)
UNREL = [(["I am the most honest person in this town.", "Everyone says so, though I can’t recall anyone saying it to my face.", "I work at the bank on Elm Street.", "I have worked there for ten years."], 1, "contradicts"),
         (["My memory of that night is perfect.", "We left the party at ten, or maybe it was after midnight.", "The roads were dry.", "I drove carefully the whole way."], 1, "contradicts"),
         (["My brother started the fight.", "I only pushed him because he looked at me.", "We were in the backyard.", "It was a Saturday."], 1, "bias"),
         (["Our team played a clean game.", "The referee called eight fouls on us.", "The crowd was loud.", "Our captain only tripped two players."], 3, "contradicts"),
         (["I was six that summer.", "I believed the man next door was a spy, because he wore sunglasses and walked his dog at night.", "Mother said he worked at the hospital.", "He had a small brown dog."], 1, "child"),
         (["When Uncle Ray visited, the grown-ups laughed too loudly.", "I thought it meant they were happy.", "Later, Mom cried in the kitchen.", "Dad said it was nothing."], 1, "child"),
         (["I had a fever of 104 that week.", "The walls breathed, and the clock spoke to me.", "The nurse came in twice a day.", "I asked for a glass of water."], 1, "unwell"),
         (["I hadn’t slept in three days.", "I sat in the kitchen with a cup of tea.", "Then I heard footsteps upstairs.", "I live in a one-story house."], 3, "unwell"),
         (["It was forty years ago, so the details are cloudy.", "We lived in a yellow house by the train tracks.", "My sister was nine.", "I am sure she lied to me that day."], 0, "memory"),
         (["I have fished this lake for years.", "The fish I caught was the size of a canoe.", "Nobody else saw it.", "It got away before I could take a picture."], 1, "boast"),
         (["I never get jealous.", "When Ana won the award, I was happy for her.", "Of course, the judges were her friends.", "I clapped with everyone else."], 2, "bias"),
         (["I am not a gossip.", "I only told three people about Tom’s grades.", "Tom found out on Monday.", "He hasn’t spoken to me since."], 1, "contradicts"),
         (["I don’t trust doctors.", "The doctor said my arm was broken.", "The X-ray showed a crack.", "I still can’t lift it, but that’s the cold weather."], 3, "denial"),
         (["Everyone in my office admires me.", "That must be why they stop talking when I walk in.", "I work on the fourth floor.", "My desk is near the window."], 1, "denial"),
         (["I can tell you exactly what happened at the wedding.", "I had been at the punch bowl for hours, and the room was spinning a little.", "The best man fell off the stage.", "The band played until midnight."], 1, "unwell"),
         (["I have always been fair to my employees.", "I fired Jenkins only because he was late once in ten years.", "He was a good worker.", "But rules are rules."], 1, "contradicts"),
         (["My grandmother told me this story when I was very small.", "I have retold it so many times that I’m not sure which parts are hers.", "There was a wolf, and a silver key.", "She told it every winter."], 1, "memory"),
         (["I didn’t eat the cake.", "There was frosting on my sleeve, but that happens.", "The dog was in the other room.", "It was my sister’s birthday cake."], 1, "denial"),
         (["I am a calm person.", "I only threw the phone because it wouldn’t load.", "It was a gift from my aunt.", "The screen cracked when it hit the wall."], 1, "contradicts"),
         (["My rival, Clara, cheated in the spelling bee.", "I can’t prove it, but she smiled too much.", "The final word was ‘rhythm.’", "She won a dictionary."], 1, "bias"),
         (["When I was four, I was sure the moon followed our car.", "I waved at it every night.", "My father drove us to the coast that summer.", "The trip took two days."], 0, "child"),
         (["I was buying milk when I saw my old math teacher.", "I said hello and reminded him of my test scores.", "He said his name was Bob and he had never been a teacher.", "He must have forgotten."], 3, "denial")]
WHY = {"contradicts": "The narrator says one thing and then contradicts it.", "bias": "The narrator is clearly biased against someone.",
       "child": "The narrator is a child who misunderstands what is happening.", "unwell": "The narrator’s judgment is affected by illness, exhaustion or confusion.",
       "memory": "The narrator admits that the memory is unclear.", "boast": "The narrator tends to exaggerate.",
       "denial": "The narrator refuses to accept obvious evidence."}


def u_pov(U, P):
    R = U.R
    KEYS = list(POV_E)

    def passage(k):
        a, place, th, out, other, oth = R.choice(SCENE)
        fem = R.random() < 0.5
        n = R.choice(NAMES_F if fem else NAMES_M)
        sub, obj, pos = ("she", "her", "her") if fem else ("he", "him", "his")
        th_ = th.replace("{obj}", obj).replace("{pos}", pos)
        out_ = out.replace("{pos}", pos)
        if k == "first person":
            t = "I %s %s. I %s. I %s." % (a, place, th.replace("{obj}", "me").replace("{pos}", "my"), out.replace("{pos}", "my"))
        elif k == "second person":
            t = "You %s %s. You %s. You %s." % (a, place, th.replace("{obj}", "you").replace("{pos}", "your"), out.replace("{pos}", "your"))
        elif k == "third person limited":
            t = "%s %s %s. %s %s. %s %s." % (n, a, place, sub.capitalize(), th_, sub.capitalize(), out_)
        elif k == "third person omniscient":
            t = "%s %s %s and %s. Meanwhile, %s %s." % (n, a, place, th_, other, oth)
        else:
            t = "%s %s %s. %s %s." % (n, a, place, sub.capitalize(), out_)
        return t[0].upper() + t[1:]

    def m_id():
        k = R.choice(KEYS)
        o = R.sample([x for x in KEYS if x != k], 3)
        return item("What point of view is used?<br>%s" % PAS % passage(k), k, o, POV_E[k])

    def m_know():
        s, a = R.choice(POV_Q)
        return item(s, a, R.sample([x for x in KEYS if x != a], 3), POV_E[a])

    def m_clue():
        ss, i, why = R.choice(UNREL)
        return item("Which sentence gives the clearest clue that the narrator may be unreliable?<br>%s" % PAS % " ".join(ss), ss[i], [x for j, x in enumerate(ss) if j != i],
                    WHY[why])

    def m_why():
        ss, i, why = R.choice(UNREL)
        o = R.sample([x for x in WHY if x != why], 3)
        return item("Why should readers doubt this narrator?<br>%s" % PAS % " ".join(ss), WHY[why], [WHY[x] for x in o],
                    "Clue: <i>%s</i>" % ss[i])

    sets = U.sets([
        ("Identify the point of view", [(m_id, 20)]),
        ("What does each point of view allow?", [(m_know, 8), (m_id, 12)]),
        ("Find the clue", [(m_clue, 20)]),
        ("Why doubt the narrator?", [(m_why, 20)]),
        ("Mixed practice", [(m_id, 16), (m_know, 4)]),
    ])
    body = lesson(
        "<p>The <b>point of view</b> decides what readers can know.</p>"
        "<ul><li><b>First person</b> (I): we know one character’s thoughts, and that character may be wrong.</li>"
        "<li><b>Second person</b> (you): the reader is placed inside the story.</li>"
        "<li><b>Third person limited</b>: he or she, with one character’s thoughts.</li>"
        "<li><b>Third person omniscient</b>: the thoughts of several characters.</li>"
        "<li><b>Third person objective</b>: only actions and words.</li></ul>"
        "<p>An <b>unreliable narrator</b> tells the story in a way we cannot fully trust: because of bias, youth, illness, a poor memory, or a refusal to see the truth. "
        "Readers must read between the lines.</p>",
        [("I never get jealous. Of course, the judges were her friends.", ["The narrator claims not to be jealous.", "Then blames the judges unfairly."], "biased narrator"),
         ("Maya waited at the bus stop. She checked her phone twice and sighed.", ["We see only actions.", "No thoughts are given."], "third person objective")],
        ["Calling any story with I a first-person story even when I appears only in dialogue.", "Assuming the narrator is always telling the truth.",
         "Confusing limited (one mind) with omniscient (many minds)."])
    faq = [("Why would an author choose an unreliable narrator?", "It makes readers active detectives and can reveal a character’s self-deception, humor or tragedy."),
           ("Can a third-person narrator be unreliable?", "Rarely, but a limited narrator can share a character’s mistaken beliefs, so readers still have to judge."),
           ("How do I spot unreliability?", "Look for contradictions, strong bias, admitted confusion, or gaps between what the narrator says and what other characters do.")]
    return dict(code="RL.11-12.6", std="Analyze a case in which grasping a point of view requires distinguishing what is directly stated in a text from what is really meant (e.g., satire, sarcasm, irony, or understatement).",
                title="Point of View and Unreliable Narrators", short="Unreliable narrators",
                meta="Free Grades 11–12 reading worksheets on narrative point of view and unreliable narrators: identify the point of view and find clues that a narrator cannot be trusted. 100 questions with answers (Common Core RL.11-12.6).",
                kb="Who tells the story, and can we trust it?", ks="Point of view decides what we can know. An unreliable narrator’s bias, youth or confusion means we must read between the lines.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ evaluating sources (W.11-12.8)
# (research question, short topic, credible source)
TOPIC = [("How does screen time affect teen sleep?", "teen sleep", "a peer-reviewed study in a pediatrics journal"),
         ("Did the 1918 flu pandemic change public health laws?", "the 1918 flu", "a history book from a university press, with endnotes"),
         ("How fast are glaciers in Alaska melting?", "Alaska’s glaciers", "data from the U.S. Geological Survey"),
         ("What is the unemployment rate in our state?", "state unemployment", "the latest report from the Bureau of Labor Statistics"),
         ("Is the local river safe for swimming?", "river water quality", "water test results from the state environmental agency"),
         ("How did women gain the right to vote in the U.S.?", "women’s suffrage", "the National Archives’ collection of suffrage documents"),
         ("Do school uniforms improve attendance?", "school uniforms", "a study by university education researchers that compares schools"),
         ("How effective is the flu vaccine this year?", "the flu vaccine", "the Centers for Disease Control and Prevention website"),
         ("What did the Supreme Court decide in a recent free-speech case?", "the free-speech ruling", "the Court’s published opinion"),
         ("How do bees find flowers?", "bee navigation", "an article in a scientific journal by biologists who study bees"),
         ("What were the causes of the Great Depression?", "the Great Depression", "an economic history written by a respected historian, with sources"),
         ("How many people live in our county?", "county population", "the U.S. Census Bureau’s data"),
         ("How do electric cars affect air quality?", "electric cars and air", "a report from an independent research institute that shows its methods"),
         ("What did people in our town think of the new highway in 1960?", "the 1960 highway", "letters to the editor in the town newspaper from 1960"),
         ("How does exercise affect memory?", "exercise and memory", "a review of many studies in a medical journal"),
         ("How safe is the old bridge on Main Street?", "the Main Street bridge", "the state transportation department’s inspection report"),
         ("What is the life cycle of the monarch butterfly?", "monarch butterflies", "a university entomology department’s research page"),
         ("How much plastic ends up in the ocean?", "ocean plastic", "a study published in a peer-reviewed science journal"),
         ("How does the city spend its budget?", "the city budget", "the official budget document posted by the city council"),
         ("How did soldiers experience the Civil War?", "Civil War soldiers", "letters and diaries written by soldiers during the war"),
         ("Does a four-day school week help students learn?", "four-day school weeks", "a study by a nonpartisan education research center"),
         ("What are the risks of energy drinks for teens?", "energy drinks", "guidance from a national association of pediatricians"),
         ("How did the space race begin?", "the space race", "NASA’s history office archives"),
         ("How common are earthquakes in our region?", "regional earthquakes", "the U.S. Geological Survey’s earthquake records"),
         ("What did the governor say about the new law?", "the governor’s statement", "the full transcript of the governor’s press conference"),
         ("How do vaccines train the immune system?", "vaccines and immunity", "an explanation on a national health institute’s website"),
         ("How did jazz develop in New Orleans?", "early jazz", "a music history book by a scholar, with interviews and recordings cited"),
         ("How much does recycling reduce waste in our city?", "city recycling", "the city sanitation department’s annual report")]
WEAK = {"bias": ("a sponsored article about %s paid for by a company with a stake in the issue", "It may be biased, because a company with a financial interest paid for it."),
        "date": ("an article about %s written thirty years ago", "It may be out of date."),
        "anon": ("an anonymous post about %s on a discussion forum", "The author is anonymous, so readers cannot judge the author’s expertise."),
        "opinion": ("a celebrity’s social media video giving opinions on %s", "It offers opinions, not evidence, from someone without expertise."),
        "satire": ("a humor website’s joke article about %s", "It is satire, not meant to be factual."),
        "nosrc": ("a blog post about %s that cites no sources", "It gives no sources, so its claims cannot be checked.")}
HIST = {"the 1918 flu", "women’s suffrage", "the Great Depression", "the 1960 highway", "Civil War soldiers", "the space race", "early jazz"}
TYPE = [("a soldier’s diary written during the war", "primary source"), ("a photograph taken at the scene of the event", "primary source"),
        ("a speech recorded on the day it was given", "primary source"), ("the original data from a scientist’s experiment", "primary source"),
        ("a letter written by a president", "primary source"), ("an interview with a person who witnessed the flood", "primary source"),
        ("the text of a law passed by Congress", "primary source"), ("a newspaper article written on the day of the event", "primary source"),
        ("a census record from 1900", "primary source"), ("a painter’s own sketchbook", "primary source"),
        ("a novelist’s handwritten manuscript", "primary source"), ("a survey that you conduct yourself", "primary source"),
        ("a court’s written decision in a case", "primary source"), ("minutes from a city council meeting", "primary source"),
        ("a biography of a president written by a historian", "secondary source"), ("a documentary film about the Civil War made in 2010", "secondary source"),
        ("a textbook chapter on the Great Depression", "secondary source"), ("a journal article that analyzes other studies", "secondary source"),
        ("a critic’s review of a novel", "secondary source"), ("a history book about ancient Rome", "secondary source"),
        ("a magazine article explaining a new discovery", "secondary source"), ("a scholar’s essay interpreting a poem", "secondary source"),
        ("a podcast in which historians discuss a war", "secondary source"), ("a news analysis written years after an election", "secondary source"),
        ("a report that summarizes the results of many surveys", "secondary source"), ("a lecture about a famous speech", "secondary source"),
        ("an encyclopedia entry", "tertiary source"), ("a dictionary", "tertiary source"), ("an almanac", "tertiary source"),
        ("a bibliography listing books on a topic", "tertiary source"), ("a fact book of world statistics", "tertiary source"),
        ("a library database index", "tertiary source"), ("a handbook that summarizes facts in a field", "tertiary source"),
        ("a glossary of science terms", "tertiary source"), ("an atlas", "tertiary source"), ("a textbook’s index of key terms", "tertiary source")]
TYPE_E = {"primary source": "A <b>primary source</b> is firsthand evidence created at the time or by someone directly involved.",
          "secondary source": "A <b>secondary source</b> analyzes or explains primary sources.",
          "tertiary source": "A <b>tertiary source</b> collects and summarizes information, like an encyclopedia or index.",
          "not a research source": "Some materials are not useful as research sources at all."}
# (source sentence, author, quote+cite, close paraphrase without cite, proper paraphrase, copy without quotes)
PLAG = [("Teenagers who use phones after midnight sleep, on average, ninety minutes less than their peers.", "Lee"),
        ("The city lost nearly half of its trees in the storm of 1938.", "Ortiz"),
        ("Bees can recognize human faces, much as they learn the shapes of flowers.", "Patel"),
        ("Rising sea levels threaten more than two hundred coastal towns in the region.", "Nguyen"),
        ("Students who read for pleasure score higher on vocabulary tests.", "Brooks"),
        ("The factory closed in 1985, and the town’s population fell by a third within ten years.", "Haas"),
        ("Short walks after meals can lower blood sugar more than long walks once a day.", "Kim"),
        ("Most of the plastic in the ocean comes from rivers that flow through large cities.", "Santos"),
        ("Early jazz musicians often learned by ear in brass bands and churches.", "Ellis"),
        ("Electric buses produce no tailpipe emissions, but their batteries require rare metals.", "Morgan"),
        ("Monarch butterflies travel up to three thousand miles to their winter homes.", "Reyes"),
        ("The bridge was rated in poor condition during its last three inspections.", "Grant"),
        ("Volunteers planted more than ten thousand trees along the river last spring.", "Chen"),
        ("Children who learn two languages often switch between tasks more easily.", "Novak")]


def u_sources(U, P):
    R = U.R

    def m_best():
        qn, t, good = R.choice(TOPIC)
        ks = R.sample([k for k in WEAK if not (k == "date" and t in HIST)], 3)
        return item("Research question: <i>%s</i><br>Which source is most credible?" % qn, good, [WEAK[k][0] % t for k in ks],
                    "%s is authoritative, relevant and based on evidence." % (good[0].upper() + good[1:]))

    def m_flaw():
        qn, t, good = R.choice(TOPIC)
        k = R.choice([k for k in WEAK if not (k == "date" and t in HIST)])
        o = R.sample([x for x in WEAK if x != k], 3)
        return item("You are researching <i>%s</i>. What is the main weakness of this source?<br>%s" % (t, q(WEAK[k][0] % t)), WEAK[k][1], [WEAK[x][1] for x in o],
                    WEAK[k][1])

    def m_type():
        s, k = R.choice(TYPE)
        o = [x for x in TYPE_E if x != k]
        return item("What kind of source is <b>%s</b>?" % s, k, o, TYPE_E[k])

    def m_plag():
        s, a = R.choice(PLAG)
        good = "“%s” (%s)." % (s.rstrip("."), a)
        part = "According to research, %s." % (s[0].lower() + s[1:].rstrip("."))
        wrong = [s, part, "“%s.”" % s.rstrip(".")]
        return item("Which use of this source avoids plagiarism?<br>Source (%s): %s" % (a, q(s)), good, wrong,
                    "Put the exact words in quotation marks and name the source. Copying without quotation marks or credit is plagiarism.")

    sets = U.sets([
        ("Which source is most credible?", [(m_best, 20)]),
        ("What is the weakness?", [(m_flaw, 20)]),
        ("Primary, secondary or tertiary?", [(m_type, 20)]),
        ("Avoiding plagiarism", [(m_plag, 12), (m_flaw, 8)]),
        ("Mixed practice", [(m_type, 10), (m_flaw, 10)]),
    ])
    body = lesson(
        "<p>Strong research uses <b>authoritative</b> sources and uses them honestly. For each source, ask:</p>"
        "<ul><li><b>Who wrote it?</b> An expert or an official agency, or someone anonymous?</li>"
        "<li><b>Why?</b> To inform, or to sell, persuade or entertain?</li>"
        "<li><b>When?</b> Is it current enough for your question?</li>"
        "<li><b>Where is the evidence?</b> Does it cite sources and show its methods?</li>"
        "<li><b>What kind?</b> Primary (firsthand), secondary (analysis) or tertiary (a summary such as an encyclopedia).</li></ul>"
        "<p>When you use a source, quote exact words in quotation marks or paraphrase in your own words, and always give credit.</p>",
        [("Research question: Is the river safe for swimming? Source: a blog with no sources.", ["The claims cannot be checked.", "A state agency’s water tests are better."], "weak source"),
         ("A soldier’s diary from 1863", ["Written by someone who was there, at the time."], "primary source")],
        ["Trusting a source because it looks professional or appears first in a search.", "Changing a few words of a sentence and calling it your own.",
         "Thinking a secondary source is always worse; it depends on the research question."])
    faq = [("Is Wikipedia a good source?", "It is a tertiary source: useful for background and for finding the sources it cites, which you should read and cite instead."),
           ("Do I need to cite a paraphrase?", "Yes. Ideas belong to their authors even when you use your own words."),
           ("Is a primary source always reliable?", "No. A diary is firsthand but may be biased or mistaken. Evaluate every source.")]
    return dict(code="W.11-12.8", std="Gather relevant information from multiple authoritative print and digital sources, using advanced searches effectively; assess the strengths and limitations of each source in terms of the task, purpose, and audience; integrate information into the text selectively to maintain the flow of ideas, avoiding plagiarism and overreliance on any one source and following a standard format for citation.",
                title="Evaluating Sources and Avoiding Plagiarism", short="Evaluating sources",
                meta="Free Grades 11–12 research worksheets: choose credible sources, spot weaknesses, tell primary, secondary and tertiary sources apart and avoid plagiarism. 100 questions with answers (Common Core W.11-12.8).",
                kb="Who, why, when and where is the evidence?", ks="Choose authoritative, current sources with evidence, know primary from secondary, and give credit for every quotation and paraphrase.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ argument structure (W.11-12.1)
# (claim, evidence, reasoning, counterclaim, rebuttal)
ARG = [("Our school should start classes at 9 a.m.", "A district study found that students at late-start schools slept 45 minutes more on school nights.",
        "More sleep improves attention and memory, so later start times help students learn.", "Some parents argue that a later start makes it harder for them to get to work.",
        "However, the district can open the building early with supervised study for students who must arrive early."),
       ("The city should build protected bike lanes on Main Street.", "In cities that added protected lanes, injuries to cyclists fell by about a third.",
        "Separating bikes from cars removes the most common cause of crashes.", "Store owners worry that losing parking spaces will hurt business.",
        "Yet studies of similar streets show that cyclists shop more often and spend as much per month as drivers."),
       ("Students should be allowed to retake major tests.", "At schools with retake policies, more students mastered the material by the end of the term.",
        "The goal of a test is to show learning, and a retake rewards students who keep learning.", "Critics say retakes encourage students not to prepare the first time.",
        "But requiring test corrections before a retake makes students prepare twice as carefully."),
       ("The town should ban single-use plastic bags.", "Volunteers collected over twelve thousand bags from the river last year.",
        "A ban stops the problem at its source instead of cleaning up afterward.", "Some shoppers say reusable bags are inconvenient.",
        "The store can sell low-cost reusable bags, and most shoppers adjust within a few weeks."),
       ("Every high school student should take a personal finance course.", "A national survey found that most young adults could not answer basic questions about interest.",
        "Understanding money helps people avoid debt and make better choices for life.", "Others argue that the schedule is already too full.",
        "Finance can replace an elective, and its value lasts longer than most single courses."),
       ("The library should stay open until 9 p.m.", "Library records show that the busiest hour is the last one before closing.",
        "Many students have no quiet place to study at home, so longer hours meet a real need.", "The city says longer hours cost too much.",
        "The extra cost is small compared with the benefit, and volunteers can staff the desk two nights a week."),
       ("Schools should limit phone use during class.", "Teachers in a pilot program reported fewer distractions and higher test scores.",
        "Phones pull attention away from lessons, and attention is necessary for learning.", "Some students say they need phones for emergencies.",
        "Phones can stay in backpacks, and the office can always reach families in an emergency."),
       ("Our county should plant more trees in its neighborhoods.", "Neighborhoods with fewer trees were up to ten degrees hotter on summer afternoons.",
        "Shade lowers temperatures, which protects health and cuts energy bills.", "Opponents say trees are expensive to maintain.",
        "The savings on cooling and health care are greater than the cost of care."),
       ("Community service should be a graduation requirement.", "Students who volunteered reported stronger ties to their community in a state survey.",
        "Serving others builds skills and a sense of responsibility that classes alone cannot teach.", "Critics say required service is not true volunteering.",
        "Even required service often turns into lasting habits, as many students keep volunteering afterward."),
       ("The cafeteria should offer more plant-based meals.", "In a student poll, sixty percent said they would choose a plant-based option twice a week.",
        "Offering choices students want reduces waste and supports health.", "Some argue students will not eat vegetables.",
        "Schools that tested tasty plant-based meals found that students chose them often."),
       ("Voting should be allowed by mail for all citizens.", "States with mail voting have seen higher turnout among working adults.",
        "Mail voting removes barriers such as long lines and work schedules.", "Opponents fear that mail voting increases fraud.",
        "Audits in states with mail voting have found fraud to be extremely rare."),
       ("High schools should teach coding to all students.", "Jobs that require coding skills are growing faster than most other jobs.",
        "Coding teaches problem-solving that helps in any career.", "Some say not every student needs to be a programmer.",
        "The course teaches logical thinking, not only programming, so it benefits everyone."),
       ("The town should turn the empty lot into a community garden.", "A survey of residents showed strong support, and similar gardens raised nearby property values.",
        "A garden provides fresh food and a place for neighbors to meet.", "Some residents would prefer a parking lot.",
        "There is already unused parking two blocks away, while green space is scarce."),
       ("Teenagers should be required to take a driving safety course before getting a license.", "New drivers who complete safety courses have fewer crashes in their first year.",
        "Training teaches skills that only practice would otherwise teach, often after an accident.", "Some families say the course costs too much.",
        "The state can offer free online versions, and lower insurance rates offset the cost.")]
PART = ["claim", "evidence", "reasoning", "counterclaim", "rebuttal"]
PART_E = {"claim": "The <b>claim</b> is the main position the writer argues.", "evidence": "<b>Evidence</b> is the data, facts or examples that support the claim.",
          "reasoning": "<b>Reasoning</b> (the warrant) explains how the evidence proves the claim.",
          "counterclaim": "A <b>counterclaim</b> states an opposing view.", "rebuttal": "A <b>rebuttal</b> answers the counterclaim and shows why the claim still holds."}
CLAIMQ = [("Cities should replace grass medians with native plants to save water.", "Grass needs water.", "Plants are nice.", "I like gardens."),
          ("The school should add a fifteen-minute break between first and second period.", "School starts at 8 a.m.", "Breaks are a thing.", "Some days are long."),
          ("Social media companies should verify the ages of their users.", "Many teenagers use social media.", "The internet is big.", "Phones are everywhere."),
          ("Our town should offer free public transit for students.", "The bus costs two dollars.", "Transportation matters.", "Buses are big."),
          ("Homework in middle school should be limited to one hour a night.", "Most students have homework.", "School can be hard.", "Homework exists."),
          ("Museums should be free on the first Sunday of every month.", "The museum charges admission.", "Art is interesting.", "I went to a museum once."),
          ("The state should fund school nurses in every building.", "Some schools have nurses.", "Health is important.", "Nurses wear uniforms."),
          ("Restaurants should list calorie counts on menus.", "Restaurants have menus.", "Food is good.", "Some meals are big."),
          ("The city should create a youth advisory council.", "The city has a council.", "Young people have ideas.", "Meetings happen on Tuesdays."),
          ("High schools should offer a course in media literacy.", "News is available online.", "The news is everywhere.", "People read things."),
          ("Our county should require new buildings to include solar panels.", "Solar panels make electricity.", "Energy is a topic.", "The sun is bright."),
          ("Public libraries should lend tools as well as books.", "Libraries lend books.", "Tools are useful.", "Some people own hammers."),
          ("Schools should replace one exam each year with a project.", "Exams are given in June.", "Projects are fun.", "Tests exist."),
          ("The town should lower the speed limit near schools to 15 miles per hour.", "The speed limit is 25.", "Driving is common.", "Cars can be red."),
          ("Colleges should not consider standardized test scores in admissions.", "Many students take the SAT.", "College is a big decision.", "Tests have questions."),
          ("Grocery stores should donate unsold food to food banks.", "Stores throw away food.", "Hunger is a problem.", "Food comes in boxes.")]
CLAIM_E = "A strong claim is a precise, arguable position. A fact cannot be argued, and a vague statement takes no clear position."


def u_argument(U, P):
    R = U.R

    def show(a, mark=None):
        return PAS % " ".join(("<u>%s</u>" % s) if i == mark else s for i, s in enumerate(a))

    def m_part():
        a = R.choice(ARG)
        i = R.randrange(5)
        o = R.sample([x for j, x in enumerate(PART) if j != i], 3)
        return item("What role does the underlined sentence play in this argument?<br>%s" % show(a, i), PART[i], o, PART_E[PART[i]])

    def m_find():
        a = R.choice(ARG)
        i = R.randrange(5)
        o = R.sample([x for j, x in enumerate(a) if j != i], 3)
        return item("Which sentence is the <b>%s</b>?<br>%s" % (PART[i], show(a)), a[i], o, PART_E[PART[i]])

    def m_strong():
        t = R.choice(CLAIMQ)
        return item("Which is the strongest claim for an argumentative essay?", t[0], list(t[1:]), CLAIM_E)

    def m_rebut():
        a = R.choice(ARG)
        o = [x[4] for x in R.sample([x for x in ARG if x != a], 2)]
        return item("Which sentence best rebuts this counterclaim?<br>%s" % q(a[3]), a[4], [a[0]] + o,
                    "A rebuttal answers the specific objection and shows why the claim still holds.")

    sets = U.sets([
        ("What role does the sentence play?", [(m_part, 20)]),
        ("Find the part", [(m_find, 20)]),
        ("Write a strong claim", [(m_strong, 14), (m_rebut, 6)]),
        ("Answer the counterclaim", [(m_rebut, 6), (m_part, 14)]),
        ("Mixed practice", [(m_find, 10), (m_part, 10)]),
    ])
    body = lesson(
        "<p>A strong argument has five parts:</p>"
        "<ol><li><b>Claim:</b> a precise, arguable position.</li>"
        "<li><b>Evidence:</b> data, facts or examples.</li>"
        "<li><b>Reasoning:</b> how the evidence proves the claim.</li>"
        "<li><b>Counterclaim:</b> a fair statement of the other side.</li>"
        "<li><b>Rebuttal:</b> why the claim still holds.</li></ol>"
        "<p>Addressing the counterclaim fairly makes you more credible, not less.</p>",
        [("Some parents argue that a later start makes it harder for them to get to work.", ["It states an opposing view."], "counterclaim"),
         ("More sleep improves attention, so later start times help students learn.", ["It explains why the evidence matters."], "reasoning")],
        ["Writing a fact as a claim (School starts at 8 a.m.).", "Giving evidence without explaining how it supports the claim.",
         "Stating a counterclaim and never answering it, or describing it unfairly."])
    faq = [("Why include the other side?", "Readers trust writers who address objections honestly, and a strong rebuttal makes the claim more convincing."),
           ("What makes evidence strong?", "It is relevant, specific and from a credible source."),
           ("Is reasoning the same as evidence?", "No. Evidence is the fact; reasoning explains why that fact supports your claim.")]
    return dict(code="W.11-12.1", std="Write arguments to support claims in an analysis of substantive topics or texts, using valid reasoning and relevant and sufficient evidence. Introduce precise, knowledgeable claim(s), establish the significance of the claim(s), distinguish the claim(s) from alternate or opposing claims, and develop claim(s) and counterclaims fairly and thoroughly.",
                title="Argument Structure: Claim, Evidence and Rebuttal", short="Argument structure",
                meta="Free Grades 11–12 argument writing worksheets: claim, evidence, reasoning, counterclaim and rebuttal. Identify each part and write stronger claims. 100 questions with answers (Common Core W.11-12.1).",
                kb="Claim, evidence, reasoning, rebuttal", ks="Make a precise claim, support it with evidence and reasoning, state the counterclaim fairly and answer it with a rebuttal.",
                body=body, faq=faq, sets=sets)


UNITS = [("satire-and-irony", 8, u_satire), ("advanced-rhetorical-devices", 9, u_rhetoric),
         ("narrative-point-of-view-and-unreliable-narrators", 10, u_pov), ("evaluating-sources", 11, u_sources),
         ("argument-structure", 12, u_argument)]
