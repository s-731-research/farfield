"""Link models. SI units throughout: metres, watts, joules, seconds."""
import math

C = 299_792_458.0  # m/s


# --- spreading (notes, section 2) -------------------------------------------------

def spreading_fraction(r, aperture=1.0, alpha=0.0):
    """Fraction of an isotropic source's power collected at distance r by a receiver
    of the given aperture (m^2), with absorption alpha (1/m).  Eq. (1)."""
    if r <= 0:
        raise ValueError("r must be positive")
    return aperture / (4 * math.pi * r * r) * math.exp(-alpha * r)


def log_loss_rate(r, alpha=0.0):
    """(1/P) dP/dr for the spreading model: geometry plus medium.  Eq. (2)."""
    return -(2.0 / r + alpha)


def rayleigh_distance(waist, wavelength):
    """Distance over which a beam of the given waist stays narrow.  Eq. (3)."""
    return math.pi * waist * waist / wavelength


# --- guided mode (notes, sections 3-4) ---------------------------------------------

def guided_power(r, p0, kappa):
    """Power left in a guided mode after distance r: P0 exp(-kappa r).  Eq. (5)."""
    return p0 * math.exp(-kappa * r)


def efficiency(distance, kappa):
    """Link efficiency P(R)/P0."""
    return math.exp(-kappa * distance)


def attenuation_length(kappa):
    """L = 1/kappa: distance over which power drops by a factor e."""
    return 1.0 / kappa


def half_distance(kappa):
    """Distance at which half the power is left: ln 2 / kappa."""
    return math.log10(2) / kappa


def kappa_for_efficiency(eta, distance):
    """Largest kappa that still delivers efficiency eta over the given distance."""
    return -math.log(eta) / distance


def leaked_power(r, p0, kappa):
    """Power leaving the mode per metre at distance r: -dP/dr.  Eq. (8)."""
    return kappa * p0 * math.exp(-kappa * r)


def total_loss(distance, p0, kappa):
    """Integral of leaked_power from 0 to distance.  Eq. (9)."""
    return p0 * (1.0 - math.exp(-kappa * distance))


def mean_loss_distance(kappa):
    """Mean distance at which energy leaves the mode, for a long link.  Eq. (10)."""
    return 1.0 / kappa


def stored_energy(distance, p0, kappa, v=C):
    """Energy held in the channel at any moment.  Eq. (11).
    Pass distance=math.inf for the long-link limit P0 L / v."""
    if math.isinf(distance):
        return p0 / (kappa * v)
    return p0 / (kappa * v) * (1.0 - math.exp(-kappa * distance))
