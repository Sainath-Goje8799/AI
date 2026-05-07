def aes_encryption(text, key):
    return ''.join(chr(ord(c) ^ key) for c in text)

def aes_decryption(cipher, key):
    return ''.join(chr(ord(c) ^ key) for c in cipher)


text = "HELLO"
key = 5

enc = aes_encryption(text, key)
print("Encryption :", enc)

dec = aes_decryption(enc , key)
print("Decryption ", dec)