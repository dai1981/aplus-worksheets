# -*- coding: utf-8 -*-
"""
Local names for the capitalization / comma units of the US ELA generators (ela_g1a, g2a, g3b, g4b), used by ca_ela and ph_ela.
Replacing names in the finished text is not enough here: these units also print the names in small letters ("we went to chicago").
use("ca") / use("ph") puts the local lists into the modules (same length and order, so the seeds give the same questions).
"""
import re
import ela_g1a
import ela_g2a
import ela_g3b
import ela_g4b

L = {
    "ca": {
        "town1": ["Manitoba", "Alberta", "Winnipeg", "Halifax", "Calgary", "Quebec", "Yukon", "Ontario", "Toronto", "Ottawa"],
        "city": ["Winnipeg", "Halifax", "Calgary", "Toronto", "Ottawa"], "prov": ["Manitoba", "Alberta", "Quebec", "Saskatchewan", "Ontario"],
        "holi": ["Thanksgiving", "Halloween", "Earth Day", "Labour Day", "Victoria Day", "Valentine’s Day", "Mother’s Day", "Father’s Day",
                 "New Year’s Day", "Family Day", "Canada Day", "Arbor Day"],
        "town": ["Alberta", "Manitoba", "Quebec", "Ottawa", "Halifax", "Toronto", "Mexico", "Sudbury", "Japan", "Saskatchewan", "Winnipeg", "Vancouver"],
        "land": ["Lake Erie", "the Rocky Mountains", "the Pacific Ocean", "Niagara Falls", "the St. Lawrence River", "Algonquin Park", "the Confederation Bridge"],
        "street": ["Main Street", "Oak Street", "Pine Hill School", "Maple Street", "Riverview School"],
        "proper": {"chicago": ("we went to ottawa last summer.", "ottawa", "Ottawa"), "texas": ("my cousin lives in alberta.", "alberta", "Alberta"),
                   "michigan": ("we swam in lake huron.", "huron", "Huron"), "ohio": ("dad grew up in manitoba.", "manitoba", "Manitoba"),
                   "fourth of july": ("we watched fireworks on the first of july.", "july", "July"), "canada": ("my pen pal lives in japan.", "japan", "Japan"),
                   "hudson": ("we sailed on the ottawa river.", "ottawa", "Ottawa"), "florida": ("my uncle works in hamilton.", "hamilton", "Hamilton"),
                   "nevada": ("we drove across saskatchewan in the summer.", "saskatchewan", "Saskatchewan"), "boston": ("my aunt teaches in halifax.", "halifax", "Halifax"),
                   "oregon": ("we moved to kingston in the fall.", "kingston", "Kingston"), "george": ("my class read about terry fox.", "terry", "Terry"),
                   "spanish": ("my friend speaks punjabi at home.", "punjabi", "Punjabi")},
        "places": [("Edmonton", "Alberta"), ("Regina", "Saskatchewan"), ("Vancouver", "British Columbia"), ("Halifax", "Nova Scotia"), ("Winnipeg", "Manitoba"),
                   ("Ottawa", "Ontario"), ("Fredericton", "New Brunswick"), ("Montreal", "Quebec"), ("Charlottetown", "Prince Edward Island"), ("Whitehorse", "Yukon"),
                   ("Iqaluit", "Nunavut"), ("Yellowknife", "Northwest Territories"), ("Sudbury", "Ontario"), ("Saskatoon", "Saskatchewan"), ("Kingston", "Ontario"),
                   ("Calgary", "Alberta"), ("Kelowna", "British Columbia"), ("Brandon", "Manitoba"), ("Moncton", "New Brunswick"), ("Kenora", "Ontario")],
        "caps": {"Grand Canyon": "We visited [Niagara Falls] with my {aunt}.", "Civil War": "We learned about the [First World War] in {history} class.",
                 "speaks [Spanish]": "My grandma speaks [Tagalog] and [English].", "Mississippi": "The [St. Lawrence River] flows into the [Atlantic Ocean].",
                 "Independence Day": "We celebrate [Canada Day] in the {summer}.", "Abraham": "We read a book about [Terry Fox] for our {project}.",
                 "Museum of Natural": "Our {class} visited the [Royal Ontario Museum].", "Tahoe": "[Uncle Ray] took us fishing at [Lake Nipissing].",
                 "White House": "The {mayor} gave a speech at the [Halifax Citadel].", "President Lincoln": "[Terry Fox] ran a long {marathon}.",
                 "Seattle": "My {cousin} moved to [Calgary, Alberta].", "Super Bowl": "We watched the [Stanley Cup Finals] on {television}.",
                 "Thanksgiving": "[Thanksgiving] is on the second [Monday] in [October].", "Statue of Liberty": "The [CN Tower] stands near the shore of [Lake Ontario].",
                 "Little League": "Our {team} won the [Ottawa Valley] {championship}.", "Lincoln Elementary": "My {sister} goes to [Maple Grove Public School].",
                 "Golden Gate": "We drove across the [Confederation Bridge] to [Prince Edward Island].", "Boy Scouts": "The [Girl Guides] planted {trees} in the {park}.",
                 "Liberty Bell": "The [Peace Tower] is in [Ottawa].", "Senator": "Our {class} wrote letters to [Mayor Lopez].",
                 "Iowa": "[Grandpa Joe] grew up on a {farm} in [Saskatchewan].", "Yellowstone": "We hiked in [Banff National Park] last {summer}.",
                 "Martin Luther": "[Family Day] is in [February].", "Hoover": "The [Rideau Canal] runs from [Ottawa] to [Kingston].", "Memorial Day": "Our {town} has a parade on [Victoria Day]."}},
    "ph": {
        "holi": ["Thanksgiving", "Halloween", "Earth Day", "Labor Day", "Rizal Day", "Valentine’s Day", "Mother’s Day", "Father’s Day",
                 "New Year’s Day", "Bonifacio Day", "Independence Day", "Arbor Day"],
        "town": ["Cebu", "Bohol", "Palawan", "Manila", "Davao", "Baguio", "Korea", "Iloilo", "Japan", "Batangas", "Laguna", "Vigan"],
        "land": ["Taal Lake", "the Cordillera Mountains", "the Pacific Ocean", "Mayon Volcano", "the Cagayan River", "Rizal Park", "the San Juanico Bridge"],
        "street": ["Mabini Street", "Rizal Street", "Bonifacio School", "Luna Street", "San Jose School"],
        "proper": {"chicago": ("we went to cebu last summer.", "cebu", "Cebu"), "texas": ("my cousin lives in bohol.", "bohol", "Bohol"),
                   "michigan": ("we rode a boat on taal lake.", "taal", "Taal"), "ohio": ("dad grew up in laguna.", "laguna", "Laguna"),
                   "fourth of july": ("we watched fireworks in december.", "december", "December"), "canada": ("my pen pal lives in japan.", "japan", "Japan"),
                   "hudson": ("we rode a ferry on the pasig river.", "pasig", "Pasig"), "florida": ("my uncle works in palawan.", "palawan", "Palawan"),
                   "nevada": ("we drove across luzon in the summer.", "luzon", "Luzon"), "boston": ("my aunt teaches in iloilo.", "iloilo", "Iloilo"),
                   "oregon": ("we moved to baguio last year.", "baguio", "Baguio"), "george": ("my class read about jose rizal.", "jose", "Jose"),
                   "spanish": ("my friend speaks cebuano at home.", "cebuano", "Cebuano"), "rocky": ("we saw the hills from marikina city.", "marikina", "Marikina"),
                   "january": ("the heavy rain came in august.", "august", "August"), "mexico": ("grandma was born in vigan.", "vigan", "Vigan")},
        "places": [("Vigan", "Ilocos Sur"), ("Tagaytay", "Cavite"), ("Bacolod", "Negros Occidental"), ("Legazpi", "Albay"), ("Dumaguete", "Negros Oriental"),
                   ("Naga", "Camarines Sur"), ("Tagbilaran", "Bohol"), ("Lipa", "Batangas"), ("Calamba", "Laguna"), ("Baguio", "Benguet"),
                   ("Roxas City", "Capiz"), ("Tacloban", "Leyte"), ("Laoag", "Ilocos Norte"), ("Antipolo", "Rizal"), ("Malolos", "Bulacan"),
                   ("Balanga", "Bataan"), ("Digos", "Davao del Sur"), ("Lucena", "Quezon"), ("Surigao City", "Surigao del Norte"), ("Olongapo", "Zambales")],
        "caps": {"Grand Canyon": "We visited [Mayon Volcano] with my {aunt}.", "Civil War": "We learned about the [Philippine Revolution] in {history} class.",
                 "speaks [Spanish]": "My grandma speaks [Cebuano] and [English].", "Mississippi": "The [Cagayan River] flows into the [Babuyan Channel].",
                 "Independence Day": "We celebrate [Independence Day] with the whole {town}.", "Rocky": "The [Cordillera Mountains] are cool in the dry {season}.",
                 "Abraham": "We read a book about [Andres Bonifacio] for our {project}.", "Museum of Natural": "Our {class} visited the [National Museum].",
                 "Tahoe": "[Uncle Ray] took us fishing at [Taal Lake].", "White House": "The {president} works in [Malacañang Palace].",
                 "President Lincoln": "[Jose Rizal] wrote two famous {novels}.", "Seattle": "My {cousin} moved to [Vigan, Ilocos Sur].",
                 "Super Bowl": "We watched the [PBA Finals] on {television}.", "Thanksgiving": "[Rizal Day] is at the end of [December].",
                 "Statue of Liberty": "The [Rizal Monument] stands in [Rizal Park].", "Little League": "Our {team} won the [Barangay Cup] {championship}.",
                 "Lincoln Elementary": "My {sister} goes to [Mabini Elementary School].", "Golden Gate": "We drove across the [San Juanico Bridge] to [Leyte].",
                 "Main Street": "The {store} on [Mabini Street] sells {bikes}.",
                 "Liberty Bell": "The [Chocolate Hills] are in [Bohol].", "Iowa": "[Grandpa Joe] grew up on a {farm} in [Nueva Ecija].",
                 "Yellowstone": "We hiked in [Mount Pulag National Park] last {summer}.", "Martin Luther": "[National Heroes Day] is in [August].",
                 "Hoover": "The [Banaue Rice Terraces] are in [Ifugao].", "Memorial Day": "Our {town} has a parade on [Bonifacio Day]."}},
}
KIND = {"ca": {"Labor Day": "Labour Day", "Denver": "Winnipeg", "Atlanta": "Fredericton", "Oregon": "Manitoba", "Maine": "Quebec", "Mississippi River": "Ottawa River"},
        "ph": {"Labor Day": "Rizal Day", "Denver": "Baguio", "Atlanta": "Iloilo", "Oregon": "Laguna", "Maine": "Batangas", "Mississippi River": "Pasig River"}}
_O = {"kind": list(ela_g3b.KIND3), "cat": dict(ela_g1a.CAT_EX), "proper": list(ela_g3b.PROPER), "caps": list(ela_g4b.CAPS)}


def use(cc):
    d = L[cc]
    if "town1" in d:
        ela_g1a.TOWNS = d["town1"]
        c = {k: v for k, v in _O["cat"].items()}
        c["city"], c["state"] = d["city"], d["prov"]
        ela_g1a.CAT_EX = c
    g = ela_g2a
    g.HOLI, g.TOWNS, g.LANDMARK, g.STREETS = d["holi"], d["town"], d["land"], d["street"]
    g.PLACE = d["town"] + d["land"][:5] + d["street"][:2] + [d["land"][5], d["street"][2], d["land"][6]]
    ela_g3b.PLACES = d["places"]
    ela_g3b.PROPER = [next((v for k, v in d["proper"].items() if re.search(r"\b%s\b" % k, r[0])), r) for r in _O["proper"]]
    ela_g4b.CAPS = [next((v for k, v in d["caps"].items() if k in s), s) for s in _O["caps"]]
    ela_g3b.KIND3 = [(KIND[cc].get(w, w), k) for w, k in _O["kind"]]
