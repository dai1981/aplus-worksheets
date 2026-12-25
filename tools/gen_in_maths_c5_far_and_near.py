# -*- coding: utf-8 -*-
"""India Class 5 Maths, Maths Mela Chapter 5: Far and Near. Converting mm, cm, m and km, feet and inches, comparing and journeys (own makers in in_c5_own.py)."""
from in_prim import unit, mod, rn, co, le
import in_prim
import in_c5_own as O

in_prim.ALLOW_IMPERIAL = True   # feet and inches are part of this chapter

unit(5, "far-and-near", 5, "M", 5, "Far and Near", "Length and Distance: mm, cm, m, km, Feet and Inches", "length and distance",
     "Length and distance: converting between mm, cm, m and km, using feet and inches from daily life, comparing distances and solving problems (summary of NCERT Maths Mela Class 5)",
     "Class 5 Far and Near worksheet (Maths Mela Chapter 5): converting km, m, cm and mm, feet and inches, comparing and journeys. 100 questions with answers.",
     "1 km = 1,000 m, 1 m = 100 cm, 1 cm = 10 mm.", "Change to the same unit, then compare.",
     "<ul><li>From a big unit to a small one: multiply. 3 km = 3 × 1,000 m.</li><li>From a small unit to a big one: see how many full groups there are. 2,450 m = 2 km 450 m.</li><li>Tailors and carpenters often use <b>feet</b> and <b>inches</b>: 1 foot = 12 inches.</li></ul>",
     [('Write 5 km 60 m in metres.', ['5 km = 5,000 m', '5,000 + 60'], '5,060 m'), ('Ravi is 4 feet 8 inches tall. How many inches is that?', ['4 × 12 = 48', '48 + 8'], '56 inches')],
     [['Writing 5 km 60 m as 560 m', '5 km are 5,000 m, so it is 5,060 m.'], ['Using 10 inches for a foot', 'A foot has 12 inches.'], ['Comparing 2 km with 900 m by the numbers 2 and 900', 'Change both to metres: 2,000 m and 900 m.']],
     [('Why do people in India use both metres and feet?', 'The metre is the official unit. Feet and inches are still used for the height of people, cloth, wood and rooms.'), ('How many steps make a kilometre?', 'A child’s step is about half a metre, so roughly 2,000 steps.'), ('How do I remember the conversions?', 'Kilo means thousand, centi means a hundredth and milli means a thousandth.')],
     [('Change the unit', [co(O.conv5, 20)]),
      ('Feet and inches', [co(O.feet, 20)]),
      ('Compare and order', [co(O.cmp5, 20)]),
      ('Journeys', [co(O.trip5, 20)]),
      ('Mixed bag', [co(O.conv5, 7), co(O.feet, 6), co(O.trip5, 7)])], 60505)
