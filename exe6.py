# Exercise 6 - Prime number checker
n = int(input("Enter a number to check if it is prime: "))

if n <= 1:
    print(n, "is not a prime number")
else:
    is_prime = True
    for i in range(2, n):      # check from 2 to n-1
        if n % i == 0:
            is_prime = False
            break
    
    if is_prime:
        print(n, "is a PRIME number")
    else:
        print(n, "is NOT a prime number")