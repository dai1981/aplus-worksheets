# -*- coding: utf-8 -*-
"""UK English Year 7 (KS3 programme of study: reading, writing, grammar and vocabulary). All examples written for this site."""
from uk_ks3e import cu, L

# ------------------------------------------------------------ 1. simple, compound and complex sentences
SENT = [(s, "simple sentence") for s in [
    "The fox crossed the frozen river.", "My grandmother keeps bees in her garden.", "A cold wind howled across the moor.", "Every morning, Amir cycles to school.",
    "The old lighthouse stood alone on the cliff.", "Thunder rumbled in the distance.", "The children built a raft from driftwood.", "Our team won the final in extra time.",
    "Beneath the floorboards lay a dusty box.", "Maya practises the cello for an hour each day."]] + \
    [(s, "compound sentence") for s in [
    "The rain stopped, and the sun came out.", "I wanted to go swimming, but the pool was closed.", "You can walk to the station, or you can take the bus.",
    "The dog barked loudly, so we went to see what was wrong.", "Ellie loves maths, but her brother prefers history.", "The lights flickered, and then the house went dark.",
    "We could stay at home, or we could visit Gran.", "The film was long, but nobody wanted it to end.", "The bell rang, and the pupils hurried outside.",
    "He had trained for months, yet he still felt nervous."]] + \
    [(s, "complex sentence") for s in [
    "Although it was late, the market was still busy.", "When the alarm sounded, everyone left the building.", "The boy who found the wallet handed it in.",
    "We stayed indoors because the storm was getting worse.", "If you finish early, you can read quietly.", "The castle, which was built in 1280, is now a museum.",
    "Before the guests arrived, Dad tidied the kitchen.", "She kept running until she reached the gate.", "Since the bridge was closed, we took the long way round.",
    "The painting that hung in the hall had vanished."]] + \
    [(s, "minor sentence") for s in [
    "What a day!", "Silence.", "Not again.", "Goodbye for now.", "Never!", "Thank you.", "Such a shame.", "Footsteps. Closer and closer.", "Too late.", "Hello there."]]
SENT[-3] = ("Footsteps on the stairs.", "minor sentence")
D_SENT = {"simple sentence": "one main clause with one main verb.", "compound sentence": "two main clauses joined by a coordinating conjunction such as and, but, or, so or yet.",
          "complex sentence": "a main clause and at least one subordinate clause.", "minor sentence": "a group of words that works as a sentence but has no main verb."}

# ------------------------------------------------------------ 2. figurative language
FIG = [(s, "simile") for s in ["Her voice was as soft as velvet.", "The runner shot off like a bullet.", "The lake was as still as glass.", "He ate like a starving wolf.",
                               "The fog crept in like a grey cat.", "Her smile was as bright as the sun.", "The crowd roared like thunder."]] + \
      [(s, "metaphor") for s in ["The classroom was a zoo.", "My brother is a walking dictionary.", "Time is a thief.", "The moon was a silver coin.",
                                 "Her words were daggers.", "The city is a jungle at rush hour.", "Hope is a candle in the dark."]] + \
      [(s, "personification") for s in ["The wind whispered through the trees.", "The old house groaned in the storm.", "The sun smiled down on the beach.",
                                        "The kettle screamed on the stove.", "Leaves danced across the playground.", "The stars winked at us.", "The engine coughed and died."]] + \
      [(s, "onomatopoeia") for s in ["The bacon sizzled in the pan.", "Crash! The plates hit the floor.", "The bees buzzed around the hive.",
                                     "The door creaked open.", "Rain pitter-pattered on the roof.", "The balloon went pop.", "The fire crackled in the grate."]] + \
      [(s, "alliteration") for s in ["Seven slippery snakes slid silently.", "Big brown bears bounce on beds.", "The wild wind whipped the waves.",
                                     "Peter picked a pink peony.", "Dark, damp and dreary dungeons.", "Freezing fog filled the fields.", "Cheeky chimps chewed chunky chocolate."]] + \
      [(s, "hyperbole") for s in ["I have told you a million times!", "This bag weighs a tonne.", "I could sleep for a year.", "I am so hungry I could eat a horse.",
                                  "We waited forever for the bus.", "His feet are bigger than boats.", "The queue stretched for miles."]]
D_FIG = {"simile": "a comparison using like or as.", "metaphor": "a comparison that says one thing is another.",
         "personification": "giving human qualities to something that is not human.", "onomatopoeia": "a word that sounds like the noise it describes.",
         "alliteration": "words close together that begin with the same sound.", "hyperbole": "deliberate exaggeration for effect."}

# ------------------------------------------------------------ 3. narrative perspective
NAR = [(s, "first person") for s in [
    "I pushed open the gate and stepped into the garden.", "My heart was pounding as I climbed the stairs.", "We had been walking for hours when I saw the lights.",
    "I never told anyone what I found in the attic.", "My sister thinks I am brave, but I was terrified.", "I remember the summer we moved to the coast.",
    "As I turned the corner, I heard someone call my name.", "I could not believe what I was seeing.", "Our boat drifted further from the shore, and I began to panic.",
    "I wish I had listened to my grandfather's warning."]] + \
    [(s, "second person") for s in [
    "You open your eyes and find yourself in a strange room.", "You hear footsteps behind you, so you start to run.", "You reach out and touch the cold stone wall.",
    "Your hands are shaking as you open the letter.", "You turn left, and the tunnel grows darker.", "You know you should not open the door, but you do.",
    "You feel the ground tremble beneath your feet.", "You have three choices, and none of them are safe.", "Your torch flickers and goes out.",
    "You take a deep breath and step onto the stage."]] + \
    [(s, "third person limited") for s in [
    "Kofi wondered whether anyone would notice he was missing.", "Lena stared at the map, unsure which path to take.", "Sam felt his face burn as the class laughed.",
    "Priya hoped the teacher would not call her name.", "Jack could not understand why his friend was so quiet.", "Ava sensed that something was wrong in the house.",
    "Tom was certain the stranger was watching him.", "Nadia tried to hide her disappointment.", "Ben had no idea what the others were planning.",
    "Isla listened, but she could not hear a sound."]] + \
    [(s, "third person omniscient") for s in [
    "Mia thought she had won, while Leo secretly knew the truth.", "Everyone in the village feared the storm, but only the old fisherman knew it would pass.",
    "The king believed his guards were loyal; the guards were already planning to leave.", "Anna smiled, unaware that her brother was hiding the letter.",
    "The teacher assumed the class was working, though half of them were daydreaming.", "Both twins wanted the prize, and each was sure the other would give up.",
    "The thief felt safe, but across town a detective was already on his trail.", "Josh thought the forest was empty; a fox watched him from the shadows.",
    "Grace was nervous about the speech, and her mother was even more nervous.", "The crew celebrated, not knowing the engine was about to fail."]]
D_NAR = {"first person": "the narrator is a character who tells the story using I or we.", "second person": "the story speaks directly to the reader as you.",
         "third person limited": "the narrator uses he, she or they and shows the thoughts of one character.",
         "third person omniscient": "the narrator uses he, she or they and knows the thoughts of many characters."}

# ------------------------------------------------------------ 4. register: formal and informal language
REG = [(s, "formal") for s in [
    "We regret to inform you that the event has been cancelled.", "Please ensure that all doors are closed before leaving.", "I am writing to request further information.",
    "Pupils are reminded that mobile phones must be switched off.", "Thank you for your prompt reply.", "The council will consider your application in due course.",
    "Visitors are requested to remain on the footpath.", "I would be grateful if you could contact me at your earliest convenience.",
    "The meeting will commence at nine o’clock.", "Refreshments will be provided during the interval."]] + \
    [(s, "informal") for s in [
    "Hey, fancy coming round later?", "Sorry I’m late – the bus was rubbish!", "Can’t wait to see you on Saturday!", "Thanks loads for the present.",
    "It was a bit of a disaster, to be honest.", "Give me a shout when you get home.", "We had a right laugh at the party.", "No worries, see you tomorrow.",
    "I’m totally shattered after that match.", "Just checking you got my message."]] + \
    [(s, "technical") for s in [
    "Photosynthesis takes place in the chloroplasts.", "Divide the numerator by the denominator.", "The poem is written in iambic pentameter.",
    "The circuit contains two resistors in series.", "Add the solute to the solvent and stir.", "The volcano’s magma chamber lies beneath the crust.",
    "Each stanza has an ABAB rhyme scheme.", "The function returns a Boolean value.", "Measure the angle with a protractor.", "The river’s meander is eroding the outer bank."]] + \
    [(s, "archaic") for s in [
    "Thou art a noble friend.", "Wherefore dost thou weep?", "Hark! Who goes there?", "Prithee, tell me thy name.", "I shall return ere nightfall.",
    "Methinks the lady is troubled.", "Fare thee well, good sir.", "Whence came this stranger?", "Thy kindness hath saved us.", "Alas, the king is dead."]]
D_REG = {"formal": "polite, serious language used in official letters, reports and speeches.", "informal": "relaxed, chatty language used with friends and family.",
         "technical": "specialist words used in a particular subject.", "archaic": "old-fashioned language that is no longer in everyday use."}

# ------------------------------------------------------------ 5. types of noun
NOUN = [(s, "common noun") for s in [
    "The [kettle] boiled loudly.", "A [spider] spun its web.", "We sat on the [bench].", "My [bicycle] has a flat tyre.", "The [river] burst its banks.",
    "She dropped her [umbrella].", "The [bakery] smells wonderful.", "A [lorry] blocked the road.", "He climbed the tall [ladder].", "The [museum] opens at ten."]] + \
    [(s, "proper noun") for s in [
    "We sailed to [Ireland].", "[Leah] won the poetry prize.", "The [Thames] flows through London.", "Our school trip is in [June].", "We visited [Edinburgh] last year.",
    "[Mr Okoro] teaches science.", "The race is on [Friday].", "My cousin lives in [Cardiff].", "[Everest] is the highest mountain.", "We read a play by [Shakespeare]."]] + \
    [(s, "abstract noun") for s in [
    "Her [kindness] surprised everyone.", "He was filled with [fear].", "[Honesty] is important to me.", "The [freedom] of the summer holidays is wonderful.",
    "She showed great [courage].", "Their [friendship] lasted for years.", "I felt a wave of [relief].", "His [curiosity] got him into trouble.",
    "[Patience] is a skill.", "There was [silence] in the hall."]] + \
    [(s, "collective noun") for s in [
    "A [flock] of geese flew overhead.", "The [team] celebrated the win.", "A [swarm] of bees left the hive.", "The [audience] clapped loudly.",
    "A [herd] of cows blocked the lane.", "The [choir] sang beautifully.", "We saw a [pod] of dolphins.", "A [pack] of wolves howled.",
    "The [crew] prepared the ship.", "A [bunch] of grapes sat on the table."]]
D_NOUN = {"common noun": "a general name for a person, place or thing that you can see or touch.", "proper noun": "the name of a particular person, place or thing; it starts with a capital letter.",
          "abstract noun": "a feeling, quality or idea that you cannot touch.", "collective noun": "a word for a group of people, animals or things."}

# ------------------------------------------------------------ 6. poetic forms
FORM = [(s, "sonnet") for s in ["It has fourteen lines.", "Shakespeare wrote 154 of these, usually about love.", "It often ends with a rhyming couplet.",
                                "It is often written in iambic pentameter.", "It has a turning point called the volta.", "Its 14 lines can be split into an octave and a sestet."]] + \
       [(s, "haiku") for s in ["It has three lines.", "Its lines have five, seven and five syllables.", "It began in Japan.", "It often captures a moment in nature.",
                               "It usually does not rhyme.", "It has seventeen syllables in total."]] + \
       [(s, "limerick") for s in ["It has five lines and is usually funny.", "Its rhyme scheme is AABBA.", "It often begins ‘There was a young …’.",
                                  "Its third and fourth lines are shorter.", "It is a short, comic, bouncy poem.", "Edward Lear made it popular."]] + \
       [(s, "ballad") for s in ["It tells a story, often of love or adventure.", "It was often sung or passed on by word of mouth.", "It is made of four-line stanzas called quatrains.",
                                "It often has a refrain that repeats.", "Its stanzas often rhyme ABCB.", "It is a narrative poem with a strong rhythm."]] + \
       [(s, "free verse") for s in ["It has no regular rhyme scheme.", "It has no fixed rhythm or metre.", "Its lines can be any length.",
                                    "It sounds close to natural speech.", "Poets use line breaks instead of rhyme to create effect.", "It follows no set pattern of stanzas."]] + \
       [(s, "acrostic") for s in ["The first letters of each line spell a word.", "Reading down the left side reveals a hidden word.", "A poem about SPRING might start each line with S, P, R, I, N, G.",
                                  "It is often used to write about a name.", "Its theme word is spelt out vertically.", "Each line begins with a letter of the subject."]]
D_FORM = {"sonnet": "a fourteen-line poem with a set rhyme scheme.", "haiku": "a three-line Japanese poem with 5, 7 and 5 syllables.",
          "limerick": "a funny five-line poem that rhymes AABBA.", "ballad": "a poem that tells a story in short stanzas, often with a refrain.",
          "free verse": "poetry without a regular rhyme or rhythm.", "acrostic": "a poem in which the first letters of the lines spell a word."}

# ------------------------------------------------------------ 7. text types and purposes
PUR = [(s, "to persuade") for s in ["Don’t miss out – book your tickets today!", "Surely nobody wants plastic in our oceans?", "Nine out of ten dentists recommend Sparkle toothpaste.",
                                    "Join the club and change your life forever.", "We must act now before it is too late.", "Vote for me and I will fight for longer lunch breaks."]] + \
      [(s, "to inform") for s in ["The Amazon is the largest rainforest on Earth.", "The library is open from nine until five.", "Penguins live mainly in the Southern Hemisphere.",
                                  "The train to York leaves from platform four.", "Mount Snowdon is 1,085 metres high.", "The school was founded in 1902."]] + \
      [(s, "to instruct") for s in ["Preheat the oven to 180°C.", "Fold the paper in half along the dotted line.", "Turn left at the roundabout.",
                                    "Press the green button to start.", "Stir the mixture for two minutes.", "First, unscrew the lid carefully."]] + \
      [(s, "to entertain") for s in ["Once upon a time, a dragon lived beneath the city.", "The ghost floated through the wall and sneezed.", "Jack had never seen a talking cat before.",
                                     "The door slammed shut, and the candle went out.", "Why did the teacher wear sunglasses? Because her class was so bright!", "Far away, on a forgotten island, a girl found a key."]] + \
      [(s, "to explain") for s in ["Rain forms when water vapour cools and condenses.", "Volcanoes erupt because pressure builds up beneath the surface.",
                                   "Leaves change colour in autumn because chlorophyll breaks down.", "We have seasons because the Earth is tilted.",
                                   "Bread rises because yeast produces gas.", "Ice floats because it is less dense than water."]] + \
      [(s, "to advise") for s in ["You should try to get eight hours of sleep.", "It might be a good idea to revise a little each day.", "If I were you, I would talk to a teacher.",
                                  "Try to drink plenty of water when it is hot.", "You could ask a friend to test you.", "It is worth checking your work before you hand it in."]]
D_PUR = {"to persuade": "to make the reader agree or do something.", "to inform": "to give the reader facts.", "to instruct": "to tell the reader how to do something, step by step.",
         "to entertain": "to amuse or interest the reader, as in a story or joke.", "to explain": "to tell the reader how or why something happens.",
         "to advise": "to suggest what the reader should do."}

# ------------------------------------------------------------ 8. discourse markers
DM = [(s, "adding") for s in ["[Furthermore], the park needs new benches.", "The plan is cheap. [In addition], it is quick.", "[Moreover], the results were clear.",
                              "It is fun. [Also], it keeps you fit.", "[As well as this], the club offers free lessons.", "[What is more], the tickets are free."]] + \
     [(s, "contrasting") for s in ["[However], not everyone agreed.", "The trip was long. [On the other hand], it was worth it.", "[Nevertheless], we carried on.",
                                   "[In contrast], the second test was easy.", "[Despite this], the team lost.", "The sun was out. [Even so], it was cold."]] + \
     [(s, "sequencing") for s in ["[Firstly], gather your materials.", "[Next], mix the paint.", "[Finally], leave it to dry.", "[Meanwhile], the water was boiling.",
                                  "[Afterwards], we went home.", "[Eventually], the rain stopped."]] + \
     [(s, "cause and effect") for s in ["[As a result], the road was closed.", "[Therefore], we must recycle more.", "[Consequently], the river flooded.",
                                        "[Because of this], the match was postponed.", "[Thus], the experiment failed.", "[For this reason], the shop closed early."]] + \
     [(s, "giving examples") for s in ["Many animals hibernate, [for example], hedgehogs.", "[For instance], bats sleep upside down.", "Some fruits, [such as] lemons, are sour.",
                                       "[To illustrate this], look at the graph.", "Several planets, [including] Mars, have moons.", "[In particular], the ending was moving."]] + \
     [(s, "summarising") for s in ["[In conclusion], school uniform should stay.", "[To sum up], the trip was a success.", "[Overall], the results were positive.",
                                   "[In summary], we need more trees.", "[On the whole], people enjoyed the event.", "[To conclude], the plan should go ahead."]]
D_DM = {"adding": "it adds another point.", "contrasting": "it shows a different or opposite idea.", "sequencing": "it shows the order of events.",
        "cause and effect": "it shows a result or a reason.", "giving examples": "it introduces an example.", "summarising": "it sums up or concludes."}

# ------------------------------------------------------------ 9. Greek and Latin roots
ROOT = [(s, "tele") for s in ["[tele]scope", "[tele]phone", "[tele]vision", "[tele]port", "[tele]gram", "[tele]pathy"]] + \
       [(s, "bio") for s in ["[bio]logy", "[bio]graphy", "anti[bio]tic", "[bio]degradable", "[bio]sphere", "[bio]diversity"]] + \
       [(s, "graph") for s in ["auto[graph]", "photo[graph]", "para[graph]", "[graph]ic", "calli[graph]y", "geo[graph]y"]] + \
       [(s, "aqua") for s in ["[aqua]rium", "[aqua]tic", "[aqua]duct", "[aqua]marine", "[aqua]lung", "[aqua]phobia"]] + \
       [(s, "port") for s in ["trans[port]", "[port]able", "ex[port]", "im[port]", "[port]er", "sup[port]"]] + \
       [(s, "dict") for s in ["[dict]ionary", "pre[dict]", "contra[dict]", "[dict]ate", "ver[dict]", "[dict]ation"]] + \
       [(s, "scrib or script") for s in ["de[scrib]e", "[script]", "manu[script]", "in[scrib]e", "tran[script]", "sub[script]"]]
D_ROOT = {"tele": "far or distant (telescope, telephone).", "bio": "life (biology, biography).", "graph": "write or draw (autograph, paragraph).",
          "aqua": "water (aquarium, aquatic).", "port": "carry (portable, transport).", "dict": "say or speak (predict, dictionary).",
          "scrib or script": "write (describe, manuscript)."}

UNITS = [
    ("simple-compound-and-complex-sentences", 1, cu("G", "Analyse sentence structure: simple, compound, complex and minor sentences (KS3 grammar and vocabulary).",
        "Simple, Compound and Complex Sentences", "Sentence types", "Free Year 7 worksheets on simple, compound, complex and minor sentences. 100 KS3 English questions with answers.",
        "Clauses decide the sentence type", "Simple: one main clause. Compound: two main clauses joined. Complex: a main clause plus a subordinate clause.",
        L("<ul><li><b>Simple</b>: one main clause. <i>Thunder rumbled in the distance.</i></li><li><b>Compound</b>: two main clauses joined by and, but, or, so or yet. <i>The rain stopped, and the sun came out.</i></li>"
          "<li><b>Complex</b>: a main clause and a subordinate clause. <i>Although it was late, the market was still busy.</i></li><li><b>Minor</b>: no main verb, used for effect. <i>Silence.</i></li></ul>"
          "<p>Writers mix sentence types to control pace: short sentences build tension; longer ones add detail.</p>",
          [("When the alarm sounded, everyone left.", ["‘When the alarm sounded’ cannot stand alone.", "It is a subordinate clause."], "complex sentence")],
          ["Thinking a long sentence must be complex – a long simple sentence still has one main clause.", "Mixing up compound (and, but) with complex (because, although)."]),
        [("Is a long sentence always complex?", "No. Count the clauses, not the words."), ("Why use a minor sentence?", "For impact, for example to create suspense or show shock.")],
        SENT, D_SENT, {"id": "What type of sentence is this?", "find": "Which is a {L}?", "odd": "Which one is <b>not</b> a {L}?",
                       "def": "Which type of sentence is {D}", "mean": "What is a {L}?"})),
    ("figurative-language", 2, cu("R", "Recognise and analyse figurative language: simile, metaphor, personification, onomatopoeia, alliteration and hyperbole (KS3 reading).",
        "Figurative Language: Simile, Metaphor and More", "Figurative language", "Free Year 7 worksheets on simile, metaphor, personification, onomatopoeia, alliteration and hyperbole. 100 questions with answers.",
        "Spot the technique and its effect", "A simile uses like or as; a metaphor says something is something else; personification makes things act like people.",
        L("<ul><li><b>Simile</b>: <i>as still as glass</i></li><li><b>Metaphor</b>: <i>Time is a thief.</i></li><li><b>Personification</b>: <i>The wind whispered.</i></li>"
          "<li><b>Onomatopoeia</b>: <i>sizzled, crash</i></li><li><b>Alliteration</b>: <i>wild wind whipped the waves</i></li><li><b>Hyperbole</b>: <i>I’ve told you a million times!</i></li></ul>",
          [("The kettle screamed on the stove.", ["A kettle cannot really scream – a human action is given to an object."], "personification")],
          ["Calling every comparison a simile – a metaphor does not use like or as.", "Naming the technique without explaining its effect."]),
        [("What is the difference between a simile and a metaphor?", "A simile uses like or as. A metaphor says one thing is another."),
         ("Why do writers use hyperbole?", "To exaggerate for humour or emphasis.")],
        FIG, D_FIG, {"id": "Which technique is used?", "find": "Which sentence uses {L}?", "odd": "Which sentence does <b>not</b> use {L}?",
                     "def": "Which technique is {D}", "mean": "What does {L} mean?"})),
    ("narrative-perspective", 3, cu("R", "Recognise narrative perspective: first, second and third person (KS3 reading).",
        "Narrative Perspective: First, Second and Third Person", "Narrative perspective", "Free Year 7 worksheets on narrative perspective: first person, second person, third person limited and omniscient. 100 questions with answers.",
        "Who is telling the story?", "First person uses I; second person uses you; third person uses he, she or they, showing one or many characters’ thoughts.",
        L("<ul><li><b>First person</b>: <i>I pushed open the gate.</i></li><li><b>Second person</b>: <i>You open your eyes.</i></li>"
          "<li><b>Third person limited</b>: we see one character’s thoughts. <i>Lena stared at the map, unsure.</i></li>"
          "<li><b>Third person omniscient</b>: the narrator knows everyone’s thoughts.</li></ul>",
          [("Mia thought she had won, while Leo secretly knew the truth.", ["We see inside two characters’ minds."], "third person omniscient")],
          ["Calling a story first person because a character speaks using I in dialogue.", "Forgetting that omniscient narrators show many characters’ thoughts."]),
        [("Why choose first person?", "It makes the reader feel close to the narrator’s thoughts and feelings."),
         ("Is second person common?", "It is rarer, but it is used in adventure games and some stories to pull the reader in.")],
        NAR, D_NAR, {"id": "Which narrative perspective is used?", "find": "Which sentence is written in the {L}?", "odd": "Which sentence is <b>not</b> in the {L}?",
                     "def": "Which perspective is used when {D}", "mean": "What does {L} mean?"})),
    ("formal-and-informal-language", 4, cu("W", "Use Standard English and choose the right register: formal, informal, technical and archaic language (KS3 writing and grammar).",
        "Register: Formal and Informal Language", "Formal and informal language", "Free Year 7 worksheets on register: formal, informal, technical and archaic language. 100 KS3 English questions with answers.",
        "Match your language to the reader", "Formal language suits letters and speeches; informal suits friends; technical words belong to subjects; archaic words are old-fashioned.",
        L("<p><b>Register</b> is the kind of language you choose for your audience and purpose.</p><ul><li><b>Formal</b>: <i>We regret to inform you …</i></li>"
          "<li><b>Informal</b>: <i>Hey, fancy coming round?</i></li><li><b>Technical</b>: <i>Divide the numerator by the denominator.</i></li><li><b>Archaic</b>: <i>Thou art a noble friend.</i></li></ul>",
          [("Please ensure that all doors are closed.", ["Polite, serious and impersonal."], "formal")],
          ["Using contractions and slang in a formal letter.", "Mixing formal and informal language in one text."]),
        [("Are contractions informal?", "Usually. In formal writing, write do not rather than don’t."), ("Where will I meet archaic language?", "In Shakespeare and older poems and novels.")],
        REG, D_REG, {"id": "Which register is this?", "find": "Which sentence uses {L} language?", "odd": "Which sentence is <b>not</b> {L}?",
                     "def": "Which register is {D}", "mean": "What is {L} language?"})),
    ("types-of-noun", 5, cu("G", "Identify common, proper, abstract and collective nouns (KS3 grammar and vocabulary).",
        "Types of Noun: Common, Proper, Abstract, Collective", "Types of noun", "Free Year 7 worksheets on common, proper, abstract and collective nouns. 100 KS3 grammar questions with answers.",
        "Not every noun is a thing you can touch", "Proper nouns name particular things; abstract nouns name feelings and ideas; collective nouns name groups.",
        L("<ul><li><b>Common</b>: kettle, river</li><li><b>Proper</b>: Leah, Edinburgh, June</li><li><b>Abstract</b>: kindness, fear, freedom</li><li><b>Collective</b>: flock, team, swarm</li></ul>",
          [("Her kindness surprised everyone.", ["You cannot touch kindness."], "abstract noun")], ["Thinking a noun must be an object.", "Forgetting capitals for proper nouns."]),
        [("Is ‘team’ singular or plural?", "It is a collective noun, usually treated as singular: the team is winning."),
         ("Why use abstract nouns?", "They let writers talk about ideas and emotions.")],
        NOUN, D_NOUN, {"id": "What type of noun is underlined?", "find": "In which sentence is the underlined word a {L}?", "odd": "In which sentence is the underlined word <b>not</b> a {L}?",
                       "def": "Which type of noun is {D}", "mean": "What is a {L}?"})),
    ("poetic-forms", 6, cu("R", "Know the features of poetic forms such as the sonnet, haiku, limerick, ballad, free verse and acrostic (KS3 reading).",
        "Poetic Forms: Sonnet, Haiku, Limerick and More", "Poetic forms", "Free Year 7 worksheets on poetic forms: sonnet, haiku, limerick, ballad, free verse and acrostic. 100 questions with answers.",
        "The shape of a poem has a purpose", "Sonnets have 14 lines, haiku have 17 syllables, limericks rhyme AABBA and ballads tell stories.",
        L("<ul><li><b>Sonnet</b>: 14 lines</li><li><b>Haiku</b>: 3 lines, 5-7-5 syllables</li><li><b>Limerick</b>: 5 funny lines, AABBA</li><li><b>Ballad</b>: a story in quatrains</li>"
          "<li><b>Free verse</b>: no regular rhyme or rhythm</li><li><b>Acrostic</b>: first letters spell a word</li></ul>",
          [("It has five lines and is usually funny.", ["Five lines, comic."], "limerick")], ["Mixing up a sonnet (14 lines) with a ballad.", "Thinking every poem must rhyme."]),
        [("What is a stanza?", "A group of lines in a poem, like a paragraph."), ("What is a couplet?", "Two lines that rhyme, one after the other.")],
        FORM, D_FORM, {"id": "Which poetic form is described?", "find": "Which feature belongs to this form: {L}?", "odd": "Which feature does <b>not</b> belong to this form: {L}?",
                       "def": "Which form is {D}", "mean": "What is a {L}?"}, quote=False)),
    ("purpose-and-text-types", 7, cu("R", "Identify the purpose of a text: to persuade, inform, instruct, entertain, explain or advise (KS3 reading and writing).",
        "Purpose: Persuade, Inform, Instruct and More", "Purpose of a text", "Free Year 7 worksheets on the purpose of a text: persuade, inform, instruct, entertain, explain and advise. 100 questions with answers.",
        "Ask: why was this written?", "Every text has a purpose. Look at the verbs, the tone and the reader’s reaction to work it out.",
        L("<ul><li><b>Persuade</b>: book now!</li><li><b>Inform</b>: facts</li><li><b>Instruct</b>: step-by-step commands</li><li><b>Entertain</b>: stories and jokes</li>"
          "<li><b>Explain</b>: how or why</li><li><b>Advise</b>: you should …</li></ul>",
          [("You should try to get eight hours of sleep.", ["‘You should’ suggests what to do."], "to advise")], ["Confusing explain (how or why) with inform (facts).", "Confusing instruct (commands) with advise (suggestions)."]),
        [("Can a text have more than one purpose?", "Yes. An advert can inform and persuade."), ("How is instruct different from advise?", "Instructions give orders; advice makes suggestions.")],
        PUR, D_PUR, {"id": "What is the main purpose of this sentence?", "find": "Which sentence is written {L}?", "odd": "Which sentence is <b>not</b> written {L}?",
                     "def": "Which purpose is {D}", "mean": "What does it mean to write {L}?"})),
    ("discourse-markers", 8, cu("W", "Use discourse markers to link and organise ideas in writing (KS3 writing).",
        "Discourse Markers: However, Therefore and More", "Discourse markers", "Free Year 7 worksheets on discourse markers: adding, contrasting, sequencing, cause and effect, examples and summarising. 100 questions with answers.",
        "Signpost your ideas", "Discourse markers such as however, therefore and furthermore show how one idea links to the next.",
        L("<ul><li><b>Adding</b>: furthermore, moreover</li><li><b>Contrasting</b>: however, nevertheless</li><li><b>Sequencing</b>: firstly, finally</li>"
          "<li><b>Cause and effect</b>: therefore, as a result</li><li><b>Examples</b>: for instance, such as</li><li><b>Summarising</b>: in conclusion, overall</li></ul>",
          [("Nevertheless, we carried on.", ["Something went wrong, but we continued."], "contrasting")], ["Using however to add a point.", "Forgetting the comma after a marker at the start."]),
        [("Do discourse markers need a comma?", "Usually, when they start a sentence: However, …"), ("Why use them?", "They guide the reader through your argument.")],
        DM, D_DM, {"id": "What job does the underlined discourse marker do?", "find": "Which sentence uses a discourse marker for {L}?",
                   "odd": "Which sentence does <b>not</b> use a marker for {L}?", "def": "Which job is shown when {D}", "mean": "When is a marker used for {L}?"})),
    ("greek-and-latin-roots", 9, cu("V", "Use knowledge of Greek and Latin roots to work out the meaning of words (KS3 grammar and vocabulary).",
        "Greek and Latin Roots", "Greek and Latin roots", "Free Year 7 worksheets on Greek and Latin roots: tele, bio, graph, aqua, port, dict and script. 100 vocabulary questions with answers.",
        "Roots unlock new words", "tele means far, bio means life, graph and script mean write, aqua means water, port means carry and dict means say.",
        L("<ul><li><b>tele</b> (far): telescope</li><li><b>bio</b> (life): biology</li><li><b>graph</b> (write): autograph</li><li><b>aqua</b> (water): aquarium</li>"
          "<li><b>port</b> (carry): portable</li><li><b>dict</b> (say): predict</li><li><b>scrib/script</b> (write): describe</li></ul>",
          [("predict", ["pre = before, dict = say."], "to say before it happens")], ["Guessing from the look of a word without finding the root.", "Mixing up graph and script (both mean write)."]),
        [("Why learn roots?", "One root can help you understand many words."), ("Are all roots Greek or Latin?", "Many English words come from them, especially in science.")],
        ROOT, D_ROOT, {"plain": True, "id": "Which root does this word contain?", "find": "Which word contains the root {L}?", "odd": "Which word does <b>not</b> contain the root {L}?",
                       "def": "Which root fits this: {D}", "mean": "What does the root {L} mean?", "s1": "Find the root"}, quote=False)),
]
