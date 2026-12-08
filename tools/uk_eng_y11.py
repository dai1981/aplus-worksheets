# -*- coding: utf-8 -*-
"""UK English Year 11 (KS4, GCSE English Language subject content and assessment objectives). All examples written for this site."""
from uk_ks3e import cu, bu, L

# ------------------------------------------------------------ 1. 19th-century vocabulary
NC = [(s, "face") for s in ["Her [countenance] grew pale at the news.", "A smile spread over his [countenance].", "The stranger’s [visage] was hidden by a hood.",
                            "I shall never forget her gentle [countenance].", "His [visage] was lined with care."]] + \
     [(s, "miserable") for s in ["The [wretched] child had no shoes.", "We found the dog in a [wretched] state.", "She felt utterly [forlorn] after he left.",
                                 "A [forlorn] figure sat by the empty grate.", "They lived a [wretched] life in the workhouse."]] + \
     [(s, "try") for s in ["I shall [endeavour] to arrive before noon.", "We must [strive] to do better.", "He made every [endeavour] to help the poor.",
                           "She [strove] to keep the family together.", "Let us [endeavour] to be kind."]] + \
     [(s, "annoyed") for s in ["Mr Grey was greatly [vexed] by the delay.", "The noise [vexed] the old gentleman.", "She was [irked] by his rudeness.",
                               "Do not [vex] your mother with such questions.", "He seemed [irked] at being kept waiting."]] + \
     [(s, "home") for s in ["They returned to their humble [abode].", "The cottage was a modest [dwelling].", "Welcome to my [abode], said the old man.",
                            "Each [dwelling] in the street was crowded.", "The family had no fixed [abode]."]] + \
     [(s, "cheerful") for s in ["The [jovial] innkeeper greeted us warmly.", "We spent a [merry] evening by the fire.", "A [jovial] laugh rang through the hall.",
                                "The children were [merry] at Christmas.", "He was a [jovial] fellow, loved by all."]] + \
     [(s, "very poor") for s in ["The [destitute] family begged in the street.", "Many workers were left [impoverished].", "She was [destitute] after the factory closed.",
                                 "The [impoverished] village had no school.", "The charity helped the [destitute] of London."]]
D_NC = {"face": "countenance or visage", "miserable": "wretched or forlorn", "try": "endeavour or strive", "annoyed": "vexed or irked",
        "home": "abode or dwelling", "cheerful": "jovial or merry", "very poor": "destitute or impoverished"}

# ------------------------------------------------------------ 2. writer’s attitude
AT = [(s, "sarcastic") for s in ["Oh wonderful, another three-hour delay. Just what every traveller dreams of.", "Of course the new car park is brilliant – if you enjoy queuing.",
                                 "What a triumph of planning: a bus stop with no buses.", "I’m sure the shiny new logo will fix the leaking roof.",
                                 "Nothing says ‘fun day out’ like paying twelve pounds for a sandwich.", "Yes, because ignoring the problem has worked so well so far."]] + \
     [(s, "nostalgic") for s in ["I still remember the smell of my grandmother’s kitchen on Sunday mornings.", "Those long summers by the river were the happiest days of my life.",
                                 "Back then, the whole street played football until dark.", "I miss the old corner shop and its jars of sweets.",
                                 "Whenever I hear that song, I am sixteen again.", "Our tiny flat was cramped, but it was full of laughter."]] + \
     [(s, "outraged") for s in ["It is a scandal that children are going hungry in one of the richest countries on earth.",
                                "How dare the council close the only library in town?", "This decision is a disgrace and must be reversed immediately.",
                                "I am furious that nobody has been held responsible.", "Such cruelty to animals should never be tolerated.",
                                "It is unacceptable that patients wait twelve hours to be seen."]] + \
     [(s, "admiring") for s in ["Her courage in the face of danger was remarkable.", "The volunteers work tirelessly and never ask for thanks.",
                                "What the nurses achieved that night was nothing short of heroic.", "The young scientist’s idea is simply brilliant.",
                                "I have never met anyone as generous as my old teacher.", "The architect’s design is graceful, bold and inspiring."]] + \
     [(s, "sympathetic") for s in ["We should remember how lonely the long winter nights must be for elderly people.", "It must be terrifying to arrive in a new country with nothing.",
                                   "The families who lost their homes deserve our support.", "My heart goes out to the young carers who rarely get a break.",
                                   "Imagine how frightened the children must have felt.", "These workers have struggled for years, often in silence."]] + \
     [(s, "optimistic") for s in ["I believe the next generation will solve problems we thought impossible.", "With a little effort, our town could be thriving again by next year.",
                                  "The future of the high street looks bright.", "Every small change brings us closer to a cleaner planet.",
                                  "There is every reason to hope that the river will recover.", "Better days are surely ahead for the team."]]
D_AT = {"sarcastic": "mocking, saying the opposite of what is meant.", "nostalgic": "looking back fondly at the past.", "outraged": "very angry about something unfair.",
        "admiring": "full of praise and respect.", "sympathetic": "showing understanding and care for people who suffer.", "optimistic": "hopeful about the future."}

# ------------------------------------------------------------ 3. structural shifts
SH = [(s, "shift in time") for s in ["The text jumps forward ten years.", "The narrator suddenly remembers her childhood.", "The final paragraph moves to the next morning.",
                                     "The story leaps back to the night of the accident.", "The writer moves from the present to the past.", "Years pass between one section and the next."]] + \
     [(s, "shift in place") for s in ["The focus moves from the busy town to the quiet forest.", "The scene changes from inside the house to the garden.",
                                      "The text moves from the beach to the cliffs above.", "We leave the classroom and follow her home.",
                                      "The action switches from the city to a remote island.", "The narrator walks from the market to the harbour."]] + \
     [(s, "zooming in") for s in ["The text moves from a view of the whole valley to a single leaf.", "After describing the crowd, the writer focuses on one child’s face.",
                                  "The camera-like view narrows from the street to a cracked window.", "From the vast ocean, the focus closes in on a tiny boat.",
                                  "The description narrows from the building to a rusty key in the lock.", "We move from the whole room to a photograph on the shelf."]] + \
     [(s, "change in mood") for s in ["The calm beach scene suddenly becomes threatening.", "The cheerful party turns tense when the door bursts open.",
                                      "After the sad opening, the ending is hopeful.", "Peaceful silence gives way to panic.",
                                      "The light, playful tone darkens halfway through.", "The fear of the night turns to relief at dawn."]] + \
     [(s, "change of perspective") for s in ["The narrative switches from Ben’s viewpoint to his sister’s.", "We now see events through the eyes of the old dog.",
                                             "The text moves from a first-person account to a narrator who knows everything.", "The second half is told by the villain.",
                                             "The point of view changes from the child to the teacher.", "We suddenly hear the same events from the stranger’s side."]] + \
     [(s, "return to the opening") for s in ["The final line echoes the first line of the text.", "The text ends where it began, at the same bus stop.",
                                             "The closing image of the empty swing repeats the opening.", "The last paragraph comes back to the storm described at the start.",
                                             "The writer finishes with the same question she asked at the beginning.", "The ending mirrors the opening scene."]]
D_SH = {"shift in time": "a move forward or back in time.", "shift in place": "a move to a different setting.", "zooming in": "moving from a wide view to a small detail.",
        "change in mood": "a change in the atmosphere or feeling.", "change of perspective": "a change in whose point of view we follow.",
        "return to the opening": "an ending that echoes the beginning."}

# ------------------------------------------------------------ 4. spoken language features
SL = [(s, "filler") for s in ["It was, um, really late.", "So, er, what time is the bus?", "I was, like, totally shocked.", "Well, erm, I’m not sure.",
                              "The film was, uh, quite long.", "I mean, um, it’s fine."]] + \
     [(s, "hedge") for s in ["I might be wrong, but I think it starts at six.", "Perhaps we could try another way.", "I suppose it could work.",
                             "It seems to me that the plan is too expensive.", "I’m not certain, but it may have been Tom.", "Possibly the shop is closed today."]] + \
     [(s, "false start") for s in ["I went – no, we went to the park.", "She said – actually, she didn’t say anything.", "Can you – could you pass the salt?",
                                   "The meeting is on – it’s on Thursday.", "We should – let’s just leave it.", "He’s got a – he’s got two dogs."]] + \
     [(s, "tag question") for s in ["It’s cold today, isn’t it?", "You’ve finished, haven’t you?", "She can swim, can’t she?", "They weren’t there, were they?",
                                    "We’re late again, aren’t we?", "He likes football, doesn’t he?"]] + \
     [(s, "back-channelling") for s in ["Listener: ‘Mm-hm.’", "Listener: ‘Yeah, yeah.’", "Listener: ‘Right…’", "Listener: ‘Uh-huh, go on.’",
                                        "Listener: ‘Really? Wow.’", "Listener: ‘I see.’"]] + \
     [(s, "vague language") for s in ["We bought snacks and stuff.", "There were loads of people there.", "Bring a jumper or something.",
                                      "It costs about twenty quid or so.", "She’s into music, art, that sort of thing.", "We just chatted and whatever."]]
D_SL = {"filler": "a sound or word that fills a pause, such as um, er or like.", "hedge": "language that softens a statement or makes it less certain.",
        "false start": "beginning to say something, stopping and starting again.", "tag question": "a short question added to the end of a statement.",
        "back-channelling": "short responses a listener gives to show they are following.", "vague language": "imprecise words such as stuff, loads or or something."}

# ------------------------------------------------------------ 5. comparing writers (connectives)
CMP = [("___ writers describe the sea as dangerous.", "Both", ["Whereas", "Unlike", "However"], "<b>Both</b> shows the writers are similar."),
       ("Source A praises the city, ___ Source B criticises it.", "whereas", ["similarly", "likewise", "also"], "<b>whereas</b> shows a contrast."),
       ("Writer A is hopeful. ___, Writer B is full of despair.", "In contrast", ["Similarly", "Likewise", "Equally"], "<b>In contrast</b> introduces a difference."),
       ("Writer A uses statistics. ___, Writer B relies on facts and figures.", "Similarly", ["However", "In contrast", "On the other hand"], "<b>Similarly</b> introduces a likeness."),
       ("___ Writer A, Writer B enjoys the countryside.", "Like", ["Unlike", "Whereas", "Although"], "<b>Like</b> means in the same way as."),
       ("___ Writer A, Writer B dislikes the countryside.", "Unlike", ["Like", "Similarly", "Both"], "<b>Unlike</b> introduces a difference."),
       ("Source A is formal, ___ Source B is chatty.", "while", ["similarly", "likewise", "equally"], "<b>while</b> can show contrast."),
       ("Writer A feels proud of her town. Writer B ___ feels proud of his.", "also", ["however", "whereas", "unlike"], "<b>also</b> shows a similarity."),
       ("Writer A is critical of zoos. ___, Writer B supports them.", "However", ["Likewise", "Similarly", "Also"], "<b>However</b> signals a contrast."),
       ("Writer A uses humour. Writer B, ___, is serious throughout.", "on the other hand", ["likewise", "similarly", "too"], "<b>on the other hand</b> signals a contrast."),
       ("Writer A describes the storm vividly, and Writer B does ___.", "too", ["however", "whereas", "unlike"], "<b>too</b> shows a similarity."),
       ("Writer A admires the hero. ___, Writer B shows great respect for her.", "Likewise", ["However", "In contrast", "Whereas"], "<b>Likewise</b> means in the same way."),
       ("___ both writers dislike the noise, only Writer A wants to move away.", "Although", ["Similarly", "Likewise", "Both"], "<b>Although</b> introduces a contrast in one sentence."),
       ("___ writers use first-person narration.", "Both", ["Each of", "Neither", "Unlike"], "<b>Both</b> writers + plural verb."),
       ("Neither writer ___ about the cost.", "talks", ["talk", "talking", "are talking"], "<b>Neither</b> takes a singular verb."),
       ("Each writer ___ a different view of school.", "gives", ["give", "giving", "are giving"], "<b>Each</b> takes a singular verb."),
       ("Source A was written in 1858, ___ Source B was written last year.", "whereas", ["likewise", "similarly", "also"], "<b>whereas</b> contrasts the dates."),
       ("Writer A is angry about litter. ___, Writer B is furious about pollution.", "Similarly", ["In contrast", "However", "Whereas"], "Both writers are angry, so use <b>Similarly</b>."),
       ("Writer A loves winter, ___ Writer B hates the cold.", "but", ["and also", "likewise", "similarly"], "<b>but</b> shows a contrast."),
       ("Writer A ends on a hopeful note; Writer B, ___, ends with a warning.", "by contrast", ["likewise", "similarly", "too"], "<b>by contrast</b> signals a difference."),
       ("Writer A describes the market in detail, ___ Writer B only mentions it briefly.", "whereas", ["similarly", "and likewise", "equally"], "<b>whereas</b> shows a contrast."),
       ("Writer A is more positive ___ Writer B.", "than", ["then", "that", "as"], "Use <b>than</b> to compare."),
       ("Source B is as critical ___ Source A.", "as", ["than", "like", "then"], "as … <b>as</b> shows equality."),
       ("Both writers ___ the importance of family.", "stress", ["stresses", "stressing", "is stressing"], "<b>Both</b> takes a plural verb."),
       ("Writer A ___ the reader directly, unlike Writer B.", "addresses", ["address", "addressing", "are addressing"], "One writer takes a singular verb."),
       ("Writer B uses lists of three, ___ does Writer A.", "as", ["than", "like", "whereas"], "<b>as does</b> shows a similarity."),
       ("Writer A uses a calm tone. ___, Writer B’s tone is urgent.", "Conversely", ["Likewise", "Similarly", "Equally"], "<b>Conversely</b> introduces the opposite."),
       ("Writer A thinks school is too long, and ___ does Writer B.", "so", ["neither", "but", "whereas"], "<b>so does</b> shows agreement."),
       ("Writer A doesn’t enjoy travel, and ___ does Writer B.", "neither", ["so", "too", "also"], "After a negative, use <b>neither does</b>."),
       ("Writer A focuses on the past, ___ Writer B looks to the future.", "while", ["likewise", "similarly", "too"], "<b>while</b> shows a contrast."),
       ("Writer A believes the city is unsafe. ___, Writer B argues it is safer than ever.", "On the other hand", ["Likewise", "Similarly", "In the same way"], "<b>On the other hand</b> signals the opposite view."),
       ("Writer B describes the beach ___ the same way as Writer A.", "in", ["on", "at", "by"], "<b>in the same way</b>."),
       ("___ the same way, both writers end with a question.", "In", ["On", "At", "By"], "<b>In the same way</b> introduces a similarity."),
       ("Both writers ___ worried about the future.", "are", ["is", "was being", "be"], "<b>Both</b> + plural verb."),
       ("Writer A ___ worried about the future.", "is", ["are", "were", "be"], "One writer + singular verb."),
       ("The writers ___ about the same journey.", "write", ["writes", "writing", "is writing"], "Plural subject + plural verb."),
       ("Writer B is ___ sarcastic than Writer A.", "more", ["most", "much", "many"], "Use <b>more</b> to compare two writers."),
       ("Writer A ___ the war as glorious, whereas Writer B shows its horror.", "presents", ["present", "presenting", "are presenting"], "One writer + singular verb."),
       ("Writer A is nostalgic. Writer B, ___, is critical of the past.", "however", ["likewise", "similarly", "too"], "<b>however</b> signals a contrast."),
       ("Writer A feels sorry for the workers, ___ Writer B blames them.", "yet", ["and so", "likewise", "also"], "<b>yet</b> shows a contrast."),
       ("Both sources ___ the same event.", "describe", ["describes", "describing", "is describing"], "<b>Both</b> + plural verb."),
       ("___ Source A nor Source B mentions the cost.", "Neither", ["Either", "Both", "Not"], "<b>Neither … nor</b>."),
       ("___ Source A or Source B could be used as evidence.", "Either", ["Neither", "Both", "Whether"], "<b>Either … or</b>.")]

# ------------------------------------------------------------ 6. proofreading and accuracy
PR = [("The pupils left ___ bags in the hall.", "their", ["there", "they’re", "thier"], "<b>their</b> shows belonging."),
      ("___ going to be a storm tonight.", "There’s", ["Theirs", "Their’s", "Theres"], "<b>There’s</b> = there is."),
      ("The list of names ___ on the wall.", "is", ["are", "were", "be"], "The subject is <b>list</b> (singular)."),
      ("One of the windows ___ broken.", "was", ["were", "are", "be"], "The subject is <b>one</b> (singular)."),
      ("The results of the survey ___ surprising.", "were", ["was", "is", "has been"], "The subject is <b>results</b> (plural)."),
      ("Yesterday she ___ the bus and went home.", "caught", ["catches", "catched", "catch"], "Keep the tense consistent: past."),
      ("He opened the door and ___ inside.", "looked", ["looks", "is looking", "look"], "Keep the tense consistent: past."),
      ("The children’s toys ___ everywhere.", "were", ["was", "is", "has been"], "The subject is <b>toys</b> (plural)."),
      ("It was raining heavily ___ we stayed indoors.", "so", [", ", "; so,", "however"], "Use a conjunction to join the clauses."),
      ("I wanted to go out; ___, it was too late.", "however", ["but", "and", "so"], "After a semi-colon, use <b>however,</b>."),
      ("The ___ coats were hung by the door.", "visitors’", ["visitor’s", "visitors", "visitor’s’"], "Plural owners ending in s: <b>visitors’</b>."),
      ("My ___ car is red.", "brother’s", ["brothers", "brothers’", "brother"], "One brother owns the car: <b>brother’s</b>."),
      ("The ___ changing room was locked.", "women’s", ["womens’", "womens", "woman’s’"], "Irregular plural + ’s: <b>women’s</b>."),
      ("We ___ have left earlier.", "should", ["should of", "shoulded", "shall of"], "should have, never should of."),
      ("The team played ___ in the second half.", "well", ["good", "goodly", "nicely good"], "Use the adverb <b>well</b>."),
      ("Neither of the answers ___ correct.", "is", ["are", "were", "be"], "<b>Neither</b> takes a singular verb."),
      ("The data ___ been checked.", "has", ["have been", "having", "is been"], "In most GCSE writing, ‘the data has’ is accepted."),
      ("I saw ___ elephant at the zoo.", "an", ["a", "the an", "one an"], "Use <b>an</b> before a vowel sound."),
      ("She is ___ honest person.", "an", ["a", "the an", "one an"], "honest begins with a vowel sound: <b>an</b>."),
      ("He is ___ university student.", "a", ["an", "the an", "a an"], "university begins with a ‘y’ sound: <b>a</b>."),
      ("The museum is open ___ Monday to Friday.", "from", ["since", "for", "by"], "<b>from</b> … to."),
      ("I have lived here ___ 2015.", "since", ["for", "from", "by"], "Use <b>since</b> with a point in time."),
      ("Everybody ___ their own locker.", "has", ["have", "having", "are having"], "<b>Everybody</b> takes a singular verb."),
      ("Each pupil must bring ___ own lunch.", "their", ["there", "they’re", "his’"], "<b>their</b> can refer to one person."),
      ("I ___ to the shops yesterday.", "went", ["gone", "goed", "have went"], "Past simple: <b>went</b>."),
      ("By the time we arrived, the film ___ started.", "had", ["has", "have", "was"], "Past perfect: <b>had started</b>."),
      ("If I ___ you, I would apologise.", "were", ["was being", "am", "be"], "Formal subjunctive: if I <b>were</b> you."),
      ("___ you like to come with us?", "Would", ["Wood", "Will", "Wold"], "<b>Would</b> you like …?"),
      ("The dog chased ___ tail.", "its", ["it’s", "its’", "it is"], "<b>its</b> shows belonging."),
      ("I don’t know ___ to laugh or cry.", "whether", ["weather", "wether", "whither"], "<b>whether</b> = if."),
      ("The ___ was terrible all week.", "weather", ["whether", "wether", "weathers’"], "<b>weather</b> = rain, sun and wind."),
      ("He was too tired ___ continue.", "to", ["too", "two", "for"], "too tired <b>to</b> continue."),
      ("This is the ___ book I have ever read.", "best", ["most good", "goodest", "better"], "Superlative of good: <b>best</b>."),
      ("She ran ___ than her sister.", "faster", ["more fast", "fastest", "more faster"], "Comparative: <b>faster</b>."),
      ("We were ___ tired to walk home.", "too", ["to", "two", "so to"], "<b>too</b> = more than enough."),
      ("The ___ of the storm was huge.", "effect", ["affect", "efect", "effecting"], "<b>effect</b> is the noun."),
      ("The storm will ___ thousands of homes.", "affect", ["effect", "afect", "effecting"], "<b>affect</b> is the verb."),
      ("Sam and ___ went to the match.", "I", ["me", "myself", "mine"], "Subject: Sam and <b>I</b>."),
      ("The coach spoke to Sam and ___.", "me", ["I", "myself", "mine"], "Object: Sam and <b>me</b>."),
      ("There ___ three reasons for this.", "are", ["is", "was", "be"], "Three reasons: plural <b>are</b>."),
      ("There ___ a reason for this.", "is", ["are", "were", "be"], "One reason: singular <b>is</b>."),
      ("She ___ never seen snow before.", "had", ["has been", "have", "was"], "<b>had</b> never seen."),
      ("They ___ playing football when it started to rain.", "were", ["was", "is", "be"], "They + <b>were</b>."),
      ("I could ___ believe it.", "hardly", ["hard", "hardy", "hardily"], "<b>hardly</b> = almost not."),
      ("He ___ his homework before dinner.", "finished", ["finish", "finishing", "has finish"], "Past simple: <b>finished</b>.")]
PR = [p for p in PR if p[1] not in ("so", "has")]

UNITS = [
    ("nineteenth-century-vocabulary", 1, cu("V", "Read 19th-century fiction and non-fiction, understanding vocabulary that is less common today (GCSE English Language, AO1).",
        "19th-Century Vocabulary", "19th-century vocabulary", "Free Year 11 GCSE English Language worksheets on 19th-century vocabulary: countenance, wretched, endeavour, vexed, abode, jovial and destitute. 100 questions with answers.",
        "Old texts use familiar ideas in older words", "countenance means face, wretched means miserable, endeavour means try and abode means home.",
        L("<ul><li><b>countenance, visage</b> = face</li><li><b>wretched, forlorn</b> = miserable</li><li><b>endeavour, strive</b> = try</li><li><b>vexed, irked</b> = annoyed</li>"
          "<li><b>abode, dwelling</b> = home</li><li><b>jovial, merry</b> = cheerful</li><li><b>destitute, impoverished</b> = very poor</li></ul>",
          [("Mr Grey was greatly [vexed] by the delay.", ["vexed = annoyed"], "annoyed")], ["Giving up on a sentence because of one unfamiliar word.", "Ignoring the context clues around the word."]),
        [("Why does GCSE include 19th-century texts?", "The exam includes texts from the 19th, 20th and 21st centuries."),
         ("How can I work out an unfamiliar word?", "Use the context: what is happening, and is the word positive or negative?")],
        NC, D_NC, {"id": "What does the underlined word mean?", "find": "In which sentence does the underlined word mean <b>{L}</b>?",
                   "odd": "In which sentence does the underlined word <b>not</b> mean {L}?", "def": "Which modern word has the same meaning as {D}?",
                   "mean": "Which older words mean <b>{L}</b>?", "expl": "<b>{D}</b>: {L}."})),
    ("writers-attitude-and-tone", 2, cu("R", "Identify and evaluate writers’ attitudes and viewpoints in non-fiction (GCSE English Language, AO1, AO3 and AO4).",
        "Writer’s Attitude and Tone", "Writer’s attitude", "Free Year 11 GCSE English Language worksheets on writers’ attitudes: sarcastic, nostalgic, outraged, admiring, sympathetic and optimistic. 100 questions with answers.",
        "Tone reveals the writer’s viewpoint", "Sarcastic, nostalgic, outraged, admiring, sympathetic or optimistic: pick a precise word for the writer’s attitude.",
        L("<ul><li><b>Sarcastic</b>: mocking</li><li><b>Nostalgic</b>: fond of the past</li><li><b>Outraged</b>: angry at injustice</li><li><b>Admiring</b>: full of praise</li>"
          "<li><b>Sympathetic</b>: caring about others’ suffering</li><li><b>Optimistic</b>: hopeful</li></ul>",
          [("How dare the council close the only library in town?", ["How dare shows anger at an injustice."], "outraged")], ["Using vague words such as ‘good’ or ‘bad’ for tone.", "Missing sarcasm and reading it literally."]),
        [("Why does attitude matter for AO3?", "Comparing questions ask you to compare writers’ viewpoints and how they show them."),
         ("How do I spot sarcasm?", "Look for praise that does not fit the situation.")],
        AT, D_AT, {"id": "What is the writer’s attitude?", "find": "Which sentence shows a {L} attitude?", "odd": "Which sentence does <b>not</b> show a {L} attitude?",
                   "def": "Which attitude is {D}", "mean": "What does a {L} attitude show?"})),
    ("structural-shifts", 3, cu("R", "Analyse how writers use shifts in time, place, focus and perspective to structure texts (GCSE English Language, AO2).",
        "Structural Shifts and Focus", "Structural shifts", "Free Year 11 GCSE English Language worksheets on structure: shifts in time and place, zooming in, changes in mood and perspective, and circular endings. 100 questions with answers.",
        "Track where the focus moves", "Shifts in time, place, focus, mood and perspective guide the reader through a text.",
        L("<ul><li><b>Shift in time</b>: forward or back</li><li><b>Shift in place</b>: a new setting</li><li><b>Zooming in</b>: wide view to detail</li>"
          "<li><b>Change in mood</b>: atmosphere changes</li><li><b>Change of perspective</b>: whose eyes we see through</li><li><b>Return to the opening</b>: circular ending</li></ul>",
          [("From the vast ocean, the focus closes in on a tiny boat.", ["Wide view → small detail."], "zooming in")], ["Commenting on language in a structure question.", "Naming a shift without saying why the writer uses it."]),
        [("What words help me write about structure?", "At the start, the focus is on …; then the writer shifts to …; this makes the reader …"),
         ("Why do writers zoom in?", "To draw attention to an important detail.")],
        SH, D_SH, {"id": "Which structural shift is described?", "find": "Which describes {L}?", "odd": "Which does <b>not</b> describe {L}?",
                   "def": "Which shift is {D}", "mean": "What is a {L}?"}, quote=False)),
    ("spoken-language-features", 4, cu("L", "Understand spoken language features and use Standard English in presentations (GCSE English Language, spoken language).",
        "Spoken Language Features", "Spoken language", "Free Year 11 GCSE English Language worksheets on spoken language: fillers, hedges, false starts, tag questions, back-channelling and vague language. 100 questions with answers.",
        "Talk is different from writing", "Speech has fillers, hedges, false starts, tag questions and vague words; formal presentations need Standard English.",
        L("<ul><li><b>Filler</b>: um, er, like</li><li><b>Hedge</b>: perhaps, I suppose</li><li><b>False start</b>: I went – no, we went</li>"
          "<li><b>Tag question</b>: isn’t it?</li><li><b>Back-channelling</b>: mm-hm, yeah</li><li><b>Vague language</b>: and stuff, loads</li></ul>",
          [("It’s cold today, isn’t it?", ["A short question added to a statement."], "tag question")], ["Thinking these features are always mistakes – they are normal in conversation.", "Using vague language in a formal presentation."]),
        [("What is the GCSE Spoken Language endorsement?", "A separate assessment in which you give a presentation, respond to questions and use Standard English."),
         ("Should I use fillers in my presentation?", "Try to avoid them; plan and practise so that you speak fluently.")],
        SL, D_SL, {"id": "Which spoken language feature is used?", "find": "Which example shows a {L}?", "odd": "Which example does <b>not</b> show a {L}?",
                   "def": "Which feature is {D}", "mean": "What is a {L}?"})),
    ("comparing-writers", 5, bu("R", "Compare writers’ ideas and perspectives across two texts, using accurate comparative language (GCSE English Language, AO3).",
        "Comparing Writers: Language for Comparison", "Comparing writers", "Free Year 11 GCSE English Language worksheets on comparing two texts: both, whereas, similarly, in contrast, unlike and neither … nor. 100 questions with answers.",
        "Show likeness and difference clearly", "Both, similarly and likewise show likeness; whereas, in contrast, however and unlike show difference.",
        L("<ul><li>Similar: <b>both, similarly, likewise, also, too, in the same way</b></li><li>Different: <b>whereas, while, however, in contrast, by contrast, on the other hand, unlike</b></li></ul>",
          [("Source A praises the city, ___ Source B criticises it.", ["The views are opposite."], "whereas")], ["Writing about one text, then the other, without linking them.", "Using similarly when the views are different."]),
        [("How should I structure a comparison?", "Make a point about both texts in each paragraph, linked with comparative words."),
         ("Do I need to compare methods as well as ideas?", "Yes. AO3 asks how the writers convey their ideas, not only what they think.")],
        CMP, ["Complete the comparison", "Which sentence is correct?", "Spot the mistake"])),
    ("proofreading-and-accuracy", 6, bu("G", "Write accurately, with correct agreement, tense, apostrophes and homophones (GCSE English Language, AO6).",
        "Proofreading and Accuracy", "Proofreading", "Free Year 11 GCSE English Language worksheets on proofreading: subject-verb agreement, consistent tenses, apostrophes, a and an, and homophones. 100 questions with answers.",
        "Check your writing before the end", "Look for agreement, consistent tense, apostrophes, homophones and a or an: these are easy AO6 marks.",
        L("<ul><li>Agreement: <i>The list of names <b>is</b> …</i></li><li>Tense: <i>She caught the bus and <b>went</b> home.</i></li><li>Apostrophes: <i>visitors’ coats</i></li>"
          "<li>Homophones: their, there, they’re; whether, weather</li><li>a / an: <i>an honest person, a university</i></li></ul>",
          [("One of the windows ___ broken.", ["The subject is one."], "was")], ["Matching the verb to the nearest noun instead of the subject.", "Switching between past and present tense."]),
        [("How long should I spend proofreading?", "Leave five minutes at the end of the writing section to check your work."),
         ("What should I check first?", "Sentence boundaries, then agreement and tense, then spelling and apostrophes.")],
        PR, ["Complete the sentence", "Which sentence is correct?", "Spot the mistake"])),
]
