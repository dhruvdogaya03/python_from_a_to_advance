#Donee 1
#1
""" 1. Adjacent Digit Difference Analyzer

A system analyzes differences between consecutive digits in a number.

Write a program to:

Find the difference between every pair of adjacent digits
Display all differences
Count how many differences are even
Find the largest difference
If all differences are same → print Uniform Difference
Else → print Non-Uniform Pattern

Input:
84261

Output:
Differences: 4 2 4 5
Even Differences Count = 3
Max Difference = 5
Non-Uniform Pattern """
#solution
n=int(input("Enter the n::"))
l=len(str(n))
rev=0
count=0
md=0
print("Differences: ")
for i in range(l):
    rem=n%10
    rev=rev*10+rem
    n//=10

for i in range(l-1):
    digit=rev%10
    rev//=10
    digit2=rev%10
    diff=abs(digit-digit2)
    print(diff,end=" ")
    if md<diff:
        md=diff
    if diff%2==0:
        count+=1
print()
print("Max Difference ",md)
print("Even Differences Count =",count)
    
#2
""" 2. Digit Sum Mirror Checker

A validation system checks symmetry in digit sums.

Write a program to:

Split number into two halves
Find sum of first half digits
Find sum of second half digits
Display both sums
If both sums are equal → print Balanced Number
Else → print Unbalanced Number

Input:
123321

Output:
First Half Sum = 6
Second Half Sum = 6
Balanced Number """
#ssolution
""" n = input("Enter the n: ")
l = len(n)
half = l // 2
first_half = n[:half]
second_half = n[half:]
sum1 = 0
sum2 = 0
for digit in first_half:
    sum1 += int(digit)
for digit in second_half:
    sum2 += int(digit)
print("First Half Sum =", sum1)
print("Second Half Sum =", sum2)
if sum1 == sum2:
    print("Balanced Number")
else:
    print("Not Balanced Number") """

""" n=int(input("Enter a number: "))
len=len(str(n))
len=len//2
n1=n%(10**len)
n2=n//(10**len)
sum1=0
sum2=0
while n1>0:
    r=n1%10
    sum1=sum1+r
    n1=n1//10
while n2>0:
    r=n2%10
    sum2=sum2+r
    n2=n2//10
print("First half sum=",sum2)
print("Second half sum =",sum1)
if sum1==sum2:
    print("Balanced Number")
else:
    print("Unbalanced Number") """

""" n=int(input("Enter the n::"))
l=len(str(n))
sum=0
sum2=0
half=l//2
num1=
num2=n
for  i in range(len(num1)):
    digit1=num1%10
    sum+=digit1
    num1//=10
for i in range(len(num2)):
    digit2=num2%10
    sum2+=digit2
    num2//=10
print("First Half Sum =",sum)
print("Second Half Sum = ",sum2)
if sum==sum2:
    print("Balance  Number")
else:
    print("Not Baalance Number") """



""" 3.
Digit Neighbor Sum Analyzer

A system analyzes the relationship between a digit and its immediate neighbors.

Write a program to:

Traverse digits from left to right (ignore first and last digit)
For each digit, calculate sum of its adjacent digits
Check if current digit is equal to the sum of its neighbors
Display such digits
Count how many such digits exist
If none found → print No Matching Digit
Else → print Neighbor Sum Pattern Found

Input:
121314

Output:
Matching Digits: 2 3
Count = 2
Neighbor Sum Pattern Found

 """
#3solution
""" n=input("Enter the n::")
count=0
flag=True
print("Matching Digits=")
for i in range(1,len(n)-1):
    left=int(n[i-1])
    right=int(n[i+1])
    current=int(n[i])
    if current==left+right:
        print(current,end=" ")
        count+=1
        flag=True
print()
print("Count =",count)
if count>0:
    print("Neighbor Sum Pattern Found")
else:
    print("Not Neighbor Sum Pattern Found") """



""" 4.Digit Gap Analyzer

A system analyzes the gap between consecutive digits.

Write a program to:

Traverse digits from left to right
Find the absolute difference between current digit and next digit
Display each difference
Count how many differences are greater than 2
Find the maximum difference
If all differences ≤ 2 → print Smooth Number
Else → print Irregular Pattern

Input:
86421

Output:
Differences: 2 2 2 1
Count (>2) = 0
Max Difference = 2
Smooth Number """
#4solution
""" n=int(input("Enter the n::"))
l=len(str(n))
rev=0
count=0
md=0
print("Differences: ")
for i in range(l):
    rem=n%10
    rev=rev*10+rem
    n//=10

for i in range(l-1):
    digit=rev%10
    rev//=10
    digit2=rev%10
    diff=abs(digit-digit2)
    print(diff,end=" ")
    if md<diff:
        md=diff
    if diff>2:
        count+=1
print()
print("Maximum  diffrence",md)
print("count(>2)",count)
if md>2:
    print("Irregular Pattern")
else:
    print("Smooth Number Pattern") """

#5
"""5 .
Tech Number Checker

A number is called a Tech Number if:

It has even number of digits
Split it into two equal halves
Add both halves
Square the sum
If result equals original number → Tech Number

Write a program to:

Count digits
If digits are even, split the number
Find sum of both halves
Square the sum
Display intermediate values
Check and print result

Input:
2025

Output:
First Half = 20
Second Half = 25
Sum = 45
Square = 2025
Tech Number """
#solution5
""" n = input("Enter the n: ")
l = len(n)
half = l // 2
first_half = n[:half]
second_half = n[half:]
sum1 = 0
sq=1
print("First Half=",first_half)
print("Second Half=",second_half)
sum1=int(first_half)+int(second_half)
sq=sum1**2
print("Sum =",sum1) 
print("SQuare  =",sq)
if sq==int(n):
    print("Tecch Numberr")
else:
    print("Not a tech Number")
 """
