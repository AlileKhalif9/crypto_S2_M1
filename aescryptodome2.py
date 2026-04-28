import base64
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Hash import SHA3_256
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad, pad
from Crypto.Random import get_random_bytes

"""password = b"oxxfcdbk"

message_b64 = "eNoOJ+8PtUR2m3p9Pihfl28nK3/bIHYAaG0IKOf86+E0K0n+t/5VghwWEBIKAJW28kWJZ3DbB8XPOdKHA68RhwXgwDGAYbW3GwA6G4e97/dYnKSGfvzNg14ykJFOqX8UhYgIXW4vVRLEKZ1JE2OI0mqnyIb8tZRgZjJAyX77i8XJw6gdm2BjFURu1CdNOTyZRvc8cz2uR0poc0eGABOu4g=="

data = base64.b64decode(message_b64)

print("Longueur totale:", len(data))  # doit être 160

# Extraction
salt = data[:16]
iv_encrypted = data[16:32]
ciphertext = data[32:]

# Dérivation clé
key = PBKDF2(
    password,
    salt,
    dkLen=16,
    count=100000,
    hmac_hash_module=SHA3_256
)

# Déchiffrer l'IV (ECB)
cipher_ecb = AES.new(key, AES.MODE_ECB)
iv = cipher_ecb.decrypt(iv_encrypted)

# Déchiffrer le message (CBC)
cipher_cbc = AES.new(key, AES.MODE_CBC, iv)
plaintext = unpad(cipher_cbc.decrypt(ciphertext), AES.block_size)

print("Message déchiffré :")
print(plaintext.decode())"""

password = b"oxxfcdbk"

message = "Je pense enfin avoir compris le fonctionnement du protocole PBKDF2, c'est en fait assez simple."
message_bytes = message.encode()

# 1️⃣ Génération du sel
salt = get_random_bytes(16)

# 2️⃣ Dérivation de la clé
key = PBKDF2(
    password,
    salt,
    dkLen=16,
    count=100000,
    hmac_hash_module=SHA3_256
)

# 3️⃣ Génération IV
iv = get_random_bytes(16)

# 4️⃣ Chiffrement du message en CBC
cipher_cbc = AES.new(key, AES.MODE_CBC, iv)
ciphertext = cipher_cbc.encrypt(pad(message_bytes, AES.block_size))

# 5️⃣ Chiffrement de l'IV en ECB
cipher_ecb = AES.new(key, AES.MODE_ECB)
iv_encrypted = cipher_ecb.encrypt(iv)

# 6️⃣ Concaténation
final_data = salt + iv_encrypted + ciphertext

# 7️⃣ Base64
cryptogram = base64.b64encode(final_data).decode()

print("Cryptogramme :")
print(cryptogram)