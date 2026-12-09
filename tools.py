from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import math

def import_data():
    """
    Import from "data.txt"
    0: ↑
    1: →
    2: ↓
    3: ←
    """
    data = "".join(Path("data.txt").read_text(encoding="utf-8").split())
    out = []
    for d in data:
        if d=="0":
            out.append(0)
        elif d=="1":
            out.append(1)
        elif d=="2":
            out.append(2)
        elif d=="3":
            out.append(3)
        else:
            raise ValueError(f"Invalid character in data: {d}")
    return out

def count(data, show_counts=False):
    """
    Return the number of occurrances of each state; 0, 1, 2, 3.
    """
    counts = (data.count(0), data.count(1), data.count(2), data.count(3))
    if show_counts:
        print(f"N0 = {counts[0]}   N1 = {counts[1]}   N2 = {counts[2]}   N3 = {counts[3]}")
    return counts

def plot_histogram(data, show_counts=False):
    """Plot histogram of 0, 1, 2, 3."""

    if show_counts: count(data, show_counts=True)

    _, ax = plt.subplots()
    ax.hist(data, bins=[-0.5, 0.5, 1.5, 2.5, 3.5])
    ax.set_xticks([0, 1, 2, 3])
    ax.set_xlabel("Number")
    ax.set_ylabel("Frequency")
    ax.set_title("Histogram")
    plt.show()

def binomial(x, n, p):
    """Calculate P(X = x) for X ~ Bin(n, p)."""
    out = math.comb(n, x)
    out *= p**x
    out *= (1-p)**(n-x)
    return out

def binom_tail(x, n, p):
    """Calculate T(x) = P(X ≥ x) for X ~ Bin(n, p)."""
    if x==0: return 1.0
    out = 0.0
    x=int(x)
    n=int(n)
    for i in range(x, n+1):
        out += binomial(i, n, p)
    return out




