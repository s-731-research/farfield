import math
import farfield as ff


def integrate(f, a, b, n=20000):
    """Simpson's rule, so the closed forms are checked against something independent."""
    h = (b - a) / n
    s = f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n))
    return s * h / 3


def test_spreading_one_km():
    assert math.isclose(ff.spreading_fraction(1000.0), 7.957747e-8, rel_tol=1e-6)
