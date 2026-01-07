'''
Write a program to find LCM of two numbers
---------------------------------------------
Input: 2 5
Output: 10

Algorithm to Find LCM (Brute Force)
-----------------------------------
1. Start
2. Input two integers a and b
3. Initialize res = max(a, b)
4. Repeat the following steps:
    a. If res is divisible by both a and b:
        - res is the LCM
        - Break the loop
    b. Else, increment res by 1
5. Display res
6. Stop

--------
Example
--------

Input: 2 5
Output: 10

Time Complexity: O(a × b)  (worst case)
Space Complexity: O(1)
'''

def brute_force_lcm(a, b):
    res = max(a, b)
    while True:
        if res % a == 0 and res % b == 0:
            return res
        res += 1

def main():
    a, b = map(int, input("Enter two numbers: ").split())
    print(brute_force_lcm(a, b))

if __name__ == "__main__":
    main()
