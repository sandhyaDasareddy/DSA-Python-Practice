'''
Check Whether a Given Bit is ON or OFF (DSA Approach)
----------------------------------------------------
Given an integer n and a bit position i, check whether the i-th bit
(0-based indexing) is ON (1) or OFF (0).

Input:
n = 36
i = 5

Output:
ON

Algorithm
---------
1. Start
2. Initialize integer n and bit position i
3. Create a check mask:
       check_mask = 1 << i
4. Perform bitwise AND between n and check_mask:
       n & check_mask
5. If (n & check_mask) == 0:
       Print "off"
   Else:
       Print "on"
6. Stop

--------
Example
--------

Input:
n = 36  → Binary: 100100
i = 5

Step-by-step:
1 << 5 = 100000
100100 & 100000 = 100000 (non-zero)

So, bit at position 5 is ON.

Output:
on

Edge Case
---------
Input:
n = 0, i = any value
Output:
off

Time Complexity:
O(1)

Space Complexity:
O(1)
'''
def check_bit(n, i):
    check_mask = 1 << i

    if (n & check_mask) == 0:
        return "off"
    else:
        return "on"


def main():
    n = 36
    i = 5
    print(check_bit(n, i))


if __name__ == "__main__":
    main()
