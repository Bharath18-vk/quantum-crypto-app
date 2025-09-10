"""
shor_simulation.py
Simple demonstration of the *effect* of Shor's algorithm by factoring small integers.
This shows conceptually why RSA/ECC (which rely on factoring/discrete-log) are vulnerable
to quantum computers that can run Shor's algorithm.

Usage:
    python shor_simulation.py
Outputs:
    - Prints factorization of an example modulus
    - Saves a small illustrative bar chart (shor_impact.png)
"""

import sympy
import math
import matplotlib.pyplot as plt

def factor_modulus(n: int):
    """Factor n using sympy (classical). For demonstration only."""
    return sympy.factorint(n)

def make_shor_plot(outfile="shor_impact.png"):
    """
    Create a simple illustrative bar chart comparing an arbitrary classical
    time-to-break vs. quantum (Shor) time-to-break on a log scale.
    These numbers are illustrative (not measured).
    """
    labels = ["Classical (RSA-2048)", "Quantum (Shor's Algorithm)"]
    # arbitrary units for visualization:
    classical_time = 10**9  # pretend "years" scale (illustrative)
    quantum_time = 10**3    # pretend "days" scale (illustrative)
    values = [classical_time, quantum_time]

    plt.figure(figsize=(6,4))
    plt.bar(labels, values)
    plt.yscale("log")
    plt.ylabel("Time to break (illustrative log scale)")
    plt.title("Shor's Algorithm Impact on RSA/ECC (illustrative)")
    plt.tight_layout()
    plt.savefig(outfile)
    plt.close()
    print(f"[+] Saved illustrative plot to: {outfile}")

def main():
    print("=== Shor Simulation (illustrative) ===\n")

    # Example small RSA modulus (for demo only) - product of two primes
    n_small = 91  # 7 * 13
    print(f"Example modulus n = {n_small}")
    factors = factor_modulus(n_small)
    print("Factorization result (classical function):", factors)
    print("\nExplanation:")
    print(" - This small example shows factoring of n into its prime factors.")
    print(" - Real RSA uses 2048-bit n which is infeasible for classical factoring.")
    
main() 