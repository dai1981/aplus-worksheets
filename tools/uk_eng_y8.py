# -*- coding: utf-8 -*-
"""UK English Year 8 (KS3 programme of study: reading, writing, grammar and vocabulary). All examples written for this site."""
from uk_ks3e import cu, bu, L

# ------------------------------------------------------------ 1. persuasive techniques
PER = [(s, "rhetorical question") for s in ["Do we really want our parks covered in litter?", "Who would say no to a free day off?", "How many more animals must suffer?",
                                            "Isn’t it time we listened to young people?", "Why should we pay more for less?", "Can anyone honestly say this is fair?", "What kind of world do we want to leave behind?"]] + \
      [(s, "rule of three") for s in ["Our town is clean, safe and friendly.", "This phone is fast, light and affordable.", "We need courage, kindness and patience.",
                                      "Read it, love it, share it.", "The hotel is quiet, comfortable and close to the beach.", "Learn more, earn more, achieve more.", "It is cheap, quick and easy."]] + \
      [(s, "emotive language") for s in ["Helpless puppies are left shivering in the cold.", "The heartbroken family lost everything.", "Innocent children are going hungry tonight.",
                                         "The cruel decision has devastated the village.", "Terrified wildlife is fleeing the flames.", "Lonely pensioners sit alone for days.", "This shocking waste is a disgrace."]] + \
      [(s, "direct address") for s in ["You can make a difference today.", "Imagine how you would feel.", "Your vote really matters.", "You deserve better than this.",
                                       "Ask yourself what you would do.", "You owe it to your family.", "This offer is just for you."]] + \
      [(s, "facts and statistics") for s in ["Over 70% of pupils want a longer lunch.", "Every year, 8 million tonnes of plastic enter the sea.", "Three in four people support the plan.",
                                             "The scheme has saved £2 million so far.", "Sales have doubled since March.", "One in five teenagers sleeps less than seven hours.", "Studies show that reading daily improves memory."]] + \
      [(s, "repetition") for s in ["We will not give up. We will not give in.", "Never, never, never accept second best.", "Change is coming. Change is needed. Change is now.",
                                   "It is wrong. It is unfair. It is wrong for everyone.", "Again and again and again, we were ignored.", "Every child, every school, every town deserves this.",
                                   "Stop the waste. Stop it today."]]
D_PER = {"rhetorical question": "a question asked for effect, not for an answer.", "rule of three": "a list of three words or phrases for impact.",
         "emotive language": "words chosen to make the reader feel strong emotions.", "direct address": "speaking to the reader as ‘you’.",
         "facts and statistics": "numbers and evidence that make an argument seem reliable.", "repetition": "repeating a word or phrase for emphasis."}

# ------------------------------------------------------------ 2. tone and mood
TONE = [(s, "tense") for s in ["Her breath caught. Somewhere behind her, a floorboard creaked.", "The clock ticked. Nobody moved.", "He had ten seconds to cut the right wire.",
                               "The footsteps stopped right outside the door.", "Every shadow seemed to hide something.", "The rope began to fray."]] + \
       [(s, "joyful") for s in ["Laughter rang out as the children splashed in the sunlit sea.", "Balloons bobbed and music filled the bright hall.", "She twirled across the meadow, singing.",
                                "The crowd cheered as the bride and groom danced.", "Sunshine poured through the window on the first day of the holidays.", "The puppy leapt into his arms, tail wagging wildly."]] + \
       [(s, "melancholy") for s in ["The empty swing moved slowly in the grey wind.", "He packed the last of his father’s books in silence.", "Rain ran down the window like tears.",
                                    "The old dog lay by the door, waiting for someone who would never come.", "Faded photographs lined the dusty shelf.", "She walked home alone through the fallen leaves."]] + \
       [(s, "mysterious") for s in ["A light flickered in the window of the house that had been empty for years.", "Nobody knew where the stranger had come from.",
                                    "The letter was signed with a single letter: M.", "Strange symbols were carved into the ancient door.", "The key fitted no lock in the house.",
                                    "Each night, the same tune drifted from the locked room."]] + \
       [(s, "peaceful") for s in ["The lake lay still beneath a pale pink sky.", "Bees drifted lazily between the lavender.", "Snow fell softly on the sleeping village.",
                                  "A gentle breeze stirred the long grass.", "The cat dozed in a warm patch of sunlight.", "Waves lapped quietly against the shore."]] + \
       [(s, "humorous") for s in ["The goat ate the headteacher’s hat during assembly.", "Uncle Ted tried to dance and knocked over the cake.", "The parrot shouted ‘Homework!’ every time I sat down.",
                                  "My little brother wore his pants on his head to the shop.", "The magician pulled a sock out of his hat instead of a rabbit.", "Dad got stuck in the cat flap."]]
D_TONE = {"tense": "full of suspense and worry about what will happen.", "joyful": "full of happiness and celebration.", "melancholy": "sad and thoughtful.",
          "mysterious": "strange and puzzling, making you want to find out more.", "peaceful": "calm and quiet.", "humorous": "funny and light-hearted."}

# ------------------------------------------------------------ 3. structural devices
STR = [(s, "flashback") for s in ["The story jumps back to the narrator’s childhood.", "Halfway through, we see what happened ten years earlier.", "A memory takes the character back to the day of the fire.",
                                  "The narrator remembers her first day at school.", "A chapter set in the past explains why the brothers argued.", "We return to the night before the crash."]] + \
      [(s, "foreshadowing") for s in ["Early on, a character mentions that the bridge is unsafe.", "A crow sits on the roof the night before the bad news.", "The hero ignores a warning that later comes true.",
                                      "A small crack in the dam is described in chapter one.", "The opening hints that someone will not survive.", "A storm is forecast at the start of the story."]] + \
      [(s, "cliffhanger") for s in ["The chapter ends as the door begins to open.", "The episode stops just as the car skids off the road.", "We never find out what was in the letter until the next book.",
                                    "The section ends with a scream.", "The final line reveals the villain is her uncle.", "The chapter closes with the rope snapping."]] + \
      [(s, "in medias res") for s in ["The story begins in the middle of a sword fight.", "The opening line drops us into a car chase.", "We meet the hero as she is falling from a plane.",
                                      "The novel starts during the final round of a race.", "The first page begins mid-argument.", "The story opens as the ship is sinking."]] + \
      [(s, "cyclical structure") for s in ["The story ends in the same place it began.", "The final line repeats the first line.", "The character returns to the same bench at the end.",
                                           "The poem finishes with the image it opened with.", "The novel ends on the same train journey that started it.", "The last scene mirrors the first scene."]] + \
      [(s, "dual narrative") for s in ["Chapters switch between two characters’ points of view.", "One storyline is set in 1940 and another in the present day.",
                                       "The book alternates between a mother’s diary and her daughter’s letters.", "Two narrators tell the same events differently.",
                                       "The story follows two strangers until their paths meet.", "Odd chapters follow the detective; even chapters follow the thief."]]
D_STR = {"flashback": "a scene that goes back in time.", "foreshadowing": "hints about what will happen later.", "cliffhanger": "an ending that leaves the reader in suspense.",
         "in medias res": "starting a story in the middle of the action.", "cyclical structure": "ending where the story began.", "dual narrative": "two storylines or narrators told side by side."}

# ------------------------------------------------------------ 4. characterisation
CHA = [(s, "speech") for s in ["“I don’t need anyone’s help,” she snapped.", "“Please, take my seat,” he said with a smile.", "“Whatever,” Kai muttered, rolling his eyes.",
                               "“We can do this together,” she whispered.", "“Out of my way!” roared the captain.", "“I’m sorry – it was my fault,” Sam admitted."]] + \
      [(s, "actions") for s in ["He shared his last sandwich with the new boy.", "She slammed the door and stormed upstairs.", "Without a word, he picked up the litter.",
                                "She checked the lock three times before leaving.", "He kicked the bin across the playground.", "She quietly paid for the old man’s shopping."]] + \
      [(s, "appearance") for s in ["His shirt was creased and his shoes were caked in mud.", "She wore a spotless uniform and polished shoes.", "Deep lines were carved into his forehead.",
                                   "Her hands were rough and scarred from years of work.", "His eyes were cold and grey as stone.", "A bright scarf flowed behind her as she walked."]] + \
      [(s, "thoughts and feelings") for s in ["Inside, she was terrified that nobody would like her.", "He secretly wished he had never come.", "She felt a stab of jealousy when her friend won.",
                                              "He wondered whether his father was proud of him.", "Guilt gnawed at her all night.", "He told himself he did not care, but he did."]] + \
      [(s, "others’ reactions") for s in ["Whenever he entered, the room fell silent.", "The younger children always ran to her for help.", "People crossed the road to avoid him.",
                                          "The teachers trusted her completely.", "Even the dog hid when Uncle Frank arrived.", "Everyone laughed at his jokes, even the bad ones."]] + \
      [(s, "direct description") for s in ["Mrs Bright was the kindest woman in the village.", "Tom was lazy and selfish.", "The new teacher was strict but fair.",
                                           "Ruby was the bravest girl in the class.", "The mayor was a greedy man.", "Old Joe was patient and wise."]]
D_CHA = {"speech": "what the character says and how they say it.", "actions": "what the character does.", "appearance": "how the character looks.",
         "thoughts and feelings": "what is going on inside the character’s head.", "others’ reactions": "how other characters respond to them.",
         "direct description": "the narrator tells us plainly what the character is like."}

# ------------------------------------------------------------ 5. sentence functions
FUN = [(s, "declarative") for s in ["The museum closes at six.", "Wolves once lived in Britain.", "I finished my essay last night.", "The tide is coming in.", "Our cat is called Biscuit.",
                                    "The bridge was built by the Romans.", "Mia plays the trumpet.", "It snowed heavily in January.", "The train is late again.", "Bees can see ultraviolet light."]] + \
      [(s, "interrogative") for s in ["Where did you put the keys?", "Have you finished your homework?", "Why is the sky blue?", "Who left the gate open?", "Is it going to rain?",
                                      "How does a rainbow form?", "Can you hear that noise?", "When does the film start?", "Did anyone see the fox?", "Which path should we take?"]] + \
      [(s, "imperative") for s in ["Close the door behind you.", "Turn left at the church.", "Please hand in your work by Friday.", "Stir the sauce gently.", "Don’t touch the wire!",
                                   "Read the question carefully.", "Switch off your phones.", "Take two tablets with water.", "Line up quietly.", "Mix the flour and butter."]] + \
      [(s, "exclamative") for s in ["What a fantastic performance that was!", "How beautiful the garden looks!", "What a mess you have made!", "How quickly the year has gone!",
                                    "What an amazing view!", "How brave she was!", "What a strange thing to say!", "How tall you have grown!", "What a wonderful surprise!", "How cold it is today!"]]
D_FUN = {"declarative": "a statement that gives information.", "interrogative": "a question.", "imperative": "a command or instruction.",
         "exclamative": "a sentence that starts with What or How and expresses strong feeling."}

# ------------------------------------------------------------ 6. sentence openers
OPN = [(s, "-ing opener") for s in ["Running through the rain, Leo finally reached the station.", "Shaking with fear, she opened the box.", "Glancing over his shoulder, the thief slipped away.",
                                    "Laughing loudly, the twins raced downstairs.", "Holding her breath, Amy dived under the water.", "Whistling softly, the farmer walked home."]] + \
      [(s, "-ed opener") for s in ["Exhausted, the climbers collapsed into their tents.", "Terrified by the noise, the horse bolted.", "Determined to win, Priya trained every day.",
                                   "Surrounded by trees, the cottage was almost hidden.", "Amazed, we stared at the giant crater.", "Delighted with the result, the team celebrated."]] + \
      [(s, "adverb opener") for s in ["Slowly, the door creaked open.", "Suddenly, the lights went out.", "Carefully, he lifted the injured bird.", "Silently, the fox crept closer.",
                                      "Nervously, she stepped onto the stage.", "Eventually, the storm passed."]] + \
      [(s, "prepositional opener") for s in ["Under the bed, there was a forgotten shoebox.", "Across the valley, a church bell rang.", "Behind the waterfall lay a hidden cave.",
                                             "Beyond the hills, smoke was rising.", "Beneath the ice, fish swam slowly.", "Above the city, the moon glowed."]] + \
      [(s, "subordinate clause opener") for s in ["Although she was tired, Mia kept running.", "When the bell rang, the hall emptied.", "If you listen closely, you can hear the sea.",
                                                  "Because the road was flooded, we turned back.", "As the sun set, the bats appeared.", "While Dad cooked, we laid the table."]] + \
      [(s, "simile opener") for s in ["Like a ghost, the mist drifted across the field.", "As fast as lightning, the cat leapt onto the wall.", "Like a statue, the guard stood still.",
                                      "As quiet as a mouse, she crept past the door.", "Like an angry bull, the wind charged at the house.", "As cold as ice, his voice cut through the room."]]
D_OPN = {"-ing opener": "a sentence that starts with a verb ending in -ing.", "-ed opener": "a sentence that starts with a past participle or an adjective ending in -ed.",
         "adverb opener": "a sentence that starts with an adverb, often ending in -ly.", "prepositional opener": "a sentence that starts with a preposition phrase showing where.",
         "subordinate clause opener": "a sentence that starts with a subordinate clause.", "simile opener": "a sentence that starts with a simile."}

# ------------------------------------------------------------ 7. drama terms
DRA = [(s, "soliloquy") for s in ["A character alone on stage speaks their thoughts aloud.", "Hamlet speaks alone about whether to live or die.", "No other character can hear this speech.",
                                  "It lets the audience see a character’s true feelings.", "The character talks to themselves, not to anyone else.", "A villain alone on stage reveals a secret plan."]] + \
      [(s, "aside") for s in ["A character turns and says a short line only the audience can hear.", "Other characters on stage pretend not to hear this remark.",
                              "A quick comment shared with the audience during a scene.", "The servant mutters a joke to the audience behind his master’s back.",
                              "A brief remark that reveals a secret while others are present.", "It is usually just one or two lines."]] + \
      [(s, "monologue") for s in ["One character gives a long speech to other characters.", "A king delivers a long speech to his soldiers.", "A long speech by one person, heard by others on stage.",
                                  "The lawyer speaks at length to the court.", "A single actor speaks for several minutes while others listen.", "A character tells a long story to the group."]] + \
      [(s, "stage direction") for s in ["(She exits, slamming the door.)", "Instructions in the script telling actors how to move.", "(Thunder. Enter three witches.)",
                                        "Italic notes describing the set and lighting.", "(He sits down slowly.)", "(Lights fade to black.)"]] + \
      [(s, "dramatic irony") for s in ["The audience knows the drink is poisoned, but the character does not.", "We know the twins have swapped places, but their parents do not.",
                                       "The audience knows the hero is alive, but his friends think he is dead.", "We know the letter is a fake; the king believes it.",
                                       "The audience sees the thief hide behind the curtain, but the guard does not.", "We know the party is a trap, but the guests do not."]] + \
      [(s, "prologue") for s in ["An opening speech that introduces the story before the play begins.", "A chorus explains the setting at the very start.",
                                 "It comes before the first act.", "It can tell the audience how the play will end.", "A short introduction spoken to the audience at the start.",
                                 "It sets the scene before the action begins."]]
D_DRA = {"soliloquy": "a speech by a character alone on stage, sharing their thoughts.", "aside": "a short remark to the audience that other characters do not hear.",
         "monologue": "a long speech by one character to others on stage.", "stage direction": "an instruction in the script about movement, sound or setting.",
         "dramatic irony": "when the audience knows something a character does not.", "prologue": "an opening speech before the main action of a play."}

# ------------------------------------------------------------ 8. Shakespeare’s language
SH = [(s, "you") for s in ["[Thou] art my dearest friend.", "I love [thee] more than words can say.", "Where art [thou] going so late?", "Hear me, [ye] people of the town.", "I give [thee] my word."]] + \
     [(s, "your") for s in ["[Thy] father waits outside.", "Is this [thine] own sword?", "[Thy] face is pale.", "Speak [thy] mind.", "I am [thine] forever."]] + \
     [(s, "why") for s in ["[Wherefore] dost thou weep?", "[Wherefore] are you so sad?", "[Wherefore] did he leave?", "Tell me [wherefore] you came.", "[Wherefore] should I listen?"]] + \
     [(s, "before") for s in ["I shall return [ere] nightfall.", "[Ere] the sun sets, we ride.", "He will be gone [ere] morning.", "Finish this [ere] he arrives.", "I knew him [ere] he was king."]] + \
     [(s, "listen") for s in ["[Hark]! Who goes there?", "[Hark], the bells are ringing.", "[Hark] how the wind howls.", "[Hark]! I hear footsteps.", "[Hark], someone knocks."]] + \
     [(s, "please") for s in ["[Prithee], tell me your name.", "[Prithee], sit with me.", "Come, [prithee], be quick.", "[Prithee], forgive me.", "[Prithee], speak no more."]] + \
     [(s, "has") for s in ["He [hath] a kind heart.", "She [hath] left the castle.", "[Hath] the messenger arrived?", "The king [hath] spoken.", "Thy brother [hath] returned."]] + \
     [(s, "does") for s in ["The lady [doth] protest too much.", "How [doth] the garden grow?", "He [doth] not know the truth.", "[Doth] she love me?", "Time [doth] fly."]] + \
     [(s, "soon") for s in ["I will come [anon].", "[Anon], the storm will pass.", "The guests arrive [anon].", "We shall meet [anon].", "Supper will be served [anon]."]]
D_SH = {"you": "thou, thee or ye", "your": "thy or thine", "why": "wherefore", "before": "ere", "listen": "hark", "please": "prithee", "has": "hath",
        "does": "doth", "soon": "anon"}

# ------------------------------------------------------------ 9. commonly confused words
CON = [("Don’t ___ your ticket on the way home.", "lose", ["loose", "loss", "lost"], "<b>lose</b> = misplace. <b>loose</b> = not tight."),
       ("My front tooth is ___.", "loose", ["lose", "loss", "lost"], "<b>loose</b> = not tight. <b>lose</b> = misplace."),
       ("You should ___ told me earlier.", "have", ["of", "off", "had"], "Write should <b>have</b> (should’ve), never should of."),
       ("We could ___ won if we had trained harder.", "have", ["of", "off", "had"], "Write could <b>have</b>, never could of."),
       ("My bag is heavier ___ yours.", "than", ["then", "that", "thin"], "<b>than</b> compares. <b>then</b> is about time."),
       ("We had lunch, and ___ we went swimming.", "then", ["than", "them", "there"], "<b>then</b> = next. <b>than</b> compares."),
       ("___ going to love this film.", "You’re", ["Your", "Yore", "You"], "<b>you’re</b> = you are."),
       ("Is this ___ coat?", "your", ["you’re", "yore", "you"], "<b>your</b> shows belonging."),
       ("The dog wagged ___ tail.", "its", ["it’s", "its’", "it"], "<b>its</b> shows belonging (no apostrophe)."),
       ("___ going to rain later.", "It’s", ["Its", "Its’", "It"], "<b>it’s</b> = it is."),
       ("___ were you last night?", "Where", ["Were", "We’re", "Wear"], "<b>where</b> asks about place."),
       ("___ going to the beach tomorrow.", "We’re", ["Were", "Where", "Wear"], "<b>we’re</b> = we are."),
       ("They ___ late for the concert.", "were", ["where", "we’re", "wear"], "<b>were</b> is the past of are."),
       ("I ___ a new jacket in the sale.", "bought", ["brought", "brough", "boughted"], "<b>bought</b> = paid for. <b>brought</b> = carried."),
       ("She ___ cakes to the party.", "brought", ["bought", "brung", "bringed"], "<b>brought</b> = carried along. <b>bought</b> = paid for."),
       ("___ teacher is very strict.", "Our", ["Are", "Hour", "Or"], "<b>our</b> shows belonging."),
       ("Where ___ my shoes?", "are", ["our", "hour", "or"], "<b>are</b> is a verb."),
       ("The pipes are made of ___.", "lead", ["led", "lid", "leed"], "<b>lead</b> (rhymes with bed) is a metal."),
       ("The guide ___ us through the caves.", "led", ["lead", "lid", "leaded"], "<b>led</b> is the past of lead (to guide)."),
       ("Take a deep ___.", "breath", ["breathe", "breth", "breathes"], "<b>breath</b> is the noun. <b>breathe</b> is the verb."),
       ("Remember to ___ slowly.", "breathe", ["breath", "breth", "breathed"], "<b>breathe</b> is the verb. <b>breath</b> is the noun."),
       ("I ate ___ much cake.", "too", ["to", "two", "tow"], "<b>too</b> = more than enough."),
       ("We are going ___ the cinema.", "to", ["too", "two", "tow"], "<b>to</b> shows direction."),
       ("The sea was very ___ today.", "calm", ["come", "clam", "cam"], "<b>calm</b> means still and quiet."),
       ("I ___ my homework this morning.", "did", ["done", "doed", "dun"], "Use <b>did</b> on its own; use done after have: I have done."),
       ("Which ___ is closer?", "one", ["won", "own", "on"], "<b>one</b> is a number or a single thing."),
       ("Our team ___ the trophy.", "won", ["one", "own", "wan"], "<b>won</b> is the past of win."),
       ("The cake was ___ by my sister.", "eaten", ["ate", "eated", "eat"], "After was, use <b>eaten</b>."),
       ("I ___ the answer straight away.", "knew", ["new", "know", "knowed"], "<b>knew</b> is the past of know."),
       ("She has a ___ phone.", "new", ["knew", "now", "knee"], "<b>new</b> = not old."),
       ("Please ___ me your pen.", "lend", ["borrow", "loan me", "lent"], "You <b>lend</b> something to someone; you borrow something from someone."),
       ("Can I ___ your pen?", "borrow", ["lend", "borrowed", "lent"], "You <b>borrow</b> from someone; they lend to you."),
       ("The weather ___ our plans.", "affected", ["effected", "afected", "affects"], "<b>affect</b> is usually the verb."),
       ("The storm had a huge ___ on the town.", "effect", ["affect", "efect", "effects"], "<b>effect</b> is usually the noun."),
       ("There were ___ people at the match than last week.", "fewer", ["less", "lesser", "few"], "Use <b>fewer</b> with things you can count."),
       ("I drink ___ fizzy juice now.", "less", ["fewer", "lesser", "few"], "Use <b>less</b> with things you cannot count."),
       ("Everyone ___ Sam came to the party.", "except", ["accept", "expect", "excess"], "<b>except</b> = apart from."),
       ("Please ___ this small gift.", "accept", ["except", "expect", "access"], "<b>accept</b> = take or agree to."),
       ("We walked ___ the old mill.", "past", ["passed", "pasted", "pass"], "<b>past</b> = beyond, going by."),
       ("She ___ her driving test.", "passed", ["past", "pased", "passt"], "<b>passed</b> is a verb."),
       ("Turn off the ___ when you leave.", "lights", ["lights’", "light’s", "lightes"], "A simple plural needs no apostrophe."),
       ("I could ___ the sea from my window.", "see", ["sea", "seen", "saw"], "<b>see</b> = look."),
       ("The boat sailed across the ___.", "sea", ["see", "seas’", "sees"], "<b>sea</b> = salt water."),
       ("He felt ___ after the race.", "weak", ["week", "wake", "wick"], "<b>weak</b> = not strong."),
       ("We have a test next ___.", "week", ["weak", "wake", "wick"], "<b>week</b> = seven days."),
       ("The house was ___ quiet.", "quite", ["quiet", "quit", "quiete"], "<b>quite</b> = fairly."),
       ("Please be ___ in the exam hall.", "quiet", ["quite", "quit", "quieter"], "<b>quiet</b> = not noisy.")]
CON = [c for c in CON if c[1] not in ("calm", "lights")]

UNITS = [
    ("persuasive-techniques", 1, cu("W", "Recognise and use persuasive techniques in non-fiction writing (KS3 reading and writing).",
        "Persuasive Techniques", "Persuasive techniques", "Free Year 8 worksheets on persuasive techniques: rhetorical questions, the rule of three, emotive language, direct address, statistics and repetition. 100 questions with answers.",
        "Persuasion works on head and heart", "Rhetorical questions, the rule of three, emotive language, direct address, statistics and repetition make the reader agree.",
        L("<ul><li><b>Rhetorical question</b>: Do we really want this?</li><li><b>Rule of three</b>: clean, safe and friendly</li><li><b>Emotive language</b>: helpless, heartbroken</li>"
          "<li><b>Direct address</b>: You can make a difference.</li><li><b>Facts and statistics</b>: Over 70% …</li><li><b>Repetition</b>: We will not give up. We will not give in.</li></ul>",
          [("Innocent children are going hungry tonight.", ["‘Innocent’ and ‘hungry’ make us feel pity."], "emotive language")],
          ["Naming a technique without explaining how it affects the reader.", "Calling any list a rule of three – it needs three parts for impact."]),
        [("What is a rhetorical question?", "A question that does not need an answer; it makes the reader think."), ("Why use statistics?", "They make an argument sound reliable.")],
        PER, D_PER, {"id": "Which persuasive technique is used?", "find": "Which sentence uses {L}?", "odd": "Which sentence does <b>not</b> use {L}?",
                     "def": "Which technique is {D}", "mean": "What does {L} mean?"})),
    ("tone-and-mood", 2, cu("R", "Analyse how writers create tone and mood through word choice (KS3 reading).",
        "Tone and Mood", "Tone and mood", "Free Year 8 worksheets on tone and mood: tense, joyful, melancholy, mysterious, peaceful and humorous writing. 100 questions with answers.",
        "Word choice creates atmosphere", "Look at the verbs, adjectives and sentence lengths to decide whether a passage feels tense, joyful, sad or calm.",
        L("<p><b>Mood</b> is the feeling a passage creates; <b>tone</b> is the writer’s attitude. Look closely at word choice and sentence length.</p>"
          "<ul><li><b>Tense</b>: short sentences, sounds in the dark</li><li><b>Melancholy</b>: grey, empty, silence</li><li><b>Peaceful</b>: still, gentle, softly</li></ul>",
          [("The clock ticked. Nobody moved.", ["Short sentences and silence build suspense."], "tense")], ["Describing the plot instead of the feeling.", "Ignoring sentence length."]),
        [("What is the difference between tone and mood?", "Tone is the writer’s attitude; mood is how the reader feels."),
         ("How do short sentences change mood?", "They speed up the pace and can create tension.")],
        TONE, D_TONE, {"id": "Which mood does this sentence create?", "find": "Which sentence creates a {L} mood?", "odd": "Which sentence does <b>not</b> create a {L} mood?",
                       "def": "Which mood is {D}", "mean": "What is a {L} mood?"})),
    ("structural-devices", 3, cu("R", "Analyse how writers structure texts, including flashback, foreshadowing and cliffhangers (KS3 reading).",
        "Structure: Flashback, Foreshadowing and Cliffhangers", "Structural devices", "Free Year 8 worksheets on structure: flashback, foreshadowing, cliffhanger, in medias res, cyclical structure and dual narrative. 100 questions with answers.",
        "How a story is built changes how it feels", "Flashbacks go back in time, foreshadowing hints at the future, and cliffhangers keep you reading.",
        L("<ul><li><b>Flashback</b>: goes back in time</li><li><b>Foreshadowing</b>: hints at later events</li><li><b>Cliffhanger</b>: ends in suspense</li>"
          "<li><b>In medias res</b>: starts in the middle of the action</li><li><b>Cyclical</b>: ends where it began</li><li><b>Dual narrative</b>: two storylines</li></ul>",
          [("A small crack in the dam is described in chapter one.", ["It hints at a later disaster."], "foreshadowing")], ["Mixing up flashback (past) and foreshadowing (future hints)."]),
        [("Why use in medias res?", "It grabs the reader’s attention straight away."), ("What does cyclical structure suggest?", "Often that nothing has changed, or that a journey is complete.")],
        STR, D_STR, {"id": "Which structural device is described?", "find": "Which is an example of {L}?", "odd": "Which is <b>not</b> an example of {L}?",
                     "def": "Which device is {D}", "mean": "What does {L} mean?"}, quote=False)),
    ("characterisation", 4, cu("R", "Analyse how writers present characters through speech, actions, appearance, thoughts and others’ reactions (KS3 reading).",
        "Characterisation: Show, Don’t Tell", "Characterisation", "Free Year 8 worksheets on characterisation: speech, actions, appearance, thoughts, other characters’ reactions and direct description. 100 questions with answers.",
        "Show, don’t tell", "Writers reveal characters through what they say, do, look like and think, and how others react to them.",
        L("<p>Writers <b>show</b> what a character is like rather than just telling us.</p><ul><li>Speech: <i>“Whatever,” Kai muttered.</i></li><li>Actions: <i>He shared his last sandwich.</i></li>"
          "<li>Appearance: <i>His shirt was creased.</i></li><li>Thoughts: <i>Inside, she was terrified.</i></li><li>Others’ reactions: <i>The room fell silent.</i></li><li>Direct description: <i>Tom was lazy.</i></li></ul>",
          [("People crossed the road to avoid him.", ["We learn about him through other people."], "others’ reactions")], ["Only noticing direct description.", "Forgetting that how something is said matters too."]),
        [("What does ‘show, don’t tell’ mean?", "Let the reader work out a character from details, rather than stating it."),
         ("Is direct description bad?", "No, but showing is often more powerful.")],
        CHA, D_CHA, {"id": "How is the character presented here?", "find": "Which sentence presents a character through {L}?", "odd": "Which sentence does <b>not</b> use {L}?",
                     "def": "Which method shows {D}", "mean": "What is characterisation through {L}?"})),
    ("sentence-functions", 5, cu("G", "Identify declarative, interrogative, imperative and exclamative sentences (KS3 grammar and vocabulary).",
        "Sentence Functions", "Sentence functions", "Free Year 8 worksheets on declarative, interrogative, imperative and exclamative sentences. 100 KS3 grammar questions with answers.",
        "State, ask, command or exclaim", "Declaratives state, interrogatives ask, imperatives command and exclamatives start with What or How.",
        L("<ul><li><b>Declarative</b>: The museum closes at six.</li><li><b>Interrogative</b>: Where did you put the keys?</li><li><b>Imperative</b>: Close the door.</li>"
          "<li><b>Exclamative</b>: What a fantastic performance!</li></ul>", [("Don’t touch the wire!", ["It is a command, even with !"], "imperative")],
          ["Thinking every sentence with ! is exclamative.", "Missing that an imperative starts with a verb."]),
        [("Why use imperatives?", "To give instructions or commands, for example in recipes."), ("Can a declarative end with !?", "Yes, but it is still a statement.")],
        FUN, D_FUN, {"id": "What is the function of this sentence?", "find": "Which sentence is {L}?", "odd": "Which sentence is <b>not</b> {L}?",
                     "def": "Which function is {D}", "mean": "What is a {L} sentence?"})),
    ("sentence-openers", 6, cu("W", "Vary sentence openers for effect in writing (KS3 writing).",
        "Sentence Openers for Effect", "Sentence openers", "Free Year 8 worksheets on sentence openers: -ing, -ed, adverb, prepositional, subordinate clause and simile openers. 100 questions with answers.",
        "Vary how your sentences begin", "Start with an -ing verb, an -ed word, an adverb, a preposition, a subordinate clause or a simile.",
        L("<ul><li>-ing: <i>Running through the rain, …</i></li><li>-ed: <i>Exhausted, …</i></li><li>Adverb: <i>Slowly, …</i></li><li>Preposition: <i>Under the bed, …</i></li>"
          "<li>Subordinate clause: <i>Although she was tired, …</i></li><li>Simile: <i>Like a ghost, …</i></li></ul>",
          [("Beneath the ice, fish swam slowly.", ["‘Beneath’ is a preposition."], "prepositional opener")], ["Starting every sentence with The or Then.", "Forgetting the comma after the opener."]),
        [("Why vary openers?", "It makes writing more interesting and controls the pace."), ("Do openers need a comma?", "Usually, yes, after the opening phrase or clause.")],
        OPN, D_OPN, {"id": "What kind of opener is used?", "find": "Which sentence uses a {L}?", "odd": "Which sentence does <b>not</b> use a {L}?",
                     "def": "Which opener is {D}", "mean": "What is a {L}?"})),
    ("drama-terms", 7, cu("R", "Understand drama terms and how plays are performed, including soliloquy, aside and dramatic irony (KS3 reading: plays and Shakespeare).",
        "Drama Terms: Soliloquy, Aside and More", "Drama terms", "Free Year 8 worksheets on drama terms: soliloquy, aside, monologue, stage direction, dramatic irony and prologue. 100 questions with answers.",
        "Plays are written to be performed", "A soliloquy is spoken alone, an aside is shared with the audience and dramatic irony means we know more than the characters.",
        L("<ul><li><b>Soliloquy</b>: alone on stage, thinking aloud</li><li><b>Aside</b>: a quick remark to the audience</li><li><b>Monologue</b>: a long speech to others</li>"
          "<li><b>Stage direction</b>: instructions in the script</li><li><b>Dramatic irony</b>: the audience knows more</li><li><b>Prologue</b>: an opening speech</li></ul>",
          [("We know the drink is poisoned; the character does not.", ["The audience knows more than the character."], "dramatic irony")], ["Mixing up soliloquy (alone) and monologue (to others)."]),
        [("Why do playwrights use dramatic irony?", "It builds tension, because we watch characters make mistakes."), ("What is the difference between an aside and a soliloquy?", "An aside is short and others are on stage; a soliloquy is a longer speech made alone.")],
        DRA, D_DRA, {"id": "Which drama term is described?", "find": "Which is an example of {L}?", "odd": "Which is <b>not</b> an example of {L}?",
                     "def": "Which term means {D}", "mean": "What does {L} mean?"}, quote=False)),
    ("shakespeares-language", 8, cu("V", "Read Shakespeare and understand archaic words such as thou, thy, wherefore, ere and hath (KS3 reading: Shakespeare).",
        "Shakespeare’s Language: Thou, Thy, Wherefore", "Shakespeare’s language", "Free Year 8 worksheets on Shakespeare’s language: thou, thee, thy, wherefore, ere, hark, prithee, hath, doth and anon. 100 questions with answers.",
        "Old words, familiar meanings", "thou and thee mean you, thy means your, wherefore means why, ere means before and hath means has.",
        L("<ul><li><b>thou, thee, ye</b> = you</li><li><b>thy, thine</b> = your, yours</li><li><b>wherefore</b> = why (not where!)</li><li><b>ere</b> = before</li>"
          "<li><b>hark</b> = listen</li><li><b>prithee</b> = please</li><li><b>hath</b> = has; <b>doth</b> = does</li><li><b>anon</b> = soon</li></ul>",
          [("Wherefore dost thou weep?", ["wherefore = why", "thou = you"], "Why are you crying?")], ["Thinking wherefore means where.", "Reading every line word by word instead of for meaning."]),
        [("Why does Shakespeare use thou and you?", "Thou was used with friends, family and people of lower status; you was more formal."),
         ("Do I need to know every old word?", "No. Use the context and a few key words to work out the meaning.")],
        SH, D_SH, {"id": "What does the underlined word mean in modern English?", "find": "In which line does the underlined word mean <b>{L}</b>?",
                   "odd": "In which line does the underlined word <b>not</b> mean {L}?", "def": "Which modern word has the same meaning as {D}?", "mean": "Which old word means <b>{L}</b>?",
                   "expl": "In Shakespeare, <b>{D}</b> means <b>{L}</b>."})),
    ("commonly-confused-words", 9, bu("S", "Use Standard English and spell commonly confused words correctly (KS3 grammar and vocabulary).",
        "Commonly Confused Words", "Commonly confused words", "Free Year 8 worksheets on commonly confused words: lose and loose, than and then, its and it’s, should have, fewer and less. 100 questions with answers.",
        "Check the meaning, then the spelling", "lose or loose, than or then, its or it’s, should have (not should of), fewer or less: read the whole sentence first.",
        L("<ul><li><b>lose</b> (misplace) / <b>loose</b> (not tight)</li><li><b>than</b> (compare) / <b>then</b> (next)</li><li><b>its</b> (belonging) / <b>it’s</b> (it is)</li>"
          "<li>should <b>have</b>, never should of</li><li><b>fewer</b> (countable) / <b>less</b> (uncountable)</li></ul>",
          [("My bag is heavier ___ yours.", ["It compares two bags."], "than")], ["Writing should of.", "Using it’s for belonging."]),
        [("How do I check its and it’s?", "Try saying it is. If it works, use it’s."), ("Why is ‘should of’ wrong?", "It sounds like should’ve, which is short for should have.")],
        CON, ["Complete the sentence", "Which sentence is correct?", "Spot the mistake"])),
]
