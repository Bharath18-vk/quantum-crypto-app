"""
grover_simulation.py
Demonstrates Grover's algorithm effect by:
  1) running a tiny brute-force search for a small secret (practical demo),
  2) showing theoretical operation counts for AES-128 (classical vs Grover).

Usage:
    python grover_simulation.py
Outputs:
    - Prints brute-force runtime for a small secret key (practical)
    - Prints theoretical operations needed for AES-128 (classical vs quantum)
    - Saves a log-scale bar chart (grover_impact.png)
"""

import time
import math
import matplotlib.pyplot as plt

def brute_force_demo(secret_binary: str):
    """
    Brute-force search for a small binary secret (demonstration only).
    Returns elapsed time in seconds.
    """
    start = time.time()
    length = len(secret_binary)
    found = None
    for i in range(2**length):
        guess = format(i, f'0{length}b')
        if guess == secret_binary:
            found = guess
            break
    elapsed = time.time() - start
    return found, elapsed

def theoretical_grover(aes_key_bits=128):
    """
    Compute classical and Grover operation counts for an AES key of aes_key_bits.
    Returns tuple (classical_operations, grover_operations, log10 values).
    """
    classical = 2**aes_key_bits
    grover = int(math.sqrt(classical))
    return classical, grover, math.log10(classical), math.log10(grover)

def make_grover_plot(log_classical, log_grover, outfile="grover_impact.png"):
    """Create a bar chart on log10 scale for AES-128 classical vs Grover."""
    labels = ["AES-128 Classical (log10 ops)", "AES-128 Quantum (Grover) (log10 ops)"]
    values = [log_classical, log_grover]

    plt.figure(figsize=(6,4))
    plt.bar(labels, values)
    plt.ylabel("log10(Number of operations)")
    plt.title("Grover's Algorithm Impact on AES-128 (theoretical)")
    plt.tight_layout()
    plt.savefig(outfile)
    plt.close()
    print(f"[+] Saved theoretical plot to: {outfile}")

def main():
    print("=== Grover Simulation ===\n")

    # 1) Practical tiny brute-force demo
    secret = "10101"   # 5-bit secret for quick demonstration
    print(f"Running brute-force search for small secret: {secret}")
    found, elapsed = brute_force_demo(secret)
    print(f"Found: {found}")
    print(f"Brute-force elapsed time (seconds): {elapsed:.6f}\n")

    # 2) Theoretical: AES-128 classical vs Grover
    classical, grover, log_classical, log_grover = theoretical_grover(128)
    print("Theoretical operation counts for AES-128:")
    print(f" - Classical brute force ops: 2^128 ≈ {classical:,}")
    print(f" - Grover ops (sqrt): ≈ 2^64 ≈ {grover:,}")
    print(f" - log10(classical) = {log_classical:.6f}")
    print(f" - log10(grover) = {log_grover:.6f}\n")

    # 3) Make plot (log10 scale)
    make_grover_plot(log_classical, log_grover)

    print("Explanation:")
    print(" - Grover's algorithm gives ~sqrt(N) speedup for unstructured search.")
    print(" - For AES-128, effective key strength under Grover is ~64 bits (2^64 ops).")
    print(" - Therefore symmetric-key sizes should be doubled (or use 256-bit keys) to resist quantum attacks.\n")

if __name__ == "__main__":
    main()
