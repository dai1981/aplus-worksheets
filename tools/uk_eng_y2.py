# -*- coding: utf-8 -*-
"""UK English Year 2 – SPaG (English Appendix 1 and 2, Year 2). Short sentences. All sentences written for this site."""
from uk_eng import item, lesson, q, cap
from ela_common import item_cs


def ex(ws, a, n=3, R=None):
    return R.sample([w for w in ws if w != a], n)


# ------------------------------------------------------------ nouns with -ness, -er and compound nouns
NESS = [("kind", "kindness"), ("sad", "sadness"), ("dark", "darkness"), ("happy", "happiness"), ("ill", "illness"), ("good", "goodness"), ("fit", "fitness"),
        ("soft", "softness"), ("bright", "brightness"), ("lazy", "laziness"), ("silly", "silliness"), ("quiet", "quietness"), ("sick", "sickness"), ("fair", "fairness"),
        ("bold", "boldness"), ("weak", "weakness"), ("rude", "rudeness"), ("ugly", "ugliness"), ("tidy", "tidiness"), ("sweet", "sweetness"),
        ("loud", "loudness"), ("thick", "thickness"), ("cheeky", "cheekiness"), ("wet", "wetness"), ("cool", "coolness"), ("empty", "emptiness")]
ERN = [("teach", "teacher"), ("bake", "baker"), ("farm", "farmer"), ("paint", "painter"), ("swim", "swimmer"), ("run", "runner"), ("sing", "singer"),
       ("drive", "driver"), ("clean", "cleaner"), ("build", "builder"), ("garden", "gardener"), ("play", "player"), ("write", "writer"), ("dance", "dancer"),
       ("read", "reader"), ("climb", "climber"), ("win", "winner"), ("shop", "shopper"), ("skate", "skater"), ("ride", "rider"), ("work", "worker"),
       ("drum", "drummer"), ("jog", "jogger"), ("bowl", "bowler"), ("hunt", "hunter"), ("sail", "sailor")]
ERN = [x for x in ERN if x[1].endswith("er")]
COMP = [("white", "board", "whiteboard"), ("foot", "ball", "football"), ("rain", "bow", "rainbow"), ("sun", "flower", "sunflower"), ("bed", "room", "bedroom"),
        ("play", "ground", "playground"), ("tooth", "brush", "toothbrush"), ("snow", "man", "snowman"), ("lunch", "box", "lunchbox"), ("butter", "fly", "butterfly"),
        ("hair", "cut", "haircut"), ("star", "fish", "starfish"), ("pan", "cake", "pancake"), ("fire", "work", "firework"), ("cup", "board", "cupboard"),
        ("door", "bell", "doorbell"), ("bath", "room", "bathroom"), ("tea", "pot", "teapot"), ("rain", "coat", "raincoat"), ("super", "man", "superman"),
        ("sea", "shell", "seashell"), ("foot", "print", "footprint"), ("tooth", "paste", "toothpaste"), ("rain", "drop", "raindrop"), ("bed", "time", "bedtime"),
        ("home", "work", "homework"), ("snow", "flake", "snowflake"), ("sand", "castle", "sandcastle"), ("pop", "corn", "popcorn"), ("wind", "mill", "windmill"),
        ("lady", "bird", "ladybird"), ("hand", "bag", "handbag")]
NOTC = ["garden", "pencil", "rabbit", "window", "kitten", "castle", "giant", "carrot", "lemon", "tiger", "dinner", "monkey", "jacket", "basket", "robin", "wagon"]


def u_nouns2(U):
    R = U.R

    def m_ness():
        a, n = R.choice(NESS)
        wr = [a + "ness", a + "nes", a[:-1] + "iness"] if a.endswith("y") else [a + "nes", a + "niss", a + "ful"]
        wr = [x for x in dict.fromkeys(wr) if x != n]
        if len(wr) < 3:
            wr.append(a[:-1] + "inis")
        return item("Add <b>-ness</b> to <b>%s</b> to make a noun." % a, n, wr[:3], "%s + ness = <b>%s</b>.%s" % (a, n, " Change y to i first." if a.endswith("y") else ""))

    def m_er():
        v, n = R.choice(ERN)
        wr = [v + "er" if n != v + "er" else v + v[-1] + "er", v + "or", v + "ar"]
        wr = [x for x in dict.fromkeys(wr) if x != n][:3]
        if len(wr) < 3:
            return None
        return item("A person who likes to <b>%s</b> is a ___" % v, n, wr, "%s → <b>%s</b>." % (v, n))

    def m_comp():
        a, b, c = R.choice(COMP)
        wr = []
        for x in R.sample(COMP, len(COMP)):
            for cand in ("%s + %s" % (a, x[1]), "%s + %s" % (x[0], b), "%s + %s" % (x[0], x[1])):
                if cand != "%s + %s" % (a, b) and cand not in wr and "%s + %s" % (x[0], x[1]) != "%s + %s" % (a, b) and cand.replace(" + ", "") not in [y[2] for y in COMP]:
                    wr.append(cand)
                    break
            if len(wr) == 3:
                break
        return item("Which two words make <b>%s</b>?" % c, "%s + %s" % (a, b), wr, "<b>%s</b> is a compound word: %s + %s." % (c, a, b))

    def m_which():
        a, b, c = R.choice(COMP)
        return item("Which is a <b>compound word</b>?", c, R.sample(NOTC, 3), "<b>%s</b> = %s + %s." % (c, a, b))

    sets = U.sets([
        ("Nouns with -ness", [(m_ness, 14), (m_er, 6)]),
        ("Nouns with -er", [(m_er, 14), (m_ness, 6)]),
        ("Compound words", [(m_comp, 20)]),
        ("Find the compound word", [(m_which, 20)]),
        ("Mixed practice", [(m_ness, 2), (m_er, 2), (m_comp, 8), (m_which, 8)]),
    ])
    body = lesson("<p>You can make new <b>nouns</b>:</p><ul><li>add <b>-ness</b>: kind → kindness, happy → happiness</li>"
                  "<li>add <b>-er</b>: teach → teacher, farm → farmer</li><li>join two words: white + board = <b>whiteboard</b></li></ul>",
                  [("sad + ness", ["Just add -ness."], "sadness")], ["Writing happyness – change y to i.", "Writing swimer – double the m."])
    faq = [("What is a compound word?", "Two words joined to make one new word, like football."), ("Why is it runner and not runer?", "Short words with one short vowel double the last letter.")]
    return dict(area="G", std="Form nouns using suffixes such as -ness and -er and by compounding (English Appendix 2, Year 2).",
                title="Making Nouns: -ness, -er and Compounds", short="Making nouns",
                meta="Free Year 2 worksheets: nouns with -ness and -er, and compound words like whiteboard and football. 100 questions with answers.",
                kb="kindness, teacher, football", ks="Add -ness (kindness) or -er (teacher), or join two words (foot + ball = football).",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ -ful, -less and -ly
FL = ["care", "help", "hope", "use", "pain", "power", "colour", "harm", "fear", "thank", "play", "cheer", "rest", "home", "wonder", "joy"]
FL_FUL = {"care", "help", "hope", "use", "pain", "power", "colour", "harm", "fear", "thank", "play", "cheer", "rest", "wonder", "joy"}
FL_LESS = {"care", "help", "hope", "use", "pain", "power", "colour", "harm", "fear", "thank", "rest", "home", "joy"}
FL_S = [("care", "ful", "Be ___ when you cross the road."), ("care", "less", "It was ___ to drop the vase."), ("help", "ful", "Thank you, you were very ___."),
        ("use", "less", "A pen with no ink is ___."), ("use", "ful", "A torch is ___ in the dark."), ("pain", "ful", "My grazed knee was ___."),
        ("colour", "ful", "The garden is full of ___ flowers."), ("fear", "less", "The ___ knight fought the dragon."), ("hope", "ful", "We are ___ that it will be sunny."),
        ("home", "less", "The kitten was ___ until we found it."), ("play", "ful", "The ___ puppy chased its tail."), ("cheer", "ful", "Grandad is always smiling and ___."),
        ("harm", "less", "That spider is ___."), ("power", "ful", "A lion is a ___ animal."), ("thank", "ful", "I am ___ for my friends."), ("rest", "less", "I could not sleep. I felt ___."),
        ("wonder", "ful", "We had a ___ day at the zoo."), ("pain", "less", "The injection was quick and ___."), ("help", "less", "The baby bird was ___."), ("joy", "ful", "The wedding was a ___ day."),
        ("hope", "less", "I am ___ at skipping!"), ("colour", "less", "Water is a ___ liquid."), ("harm", "ful", "Litter is ___ to wildlife."),
        ("fear", "ful", "The mouse was ___ of the cat."), ("rest", "ful", "We had a quiet, ___ holiday."), ("power", "less", "The ant was ___ against the rain."),
        ("thank", "less", "Washing up is a ___ job."), ("care", "ful", "Carry the eggs in a ___ way."), ("use", "ful", "A map is ___ on a walk."),
        ("play", "ful", "Kittens are very ___."), ("help", "ful", "The ___ boy carried my bags."), ("joy", "less", "It was a grey and ___ day."),
        ("cheer", "ful", "The room was bright and ___."), ("wonder", "ful", "What a ___ surprise!"), ("home", "less", "The charity helps ___ people."), ("pain", "ful", "A bee sting is ___.")]
LY2 = [("slow", "slowly"), ("quick", "quickly"), ("loud", "loudly"), ("soft", "softly"), ("sad", "sadly"), ("kind", "kindly"), ("brave", "bravely"), ("quiet", "quietly"),
       ("neat", "neatly"), ("safe", "safely"), ("proud", "proudly"), ("careful", "carefully"), ("happy", "happily"), ("angry", "angrily"), ("bad", "badly"), ("glad", "gladly"),
       ("busy", "busily"), ("lucky", "luckily"), ("lazy", "lazily"), ("noisy", "noisily"), ("calm", "calmly"), ("bright", "brightly"), ("warm", "warmly"),
       ("sweet", "sweetly"), ("rude", "rudely"), ("polite", "politely"), ("easy", "easily"), ("sleepy", "sleepily"), ("hungry", "hungrily"), ("rough", "roughly"),
       ("nice", "nicely"), ("smart", "smartly")]


def u_ful_less_ly(U):
    R = U.R

    def m_fill():
        r, s, t = R.choice(FL_S)
        a = r + s
        wr = [r + ("less" if s == "ful" else "ful"), r + s + ("l" if s == "ful" else "s"), r + "ly"]
        return item("Which word fits?<br>%s" % q(t), a, wr, "-ful means <b>full of</b>. -less means <b>without</b>. <b>%s</b> fits here." % a)

    def m_mean():
        r = R.choice(sorted(FL_FUL | FL_LESS))
        s = R.choice([x for x in ("ful", "less") if (x == "ful" and r in FL_FUL) or (x == "less" and r in FL_LESS)])
        m = ("full of " if s == "ful" else "without ") + r
        o = [("without " if s == "ful" else "full of ") + r, "very " + r, r + " again"]
        return item("What does <b>%s%s</b> mean?" % (r, s), m, o, "-ful means full of. -less means without.")

    def m_ly():
        a, b = R.choice(LY2)
        wr = [a + "ley", a + "lly" if not a.endswith("l") else a + "y", a + "ly" if b != a + "ly" else a[:-1] + "ly"]
        wr = [x for x in dict.fromkeys(wr) if x != b]
        if len(wr) < 3:
            wr.append(a + "li")
        return item("Add <b>-ly</b> to <b>%s</b>." % a, b, wr[:3], "%s → <b>%s</b>.%s" % (a, b, " Change y to i." if a.endswith("y") else ""))

    PAIRS = sorted(FL_FUL & FL_LESS)

    def m_opp():
        r = R.choice(PAIRS)
        k = R.choice(["ful", "less"])
        a = r + ("less" if k == "ful" else "ful")
        o = [r + k, r + "ly", R.choice([x for x in PAIRS if x != r]) + ("less" if k == "ful" else "ful")]
        return item("What is the opposite of <b>%s%s</b>?" % (r, k), a, o, "-ful (full of) and -less (without) are opposites.")

    sets = U.sets([
        ("-ful or -less?", [(m_fill, 20)]),
        ("What does it mean?", [(m_mean, 20)]),
        ("Adding -ly", [(m_ly, 20)]),
        ("Opposites", [(m_opp, 16), (m_fill, 4)]),
        ("Mixed practice", [(m_fill, 5), (m_mean, 3), (m_ly, 6), (m_opp, 6)]),
    ])
    body = lesson("<ul><li><b>-ful</b> means full of: care → <b>careful</b></li><li><b>-less</b> means without: care → <b>careless</b></li>"
                  "<li><b>-ly</b> makes an adverb that tells us how: slow → <b>slowly</b>, happy → <b>happily</b></li></ul>",
                  [("Without hope", ["-less means without."], "hopeless")], ["Writing carefull with two l’s.", "Writing happyly instead of happily."])
    faq = [("Why does -ful have one l?", "The suffix -ful always has one l: careful, helpful."), ("What does an adverb do?", "It tells us how something happens: she ran quickly.")]
    return dict(area="G", std="Form adjectives using -ful and -less, and use -ly to turn adjectives into adverbs (English Appendix 2, Year 2).",
                title="Suffixes: -ful, -less and -ly", short="-ful, -less and -ly",
                meta="Free Year 2 worksheets: careful and careless, helpful and helpless, slowly and happily. 100 questions with answers.",
                kb="-ful = full of, -less = without", ks="careful (full of care), careless (without care). Add -ly to say how: slowly.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ -er and -est
ADJ2 = [("tall", "taller", "tallest"), ("small", "smaller", "smallest"), ("fast", "faster", "fastest"), ("long", "longer", "longest"), ("cold", "colder", "coldest"),
        ("big", "bigger", "biggest"), ("hot", "hotter", "hottest"), ("fat", "fatter", "fattest"), ("wet", "wetter", "wettest"), ("sad", "sadder", "saddest"),
        ("happy", "happier", "happiest"), ("funny", "funnier", "funniest"), ("busy", "busier", "busiest"), ("noisy", "noisier", "noisiest"), ("easy", "easier", "easiest"),
        ("nice", "nicer", "nicest"), ("late", "later", "latest"), ("wide", "wider", "widest"), ("safe", "safer", "safest"), ("strong", "stronger", "strongest"),
        ("quick", "quicker", "quickest"), ("loud", "louder", "loudest"), ("thin", "thinner", "thinnest"), ("tiny", "tinier", "tiniest")]
ER_S = [("A giraffe is ___ than a horse.", "tall", 1), ("The cheetah is the ___ animal on land.", "fast", 2), ("Today is ___ than yesterday.", "cold", 1),
        ("An elephant is ___ than a dog.", "big", 1), ("This is the ___ day of the year.", "hot", 2), ("That was the ___ joke ever!", "funny", 2),
        ("My bag is ___ than yours.", "small", 1), ("The blue whale is the ___ animal.", "big", 2), ("A snail is ___ than a cat.", "slow", 1)]


def u_er_est(U):
    R = U.R

    def m_form():
        a, er, est = R.choice(ADJ2)
        k = R.choice([1, 2])
        c = [er, est][k - 1]
        s = "er" if k == 1 else "est"
        cand = [a + s, a + a[-1] + s, [est, er][k - 1], a + "e" + s, a[:-1] + s, a + s + s[-1]]
        wr = [x for x in dict.fromkeys(cand) if x != c]
        return item("Add <b>-%s</b> to <b>%s</b>." % (s, a), c, wr[:3], "%s → <b>%s</b>." % (a, c))

    def m_pick():
        a, er, est = R.choice(ADJ2)
        k = R.choice([1, 2])
        t = ["The tree is ___ than the house.", "This is the ___ of all."][k - 1]
        return item("Which word fits? (<b>%s</b>)<br>%s" % (a, q(t)), [er, est][k - 1], [[est, er][k - 1], a, "more " + a],
                    "Use <b>-er</b> to compare two things. Use <b>-est</b> for the most of all.")

    def m_two():
        a, er, est = R.choice(ADJ2)
        k = R.choice(["two", "all"])
        return item("Which word compares <b>%s</b>?" % ("two things" if k == "two" else "three or more things"), er if k == "two" else est,
                    [est if k == "two" else er, a, R.choice([x[0] for x in ADJ2 if x[0] != a])], "-er compares two things. -est means the most of all.")

    sets = U.sets([
        ("Add -er or -est", [(m_form, 20)]),
        ("Which word fits?", [(m_pick, 20)]),
        ("Two or more?", [(m_two, 20)]),
        ("More practice", [(m_form, 10), (m_pick, 10)]),
        ("Mixed practice", [(m_form, 7), (m_pick, 7), (m_two, 6)]),
    ])
    body = lesson("<p>Add <b>-er</b> to compare two things: <i>A giraffe is taller than a horse.</i></p>"
                  "<p>Add <b>-est</b> for the most of all: <i>The cheetah is the fastest.</i></p>"
                  "<ul><li>big → bi<b>gg</b>er (double the last letter)</li><li>happy → happ<b>i</b>er (y to i)</li><li>nice → nic<b>er</b> (just add r)</li></ul>",
                  [("big + est", ["Short word, short vowel: double the g."], "biggest")], ["Writing biger or happyer.", "Using -est when you compare only two."])
    faq = [("When do I double the last letter?", "When a short word ends in one vowel and one consonant: hot → hotter."),
           ("What if the word ends in e?", "Just add -r or -st: nice → nicer, nicest.")]
    return dict(area="G", std="Use the suffixes -er and -est in adjectives (English Appendix 2, Year 2).",
                title="Adjectives with -er and -est", short="-er and -est",
                meta="Free Year 2 worksheets: taller and tallest, bigger and biggest, happier and happiest. 100 questions with answers.",
                kb="-er for two, -est for all", ks="taller compares two things; tallest is the most of all. big → bigger, happy → happier.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ and, but, or
ABO = [("I like apples", "and", "I like pears"), ("I want to play out", "but", "it is raining"), ("Would you like juice", "or", "would you like milk"),
       ("We ran fast", "but", "we missed the bus"), ("The cat is black", "and", "it has green eyes"), ("You can walk", "or", "you can ride your bike"),
       ("I tried to lift the box", "but", "it was too heavy"), ("We went to the park", "and", "we fed the ducks"), ("Shall we paint", "or", "shall we draw"),
       ("Sam has a dog", "but", "he does not have a cat"), ("Mum baked a cake", "and", "we ate it all"), ("Do you want a story", "or", "do you want a song"),
       ("The shop was open", "but", "it had no bread"), ("It was sunny", "and", "we went to the beach"), ("We can stay in", "or", "we can go out"),
       ("I looked everywhere", "but", "I could not find my shoe"), ("The baby laughed", "and", "she clapped her hands"), ("Is it Tuesday", "or", "is it Wednesday"),
       ("The dog is small", "but", "it barks loudly"), ("Leo read a book", "and", "Mia drew a picture"), ("We could have pizza", "or", "we could have pasta"),
       ("I wanted to win", "but", "I came second"), ("The wind blew", "and", "the rain fell"), ("Is your coat red", "or", "is it blue"),
       ("I can hop", "but", "I cannot skip"), ("We had soup", "and", "then we had pie"), ("Shall I sit here", "or", "shall I sit there"),
       ("The water was cold", "but", "we swam anyway"), ("Kai likes maths", "and", "he likes art"), ("Do you want a pen", "or", "do you want a pencil"),
       ("The door was locked", "but", "the window was open"), ("Ava found a shell", "and", "she kept it"), ("We can walk home", "or", "we can get the bus"),
       ("The film was long", "but", "it was funny"), ("Dad cooked", "and", "Mum washed up"), ("Is the baby awake", "or", "is she asleep")]
WH = [("I will help you", "if", "you ask nicely"), ("We stayed in", "because", "it was cold"), ("I was asleep", "when", "the phone rang"), ("I know", "that", "you like cake"),
      ("You can play out", "if", "you finish your tea"), ("He was sad", "because", "his toy broke"), ("We sang", "when", "Grandad came in"), ("She said", "that", "she was tired"),
      ("We can go to the beach", "if", "it is sunny"), ("I ate an apple", "because", "I was hungry"), ("The dog barks", "when", "the doorbell rings"), ("I hope", "that", "you feel better"),
      ("Wear a hat", "if", "it is hot"), ("The plant died", "because", "it had no water"), ("I smiled", "when", "I saw my friend"), ("Dad says", "that", "we can stay up late"),
      ("Bring an umbrella", "if", "it rains"), ("We clapped", "because", "the show was good"), ("The bird flew off", "when", "the cat came"), ("I think", "that", "it will snow"),
      ("Call me", "if", "you get lost"), ("Ben was late", "because", "he missed the bus"), ("We cheered", "when", "we scored"), ("Mum knows", "that", "I love chips"),
      ("You will get wet", "if", "you stand in the rain"), ("The baby cried", "because", "she was hungry"), ("I wake up", "when", "the sun comes up"), ("I wish", "that", "it would snow"),
      ("Shout", "if", "you need help"), ("We ran inside", "because", "it was raining"), ("The bell rang", "when", "it was home time"), ("Gran said", "that", "she loved my card"),
      ("I can come", "if", "Mum says yes"), ("The cat hid", "because", "it was scared"), ("Leo was happy", "when", "he won"), ("We learnt", "that", "bats sleep in the day")]
WH_M = {"if": "something that might happen", "because": "a reason (why)", "when": "a time", "that": "more information about what someone knows, says or thinks"}
AB_M = {"and": "adds more", "but": "shows something different or unexpected", "or": "gives a choice"}


def u_and_but_or(U):
    R = U.R

    def m_fill():
        a, c, b = R.choice(ABO)
        end = "?" if c == "or" and a.split()[0] in ("Would", "Shall", "Do", "Is") else "."
        return item("Which word joins these best?<br>%s" % q("%s ___ %s%s" % (a, b, end)), c, [x for x in ["and", "but", "or", "the"] if x != c], "<b>%s</b> %s." % (c, AB_M[c]))

    def m_why():
        a, c, b = R.choice(ABO)
        end = "?" if c == "or" and a.split()[0] in ("Would", "Shall", "Do", "Is") else "."
        return item("What does <b>%s</b> do in this sentence?<br>%s" % (c, q("%s %s %s%s" % (a, c, b, end))), "It " + AB_M[c] + ".",
                    ["It " + v + "." for k, v in AB_M.items() if k != c] + ["It gives a time."], "<b>%s</b> %s." % (c, AB_M[c]))

    def m_sub():
        a, c, b = R.choice(WH)
        return item("Which word fits best?<br>%s" % q("%s ___ %s." % (a, b)), c, [x for x in ["if", "because", "when", "that"] if x != c], "<b>%s</b> introduces %s." % (c, WH_M[c]))

    def m_find():
        a, c, b = R.choice(WH + ABO)
        end = "?" if c == "or" and a.split()[0] in ("Would", "Shall", "Do", "Is") else "."
        s = "%s %s %s%s" % (a, c, b, end)
        seen, o = set(), []
        for w in [x.strip(".?") for x in s.split()]:
            if w.lower() != c and len(w) > 2 and w.lower() not in seen:
                seen.add(w.lower())
                o.append(w)
        if len(o) < 3:
            return None
        return item("Which word is the <b>joining word</b>?<br>%s" % q(s), c, R.sample(o, 3), "<b>%s</b> joins the two parts." % c)

    sets = U.sets([
        ("and, but or or?", [(m_fill, 20)]),
        ("What does it do?", [(m_why, 20)]),
        ("when, if, that or because?", [(m_sub, 20)]),
        ("Find the joining word", [(m_find, 20)]),
        ("Mixed practice", [(m_fill, 5), (m_sub, 10), (m_why, 5)]),
    ])
    body = lesson("<p><b>Joining words</b> link ideas.</p><ul><li><b>and</b> adds more</li><li><b>but</b> shows something different</li><li><b>or</b> gives a choice</li>"
                  "<li><b>because</b> gives a reason, <b>when</b> gives a time, <b>if</b> says what might happen, <b>that</b> adds information</li></ul>",
                  [("I want to play out ___ it is raining.", ["The two parts are different."], "but")], ["Using and when the ideas are different.", "Mixing up when and if."])
    faq = [("What are these words called?", "They are conjunctions."), ("Can I start with because?", "Yes, if both parts are there: Because it rained, we stayed in.")]
    return dict(area="G", std="Use coordination (or, and, but) and subordination (when, if, that, because) (English Appendix 2, Year 2).",
                title="Joining Words: and, but, or, because", short="Joining words",
                meta="Free Year 2 conjunction worksheets: and, but, or, when, if, that and because. 100 grammar questions with answers.",
                kb="Joining words link ideas", ks="and adds, but shows a change, or gives a choice. because, when, if and that add more.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ sentence types
SEN = [("The sun is shining.", "statement"), ("Our cat is called Pip.", "statement"), ("We went to the zoo.", "statement"), ("Frogs live near ponds.", "statement"),
       ("My brother is six.", "statement"), ("It rained all day.", "statement"), ("The bus is late.", "statement"), ("Owls hunt at night.", "statement"),
       ("Where is my coat?", "question"), ("Can you swim?", "question"), ("What time is it?", "question"), ("Do you like peas?", "question"), ("Who ate the cake?", "question"),
       ("Is it your birthday?", "question"), ("How old are you?", "question"), ("Why is the sky blue?", "question"),
       ("What a lovely day!", "exclamation"), ("How tall you are!", "exclamation"), ("What a big dog that is!", "exclamation"), ("How fast he runs!", "exclamation"),
       ("What a mess you have made!", "exclamation"), ("How kind you are!", "exclamation"), ("What a funny hat!", "exclamation"), ("How cold it is!", "exclamation"),
       ("Close the door.", "command"), ("Wash your hands.", "command"), ("Sit down, please.", "command"), ("Put on your coat.", "command"), ("Stir the mixture.", "command"),
       ("Line up by the door.", "command"), ("Turn off the light.", "command"), ("Feed the fish.", "command"),
       ("Bees make honey.", "statement"), ("The shop shuts at five.", "statement"), ("I have a red bike.", "statement"), ("Snow is cold.", "statement"),
       ("Grandad grows carrots.", "statement"), ("The door is open.", "statement"), ("We have PE today.", "statement"), ("Fish live in water.", "statement"),
       ("Where do you live?", "question"), ("Did you see the fox?", "question"), ("Which bag is yours?", "question"), ("Are you hungry?", "question"),
       ("When is lunch?", "question"), ("Can I help?", "question"), ("Have you got a pen?", "question"), ("Who is your teacher?", "question"),
       ("What a beautiful garden!", "exclamation"), ("How loud that drum is!", "exclamation"), ("What a lot of snow!", "exclamation"), ("How brave you were!", "exclamation"),
       ("What a clever dog!", "exclamation"), ("How lovely it smells!", "exclamation"), ("What a long tail it has!", "exclamation"), ("How quickly you ran!", "exclamation"),
       ("Pass me the salt, please.", "command"), ("Brush your teeth.", "command"), ("Tidy your room.", "command"), ("Open your books.", "command"),
       ("Hold my hand.", "command"), ("Write your name at the top.", "command"), ("Water the plants.", "command"), ("Hang up your coat.", "command")]
SEN_E = {"statement": "A <b>statement</b> tells you something. It ends with a full stop.", "question": "A <b>question</b> asks something. It ends with a question mark.",
         "exclamation": "An <b>exclamation</b> starts with What or How and ends with an exclamation mark.",
         "command": "A <b>command</b> tells someone to do something. It starts with a bossy verb."}
TYPES = ["statement", "question", "exclamation", "command"]


def u_sentence_types(U):
    R = U.R

    def m_type():
        s, k = R.choice(SEN)
        return item("What kind of sentence is this?<br>%s" % q(s), k, [x for x in TYPES if x != k], SEN_E[k])

    def m_find():
        k = R.choice(TYPES)
        s = R.choice([x[0] for x in SEN if x[1] == k])
        o = [R.choice([x[0] for x in SEN if x[1] == t]) for t in TYPES if t != k]
        return item("Which one is a <b>%s</b>?" % k, s, o, SEN_E[k])

    def m_end():
        s, k = R.choice([x for x in SEN if x[1] != "command"])
        base = s[:-1]
        m = s[-1]
        return item_cs("Which is punctuated correctly?", s, [base + x for x in ".?!" if x != m] + [base[0].lower() + base[1:] + m], SEN_E[k])

    def m_verb():
        s, k = R.choice([x for x in SEN if x[1] == "command"])
        w = s.split()[0]
        o = list(dict.fromkeys(x.strip(".,") for x in s.split()[1:] if len(x.strip(".,")) > 2))
        for e in ["please", "now", "slowly", "quickly"]:
            if len(o) < 3 and e not in o:
                o.append(e)
        return item("Which word is the <b>bossy verb</b>?<br>%s" % q(s), w, o[:3], "A command starts with a bossy verb: <b>%s</b>." % w)

    sets = U.sets([
        ("What kind of sentence?", [(m_type, 20)]),
        ("Find the sentence", [(m_find, 20)]),
        ("Punctuate it", [(m_end, 20)]),
        ("Commands", [(m_verb, 8), (m_type, 6), (m_find, 6)]),
        ("Mixed practice", [(m_type, 6), (m_find, 6), (m_end, 6), (m_verb, 2)]),
    ])
    body = lesson("<ul><li><b>Statement</b>: tells you something. <i>The sun is shining.</i></li><li><b>Question</b>: asks something. <i>Can you swim?</i></li>"
                  "<li><b>Exclamation</b>: starts with What or How. <i>What a lovely day!</i></li><li><b>Command</b>: tells you to do something. <i>Close the door.</i></li></ul>",
                  [("Wash your hands.", ["It tells you to do something."], "a command")], ["Thinking every sentence with ! is an exclamation.", "Forgetting the question mark."])
    faq = [("Can a command end with !?", "Yes, if it is urgent: Stop!"), ("What is a bossy verb?", "The verb at the start of a command, such as sit, wash or close.")]
    return dict(area="G", std="Recognise statements, questions, exclamations and commands (English Appendix 2, Year 2).",
                title="Statements, Questions and Commands", short="Sentence types",
                meta="Free Year 2 worksheets: statements, questions, exclamations and commands. 100 grammar questions with answers.",
                kb="Tell, ask, exclaim or command", ks="Statements tell, questions ask, exclamations show feeling and commands give orders.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ noun phrases
NP2 = [("the", "blue", "butterfly"), ("a", "fluffy", "kitten"), ("the", "tall", "giraffe"), ("a", "shiny", "coin"), ("the", "noisy", "parrot"), ("a", "big", "red bus"),
       ("the", "tiny", "mouse"), ("a", "hot", "cup of tea"), ("the", "old", "castle"), ("a", "spotty", "dog"), ("the", "cold", "ice cream"), ("a", "muddy", "boot"),
       ("the", "sleepy", "owl"), ("a", "huge", "whale"), ("the", "green", "frog"), ("a", "soft", "pillow"), ("the", "bright", "moon"), ("a", "sticky", "bun"),
       ("the", "brave", "knight"), ("a", "furry", "bear"), ("the", "wet", "umbrella"), ("a", "crunchy", "apple"), ("the", "spooky", "house"), ("a", "lovely", "garden"),
       ("the", "smelly", "sock"), ("a", "golden", "crown"), ("the", "hungry", "fox"), ("a", "bumpy", "road"), ("the", "pink", "flamingo"), ("a", "sharp", "pencil"),
       ("the", "busy", "bee"), ("a", "dark", "cave"), ("the", "little", "robin"), ("a", "silly", "clown"), ("the", "deep", "pond"), ("a", "warm", "scarf"),
       ("the", "kind", "nurse"), ("a", "heavy", "box"), ("the", "yellow", "duck"), ("a", "wobbly", "tooth")]
NOUNS2 = ["butterfly", "kitten", "giraffe", "coin", "parrot", "mouse", "castle", "dog", "boot", "owl", "whale", "frog", "pillow", "moon", "bun", "knight", "bear", "apple", "house", "garden"]


def u_noun_phrases2(U):
    R = U.R

    def m_adj():
        d, a, n = R.choice(NP2)
        o = R.sample([x[1] for x in NP2 if x[1] != a], 2) + [n.split()[-1]]
        return item("Which word <b>describes</b> the noun?<br>%s" % q("%s %s %s" % (d, a, n)), a, o, "<b>%s</b> is an adjective. It describes the %s." % (a, n))

    def m_noun():
        d, a, n = R.choice(NP2)
        h = n.split()[-1] if " of " not in n else n.split()[0]
        o = [d, a, R.choice([x for x in ("big", "small", "happy") if x != a])]
        return item("Which word is the <b>noun</b>?<br>%s" % q("%s %s %s" % (d, a, n)), h, o, "The noun is the thing: <b>%s</b>." % h)

    def m_best():
        d, a, n = R.choice(NP2)
        good = "%s %s %s" % (d, a, n)
        o = ["%s %s" % (d, a), "%s %s %s" % (a, d, n), "%s %s" % (a, n)]
        return item("Which is a <b>noun phrase</b> that describes something?", good, o, "Determiner + adjective + noun: <i>%s</i>." % good)

    sets = U.sets([
        ("Find the describing word", [(m_adj, 20)]),
        ("Find the noun", [(m_noun, 20)]),
        ("Build a noun phrase", [(m_best, 20)]),
        ("More practice", [(m_best, 6), (m_adj, 7), (m_noun, 7)]),
        ("Mixed practice", [(m_best, 7), (m_adj, 6), (m_noun, 7)]),
    ])
    body = lesson("<p>A <b>noun phrase</b> is a group of words about a noun.</p><p>Add an <b>adjective</b> to describe it: <i>the butterfly → the <b>blue</b> butterfly</i>.</p>",
                  [("the ___ kitten", ["Choose a describing word."], "the fluffy kitten")], ["Putting the adjective after the noun: the kitten fluffy.", "Missing out the determiner."])
    faq = [("What is an adjective?", "A word that describes a noun: blue, big, fluffy."), ("Can I use two adjectives?", "Yes: the big red bus.")]
    return dict(area="G", std="Use expanded noun phrases for description and specification, such as the blue butterfly (English Appendix 2, Year 2).",
                title="Noun Phrases: the Blue Butterfly", short="Noun phrases",
                meta="Free Year 2 noun phrase worksheets: adjectives and nouns, the blue butterfly, a fluffy kitten. 100 questions with answers.",
                kb="Adjective + noun", ks="the butterfly → the blue butterfly. An adjective describes the noun.", body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ past and present tense
TV = [("walk", "walks", "walked", "walking"), ("jump", "jumps", "jumped", "jumping"), ("play", "plays", "played", "playing"), ("run", "runs", "ran", "running"),
      ("eat", "eats", "ate", "eating"), ("swim", "swims", "swam", "swimming"), ("sing", "sings", "sang", "singing"), ("go", "goes", "went", "going"),
      ("write", "writes", "wrote", "writing"), ("laugh", "laughs", "laughed", "laughing"), ("climb", "climbs", "climbed", "climbing"), ("read", "reads", "read", "reading"),
      ("ride", "rides", "rode", "riding"), ("draw", "draws", "drew", "drawing"), ("bake", "bakes", "baked", "baking"), ("help", "helps", "helped", "helping"),
      ("dance", "dances", "danced", "dancing"), ("sit", "sits", "sat", "sitting"), ("cook", "cooks", "cooked", "cooking"), ("paint", "paints", "painted", "painting")]
SUBJ2 = [("I", "am", "was", False), ("she", "is", "was", True), ("he", "is", "was", True), ("we", "are", "were", False), ("they", "are", "were", False),
         ("Ella", "is", "was", True), ("the children", "are", "were", False), ("my cousin", "is", "was", True)]
T2 = ["present", "past", "present progressive", "past progressive"]
T2_E = {"present": "Present tense: it happens now or every day (walks).", "past": "Past tense: it has already happened (walked).",
        "present progressive": "Present progressive: is/are + -ing (is walking).", "past progressive": "Past progressive: was/were + -ing (was walking)."}


def vf2(t, s, v):
    if t == "present":
        return v[1] if s[3] else v[0]
    if t == "past":
        return v[2]
    if t == "present progressive":
        return "%s %s" % (s[1], v[3])
    return "%s %s" % (s[2], v[3])


def u_tense2(U):
    R = U.R

    def m_name():
        v, s = R.choice(TV), R.choice(SUBJ2)
        t = R.choice(T2)
        if v[0] == "read" and t in ("present", "past"):
            return None
        return item("Which tense is the verb?<br>%s" % q("%s %s." % (cap(s[0]), vf2(t, s, v))), t, [x for x in T2 if x != t], T2_E[t])

    def m_past():
        v, s = R.choice(TV), R.choice(SUBJ2)
        if v[0] == "read":
            return None
        return item("Change it to the <b>past</b>.<br>%s" % q("%s %s every day." % (cap(s[0]), vf2("present", s, v))), "%s %s yesterday." % (cap(s[0]), v[2]),
                    ["%s %s yesterday." % (cap(s[0]), x) for x in [vf2("present", s, v), v[0] + "ed" if v[2] != v[0] + "ed" else v[0] + "d", vf2("present progressive", s, v)]],
                    "The past of <i>%s</i> is <b>%s</b>." % (v[0], v[2]))

    def m_prog():
        v, s = R.choice(TV), R.choice(SUBJ2)
        t = R.choice(["present progressive", "past progressive"])
        good = vf2(t, s, v)
        wrong_aux = ({"am": "is", "is": "are", "are": "is"}[s[1]] if t == "present progressive" else ("were" if s[2] == "was" else "was"))
        o = ["%s %s" % (wrong_aux, v[3]), "%s %s" % (s[1] if t == "present progressive" else s[2], v[0]), v[3]]
        return item("Complete it in the <b>%s</b>.<br>%s" % (t, q("%s ___. (%s)" % (cap(s[0]), v[0]))), good, o, T2_E[t])

    sets = U.sets([
        ("Name the tense", [(m_name, 20)]),
        ("Change to the past", [(m_past, 20)]),
        ("-ing forms", [(m_prog, 20)]),
        ("More practice", [(m_name, 10), (m_past, 10)]),
        ("Mixed practice", [(m_name, 7), (m_past, 7), (m_prog, 6)]),
    ])
    body = lesson("<ul><li><b>Present</b>: <i>She walks.</i></li><li><b>Past</b>: <i>She walked.</i></li>"
                  "<li><b>Present progressive</b>: <i>She is walking.</i></li><li><b>Past progressive</b>: <i>She was walking.</i></li></ul>"
                  "<p>Keep to the same tense in your writing.</p>",
                  [("I run to school. (past)", ["The past of run is ran."], "I ran to school.")], ["Writing runned instead of ran.", "Mixing past and present in one story."])
    faq = [("Why is it ran, not runned?", "Some verbs change: run → ran, go → went, eat → ate."), ("What is the progressive?", "is/are/was/were + a verb with -ing.")]
    return dict(area="G", std="Use the present and past tenses correctly and consistently, including the progressive form (English Appendix 2, Year 2).",
                title="Past and Present Tense", short="Past and present tense",
                meta="Free Year 2 worksheets: present and past tense, is walking and was walking. 100 grammar questions with answers.",
                kb="walks, walked, is walking", ks="Present: she walks. Past: she walked. Progressive: she is walking, she was walking.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ commas in lists
LISTS2 = [("I need", ["a pencil", "a ruler", "a rubber"]), ("We saw", ["lions", "tigers", "zebras"]), ("In my bag there is", ["a book", "an apple", "a coat"]),
          ("We will buy", ["eggs", "milk", "bread"]), ("I like", ["red", "blue", "green"]), ("At the farm there were", ["cows", "pigs", "sheep"]),
          ("Mum packed", ["sandwiches", "crisps", "grapes"]), ("My friends are", ["Sam", "Ava", "Leo"]), ("On the beach we found", ["shells", "crabs", "seaweed"]),
          ("For the cake we need", ["flour", "sugar", "butter", "eggs"]), ("I can see", ["a cat", "a dog", "a bird"]), ("We played", ["tag", "football", "hopscotch"]),
          ("My pets are", ["a hamster", "a fish", "a rabbit"]), ("The flag is", ["red", "white", "blue"]), ("In the garden there are", ["roses", "daisies", "tulips"]),
          ("We visited", ["Paris", "Rome", "Madrid"]), ("I ate", ["peas", "carrots", "chicken"]), ("The rainbow has", ["red", "orange", "yellow", "green"]),
          ("Gran has", ["two cats", "a dog", "a parrot"]), ("I put on", ["my hat", "my scarf", "my gloves"]),
          ("In the pond there are", ["frogs", "fish", "newts"]), ("We need", ["paper", "glue", "scissors"]), ("My favourite fruits are", ["grapes", "plums", "melon"]),
          ("Dad bought", ["apples", "pears", "bananas", "cherries"]), ("At the zoo we saw", ["monkeys", "penguins", "seals"]), ("I can play", ["the drum", "the piano", "the recorder"]),
          ("We went on", ["a train", "a bus", "a boat"]), ("In my pencil case there is", ["a pen", "a glue stick", "a sharpener"]), ("The sky was", ["grey", "dark", "stormy"]),
          ("For tea we had", ["fish", "chips", "peas"]), ("My cousins are", ["Amir", "Ruby", "Jack", "Isla"]), ("On the shelf there are", ["books", "toys", "games"]),
          ("I saw", ["a fox", "a badger", "an owl"]), ("We need to pack", ["socks", "pants", "a toothbrush"]), ("The days I like are", ["Friday", "Saturday", "Sunday"]),
          ("In the box there were", ["crayons", "stickers", "beads"])]


def lst(items, comma_and=False):
    return ", ".join(items[:-1]) + ("," if comma_and else "") + " and " + items[-1]


def u_commas2(U):
    R = U.R

    def m_ok():
        a, it = R.choice(LISTS2)
        good = "%s %s." % (a, lst(it))
        wr = ["%s %s." % (a, " ".join(it[:-1]) + " and " + it[-1]), "%s %s." % (a, ", ".join(it)), "%s %s." % (a, " and, ".join(it))]
        return item("Which list is punctuated correctly?", good, wr, "Put a comma between the items. Use <b>and</b> before the last one.")

    def m_where():
        a, it = R.choice(LISTS2)
        s = "%s %s." % (a, " ".join(it[:-1]) + " and " + it[-1])
        good = "after <b>%s</b>" % it[0] if len(it) == 3 else "after <b>%s</b> and <b>%s</b>" % (it[0], it[1])
        o = ["after <b>%s</b>" % a.split()[-1], "after <b>%s</b>" % it[-1], "before <b>%s</b>" % it[0]]
        return item("Where does the comma go?<br>%s" % q(s), good, o, "The comma goes between the items: %s %s." % (a, lst(it)))

    def m_count():
        a, it = R.choice(LISTS2)
        n = len(it) - 2
        s = "%s %s." % (a, lst(it))
        return item("How many commas are in this list?<br>%s" % q(s), str(n), [str(x) for x in [0, 1, 2, 3, 4] if x != n][:3], "There are %d items, so we need %d comma%s." % (len(it), n, "" if n == 1 else "s"))

    def m_and():
        a, it = R.choice(LISTS2)
        s = "%s %s, %s ___ %s." % ((a,) + tuple(it[:2]) + (it[2],)) if len(it) == 3 else None
        if not s:
            return None
        return item("Which word goes before the last item?<br>%s" % q(s), "and", ["but", "so", "the"], "We use <b>and</b> before the last item in a list.")

    sets = U.sets([
        ("Which list is right?", [(m_ok, 20)]),
        ("Where does the comma go?", [(m_where, 20)]),
        ("How many commas?", [(m_count, 10), (m_and, 10)]),
        ("More practice", [(m_count, 10), (m_and, 10)]),
        ("Mixed practice", [(m_ok, 5), (m_where, 5), (m_count, 5), (m_and, 5)]),
    ])
    body = lesson("<p>Use <b>commas</b> to separate items in a list. Put <b>and</b> before the last item.</p>"
                  "<p><i>I need a pencil, a ruler and a rubber.</i></p><p>There is usually no comma before <b>and</b>.</p>",
                  [("We saw lions tigers and zebras.", ["Put a comma between lions and tigers."], "We saw lions, tigers and zebras.")],
                  ["Missing out the comma.", "Putting a comma after every word.", "Forgetting and before the last item."])
    faq = [("Do I put a comma before and?", "In Year 2, no. Write: a pencil, a ruler and a rubber."), ("How many commas do I need?", "One fewer than the items before and.")]
    return dict(area="P", std="Use commas to separate items in a list (English Appendix 2, Year 2).",
                title="Commas in Lists", short="Commas in lists",
                meta="Free Year 2 worksheets: commas in lists, with and before the last item. 100 punctuation questions with answers.",
                kb="Commas between list items", ks="I need a pencil, a ruler and a rubber. Use commas between items and and before the last.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ apostrophes
CON2 = [("do not", "don’t"), ("cannot", "can’t"), ("did not", "didn’t"), ("is not", "isn’t"), ("I am", "I’m"), ("it is", "it’s"), ("we are", "we’re"), ("they are", "they’re"),
        ("you are", "you’re"), ("I will", "I’ll"), ("she is", "she’s"), ("he is", "he’s"), ("was not", "wasn’t"), ("could not", "couldn’t"), ("I have", "I’ve"),
        ("we will", "we’ll"), ("does not", "doesn’t"), ("are not", "aren’t"), ("has not", "hasn’t"), ("would not", "wouldn’t"),
        ("should not", "shouldn’t"), ("we have", "we’ve"), ("you will", "you’ll"), ("it will", "it’ll"), ("that is", "that’s"), ("he will", "he’ll"),
        ("she will", "she’ll"), ("they will", "they’ll")]
OWN2 = [("Sam", "bike"), ("the dog", "bone"), ("Mia", "hat"), ("the cat", "bowl"), ("Grandad", "glasses"), ("the teacher", "desk"), ("my sister", "doll"), ("the king", "crown"),
        ("Dad", "car"), ("the bird", "nest"), ("Leo", "lunchbox"), ("the baby", "blanket"), ("Zoe", "kite"), ("the farmer", "tractor"), ("Mum", "phone"), ("the fox", "tail"),
        ("Isla", "scarf"), ("the clown", "nose"), ("Grandma", "cake"), ("the horse", "saddle"), ("Kai", "football"), ("the queen", "castle"),
        ("my brother", "bed"), ("the owl", "feathers"), ("Ella", "pencil"), ("the pirate", "ship"), ("Ben", "coat"), ("the giant", "boots")]


def bad_con(f, c):
    a = c.replace("’", "")
    i = c.index("’")
    b = c[:i - 1] + "’" + c[i - 1] + c[i + 1:] if i > 0 else a
    return [a, b, f.replace(" ", "’", 1)]


def u_apostrophes2(U):
    R = U.R

    def m_short():
        f, c = R.choice(CON2)
        wr = [x for x in dict.fromkeys(bad_con(f, c)) if x != c]
        if len(wr) < 3:
            wr.append(c.replace("’", "’’"))
        return item_cs("What is the short form of <b>%s</b>?" % f, c, wr[:3], "The apostrophe shows where letters are missing: %s → <b>%s</b>." % (f, c))

    def m_long():
        f, c = R.choice(CON2)
        o = R.sample([x[0] for x in CON2 if x[0] != f], 3)
        return item("What does <b>%s</b> mean?" % c, f, o, "<b>%s</b> = %s." % (c, f))

    def m_own():
        o, t = R.choice(OWN2)
        good = "%s’s %s" % (o, t)
        wr = ["%ss %s" % (o, t), "%s %s’s" % (o, t), "%ss’ %s" % (o, t)]
        return item_cs("Which shows that the <b>%s</b> belongs to <b>%s</b>?" % (t, o), good, wr, "Add <b>’s</b> to the owner: %s." % good)

    def m_why():
        k = R.choice(["c", "o"])
        if k == "c":
            f, c = R.choice(CON2)
            s = c
            a = "letters are missing"
        else:
            o, t = R.choice(OWN2)
            s = "%s’s %s" % (o, t)
            a = "something belongs to someone"
        return item("Why is there an apostrophe in <b>%s</b>?" % s, "It shows " + a + ".", ["It shows " + x + "." for x in ["letters are missing", "something belongs to someone", "there is more than one", "it is a question"] if x != a],
                    "Apostrophes show missing letters (can’t) or belonging (Sam’s bike).")

    sets = U.sets([
        ("Short forms", [(m_short, 20)]),
        ("What does it mean?", [(m_long, 20)]),
        ("Belonging", [(m_own, 16), (m_why, 4)]),
        ("Why the apostrophe?", [(m_why, 20)]),
        ("Mixed practice", [(m_short, 5), (m_long, 5), (m_own, 5), (m_why, 5)]),
    ])
    body = lesson("<p>An <b>apostrophe</b> ( ’ ) has two jobs.</p><ul><li>It shows <b>missing letters</b>: do not → <b>don’t</b>, I am → <b>I’m</b></li>"
                  "<li>It shows <b>belonging</b>: the bike belongs to Sam → <b>Sam’s bike</b></li></ul>",
                  [("cannot", ["Take out the n and the o.", "Put an apostrophe there."], "can’t")], ["Putting the apostrophe in the wrong place: do’nt.", "Writing Sams bike with no apostrophe."])
    faq = [("Where does the apostrophe go in don’t?", "Where the o of not is missing: don’t."), ("Do plurals need an apostrophe?", "No. Two dogs has no apostrophe.")]
    return dict(area="P", std="Use apostrophes to mark where letters are missing and to mark singular possession (English Appendix 2, Year 2).",
                title="Apostrophes: Can’t and Sam’s", short="Apostrophes",
                meta="Free Year 2 apostrophe worksheets: contractions such as don’t and I’m, and possession such as Sam’s bike. 100 questions with answers.",
                kb="Missing letters or belonging", ks="do not → don’t (missing letters). Sam’s bike (the bike belongs to Sam).", body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ homophones
HOM2 = [[("there", "in that place", "Put the box over ___."), ("their", "belonging to them", "The children put on ___ coats."), ("they’re", "they are", "___ going to the park.")],
        [("to", "towards", "We walked ___ school."), ("too", "also, or more than enough", "This soup is ___ hot."), ("two", "the number 2", "I have ___ sisters.")],
        [("see", "look at", "I can ___ a rainbow."), ("sea", "a large area of salt water", "We swam in the ___.")],
        [("here", "in this place", "Come ___ please."), ("hear", "listen to", "Can you ___ the birds?")],
        [("quite", "a little or fairly", "It is ___ cold today."), ("quiet", "not noisy", "Please be ___ in the library.")],
        [("bare", "with nothing on", "He walked on the sand in ___ feet."), ("bear", "a big furry animal", "A brown ___ lives in the woods.")],
        [("one", "the number 1", "I have ___ brother."), ("won", "came first", "Our team ___ the match.")],
        [("sun", "the star that gives us light", "The ___ is hot today."), ("son", "a boy child", "Their ___ is called Max.")],
        [("be", "a form of the verb ‘to be’", "I will ___ seven next week."), ("bee", "an insect that makes honey", "A ___ landed on the flower.")],
        [("blue", "a colour", "The sky is ___."), ("blew", "moved air", "The wind ___ my hat off.")],
        [("night", "when it is dark", "Owls hunt at ___."), ("knight", "a soldier in armour", "The ___ rode a white horse.")],
        [("eye", "you see with it", "I have something in my ___."), ("I", "the word for yourself", "Can ___ come too?")],
        [("for", "a word used before who gets something", "This gift is ___ you."), ("four", "the number 4", "A dog has ___ legs.")],
        [("pear", "a fruit", "I ate a juicy ___."), ("pair", "two things that go together", "I need a new ___ of socks.")],
        [("road", "a street", "Look both ways before you cross the ___."), ("rode", "travelled on", "She ___ her bike to school.")],
        [("new", "not old", "I have a ___ bike."), ("knew", "was sure about", "I ___ the answer.")],
        [("sail", "move a boat with the wind", "We will ___ across the lake."), ("sale", "when things are sold cheaply", "The shop is having a ___.")],
        [("right", "correct", "Your answer is ___."), ("write", "put words on paper", "Please ___ your name.")],
        [("flour", "a powder used to make bread", "Mix the ___ and the eggs."), ("flower", "a plant with petals", "A daisy is a ___.")],
        [("tail", "it is at the back of a dog", "The dog wagged its ___."), ("tale", "a story", "Grandad told us a ___ about a dragon.")]]
HW2 = [w for g in HOM2 for w in g]


def u_homophones2(U):
    R = U.R

    def wr(w, g):
        o = [x[0] for x in g if x[0] != w]
        o += R.sample([x[0] for x in HW2 if x[0] not in o and x[0] != w], 3 - len(o))
        return o

    def m_fill():
        g = R.choice(HOM2)
        w, m, s = R.choice(g)
        o = wr(w, g)
        a = w
        if s.startswith("___"):
            a, o = cap(w), [cap(x) for x in o]
        return item("Which word fits?<br>%s" % q(s), a, o, "<b>%s</b> means %s." % (w, m))

    def m_mean():
        g = R.choice(HOM2)
        w, m, s = R.choice(g)
        return item("Which word means <b>%s</b>?" % m, w, wr(w, g), "<b>%s</b> means %s." % (w, m))

    def m_sent():
        g = R.choice(HOM2)
        w, m, s = R.choice(g)
        good = s.replace("___", w)
        others = [x[2].replace("___", w) for x in g if x[0] != w] + [x[2].replace("___", w) for x in R.sample([y for y in HW2 if y not in g], 4)]
        o = [cap(x) for x in dict.fromkeys(others) if x != good][:3]
        return item("Which sentence uses <b>%s</b> correctly?" % w, cap(good), o, "<b>%s</b> means %s." % (w, m))

    sets = U.sets([
        ("Which word fits?", [(m_fill, 20)]),
        ("What does it mean?", [(m_mean, 20)]),
        ("Which sentence is right?", [(m_sent, 20)]),
        ("More practice", [(m_fill, 10), (m_mean, 10)]),
        ("Mixed practice", [(m_fill, 7), (m_mean, 6), (m_sent, 7)]),
    ])
    body = lesson("<p><b>Homophones</b> sound the same but are spelt differently and mean different things.</p>"
                  "<ul><li><b>there</b> (that place), <b>their</b> (belonging to them), <b>they’re</b> (they are)</li><li><b>to</b>, <b>too</b> (also), <b>two</b> (2)</li>"
                  "<li><b>see</b> (look), <b>sea</b> (water)</li></ul>",
                  [("I have ___ sisters. (to / too / two)", ["It is a number."], "two")], ["Writing their when you mean there.", "Writing to when you mean too."])
    faq = [("How can I remember hear?", "You hear with your ear."), ("How do I know if it is they’re?", "Try saying they are. If it makes sense, use they’re.")]
    return dict(area="S", std="Spell homophones and near-homophones such as there, their and they’re, and to, too and two (English Appendix 1, Year 2).",
                title="Homophones: There, Their, They’re", short="Homophones",
                meta="Free Year 2 homophone worksheets: there, their, they’re; to, too, two; see and sea. 100 questions with answers.",
                kb="Same sound, different meaning", ks="there (place), their (belongs to them), they’re (they are). to, too, two.", body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ spelling patterns
SP2 = [("badge", "dge", ["bage", "badje", "bajge"], "a small sign you pin on"), ("bridge", "dge", ["brige", "bridje", "brigde"], "it goes over a river"),
       ("hedge", "dge", ["hege", "hedje", "hegde"], "a row of bushes"), ("fudge", "dge", ["fuge", "fudje", "fuje"], "a soft sweet"), ("edge", "dge", ["ege", "edje", "egde"], "the side of something"),
       ("cage", "ge", ["cadge", "caje", "caige"], "a box for a pet bird"), ("huge", "ge", ["hudge", "huje", "hugh"], "very big"), ("page", "ge", ["padge", "paje", "paig"], "part of a book"),
       ("large", "ge", ["lardge", "larje", "lardj"], "big"), ("giant", "g", ["jiant", "gaint", "giunt"], "a very big person in stories"),
       ("city", "c", ["sity", "citty", "citey"], "a big town"), ("ice", "c", ["ise", "ais", "iss"], "frozen water"), ("pencil", "c", ["pensil", "pencel", "pensel"], "you write with it"),
       ("circle", "c", ["sircle", "circel", "cercle"], "a round shape"), ("face", "c", ["fase", "fayce", "facs"], "your eyes and nose are on it"),
       ("knee", "kn", ["nee", "kne", "knea"], "it bends in the middle of your leg"), ("knock", "kn", ["nock", "knok", "noch"], "tap on a door"),
       ("know", "kn", ["noe", "knowe", "kno"], "to have learnt something"), ("gnome", "gn", ["nome", "gnoam", "knome"], "a small garden figure"),
       ("write", "wr", ["rite", "wrihte", "writ"], "put words on paper"), ("wrong", "wr", ["rong", "wronge", "wrog"], "not right"), ("wrist", "wr", ["rist", "wrisst", "wrest"], "it joins your hand to your arm"),
       ("table", "le", ["tabel", "tabal", "tabil"], "you eat at it"), ("apple", "le", ["appel", "appal", "aple"], "a crunchy fruit"), ("bottle", "le", ["bottel", "bottal", "botle"], "it holds a drink"),
       ("camel", "el", ["camle", "camal", "camil"], "an animal with a hump"), ("tunnel", "el", ["tunnle", "tunnal", "tunel"], "a way under a hill"), ("squirrel", "el", ["squirrle", "squirral", "squirel"], "a bushy-tailed animal"),
       ("metal", "al", ["metle", "metel", "metil"], "iron and gold are this"), ("hospital", "al", ["hospitle", "hospitel", "hospitil"], "where doctors work"),
       ("animal", "al", ["animle", "animel", "aminal"], "a living thing such as a dog"), ("pencil", "il", ["pencle", "pencel", "pencal"], "you write with it"),
       ("fossil", "il", ["fossle", "fossel", "fossal"], "old bones turned to stone")]
SP2 += [("judge", "dge", ["juge", "judje", "jugde"], "the person in charge of a court"), ("gem", "g", ["jem", "gemm", "jemm"], "a precious stone"),
        ("knife", "kn", ["nife", "knif", "kniff"], "you cut food with it"), ("wrap", "wr", ["rap", "wrapp", "rapp"], "cover a present with paper"),
        ("puddle", "le", ["puddel", "puddal", "pudle"], "a small pool of rainwater"), ("pupil", "il", ["puple", "pupel", "pupal"], "a child at school")]
SP2 = [x for i, x in enumerate(SP2) if not (x[0] == "pencil" and x[1] == "il")] + [("nostril", "il", ["nostrle", "nostrel", "nostral"], "a hole in your nose")]
SP2_N = {"dge": "-dge after a short vowel", "ge": "-ge after a long vowel or a consonant", "g": "g before e, i or y", "c": "c before e, i or y (s sound)",
         "kn": "silent k (kn)", "gn": "silent g (gn)", "wr": "silent w (wr)", "le": "-le at the end", "el": "-el at the end", "al": "-al at the end", "il": "-il at the end"}


def u_patterns2(U):
    R = U.R

    def m_spell():
        w, p, wr, m = R.choice(SP2)
        o = [x for x in wr if x not in ("no",)]
        if len(o) < 3:
            o.append(w + "e")
        return item("Which is spelt right? <i>(%s)</i>" % m, w, o[:3], "<b>%s</b>: %s." % (w, SP2_N[p]))

    def m_same():
        w, p, wr, m = R.choice(SP2)
        same = [x[0] for x in SP2 if x[1] == p and x[0] != w]
        if not same:
            return None
        a = R.choice(same)
        o = R.sample(sorted({x[0] for x in SP2 if SP2_N[x[1]] != SP2_N[p]}), 3)
        return item("Which word has the same spelling pattern as <b>%s</b>?" % w, a, o, "Both have %s." % SP2_N[p])

    def m_def():
        w, p, wr, m = R.choice(SP2)
        o = R.sample([x[0] for x in SP2 if x[0] != w], 3)
        return item("Which word means <b>%s</b>?" % m, w, o, "<b>%s</b> means %s." % (w, m))

    sets = U.sets([
        ("Which is spelt right?", [(m_spell, 20)]),
        ("Same pattern", [(m_same, 20)]),
        ("Word meanings", [(m_def, 20)]),
        ("More practice", [(m_spell, 6), (m_same, 14)]),
        ("Mixed practice", [(m_spell, 6), (m_same, 8), (m_def, 6)]),
    ])
    body = lesson("<ul><li><b>-dge</b> after a short vowel (badge, bridge); <b>-ge</b> after other sounds (cage, huge)</li>"
                  "<li><b>c</b> sounds like s before e, i, y (city, ice)</li><li>silent letters: <b>kn</b>ee, <b>gn</b>ome, <b>wr</b>ite</li>"
                  "<li>endings <b>-le</b> (table), <b>-el</b> (camel), <b>-al</b> (metal), <b>-il</b> (fossil)</li></ul>",
                  [("bri___ (over a river)", ["Short i sound, so use -dge."], "bridge")], ["Writing brige for bridge.", "Writing rite for write.", "Writing tabel for table."])
    faq = [("Why is it badge but cage?", "After a short vowel use -dge. After a long vowel use -ge."), ("Why can’t I hear the k in knee?", "The k is silent. Learn kn words by heart.")]
    return dict(area="S", std="Spell words with -ge and -dge, soft c, kn, gn and wr, and -le, -el, -al and -il endings (English Appendix 1, Year 2).",
                title="Spelling Patterns: -dge, kn, wr, -le", short="Spelling patterns",
                meta="Free Year 2 spelling worksheets: badge and cage, city, knee, write, table, camel, metal and fossil. 100 questions with answers.",
                kb="Learn the tricky letters", ks="badge, city, knee, write, table, camel, metal and fossil all have tricky letters.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ adding endings to words ending in y and e
END2 = [("cry", "ed", "cried", ["cryed", "cride", "creid"]), ("try", "ing", "trying", ["triing", "tryeing", "tring"]), ("baby", "s", "babies", ["babys", "babyes", "babis"]),
        ("happy", "er", "happier", ["happyer", "happer", "hapier"]), ("copy", "ed", "copied", ["copyed", "copid", "coppied"]), ("fly", "s", "flies", ["flys", "flyes", "flis"]),
        ("lady", "s", "ladies", ["ladys", "ladyes", "ladis"]), ("funny", "est", "funniest", ["funnyest", "funest", "funnest"]), ("carry", "ed", "carried", ["carryed", "caried", "carred"]),
        ("hurry", "ing", "hurrying", ["hurriing", "hurring", "hurying"]), ("spy", "s", "spies", ["spys", "spyes", "spis"]), ("play", "ed", "played", ["plaied", "playd", "pled"]),
        ("hike", "ing", "hiking", ["hikeing", "hikking", "hikng"]), ("bake", "ed", "baked", ["bakeed", "backed", "bakd"]), ("nice", "er", "nicer", ["niceer", "nicor", "niser"]),
        ("smile", "ing", "smiling", ["smileing", "smilling", "smilng"]), ("shine", "y", "shiny", ["shiney", "shinny", "shinie"]), ("ride", "ing", "riding", ["rideing", "ridding", "ridng"]),
        ("pat", "ing", "patting", ["pating", "patteing", "patin"]), ("hum", "ing", "humming", ["huming", "hummeing", "humin"]), ("drop", "ed", "dropped", ["droped", "dropt", "droppd"]),
        ("sad", "er", "sadder", ["sader", "saddr", "sadda"]), ("run", "er", "runner", ["runer", "runnar", "runor"]), ("sun", "y", "sunny", ["suny", "sunney", "sunnie"]),
        ("big", "est", "biggest", ["bigest", "biggist", "biggst"]), ("hop", "ed", "hopped", ["hoped", "hopt", "hopd"]), ("stop", "ing", "stopping", ["stoping", "stopeing", "stoppin"]),
        ("wide", "est", "widest", ["wideest", "widdest", "widst"]), ("late", "er", "later", ["lateer", "latter", "laiter"]), ("dry", "ed", "dried", ["dryed", "dride", "dreid"]),
        ("puppy", "s", "puppies", ["puppys", "puppyes", "pupies"]), ("tidy", "ed", "tidied", ["tidyed", "tided", "tiddied"]), ("bake", "er", "baker", ["bakeer", "backer", "bakker"]),
        ("love", "ing", "loving", ["loveing", "lovving", "lovng"]), ("shop", "ing", "shopping", ["shoping", "shopeing", "shopin"]), ("fat", "er", "fatter", ["fater", "fatier", "fattr"]),
        ("story", "s", "stories", ["storys", "storyes", "stores"]), ("wave", "ed", "waved", ["waveed", "wavved", "wavd"])]
END2_R = {"y": "If a word ends in a consonant + y, change y to i before the ending (but keep y before -ing).",
          "e": "If a word ends in e, drop the e before an ending that starts with a vowel.",
          "dbl": "If a short word ends in one vowel + one consonant, double the last letter.", "plain": "Just add the ending."}


def rule2(b, s, c):
    if b.endswith("y") and b[-2] not in "aeiou":
        return "y"
    if b.endswith("e"):
        return "e"
    if c.startswith(b + b[-1]):
        return "dbl"
    return "plain"


def u_endings2(U):
    R = U.R

    def m_add():
        b, s, c, wr = R.choice(END2)
        return item("Add <b>-%s</b> to <b>%s</b>." % (s, b), c, wr, END2_R[rule2(b, s, c)])

    def m_rule():
        b, s, c, wr = R.choice(END2)
        k = rule2(b, s, c)
        CH = {"y": "Change y to i", "e": "Drop the e", "dbl": "Double the last letter", "plain": "Just add the ending"}
        if k == "y" and s == "ing":
            return None
        return item("What do you do to <b>%s</b> before adding <b>-%s</b>?" % (b, s), CH[k], [v for kk, v in CH.items() if kk != k], END2_R[k] + " %s → %s." % (b, c))

    def m_odd():
        b, s, c, wr = R.choice(END2)
        o = R.sample([x[2] for x in END2 if x[0] != b], 3)
        bad = R.choice(wr)
        return item("Which word is spelt <b>wrong</b>?", bad, o, "It should be <b>%s</b>." % c)

    sets = U.sets([
        ("Add the ending", [(m_add, 20)]),
        ("What do you do?", [(m_rule, 20)]),
        ("Spot the mistake", [(m_odd, 20)]),
        ("More practice", [(m_add, 6), (m_odd, 14)]),
        ("Mixed practice", [(m_add, 6), (m_rule, 6), (m_odd, 8)]),
    ])
    body = lesson("<ul><li><b>y → i</b>: cry → cr<b>i</b>ed, baby → bab<b>ies</b>, happy → happ<b>i</b>er (but try → trying)</li>"
                  "<li><b>drop the e</b>: hike → hiking, bake → baked</li><li><b>double</b>: pat → pa<b>tt</b>ing, hum → hu<b>mm</b>ing</li></ul>",
                  [("cry + ed", ["Consonant + y: change y to i."], "cried")], ["Writing cryed or babys.", "Writing hikeing.", "Writing pating instead of patting."])
    faq = [("Why is it trying, not triing?", "Keep the y before -ing, or you would get ii."), ("Why is it played, not plaied?", "There is a vowel before the y, so keep it.")]
    return dict(area="S", std="Add -es, -ed, -er, -est and -ing to words ending in y or e, and double the last letter of short words (English Appendix 1, Year 2).",
                title="Adding Endings: cried, hiking, patting", short="Adding endings",
                meta="Free Year 2 spelling worksheets: y to i (cried, babies), drop the e (hiking) and doubling (patting). 100 questions with answers.",
                kb="y to i, drop the e, double", ks="cry → cried, hike → hiking, pat → patting. Check the end of the word first.",
                body=body, faq=faq, sets=sets)


UNITS = [("making-nouns", 1, u_nouns2), ("ful-less-and-ly", 2, u_ful_less_ly), ("er-and-est", 3, u_er_est), ("joining-words", 4, u_and_but_or),
         ("statements-questions-exclamations-and-commands", 5, u_sentence_types), ("noun-phrases", 6, u_noun_phrases2), ("past-and-present-tense", 7, u_tense2),
         ("commas-in-lists", 8, u_commas2), ("apostrophes", 9, u_apostrophes2), ("homophones", 10, u_homophones2), ("spelling-patterns", 11, u_patterns2),
         ("adding-endings", 12, u_endings2)]
