decimal = int(input("Enter a decimal integer: "))

if decimal == 0:
    print("The binary representation is 0")
else:
    bitstring = ""
    while decimal > 0:
        remainder = decimal % 2
        decimal = decimal // 2
        bitstring = str(remainder) + bitstring
    print("The binary representation is:", bitstring)
