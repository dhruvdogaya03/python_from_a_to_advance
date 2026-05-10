#1
""" 1. Product of Odd Numbers up to N

A puzzle game rewards players by multiplying odd numbers up to n.
Write a program using loops to find product of odd numbers.

Input:
5

Output:
15 """
#solution
"""n=int(input("Enter the n := "))
mul=1
for i in range(1,n+1):
    if  i%2!=0:
        mul*=i
print(mul)"""

""" n=int(input("Enter the n := "))
i=1
mul=1
while i<=n:
    if i%2!=0:
        mul*=i
    i+=1    
print(mul) """ 

#2
""" 2. Count Numbers Divisible by 7 Between Two Numbers

A company filters lucky coupon numbers divisible by 7.
Write a program using loops to count such numbers in range.

Input:
1 30

Output:
Count = 4 """
#solution
""" n=int(input("Enter the n = "))
sum=0
for i in range(1,n+1):
    if i%7==0:
        sum+=1
print("count =",sum)
 """

""" n=int(input("Enter the n = "))
sum=0
i=1
while n>i:
    if i%7==0:
        sum+=1
    i+=1
print(sum)

 """
#3
""" 
3. Display Numbers Ending with 5

A supermarket tracks token numbers ending in 5.
Write a program using loops to display numbers ending with 5 between two numbers.

Input:
10 40

Output:
15 25 35 """
#solution
""" n=int(input("Enter the n = "))
m=int(input("Enter the m = "))
for i in range(n+1,m):
    if i%5==0:
        print(i,end=" ")

 """
""" n=int(input("Enter the n = "))
m=int(input("Enter the m = "))
i=0
while m>n+1:
    if n%5==0:
        print(n,end=" ")
    n+=1
 """

#4
""" 4. Strong Number Checker

A digital lock opens only for strong numbers.

A strong number is a number whose sum of factorial of digits equals the number.

Example:
145 = 1! + 4! + 5!

Write a program using loops to check strong number.

Input:
145

Output:
Strong Number """
#solution
""" n=int(input("Enter the n = "))
temp=n
fact=1
sum=0
l=len(str(n))
for i in range(l):
    digit=n%10
    fact=1
    for ch in range(1,digit+1):
        fact*=ch
    sum+=fact
    n=n//10
print(sum)
if temp==sum:
    print("Strong No")
else:
    print("Not Strong number")
 """

""" n=int(input("Enter the n = "))
temp=n
sum=0
while n>0:
    digit=n%10
    fact=1
    for i in range(1,digit+1):
        fact=fact*i
    sum=sum+fact
    n=n//10
if sum==temp:
    print("strong no")
else:
    print("Not Strong Number") """


#5
""" 5. Harshad Number Checker

A number scanner is installed in a research laboratory where thousands of numeric access codes are tested every day. To identify mathematically balanced codes, the system checks whether the entered number qualifies as a Harshad number. Numbers passing this test are considered valid for the next stage of processing.

A Harshad number is a number that is exactly divisible by the sum of its digits.

Example:
18 → 1 + 8 = 9 and 18 ÷ 9 = 2

Write a program using loops to check whether the entered number is a Harshad number.

Input:
18

Output:
Harshad Number """
#solution
""" n=int(input("Enter the n = "))
temp=n
sum=0
l=len(str(n))
for i in range (l):
    digit=n%10
    sum+=digit
    n//=10
if temp%sum==0:
        print("Harshad number")
else:
     print("Not Harshad number") """    




""" n=int(input("Enter the n = "))
temp=n
sum=0
while n>0:
    digit=n%10
    sum+=digit
    n=n//10
if temp%sum==0:
    print("Harshad Number")
else:
    print("Not harshad number") """

#6
""" 6. Automorphic Number Checker

A digital security company designs smart lockers that open only for special self-matching numeric codes. When a user enters a number, the system squares the number and checks whether the result ends with the same digits as the original code. If yes, the locker grants access.

An automorphic number is a number whose square ends with the same number.

Example:
25² = 625

Write a program using loops to check whether the entered number is an Automorphic number.

Input:
25

Output:
Automorphic Number """
#solution
""" n=int(input("Enter the n = "))
temp=n
sq=n*n 
l=len(str(n))
#if l==1:
digit=sq%(10**l)
if n==digit:
        print("Automorphic Number")
else:
        print("Not Automorphic Number") """




#7
""" 7. Duck Number Checker

A verification system is used by an e-commerce company to validate promotional coupon numbers. Coupon numbers containing at least one zero in between digits are considered special duck numbers. However, if the number starts with zero, it is rejected immediately.

A duck number is a number that contains at least one zero but does not start with zero.

Example:
1023

Write a program using loops to check whether the entered number is a Duck number.

Input:
1023

Output:
Duck Number """
#solution
""" n=int(input("Enter the n = "))
temp=n
rev=0
l=len(str(n))
for i in range(l):
    digit=n%10
    rev=rev*10+digit
    n//=10
for ch in range(1,3):
    dogaya=rev%10
    rev//=10
if dogaya==0:
    print("Duck Number")
else:
    print("Not Duck Number") """



""" n=int(input("Enter the n = "))
rev=0
while n>0:
    digit=n%10
    rev=rev*10+digit
    n=n//10
print(rev)
reverse=rev
while reverse>0:
    rem1=reverse%10
    reverse=reverse//10
    rem2=reverse%10
    break
if rem2==0:
    print("Duck Number ")
else:
    print("Not Duck Number ") """


#8
""" 8.
Mirror Difference Transaction Verification System
A multinational banking company processes thousands of daily transaction IDs. To detect suspicious patterns and validate system-generated IDs,
 the security software performs a Mirror Difference Verification Test.
For every entered transaction ID:

Reverse the digits of the transaction ID

Find the absolute difference between the original ID and the reversed ID


Count the total number of digits in the difference


Apply the following conditions using if-elif-else:

If the difference is 0, print Perfect Match


Else if the difference is divisible by 9, print Verified


Else print Rejected


Write a program to automate this verification process using loops and conditional statements.
Input:
4215
Output:
Reverse = 5124Difference = 909Digits = 3Verified
Input:
1221
Output:
Reverse = 1221Difference = 0Digits = 1Perfect Match
Input:
1234
Output:
Reverse = 4321Difference = 3087Digits = 4Verified

 """
#solution
""" n=int(input("Enter the n = "))
temp=n
rev=0
l=len(str(n))
for i in range(l):
    digit=n%10
    rev=rev*10+digit
    n//=10

diff=abs(temp-rev)

Digit=len(str(diff))
if Digit==0:
    print(f"Reverse = {rev} Difference = {diff},Digits = {Digit} perfect match")
else:
    print(f"Reverse = {rev} Difference = {diff},Digits = {Digit}Verified") """



""" n=int(input("Enter the n = "))
temp=n
rev=0
while n>0:
    digit=n%10
    rev=rev*10+digit
    n=n//10

reverse=rev
diff=abs(reverse-temp)
#print("Differce = ",diff)
dhruva=diff
count=0
if diff==0:
    count=0
else:
    while diff>0:
        count+=1
        diff=diff//10

if count==0:
    print(f"Reverse ={reverse} Difference = {dhruva} 1 perfect match")
elif count==3:
   # print(count,"verified") 
   print(f"Reverse ={reverse} Difference = {dhruva} 3 verified ") 
elif count==4:
   # print(count,"verified")  
   print(f"Reverse ={reverse} Difference = {dhruva} 4 verified")  """       
#9
""" 9.
Step Difference Number Analyzer

A mathematics research center studies hidden patterns inside numbers.
For every entered number, the system compares adjacent digits step by step.

Write a program to:

Find the absolute difference between every pair of adjacent digits
Display all step differences
Find the sum of all step differences
Find the largest step difference
If the sum of step differences is divisible by the number of digits, print Balanced Number
Otherwise print Unbalanced Number

Use loops wherever required.

Input:
57294
Output:
Step Differences: 2 5 7 5
Sum = 19
Largest = 7
Unbalanced Number """
#solution
""" n=int(input("Enter the n = "))
s=str(n)
d=len(s)
sum=0
largest=0
i=0
while i<d-1:
    diff=abs(int(s[i])-int(s[i+1]))
    print(diff,end="")
    sum+=diff
    #print("Sum =",sum)
    i+=1
#print("Step Difference = ",diff)
sum+=diff
print("Sum =",sum)
largest=max(largest,diff)
print("Largest no =",largest)
le=len(str(diff))
if sum%le==0:
    print("Balanced No ")
else:
    print("No Balanced Number") """

n=int(input("Enter the n = "))
s=str(n)
d=len(s)
sum=0
largest=0
for i in range(1,d):
    diff=abs(int(s[i])-int(s[i-1]))
    print("difference is ",diff)
    sum+=diff
    largest=max(largest,diff)
    print("sum is ",sum)
print("largest no is ",largest)
if diff%d==0:
    print("Balamced no ")
else:
    print("imbalanced no")
    
""" temp=n
rev=0
for i in s:
    d=abs(int[i]-int[i-1])
    print(d) """
""" while n>0:
    digit=n%10
    rev=rev*10+digit
    n=n//10
reverse=rev """

""" while reverse>0:
    rem1=reverse%10
    reverse=reverse//10
    rem2=reverse%10
    if len(str(digit))==1:
        continue
dif=0
dif=abs(rem1-rem2)
print(dif,end="")
dif=dif//100
print(dif) """

""" sum=0
while dif>0:
    rem=dif%10
    sum+=rem
    dif=dif//10
print(sum)  """