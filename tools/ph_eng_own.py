#!/usr/bin/env python3
"""PH English: snow, winter, American places, trees and animals -> Philippine ones (run after ph_ela.py, then apply_distractors.py). Safe to run again.
usage: ph_eng_own.py [--dry]"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nz_eng_own import walk
from in_eng_own import sub
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# exact pieces (no word borders)
EX = {
    "grade-2/compound-words": [("snowsflake", "footspath"), ("flakesnow", "pathfoot"), ("snowfla + ke", "footpa + th"), ("sn + owflake", "fo + otpath"), ("sno + wflake", "foo + tpath"), ("snowflake", "footpath"), ("Snowflake", "Footpath"),
        ("snow + flake", "foot + path"), ("snow flake", "foot path"), ("one small flake of snow", "a path for walking"), ("snowman", "firefly"), ("snow + man", "fire + fly"), ("snow man", "fire fly"), ("a man made of snow", "a small insect that glows at night")],
    "grade-5/making-inferences": [("What season is it most likely?", "What time of the year is it most likely?"), ("Kids built a snowman.", "Kids floated paper boats down the street."), ("We wore thick coats and mittens.", "We wore raincoats and boots."), ("Icicles hung from the roof.", "Rain drummed on the roof all week."), ("We drank hot cocoa by the fire.", "The river rose close to the road."),
        ("Snow covered the yard.", "Water covered the yard."), ("Orange and red leaves crunched under our feet.", "Bright parol lanterns hung in the windows."), ("The air turned cool and crisp.", "People walked to church before sunrise."), ("Geese flew south in a V.", "Carolers sang at our door."), ("We picked pumpkins at the farm.", "We bought bibingka after the early Mass."), ("We raked the leaves into a big pile.", "We wrapped small gifts in colored paper."),
        ("Lambs were born on the farm.", "Farmers cut the golden rice stalks."), ("The trees grew new green leaves.", "Grains dried on mats beside the road."), ("Rain showers came and went.", "Carts carried full sacks to the mill."), ("Tulips pushed up through the soil.", "The fields turned from green to gold."), ("We ran through the sprinkler.", "We swam in the river to cool down."),
        ("These clues describe winter.", "These clues describe the rainy season."), ("These clues describe fall.", "These clues describe the Christmas season."), ("These clues describe spring.", "These clues describe the rice harvest."), ("These clues describe summer.", "These clues describe the hot dry season.")],
    "grade-3/capitalization": [("Froze", "Sang")],
    "grade-11/hyphenation": [("Civil War", "Spanish Period")],
    "grade-2/context-clues": [("store them for winter", "store them for later")], "grade-3/context-clues": [("store them for the winter", "store them for later")],
}
TROLL = [("In a town in Norway, a troll", "In a town in Bukidnon, a troll")]
ALL = [
    # snow and ice
    ("trudged through the deep snow", "trudged through the deep mud"), ("deep snow", "deep mud"), ("ignored the small crack in the ice and kept skating toward the center of the lake", "ignored the small crack in the bamboo bridge and kept walking toward the middle"),
    ("ignored the small crack in the ice and kept skating", "ignored the small crack in the bamboo bridge and kept walking"), ("The crack hints", "The crack hints"),
    ("Watching the snow, Mr. Hale recalled the blizzard of 1978, when he and his brother had dug a tunnel to the neighbor’s house", "Watching the rain, Mr. Hale recalled the flood of 1978, when he and his brother had paddled a raft to the neighbor’s house"),
    ("Snow fell gently on the sleeping town, covering every rooftop in a quiet white blanket", "Mist settled gently on the sleeping town, covering every rooftop in a quiet white blanket"), ("A snowstorm in May", "A typhoon in February"), ("announced a snow day", "announced a rainy day"),
    ("It was so cold that my breath froze in midair", "It was so hot that my slippers melted on the road"), ("There was a huge amount of snow", "There was a huge amount of water"), ("After the blizzard buried the cars, Dad said, “Looks like a little snow.”", "After the flood covered the cars, Dad said, “Looks like a little water.”"),
    ("She told it every winter", "She told it every summer"), ("stared at the snow", "stared at the rain"), ("Across the frozen lake", "Across the silent lake"), ("the winter was short and cruel", "the rainy season was short and wild"), ("a family has hope this winter", "a family has hope this rainy season"),
    ("The snow fell", "The rain fell"), ("ran across the snow", "ran across the hills"), ("The road was very icy", "The road was very wet"), ("the road was very icy", "the road was very wet"), ("The road was icy", "The road was flooded"), ("the road was icy", "the road was flooded"), ("The road might be icy", "The road might be flooded"),
    ("one red mitten", "one red slipper"), ("Lost Mitten", "Lost Slipper"), ("the mitten", "the slipper"), ("her mitten", "her slipper"), ("red mitten", "red slipper"), ("a group of mittens", "a group of slippers"), ("mittens", "slippers"), ("winter came", "the rainy season came"), ("hungry in winter", "hungry in the rainy season"), ("Winter was too short", "The rainy season was too short"),
    ("Grasshopper's food in winter", "Grasshopper's food in the rainy season"), ("ate all of his food in winter", "ate all of his food"), ("Grasshopper’s Winter", "Grasshopper’s Rainy Season"), ("winter was far away", "the rainy season was far away"), ("the first snow fell", "the first heavy rain fell"),
    ("a snowman", "a sandcastle"), ("Leo's snowman", "Leo's sandcastle"), ("Owen's snowman", "Owen's sandcastle"), ("Build a Snowman", "Build a Sandman"), ("ball of snow", "ball of wet sand"), ("it a carrot nose", "it a tall tower"), ("a carrot nose and stick arms", "a shell nose and stick arms"),
    ("In winter it may snow", "In the rainy season it may flood"), ("The water falls back down as rain or snow", "The water falls back down as rain or hail"), ("as rain or snow", "as rain or hail"), ("Look, ____ snowing", "Look, ____ raining"), ("snowing", "raining"),
    ("The day the river froze", "The day the river sang"), ("the day the river froze", "the day the river sang"), ("The Day the River Froze", "The Day the River Sang"), ("Because it was cold (cause), the pond froze (effect)", "Because it rained hard (cause), the pond filled up (effect)"),
    ("Because the lake froze solid, people went ice skating", "Because the sea was calm, people went swimming"), ("because the lake froze solid", "because the sea was calm"), ("The lake froze solid", "The sea was calm"), ("the lake froze solid", "the sea was calm"), ("people went ice skating", "people went swimming"), ("People went ice skating", "People went swimming"),
    ("the sun melted the snow, the creek filled with water", "rain fell all night, the creek filled with water"), ("The sun melted the snow", "Rain fell all night"), ("the sun melted the snow", "rain fell all night"), ("a heavy coat, so she stayed warm in the snow", "a thick jacket, so she stayed warm on Mount Pulag"), ("wore a heavy coat", "wore a thick jacket"),
    ("stayed warm in the snow", "stayed warm on Mount Pulag"), ("the snow began to melt", "the puddles began to dry"), ("Nora's feet were cold in the snow", "Nora's feet were cold in the stream"), ("The snow melted in the sun", "The ice candy melted in the sun"),
    ("Bears eat a lot in the fall and then sleep through much of the winter. Squirrels store nuts to eat later. Some birds fly south to warmer places.", "Ants carry food into their nests before the heavy rains. Bees store honey to eat later. Some birds from cold countries fly to our warm islands."),
    ("Squirrels store nuts to eat later", "Bees store honey to eat later"), ("Bears eat a lot in the fall and then sleep through much of the winter", "Ants carry food into their nests before the heavy rains"), ("Some birds fly south to warmer places", "Some birds from cold countries fly to our warm islands"),
    ("Animals get ready for winter in different ways", "Animals get ready for hard seasons in different ways"), ("Ready for Winter", "Ready for Hard Seasons"), ("The icy wind", "The wild wind"), ("snowy owl", "gray owl"), ("snowy", "gray"),
    ("on the frozen pond", "in the covered court"), ("a big snowstorm", "a big flood"), ("I woke up and could not see out my window. The snow was up to my knees, and my fingers froze while we shoveled.", "I woke up and heard water in the kitchen. It was up to my knees, and my hands shook while we lifted the rice sacks."),
    ("was a white blanket over the town", "was a white blanket over the town"), ("The snow was a white blanket", "The fog was a white blanket"), ("the snow is not really", "the fog is not really"), ("Snow covered the town", "Fog covered the town"), ("the snow and a blanket", "the fog and a blanket"), ("The snow covered the whole town", "The fog covered the whole town"),
    ("Are dog loves the snow", "Are dog loves the beach"), ("the whole winter to finish", "the whole summer to finish"), ("It might snow tonight", "It might rain tonight"), ("because of the snow", "because of the rain"), ("Snowflakes drifting", "Moonbeams drifting"), ("Winter is too cold to enjoy", "Summer is too hot to enjoy"), ("it snowed", "it rained"),
    ("freezes every winter, is great for skating", "fills up every rainy season, is great for fishing"), ("under the snow", "under the leaves"), ("Heavy snow fell all night. Since the roads were covered", "Heavy rain fell all night. Since the roads were flooded"), ("Heavy snow", "Heavy rain"), ("In autumn", "In May"), ("to the ground in autumn. During the winter, it rests under the leaves. In spring, it sprouts, and by summer", "to the ground in April. During the first rains, it rests in the wet soil. In June, it sprouts, and by August"),
    ("The sun heated the snow on the mountain. Because the snow melted quickly, the river rose and flooded the valley", "Heavy rain fell on the mountain. Because the water ran down quickly, the river rose and flooded the valley"), ("Summer and winter are very different seasons", "The dry season and the rainy season are very different"), ("In contrast, winter days are short and cold", "In contrast, days in the rainy season are gray and wet"),
    ("If it snows, school will close", "If it floods, school will close"), ("the crunch of snow under our boots", "the crunch of sand under our slippers"), ("Kids built a sandcastle. We wore thick coats and slippers. Snow covered the yard", "Kids jumped in puddles. We wore raincoats and boots. Water covered the yard"), ("We wore thick coats and slippers", "We wore raincoats and boots"), ("We wore thick coats and mittens", "We wore raincoats and boots"), ("These clues describe winter", "These clues describe the rainy season"), ("Snow covered the yard", "Water covered the yard"),
    ("Snow on the Hill", "Rain on the Hill"), ("begin?Snow", "begin?Snow"), ("Snow blanketed the town", "Fog blanketed the town"), ("The snow cannot really", "The fog cannot really"), ("The snow sparkled", "The sea sparkled"), ("it will snow tomorrow", "it will rain tomorrow"), ("through three snowstorms", "through three rainstorms"), ("very cold → icy", "very cold → freezing"),
    ("The very cold wind froze our fingers", "The very cold wind numbed our fingers"), ("snowstorm", "rainstorm"), ("your heavy winter coat", "your heavy winter coat"), ("the snow was beautiful", "the rain was beautiful"), ("the snow fell softly", "the rain fell softly"), ("the snow fall", "the rain fall"), ("against the snow", "against the hill"), ("red, the snow made", "red, the hill made"),
    ("Hoping for snow on the weekend", "Hoping for sunshine on the weekend"), ("Hoping for snow", "Hoping for sunshine"), ("the snow stopped", "the rain stopped"), ("The snow stopped", "The rain stopped"), ("their parents shoveled the driveway", "their parents swept the yard"), ("Their parents shoveled the driveway", "Their parents swept the yard"),
    ("Silver snowflakes sift softly on the sill", "Silver seashells shine softly on the sand"), ("The snow falls softly on the town", "The rain falls softly on the town"), ("Every winter, Grandma Rosa made tamales", "Every Christmas, Grandma Rosa made suman"), ("tamales", "suman"), ("this winter", "this rainy season"), ("This winter", "This rainy season"), ("cough all winter", "cough all through the rainy season"),
    ("A blizzard is coming tonight", "A typhoon is coming tonight"), ("predicts a blizzard", "predicts a typhoon"), ("I won’t need a heavy coat", "I won’t need a raincoat"), ("People should wear helmets when skiing", "People should wear helmets when riding motorcycles"), ("Ski jackets come in bright colors", "Riding jackets come in bright colors"), ("Most ski patrol members wear helmets", "Most traffic police officers wear helmets"),
    ("Helmet use has cut ski injuries at many resorts", "Helmet use has cut head injuries in many towns"), ("Skiing began thousands of years ago in Scandinavia", "The first motorcycles were built in the 1880s"), ("Some mountains are taller than others", "Some roads are longer than others"), ("going skiing", "going camping"), ("snow was everywhere", "fog was everywhere"), ("had snow", "had fog"), ("covered with snow, too", "covered with fog, too"), ("covered with snow", "covered with fog"),
    ("During the long winter, the bears hibernated", "During the long drought, the farmers waited"), ("During the long winter", "During the long drought"), ("the bears hibernated", "the farmers waited"),
    ("in the fall", "in the dry season"), ("in the spring", "in May"),
    # American places, people, trees and animals
    ("Mount Rainier", "Mount Apo"), ("in the Philippines—is an active volcano", "in the Philippines—is a volcano"), ("in the Philippines, is an active volcano", "in the Philippines, is a volcano"),
    ("The Pagsanjan Falls, ____ is in Arizona, is very deep", "The Philippine Trench, ____ is in the Pacific, is very deep"), ("The Pagsanjan Falls, which is in Arizona, is very deep", "The Philippine Trench, which is in the Pacific, is very deep"),
    ("How did jazz develop in New Orleans", "How did the jeepney develop in the Philippines"), ("early jazz musicians often learned by ear in brass bands and churches", "early jeepney makers often learned by repairing army jeeps"), ("early jazz", "early jeepneys"), ("a music history book by a scholar, with interviews and recordings cited", "a history book by a scholar, with interviews and old photographs cited"),
    ("the Civil War", "the Philippine Revolution"), ("Civil War soldiers", "soldiers of the Philippine Revolution"), ("President Lincoln", "President Quezon"), ("Lincoln Middle School", "Quezon High School"), ("Abuela’s Clever Answer", "Lola’s Clever Answer"), ("In a mountain village in Mexico", "In a mountain village in Abra"), ("Abuela’s", "Lola’s"), ("Abuela's", "Lola's"), ("Abuela", "Lola"),
    ("Denver", "Davao"), ("Bear Creek", "Pulang Creek"), ("Maple School", "Molave School"), ("Maple Avenue", "Mabini Avenue"), ("Maple Street", "Mabini Street"), ("Oak Street", "Rizal Street"), ("Elm Drive", "Luna Drive"), ("Elm Street bridge", "Luna Street bridge"), ("Elm Street", "Luna Street"), ("main street named Elm", "main street named Rizal"),
    ("Oak trees", "Narra trees"), ("The old oak has", "The old acacia has"), ("an ancient oak", "an ancient balete"), ("the tall oak tree", "the tall mango tree"), ("The old oak tree", "The old mango tree"), ("sturdy oak", "sturdy narra"), ("sturdy, oak", "sturdy, narra"), ("tall oak", "tall narra"), ("oak : tree", "narra : tree"),
    ("My favorite tree is a maple", "My favorite tree is a narra"), ("A tree ____ leaves turn red is a maple", "A tree ____ leaves turn red in summer is a talisay"), ("A tree whose leaves turn red is a maple", "A tree whose leaves turn red in summer is a talisay"), ("maple", "talisay"), ("Maple trees turn red in the dry season", "Talisay trees turn red in the dry season"),
    ("from the Philippines to Mexico", "from Canada to Mexico"), ("flows into the Gulf of Mexico", "flows into the Babuyan Channel"), ("it runs ___ the two provinces", "it runs ___ the lake and the bay"), ("In Filipino usage, a collective noun", "In American and Philippine English, a collective noun"),
    ("How fast are glaciers in Mount Apo melting", "How much live coral is left at Tubbataha Reef"), ("data from PHIVOLCS", "yearly survey data from the reef’s park office"), ("to study glaciers", "to study its forests"), ("the scientists at the glaciers", "the scientists"), ("glaciers", "forests"), ("ran outside to see the snow", "ran outside to see the rainbow"), ("to see the snow", "to see the rainbow"),
    ("it snows", "it floods"), ("county fair", "town fiesta"), ("county population", "provincial population"), ("in the next county", "in the next province"), ("Our county", "Our province"), ("her mitten", "her slipper"), ("might be icy", "might be flooded"), ("a big snowstorm", "a big flood"),
    ("road was icy", "road was flooded"), ("loves the snow", "loves the beach"), ("feed the hive in winter", "feed the hive in the rainy season"), ("that feeds the hive in winter", "that feeds the hive in the rainy season"), ("hive in winter", "hive in the rainy season"), ("oak", "narra"),
    ("a raccoon", "a monkey"), ("A raccoon", "A monkey"), ("hungry raccoon", "hungry dog"), ("raccoon", "monkey"), ("bluebird", "bluebird"), ("squirrel will gather nuts", "squirrel will gather nuts"),
    ("Each fall, millions of monarchs", "Each year, millions of monarchs"), ("in the same forests every winter", "in the same forests every year"), ("A famous quarterback", "A famous boxer"), ("the football budget", "the basketball budget"), ("her love of baseball", "her love of basketball"), ("flew the first airplane. In 1927, Charles Lindbergh flew across the Atlantic Ocean alone", "flew the first airplane. In 1927, Charles Lindbergh flew across the Atlantic Ocean alone"),
    ("spring mean “the season after winter”", "spring mean “the season after winter”"),
    ("The statue holds a torch high in her right hand", "Its slopes rise in a nearly perfect cone"), ("It opened to visitors in 1886", "It rises about 2,460 meters above the sea"),
    ("a tornado when he plays", "a typhoon when he plays"), ("my brother is a tornado", "my brother is a typhoon"), ("My little brother is a tornado", "My little brother is a typhoon"), ("The tornado", "The storm"), ("three barns", "three houses"), ("like a wildfire", "like a grass fire"), ("to warn about wildfires", "to warn about grass fires"),
    ("beside the fireplace", "beside the window"), ("fireplace", "window"), ("by the fireplace", "by the door"), ("in the basement furnace", "in the kitchen"), ("The basement was badly flooded", "The first floor was badly flooded"), ("The flooded basement", "The flooded first floor"), ("into our basement", "into our house"), ("the car in the driveway", "the car in the garage"), ("driveway", "roadside"),
]


def exact(t, pairs):
    if len(pairs) < 3:
        for a, b in pairs: t = t.replace(a, b)
        return t
    m = dict(pairs); return re.sub("|".join(re.escape(a) for a in sorted(m, key=len, reverse=True)), lambda x: m[x.group(0)], t)


def conv(t, u):
    t = exact(t, EX.get(u, []))
    if u == "grade-4/relative-pronouns-and-adverbs": t = {"arizona": "pacific", "grand": "trench"}.get(t, t)
    if u == "grade-5/making-inferences": t = {"winter": "the rainy season", "fall": "the Christmas season", "spring": "the rice harvest", "summer": "the hot dry season"}.get(t, t)
    if u == "grade-2/compound-words": t = re.sub(r"\b(?:one small|a small) flake", "a small path", re.sub(r"snow((?:</?\w+>)* \+ (?:</?\w+>)*)flake", r"foot\1path", re.sub(r"snow((?:</?\w+>)* \+ (?:</?\w+>)*)man\b", r"fire\1fly", t)))
    if u in ("grade-3/capitalization", "grade-3/cause-and-effect"): t = {"froze": "sang" if "cap" in u else "calm", "Froze": "Sang", "lake": "sea", "skating": "swimming"}.get(t, t)
    if u == "grade-3/fables-folktales-and-central-message": t = exact(t, TROLL)
    for a, b in ALL:
        if a == b or (a == "in the fall" and "central-idea" in u) or (u == "grade-3/plural-nouns"): continue
        if a[0].isalnum() and a[-1].isalnum(): t = sub(t, a, b)
        else: t = t.replace(a, b)
    return t


SPARE = {"grade-2/fables-and-lessons": ["Ant built a very big nest under the tall tree.", "The rice in the field was yellow and ready."], "grade-3/literal-and-nonliteral-language": ["Nora washed her cold feet after the race."],
         "grade-7/allusions": ["The market was so loud that nobody could hear the bell."], "grade-7/phrases-and-clauses": ["under the old bridge near the river"]}


def nodup(e, u):
    for s in e["sets"]:
        for i in s["items"]:
            for n, c in enumerate(i["c"]):
                if n != i["a"] and c in i["c"][:n]: i["c"][n] = next((x for x in SPARE.get(u, []) if x not in i["c"]), c)


def main():
    n = 0; dry = "--dry" in sys.argv
    for p in sorted(glob.glob(ROOT + "/content/ph/english/*/*.json")):
        u = p.split("/ph/english/")[1][:-5]; raw = open(p, encoding="utf-8").read(); d = json.loads(raw)
        e = walk(d, lambda t: conv(t, u))
        nodup(e, u)
        if e == d: continue
        for s, s0 in zip(e["sets"], d["sets"]):
            for i, i0 in zip(s["items"], s0["items"]):
                if len(set(i["c"])) < len(set(i0["c"])): print("DUP", u, i["q"], i["c"])
                if dry and "-v" in sys.argv and i != i0: print(u, "|", re.sub("<[^>]+>", " ", i["q"]), i["c"], re.sub("<[^>]+>", " ", i["e"]))
        n += 1
        if dry: continue
        ind = 1 if raw.startswith("{\n \"") else (2 if raw.startswith("{\n  ") else None)
        out = json.dumps(e, ensure_ascii=False, indent=ind) if ind else json.dumps(e, ensure_ascii=False, separators=(",", ":") if '","' in raw[:300] else None)
        open(p, "w", encoding="utf-8").write(out + ("\n" if raw.endswith("\n") else ""))
    print("changed", n)


if __name__ == "__main__": main()
