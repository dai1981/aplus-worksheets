# -*- coding: utf-8 -*-
"""US ELA Grade 2 – vocabulary (L.2.4, L.2.5) and reading (RI.2.2, RL.2.2). All sentences, paragraphs and fables written for this site."""
from ela_common import item, lesson, q, cap
import ela_words as W

PAS = "<span class='pas'>%s</span>"

# ------------------------------------------------------------ compound words (L.2.4d)
COMP = [("sunflower", "sun", "flower", "a tall flower that turns toward the sun"), ("rainbow", "rain", "bow", "a curved band of colors in the sky after rain"),
        ("birdhouse", "bird", "house", "a little house for birds"), ("bookshelf", "book", "shelf", "a shelf for books"),
        ("toothbrush", "tooth", "brush", "a brush for your teeth"), ("snowman", "snow", "man", "a man made of snow"),
        ("backpack", "back", "pack", "a bag you carry on your back"), ("cupcake", "cup", "cake", "a little cake baked in a cup"),
        ("doghouse", "dog", "house", "a house for a dog"), ("mailbox", "mail", "box", "a box for mail"),
        ("sandbox", "sand", "box", "a box filled with sand to play in"), ("lunchbox", "lunch", "box", "a box to carry your lunch"),
        ("raincoat", "rain", "coat", "a coat you wear in the rain"), ("sunlight", "sun", "light", "light from the sun"),
        ("goldfish", "gold", "fish", "a small orange-gold fish"), ("bedtime", "bed", "time", "the time to go to bed"),
        ("playground", "play", "ground", "a place outside where children play"), ("seashell", "sea", "shell", "a shell from the sea"),
        ("sailboat", "sail", "boat", "a boat that moves with a sail"), ("fishbowl", "fish", "bowl", "a glass bowl for a fish"),
        ("teapot", "tea", "pot", "a pot for making tea"), ("toothpaste", "tooth", "paste", "paste you put on a toothbrush"),
        ("flashlight", "flash", "light", "a small light you hold in your hand"), ("bathtub", "bath", "tub", "a tub you take a bath in"),
        ("homework", "home", "work", "schoolwork you do at home"), ("snowflake", "snow", "flake", "one small flake of snow"),
        ("footprint", "foot", "print", "a mark made by a foot"), ("hairbrush", "hair", "brush", "a brush for your hair"),
        ("doorbell", "door", "bell", "a bell you ring at the door"), ("lighthouse", "light", "house", "a tower with a light that helps ships"),
        ("rainstorm", "rain", "storm", "a storm with lots of rain"), ("waterfall", "water", "fall", "water that falls over rocks"),
        ("bookmark", "book", "mark", "something that marks your page in a book"), ("bedroom", "bed", "room", "a room with a bed"),
        ("treehouse", "tree", "house", "a little house built in a tree"), ("moonlight", "moon", "light", "light from the moon"),
        ("sidewalk", "side", "walk", "a path to walk on at the side of a street"), ("haircut", "hair", "cut", "a time when your hair is cut"),
        ("earmuffs", "ear", "muffs", "warm covers for your ears"), ("handshake", "hand", "shake", "shaking hands to say hello"),
        ("pancake", "pan", "cake", "a flat cake cooked in a pan"), ("houseboat", "house", "boat", "a boat that people live in"),
        ("eyelid", "eye", "lid", "the skin that covers your eye"), ("starfish", "star", "fish", "a sea animal shaped like a star"),
        ("farmhouse", "farm", "house", "a house on a farm"), ("bluebird", "blue", "bird", "a small blue bird")]
NOTCOMP = ["pencil", "window", "garden", "basket", "tiger", "rabbit", "yellow", "happy", "table", "kitten", "carrot", "button", "jacket",
           "river", "monkey", "puppy", "winter", "sister", "dinner", "planet", "pumpkin", "turtle", "wagon", "lemon", "candle", "picnic"]


def u_compound_words(U, P):
    R = U.R

    def m_parts():
        w, a, b, m = R.choice(COMP)
        cuts = [i for i in range(2, len(w) - 1) if i != len(a)]
        R.shuffle(cuts)
        wrong = ["%s + %s" % (w[:i], w[i:]) for i in cuts[:3]]
        return item("Which two words make the compound word <b>%s</b>?" % w, "%s + %s" % (a, b), wrong,
                    "<b>%s</b> = <b>%s</b> + <b>%s</b>." % (w, a, b))

    def m_join():
        w, a, b, m = R.choice(COMP)
        wrong = [b + a, "%s %s" % (a, b), a + "s" + b]
        return item("Put the two words together: <b>%s + %s</b>" % (a, b), w, wrong, "Write the two words as one word: <b>%s</b>." % w)

    def m_mean():
        w, a, b, m = R.choice(COMP)
        others = R.sample([x[3] for x in COMP if x[0] != w and x[1] != a and x[2] != b], 3)
        return item("Use the two small words to help you. What is %s?" % ("an <b>%s</b>" % w if w[0] in "aeiou" else "a <b>%s</b>" % w),
                    m, others, "<b>%s</b> + <b>%s</b>: %s %s is %s." % (a, b, "an" if w[0] in "aeiou" else "a", w, m))

    def m_word():
        w, a, b, m = R.choice(COMP)
        others = R.sample([x[0] for x in COMP if x[0] != w], 3)
        return item("Which compound word means <i>%s</i>?" % m, w, others, "<b>%s</b> = %s + %s." % (w, a, b))

    def m_find():
        w = R.choice(COMP)[0]
        return item("Which word is a compound word?", w, R.sample(NOTCOMP, 3),
                    "<b>%s</b> is made of two smaller words. The other words cannot be split into two words." % w)

    sets = U.sets([
        ("Find the compound word", [(m_find, 20)]),
        ("Two small words", [(m_parts, 20)]),
        ("Put the words together", [(m_join, 14), (m_find, 6)]),
        ("What does it mean?", [(m_mean, 20)]),
        ("Mixed practice", [(m_word, 14), (m_parts, 6)]),
    ])
    body = lesson(
        "<p>A <b>compound word</b> is two small words put together to make one new word.</p>"
        "<ul><li>sun + flower = <b>sunflower</b></li><li>rain + coat = <b>raincoat</b></li><li>tooth + brush = <b>toothbrush</b></li></ul>"
        "<p>To guess what a compound word means, read the two small words. A <i>raincoat</i> is a coat for the rain.</p>",
        [("What is a birdhouse?", ["bird + house", "a house for birds"], "a little house for birds"),
         ("Which is a compound word: pencil or snowman?", ["snow + man", "pencil cannot be split into two words"], "snowman")],
        ["Writing the two words with a space: snow man.", "Thinking any long word is a compound word: basket, garden.",
         "Putting the words in the wrong order: flowersun."])
    faq = [("What is a compound word?", "Two words joined together to make a new word, like cupcake or mailbox."),
           ("How do compound words help me read?", "Find the two small words. They give a clue to the meaning: a bookshelf is a shelf for books."),
           ("Is butterfly a compound word?", "Yes, it is made of butter and fly, but the meaning does not come from the two words. Most compound words are easier to guess.")]
    return dict(code="L.2.4d", std="Use knowledge of the meaning of individual words to predict the meaning of compound words (e.g., birdhouse, lighthouse, housefly; bookshelf, notebook, bookmark).",
                title="Compound Words", short="Compound words",
                meta="Free Grade 2 compound word worksheets: sunflower, raincoat, toothbrush. Find the two small words and the meaning. 100 questions with answers (Common Core L.2.4d).",
                kb="sun + flower = sunflower", ks="Two small words make one new word. The small words help you guess the meaning.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ prefixes and root words (L.2.4b, L.2.4c)
PRE2 = {"un": "not", "re": "again", "pre": "before", "dis": "not or the opposite of"}
PW2 = [(p, r) for p, r in W.PREFIX_WORDS if p in PRE2]
FAM = [("help", ["helper", "helpful", "helping", "unhelpful"]), ("play", ["player", "playful", "replay", "playing"]),
       ("teach", ["teacher", "teaching", "reteach", "teaches"]), ("kind", ["kindness", "kindly", "unkind", "kinder"]),
       ("paint", ["painter", "painting", "repaint", "painted"]), ("care", ["careful", "careless", "caring", "cared"]),
       ("read", ["reader", "reading", "reread", "readable"]), ("farm", ["farmer", "farming", "farms", "farmed"]),
       ("joy", ["joyful", "joyfully", "enjoy", "joys"]), ("sing", ["singer", "singing", "sings", "songbird"]),
       ("cook", ["cooker", "cooking", "cookbook", "precook"]), ("fair", ["unfair", "fairly", "fairness", "fairer"]),
       ("lock", ["unlock", "locked", "locker", "locking"]), ("build", ["builder", "building", "rebuild", "builds"]),
       ("wash", ["washer", "washing", "rewash", "washable"]), ("dark", ["darkness", "darker", "darken", "darkest"]),
       ("thank", ["thankful", "thanks", "thanking", "thanked"]), ("hope", ["hopeful", "hopeless", "hoping", "hoped"])]
FAM_D = {r: ws for r, ws in FAM}


def pref_mean(p, r):
    m = W.PREFIX_MEAN.get(p + r)
    return m


def u_prefixes(U, P):
    R = U.R
    rows = [(p, r) for p, r in PW2 if pref_mean(p, r)]

    def m_mean():
        p, r = R.choice(rows)
        w = p + r
        m = pref_mean(p, r)
        others = R.sample([pref_mean(a, b) for a, b in rows if b != r and pref_mean(a, b) != m], 3)
        return item("What does <b>%s</b> mean?" % w, m, others, "<b>%s-</b> means %s. <b>%s</b> means %s." % (p, PRE2[p], w, m))

    def m_prefix():
        p = R.choice(sorted(PRE2))
        return item("What does the prefix <b>%s-</b> mean?" % p, PRE2[p], [PRE2[x] for x in sorted(PRE2) if x != p],
                    "<b>%s-</b> means %s: %s." % (p, PRE2[p], ", ".join([a + b for a, b in rows if a == p][:3])))

    def m_make():
        p, r = R.choice(rows)
        m = pref_mean(p, r)
        others = [x + r for x in PRE2 if x != p]
        return item("Which word means <i>%s</i>?" % m, p + r, others, "<b>%s-</b> + %s = <b>%s</b>." % (p, r, p + r))

    def m_root():
        p, r = R.choice(rows)
        w = p + r
        wrong = [p, w[:len(p) + 1], r + "s"]
        return item("What is the root word in <b>%s</b>?" % w, r, wrong, "Take off the prefix <b>%s-</b>. The root word is <b>%s</b>." % (p, r))

    def m_family():
        r, ws = R.choice(FAM)
        w = R.choice(ws)
        others = R.sample([x for x in FAM_D if x != r and x not in w], 3)
        return item("<b>%s</b> is in the same word family as which word?" % w, r, others,
                    "<b>%s</b> has the root word <b>%s</b> in it. Words with the same root are related." % (w, r))

    def m_same():
        r, ws = R.choice(FAM)
        good = R.choice(ws)
        others = [R.choice(FAM_D[x]) for x in R.sample([x for x in FAM_D if x != r and x not in good], 3)]
        return item("Which word has the same root as <b>%s</b>?" % r, good, others, "<b>%s</b> is built on the root word <b>%s</b>." % (good, r))

    sets = U.sets([
        ("What does the prefix mean?", [(m_prefix, 4), (m_mean, 16)]),
        ("Add a prefix", [(m_make, 20)]),
        ("Find the root word", [(m_root, 20)]),
        ("Word families", [(m_family, 10), (m_same, 10)]),
        ("Mixed practice", [(m_mean, 8), (m_make, 6), (m_same, 6)]),
    ])
    body = lesson(
        "<p>A <b>prefix</b> goes at the start of a word and changes its meaning.</p>"
        "<ul><li><b>un-</b> = not: unhappy = not happy</li><li><b>re-</b> = again: retell = tell again</li>"
        "<li><b>pre-</b> = before: preheat = heat before</li><li><b>dis-</b> = not or the opposite: dislike</li></ul>"
        "<p>The <b>root word</b> is the main word. <i>Help</i> is the root of <i>helper</i>, <i>helpful</i> and <i>helping</i>.</p>",
        [("What does refill mean?", ["re- means again.", "refill = fill again."], "to fill again"),
         ("What is the root word in unlock?", ["Take off un-."], "lock")],
        ["Thinking every word that starts with un or re has a prefix: uncle, ready.", "Forgetting the root word when you read: unkind still has kind in it."])
    faq = [("What is a prefix?", "A word part added to the beginning of a word, like un-, re-, pre- or dis-."),
           ("What does re- mean?", "Again. Reread means read again."),
           ("What is a root word?", "The main word that other words are built from. Play is the root of player and replay.")]
    return dict(code="L.2.4b, L.2.4c", std="Determine the meaning of the new word formed when a known prefix is added to a known word (e.g., happy/unhappy, tell/retell). Use a known root word as a clue to the meaning of an unknown word with the same root (e.g., addition, additional).",
                title="Prefixes and Root Words", short="Prefixes and root words",
                meta="Free Grade 2 prefix and root word worksheets: un-, re-, pre-, dis- and word families like help, helper, helpful. 100 questions with answers (Common Core L.2.4b, L.2.4c).",
                kb="un- = not, re- = again", ks="A prefix changes a word. The root word is the main part: unkind = not kind.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ context clues (L.2.4a)
# (sentence, word, meaning, synonym, clue)
CTX2 = [
    ("The puppy was so tiny that it fit in my hand.", "tiny", "very small", "little", "fit in my hand"),
    ("After the long hike, Dad was weary and sat down to rest.", "weary", "tired", "sleepy", "sat down to rest"),
    ("The soup was scalding, so I waited for it to cool.", "scalding", "very hot", "boiling", "waited for it to cool"),
    ("Mia was furious when her brother broke her toy.", "furious", "very angry", "mad", "broke her toy"),
    ("The giant tree was taller than our house.", "giant", "very big", "huge", "taller than our house"),
    ("Ben was famished, so he ate two sandwiches.", "famished", "very hungry", "starving", "ate two sandwiches"),
    ("The old bridge was fragile, so only one person could cross at a time.", "fragile", "easy to break", "weak", "only one person could cross"),
    ("We hiked to the summit, the very top of the mountain.", "summit", "the top of a mountain", "peak", "the very top of the mountain"),
    ("The kitten was timid and hid under the bed.", "timid", "shy or easily scared", "shy", "hid under the bed"),
    ("The room was so silent that we could hear a pin drop.", "silent", "with no sound", "quiet", "hear a pin drop"),
    ("Ava was elated when she won the race and jumped for joy.", "elated", "very happy", "joyful", "jumped for joy"),
    ("The path was slick with ice, and we almost fell.", "slick", "slippery", "smooth", "almost fell"),
    ("Grandpa repaired the broken chair with glue and nails.", "repaired", "fixed", "mended", "glue and nails"),
    ("The cookies vanished; not one was left on the plate.", "vanished", "disappeared", "gone", "not one was left"),
    ("The water in the pond was murky, so we could not see the bottom.", "murky", "dark and dirty", "cloudy", "could not see the bottom"),
    ("Leo was certain the answer was right because he checked it twice.", "certain", "sure", "positive", "checked it twice"),
    ("The baby was drowsy and closed her eyes.", "drowsy", "sleepy", "tired", "closed her eyes"),
    ("We were soaked after we walked home in the rain.", "soaked", "very wet", "wet", "walked home in the rain"),
    ("The fox crept slowly and quietly toward the hen.", "crept", "moved slowly and quietly", "sneaked", "slowly and quietly"),
    ("The cake was enormous; it filled the whole table.", "enormous", "very large", "giant", "filled the whole table"),
    ("Kim was anxious about the test, so she could not sleep.", "anxious", "worried", "nervous", "could not sleep"),
    ("The tiger roared, and the loud sound echoed in the cave.", "roared", "made a loud deep sound", "growled", "loud sound"),
    ("The rabbit dashed into its hole as fast as it could.", "dashed", "ran fast", "raced", "as fast as it could"),
    ("My shoes were filthy, so I washed off the mud.", "filthy", "very dirty", "muddy", "washed off the mud"),
    ("The lemon was so sour that my mouth puckered.", "sour", "having a sharp taste", "tart", "my mouth puckered"),
    ("Sam was generous and shared his snack with everyone.", "generous", "happy to give and share", "giving", "shared his snack"),
    ("The flowers will wilt if you do not water them.", "wilt", "droop and become weak", "droop", "if you do not water them"),
    ("We gazed at the stars for a long time.", "gazed", "looked for a long time", "stared", "for a long time"),
    ("The ending of the movie was a surprise; no one expected it.", "surprise", "something you did not expect", "shock", "no one expected it"),
    ("The steep hill was hard to climb, and we had to stop often.", "steep", "going up sharply", "sharp", "hard to climb"),
    ("The pond was shallow, so the water only came to my knees.", "shallow", "not deep", "low", "only came to my knees"),
    ("The lamp was dim, and it was hard to read.", "dim", "not bright", "dark", "hard to read"),
    ("Maya gripped the rope tightly so she would not fall.", "gripped", "held tightly", "grabbed", "so she would not fall"),
    ("The bread was stale, hard and dry.", "stale", "old and dry", "dry", "hard and dry"),
    ("Our teacher was pleased with our neat work and smiled.", "pleased", "happy", "glad", "smiled"),
    ("The parrot can mimic words, so it says hello just like me.", "mimic", "copy", "copy", "says hello just like me"),
    ("The jar was empty; there was nothing inside.", "empty", "having nothing inside", "bare", "nothing inside"),
    ("The crowd was huge, with more people than I could count.", "huge", "very big", "large", "more people than I could count"),
    ("The tired puppy plopped down on its bed.", "plopped", "dropped down heavily", "flopped", "tired puppy"),
    ("Please be cautious near the hot stove so you do not get burned.", "cautious", "careful", "careful", "so you do not get burned"),
    ("The glass was transparent, so we could see the fish inside.", "transparent", "clear enough to see through", "clear", "could see the fish inside"),
    ("The squirrel will gather nuts and store them for winter.", "gather", "collect", "collect", "store them for winter"),
]


def u_context_clues(U, P):
    R = U.R
    means = [r[2] for r in CTX2]
    syns = sorted(set(r[3] for r in CTX2))
    clues = [r[4] for r in CTX2]

    def m_mean():
        s_, w, m, syn, c = R.choice(CTX2)
        others = R.sample(sorted(set(x for x in means if x != m and syn not in x)), 3)
        return item("Use the clues. What does <b>%s</b> mean?<br>%s" % (w, q(s_)), m, others,
                    "The clue <i>%s</i> shows that <b>%s</b> means “%s.”" % (c, w, m))

    def m_syn():
        s_, w, m, syn, c = R.choice(CTX2)
        others = R.sample([x for x in syns if x != syn and x not in m and x != w], 3)
        return item("Which word could take the place of <b>%s</b>?<br>%s" % (w, q(s_)), syn, others,
                    "<b>%s</b> means “%s,” so <b>%s</b> fits." % (w, m, syn))

    def m_clue():
        s_, w, m, syn, c = R.choice(CTX2)
        toks = [x.strip(".,;") for x in s_.split()]
        cw = set(c.lower().split())
        ph = []
        for i in range(len(toks) - 1):
            pair = toks[i:i + 2]
            if w in pair or any(x.lower() in cw for x in pair) or all(x.lower() in ("the", "a", "and", "so", "was", "it", "of", "to", "we") for x in pair):
                continue
            ph.append(" ".join(pair))
        ph += [x for x in toks if len(x) > 3 and x != w and x.lower() not in cw]
        ph = sorted(set(ph))
        if len(ph) < 3:
            return None
        return item("Which words are a clue to the meaning of <b>%s</b>?<br>%s" % (w, q(s_)), c, R.sample(ph, 3),
                    "<i>%s</i> helps you know that <b>%s</b> means “%s.”" % (c, w, m))

    sets = U.sets([
        ("Clues in the sentence", [(m_mean, 20)]),
        ("Find the clue", [(m_clue, 20)]),
        ("A word that fits", [(m_syn, 20)]),
        ("More clues", [(m_mean, 14), (m_clue, 6)]),
        ("Mixed practice", [(m_syn, 12), (m_clue, 8)]),
    ])
    body = lesson(
        "<p>When you read a word you do not know, look at the other words in the sentence. They are <b>context clues</b>.</p>"
        "<p><i>The puppy was so <b>tiny</b> that it fit in my hand.</i> Something that fits in your hand is small, so <b>tiny</b> means very small.</p>"
        "<p>Then try your meaning in the sentence. Does it make sense?</p>",
        [("Ben was famished, so he ate two sandwiches.", ["Clue: ate two sandwiches.", "People eat a lot when they are hungry."], "very hungry"),
         ("The bread was stale, hard and dry.", ["Clue: hard and dry."], "old and dry")],
        ["Guessing without reading the whole sentence.", "Choosing a meaning that does not make sense when you put it back in the sentence."])
    faq = [("What are context clues?", "Words in a sentence that help you figure out a word you do not know."),
           ("How do I check my guess?", "Put your meaning in place of the word and read the sentence again. If it makes sense, it is probably right."),
           ("What if there are no clues?", "Read the sentences before and after, look at the pictures, or ask an adult or use a dictionary.")]
    return dict(code="L.2.4a", std="Use sentence-level context as a clue to the meaning of a word or phrase.", title="Context Clues", short="Context clues",
                meta="Free Grade 2 context clues worksheets: use the words in a sentence to find the meaning of a new word. 100 questions with answers (Common Core L.2.4a).",
                kb="Other words in the sentence help", ks="Find the clue words, guess the meaning, then try it in the sentence.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ shades of meaning (L.2.5b)
LAD4 = [["tiny", "small", "big", "huge"], ["whisper", "talk", "shout", "scream"], ["cool", "cold", "icy", "freezing"],
        ["warm", "hot", "burning", "scorching"], ["walk", "jog", "run", "sprint"], ["nibble", "bite", "eat", "gobble"],
        ["sip", "drink", "gulp", "chug"], ["glad", "happy", "excited", "thrilled"], ["glum", "sad", "miserable", "heartbroken"],
        ["bothered", "annoyed", "angry", "furious"], ["uneasy", "nervous", "scared", "terrified"], ["drip", "trickle", "flow", "gush"],
        ["damp", "wet", "soggy", "soaked"], ["tap", "pat", "hit", "smash"], ["okay", "good", "great", "amazing"],
        ["breeze", "wind", "gust", "storm"], ["drizzle", "rain", "pour", "downpour"], ["sleepy", "tired", "worn out", "exhausted"],
        ["toss", "throw", "fling", "hurl"], ["giggle", "chuckle", "laugh", "roar"], ["peek", "look", "stare", "glare"],
        ["like", "enjoy", "love", "adore"], ["thin", "slim", "skinny", "scrawny"], ["pretty", "lovely", "beautiful", "gorgeous"]]
# words that go together in a sentence (verb pairs for "toss/throw/hurl")
SH_FR = {("toss", "throw", "fling", "hurl"): ("Mia gently ____ the ball to her baby brother.", "toss"),
         ("whisper", "talk", "shout", "scream"): ("In the library, we ____ so we do not bother anyone.", "whisper"),
         ("sip", "drink", "gulp", "chug"): ("The cocoa is very hot, so take a tiny ____.", "sip"),
         ("nibble", "bite", "eat", "gobble"): ("The mouse took a tiny ____ of the cheese.", "nibble"),
         ("walk", "jog", "run", "sprint"): ("At the end of the race, Ben ran as fast as he could. He ____ed to the finish.", "sprint"),
         ("peek", "look", "stare", "glare"): ("I took a quick ____ at my present before my birthday.", "peek"),
         ("drizzle", "rain", "pour", "downpour"): ("It was only a light ____, so we did not need an umbrella.", "drizzle"),
         ("tiny", "small", "big", "huge"): ("The whale was ____, as long as a school bus.", "huge"),
         ("bothered", "annoyed", "angry", "furious"): ("The giant stomped, shook his fists and roared. He was ____!", "furious"),
         ("damp", "wet", "soggy", "soaked"): ("I fell in the pool with my clothes on. I was ____!", "soaked"),
         ("warm", "hot", "burning", "scorching"): ("The bath water was nice and ____, not too hot.", "warm"),
         ("breeze", "wind", "gust", "storm"): ("A soft ____ moved the leaves a little.", "breeze"),
         ("sleepy", "tired", "worn out", "exhausted"): ("After the very long hike, we could not take one more step. We were ____!", "exhausted"),
         ("glad", "happy", "excited", "thrilled"): ("Zoe jumped and screamed with joy. She was ____!", "thrilled"),
         ("tap", "pat", "hit", "smash"): ("Give the door a light ____ so you do not wake the baby.", "tap"),
         ("giggle", "chuckle", "laugh", "roar"): ("The joke was so funny that the whole room began to ____ with laughter.", "roar")}


def u_shades(U, P):
    R = U.R

    def m_most():
        l = R.choice(LAD4)
        o = R.sample(l[:3], 3)
        return item("These words are alike. Which word is the <b>strongest</b>?", l[3], o,
                    "From weakest to strongest: %s. <b>%s</b> is the strongest." % (" → ".join(l), l[3]))

    def m_least():
        l = R.choice(LAD4)
        o = R.sample(l[1:], 3)
        return item("These words are alike. Which word is the <b>weakest</b> (the least)?", l[0], o,
                    "From weakest to strongest: %s. <b>%s</b> is the weakest." % (" → ".join(l), l[0]))

    def m_order():
        l = R.choice(LAD4)
        good = ", ".join(l)
        perms = set()
        while len(perms) < 3:
            p = l[:]
            R.shuffle(p)
            if p != l:
                perms.add(", ".join(p))
        return item("Which list goes from <b>weakest</b> to <b>strongest</b>?", good, sorted(perms),
                    "Each word is a little stronger than the one before: <b>%s</b>." % " → ".join(l))

    def m_between():
        l = R.choice(LAD4)
        i = R.randint(1, 2)
        lo, hi = l[i - 1], l[i + 1]
        other = R.choice([x for x in LAD4 if x != l])
        wrong = [x for x in l if x not in (lo, hi, l[i])] + R.sample(other, 2)
        return item("Which word fits <b>between</b> <i>%s</i> and <i>%s</i>?" % (lo, hi), l[i], wrong[:3],
                    "%s → <b>%s</b> → %s." % (lo, l[i], hi))

    def m_fit():
        k = R.choice(sorted(SH_FR))
        s_, a = SH_FR[k]
        if "____ed" in s_:
            return item("Which word fits best?<br>%s" % q(s_.replace("____ed", "____")), "sprinted", ["walked", "jogged", "strolled"],
                        "He ran as fast as he could, so he <b>sprinted</b>.")
        return item("Which word fits best?<br>%s" % q(s_), a, [x for x in k if x != a], "The clues in the sentence show that <b>%s</b> is the best word." % a)

    sets = U.sets([
        ("The strongest word", [(m_most, 20)]),
        ("The weakest word", [(m_least, 20)]),
        ("Put the words in order", [(m_order, 20)]),
        ("Which word is in between?", [(m_between, 20)]),
        ("Choose the best word", [(m_fit, 16), (m_most, 4)]),
    ])
    body = lesson(
        "<p>Some words mean almost the same thing, but one is <b>stronger</b>. These are <b>shades of meaning</b>.</p>"
        "<ul><li>tiny → small → big → huge</li><li>whisper → talk → shout → scream</li><li>toss → throw → fling → hurl</li></ul>"
        "<p>Pick the word that fits best. You <i>toss</i> a ball to a baby, but you <i>hurl</i> it as hard as you can.</p>",
        [("Which is stronger: cold or freezing?", ["Freezing is very, very cold."], "freezing"),
         ("The mouse took a tiny ____ of cheese. (nibble / gobble)", ["Tiny means small.", "A small bite is a nibble."], "nibble")],
        ["Thinking words that are alike mean exactly the same.", "Picking a strong word when the sentence says gently, a little or tiny."])
    faq = [("What are shades of meaning?", "Small differences between words that mean almost the same thing, like warm, hot and scorching."),
           ("Why do shades of meaning matter?", "They help you choose the best word, so your writing says exactly what you mean."),
           ("How can I put words in order?", "Ask which word is a little, which is more, and which is the most.")]
    return dict(code="L.2.5b", std="Distinguish shades of meaning among closely related verbs (e.g., toss, throw, hurl) and closely related adjectives (e.g., thin, slender, skinny, scrawny).",
                title="Shades of Meaning", short="Shades of meaning",
                meta="Free Grade 2 shades of meaning worksheets: toss, throw, hurl; tiny, small, huge. Order words from weakest to strongest. 100 questions with answers (Common Core L.2.5b).",
                kb="toss → throw → hurl", ks="Words that are alike can be weak or strong. Choose the one that fits best.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ main topic (RI.2.2)
# (title, main topic sentence, [details])
TOP2 = [
    ("Busy Bees", "Bees work hard for their hive.", ["Bees fly from flower to flower.", "They carry pollen on their legs.", "Bees make honey in the hive.", "Some bees guard the door of the hive.", "Bees build wax cells to store honey."]),
    ("How Frogs Grow", "A frog changes as it grows.", ["A frog starts as a tiny egg.", "The egg hatches into a tadpole.", "The tadpole grows back legs.", "Later it grows front legs.", "Its tail gets shorter until it is gone."]),
    ("Staying Healthy", "There are many ways to stay healthy.", ["Eat fruits and vegetables.", "Drink plenty of water.", "Get lots of sleep at night.", "Play outside and move your body.", "Wash your hands before you eat."]),
    ("Fire Safety", "There are rules to stay safe from fire.", ["Never play with matches.", "Know two ways out of your home.", "Stay low if there is smoke.", "Stop, drop and roll if your clothes catch fire.", "Check the smoke alarm with a grown-up."]),
    ("Penguins", "Penguins are birds that cannot fly.", ["Penguins use their wings like flippers.", "They are very good swimmers.", "They slide on their bellies over the ice.", "Penguins waddle when they walk.", "Their feathers keep them warm and dry."]),
    ("Our Moon", "The moon is Earth’s closest neighbor in space.", ["The moon goes around Earth.", "The moon has no air to breathe.", "Its light comes from the sun.", "There are big holes called craters on the moon.", "People have walked on the moon."]),
    ("Seeds on the Move", "Seeds travel in many ways.", ["Some seeds float on the wind.", "Some seeds stick to animal fur.", "Birds eat berries and drop the seeds.", "Some seeds float on water.", "Squirrels bury nuts and forget them."]),
    ("Kinds of Weather", "Weather can change from day to day.", ["Some days are sunny and warm.", "Some days are rainy and gray.", "In winter it may snow.", "Windy days are good for kites.", "Storms can bring thunder and lightning."]),
    ("Dogs Who Help", "Some dogs have jobs helping people.", ["Some dogs guide people who cannot see.", "Some dogs help find lost hikers.", "Some dogs help farmers move sheep.", "Some dogs visit sick children in the hospital.", "Some dogs sniff out danger at airports."]),
    ("Life on a Farm", "Farmers have a lot of work to do.", ["Farmers feed the animals every morning.", "They plant seeds in the spring.", "They pick crops in the fall.", "They milk the cows each day.", "They fix fences and barns."]),
    ("Our Five Senses", "We learn about the world with our five senses.", ["We see with our eyes.", "We hear with our ears.", "We smell with our nose.", "We taste with our tongue.", "We feel with our skin."]),
    ("Trees Help Us", "Trees help people and animals.", ["Trees give us shade on hot days.", "Birds build nests in trees.", "Trees give us fruit to eat.", "Wood from trees is used to build houses.", "Trees make the air cleaner."]),
    ("Getting to School", "Children get to school in many ways.", ["Some children ride a yellow bus.", "Some children walk with a grown-up.", "Some children ride bikes.", "Some children go by car.", "In some places, children ride a boat to school."]),
    ("The Water Cycle", "Water moves around and around on Earth.", ["The sun warms water in lakes and seas.", "The water goes up into the air.", "It forms clouds in the sky.", "The water falls back down as rain or snow.", "The rain flows back into rivers and lakes."]),
    ("Octopuses", "An octopus is an amazing sea animal.", ["An octopus has eight arms.", "It can change color to hide.", "It can squeeze into tiny spaces.", "It squirts ink to escape.", "Each arm has many suckers."]),
    ("Libraries", "A library is a great place to visit.", ["You can borrow books for free.", "Librarians help you find books.", "Some libraries have story time.", "You can use computers there.", "Libraries have quiet places to read."]),
]


def u_main_topic(U, P):
    R = U.R

    def para(t, k=3):
        return R.sample(t[2], k)

    def m_topic():
        t = R.choice(TOP2)
        ds = para(t)
        o = R.sample([x for x in TOP2 if x != t], 2)
        return item("Read the paragraph. What is it <b>mostly</b> about?<br>" + PAS % " ".join(ds), t[1], [R.choice(ds)] + [x[1] for x in o],
                    "Every sentence tells about one main topic: %s The other choices are one detail or a different topic." % t[1])

    def m_title():
        t = R.choice(TOP2)
        ds = para(t, 4)
        return item("Which is the best title for this paragraph?<br>" + PAS % " ".join(ds), t[0], [x[0] for x in R.sample([x for x in TOP2 if x != t], 3)],
                    "The paragraph is about this: %s So <b>%s</b> is the best title." % (t[1], t[0]))

    def m_detail():
        t = R.choice(TOP2)
        d = R.choice(t[2])
        return item("Which sentence tells more about this main topic?<br>%s" % q(t[1]), d, [R.choice(x[2]) for x in R.sample([x for x in TOP2 if x != t], 3)],
                    "<i>%s</i> is a detail about the main topic." % d)

    def m_odd():
        t = R.choice(TOP2)
        o = R.choice([x for x in TOP2 if x != t])
        intr = R.choice(o[2])
        ds = para(t)
        allp = ds[:]
        allp.insert(R.randint(0, 3), intr)
        return item("Which sentence does <b>not</b> belong?<br>" + PAS % (t[1] + " " + " ".join(allp)), intr, ds,
                    "The paragraph is about this topic: %s <i>%s</i> is about something else." % (t[1], intr))

    def m_two():
        a, b = R.sample(TOP2, 2)
        c = R.choice([x for x in TOP2 if x not in (a, b)])
        good = "Paragraph 1: %s. Paragraph 2: %s." % (a[0], b[0])
        wrong = ["Paragraph 1: %s. Paragraph 2: %s." % (b[0], a[0]), "Both paragraphs: %s." % c[0],
                 "Paragraph 1: %s. Paragraph 2: %s." % (a[0], c[0])]
        txt = PAS % ("<b>1.</b> " + " ".join(para(a)) + "<br><b>2.</b> " + " ".join(para(b)))
        return item("Read the two paragraphs. What is each one about?<br>" + txt, good, wrong,
                    "Find the topic of <b>each</b> paragraph. Paragraph 1: %s Paragraph 2: %s" % (a[1], b[1]))

    sets = U.sets([
        ("What is it mostly about?", [(m_topic, 20)]),
        ("Details that tell more", [(m_detail, 20)]),
        ("Best title", [(m_title, 20)]),
        ("Which sentence does not belong?", [(m_odd, 20)]),
        ("Two paragraphs", [(m_two, 12), (m_topic, 8)]),
    ])
    body = lesson(
        "<p>The <b>main topic</b> is what a text is mostly about. <b>Details</b> tell more about the main topic.</p>"
        "<p>Ask: <i>What do all the sentences tell about?</i></p>"
        "<p>When a text has more than one paragraph, each paragraph has its own focus. Read them one at a time.</p>",
        [("Penguins use their wings like flippers. They are very good swimmers. Penguins waddle when they walk.",
          ["All sentences are about penguins.", "They tell what penguins can and cannot do."], "Penguins are birds that cannot fly."),
         ("Which detail fits a text about fire safety? Never play with matches. / Bees make honey.", ["Matches are about fire."], "Never play with matches.")],
        ["Picking one detail as the main topic.", "Picking a topic that is too big or about something else."])
    faq = [("What is a main topic?", "It is what a text is mostly about, in a few words or one sentence."),
           ("What is a key detail?", "A fact that tells more about the main topic."),
           ("How do I find the main topic?", "Read all the sentences and ask what they have in common. The title can help too.")]
    return dict(code="RI.2.2", std="Identify the main topic of a multiparagraph text as well as the focus of specific paragraphs within the text.",
                title="Main Topic and Details", short="Main topic",
                meta="Free Grade 2 main topic worksheets: read short nonfiction paragraphs and find the main topic, key details and the best title. 100 questions with answers (Common Core RI.2.2).",
                kb="What is it mostly about?", ks="The main topic is the big idea. Details tell more about it.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ fables and lessons (RL.2.2)
# (title, character, text, lesson, problem question, answer, [wrong])
FAB = [
    ("The Hasty Hare", "Hare", "Hare and Snail had a race. Hare ran far ahead and took a nap under a tree. Snail kept going, slow and steady. When Hare woke up, Snail was at the finish line.",
     "Slow and steady work can win.", "Why did Hare lose the race?", "He took a nap.", ["He fell down.", "He got lost.", "He was too small."]),
    ("The Greedy Dog", "Dog", "Dog had a big bone. He saw his reflection in a pond and thought it was another dog with a bigger bone. He barked to grab it, and his own bone fell into the water.",
     "Be happy with what you have.", "What happened to Dog’s bone?", "It fell into the water.", ["A cat took it.", "He buried it.", "He ate it."]),
    ("Mouse Helps Lion", "Lion", "Lion let a little mouse go free. Later Lion was caught in a net. Mouse chewed the ropes and set Lion free.",
     "Even small friends can help in big ways.", "How did Mouse help Lion?", "Mouse chewed the net.", ["Mouse roared loudly.", "Mouse called the hunters.", "Mouse brought food."]),
    ("The Thirsty Crow", "Crow", "Crow found a jar with a little water at the bottom. Her beak could not reach it. She dropped pebbles into the jar one by one until the water rose to the top.",
     "Thinking hard can solve a problem.", "How did Crow get the water?", "She dropped pebbles in the jar.", ["She broke the jar.", "She tipped the jar over.", "She waited for rain."]),
    ("Ant and Grasshopper", "Grasshopper", "All summer Ant stored food while Grasshopper played. When winter came, Grasshopper was cold and hungry. Ant had plenty to eat.",
     "Get ready now for what you will need later.", "Why was Grasshopper hungry in winter?", "He played all summer and saved no food.", ["Ant ate his food.", "He was sick.", "Winter was too short."]),
    ("The Boy Who Cried Wolf", "the boy", "A boy watching sheep shouted, “Wolf!” as a joke. The people came running, but there was no wolf. When a real wolf came, he shouted again, and no one came.",
     "If you tell lies, people will not believe you.", "Why did no one come the last time?", "They thought he was joking again.", ["They were asleep.", "They did not hear him.", "They were afraid of wolves."]),
    ("Two Goats on a Bridge", "the goats", "Two goats met on a narrow bridge. Neither would step back, so they pushed and pushed. Both fell into the river.",
     "It is better to work things out than to fight.", "What happened to the goats?", "They both fell into the river.", ["They crossed the bridge.", "They became friends.", "They went home."]),
    ("Fox and the Grapes", "Fox", "Fox saw grapes high on a vine. He jumped and jumped but could not reach them. He walked away saying, “They are probably sour anyway.”",
     "Do not pretend you did not want something you could not get.", "Why did Fox say the grapes were sour?", "He could not reach them.", ["He tasted them.", "A bird told him.", "They were green."]),
    ("The North Wind and the Sun", "the North Wind", "The North Wind and the Sun tried to get a man’s coat off. The wind blew hard, but the man held his coat tight. The Sun shone warmly, and the man took off his coat.",
     "Being gentle can work better than being rough.", "Who got the coat off?", "The Sun.", ["The North Wind.", "The man’s friend.", "No one."]),
    ("The Lost Mitten", "Rosa", "Rosa lost one red mitten at the park. Sam found it and walked across the whole park to give it back. Rosa thanked him with a big hug.",
     "Being honest and kind makes others happy.", "What did Sam do with the mitten?", "He gave it back to Rosa.", ["He kept it.", "He threw it away.", "He gave it to his dog."]),
    ("The Proud Peacock", "Peacock", "Peacock bragged about his pretty feathers and laughed at Crane’s gray ones. Then Crane flew high into the sky. Peacock could not follow.",
     "Do not make fun of others; everyone has gifts.", "What could Crane do that Peacock could not?", "Fly high in the sky.", ["Sing a song.", "Swim fast.", "Grow colorful feathers."]),
    ("Turtle Shares", "Turtle", "Turtle had a big basket of berries. Her friends were hungry, so she shared with each of them. Later, when Turtle was hungry, her friends shared with her.",
     "When you share, others will share with you.", "What did Turtle’s friends do later?", "They shared with Turtle.", ["They took her basket.", "They ran away.", "They laughed at her."]),
    ("The Tall Tower", "Max", "Max wanted to build the tallest block tower. It fell down three times. Each time he tried again, and the fourth tower reached the ceiling.",
     "Keep trying, and do not give up.", "How many times did the tower fall?", "Three times.", ["One time.", "Two times.", "It never fell."]),
    ("The Rushing Bunny", "Bunny", "Bunny hurried to finish her picture so she could go play. She did not look closely, and she painted the sky green. She had to start all over again.",
     "Take your time and do your best work.", "Why did Bunny start over?", "She rushed and made a mistake.", ["She ran out of paint.", "Her friend tore it.", "It rained on it."]),
    ("Kitten’s New Friend", "Kitten", "Kitten did not want to play with the new puppy because he looked different. One day the puppy chased away a big dog for her. They became best friends.",
     "Do not judge others by how they look.", "Why did Kitten not want to play at first?", "The puppy looked different.", ["The puppy was mean.", "She was sick.", "The puppy was asleep."]),
    ("The Noisy Frogs", "the frogs", "The frogs croaked so loudly all night that the owls could not sleep. The owls asked nicely, and the frogs agreed to sing more softly.",
     "Think about how your actions affect others.", "What did the owls do?", "They asked the frogs nicely to be quieter.", ["They ate the frogs.", "They moved away.", "They croaked too."]),
    ("Squirrel’s Promise", "Squirrel", "Squirrel promised to help Bird fix her nest. Then he wanted to play instead. He remembered his promise and helped Bird first.",
     "Keep your promises.", "What did Squirrel do in the end?", "He helped Bird fix her nest.", ["He played all day.", "He broke the nest.", "He forgot about Bird."]),
    ("The Little Seed", "the farmer", "A farmer planted a seed and watered it every day. Nothing happened for many days. At last, a green sprout popped up and grew into a tall plant.",
     "Good things can take time; be patient.", "What did the farmer do every day?", "He watered the seed.", ["He dug it up.", "He planted new seeds.", "He forgot it."]),
    ("Elephant Says Sorry", "Elephant", "Elephant stepped on Monkey’s sand castle by accident. Monkey was sad. Elephant said sorry and helped build a new castle.",
     "When you make a mistake, say sorry and help fix it.", "How did Elephant fix the problem?", "He said sorry and helped build a new castle.", ["He ran away.", "He laughed.", "He blamed Monkey."]),
    ("The Team Pull", "the ants", "A big leaf fell on the ants’ path. One ant could not move it. All the ants pulled together, and the leaf slid away.",
     "Working together makes hard jobs easier.", "How did the ants move the leaf?", "They all pulled together.", ["One ant pushed it.", "The wind blew it.", "They went around it."]),
]
LESSONS = [f[3] for f in FAB]


def u_fables(U, P):
    R = U.R

    def m_lesson():
        f = R.choice(FAB)
        return item("Read the fable. What is the lesson?<br>%s" % (PAS % ("<b>%s</b><br>%s" % (f[0], f[2]))), f[3],
                    R.sample([x for x in LESSONS if x != f[3]], 3), "The ending shows what the characters learned: <b>%s</b>" % f[3])

    def m_problem():
        f = R.choice(FAB)
        return item("Read the story and answer.<br>%s<br>%s" % (PAS % f[2], f[4]), f[5], f[6], "The story says so: %s" % f[5])

    def m_learn():
        f = R.choice(FAB)
        who = f[1]
        return item("Read the story. What could <b>%s</b> learn?<br>%s" % (who, PAS % f[2]), f[3], R.sample([x for x in LESSONS if x != f[3]], 3),
                    "Think about what happened to %s at the end. The lesson is: %s" % (f[1], f[3]))

    def m_title():
        f = R.choice(FAB)
        return item("Which fable teaches this lesson?<br>%s" % q(f[3]), f[0], [x[0] for x in R.sample([x for x in FAB if x != f], 3)],
                    "In <b>%s</b>, %s" % (f[0], f[2].split(". ")[-1].rstrip(".") + "."))

    def m_message():
        f = R.choice(FAB)
        wrong = ["The story is about %s." % f[1].replace("the ", "") if not f[1].startswith("the") else "The story is about %s." % f[1],
                 R.choice([x for x in LESSONS if x != f[3]]), f[6][0]]
        wrong[0] = "%s is a character." % cap(f[1])
        return item("Which sentence tells the <b>central message</b> of the story?<br>%s" % PAS % f[2], f[3], wrong,
                    "The central message is the big lesson, not a single event or a fact about a character.")

    sets = U.sets([
        ("What happened?", [(m_problem, 20)]),
        ("What is the lesson?", [(m_lesson, 20)]),
        ("What did the character learn?", [(m_learn, 20)]),
        ("Match the lesson", [(m_title, 20)]),
        ("The central message", [(m_message, 20)]),
    ])
    body = lesson(
        "<p>A <b>fable</b> is a short story, often with animals, that teaches a lesson. The lesson is also called the <b>moral</b> or <b>central message</b>.</p>"
        "<p>To find the lesson:</p><ul><li>What was the problem?</li><li>What did the character do?</li><li>What happened at the end?</li>"
        "<li>What can <b>you</b> learn from it?</li></ul>",
        [("Hare took a nap during the race, and slow Snail won.", ["Hare was too sure he would win.", "Snail kept going."], "Slow and steady work can win."),
         ("The ants all pulled the leaf together, and it moved.", ["One ant could not do it alone."], "Working together makes hard jobs easier.")],
        ["Telling what happened instead of the lesson.", "Picking a lesson that sounds nice but does not match the story."])
    faq = [("What is a fable?", "A short story that teaches a lesson. The characters are often animals that talk."),
           ("What is a central message?", "The big idea or lesson the author wants you to learn from the story."),
           ("How is a lesson different from a summary?", "A summary tells what happened. A lesson tells what we learn from it.")]
    return dict(code="RL.2.2", std="Recount stories, including fables and folktales from diverse cultures, and determine their central message, lesson, or moral.",
                title="Fables and Lessons", short="Fables and lessons",
                meta="Free Grade 2 fable worksheets: read short fables and find the lesson or central message. 100 questions with answers (Common Core RL.2.2).",
                kb="What lesson does the story teach?", ks="Look at the problem and the ending. Then ask: what can I learn?",
                body=body, faq=faq, sets=sets)


UNITS = [("compound-words", 10, u_compound_words), ("prefixes-and-root-words", 11, u_prefixes), ("context-clues", 12, u_context_clues),
         ("shades-of-meaning", 13, u_shades), ("main-topic", 14, u_main_topic), ("fables-and-lessons", 15, u_fables)]
