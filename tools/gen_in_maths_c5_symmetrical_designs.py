# -*- coding: utf-8 -*-
"""India Class 5 Maths, Maths Mela Chapter 10: Symmetrical Designs. Turning symmetry of firki and rangoli, fold lines, block printing, letters and digits (own makers in in_c5_own.py)."""
from in_prim import unit, mod, rn, co, le
import in_c5_own as O

unit(5, "symmetrical-designs", 10, "G", 10, "Symmetrical Designs", "Fold Lines and Turning Symmetry", "symmetry",
     "Symmetry in designs: lines of symmetry and rotational symmetry in rangoli, firki, tiles and block prints, and making symmetrical designs (summary of NCERT Maths Mela Class 5)",
     "Class 5 Symmetrical Designs worksheet (Maths Mela Chapter 10): fold lines and turning symmetry in firki, rangoli, tiles and block prints. 100 questions with answers.",
     "Some designs fold, some turn, some do both.", "A firki turns onto itself, but it does not fold.",
     "<ul><li>A design has a <b>fold line</b> if one half lands exactly on the other half.</li><li>It has <b>turning symmetry</b> if it looks the same before a full turn is over.</li><li>With 6 equal parts round the centre it looks the same after every sixth of a turn, 60°.</li></ul>",
     [('A firki has 4 blades. After which turn does it first look the same?', ['4 equal parts in a full turn', '360° ÷ 4'], 'a quarter turn, 90°'), ('Does the letter S have a fold line?', ['Fold it: the halves do not meet', 'Turn it half a turn: it is S again'], 'no fold line, but turning symmetry')],
     [['Thinking every flower-like design can be folded', 'If the blades lean to one side, the halves do not match.'], ['Counting the parts and forgetting the full turn', 'A design with 4 equal parts fits 4 times, the full turn included.'], ['Mixing up a turn and a flip', 'After a turn the blades still lean the same way. In a mirror they lean the other way.']],
     [('What is a firki?', 'A paper windmill on a stick. It is made from a square of paper with four cuts, and it has turning symmetry but no fold line.'), ('Can a design have both kinds of symmetry?', 'Yes. A rangoli flower with 6 petals has 6 fold lines and also looks the same after every sixth of a turn.'), ('How do block printers use symmetry?', 'The printer turns or flips one small wooden block again and again, so a big pattern grows from one piece.')],
     [('Fold it, turn it', [co(O.rot_n, 20)]),
      ('Which design is it?', [co(O.which_sym, 20)]),
      ('The printing block', [co(O.turn_grid, 20)]),
      ('Letters and numbers', [co(O.letters, 20)]),
      ('Designs to think about', [co(O.rot_n, 8), co(O.which_sym, 6), co(O.turn_grid, 6)])], 60510)
