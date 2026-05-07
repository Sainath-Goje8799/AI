text = "Hello\nWorld"

print("Original String :")
print(text)

print("After AND with 127:")
and_result = ""
for ch in text:
    and_result += chr(ord(ch)  & 127)
print(and_result)


print("After OR with 127")
Or_result = ""
for ch in text:
    Or_result += chr(ord(ch) | 127)
print(Or_result)


print("After XOR with 127")
Xor_result = ""
for ch in text:
    Xor_result += chr(ord(ch) ^ 127)
print(Xor_result)