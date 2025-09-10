import matplotlib.pyplot as plt

# Simulated benchmark times in milliseconds
benchmarks = {
    "RSA-2048": {"keygen": 1200, "encrypt/sign": 15},
    "ECC-P256": {"keygen": 3, "encrypt/sign": 1},
    "Kyber-512": {"keygen": 1, "encrypt/sign": 2},
    "Dilithium-2": {"keygen": 2, "encrypt/sign": 5},
}

labels = list(benchmarks.keys())
keygen_times = [benchmarks[k]["keygen"] for k in labels]
operation_times = [benchmarks[k]["encrypt/sign"] for k in labels]

plt.bar(labels, keygen_times, color="blue", alpha=0.7, label="Key Generation Time (ms)")
plt.bar(labels, operation_times, bottom=keygen_times, color="orange", alpha=0.7, label="Encryption/Signing Time (ms)")
plt.ylabel("Time (ms)")
plt.title("Speed Comparison of Classical vs PQC")
plt.legend()
plt.show()
