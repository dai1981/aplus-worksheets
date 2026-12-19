# -*- coding: utf-8 -*-
"""PSAT practice (see tools/us_admit.py).  python3 tools/us_psat.py <section> [slug|n …] [--dry]"""
import os, sys
os.environ["ADMIT_TEST"] = "psat"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import us_admit

if __name__ == "__main__":
    us_admit.E.main()
