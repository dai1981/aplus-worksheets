# -*- coding: utf-8 -*-
"""UK English Year 9 (KS3 programme of study: reading, writing, grammar and vocabulary). All examples written for this site."""
from uk_ks3e import cu, bu, L

# ------------------------------------------------------------ 1. rhetorical devices
RH = [(s, "anaphora") for s in ["We will build. We will grow. We will succeed.", "Every day I wait; every day I hope; every day I am let down.",
                                "Not for fame, not for money, not for glory.", "This is our town. This is our future. This is our fight.",
                                "I have seen the floods. I have seen the fires. I have seen enough.", "Now is the moment; now is the chance; now is the time to act."]] + \
     [(s, "epistrophe") for s in ["When the river rose, we stayed together. When the money ran out, we stayed together.", "She lost her home, but not her hope; her job, but not her hope.",
                                  "What we eat matters. What we buy matters. What we waste matters.", "Speak for the forest, plant for the forest, fight for the forest.",
                                  "They ignored the children. They failed the children. They forgot the children.", "Give it time, give it care, give it love; it will grow with love."]] + \
     [(s, "antithesis") for s in ["It was the best of plans and the worst of results.", "Speech is easy; action is hard.", "We came as strangers and left as friends.",
                                  "Small steps today, giant leaps tomorrow.", "One man’s waste is another man’s treasure.", "Many words were spoken, but little was said."]] + \
     [(s, "hypophora") for s in ["Why should we care? Because the next flood could be ours.", "What is the answer? Better buses.", "Who pays the price? Our children do.",
                                 "Is it expensive? Yes – but doing nothing costs more.", "How did we get here? One bad decision at a time.", "What do we want? Cleaner air."]] + \
     [(s, "tricolon") for s in ["Think it, plan it, do it.", "Our goal is simple, clear and achievable.", "She was bold, brilliant and brave.",
                                "We need homes, jobs and hope.", "Reduce, reuse, recycle.", "Ready, willing and able."]] + \
     [(s, "parenthetical aside") for s in ["The council – and this is the shocking part – knew all along.", "Our school (which is over a hundred years old) needs new roofs.",
                                           "The plan, believe it or not, was approved in a week.", "Homework – love it or hate it – is here to stay.",
                                           "The cost (paid by you, the taxpayer) keeps rising.", "The answer, as you might guess, is no."]]
D_RH = {"anaphora": "repeating the same words at the start of clauses or sentences.", "epistrophe": "repeating the same words at the end of clauses or sentences.",
        "antithesis": "putting opposite ideas side by side in balanced phrases.", "hypophora": "asking a question and then answering it straight away.",
        "tricolon": "a group of three parallel words or phrases.", "parenthetical aside": "an extra comment inserted in the middle of a sentence."}

# ------------------------------------------------------------ 2. poetic devices
PO = [(s, "enjambment") for s in ["The river ran / beneath the bridge and on into the town.", "I waited at the gate / until the stars came out.",
                                  "She held the letter close / and did not read it.", "The wind pushed through / the open door and found the fire.",
                                  "We never spoke of what / we lost that winter.", "Above the roofs the gulls / were crying for the sea."]] + \
     [(s, "caesura") for s in ["I ran. I stopped. I turned around.", "Silence – then the bell.", "He smiled; she did not.", "The war is done. The dead remain.",
                               "Come home, my son, come home.", "Gone – all gone – before the dawn."]] + \
     [(s, "sibilance") for s in ["The silent sea slips softly to the shore.", "Sweet summer sun sinks slowly.", "She sighed and sank into the soft sofa.",
                                 "Snakes slither silently through the sand.", "The sails sway, swish and settle.", "Steam hissed and spat from the kettle’s spout."]] + \
     [(s, "assonance") for s in ["The rain in May falls on the plain.", "Low over the ocean rolls the slow grey foam.", "Hear the deep green sea beneath.",
                                 "I like to fly my kite at night.", "The moon at noon looms over the dunes.", "Old stones groan alone."]] + \
     [(s, "refrain") for s in ["A line that is repeated at the end of every verse.", "The poem keeps returning to the line ‘And still the river flows.’",
                               "Each stanza finishes with ‘Remember me’.", "The words ‘Not yet, not yet’ come back throughout the poem.",
                               "A repeated chorus that links the stanzas together.", "The phrase ‘Home, home, home’ closes every verse."]] + \
     [(s, "volta") for s in ["The turning point in a sonnet, where the mood changes.", "After eight sad lines, the poem suddenly becomes hopeful.",
                             "The word ‘But’ at line nine changes the argument.", "The final couplet twists the meaning of the whole sonnet.",
                             "A shift in tone partway through a poem.", "Halfway through, the speaker stops complaining and starts to forgive."]]
D_PO = {"enjambment": "a sentence that runs on from one line of poetry to the next.", "caesura": "a strong pause in the middle of a line.",
        "sibilance": "repeated s, sh or soft c sounds.", "assonance": "repeated vowel sounds in nearby words.",
        "refrain": "a line or phrase repeated through a poem.", "volta": "a turn or change in mood or argument, often in a sonnet."}

# ------------------------------------------------------------ 3. advanced literary devices
LIT = [(s, "pathetic fallacy") for s in ["The sky wept as the coffin passed.", "Angry clouds gathered over the battlefield.", "The sun smiled on the happy couple.",
                                         "A bitter wind howled through the empty streets after the bad news.", "The storm raged as the brothers argued.",
                                         "Spring sunshine flooded the room on the morning she came home."]] + \
      [(s, "oxymoron") for s in ["There was a deafening silence.", "It was an open secret.", "She gave a sad smile.", "The ending was bittersweet.",
                                 "He was a wise fool.", "The plan was clearly confused."]] + \
      [(s, "juxtaposition") for s in ["The palace towered above the slums.", "A single red rose lay in the grey rubble.", "Children laughed in the playground beside the hospital.",
                                      "The rich guests feasted while the servants went hungry.", "A tiny boat bobbed beside the giant ship.", "Bright fireworks burst above the silent graveyard."]] + \
      [(s, "extended metaphor") for s in ["Life is a journey: we take wrong turns, meet travellers and finally reach home.",
                                          "Her mind was a garden – ideas took root, weeds of doubt crept in, and hope bloomed.",
                                          "The classroom was a zoo: the lions roared, the monkeys swung, and the keeper gave up.",
                                          "Time is a river that carries us, floods our plans and never flows backwards.",
                                          "The city was a beast – its roads were veins, its traffic its pulse, its sirens its roar.",
                                          "Grief was an ocean: some days calm, some days waves pulled her under."]] + \
      [(s, "semantic field") for s in ["The argument became a battle: words were weapons, she launched an attack, and he retreated.",
                                       "The kitchen was a laboratory of bubbling, measuring, testing and mixing.",
                                       "The match was a war: the defenders fought, the striker fired, and the crowd charged.",
                                       "Her diary held words like gloom, shadow, grave and darkness.",
                                       "The poem is full of words like dawn, bloom, spring and birth.",
                                       "Waves of applause, a tide of cheers and a sea of faces met the band."]] + \
      [(s, "irony") for s in ["The fire station burned down.", "The marriage counsellor filed for divorce.", "‘Lovely weather,’ he said, as the hail battered the tent.",
                              "The safety poster fell and hit a worker.", "The spelling champion misspelt her own name on the trophy.", "The police car was stolen from outside the police station."]]
D_LIT = {"pathetic fallacy": "weather or nature that reflects human feelings.", "oxymoron": "two opposite words placed together.",
         "juxtaposition": "two contrasting things placed side by side.", "extended metaphor": "a metaphor developed across several lines or sentences.",
         "semantic field": "a group of words linked to the same topic.", "irony": "something that turns out the opposite of what is expected or said."}

# ------------------------------------------------------------ 4. genre conventions
GEN = [(s, "gothic") for s in ["A crumbling castle on a stormy night.", "A ghost walks the corridors of an old mansion.", "A young woman is trapped in a dark abbey.",
                               "Candles flicker in a crypt full of cobwebs.", "A family curse passes down the generations.", "Strange screams echo from the locked tower."]] + \
      [(s, "dystopian") for s in ["The government watches every citizen through cameras.", "Books are banned and burned by law.", "Teenagers are forced to compete for survival.",
                                  "Everyone must wear the same grey uniform and obey.", "Society seems perfect, but freedom has been taken away.", "A small group rebels against the all-powerful state."]] + \
      [(s, "detective fiction") for s in ["A body is found in a locked library.", "The inspector gathers the suspects in the drawing room.", "A muddy footprint is the vital clue.",
                                          "Everyone has a motive, but only one has no alibi.", "A brilliant investigator solves the crime.", "A red herring leads the reader to the wrong suspect."]] + \
      [(s, "tragedy") for s in ["A great hero falls because of a fatal flaw.", "Pride leads the king to destroy his own family.", "The play ends with the deaths of the main characters.",
                                "A noble character makes one terrible mistake.", "Fate seems to doom the lovers from the start.", "The audience feels pity and fear as the hero falls."]] + \
      [(s, "science fiction") for s in ["A crew travels to a distant planet.", "Robots begin to think for themselves.", "A scientist invents a time machine.",
                                        "Humans meet aliens for the first time.", "A colony is built on Mars.", "A virus spreads through a spaceship."]] + \
      [(s, "romance") for s in ["Two people fall in love despite their families.", "A misunderstanding keeps the couple apart.", "The story ends with a wedding.",
                                "They meet by chance at a train station and cannot forget each other.", "A love letter is lost and found years later.", "Two rivals slowly realise they care for each other."]]
D_GEN = {"gothic": "dark settings, mystery, the supernatural and fear.", "dystopian": "a controlled, unjust future society.",
         "detective fiction": "a crime, clues, suspects and an investigator.", "tragedy": "a hero brought down by a flaw or by fate.",
         "science fiction": "technology, space, the future or science.", "romance": "a love story and the obstacles in its way."}

# ------------------------------------------------------------ 5. argument structure
ARG = [(s, "claim") for s in ["School uniforms should be optional.", "Cities should ban cars from their centres.", "Every school should teach cooking.",
                              "Homework should be limited to one hour a night.", "Zoos do more harm than good.", "Young people should be able to vote at sixteen."]] + \
      [(s, "evidence") for s in ["A survey of 2,000 pupils found that 68% preferred their own clothes.", "Air pollution fell by a third when the city centre closed to cars.",
                                 "Research shows that pupils who cook eat more vegetables.", "A study found that more than two hours of homework did not raise grades.",
                                 "Over half of zoo animals show signs of stress, according to one report.", "In countries where 16-year-olds vote, more young people stay involved in politics."]] + \
      [(s, "counterargument") for s in ["Some people argue that uniforms stop bullying over clothes.", "Critics say that banning cars will hurt shops.",
                                        "Others believe that cooking should be taught at home.", "Some parents feel that homework builds discipline.",
                                        "Supporters of zoos say they protect endangered species.", "Many argue that sixteen-year-olds are too young to vote wisely."]] + \
      [(s, "rebuttal") for s in ["However, bullying continues in schools with strict uniforms.", "Yet towns that closed their centres saw more shoppers, not fewer.",
                                 "But many families do not have time to teach these skills.", "However, discipline can be learnt in many other ways.",
                                 "But most animals in zoos are not endangered at all.", "Yet sixteen-year-olds can already work and pay tax."]] + \
      [(s, "concession") for s in ["Admittedly, uniforms can save money for some families.", "It is true that some drivers will find this difficult.",
                                   "Of course, cooking lessons need space and equipment.", "Granted, some homework helps pupils remember what they learnt.",
                                   "Admittedly, some zoos do valuable research.", "It is fair to say that not every teenager follows the news."]] + \
      [(s, "conclusion") for s in ["In conclusion, pupils should be free to choose what they wear.", "To sum up, car-free centres are cleaner, safer and better for business.",
                                   "Overall, cooking is a life skill every school should teach.", "Ultimately, less homework would mean happier, healthier pupils.",
                                   "Therefore, we should protect animals in the wild, not in cages.", "For all these reasons, the voting age should be lowered to sixteen."]]
D_ARG = {"claim": "the main point the writer wants to prove.", "evidence": "facts, data or examples that support a point.",
         "counterargument": "the opposing view.", "rebuttal": "an answer that shows why the opposing view is wrong.",
         "concession": "admitting that the other side has a fair point.", "conclusion": "the final summing up of the argument."}

# ------------------------------------------------------------ 6. punctuation for effect
PU = [(s, "colon before a list") for s in ["You will need three things: a torch, a map and water.", "The recipe has four ingredients: flour, eggs, milk and sugar.",
                                           "We visited three cities: Paris, Rome and Madrid.", "Bring the following: a pen, a ruler and a calculator.",
                                           "The kit includes: a tent, a stove and two sleeping bags.", "Three colours were available: red, blue and green."]] + \
     [(s, "colon before an explanation") for s in ["The match was cancelled: the pitch was flooded.", "She had one aim: to win.", "I knew the truth: he had lied.",
                                                   "There was only one problem: nobody had the key.", "The reason was simple: we were late.", "He made a promise: he would never return."]] + \
     [(s, "semi-colon joining clauses") for s in ["The sun rose; the birds began to sing.", "I love swimming; my brother prefers football.", "It was late; we decided to leave.",
                                                  "The test was hard; nobody finished it.", "She opened the door; the room was empty.", "The bus was full; we had to walk."]] + \
     [(s, "semi-colon in a list") for s in ["We visited Bath, Somerset; York, Yorkshire; and Truro, Cornwall.",
                                             "The team included Sam, the captain; Ali, the goalkeeper; and Mia, the striker.",
                                             "Bring warm clothes, such as coats and hats; food, such as bread and fruit; and a first-aid kit.",
                                             "The winners were Leo, aged ten; Ruby, aged eleven; and Kai, aged twelve.",
                                             "We met in March, after school; in May, at the park; and in July, at the beach.",
                                             "The menu offered soup, with bread; pasta, with salad; and cake, with cream."]] + \
     [(s, "dash for emphasis") for s in ["There was only one thing left to do – run.", "She opened the box and saw it – the ring.", "He had one fear – the dark.",
                                         "We searched everywhere – the attic, the cellar, the garden.", "It was perfect – almost.", "The answer was obvious – nobody."]] + \
     [(s, "ellipsis for suspense") for s in ["The door creaked open…", "Something moved in the shadows…", "I waited, and waited, and then…",
                                             "The phone rang at midnight…", "She was sure she had locked it, but…", "And then the lights went out…"]]
D_PU = {"colon before a list": "a colon that introduces a list.", "colon before an explanation": "a colon that introduces an explanation or reason.",
        "semi-colon joining clauses": "a semi-colon that joins two closely linked main clauses.", "semi-colon in a list": "semi-colons that separate list items which already contain commas.",
        "dash for emphasis": "a dash that adds a dramatic pause or emphasis.", "ellipsis for suspense": "three dots that leave a sentence unfinished to build suspense."}

# ------------------------------------------------------------ 7. phrases and clauses (underlined)
PH = [(s, "noun phrase") for s in ["[The tall old lighthouse] stood on the cliff.", "I bought [a pair of bright red boots].", "[Her younger brother] plays the drums.",
                                   "We saw [an enormous grey whale].", "[The broken clock on the wall] had stopped.", "She read [a long letter from her grandmother]."]] + \
     [(s, "prepositional phrase") for s in ["The cat slept [under the table].", "We walked [along the river].", "The keys are [in my coat pocket].",
                                            "He hid [behind the curtain].", "They met [after the concert].", "The plane flew [above the clouds]."]] + \
     [(s, "relative clause") for s in ["The boy [who won the race] was my cousin.", "This is the house [that Jack built].", "The book, [which was very old], fell apart.",
                                       "The town [where I was born] has changed.", "My aunt, [whose dog barks all night], lives next door.", "The film [that we watched] was scary."]] + \
     [(s, "adverbial clause") for s in ["[Although it was raining], we went out.", "We stayed inside [because it was cold].", "[When the bell rings], line up.",
                                          "I will help you [if you ask nicely].", "[Since she arrived], everything has changed.", "He kept running [until he reached the gate]."]] + \
     [(s, "main clause") for s in ["Although it was raining, [we went out].", "[We stayed inside] because it was cold.", "When the bell rings, [the pupils line up].",
                                   "[I will help you] if you ask nicely.", "Since she arrived, [everything has changed].", "[He kept running] until he reached the gate."]] + \
     [(s, "adverbial phrase") for s in ["[Very slowly], the door opened.", "She finished the test [remarkably quickly].", "[Every morning], we walk the dog.",
                                        "He spoke [extremely carefully].", "[Later that night], the storm arrived.", "They left [as quickly as possible]."]]
D_PH = {"noun phrase": "a group of words built around a noun.", "prepositional phrase": "a phrase that starts with a preposition.",
        "relative clause": "a clause that starts with who, which, that, where or whose and describes a noun.",
        "adverbial clause": "a subordinate clause that starts with a word like although, because, when or if and tells when, why or under what condition.",
        "main clause": "a clause that makes sense on its own.", "adverbial phrase": "a phrase that tells how, when or where."}

# ------------------------------------------------------------ 8. commonly misused words
MIS = [("There are ___ cars on the road today.", "fewer", ["less", "lesser", "littler"], "Use <b>fewer</b> with countable nouns."),
       ("We need ___ sugar in this recipe.", "less", ["fewer", "lesser", "few"], "Use <b>less</b> with uncountable nouns."),
       ("To ___ did you give the letter?", "whom", ["who", "whose", "who’s"], "Use <b>whom</b> after a preposition."),
       ("___ is coming to the party?", "Who", ["Whom", "Whose", "Who’s"], "Use <b>who</b> for the subject of a verb."),
       ("His tone seemed to ___ that he was angry.", "imply", ["infer", "inference", "implies"], "The speaker <b>implies</b>; the listener infers."),
       ("From her smile, I ___ that she had passed.", "inferred", ["implied", "inferenced", "implicated"], "The listener <b>infers</b> from clues."),
       ("Bring fruit, ___ apples or bananas.", "e.g.", ["i.e.", "etc.", "ie."], "<b>e.g.</b> = for example."),
       ("Bring your main pen, ___ the black one.", "i.e.", ["e.g.", "etc.", "eg."], "<b>i.e.</b> = that is."),
       ("The two friends shared the prize ___ them.", "between", ["among", "amongst", "betwixt"], "Use <b>between</b> for two."),
       ("The sweets were shared ___ the whole class.", "among", ["between", "betwixt", "amid"], "Use <b>among</b> for more than two."),
       ("The new rules will ___ everyone.", "affect", ["effect", "afect", "affection"], "<b>affect</b> is usually the verb."),
       ("The medicine had no ___.", "effect", ["affect", "efect", "effective"], "<b>effect</b> is usually the noun."),
       ("I feel ___ about losing your book.", "bad", ["badly", "worse", "bader"], "After feel, use the adjective <b>bad</b>."),
       ("She sang ___ in the concert.", "beautifully", ["beautiful", "beauty", "beautifuller"], "Use an adverb (<b>beautifully</b>) to describe how she sang."),
       ("He did ___ in the test.", "well", ["good", "goodly", "better than"], "Use the adverb <b>well</b> for how something is done."),
       ("Please ___ on the sofa for a while.", "lie", ["lay", "laid", "lain"], "<b>lie</b> = rest; <b>lay</b> = put something down."),
       ("___ the books on the table, please.", "Lay", ["Lie", "Lain", "Lied"], "<b>lay</b> = put something down."),
       ("Neither of the boys ___ ready.", "is", ["are", "were", "be"], "<b>neither</b> takes a singular verb."),
       ("Each of the players ___ a medal.", "gets", ["get", "getting", "are getting"], "<b>each</b> takes a singular verb."),
       ("The team ___ playing well this season.", "is", ["are being", "be", "were being"], "In formal writing, a team is treated as one group."),
       ("You and ___ should go together.", "I", ["me", "myself", "mine"], "Use <b>I</b> as a subject (you and I should go)."),
       ("The teacher gave the prize to Sam and ___.", "me", ["I", "myself", "mine"], "Use <b>me</b> as an object (to Sam and me)."),
       ("Please contact ___ if you need help.", "me", ["myself", "I", "mine"], "Use <b>me</b>; myself is only for when you are also the subject."),
       ("She looks ___ her mother.", "like", ["as", "alike", "likes"], "Use <b>like</b> before a noun."),
       ("Do ___ I do, not as I say.", "as", ["like", "alike", "likes"], "Use <b>as</b> before a clause in formal writing."),
       ("We ___ to have finished by now.", "ought", ["aught", "oughted", "out"], "<b>ought to</b> means should."),
       ("I ___ go to the dentist tomorrow.", "have to", ["have too", "half to", "have two"], "<b>have to</b> = must."),
       ("___ never too late to learn.", "It’s", ["Its", "Its’", "It"], "<b>It’s</b> = it is."),
       ("The council changed ___ plans.", "its", ["it’s", "its’", "their’s"], "A council is one body, so use <b>its</b>."),
       ("The price was ___ higher than we expected.", "much", ["many", "more", "a lot more of"], "Use <b>much</b> with comparatives like higher."),
       ("He is ___ tallest boy in the year.", "the", ["a", "an", "most"], "Superlatives use <b>the</b>."),
       ("This is ___ difficult than last week’s test.", "more", ["most", "much", "many"], "Use <b>more</b> to compare two things."),
       ("She has been ill ___ Monday.", "since", ["for", "from", "by"], "Use <b>since</b> with a point in time."),
       ("He has lived here ___ ten years.", "for", ["since", "from", "by"], "Use <b>for</b> with a length of time."),
       ("I am ___ in history.", "interested", ["interesting", "interest", "interestingly"], "People are <b>interested</b>; things are interesting."),
       ("The lecture was very ___.", "boring", ["bored", "bore", "boringly"], "Things are <b>boring</b>; people are bored."),
       ("The rain ___ for hours.", "continued", ["continue", "continuous", "continual"], "<b>continued</b> is the past of continue."),
       ("I could ___ believe my eyes.", "hardly", ["hard", "hardy", "hardily"], "<b>hardly</b> = almost not."),
       ("We arrived ___ to catch the train.", "early enough", ["enough early", "early too", "too early enough"], "<b>enough</b> comes after an adjective or adverb."),
       ("___ of the pupils have finished.", "Most", ["Almost", "The most", "Mostly"], "<b>Most of</b> = the majority of."),
       ("She ___ her keys on the train.", "left", ["leaved", "leaft", "leave"], "<b>left</b> is the past of leave."),
       ("The results were ___ than last year.", "better", ["more good", "gooder", "best"], "<b>better</b> is the comparative of good."),
       ("I ___ my bike to school yesterday.", "rode", ["ridden", "rided", "ride"], "Use <b>rode</b> on its own; ridden needs have."),
       ("Have you ___ the news?", "seen", ["saw", "seed", "see"], "After have, use <b>seen</b>."),
       ("She has ___ to the shops.", "gone", ["went", "goed", "go"], "After has, use <b>gone</b>."),
       ("The bell has ___.", "rung", ["rang", "ringed", "rung up"], "After has, use <b>rung</b>.")]

UNITS = [
    ("rhetorical-devices", 1, cu("W", "Use and analyse rhetorical devices in speeches and persuasive writing (KS3 reading and writing).",
        "Rhetorical Devices: Anaphora, Antithesis and More", "Rhetorical devices", "Free Year 9 worksheets on rhetorical devices: anaphora, epistrophe, antithesis, hypophora, tricolon and parenthetical asides. 100 questions with answers.",
        "Speeches persuade through patterns", "Repeat words at the start (anaphora) or end (epistrophe), balance opposites, and answer your own questions.",
        L("<ul><li><b>Anaphora</b>: We will build. We will grow.</li><li><b>Epistrophe</b>: … stayed together. … stayed together.</li>"
          "<li><b>Antithesis</b>: Speech is easy; action is hard.</li><li><b>Hypophora</b>: Why should we care? Because …</li><li><b>Tricolon</b>: Think it, plan it, do it.</li>"
          "<li><b>Parenthetical aside</b>: The council – and this is shocking – knew.</li></ul>",
          [("We came as strangers and left as friends.", ["strangers / friends are opposites in balanced phrases."], "antithesis")],
          ["Confusing anaphora (start) with epistrophe (end).", "Calling any question hypophora – it must be answered."]),
        [("What is the difference between a rhetorical question and hypophora?", "A rhetorical question is not answered; hypophora asks and then answers."),
         ("Why do speakers use tricolon?", "Groups of three sound complete and are easy to remember.")],
        RH, D_RH, {"id": "Which rhetorical device is used?", "find": "Which sentence uses {L}?", "odd": "Which sentence does <b>not</b> use {L}?",
                   "def": "Which device means {D}", "mean": "What does {L} mean?"})),
    ("poetic-devices", 2, cu("R", "Analyse poetic devices including enjambment, caesura, sibilance and volta (KS3 reading: poetry).",
        "Poetic Devices: Enjambment, Caesura, Volta", "Poetic devices", "Free Year 9 worksheets on poetic devices: enjambment, caesura, sibilance, assonance, refrain and volta. 100 questions with answers.",
        "Sound, pause and line break shape a poem", "Enjambment runs on, caesura pauses, sibilance hisses, assonance repeats vowels and a volta turns.",
        L("<p>A <b>/</b> shows a line break.</p><ul><li><b>Enjambment</b>: the sentence runs over the line break</li><li><b>Caesura</b>: a pause mid-line</li>"
          "<li><b>Sibilance</b>: repeated s sounds</li><li><b>Assonance</b>: repeated vowel sounds</li><li><b>Refrain</b>: a repeated line</li><li><b>Volta</b>: a turn</li></ul>",
          [("I ran. I stopped. I turned around.", ["Full stops make strong pauses in the line."], "caesura")], ["Mixing up assonance (vowels) and alliteration (first consonants)."]),
        [("Why use enjambment?", "It speeds up reading or creates surprise as the sentence spills over."), ("Where is the volta in a sonnet?", "Often at line 9 or in the final couplet.")],
        PO, D_PO, {"id": "Which poetic device is shown?", "find": "Which line shows {L}?", "odd": "Which does <b>not</b> show {L}?",
                   "def": "Which device is {D}", "mean": "What does {L} mean?"}, quote=False)),
    ("advanced-literary-devices", 3, cu("R", "Analyse literary devices such as pathetic fallacy, oxymoron, juxtaposition and irony (KS3 reading).",
        "Pathetic Fallacy, Oxymoron, Juxtaposition and Irony", "Literary devices", "Free Year 9 worksheets on pathetic fallacy, oxymoron, juxtaposition, extended metaphor, semantic fields and irony. 100 questions with answers.",
        "Look for patterns and contrasts", "Pathetic fallacy matches weather to feelings, oxymorons join opposites and semantic fields link words to one topic.",
        L("<ul><li><b>Pathetic fallacy</b>: The sky wept.</li><li><b>Oxymoron</b>: deafening silence</li><li><b>Juxtaposition</b>: the palace above the slums</li>"
          "<li><b>Extended metaphor</b>: one metaphor developed</li><li><b>Semantic field</b>: battle words – attack, retreat</li><li><b>Irony</b>: The fire station burned down.</li></ul>",
          [("A single red rose lay in the grey rubble.", ["The bright rose contrasts with the grey rubble."], "juxtaposition")],
          ["Confusing oxymoron (two words) with juxtaposition (two ideas or images).", "Calling any bad luck irony – it must be the opposite of what is expected."]),
        [("What is the effect of pathetic fallacy?", "It reflects or foreshadows the mood of the characters."), ("Why do writers use semantic fields?", "To build a strong atmosphere or hidden meaning.")],
        LIT, D_LIT, {"id": "Which literary device is used?", "find": "Which sentence uses {L}?", "odd": "Which sentence does <b>not</b> use {L}?",
                     "def": "Which device is {D}", "mean": "What does {L} mean?"})),
    ("genre-conventions", 4, cu("R", "Recognise the conventions of different genres, including gothic, dystopian and detective fiction (KS3 reading).",
        "Genre Conventions: Gothic, Dystopian and More", "Genre conventions", "Free Year 9 worksheets on genre conventions: gothic, dystopian, detective fiction, tragedy, science fiction and romance. 100 questions with answers.",
        "Each genre has its own toolkit", "Gothic stories have dark castles, dystopias control people, and detective stories have clues and suspects.",
        L("<ul><li><b>Gothic</b>: ruined castles, ghosts, curses</li><li><b>Dystopian</b>: control, surveillance, rebellion</li><li><b>Detective</b>: crime, clues, red herrings</li>"
          "<li><b>Tragedy</b>: a fatal flaw and a fall</li><li><b>Science fiction</b>: space, robots, the future</li><li><b>Romance</b>: love and obstacles</li></ul>",
          [("A muddy footprint is the vital clue.", ["Clues belong to detective stories."], "detective fiction")], ["Thinking a genre is just the setting – look at plot and themes too."]),
        [("What is a red herring?", "A false clue that misleads the reader in detective fiction."), ("What is a fatal flaw?", "A weakness, such as pride, that causes a tragic hero’s downfall.")],
        GEN, D_GEN, {"id": "Which genre does this belong to?", "find": "Which is typical of {L}?", "odd": "Which is <b>not</b> typical of {L}?",
                     "def": "Which genre features {D}", "mean": "What is typical of {L}?"}, quote=False)),
    ("argument-structure", 5, cu("W", "Structure an argument with claims, evidence, counterarguments and rebuttals (KS3 writing).",
        "Structuring an Argument", "Argument structure", "Free Year 9 worksheets on argument writing: claim, evidence, counterargument, rebuttal, concession and conclusion. 100 questions with answers.",
        "Claim, evidence, counter, rebut", "A strong argument states a claim, supports it, faces the other side and answers it.",
        L("<ul><li><b>Claim</b>: Uniforms should be optional.</li><li><b>Evidence</b>: A survey found 68% …</li><li><b>Counterargument</b>: Some people argue …</li>"
          "<li><b>Rebuttal</b>: However, …</li><li><b>Concession</b>: Admittedly, …</li><li><b>Conclusion</b>: In conclusion, …</li></ul>",
          [("Yet sixteen-year-olds can already work and pay tax.", ["It answers the other side’s view."], "rebuttal")], ["Including the other side but never answering it.", "Mixing up concession (agreeing a little) and rebuttal (disagreeing)."]),
        [("Why include a counterargument?", "It shows you have thought about both sides, which makes you more convincing."),
         ("What words start a rebuttal?", "However, yet, but, on the other hand.")],
        ARG, D_ARG, {"id": "Which part of an argument is this?", "find": "Which sentence is a {L}?", "odd": "Which sentence is <b>not</b> a {L}?",
                     "def": "Which part is {D}", "mean": "What is a {L}?"})),
    ("punctuation-for-effect", 6, cu("P", "Use colons, semi-colons, dashes and ellipses accurately and for effect (KS3 grammar and vocabulary).",
        "Colons, Semi-colons, Dashes and Ellipses", "Punctuation for effect", "Free Year 9 worksheets on punctuation for effect: colons, semi-colons, dashes and ellipses. 100 KS3 questions with answers.",
        "Each mark does a different job", "Colons introduce, semi-colons join or separate, dashes emphasise and ellipses build suspense.",
        L("<ul><li><b>Colon</b> before a list or an explanation</li><li><b>Semi-colon</b> between linked main clauses, or in a list with commas</li>"
          "<li><b>Dash</b> for a dramatic pause</li><li><b>Ellipsis</b> for suspense or an unfinished thought</li></ul>",
          [("The match was cancelled: the pitch was flooded.", ["The second part explains the first."], "colon before an explanation")],
          ["Using a semi-colon before a subordinate clause.", "Putting a colon after an incomplete sentence."]),
        [("Can a semi-colon join any two clauses?", "Only two main clauses that are closely linked."), ("When do I use semi-colons in a list?", "When the items already contain commas.")],
        PU, D_PU, {"id": "How is the punctuation used here?", "find": "Which sentence uses a {L}?", "odd": "Which sentence does <b>not</b> use a {L}?",
                   "def": "Which use is {D}", "mean": "What is a {L}?", "s1": "What is the punctuation doing?"})),
    ("phrases-and-clauses", 7, cu("G", "Identify phrases and clauses, including noun phrases, prepositional phrases and relative clauses (KS3 grammar and vocabulary).",
        "Phrases and Clauses", "Phrases and clauses", "Free Year 9 worksheets on phrases and clauses: noun, prepositional and adverbial phrases, and main, adverbial and relative clauses. 100 questions with answers.",
        "Clauses have a verb; phrases do not need one", "Noun, prepositional and adverbial phrases add detail; main, adverbial and relative clauses build sentences.",
        L("<ul><li><b>Noun phrase</b>: the tall old lighthouse</li><li><b>Prepositional phrase</b>: under the table</li><li><b>Adverbial phrase</b>: very slowly</li>"
          "<li><b>Main clause</b>: we went out</li><li><b>Adverbial clause</b>: although it was raining</li><li><b>Relative clause</b>: who won the race</li></ul>",
          [("The town [where I was born] has changed.", ["It describes the town and starts with where."], "relative clause")], ["Thinking a phrase must be short.", "Missing that a relative clause can start with where."]),
        [("What is the difference between a phrase and a clause?", "A clause has a subject and a verb; a phrase does not need both."),
         ("Are relative and adverbial clauses subordinate clauses?", "Yes. Both depend on a main clause; a relative clause describes a noun, an adverbial clause tells when, why or how.")],
        PH, D_PH, {"id": "What is the underlined part?", "find": "In which sentence is the underlined part a {L}?", "odd": "In which sentence is the underlined part <b>not</b> a {L}?",
                   "def": "Which is {D}", "mean": "What is a {L}?"})),
    ("commonly-misused-words", 8, bu("G", "Use Standard English accurately, including fewer and less, who and whom, imply and infer (KS3 grammar and vocabulary).",
        "Commonly Misused Words", "Commonly misused words", "Free Year 9 worksheets on Standard English: fewer and less, who and whom, imply and infer, i.e. and e.g., lie and lay. 100 questions with answers.",
        "Precise words make formal writing strong", "fewer or less, who or whom, imply or infer, i.e. or e.g., between or among: check what each one means.",
        L("<ul><li><b>fewer</b> (count) / <b>less</b> (amount)</li><li><b>who</b> (subject) / <b>whom</b> (object)</li><li><b>imply</b> (suggest) / <b>infer</b> (work out)</li>"
          "<li><b>e.g.</b> (for example) / <b>i.e.</b> (that is)</li><li><b>lie</b> (rest) / <b>lay</b> (put down)</li></ul>",
          [("From her smile, I ___ that she had passed.", ["The listener works it out."], "inferred")], ["Writing less for countable nouns.", "Using myself instead of me."]),
        [("How do I choose between who and whom?", "Try he or him. If him fits, use whom."), ("Is ‘between you and I’ correct?", "No. After a preposition, use me: between you and me.")],
        MIS, ["Complete the sentence", "Which sentence is correct?", "Spot the mistake"])),
]
