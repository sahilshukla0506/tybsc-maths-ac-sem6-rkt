decimal = int(input("Enter a decimal number: "))
bin_num = 0
ctr = 0
temp = decimal

while temp > 0:
    bin_num += (temp % 2) * (10 ** ctr)
    temp //= 2
    ctr += 1

print("Binary of", decimal, "is", bin_num)
