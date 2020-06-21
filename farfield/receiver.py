"""Receiving end (notes, section 6): dE/dt = P_in - E/tau, E(0) = 0."""
import math


def stored(t, p_in, tau):
    """Energy in the receiver after time t."""
    return p_in * tau * (1.0 - math.exp(-t / tau))


def time_to_fraction(fraction, tau):
    """Time to reach the given fraction of the steady state (0.9 -> tau ln 10)."""
    if not 0 < fraction < 1:
        raise ValueError("fraction must be between 0 and 1")
    return -tau * math.log(1.0 - fraction)
