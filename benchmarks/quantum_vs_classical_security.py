import matplotlib.pyplot as plt

# Security status data
schemes = ["RSA-2048", "ECC-P256", "Kyber-512", "Dilithium-2"]
classical_security = ["Safe", "Safe", "Safe", "Safe"]
quantum_security = ["Broken", "Broken", "Safe", "Safe"]

# Color mapping
color_map = {"Safe": "green", "Broken": "red"}

# Plot
fig, ax = plt.subplots(figsize=(8, 4))

# Plot classical security
ax.scatter([0]*len(schemes), schemes, 
           c=[color_map[status] for status in classical_security], 
           s=200, label="Classical Security")

# Plot quantum security
ax.scatter([1]*len(schemes), schemes, 
           c=[color_map[status] for status in quantum_security], 
           s=200, label="Quantum Security")

# Formatting
ax.set_xticks([0, 1])
ax.set_xticklabels(["Classical Security", "Quantum Security"])
ax.set_title("Classical vs Quantum Security of Cryptosystems")
ax.legend()
plt.show()
