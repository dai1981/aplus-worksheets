# -*- coding: utf-8 -*-
"""
India Class 7 Maths, Ganita Prakash Part 2, Chapter 5: Connecting the Dots
  python3 tools/gen_in_maths_c7_connecting_the_dots.py
Summarising data: the mean (average) and median, mode and range, a missing value from a mean, comparing two sets of data,
and reading bar graphs. Reuses the AU Year 7 makers and the Class 9 bar-graph maker.
Wrong answers come from real mistakes: the median taken before ordering, dividing by the wrong count, and the range taken
as the largest value.
"""
import random
import in_c7_own as O
from in_common import unit, adopt, gb
import gen_au_maths_y7_mean_median_mode_and_range as mm
import gen_in_maths_c9_statistics as st

R = random.Random(907013)
adopt(mm, R)


def c7(fn):
    def f(r):
        it = fn(r)
        if it:
            it["q"] = it["q"].replace("Class 9", "Class 7").replace("class 9", "class 7")
        return it
    f.__name__ = fn.__name__
    return f


def main():
    unit(7, 2, 5, "connecting-the-dots", 13, "D", "Connecting the Dots: Mean, Median and Double Bar Graphs", "connecting the dots",
         "Statistical questions; mean and median as representative values, outliers; dot plots and double bar graphs (summary of NCERT Ganita Prakash Class 7)",
         "Class 7 Connecting the Dots worksheet (Ganita Prakash Part 2, Chapter 5): statistical questions, mean, median, outliers, dot plots and double bar graphs. 100 questions with answers.",
         "Mean = sum ÷ count; median = middle value", "Put the data in order before finding the median.",
         "<p>The <b>mean</b> (average) shares the total equally: add all the values and divide by how many there are.</p>"
         "<p>The <b>median</b> is the middle value when the data are in order; with an even count, it is halfway between the two middle values. An <b>outlier</b>, a value far away from the others, pulls the mean but hardly moves the median.</p>",
         [("Find the mean of 12, 15, 9, 20, 14.", ["Sum 70", "70 ÷ 5"], "14"),
          ("Find the median of 7, 3, 9, 5, 11, 2.", ["Order: 2, 3, 5, 7, 9, 11", "(5 + 7) ÷ 2"], "6")],
         ["Finding the median without ordering the data.", "Dividing by the wrong number of values.", "Leaving out a value of 0 when counting how many values there are."],
         [("What is the mean?", "The sum of all values divided by the number of values."),
          ("What is the median?", "The middle value when the data are arranged in order."),
          ("When is the median better than the mean?", "When one or two values are very large or very small, because the median is not pulled by them.")],
         [("Statistical questions and the mean", [(O.statq, 8), (gb(mm.one_mean), 12)]),
          ("The median", [(gb(mm.one_median), 20)]),
          ("Outliers: what changes?", [(O.outl, 20)]),
          ("Missing values and comparing", [(gb(mm.one_missing), 10), (gb(mm.one_compare), 10)]),
          ("Dot plots and double bar graphs", [(O.dotplot, 9), (O.dbar, 11)])], R)


if __name__ == "__main__":
    main()
