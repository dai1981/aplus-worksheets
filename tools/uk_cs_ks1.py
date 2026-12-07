# -*- coding: utf-8 -*-
"""UK Computing, Key Stage 1 (Year 1 and Year 2). UNITS(grade) -> [(unit, code, std)]"""
import cs_gen as G
import cs_pics as PIC
from cs_common import U, it, sq

STD_ALG = "Understand what algorithms are, how they are implemented as programs on digital devices, and that programs execute by following precise and unambiguous instructions; create and debug simple programs; use logical reasoning to predict the behaviour of simple programs."
STD_IT = "Use technology purposefully to create, organise, store, manipulate and retrieve digital content; recognise common uses of information technology beyond school."
STD_SAFE = "Use technology safely and respectfully, keeping personal information private; identify where to go for help and support when they have concerns about content or contact on the internet or other online technologies."

# ------------------------------------------------------------ shared rows
ALG_TF = (["An algorithm is a list of steps to do a job.", "The steps in an algorithm must be in the right order.",
           "A computer follows instructions exactly.", "A bug is a mistake in a set of instructions.",
           "Fixing a mistake in a program is called debugging.", "A program is a set of instructions that a computer can follow.",
           "Instructions must be clear so that they mean only one thing.", "A floor robot follows the buttons you press in order.",
           "You can test a program to see if it works.", "Computers cannot guess what you meant."],
          [("A computer can guess what you meant to say.", "A computer only does exactly what the instructions say."),
           ("The order of the steps does not matter.", "The order matters: you must put toothpaste on before you brush."),
           ("A bug is always an insect.", "In computing, a bug is a mistake in a program."),
           ("An algorithm can only be done by a computer.", "People follow algorithms too, like a recipe."),
           ("Debugging means adding more mistakes.", "Debugging means finding and fixing mistakes."),
           ("A program never needs to be tested.", "We test programs to find bugs."),
           ("Instructions can be vague and the robot will work it out.", "Instructions must be precise."),
           ("A floor robot moves by itself without any instructions.", "It follows the instructions it is given.")])

SAFE_GROUPS = {
    "safe to share with someone you do not know online": ["your favourite colour", "your favourite animal", "a picture of your drawing", "your favourite book", "a game you like", "your favourite food", "your favourite sport", "a joke you like", "a picture of your pet's toy", "the name of your favourite song", "your favourite season", "a fact about dinosaurs"],
    "private and should be kept secret online": ["your home address", "your password", "your phone number", "your school name", "your full name and birthday", "a photo of you in your school uniform", "where you will be later today", "your passcode for your tablet", "the name of your street", "your email address", "a photo of your front door", "your mum's bank card number"],
}
SAFE_TF = (["You should tell a trusted adult if something online upsets you.", "A password should be kept secret.",
            "You should only talk online to people you know in real life.", "You can close the screen if you see something that worries you.",
            "Being kind online is just as important as being kind at school.", "You should ask an adult before you download a game.",
            "A teacher or a parent can help if something online feels wrong.", "Some people online are not who they say they are.",
            "You should use a made-up name in online games.", "You can say no if someone online asks you to do something.",
            "Pictures you share online can be copied by other people.", "You should log out when you finish on a shared computer."],
           [("It is fine to share your password with a new online friend.", "Never share your password, except with a parent or carer."),
            ("You should meet someone you only know online without telling an adult.", "Always tell a trusted adult and never go alone."),
            ("If something online upsets you, keep it a secret.", "Tell a trusted adult straight away."),
            ("Everyone online is always who they say they are.", "Some people pretend to be someone else."),
            ("You should click on every pop-up you see.", "Pop-ups can be tricks. Ask an adult."),
            ("It is fine to post your home address in a game chat.", "Your address is private information."),
            ("Being unkind online does not hurt anyone.", "Unkind words online hurt just as much."),
           ("A strong password is your name.", "Your name is easy to guess."),
           ("You must answer every message you get.", "You do not have to reply. Tell an adult if a message worries you."),
           ("Things you post online disappear for ever after one day.", "Things online can stay for a long time and be copied."),
           ("Grown-ups never need to know what you do online.", "Talk to a trusted adult about what you do online.")])
SAFE_BANK = [
    ("A message from someone you do not know asks for your address. What should you do?", "Do not reply and tell a trusted adult", ["Send your address", "Send a photo instead", "Ask them for their address"], "Your address is private. Tell a grown-up you trust."),
    ("You see a picture online that makes you feel worried. What should you do?", "Tell a trusted adult", ["Keep it a secret", "Send it to a friend", "Look at it again later"], "A trusted adult can help you."),
    ("Who is a trusted adult you could tell?", "A teacher or a parent", ["A stranger in a game", "Someone you met online", "Nobody at all"], "Trusted adults are people you know in real life who look after you."),
    ("A game asks you to type in your password to win a prize. What should you do?", "Stop and ask an adult", ["Type your password", "Type a friend's password", "Click quickly before it goes"], "Prize messages are often tricks to get your password."),
    ("What is a password for?", "To keep your things private and safe", ["To make the computer faster", "To share with everyone", "To change the colour of the screen"], "A password stops other people getting into your account."),
    ("Your friend posts something unkind about another child. What should you do?", "Tell a trusted adult", ["Add a laughing face", "Share it with more people", "Post something unkind too"], "Being kind online matters. Tell an adult who can help."),
    ("Which is the best thing to do before you download an app?", "Ask an adult first", ["Download it straight away", "Tell nobody", "Download lots of apps"], "An adult can check the app is safe."),
    ("Someone you only know online wants to meet you. What should you do?", "Tell a trusted adult and do not go", ["Go to meet them alone", "Keep it a secret", "Give them your address"], "Never meet someone you only know online."),
    ("Which name is best to use in an online game?", "A made-up name like StarRunner", ["Your full name", "Your name and your school", "Your name and your birthday"], "A made-up name keeps your real name private."),
    ("You hear a message pop up that says you have a virus and must click now. What should you do?", "Do not click and tell an adult", ["Click it quickly", "Type your password", "Call the number on the screen"], "Scary pop-ups are often tricks."),
    ("Which of these is kind to say online?", "“Well done, that is a great picture!”", ["“Your picture is rubbish.”", "“Nobody likes you.”", "“Go away.”"], "Say things online that you would say face to face."),
    ("What should you do if you are not sure whether something online is safe?", "Ask a trusted adult", ["Guess", "Click it anyway", "Ask a stranger online"], "When you are not sure, ask."),
    ("Someone in a game asks you to keep a secret from your parents. What should you do?", "Tell a trusted adult", ["Keep the secret", "Send them a photo", "Give them your address"], "Safe friends do not ask you to keep secrets from your family."),
    ("You finish using a computer at the library. What should you do?", "Log out of your account", ["Leave it logged in", "Write your password on a note", "Turn the screen to the wall"], "Logging out stops the next person using your account."),
    ("Your friend asks for your password. What should you do?", "Say no and keep it secret", ["Tell them it", "Write it on their hand", "Post it in the class chat"], "Passwords are only shared with a parent or carer."),
    ("A video makes you feel scared. What can you do first?", "Close it and tell an adult", ["Watch it again", "Share it", "Turn the sound up"], "You can always close something that upsets you."),
    ("Which is the safest picture to share online?", "A drawing of a rainbow", ["A photo of your house number", "A photo in your school jumper", "A photo of your passport"], "A drawing does not give away private information."),
    ("Someone online says they are 8 years old but they talk like a grown-up. What should you do?", "Tell a trusted adult", ["Believe them", "Give them your phone number", "Arrange to meet"], "People online may pretend to be someone else."),
    ("How long should you spend on a screen before you take a break?", "Take regular breaks and do other things too", ["Never stop", "Only stop when the battery runs out", "Stay up late to finish"], "Breaks help your eyes and your body."),
    ("What should you do if someone is being unkind to you online?", "Do not reply and tell a trusted adult", ["Be unkind back", "Keep it to yourself", "Give them your password"], "Keep the messages to show the adult."),
]

DEV_USE = [("keyboard", "typing letters and numbers"), ("mouse", "pointing and clicking on the screen"), ("monitor", "showing pictures and words"),
           ("printer", "putting your work onto paper"), ("speaker", "playing sounds"), ("microphone", "recording your voice"),
           ("webcam", "taking pictures or video for a video call"), ("headphones", "listening to sounds quietly"), ("usb", "saving and carrying your work")]
TECH_GROUPS = {
    "a piece of technology": ["a tablet", "a laptop", "a smart speaker", "a digital camera", "a games console", "a mobile phone", "a smart watch", "a printer"],
    "not a piece of technology": ["a wooden spoon", "a pencil", "a book", "a teddy bear", "a ball", "a paper cup", "a shoe", "a plant pot"],
}
TECH_USES = [("a barcode scanner in a shop", "reads prices at the till"), ("a traffic light", "uses a computer to change the colours"),
             ("a cash machine", "gives out money from a bank account"), ("a self-checkout", "lets you scan and pay for shopping"),
             ("a satnav", "shows the way to go in a car"), ("a library computer", "finds which books are in the library"),
             ("a smart speaker", "answers questions when you speak to it"), ("a washing machine", "follows a program to wash clothes"),
             ("a microwave", "has a timer and buttons to heat food"), ("a ticket machine", "prints tickets for the train")]


def art(k):
    n = PIC.name(k)
    return n if n.endswith("s") else ("an " if n[0] in "aeiouAEIOU" and not n.startswith("USB") else "a ") + n


def PICS(kinds):
    return PIC.row(kinds, letters=False, size=80)


def pic_q(R, rows, ask="Which picture shows the {n}?"):
    """picture row A-D: which one is the X?"""
    ks = R.sample([k for k, _ in rows], 4)
    k = R.choice(ks)
    q = "<div class='qfig'>%s</div>%s" % (PIC.row(ks), ask.format(n=PIC.name(k)))
    i = ks.index(k)
    return it(q, "ABCD"[i], [x for x in "ABCD" if x != "ABCD"[i]], "Picture %s is the %s." % ("ABCD"[i], PIC.name(k)))


def pic_use(R, rows):
    ks = R.sample([k for k, _ in rows], 4)
    k = R.choice(ks)
    use = dict(rows)[k]
    q = "<div class='qfig'>%s</div>Which one is used for %s?" % (PIC.row(ks), use)
    i = ks.index(k)
    return it(q, "ABCD"[i], [x for x in "ABCD" if x != "ABCD"[i]], "The %s is used for %s." % (PIC.name(k), use))


def UNITS(grade):
    y1 = grade == "year-1"
    out = []
    # ---------------------------------------------------------------- algorithms
    out.append((U("algorithms-and-instructions" if y1 else "algorithms-in-everyday-life", "AL",
                  "Following instructions" if y1 else "Algorithms in everyday life", "Algorithms" if not y1 else "Instructions",
                  "putting steps in the right order, what comes first and next, and spotting steps that are swapped",
                  "An algorithm is steps in order", "Each step must be clear and in the right place. A computer does exactly what it is told.",
                  ("An algorithm is a list of steps to get a job done.", ["Do the steps in order, one at a time.", "Each step must be clear.", "If the order is wrong, the job goes wrong."]),
                  [("You want to wash your hands. What comes first?", ["Look at all the steps.", "You need water before soap."], "Turn on the tap"),
                   ("What comes after “put soap on your hands”?", ["Think about what you do next.", "You rub the soap in."], "Rub your hands together")],
                  ["Doing two steps in the wrong order (drying your hands before you rinse them).", "Missing out a step because it seems too easy to write."],
                  [("What is an algorithm?", "An algorithm is a list of steps, in the right order, that gets a job done. A recipe is an algorithm."),
                   ("Why does the order of steps matter?", "If the steps are in the wrong order, the job will not work. You cannot cut a sandwich before you make it.")],
                  lambda K, L: [("What comes first or last?", [(K.F(G.steps_first), 20)]),
                                ("What comes next?", [(K.F(G.steps_next), 20)]),
                                ("Which steps are swapped?", [(K.F(G.steps_wrong), 20)]),
                                ("Mixed practice", [(K.F(G.steps_first), 5), (K.F(G.steps_next), 8), (K.F(G.steps_wrong), 7)]),
                                ("True or false?", [(K.TF(*ALG_TF, topic="algorithms"), 20)])],
                  pic=PIC.row(["list"], letters=False, size=90)),
                "KS1 Computing: Algorithms", STD_ALG))
    # ---------------------------------------------------------------- robot
    out.append((U("programming-a-floor-robot" if y1 else "programming-a-robot", "AL",
                  "Moving a robot" if y1 else "Programming a robot", "Robot programs",
                  "programming a floor robot with arrows: where it stops, which arrows reach the star and how many steps",
                  "One arrow moves one square", "Press the arrows in order. The robot follows them exactly, one square for each arrow.",
                  ("Each arrow moves the robot one square.", ["↑ goes up and ↓ goes down.", "← goes left and → goes right.", "Count the squares to the star."]),
                  [("The robot needs to go 3 squares right. Which arrows?", ["Count the squares to the star: 3.", "Each → is one square."], "→ → →"),
                   ("The robot follows ↑ ↑ →. How many squares does it move?", ["Count the arrows.", "There are 3 arrows."], "3 squares")],
                  ["Counting the square the robot starts on.", "Mixing up left and right."],
                  [("How does a floor robot know where to go?", "You press the arrow buttons to give it a program. It follows the arrows in order."),
                   ("What if the robot stops in the wrong place?", "There is a bug. Check each arrow, find the wrong one and fix it.")],
                  lambda K, L: [("Where does the robot stop?", [(K.F(G.robot_where, 5, 4), 20)]),
                                ("Which arrows reach the star?", [(K.F(G.robot_which, 5, 4), 20)]),
                                ("How many arrows?", [(K.F(G.robot_count, 5, 4), 8), (K.F(G.robot_where, 5, 4), 12)]),
                                ("Find the wrong arrow", [(K.F(G.robot_bug, 5, 4), 20)]),
                                ("Mixed practice", [(K.F(G.robot_where, 5, 4), 7), (K.F(G.robot_which, 5, 4), 7), (K.F(G.robot_bug, 5, 4), 6)])],
                  pic=G.grid_svg(4, 3, (0, 2), None, (3, 0))),
                "KS1 Computing: Algorithms and programs", STD_ALG))
    # ---------------------------------------------------------------- debugging
    if not y1:
        out.append((U("finding-and-fixing-bugs", "AL", "Finding and fixing bugs", "Debugging",
                      "spotting the wrong arrow in a robot program, fixing steps in the wrong order and predicting what a program does",
                      "A bug is a mistake in a program", "Debugging means finding the mistake and fixing it. Check one step at a time.",
                      ("A bug is a mistake in a program.", ["Run the program and watch what happens.", "Check each step, one at a time.", "Change only the wrong step, then test again."]),
                      [("The robot should go → → ↓ but the program is → ← ↓. Which arrow is wrong?", ["Check each arrow.", "The 2nd arrow goes the wrong way."], "The 2nd arrow"),
                       ("The steps say “dry your hands” before “rinse off the soap”. What is the bug?", ["Two steps are in the wrong order.", "Swap them."], "The two steps are swapped")],
                      ["Changing every step instead of only the wrong one.", "Not testing again after you fix the bug."],
                      [("Why is a mistake called a bug?", "Long ago, a real moth got stuck in a computer and stopped it working. Now we call any mistake in a program a bug."),
                       ("What is the best way to find a bug?", "Follow the program one step at a time and check what should happen at each step.")],
                      lambda K, L: [("Find the wrong arrow", [(K.F(G.robot_bug, 5, 4), 20)]),
                                    ("Which steps are swapped?", [(K.F(G.steps_wrong), 20)]),
                                    ("Predict where the robot stops", [(K.F(G.robot_where, 5, 4), 20)]),
                                    ("Fix the program", [(K.F(G.robot_which, 5, 4), 10), (K.F(G.robot_bug, 5, 4), 10)]),
                                    ("True or false?", [(K.TF(*ALG_TF, topic="programs and bugs"), 20)])],
                      pic=PIC.row(["bug"], letters=False, size=90)),
                    "KS1 Computing: Debugging", STD_ALG))
    # ---------------------------------------------------------------- devices
    out.append((U("parts-of-a-computer" if y1 else "using-a-computer", "IT", "Parts of a computer" if y1 else "Using a computer",
                  "Computer parts" if y1 else "Using a computer",
                  "naming the keyboard, mouse, screen, printer and other devices and saying what each one is for",
                  "Each part has its own job", "We type on the keyboard, point with the mouse and see our work on the screen.",
                  ("Each part of a computer has a job.", ["The keyboard is for typing.", "The mouse moves the pointer.", "The screen shows our work."]),
                  [("Which part do you use to type your name?", ["Typing means pressing letter keys.", "Letter keys are on the keyboard."], "The keyboard"),
                   ("Which part puts your picture onto paper?", ["Paper comes out of a printer.", "So it is the printer."], "The printer")],
                  ["Mixing up the screen (it shows) and the printer (it prints).", "Thinking the speaker records your voice: the microphone does that."],
                  [("What are the main parts of a computer?", "A screen to see, a keyboard to type, a mouse to point and click, and speakers to hear sounds."),
                   ("What is a USB stick for?", "It saves your work so you can carry it to another computer.")],
                  lambda K, L: [("Which picture is it?", [(K.F(pic_q, DEV_USE), 20)]),
                                ("What is it used for?", [(K.F(pic_use, DEV_USE), 20)]),
                                ("Match the part to its job", [(K.P([(art(k), v) for k, v in DEV_USE], "What is {k} used for?", "Which part is used for {v}?", fe="{k}: used for {v}"), 20)]),
                                ("Technology or not?", [(K.G(TECH_GROUPS), 20)]),
                                ("Mixed practice", [(K.F(pic_q, DEV_USE), 7), (K.F(pic_use, DEV_USE), 7), (K.G(TECH_GROUPS), 6)])],
                  pic=PICS(["monitor", "keyboard", "mouse"])),
                "KS1 Computing: Using technology", STD_IT))
    # ---------------------------------------------------------------- IT beyond school
    if True:
        out.append((U("technology-around-us", "IT", "Technology around us", "Technology around us",
                      "finding computers at home, in shops and on the street, and what each one does",
                      "Computers are all around us", "Tills, traffic lights, cash machines and washing machines all follow programs.",
                      ("Lots of machines have a computer inside.", ["Shops use barcode scanners.", "Traffic lights change by a program.", "A satnav shows the way."]),
                      [("What does a barcode scanner do?", ["You see it at the till in a shop.", "It reads the stripes on a label."], "It reads the price"),
                       ("Is a pencil a piece of technology?", ["Does it need power or a program?", "No, it does not."], "No")],
                      ["Thinking only laptops are computers: phones, tills and washing machines have computers too."],
                      [("Where can we find computers outside school?", "In shops (tills and scanners), on the roads (traffic lights), at the bank (cash machines) and at home (washing machines, smart speakers)."),
                       ("What is information technology?", "Using computers and devices to store, find and share information.")],
                      lambda K, L: [("Technology or not?", [(K.G(TECH_GROUPS), 20)]),
                                    ("What does it do?", [(K.P(TECH_USES, "What does {k} do?", "Which machine {v}?", fe="{k} {v}"), 20)]),
                                    ("Devices and their jobs", [(K.F(pic_use, DEV_USE), 20)]),
                                    ("Which picture is it?", [(K.F(pic_q, DEV_USE), 20)]),
                                    ("Mixed practice", [(K.G(TECH_GROUPS), 7), (K.P(TECH_USES, "What does {k} do?", "Which machine {v}?", fe="{k} {v}"), 7), (K.F(pic_use, DEV_USE), 6)])],
                      pic=PICS(["phone", "tablet", "smartwatch"])),
                    "KS1 Computing: Information technology beyond school", STD_IT))
    # ---------------------------------------------------------------- safety
    out.append((U("staying-safe-online" if y1 else "being-safe-and-kind-online", "SF",
                  "Staying safe online" if y1 else "Being safe and kind online", "Online safety",
                  "keeping personal information private, being kind and telling a trusted adult when something feels wrong",
                  "Keep it private, tell an adult", "Never share your address or password. If something worries you, tell a trusted adult.",
                  ("Some things about you are private.", ["Keep your address and password secret.", "Only talk to people you know.", "Tell a trusted adult if you are worried."]),
                  [("Is your home address safe to share online?", ["It tells people where you live.", "It is private."], "No, keep it private"),
                   ("A picture online upsets you. Who can help?", ["Think of a grown-up you know.", "A teacher or a parent."], "A trusted adult")],
                  ["Sharing a password with a friend.", "Keeping a worry secret instead of telling an adult."],
                  [("What is personal information?", "Things about you like your full name, address, phone number, school and password. Keep them private online."),
                   ("Who is a trusted adult?", "A grown-up you know in real life who looks after you, like a parent, carer or teacher.")],
                  lambda K, L: [("Private or OK to share?", [(K.G(SAFE_GROUPS, "Which of these is {g}?", "Which of these is NOT {g}?"), 20)]),
                                ("What should you do?", [(K.B(SAFE_BANK), 10), (K.G(SAFE_GROUPS), 10)]),
                                ("Safe or not safe?", [(K.TF(*SAFE_TF, topic="staying safe online"), 20)]),
                                ("Being kind online", [(K.B(SAFE_BANK), 9), (K.TF(*SAFE_TF, topic="being online"), 11)]),
                                ("Mixed practice", [(K.G(SAFE_GROUPS), 10), (K.TF(*SAFE_TF, topic="the internet"), 10)])],
                  pic=PICS(["padlock", "tablet", "speech"])),
                "KS1 Computing: Using technology safely", STD_SAFE))
    if not y1:
        out.append((U("sorting-and-grouping-data", "DA", "Sorting and grouping data", "Grouping data",
                      "sorting objects into groups and using yes/no questions in a branching tree",
                      "Yes/no questions sort things", "A branching tree asks yes/no questions. Follow the answers to find each thing.",
                      ("We can sort things with yes/no questions.", ["Start at the top.", "Follow the Yes or No branch.", "Stop at the end box."]),
                      [("The tree asks “Can it fly?” Which way does a cat go?", ["A cat cannot fly.", "So follow No."], "No"),
                       ("What is at the end of Yes, then Yes?", ["Follow Yes from the top.", "Then Yes again."], "The first box on the left")],
                      ["Starting at the bottom of the tree instead of the top.", "Asking a question that cannot be answered with yes or no."],
                      [("What is a branching tree?", "A diagram that sorts things with yes/no questions. Each answer takes you down a branch."),
                       ("Why are computers good at sorting?", "They follow the same questions very fast and never get tired.")],
                      lambda K, L: [("Follow the tree", [(K.F(G.tree_where), 20)]),
                                    ("Which answers lead there?", [(K.F(G.tree_path), 20)]),
                                    ("Yes or no?", [(K.F(G.tree_question), 20)]),
                                    ("Technology or not?", [(K.G(TECH_GROUPS), 20)]),
                                    ("Mixed practice", [(K.F(G.tree_where), 7), (K.F(G.tree_path), 7), (K.F(G.tree_question), 6)])],
                      pic=PICS(["list", "tablet"])),
                    "KS1 Computing: Organising data", STD_IT))
    return out
