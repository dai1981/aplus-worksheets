# -*- coding: utf-8 -*-
"""Australian citizenship test practice, part 1: Australia and its people (drv.py au-cit australia-and-its-people)."""
import drv
import uk_life_c as C
from sci_common import item


def U(*a, **k):
    return drv.U("au-cit", *a, **k)


def grp(d, w1=10, w2=6):
    return [(w1, C.one_of(d)), (w2, C.odd_out(d))]


def px(rows):
    return [(a, b, "x") for a, b in rows]


def own_events(ev, gap=8):
    return [(10, C.first_of(ev, gap)), (12, C.when(ev)), (12, C.between(ev)), (8, C.order3(ev, gap))]


# ================================================================ 1. the first Australians and early history
EARLY_EV = [
    (1606, "the Dutch explorer Willem Janszoon reached the coast of Cape York"), (1642, "Abel Tasman reached Tasmania"),
    (1770, "Captain James Cook mapped the east coast of Australia and claimed it for Britain"), (1788, "the First Fleet arrived at Sydney Cove"),
    (1803, "the first British settlement in Tasmania was founded"), (1813, "explorers first crossed the Blue Mountains"),
    (1825, "Van Diemen’s Land became a separate colony"), (1829, "the Swan River Colony was founded in Western Australia"),
    (1836, "the colony of South Australia was founded"), (1851, "gold was discovered in New South Wales and Victoria"),
    (1854, "miners at the Eureka Stockade rebelled against licence fees"), (1856, "Van Diemen’s Land was renamed Tasmania"),
    (1859, "Queensland became a separate colony"), (1868, "the last convict ship arrived in Australia"),
    (1835, "Melbourne was founded"), (1803, "Matthew Flinders completed the first voyage around Australia"),
]
EARLY_PP = [
    ("Captain James Cook", "mapped the east coast of Australia in 1770 and claimed it for Britain", "explorer"),
    ("Captain Arthur Phillip", "commanded the First Fleet and was the first Governor of New South Wales", "leader"),
    ("Matthew Flinders", "sailed around Australia and helped make the name ‘Australia’ popular", "explorer"),
    ("Abel Tasman", "was the Dutch explorer who reached Tasmania in 1642", "explorer"),
    ("Willem Janszoon", "was the first known European to land on the Australian coast, in 1606", "explorer"),
    ("Lachlan Macquarie", "was a governor of New South Wales who built roads, towns and public buildings", "leader"),
    ("Peter Lalor", "led the miners at the Eureka Stockade", "leader"),
    ("Bennelong", "was a Wangal man who acted as a go-between with the early British colony", "first"),
    ("Pemulwuy", "was a Bidjigal man who led resistance to the British settlement in Sydney", "first"),
    ("Truganini", "was a Nuennone woman of Tasmania who lived through the early years of colonisation", "first"),
    ("Burke and Wills", "led an expedition that crossed Australia from south to north in 1861", "explorer"),
    ("John Batman", "made an agreement with Aboriginal people near the site of Melbourne in 1835", "leader"),
]
EARLY_QA = [
    ("Who were the first people to live in Australia?", "Aboriginal and Torres Strait Islander peoples", ["British convicts", "Dutch sailors", "Chinese miners"],
     "They have lived in Australia for more than 60,000 years."),
    ("How long have Aboriginal and Torres Strait Islander peoples lived in Australia?", "For more than 60,000 years", ["For about 2,000 years", "For about 500 years",
     "Since 1788"], "They have the oldest continuing cultures in the world."),
    ("What is special about the cultures of Aboriginal and Torres Strait Islander peoples?", "They are the oldest continuing cultures in the world", ["They began in 1788",
     "They came from Europe", "They have only one language"], "There were hundreds of different groups with their own languages and territories."),
    ("Where are the Torres Strait Islands?", "Between the tip of Queensland and Papua New Guinea", ["South of Tasmania", "Off the coast of Perth", "Near Adelaide"],
     "Torres Strait Islander peoples have their own distinct cultures."),
    ("When did the First Fleet arrive at Sydney Cove?", "On 26 January 1788", ["On 1 January 1901", "On 25 April 1915", "On 26 January 1770"],
     "This date is now celebrated as Australia Day."),
    ("Who were most of the people on the First Fleet?", "Convicts, soldiers and officials from Britain", ["Gold miners from China", "Farmers from Germany",
     "Settlers from America"], "About 160,000 convicts were transported to Australia."),
    ("Who commanded the First Fleet?", "Captain Arthur Phillip", ["Captain James Cook", "Matthew Flinders", "Abel Tasman"], "He became the first Governor of New South Wales."),
    ("Who mapped the east coast of Australia in 1770?", "Captain James Cook", ["Captain Arthur Phillip", "Abel Tasman", "Matthew Flinders"],
     "He claimed the east coast for Britain."),
    ("What brought many new settlers to Australia in the 1850s?", "The discovery of gold", ["The end of convict transport", "Federation", "The First World War"],
     "Gold was found in New South Wales and Victoria in 1851."),
    ("What happened at the Eureka Stockade in 1854?", "Gold miners rebelled against licence fees and the government", ["The First Fleet landed",
     "Australia became a federation", "Canberra was founded"], "It is seen as an important event for democracy in Australia."),
    ("What was Van Diemen’s Land?", "The early name of Tasmania", ["The early name of Victoria", "The early name of Western Australia", "A part of Sydney"],
     "It was renamed Tasmania in 1856."),
    ("How many Aboriginal languages were spoken at the time of European settlement?", "More than 250", ["Only one", "About 10", "About 20"],
     "Many are still spoken today."),
    ("What is ‘the Dreaming’?", "Stories, beliefs and laws that explain the creation of the land and its people", ["A school subject", "A national holiday",
     "A gold rush town"], "It is central to Aboriginal spirituality."),
    ("Where was the first British colony in Australia?", "New South Wales", ["Victoria", "Western Australia", "South Australia"],
     "It began at Sydney Cove in 1788."),
    ("When did the transport of convicts to Australia end?", "In 1868", ["In 1788", "In 1901", "In 1945"], "The last convict ship arrived in Western Australia."),
    ("Which colony was founded by free settlers, not convicts?", "South Australia", ["New South Wales", "Van Diemen’s Land", "Moreton Bay (Queensland)"],
     "It was founded in 1836."),
]
EARLY_TF = [
    "Aboriginal and Torres Strait Islander peoples have lived in Australia for more than [60,000|2,000|600|200] years",
    "the First Fleet arrived at [Sydney Cove|Port Phillip|Botany Bay only|Hobart] in 1788",
    "the First Fleet arrived on [26 January 1788|1 January 1901|25 April 1915|26 January 1770]",
    "Captain James Cook mapped the east coast in [1770|1788|1642|1901]",
    "the first Governor of New South Wales was [Captain Arthur Phillip|Captain James Cook|Matthew Flinders|Lachlan Macquarie]",
    "gold was discovered in New South Wales and Victoria in [1851|1788|1901|1915]",
    "the Eureka Stockade rebellion took place in [1854|1788|1901|1915]",
    "Van Diemen’s Land was renamed [Tasmania|Victoria|Queensland|Western Australia]",
    "the last convict ship arrived in [1868|1788|1901|1851]",
    "South Australia was founded in [1836|1788|1901|1851] by free settlers",
    "the Torres Strait Islands lie between Queensland and [Papua New Guinea|New Zealand|Indonesia|Tasmania]",
    "Abel Tasman was an explorer from [the Netherlands|Britain|France|Spain]",
    ("Aboriginal and Torres Strait Islander cultures are the oldest continuing cultures in the world.", "Aboriginal cultures began after the arrival of the First Fleet."),
    ("There were hundreds of Aboriginal groups, each with its own language and territory.", "All Aboriginal people spoke one language before 1788."),
    ("Many British convicts were transported to Australia.", "No convicts were ever sent to Australia."),
    ("The gold rushes of the 1850s brought many new migrants to Australia.", "The gold rushes stopped all migration to Australia."),
    ("Australia Day marks the arrival of the First Fleet in 1788.", "Australia Day marks the end of the Second World War."),
]

# ================================================================ 2. Federation and modern Australia
MOD_EV = [
    (1901, "the six colonies federated to form the Commonwealth of Australia"), (1902, "women won the right to vote in federal elections"),
    (1913, "the city of Canberra was named"), (1915, "Australian and New Zealand troops landed at Gallipoli"),
    (1927, "the federal Parliament moved to Canberra"), (1939, "Australia entered the Second World War"), (1942, "Darwin was bombed by Japanese aircraft"),
    (1945, "a large post-war migration program began"), (1949, "Australian citizenship was created"), (1962, "all Aboriginal and Torres Strait Islander people won the right to vote in federal elections"),
    (1967, "a referendum allowed Aboriginal people to be counted in the census"), (1973, "the last parts of the White Australia policy were removed"),
    (1984, "‘Advance Australia Fair’ became the national anthem"), (1988, "the new Parliament House opened in Canberra"),
    (1992, "the High Court’s Mabo decision recognised native title"), (2000, "Sydney hosted the Olympic Games"),
    (2008, "the Prime Minister apologised to the Stolen Generations"), (1956, "Melbourne hosted the Olympic Games"), (1916, "the First World War continued on the Western Front"),
]
MOD_EV = [e for e in MOD_EV if e[0] != 1916]
MOD_PP = [
    ("Sir Edmund Barton", "was Australia’s first Prime Minister", "pm"),
    ("Sir Henry Parkes", "is called the ‘Father of Federation’", "pm"),
    ("Edith Cowan", "was the first woman elected to an Australian parliament", "women"),
    ("Dame Enid Lyons", "was the first woman elected to the House of Representatives", "women"),
    ("Dame Dorothy Tangney", "was the first woman elected to the Senate", "women"),
    ("Eddie Mabo", "was a Torres Strait Islander whose court case led to the recognition of native title", "rights"),
    ("Neville Bonner", "was the first Aboriginal person elected to the federal Parliament", "rights"),
    ("Sir Douglas Mawson", "was a famous explorer of Antarctica", "achiever"),
    ("Sir Howard Florey", "helped to develop penicillin as a medicine", "achiever"),
    ("Professor Fiona Wood", "developed spray-on skin for burns", "achiever"),
    ("Professor Fred Hollows", "brought cheap eye surgery to millions of people", "achiever"),
    ("Dawn Fraser", "won the same Olympic swimming event at three Olympic Games", "sport"),
    ("Cathy Freeman", "won the 400-metre race at the Sydney Olympic Games in 2000", "sport"),
    ("Sir Donald Bradman", "is famous as the greatest cricket batsman", "sport"),
    ("John Simpson Kirkpatrick", "carried wounded soldiers on his donkey at Gallipoli", "war"),
    ("Sir John Monash", "was a great Australian general in the First World War", "war"),
]
MOD_QA = [
    ("When did Australia become a nation?", "On 1 January 1901, at Federation", ["On 26 January 1788", "On 25 April 1915", "On 1 January 1949"],
     "The six colonies united to form the Commonwealth of Australia."),
    ("What was formed on 1 January 1901?", "The Commonwealth of Australia", ["The first colony", "The Australian Defence Force", "The High Court"],
     "Federation joined the six colonies into one country."),
    ("Who was Australia’s first Prime Minister?", "Sir Edmund Barton", ["Sir Henry Parkes", "John Curtin", "Sir Robert Menzies"], "He became Prime Minister in 1901."),
    ("What happened at Gallipoli in 1915?", "Australian and New Zealand troops landed and fought in the First World War", ["Australia became a federation",
     "The First Fleet arrived", "Canberra was founded"], "The landing on 25 April is remembered on Anzac Day."),
    ("What does ANZAC stand for?", "Australian and New Zealand Army Corps", ["Australian National Zone Air Command", "Anglo-New Zealand Armed Corps",
     "Australian Navy and Zealand Army Command"], "The Anzac spirit stands for courage, mateship and sacrifice."),
    ("Which Australian city was bombed in 1942?", "Darwin", ["Sydney", "Hobart", "Adelaide"], "It was attacked by Japanese aircraft during the Second World War."),
    ("What happened after the Second World War?", "Many migrants came to Australia, first from Europe and later from all over the world", ["Australia stopped all migration",
     "Australia became a republic", "Australia left the Commonwealth"], "More than 7 million people have migrated to Australia since 1945."),
    ("When was Australian citizenship created?", "In 1949", ["In 1901", "In 1788", "In 1967"], "Before 1949, Australians were British subjects."),
    ("What did the 1967 referendum do?", "It allowed Aboriginal people to be counted in the census and the Commonwealth to make laws for them", ["It created Federation",
     "It made voting compulsory", "It moved Parliament to Canberra"], "More than 90% of voters said yes."),
    ("What was the Mabo decision of 1992?", "A High Court decision that recognised native title", ["A law that made Canberra the capital", "A decision about compulsory voting",
     "The decision to hold the Olympic Games"], "It rejected the idea that the land belonged to no one (terra nullius)."),
    ("Who are the Stolen Generations?", "Aboriginal and Torres Strait Islander children who were removed from their families", ["The first convicts",
     "Soldiers who died at Gallipoli", "Gold miners at Eureka"], "In 2008 the Prime Minister apologised to them on behalf of the Parliament."),
    ("When did the national apology to the Stolen Generations take place?", "In 2008", ["In 1967", "In 1901", "In 1992"], "It was made in the federal Parliament."),
    ("When did women gain the right to vote in federal elections?", "In 1902", ["In 1945", "In 1967", "In 1788"], "Australia was one of the first countries in the world to do this."),
    ("When did the federal Parliament move to Canberra?", "In 1927", ["In 1901", "In 1945", "In 1988"], "Before that it met in Melbourne."),
    ("When did ‘Advance Australia Fair’ become the national anthem?", "In 1984", ["In 1901", "In 1945", "In 2000"], "It replaced ‘God Save the Queen’ as the national anthem."),
    ("Which Australian helped develop penicillin as a medicine?", "Sir Howard Florey", ["Professor Fiona Wood", "Professor Fred Hollows", "Sir Douglas Mawson"],
     "He shared the Nobel Prize for Medicine in 1945."),
]
MOD_TF = [
    "Federation took place on [1 January 1901|26 January 1788|25 April 1915|1 January 1949]",
    "Australia’s first Prime Minister was [Sir Edmund Barton|Sir Henry Parkes|John Curtin|Sir Robert Menzies]",
    "the Anzacs landed at Gallipoli in [1915|1901|1942|1788]",
    "Darwin was bombed in [1942|1915|1901|1967]",
    "Australian citizenship was created in [1949|1901|1967|1788]",
    "women won the vote in federal elections in [1902|1945|1967|1984]",
    "the federal Parliament moved to Canberra in [1927|1901|1913|1988]",
    "the referendum that counted Aboriginal people in the census was held in [1967|1901|1949|1992]",
    "the Mabo decision recognised [native title|compulsory voting|Federation|the national anthem]",
    "the national apology to the Stolen Generations was made in [2008|1967|1992|1988]",
    "‘Advance Australia Fair’ became the national anthem in [1984|1901|1945|2000]",
    "Sydney hosted the Olympic Games in [2000|1956|1988|2008]",
    "Melbourne hosted the Olympic Games in [1956|2000|1988|1932]",
    "since 1945 more than [7 million|7,000|70,000|700] people have migrated to Australia",
    ("Before 1949, Australians were British subjects.", "Australian citizenship has existed since 1788."),
    ("More than 100,000 Australians have died in wars and peacekeeping operations.", "No Australians have ever died in a war."),
    ("Australia was one of the first countries where women could vote.", "Australian women could not vote until 1984."),
    ("The White Australia policy was ended, and migrants now come from all over the world.", "Australia still limits migration to people from Britain only."),
]

# ================================================================ 3. states, territories and geography
CAPS = [
    ("New South Wales", "Sydney"), ("Victoria", "Melbourne"), ("Queensland", "Brisbane"), ("Western Australia", "Perth"), ("South Australia", "Adelaide"),
    ("Tasmania", "Hobart"), ("the Australian Capital Territory", "Canberra"), ("the Northern Territory", "Darwin"),
]
G_CITY = {
    "a city or town in New South Wales": ["Sydney", "Newcastle", "Wollongong", "Albury", "Dubbo", "Wagga Wagga"],
    "a city or town in Victoria": ["Melbourne", "Geelong", "Ballarat", "Bendigo", "Shepparton", "Warrnambool"],
    "a city or town in Queensland": ["Brisbane", "Gold Coast", "Cairns", "Townsville", "Toowoomba", "Rockhampton"],
    "a city or town in Western Australia": ["Perth", "Fremantle", "Bunbury", "Broome", "Kalgoorlie", "Geraldton"],
    "a city or town in South Australia": ["Adelaide", "Mount Gambier", "Whyalla", "Port Augusta", "Port Lincoln"],
    "a city or town in Tasmania": ["Hobart", "Launceston", "Devonport", "Burnie"],
    "a city or town in the Northern Territory": ["Darwin", "Alice Springs", "Katherine", "Tennant Creek"],
}
G_LAND = {
    "a famous natural place in Australia": ["the Great Barrier Reef", "Uluru", "the Twelve Apostles", "Kakadu National Park", "the Blue Mountains", "the Daintree Rainforest"],
    "a large Australian river or lake": ["the Murray River", "the Darling River", "Lake Eyre (Kati Thanda)", "the Murrumbidgee River"],
    "an ocean or sea around Australia": ["the Pacific Ocean", "the Indian Ocean", "the Southern Ocean", "the Coral Sea", "the Tasman Sea", "the Timor Sea"],
}
PLACE = [
    ("Uluru", "the Northern Territory"), ("the Great Barrier Reef", "Queensland"), ("the Twelve Apostles", "Victoria"), ("Kakadu National Park", "the Northern Territory"),
    ("the Sydney Opera House", "New South Wales"), ("the Blue Mountains", "New South Wales"), ("Cradle Mountain", "Tasmania"), ("the Daintree Rainforest", "Queensland"),
    ("Parliament House", "the Australian Capital Territory"), ("the Barossa Valley", "South Australia"), ("Kangaroo Island", "South Australia"),
    ("the Pinnacles", "Western Australia"), ("Rottnest Island", "Western Australia"), ("Port Arthur", "Tasmania"), ("Phillip Island", "Victoria"),
    ("Fraser Island (K’gari)", "Queensland"), ("Mount Kosciuszko", "New South Wales"),
]
STATE = [
    ("New South Wales", "was the first British colony and has the most people of any state"),
    ("Victoria", "is the smallest state on the mainland and has Melbourne, the second-largest city"),
    ("Queensland", "has the Great Barrier Reef and its capital is Brisbane"),
    ("Western Australia", "is the largest state and its capital is Perth"),
    ("South Australia", "was settled by free settlers and is known for its wine regions"),
    ("Tasmania", "is an island state and its capital is Hobart"),
    ("the Australian Capital Territory", "is home to the national capital, Canberra"),
    ("the Northern Territory", "has Uluru and Kakadu, and its capital is Darwin"),
]
GEO_QA = [
    ("What is the capital of Australia?", "Canberra", ["Sydney", "Melbourne", "Brisbane"], "Canberra is in the Australian Capital Territory."),
    ("How many states does Australia have?", "Six", ["Five", "Seven", "Eight"], "There are also two major mainland territories."),
    ("Which are the two major mainland territories?", "The Australian Capital Territory and the Northern Territory", ["Tasmania and Victoria",
     "Queensland and the Northern Territory", "Western Australia and the ACT"], "Territories have their own governments but less power than states."),
    ("Which is the largest state?", "Western Australia", ["Queensland", "New South Wales", "South Australia"], "It covers about one-third of Australia."),
    ("Which state has the most people?", "New South Wales", ["Victoria", "Queensland", "Western Australia"], "Its capital, Sydney, is Australia’s largest city."),
    ("Which state is an island?", "Tasmania", ["Victoria", "South Australia", "Queensland"], "It lies south of the mainland, across Bass Strait."),
    ("What is Australia’s highest mountain?", "Mount Kosciuszko", ["Uluru", "Mount Wellington", "Cradle Mountain"], "It is in New South Wales."),
    ("What is Australia’s longest river?", "The Murray River", ["The Darling River", "The Yarra River", "The Swan River"], "It flows through New South Wales, Victoria and South Australia."),
    ("Where do most Australians live?", "In cities near the coast", ["In the desert centre", "On farms in the outback", "On islands"],
     "Large parts of inland Australia are dry and have few people."),
    ("Which large sandstone rock in the Northern Territory is sacred to Aboriginal people?", "Uluru", ["Mount Kosciuszko", "The Pinnacles", "Wave Rock"],
     "It is part of Uluru-Kata Tjuta National Park."),
    ("Where is the Great Barrier Reef?", "Off the coast of Queensland", ["Off the coast of Tasmania", "In South Australia", "Off Perth"],
     "It is the world’s largest coral reef system."),
    ("What is Australia’s population?", "More than 27 million people", ["About 5 million people", "About 100 million people", "About 1 billion people"],
     "Australia is a large country with a small population for its size."),
    ("What is the national language of Australia?", "English", ["Australian", "Italian", "Mandarin"], "Australians speak many other languages too."),
    ("In which territory is the national capital?", "The Australian Capital Territory", ["The Northern Territory", "New South Wales", "Victoria"],
     "The ACT was created so that the capital would not be in Sydney or Melbourne."),
]
GEO_TF = [
    "Australia has six states and [two|three|four|one] major mainland territories",
    "the capital of Australia is [Canberra|Sydney|Melbourne|Brisbane]",
    "the largest state is [Western Australia|Queensland|New South Wales|Victoria]",
    "the island state is [Tasmania|Victoria|Queensland|South Australia]",
    "Australia’s highest mountain is [Mount Kosciuszko|Uluru|Cradle Mountain|Mount Wellington]",
    "Australia’s longest river is the [Murray|Darling|Yarra|Swan] River",
    "the Great Barrier Reef is off the coast of [Queensland|Tasmania|Victoria|South Australia]",
    "Uluru is in [the Northern Territory|Western Australia|South Australia|Queensland]",
    "the capital of the Northern Territory is [Darwin|Alice Springs|Katherine|Adelaide]",
    "the capital of Tasmania is [Hobart|Launceston|Devonport|Burnie]",
    "the capital of Queensland is [Brisbane|Cairns|Townsville|Gold Coast]",
    "the capital of Western Australia is [Perth|Fremantle|Broome|Darwin]",
    "the capital of South Australia is [Adelaide|Darwin|Perth|Hobart]",
    ("Most Australians live in cities near the coast.", "Most Australians live in the desert centre."),
    ("Australia is the only country that is also a whole continent.", "Australia shares its continent with Indonesia."),
    ("Australia is one of the world’s driest inhabited continents.", "Australia is one of the wettest continents in the world."),
]

# ================================================================ 4. national symbols and days
SYM_PAIRS = [
    ("the Australian National Flag", "has the Union Jack, the Commonwealth Star and the Southern Cross"),
    ("the Commonwealth Star", "has seven points: one for each state and one for the territories"),
    ("the Southern Cross", "is a group of stars seen in the southern sky"),
    ("the Australian Aboriginal Flag", "is black, red and yellow"),
    ("the Torres Strait Islander Flag", "is green, blue, black and white, with a white headdress (dhari)"),
    ("the Commonwealth Coat of Arms", "shows a shield held by a kangaroo and an emu"),
    ("golden wattle", "is the national floral emblem"),
    ("green and gold", "are the national colours"),
    ("opal", "is the national gemstone"),
    ("‘Advance Australia Fair’", "is the national anthem"),
]
DAYS = [
    ("Australia Day", "26 January"), ("Anzac Day", "25 April"), ("Australian Citizenship Day", "17 September"), ("Remembrance Day", "11 November"),
    ("National Wattle Day", "1 September"), ("Harmony Day", "21 March"), ("National Sorry Day", "26 May"),
]
G_SYM = {
    "a national symbol of Australia": ["the Australian National Flag", "the Commonwealth Coat of Arms", "golden wattle", "green and gold", "the opal",
                                       "‘Advance Australia Fair’"],
    "an official flag of Australia": ["the Australian National Flag", "the Australian Aboriginal Flag", "the Torres Strait Islander Flag"],
    "an animal on the Coat of Arms": ["the kangaroo", "the emu"],
    "a national day or week in Australia": ["Australia Day", "Anzac Day", "NAIDOC Week", "National Reconciliation Week", "Harmony Week", "Australian Citizenship Day"],
}
G_SYM2 = {
    "something on the Australian National Flag": ["the Union Jack", "the Commonwealth Star", "the Southern Cross"],
    "something on the Australian Aboriginal Flag": ["a black top half", "a red bottom half", "a yellow circle"],
    "something on the Torres Strait Islander Flag": ["green stripes", "a blue panel", "a white dhari (headdress)", "a white five-pointed star"],
}
SYM_QA = [
    ("What are Australia’s national colours?", "Green and gold", ["Red and white", "Blue and white", "Black and yellow"],
     "They are the colours of the golden wattle and are worn by Australian sports teams."),
    ("What is Australia’s national floral emblem?", "Golden wattle", ["The waratah", "The kangaroo paw", "The rose"], "National Wattle Day is on 1 September."),
    ("What is Australia’s national gemstone?", "The opal", ["The diamond", "The ruby", "The sapphire"], "Most of the world’s opal comes from Australia."),
    ("What is the national anthem of Australia?", "‘Advance Australia Fair’", ["‘Waltzing Matilda’", "‘God Save the King’", "‘I Am Australian’"],
     "It became the national anthem in 1984."),
    ("What is on the Australian National Flag?", "The Union Jack, the Commonwealth Star and the Southern Cross", ["A kangaroo and an emu",
     "A yellow circle on black and red", "Golden wattle and the Coat of Arms"], "It was first flown in 1901."),
    ("How many points does the Commonwealth Star have?", "Seven", ["Five", "Six", "Eight"], "Six points stand for the states and one for the territories."),
    ("What does the yellow circle on the Australian Aboriginal Flag represent?", "The sun", ["The moon", "Gold", "Wattle"],
     "Black represents the Aboriginal people, and red the earth and their spiritual relation to the land."),
    ("What does the black on the Australian Aboriginal Flag represent?", "The Aboriginal people of Australia", ["The night sky", "The ocean", "The soil"],
     "The flag was designed by Harold Thomas in 1971."),
    ("Which animals are on the Commonwealth Coat of Arms?", "A kangaroo and an emu", ["A koala and a wombat", "A kookaburra and a platypus", "A dingo and a crocodile"],
     "They hold up a shield with the badges of the six states."),
    ("What day is Australia Day?", "26 January", ["25 April", "1 January", "11 November"], "It marks the arrival of the First Fleet in 1788."),
    ("What is remembered on Anzac Day, 25 April?", "Australians who served and died in wars and conflicts", ["The arrival of the First Fleet",
     "Federation", "The first gold rush"], "It marks the landing at Gallipoli in 1915."),
    ("What happens at many Australia Day ceremonies?", "New citizens take the Australian Citizenship Pledge", ["Parliament elects a new Prime Minister",
     "The Governor-General is appointed", "Soldiers land at Gallipoli"], "Many people become citizens on this day."),
    ("What does NAIDOC Week celebrate?", "The history, cultures and achievements of Aboriginal and Torres Strait Islander peoples", ["The arrival of the First Fleet",
     "Australia’s sporting heroes", "The national anthem"], "It is held in July each year."),
    ("What is National Reconciliation Week?", "A week to build respectful relationships between Aboriginal and Torres Strait Islander peoples and other Australians",
     ["A week of sports events", "A week for federal elections", "A week to celebrate gold mining"], "It runs from 27 May to 3 June."),
    ("When was the Australian National Flag first flown?", "In 1901", ["In 1788", "In 1984", "In 1949"], "It was chosen through a design competition."),
]
SYM_TF = [
    "Australia’s national colours are [green and gold|red and white|blue and white|black and yellow]",
    "Australia’s national floral emblem is [golden wattle|the waratah|the kangaroo paw|the rose]",
    "Australia’s national gemstone is [the opal|the diamond|the sapphire|the ruby]",
    "the Commonwealth Star has [seven|five|six|eight] points",
    "Australia Day is on [26 January|25 April|1 January|11 November]",
    "Anzac Day is on [25 April|26 January|11 November|17 September]",
    "Australian Citizenship Day is on [17 September|26 January|25 April|1 July]",
    "the Australian Aboriginal Flag is [black, red and yellow|green, blue and white|red, white and blue|green and gold]",
    "the Torres Strait Islander Flag shows a white [dhari (headdress)|kangaroo|wattle flower|Southern Cross]",
    "the animals on the Coat of Arms are a kangaroo and [an emu|a koala|a kookaburra|a wombat]",
    "‘Advance Australia Fair’ became the national anthem in [1984|1901|1945|2000]",
    "National Wattle Day is on [1 September|26 January|25 April|11 November]",
    "National Reconciliation Week begins on [27 May|26 January|1 July|11 November]",
    ("The Australian Aboriginal Flag and the Torres Strait Islander Flag are official flags of Australia.", "Only the Australian National Flag is an official flag of Australia."),
    ("Remembrance Day on 11 November remembers those who died in wars.", "Remembrance Day celebrates Federation."),
    ("New citizens often take the Pledge at ceremonies on Australia Day.", "Citizenship ceremonies are never held on Australia Day."),
]


def cap_maker(R, lv):
    p, c = R.choice(CAPS)
    if R.random() < 0.5:
        big = {"New South Wales": ["Newcastle", "Canberra"], "Queensland": ["Gold Coast", "Cairns"], "Northern Territory": ["Alice Springs"],
               "the Northern Territory": ["Alice Springs"], "Tasmania": ["Launceston"], "Victoria": ["Geelong"], "Western Australia": ["Fremantle"]}.get(p, [])
        w = big + [x[1] for x in CAPS if x[1] != c]
        R.shuffle(w)
        w = list(dict.fromkeys(big + w))[:3]
        return item("What is the capital of %s?" % p, c, w, "The capital of %s is %s." % (p, c))
    w = [x[0] for x in CAPS if x[0] != p]
    R.shuffle(w)
    cp = lambda t: t[:1].upper() + t[1:]
    return item("%s is the capital of which state or territory?" % c, cp(p), [cp(x) for x in w[:3]], "%s is the capital of %s." % (c, p))


UNITS = [
    U("first-australians-and-early-history", 1, "First Australians and Early History: Australian Citizenship Test", "First Australians and Early History",
      "Australian citizenship test practice on Aboriginal and Torres Strait Islander peoples, the first European explorers, the First Fleet in 1788, the colonies, the gold rushes and the end of convict transport.",
      "60,000 years; First Fleet in 1788", "Aboriginal and Torres Strait Islander peoples, Cook (1770), the First Fleet (1788), the colonies, the gold rushes and Eureka (1854).",
      "Aboriginal and Torres Strait Islander peoples and the early history of Australia",
      ["Start with the <b>first Australians</b>: Aboriginal and Torres Strait Islander peoples have lived here for <b>more than 60,000 years</b>; theirs are the oldest continuing cultures in the world.",
       "Then the British: <b>Captain Cook</b> mapped the east coast in <b>1770</b>; the <b>First Fleet</b> under Captain Arthur Phillip arrived at Sydney Cove on <b>26 January 1788</b>.",
       "The colonies grew with free settlers and the <b>gold rushes of the 1850s</b>; the <b>Eureka Stockade (1854)</b> is a key moment for democracy."],
      [("Which came first: Cook’s voyage, the First Fleet or the gold rushes?", ["Cook: 1770", "First Fleet: 1788", "Gold rushes: 1850s"], "Cook’s voyage along the east coast")],
      ["Mixing up Captain Cook (1770, mapped the coast) and Captain Arthur Phillip (1788, led the First Fleet).",
       "Thinking Aboriginal people all shared one language; there were more than 250 languages.", "Thinking Australia Day marks Federation; it marks the First Fleet in 1788."],
      [("Is this the real citizenship test?", "No. These are practice questions written from the topics in the official book Australian Citizenship: Our Common Bond. The real test has 20 questions."),
       ("Why does the test ask about Aboriginal and Torres Strait Islander peoples?", "They are the first peoples of Australia, and their cultures are an important part of Australian identity.")],
      dict(qa=EARLY_QA, tf=EARLY_TF, topic="Australia’s early history", w_roman=6, w_count=3),
      own_events(EARLY_EV, 4) + [(18, C.people(EARLY_PP))]),
    U("federation-and-modern-australia", 2, "Federation and Modern Australia: Australian Citizenship Test", "Federation and Modern Australia",
      "Australian citizenship test practice on Federation in 1901, Gallipoli and the Anzacs, the world wars, post-war migration, Australian citizenship, the 1967 referendum, Mabo and great Australians.",
      "Federation: 1 January 1901", "Federation, Gallipoli (1915), Canberra, post-war migration, citizenship (1949), the 1967 referendum, Mabo (1992) and the 2008 apology.",
      "Federation, the world wars and modern Australia",
      ["On <b>1 January 1901</b> the six colonies federated to form the <b>Commonwealth of Australia</b>. The first Prime Minister was <b>Sir Edmund Barton</b>.",
       "The Anzacs landed at <b>Gallipoli on 25 April 1915</b>. Since 1945 more than 7 million migrants have come to Australia, and <b>citizenship began in 1949</b>.",
       "Key steps for First Australians: the right to vote (1962), the <b>1967 referendum</b>, the <b>Mabo decision (1992)</b> and the <b>apology to the Stolen Generations (2008)</b>."],
      [("Which came first: Federation, Gallipoli or Australian citizenship?", ["Federation: 1901", "Gallipoli: 1915", "Citizenship: 1949"], "Federation")],
      ["Thinking Federation was on 26 January; it was on 1 January 1901.", "Mixing up the 1967 referendum (census) and Mabo (1992, native title).",
       "Thinking the Parliament has always met in Canberra; it met in Melbourne until 1927."],
      [("Why is Anzac Day so important?", "It honours the courage and sacrifice of Australians who served in all wars and conflicts. The ‘Anzac spirit’ stands for courage, mateship and sacrifice."),
       ("Do I need to know famous Australians?", "It helps. Learn a few in science, sport and public life, such as Howard Florey, Cathy Freeman and Edith Cowan.")],
      dict(qa=MOD_QA, tf=MOD_TF, topic="modern Australian history", w_roman=6, w_count=3),
      own_events(MOD_EV, 3) + [(18, C.people(MOD_PP))]),
    U("states-territories-and-geography", 3, "States, Territories and Geography: Australian Citizenship Test", "States and Territories",
      "Australian citizenship test practice on the six states and two mainland territories, their capital cities, famous places, rivers, mountains and where Australians live.",
      "Six states, two mainland territories", "The states and territories and their capitals, Canberra, Uluru and the Great Barrier Reef, the Murray River, Mount Kosciuszko and where people live.",
      "Australia’s states, territories, capitals and geography",
      ["Learn the <b>six states</b> and <b>two mainland territories</b> with their capitals: NSW Sydney, VIC Melbourne, QLD Brisbane, WA Perth, SA Adelaide, TAS Hobart, ACT Canberra, NT Darwin.",
       "The national capital is <b>Canberra</b>, in the ACT. The largest state is <b>Western Australia</b>; New South Wales has the most people.",
       "Know the famous places: <b>Uluru</b> (NT), the <b>Great Barrier Reef</b> (QLD), <b>Mount Kosciuszko</b> (NSW) and the <b>Murray River</b>."],
      [("What is the capital of the Northern Territory?", ["Alice Springs is a well-known town in the centre", "The capital is on the north coast"], "Darwin")],
      ["Thinking Sydney is the national capital; it is Canberra.", "Thinking Alice Springs is the capital of the Northern Territory; it is Darwin.",
       "Thinking Tasmania is a territory; it is a state."],
      [("Will the test ask about my state?", "It may ask about the states and territories and their capitals, so learn them all."),
       ("Why is Canberra the capital?", "When the colonies federated, Sydney and Melbourne both wanted to be the capital. Canberra was built between them as a compromise.")],
      dict(qa=GEO_QA, tf=GEO_TF, topic="Australia’s geography", w_roman=3, w_count=2),
      [(14, cap_maker), (22, C.people([(a, b, "s") for a, b in STATE], "Which state or territory %s?", "What is true of %s?")),
       (18, C.pairs([(a, b, "x") for a, b in PLACE], "Where is %s?", None, "%s is in %s."))] + grp(G_CITY, 18, 14) + grp(G_LAND, 12, 8)),
    U("national-symbols-and-days", 4, "National Symbols and Days: Australian Citizenship Test", "Symbols and National Days",
      "Australian citizenship test practice on the Australian National Flag, the Aboriginal and Torres Strait Islander flags, the Coat of Arms, golden wattle, green and gold, the anthem and national days.",
      "Green and gold, wattle and three flags", "The three official flags, the Commonwealth Star, the Coat of Arms, golden wattle, the opal, ‘Advance Australia Fair’, Australia Day and Anzac Day.",
      "Australia’s national symbols and national days",
      ["Australia has <b>three official flags</b>: the Australian National Flag, the Australian Aboriginal Flag and the Torres Strait Islander Flag.",
       "Other symbols: the <b>Coat of Arms</b> (kangaroo and emu), <b>golden wattle</b>, the colours <b>green and gold</b>, the <b>opal</b> and the anthem <b>‘Advance Australia Fair’</b>.",
       "National days: <b>Australia Day (26 January)</b>, <b>Anzac Day (25 April)</b>, <b>Australian Citizenship Day (17 September)</b> and Remembrance Day (11 November)."],
      [("How many points does the Commonwealth Star have, and why?", ["One point for each of the six states", "One more point for the territories"], "Seven")],
      ["Thinking the Southern Cross is on the Aboriginal Flag; it is on the Australian National Flag.", "Mixing up Australia Day (26 January) and Anzac Day (25 April).",
       "Thinking ‘Waltzing Matilda’ is the national anthem; it is ‘Advance Australia Fair’."],
      [("Do I need to know the words of the national anthem?", "It is good to know the first verse. It is often sung at citizenship ceremonies."),
       ("What do the colours of the Aboriginal Flag mean?", "Black for the Aboriginal people, yellow for the sun, and red for the earth and the people’s spiritual relation to the land.")],
      dict(qa=SYM_QA, tf=SYM_TF, topic="Australia’s national symbols", w_roman=4, w_count=2),
      [(22, C.pairs(px(SYM_PAIRS), "What is true of %s?", "Which symbol is this: %s?", "%s %s.")),
       (16, C.pairs([(a, b, "x") for a, b in DAYS], "When is %s?", "Which day is on %s?", "%s is on %s."))] + grp(G_SYM, 16, 10) + grp(G_SYM2, 12, 8)),
]
