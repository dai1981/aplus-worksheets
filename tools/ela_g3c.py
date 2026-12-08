# -*- coding: utf-8 -*-
"""US ELA Grade 3 – reading (RI.3.2, RI.3.3, RI.3.5, RL.3.3, RL.3.6). All passages are written for this site."""
from ela_common import item, lesson, q, u, cap

PAS = "<span class='pas'>%s</span>"

# (title, main idea, [details])
TOPICS = [
    ("Busy Bees", "Bees are important to plants.", ["Bees carry pollen from flower to flower.", "Many fruits, like apples, need bees to help them grow.",
     "As bees drink nectar, pollen sticks to their fuzzy bodies.", "Without bees, some farms would grow much less food."]),
    ("Made for the Desert", "Camels have bodies that help them live in the desert.", ["A camel's hump stores fat that its body can use for energy.",
     "Long eyelashes protect a camel's eyes from blowing sand.", "Wide, padded feet keep camels from sinking into the sand.", "A camel can go for days without drinking water."]),
    ("Hunters of the Night", "Owls are built to hunt at night.", ["Owls have large eyes that help them see in the dark.", "Soft feathers let owls fly almost silently.",
     "Owls can hear a mouse moving under the leaves.", "An owl can turn its head far around to look behind it."]),
    ("Why We Recycle", "Recycling helps take care of the Earth.", ["Recycling paper means fewer trees are cut down.", "Old cans can be melted and made into new cans.",
     "Recycling keeps trash out of landfills.", "Plastic bottles can be turned into things like jackets and benches."]),
    ("Move Your Body", "Exercise helps keep your body healthy.", ["Running and jumping make your heart stronger.", "Playing outside builds strong muscles and bones.",
     "Exercise helps you sleep better at night.", "Moving your body can help you feel calm and happy."]),
    ("Birds That Swim", "Penguins cannot fly, but they are great swimmers.", ["Penguins use their wings like flippers to swim.", "Their smooth bodies glide through the water.",
     "Some penguins dive deep to catch fish.", "Penguins steer with their feet and tails."]),
    ("More Than Books", "Libraries offer much more than books.", ["Many libraries lend movies and music.", "Some libraries have computers people can use for free.",
     "Libraries hold story times for young children.", "At some libraries, people can borrow games, puzzles and even tools."]),
    ("Thank a Tree", "Trees are useful to people and animals.", ["Trees give off oxygen that people and animals breathe.", "Birds and squirrels build homes in trees.",
     "Wood from trees is used to build houses and furniture.", "Trees give shade on hot, sunny days."]),
    ("Silk Builders", "Spiders are skilled builders.", ["Many spiders spin silk webs to catch insects.", "Spider silk is very strong for its size.",
     "Some spiders build a new web every day.", "Webs come in many shapes, such as wheels, funnels and sheets."]),
    ("Three Forms of Water", "Water can be a solid, a liquid or a gas.", ["Ice is water in its solid form.", "Liquid water flows and takes the shape of its container.",
     "When water boils, it turns into steam, which is a gas.", "Cold air can turn water vapor back into tiny drops."]),
    ("From Egg to Frog", "A frog changes a lot as it grows.", ["A frog begins life as an egg in the water.", "The egg hatches into a tadpole that breathes with gills.",
     "The tadpole slowly grows legs and loses its tail.", "The grown frog can live on land and in water."]),
    ("Lady Liberty", "The Statue of Liberty is a famous symbol of freedom.", ["The statue was a gift from the people of France.", "It stands on an island in New York Harbor.",
     "The statue holds a torch high in her right hand.", "It opened to visitors in 1886."]),
    ("Dogs at Work", "Dogs help people in many ways.", ["Some dogs guide people who cannot see.", "Search dogs use their noses to find lost hikers.",
     "Farm dogs help herd sheep and cows.", "Therapy dogs visit hospitals to cheer people up."]),
    ("What Plants Need", "Plants need several things to grow.", ["Plants need sunlight to make their food.", "Roots take in water from the soil.",
     "Leaves take in air through tiny openings.", "Soil gives many plants nutrients and a place to grow."]),
    ("Mountains of Fire", "Volcanoes can change the land.", ["Hot melted rock called lava pours out of a volcano.", "When lava cools, it hardens into new rock.",
     "The Hawaiian Islands were formed by volcanoes.", "Ash from a volcano can cover the land for miles."]),
    ("Butterfly or Moth?", "Butterflies and moths have some differences.", ["Most butterflies fly during the day, but most moths fly at night.",
     "Butterflies usually have thin antennae with knobs on the ends.", "Many moths have feathery antennae.", "Butterflies often rest with their wings folded up."]),
    ("A Great Inventor", "Thomas Edison was a famous inventor.", ["He helped make an electric light bulb that lasted a long time.",
     "He invented the phonograph, a machine that played recorded sound.", "He worked in a lab in Menlo Park, New Jersey.", "Edison received more than one thousand patents."]),
    ("Long Journeys", "Sea turtles make long journeys.", ["Some sea turtles swim thousands of miles across the ocean.",
     "Females return to the beach where they hatched to lay their eggs.", "Baby sea turtles crawl from the sand to the sea.", "Sea turtles can sense Earth's magnetic field to find their way."]),
    ("A Good Friend", "There are many ways to be a good friend.", ["Good friends listen when you talk.", "They share and take turns.",
     "A good friend tells the truth.", "Friends help each other when things are hard."]),
    ("Ride Safely", "Following a few rules keeps bike riders safe.", ["Always wear a helmet when you ride.", "Ride on the right side of the road, with traffic.",
     "Use hand signals to show where you will turn.", "Check that your brakes work before you ride."]),
    ("Busy Builders", "Beavers are busy builders.", ["Beavers cut down trees with their strong front teeth.", "They pile branches, mud and rocks across streams.",
     "The dam makes a pond where beavers build their lodge.", "The pond helps keep beavers safe from enemies."]),
    ("The Big Blue Sea", "Oceans are a huge part of our planet.", ["Oceans cover most of Earth's surface.", "The Pacific Ocean is the largest ocean.",
     "Ocean water is salty.", "Whales, sharks and many kinds of fish live in the ocean."]),
    ("Tiny Flyers", "Hummingbirds are amazing fliers.", ["Hummingbirds can hover in one place.", "They can even fly backward.",
     "Their wings beat so fast that they make a humming sound.", "They zip from flower to flower to drink nectar."]),
    ("Weather Tools", "Scientists use tools to measure the weather.", ["A thermometer measures the temperature.", "A rain gauge measures how much rain falls.",
     "A wind vane shows which way the wind is blowing.", "An anemometer measures how fast the wind blows."]),
    ("Ready for Winter", "Animals get ready for winter in different ways.", ["Some birds fly south to warmer places.", "Squirrels store nuts to eat later.",
     "Bears eat a lot in the fall and then sleep through much of the winter.", "Some animals grow thicker fur to stay warm."]),
    ("Our Five Senses", "Our five senses help us learn about the world.", ["We see colors and shapes with our eyes.", "Our ears let us hear sounds.",
     "The nose can smell thousands of different odors.", "Our skin feels if something is hot, cold, rough or smooth."]),
]


def u_main_idea(U, P):
    R = U.R

    def para(t, k=3, intr=None):
        ds = R.sample(t[2], k)
        if intr:
            ds.insert(R.randint(0, len(ds)), intr)
        return ds

    def m_main():
        t = R.choice(TOPICS)
        ds = para(t)
        others = R.sample([x for x in TOPICS if x != t], 2)
        detail = R.choice(ds)
        return item("Read the paragraph. What is the main idea?<br>" + PAS % " ".join(ds), t[1], [detail] + [o[1] for o in others],
                    "All the sentences tell about one big idea: %s The other choices are a single detail or a different topic." % t[1])

    def m_title():
        t = R.choice(TOPICS)
        ds = para(t, 4)
        others = R.sample([x for x in TOPICS if x != t], 3)
        return item("Which is the best title for this paragraph?<br>" + PAS % " ".join(ds), t[0], [o[0] for o in others],
                    "The paragraph is about this idea: %s So <b>%s</b> fits best." % (t[1], t[0]))

    def m_support():
        t = R.choice(TOPICS)
        d = R.choice(t[2])
        others = R.sample([x for x in TOPICS if x != t], 3)
        return item("Which detail supports this main idea?<br>" + q(t[1]), d, [R.choice(o[2]) for o in others],
                    "<i>%s</i> tells more about the main idea. The other details are about different topics." % d)

    def m_odd():
        t = R.choice(TOPICS)
        o = R.choice([x for x in TOPICS if x != t])
        intr = R.choice(o[2])
        ds = para(t, 3, intr)
        sent = [t[1]] + ds
        return item("Which sentence does <b>not</b> belong in this paragraph?<br>" + PAS % " ".join(sent), intr, [d for d in ds if d != intr],
                    "The paragraph is about this idea: %s <i>%s</i> is about a different topic." % (t[1], intr))

    def m_topic_sentence():
        t = R.choice(TOPICS)
        ds = para(t, 3)
        return item("Which sentence would be the best <b>topic sentence</b> to begin this paragraph?<br>" + PAS % ("____ " + " ".join(ds)), t[1],
                    [R.choice([d for d in t[2] if d not in ds])] + [x[1] for x in R.sample([x for x in TOPICS if x != t], 2)],
                    "A topic sentence tells the main idea of the whole paragraph: %s" % t[1])

    sets = U.sets([
        ("Find the main idea", [(m_main, 20)]),
        ("Details that support", [(m_support, 20)]),
        ("Best title and topic sentence", [(m_title, 10), (m_topic_sentence, 10)]),
        ("Which sentence does not belong?", [(m_odd, 20)]),
        ("Mixed practice", [(m_main, 6), (m_support, 5), (m_odd, 5), (m_topic_sentence, 4)]),
    ])
    body = lesson(
        "<p>The <b>main idea</b> is what a paragraph is mostly about. <b>Key details</b> are the facts that tell more about the main idea.</p>"
        "<p>To find the main idea, ask: <i>What do all the sentences have in common?</i></p>"
        "<ul><li>A main idea is <b>big</b> enough to cover every sentence.</li><li>A detail is only one small part.</li>"
        "<li>The main idea is often in the first sentence (the <b>topic sentence</b>), but not always.</li></ul>",
        [("<i>Owls have large eyes for seeing in the dark. Their soft feathers let them fly silently. They can hear a mouse under the leaves.</i>",
          ["Each sentence tells how owls hunt.", "The big idea covers all three."], "Owls are built to hunt at night."),
         ("Which detail supports <i>Trees are useful to people and animals</i>?", ["Look for a detail about how trees help.", "Trees give shade on hot days."], "Trees give shade on hot, sunny days.")],
        ["Choosing one interesting detail instead of the big idea.", "Choosing an idea that is too big or about a different topic.",
         "Forgetting to check that the main idea fits every sentence."])
    faq = [("What is the difference between a main idea and a detail?", "The main idea is what the whole paragraph is about. A detail is one fact or example that supports it."),
           ("Where is the main idea in a paragraph?", "It is often in the first sentence, called the topic sentence, but it can also be at the end or not written at all."),
           ("How do I find a main idea that is not stated?", "List the details, decide what they have in common, and say it in one sentence.")]
    return dict(code="RI.3.2", std="Determine the main idea of a text; recount the key details and explain how they support the main idea.",
                title="Main Idea and Key Details", short="Main idea and details",
                meta="Free Grade 3 main idea worksheets with short nonfiction paragraphs: find the main idea, supporting details and the best title. 100 questions with answers (Common Core RI.3.2).",
                kb="The main idea is what the text is mostly about", ks="Details tell more about the main idea. Ask: what do all the sentences have in common?",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ characters
FEEL_GROUPS = [["nervous", "scared", "worried"], ["happy", "excited", "proud", "grateful"], ["sad", "lonely", "disappointed"],
               ["angry", "frustrated", "jealous"], ["surprised", "confused", "curious"], ["bored", "calm", "tired"], ["embarrassed"]]
FEEL = [("{N}'s hands shook and {his} knees knocked as {he} walked onto the stage.", "nervous"),
        ("{N} jumped up and down and hugged everyone when {he} heard the team had won.", "excited"),
        ("{N} sat alone at the lunch table and looked at the other kids laughing together.", "lonely"),
        ("{N} stomped {his} feet and slammed the door when {his} brother broke {his} model.", "angry"),
        ("{N}'s mouth fell open when {he} saw a giraffe walking down the street.", "surprised"),
        ("{N} yawned, stared out the window and counted the minutes until recess.", "bored"),
        ("{N}'s face turned bright red when {he} tripped in front of the whole class.", "embarrassed"),
        ("{N} wrote a thank-you note to {his} neighbor for fixing {his} bike.", "grateful"),
        ("{N} held {his} drawing up high and smiled when it won first prize.", "proud"),
        ("{N} wiped away tears when {his} best friend moved to another state.", "sad"),
        ("{N} scratched {his} head and read the directions three times, but still did not know what to do.", "confused"),
        ("{N} crumpled the paper after the tower fell for the fifth time.", "frustrated"),
        ("{N} hid under the blanket and covered {his} ears during the loud thunderstorm.", "scared"),
        ("{N} kept asking what was inside the strange box and tried to peek under the lid.", "curious"),
        ("{N} frowned when the trip to the zoo was canceled because of rain.", "disappointed"),
        ("{N} bit {his} nails and checked the clock again and again while waiting for the doctor.", "worried"),
        ("{N} crossed {his} arms and glared when {his} sister got a new bike.", "jealous"),
        ("{N} lay in the hammock, breathing slowly and listening to the birds.", "calm"),
        ("{N}'s eyes kept closing during the long car ride home after the game.", "tired"),
        ("{N} danced around the kitchen singing after {he} found out {he} was getting a puppy.", "happy"),
        ("{N} couldn't sit still the night before the big trip and asked how many hours were left.", "excited"),
        ("{N} grinned and showed everyone the perfect score on {his} spelling test.", "proud"),
        ("{N} stared at the floor and spoke in a tiny voice after spilling juice on the teacher's desk.", "embarrassed"),
        ("{N}'s heart pounded as {he} walked past the barking dog.", "scared"),
        ("{N} kicked a rock and mumbled that it wasn't fair when {he} wasn't picked for the team.", "disappointed"),
        ("{N} gasped and laughed when friends jumped out and shouted at the surprise party.", "surprised"),
        ("{N} paced back and forth before the spelling bee, whispering the words to {him}self.", "nervous"),
        ("{N} gave {his} grandma a big hug and said thank you for the warm scarf.", "grateful"),
        ("{N} sighed and looked out the window at the rain, wishing {his} friends could come over.", "lonely"),
        ("{N} slammed the book shut after trying to solve the puzzle for an hour.", "frustrated"),
        ("{N} frowned at the map and asked, “Wait, which way is north?”", "confused"),
        ("{N} rested quietly by the lake, watching the ripples on the water.", "calm")]
TRAIT_GROUPS = [["kind", "generous", "helpful", "friendly"], ["brave"], ["honest"], ["hardworking", "determined", "patient", "responsible"],
                ["curious"], ["creative"], ["selfish", "rude", "mean"], ["lazy", "careless"], ["shy"], ["funny"]]
TRAIT = [("Even after falling off {his} bike five times, {N} kept trying until {he} could ride.", "determined"),
         ("{N} found a wallet on the sidewalk and turned it in to the police officer.", "honest"),
         ("{N} shared {his} lunch with a classmate who forgot {his2} own.", "generous"),
         ("{N} ran into the cold creek to save a puppy that was stuck on a rock.", "brave"),
         ("{N} asks a hundred questions about bugs and always wants to know how things work.", "curious"),
         ("{N} turned an old cardboard box into a castle with towers, flags and a drawbridge.", "creative"),
         ("{N} took the last cookie, even though {his} little brother had not had one yet.", "selfish"),
         ("{N} left {his} homework on the bus three times this week.", "careless"),
         ("{N} watched TV all afternoon instead of doing {his} chores.", "lazy"),
         ("{N} always feeds the cat, waters the plants and finishes {his} homework without being asked.", "responsible"),
         ("{N} waited quietly for an hour while the doctor helped other patients.", "patient"),
         ("{N} told jokes that made the whole class laugh during the rainy recess.", "funny"),
         ("{N} hid behind {his} mom's legs and would not say hello to the new neighbors.", "shy"),
         ("{N} said hello to the new student and showed {his2} around the school.", "friendly"),
         ("{N} helped an older man carry his heavy grocery bags to his car.", "helpful"),
         ("{N} practiced the piano every day for months to get ready for the recital.", "hardworking"),
         ("{N} told the teacher that {he} had broken the vase, even though no one saw it happen.", "honest"),
         ("{N} gave half of {his} birthday money to the animal shelter.", "generous"),
         ("{N} spoke up when a bigger kid was teasing a first grader on the playground.", "brave"),
         ("{N} cut in front of everyone in the lunch line and did not say sorry.", "rude"),
         ("{N} invented a new board game using paper clips, buttons and a spinner {he} made.", "creative"),
         ("{N} took apart an old clock to see what was inside.", "curious"),
         ("{N} made a card for a sick classmate and brought {his2} homework to {his2} house.", "kind"),
         ("{N} laughed at a classmate who dropped {his2} tray in the cafeteria.", "mean"),
         ("{N} studied the spelling words every night, even on weekends.", "hardworking"),
         ("{N} kept working on the hard puzzle for two hours until every piece fit.", "determined"),
         ("{N} let {his} friend go first on the new swing.", "kind"),
         ("{N} left the gate open, and the dog ran away.", "careless"),
         ("{N} made silly faces that cheered up {his} crying baby sister.", "funny"),
         ("{N} talked so softly in class that the teacher had to lean in to hear.", "shy"),
         ("{N} walked {his} neighbor's dog every day while the neighbor was sick.", "helpful"),
         ("{N} remembered to bring back every library book on time all year.", "responsible")]


def fill(t, p):
    n, he, his = p
    him = "him" if he == "he" else "her"
    o = "her" if he == "he" else "his"
    t = t.replace("{N}", n).replace("{his2}", o if "{his2}" else "").replace("{his}", his).replace("{he}", he).replace("{him}", him)
    return cap(t)


def u_characters(U, P):
    R = U.R

    def others(groups, w, k=3):
        g = [x for x in groups if w not in x]
        pool = [y for x in g for y in x]
        return R.sample(pool, k)

    def fix_his2(t, p):
        # {his2}: a possessive for another person in the sentence (the opposite of the main character)
        n, he, his = p
        return t.replace("{his2}", "her" if he == "he" else "his")

    def m_feel():
        t, f = R.choice(FEEL)
        p = P.next()
        s_ = fill(fix_his2(t, p), p)
        return item("Read the sentence. How does %s feel?<br>%s" % (p[0], q(s_)), f, others(FEEL_GROUPS, f),
                    "The actions and details are clues: %s feels <b>%s</b>." % (p[0], f))

    def m_trait():
        t, f = R.choice(TRAIT)
        p = P.next()
        s_ = fill(fix_his2(t, p), p)
        return item("Which word best describes %s?<br>%s" % (p[0], q(s_)), f, others(TRAIT_GROUPS, f),
                    "What %s does shows that %s is <b>%s</b>." % (p[0], p[1], f))

    def m_evidence():
        t, f = R.choice(TRAIT)
        p = P.next()
        g = [x for x in TRAIT if not any(f in grp and x[1] in grp for grp in TRAIT_GROUPS)]
        wr = R.sample(g, 3)
        return item("Which sentence shows that %s is <b>%s</b>?" % (p[0], f), fill(fix_his2(t, p), p), [fill(fix_his2(a, p), p) for a, b in wr],
                    "This action is an example of being %s." % f)

    def m_feel_evidence():
        t, f = R.choice(FEEL)
        p = P.next()
        g = [x for x in FEEL if not any(f in grp and x[1] in grp for grp in FEEL_GROUPS)]
        wr = R.sample(g, 3)
        return item("Which sentence shows that %s feels <b>%s</b>?" % (p[0], f), fill(fix_his2(t, p), p), [fill(fix_his2(a, p), p) for a, b in wr],
                    "This detail shows a %s feeling." % f)

    def m_feel_vs_trait():
        if R.random() < 0.5:
            w = R.choice([y for x in FEEL_GROUPS for y in x if y not in ("calm", "curious", "tired")])
            ans, wr = "a feeling (how someone feels for a short time)", "a trait (what someone is like most of the time)"
        else:
            w = R.choice([y for x in TRAIT_GROUPS for y in x if y not in ("curious",)])
            ans, wr = "a trait (what someone is like most of the time)", "a feeling (how someone feels for a short time)"
        return item("Is <b>%s</b> usually a feeling or a character trait?" % w, ans, [wr, "a setting (where a story happens)", "a plot event (something that happens)"],
                    "A feeling can change quickly. A trait describes what a character is like most of the time.")

    sets = U.sets([
        ("How does the character feel?", [(m_feel, 20)]),
        ("What is the character like?", [(m_trait, 20)]),
        ("Find the evidence", [(m_evidence, 10), (m_feel_evidence, 10)]),
        ("Feelings and traits", [(m_feel, 8), (m_trait, 8), (m_feel_vs_trait, 4)]),
        ("Mixed practice", [(m_feel, 5), (m_trait, 5), (m_evidence, 5), (m_feel_evidence, 5)]),
    ])
    body = lesson(
        "<p>Authors do not always tell you how a character feels or what a character is like. You figure it out from <b>clues</b>: what the character says, does and thinks.</p>"
        "<ul><li>A <b>feeling</b> can change quickly: nervous, excited, sad, surprised.</li>"
        "<li>A <b>character trait</b> is what someone is like most of the time: honest, brave, generous, lazy.</li></ul>"
        "<p>Ask: <i>What did the character do? What kind of person acts this way?</i></p>",
        [("<i>Leo's hands shook as he walked onto the stage.</i> How does Leo feel?", ["Shaking hands are a clue.", "People shake when they are worried about doing something."], "nervous"),
         ("<i>Maya found a wallet and turned it in to a police officer.</i> What is Maya like?", ["She gave back something that was not hers.", "That shows she tells the truth and does the right thing."], "honest")],
        ["Choosing a feeling that is not supported by any clue in the text.", "Mixing up feelings and traits: <i>excited</i> is a feeling, <i>brave</i> is a trait.",
         "Using only one word in the sentence instead of the whole action."])
    faq = [("What is a character trait?", "A character trait is a word that describes what a character is like inside, such as kind, honest, lazy or determined."),
           ("How do you find a character's feelings?", "Look at what the character says and does, how their body acts and what other characters say about them."),
           ("What is text evidence?", "Text evidence is the part of the story that proves your answer, like an action or a line of dialogue.")]
    return dict(code="RL.3.3", std="Describe characters in a story (e.g., their traits, motivations, or feelings) and explain how their actions contribute to the sequence of events.",
                title="Character Traits and Feelings", short="Character traits and feelings",
                meta="Free Grade 3 character traits worksheets: use clues to tell how characters feel and what they are like, and find text evidence. 100 questions with answers (Common Core RL.3.3).",
                kb="Actions show what a character is like", ks="Feelings change quickly (nervous, proud). Traits last (honest, brave). Use clues from the text.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ text features
FEATURES = [("table of contents", "lists the chapters and the page where each one begins"), ("index", "lists topics in ABC order with the pages where they appear"),
            ("glossary", "gives the meanings of important words from the book"), ("caption", "tells about a picture or photograph"),
            ("heading", "tells what a section of the text is about"), ("bold print", "makes important words stand out"),
            ("diagram", "shows the parts of something with labels"), ("map", "shows where places are"), ("timeline", "shows events in the order they happened"),
            ("chart", "organizes facts in rows and columns"), ("title", "tells the name of the book or article"),
            ("label", "names a part of a picture or diagram"), ("sidebar", "gives extra facts in a box next to the main text")]
SCEN = [("You want to find out what the word <i>larva</i> means.", "glossary"), ("You want to know which page the chapter about sharks starts on.", "table of contents"),
        ("You want to find every page that mentions <i>tadpoles</i>.", "index"), ("You want to know the names of the parts of a flower.", "diagram"),
        ("You want to know what is happening in a photo of a volcano.", "caption"), ("You want to see where the Nile River is.", "map"),
        ("You want to know which inventions came first and which came later.", "timeline"), ("You want to quickly find the section about what owls eat.", "heading"),
        ("You want to compare the sizes and speeds of five animals.", "chart"), ("You want to check the meaning of <i>habitat</i> after reading it in bold.", "glossary"),
        ("You want to know if the book has any pages about whales.", "index"), ("You want to see how the chapters of a book are ordered.", "table of contents"),
        ("You want to find the names of the bones in a picture of a skeleton.", "label"), ("You want to find a few fun extra facts next to the main text.", "sidebar"),
        ("You want to know the dates when each president took office.", "timeline"), ("You want to know which words are most important on a page.", "bold print"),
        ("You want to know how far the hiking trail is from the lake.", "map"), ("You want to learn what a photo of a beehive shows.", "caption")]
BOOKS = [("All About Ocean Animals", ["Whales", "Sharks", "Octopuses", "Sea Turtles", "Coral Reefs"]),
         ("Our Solar System", ["The Sun", "The Moon", "Mars", "Jupiter", "Comets"]),
         ("Amazing Insects", ["Ants", "Bees", "Butterflies", "Beetles", "Grasshoppers"]),
         ("Weather Wonders", ["Clouds", "Rain", "Snow", "Thunderstorms", "Tornadoes"]),
         ("The Human Body", ["Bones", "Muscles", "The Heart", "The Lungs", "The Brain"]),
         ("Life on the Farm", ["Cows", "Chickens", "Pigs", "Crops", "Tractors"]),
         ("Rocks and Minerals", ["Volcanoes", "Crystals", "Fossils", "Caves", "Gems"])]
INDEX_WORDS = ["antennae", "beaks", "camouflage", "dens", "eggs", "feathers", "gills", "habitats", "insects", "nests", "pollen", "roots", "seeds", "tails", "webs"]
GLOSS = [("habitat", "the place where a plant or animal lives"), ("predator", "an animal that hunts other animals for food"),
         ("prey", "an animal that is hunted by another animal"), ("larva", "a young insect that looks like a worm"),
         ("migrate", "to move from one place to another when the seasons change"), ("pollen", "a yellow powder made by flowers"),
         ("camouflage", "colors or patterns that help an animal hide"), ("hibernate", "to sleep through the winter"),
         ("nectar", "a sweet liquid inside flowers"), ("burrow", "a hole in the ground where an animal lives"),
         ("herbivore", "an animal that eats only plants"), ("carnivore", "an animal that eats meat")]


def toc_svg(title, chaps, pages):
    rows = "".join("<text x='20' y='%d' font-size='15'>%s</text><text x='300' y='%d' font-size='15' text-anchor='end'>%d</text>"
                   "<line x1='%d' y1='%d' x2='270' y2='%d' stroke='#999' stroke-dasharray='2 4'/>" % (66 + 26 * i, c, 66 + 26 * i, p, 30 + 8 * len(c), 62 + 26 * i, 62 + 26 * i)
                   for i, (c, p) in enumerate(zip(chaps, pages)))
    h = 80 + 26 * len(chaps)
    return ("<svg viewBox='0 0 320 %d' width='320' role='img' aria-label='table of contents'><rect x='1' y='1' width='318' height='%d' fill='#fff' stroke='#2b2b2b'/>"
            "<text x='160' y='26' font-size='14' text-anchor='middle' font-weight='bold'>%s</text><text x='160' y='44' font-size='13' text-anchor='middle'>Contents</text>%s</svg>"
            % (h, h - 2, title, rows))


def u_text_features(U, P):
    R = U.R

    def m_what():
        f, d = R.choice(FEATURES)
        return item("Which text feature %s?" % d, f, R.sample([x for x, y in FEATURES if x != f], 3), "A <b>%s</b> %s." % (f, d))

    def m_does():
        f, d = R.choice(FEATURES)
        return item("What does a <b>%s</b> do?" % f, "It " + d + ".", ["It " + y + "." for x, y in R.sample([z for z in FEATURES if z[0] != f], 3)],
                    "A %s %s." % (f, d))

    def m_scen():
        s_, f = R.choice(SCEN)
        return item("%s Which text feature should you use?" % s_, f, R.sample([x for x, y in FEATURES if x != f], 3), "Use the <b>%s</b>: it %s." % (f, dict(FEATURES)[f]))

    def book():
        t, ch = R.choice(BOOKS)
        k = R.randint(4, 5)
        ch = ch[:k]
        p = 3
        pages = []
        for c in ch:
            pages.append(p)
            p += R.randint(4, 9)
        return t, ch, pages, p

    def m_toc_page():
        t, ch, pages, end = book()
        i = R.randrange(len(ch))
        wr = [x for x in pages if x != pages[i]]
        wr = list(dict.fromkeys(wr + [pages[i] + 1, pages[i] - 1]))[:3]
        return item("Look at the table of contents. On which page does the chapter <b>%s</b> begin?" % ch[i] + "<div class='qfig'>%s</div>" % toc_svg(t, ch, pages),
                    str(pages[i]), [str(x) for x in wr], "The chapter <b>%s</b> starts on page %d." % (ch[i], pages[i]))

    def m_toc_where():
        t, ch, pages, end = book()
        i = R.randrange(len(ch) - 1)
        pg = R.randint(pages[i] + 1, pages[i + 1] - 1)
        return item("Look at the table of contents. You open the book to page %d. Which chapter are you reading?" % pg + "<div class='qfig'>%s</div>" % toc_svg(t, ch, pages),
                    ch[i], [c for c in ch if c != ch[i]][:3], "Page %d comes after page %d (%s) and before page %d, so it is in <b>%s</b>." % (pg, pages[i], ch[i], pages[i + 1], ch[i]))

    def m_toc_long():
        t, ch, pages, end = book()
        i = R.randrange(len(ch) - 1)
        n = pages[i + 1] - pages[i]
        return item("Look at the table of contents. How many pages long is the chapter <b>%s</b>?" % ch[i] + "<div class='qfig'>%s</div>" % toc_svg(t, ch, pages),
                    str(n), [str(n + 1), str(n - 1), str(pages[i + 1])], "It starts on page %d and the next chapter starts on page %d: %d − %d = %d pages." % (pages[i], pages[i + 1], pages[i + 1], pages[i], n))

    def m_index():
        ws = sorted(R.sample(INDEX_WORDS, 5))
        ent = []
        for w in ws:
            a = R.randint(3, 40)
            ps = sorted(R.sample(range(a, a + 12), R.randint(1, 3)))
            ent.append((w, ps))
        w, ps = R.choice(ent)
        txt = "<br>".join("%s, %s" % (x, ", ".join(map(str, p))) for x, p in ent)
        ans = ", ".join(map(str, ps))
        wr = [", ".join(map(str, p)) for x, p in ent if p != ps]
        wr = list(dict.fromkeys(wr))
        if len(wr) < 3:
            return None
        return item("Use this part of an index. On which pages can you read about <b>%s</b>?<br>%s" % (w, PAS % ("<b>Index</b><br>" + txt)), ans, R.sample(wr, 3),
                    "Find <b>%s</b> in the ABC list. The page numbers after it are %s." % (w, ans))

    def m_gloss():
        es = R.sample(GLOSS, 4)
        w, d = R.choice(es)
        txt = "<br>".join("<b>%s</b>: %s" % (x, y) for x, y in sorted(es))
        return item("Use the glossary. What does <b>%s</b> mean?<br>%s" % (w, PAS % ("<b>Glossary</b><br>" + txt)), d, [y for x, y in es if x != w],
                    "The glossary says <b>%s</b> means %s." % (w, d))

    sets = U.sets([
        ("What does each feature do?", [(m_what, 10), (m_does, 10)]),
        ("Which feature should you use?", [(m_scen, 16), (m_what, 4)]),
        ("Table of contents", [(m_toc_page, 8), (m_toc_where, 7), (m_toc_long, 5)]),
        ("Index and glossary", [(m_index, 10), (m_gloss, 10)]),
        ("Mixed practice", [(m_scen, 6), (m_toc_page, 4), (m_index, 4), (m_gloss, 3), (m_does, 3)]),
    ])
    body = lesson(
        "<p><b>Text features</b> help you find information quickly in nonfiction books.</p>"
        "<ul><li><b>Table of contents</b> (front of the book): chapters and their first pages.</li>"
        "<li><b>Index</b> (back of the book): topics in ABC order with every page where they appear.</li>"
        "<li><b>Glossary</b> (back of the book): meanings of important words.</li>"
        "<li><b>Headings</b>, <b>bold print</b>, <b>captions</b>, <b>diagrams</b>, <b>maps</b> and <b>timelines</b> help you find and understand facts on a page.</li></ul>",
        [("You want the meaning of <i>predator</i>.", ["You need a word meaning.", "Meanings are in the glossary."], "glossary"),
         ("Sharks starts on page 9 and Octopuses on page 15. How long is Sharks?", ["15 − 9 = 6"], "6 pages")],
        ["Mixing up the index and the table of contents: the index is in ABC order at the back.", "Looking in the glossary for page numbers.",
         "Skipping captions and labels; they often hold important facts."])
    faq = [("What are text features?", "Parts of a nonfiction text that help readers find and understand information, such as headings, captions, diagrams and a glossary."),
           ("What is the difference between an index and a table of contents?", "A table of contents is at the front and lists chapters in order. An index is at the back and lists topics in ABC order with page numbers."),
           ("Why are words in bold print?", "Bold print shows that a word is important. Bold words are often in the glossary.")]
    return dict(code="RI.3.5", std="Use text features and search tools (e.g., key words, sidebars, hyperlinks) to locate information relevant to a given topic efficiently.",
                title="Text Features: Table of Contents, Index and Glossary", short="Text features",
                meta="Free Grade 3 text features worksheets: table of contents, index, glossary, captions, diagrams and headings. 100 questions with answers (Common Core RI.3.5).",
                kb="Text features help you find information", ks="Table of contents at the front, index and glossary at the back, captions under pictures.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ cause and effect
CE = [("it rained all night", "the soccer field was muddy"), ("the sun melted the snow", "the creek filled with water"),
      ("Maya forgot to water her plant", "its leaves turned brown"), ("the bus had a flat tire", "the students were late for school"),
      ("Leo studied his spelling words every night", "he got every word right on the test"), ("the wind blew hard", "the branches broke off the tree"),
      ("the power went out", "the house was dark"), ("Dad left the ice cream on the counter", "it melted"),
      ("the puppy chewed the cord", "the lamp stopped working"), ("there was no rain for months", "the river dried up"),
      ("the class recycled cans", "they raised money for the field trip"), ("Ava wore a heavy coat", "she stayed warm in the snow"),
      ("the baby was hungry", "she started to cry"), ("the road was icy", "cars drove very slowly"), ("the team practiced hard", "they won the championship"),
      ("Sam stayed up too late", "he was sleepy in class"), ("the farmer planted seeds in spring", "there were pumpkins in the fall"),
      ("a tree fell across the road", "the traffic stopped"), ("the beavers built a dam", "a pond formed behind it"),
      ("the alarm clock did not ring", "Grandpa missed his train"), ("the kitten heard a loud noise", "it hid under the bed"),
      ("the lake froze solid", "people went ice skating"), ("Owen spilled water on his drawing", "the colors ran together"),
      ("the bees visited the apple blossoms", "the trees grew lots of apples"), ("a storm knocked down power lines", "the school closed for the day"),
      ("the glass fell off the table", "it shattered on the floor"), ("Nora practiced the trumpet every day", "she played well at the concert"),
      ("the store had a big sale", "the parking lot was full"), ("the tide went out", "we could see crabs on the rocks"),
      ("the paint was still wet", "Kai's handprint stayed on the wall"), ("the hikers forgot their map", "they took a wrong turn"),
      ("the oven was too hot", "the cookies burned"), ("the dog dug under the fence", "it escaped into the yard next door"),
      ("the volcano erupted", "ash covered the nearby town"), ("the girls saved their allowance", "they bought a new soccer ball"),
      ("the earth shook during the earthquake", "books fell off the shelves"), ("too many deer ate the plants", "the forest floor became bare"),
      ("the batteries ran out", "the flashlight stopped working"), ("the teacher read an exciting story", "the class begged for one more chapter"),
      ("Ella brushed her teeth twice a day", "the dentist found no cavities")]


def u_cause_effect(U, P):
    R = U.R

    def frame(c, e):
        k = R.randint(0, 3)
        if k == 0:
            return "Because %s, %s." % (c, e)
        if k == 1:
            return "%s because %s." % (cap(e), c)
        if k == 2:
            return "%s, so %s." % (cap(c), e)
        return "%s. As a result, %s." % (cap(c), e)

    def m_cause():
        c, e = R.choice(CE)
        s_ = frame(c, e)
        oth = R.sample([x for x in CE if x[0] != c], 2)
        return item("Read the sentence. What is the <b>cause</b>?<br>%s" % q(s_), cap(c), [cap(e)] + [cap(o[0]) for o in oth],
                    "The cause is <b>why</b> it happened: %s. The effect is <b>what</b> happened: %s." % (c, e))

    def m_effect():
        c, e = R.choice(CE)
        s_ = frame(c, e)
        oth = R.sample([x for x in CE if x[1] != e], 2)
        return item("Read the sentence. What is the <b>effect</b>?<br>%s" % q(s_), cap(e), [cap(c)] + [cap(o[1]) for o in oth],
                    "The effect is <b>what happened</b>: %s." % e)

    def m_what_happened():
        c, e = R.choice(CE)
        oth = R.sample([x for x in CE if x[1] != e], 3)
        return item("What most likely happened because <b>%s</b>?" % c, cap(e), [cap(o[1]) for o in oth], "%s, so %s." % (cap(c), e))

    def m_why():
        c, e = R.choice(CE)
        oth = R.sample([x for x in CE if x[0] != c], 3)
        return item("Why did this happen? <b>%s</b>." % cap(e), cap(c), [cap(o[0]) for o in oth], "%s because %s." % (cap(e), c))

    def m_signal():
        c, e = R.choice(CE)
        s_ = frame(c, e)
        for w in ("Because", "because", "so", "As a result"):
            if (" " + w + " ") in (" " + s_ + " ") or s_.startswith(w + " ") or (", " + w + " ") in s_ or (". " + w + ",") in s_:
                sig = w
                break
        else:
            return None
        words = [x for x in s_.rstrip(".").replace(",", "").split() if x.lower() not in (sig.lower(), "as", "a", "result", "the")]
        if len(words) < 3:
            return None
        return item("Which signal word or phrase shows cause and effect in this sentence?<br>%s" % q(s_), sig.lower() if sig != "As a result" else "as a result",
                    R.sample(sorted(set(w.lower() for w in words if len(w) > 3)), 3), "<b>%s</b> is a signal for cause and effect." % sig.lower())

    sets = U.sets([
        ("Find the cause", [(m_cause, 20)]),
        ("Find the effect", [(m_effect, 20)]),
        ("What happened? Why?", [(m_what_happened, 10), (m_why, 10)]),
        ("Signal words", [(m_signal, 14), (m_cause, 3), (m_effect, 3)]),
        ("Mixed practice", [(m_cause, 5), (m_effect, 5), (m_what_happened, 5), (m_why, 5)]),
    ])
    body = lesson(
        "<p>A <b>cause</b> is <b>why</b> something happens. An <b>effect</b> is <b>what</b> happens.</p>"
        "<p><i>Because it rained all night, the field was muddy.</i> Cause: it rained all night. Effect: the field was muddy.</p>"
        "<p><b>Signal words</b> help you find them: <i>because, so, since, as a result, that is why</i>.</p>"
        "<p>The cause does not always come first: <i>The field was muddy because it rained.</i> Ask <b>Why?</b> to find the cause.</p>",
        [("<i>The oven was too hot, so the cookies burned.</i>", ["What happened? The cookies burned (effect).", "Why? The oven was too hot (cause)."], "Cause: the oven was too hot"),
         ("<i>Grandpa missed his train because the alarm did not ring.</i>", ["Ask why Grandpa missed the train.", "The part after because is the reason."], "Cause: the alarm did not ring")],
        ["Thinking the first part of the sentence is always the cause.", "Mixing up cause and effect when the sentence uses <i>because</i> in the middle.",
         "Choosing something that happened earlier but did not cause the effect."])
    faq = [("What is cause and effect?", "A cause is the reason something happens. An effect is the result. Because it was cold (cause), the pond froze (effect)."),
           ("What are cause and effect signal words?", "because, so, since, as a result, therefore, that is why and due to."),
           ("Can one cause have more than one effect?", "Yes. A storm might knock down trees and also close the school.")]
    return dict(code="RI.3.3, RI.3.8", std="Describe the relationship between a series of historical events, scientific ideas or concepts, or steps in technical procedures in a text, using language that pertains to time, sequence, and cause/effect.",
                title="Cause and Effect", short="Cause and effect",
                meta="Free Grade 3 cause and effect worksheets: find the cause, the effect and signal words like because and so. 100 questions with answers (Common Core RI.3.3).",
                kb="Cause is why, effect is what happened", ks="Because it rained (cause), the field was muddy (effect). Signal words: because, so, as a result.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ sequence
PROC = [("How to Plant a Seed", ["fill a cup with soil", "poke a small hole in the soil", "drop the seed into the hole", "cover the seed with soil", "water it and put it in a sunny window"]),
        ("How to Make a Peanut Butter Sandwich", ["take out two slices of bread", "open the jar of peanut butter", "spread peanut butter on one slice", "put the other slice on top", "cut the sandwich in half"]),
        ("How a Butterfly Grows", ["a butterfly lays an egg on a leaf", "a caterpillar hatches from the egg", "the caterpillar eats and grows", "the caterpillar forms a chrysalis", "an adult butterfly comes out"]),
        ("How to Wash Your Hands", ["wet your hands with water", "rub soap on your hands", "scrub for twenty seconds", "rinse off the soap", "dry your hands with a towel"]),
        ("How Rain Forms", ["the sun warms water in lakes and oceans", "the water evaporates into the air", "the water vapor cools high in the sky", "tiny drops form clouds", "the drops grow heavy and fall as rain"]),
        ("How to Mail a Letter", ["write the letter", "fold it and put it in an envelope", "write the address on the envelope", "put a stamp in the corner", "drop it in the mailbox"]),
        ("Making Lemonade", ["squeeze the juice from the lemons", "pour the juice into a pitcher", "add water and sugar", "stir until the sugar dissolves", "add ice and serve"]),
        ("How a Frog Grows", ["a frog lays eggs in a pond", "tadpoles hatch from the eggs", "the tadpoles grow back legs", "they grow front legs and lose their tails", "they become adult frogs"]),
        ("Getting Ready for School", ["wake up when the alarm rings", "get dressed", "eat breakfast", "brush your teeth", "walk to the bus stop"]),
        ("How to Build a Snowman", ["roll a big ball of snow for the bottom", "roll a medium ball for the middle", "stack the medium ball on the big one", "put a small ball on top for the head", "add a carrot nose and stick arms"]),
        ("How an Apple Grows", ["a bee carries pollen to an apple blossom", "the blossom's petals fall off", "a tiny green apple starts to grow", "the apple grows bigger all summer", "the apple turns red and is ready to pick"]),
        ("Baking Muffins", ["heat the oven", "mix the flour, sugar and eggs", "pour the batter into a muffin pan", "bake the muffins for twenty minutes", "let them cool before eating"]),
        ("How a Bill Becomes a Law", ["a member of Congress writes a bill", "a committee studies the bill", "the House and the Senate vote on it", "the bill goes to the President", "the President signs it into law"]),
        ("Brushing a Dog", ["call the dog over and have it sit", "gently brush in the direction the fur grows", "remove the loose hair from the brush", "give the dog a treat", "put the brush away"]),
        ("How a Seed Becomes a Plant", ["a seed falls on the soil", "rain soaks the seed", "a tiny root grows down", "a sprout pushes up through the soil", "leaves open toward the sun"]),
        ("Setting Up a Tent", ["clear rocks from the ground", "lay the tent flat", "put the poles through the sleeves", "lift the tent up", "push the stakes into the ground"])]
SIG = ["First", "Next", "Then", "After that", "Finally"]


def u_sequence(U, P):
    R = U.R

    def text(t, steps):
        return PAS % ("<b>%s</b><br>" % t + " ".join("%s, %s." % (SIG[i], s) for i, s in enumerate(steps)))

    def m_first():
        t, st = R.choice(PROC)
        k = R.choice(["first", "last"])
        a = st[0] if k == "first" else st[-1]
        return item("Read the steps. What happens <b>%s</b>?<br>%s" % (k, text(t, st)), cap(a), [cap(x) for x in R.sample([s for s in st if s != a], 3)],
                    "The %s step is: %s." % (k, a))

    def m_after():
        t, st = R.choice(PROC)
        i = R.randrange(len(st) - 1)
        return item("Read the steps. What happens right <b>after</b> this step: <i>%s</i>?<br>%s" % (st[i], text(t, st)), cap(st[i + 1]),
                    [cap(x) for x in R.sample([s for j, s in enumerate(st) if j not in (i, i + 1)], 3)], "After “%s” comes “%s.”" % (st[i], st[i + 1]))

    def m_before():
        t, st = R.choice(PROC)
        i = R.randrange(1, len(st))
        return item("Read the steps. What happens right <b>before</b> this step: <i>%s</i>?<br>%s" % (st[i], text(t, st)), cap(st[i - 1]),
                    [cap(x) for x in R.sample([s for j, s in enumerate(st) if j not in (i, i - 1)], 3)], "Before “%s” comes “%s.”" % (st[i], st[i - 1]))

    def m_order():
        t, st = R.choice(PROC)
        idx = R.sample(range(5), 3)
        good = sorted(idx)
        lab = {i: chr(65 + n) for n, i in enumerate(idx)}
        lst = "<br>".join("%s. %s" % (lab[i], cap(st[i])) for i in idx)
        ans = ", ".join(lab[i] for i in good)
        perms = set()
        while len(perms) < 3:
            p_ = idx[:]
            R.shuffle(p_)
            s_ = ", ".join(lab[i] for i in p_)
            if s_ != ans:
                perms.add(s_)
        return item("<b>%s</b>: put these steps in the right order.<br>%s" % (t, PAS % lst), ans, sorted(perms),
                    "The order is: %s." % "; ".join(st[i] for i in good))

    def m_signal():
        t, st = R.choice(PROC)
        i = R.randrange(5)
        return item("Which signal word should go in the blank?<br>%s" % q("____, %s. (This is the %s step of %s.)" % (st[i], ["first", "second", "third", "fourth", "last"][i], t.lower())),
                    SIG[i], [s for s in SIG if s != SIG[i] and not (i in (1, 2) and s in ("Next", "Then"))][:3],
                    "<b>%s</b> signals the %s step." % (SIG[i], ["first", "second", "third", "fourth", "last"][i]))

    sets = U.sets([
        ("First and last", [(m_first, 20)]),
        ("What comes next?", [(m_after, 20)]),
        ("What comes before?", [(m_before, 20)]),
        ("Put the steps in order", [(m_order, 14), (m_signal, 6)]),
        ("Mixed practice", [(m_after, 5), (m_before, 5), (m_order, 5), (m_first, 5)]),
    ])
    body = lesson(
        "<p><b>Sequence</b> is the order in which things happen. Many nonfiction texts tell the steps of a process, like planting a seed or how a frog grows.</p>"
        "<p><b>Signal words</b> show the order: <i>first, next, then, after that, finally, before, after</i>.</p>"
        "<p>To answer a sequence question, find the step in the text, then look right before it or right after it.</p>",
        [("<i>First, fill a cup with soil. Next, poke a hole. Then, drop in the seed.</i> What comes after poking a hole?", ["Find “poke a hole.”", "Look at the next sentence."], "Drop in the seed."),
         ("What is the last step in washing your hands?", ["Find the signal word Finally."], "Dry your hands with a towel.")],
        ["Choosing a step that happens later, not right after.", "Mixing up <i>before</i> and <i>after</i> in the question.",
         "Ignoring signal words like <i>finally</i> that mark the end."])
    faq = [("What is sequence in reading?", "Sequence is the order of events or steps in a text."),
           ("What are sequence signal words?", "first, second, next, then, after that, later, before, finally and last."),
           ("Why is sequence important?", "For instructions and science processes, doing or explaining the steps in the wrong order changes the result.")]
    return dict(code="RI.3.3", std="Describe the relationship between a series of historical events, scientific ideas or concepts, or steps in technical procedures in a text, using language that pertains to time, sequence, and cause/effect.",
                title="Sequence of Events and Steps", short="Sequence",
                meta="Free Grade 3 sequence worksheets: put steps in order, find what comes before and after, and use signal words. 100 questions with answers (Common Core RI.3.3).",
                kb="Sequence is the order things happen", ks="Signal words show the order: first, next, then, after that, finally.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ point of view
POV = ["{S} grabbed {P} backpack and ran to the bus.", "{S} found a tiny frog under the porch steps.", "{S} could not stop laughing at the clown's big shoes.",
       "When the lights went out, {S} reached for the flashlight.", "{S} wrote a letter to {P} grandma in Texas.", "The puppy licked {O} face and wagged its tail.",
       "{S} spilled paint all over {P} new shirt.", "Mom gave {O} a hug before the race.", "{S} climbed to the top of the hill and looked at the town below.",
       "{S} practiced {P} lines for the play every night.", "The wind blew {P} hat right off {P} head.", "{S} heard a strange noise coming from the attic.",
       "The coach told {O} to keep {P} eyes on the ball.", "{S} picked the biggest pumpkin in the patch.", "{S} forgot {P} lunch box on the kitchen table.",
       "A bee landed on {P} sandwich at the picnic.", "{S} built a fort out of pillows and blankets.", "The teacher handed {O} a gold star.",
       "{S} waved goodbye as the train pulled away.", "{S} tasted the soup and added a pinch of salt."]


def u_point_of_view(U, P):
    R = U.R
    FORMS = {"first": ("I", "my", "me"), "third_f": ("she", "her", "her"), "third_m": ("he", "his", "him"), "second": ("you", "your", "you")}

    def make(t, k, name=None):
        S, Po, O = FORMS[k]
        if name and t.startswith("{S}"):
            S = name
        s_ = t.replace("{S}", S).replace("{P}", Po).replace("{O}", O)
        return cap(s_)

    def m_which(kind):
        def f():
            ts = R.sample(POV, 4)
            ans = make(ts[0], "first" if kind == "first" else R.choice(["third_f", "third_m"]))
            other = ["third_f", "third_m", "second"] if kind == "first" else ["first", "first", "second"]
            wr = [make(t, k) for t, k in zip(ts[1:], other)]
            return item("Which sentence is told from the <b>%s</b> point of view?" % ("first-person" if kind == "first" else "third-person"), ans, wr,
                        ("First person uses <b>I, me, my</b>: the narrator is in the story." if kind == "first" else "Third person uses <b>he, she, they</b>: the narrator tells about others."))
        return f

    def m_name():
        t = R.choice(POV)
        k = R.choice(["first", "third_f", "third_m"])
        s_ = make(t, k)
        a = "first person" if k == "first" else "third person"
        return item("What point of view is this sentence told from?<br>%s" % q(s_), a, [x for x in ["first person", "second person", "third person", "no point of view"] if x != a],
                    "%s uses <b>%s</b>." % (cap(a), "I, me, my" if k == "first" else "he, she, him, her"))

    def m_change():
        t = R.choice([x for x in POV if "{S}" in x and x.startswith("{S}")])
        p = P.next()
        third = make(t, "third_f" if p[1] == "she" else "third_m", p[0])
        first = make(t, "first")
        wr = [make(t, "second"), make(t, "third_f" if p[1] == "he" else "third_m"), third.replace(p[0], "I", 1) if third != first else None]
        wr = [w for w in wr if w and w != first]
        wr = list(dict.fromkeys(wr))
        if len(wr) < 3:
            wr.append(make(t, "first").replace("I ", "Me ", 1))
        return item("Rewrite the sentence in <b>first person</b>, as if %s is telling it.<br>%s" % (p[0], q(third)), first, wr[:3],
                    "In first person, %s becomes <b>I</b> and %s becomes <b>my</b>." % (p[0], p[2]))

    def m_clues():
        k = R.choice(["first", "third", "second"])
        ans = {"first": "I, me, my, we", "third": "he, she, they, his, her", "second": "you, your"}[k]
        wr = [v for x, v in {"first": "I, me, my, we", "third": "he, she, they, his, her", "second": "you, your"}.items() if x != k] + ["the, a, an"]
        return item("Which words are clues that a story is told in the <b>%s person</b>?" % k, ans, wr, "%s-person words: %s." % (cap(k), ans))

    def m_narrator():
        t = R.choice(POV)
        k = R.choice(["first", "third_f", "third_m"])
        s_ = make(t, k)
        if k == "first":
            a = "a character in the story who says I"
        else:
            a = "a narrator outside the story"
        return item("Who is telling this part of the story?<br>%s" % q(s_), a, [x for x in ["a character in the story who says I", "a narrator outside the story",
                                                                                            "the reader", "the illustrator"] if x != a],
                    "%s" % ("The narrator uses I, so the narrator is a character in the story." if k == "first" else "The narrator uses he or she, so the narrator is outside the story."))

    sets = U.sets([
        ("First or third person?", [(m_name, 20)]),
        ("Find the first-person sentence", [(m_which("first"), 14), (m_clues, 3), (m_narrator, 3)]),
        ("Find the third-person sentence", [(m_which("third"), 14), (m_narrator, 6)]),
        ("Change the point of view", [(m_change, 20)]),
        ("Mixed practice", [(m_name, 6), (m_which("first"), 5), (m_which("third"), 5), (m_narrator, 4)]),
    ])
    body = lesson(
        "<p>The <b>point of view</b> tells who is telling the story (the <b>narrator</b>).</p>"
        "<ul><li><b>First person</b>: the narrator is a character in the story and uses <i>I, me, my, we</i>. <i>I grabbed my backpack.</i></li>"
        "<li><b>Third person</b>: the narrator is outside the story and uses <i>he, she, they</i> or names. <i>She grabbed her backpack.</i></li>"
        "<li><b>Second person</b> talks to the reader with <i>you</i>. It is used in directions: <i>You grab your backpack.</i></li></ul>"
        "<p>Your own point of view is what <b>you</b> think. It can be different from the narrator's or a character's.</p>",
        [("<i>The puppy licked my face.</i>", ["Look for the pronoun: my.", "My is a first-person word."], "first person"),
         ("Change to first person: <i>Leo forgot his lunch box.</i>", ["Leo → I", "his → my"], "I forgot my lunch box.")],
        ["Thinking a story is first person because a character says <i>I</i> inside quotation marks. Look at the narrator's words.",
         "Mixing up <i>me</i> and <i>I</i>: <i>Me forgot my lunch</i> should be <i>I forgot my lunch</i>.", "Calling a story with <i>you</i> in a direction third person."])
    faq = [("What is first-person point of view?", "The narrator is a character in the story and uses I, me and my."),
           ("What is third-person point of view?", "The narrator is not in the story and tells about the characters using he, she, they or their names."),
           ("What does 'distinguish your own point of view' mean?", "It means noticing when you think or feel differently from the narrator or a character in the story.")]
    return dict(code="RL.3.6", std="Distinguish their own point of view from that of the narrator or those of the characters.",
                title="Point of View: First Person and Third Person", short="Point of view",
                meta="Free Grade 3 point of view worksheets: first person and third person narrators, pronoun clues and rewriting sentences. 100 questions with answers (Common Core RL.3.6).",
                kb="Point of view tells who is telling the story", ks="First person: I, me, my. Third person: he, she, they. Second person: you.",
                body=body, faq=faq, sets=sets)


UNITS = [("main-idea-and-details", 18, u_main_idea), ("character-traits-and-feelings", 19, u_characters), ("text-features", 20, u_text_features),
         ("cause-and-effect", 21, u_cause_effect), ("sequence", 22, u_sequence), ("point-of-view", 23, u_point_of_view)]
