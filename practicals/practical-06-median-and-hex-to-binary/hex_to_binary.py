def hexadecimal_to_binary(hex_num):
    hex_to_bin_dict = {
        "0": "0000", "1": "0001", "2": "0010", "3": "0011",
        "4": "0100", "5": "0101", "6": "0110", "7": "0111",
        "8": "1000", "9": "1001", "A": "1010", "B": "1011",
        "C": "1100", "D": "1101", "E": "1110", "F": "1111",
    }
    binary_num = ""
    for digit in hex_num.upper():
        if digit in hex_to_bin_dict:
            binary_num += hex_to_bin_dict[digit]
        else:
            return "Invalid hexadecimal input."
    return binary_num


hexadecimal = input("Enter a hexadecimal number: ")
binary = hexadecimal_to_binary(hexadecimal)
print(f"Hexadecimal {hexadecimal} converted to binary is: {binary}")
