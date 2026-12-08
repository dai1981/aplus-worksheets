# -*- coding: utf-8 -*-
"""US ELA Grade 3 – fables, folktales and myths (RL.3.2). All stories are written for this site."""
from ela_common import item, lesson, q

PAS = "<span class='pas'>%s</span>"

# (kind, title, story sentences, index of the key detail, central message, [three events in order])
ST = [("fable", "The Crow and the Pebbles",
       ["A thirsty crow found a jar with a little water at the bottom.", "Her beak could not reach it.", "She saw some pebbles on the ground.",
        "One by one, she dropped pebbles into the jar until the water rose to the top.", "Then she drank all she wanted."], 3,
       "Clever thinking and patience can solve a hard problem.",
       ["A crow could not reach the water in a jar.", "She dropped pebbles in, one at a time.", "The water rose, and she drank."]),
      ("fable", "The Boastful Peacock",
       ["Peacock bragged every day about his beautiful tail.", "He laughed at plain little Sparrow.", "One day a fox crept into the meadow.",
        "Sparrow flew up into a tree, but Peacock’s heavy tail made him too slow.", "He escaped only because Sparrow chirped a warning."], 4,
       "Do not make fun of others; you may need their help one day.",
       ["Peacock made fun of Sparrow.", "A fox came, and Peacock was too slow to fly away.", "Sparrow’s warning saved him."]),
      ("fable", "The Two Goats on the Bridge",
       ["Two goats met in the middle of a narrow bridge.", "Neither one would step back.", "They pushed and butted their heads.",
        "Both goats fell into the cold river below.", "Wet and shivering, they climbed out on opposite banks."], 3,
       "Being stubborn can hurt everyone.",
       ["Two goats met on a narrow bridge.", "Neither would let the other pass, so they pushed.", "Both fell into the river."]),
      ("fable", "The Lion and the Beetle",
       ["A huge lion roared at a beetle for crawling across his paw.", "The beetle begged to be set free, and the lion let it go.", "Weeks later, the lion stepped on a thorn.",
        "He could not pull it out with his big paws.", "The tiny beetle pushed the thorn out and freed him."], 4,
       "Even small friends can be a big help.",
       ["A lion let a beetle go free.", "Later, the lion got a thorn in his paw.", "The beetle pushed the thorn out."]),
      ("fable", "The Greedy Squirrel",
       ["A squirrel found a pile of nuts.", "Instead of sharing, he tried to carry all of them at once.", "His cheeks were so full that he could not see the path.",
        "He tripped, and the nuts rolled into the stream.", "The stream carried them far away."], 3,
       "Wanting too much can leave you with nothing.",
       ["A squirrel tried to carry all the nuts at once.", "He could not see where he was going.", "He tripped and lost every nut."]),
      ("fable", "The Ant and the Grasshopper’s Winter",
       ["All summer, Ant stored seeds while Grasshopper played music.", "Grasshopper laughed and said winter was far away.", "Then the first snow fell.",
        "Ant had plenty to eat, but Grasshopper had nothing.", "Ant shared, and Grasshopper promised to plan ahead next year."], 3,
       "It is wise to prepare for the future.",
       ["Ant worked all summer while Grasshopper played.", "Winter came, and Grasshopper had no food.", "Ant shared, and Grasshopper promised to plan ahead."]),
      ("fable", "The Fox Who Copied",
       ["Fox saw Deer drink from the river and tried to drink the same way.", "He saw Heron stand on one leg and tried that too.", "He fell over and got muddy.",
        "He was tired of failing at other animals’ tricks.", "Fox went back to running, and he was the fastest in the forest."], 4,
       "Be yourself instead of copying others.",
       ["Fox copied other animals.", "He fell in the mud.", "He went back to running, which he did best."]),
      ("fable", "The Honest Woodcutter’s Axe",
       ["A woodcutter dropped his old iron axe into a deep pond.", "A spirit rose up holding a shining gold axe.", "“Is this yours?” the spirit asked.",
        "“No,” said the woodcutter. “Mine is plain iron.”", "Pleased by his honesty, the spirit gave him back his axe and the gold one too."], 4,
       "Honesty is rewarded.",
       ["A woodcutter dropped his axe in a pond.", "A spirit offered him a gold axe.", "He told the truth and was rewarded."]),
      ("fable", "The Tortoise Who Talked Too Much",
       ["Two geese offered to carry a tortoise to a new pond.", "He would bite a stick, and they would hold the ends.", "“Just don’t open your mouth,” they warned.",
        "High in the air, the tortoise shouted at some children below.", "He fell into a soft bush, lucky to be safe, and far from the new pond."], 3,
       "Think before you speak.",
       ["Geese carried a tortoise on a stick.", "The tortoise opened his mouth to shout.", "He fell and never reached the pond."]),
      ("folktale", "The Stone Soup Village",
       ["A hungry traveler came to a village where no one would share food.", "He set a pot of water on a fire and dropped in a smooth stone.", "“This stone soup only needs one carrot,” he said.",
        "Curious neighbors each brought something: carrots, beans, onions and rice.", "Soon the whole village ate a delicious soup together."], 3,
       "When everyone shares a little, there is enough for all.",
       ["A traveler started a soup with only a stone.", "Each neighbor added a little food.", "The whole village shared a big meal."]),
      ("folktale", "Abuela’s Clever Answer",
       ["In a mountain village in Mexico, a rich man claimed Abuela’s goat had eaten his corn.", "He demanded her whole field as payment.", "The judge asked Abuela to speak.",
        "She showed that her goat’s rope was too short to reach his field.", "The judge sent the rich man home with nothing."], 3,
       "Careful thinking can beat a bully.",
       ["A rich man blamed Abuela’s goat.", "Abuela showed the goat’s rope was too short.", "The judge ruled for Abuela."]),
      ("folktale", "The Fisherman’s Wish",
       ["A fisherman in a village in Japan caught a silver fish that could speak.", "It offered him one wish if he set it free.", "He thought of gold, but he looked at his neighbors’ empty nets.",
        "He wished for the sea to feed the whole village.", "From then on, every boat came home full."], 3,
       "Thinking of others brings good to everyone.",
       ["A fisherman caught a talking fish.", "The fish offered him a wish.", "He wished for food for the whole village."]),
      ("folktale", "Anansi and the Melon",
       ["Anansi the spider sneaked inside Elephant’s biggest melon to eat it.", "He ate so much that he grew too fat to climb out.", "When Elephant picked the melon, Anansi pretended to be a talking melon.",
        "The trick worked until the king laughed so hard that the melon cracked.", "Out rolled Anansi, and everyone saw what he had done."], 1,
       "Greed and tricks can get you into trouble.",
       ["Anansi crept into a melon to eat it.", "He grew too fat to get out.", "The melon cracked, and everyone saw his trick."]),
      ("folktale", "The Two Brothers and the Wall",
       ["In a village in Korea, two brothers farmed side by side but argued over the fence.", "The older brother hired a carpenter to build a tall wall.", "When he came home, he found a bridge instead.",
        "His younger brother walked across it with open arms.", "The brothers hugged and never argued about the fence again."], 2,
       "Building bridges is better than building walls between people.",
       ["Two brothers argued about a fence.", "A carpenter built a bridge instead of a wall.", "The brothers made peace."]),
      ("folktale", "The Llama Who Would Not Climb",
       ["In the Andes, a young herder’s llama refused to climb the steep path.", "The boy pulled and shouted, but the llama only sat down.", "His grandmother said, “Listen to him.”",
        "Just then, rocks crashed down the path ahead.", "The llama had sensed the danger, and the boy learned to listen."], 4,
       "Listen carefully before you act.",
       ["A llama would not climb the path.", "Grandmother told the boy to listen.", "Rocks fell, and the boy saw the llama was right."]),
      ("folktale", "The Shoemaker’s Helpers",
       ["A poor shoemaker had leather for only one pair of shoes.", "He cut it out and went to bed.", "In the morning, the shoes were finished, perfectly stitched.",
        "Night after night, tiny helpers worked while he slept.", "To thank them, the shoemaker and his wife sewed them warm clothes."], 4,
       "Show thanks to those who help you.",
       ["A poor shoemaker cut out leather for one pair of shoes.", "Tiny helpers finished shoes every night.", "He thanked them with warm clothes."]),
      ("folktale", "The Clever Daughter of the Rice Farmer",
       ["In a village in India, a greedy king asked for rice from every farm.", "A farmer’s daughter asked him for just one grain on the first day, two on the second, and double each day after.",
        "The king laughed and agreed.", "Within a month, he owed her more rice than his whole kingdom held.", "He gave the rice back to the hungry villages."], 1,
       "A clever plan can help people who have been treated unfairly.",
       ["A greedy king took rice from farms.", "A girl asked for rice that doubled each day.", "The king had to give rice back to the people."]),
      ("folktale", "The Troll Under the Market Bridge",
       ["In a town in Norway, a troll asked each traveler a riddle before they could cross the bridge.", "Strong men tried to push past him and failed.", "Then a small girl stepped onto the bridge.",
        "She answered them all calmly.", "The troll was so surprised that he let everyone cross for free."], 3,
       "Calm thinking can be stronger than force.",
       ["A troll stopped travelers with riddles.", "Strong men failed to push past him.", "A calm girl answered every riddle."]),
      ("myth", "Why the Turtle Has a Cracked Shell",
       ["Long ago, Turtle had a smooth, shiny shell.", "He begged the birds to carry him to a feast in the sky.", "At the feast, he greedily ate all the food before anyone else.",
        "The angry birds took back their feathers, and Turtle fell to the ground.", "His shell cracked into pieces, and it has looked that way ever since."], 2,
       "Selfish choices can bring lasting trouble.",
       ["Turtle went to a feast in the sky.", "He ate all the food himself.", "He fell, and his shell cracked."]),
      ("myth", "How the Moon Got Its Light",
       ["Long ago, the night was completely dark.", "A girl named Mahina wished to help travelers find their way.", "She climbed the tallest mountain with a bowl of glowing seashells.",
        "She tossed the shells into the sky, where they stuck together in a bright circle.", "Since then, the moon has lit the night."], 1,
       "One person’s kindness can help many others.",
       ["The night was dark.", "Mahina climbed a mountain with glowing shells.", "She threw them into the sky, and they became the moon."]),
      ("myth", "Why Rabbit Has Long Ears",
       ["Long ago, Rabbit had short, round ears like a mouse.", "He never listened to anyone.", "When the river began to flood, the other animals called out a warning, but Rabbit did not hear.",
        "The Great Spirit pulled his ears long so that he would always listen.", "Now Rabbit hears every sound in the forest."], 2,
       "It is important to listen to others.",
       ["Rabbit never listened.", "He did not hear the flood warning.", "The Great Spirit gave him long ears to listen."]),
      ("myth", "How the Sun Learned to Share the Sky",
       ["Long ago, the Sun shone day and night and never rested.", "The plants dried up, and the animals could not sleep.", "The Moon asked the Sun to share the sky.",
        "The Sun agreed to rest each evening while the Moon watched over the world.", "That is why we have day and night."], 3,
       "Sharing makes the world better for everyone.",
       ["The Sun shone all the time.", "Plants dried up, and animals could not sleep.", "The Sun agreed to share the sky with the Moon."]),
      ("myth", "Why the Owl Stays Awake at Night",
       ["Long ago, Owl slept through every night like the other birds.", "One night, a thief crept toward the birds’ nests.", "Owl was the only one who heard a twig snap.",
        "He hooted loudly and woke the whole forest.", "The birds asked him to guard them each night, and he still does."], 3,
       "Being responsible earns others’ trust.",
       ["A thief crept toward the nests.", "Owl hooted and woke the forest.", "The birds asked Owl to guard them every night."]),
      ("myth", "How the Mountains Became Tall",
       ["Long ago, the land was flat, and floods swept over the villages.", "The people asked the Earth for help.", "The people decided to build walls of stone.",
        "Every family brought stones until great hills rose around the villages.", "The hills grew into mountains that still guard the valleys."], 3,
       "Working together can do what no one can do alone.",
       ["Floods swept over the flat land.", "Every family carried stones.", "The stones became mountains that protect the valleys."]),
      ("myth", "Why the Hummingbird Is So Small",
       ["Long ago, Hummingbird was as big as an eagle and proud of it.", "He knocked over flowers as he flew.", "The flowers asked the Sky to help them.",
        "The Sky made Hummingbird tiny, so he could drink from flowers without harming them.", "Now he is small, gentle and welcome in every garden."], 4,
       "Being gentle matters more than being big.",
       ["Hummingbird was huge and knocked over flowers.", "The flowers asked the Sky for help.", "The Sky made him tiny and gentle."]),
      ("myth", "How Fire Came to the People",
       ["Long ago, only Thunder had fire, and the people were cold.", "Many animals tried to bring fire back, but they were afraid of the flames.", "A little spider wove a tiny bowl from her silk.",
        "She carried one glowing coal home on her back.", "Since then, people have been warm, thanks to the brave little spider."], 3,
       "Courage, not size, is what matters.",
       ["The people had no fire.", "Big animals were too afraid to bring it.", "A little spider carried a coal home."])]
KIND_E = {"fable": "A <b>fable</b> is a short story, often with talking animals, that ends with a clear moral.",
          "folktale": "A <b>folktale</b> is a story passed down by people in a culture, often with clever or ordinary people.",
          "myth": "A <b>myth</b> is a very old story that explains something in nature, such as why an animal looks the way it does.",
          "informational text": "An <b>informational text</b> gives facts about a real topic."}
INFO = ["Turtles have hard shells made of bone. The shell protects them from predators.",
        "The moon does not make its own light. It reflects light from the sun.",
        "Hummingbirds beat their wings up to eighty times a second.",
        "Crows can use sticks as tools to get food out of small holes.",
        "Llamas live in the Andes Mountains of South America and can carry heavy loads.",
        "Rabbits can turn their long ears to hear sounds coming from different directions.",
        "Owls are active at night. Their large eyes help them see in the dark."]


def u_fables(U, P):
    R = U.R
    MSG = [s[4] for s in ST]

    def show(s):
        return PAS % ("<b>%s</b><br>%s" % (s[1], " ".join(s[2])))

    def m_msg():
        s = R.choice(ST)
        return item("What is the central message of this story?<br>%s" % show(s), s[4], R.sample([m for m in MSG if m != s[4]], 3),
                    "The key detail shows it: <i>%s</i>" % s[2][s[3]])

    def m_detail():
        s = R.choice(ST)
        return item("The message of this story is <b>%s</b> Which detail best shows this message?<br>%s" % (s[4], show(s)), s[2][s[3]],
                    R.sample([x for i, x in enumerate(s[2]) if i != s[3]], 3), "This is the moment that teaches the lesson.")

    def m_recount():
        s = R.choice(ST)
        e = s[5]
        good = "First, %s Then, %s In the end, %s" % (low(e[0]), low(e[1]), low(e[2]))
        w1 = "First, %s Then, %s In the end, %s" % (low(e[2]), low(e[0]), low(e[1]))
        w2 = "First, %s Then, %s In the end, %s" % (low(e[1]), low(e[2]), low(e[0]))
        o = R.choice([x for x in ST if x != s])[5]
        w3 = "First, %s Then, %s In the end, %s" % (low(o[0]), low(o[1]), low(o[2]))
        return item("Which choice retells this story correctly, in order?<br>%s" % show(s), good, [w1, w2, w3],
                    "A good retelling gives the most important events in the order they happened.")

    def m_order():
        s = R.choice(ST)
        k = R.choice([0, 2])
        o = R.choice([x for x in ST if x != s])[5][R.randrange(3)]
        return item("Which event happens <b>%s</b> in the story?<br>%s" % ("first" if k == 0 else "last", show(s)), s[5][k],
                    [s[5][1], s[5][2 - k], o], "Retell the events in order: %s" % " ".join(s[5]))

    def m_kind():
        if R.random() < 0.2:
            t, k = R.choice(INFO), "informational text"
        else:
            s = R.choice(ST)
            t, k = "<b>%s</b><br>%s" % (s[1], " ".join(s[2])), s[0]
        return item("What kind of text is this?<br>%s" % PAS % t, k, [x for x in KIND_E if x != k], KIND_E[k])

    sets = U.sets([
        ("What happened first and last?", [(m_order, 20)]),
        ("Retell the story", [(m_recount, 20)]),
        ("What is the central message?", [(m_msg, 20)]),
        ("Which detail shows the message?", [(m_detail, 20)]),
        ("Fable, folktale or myth?", [(m_kind, 16), (m_msg, 4)]),
    ])
    body = lesson(
        "<p>Fables, folktales and myths are old stories told around the world. Each one teaches a <b>central message</b> (a lesson or moral).</p>"
        "<ul><li><b>Fable:</b> short, often with talking animals, ends with a clear moral.</li>"
        "<li><b>Folktale:</b> passed down in a culture, often about clever or ordinary people.</li>"
        "<li><b>Myth:</b> explains something in nature, like why the turtle’s shell is cracked.</li></ul>"
        "<p>To find the message: retell the main events in order, find the <b>key detail</b> where the character changes or learns, then ask what readers can learn.</p>",
        [("A crow dropped pebbles into a jar one by one until the water rose.", ["The problem: she could not reach the water.", "Key detail: she kept dropping pebbles.", "She solved it by thinking and not giving up."],
          "Clever thinking and patience can solve a hard problem."),
         ("Turtle ate all the food at the feast, so the birds let him fall.", ["His selfish choice caused his fall.", "The myth also explains his cracked shell."], "Selfish choices can bring lasting trouble.")],
        ["Writing a summary instead of a lesson.", "Choosing a detail from the beginning instead of the moment that teaches the lesson.",
         "Retelling events out of order or adding events that did not happen."])
    faq = [("What is the difference between a fable and a myth?", "A fable teaches a lesson, often with animals. A myth explains how or why something in nature came to be."),
           ("How do key details show the message?", "The message comes from what a character does and what happens because of it. Those moments are the key details."),
           ("Why read stories from many cultures?", "People everywhere tell stories to teach values like honesty, sharing and courage. Comparing them shows how much we have in common.")]
    return dict(code="RL.3.2", std="Recount stories, including fables, folktales, and myths from diverse cultures; determine the central message, lesson, or moral and explain how it is conveyed through key details in the text.",
                title="Fables, Folktales and Myths: Central Message", short="Central message",
                meta="Free Grade 3 reading worksheets: retell fables, folktales and myths from around the world, find the central message and the key details that show it. 100 questions with answers (Common Core RL.3.2).",
                kb="What lesson does the story teach?", ks="Retell the events in order, find the key detail where the character learns, and state the lesson in your own words.",
                body=body, faq=faq, sets=sets)


def low(s):
    return s[0].lower() + s[1:] if not s.startswith(("Ant", "Anansi", "Abuela", "Fox", "Owl", "Turtle", "Rabbit", "Mahina", "Peacock", "Sparrow", "Grandmother", "Hummingbird", "Grasshopper", "Thunder")) else s


UNITS = [("fables-folktales-and-central-message", 24, u_fables)]
