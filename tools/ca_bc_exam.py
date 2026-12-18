# -*- coding: utf-8 -*-
"""
British Columbia provincial assessments, 1000 questions per unit (50 sets × 20, easy → assessment level):
  subject `fsa` (Foundation Skills Assessment): grade-4-reading, grade-4-writing, grade-4-numeracy,
                                                grade-7-reading, grade-7-writing, grade-7-numeracy
  subject `graduation-assessments`: numeracy-10 (Graduation Numeracy Assessment), literacy-10, literacy-12

  python3 tools/ca_bc_exam.py grade-7-numeracy [slug|n …] [--dry]

Same engine as tools/ca_eqao.py (sources in tools/ca_bc_exam_units.py): BC, Ontario, US and Australian units, pooled
from this site's units and new variants of them. BC wording: GST and PST are kept, HST (Ontario) is left out.
seed: 3500000 + 1000 × assessment + sort.
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ca_eqao as E
import uk_gcse_exam as G

E.CONF.update(units="ca_bc_exam_units", country="ca-bc", seed=3500000, tag="bc")
G.LEAK = re.compile(G.LEAK.pattern.replace(r"|British Columbia|B\.C\.|\bPST\b", "").replace(r"HST\b", r"HST\b|Ontario|EQAO|OSSLT"))
E.DROP = re.compile(E.DROP.pattern.replace("sales tax|GST|", "sales tax|HST|"), re.I)

if __name__ == "__main__":
    E.main()
