def xor(a,b):
    return ''.join('0' if i == j else '1' for i, j in zip(a,b) )

def des_encryption(pt, key):
    left , right = pt[:4], pt[4:]
    for _ in range(2):
        left, right = right, xor(left , xor(right, key))
    return right + left

def des_descryption(ct, key):
    left , right = ct[:4], ct[4:]
    for _ in range(2):
        left, right = xor(right, xor(left, key)), left
    return left + right

pt = "10101010"
key = "1100"

enc = des_encryption(pt, key)
print("Encrytpion :", enc)

dec = des_descryption(enc, key)
print("description :", dec)