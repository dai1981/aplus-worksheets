# -*- coding: utf-8 -*-
"""
Vocabulary themes (English words). Translations come from the language pack: P.word(w).
Pictures: COLOUR (hex) and ICON (sci_kids / k_pics kinds) for young learners.
"""
import re
from sci_common import item

THEMES = {
    "colours": ["red", "blue", "green", "yellow", "orange", "purple", "pink", "brown", "black", "white", "grey"],
    "school": ["pen", "pencil", "rubber", "ruler", "book", "exercise book", "schoolbag", "pencil case", "desk", "chair", "board", "scissors",
               "glue", "sharpener", "classroom", "teacher", "timetable", "felt tip", "calculator", "dictionary"],
    "animals": ["dog", "cat", "horse", "cow", "pig", "sheep", "mouse", "rabbit", "bird", "fish", "duck", "frog", "lion", "tiger",
                "elephant", "monkey", "giraffe", "snake", "bear", "guinea pig", "hamster", "chicken", "bee", "butterfly", "squirrel", "owl"],
    "family": ["mother", "father", "sister", "brother", "grandmother", "grandfather", "aunt", "uncle", "cousin", "parents", "son",
               "daughter", "baby", "grandparents", "twins"],
    "body": ["head", "hair", "eye", "ear", "nose", "mouth", "tooth", "arm", "hand", "finger", "leg", "foot", "knee", "back",
             "stomach", "neck", "shoulder", "face", "toe"],
    "food": ["bread", "butter", "cheese", "milk", "water", "juice", "apple", "banana", "orange juice", "egg", "chicken", "potato", "carrot",
             "tomato", "rice", "cake", "chocolate", "ice cream", "sandwich", "soup", "tea", "sausage", "salad", "strawberry", "honey",
             "jam", "pasta", "biscuit", "pear", "grapes", "onion", "meat", "sweets"],
    "clothes": ["T-shirt", "jumper", "trousers", "jeans", "skirt", "dress", "shoes", "socks", "jacket", "coat", "hat", "cap", "scarf",
                "gloves", "boots", "shorts", "shirt", "pyjamas", "trainers", "swimsuit"],
    "weather": ["sunny", "rainy", "snowy", "windy", "cloudy", "foggy", "stormy", "hot", "cold", "warm", "rain", "snow", "wind",
                "cloud", "thunderstorm", "rainbow"],
    "seasons": ["spring", "summer", "autumn", "winter"],
    "house": ["kitchen", "bathroom", "bedroom", "living room", "garden", "hall", "stairs", "window", "door", "wall", "floor", "roof",
              "garage", "bed", "sofa", "table", "cupboard", "wardrobe", "shelf", "lamp", "fridge", "cooker", "shower", "bath", "armchair", "carpet"],
    "free_time": ["football", "tennis", "swimming", "riding", "reading", "dancing", "painting", "cycling", "skating", "chess", "guitar",
                  "piano", "drums", "basketball", "hockey", "volleyball", "judo", "climbing", "gymnastics", "skiing"],
    "town": ["station", "bus stop", "supermarket", "baker’s", "library", "museum", "hospital", "police station", "post office", "cinema",
             "park", "church", "swimming pool", "café", "bank", "sports centre", "shopping centre", "bridge", "street", "zoo", "town hall", "chemist’s"],
    "transport": ["car", "bus", "train", "bike", "plane", "ship", "underground", "taxi", "tram", "motorbike", "lorry", "boat", "helicopter", "scooter"],
    "jobs": ["teacher", "doctor", "nurse", "police officer", "firefighter", "vet", "farmer", "cook", "baker", "shop assistant", "pilot",
             "bus driver", "mechanic", "hairdresser", "waiter", "engineer", "artist", "journalist", "dentist", "lawyer"],
    "feelings": ["happy", "sad", "angry", "tired", "hungry", "thirsty", "bored", "excited", "scared", "nervous", "proud", "surprised", "worried", "lonely"],
    "subjects": ["maths", "English", "German", "art", "music", "PE", "history", "geography", "biology", "chemistry", "physics", "French", "RE", "drama", "computing"],
    "routine": ["get up", "get dressed", "have breakfast", "go to school", "have lunch", "do homework", "watch TV", "go to bed", "brush your teeth",
                "have a shower", "tidy your room", "feed the cat", "walk the dog", "make your bed", "have dinner"],
    "holidays": ["beach", "sea", "mountain", "river", "lake", "forest", "island", "tent", "suitcase", "passport", "ticket", "map", "hotel",
                 "campsite", "sightseeing", "souvenir", "sunglasses", "postcard"],
    "media": ["smartphone", "laptop", "screen", "keyboard", "app", "website", "password", "message", "download", "charger", "headphones",
              "social media", "selfie", "printer", "search engine", "battery"],
    "environment": ["pollution", "rubbish", "recycling", "climate change", "energy", "waste", "plastic", "solar power", "flood", "drought",
                    "environment", "protect", "wind farm", "greenhouse gas", "deforestation", "endangered species", "public transport", "renewable energy"],
    "health": ["headache", "a cold", "fever", "cough", "sore throat", "medicine", "dentist", "appointment", "injury", "stomach ache",
               "plaster", "chemist’s", "temperature", "toothache", "healthy", "ill"],
    "shopping": ["price", "cheap", "expensive", "receipt", "size", "try on", "change", "sale", "cash", "credit card", "customer",
                 "shop assistant", "changing room", "discount", "pay", "queue"],
    "verbs_basic": ["run", "jump", "swim", "sing", "dance", "read", "write", "draw", "eat", "drink", "sleep", "play", "listen", "speak",
                    "open", "close", "help", "buy", "climb", "ride"],
    "work": ["job application", "interview", "CV", "salary", "experience", "colleague", "boss", "employee", "part-time job", "full-time job",
             "skills", "career", "work experience", "training", "company", "office", "apply", "earn", "unemployed", "qualifications"],
    "society": ["government", "election", "vote", "law", "rights", "poverty", "equality", "democracy", "citizen", "volunteer", "charity",
                "community", "protest", "opinion", "discrimination", "tolerance", "freedom of speech", "politician"],
    "technology": ["invention", "research", "scientist", "artificial intelligence", "robot", "data", "privacy", "device", "experiment",
                   "discovery", "software", "network", "cyberbullying", "fake news", "online banking", "screen time", "virtual reality", "update"],
    "global": ["globalisation", "migration", "refugee", "immigrant", "asylum", "border", "citizenship", "human rights", "developing country",
               "inequality", "free trade", "multinational company", "cultural diversity", "identity", "integration", "prejudice", "minority",
               "emigrate", "native speaker", "heritage"],
    "economy": ["economy", "inflation", "unemployment", "tax", "income", "profit", "debt", "loan", "interest rate", "budget", "consumer",
                "supply and demand", "market", "investment", "shareholder", "recession", "wage", "economic growth", "industry", "bankruptcy"],
    "adjectives": ["big", "small", "old", "new", "young", "long", "short", "fast", "slow", "cheap", "expensive", "easy", "difficult",
                   "loud", "quiet", "clean", "dirty", "full", "empty", "heavy", "light", "strong", "weak", "friendly", "funny"],
}

COLOUR = {"red": "#e53935", "blue": "#1e66d0", "green": "#2e9d48", "yellow": "#f6d32d", "orange": "#f08a1c", "purple": "#8e44ad",
          "pink": "#f48fb1", "brown": "#8d5a32", "black": "#222222", "white": "#ffffff", "grey": "#9e9e9e"}
# words with a small picture (sci_kids.icon / k_pics)
ICON = {"dog": "dog", "cat": "cat", "bird": "bird", "fish": "fish", "duck": "duck", "frog": "frog", "rabbit": "rabbit", "bear": "bear",
        "bee": "bee", "butterfly": "butterfly", "squirrel": "squirrel", "apple": "apple", "egg": "egg", "hat": "hat", "coat": "coat",
        "socks": "sock", "sunny": "sun", "rainy": "rain", "snowy": "snow", "windy": "wind", "cloudy": "cloud", "stormy": "storm",
        "rainbow": "rainbow", "tree": "tree", "house": "house", "flower": "flower", "ball": "ball", "cup": "cup", "star": "star",
        "moon": "moon", "umbrella": "umbrella", "mountain": "mountain"}

ALL = set(w for ws in THEMES.values() for w in ws)
from wordfreq import zipf_frequency    # pip install wordfreq（誤りのつづりが本当の英単語にならないように）


def real_word(s):
    return any(zipf_frequency(x, "en") >= 1.5 for x in s.split(" "))


def misspell(R, w, n=6):
    """plausible wrong spellings that are not real words"""
    out = set()
    letters = list(w)
    for _ in range(80):
        k = R.randrange(7)
        s = w
        i = R.randrange(1, max(2, len(w) - 1))
        if k == 0 and len(w) > 3 and w[i].isalpha() and w[i - 1].isalpha():
            s = w[:i - 1] + w[i] + w[i - 1] + w[i + 1:]          # swap
        elif k == 1 and re.search(r"([bcdfglmnprst])\1", w):
            s = re.sub(r"([bcdfglmnprst])\1", r"\1", w, 1)        # drop double
        elif k == 2 and w[i] in "bcdfglmnprst" and i < len(w) - 1 and w[i + 1] in "aeiouy":
            s = w[:i] + w[i] + w[i:]                              # add double
        elif k == 3 and len(w) > 4 and w[i].isalpha():
            s = w[:i] + w[i + 1:]                                 # drop a letter
        elif k == 4:
            for a, b in (("ie", "ei"), ("ei", "ie"), ("ou", "oo"), ("th", "t"), ("sh", "sch"), ("c", "k"), ("y", "i"), ("ee", "ea"),
                         ("ea", "ee"), ("oo", "u"), ("ph", "f"), ("ck", "k"), ("w", "v"), ("er", "a"), ("ai", "ei"), ("ow", "au")):
                if a in w:
                    s = w.replace(a, b, 1)
                    break
        elif k == 5 and w.endswith("e") and len(w) > 3:
            s = w[:-1]
        elif k == 6:
            v = [j for j, ch in enumerate(w) if ch in "aeiou" and 0 < j]
            if v:
                j = R.choice(v)
                s = w[:j] + R.choice([x for x in "aeiou" if x != w[j]]) + w[j + 1:]
        if s != w and s.lower() not in ALL and (" " in s) == (" " in w) and not real_word(s):
            out.add(s)
        if len(out) >= n:
            break
    return sorted(out)


class Vocab:
    def __init__(self, R, P):
        self.R = R
        self.P = P

    def t(self, k, **kw):
        return self.P.t(k, **kw)

    def words(self, theme):
        return [w for w in THEMES[theme] if self.P.word(w)]

    def _mk(self, q, a, pool, e):
        R = self.R
        wr = [w for w in dict.fromkeys(pool) if w.lower() != a.lower()]
        R.shuffle(wr)
        if len(wr) < 3:
            return None
        return item(q, a, wr[:3], e)

    def de_en(self, theme):
        """L1 word → English"""
        R = self.R

        def f():
            ws = self.words(theme)
            w = R.choice(ws)
            tr = self.P.word(w)
            same = [x for x in ws if x != w and self.P.word(x) != tr]
            return self._mk(self.t("v_to_en", w=tr), w, same, self.t("v_means", w=w, tr=tr))
        return f

    def en_de(self, theme):
        R = self.R

        def f():
            ws = self.words(theme)
            w = R.choice(ws)
            tr = self.P.word(w)
            same = [self.P.word(x) for x in ws if x != w and self.P.word(x) != tr]
            return self._mk(self.t("v_to_l1", w=w), tr, same, self.t("v_means", w=w, tr=tr))
        return f

    def odd(self, themes):
        R = self.R

        def f():
            a, b = R.sample(themes, 2)
            three = R.sample(self.words(a), 3)
            one = R.choice([w for w in self.words(b) if w not in THEMES[a]])
            q = self.t("v_odd") + " " + ", ".join(sorted(three + [one], key=lambda x: R.random()))
            return item(q, one, three, self.t("v_odd_e", w=one, g=self.P.theme(b), g2=self.P.theme(a)))
        return f

    def group(self, themes):
        R = self.R

        def f():
            th = R.choice(themes)
            w = R.choice(self.words(th))
            others = [x for x in themes if x != th and w not in THEMES[x]]
            if len(others) < 3:
                others = [x for x in THEMES if x != th and w not in THEMES[x]]
            wr = [self.P.theme(x) for x in R.sample(others, 3)]
            return item(self.t("v_group", w=w), self.P.theme(th), wr, self.t("v_group_e", w=w, tr=self.P.word(w), g=self.P.theme(th)))
        return f

    def spell(self, theme):
        R = self.R

        def f():
            w = R.choice([x for x in self.words(theme) if len(x) >= 4 and " " not in x])
            bad = misspell(R, w)
            if len(bad) < 3:
                return None
            tr = self.P.word(w)
            return item(self.t("v_spell", tr=tr), w, R.sample(bad, 3), self.t("v_spell_e", w=w, tr=tr))
        return f

    def colour_pic(self):
        R = self.R
        from ws_common import svg_wrap

        def f():
            w = R.choice(list(COLOUR))
            col = COLOUR[w]
            n = R.choice(["ball", "star", "flower", "heart", "apple", "fish", "duck", "button"])
            import k_pics
            body = k_pics.obj(n, 60, 50, 34)
            body = re.sub(r"fill='#[0-9a-fA-F]{6}'", "fill='%s'" % col, body, 1)
            svg = svg_wrap(120, 100, body, self.t("v_pic_label"))
            q = "<div class='qfig'>%s</div>%s" % (svg, self.t("v_colour_q"))
            wr = [x for x in COLOUR if x != w]
            return self._mk(q, w, wr, self.t("v_means", w=w, tr=self.P.word(w)))
        return f

    ICON_GROUPS = {"animals": ["dog", "cat", "bird", "fish", "duck", "frog", "rabbit", "bear", "bee", "butterfly", "squirrel"],
                   "things": ["apple", "egg", "hat", "coat", "socks", "tree", "house", "flower", "ball", "cup", "star", "moon", "umbrella", "mountain"],
                   "weather": ["sunny", "rainy", "snowy", "windy", "cloudy", "stormy"]}

    def icon_pic(self, group="animals"):
        R = self.R
        import sci_kids

        def f():
            pool = [w for w in self.ICON_GROUPS[group] if self.P.word(w)]
            w = R.choice(pool)
            svg = sci_kids.card(ICON[w], size=110, label=self.t("v_pic_label"))
            q = "<div class='qfig'>%s</div>%s" % (svg, self.t("v_weather_q") if group == "weather" else self.t("v_what_is"))
            same = [x for x in pool if x != w]
            return self._mk(q, w if group != "weather" else "It’s %s." % w, same if group != "weather" else ["It’s %s." % x for x in same],
                            self.t("v_means", w=w, tr=self.P.word(w)))
        return f
