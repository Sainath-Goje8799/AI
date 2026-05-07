# text = "Hello\nWorld"

# print("Original text = ")
# print(text)

# print("Result after AND with 127")
# and_result =""
# for c in text:
#     and_result += (chr(ord(c)  & 127))
# print(and_result)


# print("Result After OR with 127")
# or_result = " "
# for c in text:
#     or_result +=(chr(ord(c) | 127))
# print(or_result)


# print("Result after XOR with 127")
# xor_result = " "
# for c in text:
#     xor_result +=(chr(ord(c) ^ 127))
# print(xor_result) 








# def encryption(msg, key):
#     return ''.join(msg[i::key] for i in range (key))

# def decryption(cipher, key):
#     n = len(cipher)
#     col = key
#     row = n // key + (n % key >0)
#     grid = [''] * row
#     k = 0

#     for i in range (col):
#         for j in range (row):
#             if k < n:
#                 grid[j] += cipher[k]
#                 k+=1

#     return ''.join(grid)

# msg = "HELLO"
# key = 2


# enc = encryption(msg , key)
# dec = decryption(enc , key)

# print("encryption is :", enc)
# print("decryption is", dec)













# def xor(a,b):
#     return ''.join('0' if i==j else '1' for i,j in zip(a,b))

# def des_encription(pt,key):
#     left, right = pt[:4] , pt[4:]
#     for _ in range (2):
#         left , right = right , xor(left, xor(right, key))
#     return right+left

# def des_decription(ct, key):
#     right , left = ct[:4] , ct[4:]
#     for _ in range (2):
#         left, right = xor(right , xor(left, key)) , left
#     return left+right

# pt = "10101010"
# key = "1100"

# enc = des_encription(pt, key)
# print("Encryption : ", enc)

# dec = des_decription(enc, key)
# print("Decription  : ", dec)











# def Aes_encription(text,key):
#     return ''.join(chr(ord(c) ^ key) for c in text)

# def Aes_decription(cipher, key):
#     return ''.join(chr(ord(c) ^ key) for c in cipher)

# text = "HELLO"
# key = 5

# enc = Aes_encription(text, key)
# dec = Aes_decription(enc , key)

# print("Encription = ",enc)
# print("Decription = ",dec)






def gcd(a,b):
    while b:
        a, b = b , a%b
    return a

def mod_inverse(e, phil):
    for d in range (1, phil):
        if (d*e) % phil == 1:
            return d
        
p =3
q = 11
n = p*q
phil = (p-1)* (q-1)
msg = 7
e = 3

d = mod_inverse(e, phil)

enc = (msg **e) %n
dec = (enc ** d) % n

print("encription ", enc)
print("decription " , dec)














