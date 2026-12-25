# -*- coding: utf-8 -*-
"""India Class 5 Maths, Maths Mela Chapter 13: Animal Jumps. Multiples, factors, common multiples and common factors as jumps (own makers in in_c5_own.py)."""
from in_prim import unit, mod, rn, co, le
import in_c5_own as O

unit(5, "animal-jumps", 13, "N", 13, "Animal Jumps", "Factors, Multiples and Common Multiples", "factors and multiples",
     "Multiples and factors as equal jumps on the number line, common multiples and common factors, and using them in daily life (summary of NCERT Maths Mela Class 5)",
     "Class 5 Animal Jumps worksheet (Maths Mela Chapter 13): jumps on the number line, multiples, factors, common multiples and common factors. 100 questions with answers.",
     "Equal jumps from 0 land on the multiples.", "A jump that lands exactly is a factor.",
     "<ul><li>A frog that jumps 4 steps lands on 4, 8, 12, 16 …: the <b>multiples</b> of 4.</li><li>Jumps of 1, 2, 3, 4, 6 or 12 land exactly on 12: these are the <b>factors</b> of 12.</li><li>Where two animals both land, there is a <b>common multiple</b>.</li></ul>",
     [('A frog jumps 4 steps and a rabbit 6. Where do they first meet after 0?', ['Frog: 4, 8, 12, 16 …', 'Rabbit: 6, 12, 18 …'], 'at 12'), ('Find all factors of 20.', ['1 × 20, 2 × 10, 4 × 5'], '1, 2, 4, 5, 10, 20')],
     [['Mixing up factors and multiples', 'Factors of 12 are 12 or less. Multiples of 12 are 12 or more.'], ['Forgetting 1 and the number itself', 'Both are always factors.'], ['Always multiplying to find where they meet', '4 and 6 meet at 12, long before 24.']],
     [('How many multiples does a number have?', 'As many as you like. You can always jump once more. But a number has only a few factors.'), ('How do I find all factors?', 'Look for pairs: 1 × 24, 2 × 12, 3 × 8, 4 × 6. Stop when the pairs repeat.'), ('Where do common multiples help?', 'Whenever two things repeat: two buses, two bells, or packets of different sizes.')],
     [('Jump along the line', [co(O.jump, 20)]),
      ('Multiples', [co(O.mult_fact, 20)]),
      ('Factors', [co(O.only(O.factors5, "both|garlands", True), 20)]),
      ('Where do they meet?', [co(O.meet, 20)]),
      ('Garlands, jumps and boxes', [co(O.only(O.factors5, "both|garlands"), 10), co(O.meet, 5), co(O.jump, 5)])], 60513)
