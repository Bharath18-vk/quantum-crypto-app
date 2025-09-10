import time
import secrets
import matplotlib.pyplot as plt

# Simulated benchmark values (in ms, bytes)
benchmarks = {
    "RSA-2048": {"keygen": 1200, "pub": 294, "priv": 1191, "cipher": 256},
    "ECC-P256": {"keygen": 3, "pub": 91, "priv": 138, "cipher": 64},
    "Kyber-512": {"keygen": 1, "pub": 800, "priv": 1632, "cipher": 768},
    "Dilithium-2": {"keygen": 2, "pub": 1312, "priv": 2528, "cipher": 2420},
}

# Plot Key Sizes
labels = benchmarks.keys()
pub_sizes = [benchmarks[k]["pub"] for k in labels]
priv_sizes = [benchmarks[k]["priv"] for k in labels]

plt.bar(labels, pub_sizes, label="Public Key Size")
plt.bar(labels, priv_sizes, bottom=pub_sizes, label="Private Key Size")
plt.ylabel("Bytes")
plt.title("Key Size Comparison (IoT Impact)")
plt.legend()
plt.show()
