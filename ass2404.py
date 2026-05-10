#1
""" 1. Largest Digit in Number
A cybersecurity company checks numeric passwords used in smart lockers. To identify password strength, the system finds the highest digit present in the entered password. Higher digits indicate stronger variation in the password pattern.
Write a program to find the largest digit in a number using loops.

Input:
57294

Output:
Largest Digit = 9 """
#solution
""" n=int(input("Enter the n : "))
l=0
while n>0:
    digit=n%10
    if digit>l:
        l=digit
    n=n//10
print("Largest no = ",l)  """   

""" n=int(input("Enter the n : "))
l=0
st=len(str(n))
for i in range(st):
    digit=n%10
    if digit>l:
        l=digit
    n//=10    
print(l) """

#2
""" 2. Smallest Digit in Number
A manufacturing company prints serial numbers on products. During quality testing, the scanner needs to detect the smallest digit in the serial number to verify coding standards.
Write a program to find the smallest digit in a number using loops.

Input:
57294

Output:
Smallest Digit = 2 """
#solutioon
""" n=int(input("Enter the n : "))
s=9
while n>0:
    digit=n%10
    if digit<s:
        s=digit
    n=n//10
print("Largest no = ",s)  """

""" n=int(input("Enter the n : "))
l=9
st=len(str(n))
for i in range(st):
    digit=n%10
    if digit<l:
        l=digit
    n//=10    
print(l)
 """

#3
""" 
3. First Digit of Number
A university receives thousands of application IDs. The first digit of each ID represents the department code, so the admission software must read the first digit quickly.
Write a program to find the first digit of a number using loops.

Input:
53892

Output:
First Digit = 5 """
#solution
""" n=int(input("Enter the n : "))
while n>0:
    digit=n%10
    n=n//10
print("First digit is ",digit)  """

""" n=int(input("Enter the n : "))
l=len(str(n))
for i in range(l):
    digit=n%10
    n//=10
print(digit) """

#4

""" 4. Numbers Divisible by 3 Between Two Numbers
A school is organizing a quiz competition. Only students whose roll numbers are divisible by 3 are selected for the first round. The teacher enters a roll number range and wants the system to display eligible roll numbers.
Write a program to display numbers divisible by 3 between two given numbers using loops.

Input:
10 25

Output:
12 15 18 21 24 """
#solution
""" n=int(input("Enter the n : "))
m=int(input("Enter the m : "))
for i in range(n,m+1):
    if i%3==0:
        print(i,end=" ") """

""" n=int(input("Enter the n : "))
m=int(input("Enter the m : "))
while n<m:
    if n%3==0:
        print(n,end=" ")
    n+=3
 """



#5
""" 5. Count Factors of Number
A mathematics learning app gives practice questions where students must know how many factors a number has. The app should automatically count the total factors of the entered number.
Write a program to count total factors of a number using loops.

Input:
12

Output:
Factors Count = 6 """
#solution
""" n=int(input("Enter the n : "))
count=0
for i in range(1,n+1):
    if n%i==0:
        count+=1
print(count) """



#6
""" 6. Sum of Factors
A puzzle-based game rewards users based on the sum of all factors of a chosen number. The system calculates the total score using all factors of the entered number.
Write a program to find sum of factors using loops.

Input:
6

Output:
Sum = 12 """
#solution
""" n=int(input("Enter the n : "))
sum=0
for i in range(1,n+1):
    if n%i==0:
        sum+=i
print("Sum = ",sum) """

#7
""" 7. Power of a Number
A scientific calculator app is used by engineering students for repeated multiplication operations. It should calculate the value of a number raised to a given power.
Write a program to calculate n raised to power p using loops.

Input:
2 5

Output:
32 """
#solution
""" n=int(input("Enter the n : "))
p=int(input("Enter the p : "))
for i in range(1,p+1):
    if p>=i:
        x=i
        mul=n**x
print(mul) """
#8
""" 8. Count Multiples of 5 Between Two Numbers
A supermarket gives coupons to customers whose token numbers are multiples of 5. The manager enters a token range and wants to know how many eligible token numbers exist.
Write a program to count numbers divisible by 5 between two given numbers using loops.

Input:
1 20

Output:
Count = 4 """

#solution
""" n=int(input("Enter the n : "))
m=int(input("Enter the  : "))
count=0
for i in range(n,m+1):
    if i%5==0:
        count+=1
print("Count = ",count) """

#9
""" 9. Neon Number LED Unlock Game
You're programming a new LED display game. The game level unlocks only when a neon number is entered.

A neon number is a number where the sum of the digits of its square is equal to the number itself.
Example: 9 → 9² = 81 → 8 + 1 = 9

Accept a number from the player.
Check whether it is a neon number using loops.

If true, display:
Glowing Success! You've found the Neon Number!

Otherwise display:
Try again! Not quite glowing yet.

Input:
9

Output:
Glowing Success! You've found the Neon Number! """
#solution

""" n = int(input("Enter the n: "))
temp = n
sq = n * n
sum = 0

while sq > 0:
    digit = sq % 10
    sum += digit
    sq = sq // 10

if sum == temp:
    print("Glowing Success! You've found the Neon Number!")
else:
    print("Try again! Not quite glowing yet.")
 """

#10
""" 10. Student ID Validity Checker (Count Odd Digits)
A school management system assigns numeric IDs to students. The administration wants to verify IDs by checking how many odd digits are present in each ID number. IDs with more odd digits are sent for manual review.

Write a program to count the number of odd digits in a given student ID using loops.

Input:
572943

Output:
Odd Digits Count = 3 """
#SOLUTION
""" n = int(input("Enter the n: "))
sum=0
while n>0:
    digit=n%10

    if digit%2 != 0:
        sum+=1
    n=n//10

print("odd Digits count = ",sum) """
