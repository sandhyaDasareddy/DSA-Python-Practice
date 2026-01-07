'''
Divisors (Brute Force – DSA Approach)
------------------------------------
Given a number, print all its divisors.

Input: 12
Output: 1 2 3 4 6 12

Algorithm to Find Divisors
--------------------------
1. Start
2. Input an integer number n
3. Print 1 (since 1 divides every number)
4. For i from 2 to n // 2:
    a. If n % i == 0:
        i. Print i
5. Print n (since n divides itself)
6. Stop

--------
Example
--------

Input: 12
Output: 1 2 3 4 6 12

Time Complexity: O(n)
Space Complexity: O(1)
'''

def divisors(n):
    print(1, end=" ")
    for i in range(2, (n // 2) + 1):
        if n % i == 0:
            print(i, end=" ")
    print(n)

def main():
    n = int(input())
    divisors(n)

if __name__ == "__main__":
    main()
