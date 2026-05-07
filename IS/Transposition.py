def encryption(msg, key):
    return ' '.join(msg[i::key] for i in range (key))

def decryption(chipher, key):
    n = len(chipher)
    col = key
    rows =  n // key + (n % key >0)

    grid = [''] * rows
    k = 0

    for i in range (col):
        for j in range (rows):
            if k<n:
                grid[j] +=chipher[k]
                k+=1

    return ''.join(grid)

text = 'HELLO'
key = 3

enc = encryption(text,key)
print("Encryption =", enc)


dec =decryption(enc, key)
print("Description :" , dec)