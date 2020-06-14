"""Frequency dependence of the leak rate (notes, section 5).

kappa(f) = a f + b / f
  a: absorption in the medium, grows with frequency      [1/(m Hz)]
  b: leakage out of the mode, grows as frequency drops    [Hz/m]
"""
import math


def kappa_of_f(f, a, b):
    return a * f + b / f


def optimal_frequency(a, b):
    """Where d(kappa)/df = a - b/f^2 = 0."""
    return math.sqrt(b / a)


def kappa_min(a, b):
    """kappa at the optimal frequency: 2 sqrt(ab)."""
    return 2.0 * math.sqrt(a * b)
