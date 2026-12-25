# -*- coding: utf-8 -*-
"""India Class 3 Maths, Maths Mela Chapter 14: The Surajkund Fair (Symmetry, Patterns and Tiling)
The 2026-27 syllabus: symmetrical and asymmetrical shapes, completing the other half, patterns in cloth, tiles and rangoli, tessellation
(own makers in in_c3_own.py, UK Years 2 and 4 and Ontario Grade 3 set makers)."""
from in_prim import unit, mod, rn, co, le
import in_c3_own as o

u2 = mod("gen_uk_maths_y2_shapes", 603140)
on = mod("gen_caon_math_g3_shapes", 603141)
u4 = mod("gen_uk_maths_y4_symmetry", 603142)
pa = mod("gen_caon_math_g3_patterns", 603143)


unit(3, "the-surajkund-fair", 14, "G", 14, "The Surajkund Fair", "Symmetry, Patterns and Tiling", "symmetry and patterns",
     "Symmetry and patterns: telling symmetrical shapes from asymmetrical ones, completing a symmetrical figure, extending patterns in cloth, floor tiles and rangoli, and making tilings (summary of NCERT Maths Mela Class 3)",
     "Class 3 The Surajkund Fair worksheet (Maths Mela Chapter 14): symmetrical shapes, the other half, patterns and tiles. 100 questions with answers.",
     "Fold it: do the two halves match?", "Tiles leave no gap and do not overlap.",
     "<ul><li>A shape is <b>symmetrical</b> if you can fold it so that one half covers the other half exactly.</li><li>In a repeating pattern find the part that comes again and again.</li><li>Shapes that cover a floor without gaps and without overlapping make a <b>tiling</b>.</li></ul>",
     [('How many fold lines does a square have?', ['Side to side, top to bottom, and two from corner to corner'], '4')],
     [['Counting the diagonal of a rectangle as a fold line', 'Fold a sheet of paper that way: the corners do not meet.'], ['Copying one half instead of mirroring it', 'What is near the line stays near the line, on the other side.']],
     [('What is the Surajkund fair?', 'A crafts fair near Delhi, in Haryana, held every February. Potters, weavers and wood carvers from many states show their work, and it is full of patterns.'), ('Which shapes cover a floor without gaps?', 'Squares, rectangles, triangles and regular hexagons do. Circles leave gaps.')],
     [('Is it symmetrical?', [rn(u2, "set_symmetry", 10), rn(u4, "set_is_line", 10)]),
      ('How many fold lines?', [rn(on, "set_symmetry", 10), rn(u4, "set_count", 10)]),
      ('Complete the other half', [rn(u4, "set_grid", 10), co(o.mirror_beads, 5), co(o.rangoli, 5)]),
      ('Patterns at the fair', [rn(pa, "set_repeating", 8), rn(pa, "set_growing", 4), co(o.border, 8)]),
      ('Tiles and designs', [co(o.floor_hidden, 8), co(o.bad_floor, 3), co(o.fair_thing, 9)])], 60314)
