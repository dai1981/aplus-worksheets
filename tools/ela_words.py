# -*- coding: utf-8 -*-
"""Word banks for US ELA (written for this site). Used by the ela_g*.py unit files."""

# ------------------------------------------------------------ nouns
PL_S = ["dog", "cat", "book", "apple", "tree", "bird", "river", "pencil", "garden", "rock", "shell", "kite", "cloud", "plant",
        "flower", "train", "drum", "coat", "hat", "lamp", "frog", "boat", "desk", "map", "ship", "star", "rabbit", "farm",
        "rope", "bell", "tent", "nest", "card", "sock", "cup", "bike", "road", "window", "lake", "spoon"]
PL_ES = ["box", "bus", "dish", "brush", "peach", "fox", "glass", "lunch", "bench", "wish", "match", "beach", "dress", "inch",
         "class", "watch", "branch", "kiss", "patch", "sandwich", "wax", "bush", "church", "torch"]
PL_IES = ["baby", "berry", "city", "puppy", "story", "pony", "family", "party", "cherry", "bunny", "library", "lily", "fly",
          "daisy", "body", "penny", "country", "lady", "butterfly", "spy"]
PL_YS = ["toy", "day", "key", "boy", "monkey", "tray", "donkey", "turkey", "valley", "chimney", "jockey", "ray"]
PL_VES = [("leaf", "leaves"), ("wolf", "wolves"), ("knife", "knives"), ("half", "halves"), ("calf", "calves"),
          ("shelf", "shelves"), ("loaf", "loaves"), ("scarf", "scarves"), ("life", "lives"), ("elf", "elves"), ("thief", "thieves")]
PL_IRR = [("child", "children"), ("man", "men"), ("woman", "women"), ("foot", "feet"), ("tooth", "teeth"), ("mouse", "mice"),
          ("goose", "geese"), ("person", "people"), ("ox", "oxen"), ("cactus", "cacti")]
PL_SAME = ["sheep", "deer", "fish", "moose", "trout", "bison", "salmon", "shrimp", "aircraft", "species"]
PL_OES = [("tomato", "tomatoes"), ("potato", "potatoes"), ("hero", "heroes"), ("echo", "echoes"), ("volcano", "volcanoes"),
          ("mosquito", "mosquitoes")]
PL_OS = [("piano", "pianos"), ("photo", "photos"), ("zoo", "zoos"), ("radio", "radios"), ("kangaroo", "kangaroos"),
         ("video", "videos"), ("igloo", "igloos"), ("taco", "tacos")]


def plural(w):
    for a, b in PL_VES + PL_IRR + PL_OES + PL_OS:
        if w == a:
            return b
    if w in PL_SAME:
        return w
    if w in PL_IES:
        return w[:-1] + "ies"
    if w in PL_ES:
        return w + "es"
    return w + "s"


def wrong_plurals(w):
    """Three plausible wrong plurals (common mistakes): a wrong ending, an apostrophe, or the singular."""
    p = plural(w)
    irr = dict(PL_IRR)
    if w in irr:
        out = [w + "s", p + "s", w + "es"]
    elif w in PL_SAME:
        out = [w + "s", w + "es", w + "'s"]
    elif w in PL_IES:
        out = [w + "s", w + "es", w + "'s"]
    elif w in PL_YS:
        out = [w[:-1] + "ies", w + "es", w + "'s"]
    elif w in PL_ES:
        out = [w + "s", w + "'s", w]
    elif w in dict(PL_VES):
        out = [w + "s", w + "'s", w]
    elif w in dict(PL_OES):
        out = [w + "s", w + "'s", w]
    elif w in dict(PL_OS):
        out = [w + "es", w + "'s", w]
    else:
        out = [w + "es" if not w.endswith("e") else w + "'s", w + "'s", w]
        if w.endswith("e"):
            out = [w + "'s", w, w[:-1] + "ies"]
    return [x for x in dict.fromkeys(out) if x != p][:3]


ABSTRACT = ["love", "joy", "fear", "courage", "honesty", "kindness", "friendship", "freedom", "bravery", "anger", "hope", "pride",
            "patience", "sadness", "happiness", "curiosity", "childhood", "knowledge", "peace", "trust", "idea", "dream",
            "luck", "beauty", "wisdom", "loyalty", "comfort", "surprise", "excitement", "worry", "safety", "strength", "truth",
            "fairness", "respect", "memory", "skill", "talent", "loneliness", "confidence"]
CONCRETE = ["table", "puppy", "sandwich", "river", "pencil", "jacket", "mountain", "teacher", "bicycle", "window", "apple",
            "backpack", "sister", "ocean", "kitten", "drum", "baseball", "garden", "bridge", "shoe", "farmer", "tree",
            "cookie", "bucket", "library", "helmet", "blanket", "tiger", "doctor", "candle", "car", "flower"]
ADJ_TO_ABS = [("kind", "kindness"), ("brave", "bravery"), ("free", "freedom"), ("happy", "happiness"), ("honest", "honesty"),
              ("patient", "patience"), ("wise", "wisdom"), ("proud", "pride"), ("angry", "anger"), ("sad", "sadness"),
              ("curious", "curiosity"), ("strong", "strength"), ("true", "truth"), ("loyal", "loyalty"),
              ("beautiful", "beauty"), ("calm", "calmness"), ("safe", "safety"), ("dark", "darkness"), ("lonely", "loneliness"),
              ("confident", "confidence"), ("excited", "excitement"), ("fair", "fairness"), ("silent", "silence"),
              ("weak", "weakness"), ("polite", "politeness")]
NOUN_TO_ABS = [("friend", "friendship"), ("child", "childhood"), ("neighbor", "neighborhood"), ("hero", "heroism"),
               ("leader", "leadership"), ("member", "membership"), ("king", "kingdom"), ("parent", "parenthood")]

# ------------------------------------------------------------ verbs
IRR_VERBS = [("run", "ran"), ("swim", "swam"), ("sing", "sang"), ("ring", "rang"), ("drink", "drank"), ("eat", "ate"),
             ("see", "saw"), ("go", "went"), ("come", "came"), ("give", "gave"), ("take", "took"), ("write", "wrote"),
             ("ride", "rode"), ("drive", "drove"), ("break", "broke"), ("speak", "spoke"), ("wake", "woke"),
             ("freeze", "froze"), ("choose", "chose"), ("fly", "flew"), ("grow", "grew"), ("throw", "threw"),
             ("know", "knew"), ("draw", "drew"), ("blow", "blew"), ("catch", "caught"), ("teach", "taught"),
             ("buy", "bought"), ("bring", "brought"), ("think", "thought"), ("sleep", "slept"), ("keep", "kept"),
             ("feel", "felt"), ("leave", "left"), ("sweep", "swept"), ("find", "found"), ("tell", "told"), ("sell", "sold"),
             ("hold", "held"), ("stand", "stood"), ("sit", "sat"), ("make", "made"), ("say", "said"), ("pay", "paid"),
             ("meet", "met"), ("hide", "hid"), ("fall", "fell"), ("forget", "forgot"), ("begin", "began"), ("dig", "dug"),
             ("win", "won"), ("shake", "shook"), ("wear", "wore"), ("tear", "tore"), ("spin", "spun"), ("swing", "swung"),
             ("build", "built"), ("spend", "spent"), ("send", "sent"), ("lose", "lost"), ("bite", "bit"), ("hang", "hung"),
             ("get", "got"), ("lend", "lent"), ("bend", "bent"), ("sting", "stung")]
IRR = dict(IRR_VERBS)
DOUBLE = ["hop", "clap", "skip", "stop", "drop", "plan", "hug", "grab", "trip", "shop", "chat", "jog", "nod", "rub", "tap",
          "step", "wag", "zip", "pat", "slip"]
DROP_E = ["bake", "smile", "dance", "skate", "hike", "share", "close", "race", "wave", "save", "bounce", "chase", "slide",
          "rake", "skate", "hope", "invite", "tape", "trade", "score"]
Y_IED = ["carry", "cry", "try", "hurry", "worry", "study", "copy", "dry", "fry", "bury", "marry", "empty", "reply", "spy"]
REG = ["jump", "play", "walk", "laugh", "clean", "help", "paint", "plant", "wash", "cook", "climb", "open", "kick", "pull",
       "push", "fix", "rest", "look", "call", "start", "finish", "watch", "listen", "visit", "pick", "fill", "melt", "spill",
       "count", "kick", "march", "wish", "spray", "stay", "enjoy", "obey", "float", "rain", "snow", "shout"]


def past(v):
    if v in IRR:
        return IRR[v]
    if v in DOUBLE:
        return v + v[-1] + "ed"
    if v.endswith("e"):
        return v + "d"
    if v in Y_IED:
        return v[:-1] + "ied"
    return v + "ed"


def ing(v):
    if v in DOUBLE or v in ("run", "swim", "sit", "dig", "win", "spin", "get", "begin", "forget"):
        return v + v[-1] + "ing"
    if v.endswith("ie"):
        return v[:-2] + "ying"
    if v.endswith("e") and v not in ("see", "flee", "free", "agree"):
        return v[:-1] + "ing"
    return v + "ing"


def third(v):
    if v == "have":
        return "has"
    if v in ("go", "do"):
        return v + "es"
    if v.endswith(("s", "sh", "ch", "x", "z")):
        return v + "es"
    if v.endswith("y") and v[-2] not in "aeiou":
        return v[:-1] + "ies"
    return v + "s"


# activity frames: (verb, the rest of the sentence after the verb). All verbs are regular or in IRR.
ACTS = [("bake", "cookies for the school fair"), ("paint", "a picture of the ocean"), ("plant", "tomatoes in the garden"),
        ("walk", "the dog around the block"), ("clean", "the kitchen after dinner"), ("visit", "our grandparents"),
        ("play", "soccer at the park"), ("wash", "the car in the driveway"), ("read", "a book about sharks"),
        ("ride", "a bike to the library"), ("swim", "in the lake"), ("sing", "a song at the concert"),
        ("write", "a letter to a friend"), ("draw", "a map of the town"), ("build", "a fort out of blankets"),
        ("feed", "the ducks at the pond"), ("catch", "the bus to school"), ("buy", "apples at the market"),
        ("climb", "the tall oak tree"), ("help", "a neighbor carry groceries"), ("fix", "the flat tire"),
        ("watch", "the fireworks"), ("make", "pancakes for breakfast"), ("fly", "a kite at the beach"),
        ("throw", "the ball to the dog"), ("pick", "strawberries at the farm"), ("cook", "soup for the family"),
        ("sweep", "the porch"), ("carry", "the heavy box"), ("study", "spelling words"), ("hike", "up the trail"),
        ("dance", "in the living room"), ("skate", "on the frozen pond"), ("teach", "the puppy a new trick"),
        ("bring", "snacks to the picnic"), ("sell", "lemonade on the corner"), ("find", "a shell on the beach"),
        ("tell", "a funny story"), ("grow", "sunflowers in the yard"), ("practice", "the piano"),
        ("rake", "the leaves in the yard"), ("pack", "a lunch for the trip"), ("count", "the coins in the jar"),
        ("open", "the presents"), ("drink", "a glass of milk"), ("eat", "a slice of pizza"), ("send", "a postcard to Grandma"),
        ("hang", "a picture on the wall"), ("win", "a ribbon at the fair"), ("dig", "a hole for the new tree")]
ONCE = {"watch", "open", "win", "fix", "dig", "hang", "send", "build", "find"}
IRR["feed"] = "fed"
IRR["read"] = "read"
PAST_TIME = ["Yesterday", "Last week", "Last summer", "Two days ago", "Last night", "On Saturday morning", "Last year"]
NOW_TIME = ["Every day", "Every Saturday", "Each morning", "Every summer", "Most evenings", "On Sundays"]
FUT_TIME = ["Tomorrow", "Next week", "Next summer", "Later today", "Next Saturday", "Tomorrow morning"]

# ------------------------------------------------------------ adjectives
ADJ_ER = ["tall", "small", "fast", "slow", "long", "short", "cold", "warm", "loud", "quiet", "soft", "hard", "dark", "bright",
          "old", "young", "deep", "high", "smart", "kind", "clean", "fresh", "sweet", "strong", "neat", "light", "rich", "thick"]
ADJ_DBL = ["big", "hot", "thin", "sad", "wet", "fat", "flat", "fit", "dim", "mad"]
ADJ_E = ["large", "nice", "wide", "brave", "cute", "safe", "close", "wise", "pale", "rare", "ripe", "strange", "fine", "loose"]
ADJ_Y = ["happy", "funny", "busy", "easy", "heavy", "noisy", "tiny", "early", "pretty", "sunny", "silly", "lucky", "messy",
         "windy", "dirty", "sleepy", "hungry", "angry", "scary", "lazy", "crazy", "muddy", "rainy", "tasty", "shiny", "fluffy", "wobbly", "tidy"]
ADJ_MORE = ["beautiful", "careful", "colorful", "delicious", "exciting", "important", "dangerous", "interesting", "comfortable",
            "famous", "helpful", "difficult", "expensive", "popular", "wonderful", "powerful", "peaceful", "surprising",
            "patient", "graceful", "cheerful", "honest", "playful"]
ADJ_IRR = {"good": ("better", "best"), "bad": ("worse", "worst"), "far": ("farther", "farthest"), "little": ("less", "least"),
           "many": ("more", "most"), "much": ("more", "most")}


def comp(a):
    if a in ADJ_IRR:
        return ADJ_IRR[a]
    if a in ADJ_MORE:
        return ("more " + a, "most " + a)
    if a in ADJ_DBL:
        return (a + a[-1] + "er", a + a[-1] + "est")
    if a.endswith("e"):
        return (a + "r", a + "st")
    if a in ADJ_Y:
        return (a[:-1] + "ier", a[:-1] + "iest")
    return (a + "er", a + "est")


# real orderings (smallest -> largest) for comparison sentences
ORDERS = {
    "tall": ["mouse", "cat", "horse", "elephant", "giraffe"],
    "fast": ["snail", "turtle", "chicken", "horse", "cheetah"],
    "heavy": ["feather", "apple", "brick", "bicycle", "car", "elephant"],
    "big": ["ant", "mouse", "rabbit", "horse", "elephant", "whale"],
    "long": ["ladybug", "worm", "snake", "school bus", "train"],
    "hot": ["ice cube", "glass of water", "cup of tea", "campfire"],
}

# ------------------------------------------------------------ word parts
PREFIXES = {"un": "not", "re": "again", "dis": "not or the opposite of", "pre": "before", "mis": "wrongly", "non": "not",
            "over": "too much", "sub": "under", "in": "not"}
PREFIX_WORDS = [("un", "happy"), ("un", "lock"), ("un", "kind"), ("un", "safe"), ("un", "fair"), ("un", "tie"), ("un", "pack"),
                ("un", "able"), ("un", "even"), ("un", "wrap"), ("un", "clear"), ("un", "lucky"), ("un", "tidy"),
                ("re", "read"), ("re", "write"), ("re", "fill"), ("re", "build"), ("re", "paint"), ("re", "tell"),
                ("re", "heat"), ("re", "play"), ("re", "use"), ("re", "do"), ("re", "start"), ("re", "visit"), ("re", "pack"),
                ("dis", "agree"), ("dis", "like"), ("dis", "honest"), ("dis", "appear"), ("dis", "obey"), ("dis", "connect"),
                ("dis", "loyal"), ("dis", "trust"),
                ("pre", "heat"), ("pre", "view"), ("pre", "school"), ("pre", "pay"), ("pre", "test"), ("pre", "wash"),
                ("mis", "spell"), ("mis", "read"), ("mis", "place"), ("mis", "behave"), ("mis", "count"), ("mis", "lead"),
                ("non", "stop"), ("non", "fiction"), ("non", "sense"), ("over", "eat"), ("over", "sleep"), ("over", "cook"),
                ("sub", "marine"), ("sub", "way"), ("in", "correct"), ("in", "complete"), ("in", "visible")]
PREFIX_MEAN = {"unhappy": "not happy", "unlock": "to open a lock", "unkind": "not kind", "unsafe": "not safe",
               "unfair": "not fair", "untie": "to undo a knot", "unpack": "to take things out of a bag or box",
               "unable": "not able", "uneven": "not even", "unwrap": "to take the wrapping off", "unclear": "not clear",
               "unlucky": "not lucky", "untidy": "not tidy", "reread": "to read again", "rewrite": "to write again",
               "refill": "to fill again", "rebuild": "to build again", "repaint": "to paint again", "retell": "to tell again",
               "reheat": "to heat again", "replay": "to play again", "reuse": "to use again", "redo": "to do again",
               "restart": "to start again", "revisit": "to visit again", "repack": "to pack again",
               "disagree": "to not agree", "dislike": "to not like", "dishonest": "not honest",
               "disappear": "to go out of sight", "disobey": "to not obey", "disconnect": "to undo a connection",
               "disloyal": "not loyal", "distrust": "to not trust",
               "preheat": "to heat before", "preview": "to see before", "preschool": "school before kindergarten",
               "prepay": "to pay before", "pretest": "a test before", "prewash": "to wash before",
               "misspell": "to spell wrongly", "misread": "to read wrongly", "misplace": "to put in the wrong place",
               "misbehave": "to behave badly", "miscount": "to count wrongly", "mislead": "to lead in the wrong direction",
               "nonstop": "without stopping", "nonfiction": "writing that is not made up", "nonsense": "words that make no sense",
               "overeat": "to eat too much", "oversleep": "to sleep too long", "overcook": "to cook too long",
               "submarine": "a ship that travels under the sea", "subway": "a train that runs under the ground",
               "incorrect": "not correct", "incomplete": "not complete", "invisible": "not able to be seen"}
SUFFIXES = {"ful": "full of", "less": "without", "ly": "in a way that is", "able": "able to be", "er": "a person who",
            "ness": "the state of being", "y": "full of or covered with", "est": "the most", "or": "a person who"}
SUFFIX_WORDS = [("help", "ful"), ("care", "ful"), ("cheer", "ful"), ("hope", "ful"), ("color", "ful"), ("joy", "ful"),
                ("thank", "ful"), ("pain", "ful"), ("play", "ful"), ("fear", "less"), ("care", "less"), ("hope", "less"),
                ("home", "less"), ("help", "less"), ("pain", "less"), ("spot", "less"), ("end", "less"), ("harm", "less"),
                ("sleep", "less"), ("quick", "ly"), ("slow", "ly"), ("quiet", "ly"), ("loud", "ly"), ("brave", "ly"),
                ("soft", "ly"), ("kind", "ly"), ("wash", "able"), ("break", "able"), ("read", "able"), ("enjoy", "able"),
                ("teach", "er"), ("farm", "er"), ("paint", "er"), ("sing", "er"), ("play", "er"), ("bake", "er"),
                ("dark", "ness"), ("kind", "ness"), ("sad", "ness"), ("soft", "ness"), ("rain", "y"), ("dust", "y"),
                ("salt", "y"), ("cloud", "y"), ("act", "or"), ("sail", "or"), ("visit", "or")]
SUFFIX_MEAN = {"helpful": "full of help", "careful": "full of care", "cheerful": "full of cheer", "hopeful": "full of hope",
               "colorful": "full of color", "joyful": "full of joy", "thankful": "full of thanks", "painful": "full of pain",
               "playful": "full of play", "fearless": "without fear", "careless": "without care", "hopeless": "without hope",
               "homeless": "without a home", "helpless": "without help", "painless": "without pain",
               "spotless": "without a spot", "endless": "without an end", "harmless": "without harm",
               "sleepless": "without sleep", "quickly": "in a quick way", "slowly": "in a slow way",
               "quietly": "in a quiet way", "loudly": "in a loud way", "bravely": "in a brave way", "softly": "in a soft way",
               "kindly": "in a kind way", "washable": "able to be washed", "breakable": "able to be broken",
               "readable": "able to be read", "enjoyable": "able to be enjoyed", "teacher": "a person who teaches",
               "farmer": "a person who farms", "painter": "a person who paints", "singer": "a person who sings",
               "player": "a person who plays", "baker": "a person who bakes", "darkness": "the state of being dark",
               "kindness": "the state of being kind", "sadness": "the state of being sad",
               "softness": "the state of being soft", "rainy": "full of rain", "dusty": "covered with dust",
               "salty": "full of salt", "cloudy": "full of clouds", "actor": "a person who acts",
               "sailor": "a person who sails", "visitor": "a person who visits"}


def join_suffix(base, suf):
    w = SUFFIX_JOIN.get((base, suf))
    if w:
        return w
    return base + suf


SUFFIX_JOIN = {("bake", "er"): "baker", ("brave", "ly"): "bravely", ("break", "able"): "breakable"}

# ------------------------------------------------------------ figurative language
IDIOMS = [("It is raining cats and dogs.", "It is raining very hard."),
          ("I am so hungry I could eat a horse.", "I am very hungry."),
          ("That test was a piece of cake.", "That test was very easy."),
          ("Grandpa is feeling under the weather.", "Grandpa is feeling sick."),
          ("Hold your horses!", "Wait and be patient."),
          ("Mom has eyes in the back of her head.", "Mom notices everything."),
          ("Ella let the cat out of the bag.", "Ella told a secret."),
          ("Break a leg in the play tonight!", "Good luck in the play tonight!"),
          ("Ravi was on cloud nine after the game.", "Ravi was very happy after the game."),
          ("My little brother is a night owl.", "My little brother likes to stay up late."),
          ("Owen has a heart of gold.", "Owen is very kind."),
          ("Let's hit the books.", "Let's study."),
          ("Nora got cold feet before the race.", "Nora felt nervous before the race."),
          ("The new bike cost an arm and a leg.", "The new bike cost a lot of money."),
          ("We are all in the same boat.", "We all have the same problem."),
          ("Keep an eye on your sister.", "Watch your sister carefully."),
          ("Zoe is all ears.", "Zoe is listening carefully."),
          ("Time flies when you are having fun.", "Time seems to pass quickly when you are having fun."),
          ("That noise drives me up the wall.", "That noise makes me very annoyed."),
          ("Kai is as busy as a bee.", "Kai is very busy."),
          ("The classroom was a zoo.", "The classroom was very noisy and wild."),
          ("Ben spilled the beans about the party.", "Ben told the secret about the party."),
          ("Mia was feeling blue.", "Mia was feeling sad."),
          ("You hit the nail on the head.", "You said exactly the right thing."),
          ("Sam has a green thumb.", "Sam is good at growing plants."),
          ("I will give you a hand.", "I will help you."),
          ("The baby was as light as a feather.", "The baby did not weigh much."),
          ("Lily was as quiet as a mouse.", "Lily was very quiet."),
          ("My feet are killing me.", "My feet hurt a lot."),
          ("We were bored to tears.", "We were very bored."),
          ("Jack is pulling your leg.", "Jack is joking with you."),
          ("It was the last straw.", "It was the final problem that made someone give up."),
          ("Grace cracked up at the joke.", "Grace laughed hard at the joke."),
          ("The coach blew his top.", "The coach got very angry."),
          ("Let's call it a day.", "Let's stop working for today."),
          ("The car was as cold as ice.", "The car was very cold."),
          ("Chloe's room is a pigsty.", "Chloe's room is very messy."),
          ("Eli has butterflies in his stomach.", "Eli feels nervous."),
          ("The story made my blood run cold.", "The story made me very scared."),
          ("That idea is out of this world.", "That idea is amazing.")]
LITERAL = ["The cat sat on the warm windowsill.", "We ate pancakes for breakfast.", "The bus stopped at the corner.",
           "My sister plays the violin.", "The dog dug a hole in the yard.", "It rained for three hours today.",
           "Dad fixed the leaky faucet.", "The bird built a nest in the tree.", "Our class planted beans in cups.",
           "The baby fell asleep in the car.", "I put my shoes by the door.", "The river flows into the lake.",
           "We walked to the library after school.", "The puppy chewed on a bone.", "Grandma baked a cherry pie.",
           "The moon was full last night.", "Noah kicked the ball into the net.", "The snow melted in the sun.",
           "She wrote her name at the top of the page.", "The store opens at nine o'clock.",
           "A frog jumped into the pond.", "We packed sandwiches for the trip.", "The lights went out during the storm.",
           "My shoes got wet in the puddle.", "The teacher read us a story."]

# word ladders (weakest -> strongest)
LADDERS = [["glance", "look", "stare"], ["nibble", "eat", "gobble"], ["walk", "jog", "sprint"], ["warm", "hot", "scorching"],
           ["cool", "cold", "freezing"], ["like", "love", "adore"], ["small", "tiny", "microscopic"], ["big", "huge", "gigantic"],
           ["damp", "wet", "soaked"], ["smile", "laugh", "roar"], ["whisper", "talk", "shout"], ["sip", "drink", "gulp"],
           ["tap", "hit", "smash"], ["upset", "sad", "miserable"], ["annoyed", "angry", "furious"], ["nervous", "scared", "terrified"],
           ["glad", "happy", "thrilled"], ["tired", "sleepy", "exhausted"], ["drizzle", "rain", "downpour"],
           ["breeze", "wind", "gale"], ["good", "great", "fantastic"], ["bad", "awful", "horrible"],
           ["toss", "throw", "hurl"], ["stroll", "walk", "march"], ["chilly", "cold", "frigid"], ["pretty", "beautiful", "gorgeous"],
           ["full", "stuffed", "bursting"], ["hungry", "starving", "famished"]]
CERTAINTY = ["wondered", "suspected", "believed", "knew"]
