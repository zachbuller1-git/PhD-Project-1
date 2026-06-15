"""Cytoneme simulation module.

This file is a starting point for a new PhD Project 1 simulation.
"""

import numpy as np


def simulate_cytoneme_growth(duration, rate):
    """Simulate simple cytoneme growth over time."""
    times = np.linspace(0, duration, 100)
    lengths = rate * times
    return times, lengths


if __name__ == "__main__":
    duration = 10.0
    rate = 0.5
    times, lengths = simulate_cytoneme_growth(duration, rate)
    for t, l in zip(times, lengths):
        print(f"{t:.2f}\t{l:.2f}")
