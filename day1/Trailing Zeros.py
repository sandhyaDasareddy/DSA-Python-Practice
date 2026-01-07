'''
Trailing Zeros
----------------
Given a number, find the number of trailing zeros in its factorial.

Input: 10
Output: 2

Algorithm to Find Trailing Zeros in Factorial
---------------------------------------------
1. Start
2. Input an integer number n
3. Initialize res = 0
4. Initialize powerof5 = 5
5. While n ≥ powerof5:
    a. Add n // powerof5 to res
    b. Multiply powerof5 by 5 (powerof5 = powerof5 × 5)
6. Display res
7. Stop

--------
Example
--------

Input: 10
Output: 2

Time Complexity: O(log₅ n)

Space Complexity: O(1)
'''

def trailing_zeros(n):
    res = 0
    powerof5 = 5

    while n >= powerof5:
        res += n // powerof5
        powerof5 *= 5

    return res

def main():
    n = int(input("Enter a number: "))
    print(trailing_zeros(n))

if __name__ == "__main__":
    main()
