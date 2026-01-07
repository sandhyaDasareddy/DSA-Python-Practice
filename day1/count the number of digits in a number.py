'''
Write a program to count the number of digits in a number
Input: 1234
Output: 4

Algorithm to Count Number of Digits
-----------------------------------
1. Start
2. Input an integer number n
3. Initialize a variable count = 0
4. Check if n == 0
    If yes, set count = 1 and go to Step 7
5. Repeat the following steps while n ≠ 0:
    a. Divide n by 10 using integer division (n = n // 10)
    b. Increase count by 1
6. End While
7. Display the value of `count`
8. Stop

--------
Example
--------

Input: 1234
Output: 4

Time Complexity: O(d)

Space Complexity: O(1)
'''

n = int(input("Enter a number: "))
count = 0

# Special case when number is 0
if n == 0:
    count = 1
else:
    while n != 0:
        n //= 10
        count += 1

print(count)

