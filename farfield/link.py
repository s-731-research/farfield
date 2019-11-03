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
