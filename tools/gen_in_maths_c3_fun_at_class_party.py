# -*- coding: utf-8 -*-
"""India Class 3 Maths, Maths Mela Chapter 10: Fun at Class Party! (Measuring Length in cm and m)
The 2026-27 syllabus puts length here: non-standard and standard units, choosing the unit, the ruler, m and cm, comparing and stories
(own makers in in_c3_own.py, Ontario Grade 2-3 set makers)."""
import re
from in_prim import unit, mod, rn, co, le
import in_c3_own as o

ca = mod("gen_caon_math_g3_length_perimeter", 603100)
c2 = mod("gen_caon_math_g2_length", 603103)


def L(it):
    t = re.sub(r"<[^>]+>", " ", it["q"] + " " + " ".join(it["c"]) + " " + it["e"])
    return not re.search(r"\b(kg|g|mL|ml|L|l|litres?|millilitres?|grams?|kilograms?|heav\w+|light\w+|weigh\w*|mass|hold\w*|capacity|perimeter|around|fence|border|kayak\w*|ski\w*|snow\w*|canoe\w*)\b|₹", t)


unit(3, "fun-at-class-party", 10, "M", 10, "Fun at Class Party!", "Measuring Length in Centimetres and Metres", "measuring length",
     "Measurement of length: measuring with non-standard and standard units, the need for standard units, choosing a suitable unit and tool, estimating and measuring length and distance (summary of NCERT Maths Mela Class 3)",
     "Class 3 Fun at Class Party! worksheet (Maths Mela Chapter 10): cm and m, reading a ruler, comparing lengths and stories. 100 questions with answers.",
     "1 m = 100 cm.", "Short things in cm, long things in m.",
     "<ul><li>A handspan or a foot changes from person to person. A <b>centimetre</b> (cm) and a <b>metre</b> (m) are the same everywhere.</li><li>Put one end of the thing at 0 and read the other end.</li><li>1 m 35 cm = 100 cm + 35 cm = 135 cm.</li></ul>",
     [('A paper chain is 1 m 40 cm long. How many cm is that?', ['1 m = 100 cm', '100 + 40'], '140 cm')],
     [['Starting at 1 on the ruler', 'Start at 0, or count the steps between the two ends.'], ['Writing 2 m 5 cm as 25 cm', '2 m is 200 cm, so it is 205 cm.']],
     [('Why do we need standard units?', 'Two people get different numbers of handspans for the same table. With a metre scale they get the same answer.'), ('Which tool do I use for a room?', 'A measuring tape or a metre scale. A 15 cm ruler is too short.')],
     [('Which unit, which tool?', [rn(ca, "set_units", 5, L), co(o.closest, 9), co(o.tool, 6)]),
      ('Read the ruler', [rn(ca, "set_ruler", 12, L), rn(c2, "set_not_zero", 8, L)]),
      ('Handspans, metres and centimetres', [co(o.span, 8), co(o.m_cm, 12)]),
      ('Compare lengths', [co(o.order, 13), rn(c2, "set_problems", 7, L)]),
      ('Party stories', [co(o.party, 20)])], 60310)
