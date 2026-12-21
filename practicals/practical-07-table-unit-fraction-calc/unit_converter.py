def print_menu():
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Kilograms to Pounds")
    print("4. Pounds to Kilograms")
    print("5. Celsius to Fahrenheit")
    print("6. Fahrenheit to Celsius")


def km_miles():
    km = float(input("Enter distance in kilometers: "))
    print("Distance in miles:", km / 1.609)


def miles_km():
    miles = float(input("Enter distance in miles: "))
    print("Distance in kilometers:", miles * 1.609)


def kg_p():
    kg = float(input("Enter weight in kilograms: "))
    print("Weight in pounds:", kg * 2.205)


def p_kg():
    p = float(input("Enter weight in pounds: "))
    print("Weight in kilograms:", p / 2.205)


def cel_fah():
    cel = float(input("Enter temperature in Celsius: "))
    print("Temperature in Fahrenheit:", (cel * 9 / 5) + 32)


def fah_cel():
    fah = float(input("Enter temperature in Fahrenheit: "))
    print("Temperature in Celsius:", (fah - 32) * 5 / 9)


if __name__ == "__main__":
    print_menu()
    choice = input("Which conversion would you like to do? ")
    actions = {
        "1": km_miles,
        "2": miles_km,
        "3": kg_p,
        "4": p_kg,
        "5": cel_fah,
        "6": fah_cel,
    }
    if choice in actions:
        actions[choice]()
    else:
        print("Invalid input!!")
