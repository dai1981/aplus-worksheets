# -*- coding: utf-8 -*-
"""India Class 5 Maths, Maths Mela Chapter 7: Shapes and Patterns. Tiles that fit round a point, tangram, weaving patterns, growing patterns (own makers in in_c5_own.py)."""
from in_prim import unit, mod, rn, co, le
import in_c5_own as O

unit(5, "shapes-and-patterns", 7, "G", 7, "Shapes and Patterns", "Tiling, Tangram and Weaving", "shapes and patterns",
     "Shapes and patterns: shapes that cover a surface without gaps, making shapes from tangram pieces, and patterns in woven mats and baskets (summary of NCERT Maths Mela Class 5)",
     "Class 5 Shapes and Patterns worksheet (Maths Mela Chapter 7): tiles that fit, tangram pieces, mat weaving and growing patterns. 100 questions with answers.",
     "Tiles must fill the full turn at every corner.", "Look for the part that repeats.",
     "<ul><li>Tiles fit when their corners fill a full turn (360°) at every meeting point: 6 triangles, 4 squares or 3 hexagons.</li><li>The 7 tangram pieces make one square. Every shape made from all 7 has the <b>same area</b>.</li><li>In a woven mat each row repeats the row before, moved on by a step or two.</li></ul>",
     [('How many regular hexagons meet at a point?', ['Each corner is 120°', '3 × 120° = 360°'], '3'), ('The big tangram triangle covers 4 small ones. The square covers 2. How many small ones do both cover?', ['4 + 2'], '6')],
     [['Thinking all regular shapes tile', 'Regular pentagons and octagons leave gaps.'], ['Thinking the tangram cat is larger than the square', 'It uses the same 7 pieces, so the area is the same.'], ['Starting every row of a mat with the same colour', 'The pattern moves on from row to row.']],
     [('What is a tiling?', 'A pattern of shapes that covers a surface without gaps and without overlaps, like a floor or a brick wall.'), ('What is a tangram?', 'An old puzzle: a square cut into 5 triangles, 1 square and 1 parallelogram.'), ('What does weaving have to do with maths?', 'Every mat pattern is a rule for “over” and “under” that repeats. To design a mat you must count.')],
     [('Tiles round a point', [co(O.fit, 14), co(O.fit_fact, 6)]),
      ('Tangram pieces', [co(O.tangram, 20)]),
      ('Woven mats', [co(O.weave, 20)]),
      ('Growing patterns', [co(O.tile_grow, 20)]),
      ('Find the rule', [co(O.weave, 8), co(O.tangram, 6), co(O.fit, 6)])], 60507)
