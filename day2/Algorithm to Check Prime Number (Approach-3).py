'''
Write a program to check whether the given number is prime or not
-------------------------------------------------------------------
Approach-3: 6k ± 1 Optimization

Input: 7
Output: True

Algorithm to Check Prime Number (Approach-3)
--------------------------------------------
1. Start
2. Input an integer n
3. If n == 1, return False
4. If n is 2 or 3, return True
5. If n is divisible by 2 or 3, return False
6. Repeat steps for i from 5 to √n in steps of 6:
    a. If n % i == 0 or n % (i + 2) == 0, return False
7. If no divisor is found, return True
8. Stop

--------
Example
--------

Input: 29
Output: True

Input: 49
Output: False

Time Complexity: O(√n / 6)
Space Complexity: O(1)
'''

import math

def prime(n):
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

def main():
    n = int(input())
    print(prime(n))

if __name__ == "__main__":
    main()
