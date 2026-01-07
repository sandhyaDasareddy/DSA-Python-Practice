'''
Write a program to find GCD (HCF) of two numbers
--------------------------------------------------
Input: 20 15
Output: 5

Approach 2: Euclid’s Algorithm (Subtraction Method)
--------------------------------------------------
The algorithm is based on the fact that:
GCD(a, b) = GCD(a − b, b) if a > b

Algorithm
---------
1. Start
2. Input two integers a and b
3. While a ≠ b:
    a. If a > b, set a = a − b
    b. Else, set b = b − a
4. When a == b, GCD = a
5. Display GCD
6. Stop

--------
Example
--------

Input: 20 15
Output: 5

Time Complexity: O(max(a, b))
Space Complexity: O(1)
'''

def euclids_gcd(a, b):
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a

def main():
    a, b = map(int, input("Enter two numbers: ").split())
    print(euclids_gcd(a, b))

if __name__ == "__main__":
    main()
