# -*- coding: utf-8 -*-
"""India Class 5 Maths, Maths Mela Chapter 14: Maps and Locations. Directions, reading a map of squares, finding the way, map symbols (own makers in in_c5_own.py)."""
from in_prim import unit, mod, rn, co, le
import in_c5_own as O

unit(5, "maps-and-locations", 14, "G", 14, "Maps and Locations", "Directions, Map Symbols and Finding the Way", "maps",
     "Maps and locations: the view from above, the four main and four in-between directions, map symbols, describing a way and finding distances on a map (summary of NCERT Maths Mela Class 5)",
     "Class 5 Maps and Locations worksheet (Maths Mela Chapter 14): eight directions, reading a map, finding the way and map symbols. 100 questions with answers.",
     "Find north first, then read the map.", "North is up, south is down, east is right, west is left.",
     "<ul><li>Between the four main directions lie <b>north-east, south-east, south-west</b> and <b>north-west</b>.</li><li>A map shows a place <b>from above</b>. The key explains the symbols.</li><li>“East <b>of</b> the well” means: stand at the well and look east.</li></ul>",
     [('The school is 3 squares east and 2 squares north of the well. Each square is 100 m. How long is the way along the squares?', ['3 + 2 = 5 squares', '5 × 100 m'], '500 m'), ('You face north and turn right. Where do you look?', ['Clockwise: north, east'], 'east')],
     [['Mixing up “from” and “to”', 'Stand at the place that comes after “from” or “of”.'], ['Thinking north is where you are looking', 'North stays where it is when you turn.'], ['Writing east-north', 'North or south comes first: north-east.']],
     [('How can I find north without a compass?', 'In the morning stretch your right arm towards the rising sun, the east. Then you look north.'), ('Why is a map not the same as a picture?', 'A map shows only what is useful, seen from above and made smaller, with symbols.'), ('Which map can a family draw at home?', 'The way from home to school with a north arrow, a few symbols and a key.')],
     [('Which direction?', [co(O.direction, 20)]),
      ('Read the map', [co(O.only(O.map_way, "In which direction|Which place"), 20)]),
      ('Describe the way', [co(O.only(O.map_way, "Which way"), 20)]),
      ('How far is it?', [co(O.only(O.map_way, "shortest way"), 20)]),
      ('Out with the map', [co(O.map_way, 13), co(O.direction, 7)])], 60514)
