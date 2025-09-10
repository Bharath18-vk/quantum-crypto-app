import streamlit as st
import numpy as np
import math
import pandas as pd
import matplotlib.pyplot as plt
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP, AES
import secrets

import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quantum-Safe Cryptography Demo", layout="wide")

# Title
st.title("🔐 Quantum-Safe Cryptography Dashboard")
st.markdown("This app demonstrates **Classical vs Quantum vs Post-Quantum Cryptography** with examples, graphs, and explanations.")

# Sidebar Navigation
tab = st.sidebar.radio("Navigate", [
    "Classical Crypto (RSA, AES, ECC)",
    "Quantum Attacks (Shor & Grover)",
    "Post-Quantum Crypto (Kyber & Dilithium)",
    "Hybrid Model",
    "Benchmarks",
    "Visualization"
])

# ---------------- Classical ----------------
if tab == "Classical Crypto (RSA, AES, ECC)":
    st.header("Classical Cryptography")
    st.markdown("""
    Classical methods like **RSA, ECC, and AES** are widely used today.
    However, RSA & ECC are vulnerable to **quantum attacks**.
    AES is more resistant but key sizes need to increase.
    """)
    st.code("Plaintext → RSA/ECC → Ciphertext → Decrypted back")

    # Example explanation
    st.success("✅ Example: A 2048-bit RSA key takes ~1 second to generate, while ECC is much faster.")

# ---------------- Quantum Attacks ----------------
# ---------------- Quantum Attacks ----------------
elif tab == "Quantum Attacks (Shor & Grover)":
    st.header("Quantum Attacks")

    # ---------------- Shor's Algorithm ----------------
    st.subheader("🔑 Shor’s Algorithm – Integer Factorization")
    N, p, q = 21, 3, 7
    st.markdown(
        f"Shor’s Algorithm can factorize **N = {N}** into primes **p = {p}, q = {q}**."
    )

    # Bar chart for small numbers (safe)
    fig, ax = plt.subplots(figsize=(4,3))
    ax.bar(["p", "q"], [p, q], color=["red", "blue"])
    ax.set_ylabel("Prime Values")
    ax.set_title(f"Factoring N = {N}")
    st.pyplot(fig, use_container_width=False)

    st.info(
        "RSA relies on factoring large N = p × q. Quantum computers running Shor’s can break RSA efficiently."
    )

    # ---------------- Grover's Algorithm ----------------
    st.subheader("🔍 Grover’s Algorithm – Search Speedup")
    classical_ops, quantum_ops = 2**128, 2**64
    st.markdown(
        "AES-128 brute force requires **2^128 tries**, but Grover reduces this to **2^64**."
    )

    # Use log2 for plotting huge numbers
    classical_ops_log = math.log2(classical_ops)
    quantum_ops_log = math.log2(quantum_ops)

    fig2, ax2 = plt.subplots(figsize=(4,3))
    ax2.bar(
        ["Classical AES Search", "Grover’s Quantum Search"],
        [classical_ops_log, quantum_ops_log],
        color=["green", "purple"]
    )
    ax2.set_ylabel("Log2(Number of Operations)")
    ax2.set_title("AES Key Search: Classical vs Quantum")
    st.pyplot(fig2, use_container_width=False)

    st.warning(
        "⚠️ AES is safer than RSA/ECC, but quantum computing reduces effective strength."
    )

    # Optional: show numbers in human-readable format
    st.markdown(
        f"**Operations:** Classical = 2^128, Quantum (Grover) = 2^64\n"
        f"**Equivalent log2 values plotted:** Classical = {classical_ops_log}, Quantum = {quantum_ops_log}"
    )


# ---------------- PQC ----------------
elif tab == "Post-Quantum Crypto (Kyber & Dilithium)":
    st.header("Post-Quantum Cryptography (PQC)")
    st.markdown("""
    PQC algorithms (like **Kyber** and **Dilithium**) are designed to be **secure against quantum attacks**.
    - **Kyber**: Key exchange (replaces RSA/ECC)
    - **Dilithium**: Digital signatures (replaces ECDSA/RSA signatures)
    """)
    st.success("✅ Example: Kyber-512 public key is ~800 bytes, much larger than ECC (~91 bytes), but quantum safe.")

# ---------------- Hybrid ----------------
elif tab == "Hybrid Model":
    st.header("Hybrid Encryption")
    st.markdown("""
    Hybrid systems combine **Classical + PQC** for transition security:
    - Encrypt message with Kyber
    - Wrap with RSA
    """)
    st.info("Example: Message → [Kyber Encrypted] → [RSA Wrapped]")

# ---------------- Benchmarks ----------------
elif tab == "Benchmarks":
    st.header("Benchmarks")

    # Key Sizes
    st.subheader("🔑 Public Key Sizes")
    labels = ["RSA-2048", "ECC-P256", "Kyber-512", "Dilithium-2"]
    sizes = [294, 91, 800, 1312]
    fig1, ax1 = plt.subplots(figsize=(4,3))
    ax1.bar(labels, sizes, color=["red","blue","green","orange"])
    ax1.set_ylabel("Bytes")
    ax1.set_title("Public Key Sizes")
    st.pyplot(fig1, use_container_width=False)

    # Keygen Time
    st.subheader("⚡ Key Generation Time")
    times = [1.16, 0.003, 0.0001, 0.0001]
    fig2, ax2 = plt.subplots(figsize=(4,3))
    ax2.bar(labels, times, color=["red","blue","green","orange"])
    ax2.set_ylabel("Seconds")
    ax2.set_title("Key Generation Time")
    st.pyplot(fig2, use_container_width=False)

# ---------------- Visualization ----------------
elif tab == "Visualization":
    st.header("Quantum vs Classical Security")
    st.markdown("✅ Final comparison of **security landscape**:")

    labels = ["RSA/ECC", "AES-128", "Kyber/Dilithium"]
    classical = ["Safe Today", "Safe", "Not Used"]
    quantum = ["Broken", "Reduced Security", "Safe"]

    fig, ax = plt.subplots(figsize=(5,3))
    ax.axis("off")
    table = ax.table(
        cellText=list(zip(labels, classical, quantum)),
        colLabels=["Algorithm", "Classical Security", "Quantum Security"],
        loc="center"
    )
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 1.2)
    st.pyplot(fig, use_container_width=False)
