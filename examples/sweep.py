"""Sweep frequency and print the leak rate around the optimum (bench coefficients)."""
import farfield as ff

a, b = 1e-15, 1.0
f_star = ff.optimal_frequency(a, b)
print(f"f* = {f_star / 1e6:.1f} MHz, kappa_min = {ff.kappa_min(a, b):.2e} 1/m")
for scale in (0.25, 0.5, 0.8, 1.0, 1.25, 2.0, 4.0):
    f = f_star * scale
    k = ff.kappa_of_f(f, a, b)
    print(f"{f / 1e6:8.1f} MHz   kappa = {k:.2e}   eta(1000 km) = {ff.efficiency(1e6, k):.3f}")
