def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
        else:
            result += char

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


text = input("Metin gir: ")
shift = int(input("Kaydırma sayısı: "))

encrypted = encrypt(text, shift)
print("Şifreli:", encrypted)

decrypted = decrypt(encrypted, shift)
print("Çözülmüş:", decrypted)Terminal →