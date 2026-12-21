# -*- coding: utf-8 -*-
"""Canadian citizenship test practice, part 3: Canada today (drv.py ca-cit canada-today)."""
import drv
import uk_life_c as C
from sci_common import item


def U(*a, **k):
    return drv.U("ca-cit", *a, **k)


def grp(d, w1=10, w2=6):
    return [(w1, C.one_of(d)), (w2, C.odd_out(d))]


def px(rows):
    return [(a, b, "x") for a, b in rows]


# ================================================================ 1. who we are
G_WHO = {
    "one of the three Aboriginal peoples": ["First Nations", "Inuit", "Métis"],
    "an official language of Canada": ["English", "French"],
    "a French-speaking community in Canada": ["the Acadians", "Quebecers", "Franco-Ontarians", "Franco-Manitobans"],
    "a value that unites Canadians": ["freedom", "democracy", "the rule of law", "respect for human rights", "equality of women and men", "respect for diversity"],
}
G_PEOPLES = {
    "a First Nation": ["the Cree", "the Mohawk", "the Haida", "the Mi’kmaq", "the Ojibwe", "the Dene", "the Blackfoot", "the Salish"],
    "a group of early European settlers": ["the French", "the English", "the Scots", "the Irish", "the Welsh"],
    "an Aboriginal language": ["Inuktitut", "Michif", "Cree", "Ojibwe", "Mi’kmaq", "Dene"],
}
WHO_PAIRS = [
    ("First Nations", "a term for Aboriginal peoples who are not Inuit or Métis, many of whom live on reserves"),
    ("Inuit", "Aboriginal people who live in small communities across the Arctic"),
    ("Métis", "a distinct people of mixed Aboriginal and European ancestry"),
    ("Acadians", "descendants of French colonists who settled in the Maritimes from 1604"),
    ("Quebecers", "the people of Quebec, most of whom speak French"),
    ("Anglophones", "people whose first language is English"),
    ("Francophones", "people whose first language is French"),
    ("multiculturalism", "an important feature of Canadian society that respects the cultures of all Canadians"),
    ("bilingualism", "the equal status of English and French in the federal government"),
]
WHO_QA = [
    ("What are Canada’s two official languages?", "English and French", ["English and Inuktitut", "French and Cree", "English and Mandarin"],
     "They have equal status in Parliament and in all federal government institutions."),
    ("Which province is the only officially bilingual province?", "New Brunswick", ["Quebec", "Ontario", "Manitoba"],
     "About one-third of New Brunswick’s people speak French as their first language."),
    ("Where do most Francophones in Canada live?", "In Quebec", ["In British Columbia", "In Alberta", "In Nunavut"],
     "There are also large French-speaking communities in New Brunswick, Ontario and Manitoba."),
    ("Who are the Acadians?", "Descendants of French colonists who began settling in the Maritimes in 1604", ["People from the Arctic", "English settlers in Ontario",
     "Métis families in Manitoba"], "Many Acadians live in New Brunswick, Nova Scotia and Prince Edward Island."),
    ("What did the House of Commons recognise in 2006?", "That the Québécois form a nation within a united Canada", ["That Quebec is a separate country",
     "That English is Quebec’s official language", "That Quebec has no culture of its own"], "The Québécois have a unique identity, culture and language."),
    ("What does multiculturalism mean in Canada?", "Respect for the cultures of people from many backgrounds within one country", ["Everyone must speak only English",
     "Only one culture is allowed", "New citizens must give up their heritage"], "Canada is often called a ‘mosaic’ of cultures."),
    ("What are the three main groups of Aboriginal peoples?", "First Nations, Inuit and Métis", ["Acadians, Métis and Inuit", "Cree, Haida and Mohawk",
     "First Nations, Acadians and Loyalists"], "They are recognised in the Constitution."),
    ("What is the largest religious affiliation in Canada?", "Christianity, mostly Catholic", ["Buddhism", "Islam", "Hinduism"],
     "Canada also has many people of other faiths and many people with no religion."),
    ("Why is diversity part of Canadian identity?", "Canada has welcomed people from many countries throughout its history", ["Canada has only one culture",
     "Canada does not accept immigrants", "Canada has no Aboriginal peoples"], "Diversity has enriched Canadian life."),
    ("What does it mean that Canada is a ‘mosaic’?", "People from many cultures keep their heritage while sharing Canadian values", ["Everyone has the same background",
     "All cultures are mixed into one", "Only French and English cultures are allowed"], "Shared values unite Canadians."),
    ("Who are Anglophones?", "People whose first language is English", ["People whose first language is French", "People from the Arctic", "Members of the Senate"],
     "Most Canadians speak English as their first language."),
    ("What is National Indigenous Peoples Day?", "A day on 21 June to celebrate First Nations, Inuit and Métis peoples", ["A day to remember the world wars",
     "Canada’s birthday", "A day to honour the King"], "It falls on the summer solstice."),
    ("What is the National Day for Truth and Reconciliation?", "A day on 30 September to remember the children of residential schools", ["A day to celebrate Confederation",
     "A day for national elections", "A sports holiday"], "Many people wear orange on this day."),
]
WHO_TF = [
    "Canada’s official languages are [English and French|English and Inuktitut|French and Cree|English only]",
    "the only officially bilingual province is [New Brunswick|Quebec|Ontario|Manitoba]",
    "most Francophones live in [Quebec|Alberta|British Columbia|Nova Scotia]",
    "the Acadians began settling in the Maritimes in [1604|1867|1759|1949]",
    "National Indigenous Peoples Day is on [21 June|1 July|11 November|30 September]",
    "the National Day for Truth and Reconciliation is on [30 September|21 June|1 July|11 November]",
    "the Inuit live mostly in [the Arctic|the Prairies|central Ontario|the Maritimes]",
    ("Most Canadians speak English as their first language.", "Most Canadians speak French as their first language."),
    ("English and French have equal status in Parliament.", "French is not allowed in the federal Parliament."),
    ("Canada welcomes people of many religions and people with no religion.", "Canadians are required to belong to a church."),
    ("Diversity is an important part of Canadian society.", "Canada has always been made up of people from only one country."),
    ("The Métis are a distinct people of mixed Aboriginal and European ancestry.", "The Métis are the first French settlers in Quebec."),
]

# ================================================================ 2. Canadian symbols
G_SYM = {
    "an official symbol of Canada": ["the maple leaf", "the beaver", "the Canadian flag", "the coat of arms", "the Crown", "the national anthem ‘O Canada’"],
    "a statutory federal holiday": ["Canada Day", "Remembrance Day", "Victoria Day", "Labour Day", "Thanksgiving Day", "Christmas Day", "Good Friday"],
    "an official national sport": ["ice hockey", "lacrosse"],
    "an honour or award": ["the Order of Canada", "the Victoria Cross", "the Order of Military Merit"],
}
SYM_PAIRS = [
    ("the beaver", "was adopted as a symbol by the Hudson’s Bay Company and is on the five-cent coin"),
    ("the maple leaf", "has been a symbol of Canada since the 1700s and is on the flag"),
    ("the fleur-de-lys", "was adopted by the French king in the year 496 and is on Quebec’s flag"),
    ("the Crown", "symbolises government, including Parliament, the legislatures, the courts, the police and the armed forces"),
    ("the Peace Tower", "was built in memory of the First World War"),
    ("the Library of Parliament", "is the only part of the Centre Block to survive the fire of 1916"),
    ("the Order of Canada", "recognises outstanding achievement and service by Canadians"),
    ("the Victoria Cross", "is the highest honour for bravery in the face of the enemy"),
    ("the Stanley Cup", "is the championship trophy of professional hockey"),
    ("the Grey Cup", "is the championship trophy of Canadian football"),
    ("‘O Canada’", "is the national anthem, proclaimed in 1980"),
    ("‘A mari usque ad mare’", "is Canada’s motto, meaning ‘from sea to sea’"),
]
HOLI = [
    ("New Year’s Day", "1 January"), ("Canada Day", "1 July"), ("Remembrance Day", "11 November"), ("Christmas Day", "25 December"),
    ("Boxing Day", "26 December"), ("Victoria Day", "the Monday before 25 May"), ("Labour Day", "the first Monday of September"),
    ("Thanksgiving Day", "the second Monday of October"), ("the Fête nationale (St-Jean-Baptiste Day)", "24 June"),
    ("Sir John A. Macdonald Day", "11 January"), ("Sir Wilfrid Laurier Day", "20 November"), ("the National Day for Truth and Reconciliation", "30 September"),
]
SYM_QA = [
    ("What are Canada’s official colours?", "Red and white", ["Red and blue", "Blue and white", "Green and white"],
     "They were designated by King George V in 1921."),
    ("When was the current Canadian flag first raised?", "In 1965", ["In 1867", "In 1982", "In 1945"], "It has a red maple leaf on a white square with red borders."),
    ("What is Canada’s national anthem?", "‘O Canada’", ["‘God Save the King’", "‘The Maple Leaf Forever’", "‘In Flanders Fields’"],
     "It was proclaimed as the national anthem in 1980 and first sung in Quebec City in 1880."),
    ("What is the royal anthem of Canada?", "‘God Save the King’", ["‘O Canada’", "‘The Maple Leaf Forever’", "‘Land of Hope and Glory’"],
     "It can be played or sung on occasions when Canadians wish to honour the Sovereign."),
    ("What is Canada’s motto?", "A mari usque ad mare (from sea to sea)", ["Peace, order and good government", "Unity in diversity", "Strong and free"],
     "The motto is on the coat of arms."),
    ("Which sport is Canada’s official winter sport?", "Ice hockey", ["Lacrosse", "Curling", "Skiing"], "Lacrosse is the official summer sport."),
    ("Which sport is Canada’s official summer sport?", "Lacrosse", ["Baseball", "Soccer", "Basketball"], "It was played by First Nations long before Europeans arrived."),
    ("Who invented basketball?", "Canadian James Naismith", ["Wayne Gretzky", "Alexander Graham Bell", "Terry Fox"], "He invented the game in 1891."),
    ("When is Canada Day celebrated?", "On 1 July", ["On 24 June", "On 11 November", "On 1 January"], "It marks Confederation in 1867."),
    ("When is Victoria Day?", "On the Monday before 25 May", ["On 1 July", "On the first Monday of September", "On 11 November"],
     "It celebrates the birthday of the Sovereign."),
    ("What is the Order of Canada?", "An honour that recognises outstanding achievement and service", ["A police force", "A list of national holidays", "The Senate’s rule book"],
     "It was created in 1967, Canada’s centennial year."),
    ("Which honour is given for bravery in the face of the enemy?", "The Victoria Cross", ["The Order of Canada", "The Stanley Cup", "The Grey Cup"],
     "Ninety-six Canadians have received the Victoria Cross."),
    ("What does the Crown symbolise in Canada?", "Government, including Parliament, the courts, the police and the armed forces", ["Only the city of Ottawa",
     "Only the Senate", "Only the hockey teams"], "Canada has been a monarchy for more than 400 years."),
    ("Which part of the Parliament Buildings survived the fire of 1916?", "The Library of Parliament", ["The Peace Tower", "The Senate chamber", "The West Block"],
     "The Centre Block was rebuilt with the Peace Tower in memory of the First World War."),
    ("What coin shows the beaver?", "The five-cent coin (nickel)", ["The one-dollar coin", "The two-dollar coin", "The one-cent coin"],
     "The one-dollar coin shows a loon and is called the ‘loonie’."),
    ("Which bird is on the one-dollar coin?", "The loon", ["The goose", "The eagle", "The duck"], "This is why the coin is called the ‘loonie’."),
]
SYM_TF = [
    "Canada’s official colours are [red and white|red and blue|blue and white|green and white]",
    "the maple leaf flag was first raised in [1965|1867|1982|1945]",
    "‘O Canada’ was proclaimed as the national anthem in [1980|1867|1965|1880]",
    "‘O Canada’ was first sung in [Quebec City|Ottawa|Toronto|Halifax] in 1880",
    "Canada’s motto means [from sea to sea|peace and order|strong and free|unity in diversity]",
    "the official winter sport is [ice hockey|curling|skiing|figure skating]",
    "the official summer sport is [lacrosse|baseball|soccer|cricket]",
    "the Order of Canada was created in [1967|1867|1982|1921]",
    "the Peace Tower was built in memory of [the First World War|Confederation|the War of 1812|the Second World War]",
    "the Grey Cup is the trophy of [Canadian football|hockey|lacrosse|curling]",
    "the beaver is on the [five-cent coin|one-dollar coin|ten-cent coin|two-dollar coin]",
    "Canada’s official colours were designated in 1921 by [King George V|Queen Victoria|King Edward VII|Queen Elizabeth II]",
    "basketball was invented by Canadian [James Naismith|Wayne Gretzky|Terry Fox|John McCrae]",
    ("The maple leaf has been a symbol of Canada since the 1700s.", "The maple leaf became a symbol of Canada only in 2000."),
    ("The Crown is a symbol of the state in Canada.", "The Crown is the symbol of one political party."),
    ("Victoria Day celebrates the birthday of the Sovereign.", "Victoria Day celebrates the end of the First World War."),
    ("The fleur-de-lys appears on Quebec’s flag.", "The fleur-de-lys appears on Canada’s national flag."),
]

# ================================================================ 3. Canada's economy
G_ECO = {
    "a service industry": ["banking", "retail sales", "tourism", "education", "health care", "transportation", "communications", "information technology"],
    "a manufacturing industry": ["making cars", "making aircraft", "making paper", "making food products", "making machinery", "making high-tech equipment"],
    "a natural resource industry": ["forestry", "fishing", "agriculture", "mining", "energy"],
}
G_TRADE = {
    "a group that Canada belongs to": ["the G7", "the United Nations", "NATO", "the Commonwealth", "La Francophonie", "the Organization of American States"],
    "a trade agreement Canada is part of": ["the Canada–United States–Mexico Agreement", "the Canada–European Union trade agreement (CETA)",
                                             "the Comprehensive and Progressive Agreement for Trans-Pacific Partnership"],
}
ECO_PAIRS = [
    ("service industries", "provide thousands of jobs in areas like banking, retail and tourism, and employ most Canadians"),
    ("manufacturing industries", "make products to sell in Canada and around the world"),
    ("natural resource industries", "include forestry, fishing, agriculture, mining and energy"),
    ("the United States", "is Canada’s largest trading partner"),
    ("the G7", "is a group of leading industrialised economies that includes Canada"),
    ("the Canada–United States–Mexico Agreement", "is a free trade agreement in North America"),
    ("the St. Lawrence Seaway", "connects the Great Lakes to the Atlantic Ocean"),
    ("Canada’s Pacific gateway", "is the ports of British Columbia, which trade with Asia"),
]
ECO_QA = [
    ("What are the three main types of industries in Canada?", "Service, manufacturing and natural resource industries", ["Farming, fishing and mining only",
     "Banking, sport and tourism", "Oil, gas and cars"], "Most Canadians now work in service industries."),
    ("In which kind of industry do most Canadians work?", "Service industries", ["Natural resource industries", "Manufacturing", "Fishing"],
     "More than 75% of working Canadians work in service industries."),
    ("What is Canada’s largest trading partner?", "The United States", ["China", "The United Kingdom", "Mexico"],
     "More than three-quarters of Canada’s exports go to the United States."),
    ("Which group of leading economies does Canada belong to?", "The G7", ["OPEC", "The European Union", "The African Union"],
     "Canada has one of the ten largest economies in the world."),
    ("Which trade agreement links Canada, the United States and Mexico?", "The Canada–United States–Mexico Agreement (CUSMA)", ["CETA", "The Quebec Act",
     "The Commonwealth"], "It replaced NAFTA in 2020."),
    ("What is the economic link between Canada and the United States like?", "One of the largest trading relationships in the world", ["There is no trade",
     "Trade is only in fish", "Trade stopped in 1867"], "Canada and the US share the world’s longest international border."),
    ("Which natural resources does Canada export?", "Energy, minerals, forestry products, fish and farm products", ["Only gold", "Only tea and coffee",
     "Only cars"], "Natural resources have always been important to Canada’s economy."),
    ("What is Canada’s currency?", "The Canadian dollar", ["The US dollar", "The pound", "The euro"], "The Bank of Canada issues bank notes."),
    ("Which body issues Canada’s bank notes?", "The Bank of Canada", ["The Royal Canadian Mint", "Each province", "Each city"],
     "The Royal Canadian Mint makes the coins."),
    ("Which body makes Canada’s coins?", "The Royal Canadian Mint", ["The Bank of Canada", "Each province", "The Senate"], "The Bank of Canada issues the bank notes."),
    ("Why is free trade important to Canada?", "Canada’s economy depends a lot on trade with other countries", ["Canada does not trade with other countries",
     "Canada imports everything it eats", "Trade is illegal in Canada"], "Canada is one of the world’s leading trading nations."),
]
ECO_TF = [
    "most Canadians work in [service industries|natural resource industries|manufacturing|fishing]",
    "Canada’s largest trading partner is [the United States|China|Mexico|the United Kingdom]",
    "more than [three-quarters|one-tenth|one-quarter|one-half] of Canada’s exports go to the United States",
    "Canada is a member of [the G7|OPEC|the European Union|the African Union]",
    "Canada’s coins are made by [the Royal Canadian Mint|the Bank of Canada|each province|the Senate]",
    "Canada’s bank notes are issued by [the Bank of Canada|the Royal Canadian Mint|each province|each city]",
    "the St. Lawrence Seaway connects the Great Lakes to [the Atlantic Ocean|the Pacific Ocean|the Arctic Ocean|Hudson Bay]",
    ("Canada has one of the ten largest economies in the world.", "Canada has one of the smallest economies in the world."),
    ("Canada and the United States share the longest international border in the world.", "Canada and the United States do not share a border."),
    ("Forestry, fishing, mining and energy are natural resource industries.", "Forestry and mining are service industries."),
    ("Canada has free trade agreements with many countries.", "Canada does not allow trade with other countries."),
]

# ================================================================ 4. Canada's regions
CAPS = [
    ("Newfoundland and Labrador", "St. John’s"), ("Prince Edward Island", "Charlottetown"), ("Nova Scotia", "Halifax"), ("New Brunswick", "Fredericton"),
    ("Quebec", "Quebec City"), ("Ontario", "Toronto"), ("Manitoba", "Winnipeg"), ("Saskatchewan", "Regina"), ("Alberta", "Edmonton"),
    ("British Columbia", "Victoria"), ("Yukon", "Whitehorse"), ("the Northwest Territories", "Yellowknife"), ("Nunavut", "Iqaluit"),
]
REGION = [
    ("Newfoundland and Labrador", "the Atlantic provinces"), ("Prince Edward Island", "the Atlantic provinces"), ("Nova Scotia", "the Atlantic provinces"),
    ("New Brunswick", "the Atlantic provinces"), ("Quebec", "Central Canada"), ("Ontario", "Central Canada"), ("Manitoba", "the Prairie provinces"),
    ("Saskatchewan", "the Prairie provinces"), ("Alberta", "the Prairie provinces"), ("British Columbia", "the West Coast"), ("Yukon", "the North"),
    ("the Northwest Territories", "the North"), ("Nunavut", "the North"),
]
PROV = [
    ("Prince Edward Island", "is the smallest province and is known for its potatoes and the Confederation Bridge"),
    ("Newfoundland and Labrador", "is the most easterly province and was the last to join Canada, in 1949"),
    ("Nova Scotia", "has the largest city in the Atlantic region and is known for shipbuilding and the fishery"),
    ("New Brunswick", "is the only officially bilingual province"),
    ("Quebec", "produces much of Canada’s hydroelectricity and has a mostly French-speaking population"),
    ("Ontario", "has more than one-third of Canada’s people"),
    ("Manitoba", "is known for agriculture and its capital Winnipeg is home to a large Franco-Manitoban community"),
    ("Saskatchewan", "was once called the ‘breadbasket of the world’ and is home to the RCMP training academy"),
    ("Alberta", "is the most populous Prairie province and is known for its oil and gas"),
    ("British Columbia", "is on the Pacific coast and its port of Vancouver is Canada’s gateway to Asia"),
    ("Yukon", "is known for the Klondike Gold Rush and has Canada’s highest mountain, Mount Logan"),
    ("the Northwest Territories", "has the Mackenzie River and its capital is called the ‘diamond capital of North America’"),
    ("Nunavut", "was created in 1999 and most of its people are Inuit"),
]
GEO_QA = [
    ("What is the capital of Canada?", "Ottawa", ["Toronto", "Montreal", "Quebec City"], "Queen Victoria chose Ottawa as the capital in 1857."),
    ("Who chose Ottawa as the capital of Canada?", "Queen Victoria", ["Sir John A. Macdonald", "Samuel de Champlain", "King George V"], "She chose it in 1857."),
    ("How many provinces and territories does Canada have?", "Ten provinces and three territories", ["Twelve provinces and one territory",
     "Nine provinces and four territories", "Thirteen provinces"], "There are five regions."),
    ("What are Canada’s five regions?", "The Atlantic provinces, Central Canada, the Prairie provinces, the West Coast and the North", ["The East, the West, the North, the South and the Centre",
     "Ontario, Quebec, the Maritimes, the Prairies and the Arctic only", "Atlantic, Pacific, Arctic, Prairie and Lakes"], "Each region has its own geography and history."),
    ("Which three oceans border Canada?", "The Pacific, the Atlantic and the Arctic", ["The Pacific, the Indian and the Arctic", "The Atlantic, the Indian and the Southern",
     "The Arctic, the Southern and the Pacific"], "This is the meaning of the motto ‘from sea to sea’."),
    ("Which country is Canada’s only land neighbour?", "The United States", ["Mexico", "Greenland", "Russia"], "Canada is the second-largest country in the world by area."),
    ("Where do more than half of Canadians live?", "In Central Canada (Ontario and Quebec)", ["In the Prairie provinces", "In the North", "In the Atlantic provinces"],
     "Most Canadians live in cities near the southern border."),
    ("What is Canada’s highest mountain?", "Mount Logan, in Yukon", ["Mount Robson, in British Columbia", "Mont Tremblant, in Quebec", "Mount Columbia, in Alberta"],
     "Mount Logan is 5,959 metres high."),
    ("Which is the longest river in Canada?", "The Mackenzie River", ["The St. Lawrence River", "The Fraser River", "The Red River"], "It flows through the Northwest Territories to the Arctic Ocean."),
    ("Which region is sometimes called the ‘Land of the Midnight Sun’?", "The North", ["The Atlantic provinces", "Central Canada", "The West Coast"],
     "In summer the sun can shine for almost 24 hours a day."),
    ("Which province is the most populous?", "Ontario", ["Quebec", "British Columbia", "Alberta"], "More than one-third of Canadians live in Ontario."),
    ("What is the largest city in Canada?", "Toronto", ["Montreal", "Vancouver", "Ottawa"], "Toronto is also the capital of Ontario."),
    ("Which body of water has the highest tides in the world?", "The Bay of Fundy", ["Hudson Bay", "Lake Superior", "The Strait of Georgia"],
     "It lies between New Brunswick and Nova Scotia."),
    ("Where is Canada’s first national park?", "Banff, in Alberta", ["Jasper, in British Columbia", "Algonquin, in Ontario", "Gros Morne, in Newfoundland"],
     "It was founded in 1885."),
]
GEO_TF = [
    "the capital of Canada is [Ottawa|Toronto|Montreal|Quebec City]",
    "Queen Victoria chose Ottawa as the capital in [1857|1867|1759|1901]",
    "Canada has ten provinces and [three|two|four|five] territories",
    "the smallest province is [Prince Edward Island|Nova Scotia|New Brunswick|Newfoundland and Labrador]",
    "Canada’s highest mountain is [Mount Logan|Mount Robson|Mount Columbia|Mont Tremblant]",
    "the longest river in Canada is the [Mackenzie|St. Lawrence|Fraser|Red] River",
    "the highest tides in the world are in the [Bay of Fundy|Strait of Georgia|Hudson Bay|Gulf of St. Lawrence]",
    "Canada’s first national park is [Banff|Jasper|Algonquin|Gros Morne]",
    "the most populous province is [Ontario|Quebec|British Columbia|Alberta]",
    "the Prairie provinces are Manitoba, Saskatchewan and [Alberta|Ontario|British Columbia|Quebec]",
    "Canada is the [second-largest|largest|fifth-largest|tenth-largest] country in the world by area",
    ("Canada is bordered by three oceans.", "Canada is bordered by only one ocean."),
    ("Most Canadians live in cities in the south of the country.", "Most Canadians live in the North."),
    ("The Great Lakes are in Central Canada.", "The Great Lakes are in the Atlantic provinces."),
    ("The Rocky Mountains are in Alberta and British Columbia.", "The Rocky Mountains are in Nova Scotia and New Brunswick."),
]

G_CITY = {
    "a city in Ontario": ["Toronto", "Ottawa", "Hamilton", "London", "Kingston", "Windsor", "Sudbury", "Thunder Bay", "Mississauga"],
    "a city in Quebec": ["Montreal", "Quebec City", "Gatineau", "Sherbrooke", "Trois-Rivières", "Saguenay", "Laval"],
    "a city in British Columbia": ["Vancouver", "Victoria", "Kelowna", "Kamloops", "Prince George", "Nanaimo", "Surrey"],
    "a city in Alberta": ["Calgary", "Edmonton", "Red Deer", "Lethbridge", "Medicine Hat", "Fort McMurray"],
    "a city in Saskatchewan": ["Regina", "Saskatoon", "Moose Jaw", "Prince Albert"],
    "a city in Manitoba": ["Winnipeg", "Brandon", "Thompson", "Steinbach"],
    "a city in Nova Scotia": ["Halifax", "Truro", "Lunenburg", "Yarmouth"],
    "a city in New Brunswick": ["Fredericton", "Saint John", "Moncton", "Bathurst", "Edmundston"],
    "a city in Newfoundland and Labrador": ["St. John’s", "Corner Brook", "Gander", "Happy Valley-Goose Bay"],
}
G_LAND = {
    "a feature of the North": ["the Arctic tundra", "the midnight sun in summer", "permafrost", "the Mackenzie River", "Mount Logan"],
    "a feature of the Prairie provinces": ["wheat fields", "fertile farmland", "oil and gas in Alberta", "potash in Saskatchewan", "the Red River"],
    "a feature of the Atlantic provinces": ["the Bay of Fundy", "the Confederation Bridge", "the Cabot Trail", "the Grand Banks fishery", "Signal Hill"],
    "a feature of Central Canada": ["the Great Lakes", "the St. Lawrence River", "Niagara Falls", "the Parliament Buildings", "Montreal’s Old Port"],
    "a feature of the West Coast": ["the Pacific Ocean", "the Coast Mountains", "temperate rainforests", "the port of Vancouver", "Vancouver Island"],
}
PROV2 = PROV + [
    ("Prince Edward Island", "is linked to New Brunswick by the 13-km Confederation Bridge"),
    ("Prince Edward Island", "hosted the Charlottetown Conference of 1864"),
    ("Newfoundland and Labrador", "has St. John’s, one of the oldest cities in North America"),
    ("Newfoundland and Labrador", "is known for its offshore oil and its fishery"),
    ("Nova Scotia", "is home to Pier 21, where many immigrants first arrived"),
    ("Nova Scotia", "is famous for its ‘Celtic’ and Gaelic music festivals"),
    ("New Brunswick", "is home to many Acadians and lies on the Bay of Fundy"),
    ("New Brunswick", "has forestry, agriculture and fishing as major industries"),
    ("Quebec", "has the city of Montreal, Canada’s second-largest city"),
    ("Quebec", "is home to the National Assembly in Quebec City"),
    ("Ontario", "is home to Niagara Falls and borders four of the five Great Lakes"),
    ("Ontario", "has Canada’s largest city, Toronto, and the national capital"),
    ("Manitoba", "has the Red River and the port of Churchill on Hudson Bay"),
    ("Saskatchewan", "has the world’s largest supply of potash"),
    ("Alberta", "has Banff, Canada’s first national park, created in 1885"),
    ("Alberta", "is known for cattle ranches and the Calgary Stampede"),
    ("British Columbia", "has Canada’s largest port and many forests"),
    ("British Columbia", "has a large Asian community and Chinatown in Vancouver"),
    ("Yukon", "has the coldest temperature ever recorded in Canada"),
    ("the Northwest Territories", "has a population that is about half Aboriginal"),
    ("Nunavut", "has its capital at Iqaluit, on Baffin Island"),
]


def cap_maker(R, lv):
    p, c = R.choice(CAPS)
    if R.random() < 0.5:
        w = [x[1] for x in CAPS if x[1] != c]
        R.shuffle(w)
        big = {"Ontario": ["Ottawa", "Hamilton"], "Quebec": ["Montreal"], "British Columbia": ["Vancouver"], "Alberta": ["Calgary"],
               "Saskatchewan": ["Saskatoon"], "Nova Scotia": ["Sydney"], "New Brunswick": ["Saint John", "Moncton"]}.get(p, [])
        opts = (big + w)[:3]
        return item("What is the capital of %s?" % p, c, opts, "The capital of %s is %s." % (p, c))
    w = [x[0] for x in CAPS if x[0] != p]
    R.shuffle(w)
    return item("%s is the capital of which province or territory?" % c, p, w[:3], "%s is the capital of %s." % (c, p))


def region_maker(R, lv):
    p, r = R.choice(REGION)
    w = [x for x in ("the Atlantic provinces", "Central Canada", "the Prairie provinces", "the West Coast", "the North") if x != r]
    R.shuffle(w)
    cp = lambda t: t[:1].upper() + t[1:]
    return item("In which region of Canada is %s?" % p, cp(r), [cp(x) for x in w[:3]], "%s is in %s." % (cp(p), r))


UNITS = [
    U("who-we-are", 1, "Who We Are: Canadian Citizenship Test Practice", "Who We Are",
      "Canadian citizenship test practice on Aboriginal peoples, English and French, the Acadians and Quebecers, multiculturalism, religion and the values that unite Canadians.",
      "Two official languages, many cultures", "First Nations, Inuit and Métis, English and French speakers, the Acadians and Québécois, diversity, and the values Canadians share.",
      "Who Canadians are: Aboriginal peoples, English and French, and a diverse society",
      ["Canada has <b>three founding peoples</b>: Aboriginal, French and British. Aboriginal peoples are First Nations, Inuit and Métis.",
       "Canada has <b>two official languages</b>, English and French. <b>New Brunswick</b> is the only officially bilingual province.",
       "Canadians come from many backgrounds; <b>multiculturalism</b> and shared values (freedom, democracy, the rule of law, human rights) unite them."],
      [("Which province is officially bilingual?", ["Quebec’s official language is French", "New Brunswick gives English and French equal status"], "New Brunswick")],
      ["Thinking Quebec is officially bilingual; its official language is French.", "Thinking the Métis are Inuit; they are a distinct people.",
       "Thinking multiculturalism means giving up Canadian values; everyone shares the same laws and values."],
      [("Do I need to speak French to become a citizen?", "No. Adults aged 18 to 54 must show they can speak and listen in English or French at a basic level."),
       ("What are the National Day for Truth and Reconciliation and National Indigenous Peoples Day?", "30 September remembers the children of residential schools; 21 June celebrates First Nations, Inuit and Métis peoples.")],
      dict(qa=WHO_QA, tf=WHO_TF, topic="Canadian identity", w_roman=4, w_count=2),
      [(22, C.pairs(px(WHO_PAIRS), "Who or what are %s?", "What term describes this: %s?", "%s: %s."))] + grp(G_WHO, 16, 10) + [(12, C.one_of({k: v for k, v in G_PEOPLES.items() if k != "an Aboriginal language"})),
       (8, C.odd_out({k: v for k, v in G_PEOPLES.items() if k != "an Aboriginal language"}))]),
    U("canadian-symbols", 2, "Canadian Symbols: Canadian Citizenship Test Practice", "Canadian Symbols",
      "Canadian citizenship test practice on the Crown, the flag, the maple leaf and beaver, the coat of arms and motto, the national anthem, the Parliament Buildings, national holidays, sports and honours.",
      "Red and white, from sea to sea", "The Crown, the flag (1965), the beaver, ‘O Canada’, the motto, the Peace Tower, hockey and lacrosse, the Order of Canada and holidays.",
      "Canadian symbols, holidays and honours",
      ["Learn the <b>main symbols</b>: the Crown, the maple leaf flag (first raised in <b>1965</b>), the beaver, the coat of arms with the motto <b>A mari usque ad mare</b>.",
       "<b>‘O Canada’</b> is the national anthem (1980); <b>‘God Save the King’</b> is the royal anthem. The official colours are <b>red and white</b>.",
       "Sports: <b>hockey</b> (winter) and <b>lacrosse</b> (summer). Honours: the <b>Order of Canada</b> and the <b>Victoria Cross</b>."],
      [("When is Canada Day?", ["It marks Confederation in 1867", "Confederation was on 1 July"], "1 July")],
      ["Mixing up the national anthem (‘O Canada’) and the royal anthem (‘God Save the King’).", "Thinking the flag dates from 1867; it was adopted in 1965.",
       "Mixing up the Stanley Cup (hockey) and the Grey Cup (Canadian football)."],
      [("Do I need to know the words of ‘O Canada’?", "It is good to know them. At the citizenship ceremony, new citizens sing the national anthem."),
       ("Why does Canada have a King?", "Canada is a constitutional monarchy; the Crown is a symbol of the state and of government.")],
      dict(qa=SYM_QA, tf=SYM_TF, topic="Canadian symbols", w_roman=4, w_count=2),
      [(22, C.pairs(px(SYM_PAIRS), "What is %s?", "Which symbol is this: %s?", "%s %s.")),
       (16, C.pairs([(a, b, "x") for a, b in HOLI], "When is %s?", "Which holiday is on %s?", "%s is on %s."))] + grp(G_SYM, 16, 10)),
    U("canadas-economy", 3, "Canada’s Economy: Canadian Citizenship Test Practice", "Canada’s Economy",
      "Canadian citizenship test practice on service, manufacturing and natural resource industries, trade with the United States, the G7, free trade agreements and the Canadian dollar.",
      "Most Canadians work in services", "Three types of industry, trade with the United States, the G7, CUSMA and other agreements, the Bank of Canada and the Royal Canadian Mint.",
      "Canada’s economy: industries, trade and international ties",
      ["Know the <b>three types of industry</b>: service (most jobs), manufacturing and natural resources (forestry, fishing, agriculture, mining, energy).",
       "The <b>United States</b> is Canada’s largest trading partner; more than three-quarters of exports go there. Canada is a member of the <b>G7</b>.",
       "The <b>Bank of Canada</b> issues bank notes; the <b>Royal Canadian Mint</b> makes the coins."],
      [("A nurse, a bank teller and a tour guide all work in which type of industry?", ["They provide services, not goods", "Health care, banking and tourism are services"], "Service industries")],
      ["Thinking most Canadians work in natural resources; most work in services.", "Mixing up the Bank of Canada (notes) and the Royal Canadian Mint (coins).",
       "Thinking Canada’s largest trading partner is China; it is the United States."],
      [("Why is the economy in the citizenship test?", "Knowing how Canadians earn a living and trade with the world helps you understand the country and its regions."),
       ("Is NAFTA still in force?", "NAFTA was replaced in 2020 by the Canada–United States–Mexico Agreement (CUSMA).")],
      dict(qa=ECO_QA, tf=ECO_TF, topic="Canada’s economy", w_roman=3, w_count=2),
      [(22, C.pairs(px(ECO_PAIRS), "What is true of %s?", "Which is described here: %s?", "%s %s."))] + grp(G_ECO, 24, 14) + grp(G_TRADE, 12, 6)),
    U("canadas-regions", 4, "Canada’s Regions: Canadian Citizenship Test Practice", "Canada’s Regions",
      "Canadian citizenship test practice on Canada’s five regions, the ten provinces and three territories and their capitals, Ottawa, geography and the main features of each province.",
      "Five regions, 10 provinces, 3 territories", "The Atlantic provinces, Central Canada, the Prairies, the West Coast and the North, the capitals, Ottawa, and key facts about each province.",
      "Canada’s regions, provinces, territories and capitals",
      ["Canada has <b>five regions</b>: the Atlantic provinces, Central Canada, the Prairie provinces, the West Coast and the North.",
       "Learn the <b>capitals</b>. Some are not the biggest city: Victoria (not Vancouver), Quebec City (not Montreal), Regina (not Saskatoon), Edmonton (not Calgary).",
       "Ottawa is the national capital, chosen by <b>Queen Victoria in 1857</b>. Canada is bordered by <b>three oceans</b>."],
      [("What is the capital of British Columbia?", ["Vancouver is the largest city", "The capital is on Vancouver Island"], "Victoria")],
      ["Thinking Vancouver is the capital of British Columbia; it is Victoria.", "Thinking Toronto is the capital of Canada; it is Ottawa (Toronto is Ontario’s capital).",
       "Putting Manitoba in Central Canada; it is a Prairie province."],
      [("Will the test ask about my province?", "The real test can ask about the province or territory where you live, so learn its capital, its main industries and its history."),
       ("How big is Canada?", "Canada is the second-largest country in the world by area, bordered by the Pacific, Atlantic and Arctic Oceans.")],
      dict(qa=GEO_QA, tf=GEO_TF, topic="Canada’s geography", w_roman=3, w_count=2),
      [(14, cap_maker), (12, region_maker), (22, C.people([(a, b, "p") for a, b in PROV2], "Which province or territory %s?", "What is true of %s?"))]
      + grp(G_CITY, 18, 14) + grp(G_LAND, 14, 10)),
]
