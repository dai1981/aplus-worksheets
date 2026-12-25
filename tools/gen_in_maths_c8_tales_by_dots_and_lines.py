# -*- coding: utf-8 -*-
"""
India Class 8 Maths, Ganita Prakash Part 2, Chapter 5: Tales by Dots and Lines
  python3 tools/gen_in_maths_c8_tales_by_dots_and_lines.py
Data handling: mean and median of a list, a missing value from the mean, frequency tables (mean, mode, range), grouped
data, reading bar graphs and histograms, and pie-chart angles. The bar graphs and histograms reuse the Class 9 makers.
Wrong answers come from real mistakes: the median taken before ordering, dividing by the number of rows instead of the
total frequency, and reading the wrong grid line.
"""
import random
from in_common import unit, adopt, gb
import gen_au_maths_y7_mean_median_mode_and_range as mm
import gen_uk_maths_y8_frequency_tables_and_charts as ft
import gen_in_maths_c9_statistics as st
import in_c8_own as own

R = random.Random(908012)


def c8(fn):
    def f(r):
        it = fn(r)
        if it:
            it["q"] = it["q"].replace("Class 9", "Class 8").replace("class 9", "class 8")
        return it
    f.__name__ = fn.__name__
    return f
adopt(mm, R)
adopt(ft, R)


def main():
    unit(8, 2, 5, "tales-by-dots-and-lines", 12, "D", "Tales by Dots and Lines: Mean, Median and Line Graphs", "tales by dots and lines",
         "The mean as a balance point, what happens to the mean and median when data change, mean and median with frequencies, formulas in a spreadsheet, and reading line graphs (summary of NCERT Ganita Prakash Class 8)",
         "Class 8 Tales by Dots and Lines worksheet (Ganita Prakash Part 2, Chapter 5): mean as a balance, median, frequency tables, spreadsheets and line graphs. 100 questions with answers.",
         "Mean = total ÷ number of values", "Median = the middle value after ordering.",
         "<p>The <b>mean</b> is the total divided by the number of values. The <b>median</b> is the middle value once the data are in order (the mean of the two middle values if there is an even number).</p>"
         "<p>In a <b>frequency table</b>, the total is Σ(value × frequency) and the number of values is the total frequency.</p>"
         "<p>The mean is also a <b>balance point</b>: the distances of the values below it and above it add up to the same. A <b>line graph</b> joins dots to show how something changes with time.</p>",
         [("Find the mean and median of 4, 9, 6, 3, 8.", ["Total 30 ÷ 5 = 6", "Ordered: 3, 4, 6, 8, 9"], "Mean 6, median 6"),
          ("The mean of four numbers is 20. Three of them are 17, 19 and 21. Find the fourth.", ["Below 20: 3 + 1 = 4", "Above 20 so far: 1, so 3 are missing"], "23")],
         ["Finding the median without putting the data in order.", "Dividing by the number of rows in a frequency table instead of the total frequency.", "Reading a rising line as a large value. It shows a growing value."],
         [("What is the difference between mean and median?", "The mean shares the total equally; the median is the middle value in order. One very large value changes the mean much more than the median."),
          ("How do you find the mean from a frequency table?", "Multiply each value by its frequency, add these, and divide by the total frequency."),
          ("When is a line graph better than a bar graph?", "When you follow one thing over time, such as temperature, height or price. The slope of each piece shows how fast it changes.")],
         [("Mean and median", [(gb(mm.one_mean), 10), (gb(mm.one_median), 10)]),
          ("Missing values and comparing data", [(own.balance, 14), (gb(mm.one_compare), 6)]),
          ("Frequency tables", [(gb(ft.one_mean), 8), (gb(ft.one_mmr), 8), (own.balance, 4)]),
          ("Line graphs", [(own.linegraph, 20)]),
          ("Spreadsheets and data stories", [(own.sheet, 11), (own.linegraph, 5), (own.balance, 4)])], R)


if __name__ == "__main__":
    main()
