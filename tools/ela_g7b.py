# -*- coding: utf-8 -*-
"""US ELA Grade 7 – reading units (RL.7.2, RL.7.4, RI.7.6, RI.7.8). All passages and poems written for this site."""
from ela_common import item, lesson, q

PAS = "<span class='pas'>%s</span>"

# ------------------------------------------------------------ theme (RL.7.2)
# (title, theme, topic word, passage sentences, key details [indexes], how the main character changes)
STORY = [
    ("The Science Fair", "Honesty matters more than winning.", "science fairs",
     ["Jada’s volcano would not erupt the night before the science fair.", "Her friend offered to let her copy his finished project.",
      "Jada said no and stayed up writing down what had gone wrong.", "The next day she explained her failed experiment to the judges.",
      "She did not win, but the judges praised her careful notes, and Jada felt proud."], [2, 4],
     "She goes from panicking about failing to feeling proud of her honest work."),
    ("The New Kid", "Small acts of kindness can change someone’s day.", "moving to a new school",
     ["Omar ate lunch alone for his first week at Riverside Middle School.", "On Friday, a girl named Tess slid her tray next to his.",
      "She asked about the soccer patch on his backpack.", "By Monday, three more students had joined their table.",
      "Omar walked into school smiling for the first time."], [1, 4], "He goes from lonely and quiet to happy and included."),
    ("The Broken Kite", "Patience and practice lead to success.", "kites",
     ["Eli’s homemade kite crashed into the sand again and again.", "His grandfather showed him how to adjust the tail.",
      "Eli tried for three windy afternoons, changing one thing at a time.", "On the fourth day, the kite climbed high above the dunes.",
      "Eli laughed as the string tugged in his hands."], [2, 3], "He goes from frustrated to joyful and proud."),
    ("The Lost Puppy", "Doing the right thing can be hard but rewarding.", "puppies",
     ["Nina found a muddy puppy wearing a collar with a phone number.", "She wanted to keep him more than anything.",
      "Still, she called the number and waited on the porch.", "An elderly man arrived and hugged the puppy, crying with relief.",
      "He thanked Nina, and she felt warm inside even as she waved goodbye."], [2, 4], "She goes from wanting to keep the puppy to feeling good about returning him."),
    ("The Group Project", "Teamwork works best when everyone’s ideas are heard.", "school projects",
     ["Marco wanted to make every decision for the group’s bridge model.", "His teammates grew quiet and stopped offering ideas.",
      "When the model collapsed, Marco finally asked the others what they thought.", "Lena suggested triangles, and Ben found stronger glue.",
      "Their new bridge held twice as much weight as any other team’s."], [2, 4], "He goes from bossy to a good listener."),
    ("The Talent Show", "Facing your fears helps you grow.", "talent shows",
     ["Priya’s hands shook as she waited backstage with her violin.", "She thought about running out the side door.",
      "Instead, she took a deep breath and walked into the lights.", "Her first notes wobbled, but then the music carried her.",
      "Afterward, Priya signed up for the spring concert."], [2, 4], "She goes from terrified to confident enough to perform again."),
    ("The Garden", "Hard work pays off over time.", "gardens",
     ["In April, the empty lot behind the apartments was full of weeds and trash.", "Carlos and his neighbors pulled weeds every Saturday morning.",
      "They hauled away bags of trash and planted tomato seeds.", "Some weeks nothing seemed to grow.",
      "By August, the lot was bursting with vegetables to share."], [1, 4], "Carlos goes from doubtful to proud of what the neighbors built."),
    ("Grandma’s Recipe", "Family traditions connect generations.", "cooking",
     ["Every winter, Grandma Rosa made tamales with the whole family.", "This year, her hands were too stiff to spread the dough.",
      "So she sat at the table and told Mia exactly what to do.", "Mia’s first tamales were lumpy, but Grandma laughed and clapped.",
      "Mia realized she would someday teach the recipe to her own children."], [2, 4], "Mia goes from helper to the one who carries on the tradition."),
    ("The Bet", "Bragging can lead to embarrassment.", "races",
     ["Tyler bragged that he could beat anyone in the class in a race.", "He bet his lunch dessert that no one would even come close.",
      "Quiet Hana accepted the bet.", "Tyler started too fast and ran out of breath halfway.",
      "Hana passed him easily, and Tyler handed over his pudding with red cheeks."], [0, 4], "He goes from boastful to embarrassed and humble."),
    ("The Storm", "People are stronger when they help each other.", "storms",
     ["A storm knocked out power on Maple Street for three days.", "The Nguyens had a grill, so they cooked for everyone.",
      "Mr. Shaw shared his generator to keep medicine cold.", "Kids carried water to older neighbors.",
      "When the lights came back, the street threw a party to celebrate together."], [1, 4], "The neighbors go from strangers to friends."),
    ("The Phone", "Real friendships need real attention.", "phones",
     ["Zoe checked her phone all through her best friend’s birthday dinner.", "Kim stopped telling stories and stared at her plate.",
      "On the way home, Zoe saw a photo of Kim’s sad face.", "The next day, Zoe left her phone in her locker and asked Kim to lunch.",
      "They talked for an hour and laughed like old times."], [2, 3], "Zoe goes from distracted to attentive."),
    ("The Chess Match", "Losing can teach more than winning.", "chess",
     ["Ravi had never lost a chess match at the club.", "Then a fifth grader beat him in twelve moves.",
      "Ravi wanted to quit, but he replayed the game at home instead.", "He found the mistake that had cost him the match.",
      "At the next meeting, he asked the fifth grader to teach him that opening."], [2, 4], "He goes from proud and upset to curious and willing to learn."),
    ("The Fence", "Forgiveness can repair a broken friendship.", "neighbors",
     ["Sam’s baseball crashed through Mrs. Ortiz’s window.", "He hid behind the fence and said nothing for two days.",
      "Finally, he knocked on her door and admitted what he had done.", "Mrs. Ortiz thanked him for his honesty and asked him to help fix it.",
      "Now Sam helps her water the garden every week."], [2, 3], "He goes from hiding to taking responsibility."),
    ("The Map", "Curiosity leads to discovery.", "maps",
     ["Leah found a hand-drawn map in a library book.", "It showed a path from the school to an X near the creek.",
      "She followed the path with her brother on Saturday.", "At the X, they found an old stone marker from the town’s founding.",
      "The local museum later thanked them for their discovery."], [2, 3], "She goes from bored to excited about history.")]
THEME_E = "A <b>theme</b> is a life lesson or message about people, written as a full sentence. A topic is only one word or phrase."


def u_theme(U, P):
    R = U.R

    def passage(t, k=5):
        drop = R.choice([None] + [i for i in (1, 2, 3) if i not in t[4]])
        return PAS % " ".join(x for i, x in enumerate(t[3]) if i != drop)

    def m_theme():
        t = R.choice(STORY)
        o = R.sample([x for x in STORY if x != t], 2)
        return item("Which statement best expresses the <b>theme</b> of this story?<br>" + passage(t), t[1], [o[0][1], o[1][1], t[2].capitalize() + "."],
                    "%s The events show that %s" % (THEME_E, t[1][0].lower() + t[1][1:]))

    def m_detail():
        t = R.choice(STORY)
        good = t[3][R.choice(t[4])]
        o = R.sample([x for x in STORY if x != t], 3)
        return item("Which detail from a story best develops this theme?<br>%s" % q(t[1]), good, [R.choice(x[3]) for x in o],
                    "This detail shows the lesson happening in the story “%s.”" % t[0])

    def m_topic():
        t = R.choice(STORY)
        o = R.sample([x for x in STORY if x != t], 3)
        return item("Which of these is a <b>theme</b>, not just a topic?", t[1], [x[2].capitalize() for x in o], THEME_E)

    def m_change():
        t = R.choice(STORY)
        o = R.sample([x for x in STORY if x != t], 3)
        return item("How does the main character change in this story?<br>" + passage(t), t[5], [x[5] for x in o],
                    "Characters often learn the theme by changing. In this story: %s" % t[5])

    def m_summary():
        t = R.choice(STORY)
        s = t[3]
        good = "%s %s" % (s[0], s[-1])
        wr = ["%s I think %s" % (s[0], R.choice(["this is the best story I have read.", "the ending was too sad.", "the main character was silly."])),
              "%s %s" % (s[1], s[2]), "%s %s" % (R.choice([x for x in STORY if x != t])[3][0], s[-1])]
        return item("Which is the best <b>objective summary</b> of this story?<br>" + passage(t), good, wr,
                    "An objective summary tells the beginning and end in order, with no opinions and no details from other stories.")

    sets = U.sets([
        ("Theme or topic?", [(m_topic, 14), (m_theme, 6)]),
        ("Find the theme", [(m_theme, 20)]),
        ("Details that develop the theme", [(m_detail, 20)]),
        ("How the character changes", [(m_change, 14), (m_theme, 6)]),
        ("Objective summary", [(m_summary, 14), (m_detail, 6)]),
    ])
    body = lesson(
        "<p>A <b>theme</b> is the message a story teaches about life. It is a full sentence, not one word: <i>Honesty matters more than winning</i>, not <i>honesty</i>.</p>"
        "<p>Themes <b>develop</b> over a story. Watch what the main character wants, the choice they make, what happens, and how they change.</p>"
        "<p>An <b>objective summary</b> retells the main events in order without your opinion.</p>",
        [("Jada refuses to copy, explains her failed volcano, and feels proud.", ["Her choice: honesty instead of cheating.", "Result: she feels proud even without winning."],
          "Theme: Honesty matters more than winning."),
         ("Topic: kites. Theme?", ["Eli fails, keeps adjusting, and finally succeeds."], "Patience and practice lead to success.")],
        ["Naming a topic (friendship) instead of a theme (Real friends listen to each other).", "Picking a detail that is true but does not connect to the lesson.",
         "Adding your own opinion to a summary."])
    faq = [("Can a story have more than one theme?", "Yes. Longer stories often have several themes. Choose the one the details support best."),
           ("Where is the theme stated?", "Usually it is not stated. You infer it from the character’s choices and what happens because of them."),
           ("How is a theme different from a moral?", "A moral is a lesson stated directly, often at the end of a fable. A theme is usually implied.")]
    return dict(code="RL.7.2", std="Determine a theme or central idea of a text and analyze its development over the course of the text; provide an objective summary of the text.",
                title="Theme and Its Development", short="Theme",
                meta="Free Grade 7 theme worksheets: read short stories, find the theme, the details that develop it and how characters change, and choose an objective summary. 100 questions with answers (Common Core RL.7.2).",
                kb="A theme is a life lesson in a full sentence", ks="Watch the character’s choices and changes to find the message the story teaches.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ evaluating arguments (RI.7.8)
# (claim, relevant evidence x3, irrelevant x2, anecdote, opinion)
ARG = [("Schools should start later in the morning.",
        ["Studies show teenagers’ bodies naturally fall asleep later at night.", "Schools that moved start times later saw attendance rise.",
         "Students who sleep more score higher on tests."],
        ["The school cafeteria serves pizza on Fridays.", "Many students ride the bus to school."],
        "My cousin is always tired in first period.", "Early mornings are just the worst."),
       ("Our town should build a new skate park.",
        ["Skaters now use parking lots, where cars cause injuries.", "Towns with skate parks report fewer skateboarding accidents downtown.",
         "A survey found 300 local students would use the park weekly."],
        ["Skateboarding was invented in California.", "The town library opened in 1952."],
        "My friend Jake loves to skate.", "Skate parks are super cool."),
       ("Students should get more time for recess.",
        ["Research shows short breaks help students focus in class.", "Active play lowers stress and improves mood.",
         "Schools that added recess time saw fewer behavior problems."],
        ["Our school colors are blue and gold.", "Most classrooms have a whiteboard."],
        "I always feel better after recess.", "Recess is the best part of the day."),
       ("People should recycle aluminum cans.",
        ["Recycling one can saves enough energy to run a TV for three hours.", "Aluminum can be recycled over and over without wearing out.",
         "Recycled cans can be back on store shelves in about two months."],
        ["Aluminum is a light, silver-colored metal.", "Soda was first sold in cans in the 1930s."],
        "My neighbor recycles every can she uses.", "Throwing cans away is just lazy."),
       ("Every student should learn to swim.",
        ["Drowning is a leading cause of accidental death for children.", "Swimming lessons lower the risk of drowning.",
         "Swimming is exercise that builds strength and heart health."],
        ["Pools are usually painted blue.", "The ocean covers most of Earth."],
        "My sister learned to swim at camp last year.", "Swimming is fun for everyone."),
       ("The school should offer healthier lunch choices.",
        ["Diets high in sugar are linked to health problems in children.", "Students who eat balanced lunches focus better in the afternoon.",
         "A survey found most students would choose a salad bar if it were offered."],
        ["The lunchroom has twenty round tables.", "Lunch lasts thirty minutes."],
        "My friend feels sleepy after eating fries.", "Healthy food just makes sense."),
       ("Libraries should stay open on weekends.",
        ["Many families can only visit on Saturdays and Sundays.", "Weekend hours give students a quiet place to study for tests.",
         "Libraries that opened on Sundays saw visits rise by a third."],
        ["Libraries use a system to number their books.", "Some libraries have reading rooms with big windows."],
        "My mom likes to read on Sundays.", "Closed libraries on weekends are silly."),
       ("Cities should plant more trees along streets.",
        ["Trees shade sidewalks and lower summer temperatures.", "Tree roots soak up rainwater and reduce flooding.",
         "Studies link green streets to lower stress for residents."],
        ["Oak trees can live for hundreds of years.", "Many cities have a main street named Elm."],
        "I like walking under the trees on my block.", "Trees make everything prettier."),
       ("Students should be allowed to use calculators on some math tests.",
        ["Calculators let students focus on solving multi-step problems.", "Many jobs expect workers to use calculators and computers.",
         "Teachers can still test basic facts on separate quizzes."],
        ["The first calculators were very large.", "Math class meets in room 12."],
        "My brother uses a calculator for homework.", "Calculators are awesome."),
       ("Our class should adopt a local beach to clean.",
        ["Plastic trash on beaches harms birds and sea turtles.", "Regular cleanups have cut beach litter in half in nearby towns.",
         "Service projects teach students to care for their community."],
        ["Sand is made of tiny pieces of rock and shell.", "The beach is crowded in July."],
        "I found a bottle cap on the beach last summer.", "Cleaning beaches is the right thing to do."),
       ("Kids should have limits on daily screen time.",
        ["Doctors link heavy screen use to poor sleep in children.", "Time away from screens leaves more time for exercise.",
         "Students with screen limits read more books each year."],
        ["Screens are made of glass and plastic.", "The first TV broadcasts were in black and white."],
        "My friend plays games until midnight.", "Too much screen time is bad."),
       ("Our school should start a vegetable garden.",
        ["Garden programs help students learn science by doing.", "Students who grow vegetables are more likely to eat them.",
         "Fresh produce from the garden could be used in the cafeteria."],
        ["Carrots come in purple and white as well as orange.", "Our school was built in 1975."],
        "My grandpa grows tomatoes in his yard.", "Gardens are lovely.")]
SUFF = {"yes": "Yes. It gives several relevant facts.", "story": "No. It gives only one person’s story.",
        "off": "No. The facts are not related to the claim.", "feel": "No. It gives only the writer’s feelings."}
FALL = [("Everyone at school has the new sneakers, so you should buy them too.", "bandwagon"),
        ("Millions of people use this app, so it must be the best one.", "bandwagon"),
        ("All the cool kids are joining the club, so you should join too.", "bandwagon"),
        ("Most of my friends think the movie is great, so it must be great.", "bandwagon"),
        ("Every family on our street has a trampoline, so we need one too.", "bandwagon"),
        ("Nobody wears that brand anymore, so it must be bad.", "bandwagon"),
        ("My two cousins hate broccoli, so all kids hate broccoli.", "overgeneralization"),
        ("I got sick after eating at one fast-food place, so all fast food makes people sick.", "overgeneralization"),
        ("One dog bit me once, so dogs are dangerous.", "overgeneralization"),
        ("The last two rainy days were cold, so rain always means cold weather.", "overgeneralization"),
        ("My older brother is messy, so all teenagers are messy.", "overgeneralization"),
        ("That store was out of milk once, so it never has anything in stock.", "overgeneralization"),
        ("Don’t listen to Ana’s idea for the fundraiser; she can’t even keep her locker neat.", "attack on the person"),
        ("Mr. Lee’s plan for the park is bad because he drives an old car.", "attack on the person"),
        ("Why trust Sam’s science report? He’s terrible at basketball.", "attack on the person"),
        ("The mayor’s plan won’t work because she has a funny laugh.", "attack on the person"),
        ("Ignore Leo’s argument for longer recess; he’s just a sixth grader.", "attack on the person"),
        ("Her point about recycling is wrong because she wears mismatched socks.", "attack on the person"),
        ("Either we cancel recess or students will fail every test.", "false choice"),
        ("You either love soccer or you hate sports.", "false choice"),
        ("We must build the mall, or our town will be ruined forever.", "false choice"),
        ("If you don’t join the team, you don’t care about our school.", "false choice"),
        ("Either we ban phones completely, or no one will ever learn anything.", "false choice"),
        ("Buy this backpack or get ready to be unorganized all year.", "false choice")]
FALL_E = {"bandwagon": "It says something is right because many people do it.",
          "overgeneralization": "It draws a big conclusion from only one or two examples.",
          "attack on the person": "It attacks the person instead of their reasons.",
          "false choice": "It pretends there are only two options when there are more."}


def u_arguments(U, P):
    R = U.R

    def m_rel():
        a = R.choice(ARG)
        good = R.choice(a[1])
        return item("Which evidence best supports this claim?<br>%s" % q(a[0]), good, [a[2][0], a[2][1], R.choice([a[3], a[4]])],
                    "It is a relevant fact that directly supports the claim. The others are off topic, a single story or an opinion.")

    def m_irr():
        a = R.choice(ARG)
        bad = R.choice(a[2])
        rel = R.sample(a[1], 3)
        return item("A writer claims: %s<br>Which sentence is <b>not relevant</b> to the claim?" % q(a[0]), bad, rel,
                    "This fact may be true, but it does not help prove the claim.")

    def m_suff():
        a = R.choice(ARG)
        k = R.choice(["yes", "story", "off", "feel"])
        ev = {"yes": " ".join(R.sample(a[1], 3)), "story": a[3], "off": " ".join(a[2]), "feel": a[4]}[k]
        return item("Is the evidence <b>sufficient</b> to support the claim?<br>" + PAS % ("<b>Claim:</b> %s<br><b>Evidence:</b> %s" % (a[0], ev)), SUFF[k],
                    [v for kk, v in SUFF.items() if kk != k], "Strong support needs several relevant facts, not one person’s experience, unrelated facts or feelings.")

    def m_kind():
        a = R.choice(ARG)
        k = R.choice(["fact", "story", "opinion"])
        s_ = {"fact": R.choice(a[1]), "story": a[3], "opinion": a[4]}[k]
        ans = {"fact": "a relevant fact", "story": "a personal story (anecdote)", "opinion": "an opinion"}[k]
        return item("A writer claims: %s<br>What kind of support is this sentence?<br>%s" % (q(a[0]), q(s_)), ans,
                    [x for x in ("a relevant fact", "a personal story (anecdote)", "an opinion", "an unrelated fact") if x != ans],
                    "Facts can be checked; anecdotes are one person’s experience; opinions are feelings or beliefs.")

    def m_fall():
        s_, k = R.choice(FALL)
        return item("Which reasoning problem does this argument have?<br>%s" % q(s_), k, [x for x in FALL_E if x != k], FALL_E[k])

    sets = U.sets([
        ("Relevant evidence", [(m_rel, 20)]),
        ("What does not belong?", [(m_irr, 20)]),
        ("Fact, story or opinion?", [(m_kind, 20)]),
        ("Is the evidence sufficient?", [(m_suff, 20)]),
        ("Faulty reasoning", [(m_fall, 20)]),
    ])
    body = lesson(
        "<p>To evaluate an argument, find the <b>claim</b> (what the writer wants you to believe), then check the <b>evidence</b>:</p>"
        "<ul><li><b>Relevant</b>: Does it connect directly to the claim?</li><li><b>Sufficient</b>: Is there enough of it? One story is not enough.</li>"
        "<li><b>Sound reasoning</b>: Does the logic make sense? Watch for bandwagon, overgeneralization, attacks on the person and false choices.</li></ul>",
        [("Claim: Schools should start later. Evidence: My cousin is tired in first period.", ["This is one person’s story.", "It is not enough to prove the claim."],
          "The evidence is not sufficient."),
         ("Everyone has the new sneakers, so you should buy them.", ["Many people doing something does not make it right."], "bandwagon")],
        ["Accepting any true fact as support even when it is off topic.", "Thinking a strong opinion is the same as evidence.",
         "Believing an argument just because many people agree with it."])
    faq = [("What is the difference between relevant and sufficient?", "Relevant evidence is on topic. Sufficient means there is enough of it to be convincing."),
           ("Is an anecdote ever useful?", "A personal story can add interest, but it needs facts and data alongside it."),
           ("What is faulty reasoning?", "Logic that seems convincing but does not hold up, like judging a whole group from one example.")]
    return dict(code="RI.7.8", std="Trace and evaluate the argument and specific claims in a text, assessing whether the reasoning is sound and the evidence is relevant and sufficient to support the claims.",
                title="Evaluating Arguments: Claims and Evidence", short="Evaluating arguments",
                meta="Free Grade 7 argument worksheets: relevant and irrelevant evidence, sufficient evidence, facts vs. opinions, and faulty reasoning. 100 questions with answers (Common Core RI.7.8).",
                kb="Is the evidence relevant, sufficient and sound?", ks="Check that facts connect to the claim, that there are enough of them, and that the logic holds up.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ author's point of view (RI.7.6)
# (topic, opposing view, their reason, author's view, author reasons x2)
PV = [("school uniforms", "Some people believe school uniforms limit students’ freedom.", "They argue that clothes are a way to show who you are.",
       "I believe uniforms help students focus on learning.", ["Uniforms end arguments about who has the coolest clothes.", "They also save families money over the year."]),
      ("homework", "Many parents think more homework makes students smarter.", "They say practice at home builds strong skills.",
       "I think middle schoolers should have less homework.", ["Too much homework leaves no time for sleep or exercise.", "Research shows that more homework does not always mean better grades."]),
      ("zoos", "Some people say zoos are cruel to animals.", "They point out that cages are much smaller than the wild.",
       "In my view, modern zoos help protect animals.", ["Many zoos breed endangered species to release into the wild.", "Zoos also teach visitors to care about nature."]),
      ("year-round school", "Supporters of year-round school say it stops summer learning loss.", "They believe students forget less with shorter breaks.",
       "I believe the long summer break is worth keeping.", ["Summer gives students time for camps, jobs and family trips.", "Rested students return to school ready to learn."]),
      ("video games", "Some adults believe video games are a waste of time.", "They worry that games keep kids from reading and playing outside.",
       "I think some video games can be good for kids.", ["Puzzle and strategy games build problem-solving skills.", "Online team games teach players to communicate."]),
      ("cell phones in class", "Some students argue that phones should be allowed in class.", "They say phones can be used to look up information.",
       "I believe phones should stay in lockers during class.", ["Phones distract students with messages and games.", "Classrooms already have computers for research."]),
      ("four-day school weeks", "Some districts say a four-day school week saves money.", "They point to lower costs for buses and heating.",
       "I think a five-day week is better for students.", ["Longer school days can leave younger students exhausted.", "Families may struggle to find care on the fifth day."]),
      ("competitive sports", "Some people feel competitive sports put too much pressure on kids.", "They worry that losing hurts children’s confidence.",
       "I believe competitive sports teach important life lessons.", ["Players learn to handle both winning and losing.", "Teams teach students to work toward a shared goal."]),
      ("electric scooters", "Many riders love the new electric scooters downtown.", "They say scooters are quick and cheap.",
       "I think our city needs stricter scooter rules.", ["Scooters left on sidewalks block people in wheelchairs.", "Riders often zoom too fast near people walking."]),
      ("cursive writing", "Some teachers say cursive is no longer needed.", "They argue that most writing is now done on keyboards.",
       "I believe students should still learn cursive.", ["Many old documents and family letters are written in cursive.", "Writing by hand can help students remember what they learn."]),
      ("fast food ads", "Some people argue that fast food ads are just harmless fun.", "They say families can decide for themselves what to eat.",
       "I think fast food ads aimed at children should be limited.", ["Young children often cannot tell an ad from a show.", "Ads for sugary foods can lead to unhealthy habits."]),
      ("space exploration", "Some people say space exploration costs too much money.", "They believe the money should solve problems on Earth.",
       "In my opinion, space exploration is worth the cost.", ["Space research led to inventions like better water filters.", "Satellites help us predict storms and save lives."])]
SIGNAL = ["However,", "On the other hand,", "Still,", "Even so,"]


def pv_pas(t, sig):
    return PAS % " ".join([t[1], t[2], "%s %s" % (sig, t[3][0].lower() + t[3][1:] if not t[3].startswith("I ") else t[3])] + t[4])


def u_authors_pov(U, P):
    R = U.R

    def m_pos():
        t = R.choice(PV)
        sig = R.choice(SIGNAL)
        o = R.choice([x for x in PV if x != t])
        return item("What is the <b>author’s</b> position?<br>" + pv_pas(t, sig), t[3], [t[1], t[2], o[3]],
                    "The author’s own view comes after <i>%s</i> and uses I." % sig)

    def m_opp():
        t = R.choice(PV)
        sig = R.choice(SIGNAL)
        o = R.sample([x for x in PV if x != t], 2)
        return item("Which view does the author <b>disagree</b> with?<br>" + pv_pas(t, sig), t[1], [t[3], o[0][1], o[1][3]],
                    "The author describes this view first, then argues against it.")

    def m_sig():
        t = R.choice(PV)
        sig = R.choice(SIGNAL)
        return item("Which words signal that the author is turning from another view to their own?<br>" + pv_pas(t, sig), sig.rstrip(","),
                    ["For example", "Also", "First of all"], "Words like however, still and on the other hand show a contrast.")

    def m_reason():
        t = R.choice(PV)
        good = R.choice(t[4])
        o = R.choice([x for x in PV if x != t])
        return item("Which reason does the author give to support their own position?<br>" + pv_pas(t, R.choice(SIGNAL)), good, [t[2], R.choice(o[4]), o[2]],
                    "The author’s reasons come after the author states their view.")

    def m_how():
        t = R.choice(PV)
        good = "by describing the other view and then giving reasons against it"
        wr = ["by agreeing with every side equally", "by telling a funny story about the topic", "by listing facts without a position"]
        return item("How does the author separate their position from others?<br>" + pv_pas(t, R.choice(SIGNAL)), good, wr,
                    "The author first explains what others think, then uses a contrast word and gives their own reasons.")

    sets = U.sets([
        ("The author’s position", [(m_pos, 20)]),
        ("The other side", [(m_opp, 20)]),
        ("Signal words", [(m_sig, 12), (m_how, 8)]),
        ("The author’s reasons", [(m_reason, 20)]),
        ("Mixed practice", [(m_pos, 7), (m_opp, 7), (m_reason, 6)]),
    ])
    body = lesson(
        "<p>An author’s <b>point of view</b> is what the author believes about a topic. Persuasive writers often describe the <b>other side</b> first.</p>"
        "<ul><li>Others’ views: <i>Some people believe…, Many parents think…, Supporters say…</i></li>"
        "<li>The turn: <i>However, On the other hand, Still, Even so</i></li>"
        "<li>The author’s view: <i>I believe…, In my view…</i>, followed by reasons.</li></ul>",
        [("Some people say zoos are cruel. However, I believe modern zoos protect animals.", ["Some people say = another view.", "However, I believe = the author’s view."],
          "The author thinks zoos help protect animals."),
         ("They point out that cages are small.", ["They = the other side."], "This is the opposing reason, not the author’s.")],
        ["Mistaking the opposing view, which the author describes first, for the author’s view.", "Ignoring contrast words like however.",
         "Choosing a reason the other side gave as the author’s reason."])
    faq = [("Why do authors mention the other side?", "Showing the other view and answering it makes an argument more convincing."),
           ("What is a counterclaim?", "The opposing view the author responds to, such as Some people believe zoos are cruel."),
           ("How can I find the author’s view quickly?", "Look for I believe, I think or in my view after a contrast word.")]
    return dict(code="RI.7.6", std="Determine an author’s point of view or purpose in a text and analyze how the author distinguishes his or her position from that of others.",
                title="Author’s Point of View and Opposing Views", short="Author’s point of view",
                meta="Free Grade 7 author’s point of view worksheets: find the author’s position, the opposing view, signal words and the author’s reasons. 100 questions with answers (Common Core RI.7.6).",
                kb="Some people think… However, I believe…", ks="Authors describe other views first, then turn to their own position with a contrast word and reasons.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ sound devices in poetry (RL.7.4)
LINES = {"alliteration": ["Silver snowflakes sift softly on the sill.", "Big brown bears bumble by the brook.", "Wild winds whip the windows.",
                          "Purple petals poke past the porch.", "Crisp, crunchy crackers crumble.", "Tiny turtles tumble toward the tide.",
                          "Fierce fires flicker in the field.", "Gray geese glide over the green garden."],
         "assonance": ["Hear the deep green sea.", "Old boats float home slowly.", "My bike rides fine.", "Feed the eagle green beans.",
                       "Rose spoke slowly over the phone.", "Dad has a black hat.", "The white tiger hides by the vines."],
         "onomatopoeia": ["The bacon sizzled in the pan.", "Thunder boomed across the valley.", "The insects buzzed all night.", "Our old door creaks every night.",
                          "Rain went plink on the tin roof.", "The fire crackled and hissed.", "A taxi honked twice.", "The ice clinked in my glass."],
         "internal rhyme": ["The cat sat flat on the mat.", "I went to bed with a sleepy head.", "Once upon a night so bright, the kite took flight.",
                            "The fox with a box hid in the rocks.", "We played in the shade with lemonade.", "The snake by the lake ate cake.",
                            "Our old gold ring was sold.", "A crowd so proud cheered loud."],
         "repetition": ["Run, run, run as fast as you can.", "Never give up, never give up, never!", "The rain kept falling, falling, falling.",
                        "Home again, home again, safe at last.", "Every day, every hour, every minute I wait.", "Higher and higher the eagle flew.",
                        "Slowly, slowly the turtle crawled.", "Come back, come back, the river calls."]}
DEV_E = {"alliteration": "the same first consonant sound repeats in nearby words", "assonance": "the same vowel sound repeats inside nearby words",
         "onomatopoeia": "a word imitates the sound it names", "internal rhyme": "words inside the same line rhyme",
         "repetition": "a word or phrase is repeated for emphasis"}
STANZA = [(["The wind came howling through the night,", "It shook the barn and dimmed the light,", "The horses stamped inside their stalls,", "While rain poured down the wooden walls."], "AABB"),
          (["I found a shell beside the sea,", "Its whorls were pink and white,", "I held it close and it sang to me,", "A song of waves and light."], "ABAB"),
          (["The city wakes before the sun,", "The buses rumble by,", "The bakers start their morning bread,", "And steam drifts to the sky."], "ABCB"),
          (["A tiny seed beneath the ground", "Waits through the winter cold,", "Then spring arrives without a sound,", "And green leaves start to unfold."], "ABAB"),
          (["My dog is old and slow and gray,", "He sleeps beside the door all day,", "But when I come home from school,", "He wags his tail and starts to drool."], "AABB"),
          (["The game was tied, one minute left,", "The crowd was on its feet,", "Maria took the final shot,", "And nailed it, clean and neat."], "ABCB"),
          (["The stars above are scattered bright,", "Like sugar spilled on blue,", "They watch the world all through the night,", "And wink till morning dew."], "ABAB"),
          (["I climbed the hill to see the view,", "The valley stretched out wide and new,", "A river shining like a thread,", "Ran past the fields of green and red."], "AABB"),
          (["Grandpa tells his stories slow,", "Of places far away,", "Of mountains and of foreign lands,", "Where he would stay and play."], "ABCB"),
          (["The ocean roars, the seagulls cry,", "The sand is warm and gold,", "The clouds go sailing through the sky,", "The tide comes in, so bold."], "ABAB"),
          (["Leaves of red and orange fall,", "Drifting by the garden wall,", "Squirrels hurry here and there,", "Hiding acorns everywhere."], "AABB"),
          (["The library is calm and still,", "The pages softly turn,", "A hundred worlds on every shelf,", "A thousand things to learn."], "ABCB"),
          (["When thunder rumbles in the hills,", "I hide beneath my bed,", "My little brother laughs and spills", "His juice on me instead."], "ABAB"),
          (["The baker rolls the dough so thin,", "She sprinkles sugar, folds it in,", "The oven glows a golden red,", "And soon the house smells like fresh bread."], "AABB"),
          (["The fog crept in across the bay,", "It swallowed every boat,", "The lighthouse blinked its steady beam,", "A bright and hopeful note."], "ABCB"),
          (["The snow falls softly on the town,", "And covers every street,", "It drifts like feathers floating down,", "And muffles every beat."], "ABAB")]
SCHEMES = ["AABB", "ABAB", "ABCB", "ABBA"]
SIM = {"alliteration", "assonance"}


def endw(line):
    return line.rstrip(",.!?").split()[-1].lower()


def u_sound_devices(U, P):
    R = U.R
    ALL = [(ln, d) for d, ls in LINES.items() for ln in ls]

    def m_dev():
        ln, d = R.choice(ALL)
        return item("Which sound device does this line of poetry use?<br>%s" % q(ln), d, R.sample([x for x in LINES if x != d and {x, d} != SIM], 3),
                    "This line uses <b>%s</b>: %s." % (d, DEV_E[d]))

    def m_which():
        d = R.choice(sorted(LINES))
        ln = R.choice(LINES[d])
        wr = [R.choice(LINES[k]) for k in R.sample([x for x in LINES if x != d and {x, d} != SIM], 3)]
        return item("Which line uses <b>%s</b>?" % d, ln, wr, "In this line, %s." % DEV_E[d])

    def m_scheme():
        st, sc = R.choice(STANZA)
        return item("What is the rhyme scheme of this stanza?<br>" + PAS % "<br>".join(st), sc, [x for x in SCHEMES if x != sc],
                    "Give each new end sound a letter. Lines that rhyme share a letter, so this stanza is <b>%s</b>." % sc)

    def m_rhyme():
        st, sc = R.choice(STANZA)
        pairs = [(i, j) for i in range(4) for j in range(i + 1, 4) if sc[i] == sc[j]]
        i, j = R.choice(pairs)
        ends = [endw(x) for x in st]
        wr = [ends[k] for k in range(4) if k not in (i, j)]
        o = R.choice([x for x in STANZA if x[0] != st])
        x = endw(R.choice(o[0]))
        if x[-2:] in (ends[i][-2:], ends[j][-2:]):
            return None
        wr.append(x)
        if len({ends[j]} | set(wr)) < 4:
            return None
        return item("In this stanza, which word rhymes with <b>%s</b>?<br>%s" % (ends[i], PAS % "<br>".join(st)), ends[j], wr,
                    "<i>%s</i> and <i>%s</i> end with the same sound." % (ends[i], ends[j]))

    def m_effect():
        d = R.choice(sorted(LINES))
        ln = R.choice(LINES[d])
        eff = {"alliteration": "It creates a musical rhythm and draws attention to the words.", "assonance": "It makes the line flow with a smooth, echoing sound.",
               "onomatopoeia": "It lets the reader hear the sound being described.", "internal rhyme": "It gives the line a bouncy, catchy beat.",
               "repetition": "It emphasizes an idea or feeling."}
        return item("What is the main effect of the sound device in this line?<br>%s" % q(ln), eff[d], R.sample([v for k, v in eff.items() if k != d], 3),
                    "This line uses %s. %s" % (d, eff[d]))

    sets = U.sets([
        ("Name the sound device", [(m_dev, 20)]),
        ("Find the line", [(m_which, 14), (m_dev, 6)]),
        ("Rhyme scheme", [(m_scheme, 16), (m_rhyme, 4)]),
        ("Rhyming words", [(m_rhyme, 14), (m_which, 6)]),
        ("The effect of sound", [(m_effect, 20)]),
    ])
    body = lesson(
        "<p>Poets repeat sounds to create rhythm, mood and meaning.</p>"
        "<ul><li><b>Alliteration</b>: same first consonant sound: <i>Wild winds whip the windows.</i></li>"
        "<li><b>Assonance</b>: same vowel sound inside words: <i>Go slow over the road.</i></li>"
        "<li><b>Onomatopoeia</b>: words that sound like noises: <i>sizzled, boomed, buzzed</i>.</li>"
        "<li><b>Rhyme</b>: matching end sounds. A <b>rhyme scheme</b> labels them with letters: AABB, ABAB, ABCB.</li>"
        "<li><b>Repetition</b>: repeating words for emphasis: <i>Run, run, run!</i></li></ul>",
        [("I found a shell beside the sea, / Its whorls were pink and white, / I held it close and it sang to me, / A song of waves and light.",
          ["sea and me rhyme: A.", "white and light rhyme: B."], "ABAB"),
         ("Thunder boomed across the valley.", ["Boomed sounds like the noise thunder makes."], "onomatopoeia")],
        ["Calling repeated vowel sounds alliteration (alliteration is about first sounds).", "Matching spelling instead of sound: the words cough and though do not rhyme.",
         "Starting the rhyme scheme over at each line instead of reusing letters."])
    faq = [("What is the difference between alliteration and assonance?", "Alliteration repeats beginning consonant sounds; assonance repeats vowel sounds inside words."),
           ("How do I find a rhyme scheme?", "Label the first line’s end sound A. Each new sound gets the next letter; repeated sounds reuse their letter."),
           ("Why do poets use sound devices?", "Sound makes a poem memorable and can set a mood, like soft s sounds for calm or hard k sounds for action.")]
    return dict(code="RL.7.4", std="Determine the meaning of words and phrases as they are used in a text, including figurative and connotative meanings; analyze the impact of rhymes and other repetitions of sounds (e.g., alliteration) on a specific verse or stanza of a poem or section of a story or drama.",
                title="Sound Devices and Rhyme in Poetry", short="Sound devices in poetry",
                meta="Free Grade 7 poetry worksheets: alliteration, assonance, onomatopoeia, internal rhyme, repetition and rhyme schemes in original poems. 100 questions with answers (Common Core RL.7.4).",
                kb="Poets repeat sounds to create rhythm and mood", ks="Alliteration, assonance, onomatopoeia, rhyme and repetition each make a poem sound a certain way.",
                body=body, faq=faq, sets=sets)


UNITS = [("theme", 9, u_theme), ("authors-point-of-view", 10, u_authors_pov), ("evaluating-arguments", 11, u_arguments),
         ("sound-devices-in-poetry", 12, u_sound_devices)]
