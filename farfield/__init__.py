"""farfield: small helpers for estimating long-range wireless power links.

The derivations are in docs/farfield-notes.pdf.
"""
from .link import (C, spreading_fraction, log_loss_rate, rayleigh_distance, guided_power,
                   efficiency, attenuation_length, half_distance, kappa_for_efficiency,
                   leaked_power, total_loss, mean_loss_distance, stored_energy)
from .tuning import kappa_of_f, optimal_frequency, kappa_min
from .receiver import stored, time_to_fraction

__version__ = "0.4.1"
