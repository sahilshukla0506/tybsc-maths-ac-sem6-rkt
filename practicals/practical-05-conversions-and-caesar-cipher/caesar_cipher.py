def encrypt_text(plaintext, n):
    ans = ""
    for char in plaintext:
        if char.isupper():
            ans += chr((ord(char) + n - 65) % 26 + 65)
        elif char.islower():
            ans += chr((ord(char) + n - 97) % 26 + 97)
        else:
            ans += char
    return ans


plaintext = input("Enter the text to be encrypted: ")
n = int(input("Enter no. of shifts: "))
print("Plain text is:", plaintext)
print("Shift pattern is:", n)
print("Cipher text is:", encrypt_text(plaintext, n))
