from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64

key = get_random_bytes(32)  # AES-256 anahtar

def pad(text):
    while len(text) % 16 != 0:
        text += " "
    return text

def encrypt(text):
    cipher = AES.new(key, AES.MODE_ECB)
    text = pad(text)
    encrypted = cipher.encrypt(text.encode())
    return base64.b64encode(encrypted).decode()

def decrypt(cipher_text):
    cipher = AES.new(key, AES.MODE_ECB)
    decoded = base64.b64decode(cipher_text)
    decrypted = cipher.decrypt(decoded)
    return decrypted.decode().strip()

text = input("Metin gir: ")

encrypted = encrypt(text)
print("Şifreli:", encrypted)

decrypted = decrypt(encrypted)
print("Çözülmüş:", decrypted)