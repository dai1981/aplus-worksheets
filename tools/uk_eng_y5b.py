# -*- coding: utf-8 -*-
"""UK English Year 5 – spelling and commas (English Appendix 1, Years 5–6, and Appendix 2). All sentences written for this site."""
from uk_eng import item, lesson, q, cap

# ------------------------------------------------------------ silent letters
# (word, silent letter, [wrong spellings])
SIL = [("doubt", "b", ["dout", "doubte", "dowt"]), ("island", "s", ["iland", "islend", "ighland"]), ("lamb", "b", ["lam", "lambe", "lamm"]),
       ("solemn", "n", ["solem", "sollem", "solumn"]), ("thistle", "t", ["thisle", "thissle", "thistel"]), ("knight", "k", ["night", "knite", "knigt"]),
       ("knee", "k", ["nee", "knea", "kne"]), ("gnome", "g", ["nome", "gnoam", "gnom"]), ("wrist", "w", ["rist", "wrisst", "wryst"]),
       ("castle", "t", ["casle", "cassle", "castel"]), ("comb", "b", ["com", "coam", "combe"]), ("climb", "b", ["clim", "clime", "climbe"]),
       ("thumb", "b", ["thum", "thumm", "thumbe"]), ("autumn", "n", ["autum", "awtumn", "autumm"]), ("column", "n", ["colum", "collumn", "colomn"]),
       ("hymn", "n", ["him", "hym", "himn"]), ("ghost", "h", ["gost", "ghoast", "ghosst"]), ("rhyme", "h", ["ryme", "rhime", "rhym"]),
       ("honest", "h", ["onest", "honnest", "honist"]), ("hour", "h", ["our", "howr", "houre"]), ("answer", "w", ["anser", "ansur", "answere"]),
       ("sword", "w", ["sord", "swoard", "swored"]), ("listen", "t", ["lissen", "lisen", "listin"]), ("fasten", "t", ["fasen", "fassen", "fastin"]),
       ("whistle", "t", ["whisle", "wissle", "whistel"]), ("wreck", "w", ["reck", "wrek", "wreak"]), ("knock", "k", ["nock", "knok", "knoch"]),
       ("knife", "k", ["nife", "knif", "knyfe"]), ("gnaw", "g", ["naw", "gnor", "knaw"]), ("salmon", "l", ["samon", "sammon", "salman"]),
       ("half", "l", ["haf", "harf", "halff"]), ("calm", "l", ["cam", "carm", "calme"]), ("debt", "b", ["det", "dept", "debte"]),
       ("receipt", "p", ["receit", "reciept", "recete"]), ("wrinkle", "w", ["rinkle", "wrinkel", "rinckle"]), ("knowledge", "k", ["nowledge", "knowlege", "knolledge"]),
       ("bomb", "b", ["bom", "bomm", "bombe"]), ("guard", "u", ["gard", "guarde", "gaurd"]), ("scissors", "c", ["sissors", "scisors", "sizzors"]),
       ("wrestle", "w", ["restle", "wressle", "wrestel"])]
SIL_E = "Some words contain a letter you do not hear. Learn where the silent letter goes: kn-, wr-, gn-, -mb, -mn, -stle."


def u_silent(U):
    R = U.R

    def m_spell():
        w, l, wr = R.choice(SIL)
        return item("Which word is spelt correctly?", w, wr, SIL_E)

    def m_letter():
        w, l, wr = R.choice(SIL)
        letters = sorted({c for c in w if c != l and c.isalpha()})
        if len(letters) < 3:
            return None
        return item("Which letter is <b>silent</b> in <b>%s</b>?" % w, l, R.sample(letters, 3), "In <i>%s</i>, you do not hear the <i>%s</i>." % (w, l))

    def m_wrong():
        w, l, wr = R.choice(SIL)
        bad = R.choice(wr)
        ok = R.sample([x[0] for x in SIL if x[0] != w], 3)
        return item("Which word is spelt <b>incorrectly</b>?", bad, ok, "The correct spelling is <i>%s</i> (silent %s)." % (w, l))

    def m_pick():
        l = R.choice(["k", "w", "b", "t", "n", "h", "g"])
        right = [x[0] for x in SIL if x[1] == l]
        a = R.choice(right)
        others = R.sample([x[0] for x in SIL if x[1] != l and l not in x[0]], 3)
        return item("Which word has a silent <b>%s</b>?" % l, a, others, "You do not hear the %s in <i>%s</i>." % (l, a))

    sets = U.sets([
        ("Spell the word", [(m_spell, 20)]),
        ("Which letter is silent?", [(m_letter, 20)]),
        ("Find the silent letter", [(m_pick, 20)]),
        ("Spot the mistake", [(m_wrong, 20)]),
        ("Mixed practice", [(m_spell, 8), (m_wrong, 8), (m_letter, 4)]),
    ])
    body = lesson(
        "<p>Many English words have a <b>silent letter</b> that we write but do not say. These letters were once spoken, long ago.</p>"
        "<ul><li><b>k</b> before n: knight, knee, knife</li><li><b>w</b> before r: wrist, wreck, write</li><li><b>g</b> before n: gnome, gnaw</li>"
        "<li><b>b</b> after m: lamb, climb, thumb</li><li><b>n</b> after m: autumn, column, solemn</li><li><b>t</b> in -stle and -sten: castle, whistle, listen</li>"
        "<li><b>h</b>: honest, hour, ghost, rhyme</li></ul>",
        [("Which is right: clim or climb?", ["Words ending in an m sound after i often have -mb."], "climb"),
         ("Which letter is silent in island?", ["Say it: eye-land.", "The s is not heard."], "s")],
        ["Leaving out the silent letter.", "Putting the silent letter in the wrong place (gaurd for guard).", "Adding an extra silent e."])
    faq = [("Why do words have silent letters?", "Many were pronounced long ago, or were added to show where a word came from (doubt comes from the Latin dubitare)."),
           ("How can I remember them?", "Say the word the way it is spelt in your head: k-nife, Wed-nes-day. Group words with the same pattern."),
           ("Are silent letters in the KS2 spelling test?", "Yes. Words such as doubt, island, solemn and knight are on the Year 5–6 list.")]
    return dict(area="S", std="Spell words with letters which are not sounded (silent letters), such as doubt, island, lamb, solemn, thistle and knight (English Appendix 1, Years 5–6).",
                title="Silent Letters", short="Silent letters",
                meta="Free Year 5 spelling worksheets on silent letters: knight, wrist, gnome, lamb, autumn, castle, honest and more. 100 questions with answers.",
                kb="Write it, but don’t say it", ks="Silent letters are written but not heard: k in knight, w in wrist, b in lamb, n in autumn, t in castle.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ ie, ei and ough
EI = [("receive", ["recieve", "receeve", "receve"]), ("deceive", ["decieve", "deceeve", "deseive"]), ("ceiling", ["cieling", "celing", "seiling"]),
      ("receipt", ["reciept", "receit", "receept"]), ("conceive", ["concieve", "conceeve", "conseive"]), ("perceive", ["percieve", "perceeve", "perseive"]),
      ("deceit", ["deciet", "deceet", "deseit"]), ("conceited", ["concieted", "conceeted", "consieted"]), ("achieve", ["acheive", "acheeve", "achive"]),
      ("believe", ["beleive", "beleeve", "belive"]), ("field", ["feild", "feeld", "fild"]), ("piece", ["peice", "peace", "peese"]),
      ("shield", ["sheild", "sheeld", "shild"]), ("thief", ["theif", "theef", "thife"]), ("chief", ["cheif", "cheef", "chefe"]),
      ("niece", ["neice", "neese", "nease"]), ("relief", ["releif", "releef", "relefe"]), ("priest", ["preist", "preest", "prist"]),
      ("protein", ["protien", "proteen", "protine"]), ("seize", ["sieze", "seeze", "sease"]), ("weird", ["wierd", "weerd", "weard"]),
      ("eight", ["ieght", "eigt", "aight"]), ("weigh", ["wiegh", "waigh", "wegh"]), ("neighbour", ["nieghbour", "naybour", "neigbour"]),
      ("vein", ["vien", "vane", "veine"]), ("reign", ["riegn", "rein", "raign"]), ("freight", ["frieght", "frait", "freigt"])]
EI_E = "i before e except after c, when the sound is ee: field, but receive. Learn the exceptions: protein, seize, weird. When ei sounds like ay, write ei: eight, vein."
OUGH = [("ought", "or"), ("bought", "or"), ("thought", "or"), ("nought", "or"), ("brought", "or"), ("fought", "or"),
        ("rough", "uff"), ("tough", "uff"), ("enough", "uff"), ("cough", "off"), ("trough", "off"),
        ("though", "oh"), ("although", "oh"), ("dough", "oh"), ("through", "oo"), ("thorough", "uh"), ("borough", "uh"),
        ("plough", "ow"), ("bough", "ow"), ("drought", "ow")]
OUGH_W = {"ought": ["ort", "aught", "oght"], "bought": ["bort", "baught", "boght"], "thought": ["thort", "thaught", "thoght"], "nought": ["nort", "naught", "noght"],
          "brought": ["brort", "braught", "broght"], "fought": ["fort", "faught", "foght"], "rough": ["ruff", "ruf", "rouf"], "tough": ["tuff", "tuf", "touf"],
          "enough": ["enuff", "enuf", "enouf"], "cough": ["coff", "kough", "cogh"], "trough": ["troff", "trouf", "trogh"], "though": ["tho", "thow", "thogh"],
          "although": ["altho", "allthough", "althow"], "dough": ["doe", "dogh", "dowgh"], "through": ["thru", "throo", "throgh"], "thorough": ["thurough", "thoro", "thourough"],
          "borough": ["burrow", "boro", "borrough"], "plough": ["plow", "plogh", "ploff"], "bough": ["bow", "bogh", "bowgh"], "drought": ["drout", "drowt", "draught"]}
SOUND = {"or": "or (as in fork)", "uff": "uff (as in stuff)", "off": "off (as in often)", "oh": "oh (as in go)", "oo": "oo (as in moon)", "uh": "uh (as in the end of sofa)", "ow": "ow (as in cow)"}


def u_ie_ough(U):
    R = U.R

    def m_ei():
        w, wr = R.choice(EI)
        return item("Which word is spelt correctly?", w, wr, EI_E)

    def m_ough():
        w, s = R.choice(OUGH)
        return item("Which word is spelt correctly?", w, OUGH_W[w], "The letters <i>ough</i> can be said in many ways. Here they sound like %s." % SOUND[s])

    def m_sound():
        w, s = R.choice(OUGH)
        same = [x[0] for x in OUGH if x[1] == s and x[0] != w]
        if not same:
            return None
        a = R.choice(same)
        diff = []
        for k in R.sample([x for x in SOUND if x != s], 3):
            diff.append(R.choice([x[0] for x in OUGH if x[1] == k]))
        return item("Which word has the same <b>ough</b> sound as <b>%s</b>?" % w, a, diff, "Both say %s." % SOUND[s])

    def m_say():
        w, s = R.choice(OUGH)
        return item("How is <b>ough</b> said in <b>%s</b>?" % w, SOUND[s], [SOUND[x] for x in R.sample([x for x in SOUND if x != s], 3)], "In <i>%s</i>, ough sounds like %s." % (w, SOUND[s]))

    def m_ei_wrong():
        w, wr = R.choice(EI)
        bad = wr[0]
        ok = R.sample([x[0] for x in EI if x[0] != w], 3)
        return item("Which word is spelt <b>incorrectly</b>?", bad, ok, "The correct spelling is <i>%s</i>. %s" % (w, EI_E))

    sets = U.sets([
        ("ie or ei?", [(m_ei, 20)]),
        ("Spot the ie/ei mistake", [(m_ei_wrong, 20)]),
        ("Spell the ough word", [(m_ough, 14), (m_sound, 6)]),
        ("Which ough sound?", [(m_say, 12), (m_sound, 8)]),
        ("Mixed practice", [(m_sound, 12), (m_ei, 3), (m_say, 5)]),
    ])
    body = lesson(
        "<p><b>i before e except after c</b> (when the sound is ee): <i>field, believe, piece</i> but <i>receive, ceiling, receipt</i>. "
        "Exceptions: <i>protein, seize, weird</i>. When the sound is ay, write ei: <i>eight, weigh, vein, reign</i>.</p>"
        "<p>The letters <b>ough</b> can be said in many ways:</p><ul><li>or: ought, bought, thought</li><li>uff: rough, tough, enough</li>"
        "<li>off: cough</li><li>oh: though, dough</li><li>oo: through</li><li>uh: thorough, borough</li><li>ow: plough, bough</li></ul>",
        [("recieve or receive?", ["The letter before is c.", "After c, write ei."], "receive"),
         ("Which ough sound is in tough?", ["Say it: tuff."], "uff")],
        ["Writing ie after c: recieve.", "Forgetting the exceptions: wierd should be weird.", "Writing words as they sound: enuff, thru."])
    faq = [("Does i before e always work?", "No. It works for the ee sound, but there are exceptions such as protein, seize and weird."),
           ("Why is ough so tricky?", "English kept old spellings even after the sounds changed, so the same letters now make different sounds."),
           ("How can I learn ough words?", "Group them by sound: bought, thought, brought; rough, tough, enough.")]
    return dict(area="S", std="Spell words with the i before e except after c rule and words containing the letter-string ough (English Appendix 1, Years 5–6).",
                title="ie and ei, and the Letters ough", short="ie, ei and ough",
                meta="Free Year 5 spelling worksheets: i before e except after c, exceptions like weird and seize, and the many sounds of ough. 100 questions with answers.",
                kb="i before e, except after c", ks="Write ie for the ee sound, but ei after c: receive. ough has many sounds: bought, rough, cough, though, through.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ Year 5–6 statutory spelling words
# (word, [wrongs], sentence with ___)
WL = [("according", ["acording", "accordin", "accoarding"], "___ to the forecast, it will rain."), ("appreciate", ["apreciate", "appreshiate", "appriciate"], "We ___ your help."),
      ("attached", ["attatched", "atached", "attacht"], "The label is ___ to the parcel."), ("average", ["avarage", "averidge", "avrage"], "The ___ score was seven."),
      ("category", ["catagory", "categry", "catigory"], "Which ___ does this animal belong to?"), ("communicate", ["comunicate", "communecate", "commnicate"], "Dolphins ___ with clicks."),
      ("community", ["comunity", "communety", "comminity"], "Our ___ planted trees in the park."), ("competition", ["compitition", "competetion", "competision"], "She won the writing ___."),
      ("correspond", ["corespond", "correspand", "corrispond"], "Pen pals ___ by letter."), ("criticise", ["critisise", "critticise", "criticice"], "It is unkind to ___ others."),
      ("determined", ["determind", "deturmined", "detirmined"], "He was ___ to finish the race."), ("develop", ["develope", "devlop", "divelop"], "Tadpoles ___ into frogs."),
      ("dictionary", ["dictionery", "dictionairy", "dicshonary"], "Look up the word in a ___."), ("equipped", ["equiped", "equippt", "eqipped"], "The lab is ___ with microscopes."),
      ("especially", ["especialy", "expecially", "espeshally"], "I love fruit, ___ mangoes."), ("existence", ["existance", "exsistence", "existense"], "Do dragons really have any ___?"),
      ("frequently", ["frequantly", "frequentley", "freqently"], "Buses run ___ in the city."), ("identity", ["identaty", "identitey", "idenity"], "The spy hid his true ___."),
      ("individual", ["indevidual", "individule", "indivijual"], "Each ___ pupil gets a badge."), ("interfere", ["interfear", "enterfere", "intefere"], "Please don’t ___ with the experiment."),
      ("interrupt", ["interupt", "enterrupt", "interrapt"], "It is rude to ___ someone."), ("language", ["langauge", "languige", "langwage"], "Welsh is a beautiful ___."),
      ("muscle", ["mussle", "muscel", "musle"], "The heart is a ___."), ("occur", ["ocur", "occurr", "ocurr"], "Earthquakes can ___ without warning."),
      ("opportunity", ["oppertunity", "oportunity", "opportunaty"], "This is a great ___ to learn."), ("physical", ["phisical", "fysical", "physicle"], "Swimming is good ___ exercise."),
      ("prejudice", ["predjudice", "prejudise", "prejedice"], "We should judge people without ___."), ("profession", ["proffession", "profesion", "proffesion"], "Teaching is a rewarding ___."),
      ("programme", ["programe", "progamme", "programm"], "My favourite TV ___ is on tonight."), ("recognise", ["reconise", "recognyse", "recognice"], "Would you ___ him in a crowd?"),
      ("relevant", ["relevent", "revelant", "relavant"], "Only include ___ facts in your report."), ("sacrifice", ["sacrafice", "sacrifise", "sacrifce"], "She made a ___ to help her friend."),
      ("shoulder", ["sholder", "shoulda", "shouldar"], "The parrot sat on his ___."), ("signature", ["signiture", "signatur", "signeture"], "Please add your ___ at the bottom."),
      ("suggest", ["sugest", "suggesst", "sugjest"], "Can you ___ a good book?"), ("symbol", ["simbol", "symbel", "symble"], "The heart is a ___ of love."),
      ("system", ["sistem", "systim", "systum"], "The solar ___ has eight planets."), ("variety", ["varity", "variaty", "varietty"], "The shop sells a ___ of cheeses."),
      ("bruise", ["bruse", "bruize", "brewse"], "He had a ___ on his knee."), ("cemetery", ["cemetary", "semetery", "cemitery"], "The old church has a ___."),
      ("conscience", ["concience", "conscence", "consciense"], "Her ___ told her to tell the truth."), ("desperate", ["desparate", "desprate", "desperite"], "The thirsty hikers were ___ for water.")]
WL_E = "This word is on the Year 5–6 statutory spelling list. Find the tricky part and learn it."


def u_word_list(U):
    R = U.R

    def m_spell():
        w, wr, s = R.choice(WL)
        return item("Which word is spelt correctly?", w, wr, WL_E)

    def m_fill():
        w, wr, s = R.choice(WL)
        return item("Which spelling completes the sentence correctly?<br>%s" % q(s), w, wr, WL_E)

    def m_wrong():
        w, wr, s = R.choice(WL)
        bad = R.choice(wr)
        ok = R.sample([x[0] for x in WL if x[0] != w], 3)
        return item("Which word is spelt <b>incorrectly</b>?", bad, ok, "The correct spelling is <i>%s</i>." % w)

    def m_sent():
        w, wr, s = R.choice(WL)
        good = cap(s.replace("___", w))
        o = [cap(s.replace("___", x)) for x in R.sample(wr, 3)]
        return item("Which sentence has no spelling mistakes?", good, o, WL_E)

    sets = U.sets([
        ("Spell it correctly", [(m_spell, 20)]),
        ("Words in sentences", [(m_fill, 20)]),
        ("Spot the mistake", [(m_wrong, 20)]),
        ("Which sentence is correct?", [(m_sent, 20)]),
        ("Mixed practice", [(m_wrong, 10), (m_spell, 5), (m_fill, 5)]),
    ])
    body = lesson(
        "<p>The <b>Year 5 and 6 word list</b> has 100 words that pupils should be able to spell by the end of primary school. Many contain a tricky part:</p>"
        "<ul><li>double letters: <i>appreciate, interrupt, opportunity, committee</i></li><li>unstressed vowels: <i>category, definite, desperate, cemetery</i></li>"
        "<li>silent or hidden letters: <i>muscle, conscience, signature</i></li><li>British spellings: <i>criticise, recognise, programme</i></li></ul>",
        [("Which is right: oppertunity or opportunity?", ["Split it: op-por-tu-ni-ty.", "Two p’s, then -por-."], "opportunity"),
         ("Which is right: relevent or relevant?", ["Think of relevance."], "relevant")],
        ["Using one letter where there are two: interupt, apreciate.", "Spelling the unclear vowel wrongly: catagory, desparate.",
         "Ending recognise or criticise with z instead of s."])
    faq = [("How many words are on the list?", "There are 100 statutory words for Years 5 and 6 in English Appendix 1."),
           ("How can I learn them?", "Look, say, cover, write, check. Break words into syllables and make up memory tricks."),
           ("Do I need British spellings?", "Yes. In England, use programme, recognise and criticise.")]
    return dict(area="S", std="Spell words from the Year 5 and 6 statutory word list (English Appendix 1).",
                title="Year 5 and 6 Word List Spellings", short="Statutory spelling words",
                meta="Free Year 5 spelling worksheets on the Year 5 and 6 statutory word list: according, appreciate, category, opportunity, signature and more. 100 questions with answers.",
                kb="Find the tricky part", ks="Learn the tricky part of each word: double letters, unclear vowels and silent letters.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ commas to clarify meaning
CLISTS = [("We bought", ["apples", "pears", "plums"]), ("Ella packed", ["a towel", "a swimsuit", "goggles"]), ("The zoo has", ["lions", "zebras", "penguins"]),
          ("For breakfast I had", ["toast", "an egg", "orange juice"]), ("Our flag is", ["red", "white", "blue"]), ("We visited", ["York", "Leeds", "Hull"]),
          ("Dad grows", ["carrots", "beans", "potatoes"]), ("In my pencil case there is", ["a pen", "a ruler", "a rubber"]),
          ("The recipe needs", ["flour", "eggs", "milk", "butter"]), ("My hobbies are", ["reading", "swimming", "drawing"]),
          ("The rainbow had", ["red", "orange", "yellow", "green"]), ("Mia invited", ["Ava", "Jack", "Leo", "Isla"])]
ADDR = [("Can you help me, Mum?", "Can you help me Mum?"), ("Thank you, Mr Lee.", "Thank you Mr Lee."), ("Freya, please sit down.", "Freya please sit down."),
        ("Hurry up, Jack!", "Hurry up Jack!"), ("Good morning, everyone.", "Good morning everyone."), ("Are you ready, Grandad?", "Are you ready Grandad?"),
        ("Leo, pass the ball!", "Leo pass the ball!"), ("Well done, team!", "Well done team!"), ("Excuse me, Miss Patel.", "Excuse me Miss Patel."),
        ("Look out, Ruby!", "Look out Ruby!"), ("Mum, where are my shoes?", "Mum where are my shoes?"), ("See you later, Kai.", "See you later Kai."),
        ("Happy birthday, Amelia!", "Happy birthday Amelia!"), ("Sam, it’s your turn.", "Sam it’s your turn.")]
AMB5 = [("Let’s eat, Grandma!", "Let’s eat Grandma!", "telling Grandma it is time to eat"), ("Stop, Jack!", "Stop Jack!", "telling Jack to stop"),
        ("Can we eat, Mum?", "Can we eat Mum?", "asking Mum if we can eat"), ("I love painting, my cat and my brother.", "I love painting my cat and my brother.", "a list of three things I love"),
        ("Help, Dad!", "Help Dad!", "calling Dad for help"), ("We’re going to cook, kids!", "We’re going to cook kids!", "telling the children that we will cook"),
        ("Shoot, Ava!", "Shoot Ava!", "telling Ava to shoot the ball"), ("Wake up, Theo!", "Wake up Theo!", "speaking to Theo and asking him to wake up")]


def u_commas(U):
    R = U.R

    def m_list():
        a, xs = R.choice(CLISTS)
        xs = R.sample(xs, len(xs))
        good = "%s %s and %s." % (a, ", ".join(xs[:-1]), xs[-1])
        wrong = ["%s %s and %s." % (a, " ".join(xs[:-1]), xs[-1]), "%s, %s and, %s." % (a, ", ".join(xs[:-1]), xs[-1]), "%s %s, and, %s." % (a, ", ".join(xs[:-1]), xs[-1])]
        return item("Which sentence uses commas correctly in a list?", good, wrong, "Put a comma between items in a list. Before the last item, use and instead of a comma.")

    def m_addr():
        good, bad = R.choice(ADDR)
        o = R.sample([x[1] for x in ADDR if x[0] != good], 2)
        return item("Which sentence uses a comma correctly?", good, [bad] + o, "Use a comma to separate the name of the person you are speaking to.")

    def m_amb():
        good, bad, mean = R.choice(AMB5)
        o = R.sample([x[0] for x in AMB5 if x[0] != good], 2)
        return item("Which sentence means <b>%s</b>?" % mean, good, [bad] + o, "Commas can change the meaning of a sentence.")

    def m_count():
        a, xs = R.choice(CLISTS)
        xs = R.sample(xs, len(xs))
        s = "%s %s and %s." % (a, " ".join(xs[:-1]), xs[-1])
        n = len(xs) - 2
        wr = [str(x) for x in (0, 1, 2, 3, 4) if x != n][:3]
        return item("How many commas are needed in this list sentence?<br>%s" % q(s), str(n), wr,
                    "Put a comma between the items, but not before the last item, where we use and. This list has %d items, so it needs %d comma%s." % (len(xs), n, "" if n == 1 else "s"))

    sets = U.sets([
        ("Commas in lists", [(m_list, 20)]),
        ("Speaking to someone", [(m_addr, 10), (m_amb, 4), (m_count, 6)]),
        ("How many commas?", [(m_count, 10), (m_list, 10)]),
        ("Lists and names", [(m_list, 10), (m_count, 10)]),
        ("Mixed practice", [(m_list, 8), (m_count, 8), (m_amb, 2), (m_addr, 2)]),
    ])
    body = lesson(
        "<p>Commas help the reader understand a sentence. In Year 5, use commas:</p>"
        "<ul><li>between items in a <b>list</b>: <i>We bought apples, pears and plums.</i> (No comma before <i>and</i>.)</li>"
        "<li>to separate the <b>name of the person you are speaking to</b>: <i>Thank you, Mr Lee.</i> / <i>Freya, please sit down.</i></li>"
        "<li>after a <b>fronted adverbial</b>: <i>After lunch, we played outside.</i></li></ul>"
        "<p>A missing comma can change the meaning: <i>Let’s eat, Grandma!</i> (speaking to Grandma) and <i>Let’s eat Grandma!</i> (a very different idea).</p>",
        [("Where do the commas go? Ella packed a towel a swimsuit and goggles.", ["Find the items: a towel, a swimsuit, goggles.", "Put a comma after the first item only."], "Ella packed a towel, a swimsuit and goggles."),
         ("Hurry up Jack!", ["Jack is the person being spoken to.", "Put a comma before his name."], "Hurry up, Jack!")],
        ["Putting a comma before and in a simple list.", "Forgetting the comma before or after a name when speaking to someone.", "Putting commas between every word."])
    faq = [("Do I put a comma before and in a list?", "In KS2, no. Write: apples, pears and plums."),
           ("Why does a name need a comma?", "It shows that you are speaking to that person, not talking about them."),
           ("Can a comma change the meaning?", "Yes. Let’s eat, Grandma! and Let’s eat Grandma! mean very different things.")]
    return dict(area="P", std="Use commas to clarify meaning or avoid ambiguity in writing, including commas in lists and when addressing someone (English Appendix 2, Year 5).",
                title="Commas to Clarify Meaning", short="Commas to clarify meaning",
                meta="Free Year 5 punctuation worksheets on commas: lists, speaking to someone by name and commas that change the meaning. 100 questions with answers.",
                kb="Commas make meaning clear", ks="Use commas between items in a list and before or after the name of the person you are speaking to.",
                body=body, faq=faq, sets=sets)


UNITS = [("silent-letters", 7, u_silent), ("ie-ei-and-ough", 8, u_ie_ough), ("statutory-spelling-words", 9, u_word_list), ("commas-to-clarify-meaning", 10, u_commas)]
