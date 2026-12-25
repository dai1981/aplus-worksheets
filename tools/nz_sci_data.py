# -*- coding: utf-8 -*-
"""New Zealand data for tools/nz_sci_own.py (plants, animals, places and questions that replace the Australian ones)."""
SB = '''
SB = [("a long beak with nostrils at the tip", "structural"), ("a thick layer of fat (blubber)", "structural"), ("sharp claws for digging", "structural"),
      ("coming out only at night", "behavioural"), ("sheltering in a burrow during the day", "behavioural"), ("basking in the sun to warm up", "behavioural"),
      ("freezing still when danger is near", "behavioural"), ("migrating to warmer waters to breed", "behavioural"), ("a waxy coating on its leaves", "structural"),
      ("mossy green feathers that match the forest", "structural"), ("pretending to have a broken wing", "behavioural"), ("webbed feet", "structural"),
      ("building a nest high in a tree", "behavioural"), ("spiky back legs", "structural")]
'''
GSB = SB + '''
def g_sb():
    f, t = R.choice(SB)
    return tq("Which kind of adaptation is this: %s?" % f, "a " + t + " adaptation", ["a behavioural adaptation" if t == "structural" else "a structural adaptation",
              "not an adaptation", "a life cycle stage"], "Structural adaptations are body parts; behavioural adaptations are things an animal does.")
'''
OWN = {}
OWN["behavioural-adaptations"] = {"year": 6, "over": '''
BEH = [("kiwi", "comes out of its burrow mostly at night", "to feed when worms and insects are near the surface"),
       ("kākāpō", "freezes and stays perfectly still when it senses danger", "to stay hidden from birds that hunt by sight"),
       ("male kākāpō", "booms from a bowl in the ground on summer nights", "to call a mate from far away"),
       ("ruru", "hunts moths and wētā in the dark", "to catch insects that are active at night"),
       ("bar-tailed godwit", "flies from Alaska to New Zealand every September", "to feed on mudflats while it is winter in the north"),
       ("longfin eel", "swims to the warm Pacific near the end of its life", "to breed once in deep tropical water"),
       ("humpback whale", "swims north past New Zealand in early winter", "to give birth in warm waters"),
       ("tree wētā", "raises its spiky back legs and makes a rasping sound", "to scare off predators"),
       ("tree wētā", "hides in a hole in a branch during the day", "to stay safe from birds that hunt by day"),
       ("tuatara", "basks in the sun outside its burrow", "to warm its body"),
       ("fantail", "follows people and animals along bush tracks", "to snap up the insects they disturb"),
       ("dotterel", "drags one wing as if it is broken", "to lead a predator away from its nest"),
       ("long-tailed bat", "goes into a deep rest called torpor on cold days", "to save energy when few insects are flying"),
       ("little penguin", "comes ashore only after dark", "to avoid predators on the beach"),
       ("magpie", "swoops at people near its nest in spring", "to protect its eggs and chicks"),
       ("gannet", "folds its wings and dives into the sea from high up", "to reach fish below the surface"),
       ("shining cuckoo", "lays its egg in a grey warbler's nest", "to have another bird raise its chick"),
       ("glow-worm", "hangs sticky threads and glows in the dark", "to lure small flying insects into a trap"),
       ("tūī", "chases other birds away from a flowering tree", "to keep the nectar for itself")]
NOCT = [("kiwi", "night"), ("ruru", "night"), ("kākāpō", "night"), ("long-tailed bat", "night"), ("tree wētā", "night"), ("hedgehog", "night"),
        ("tūī", "day"), ("kererū", "day"), ("fantail", "day"), ("kea", "day"), ("harrier hawk", "day"), ("magpie", "day")]
POOL1 = pool(R, [
    ("What is a behavioural adaptation?", "something a living thing does that helps it survive", ["a body part that helps it survive", "a change in the weather that helps it", "the place where it lives"], "Examples: burrowing, migrating, coming out at night."),
    ("Which of these is a behavioural adaptation?", "a kiwi coming out at night", ["a kiwi's long beak", "a tūī's brush-tipped tongue", "a wētā's spiky legs"], "Coming out at night is something the kiwi does."),
    ("Which of these is a structural adaptation?", "a whio's rubbery bill tip", ["a godwit flying from Alaska", "a magpie swooping", "a tuatara basking in the sun"], "A bill tip is a body part."),
    ("Freezing still kept kākāpō safe from hunting birds. Why does it not work well against stoats and cats?", "Stoats and cats hunt by smell, so they still find the bird.", ["Stoats and cats cannot see birds.", "Kākāpō move too fast.", "Stoats and cats only eat plants."], "A behaviour fits the dangers a species has lived with for a long time."),
    ("Why do some animals migrate?", "to find food, warmer weather or a safe place to breed", ["because they are lost", "to grow new body parts", "to change colour"], "Migration is a long journey made each year."),
    ("What does a bat do when it goes into torpor?", "It rests deeply and lets its body cool to save energy.", ["It flies to a warmer country.", "It changes the colour of its fur.", "It eats twice as much food."], "Its heart rate and body temperature drop."),
    ("Why do magpies swoop in spring?", "They are protecting their eggs and chicks.", ["They are migrating to Alaska.", "They are looking for water.", "They are resting for winter."], "In New Zealand, spring is September to November."),
    ("Which months would you see the most godwits (kuaka) on New Zealand mudflats?", "October to February", ["April to August", "only in June", "only in May"], "They arrive around September and most leave in March."),
    ("How does a dotterel protect the eggs in its nest on the sand?", "It pretends to be hurt and leads the predator away.", ["It carries the eggs in its beak.", "It buries the predator in sand.", "It glows to scare the predator."], "The nest is only a scrape in the sand, so the parent draws attention to itself."),
    ("Some plants close their flowers at night. Why might this help?", "It protects the pollen from cold and dew.", ["It helps the plant grow roots.", "It makes the plant taller.", "It stops the sun reaching the leaves."], "Plants can respond to their surroundings too."),
    ("A plant's leaves turn to face the light. How does this help?", "The leaves get more light to make food.", ["The leaves lose more water.", "The plant stops growing.", "The roots get more air."], "Plants use light to make their food."),
    ("Longfin eels climb wet rocks beside waterfalls when they are young. What does this help them do?", "reach streams further inland", ["escape from the sea forever", "find a dry place to sleep", "warm up in the sun"], "Young eels (elvers) travel upstream from the sea."),
])
POOL5 = pool(R, [
    ("Jack says, 'Kiwi have strong claws, so digging is a structural adaptation.' What is wrong?", "Claws are structural; digging is the behaviour that uses them.", ["Kiwi do not dig burrows.", "Claws are a behaviour, not a body part.", "Nothing is wrong with the sentence."], "Body parts and behaviours often work together."),
    ("Ruby listens for ruru at 1 pm and 9 pm for a week. She hears many more calls at 9 pm. What can she conclude?", "Ruru are most active at night.", ["Ruru are most active at midday.", "There are no ruru nearby.", "Ruru only call in winter."], "The data shows when the birds are active."),
    ("Volunteers count kiwi calls for two hours after dark on the same winter nights each year. Why do they always count the same way?", "so that the counts from different years can be compared", ["so that the kiwi call more loudly", "so that they can finish earlier", "so that no other birds are heard"], "Keeping the method the same makes the counts fair."),
    ("Mia wants to test whether slaters prefer dark or light places. What should she keep the same?", "the number of slaters, the dampness and the temperature", ["the amount of light", "nothing at all", "only the size of the box"], "Change only the light; keep everything else the same."),
    ("In Mia's test, 18 of 20 slaters moved to the dark side. What does this suggest?", "Slaters prefer dark places.", ["Slaters prefer light places.", "Slaters cannot move.", "The test shows nothing."], "Dark places are often damp and safe from predators."),
    ("Whales are seen from Kaikōura and Cook Strait heading north mostly in June and July. Which explanation fits best?", "They are going to warm water to have their calves.", ["They live in Cook Strait all year.", "They are going to colder water for winter.", "They have lost their way."], "Use the months: June and July are winter here."),
    ("Why should a test of animal behaviour be repeated many times?", "to make sure the result was not just chance", ["to make the animals tired", "to change the variable each time", "repeating is never useful"], "Repeats make results more reliable."),
    ("Which question could be answered by quietly watching a flowering kōwhai tree?", "At what time of day do most tūī visit?", ["Why do tūī have white throat feathers?", "How old is the oldest tūī in the world?", "What colour is a tūī's heart?"], "Choose questions you can test by watching."),
])
''' + GSB, "text": {
    "meta": "Free Year 6 science worksheets on behavioural adaptations in New Zealand: why kiwi feed at night, godwits fly from Alaska, wētā raise their legs and kākāpō freeze. 100 questions with answers.",
    "think": "<p><b>A behavioural adaptation is an action that helps a living thing survive.</b></p><ul>"
             "<li>Ask what the problem is: cold, little food, predators or finding a mate.</li>"
             "<li>Then link the behaviour: feeding at night, migrating, freezing still, basking in the sun, chasing rivals away.</li>"
             "<li>Body parts (beaks, claws, spiky legs) are structural adaptations. They often work together with behaviours.</li></ul>",
    "ex": [("A tuatara sits in the sun outside its burrow. Why?", ["a tuatara cannot make much heat itself", "the sun warms its body"], "to warm up"),
           ("Kuaka (godwits) leave Alaska in September. Why?", ["the northern winter is coming", "our mudflats are full of food in spring and summer"], "to find food")],
    "mist": ["Calling a body part a behaviour (claws are structural; digging is the behaviour).", "Forgetting that our seasons are opposite to the Northern Hemisphere (winter is June to August).",
             "Thinking an animal decides to change its body because it wants to."],
    "faq": [("What is the difference between nocturnal and diurnal?", "Nocturnal animals, such as kiwi and ruru, are active at night. Diurnal animals, such as tūī and kererū, are active during the day."),
            ("Do plants have behavioural adaptations?", "Yes, plants respond to their surroundings. Some turn their leaves towards the light or close their flowers at night."),
            ("Why did many New Zealand birds learn to freeze when in danger?", "For millions of years their main hunters were other birds, which hunt by sight. Staying still in the forest made a bird hard to see. It does not work against stoats, rats and cats, which hunt by smell.")]}}

OWN["structural-adaptations"] = {"year": 6, "rep": [("Australian animals and plants", "New Zealand animals and plants"), ("Features around the world", "Features and places")], "over": '''
FEAT = [("kiwi", "nostrils at the tip of its long beak", "to smell worms under the soil"),
        ("kiwi", "strong legs with sharp claws", "to dig a burrow and defend itself"),
        ("tūī", "a tongue with a brush at the tip", "to sweep nectar out of flowers"),
        ("kākā", "a strong, hooked beak", "to tear off bark and reach grubs"),
        ("kererū", "a very wide mouth", "to swallow large tawa and karaka fruit whole"),
        ("ruru", "soft, fringed wing feathers", "to fly silently towards its prey"),
        ("whio", "a rubbery flap at the end of its bill", "to scrape insects off stones in fast rivers"),
        ("wrybill", "a beak that bends to the right", "to reach insects hiding under round river stones"),
        ("tree wētā", "spiky back legs", "to kick and scratch an attacker"),
        ("fur seal", "two thick layers of fur", "to trap air and stay warm in cold sea water"),
        ("dolphin", "a layer of blubber under its skin", "to keep its body heat in"),
        ("pāua", "a large, muscly foot", "to grip rocks when waves crash over it"),
        ("longfin eel", "slimy skin that takes in oxygen", "to cross wet grass from one stream to another"),
        ("little penguin", "flippers instead of flying wings", "to push itself quickly through the sea"),
        ("tuatara", "two rows of top teeth", "to grip and slice hard-shelled insects"),
        ("harakeke (flax)", "tube-shaped flowers on tall stalks", "to dust the heads of tūī with pollen"),
        ("kōwhai", "seeds with a very hard coat", "to float down rivers and wait until it is time to sprout"),
        ("mānawa (mangrove)", "breathing roots that stick up out of the mud", "to take in air when the mud has none"),
        ("matagouri", "tiny leaves and long thorns", "to lose little water in dry, windy valleys"),
        ("pōhutukawa", "a felt of fine hairs under each leaf", "to save water in salty sea winds"),
        ("vegetable sheep plant", "a tight, woolly cushion shape", "to stay out of the icy mountain wind"),
        ("pīngao", "long runners like ropes", "to hold on in moving sand dunes")]
def art(x):
    return ("an " if x[0] in "aeiou" else "a ") + x
uk_hab = src("gen_uk_science_y6_adaptation_and_evolution", "g_hab", drop=["mountain goat", "penguin", "puffin", "otter"])
HAB = [("cold, windy mountain top", ["a low cushion shape", "leaves covered in woolly hairs", "thick, waterproof feathers"]),
       ("fast, stony river", ["a flat body that clings to rocks", "tiny hooks on its feet for gripping", "a smooth, streamlined body"]),
       ("dark forest floor", ["large, thin leaves that catch dim light", "a very good sense of smell", "brown and green camouflage"]),
       ("muddy, salty estuary", ["breathing roots above the mud", "leaves that get rid of salt", "a long beak for reaching buried worms"])]
''' + SB + '''
POOL1 = pool(R, [
    ("What is a structural adaptation?", "a body part or feature that helps a living thing survive", ["something an animal learns to do", "a change in the weather", "a type of food that it likes to eat"], "Examples: a kiwi's beak, a wētā's spiky legs."),
    ("Why is a kiwi's beak unusual?", "Its nostrils are at the tip, so it can smell food underground.", ["It is used for cracking stones.", "It glows so the kiwi can see at night.", "It is hollow so it can store water."], "Most birds have nostrils close to the face."),
    ("Young lancewood (horoeka) trees have long, hard leaves with sharp teeth. What do many scientists think they were for?", "making the young tree hard for moa to eat", ["catching rain for the roots", "scaring away kiwi", "keeping snow off the trunk"], "Above the height a moa could reach, the leaves become softer and shorter."),
    ("Why does a kererū matter so much to tawa, karaka and miro trees?", "Its wide mouth lets it swallow the big fruit and spread the seeds.", ["Its feathers feed the roots.", "It chews the bark into soil.", "It waters the seedlings."], "Few other living birds can swallow fruit that large."),
    ("A plant has thick leaves with a waxy skin. Where is it most likely to live?", "a dry or windy place", ["a shady gully floor", "the bottom of a pond", "a dark cave"], "Wax slows down water loss."),
    ("How do mangroves (mānawa) survive with their roots in airless mud?", "Breathing roots poke up into the air.", ["Their leaves drink the sea.", "They have no roots at all.", "They float away at high tide."], "Look for the short pencil-like roots at low tide."),
    ("Which body part helps a gannet dive safely into the sea?", "air sacs under its skin that cushion the hit", ["heavy bones that make it sink", "long toes for walking on water", "a brush-tipped tongue"], "Air sacs around the head and chest work like bubble wrap."),
    ("A fish has a streamlined body. How does this help?", "It moves through water easily.", ["It keeps the fish warm.", "It helps the fish see in the dark.", "It helps the fish breathe air."], "Less water pushes against it."),
    ("A stick insect looks just like a twig. What is this feature called?", "camouflage", ["migration", "hibernation", "pollination"], "Birds find it hard to see."),
    ("Kiwi, kākāpō and takahē cannot fly. Why was that not a problem for a very long time?", "There were no ground-hunting mammals here.", ["There was no wind here.", "There were no insects here.", "They could swim instead."], "Rats, stoats and cats arrived only with people."),
])
POOL5 = pool(R, [
    ("Ruby says, 'The wrybill bent its beak because it needed to reach under stones.' Why is this not correct?", "Birds are born with their beak shape and pass it on to their chicks.", ["The beak is bent by the wind.", "Wrybills do not eat insects.", "The beak straightens every summer."], "Living things do not grow new parts because they want them."),
    ("A new plant has a low cushion shape and woolly leaves. Which habitat suits it best?", "a windy mountain top", ["a shady river bank", "a deep lake", "a warm, still forest"], "The shape keeps it out of the wind and holds warm air."),
    ("Two kinds of plants grow on a dry, windy hill. One has wide, thin leaves and one has tiny leaves. Which survives better?", "the plant with tiny leaves", ["the plant with wide, thin leaves", "both the same", "neither can grow"], "Smaller leaves lose less water."),
    ("Which pair matches a feature to its use correctly?", "tūī: brush-tipped tongue for nectar", ["pāua: wings for gliding", "kererū: webbed feet for swimming", "ruru: roots for taking in air"], "Match the feature to the job."),
    ("Mia tests which beak shape picks up rice best using tweezers, a spoon and a straw. What should she keep the same?", "the time, the amount of rice and the bowl", ["the shape of the tool", "only the colour of the tools", "nothing"], "Change one thing; keep the others the same."),
    ("Kai's results: tweezers 24 grains, spoon 41 grains, straw 3 grains in one minute. What can he say?", "The spoon shape works best for picking up rice.", ["The straw shape works best for everything.", "All three shapes work the same.", "Beaks do not matter to birds."], "A different food, such as worms in sand, might give a different winner."),
])
''', "text": {
    "meta": "Free Year 6 science worksheets on structural adaptations: how beaks, feet, leaves and roots help New Zealand birds, insects, sea animals and plants survive. 100 questions with answers.",
    "think": "<p><b>A structural adaptation is a body part that helps a living thing survive.</b></p><ul>"
             "<li>Look at the habitat first: is it cold, windy, dark, dry, salty or fast-flowing?</li>"
             "<li>Then match the feature: a whio's rubbery bill scrapes stones; a kiwi's nostrils find worms; mangrove roots reach up for air.</li>"
             "<li>Behavioural adaptations are things a living thing does, such as coming out at night.</li></ul>",
    "ex": [("A tūī has a brush-tipped tongue. Why?", ["tūī feed on nectar", "the brush soaks up the sweet liquid"], "to collect nectar"),
           ("A plant is a tight, woolly cushion. Habitat?", ["the shape keeps out wind", "the hairs hold warm air"], "a cold mountain top")],
    "mist": ["Saying an animal grows a feature because it needs it.", "Mixing up structural features (body parts) and behaviours (actions).", "Thinking every feature is for keeping warm."],
    "faq": [("What is the difference between a structural and a behavioural adaptation?", "A structural adaptation is a body part, such as a kiwi's long beak. A behavioural adaptation is something a living thing does, such as a kiwi coming out at night."),
            ("Why do so many New Zealand birds not fly?", "New Zealand had no ground-hunting mammals for millions of years. Flying uses a lot of energy, so birds that stayed on the ground did well. Today rats, stoats and cats make this risky."),
            ("Do animals choose their adaptations?", "No. Living things are born with small differences. Those with helpful features are more likely to survive and pass them on to their young.")]}}

OWN["food-chains-and-food-webs"] = {"year": 5, "over": '''
CH = [["tawa berries", "kererū", "stoat"], ["grass", "rabbit", "harrier hawk"], ["kawakawa", "looper caterpillar", "grey warbler", "ruru"], ["algae", "mayfly nymph", "whio"],
      ["algae", "water snail", "bully", "longfin eel"], ["seaweed", "kina", "snapper"], ["seaweed", "kina", "crayfish", "octopus", "fur seal"],
      ["plankton algae", "mussel", "sea star"], ["mud algae", "cockle", "godwit"], ["mud algae", "mud crab", "flounder", "shag"],
      ["tussock", "grasshopper", "skink", "harrier hawk"], ["leaves", "caterpillar", "fantail"], ["tōtara berries", "tūī", "falcon"]]
POOL1 = pool(R, [
    ("What does a food chain show?", "which living thing is eaten by which, and how energy passes along", ["where animals live", "how animals grow from young to adult", "how plants make seeds"], "Energy passes from the food to the eater."),
    ("Where does the energy in every food chain first come from?", "the Sun", ["the soil", "water", "the top predator"], "Producers use sunlight to make food."),
    ("Which living thing is always at the start of a food chain?", "a producer, such as a plant", ["a predator, such as a hawk", "a decomposer", "a herbivore"], "Producers make their own food."),
    ("What is a herbivore?", "an animal that eats only plants", ["an animal that eats only animals", "a plant that eats insects", "a decomposer"], "Rabbits and kina are mostly herbivores."),
    ("What is a carnivore?", "an animal that eats only other animals", ["an animal that eats only plants", "a plant", "a fungus"], "Stoats and shags are carnivores."),
    ("What is an omnivore?", "an animal that eats both plants and animals", ["an animal that eats only seeds", "a producer", "an animal that eats nothing"], "Kea, rats and people are omnivores."),
    ("Why is a food web more useful than one food chain?", "Most animals eat more than one kind of food.", ["Food webs are shorter.", "Food webs have no producers.", "Food chains show more animals."], "A web joins many chains."),
    ("What is a predator?", "an animal that hunts and eats other animals", ["an animal that is hunted", "a plant", "a decomposer"], "The animal that is eaten is the prey."),
    ("In the chain grass → rabbit → harrier hawk, which is the prey of the hawk?", "the rabbit", ["the grass", "the hawk", "the Sun"], "Prey is the animal eaten."),
    ("Stoats and rats were brought to New Zealand by people. Why are they a problem in forest food webs?", "They eat many eggs, chicks and insects that had no such hunters before.", ["They only eat grass.", "They are producers.", "They have no effect on other animals."], "New predators can upset a food web."),
])
POOL5 = pool(R, [
    ("Mia counts animals in a stream: 200 mayfly nymphs, 30 bullies, 2 longfin eels. What pattern does she see?", "There are fewer animals higher up the food chain.", ["There are more animals at the top.", "All levels have the same number.", "Eels eat only algae."], "Each level needs lots of food from the level below."),
    ("Jack writes: kererū → tawa berries. What is wrong?", "The arrow points the wrong way; it should be tawa berries → kererū.", ["Kererū do not eat berries.", "Tawa trees eat kererū.", "Nothing is wrong."], "Arrows go from food to eater."),
    ("Too many large snapper and crayfish are caught at a rocky reef. What usually happens to the kina?", "There are more kina, because fewer are eaten.", ["There are fewer kina, because they are lonely.", "The kina turn into seaweed.", "Nothing changes."], "Snapper and crayfish are the kina's predators."),
    ("Later there are huge numbers of kina at the reef. What may happen to the kelp?", "It is eaten away, leaving bare rock.", ["It grows much thicker.", "It turns into sand.", "Nothing happens to it."], "People call this bare rock a kina barren."),
    ("A cold, wet spring means there are very few caterpillars. Which animals are affected first?", "birds that feed their chicks on caterpillars", ["only the rabbits", "only the trees", "no animals at all"], "Follow the arrow from the caterpillar."),
    ("A school traps rats in a small patch of bush for two years. Which change is most likely?", "More tree wētā and young birds survive.", ["The trees stop making berries.", "The wētā disappear.", "Nothing changes."], "Rats eat wētā, eggs and chicks."),
])
''', "text": {
    "meta": "Free Year 5 science worksheets on food chains and food webs in New Zealand: the bush, a stony stream, the rocky shore, an estuary and the high country. 100 questions with answers.",
    "think": "<p><b>A food chain shows what eats what. The arrow points from the food to the animal that eats it.</b></p><ul>"
             "<li>Every chain starts with a producer (a plant or algae) that uses sunlight to make food.</li>"
             "<li>Consumers eat other living things: herbivores eat plants, carnivores eat animals, omnivores eat both.</li>"
             "<li>A food web joins many chains. If one population changes, others change too.</li></ul>",
    "ex": [("Seaweed → kina → snapper. Which is the producer?", ["the chain starts with the living thing that makes food"], "seaweed"),
           ("Most of the snapper are caught. Kina?", ["fewer predators eat them"], "more kina at first")],
    "mist": ["Drawing arrows from the eater to the food.", "Putting the producer at the end of the chain.", "Thinking that removing a predator makes every population fall."],
    "faq": [("Which way do arrows go in a food chain?", "From the food to the eater. The arrow shows the direction the energy moves: grass → rabbit means the rabbit eats the grass."),
            ("What is the difference between a food chain and a food web?", "A food chain is one path of feeding. A food web joins many food chains because most animals eat more than one kind of food."),
            ("What is a kina barren?", "When too many of the snapper and crayfish that eat kina are gone, kina numbers grow and they eat the kelp until only bare rock is left. It shows how one change moves through a food web.")]}}

OWN["producers-consumers-and-decomposers"] = {"year": 5, "over": '''
ROLE = [("kōwhai tree", "producer"), ("mānuka", "producer"), ("seagrass", "producer"), ("algae", "producer"), ("harakeke", "producer"),
        ("silver fern", "producer"), ("tussock", "producer"), ("phytoplankton", "producer"), ("kererū", "consumer"), ("tūī", "consumer"),
        ("stoat", "consumer"), ("snapper", "consumer"), ("kiwi", "consumer"), ("tree wētā", "consumer"), ("rabbit", "consumer"),
        ("kina", "consumer"), ("mushroom", "decomposer"), ("bracket fungus", "decomposer"), ("bacteria in the soil", "decomposer"),
        ("earthworm", "decomposer"), ("basket fungus", "decomposer"), ("mould on bread", "decomposer"), ("slater", "decomposer")]
def g_role():
    o, r = R.choice(ROLE)
    e = {"producer": "Producers make their own food from sunlight.", "consumer": "Consumers get energy by eating other living things.",
         "decomposer": "Decomposers break down dead plants, animals and waste."}[r]
    if o in ("algae", "phytoplankton", "bacteria in the soil"):
        q = "Are %s producers, consumers or decomposers?" % o
    elif o in ("seagrass", "tussock", "mānuka", "harakeke", "mould on bread"):
        q = "Is %s a producer, a consumer or a decomposer?" % o
    else:
        q = "Is %s a producer, a consumer or a decomposer?" % (("an " if o[0] in "aeiou" else "a ") + o)
    if q.startswith("Are"):
        return tq(q, r + "s", [x + "s" for x in ["producer", "consumer", "decomposer"] if x != r] + ["non-living things"], e)
    return tq(q, "a " + r, ["a " + x for x in ["producer", "consumer", "decomposer"] if x != r] + ["a non-living thing"], e)
DEAD = [("A kererū dies in the bush.", "bush"), ("A rimu tree falls over in a storm.", "bush"), ("A sheep dies in a far paddock.", "farm"),
        ("A possum dies under a tree.", "bush"), ("Leaves fall from a māhoe onto the ground.", "bush"), ("A fish dies on a river bank.", "river"),
        ("Kelp washes up on the beach.", "beach"), ("A fantail dies in a garden.", "garden")]
def g_pick():
    r = R.choice(["producer", "consumer", "decomposer"])
    a = R.choice([o for o, x in ROLE if x == r])
    w = R.sample([o for o, x in ROLE if x != r], 3)
    e = {"producer": "It makes its own food using sunlight.", "consumer": "It eats other living things.", "decomposer": "It lives on dead things or waste."}[r]
    return tq("Which of these is a %s?" % r, a, w, e)
POOL1 = pool(R, [
    ("What does a producer need to make its food?", "sunlight, water and carbon dioxide from the air", ["other animals to eat", "dead leaves only", "darkness and warm soil"], "Plants make food in their leaves."),
    ("Why are decomposers important?", "They break down dead things and return nutrients to the soil.", ["They hunt large predators at night.", "They make food from sunlight.", "They stop plants from growing too tall."], "Without them, dead matter would pile up."),
    ("Is a mushroom a plant?", "No. It is a fungus and cannot make its own food.", ["Yes, it is a producer.", "Yes, it eats sunlight.", "No, it is an animal that hunts."], "Fungi get food from dead matter."),
    ("New Zealand farmers brought in dung beetles from other countries. What job do the beetles do?", "They bury cow and sheep dung so it breaks down in the soil.", ["They eat the grass so it stays short.", "They hunt mice in the hay shed.", "They carry pollen between flowers."], "Less dung washes into streams, and nutrients go back to the grass."),
    ("What happens to a fallen rimu tree in a forest over many years?", "Fungi, bacteria and insects break it down into soil.", ["It stays the same forever.", "It turns into a rock.", "It grows back by itself."], "Seedlings and ferns often grow on the rotting log."),
    ("Which living things are consumers?", "animals, because they eat other living things", ["only plants", "only fungi", "rocks and water"], "Consumers cannot make their own food."),
    ("Where do producers get the energy to make food?", "from the Sun", ["from the soil", "from animals", "from decomposers"], "Plants capture light energy."),
    ("A compost bin turns food scraps into soil. Which living things do this?", "decomposers such as worms, fungi and bacteria", ["producers such as grass", "predators such as stoats", "the Sun alone"], "Composting uses decomposers."),
    ("Bright blue werewere-kōkako mushrooms grow on the forest floor. What are they feeding on?", "dead wood and leaves", ["sunlight", "living birds", "rain only"], "They are fungi, so they are decomposers. This one is on our $50 note. Look, but do not touch."),
    ("What would happen if there were no decomposers?", "Dead plants and animals would pile up and soil would lose nutrients.", ["Plants would grow faster than before.", "Animals would stop eating.", "Nothing would change."], "Decomposers recycle nutrients."),
])
''', "rep": [("weighs leaves", "weighs the leaves")], "text": {
    "meta": "Free Year 5 science worksheets on producers, consumers and decomposers in New Zealand habitats: kōwhai, kererū, stoats, fungi, worms and compost, and how matter is recycled. 100 questions with answers.",
    "think": "<p><b>Every living thing in a habitat has a role.</b></p><ul>"
             "<li>Producers (plants, algae, seagrass) make their own food using sunlight.</li>"
             "<li>Consumers (animals) eat other living things for energy.</li>"
             "<li>Decomposers (fungi, bacteria, earthworms, slaters) break down dead things and waste, returning nutrients to the soil.</li></ul>",
    "ex": [("A bracket fungus grows on a rotting log. Role?", ["it cannot make food from sunlight", "it feeds on dead wood"], "decomposer"),
           ("A kererū swallows a miro fruit. Role?", ["it eats another living thing"], "consumer")],
    "mist": ["Calling fungi such as mushrooms plants (they are decomposers).", "Thinking decomposers are only pests that spoil food.", "Thinking animals can make their own food."],
    "faq": [("What is the difference between a producer and a consumer?", "A producer, such as a kōwhai tree, makes its own food from sunlight. A consumer, such as a tūī, gets its energy by eating other living things."),
            ("Which living things are decomposers?", "Fungi, bacteria, earthworms and slaters. They break down dead plants, animals and waste."),
            ("Why do decomposers matter?", "They recycle nutrients from dead matter back into the soil, so new plants can grow.")]}}

OWN["physical-conditions-of-habitats"] = {"year": 7, "rep": [("Australian habitats", "New Zealand habitats")], "over": '''
LIVE = ["the number of fantails", "the kinds of birds", "the number of trees", "the amount of grass eaten by sheep", "the number of predators"]
SC = [("A braided river almost dries up during a Canterbury drought.", "amount of water"),
      ("A marine heatwave warms the sea around a kelp bed.", "temperature"),
      ("Tall rimu and tawa trees shade the forest floor.", "amount of light"),
      ("Sea water is pushed up into a stream mouth at every high tide.", "amount of salt (salinity)"),
      ("Algae grow in a still lake and use up the oxygen at night.", "amount of oxygen in the water"),
      ("Snow covers the tussock tops in winter.", "temperature"),
      ("Pumice soil near Taupō lets rain drain away quickly.", "type of soil"),
      ("A storm knocks down big trees, so more sunlight reaches the ground.", "amount of light"),
      ("Floods cover a wetland for several weeks.", "amount of water"),
      ("Salty spray blows over the plants on a sea cliff.", "amount of salt (salinity)"),
      ("Clay soil stays waterlogged after rain.", "type of soil"),
      ("Trees beside a stream are cut down and the water gets warmer.", "temperature")]
AUW = [("a mānawa (mangrove)", "warm, muddy northern harbours", "Its leaves get rid of salt and its roots poke up to take in air."),
       ("a mountain daisy", "cold, windy alpine slopes", "Its thick leaves have a woolly underside that holds in water and warmth."),
       ("a silver fern", "shady, damp gullies", "Its broad fronds catch the little light that gets through the trees."),
       ("a pōhutukawa", "salty sea cliffs", "Its tough leaves have fine hairs underneath that save water in the wind."),
       ("bull kelp", "cold seas with big waves", "Its strong holdfast grips the rock and its rubbery blades bend with the waves."),
       ("a whio (blue duck)", "clean, fast mountain rivers", "Its large webbed feet and streamlined shape cope with rapids."),
       ("a glow-worm", "dark, damp, still caves", "Its sticky threads work only where there is no wind to tangle them."),
       ("pīngao", "loose, dry sand dunes", "Its long runners hold on as the sand moves."),
       ("raupō", "wetlands with shallow, still water", "Air spaces in its leaves and stems carry oxygen down to its roots."),
       ("matagouri", "dry inland valleys", "Its tiny leaves lose very little water.")]
HAB = [("a high alpine slope", "cold, windy and snowy in winter", "a vegetable sheep plant"),
       ("the floor of a lowland forest", "damp, still and shady", "a filmy fern"),
       ("a sand dune", "loose, dry, salty and windy", "pīngao"),
       ("a rocky shore between the tides", "covered by the sea, then dry, twice a day", "a barnacle"),
       ("a mangrove harbour in Northland", "warm, salty and muddy", "a mānawa"),
       ("a raupō wetland", "shallow, still fresh water with soggy soil", "a mudfish"),
       ("a fast mountain river", "cold, clear and full of oxygen", "a whio"),
       ("a limestone cave", "dark, damp and still, with the same temperature all year", "a glow-worm")]
def g_hab():
    h, cond, liv = R.choice(HAB)
    if R.random() < .5:
        w = sorted({x[1] for x in HAB if x[0] != h})
        return tq("Which physical conditions best describe %s?" % h, cond, R.sample(w, 3), "%s: %s." % (h[0].upper() + h[1:], cond))
    w = sorted({x[2] for x in HAB if x[0] != h})
    return tq("Which living thing is best suited to %s (%s)?" % (h, cond), liv, R.sample(w, 3), "Its features suit these conditions.")
POOL1 = pool(R, [
    ("What is a habitat?", "the place where a living thing lives and finds what it needs", ["a group of the same animals living together", "a kind of food", "the weather on one day"], "It provides food, water, shelter and the right conditions."),
    ("Which list contains only physical conditions?", "temperature, light, water, soil", ["trees, birds, light, soil", "food, predators, water, grass", "frogs, rain, wind, insects"], "Physical conditions are non-living."),
    ("Why does a bean plant grown in a dark cupboard become pale and thin?", "It does not get enough light to make food.", ["It gets too much water.", "Cupboards are too cold for all plants.", "Beans only grow at night."], "Plants need light to make their food."),
    ("Kelp likes cool water. What may happen to a kelp bed in a long marine heatwave?", "The kelp becomes weak and some of it dies.", ["The kelp grows roots and walks away.", "The kelp turns into rock.", "Nothing, because the sea never warms."], "Temperature is a physical condition of the sea too."),
    ("Few garden vegetables grow well right beside the beach. What is the main reason?", "Salt spray makes it hard for them to hold on to water.", ["Beaches have no sunlight.", "Waves are too noisy for plants.", "Sand is always frozen."], "Coastal natives such as pōhutukawa and taupata cope with salt."),
    ("How can draining a wetland affect mudfish?", "Their shallow, damp home disappears, so few survive.", ["They grow bigger in dry soil.", "They turn into land animals.", "Nothing changes for them."], "Mudfish can survive a short dry time in damp mud, but not a lost wetland."),
    ("A big tree falls and lets sunlight onto the forest floor. What happens next?", "Many seedlings grow quickly towards the light.", ["No plants can ever grow there again.", "The soil turns into sand.", "The tree stands up again."], "Light was the condition holding the seedlings back."),
    ("Why do mangroves grow in Auckland and Northland harbours but not in Southland?", "Young mangroves are killed by frost.", ["Southland has no mud.", "Southland has no tides.", "Mangroves need to be near a city."], "Temperature sets the southern edge of where they live."),
    ("Which change in a stream would most harm trout, bullies and mayfly nymphs?", "less oxygen in the water", ["more shade on a hot day", "clean, cool water", "a few more stones to hide under"], "They all take oxygen from the water."),
    ("Why do different plants grow on the West Coast and in Central Otago?", "One is very wet and the other is very dry.", ["One has no soil at all.", "One has no sunlight at all.", "Plants only grow in the North Island."], "Mountains catch the rain on the West Coast side."),
])
POOL5 = pool(R, [
    ("Mia wants to test whether temperature affects how fast cress seeds sprout. What should she change?", "the temperature", ["the type of seed", "the amount of water", "the light"], "Change only the temperature."),
    ("In Mia's cress test, what should she measure?", "the number of seeds that sprout each day", ["the room temperature only", "the colour of the dish", "the time she starts"], "Measure the result of the change."),
    ("Jack counts slaters under logs in a dry area (4) and a damp area (31). What does this suggest?", "Slaters prefer damp conditions.", ["Slaters prefer dry conditions.", "Slaters do not live under logs.", "The number was chance only."], "The big difference suggests a pattern; repeating would check it."),
    ("Ruby measures the soil in full sun (31 °C) and under a tree (17 °C) on a January afternoon. Where would a worm be safer?", "under the tree", ["in full sun", "both are the same", "on the concrete path"], "Shade keeps soil cooler and damper."),
    ("Which tool would Kai use to measure how much light reaches the forest floor?", "a light meter", ["a thermometer", "a rain gauge", "a ruler"], "Light meters measure brightness."),
    ("Which tool measures rainfall in a habitat?", "a rain gauge", ["a light meter", "a thermometer", "a stopwatch"], "Rainfall is measured in millimetres."),
    ("A class finds fewer mayfly nymphs in a stream after the trees beside it are cut. Which condition should they measure first?", "the water temperature", ["the colour of the sky", "the number of cars nearby", "the length of the stream"], "Without shade, the water warms and holds less oxygen."),
    ("Ella grows two sets of seedlings with the same soil, water and light, but one set is watered with salty water. What is she testing?", "how salinity affects plant growth", ["how light affects growth", "how soil type affects growth", "how temperature affects growth"], "Only the salt changes."),
])
''', "text": {
    "meta": "Free Year 7 science worksheets on the physical conditions of habitats: temperature, water, light, soil and salt, and how they decide what lives in New Zealand's forests, rivers, wetlands and shores. 100 questions with answers.",
    "think": "<p><b>The physical conditions of a habitat are its non-living parts: temperature, water, light, soil, salt and oxygen.</b></p><ul>"
             "<li>Each living thing grows best in a certain range of conditions.</li>"
             "<li>When conditions change (a drought, a flood, a marine heatwave, a cleared stream bank), some living things do better and others struggle or die.</li>"
             "<li>To test a condition, change only that condition and measure growth or survival.</li></ul>",
    "ex": [("Trees beside a stream are cut down. Which condition changes first?", ["the shade has gone", "the sun warms the water"], "temperature (and light)"),
           ("Seedlings: 0 h light 2 cm, 8 h light 15 cm. Pattern?", ["height goes up as light goes up"], "more light, more growth")],
    "mist": ["Calling a living thing (such as predators or trees) a physical condition.", "Thinking more water or light is always better (too much can harm).", "Changing two conditions in one test."],
    "faq": [("What are physical conditions in a habitat?", "They are the non-living parts of a habitat, such as temperature, water, light, soil, wind, salt and oxygen in the water."),
            ("How does drought affect living things in New Zealand?", "Streams shrink, warm up and hold less oxygen, so fish and insects struggle. Kiwi find it hard to probe hard, dry soil, and pasture stops growing."),
            ("Why do mangroves grow only in the north?", "Frost kills young mangroves, so they grow only in the warmer harbours of the upper North Island.")]}}

OWN["classification-and-dichotomous-keys"] = {"year": 8, "rep": [("Australian mammals and plants", "Mammals and plants")], "over": '''
MAM = [("platypus", "monotreme"), ("short-beaked echidna", "monotreme"), ("brushtail possum", "marsupial"), ("dama wallaby", "marsupial"),
       ("kangaroo", "marsupial"), ("koala", "marsupial"), ("long-tailed bat (pekapeka)", "placental mammal"), ("Hector's dolphin", "placental mammal"),
       ("fur seal (kekeno)", "placental mammal"), ("stoat", "placental mammal"), ("hedgehog", "placental mammal"), ("sheep", "placental mammal")]
POOL1 = pool(R, [
    ("Why do scientists classify living things?", "to organise them into groups by shared features so they are easier to study", ["to give each of them a nickname that is easy to remember", "to sort them by size only", "to decide which ones are pretty"], "Classification shows relationships."),
    ("What is a dichotomous key?", "a key with pairs of choices that lead to the name of an organism", ["a list of animals in alphabetical order with pictures", "a map of habitats", "a key that opens a cage"], "Dichotomous means dividing into two."),
    ("Which is the best question for a dichotomous key?", "Does it have six legs?", ["Is it pretty?", "Is it big?", "Do I like it?"], "Key questions must be about features anyone can observe."),
    ("Why is a katipō not an insect?", "It has eight legs and two body parts; insects have six legs and three.", ["It has wings, and insects never do.", "It lives in sand dunes.", "It is too small."], "The katipō is a spider, so it is an arachnid."),
    ("A pekapeka (bat) has fur, wings and feeds its young milk. Which group is it in?", "mammals", ["birds", "reptiles", "insects"], "Fur and milk make it a mammal. Bats are New Zealand's only native land mammals."),
    ("A tuatara looks like a lizard. Why do scientists put it in its own group?", "Its skull and teeth are different from those of all lizards.", ["It is green instead of brown.", "It lives on islands.", "It is awake at night."], "It is the last living member of an ancient reptile group."),
    ("The scientific names of the tūī, ruru and kererū all end in novaeseelandiae. What does this word mean?", "of New Zealand", ["of the forest", "with feathers", "singing at night"], "The first word is the genus; the second names the species."),
    ("Why do scientists use two-part Latin names?", "Every scientist in the world can use the same name for a species.", ["Latin names are shorter than other names.", "They are easier to spell.", "Common names are not allowed."], "Ruru, morepork and boobook are names for closely related owls; the scientific name avoids mix-ups."),
    ("Which feature do all vertebrates share?", "a backbone", ["feathers", "six legs", "a shell"], "Fish, amphibians, reptiles, birds and mammals are vertebrates."),
    ("New Zealand's native frogs (pepeketua) skip the swimming tadpole stage. Why are they still amphibians?", "They have moist skin with no scales, like other amphibians.", ["They have feathers like birds.", "They live only in the sea.", "They have dry, scaly skin."], "Groups are based on many features, not on one."),
    ("Which is a feature of reptiles such as skinks and geckos?", "dry, scaly skin", ["feathers", "moist skin without scales", "fur"], "Most New Zealand skinks and geckos give birth to live young."),
    ("Māori names group some living things by how they are used or where they live. What does this show?", "There can be more than one useful way to group living things.", ["Only one way of grouping is allowed.", "Names are chosen by chance.", "Grouping is never useful."], "Careful observation is behind every good system."),
])
POOL5 = pool(R, [
    ("Mia's key starts 'Does it live in water?' Why is this a weak first question?", "Habitat is not a body feature; very different animals live in water.", ["It is too long for a key question.", "It has two answers.", "Animals cannot live in water."], "Use features of the organism."),
    ("Jack finds an insect in the leaf litter. Which feature should he look at first in a key to insects?", "whether it has wings", ["where he found it", "how fast it moves today", "its favourite food"], "Use clear, observable features."),
    ("A key has 5 animals. What is the smallest number of questions that can separate them all?", "4", ["2", "5", "10"], "Each question splits one group into two, so 5 animals need at least 4 questions."),
    ("Ruby's key question is 'Is it large?' What is the problem?", "Large is not clear; people may answer differently.", ["It has a yes/no answer.", "It is a body feature.", "Nothing is wrong."], "Use measurable features, such as 'Is it longer than 10 cm?'"),
    ("You find a bone of an extinct animal with feather marks beside it. Which group does it belong to?", "birds", ["mammals", "reptiles", "amphibians"], "Among living animals, feathers are found only on birds. Moa feathers have been found in dry caves."),
    ("Why might scientists change the classification of an animal?", "New evidence, such as DNA, shows it is more closely related to another group.", ["They get bored with the old name and want a new one to use.", "The animal changes colour.", "Its name is too long."], "DNA showed that the closest relatives of kiwi were the extinct elephant birds of Madagascar."),
])
''', "text": {
    "meta": "Free Year 8 science worksheets on classification and dichotomous keys: vertebrates and invertebrates, tuatara, pekapeka and wētā, plant groups, scientific names and using keys. 100 questions with answers.",
    "think": "<p><b>Scientists classify living things into groups by the features they share.</b></p><ul>"
             "<li>Vertebrates (backbone): fish, amphibians, reptiles, birds, mammals. Invertebrates: insects, arachnids, crustaceans, molluscs, worms.</li>"
             "<li>Mammals have three groups: monotremes (lay eggs), marsupials (pouch) and placental mammals. New Zealand's only native land mammals are bats.</li>"
             "<li>A dichotomous key asks pairs of questions about clear, observable features until only one organism is left.</li></ul>",
    "ex": [("Eight legs, two body parts. Group?", ["insects have six legs"], "arachnid"),
           ("Moist skin, no scales, lays eggs in damp places. Group?", ["reptiles have dry scales"], "amphibian")],
    "mist": ["Classifying by habitat or size instead of body features.", "Calling spiders insects.", "Writing key questions that are opinions, such as 'Is it pretty?'"],
    "faq": [("Is a tuatara a lizard?", "No. It is a reptile, but it belongs to a different, much older group. Its closest relatives died out millions of years ago."),
            ("How do I write a good dichotomous key?", "Use questions with only two answers about features anyone can see or measure, such as 'Does it have legs?' Split the group at each step until each organism is on its own."),
            ("Why do species have scientific names?", "A two-part scientific name, such as Prosthemadera novaeseelandiae for the tūī, is the same in every country, so scientists know exactly which species they mean.")]}}

OWN["food-webs-and-ecosystems"] = {"year": 8, "rep": [("Human impact in Australia", "Human impact in New Zealand")], "over": '''
INTRO = [("stoats", "climb and swim well and kill the eggs, chicks and adults of native birds"),
         ("brushtail possums", "strip the leaves of trees such as rātā and also eat eggs and chicks"),
         ("ship rats", "eat eggs, seeds, wētā and other insects high in the trees"),
         ("rabbits", "graze tussock land bare, so the soil blows or washes away"),
         ("German and common wasps", "take the honeydew and insects that beech forest birds need"),
         ("koi carp", "stir up mud in lakes and rivers, so water plants get less light"),
         ("wilding pines", "grow up through tussock and shade out the native plants")]
def g_intro():
    a, eff = R.choice(INTRO)
    w = sorted({x[1] for x in INTRO if x[0] != a})
    return tq("How do %s harm New Zealand ecosystems?" % a, "They " + eff + ".", ["They " + x + "." for x in R.sample(w, 3)],
              "Introduced species often have few natural enemies here, so their numbers grow quickly.")
POOL1 = pool(R, [
    ("Where does almost all the energy in an ecosystem come from?", "the Sun", ["the soil", "decomposers", "the top predator"], "Producers capture light energy."),
    ("Why do food chains rarely have more than five links?", "Energy is lost at each step, mostly as heat, so little reaches the top.", ["Animals run out of food at night, so chains stop.", "Predators eat plants.", "Energy is made at each step."], "Only about 10% passes on."),
    ("Is energy recycled in an ecosystem like matter is?", "No. Energy flows through and is lost as heat; matter is recycled.", ["Yes, energy goes round in exactly the same way as matter.", "Energy is made by decomposers.", "Matter is lost as heat."], "Matter cycles; energy flows."),
    ("What is competition?", "organisms trying to get the same limited resource", ["one organism eating another organism", "both organisms helping each other", "a parasite living on a host"], "For example, wasps and kākā compete for honeydew in beech forests."),
    ("Tūī drink nectar from kōwhai flowers and carry pollen to other trees. Which relationship is this?", "mutualism", ["parasitism", "predation", "competition"], "Both benefit."),
    ("A tick feeds on a kiwi's blood. Which relationship is this?", "parasitism", ["mutualism", "competition", "producer–consumer"], "The tick benefits; the kiwi is harmed."),
    ("Why were stoats brought to New Zealand in the 1880s?", "to control rabbits on farms", ["to feed the kiwi", "to clean the rivers", "to carry pollen"], "They spread into the forests and hunted native birds instead."),
    ("Fishing removes most large snapper and crayfish from a reef. Kina numbers explode. What happens to the reef?", "The kina eat the kelp, and the fish that shelter in it leave.", ["The kelp grows faster and more fish arrive.", "Nothing changes.", "The kina turn into kelp."], "Inside marine reserves such as Goat Island, kelp has grown back."),
    ("Which human activity helps protect food webs?", "trapping introduced predators and protecting habitats", ["clearing native bush", "dumping rubbish in rivers", "bringing in new predators"], "Many communities run their own trapping groups."),
    ("Why does a food web with many species usually cope better with change?", "If one food source is lost, animals can eat others.", ["There is less energy in it.", "There are fewer predators.", "Plants grow faster."], "Diversity makes ecosystems more stable."),
])
POOL5 = pool(R, [
    ("A class counts 400 insects, 30 skinks and 1 harrier hawk in a tussock block. What does this pattern show?", "There are fewer organisms at each higher feeding level.", ["Top predators are the most common animals.", "Insects eat hawks.", "Energy increases up the chain."], "Less energy reaches each level."),
    ("Rats are removed from an island. Wētā numbers rise, and so do the numbers of tīeke (saddlebacks). What is the best explanation?", "Fewer rats eat the wētā, so there is more food for tīeke.", ["Rats were food for the wētā.", "Tīeke stopped eating insects.", "Wētā grow only on islands without birds."], "Changes pass along the web."),
    ("Scientists count whio on the same river each year for 10 years. Why collect data for so long?", "to see real trends, not just changes from one year to the next", ["because the ducks are slow to count", "to make the data smaller", "it is not useful"], "Long-term data shows patterns."),
    ("Which method is best for estimating the number of sandhoppers on a beach?", "count them in several random 1 m squares (quadrats) and scale up", ["count every sandhopper", "guess from the car park", "count only the biggest ones"], "Sampling saves time and is reliable if random."),
    ("A student says, 'Every predator is bad for an ecosystem.' Why is this not correct?", "Native predators such as ruru and eels help keep prey numbers in balance.", ["Predators make the energy.", "Predators are producers.", "Prey stop eating without predators."], "The problem is predators that a food web has never met before."),
    ("Rabbits, then stoats to eat the rabbits: what lesson does this story teach about bringing in a new species?", "Test carefully, because the new species may harm native ones.", ["A new species always fixes the problem.", "New species never spread.", "Rabbits and stoats eat the same food."], "Today a new species must be approved before it can be released."),
])
''', "text": {
    "meta": "Free Year 8 science worksheets on food webs and ecosystems: energy flow, competition, mutualism and parasitism, and how stoats, possums and fishing change New Zealand food webs. 100 questions with answers.",
    "think": "<p><b>A food web shows how energy flows from producers to consumers in an ecosystem.</b></p><ul>"
             "<li>Only about 10% of the energy at one level passes to the next; the rest is lost, mostly as heat.</li>"
             "<li>Organisms interact through predation, competition, mutualism (both benefit) and parasitism (one is harmed).</li>"
             "<li>Introduced species such as stoats, rats and possums can upset food webs that grew up without them.</li></ul>",
    "ex": [("Producers have 10 000 kJ. About how much reaches herbivores?", ["about 10% passes on"], "about 1000 kJ"),
           ("Tūī and kōwhai. Relationship?", ["the tūī gets nectar", "the kōwhai gets its pollen moved"], "mutualism")],
    "mist": ["Thinking energy is recycled like matter.", "Thinking removing any predator always helps an ecosystem.", "Calling every close relationship mutualism (in parasitism one is harmed)."],
    "faq": [("Why is energy lost along a food chain?", "Each organism uses most of the energy it takes in to live, move and keep warm. This energy is lost as heat, so only about 10% is passed on."),
            ("Why are stoats such a problem in New Zealand?", "Our birds lived for millions of years without ground-hunting mammals. Many nest on the ground or in holes, so stoats easily find their eggs, chicks and sitting parents."),
            ("What is the difference between mutualism and parasitism?", "In mutualism both organisms benefit. In parasitism the parasite benefits and the host is harmed.")]}}

UNIT = {
    "year-1/grouping-living-things": [(r"\ban adder\b", "a skink")],
    "year-4/living-and-non-living-things": [(r"\ba guppy\b", "a goldfish"), (r"\bguppies\b", "goldfish"), (r"\bGuppies\b", "Goldfish"), (r"\bA balsam plant\b", "A tomato plant")],
    "year-6/weathering-erosion-and-deposition": [(r"spinifex grass cuttings", "marram grass cuttings")],
    "year-7/reversible-and-irreversible-changes": [(r"Wattle seeds", "Chestnuts")],
    "year-5/food-chains-and-food-webs": [(r"A mudskipper eats snails but is eaten by kingfishers", "A bully eats insects but is eaten by eels"), (r"more rabbits than foxes", "more rabbits than hawks"), (r"Foxes are bigger", "Hawks are bigger"), (r"Rabbits eat foxes", "Rabbits eat hawks"), (r"\bguppies\b", "goldfish"), (r"\bGuppies\b", "Goldfish")],
    "year-7/physical-conditions-of-habitats": [(r"crabs and mudskippers", "crabs and small fish"), (r"Mudskippers are", "Small fish are"), (r"The mudskippers", "The small fish"), (r"\bGuppies\b", "Goldfish"), (r"\bguppy\b", "goldfish"), (r"such as Hydrilla", "such as milfoil"), (r"\bguppies\b", "goldfish")],
    "year-8/food-webs-and-ecosystems": [(r"conserve the mangroves at Sungei Buloh", "protect the Whangamarino wetland in Waikato"), (r"They are habitats for many organisms and protect the coast from erosion", "It is home to many organisms and soaks up flood water"),
        (r"Mangroves cause floods and are only for tourists", "Wetlands cause floods and are only for tourists"), (r"They have no living things\.", "It has no living things."), (r"They are only for tourists", "It is only for tourists")],
    "year-2/needs-of-living-things": [(r"the milk and the warm, safe pouch|milk and the warm, safe pouch", "milk and a warm, safe place"), (r"What does a joey need", "What does a newborn kitten need")],
    "year-4/life-cycles": [(r"\bjoey\b", "lamb")],
    "year-4/working-scientifically": [(r"\bibises\b", "ducks"), (r"\brosellas\b", "tūī"), (r"\blorikeets\b", "fantails"), (r"\bwillie wagtails\b", "silvereyes"), (r"\bcrows\b", "sparrows")],
    "year-5/the-water-cycle": [(r"\brivers, dams, oceans\b", "rivers, lakes, oceans"), (r"into a creek and then into a dam", "into a stream and then into a lake"), (r"rivers, lakes, oceans, dams and", "rivers, lakes, oceans, wetlands and"),
                               (r"in dams, rivers, oceans", "in lakes, rivers, oceans")],
    "year-11/evolution-and-natural-selection": [(r"\bOne gum tree\b", "One oak tree")],
    "year-12/biodiversity-and-classification": [(r"quolls and bandicoots", "kiwi, stoats and rats")],
    "year-12/biogeochemical-cycles": [(r"legumes such as wattles", "legumes such as clover and kōwhai")],
    "year-12/ecosystem-dynamics": [(r"a bandicoot", "a kiwi"), (r"from a eucalyptus", "from a beech tree"), (r"A single eucalyptus", "A single beech tree")],
    "year-13/homeostasis": [(r"Many small marsupials and bats use torpor on cold nights", "Small bats, such as New Zealand's pekapeka, use torpor when it is cold"), (r"spinifex hopping mouse", "desert hopping mouse")],
}
SIMPLE = [(r"\bIn in New Zealand\b", "In New Zealand"), (r"\ba gum tree\b", "a kōwhai tree"), (r"\bA gum tree\b", "A kōwhai tree"), (r"\bgum tree\b", "kōwhai tree"), (r"\bgum trees\b", "kōwhai trees"),
          (r"\bgum leaf\b", "kōwhai leaf"), (r"\ba wattle\b", "a mānuka bush"), (r"\bwattle\b", "mānuka"), (r"\bsmell of eucalyptus\b", "smell of lavender"), (r"\beucalyptus\b", "pine"),
          (r"\bjumper\b", "jersey"), (r"\bjumpers\b", "jerseys"), (r"\bAn icy pole\b", "An ice block"), (r"\ban icy pole\b", "an ice block"), (r"\bicy poles\b", "ice blocks"), (r"\bicy pole\b", "ice block"),
          (r"\bgreen tree frog\b", "bell frog"), (r"\bbushfires\b", "wildfires"), (r"\bBushfires\b", "Wildfires"), (r"\bbushfire\b", "wildfire"), (r"\bcreek\b", "stream"), (r"\bcreeks\b", "streams")]
