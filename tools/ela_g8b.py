# -*- coding: utf-8 -*-
"""US ELA Grade 8 – Reading units (RL.8.3, RL.8.6, RI.8.8, RI.8.9). All passages written for this site."""
from ela_common import item, lesson, q
from ela_g8a import IRONY

PAS = "<span class='pas'>%s</span>"

# ------------------------------------------------------------ dramatic irony (RL.8.6)
# (scene, character, what the reader knows, what the character believes, effect s=suspense h=humor)
DRAMA = [("Nora hides behind the curtain while her friends plan a surprise party for her brother, Sam. Later, Sam walks into the kitchen and complains, “Nobody even remembered my birthday.”",
          "Sam", "His friends are planning a surprise party for him.", "Everyone has forgotten his birthday.", "h"),
         ("The reader sees a thief slip a stolen necklace into Marco’s backpack. Marco, whistling, zips up the bag and heads toward the security gate at the mall.",
          "Marco", "A stolen necklace is in his backpack.", "His backpack holds only his own things.", "s"),
         ("Earlier, the narrator explains that the bridge was weakened by the flood. Now Lena drives her truck toward it, thinking, “Almost home. The bridge will get me there in five minutes.”",
          "Lena", "The bridge was weakened by the flood.", "The bridge is a safe, quick way home.", "s"),
         ("Dad secretly bought the exact video game that Kai wanted and wrapped it. Kai sulks at breakfast and says, “I bet I’m getting socks again.”",
          "Kai", "Dad bought him the video game he wanted.", "He is going to get socks.", "h"),
         ("The reader learns that the new student, Ava, is the principal’s daughter. At lunch, Jayden tells Ava, “The principal is the meanest person in the whole school.”",
          "Jayden", "Ava is the principal’s daughter.", "Ava is just an ordinary new student.", "h"),
         ("The scene shows the dog quietly eating the birthday cake in the kitchen. In the living room, Grandma says, “Wait until you see the cake I made. It’s perfect.”",
          "Grandma", "The dog is eating the cake.", "Her cake is sitting safely in the kitchen.", "h"),
         ("The narrator reveals that the wolf is hiding in the barn. Inside, the farmer’s son climbs the ladder to the hayloft, humming, to look for the lost kitten.",
          "the farmer’s son", "A wolf is hiding in the barn.", "The barn is safe and he only needs to find the kitten.", "s"),
         ("The reader knows the letter in Mia’s pocket says she won the art contest. Mia keeps forgetting to open it and tells her friend, “I’m sure I didn’t win anything.”",
          "Mia", "The letter says she won the art contest.", "She did not win anything.", "h"),
         ("The captain has learned that a storm is coming, but he hid the news from the passengers. On deck, Ruth unpacks a picnic and says, “What calm water. Let’s stay out all afternoon.”",
          "Ruth", "A storm is coming.", "The calm weather will last all afternoon.", "s"),
         ("The audience saw the twins switch name tags. The teacher scolds Ellie for talking, but it was really her twin, Ivy, who spoke.",
          "the teacher", "The twins switched name tags, and Ivy was the one talking.", "Ellie is the twin who was talking.", "h"),
         ("The narrator tells us that the friendly hiker who offered to guide the campers is really a poacher hunting the rare owls. The campers thank him and follow him deeper into the forest.",
          "the campers", "The hiker is a poacher hunting rare owls.", "The hiker is a kind guide.", "s"),
         ("Readers know that the old map Theo threw away shows where the treasure is buried. Theo spends the next week digging holes all over the wrong island.",
          "Theo", "The map he threw away shows where the treasure is.", "He can find the treasure without the map.", "h"),
         ("We see Jada’s parents hiding in the hallway with a new puppy. Jada, upset, tells her friend on the phone, “My parents said no pets. Ever.”",
          "Jada", "Her parents have a new puppy for her.", "She will never get a pet.", "h"),
         ("The reader knows the elevator cable is frayed. Mr. Ellis steps in, presses the button for the top floor and says, “Twenty floors in one minute. Can’t beat that.”",
          "Mr. Ellis", "The elevator cable is frayed.", "The elevator is a fast, safe ride.", "s"),
         ("The narrator reveals that the “ghost” in the attic is just the neighbor’s cat. Upstairs, Ben and Ollie whisper about calling a ghost hunter.",
          "Ben and Ollie", "The noise in the attic is just the neighbor’s cat.", "A ghost is living in the attic.", "h"),
         ("The reader knows that the coach has already picked Rosa as team captain. Rosa, nervous, practices a speech about why she deserves a chance.",
          "Rosa", "The coach has already picked her as captain.", "She still has to convince the coach.", "h"),
         ("Earlier, the scene shows the villain poisoning the queen’s goblet. Now the queen raises the goblet and says, “Let us drink to peace.”",
          "the queen", "Her goblet has been poisoned.", "Her drink is safe.", "s"),
         ("Readers know the forecast predicts a blizzard tonight. Carlos packs only a light jacket for his drive across the mountains, saying, “It’s spring. I won’t need a heavy coat.”",
          "Carlos", "A blizzard is coming tonight.", "The weather will be mild.", "s"),
         ("The reader sees Tanya’s brother eat the last slice of pizza and hide the box. Tanya blames the dog and gives it a long lecture.",
          "Tanya", "Her brother ate the last slice of pizza.", "The dog ate the pizza.", "h"),
         ("The audience learns that the bank robbers are hiding in the abandoned train station. Detective Park decides to take a shortcut through that station on her way home.",
          "Detective Park", "The bank robbers are hiding in the train station.", "The train station is an empty shortcut.", "s"),
         ("We know the boy Grace has a crush on wrote the anonymous poem in her locker. Grace complains to him, “Whoever wrote this poem is a terrible poet.”",
          "Grace", "The boy she likes wrote the poem.", "The poem came from someone she doesn’t know.", "h"),
         ("The narrator explains that the ice on the pond is dangerously thin. Leo laces up his skates and announces, “I’m going to skate all the way to the middle.”",
          "Leo", "The ice on the pond is dangerously thin.", "The ice is thick enough to skate on.", "s"),
         ("Readers know Aunt Bea secretly entered Dev’s cookies in the county fair. Dev sighs, “My cookies will never be good enough for anyone but my family.”",
          "Dev", "His cookies have been entered in the county fair.", "Nobody outside his family will ever judge his cookies.", "h"),
         ("The audience sees the brakes on the go-kart come loose. Hannah, grinning, says, “Watch me go down Thunder Hill without slowing down once!”",
          "Hannah", "The brakes on her go-kart have come loose.", "Her go-kart is working perfectly.", "s"),
         ("The reader knows the man asking for directions is the famous author Omar admires. Omar, busy, gives him quick directions and hurries away.",
          "Omar", "The man is the famous author he admires.", "The man is just a stranger asking for directions.", "h"),
         ("The narrator reveals that the friendly new neighbor is a spy watching the scientist next door. The scientist invites her in to see his newest invention.",
          "the scientist", "His new neighbor is a spy.", "His new neighbor is simply friendly and curious.", "s")]
# (situation, why it is situational irony)
SIT = ["A fire station burns down because its smoke alarm was broken.",
       "A spelling bee champion misspells the word “champion” on her trophy order.",
       "A marriage counselor files for divorce.",
       "A police station is robbed while officers attend a crime-prevention meeting.",
       "The swim coach cannot swim.",
       "A traffic jam makes everyone late for a meeting about reducing traffic.",
       "The weather reporter gets caught in a storm she did not predict.",
       "A sign that says “Keep off the grass” is posted in the middle of the lawn.",
       "A lifeguard has to be rescued from the pool.",
       "After years of saving to buy a car, Tom wins one in a contest the day after he buys his.",
       "The world’s best locksmith locks himself out of his own house.",
       "A dentist has the most cavities in town.",
       "The class clown becomes the strictest teacher in the school.",
       "A safety poster falls off the wall and hits a worker.",
       "The pilot who gives a talk about the joys of flying is afraid of heights."]
IRONY_TYPES = {"dramatic irony": "In <b>dramatic irony</b>, the reader knows something a character does not.",
               "situational irony": "In <b>situational irony</b>, the opposite of what you expect happens.",
               "verbal irony": "In <b>verbal irony</b>, a speaker says the opposite of what they mean.",
               "foreshadowing": "<b>Foreshadowing</b> hints at what will happen later."}
EFFECT = {"s": "suspense, because readers fear what will happen to the character", "h": "humor, because readers see the character’s mistake"}
EFFECT_WR = ["surprise, because the ending shocks readers who knew nothing", "confusion, because readers do not know what is happening"]


def plural(c):
    return " and " in c or c in ("the campers",)


def u_dramatic(U, P):
    R = U.R

    def m_type():
        k = R.choice(["dramatic irony", "situational irony", "verbal irony"])
        s = R.choice(DRAMA)[0] if k == "dramatic irony" else R.choice(SIT) if k == "situational irony" else R.choice(IRONY)[0]
        return item("What kind of irony is in this passage?<br>%s" % PAS % s, k, [x for x in IRONY_TYPES if x != k], IRONY_TYPES[k])

    def m_knows():
        t = R.choice(DRAMA)
        o = R.sample([x for x in DRAMA if x != t], 2)
        return item("What does the reader know that %s %s not?<br>%s" % (t[1], "do" if plural(t[1]) else "does", PAS % t[0]), t[2], [t[3], o[0][2], o[1][2]],
                    "%s %s something false: %s The reader knows the truth." % (t[1][0].upper() + t[1][1:], "believe" if plural(t[1]) else "believes", t[3]))

    def m_believe():
        t = R.choice(DRAMA)
        o = R.sample([x for x in DRAMA if x != t], 2)
        return item("What %s %s believe?<br>%s" % ("do" if plural(t[1]) else "does", t[1], PAS % t[0]), t[3], [t[2], o[0][3], o[1][3]],
                    "This belief is wrong, and the reader can see it. That gap creates dramatic irony.")

    def m_effect():
        t = R.choice(DRAMA)
        return item("What effect does the dramatic irony create in this passage?<br>%s" % PAS % t[0], EFFECT[t[4]],
                    [EFFECT["h" if t[4] == "s" else "s"]] + EFFECT_WR,
                    "When the character’s mistake could lead to danger, readers feel suspense. When it is harmless, readers laugh.")

    sets = U.sets([
        ("What does the reader know?", [(m_knows, 20)]),
        ("What does the character believe?", [(m_believe, 20)]),
        ("Which kind of irony?", [(m_type, 20)]),
        ("Suspense or humor?", [(m_effect, 20)]),
        ("Mixed practice", [(m_type, 10), (m_knows, 5), (m_effect, 5)]),
    ])
    body = lesson(
        "<p><b>Dramatic irony</b> happens when the reader or audience knows something that a character does not.</p>"
        "<ul><li>Find what the <b>reader</b> learns (often from the narrator or another scene).</li>"
        "<li>Find what the <b>character</b> believes.</li>"
        "<li>Ask about the effect: if the gap could lead to danger, it builds <b>suspense</b>; if it is harmless, it creates <b>humor</b>.</li></ul>"
        "<p>Compare: <b>situational irony</b> is an unexpected outcome, and <b>verbal irony</b> is saying the opposite of what you mean.</p>",
        [("The reader knows the ice is thin. Leo says, “I’m going to skate to the middle.”", ["Reader: the ice is thin.", "Leo: the ice is safe."], "suspense"),
         ("A fire station burns down.", ["No one in the story is unaware of anything.", "The outcome is the opposite of what we expect."], "situational irony")],
        ["Mixing up what the reader knows with what the character believes.", "Calling every surprise dramatic irony; it needs a gap in knowledge.",
         "Forgetting that dramatic irony can be funny as well as tense."])
    faq = [("Where does dramatic irony come from?", "From a narrator, another scene, or the audience seeing something a character cannot."),
           ("Is dramatic irony only in plays?", "No. It appears in novels, stories, movies and even commercials."),
           ("Why do authors use it?", "It makes readers lean in: they worry about the character or laugh at the mistake before the character finds out.")]
    return dict(code="RL.8.6", std="Analyze how differences in the points of view of the characters and the audience or reader (e.g., created through the use of dramatic irony) create such effects as suspense or humor.",
                title="Dramatic Irony: Suspense and Humor", short="Dramatic irony",
                meta="Free Grade 8 dramatic irony worksheets: compare what the reader knows with what a character believes, tell dramatic, situational and verbal irony apart, and explain suspense or humor. 100 questions with answers (Common Core RL.8.6).",
                kb="The reader knows, the character doesn’t", ks="Dramatic irony is a gap between what readers know and what a character believes. It creates suspense or humor.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ dialogue and incidents (RL.8.3)
# (line, character, trait, trait group, 3 wrong traits)
DLG = [("“Take my umbrella. I don’t mind getting wet,” said Ivy, handing it to the shivering stranger.", "Ivy", "generous", "kind", ["selfish", "nervous", "boastful"]),
       ("“I scored every goal in that game. Honestly, the team would be nothing without me,” Rick said.", "Rick", "boastful", "proud", ["humble", "shy", "forgetful"]),
       ("“Are you sure it’s safe? What if the boat tips over? What if there are sharks?” asked Paolo.", "Paolo", "anxious", "fear", ["reckless", "cheerful", "rude"]),
       ("“Rules are rules. If you’re one minute late, you don’t get in,” the guard said flatly.", "the guard", "strict", "strict", ["easygoing", "cheerful", "forgetful"]),
       ("“I know I lost, but I learned a lot. I’ll beat my time next year,” Leah said with a smile.", "Leah", "determined", "brave", ["bitter", "lazy", "jealous"]),
       ("“Why should I help? It’s not my mess,” said Darren, stepping over the spilled paint.", "Darren", "selfish", "selfish", ["generous", "honest", "curious"]),
       ("“Oh, I’m not that good. The others worked just as hard,” said Maya, holding the trophy.", "Maya", "humble", "humble", ["boastful", "angry", "lazy"]),
       ("“What’s inside that cave? How old is it? Can we go in?” Ruben asked, already climbing.", "Ruben", "curious", "curious", ["bored", "timid", "dishonest"]),
       ("“I broke the window. It was my baseball, not Jake’s,” Hector told the neighbor.", "Hector", "honest", "honest", ["sneaky", "cowardly", "arrogant"]),
       ("“Whatever. I’ll do it later. Or tomorrow. Or never,” yawned Trent.", "Trent", "lazy", "lazy", ["hardworking", "anxious", "generous"]),
       ("“Don’t worry, I’ll go first and check the path,” said Amara, stepping into the dark tunnel.", "Amara", "brave", "brave", ["cowardly", "selfish", "forgetful"]),
       ("“Why does she always get the solo? It should be me,” Bella muttered, glaring across the room.", "Bella", "jealous", "jealous", ["grateful", "humble", "cheerful"]),
       ("“Good morning, everyone! Isn’t it a beautiful day to learn?” sang Mr. Diaz.", "Mr. Diaz", "cheerful", "cheerful", ["gloomy", "strict", "nervous"]),
       ("“Thank you so much. I’ll never forget that you helped me,” Lucia told the nurse.", "Lucia", "grateful", "grateful", ["ungrateful", "boastful", "lazy"]),
       ("“Move. You’re in my way,” Victor snapped at the younger kids.", "Victor", "rude", "rude", ["polite", "shy", "patient"]),
       ("“Let’s jump off the roof into the pool! What could go wrong?” Zach shouted.", "Zach", "reckless", "reckless", ["cautious", "honest", "gloomy"]),
       ("“Take your time. We can try again as many times as you need,” said Coach Lin.", "Coach Lin", "patient", "patient", ["impatient", "boastful", "sneaky"]),
       ("“I… I don’t really like talking in front of people,” Nadia whispered, staring at her shoes.", "Nadia", "shy", "fear", ["confident", "rude", "lazy"]),
       ("“I told Mom you broke the lamp. Now she won’t blame me,” Cole whispered with a grin.", "Cole", "sneaky", "dishonest", ["loyal", "honest", "humble"]),
       ("“I don’t care what the others say. Sam is my friend, and I’m sitting with him,” said Elena.", "Elena", "loyal", "loyal", ["disloyal", "lazy", "anxious"]),
       ("“Let’s list every option before we decide. Then we’ll compare costs,” said Priya.", "Priya", "thoughtful", "careful", ["reckless", "rude", "boastful"]),
       ("“It’s hopeless. Nothing ever works out for me,” Gavin groaned.", "Gavin", "pessimistic", "gloomy", ["optimistic", "boastful", "curious"]),
       ("“We’ll find a way. Every problem has a solution,” said Grandpa, rolling up his sleeves.", "Grandpa", "optimistic", "cheerful", ["pessimistic", "lazy", "rude"]),
       ("“Wait, where did I put my keys? And my phone? And why am I in the kitchen?” Uncle Joe muttered.", "Uncle Joe", "forgetful", "forgetful", ["organized", "boastful", "brave"]),
       ("“You can borrow my notes, and I’ll explain the parts you missed,” Kenji offered.", "Kenji", "helpful", "kind", ["selfish", "boastful", "reckless"]),
       ("“I don’t need anyone’s help. I can fix the engine myself,” Mara insisted, wiping grease from her hands.", "Mara", "independent", "proud", ["helpless", "timid", "lazy"]),
       ("“If you tell the coach, I’ll make sure nobody talks to you again,” Blake threatened.", "Blake", "bullying", "rude", ["kind", "honest", "shy"]),
       ("“Every label faces forward, and the cans are sorted by color,” Nina said, smoothing the shelf.", "Nina", "organized", "careful", ["careless", "lazy", "reckless"]),
       ("“I said I would be here at six, and I meant it,” said Abe, arriving in the pouring rain.", "Abe", "dependable", "loyal", ["unreliable", "boastful", "rude"]),
       ("“Get out of the way! I’m not waiting another second!” yelled Ms. Grant at the slow line.", "Ms. Grant", "impatient", "angry", ["patient", "shy", "grateful"])]
# (incident, character, decision it provokes, 3 wrong decisions)
INC = [("Lena overhears that the town bakery will close unless it raises $500. That night she empties her piggy bank and starts writing a list of bake sale ideas.",
        "Lena", "to help raise money to save the bakery", ["to open her own bakery", "to stop buying bread", "to move to another town"]),
       ("When Jamal sees older kids tease his little brother at the bus stop, he walks over and stands between them.",
        "Jamal", "to protect his little brother", ["to join the teasing", "to walk away and ignore it", "to find a new bus stop"]),
       ("After failing her driving test for the second time, Rosa signs up for weekly lessons with an instructor.",
        "Rosa", "to keep working until she passes", ["to give up driving forever", "to buy a new car", "to blame the instructor"]),
       ("A stray dog follows Theo home in the rain and sits shivering on his porch. Theo opens the door and grabs a towel.",
        "Theo", "to take care of the stray dog", ["to chase the dog away", "to call the police", "to stay inside and ignore it"]),
       ("When the team captain twists her ankle before the final, Coach Reyes looks down the bench and calls, “Sofia, you’re in.”",
        "Coach Reyes", "to give Sofia a chance to play", ["to cancel the game", "to play the final himself", "to forfeit the game"]),
       ("Ming finds a wallet with $200 and an ID on the sidewalk. He checks the address and starts walking toward Oak Street.",
        "Ming", "to return the wallet to its owner", ["to keep the money", "to throw the wallet away", "to buy a gift with the money"]),
       ("After reading that plastic is choking sea turtles, Ana pulls every plastic bag from the kitchen drawer and buys a cloth one.",
        "Ana", "to use less plastic", ["to adopt a sea turtle", "to become a scientist", "to stop going to the beach"]),
       ("Hearing her grandmother cough all winter, Keisha starts riding her bike to the pharmacy every week to pick up her medicine.",
        "Keisha", "to help care for her grandmother", ["to become a doctor", "to stop visiting her grandmother", "to buy a new bike"]),
       ("When the school cancels the art club because no teacher can lead it, Diego emails the principal and offers to organize it himself.",
        "Diego", "to try to save the art club", ["to quit making art", "to switch schools", "to join a sports team"]),
       ("A message on the radio warns that the river will flood by midnight. Mr. Ortiz starts loading the family’s photos and papers into the truck.",
        "Mr. Ortiz", "to leave before the flood", ["to go fishing on the river", "to ignore the warning", "to build a boat"]),
       ("Olivia’s best friend admits she copied Olivia’s essay. Olivia takes a deep breath and walks toward the teacher’s desk.",
        "Olivia", "to tell the teacher the truth", ["to copy her friend’s essay", "to tear up her essay", "to drop the class"]),
       ("After his little sister asks why he never reads with her anymore, Ben closes his laptop and picks up her favorite picture book.",
        "Ben", "to spend more time with his sister", ["to buy his sister a laptop", "to stop reading forever", "to ask his parents for help"]),
       ("When the bus breaks down miles from the stadium, Coach Patel tells the team, “Lace up. We’re running the rest of the way.”",
        "Coach Patel", "to get the team to the game on foot", ["to cancel the game", "to wait all day for a new bus", "to fix the bus himself"]),
       ("Noticing that the new girl eats alone every day, Hana picks up her tray and walks to the empty table.",
        "Hana", "to make friends with the new girl", ["to complain about the cafeteria", "to sit alone too", "to change her lunch period"]),
       ("When his grandfather says the old family farm might be sold, Luis asks if he can spend the summer learning to run it.",
        "Luis", "to help keep the family farm", ["to buy the farm next door", "to move to the city", "to sell the farm himself"]),
       ("Kara finds out that the science fair is tomorrow, not next week. She calls her partner and says, “No sleep tonight. Bring the batteries.”",
        "Kara", "to finish the project overnight", ["to skip the science fair", "to start a new project next week", "to ask for an extension"]),
       ("After a storm knocks down the neighbor’s fence, Pedro and his father pick up their tools and head next door.",
        "Pedro and his father", "to help repair the neighbor’s fence", ["to build a fence of their own", "to report the neighbor", "to sell their tools"]),
       ("When Ella learns that the library is cutting its hours, she starts a petition and asks every student to sign.",
        "Ella", "to fight to keep the library open", ["to stop reading books", "to buy books online", "to work at the library"]),
       ("The night before the play, the lead actor gets sick. Mina, who knows every line, raises her hand when the director asks for help.",
        "Mina", "to take over the lead role", ["to quit the play", "to write a new play", "to watch from the audience"]),
       ("After his phone bill shows $300 in game charges, Owen deletes the game and hands his mom his allowance.",
        "Owen", "to pay back the money and stop playing", ["to buy more game items", "to hide the bill", "to get a new phone"]),
       ("When a classmate drops her books in the crowded hallway, Malik stops and kneels down even though the bell is ringing.",
        "Malik", "to help his classmate even if he is late", ["to hurry to class", "to laugh at the mess", "to take her books"]),
       ("Jess reads that the local shelter has too many cats. She makes a poster and starts asking neighbors if anyone can adopt.",
        "Jess", "to help find homes for the cats", ["to open a pet store", "to adopt every cat herself", "to stop visiting the shelter"]),
       ("After the referee makes a bad call against the other team, Carmen tells him, “Our player stepped out of bounds first.”",
        "Carmen", "to be honest even though it helps the other team", ["to argue for her own team", "to leave the game", "to blame the referee"]),
       ("When his best friend moves across the country, Arjun sets an alarm to video-call him every Sunday morning.",
        "Arjun", "to stay in touch with his friend", ["to forget his friend", "to move away too", "to find a new best friend"]),
       ("Hearing that the canned food drive is far from its goal, Zoe organizes a basketball game where the ticket is two cans.",
        "Zoe", "to help the food drive reach its goal", ["to cancel the food drive", "to start a basketball team", "to buy the food herself"]),
       ("When Mateo’s little cousin is too scared to swim, Mateo wades into the shallow end and holds out his hands.",
        "Mateo", "to help his cousin learn to swim", ["to leave the pool", "to push his cousin in", "to swim laps alone"]),
       ("After seeing trash pile up in the park, Ruby and her friends meet on Saturday with gloves and garbage bags.",
        "Ruby", "to clean up the park", ["to stop going to the park", "to complain to the newspaper", "to plant a garden"]),
       ("When the school bus driver mentions it is her last week before retiring, the class starts collecting signatures for a giant card.",
        "the class", "to thank the bus driver", ["to find a new bus driver", "to walk to school", "to plan a field trip"]),
       ("Daniel realizes he promised to help his aunt move on the same day as the big game. He calls his coach to explain he will miss it.",
        "Daniel", "to keep his promise to his aunt", ["to skip helping his aunt", "to move in with his aunt", "to quit the team"]),
       ("After hearing that the town pool will close for lack of lifeguards, Tasha signs up for a lifeguard training course.",
        "Tasha", "to become a lifeguard so the pool can stay open", ["to swim in the ocean instead", "to build her own pool", "to stop swimming"])]


def cap1(s):
    return s[0].upper() + s[1:]


def u_dialogue(U, P):
    R = U.R

    def m_trait():
        t = R.choice(DLG)
        return item("What does this line of dialogue reveal about %s?<br>%s" % (t[1], PAS % t[0]), t[2], t[4],
                    "%s’s words show that %s is %s." % (cap1(t[1]), t[1], t[2]))

    def m_reveal():
        t = R.choice(DLG)
        o = R.sample([x for x in DLG if x[3] != t[3] and x[2] not in t[4]], 3)
        art = "an" if t[2][0] in "aeiou" else "a"
        stem = R.choice(["Which line of dialogue best shows %s <b>%s</b> character?", "Which line would %s <b>%s</b> character most likely say?"]) % (art, t[2])
        return item(stem, t[0], [x[0] for x in o], "This line shows that the speaker is %s." % t[2])

    def m_dec():
        t = R.choice(INC)
        return item("What decision does this incident lead %s to make?<br>%s" % (t[1], PAS % t[0]), t[2], t[3],
                    "The incident pushes %s to act, and the actions show the decision." % t[1])

    sets = U.sets([
        ("What does the dialogue reveal?", [(m_trait, 20)]),
        ("Which line fits the character?", [(m_reveal, 20)]),
        ("Incidents that lead to decisions", [(m_dec, 20)]),
        ("Dialogue and character", [(m_reveal, 13), (m_trait, 7)]),
        ("Mixed practice", [(m_dec, 9), (m_reveal, 11)]),
    ])
    body = lesson(
        "<p>Authors move a story forward and show who characters are through <b>dialogue</b> and <b>incidents</b> (events).</p>"
        "<ul><li><b>Dialogue reveals character</b>: what a character says, and how, shows traits. <i>“Take my umbrella. I don’t mind getting wet.”</i> → generous</li>"
        "<li><b>Incidents provoke decisions</b>: an event makes a character choose. Look at what the character does right after.</li>"
        "<li><b>Decisions propel the action</b>: each choice leads to the next event in the plot.</li></ul>",
        [("“Why should I help? It’s not my mess,” said Darren.", ["He refuses to help.", "He thinks only of himself."], "Darren is selfish."),
         ("Ming finds a wallet with an ID and walks toward the address.", ["The incident: finding the wallet.", "The action: walking to the address."], "Ming decides to return the wallet.")],
        ["Judging a character by one word instead of the whole line and the action around it.", "Ignoring tone words like snapped, whispered or grinned.",
         "Guessing a decision the text does not support."])
    faq = [("How is a trait different from a feeling?", "A feeling, like sad, can change quickly. A trait, like generous, is part of who the character is."),
           ("Why do authors show traits through dialogue?", "Showing lets readers draw their own conclusions, which is more engaging than being told."),
           ("What does propel the action mean?", "It means pushing the plot forward: one event or line causes the next thing to happen.")]
    return dict(code="RL.8.3", std="Analyze how particular lines of dialogue or incidents in a story or drama propel the action, reveal aspects of a character, or provoke a decision.",
                title="Dialogue, Incidents and Character", short="Dialogue and character",
                meta="Free Grade 8 reading worksheets on dialogue and incidents: infer character traits from what characters say and explain the decisions that events provoke. 100 questions with answers (Common Core RL.8.3).",
                kb="What they say shows who they are", ks="Lines of dialogue reveal character traits, and incidents push characters to make decisions that move the plot.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ relevant and irrelevant evidence (RI.8.8)
# (claim, relevant evidence x3, irrelevant evidence x3)
CLAIM = [("Schools should plant vegetable gardens.", ["Students who grow vegetables are more likely to eat them.", "Garden lessons teach science topics like soil and plant growth.", "School gardens can supply fresh food for the cafeteria."],
          ["Gardens come in many shapes and sizes.", "The first lawn mower was invented in England.", "Many people enjoy the color of tomatoes."]),
         ("Our town needs more bike lanes.", ["Bike lanes cut traffic accidents involving cyclists.", "A survey found that 60 percent of residents would bike more if lanes were safer.", "Cities with bike lanes report less traffic during rush hour."],
          ["Bicycles were invented more than two hundred years ago.", "Many bikes come in bright colors.", "Some famous athletes ride bikes in races overseas."]),
         ("Middle school students should get more sleep.", ["Doctors say teenagers need eight to ten hours of sleep each night.", "Well-rested students score higher on tests.", "Lack of sleep is linked to more sports injuries."],
          ["Some animals sleep standing up.", "Pajamas are sold in many styles.", "Dreams were studied by ancient philosophers."]),
         ("Our school should start a recycling program.", ["The school throws away about two tons of paper each year.", "Recycling paper saves trees and energy.", "Nearby schools with recycling programs cut their trash costs."],
          ["Paper was first made in China.", "Some trash cans have wheels.", "Many students prefer blue folders."]),
         ("Dogs make excellent pets for families.", ["Dogs encourage families to exercise through daily walks.", "Studies show that petting a dog can lower stress.", "Caring for a dog teaches children responsibility."],
          ["Wolves live in packs in the wild.", "Some dogs have spots.", "The word dog is short and easy to spell."]),
         ("The library should stay open on weekends.", ["Many families can visit only on Saturdays.", "Students use library computers to finish homework.", "Weekend story hours bring in hundreds of children each month."],
          ["The library building is made of red brick.", "Libraries existed in ancient Egypt.", "Some books have hard covers."]),
         ("Teens should learn to cook.", ["Cooking at home is usually cheaper than eating out.", "Teens who cook tend to eat more fruits and vegetables.", "Knowing how to cook helps young adults live on their own."],
          ["Some kitchens have tile floors.", "Chef hats are tall and white.", "Forks were not common in Europe until the 1600s."]),
         ("Our town should build a new skate park.", ["Hundreds of teens now skate in busy parking lots.", "A skate park gives teens a safe place to be active.", "Towns with skate parks report fewer skating injuries on streets."],
          ["Skateboards were first made in California.", "Some skateboards have colorful designs.", "Professional skaters travel to many countries."]),
         ("Students should learn a second language.", ["Speaking two languages can lead to more job opportunities.", "Learning a language helps students understand other cultures.", "Research links bilingual skills to better problem solving."],
          ["English has borrowed many words from French.", "Some dictionaries are very heavy.", "Alphabets have different numbers of letters."]),
         ("Screen time should be limited before bed.", ["Light from screens can make it harder to fall asleep.", "Students who stop using phones an hour before bed sleep longer.", "Late-night messages often wake people up."],
          ["The first television was black and white.", "Some phones come in many colors.", "Video games are popular around the world."]),
         ("The city should plant more trees downtown.", ["Trees cool streets on hot summer days.", "Tree roots help soak up stormwater and prevent flooding.", "Shoppers spend more time on streets lined with trees."],
          ["Some trees are hundreds of years old.", "Maple trees turn red in the fall.", "Wood is used to make pencils."]),
         ("Our school should have longer lunch periods.", ["Many students now have only ten minutes to eat after waiting in line.", "Rushed students often throw away half their food.", "Students who eat full meals focus better in the afternoon."],
          ["The cafeteria was painted last summer.", "Pizza is a popular lunch in many countries.", "Some lunchboxes have cartoon characters."]),
         ("People should wear helmets when skiing.", ["Helmets reduce the risk of serious head injury.", "Most ski patrol members wear helmets.", "Helmet use has cut ski injuries at many resorts."],
          ["Skiing began thousands of years ago in Scandinavia.", "Ski jackets come in bright colors.", "Some mountains are taller than others."]),
         ("Our town should hold a weekly farmers market.", ["A farmers market helps local farmers earn money.", "Fresh produce sold locally is often cheaper and fresher.", "Markets bring neighbors together and boost nearby shops."],
          ["Farmers wake up early.", "Some vegetables are purple.", "Tractors are very heavy machines."]),
         ("Students should take music classes.", ["Learning an instrument improves memory and concentration.", "Playing in a band teaches teamwork.", "Music students often do well in math."],
          ["The piano has eighty-eight keys.", "Some songs are very old.", "Concert tickets can be expensive."]),
         ("Zoos should focus on protecting endangered species.", ["Breeding programs have saved animals like the California condor.", "Zoos can return healthy animals to the wild.", "Visitors who learn about endangered animals are more likely to help them."],
          ["Penguins are popular with zoo visitors.", "Some zoos sell stuffed animals.", "The first zoo opened thousands of years ago."])]


def u_evidence(U, P):
    R = U.R

    def m_rel():
        t = R.choice(CLAIM)
        o = R.choice([x for x in CLAIM if x != t])
        return item("Which piece of evidence is <b>relevant</b> to this claim?<br>%s" % q(t[0]), R.choice(t[1]), R.sample(t[2], 2) + [R.choice(o[1])],
                    "Relevant evidence directly supports the claim. Facts that are only about the same topic, or about another topic, do not.")

    def m_irr():
        t = R.choice(CLAIM)
        return item("Which piece of evidence is <b>irrelevant</b> to this claim?<br>%s" % q(t[0]), R.choice(t[2]), t[1],
                    "This fact may be true and on the same topic, but it does not help prove the claim.")

    def m_claim():
        t = R.choice(CLAIM)
        o = R.sample([x for x in CLAIM if x != t], 3)
        return item("Which claim does this evidence support?<br>%s" % q(R.choice(t[1])), t[0], [x[0] for x in o],
                    "The evidence gives a reason for this claim.")

    def m_why():
        t = R.choice(CLAIM)
        e = R.choice(t[2])
        good = "It is about the topic but does not support the claim."
        wr = ["It directly proves the claim.", "It is an opinion, so it cannot be used.", "It is too long to be evidence."]
        return item("A writer claims: %s<br>Why is this evidence weak support?<br>%s" % (q(t[0]), q(e)), good, wr,
                    "Evidence must show why the claim is true. This fact is only loosely connected to the topic.")

    sets = U.sets([
        ("Find relevant evidence", [(m_rel, 20)]),
        ("Spot irrelevant evidence", [(m_irr, 20)]),
        ("Match evidence to the claim", [(m_claim, 20)]),
        ("Why is it weak?", [(m_why, 10), (m_rel, 10)]),
        ("Mixed practice", [(m_rel, 7), (m_irr, 7), (m_claim, 6)]),
    ])
    body = lesson(
        "<p>When you evaluate an argument, check whether each piece of evidence is <b>relevant</b> (it supports the claim) and <b>sufficient</b> (there is enough of it).</p>"
        "<ul><li>Ask: <i>Does this fact give a reason to believe the claim?</i></li>"
        "<li>Irrelevant evidence may be true and on the same topic but does not prove anything about the claim.</li></ul>"
        "<p>Claim: <i>Schools should plant vegetable gardens.</i> Relevant: <i>Students who grow vegetables are more likely to eat them.</i> Irrelevant: <i>Gardens come in many shapes.</i></p>",
        [("Claim: Our town needs more bike lanes. Evidence: Bicycles were invented two hundred years ago.", ["True, but it does not show why lanes are needed."], "irrelevant"),
         ("Claim: Teens should learn to cook. Evidence: Cooking at home is cheaper than eating out.", ["It gives a reason to learn to cook."], "relevant")],
        ["Accepting a fact because it is true, even though it does not support the claim.", "Thinking any fact on the same topic is relevant.",
         "Ignoring whether there is enough evidence."])
    faq = [("Can true facts be irrelevant?", "Yes. A fact can be true and still not prove the claim."),
           ("What makes evidence sufficient?", "There is enough strong evidence, from reliable sources, to convince a careful reader."),
           ("Why do some writers include irrelevant evidence?", "Sometimes by mistake, and sometimes to make an argument look stronger than it is.")]
    return dict(code="RI.8.8", std="Delineate and evaluate the argument and specific claims in a text, assessing whether the reasoning is sound and the evidence is relevant and sufficient; recognize when irrelevant evidence is introduced.",
                title="Relevant and Irrelevant Evidence", short="Relevant and irrelevant evidence",
                meta="Free Grade 8 argument worksheets: decide whether evidence is relevant to a claim, recognize irrelevant evidence and match evidence to claims. 100 questions with answers (Common Core RI.8.8).",
                kb="Does the evidence prove the claim?", ks="Relevant evidence supports the claim. Irrelevant evidence may be true and on the topic but proves nothing.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ conflicting information (RI.8.9)
# (topic, text A, text B, what they disagree on, what they agree on, f=facts i=interpretation)
CONF = [("the park cleanup", "More than 200 volunteers came to the Riverside Park cleanup on Saturday and filled 90 bags of trash.",
         "About 120 volunteers joined Saturday’s cleanup at Riverside Park, collecting 90 bags of trash.",
         "how many volunteers came", "The volunteers filled 90 bags of trash.", "f"),
        ("the new skate park", "The town spent $40,000 on the new skate park. That money should have fixed our crumbling roads.",
         "The $40,000 skate park is the best thing the town has done for teenagers in years.",
         "whether the skate park was worth the money", "The skate park cost $40,000.", "i"),
        ("the bridge opening", "The Elm Street bridge opened on May 3 after two years of work.",
         "After two years of construction, the Elm Street bridge finally opened on June 3.",
         "the date the bridge opened", "The bridge took two years to build.", "f"),
        ("the later school start", "Starting school at 8:30 instead of 7:45 has let students sleep longer, and attendance is up.",
         "Starting school at 8:30 means sports practices end after dark, which worries many families.",
         "whether the later start time is a good change", "School now starts at 8:30.", "i"),
        ("the storm", "The storm dropped four inches of rain on the town in six hours.",
         "In six hours, the storm dumped nearly seven inches of rain on the town.",
         "how much rain fell", "The storm lasted about six hours.", "f"),
        ("the museum exhibit", "The new dinosaur exhibit shows that the museum is finally keeping up with modern science.",
         "The new dinosaur exhibit is flashy, but it shows that the museum cares more about crowds than science.",
         "what the new exhibit says about the museum", "The museum opened a new dinosaur exhibit.", "i"),
        ("the bake sale", "The eighth-grade bake sale raised $650 for the animal shelter.",
         "The eighth graders’ bake sale for the animal shelter brought in $560.",
         "how much money the bake sale raised", "The money went to the animal shelter.", "f"),
        ("the school uniform rule", "The uniform rule has made mornings easier because students no longer argue about clothes.",
         "The uniform rule has taken away one of the few ways students can express themselves.",
         "whether the uniform rule helps or hurts students", "The school has a uniform rule.", "i"),
        ("the marathon", "Kenji Sato won the city marathon in 2 hours and 15 minutes.",
         "Kenji Sato crossed the finish line first in 2 hours and 51 minutes.",
         "Kenji Sato’s winning time", "Kenji Sato won the marathon.", "f"),
        ("the wolves", "Since wolves returned to the valley, the elk population has dropped, which helps young trees grow again.",
         "Since wolves returned to the valley, the elk population has dropped, which hurts local hunting businesses.",
         "whether the drop in elk is good or bad", "The elk population dropped after wolves returned.", "i"),
        ("the library fire", "The library fire started in the basement furnace at about 2 a.m.",
         "Firefighters say the library fire began on the roof at about 2 a.m.",
         "where the fire started", "The fire started at about 2 a.m.", "f"),
        ("the four-day week", "The district’s four-day week saved $200,000 in bus costs, a smart choice.",
         "The four-day week saved $200,000, but students are losing valuable learning time.",
         "whether the four-day week is a good idea", "The four-day week saved $200,000.", "i"),
        ("the old factory", "The old shoe factory on Main Street was built in 1901.",
         "Built in 1921, the old shoe factory on Main Street still has its original windows.",
         "the year the factory was built", "The old factory is on Main Street.", "f"),
        ("the cafeteria menu", "The new cafeteria menu has more vegetables, and that is a healthy improvement.",
         "The new cafeteria menu has more vegetables, but students throw most of them away, so it is a waste.",
         "whether the new menu is an improvement", "The new menu has more vegetables.", "i"),
        ("the eclipse", "About 3,000 people gathered on the hill to watch the eclipse.",
         "Nearly 8,000 people crowded the hill to watch the eclipse.",
         "how many people watched", "People gathered on the hill to watch the eclipse.", "f"),
        ("the phone ban", "Since the school banned phones in class, students have been more focused.",
         "Since the school banned phones in class, students have lost a useful tool for research.",
         "whether the phone ban helps learning", "The school banned phones in class.", "i"),
        ("the lost hiker", "The lost hiker was found after two days near Bear Creek.",
         "Rescuers found the missing hiker near Bear Creek after four days.",
         "how long the hiker was lost", "The hiker was found near Bear Creek.", "f"),
        ("the town mural", "The bright new mural on the post office brings life to a dull wall.",
         "The bright new mural on the post office clashes with the historic buildings around it.",
         "whether the mural improves the town", "A new mural was painted on the post office.", "i"),
        ("the flu season", "This winter, 85 students missed school because of the flu.",
         "The flu kept 58 students home this winter.",
         "how many students missed school", "Some students missed school because of the flu.", "f"),
        ("the robot teacher’s aide", "The robot aide frees teachers to spend more time helping students one-on-one.",
         "The robot aide replaces human helpers that students could talk to and learn from.",
         "whether the robot aide is good for students", "The school is using a robot aide.", "i"),
        ("the river level", "The river rose six feet above flood stage on Tuesday night.",
         "On Tuesday night, the river crested two feet above flood stage.",
         "how high the river rose", "The river rose above flood stage on Tuesday night.", "f"),
        ("the homework limit", "The new limit of one hour of homework a night gives students time for family and sports.",
         "The new one-hour homework limit means students get less practice and fall behind.",
         "whether the homework limit is helpful", "Homework is now limited to one hour a night.", "i"),
        ("the science fair", "Forty-two students entered projects in this year’s science fair.",
         "This year’s science fair drew projects from twenty-four students.",
         "how many students entered", "Students entered projects in this year’s science fair.", "f"),
        ("the longer recess", "The extra ten minutes of recess has made students calmer and more focused in class.",
         "The extra ten minutes of recess has cut into reading time, and test scores may suffer.",
         "whether longer recess helps students", "Recess is now ten minutes longer.", "i"),
        ("the train delay", "The morning train was delayed for 45 minutes because of a signal problem.",
         "A signal problem held up the morning train for nearly two hours.",
         "how long the train was delayed", "A signal problem delayed the morning train.", "f"),
        ("the dog park rule", "The new leash rule at the dog park keeps small children and older visitors safe.",
         "The new leash rule at the dog park defeats the purpose of having a place where dogs can run free.",
         "whether the leash rule is a good idea", "The dog park has a new leash rule.", "i")]
KIND = {"f": "a disagreement about facts", "i": "a disagreement about interpretation"}
CHECK = {"f": "Check a reliable source, such as official records or the original data.",
         "i": "Compare each author’s reasons and evidence and decide which is more convincing."}
CHECK_WR = ["Believe whichever text is longer.", "Choose the text that was published first.", "Pick the text that uses more exciting words."]


def pair(t, R):
    a, b = (t[1], t[2]) if R.random() < 0.5 else (t[2], t[1])
    return PAS % ("<b>Text 1:</b> %s<br><b>Text 2:</b> %s" % (a, b))


def u_conflict(U, P):
    R = U.R
    used = {}

    def pick(name):
        u_ = used.setdefault(name, set())
        t = R.choice([x for x in CONF if x[0] not in u_] or CONF)
        u_.add(t[0])
        return t

    def m_dis():
        t = pick("m_dis")
        o = R.sample([x for x in CONF if x != t], 3)
        return item("On what point do the two texts <b>disagree</b>?<br>%s" % pair(t, R), t[3], [x[3] for x in o],
                    "Both texts agree that %s They disagree about %s." % (t[4][0].lower() + t[4][1:], t[3]))

    def m_agr():
        t = pick("m_agr")
        o = R.sample([x for x in CONF if x != t], 2)
        return item("What do <b>both</b> texts agree on?<br>%s" % pair(t, R), t[4], [cap1(t[3]) + " is the same in both texts.", o[0][4], o[1][4]],
                    "This detail appears in both texts. The texts disagree about %s." % t[3])

    def m_kind():
        t = pick("m_kind")
        wr = [KIND["i" if t[5] == "f" else "f"], "no disagreement; the texts say the same thing", "a disagreement about which topic to write about"]
        return item("What kind of disagreement do these texts have?<br>%s" % pair(t, R), KIND[t[5]], wr,
                    "The texts disagree about %s. %s" % (t[3], "That is a fact that can be checked." if t[5] == "f" else "They agree on the facts but explain what they mean differently."))

    def m_check():
        t = pick("m_check")
        return item("How could a reader best decide between these two texts?<br>%s" % pair(t, R), CHECK[t[5]], [CHECK["i" if t[5] == "f" else "f"]] + R.sample(CHECK_WR, 2),
                    "When texts disagree on facts, check a reliable source. When they disagree on interpretation, weigh the reasons and evidence.")

    sets = U.sets([
        ("Where do they disagree?", [(m_dis, 20)]),
        ("Where do they agree?", [(m_agr, 20)]),
        ("Facts or interpretation?", [(m_kind, 20)]),
        ("Settle the disagreement", [(m_check, 20)]),
        ("Mixed practice", [(m_dis, 5), (m_agr, 5), (m_kind, 5), (m_check, 5)]),
    ])
    body = lesson(
        "<p>Two texts on the same topic can give <b>conflicting information</b>. First find what they agree on, then find where they differ.</p>"
        "<ul><li><b>Disagreement about facts</b>: different numbers, dates or places. <i>200 volunteers</i> vs. <i>120 volunteers</i>. Check a reliable source.</li>"
        "<li><b>Disagreement about interpretation</b>: the same facts, different opinions about what they mean. <i>The skate park was a waste</i> vs. <i>the best thing for teens</i>. Weigh each author’s reasons.</li></ul>",
        [("Text 1: The bridge opened May 3. Text 2: The bridge opened June 3.", ["Same event, different dates."], "a disagreement about facts"),
         ("Both say the uniform rule exists. One says it helps, one says it hurts.", ["Same fact, different meaning."], "a disagreement about interpretation")],
        ["Missing the details both texts share.", "Treating an opinion as if it could be checked like a number.",
         "Believing the first text you read without comparing."])
    faq = [("Why do texts disagree about facts?", "Writers may use different sources, make mistakes or report at different times."),
           ("Can both texts be partly right?", "Yes, especially in interpretation. Each author may point out real benefits or costs."),
           ("What sources are reliable for facts?", "Official records, original data, experts and reports that explain where their numbers come from.")]
    return dict(code="RI.8.9", std="Analyze a case in which two or more texts provide conflicting information on the same topic and identify where the texts disagree on matters of fact or interpretation.",
                title="Conflicting Information in Two Texts", short="Conflicting information",
                meta="Free Grade 8 reading worksheets on conflicting information: compare two texts, find where they agree and disagree, and tell disagreements about facts from disagreements about interpretation. 100 questions with answers (Common Core RI.8.9).",
                kb="Facts or interpretation?", ks="When two texts disagree, find the shared facts first, then decide whether they disagree about facts or about what the facts mean.",
                body=body, faq=faq, sets=sets)


UNITS = [("dialogue-and-character", 9, u_dialogue), ("dramatic-irony", 10, u_dramatic),
         ("relevant-and-irrelevant-evidence", 11, u_evidence), ("conflicting-information", 12, u_conflict)]
