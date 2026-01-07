'''
LCM of Two Numbers using Euclid’s Algorithm (Modulo Method)
----------------------------------------------------------
Input: 2 5
Output: 10

Algorithm
---------
1. Start
2. Input two integers a and b
3. Find GCD of a and b using Euclid’s Algorithm (modulo)
4. Compute LCM using formula:
       LCM(a, b) = (a × b) / GCD(a, b)
5. Display LCM
6. Stop

--------
Example
--------

Input: 2 5
Output: 10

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

def lcm(a, b):
    return (a * b) // gcd(a, b)

def main():
    a, b = map(int, input("Enter two numbers: ").split())
    print(lcm(a, b))

if __name__ == "__main__":
    main()
