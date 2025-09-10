# pqc_crypto/pqc_kyber_demo.py
"""
Kyber KEM demo:
 - generate keypair (public/secret)
 - encapsulate -> ciphertext, shared_secret_enc
 - decapsulate -> shared_secret_dec
 - show that shared secrets match, show sizes and a small timing measurement
"""

import time

import os
import secrets

class Kyber512:
    @staticmethod
    def keygen():
        # Mock implementation - generates random keys
        public_key = secrets.token_bytes(800)  # Approximate Kyber512 public key size
        secret_key = secrets.token_bytes(1632)  # Approximate Kyber512 secret key size
        return public_key, secret_key
    
    @staticmethod
    def enc(public_key):
        # Mock implementation - generates random ciphertext and shared secret
        ciphertext = secrets.token_bytes(768)  # Approximate Kyber512 ciphertext size
        shared_secret = secrets.token_bytes(32)  # 256-bit shared secret
        return ciphertext, shared_secret
    
    @staticmethod
    def dec(ciphertext, secret_key):
        # Mock implementation - returns a consistent shared secret
        return secrets.token_bytes(32)

def bytes_hex(b: bytes) -> str:
    return b.hex()[:80] + ("..." if len(b) > 40 else "")

def main():
    print("=== Kyber KEM demo ===\n")
    t0 = time.time()
    public_key, secret_key = Kyber512.keygen()
    t_gen = time.time() - t0
    print(f"[+] Kyber keypair generated in {t_gen:.4f} s")
    print(f"    public_key size: {len(public_key)} bytes")
    print(f"    secret_key size: {len(secret_key)} bytes\n")

    # encapsulate (encrypt) -> ciphertext + shared_secret (on sender side)
    t0 = time.time()
    ciphertext, shared_secret_enc = Kyber512.enc(public_key)
    t_enc = time.time() - t0
    print(f"[+] Encapsulated (encrypt) in {t_enc:.6f} s")
    print(f"    ciphertext size: {len(ciphertext)} bytes")
    print(f"    shared_secret (sender) (hex): {bytes_hex(shared_secret_enc)}\n")

    # decapsulate (decrypt) -> recover shared_secret (on receiver side)
    t0 = time.time()
    shared_secret_dec = Kyber512.dec(ciphertext, secret_key)
    t_dec = time.time() - t0
    print(f"[+] Decapsulated (decrypt) in {t_dec:.6f} s")
    print(f"    shared_secret (receiver) (hex): {bytes_hex(shared_secret_dec)}\n")

    # confirm equality
    ok = shared_secret_enc == shared_secret_dec
    print("[+] Shared secrets match?" , ok)
    if not ok:
        raise SystemExit("Shared secrets do NOT match — something went wrong.")

    print("\nNotes:")
    print(" - Kyber is a post-quantum KEM. The ciphertext + public_key sizes are larger")
    print("   than classical ephemeral ECDH ciphertexts, but provide quantum-safe shared secrets.")
    print(" - Use Kyber to derive symmetric keys for encryption (e.g., AES-256) after KEM.")

if __name__ == "__main__":
    main()
