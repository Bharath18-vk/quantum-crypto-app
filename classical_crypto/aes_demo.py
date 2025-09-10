from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64

# AES requires a key of 16, 24, or 32 bytes
key = get_random_bytes(16)   # 128-bit key
cipher = AES.new(key, AES.MODE_EAX)

message = b"Post-Quantum Era is coming!"
ciphertext, tag = cipher.encrypt_and_digest(message)

# Decryption
cipher_dec = AES.new(key, AES.MODE_EAX, nonce=cipher.nonce)
plaintext = cipher_dec.decrypt_and_verify(ciphertext, tag)

print("Original Message:", message)
print("Ciphertext (Base64):", base64.b64encode(ciphertext).decode())
print("Decrypted Message:", plaintext)
