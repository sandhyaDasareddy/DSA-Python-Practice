'''
Divisors of a Number (Efficient DSA Approach)
--------------------------------------------
Given an integer n, print all its divisors in ascending order.

Input: 36
Output: 1 2 3 4 6 9 12 18 36

Algorithm
---------
1. Start
2. Input an integer n
3. Loop i from 1 to √n:
    a. If n % i == 0:
        i. Print i
4. Loop i from √n down to 1:
    a. If n % i == 0 and i ≠ n / i:
        i. Print n / i
5. Stop

--------
Example
--------

Input: 36
Output: 1 2 3 4 6 9 12 18 36

Time Complexity: O(√n)
Space Complexity: O(1)
'''

import math

def divisiors(n):
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            print(i, end=" ")

    for i in range(int(math.sqrt(n)), 0, -1):
        if n % i == 0 and i != n / i:
            print(n // i, end=" ")

def main():
    n = int(input())
    divisiors(n)

if __name__ == "__main__":
    main()
