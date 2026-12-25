# -*- coding: utf-8 -*-
"""India Class 5 Maths, Maths Mela Chapter 3: Angles as Turns. Quarter and half turns, clock hands, compass directions, acute, right and obtuse angles (own makers in in_c5_own.py)."""
from in_prim import unit, mod, rn, co, le
import in_c5_own as O

unit(5, "angles-as-turns", 3, "G", 3, "Angles as Turns", "Turns, Right, Acute and Obtuse Angles", "angles",
     "Angles as a measure of turn: quarter, half and full turns, right angles as quarter turns, and acute, right, obtuse and straight angles in the surroundings (summary of NCERT Maths Mela Class 5)",
     "Class 5 Angles as Turns worksheet (Maths Mela Chapter 3): turns of clock hands, wheels and people, and acute, right and obtuse angles. 100 questions with answers.",
     "An angle tells how far something turns.", "A quarter turn is a right angle, 90°.",
     "<ul><li>A quarter turn is a <b>right angle</b> (90°), half a turn is a <b>straight angle</b> (180°), a full turn is 360°.</li><li><b>Acute</b>: less than a quarter turn. <b>Obtuse</b>: more than a quarter turn, but less than half a turn.</li><li>The length of the arms does not matter. Only the opening counts.</li></ul>",
     [('The minute hand goes from 12 to 3. How far does it turn?', ['3 of the 12 numbers', '3/12 = 1/4'], 'a quarter turn, 90°'), ('The clock shows 4 o’clock. Is the angle between the hands acute or obtuse?', ['From one number to the next is 30°', '4 × 30° = 120°, more than 90°'], 'obtuse')],
     [['Thinking that longer arms make a greater angle', 'Look only at the opening.'], ['Calling every corner a right angle', 'Test it with the corner of a page.'], ['Turning the wrong way', 'Clockwise goes the way the hands of a clock go.']],
     [('How can a child check a right angle without tools?', 'Fold any piece of paper twice, fold on fold. The corner is a right angle.'), ('Does Class 5 need a protractor?', 'The chapter is about turns and about comparing angles with a right angle. Measuring with a protractor comes in the next classes.'), ('Why does a full turn have 360 degrees?', 'It is a very old custom. 360 can be divided by many numbers, so halves, quarters, thirds and sixths of a turn are whole numbers.')],
     [('Name the angle', [co(O.turn_name, 20)]),
      ('Compare angles', [co(O.turn_which, 20)]),
      ('Clocks and wheels', [co(O.clock_turn, 12), co(O.wheel, 8)]),
      ('Turn and face', [co(O.face, 20)]),
      ('Think about turns', [co(O.turn_fact, 10), co(O.turn_add, 10)])], 60503)
