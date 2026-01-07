'''
Write a program to find GCD (HCF) of two numbers
--------------------------------------------------
Input: 20 15
Output: 5

Algorithm: Euclidean Algorithm (Modulus Method)
-----------------------------------------------
1. Start
2. Input two integers a and b
3. While a ≠ 0 and b ≠ 0:
    a. If a > b, set a = a % b
    b. Else, set b = b % a
4. When one value becomes 0, the other value is the GCD
5. Display GCD
6. Stop

--------
Example
--------

Input: 20 15
Output: 5

Time Complexity: O(log(min(a, b)))
Space Complexity: O(1)
'''

def gcd(a, b):
    while a != 0 and b != 0:
        if a > b:
            a %= b
        else:
            b %= a
    return a if a != 0 else b

def main():
    a, b = map(int, input("Enter two numbers: ").split())
    print(gcd(a, b))

if __name__ == "__main__":
    main()

