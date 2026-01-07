'''
Write a program to find the factorial of a number
Input: 5
Output: 120

Algorithm to Find Factorial of a Number
---------------------------------------
1. Start
2. Input an integer number n
3. Initialize a variable fact = 1
4. Repeat the following steps for i from 1 to n:
    a. Multiply fact by i (fact = fact × i)
5. End For
6. Display the value of fact
7. Stop

--------
Example
--------

Input: 5
Output: 120

Time Complexity: O(n)

Space Complexity: O(1)
'''

def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

n = int(input("Enter a number: "))
print(factorial(n))
