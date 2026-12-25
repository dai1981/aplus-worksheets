# -*- coding: utf-8 -*-
"""
New Zealand food webs for the NZ science units (native forest, stream, rocky shore, estuary, high country).
Diets are simplified but true: tree wētā and looper caterpillars eat kawakawa, kererū eat tawa berries, longfin eels eat bullies and kōura,
snapper and crayfish eat kina, godwits eat worms, crabs and small cockles, swamp harriers (kāhu) hunt rabbits.
"""
import sci_foodweb as FW

NZW = {
    "nzforest": {"name": "native forest", "producers": ["kawakawa", "tawa tree"],
                 "eats": {"looper caterpillar": ["kawakawa"], "tree wētā": ["kawakawa"], "ship rat": ["tree wētā", "tawa tree"], "kererū": ["tawa tree"],
                          "grey warbler": ["looper caterpillar"], "ruru": ["grey warbler", "tree wētā"], "stoat": ["ship rat", "kererū"]}},
    "nzstream": {"name": "stony stream", "producers": ["algae", "waterweed"],
                 "eats": {"mayfly nymph": ["algae"], "water snail": ["algae", "waterweed"], "kōura": ["waterweed", "mayfly nymph"],
                          "whio": ["mayfly nymph"], "bully": ["mayfly nymph", "water snail"], "longfin eel": ["bully", "kōura"]}},
    "nzshore": {"name": "rocky shore", "producers": ["plankton algae", "seaweed"],
                "eats": {"mussel": ["plankton algae"], "kina": ["seaweed"], "pāua": ["seaweed"], "sea star": ["mussel", "pāua"],
                         "crayfish": ["kina", "mussel"], "snapper": ["kina"], "octopus": ["crayfish"], "fur seal": ["octopus"]}},
    "nzestuary": {"name": "muddy estuary", "producers": ["mud algae", "seagrass"],
                  "eats": {"cockle": ["mud algae"], "mud crab": ["mud algae"], "black swan": ["seagrass"], "oystercatcher": ["cockle"],
                           "godwit": ["cockle", "mud crab"], "flounder": ["mud crab"], "shag": ["flounder"]}},
    "nzhigh": {"name": "high-country valley", "producers": ["tussock", "snowberry"],
               "eats": {"grasshopper": ["tussock"], "rabbit": ["tussock"], "skink": ["grasshopper", "snowberry"], "kea": ["snowberry", "grasshopper"],
                        "ferret": ["rabbit"], "harrier hawk": ["rabbit", "skink"]}},
}
LAY = {
    "nzforest": {"kawakawa": (.22, 0), "tawa tree": (.76, 0), "looper caterpillar": (.18, 1), "tree wētā": (.52, 1), "kererū": (.9, 1),
                 "grey warbler": (.1, 2), "ship rat": (.64, 2), "ruru": (.34, 3), "stoat": (.82, 3)},
    "nzstream": {"algae": (.25, 0), "waterweed": (.76, 0), "mayfly nymph": (.18, 1), "water snail": (.55, 1), "whio": (.06, 2), "bully": (.4, 2),
                 "kōura": (.86, 2), "longfin eel": (.62, 3)},
    "nzshore": {"plankton algae": (.2, 0), "seaweed": (.75, 0), "mussel": (.28, 1), "kina": (.6, 1), "pāua": (.95, 1), "sea star": (.07, 2),
                "crayfish": (.44, 2), "snapper": (.72, 2), "octopus": (.44, 3), "fur seal": (.44, 4)},
    "nzestuary": {"mud algae": (.3, 0), "seagrass": (.86, 0), "cockle": (.15, 1), "mud crab": (.52, 1), "black swan": (.88, 1),
                  "oystercatcher": (.1, 2), "godwit": (.4, 2), "flounder": (.72, 2), "shag": (.72, 3)},
    "nzhigh": {"tussock": (.3, 0), "snowberry": (.82, 0), "rabbit": (.15, 1), "grasshopper": (.52, 1), "ferret": (.05, 2), "skink": (.55, 2),
               "kea": (.92, 2), "harrier hawk": (.32, 3)},
}
MASS = {"kawakawa", "algae", "waterweed", "plankton algae", "seaweed", "mud algae", "seagrass", "tussock"}
PLANTS = MASS | {"tawa tree", "snowberry"}
SAME = {"tree wētā", "kererū", "ruru", "kōura", "whio", "kina", "pāua", "snapper", "crayfish", "flounder", "kea"}
PLUR = {"tawa tree": "tawa trees", "snowberry": "snowberries", "bully": "bullies", "mayfly nymph": "mayfly nymphs", "octopus": "octopuses"}


def add():
    FW.WEBS.update(NZW)
    FW.LAYOUT.update(LAY)
    FW.PLANTS |= PLANTS
    for m in MASS:
        FW.ART[m] = ""
        FW.PLURAL[m] = m
    for m in SAME:
        FW.PLURAL[m] = m
    FW.PLURAL.update(PLUR)


NAMES = sorted(NZW)
