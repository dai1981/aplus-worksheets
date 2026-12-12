# -*- coding: utf-8 -*-
"""Hand-made word data for 11+ verbal reasoning (British spelling, everyday words a 10-year-old meets)."""

# ------------------------------------------------------------ synonyms: words in a group mean nearly the same
SYN = [l.split() for l in """
big large huge enormous vast
small little tiny minute
happy glad cheerful joyful content
sad unhappy miserable gloomy sorrowful
angry cross furious annoyed irate
fast quick rapid swift speedy
slow sluggish leisurely
begin start commence
end finish conclude complete
brave bold courageous fearless daring
scared afraid frightened fearful terrified
clever bright intelligent smart wise
silly foolish daft ridiculous
quiet silent hushed
noisy loud rowdy deafening
cold chilly icy freezing frosty
hot warm boiling scorching
wet damp soggy moist soaked
dry parched arid
rich wealthy affluent prosperous
poor needy penniless
old ancient aged elderly
new fresh modern novel
easy simple effortless straightforward
hard difficult tough tricky
strong powerful sturdy mighty
weak feeble frail flimsy
pretty beautiful lovely attractive gorgeous
ugly hideous unsightly
tidy neat orderly
messy untidy cluttered scruffy
kind caring gentle thoughtful considerate
rude impolite cheeky insolent
polite courteous respectful
shout yell scream bellow
whisper murmur mutter
look gaze stare glance peer
walk stroll amble wander
run dash sprint race hurry
jump leap hop bound spring
eat consume devour munch
talk speak chat chatter converse
ask enquire question query
answer reply respond
help assist aid support
stop halt cease pause
keep retain hold
give donate grant offer
take seize grab snatch
build construct erect assemble
break smash shatter crack
mend repair fix restore
hide conceal cover
find discover locate detect
choose pick select opt
shut close seal
throw toss hurl fling chuck
pull drag haul tug
push shove press thrust
cut chop slice snip
shine gleam glow sparkle glitter
dirty filthy grubby grimy muddy
clean spotless pristine
calm peaceful tranquil serene still
odd strange peculiar unusual weird
famous renowned celebrated
true correct accurate right
false wrong incorrect untrue
mistake error blunder slip
idea notion thought concept
job task chore duty
trip journey voyage expedition
fight battle conflict clash
friend pal mate companion chum
shop store
hat cap bonnet
path track trail lane
road street avenue
gift present
rest relax unwind
tired weary exhausted sleepy
hungry starving ravenous peckish
full stuffed packed crammed
empty vacant bare hollow
shy timid bashful
proud honoured pleased
funny amusing comical hilarious humorous
boring dull tedious tiresome
exciting thrilling gripping
dark gloomy dim murky shadowy
bright brilliant dazzling vivid
thin slim slender skinny
wide broad
narrow thin slim
tall high lofty towering
short brief
sharp keen pointed
blunt dull
smooth sleek silky even
rough coarse bumpy uneven
soft gentle tender
loyal faithful devoted true
honest truthful sincere frank
lazy idle sluggish
busy occupied active
ready prepared set
safe secure protected
dangerous risky perilous hazardous unsafe
sure certain confident positive
lucky fortunate
sick ill unwell poorly
fat plump chubby stout
tasty delicious scrumptious yummy
smell odour scent aroma whiff
noise sound din racket
fear dread terror fright
anger rage fury
joy delight glee pleasure
grief sorrow sadness woe
shout cry call
cry weep sob wail
laugh giggle chuckle chortle
smile grin beam
shake tremble shiver quiver
hurry rush hasten
wait linger remain stay
leave depart go exit
arrive reach come
join connect link attach
part piece portion section bit
whole entire complete total
fair just reasonable
often frequently regularly
seldom rarely
always forever constantly
maybe perhaps possibly
almost nearly
shortly soon presently
quickly swiftly rapidly speedily
slowly gradually steadily
loudly noisily
huge gigantic colossal immense
tiny miniature minuscule
show display exhibit reveal
tell inform notify
need require want
like enjoy relish
love adore cherish treasure
hate loathe detest despise
fix attach fasten secure
rip tear
wreck ruin destroy spoil
grow increase expand swell
shrink decrease reduce lessen
win triumph succeed prevail
lose misplace mislay
sleep doze snooze nap
wake rouse stir
copy imitate mimic duplicate
mix blend combine stir
tired drowsy sleepy
fierce savage ferocious wild
tame gentle docile
""".strip().split("\n")]

# ------------------------------------------------------------ antonyms
ANT = [tuple(l.split()) for l in """
big small
large little
huge tiny
happy sad
fast slow
hot cold
warm cool
wet dry
rich poor
old young
old new
easy hard
easy difficult
strong weak
pretty ugly
tidy messy
neat untidy
kind cruel
polite rude
quiet loud
quiet noisy
open shut
open closed
push pull
give take
buy sell
lend borrow
win lose
begin end
start finish
first last
early late
up down
in out
over under
above below
inside outside
before after
top bottom
front back
left right
near far
high low
tall short
long short
wide narrow
thick thin
heavy light
dark light
full empty
clean dirty
smooth rough
soft hard
sharp blunt
sweet sour
true false
right wrong
safe dangerous
brave cowardly
clever foolish
wise foolish
friend enemy
love hate
laugh cry
smile frown
day night
sunrise sunset
summer winter
north south
east west
arrive depart
come go
enter exit
entrance exit
question answer
ask answer
accept refuse
agree disagree
allow forbid
remember forget
always never
often seldom
all none
many few
more less
most least
maximum minimum
alive dead
asleep awake
awake asleep
present absent
include exclude
increase decrease
expand contract
raise lower
rise fall
float sink
appear vanish
appear disappear
reveal hide
find lose
build destroy
create destroy
mend break
attack defend
victory defeat
success failure
generous mean
honest dishonest
loyal disloyal
proud ashamed
calm agitated
cheap expensive
public private
ancient modern
rare common
plural singular
ordinary special
simple complex
noisy silent
humble arrogant
shallow deep
tight loose
fresh stale
wild tame
fierce gentle
lazy hardworking
busy idle
hero villain
host guest
teacher pupil
master servant
ally enemy
import export
inner outer
upper lower
major minor
interior exterior
maximum minimum
forward backward
together apart
whole part
solid liquid
fact fiction
better worse
best worst
sense nonsense
visible invisible
possible impossible
patient impatient
polite impolite
kind unkind
tidy untidy
fair unfair
lucky unlucky
like dislike
obey disobey
pack unpack
lock unlock
dress undress
fold unfold
tie untie
cover uncover
appear disappear
connect disconnect
encourage discourage
include exclude
admit deny
praise criticise
save spend
borrow lend
gather scatter
sink float
freeze melt
dull bright
blunt sharp
ascend descend
""".strip().split("\n")]

# ------------------------------------------------------------ groups for odd-two-out (no word in two groups)
CAT = {l.split(":")[0].strip(): l.split(":")[1].split() for l in """
fruits: apple banana cherry grape lemon mango orange peach pear plum melon kiwi
vegetables: carrot onion potato cabbage pea bean leek turnip parsnip lettuce sprout cucumber
colours: red blue green yellow purple orange pink brown black white grey violet
birds: robin sparrow eagle owl crow swan duck pigeon parrot heron thrush wren
fish: cod trout salmon herring shark tuna haddock plaice carp pike mackerel sardine
insects: ant bee wasp beetle fly moth butterfly ladybird grasshopper cricket earwig gnat
farm animals: cow sheep pig goat horse hen donkey llama
wild animals: lion tiger elephant giraffe zebra bear wolf fox leopard rhino hippo
trees: oak ash elm beech birch willow pine yew sycamore maple holly chestnut
flowers: rose daisy tulip lily daffodil poppy pansy bluebell iris orchid snowdrop violet
weather: rain snow hail sleet fog mist wind storm thunder drizzle frost breeze
furniture: chair table sofa bed desk wardrobe shelf stool bench dresser cupboard couch
clothes: shirt skirt jumper coat dress scarf jacket blouse trousers vest cardigan
footwear: boot shoe sandal slipper trainer clog wellington
tools: hammer saw drill spanner chisel screwdriver pliers file wrench axe
instruments: piano violin guitar flute drum trumpet cello harp oboe recorder clarinet tuba
vehicles: car bus lorry van tram train bicycle scooter taxi coach tractor motorbike
boats: yacht canoe ferry raft dinghy barge kayak liner tanker submarine
buildings: house castle church tower palace cottage bungalow factory school hospital library
rooms: kitchen bedroom bathroom lounge hall attic cellar study pantry landing
body parts: arm leg hand foot knee elbow shoulder wrist ankle finger thumb toe
face parts: eye nose mouth ear chin cheek lip eyebrow forehead
metals: iron gold silver copper tin lead zinc steel bronze brass aluminium platinum
gems: ruby emerald diamond sapphire pearl opal topaz amber jade
shapes: circle square triangle oval rectangle hexagon pentagon octagon diamond star
months: january february march april may june july august september october november december
days: monday tuesday wednesday thursday friday saturday sunday
seasons: spring summer autumn winter
planets: mercury venus earth mars jupiter saturn uranus neptune
countries: france spain italy germany greece china japan india egypt kenya brazil canada
capitals: paris madrid rome berlin athens london dublin oslo cairo tokyo vienna lisbon
sports: football tennis cricket rugby hockey netball golf swimming rowing cycling boxing judo
drinks: tea coffee milk juice water cocoa lemonade smoothie
meals: breakfast lunch dinner supper brunch tea
baked foods: bread cake scone muffin biscuit pie tart bun loaf crumpet
dairy: milk cheese butter yoghurt cream custard
water: river lake sea ocean pond stream brook canal puddle pool
land: hill mountain valley cliff plain desert forest meadow field moor
containers: box bag jar tin bottle basket crate bucket bowl jug sack barrel
kitchen items: kettle toaster spoon fork knife ladle whisk spatula grater colander
stationery: pen pencil ruler rubber sharpener crayon stapler notebook glue
jobs: teacher doctor nurse farmer baker builder pilot plumber dentist vet chef author
family: mother father brother sister aunt uncle cousin niece nephew grandmother
reptiles: snake lizard crocodile tortoise turtle alligator gecko iguana
pets: dog cat hamster rabbit goldfish budgie guinea-pig
numbers: one two three four five six seven eight nine ten eleven twelve
""".strip().split("\n")}

# ------------------------------------------------------------ analogies: relation -> pairs (a : b)
REL = {
    "young": ("a young", [("cat", "kitten"), ("dog", "puppy"), ("cow", "calf"), ("sheep", "lamb"), ("horse", "foal"), ("pig", "piglet"),
                          ("goat", "kid"), ("duck", "duckling"), ("goose", "gosling"), ("swan", "cygnet"), ("frog", "tadpole"), ("bear", "cub"),
                          ("lion", "cub"), ("hen", "chick"), ("kangaroo", "joey"), ("owl", "owlet"), ("deer", "fawn"), ("eagle", "eaglet"),
                          ("butterfly", "caterpillar"), ("elephant", "calf"), ("whale", "calf"), ("fox", "cub"), ("seal", "pup"), ("hare", "leveret")]),
    "home": ("lives in a", [("bee", "hive"), ("bird", "nest"), ("dog", "kennel"), ("horse", "stable"), ("pig", "sty"), ("rabbit", "warren"),
                            ("fox", "den"), ("badger", "sett"), ("spider", "web"), ("cow", "byre"), ("hen", "coop"), ("eagle", "eyrie"),
                            ("beaver", "lodge"), ("otter", "holt"), ("squirrel", "drey"), ("monk", "monastery"), ("king", "palace"),
                            ("nun", "convent"), ("lion", "den"), ("pigeon", "loft"), ("fish", "aquarium"), ("ant", "colony")]),
    "sound": ("makes the sound", [("dog", "bark"), ("cat", "miaow"), ("cow", "moo"), ("pig", "grunt"), ("sheep", "bleat"), ("horse", "neigh"),
                                  ("lion", "roar"), ("duck", "quack"), ("owl", "hoot"), ("snake", "hiss"), ("bee", "buzz"), ("donkey", "bray"),
                                  ("mouse", "squeak"), ("frog", "croak"), ("wolf", "howl"), ("hen", "cluck"), ("crow", "caw"), ("turkey", "gobble"),
                                  ("dove", "coo"), ("elephant", "trumpet")]),
    "group": ("a group is a", [("fish", "shoal"), ("sheep", "flock"), ("cows", "herd"), ("wolves", "pack"), ("bees", "swarm"), ("lions", "pride"),
                               ("geese", "gaggle"), ("puppies", "litter"), ("ships", "fleet"), ("stars", "galaxy"), ("singers", "choir"),
                               ("soldiers", "army"), ("trees", "forest"), ("islands", "archipelago"), ("crows", "murder"),
                               ("whales", "pod"), ("players", "team"), ("grapes", "bunch"), ("cards", "deck"), ("keys", "bunch")]),
    "worker": ("works with a", [("artist", "brush"), ("carpenter", "saw"), ("doctor", "stethoscope"), ("farmer", "tractor"), ("pilot", "aeroplane"),
                                ("gardener", "spade"), ("painter", "brush"), ("tailor", "needle"), ("writer", "pen"), ("chef", "oven"),
                                ("fisherman", "net"), ("photographer", "camera"), ("plumber", "spanner"), ("barber", "scissors"),
                                ("astronomer", "telescope"), ("scientist", "microscope"), ("knight", "sword"), ("archer", "bow"),
                                ("drummer", "drumstick"), ("sailor", "oar")]),
    "place": ("works in a", [("teacher", "school"), ("doctor", "surgery"), ("nurse", "hospital"), ("chef", "kitchen"), ("baker", "bakery"),
                             ("farmer", "farm"), ("pilot", "cockpit"), ("librarian", "library"), ("judge", "court"), ("actor", "theatre"),
                             ("vicar", "church"), ("miner", "mine"), ("butcher", "butchers"), ("scientist", "laboratory"), ("sailor", "ship"),
                             ("waiter", "restaurant"), ("astronaut", "spacecraft"), ("monk", "monastery"), ("clown", "circus"), ("cashier", "bank")]),
    "part": ("is part of a", [("petal", "flower"), ("page", "book"), ("wheel", "car"), ("leaf", "tree"), ("key", "keyboard"), ("finger", "hand"),
                              ("toe", "foot"), ("room", "house"), ("chapter", "book"), ("wing", "bird"), ("fin", "fish"), ("branch", "tree"),
                              ("blade", "knife"), ("lens", "camera"), ("yolk", "egg"), ("string", "violin"), ("sail", "yacht"), ("brick", "wall"),
                              ("verse", "poem"), ("player", "team"), ("tooth", "comb"), ("hand", "clock"), ("lid", "jar"), ("pedal", "bicycle")]),
    "female": ("the female is a", [("king", "queen"), ("prince", "princess"), ("father", "mother"), ("brother", "sister"), ("uncle", "aunt"),
                                   ("nephew", "niece"), ("husband", "wife"), ("son", "daughter"), ("boy", "girl"), ("man", "woman"),
                                   ("lord", "lady"), ("duke", "duchess"), ("emperor", "empress"), ("actor", "actress"), ("waiter", "waitress"),
                                   ("bull", "cow"), ("stallion", "mare"), ("ram", "ewe"), ("cockerel", "hen"), ("drake", "duck"),
                                   ("gander", "goose"), ("stag", "doe"), ("fox", "vixen"), ("grandfather", "grandmother")]),
    "past": ("the past of", [("run", "ran"), ("swim", "swam"), ("sing", "sang"), ("drink", "drank"), ("eat", "ate"), ("go", "went"),
                             ("see", "saw"), ("write", "wrote"), ("ride", "rode"), ("drive", "drove"), ("fly", "flew"), ("throw", "threw"),
                             ("grow", "grew"), ("know", "knew"), ("draw", "drew"), ("take", "took"), ("shake", "shook"), ("speak", "spoke"),
                             ("break", "broke"), ("freeze", "froze"), ("give", "gave"), ("bite", "bit"), ("hide", "hid"), ("sleep", "slept"),
                             ("keep", "kept"), ("sweep", "swept"), ("teach", "taught"), ("catch", "caught"), ("buy", "bought"),
                             ("think", "thought"), ("bring", "brought"), ("fight", "fought"), ("sit", "sat"), ("stand", "stood"),
                             ("tell", "told"), ("sell", "sold"), ("feel", "felt"), ("find", "found"), ("wear", "wore"), ("tear", "tore")]),
    "plural": ("the plural of", [("mouse", "mice"), ("goose", "geese"), ("foot", "feet"), ("tooth", "teeth"), ("man", "men"),
                                 ("woman", "women"), ("child", "children"), ("ox", "oxen"), ("knife", "knives"), ("leaf", "leaves"),
                                 ("wolf", "wolves"), ("half", "halves"), ("loaf", "loaves"), ("shelf", "shelves"), ("calf", "calves"),
                                 ("thief", "thieves"), ("person", "people"), ("cactus", "cacti"), ("fungus", "fungi"), ("potato", "potatoes"),
                                 ("hero", "heroes"), ("tomato", "tomatoes"), ("baby", "babies"), ("lady", "ladies"), ("city", "cities")]),
    "more": ("comparative", [("good", "better"), ("bad", "worse"), ("big", "bigger"), ("small", "smaller"), ("happy", "happier"),
                             ("far", "further"), ("little", "less"), ("many", "more"), ("hot", "hotter"), ("thin", "thinner"),
                             ("easy", "easier"), ("busy", "busier"), ("wet", "wetter"), ("sad", "sadder"), ("tall", "taller"),
                             ("cold", "colder"), ("funny", "funnier"), ("heavy", "heavier"), ("early", "earlier"), ("fat", "fatter")]),
    "language": ("speaks", [("France", "French"), ("Spain", "Spanish"), ("Italy", "Italian"), ("Germany", "German"), ("Greece", "Greek"),
                            ("Portugal", "Portuguese"), ("China", "Chinese"), ("Japan", "Japanese"), ("Russia", "Russian"),
                            ("Poland", "Polish"), ("Wales", "Welsh"), ("Holland", "Dutch"), ("Sweden", "Swedish"), ("Denmark", "Danish"),
                            ("Norway", "Norwegian"), ("Finland", "Finnish"), ("Turkey", "Turkish"), ("Brazil", "Portuguese")]),
    "material": ("is made of", [("window", "glass"), ("candle", "wax"), ("jumper", "wool"), ("book", "paper"), ("tyre", "rubber"),
                                ("sock", "cotton"), ("coin", "metal"), ("table", "wood"), ("brick", "clay"), ("bottle", "glass"),
                                ("scarf", "silk"), ("shoe", "leather"), ("ice", "water"), ("bread", "flour"), ("cheese", "milk"),
                                ("jam", "fruit"), ("butter", "cream"), ("box", "cardboard"), ("statue", "marble"), ("ring", "gold")]),
    "opposite": ("is the opposite of", None),   # filled from ANT
    "same": ("means the same as", None),        # filled from SYN
}
REL_TEXT = {"young": "young animal", "home": "home", "sound": "sound", "group": "group", "worker": "tool", "place": "workplace",
            "part": "part and whole", "female": "male and female", "past": "past tense", "plural": "plural", "more": "comparative",
            "language": "country and language", "material": "material", "opposite": "opposite", "same": "same meaning"}

# ------------------------------------------------------------ compound words (first + second)
COMP = [tuple(l.split("+")) for l in """
sun+flower rain+bow snow+man foot+ball butter+fly cup+board tooth+brush bed+room bath+room hand+bag
air+port book+case fire+man fire+work fire+place head+line hair+cut sand+castle sea+side star+fish
sun+shine sun+set sun+rise moon+light day+light lady+bird horse+shoe pan+cake cup+cake rain+coat
snow+flake snow+ball arm+chair back+pack bed+time black+bird blue+bell blue+berry break+fast bull+dog
car+pet class+room cow+boy door+bell door+step down+stairs drum+stick ear+ring egg+shell eye+brow
farm+yard fish+bowl foot+path foot+print gold+fish grand+mother grass+hopper green+house hand+shake head+ache
home+work honey+bee horse+back ice+berg jelly+fish key+board key+hole land+mark lip+stick life+boat
light+house match+box milk+shake moon+beam note+book over+coat pass+port pea+nut pig+let play+ground
pop+corn post+man rain+drop rattle+snake road+side sail+boat scare+crow sea+shell sheep+dog ship+wreck
shoe+lace  sky+line snow+drop some+thing space+ship spot+light suit+case sun+burn sun+glasses
super+market sweet+heart table+cloth tea+pot team+mate thumb+nail tooth+paste up+stairs wall+paper
water+fall water+melon week+end wheel+chair wind+mill wind+screen wood+pecker work+shop wrist+watch
bird+cage boat+house book+mark book+worm camp+fire candle+stick cart+wheel chop+stick clock+work cross+word
cup+cake dish+cloth dragon+fly drift+wood  earth+quake fair+ground fire+fly flag+pole 
foot+step fruit+cake gate+way grape+fruit hair+brush hand+writing head+teacher hedge+hog hill+side honey+comb
horse+fly house+boat ink+well jig+saw  lamp+post lap+top  life+time lime+stone 
mean+while net+ball news+paper night+fall nut+shell out+side over+board  pay+day pine+apple
play+time pond+weed pot+hole proof+read rail+way rose+bud sand+paper saw+dust sea+weed shell+fish
ship+yard shop+keeper short+bread sky+lark skate+board snow+board soft+ware sports+man star+light
straw+berry sun+beam table+spoon tad+pole  thunder+storm tip+toe tooth+pick 
under+ground up+hill  wash+basin water+proof wild+life with+out wood+land 
any+one every+where no+body some+where out+door in+side bed+side hand+rail base+ball net+work
""".split()]
COMP = [c for c in COMP if len(c) == 2]
