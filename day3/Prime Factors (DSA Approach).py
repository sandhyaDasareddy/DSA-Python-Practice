'''
Prime Factors (DSA Approach)
---------------------------
Given a number n, print its prime factors.

Input: 12
Output: 2 2 3

Algorithm
---------
1. Start
2. Input an integer n
3. Initialize i = 2
4. While n != 1:
    a. While n % i == 0:
        i. Print i
        ii. Update n = n / i
    b. Increment i by 1
5. Stop

--------
Example
--------

Input: 36
Output: 2 2 3 3

Time Complexity: O(√n)
Space Complexity: O(1)
'''

def prime_factors(n):
    i = 2
    while n != 1:
        while n % i == 0:
            print(i, end=" ")
            n = n // i
        i += 1

def main():
    n = int(input())
    prime_factors(n)

if __name__ == "__main__":
    main()
