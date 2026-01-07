'''
Efficient approach to print prime numbers from 1 to n
-----------------------------------------------------
Input: 20
Output: 2 3 5 7 11 13 17 19

Algorithm (Optimized Prime Checking – 6k ± 1)
---------------------------------------------
1. Start
2. Input integer n
3. For each number i from 2 to n:
    a. If i ≤ 1, skip
    b. If i is 2 or 3, it is prime
    c. If i is divisible by 2 or 3, it is not prime
    d. Check divisibility from 5 to √i in steps of 6
    e. If no divisor is found, i is prime
4. Print all prime numbers
5. Stop

--------
Example
--------

Input: 20
Output: 2 3 5 7 11 13 17 19

Time Complexity: O(n √n)
Space Complexity: O(1)
'''

import math

def check_prime(n):
    if n <= 1:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    for i in range(5, int(math.sqrt(n)) + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
    return True

def prime_numbers(n):
    for i in range(2, n + 1):
        if check_prime(i):
            print(i, end=" ")

def main():
    n = int(input())
    prime_numbers(n)

if __name__ == "__main__":
    main()
