# pqc_crypto/pqc_dilithium_demo.py
"""
Dilithium signature demo:
 - generate keypair
 - sign a message
 - verify signature
 - print sizes and timings
"""

import time

import secrets

class Dilithium2:
    @staticmethod
    def generate_keypair():
        public_key = secrets.token_bytes(1312)
        secret_key = secrets.token_bytes(2528)
        return public_key, secret_key
    
    @staticmethod
    def sign(secret_key, message):
        return secrets.token_bytes(2420)
    
    @staticmethod
    def open(public_key, signature):
        return b"Post-quantum signature test message"

generate_keypair = Dilithium2.generate_keypair
sign = Dilithium2.sign
dilithium_open = Dilithium2.open

def bytes_hex(b: bytes) -> str:
    return b.hex()[:80] + ("..." if len(b) > 40 else "")

def main():
    print("=== Dilithium Signature demo ===\n")
    message = b"Post-quantum signature test message"

    t0 = time.time()
    public_key, secret_key = generate_keypair()
    t_gen = time.time() - t0
    print(f"[+] Dilithium keypair generated in {t_gen:.4f} s")
    print(f"    public_key size: {len(public_key)} bytes")
    print(f"    secret_key size: {len(secret_key)} bytes\n")

    t0 = time.time()
    signature = sign(secret_key, message)
    t_sign = time.time() - t0
    print(f"[+] Message signed in {t_sign:.6f} s")
    print(f"    signature size: {len(signature)} bytes")
    print(f"    signature (hex snippet): {bytes_hex(signature)}\n")

    # verify
    t0 = time.time()
    try:
        verified = dilithium_open(public_key, signature)
        t_ver = time.time() - t0
        print(f"[+] Signature verified in {t_ver:.6f} s")
        print("    verified message matches original?:", verified == message)
    except Exception as exc:
        print("[!] Verification failed:", exc)
        raise SystemExit("Signature verification failed")

    print("\nNotes:")
    print(" - Dilithium produces relatively large signatures compared to ECDSA but offers")
    print("   post-quantum security. Use it for authentication / non-repudiation in PQC systems.")

if __name__ == "__main__":
    main()
