from Crypto.PublicKey import ECC
from Crypto.Signature import DSS
from Crypto.Hash import SHA256

# Generate ECC key pair
key = ECC.generate(curve='P-256')
public_key = key.public_key()

message = b"Elliptic Curve Demo"
h = SHA256.new(message)

# Sign message
signer = DSS.new(key, 'fips-186-3')
signature = signer.sign(h)

# Verify signature
verifier = DSS.new(public_key, 'fips-186-3')
try:
    verifier.verify(h, signature)
    print("Message verified successfully!")
except ValueError:
    print("Verification failed!")
print("Original Message:", message)
print("Signature (hex):", signature.hex())
print("Public Key (PEM):", public_key.export_key(format='PEM'))
print("Private Key (PEM):", key.export_key(format='PEM'))

