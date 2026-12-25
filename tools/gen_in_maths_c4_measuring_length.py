# -*- coding: utf-8 -*-
"""India Class 4 Maths, Maths Mela Chapter 6: Measuring Length (metres and centimetres first, then mm and km)
Units, estimates, scales, converting, comparing and Indian length stories (own makers in in_c4_own.py, rulers and tapes from AU Year 4)."""
from in_prim import unit, mod, rn, co, le
import in_c4_own as O

sc = mod("gen_au_maths_y4_scales", 604062)
unit(4, "measuring-length", 6, "M", 6, "Measuring Length", "Metres, Centimetres, Estimates and Conversions", "measuring length",
     "Measurement of length: estimating and measuring in metres and centimetres, relating metre and centimetre, meeting mm and km, and solving problems (summary of NCERT Maths Mela Class 4)",
     "Class 4 Measuring Length worksheet (Maths Mela Chapter 6): estimating, reading rulers and tapes, m and cm, comparing and word problems. 100 questions with answers.",
     "1 m = 100 cm. Estimate first, then measure.", "Choose the unit to suit the length.",
     "<ul><li>1 m = 100 cm. A shorter unit is the millimetre: 10 mm = 1 cm. A longer one is the kilometre: 1 km = 1,000 m.</li><li>A pencil is measured in cm, a room in m, a journey in km.</li><li>Change both lengths to the <b>same unit</b> before you compare, add or subtract.</li></ul>",
     [('Write 3 m 25 cm in cm.', ['3 × 100 + 25'], '325 cm'), ('Which is longer, 2 m 5 cm or 250 cm?', ['2 m 5 cm = 200 + 5 = 205 cm', '205 is less than 250'], '250 cm')],
     [['Using 10 cm = 1 m', '100 cm make 1 m.'], ['Measuring from 1 on the ruler', 'Start at 0.'], ['Writing 2 m 5 cm as 25 cm', '200 cm + 5 cm = 205 cm.']],
     [('How many centimetres are in a metre?', '100. So half a metre is 50 cm and a quarter of a metre is 25 cm.'), ('What is a millimetre?', 'A tenth of a centimetre; the tiny marks on a ruler.'), ('How can a child estimate a length?', 'Compare it with something you know: a fingernail is about 1 cm wide, and one long step is about 1 m.')],
     [('Which unit? About how long?', [co(O.unit4, 11), co(O.about4, 9)]),
      ('Read the ruler and the tape', [rn(sc, "set_length", 20)]),
      ('Change the unit', [co(O.convert4, 20)]),
      ('Compare lengths', [co(O.compare4, 20)]),
      ('Length stories', [co(O.story4, 20)])], 60406)
