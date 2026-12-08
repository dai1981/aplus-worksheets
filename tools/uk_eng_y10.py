# -*- coding: utf-8 -*-
"""UK English Year 10 (KS4, GCSE English Language subject content and assessment objectives). All examples written for this site."""
from uk_ks3e import cu, bu, L

# ------------------------------------------------------------ 1. assessment objectives
AO = [(s, "AO1") for s in ["List four things you learn about the house from lines 1 to 5.", "Find two words that show the narrator is tired.",
                           "Write a summary of the differences between the two schools.", "What do you learn about Ella from the first paragraph?",
                           "Identify one fact the writer gives about the river.", "Select details that show how the town has changed.", "Give two reasons why the writer moved to Leeds."]] + \
     [(s, "AO2") for s in ["How does the writer use language to describe the storm?", "How has the writer structured the text to interest you as a reader?",
                           "Analyse the effect of the verb ‘crept’ in line 4.", "Explain how the short sentences create tension.", "How does the writer use imagery to present the city?",
                           "Why does the writer begin with a description of the empty street?", "What is the effect of the list in the second paragraph?"]] + \
     [(s, "AO3") for s in ["Compare how the two writers convey their attitudes to travel.", "Compare the writers’ different perspectives on zoos.",
                           "How are the two writers’ views on school similar?", "Compare the methods both writers use to present the sea.",
                           "In what ways do the two sources disagree about cities?", "Compare how the writers feel about their childhood homes.", "Compare how both sources present the weather."]] + \
     [(s, "AO4") for s in ["‘The ending is shocking.’ To what extent do you agree?", "Evaluate how successfully the writer creates suspense.",
                           "A student said the writer makes us sympathise with Tom. How far do you agree?", "Give your opinion of how effectively the opening engages the reader.",
                           "How convincing is the writer’s argument? Support your judgement with evidence.", "Judge how well the writer presents the character of the teacher.",
                           "‘This part of the story is full of hope.’ How far do you agree?"]] + \
     [(s, "AO5") for s in ["Plan your story so that it has a clear opening, development and ending.", "Match your tone and register to your audience.",
                           "Organise your ideas into clear, linked paragraphs.", "Write in a form suited to a newspaper article, with a headline.",
                           "Develop your ideas with detail and examples.", "Craft an imaginative opening that hooks the reader.", "Keep your purpose clear: to argue, persuade or describe."]] + \
     [(s, "AO6") for s in ["Use a range of vocabulary and sentence structures.", "Check that your spelling and punctuation are accurate.",
                           "Proofread your writing for errors in grammar.", "Vary your sentence openings and lengths for effect.", "Use semi-colons and colons accurately.",
                           "Choose precise and ambitious vocabulary.", "Make sure every sentence is correctly demarcated with full stops."]]
D_AO = {"AO1": "identify and interpret explicit and implicit information, and select and synthesise evidence.",
        "AO2": "explain, comment on and analyse how writers use language and structure.",
        "AO3": "compare writers’ ideas and perspectives, and how they are conveyed, across two or more texts.",
        "AO4": "evaluate texts critically and support this with textual references.",
        "AO5": "communicate clearly, effectively and imaginatively, matching tone and form to purpose and audience, and organise ideas.",
        "AO6": "use a range of vocabulary and sentence structures, with accurate spelling and punctuation."}

# ------------------------------------------------------------ 2. narrative structure
NS = [(s, "exposition") for s in ["We meet Aisha, who lives with her grandmother by the sea.", "The opening describes the quiet village and its people.",
                                  "We learn that the twins have just moved to a new town.", "The story introduces the setting: a farm in winter.",
                                  "We are introduced to the main character and her family.", "The first chapter shows Leo’s ordinary life at school."]] + \
     [(s, "inciting incident") for s in ["A mysterious letter arrives, inviting Aisha to an island.", "Leo finds a strange key buried in his garden.",
                                         "The village’s only bridge is washed away.", "A stranger knocks on the door asking for help.",
                                         "The twins discover a hidden door in the cellar.", "Mia is suddenly chosen for the team at the last minute."]] + \
     [(s, "rising action") for s in ["Obstacles pile up as Aisha searches the island.", "Leo tries the key in lock after lock, and each attempt brings new trouble.",
                                     "Tension builds as the storm grows worse each night.", "The team loses match after match as the final approaches.",
                                     "Clues lead the twins deeper into the tunnels.", "Problems get bigger as the friends argue more and more."]] + \
     [(s, "climax") for s in ["Aisha finally confronts the person who sent the letter.", "At the moment of greatest tension, Leo opens the locked chest.",
                              "The final match comes down to a last-minute penalty.", "The twins come face to face with the thief.",
                              "The main conflict reaches its highest point.", "The boat overturns in the worst of the storm."]] + \
     [(s, "falling action") for s in ["After the confrontation, Aisha begins the long journey home.", "The friends clear up the damage after the storm has passed.",
                                      "The team deals with the disappointment of the missed penalty.", "The police arrive and take the thief away.",
                                      "Loose ends start to be tied up after the turning point.", "After opening the chest, Leo walks slowly back to the house."]] + \
     [(s, "resolution") for s in ["Aisha settles into her new life, happier than before.", "The village rebuilds the bridge and celebrates.",
                                  "The story ends with the twins safe at home.", "Everything is resolved and life returns to normal.",
                                  "The friends make up, and the final page shows them laughing.", "Mia accepts the loss and promises to train harder next season."]]
D_NS = {"exposition": "the opening, which introduces the characters and setting.", "inciting incident": "the event that starts the main problem.",
        "rising action": "a series of events that build tension.", "climax": "the turning point of greatest tension.",
        "falling action": "the events straight after the climax.", "resolution": "the ending, where the problem is settled."}

# ------------------------------------------------------------ 3. forms of non-fiction writing
FO = [(s, "letter") for s in ["It begins with ‘Dear Sir or Madam’.", "It ends with ‘Yours faithfully’ when you do not know the reader’s name.", "It includes the recipient’s address.",
                              "It ends with ‘Yours sincerely’ when you know the reader’s name.", "It is addressed to one person, such as ‘Dear Mrs Patel’.", "It finishes with a signature and a printed name."]] + \
     [(s, "article") for s in ["It has a headline and a strapline.", "It includes a byline with the writer’s name.", "It is published for the readers of a newspaper or magazine.",
                               "It often quotes an expert or an eyewitness.", "Its first paragraph sums up who, what, where and when.", "Its subheadings help readers scan a long news report."]] + \
     [(s, "speech") for s in ["It opens by greeting the audience, for example ‘Good morning, everyone’.", "It is written to be spoken aloud.", "It ends with ‘Thank you for listening’.",
                              "It uses ‘we’ to unite the speaker and the audience.", "It repeats key phrases so that listeners remember them.", "It includes pauses for the audience to react."]] + \
     [(s, "leaflet") for s in ["It uses bullet points and short sections.", "It is folded and handed out to the public.", "It gives contact details on the back panel.",
                               "It uses text boxes to give quick facts.", "It tells the reader where to find more help.", "It has eye-catching headings on each panel."]] + \
     [(s, "review") for s in ["It gives a star rating.", "It judges a film, book, restaurant or product.", "It recommends whether the reader should try it.",
                              "It describes the plot without giving away the ending.", "It weighs up strengths and weaknesses before a final verdict.", "It names the title and the director or author."]] + \
     [(s, "essay") for s in ["It has an introduction, main paragraphs and a conclusion.", "It uses formal, impersonal language.", "It explores both sides of a question in an organised way.",
                             "It does not use headlines, images or bullet points.", "Each paragraph begins with a topic sentence.", "It ends by weighing up the arguments and giving a judgement."]]
D_FO = {"letter": "a written message to a named or unnamed reader, with a formal greeting and sign-off.", "article": "a piece for a newspaper, magazine or website.",
        "speech": "a text written to be performed to an audience.", "leaflet": "a short printed text that gives information or advice to the public.",
        "review": "a text that judges something and recommends it or not.", "essay": "a formal, structured piece of extended writing."}

# ------------------------------------------------------------ 4. sensory description
SE = [(s, "sight") for s in ["Golden light spilled across the rooftops.", "Crimson leaves littered the path.", "The sea glittered like broken glass.", "Shadows stretched across the empty square.",
                             "Neon signs flickered in the rain.", "A thin silver moon hung over the hills.", "The market was a blur of bright fabrics.", "Pale mist hid the far bank of the river."]] + \
     [(s, "sound") for s in ["Gulls screamed above the harbour.", "The kettle whistled in the kitchen.", "Thunder rumbled in the distance.", "Footsteps echoed down the corridor.",
                             "Leaves rustled in the breeze.", "Traffic roared along the motorway.", "A dog barked somewhere in the dark.", "Rain drummed on the tin roof."]] + \
     [(s, "smell") for s in ["The scent of fresh bread drifted from the bakery.", "The smoky smell of the bonfire hung in the air.", "The damp cellar stank of mould.",
                             "Sweet lavender perfumed the garden.", "The air reeked of diesel and oil.", "A whiff of salt came off the sea.", "Freshly cut grass filled the air with its scent.",
                             "The old book smelt musty and sweet."]] + \
     [(s, "touch") for s in ["The icy wind bit at her fingers.", "Rough bark scraped against his palm.", "The sand was warm beneath her feet.", "Sticky sweat clung to his shirt.",
                             "The velvet cushion felt soft and smooth.", "Sharp gravel dug into my knees.", "The handrail was slippery with rain.", "Her cheeks stung in the freezing air."]] + \
     [(s, "taste") for s in ["The lemon was so sour it made him wince.", "Salty spray left a bitter taste on her lips.", "The hot chocolate was rich and sweet.",
                             "The medicine tasted bitter and metallic.", "Fresh strawberries burst with sweetness on her tongue.", "The curry was fiery and full of spice.",
                             "Stale bread tasted of cardboard.", "The tea was strong and slightly bitter."]]
D_SE = {"sight": "what you can see: colour, light and shape.", "sound": "what you can hear.", "smell": "what you can smell.",
        "touch": "what you can feel on your skin: texture and temperature.", "taste": "what you can taste."}

# ------------------------------------------------------------ 5. connotations
CN = [(s, "danger") for s in ["A figure [lurked] in the shadows.", "The cliff edge was [treacherous].", "Black clouds [loomed] over the town.", "A [menacing] growl came from the cave.",
                              "The ice was [perilously] thin.", "Wolves [prowled] beyond the fence."]] + \
     [(s, "wealth") for s in ["The hall was decorated in [lavish] gold.", "Guests arrived at the [opulent] mansion.", "She wore a [luxurious] silk gown.",
                              "The table was [laden] with fine food.", "Their [extravagant] party lasted all night.", "Diamonds [glittered] on every finger."]] + \
     [(s, "innocence") for s in ["The baby gave a [pure] smile.", "A [spotless] white dress hung on the door.", "The lamb [skipped] across the meadow.",
                                 "Her [wide-eyed] face looked up at him.", "The [unspoilt] snow lay untouched.", "A [gentle] dove settled on the branch."]] + \
     [(s, "decay") for s in ["The [crumbling] walls let in the rain.", "Paint [peeled] from the door.", "A [rotting] fence surrounded the garden.",
                             "The [derelict] factory stood empty.", "[Rusting] cars lined the road.", "The flowers had [withered] in the vase."]] + \
     [(s, "power") for s in ["The castle [towered] over the valley.", "His [commanding] voice silenced the room.", "The general [seized] control of the city.",
                             "A [mighty] river carved through the rock.", "The queen [dominated] the meeting.", "The engine [thundered] into life."]] + \
     [(s, "freedom") for s in ["Gulls [soared] high above the cliffs.", "She ran across the [open] moor.", "The horses [galloped] across the plain.",
                               "At last the prisoner was [released].", "The kite [drifted] wherever the wind took it.", "We [roamed] the hills all summer."]]
D_CN = {"danger": "suggesting threat or risk.", "wealth": "suggesting riches and luxury.", "innocence": "suggesting purity and youth.",
        "decay": "suggesting neglect and falling apart.", "power": "suggesting strength and control.", "freedom": "suggesting escape and having no limits."}

# ------------------------------------------------------------ 6. spelling for GCSE
SP = [("I am ___ coming to the party.", "definitely", ["definately", "defiantly", "definatly"], "<b>definitely</b> contains the word finite."),
      ("Keep the two groups ___.", "separate", ["seperate", "separete", "seprate"], "There is <b>a rat</b> in sep<b>a</b>rate."),
      ("Is it ___ to bring a coat?", "necessary", ["neccessary", "necesary", "neccesary"], "One collar, two sleeves: one c, two s’s."),
      ("The hotel offers cheap ___.", "accommodation", ["accomodation", "acommodation", "accommadation"], "Double c and double m."),
      ("Please don’t ___ me in front of my friends.", "embarrass", ["embarass", "embaras", "embarras"], "Double r and double s."),
      ("This was a rare ___.", "occurrence", ["occurence", "ocurrence", "occurrance"], "Double c, double r, and -ence."),
      ("My ___ told me to tell the truth.", "conscience", ["concience", "consience", "conscence"], "con + science."),
      ("Was the patient ___ after the fall?", "conscious", ["concious", "consious", "consciuos"], "Remember the sc: con-sc-ious."),
      ("The drummer kept a steady ___.", "rhythm", ["rythm", "rhythym", "rhythem"], "rhythm has no vowel after the h: r-h-y-t-h-m."),
      ("This is just the ___.", "beginning", ["begining", "beggining", "beginnig"], "Double the n before -ing."),
      ("I can’t ___ it!", "believe", ["beleive", "belive", "beleave"], "i before e: bel<b>ie</b>ve."),
      ("Did you ___ my message?", "receive", ["recieve", "receeve", "receve"], "e before i after c: rec<b>ei</b>ve."),
      ("The ___ announced new laws.", "government", ["goverment", "govenment", "governmant"], "Remember the n: gover<b>n</b>ment."),
      ("We must protect the ___.", "environment", ["enviroment", "enviornment", "environmant"], "Remember the n: enviro<b>n</b>ment."),
      ("Watch the rabbit ___!", "disappear", ["dissappear", "disapear", "dissapear"], "dis + appear: one s, double p."),
      ("I didn’t want to ___ my parents.", "disappoint", ["dissapoint", "disapoint", "dissappoint"], "dis + appoint: one s, double p."),
      ("The test is ___ morning.", "tomorrow", ["tommorow", "tomorow", "tommorrow"], "One m, double r."),
      ("Wait ___ the bell rings.", "until", ["untill", "untell", "intil"], "until has only one l."),
      ("What a ___ sunset!", "beautiful", ["beautifull", "beutiful", "beatiful"], "b-e-a-u: big elephants are useful."),
      ("Her ___ sells cakes.", "business", ["buisness", "bussiness", "busness"], "bus + i + ness."),
      ("She is very ___ and makes her own choices.", "independent", ["independant", "indipendent", "independint"], "Ends in -ent."),
      ("Leave the building ___.", "immediately", ["immediatly", "imediately", "immediatley"], "immediate + ly."),
      ("Write your ___ on the envelope.", "address", ["adress", "addres", "adresss"], "Double d and double s."),
      ("They had a loud ___.", "argument", ["arguement", "argumant", "argumint"], "Drop the e of argue."),
      ("There was an ___ silence.", "awkward", ["akward", "awkard", "awkwerd"], "Two w’s: a-w-k-w-ard."),
      ("Work hard and you will ___ your goals.", "achieve", ["acheive", "achive", "acheve"], "i before e: ach<b>ie</b>ve."),
      ("I tried to ___ him to come.", "persuade", ["persuaid", "perswade", "pursuade"], "per + suade."),
      ("It is a ___ to meet you.", "privilege", ["priviledge", "privelege", "privilage"], "No d in privilege."),
      ("Which book would you ___?", "recommend", ["reccomend", "recomend", "reccommend"], "One c, double m."),
      ("Yours ___,", "sincerely", ["sincerly", "sinceerly", "sincerelly"], "sincere + ly."),
      ("What a lovely ___!", "surprise", ["suprise", "surprize", "surprice"], "sur + prise."),
      ("That noise was really ___.", "weird", ["wierd", "wiered", "weerd"], "weird breaks the i before e rule."),
      ("I lost my ___ on the bus.", "possessions", ["posessions", "possesions", "posesions"], "Two pairs of double s."),
      ("This phone has a two-year ___.", "guarantee", ["garantee", "guarentee", "guarrantee"], "g-u-a-r-a-n-t-e-e."),
      ("We stood in a long ___.", "queue", ["que", "queu", "cue"], "queue: q-u-e-u-e."),
      ("She speaks three ___ languages.", "foreign", ["foriegn", "forein", "forign"], "foreign breaks the i before e rule."),
      ("My birthday is in ___.", "February", ["Febuary", "Feburary", "Februray"], "Remember the first r: Feb<b>r</b>uary."),
      ("I borrowed a book from the ___.", "library", ["libary", "liberry", "librery"], "Remember the first r: lib<b>r</b>ary."),
      ("Please don’t ___ me.", "interrupt", ["interupt", "intterupt", "interrup"], "inter + rupt: double r."),
      ("This is a great ___.", "opportunity", ["oppertunity", "oportunity", "opportunaty"], "Double p, then -ortunity."),
      ("The play was a huge ___.", "success", ["sucess", "succes", "succsess"], "Double c and double s."),
      ("A wedding is a special ___.", "occasion", ["ocassion", "occassion", "ocasion"], "Double c, one s."),
      ("The two lines are ___.", "parallel", ["paralell", "parralel", "parallell"], "Double l in the middle: para<b>ll</b>el."),
      ("He was ___ for a drink.", "desperate", ["desparate", "desprate", "desperite"], "There is a <b>per</b> in desperate."),
      ("I like fruit, ___ apples.", "especially", ["expecially", "especialy", "espescially"], "e + special + ly."),
      ("It was an amazing ___.", "experience", ["experiance", "expirience", "experence"], "Ends in -ence."),
      ("I am ___ for your help.", "grateful", ["greatful", "gratefull", "gratful"], "grate + ful (not great)."),
      ("Write a ___ about the poem.", "paragraph", ["paragragh", "paragraf", "parragraph"], "para + graph.")]

UNITS = [
    ("assessment-objectives", 1, cu("R", "Understand the GCSE English Language assessment objectives AO1 to AO6 for reading and writing.",
        "GCSE English Language Assessment Objectives", "Assessment objectives", "Free Year 10 GCSE English Language worksheets on the assessment objectives AO1 to AO6: what each question is really asking. 100 questions with answers.",
        "Know what each question is testing", "AO1 find, AO2 analyse, AO3 compare, AO4 evaluate, AO5 content and organisation, AO6 accuracy.",
        L("<ul><li><b>AO1</b>: find and interpret information</li><li><b>AO2</b>: analyse language and structure</li><li><b>AO3</b>: compare two texts</li>"
          "<li><b>AO4</b>: evaluate critically</li><li><b>AO5</b>: content and organisation of your writing</li><li><b>AO6</b>: vocabulary, sentences, spelling and punctuation</li></ul>",
          [("Compare how the two writers convey their attitudes to travel.", ["Two texts are compared."], "AO3")],
          ["Retelling the story in an AO2 question instead of analysing methods.", "Giving no personal judgement in an AO4 question."]),
        [("Which assessment objectives apply to the writing paper?", "AO5 for content and organisation, and AO6 for technical accuracy."),
         ("What do ‘explicit’ and ‘implicit’ mean in AO1?", "Explicit information is stated directly; implicit information is suggested and must be inferred.")],
        AO, D_AO, {"id": "Which assessment objective is this task mainly testing?", "find": "Which task mainly tests {L}?", "odd": "Which task does <b>not</b> mainly test {L}?",
                   "def": "Which assessment objective asks you to {D}", "mean": "What does {L} ask you to do?", "expl": "<b>{L}</b> asks you to {D}"}, quote=False)),
    ("narrative-structure", 2, cu("R", "Analyse how writers structure narratives, from exposition to resolution (GCSE English Language, AO2).",
        "Narrative Structure: Exposition to Resolution", "Narrative structure", "Free Year 10 GCSE English Language worksheets on narrative structure: exposition, inciting incident, rising action, climax, falling action and resolution. 100 questions with answers.",
        "Stories follow a shape", "Exposition, inciting incident, rising action, climax, falling action and resolution give a story its shape.",
        L("<ol><li><b>Exposition</b>: characters and setting</li><li><b>Inciting incident</b>: the problem starts</li><li><b>Rising action</b>: tension builds</li>"
          "<li><b>Climax</b>: the turning point</li><li><b>Falling action</b>: straight after the climax</li><li><b>Resolution</b>: the ending</li></ol>",
          [("Leo finds a strange key buried in his garden.", ["This event starts the problem."], "inciting incident")], ["Calling every exciting moment the climax.", "Mixing up the inciting incident with the exposition."]),
        [("Why does structure matter in the exam?", "Structure questions ask how the writer orders events and shifts focus to interest the reader."),
         ("Do all stories follow this shape?", "Many do, but writers may start in the middle or leave the ending unresolved for effect.")],
        NS, D_NS, {"id": "Which part of the narrative structure is this?", "find": "Which event belongs to the {L}?", "odd": "Which event does <b>not</b> belong to the {L}?",
                   "def": "Which stage is {D}", "mean": "What is the {L}?"}, quote=False)),
    ("forms-of-non-fiction-writing", 3, cu("W", "Write in a range of non-fiction forms, matching conventions to purpose and audience (GCSE English Language, AO5).",
        "Forms: Letters, Articles, Speeches and More", "Forms of writing", "Free Year 10 GCSE English Language worksheets on the conventions of letters, articles, speeches, leaflets, reviews and essays. 100 questions with answers.",
        "Each form has its own conventions", "Letters have greetings and sign-offs, articles have headlines, speeches address listeners and leaflets use headings.",
        L("<ul><li><b>Letter</b>: Dear …, Yours sincerely / faithfully</li><li><b>Article</b>: headline, strapline, byline</li><li><b>Speech</b>: addresses the audience</li>"
          "<li><b>Leaflet</b>: headings, bullet points</li><li><b>Review</b>: verdict and rating</li><li><b>Essay</b>: introduction, paragraphs, conclusion</li></ul>",
          [("It ends with ‘Yours faithfully’.", ["A formal sign-off for an unnamed reader."], "letter")], ["Using Yours sincerely after Dear Sir or Madam.", "Forgetting the audience in a speech."]),
        [("When do I use Yours faithfully?", "When you began with Dear Sir or Madam."), ("Do I need to draw a leaflet in the exam?", "No. Use headings and clear sections; pictures are not needed.")],
        FO, D_FO, {"id": "Which form of writing has this feature?", "find": "Which is a feature of a {L}?", "odd": "Which is <b>not</b> a feature of a {L}?",
                   "def": "Which form is {D}", "mean": "What is a {L}?"}, quote=False)),
    ("sensory-description", 4, cu("W", "Use sensory detail in descriptive writing (GCSE English Language, AO5 and AO6).",
        "Sensory Description: Sight, Sound, Smell, Touch, Taste", "Sensory description", "Free Year 10 GCSE English Language worksheets on sensory description for creative writing. 100 questions with answers.",
        "Write for all five senses", "Strong description goes beyond sight: add sounds, smells, textures and tastes.",
        L("<ul><li><b>Sight</b>: Golden light spilled across the rooftops.</li><li><b>Sound</b>: Gulls screamed above the harbour.</li><li><b>Smell</b>: The cellar stank of mould.</li>"
          "<li><b>Touch</b>: The icy wind bit at her fingers.</li><li><b>Taste</b>: The tea was strong and bitter.</li></ul>",
          [("Rain drummed on the tin roof.", ["drummed is a sound."], "sound")], ["Describing only what you can see.", "Listing senses one by one instead of weaving them in."]),
        [("How many senses should I use?", "Use the ones that fit the scene; two or three well chosen details work better than a list."),
         ("Is ‘bitter’ always taste?", "No. It can describe cold wind (touch) or feelings; check what it describes.")],
        SE, D_SE, {"id": "Which sense does this description appeal to?", "find": "Which sentence appeals to {L}?", "odd": "Which sentence does <b>not</b> appeal to {L}?",
                   "def": "Which sense is {D}", "mean": "What does description of {L} focus on?"})),
    ("connotations", 5, cu("R", "Analyse the connotations of writers’ word choices (GCSE English Language, AO2).",
        "Connotations of Word Choice", "Connotations", "Free Year 10 GCSE English Language worksheets on connotations: words that suggest danger, wealth, innocence, decay, power and freedom. 100 questions with answers.",
        "Words carry hidden meanings", "lurked suggests danger, opulent suggests wealth and crumbling suggests decay: say what a word suggests, not just what it means.",
        L("<p>A word’s <b>connotations</b> are the ideas and feelings it suggests.</p><ul><li>lurked → danger</li><li>opulent → wealth</li><li>spotless → innocence</li>"
          "<li>crumbling → decay</li><li>towered → power</li><li>soared → freedom</li></ul>",
          [("A figure [lurked] in the shadows.", ["lurked suggests hiding with bad intentions."], "danger")], ["Only giving the dictionary meaning.", "Saying a word ‘creates a picture’ without explaining which one."]),
        [("What is the difference between meaning and connotation?", "Meaning is what the word says; connotation is what it suggests."),
         ("How do I write about connotations?", "Quote the word, name the connotation and explain its effect on the reader.")],
        CN, D_CN, {"id": "What does the underlined word suggest?", "find": "In which sentence does the underlined word suggest {L}?",
                   "odd": "In which sentence does the underlined word <b>not</b> suggest {L}?", "def": "Which idea is {D}", "mean": "Which description fits words that suggest {L}?",
                   "expl": "The word suggests <b>{L}</b>: {D}"})),
    ("spelling-for-gcse", 6, bu("S", "Spell commonly misspelt words accurately in extended writing (GCSE English Language, AO6).",
        "Spelling for GCSE", "GCSE spelling", "Free Year 10 GCSE English Language worksheets on commonly misspelt words: definitely, separate, necessary, embarrass, conscience and more. 100 questions with answers.",
        "Accurate spelling earns AO6 marks", "Learn the tricky parts: definitely, separate, necessary, accommodation, embarrass, rhythm and receive.",
        L("<ul><li>defin<b>i</b>tely, sep<b>a</b>rate</li><li>ne<b>c</b>e<b>ss</b>ary, a<b>cc</b>o<b>mm</b>odation, emba<b>rr</b>a<b>ss</b></li><li>rec<b>ei</b>ve, bel<b>ie</b>ve, w<b>ei</b>rd</li></ul>",
          [("I am ___ coming to the party.", ["definitely contains finite."], "definitely")], ["Trusting spellcheck instead of learning tricky words.", "Doubling the wrong letter."]),
        [("How much is spelling worth?", "Spelling is part of AO6, which covers vocabulary, sentence structure, spelling and punctuation."),
         ("What is the best way to learn tricky words?", "Find the tricky part, use a memory trick, then write the word from memory.")],
        SP, ["Complete with the correct spelling", "Which sentence is spelt correctly?", "Spot the spelling mistake"])),
]
