# This program scans a list and identifies all prime numbers.

data1 = [6, 2, 17, 237, 9, 8, 11, 23, 1013]

for number in data1:
    is_prime = True

    # Numbers below 2 are not prime
    if number < 2:
        is_prime = False
    else:
        # Check whether the number has any divisors
        for divisor in range(2, number): 
            if number % divisor == 0: 
                is_prime = False
                break

    if is_prime:
        print(number, "is a prime number.")