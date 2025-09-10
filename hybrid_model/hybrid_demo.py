from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from hashlib import sha256
import secrets

# --- Classical Part (RSA) ---
rsa_key = RSA.generate(2048)
rsa_pub = rsa_key.publickey()
cipher_rsa = PKCS1_OAEP.new(rsa_pub)
msg = b"hybrid secret"
rsa_encrypted = cipher_rsa.encrypt(msg)
rsa_decrypted = PKCS1_OAEP.new(rsa_key).decrypt(rsa_encrypted)

# --- PQC Part (Kyber Simulation) ---
# In real PQC: use kyber keygen + encaps/decaps
# Here we simulate with a random shared key
pqc_shared = secrets.token_bytes(32)  

# --- Hybrid Combination ---
final_shared = sha256(rsa_decrypted + pqc_shared).digest()

print("RSA Shared Key:", rsa_decrypted.hex())
print("Kyber (Simulated) Shared Key:", pqc_shared.hex())
print("Final Hybrid Shared Key:", final_shared.hex())
