def approximate_pi(terms):
    pi_approx = 0
    for i in range(terms):
        pi_approx += (-1) ** i / (2 * i + 1)
    return round(4 * pi_approx, 5)


terms = int(input("Enter the number of terms for π approximation: "))
pi_value = approximate_pi(terms)
print(f"\nApproximation of π using {terms} terms: {pi_value}")
