# -*- coding: utf-8 -*-
"""US ELA Grade 4 – reading (RL.4.2, RL.4.5, RI.4.5, RI.4.6, RI.4.8). All passages are written for this site."""
from ela_common import item, lesson, q

PAS = "<span class='pas'>%s</span>"

THEMES = {"honesty": ("Telling the truth is the right thing to do, even when it is hard.", "Honesty"),
          "perseverance": ("If you keep trying, you can reach your goal.", "Never giving up"),
          "teamwork": ("People can do more when they work together.", "Teamwork"),
          "kindness": ("Small acts of kindness can make a big difference.", "Kindness"),
          "patience": ("Good things often come to those who wait.", "Patience"),
          "be-yourself": ("It is better to be yourself than to pretend to be someone else.", "Being yourself"),
          "greed": ("Wanting too much can make you lose what you have.", "Greed"),
          "appearances": ("You should not judge others by how they look.", "Looks"),
          "courage": ("Being brave means doing what is right even when you are afraid.", "Courage"),
          "advice": ("It is wise to listen to good advice.", "Listening"),
          "gratitude": ("Being thankful for what you have brings happiness.", "Thankfulness"),
          "responsibility": ("When you make a promise, you should keep it.", "Keeping promises")}
STORIES = [
    ("Maya broke her mother's favorite vase while playing ball inside. She thought about hiding the pieces, but instead she told her mother what happened. Her mother hugged her and said she was proud of her.", "honesty", "Maya breaks a vase and tells her mother."),
    ("Leo found a ten-dollar bill under a desk at school. He wanted to keep it, but he gave it to the office. The next day a first grader thanked him for returning her field trip money.", "honesty", "Leo returns money he found."),
    ("Ella failed her first swimming test. She practiced every afternoon for a month, even when the water was cold. At the end of the summer, she passed the test and swam across the pool.", "perseverance", "Ella practices until she passes a swimming test."),
    ("Kai's tower of blocks fell down five times. Each time, he looked at what went wrong and built it again with a wider base. On the sixth try, the tower stood taller than he was.", "perseverance", "Kai rebuilds his tower until it stands."),
    ("The class wanted to plant a garden, but the job was too big for one person. Some students dug, some planted seeds and others carried water. By lunchtime, the whole garden was planted.", "teamwork", "The class plants a garden together."),
    ("An ant could not move a big crumb alone. It called its friends, and together they carried the crumb back to the nest.", "teamwork", "Ants carry a crumb together."),
    ("On a rainy day, Owen shared his umbrella with a new student who was getting wet. The new student smiled for the first time all week, and soon the two became good friends.", "kindness", "Owen shares his umbrella with a new student."),
    ("A mouse freed a lion from a hunter's net by chewing through the ropes. The lion had once let the mouse go when it could have eaten it.", "kindness", "A mouse helps a lion who once spared it."),
    ("Nora planted a pumpkin seed and wanted to see a pumpkin the next day. Her grandpa told her to wait. All summer she watered it, and in the fall she grew the biggest pumpkin on the street.", "patience", "Nora waits all summer for her pumpkin to grow."),
    ("Sam wanted to open his birthday present early, but he waited until his party. Inside was the telescope he had always wanted, and he got to share the surprise with all his friends.", "patience", "Sam waits to open his present."),
    ("Ruby pretended to like soccer because all her friends played. She was miserable. When she finally joined the art club, she was happier than ever, and her friends cheered at her art show.", "be-yourself", "Ruby stops pretending and joins the art club."),
    ("A crow put on peacock feathers to look beautiful. The peacocks laughed and chased him away, and the other crows did not want him either.", "be-yourself", "A crow pretends to be a peacock."),
    ("A dog carrying a bone saw its reflection in a pond. It thought the reflection was another dog with a bigger bone. When it snapped at the reflection, its own bone fell into the water.", "greed", "A dog loses its bone trying to get another."),
    ("A boy reached into a jar of nuts and grabbed a huge handful. His fist was too big to pull out of the jar. When he let go of half the nuts, his hand slipped out easily.", "greed", "A boy grabs too many nuts and gets stuck."),
    ("The new student wore old clothes and spoke very quietly. Some kids ignored her. Then the class learned that she could play the violin better than anyone in the school.", "appearances", "A quiet new student surprises the class."),
    ("A tiny, old horse was entered in the race. Everyone laughed at it. But the little horse was steady and strong, and it crossed the finish line first.", "appearances", "A small horse wins a race."),
    ("Ben was scared of the big kids, but when he saw them teasing a first grader, he walked over and told them to stop. The first grader thanked him.", "courage", "Ben stands up for a first grader."),
    ("Grace was afraid of the stage, but her group needed someone to read the poem. She took a deep breath, walked to the microphone and read it loud and clear.", "courage", "Grace reads a poem even though she is afraid."),
    ("A swallow warned the other birds to eat the farmer's seeds before they grew into flax for nets. The birds laughed at the swallow. Later, the farmer used the flax to make nets and caught many birds.", "advice", "Birds ignore a swallow's warning."),
    ("Dad told Zoe to wear her boots on the hike. She wore her new sneakers instead and came home with wet, muddy feet and a blister.", "advice", "Zoe ignores Dad's advice about boots."),
    ("Luis complained that his lunch was boring. Then he met a boy who had no lunch at all. Luis shared his sandwich and decided his lunch was pretty great after all.", "gratitude", "Luis learns to be thankful for his lunch."),
    ("A king had gold, castles and jewels but was never happy. A poor shepherd who sang every day told the king he was happy because he enjoyed what he had.", "gratitude", "A shepherd teaches a king to be thankful."),
    ("Chloe promised to feed her neighbor's cat while they were away. On the day of a big party, she left early to feed the cat first, just as she had promised.", "responsibility", "Chloe keeps her promise to feed a cat."),
    ("Omar told his little brother he would help him build a kite on Saturday. When his friends invited him to the movies, he said no and kept his word.", "responsibility", "Omar keeps his promise to his brother."),
    ("A tortoise and a hare had a race. The hare was so sure he would win that he took a nap. The tortoise kept walking slowly and steadily and won the race.", "perseverance", "A tortoise keeps going and wins a race."),
    ("Three goats could not cross a river alone. The biggest goat made a path, the middle goat found stones and the smallest goat tested which stones were safe. Together they all crossed.", "teamwork", "Three goats cross a river together."),
    ("Ava found a lost puppy in the rain. She dried it off, made signs and walked around the neighborhood until she found its owner.", "kindness", "Ava helps a lost puppy get home."),
    ("A farmer had a goose that laid one golden egg each day. He wanted all the gold at once, so he cut the goose open. There was no gold inside, and now he had no goose.", "greed", "A farmer loses his golden goose."),
    ("Ravi broke his friend's video game by accident. He was afraid his friend would be angry, but he told him the truth and offered to use his allowance to fix it.", "honesty", "Ravi tells his friend he broke the game."),
    ("Mia's grandmother told her to save some of her allowance each week. Mia did, and when her bike broke, she had enough money to fix it herself.", "advice", "Mia follows her grandmother's advice to save.")]


def u_theme(U, P):
    R = U.R

    def m_theme():
        s_, t, summ = R.choice(STORIES)
        wr = [THEMES[x][0] for x in R.sample([k for k in THEMES if k != t], 3)]
        return item("Read the story. What is the theme?<br>" + PAS % s_, THEMES[t][0], wr, "The events show this lesson: %s" % THEMES[t][0])

    def m_story():
        t = R.choice(list(THEMES))
        good = R.choice([x for x in STORIES if x[1] == t])
        wr = [x[2] for x in R.sample([x for x in STORIES if x[1] != t], 3)]
        return item("Which story best shows this theme?<br>%s" % q(THEMES[t][0]), good[2], wr, "In this story, %s" % (good[2][0].lower() + good[2][1:]))

    def m_statement():
        s_, t, summ = R.choice(STORIES)
        wr = [THEMES[t][1] + ".", summ, "The story takes place on a " + R.choice(["sunny", "rainy", "cold", "busy"]) + " day."]
        return item("Read the story. Which sentence states the <b>theme</b> (not the topic or a summary)?<br>" + PAS % s_, THEMES[t][0], wr,
                    "A theme is a full sentence about a lesson for life. A topic is just a word or two, and a summary tells what happens.")

    def m_evidence():
        s_, t, summ = R.choice(STORIES)
        sents = [x.strip() + "." for x in s_.rstrip(".").split(". ")]
        if len(sents) < 3:
            return None
        last = sents[-1]
        others = sents[:-1]
        alt = R.choice([x for x in STORIES if x[1] != t])[0].split(". ")[0].rstrip(".") + "."
        if len(others) < 2:
            return None
        return item("The theme of this story is: <i>%s</i> Which sentence from the story best supports the theme?<br>%s" % (THEMES[t][0], PAS % s_), last,
                    R.sample(others, 2) + [alt], "The ending shows the result that teaches the lesson: <i>%s</i>" % last)

    sets = U.sets([
        ("Find the theme", [(m_theme, 20)]),
        ("Which story shows the theme?", [(m_story, 20)]),
        ("Theme, topic or summary?", [(m_statement, 20)]),
        ("Evidence for the theme", [(m_evidence, 12), (m_theme, 8)]),
        ("Mixed practice", [(m_story, 8), (m_statement, 9), (m_evidence, 3)]),
    ])
    body = lesson(
        "<p>The <b>theme</b> is the lesson or message about life that a story teaches. It is not told directly. You figure it out from what the characters do and what happens to them.</p>"
        "<ul><li>Ask: <i>What did the character learn? What happened because of the character's choices?</i></li>"
        "<li>Write the theme as a <b>full sentence</b>: <i>If you keep trying, you can reach your goal.</i></li>"
        "<li>A <b>topic</b> is one or two words (<i>perseverance</i>). A <b>summary</b> tells what happens. The theme is the lesson.</li></ul>",
        [("<i>A dog with a bone snaps at its reflection and drops its own bone.</i>", ["What happened? It lost what it had.", "Why? It wanted more."], "Wanting too much can make you lose what you have."),
         ("Is <i>Friendship</i> a theme?", ["It is a single word.", "It names a topic, not a lesson."], "No, it is a topic.")],
        ["Writing a summary instead of a lesson.", "Giving a one-word topic as the theme.", "Choosing a lesson that is true in life but not shown in this story."])
    faq = [("What is the theme of a story?", "The central message or life lesson, such as 'Honesty is the best choice.'"),
           ("How is theme different from main idea?", "Main idea tells what a nonfiction text is mostly about. Theme is the lesson a story teaches about life."),
           ("Can a story have more than one theme?", "Yes. Readers can find different lessons, but each one must be supported by details from the story.")]
    return dict(code="RL.4.2", std="Determine a theme of a story, drama, or poem from details in the text; summarize the text.", title="Theme of a Story", short="Theme",
                meta="Free Grade 4 theme worksheets with short stories and fables: find the lesson, tell theme from topic and summary, and use evidence. 100 questions with answers (Common Core RL.4.2).",
                kb="The theme is the lesson a story teaches", ks="Look at what the characters learn. Write the theme as a full sentence about life.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ text structure
STRUCT = {
    "description": ["The giant panda lives in the mountain forests of China. It has a white body with black legs, black ears and black patches around its eyes. Pandas spend most of the day eating bamboo.",
                    "A desert is a very dry place. Some deserts are hot, and some are cold. Plants like cactuses store water in their thick stems.",
                    "The Statue of Liberty is a copper statue in New York Harbor. It is about 151 feet tall from its base to the torch. It is green because the copper changed color over time.",
                    "Honeybees live in large groups called colonies. Each colony has one queen, many female workers and some male drones. The workers make wax and build the honeycomb.",
                    "Saturn is the sixth planet from the sun. It is made mostly of gas and has beautiful rings of ice and rock. Saturn has more than one hundred moons.",
                    "The red fox has orange-red fur, a white chest and a long, bushy tail with a white tip. Its large ears help it hear small animals under the snow.",
                    "A rain forest is warm and wet all year. Tall trees form a roof of leaves called the canopy. Monkeys, parrots and frogs live high in the branches.",
                    "The bald eagle is a large bird with a white head and tail and a dark brown body. Its hooked yellow beak helps it tear fish.",
                    "A cactus has thick, waxy skin that keeps water inside. Instead of leaves, many cactuses have sharp spines that protect them from animals.",
                    "Our classroom has four tables, a reading corner with beanbags and a long window that looks out on the playground."],
    "sequence": ["First, a caterpillar hatches from a tiny egg. Next, it eats leaves and grows bigger. Then it forms a chrysalis. Finally, a butterfly comes out.",
                 "In 1903, the Wright brothers flew the first airplane. In 1927, Charles Lindbergh flew across the Atlantic Ocean alone. In 1969, astronauts landed on the moon.",
                 "To make a paper boat, first fold a sheet of paper in half. Next, fold the corners down to make a triangle. Then fold up the bottom edges. Last, open it and shape the boat.",
                 "In the morning, the farmer milks the cows. After lunch, she fixes fences in the field. In the evening, she feeds the animals before going to bed.",
                 "A seed falls to the ground in autumn. During the winter, it rests under the snow. In spring, it sprouts, and by summer it has become a young plant.",
                 "Before the race, the runners stretched. When the whistle blew, they sprinted off the line. After the race, they shook hands and drank water.",
                 "To wash a dog, first brush out the tangles. Next, wet the fur with warm water. Then rub in the shampoo. Finally, rinse and dry the dog with a towel.",
                 "In 1776, the Declaration of Independence was signed. In 1787, leaders wrote the Constitution. Two years later, George Washington became the first president.",
                 "Water in the ocean warms in the sun and rises as vapor. Later it cools and forms clouds. At last it falls back to earth as rain or snow.",
                 "When we got to the campsite, we set up the tent. After that, we gathered sticks for a fire. That night, we roasted marshmallows."],
    "compare-and-contrast": ["Frogs and toads are both amphibians. Frogs have smooth, wet skin, but toads have dry, bumpy skin. Frogs have long legs for jumping, while toads have shorter legs for walking.",
                             "Alligators and crocodiles look alike. However, an alligator has a wide, U-shaped snout, and a crocodile has a narrow, V-shaped snout.",
                             "Both cats and dogs make good pets. Dogs usually need daily walks. Cats, on the other hand, can use a litter box and like to be more independent.",
                             "Summer and winter are very different seasons. In summer the days are long and warm. In contrast, winter days are short and cold.",
                             "Butterflies and moths both have wings covered in tiny scales. Unlike moths, most butterflies fly during the day.",
                             "A city and a farm are both places where people live and work. A city has many tall buildings and crowds, while a farm has open fields and few neighbors.",
                             "Both the sun and the moon light up the sky. The sun makes its own light. The moon, however, only reflects the sun's light.",
                             "Ponds and lakes both hold fresh water. A pond is small and shallow, but a lake is larger and deeper.",
                             "Bikes and scooters both have wheels and handlebars. Unlike a scooter, a bike has pedals and a seat.",
                             "Rabbits and hares look similar. Hares are bigger and have longer ears, while rabbits are smaller and live in burrows."],
    "cause-and-effect": ["Too little rain fell in the spring. As a result, the crops dried up, and the farmers had less food to sell.",
                         "When people cut down too many trees, animals lose their homes. Because of this, some animals become endangered.",
                         "The earth's plates moved suddenly under the ocean. This caused a huge wave called a tsunami.",
                         "Because the town built a new bike path, more people started riding bikes to work. Therefore, there was less traffic downtown.",
                         "Heavy snow fell all night. Since the roads were covered, the schools closed for the day.",
                         "Plastic bags blow into the ocean. Sea turtles think they are jellyfish and eat them, which can make the turtles sick.",
                         "The sun heated the snow on the mountain. Because the snow melted quickly, the river rose and flooded the valley.",
                         "Leo forgot to put the milk back in the fridge. Since it sat out all day, the milk went sour.",
                         "More people planted flowers in their yards. As a result, more bees and butterflies came to the neighborhood.",
                         "The power went out during the storm. Because of that, the food in the freezer started to thaw."],
    "problem-and-solution": ["Our school had too much trash in the cafeteria. To solve this problem, students started bringing reusable lunch boxes, and the trash was cut in half.",
                             "The town's playground was old and unsafe. The families held a bake sale and raised money to build a new one.",
                             "Many birds were crashing into the library's big windows. The librarian solved the problem by putting stickers on the glass so the birds could see it.",
                             "The garden kept getting eaten by rabbits. One answer was to put a short fence around the vegetables.",
                             "Kids were often late because the crosswalk was busy. The city fixed this by adding a crossing guard in the mornings.",
                             "Our class did not have enough books about science. We wrote letters to a bookstore, and they donated twenty new books.",
                             "The park's pond was full of trash. Volunteers organized a cleanup day, and soon ducks returned to the clean water.",
                             "Many students forgot their water bottles. The school solved the problem by putting water fountains in every hallway.",
                             "The school bus was always crowded. To fix this, the district added a second bus for our neighborhood.",
                             "Our dog kept digging under the fence. Dad found a solution: he buried chicken wire along the bottom of the fence."],
}
SIGNALS = {"description": "for example, such as, also, in addition", "sequence": "first, next, then, finally, in 1903", "compare-and-contrast": "both, but, however, unlike, while",
           "cause-and-effect": "because, as a result, so, since, therefore", "problem-and-solution": "problem, solve, answer, fix, so that"}
ORG = {"description": "a web with the topic in the middle", "sequence": "a timeline or a flow chart of steps", "compare-and-contrast": "a Venn diagram",
       "cause-and-effect": "a chart with arrows from causes to effects", "problem-and-solution": "a chart with a problem box and a solution box"}
NAME = {"description": "description", "sequence": "sequence (chronological order)", "compare-and-contrast": "compare and contrast", "cause-and-effect": "cause and effect",
        "problem-and-solution": "problem and solution"}


def u_text_structure(U, P):
    R = U.R
    KS = list(STRUCT)

    def m_struct():
        k = R.choice(KS)
        p = R.choice(STRUCT[k])
        return item("Read the passage. Which text structure does it use?<br>" + PAS % p, NAME[k], [NAME[x] for x in R.sample([y for y in KS if y != k], 3)],
                    "Clue words like <i>%s</i> show %s." % (SIGNALS[k], NAME[k]))

    def m_signal():
        k = R.choice(KS)
        return item("Which text structure often uses these signal words: <i>%s</i>?" % SIGNALS[k], NAME[k], [NAME[x] for x in R.sample([y for y in KS if y != k], 3)],
                    "These words signal %s." % NAME[k])

    def m_org():
        k = R.choice(KS)
        p = R.choice(STRUCT[k])
        return item("Which graphic organizer would best show the information in this passage?<br>" + PAS % p, ORG[k], [ORG[x] for x in R.sample([y for y in KS if y != k], 3)],
                    "The passage uses %s, so %s fits best." % (NAME[k], ORG[k]))

    def m_which():
        k = R.choice(KS)
        p = R.choice(STRUCT[k])
        wr = [R.choice(STRUCT[x]) for x in R.sample([y for y in KS if y != k], 3)]
        return item("Which passage uses <b>%s</b>?" % NAME[k], p, wr, "This passage is organized by %s." % NAME[k])

    sets = U.sets([
        ("Name the structure", [(m_struct, 20)]),
        ("Signal words", [(m_signal, 5), (m_struct, 15)]),
        ("Graphic organizers", [(m_org, 20)]),
        ("Find the passage", [(m_which, 20)]),
        ("Mixed practice", [(m_struct, 4), (m_org, 6), (m_which, 6), (m_signal, 4)]),
    ])
    body = lesson(
        "<p><b>Text structure</b> is how an author organizes information.</p>"
        "<ul><li><b>Description</b>: tells what something is like (<i>for example, such as</i>).</li>"
        "<li><b>Sequence</b>: tells events or steps in order (<i>first, next, then, in 1903</i>).</li>"
        "<li><b>Compare and contrast</b>: tells how things are alike and different (<i>both, but, however, unlike</i>).</li>"
        "<li><b>Cause and effect</b>: tells why something happened (<i>because, as a result, so</i>).</li>"
        "<li><b>Problem and solution</b>: tells a problem and how it was solved (<i>problem, solve, fix</i>).</li></ul>",
        [("<i>Frogs have smooth skin, but toads have bumpy skin.</i>", ["Two things.", "but shows a difference."], "compare and contrast"),
         ("<i>The garden was eaten by rabbits, so we built a fence.</i>", ["A problem (rabbits) and a fix (fence)."], "problem and solution")],
        ["Choosing sequence because a passage has more than one sentence.", "Mixing up cause and effect with problem and solution: look for a fix.",
         "Deciding from one signal word instead of the whole passage."])
    faq = [("What are the five text structures?", "Description, sequence, compare and contrast, cause and effect, and problem and solution."),
           ("Why does text structure matter?", "Knowing the structure helps you follow the ideas, find information and take notes."),
           ("Can a text use more than one structure?", "Yes. A long article can describe something and then compare it with something else.")]
    return dict(code="RI.4.5", std="Describe the overall structure (e.g., chronology, comparison, cause/effect, problem/solution) of events, ideas, concepts, or information in a text or part of a text.",
                title="Text Structure", short="Text structure",
                meta="Free Grade 4 text structure worksheets: description, sequence, compare and contrast, cause and effect, and problem and solution. 100 questions with answers (Common Core RI.4.5).",
                kb="Text structure is how ideas are organized", ks="Description, sequence, compare and contrast, cause and effect, problem and solution.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ firsthand and secondhand
ACCOUNTS = [("a big snowstorm", "I woke up and could not see out my window. The snow was up to my knees, and my fingers froze while we shoveled.",
             "In January, a storm dropped two feet of snow on the city. Schools closed for three days, and crews worked all night to clear the roads."),
            ("a soccer championship", "My heart was pounding as I ran toward the goal. When the ball hit the net, I screamed and my teammates piled on top of me.",
             "The Tigers won the championship 2 to 1. Their forward scored the winning goal in the last minute of the game."),
            ("the opening of a new library", "I was the first kid through the doors! The new library smelled like fresh paint, and I couldn't wait to see the reading nook.",
             "The new library opened on Saturday. More than five hundred people visited on the first day, according to the city."),
            ("a family trip to the Grand Canyon", "We stood at the edge, and I held Dad's hand tightly. The canyon was so deep that the river looked like a thin ribbon.",
             "The Grand Canyon is about one mile deep. Millions of people visit it each year to see the layers of colorful rock."),
            ("a volcano erupting", "From our window, I saw red lava light up the sky. The ground rumbled, and we could smell smoke even inside the house.",
             "The volcano erupted on Tuesday night. Scientists said the lava flowed for two miles but did not reach any homes."),
            ("a school science fair", "My hands shook as I explained my project to the judges. When they handed me the blue ribbon, I couldn't stop smiling.",
             "Forty students entered the science fair this year. The first-place project tested which paper towel soaks up the most water."),
            ("a whale-watching trip", "Suddenly a huge tail rose out of the water right next to our boat! Cold spray hit my face, and everyone gasped.",
             "Humpback whales travel to warm waters each winter. Tour boats take visitors to watch them from a safe distance."),
            ("the first day at a new school", "I didn't know anyone, and my stomach felt like it was full of butterflies. Then a girl named Zoe asked me to sit with her at lunch.",
             "New students often feel nervous on their first day. Many schools pair new students with a buddy to help them feel welcome."),
            ("a parade", "The drums were so loud I could feel them in my chest. I waved my flag and caught candy thrown from the floats.",
             "The town held its yearly parade on Main Street. Twenty floats and three marching bands took part."),
            ("a power outage", "Everything went dark in the middle of my movie. We lit candles and told ghost stories until the lights flickered back on.",
             "A storm knocked out power to about two thousand homes. The electric company restored power after six hours."),
            ("a hike to a waterfall", "My legs ached on the steep trail, but when I heard the roar of the waterfall, I ran the last part.",
             "The trail to the waterfall is two miles long. It climbs about five hundred feet and is popular with families."),
            ("a museum visit", "I stood under the dinosaur skeleton and felt tiny. Its teeth were longer than my hand!",
             "The museum's dinosaur hall has twelve full skeletons. The largest one is about seventy feet long."),
            ("a hot-air balloon ride", "My stomach dropped as the basket lifted off the ground. Below me, the houses looked like tiny toys.",
             "Hot-air balloons rise because hot air is lighter than cold air. Most balloon rides last about one hour."),
            ("a total solar eclipse", "The sky turned dark in the middle of the day, and the birds stopped singing. I got goosebumps.",
             "During a total solar eclipse, the moon blocks the sun. The sky can stay dark for a few minutes."),
            ("a flood in the town", "Water rushed into our basement, and we carried boxes up the stairs as fast as we could.",
             "Heavy rain caused the river to flood last spring. About one hundred homes had water damage."),
            ("a county fair", "I rode the Ferris wheel three times and won a stuffed tiger at the ring toss!",
             "The county fair runs for one week each August. It has rides, animal shows and a pie contest."),
            ("a field trip to a farm", "I got to hold a baby goat. It was so soft, and it kept nibbling my sleeve.",
             "Farm field trips teach students where food comes from. Many farms offer tours to schools in the fall."),
            ("a big earthquake", "The dishes started rattling, and then the whole house shook. I hid under the kitchen table with my brother.",
             "The earthquake measured 6.2. It caused cracks in some roads, but no one was badly hurt."),
            ("a rocket launch", "I covered my ears as the rocket roared into the sky. The ground shook under my feet.",
             "The rocket launched at 9:30 in the morning. It carried a satellite that will study the weather."),
            ("a talent show", "When I finished my song, the whole gym clapped. My face felt hot, but I was so proud.",
             "Twenty students performed in the school talent show. Acts included singing, dancing and magic tricks.")]
SOURCES = [("a diary written by a girl who lived during the event", "firsthand"), ("a letter from a soldier to his family", "firsthand"),
           ("an autobiography", "firsthand"), ("an interview with someone who saw the event", "firsthand"), ("a photograph taken at the event", "firsthand"),
           ("a speech given by a person who was there", "firsthand"), ("an encyclopedia article", "secondhand"), ("a social studies textbook", "secondhand"),
           ("a biography written many years later", "secondhand"), ("a news report by a writer who interviewed witnesses", "secondhand"),
           ("a history website", "secondhand"), ("a report written by a student about the event", "secondhand"),
           ("a journal kept by an explorer on the trip", "firsthand"), ("a video recorded by someone at the event", "firsthand"), ("an email from a person describing what happened to them", "firsthand"),
           ("a blog post by a hiker about her own climb", "firsthand"), ("a documentary made decades later", "secondhand"), ("a magazine article written from research", "secondhand"),
           ("a children's book about the event written years later", "secondhand"), ("a museum sign explaining the event", "secondhand")]


def u_accounts(U, P):
    R = U.R

    def m_kind():
        ev, a, b = R.choice(ACCOUNTS)
        k = R.choice(["firsthand", "secondhand"])
        t = a if k == "firsthand" else b
        ans = "a firsthand account" if k == "firsthand" else "a secondhand account"
        return item("This passage is about %s. What kind of account is it?<br>%s" % (ev, PAS % t), ans,
                    [x for x in ["a firsthand account", "a secondhand account", "a poem", "a play"] if x != ans],
                    "It is %s: %s" % (ans, "the writer was there and uses I and tells feelings." if k == "firsthand" else "the writer was not there and reports facts."))

    def m_which():
        ev, a, b = R.choice(ACCOUNTS)
        k = R.choice(["firsthand", "secondhand"])
        good = a if k == "firsthand" else b
        others = [x for x in ACCOUNTS if x[0] != ev]
        wr = [b if k == "firsthand" else a] + [(o[2] if k == "firsthand" else o[1]) for o in R.sample(others, 2)]
        return item("Which passage is a <b>%s</b> account of %s?" % (k, ev), good, wr,
                    "%s" % ("A firsthand account is told by someone who was there." if k == "firsthand" else "A secondhand account is told by someone who was not there."))

    def m_source():
        s_, k = R.choice(SOURCES)
        return item("Is <b>%s</b> a firsthand or a secondhand source?" % s_, k + " source", [x for x in ["firsthand source", "secondhand source", "a fiction story", "an opinion piece"] if x != k + " source"],
                    "%s" % ("It comes from someone who was there." if k == "firsthand" else "It comes from someone who learned about the event from others."))

    def m_includes():
        ev, a, b = R.choice(ACCOUNTS)
        k = R.choice(["firsthand", "secondhand"])
        ans = "the writer's own feelings and what the writer saw" if k == "firsthand" else "facts and numbers gathered from other sources"
        wr = [x for x in ["the writer's own feelings and what the writer saw", "facts and numbers gathered from other sources",
                          "made-up characters and a happy ending", "rhyming lines and stanzas"] if x != ans]
        return item("You read a %s account of %s. What is it most likely to include?" % (k, ev), ans, wr,
                    "%s" % ("Firsthand accounts tell personal details and feelings." if k == "firsthand" else "Secondhand accounts give a wider view with facts from many sources."))

    sets = U.sets([
        ("Firsthand or secondhand?", [(m_kind, 20)]),
        ("Kinds of sources", [(m_source, 12), (m_kind, 4), (m_includes, 4)]),
        ("Find the account", [(m_which, 20)]),
        ("What does it include?", [(m_includes, 12), (m_which, 8)]),
        ("Mixed practice", [(m_kind, 4), (m_which, 6), (m_source, 6), (m_includes, 4)]),
    ])
    body = lesson(
        "<p>A <b>firsthand account</b> is written or told by someone who <b>was there</b>. It uses <i>I, me, we</i> and tells what the person saw, heard and felt. Examples: diaries, letters, interviews, autobiographies.</p>"
        "<p>A <b>secondhand account</b> is written by someone who <b>was not there</b>. It uses facts gathered from other sources and gives a wider view. Examples: encyclopedias, textbooks, biographies.</p>"
        "<p>Comparing both kinds gives a fuller picture of an event.</p>",
        [("<i>I felt the ground shake and grabbed my sister's hand.</i>", ["I = the writer was there.", "Feelings and senses."], "firsthand"),
         ("<i>The storm dropped two feet of snow, according to officials.</i>", ["Facts from others.", "No personal feelings."], "secondhand")],
        ["Thinking a secondhand account is less true. Both can be accurate; they give different kinds of information.",
         "Calling a biography firsthand: it is about a person but written by someone else.", "Looking only for the word I; check whether the writer was really there."])
    faq = [("What is a firsthand account?", "An account by someone who experienced or saw the event, such as a diary or an interview."),
           ("What is a secondhand account?", "An account by someone who did not see the event and learned about it from others, such as a textbook."),
           ("Is an autobiography firsthand?", "Yes. An autobiography is the story of a person's life written by that person.")]
    return dict(code="RI.4.6", std="Compare and contrast a firsthand and secondhand account of the same event or topic; describe the differences in focus and the information provided.",
                title="Firsthand and Secondhand Accounts", short="Firsthand and secondhand accounts",
                meta="Free Grade 4 firsthand and secondhand accounts worksheets: compare accounts of the same event and sort sources. 100 questions with answers (Common Core RI.4.6).",
                kb="Firsthand means the writer was there", ks="Firsthand: I saw, I felt (diary, letter). Secondhand: facts from others (textbook, encyclopedia).",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ poems, drama and prose
POEMS = ["The wind is a whisper,<br>the wind is a roar,<br>it rattles the windows<br>and knocks on the door.",
         "Little gray kitten<br>curled up in the sun,<br>dreaming of mice<br>and the races you've won.",
         "Snowflakes drifting,<br>soft and white,<br>cover the town<br>in the quiet night.",
         "I planted a seed<br>in a pot by the door,<br>it grew and it grew<br>till it reached the third floor!",
         "Raindrops on the rooftop,<br>tapping out a tune,<br>puddles in the driveway,<br>sunshine coming soon.",
         "The moon is a lantern<br>that hangs in the sky,<br>it lights up the meadow<br>for owls flying by.",
         "Down by the river<br>the frogs start to sing,<br>a croak and a ribbit<br>to welcome the spring.",
         "My dog has a bone,<br>my cat has a ball,<br>my fish has a castle,<br>but I have them all!",
         "Leaves of orange,<br>leaves of red,<br>crunching softly<br>where I tread.",
         "Waves roll in<br>and waves roll out,<br>the seagulls laugh<br>and dart about."]
DRAMAS = ["MAYA: (looking under the bed) Where is my other shoe?<br>LEO: Did you check the hallway?<br>MAYA: (sighs) I checked everywhere!",
          "GRANDPA: (holding up a fishing pole) Ready for the lake?<br>OWEN: (jumping up) Yes! Can I bait the hook?<br>GRANDPA: (laughing) Only if you're brave.",
          "SCENE 1: A kitchen. Morning.<br>MOM: (pouring cereal) Hurry, the bus comes in five minutes!<br>ELLA: (running in) I can't find my backpack!",
          "KING: (pacing) Who has taken my golden crown?<br>JESTER: (bowing) Perhaps it is on your head, Your Majesty.<br>KING: (touching his head) Oh! So it is.",
          "TEACHER: (pointing to the map) Who can find the Pacific Ocean?<br>SAM: (raising his hand) Me! It's the big blue one on the left.",
          "ACT 2, SCENE 1: A dark forest.<br>FOX: (whispering) Did you hear that?<br>RABBIT: (shaking) It's only the wind… I hope.",
          "COACH: (blowing a whistle) Line up, team!<br>NORA: (tying her shoe) Coming, Coach!<br>COACH: Today we practice passing.",
          "ROBOT: (beeping) Hello. I am here to clean your room.<br>KAI: (amazed) Really? Can you start with the closet?<br>ROBOT: (opening the closet) Oh no.",
          "SCENE 3: The school library.<br>LIBRARIAN: (whispering) Please use your quiet voices.<br>ZOE: (whispering) Sorry! We found a book about dragons.",
          "FARMER: (looking at the sky) Rain is coming.<br>DAUGHTER: (grabbing a basket) I'll pick the tomatoes before it pours!"]
PROSE = ["Maya ran to the window. The rain had finally stopped, and a bright rainbow stretched across the sky. She grabbed her boots and raced outside.",
         "The old lighthouse stood alone on the rocky shore. Every night its light swept across the dark water, guiding ships safely home.",
         "Leo had never seen so many people at the fair. The smell of popcorn filled the air, and music played from every corner.",
         "Grandma opened the dusty trunk in the attic. Inside were old photographs, a silver locket and a letter tied with a blue ribbon.",
         "The puppy tumbled across the yard, chasing a butterfly. Every time it got close, the butterfly floated just out of reach.",
         "On the first day of summer, the twins built a fort in the backyard. They used old blankets, two chairs and a lot of imagination.",
         "The forest was silent except for the crunch of leaves under Ella's feet. Somewhere ahead, an owl hooted.",
         "Owen tied his shoes twice to make sure they were tight. Today was the big race, and he was ready.",
         "The spaceship landed with a soft thump. Captain Rivera looked out the window at the red, dusty ground of Mars.",
         "When the bell rang, the classroom exploded with noise. Chairs scraped, backpacks zipped, and everyone rushed toward the door."]
ELEM = [("stanza", "a group of lines in a poem", "poem"), ("line", "one row of words in a poem", "poem"), ("rhyme", "words that end with the same sound", "poem"),
        ("rhythm", "the beat or pattern of sounds in a poem", "poem"), ("meter", "a regular pattern of strong and weak beats in a poem", "poem"),
        ("cast of characters", "the list of characters at the start of a play", "drama"), ("dialogue", "the words the characters say in a play", "drama"),
        ("stage directions", "instructions in a play that tell actors what to do or how to say lines", "drama"), ("scene", "a part of a play that happens in one place and time", "drama"),
        ("act", "a large section of a play, made of scenes", "drama"), ("paragraph", "a group of sentences about one idea in prose", "prose"),
        ("chapter", "a section of a longer piece of prose, like a novel", "prose"), ("narrator", "the voice that tells a story in prose", "prose"),
        ("alliteration", "the same first sound repeated in nearby words in a poem", "poem"), ("repetition", "a word or line repeated in a poem for effect", "poem"),
        ("free verse", "a poem with no regular rhyme or meter", "poem"), ("props", "objects the actors use on stage in a play", "drama"),
        ("setting description", "the part of a play script that tells where and when a scene happens", "drama"), ("audience", "the people who watch a play", "drama")]


def u_text_types(U, P):
    R = U.R

    def m_type():
        k = R.choice(["poem", "drama", "prose"])
        t = R.choice({"poem": POEMS, "drama": DRAMAS, "prose": PROSE}[k])
        ans = {"poem": "a poem", "drama": "a drama (play)", "prose": "prose (a story)"}[k]
        return item("What kind of text is this?<br>" + PAS % t, ans, [x for x in ["a poem", "a drama (play)", "prose (a story)", "a recipe"] if x != ans],
                    {"poem": "It is written in short lines and has rhythm and rhyme.", "drama": "It has characters' names, dialogue and stage directions in parentheses.",
                     "prose": "It is written in sentences and paragraphs, like a story."}[k])

    def m_elem():
        e, d, k = R.choice(ELEM)
        return item(("What are <b>%s</b>?" if e in ("stage directions", "props") else "What is <b>%s</b>?" if e in ("dialogue", "rhyme", "rhythm", "meter", "alliteration", "repetition", "free verse", "audience", "setting description") else "What is a <b>%s</b>?") % e, d, [x[1] for x in R.sample([y for y in ELEM if y[0] != e], 3)], "A %s is %s." % (e, d))

    def m_name():
        e, d, k = R.choice(ELEM)
        return item("What do we call %s?" % d, e, [x[0] for x in R.sample([y for y in ELEM if y[0] != e], 3)], "That is called a <b>%s</b>." % e)

    def m_belongs():
        e, d, k = R.choice(ELEM)
        ans = {"poem": "poems", "drama": "dramas (plays)", "prose": "prose (stories and novels)"}[k]
        art = "a " if e in ("stanza", "line", "scene", "chapter", "paragraph", "narrator", "cast of characters", "setting description") else "an " if e in ("act", "audience") else ""
        return item("Which kind of writing usually has <b>%s%s</b>?" % (art, e), ans,
                    [x for x in ["poems", "dramas (plays)", "prose (stories and novels)", "dictionaries"] if x != ans], "%s is part of %s." % (e[0].upper() + e[1:], ans))

    def m_find():
        t = R.choice(DRAMAS)
        import re
        dirs = re.findall(r"\(([^)]+)\)", t)
        if not dirs:
            return None
        d = R.choice(dirs)
        return item("Read the play. What are the words <i>(%s)</i> called?<br>%s" % (d, PAS % t), "stage directions", ["dialogue", "a stanza", "the narrator"],
                    "Words in parentheses that tell actors what to do are stage directions.")

    def m_rhyme():
        t = R.choice(POEMS)
        lines = t.split("<br>")
        last = [l.rstrip("!.,?").split()[-1] for l in lines]
        if last[1] == last[3]:
            return None
        other = [w for w in last if w != last[3] and w != last[1]]
        return item("Read the poem. Which word rhymes with <b>%s</b>?<br>%s" % (last[1], PAS % t), last[3], (other + ["tree", "blue", "sand"])[:3],
                    "<b>%s</b> and <b>%s</b> end with the same sound." % (last[1], last[3]))

    sets = U.sets([
        ("Poem, play or prose?", [(m_type, 20)]),
        ("Parts of a poem", [(m_rhyme, 8), (m_elem, 6), (m_name, 6)]),
        ("Parts of a play", [(m_find, 10), (m_belongs, 10)]),
        ("Words about text types", [(m_name, 10), (m_elem, 10)]),
        ("Mixed practice", [(m_type, 8), (m_belongs, 6), (m_rhyme, 2), (m_find, 4)]),
    ])
    body = lesson(
        "<p>Stories can be written in three main forms:</p>"
        "<ul><li><b>Poems</b> are written in <b>lines</b> grouped into <b>stanzas</b>. They often have <b>rhythm</b>, <b>rhyme</b> and <b>meter</b>.</li>"
        "<li><b>Dramas</b> (plays) are written to be acted. They have a <b>cast of characters</b>, <b>dialogue</b> after each character's name, <b>stage directions</b> in parentheses, and are divided into <b>acts</b> and <b>scenes</b>.</li>"
        "<li><b>Prose</b> is written in sentences and <b>paragraphs</b>, often with a <b>narrator</b> and <b>chapters</b>.</li></ul>",
        [("<i>KING: (pacing) Who took my crown?</i>", ["A character's name, then words to say.", "Words in parentheses."], "a drama (play)"),
         ("What is a group of lines in a poem called?", ["Like a paragraph, but in a poem."], "a stanza")],
        ["Calling stage directions dialogue: actors do them, they do not say them.", "Thinking every poem rhymes. Many do not.",
         "Calling a paragraph a stanza."])
    faq = [("What is the difference between a poem and prose?", "A poem is written in lines and stanzas, often with rhythm and rhyme. Prose is written in sentences and paragraphs."),
           ("What are stage directions?", "Notes in a play, usually in parentheses or italics, that tell the actors how to move or speak."),
           ("What is meter in poetry?", "The pattern of stressed and unstressed beats in a line of poetry.")]
    return dict(code="RL.4.5", std="Explain major differences between poems, drama, and prose, and refer to the structural elements of poems (e.g., verse, rhythm, meter) and drama (e.g., casts of characters, settings, descriptions, dialogue, stage directions) when writing or speaking about a text.",
                title="Poems, Drama and Prose", short="Poems, drama and prose",
                meta="Free Grade 4 poems, drama and prose worksheets: stanzas, rhyme and meter, dialogue, stage directions, acts and scenes. 100 questions with answers (Common Core RL.4.5).",
                kb="Poems, plays and stories are built differently", ks="Poems have lines and stanzas. Plays have dialogue and stage directions. Prose has paragraphs.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ reasons and evidence
CLAIMS = [("Students should have recess every day.", ["Running and playing help kids stay healthy.", "Kids pay better attention in class after a break.", "Recess gives students time to make friends."]),
          ("Our town should build a new skate park.", ["Kids need a safe place to skate away from traffic.", "A survey showed that 300 students want a skate park.", "Outdoor activities keep kids active."]),
          ("Everyone should recycle.", ["Recycling saves trees and energy.", "It keeps trash out of landfills.", "Old cans can be made into new products."]),
          ("Dogs make great pets.", ["Dogs are loyal and protect their families.", "Walking a dog helps owners get exercise.", "Dogs can be trained to help people."]),
          ("Kids should read every day.", ["Reading builds a bigger vocabulary.", "Readers often do better in school.", "Books let you learn about new places and ideas."]),
          ("Schools should have gardens.", ["Gardens teach students where food comes from.", "Students can eat the vegetables they grow.", "Working outside is good exercise."]),
          ("People should wear helmets when they ride bikes.", ["Helmets protect the head in a fall.", "Most serious bike injuries are head injuries.", "Many states have helmet laws for kids."]),
          ("Our class should take a field trip to the science museum.", ["The museum has hands-on exhibits about our science unit.", "Students learn more when they can see real examples.", "The museum offers free tickets for school groups."]),
          ("Families should eat dinner together.", ["Talking at dinner helps families stay close.", "Home-cooked meals are often healthier.", "Kids learn to share and take turns talking."]),
          ("Kids should learn to swim.", ["Swimming is a skill that can save your life.", "It is great exercise for the whole body.", "Knowing how to swim makes beach trips safer."]),
          ("Our school should start a recycling club.", ["Our cafeteria throws away hundreds of bottles each week.", "A club would teach students how to sort trash.", "Money from recycling could pay for class trips."]),
          ("Kids should get at least nine hours of sleep.", ["Sleep helps the brain remember what you learned.", "Tired students have trouble paying attention.", "Doctors say children need nine to twelve hours of sleep."]),
          ("The library should stay open on Sundays.", ["Many families are busy during the week.", "Students need a quiet place to study before Monday tests.", "Sunday is the only free day for some parents."]),
          ("Everyone should learn to cook a simple meal.", ["Cooking is a skill you will use your whole life.", "Home cooking can be healthier than fast food.", "Cooking with family is fun and teaches teamwork."]),
          ("Our town should plant more trees.", ["Trees give shade on hot days.", "Trees clean the air we breathe.", "Birds and squirrels need trees for homes."])]
FACTS = ["The sun is a star.", "Water freezes at 32 degrees Fahrenheit.", "A spider has eight legs.", "George Washington was the first president of the United States.",
         "There are seven days in a week.", "The Pacific Ocean is the largest ocean.", "Bees make honey.", "A triangle has three sides.", "Penguins cannot fly.",
         "The library opens at nine o'clock.", "Our class has twenty-four students.", "Frogs lay their eggs in water.", "The Mississippi River flows into the Gulf of Mexico.",
         "An octopus has eight arms.", "Plants need sunlight to make food.", "Mars is called the Red Planet.", "A baseball team has nine players on the field.", "Ice is frozen water.",
         "A year has twelve months.", "Whales are mammals.", "The Statue of Liberty is in New York Harbor.", "Earth goes around the sun.", "Owls are most active at night.", "A hexagon has six sides."]
OPINIONS = ["Summer is the best season.", "Pizza is the tastiest food in the world.", "Cats are better pets than dogs.", "Math is the most fun subject.",
            "The new movie is boring.", "Blue is the prettiest color.", "Soccer is more exciting than baseball.", "Spiders are creepy.", "Homework should be banned.",
            "Our school has the best playground.", "Winter is too cold to enjoy.", "Reading is more fun than watching TV.", "The red bike looks cooler than the blue one.",
            "Everyone should love vegetables.", "That song is the catchiest one this year.", "Hiking is the most relaxing hobby.", "Chocolate ice cream is better than vanilla.",
            "Rainy days are gloomy.", "The best pet is a hamster.", "Art class is more fun than gym.", "Mountains are prettier than beaches.",
            "That book has the best ending ever.", "Everyone should learn to play the piano.", "Pancakes are the perfect breakfast."]


def u_reasons(U, P):
    R = U.R

    def m_support():
        c, rs = R.choice(CLAIMS)
        a = R.choice(rs)
        wr = [R.choice(o[1]) for o in R.sample([x for x in CLAIMS if x[0] != c], 3)]
        return item("An author says: <i>%s</i> Which reason supports this point?" % c, a, wr, "<i>%s</i> gives a reason for the author's point." % a)

    def m_point():
        c, rs = R.choice(CLAIMS)
        ps = PAS % (" ".join(rs))
        wr = [o[0] for o in R.sample([x for x in CLAIMS if x[0] != c], 3)]
        return item("These reasons support one point. What is the author's point?<br>%s" % ps, c, wr, "All three reasons support the point: %s" % c)

    def m_fact():
        a = R.choice(FACTS)
        return item("Which sentence is a <b>fact</b>?", a, R.sample(OPINIONS, 3), "<i>%s</i> can be proved true." % a)

    def m_opinion():
        a = R.choice(OPINIONS)
        return item("Which sentence is an <b>opinion</b>?", a, R.sample(FACTS, 3), "<i>%s</i> tells what someone thinks or feels. Others may disagree." % a)

    def m_which():
        if R.random() < 0.5:
            s_, a = R.choice(FACTS), "a fact"
        else:
            s_, a = R.choice(OPINIONS), "an opinion"
        return item("Is this sentence a fact or an opinion?<br>%s" % q(s_), a, [x for x in ["a fact", "an opinion", "a question", "a command"] if x != a],
                    "%s" % ("It can be checked and proved." if a == "a fact" else "It tells a feeling or belief; it cannot be proved."))

    sets = U.sets([
        ("Reasons that support a point", [(m_support, 20)]),
        ("What is the author's point?", [(m_point, 10), (m_support, 10)]),
        ("Facts", [(m_fact, 14), (m_which, 6)]),
        ("Opinions", [(m_opinion, 14), (m_which, 6)]),
        ("Mixed practice", [(m_support, 5), (m_which, 7), (m_fact, 4), (m_opinion, 4)]),
    ])
    body = lesson(
        "<p>Authors make <b>points</b> (claims) and back them up with <b>reasons</b> and <b>evidence</b>.</p>"
        "<ul><li><b>Point</b>: <i>Kids should learn to swim.</i></li><li><b>Reason</b>: <i>Swimming can save your life.</i></li>"
        "<li><b>Evidence</b>: facts, numbers, examples or quotes that show the reason is true.</li></ul>"
        "<p>A <b>fact</b> can be proved (<i>A spider has eight legs</i>). An <b>opinion</b> tells what someone thinks (<i>Spiders are creepy</i>). Words like <i>best, worst, should, beautiful</i> often signal opinions.</p>",
        [("Point: <i>Everyone should recycle.</i> Which supports it: <i>Recycling saves trees</i> or <i>Dogs are loyal</i>?", ["Only one reason is about recycling."], "Recycling saves trees."),
         ("<i>Pizza is the tastiest food.</i>", ["Can it be proved? No.", "Some people disagree."], "opinion")],
        ["Choosing a true fact that has nothing to do with the author's point.", "Thinking a sentence is a fact because you agree with it.",
         "Thinking a number makes a sentence a fact: <i>Twenty is the best number</i> is still an opinion."])
    faq = [("What is the difference between a reason and evidence?", "A reason tells why the author believes a point. Evidence (facts, numbers, examples) shows that the reason is true."),
           ("How can I tell a fact from an opinion?", "Ask if it can be checked or proved. If yes, it is a fact. If it shows a feeling or judgment, it is an opinion."),
           ("Why should readers look at reasons and evidence?", "To decide whether the author's point is well supported and worth believing.")]
    return dict(code="RI.4.8", std="Explain how an author uses reasons and evidence to support particular points in a text.", title="Reasons, Evidence, Facts and Opinions",
                short="Reasons and evidence", meta="Free Grade 4 reasons and evidence worksheets: match reasons to an author's point and tell facts from opinions. 100 questions with answers (Common Core RI.4.8).",
                kb="Good points are backed by reasons and evidence", ks="Find the author's point, then the reasons that support it. Facts can be proved; opinions cannot.",
                body=body, faq=faq, sets=sets)


UNITS = [("theme", 14, u_theme), ("text-structure", 15, u_text_structure), ("firsthand-and-secondhand-accounts", 16, u_accounts),
         ("poems-drama-and-prose", 17, u_text_types), ("reasons-and-evidence", 18, u_reasons)]
