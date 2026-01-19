'''
Turn ON (Set) the i-th Bit of a Number (DSA Approach)
----------------------------------------------------
Given an integer n and a bit position i (0-based indexing),
set (turn ON) the i-th bit of n.

Input:
n = 36
i = 3

Output:
44

Algorithm
---------
1. Start
2. Read integer n and bit position i
3. Create an ON mask:
       on_mask = 1 << i
4. Perform bitwise OR between n and on_mask:
       result = n | on_mask
5. Print result
6. Stop

--------
Example
--------

Input:
n = 36  → Binary: 100100
i = 3

Step-by-step:
1 << 3        = 001000
100100 | 001000 = 101100

Output:
44

Edge Case
---------
Input:
n = 0, i = 0
Output:
1

Time Complexity:
O(1)

Space Complexity:
O(1)
'''
def set_bit(n, i):
    on_mask = 1 << i
    return n | on_mask


def main():
    n = 36
    i = 3
    print(set_bit(n, i))


if __name__ == "__main__":
    main()
