# -*- coding: utf-8 -*-
"""US ELA Grade 6 – sentence variety (L.6.3a) and reading (RI.6.2, RI.6.8, RL.6.6). All passages written for this site."""
from ela_common import item, item_cs, lesson, q, cap
from ela_g6a import NONR

PAS = "<span class='pas'>%s</span>"

# ------------------------------------------------------------ combining sentences (L.6.3a)
BE = {"which": "was", "who": "is"}
PAIRS_C = [("The storm knocked out the power", "we lit candles", "so"), ("Ella studied for hours", "she still felt nervous", "but"),
           ("The trail was steep", "the view at the top was worth it", "but"), ("Our team practiced every day", "we won the championship", "so"),
           ("We could take the bus", "we could ride our bikes", "or"), ("The river flooded", "the bridge was closed", "so"),
           ("Marcus loves to draw", "his sister prefers to sing", "but"), ("The library was crowded", "we studied at home", "so"),
           ("You can join the chess club", "you can try out for the play", "or"), ("The cake looked perfect", "it tasted like salt", "but"),
           ("The wind picked up", "the sailboats raced across the lake", "and"), ("I forgot my lunch", "my friend shared hers", "but"),
           ("The museum opened early", "we arrived before the crowds", "so"), ("Dad cooked dinner", "I set the table", "and")]
SUB = [("We stayed inside", "it was raining", "because"), ("The crowd cheered", "the team ran onto the field", "when"),
       ("Lena practiced the piano", "her hands ached", "until"), ("You should wear a helmet", "you ride your bike", "whenever"),
       ("The plants grew tall", "we watered them every day", "because"), ("Sam was tired", "he finished his project", "although"),
       ("We will start the game", "everyone arrives", "after"), ("The dog barked", "the doorbell rang", "when"),
       ("The road was icy", "the buses ran on time", "although"), ("Mia read a book", "she waited for the bus", "while")]


def u_combining(U, P):
    R = U.R

    def m_app():
        a, b, c = R.choice(NONR)
        if b.startswith(("which", "who")):
            w, rest = b.split(" ", 1)
            s1 = "%s %s." % (a, rest if not rest.startswith(("is ", "was ")) else rest)
            s1 = "%s %s." % (a, b.replace("which ", "").replace("who ", ""))
        else:
            s1 = "%s is %s." % (a, b)
        s2 = "%s %s." % (cap(a), c)
        good = "%s, %s, %s." % (a, b, c)
        wr = ["%s is %s, %s %s." % (a, b.replace("which ", "").replace("who ", ""), a.lower() if not a[0].isupper() or a.split()[0] in ("The", "Our", "My") else a, c),
              "%s %s, %s." % (a, b, c), "%s, %s %s." % (a, c, b)]
        return item("Which sentence best combines these two sentences?<br>%s" % q(s1 + " " + s2), good, wr,
                    "Turn one sentence into extra information and set it off with commas: <i>%s</i>" % good)

    def m_comp():
        a, b, c = R.choice(PAIRS_C)
        good = "%s, %s %s." % (a, c, b)
        others = [x for x in ("and", "but", "so", "or") if x != c]
        wr = ["%s, %s." % (a, b), "%s %s %s." % (a, c, b) if c != "and" else "%s, %s %s." % (a, others[0], b), "%s, %s %s." % (a, R.choice(others[1:]), b)]
        if len(set(wr + [good])) < 4:
            return None
        return item("Which sentence correctly combines the ideas?<br>%s" % q("%s. %s." % (a, cap(b))), good, wr,
                    "Join two complete sentences with a comma and a conjunction that fits the meaning (<b>%s</b>)." % c)

    def m_sub():
        a, b, c = R.choice(SUB)
        good = "%s %s %s." % (a, c, b)
        good2 = "%s %s, %s." % (cap(c), b, a[0].lower() + a[1:] if not a.split()[0] in ("Sam", "Mia", "Lena") else a)
        wr = ["%s, %s." % (a, b), "%s. %s %s." % (a, cap(c), b), "%s, %s, %s." % (a, c, b)]
        return item("Which sentence correctly combines the ideas?<br>%s" % q("%s. %s." % (a, cap(b))), R.choice([good, good2]), wr,
                    "<b>%s</b> shows how the ideas connect. The other choices are a comma splice, a fragment, or have extra commas." % c)

    def m_type():
        k = R.randint(0, 2)
        if k == 0:
            a, b, c = R.choice(PAIRS_C)
            s_, ans = "%s, %s %s." % (a, c, b), "compound"
        elif k == 1:
            a, b, c = R.choice(SUB)
            s_, ans = "%s %s %s." % (a, c, b), "complex"
        else:
            a, b, c = R.choice(NONR)
            s_, ans = "%s %s." % (a, c), "simple"
        return item("What kind of sentence is this?<br>%s" % q(s_), ans, [x for x in ("simple", "compound", "complex", "fragment") if x != ans],
                    {"simple": "It has one independent clause.", "compound": "It joins two independent clauses with a comma and a conjunction.",
                     "complex": "It has an independent clause and a dependent clause that starts with a word like because or when."}[ans])

    def m_fix():
        a, b, c = R.choice(PAIRS_C + SUB)
        bad = "%s, %s." % (a, b)
        good = "%s, %s %s." % (a, c, b) if (a, b, c) in PAIRS_C else "%s %s %s." % (a, c, b)
        wr = [bad, "%s %s." % (a, b), "%s, %s, %s." % (a, c, b)]
        return item("This is a run-on (comma splice). Which is the best fix?<br>%s" % q(bad), good, wr, "Add a joining word that fits the meaning: <b>%s</b>." % c)

    sets = U.sets([
        ("Simple, compound or complex?", [(m_type, 20)]),
        ("Join with a conjunction", [(m_comp, 14), (m_fix, 6)]),
        ("Join with because, when, although", [(m_sub, 20)]),
        ("Combine with extra information", [(m_app, 20)]),
        ("Mixed practice", [(m_fix, 8), (m_type, 6), (m_app, 6)]),
    ])
    body = lesson(
        "<p>Good writers <b>vary their sentences</b> so the writing flows. Here are ways to combine short sentences:</p>"
        "<ul><li><b>Compound</b>: comma + and, but, or, so. <i>The river flooded, so the bridge was closed.</i></li>"
        "<li><b>Complex</b>: because, when, although, until, while. <i>We stayed inside because it was raining.</i></li>"
        "<li><b>Extra information</b> (appositive): <i>Jupiter, the largest planet, has dozens of moons.</i></li></ul>",
        [("Jupiter is the largest planet. Jupiter has dozens of moons.", ["Make the first sentence extra information."], "Jupiter, the largest planet, has dozens of moons."),
         ("Sam was tired. He finished his project.", ["The ideas contrast.", "Use although."], "Sam was tired although he finished his project → Although Sam was tired, he finished his project.")],
        ["Joining sentences with only a comma (a comma splice).", "Choosing a conjunction that does not fit: so instead of but.",
         "Forgetting the comma after an opening clause: Because it rained we stayed inside."])
    faq = [("Why combine sentences?", "Too many short sentences sound choppy. Combining them shows how ideas connect."),
           ("What is a comma splice?", "Two complete sentences joined with only a comma. Add a conjunction or use a period."),
           ("What is the difference between compound and complex sentences?", "A compound sentence joins two independent clauses. A complex sentence has a dependent clause.")]
    return dict(code="L.6.3a", std="Vary sentence patterns for meaning, reader/listener interest, and style.", title="Combining Sentences", short="Combining sentences",
                meta="Free Grade 6 sentence combining worksheets: compound and complex sentences, appositives and fixing comma splices. 100 questions with answers (Common Core L.6.3a).",
                kb="Short, choppy sentences → one smooth sentence", ks="Combine sentences with conjunctions, words like because and although, or extra information.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ central idea (RI.6.2)
CENT = [
    ("Honeybees and Our Food", "Honeybees are important because they help grow much of the food we eat.",
     ["As bees collect nectar, they carry pollen from flower to flower.", "This pollen helps plants make fruits and seeds.", "Crops like apples, almonds and blueberries depend on bees.",
      "Some farmers rent hives to pollinate their orchards.", "Without bees, many foods would become rare and expensive."]),
    ("Sleep and the Brain", "Getting enough sleep helps the brain learn and stay healthy.",
     ["While you sleep, your brain sorts and stores what you learned that day.", "Students who sleep well remember facts better on tests.", "Sleep also helps the brain clear away waste.",
      "Without enough sleep, people have trouble paying attention.", "Doctors say most sixth graders need nine to twelve hours of sleep."]),
    ("The Great Wall of China", "The Great Wall of China was built over many centuries to protect the country from invaders.",
     ["Different rulers added sections over about two thousand years.", "Soldiers watched for enemies from towers along the wall.", "Fires on the towers sent warnings across long distances.",
      "Workers used stone, brick and packed earth.", "The wall stretches across mountains, deserts and grasslands."]),
    ("Recycling Plastic", "Recycling plastic saves resources, but it only works when people sort it correctly.",
     ["Recycled plastic can be turned into new bottles, benches and clothing.", "Making new plastic uses oil, so recycling saves resources.", "Dirty or mixed plastic often cannot be recycled.",
      "One greasy pizza box can spoil a whole load of paper.", "Cities post guides so people know what goes in the bin."]),
    ("Volcanoes Build Land", "Volcanoes can create new land as well as destroy it.",
     ["The Hawaiian Islands were formed by volcanoes on the ocean floor.", "Lava cools and hardens into new rock.", "Over time, the rock breaks down into rich soil.",
      "Farmers near volcanoes often grow healthy crops.", "Iceland grows a little larger with each eruption."]),
    ("Service Dogs", "Service dogs are trained to help people with disabilities live more independently.",
     ["Guide dogs lead people who are blind around obstacles.", "Some dogs can sense when a person’s blood sugar is low.", "Training a service dog can take two years.",
      "These dogs learn to stay calm in busy places.", "Laws allow service dogs to enter stores and restaurants."]),
    ("Coral Reefs in Danger", "Coral reefs are in danger because ocean water is getting warmer.",
     ["When water gets too warm, corals lose the algae that feed them.", "The corals turn white, which is called bleaching.", "Bleached corals can starve and die.",
      "Reefs give homes to about a quarter of all ocean fish.", "Scientists are growing new corals in labs to replant reefs."]),
    ("The Printing Press", "The printing press changed the world by making books cheap and common.",
     ["Before printing, books were copied by hand.", "Johannes Gutenberg built his press in Germany around 1440.", "Soon, thousands of copies could be made quickly.",
      "More people learned to read as books became cheaper.", "Ideas spread faster than ever before."]),
    ("Why Leaves Change Color", "Leaves change color in the fall because trees stop making green chlorophyll.",
     ["Chlorophyll helps leaves use sunlight to make food.", "As days get shorter, trees make less chlorophyll.", "Yellow and orange colors, hidden all summer, start to show.",
      "Some trees make red colors in the fall.", "Soon the leaves dry out and drop to the ground."]),
    ("Libraries Today", "Modern libraries offer much more than books.",
     ["Many libraries lend laptops and internet hotspots.", "Some have 3-D printers and recording studios.", "Libraries run homework clubs and coding classes.",
      "People can borrow tools, games and even seeds.", "Librarians help people find jobs and fill out forms."]),
    ("The Water We Drink", "Cities work hard to make tap water safe to drink.",
     ["Water is pumped from rivers, lakes or underground.", "It passes through filters that remove dirt.", "Chemicals are added to kill germs.",
      "Workers test the water many times a day.", "Clean water then travels through pipes to homes."]),
    ("Monarch Migration", "Monarch butterflies make one of the longest journeys of any insect.",
     ["Each fall, millions of monarchs fly from Canada and the United States to Mexico.", "Some travel nearly three thousand miles.", "They rest in the same forests every winter.",
      "No single butterfly makes the whole round trip.", "Scientists think monarchs use the sun to find their way."]),
    ("Exercise and Mood", "Regular exercise can improve your mood as well as your body.",
     ["Exercise releases chemicals that make people feel happier.", "A short walk can lower stress.", "Team sports help people make friends.",
      "Active students often sleep better.", "Even dancing in your room counts as exercise."]),
    ("Desert Survival", "Desert animals have special ways to survive with little water.",
     ["Camels can go days without drinking.", "Kangaroo rats get water from the seeds they eat.", "Many desert animals stay underground during the hot day.",
      "Fennec foxes lose heat through their huge ears.", "Some lizards can store water in their bodies."]),
]


def u_central(U, P):
    R = U.R

    def m_central():
        t = R.choice(CENT)
        ds = R.sample(t[2], 4)
        o = R.sample([x for x in CENT if x != t], 2)
        return item("What is the <b>central idea</b> of this passage?<br>" + PAS % " ".join(ds), t[1], [R.choice(ds)] + [x[1] for x in o],
                    "Every sentence supports this idea: %s The other choices are one detail or a different topic." % t[1])

    def m_detail():
        t = R.choice(CENT)
        d = R.choice(t[2])
        return item("Which detail best supports this central idea?<br>%s" % q(t[1]), d, [R.choice(x[2]) for x in R.sample([x for x in CENT if x != t], 3)],
                    "<i>%s</i> gives evidence for the central idea." % d)

    def m_odd():
        t = R.choice(CENT)
        intr = R.choice(R.choice([x for x in CENT if x != t])[2])
        ds = R.sample(t[2], 3)
        allp = ds[:]
        allp.insert(R.randint(0, 3), intr)
        return item("Which sentence does <b>not</b> support the central idea?<br>" + PAS % (t[1] + " " + " ".join(allp)), intr, ds,
                    "The passage is about this: %s <i>%s</i> belongs to a different topic." % (t[1], intr))

    def m_title():
        t = R.choice(CENT)
        ds = R.sample(t[2], 4)
        return item("Which is the best title for this passage?<br>" + PAS % " ".join(ds), t[0], [x[0] for x in R.sample([x for x in CENT if x != t], 3)],
                    "The central idea is: %s" % t[1])

    def m_summary():
        t = R.choice(CENT)
        ds = R.sample(t[2], 4)
        good = "%s For example, %s" % (t[1], ds[0][0].lower() + ds[0][1:])
        o = R.choice([x for x in CENT if x != t])
        od = R.choice(o[2])
        wr = ["I think %s" % (t[1][0].lower() + t[1][1:]), " ".join(ds[2:4]), "%s For example, %s" % (o[1], od[0].lower() + od[1:])]
        return item("Which is the best <b>objective summary</b> of this passage?<br>" + PAS % (t[1] + " " + " ".join(ds)), good, wr,
                    "A good summary states the central idea and a key detail without giving an opinion.")

    sets = U.sets([
        ("Find the central idea", [(m_central, 20)]),
        ("Supporting details", [(m_detail, 20)]),
        ("Best title", [(m_title, 20)]),
        ("Which sentence does not belong?", [(m_odd, 20)]),
        ("Objective summary", [(m_summary, 14), (m_central, 6)]),
    ])
    body = lesson(
        "<p>The <b>central idea</b> is the most important point the author wants you to understand. <b>Supporting details</b> are the facts and examples that prove it.</p>"
        "<p>To find it, ask: <i>What do all the details have in common? What point do they make together?</i></p>"
        "<p>An <b>objective summary</b> states the central idea and key details in your own words, <b>without your opinion</b>.</p>",
        [("Bees carry pollen. Pollen helps plants make fruit. Apples depend on bees.", ["Each detail shows how bees help food grow."], "Honeybees help grow much of the food we eat."),
         ("Which is not objective: “I think bees are amazing.”", ["I think gives an opinion."], "It is not objective.")],
        ["Choosing an interesting detail instead of the central idea.", "Putting your own opinion in a summary.", "Choosing a topic (bees) instead of an idea about the topic."])
    faq = [("What is the difference between a topic and a central idea?", "A topic is a word or phrase (bees). A central idea is a full statement about it (Bees help grow our food)."),
           ("Where is the central idea?", "It is often near the beginning or end, but sometimes you must figure it out from the details."),
           ("What makes a summary objective?", "It sticks to the facts in the text and leaves out your opinions and feelings.")]
    return dict(code="RI.6.2", std="Determine a central idea of a text and how it is conveyed through particular details; provide a summary of the text distinct from personal opinions or judgments.",
                title="Central Idea and Summary", short="Central idea",
                meta="Free Grade 6 central idea worksheets: read nonfiction passages, find the central idea and supporting details, and choose an objective summary. 100 questions with answers (Common Core RI.6.2).",
                kb="What point do all the details make?", ks="The central idea is the main point. Details support it. A summary leaves out opinions.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ claims and evidence (RI.6.8)
# (claim, [supporting evidence], [irrelevant or weak], counterclaim)
CLAIMS = [
    ("Schools should start later in the morning.", ["Studies show teenagers learn better after more sleep.", "Schools that start later report fewer students arriving late.",
      "Doctors recommend that middle schools start at 8:30 or later."], ["My cousin’s school has a blue logo.", "Many students like pizza for lunch."],
     "Some parents say a later start makes it harder to get to work on time."),
    ("Every student should learn to swim.", ["Drowning is a leading cause of accidental death for children.", "Swimming lessons lower the risk of drowning.",
      "Swimming is exercise that is easy on the joints."], ["The ocean is very large.", "Some pools are shaped like rectangles."],
     "Some people argue that lessons cost too much for families."),
    ("Our town should build a skate park.", ["Teens now skate in parking lots, where cars are dangerous.", "A nearby town saw less litter and graffiti after building one.",
      "Skating helps young people stay active."], ["Skateboards were invented in California.", "I have a red helmet."],
     "Some neighbors worry that a skate park will be noisy."),
    ("Students should have less homework.", ["Too much homework can cause stress and lost sleep.", "Researchers found little benefit from long homework in middle school.",
      "Free time lets students play sports, read and help at home."], ["Pencils were once made with real lead.", "Our math teacher is very tall."],
     "Others believe homework teaches responsibility."),
    ("Zoos help protect endangered animals.", ["Zoos breed animals like the California condor and return them to the wild.", "Zoo scientists study animal health and diets.",
      "Visitors learn about threats to wildlife."], ["Some zoos sell cotton candy.", "Lions sleep a lot."],
     "Critics say animals belong in the wild, not in cages."),
    ("Cities should plant more trees.", ["Trees cool streets by several degrees on hot days.", "Trees clean pollution from the air.", "Shady streets make walking more pleasant."],
     ["Pine needles are pointy.", "My favorite tree is a maple."], "Some people complain that leaves clog the gutters."),
    ("Schools should serve breakfast to every student.", ["Students who eat breakfast pay better attention in class.", "Hungry students visit the nurse more often.",
      "Free breakfast helps families who are short on money."], ["Cereal comes in many shapes.", "The cafeteria has twelve tables."],
     "Some say breakfast is the family’s job, not the school’s."),
    ("Video games can be good for learning.", ["Some games teach coding and problem solving.", "Studies show certain games improve reaction time.",
      "Games about history make facts easier to remember."], ["The first video game was made decades ago.", "My brother has a red controller."],
     "Others warn that too much gaming takes time away from sleep and homework."),
    ("Kids should help with chores at home.", ["Chores teach skills like cooking and budgeting.", "Sharing work helps busy families.", "Children who do chores often feel more responsible."],
     ["Brooms come in many colors.", "Our kitchen has a window."], "Some think kids already have enough to do with school."),
    ("Plastic straws should be banned.", ["Millions of straws end up in the ocean each year.", "Sea turtles and birds can swallow plastic.", "Paper and metal straws can replace plastic ones."],
     ["Straws are fun to blow bubbles with.", "Milkshakes are thick."], "People with some disabilities need bendable plastic straws."),
    ("Every school should have a garden.", ["Gardens teach science through hands-on work.", "Students who grow vegetables are more likely to eat them.",
      "Gardens give students a calm place outdoors."], ["Tomatoes are red.", "Our principal likes music."], "Some schools say they do not have enough space."),
    ("Phones should be put away during class.", ["Notifications distract students from lessons.", "Test scores rose in schools that limited phones.",
      "Without phones, students talk more with each other."], ["Phones come in many colors.", "My phone has a cracked screen."],
     "Some students need phones to reach their families in emergencies.")]


def u_claims(U, P):
    R = U.R

    def para(c):
        ev = R.sample(c[1], 2)
        return " ".join([c[0]] + ev) if R.random() < 0.5 else " ".join(ev + [c[0]])

    def m_claim():
        c = R.choice(CLAIMS)
        wr = R.sample(c[1], 2) + [c[3]]
        return item("What is the author’s <b>claim</b>?<br>" + PAS % (" ".join(R.sample(c[1], 3)) + " " + c[0]), c[0], wr,
                    "The claim is the main argument the author wants you to agree with. The other sentences are evidence or the other side.")

    def m_support():
        c = R.choice(CLAIMS)
        e = R.choice(c[1])
        wr = R.sample(c[2], 2) + [c[3]]
        return item("Which sentence best <b>supports</b> this claim?<br>%s" % q(c[0]), e, wr, "<i>%s</i> is relevant evidence that helps prove the claim." % e)

    def m_irr():
        c = R.choice(CLAIMS)
        bad = R.choice(c[2])
        return item("Which sentence is <b>not relevant</b> evidence for this claim?<br>%s" % q(c[0]), bad, R.sample(c[1], 3),
                    "<i>%s</i> may be true, but it does not help prove the claim." % bad)

    def m_counter():
        c = R.choice(CLAIMS)
        wr = R.sample(c[1], 2) + [c[0]]
        return item("Which sentence is a <b>counterclaim</b> (the other side)?<br>" + PAS % (c[0] + " " + " ".join(c[1]) + " " + c[3]), c[3], wr,
                    "A counterclaim gives an opposing view: <i>%s</i>" % c[3])

    def m_fact():
        c = R.choice(CLAIMS)
        k = R.randint(0, 1)
        if k == 0:
            s_ = R.choice([x for x in c[1] if any(w in x for w in ("Studies", "study", "report", "Researchers", "Millions", "rose", "Doctors", "lower", "found", "show"))] or c[1])
            ans = "a fact or evidence that can be checked"
        else:
            s_ = c[0]
            ans = "a claim (an opinion the author argues for)"
        return item("Is this sentence a claim or evidence?<br>%s" % q(s_), ans,
                    [x for x in ("a fact or evidence that can be checked", "a claim (an opinion the author argues for)") if x != ans] + ["a question", "a counterclaim"],
                    "Claims use words like should. Evidence gives facts, data or examples.")

    sets = U.sets([
        ("Find the claim", [(m_claim, 20)]),
        ("Relevant evidence", [(m_support, 20)]),
        ("Not relevant", [(m_irr, 20)]),
        ("Counterclaims", [(m_counter, 12), (m_fact, 8)]),
        ("Claim or evidence?", [(m_fact, 12), (m_support, 8)]),
    ])
    body = lesson(
        "<p>In an argument, the author makes a <b>claim</b>: a statement the author wants you to agree with, often using <i>should</i>.</p>"
        "<ul><li><b>Evidence</b> (reasons, facts, data, examples) supports the claim.</li><li><b>Relevant</b> evidence is connected to the claim; irrelevant evidence is not.</li>"
        "<li>A <b>counterclaim</b> is the other side. Strong writers answer it.</li></ul>",
        [("Cities should plant more trees. Trees cool streets on hot days.", ["The first sentence uses should.", "The second gives a reason."], "claim: Cities should plant more trees."),
         ("Which is irrelevant to “Cities should plant more trees”? Pine needles are pointy.", ["True, but it does not support planting trees."], "Pine needles are pointy.")],
        ["Mistaking a detail or a counterclaim for the claim.", "Thinking any true fact is good evidence. It must be connected to the claim."])
    faq = [("What is a claim?", "The main argument or position an author wants readers to accept."),
           ("What makes evidence relevant?", "It is directly connected to the claim and helps prove it."),
           ("What is a counterclaim?", "An opposing argument. Good writers mention it and explain why their claim is still stronger.")]
    return dict(code="RI.6.8", std="Trace and evaluate the argument and specific claims in a text, distinguishing claims that are supported by reasons and evidence from claims that are not.",
                title="Claims and Evidence", short="Claims and evidence",
                meta="Free Grade 6 argument worksheets: find the claim, relevant and irrelevant evidence, and counterclaims. 100 questions with answers (Common Core RI.6.8).",
                kb="Claim + relevant evidence", ks="A claim is the author’s argument. Relevant evidence proves it. A counterclaim is the other side.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ narrator and point of view (RL.6.6)
# (text, pov, narrator, attitude, [wrong attitudes])
POV = [
    ("I clutched my ticket and stared at the giant roller coaster. My stomach flipped. Everyone else was laughing, but I wanted to run home.", "first person", "a kid at an amusement park", "nervous", ["bored", "proud", "angry"]),
    ("Maya opened the letter slowly. She read it twice, then jumped so high she hit the lamp. She had made the team!", "third person", "an outside narrator", "thrilled", ["worried", "sad", "jealous"]),
    ("My little brother broke my model rocket. Again. I counted to ten, but my face stayed hot the whole time.", "first person", "an older sibling", "angry", ["calm", "thankful", "sleepy"]),
    ("Leo thought the new kid looked unfriendly. What Leo did not know was that the new kid was just as scared as he was.", "third person", "an outside narrator", "worried", ["excited", "angry", "silly"]),
    ("We hiked for six hours to reach the lake. When we finally saw it shining below us, I forgot all about my blisters.", "first person", "a hiker", "amazed", ["bored", "angry", "jealous"]),
    ("The old man fed the pigeons every morning. He never spoke to anyone, but he smiled each time a bird landed on his shoe.", "third person", "an outside narrator", "content", ["furious", "nervous", "jealous"]),
    ("I practiced my speech fifty times. When I stood up, the words came out clear and strong. Mrs. Lopez even clapped first.", "first person", "a student", "proud", ["ashamed", "bored", "confused"]),
    ("Nora wanted the last cookie, but she gave it to her sister. Her sister’s grin made the empty plate worth it.", "third person", "an outside narrator", "generous", ["selfish", "angry", "scared"]),
    ("I have never trusted cats. This one stared at me from the fence as if it knew every secret I had.", "first person", "someone who dislikes cats", "suspicious", ["loving", "sleepy", "proud"]),
    ("Sam’s phone buzzed for the tenth time. He rolled his eyes and turned it face down. He was trying to finish his book.", "third person", "an outside narrator", "annoyed", ["delighted", "scared", "lonely"]),
    ("My grandmother’s kitchen always smells like cinnamon. When I walk in, I feel safe, like nothing bad could ever happen.", "first person", "a grandchild", "comforted", ["afraid", "angry", "bored"]),
    ("The crowd went silent as Ava stepped up to the line. Every eye was on her. Her hands shook, but she took a deep breath.", "third person", "an outside narrator", "nervous but brave", ["bored", "lazy", "careless"]),
    ("I lost the spelling bee on the word “necessary.” Two s’s, one c. I will never forget it now.", "first person", "a speller", "disappointed", ["thrilled", "jealous", "relaxed"]),
    ("The puppy had been at the shelter for months. When the family knelt down, he wagged his whole body.", "third person", "an outside narrator", "hopeful", ["angry", "bored", "scared"]),
    ("Everyone says I am too quiet. But I notice things. I noticed that Jada sat alone at lunch, so I sat with her.", "first person", "a quiet student", "thoughtful", ["careless", "rude", "silly"]),
    ("Marcus finished the race last. He crossed the line with his arms raised anyway. He had never run that far before.", "third person", "an outside narrator", "proud", ["ashamed", "angry", "bored"]),
    ("I waited by the window all afternoon. The mail truck came and went. No letter again.", "first person", "someone waiting for a letter", "disappointed", ["excited", "angry", "proud"]),
    ("The storm rattled the windows. Lily pulled her blanket over her head, but her little brother pressed his face to the glass, grinning.", "third person", "an outside narrator", "scared", ["bored", "proud", "jealous"]),
    ("I finally beat my dad at chess. He shook my hand like I was a grown-up, and I could not stop smiling all through dinner.", "first person", "a chess player", "proud", ["ashamed", "scared", "bored"]),
    ("I knew I should not have peeked at the present. Now Mom keeps asking why I do not look surprised, and my cheeks burn every time.", "first person", "a child who peeked at a gift", "guilty", ["proud", "relaxed", "thrilled"]),
    ("When the bus pulled away without me, I just stood there with my mouth open. Then I started the long walk home.", "first person", "a student who missed the bus", "frustrated", ["delighted", "proud", "calm"]),
    ("Ethan checked the clock for the third time. The guests were late, and the pizza was getting cold. He paced by the door.", "third person", "an outside narrator", "impatient", ["relaxed", "sleepy", "proud"]),
    ("Grace held the baby bird in her palms. She did not dare move. Its tiny heart beat fast against her fingers.", "third person", "an outside narrator", "gentle and careful", ["careless", "angry", "bored"]),
    ("The new student, Ravi, smiled at everyone, but no one smiled back. He ate lunch alone and looked at his tray the whole time.", "third person", "an outside narrator", "lonely", ["popular", "angry", "excited"]),
]
POVS = ["first person", "third person", "second person", "no narrator"]


def u_pov(U, P):
    R = U.R

    def m_pov():
        t = R.choice(POV)
        return item("From what point of view is this passage told?<br>" + PAS % t[0], t[1], [x for x in POVS if x != t[1]],
                    "First person uses I and we; the narrator is in the story. Third person uses he, she and they; the narrator is outside the story.")

    def m_clue():
        t = R.choice(POV)
        ans = "the narrator uses I and my" if t[1] == "first person" else "the narrator uses he, she and the characters’ names"
        return item("What clue shows the point of view?<br>" + PAS % t[0], ans,
                    [x for x in ("the narrator uses I and my", "the narrator uses he, she and the characters’ names") if x != ans] + ["the passage is short", "there is a title"],
                    "Look at the pronouns the narrator uses.")

    def m_feel():
        t = R.choice(POV)
        return item("How does the main character feel?<br>" + PAS % t[0], t[3], t[4], "The details show that the character feels <b>%s</b>." % t[3])

    def m_who():
        t = R.choice(POV)
        wr = R.sample(sorted({x[2] for x in POV if x[2] != t[2]}), 3)
        return item("Who is telling this story?<br>" + PAS % t[0], t[2], wr,
                    "In first person, a character tells the story. In third person, an outside narrator tells it.")

    def m_change():
        t = R.choice(POV)
        if t[1] != "first person":
            return None
        ans = "Readers would learn less about the narrator’s private thoughts and feelings."
        wr = ["Nothing would change.", "The events would have to happen in a different order.", "The story would need a new title."]
        return item("This passage is in first person. What would most likely change if it were told in third person?<br>" + PAS % t[0], ans, wr,
                    "A first-person narrator shares private thoughts directly. An outside narrator may not.")

    sets = U.sets([
        ("First or third person?", [(m_pov, 20)]),
        ("Point-of-view clues", [(m_clue, 20)]),
        ("Who is the narrator?", [(m_who, 20)]),
        ("The character’s feelings", [(m_feel, 20)]),
        ("How point of view shapes a story", [(m_change, 10), (m_pov, 4), (m_who, 3), (m_feel, 3)]),
    ])
    body = lesson(
        "<p><b>Point of view</b> is who tells the story.</p>"
        "<ul><li><b>First person</b>: a character tells it, using <i>I, me, my, we</i>. We learn the narrator’s private thoughts.</li>"
        "<li><b>Third person</b>: an outside narrator tells it, using <i>he, she, they</i> and names.</li></ul>"
        "<p>Authors show a narrator’s feelings through details: what the narrator notices, says and does.</p>",
        [("I clutched my ticket. My stomach flipped.", ["I and my → first person.", "A flipping stomach shows nerves."], "first person, nervous"),
         ("Maya jumped so high she hit the lamp.", ["Maya, she → third person.", "Jumping shows joy."], "third person, thrilled")],
        ["Calling a story first person because a character says I inside quotation marks.", "Guessing a feeling without using details from the text."])
    faq = [("What is first-person point of view?", "The narrator is a character who uses I and we."),
           ("What is third-person point of view?", "An outside narrator tells the story using he, she, they and names."),
           ("Why does point of view matter?", "It controls what readers know. A first-person narrator shares private thoughts but may not know what others think.")]
    return dict(code="RL.6.6", std="Explain how an author develops the point of view of the narrator or speaker in a text.", title="Narrator and Point of View", short="Narrator’s point of view",
                meta="Free Grade 6 point of view worksheets: first and third person, who the narrator is, and how the narrator feels. 100 questions with answers (Common Core RL.6.6).",
                kb="I and my → first person", ks="First person: a character tells the story. Third person: an outside narrator tells it.",
                body=body, faq=faq, sets=sets)


UNITS = [("combining-sentences", 9, u_combining), ("central-idea", 10, u_central), ("claims-and-evidence", 11, u_claims),
         ("narrators-point-of-view", 12, u_pov)]
