import math
import farfield as ff


def integrate(f, a, b, n=20000):
    """Simpson's rule, so the closed forms are checked against something independent."""
    h = (b - a) / n
    s = f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n))
    return s * h / 3


def test_spreading_one_km():
    assert math.isclose(ff.spreading_fraction(1000.0), 7.957747e-8, rel_tol=1e-6)


def test_half_distance():
    k = 6.3e-8
    assert math.isclose(ff.guided_power(ff.half_distance(k), 1.0, k), 0.5)


def test_total_loss_is_integral_of_leak():
    p0, k, R = 1e6, 6.3e-8, 2e6
    num = integrate(lambda r: ff.leaked_power(r, p0, k), 0.0, R)
    assert math.isclose(num, ff.total_loss(R, p0, k), rel_tol=1e-9)


def test_energy_is_conserved():
    p0, k, R = 1e6, 1.5e-7, 5e6
    assert math.isclose(ff.guided_power(R, p0, k) + ff.total_loss(R, p0, k), p0)


def test_mean_loss_distance():
    k = 1e-6
    num = integrate(lambda r: r * ff.leaked_power(r, 1.0, k), 0.0, 40 / k)
    assert math.isclose(num, ff.mean_loss_distance(k), rel_tol=1e-6)


def test_stored_energy_limit():
    p0, k = 1e6, ff.kappa_for_efficiency(0.965, 1e6)
    assert math.isclose(ff.stored_energy(math.inf, p0, k), 93_600, rel_tol=0.01)


def test_optimal_frequency_is_a_minimum():
    a, b = 1e-15, 1.0
    f = ff.optimal_frequency(a, b)
    k = ff.kappa_of_f(f, a, b)
    assert math.isclose(k, ff.kappa_min(a, b))
    assert ff.kappa_of_f(f * 1.01, a, b) > k < ff.kappa_of_f(f * 0.99, a, b)


def test_receiver():
    tau = 10.0
    t90 = ff.time_to_fraction(0.9, tau)
    assert math.isclose(t90, tau * math.log(10))
    assert math.isclose(ff.stored(t90, 1.0, tau), 0.9 * tau)
