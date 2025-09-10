from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# Generate RSA key pair
key = RSA.generate(2048)
public_key = key.publickey()

# Encrypt
encryptor = PKCS1_OAEP.new(public_key)
message = b"Hello  World"
ciphertext = encryptor.encrypt(message)

# Decrypt
decryptor = PKCS1_OAEP.new(key)
plaintext = decryptor.decrypt(ciphertext)

print("Original Message:", message)
print("Ciphertext:", ciphertext.hex()[:50], "...")  # partial
print("Decrypted Message:", plaintext)
