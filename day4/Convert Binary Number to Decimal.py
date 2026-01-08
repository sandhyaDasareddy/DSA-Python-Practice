'''
Convert Binary Number to Decimal (DSA Approach)
-----------------------------------------------
Given a binary number, convert it into its decimal representation.

Input: 1010
Output: 10

Algorithm
---------
1. Start
2. Input an integer b (binary number)
3. Initialize:
    a. result = 0
    b. i = 0   // position index (power of 2)
4. While b ≠ 0:
    a. Extract last digit: digit = b % 10
    b. If digit == 1:
         result = result + 2^i
    c. Increment i by 1
    d. Remove last digit: b = b // 10
5. Print result
6. Stop

--------
Example
--------

Input: 1010

Step-by-step:
Digit = 0 → 0 × 2⁰ = 0  
Digit = 1 → 1 × 2¹ = 2  
Digit = 0 → 0 × 2² = 0  
Digit = 1 → 1 × 2³ = 8  

Output: 10

Edge Case
---------
Input: 0
Output: 0

Time Complexity: O(n)
Space Complexity: O(1)
(where n is the number of binary digits)

'''
def binary_to_decimal(b):
    i = 0
    res = 0

    while b != 0:
        digit = b % 10
        if digit == 1:
            res += 2 ** i
        i += 1
        b //= 10

    return res


def main():
    b = int(input())
    print(binary_to_decimal(b))


if __name__ == "__main__":
    main()

