# -*- coding: utf-8 -*-
"""US ELA Grades 9–10 – Reading units (RL.9-10.5, RL.9-10.4 / RI.9-10.4, RI.9-10.6, RI.9-10.8). All passages written for this site."""
from ela_common import item, lesson, q

PAS = "<span class='pas'>%s</span>"

# ------------------------------------------------------------ story structure (RL.9-10.5)
STRUCT = {"flashback": [
    "Elena stared at the empty field. Ten years earlier, she had stood in this same spot, holding her father’s hand as he showed her where the old barn had burned.",
    "The judge called his name. Suddenly Marcus was eight again, stuttering through his first spelling bee while the audience laughed.",
    "As the ship pulled away, Captain Reyes remembered the night of the first storm, when the waves had nearly torn the mast in two.",
    "Priya opened the dusty box. Inside was the scarf her grandmother had knitted the winter they lived in Chicago, the winter the pipes froze and the whole family slept by the oven.",
    "Holding the trophy, Jamal thought back to the day the coach had cut him from the team in sixth grade.",
    "The smell of cinnamon stopped Nora in the doorway. She was suddenly back in her aunt’s kitchen, learning to roll dough at the age of six.",
    "Before the final exam, Kai remembered the October afternoon he had nearly dropped chemistry.",
    "Watching the snow, Mr. Hale recalled the blizzard of 1978, when he and his brother had dug a tunnel to the neighbor’s house.",
    "The old soldier touched the medal. Forty years vanished, and he was crawling through the mud again, calling for his friend."],
    "foreshadowing": [
    "As Leo locked the cabin for the night, he noticed fresh claw marks on the door that had not been there that morning.",
    "“Nothing ever goes wrong on this ride,” the operator said, just as a small bolt dropped onto the platform.",
    "The sky turned a strange green, and the birds stopped singing, but the picnic went on.",
    "Maya ignored the small crack in the ice and kept skating toward the center of the lake.",
    "Grandpa handed Sam the old key. “You’ll know what it opens when the time comes,” he said.",
    "On the first day of the voyage, the cook muttered that there was barely enough food for a week.",
    "The new neighbor smiled warmly, but Ana noticed that he never let anyone see inside his garage.",
    "The fortune teller looked at Owen’s palm and quickly let go without saying a word.",
    "That morning, the lighthouse keeper’s lamp flickered twice and went dark for a moment."],
    "in medias res": [
    "The rope snapped, and Jada was falling. She grabbed for the ledge and caught it with two fingers.",
    "“Run!” someone screamed, and the crowd scattered as the stage lights crashed to the floor.",
    "Water was already up to Theo’s knees when he finally found the door to the engine room.",
    "The ball was in the air, the clock read one second, and the whole gym held its breath.",
    "By the time the alarm went off, the thief was halfway down the fire escape with the painting under his arm.",
    "Smoke filled the hallway, and Rosa could not remember which way the stairs were.",
    "The horse reared, threw its rider and bolted into the canyon.",
    "Halfway through the bridge, the car’s brakes stopped working.",
    "The dragon’s shadow swept over the village just as the bells began to ring."],
    "cliffhanger": [
    "Lena opened the letter, read the first line and turned pale. The chapter ends there.",
    "The footsteps stopped right outside the closet where Ben was hiding. Then the doorknob began to turn.",
    "The detective looked at the photo again and gasped. The man in the background was her own brother.",
    "The radio crackled: “Mayday, mayday, we are going down—” and then there was only static.",
    "As the lights came back on, everyone stared at the empty pedestal. The diamond was gone, and so was the museum director.",
    "Kenji pressed the button. The machine hummed, the room shook, and everything went black.",
    "Just as Mia reached the top of the mountain, she heard a loud crack beneath her feet.",
    "The voice on the phone whispered, “I know what you did last summer,” and hung up.",
    "The episode ends as the ship’s captain realizes the map they have followed for months is a fake."]}
ST_E = {"flashback": "A <b>flashback</b> interrupts the present to show an earlier event.",
        "foreshadowing": "<b>Foreshadowing</b> drops hints about what will happen later.",
        "in medias res": "<b>In medias res</b> (Latin for in the middle of things) starts a story in the middle of the action.",
        "cliffhanger": "A <b>cliffhanger</b> stops at a tense, unresolved moment."}
ST_EFF = {"flashback": "It gives background that explains a character’s feelings or actions now.",
          "foreshadowing": "It builds suspense by hinting at trouble to come.",
          "in medias res": "It grabs readers’ attention by starting with exciting action.",
          "cliffhanger": "It creates tension that makes readers want to keep reading."}
ST_ALL = [(k, s) for k, v in STRUCT.items() for s in v]


def u_structure(U, P):
    R = U.R
    keys = list(STRUCT)

    def m_dev():
        k, s = R.choice(ST_ALL)
        return item("Which technique does the author use?<br>%s" % PAS % s, k, [x for x in keys if x != k], ST_E[k])

    def m_which():
        k = R.choice(keys)
        good = R.choice(STRUCT[k])
        wr = [R.choice(STRUCT[x]) for x in keys if x != k]
        return item("Which passage uses <b>%s</b>?" % {"flashback": "a flashback", "foreshadowing": "foreshadowing", "in medias res": "in medias res", "cliffhanger": "a cliffhanger"}[k], good, wr, ST_E[k])

    def m_eff():
        k, s = R.choice(ST_ALL)
        return item("This passage uses %s. What effect does it create?<br>%s" % (k, PAS % s), ST_EFF[k], [ST_EFF[x] for x in keys if x != k],
                    ST_E[k] + " " + ST_EFF[k])

    sets = U.sets([
        ("Name the technique", [(m_dev, 20)]),
        ("Which passage uses it?", [(m_which, 20)]),
        ("What effect does it create?", [(m_eff, 20)]),
        ("More practice", [(m_which, 7), (m_dev, 6), (m_eff, 7)]),
        ("Mixed practice", [(m_dev, 6), (m_which, 7), (m_eff, 7)]),
    ])
    body = lesson(
        "<p>Authors arrange events and control time to create <b>mystery, tension or surprise</b>.</p>"
        "<ul><li><b>Flashback</b>: jumps back to an earlier event (<i>Ten years earlier…</i>). Effect: background and understanding.</li>"
        "<li><b>Foreshadowing</b>: a hint of what is coming (<i>fresh claw marks on the door</i>). Effect: suspense.</li>"
        "<li><b>In medias res</b>: opens in the middle of the action. Effect: instant attention.</li>"
        "<li><b>Cliffhanger</b>: ends at a tense moment. Effect: readers want to know what happens next.</li></ul>",
        [("Maya ignored the small crack in the ice and kept skating.", ["The crack hints at danger later."], "foreshadowing"),
         ("Holding the trophy, Jamal thought back to the day he was cut.", ["The story jumps to an earlier time."], "flashback")],
        ["Calling any exciting opening a cliffhanger; a cliffhanger comes at the end of a chapter or episode.",
         "Mixing up a flashback (shows the past) with foreshadowing (hints at the future).", "Naming the technique but not explaining its effect."])
    faq = [("Why would an author tell a story out of order?", "Out-of-order events create mystery and let readers discover information at the right moment."),
           ("What is pacing?", "Pacing is how fast a story seems to move. Short sentences and action speed it up; description and flashbacks slow it down."),
           ("Can a story use several techniques?", "Yes. A novel might open in medias res, use flashbacks to explain, and end each chapter with a cliffhanger.")]
    return dict(code="RL.9-10.5", std="Analyze how an author’s choices concerning how to structure a text, order events within it (e.g., parallel plots), and manipulate time (e.g., pacing, flashbacks) create such effects as mystery, tension, or surprise.",
                title="Story Structure: Flashback, Foreshadowing and Cliffhangers", short="Story structure",
                meta="Free Grades 9–10 reading worksheets on story structure: flashback, foreshadowing, in medias res and cliffhangers, and the mystery, tension or surprise they create. 100 questions with answers (Common Core RL.9-10.5).",
                kb="How authors bend time", ks="Flashbacks, foreshadowing, in medias res openings and cliffhangers create mystery, tension and surprise.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ tone and word choice (RL.9-10.4, RI.9-10.4)
# (passage, tone, key word or phrase in the passage)
TONE = [("The old porch swing still creaks the way it did when we were small, and every summer evening I can almost hear Grandma’s laughter drifting through the screen door.", "nostalgic", "almost hear Grandma’s laughter"),
        ("Each fall the apple orchard glowed gold, and we would pick until our baskets overflowed. Those afternoons feel like another lifetime now.", "nostalgic", "another lifetime"),
        ("I still keep the ticket stub from the first concert I ever saw. The ink has faded, but the memory of that night has not.", "nostalgic", "the memory of that night"),
        ("Our old neighborhood is gone now, replaced by glass towers, but I can still picture the corner store where Mr. Kim gave us free candy.", "nostalgic", "can still picture"),
        ("The wind rattled the shutters, and somewhere in the dark house a door slowly creaked open.", "ominous", "slowly creaked open"),
        ("No birds sang in the forest. Even the river seemed to hold its breath as the shadows lengthened.", "ominous", "hold its breath"),
        ("The letter had no return address, only three words written in red ink: We are watching.", "ominous", "We are watching"),
        ("The fog rolled in thick and gray, swallowing the lighthouse beam until the ship was alone in the silence.", "ominous", "swallowing the lighthouse beam"),
        ("We must act now. Every day we wait, another acre of rainforest disappears forever.", "urgent", "We must act now"),
        ("The deadline is midnight. If we do not submit the petition by then, the park will be sold.", "urgent", "The deadline is midnight"),
        ("Call 911 immediately if you see smoke. Seconds matter, and hesitation can cost lives.", "urgent", "Seconds matter"),
        ("Vote today. Polls close in two hours, and this election will decide the future of our schools.", "urgent", "Polls close in two hours"),
        ("Oh, wonderful, another meeting about the importance of fewer meetings.", "sarcastic", "Oh, wonderful"),
        ("Sure, leaving my science project at home was a brilliant move. Truly genius.", "sarcastic", "Truly genius"),
        ("Great, the bus is late again. I just love standing in the rain.", "sarcastic", "I just love standing in the rain"),
        ("What a shock: the phone that promised to last forever broke in a week.", "sarcastic", "What a shock"),
        ("The lake lay perfectly still, and the only sound was the soft dip of our paddles.", "peaceful", "perfectly still"),
        ("Snow fell gently on the sleeping town, covering every rooftop in a quiet white blanket.", "peaceful", "quiet white blanket"),
        ("We lay in the meadow, watching clouds drift slowly across the warm blue sky.", "peaceful", "drift slowly"),
        ("In the early morning, the garden is calm, with only the hum of bees among the roses.", "peaceful", "the garden is calm"),
        ("It is outrageous that the city spent millions on a stadium while children sit in crumbling classrooms.", "indignant", "It is outrageous"),
        ("How dare the company dump waste into our river and then call itself green?", "indignant", "How dare"),
        ("Once again, the voices of students were ignored. This is unacceptable.", "indignant", "This is unacceptable"),
        ("The referee’s call was not just wrong; it was an insult to every player who trained all season.", "indignant", "an insult"),
        ("Though the factory closed, the town is already finding new life: a bakery opened this week, and the old mill will become a library.", "hopeful", "finding new life"),
        ("Scientists say the coral reef is slowly recovering, and young fish are returning to its bright branches.", "hopeful", "slowly recovering"),
        ("The road ahead is long, but together we can build a cleaner and fairer future.", "hopeful", "together we can build"),
        ("After the fire, neighbors gathered to rebuild, and the first new walls went up within a week.", "hopeful", "neighbors gathered to rebuild"),
        ("My dog believes he is the king of the house. He sits on my homework, steals my socks and expects a royal treat for doing so.", "humorous", "expects a royal treat"),
        ("The recipe said “easy.” Three burned pans and one fire alarm later, I respectfully disagree.", "humorous", "I respectfully disagree"),
        ("My little brother’s idea of cleaning his room is moving the mess from the floor to under the bed.", "humorous", "moving the mess"),
        ("The cat stared at the new vacuum as if it were an alien invader, then launched a full retreat behind the couch.", "humorous", "a full retreat")]
TONES = ["nostalgic", "ominous", "urgent", "sarcastic", "peaceful", "indignant", "hopeful", "humorous"]
TONE_D = {"nostalgic": "longing for the past", "ominous": "threatening, as if something bad will happen", "urgent": "demanding quick action",
          "sarcastic": "mocking by saying the opposite of what is meant", "peaceful": "calm and quiet", "indignant": "angry about something unfair",
          "hopeful": "expecting good things in the future", "humorous": "funny and playful"}
NEAR = {"nostalgic": [], "ominous": [], "urgent": ["indignant"], "sarcastic": ["humorous"], "peaceful": [], "indignant": ["urgent"],
        "hopeful": [], "humorous": ["sarcastic"]}


def u_tone(U, P):
    R = U.R

    def m_tone():
        p, t, w = R.choice(TONE)
        wr = R.sample([x for x in TONES if x != t and x not in NEAR[t]], 3)
        return item("Which word best describes the <b>tone</b> of this passage?<br>%s" % PAS % p, t, wr,
                    "The tone is %s (%s). Words like <i>%s</i> create it." % (t, TONE_D[t], w))

    def m_word():
        p, t, w = R.choice(TONE)
        o = R.sample([x for x in TONE if x[1] != t and x[1] not in NEAR[t]], 3)
        return item("The passage has %s <b>%s</b> tone. Which words from the passage help create this tone?<br>%s" % ("an" if t[0] in "aeiou" else "a", t, PAS % p), w, [x[2] for x in o],
                    "<i>%s</i> helps create the %s tone." % (w, t))

    def m_pick():
        t = R.choice(TONES)
        good = R.choice([x for x in TONE if x[1] == t])[0]
        others = R.sample([x for x in TONES if x != t and x not in NEAR[t]], 3)
        wr = [R.choice([x for x in TONE if x[1] == o])[0] for o in others]
        return item("Which passage has %s <b>%s</b> tone (%s)?" % ("an" if t[0] in "aeiou" else "a", t, TONE_D[t]), good, wr, "The word choice in this passage creates %s %s tone." % ("an" if t[0] in "aeiou" else "a", t))

    def m_def():
        p, t, w = R.choice(TONE)
        wr = [TONE_D[x] for x in R.sample([x for x in TONES if x != t and x not in NEAR[t]], 3)]
        return item("The tone of this passage is <b>%s</b>. What does %s mean?<br>%s" % (t, t, PAS % p), TONE_D[t], wr,
                    "A %s tone is %s, as the words <i>%s</i> show." % (t, TONE_D[t], w))

    sets = U.sets([
        ("Name the tone", [(m_tone, 20)]),
        ("Which passage has this tone?", [(m_pick, 20)]),
        ("Words that create tone", [(m_word, 20)]),
        ("What does the tone word mean?", [(m_def, 20)]),
        ("Mixed practice", [(m_word, 7), (m_pick, 7), (m_tone, 6)]),
    ])
    body = lesson(
        "<p><b>Tone</b> is the author’s attitude toward the subject, shown through word choice.</p>"
        "<ul><li><b>Nostalgic</b>: longing for the past (<i>those afternoons feel like another lifetime</i>)</li>"
        "<li><b>Ominous</b>: something bad is coming (<i>a door slowly creaked open</i>)</li>"
        "<li><b>Urgent</b>: act now (<i>Seconds matter</i>)</li><li><b>Indignant</b>: angry at unfairness (<i>How dare…</i>)</li>"
        "<li><b>Sarcastic, hopeful, peaceful, humorous</b> and many more</li></ul>"
        "<p>Underline the words with the strongest feeling, then name the attitude they share.</p>",
        [("No birds sang. Even the river seemed to hold its breath.", ["Silence and waiting suggest danger."], "ominous"),
         ("It is outrageous that the city spent millions on a stadium…", ["outrageous shows anger at unfairness"], "indignant")],
        ["Confusing tone (the author’s attitude) with mood (how the reader feels).", "Naming the topic instead of the attitude.",
         "Taking sarcastic words at face value."])
    faq = [("What is the difference between tone and mood?", "Tone is the author’s attitude. Mood is the feeling the reader gets. An ominous tone often creates a fearful mood."),
           ("How does word choice create tone?", "Words carry feelings. Creaked, shadows and silence sound ominous; glowed, drift and calm sound peaceful."),
           ("Can a text change tone?", "Yes. A story might move from humorous to serious, and noticing the shift helps you find the theme.")]
    return dict(code="RL.9-10.4, RI.9-10.4", std="Determine the meaning of words and phrases as they are used in the text, including figurative and connotative meanings; analyze the cumulative impact of specific word choices on meaning and tone.",
                title="Tone and Word Choice", short="Tone and word choice",
                meta="Free Grades 9–10 reading worksheets on tone: nostalgic, ominous, urgent, indignant, sarcastic and more. Connect word choice to tone. 100 questions with answers (Common Core RL.9-10.4, RI.9-10.4).",
                kb="Word choice reveals attitude", ks="Tone is the author’s attitude. Strong words such as outrageous or creaked open show whether it is angry, ominous, hopeful or something else.",
                body=body, faq=faq, sets=sets, domain="Reading: Literature")


# ------------------------------------------------------------ rhetoric (RI.9-10.6)
APPEAL = {"ethos": ["As a doctor who has treated athletes for twenty years, I can tell you that sleep is the best recovery tool.",
                    "Our firefighters, who answer more than five thousand calls a year, support this new safety code.",
                    "I have coached this team for fifteen seasons, and I have never seen a more dedicated group.",
                    "The American Heart Association recommends at least thirty minutes of activity most days.",
                    "As a parent of three students in this district, I understand what families need.",
                    "Leading climate scientists from twelve universities signed the report.",
                    "Having served as mayor for eight years, I know how this budget affects every neighborhood.",
                    "Our company has made safe car seats for forty years, and parents trust our name.",
                    "As someone who grew up on a farm, I have seen firsthand what a drought does to a family.",
                    "The librarian, who has run the reading program for a decade, says enrollment has doubled.",
                    "Nurses, the most trusted profession in the nation, back this proposal.",
                    "As a former student here, I know how much this art program changed lives."],
          "pathos": ["Imagine a child shivering in a cold apartment tonight, with no blanket and no hope of warmth.",
                     "Think of the puppies waiting in cages, each one hoping today is the day someone takes it home.",
                     "Every empty seat at the dinner table is a family’s broken heart.",
                     "Picture the joy on your grandmother’s face when you call just to say hello.",
                     "The old oak has watched over our town for two hundred years. Will we let it fall for a parking lot?",
                     "No parent should have to wonder whether their child will come home safely from school.",
                     "The tiny sea turtle never reached the ocean, trapped in a plastic bag on the sand.",
                     "Remember how proud you felt when you crossed the finish line? Every child deserves that feeling.",
                     "Behind every number in this report is a person who is scared and alone.",
                     "Close your eyes and imagine the silence of a forest after the last bird is gone.",
                     "Our veterans gave everything for us. How can we leave them sleeping on the streets?",
                     "Your small gift could be the reason a family has hope this winter."],
          "logos": ["Students who sleep eight hours score an average of twelve percent higher on tests.",
                    "The bike lane would cost $200,000 but save about $1 million in accident costs over ten years.",
                    "If the bridge carries twice its safe load every day, it will eventually fail.",
                    "Three studies of more than ten thousand teens found the same link between exercise and mood.",
                    "Recycling one ton of paper saves seventeen trees and about seven thousand gallons of water.",
                    "Since the school added breakfast, attendance has risen from 88 percent to 95 percent.",
                    "The plan reduces costs in three ways: lower fuel use, fewer repairs and shorter routes.",
                    "Cities that lowered speed limits to twenty-five miles per hour saw pedestrian deaths drop by a third.",
                    "Because the reservoir is at forty percent and summer is coming, we must limit lawn watering.",
                    "Our data show that the new schedule cut late arrivals in half within two months.",
                    "The current system loses $50,000 a year, so keeping it makes no financial sense.",
                    "Solar panels pay for themselves in about seven years and last for twenty-five."]}
AP_E = {"ethos": "<b>Ethos</b> appeals to credibility and trust: experience, expertise or a respected source.",
        "pathos": "<b>Pathos</b> appeals to emotion: images and words that make readers feel pity, fear, pride or joy.",
        "logos": "<b>Logos</b> appeals to logic: facts, numbers and clear reasoning."}
AP_NAME = {"ethos": "ethos (credibility)", "pathos": "pathos (emotion)", "logos": "logos (logic)"}
DEVICE = {"rhetorical question": ["Do we really want our children breathing dirty air?", "Who among us has never needed a helping hand?",
                                  "How many more warnings do we need before we act?", "Is a parking lot really worth more than a park?",
                                  "If not now, when?", "Would you trust a bridge built by the lowest bidder?", "What kind of town ignores its own history?",
                                  "Can we honestly say we did everything we could?"],
          "anaphora": ["We will rebuild our schools, we will rebuild our parks, we will rebuild our pride.",
                       "Every child deserves a meal, every child deserves a book, every child deserves a chance.",
                       "Some ran, some hid, some stood their ground.", "Not for fame, not for money, not for glory, but for each other.",
                       "This is our river, this is our town, this is our responsibility.", "Never give up, never stop learning, never stop asking questions.",
                       "Together we planned, together we worked, together we won.", "It is time to listen, it is time to act, it is time to lead."],
          "antithesis": ["It is not the strength of the body but the strength of the will that wins races.", "We should be judged not by our words but by our actions.",
                         "Easy to promise, hard to deliver.", "Speech is silver; silence is gold.",
                         "We came as strangers and left as friends.", "One small step for the team, one giant leap for the school.",
                         "Talent wins games, but teamwork wins championships.", "Ask not what the club can do for you, but what you can do for the club."],
          "analogy": ["A school without a library is like a body without a heart.", "Running a city is like steering a ship: small turns early prevent disasters later.",
                      "Reading a textbook without taking notes is like filling a bucket with a hole in it.",
                      "A rumor is like a wildfire; once it starts, it is almost impossible to stop.",
                      "Cutting the arts budget to save money is like skipping meals to save time.",
                      "Learning to write is like learning to swim: you have to get in the water.",
                      "Pollution in a river is like poison in a bloodstream; it reaches everything downstream.",
                      "A team without trust is like a car without wheels."]}
DV_E = {"rhetorical question": "A <b>rhetorical question</b> is asked for effect, not for an answer.",
        "anaphora": "<b>Anaphora</b> repeats the same words at the start of several phrases or clauses.",
        "antithesis": "<b>Antithesis</b> sets two opposite ideas side by side in balanced phrases.",
        "analogy": "An <b>analogy</b> explains an idea by comparing it to something familiar."}


def u_rhetoric(U, P):
    R = U.R
    ak, dk = list(APPEAL), list(DEVICE)

    def m_app():
        k = R.choice(ak)
        s = R.choice(APPEAL[k])
        return item("Which rhetorical appeal does this sentence use?<br>%s" % q(s), AP_NAME[k], [AP_NAME[x] for x in ak if x != k] + ["no appeal; it is only a description"], AP_E[k])

    def m_pick():
        k = R.choice(ak)
        good = R.choice(APPEAL[k])
        o = [R.choice(APPEAL[x]) for x in ak if x != k]
        third = R.choice(APPEAL[R.choice([x for x in ak if x != k])])
        if third in o:
            return None
        return item("Which sentence appeals mainly to <b>%s</b>?" % AP_NAME[k], good, o + [third], AP_E[k])

    def m_dev():
        k = R.choice(dk)
        s = R.choice(DEVICE[k])
        return item("Which rhetorical device is used?<br>%s" % q(s), k, [x for x in dk if x != k], DV_E[k])

    def m_dpick():
        k = R.choice(dk)
        good = R.choice(DEVICE[k])
        return item("Which sentence uses <b>%s</b>?" % {"rhetorical question": "a rhetorical question", "analogy": "an analogy"}.get(k, k), good, [R.choice(DEVICE[x]) for x in dk if x != k], DV_E[k])

    sets = U.sets([
        ("Ethos, pathos or logos?", [(m_app, 20)]),
        ("Which sentence uses the appeal?", [(m_pick, 20)]),
        ("Name the rhetorical device", [(m_dev, 20)]),
        ("Which sentence uses the device?", [(m_dpick, 20)]),
        ("Mixed practice", [(m_app, 7), (m_dev, 7), (m_pick, 6)]),
    ])
    body = lesson(
        "<p>Authors use <b>rhetoric</b> to persuade. The three classic appeals:</p>"
        "<ul><li><b>Ethos</b> (credibility): <i>As a doctor for twenty years…</i></li>"
        "<li><b>Pathos</b> (emotion): <i>Imagine a child shivering in a cold apartment…</i></li>"
        "<li><b>Logos</b> (logic): <i>Attendance rose from 88 to 95 percent.</i></li></ul>"
        "<p>Rhetorical devices make the message memorable: <b>rhetorical questions</b>, <b>anaphora</b> (repeated openings), "
        "<b>antithesis</b> (balanced opposites) and <b>analogy</b> (a helpful comparison).</p>",
        [("Every child deserves a meal, every child deserves a book…", ["The opening words repeat."], "anaphora"),
         ("Since the school added breakfast, attendance rose to 95 percent.", ["A statistic and cause-effect reasoning."], "logos")],
        ["Labeling any number as logos even when it is used only to shock (that can be pathos).", "Confusing anaphora with ordinary repetition anywhere in a sentence.",
         "Thinking rhetoric is always dishonest; it can support a strong, fair argument."])
    faq = [("Can one sentence use more than one appeal?", "Yes. A doctor sharing a moving story uses ethos and pathos together. Look for the main appeal."),
           ("Why should I study rhetoric?", "It helps you notice how ads, speeches and articles try to persuade you, and helps you write persuasively."),
           ("Where do the words ethos, pathos and logos come from?", "From ancient Greek. Aristotle described them as the three ways to persuade an audience.")]
    return dict(code="RI.9-10.6", std="Determine an author’s point of view or purpose in a text and analyze how an author uses rhetoric to advance that point of view or purpose.",
                title="Rhetoric: Ethos, Pathos, Logos and Rhetorical Devices", short="Rhetorical appeals",
                meta="Free Grades 9–10 rhetoric worksheets: identify ethos, pathos and logos, and rhetorical devices such as rhetorical questions, anaphora, antithesis and analogy. 100 questions with answers (Common Core RI.9-10.6).",
                kb="Credibility, emotion or logic?", ks="Persuasive writers appeal to trust (ethos), feelings (pathos) and reasoning (logos), and use devices to make ideas stick.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ fallacious reasoning (RI.9-10.8)
FALL9 = {"straw man": ["My opponent wants to reduce the football budget. Clearly she hates sports and wants our school to have no teams at all.",
                       "Supporters of the bike lane want to ban cars from the city entirely.",
                       "You think we should have less homework? So you think students should never learn anything at home.",
                       "The council member suggested shorter store hours on holidays, so he obviously wants to destroy local businesses.",
                       "People who want stricter fishing limits just want everyone to stop eating fish forever.",
                       "My brother said the movie was a little long, so he must think it was the worst film ever made."],
         "slippery slope": ["If we let students use calculators on one quiz, soon nobody will be able to add two numbers.",
                            "If the town allows one food truck downtown, restaurants will close, and soon the whole street will be empty.",
                            "If you skip one practice, you’ll skip them all, then quit the team and never finish anything in life.",
                            "If we raise the price of lunch by ten cents, students will stop eating and grades will collapse.",
                            "Once we let people bring dogs to the park, it will be overrun with every kind of animal.",
                            "If we let him stay up late tonight, he will never go to bed on time again and will fail school."],
         "circular reasoning": ["This book is the best because no other book is better.", "The coach is always right because he never makes mistakes.",
                                "You can trust this news site because it says it is trustworthy.", "Our product is popular because so many people like it.",
                                "She is a great leader because she leads so well.", "Smoking is harmful because it is bad for you."],
         "false cause": ["I wore my lucky socks, and we won, so the socks made us win.", "Ice cream sales and sunburns rise together, so ice cream causes sunburns.",
                         "The new principal arrived in August, and test scores rose in May, so she raised the scores by herself.",
                         "Every time I wash my car, it rains, so washing my car causes rain.",
                         "After the town painted the bridge blue, accidents dropped, so blue paint prevents accidents.",
                         "I got a cold the day after I went swimming, so swimming gives you colds."],
         "red herring": ["Why worry about the river pollution when there are so many potholes downtown?",
                         "Sure, I forgot my homework, but did you see how messy the classroom is?",
                         "The senator was asked about her vote on taxes and answered by talking about her love of baseball.",
                         "Critics question the factory’s safety record, but the factory donates to the local zoo.",
                         "Yes, the new phone overheats, but look at all the cool colors it comes in.",
                         "Instead of explaining the budget mistake, the mayor talked about the parade he organized."],
         "false authority": ["My favorite singer says this vitamin cures colds, so it must work.",
                             "A famous quarterback recommends this bank, so it must have the best rates.",
                             "The movie star says the new diet is healthy, so doctors must be wrong about it.",
                             "My uncle, who fixes cars, says the new bridge design is unsafe, so it must be.",
                             "A popular gamer said climate science is fake, and he has millions of followers.",
                             "The actor who played a doctor on TV says this cough syrup is the best medicine."]}
F9_E = {"straw man": "A <b>straw man</b> twists an opponent’s argument into a weaker or extreme version that is easy to attack.",
        "slippery slope": "A <b>slippery slope</b> claims one small step will lead to a chain of extreme results without proof.",
        "circular reasoning": "<b>Circular reasoning</b> uses the claim itself as the reason, so nothing is proved.",
        "false cause": "A <b>false cause</b> assumes that because one thing happened before or with another, it caused it.",
        "red herring": "A <b>red herring</b> changes the subject to distract from the real issue.",
        "false authority": "A <b>false authority</b> relies on someone who is famous or popular but not an expert on the topic."}
F9_WHY = {"straw man": "It misrepresents the other side’s position.", "slippery slope": "It predicts an extreme chain of events without evidence.",
          "circular reasoning": "It repeats the claim instead of giving a reason.", "false cause": "It mistakes timing or coincidence for cause.",
          "red herring": "It distracts from the issue being discussed.", "false authority": "It trusts someone who is not an expert on the topic."}
F9_ALL = [(k, s) for k, v in FALL9.items() for s in v]


def u_fallacies(U, P):
    R = U.R
    keys = list(FALL9)

    def m_id():
        k, s = R.choice(F9_ALL)
        return item("Which fallacy does this argument use?<br>%s" % q(s), k, R.sample([x for x in keys if x != k], 3), F9_E[k])

    def m_pick():
        k = R.choice(keys)
        good = R.choice(FALL9[k])
        o = R.sample([x for x in keys if x != k], 3)
        return item("Which argument is an example of <b>%s</b>?" % k, good, [R.choice(FALL9[x]) for x in o], F9_E[k])

    def m_why():
        k, s = R.choice(F9_ALL)
        o = R.sample([x for x in keys if x != k], 3)
        return item("What is wrong with this reasoning?<br>%s" % q(s), F9_WHY[k], [F9_WHY[x] for x in o], "This is %s. %s" % (k, F9_E[k]))

    sets = U.sets([
        ("Name the fallacy", [(m_id, 20)]),
        ("Which argument shows it?", [(m_pick, 20)]),
        ("What is wrong with the reasoning?", [(m_why, 20)]),
        ("More practice", [(m_why, 8), (m_pick, 6), (m_id, 6)]),
        ("Mixed practice", [(m_why, 6), (m_pick, 7), (m_id, 7)]),
    ])
    body = lesson(
        "<p>A <b>fallacy</b> is reasoning that sounds convincing but does not hold up. Spotting fallacies helps you judge whether an argument is sound.</p>"
        "<ul><li><b>Straw man</b>: twists the other side’s view.</li><li><b>Slippery slope</b>: one step leads to disaster, with no proof.</li>"
        "<li><b>Circular reasoning</b>: the reason repeats the claim.</li><li><b>False cause</b>: before or together does not mean because.</li>"
        "<li><b>Red herring</b>: changes the subject.</li><li><b>False authority</b>: a famous person who is not an expert.</li></ul>",
        [("I wore my lucky socks, and we won, so the socks made us win.", ["The win came after the socks, but nothing shows the socks caused it."], "false cause"),
         ("This book is the best because no other book is better.", ["The reason just restates the claim."], "circular reasoning")],
        ["Calling every weak argument a straw man; check whether it misstates someone’s view.", "Confusing a red herring with a straw man.",
         "Accepting a celebrity’s opinion on a topic outside their expertise."])
    faq = [("Can a fallacy have a true conclusion?", "Yes. The conclusion may happen to be true, but the reasoning does not prove it."),
           ("Is every prediction a slippery slope?", "No. A prediction with evidence for each step can be reasonable. The fallacy is skipping the evidence."),
           ("Why learn the names?", "Names help you notice patterns quickly in ads, debates and social media posts.")]
    return dict(code="RI.9-10.8", std="Delineate and evaluate the argument and specific claims in a text, assessing whether the reasoning is valid and the evidence is relevant and sufficient; identify false statements and fallacious reasoning.",
                title="Fallacious Reasoning", short="Logical fallacies",
                meta="Free Grades 9–10 argument worksheets on logical fallacies: straw man, slippery slope, circular reasoning, false cause, red herring and false authority. 100 questions with answers (Common Core RI.9-10.8).",
                kb="Does the reasoning hold up?", ks="Straw man, slippery slope, circular reasoning, false cause, red herring and false authority sound convincing but prove nothing.",
                body=body, faq=faq, sets=sets)


UNITS = [("story-structure", 9, u_structure), ("tone-and-word-choice", 10, u_tone),
         ("rhetorical-appeals", 11, u_rhetoric), ("logical-fallacies", 12, u_fallacies)]
