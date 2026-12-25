# -*- coding: utf-8 -*-
"""India Class 5 Maths, Maths Mela Chapter 8: Weight and Capacity. Converting kg and g, L and mL, balances, the 100 g challenge and daily life (own makers in in_c5_own.py)."""
from in_prim import unit, mod, rn, co, le
import in_c5_own as O

unit(5, "weight-and-capacity", 8, "M", 8, "Weight and Capacity", "Kilograms, Grams, Litres and Millilitres", "weight and capacity",
     "Weight and capacity: estimating, converting between kg and g and between L and mL, using standard weights, and solving problems from daily life (summary of NCERT Maths Mela Class 5)",
     "Class 5 Weight and Capacity worksheet (Maths Mela Chapter 8): kg and g, L and mL, balances, the 100 g challenge and market sums. 100 questions with answers.",
     "1 kg = 1,000 g and 1 L = 1,000 mL.", "Half a kilogram is 500 g, a quarter is 250 g.",
     "<ul><li>1 kg = 1,000 g, 1 L = 1,000 mL. For heavy loads: 1 quintal = 100 kg.</li><li>3,250 g = 3 kg 250 g, and 2 L 40 mL = 2,040 mL.</li><li>When a balance is level, both pans carry the same.</li></ul>",
     [('How many grams are 4 kg 75 g?', ['4 × 1,000 = 4,000', '4,000 + 75'], '4,075 g'), ('How many cups of 200 mL fill a jug of 1 L?', ['1 L = 1,000 mL', '1,000 ÷ 200'], '5 cups')],
     [['Writing 4 kg 75 g as 475 g', '4 kg are 4,000 g, so it is 4,075 g.'], ['Thinking a bigger thing is always heavier', 'A pillow is bigger than a brick, but lighter.'], ['Subtracting grams from kilograms at once', 'Change both to grams first.']],
     [('What weighs about 100 g?', 'Two eggs, a small bar of soap or a cup of rice.'), ('What is a quintal?', '100 kilograms. Farmers in India sell grain, onions and sugar cane by the quintal.'), ('Which iron weights does a shopkeeper need?', 'With 50 g, 100 g, 200 g, 200 g, 500 g and 1 kg every mass from 50 g to 2 kg in steps of 50 g can be weighed.')],
     [('Change the unit', [co(O.conv_w, 20)]),
      ('Estimate, and the 100 g challenge', [co(O.about_w, 10), co(O.hundred, 10)]),
      ('On the balance', [co(O.weights, 20)]),
      ('Market and kitchen', [co(O.story_w, 20)]),
      ('Mixed bag', [co(O.conv_w, 6), co(O.story_w, 8), co(O.hundred, 6)])], 60508)
