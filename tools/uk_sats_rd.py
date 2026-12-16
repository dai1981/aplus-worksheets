# -*- coding: utf-8 -*-
"""KS2 SATs Reading: one unit for each content domain of the reading test framework (2a-2h).
Every passage is built here from parts (stories, an event story, information texts, diaries) or written here (poems),
so each question has its own text. All texts and facts are written for this site."""
import re
from sci_common import lesson
from uk_11p_en import mcq, NAMES, GIRLS, cap

DOMS = ("vocab", "retr", "summ", "inf", "pred", "struct", "lang", "comp")


def P(paras):
    return "<span class='pas'>%s</span>" % "<br><br>".join(paras)


def pr(n):
    g = n in GIRLS
    return {"he": "she" if g else "he", "He": "She" if g else "He", "his": "her" if g else "his", "His": "Her" if g else "His",
            "him": "her" if g else "him", "self": "herself" if g else "himself"}


def fill(s, **k):
    for a, b in k.items():
        s = s.replace("{%s}" % a, b)
    return s


def para(n):
    return ["paragraph 1", "paragraph 2", "paragraph 3", "paragraph 4", "paragraph 5"][n]


EMO_FEAR_WRONG = ["bored", "proud", "angry", "excited", "sleepy", "jealous"]
TIME_DAY = ["On Saturday morning", "On the first day of the holidays", "One wet Sunday afternoon", "After school on Friday", "Early one misty morning",
            "On a windy autumn afternoon"]

# ============================================================ story A: exploring
SETTINGS = [
    ("the old boathouse at the edge of the lake", "Its paint was peeling, the windows were cracked and the roof sagged in the middle.", "old and neglected",
     "under a loose floorboard", "peeling", "showing that nobody had looked after it for a long time", "The Secret of the Old Boathouse", "b"),
    ("Grandad's attic", "Boxes were piled to the ceiling, cobwebs hung from the beams and a single grimy window let in a thin grey light.", "dusty and forgotten",
     "inside a battered suitcase", "grimy", "showing that it had not been cleaned for years", "The Secret of the Attic", "a"),
    ("the wood behind the school", "The trees grew so close together that their branches knotted overhead, blocking out the sun.", "dark and closed in",
     "in a hollow at the bottom of an oak tree", "knotted", "showing that the branches were tangled together", "The Secret of the Wood", "o"),
    ("the abandoned railway station", "Weeds pushed up between the platform stones, and the clock above the door had stopped long ago.", "deserted and forgotten",
     "behind a broken bench", "abandoned", "showing that nobody used it any more", "The Secret of the Old Station", "b"),
    ("the cave at the far end of the beach", "Water dripped from the roof, the rocks were slimy with seaweed and every sound echoed back from the dark.", "damp and mysterious",
     "between two rocks", "slimy", "showing that the rocks were wet and slippery", "The Secret of the Cave", "c"),
    ("the walled garden behind the museum", "Ivy covered every wall, brambles choked the paths and the rusty gate had not been opened for years.", "overgrown and forgotten",
     "beneath a cracked stone pot", "choked", "showing that the brambles had grown over the paths and blocked them", "The Secret of the Walled Garden", "o"),
    ("the empty farmhouse on the hill", "The shutters banged in the wind, and the front step was covered in moss.", "lonely and run-down",
     "inside an old kitchen drawer", "banged", "showing how loud and windy it was", "The Secret of the Farmhouse", "b"),
]
IMPRESS_WRONG = ["bright and busy", "new and modern", "warm and welcoming", "noisy and crowded", "clean and tidy"]
OBJECTS = [("a rusty tin box", "box"), ("a leather notebook", "notebook"), ("a small wooden chest", "chest"), ("a folded map", "map"),
           ("a glass bottle with a note inside", "bottle"), ("an old brass key", "key"), ("a bundle of old photographs", "photographs")]
MOVE = [("trudged", "trudged up the overgrown path", "walked slowly and heavily", ["ran quickly and lightly", "skipped happily along", "crawled on hands and knees"]),
        ("ventured", "ventured through a gap in the fence", "went somewhere that might be risky", ["ran away as fast as they could", "looked in through a window", "called loudly for help"]),
        ("crept", "crept slowly forward", "moved slowly and quietly", ["jumped up and down with joy", "moved noisily and quickly", "raced ahead of the others"]),
        ("clambered", "clambered over a pile of fallen branches", "climbed awkwardly, using hands and feet", ["jumped over it easily in one go", "walked all the way round it", "slid down it on their backs"]),
        ("edged", "edged closer to the doorway", "moved slowly and carefully, a little at a time", ["ran towards it as fast as possible", "marched loudly up to it", "turned away and went back"]),
        ("tiptoed", "tiptoed forward", "walked quietly on the tips of their toes", ["stamped heavily on their heels", "ran forward very fast", "hopped along on one foot"])]
LOOK = [("peered", "peered into the gloom", "looked closely, trying hard to see", ["shouted loudly into the dark", "closed both eyes tightly", "walked away without looking"]),
        ("scanned", "scanned every corner with the torch", "looked quickly across the whole area", ["switched off the torch", "drew a careful picture of", "cleaned every surface of"]),
        ("squinted", "squinted into the darkness", "looked with eyes partly closed to see better", ["smiled with wide-open eyes", "shouted as loudly as possible", "laughed with eyes shut"]),
        ("gazed", "gazed around in wonder", "looked steadily for a long time", ["glanced for just a second", "ran around in circles", "shouted out in surprise"]),
        ("rummaging", "was already rummaging through a pile of rubbish", "searching by moving things around", ["sleeping on top of the pile", "sitting quietly and watching", "throwing stones at it"])]
HOLD = [("grasped", "grasped it firmly", "took hold of it tightly", ["kicked it out of the way", "dropped it on the floor", "looked at it without touching"]),
        ("prised", "prised it free with a stick", "forced it out by levering it", ["painted it a bright colour", "threw it far away", "hid it again under the stones"]),
        ("tugged", "tugged at it with both hands", "pulled hard", ["pushed it gently away", "tapped it lightly", "stroked it softly"]),
        ("eased", "eased it out", "moved it gently and carefully", ["yanked it out roughly", "smashed it to pieces", "ignored it completely"])]
SIMS = [("The door creaked open like a groan from someone very old.", "simile", "The door was old and stiff.",
         ["The door was brand new and opened easily.", "The door was made of glass and let in the light.", "Someone old was standing behind the door."]),
        ("Silence wrapped around them like a thick blanket.", "simile", "It was completely quiet.",
         ["It was very warm, like being under a blanket.", "It was very noisy, so they covered their ears.", "They were feeling sleepy and wanted to rest."]),
        ("Dust hung in the air like a fine grey mist.", "simile", "There was a lot of dust floating in the air.",
         ["It was raining hard outside the window.", "The air was fresh, clean and easy to breathe.", "Someone had lit a fire, and smoke filled the room."]),
        ("Shadows crept across the floor towards them.", "personification", "The shadows seemed to move, making the place feel creepy.",
         ["The shadows were very small and hard to notice.", "It was a bright sunny day with no shadows at all.", "Somebody was walking slowly towards them."]),
        ("The wind moaned through the gaps in the walls.", "personification", "The wind made a low, sad, eerie sound.",
         ["The wind had stopped and the air was completely still.", "Someone was crying quietly in the next room.", "The wind was warm and gentle, like a summer breeze."]),
        ("Their torch beam trembled like a frightened animal.", "simile", "The torch was shaking because the person holding it was nervous.",
         ["The torch was very bright and lit up the whole room.", "A frightened animal was hiding somewhere in the room.", "The battery was running out, so the light flickered."])]
FEAR = [("hung back near the entrance", "nervous"), ("pulled {his} coat tightly around {him}", "uneasy"), ("glanced nervously over {his} shoulder", "nervous"),
        ("stopped and listened, hardly daring to breathe", "frightened")]
FQUOTE = ["Maybe we should go back", "I don't like this", "What if someone sees us?", "It's getting dark"]
JOY = [("{his} heart thumped with excitement", "excited"), ("{he} gasped", "amazed"), ("a huge grin spread across {his} face", "delighted"),
       ("{his} eyes widened", "amazed")]
# where each phrase makes sense: b building, a attic, o outdoors, c cave
WHERE = {"trudged": "boc", "ventured": "bo", "clambered": "bo", "edged": "ba", "scanned": "bac", "squinted": "bac", "rummaging": "ba",
         "The door cre": "ba", "Dust hung in": "ba", "The wind moa": "ba", "Their torch ": "bac", "Shadows crep": "bac"}
INSIDE = ("box", "chest", "notebook", "bottle")
ALL = ("box", "chest", "notebook", "bottle", "map", "key", "photographs")
ENDINGS = [("Inside was a hand-drawn map with a red cross beside the old well. {h} looked at {f} and grinned.",
            "They will go and search near the old well.", ["They will throw the map away and go home.", "They will go home and forget about it.", "They will draw their own map of the town."],
            "They find a map that leads somewhere new.", False, "The map shows a red cross beside the well, and {h} grins at {f}, so they are likely to go and look.", INSIDE),
           ("Just then, footsteps crunched on the path outside. Someone was coming.",
            "Someone will find them there.", ["They will find a second treasure in the dark.", "It will start to snow very heavily.", "They will both lie down and fall asleep."],
            "They hear someone coming.", True, "Footsteps outside tell us that someone is about to arrive.", ALL),
           ("A label on the back read: 'Property of Mrs Hale, Rose Cottage.' {h} knew exactly where Rose Cottage was.",
            "They will take it back to Mrs Hale at Rose Cottage.", ["They will sell it at the market on Saturday.", "They will hide it again where they found it.", "They will post it to the museum in London."],
            "They find out who it belongs to.", False, "The label names the owner, and {h} knows where she lives, so they will probably return it.", ALL),
           ("Thunder rumbled overhead, and the first fat drops of rain began to fall.",
            "They will hurry home before the storm gets worse.", ["They will sit down and have a picnic.", "They will go for a swim in the lake.", "They will lie in the sun until evening."],
            "A storm begins.", True, "Thunder and rain suggest a storm is coming, so they will probably hurry home.", ALL),
           ("Beneath it lay a second, much smaller key, tied with a red ribbon. {h} turned it over and over in {his} hand.",
            "They will look for the lock that the small key opens.", ["They will throw the key into the lake.", "They will give up and go home for tea.", "They will make a copy of the new key."],
            "They find a second key.", True, "A mysterious key suggests they will try to find what it opens.", ALL),
           ("Then, from somewhere below them, came a loud thud.",
            "They will go to find out what made the noise.", ["They will start singing to feel braver.", "They will forget about the noise at once.", "They will both lie down and fall asleep."],
            "They hear a strange noise.", True, "A sudden noise usually makes characters go and investigate.", ALL),
           ("{h} glanced at {his} watch. It was ten to six, and Mum had said to be home by six.",
            "They will hurry home with what they have found.", ["They will stay out exploring all night.", "They will hide the watch so Mum cannot see it.", "They will start exploring somewhere else."],
            "They must be home by six.", False, "They have only ten minutes to get home, so they will probably hurry home.", ALL),
           ("Then a beam of light swept across the walls. A torch was coming closer.",
            "Someone with a torch will find them.", ["They will find a second treasure in the dark.", "It will start to snow very heavily.", "They will both lie down and fall asleep."],
            "They see a torch coming closer.", True, "A torch coming closer means that someone is about to find them.", ALL),
           ("{h} tucked it carefully into {his} bag. 'Let's show Mr Patel at the museum tomorrow,' {he} said.",
            "They will take it to the museum to show Mr Patel.", ["They will throw it in the bin on the way home.", "They will bury it again where they found it.", "They will forget all about it by tomorrow."],
            "They decide to show it to someone at the museum.", False, "{h} says they will show Mr Patel at the museum tomorrow.", ALL)]
TITLES_WRONG = ["The Mystery of the Lost Puppy", "Sports Day at Oakfield School", "A Rainy Trip to the Shops", "The Birthday Cake Disaster", "My New Bike and the Big Hill"]



def _snips(paras, ans, R, k=3):
    """sentences or pairs of sentences from the text, about as long as the answer"""
    txt = re.sub(r"<[^>]+>", "", " ".join(paras))
    ss = [x.strip() for x in re.split(r"(?<=[.!?])\s+(?=[A-Z])", txt) if x.strip()]
    cands = set(ss) | {ss[i] + " " + ss[i + 1] for i in range(len(ss) - 1)}
    cands = [c for c in cands if c != ans and c not in ans and ans not in c]
    cands.sort(key=lambda c: (abs(len(c) - len(ans)), c))
    pool = cands[:8]
    R.shuffle(pool)
    return pool[:k]


def _close_len(xs, ans, k=3):
    return sorted(xs, key=lambda c: (abs(len(c) - len(ans)), c))[:k]


def summ_more(Q, S, R):
    """two more summarising forms from the paragraph summaries S (in story order)"""
    k = R.randrange(len(S))
    Q.append(("summ", "Which paragraph is mainly about this? <i>%s</i>" % S[k], cap(para(k)), [cap(para(i)) for i in range(len(S)) if i != k],
              "%s is mainly about this, so the answer is <b>%s</b>." % (cap(para(k)), cap(para(k)))))
    idx = list(range(len(S)))
    sh = idx[:]
    while sh == idx:
        R.shuffle(sh)
    lab = "ABCD"
    lst = "<br>".join("%s. %s" % (lab[j], S[sh[j]]) for j in range(len(S)))
    good = ", ".join(lab[sh.index(i)] for i in idx)
    bad = set()
    while len(bad) < 3:
        p2 = idx[:]
        R.shuffle(p2)
        b = ", ".join(lab[sh.index(i)] for i in p2)
        if b != good:
            bad.add(b)
    Q.append(("summ", "Put these events in the order they happen in the story.<br>%s" % lst, good, sorted(bad),
              "In the story: " + " → ".join(S) + " So the order is <b>%s</b>." % good))


def explore_story(R):
    h, f = R.sample(NAMES, 2)
    ph, pf = pr(h), pr(f)
    place, desc, impress, spot, dword, dmean, ttl, tag = R.choice(SETTINGS)
    obj, objn = R.choice(OBJECTS)
    ok = lambda x: tag in WHERE.get(x[0][:12], "baoc")
    mv, lk, hd, sim = R.choice([x for x in MOVE if ok(x)]), R.choice([x for x in LOOK if ok(x)]), R.choice(HOLD), R.choice([x for x in SIMS if ok(x)])
    fa, fe = R.choice(FEAR)
    fa = fill(fa, his=pf["his"], him=pf["him"])
    fq = R.choice(FQUOTE)
    jc, je = R.choice(JOY)
    jc = fill(jc, his=ph["his"], he=ph["he"])
    end = R.choice([e for e in ENDINGS if objn in e[6] and (tag in "ba" or "walls" not in e[0])])
    endt = fill(end[0], h=h, f=f, his=ph["his"], he=ph["he"])
    day = R.choice(TIME_DAY)
    paras = ["%s, %s and %s set off to explore %s. %s Together, they %s." % (day, h, f, place, desc, mv[1].replace(mv[0], "<b>%s</b>" % mv[0], 1)),
             "%s %s %s. '%s,' %s whispered. But %s %s." % (sim[0], f, fa, fq, f, h, lk[1].replace(lk[0], "<b>%s</b>" % lk[0], 1)),
             "Suddenly, %s stopped. Something was hidden %s. %s reached down and %s. It was %s! %s. Even %s forgot to be scared and hurried over to look." % (
                 h, spot, h, hd[1].replace(hd[0], "<b>%s</b>" % hd[0], 1), obj, cap(jc), f),
             endt]
    T = P(paras)
    lkw = lk[0]
    Q = []
    # 2a vocabulary
    for w, m, wr, pn in ((mv[0], mv[2], mv[3], 0), (lkw, lk[2], lk[3], 1), (hd[0], hd[2], hd[3], 2)):
        Q.append(("vocab", "In %s, what does the word <b>%s</b> mean?" % (para(pn), w), m, wr,
                  "Read the sentence again and try each choice in place of the word. Here <b>%s</b> means <b>%s</b>." % (w, m)))
    Q.append(("vocab", "In paragraph 1, which word helps to describe what %s was like?" % place, dword,
              [x for x in ("together", "explore", "set", "off") if x != dword][:3],
              "'%s' – the word <b>%s</b> describes how the place looked, %s." % (desc, dword, dmean)))
    # 2b retrieval
    Q.append(("retr", "Where did %s and %s go?" % (h, f), place, [x[0] for x in SETTINGS if x[0] != place], "The first sentence says they explored <b>%s</b>." % place))
    Q.append(("retr", "What did %s find?" % h, obj, [o for o, _ in OBJECTS if o != obj], "'It was <b>%s</b>!'" % obj))
    Q.append(("retr", "Where was the %s hidden?" % objn, spot, [x[3] for x in SETTINGS if x[3] != spot], "'Something was hidden <b>%s</b>.'" % spot))
    Q.append(("retr", "What did %s whisper?" % f, "'%s'" % fq, ["'%s'" % x for x in FQUOTE if x != fq], "%s whispered, '<b>%s</b>.'" % (f, fq)))
    Q.append(("retr", "When did the children set off?", day[0].lower() + day[1:] if not day.startswith("On ") else day[3:],
              [d[3:] if d.startswith("On ") else d[0].lower() + d[1:] for d in TIME_DAY if d != day],
              "The story begins: '<b>%s</b>, %s and %s set off…'" % (day, h, f)))
    # 2c summarising
    S = ["%s and %s set off together to go exploring." % (h, f), "%s feels nervous, but %s keeps going." % (f, h), "%s finds %s hidden %s." % (h, obj, spot),
         fill(end[3], h=h, f=f)]
    k = R.randrange(4)
    Q.append(("summ", "Which sentence best summarises %s?" % para(k), S[k], [s for i, s in enumerate(S) if i != k],
              "%s is mainly about this: <b>%s</b>" % (cap(para(k)), S[k])))
    summ_more(Q, S, R)
    Q.append(("summ", "Which would be the best title for this story?", ttl, R.sample(TITLES_WRONG, 3),
              "The whole story is about exploring %s and finding something hidden there, so <b>%s</b> fits best." % (place, ttl)))
    # 2d inference
    Q.append(("inf", "%s %s. How was %s feeling?" % (f, fa, f), fe, [e for e in EMO_FEAR_WRONG], "This action shows %s was <b>%s</b>: %s did not want to go further." % (f, fe, pf["he"])))
    Q.append(("inf", "'%s.' How did %s feel at this moment?" % (cap(jc), h), je, ["bored", "angry", "frightened", "disappointed", "sleepy"],
              "This shows that %s was <b>%s</b> about what %s had found." % (h, je, ph["he"])))
    Q.append(("inf", "Why do you think %s said, '%s'?" % (f, fq), "%s was frightened and wanted to leave." % f,
              ["%s was hungry and wanted lunch." % f, "%s was angry with %s." % (f, h), "%s had already found the %s." % (f, objn)],
              "%s whispers and holds back, which shows <b>%s is frightened and wants to leave</b>." % (f, f)))
    Q.append(("inf", "Which word best describes %s in this story?" % h, "adventurous", ["lazy", "timid", "unkind", "careless"],
              "%s keeps exploring even when %s is nervous, so %s is <b>adventurous</b>." % (h, f, ph["he"])))
    # 2e prediction
    Q.append(("pred", "What is most likely to happen next?", end[1], end[2], fill(end[5], h=h, f=f) + " So the most likely answer is <b>%s</b>" % end[1]))
    clue = re.sub(r"<[^>]+>", "", endt).strip()
    Q.append(("pred", "Which part of the story is the best clue about what will happen next?", clue, _snips(paras[:3], clue, R),
              "The last paragraph sets up what comes next: %s" % fill(end[5], h=h, f=f)))
    why = fill(end[5], h=h, f=f)
    other = _close_len([fill(e[5], h=h, f=f) for e in ENDINGS if e[1] != end[1]], why, 5)
    Q.append(("pred", "The most likely thing to happen next is that %s. Why?" % (end[1].rstrip(".")[0].lower() + end[1].rstrip(".")[1:]),
              why, R.sample(other, 3), "The clue is in the last paragraph: <b>%s</b>" % why))
    # 2f structure
    Q.append(("struct", "Which paragraph describes the setting in the most detail?", "paragraph 1", ["paragraph 2", "paragraph 3", "paragraph 4"],
              "Paragraph 1 tells us where they are and what it looks like: '%s'" % desc))
    Q.append(("struct", "Why does the writer use the short sentence 'Suddenly, %s stopped.'?" % h, "to build suspense and make the reader wonder what %s has seen" % h,
              ["to show that %s was too tired to go on" % h, "to describe the weather outside the building", "to tell us what time it was when they arrived"],
              "A short sentence slows the reader down and creates <b>suspense</b>: we want to know why %s stopped." % h))
    if end[4]:
        Q.append(("struct", "Why does the writer end the story with: '%s'" % endt, "to leave the reader wondering what will happen next",
                  ["to explain everything that happened in the story", "to describe what the characters look like", "to tell us that the adventure is completely over"],
                  "Ending on a moment of suspense (a <b>cliffhanger</b>) keeps the reader wondering what will happen next."))
    Q.append(("struct", "In which paragraph does %s find the %s?" % (h, objn), "paragraph 3", ["paragraph 1", "paragraph 2", "paragraph 4"],
              "Paragraph 3 begins with 'Suddenly, %s stopped' and then tells us what %s found." % (h, ph["he"])))
    # 2g language
    Q.append(("lang", "'%s' What does this sentence suggest?" % sim[0], sim[2], sim[3], "The writer compares it to something else to help us picture it: <b>%s</b>" % sim[2]))
    Q.append(("lang", "'%s' Which technique does the writer use?" % sim[0], sim[1], [x for x in ("simile", "personification", "alliteration", "a rhetorical question") if x != sim[1]],
              ("It compares two things using 'like', so it is a <b>simile</b>." if sim[1] == "simile" else
               "It describes something that is not alive as if it were doing a human action, so it is <b>personification</b>.")))
    Q.append(("lang", "'%s' What impression does this give of %s?" % (desc, place), "It is %s." % impress, ["It is %s." % x for x in IMPRESS_WRONG],
              "Words such as '%s' make the place seem <b>%s</b>." % (dword, impress)))
    # 2h comparison
    Q.append(("comp", "How is %s different from %s in this story?" % (h, f), "%s is keen to explore, but %s is nervous." % (h, f),
              ["%s is braver than %s." % (f, h), "%s wants to go home, but %s wants to stay." % (h, f), "They are both too frightened to go in."],
              "%s %s, while %s %s. So <b>%s is keen to explore, but %s is nervous</b>." % (h, lk[1], f, fa, h, f)))
    Q.append(("comp", "How do %s's feelings change during the story?" % f, "%s is nervous at first, but becomes excited when %s finds something." % (f, h),
              ["%s is excited at first, but becomes bored when nothing is found." % f, "%s feels calm and relaxed all the way through the story." % f, "%s is angry at first, but becomes sleepy as it gets late." % f],
              "At first %s %s, but in paragraph 3 '%s forgot to be scared and hurried over to look'." % (f, fa, f)))
    Q.append(("comp", "How is the mood of paragraph 2 different from the mood of paragraph 3?", "Paragraph 2 is tense; paragraph 3 is exciting.",
              ["Paragraph 2 is happy; paragraph 3 is sad.", "Paragraph 2 is exciting; paragraph 3 is boring.", "They are exactly the same."],
              "In paragraph 2, %s is scared and whispering, which is <b>tense</b>. In paragraph 3, they find something, which is <b>exciting</b>." % f))
    return T, Q


# ============================================================ story B: an event
EVENTS = [("the school talent show", "practising {his} song every evening", "the stage", "{He} sang every note clearly, just as {he} had practised", "gold star badge",
           "forgot the words of the second verse"),
          ("the swimming gala", "training at the pool every morning", "the edge of the pool", "{He} swam smoothly, just as {he} had practised, and kept a steady pace", "medal",
           "set off far too fast and was exhausted by the last length"),
          ("the cross-country race", "running round the park every weekend", "the starting line", "{He} ran at a steady pace, just as {he} had practised, saving energy for the hill", "medal",
           "sprinted at the start and had to walk up the hill"),
          ("the spelling bee", "testing {him}self on tricky words every night", "the front of the hall", "{He} spelled each word slowly and carefully, just as {he} had practised", "certificate",
           "rushed and spelled 'necessary' with two c's"),
          ("the baking competition", "baking a cake every Saturday", "the judges' table", "{He} weighed everything carefully, just as {he} had practised", "blue rosette",
           "rushed, and the cake sank in the middle"),
          ("the chess tournament", "playing chess with Grandpa every afternoon", "the chess table", "{He} thought carefully before every move, just as {he} had practised", "small silver cup",
           "rushed and lost a queen in the first five moves")]
NERV = [("{his} knees felt like jelly", "simile", "{He} felt weak and wobbly because {he} was so nervous.",
         ["{His} knees were cold because {he} was wearing shorts.", "{He} had hurt {his} knees while practising.", "{He} was hungry and wanted something to eat."]),
        ("{his} heart pounded like a drum", "simile", "{His} heart was beating very fast and hard because {he} was nervous.",
         ["{He} was playing the drums in a band.", "{He} was feeling calm, relaxed and sleepy.", "{He} could hear loud music from the hall."]),
        ("butterflies fluttered in {his} stomach", "metaphor", "{He} had a nervous, fluttery feeling inside.",
         ["{He} had eaten something that made {him} feel sick.", "{He} was feeling hungry because {he} had missed lunch.", "{He} was watching butterflies in the garden."]),
        ("the minutes crawled by", "personification", "The time seemed to pass very slowly while {he} waited.",
         ["The clock on the wall had stopped working.", "Time passed very quickly because {he} was having fun.", "An insect was crawling slowly across the clock."])]
VFEEL = [("apprehensive", "worried about what might happen", ["very excited about what would happen", "extremely bored and wanting to leave", "fast asleep before it started"]),
         ("determined", "having made up {his} mind not to give up", ["ready to give up and go home", "very sleepy after a long day", "feeling unwell and wanting to rest"]),
         ("composed", "calm and in control", ["shaking with fear and unable to move", "very angry with everyone else", "crying because things went wrong"]),
         ("resolute", "firm and not willing to give up", ["confused about what to do", "careless and not paying attention", "not interested in winning at all"])]
BOAST = ["'This will be easy,' {r} boasted. 'I win every year.'", "'I don't even need to practise,' {r} bragged.", "'You may as well go home,' {r} said with a smirk. 'I'm going to win.'"]
RESULT = [("first", "relieved and proud"), ("second", "proud"), ("first", "overjoyed")]
EV_END = [("A poster on the wall said that the county final would be held next month. {h} smiled and picked up a leaflet.",
           "{h} will take part in the county final.", ["{h} will never enter a competition again.", "{h} will throw the leaflet away at home.", "{h} will forget all about it by next week."],
           "{h} picks up a leaflet about the county final, so {he} will probably take part."),
          ("On the way out, {r} tapped {h} on the shoulder. 'Could you help me practise for next year?' {rhe} asked quietly.",
           "{h} will help {r} to practise.", ["{h} and {r} will have an argument.", "{r} will win next year without practising.", "{h} will move to another school."],
           "{r} asks for help, and {h} has been kind, so {h} will probably help {rhim}."),
          ("That night, {h} pinned the {prize} above {his} bed and opened a new notebook. On the first page {he} wrote: 'Next year's plan'.",
           "{h} will start practising for next year's {event}.", ["{h} will stop practising for good.", "{h} will give the {prize} away to {r}.", "{h} will tear up the new notebook."],
           "Starting 'Next year's plan' shows that {h} will keep practising.")]


def event_story(R):
    h, r = R.sample(NAMES, 2)
    ph, pr_ = pr(h), pr(r)
    event, prac, venue, perf, prize, rfail = R.choice(EVENTS)
    prac = fill(prac, his=ph["his"], him=ph["him"])
    weeks = R.choice(["three", "four", "five", "six", "eight"])
    nv = R.choice(NERV)
    nvt = fill(nv[0], his=ph["his"], he=ph["he"])
    vf = R.choice(VFEEL)
    bo = fill(R.choice(BOAST), r=r)
    place, emo = R.choice(RESULT)
    end = R.choice(EV_END)
    kw = dict(h=h, r=r, his=ph["his"], he=ph["he"], He=ph["He"], His=ph["His"], him=ph["him"], rhe=pr_["he"], rhim=pr_["him"], prize=prize, event=event.replace("the ", "", 1))
    endt = fill(end[0], **kw)
    paras = ["For %s weeks, %s had been %s. Now the day of %s had finally arrived." % (weeks, h, prac, event),
             "As %s waited by %s, %s. %s %s had hardly practised at all." % (h, venue, nvt, bo, r),
             "When it was %s's turn, %s took a deep breath. %s felt <b>%s</b>. %s. %s, however, %s." % (
                 h, ph["he"], ph["He"], vf[0], fill(perf, He=ph["He"], he=ph["he"]), r, rfail),
             "At the end, the judge announced that %s had come %s. %s was %s. 'Well done,' %s mumbled, staring at %s shoes." % (h, place, h, emo, r, pr_["his"]),
             endt]
    T = P(paras)
    Q = []
    Q.append(("vocab", "In paragraph 3, what does the word <b>%s</b> mean?" % vf[0], fill(vf[1], his=ph["his"]), [fill(x, his=ph["his"]) for x in vf[2]],
              "Use the clues in the sentences around it: <b>%s</b> means <b>%s</b>." % (vf[0], fill(vf[1], his=ph["his"]))))
    Q.append(("vocab", "In paragraph 4, which word tells us that %s spoke quietly and unclearly?" % r, "mumbled", ["announced", "staring", "judge"],
              "To <b>mumble</b> is to speak quietly without opening your mouth properly."))
    Q.append(("retr", "How long had %s been practising?" % h, "%s weeks" % weeks, ["%s weeks" % w for w in ("two", "three", "four", "five", "six", "eight", "ten") if w != weeks],
              "'For <b>%s weeks</b>, %s had been %s.'" % (weeks, h, prac)))
    Q.append(("retr", "What place did %s come?" % h, place, [x for x in ("first", "second", "third", "last") if x != place], "The judge announced that %s had come <b>%s</b>." % (h, place)))
    Q.append(("retr", "What went wrong for %s?" % r, "%s %s." % (pr_["He"], rfail), ["%s %s." % (pr_["He"], e[5]) for e in EVENTS if e[5] != rfail][:4],
              "'%s, however, <b>%s</b>.'" % (r, rfail)))
    Q.append(("retr", "What event is the story about?", event, [e[0] for e in EVENTS if e[0] != event], "The first paragraph says the day of <b>%s</b> had arrived." % event))
    S = ["%s has practised hard for %s." % (h, event), "%s is nervous, but %s is very confident." % (h, r), "%s does well, but %s makes mistakes." % (h, r),
         "%s comes %s, and %s is not pleased." % (h, place, r)]
    k = R.randrange(4)
    Q.append(("summ", "Which sentence best summarises %s?" % para(k), S[k], [s for i, s in enumerate(S) if i != k], "%s is mainly about this: <b>%s</b>" % (cap(para(k)), S[k])))
    summ_more(Q, S, R)
    Q.append(("summ", "What is the main message of this story?", "Hard work and practice pay off.",
              ["Winning is the only thing that matters.", "You should never enter competitions.", "Being confident is all you need."],
              "%s practised for weeks and did well; %s boasted, did not practise and made mistakes. The message is that <b>hard work pays off</b>." % (h, r)))
    Q.append(("inf", "'%s' What does this suggest about %s?" % (bo, r), "%s is overconfident." % r,
              ["%s is shy and quiet." % r, "%s has practised very hard." % r, "%s is worried about losing." % r],
              "Boasting that %s will win without practising shows that %s is <b>overconfident</b>." % (pr_["he"], r)))
    Q.append(("inf", "Why do you think %s stared at %s shoes when %s said 'Well done'?" % (r, pr_["his"], pr_["he"]), "%s felt embarrassed after boasting." % r,
              ["%s had new shoes." % r, "%s was very proud of %s." % (r, pr_["him"] + "self"), "%s was looking for something %s had dropped." % (r, pr_["he"])],
              "After boasting and then losing, %s probably felt <b>embarrassed</b>, so %s could not look at %s." % (r, pr_["he"], h)))
    Q.append(("inf", "Which word best describes %s?" % h, "hard-working", ["lazy", "boastful", "careless", "rude"],
              "%s practised for %s weeks, so %s is <b>hard-working</b>." % (h, weeks, ph["he"])))
    Q.append(("pred", "What is most likely to happen next?", fill(end[1], **kw), [fill(x, **kw) for x in end[2]], fill(end[3], **kw)))
    clue = re.sub(r"<[^>]+>", "", endt).strip()
    Q.append(("pred", "Which part of the story is the best clue about what will happen next?", clue, _snips(paras[:4], clue, R), fill(end[3], **kw)))
    a1 = fill(end[1], **kw).rstrip(".")
    Q.append(("pred", "The most likely thing to happen next is: %s. Why?" % a1, fill(end[3], **kw),
              _close_len([fill(e[3], **kw) for e in EV_END if e[1] != end[1]], fill(end[3], **kw)), fill(end[3], **kw)))
    Q.append(("struct", "Why does the writer tell us about %s's practice in the first paragraph?" % h, "to show how hard %s has worked before the big day" % h,
              ["to describe the weather on the day of %s" % event, "to introduce the judge before the result", "to explain the rules of %s" % event],
              "Telling us about the practice at the start helps us understand <b>how hard %s has worked</b>, so the ending makes sense." % h))
    Q.append(("struct", "In which paragraph do we find out the result?", "paragraph 4", ["paragraph 1", "paragraph 2", "paragraph 3"],
              "Paragraph 4 begins: 'At the end, the judge announced…'"))
    Q.append(("lang", "'%s' What does this suggest?" % cap(nvt), fill(nv[2], **kw), [fill(x, **kw) for x in nv[3]],
              "This is a %s. It shows that <b>%s</b>" % (nv[1], fill(nv[2], **kw)[0].lower() + fill(nv[2], **kw)[1:])))
    Q.append(("lang", "Which word in paragraph 2 tells us that %s was not taking %s seriously?" % (r, event), "hardly", ["walked", "finally", "arrived"],
              "'%s had <b>hardly</b> practised at all' – hardly means almost not." % r))
    Q.append(("comp", "How is %s different from %s?" % (h, r), "%s practised a lot, but %s hardly practised at all." % (h, r),
              ["%s was more confident than %s before the start." % (h, r), "%s practised much more than %s did." % (r, h), "They both practised hard and made lots of mistakes."],
              "%s practised for %s weeks, while '%s had hardly practised at all'." % (h, weeks, r)))
    Q.append(("comp", "How do %s's feelings at the start compare with %s feelings at the end?" % (h, ph["his"]), "%s is nervous at the start and %s at the end." % (h, emo),
              ["%s is %s at the start and nervous at the end." % (h, emo), "%s feels the same all the way through." % h, "%s is bored at the start and angry at the end." % h],
              "At the start '%s'. At the end, '%s was %s'." % (nvt, h, emo)))
    Q.append(("comp", "How is %s at the start of the story different from %s at the end?" % (r, r), "%s is boastful at the start, but embarrassed at the end." % r,
              ["%s is shy at the start, but boastful at the end." % r, "%s is the same all the way through." % r, "%s is nervous at the start, but proud at the end." % r],
              "At the start %s says '%s'. At the end %s mumbles 'Well done', staring at %s shoes." % (r, bo.split("'")[1], pr_["he"], pr_["his"])))
    return T, Q


# ============================================================ information texts (real facts, written for this site)
ANIMALS = [
    dict(n="hedgehog", pl="hedgehogs", where="gardens, parks, hedgerows and the edges of woods", eat="beetles, caterpillars, worms and slugs",
         home="a nest of leaves", young="hoglets", special="When it is scared, a hedgehog rolls into a tight ball so that its thousands of sharp spines stick out.",
         sp="it rolls into a ball", vw=("nocturnal", "active at night and asleep in the day", ["active in the day", "living in water", "eating only plants"]),
         vsent="Hedgehogs are <b>nocturnal</b>, so you are most likely to see one after dark.",
         winter="In winter, food is hard to find, so hedgehogs hibernate until spring.",
         inf=("Why do hedgehogs eat as much as they can in autumn?", "to build up fat to live on while they hibernate", ["because they are always hungry in autumn", "to grow more spines", "because food tastes better in autumn"]),
         lang=("The writer calls hedgehogs 'a gardener's best friend'. Why?", "because they eat slugs and other garden pests", ["because they plant flowers", "because they are friendly to people", "because they live in sheds"]),
         praise="They are a gardener's best friend, because they eat the slugs that munch through vegetables."),
    dict(n="red fox", pl="red foxes", where="woods, farmland and even busy towns", eat="rabbits, mice, birds, insects, fruit and scraps from bins",
         home="an underground den called an earth", young="cubs", special="A fox wraps its long, bushy tail around its body like a scarf to keep warm.",
         sp="it wraps its tail around itself", vw=("omnivore", "an animal that eats both plants and animals", ["an animal that eats only meat", "an animal that sleeps all winter", "an animal that lives in trees"]),
         vsent="The red fox is an <b>omnivore</b>: it will eat almost anything it can find.",
         winter="Foxes do not hibernate. In winter they hunt for whatever food they can find.",
         inf=("Why are red foxes able to live in busy towns?", "because they can eat scraps that people throw away", ["because they are afraid of the countryside", "because they hibernate in houses", "because they only eat fruit"]),
         lang=("The writer says a fox's tail is 'like a scarf'. What does this suggest?", "The tail keeps the fox warm.", ["The tail is made of wool.", "The fox wears clothes.", "The tail is very short."]),
         praise="They are clever and adaptable, which is why they have done so well in our towns."),
    dict(n="barn owl", pl="barn owls", where="farmland, grassland and the edges of fields", eat="voles, mice and shrews",
         home="an old barn or a hollow tree", young="owlets", special="Its heart-shaped face collects sound, helping it to hear a mouse moving under the grass.",
         sp="its face helps it to hear", vw=("predator", "an animal that hunts and eats other animals", ["an animal that is hunted", "an animal that eats only seeds", "a kind of nest"]),
         vsent="The barn owl is a skilful <b>predator</b> that hunts small mammals.",
         winter="Barn owls stay in Britain all year, but deep snow makes it very hard for them to catch food.",
         inf=("Why is deep snow a problem for barn owls?", "because the mice and voles are hidden under the snow", ["because their feathers turn white", "because they cannot fly in cold air", "because they hibernate"]),
         lang=("The writer describes the barn owl as 'a silent ghost'. What does this suggest?", "It flies so quietly that it is hard to notice.", ["It is not a real bird.", "It makes a lot of noise.", "It only comes out on Halloween."]),
         praise="Gliding low over the fields at dusk, it looks like a silent ghost."),
    dict(n="otter", pl="otters", where="rivers, lakes and rocky coasts", eat="mainly fish, as well as frogs and crabs",
         home="a den by the water called a holt", young="cubs", special="Its thick fur traps tiny bubbles of air, which keep its skin dry and warm in cold water.",
         sp="its fur keeps it dry", vw=("habitat", "the natural home of an animal or plant", ["a kind of food", "a type of fur", "a baby animal"]),
         vsent="A clean, quiet river is the perfect <b>habitat</b> for an otter.",
         winter="Otters do not hibernate. They keep hunting in the water all through the winter.",
         inf=("Why do otters need clean rivers?", "because they need plenty of fish to eat", ["because they drink only clean water", "because they cannot swim in dirty water", "because they build their homes out of fish"]),
         lang=("The writer describes otters 'tumbling and twisting' in the water. What does this suggest?", "They are playful and move easily in the water.", ["They are hurt.", "They are afraid of water.", "They are very slow swimmers."]),
         praise="Watching otters tumbling and twisting through the water is a magical sight."),
    dict(n="badger", pl="badgers", where="woods and the fields around them", eat="mostly earthworms, as well as fruit, bulbs and insects",
         home="a network of underground tunnels called a sett", young="cubs", special="Its strong front claws are perfect for digging.",
         sp="it has strong claws for digging", vw=("burrow", "dig a hole or tunnel in the ground", ["climb a tree", "build a nest of twigs", "swim underwater"]),
         vsent="Badgers <b>burrow</b> deep into the earth to make their homes.",
         winter="In very cold weather, badgers stay underground and sleep for long periods, but they do not truly hibernate.",
         inf=("Why do badgers need strong front claws?", "to dig their tunnels and find worms", ["to climb tall trees", "to catch fish", "to fight off owls"]),
         lang=("The writer calls a badger's sett 'an underground city'. What does this suggest?", "It is a big network of tunnels and rooms.", ["Lots of people live there.", "It has shops and roads.", "It is above the ground."]),
         praise="Some setts are so large and old that they are like an underground city."),
    dict(n="puffin", pl="puffins", where="the open sea for most of the year, and rocky cliffs and islands in spring and summer", eat="small fish such as sand eels",
         home="a burrow in the soil at the top of a cliff", young="pufflings", special="It can carry a row of fish in its beak, held in place by its rough tongue.",
         sp="it can carry many fish in its beak", vw=("colony", "a large group of animals living together", ["a single animal", "a type of fish", "a nest made of mud"]),
         vsent="Puffins nest together in a huge, noisy <b>colony</b>.",
         winter="In winter, puffins live far out at sea and do not come to land at all.",
         inf=("Why do puffins come to the cliffs in spring and summer?", "to nest and raise their young", ["to hibernate", "to escape from the fish", "because the sea freezes"]),
         lang=("The writer calls puffins 'clowns of the sea'. Why?", "because their colourful beaks and waddling walk make them look funny", ["because they live in circuses", "because they are very scary", "because they are grey"]),
         praise="With their bright beaks and waddling walk, puffins are often called the clowns of the sea."),
    dict(n="swallow", pl="swallows", where="farmland near water, where there are plenty of flying insects", eat="insects, which they catch while flying",
         home="a cup-shaped nest of mud, often inside a barn", young="chicks", special="Its long, forked tail helps it to twist and turn quickly in the air.",
         sp="its forked tail helps it to turn", vw=("migrate", "travel a long way to another place at a certain time of year", ["sleep through the winter", "build a nest", "change colour"]),
         vsent="Every autumn, swallows <b>migrate</b> thousands of miles to southern Africa.",
         winter="Swallows spend the winter in southern Africa, where there are still plenty of insects, and return to Britain in spring.",
         inf=("Why do swallows leave Britain in autumn?", "because there are fewer insects to eat in the cold", ["because they do not like rain", "because their nests fall down", "because they want to see Africa"]),
         lang=("The writer says swallows 'stitch the sky'. What does this suggest?", "They dart backwards and forwards very quickly.", ["They are sewing clothes.", "They fly slowly in straight lines.", "They damage the sky."]),
         praise="On summer evenings, swallows swoop over the fields, seeming to stitch the sky together."),
    dict(n="red squirrel", pl="red squirrels", where="pine forests, mostly in Scotland and a few other parts of Britain", eat="seeds from pine cones, nuts, berries and fungi",
         home="a round nest of twigs called a drey", young="kittens", special="In winter it grows long tufts of fur on the tips of its ears.",
         sp="it grows tufts on its ears", vw=("endangered", "in danger of disappearing for ever", ["very common", "very large", "able to fly"]),
         vsent="In many places the red squirrel is now <b>endangered</b>, because grey squirrels compete for food and spread a disease.",
         winter="Red squirrels do not hibernate. In autumn they bury nuts and seeds so that they have food for the winter.",
         inf=("Why do red squirrels bury nuts in autumn?", "so that they have food in winter", ["to grow new trees on purpose", "because they do not like nuts", "to hide them from foxes for ever"]),
         lang=("The writer calls the squirrel 'a flash of copper'. What does this suggest?", "It is reddish-brown and moves very quickly.", ["It is made of metal.", "It is very slow.", "It is bright blue."]),
         praise="If you are lucky, you might see a flash of copper as one leaps between the branches."),
]
SUBS = ["Where does it live?", "What does it eat?", "Amazing fact", "Winter"]


def info_text(R):
    a = R.choice(ANIMALS)
    N, NP = a["n"], a["pl"]
    title = "The %s" % " ".join(w.capitalize() for w in N.split())
    sec = [("Where does it live?", "%s live in %s. %s" % (cap(NP), a["where"], a["vsent"])),
           ("What does it eat?", "%s eat %s. %s" % (cap(NP), a["eat"], a["praise"])),
           ("Amazing fact", a["special"]),
           ("Winter", a["winter"])]
    intro = "%s make their homes in %s, and their young are called %s." % (cap(NP), a["home"], a["young"])
    T = "<span class='pas'><b>%s</b><br>%s<br><br>%s</span>" % (title, intro, "<br><br>".join("<b>%s</b><br>%s" % s for s in sec))
    others = [x for x in ANIMALS if x is not a]
    Q = []
    vw, vm, vwr = a["vw"]
    Q.append(("vocab", "'%s' What does <b>%s</b> mean?" % (a["vsent"].replace("<b>", "").replace("</b>", ""), vw), vm, vwr,
              "Use the rest of the sentence to help you: <b>%s</b> means <b>%s</b>." % (vw, vm)))
    Q.append(("retr", "What do %s eat?" % NP, a["eat"], [x["eat"] for x in R.sample(others, 3)], "Under 'What does it eat?': %s eat <b>%s</b>." % (NP, a["eat"])))
    Q.append(("retr", "What are young %s called?" % NP, a["young"], sorted({x["young"] for x in others if x["young"] != a["young"]}),
              "The introduction says their young are called <b>%s</b>." % a["young"]))
    Q.append(("retr", "Where do %s make their homes?" % NP, "in " + a["home"], ["in " + x["home"] for x in R.sample(others, 3)],
              "'%s make their homes in <b>%s</b>.'" % (cap(NP), a["home"])))
    Q.append(("retr", "Where do %s live?" % NP, a["where"], [x["where"] for x in R.sample(others, 3)], "Under 'Where does it live?': <b>%s</b>." % a["where"]))
    k = R.randrange(4)
    SUMM = {"Where does it live?": "where %s can be found" % NP, "What does it eat?": "the food %s eat" % NP,
            "Amazing fact": "a surprising feature of the %s" % N, "Winter": "how %s cope with winter" % NP}
    Q.append(("summ", "What is the section '%s' mainly about?" % sec[k][0], SUMM[sec[k][0]], [v for kk, v in SUMM.items() if kk != sec[k][0]],
              "Read the section: it is mainly about <b>%s</b>." % SUMM[sec[k][0]]))
    Q.append(("summ", "Which sentence best sums up the whole text?", "It gives facts about how %s live." % NP,
              ["It tells a story about a %s." % N, "It persuades you to buy a %s." % N, "It explains how to look after a pet %s." % N],
              "The text is non-fiction with subheadings, so it is <b>information about %s</b>." % NP))
    q, ans, wr = a["inf"]
    Q.append(("inf", q, ans, wr, "The text does not say this directly, but the clues let us work it out: <b>%s</b>." % ans))
    Q.append(("struct", "Why has the writer used subheadings such as '%s'?" % sec[k][0], "to help the reader find information quickly",
              ["to tell a story in the right order", "to make the text rhyme", "to show what the characters are saying"],
              "Subheadings split an information text into sections, so readers can <b>find what they need quickly</b>."))
    want = R.choice(("what %s eat" % NP, "where %s live" % NP, "what %s do in winter" % NP, "something surprising about %s" % NP))
    sub = {"what %s eat" % NP: "What does it eat?", "where %s live" % NP: "Where does it live?", "what %s do in winter" % NP: "Winter",
           "something surprising about %s" % NP: "Amazing fact"}[want]
    Q.append(("struct", "Under which subheading would you look to find %s?" % want, sub, [s for s in SUBS if s != sub],
              "The subheading <b>%s</b> tells you what that section is about." % sub))
    q, ans, wr = a["lang"]
    Q.append(("lang", q, ans, wr, "The writer uses this phrase to help us picture the animal: <b>%s</b>" % ans))
    Q.append(("retr", "According to the text, what do %s do in winter?" % NP, a["winter"], [x["winter"] for x in R.sample(others, 3)],
              "The 'Winter' section says: <b>%s</b>" % a["winter"]))
    return T, Q


# ============================================================ diary entries
TRIPS = [("the castle", "the dungeons", "a toy sword", "climbed the narrow spiral staircase to the top of the tower"),
         ("the science museum", "the space gallery", "a model rocket", "tried on a real astronaut's helmet"),
         ("the seaside", "the rock pools", "a stick of rock", "found a crab hiding under some seaweed"),
         ("the zoo", "the reptile house", "a toy penguin", "watched the penguins being fed"),
         ("the farm", "the lambing shed", "a jar of honey", "bottle-fed a tiny lamb"),
         ("the aquarium", "the shark tunnel", "a shark keyring", "watched a ray glide right over my head")]
HYPER = [("the car journey took about a hundred years", "The journey felt very long and boring.", ["The journey really took a hundred years.", "The journey was very short.", "The car broke down."]),
         ("the queue was a mile long", "There were a lot of people waiting.", ["The queue was exactly one mile.", "Nobody was waiting.", "They had to run a mile."]),
         ("I could have eaten a horse", "I was extremely hungry.", ["I wanted to eat a horse.", "I was not hungry at all.", "I was feeling ill."]),
         ("my feet were killing me", "My feet hurt a lot.", ["My feet were in danger.", "My feet felt fine.", "I had lost my shoes."])]
MONTHS = ["March", "April", "May", "June", "July", "August", "October"]


def diary(R):
    trip, best, buy, act = R.choice(TRIPS)
    hy = R.choice(HYPER)
    who = R.choice(["Mum", "Dad", "Gran", "my aunt", "Grandpa"])
    sib = R.choice(["my little brother", "my big sister", "my cousin", "my best friend"])
    d = R.randint(2, 28)
    mo = R.choice(MONTHS)
    dt = "Saturday %d%s %s" % (d, "th" if 10 <= d % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(d % 10, "th"), mo)
    paras = ["<b>%s</b>" % dt,
             "Today %s took me and %s to %s. Honestly, I did not want to go. I thought it would be boring, and %s." % (who, sib, trip, hy[0]),
             "But I was wrong. First we explored %s, which was the best part of the whole day. Then I %s. I could hardly believe it!" % (best, act),
             "Before we left, I spent my pocket money on %s. I am going to keep it on my shelf so that I always remember today. I hope we can go again soon." % buy]
    T = P(paras)
    Q = []
    Q.append(("vocab", "'I could hardly believe it!' What does this tell you?", "I was amazed.", ["I did not believe in it.", "I could not see it.", "I was bored."],
              "Saying you can hardly believe something shows you are <b>amazed</b> or very surprised."))
    Q.append(("retr", "Who took the writer on the trip?", who if who[0].isupper() else who.replace("my ", "the writer's "),
              [x if x[0].isupper() else x.replace("my ", "the writer's ") for x in ["Mum", "Dad", "Gran", "my aunt", "Grandpa"] if x != who],
              "'Today <b>%s</b> took me and %s to %s.'" % (who, sib, trip)))
    Q.append(("retr", "What did the writer buy?", buy, [t[2] for t in TRIPS if t[2] != buy], "'I spent my pocket money on <b>%s</b>.'" % buy))
    Q.append(("retr", "Which part did the writer like best?", best, [t[1] for t in TRIPS if t[1] != best], "'First we explored <b>%s</b>, which was the best part.'" % best))
    Q.append(("summ", "Which sentence best summarises this diary entry?", "The writer expected a boring trip but had a wonderful day.",
              ["The writer had a boring day and wants to stay at home.", "The writer got lost on a trip.", "The writer spent the day shopping."],
              "The writer did not want to go but enjoyed it so much that they want to go again: <b>they expected a boring trip but had a wonderful day</b>."))
    Q.append(("inf", "How did the writer feel about the trip at the end of the day?", "delighted", ["bored", "angry", "frightened", "jealous"],
              "The writer wants to remember the day and hopes to go again, so they were <b>delighted</b>."))
    Q.append(("inf", "Why will the writer keep %s on the shelf?" % buy, "to remember the happy day", ["because it is broken", "because it is too big to carry", "to sell it later"],
              "'So that I always remember today' – it will remind them of <b>a happy day</b>."))
    Q.append(("struct", "How can you tell that this text is a diary entry?", "It has a date and is written in the first person (I, me, my).",
              ["It has subheadings, a fact box and a glossary.", "It has a numbered list of instructions to follow.", "It is written in short verses that rhyme."],
              "Diary entries are dated and written in the <b>first person</b> about the writer's own day."))
    Q.append(("struct", "Why does paragraph 3 begin with 'But I was wrong'?", "to show that the writer's feelings changed",
              ["to start a completely new story", "to give the reader an instruction", "to describe the weather that day"],
              "'But' signals a change: the writer's <b>feelings changed</b> from expecting boredom to enjoying the day."))
    Q.append(("lang", "The writer says '%s'. What does this mean?" % hy[0], hy[1], hy[2], "This is an exaggeration (hyperbole): <b>%s</b>" % hy[1]))
    Q.append(("comp", "How are the writer's feelings at the start different from the end?", "At the start they expected to be bored; at the end they want to go again.",
              ["At the start they were excited; at the end they were bored.", "They felt bored all day.", "At the start they were angry; at the end they were frightened."],
              "'I did not want to go' (start) compared with 'I hope we can go again soon' (end)."))
    Q.append(("pred", "What is the writer most likely to do next time a trip to %s is suggested?" % trip, "agree happily to go",
              ["refuse to go", "pretend to be ill", "stay in the car"],
              "The writer says 'I hope we can go again soon', so they would probably <b>agree happily</b>."))
    return T, Q


# ============================================================ poems (written for this site)
POEMS = [
    ("Fog", ["The fog came creeping up the lane,", "it swallowed hedge and gate,", "it licked the windows, grey and cold,", "and settled down to wait.",
             "", "By morning, sun had chased it off;", "it slunk across the hill,", "and left the cobwebs strung with pearls,", "and everything was still."],
     [("vocab", "In the poem, what does <b>slunk</b> mean?", "moved away quietly, as if ashamed", ["jumped up happily", "ran very fast", "shouted loudly"],
       "The fog has been 'chased off' by the sun, so it <b>moves away quietly, as if ashamed</b>."),
      ("lang", "'it swallowed hedge and gate' What does this suggest?", "The fog was so thick that the hedge and gate disappeared.",
       ["The fog ate the hedge.", "The hedge and gate were damaged.", "The fog was thin and light."], "The fog hides things completely, as if it has <b>swallowed</b> them."),
      ("lang", "Which technique is used in 'it licked the windows'?", "personification", ["simile", "alliteration", "rhyme"],
       "The fog is described doing a human or animal action, so this is <b>personification</b>."),
      ("lang", "What are the 'pearls' on the cobwebs?", "drops of water left by the fog", ["real jewels", "spiders", "snowflakes"],
       "The fog leaves tiny drops of water that shine <b>like pearls</b>."),
      ("struct", "How is the second verse different from the first?", "The first verse is about the fog arriving; the second is about it leaving.",
       ["Both verses are about the fog arriving in the lane.", "The second verse is about a storm that comes at night.", "The first verse is about the sun; the second is about the fog."], "Verse 1: 'came creeping'. Verse 2: 'sun had chased it off'."),
      ("retr", "What chased the fog away?", "the sun", ["the wind", "the rain", "a dog"], "'By morning, <b>sun</b> had chased it off.'"),
      ("inf", "How does the poet make the fog seem?", "like a sneaky creature", ["like a friendly visitor", "like a loud machine", "like a warm blanket"],
       "Words such as 'creeping', 'swallowed', 'licked' and 'slunk' make the fog seem <b>like a sneaky creature</b>.")]),
    ("The Old Oak", ["Three hundred years the oak has stood", "beside the village green;", "it watched the carts become the cars,", "and all the years between.",
                     "", "It shelters children in the rain,", "it shades the cows in June;", "at night its branches, black as ink,", "reach out to touch the moon."],
     [("retr", "How long has the oak stood by the green?", "three hundred years", ["thirty years", "a hundred years", "one thousand years"], "'<b>Three hundred years</b> the oak has stood.'"),
      ("inf", "What does 'it watched the carts become the cars' tell us?", "The tree has been there while transport changed over a very long time.",
       ["The tree can see.", "The tree is next to a car park.", "Carts were turned into cars by the tree."], "Carts were used long ago, before cars, so the tree is <b>very old</b>."),
      ("lang", "Which technique is used in 'black as ink'?", "simile", ["personification", "alliteration", "onomatopoeia"],
       "It compares the branches to ink using 'as', so it is a <b>simile</b>."),
      ("lang", "'reach out to touch the moon' What does this suggest about the tree?", "It is very tall.", ["It is very small.", "It is falling down.", "It is made of silver."],
       "Branches that seem to touch the moon suggest the tree is <b>very tall</b>."),
      ("vocab", "In the poem, what does <b>shelters</b> mean?", "protects from the weather", ["frightens", "climbs on", "throws away"],
       "The oak stands over the children 'in the rain', so it <b>protects them from the weather</b>."),
      ("summ", "What is the poem mainly about?", "an old tree that has been part of village life for centuries",
       ["a family moving house", "a storm that knocks down a tree", "how to plant an oak"], "The poem describes the oak's long life beside the village green."),
      ("struct", "Which lines in the first verse rhyme?", "green and between", ["stood and cars", "oak and carts", "years and green"], "'green' (line 2) rhymes with 'between' (line 4).")]),
    ("Night Train", ["Clackety-clack, clackety-clack,", "the night train hurries down the track;", "past sleeping farms and silent towns,", "past rivers, woods and moonlit downs.",
                     "", "Inside, the passengers lie still,", "they do not see the misty hill;", "but I am wide awake, and there", "the whole wide world rolls past my chair."],
     [("lang", "Why does the poet repeat 'clackety-clack'?", "to copy the rhythm and sound of the train", ["to show the train has stopped", "because the poet forgot", "to make the poem quieter"],
       "'Clackety-clack' is <b>onomatopoeia</b>, and repeating it copies the <b>steady rhythm of the train</b>."),
      ("lang", "Which technique is 'clackety-clack'?", "onomatopoeia", ["simile", "metaphor", "personification"], "A word that sounds like the noise it describes is <b>onomatopoeia</b>."),
      ("retr", "What are the other passengers doing?", "lying still", ["eating dinner", "looking out of the window", "singing"], "'Inside, the passengers <b>lie still</b>.'"),
      ("comp", "How is the speaker different from the other passengers?", "The speaker is awake and watching, but the others are asleep.",
       ["The speaker is asleep, but the others are awake.", "They are all awake.", "They are all asleep."], "'They do not see… but I am wide awake.'"),
      ("inf", "How does the speaker probably feel?", "excited and full of wonder", ["bored and tired", "angry", "frightened"],
       "The speaker stays awake to watch 'the whole wide world', which shows <b>wonder and excitement</b>."),
      ("vocab", "In the poem, what does <b>hurries</b> tell us about the train?", "It is moving quickly.", ["It is stopping.", "It is going backwards.", "It is broken."],
       "To hurry means to <b>move quickly</b>.")]),
    ("Snow Day", ["We woke to find the world had changed:", "the street was soft and white,", "the cars were wearing woolly hats,", "the bins were wrapped up tight.",
                  "", "We built a snowman by the gate", "with pebbles for his eyes;", "by teatime he had lost his nose", "and shrunk to half his size."],
     [("lang", "'the cars were wearing woolly hats' What does this mean?", "There was thick snow on top of the cars.", ["People had put hats on the cars.", "The cars were cold.", "The cars were knitted."],
       "The snow on the car roofs looks like <b>woolly hats</b>: this is personification."),
      ("retr", "What did they use for the snowman's eyes?", "pebbles", ["buttons", "carrots", "coal"], "'With <b>pebbles</b> for his eyes.'"),
      ("inf", "Why had the snowman shrunk by teatime?", "The snow was starting to melt.", ["Someone had knocked it over.", "It was a smaller snowman.", "More snow had fallen."],
       "Losing his nose and shrinking suggest the snowman was <b>melting</b>."),
      ("summ", "Which sentence best sums up the poem?", "Children enjoy a snowy day, but the snow begins to melt.",
       ["Children are stuck indoors all day.", "A family goes on holiday to the beach.", "A snowman comes to life."], "The poem starts with the snow and ends with the snowman melting."),
      ("struct", "How does the second verse move the poem on?", "It tells what the children did and what happened later in the day.",
       ["It describes what happened the night before.", "It repeats the first verse in different words.", "It describes a different season of the year."], "Verse 2 moves from morning to 'teatime'."),
      ("vocab", "In the poem, what does <b>changed</b> suggest about the street?", "It looked completely different because of the snow.",
       ["It had been rebuilt.", "It had moved.", "It had been painted white."], "The snow made the world look <b>completely different</b>.")]),
]


def poem(R):
    title, lines, qs = R.choice(POEMS)
    T = "<span class='pas'><b>%s</b><br>%s</span>" % (title, "<br>".join(l if l else "" for l in lines))
    return T, qs


BUILD = {"vocab": [(4, explore_story), (3, event_story), (2, info_text), (1, diary), (1, poem)],
         "retr": [(4, explore_story), (3, event_story), (3, info_text), (2, diary), (1, poem)],
         "summ": [(4, explore_story), (3, event_story), (3, info_text), (1, diary), (1, poem)],
         "inf": [(4, explore_story), (3, event_story), (2, info_text), (2, diary), (1, poem)],
         "pred": [(5, explore_story), (4, event_story), (1, diary)],
         "struct": [(4, explore_story), (3, event_story), (3, info_text), (2, diary), (1, poem)],
         "lang": [(4, explore_story), (3, event_story), (2, info_text), (1, diary), (1, poem)],
         "comp": [(4, explore_story), (3, event_story), (2, diary), (1, poem)]}
INTRO = {"Q": "Read the text, then answer the question."}


def maker(dom, cap_n=160):
    opts = BUILD[dom]
    tot = sum(w for w, _ in opts)
    seen = {}

    def one(R, lv):
        r = R.random() * tot
        for w, fn in opts:
            r -= w
            if r <= 0:
                break
        T, Q = fn(R)
        Q = [q for q in Q if q[0] == dom]
        if not Q:
            return None
        d, q, a, wr, e = R.choice(Q)
        names = re.compile(r"\b(%s)\b" % "|".join(NAMES))
        key = names.sub("N", q + ("|" + a if dom == "pred" else ""))
        if seen.get(key, 0) >= cap_n:
            return None
        seen[key] = seen.get(key, 0) + 1
        wr = list(wr)
        R.shuffle(wr)
        return mcq("Read the text, then answer the question.%s<b>%s</b>" % (T, q), a, wr, e)
    return one


def unit(dom, short, title, meta, kb, ks, std, think, ex, mist, faq):
    def fn(G):
        sets = G.sets([(1, maker(dom))])
        return dict(short=short, title=title, meta=meta, kb=kb, ks=ks, std=std, body=lesson(think, ex, mist), faq=faq, sets=sets)
    return fn


UNITS = [
    ("word-meanings-in-context", 1, unit("vocab", "Word Meanings in Context", "KS2 SATs Reading: Word Meanings in Context (2a)",
        "KS2 SATs reading practice for content domain 2a: 1000 questions on what words and phrases mean in context, with short stories, poems and information texts.",
        "Try each choice in place of the word",
        "Read the whole sentence, then put each choice in place of the word. The one that keeps the meaning is right.",
        "Give and explain the meaning of words in context (content domain 2a)",
        "<p>Questions about word meanings test whether you can use the <b>context</b> – the words and sentences around a word – to work out what it means. "
        "You do not need to know every word already.</p><p>Find the word in the text, read the whole sentence (and the one before), then try each answer in its place.</p>",
        [("'They trudged up the steep path, their bags heavy on their backs.'", ["Steep path and heavy bags suggest slow, tiring walking."], "walked slowly and heavily"),
         ("'Hedgehogs are nocturnal, so you will see one after dark.'", ["'After dark' is the clue."], "active at night")],
        ["Choosing a meaning the word can have in another sentence, not this one.", "Ignoring the clues in the rest of the sentence.", "Picking the longest answer because it sounds clever."],
        [("What does 'in context' mean?", "It means the meaning the word has in this particular sentence and text."),
         ("What if I have never seen the word before?", "Use the clues around it, and try each choice in the sentence."),
         ("How many marks are these questions worth?", "Usually 1 mark each.")]), "Reading"),
    ("retrieving-information", 2, unit("retr", "Retrieving Information", "KS2 SATs Reading: Retrieving Information (2b)",
        "KS2 SATs reading practice for content domain 2b: 1000 questions on finding key details in stories, diaries, poems and information texts, with explanations.",
        "The answer is in the text: find it",
        "Retrieval answers are written in the text. Find the key word from the question, scan for it and read that sentence carefully.",
        "Retrieve and record information and identify key details from fiction and non-fiction (content domain 2b)",
        "<p>Retrieval questions ask for facts that are <b>stated</b> in the text. Pick out the key word in the question (who, where, how many, what), "
        "then scan the text for it. Use subheadings in information texts to find the right section quickly.</p>",
        [("Where did they go?", ["Scan for a place in the first paragraph."], "the old boathouse"),
         ("What do otters eat?", ["Look under the subheading 'What does it eat?'."], "mainly fish")],
        ["Answering from memory instead of checking the text.", "Choosing an answer from the wrong paragraph.", "Missing a small detail such as a number."],
        [("Is retrieval the easiest type of question?", "It is usually the quickest, but you must still check the exact words in the text."),
         ("Should I read the whole text again?", "No: scan for the key word, then read the sentence carefully."),
         ("What is scanning?", "Moving your eyes quickly over the text to find a particular word or number.")]), "Reading"),
    ("summarising-main-ideas", 3, unit("summ", "Summarising Main Ideas", "KS2 SATs Reading: Summarising Main Ideas (2c)",
        "KS2 SATs reading practice for content domain 2c: 1000 questions on summarising paragraphs and whole texts, choosing titles and main messages.",
        "Main idea, not just one detail",
        "A summary covers the most important idea of the whole paragraph or text, not just one detail from it.",
        "Summarise main ideas from more than one paragraph (content domain 2c)",
        "<p>To summarise, ask: <b>what is this paragraph (or text) mostly about?</b> A good summary covers the whole section in a few words. "
        "An answer that mentions only one small detail, or something from a different paragraph, is wrong.</p>",
        [("Paragraph: they search, then find a box", ["Most of the paragraph leads to the discovery."], "They find a hidden box."),
         ("Story: practising hard, then winning", ["The message links the start and the end."], "Hard work pays off.")],
        ["Choosing a true detail that is not the main idea.", "Choosing the summary of a different paragraph.", "Being distracted by an answer that copies words from the text."],
        [("What is the difference between a summary and retrieval?", "Retrieval finds one fact. A summary gives the main idea of a larger part of the text."),
         ("How do I choose a title?", "Pick the one that fits the whole story, not just the beginning."),
         ("What is a main message?", "The lesson the writer wants readers to learn from the story.")]), "Reading"),
    ("making-inferences", 4, unit("inf", "Making Inferences", "KS2 SATs Reading: Making Inferences (2d)",
        "KS2 SATs reading practice for content domain 2d: 1000 inference questions on characters' feelings, thoughts and motives, using evidence from the text.",
        "Use clues to work out what is not said",
        "Inference means using clues – actions, speech and descriptions – to work out feelings, reasons and character.",
        "Make inferences from the text and explain and justify them with evidence from the text (content domain 2d)",
        "<p>Writers often <b>show</b> rather than tell. If a character's hands shake or they whisper 'Let's go back', you can infer that they are scared. "
        "Look for clues in what characters do, say and how they are described, then choose the answer the evidence supports.</p>",
        [("'Her knees felt like jelly.'", ["Wobbly knees happen when you are nervous."], "She was nervous."),
         ("'He stared at his shoes as he said well done.'", ["Not looking at someone can show embarrassment."], "He was embarrassed.")],
        ["Choosing an answer with no evidence in the text.", "Taking a description literally (jelly knees!).", "Using your own opinion instead of the clues."],
        [("What is evidence?", "Words or sentences from the text that support your answer."),
         ("How is inference different from retrieval?", "Retrieval is written down; inference is worked out from clues."),
         ("Do inference questions carry more marks?", "In the test some are worth 2 or 3 marks and need evidence. Here you practise choosing the best inference.")]), "Reading"),
    ("predicting-what-happens-next", 5, unit("pred", "Predicting What Happens Next", "KS2 SATs Reading: Predicting What Happens Next (2e)",
        "KS2 SATs reading practice for content domain 2e: 1000 prediction questions based on clues in stories and diaries, with explanations.",
        "A good prediction is based on clues",
        "Use what has happened and what the characters are like. The best prediction follows from details in the text.",
        "Predict what might happen from details stated and implied (content domain 2e)",
        "<p>A prediction is a sensible guess about what will happen next. It must be <b>based on the text</b>: the last events, any clues the writer has planted, "
        "and what the characters are like. Random or surprising answers with no clues are wrong.</p>",
        [("The map shows a cross by the old well; she grins at her friend.", ["The cross and the grin are clues."], "They will search by the well."),
         ("Thunder rumbles and rain begins to fall.", ["Bad weather is coming."], "They will hurry home.")],
        ["Choosing an exciting answer that has no clue in the text.", "Forgetting what the characters are like.", "Predicting something that has already happened."],
        [("Can a prediction be wrong?", "In real reading, yes. In the test, choose the prediction best supported by the text."),
         ("Where are the clues?", "Usually near the end of the text, but also in what characters have said and done."),
         ("Is a cliffhanger a clue?", "Yes: it tells you what the next event is likely to be about.")]), "Reading"),
    ("structure-and-presentation", 6, unit("struct", "Structure and Presentation", "KS2 SATs Reading: Structure and Presentation (2f)",
        "KS2 SATs reading practice for content domain 2f: 1000 questions on how texts are organised – paragraphs, subheadings, short sentences, verses and endings.",
        "Ask why the writer organised it this way",
        "Think about the job of each part: subheadings help readers find things, short sentences build suspense, verses move a poem on.",
        "Identify and explain how information and narrative content is related and contributes to meaning as a whole (content domain 2f)",
        "<p>Structure questions ask how a text is <b>organised</b> and why. In stories, think about the order of events, paragraphs, short sentences and the ending. "
        "In information texts, look at titles, subheadings and fact boxes. In poems, look at verses and rhyme.</p>",
        [("Why end with 'Someone was coming.'?", ["It leaves us in suspense."], "to make the reader wonder what happens next"),
         ("Why use subheadings?", ["They divide the text into topics."], "to help readers find information quickly")],
        ["Describing what happens instead of explaining why it is organised that way.", "Mixing up paragraph numbers.", "Thinking every text has the same features."],
        [("What is a cliffhanger?", "An ending that stops at an exciting or tense moment, leaving the reader wanting more."),
         ("How can I tell what kind of text it is?", "Look at its features: a date and 'I' for a diary, subheadings for information, verses for a poem."),
         ("Why do writers use short sentences?", "To slow the reader down at an important moment and build tension.")]), "Reading"),
    ("language-for-effect", 7, unit("lang", "Language for Effect", "KS2 SATs Reading: Language for Effect (2g)",
        "KS2 SATs reading practice for content domain 2g: 1000 questions on similes, metaphors, personification, onomatopoeia, exaggeration and word choice.",
        "What picture does the language create?",
        "Name the technique, then explain what it makes the reader picture or feel. Similes use 'like' or 'as'.",
        "Identify and explain how meaning is enhanced through choice of words and phrases (content domain 2g)",
        "<p>Writers choose words to create pictures and feelings. A <b>simile</b> compares using 'like' or 'as'; a <b>metaphor</b> says something <b>is</b> something else; "
        "<b>personification</b> gives human actions to things; <b>onomatopoeia</b> sounds like the noise; <b>hyperbole</b> exaggerates.</p>"
        "<p>Always ask: what does this make me imagine, and why did the writer choose it?</p>",
        [("'The wind moaned through the walls.'", ["The wind is given a human sound."], "personification: an eerie, sad sound"),
         ("'The queue was a mile long.'", ["It was not really a mile."], "hyperbole: a very long queue")],
        ["Taking a comparison literally.", "Naming the technique but not explaining the effect.", "Mixing up simile and metaphor."],
        [("What is the difference between a simile and a metaphor?", "A simile uses 'like' or 'as'. A metaphor says one thing is another."),
         ("What is personification?", "Describing an object or idea as if it were a person, e.g. 'the fog licked the windows'."),
         ("Why do writers exaggerate?", "To show how strongly someone feels, or to be funny.")]), "Reading"),
    ("comparing-within-a-text", 8, unit("comp", "Comparing Within a Text", "KS2 SATs Reading: Comparing Within a Text (2h)",
        "KS2 SATs reading practice for content domain 2h: 1000 questions comparing characters, feelings, moods and sections within stories, diaries and poems.",
        "Look at both parts, then compare",
        "Find what the text says about each character or part, then look for the difference or the change.",
        "Make comparisons within the text (content domain 2h)",
        "<p>Comparison questions ask how two characters are different, how a feeling changes, or how two parts of a text differ. "
        "Find the evidence for <b>both</b> things you are comparing, then choose the answer that matches both.</p>",
        [("One friend explores; the other whispers 'Let's go back'.", ["Compare their actions."], "One is brave, the other is nervous."),
         ("'I did not want to go' … 'I hope we go again'", ["Compare the start and the end."], "The writer's feelings change.")],
        ["Looking at only one of the two things.", "Swapping the characters round.", "Choosing an answer that is true for neither."],
        [("What words show comparison?", "Words such as 'but', 'however', 'whereas' and 'while'."),
         ("How do I spot a change in feelings?", "Compare what a character says or does at the start with the end."),
         ("Can I compare two different texts?", "Domain 2h is about comparing within one text, which is what these questions practise.")]), "Reading"),
]
DOM_OF = {1: "Words and facts (2a, 2b)", 2: "Words and facts (2a, 2b)", 3: "Summarising, inference and prediction (2c–2e)",
          4: "Summarising, inference and prediction (2c–2e)", 5: "Summarising, inference and prediction (2c–2e)",
          6: "How texts are written (2f–2h)", 7: "How texts are written (2f–2h)", 8: "How texts are written (2f–2h)"}
UNITS = [(s, n, f, DOM_OF[n]) for s, n, f, d in UNITS]
