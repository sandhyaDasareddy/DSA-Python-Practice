'''
Write a program to check whether the given number is prime or not
-------------------------------------------------------------------
Input: 7
Output: True

Algorithm to Check Prime Number (Approach-2: √n Optimization)
-------------------------------------------------------------
1. Start
2. Input an integer n
3. If n ≤ 1, return False
4. Repeat steps for i from 2 to √n:
    a. If n % i == 0, return False
5. If no divisor is found, return True
6. Stop

--------
Example
--------

Input: 7
Output: True

Input: 12
Output: False

Time Complexity: O(√n)
Space Complexity: O(1)
'''

import math

def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def main():
    n = int(input())
    print(is_prime(n))

if __name__ == "__main__":
    main()

