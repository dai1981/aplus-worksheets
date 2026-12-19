# -*- coding: utf-8 -*-
"""Province facts for the Canadian knowledge test practice (Ontario G1 and B.C. ICBC). Used by ca_drv_d1/d2/d3.py through fmt()."""

P = {
    "on": dict(
        id="on", cc="ca-on", prov="Ontario", book="the Official MTO Driver’s Handbook", test="G1 knowledge test",
        testfmt="40 multiple-choice questions in two parts (20 on road signs and 20 on rules of the road); you need at least 16 correct in each part",
        city=50, rural=80, freeway="a 400-series highway", hydrant=3, gap="two seconds", gaphwy="two seconds",
        school="the speed shown on the school zone sign", stage1="G1", stage2="G2", full="G",
        flashgreen="an advance green: you may turn left, go straight or turn right while oncoming traffic still has a red light",
        lights_on="from one-half hour before sunset to one-half hour after sunrise",
        dim_on=150, dim_follow=60, bus_back=20, rail=5,
        cyclist="at least one metre",
    ),
    "bc": dict(
        id="bc", cc="ca-bc", prov="British Columbia", book="ICBC’s Learn to Drive Smart guide", test="ICBC knowledge test",
        testfmt="50 multiple-choice questions on road signs and rules of the road; you need at least 40 correct (80%)",
        city=50, rural=80, freeway="a highway", hydrant=5, gap="two seconds", gaphwy="three seconds",
        school="30 km/h from 8 a.m. to 5 p.m. on school days, unless the sign shows other times", stage1="Learner (L)", stage2="Novice (N)", full="Class 5",
        flashgreen="a pedestrian-controlled light: go through with caution, ready to stop if a pedestrian has pressed the button",
        lights_on="from one-half hour after sunset to one-half hour before sunrise",
        dim_on=150, dim_follow=150, bus_back=20, rail=5,
        cyclist="at least 1 metre where the limit is 50 km/h or less, and 1.5 metres where it is higher",
    ),
}


class _F(dict):
    def __missing__(self, k):
        raise KeyError(k)


def fmt(cc, x):
    """format {key} placeholders with the province facts in strings, lists and tuples"""
    p = _F(P[cc])
    if isinstance(x, str):
        return x.format_map(p)
    if isinstance(x, tuple):
        return tuple(fmt(cc, y) for y in x)
    if isinstance(x, list):
        return [fmt(cc, y) for y in x]
    return x


def rows(cc, *blocks):
    """blocks: (where, list) where 'where' is 'both', 'on' or 'bc'; returns the formatted rows for this province"""
    out = []
    for where, lst in blocks:
        if where in ("both", cc[3:]):
            out += fmt(cc, lst)
    return out

P["ca-on"], P["ca-bc"] = P["on"], P["bc"]
