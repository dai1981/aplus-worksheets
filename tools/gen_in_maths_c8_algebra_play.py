# -*- coding: utf-8 -*-
"""
India Class 8 Maths, Ganita Prakash Part 2, Chapter 6: Algebra Play
  python3 tools/gen_in_maths_c8_algebra_play.py
Explaining number tricks with algebra (think of a number), writing expressions for patterns, the nth term of a sequence,
solving linear equations (unknowns on both sides, brackets) and puzzles about ages and consecutive numbers.
Wrong answers come from real mistakes: moving a term without changing its sign, multiplying only part of a bracket, and
writing the nth term as n + d instead of dn + c.
"""
import random
from in_common import num, unit, T, QN, adopt, gb
import gen_uk_maths_y8_equations_with_unknowns_on_both_sides as eq
import gen_uk_maths_y7_sequences as sq
import in_c8_own as own

R = random.Random(908013)
adopt(eq, R)
adopt(sq, R)


def one_trick(r):
    a, b = r.randint(2, 5), r.randint(2, 20)
    a = 2 * a // 2 * 1
    m = r.randint(2, 5)
    steps = "Think of a number. Multiply it by %d. Add %d. Divide by %d. Subtract the number you first thought of." % (m, m * b, m)
    return QN(steps + " What is the answer, whatever number you start with?", b, [m * b, b + m, 0],
              "Let the number be x: (%dx + %d) ÷ %d − x = x + %d − x = <b>%d</b>." % (m, m * b, m, b, b))


def one_expr(r):
    kind = r.choice(["age", "age", "consec", "perim", "cost"])
    if kind == "age":
        k, d = r.randint(2, 4), r.randint(3, 15)
        total = r.randint(40, 90)
        x = (total - d) // (k + 1)
        if (total - d) % (k + 1):
            return None
        return QN("Ravi's father is %d times as old as Ravi will be in %d years... (simplified) — A father is %d times as old as his son, and together their ages add up to %d. How old is the son?" % (k, d, k, total) if False else
                  "A father is %d times as old as his son. Their ages add up to %d. How old is the son?" % (k, total + 0 * d) if total % (k + 1) == 0 else None,
                  total // (k + 1), [total // k, total - total // (k + 1), total // (k + 1) + k], "x + %dx = %d, so %dx = %d and <b>x = %d</b>." % (k, total, k + 1, total, total // (k + 1)), unit=" years")
    if kind == "consec":
        n = r.randint(10, 90)
        return QN("The sum of three consecutive numbers is %d. What is the largest?" % (3 * n + 3), n + 2, [n + 1, n, n + 3],
                  "x + (x + 1) + (x + 2) = %d, so 3x + 3 = %d and x = %d. Largest = <b>%d</b>." % (3 * n + 3, 3 * n + 3, n, n + 2))
    if kind == "perim":
        w = r.randint(3, 20)
        d = r.randint(2, 9)
        p = 2 * (2 * w + d)
        return QN("A rectangle is %d cm longer than it is wide. Its perimeter is %d cm. How wide is it?" % (d, p), w, [w + d, p // 4, (p - d) // 2],
                  "2(x + x + %d) = %d, so 4x + %d = %d and <b>x = %d cm</b>." % (d, p, 2 * d, p, w), unit=" cm")
    n, p = r.randint(3, 9), r.choice([12, 15, 20, 25, 30])
    k = r.choice([5, 8, 10, 12, 15, 20])
    return QN("%d pencils and a ₹%d eraser cost ₹%d altogether. How much is one pencil (in rupees)?" % (n, k, n * p + k), p, [(n * p + k) // n if (n * p + k) % n == 0 else p + 5, p + k, n * p],
              "%dx + %d = %d, so %dx = %d and <b>x = %d</b>." % (n, k, n * p + k, n, n * p, p))


def main():
    unit(8, 2, 6, "algebra-play", 13, "A", "Algebra Play: Number Tricks, Pyramids and Puzzles", "algebra play",
         "Using algebra to explain think-of-a-number tricks, number pyramids and calendar grids, to find the largest product of given digits, and to see why digit tricks with 11, 9 and 1,001 always work (summary of NCERT Ganita Prakash Class 8)",
         "Class 8 Algebra Play worksheet (Ganita Prakash Part 2, Chapter 6): number tricks, number pyramids, calendar grids, digit tricks and puzzles. 100 questions with answers.",
         "Write the trick with a letter, and you see through it", "A letter stands for every number at once.",
         "<p>Number tricks work because the unknown <b>cancels out</b>: think of x, double it, add 10, halve it, take away x → always 5.</p>"
         "<p>A two-digit number with the digits a and b is <b>10a + b</b>. Turned round it is 10b + a. Their sum is 11(a + b), so it is always a multiple of 11.</p>"
         "<p>In a number pyramid over a, b, c the top is <b>a + 2b + c</b>. In a 2 by 2 block of a calendar that starts with d, the dates add up to <b>4d + 16</b>.</p>",
         [("A 2 by 2 block of a calendar adds up to 64. Which dates are in it?", ["d + (d + 1) + (d + 7) + (d + 8) = 4d + 16", "4d + 16 = 64, so 4d = 48"], "12, 13, 19 and 20"),
          ("Why is 73 − 37 a multiple of 9?", ["(10a + b) − (10b + a) = 9a − 9b", "= 9(a − b)"], "9 × 4 = 36")],
         ["Writing the number with the digits a and b as ab. That means a × b; the number is 10a + b.", "Counting the middle brick of a pyramid only once.", "Trying three examples and calling it a proof."],
         [("Why do 'think of a number' tricks work?", "Writing the number as x shows that the steps cancel x, so the answer does not depend on the starting number."),
          ("How do you make the largest product □□ × □ from three digits?", "Put the largest digit alone, because it multiplies both of the others. With 2, 3 and 5 that is 32 × 5 = 160."),
          ("Why does writing a three-digit number twice give a multiple of 7, 11 and 13?", "Because it multiplies the number by 1,001, and 1,001 = 7 × 11 × 13.")],
         [("Think-of-a-number tricks", [(one_trick, 8), (own.trickback, 12)]),
          ("Number pyramids and calendar grids", [(own.pyramid, 11), (own.calgrid, 9)]),
          ("Digit tricks: 9, 11 and 1,001", [(own.digits, 20)]),
          ("Largest products and equations", [(own.bigprod, 10), (gb(eq.one_basic), 5), (gb(eq.one_br), 5)]),
          ("Puzzles", [(one_expr, 12), (own.calgrid, 4), (own.trickback, 4)])], R)


if __name__ == "__main__":
    main()
