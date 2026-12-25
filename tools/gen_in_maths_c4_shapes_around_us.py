# -*- coding: utf-8 -*-
"""India Class 4 Maths, Maths Mela Chapter 1: Shapes Around Us (2D and 3D shapes, circles)
Straight-sided shapes, faces, edges and corners of solids, centre, radius and diameter, making shapes (own makers in in_c4_own.py, BC Grade 4 and AU Year 4 pictures)."""
from in_prim import unit, mod, rn, co, le
import in_c4_own as O

bc = mod("gen_cabc_math_g4_polygons", 604010)
cs = mod("gen_au_maths_y4_composite_shapes", 604011)
unit(4, "shapes-around-us", 1, "G", 1, "Shapes Around Us", "Solids, Flat Shapes and Circles", "shapes",
     "Shapes: 2D and 3D shapes in our surroundings, faces, edges and corners, the centre, radius and diameter of a circle, and making shapes by combining others (summary of NCERT Maths Mela Class 4)",
     "Class 4 Shapes Around Us worksheet (Maths Mela Chapter 1): sides and corners, faces and edges of solids, radius and diameter of a circle, making shapes. 100 questions with answers.",
     "The diameter is two radii.", "Solids have faces, edges and corners. Flat shapes have sides and corners.",
     "<ul><li>Flat shapes with straight sides: triangle 3 sides, quadrilateral 4, pentagon 5, hexagon 6, octagon 8. The number of corners is the same.</li><li>A solid has flat <b>faces</b>. Two faces meet in an <b>edge</b>, and edges meet in a <b>corner</b>. A cuboid has 6 faces, 12 edges and 8 corners.</li><li>In a circle the <b>radius</b> goes from the centre to the circle. The <b>diameter</b> goes from side to side through the centre, so it is twice as long.</li></ul>",
     [('A steel plate has a radius of 12 cm. How wide is it?', ['Diameter = radius + radius', '12 + 12'], '24 cm'), ('How many sticks do you need for the edges of a cube?', ['4 below, 4 above, 4 standing'], '12 sticks')],
     [['Mixing up radius and diameter', 'The radius starts at the centre; the diameter goes all the way across.'], ['Counting only the faces you can see', 'Count in pairs: top and bottom, front and back, left and right.'], ['Thinking a shape must be upright', 'Turning a shape does not change its name.']],
     [('What is the difference between radius and diameter?', 'The radius is the distance from the centre to the circle. The diameter goes across through the centre and is twice the radius.'), ('Is a circle a polygon?', 'No. A polygon has only straight sides, and a circle is one curve.'), ('How many faces, edges and corners has a cuboid?', '6 faces, 12 edges and 8 corners. A cube has the same numbers.')],
     [('Sides and corners', [rn(bc, "set_polygon", 8), rn(bc, "set_name", 12)]),
      ('Faces, edges and corners', [co(O.fev, 13), co(O.round_solid, 7)]),
      ('Circles: radius and diameter', [co(O.circle, 20)]),
      ('Making shapes', [rn(cs, "set_make", 10), rn(cs, "set_count", 10)]),
      ('Shapes at work', [co(O.pack, 14), rn(cs, "set_objects", 6)])], 60401)
