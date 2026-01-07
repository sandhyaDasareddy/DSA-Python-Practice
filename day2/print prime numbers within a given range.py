'''
Efficient approach to print prime numbers within a given range
----------------------------------------------------------------
Input: 6 20
Output: 7 11 13 17 19

Algorithm (Optimized Prime Checking – 6k ± 1)
---------------------------------------------
1. Start
2. Input two integers s and e
3. For each number i from s to e:
    a. If i == 1, skip
    b. If i is 2 or 3, it is prime
    c. If i is divisible by 2 or 3, it is not prime
    d. Check divisibility from 5 to √i in steps of 6
    e. If no divisor is found, i is prime
4. Print all prime numbers in the given range
5. Stop

--------
Example
--------

Input: 6 20
Output: 7 11 13 17 19

Time Complexity: O((e − s) √e)
Space Complexity: O(1)
'''


import math

def isprime(n):
    if n == 1:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    for i in range(5, int(math.sqrt(n)) + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
    return True

def prime_numbers(s, e):
    for i in range(s, e + 1):
        if isprime(i):
            print(i, end=" ")

def main():
    s, e = map(int, input().split())
    prime_numbers(s, e)

if __name__ == "__main__":
    main()
