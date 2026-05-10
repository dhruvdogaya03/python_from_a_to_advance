#1
""" Note: Read all the values from user. Use loops wherever required.

---

1. Sum of First N Natural Numbers
A teacher wants to reward students by giving points daily. On day 1, a student gets 1 point, day 2 → 2 points, and so on. This follows a natural number sequence.
Write a program to calculate the **total points earned after n days** by summing all natural numbers up to n using loops.

Input: n = 10
Output: Total Points = 55

--- """
#solution  
""" n=int(input("Input n ="))
sum=0
for i in range(1,n+1):
    sum+=i
print("Total points = ",sum) """


""" n=int(input("Input n ="))
i=0
sum=0
while n>=i:
    sum+=i
    i+=1
print(sum) """

#2
""" 2. Factorial of a Number
In project scheduling, tasks are dependent on previous tasks, and the total number of ways to arrange them is calculated using factorial. Factorial of a number n is the product of all numbers from 1 to n.
Write a program to calculate the **factorial of a given number using loops**.

Input: n = 5
Output: Total Ways = 120

--- """
#solution
""" n=int(input("Enter the n = "))
fact=1
for i in range(1,n+1):
    fact*=i
print("Total Ways = ",fact)   """  


""" n=int(input("Enter the n = "))
i=1
fact=1
while n>=i:
    fact*=i
    i+=1
print(fact) """

#3
""" 3. Multiplication Table
A shopkeeper wants to calculate bulk pricing for a product. If one item costs ₹n, then cost for multiple quantities can be calculated using multiplication.
Write a program to print the **multiplication table of a given number up to 10 using loops**.

Input: n = 6
Output:
6 x 1 = 6
6 x 2 = 12
...
6 x 10 = 60

--- """
""" #solution
n=int(input("Enter the n = "))
mul=1
for i in range(1,11):
    mul=i*n
    print(n,"*",i,"=",mul) """

""" n=int(input("Enter the n = "))
i=1
while i<=10:
    mul=i*n
    print(n,"*",i,"=",mul)
    i+=1
 """
#4
""" 4. Reverse a Number
A security system stores OTP codes in reverse format for encryption to increase data safety. Reversing a number means extracting digits and rebuilding it in reverse order.
Write a program to **reverse a given integer using loops**.

Input: 1234
Output: 4321

--- """
#solution
"""n=int(input("Enter the n = "))
rev=0
while n>0:
    digit=n%10
    rev=(rev*10)+digit
    n=n//10
print(rev)  
 """

""" l=len(str(n))
rev=0
for i in range(l):
    digit=n%10
    rev=rev*10+digit
    n=n//10
print(rev) """
#5
""" 5. Palindrome Check
A number plate is considered special if it reads the same forward and backward. Such numbers are called palindromes.
Write a program to **check whether a given number is a palindrome using loops**.

Input: 121
Output: Palindrome

--- """
#solution
""" n=int(input("Enter the n = "))
original =n
rev=0
while n>0:
    digit=n%10
    rev=(rev*10)+digit
    n=n//10
if original==rev:
    print("pelindrome")
else:
    print("Not Pelindrome") """


""" n=int(input("Enter the n = "))
original=n
rev=0
i=1
l=len(str(n))
for i in range(l):
    digit=n%10
    rev=(rev*10)+digit
    n=n//10
print(rev)
if original==rev:
    print("Pelindrome")
else:
    print("Not Palindrome ") """
    


#6
""" 6. Armstrong Number (3-digit)
In coding competitions, certain numbers are considered unique. A 3-digit Armstrong number is one where the sum of the cubes of its digits equals the number itself.
Write a program to **check whether a number is an Armstrong number using loops**.

Input: 153
Output: Armstrong

--- """
#solution
""" x=int(input('Enter  the number '))
t=len(str(x))
sum=0
temp=x
while x>0:
    digit=x%10
    sum=sum+digit**t
    x=x//10

if sum==temp:
    print("Armstrong ")
else:
    print("Not a armstrong")
     """

""" x=int(input('Enter  the number '))
original=x
sum=0
cube=1
l=len(str(x))
for i in range(l):
    digit=x%10
    cube=digit**3
    sum+=cube
    x=x//10
print(sum)
if sum==original:
    print("Armstrong ")
else:
    print("Not a armstrong") """
  
#7
""" 
**7. Count Even Digits**
A data analyst is analyzing numeric IDs and needs to determine how many digits in the ID are even.
Write a program to **count the number of even digits in a given number using loops**.

Input: 123456
Output: Even digits count = 3

--- """
#SOLUTION
""" n=int(input("Enter the n = "))
count=0
#counteven=0
while n>0:
    digit=n%10
    if digit%2==0:
        count+=1
    n=n//10
print("No of Even digits ",count)
 """
""" n=int(input("Enter the n = "))
count=0
l=len(str(n))
for i in range(l):
    digit=n%10
    if digit%2==0:
        count+=1
    n//=10
print(count)    
 """
#8
""" **8. Count Odd Digits**
A banking system flags IDs with too many odd digits for further verification.
Write a program to **count the number of odd digits in a given number using loops**.

Input: 123456
Output: Odd digits count = 3

--- """
#solution
""" n=int(input("Enter the n = "))
count=0
#counteven=0
while n>0:
    digit=n%10
    if digit%2!=0:
        count+=1
    n=n//10
print("No of odd digits ",count) """

""" n=int(input("Enter the n = "))
count=0
l=len(str(n))
for i in range(l):
    digit=n%10
    if digit%2!=0:
        count+=1
    n//=10
print(count) 
 """
#9
""" **9. Check All Digits Are Even**
A machine only accepts numbers where every digit is even. If any digit is odd, the number is rejected.
Write a program to **check whether all digits of a number are even using loops**.

Input: 2468
Output: All Even

Input: 2456
Output: Not All Even

--- """
#SOLUTION




""" n=int(input("Enter the n = "))
count=0
#counteven=0
while n>0:
    digit=n%10
    if digit%2!=0:
        count+=1
    n=n//10
print("No of odd digits ",count)   """ 

""" n=int(input("Enter the n = "))
original=n
count=0 
l=len(str(n))     
for i in range(l):
    digit=n%10
    if digit%2!=0:
        count+=1
    n=n//10
if count>=1:
    print("Not All Even")
else:
    print("All Even")
 """
#10
""" **10. Even Numbers Between Two Numbers**
A teacher wants to assign only even roll numbers for a special activity. The system should display all even numbers between two given numbers.
Write a program to **display all even numbers between two numbers using loops**.

Input: 10, 20
Output: 10 12 14 16 18 20

--- """
#SOLUTION
""" n=int(input("Enter the first no "))
m=int(input("Enter the second  no "))
for i in range(n,m+1,2):
    print(i,end=" ")  """

""" n=int(input("Enter the first no "))
m=int(input("Enter the second  no "))
i=n
while m>=i:
    print(i,end=" ")
    i+=2
 """

#11
""" **11. Count Occurrence of a Digit**
A system logs repeated digits in a number for pattern analysis and reporting.
Write a program to **count how many times a given digit appears in a number using loops**.

Input: Number = 122312, Digit = 2
Output: 3

--- """
#solution
""" n=int(input("Enter the number : "))
d=int(input("ENter the digit :"))
count=0
while n>0:
    digit=n%10
   # n=n//10
    if digit==d:
        count+=1
    n=n//10
print(count) """  

""" n=int(input("Enter the number : "))

d=int(input("ENter the digit :"))
count=0
l=len(str(n))
for i in range(l):
    digit=n%10
    if digit==d:
        count+=1
    n//=10
print(count) """


#12
""" **12. Multiplication of Digits**
A puzzle game calculates a score by multiplying all digits of a number together. After calculating the score, the game also checks whether the final score is even or odd to assign a bonus.
Write a program to **find the product of all digits of a number using loops and then check whether the result is even or odd**.

Input: 1234
Output: 24
Even

--- """
#SOLUTION
""" n=int(input("Enter the number : "))
mul=1
while n>0:
    digit=n%10
    mul*=digit
    n=n//10
print(mul) """




#13
""" 
**13. Number Range Display System (if-elif with loops)**
A number analysis tool processes two input values and displays numbers between them based on their relationship.

* If the first number is less than the second, display numbers in ascending order
* If the first number is greater than the second, display numbers in descending order
* If both numbers are equal, display "Both numbers are same"

Write a program using **if-elif-else and loops** to implement this logic.

Input: 5, 10
Output: 5 6 7 8 9 10

Input: 10, 5
Output: 10 9 8 7 6 5

Input: 7, 7
Output: Both numbers are same

--- """
#SOLUTION
""" n=int(input("Enter the first no "))
m=int(input("Enter the second no "))
if n<m:
    for i in range(n,m+1,1):
        print(i,end=" ")
elif n>m:
    for x in range(n,m-1,-1):
        print(x,end=" ")
elif n==m:
    print("Both numbers are same ") """
#14
""" 14.Floor Movement System (Elevator)
An elevator system takes the current floor and destination floor as input.

If current floor < destination → move upward and display floors
If current floor > destination → move downward and display floors
If both are same → display "Already on the same floor"

Write a program using if-elif-else and loops to simulate elevator movement.

Input: 1, 5
Output: 1 → 2 → 3 → 4 → 5

Input: 7, 3
Output: 7 → 6 → 5 → 4 → 3

Input: 4, 4
Output: Already on the same floor """
#SOLUTION
""" n=int(input("Enter the first no "))
m=int(input("Enter the second no "))
if n<m:
    for i in range(n,m+1):
        print(i,end="->")
elif n>m:
    for i in range(n,m-1,-1):
        print(i,end="->")
else:
    print("Already on the same floor") """

#240426 cw
#factorial
""" n=int(input("Enter the first no "))
fact=1
for i in range(n,0,-1):
    fact*=i
print(fact)
 """


""" n=int(input("Enter the first no "))
sum =0
for i in range(2,n+1,2):
    sum+=i
print(sum)     """


""" n=int(input("Enter the first no "))
sum=0
for i in range(1,n):
    if n%i==0:
        sum+=i
if sum==n:
    print("It is a perfect no ")
else:
    print("Not a perfect no ")    
 """


""" n=int(input("Enter the first no "))
rev=0
while n>00:
    digit=n%10
    rev=(rev*10)+digit
    n=n//10
print(rev) """

""" n=int(input("Enter the first no "))
rev=0
while n>0:
    rem=n%10
    print(rem,end="")
    n=n//10 """

""" n=input("Enter n")
rev=""
for d in n:
    rev=d+rev
print(rev) """