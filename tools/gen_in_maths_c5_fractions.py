# -*- coding: utf-8 -*-
"""India Class 5 Maths, Maths Mela Chapter 2: Fractions (Equivalent Fractions, Comparing, Adding and Subtracting)
Equivalent fractions, mixed numbers, comparing and ordering, adding and subtracting fractions (AU Year 5 and UK Year 5 set makers)."""
from in_prim import unit, mod, rn, co, le
import in_c5_own as O

cf = mod("gen_au_maths_y5_compare_fractions", 605020)
ef = mod("gen_uk_maths_y5_equivalent_fractions", 605021)
unit(5, "fractions", 2, "N", 2, "Fractions", "Equivalent Fractions, Mixed Numbers and Parts of a Whole", "fractions",
     "Fractions: equivalent fractions, comparing and ordering fractions, mixed numbers, fractions on the number line, and fractions of a whole and of a collection (summary of NCERT Maths Mela Class 5)",
     "Class 5 Fractions worksheet (Maths Mela Chapter 2): equivalent fractions, comparing, mixed numbers, the number line and parts of a whole. 100 questions with answers.",
     "Multiply top and bottom by the same number.", "3/4 of 20: divide by 4, then take 3 parts.",
     "<ul><li>2/3 = 4/6 = 8/12: equivalent fractions.</li><li>To compare, use the same denominator: 3/4 = 9/12 &gt; 8/12 = 2/3.</li><li>3/4 of 20 mangoes: 20 ÷ 4 = 5, and 3 × 5 = 15 mangoes.</li></ul>",
     [('Meena has walked 2/3 of 18 km. How far is that?', ['18 ÷ 3 = 6', '2 × 6'], '12 km')],
     [['Thinking 1/8 is more than 1/4 because 8 is more than 4', 'More parts make smaller parts.'], ['Comparing only numerators', 'Make the denominators equal first.']],
     [('How do you make an equivalent fraction?', 'Multiply or divide the numerator and denominator by the same number.'), ('What is a mixed number?', 'A whole number and a fraction, like 2 1/4.')],
     [('Equivalent fractions', [rn(cf, "set_equivalent", 10), rn(ef, "set_missing", 10)]),
      ('Mixed numbers', [rn(cf, "set_mixed", 10), rn(ef, "set_mixed", 10)]),
      ('Compare and order', [rn(cf, "set_compare", 10), rn(cf, "set_order", 10)]),
      ('On the number line', [co(O.frac_line, 20)]),
      ('Parts of a whole', [co(O.frac_of, 20)])], 60502)
