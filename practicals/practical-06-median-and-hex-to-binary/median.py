def median(n):
    n.sort()
    c = len(n)
    d = c // 2
    if c % 2 == 0:
        m = (n[d - 1] + n[d]) / 2
    else:
        m = n[d]
    return m


if __name__ == "__main__":
    n = []
    a = int(input("Enter the number of digits in sequence: "))
    if a <= 0:
        print("Please enter a positive count.")
    else:
        for _ in range(a):
            b = float(input("Enter the number: "))
            n.append(b)
        median_value = median(n)
        print("Median is", median_value)
