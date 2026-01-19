'''
Toggle the i-th Bit of a Number (DSA Approach)
---------------------------------------------
Given an integer n and a bit position i (0-based indexing),
toggle (flip) the i-th bit of n.

Input:
n = 36
i = 5

Output:
4

Algorithm
---------
1. Start
2. Read integer n and bit position i
3. Create a TOGGLE mask:
       t_mask = 1 << i
4. Perform bitwise XOR between n and t_mask:
       result = n ^ t_mask
5. Print result
6. Stop

--------
Example
--------

Input:
n = 36  → Binary: 100100
i = 5

Step-by-step:
1 << 5        = 100000
100100 ^ 100000 = 000100

Output:
4

Edge Case
---------
Input:
n = 0, i = 3
Output:
8

Time Complexity:
O(1)

Space Complexity:
O(1)
'''
def toggle_bit(n, i):
    t_mask = 1 << i
    return n ^ t_mask


def main():
    n = 36
    i = 5
    print(toggle_bit(n, i))


if __name__ == "__main__":
    main()
