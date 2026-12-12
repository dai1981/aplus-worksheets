# -*- coding: utf-8 -*-
"""11+ English (3): reading comprehension - stories, and non-fiction (notices, leaflets, letters, instructions).
Every passage is built here from parts, so each question has its own text. Questions ask for facts, inference,
word meanings in context, sequence, purpose and the writer's techniques."""
from sci_common import lesson
from uk_11p_en import mcq, NAMES, GIRLS, cap
from uk_11p_ma import gb


def P(paras):
    return "<span class='pas'>%s</span>" % "<br><br>".join(paras)


def pr(n):
    g = n in GIRLS
    return {"he": "she" if g else "he", "He": "She" if g else "He", "his": "her" if g else "his", "His": "Her" if g else "His",
            "him": "her" if g else "him", "self": "herself" if g else "himself"}


def sub(s, **k):
    for a, b in k.items():
        s = s.replace("{%s}" % a, b)
    return s


ADULTS = ["Grandma", "Grandad", "Aunt Sue", "Uncle Raj", "Mum", "Dad", "Aunt Kate", "Uncle Tom"]
DAYS = ["Saturday", "Sunday", "Friday afternoon", "the first day of the holidays", "a cold Tuesday", "a bright Sunday morning"]
# place: (name, [(spot, why they stopped there)], vocab sentence, word, meaning, wrong meanings)
PLACES = [
    ("the beach", [("behind a rock pool", "look for crabs"), ("near the ice-cream van", "buy an ice cream"), ("under the pier", "shelter from the wind"),
                   ("beside the lifeguard hut", "ask the time"), ("next to the beach huts", "change into a swimming costume")],
     "The sand was <b>scorching</b>, so everyone wore flip-flops.", "scorching", "very hot", ["very wet", "very soft", "very dirty"]),
    ("the woods", [("by a fallen tree", "rest for a moment"), ("under a holly bush", "watch a squirrel"), ("beside the stream", "skim stones"),
                   ("near the old gate", "read the map"), ("at the edge of the clearing", "eat their sandwiches")],
     "Tall oak trees <b>towered</b> over the narrow path.", "towered", "rose high above", ["leaned sideways", "grew slowly", "shook loudly"]),
    ("the market", [("under the fruit stall", "buy some apples"), ("beside the flower stall", "smell the roses"), ("next to the fountain", "throw in a coin"),
                    ("near the bakery stall", "taste a free sample"), ("by the bookstall", "look at the comics")],
     "The market was <b>bustling</b> with shoppers and stallholders.", "bustling", "full of busy activity", ["almost empty", "very quiet", "closing down"]),
    ("the museum", [("beside the dinosaur skeleton", "take a photo"), ("near the gift shop", "look at the postcards"), ("in the Egyptian room", "draw a mummy case"),
                    ("by the cloakroom", "hang up their coats"), ("next to the old steam engine", "press the whistle button")],
     "The ancient vases were so <b>fragile</b> that they were kept behind glass.", "fragile", "easily broken", ["very valuable", "very heavy", "brightly coloured"]),
    ("the park", [("under the slide", "tie a shoelace"), ("near the duck pond", "feed the ducks"), ("by the bandstand", "listen to the music"),
                  ("beside the café", "buy a drink"), ("next to the tennis courts", "watch a match")],
     "The <b>vast</b> park stretched as far as the river.", "vast", "very large", ["very old", "very tidy", "very crowded"]),
    ("the zoo", [("outside the penguin pool", "watch the feeding"), ("near the giraffe house", "read the sign"), ("by the gift shop", "look at the soft toys"),
                 ("beside the picnic tables", "eat lunch"), ("at the reptile house", "see the snakes")],
     "The tiger <b>prowled</b> up and down beside the fence.", "prowled", "moved around quietly, as if hunting", ["slept deeply", "roared loudly", "jumped high"]),
]
ITEMS = [("scarf", "red"), ("glove", "woolly"), ("hat", "blue"), ("purse", "little"), ("camera", "new"), ("library book", "borrowed"),
         ("water bottle", "silver"), ("toy rabbit", "favourite"), ("watch", "birthday"), ("phone", "old")]
WORRY = [("{his} stomach churned", "worried"), ("{he} bit {his} lip", "anxious"), ("{his} hands began to shake", "panicked"),
         ("{his} heart sank", "upset")]
JOY = [("{he} let out a huge sigh", "relieved"), ("a wide grin spread across {his} face", "delighted"), ("{he} danced around on the spot", "overjoyed")]
EMO_WRONG = ["bored", "sleepy", "jealous", "proud", "calm", "cheerful"]
EMO_UP = ["bored", "sleepy", "jealous", "angry", "worried", "confused", "embarrassed"]
PROMISE = ["keep {his} things zipped inside {his} bag", "check {his} pockets before leaving anywhere", "be much more careful in future",
           "write {his} name inside everything {he} owned"]


def lost_story(R):
    h, f = R.sample(NAMES, 2)
    a = R.choice(ADULTS)
    p = pr(h)
    pl, spots, vs, vw, vm, vwr = R.choice(PLACES)
    day = R.choice(DAYS)
    item, adj = R.choice(ITEMS)
    st = R.sample(spots, 3)
    found_spot, why = st[2][0], st[2][1]
    first, second = st[0][0], st[1][0]
    wclue, wemo = R.choice(WORRY)
    jclue, jemo = R.choice(JOY)
    jclue = sub(jclue, he=h, his=h + "'s")
    mins = R.choice([10, 15, 20, 25, 30, 40])
    prom = sub(R.choice(PROMISE), **p)
    paras = [
        "On %s, %s, %s and %s went to %s. %s" % (day, h, f, a, pl, vs),
        "Earlier, they had stopped %s to %s. Later, as they were getting ready to go home, %s reached for %s %s %s, but it had gone. %s." % (
            found_spot, why, h, p["his"], adj, item, cap(sub(wclue, **p))),
        "First they searched %s, and then %s, but there was no sign of it. After %d minutes, %s suddenly remembered where they had stopped to %s. "
        "They hurried back, and there it was, lying %s. %s." % (first, second, mins, f, why, found_spot, cap(jclue)),
        "On the way home, %s promised to %s." % (h, prom)]
    T = P(paras)
    Q = []
    Q.append(("Where did they go?", pl, [x[0] for x in PLACES if x[0] != pl], "The first sentence says they went to <b>%s</b>." % pl))
    Q.append(("What did %s lose?" % h, "%s %s %s" % (p["his"], adj, item),
              ["%s %s %s" % (p["his"], a2, i2) for i2, a2 in ITEMS if i2 != item], "%s reached for %s %s %s, but it had gone." % (h, p["his"], adj, item)))
    Q.append(("Where did they look first?", first, [second, found_spot] + [s for s, _ in spots if s not in (first, second, found_spot)],
              "'First they searched <b>%s</b>, and then %s.'" % (first, second)))
    Q.append(("Where was the %s found?" % item, found_spot, [first, second] + [s for s, _ in spots if s not in (first, second, found_spot)],
              "'There it was, lying <b>%s</b>.'" % found_spot))
    Q.append(("Why did they go back %s?" % found_spot, "They had stopped there earlier to %s." % why,
              ["They had stopped there earlier to %s." % w for _, w in spots if w != why][:2] + ["A stranger told them where it was."],
              "%s remembered that they had stopped there to <b>%s</b>." % (f, why)))
    Q.append(("Who remembered where they had stopped?", f, [h, a, "a stallholder" if pl == "the market" else "a stranger"],
              "'%s suddenly remembered where they had stopped.'" % f))
    Q.append(("How long did they search before %s remembered?" % f, "%d minutes" % mins,
              ["%d minutes" % m for m in (5, 10, 15, 20, 25, 30, 40, 45, 50) if m != mins], "'After <b>%d minutes</b>, %s suddenly remembered…'" % (mins, f)))
    Q.append(("When %s found the %s was missing, '%s'. How did %s feel?" % (h, item, sub(wclue, **p), p["he"]), wemo,
              [e for e in EMO_WRONG + [jemo] if e != wemo],
              "'%s' shows that %s was <b>%s</b> – %s had lost something precious." % (cap(sub(wclue, **p)), h, wemo, p["he"])))
    Q.append(("How did %s feel when the %s was found?" % (h, item), jemo, [e for e in EMO_UP + [wemo] if e != jemo],
              "'%s' shows that %s felt <b>%s</b>." % (cap(jclue), h, jemo)))
    Q.append(("What does the word <b>%s</b> mean in the passage?" % vw, vm, vwr, "'%s' – here <b>%s</b> means <b>%s</b>." % (vs.replace("<b>", "").replace("</b>", ""), vw, vm)))
    Q.append(("What did %s promise on the way home?" % h, "to " + prom, ["to " + sub(x, **p) for x in PROMISE if sub(x, **p) != prom] + ["to buy a new %s" % item],
              "The last sentence says %s promised <b>to %s</b>." % (h, prom)))
    ev = ["They searched %s." % first, "They searched %s." % second, "%s remembered where they had stopped." % f, "They found the %s." % item]
    k = R.randrange(4)
    Q.append(("Which of these happened %s?" % ["first", "second", "third", "last"][k], ev[k], [e for i, e in enumerate(ev) if i != k],
              "The order is: " + " → ".join(ev) + "."))
    Q.append(("Which statement is true?", "%s went with %s and %s." % (h, f, a),
              ["%s found the %s %s." % (a, item, found_spot), "The %s was found %s." % (item, first), "They searched for over an hour."],
              "The passage tells us that %s went with <b>%s and %s</b>." % (h, f, a)))
    return T, Q


EVENTS = [("the school baking competition", "practised baking cakes", ["the oven door would not close", "{he} dropped the eggs"], "Mrs Patel"),
          ("the swimming gala", "trained at the pool", ["{his} goggles snapped", "{he} slipped on the poolside"], "the coach"),
          ("the spelling bee", "learned new words every evening", ["{he} forgot the first word", "{his} mind went blank"], "the head teacher"),
          ("the sports day sprint", "practised running in the park", ["{his} shoelace came undone", "{he} tripped at the start"], "the PE teacher"),
          ("the art competition", "sketched every day", ["{he} spilled water over {his} painting", "{his} paintbrush broke"], "the art teacher"),
          ("the chess tournament", "played chess with Grandad", ["{he} arrived late", "{he} lost the first game"], "the club leader"),
          ("the talent show", "rehearsed a song", ["the microphone stopped working", "{he} forgot the words"], "Mr Evans"),
          ("the poetry competition", "wrote and rewrote {his} poem", ["{he} left {his} poem on the bus", "{his} voice wobbled"], "the librarian")]
FIX = {"the oven door would not close": "borrowed another oven", "{he} dropped the eggs": "asked for more eggs",
       "{his} goggles snapped": "borrowed a spare pair", "{he} slipped on the poolside": "took a deep breath and walked carefully",
       "{he} forgot the first word": "asked for the word to be repeated", "{his} mind went blank": "closed {his} eyes and pictured the letters",
       "{his} shoelace came undone": "tied it with a double knot", "{he} tripped at the start": "got up and kept running",
       "{he} spilled water over {his} painting": "turned the blot into a cloud", "{his} paintbrush broke": "used {his} fingers instead",
       "{he} arrived late": "played quickly but carefully", "{he} lost the first game": "won the next three",
       "the microphone stopped working": "sang without it", "{he} forgot the words": "hummed until they came back",
       "{he} left {his} poem on the bus": "recited it from memory", "{his} voice wobbled": "spoke more slowly"}
PLACE_W = ["first", "second", "third"]
WEATHER = [("the sky was grey and gloomy", "gloomy", "dark and dull", ["bright and sunny", "windy and wild", "warm and sticky"]),
           ("the hall was <b>crammed</b> with parents", "crammed", "very full", ["completely silent", "very cold", "brightly decorated"]),
           ("everyone was <b>murmuring</b> excitedly", "murmuring", "talking quietly", ["shouting angrily", "singing loudly", "laughing"]),
           ("the judges looked <b>stern</b>", "stern", "serious and strict", ["friendly and cheerful", "tired and bored", "nervous and shy"])]
NERV = [("{his} knees were trembling", "nervous"), ("butterflies fluttered in {his} stomach", "nervous"), ("{his} mouth felt dry", "nervous")]
END = [("first", "{he} punched the air", "thrilled"), ("second", "{he} smiled proudly", "proud"), ("third", "{he} shrugged and smiled", "content"),
       ("fourth", "{his} shoulders slumped for a moment", "disappointed")]


def contest_story(R):
    h, r = R.sample(NAMES, 2)
    p = pr(h)
    ev, prac, probs, helper = R.choice(EVENTS)
    wk = R.choice([2, 3, 4, 5, 6])
    prob = R.choice(probs)
    fix = sub(FIX[prob], **p)
    prob_s = sub(prob, **p)
    wsent, ww, wm, wwr = R.choice(WEATHER)
    if "<b>" not in wsent:
        wsent = wsent.replace(ww, "<b>%s</b>" % ww)
    nclue, nemo = R.choice(NERV)
    place, eclue, eemo = R.choice(END)
    winner = h if place == "first" else r
    paras = [
        "For %d weeks, %s %s for %s. %s helped %s every Friday." % (wk, h, sub(prac, **p), ev, cap(helper), p["him"]),
        "When the day finally came, %s. As %s waited for %s turn, %s." % (wsent, h, p["his"], sub(nclue, **p)),
        "Things did not go smoothly: %s. Instead of giving up, %s %s." % (prob_s, h, fix),
        ("At the end, %s was announced as the winner, and %s." % (h, sub(eclue, **p))) if place == "first" else
        ("%s won, and %s came %s. %s." % (r, h, place, cap(sub(eclue, **p))))]
    T = P(paras)
    Q = []
    Q.append(("How many weeks did %s spend getting ready?" % h, str(wk), [str(x) for x in range(1, 9) if x != wk], "'For <b>%d weeks</b>, %s…'" % (wk, h)))
    Q.append(("Who helped %s every Friday?" % h, helper, [e[3] for e in EVENTS if e[3] != helper], "'%s helped %s every Friday.'" % (cap(helper), p["him"])))
    Q.append(("What went wrong on the day?", cap(prob_s), [cap(sub(x, **p)) for e in EVENTS for x in e[2] if x != prob][:12],
              "'Things did not go smoothly: <b>%s</b>.'" % prob_s))
    Q.append(("How did %s deal with the problem?" % h, "%s %s." % (p["He"], fix), ["%s went home early." % p["He"], "%s asked to start again the next day." % p["He"],
              "%s gave up." % p["He"], "%s %s." % (p["He"], sub(FIX[R.choice(sorted(x for x in FIX if x != prob))], **p))],
              "'Instead of giving up, %s <b>%s</b>.'" % (h, fix)))
    Q.append(("'%s.' How was %s feeling while waiting?" % (cap(sub(nclue, **p)), h), nemo, ["bored", "sleepy", "jealous", "angry", "cheerful", "proud"],
              "'%s' describes how the body reacts when someone is <b>%s</b>." % (cap(sub(nclue, **p)), nemo)))
    Q.append(("What does the word <b>%s</b> mean in the passage?" % ww, wm, wwr, "Here <b>%s</b> means <b>%s</b>." % (ww, wm)))
    Q.append(("Who won?", winner, [x for x in (h, r, cap(helper), R.choice([n for n in NAMES if n not in (h, r)])) if x != winner],
              ("<b>%s</b> was announced as the winner." % h) if place == "first" else "'<b>%s</b> won, and %s came %s.'" % (r, h, place)))
    Q.append(("How did %s feel at the end?" % h, eemo, {"thrilled": ["bored", "jealous", "disappointed", "worried"], "proud": ["jealous", "angry", "bored", "frightened"],
              "content": ["furious", "frightened", "jealous", "heartbroken"], "disappointed": ["thrilled", "bored", "frightened", "jealous"]}[eemo],
              "'%s' suggests %s felt <b>%s</b>." % (cap(sub(eclue, **p)), h, eemo)))
    Q.append(("Which word best describes %s in this story?" % h, "determined", ["lazy", "unkind", "careless", "boastful"],
              "%s practised for %d weeks and did not give up when %s. That shows %s was <b>determined</b>." % (h, wk, prob_s, p["he"])))
    Q.append(("What is the main lesson of the story?", "Keep going when things go wrong.", ["Winning is all that matters.", "Never ask anyone for help.",
              "Practice is a waste of time.", "Always arrive early."], "%s met a problem but kept going, so the lesson is to <b>keep going when things go wrong</b>." % h))
    Q.append(("What was %s getting ready for?" % h, ev, [e[0] for e in EVENTS if e[0] != ev], "'%s %s for <b>%s</b>.'" % (h, sub(prac, **p), ev)))
    return T, Q


PETS = [("dog", "Biscuit", "a brown spaniel", "barking", "the name tag on its collar"), ("cat", "Pepper", "a black cat with white paws", "mewing", "a poster on a lamp post"),
        ("tortoise", "Shelly", "a small tortoise", "rustling", "a number painted under its shell"), ("rabbit", "Bramble", "a grey rabbit with floppy ears", "rustling", "a notice in the shop window"),
        ("parrot", "Kiwi", "a green parrot", "squawking", "a message on the village website"), ("hamster", "Nibbles", "a golden hamster", "scratching", "a note on the school noticeboard")]
HIDE = ["under the hedge", "inside the shed", "behind the bins", "inside an old box", "beneath the garden bench", "behind a big flower pot"]
REWARD = ["a box of chocolates", "a thank-you card", "a bunch of flowers", "a homemade cake", "two cinema tickets"]
TIME = [("seven", "o'clock"), ("half past four", ""), ("six", "o'clock"), ("quarter past five", ""), ("eight", "o'clock")]


def pet_story(R):
    h = R.choice(NAMES)
    p = pr(h)
    owner = R.choice(["Mrs Green", "Mr Okafor", "Miss Lee", "Mr Hughes", "Mrs Byrne", "old Mr Price"])
    an, nm, desc, sound, clue = R.choice(PETS)
    hide = R.choice(HIDE)
    rew = R.choice(REWARD)
    days = R.choice([2, 3, 4, 5, 6])
    t1, t2 = R.choice(TIME)
    tm = (t1 + " " + t2).strip()
    vw = R.choice([("<b>cautiously</b>", "cautiously", "carefully, in case of danger", ["very quickly", "without thinking", "noisily"]),
                   ("<b>tentatively</b>", "tentatively", "slowly and unsure", ["confidently", "angrily", "quickly"])])
    paras = [
        "At %s one evening, %s heard a faint %s coming from %s. %s crept %s closer and found %s, shivering." % (tm, h, sound, hide, p["He"], vw[0], desc),
        ("%s looked at %s. It showed the name <b>%s</b> and a telephone number." % (h, clue, nm)) if ("tag" in clue or "number" in clue) else
        ("%s remembered seeing %s about a missing %s called %s. It said %s had been missing for %d days and gave a telephone number." % (h, clue, an, nm, nm, days)),
        "%s rang the number and spoke to %s, who rushed round straight away. When %s saw %s, tears of happiness ran down %s face." % (
            h, owner, owner, nm, "her" if owner.startswith(("Mrs", "Miss")) else "his"),
        "The next day, %s gave %s %s to say thank you." % (owner, h, rew)]
    T = P(paras)
    Q = []
    Q.append(("What kind of animal did %s find?" % h, "a " + an, ["a " + x[0] for x in PETS if x[0] != an], "%s found %s – a <b>%s</b> called %s." % (h, desc, an, nm)))
    Q.append(("Where was the animal hiding?", hide, [x for x in HIDE if x != hide], "The sound was coming from <b>%s</b>." % hide))
    Q.append(("What first made %s notice the animal?" % h, "a faint %s" % sound, ["a faint %s" % x for x in ("barking", "squawking", "scratching", "mewing", "splashing", "whistling") if x != sound],
              "%s heard <b>a faint %s</b>." % (h, sound)))
    Q.append(("What was the animal's name?", nm, [x[1] for x in PETS if x[1] != nm], "The animal was called <b>%s</b>." % nm))
    Q.append(("Who owned the animal?", owner, [x for x in ["Mrs Green", "Mr Okafor", "Miss Lee", "Mr Hughes", "Mrs Byrne", "old Mr Price"] if x != owner],
              "%s rang the number and spoke to <b>%s</b>." % (h, owner)))
    Q.append(("What did %s give %s to say thank you?" % (owner, h), rew, [x for x in REWARD if x != rew], "'%s gave %s <b>%s</b>.'" % (owner, h, rew)))
    Q.append(("What does <b>%s</b> mean in the passage?" % vw[1], vw[2], vw[3], "%s moved <b>%s</b>, which means %s, because %s did not want to scare the animal." % (h, vw[1], vw[2], p["he"])))
    Q.append(("'Tears of happiness ran down %s face.' How did %s feel?" % ("her" if owner.startswith(("Mrs", "Miss")) else "his", owner), "overjoyed",
              ["frightened", "angry", "disappointed", "bored"], "Tears of <b>happiness</b> show that %s was overjoyed to have %s back." % (owner, nm)))
    Q.append(("Why was the animal shivering?", "It was cold and frightened after being lost.", ["It was too hot.", "It had just had a bath.", "It was excited to see %s." % h],
              "It was hiding alone in the evening, so we can infer it was <b>cold and frightened</b>."))
    Q.append(("How did %s find out who the owner was?" % h, "from %s" % clue, ["from %s" % x[4] for x in PETS if x[4] != clue] + ["from a neighbour"],
              "%s used <b>%s</b>, which gave a telephone number." % (h, clue)))
    if not ("tag" in clue or "number" in clue):
        Q.append(("How long had the animal been missing?", "%d days" % days, ["%d days" % d for d in range(2, 10) if d != days], "%s had been missing for <b>%d days</b>." % (nm, days)))
    Q.append(("What time of day did the story begin?", "in the evening", ["in the morning", "at lunchtime", "in the middle of the night"],
              "'At %s <b>one evening</b>'." % tm))
    Q.append(("Which word best describes %s?" % h, "caring", ["careless", "selfish", "rude", "lazy"],
              "%s helped a frightened animal and found its owner, which shows %s is <b>caring</b>." % (h, p["he"])))
    return T, Q


def comprehension_fiction(G):
    def one(R, lv):
        T, Q = R.choice([lost_story, contest_story, pet_story])(R)
        q, a, wr, e = R.choice(Q)
        R.shuffle(wr)
        return mcq("Read the story, then answer the question.%s<b>%s</b>" % (T, q), a, wr, e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Comprehension questions test two things. <b>Retrieval</b>: finding a fact that is written in the text. "
        "<b>Inference</b>: working out something the writer suggests but does not say – a character's feelings, a reason or a lesson.</p>"
        "<p>Read the whole passage first. Then read the question, find the right sentence and check every choice against the text. "
        "For word meanings, put each choice in place of the word and see which makes sense.</p>",
        [("'Her stomach churned.' How did she feel?", ["Think of when your stomach churns.", "It happens when you are worried."], "worried"),
         ("'The sand was scorching, so everyone wore flip-flops.' What does scorching mean?", ["Why would you need flip-flops?", "Because the sand was very hot."], "very hot")],
        ["Choosing an answer that sounds right but is not in the text.",
         "Answering from your own experience instead of the passage.",
         "Not reading every choice before deciding."])
    return dict(short="Comprehension: Stories", title="11+ English Comprehension: Stories with Questions",
                meta="11+ English comprehension practice: 1000 short story questions on facts, feelings, word meanings, sequence and character, with answers and explanations.",
                kb="Find the sentence, then check every choice",
                ks="Retrieval questions are answered in the text; inference questions need clues such as actions, feelings and word choices.",
                std="Read fiction and answer retrieval and inference questions, explain word meanings in context and identify themes",
                body=body, sets=sets,
                faq=[("What is inference?", "Working out something the writer suggests. If a character's hands shake, you can infer they are nervous."),
                     ("How do I answer 'What does this word mean?'", "Find the word in the passage, read the whole sentence, then try each choice in its place."),
                     ("Should I read the questions first?", "Read the passage once to understand it, then read each question and go back to the right part.")])


# ============================================================ non-fiction
FAIRS = {"Summer Fair": ["June", "July"], "Spring Fête": ["April", "May"], "Open Day": ["May", "June", "September"], "Family Fun Day": ["May", "June", "July", "August"],
         "Charity Fair": ["June", "September", "October"], "Autumn Fair": ["September", "October"], "Village Show": ["July", "August"]}
VEN = ["Greenfield Primary School", "Oakwood Park", "St Mary's Church Hall", "Riverside Community Centre", "Hill Farm", "Elm Street Playing Field"]
ACTS = ["face painting", "a dog show", "a tug of war", "a cake stall", "a bouncy castle", "a raffle", "a brass band", "a magic show", "pony rides",
        "a coconut shy", "a book sale", "a treasure hunt", "a sports challenge", "a plant sale"]
MONTHS = ["May", "June", "July", "September"]


def notice(R):
    name = R.choice(sorted(FAIRS))
    ven = R.choice(VEN)
    d = R.randint(1, 28)
    mo = R.choice(FAIRS[name])
    start = R.choice([10, 11, 12])
    end = R.choice([3, 4, 5])
    ad = R.choice([2, 3, 4, 5])
    ch = R.choice([1, 1.5, 2])
    fam = ad * 2 + ch * 2 - R.choice([1, 2])
    acts = R.sample(ACTS, 4)
    times = R.sample([("11 am", 11), ("12 noon", 12), ("1 pm", 13), ("2 pm", 14), ("3 pm", 15)], 4)
    times.sort(key=lambda x: x[1])
    times = [t for t in times if (t[1] >= start and t[1] < end + 12)]
    if len(times) < 3:
        return None
    acts = acts[:len(times)]
    rule = R.choice([("No dogs, except assistance dogs.", "dogs (except assistance dogs)"), ("No barbecues or glass bottles.", "barbecues and glass bottles"),
                     ("No bicycles on the field.", "bicycles on the field"), ("No ball games near the stalls.", "ball games near the stalls")])
    if "a dog show" in acts and rule[0].startswith("No dogs"):
        return None
    aim = R.choice(["new library books", "a new playground", "the village hall roof", "the local hospital", "a school trip"])
    lines = ["<b>%s at %s</b>" % (name, ven), "Saturday %d %s, %d am to %d pm" % (d, mo, start, end),
             "Entry: adults %s, children %s, under 5s free. Family ticket (2 adults and 2 children): %s." % (gb(ad), gb(ch), gb(fam)),
             "What's on: " + "; ".join("%s at %s" % (a, t[0]) for a, t in zip(acts, times)) + ".",
             "Please note: %s" % rule[0], "All money raised will go towards %s." % aim]
    T = P(lines)
    hours = end + 12 - start
    Q = []
    Q.append(("At what time does the event start?", "%d am" % start, ["%d am" % x for x in (9, 10, 11, 12) if x != start] + ["%d pm" % end],
              "The notice says it runs from <b>%d am</b> to %d pm." % (start, end)))
    Q.append(("How many hours is the event open for?", "%d hours" % hours, ["%d hours" % x for x in range(3, 9) if x != hours],
              "From %d am to %d pm is <b>%d hours</b>." % (start, end, hours)))
    i = R.randrange(len(acts))
    Q.append(("At what time is %s?" % acts[i], times[i][0], [t[0] for t in times if t != times[i]] + ["4 pm", "10 am"],
              "The notice says <b>%s at %s</b>." % (acts[i], times[i][0])))
    full = 2 * ad + 2 * ch
    Q.append(("How much does a family of 2 adults and 2 children save by buying a family ticket?", gb(full - fam),
              [gb(x) for x in (full - fam + 1, full - fam + 0.5, fam, full, 1, 0.5) if abs(x - (full - fam)) > 0.01],
              "Separate tickets: 2 × %s + 2 × %s = %s. Family ticket: %s. Saving: <b>%s</b>." % (gb(ad), gb(ch), gb(full), gb(fam), gb(full - fam))))
    k = R.choice([1, 3])
    Q.append(("How much would it cost for 1 adult and %d children aged 8?" % k, gb(ad + k * ch), [gb(x) for x in (ad + ch, ad * k + ch, ad + k * ch + ch, fam, 2 * ad + k * ch)],
              "1 × %s + %d × %s = <b>%s</b>." % (gb(ad), k, gb(ch), gb(ad + k * ch))))
    Q.append(("Who can get in for free?", "children under 5", ["adults over 60", "everyone after 2 pm", "children under 12", "people who bring a cake"],
              "The notice says <b>under 5s free</b>."))
    Q.append(("What is not allowed?", rule[1], ["children", "picnics", "cameras", "pushchairs"], "'Please note: %s'" % rule[0]))
    Q.append(("What will the money be used for?", aim, [x for x in ["new library books", "a new playground", "the village hall roof", "the local hospital", "a school trip"] if x != aim],
              "'All money raised will go towards <b>%s</b>.'" % aim))
    Q.append(("What is the main purpose of this text?", "to give information about an event", ["to tell a story", "to describe a person", "to explain how to make something",
              "to argue that fairs are bad"], "It tells readers <b>when, where and what</b> – it gives information about an event."))
    other = [a for a in ACTS if a not in acts]
    Q.append(("Which of these is <b>not</b> mentioned in the notice?", R.choice(other), acts[:3], "The notice lists %s, but not that." % ", ".join(acts)))
    Q.append(("Where is the event taking place?", ven, [v for v in VEN if v != ven], "The heading says it is at <b>%s</b>." % ven))
    return T, Q


ISLES = ["Gull Island", "Puffin Rock", "Seal Isle", "Heron Island", "Kestrel Isle"]
WILD = ["puffins", "grey seals", "gannets", "oystercatchers", "rabbits", "dolphins", "terns", "shags"]


def leaflet(R):
    nm = R.choice(ISLES)
    km = R.choice([3, 4, 5, 6, 8, 12])
    yr = R.choice([1820, 1846, 1867, 1891, 1903])
    st = R.choice([86, 92, 104, 115, 128])
    pop = R.choice([0, 12, 24, 38])
    f1, f2 = R.choice([(9, 13), (10, 14), (10, 15), (11, 16)])
    jr = R.choice([20, 30, 40, 45])
    w = R.sample(WILD, 3)
    seas = R.choice([("April", "July"), ("May", "August"), ("April", "August")])
    vw = R.choice([("<b>sheltered</b> bay", "sheltered", "protected from wind and waves", ["very deep", "very crowded", "rocky and dangerous"]),
                   ("<b>rugged</b> cliffs", "rugged", "rough and uneven", ["smooth and flat", "brightly painted", "very low"]),
                   ("<b>abundant</b> wildlife", "abundant", "plentiful", ["rare", "dangerous", "shy"])])
    paras = ["<b>Visit %s</b>" % nm,
             "%s lies %d kilometres off the coast. %s. Its lighthouse was built in %d and has %d steps to the top." % (
                 nm, km, "Nobody lives on the island today" if pop == 0 else "Only %d people live on the island" % pop, yr, st),
             "The island is famous for its %s. Between %s and %s you may also spot %s and %s." % (vw[0], seas[0], seas[1], w[0], w[1]) +
             (" Look out for %s on the rocks." % w[2]),
             "Ferries leave the harbour at %d am and return at %d pm. The crossing takes %d minutes. Remember: there are no shops on the island, so bring water and a packed lunch." % (
                 f1, f2 - 12, jr)]
    T = P(paras)
    Q = []
    Q.append(("How far is %s from the coast?" % nm, "%d kilometres" % km, ["%d kilometres" % x for x in (2, 3, 4, 5, 6, 8, 10, 12, 15) if x != km],
              "'%s lies <b>%d kilometres</b> off the coast.'" % (nm, km)))
    Q.append(("When was the lighthouse built?", str(yr), [str(x) for x in (1820, 1846, 1867, 1891, 1903, 1925) if x != yr], "It was built in <b>%d</b>." % yr))
    Q.append(("How many steps are there to the top of the lighthouse?", str(st), [str(x) for x in (86, 92, 104, 115, 128, 140) if x != st],
              "It has <b>%d steps</b>." % st))
    Q.append(("How long can visitors spend on the island if they take the ferries?", "about %d hours" % (f2 - f1),
              ["about %d hours" % x for x in range(2, 8) if x != f2 - f1], "The ferry leaves at %d am and comes back at %d pm: that is <b>about %d hours</b> (less the crossing time)." % (f1, f2 - 12, f2 - f1)))
    Q.append(("Why should visitors bring water and a packed lunch?", "There are no shops on the island.", ["The ferry sells nothing.", "Food is not allowed in the lighthouse.",
              "The water on the island is salty.", "It is a long walk to the lighthouse."], "The leaflet says <b>there are no shops on the island</b>."))
    Q.append(("What does <b>%s</b> mean in the leaflet?" % vw[1], vw[2], vw[3], "Here <b>%s</b> means <b>%s</b>." % (vw[1], vw[2])))
    other = [x for x in WILD if x not in w]
    Q.append(("Which animal is <b>not</b> mentioned in the leaflet?", R.choice(other), w, "The leaflet mentions %s." % ", ".join(w)))
    Q.append(("How long does the ferry crossing take?", "%d minutes" % jr, ["%d minutes" % x for x in (15, 20, 30, 40, 45, 60) if x != jr], "'The crossing takes <b>%d minutes</b>.'" % jr))
    Q.append(("How many people live on the island?", "nobody" if pop == 0 else str(pop), [str(x) for x in (12, 24, 38, 50) if x != pop] + ([] if pop == 0 else ["nobody"]),
              "The leaflet says %s." % ("<b>nobody</b> lives there today" if pop == 0 else "only <b>%d people</b> live there" % pop)))
    Q.append(("What is the main purpose of this leaflet?", "to encourage people to visit the island", ["to warn people never to visit", "to tell the history of ferries",
              "to sell a lighthouse", "to describe a storm"], "The heading 'Visit %s' and the description of wildlife try to <b>encourage people to visit</b>." % nm))
    Q.append(("Which of these is a fact from the leaflet, not an opinion?", "The lighthouse was built in %d." % yr, ["%s is the most beautiful place in Britain." % nm,
              "Everyone will love the ferry trip.", "The wildlife is the best in the world."], "A fact can be checked: <b>the lighthouse was built in %d</b>. The others are opinions." % yr))
    return T, Q


ISSUES = [("a pedestrian crossing outside our school", "crossing", "cars drive too fast on Mill Road", "the road is busy at 8.45 am"),
          ("more bins in Oakwood Park", "bins", "litter is spoiling the park", "rubbish blows into the pond and harms the ducks"),
          ("longer opening hours at the library", "library", "the library closes before many people finish work", "children need somewhere quiet to do homework"),
          ("a new skate park", "skate park", "young people have nowhere to meet", "skateboarders are using the car park, which is dangerous"),
          ("a cycle path to the station", "cycle path", "the road to the station is too dangerous for bikes", "more cycling would mean less traffic"),
          ("new lights in the underpass", "lights", "the underpass is dark and frightening", "several people have fallen on the steps")]
TECHS = [("How much longer must we wait?", "a rhetorical question"),
         ("Last month, 142 children signed our petition.", "a statistic"),
         ("It is heartbreaking to see our town let down like this.", "emotive language"),
         ("We need action. We need action now.", "repetition"),
         ("A local police officer told us that the problem is serious.", "an expert's opinion")]


def letter(R):
    h = R.choice(NAMES)
    iss, short, r1, r2 = R.choice(ISSUES)
    n = R.choice([84, 120, 142, 168, 210, 256])
    to = R.choice(["Councillor Brown", "the Mayor", "Councillor Ahmed", "Mrs Wilson"])
    dear = {"the Mayor": "Mayor"}.get(to, to)
    tech_s, tech = R.choice(TECHS)
    tech_s = tech_s.replace("142", str(n))
    paras = ["Dear %s," % dear,
             "I am writing to ask the council to provide %s. I believe this is urgently needed for two reasons." % iss,
             "Firstly, %s. Secondly, %s. %s" % (r1, r2, tech_s),
             "%d people have already signed our petition. I hope you will think about this carefully and reply soon." % n if "petition" not in tech_s else
             "I hope you will think about this carefully and reply soon.",
             "Yours sincerely,<br>%s (aged 10)" % h]
    T = P(paras)
    Q = []
    Q.append(("Who is the letter written to?", to, [x for x in ["Councillor Brown", "the Mayor", "Councillor Ahmed", "Mrs Wilson", "the head teacher"] if x != to],
              "The letter begins 'Dear <b>%s</b>'." % dear))
    Q.append(("What is %s asking for?" % h, iss, [x[0] for x in ISSUES if x[0] != iss], "'I am writing to ask the council to provide <b>%s</b>.'" % iss))
    Q.append(("What is the first reason given?", cap(r1) + ".", [cap(x[2]) + "." for x in ISSUES if x[2] != r1] + [cap(r2) + "."],
              "'Firstly, <b>%s</b>.'" % r1))
    Q.append(("What is the second reason given?", cap(r2) + ".", [cap(x[3]) + "." for x in ISSUES if x[3] != r2] + [cap(r1) + "."],
              "'Secondly, <b>%s</b>.'" % r2))
    Q.append(("What is the main purpose of the letter?", "to persuade", ["to entertain", "to instruct", "to describe a place", "to tell a story"],
              "%s wants the council to act, so the letter is written <b>to persuade</b>." % h))
    Q.append(("'%s' Which persuasive technique is this?" % tech_s, tech, [t for _, t in TECHS if t != tech] + ["a simile"],
              "This sentence is <b>%s</b>." % tech))
    Q.append(("Which word in the letter shows the writer thinks the problem must be solved quickly?", "urgently", ["sincerely", "carefully", "firstly", "already"],
              "<b>Urgently</b> means it needs to happen very soon."))
    Q.append(("Why does %s mention the petition?" % h, "to show that many people agree", ["to show that the letter is short", "to complain about the council",
              "to explain how to sign a petition", "to make the letter funny"], "A large number of signatures shows that <b>many people agree</b>."))
    Q.append(("Which is the most formal way the letter could end?", "Yours sincerely", ["See you soon", "Cheers", "Lots of love", "Bye for now"],
              "A formal letter to someone named at the start ends with <b>Yours sincerely</b>."))
    Q.append(("How old is the writer?", "10", ["9", "11", "12", "8"], "The letter is signed '%s (aged <b>10</b>)'." % h))
    return T, Q


RECIPES = [("a bird feeder", ["a clean plastic bottle", "a pencil", "some string", "bird seed"],
            ["Ask an adult to make two small holes near the bottom of the bottle.", "Push the pencil through the holes to make a perch.",
             "Fill the bottle with bird seed.", "Tie string around the neck of the bottle.", "Hang the feeder from a branch where cats cannot reach it."],
            "where cats cannot reach it", "so that the birds are safe"),
           ("fruit kebabs", ["strawberries", "grapes", "a banana", "wooden skewers", "a chopping board"],
            ["Wash your hands and the fruit.", "Ask an adult to help you slice the banana.", "Carefully thread the fruit onto the skewers.",
             "Arrange the kebabs on a plate.", "Keep them in the fridge until you serve them."], "Wash your hands", "to keep the food clean"),
           ("a paper boat", ["a rectangle of paper", "crayons", "a bowl of water"],
            ["Fold the paper in half from top to bottom.", "Fold the top corners down to the middle.", "Fold the bottom strips up on both sides.",
             "Open the middle and flatten it into a square, then pull the sides apart.", "Test your boat in the bowl of water."], "Test your boat", "to check it floats"),
           ("cress heads", ["an empty eggshell", "cotton wool", "cress seeds", "a felt-tip pen", "water"],
            ["Draw a face on the eggshell with the felt-tip pen.", "Put damp cotton wool inside the shell.", "Sprinkle the cress seeds on the cotton wool.",
             "Leave it on a sunny windowsill.", "Water it a little every day."], "on a sunny windowsill", "because seeds need light and warmth to grow"),
           ("a rain gauge", ["a clear plastic bottle", "scissors", "a ruler", "sticky tape", "some pebbles"],
            ["Ask an adult to cut the top off the bottle.", "Put the pebbles in the bottom so it does not blow over.", "Tape the ruler to the side of the bottle.",
             "Turn the top upside down and put it in the bottle like a funnel.", "Check the water level at the same time every day."], "pebbles", "so it does not blow over")]


def instructions(R):
    nm, need, steps, keyp, why = R.choice(RECIPES)
    st = steps[:]
    paras = ["<b>How to make %s</b>" % nm, "You will need: " + ", ".join(need) + ".",
             "<br>".join("%d. %s" % (i + 1, s) for i, s in enumerate(st))]
    T = P(paras)
    Q = []
    k = R.randrange(1, len(st))
    Q.append(("What do you do straight after step %d?" % k, st[k], [s for i, s in enumerate(st) if i != k], "Step %d is: <b>%s</b>" % (k + 1, st[k])))
    k2 = R.randrange(len(st))
    Q.append(("Which is step %d?" % (k2 + 1), st[k2], [s for i, s in enumerate(st) if i != k2], "Step %d says: <b>%s</b>" % (k2 + 1, st[k2])))
    others = [x for r in RECIPES if r[0] != nm for x in r[1] if x not in need]
    R.shuffle(others)
    Q.append(("Which of these do you <b>not</b> need?", others[0], need[:3], "The list of things you need is: %s." % ", ".join(need)))
    Q.append(("How many things do you need?", str(len(need)), [str(x) for x in range(2, 8) if x != len(need)], "The list has <b>%d</b> things." % len(need)))
    Q.append(("Why do the instructions mention '%s'?" % keyp, why, [r[4] for r in RECIPES if r[4] != why] + ["to make it look pretty"],
              "This detail is there <b>%s</b>." % why))
    Q.append(("What type of text is this?", "instructions", ["a letter", "a poem", "a diary", "a story"], "It tells you how to make something step by step, so it is <b>instructions</b>."))
    Q.append(("Most of the steps begin with a verb such as 'Fold' or 'Put'. What kind of verbs are these?", "imperative verbs (commands)",
              ["past tense verbs", "adjectives", "conjunctions", "questions"], "Instructions use <b>imperative verbs</b> to tell the reader what to do."))
    Q.append(("Why are the steps numbered?", "so you do them in the right order", ["so they look longer", "to show which step is hardest", "because there are numbers in the recipe",
              "so you can skip some"], "Numbers show the <b>order</b> of the steps."))
    return T, Q


def comprehension_non_fiction(G):
    def one(R, lv):
        r = R.choice([notice, leaflet, letter, instructions, notice, letter])(R)
        if not r:
            return None
        T, Q = r
        q, a, wr, e = R.choice(Q)
        R.shuffle(wr)
        return mcq("Read the text, then answer the question.%s<b>%s</b>" % (T, q), a, wr, e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Non-fiction texts give information, persuade or instruct. First decide what kind of text it is: a notice, a leaflet, a letter or instructions.</p>"
        "<ul><li>For <b>facts and numbers</b>, find the exact line and read it carefully. Some questions need a small calculation.</li>"
        "<li>For <b>purpose</b>, ask why the writer wrote it: to inform, to persuade or to instruct.</li>"
        "<li>For <b>techniques</b>, look for rhetorical questions, statistics, emotive language and imperative verbs.</li></ul>",
        [("Adults £3, children £1.50. Cost for 1 adult and 2 children?", ["£3 + 2 × £1.50 = £3 + £3."], "£6"),
         ("'Would you want your child to cross this road?' What technique is this?", ["It is a question that does not expect an answer.", "It makes the reader think."], "a rhetorical question")],
        ["Answering from memory instead of checking the text.",
         "Confusing a fact (can be checked) with an opinion (what someone thinks).",
         "Forgetting a step in a money or time calculation."])
    return dict(short="Comprehension: Non-fiction", title="11+ English Comprehension: Notices, Leaflets, Letters and Instructions",
                meta="11+ English non-fiction comprehension practice: 1000 questions on notices, leaflets, persuasive letters and instructions, with answers.",
                kb="Decide the purpose, then find the exact line",
                ks="Information texts give facts and numbers, letters persuade, instructions tell you what to do in order.",
                std="Read non-fiction texts, retrieve and interpret information, distinguish fact and opinion, and explain purpose and persuasive techniques",
                body=body, sets=sets,
                faq=[("What is the difference between a fact and an opinion?", "A fact can be checked (the lighthouse was built in 1867). An opinion is what someone thinks (it is the best island)."),
                     ("What are persuasive techniques?", "Ways to convince a reader, such as rhetorical questions, statistics, emotive words and speaking directly to the reader."),
                     ("Why do instructions use commands?", "Imperative verbs such as 'Fold' and 'Mix' tell the reader exactly what to do.")])


UNITS = [("comprehension-fiction", 1, comprehension_fiction), ("comprehension-non-fiction", 2, comprehension_non_fiction)]
