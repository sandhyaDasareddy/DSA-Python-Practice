'''
Write a program to find GCD (HCF) of two numbers
--------------------------------------------------
Input: 20 15
Output: 5

Algorithm to Find GCD / HCF of Two Numbers (Brute Force)
--------------------------------------------------------
1. Start
2. Input two integers a and b
3. Initialize res = 0
4. Repeat the following steps for i from min(a, b) down to 1:
    a. If a % i == 0 and b % i == 0:
        - Set res = i
        - Break the loop
5. Display res
6. Stop

--------
Example
--------

Input: 20 15
Output: 5

Time Complexity: O(min(a, b))
Space Complexity: O(1)
'''
#Approach 1: Brute Force
#----------------------

def gcd(a, b):
    res = 0
    for i in range(min(a, b), 0, -1):
        if a % i == 0 and b % i == 0:
            res = i
            break
    return res

def main():
    a, b = map(int, input().split())
    print(gcd(a, b))

if __name__ == "__main__":
    main()