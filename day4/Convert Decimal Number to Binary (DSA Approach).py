'''
Convert Decimal Number to Binary (DSA Approach)
-----------------------------------------------
Given a decimal number, convert it into its binary representation.

Input: 10
Output: 1010

Algorithm
---------
1. Start
2. Input an integer n
3. If n == 0:
    a. Return "0"
4. Initialize an empty string b
5. While n ≠ 0:
    a. Compute remainder x = n % 2
    b. Update n = n // 2
    c. Prepend x to string b
6. Return b
7. Stop

--------
Example
--------

Input: 10
Output: 1010

Edge Case
---------
Input: 0
Output: 0

Time Complexity: O(log₂ n)
Space Complexity: O(log₂ n)
'''

def decimal_to_binary(n):
    if n == 0:
        return "0"

    b = ""
    while n != 0:
        x = n % 2
        n = n // 2
        b = str(x) + b
    return b

def main():
    n = int(input())
    print(decimal_to_binary(n))

if __name__ == "__main__":
    main()
