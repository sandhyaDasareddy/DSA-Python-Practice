'''
Turn OFF (Clear) the i-th Bit of a Number (DSA Approach)
-------------------------------------------------------
Given an integer n and a bit position i (0-based indexing),
clear (turn OFF) the i-th bit of n.

Input:
n = 36
i = 5

Output:
4

Algorithm
---------
1. Start
2. Read integer n and bit position i
3. Create an OFF mask:
       off_mask = ~(1 << i)
4. Perform bitwise AND between n and off_mask:
       result = n & off_mask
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
~(1 << 5)     = 011111   (inverted mask)
100100 & 011111 = 000100

Output:
4

Edge Case
---------
Input:
n = 0, i = any value
Output:
0

Time Complexity:
O(1)

Space Complexity:
O(1)
'''
def clear_bit(n, i):
    off_mask = ~(1 << i)
    return n & off_mask


def main():
    n = 36
    i = 5
    print(clear_bit(n, i))


if __name__ == "__main__":
    main()
