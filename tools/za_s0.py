# -*- coding: utf-8 -*-
"""South Africa, CAPS Life Skills, Beginning Knowledge (science topics), Grade R-3 (built with za_sci). UNITS(grade), grade 0 = Grade R.
The question sets come from the Ontario and B.C. Grade 1-2 science units (written in South African English by za_sci)."""
import re
from za_sci import ZU
from cabc_sci import _part

# northern-hemisphere month facts (sunset times, December darkness) do not fit South Africa
_MONTH = re.compile(r"January|February|March|April|May|June|July|August|September|October|November|December")


def _south(f):
    def g():
        it = f()
        if it is None or _MONTH.search(re.sub(r"<[^>]+>", " ", it["q"] + " " + " ".join(it["c"]) + " " + it["e"])):
            return None
        return it
    g.__name__ = getattr(f, "__name__", "g")
    return g

LL, MM, EC, PE = "Life and Living", "Matter and Materials", "Energy and Change", "Planet Earth and Beyond"


def UNITS(grade):
    return {0: GR, 1: G1, 2: G2, 3: G3}[grade]()


def U(area, sort, slug, topic, std, title, short, what, kb, ks, a, b, ex, mist, faq, src, grade):
    gl = "Grade R" if grade == 0 else "Grade %d" % grade
    meta = "Free %s Life Skills (Beginning Knowledge) worksheets (CAPS): %s. 100 short questions with answers and pictures." % (gl, what)
    rows = []
    for t, s in src:
        rows.append((t, s))
    return ZU(area, sort, slug, topic, std, title, short, meta, kb, ks, "<p>%s</p><p>%s</p>" % (a, b), ex, mist, faq,
              lambda X: [(t, [(_south(_part(X, s_)), 20)]) for t, s_ in rows])


def GR():
    g = 0
    on1, bk = "caon_sci1:%s:%d", "cabc_s0:%s:%d:0"
    return [
        U(LL, 1, "my-body-and-senses", "My body", "Learners name the parts of the body and the five senses, and talk about keeping the body clean, healthy and safe.",
          "My Body and My Senses", "My body", "parts of the body, the five senses and keeping healthy",
          "I have five senses", "I see, hear, smell, taste and touch.",
          "Our body has a head, a neck, arms, hands and legs. We use our eyes to see, our ears to hear and our nose to smell.",
          "We taste with our tongue and feel with our skin. We wash our hands, brush our teeth and sleep well to stay healthy.",
          [("What do you use to hear a bird sing?", ["Sounds go into our ears."], "your ears")],
          ["Thinking we only feel with our hands: we feel with our skin all over the body.", "Thinking sweets are good to eat every day."],
          [("How many senses do we have?", "Five: seeing, hearing, smelling, tasting and touching."),
           ("Why do we wash our hands?", "To wash away germs before we eat and after we use the toilet.")],
          [(t, on1 % ("the-body-and-senses", i + 1)) for i, t in enumerate(["Parts of the body", "The five senses", "Senses keep us safe", "Staying healthy", "Using my senses"])], g),
        U(LL, 2, "plants-and-animals-around-us", "Plants and animals", "Learners look at plants and animals around them, name their parts and say what they need to live.",
          "Plants and Animals Around Us", "Plants and animals", "plants and animals, their parts, what they need and where they live",
          "Plants and animals are alive", "They need food, water and air to live and grow.",
          "Plants and animals are living things. They grow and they need water and air.",
          "Animals eat food and move about. Plants make their own food with sunlight. Animals live in homes such as nests and burrows.",
          [("Where does a bird lay its eggs?", ["Birds build a home with twigs and grass."], "in a nest")],
          ["Thinking plants are not alive because they do not walk.", "Thinking plants do not need water."],
          [("What do plants need?", "Water, air, sunlight and soil."), ("What do animals need?", "Food, water, air and a safe place to live.")],
          [(t, bk % ("features-of-plants-and-animals", i + 1)) for i, t in enumerate(["Plants and animals", "Animal bodies", "What plants need", "What animals need", "Homes and habitats"])], g),
        U(PE, 3, "weather-and-the-sky", "Weather", "Learners describe the weather each day, dress for the weather and talk about day and night.",
          "The Weather and the Sky", "Weather", "sunny, rainy, windy and cloudy days, weather safety and day and night",
          "The weather changes", "It can be sunny, rainy, windy or cloudy.",
          "We look at the sky to see the weather. On a sunny day it is hot. On a rainy day we need an umbrella.",
          "In the day the Sun gives us light. At night it is dark and we can see the Moon and stars.",
          [("What should you take when it is raining?", ["Rain makes us wet."], "an umbrella or a raincoat")],
          ["Thinking the Sun goes away at night: it is still shining on the other side of the Earth.", "Staying under a tree in a thunderstorm."],
          [("Why must we not look at the Sun?", "It is so bright that it can hurt our eyes."), ("What do we see at night?", "The Moon and the stars.")],
          [("Weather every day", bk % ("weather-and-seasons", 1)), ("Weather and safety", bk % ("weather-and-seasons", 2)),
           ("Day and night", on1 % ("day-night-and-weather", 1)), ("The Sun in the sky", on1 % ("day-night-and-weather", 2)), ("Watching the sky", on1 % ("day-night-and-weather", 5))], g),
        U(MM, 4, "materials-around-us", "Materials", "Learners sort objects by what they are made of and by how they feel, and reuse and recycle things.",
          "What Things Are Made Of", "Materials", "wood, metal, plastic, paper and cloth, hard and soft, rough and smooth, and recycling",
          "Things are made of materials", "Wood, metal, plastic, paper and cloth are materials.",
          "A table can be made of wood. A spoon can be made of metal. A cup can be made of plastic.",
          "Some materials are hard and some are soft. Some are rough and some are smooth. We can reuse and recycle many things.",
          [("What is a pillow: hard or soft?", ["Press it with your hand."], "soft")],
          ["Thinking an object can only be made of one material: a chair can have a wooden seat and metal legs.", "Throwing away things that can be reused."],
          [("What can we recycle?", "Paper, glass bottles, cans and many plastic bottles."), ("Why is glass used for windows?", "Because we can see through it.")],
          [(t, bk % ("familiar-materials", i + 1)) for i, t in enumerate(["What is it made of?", "Hard, soft, rough and smooth", "Choosing materials", "Reduce, reuse, recycle", "Testing materials"])], g),
    ]


def G1():
    g = 1
    on1, b1 = "caon_sci1:%s:%d", "cabc_s0:%s:%d:1"
    return [
        U(LL, 1, "living-and-non-living-things", "Living and non-living things", "Learners sort things into living and non-living, and describe what living things do.",
          "Living and Non-living Things", "Living things", "living and non-living things, what living things do and plant and animal parts",
          "Living things grow", "They need food, water and air, and they make young.",
          "Living things grow, move, eat and breathe, and they make young. Plants, animals and people are living things.",
          "Non-living things, such as a stone, a cup or a car, do not grow, eat or make young.",
          [("Is a car living? It moves.", ["Does it grow or make young?"], "no, it is non-living")],
          ["Thinking anything that moves is living.", "Thinking a tree is non-living because it does not walk."],
          [("Is the Sun living?", "No. It gives light and heat, but it does not grow, eat or make young."), ("How do plants move?", "Slowly: their leaves turn towards the light.")],
          [(t, on1 % ("living-and-non-living-things", i + 1)) for i, t in enumerate(["Living or not living?", "What living things do", "Plants and animals", "Animal bodies", "Looking at living things"])], g),
        U(LL, 2, "needs-of-plants-and-animals", "Plants and animals", "Learners describe what plants and animals need to live and how people care for them.",
          "What Plants and Animals Need", "Needs of living things", "food, water, air, light and shelter for plants, animals and pets",
          "Living things have needs", "Plants need light and water. Animals need food, water and shelter.",
          "Plants need sunlight, water, air and soil. Without water a plant wilts.",
          "Animals need food, water, air and a safe home. Pets need us to feed them, give them water and keep them clean.",
          [("A plant in a dark cupboard looks pale and weak. What does it need?", ["Plants use sunlight to make food."], "light")],
          ["Thinking plants eat soil: they make their food with sunlight.", "Forgetting that pets need clean water every day."],
          [("Why do animals need a home?", "To stay safe, keep warm or cool and look after their young."), ("What do pets need?", "Food, clean water, shelter and care.")],
          [(t, on1 % ("needs-of-living-things", i + 1)) for i, t in enumerate(["Needs of animals", "Needs of plants", "Food for living things", "Homes and habitats", "Caring for living things"])], g),
        U(PE, 3, "day-and-night", "Day and night", "Learners describe day and night, the Sun, Moon and stars, and how the Sun seems to move across the sky.",
          "Day and Night", "Day and night", "day and night, the Sun, the Moon and the stars",
          "The Sun gives us day", "When it is night, it is day on the other side of the Earth.",
          "In the morning the Sun rises in the east. In the evening it sets in the west.",
          "At night it is dark. We may see the Moon and many stars. The Moon looks different on different nights.",
          [("Where does the Sun rise?", ["Look at the morning sky."], "in the east")],
          ["Thinking the Moon gives its own light: it shines because the Sun lights it.", "Thinking stars are only there at night: the bright Sun hides them in the day."],
          [("Why is it dark at night?", "Our side of the Earth is turned away from the Sun."), ("Is the Sun a star?", "Yes. It is the star closest to us.")],
          [("Day and night", b1 % ("patterns-in-the-sky-and-land", 1)), ("The Sun in the sky", b1 % ("patterns-in-the-sky-and-land", 2)),
           ("Watching the sky", b1 % ("patterns-in-the-sky-and-land", 3)), ("Weather every day", on1 % ("day-night-and-weather", 3)),
           ("Weather and safety", on1 % ("day-night-and-weather", 4))], g),
        U(MM, 4, "materials-and-their-properties", "Materials", "Learners describe materials as hard or soft, rough or smooth, and choose materials for a job.",
          "Materials and Their Properties", "Materials", "properties of materials, choosing materials and solids and liquids",
          "Pick the right material", "A raincoat is made of a material that keeps water out.",
          "Materials have properties: hard or soft, rough or smooth, bendy or stiff, and some let water through.",
          "We choose a material for the job. A raincoat must be waterproof. A window must let light through.",
          [("Why is a pot made of metal?", ["The pot must go on the stove."], "metal does not burn or melt on the stove")],
          ["Thinking paper is good for a raincoat.", "Thinking all solids are hard: a sponge is soft but it is a solid."],
          [("What is a liquid?", "Something that flows and takes the shape of its container, like water or milk."), ("Can you see through glass?", "Yes. Glass is transparent.")],
          [(t, b1 % ("materials-and-their-properties", i + 1)) for i, t in enumerate(["Properties of materials", "Choosing materials", "Solid or liquid?", "Liquids", "Solids"])], g),
    ]


def G2():
    g = 2
    on2, b2 = "caon_sci2:%s:%d", "cabc_s0:%s:%d:2"
    return [
        U(LL, 1, "animal-life-cycles", "Animals", "Learners describe how animals grow and change, from eggs or babies to adults, and how parents care for their young.",
          "How Animals Grow", "Animal life cycles", "life cycles, babies and parents, growing up and how parents help",
          "Animals grow and change", "A frog starts as an egg, then a tadpole, then a frog.",
          "Every animal has a life cycle. It is born or hatches, grows up and makes young of its own.",
          "Some young look like their parents, such as a calf. Some change a lot, such as a caterpillar that becomes a butterfly.",
          [("What does a tadpole grow into?", ["A tadpole lives in water and grows legs."], "a frog")],
          ["Thinking all young animals look like their parents.", "Thinking a caterpillar and a butterfly are different animals."],
          [("Which animals hatch from eggs?", "Birds, frogs, snakes, crocodiles and most insects."), ("How do parents help their young?", "They feed them, keep them warm and protect them.")],
          [(t, on2 % ("animal-life-cycles", i + 1)) for i, t in enumerate(["Life cycles", "Babies and parents", "Growing up", "How parents help", "Watching animals grow"])], g),
        U(LL, 2, "animal-groups-and-homes", "Animals", "Learners group animals by their body coverings and parts, what they eat and where they live.",
          "Animal Groups and Homes", "Animal groups", "groups of animals, body parts, what animals eat and animal homes",
          "Animals can be grouped", "Birds have feathers, fish have scales and mammals have hair.",
          "We can group animals by their bodies: birds have feathers and wings, fish have scales and fins, and mammals have hair or fur.",
          "We can also group animals by what they eat and where they live: in water, on land or in trees.",
          [("A zebra has hair and feeds milk to its young. Which group?", ["Animals with hair that feed milk to young are mammals."], "mammals")],
          ["Thinking a whale is a fish: it is a mammal that breathes air.", "Thinking a bat is a bird: it has fur, so it is a mammal."],
          [("Do all birds fly?", "No. An ostrich and a penguin are birds that cannot fly."), ("What does a herbivore eat?", "Only plants.")],
          [(t, on2 % ("animal-features-and-groups", i + 1)) for i, t in enumerate(["Animal groups", "Animal body parts", "What animals eat", "Animals and their homes", "Sorting animals"])], g),
        U(PE, 3, "water-in-our-lives", "Water", "Learners describe how we use water, where rain comes from and how to keep water clean and save it.",
          "Water in Our Lives", "Water", "how we use water, the water cycle, clean water and saving water",
          "Water is precious", "We need clean water to drink, cook and wash. Never waste it.",
          "All living things need water. We use water to drink, cook, wash and grow food.",
          "The Sun warms water and it rises as water vapour. It cools into clouds and falls as rain. We save water by closing the tap.",
          [("How can you save water when you brush your teeth?", ["Water runs while you brush."], "close the tap")],
          ["Thinking water never runs out: clean water must be saved.", "Throwing rubbish into rivers."],
          [("Where does rain come from?", "From clouds, which form when water vapour cools."), ("Why must we boil or clean river water?", "It can have germs that make us sick.")],
          [("Water in our lives", b2 % ("water-and-the-water-cycle", 1)), ("The water cycle", b2 % ("water-and-the-water-cycle", 2)),
           ("Clean water", b2 % ("water-and-the-water-cycle", 4)), ("Saving water", b2 % ("water-and-the-water-cycle", 5)),
           ("Weather, wind and rain", "caon_sci2:air-and-water-in-the-environment:4")], g),
        U(MM, 4, "solids-and-liquids", "Materials", "Learners tell solids from liquids, describe their properties and mix solids with liquids.",
          "Solids and Liquids", "Solids and liquids", "solids and liquids, their properties and mixing them",
          "Solids keep their shape", "Liquids flow and take the shape of their container.",
          "A solid, like a block or a stone, keeps its shape. A liquid, like water or juice, flows and can be poured.",
          "Some solids, like sugar and salt, dissolve in water. Some, like sand, do not.",
          [("Is honey a solid or a liquid?", ["Honey can be poured slowly."], "a liquid")],
          ["Thinking sand is a liquid because it can be poured: each grain is a solid.", "Thinking a liquid has its own shape."],
          [("What happens when ice melts?", "The solid ice changes into liquid water."), ("Does sugar disappear in tea?", "It dissolves: it is still there, so the tea tastes sweet.")],
          [(t, on2 % ("solids-and-liquids", i + 1)) for i, t in enumerate(["Solid or liquid?", "Properties of liquids", "Properties of solids", "Mixing solids and liquids", "Solids and liquids at home"])], g),
    ]


def G3():
    g = 3
    on3, b1, b2 = "caon_sci3:%s:%d", "cabc_s0:%s:%d:1", "cabc_s0:%s:%d:2"
    return [
        U(LL, 1, "parts-of-plants-and-what-they-need", "Plants", "Learners name the parts of a plant, say what each part does and what plants need to grow.",
          "Parts of Plants and What They Need", "Plant parts", "roots, stem, leaves and flowers, what plants need and plants we eat",
          "Every part has a job", "Roots take in water. Leaves make food. Flowers make seeds.",
          "A plant has roots, a stem, leaves and flowers. The roots hold the plant in the soil and take in water.",
          "The stem carries water up to the leaves. The leaves use sunlight to make food. Plants need water, light, air and soil.",
          [("Which part of a carrot do we eat?", ["The carrot grows under the ground."], "the root")],
          ["Thinking plants get their food from the soil: leaves make food with sunlight.", "Thinking roots grow up towards the light."],
          [("Why does a plant wilt?", "It does not have enough water."), ("Which part of a plant makes seeds?", "The flower.")],
          [(t, on3 % ("plant-parts-and-needs", i + 1)) for i, t in enumerate(["Parts of a plant", "What plants need", "How water moves in plants", "Plants we eat", "Plant investigations"])], g),
        U(LL, 2, "seeds-and-growing-plants", "Plants", "Learners describe how seeds grow into plants, how flowers make seeds and how seeds are spread.",
          "Seeds and Growing Plants", "Seeds and plants", "plant life cycles, germination, flowers and pollination and seed dispersal",
          "A seed grows into a plant", "Seed, seedling, plant, flower, seed: the cycle starts again.",
          "A seed needs water and warmth to germinate. A tiny root grows down and a shoot grows up.",
          "Bees carry pollen from flower to flower. Then seeds form. Wind, water and animals carry seeds to new places.",
          [("How does a sticky burr seed travel?", ["It has tiny hooks."], "it sticks to the fur of animals")],
          ["Thinking a seed needs light to start growing: it needs water and warmth first.", "Thinking bees hurt flowers: they help them make seeds."],
          [("What do seeds need to germinate?", "Water, air and the right warmth."), ("Why do fruits have seeds?", "So that new plants can grow.")],
          [(t, on3 % ("plant-life-cycles-and-seeds", i + 1)) for i, t in enumerate(["Plant life cycles", "Germination", "Flowers and pollination", "Seed dispersal", "Growing seeds"])], g),
        U(EC, 3, "light-and-sound", "Light and sound", "Learners name sources of light and sound, describe how light passes through materials and how sounds are made.",
          "Light and Sound", "Light and sound", "light sources, light and materials, making sounds and loud and soft, high and low sounds",
          "Light and sound travel", "We see light with our eyes and hear sound with our ears.",
          "The Sun, a torch and a candle give off light. Light passes through glass, but not through wood, so wood makes a shadow.",
          "Sound is made when something vibrates. Sounds can be loud or soft, and high or low.",
          [("Why does a drum make a sound?", ["The skin of the drum moves fast when you hit it."], "it vibrates")],
          ["Thinking the Moon makes its own light.", "Thinking sound can travel through empty space."],
          [("What is a shadow?", "A dark shape where light is blocked by an object."), ("How can you make a guitar note higher?", "Make the string tighter or shorter.")],
          [(t, b1 % ("light-and-sound", i + 1)) for i, t in enumerate(["Sources of light", "Light and materials", "Making sound", "How sound travels", "Loud, soft, high and low"])], g),
        U(PE, 4, "soil", "Soil", "Learners describe what soil is made of, kinds of soil, living things in soil and how to look after soil.",
          "Soil", "Soil", "what soil is, kinds of soil, living things in soil and caring for soil",
          "Soil helps plants grow", "Soil is made of rock bits, humus, water and air.",
          "Soil is made of tiny bits of rock, rotting plants and animals (humus), water and air.",
          "Sandy soil lets water through fast. Clay soil holds water. Earthworms make tunnels that let air into the soil.",
          [("Which soil holds the most water?", ["Clay has very small grains."], "clay soil")],
          ["Thinking soil is only dirt: it is full of living things.", "Thinking soil forms quickly: it takes hundreds of years."],
          [("How do earthworms help soil?", "They mix it and make tunnels for air and water."), ("What is compost?", "Rotted plant waste that makes soil rich.")],
          [(t, on3 % ("soils", i + 1)) for i, t in enumerate(["What is soil?", "Kinds of soil", "Living things in soil", "Caring for soil", "Soil investigations"])], g),
        U(EC, 5, "forces-and-magnets", "Forces", "Learners describe pushes and pulls, friction and gravity, and how magnets attract and repel.",
          "Forces and Magnets", "Forces and magnets", "pushes and pulls, friction, gravity and magnets",
          "A force is a push or a pull", "Magnets pull iron and steel. Like poles push away.",
          "A push or a pull can start something moving, stop it or change its direction. Gravity pulls things down to the Earth.",
          "Friction slows things down. A magnet pulls things made of iron and steel. Two north poles push each other away.",
          [("Will a magnet pick up a wooden spoon?", ["Magnets attract iron and steel."], "no")],
          ["Thinking magnets attract all metals: aluminium and copper are not attracted.", "Thinking heavy things fall because the air pushes them down."],
          [("What makes a ball roll to a stop?", "Friction between the ball and the ground."), ("What do the poles of a magnet do?", "Like poles repel and unlike poles attract.")],
          [(t, b2 % ("forces-and-magnets", i + 1)) for i, t in enumerate(["Pushes and pulls", "Friction", "Gravity", "Magnets attract and repel", "Magnetic materials"])], g),
    ]
