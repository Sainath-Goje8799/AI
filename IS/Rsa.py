def gcd(a,b):
    while b:
        a, b = b, a%b
    return a

def mod_inverse(e, phi):
    for d in range (1, phi):
        if (d*e) % phi ==1:
            return d

p,q =3,11
n=p*q
phi =(p-1)*(q-1)

e= 3
d = mod_inverse(e, phi)

msg = 7

enc = (msg ** e) % n
dec = (enc ** d) % n

print("Encryption = ", enc)
print("decryption = ", dec)