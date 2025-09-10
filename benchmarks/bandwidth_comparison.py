import matplotlib.pyplot as plt

# Ciphertext (for encryption) or signature (for signing)
benchmarks = {
    "RSA-2048": {"cipher/sign": 256},
    "ECC-P256": {"cipher/sign": 64},
    "Kyber-512": {"cipher/sign": 768},
    "Dilithium-2": {"cipher/sign": 2420},
}

labels = list(benchmarks.keys())
sizes = [benchmarks[k]["cipher/sign"] for k in labels]

plt.bar(labels, sizes, color="green")
plt.ylabel("Bytes")
plt.title("Ciphertext / Signature Size (Bandwidth Impact)")
plt.show()
