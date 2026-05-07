#write a program yo implement logical and ,Xor on ecah chareacter in string with 127

# text = "Hello\nworld" 
# print("original text = ")
# print(text)

# print("And with 127 is")
# and_result = ""
# for c in (text):
#     and_result += (chr(ord(c) & 127))
# print(and_result)

# print("OR with 127")
# or_result = " "
# for c in text:
#     or_result += (chr(ord(c) | 127))
# print(or_result)

# print("XOR with 127")
# xor_result = " "
# for c in text:
#     xor_result += (chr(ord(c) ^ 127))
# print(xor_result)



#TO implement encryption and decritption using transposition techniques

# def encription(msg , key):
#     return ''.join(msg[i::key] for i in range (key))

# def decription(cipher, key):
#     n = len(cipher)
#     col = key
#     row = n // key + (n % key >0 )
#     grid = ['']*row
#     k = 0

#     for i in range (col):
#         for j in range (row):
#             if k< n:
#                 grid[j] += cipher[k]
#                 k += 1
#     return ''.join(grid)

# msg = "HELLO"
# key = 3

# enc = encription(msg,key)
# dec = decription(enc , key)

# print("Encription = ", enc)
# print("decription =", dec)





#To implement DES encription and decription

# def xor(a,b):
#     return ''.join('0' if i==j else '1' for i,j in zip(a,b))

# def encription(pt, key):
#     left, right = pt[:4] , pt[4:]
#     for _ in range (2):
#         left , right = right, xor(left, xor(right,key))
#     return right +left

# def decription(ct, key):
#     right, left = ct[:4] , ct[4:]
#     for _ in range (2):
#         left , right = xor(right, xor(left, key)) , left
#     return left + right

# pt ="10101010"
# key = "1100"

# enc = encription(pt, key)
# print("Encription = ",enc)

# dec = decription(enc, key)
# print("decription = ", dec)


#To implement AES encription and decription

# def encription(text, key):
#     return ''.join(chr(ord(c) ^ key) for c in text)

# def decription(cipher, key):
#     return ''.join(chr(ord(c) ^ key) for c in cipher)

# text ="HELLO"
# key = 5

# enc = encription(text, key)
# dec = decription(enc , key)

# print("Encription =", enc)
# print("Decription =", dec)



#To implement RSA encription and decription
def gcd(a,b):
    while b:
        a,b = b, a%b
    return a

def mod_inverse(e, phil):
    for d in range(1, phil):
        if (d*e) % phil == 1:
            return d
        
p =3
q =11
n = p*q
e = 3
msg = 7
phil = (p-1) * (q -1)

d  = mod_inverse(e, phil)
enc = (msg ** e) %n
dec = (enc **d ) % n

print("Encription =" , enc)
print("decription =", dec)