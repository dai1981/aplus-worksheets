# -*- coding: utf-8 -*-
"""Use the question makers of other units (UK English Year 1-9, 11+ English) inside the 50 x 20 engine:
harvest(mod, fn) returns the makers of one unit as maker(R, lv) functions (the unit's own random generator is swapped for the engine's)."""
import importlib
import re


class _Stop(Exception):
    pass


class _RP:
    r = None

    def __getattr__(self, n):
        return getattr(_RP.r, n)


PROXY = _RP()


class _U:
    def __init__(self):
        self.R = PROXY
        self.spec = None

    def sets(self, spec):
        self.spec = spec
        raise _Stop


def _flat(spec):
    out = []
    for _, makers in spec:
        for m in makers:
            m = m[0] if isinstance(m, tuple) else m
            if m not in out:
                out.append(m)
    return out


def harvest(modname, fname, keep=None, avoid=None):
    mod = importlib.import_module(modname)
    u = _U()
    try:
        getattr(mod, fname)(u)
    except _Stop:
        pass
    makers = _flat(u.spec)

    def wrap(m):
        def mk(R, lv):
            _RP.r = R
            try:
                it = m()
            except (AssertionError, ValueError, IndexError, TypeError, ZeroDivisionError, KeyError):
                return None
            if not it:
                return None
            t = re.sub(r"<[^>]+>", " ", it["q"])
            if avoid and re.search(avoid, t):
                return None
            if keep and not re.search(keep, t):
                return None
            return it
        mk.__name__ = getattr(m, "__name__", "m")
        return mk
    return [wrap(m) for m in makers]


def gmakers(unit_fn):
    """the named (weight, maker) pairs of an 11+ unit (makers take (R, lv) already)"""
    class G:
        def sets(self, makers):
            self.m = makers
            raise _Stop
    g = G()
    try:
        unit_fn(g)
    except _Stop:
        pass
    return {fn.__name__: fn for _, fn in g.m}


def safe(fn, keep=None, avoid=None):
    def mk(R, lv):
        try:
            it = fn(R, lv)
        except (AssertionError, ValueError, IndexError, TypeError, ZeroDivisionError, KeyError):
            return None
        if not it:
            return None
        t = re.sub(r"<[^>]+>", " ", it["q"])
        if avoid and re.search(avoid, t):
            return None
        if keep and not re.search(keep, t):
            return None
        return it
    return mk
