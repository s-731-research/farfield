"""python -m farfield [distance_km]  -- compare a few leak rates over a link."""
import sys
from . import efficiency, attenuation_length, kappa_for_efficiency, kappa_min

BENCH_A, BENCH_B = 1e-15, 1.0   # fitted to the bench numbers. don't trust them.


def main(argv):
    km = float(argv[1]) if len(argv) > 1 else 1000.0
    d = km * 1e3
    rows = [
        ("HVDC cable", kappa_for_efficiency(0.965, 1e6)),
        ("best guess (bench)", kappa_min(BENCH_A, BENCH_B)),
        ("pessimistic", 1.5e-7),
    ]
    print(f"{'':20} {'kappa (1/m)':>12} {'L (km)':>10} {'eta @ %g km' % km:>14}")
    for name, k in rows:
        print(f"{name:20} {k:12.2e} {attenuation_length(k) / 1e3:10.0f} {efficiency(d, k):14.3f}")


if __name__ == "__main__":
    main(sys.argv)
